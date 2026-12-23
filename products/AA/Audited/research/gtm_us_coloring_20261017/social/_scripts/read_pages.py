import sys, re, time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
URLS = ["https://support.calm.com/hc/en-us/articles/360000077354-Affiliate-Program", "https://finchcare.com/guardians", "https://www.lakecoloring.com/faq/", "https://x.com/recolor_app"]
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True); ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    for u in URLS:
        page = ctx.new_page()
        try:
            page.goto(u, wait_until="domcontentloaded", timeout=45000); page.wait_for_timeout(5000)
            t = page.evaluate("() => document.body.innerText")
            t2 = re.sub(r"\s+", " ", t)
            print("###", u, "| len", len(t2), flush=True)
            if "faq" in u:
                for m in re.finditer(r"(promo|discount|code|affiliate|ambassador|creator|influencer|partner|giveaway|student|gift)", t2, re.I):
                    s = max(0, m.start() - 60); print("   ..." + t2[s:m.end() + 100] + "...")
                    break
                print("   head:", t2[:300])
            else:
                print(t2[:1500])
        except Exception as e:
            print("###", u, "ERR", str(e)[:120], flush=True)
        page.close(); time.sleep(1)
    b.close()
