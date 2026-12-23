#!/usr/bin/env python3
"""Apple Ad Repository: chọn chỉ 'Country or Region' = Netherlands (không chọn app), ghi lại GraphQL searchResults mà trang gửi
(để biết kiểu truy vấn theo nước) và lấy trang 1 làm ĐỐI CHỨNG độ mới của kho (max lastImpressionDate so với dataEndDate)."""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "apple_repo_country"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

def main():
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        def on(r):
            if "graphql" in r.url:
                try: t = r.text()
                except Exception as e: t = f"<<{e}>>"
                log.append({"status": r.status, "post": r.request.post_data, "body": t})
        pg.on("response", on)
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(6000)
        pg.mouse.click(769, 307)   # Country or Region
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(OUT / "1_country_open.png"))
        loc = pg.get_by_text(re.compile(r"^\s*Netherlands\s*$"))
        print("dòng Netherlands:", loc.count())
        if loc.count():
            loc.first.click(timeout=5000)
        pg.wait_for_timeout(800)
        pg.get_by_text(re.compile(r"^\s*Apply\s*$")).first.click(timeout=5000)
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(OUT / "2_nl.png"))
        for e in log:
            post = e["post"] or ""
            if "searchResults" in post:
                print("POST:", json.loads(post)["query"][:300].replace("\n"," "))
                j = json.loads(e["body"])
                sr = (j.get("data") or {}).get("searchResults")
                if sr:
                    ads = sr["data"]
                    print("  meta:", sr["dataStartDate"], sr["dataEndDate"], sr["pagination"])
                    last = sorted(a["lastImpressionDate"][:10] for a in ads) or ["-"]
                    print("  trang 1:", len(ads), "quảng cáo; last impression min/max:", last[0], last[-1])
                    print("  mẫu:", [(a["appName"][:28], a["lastImpressionDate"][:10]) for a in ads[:6]])
        (OUT / "log.json").write_text(json.dumps(log, ensure_ascii=False)[:2000000], encoding="utf-8")
        br.close()
if __name__ == "__main__":
    main()
