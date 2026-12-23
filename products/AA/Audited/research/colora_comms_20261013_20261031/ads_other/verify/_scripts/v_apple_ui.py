#!/usr/bin/env python3
"""VERIFY ads_other — Apple Ad Repository (giao diện): (1) mở THẲNG URL chi tiết quảng cáo ghi ở ads-01 (…/ad-repository-ads/<adId>) xem trang có hiển thị thật không;
(2) từ danh sách (gõ 'Colora', chọn gợi ý, 90 ngày) bấm 'View Ad Details' của thẻ đầu để biết URL chi tiết đúng; (3) chụp màn hình các trang (T1).
Đầu ra: ảnh ở media/ads_other/verify/apple_ui_*.png + ../_raw/apple_ui/*.txt + in tóm tắt."""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "apple_ui"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
AD1 = "12a596b25d202353aded7dca12dc2f72"


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.on("response", lambda r: log.append((r.status, r.url[:140], (r.request.post_data or "")[:160])) if ("graphql" in r.url or "/api/" in r.url) else None)
        # (1) URL trực tiếp
        u = f"https://adrepository.apple.com/ad-repository-ads/{AD1}"
        resp = pg.goto(u, wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(9000)
        txt = pg.inner_text("body")
        (RAW / "direct_ad1_text.txt").write_text(txt, encoding="utf-8")
        pg.screenshot(path=str(MEDIA / "apple_ui_direct_ad1.png"), full_page=True)
        print("(1) URL trực tiếp:", u, "->", pg.url, "HTTP", resp.status if resp else None, "| độ dài chữ", len(txt))
        print("    chữ:", txt[:600].replace("\n", " | "))
        # (2) từ danh sách
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        box = pg.locator("input").first
        box.click()
        pg.keyboard.type("Colora", delay=180)
        pg.wait_for_timeout(5000)
        pg.screenshot(path=str(MEDIA / "apple_ui_typed.png"))
        opt = pg.get_by_text(re.compile(r"Colora: Adult Coloring Book"))
        print("    graphql thấy khi gõ:", [e for e in log if "graphql" in e[1]][-3:])
        print("(2) gợi ý khớp:", opt.count())
        if opt.count():
            opt.first.click()
            pg.wait_for_timeout(9000)
            pg.screenshot(path=str(MEDIA / "apple_ui_list.png"), full_page=True)
            body = pg.inner_text("body")
            print("    dòng 'Showing':", re.findall(r"Showing[^\n]+", body))
            btns = pg.get_by_text("View Ad Details")
            print("    số nút View Ad Details:", btns.count())
            if btns.count():
                btns.first.click()
                pg.wait_for_timeout(9000)
                print("    URL sau khi bấm:", pg.url)
                t2 = pg.inner_text("body")
                (RAW / "details_after_click.txt").write_text(t2, encoding="utf-8")
                pg.screenshot(path=str(MEDIA / "apple_ui_details.png"), full_page=True)
                print("    chữ trang chi tiết:", t2[:900].replace("\n", " | "))
        (RAW / "net_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log[-12:]:
            print("   net:", e)
        br.close()


if __name__ == "__main__":
    main()
