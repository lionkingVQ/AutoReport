"""Duong thu hai (Playwright, khach) cho Etsy didiplums (HTTP bi captcha) va Pinterest didiplums; kem handle doi chung."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

CTRL = "zzzcoloractrl8f3a2"
T = [("etsy_didiplums", "https://www.etsy.com/shop/didiplums"), ("etsy_control", f"https://www.etsy.com/shop/{CTRL}"),
     ("pin_didiplums", "https://www.pinterest.com/didiplums/"), ("pin_control2", f"https://www.pinterest.com/{CTRL}b/")]
res = []
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, user_agent=W.UAS["chrome"], locale="en-US", timezone_id="UTC")
    for key, url in T:
        pg = ctx.new_page()
        rec = {"key": key, "url": url}
        try:
            pg.goto(url, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(5000)
            rec["final"] = pg.url
            rec["title"] = pg.title()
            rec["text_head"] = (pg.evaluate("document.body ? document.body.innerText : ''") or "")[:260].replace("\n", " | ")
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        res.append(rec)
        print(rec)
        pg.close()
    br.close()
(W.WEB / "pw_etsy_pinterest_didi.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
