#!/usr/bin/env python3
"""Deterministic TikTok Ads funnel decomposition CLI.

Same skeleton as scripts/meta_ads_funnel_decomp.py (IPM-first for install) plus the
video-native metric set TikTok actually returns:

    Install = Impression x IPM / 1000
    CPI     = CPM / IPM
    Hook    = watched_2s / video_plays        (TikTok DOES return watched_2s)
    Hold    = views_p50 / video_plays, views_p100 / video_plays, avg play seconds

Two hard rules encoded here:
  * `conversion` in TikTok reports = the campaign objective's optimisation event.
    Only APP_PROMOTION campaigns produce installs -> IPM/CPI are computed for those
    rows ONLY. TRAFFIC / WEB_CONVERSIONS / VIDEO_VIEWS / REACH get the non-install
    metric set (CPM, CTR, cost per result, hook/hold, reach).
  * market and platform come from the API breakdown files, never from the campaign
    name. The spine guesses both from the name (platform silently defaults to
    Android): measured 25/06-22/07/2026 the spine said 100% Android while the API
    reported 67% iPhone.

Reads CSV only (CSV-first). Stdlib only (zero-setup).

  python scripts/tiktok_ads_funnel_decomp.py --market JP --period 2026-06 --compare pop --by-placement
  python scripts/tiktok_ads_funnel_decomp.py --market all --period 2026-07-01:2026-07-22 --by-platform --by-campaign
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
EXTRAS_DIR = raw_dir("UA", "Paid Ads", "TikTok", code=PROJECT)
SPINE = paid_spine_read_path("tiktok", PROJECT)
ENGINE_CHANNEL = "tiktok_ads"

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
FRESHNESS_LAG_DAYS = 3  # TikTok SKAN + self-attribution: tail revises

PLATFORM_MAP = {"IPHONE": "iOS", "IPAD": "iOS", "ANDROID": "Android"}
INSTALL_OBJECTIVES = {"APP_PROMOTION", "APP_INSTALL", "APP_INSTALLS"}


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
    spend: float = 0.0
    impressions: float = 0.0
    clicks: float = 0.0
    conversions: float = 0.0
    reach: float = 0.0
    plays: float = 0.0
    watched_2s: float = 0.0
    watched_6s: float = 0.0
    p50: float = 0.0
    p100: float = 0.0
    engaged_view: float = 0.0
    play_seconds: float = 0.0
    rows: int = 0

    @property
    def cpm(self):
        return safe_div(self.spend * 1000.0, self.impressions)

    @property
    def ctr(self):
        return safe_div(self.clicks, self.impressions)

    @property
    def ipm(self):
        return safe_div(self.conversions * 1000.0, self.impressions)

    @property
    def cost_per_conv(self):
        return safe_div(self.spend, self.conversions)

    @property
    def frequency(self):
        return safe_div(self.impressions, self.reach)

    @property
    def hook_2s(self):
        return safe_div(self.watched_2s, self.plays)

    @property
    def view_6s(self):
        return safe_div(self.watched_6s, self.plays)

    @property
    def hold_p50(self):
        return safe_div(self.p50, self.plays)

    @property
    def completion(self):
        return safe_div(self.p100, self.plays)

    @property
    def avg_play(self):
        return safe_div(self.play_seconds, self.plays)


@dataclass
class LoadResult:
    path: Path | None = None
    windows: dict = field(default_factory=dict)
    file_min: dt.date | None = None
    file_max: dt.date | None = None
    raw_rows: int = 0
    matched_rows: int = 0
    objectives: dict = field(default_factory=dict)
    warnings: list = field(default_factory=list)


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
    text = str(value).strip()
    if re.fullmatch(r"\d{4}-\d{2}", text):
        year, month = (int(part) for part in text.split("-"))
        return dt.date(year, month, 1), dt.date(year, month, last_day(year, month)), True
    match = re.fullmatch(r"(\d{4})-[Qq]([1-4])", text)
    if match:
        year, quarter = int(match.group(1)), int(match.group(2))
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
            previous_month = add_months(start, -1)
            pop_end = dt.date(previous_month.year, previous_month.month, last_day(previous_month.year, previous_month.month))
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


def auto_pick_extras(mode: str, windows: dict[str, Window]) -> Path | None:
    if not EXTRAS_DIR.exists():
        return None
    best: tuple[int, Path] | None = None
    period = windows["period"]
    # Mã sản phẩm ĐÓNG VÀO mẫu chứ không để `*`: thư mục đã product-scoped, nhưng một
    # file của sản phẩm khác lạc vào đây thì mẫu lỏng sẽ nhặt luôn mà không ai thấy.
    for path in EXTRAS_DIR.glob(f"tiktok_{mode}_daily_{PROJECT}_*_*.csv"):
        match = re.search(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", path.name)
        if not match:
            continue
        start = dt.date.fromisoformat(match.group(1))
        end = dt.date.fromisoformat(match.group(2))
        overlap = (min(end, period.end) - max(start, period.start)).days + 1
        if overlap <= 0:
            continue
        if best is None or overlap > best[0] or (overlap == best[0] and path.name > best[1].name):
            best = (overlap, path)
    return best[1] if best else None


def is_install_objective(objective: str) -> bool:
    return str(objective or "").strip().upper() in INSTALL_OBJECTIVES


def load_extras(
    path: Path,
    windows: dict[str, Window],
    *,
    dim_column: str,
    market: str,
    platform: str,
    row_type: str,
    group_by: str,
) -> LoadResult:
    """group_by: 'ALL' | 'dim' | 'campaign' | 'objective'."""
    result = LoadResult(path=path, windows={key: {} for key in windows})
    dates: list[dt.date] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        has_dim = dim_column in (reader.fieldnames or [])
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
            objective = str(raw.get("objective") or "")
            install_row = is_install_objective(objective)
            if row_type == "install" and not install_row:
                continue
            if row_type == "non_install" and install_row:
                continue
            dim_value = str(raw.get(dim_column) or "") if has_dim else ""
            if dim_column == "country_code" and market != "all" and dim_value.upper() != market.upper():
                continue
            if dim_column == "platform" and platform != "all":
                if PLATFORM_MAP.get(dim_value.upper(), dim_value) != platform:
                    continue
            result.matched_rows += 1
            result.objectives[objective] = result.objectives.get(objective, 0) + 1
            if group_by == "dim":
                name = dim_value or "(unknown)"
                if dim_column == "platform":
                    name = f"{dim_value} -> {PLATFORM_MAP.get(dim_value.upper(), '?')}"
            elif group_by == "campaign":
                name = str(raw.get("campaign_name") or "(unnamed)")
            elif group_by == "objective":
                name = objective or "(unknown)"
            else:
                name = "ALL"
            bucket = result.windows[window_key].setdefault(name, Metrics())
            plays = to_float(raw.get("video_plays"))
            bucket.spend += to_float(raw.get("spend"))
            bucket.impressions += to_float(raw.get("impression"))
            bucket.clicks += to_float(raw.get("click"))
            bucket.conversions += to_float(raw.get("conversion"))
            bucket.reach += to_float(raw.get("reach"))
            bucket.plays += plays
            bucket.watched_2s += to_float(raw.get("watched_2s"))
            bucket.watched_6s += to_float(raw.get("watched_6s"))
            bucket.p50 += to_float(raw.get("views_p50"))
            bucket.p100 += to_float(raw.get("views_p100"))
            bucket.engaged_view += to_float(raw.get("engaged_view"))
            bucket.play_seconds += to_float(raw.get("avg_play_s")) * plays
            bucket.rows += 1
    if dates:
        result.file_min = min(dates)
        result.file_max = max(dates)
    return result


def fmt_number(value, digits=0):
    if value is None:
        return "-"
    return f"{value:,.{digits}f}"


def fmt_vnd(value):
    return "-" if value is None else f"{value:,.0f}"


def fmt_pct(value):
    return "-" if value is None else f"{value * 100:.2f}%"


def fmt_delta(value):
    return "-" if value is None else f"{value * 100:+.1f}%"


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


def metric_rows(kind: str) -> list[tuple[str, str, bool]]:
    """(label, attribute, per_day)"""
    common = [
        ("Spend total", "spend", False),
        ("Spend/day", "spend", True),
        ("Impressions total", "impressions", False),
        ("Impressions/day", "impressions", True),
        ("CPM", "cpm", False),
        ("CTR", "ctr", False),
        ("Reach", "reach", False),
        ("Frequency", "frequency", False),
    ]
    if kind == "install":
        return common + [
            ("Installs total", "conversions", False),
            ("Installs/day", "conversions", True),
            ("IPM (install/1k impr)", "ipm", False),
            ("CPI", "cost_per_conv", False),
        ]
    return common + [
        ("Results total (objective event)", "conversions", False),
        ("Cost per result", "cost_per_conv", False),
        ("Result/1k impr", "ipm", False),
    ]


VOLUME_ATTRS = {"spend", "impressions", "conversions", "reach"}


def funnel_table(result: LoadResult, windows: dict[str, Window], comparisons: list[str], kind: str) -> list[str]:
    period = windows["period"]
    current = result.windows["period"].get("ALL", Metrics())
    headers = ["metric", period.label]
    for key in comparisons:
        headers.extend([windows[key].label, f"{windows[key].label} delta"])
    rows = []
    for label, attr, per_day in metric_rows(kind):
        def value_for(metrics: Metrics, window: Window, normalize: bool):
            raw = getattr(metrics, attr)
            if raw is None:
                return None
            if attr in VOLUME_ATTRS and normalize:
                return raw / window.days
            return raw

        def fmt(value):
            if attr in {"ctr"}:
                return fmt_pct(value)
            if attr in {"cpm", "cost_per_conv", "spend"}:
                return fmt_vnd(value)
            if attr in {"ipm", "frequency"}:
                return fmt_number(value, 2)
            return fmt_number(value, 1 if per_day else 0)

        row = [label, fmt(value_for(current, period, per_day))]
        for comp in comparisons:
            ref_window = windows[comp]
            ref = result.windows[comp].get("ALL", Metrics())
            normalize = per_day or (attr in VOLUME_ATTRS and period.days != ref_window.days)
            row.append(fmt(value_for(ref, ref_window, per_day)))
            row.append(fmt_delta(pct_change(value_for(current, period, normalize), value_for(ref, ref_window, normalize))))
        rows.append(row)
    title = "INSTALL FUNNEL" if kind == "install" else "NON-INSTALL FUNNEL (objective events — NOT installs)"
    lines = ["", f"{title} — {period.text()}  [{CURRENCY}]"]
    lines.extend(table(headers, rows))
    return lines


def video_table(result: LoadResult, windows: dict[str, Window], comparisons: list[str], *, dimension: str) -> list[str]:
    period_groups = result.windows.get("period", {})
    rows = []
    for name, metrics in sorted(period_groups.items(), key=lambda item: -item[1].plays):
        if metrics.plays <= 0:
            continue
        label = name if metrics.plays >= 1000 else f"{name} [low-n]"
        row = [
            label,
            fmt_number(metrics.plays),
            fmt_pct(metrics.hook_2s),
            fmt_pct(metrics.view_6s),
            fmt_pct(metrics.hold_p50),
            fmt_pct(metrics.completion),
            fmt_number(metrics.avg_play, 2),
        ]
        for comp in comparisons:
            ref = result.windows.get(comp, {}).get(name)
            row.append(fmt_pct(ref.hook_2s) if ref else "-")
            row.append(fmt_pct(ref.hold_p50) if ref else "-")
        rows.append(row)
    if not rows:
        return ["", f"VIDEO ENGAGEMENT by {dimension}: no video plays in period (creative is static)"]
    headers = [dimension, "plays", "hook 2s", "6s view", "hold p50", "completion", "avg play (s)"]
    for comp in comparisons:
        headers.extend([f"hook {windows[comp].label}", f"p50 {windows[comp].label}"])
    lines = ["", f"VIDEO ENGAGEMENT by {dimension} — hook = watched_2s/plays (TikTok returns 2s natively)"]
    lines.extend(table(headers, rows))
    return lines


def breakdown_table(
    result: LoadResult,
    windows: dict[str, Window],
    comparisons: list[str],
    *,
    title: str,
    dimension: str,
    kind: str,
    min_spend_share: float = 0.05,
    min_spend_abs: float | None = None,  # None = lấy từ ENGINE_PARAMS (một nguồn duy nhất)
) -> list[str]:
    """Cost-weighted breakdown: rank by spend, gate actions by materiality.

    A bad rate on 0.5% of spend is noise, not a finding. Groups below the gate are
    printed for completeness and tagged [immaterial].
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
    # Off-platform networks (Pangle, TopBuzz) run in a rewarded/interstitial environment:
    # their cost-per-result is NOT comparable with in-feed TikTok, so they must never
    # become the benchmark the other placements are measured against.
    off_platform = {"PANGLE", "TOPBUZZ"}

    def comparable(name: str) -> bool:
        if dimension != "placement":
            return True
        return not any(token in name.upper() for token in off_platform)

    benchmark_pool = {name: m for name, m in material.items() if comparable(name)}
    best_cost = min(
        (m.cost_per_conv for m in benchmark_pool.values() if m.cost_per_conv and m.conversions > 0),
        default=None,
    )
    excluded_benchmark = sorted(name for name in material if not comparable(name))

    result_label = "IPM" if kind == "install" else "result/1k"
    cost_label = "CPI" if kind == "install" else "cost/result"
    headers = [
        dimension,
        "spend",
        "spend share",
        "impr share",
        "CPM",
        "CTR",
        result_label,
        cost_label,
        "money at stake",
    ]
    for comp in comparisons:
        headers.extend([f"{result_label} {windows[comp].label}", f"{cost_label} {windows[comp].label}"])
    rows = []
    for name, metrics in sorted(period_groups.items(), key=lambda item: -item[1].spend):
        tags = []
        if not is_material(metrics):
            tags.append("immaterial")
        if metrics.impressions < 1000:
            tags.append("low-n")
        label = name + (f" [{'|'.join(tags)}]" if tags else "")
        stake = None
        if (
            best_cost
            and metrics.cost_per_conv
            and metrics.cost_per_conv > best_cost
            and is_material(metrics)
            and comparable(name)
        ):
            stake = metrics.spend * (1.0 - best_cost / metrics.cost_per_conv)
        row = [
            label,
            fmt_vnd(metrics.spend),
            fmt_pct(safe_div(metrics.spend, total_spend)),
            fmt_pct(safe_div(metrics.impressions, total_impr)),
            fmt_vnd(metrics.cpm),
            fmt_pct(metrics.ctr),
            fmt_number(metrics.ipm, 2),
            fmt_vnd(metrics.cost_per_conv),
            fmt_vnd(stake) if stake and stake > 0 else "-",
        ]
        for comp in comparisons:
            ref = result.windows.get(comp, {}).get(name)
            row.append(fmt_number(ref.ipm, 2) if ref else "-")
            row.append(fmt_vnd(ref.cost_per_conv) if ref else "-")
        rows.append(row)
    lines = ["", title]
    lines.extend(table(headers, rows))
    material_spend = sum(m.spend for m in material.values())
    lines.append(
        f"  materiality gate: {len(material)}/{len(period_groups)} {dimension} carry "
        f"{fmt_pct(safe_div(material_spend, total_spend))} of spend "
        f"(threshold: >={min_spend_share * 100:.0f}% share or >={min_spend_abs:,.0f} {CURRENCY}). "
        "[immaterial] rows are shown for completeness only — do NOT rank them, do NOT propose actions on them."
    )
    if best_cost:
        lines.append(
            f"  'money at stake' = spend x (1 - best comparable {cost_label} / this {cost_label}), "
            f"best = {fmt_vnd(best_cost)} {CURRENCY}. Ceiling of the saving, not a forecast — order work by money."
        )
    if excluded_benchmark:
        lines.append(
            f"  benchmark excludes {', '.join(excluded_benchmark)} (off-platform rewarded/interstitial network): "
            "platform-reported cost-per-result there is not comparable with in-feed."
        )
        lines.extend(
            placement_decision_lines(
                period_groups,
                windows,
                total_spend=total_spend,
                off_platform_names=excluded_benchmark,
                comparable_best=best_cost,
                cost_label=cost_label,
            )
        )
    return lines


