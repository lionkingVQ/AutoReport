import sys, json, re, pathlib, time
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
RAW = pathlib.Path("../_raw")
want = {}
for fn in ["tt/tt_videos.jsonl", "tt/tt_videos2.jsonl"]:
    for l in open(RAW / fn, encoding="utf-8"):
        try: r = json.loads(l)
        except Exception: continue
        if r.get("author") in ("vrozix", "cedesugc", "valstechtalk", "happydownloads", "reddnea", "p1rc3y") and r.get("url"):
            want.setdefault(r["author"], r)
from playwright.sync_api import sync_playwright
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
PAT = re.compile(r"promotional content|paid partnership|sponsored|branded content|advertis|\bAd\b|Ad ·", re.I)
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True); ctx = b.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
    for a, r in want.items():
        page = ctx.new_page()
        try:
            page.goto(r["url"], wait_until="domcontentloaded", timeout=45000); page.wait_for_timeout(5000)
            txt = page.evaluate("() => document.body.innerText")
            hits = sorted(set(m.group(0) for m in PAT.finditer(txt)))
            print(a, "isAd=", r.get("isAd"), "| visible-label hits:", hits[:6], "| text len", len(txt), "| head:", txt[:120].replace("\n", " | "), flush=True)
        except Exception as e:
            print(a, "ERR", str(e)[:100], flush=True)
        page.close(); time.sleep(1)
    for h in ["colorfyjr", "didiplums"]:
        page = ctx.new_page()
        try:
            page.goto(f"https://www.tiktok.com/@{h}", wait_until="domcontentloaded", timeout=45000); page.wait_for_timeout(4500)
            c = page.content(); m = re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', c, re.S)
            d = json.loads(m.group(1)) if m else {}
            ui = (((d.get("__DEFAULT_SCOPE__") or {}).get("webapp.user-detail") or {}).get("userInfo")) or {}
            u = ui.get("user") or {}
            print("PROFILE", h, ui.get("stats"), "| verified", u.get("verified"), "| created", u.get("createTime"), "| bio", (u.get("signature") or "")[:120].replace("\n", " "), "| link", (u.get("bioLink") or {}).get("link"), flush=True)
        except Exception as e:
            print("PROFILE", h, "ERR", str(e)[:100], flush=True)
        page.close(); time.sleep(1)
    b.close()
