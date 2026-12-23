#!/usr/bin/env python3
"""Regression test cho classify_console_url — chống tái phát lỗi dương tính giả.

Lỗi gốc (23/06/2026): `/console/about/` (trang marketing logged-out) thỏa điều kiện
check cũ ("play.google.com/console" in url) nên bị coi là đã đăng nhập → login tự báo
thành công trước khi operator kịp đăng nhập, phiên rỗng. Test này khoá lại hành vi đúng.

Chạy: python scripts/play_console_url_classify_test.py  (stdlib-only, không cần pytest)
"""

from __future__ import annotations

import sys

from play_console_brave_session import classify_console_url, is_authenticated_console

CASES = [
    # (url, expected_classify)
    ("https://play.google.com/console/about/", "logged_out"),
    ("https://play.google.com/console/about", "logged_out"),
    ("https://accounts.google.com/v3/signin/identifier?continue=...", "login"),
    ("https://accounts.google.com/ServiceLogin?passive=...", "login"),
    ("https://www.google.com/", "unknown"),
    ("https://play.google.com/store/apps", "unknown"),
    ("https://play.google.com/console/u/0/developers/1234567890123456789/app-list", "authenticated"),
    ("https://play.google.com/console/u/0/developers", "authenticated"),
    ("https://play.google.com/console/u/1/developers/123/app/456/acquisition/store-listing-performance", "authenticated"),
    ("https://play.google.com/console/developers/123/app/456/statistics", "authenticated"),
]

AUTH_TRUE = [c[0] for c in CASES if c[1] == "authenticated"]
AUTH_FALSE = [c[0] for c in CASES if c[1] != "authenticated"]


def main() -> int:
    failures: list[str] = []
    for url, expected in CASES:
        got = classify_console_url(url)
        if got != expected:
            failures.append(f"classify_console_url({url!r}) = {got!r}, mong đợi {expected!r}")

    for url in AUTH_TRUE:
        if not is_authenticated_console(url):
            failures.append(f"is_authenticated_console({url!r}) phải True")
    for url in AUTH_FALSE:
        if is_authenticated_console(url):
            failures.append(f"is_authenticated_console({url!r}) phải False (đặc biệt /console/about)")

    if failures:
        print("FAIL:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"OK: {len(CASES)} case classify + {len(AUTH_TRUE) + len(AUTH_FALSE)} case is_authenticated_console đều pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
