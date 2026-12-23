import json, re, sys
from playwright.sync_api import sync_playwright
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = ("https://library.tiktok.com/ads?region=DE&start_time=1791013331202&end_time=1793691731204&adv_name=Duolingo"
       "&adv_biz_ids=&query_type=1&sort_type=create_time,desc&ad_type=0&ad_status=0&ages=all&ad_reach=all&gender=ALL")
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = br.new_context(viewport={"width":1400,"height":1500}, locale="en-US", user_agent=UA)
    pg = ctx.new_page()
    def on_req(r):
        if "/api/v1/search" in r.url:
            h = dict(r.headers)
            h = {k:(v if k.lower() not in ("cookie",) else "<cookie len %d>"%len(v)) for k,v in h.items()}
            print("REQ", r.method, r.url[-90:]); print(json.dumps(h, indent=1)); print("POST:", (r.post_data or "")[:300])
    def on_resp(r):
        if "/api/v1/search" in r.url:
            print("RESP", r.status, r.text()[:600].encode('ascii','replace').decode())
    pg.on("request", on_req); pg.on("response", on_resp)
    pg.goto(URL, wait_until="domcontentloaded", timeout=90000)
    pg.wait_for_timeout(10000)
    br.close()
