#!/usr/bin/env python3
"""Thử gợi ý nhà quảng cáo (typeahead) của Ad Library: gõ vào ô "Search by keyword or advertiser" và bắt phản hồi GraphQL.

  python typeahead_probe.py "Colora" ["Ume Labs" ...]
Lưu: raw/typeahead_<slug>.json (các phản hồi GraphQL bắt được) + ảnh chụp hộp gợi ý. Không đăng nhập.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collect_adlib import UA, wait_ready  # noqa: E402
import adlib_parse  # noqa: E402

RAW = adlib_parse.RAW

SELECTORS = [
    'input[type="search"]', 'input[placeholder*="Search by keyword"]', 'input[aria-label*="Search"]',
    'input[role="combobox"]', 'input[type="text"]',
]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:30]


def main():
    queries = sys.argv[1:]
    from playwright.sync_api import sync_playwright
    url = "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=US&media_type=all"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        page = ctx.new_page()
        caught = []

        def on_response(r):
            try:
                if "/api/graphql" in r.url and r.request.method == "POST":
                    post = urllib.parse.parse_qs(r.request.post_data or "")
                    nm = (post.get("fb_api_req_friendly_name") or [""])[0]
                    caught.append({"name": nm, "vars": (post.get("variables") or [""])[0][:600], "text": r.text()})
            except Exception:
                pass

        page.on("response", on_response)
        page.goto(url, wait_until="domcontentloaded", timeout=70000)
        wait_ready(page, 60000)
        page.wait_for_timeout(4000)
        inp = None
        for sel in SELECTORS:
            loc = page.locator(sel)
            n = loc.count()
            print("selector", sel, "->", n, flush=True)
            if n:
                for i in range(n):
                    try:
                        if loc.nth(i).is_visible():
                            inp = loc.nth(i)
                            break
                    except Exception:
                        pass
            if inp:
                break
        if not inp:
            print("KHÔNG tìm thấy ô nhập")
            page.screenshot(path=str(RAW / "typeahead_nobox.png"))
            ctx.close(); browser.close()
            return
        for q in queries:
            caught.clear()
            inp.click(timeout=8000)
            inp.fill("")
            page.keyboard.type(q, delay=120)
            page.wait_for_timeout(4500)
            page.screenshot(path=str(RAW / f"typeahead_{slug(q)}.png"))
            (RAW / f"typeahead_{slug(q)}.json").write_text(json.dumps(caught, ensure_ascii=False), encoding="utf-8")
            print(q, "-> GraphQL bắt được:", [(c["name"], len(c["text"])) for c in caught], flush=True)
        ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
