#!/usr/bin/env python3
"""Phase-0 spike Play Console UI-export cho báo cáo Acquisition/Search terms.

Đây là pipeline single-operator, semi-attended. Operator đăng nhập một lần bằng
`scripts/play_console_login.py`, sau đó script này dùng storageState đã lưu để
đo các unknown của UI export. Session file là ngoại lệ duy nhất với chính sách
không commit credential của repo: KHÔNG commit, KHÔNG paste log, KHÔNG di chuyển
vào vùng tracked. Thông thường cần đăng nhập lại sau khoảng 1-2 tuần.

Script chỉ điều khiển UI Play Console và chỉ ghi vào scratchpad staging.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from play_console_brave_session import classify_console_url, get_authenticated_context
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import expect
from playwright.sync_api import sync_playwright

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_STATE_PATH = REPO_ROOT / ".secrets" / "play_console_state.json"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "scratchpad" / "play_console_spike"
CONSOLE_URL = "https://play.google.com/console"
DEVELOPER_ID = "6250598781248816207"   # Play Console account "Mastering Japanese" — verified via spike
DEVELOPER_APP_LIST_URL = f"https://play.google.com/console/u/0/developers/{DEVELOPER_ID}/app-list"
GCS_BUCKET_ID = "12831724581725512455"  # GCS bucket pubsite_prod_rev_* — different from Play Console URL ID
PACKAGE_NAME = "com.mazii.dictionary"
NETWORK_HARD_STOP_429 = 3


class SpikeAbort(RuntimeError):
    pass


@dataclass
class SpikeResult:
    status: str = "partial"
    started_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    package_name: str = PACKAGE_NAME
    markets: list[str] = field(default_factory=list)
    unknowns: dict[str, Any] = field(default_factory=dict)
    downloads: list[dict[str, Any]] = field(default_factory=list)
    screenshots: list[str] = field(default_factory=list)
    permission_gates: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    cookie_expiry_proxy: list[dict[str, Any]] = field(default_factory=list)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Spike UI-only Play Console Acquisition/Search terms export bằng session đã lưu."
    )
    parser.add_argument(
        "--state-path",
        type=Path,
        default=DEFAULT_STATE_PATH,
        help="Đường dẫn storageState JSON. Mặc định .secrets/play_console_state.json.",
    )
    parser.add_argument(
        "--markets",
        default="JP",
        help="Danh sách market cách nhau bằng dấu phẩy. Mặc định JP.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Chỉ kiểm tra môi trường và in plan selector; không mở Play Console, không pull dữ liệu.",
    )
    parser.add_argument(
        "--auth-source",
        choices=("brave_profile", "storage"),
        default="brave_profile",
        help="Nguồn session. Mặc định brave_profile = Brave persistent profile riêng; storage = storageState fallback.",
    )
    parser.add_argument(
        "--brave-headed",
        action="store_true",
        help="Mở Brave automation profile headed để debug. Mặc định spike dùng headless.",
    )
    return parser.parse_args()


def resolve_path(path: Path) -> Path:
    return path if path.is_absolute() else (REPO_ROOT / path).resolve()


def session_storage_path(state_path: Path) -> Path:
    return state_path.with_name(f"{state_path.stem}_session_storage.json")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def safe_output_dir() -> Path:
    output = DEFAULT_OUTPUT_DIR.resolve()
    raw_data = (REPO_ROOT / "Raw Data").resolve()
    if output == raw_data or raw_data in output.parents:
        raise SpikeAbort("Guardrail: output spike không được nằm trong Raw Data/.")
    return output


def validate_playwright_install() -> tuple[bool, str]:
    try:
        with sync_playwright() as playwright:
            executable = Path(playwright.chromium.executable_path)
            if executable.exists():
                return True, str(executable)
            return False, f"Không thấy Chromium tại {executable}"
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


def print_dry_run_plan(markets: list[str], state_path: Path) -> int:
    ok, detail = validate_playwright_install()
    if not ok:
        print("Dry-run thất bại: Playwright/Chromium chưa sẵn sàng.")
        print(detail)
        return 1
    print("Dry-run OK: Playwright/Chromium sẵn sàng.")
    print(f"Chromium: {detail}")
    print(f"State path dự kiến: {state_path}")
    print(f"Markets spike: {', '.join(markets)}")
    print("Plan UI-only:")
    print("1. Mở Brave automation profile headless, hard-stop nếu chưa authenticated hoặc bị chuyển sang trang đăng nhập.")
    print("2. Mở app com.mazii.dictionary bằng app search/navigation.")
    print("3. Vào Grow users > Store performance > Conversion analysis / Store analysis.")
    print("4. Với từng market: set filter country, traffic source/breakdown, bấm Export report > raw data.")
    print("5. Ghi CSV tải về, headers, row shape, cookie expiry proxy, deep-link URL vào scratchpad.")
    return 0


def classify_locale(sample_rows: list[list[str]]) -> dict[str, Any]:
    joined = "\n".join(",".join(row) for row in sample_rows[:10])
    return {
        "looks_vn_thousands": any(token.count(".") >= 1 and token.replace(".", "").isdigit() for token in joined.split()),
        "looks_iso_date": any("-" in cell and len(cell) >= 10 for row in sample_rows[:10] for cell in row),
        "sample": sample_rows[:3],
    }


def inspect_csv(path: Path) -> dict[str, Any]:
    for encoding in ("utf-8-sig", "utf-8", "cp1258"):
        try:
            with path.open("r", encoding=encoding, newline="") as handle:
                rows = list(csv.reader(handle))
            break
        except UnicodeDecodeError:
            continue
    else:
        rows = []
        encoding = "unknown"
    headers = rows[0] if rows else []
    data_rows = rows[1:] if len(rows) > 1 else []
    return {
        "path": str(path),
        "encoding": encoding,
        "headers": headers,
        "row_count": len(data_rows),
        "column_count": len(headers),
        "first_data_rows": data_rows[:3],
        "locale_guess": classify_locale(data_rows),
    }


def cookie_expiry_proxy(state: dict[str, Any]) -> list[dict[str, Any]]:
    cookies = state.get("cookies") or []
    out = []
    for cookie in cookies:
        domain = str(cookie.get("domain", ""))
        if "google" not in domain and "play" not in domain:
            continue
        expires = cookie.get("expires")
        expires_iso = None
        if isinstance(expires, (int, float)) and expires > 0:
            expires_iso = datetime.fromtimestamp(expires, tz=timezone.utc).isoformat()
        out.append(
            {
                "name": cookie.get("name"),
                "domain": domain,
                "expires": expires,
                "expires_iso": expires_iso,
                "session_cookie": expires in (-1, None),
            }
        )
    return out


def is_login_url(url: str) -> bool:
    return "accounts.google.com" in url or "ServiceLogin" in url


def authenticated_console_marker(page) -> bool:
    # `/console/about` (logged-out marketing) KHÔNG tính; chỉ trang console thật mới tính.
    return classify_console_url(page.url) == "authenticated"


def add_session_storage_init(context, session_path: Path) -> bool:
    if not session_path.exists():
        return False
    payload = load_json(session_path)
    data = payload.get("sessionStorage") if isinstance(payload, dict) else None
    if not isinstance(data, dict) or not data:
        return False
    context.add_init_script(
        """
        (items) => {
          if (location.origin !== 'https://play.google.com') return;
          for (const [key, value] of Object.entries(items)) {
            try { sessionStorage.setItem(key, value); } catch (err) {}
          }
        }
        """,
        data,
    )
    return True


def jitter_sleep(min_seconds: float = 2.0, max_seconds: float = 10.0) -> None:
    time.sleep(random.uniform(min_seconds, max_seconds))


def guarded_action(label: str, func: Callable[[], Any], result: SpikeResult, attempts: int = 3) -> Any:
    delay = 2.0
    for attempt in range(1, attempts + 1):
        try:
            jitter_sleep()
            return func()
        except (PlaywrightTimeoutError, PlaywrightError) as exc:
            if attempt >= attempts:
                raise
            result.errors.append(f"{label}: thu lai lan {attempt} sau {type(exc).__name__}")
            time.sleep(delay + random.uniform(0, delay))
            delay *= 2
    return None


def click_first_visible(page, labels: list[str], timeout_ms: int = 8_000) -> str:
    for label in labels:
        candidates = [
            page.get_by_role("button", name=label),
            page.get_by_role("link", name=label),
            page.get_by_text(label, exact=False),
        ]
        for locator in candidates:
            try:
                locator.first.wait_for(state="visible", timeout=timeout_ms)
                locator.first.click(timeout=timeout_ms)
                return label
            except (PlaywrightTimeoutError, PlaywrightError):
                continue
    raise PlaywrightTimeoutError(f"Không tìm thấy UI label: {labels}")


def fill_first_visible(page, labels: list[str], value: str, timeout_ms: int = 8_000) -> str:
    for label in labels:
        candidates = [
            page.get_by_role("textbox", name=label),
            page.get_by_placeholder(label),
            page.locator(f'input[aria-label*="{label}"]'),
        ]
        for locator in candidates:
            try:
                locator.first.wait_for(state="visible", timeout=timeout_ms)
                locator.first.fill(value, timeout=timeout_ms)
                return label
            except (PlaywrightTimeoutError, PlaywrightError):
                continue
    raise PlaywrightTimeoutError(f"Không tìm thấy input: {labels}")


def select_app(page, result: SpikeResult) -> None:
    import re as _re

    def capture_app_id() -> None:
        deadline = time.monotonic() + 15
        match = _re.search(r"/app/(\d+)(?:/|$)", page.url)
        while match is None and time.monotonic() < deadline:
            page.wait_for_timeout(250)
            match = _re.search(r"/app/(\d+)(?:/|$)", page.url)
        if match is None:
            raise PlaywrightTimeoutError(f"Không lấy được APP_ID từ URL sau khi chọn ứng dụng: {page.url}")
        result.unknowns["app_id"] = match.group(1)
        result.unknowns["app_url"] = page.url

    page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
    expect(page.locator("body")).to_be_visible(timeout=30_000)
    page.wait_for_timeout(2_000)

    chooser_indicators = ["Choose developer account", "Chọn tài khoản nhà phát triển"]
    on_chooser = any(page.get_by_text(t, exact=False).count() > 0 for t in chooser_indicators)

    if on_chooser:
        candidate_accounts = ["Language Skills Studio", "Mastering Japanese", "Mobile Learning", "ARTASY"]
        result.unknowns["chooser_accounts_found"] = candidate_accounts
        found_right_account = False
        for account_name in candidate_accounts:
            loc = page.get_by_text(account_name, exact=True)
            if loc.count() == 0:
                loc = page.get_by_text(account_name, exact=False)
            if loc.count() == 0:
                continue
            loc.first.click(timeout=10_000)
            page.wait_for_load_state("domcontentloaded", timeout=30_000)
            page.wait_for_timeout(3_000)
            landed_url = page.url
            result.unknowns[f"account_click_{account_name.replace(' ', '_')}_url"] = landed_url
            if DEVELOPER_ID in landed_url or page.get_by_text("Mazii", exact=False).count() > 0:
                result.unknowns["selected_account"] = account_name
                found_right_account = True
                break
            page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
            page.wait_for_timeout(2_000)
        if not found_right_account:
            raise PlaywrightTimeoutError(f"Không tìm thấy developer account Mazii trong: {candidate_accounts}")

    result.unknowns["post_account_select_url"] = page.url

    # Strategy 1: navigate directly to app-list, search package name, extract APP_ID from <a href>
    app_list_url = f"https://play.google.com/console/u/0/developers/{DEVELOPER_ID}/app-list"
    page.goto(app_list_url, wait_until="domcontentloaded", timeout=60_000)
    page.wait_for_timeout(3_000)
    # Search for the specific package to filter results to the right app
    try:
        search_box = page.get_by_placeholder("Search by app or package name")
        if search_box.is_visible(timeout=3_000):
            search_box.fill(PACKAGE_NAME)
            page.wait_for_timeout(2_000)
    except Exception:
        pass
    app_links = page.locator("a[href*='/app/']").all()
    for link in app_links:
        href = link.get_attribute("href") or ""
        m = _re.search(r"/app/(\d+)(?:/|$)", href)
        if m:
            result.unknowns["app_id"] = m.group(1)
            result.unknowns["app_url"] = href
            result.unknowns["app_navigation"] = "extracted_from_applist_href"
            link.click(timeout=10_000)
            page.wait_for_timeout(2_000)
            return

    # Strategy 2: click "View app" link visible on home/pinned-apps dashboard
    try:
        click_first_visible(page, ["View app", "Xem ứng dụng"], timeout_ms=10_000)
        result.unknowns["app_navigation"] = "clicked_view_app"
        capture_app_id()
        return
    except (PlaywrightTimeoutError, PlaywrightError):
        pass

    # Strategy 3: search and click app title
    search_labels = ["Search apps", "Tìm kiếm ứng dụng", "Tìm ứng dụng", "Search"]
    fill_first_visible(page, search_labels, "Mazii")
    page.keyboard.press("Enter")
    click_first_visible(page, ["Mazii Japanese Dictionary JLPT", "Mazii"], timeout_ms=15_000)
    result.unknowns["app_navigation"] = "selected_by_search"
    capture_app_id()


def open_acquisition_report(page, result: SpikeResult) -> None:
    import re as _re
    app_id = result.unknowns.get("app_id")
    if app_id is None:
        m = _re.search(r"/app/(\d+)(?:/|$)", page.url)
        if m:
            app_id = m.group(1)
            result.unknowns["app_id"] = app_id
    if app_id is None or not _re.fullmatch(r"\d+", str(app_id)):
        raise PlaywrightError(f"Không có APP_ID hợp lệ; URL hiện tại: {page.url}")
    acquisition_url = (
        f"https://play.google.com/console/u/0/developers/"
        f"{DEVELOPER_ID}/app/{app_id}/reporting/acquisition/details"
    )
    direct_error: str | None = None
    try:
        page.goto(acquisition_url, wait_until="domcontentloaded", timeout=60_000)
        page.wait_for_timeout(3_000)
        if "acquisition" not in page.url.lower():
            direct_error = f"Direct URL redirect ngoài acquisition: {page.url}"
    except (PlaywrightTimeoutError, PlaywrightError) as exc:
        if "acquisition" not in page.url.lower():
            direct_error = f"Direct URL lỗi {type(exc).__name__}: {exc}"
    if direct_error is not None:
        result.errors.append(f"WARNING: {direct_error}; chuyển sang sidebar fallback.")
        if page.is_closed():
            raise PlaywrightError("Page đã đóng; không thể chạy sidebar fallback.")
        click_first_visible(page, ["Grow users", "Tăng người dùng", "User acquisition", "Phát triển người dùng"])
        click_first_visible(page, ["Store performance", "Hiệu suất cửa hàng"])
        click_first_visible(page, ["Conversion analysis", "Phân tích lượt chuyển đổi", "Store analysis"])
        page.wait_for_timeout(3_000)
        if "acquisition" not in page.url.lower():
            raise PlaywrightError(f"Sidebar fallback không mở được acquisition report: {page.url}")
    result.unknowns["acquisition_reachable"] = True
    result.unknowns["acquisition_url_used"] = page.url


def set_market_filter(page, market: str, result: SpikeResult) -> None:
    # Extra wait for Angular SPA to finish rendering acquisition page
    page.wait_for_timeout(5_000)
    # Screenshot before attempting filter so we can diagnose UI labels if fail
    screenshot_failure(page, DEFAULT_OUTPUT_DIR, result, "before_market_filter")
    click_first_visible(page, ["Add filter", "Thêm bộ lọc", "Filter", "Bộ lọc", "Filters"])
    page.wait_for_timeout(1_000)
    click_first_visible(page, [
        "Country / region", "Country", "Quốc gia / khu vực", "Quốc gia",
        "Location", "Geography", "Market", "Thị trường",
    ])
    fill_first_visible(page, ["Search", "Tìm kiếm", "Search countries"], market)
    click_first_visible(page, [market])
    click_first_visible(page, ["Apply", "Áp dụng", "Done", "Xong"])
    result.unknowns.setdefault("market_filters_attempted", []).append(market)


def set_breakdown(page, labels: list[str], result: SpikeResult) -> None:
    click_first_visible(page, ["Break down by", "Breakdown", "Phân tích theo", "Chia nhỏ theo"])
    click_first_visible(page, labels)
    result.unknowns.setdefault("breakdowns_attempted", []).append(labels[0])


def set_traffic_source_search(page, result: SpikeResult) -> None:
    click_first_visible(page, ["Add filter", "Thêm bộ lọc", "Filter", "Bộ lọc"])
    click_first_visible(page, ["Traffic source", "Nguồn lưu lượng truy cập", "Nguồn lưu lượng"])
    click_first_visible(page, ["Google Play search", "Tìm kiếm trên Google Play", "Search"])
    click_first_visible(page, ["Apply", "Áp dụng", "Done", "Xong"])
    result.unknowns["search_source_filter_attempted"] = True


def export_raw_data(page, output_dir: Path, label: str, result: SpikeResult) -> dict[str, Any]:
    before = {p.name for p in output_dir.glob("*")}
    with page.expect_download(timeout=120_000) as download_info:
        click_first_visible(page, ["Export report", "Xuất báo cáo", "Export", "Xuất"])
        click_first_visible(page, ["Raw data", "Dữ liệu thô", "CSV", "Comma-separated values"])
    download = download_info.value
    suggested = download.suggested_filename or f"{label}.csv"
    target = output_dir / f"{label}_{suggested}"
    counter = 1
    while target.exists() or target.name in before:
        target = output_dir / f"{label}_{counter}_{suggested}"
        counter += 1
    download.save_as(str(target))
    details = inspect_csv(target)
    result.downloads.append(details)
    return details


def capture_filtered_url(page, result: SpikeResult) -> str:
    url = page.url
    result.unknowns["filtered_report_url"] = url
    return url


def test_deep_link(context, url: str, result: SpikeResult) -> bool:
    page = context.new_page()
    page.goto(url, wait_until="domcontentloaded", timeout=60_000)
    ok = authenticated_console_marker(page) and not is_login_url(page.url)
    result.unknowns["share_url_deep_linkable"] = ok
    result.unknowns["share_url_reopened_url"] = page.url
    page.close()
    return ok


def measure_visible_search_terms(page, result: SpikeResult) -> None:
    rows = page.locator('table tbody tr, [role="row"]').count()
    body = page.locator("body").inner_text(timeout=10_000)
    other_seen = "Khác" in body or "Other" in body
    result.unknowns["search_terms_visible_row_count"] = rows
    result.unknowns["search_terms_other_residual_seen"] = other_seen
    result.unknowns["search_terms_total_marker_seen"] = (
        "Tất cả các cụm từ tìm kiếm" in body or "All search terms" in body
    )


def screenshot_failure(page, output_dir: Path, result: SpikeResult, label: str) -> None:
    path = output_dir / f"failure_{label}_{int(time.time())}.png"
    page.screenshot(path=str(path), full_page=True)
    result.screenshots.append(str(path))


def write_reports(output_dir: Path, result: SpikeResult) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "spike_report.json"
    md_path = output_dir / "spike_report.md"
    payload = {
        "status": result.status,
        "started_at": result.started_at,
        "finished_at": datetime.now(timezone.utc).isoformat(),
        "package_name": result.package_name,
        "markets": result.markets,
        "unknowns": result.unknowns,
        "downloads": result.downloads,
        "screenshots": result.screenshots,
        "permission_gates": result.permission_gates,
        "errors": result.errors,
        "cookie_expiry_proxy": result.cookie_expiry_proxy,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [
        "# Play Console UI-export Phase-0 Spike",
        "",
        f"- Status: {result.status}",
        f"- Package: {result.package_name}",
        f"- Markets: {', '.join(result.markets)}",
        "",
        "## Unknowns",
    ]
    for key, value in result.unknowns.items():
        lines.append(f"- {key}: `{json.dumps(value, ensure_ascii=False)}`")
    lines.extend(["", "## Downloads"])
    for item in result.downloads:
        lines.append(f"- {item.get('path')}: headers={item.get('headers')} rows={item.get('row_count')}")
    if result.permission_gates:
        lines.extend(["", "## Permission Gates"])
        lines.extend(f"- {gate}" for gate in result.permission_gates)
    if result.errors:
        lines.extend(["", "## Errors"])
        lines.extend(f"- {err}" for err in result.errors)
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def attach_network_guard(page, result: SpikeResult) -> None:
    counters = {"429": 0, "5xx": 0}

    def on_response(response) -> None:
        status = response.status
        if status == 429:
            counters["429"] += 1
            result.errors.append(f"HTTP 429 tu UI resource: {response.url}")
            if counters["429"] >= NETWORK_HARD_STOP_429:
                raise SpikeAbort("Dung spike: Play Console tra HTTP 429 lap lai.")
        elif 500 <= status <= 599:
            counters["5xx"] += 1
            result.errors.append(f"HTTP {status} tu UI resource: {response.url}")

    page.on("response", on_response)


def run_storage_state_context(playwright, state_path: Path, result: SpikeResult):
    if not state_path.exists():
        print(
            "Cần đăng nhập Play Console trước: chưa thấy .secrets/play_console_state.json. "
            "Chạy `python scripts/play_console_login.py`, hoàn tất login, rồi chạy lại spike."
        )
        return None, None, None, 2

    state = load_json(state_path)
    result.cookie_expiry_proxy = cookie_expiry_proxy(state)
    session_path = session_storage_path(state_path)

    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context(storage_state=str(state_path), accept_downloads=True)
    page = context.new_page()
    page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
    storage_only_ok = authenticated_console_marker(page)
    result.unknowns["storage_state_only_reaches_console"] = storage_only_ok

    session_reinjected = False
    if not storage_only_ok and is_login_url(page.url):
        browser.close()
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(storage_state=str(state_path), accept_downloads=True)
        session_reinjected = add_session_storage_init(context, session_path)
        page = context.new_page()
        page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
        if not authenticated_console_marker(page):
            print(
                "Session Play Console đã hết hạn hoặc bị chuyển sang trang đăng nhập. "
                "Không ghi CSV. Chạy lại `python scripts/play_console_login.py` để lưu phiên mới."
            )
            browser.close()
            return None, None, None, 3
    elif not storage_only_ok:
        print("Không xác nhận được Console đã đăng nhập. Không ghi CSV để fail-closed.")
        browser.close()
        return None, None, None, 3

    result.unknowns["session_storage_reinjected"] = session_reinjected
    result.unknowns["session_storage_reinjection_fixed_login"] = session_reinjected and authenticated_console_marker(page)
    return context, page, browser, 0


def run_live_spike(state_path: Path, markets: list[str], auth_source: str = "brave_profile", brave_headed: bool = False) -> int:
    output_dir = safe_output_dir()
    result = SpikeResult(markets=markets)

    with sync_playwright() as playwright:
        owner = None
        if auth_source == "brave_profile":
            brave = get_authenticated_context(playwright, headless=not brave_headed)
            result.unknowns["brave_profile_findings"] = brave.findings
            result.errors.extend(brave.errors)
            result.unknowns["dedicated_brave_profile_reaches_console"] = brave.authenticated
            result.unknowns["auth_source"] = "dedicated_brave_persistent_profile"
            result.cookie_expiry_proxy = brave.findings.get("cookie_expiry_proxy", [])
            if brave.findings.get("account_hint"):
                result.unknowns["account_role_hint"] = brave.findings["account_hint"]
            if not brave.authenticated:
                result.status = "blocked"
                result.unknowns["measurement_a_dedicated_profile_reaches_acquisition"] = {
                    "status": "blocked",
                    "observed": "Dedicated Brave automation profile is not authenticated yet.",
                    "acquisition_report_reached": False,
                }
                result.unknowns["measurement_b_raw_data_exports"] = {
                    "status": "not_measured_auth_blocked",
                    "csv_written": 0,
                    "country_traffic_source_headers": None,
                    "search_terms_headers": None,
                    "schema_mapping": None,
                }
                result.unknowns["measurement_c_account_role"] = {
                    "status": "not_measured_auth_blocked",
                    "account_email": None,
                    "role_hint": None,
                }
                result.unknowns["measurement_d_share_url_deeplink"] = {
                    "status": "not_measured_auth_blocked",
                    "deep_linkable": None,
                }
                result.unknowns["measurement_e_search_terms_truncation"] = {
                    "status": "not_measured_auth_blocked",
                    "visible_term_count": None,
                    "other_residual": None,
                    "all_search_terms_total": None,
                }
                result.unknowns["measurement_f_cookie_expiry_proxy"] = {
                    "status": "not_measured_auth_blocked",
                    "cookie_count": len(result.cookie_expiry_proxy),
                    "cookies": result.cookie_expiry_proxy,
                }
                result.unknowns["capability_map"] = {
                    "dedicated_brave_persistent_profile": "blocked until operator completes one-time login in this profile",
                    "storage_state_fallback": "available with --auth-source storage after running Chromium fallback login",
                    "daily_eup_profile_copy": "abandoned by contract; not attempted",
                }
                result.errors.append(
                    "Brave automation profile chưa authenticated; không export CSV. "
                    "Chạy `python scripts/play_console_login.py --browser brave` để operator đăng nhập một lần."
                )
                write_reports(output_dir, result)
                print(
                    "Brave automation profile chưa authenticated. Không export CSV. "
                    f"Đã ghi finding vào: {output_dir}"
                )
                return 4
            context = brave.context
            page = brave.page
            owner = context
        else:
            context, page, owner, rc = run_storage_state_context(playwright, state_path, result)
            result.unknowns["auth_source"] = "storage_state"
            if rc != 0:
                return rc

        assert context is not None and page is not None
        attach_network_guard(page, result)
        output_dir.mkdir(parents=True, exist_ok=True)

        try:
            guarded_action("select app", lambda: select_app(page, result), result)
            guarded_action("open acquisition report", lambda: open_acquisition_report(page, result), result)
            if not authenticated_console_marker(page):
                raise SpikeAbort("Bị chuyển sang trang đăng nhập trong lúc chạy spike.")

            market = markets[0]
            guarded_action("set market filter", lambda: set_market_filter(page, market, result), result)
            guarded_action(
                "breakdown traffic source",
                lambda: set_breakdown(page, ["Traffic source", "Nguồn lưu lượng truy cập", "Nguồn lưu lượng"], result),
                result,
            )
            result.unknowns["country_traffic_source_export"] = export_raw_data(
                page, output_dir, f"{market}_country_traffic_source", result
            )
            filtered_url = capture_filtered_url(page, result)
            test_deep_link(context, filtered_url, result)

            guarded_action("set search traffic source", lambda: set_traffic_source_search(page, result), result)
            guarded_action(
                "breakdown search term",
                lambda: set_breakdown(page, ["Search term", "Cụm từ tìm kiếm", "Search terms"], result),
                result,
            )
            measure_visible_search_terms(page, result)
            result.unknowns["search_terms_export"] = export_raw_data(
                page, output_dir, f"{market}_search_terms", result
            )
            result.status = "completed"
        except Exception as exc:
            result.status = "partial"
            result.errors.append(f"{type(exc).__name__}: {exc}")
            try:
                screenshot_failure(page, output_dir, result, "live_spike")
            except Exception:
                pass
        finally:
            write_reports(output_dir, result)
            if owner is not None:
                owner.close()

    print(f"Đã ghi spike report vào: {output_dir}")
    return 0 if result.status == "completed" else 1


def main() -> int:
    args = parse_args()
    state_path = resolve_path(args.state_path)
    markets = [m.strip().upper() for m in args.markets.split(",") if m.strip()]
    if not markets:
        print("Danh sách --markets rỗng.")
        return 1
    if args.dry_run:
        return print_dry_run_plan(markets, state_path)
    return run_live_spike(state_path, markets, auth_source=args.auth_source, brave_headed=args.brave_headed)


if __name__ == "__main__":
    raise SystemExit(main())
