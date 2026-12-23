"""Kiem tra Facebook Page 'Colora' (page_id 1292076903990306) va Page cua nguoi sang lap (didiplums) qua trang cong khai.
Duong 1: HTTP voi UA trinh duyet; Duong 2: HTTP voi UA facebookexternalhit (xem og:*); Duong 3: Playwright (khach, khong dang nhap).
Doi chung: page id/vanity bia de xem WAF co tra cung mot trang khong. Chay: python -X utf8 -I facebook_probe.py
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

FBX = "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)"
targets = {
    "colora_id": "https://www.facebook.com/profile.php?id=1292076903990306",
    "colora_id2": "https://www.facebook.com/1292076903990306",
    "didiplums": "https://www.facebook.com/didiplums",
    "control_id": "https://www.facebook.com/profile.php?id=1292076903990999",
    "control_vanity": "https://www.facebook.com/zzzcoloracontrol8f3a2",
}
out = {"collected_utc": W.now_utc(), "http": {}, "pw": {}}
for k, u in targets.items():
    for ua_name, ua in (("chrome", "chrome"), ("fbx", FBX)):
        r = W.fetch(u, label=f"fb-{k}", ua=ua if ua_name == "chrome" else ua, timeout=45, tag=f"fb_{k}_{ua_name}")
        t = r["text"]
        og = {m[0]: m[1] for m in re.findall(r'<meta property="og:([a-z:_]+)" content="([^"]*)"', t)}
        title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
        rec = {"status": r["status"], "final": r["final_url"], "bytes": len(r["content"]), "sha": r["sha"][:12],
               "title": (title.group(1).strip()[:120] if title else None), "og": {a: b[:260] for a, b in og.items()}, "error": r["error"]}
        out["http"][f"{k}|{ua_name}"] = rec
        print(k, ua_name, rec["status"], rec["final"], rec["bytes"], rec["sha"], "|", rec["title"], "|", json.dumps(rec["og"], ensure_ascii=False)[:420])
        time.sleep(1.0)

with sync_playwright() as pw:
    br = pw.chromium.launch(headless=True)
    ctx = br.new_context(viewport={"width": 1280, "height": 900}, user_agent=W.UAS["chrome"], locale="en-US")
    for k in ("colora_id", "didiplums", "control_id"):
        u = targets[k]
        pg = ctx.new_page()
        rec = {"url": u}
        try:
            pg.goto(u, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(5000)
            rec["final"] = pg.url
            rec["title"] = pg.title()
            txt = pg.evaluate("document.body ? document.body.innerText : ''")
            rec["text_len"] = len(txt)
            rec["text_head"] = txt[:900]
            shot = W.RAW / "shots" / f"fb_{k}.png"
            shot.parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(shot), full_page=False)
            rec["shot"] = str(shot.relative_to(W.REPO)).replace("\\", "/")
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        out["pw"][k] = rec
        print("PW", k, rec.get("final"), rec.get("title"), rec.get("text_len"), rec.get("error"), "|", (rec.get("text_head") or "")[:300].replace("\n", " | "))
        pg.close()
    br.close()
(W.WEB / "facebook_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
