#!/usr/bin/env python3
"""X Ads Repository (https://ads.x.com/ads-repository): gõ tên nhà quảng cáo vào ô 'Search for advertiser', ghi XHR gợi ý
(+ danh sách gợi ý hiện ra) và chụp màn hình; thử cả 'Colora', 'Ume Labs', 'AF10'. Nếu có gợi ý khớp thì ghi lại.

Chạy:  python x_repo_search.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "x_repo"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
QUERIES = ["Colora", "Ume Labs", "AF10", "Duolingo"]


def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_resp(r):
            if r.request.resource_type in ("xhr", "fetch") and ("ads.x.com" in r.url or "twitter.com" in r.url):
                try:
                    t = r.text()[:2500]
                except Exception as e:  # noqa: BLE001
                    t = f"<<{e}>>"
                log.append({"status": r.status, "method": r.request.method, "url": r.url[:300],
                            "post": (r.request.post_data or "")[:300], "body": t})

        pg.on("response", on_resp)
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        box = pg.get_by_placeholder(re.compile(r"Search for advertiser", re.I)).first
        for q in QUERIES:
            n0 = len(log)
            box.click()
            box.fill("")
            box.type(q, delay=80)
            pg.wait_for_timeout(4500)
            pg.screenshot(path=str(OUT / f"typed_{re.sub(r'[^A-Za-z0-9]+', '_', q)}.png"))
            body = pg.inner_text("body")
            print(f"[{q!r}] văn bản trang (sau ô tìm):", body[body.find('Search ads'):][:400].replace("\n", " | "))
            for e in log[n0:]:
                print("   XHR", e["status"], e["method"], e["url"][:160], "| post:", e["post"][:120], "| =>", e["body"][:200].replace("\n", " ").encode("ascii", "replace").decode())
        (OUT / "search_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
