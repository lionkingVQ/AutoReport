#!/usr/bin/env python3
"""Mo Facebook de operator dang nhap va xuat cookie Netscape cho scraper.

Chay: python scripts/fb_login.py
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

import scrape_facebook_comments as facebook
from scrape_fb_korean_comments import load_cookies

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_COOKIES = ROOT / "config" / "fb_cookies.txt"
FACEBOOK_URL = "https://www.facebook.com/"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cookies", type=Path, default=DEFAULT_COOKIES,
                        help="File cookie Netscape can ghi. Mac dinh: config/fb_cookies.txt")
    parser.add_argument("--browser", type=Path,
                        help="Chrome/Edge executable; mac dinh dung resolver cua scraper")
    parser.add_argument("--timeout-seconds", type=int, default=600,
                        help="So giay cho dang nhap va 2FA. Mac dinh: 600")
    return parser.parse_args()


def is_facebook_cookie(cookie: dict[str, Any]) -> bool:
    return str(cookie.get("domain", "")).lstrip(".").casefold() == "facebook.com"


def has_logged_in_user(cookies: list[dict[str, Any]]) -> bool:
    return any(cookie.get("name") == "c_user" and is_facebook_cookie(cookie) for cookie in cookies)


def netscape_line(cookie: dict[str, Any]) -> str:
    """Serialize mot Playwright cookie thanh 7 cot Netscape ma load_cookies doc duoc."""
    domain = str(cookie["domain"])
    include_subdomains = "TRUE" if domain.startswith(".") else "FALSE"
    path = str(cookie.get("path") or "/")
    secure = "TRUE" if cookie.get("secure") else "FALSE"
    expires = cookie.get("expires", 0)
    try:
        expiry = str(max(0, int(float(expires))))
    except (TypeError, ValueError):
        expiry = "0"
    # Netscape format is tab-delimited: bo ky tu xuong dong de khong lam vo dong.
    value = str(cookie.get("value", "")).replace("\r", "").replace("\n", "")
    name = str(cookie["name"]).replace("\t", "")
    return "\t".join((domain, include_subdomains, path, secure, expiry, name, value))


def export_cookies(cookies: list[dict[str, Any]], path: Path) -> int:
    selected = [cookie for cookie in cookies if is_facebook_cookie(cookie)]
    if not has_logged_in_user(selected):
        raise ValueError("Khong co c_user .facebook.com de xuat.")
    path = path if path.is_absolute() else ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "# Netscape HTTP Cookie File\n" + "\n".join(netscape_line(cookie) for cookie in selected) + "\n"
    path.write_text(content, encoding="utf-8", newline="\n")
    # load_cookies them locale vao cuoi; phan cookie xuat phai duoc parser doc du so luong.
    loaded = load_cookies(path)
    if len(loaded) != len(selected) + 1 or not has_logged_in_user(loaded):
        raise RuntimeError("Verify format Netscape that bai: load_cookies khong doc lai dung cookie.")
    return len(selected)


def main() -> int:
    args = parse_args()
    if args.timeout_seconds < 1:
        raise SystemExit("--timeout-seconds phai >= 1")
    browser_path = facebook.find_chrome(args.browser)
    print("Cửa sổ trình duyệt vừa mở — vui lòng đăng nhập Facebook như bình thường (kể cả 2FA), rồi để yên cửa sổ. Hệ thống tự nhận khi đăng nhập xong.")
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=False, executable_path=str(browser_path),
                args=["--no-first-run", "--no-default-browser-check"])
            context = browser.new_context(locale="en-US")
            page = context.new_page()
            page.goto(FACEBOOK_URL, wait_until="domcontentloaded", timeout=60_000)
            deadline = time.monotonic() + args.timeout_seconds
            while time.monotonic() < deadline:
                cookies = context.cookies()
                if has_logged_in_user(cookies):
                    count = export_cookies(cookies, args.cookies)
                    print(f"Đã lưu {count} cookie Facebook vào {args.cookies}.")
                    context.close()
                    browser.close()
                    return 0
                page.wait_for_timeout(1_000)
            context.close()
            browser.close()
    except PlaywrightError as exc:
        print(f"Không thể mở hoặc theo dõi trình duyệt Facebook: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print("Hết thời gian chờ, chưa phát hiện đăng nhập. Không thay đổi file cookie.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
