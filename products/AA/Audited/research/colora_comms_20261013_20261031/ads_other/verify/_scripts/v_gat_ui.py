#!/usr/bin/env python3
"""VERIFY ads_other — Google Ads Transparency Center, ĐƯỜNG GIAO DIỆN (khác RPC của agent thu thập): mở URL theo miền (?domain=...) và gõ 'Colora' vào ô tìm,
chụp màn hình để TỰ MỞ XEM (T1); kèm đối chứng domain calm.com. Đầu ra: ảnh ở media/ads_other/verify/gat_ui_*.png + chữ ở ../_raw/gat/ui_*.txt."""
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "gat"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
URLS = [
    ("domain_getcolora", "https://adstransparency.google.com/?region=anywhere&domain=getcolora.com&hl=en"),
    ("domain_calm_control", "https://adstransparency.google.com/?region=anywhere&domain=calm.com&hl=en"),
]


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1300}, locale="en-US", user_agent=UA)
        for tag, u in URLS:
            pg = ctx.new_page()
            try:
                pg.goto(u, wait_until="domcontentloaded", timeout=90000)
                pg.wait_for_timeout(9000)
                txt = pg.inner_text("body")
                (RAW / f"ui_{tag}.txt").write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(MEDIA / f"gat_ui_{tag}.png"))
                print(f"== {tag}: URL cuối {pg.url}")
                print("   chữ:", re.sub(r"\s+", " ", txt)[:500])
            except Exception as e:  # noqa: BLE001
                print("lỗi", tag, str(e)[:200])
            finally:
                pg.close()
        # gõ 'Colora' vào ô tìm
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        try:
            box = pg.locator("input[type=text], input[type=search], input").first
            box.click()
            pg.keyboard.type("Colora", delay=150)
            pg.wait_for_timeout(5000)
            pg.screenshot(path=str(MEDIA / "gat_ui_typed_colora.png"))
            txt = pg.inner_text("body")
            (RAW / "ui_typed_colora.txt").write_text(txt, encoding="utf-8")
            print("== typed 'Colora':", re.sub(r"\s+", " ", txt)[:700])
        except Exception as e:  # noqa: BLE001
            print("lỗi typed", str(e)[:200])
        br.close()


if __name__ == "__main__":
    main()
