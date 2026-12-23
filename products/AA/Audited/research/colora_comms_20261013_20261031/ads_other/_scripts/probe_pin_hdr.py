import json, re, urllib.parse
from playwright.sync_api import sync_playwright
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = br.new_context(viewport={"width":1400,"height":1700}, locale="en-US", user_agent=UA)
    pg = ctx.new_page()
    def on_req(r):
        if "ads_repository" in urllib.parse.unquote(r.url):
            h = {k:(v if k.lower() not in ("cookie",) else "<cookie>") for k,v in r.headers.items()}
            print("REQ", r.method, urllib.parse.unquote(r.url)[:260]); print(json.dumps(h, indent=0)[:1500]); print('RAW URL:', r.url[:500])
    pg.on("request", on_req)
    pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(9000)
    br.close()