def placement_decision_lines(
    period_groups: dict,
    windows: dict[str, Window],
    *,
    total_spend: float,
    off_platform_names: list[str],
    comparable_best: float | None,
    cost_label: str,
    results_per_arm: int = 100,
) -> list[str]:
    """Placement IS a lever we control -> produce the decision, not just a caveat.

    Platform-reported view/result metrics are not comparable between an off-platform
    rewarded network and in-feed, so the comparison is moved to a split test measured on
    an outcome WE own. This block sizes that test with the placement's own current rates.
    """
    period = windows["period"]
    lines = ["", "  PLACEMENT DECISION (off-platform network vs in-feed)"]
    rows = []
    for name in off_platform_names:
        metrics = period_groups.get(name)
        if metrics is None:
            continue
        share = safe_div(metrics.spend, total_spend) or 0.0
        daily_results = safe_div(metrics.conversions, period.days) or 0.0
        cost = metrics.cost_per_conv
        arm_cost = cost * results_per_arm if cost else None
        days = safe_div(results_per_arm, daily_results) if daily_results else None
        rows.append(
            [
                name,
                fmt_pct(share),
                fmt_vnd(metrics.spend),
                fmt_vnd(cost),
                fmt_vnd(comparable_best) if comparable_best else "-",
                fmt_vnd(arm_cost) if arm_cost else "-",
                f"{days:.1f}" if days else "-",
            ]
        )
    lines.extend(
        table(
            [
                "placement",
                "spend share",
                "spend at risk",
                f"reported {cost_label}",
                f"in-feed {cost_label}",
                f"test cost/arm ({results_per_arm} results)",
                "days/arm at current pace",
            ],
            rows,
        )
    )
    lines.append(
        "  How to decide (do NOT settle for 'compare it to itself'): split one campaign per placement "
        "(in-feed only vs off-platform only), SAME creative + SAME bid + SAME window, and score both arms on an "
        "outcome WE measure — install from MMP/BM, signup, or a GA4 event on our own page — not on platform "
        "view/result counts. Whichever arm wins on cost per OUR outcome gets the budget."
    )
    lines.append(
        "  'days/arm' is sized on the PLATFORM-reported event (shallow — engaged session / landing view). If the "
        "test is scored on a deeper event we own (signup, install, purchase), resize using that event's own rate: "
        "arm cost = deep-event cost x 100."
    )
    lines.append(
        "  Until that test exists, treat the off-platform share as unproven exposure: cap it rather than scale it "
        "(it cannot be ranked against in-feed on reported numbers alone)."
    )
    return lines


