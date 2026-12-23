#!/usr/bin/env python3
"""Apple Ad Repository: tìm 'Colora: Adult Coloring Book', bấm 'View Ad Details' của quảng cáo đầu tiên để lấy URL cố định (nếu có) và
chụp màn hình khung chi tiết (nhắm: ngày, vị trí, định dạng, tham số, nhắm mục tiêu)."""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "apple_repo_details"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(6000)
        pg.mouse.click(279, 307)
        pg.keyboard.type("Colora: Adult Coloring Book", delay=90)
        pg.wait_for_timeout(5000)
        pg.mouse.click(250, 372)
        pg.wait_for_timeout(9000)
        print("URL sau khi chọn:", pg.url)
        btns = pg.get_by_text("View Ad Details")
        print("số nút View Ad Details:", btns.count())
        if btns.count():
            btns.first.click(timeout=8000)
            pg.wait_for_timeout(6000)
            print("URL sau khi mở chi tiết:", pg.url)
            pg.screenshot(path=str(OUT / "details.png"))
            txt = pg.inner_text("body")
            (OUT / "details_text.txt").write_text(txt, encoding="utf-8")
            print(txt[:1800].replace("\n", " | "))
        br.close()


if __name__ == "__main__":
    main()
