#!/usr/bin/env python3
"""Apple Ad Repository: mở ô 'Date Range', chụp danh sách lựa chọn, bấm từng lựa chọn và ghi tham số dateRange mà trang
gửi trong GraphQL `searchResults` (để biết giá trị hợp lệ: LAST_90_DAYS, ...).

Chạy:  python apple_repo_daterange.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "apple_repo_daterange"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if "graphql" in r.url:
                try:
                    t = r.text()
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"post": r.request.post_data, "body": t[:1500]})

        pg.on("response", on_resp)
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        pg.mouse.click(279, 307)
        pg.keyboard.type("Colora: Adult Coloring Book", delay=80)
        pg.wait_for_timeout(3000)
        pg.mouse.click(250, 372)
        pg.wait_for_timeout(6000)
        # mở Date Range
        pg.mouse.click(1170, 307)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / "1_daterange_open.png"))
        print("văn bản:", pg.inner_text("body")[:900].replace("\n", " | "))
        # lấy danh sách option (listbox / select)
        opts = pg.locator("[role='option'], option, li").all_inner_texts()
        print("option:", [o.strip() for o in opts if o.strip()][:30])
        (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