def attribution_lines(result: LoadResult, windows: dict[str, Window], comparisons: list[str]) -> list[str]:
    lines = []
    period = windows["period"]
    current = result.windows["period"].get("ALL", Metrics())
    for comp in comparisons:
        ref_window = windows[comp]
        ref = result.windows[comp].get("ALL", Metrics())
        per_day = period.days != ref_window.days
        basis = "daily avg" if per_day else "total"
        cur_spend = current.spend / period.days if per_day else current.spend
        ref_spend = ref.spend / ref_window.days if per_day else ref.spend
        cur_inst = current.conversions / period.days if per_day else current.conversions
        ref_inst = ref.conversions / ref_window.days if per_day else ref.conversions
        spend_effect = ln_ratio(cur_spend, ref_spend)
        cpi_effect = ln_ratio(current.cost_per_conv, ref.cost_per_conv)
        observed = ln_ratio(cur_inst, ref_inst)
        lines.append("")
        lines.append(f"INSTALL ATTRIBUTION vs {ref_window.label} ({ref_window.text()}) — log shares, basis={basis}")
        if None in (spend_effect, cpi_effect, observed):
            lines.append("  skipped: non-positive spend / install / CPI in one window")
        else:
            lines.extend(
                table(
                    ["component", "value"],
                    [
                        ["Spend effect", f"{spend_effect * 100:+.2f}%"],
                        ["CPI effect", f"{-cpi_effect * 100:+.2f}%"],
                        ["Sum", f"{(spend_effect - cpi_effect) * 100:+.2f}%"],
                        ["Observed install log change", f"{observed * 100:+.2f}%"],
                    ],
                )
            )
        cpm_effect = ln_ratio(current.cpm, ref.cpm)
        ipm_effect = ln_ratio(current.ipm, ref.ipm)
        cpi_observed = ln_ratio(current.cost_per_conv, ref.cost_per_conv)
        lines.append("")
        lines.append(f"CPI ATTRIBUTION vs {ref_window.label} — CPI = CPM / IPM (log shares)")
        if None in (cpm_effect, ipm_effect, cpi_observed):
            lines.append("  skipped: non-positive CPM / IPM / CPI in one window")
        else:
            lines.extend(
                table(
                    ["component", "value"],
                    [
                        ["CPM effect (auction price)", f"{cpm_effect * 100:+.2f}%"],
                        ["IPM effect (yield)", f"{-ipm_effect * 100:+.2f}%"],
                        ["Sum", f"{(cpm_effect - ipm_effect) * 100:+.2f}%"],
                        ["Observed CPI log change", f"{cpi_observed * 100:+.2f}%"],
                    ],
                )
            )
    return lines


