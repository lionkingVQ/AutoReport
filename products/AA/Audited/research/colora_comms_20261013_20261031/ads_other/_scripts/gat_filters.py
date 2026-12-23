#!/usr/bin/env python3
"""Google Ads Transparency Center: (1) mở trang nhà quảng cáo đối chứng (Calm) bằng tiếng Anh, mở lần lượt ba bộ lọc
(thời gian / nền tảng / định dạng) và chụp danh sách lựa chọn để biết thư viện có lọc theo 'loại chiến dịch' (UAC) hay không;
(2) mở trang FAQ chính thức và lưu văn bản (phạm vi, thời gian lưu, quảng cáo bị loại).

Chạy:  python gat_filters.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "gat_filters"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/advertiser/AR01072264905005989889?region=anywhere&hl=en",
                wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(OUT / "0_advertiser.png"))
        for name, pat in (("time", r"Any time|All time"), ("platform", r"All platforms"), ("format", r"All formats")):
            try:
                pg.get_by_text(re.compile(rf"^\s*({pat})\s*$")).first.click(timeout=6000)
                pg.wait_for_timeout(1500)
                pg.screenshot(path=str(OUT / f"1_{name}_open.png"))
                opts = pg.locator("[role='option'], [role='menuitem'], [role='menuitemradio'], [role='menuitemcheckbox'], li").all_inner_texts()
                print(f"[{name}] lựa chọn:", [o.strip().replace("\n", " ") for o in opts if o.strip()][:30])
                pg.keyboard.press("Escape")
                pg.wait_for_timeout(500)
            except Exception as e:  # noqa: BLE001
                print(f"[{name}] không mở được:", str(e)[:160])
        # FAQ
        pg.goto("https://adstransparency.google.com/faq?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(7000)
        pg.screenshot(path=str(OUT / "2_faq.png"), full_page=True)
        txt = pg.inner_text("body")
        (OUT / "faq_text.txt").write_text(txt, encoding="utf-8")
        print("FAQ độ dài văn bản:", len(txt))
        print(txt[:3500])
        br.close()


if __name__ == "__main__":
    main()
