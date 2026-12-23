#!/usr/bin/env python3
"""Deterministic Google Ads UA funnel decomposition CLI.

Reads Google Ads CSV exports from Raw Data without modifying them. Uses only
the Python standard library so analysts can rerun the script in a clean shell.
"""
import argparse
import calendar
import csv
import datetime as dt
import math
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field_or_none  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

ENGINE_CHANNEL = "google_ads"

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


if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


REPO = Path(__file__).resolve().parents[1]
DATA_DIR = raw_dir("UA", "Paid Ads", "Google Ads", code=PROJECT)
# Lọc theo mã dự án trong tên campaign = sản phẩm đang chạy, không gõ cứng.
DEFAULT_PROJECT = PROJECT
VOLUME_METRICS = {"impressions", "clicks", "installs", "spend"}
NETWORK_ORDER = {
    "SEARCH": 0,
    "SEARCH_PARTNERS": 1,
    "CONTENT": 2,
    "YOUTUBE": 3,
    "MIXED": 98,
    "UNKNOWN": 99,
}


@dataclass(frozen=True)
class Window:
    key: str
    label: str
    start: dt.date
    end: dt.date

    @property
    def days(self):
        return (self.end - self.start).days + 1

    def contains(self, value):
        return self.start <= value <= self.end

    def text(self):
        return f"{self.start.isoformat()}:{self.end.isoformat()} ({self.days}d)"


@dataclass
class Metrics:
    impressions: int = 0
    clicks: int = 0
    installs: float = 0.0
    spend: float = 0.0

    def add(self, impressions, clicks, installs, spend):
        self.impressions += impressions
        self.clicks += clicks
        self.installs += installs
        self.spend += spend

    @property
    def ctr(self):
        return safe_div(self.clicks, self.impressions)

    @property
    def cvr(self):
        return safe_div(self.installs, self.clicks)

    @property
    def imp2install(self):
        return safe_div(self.installs, self.impressions)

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
class LoadResult:
    path: Path
    paths: list
    group_by: str
    windows: dict
    file_min: dt.date | None
    file_max: dt.date | None
    raw_rows: int
    matched_rows: int
    skipped_missing_network: int
    untagged_platform_rows: int
    warnings: list
    notes: list


def safe_div(numerator, denominator):
    if denominator in (0, 0.0, None):
        return None
    return numerator / denominator


def to_float(value):
    if value is None:
        return 0.0
    text = str(value).strip().replace(",", "")
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def to_int(value):
    return int(round(to_float(value)))


def pick_col(fieldnames, *candidates):
    for name in candidates:
        if name in fieldnames:
            return name
    return ""


def resolve_path(value):
    p = Path(value)
    if p.is_absolute() or str(value).startswith(("/", "\\")):
        return p
    return REPO / p


def rel_path(path):
    try:
        return str(path.relative_to(REPO)).replace("\\", "/")
    except ValueError:
        return str(path)


def parse_date(value):
    return dt.date.fromisoformat(value)


def last_day(year, month):
    return calendar.monthrange(year, month)[1]


def previous_month_window(window):
    year = window.start.year
    month = window.start.month - 1
    if month == 0:
        year -= 1
        month = 12
    start = dt.date(year, month, 1)
    end = dt.date(year, month, last_day(year, month))
    return Window("pop", "PoP", start, end)


def add_months(value, months):
    month_index = value.year * 12 + (value.month - 1) + months
    year = month_index // 12
    month = month_index % 12 + 1
    day = min(value.day, last_day(year, month))
    return dt.date(year, month, day)


def replace_year(value, year):
    try:
        return value.replace(year=year)
    except ValueError:
        return value.replace(year=year, day=28)


def parse_period(value):
    if re.fullmatch(r"\d{4}-\d{2}", value):
        year, month = [int(x) for x in value.split("-")]
        start = dt.date(year, month, 1)
        end = dt.date(year, month, last_day(year, month))
        return Window("period", "Period", start, end), True
    if ":" in value:
        left, right = value.split(":", 1)
        start = parse_date(left)
        end = parse_date(right)
        if end < start:
            raise SystemExit("--period end date is before start date")
        return Window("period", "Period", start, end), False
    raise SystemExit("--period must be YYYY-MM or YYYY-MM-DD:YYYY-MM-DD")


def derive_windows(period, is_month, compare):
    windows = {"period": period}
    if compare in ("both", "pop"):
        if is_month:
            windows["pop"] = previous_month_window(period)
        else:
            # Acceptance T2 uses same day-of-month in the previous month for partial windows.
            prev_start = add_months(period.start, -1)
            prev_end = prev_start + dt.timedelta(days=period.days - 1)
            windows["pop"] = Window("pop", "PoP", prev_start, prev_end)
    if compare in ("both", "yoy"):
        start = replace_year(period.start, period.start.year - 1)
        end = replace_year(period.end, period.end.year - 1)
        windows["yoy"] = Window("yoy", "YoY", start, end)
    return windows


def parse_range_from_name(path):
    match = re.search(r"_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", path.name)
    if not match:
        return None, None
    return parse_date(match.group(1)), parse_date(match.group(2))


