#!/usr/bin/env python3
"""Login Play Console bằng Brave persistent profile riêng cho automation.

Mặc định script mở Brave thật với user-data-dir `.secrets/play_console_auto_profile/`.
Operator đăng nhập Google Play Console một lần; Brave tự lưu cookie/session trong
profile riêng này. Không dùng profile Brave hằng ngày, không copy cookie, không
in token/cookie. Fallback storageState Chromium cũ vẫn có thể dùng bằng
`--browser chromium`.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

from play_console_brave_session import DEFAULT_BRAVE_EXE, find_browser_exe, is_authenticated_console

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
CONSOLE_URL = "https://play.google.com/console"
DEFAULT_USER_DATA_DIR = REPO_ROOT / ".secrets" / "play_console_auto_profile"
DEFAULT_STATE_PATH = REPO_ROOT / ".secrets" / "play_console_state.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Mở Brave persistent profile riêng để operator đăng nhập Play Console một lần."
    )
    parser.add_argument(
        "--browser",
        choices=("brave", "edge", "chromium"),
        default="brave",
        help="brave = profile persistent riêng (mặc định; máy không có Brave thì tự dùng Edge); "
        "edge = ép Microsoft Edge; chromium = fallback storageState cũ.",
    )
    parser.add_argument(
        "--user-data-dir",
        type=Path,
        default=DEFAULT_USER_DATA_DIR,
        help="User-data-dir riêng cho Brave automation. Mặc định .secrets/play_console_auto_profile.",
    )
    parser.add_argument(
        "--executable-path",
        type=Path,
        default=DEFAULT_BRAVE_EXE,
        help="Đường dẫn brave.exe khi --browser brave.",
    )
    parser.add_argument(
        "--state-path",
        type=Path,
        default=DEFAULT_STATE_PATH,
        help="Fallback storageState JSON khi --browser chromium.",
    )
    parser.add_argument(
        "--timeout-seconds",
        type=int,
        default=600,
        help="Số giây chờ operator hoàn tất login (kể cả nhập 2FA). Mặc định 600.",
    )
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (REPO_ROOT / path).resolve()


def ensure_private_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if os.name == "posix":
        os.chmod(path, 0o700)


def chmod_private_file(path: Path) -> None:
    if os.name == "posix":
        os.chmod(path, 0o600)


def session_storage_path(state_path: Path) -> Path:
    return state_path.with_name(f"{state_path.stem}_session_storage.json")


def collect_session_storage(page) -> dict[str, Any]:
    return page.evaluate(
        """
        () => {
          const data = {};
          for (let i = 0; i < sessionStorage.length; i += 1) {
            const key = sessionStorage.key(i);
            data[key] = sessionStorage.getItem(key);
          }
          return {
            url: location.href,
            origin: location.origin,
            captured_at: new Date().toISOString(),
            sessionStorage: data
          };
        }
        """
    )


def wait_for_login(page, timeout_seconds: int) -> bool:
    deadline = time.monotonic() + max(1, timeout_seconds)
    while time.monotonic() < deadline:
        if is_authenticated_console(page):
            return True
        page.wait_for_timeout(1_000)
    return is_authenticated_console(page)


def login_with_brave(args: argparse.Namespace) -> int:
    user_data_dir = resolve_repo_path(args.user_data_dir)
    executable_path = resolve_repo_path(args.executable_path)
    if not executable_path.exists():
        print(f"Không thấy Brave executable: {executable_path}")
        return 1
    ensure_private_dir(user_data_dir)

    print("Cửa sổ Brave automation sẽ mở bằng profile riêng của script.")
    print("Anh/chị đăng nhập tài khoản Play Console analyst rồi để yên cửa sổ cho tới khi vào được Console.")
    print("Profile này nằm trong .secrets/ và không được commit. Script không in cookie/token.")
    print(f"User-data-dir: {user_data_dir}")

    context = None
    try:
        with sync_playwright() as playwright:
            context = playwright.chromium.launch_persistent_context(
                user_data_dir=str(user_data_dir),
                executable_path=str(executable_path),
                headless=False,
                accept_downloads=True,
            )
            page = context.pages[0] if context.pages else context.new_page()
            page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
            if wait_for_login(page, args.timeout_seconds):
                print("Đã xác nhận Play Console authenticated. Phiên đã được lưu trong Brave profile riêng.")
                context.close()
                return 0
            print(
                "Hết thời gian chờ nhưng chưa xác nhận được đăng nhập Play Console. "
                "Chạy lại lệnh và để yên cửa sổ Brave cho tới khi vào được Console."
            )
            context.close()
            return 1
    except (PlaywrightError, PlaywrightTimeoutError) as exc:
        message = str(exc)
        if "TargetClosed" in message or "closed" in message.lower():
            print(
                "Cửa sổ bị đóng trước khi đăng nhập xong — chạy lại và để yên cửa sổ Brave "
                "cho tới khi vào được Console."
            )
        else:
            print(f"Không mở/kiểm tra được Brave profile Play Console: {type(exc).__name__}: {exc}")
        try:
            if context is not None:
                context.close()
        except Exception:
            pass
        return 1


def login_with_chromium_storage_state(args: argparse.Namespace) -> int:
    state_path = resolve_repo_path(args.state_path)
    session_path = session_storage_path(state_path)
    ensure_private_dir(state_path.parent)

    print("Fallback Chromium storageState sẽ mở. Cách khuyến nghị hiện tại là --browser brave.")
    print("Đăng nhập xong để yên cửa sổ; script sẽ lưu storageState và không in cookie/token.")

    browser = None
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
            if wait_for_login(page, args.timeout_seconds):
                context.storage_state(path=str(state_path))
                chmod_private_file(state_path)
                session_path.write_text(
                    json.dumps(collect_session_storage(page), ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
                chmod_private_file(session_path)
                print("Đã lưu fallback storageState Play Console thành công.")
                browser.close()
                return 0
            print("Hết thời gian chờ nhưng chưa xác nhận được đăng nhập. Không lưu storageState.")
            browser.close()
            return 1
    except (PlaywrightError, PlaywrightTimeoutError) as exc:
        if "TargetClosed" in str(exc) or "closed" in str(exc).lower():
            print("Cửa sổ bị đóng trước khi đăng nhập xong — chạy lại và để yên cửa sổ.")
        else:
            print(f"Không đăng nhập được bằng Chromium fallback: {type(exc).__name__}: {exc}")
        try:
            if browser is not None:
                browser.close()
        except Exception:
            pass
        return 1


def main() -> int:
    args = parse_args()
    if args.browser == "edge":
        args.executable_path = find_browser_exe("edge")
    if args.browser in ("brave", "edge"):
        return login_with_brave(args)
    return login_with_chromium_storage_state(args)


if __name__ == "__main__":
    raise SystemExit(main())
