#!/usr/bin/env python3
"""Compare Power BI auto export against the manual Business Metrics workbook."""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
import warnings
from datetime import date, datetime
from pathlib import Path
from typing import Any

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map, markets as _registry_markets  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANUAL = raw_dir("Business Metrics", "2026", f"{FP}busMetrics_v2_T4T5_2026.xlsx", code=PROJECT)
# Tên thị trường theo cách Power BI gọi — đọc registry, giữ nguyên thứ tự cũ.
DEFAULT_MARKETS = tuple(
    m["powerbi_name"] for m in _registry_markets(view="bm_parse") if m.get("powerbi_name")
)
DEFAULT_PLATFORMS = ("Android", "iOS", "Web")
DEFAULT_METRICS = ("Re", "IAP", "Admob", "Số Đơn", "User Tổng", "ME Tổng")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Reconcile Power BI auto BusMetrics export against manual export.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--auto", required=True, type=Path, help="Auto-pulled XLSX from scripts/powerbi_pull.py.")
    parser.add_argument("--manual", type=Path, default=DEFAULT_MANUAL, help="Manual ground-truth XLSX.")
    parser.add_argument("--month", default="2026-05", help="Month_Year to compare, YYYY-MM.")
    parser.add_argument("--tolerance-pct", type=float, default=2.0, help="Pass threshold for absolute percent difference.")
    parser.add_argument("--markets", default=",".join(DEFAULT_MARKETS), help="Comma-separated countries to compare.")
    parser.add_argument("--platforms", default=",".join(DEFAULT_PLATFORMS), help="Comma-separated platforms to compare.")
    parser.add_argument("--metrics", default=",".join(DEFAULT_METRICS), help="Comma-separated metrics to compare.")
    return parser.parse_args()


def fold_text(value: str | None) -> str:
    normalized = unicodedata.normalize("NFD", (value or "").strip())
    normalized = "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", normalized.replace("đ", "d").replace("Đ", "D")).lower()


def month_value(value: Any) -> str | None:
    if isinstance(value, datetime):
        return value.strftime("%Y-%m")
    if isinstance(value, date):
        return value.strftime("%Y-%m")
    if isinstance(value, str):
        text = value.strip()
        if re.fullmatch(r"\d{4}-\d{2}", text):
            return text
        m = re.match(r"(\d{4})-(\d{2})-\d{2}", text)
        if m:
            return f"{m.group(1)}-{m.group(2)}"
    return None


def number(value: Any) -> float:
    if value is None or value == "":
        return 0.0
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", "")
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def find_header(rows: list[list[Any]]) -> tuple[int, list[str]]:
    for index, row in enumerate(rows):
        if row and row[0] == "Month_Year":
            return index, [str(value) if value is not None else "" for value in row]
    raise RuntimeError("Không tìm thấy header Month_Year.")


def read_workbook(path: Path, month: str) -> tuple[dict[tuple[str, str], dict[str, float]], str | None, int]:
    from openpyxl import load_workbook

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Workbook contains no default style")
        workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = workbook["Export"] if "Export" in workbook.sheetnames else workbook[workbook.sheetnames[0]]
        rows = [list(row) for row in sheet.iter_rows(values_only=True)]
    finally:
        workbook.close()

    header_index, header = find_header(rows)
    col = {name: idx for idx, name in enumerate(header) if name}
    required = {"Country", "Platform", *DEFAULT_METRICS}
    missing = sorted(required - set(col))
    if missing:
        raise RuntimeError(f"{path} thiếu cột: {', '.join(missing)}")

    data: dict[tuple[str, str], dict[str, float]] = {}
    count = 0
    page_name: str | None = None
    for row in rows[header_index + 1 :]:
        text = "\n".join(str(value) for value in row if value is not None)
        if "Bộ lọc" in text or "Filter" in text:
            for line in text.splitlines():
                if fold_text(line).startswith("page "):
                    match = re.search(r"page\s+l\S*\s+(.+)", line, flags=re.I)
                    if match:
                        page_name = re.sub(r"\s+", " ", match.group(1)).strip()
            continue
        if month_value(row[0] if row else None) != month:
            continue
        country = row[col["Country"]] if col["Country"] < len(row) else None
        platform = row[col["Platform"]] if col["Platform"] < len(row) else None
        if not country or not platform:
            continue
        key = (str(country), str(platform))
        bucket = data.setdefault(key, {metric: 0.0 for metric in DEFAULT_METRICS})
        for metric in DEFAULT_METRICS:
            bucket[metric] += number(row[col[metric]] if col[metric] < len(row) else None)
        count += 1
    return data, page_name, count


def format_number(value: float) -> str:
    if abs(value) < 0.000001:
        return "0"
    return f"{value:,.0f}"


def format_diff(auto: float, manual: float) -> str:
    if abs(manual) < 0.000001:
        if abs(auto) < 0.000001:
            return "0.00%"
        return "n/a"
    return f"{((auto - manual) / manual) * 100:,.2f}%"


def main() -> int:
    args = parse_args()
    auto_path = args.auto if args.auto.is_absolute() else (REPO_ROOT / args.auto)
    manual_path = args.manual if args.manual.is_absolute() else (REPO_ROOT / args.manual)
    markets = [item.strip() for item in args.markets.split(",") if item.strip()]
    platforms = [item.strip() for item in args.platforms.split(",") if item.strip()]
    metrics = [item.strip() for item in args.metrics.split(",") if item.strip()]

    auto, auto_page, auto_rows = read_workbook(auto_path, args.month)
    manual, manual_page, manual_rows = read_workbook(manual_path, args.month)

    print(f"# Power BI Reconciliation {args.month}")
    print()
    print(f"- Auto: `{auto_path}`")
    print(f"- Manual: `{manual_path}`")
    print(f"- Auto page caption: `{auto_page or 'unknown'}`; rows read: {auto_rows}")
    print(f"- Manual page caption: `{manual_page or 'unknown'}`; rows read: {manual_rows}")
    print(f"- Tolerance: ±{args.tolerance_pct:.1f}%")
    print()
    print("| Market | Platform | Metric | Auto | Manual | Diff | Verdict |")
    print("|---|---|---|---:|---:|---:|---|")
    failures = 0
    total = 0
    for market in markets:
        for platform in platforms:
            for metric in metrics:
                auto_value = auto.get((market, platform), {}).get(metric, 0.0)
                manual_value = manual.get((market, platform), {}).get(metric, 0.0)
                if abs(manual_value) < 0.000001:
                    diff_value = 0.0 if abs(auto_value) < 0.000001 else float("inf")
                else:
                    diff_value = abs((auto_value - manual_value) / manual_value) * 100
                verdict = "PASS" if diff_value <= args.tolerance_pct else "FAIL"
                failures += int(verdict == "FAIL")
                total += 1
                print(
                    f"| {market} | {platform} | {metric} | {format_number(auto_value)} | "
                    f"{format_number(manual_value)} | {format_diff(auto_value, manual_value)} | {verdict} |"
                )
    print()
    print(f"Summary: {total - failures}/{total} PASS, {failures}/{total} FAIL")
    return 0 if failures == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