def product_accounts(account=None, code=None):
    """Tài khoản Google Ads của sản phẩm — CÙNG thứ tự với `google_ads_pull.product_accounts`.

    1. `--account`; 2. `google_ads_customer_id` (một tài khoản); 3. `google_ads_accounts`
    (đọc ĐỦ từng tài khoản); 4. báo lỗi rõ. Gọi lúc cần, không gọi lúc import: trước đây
    `project_field("google_ads_customer_id")` ở cấp module làm script chết ngay khi nạp với
    mọi sản phẩm chỉ khai `google_ads_accounts`.
    """
    # dict.fromkeys: khử trùng giữ thứ tự — một tài khoản khai/truyền 2 lần mà đọc 2 lần là tổng gấp đôi.
    if account:
        return list(dict.fromkeys(a.strip().replace("-", "") for a in str(account).split(",") if a.strip()))
    code = code or PROJECT
    own = project_field_or_none("google_ads_customer_id", code)
    if own:
        return [str(own).replace("-", "")]
    accts = [str(a).strip().replace("-", "") for a in (project_field_or_none("google_ads_accounts", code) or [])]
    accts = list(dict.fromkeys(a for a in accts if a))
    if accts:
        return accts
    raise SystemExit(
        f"Sản phẩm {code} chưa khai `google_ads_customer_id` (hoặc `google_ads_accounts`) trong "
        "config/projects.json — khai trước, hoặc truyền --account <ID> / --file <CSV>."
    )


def project_score(path, prefix, account, project):
    stem_prefix = f"{prefix}_{account}_"
    if not path.name.startswith(stem_prefix):
        return None
    rest = path.name[len(stem_prefix):]
    first = rest.split("_", 1)[0]
    if first == project:
        return 2
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", first):
        return 1
    if first.isupper() and 1 <= len(first) <= 4 and first != project:
        return None
    return 1


def coverage_rank(start, end, period, span_window=None):
    """(phủ kỳ, số ngày giao kỳ, phủ mọi cửa sổ so sánh) theo khoảng ghi trên tên file.

    Kỳ: 2 = phủ trọn · 1 = giao một phần / tên không ghi khoảng · 0 = nằm ngoài kỳ.
    Trước đây chọn file chỉ theo độ rộng khoảng → file rộng nhưng CŨ (hết trước kỳ) thắng file mới.
    """
    if not period or start is None or end is None:
        return 1, 0, 0
    overlap = max(0, (min(end, period.end) - max(start, period.start)).days + 1)
    if start <= period.start and end >= period.end:
        cov = 2
    elif overlap == 0:
        cov = 0
    else:
        cov = 1
    full = int(bool(span_window) and start <= span_window[0] and end >= span_window[1])
    return cov, overlap, full


def auto_pick_file(kind, account, project, required=True, period=None, span_window=None):
    if kind == "primary":
        prefixes = [("google_ads_campaign_daily", 2)]
    else:
        prefixes = [
            ("google_ads_adgroup_network_daily", 2),
            ("google_ads_campaign_network_daily", 1),
        ]
    candidates = []
    for prefix, source_score in prefixes:
        for path in DATA_DIR.glob(f"{prefix}_{account}_*.csv"):
            pscore = project_score(path, prefix, account, project)
            if pscore is None:
                continue
            start, end = parse_range_from_name(path)
            span = (end - start).days + 1 if start and end else -1
            end_ord = end.toordinal() if end else -1
            cov, overlap, full = coverage_rank(start, end, period, span_window)
            candidates.append((cov, overlap, full, pscore, span, end_ord, source_score, path.stat().st_mtime, path))
    if not candidates:
        if not required:
            return None
        target = "campaign_daily" if kind == "primary" else "adgroup_network_daily/campaign_network_daily"
        raise SystemExit(f"No Google Ads {target} CSV found for account={account}, project={project}")
    candidates.sort(reverse=True)
    return candidates[0][-1]


def windows_span(windows):
    """(ngày đầu, ngày cuối) của hợp mọi cửa sổ (kỳ + kỳ so sánh)."""
    return min(w.start for w in windows.values()), max(w.end for w in windows.values())


def auto_pick_files(kind, accounts, project, windows=None):
    """Một file mỗi tài khoản; sản phẩm chạy nhiều tài khoản phải cộng ĐỦ các tài khoản.

    Tài khoản không có file nào thì bỏ qua kèm ghi chú; chỉ báo lỗi khi KHÔNG tài khoản nào có.
    Có `windows` thì ưu tiên file phủ trọn kỳ, rồi file phủ cả các kỳ so sánh.
    """
    period = windows.get("period") if windows else None
    span_window = windows_span(windows) if windows else None
    paths, notes = [], []
    for account in accounts:
        path = auto_pick_file(kind, account, project, required=False, period=period, span_window=span_window)
        if path is None:
            notes.append(f"Account {account}: no {kind} CSV for project={project}; skipped.")
        else:
            paths.append(path)
    if not paths:
        target = "campaign_daily" if kind == "primary" else "adgroup_network_daily/campaign_network_daily"
        raise SystemExit(
            f"No Google Ads {target} CSV found for project={project} in account(s) {', '.join(accounts)}"
        )
    return paths, notes


def find_window_key(date_value, windows):
    for key, window in windows.items():
        if window.contains(date_value):
            return key
    return None


def sort_names(values, group_by):
    if group_by == "network":
        return sorted(values, key=lambda x: (NETWORK_ORDER.get(x, 50), x))
    return sorted(values, key=lambda x: x.lower())


def row_product(row, product_col, project_col):
    """Sản phẩm của một dòng: ưu tiên cột `product` (file --by-app, gán theo app_id do
    Google giữ), dòng trống cột đó mới lùi về `camp_project` (suy từ tên campaign)."""
    if product_col:
        val = (row.get(product_col) or "").strip()
        if val:
            return val
    if project_col:
        return (row.get(project_col) or "").strip()
    return None


