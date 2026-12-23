#!/usr/bin/env python3
"""Pinterest Ads Repository: chọn nhà quảng cáo 'colora' từ gợi ý, bấm Search, ghi lại XHR tìm kiếm quảng cáo
(/ads/v4/ads_repository/...) + chụp màn hình kết quả. Dùng để xem 'colora' có phải app Colora hay không.

Chạy:  python pinterest_repo_search.py "<tên gợi ý chính xác>" <nhãn> [country_label]
"""
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    name, label = sys.argv[1], sys.argv[2]
    out = HERE.parent / "_raw" / f"pinterest_search_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1900}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and "ads_repository" in urllib.parse.unquote(r.url):
                try:
                    t = r.text()
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": urllib.parse.unquote(r.url)[:700], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        box = pg.get_by_placeholder(re.compile(r"Search by advertiser", re.I)).first
        box.click(timeout=8000)
        box.type(name, delay=90)
        pg.wait_for_timeout(4000)
        # bấm đúng dòng gợi ý (khớp chính xác tên)
        opt = pg.get_by_text(name, exact=True)
        print("dòng gợi ý khớp:", opt.count())
        if opt.count():
            opt.first.click(timeout=5000)
            pg.wait_for_timeout(1500)
        pg.get_by_role("button", name=re.compile(r"^\s*Search\s*$")).first.click(timeout=6000)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(out / "result.png"), full_page=False)
        txt = pg.inner_text("body")
        (out / "text.txt").write_text(txt, encoding="utf-8")
        print(txt[:1800].replace("\n", " | "))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["method"], e["url"][:600])
            print("    =>", e["body"][:500].replace("\n", " ").encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
