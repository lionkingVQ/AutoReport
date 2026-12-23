#!/usr/bin/env python3
"""X Ads Repository: chọn nhà quảng cáo @getcolora (id khớp từ user-search), mở bảng chọn ngày, thử 'Create report' và ghi XHR +
ảnh màn hình để biết kho có quảng cáo của tài khoản này ở nước đã chọn hay không.

Chạy:  python x_repo_report.py <handle> <nhãn>
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def main():
    handle, label = sys.argv[1], sys.argv[2]
    out = HERE.parent / "_raw" / f"x_repo_report_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and ("ads.x.com" in r.url or "twitter.com" in r.url):
                try:
                    t = r.text()[:1500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:300],
                            "post": (r.request.post_data or "")[:400], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        box = pg.get_by_placeholder(re.compile(r"Search for advertiser", re.I)).first
        box.click()
        box.type(handle, delay=80)
        pg.wait_for_timeout(4000)
        pg.get_by_text(f"@{handle}", exact=False).first.click(timeout=6000)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "1_selected.png"))
        # mở ô ngày
        pg.get_by_text(re.compile(r"^\s*Today\s*$")).first.click(timeout=6000)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "2_date_open.png"))
        print("sau khi mở ô ngày:", pg.inner_text("body")[:900].replace("\n", " | "))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
