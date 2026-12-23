#!/usr/bin/env python3
"""Kiem chung doc lap (Reddit, trang song khong dang nhap): (1) ho so u/didiplums + tab bai/binh luan -> ngay hoat dong gan nhat;
(2) su ton tai cua subreddit mang ten Colora / Didi Plums. Chi in ngay + noi dung tom tat, khong luu ten nguoi dung khac."""
from __future__ import annotations

import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
TARGETS = [
    "https://www.reddit.com/user/didiplums/",
    "https://www.reddit.com/user/didiplums/submitted/",
    "https://www.reddit.com/user/didiplums/comments/",
    "https://www.reddit.com/r/Colora/",
    "https://www.reddit.com/r/colora_app/",
    "https://www.reddit.com/r/getcolora/",
    "https://www.reddit.com/r/ColoraApp/",
    "https://www.reddit.com/r/DidiPlums/",
    "https://www.reddit.com/r/didiplums/",
    "https://www.reddit.com/r/DidiPlumsColoring/",
]


def main() -> None:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(user_agent=UA, timezone_id="UTC", locale="en-US", viewport={"width": 1280, "height": 1800})
        for u in TARGETS:
            pg = ctx.new_page()
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=60000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                st = f"EXC {type(e).__name__}"
            time.sleep(4)
            txt = ""
            try:
                txt = pg.inner_text("body")
            except Exception:  # noqa: BLE001
                pass
            times = []
            try:
                times = pg.evaluate("() => Array.from(document.querySelectorAll('time, shreddit-post, shreddit-comment')).slice(0, 12).map(e => e.getAttribute('datetime') || e.getAttribute('created-timestamp') || '')")
            except Exception:  # noqa: BLE001
                pass
            title = pg.title()
            flat = re.sub(r"\s+", " ", txt)[:300]
            print(f"{u} -> status={st} title={title!r} final={pg.url[:80]}")
            print(f"    times={[t for t in times if t][:8]}")
            print(f"    text={flat}")
            pg.close()
            time.sleep(2)
        b.close()


if __name__ == "__main__":
    main()
