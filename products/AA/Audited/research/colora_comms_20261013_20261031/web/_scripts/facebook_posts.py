"""Doc cac bai tren Facebook Page cong khai (khach, khong dang nhap): dong cua so dang nhap bang nut X, cuon, chup, trich text.
Chay: python -X utf8 -I facebook_posts.py <url> <ten-ngan> [so-lan-cuon]
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402
from PIL import Image  # noqa: E402

url, name = sys.argv[1], sys.argv[2]
scrolls = int(sys.argv[3]) if len(sys.argv) > 3 else 6
SHOTS = W.RAW / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
rec = {"url": url, "ts_utc": W.now_utc(), "events": []}
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 1000}, user_agent=W.UAS["chrome"], locale="en-US",
                         timezone_id="UTC")
    pg = ctx.new_page()
    pg.goto(url, wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(5000)
    # dong hop thoai dang nhap (nut X)
    for sel in ('div[role="dialog"] [aria-label="Close"]', '[aria-label="Close"]', 'div[role="dialog"] div[role="button"]:has(i)'):
        try:
            el = pg.locator(sel).first
            if el.count():
                el.click(timeout=3000)
                rec["events"].append(f"closed dialog via {sel}")
                break
        except Exception as e:  # noqa: BLE001
            rec["events"].append(f"close fail {sel}: {type(e).__name__}")
    pg.wait_for_timeout(1500)
    for i in range(scrolls):
        pg.mouse.wheel(0, 1400)
        pg.wait_for_timeout(1800)
        # dong lai neu hop thoai hien lai
        try:
            el = pg.locator('div[role="dialog"] [aria-label="Close"]').first
            if el.count():
                el.click(timeout=2000)
                rec["events"].append(f"re-closed dialog at scroll {i}")
        except Exception:
            pass
    pg.evaluate("window.scrollTo(0,0)")
    pg.wait_for_timeout(1200)
    txt = pg.evaluate("document.body ? document.body.innerText : ''")
    (W.PAGES / f"fb_{name}__pw.txt").write_text(txt, encoding="utf-8")
    rec["text_len"] = len(txt)
    # tat ca link bai viet
    hrefs = pg.evaluate("Array.from(document.querySelectorAll('a[href]')).map(a=>[a.href,(a.getAttribute('aria-label')||a.innerText||'').slice(0,80)])")
    posts = []
    for h, t in hrefs:
        if re.search(r"/(reel|videos|posts|photo|photos|permalink|watch|story)[/\?]", h) or "story_fbid" in h:
            posts.append([h.split("&__cft__")[0][:220], t])
    rec["post_links"] = posts[:60]
    full = SHOTS / f"fb_{name}_full.png"
    pg.screenshot(path=str(full), full_page=True)
    rec["final"] = pg.url
    br.close()
im = Image.open(full)
Wd, Hd = im.size
n = 0
for top in range(0, Hd, 1500):
    n += 1
    im.crop((0, top, Wd, min(Hd, top + 1500))).save(SHOTS / f"fb_{name}_{n}.png")
rec["slices"] = n
rec["size"] = im.size
(W.WEB / f"facebook_posts_{name}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in rec.items() if k != "post_links"}, ensure_ascii=False))
print("post links:", len(rec["post_links"]))
for p in rec["post_links"][:30]:
    print("  ", p)
print("--- text (first 3000 chars) ---")
print(txt[:3000])
