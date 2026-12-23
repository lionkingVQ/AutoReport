#!/usr/bin/env python3
"""Đăng nhập AppTweak (app.apptweak.com) bằng Playwright và lưu session.

Cùng triết lý với sensortower_login.py: dùng trình duyệt thật, đăng nhập 1 lần →
lưu phiên (persistent context + storage state) → các lần sau tái dùng, không phải
đăng nhập lại. Nhờ đó KHÔNG cần API token trả phí của AppTweak.

AppTweak là app Rails/Devise (form user[email] / user[password]) + có reCAPTCHA ẩn
→ đường chắc ăn nhất là `--login` (mở trình duyệt cho người tự đăng nhập).

Cách dùng:
    python scripts/apptweak_login.py --login    # mở trình duyệt để tự đăng nhập (khuyên dùng)
    python scripts/apptweak_login.py            # tự đăng nhập headless bằng credentials đã lưu
    python scripts/apptweak_login.py --headed   # tự đăng nhập nhưng hiện trình duyệt (debug)
    python scripts/apptweak_login.py --check    # chỉ kiểm tra session còn hạn (exit 0/1)

Credentials (tuỳ chọn, chỉ cần cho chế độ tự đăng nhập):
    config/apptweak-credentials.json  ->  {"email": "<email>", "password": "<mat-khau>"}
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = REPO_ROOT / "config"
CREDENTIALS_FILE = CONFIG_DIR / "apptweak-credentials.json"
STATE_DIR = CONFIG_DIR / ".apptweak-state"          # persistent chromium profile (gitignored)
STORAGE_STATE = CONFIG_DIR / ".apptweak-auth.json"  # storage_state portable (gitignored)
SESSION_FILE = CONFIG_DIR / "apptweak-session.json"  # cookies rút gọn (gitignored)
DEBUG_DIR = REPO_ROOT / "scratchpad" / "apptweak" / "debug"

APP_HOST = "https://app.apptweak.com"
LOGIN_URL = f"{APP_HOST}/users/sign_in"
# app.apptweak.com/ đá về /users/sign_in khi chưa đăng nhập → dùng chính root làm probe.
AUTH_PROBE_URL = f"{APP_HOST}/"
NAV_TIMEOUT_MS = 90_000
LOGIN_WAIT_MS = 600_000  # 10 phút cho --login (người tự qua captcha/2FA)


class AppTweakError(RuntimeError):
    pass


def display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def load_credentials() -> dict[str, Any]:
    if not CREDENTIALS_FILE.exists():
        raise AppTweakError(
            f"Không thấy {display(CREDENTIALS_FILE)}. Chạy `--login` để tự đăng nhập trong trình duyệt, "
            'hoặc tạo file JSON {"email": "<email>", "password": "<mat-khau>"}.'
        )
    data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8"))
    if not data.get("email") or not data.get("password"):
        raise AppTweakError("Credential AppTweak thiếu email hoặc password.")
    return data


def is_login_url(url: str) -> bool:
    value = (url or "").lower()
    return "users/sign_in" in value or "users/sign_up" in value or "users/password" in value


def _settle(page, ms: int) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=ms)
    except PlaywrightError:
        page.wait_for_timeout(min(ms, 2_000))


def is_authenticated(page) -> bool:
    try:
        page.goto(AUTH_PROBE_URL, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)
    except PlaywrightError:
        return False
    _settle(page, 4_000)
    return not is_login_url(page.url)


def detect_challenge(page) -> str | None:
    try:
        html = (page.content() or "").lower()
    except PlaywrightError:
        html = ""
    try:
        body = (page.evaluate("() => (document.body ? document.body.innerText : '').slice(0, 6000)") or "").lower()
    except PlaywrightError:
        body = ""
    if "g-recaptcha" in html or "recaptcha/api" in html or "hcaptcha" in html:
        return "captcha (reCAPTCHA/hCaptcha)"
    if "cf-challenge" in html or "checking your browser" in body:
        return "Cloudflare challenge"
    if any(k in body for k in ("verification code", "two-factor", "two factor", "authenticator", "one-time")):
        return "2FA / OTP"
    return None


def fill_login_form(page, email: str, password: str) -> None:
    email_box = page.wait_for_selector(
        'input[name="user[email]"], #user_email, input[type="email"]', timeout=30_000, state="visible")
    email_box.fill(email)
    pwd_box = page.wait_for_selector(
        'input[name="user[password]"], #user_password, input[type="password"]', timeout=20_000, state="visible")
    pwd_box.fill(password)
    for sel in ('input[name="commit"]', 'button[type="submit"]', 'input[type="submit"]'):
        try:
            btn = page.query_selector(sel)
            if btn and btn.is_visible():
                btn.click(timeout=6_000)
                break
        except PlaywrightError:
            continue
    else:
        page.keyboard.press("Enter")
    page.wait_for_timeout(2_500)


def wait_for_login_success(page, timeout_ms: int, *, raise_on_challenge: bool = True) -> None:
    deadline = time.monotonic() + timeout_ms / 1000
    while time.monotonic() < deadline:
        page.wait_for_timeout(1_500)
        if not is_login_url(page.url):
            _settle(page, 5_000)
            if not is_login_url(page.url):
                return
        if raise_on_challenge:
            challenge = detect_challenge(page)
            if challenge:
                raise AppTweakError(f"CHALLENGE::{challenge}")
            try:
                txt = (page.inner_text("body", timeout=1_500) or "").lower()
            except PlaywrightError:
                txt = ""
            if "invalid email or password" in txt or "invalid credentials" in txt:
                raise AppTweakError("Sai email hoặc mật khẩu (AppTweak trả 'Invalid email or password').")
    raise AppTweakError("Hết thời gian chờ đăng nhập mà chưa vào được app.")


def dump_debug(page, tag: str) -> None:
    try:
        DEBUG_DIR.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%dT%H%M%S")
        page.screenshot(path=str(DEBUG_DIR / f"{stamp}_{tag}.png"), full_page=True, timeout=20_000)
        (DEBUG_DIR / f"{stamp}_{tag}.url.txt").write_text(page.url, encoding="utf-8")
    except PlaywrightError:
        pass


def inject_saved_cookies(context) -> None:
    """Nạp lại cookie từ storage_state vào persistent context trước khi kiểm phiên.

    Cookie `_apptweak_production_session` là session cookie (expires=-1) → chromium
    không giữ trong profile khi đóng. storage_state (.apptweak-auth.json) có lưu nó,
    nên --check / lần chạy sau nạp lại đây để phản ánh đúng phiên đang còn hạn.
    """
    if not STORAGE_STATE.exists():
        return
    try:
        data = json.loads(STORAGE_STATE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return
    cookies = data.get("cookies") or []
    if cookies:
        try:
            context.add_cookies(cookies)
        except PlaywrightError:
            pass


def save_state(context) -> None:
    STORAGE_STATE.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=str(STORAGE_STATE))
    try:
        cookies = context.cookies()
    except PlaywrightError:
        cookies = []
    SESSION_FILE.write_text(json.dumps({
        "saved_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "cookies": cookies,
    }, ensure_ascii=False, indent=2), encoding="utf-8")


def run(args: argparse.Namespace) -> int:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    headed = bool(args.headed or args.login)

    with sync_playwright() as pw:
        context = pw.chromium.launch_persistent_context(
            user_data_dir=str(STATE_DIR),
            headless=not headed,
            accept_downloads=True,
            viewport={"width": 1440, "height": 1000},
            locale="en-US",
            args=["--disable-blink-features=AutomationControlled"],
        )
        inject_saved_cookies(context)
        page = context.pages[0] if context.pages else context.new_page()
        page.set_default_navigation_timeout(NAV_TIMEOUT_MS)

        try:
            if is_authenticated(page):
                save_state(context)
                print("AppTweak: đã đăng nhập sẵn (session còn hạn).")
                return 0
            if args.check:
                print("AppTweak: CHƯA đăng nhập / session hết hạn.", file=sys.stderr)
                return 1

            page.goto(LOGIN_URL, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)
            _settle(page, 3_000)

            if args.login:
                try:
                    creds = load_credentials()
                except AppTweakError:
                    creds = {}
                if creds.get("email"):
                    try:
                        box = page.query_selector('input[name="user[email]"], #user_email, input[type="email"]')
                        if box and box.is_visible():
                            box.fill(creds["email"])
                    except PlaywrightError:
                        pass
                print(
                    "\n>>> Trình duyệt AppTweak đã mở. Anh đăng nhập trong cửa sổ đó giúp em.\n"
                    ">>> Đăng nhập xong KHÔNG cần tắt — em tự nhận ra, lưu phiên rồi đóng.\n",
                    file=sys.stderr,
                )
                wait_for_login_success(page, LOGIN_WAIT_MS, raise_on_challenge=False)
            else:
                creds = load_credentials()
                challenge = detect_challenge(page)
                if challenge:
                    dump_debug(page, "challenge_before")
                    raise AppTweakError(f"CHALLENGE::{challenge}")
                fill_login_form(page, creds["email"], creds["password"])
                wait_for_login_success(page, 90_000)

            _settle(page, 4_000)
            save_state(context)
            print(f"AppTweak: đăng nhập THÀNH CÔNG. Đã lưu phiên vào {display(STATE_DIR)}.")
            return 0

        except AppTweakError as exc:
            msg = str(exc)
            if msg.startswith("CHALLENGE::"):
                dump_debug(page, "challenge")
                print(
                    f"Đăng nhập tự động bị chặn bởi: {msg.split('::', 1)[1]}.\n"
                    "→ Chạy 1 lần có giao diện để tự qua bước này:\n"
                    "    python scripts/apptweak_login.py --login",
                    file=sys.stderr,
                )
                return 2
            dump_debug(page, "error")
            print(f"Đăng nhập thất bại: {msg}", file=sys.stderr)
            return 1
        finally:
            context.close()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Đăng nhập AppTweak + lưu session (Playwright).")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--login", action="store_true", help="Mở trình duyệt để tự đăng nhập/qua captcha rồi lưu session.")
    g.add_argument("--check", action="store_true", help="Chỉ kiểm tra session còn hạn không (exit 0 = còn, 1 = hết).")
    p.add_argument("--headed", action="store_true", help="Tự đăng nhập nhưng hiện trình duyệt (debug).")
    return p.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except AppTweakError as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(1)
