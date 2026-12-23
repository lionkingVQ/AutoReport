#!/usr/bin/env python3
"""Deterministic Meta Ads (Facebook/Instagram) UA funnel decomposition CLI.

Mirrors scripts/google_ads_funnel_decomp.py but uses the Meta funnel spine and the
Meta-specific identities:

    Install = Impression x IPM / 1000
    CPI     = CPM / IPM                 (both per 1000 impressions)
    IPM     = CTR x CVR x 1000          (only valid where clicks are link clicks)

IPM (installs per 1000 impressions) is the yield metric of record because Meta
`clicks` counts non-link clicks (profile taps, photo expands, reactions), so CTR and
click->install CVR are not comparable across placements, objectives, or eras.

Reads CSV only (CSV-first). Stdlib only (zero-setup).

  python scripts/meta_ads_funnel_decomp.py --market JP --period 2026-06 --compare both --by-placement
  python scripts/meta_ads_funnel_decomp.py --market VN --period 2026-07-01:2026-07-22 --compare pop --by-campaign
  python scripts/meta_ads_funnel_decomp.py --market all --period 2026-06 --non-install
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
from product import file_prefix, focus, paid_spine_read_path, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
DEFAULT_SPINE = paid_spine_read_path("fb", PROJECT)
EXTRAS_DIR = raw_dir("UA", "Paid Ads", "Meta", code=PROJECT)
ENGINE_CHANNEL = "meta_ads"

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

# Meta spine switched from the frozen manual-export baseline to the API pull on this
# date: after it, `conversion` = app-install actions only (non-install rows are 0) and
# rows are ad x country x device granular. Before it, non-install `conversion` held
# whatever the campaign objective returned (reach, clicks, ...).
API_CUTOFF = dt.date(2026, 3, 31)
FRESHNESS_LAG_DAYS = 3  # Meta SKAN/modeled conversions: do not read the last ~3 days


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
    clicks: float = 0.0
    link_clicks: float = 0.0
    installs: float = 0.0
    spend: float = 0.0
    rows: int = 0
    zero_install_rows: int = 0

    def add(self, *, impressions=0.0, clicks=0.0, link_clicks=0.0, installs=0.0, spend=0.0):
        self.impressions += impressions
        self.clicks += clicks
        self.link_clicks += link_clicks
        self.installs += installs
        self.spend += spend
        self.rows += 1
        if spend > 0 and installs == 0:
            self.zero_install_rows += 1

    @property
    def ctr(self):
        return safe_div(self.clicks, self.impressions)

    @property
    def ctr_link(self):
        return safe_div(self.link_clicks, self.impressions)

    @property
    def cvr(self):
        return safe_div(self.installs, self.clicks)

    @property
    def ipm(self):
        return safe_div(self.installs * 1000.0, self.impressions)

    @property
    def cpm(self):
        return safe_div(self.spend * 1000.0, self.impressions)

    @property
    def cpc(self):
        return safe_div(self.spend, self.clicks)

    @property
    def cpi(self):
        return safe_div(self.spend, self.installs)


@dataclass
class NonInstallMetrics:
    spend: float = 0.0
    impressions: float = 0.0
    reach: float = 0.0
    link_clicks: float = 0.0
    engagement: float = 0.0
    video_3s: float = 0.0
    thruplay: float = 0.0
    video_plays: float = 0.0
    video_p50: float = 0.0
    video_p100: float = 0.0
    landing_page_views: float = 0.0
    rows: int = 0

    @property
    def cpm(self):
        return safe_div(self.spend * 1000.0, self.impressions)

    @property
    def ctr_link(self):
        return safe_div(self.link_clicks, self.impressions)

    @property
    def cost_per_link_click(self):
        return safe_div(self.spend, self.link_clicks)

    @property
    def cpe(self):
        return safe_div(self.spend, self.engagement)

    @property
    def frequency(self):
        return safe_div(self.impressions, self.reach)

    # Video: Meta does not return watched_2s for this account, so the 3s view rate is
    # the closest hook proxy. Per-second hook/drop needs the retention curve
    # (meta_creative_diagnose.py / MCP meta_ad_retention_curve).
    @property
    def view_3s_rate(self):
        return safe_div(self.video_3s, self.video_plays)

    @property
    def hold_p50_rate(self):
        return safe_div(self.video_p50, self.video_plays)

    @property
    def thruplay_rate(self):
        return safe_div(self.thruplay, self.video_plays)

    @property
    def completion_rate(self):
        return safe_div(self.video_p100, self.video_plays)

    @property
    def cost_per_video_3s(self):
        return safe_div(self.spend, self.video_3s)


@dataclass
class LoadResult:
    path: Path | None = None
    windows: dict = field(default_factory=dict)
    file_min: dt.date | None = None
    file_max: dt.date | None = None
    raw_rows: int = 0
    matched_rows: int = 0
    warnings: list = field(default_factory=list)
    notes: list = field(default_factory=list)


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


def resolve_path(value) -> Path:
    path = Path(value)
    if path.is_absolute() or str(value).startswith(("/", "\\")):
        return path
    return REPO / path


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
# loaders
# ---------------------------------------------------------------------------


def market_matches(row_market: str, wanted: str) -> bool:
    return wanted == "all" or row_market.upper() == wanted.upper()


def platform_matches(row_platform: str, wanted: str) -> bool:
    return wanted == "all" or row_platform.strip().lower() == wanted.lower()


def load_spine(
    path: Path,
    windows: dict[str, Window],
    *,
    market: str,
    platform: str,
    row_type: str,
    group_by: str,
) -> LoadResult:
    """group_by: 'ALL' | 'campaign' | 'platform' | 'market'."""
    result = LoadResult(path=path, windows={key: {} for key in windows})
    dates: list[dt.date] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            result.raw_rows += 1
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
            if row_type != "all" and str(raw.get("type") or "") != row_type:
                continue
            if not market_matches(str(raw.get("market") or ""), market):
                continue
            if not platform_matches(str(raw.get("platform") or ""), platform):
                continue
            result.matched_rows += 1
            if group_by == "campaign":
                name = str(raw.get("campaign_name") or "(unnamed)")
            elif group_by == "platform":
                name = str(raw.get("platform") or "(untagged)")
            elif group_by == "market":
                name = str(raw.get("market") or "(unknown)")
            else:
                name = "ALL"
            bucket = result.windows[window_key].setdefault(name, Metrics())
            bucket.add(
                impressions=to_float(raw.get("impression")),
                clicks=to_float(raw.get("click")),
                installs=to_float(raw.get("conversion")),
                spend=to_float(raw.get("spend")),
            )
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    return result


def campaign_market_shares(
    path: Path,
    windows: dict[str, Window],
    *,
    row_type: str,
) -> dict[tuple[str, str], dict[str, float]]:
    """(date, campaign) -> {market: impression share} taken from the spine.

    Campaign NAME prefixes are unreliable for market (observed: `JP_MA_...` delivering
    82% VN), so market attribution always comes from the spine's country breakdown.
    """
    raw: dict[tuple[str, str], dict[str, float]] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            raw_date = str(row.get("date") or "")[:10]
            if not raw_date:
                continue
            try:
                row_date = dt.date.fromisoformat(raw_date)
            except ValueError:
                continue
            if find_window(row_date, windows) is None:
                continue
            if row_type != "all" and str(row.get("type") or "") != row_type:
                continue
            key = (raw_date, str(row.get("campaign_name") or ""))
            market = str(row.get("market") or "Other")
            impressions = to_float(row.get("impression"))
            raw.setdefault(key, {})
            raw[key][market] = raw[key].get(market, 0.0) + impressions
    shares: dict[tuple[str, str], dict[str, float]] = {}
    for key, markets in raw.items():
        total = sum(markets.values())
        if total <= 0:
            continue
        shares[key] = {market: value / total for market, value in markets.items()}
    return shares


def auto_pick_extras(mode: str, windows: dict[str, Window]) -> Path | None:
    if not EXTRAS_DIR.exists():
        return None
    best: tuple[int, Path] | None = None
    # Mã sản phẩm ĐÓNG VÀO mẫu chứ không để `*`: thư mục đã product-scoped, nhưng một
    # file của sản phẩm khác lạc vào đây thì mẫu lỏng sẽ nhặt luôn mà không ai thấy.
    for path in EXTRAS_DIR.glob(f"meta_{mode}_daily_{PROJECT}_*_*.csv"):
        match = re.search(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", path.name)
        if not match:
            continue
        start = dt.date.fromisoformat(match.group(1))
        end = dt.date.fromisoformat(match.group(2))
        period = windows["period"]
        overlap = (min(end, period.end) - max(start, period.start)).days + 1
        if overlap <= 0:
            continue
        if best is None or overlap > best[0] or (overlap == best[0] and path.name > best[1].name):
            best = (overlap, path)
    return best[1] if best else None


def load_placement(
    path: Path,
    windows: dict[str, Window],
    *,
    market: str,
    platform: str,
    shares: dict[tuple[str, str], dict[str, float]],
) -> LoadResult:
    result = LoadResult(path=path, windows={key: {} for key in windows})
    dates: list[dt.date] = []
    allocated_impr = 0.0
    estimated_impr = 0.0
    unmatched_impr = 0.0
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for raw in csv.DictReader(handle):
            result.raw_rows += 1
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
            if str(raw.get("type") or "") != "install":
                continue
            if not platform_matches(str(raw.get("platform") or ""), platform):
                continue
            campaign = str(raw.get("campaign_name") or "")
            impressions = to_float(raw.get("impression"))
            weight = 1.0
            if market != "all":
                share_map = shares.get((raw_date, campaign))
                if not share_map:
                    unmatched_impr += impressions
                    continue
                weight = share_map.get(market.upper(), 0.0)
                if weight <= 0:
                    continue
                top_share = max(share_map.values())
                if top_share < 0.9:
                    estimated_impr += impressions * weight
                allocated_impr += impressions * weight
            result.matched_rows += 1
            name = f"{raw.get('publisher_platform') or '?'} / {raw.get('platform_position') or '?'}"
            bucket = result.windows[window_key].setdefault(name, Metrics())
            bucket.add(
                impressions=impressions * weight,
                clicks=to_float(raw.get("click")) * weight,
                link_clicks=to_float(raw.get("link_click")) * weight,
                installs=to_float(raw.get("install")) * weight,
                spend=to_float(raw.get("spend")) * weight,
            )
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    if market != "all" and allocated_impr > 0:
        result.notes.append(
            f"market allocation: {estimated_impr / allocated_impr * 100:.1f}% of allocated impressions come from "
            "multi-market campaigns (pro-rated estimate, not a clean split)"
        )
    if unmatched_impr > 0:
        result.warnings.append(
            f"{unmatched_impr:,.0f} placement impressions had no matching spine campaign x day -> dropped"
        )
    return result


def load_engagement(
    path: Path,
    windows: dict[str, Window],
    *,
    market: str,
) -> LoadResult:
    result = LoadResult(path=path, windows={key: {} for key in windows})
    dates: list[dt.date] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for raw in csv.DictReader(handle):
            result.raw_rows += 1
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
            if str(raw.get("type") or "") != "non_install":
                continue
            if not market_matches(str(raw.get("market") or ""), market):
                continue
            result.matched_rows += 1
            name = str(raw.get("campaign_name") or "(unnamed)")
            bucket = result.windows[window_key].setdefault(name, NonInstallMetrics())
            bucket.spend += to_float(raw.get("spend"))
            bucket.impressions += to_float(raw.get("impression"))
            bucket.reach += to_float(raw.get("reach"))
            bucket.link_clicks += to_float(raw.get("link_click"))
            bucket.engagement += to_float(raw.get("post_engagement"))
            bucket.video_3s += to_float(raw.get("video_3s"))
            bucket.thruplay += to_float(raw.get("thruplay"))
            bucket.video_plays += to_float(raw.get("video_plays"))
            bucket.video_p50 += to_float(raw.get("video_p50"))
            bucket.video_p100 += to_float(raw.get("video_p100"))
            bucket.landing_page_views += to_float(raw.get("landing_page_view"))
            bucket.rows += 1
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    return result


# ---------------------------------------------------------------------------
# formatting
# ---------------------------------------------------------------------------

VOLUME_KEYS = {"spend", "impressions", "clicks", "installs"}
RATE_KEYS = {"ctr", "ctr_link", "cvr"}


def fmt_number(value, digits=0):
    if value is None:
        return "-"
    return f"{value:,.{digits}f}"


def fmt_vnd(value):
    if value is None:
        return "-"
    return f"{value:,.0f}"


def fmt_pct(value):
    if value is None:
        return "-"
    return f"{value * 100:.2f}%"


def fmt_delta(value):
    if value is None:
        return "-"
    return f"{value * 100:+.1f}%"


def fmt_metric(key, metrics: Metrics, days: int, per_day: bool):
    if key == "spend":
        value = metrics.spend / days if per_day else metrics.spend
        return fmt_vnd(value)
    if key == "impressions":
        value = metrics.impressions / days if per_day else metrics.impressions
        return fmt_number(value)
    if key == "clicks":
        value = metrics.clicks / days if per_day else metrics.clicks
        return fmt_number(value)
    if key == "installs":
        value = metrics.installs / days if per_day else metrics.installs
        return fmt_number(value, 1 if per_day else 0)
    if key in RATE_KEYS:
        return fmt_pct(getattr(metrics, key))
    if key == "ipm":
        return fmt_number(metrics.ipm, 2) if metrics.ipm is not None else "-"
    return fmt_vnd(getattr(metrics, key))


def metric_value(key, metrics: Metrics, days: int, per_day: bool):
    if key in VOLUME_KEYS:
        raw = getattr(metrics, "impressions" if key == "impressions" else key)
        return raw / days if per_day else raw
    return getattr(metrics, key)


def pct_change(current, ref):
    if current is None or ref in (None, 0):
        return None
    return current / ref - 1.0


def table(headers, rows):
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))
    lines = [" | ".join(str(headers[i]).ljust(widths[i]) for i in range(len(headers)))]
    lines.append("-+-".join("-" * width for width in widths))
    for row in rows:
        lines.append(" | ".join(str(row[i]).ljust(widths[i]) for i in range(len(widths))))
    return lines


def ln_ratio(current, ref):
    if current is None or ref is None or current <= 0 or ref <= 0:
        return None
    return math.log(current / ref)


# ---------------------------------------------------------------------------
# sections
# ---------------------------------------------------------------------------


def funnel_table(spine: LoadResult, windows: dict[str, Window], comparisons: list[str]) -> list[str]:
    period = windows["period"]
    period_metrics = spine.windows["period"].get("ALL", Metrics())
    specs = [
        ("Spend total", "spend", False),
        ("Spend/day", "spend", True),
        ("Impressions total", "impressions", False),
        ("Impressions/day", "impressions", True),
        ("Installs total", "installs", False),
        ("Installs/day", "installs", True),
        ("IPM (install/1k impr)", "ipm", False),
        ("CPM", "cpm", False),
        ("CPI", "cpi", False),
        ("CTR (all clicks)", "ctr", False),
        ("CVR click->install", "cvr", False),
        ("CPC (all clicks)", "cpc", False),
    ]
    headers = ["metric", period.label]
    for key in comparisons:
        headers.extend([windows[key].label, f"{windows[key].label} delta"])
    rows = []
    for label, key, per_day in specs:
        row = [label, fmt_metric(key, period_metrics, period.days, per_day)]
        for comp in comparisons:
            ref_window = windows[comp]
            ref_metrics = spine.windows[comp].get("ALL", Metrics())
            row.append(fmt_metric(key, ref_metrics, ref_window.days, per_day))
            normalize = per_day or (key in VOLUME_KEYS and period.days != ref_window.days)
            current_value = metric_value(key, period_metrics, period.days, normalize)
            ref_value = metric_value(key, ref_metrics, ref_window.days, normalize)
            row.append(fmt_delta(pct_change(current_value, ref_value)))
        rows.append(row)
    lines = ["", f"FUNNEL — {period.text()}  [{CURRENCY}; volume deltas normalised to daily average when day counts differ]"]
    lines.extend(table(headers, rows))
    return lines


def identity_lines(spine: LoadResult, windows: dict[str, Window]) -> list[str]:
    lines = ["", "IDENTITY CHECK (CPI = CPM / IPM ; IPM = CTR x CVR x 1000)"]
    rows = []
    for key, window in windows.items():
        metrics = spine.windows[key].get("ALL", Metrics())
        if not (metrics.impressions and metrics.installs and metrics.spend):
            rows.append([window.label, "-", "-", "skip (no volume)"])
            continue
        cpi_pred = safe_div(metrics.cpm, metrics.ipm)
        ipm_pred = (metrics.ctr or 0) * (metrics.cvr or 0) * 1000.0
        cpi_err = abs((cpi_pred or 0) - (metrics.cpi or 0)) / max(metrics.cpi or 1e-9, 1e-9)
        ipm_err = abs(ipm_pred - (metrics.ipm or 0)) / max(metrics.ipm or 1e-9, 1e-9)
        rows.append(
            [
                window.label,
                f"{cpi_err * 100:.3f}%",
                f"{ipm_err * 100:.3f}%",
                "PASS" if cpi_err < 0.01 and ipm_err < 0.01 else "CHECK",
            ]
        )
    lines.extend(table(["window", "CPI err", "IPM err", "status"], rows))
    return lines


def attribution_lines(spine: LoadResult, windows: dict[str, Window], comparisons: list[str]) -> list[str]:
    lines = []
    period = windows["period"]
    period_metrics = spine.windows["period"].get("ALL", Metrics())
    for comp in comparisons:
        ref_window = windows[comp]
        ref_metrics = spine.windows[comp].get("ALL", Metrics())
        per_day = period.days != ref_window.days
        basis = "daily avg" if per_day else "total"
        period_spend = period_metrics.spend / period.days if per_day else period_metrics.spend
        ref_spend = ref_metrics.spend / ref_window.days if per_day else ref_metrics.spend
        period_install = period_metrics.installs / period.days if per_day else period_metrics.installs
        ref_install = ref_metrics.installs / ref_window.days if per_day else ref_metrics.installs

        spend_effect = ln_ratio(period_spend, ref_spend)
        cpi_effect = ln_ratio(period_metrics.cpi, ref_metrics.cpi)
        install_observed = ln_ratio(period_install, ref_install)
        lines.append("")
        lines.append(f"INSTALL ATTRIBUTION vs {ref_window.label} ({ref_window.text()}) — log shares, basis={basis}")
        if None in (spend_effect, cpi_effect, install_observed):
            lines.append("  skipped: non-positive spend / install / CPI in one window")
        else:
            lines.extend(
                table(
                    ["component", "value"],
                    [
                        ["Spend effect (buy more/less)", f"{spend_effect * 100:+.2f}%"],
                        ["CPI effect (efficiency)", f"{-cpi_effect * 100:+.2f}%"],
                        ["Sum", f"{(spend_effect - cpi_effect) * 100:+.2f}%"],
                        ["Observed install log change", f"{install_observed * 100:+.2f}%"],
                        ["Observed install arithmetic", fmt_delta(pct_change(period_install, ref_install))],
                    ],
                )
            )

        cpm_effect = ln_ratio(period_metrics.cpm, ref_metrics.cpm)
        ipm_effect = ln_ratio(period_metrics.ipm, ref_metrics.ipm)
        cpi_observed = ln_ratio(period_metrics.cpi, ref_metrics.cpi)
        lines.append("")
        lines.append(f"CPI ATTRIBUTION vs {ref_window.label} — CPI = CPM / IPM (log shares)")
        if None in (cpm_effect, ipm_effect, cpi_observed):
            lines.append("  skipped: non-positive CPM / IPM / CPI in one window")
        else:
            sub = []
            ctr_effect = ln_ratio(period_metrics.ctr, ref_metrics.ctr)
            cvr_effect = ln_ratio(period_metrics.cvr, ref_metrics.cvr)
            if ctr_effect is not None and cvr_effect is not None:
                sub = [
                    ["  of which CTR effect [all clicks — weak]", f"{-ctr_effect * 100:+.2f}%"],
                    ["  of which CVR effect [all clicks — weak]", f"{-cvr_effect * 100:+.2f}%"],
                ]
            lines.extend(
                table(
                    ["component", "value"],
                    [
                        ["CPM effect (auction price)", f"{cpm_effect * 100:+.2f}%"],
                        ["IPM effect (yield)", f"{-ipm_effect * 100:+.2f}%"],
                        *sub,
                        ["Sum", f"{(cpm_effect - ipm_effect) * 100:+.2f}%"],
                        ["Observed CPI log change", f"{cpi_observed * 100:+.2f}%"],
                    ],
                )
            )
    return lines


def breakdown_table(
    result: LoadResult,
    windows: dict[str, Window],
    comparisons: list[str],
    *,
    title: str,
    dimension: str,
    min_impressions: float = 300.0,
    min_spend_share: float = 0.05,
    min_spend_abs: float | None = None,  # None = lấy từ ENGINE_PARAMS (một nguồn duy nhất)
) -> list[str]:
    """Cost-weighted breakdown: rank by spend, gate recommendations by materiality.

    A group only earns an action if it carries real money (>= min_spend_share of the
    window's spend, or >= min_spend_abs in absolute terms). Everything else is printed
    for completeness but tagged [immaterial] — a bad rate on 0.5% of spend is not a
    finding, it is noise.
    """
    if min_spend_abs is None:
        min_spend_abs = ENGINE_PARAMS["min_spend_abs"]
    period = windows["period"]
    period_groups = result.windows.get("period", {})
    if not period_groups:
        return ["", f"{title}: no rows in period"]
    total_spend = sum(metrics.spend for metrics in period_groups.values())
    total_impr = sum(metrics.impressions for metrics in period_groups.values())

    def is_material(metrics: Metrics) -> bool:
        share = safe_div(metrics.spend, total_spend) or 0.0
        return share >= min_spend_share or metrics.spend >= min_spend_abs

    material = {name: m for name, m in period_groups.items() if is_material(m)}
    best_cpi = min(
        (m.cpi for m in material.values() if m.cpi and m.installs > 0),
        default=None,
    )

    headers = [
        dimension,
        "spend",
        "spend share",
        "impr share",
        "install/day",
        "IPM",
        "CPI",
        "CTR all",
        "CTR link",
        "money at stake",
    ]
    for comp in comparisons:
        headers.extend([f"IPM {windows[comp].label}", f"CPI {windows[comp].label}"])
    rows = []
    ordered = sorted(period_groups.items(), key=lambda item: -item[1].spend)
    for name, metrics in ordered:
        if metrics.impressions < min_impressions and metrics.spend <= 0:
            continue
        tags = []
        if not is_material(metrics):
            tags.append("immaterial")
        if metrics.impressions < 1000:
            tags.append("low-n")
        label = name + (f" [{'|'.join(tags)}]" if tags else "")
        stake = None
        if best_cpi and metrics.cpi and metrics.cpi > best_cpi and is_material(metrics):
            stake = metrics.spend * (1.0 - best_cpi / metrics.cpi)
        row = [
            label,
            fmt_vnd(metrics.spend),
            fmt_pct(safe_div(metrics.spend, total_spend)),
            fmt_pct(safe_div(metrics.impressions, total_impr)),
            fmt_number(metrics.installs / period.days, 1),
            fmt_number(metrics.ipm, 2) if metrics.ipm is not None else "-",
            fmt_vnd(metrics.cpi),
            fmt_pct(metrics.ctr),
            fmt_pct(metrics.ctr_link) if metrics.link_clicks else "-",
            fmt_vnd(stake) if stake and stake > 0 else "-",
        ]
        for comp in comparisons:
            ref = result.windows.get(comp, {}).get(name)
            row.append(fmt_number(ref.ipm, 2) if ref and ref.ipm is not None else "-")
            row.append(fmt_vnd(ref.cpi) if ref else "-")
        rows.append(row)
    lines = ["", title]
    lines.extend(table(headers, rows))
    material_spend = sum(m.spend for m in material.values())
    lines.append(
        f"  materiality gate: {len(material)}/{len(period_groups)} {dimension} carry "
        f"{fmt_pct(safe_div(material_spend, total_spend))} of spend "
        f"(threshold: >={min_spend_share * 100:.0f}% share or >={min_spend_abs:,.0f} {CURRENCY}). "
        f"[immaterial] rows are shown for completeness only — do NOT rank them, do NOT propose actions on them."
    )
    if best_cpi:
        lines.append(
            f"  'money at stake' = spend x (1 - best material CPI / this CPI), best = {fmt_vnd(best_cpi)} {CURRENCY}. "
            "This is the theoretical ceiling of the saving, not a forecast — use it to order the work by money, "
            "not by how bad the rate looks."
        )
    return lines


def shift_share_lines(
    result: LoadResult,
    windows: dict[str, Window],
    comparisons: list[str],
    *,
    dimension: str,
) -> list[str]:
    """Split total IPM change into within-group (rate) and mix (reallocation)."""
    lines = []
    period_groups = result.windows.get("period", {})
    for comp in comparisons:
        ref_groups = result.windows.get(comp, {})
        if not period_groups or not ref_groups:
            continue
        period_total = sum(metrics.impressions for metrics in period_groups.values())
        ref_total = sum(metrics.impressions for metrics in ref_groups.values())
        if not period_total or not ref_total:
            continue
        names = sorted(set(period_groups) | set(ref_groups))
        within = 0.0
        mix = 0.0
        entry_exit = 0.0
        detail = []
        for name in names:
            cur = period_groups.get(name, Metrics())
            ref = ref_groups.get(name, Metrics())
            w_cur = cur.impressions / period_total
            w_ref = ref.impressions / ref_total
            ipm_cur = cur.ipm or 0.0
            ipm_ref = ref.ipm or 0.0
            in_both = cur.impressions > 0 and ref.impressions > 0
            if in_both:
                within_part = ((w_cur + w_ref) / 2.0) * (ipm_cur - ipm_ref)
                mix_part = ((ipm_cur + ipm_ref) / 2.0) * (w_cur - w_ref)
                entry_part = 0.0
                within += within_part
                mix += mix_part
            else:
                # present in only one window: the within/mix split would be arbitrary,
                # so book the whole contribution as entry/exit.
                within_part = 0.0
                mix_part = 0.0
                entry_part = w_cur * ipm_cur - w_ref * ipm_ref
                entry_exit += entry_part
            if abs(within_part) + abs(mix_part) + abs(entry_part) > 0.01:
                detail.append(
                    [
                        name if in_both else f"{name} (entry/exit)",
                        f"{w_ref * 100:.1f}% -> {w_cur * 100:.1f}%",
                        f"{ipm_ref:.2f} -> {ipm_cur:.2f}",
                        f"{within_part:+.2f}",
                        f"{mix_part:+.2f}",
                        f"{entry_part:+.2f}",
                    ]
                )
        ipm_cur_total = safe_div(
            sum(metrics.installs for metrics in period_groups.values()) * 1000.0, period_total
        ) or 0.0
        ipm_ref_total = safe_div(sum(metrics.installs for metrics in ref_groups.values()) * 1000.0, ref_total) or 0.0
        lines.append("")
        lines.append(
            f"IPM SHIFT-SHARE by {dimension} vs {windows[comp].label}: "
            f"IPM {ipm_ref_total:.2f} -> {ipm_cur_total:.2f} "
            f"(delta {ipm_cur_total - ipm_ref_total:+.2f} = within {within:+.2f} + mix {mix:+.2f} "
            f"+ entry/exit {entry_exit:+.2f})"
        )
        if detail:
            detail.sort(key=lambda row: -(abs(float(row[3])) + abs(float(row[4])) + abs(float(row[5]))))
            lines.extend(
                table([dimension, "impr share", "IPM", "within", "mix", "entry/exit"], detail[:12])
            )
    return lines


def non_install_lines(
    engagement: LoadResult | None,
    spine_non_install: LoadResult,
    windows: dict[str, Window],
    comparisons: list[str],
) -> list[str]:
    period = windows["period"]
    lines = ["", "NON-INSTALL (brand / engagement / traffic) — no CPI, no install CVR"]
    period_groups = spine_non_install.windows.get("period", {})
    spend_total = sum(metrics.spend for metrics in period_groups.values())
    impr_total = sum(metrics.impressions for metrics in period_groups.values())
    lines.append(
        f"  spine: spend {fmt_vnd(spend_total)} {CURRENCY} | impressions {fmt_number(impr_total)} "
        f"| rows {spine_non_install.matched_rows}"
    )
    if engagement is None:
        lines.append(
            "  engagement results unavailable: no meta_engagement_daily_*.csv covering this window. "
            "Run: python scripts/meta_ads_pull.py --extras engagement --start <s> --end <e>"
        )
        lines.append(
            "  NOTE: the spine `conversion` column holds app-install actions only after "
            f"{API_CUTOFF.isoformat()} -> it is 0 for non-install campaigns. Do NOT read it as engagement."
        )
        return lines
    groups = engagement.windows.get("period", {})
    if not groups:
        lines.append("  no non-install campaign rows in the engagement file for this window")
        return lines
    totals = NonInstallMetrics()
    rows = []
    for name, metrics in sorted(groups.items(), key=lambda item: -item[1].spend):
        totals.spend += metrics.spend
        totals.impressions += metrics.impressions
        totals.reach += metrics.reach
        totals.link_clicks += metrics.link_clicks
        totals.engagement += metrics.engagement
        totals.video_3s += metrics.video_3s
        totals.thruplay += metrics.thruplay
        totals.video_plays += metrics.video_plays
        totals.video_p50 += metrics.video_p50
        totals.video_p100 += metrics.video_p100
        totals.landing_page_views += metrics.landing_page_views
        if metrics.spend <= 0 and metrics.impressions <= 0:
            continue
        rows.append(
            [
                name[:46],
                fmt_vnd(metrics.spend),
                fmt_number(metrics.impressions),
                fmt_number(metrics.reach),
                fmt_number(metrics.frequency, 2) if metrics.frequency else "-",
                fmt_vnd(metrics.cpm),
                fmt_pct(metrics.ctr_link),
                fmt_vnd(metrics.cost_per_link_click),
                fmt_number(metrics.engagement),
                fmt_vnd(metrics.cpe),
                fmt_number(metrics.landing_page_views),
            ]
        )
    headers = ["campaign", "spend", "impr", "reach", "freq", "CPM", "CTR link", "cost/link click", "engagement", "CPE", "LPV"]
    lines.extend(table(headers, rows))

    video_rows = []
    for name, metrics in sorted(groups.items(), key=lambda item: -item[1].video_plays):
        if metrics.video_plays <= 0:
            continue
        video_rows.append(
            [
                name[:46] + ("" if metrics.video_plays >= 1000 else " [low-n]"),
                fmt_number(metrics.video_plays),
                fmt_pct(metrics.view_3s_rate),
                fmt_pct(metrics.hold_p50_rate),
                fmt_pct(metrics.thruplay_rate),
                fmt_pct(metrics.completion_rate),
                fmt_vnd(metrics.cost_per_video_3s),
            ]
        )
    if video_rows:
        lines.append("")
        lines.append(
            "  VIDEO ENGAGEMENT (campaign level) — 3s view rate is the hook proxy "
            "(Meta returns no watched_2s here); per-second hook/drop needs the retention curve"
        )
        lines.extend(
            table(
                ["campaign", "video plays", "3s view rate", "p50 (hold)", "ThruPlay rate", "completion", "cost/3s view"],
                video_rows,
            )
        )
    else:
        lines.append(
            "  video engagement: no video plays in this window -> creative here is static/image; "
            "hook/hold/retention do not apply, judge by CTR link + CPE + reach/frequency"
        )
    for comp in comparisons:
        ref_groups = engagement.windows.get(comp, {})
        if not ref_groups:
            continue
        ref = NonInstallMetrics()
        for metrics in ref_groups.values():
            ref.spend += metrics.spend
            ref.impressions += metrics.impressions
            ref.link_clicks += metrics.link_clicks
            ref.engagement += metrics.engagement
        ref_window = windows[comp]
        per_day = period.days != ref_window.days
        cur_spend = totals.spend / period.days if per_day else totals.spend
        ref_spend = ref.spend / ref_window.days if per_day else ref.spend
        lines.append(
            f"  vs {ref_window.label}: spend {fmt_delta(pct_change(cur_spend, ref_spend))} | "
            f"CPM {fmt_delta(pct_change(totals.cpm, ref.cpm))} | "
            f"CTR link {fmt_delta(pct_change(totals.ctr_link, ref.ctr_link))} | "
            f"CPE {fmt_delta(pct_change(totals.cpe, ref.cpe))}"
        )
    return lines


def gate_lines(
    spine: LoadResult,
    windows: dict[str, Window],
    *,
    market: str,
    platform: str,
    row_type: str,
    placement: LoadResult | None,
    engagement: LoadResult | None,
) -> list[str]:
    lines = ["", "DATA INTEGRITY GATE"]
    period = windows["period"]
    lines.append(
        f"  spine: {rel_path(spine.path)} | rows in file {spine.raw_rows} | matched {spine.matched_rows} "
        f"| file coverage {spine.file_min}..{spine.file_max}"
    )
    if spine.file_max and spine.file_max < period.end:
        lines.append(
            f"  [WARN] file ends {spine.file_max} but period ends {period.end} -> period is PARTIAL. "
            "Refresh: python scripts/meta_ads_pull.py --end <today>"
        )
    if spine.file_max and (spine.file_max - period.end).days < FRESHNESS_LAG_DAYS:
        lines.append(
            f"  [WARN] the window ends within {FRESHNESS_LAG_DAYS} days of the last pulled date ({spine.file_max}) "
            "-> the tail sits inside Meta's SKAN/modeled reporting lag and will revise upward. "
            "Do not read the tail as a trend or a kill signal."
        )
    for key, window in windows.items():
        if window.start <= API_CUTOFF <= window.end:
            lines.append(
                f"  [WARN] window {window.label} ({window.text()}) crosses the {API_CUTOFF.isoformat()} basis change "
                "(frozen manual baseline -> API pull): row granularity and non-install `conversion` semantics differ."
            )
        elif window.end <= API_CUTOFF:
            lines.append(
                f"  [NOTE] window {window.label} is entirely pre-{API_CUTOFF.isoformat()} (frozen baseline): "
                "non-install `conversion` there holds objective results (reach/clicks), not installs."
            )
    metrics = spine.windows["period"].get("ALL", Metrics())
    if metrics.rows:
        lines.append(
            f"  rows with spend>0 and install=0: {metrics.zero_install_rows}/{metrics.rows} "
            f"({metrics.zero_install_rows / metrics.rows * 100:.0f}%) -> row-level CPI is meaningless; "
            "always aggregate first, never average the CSV `cpi` column"
        )
    lines.append(
        "  install volume basis: Meta self-reported/SKAN attribution (inflated vs MMP — TW Q2/2026 +62%). "
        "Use BM/MMP as truth for absolute volume; read Meta for structure (placement/campaign mix, IPM, CPM)."
    )
    if placement is not None:
        lines.append(f"  placement: {rel_path(placement.path)} | matched {placement.matched_rows}")
        for note in placement.notes:
            lines.append(f"    {note}")
        for warning in placement.warnings:
            lines.append(f"    [WARN] {warning}")
        if placement.file_min and placement.file_min > period.start:
            lines.append(
                f"    [WARN] placement file starts {placement.file_min} > period start {period.start} -> partial cover"
            )
    else:
        lines.append(
            "  placement: not loaded (no file covering the window). Run: "
            "python scripts/meta_ads_pull.py --extras placement --start <s> --end <e>"
        )
    if engagement is not None:
        lines.append(f"  engagement: {rel_path(engagement.path)} | matched {engagement.matched_rows}")
    lines.append(f"  scope: market={market} platform={platform} type={row_type} currency={CURRENCY}")
    return lines


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Meta Ads funnel decomposition (IPM-first).")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--market", required=True, help="Market code (JP/VN/TW/ID/US/...) or 'all'")
    parser.add_argument("--platform", default="all", choices=["all", "iOS", "Android"])
    parser.add_argument("--period", required=True, help="YYYY-MM | YYYY-Qn | YYYY | YYYY-MM-DD:YYYY-MM-DD")
    parser.add_argument("--compare", default="both", choices=["both", "pop", "yoy", "none"])
    parser.add_argument("--by-campaign", action="store_true", help="Per-campaign table + IPM shift-share")
    parser.add_argument("--by-placement", action="store_true", help="Per-placement table + IPM shift-share")
    parser.add_argument("--by-platform", action="store_true", help="Per-platform (iOS/Android) table")
    parser.add_argument("--non-install", action="store_true", help="Add the non-install (brand/engagement) block")
    parser.add_argument(
        "--min-spend-share",
        type=float,
        default=0.05,
        help="Materiality gate: a group needs this share of window spend to earn an action (default 0.05).",
    )
    parser.add_argument(
        "--min-spend-abs",
        type=float,
        default=ENGINE_PARAMS["min_spend_abs"],
        help=f"Materiality gate: absolute spend ({CURRENCY}) that also qualifies a group (default 1,000,000).",
    )
    parser.add_argument("--spine", help="Override spine CSV path")
    parser.add_argument("--placement-file", help="Override placement CSV path")
    parser.add_argument("--engagement-file", help="Override engagement CSV path")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    windows = derive_windows(args.period, "none" if args.compare == "none" else args.compare)
    comparisons = [key for key in ("pop", "yoy") if key in windows]

    spine_path = resolve_path(args.spine) if args.spine else DEFAULT_SPINE
    if not spine_path.exists():
        raise SystemExit(f"Meta spine not found: {spine_path}")

    spine = load_spine(
        spine_path, windows, market=args.market, platform=args.platform, row_type="install", group_by="ALL"
    )

    placement = None
    if args.by_placement:
        placement_path = resolve_path(args.placement_file) if args.placement_file else auto_pick_extras("placement", windows)
        if placement_path and Path(placement_path).exists():
            shares = campaign_market_shares(spine_path, windows, row_type="install")
            placement = load_placement(
                Path(placement_path), windows, market=args.market, platform=args.platform, shares=shares
            )

    engagement = None
    spine_non_install = None
    if args.non_install:
        spine_non_install = load_spine(
            spine_path, windows, market=args.market, platform=args.platform, row_type="non_install", group_by="ALL"
        )
        engagement_path = (
            resolve_path(args.engagement_file) if args.engagement_file else auto_pick_extras("engagement", windows)
        )
        if engagement_path and Path(engagement_path).exists():
            engagement = load_engagement(Path(engagement_path), windows, market=args.market)

    out: list[str] = []
    out.append("META ADS FUNNEL DECOMPOSITION")
    out.append(f"scope: market={args.market} platform={args.platform} period={windows['period'].text()}")
    for comp in comparisons:
        out.append(f"  compare {windows[comp].label}: {windows[comp].text()}")
    out.append("identities: Install = Impr x IPM/1000 | CPI = CPM / IPM | IPM = CTR x CVR x 1000 (clicks unreliable)")
    out.extend(gate_lines(
        spine,
        windows,
        market=args.market,
        platform=args.platform,
        row_type="install",
        placement=placement,
        engagement=engagement,
    ))
    out.extend(funnel_table(spine, windows, comparisons))
    out.extend(identity_lines(spine, windows))
    if comparisons:
        out.extend(attribution_lines(spine, windows, comparisons))

    if args.by_platform:
        by_platform = load_spine(
            spine_path, windows, market=args.market, platform=args.platform, row_type="install", group_by="platform"
        )
        out.extend(breakdown_table(by_platform, windows, comparisons, title="PLATFORM TABLE", dimension="platform", min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs))
        out.extend(shift_share_lines(by_platform, windows, comparisons, dimension="platform"))

    if args.by_campaign:
        by_campaign = load_spine(
            spine_path, windows, market=args.market, platform=args.platform, row_type="install", group_by="campaign"
        )
        out.extend(breakdown_table(by_campaign, windows, comparisons, title="CAMPAIGN TABLE", dimension="campaign", min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs))
        out.extend(shift_share_lines(by_campaign, windows, comparisons, dimension="campaign"))

    if args.by_placement:
        if placement is None:
            out.append("")
            out.append(
                "PLACEMENT TABLE: no placement CSV covering this window. Run "
                "`python scripts/meta_ads_pull.py --extras placement --start <s> --end <e>` first."
            )
        else:
            out.extend(breakdown_table(placement, windows, comparisons, title="PLACEMENT TABLE", dimension="placement", min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs))
            out.extend(shift_share_lines(placement, windows, comparisons, dimension="placement"))
            out.append("")
            out.append(
                "  read placement CTR against IPM: high CTR + low IPM = cheap clicks, not demand "
                "(Feed/Audience Network pattern). Rank placements by IPM and CPI, never by CTR."
            )
            out.append(
                "  placement IS a lever: IPM/CPI here are install-based (our MMP-reconcilable outcome), so they ARE "
                "comparable across Meta placements -> shift budget on them. Only the view metrics (hook/hold/"
                "ThruPlay) are environment-dependent and must not be compared across placements. If a placement is "
                "off-platform (Audience Network) and you need proof, split one ad set per placement with the SAME "
                "creative + bid and score both on installs."
            )

    if args.non_install and spine_non_install is not None:
        out.extend(non_install_lines(engagement, spine_non_install, windows, comparisons))

    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
