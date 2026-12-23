"""Kiem tra web app getcolora.com/app co cho khach xem /app/u/colora, /app/challenges, /app/feed khong (hay chuyen sang dang nhap)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W
from playwright.sync_api import sync_playwright
res = []
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, user_agent=W.UAS["chrome"], locale="en-US", timezone_id="UTC")
    for u in ["https://getcolora.com/app/u/colora", "https://getcolora.com/app/challenges", "https://getcolora.com/app/feed"]:
        pg = ctx.new_page()
        rec = {"url": u}
        try:
            pg.goto(u, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(5000)
            rec["final"] = pg.url
            rec["title"] = pg.title()
            rec["text_head"] = (pg.evaluate("document.body ? document.body.innerText : ''") or "")[:300].replace("\n", " | ")
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        res.append(rec)
        print(rec)
        pg.close()
    br.close()
(W.WEB / "webapp_gate.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