def load_metrics(paths, windows, market, project, platform, group_by):
    if isinstance(paths, (str, Path)):
        paths = [paths]
    paths = [Path(p) for p in paths]
    groups = {key: defaultdict(Metrics) for key in windows}
    file_min = None
    file_max = None
    raw_rows = 0
    matched_rows = 0
    skipped_missing_network = 0
    untagged_platform_rows = 0
    warnings = []
    notes = []
    period_start, period_end = windows["period"].start, windows["period"].end
    other_owners = defaultdict(int)
    campaign_files = defaultdict(set)  # campaign.name -> các file chứa nó (gộp theo tên)

    for path in paths:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            fields = reader.fieldnames or []
            if not [c for c in fields if c and c.strip()]:
                # Tài khoản không có campaign nào của sản phẩm: lượt kéo --by-app ghi file rỗng.
                notes.append(f"Empty file (no rows for this product/account): {rel_path(path)}")
                continue
            date_col = pick_col(fields, "segments.date")
            market_col = pick_col(fields, "camp_country")
            project_col = pick_col(fields, "camp_project")
            product_col = pick_col(fields, "product")
            platform_col = pick_col(fields, "camp_platform")
            network_col = pick_col(fields, "segments.adNetworkType", "segments.ad_network_type")
            campaign_col = pick_col(fields, "campaign.name")
            impr_col = pick_col(fields, "metrics.impressions")
            click_col = pick_col(fields, "metrics.clicks")
            conv_col = pick_col(fields, "metrics.conversions")
            cost_col = pick_col(fields, "metrics.costMicros", "metrics.cost_micros")
            required = {
                "segments.date": date_col,
                "metrics.impressions": impr_col,
                "metrics.clicks": click_col,
                "metrics.conversions": conv_col,
                "metrics.costMicros": cost_col,
            }
            if group_by == "campaign":
                required["campaign.name"] = campaign_col
            if group_by == "network":
                required["segments.adNetworkType"] = network_col
            missing = [label for label, col in required.items() if not col]
            if missing:
                raise SystemExit(f"{rel_path(path)} missing required column(s): {', '.join(missing)}")

            name_start, name_end = parse_range_from_name(path)
            if name_end is not None and (name_end < period_start or (name_start and name_start > period_end)):
                warnings.append(
                    f"WARNING: {rel_path(path)} covers {name_start} → {name_end}, entirely outside the period "
                    f"({period_start.isoformat()} → {period_end.isoformat()}); no rows in period from this file — "
                    "this account is MISSING from the period, not just undercounted. Pull a newer file."
                )
            elif name_end is not None and name_end < period_end:
                warnings.append(
                    f"WARNING: {rel_path(path)} only covers up to {name_end.isoformat()} "
                    f"(period ends {period_end.isoformat()}); this account is undercounted."
                )
            elif name_start is not None and name_start > period_start:
                warnings.append(
                    f"WARNING: {rel_path(path)} only starts at {name_start.isoformat()} "
                    f"(period starts {period_start.isoformat()}); this account is undercounted."
                )

            for row in reader:
                raw_rows += 1
                raw_date = (row.get(date_col) or "").strip()
                if not raw_date:
                    continue
                try:
                    date_value = parse_date(raw_date)
                except ValueError:
                    continue
                file_min = date_value if file_min is None else min(file_min, date_value)
                file_max = date_value if file_max is None else max(file_max, date_value)

                window_key = find_window_key(date_value, windows)
                if not window_key:
                    continue

                if market_col and (row.get(market_col) or "").strip().upper() != market.upper():
                    continue
                owner = row_product(row, product_col, project_col)
                if owner is not None and owner.upper() != project.upper():
                    other_owners[owner or "(blank)"] += 1
                    continue

                row_platform = (row.get(platform_col) or "").strip() if platform_col else ""
                if platform != "all":
                    if row_platform and row_platform.lower() != platform.lower():
                        continue
                    if not row_platform:
                        untagged_platform_rows += 1
                elif not row_platform:
                    untagged_platform_rows += 1

                if group_by == "overall":
                    name = "ALL"
                elif group_by == "campaign":
                    name = (row.get(campaign_col) or "").strip() or "(untagged campaign)"
                    campaign_files[name].add(path)
                else:
                    name = (row.get(network_col) or "").strip() or "UNKNOWN"
                    if name == "UNKNOWN":
                        skipped_missing_network += 1
                        continue

                groups[window_key][name].add(
                    to_int(row.get(impr_col)),
                    to_int(row.get(click_col)),
                    to_float(row.get(conv_col)),
                    to_float(row.get(cost_col)),
                )
                matched_rows += 1

    for key in windows:
        if group_by == "overall" and "ALL" not in groups[key]:
            groups[key]["ALL"] = Metrics()

    if group_by == "network" and not any(groups[key] for key in groups):
        notes.append("No network rows matched the filters; network breakdown skipped.")
    if not matched_rows and other_owners:
        seen = ", ".join(f"{k}={v:,}" for k, v in sorted(other_owners.items(), key=lambda x: -x[1])[:5])
        warnings.append(
            f"WARNING: 0 {group_by} rows matched project={project} in the windows; "
            f"product/camp_project values seen: {seen}. Check campaign-name parsing or pull with --by-app."
        )
    shared = sorted(n for n, fs in campaign_files.items() if len(fs) > 1)
    if shared:
        notes.append(
            f"{len(shared)} campaign name(s) appear in more than one account file and are merged by name: "
            + ", ".join(shared[:3]) + (" …" if len(shared) > 3 else "")
        )
    if skipped_missing_network:
        notes.append(f"Skipped {skipped_missing_network:,} rows without network.")
    if untagged_platform_rows:
        notes.append(f"{group_by} platform untagged rows included: {untagged_platform_rows:,}")

    return LoadResult(
        path=paths[0],
        paths=paths,
        group_by=group_by,
        windows={key: dict(value) for key, value in groups.items()},
        file_min=file_min,
        file_max=file_max,
        raw_rows=raw_rows,
        matched_rows=matched_rows,
        skipped_missing_network=skipped_missing_network,
        untagged_platform_rows=untagged_platform_rows,
        warnings=warnings,
        notes=notes,
    )


