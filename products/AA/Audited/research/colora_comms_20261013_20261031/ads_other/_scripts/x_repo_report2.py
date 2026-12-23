#!/usr/bin/env python3
"""X Ads Repository: chọn @getcolora, đặt khoảng ngày 'This year' (01/01–03/11/2026), mở ô quốc gia để xem có chọn nhiều nước / 'all' không,
chọn thêm nước nếu được, rồi đọc dòng kết quả ('No ads found...' hay danh sách). Chụp màn hình từng bước.

Chạy:  python x_repo_report2.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "x_repo_report2"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and ("ads.x.com" in r.url or "twitter.com" in r.url):
                try:
                    t = r.text()[:600]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:200], "post": (r.request.post_data or "")[:300], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        box = pg.get_by_placeholder(re.compile(r"Search for advertiser", re.I)).first
        box.click()
        box.type("getcolora", delay=80)
        pg.wait_for_timeout(4000)
        pg.get_by_text("@getcolora", exact=False).first.click(timeout=6000)
        pg.wait_for_timeout(2500)
        # đặt ngày
        pg.get_by_text(re.compile(r"^\s*Today\s*$")).first.click(timeout=6000)
        pg.wait_for_timeout(800)
        pg.get_by_text(re.compile(r"^\s*This year\s*$")).first.click(timeout=6000)
        pg.wait_for_timeout(4000)
        pg.screenshot(path=str(OUT / "1_this_year.png"))
        body = pg.inner_text("body")
        i = body.find("Search ads")
        print("sau 'This year' (France):", body[i:i + 700].replace("\n", " | "))
        # mở ô quốc gia
        pg.mouse.click(665, 389)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / "2_country_open.png"))
        body = pg.inner_text("body")
        print("ô quốc gia:", body[body.find("Search ads"):][:900].replace("\n", " | "))
        (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log[-6:]:
            print(e["status"], e["method"], e["url"][:120], "| post:", e["post"][:140], "=>", e["body"][:150].replace("\n", " ").encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
