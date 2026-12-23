#!/usr/bin/env python3
"""Export sales package mix by market and platform from Power BI.

This is an orchestrator around ``powerbi_pull.py``. It keeps the generic
Power BI export flow in one place, but adds the repeatable loop needed for
ARPPU-by-package analysis.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import json
import sys
import tempfile
import time
import warnings
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import powerbi_pull as p  # noqa: E402

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


SECTION_ID = "d505190fbfe381b19d68"
REVENUE_VISUAL_CANDIDATES = ("Total Revenue by Sub Duration", "Total Revenue")
ORDERS_VISUAL_CANDIDATES = ("Order Number by Sub Duration", "Order Number")
MARKET_COUNTRY_LABELS = {
    "JP": "Japan",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "TW": "Taiwan",
    "US": "United States",
}
PLATFORM_LABELS = ("Android", "iOS", "Web")


@dataclass
class MetricRow:
    date: str
    subduration: str
    value: Decimal | None


@dataclass
class ComboResult:
    market: str
    country_label: str
    platform: str
    revenue_rows: list[MetricRow]
    order_rows: list[MetricRow]
    merged_rows: list[dict[str, str | Decimal | None]]
    revenue_file: Path | None
    orders_file: Path | None
    skipped: bool = False
    error: str | None = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pull sales package Revenue/Orders by market x platform from Power BI.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument(
        "--month",
        default=argparse.SUPPRESS,
        help="Closed month to pull, YYYY-MM. Defaults to 2026-05 when no range is given.",
    )
    parser.add_argument(
        "--from",
        dest="from_month",
        default=argparse.SUPPRESS,
        help="First closed month in range, YYYY-MM. Must be used with --to.",
    )
    parser.add_argument(
        "--to",
        dest="to_month",
        default=argparse.SUPPRESS,
        help="Last closed month in range, YYYY-MM. Must be used with --from.",
    )
    parser.add_argument("--section", default=SECTION_ID, help="Power BI section/page id.")
    parser.add_argument(
        "--project",
        default=None,
        help="Chọn filter Project trên report trước khi kéo (vd Mazii, Migii, Hanzii). "
        "Bỏ trống = giữ Project mặc định report đang nhớ (hiện là Mazii). "
        "Product-agnostic: đổi tên project để kéo dữ liệu dự án khác.",
    )
    parser.add_argument("--report-url", help="Full Power BI report URL. Overrides --section.")
    parser.add_argument(
        "--out",
        type=Path,
        help="Output CSV path. Defaults to Raw Data/Business Metrics/Sales Package Structure/<year>/...",
    )
    parser.add_argument("--headed", action="store_true", help="Run browser headed for debugging.")
    parser.add_argument("--pilot-only", action="store_true", help="Only run the JP x iOS pilot.")
    parser.add_argument("--skip-discovery", action="store_true", help="Skip slicer option discovery printout.")
    parser.add_argument("--render-timeout-ms", type=int, default=p.RENDER_TIMEOUT_MS)
    parser.add_argument("--download-timeout-ms", type=int, default=p.DOWNLOAD_TIMEOUT_MS)
    args = parser.parse_args()
    validate_period_args(args)
    return args


def month_range_bounds(from_month: str, to_month: str) -> tuple[date, date]:
    from_year, from_mon = p.parse_month_value(from_month)
    to_year, to_mon = p.parse_month_value(to_month)
    start = date(from_year, from_mon, 1)
    end = date(to_year, to_mon, calendar.monthrange(to_year, to_mon)[1])
    if start > end:
        raise p.PowerBIAbort("--from phải nhỏ hơn hoặc bằng --to.")
    return start, end


def validate_period_args(args: argparse.Namespace) -> None:
    month = getattr(args, "month", None)
    from_month = getattr(args, "from_month", None)
    to_month = getattr(args, "to_month", None)
    has_range = bool(from_month or to_month)
    if month and has_range:
        raise p.PowerBIAbort("--month và cặp --from/--to loại trừ lẫn nhau; chỉ dùng một kiểu date filter.")
    if has_range:
        if not from_month or not to_month:
            raise p.PowerBIAbort("--from và --to phải đi theo cặp.")
        start, end = month_range_bounds(from_month, to_month)
        args.start = start.isoformat()
        args.end = end.isoformat()
        args.month = None
        args.from_month = from_month
        args.to_month = to_month
    else:
        args.month = month or "2026-05"
        p.parse_month_value(args.month)
        args.start = None
        args.end = None
        args.from_month = None
        args.to_month = None
    p.validate_date_filter_args(args)


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def period_label(args: argparse.Namespace) -> str:
    if args.from_month and args.to_month:
        return f"{args.from_month}_{args.to_month}"
    return str(args.month)


def default_output_path(args: argparse.Namespace) -> Path:
    base_month = args.from_month or args.month
    year = p.parse_month_value(base_month)[0]
    return (
        raw_dir("Business Metrics", "Sales Package Structure", code=PROJECT)
        / str(year)
        / f"{FP}salesPkgMix_byMarketPlatform_{period_label(args)}.csv"
    )


def slicer_range_for_period(args: argparse.Namespace) -> tuple[str, str]:
    date_range = p.slicer_range_for_args(args)
    if not date_range:
        raise p.PowerBIAbort("Không xác định được Date Range slicer từ CLI args.")
    return date_range


def export_args(args: argparse.Namespace, visual_name: str) -> argparse.Namespace:
    return argparse.Namespace(
        visual=visual_name,
        visual_index=None,
        section=args.section if not args.report_url else None,
        report_url=args.report_url,
        data="summarized",
        format="xlsx",
        render_timeout_ms=args.render_timeout_ms,
        download_timeout_ms=args.download_timeout_ms,
        month=args.month,
        start=args.start,
        end=args.end,
    )


def norm_js() -> str:
    return "const norm = s => (s || '').trim().replace(/\\s+/g, ' ');"


def slicer_body_visible(page, list_aria: str) -> bool:
    for frame in p.all_frames(page):
        try:
            visible = frame.evaluate(
                """
                ({listAria}) => {
                  const visible = el => {
                    const r = el.getBoundingClientRect();
                    const st = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 && st.display !== 'none' && st.visibility !== 'hidden';
                  };
                  return !![...document.querySelectorAll('.slicerBody')]
                    .find(el => el.getAttribute('aria-label') === listAria && visible(el));
                }
                """,
                {"listAria": list_aria},
            )
            if visible:
                return True
        except PlaywrightError:
            continue
    return False


def slicer_restatement(page, combo_aria: str) -> str:
    for frame in p.all_frames(page):
        try:
            text = frame.evaluate(
                """
                ({comboAria}) => {
                  const norm = s => (s || '').trim().replace(/\\s+/g, ' ');
                  const el = [...document.querySelectorAll('.slicer-dropdown-menu[aria-label]')]
                    .find(node => node.getAttribute('aria-label') === comboAria);
                  return el ? norm(el.innerText || el.textContent || '') : null;
                }
                """,
                {"comboAria": combo_aria},
            )
            if text is not None:
                return text
        except PlaywrightError:
            continue
    raise p.PowerBIAbort(f"Cannot read slicer restatement: {combo_aria}")


def open_slicer_dropdown(page, combo_aria: str, list_aria: str | None = None) -> None:
    list_aria = list_aria or combo_aria
    p.close_powerbi_overlays(page)
    for _ in range(8):
        for key in ("", "Enter", "Space", "Alt+ArrowDown"):
            clicked = False
            for frame in p.all_frames(page):
                try:
                    locator = frame.locator(f'.slicer-dropdown-menu[aria-label="{combo_aria}"]').first
                    if locator.is_visible(timeout=800):
                        locator.click(timeout=3_000, force=True)
                        clicked = True
                        break
                except PlaywrightError:
                    continue
            if not clicked:
                continue
            page.wait_for_timeout(150)
            if key == "Enter":
                page.keyboard.press("Enter")
            elif key == "Space":
                page.keyboard.press("Space")
            elif key == "Alt+ArrowDown":
                page.keyboard.down("Alt")
                page.keyboard.press("ArrowDown")
                page.keyboard.up("Alt")
            page.wait_for_timeout(900)
            if slicer_body_visible(page, list_aria):
                return
        p.close_powerbi_overlays(page)
    raise p.PowerBIAbort(f"Cannot open slicer dropdown: {combo_aria}")


def find_slicer_option_box(page, list_aria: str, target: str | int) -> dict[str, Any]:
    deadline = time.monotonic() + 45
    last: dict[str, Any] | None = None
    while time.monotonic() < deadline:
        for frame in p.all_frames(page):
            try:
                result = frame.evaluate(
                    """
                    ({listAria, target}) => {
                      const norm = s => (s || '').trim().replace(/\\s+/g, ' ');
                      const fold = s => norm(s).normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
                      const visible = el => {
                        const r = el.getBoundingClientRect();
                        const st = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 && st.display !== 'none' && st.visibility !== 'hidden';
                      };
                      const body = [...document.querySelectorAll('.slicerBody')]
                        .find(el => el.getAttribute('aria-label') === listAria && visible(el));
                      if (!body) return {ok: false, reason: 'no body'};
                      const items = [...body.querySelectorAll('.slicerItemContainer')].filter(visible);
                      let item = null;
                      if (typeof target === 'number') {
                        item = items[target] || null;
                      } else {
                        item = items.find(el => fold(el.innerText || el.textContent || '') === fold(target));
                      }
                      if (item) {
                        item.scrollIntoView({block: 'center'});
                        const r = item.getBoundingClientRect();
                        const checkbox = item.querySelector('.slicerCheckbox');
                        const cr = checkbox ? checkbox.getBoundingClientRect() : r;
                        return {
                          ok: true,
                          text: norm(item.innerText || item.textContent || ''),
                          selected: item.getAttribute('aria-selected'),
                          checkboxClass: checkbox ? String(checkbox.className || '') : '',
                          box: {x: r.left, y: r.top, width: r.width, height: r.height},
                          checkboxBox: {x: cr.left, y: cr.top, width: cr.width, height: cr.height}
                        };
                      }
                      const scroller = body.querySelector('.scroll-content.scroll-scrolly_visible, .scroll-content') || body;
                      const before = scroller.scrollTop;
                      const labels = items.map(el => norm(el.innerText || el.textContent || '')).slice(0, 12);
                      scroller.scrollTop = before + Math.max(110, body.clientHeight * 0.8);
                      body.dispatchEvent(new Event('scroll', {bubbles: true}));
                      return {ok: false, reason: 'not visible', before, after: scroller.scrollTop, labels};
                    }
                    """,
                    {"listAria": list_aria, "target": target},
                )
                last = result
                if result and result.get("ok"):
                    return result
            except PlaywrightError as exc:
                last = {"error": str(exc)[:180]}
        page.wait_for_timeout(250)
    raise p.PowerBIAbort(f"Cannot find slicer option {list_aria}={target!r}; last={last}")


def click_slicer_option(page, list_aria: str, target: str | int, *, where: str = "center") -> str:
    hit = find_slicer_option_box(page, list_aria, target)
    box = hit["checkboxBox"] if where == "checkbox" and hit.get("checkboxBox") else hit["box"]
    page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
    page.wait_for_timeout(1_000)
    return str(hit.get("text") or target)


def select_all_checkbox_class(page, list_aria: str) -> str:
    hit = find_slicer_option_box(page, list_aria, 0)
    return str(hit.get("checkboxClass") or "")


def clear_slicer_to_none(page, combo_aria: str, list_aria: str | None = None) -> None:
    """Put a Power BI list slicer into no-explicit-selection state.

    In Power BI this still evaluates as "all" in the visual, but it makes the
    next value click select exactly that value. The Select all checkbox has
    three states:
    selected -> click once clears all;
    partiallySelected -> click once selects all, second click clears all;
    empty -> already clear.
    """
    list_aria = list_aria or combo_aria
    open_slicer_dropdown(page, combo_aria, list_aria)
    checkbox_class = select_all_checkbox_class(page, list_aria).lower()
    if "partiallyselected" in checkbox_class:
        click_slicer_option(page, list_aria, 0, where="checkbox")
        if not slicer_body_visible(page, list_aria):
            open_slicer_dropdown(page, combo_aria, list_aria)
        checkbox_class = select_all_checkbox_class(page, list_aria).lower()
    if "selected" in checkbox_class:
        click_slicer_option(page, list_aria, 0, where="checkbox")
    page.keyboard.press("Escape")
    page.wait_for_timeout(700)


def collect_slicer_options(page, combo_aria: str, list_aria: str | None = None) -> list[str]:
    list_aria = list_aria or combo_aria
    open_slicer_dropdown(page, combo_aria, list_aria)
    options: list[str] = []
    seen: set[str] = set()
    stagnant = 0
    for _ in range(90):
        snapshot: dict[str, Any] | None = None
        for frame in p.all_frames(page):
            try:
                snapshot = frame.evaluate(
                    """
                    ({listAria}) => {
                      const norm = s => (s || '').trim().replace(/\\s+/g, ' ');
                      const visible = el => {
                        const r = el.getBoundingClientRect();
                        const st = getComputedStyle(el);
                        return r.width > 0 && r.height > 0 && st.display !== 'none' && st.visibility !== 'hidden';
                      };
                      const body = [...document.querySelectorAll('.slicerBody')]
                        .find(el => el.getAttribute('aria-label') === listAria && visible(el));
                      if (!body) return null;
                      const labels = [...body.querySelectorAll('.slicerItemContainer')]
                        .filter(visible)
                        .map(el => norm(el.innerText || el.textContent || ''))
                        .filter(Boolean);
                      const scroller = body.querySelector('.scroll-content.scroll-scrolly_visible, .scroll-content') || body;
                      const before = scroller.scrollTop;
                      scroller.scrollTop = before + Math.max(110, body.clientHeight * 0.8);
                      body.dispatchEvent(new Event('scroll', {bubbles: true}));
                      return {labels, before, after: scroller.scrollTop, max: scroller.scrollHeight - scroller.clientHeight};
                    }
                    """,
                    {"listAria": list_aria},
                )
                if snapshot:
                    break
            except PlaywrightError:
                continue
        if not snapshot:
            break
        added = 0
        for label in snapshot["labels"]:
            if label not in seen:
                seen.add(label)
                options.append(label)
                added += 1
        if added == 0 and snapshot["after"] == snapshot["before"]:
            stagnant += 1
        else:
            stagnant = 0
        if stagnant >= 2:
            break
        page.wait_for_timeout(180)
    page.keyboard.press("Escape")
    page.wait_for_timeout(500)
    return options


def reset_slicer_scroll(page, list_aria: str) -> None:
    for frame in p.all_frames(page):
        try:
            reset = frame.evaluate(
                """
                ({listAria}) => {
                  const visible = el => {
                    const r = el.getBoundingClientRect();
                    const st = getComputedStyle(el);
                    return r.width > 0 && r.height > 0 && st.display !== 'none' && st.visibility !== 'hidden';
                  };
                  const body = [...document.querySelectorAll('.slicerBody')]
                    .find(el => el.getAttribute('aria-label') === listAria && visible(el));
                  if (!body) return false;
                  const scroller = body.querySelector('.scroll-content.scroll-scrolly_visible, .scroll-content') || body;
                  scroller.scrollTop = 0;
                  body.scrollTop = 0;
                  body.dispatchEvent(new Event('scroll', {bubbles: true}));
                  return true;
                }
                """,
                {"listAria": list_aria},
            )
            if reset:
                page.wait_for_timeout(250)
                return
        except PlaywrightError:
            continue


def collect_slicer_options_best_effort(page, combo_aria: str, list_aria: str | None = None) -> list[str]:
    try:
        return collect_slicer_options(page, combo_aria, list_aria)
    except (p.PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
        print(f"Slicer discovery best-effort failed for {combo_aria}: {exc}")
        p.close_powerbi_overlays(page)
        return []


def validate_slicer_targets(page, combo_aria: str, targets: list[str] | tuple[str, ...]) -> list[str]:
    found: list[str] = []
    for target in targets:
        try:
            open_slicer_dropdown(page, combo_aria)
            reset_slicer_scroll(page, combo_aria)
            hit = find_slicer_option_box(page, combo_aria, target)
            found.append(str(hit.get("text") or target))
        except (p.PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
            raise p.PowerBIAbort(f"Missing target slicer label {combo_aria}={target!r}: {exc}") from exc
        finally:
            try:
                page.keyboard.press("Escape")
                page.wait_for_timeout(500)
            except PlaywrightError:
                pass
    print(f"Target validation {combo_aria}: {json.dumps(found, ensure_ascii=False)}")
    return found


def set_single_slicer_value(page, combo_aria: str, value: str) -> None:
    rest = slicer_restatement(page, combo_aria)
    if p.fold_text(rest) == p.fold_text(value):
        print(f"{combo_aria} slicer already set: {value}")
        return
    clear_slicer_to_none(page, combo_aria)
    open_slicer_dropdown(page, combo_aria)
    click_slicer_option(page, combo_aria, value)
    page.keyboard.press("Escape")
    p.wait_for_report_idle(page, timeout_ms=60_000)
    rest = slicer_restatement(page, combo_aria)
    if p.fold_text(rest) != p.fold_text(value):
        raise p.PowerBIAbort(f"{combo_aria} slicer did not settle on {value!r}; restatement={rest!r}")
    print(f"{combo_aria} slicer: {value}")


def set_country(page, country_label: str) -> None:
    set_single_slicer_value(page, "country_name", country_label)


def set_platform(page, platform_label: str) -> None:
    set_single_slicer_value(page, "Platform", platform_label)


def set_project(page, project_label: str) -> None:
    # Product-agnostic: chọn bất kỳ project nào trên slicer Project của report.
    set_single_slicer_value(page, "project", project_label)


def parse_decimal(value: str) -> Decimal | None:
    text = (value or "").strip().replace(",", "")
    if not text:
        return None
    try:
        return Decimal(text)
    except InvalidOperation:
        return None


def decimal_to_csv(value: Decimal | None) -> str:
    if value is None:
        return ""
    if value == value.to_integral_value():
        return str(value.to_integral_value())
    return format(value.normalize(), "f")


def parse_date_value(value: str) -> str:
    text = (value or "").strip()
    if len(text) >= 10 and text[4] == "-" and text[7] == "-":
        return text[:10]
    return text


def read_metric_rows(path: Path, metric: str) -> list[MetricRow]:
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise p.PowerBIAbort("Missing openpyxl. Run python setup.py.") from exc

    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Workbook contains no default style")
        workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        sheet = workbook["Export"] if "Export" in workbook.sheetnames else workbook[workbook.sheetnames[0]]
        rows = [p.trimmed_export_row(row) for row in sheet.iter_rows(values_only=True)]
    finally:
        workbook.close()

    rows = [row for row in rows if any(row)]
    header_index = p.generic_header_index(rows)
    if header_index is None:
        raise p.PowerBIAbort(f"Export has no readable header: {path}")
    header = p.dedupe_columns(rows[header_index])
    folded = [p.fold_text(column) for column in header]

    def find_index(candidates: tuple[str, ...]) -> int:
        for index, column in enumerate(folded):
            if any(term in column for term in candidates):
                return index
        raise p.PowerBIAbort(f"Cannot locate columns {candidates} in {path}: {header}")

    date_index = find_index(("date",))
    if metric == "revenue":
        duration_index = find_index(("sub duration", "sub_duration", "duration"))
        metric_index = find_index(("revenue",))
    elif metric == "orders":
        duration_index = find_index(("sub_duration", "sub duration", "duration"))
        metric_index = find_index(("order number", "orders", "order"))
    else:
        raise ValueError(metric)

    out: list[MetricRow] = []
    for row in rows[header_index + 1 :]:
        if p.export_filter_caption_row(row):
            continue
        date_value = row[date_index] if date_index < len(row) else ""
        subduration = row[duration_index] if duration_index < len(row) else ""
        if not date_value or not subduration:
            continue
        metric_value = row[metric_index] if metric_index < len(row) else ""
        out.append(
            MetricRow(
                date=parse_date_value(date_value),
                subduration=subduration,
                value=parse_decimal(metric_value),
            )
        )
    return out


def export_metric(
    page,
    args: argparse.Namespace,
    temp_dir: Path,
    metric: str,
    visual_candidates: tuple[str, ...],
    market: str,
    platform: str,
) -> tuple[Path, list[MetricRow]]:
    last_error: Exception | None = None
    for visual_name in visual_candidates:
        output_path = temp_dir / f"{market}_{platform}_{metric}_{p.safe_slug(visual_name)}.xlsx"
        try:
            downloaded = p.export_with_retries(page, export_args(args, visual_name), output_path)
            rows = read_metric_rows(downloaded, metric)
            print(f"Parsed {metric}: visual={visual_name!r}, rows={len(rows)}, file={display_path(downloaded)}")
            return downloaded, rows
        except (p.PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
            last_error = exc
            print(f"Metric {metric}: visual {visual_name!r} failed: {exc}")
            p.close_powerbi_overlays(page)
    raise p.PowerBIAbort(f"All visual candidates failed for {metric}: {last_error}")


def merge_metric_rows(
    market: str,
    platform: str,
    revenue_rows: list[MetricRow],
    order_rows: list[MetricRow],
) -> list[dict[str, str | Decimal | None]]:
    by_key: dict[tuple[str, str], dict[str, str | Decimal | None]] = {}
    for row in revenue_rows:
        key = (row.date, row.subduration)
        by_key.setdefault(
            key,
            {
                "Date": row.date,
                "Market": market,
                "Platform": platform,
                "SubDuration": row.subduration,
                "Revenue": None,
                "Orders": None,
            },
        )["Revenue"] = row.value
    for row in order_rows:
        key = (row.date, row.subduration)
        by_key.setdefault(
            key,
            {
                "Date": row.date,
                "Market": market,
                "Platform": platform,
                "SubDuration": row.subduration,
                "Revenue": None,
                "Orders": None,
            },
        )["Orders"] = row.value
    rows = list(by_key.values())
    rows.sort(key=lambda item: (str(item["Date"]), str(item["SubDuration"])))
    return rows


def combo_has_data(rows: list[dict[str, str | Decimal | None]]) -> bool:
    for row in rows:
        if row.get("Revenue") is not None or row.get("Orders") is not None:
            return True
    return False


def prepare_combo_page(page, report_url: str, args: argparse.Namespace, country_label: str, platform_label: str) -> None:
    p.goto_report(page, report_url)
    p.wait_for_report_render(page, args.render_timeout_ms)
    page.set_viewport_size({"width": 1920, "height": 1200})
    page.wait_for_timeout(1_000)
    start_str, end_str = slicer_range_for_period(args)
    p.set_date_range(page, start_str, end_str)
    p.wait_for_report_idle(page, timeout_ms=90_000)
    if args.project:
        set_project(page, args.project)
        p.wait_for_report_idle(page, timeout_ms=90_000)
    set_country(page, country_label)
    set_platform(page, platform_label)
    p.wait_for_report_idle(page, timeout_ms=90_000)


def run_combo(
    page,
    report_url: str,
    args: argparse.Namespace,
    temp_dir: Path,
    market: str,
    country_label: str,
    platform_label: str,
) -> ComboResult:
    period = period_label(args)
    print(f"\n=== Combo {market} x {platform_label} ({country_label}) | period={period} ===")
    try:
        prepare_combo_page(page, report_url, args, country_label, platform_label)
        revenue_file, revenue_rows = export_metric(
            page, args, temp_dir, "revenue", REVENUE_VISUAL_CANDIDATES, market, platform_label
        )
        orders_file, order_rows = export_metric(
            page, args, temp_dir, "orders", ORDERS_VISUAL_CANDIDATES, market, platform_label
        )
        merged_rows = merge_metric_rows(market, platform_label, revenue_rows, order_rows)
        nonempty = combo_has_data(merged_rows)
        print(
            f"Combo result period={period}: merged_rows={len(merged_rows)}, "
            f"nonempty={nonempty}, revenue_rows={len(revenue_rows)}, order_rows={len(order_rows)}"
        )
        if not nonempty:
            print(f"EMPTY combo {market} x {platform_label} ({country_label}) for period={period}.")
            return ComboResult(
                market=market,
                country_label=country_label,
                platform=platform_label,
                revenue_rows=revenue_rows,
                order_rows=order_rows,
                merged_rows=[],
                revenue_file=revenue_file,
                orders_file=orders_file,
                skipped=True,
                error=f"empty metrics for period={period}",
            )
        return ComboResult(
            market=market,
            country_label=country_label,
            platform=platform_label,
            revenue_rows=revenue_rows,
            order_rows=order_rows,
            merged_rows=merged_rows,
            revenue_file=revenue_file,
            orders_file=orders_file,
        )
    except (p.PowerBIAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
        p.close_powerbi_overlays(page)
        message = str(exc)
        print(f"SKIP combo {market} x {platform_label} period={period}: {message}")
        return ComboResult(
            market=market,
            country_label=country_label,
            platform=platform_label,
            revenue_rows=[],
            order_rows=[],
            merged_rows=[],
            revenue_file=None,
            orders_file=None,
            skipped=True,
            error=message,
        )


def write_csv(path: Path, rows: list[dict[str, str | Decimal | None]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["Date", "Market", "Platform", "SubDuration", "Revenue", "Orders"])
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "Date": row["Date"],
                    "Market": row["Market"],
                    "Platform": row["Platform"],
                    "SubDuration": row["SubDuration"],
                    "Revenue": decimal_to_csv(row.get("Revenue") if isinstance(row.get("Revenue"), Decimal) else None),
                    "Orders": decimal_to_csv(row.get("Orders") if isinstance(row.get("Orders"), Decimal) else None),
                }
            )


def row_decimal(row: dict[str, str | Decimal | None], column: str) -> Decimal:
    value = row.get(column)
    return value if isinstance(value, Decimal) else Decimal("0")


def package_rows(rows: list[dict[str, str | Decimal | None]]) -> list[dict[str, str | Decimal | None]]:
    return [row for row in rows if p.fold_text(str(row["SubDuration"])) != "forecast"]


def summarize(rows: list[dict[str, str | Decimal | None]]) -> dict[str, Any]:
    filtered = package_rows(rows)
    dates = sorted({str(row["Date"]) for row in filtered})
    subdurations = sorted({str(row["SubDuration"]) for row in filtered})
    revenue_total = sum((row_decimal(row, "Revenue") for row in filtered), Decimal("0"))
    orders_total = sum((row_decimal(row, "Orders") for row in filtered), Decimal("0"))

    combo_summary: dict[tuple[str, str], dict[str, Decimal]] = defaultdict(lambda: {"Revenue": Decimal("0"), "Orders": Decimal("0")})
    package_by_market: dict[tuple[str, str], dict[str, Decimal]] = defaultdict(lambda: {"Revenue": Decimal("0"), "Orders": Decimal("0")})
    for row in filtered:
        combo_key = (str(row["Market"]), str(row["Platform"]))
        package_key = (str(row["Market"]), str(row["SubDuration"]))
        combo_summary[combo_key]["Revenue"] += row_decimal(row, "Revenue")
        combo_summary[combo_key]["Orders"] += row_decimal(row, "Orders")
        package_by_market[package_key]["Revenue"] += row_decimal(row, "Revenue")
        package_by_market[package_key]["Orders"] += row_decimal(row, "Orders")

    return {
        "row_count": len(rows),
        "package_row_count": len(filtered),
        "date_min": dates[0] if dates else None,
        "date_max": dates[-1] if dates else None,
        "distinct_days": len(dates),
        "subdurations": subdurations,
        "revenue_total": revenue_total,
        "orders_total": orders_total,
        "combo_summary": combo_summary,
        "package_by_market": package_by_market,
    }


def arppu(revenue: Decimal, orders: Decimal) -> Decimal | None:
    if orders == 0:
        return None
    return revenue / orders


def print_summary(summary: dict[str, Any]) -> None:
    revenue_total: Decimal = summary["revenue_total"]
    orders_total: Decimal = summary["orders_total"]
    print("\n=== Output verification ===")
    print(
        json.dumps(
            {
                "row_count": summary["row_count"],
                "package_row_count_ex_forecast": summary["package_row_count"],
                "date_min": summary["date_min"],
                "date_max": summary["date_max"],
                "distinct_days": summary["distinct_days"],
                "subdurations": summary["subdurations"],
                "revenue_total": decimal_to_csv(revenue_total),
                "orders_total": decimal_to_csv(orders_total),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    print("\n=== Totals (informational, no aggregate reconciliation) ===")
    print(f"Revenue={decimal_to_csv(revenue_total)}, Orders={decimal_to_csv(orders_total)}")

    print("\n=== Market x Platform summary ===")
    print("Market,Platform,Revenue,Orders,ARPPU")
    for (market, platform), values in sorted(summary["combo_summary"].items()):
        value = arppu(values["Revenue"], values["Orders"])
        print(
            f"{market},{platform},{decimal_to_csv(values['Revenue'])},"
            f"{decimal_to_csv(values['Orders'])},{decimal_to_csv(value) if value is not None else ''}"
        )

    print("\n=== Top packages by market ===")
    by_market: dict[str, list[tuple[str, Decimal, Decimal]]] = defaultdict(list)
    for (market, package), values in summary["package_by_market"].items():
        by_market[market].append((package, values["Revenue"], values["Orders"]))
    for market in sorted(by_market):
        print(f"{market}:")
        for package, revenue, orders in sorted(by_market[market], key=lambda item: item[1], reverse=True)[:5]:
            value = arppu(revenue, orders)
            print(
                f"  {package}: Revenue={decimal_to_csv(revenue)}, "
                f"Orders={decimal_to_csv(orders)}, ARPPU={decimal_to_csv(value) if value is not None else ''}"
            )


def discover_slicers(page) -> tuple[list[str], list[str]]:
    country_options = collect_slicer_options_best_effort(page, "country_name")
    platform_options = collect_slicer_options_best_effort(page, "Platform")
    print("\n=== Slicer discovery ===")
    print(f"Country options ({len(country_options)}): {json.dumps(country_options, ensure_ascii=False)}")
    print(f"Platform options ({len(platform_options)}): {json.dumps(platform_options, ensure_ascii=False)}")
    print(f"Growth market mapping: {json.dumps(MARKET_COUNTRY_LABELS, ensure_ascii=False)}")
    validate_slicer_targets(page, "country_name", list(MARKET_COUNTRY_LABELS.values()))
    validate_slicer_targets(page, "Platform", PLATFORM_LABELS)
    return country_options, platform_options


def main() -> int:
    args = parse_args()
    report_url = p.resolve_report_url(args)
    output_path = args.out.resolve() if args.out else default_output_path(args).resolve()
    if not str(output_path).lower().endswith(".csv"):
        raise p.PowerBIAbort("--out must be a .csv path.")

    combos = [(market, country, platform) for market, country in MARKET_COUNTRY_LABELS.items() for platform in PLATFORM_LABELS]
    pilot_combo = ("JP", MARKET_COUNTRY_LABELS["JP"], "iOS")
    remaining = [combo for combo in combos if combo != pilot_combo]

    with tempfile.TemporaryDirectory(prefix="salespkg_mix_") as temp_name:
        temp_dir = Path(temp_name)
        with sync_playwright() as playwright:
            session = p.open_authenticated_report(
                playwright,
                headless=not args.headed,
                render_timeout_ms=args.render_timeout_ms,
                report_url=report_url,
            )
            try:
                session.page.set_viewport_size({"width": 1920, "height": 1200})
                session.page.wait_for_timeout(1_000)
                if not args.skip_discovery:
                    discover_slicers(session.page)

                all_results: list[ComboResult] = []
                pilot = run_combo(session.page, report_url, args, temp_dir, *pilot_combo)
                all_results.append(pilot)
                print(
                    "\n=== Pilot JP x iOS ===\n"
                    + json.dumps(
                        {
                            "skipped": pilot.skipped,
                            "error": pilot.error,
                            "merged_rows": len(pilot.merged_rows),
                            "has_data": combo_has_data(pilot.merged_rows),
                        },
                        ensure_ascii=False,
                        indent=2,
                    )
                )
                if pilot.skipped or not combo_has_data(pilot.merged_rows):
                    raise p.PowerBIAbort("Pilot JP x iOS is empty or failed; stopping before full grid.")

                if not args.pilot_only:
                    for combo in remaining:
                        all_results.append(run_combo(session.page, report_url, args, temp_dir, *combo))
            finally:
                p.close_session(session)

    output_rows: list[dict[str, str | Decimal | None]] = []
    skipped = []
    for result in all_results:
        if result.skipped:
            skipped.append(
                {
                    "market": result.market,
                    "country_label": result.country_label,
                    "platform": result.platform,
                    "error": result.error,
                }
            )
            continue
        output_rows.extend(result.merged_rows)

    output_rows.sort(key=lambda row: (str(row["Date"]), str(row["Market"]), str(row["Platform"]), str(row["SubDuration"])))
    write_csv(output_path, output_rows)
    summary = summarize(output_rows)
    print(f"\nWrote CSV: {display_path(output_path)}")
    print(f"Skipped combos: {json.dumps(skipped, ensure_ascii=False)}")
    print_summary(summary)
    print("\nRepeat command:")
    if args.from_month and args.to_month:
        print(f"python scripts/powerbi_sales_pkg_mix.py --from {args.from_month} --to {args.to_month}")
        print("Change --from/--to YYYY-MM for another closed month range.")
    else:
        print(f"python scripts/powerbi_sales_pkg_mix.py --month {args.month}")
        print("Change --month YYYY-MM for another closed period.")
    return 0 if output_rows else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except p.SessionExpired:
        p.print_login_required()
        raise SystemExit(1)
    except p.PowerBIAbort as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
