#!/usr/bin/env python3
"""Fill campaign KPI daily cells in Google Sheets by resolving labels dynamically.

Default mode is dry-run: read the Google Sheet once, read Raw Data sources, print
the resolved daily cells, and do not write anything. Use --commit explicitly to
overwrite the resolved daily cells.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Any, Iterable

import gspread
from google.oauth2.service_account import Credentials

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import (  # noqa: E402
    file_prefix,
    focus,
    load_product_json,
    paid_spine_legacy_name,
    paid_spine_name,
    raw_dir,
)
from registry import platform_codes  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SPREADSHEET_ID = "1U43nTHeYWiH4rz82DfHLs2Bn_79Sj0KBLmtUZveS1k4"
DEFAULT_WORKSHEET = "KPI Tracking"
DEFAULT_CREDENTIALS = ROOT / "config" / "sa-workspace.json"
DEFAULT_MAP = ROOT / "config" / "campaign_kpi_map.json"
DEFAULT_RAW_DIR = raw_dir(code=PROJECT)
DEFAULT_BASE_YEAR = dt.date.today().year

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
MARKETS = ["JP", "VN", "EN", "ID", "TW", "Others"]
BUSINESS_RAW_MARKETS = {"JP", "VN", "ID", "TW", "US", "Other"}
DATE_HEADER_RE = re.compile(r"^\s*(\d{1,2})/(\d{1,2})\s*$")
SUBGROUP_RE = re.compile(r"^\s*\d+\.")
# Mã dự án + danh sách thị trường + danh sách nền tảng đều sinh từ registry: gõ cứng bất kỳ
# cái nào ở đây nghĩa là sản phẩm khác (hoặc thị trường/nền tảng mới) sẽ KHÔNG khớp file nào
# và bảng điền ra rỗng — không lỗi, chỉ thiếu. Nền tảng lấy view "read" nên có cả rổ 'NA'
# (dòng nguồn không gắn nền tảng): bản gõ cứng cũ `(Adr|iOS|IOS|Web)` bỏ rơi rổ đó, tức mọi
# ô doanh thu điền lên sheet thiếu đúng phần nằm trong file `_NA_` (đo 26/08/2026: 1.849.610
# VND toàn kho). `re.IGNORECASE` đã lo biến thể chữ hoa nên không cần liệt kê 'IOS' riêng.
BUSMETRICS_FILE_RE = re.compile(
    r"^" + re.escape(file_prefix(PROJECT)) + r"busMetrics_(?P<market>"
    + "|".join(re.escape(m) for m in sorted(BUSINESS_RAW_MARKETS))
    + r")_(?P<platform>"
    + "|".join(re.escape(p) for p in platform_codes(view="read"))
    + r")_.*\.csv$",
    re.IGNORECASE,
)
TODO_PREFIX = "TODO"
MARKETING_SUBGROUP_LABELS = [
    "AU tính năng",
    "Tần suất sử dụng (lượt/AU)",
]

SECTION_HEADERS = [
    "CHỈ SỐ KINH DOANH",
    "CHỈ SỐ MARKETING",
    "CHỈ SỐ TRUYỀN THÔNG",
    "CHỈ SỐ IN-APP",
    "CHỈ SỐ DIGITAL",
    "CHỈ SỐ CSKH",
]

FORMULA_SKIP_LABELS = {
    "Me/Re",
    "ARPPU",
    "CR_tổng",
    "StudyScr_Show - MyNoteScr_Show",
    "Tổng traffic",
    "Tổng EGM",
    "CTR",
    "CPI ads tương tác",
    "CPI ads tương tác Sale",
    "Tỉ lệ %",
}


def norm(text: Any) -> str:
    raw = str(text or "").replace("\xa0", " ").strip()
    decomposed = unicodedata.normalize("NFKD", raw)
    ascii_like = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", ascii_like).casefold().strip()


SECTION_BY_NORM = {norm(section): section for section in SECTION_HEADERS}
FORMULA_SKIP_NORMS = {norm(label) for label in FORMULA_SKIP_LABELS}
MARKETING_SUBGROUP_BY_NORM = {norm(label): label for label in MARKETING_SUBGROUP_LABELS}


@dataclass(frozen=True)
class DateRange:
    start: dt.date
    end: dt.date

    def contains(self, value: dt.date) -> bool:
        return self.start <= value <= self.end


@dataclass(frozen=True)
class RowKey:
    section: str
    subgroup: str | None
    label_norm: str


@dataclass
class RowInfo:
    row: int
    section: str
    subgroup: str | None
    label: str
    formula_skip: bool


@dataclass
class ColInfo:
    col: int
    market: str
    date: dt.date
    header: str


@dataclass
class MetricEntry:
    metric_id: str
    section: str
    subgroup: str | None
    label: str
    source: str
    field: str
    market_rule: str
    aggregation: str = ""
    computed: str = ""
    numerator: str = ""
    denominator: str = ""
    minus_field: str = ""
    notes: str = ""

    @property
    def row_key(self) -> RowKey:
        return RowKey(self.section, self.subgroup, norm(self.label))

    @property
    def is_todo(self) -> bool:
        return not self.field or self.field.upper().startswith(TODO_PREFIX)


@dataclass
class SheetLayout:
    rows: dict[RowKey, RowInfo]
    cols: dict[tuple[str, dt.date], ColInfo]
    market_starts: dict[str, int]
    ignored_pre_market_date_cols: list[int]
    warnings: list[str]


@dataclass
class Target:
    metric: MetricEntry
    row: RowInfo
    col: ColInfo
    value: Decimal
    source_detail: str

    @property
    def a1(self) -> str:
        return rowcol_to_a1(self.row.row, self.col.col)


def compact_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def rowcol_to_a1(row: int, col: int) -> str:
    letters = ""
    value = col
    while value:
        value, rem = divmod(value - 1, 26)
        letters = chr(65 + rem) + letters
    return f"{letters}{row}"


def parse_period(raw: str | None) -> DateRange | None:
    if not raw:
        return None
    text = raw.strip()
    if ".." in text:
        left, right = text.split("..", 1)
    elif ":" in text:
        left, right = text.split(":", 1)
    else:
        left = right = text
    try:
        start = dt.date.fromisoformat(left.strip())
        end = dt.date.fromisoformat(right.strip())
    except ValueError as exc:
        raise SystemExit("--period must use YYYY-MM-DD..YYYY-MM-DD") from exc
    if start > end:
        raise SystemExit("--period start must be <= end")
    return DateRange(start, end)


def parse_market_filter(values: list[str] | None) -> set[str] | None:
    if not values:
        return None
    requested: list[str] = []
    for raw in values:
        requested.extend(piece.strip() for piece in raw.split(","))
    normalized: set[str] = set()
    by_norm = {m.upper(): m for m in MARKETS}
    by_norm["OTHERS"] = "Others"
    for market in requested:
        if not market:
            continue
        key = market.upper()
        if key not in by_norm:
            raise SystemExit(f"Unsupported --market {market}. Choose: {', '.join(MARKETS)}")
        normalized.add(by_norm[key])
    return normalized


def parse_source_filter(values: list[str] | None) -> set[str] | None:
    if not values:
        return None
    out: set[str] = set()
    for raw in values:
        out.update(piece.strip().lower() for piece in raw.split(",") if piece.strip())
    allowed = {"busmetrics", "ads", "ga4", "organic"}
    unknown = sorted(out - allowed)
    if unknown:
        raise SystemExit(f"Unsupported --source {', '.join(unknown)}. Choose: {', '.join(sorted(allowed))}")
    return out


def sheet_date_from_header(label: str, *, period: DateRange | None, base_year: int) -> dt.date | None:
    match = DATE_HEADER_RE.match(label or "")
    if not match:
        return None
    day = int(match.group(1))
    month = int(match.group(2))
    candidates: list[dt.date] = []
    for year in [base_year - 1, base_year, base_year + 1]:
        try:
            candidates.append(dt.date(year, month, day))
        except ValueError:
            continue
    if period:
        for candidate in candidates:
            if period.contains(candidate):
                return candidate
        return None
    return dt.date(base_year, month, day)


def get_cell(values: list[list[str]], row_idx: int, col_idx: int) -> str:
    if row_idx >= len(values):
        return ""
    row = values[row_idx]
    return row[col_idx] if col_idx < len(row) else ""


def resolve_layout(values: list[list[str]], *, period: DateRange | None, base_year: int) -> SheetLayout:
    warnings: list[str] = []
    rows: dict[RowKey, RowInfo] = {}
    current_section: str | None = None
    current_subgroup: str | None = None

    for idx, sheet_row in enumerate(values, start=1):
        label = (sheet_row[0] if sheet_row else "").strip()
        if not label:
            continue
        section = SECTION_BY_NORM.get(norm(label))
        if section:
            current_section = section
            current_subgroup = None
            continue
        if current_section is None:
            continue
        marketing_subgroup = (
            MARKETING_SUBGROUP_BY_NORM.get(norm(label))
            if norm(current_section) == norm("CHỈ SỐ MARKETING")
            else None
        )
        if marketing_subgroup:
            current_subgroup = marketing_subgroup
            key = RowKey(current_section, current_subgroup, norm(label))
            info = RowInfo(
                row=idx,
                section=current_section,
                subgroup=current_subgroup,
                label=label,
                formula_skip=False,
            )
            if key not in rows:
                rows[key] = info
            continue
        if SUBGROUP_RE.match(label):
            current_subgroup = label
        formula_skip = norm(label) in FORMULA_SKIP_NORMS
        key = RowKey(current_section, current_subgroup, norm(label))
        info = RowInfo(
            row=idx,
            section=current_section,
            subgroup=current_subgroup,
            label=label,
            formula_skip=formula_skip,
        )
        if key in rows:
            prev = rows[key]
            warnings.append(
                f"Duplicate row key section={current_section!r} subgroup={current_subgroup!r} "
                f"label={label!r}: keep row {prev.row}, ignore row {idx}"
            )
            continue
        rows[key] = info

    max_cols = max((len(row) for row in values), default=0)
    row1 = values[0] if len(values) >= 1 else []
    row3 = values[2] if len(values) >= 3 else []
    market_starts: dict[str, int] = {}
    for col_idx in range(max_cols):
        raw = row1[col_idx].strip() if col_idx < len(row1) else ""
        for market in MARKETS:
            if norm(raw) == norm(market):
                market_starts[market] = col_idx + 1
                break

    missing_markets = [market for market in MARKETS if market not in market_starts]
    if missing_markets:
        warnings.append(f"Missing market headers in row 1: {', '.join(missing_markets)}")

    starts_sorted = sorted((col, market) for market, col in market_starts.items())
    cols: dict[tuple[str, dt.date], ColInfo] = {}
    for idx, (start_col, market) in enumerate(starts_sorted):
        end_col = (starts_sorted[idx + 1][0] - 1) if idx + 1 < len(starts_sorted) else max_cols
        seen_summary = set()
        for col in range(start_col, end_col + 1):
            header = row3[col - 1].strip() if col - 1 < len(row3) else ""
            if norm(header) in {norm("Kế hoạch"), norm("Thực đạt"), norm("%")}:
                seen_summary.add(norm(header))
                continue
            value_date = sheet_date_from_header(header, period=period, base_year=base_year)
            if value_date is None:
                continue
            key = (market, value_date)
            if key in cols:
                warnings.append(
                    f"Duplicate date column for market={market} date={value_date}: "
                    f"keep {rowcol_to_a1(3, cols[key].col)}, ignore {rowcol_to_a1(3, col)}"
                )
                continue
            cols[key] = ColInfo(col=col, market=market, date=value_date, header=header)
        if not {"ke hoach", "thuc dat", "%"} & seen_summary:
            warnings.append(f"Market block {market} has no summary labels in row 3")

    first_market_start = min(market_starts.values(), default=max_cols + 1)
    ignored_pre_market_date_cols = []
    for col in range(1, first_market_start):
        header = row3[col - 1].strip() if col - 1 < len(row3) else ""
        if DATE_HEADER_RE.match(header):
            ignored_pre_market_date_cols.append(col)

    return SheetLayout(
        rows=rows,
        cols=cols,
        market_starts=market_starts,
        ignored_pre_market_date_cols=ignored_pre_market_date_cols,
        warnings=warnings,
    )


def load_metric_map(path: Path) -> tuple[list[MetricEntry], dict[str, list[str]]]:
    # campaign_kpi_map.json dùng hình thái theo-sản-phẩm ({_default, "<MÃ>": {metrics, market_rules}}).
    # Đọc qua load_product_json để lấy đúng khối của sản phẩm đang chạy (fail-loud nếu thiếu);
    # đọc thẳng payload.get("metrics") ở gốc sẽ ra rỗng và điền 0 ô mà không báo lỗi.
    payload = load_product_json(path, PROJECT)
    rules = payload.get("market_rules") or {}
    metrics: list[MetricEntry] = []
    for raw in payload.get("metrics") or []:
        metrics.append(
            MetricEntry(
                metric_id=str(raw.get("metric_id") or ""),
                section=str(raw.get("section") or "").strip(),
                subgroup=(str(raw.get("subgroup")).strip() if raw.get("subgroup") is not None else None),
                label=str(raw.get("label") or "").strip(),
                source=str(raw.get("source") or "").strip().lower(),
                field=str(raw.get("field") or "").strip(),
                market_rule=str(raw.get("market_rule") or "").strip(),
                aggregation=str(raw.get("aggregation") or "").strip(),
                computed=str(raw.get("computed") or "").strip(),
                numerator=str(raw.get("numerator") or "").strip(),
                denominator=str(raw.get("denominator") or "").strip(),
                minus_field=str(raw.get("minus_field") or "").strip(),
                notes=str(raw.get("notes") or "").strip(),
            )
        )
    return metrics, {str(k): [str(vv) for vv in v] for k, v in rules.items()}


def market_list_for(entry: MetricEntry, rules: dict[str, list[str]], requested: set[str] | None) -> list[str]:
    raw_markets = rules.get(entry.market_rule)
    if raw_markets is None:
        raw_markets = MARKETS
    out = [market for market in MARKETS if market in raw_markets]
    if requested is not None:
        out = [market for market in out if market in requested]
    return out


def read_sheet_values(spreadsheet_id: str, worksheet_name: str, credentials_path: Path) -> tuple[Any, list[list[str]]]:
    if not credentials_path.exists():
        raise SystemExit(f"Google credentials not found: {credentials_path}")
    creds = Credentials.from_service_account_file(str(credentials_path), scopes=SCOPES)
    client = gspread.authorize(creds)
    worksheet = client.open_by_key(spreadsheet_id).worksheet(worksheet_name)
    return worksheet, worksheet.get_all_values()


def parse_number(value: Any) -> Decimal | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    text = text.replace("\ufeff", "").replace("\xa0", " ").strip()
    negative = text.startswith("(") and text.endswith(")")
    text = text.strip("()")
    text = re.sub(r"[^\d,\.\-%]", "", text)
    if not text:
        return None
    if text.endswith("%"):
        text = text[:-1]
    if "," in text and "." in text:
        text = text.replace(",", "")
    elif "," in text and "." not in text:
        parts = text.split(",")
        if len(parts[-1]) == 3 and all(len(part) == 3 for part in parts[1:]):
            text = text.replace(",", "")
        else:
            text = text.replace(",", ".")
    elif "." in text:
        parts = text.split(".")
        if len(parts) > 1 and all(len(part) == 3 for part in parts[1:]):
            text = text.replace(".", "")
    try:
        value_decimal = Decimal(text)
    except InvalidOperation:
        return None
    return -value_decimal if negative else value_decimal


def format_decimal(value: Decimal) -> str:
    text = format(value.quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP), "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def parse_any_date(value: Any) -> dt.date | None:
    text = str(value or "").strip()
    if not text:
        return None
    if re.fullmatch(r"\d{8}", text):
        try:
            return dt.datetime.strptime(text, "%Y%m%d").date()
        except ValueError:
            return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d", "%d-%m-%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    match = re.match(r"^(\d{1,2})\s+thg\s+(\d{1,2}),\s*(\d{4})$", text, re.IGNORECASE)
    if match:
        return dt.date(int(match.group(3)), int(match.group(2)), int(match.group(1)))
    return None


def iter_csv_rows(path: Path) -> Iterable[dict[str, str]]:
    encodings = ["utf-8-sig", "utf-16", "cp1258", "cp1252"]
    last_error: Exception | None = None
    for encoding in encodings:
        try:
            with path.open("r", encoding=encoding, newline="") as handle:
                sample = handle.read(4096)
                handle.seek(0)
                try:
                    dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
                except csv.Error:
                    dialect = csv.excel
                reader = csv.DictReader(handle, dialect=dialect)
                for row in reader:
                    yield {str(k or "").strip(): str(v or "").strip() for k, v in row.items()}
                return
        except UnicodeError as exc:
            last_error = exc
            continue
    if last_error:
        raise last_error


def find_value(row: dict[str, str], field: str) -> str | None:
    target = norm(field)
    for key, value in row.items():
        if norm(key) == target:
            return value
    return None


def date_filter_matches(value: dt.date, period: DateRange | None) -> bool:
    return True if period is None else period.contains(value)


def add_value(
    values: dict[tuple[str, str, dt.date], Decimal],
    source: str,
    field: str,
    market: str,
    date_value: dt.date,
    number: Decimal,
) -> None:
    key = (source, norm(field), market, date_value)
    values[key] = values.get(key, Decimal("0")) + number


def load_busmetrics(
    raw_dir: Path,
    fields: set[str],
    period: DateRange | None,
    warnings: list[str],
) -> dict[tuple[str, str, dt.date], Decimal]:
    values: dict[tuple[str, str, dt.date], Decimal] = {}
    if not fields:
        return values
    base = raw_dir / "Business Metrics"
    if not base.exists():
        warnings.append(f"Missing source directory: {compact_path(base)}")
        return values

    dedup: dict[tuple[str, str, dt.date, str], tuple[float, Decimal, Path]] = {}
    files = [path for path in base.rglob("*.csv") if BUSMETRICS_FILE_RE.match(path.name)]
    if not files:
        warnings.append(f"No Business Metrics CSV files matched under {compact_path(base)}")
        return values

    for path in files:
        match = BUSMETRICS_FILE_RE.match(path.name)
        if not match:
            continue
        raw_market = match.group("market")
        if raw_market.lower() == "other":
            raw_market = "Other"
        elif raw_market.upper() != "US":
            raw_market = raw_market.upper()
        platform = match.group("platform").lower()
        mtime = path.stat().st_mtime
        try:
            rows = iter_csv_rows(path)
            for row in rows:
                date_value = parse_any_date(find_value(row, "Date"))
                if date_value is None or not date_filter_matches(date_value, period):
                    continue
                for field in fields:
                    raw_value = find_value(row, field)
                    number = parse_number(raw_value)
                    if number is None:
                        continue
                    key = (raw_market, platform, date_value, norm(field))
                    prev = dedup.get(key)
                    if prev is None or mtime >= prev[0]:
                        dedup[key] = (mtime, number, path)
        except Exception as exc:  # keep fill resilient across messy raw files
            warnings.append(f"Skip unreadable Business Metrics file {compact_path(path)}: {exc}")

    for (raw_market, _platform, date_value, field_norm), (_mtime, number, _path) in dedup.items():
        if raw_market in {"JP", "VN", "ID", "TW"}:
            market = raw_market
        elif raw_market in {"US", "Other"}:
            market = "Others"
        else:
            continue
        # recover original requested field by normalized key for output consistency
        requested_field = next((field for field in fields if norm(field) == field_norm), field_norm)
        add_value(values, "busmetrics", requested_field, market, date_value, number)
    return values


def load_ads(
    raw_dir: Path,
    fields: set[str],
    period: DateRange | None,
    warnings: list[str],
) -> dict[tuple[str, str, dt.date], Decimal]:
    values: dict[tuple[str, str, dt.date], Decimal] = {}
    if not fields:
        return values
    # Tên file gộp phải MANG MÃ SẢN PHẨM (`paid_ads_{MÃ}_all_cleaned.csv`): tên cố định cũ
    # khiến sản phẩm thứ hai ghi đè lên file của sản phẩm thứ nhất mà không báo gì.
    # Thư mục vẫn lấy từ tham số `raw_dir` chứ KHÔNG giải lại theo `PROJECT` — `--raw-dir`
    # là cách người dùng chỉ định cây dữ liệu, bỏ nó đi là mở đường ghép paid ads của sản
    # phẩm này với BusMetrics của sản phẩm kia trong cùng một bảng.
    cleaned = raw_dir / "UA" / "Paid Ads" / "Cleaned"
    path = cleaned / paid_spine_name("all", PROJECT)
    if not path.exists():
        legacy = cleaned / paid_spine_legacy_name("all")
        if legacy.exists():
            path = legacy
    if not path.exists():
        warnings.append(f"Missing paid ads source: {compact_path(path)}")
        return values
    try:
        for row in iter_csv_rows(path):
            date_value = parse_any_date(find_value(row, "date"))
            if date_value is None or not date_filter_matches(date_value, period):
                continue
            raw_market = (find_value(row, "market") or find_value(row, "country_code") or "").strip()
            market = normalize_output_market(raw_market)
            if not market:
                continue
            for field in fields:
                raw_value = find_value(row, field)
                number = parse_number(raw_value)
                if number is not None:
                    add_value(values, "ads", field, market, date_value, number)
    except Exception as exc:
        warnings.append(f"Skip unreadable paid ads source {compact_path(path)}: {exc}")
    return values


def load_generic_ga4(
    raw_dir: Path,
    fields: set[str],
    period: DateRange | None,
    warnings: list[str],
) -> dict[tuple[str, str, dt.date], Decimal]:
    values: dict[tuple[str, str, dt.date], Decimal] = {}
    if not fields:
        return values
    base = raw_dir / "GA4"
    if not base.exists():
        warnings.append(f"Missing GA4 source directory: {compact_path(base)}")
        return values
    date_candidates = ["date", "Date", "event_date", "day"]
    market_candidates = ["market", "Market", "country", "country_code", "Country"]
    files = list(base.rglob("*.csv"))
    if not files:
        warnings.append(f"No GA4 CSV files under {compact_path(base)}")
        return values
    for path in files:
        try:
            for row in iter_csv_rows(path):
                raw_date = next((find_value(row, key) for key in date_candidates if find_value(row, key)), None)
                date_value = parse_any_date(raw_date)
                if date_value is None or not date_filter_matches(date_value, period):
                    continue
                raw_market = next((find_value(row, key) for key in market_candidates if find_value(row, key)), "")
                market = normalize_output_market(raw_market)
                if not market:
                    continue
                for field in fields:
                    raw_value = find_value(row, field)
                    number = parse_number(raw_value)
                    if number is not None:
                        add_value(values, "ga4", field, market, date_value, number)
        except Exception as exc:
            warnings.append(f"Skip unreadable GA4 file {compact_path(path)}: {exc}")
    return values


def load_organic(
    raw_dir: Path,
    fields: set[str],
    period: DateRange | None,
    warnings: list[str],
) -> dict[tuple[str, str, dt.date], Decimal]:
    values: dict[tuple[str, str, dt.date], Decimal] = {}
    if not fields:
        return values
    base = raw_dir / "Social Data"
    if not base.exists():
        warnings.append(f"Missing organic source directory: {compact_path(base)}")
        return values
    files = list(base.glob("organic_posts_*.csv"))
    if not files:
        warnings.append(f"No organic_posts_*.csv files under {compact_path(base)}")
        return values
    for path in files:
        market_from_file = parse_market_from_organic_filename(path.name)
        try:
            for row in iter_csv_rows(path):
                raw_date = find_value(row, "created_time") or find_value(row, "date")
                date_value = parse_any_date(str(raw_date)[:10])
                if date_value is None or not date_filter_matches(date_value, period):
                    continue
                raw_market = find_value(row, "market") or market_from_file
                market = normalize_output_market(raw_market)
                if not market:
                    continue
                if "post_count" in {norm(f) for f in fields}:
                    add_value(values, "organic", "post_count", market, date_value, Decimal("1"))
                for field in fields:
                    if norm(field) == norm("post_count"):
                        continue
                    raw_value = find_value(row, field)
                    number = parse_number(raw_value)
                    if number is not None:
                        add_value(values, "organic", field, market, date_value, number)
        except Exception as exc:
            warnings.append(f"Skip unreadable organic file {compact_path(path)}: {exc}")
    return values


def parse_market_from_organic_filename(name: str) -> str:
    match = re.match(r"organic_posts_([A-Za-z]+)_\d{8}\.csv$", name)
    return match.group(1) if match else ""


def normalize_output_market(raw_market: Any) -> str:
    text = str(raw_market or "").strip()
    upper = text.upper()
    if upper in {"JP", "VN", "EN", "ID", "TW"}:
        return upper
    if upper in {"US", "OTHER", "OTHERS", "GB", "AU", "CA"}:
        return "Others"
    return ""


def collect_source_values(
    raw_dir: Path,
    entries: list[MetricEntry],
    period: DateRange | None,
    source_filter: set[str] | None,
    warnings: list[str],
) -> dict[tuple[str, str, dt.date], Decimal]:
    needed: dict[str, set[str]] = {"busmetrics": set(), "ads": set(), "ga4": set(), "organic": set()}
    for entry in entries:
        if source_filter and entry.source not in source_filter:
            continue
        if entry.is_todo:
            warnings.append(f"TODO field skipped: {entry.metric_id} -> {entry.field}")
            continue
        if entry.source not in needed:
            warnings.append(f"Unsupported source for {entry.metric_id}: {entry.source}")
            continue
        needed[entry.source].add(entry.field)
        if entry.minus_field:
            needed[entry.source].add(entry.minus_field)

    values: dict[tuple[str, str, dt.date], Decimal] = {}
    for loaded in [
        load_busmetrics(raw_dir, needed["busmetrics"], period, warnings),
        load_ads(raw_dir, needed["ads"], period, warnings),
        load_generic_ga4(raw_dir, needed["ga4"], period, warnings),
        load_organic(raw_dir, needed["organic"], period, warnings),
    ]:
        values.update(loaded)
    return values


def add_demo_fixture(
    values: dict[tuple[str, str, dt.date], Decimal],
    entries: list[MetricEntry],
    fixture_date: dt.date,
) -> None:
    fixture_by_metric_id = {
        "owned_reach": Decimal("1111"),
        "seeding_reach": Decimal("2222"),
        "business_orders": Decimal("33"),
        "cskh_total_orders": Decimal("44"),
    }
    for entry in entries:
        value = fixture_by_metric_id.get(entry.metric_id)
        if value is None:
            continue
        values[(entry.source, norm(entry.field), "VN", fixture_date)] = value


def build_targets(
    layout: SheetLayout,
    entries: list[MetricEntry],
    rules: dict[str, list[str]],
    values: dict[tuple[str, str, dt.date], Decimal],
    period: DateRange | None,
    requested_markets: set[str] | None,
    source_filter: set[str] | None,
    warnings: list[str],
    show_missing: bool,
) -> list[Target]:
    dates = sorted({date_value for _market, date_value in layout.cols.keys() if period is None or period.contains(date_value)})
    targets: list[Target] = []
    for entry in entries:
        if source_filter and entry.source not in source_filter:
            continue
        row = layout.rows.get(entry.row_key)
        if row is None:
            warnings.append(
                f"Metric row not found: {entry.metric_id} section={entry.section!r} "
                f"subgroup={entry.subgroup!r} label={entry.label!r}"
            )
            continue
        if row.formula_skip:
            warnings.append(f"Formula-skip row not written: {entry.metric_id} at row {row.row}")
            continue
        markets = market_list_for(entry, rules, requested_markets)
        for market in markets:
            for date_value in dates:
                col = layout.cols.get((market, date_value))
                if col is None:
                    continue
                value_key = (entry.source, norm(entry.field), market, date_value)
                value = values.get(value_key)
                if value is None:
                    if show_missing and not entry.is_todo:
                        warnings.append(
                            f"Missing value: {entry.metric_id} source={entry.source} field={entry.field!r} "
                            f"market={market} date={date_value}"
                        )
                    continue
                source_detail = f"{entry.source}.{entry.field}"
                if entry.minus_field:
                    # RE (IAP + Pur) = Re - Admob: trừ doanh thu quảng cáo khỏi tổng Re.
                    # Admob thiếu ngày đó coi như 0 (Re đã có thì không đục thủng giá trị).
                    minus_val = values.get((entry.source, norm(entry.minus_field), market, date_value)) or Decimal("0")
                    value = value - minus_val
                    source_detail = f"{entry.source}.({entry.field}-{entry.minus_field})"
                targets.append(Target(entry, row, col, value, source_detail))
    return targets


def print_resolver_checks(layout: SheetLayout, period: DateRange | None) -> None:
    check_date = dt.date(2026, 7, 22)
    if period and not period.contains(check_date):
        check_date = period.start
    checks = [
        ("owned_reach", RowKey("CHỈ SỐ TRUYỀN THÔNG", "1. Owned media", norm("Reach")), "VN", check_date),
        ("seeding_reach", RowKey("CHỈ SỐ TRUYỀN THÔNG", "3. Seeding tính năng", norm("Reach")), "VN", check_date),
        ("business_orders", RowKey("CHỈ SỐ KINH DOANH", "1. RE (IAP + Pur)", norm("Số đơn")), "VN", check_date),
        ("cskh_total_orders", RowKey("CHỈ SỐ CSKH", None, norm("Tổng đơn")), "VN", check_date),
    ]
    print("\nRESOLVER CHECKS")
    resolved_cells: dict[str, str] = {}
    for name, row_key, market, date_value in checks:
        row = layout.rows.get(row_key)
        col = layout.cols.get((market, date_value))
        status = "OK" if row and col else "MISSING"
        cell = rowcol_to_a1(row.row, col.col) if row and col else ""
        resolved_cells[name] = cell
        print(
            f"{status}\t{name}\tsection={row_key.section}\tsubgroup={row_key.subgroup or ''}\t"
            f"market={market}\tdate={date_value}\tcell={cell}"
        )
    owned = resolved_cells.get("owned_reach")
    seeding = resolved_cells.get("seeding_reach")
    print(f"CHECK_DUP_LABEL_REACH\t{'OK' if owned and seeding and owned != seeding else 'FAIL'}\towned={owned}\tseeding={seeding}")
    business = resolved_cells.get("business_orders")
    cskh = resolved_cells.get("cskh_total_orders")
    print(f"CHECK_ORDER_LABELS\t{'OK' if business and cskh and business != cskh else 'FAIL'}\tbusiness={business}\tcskh={cskh}")
    ignored = [rowcol_to_a1(3, col) for col in layout.ignored_pre_market_date_cols]
    mapped_before_first_market = [
        rowcol_to_a1(3, col.col)
        for col in layout.cols.values()
        if layout.market_starts and col.col < min(layout.market_starts.values())
    ]
    print(
        "CHECK_IGNORE_MAY_BLOCK\t"
        f"{'OK' if ignored and not mapped_before_first_market else 'FAIL'}\t"
        f"ignored_date_cols={len(ignored)}\tmapped_before_first_market={mapped_before_first_market}"
    )


def print_targets(targets: list[Target], *, limit: int | None) -> None:
    print("\nDRY-RUN TABLE" if limit != 0 else "\nTARGET SUMMARY")
    print("metric_id\tmetric\tmarket\tdate\tcell\tvalue\tsource")
    rows = targets if limit is None else targets[:limit]
    for target in rows:
        metric_name = " > ".join(piece for piece in [target.row.section, target.row.subgroup, target.row.label] if piece)
        print(
            f"{target.metric.metric_id}\t{metric_name}\t{target.col.market}\t{target.col.date.isoformat()}\t"
            f"{target.a1}\t{format_decimal(target.value)}\t{target.source_detail}"
        )
    if limit is not None and len(targets) > limit:
        print(f"... truncated {len(targets) - limit} rows; rerun with --limit 0 for all")


def cell_number(value: Decimal) -> int | float:
    # Ghi SỐ, không ghi chuỗi: sheet locale vi_VN hiểu "." trong chuỗi "15098758.087639" là dấu
    # phân nhóm nghìn → USER_ENTERED biến nó thành 15.098.758.087.639 (sai ~10^6). Giá trị số thì
    # không qua bước parse theo locale nên an toàn ở mọi locale. Nguyên → int (giữ Số đơn sạch).
    return int(value) if value == value.to_integral_value() else float(value)


def commit_targets(worksheet: Any, targets: list[Target]) -> None:
    cells = [gspread.Cell(row=target.row.row, col=target.col.col, value=cell_number(target.value)) for target in targets]
    if not cells:
        print("No cells to update.")
        return
    worksheet.update_cells(cells, value_input_option="USER_ENTERED")
    print(f"Updated {len(cells)} cells.")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--spreadsheet-id", default=DEFAULT_SPREADSHEET_ID)
    parser.add_argument("--worksheet", default=DEFAULT_WORKSHEET)
    parser.add_argument("--credentials", default=str(DEFAULT_CREDENTIALS))
    parser.add_argument("--map", default=str(DEFAULT_MAP), help="Path to campaign_kpi_map.json")
    parser.add_argument("--raw-dir", default=str(DEFAULT_RAW_DIR))
    parser.add_argument("--period", help="YYYY-MM-DD..YYYY-MM-DD. If omitted, use all resolved sheet dates.")
    parser.add_argument("--market", action="append", help="Market filter, comma-separated or repeated.")
    parser.add_argument("--source", action="append", help="Source filter: busmetrics,ads,ga4,organic.")
    parser.add_argument("--commit", action="store_true", help="Actually write resolved daily cells. Default is dry-run.")
    parser.add_argument("--show-missing", action="store_true", help="Warn for every missing source value.")
    parser.add_argument("--check-resolver", action="store_true", help="Print hard resolver checks for duplicate labels/month-5 block.")
    parser.add_argument("--demo-fixture", action="store_true", help="Inject in-memory fixture values for resolver demonstration only.")
    parser.add_argument("--base-year", type=int, default=DEFAULT_BASE_YEAR, help="Year used for dd/mm headers when --period is omitted.")
    parser.add_argument("--limit", type=int, default=200, help="Max target rows to print; 0 means all.")
    return parser


def main() -> int:
    parser = build_arg_parser()
    args = parser.parse_args()
    if args.commit and args.demo_fixture:
        raise SystemExit("--demo-fixture is only for dry-run resolver checks; remove it before --commit.")

    credentials_path = Path(args.credentials)
    if not credentials_path.is_absolute():
        credentials_path = ROOT / credentials_path
    map_path = Path(args.map)
    if not map_path.is_absolute():
        map_path = ROOT / map_path
    raw_dir = Path(args.raw_dir)
    if not raw_dir.is_absolute():
        raw_dir = ROOT / raw_dir

    period = parse_period(args.period)
    requested_markets = parse_market_filter(args.market)
    source_filter = parse_source_filter(args.source)

    entries, rules = load_metric_map(map_path)
    worksheet, values = read_sheet_values(args.spreadsheet_id, args.worksheet, credentials_path)
    layout = resolve_layout(values, period=period, base_year=args.base_year)

    warnings = list(layout.warnings)
    source_values = collect_source_values(raw_dir, entries, period, source_filter, warnings)
    if args.demo_fixture:
        fixture_date = dt.date(2026, 7, 22)
        if period:
            fixture_date = period.start
        add_demo_fixture(source_values, entries, fixture_date)
        warnings.append(f"Demo fixture enabled for VN/{fixture_date}; values are not from Raw Data.")

    targets = build_targets(
        layout,
        entries,
        rules,
        source_values,
        period,
        requested_markets,
        source_filter,
        warnings,
        args.show_missing,
    )

    print(
        f"Sheet resolved: rows={len(layout.rows)} metric/date columns={len(layout.cols)} "
        f"market_starts={layout.market_starts}"
    )
    print(f"Mode: {'COMMIT' if args.commit else 'DRY-RUN'}")
    if args.check_resolver:
        print_resolver_checks(layout, period)

    limit = None if args.limit == 0 else args.limit
    print_targets(targets, limit=limit)

    if warnings:
        print("\nWARNINGS")
        for warning in warnings[:200]:
            print(f"- {warning}")
        if len(warnings) > 200:
            print(f"- ... truncated {len(warnings) - 200} warnings")

    if args.commit:
        commit_targets(worksheet, targets)
    else:
        print("\nNo Google Sheet write executed. Rerun with --commit to write daily cells.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
