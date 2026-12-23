"""Render trang bang Playwright Chromium (khach, khong dang nhap, khong gui form).
Ghi anh chup vao scratchpad media/web/shots/, text hien thi vao web/pages/*__pw.txt, tom tat vao web/render_summary.json.
Chay: python -X utf8 -I render_pages.py [url1 url2 ...]   (mac dinh: danh sach cau hinh ben duoi)
"""
import json
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

SHOTS = W.RAW / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
DEFAULT = ["https://getcolora.com/", "https://getcolora.com/app", "https://getcolora.com/support"]


def run(urls, devices=("desktop", "mobile")):
    out = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        for dev in devices:
            if dev == "desktop":
                ctx = br.new_context(viewport={"width": 1280, "height": 900}, user_agent=W.UAS["chrome"], locale="en-US")
            else:
                ctx = br.new_context(**pw.devices["iPhone 13"], locale="en-US")
            for url in urls:
                rec = {"url": url, "device": dev, "ts_utc": W.now_utc(), "hosts": {}, "main_status": None, "final_url": None,
                       "console_errors": [], "error": ""}
                page = ctx.new_page()
                hosts = {}

                def on_resp(resp):
                    h = urlparse(resp.url).netloc
                    hosts[h] = hosts.get(h, 0) + 1
                    if resp.url.rstrip("/") == url.rstrip("/") and rec["main_status"] is None:
                        rec["main_status"] = resp.status

                page.on("response", on_resp)
                page.on("console", lambda m: rec["console_errors"].append(m.text[:200]) if m.type == "error" else None)
                try:
                    page.goto(url, wait_until="networkidle", timeout=60000)
                    page.wait_for_timeout(4000)
                    rec["final_url"] = page.url
                    rec["title"] = page.title()
                    txt = page.evaluate("document.body ? document.body.innerText : ''")
                    rec["text_len"] = len(txt)
                    rec["text_head"] = txt[:1500]
                    slug = W.slug(url) + f"__{dev}"
                    shot = SHOTS / f"{slug}.png"
                    page.screenshot(path=str(shot), full_page=True)
                    rec["shot"] = str(shot.relative_to(W.REPO)).replace("\\", "/")
                    (W.PAGES / f"{slug}__pw.txt").write_text(txt, encoding="utf-8")
                    rec["text_file"] = str((W.PAGES / f"{slug}__pw.txt").relative_to(W.REPO)).replace("\\", "/")
                    dom = SHOTS / f"{slug}.dom.txt"
                    dom.write_text(page.content(), encoding="utf-8")
                    rec["dom_file"] = str(dom.relative_to(W.REPO)).replace("\\", "/")
                except Exception as e:  # noqa: BLE001
                    rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
                rec["hosts"] = hosts
                out.append(rec)
                page.close()
                time.sleep(0.5)
            ctx.close()
        br.close()
    p = W.WEB / "render_summary.json"
    old = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    p.write_text(json.dumps(old + out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


if __name__ == "__main__":
    urls = sys.argv[1:] or DEFAULT
    res = run(urls)
    for r in res:
        print(r["device"], r["url"], "->", r.get("final_url"), r.get("main_status"), r.get("title"), r.get("text_len"), r["error"])
        print("   hosts:", r["hosts"])
        print("   text:", (r.get("text_head") or "")[:400].replace("\n", " | "))
