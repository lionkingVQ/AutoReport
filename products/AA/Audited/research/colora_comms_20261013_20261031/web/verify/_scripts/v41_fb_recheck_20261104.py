"""v41 (2026-11-04): doc lai metadata cac reel Facebook (yt-dlp, cong khai) + Playwright khach cho 2 Page (main + tab Videos) de lay
so luot xem hien thi tren Page; so voi ban da luu 03/11 (v02 + _raw/pw_fb_didi_videos).
Khong dang nhap, khong gia mao UA crawler."""
import concurrent.futures as cf
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

vlib.LOG = vlib.VERIFY / "fetch_log_20261104.csv"
YTDLP = vlib.REPO / "tools" / "bin" / "yt-dlp.exe"
REELS = {
    "colora_20261021": "https://www.facebook.com/reel/1108548268761499/",
    "didi_20261014": "https://www.facebook.com/reel/1756362522084210/",
    "didi_20261021": "https://www.facebook.com/reel/2634175240387375/",
    "didi_20261031": "https://www.facebook.com/reel/1454396256243395/",
    "colora_20260929": "https://www.facebook.com/reel/1372442934657659/",
    "colora_20260924": "https://www.facebook.com/reel/928602029909525/",
    "didi_20260926": "https://www.facebook.com/reel/1789947662865484/",
    "didi_20260928": "https://www.facebook.com/reel/1755277005752162/",
}


def meta(item):
    key, url = item
    r = subprocess.run([str(YTDLP), "--no-warnings", "--no-playlist", "--dump-json", url], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=200)
    rec = {"url": url, "rc": r.returncode, "stderr": (r.stderr or "")[-300:], "read_utc": vlib.now_utc()}
    if r.returncode == 0 and r.stdout.strip():
        j = json.loads(r.stdout.strip().splitlines()[-1])
        ts = j.get("timestamp")
        rec.update(id=j.get("id"), ts_utc=dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else None,
                   duration=j.get("duration"), view_count=j.get("view_count"), like_count=j.get("like_count"),
                   comment_count=j.get("comment_count"), uploader=j.get("uploader"),
                   upload_date=j.get("upload_date"), description=(j.get("description") or "")[:500],
                   extra_keys=sorted(k for k in j.keys() if "count" in k or "react" in k or "view" in k))
    return key, rec


res = {"read_utc": vlib.now_utc(), "reels": {}, "pw": {}}
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    for key, rec in ex.map(meta, REELS.items()):
        res["reels"][key] = rec
        print(key, rec.get("ts_utc"), "views", rec.get("view_count"), "likes", rec.get("like_count"), "comments", rec.get("comment_count"), "rc", rec["rc"])

PW = vlib.RAW / "pw_d04"
PW.mkdir(parents=True, exist_ok=True)
TARGETS = {
    "colora_main": "https://www.facebook.com/people/Colora/61594066603318/",
    "didi_main": "https://www.facebook.com/didiplums",
    "didi_videos": "https://www.facebook.com/didiplums/videos",
}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    for tag, url in TARGETS.items():
        ctx = br.new_context(viewport={"width": 1280, "height": 1400}, locale="en-US", timezone_id="UTC")
        pg = ctx.new_page()
        rec = {"url": url, "read_utc": vlib.now_utc()}
        try:
            resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            rec["status"] = resp.status if resp else None
            pg.wait_for_timeout(4000)
            for sel in ('div[role="dialog"] [aria-label="Close"]', '[aria-label="Close"]'):
                try:
                    el = pg.locator(sel).first
                    if el.count() and el.is_visible():
                        el.click(timeout=3000)
                        pg.wait_for_timeout(800)
                        break
                except Exception:  # noqa: BLE001
                    pass
            for i in range(8 if tag != "colora_main" else 6):
                pg.mouse.wheel(0, 2200)
                pg.wait_for_timeout(1500)
                try:
                    el = pg.locator('div[role="dialog"] [aria-label="Close"]').first
                    if el.count() and el.is_visible():
                        el.click(timeout=2000)
                except Exception:  # noqa: BLE001
                    pass
            html = pg.content()
            txt = pg.inner_text("body")
            (PW / f"{tag}.txt").write_text(txt, encoding="utf-8")
            pg.screenshot(path=str(PW / f"{tag}.png"), full_page=False)
            rec["text_len"] = len(txt)
            rec["followers_text"] = re.findall(r"[\d,\.KkMm]+ followers", html)[:3]
            rec["talking_about"] = re.findall(r"[\d,\.KkMm]+ talking about this", html)[:3]
            rec["screenshot"] = str((PW / f"{tag}.png").relative_to(vlib.REPO)).replace("\\", "/")
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__}: {e}"[:300]
        finally:
            ctx.close()
        res["pw"][tag] = rec
        print(tag, rec.get("status"), rec.get("text_len"), rec.get("followers_text"), rec.get("talking_about"), rec.get("error", ""))
    br.close()

(vlib.VERIFY / "v41_fb_recheck_20261104.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