def gate_lines(
    primary: LoadResult,
    windows: dict[str, Window],
    *,
    market: str,
    platform: str,
    sources: dict,
) -> list[str]:
    period = windows["period"]
    lines = ["", "DATA INTEGRITY GATE"]
    for mode, path in sources.items():
        lines.append(f"  {mode}: {rel_path(path) if path else 'not loaded'}")
    lines.append(
        f"  primary rows in file {primary.raw_rows} | matched {primary.matched_rows} "
        f"| file coverage {primary.file_min}..{primary.file_max}"
    )
    if primary.file_max and primary.file_max < period.end:
        lines.append(
            f"  [WARN] breakdown file ends {primary.file_max} but period ends {period.end} -> PARTIAL. "
            "Refresh: python scripts/tiktok_ads_pull.py --extras placement,geo,platform --start <s> --end <e>"
        )
    if primary.file_min and primary.file_min > period.start:
        lines.append(f"  [WARN] breakdown file starts {primary.file_min} > period start {period.start} -> PARTIAL")
    if primary.file_max and (primary.file_max - period.end).days < FRESHNESS_LAG_DAYS:
        lines.append(
            f"  [WARN] window ends within {FRESHNESS_LAG_DAYS} days of the last pulled date "
            "-> TikTok SKAN + self-attribution tail revises; do not read the tail as a trend"
        )
    if primary.objectives:
        listed = ", ".join(f"{key or '(unknown)'}={value}" for key, value in sorted(primary.objectives.items()))
        lines.append(f"  objectives in scope: {listed}")
        mixed = [key for key in primary.objectives if key and not is_install_objective(key)]
        if mixed and any(is_install_objective(key) for key in primary.objectives):
            lines.append(
                "  [WARN] scope mixes install and non-install objectives -> `conversion` is not the same event. "
                "Run install and non-install separately (--type)."
            )
    lines.append(
        "  market/platform read from the API breakdown, NOT from campaign names "
        "(spine guesses both; its platform silently defaults to Android)"
    )
    lines.append(
        "  Pangle (PLACEMENT_PANGLE) is a rewarded/interstitial network: 2s views and clicks there are "
        "not comparable with in-feed TikTok. Judge Pangle against itself, never blended."
    )
    lines.append(
        "  install volume basis: TikTok self-attribution + SKAN (can overcount) -> reconcile with BM/MMP "
        "before quoting absolute installs."
    )
    lines.append(f"  scope: market={market} platform={platform} currency={CURRENCY}")
    return lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="TikTok Ads funnel decomposition (objective-aware).")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--market", required=True, help="Market code (JP/VN/TH/...) or 'all'")
    parser.add_argument("--platform", default="all", choices=["all", "iOS", "Android"])
    parser.add_argument("--period", required=True, help="YYYY-MM | YYYY-Qn | YYYY | YYYY-MM-DD:YYYY-MM-DD")
    parser.add_argument("--compare", default="both", choices=["both", "pop", "yoy", "none"])
    parser.add_argument("--type", default="both", choices=["both", "install", "non_install"])
    parser.add_argument("--by-placement", action="store_true", help="TikTok vs Pangle vs other placements")
    parser.add_argument("--by-platform", action="store_true", help="Real IPHONE/IPAD/ANDROID split")
    parser.add_argument("--by-campaign", action="store_true")
    parser.add_argument("--by-objective", action="store_true", help="Split by campaign objective")
    parser.add_argument("--min-spend-share", type=float, default=0.05,
                        help="Materiality gate: share of window spend a group needs to earn an action (default 0.05).")
    parser.add_argument("--min-spend-abs", type=float, default=ENGINE_PARAMS["min_spend_abs"],
                        help="Materiality gate: absolute spend (VND) that also qualifies a group (default 1,000,000).")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    windows = derive_windows(args.period, "none" if args.compare == "none" else args.compare)
    comparisons = [key for key in ("pop", "yoy") if key in windows]

    geo_path = auto_pick_extras("geo", windows)
    placement_path = auto_pick_extras("placement", windows)
    platform_path = auto_pick_extras("platform", windows)
    if geo_path is None:
        raise SystemExit(
            "No TikTok geo breakdown CSV covering this period. Run:\n"
            "  python scripts/tiktok_ads_pull.py --extras placement,geo,platform --start <s> --end <e>"
        )

    out: list[str] = []
    out.append("TIKTOK ADS FUNNEL DECOMPOSITION")
    out.append(f"scope: market={args.market} platform={args.platform} period={windows['period'].text()}")
    for comp in comparisons:
        out.append(f"  compare {windows[comp].label}: {windows[comp].text()}")
    out.append("identities: Install = Impr x IPM/1000 | CPI = CPM / IPM | hook = watched_2s/plays | hold = p50/plays")

    types = ["install", "non_install"] if args.type == "both" else [args.type]
    gate_done = False
    for kind in types:
        primary = load_extras(
            geo_path,
            windows,
            dim_column="country_code",
            market=args.market,
            platform=args.platform,
            row_type=kind,
            group_by="ALL",
        )
        if not gate_done:
            out.extend(
                gate_lines(
                    primary,
                    windows,
                    market=args.market,
                    platform=args.platform,
                    sources={"geo": geo_path, "placement": placement_path, "platform": platform_path},
                )
            )
            gate_done = True
        if primary.matched_rows == 0:
            out.append("")
            out.append(f"{kind.upper()}: no campaigns of this type spent in the period.")
            continue
        out.extend(funnel_table(primary, windows, comparisons, kind))
        if kind == "install" and comparisons:
            out.extend(attribution_lines(primary, windows, comparisons))

        if args.by_placement and placement_path is not None:
            placement = load_extras(
                placement_path,
                windows,
                dim_column="placement",
                market=args.market,
                platform=args.platform,
                row_type=kind,
                group_by="dim",
            )
            if args.market != "all":
                out.append("")
                out.append(
                    f"  NOTE placement table is ALL-MARKET (TikTok allows one breakdown dimension at a time: "
                    f"placement cannot be crossed with country) — --market {args.market} does not filter it"
                )
            out.extend(
                breakdown_table(
                    placement, windows, comparisons, title=f"PLACEMENT TABLE ({kind})", dimension="placement", kind=kind, min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs
                )
            )
            out.extend(video_table(placement, windows, comparisons, dimension="placement"))

        if args.by_platform and platform_path is not None:
            by_platform = load_extras(
                platform_path,
                windows,
                dim_column="platform",
                market=args.market,
                platform=args.platform,
                row_type=kind,
                group_by="dim",
            )
            if args.market != "all":
                out.append("")
                out.append(f"  NOTE platform table is ALL-MARKET (one breakdown dimension at a time)")
            out.extend(
                breakdown_table(
                    by_platform, windows, comparisons, title=f"PLATFORM TABLE ({kind})", dimension="device", kind=kind, min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs
                )
            )

        if args.by_campaign:
            by_campaign = load_extras(
                geo_path,
                windows,
                dim_column="country_code",
                market=args.market,
                platform=args.platform,
                row_type=kind,
                group_by="campaign",
            )
            out.extend(
                breakdown_table(
                    by_campaign, windows, comparisons, title=f"CAMPAIGN TABLE ({kind})", dimension="campaign", kind=kind, min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs
                )
            )
            out.extend(video_table(by_campaign, windows, comparisons, dimension="campaign"))

        if args.by_objective:
            by_objective = load_extras(
                geo_path,
                windows,
                dim_column="country_code",
                market=args.market,
                platform=args.platform,
                row_type=kind,
                group_by="objective",
            )
            out.extend(
                breakdown_table(
                    by_objective, windows, comparisons, title=f"OBJECTIVE TABLE ({kind})", dimension="objective", kind=kind, min_spend_share=args.min_spend_share, min_spend_abs=args.min_spend_abs
                )
            )

    print("\n".join(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