def get_metric(metrics, window, key):
    if key == "impressions":
        return float(metrics.impressions)
    if key == "impressions_day":
        return safe_div(metrics.impressions, window.days)
    if key == "clicks":
        return float(metrics.clicks)
    if key == "clicks_day":
        return safe_div(metrics.clicks, window.days)
    if key == "installs":
        return metrics.installs
    if key == "installs_day":
        return safe_div(metrics.installs, window.days)
    if key == "spend":
        return metrics.spend
    if key == "spend_day":
        return safe_div(metrics.spend, window.days)
    if key == "ctr":
        return metrics.ctr
    if key == "cvr":
        return metrics.cvr
    if key == "imp2install":
        return metrics.imp2install
    if key == "cpm":
        return metrics.cpm
    if key == "cpc":
        return metrics.cpc
    if key == "cpi":
        return metrics.cpi
    raise KeyError(key)


def pct_change(current_value, ref_value):
    if current_value is None or ref_value in (None, 0, 0.0):
        return None
    return current_value / ref_value - 1.0


def comparison_pct(metric_key, current_metrics, current_window, ref_metrics, ref_window):
    base_key = metric_key
    if metric_key in VOLUME_METRICS and current_window.days != ref_window.days:
        base_key = f"{metric_key}_day"
    return pct_change(
        get_metric(current_metrics, current_window, base_key),
        get_metric(ref_metrics, ref_window, base_key),
    )


def fmt_number(value, digits=0):
    if value is None:
        return "n/a"
    if abs(value - round(value)) < 0.005:
        return f"{value:,.0f}"
    return f"{value:,.{digits}f}"


def fmt_vnd(value):
    # Đơn vị tiền đọc từ config/paid_ads_engines.json (tên hàm giữ để không đổi chỗ gọi).
    if value is None:
        return "n/a"
    return f"{value:,.0f} {CURRENCY}"


def fmt_pct(value):
    if value is None:
        return "n/a"
    return f"{value * 100.0:,.2f}%"


def fmt_delta(value):
    if value is None:
        return "n/a"
    return f"{value * 100.0:+,.1f}%"


def fmt_pp(value):
    if value is None:
        return "n/a"
    return f"{value * 100.0:+,.3f} pp"


def fmt_value(metric_key, value):
    if metric_key in ("ctr", "cvr", "imp2install", "cost_share", "impr_share"):
        return fmt_pct(value)
    if metric_key in ("spend", "spend_day", "cpm", "cpc", "cpi"):
        return fmt_vnd(value)
    if metric_key in ("installs", "installs_day"):
        return fmt_number(value, 2)
    return fmt_number(value, 0)


