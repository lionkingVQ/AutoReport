import json, re, sys, urllib.parse
from playwright.sync_api import sync_playwright
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
def url(region, name, ad_status=0, start=1791013331202, end=1793691731204):
    return (f"https://library.tiktok.com/ads?region={region}&start_time={start}&end_time={end}&adv_name={urllib.parse.quote(name)}"
            f"&adv_biz_ids=&query_type=1&sort_type=create_time,desc&ad_type=0&ad_status={ad_status}&ages=all&ad_reach=all&gender=ALL")
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
    ctx = br.new_context(viewport={"width":1400,"height":1500}, locale="en-US", user_agent=UA)
    pg = ctx.new_page()
    seen = []
    def on_resp(r):
        if "/api/v1/search" in r.url:
            try: t = r.text()
            except Exception as e: t = f"<<{e}>>"
            seen.append((r.status, r.url.split('/api/v1/')[-1][:90], t[:400].encode('ascii','replace').decode()))
    pg.on("response", on_resp)
    for reg in ["all", "DE,FR", "ALL"]:
        seen.clear()
        pg.goto(url(reg, "Duolingo"), wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(9000)
        print("==", reg)
        for s in seen: print("  ", s)
    br.close()
