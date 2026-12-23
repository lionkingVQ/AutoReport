"""Mở bằng Playwright Chromium (không đăng nhập, KHÔNG giải CAPTCHA) các trang bên thứ ba đã bị chặn khi tải bằng requests.
Ghi: text hiển thị -> media/play/raw/pw_<tên>.page.txt ; nhật ký -> <play>/playwright_third_party_log.csv
usage: python -I -X utf8 playwright_third_party.py
"""
import csv
import pathlib
import sys
import time
from datetime import datetime, timezone

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

PKG = "app.getcolora.android"
TARGETS = [
    ("apkpure_app", f"https://apkpure.com/x/{PKG}"),
    ("apkpure_versions", f"https://apkpure.com/x/{PKG}/versions"),
    ("appbrain_app", f"https://www.appbrain.com/app/{PKG}"),
    ("apkfab_search", f"https://apkfab.com/search?q={PKG}"),
    ("uptodown_slug", "https://colora-coloring-community.en.uptodown.com/android"),
    ("apkcombo_app", f"https://apkcombo.com/app/{PKG}"),
]
if len(sys.argv) > 1:
    wanted = set(sys.argv[1:])
    TARGETS = [t for t in TARGETS if t[0] in wanted]

rows = []
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    ctx = br.new_context(locale="en-US", viewport={"width": 1366, "height": 900})
    for name, url in TARGETS:
        t0 = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        status, title, final, body, err, blocked = "", "", "", "", "", ""
        page = ctx.new_page()
        try:
            resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
            status = resp.status if resp else ""
            for _ in range(6):  # chờ thử thách JS tự qua (không tương tác); tối đa ~18 giây
                t = page.title()
                if "just a moment" in t.lower():
                    time.sleep(3)
                    continue
                break
            time.sleep(2)
            title, final = page.title(), page.url
            body = page.inner_text("body")[:60000]
            if "just a moment" in title.lower() or "captcha" in body.lower()[:3000] or "verify you are human" in body.lower()[:3000]:
                blocked = "challenge/captcha still shown (not solved)"
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {str(e)[:300]}"
        finally:
            page.close()
        (RAW / f"pw_{name}.page.txt").write_text(body, encoding="utf-8")
        rows.append([t0, name, url, status, final, title[:160], len(body), blocked, err])
        print(name, status, "|", title[:80], "|", len(body), "|", blocked, err[:160])
        time.sleep(3)
    br.close()

mode = "w"
with open(PLAY_DIR / "playwright_third_party_log.csv", mode, newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    w.writerow(["fetched_at_utc", "name", "url", "http_status", "final_url", "title", "text_len", "blocked", "error"])
    w.writerows(rows)
