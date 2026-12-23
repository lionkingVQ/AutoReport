#!/usr/bin/env python3
"""Thăm dò TikTok Creative Center Top Ads: in URL đầy đủ của lệnh /top_ads/v2/list mà chính trang gửi (có/không từ khoá),
số quảng cáo trả về, và chụp màn hình trang để XEM. Mục tiêu: hiểu vì sao đối chứng 'finch'/'duolingo' trả 0."""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "tt_topads_probe"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

def main():
    region = sys.argv[1] if len(sys.argv) > 1 else "US"
    period = sys.argv[2] if len(sys.argv) > 2 else "30"
    kw = sys.argv[3] if len(sys.argv) > 3 else ""
    log = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        def on(r):
            if "creative_radar_api" in r.url or "top_ads" in r.url:
                try: body = r.text()[:1500]
                except Exception as e: body = f"<<{e}>>"
                log.append({"status": r.status, "url": r.url, "body": body})
        pg.on("response", on)
        try:
            pg.goto(f"https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en?period={period}&region={region}",
                    wait_until="domcontentloaded", timeout=60000)
        except Exception as e:
            print("goto lỗi:", str(e)[:200])
        pg.wait_for_timeout(9000)
        pg.screenshot(path=str(OUT / f"1_load_{region}_{period}.png"))
        if kw:
            try:
                pg.mouse.click(1014, 406)
            except Exception: pass
            inp = pg.locator("input").first
            inp.fill(kw); inp.press("Enter")
            pg.wait_for_timeout(9000)
            pg.screenshot(path=str(OUT / f"2_kw_{region}_{period}_{re.sub(r'[^A-Za-z0-9]+','_',kw)}.png"))
        for e in log:
            n = None
            try:
                j = json.loads(e["body"] if len(e["body"]) < 1500 else "{}")
            except Exception: j = {}
            print(e["status"], e["url"][:400])
        (OUT / f"log_{region}_{period}_{re.sub(r'[^A-Za-z0-9]+','_',kw)}.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()

if __name__ == "__main__":
    main()
