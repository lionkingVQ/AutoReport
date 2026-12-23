#!/usr/bin/env python3
"""TikTok Commercial Content Library: mở thẳng URL kết quả (đã có tham số), bấm 'Filters', chụp bảng bộ lọc để biết
ý nghĩa ad_status / ad_type / ad_reach / ages; đồng thời đọc tooltip của ô 'Advertiser name or keyword' và trang FAQ.

Chạy:  python ttccl_filters.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "ttccl_filters"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = ("https://library.tiktok.com/ads?region=DE&start_time=1791013331202&end_time=1793691731204&adv_name=Colora"
       "&adv_biz_ids=&query_type=1&sort_type=create_time,desc&ad_type=0&ad_status=1&ages=all&ad_reach=all&gender=ALL")


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        try:
            pg.goto(URL, wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(8000)
        pg.get_by_text(re.compile(r"^\s*Filters\s*$")).first.click(timeout=8000)
        pg.wait_for_timeout(2000)
        pg.screenshot(path=str(OUT / "filters_open.png"))
        (OUT / "filters_text.txt").write_text(pg.inner_text("body"), encoding="utf-8")
        # tooltip dấu (i) cạnh 'Advertiser name or keyword'
        try:
            pg.mouse.move(1016, 394)
            pg.wait_for_timeout(1500)
            pg.screenshot(path=str(OUT / "tooltip.png"))
        except Exception as e:  # noqa: BLE001
            print("tooltip lỗi:", e)
        br.close()
    print("xong", OUT)


if __name__ == "__main__":
    main()