def table(headers, rows):
    text_rows = [[str(cell) for cell in row] for row in rows]
    widths = [len(str(h)) for h in headers]
    for row in text_rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))
    out = []
    out.append(" | ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers)))
    out.append("-+-".join("-" * w for w in widths))
    for row in text_rows:
        out.append(" | ".join(row[i].ljust(widths[i]) for i in range(len(widths))))
    return out


def overall_metrics_table(current, windows, comparisons):
    specs = [
        ("Spend total", "spend"),
        ("Spend/day", "spend_day"),
        ("Impressions total", "impressions"),
        ("Impressions/day", "impressions_day"),
        ("Clicks total", "clicks"),
        ("Clicks/day", "clicks_day"),
        ("Installs total", "installs"),
        ("Installs/day", "installs_day"),
        ("CTR", "ctr"),
        ("CVR click->install", "cvr"),
        ("Imp->install", "imp2install"),
        ("CPM", "cpm"),
        ("CPC", "cpc"),
        ("CPI", "cpi"),
    ]
    headers = ["metric", "period"]
    for comp_key, _label in comparisons:
        headers.extend([windows[comp_key].label, f"{windows[comp_key].label}_delta"])
    rows = []
    period_metrics = current["period"].get("ALL", Metrics())
    period_window = windows["period"]
    for label, key in specs:
        row = [label, fmt_value(key, get_metric(period_metrics, period_window, key))]
        for comp_key, _comp_label in comparisons:
            ref_metrics = current[comp_key].get("ALL", Metrics())
            ref_window = windows[comp_key]
            row.append(fmt_value(key, get_metric(ref_metrics, ref_window, key)))
            base_key = key.replace("_day", "")
            if base_key in VOLUME_METRICS:
                delta = comparison_pct(base_key, period_metrics, period_window, ref_metrics, ref_window)
            else:
                delta = pct_change(
                    get_metric(period_metrics, period_window, key),
                    get_metric(ref_metrics, ref_window, key),
                )
            row.append(fmt_delta(delta))
        rows.append(row)
    return table(headers, rows)


def rel_err(actual, predicted):
    if actual is None or predicted is None:
        return None
    denom = max(abs(actual), 1e-12)
    return abs(actual - predicted) / denom


def identity_errors(metrics):
    install_pred = safe_div(metrics.spend, metrics.cpi) if metrics.cpi else None
    if metrics.ctr and metrics.cvr:
        cpi_pred = safe_div(metrics.cpm, 1000.0 * metrics.ctr * metrics.cvr)
    else:
        cpi_pred = None
    imp2_pred = metrics.ctr * metrics.cvr if metrics.ctr is not None and metrics.cvr is not None else None
    return {
        "install": rel_err(metrics.installs, install_pred),
        "cpi": rel_err(metrics.cpi, cpi_pred),
        "imp2install": rel_err(metrics.imp2install, imp2_pred),
    }


def check_lines(label, load_result, windows):
    lines = []
    for key in windows:
        max_errors = {"install": 0.0, "cpi": 0.0, "imp2install": 0.0}
        failed = []
        checked = 0
        for name, metrics in load_result.windows.get(key, {}).items():
            if metrics.impressions <= 0 or metrics.clicks <= 0 or metrics.installs <= 0 or metrics.spend <= 0:
                continue
            checked += 1
            errors = identity_errors(metrics)
            for err_key, value in errors.items():
                if value is None:
                    continue
                max_errors[err_key] = max(max_errors[err_key], value)
                if value > 0.01:
                    failed.append(f"{name}:{err_key}={value * 100:.2f}%")
        status = "PASS" if not failed else "FAIL " + ", ".join(failed[:5])
        lines.append(
            "CHECK {label} {window}: groups={groups}; "
            "max_err install={install:.2f}%, CPI={cpi:.2f}%, imp2install={imp:.2f}% -> {status}".format(
                label=label,
                window=windows[key].label,
                groups=checked,
                install=max_errors["install"] * 100.0,
                cpi=max_errors["cpi"] * 100.0,
                imp=max_errors["imp2install"] * 100.0,
                status=status,
            )
        )
    return lines


def ln_ratio(current, ref):
    if current is None or ref is None or current <= 0 or ref <= 0:
        return None
    return math.log(current / ref)


def install_basis(metrics, window, ref_window):
    if window.days != ref_window.days:
        return safe_div(metrics.installs, window.days), safe_div(metrics.spend, window.days), "daily avg"
    return metrics.installs, metrics.spend, "total"


def attribution_lines(current, windows, comparisons):
    lines = []
    period_metrics = current["period"].get("ALL", Metrics())
    for comp_key, _label in comparisons:
        ref_metrics = current[comp_key].get("ALL", Metrics())
        period_window = windows["period"]
        ref_window = windows[comp_key]
        period_install, period_spend, basis = install_basis(period_metrics, period_window, ref_window)
        ref_install, ref_spend, _ = install_basis(ref_metrics, ref_window, period_window)
        spend_effect = ln_ratio(period_spend, ref_spend)
        cpi_effect = ln_ratio(period_metrics.cpi, ref_metrics.cpi)
        install_total = ln_ratio(period_install, ref_install)
        lines.append("")
        lines.append(f"INSTALL ATTRIBUTION vs {ref_window.label} (log_delta_pct, basis={basis})")
        if spend_effect is None or cpi_effect is None or install_total is None:
            lines.append("Attribution skipped: non-positive spend/install/CPI in one window.")
        else:
            rows = [
                ["Spend effect", f"{spend_effect * 100.0:+.2f}%"],
                ["CPI effect", f"{-cpi_effect * 100.0:+.2f}%"],
                ["Total install log change", f"{(spend_effect - cpi_effect) * 100.0:+.2f}%"],
                ["Observed install log change", f"{install_total * 100.0:+.2f}%"],
                ["Arithmetic install pct", fmt_delta(pct_change(period_install, ref_install))],
            ]
            lines.extend(table(["component", "value"], rows))

        cpm_effect = ln_ratio(period_metrics.cpm, ref_metrics.cpm)
        ctr_effect = ln_ratio(period_metrics.ctr, ref_metrics.ctr)
        cvr_effect = ln_ratio(period_metrics.cvr, ref_metrics.cvr)
        cpi_total = ln_ratio(period_metrics.cpi, ref_metrics.cpi)
        lines.append("")
        lines.append(f"CPI ATTRIBUTION vs {ref_window.label} (log_delta_pct)")
        if cpm_effect is None or ctr_effect is None or cvr_effect is None or cpi_total is None:
            lines.append("Attribution skipped: non-positive CPM/CTR/CVR/CPI in one window.")
        else:
            cpi_sum = cpm_effect - ctr_effect - cvr_effect
            rows = [
                ["CPM effect", f"{cpm_effect * 100.0:+.2f}%"],
                ["CTR effect", f"{-ctr_effect * 100.0:+.2f}%"],
                ["CVR effect", f"{-cvr_effect * 100.0:+.2f}%"],
                ["Total CPI log change", f"{cpi_sum * 100.0:+.2f}%"],
                ["Observed CPI log change", f"{cpi_total * 100.0:+.2f}%"],
            ]
            lines.extend(table(["component", "value"], rows))
    return lines


def share(value, total):
    return safe_div(value, total) or 0.0


def default_materiality():
    return ENGINE_PARAMS["min_spend_share"], ENGINE_PARAMS["min_spend_abs"]


def is_immaterial(metrics, total_spend, min_share, min_abs):
    """[immaterial] = dưới CẢ HAI ngưỡng: share < min_share VÀ spend < min_abs (thiếu min_abs
    thì chỉ xét share). Chỉ gắn nhãn, không bỏ dòng — tổng giữ nguyên."""
    if share(metrics.spend, total_spend) >= min_share:
        return False
    if min_abs is not None and metrics.spend >= min_abs:
        return False
    return True


def materiality_line(dimension, groups, min_share, min_abs):
    total = sum(m.spend for m in groups.values())
    if not total:
        return f"  materiality gate: no period spend in this {dimension} breakdown."
    material = [m for m in groups.values() if not is_immaterial(m, total, min_share, min_abs)]
    abs_txt = f" or >={min_abs:,.0f} {CURRENCY}" if min_abs is not None else ""
    return (
        f"  materiality gate: {len(material)}/{len(groups)} {dimension} carry "
        f"{fmt_pct(safe_div(sum(m.spend for m in material), total))} of period spend "
        f"(threshold: >={min_share * 100:.0f}% share{abs_txt}). "
        "[immaterial] rows are shown for completeness only — do NOT rank them, do NOT propose actions on them."
    )


def network_table(network_result, windows, comparisons, min_share=None, min_abs=None):
    if min_share is None:
        min_share, min_abs = default_materiality()
    lines = ["", "NETWORK FUNNEL TABLE"]
    period_groups = network_result.windows.get("period", {})
    names = sort_names(set().union(*(network_result.windows[key].keys() for key in network_result.windows)), "network")
    total_spend = sum(m.spend for m in period_groups.values())
    total_impr = sum(m.impressions for m in period_groups.values())
    headers = [
        "network",
        "cost_share",
        "impr_share",
        "spend/day",
        "installs/day",
        "CTR",
        "CVR",
        "CPI",
    ]
    for comp_key, _label in comparisons:
        label = windows[comp_key].label
        headers.extend([f"{label}_CTR", f"{label}_CPI", f"{label}_inst_delta", f"{label}_CPI_delta"])
    headers.append("flags")
    rows = []
    for name in names:
        m = period_groups.get(name, Metrics())
        flags = []
        if is_immaterial(m, total_spend, min_share, min_abs):
            flags.append("[immaterial]")
        if name == "YOUTUBE" and m.clicks > 0 and m.installs > m.clicks:
            flags.append("CVR>100 view-through")
        row = [
            name,
            fmt_pct(share(m.spend, total_spend)),
            fmt_pct(share(m.impressions, total_impr)),
            fmt_vnd(get_metric(m, windows["period"], "spend_day")),
            fmt_number(get_metric(m, windows["period"], "installs_day"), 2),
            fmt_pct(m.ctr),
            fmt_pct(m.cvr),
            fmt_vnd(m.cpi),
        ]
        for comp_key, _label in comparisons:
            ref = network_result.windows[comp_key].get(name, Metrics())
            if name == "YOUTUBE" and ref.clicks > 0 and ref.installs > ref.clicks:
                flags.append(f"{windows[comp_key].label} CVR>100")
            row.extend(
                [
                    fmt_pct(ref.ctr),
                    fmt_vnd(ref.cpi),
                    fmt_delta(comparison_pct("installs", m, windows["period"], ref, windows[comp_key])),
                    fmt_delta(pct_change(m.cpi, ref.cpi)),
                ]
            )
        row.append("; ".join(flags))
        rows.append(row)
    if rows:
        lines.extend(table(headers, rows))
        lines.append(materiality_line("network", period_groups, min_share, min_abs))
    else:
        lines.append("No network rows matched the filters.")
    return lines


def campaign_table(campaign_result, windows, comparisons, min_share=None, min_abs=None):
    if min_share is None:
        min_share, min_abs = default_materiality()
    lines = ["", "CAMPAIGN FUNNEL TABLE"]
    period_groups = campaign_result.windows.get("period", {})
    total_spend = sum(m.spend for m in period_groups.values())
    names = sorted(
        set().union(*(campaign_result.windows[key].keys() for key in campaign_result.windows)),
        key=lambda n: (-campaign_result.windows["period"].get(n, Metrics()).spend, n.lower()),
    )
    headers = ["campaign", "cost_share", "spend/day", "installs/day", "CTR", "CVR", "CPI"]
    for comp_key, _label in comparisons:
        label = windows[comp_key].label
        headers.extend([f"{label}_inst_delta", f"{label}_CPI_delta"])
    headers.append("flags")
    rows = []
    for name in names:
        m = campaign_result.windows["period"].get(name, Metrics())
        row = [
            name,
            fmt_pct(share(m.spend, total_spend)),
            fmt_vnd(get_metric(m, windows["period"], "spend_day")),
            fmt_number(get_metric(m, windows["period"], "installs_day"), 2),
            fmt_pct(m.ctr),
            fmt_pct(m.cvr),
            fmt_vnd(m.cpi),
        ]
        for comp_key, _label in comparisons:
            ref = campaign_result.windows[comp_key].get(name, Metrics())
            row.extend(
                [
                    fmt_delta(comparison_pct("installs", m, windows["period"], ref, windows[comp_key])),
                    fmt_delta(pct_change(m.cpi, ref.cpi)),
                ]
            )
        row.append("[immaterial]" if is_immaterial(m, total_spend, min_share, min_abs) else "")
        rows.append(row)
    if rows:
        lines.extend(table(headers, rows))
        lines.append(materiality_line("campaigns", period_groups, min_share, min_abs))
    else:
        lines.append("No campaign rows matched the filters.")
    return lines


def shift_share_lines(network_result, windows, comparisons):
    lines = []
    for comp_key, _label in comparisons:
        cur_groups = network_result.windows.get("period", {})
        ref_groups = network_result.windows.get(comp_key, {})
        names = sort_names(set(cur_groups) | set(ref_groups), "network")
        cur_impr = sum(m.impressions for m in cur_groups.values())
        ref_impr = sum(m.impressions for m in ref_groups.values())
        if cur_impr <= 0 or ref_impr <= 0:
            lines.extend(["", f"CTR SHIFT-SHARE vs {windows[comp_key].label}: skipped (no impressions)."])
            continue
        rows = []
        within_sum = 0.0
        between_sum = 0.0
        for name in names:
            cur = cur_groups.get(name, Metrics())
            ref = ref_groups.get(name, Metrics())
            w1 = share(cur.impressions, cur_impr)
            w0 = share(ref.impressions, ref_impr)
            c1 = cur.ctr or 0.0
            c0 = ref.ctr or 0.0
            within = ((w1 + w0) / 2.0) * (c1 - c0)
            between = ((c1 + c0) / 2.0) * (w1 - w0)
            total = within + between
            within_sum += within
            between_sum += between
            rows.append([name, fmt_pp(within), fmt_pp(between), fmt_pp(total)])
        cur_ctr = safe_div(sum(m.clicks for m in cur_groups.values()), cur_impr) or 0.0
        ref_ctr = safe_div(sum(m.clicks for m in ref_groups.values()), ref_impr) or 0.0
        observed = cur_ctr - ref_ctr
        calc = within_sum + between_sum
        rows.append(["SUM", fmt_pp(within_sum), fmt_pp(between_sum), fmt_pp(calc)])
        rows.append(["OBSERVED", "", "", fmt_pp(observed)])
        rows.append(["CHECK_ERR", "", "", fmt_pp(calc - observed)])
        lines.extend(["", f"CTR SHIFT-SHARE vs {windows[comp_key].label} (percentage-point contribution)"])
        lines.extend(table(["network", "within", "between", "total"], rows))
    return lines


def warnings_and_notes(primary_result, network_result, windows):
    lines = []
    period = windows["period"]
    if primary_result.file_max is not None:
        lag_days = (primary_result.file_max - period.end).days
        if 0 <= lag_days <= 3:
            lines.append(
                "WARNING: attribution lag likely. Period end is within 3 days of file max date "
                f"({period.end.isoformat()} vs {primary_result.file_max.isoformat()}); tail installs may be undercounted, "
                "CVR may look low and CPI high."
            )
    for result in (primary_result, network_result):
        for warning in (result.warnings if result else []):
            if warning not in lines:
                lines.append(warning)
    period_metrics = primary_result.windows["period"].get("ALL", Metrics())
    spend_day = get_metric(period_metrics, period, "spend_day") or 0.0
    # Ngưỡng = min_spend_abs / 1000 của tài khoản (bằng mốc 1.000/ngày cũ), không gõ cứng đơn vị tiền.
    min_abs = ENGINE_PARAMS["min_spend_abs"]
    if min_abs and period_metrics.spend > 0 and spend_day < min_abs / 1000.0:
        lines.append(
            f"WARNING: currency sanity failed. Daily spend is < {min_abs / 1000.0:,.2f} {CURRENCY}; "
            "metrics.costMicros may have been divided again by mistake."
        )
    notes = []
    if any(windows["period"].days != windows[key].days for key in windows if key != "period"):
        notes.append("Volume delta percentages use daily averages when day counts differ.")
    notes.append("metrics.conversions is the install proxy for ACi campaigns; for ACA campaigns conversions may be in-app events.")
    for note in primary_result.notes:
        if note not in notes:
            notes.append(note)
    if network_result:
        for note in network_result.notes:
            if note not in notes:
                notes.append(note)
        youtube_flags = []
        for key, groups in network_result.windows.items():
            yt = groups.get("YOUTUBE")
            if yt and yt.clicks > 0 and yt.installs > yt.clicks:
                youtube_flags.append(windows[key].label)
        if youtube_flags:
            lines.append(
                "WARNING: YOUTUBE conversions exceed clicks in "
                + ", ".join(youtube_flags)
                + "; click->install CVR is not trustworthy because view-through conversions are likely included."
            )
    return lines, notes


def render_table_output(args, windows, primary_result, network_result=None, campaign_result=None):
    comparisons = [(key, windows[key].label) for key in ("pop", "yoy") if key in windows]
    lines = [
        "Google Ads UA Funnel Decomposition",
        f"Market: {args.market.upper()} | Project: {args.project.upper()} | Platform: {args.platform} | Currency: {CURRENCY}",
        "Primary file(s): " + "; ".join(rel_path(p) for p in primary_result.paths),
    ]
    if network_result:
        lines.append("Network file(s): " + "; ".join(rel_path(p) for p in network_result.paths))
    if campaign_result and campaign_result.paths != primary_result.paths:
        lines.append("Campaign file(s): " + "; ".join(rel_path(p) for p in campaign_result.paths))
    lines.append(
        "Windows: "
        + "; ".join(windows[key].label + "=" + windows[key].text() for key in ("period", "pop", "yoy") if key in windows)
    )
    if primary_result.file_min and primary_result.file_max:
        lines.append(f"Primary data range: {primary_result.file_min.isoformat()} -> {primary_result.file_max.isoformat()}")
    if network_result and network_result.file_min and network_result.file_max:
        lines.append(f"Network data range: {network_result.file_min.isoformat()} -> {network_result.file_max.isoformat()}")

    warn_lines, notes = warnings_and_notes(primary_result, network_result, windows)
    lines.extend(warn_lines)
    for note in notes:
        lines.append("NOTE: " + note)

    lines.extend(["", "OVERALL FUNNEL TABLE"])
    lines.extend(overall_metrics_table(primary_result.windows, windows, comparisons))
    lines.extend(["", *check_lines("Overall", primary_result, windows)])
    lines.extend(attribution_lines(primary_result.windows, windows, comparisons))

    min_share, min_abs = args.min_spend_share, args.min_spend_abs
    if network_result:
        lines.extend(network_table(network_result, windows, comparisons, min_share, min_abs))
        lines.extend(["", *check_lines("Network", network_result, windows)])
        lines.extend(shift_share_lines(network_result, windows, comparisons))
    if campaign_result:
        lines.extend(campaign_table(campaign_result, windows, comparisons, min_share, min_abs))
        lines.extend(["", *check_lines("Campaign", campaign_result, windows)])
    return "\n".join(lines) + "\n"


CSV_SPECS = [
    ("spend", "spend"),
    ("spend_day", "spend_day"),
    ("impressions", "impressions"),
    ("impressions_day", "impressions_day"),
    ("clicks", "clicks"),
    ("clicks_day", "clicks_day"),
    ("installs", "installs"),
    ("installs_day", "installs_day"),
    ("ctr", "ctr"),
    ("cvr", "cvr"),
    ("imp2install", "imp2install"),
    ("cpm", "cpm"),
    ("cpc", "cpc"),
    ("cpi", "cpi"),
]


def csv_delta(metric_key, cur, cur_win, ref, ref_win):
    base_key = metric_key.replace("_day", "")
    if base_key in VOLUME_METRICS:
        return comparison_pct(base_key, cur, cur_win, ref, ref_win)
    return pct_change(get_metric(cur, cur_win, metric_key), get_metric(ref, ref_win, metric_key))


def append_csv_rows(rows, scope, result, windows, min_share=None, min_abs=None):
    if min_share is None:
        min_share, min_abs = default_materiality()
    names = sort_names(set().union(*(result.windows[key].keys() for key in result.windows)), result.group_by)
    if result.group_by == "overall":
        names = ["ALL"]
    total_spend = sum(m.spend for m in result.windows.get("period", {}).values())
    for name in names:
        cur = result.windows["period"].get(name, Metrics())
        flag = ""
        if result.group_by != "overall" and is_immaterial(cur, total_spend, min_share, min_abs):
            flag = "immaterial"
        for metric_name, metric_key in CSV_SPECS:
            pop = result.windows.get("pop", {}).get(name, Metrics())
            yoy = result.windows.get("yoy", {}).get(name, Metrics())
            pop_value = get_metric(pop, windows["pop"], metric_key) if "pop" in windows else None
            yoy_value = get_metric(yoy, windows["yoy"], metric_key) if "yoy" in windows else None
            pop_pct = csv_delta(metric_key, cur, windows["period"], pop, windows["pop"]) if "pop" in windows else None
            yoy_pct = csv_delta(metric_key, cur, windows["period"], yoy, windows["yoy"]) if "yoy" in windows else None
            rows.append(
                {
                    "scope": scope,
                    "network_campaign": "" if name == "ALL" else name,
                    "metric": metric_name,
                    "period_value": get_metric(cur, windows["period"], metric_key),
                    "pop_value": pop_value,
                    "yoy_value": yoy_value,
                    "pop_pct": None if pop_pct is None else pop_pct * 100.0,
                    "yoy_pct": None if yoy_pct is None else yoy_pct * 100.0,
                    "flag": flag,
                }
            )


def write_csv_output(args, windows, primary_result, network_result=None, campaign_result=None):
    rows = []
    min_share, min_abs = args.min_spend_share, args.min_spend_abs
    append_csv_rows(rows, "overall", primary_result, windows)
    if network_result:
        append_csv_rows(rows, "network", network_result, windows, min_share, min_abs)
    if campaign_result:
        append_csv_rows(rows, "campaign", campaign_result, windows, min_share, min_abs)

    headers = ["scope", "network_campaign", "metric", "period_value", "pop_value", "yoy_value", "pop_pct", "yoy_pct", "flag"]
    if args.out:
        out_path = resolve_path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)
        return f"Wrote CSV: {rel_path(out_path)} ({len(rows):,} rows)\n"

    writer = csv.DictWriter(sys.stdout, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)
    return ""


