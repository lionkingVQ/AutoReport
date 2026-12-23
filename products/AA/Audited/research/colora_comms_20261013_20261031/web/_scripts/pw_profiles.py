"""Mo ho so cong khai bang Playwright (khach) cho cac ung vien kenh cua Colora + ho so DOI CHUNG, chup anh, in text.
Chay: python -X utf8 -I pw_profiles.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

CTRL = "zzzcoloractrl8f3a2"
TARGETS = [
    ("threads_colora_app", "https://www.threads.com/@colora_app"),
    ("threads_control", f"https://www.threads.com/@{CTRL}"),
    ("x_getcolora", "https://x.com/getcolora"),
    ("x_colora_app", "https://x.com/colora_app"),
    ("pin_colora_app", "https://www.pinterest.com/colora_app/"),
    ("pin_getcolora", "https://www.pinterest.com/getcolora/"),
    ("pin_control", f"https://www.pinterest.com/{CTRL}/"),
]
res = []
with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, user_agent=W.UAS["chrome"], locale="en-US", timezone_id="UTC")
    for key, url in TARGETS:
        pg = ctx.new_page()
        rec = {"key": key, "url": url, "ts_utc": W.now_utc()}
        try:
            pg.goto(url, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(6000)
            rec["final"] = pg.url
            rec["title"] = pg.title()
            txt = pg.evaluate("document.body ? document.body.innerText : ''")
            rec["text_len"] = len(txt)
            rec["text_head"] = txt[:700]
            shot = W.RAW / "shots" / f"prof_{key}.png"
            shot.parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(shot))
            rec["shot"] = str(shot.relative_to(W.REPO)).replace("\\", "/")
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__}: {str(e)[:250]}"
        res.append(rec)
        print(key, "|", rec.get("final"), "|", rec.get("title"), "|", rec.get("text_len"), "|", rec.get("error", ""), "|", (rec.get("text_head") or "")[:260].replace("\n", " / "))
        pg.close()
    br.close()
(W.WEB / "pw_profiles.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
