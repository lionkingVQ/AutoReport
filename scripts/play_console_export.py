#!/usr/bin/env python3
"""Export Play Console Acquisition reports through the web UI.

This intentionally drives the visible "Export report" UI with Playwright. It
does not replay Play Console private endpoints.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import random
import re
import shutil
import sys
import time
import zipfile
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

from play_console_brave_session import classify_console_url, get_authenticated_context
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import markets as registry_markets, project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = REPO_ROOT / "scratchpad" / "play_console_export"
DEV_ID = project_field("play_dev_id")
APP_ID = project_field("play_console_app_id")
BASE_URL = f"https://play.google.com/console/u/0/developers/{DEV_ID}/app/{APP_ID}/reporting/acquisition/details"
METRIC = "METRIC_ACQUISITION"
UI_LOCALE = "en"
NETWORK_HARD_STOP_429 = 3
REPORT_READY_TIMEOUT_MS = 300_000
EXPORT_ENABLE_TIMEOUT_MS = 300_000
ADD_FILTER_READY_TIMEOUT_MS = 300_000

DIMENSIONS = {
    "country": "PLAY_COUNTRY",
    "search_terms": "STORE_QUERY",
}

TRAFFIC_SOURCES = {
    "STORE_SEARCH": "Google Play search",
    "STORE_BROWSE": "Google Play explore",
    "DEEPLINK": "Ads and referrals",
}

# Nhãn thị trường trên giao diện Play Console = tên tiếng Anh khai trong registry (không gõ cứng từng nước).
MARKET_LABELS = {m["code"]: m["name_en"] for m in registry_markets()}

EXPECTED_TOTAL_HEADERS = {
    "Country / region",
    "Search term",
    "Store listing visitors",
    "Store listing acquisitions",
}


class ExportAbort(RuntimeError):
    pass


@dataclass
class ExportedReport:
    label: str
    dimension: str
    filters: dict[str, str]
    zip_path: str
    total_csv_path: str
    daily_csv_path: str | None
    row_count: int
    headers: list[str]
    first_rows: list[list[str]] = field(default_factory=list)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="UI-export Play Console Acquisition reports.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--markets", default="JP,VN,TW,ID,US", help="Comma-separated markets, e.g. JP,VN,TW,ID,US.")
    parser.add_argument("--date-range", required=True, help="Play Console date range, e.g. 2026_05_20-2026_06_16.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Staging output directory.")
    parser.add_argument("--headed", action="store_true", help="Run Brave headed for debugging.")
    return parser.parse_args()


def resolve_out(path: Path) -> Path:
    resolved = path if path.is_absolute() else (REPO_ROOT / path).resolve()
    raw = (raw_dir(code=PROJECT)).resolve()
    secrets = (REPO_ROOT / ".secrets").resolve()
    if resolved == raw or raw in resolved.parents:
        raise ExportAbort("Output khong duoc nam trong Raw Data/.")
    if resolved == secrets or secrets in resolved.parents:
        raise ExportAbort("Output khong duoc nam trong .secrets/.")
    return resolved


def parse_markets(value: str) -> list[str]:
    markets = [part.strip().upper() for part in value.split(",") if part.strip()]
    unknown = [m for m in markets if m not in MARKET_LABELS]
    if unknown:
        raise ExportAbort(f"Market chua duoc map label UI: {', '.join(unknown)}")
    if not markets:
        raise ExportAbort("--markets rong.")
    return markets


def report_url(dimension: str, date_range: str) -> str:
    return f"{BASE_URL}?dimension={dimension}&dateRange={date_range}&storePerformanceMetric={METRIC}&hl={UI_LOCALE}"


def parse_date_range_token(value: str) -> tuple[date, date] | None:
    match = re.fullmatch(r"(\d{4})_(\d{2})_(\d{2})-(\d{4})_(\d{2})_(\d{2})", value or "")
    if not match:
        return None
    y1, m1, d1, y2, m2, d2 = (int(part) for part in match.groups())
    return date(y1, m1, d1), date(y2, m2, d2)


def date_range_token(start: date, end: date) -> str:
    return f"{start:%Y_%m_%d}-{end:%Y_%m_%d}"


def current_url_date_range(url: str) -> str | None:
    match = re.search(r"[?&]dateRange=([^&]+)", url or "")
    return match.group(1) if match else None


def clamp_requested_date_range(requested: str, actual: str | None) -> str:
    requested_span = parse_date_range_token(requested)
    actual_span = parse_date_range_token(actual or "")
    if requested_span is None or actual_span is None:
        return actual or requested
    requested_start, requested_end = requested_span
    actual_start, actual_end = actual_span
    if requested_end > actual_end and requested_start <= actual_end:
        return date_range_token(requested_start, actual_end)
    if actual and actual != requested:
        return actual
    return requested


def resolve_effective_date_range(playwright, requested: str, headed: bool = False) -> str:
    """Keep the requested start date when Play clamps a future end date.

    Play Console rewrites an unavailable future end date by preserving the range
    length, which shifts the start date backward. For gap fills we want
    requested_start..latest_available instead.
    """
    if parse_date_range_token(requested) is None:
        return requested
    br = get_authenticated_context(playwright, headless=not headed, timeout_seconds=45)
    if not br.authenticated:
        raise ExportAbort("Brave automation profile chua authenticated: " + "; ".join(br.errors))
    assert br.context is not None and br.page is not None
    page = br.page
    try:
        page.goto(report_url(DIMENSIONS["country"], requested), wait_until="domcontentloaded", timeout=60_000)
        wait_report_ready(page)
        actual = current_url_date_range(page.url)
        effective = clamp_requested_date_range(requested, actual)
        if effective != requested:
            print(f"Date range effective: {effective} (requested={requested}, Play actual={actual})")
        return effective
    finally:
        br.context.close()


def jitter_sleep(min_seconds: float = 2.0, max_seconds: float = 10.0) -> None:
    time.sleep(random.uniform(min_seconds, max_seconds))


def attach_network_guard(page) -> dict[str, int]:
    counters = {"429": 0, "5xx": 0}

    def on_response(response) -> None:
        status = response.status
        if status == 429:
            counters["429"] += 1
        elif 500 <= status <= 599:
            counters["5xx"] += 1

    page.on("response", on_response)
    return counters


def ensure_authenticated(page) -> None:
    status = classify_console_url(page.url)
    if status != "authenticated":
        raise ExportAbort(f"Play Console khong authenticated; url={page.url!r} status={status!r}")


def parse_en_number(value: str) -> float:
    cleaned = (value or "").strip().replace(",", "")
    if cleaned in ("", "-", "—"):
        return 0.0
    if cleaned.endswith("%"):
        cleaned = cleaned[:-1]
    return float(cleaned)


def metric_value(row: list[str], headers: list[str], metric: str) -> float:
    try:
        idx = headers.index(metric)
    except ValueError as exc:
        raise ExportAbort(f"CSV thieu cot bat buoc {metric!r}; headers={headers}") from exc
    if idx >= len(row):
        return 0.0
    return parse_en_number(row[idx])


def read_csv_from_zip(zip_path: Path, member: str) -> tuple[list[str], list[list[str]], str]:
    with zipfile.ZipFile(zip_path) as zf:
        raw = zf.read(member)
    encoding = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    rows = list(csv.reader(io.StringIO(raw.decode(encoding, "replace"))))
    if not rows:
        raise ExportAbort(f"CSV rong trong {zip_path}:{member}")
    return rows[0], rows[1:], encoding


def extract_zip(zip_path: Path, dest_dir: Path) -> tuple[Path, Path | None, list[str], list[list[str]]]:
    with zipfile.ZipFile(zip_path) as zf:
        names = zf.namelist()
        total_name = next((n for n in names if Path(n).name.lower() == "total_performance.csv"), None)
        if total_name is None:
            raise ExportAbort(f"ZIP khong co total_performance.csv: {zip_path}")
        daily_name = next((n for n in names if Path(n).name.lower() == "daily_performance.csv"), None)
        zf.extract(total_name, dest_dir)
        total_path = dest_dir / Path(total_name).name
        daily_path = None
        if daily_name is not None:
            zf.extract(daily_name, dest_dir)
            daily_path = dest_dir / Path(daily_name).name
    headers, rows, _ = read_csv_from_zip(zip_path, total_name)
    if not rows:
        raise ExportAbort(f"total_performance.csv khong co data rows: {zip_path}")
    if not (set(headers) & EXPECTED_TOTAL_HEADERS):
        raise ExportAbort(f"Header total_performance.csv khong dung dang Play Console: {headers}")
    return total_path, daily_path, headers, rows


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    for i in range(1, 1000):
        candidate = path.with_name(f"{stem}_{i}{suffix}")
        if not candidate.exists():
            return candidate
    raise ExportAbort(f"Khong tao duoc path unique cho {path}")


def slug(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", value.strip().lower())
    return cleaned.strip("_") or "value"


def export_button(page):
    stable = page.locator(
        'console-button[debug-id="download-csv-button"] button, '
        'button[aria-label*="Export report" i], '
        'button[aria-label*="Xuất báo cáo" i], '
        'button:has-text("Export report"), '
        'button:has-text("Xuất báo cáo")'
    ).first
    by_role = page.get_by_role("button", name=re.compile(r"(Export report|Xuất báo cáo)", re.I)).first
    return stable.or_(by_role).first


def add_filter_combobox(page):
    primary = page.get_by_role("combobox", name=re.compile(r"(Add filter|Thêm bộ lọc)", re.I)).first
    fallback = page.locator(
        '[role="combobox"][aria-label*="Add filter" i], '
        '[role="combobox"][aria-label*="Thêm bộ lọc" i], '
        'input[aria-label*="Add filter" i], '
        'input[aria-label*="Thêm bộ lọc" i], '
        'material-input[aria-label*="Add filter" i], '
        'material-input[aria-label*="Thêm bộ lọc" i], '
        'material-select[aria-label*="Add filter" i], '
        'material-select[aria-label*="Thêm bộ lọc" i]'
    ).first
    return primary.or_(fallback).first


def dump_page_state(page, target: Path) -> dict[str, Any]:
    data = page.evaluate(
        """
        () => {
          const visible = (el) => {
            const r = el.getBoundingClientRect();
            const s = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
              s.visibility !== 'hidden' && s.display !== 'none';
          };
          const summarize = (sel) => [...document.querySelectorAll(sel)]
            .filter(visible)
            .slice(0, 20)
            .map(el => ({
              tag: el.tagName.toLowerCase(),
              role: el.getAttribute('role') || '',
              aria: el.getAttribute('aria-label') || '',
              text: (el.innerText || el.textContent || '').trim().replace(/\\s+/g, ' ').slice(0, 180),
              disabled: el.getAttribute('disabled') !== null || el.getAttribute('aria-disabled') === 'true',
            }));
          return {
            url: location.href,
            title: document.title,
            bodyText: (document.body?.innerText || '').trim().replace(/\\s+/g, ' ').slice(0, 4000),
            buttons: summarize('button, [role="button"]'),
            comboboxes: summarize('[role="combobox"], input[aria-label], material-select, material-input'),
            rows: summarize('.particle-table-row, ess-row, table tr'),
            html: document.documentElement.outerHTML,
          };
        }
        """
    )
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


def click_export(page, target_zip: Path) -> None:
    button = export_button(page)
    button.wait_for(state="visible", timeout=REPORT_READY_TIMEOUT_MS)
    deadline = time.monotonic() + (EXPORT_ENABLE_TIMEOUT_MS / 1000)
    while time.monotonic() < deadline:
        disabled = button.get_attribute("aria-disabled", timeout=2_000)
        native_disabled = button.get_attribute("disabled", timeout=2_000)
        if disabled != "true" and native_disabled is None:
            break
        page.wait_for_timeout(1_000)
    else:
        raise ExportAbort(f"Nut Export report van disabled sau {EXPORT_ENABLE_TIMEOUT_MS // 1000}s.")
    with page.expect_download(timeout=120_000) as download_info:
        button.click(timeout=20_000)
    download_info.value.save_as(str(target_zip))
    if not target_zip.exists() or target_zip.stat().st_size <= 0:
        raise ExportAbort(f"Download ZIP rong/khong ton tai: {target_zip}")


def wait_report_ready(page) -> None:
    button = export_button(page)
    button.wait_for(state="visible", timeout=REPORT_READY_TIMEOUT_MS)
    deadline = time.monotonic() + (REPORT_READY_TIMEOUT_MS / 1000)
    while time.monotonic() < deadline:
        state = page.evaluate(
            """
            () => {
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
              };
              const hasTableRow = [...document.querySelectorAll('.particle-table-row, ess-row, table tr')]
                .some(el => visible(el) && (el.innerText || '').trim().length > 0);
              const exportEnabled = [...document.querySelectorAll('button, [role="button"]')]
                .some(el => visible(el) &&
                  (/Export report|Xuất báo cáo/i.test(el.innerText || el.getAttribute('aria-label') || '') ||
                   el.closest('console-button[debug-id="download-csv-button"]')) &&
                  el.getAttribute('aria-disabled') !== 'true' &&
                  el.getAttribute('disabled') === null);
              const addFilterVisible = [...document.querySelectorAll('[role="combobox"], input[aria-label], material-select, material-input')]
                .some(el => visible(el) && /Add filter|Thêm bộ lọc/i.test(el.getAttribute('aria-label') || el.innerText || ''));
              return {hasTableRow, exportEnabled, addFilterVisible};
            }
            """
        )
        if state.get("hasTableRow") or state.get("exportEnabled") or state.get("addFilterVisible"):
            break
        page.wait_for_timeout(1_000)
    page.wait_for_timeout(1_000)
    ensure_authenticated(page)


def wait_add_filter_ready(page) -> None:
    wait_report_ready(page)
    combobox = add_filter_combobox(page)
    combobox.wait_for(state="visible", timeout=ADD_FILTER_READY_TIMEOUT_MS)
    deadline = time.monotonic() + (ADD_FILTER_READY_TIMEOUT_MS / 1000)
    while time.monotonic() < deadline:
        disabled = combobox.get_attribute("aria-disabled", timeout=2_000)
        native_disabled = combobox.get_attribute("disabled", timeout=2_000)
        if disabled != "true" and native_disabled is None:
            return
        page.wait_for_timeout(1_000)
    raise ExportAbort(f"Combobox Add filter van disabled sau {ADD_FILTER_READY_TIMEOUT_MS // 1000}s.")


def find_value_checkbox_selector_script() -> str:
    return """
    (valueText) => {
      const visible = (el) => {
        const r = el.getBoundingClientRect();
        const s = getComputedStyle(el);
        return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
      };
      const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
      const labels = [...document.querySelectorAll('text-field, ess-cell, div, span')]
        .filter(el => visible(el) && norm(el.innerText) === valueText);
      const label = labels.sort((a, b) => {
        const ar = a.getBoundingClientRect();
        const br = b.getBoundingClientRect();
        return (ar.width * ar.height) - (br.width * br.height);
      })[0];
      if (!label) return {ok: false, reason: 'label_not_found', valueText};
      let row = label;
      for (let i = 0; i < 12 && row.parentElement; i++) {
        if (row.tagName && row.tagName.toLowerCase() === 'ess-row') break;
        row = row.parentElement;
      }
      const checkbox = row.querySelector('mat-checkbox[role="checkbox"], material-checkbox[role="checkbox"], [role="checkbox"]');
      if (!checkbox) return {ok: false, reason: 'checkbox_not_found', rowOuter: row.outerHTML.slice(0, 1000)};
      const r = checkbox.getBoundingClientRect();
      checkbox.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2}));
      checkbox.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2, buttons: 1}));
      checkbox.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2}));
      checkbox.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2}));
      return {
        ok: true,
        selector: 'ess-row:has-text("' + valueText + '") mat-checkbox[role="checkbox"]',
        checkedAfter: checkbox.getAttribute('aria-checked'),
        checkboxOuter: checkbox.outerHTML.slice(0, 500),
        rowOuter: row.outerHTML.slice(0, 1000)
      };
    }
    """


def click_value_checkbox(page, value_text: str) -> dict[str, Any]:
    script = """
        (valueText) => {
          const visible = (el) => {
            const r = el.getBoundingClientRect();
            const s = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
              r.top < window.innerHeight && r.left < window.innerWidth &&
              s.visibility !== 'hidden' && s.display !== 'none';
          };
          const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
          const labels = [...document.querySelectorAll('.filter-editor-picker-popup text-field')]
            .filter(el => visible(el) && norm(el.innerText) === valueText)
            .filter(el => {
              const r = el.getBoundingClientRect();
              const t = document.elementFromPoint(r.left + Math.min(8, r.width / 2), r.top + r.height / 2);
              return t && (el.contains(t) || t.contains(el) || norm(t.innerText) === valueText);
            });
          const label = labels[0];
          if (!label) return {ok: false, reason: 'hit_test_label_not_found', valueText};
          let row = label;
          for (let i = 0; i < 12 && row.parentElement; i++) {
            if (row.classList && row.classList.contains('particle-table-row')) break;
            row = row.parentElement;
          }
          if (!row.classList || !row.classList.contains('particle-table-row')) return {ok: false, reason: 'row_not_found', labelOuter: label.outerHTML.slice(0, 500)};
          if (!row) return {ok: false, reason: 'visible_row_not_found', valueText};
          const checkbox = row.querySelector('mat-checkbox[role="checkbox"], material-checkbox[role="checkbox"], [role="checkbox"]');
          if (!checkbox || !visible(checkbox)) return {ok: false, reason: 'visible_checkbox_not_found', rowOuter: row.outerHTML.slice(0, 1000)};
          const cell = label.closest('ess-cell') || label;
          const cellBox = cell.getBoundingClientRect();
          const labelBox = label ? label.getBoundingClientRect() : rowBox;
          const points = [
            {x: cellBox.left + 18, y: labelBox.top + labelBox.height / 2, name: 'cell_left_18'},
            {x: labelBox.left - 22, y: labelBox.top + labelBox.height / 2, name: 'before_text_22'},
            {x: cellBox.left + 28, y: cellBox.top + cellBox.height / 2, name: 'cell_left_28'},
            {x: labelBox.left + 4, y: labelBox.top + labelBox.height / 2, name: 'text_left_4'}
          ];
          const before = checkbox.getAttribute('aria-checked');
          const attempts = [];
          let usedPoint = null;
          const freshChecked = () => {
            const freshLabel = [...document.querySelectorAll('.filter-editor-picker-popup text-field')]
              .filter(el => visible(el) && norm(el.innerText) === valueText)
              .filter(el => {
                const r = el.getBoundingClientRect();
                const t = document.elementFromPoint(r.left + Math.min(8, r.width / 2), r.top + r.height / 2);
                return t && (el.contains(t) || t.contains(el) || norm(t.innerText) === valueText);
              })[0];
            let freshRow = freshLabel;
            for (let i = 0; i < 12 && freshRow?.parentElement; i++) {
              if (freshRow.classList && freshRow.classList.contains('particle-table-row')) break;
              freshRow = freshRow.parentElement;
            }
            const freshCheckbox = freshRow?.querySelector?.('mat-checkbox[role="checkbox"], material-checkbox[role="checkbox"], [role="checkbox"]');
            return freshCheckbox?.getAttribute('aria-checked') || null;
          };
          for (const p of points) {
            const target = document.elementFromPoint(p.x, p.y);
            attempts.push({
              name: p.name,
              x: Math.round(p.x),
              y: Math.round(p.y),
              targetTag: target?.tagName?.toLowerCase() || null,
              targetText: norm(target?.innerText).slice(0, 80),
              targetRole: target?.getAttribute?.('role') || null
            });
            if (target) {
              target.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, clientX: p.x, clientY: p.y}));
              target.dispatchEvent(new MouseEvent('mousedown', {bubbles: true, clientX: p.x, clientY: p.y, buttons: 1}));
              target.dispatchEvent(new MouseEvent('mouseup', {bubbles: true, clientX: p.x, clientY: p.y}));
              target.dispatchEvent(new MouseEvent('click', {bubbles: true, clientX: p.x, clientY: p.y}));
            }
            if (freshChecked() === 'true' && !usedPoint) usedPoint = p.name;
          };
          const after = freshChecked();
          return {
            ok: after === 'true',
            selector: '.filter-editor-picker-popup .particle-table-row:has-text("' + valueText + '") mat-checkbox[role="checkbox"]',
            usedPoint,
            attempts,
            checkedBefore: before,
            checkedAfter: after,
            checkboxOuter: checkbox.outerHTML.slice(0, 500),
            rowOuter: row.outerHTML.slice(0, 1000)
          };
        }
        """
    result: dict[str, Any] = {"ok": False, "reason": "not_attempted"}
    for _ in range(8):
        result = page.evaluate(script, value_text)
        if result.get("reason") != "hit_test_label_not_found":
            break
        page.wait_for_timeout(500)
    if not result.get("ok"):
        page.wait_for_timeout(1_200)
        fresh_after = page.evaluate(
            """
            (valueText) => {
              const visible = (el) => {
                const r = el.getBoundingClientRect();
                const s = getComputedStyle(el);
                return r.width > 0 && r.height > 0 && r.bottom > 0 && r.right > 0 &&
                  r.top < window.innerHeight && r.left < window.innerWidth &&
                  s.visibility !== 'hidden' && s.display !== 'none';
              };
              const norm = (s) => (s || '').trim().replace(/\\s+/g, ' ');
              const labels = [...document.querySelectorAll('.filter-editor-picker-popup text-field')]
                .filter(el => visible(el) && norm(el.innerText) === valueText);
              for (const label of labels) {
                let row = label;
                for (let i = 0; i < 12 && row?.parentElement; i++) {
                  if (row.classList && row.classList.contains('particle-table-row')) break;
                  row = row.parentElement;
                }
                const checkbox = row?.querySelector?.('mat-checkbox[role="checkbox"], material-checkbox[role="checkbox"], [role="checkbox"]');
                if (checkbox?.getAttribute('aria-checked') === 'true') return 'true';
              }
              return 'false';
            }
            """,
            value_text,
        )
        if fresh_after == "true":
            result["ok"] = True
            result["checkedAfter"] = "true"
            result["usedPoint"] = result.get("usedPoint") or "async_after_dispatch"
    return result


def dump_open_panel(page, target: Path) -> dict[str, Any]:
    data = page.evaluate(
        """
        () => {
          const visible = (el) => {
            const r = el.getBoundingClientRect();
            const s = getComputedStyle(el);
            return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
          };
          const panel = [...document.querySelectorAll('.filter-editor-picker-popup, .cdk-overlay-pane, material-dialog, div[role="dialog"]')]
            .filter(el => visible(el) && /Apply/.test(el.innerText || ''))[0];
          return {
            selector: '.filter-editor-picker-popup',
            text: (panel?.innerText || '').trim().replace(/\\s+/g, ' '),
            outerHTML: panel?.outerHTML || ''
          };
        }
        """
    )
    target.write_text(data.get("outerHTML") or "", encoding="utf-8")
    return data


def add_filter(page, filter_name: str, value_text: str, evidence_dir: Path | None = None) -> dict[str, Any]:
    combobox = add_filter_combobox(page)
    last_error: Exception | None = None
    for attempt in range(1, 4):
        try:
            wait_add_filter_ready(page)
            combobox.click(timeout=15_000)
            break
        except PlaywrightTimeoutError as exc:
            last_error = exc
            if evidence_dir is not None:
                page.screenshot(
                    path=str(evidence_dir / f"missing_add_filter_{slug(filter_name)}_{slug(value_text)}_{attempt}.png"),
                    full_page=True,
                )
                (evidence_dir / f"missing_add_filter_{slug(filter_name)}_{slug(value_text)}_{attempt}.html").write_text(
                    page.content(), encoding="utf-8"
                )
                dump_page_state(page, evidence_dir / f"missing_add_filter_{slug(filter_name)}_{slug(value_text)}_{attempt}.json")
            page.wait_for_timeout(2_000)
    else:
        raise ExportAbort(f"Khong thay/mo duoc combobox Add filter: {last_error}")
    combobox.fill(filter_name, timeout=10_000)
    page.wait_for_timeout(1_200)
    page.get_by_text(filter_name, exact=True).first.click(timeout=8_000)
    page.wait_for_timeout(1_500)

    panel_dump: dict[str, Any] | None = None
    if evidence_dir is not None:
        panel_dump = dump_open_panel(page, evidence_dir / f"panel_{slug(filter_name)}_{slug(value_text)}.html")

    if filter_name == "Country / region":
        search = page.locator('.filter-editor-picker-popup input[aria-label="Search"], .filter-editor-picker-popup input').first
        try:
            search.fill(value_text, timeout=5_000)
            page.wait_for_timeout(1_000)
        except PlaywrightError:
            pass

    click_result = click_value_checkbox(page, value_text)
    page.wait_for_timeout(800)
    apply_button = page.get_by_role("button", name="Apply", exact=True).first
    for _ in range(20):
        disabled = apply_button.get_attribute("aria-disabled", timeout=5_000)
        native_disabled = apply_button.get_attribute("disabled", timeout=5_000)
        if disabled != "true" and native_disabled is None:
            break
        page.wait_for_timeout(1_000)
    else:
        raise ExportAbort(f"Nut Apply van disabled sau khi tick {filter_name}={value_text}")
    apply_button.click(timeout=10_000)
    page.locator(".filter-editor-picker-popup").first.wait_for(state="hidden", timeout=20_000)
    page.wait_for_timeout(2_000)
    return {"filter": filter_name, "value": value_text, "click_result": click_result, "panel": panel_dump}


def export_report(
    page,
    run_dir: Path,
    label: str,
    dimension: str,
    date_range: str,
    filters: dict[str, str] | None = None,
    evidence_dir: Path | None = None,
) -> tuple[ExportedReport, list[list[str]]]:
    page.goto(report_url(dimension, date_range), wait_until="domcontentloaded", timeout=60_000)
    wait_report_ready(page)
    applied: dict[str, Any] = {}
    for filter_name, value_text in (filters or {}).items():
        try:
            applied[filter_name] = add_filter(page, filter_name, value_text, evidence_dir=evidence_dir)
        except Exception as exc:
            raise ExportAbort(f"Khong ap duoc filter cho report {label}: {filter_name}={value_text}: {type(exc).__name__}: {exc}") from exc
    zip_path = unique_path(run_dir / f"{label}.zip")
    click_export(page, zip_path)
    extracted_dir = run_dir / label
    extracted_dir.mkdir(parents=True, exist_ok=True)
    total_path, daily_path, headers, rows = extract_zip(zip_path, extracted_dir)
    report = ExportedReport(
        label=label,
        dimension=dimension,
        filters=filters or {},
        zip_path=str(zip_path),
        total_csv_path=str(total_path),
        daily_csv_path=str(daily_path) if daily_path else None,
        row_count=len(rows),
        headers=headers,
        first_rows=rows[:5],
    )
    report_dict = report.__dict__ | {"applied_filter_evidence": applied}
    (extracted_dir / "metadata.json").write_text(json.dumps(report_dict, ensure_ascii=False, indent=2), encoding="utf-8")
    return report, rows


def row_by_first_col(rows: list[list[str]], first_col: str) -> list[str] | None:
    for row in rows:
        if row and row[0] == first_col:
            return row
    return None


def summarize_reconciliation(
    markets: list[str],
    country_headers: list[str],
    country_rows: list[list[str]],
    source_reports: dict[str, tuple[ExportedReport, list[list[str]]]],
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for market in markets:
        country_label = MARKET_LABELS[market]
        country_row = row_by_first_col(country_rows, country_label)
        if country_row is None:
            out.append({"market": market, "status": "missing_country_total", "country_label": country_label})
            continue
        total = metric_value(country_row, country_headers, "Store listing acquisitions")
        source_sum = 0.0
        source_values: dict[str, float] = {}
        for source_key, (report, rows) in source_reports.items():
            row = row_by_first_col(rows, country_label)
            value = metric_value(row, report.headers, "Store listing acquisitions") if row else 0.0
            source_values[source_key] = value
            source_sum += value
        diff_pct = abs(source_sum - total) / total * 100 if total else 0.0
        out.append(
            {
                "market": market,
                "country_label": country_label,
                "country_total_acquisitions": total,
                "source_sum_acquisitions": source_sum,
                "source_values": source_values,
                "diff_pct": diff_pct,
                "warning": diff_pct > 5.0,
            }
        )
    return out


def print_source_summary(source_reports: dict[str, tuple[ExportedReport, list[list[str]]]]) -> None:
    print("\nCROSSTAB country x traffic_source:")
    for source_key, (report, rows) in source_reports.items():
        all_row = row_by_first_col(rows, "All countries / regions")
        all_acq = metric_value(all_row, report.headers, "Store listing acquisitions") if all_row else 0.0
        print(f"- {source_key} ({TRAFFIC_SOURCES[source_key]}): rows={report.row_count}, All countries acquisitions={all_acq:,.0f}")


def print_keyword_summary(keyword_reports: dict[str, tuple[ExportedReport, list[list[str]]]]) -> None:
    print("\nKEYWORD per market samples:")
    for market, (report, rows) in keyword_reports.items():
        print(f"- {market}: rows={report.row_count}")
        for row in rows[:5]:
            print("  ", row[:6])


def run() -> int:
    args = parse_args()
    markets = parse_markets(args.markets)
    out_dir = resolve_out(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    tmp_dir = out_dir / f".tmp_{run_id}_{random.randint(1000, 9999)}"
    final_dir = out_dir / f"play_console_export_{args.date_range}_{run_id}"
    tmp_dir.mkdir(parents=True, exist_ok=False)
    evidence_dir = tmp_dir / "evidence"
    evidence_dir.mkdir()

    reports: list[ExportedReport] = []
    keyword_reports: dict[str, tuple[ExportedReport, list[list[str]]]] = {}
    source_reports: dict[str, tuple[ExportedReport, list[list[str]]]] = {}

    try:
        with sync_playwright() as pw:
            effective_date_range = resolve_effective_date_range(pw, args.date_range, headed=args.headed)
            counters = {"429": 0, "5xx": 0}

            def export_on_fresh_context(*export_args, **export_kwargs):
                br = get_authenticated_context(pw, headless=not args.headed, timeout_seconds=45)
                if not br.authenticated:
                    raise ExportAbort("Brave automation profile chua authenticated: " + "; ".join(br.errors))
                assert br.context is not None and br.page is not None
                page = br.page
                local = attach_network_guard(page)
                try:
                    return export_report(page, *export_args, **export_kwargs)
                finally:
                    counters["429"] += local["429"]
                    counters["5xx"] += local["5xx"]
                    br.context.close()

            try:
                print(f"Output temp: {tmp_dir}")
                country_report, country_rows = export_on_fresh_context(
                    tmp_dir,
                    "country_total",
                    DIMENSIONS["country"],
                    effective_date_range,
                    filters={},
                    evidence_dir=evidence_dir,
                )
                reports.append(country_report)
                if counters["429"] >= NETWORK_HARD_STOP_429:
                    raise ExportAbort(f"HTTP 429 lap lai {counters['429']} lan; hard-stop.")
                jitter_sleep()

                for source_key, source_label in TRAFFIC_SOURCES.items():
                    report, rows = export_on_fresh_context(
                        tmp_dir,
                        f"country_by_source_{source_key.lower()}",
                        DIMENSIONS["country"],
                        effective_date_range,
                        filters={"Traffic source": source_label},
                        evidence_dir=evidence_dir,
                    )
                    reports.append(report)
                    source_reports[source_key] = (report, rows)
                    if counters["429"] >= NETWORK_HARD_STOP_429:
                        raise ExportAbort(f"HTTP 429 lap lai {counters['429']} lan; hard-stop.")
                    jitter_sleep()

                for market in markets:
                    report, rows = export_on_fresh_context(
                        tmp_dir,
                        f"keyword_{market.lower()}",
                        DIMENSIONS["search_terms"],
                        effective_date_range,
                        filters={"Country / region": MARKET_LABELS[market]},
                        evidence_dir=evidence_dir,
                    )
                    reports.append(report)
                    keyword_reports[market] = (report, rows)
                    if counters["429"] >= NETWORK_HARD_STOP_429:
                        raise ExportAbort(f"HTTP 429 lap lai {counters['429']} lan; hard-stop.")
                    jitter_sleep()

                reconciliation = summarize_reconciliation(markets, country_report.headers, country_rows, source_reports)
                manifest = {
                    "status": "completed",
                    "created_at": datetime.now(timezone.utc).isoformat(),
                    "requested_date_range": args.date_range,
                    "date_range": effective_date_range,
                    "markets": markets,
                    "dev_id": DEV_ID,
                    "app_id": APP_ID,
                    "reports": [r.__dict__ for r in reports],
                    "reconciliation": reconciliation,
                    "network_counters": counters,
                    "filter_recipe": {
                        "panel_selector": ".filter-editor-picker-popup",
                        "checkbox_selector": 'ess-row containing target text -> mat-checkbox[role="checkbox"]',
                        "apply_selector": 'role=button name "Apply"',
                    },
                }
                (tmp_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
                print_source_summary(source_reports)
                print_keyword_summary(keyword_reports)
                print("\nRECONCILIATION:")
                for item in reconciliation:
                    print(" ", json.dumps(item, ensure_ascii=False))
            finally:
                pass

        if final_dir.exists():
            raise ExportAbort(f"Final dir da ton tai: {final_dir}")
        shutil.move(str(tmp_dir), str(final_dir))
        print(f"\nPROMOTED: {final_dir}")
        return 0
    except Exception:
        if tmp_dir.exists():
            failed_dir = out_dir / f"failed_{run_id}_{random.randint(1000, 9999)}"
            shutil.move(str(tmp_dir), str(failed_dir))
            print(f"FAILED_ARTIFACTS: {failed_dir}")
        raise


def main() -> int:
    try:
        return run()
    except (ExportAbort, PlaywrightError, PlaywrightTimeoutError) as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