def build_parser():
    parser = argparse.ArgumentParser(description="Google Ads UA funnel decomposition with PoP/YoY comparison.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--market", required=True, help="camp_country filter, e.g. JP")
    parser.add_argument("--platform", default="all", choices=["Android", "iOS", "all"], help="camp_platform filter")
    parser.add_argument("--project", default=DEFAULT_PROJECT, help="camp_project filter")
    parser.add_argument("--account", default=None, help=argparse.SUPPRESS)
    parser.add_argument("--period", required=True, help="YYYY-MM or YYYY-MM-DD:YYYY-MM-DD")
    parser.add_argument("--compare", default="both", choices=["both", "pop", "yoy"], help="Comparison windows")
    parser.add_argument("--by-network", action="store_true", help="Include per-network breakdown and CTR shift-share")
    parser.add_argument("--by-campaign", action="store_true", help="Include per-campaign breakdown")
    parser.add_argument("--file", help="Override primary campaign_daily CSV")
    parser.add_argument("--net-file", help="Override network CSV")
    parser.add_argument("--format", default="table", choices=["table", "csv"], help="Output format")
    parser.add_argument("--out", help="Output path for csv or table text")
    parser.add_argument(
        "--min-spend-share",
        type=float,
        default=ENGINE_PARAMS["min_spend_share"],
        help="Materiality: share of period spend below which a network/campaign is [immaterial] "
        "(default from config/paid_ads_engines.json).",
    )
    parser.add_argument(
        "--min-spend-abs",
        type=float,
        default=ENGINE_PARAMS["min_spend_abs"],
        help=f"Materiality: absolute period spend ({CURRENCY}) that also qualifies a group "
        "(default from config/paid_ads_engines.json).",
    )
    return parser


