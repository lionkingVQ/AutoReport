from __future__ import annotations

import argparse
import re
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from playwright.sync_api import (
    BrowserContext,
    Error as PlaywrightError,
    Page,
    sync_playwright,
)
import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


REPO_ROOT = Path(__file__).resolve().parents[1]

DEVELOPER_ID = project_field("play_dev_id")
PACKAGE_NAME = project_field("play_package")
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
USER_DATA_DIR = REPO_ROOT / ".secrets" / "play_console_auto_profile"
OUTPUT_DIR = (
    raw_dir("UA", "ASO", "Play Console", "UIExport", code=PROJECT)
)
SCRATCHPAD = REPO_ROOT / "scratchpad" / "play_console_collector"
CONSOLE_URL = "https://play.google.com/console"

APP_LIST_URL = (
    f"{CONSOLE_URL}/u/0/developers/{DEVELOPER_ID}/app-list"
)
ACQUISITION_URL_TEMPLATE = (
    f"{CONSOLE_URL}/u/0/developers/{DEVELOPER_ID}"
    "/app/{app_id}/acquisition/store-listing-performance"
)
KEYWORD_URL_TEMPLATES = (
    (
        f"{CONSOLE_URL}/u/0/developers/{DEVELOPER_ID}"
        "/app/{app_id}/acquisition/keyword-analysis"
    ),
    (
        f"{CONSOLE_URL}/u/0/developers/{DEVELOPER_ID}"
        "/app/{app_id}/acquisition/store-listing-performance?tab=keyword"
    ),
)

EXPORT_LABELS = [
    "Export",
    "Export CSV",
    "Tải xuống CSV",
    "Download CSV",
]
EXPORT_MENU_LABELS = [
    "Export CSV",
    "Tải xuống CSV",
    "Download CSV",
]

APP_ID_PATTERN = re.compile(r"/app/(\d+)/")
SAFE_LABEL_PATTERN = re.compile(r"[^A-Za-z0-9_.-]+")
URL_WITH_QUERY_PATTERN = re.compile(r"(https?://[^\s?]+)\?[^\s]+")


@dataclass(frozen=True)
class DownloadResult:
    name: str
    path: Path
    url: str | None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export dữ liệu acquisition và keyword từ Google Play Console."
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Chạy Brave ở chế độ headless.",
    )
    parser.add_argument(
        "--skip-keyword",
        action="store_true",
        help="Bỏ qua bước export keyword analysis.",
    )
    return parser.parse_args()


def is_authenticated(page: Page) -> bool:
    return (
        "play.google.com/console" in page.url
        and "accounts.google.com" not in page.url
    )


def click_first_visible(
    page: Page,
    labels: list[str],
    timeout_ms: int = 8000,
) -> str:
    if timeout_ms <= 0:
        raise ValueError("timeout_ms phải lớn hơn 0")

    deadline = time.monotonic() + timeout_ms / 1000

    while time.monotonic() < deadline:
        for label in labels:
            candidates = (
                page.get_by_role("button", name=label, exact=True),
                page.get_by_role("link", name=label, exact=True),
                page.get_by_text(label, exact=True),
            )

            for locator in candidates:
                try:
                    count = min(locator.count(), 10)
                except PlaywrightError:
                    continue

                for index in range(count):
                    item = locator.nth(index)
                    try:
                        if not item.is_visible():
                            continue

                        remaining_ms = max(
                            250,
                            int((deadline - time.monotonic()) * 1000),
                        )
                        item.click(timeout=min(remaining_ms, 2000))
                        return label
                    except PlaywrightError:
                        continue

        page.wait_for_timeout(150)

    joined_labels = ", ".join(repr(label) for label in labels)
    raise RuntimeError(
        f"Không tìm thấy control hiển thị với các nhãn: {joined_labels}"
    )


def handle_chooser(page: Page) -> None:
    if DEVELOPER_ID in page.url:
        return

    chooser = page.get_by_text("Mastering Japanese", exact=True).first
    chooser.wait_for(state="visible", timeout=15_000)
    chooser.click(timeout=8_000)
    page.wait_for_timeout(3_000)


def get_app_id(page: Page) -> str:
    page.goto(APP_LIST_URL, wait_until="domcontentloaded", timeout=60_000)
    page.wait_for_timeout(3_000)

    if not is_authenticated(page):
        raise RuntimeError("Phiên đăng nhập Play Console không còn hợp lệ")

    # Optional: search by package name to filter results (best-effort, no crash if absent)
    try:
        search_box = page.get_by_placeholder("Search by app or package name")
        if search_box.first.is_visible(timeout=5_000):
            search_box.first.fill(PACKAGE_NAME)
            page.wait_for_timeout(2_000)
    except Exception:
        pass  # no search box — will scan all app links

    app_links = page.locator("a[href*='/app/']")
    try:
        app_links.first.wait_for(state="attached", timeout=15_000)
    except Exception:
        raise RuntimeError("Không tìm thấy app link nào trong app-list")

    for index in range(app_links.count()):
        href = app_links.nth(index).get_attribute("href") or ""
        match = APP_ID_PATTERN.search(href)
        if match:
            return match.group(1)

    raise RuntimeError(
        f"Không tìm thấy APP_ID cho package {PACKAGE_NAME!r}"
    )


def export_csv(page: Page, output_path: Path) -> str | None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with page.expect_download(timeout=30_000) as download_info:
        clicked_label = click_first_visible(
            page,
            EXPORT_LABELS,
            timeout_ms=8_000,
        )

        # Một số màn hình dùng nút Export để mở menu định dạng.
        if clicked_label == "Export":
            try:
                click_first_visible(
                    page,
                    EXPORT_MENU_LABELS,
                    timeout_ms=3_000,
                )
            except RuntimeError:
                # Nút Export có thể đã bắt đầu download trực tiếp.
                pass

    download = download_info.value
    download.save_as(output_path)

    return download.url or None


