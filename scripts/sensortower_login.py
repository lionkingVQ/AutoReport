#!/usr/bin/env python3
"""Đăng nhập Sensor Tower (app.sensortower.com) bằng Playwright và lưu session.

Triết lý: giống powerbi_pull.py / play_console_login.py — dùng trình duyệt thật,
KHÔNG gọi private API. Đăng nhập 1 lần → lưu session (persistent context + storage
state) → các lần sau (kể cả sensortower_pull.py) tái dùng, không phải đăng nhập lại.

Credentials đọc từ config/sensortower-credentials.json (local-only, gitignored).

Cách dùng:
    python scripts/sensortower_login.py            # tự đăng nhập headless (mặc định)
    python scripts/sensortower_login.py --login     # mở trình duyệt để tự tay qua captcha/2FA
    python scripts/sensortower_login.py --headed     # tự đăng nhập nhưng hiện trình duyệt (debug)
    python scripts/sensortower_login.py --check       # chỉ kiểm tra session còn hạn (exit 0/1)
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = REPO_ROOT / "config"
CREDENTIALS_FILE = CONFIG_DIR / "sensortower-credentials.json"
STATE_DIR = CONFIG_DIR / ".sensortower-state"          # persistent chromium profile (gitignored)
# Brave thật (giống pattern play_console): profile riêng trong .secrets/ (đã gitignore),
# KHÔNG đụng profile Brave hằng ngày của user, KHÔNG kẹt khoá khi Brave đang chạy.
BRAVE_PROFILE_DIR = REPO_ROOT / ".secrets" / "sensortower_brave_profile"
DEFAULT_BRAVE_EXE = Path(r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe")
STORAGE_STATE = CONFIG_DIR / ".sensortower-auth.json"  # storage_state portable (gitignored)
DEBUG_DIR = REPO_ROOT / "scratchpad" / "sensortower" / "debug"

DEFAULT_LOGIN_URL = "https://app.sensortower.com/users/sign_in?product=st"
HOME_URL = "https://app.sensortower.com/"
# Trang chỉ mở được khi đã đăng nhập → logout sẽ bị đá về /users/sign_in.
AUTH_PROBE_URL = "https://app.sensortower.com/users/edit"
NAV_TIMEOUT_MS = 90_000
LOGIN_WAIT_MS = 600_000  # 10 phút cho --login (người tự qua captcha/2FA)


class SensorTowerError(RuntimeError):
    pass


def load_credentials() -> dict[str, Any]:
    if not CREDENTIALS_FILE.exists():
        raise SensorTowerError(
            f"Không thấy {display(CREDENTIALS_FILE)}. Cần file JSON có email + password."
        )
    data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8"))
    if not data.get("email") or not data.get("password"):
        raise SensorTowerError("Credential Sensor Tower thiếu email hoặc password.")
    return data


def display(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def is_login_url(url: str) -> bool:
    value = (url or "").lower()
    return "users/sign_in" in value or "/users/sign_up" in value or "/auth/" in value


def is_authenticated(page) -> bool:
    """Đã đăng nhập nếu trang cần-auth (/users/edit) KHÔNG bị đá về /users/sign_in.

    Lưu ý: app.sensortower.com/ là landing PUBLIC (không đá về sign_in kể cả khi
    chưa đăng nhập) nên KHÔNG dùng làm mốc — phải probe trang chỉ mở khi đã login.
    """
    try:
        page.goto(AUTH_PROBE_URL, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)
    except PlaywrightError:
        return False
    _settle(page, 2_500)
    return not is_login_url(page.url)


def _settle(page, ms: int) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=ms)
    except PlaywrightError:
        page.wait_for_timeout(min(ms, 2_000))


def detect_challenge(page) -> str | None:
    """Nhận diện captcha / cloudflare / 2FA cản đăng nhập tự động."""
    try:
        body = page.evaluate(
            "() => (document.body ? document.body.innerText : '').slice(0, 6000)"
        ) or ""
    except PlaywrightError:
        body = ""
    low = body.lower()
    html = ""
    try:
        html = (page.content() or "").lower()
    except PlaywrightError:
        pass
    if "recaptcha" in html or "g-recaptcha" in html or "hcaptcha" in html:
        return "captcha (reCAPTCHA/hCaptcha)"
    if "cf-challenge" in html or "checking your browser" in low or "cloudflare" in low and "challenge" in low:
        return "Cloudflare challenge"
    if any(k in low for k in ("verification code", "two-factor", "two factor", "mã xác", "authenticator", "otp")):
        return "2FA / OTP"
    return None


def _click_commit(page) -> None:
    """Bấm nút submit của form Devise (name=commit, value đổi Next→Log in)."""
    for sel in ('input[name="commit"]', 'button[type="submit"]', 'input[type="submit"]'):
        try:
            btn = page.query_selector(sel)
            if btn and btn.is_visible():
                btn.click(timeout=6_000)
                return
        except PlaywrightError:
            continue
    # Fallback: Enter trong field đang focus.
    page.keyboard.press("Enter")


def otp_required(page) -> bool:
    try:
        otp = page.query_selector('#otp_attempt, input[name="user[otp_attempt]"]')
        return bool(otp and otp.is_visible())
    except PlaywrightError:
        return False


def fill_login_form(page, email: str, password: str) -> None:
    """Điền form đăng nhập Sensor Tower (Devise 2 bước: email → Next → password → Log in)."""
    email_sel = 'input[name="user[email]"], #email, input[type="email"]'
    pwd_sel = 'input[name="user[password]"], #password'

    email_box = page.wait_for_selector(email_sel, timeout=30_000, state="visible")
    email_box.fill(email)

    # Nếu password chưa hiện (form 2 bước) → bấm Next để lộ ô password.
    pwd_box = page.query_selector(pwd_sel)
    if not (pwd_box and pwd_box.is_visible()):
        _click_commit(page)
        page.wait_for_timeout(2_000)

    pwd_box = page.wait_for_selector(pwd_sel, timeout=20_000, state="visible")
    pwd_box.fill(password)
    _click_commit(page)
    page.wait_for_timeout(2_500)

    # 2FA: nếu account bật OTP, ô one-time-password sẽ hiện ra.
    if otp_required(page):
        creds = load_credentials()
        otp = str(creds.get("otp") or creds.get("otp_code") or "").strip()
        if otp:
            try:
                page.fill('#otp_attempt, input[name="user[otp_attempt]"]', otp)
                _click_commit(page)
                page.wait_for_timeout(2_500)
            except PlaywrightError:
                pass
        if otp_required(page):
            raise SensorTowerError("CHALLENGE::2FA / OTP (tài khoản bật xác thực 2 lớp)")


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
                raise SensorTowerError(f"CHALLENGE::{challenge}")
            # Lỗi sai mật khẩu Devise thường hiện flash "Invalid".
            try:
                txt = (page.inner_text("body", timeout=1_500) or "").lower()
            except PlaywrightError:
                txt = ""
            if "invalid email or password" in txt or "mật khẩu không" in txt:
                raise SensorTowerError("Sai email hoặc mật khẩu (Sensor Tower trả 'Invalid email or password').")
    raise SensorTowerError("Hết thời gian chờ đăng nhập mà chưa vào được app.")


def dump_debug(page, tag: str) -> Path | None:
    try:
        DEBUG_DIR.mkdir(parents=True, exist_ok=True)
        stamp = time.strftime("%Y%m%dT%H%M%S")
        png = DEBUG_DIR / f"{stamp}_{tag}.png"
        page.screenshot(path=str(png), full_page=True, timeout=20_000)
        (DEBUG_DIR / f"{stamp}_{tag}.url.txt").write_text(page.url, encoding="utf-8")
        return png
    except PlaywrightError:
        return None


def save_state(context) -> None:
    STORAGE_STATE.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=str(STORAGE_STATE))


def run(args: argparse.Namespace) -> int:
    creds = load_credentials()
    login_url = creds.get("login_url") or DEFAULT_LOGIN_URL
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
        page = context.pages[0] if context.pages else context.new_page()
        page.set_default_navigation_timeout(NAV_TIMEOUT_MS)

        try:
            # 1) Session còn hạn?
            if is_authenticated(page):
                save_state(context)
                print("Sensor Tower: đã đăng nhập sẵn (session còn hạn).")
                return 0
            if args.check:
                print("Sensor Tower: CHƯA đăng nhập / session hết hạn.", file=sys.stderr)
                return 1

            # 2) Đăng nhập.
            page.goto(login_url, wait_until="domcontentloaded", timeout=NAV_TIMEOUT_MS)
            _settle(page, 3_000)

            if args.login:
                # Anh tự đăng nhập trong cửa sổ hiện ra. Em chỉ điền sẵn email cho tiện
                # (KHÔNG tự submit) rồi chờ tới khi vào được app để lưu phiên.
                try:
                    box = page.query_selector('input[name="user[email]"], #email, input[type="email"]')
                    if box and box.is_visible() and creds.get("email"):
                        box.fill(creds["email"])
                except (PlaywrightError, PlaywrightTimeoutError):
                    pass
                print(
                    "\n>>> Trình duyệt Sensor Tower đã mở. Anh đăng nhập trong cửa sổ đó giúp em.\n"
                    ">>> Đăng nhập xong, KHÔNG cần tắt — em tự phát hiện + lưu phiên rồi đóng.\n",
                    file=sys.stderr,
                )
                wait_for_login_success(page, LOGIN_WAIT_MS, raise_on_challenge=False)
            else:
                challenge = detect_challenge(page)
                if challenge:
                    dump_debug(page, "challenge_before")
                    raise SensorTowerError(f"CHALLENGE::{challenge}")
                fill_login_form(page, creds["email"], creds["password"])
                wait_for_login_success(page, 60_000)

            _settle(page, 4_000)
            save_state(context)
            print(f"Sensor Tower: đăng nhập THÀNH CÔNG. Đã lưu phiên vào {display(STATE_DIR)}.")
            return 0

        except SensorTowerError as exc:
            msg = str(exc)
            if msg.startswith("CHALLENGE::"):
                what = msg.split("::", 1)[1]
                dump_debug(page, "challenge")
                print(
                    f"Đăng nhập tự động bị chặn bởi: {what}.\n"
                    "→ Chạy 1 lần có giao diện để tự qua bước này:\n"
                    "    python scripts/sensortower_login.py --login",
                    file=sys.stderr,
                )
                return 2
            dump_debug(page, "error")
            print(f"Đăng nhập thất bại: {msg}", file=sys.stderr)
            return 1
        finally:
            context.close()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Đăng nhập Sensor Tower + lưu session (Playwright).")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--login", action="store_true", help="Mở trình duyệt để tự đăng nhập/qua captcha/2FA rồi lưu session.")
    g.add_argument("--check", action="store_true", help="Chỉ kiểm tra session còn hạn không (exit 0 = còn, 1 = hết).")
    p.add_argument("--headed", action="store_true", help="Tự đăng nhập nhưng hiện trình duyệt (debug).")
    return p.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except SensorTowerError as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(1)