def main():
    args = build_parser().parse_args()
    period, is_month = parse_period(args.period)
    windows = derive_windows(period, is_month, args.compare)
    # Tài khoản chỉ phân giải khi thật sự phải tự chọn file (không --file / --net-file).
    if args.file:
        primary_paths, pick_notes = [resolve_path(args.file)], []
    else:
        primary_paths, pick_notes = auto_pick_files("primary", product_accounts(args.account), args.project, windows)
    for path in primary_paths:
        if not path.exists():
            raise SystemExit(f"Primary file does not exist: {path}")

    primary_result = load_metrics(primary_paths, windows, args.market, args.project, args.platform, "overall")
    primary_result.notes[:0] = pick_notes
    network_result = None
    campaign_result = None
    if args.by_network:
        if args.net_file:
            net_paths, net_notes = [resolve_path(args.net_file)], []
        else:
            net_paths, net_notes = auto_pick_files("network", product_accounts(args.account), args.project, windows)
        for path in net_paths:
            if not path.exists():
                raise SystemExit(f"Network file does not exist: {path}")
        network_result = load_metrics(net_paths, windows, args.market, args.project, args.platform, "network")
        network_result.notes[:0] = net_notes
    if args.by_campaign:
        campaign_result = load_metrics(primary_paths, windows, args.market, args.project, args.platform, "campaign")

    if args.format == "csv":
        output = write_csv_output(args, windows, primary_result, network_result, campaign_result)
    else:
        output = render_table_output(args, windows, primary_result, network_result, campaign_result)
        if args.out:
            out_path = resolve_path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(output, encoding="utf-8")
            output = f"Wrote table: {rel_path(out_path)}\n"
    if output:
        print(output, end="")


if __name__ == "__main__":
    main()
