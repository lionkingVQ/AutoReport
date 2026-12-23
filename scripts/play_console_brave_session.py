#!/usr/bin/env python3
"""Open the dedicated Brave persistent profile for Play Console automation.

This module never touches the daily Brave eUp profile and never copies cookies.
It opens `.secrets/play_console_auto_profile/`, which is owned by automation and
created by `scripts/play_console_login.py --browser brave`.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
CONSOLE_URL = "https://play.google.com/console"
BRAVE_EXE_CANDIDATES = (
    Path(r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"),
    Path(r"C:\Program Files (x86)\BraveSoftware\Brave-Browser\Application\brave.exe"),
    Path("/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"),
)
EDGE_EXE_CANDIDATES = (
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
)


def find_browser_exe(prefer: str | None = None) -> Path:
    """Brave nếu máy có, không thì Microsoft Edge (có sẵn trên mọi Windows); `prefer="edge"` ép Edge.

    Cả hai đều là Chromium nên cùng một đường mở profile riêng. Không thấy cái nào thì trả đường Brave
    mặc định để thông báo lỗi nêu đúng chỗ cần cài.
    """
    order = (EDGE_EXE_CANDIDATES + BRAVE_EXE_CANDIDATES) if prefer == "edge" else (BRAVE_EXE_CANDIDATES + EDGE_EXE_CANDIDATES)
    for path in order:
        if path.exists():
            return path
    return BRAVE_EXE_CANDIDATES[0]


DEFAULT_BRAVE_EXE = find_browser_exe()
DEFAULT_USER_DATA_DIR = REPO_ROOT / ".secrets" / "play_console_auto_profile"


@dataclass
class BraveSessionResult:
    authenticated: bool
    context: Any | None = None
    page: Any | None = None
    strategy: str = "dedicated_brave_persistent_profile"
    user_data_dir: Path | None = None
    findings: dict[str, Any] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Kiểm tra Brave persistent profile riêng cho Play Console.")
    parser.add_argument("--check", action="store_true", help="Mở profile và in trạng thái authenticated.")
    parser.add_argument("--headed", action="store_true", help="Mở Brave headed để debug. Mặc định headless.")
    parser.add_argument("--user-data-dir", type=Path, default=DEFAULT_USER_DATA_DIR, help="Profile riêng trong .secrets/.")
    parser.add_argument("--executable-path", type=Path, default=DEFAULT_BRAVE_EXE, help="Đường dẫn brave.exe.")
    parser.add_argument("--timeout-seconds", type=int, default=45, help="Số giây chờ Console load/auth.")
    return parser.parse_args()


def resolve_repo_path(path: Path) -> Path:
    return path if path.is_absolute() else (REPO_ROOT / path).resolve()


def ensure_private_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)
    if os.name == "posix":
        os.chmod(path, 0o700)


def is_login_url(url: str) -> bool:
    u = (url or "").lower()
    return "accounts.google.com" in u or "servicelogin" in u


def classify_console_url(url: str) -> str:
    """Phân loại URL Play Console thành 4 trạng thái.

    - "login": đang ở trang đăng nhập Google (accounts.google.com / ServiceLogin).
    - "logged_out": đang ở trang marketing `/console/about` — đây là trang Google hiển thị
      cho người CHƯA đăng nhập, KHÔNG phải console của developer.
    - "authenticated": đang ở trang console thật của tài khoản đã đăng nhập
      (`/console/u/<n>/...`, `/developers/<id>`, `/app/<id>`, hoặc trang chọn developer account).
    - "unknown": thuộc play console nhưng chưa đủ tín hiệu để coi là đã đăng nhập.

    Gốc bug: `/console/about/` cũng chứa "play.google.com/console" nên cách check cũ
    ("/console" in url) bị dương tính giả — coi trang logged-out là đã đăng nhập, khiến
    login tự báo thành công trước khi operator kịp đăng nhập.
    """
    u = (url or "").lower()
    if "accounts.google.com" in u or "servicelogin" in u:
        return "login"
    if "play.google.com/console" not in u:
        return "unknown"
    if "/console/about" in u:
        return "logged_out"
    if re.search(r"/console/u/\d+", u) or "/developers" in u or re.search(r"/app/\d+", u):
        return "authenticated"
    return "unknown"


def is_authenticated_console(page) -> bool:
    # URL là tín hiệu chính. `/console/about` (trang marketing logged-out) KHÔNG tính là
    # đã đăng nhập; chỉ trang console thật (/console/u/<n>, /developers, /app/<id>) mới tính.
    url = page.url if hasattr(page, "url") else page
    return classify_console_url(url) == "authenticated"


def wait_for_console_auth(page, timeout_seconds: int) -> bool:
    deadline = time.monotonic() + max(1, timeout_seconds)
    while time.monotonic() < deadline:
        status = classify_console_url(page.url)
        if status == "authenticated":
            return True
        if status in ("login", "logged_out"):
            return False
        page.wait_for_timeout(1_000)
    return is_authenticated_console(page)


def extract_account_hint(page) -> dict[str, Any]:
    try:
        return page.evaluate(
            """
            () => {
              const text = document.body?.innerText || "";
              const emailMatch = text.match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}/i);
              const roleMatch = text.match(/\\b(Owner|Admin|Administrator|Analyst|User|Chủ sở hữu|Quản trị viên|Nhà phân tích)\\b/i);
              const accountEl = document.querySelector('[aria-label*="Google Account"], [aria-label*="Tài khoản Google"]');
              return {
                email_from_page_text: emailMatch ? emailMatch[0] : null,
                role_hint_from_page_text: roleMatch ? roleMatch[0] : null,
                account_aria_label: accountEl ? accountEl.getAttribute('aria-label') : null
              };
            }
            """
        )
    except PlaywrightError:
        return {}


def cookie_expiry_from_context(context) -> list[dict[str, Any]]:
    try:
        cookies = context.cookies()
    except PlaywrightError:
        return []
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


def get_authenticated_context(
    playwright,
    executable_path: Path = DEFAULT_BRAVE_EXE,
    user_data_dir: Path = DEFAULT_USER_DATA_DIR,
    headless: bool = True,
    timeout_seconds: int = 45,
) -> BraveSessionResult:
    executable_path = resolve_repo_path(executable_path)
    user_data_dir = resolve_repo_path(user_data_dir)
    findings: dict[str, Any] = {
        "strategy": "dedicated_brave_persistent_profile",
        "executable_path": str(executable_path),
        "user_data_dir": str(user_data_dir),
    }
    errors: list[str] = []

    if not executable_path.exists():
        # Máy không có Brave/Edge (vd chỉ có Chrome): dùng phiên storageState Chromium đã lưu bởi
        # `play_console_login.py --browser chromium` — mỗi lần chạy mở context riêng nên chạy song song được.
        state_path = REPO_ROOT / ".secrets" / "play_console_state.json"
        if state_path.exists():
            findings["strategy"] = "chromium_storage_state"
            browser = None
            try:
                browser = playwright.chromium.launch(headless=headless)
                context = browser.new_context(storage_state=str(state_path), accept_downloads=True, locale="en-US")
                page = context.new_page()
                page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
                authenticated = wait_for_console_auth(page, timeout_seconds)
                findings["final_url"] = page.url
                findings["authenticated"] = authenticated
                if authenticated:
                    return BraveSessionResult(True, context=context, page=page, strategy="chromium_storage_state", findings=findings)
                browser.close()
                return BraveSessionResult(False, findings=findings, errors=["Phiên Play Console đã lưu hết hạn — chạy `python scripts/play_console_login.py --browser chromium` để đăng nhập lại."])
            except (PlaywrightError, PlaywrightTimeoutError) as exc:
                try:
                    if browser is not None:
                        browser.close()
                except Exception:
                    pass
                return BraveSessionResult(False, findings=findings, errors=[f"Không mở được phiên Chromium đã lưu: {type(exc).__name__}: {exc}"])
        return BraveSessionResult(False, findings=findings, errors=[f"Không thấy Brave executable: {executable_path}"])
    if not user_data_dir.exists():
        return BraveSessionResult(
            False,
            findings=findings,
            errors=[
                "Chưa có Brave automation profile. Chạy `python scripts/play_console_login.py --browser brave` để đăng nhập một lần."
            ],
        )

    context = None
    try:
        ensure_private_dir(user_data_dir)
        context = playwright.chromium.launch_persistent_context(
            user_data_dir=str(user_data_dir),
            executable_path=str(executable_path),
            headless=headless,
            accept_downloads=True,
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto(CONSOLE_URL, wait_until="domcontentloaded", timeout=60_000)
        authenticated = wait_for_console_auth(page, timeout_seconds)
        findings["final_url"] = page.url
        findings["login_redirect"] = is_login_url(page.url)
        findings["authenticated"] = authenticated
        if authenticated:
            findings["account_hint"] = extract_account_hint(page)
            findings["cookie_expiry_proxy"] = cookie_expiry_from_context(context)
            return BraveSessionResult(True, context=context, page=page, user_data_dir=user_data_dir, findings=findings)
        context.close()
        errors.append(
            "Brave automation profile chưa authenticated hoặc đã hết hạn. "
            "Chạy `python scripts/play_console_login.py --browser brave` và đăng nhập Play Console."
        )
        return BraveSessionResult(False, user_data_dir=user_data_dir, findings=findings, errors=errors)
    except (PlaywrightError, PlaywrightTimeoutError) as exc:
        try:
            if context is not None:
                context.close()
        except Exception:
            pass
        if "TargetClosed" in str(exc) or "closed" in str(exc).lower():
            errors.append("Cửa sổ/profile Brave bị đóng trước khi kiểm tra xong.")
        else:
            errors.append(f"Không mở/kiểm tra được Brave automation profile: {type(exc).__name__}: {exc}")
        return BraveSessionResult(False, user_data_dir=user_data_dir, findings=findings, errors=errors)


def main() -> int:
    args = parse_args()
    if not args.check:
        print("Dùng --check để kiểm tra profile Brave automation đã authenticated hay chưa.")
        return 0
    with sync_playwright() as playwright:
        result = get_authenticated_context(
            playwright,
            executable_path=args.executable_path,
            user_data_dir=args.user_data_dir,
            headless=not args.headed,
            timeout_seconds=args.timeout_seconds,
        )
        print(json.dumps(result.findings, ensure_ascii=False, indent=2))
        if result.authenticated:
            print("Play Console authenticated bằng Brave automation profile.")
            assert result.context is not None
            result.context.close()
            return 0
        print("Chưa authenticated Play Console bằng Brave automation profile.")
        for error in result.errors:
            print(f"- {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
