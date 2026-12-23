#!/usr/bin/env python3
"""Pinterest Ads Repository (https://ads.pinterest.com/ads-repository/, DSA, 12 tháng gần nhất, EU/EEA...): lái giao diện —
gõ vào ô 'Advertiser name', ghi XHR gợi ý/tìm kiếm, chụp màn hình; ghi danh sách tuỳ chọn Country.

Chạy:  python pinterest_repo_ui.py "<tên>" <nhãn>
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
    q, label = sys.argv[1], sys.argv[2]
    out = HERE.parent / "_raw" / f"pinterest_repo_{re.sub(r'[^\w-]+', '_', label)}"
    out.mkdir(parents=True, exist_ok=True)
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and "pinterest" in r.url:
                try:
                    t = r.text()[:2500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:400],
                            "post": (r.request.post_data or "")[:400], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        txt0 = pg.inner_text("body")
        (out / "text_initial.txt").write_text(txt0, encoding="utf-8")
        # ô Advertiser name
        box = pg.get_by_placeholder(re.compile(r"Search by advertiser", re.I)).first
        box.click(timeout=8000)
        box.type(q, delay=90)
        pg.wait_for_timeout(5000)
        pg.screenshot(path=str(out / "typed.png"))
        print("sau khi gõ:", pg.inner_text("body")[:700].replace("\n", " | "))
        (out / "log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        for e in log:
            print(e["status"], e["method"], e["url"][:220], "| post:", e["post"][:160])
            print("    =>", e["body"][:260].replace("\n", " ").encode("ascii", "replace").decode())
        br.close()


if __name__ == "__main__":
    main()
