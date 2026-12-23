#!/usr/bin/env python3
"""Deterministic Apple Search Ads (ASA) funnel decomposition CLI.

Mirrors scripts/meta_ads_funnel_decomp.py / google_ads_funnel_decomp.py but uses the
ASA search funnel (Impression -> Tap -> Install) and ASA-specific identities:

    Install = Impression x (Install/Impr)
    Spend   = Taps x CPT = Impression x CPM/1000
    CPA     = (CPM/1000) / (Install/Impr)
    Install/Impr = TTR x (Install/Tap)   [Install/Tap can exceed 100% -- Apple
                                          attribution counts view-through +
                                          re-download outside the tap; weak branch]

Install/Impr (install-per-impression) is the yield metric of record because
Install/Tap is NOT a bounded rate on ASA (Brand/JLPT routinely >100%), so tap->install
"CR" cannot be read as a funnel probability. TTR and Install/Tap are printed as
diagnostic branches only.

Reads CSV only (CSV-first, USD files pulled by scripts/asa_pull.py via extractor).
Gộp MỌI bản kéo khớp mẫu rồi khử trùng theo khoá tự nhiên (bản kéo mới thắng bản cũ):
không bản nào phủ hết kỳ, chọn một bản là ra bảng toàn 0 trong khi dữ liệu vẫn trên đĩa.
Không dòng nào khớp kỳ thì KHÔNG in bảng — in lý do và thoát mã 2.
Stdlib only (zero-setup).

  python scripts/asa_funnel_decomp.py --market JP --period 2026-06 --compare both --by-type --by-campaign
  python scripts/asa_funnel_decomp.py --market all --period 2026-07-01:2026-07-20 --compare pop --by-market
  python scripts/asa_funnel_decomp.py --market JP --period 2026-06-15:2026-07-12 --compare pop --by-keyword
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
CLEANED_DIR = raw_dir("UA", "Paid Ads", "Cleaned", code=PROJECT)
ENGINE_CHANNEL = "asa"

def _engine_params(channel: str) -> dict:
    """Đơn vị tiền + ngưỡng chi phí của kênh này, đọc config/paid_ads_engines.json.

    Trước đây hai giá trị này nằm cứng trong mã, và ngưỡng còn đặt ở HAI NƠI trong
    cùng một file (mặc định của hàm + mặc định của argparse) — sửa một chỗ quên chỗ
    kia là chuyện đã xảy ra.
    """
    import json as _json
    import sys as _sys
    from pathlib import Path as _Path

    root = _Path(__file__).resolve().parents[1]
    _sys.path.insert(0, str(root / "scripts"))
    from registry import project_code

    try:
        cfg = _json.loads((root / "config" / "paid_ads_engines.json").read_text(encoding="utf-8-sig"))
    except Exception:
        cfg = {}
    defaults = cfg.get("defaults") or {}
    per_project = (cfg.get(project_code()) or {}).get(channel) or {}
    return {
        "currency": per_project.get("currency", ""),
        "min_spend_abs": per_project.get("min_spend_abs"),
        "min_spend_share": per_project.get("min_spend_share", defaults.get("min_spend_share", 0.05)),
    }


ENGINE_PARAMS = _engine_params(ENGINE_CHANNEL)
CURRENCY = ENGINE_PARAMS["currency"] or "?"
FRESHNESS_LAG_DAYS = 1  # ASA is first-party/near real-time; last day may still settle
LOW_N_IMPRESSIONS = 1000.0


# ---------------------------------------------------------------------------
# primitives
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Window:
    key: str
    label: str
    start: dt.date
    end: dt.date

    @property
    def days(self) -> int:
        return (self.end - self.start).days + 1

    def contains(self, value: dt.date) -> bool:
        return self.start <= value <= self.end

    def text(self) -> str:
        return f"{self.start.isoformat()}:{self.end.isoformat()} ({self.days}d)"


@dataclass
class Metrics:
    impressions: float = 0.0
    taps: float = 0.0
    installs: float = 0.0
    spend: float = 0.0
    rows: int = 0

    def add(self, *, impressions=0.0, taps=0.0, installs=0.0, spend=0.0):
        self.impressions += impressions
        self.taps += taps
        self.installs += installs
        self.spend += spend
        self.rows += 1

    @property
    def ttr(self):
        return safe_div(self.taps, self.impressions)

    @property
    def ipi(self):
        """Install per impression (fraction)."""
        return safe_div(self.installs, self.impressions)

    @property
    def install_per_tap(self):
        return safe_div(self.installs, self.taps)

    @property
    def cpt(self):
        return safe_div(self.spend, self.taps)

    @property
    def cpm(self):
        return safe_div(self.spend * 1000.0, self.impressions)

    @property
    def cpa(self):
        return safe_div(self.spend, self.installs)


@dataclass
class LoadResult:
    path: Path | None = None          # bản kéo mới nhất — giữ tên cũ cho caller ngoài
    paths: list = field(default_factory=list)
    key_cols: tuple = ()
    windows: dict = field(default_factory=dict)
    file_min: dt.date | None = None
    file_max: dt.date | None = None
    raw_rows: int = 0                 # tổng dòng đọc được từ MỌI bản kéo
    dupe_rows: int = 0                # dòng trùng khoá tự nhiên → bỏ
    restated_rows: int = 0            # khoá được bản kéo mới chốt lại số
    matched_rows: int = 0
    period_rows_any_market: int = 0   # dòng rơi vào kỳ, TRƯỚC khi lọc thị trường
    market_dropped: int = 0
    window_days: dict = field(default_factory=dict)  # window → tập ngày có số
    currencies: set = field(default_factory=set)
    warnings: list = field(default_factory=list)

    @property
    def unique_rows(self) -> int:
        return self.raw_rows - self.dupe_rows

    def source_note(self) -> str:
        """Một dòng kể rõ đã đọc gì, kèm BẰNG CHỨNG không nhân đôi dòng."""
        if len(self.paths) <= 1:
            return f"{rel_path(self.path)} | rows {self.raw_rows}"
        key = "+".join(self.key_cols) if self.key_cols else "toan bo cot"
        return (
            f"gop {len(self.paths)} ban keo ({self.paths[0].name} ... {self.paths[-1].name})"
            f" | doc {self.raw_rows} dong -> {self.unique_rows} khoa {key} duy nhat"
            f" (bo {self.dupe_rows} dong trung khoa; {self.restated_rows} khoa duoc ban keo"
            f" moi chot lai so -> lay ban moi)"
        )


def safe_div(numerator, denominator):
    if not denominator:
        return None
    return numerator / denominator


def to_float(value) -> float:
    if value is None:
        return 0.0
    text = str(value).strip().replace(",", "")
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def rel_path(path: Path) -> str:
    try:
        return str(path.relative_to(REPO)).replace("\\", "/")
    except ValueError:
        return str(path)


def last_day(year: int, month: int) -> int:
    if month == 12:
        return 31
    return (dt.date(year, month + 1, 1) - dt.timedelta(days=1)).day


def add_months(value: dt.date, months: int) -> dt.date:
    total = value.year * 12 + (value.month - 1) + months
    year, month = divmod(total, 12)
    month += 1
    return dt.date(year, month, min(value.day, last_day(year, month)))


def parse_period(value: str) -> tuple[dt.date, dt.date, bool]:
    """Returns (start, end, calendar_aligned). calendar_aligned -> PoP shifts by whole months."""
    text = str(value).strip()
    if re.fullmatch(r"\d{4}-\d{2}", text):
        year, month = (int(part) for part in text.split("-"))
        return dt.date(year, month, 1), dt.date(year, month, last_day(year, month)), True
    match = re.fullmatch(r"(\d{4})-[Qq]([1-4])", text)
    if match:
        year = int(match.group(1))
        quarter = int(match.group(2))
        start_month = (quarter - 1) * 3 + 1
        end_month = start_month + 2
        return dt.date(year, start_month, 1), dt.date(year, end_month, last_day(year, end_month)), True
    if re.fullmatch(r"\d{4}", text):
        year = int(text)
        return dt.date(year, 1, 1), dt.date(year, 12, 31), True
    match = re.fullmatch(r"(\d{4}-\d{2}-\d{2}):(\d{4}-\d{2}-\d{2})", text)
    if match:
        start = dt.date.fromisoformat(match.group(1))
        end = dt.date.fromisoformat(match.group(2))
        if end < start:
            raise SystemExit("--period end must be >= start")
        return start, end, False
    raise SystemExit("--period must be YYYY-MM, YYYY-Qn, YYYY, or YYYY-MM-DD:YYYY-MM-DD")


def derive_windows(period: str, compare: str) -> dict[str, Window]:
    start, end, calendar_aligned = parse_period(period)
    windows = {"period": Window("period", "period", start, end)}
    if compare in {"both", "pop"}:
        if calendar_aligned:
            months = (end.year - start.year) * 12 + (end.month - start.month) + 1
            pop_start = add_months(start, -months)
            pop_end_month_start = add_months(start, -1)
            pop_end = dt.date(
                pop_end_month_start.year,
                pop_end_month_start.month,
                last_day(pop_end_month_start.year, pop_end_month_start.month),
            )
        else:
            length = (end - start).days + 1
            pop_end = start - dt.timedelta(days=1)
            pop_start = pop_end - dt.timedelta(days=length - 1)
        windows["pop"] = Window("pop", "PoP", pop_start, pop_end)
    if compare in {"both", "yoy"}:
        yoy_start = dt.date(start.year - 1, start.month, min(start.day, last_day(start.year - 1, start.month)))
        yoy_end = dt.date(end.year - 1, end.month, min(end.day, last_day(end.year - 1, end.month)))
        windows["yoy"] = Window("yoy", "YoY", yoy_start, yoy_end)
    return windows


def find_window(value: dt.date, windows: dict[str, Window]) -> str | None:
    for key, window in windows.items():
        if window.contains(value):
            return key
    return None


# ---------------------------------------------------------------------------
# file discovery + loaders
# ---------------------------------------------------------------------------


NAME_SPAN_RE = re.compile(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})$")


def _name_span(path: Path) -> tuple[str, str]:
    """Khoảng ngày ghi trong tên bản kéo; tên không mang khoảng ngày thì trả ("", "")."""
    match = NAME_SPAN_RE.search(path.stem)
    return (match.group(1), match.group(2)) if match else ("", "")


def source_files(pattern: str) -> list[Path]:
    """Mọi bản kéo khớp mẫu, xếp CŨ → MỚI theo khoảng ngày trong tên.

    Vì sao gộp thay vì chọn một file (đo 22/08/2026): cách cũ chỉ so MỐC NGÀY LỚN NHẤT
    trong tên, nên bản kéo 31 ngày (2026-07-20→08-19) thắng bản 585 ngày
    (2025-01-01→08-08) — bảng phân rã ra TOÀN SỐ 0 cho kỳ mà dữ liệu vẫn nằm trên đĩa.
    KHÔNG bản kéo nào phủ hết: bản dài thiếu 11 ngày cuối, bản ngắn thiếu 19 tháng đầu.
    Xếp cũ → mới để lúc khử trùng bản MỚI ghi đè bản cũ — Apple còn chốt lại số của vài
    ngày cuối (đã đo 27 khoá lệch giữa các bản kéo, bản mới luôn là bản đã chốt).
    """
    files = list(CLEANED_DIR.glob(pattern))

    def sort_key(path: Path):
        start, end = _name_span(path)
        return (end, start, path.stat().st_mtime)

    return sorted(files, key=sort_key)


def newest_file(pattern: str) -> Path | None:
    """MỘT bản kéo phủ RỘNG nhất (tên cũ — scripts/paid_benchmarks_build.py còn gọi).

    Trước đây trả bản kéo có mốc ngày lớn nhất trong tên, tức lát cắt 31 ngày thắng bản
    585 ngày. Luồng chính của script này dùng source_files() để gộp hết; hàm này chỉ còn
    phục vụ caller ngoài vốn chỉ nhận được một đường dẫn.
    """
    files = source_files(pattern)
    if not files:
        return None

    def width(path: Path):
        start, end = _name_span(path)
        span = 0
        if start and end:
            span = (dt.date.fromisoformat(end) - dt.date.fromisoformat(start)).days
        return (span, end, path.stat().st_mtime)

    return max(files, key=width)


# Khoá tự nhiên theo họ file ASA: mỗi tổ hợp chỉ có ĐÚNG 1 dòng cho 1 ngày.
NATURAL_KEYS = (
    ("date", "campaignId", "adGroupId", "keyword", "matchType"),
    ("date", "campaignId", "adGroupId"),
    ("date", "campaignId"),
)
METRIC_FIELDS = ("impressions", "taps", "installs", "spend")


def _natural_key_cols(fieldnames) -> tuple:
    """Suy khoá từ chính header của file — thử tổ hợp chi tiết nhất trước."""
    names = set(fieldnames or ())
    for cols in NATURAL_KEYS:
        if names.issuperset(cols):
            return cols
    return ()


def _metrics_differ(old: dict, new: dict) -> bool:
    return any(str(old.get(c) or "") != str(new.get(c) or "") for c in METRIC_FIELDS)


def _dedupe_rows(files: list[Path], result: LoadResult) -> list[dict]:
    """Đọc mọi bản kéo rồi khử trùng theo khoá tự nhiên; bản kéo MỚI ghi đè bản cũ."""
    rows_by_key: dict = {}
    order: list = []
    for path in files:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            key_cols = _natural_key_cols(reader.fieldnames)
            if not key_cols:
                # Thiếu cột khoá → chỉ dám bỏ dòng trùng TUYỆT ĐỐI, và nói rõ ra.
                result.warnings.append(
                    f"{path.name}: thieu cot khoa tu nhien -> chi khu dong trung tuyet doi")
            result.key_cols = key_cols
            for raw in reader:
                result.raw_rows += 1
                if key_cols:
                    key = tuple(str(raw.get(col) or "") for col in key_cols)
                else:
                    key = tuple(sorted((k, str(v)) for k, v in raw.items()))
                if key in rows_by_key:
                    result.dupe_rows += 1
                    if _metrics_differ(rows_by_key[key], raw):
                        result.restated_rows += 1
                else:
                    order.append(key)
                rows_by_key[key] = raw
    rows = [rows_by_key[key] for key in order]
    # Bằng chứng không nhân đôi dòng: số dòng trả về PHẢI bằng số khoá duy nhất.
    if len(rows) != len(rows_by_key) or len(rows) != result.unique_rows:
        raise SystemExit(
            f"khu trung hong: {len(rows)} dong / {len(rows_by_key)} khoa"
            f" / {result.unique_rows} ky vong")
    return rows


def market_matches(row_market: str, wanted: str) -> bool:
    return wanted == "all" or row_market.strip().upper() == wanted.upper()


def load_daily(
    paths,
    windows: dict[str, Window],
    *,
    market: str,
    group_by: str,
) -> LoadResult:
    """group_by: 'ALL' | 'type' | 'campaign' | 'adgroup' | 'market'.

    `paths` nhận MỘT đường dẫn (giữ tương thích cho caller ngoài) hoặc DANH SÁCH bản kéo
    — danh sách thì gộp hết rồi khử trùng theo khoá tự nhiên trước khi cộng.
    """
    files = [Path(paths)] if isinstance(paths, (str, Path)) else [Path(f) for f in paths]
    result = LoadResult(
        path=files[-1] if files else None,
        paths=files,
        windows={key: {} for key in windows},
        window_days={key: set() for key in windows},
    )
    dates: list[dt.date] = []
    for raw in _dedupe_rows(files, result):
        raw_date = str(raw.get("date") or "")[:10]
        if not raw_date:
            continue
        try:
            row_date = dt.date.fromisoformat(raw_date)
        except ValueError:
            continue
        dates.append(row_date)
        window_key = find_window(row_date, windows)
        if window_key is None:
            continue
        if window_key == "period":
            result.period_rows_any_market += 1
        if not market_matches(str(raw.get("market") or ""), market):
            if window_key == "period":
                result.market_dropped += 1
            continue
        currency = str(raw.get("currency") or "").strip().upper()
        if currency:
            result.currencies.add(currency)
        result.matched_rows += 1
        result.window_days[window_key].add(row_date)
        if group_by == "type":
            name = str(raw.get("loai_campaign") or "(untagged)")
        elif group_by == "campaign":
            name = str(raw.get("campaignName") or "(unnamed)")
        elif group_by == "adgroup":
            name = f"{raw.get('campaignName') or '(unnamed)'} / {raw.get('adGroupName') or '(unnamed)'}"
        elif group_by == "market":
            name = str(raw.get("market") or "(unknown)")
        else:
            name = "ALL"
        bucket = result.windows[window_key].setdefault(name, Metrics())
        bucket.add(
            impressions=to_float(raw.get("impressions")),
            taps=to_float(raw.get("taps")),
            installs=to_float(raw.get("installs")),
            spend=to_float(raw.get("spend")),
        )
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    return result


def load_keywords(paths, windows: dict[str, Window], *, market: str) -> LoadResult:
    """Keyword file has no market column -> market filter applies via campaignName prefix
    (JP_/VN_/TW_...). Rows carry precomputed avgCPT/ttr per day -- IGNORED on purpose:
    aggregate raw counts first, then divide (never average rate columns).

    Nhận một đường dẫn hoặc danh sách bản kéo (gộp + khử trùng như load_daily)."""
    files = [Path(paths)] if isinstance(paths, (str, Path)) else [Path(f) for f in paths]
    result = LoadResult(
        path=files[-1] if files else None,
        paths=files,
        windows={key: {} for key in windows},
        window_days={key: set() for key in windows},
    )
    dates: list[dt.date] = []
    prefix = None if market == "all" else market.upper() + "_"
    for raw in _dedupe_rows(files, result):
        raw_date = str(raw.get("date") or "")[:10]
        if not raw_date:
            continue
        try:
            row_date = dt.date.fromisoformat(raw_date)
        except ValueError:
            continue
        dates.append(row_date)
        window_key = find_window(row_date, windows)
        if window_key is None:
            continue
        if window_key == "period":
            result.period_rows_any_market += 1
        campaign = str(raw.get("campaignName") or "")
        if prefix is not None and not campaign.upper().startswith(prefix):
            if window_key == "period":
                result.market_dropped += 1
            continue
        currency = str(raw.get("currency") or "").strip().upper()
        if currency:
            result.currencies.add(currency)
        result.matched_rows += 1
        result.window_days[window_key].add(row_date)
        name = f"{raw.get('keyword') or '(none)'} [{str(raw.get('matchType') or '?')[:5]}]"
        bucket = result.windows[window_key].setdefault(name, Metrics())
        bucket.add(
            impressions=to_float(raw.get("impressions")),
            taps=to_float(raw.get("taps")),
            installs=to_float(raw.get("installs")),
            spend=to_float(raw.get("spend")),
        )
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    return result


# ---------------------------------------------------------------------------
# formatting
# ---------------------------------------------------------------------------


def fmt_number(value, digits=0):
    if value is None:
        return "-"
    return f"{value:,.{digits}f}"


def fmt_usd(value, digits=2):
    if value is None:
        return "-"
    return f"{value:,.{digits}f}"


def fmt_pct(value, digits=2):
    if value is None:
        return "-"
    return f"{value * 100:.{digits}f}%"


def fmt_delta(value):
    if value is None:
        return "-"
    return f"{value * 100:+.1f}%"


def pct_change(current, ref):
    if current is None or ref in (None, 0):
        return None
    return current / ref - 1.0


def table(headers, rows):
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for idx, cell in enumerate(row):
            widths[idx] = max(widths[idx], len(str(cell)))
    lines = [" | ".join(str(cell).ljust(widths[idx]) for idx, cell in enumerate(headers))]
    lines.append("-+-".join("-" * width for width in widths))
    for row in rows:
        lines.append(" | ".join(str(cell).ljust(widths[idx]) for idx, cell in enumerate(row)))
    return lines


def ln_ratio(current, ref):
    if not current or not ref or current <= 0 or ref <= 0:
        return None
    return math.log(current / ref)


def totals_for(load: LoadResult, window_key: str) -> Metrics:
    total = Metrics()
    for metrics in load.windows.get(window_key, {}).values():
        total.impressions += metrics.impressions
        total.taps += metrics.taps
        total.installs += metrics.installs
        total.spend += metrics.spend
        total.rows += metrics.rows
    return total


# ---------------------------------------------------------------------------
# report blocks
# ---------------------------------------------------------------------------


def gate_lines(
    campaign_load: LoadResult,
    keyword_load: LoadResult | None,
    windows: dict[str, Window],
    market: str,
) -> list[str]:
    lines = ["DATA INTEGRITY GATE"]
    period = windows["period"]
    lines.append(f"  campaign source: {campaign_load.source_note()}")
    lines.append(
        f"  matched {campaign_load.matched_rows} row(s)"
        f" | data coverage {campaign_load.file_min}..{campaign_load.file_max}"
    )
    for note in campaign_load.warnings:
        lines.append(f"  [WARN] {note}")
    # Cổng độ tươi phải nói về DỮ LIỆU THỰC NẠP: một cửa sổ 30 ngày mà chỉ 8 ngày có số
    # thì mọi chỉ số "theo ngày" của nó là trung bình trên nền thủng, không phải cả kỳ.
    for key, window in windows.items():
        have = len(campaign_load.window_days.get(key, ()))
        mark = "" if have >= window.days else "  <- PARTIAL"
        lines.append(
            f"  loaded {window.label}: {have}/{window.days} day(s) carry rows"
            f" [{window.start}..{window.end}]{mark}"
        )
    if campaign_load.file_max and period.end > campaign_load.file_max:
        lines.append(
            f"  [WARN] period ends {period.end} but file data stops {campaign_load.file_max}"
            f" -> period is PARTIAL; per-day comparisons only"
        )
    if campaign_load.file_min:
        for key, window in windows.items():
            if key != "period" and window.start < campaign_load.file_min:
                lines.append(
                    f"  [WARN] {window.label} window {window.text()} starts before file coverage"
                    f" ({campaign_load.file_min}) -> {window.label} understated"
                )
    if campaign_load.file_max and period.end >= campaign_load.file_max - dt.timedelta(days=FRESHNESS_LAG_DAYS):
        lines.append(
            f"  freshness: last ~{FRESHNESS_LAG_DAYS} day(s) of the file may still settle"
            " (ASA is first-party, near real-time; minor restatement possible)"
        )
    stray = campaign_load.currencies - {CURRENCY}
    if stray:
        lines.append(f"  [WARN] mixed currencies in matched rows: {sorted(campaign_load.currencies)}")
    lines.append(
        "  attribution basis: Apple attribution -- Install/Tap can exceed 100% (view-through +"
        " re-download outside taps). Yield of record = Install/Impr, NOT tap->install."
    )
    lines.append(
        "  do NOT mix with ASC 4-source organic (already organic-only) -- ASA is the paid slice."
    )
    if keyword_load is not None:
        lines.append(
            f"  keyword source: {keyword_load.source_note()} | matched {keyword_load.matched_rows}"
            f" | coverage {keyword_load.file_min}..{keyword_load.file_max}"
            " | market filter = campaignName prefix (no market column)"
        )
        if keyword_load.file_min and period.start < keyword_load.file_min:
            lines.append(
                f"  [WARN] keyword file starts {keyword_load.file_min} -> keyword table does NOT"
                f" cover full period {period.text()}; read keyword rows as partial"
            )
    lines.append(f"  scope: market={market} currency={CURRENCY} (iOS only -- ASA has no Android)")
    return lines


FUNNEL_ROWS = [
    ("Spend total", "spend_total"),
    ("Spend/day", "spend_day"),
    ("Impressions total", "impr_total"),
    ("Impressions/day", "impr_day"),
    ("Taps total", "taps_total"),
    ("Installs total", "installs_total"),
    ("Installs/day", "installs_day"),
    ("TTR (tap/impr)", "ttr"),
    ("Install/Impr (yield)", "ipi"),
    ("Install/Tap [can be >100%]", "ipt"),
    ("CPT (cost/tap)", "cpt"),
    ("CPM (cost/1k impr)", "cpm"),
    ("CPA (cost/install)", "cpa"),
]


def funnel_value(key: str, metrics: Metrics, days: int):
    if key == "spend_total":
        return metrics.spend, lambda v: fmt_usd(v)
    if key == "spend_day":
        return safe_div(metrics.spend, days), lambda v: fmt_usd(v)
    if key == "impr_total":
        return metrics.impressions, lambda v: fmt_number(v)
    if key == "impr_day":
        return safe_div(metrics.impressions, days), lambda v: fmt_number(v, 1)
    if key == "taps_total":
        return metrics.taps, lambda v: fmt_number(v)
    if key == "installs_total":
        return metrics.installs, lambda v: fmt_number(v)
    if key == "installs_day":
        return safe_div(metrics.installs, days), lambda v: fmt_number(v, 1)
    if key == "ttr":
        return metrics.ttr, fmt_pct
    if key == "ipi":
        return metrics.ipi, fmt_pct
    if key == "ipt":
        return metrics.install_per_tap, fmt_pct
    if key == "cpt":
        return metrics.cpt, lambda v: fmt_usd(v, 3)
    if key == "cpm":
        return metrics.cpm, lambda v: fmt_usd(v, 2)
    if key == "cpa":
        return metrics.cpa, lambda v: fmt_usd(v, 3)
    raise KeyError(key)


# Volume rows compare on per-day basis when window lengths differ.
VOLUME_KEYS = {"spend_total", "spend_day", "impr_total", "impr_day", "taps_total", "installs_total", "installs_day"}


def funnel_table(load: LoadResult, windows: dict[str, Window], comparisons: list[str]) -> list[str]:
    period = windows["period"]
    period_metrics = totals_for(load, "period")
    headers = ["metric", "period"]
    for comp in comparisons:
        headers.extend([windows[comp].label, f"{windows[comp].label} delta"])
    rows = []
    for label, key in FUNNEL_ROWS:
        value, formatter = funnel_value(key, period_metrics, period.days)
        row = [label, formatter(value)]
        for comp in comparisons:
            comp_window = windows[comp]
            comp_metrics = totals_for(load, comp)
            comp_value, _ = funnel_value(key, comp_metrics, comp_window.days)
            row.append(formatter(comp_value))
            if key in VOLUME_KEYS and comp_window.days != period.days:
                cur = safe_div(_raw_volume(key, period_metrics), period.days)
                ref = safe_div(_raw_volume(key, comp_metrics), comp_window.days)
                row.append(fmt_delta(pct_change(cur, ref)))
            else:
                row.append(fmt_delta(pct_change(value, comp_value)))
        rows.append(row)
    lines = [f"FUNNEL -- {period.text()}  [USD; volume deltas normalised to daily average when day counts differ]"]
    lines.extend(table(headers, rows))
    return lines


def _raw_volume(key: str, metrics: Metrics) -> float:
    if key.startswith("spend"):
        return metrics.spend
    if key.startswith("impr"):
        return metrics.impressions
    if key.startswith("taps"):
        return metrics.taps
    return metrics.installs


def identity_lines(load: LoadResult, windows: dict[str, Window]) -> list[str]:
    lines = ["IDENTITY CHECK (CPA = (CPM/1000) / (Install/Impr) ; Spend = Taps x CPT)"]
    rows = []
    for key, window in windows.items():
        metrics = totals_for(load, key)
        cpa = metrics.cpa
        cpm = metrics.cpm
        ipi = metrics.ipi
        cpa_err = None
        if cpa and cpm and ipi:
            cpa_err = abs((cpm / 1000.0) / ipi - cpa) / cpa
        spend_err = None
        if metrics.spend and metrics.cpt is not None and metrics.taps:
            spend_err = abs(metrics.taps * metrics.cpt - metrics.spend) / metrics.spend
        ok = (cpa_err is not None and cpa_err < 1e-9) and (spend_err is not None and spend_err < 1e-9)
        rows.append(
            [
                window.label,
                fmt_pct(cpa_err, 3) if cpa_err is not None else "-",
                fmt_pct(spend_err, 3) if spend_err is not None else "-",
                "PASS" if ok else ("n/a" if cpa_err is None else "CHECK"),
            ]
        )
    lines.extend(table(["window", "CPA err", "Spend err", "status"], rows))
    return lines


def attribution_lines(load: LoadResult, windows: dict[str, Window], comparisons: list[str]) -> list[str]:
    lines = []
    period = windows["period"]
    period_metrics = totals_for(load, "period")
    for comp in comparisons:
        comp_window = windows[comp]
        comp_metrics = totals_for(load, comp)
        cur_install_day = safe_div(period_metrics.installs, period.days)
        ref_install_day = safe_div(comp_metrics.installs, comp_window.days)
        install_log = ln_ratio(cur_install_day, ref_install_day)
        lines.append(
            f"INSTALL ATTRIBUTION vs {comp_window.label} ({comp_window.text()}) -- log shares, basis=daily avg"
        )
        if install_log is None:
            lines.append("  insufficient data (zero installs or missing window)")
            lines.append("")
            continue
        spend_log = ln_ratio(
            safe_div(period_metrics.spend, period.days), safe_div(comp_metrics.spend, comp_window.days)
        )
        cpa_log = ln_ratio(period_metrics.cpa, comp_metrics.cpa)
        rows = [
            ["Spend effect (buy more/less)", fmt_delta(spend_log) if spend_log is not None else "-"],
            ["CPA effect (efficiency)", fmt_delta(-cpa_log) if cpa_log is not None else "-"],
            [
                "Sum",
                fmt_delta((spend_log or 0.0) - (cpa_log or 0.0))
                if spend_log is not None and cpa_log is not None
                else "-",
            ],
            ["Observed install log change", fmt_delta(install_log)],
            ["Observed install arithmetic", fmt_delta(pct_change(cur_install_day, ref_install_day))],
        ]
        lines.extend(table(["component", "value"], rows))
        lines.append("")

        cpa_change_log = ln_ratio(period_metrics.cpa, comp_metrics.cpa)
        if cpa_change_log is not None:
            cpm_log = ln_ratio(period_metrics.cpm, comp_metrics.cpm)
            ipi_log = ln_ratio(period_metrics.ipi, comp_metrics.ipi)
            ttr_log = ln_ratio(period_metrics.ttr, comp_metrics.ttr)
            ipt_log = ln_ratio(period_metrics.install_per_tap, comp_metrics.install_per_tap)
            rows = [
                ["CPM effect (auction price)", fmt_delta(cpm_log) if cpm_log is not None else "-"],
                ["Install/Impr effect (yield)", fmt_delta(-ipi_log) if ipi_log is not None else "-"],
                [
                    "  of which TTR effect",
                    fmt_delta(-ttr_log) if ttr_log is not None else "-",
                ],
                [
                    "  of which Install/Tap effect [attribution >100% possible -- weak]",
                    fmt_delta(-ipt_log) if ipt_log is not None else "-",
                ],
                [
                    "Sum",
                    fmt_delta((cpm_log or 0.0) - (ipi_log or 0.0))
                    if cpm_log is not None and ipi_log is not None
                    else "-",
                ],
                ["Observed CPA log change", fmt_delta(cpa_change_log)],
            ]
            lines.append(f"CPA ATTRIBUTION vs {comp_window.label} -- CPA = (CPM/1000) / (Install/Impr) (log shares)")
            lines.extend(table(["component", "value"], rows))
            lines.append("")
    return lines


def breakdown_table(
    load: LoadResult,
    windows: dict[str, Window],
    *,
    title: str,
    min_share: float,
    min_abs: float,
    top: int,
    cost_comparable: bool = True,
) -> list[str]:
    """cost_comparable=False (e.g. by-market): CPA is NOT comparable across groups
    (purchasing power differs) -> money at stake is suppressed; each market compares
    only with itself PoP."""
    period = windows["period"]
    groups = load.windows.get("period", {})
    if not groups:
        return [title, "  (no rows in period)"]
    pop_groups = load.windows.get("pop", {})
    total_spend = sum(metrics.spend for metrics in groups.values())
    ordered = sorted(groups.items(), key=lambda item: item[1].spend, reverse=True)

    material = {}
    for name, metrics in ordered:
        share = safe_div(metrics.spend, total_spend) or 0.0
        if share >= min_share or metrics.spend >= min_abs:
            material[name] = metrics
    comparable = {}
    if cost_comparable:
        comparable = {
            name: metrics
            for name, metrics in material.items()
            if metrics.cpa is not None and metrics.impressions >= LOW_N_IMPRESSIONS
        }
    best_cpa = min((metrics.cpa for metrics in comparable.values()), default=None)

    headers = [
        "group",
        "spend $",
        "spend share",
        "impr share",
        "installs/day",
        "TTR",
        "Inst/Impr",
        "CPT $",
        "CPA $",
        "money at stake $",
        "Inst/Impr PoP",
        "CPA PoP",
    ]
    total_impr = sum(metrics.impressions for metrics in groups.values())
    rows = []
    for name, metrics in ordered[: top if top > 0 else len(ordered)]:
        share = safe_div(metrics.spend, total_spend) or 0.0
        flags = []
        if name not in material:
            flags.append("[immaterial]")
        if metrics.impressions < LOW_N_IMPRESSIONS:
            flags.append("[low-n]")
        stake = None
        if name in comparable and best_cpa and metrics.cpa and metrics.cpa > best_cpa:
            stake = metrics.spend * (1 - best_cpa / metrics.cpa)
        pop = pop_groups.get(name)
        rows.append(
            [
                (name[:57] + "...") if len(name) > 60 else name + (" " + " ".join(flags) if flags else ""),
                fmt_usd(metrics.spend),
                fmt_pct(share, 1),
                fmt_pct(safe_div(metrics.impressions, total_impr), 1),
                fmt_number(safe_div(metrics.installs, period.days), 1),
                fmt_pct(metrics.ttr, 1),
                fmt_pct(metrics.ipi, 1),
                fmt_usd(metrics.cpt, 3),
                fmt_usd(metrics.cpa, 3),
                fmt_usd(stake) if stake is not None else "-",
                fmt_pct(pop.ipi, 1) if pop else "(new)",
                fmt_usd(pop.cpa, 3) if pop and pop.cpa is not None else ("(new)" if not pop else "-"),
            ]
        )
    lines = [title]
    lines.extend(table(headers, rows))
    covered = safe_div(sum(metrics.spend for metrics in material.values()), total_spend)
    lines.append(
        f"  material groups: {len(material)}/{len(groups)} carry {fmt_pct(covered, 1) if covered is not None else '-'}"
        f" of spend (gate: share >= {min_share:.0%} or spend >= ${min_abs:,.0f})."
        " Sub-gate rows: no ranking, no action, not in Exec Summary."
    )
    if cost_comparable:
        lines.append(
            "  money at stake = spend x (1 - best material CPA / group CPA) -- theoretical ceiling"
            " to ORDER work by money, not a forecast. [low-n] (<1k impressions) rows: no conclusions."
        )
    else:
        lines.append(
            "  money at stake suppressed: CPA is NOT comparable across markets (purchasing power"
            " differs) -- each market compares only with itself PoP/YoY."
        )
    # entry/exit heads-up (campaign start/stop mid-window is the #1 blended-shift cause)
    if pop_groups:
        started = [name for name in groups if name not in pop_groups]
        stopped = [name for name in pop_groups if name not in groups]
        if started:
            lines.append(f"  entered vs PoP ({len(started)}): " + "; ".join(sorted(started)[:6]) + ("; ..." if len(started) > 6 else ""))
        if stopped:
            lines.append(f"  exited vs PoP ({len(stopped)}): " + "; ".join(sorted(stopped)[:6]) + ("; ..." if len(stopped) > 6 else ""))
    return lines


def shift_share_lines(load: LoadResult, *, dimension: str) -> list[str]:
    """Install/Impr shift-share vs PoP: within (same group, yield moved) vs mix
    (impressions moved across groups) vs entry/exit (groups appeared/vanished)."""
    cur_groups = load.windows.get("period", {})
    pop_groups = load.windows.get("pop", {})
    if not cur_groups or not pop_groups:
        return []
    cur_total_impr = sum(m.impressions for m in cur_groups.values())
    pop_total_impr = sum(m.impressions for m in pop_groups.values())
    if not cur_total_impr or not pop_total_impr:
        return []
    cur_ipi = sum(m.installs for m in cur_groups.values()) / cur_total_impr
    pop_ipi = sum(m.installs for m in pop_groups.values()) / pop_total_impr

    within = mix = entry = exit_ = 0.0
    for name, metrics in cur_groups.items():
        share_cur = metrics.impressions / cur_total_impr
        yield_cur = (metrics.installs / metrics.impressions) if metrics.impressions else 0.0
        if name in pop_groups and pop_groups[name].impressions:
            pop_m = pop_groups[name]
            share_pop = pop_m.impressions / pop_total_impr
            yield_pop = pop_m.installs / pop_m.impressions
            within += share_cur * (yield_cur - yield_pop)
            mix += (share_cur - share_pop) * yield_pop
        else:
            entry += share_cur * yield_cur
    for name, pop_m in pop_groups.items():
        if name not in cur_groups or not cur_groups[name].impressions:
            if pop_m.impressions:
                exit_ -= (pop_m.impressions / pop_total_impr) * (pop_m.installs / pop_m.impressions)
    delta = cur_ipi - pop_ipi
    residual = delta - (within + mix + entry + exit_)
    rows = [
        ["within (same group, yield moved)", f"{within * 100:+.2f} pp"],
        ["mix (impressions moved across groups)", f"{mix * 100:+.2f} pp"],
        ["entry (new groups)", f"{entry * 100:+.2f} pp"],
        ["exit (gone groups)", f"{exit_ * 100:+.2f} pp"],
        ["residual (rounding)", f"{residual * 100:+.2f} pp"],
        ["observed Install/Impr change", f"{delta * 100:+.2f} pp ({pop_ipi * 100:.2f}% -> {cur_ipi * 100:.2f}%)"],
    ]
    lines = [f"INSTALL/IMPR SHIFT-SHARE by {dimension} (vs PoP)"]
    lines.extend(table(["component", "value"], rows))
    return lines


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def no_match_lines(
    load: LoadResult,
    windows: dict[str, Window],
    market: str,
    project: str,
) -> list[str]:
    """Vì sao kỳ không khớp dòng nào — nêu ĐÚNG chỗ lệch, không in bảng 0."""
    period = windows["period"]
    lines = [
        "KHONG CO DONG NAO KHOP KY -- khong in bang (bang toan 0 doc y het"
        " 'co chay ma khong ra so').",
        f"  ky yeu cau : {period.text()}",
    ]
    if load.file_min and load.file_max:
        lines.append(
            f"  du lieu doc: {load.file_min}..{load.file_max}"
            f" ({load.unique_rows} dong tu {len(load.paths)} ban keo)"
        )
    else:
        lines.append(f"  du lieu doc: 0 dong doc duoc tu {len(load.paths)} ban keo")
    shown = load.paths if len(load.paths) <= 3 else load.paths[:2] + load.paths[-1:]
    for path in shown:
        lines.append(f"    - {rel_path(path)}")
    if len(shown) < len(load.paths):
        lines.append(f"    ... ({len(load.paths) - len(shown)} ban keo nua)")

    if load.period_rows_any_market and load.market_dropped:
        # Kỳ CÓ dữ liệu, chỉ là bộ lọc thị trường quét sạch — nói đúng nguyên nhân đó.
        lines.append(
            f"  lech: ky CO {load.period_rows_any_market} dong tren dia, nhung khong dong"
            f" nao thuoc market={market} (bo loc loai het {load.market_dropped} dong)."
            " Thu --market all de xem thi truong nao dang chay."
        )
        return lines

    if load.file_min and period.end < load.file_min:
        gap = (load.file_min - period.end).days
        lines.append(
            f"  lech: ky ket thuc {period.end}, som hon ngay dau tien co du lieu"
            f" ({load.file_min}) {gap} ngay -> ban keo tren dia khong phu ky nay."
        )
    elif load.file_max and period.start > load.file_max:
        gap = (period.start - load.file_max).days
        lines.append(
            f"  lech: ky bat dau {period.start}, muon hon ngay cuoi cung co du lieu"
            f" ({load.file_max}) {gap} ngay -> can keo them."
        )
    else:
        lines.append(
            "  lech: khoang ngay co giao nhau nhung khong dong nao roi vao ky"
            " -- kiem lai cot date cua file."
        )
    lines.append(
        f"  -> goi skill extractor {{source: 'asa', project: '{project}',"
        f" window: '{period.start}:{period.end}'}} roi chay lai."
    )
    return lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="ASA funnel decomposition (Impression -> Tap -> Install), CSV-first, stdlib-only.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "examples:\n"
            "  python scripts/asa_funnel_decomp.py --market JP --period 2026-06 --compare both --by-type\n"
            "  python scripts/asa_funnel_decomp.py --market all --period 2026-07-01:2026-07-20 --by-market --by-campaign\n"
            "  python scripts/asa_funnel_decomp.py --market JP --period 2026-06-15:2026-07-12 --by-keyword\n"
        ),
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument(
        "--project",
        default=None,
        help="Mã dự án (đặt trong tên file data). Bỏ trống = đọc config/projects.json / PROJECT_CODE.",
    )
    parser.add_argument(
        "--market",
        default="all",
        help="mã thị trường (xem config/markets.json) hoặc all (mặc định all)",
    )
    parser.add_argument("--period", required=True, help="YYYY-MM | YYYY-Qn | YYYY | YYYY-MM-DD:YYYY-MM-DD")
    parser.add_argument("--compare", choices=["pop", "yoy", "both"], default="pop")
    parser.add_argument("--by-type", action="store_true", help="breakdown by loai_campaign (Brand/Category/...)")
    parser.add_argument("--by-campaign", action="store_true", help="breakdown by campaign")
    parser.add_argument("--by-adgroup", action="store_true", help="breakdown by campaign / ad group")
    parser.add_argument("--by-market", action="store_true", help="breakdown by market (use with --market all)")
    parser.add_argument("--by-keyword", action="store_true", help="breakdown by keyword (separate file, short window)")
    parser.add_argument("--top", type=int, default=15, help="max rows per breakdown table (default 15, 0 = all)")
    parser.add_argument("--min-spend-share", type=float, default=0.05, help="materiality: min spend share (default 0.05)")
    parser.add_argument("--min-spend-abs", type=float, default=ENGINE_PARAMS["min_spend_abs"], help="materiality: min spend USD (default $40 ~ 1M VND)")
    parser.add_argument("--campaign-file", default=None, help="override campaign daily CSV path")
    parser.add_argument("--adgroup-file", default=None, help="override adgroup daily CSV path")
    parser.add_argument("--keyword-file", default=None, help="override keyword CSV path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    import sys as _sys
    from pathlib import Path as _Path

    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
    from registry import project_code as _project_code

    _project = (args.project or _project_code()).upper()
    windows = derive_windows(args.period, args.compare)
    comparisons = [key for key in ("pop", "yoy") if key in windows]

    # Gộp MỌI bản kéo (xem source_files): không bản nào phủ hết kỳ, chọn một bản là
    # cách chắc chắn nhất để ra bảng toàn số 0 trong khi dữ liệu vẫn nằm trên đĩa.
    campaign_paths = (
        [Path(args.campaign_file)] if args.campaign_file
        else source_files(f"asa_campaign_daily_usd_{_project}_*.csv")
    )
    campaign_paths = [path for path in campaign_paths if path.exists()]
    if not campaign_paths:
        raise SystemExit(
            f"khong thay asa_campaign_daily_usd_{_project}_*.csv trong Raw Data/UA/Paid Ads/Cleaned/ -- goi skill extractor {{source: 'asa'}} de keo truoc"
        )

    overall = load_daily(campaign_paths, windows, market=args.market, group_by="ALL")

    keyword_load = None
    if args.by_keyword:
        keyword_paths = (
            [Path(args.keyword_file)] if args.keyword_file
            else source_files(f"asa_api_keywords_{_project}_*.csv")
        )
        keyword_paths = [path for path in keyword_paths if path.exists()]
        if keyword_paths:
            keyword_load = load_keywords(keyword_paths, windows, market=args.market)
        else:
            print(f"[WARN] --by-keyword nhung khong thay asa_api_keywords_{_project}_*.csv; bo qua bang keyword")

    out: list[str] = []
    out.append("ASA FUNNEL DECOMPOSITION")
    out.append(
        f"scope: market={args.market} period={windows['period'].text()}"
        + "".join(f"\n  compare {windows[c].label}: {windows[c].text()}" for c in comparisons)
    )
    out.append(
        "identities: Install = Impr x (Install/Impr) | CPA = (CPM/1000) / (Install/Impr)"
        " | Install/Impr = TTR x Install/Tap (Install/Tap can exceed 100% -- weak branch)"
    )
    out.append("")
    out.extend(gate_lines(overall, keyword_load, windows, args.market))

    # Bảng toàn số 0 đọc y hệt "co chay ma khong ra so" — nên khi kỳ không khớp dòng nào
    # thì DỪNG ở đây và nói ra lệch chỗ nào, thay vì in bảng đẹp đẽ toàn 0 (G1.7-6).
    if totals_for(overall, "period").rows == 0:
        out.append("")
        out.extend(no_match_lines(overall, windows, args.market, _project))
        print("\n".join(out))
        return 2

    out.append("")
    out.extend(funnel_table(overall, windows, comparisons))
    out.append("")
    out.extend(identity_lines(overall, windows))
    out.append("")
    out.extend(attribution_lines(overall, windows, comparisons))

    breakdowns: list[tuple[str, str, str]] = []  # (flag_dimension, group_by, title)
    if args.by_type:
        breakdowns.append(("loai_campaign", "type", "BREAKDOWN by loai_campaign (Brand/Category/Competitor/Discovery/JLPT/Other/Search)"))
    if args.by_market:
        breakdowns.append(("market", "market", "BREAKDOWN by market"))
    if args.by_campaign:
        breakdowns.append(("campaign", "campaign", "BREAKDOWN by campaign"))
    if args.by_adgroup:
        breakdowns.append(("adgroup", "adgroup", "BREAKDOWN by campaign / ad group"))

    for dimension, group_by, title in breakdowns:
        path = campaign_paths
        if group_by == "adgroup":
            adgroup_paths = (
                [Path(args.adgroup_file)] if args.adgroup_file
                else source_files(f"asa_adgroup_daily_usd_{_project}_*.csv")
            )
            adgroup_paths = [item for item in adgroup_paths if item.exists()]
            if not adgroup_paths:
                out.append(f"{title}\n  (no adgroup file found; skipped)")
                continue
            path = adgroup_paths
        load = load_daily(path, windows, market=args.market, group_by=group_by)
        out.extend(
            breakdown_table(
                load,
                windows,
                title=title,
                min_share=args.min_spend_share,
                min_abs=args.min_spend_abs,
                top=args.top,
                cost_comparable=(group_by != "market"),
            )
        )
        if "pop" in windows and group_by in {"type", "market"}:
            out.append("")
            out.extend(shift_share_lines(load, dimension=dimension))
        out.append("")

    if keyword_load is not None:
        out.extend(
            breakdown_table(
                keyword_load,
                windows,
                title="BREAKDOWN by keyword [matchType] (separate file -- check gate for window coverage)",
                min_share=args.min_spend_share,
                min_abs=args.min_spend_abs,
                top=args.top,
            )
        )
        out.append("")

    out.append(
        "note: script prints NUMBERS only -- interpretation, owner routing and action framing follow"
        " references/apple-search-ads.md (Decomposition ASA + Spend ASA + benchmark by loai_campaign)."
    )
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