def screenshot_on_fail(page: Page, label: str) -> None:
    try:
        SCRATCHPAD.mkdir(parents=True, exist_ok=True)
        safe_label = SAFE_LABEL_PATTERN.sub("_", label).strip("_") or "failure"
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        screenshot_path = SCRATCHPAD / f"{timestamp}_{safe_label}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
    except PlaywrightError:
        pass


def safe_download_url(url: str | None) -> str:
    if not url:
        return "<unavailable>"

    parsed = urlsplit(url)

    if parsed.scheme in {"http", "https"}:
        query = "<redacted>" if parsed.query else ""
        return urlunsplit(
            (parsed.scheme, parsed.netloc, parsed.path, query, "")
        )

    if parsed.scheme == "blob":
        nested = urlsplit(parsed.path)
        if nested.scheme in {"http", "https"} and nested.netloc:
            return f"blob:{nested.scheme}://{nested.netloc}/<redacted>"
        return "blob:<redacted>"

    return f"{parsed.scheme}:<redacted>" if parsed.scheme else "<redacted>"


def safe_error_message(error: Exception) -> str:
    message = str(error).strip() or error.__class__.__name__
    return URL_WITH_QUERY_PATTERN.sub(r"\1?<redacted>", message)


def navigate_and_export(
    page: Page,
    url: str,
    output_path: Path,
    wait_ms: int = 5_000,
) -> str | None:
    page.goto(url, wait_until="domcontentloaded", timeout=60_000)

    if not is_authenticated(page):
        raise RuntimeError("Phiên đăng nhập Play Console không còn hợp lệ")

    page.wait_for_timeout(wait_ms)
    return export_csv(page, output_path)


def export_keyword_with_fallback(
    page: Page,
    app_id: str,
    output_path: Path,
) -> str | None:
    errors: list[str] = []

    for index, template in enumerate(KEYWORD_URL_TEMPLATES, start=1):
        url = template.format(app_id=app_id)

        try:
            return navigate_and_export(page, url, output_path)
        except (PlaywrightError, RuntimeError) as error:
            screenshot_on_fail(page, f"keyword_attempt_{index}")
            errors.append(
                f"attempt {index}: {error.__class__.__name__}: "
                f"{safe_error_message(error)}"
            )

    raise RuntimeError(
        "Keyword export thất bại ở cả URL chính và fallback; "
        + " | ".join(errors)
    )


def validate_environment() -> None:
    brave_path = Path(BRAVE_EXE)

    if not brave_path.is_file():
        raise FileNotFoundError(f"Không tìm thấy Brave tại {BRAVE_EXE}")

    if not USER_DATA_DIR.is_dir():
        raise FileNotFoundError(
            "Không tìm thấy persistent browser profile tại "
            f"{USER_DATA_DIR}. Hãy tạo và đăng nhập profile trước khi chạy."
        )


def print_summary(results: list[DownloadResult]) -> None:
    print("Downloaded files:")
    for result in results:
        print(f"- {result.name}: {result.path}")

    print("Download URLs (query/opaque values redacted, not replayed):")
    for result in results:
        print(f"- {result.name}: {safe_download_url(result.url)}")


def run(args: argparse.Namespace) -> int:
    context: BrowserContext | None = None
    page: Page | None = None
    stage = "preflight"
    results: list[DownloadResult] = []

    try:
        validate_environment()
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        with sync_playwright() as playwright:
            stage = "launch_browser"
            context = playwright.chromium.launch_persistent_context(
                user_data_dir=str(USER_DATA_DIR),
                executable_path=BRAVE_EXE,
                headless=args.headless,
                accept_downloads=True,
            )

            page = context.pages[0] if context.pages else context.new_page()

            stage = "authentication"
            page.goto(
                CONSOLE_URL,
                wait_until="domcontentloaded",
                timeout=60_000,
            )
            page.wait_for_timeout(3_000)

            if not is_authenticated(page):
                raise RuntimeError(
                    "Chưa đăng nhập Play Console trong persistent profile"
                )

            stage = "developer_chooser"
            handle_chooser(page)

            stage = "app_id"
            app_id = get_app_id(page)

            export_date = date.today().isoformat()

            stage = "acquisition_export"
            acquisition_path = (
                OUTPUT_DIR
                / f"acquisition_store_listing_{export_date}.csv"
            )
            acquisition_url = navigate_and_export(
                page,
                ACQUISITION_URL_TEMPLATE.format(app_id=app_id),
                acquisition_path,
            )
            results.append(
                DownloadResult(
                    name="acquisition_store_listing",
                    path=acquisition_path,
                    url=acquisition_url,
                )
            )

            if not args.skip_keyword:
                stage = "keyword_export"
                keyword_path = (
                    OUTPUT_DIR / f"keyword_analysis_{export_date}.csv"
                )
                keyword_url = export_keyword_with_fallback(
                    page,
                    app_id,
                    keyword_path,
                )
                results.append(
                    DownloadResult(
                        name="keyword_analysis",
                        path=keyword_path,
                        url=keyword_url,
                    )
                )

            print_summary(results)
            return 0

    except (OSError, PlaywrightError, RuntimeError) as error:
        if page is not None:
            screenshot_on_fail(page, stage)

        print(
            f"ERROR [{stage}] {error.__class__.__name__}: "
            f"{safe_error_message(error)}",
            file=sys.stderr,
        )
        return 1

    finally:
        if context is not None:
            try:
                context.close()
            except PlaywrightError:
                pass


def main() -> int:
    return run(parse_args())


if __name__ == "__main__":
    raise SystemExit(main())
