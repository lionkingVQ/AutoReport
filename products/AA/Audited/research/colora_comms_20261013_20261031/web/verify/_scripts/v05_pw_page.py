"""v05: Playwright Chromium (khach, khong dang nhap) mo 1 URL, dong hop thoai dang nhap neu co, cuon N lan,
luu anh chup + chu hien thi + danh sach link (href + text) -> media/web/verify/pw/<tag>.* va verify/_raw/pw_<tag>.json
Dung: python v05_pw_page.py <tag> <url> [scrolls] [mobile]"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

tag, url = sys.argv[1], sys.argv[2]
scrolls = int(sys.argv[3]) if len(sys.argv) > 3 else 6
mobile = len(sys.argv) > 4 and sys.argv[4] == "mobile"
PW = vlib.RAW / "pw"
PW.mkdir(parents=True, exist_ok=True)

res = {"tag": tag, "url": url, "read_utc": vlib.now_utc(), "events": []}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    if mobile:
        ctx = br.new_context(**p.devices["iPhone 13"], locale="en-US", timezone_id="UTC")
    else:
        ctx = br.new_context(viewport={"width": 1280, "height": 1400}, locale="en-US", timezone_id="UTC")
    pg = ctx.new_page()
    try:
        resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        res["status"] = resp.status if resp else None
        pg.wait_for_timeout(4000)
        for sel in ('div[role="dialog"] [aria-label="Close"]', '[aria-label="Close"]', 'div[role="dialog"] div[aria-label="Close"]'):
            try:
                el = pg.locator(sel).first
                if el.count() and el.is_visible():
                    el.click(timeout=3000)
                    res["events"].append("closed dialog via " + sel)
                    pg.wait_for_timeout(1000)
                    break
            except Exception as e:  # noqa: BLE001
                res["events"].append(f"close fail {sel}: {type(e).__name__}")
        for i in range(scrolls):
            pg.mouse.wheel(0, 2200)
            pg.wait_for_timeout(1800)
            for sel in ('div[role="dialog"] [aria-label="Close"]',):
                try:
                    el = pg.locator(sel).first
                    if el.count() and el.is_visible():
                        el.click(timeout=2000)
                        res["events"].append(f"closed dialog after scroll {i}")
                except Exception:  # noqa: BLE001
                    pass
        res["final_url"] = pg.url
        res["title"] = pg.title()
        txt = pg.inner_text("body")
        res["text_len"] = len(txt)
        (PW / f"{tag}.txt").write_text(txt, encoding="utf-8")
        links = pg.eval_on_selector_all("a[href]", "els => els.map(e => [e.href, (e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,120)])")
        seen, out = set(), []
        for h, t in links:
            if (h, t) in seen:
                continue
            seen.add((h, t))
            out.append([h, t])
        res["links"] = out
        pg.screenshot(path=str(PW / f"{tag}.png"), full_page=True)
        res["screenshot"] = str((PW / f"{tag}.png").relative_to(vlib.REPO)).replace("\\", "/")
    except Exception as e:  # noqa: BLE001
        res["error"] = f"{type(e).__name__}: {e}"[:400]
    finally:
        ctx.close()
        br.close()
(vlib.OUT / f"pw_{tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(tag, res.get("status"), res.get("final_url"), "text_len", res.get("text_len"), "links", len(res.get("links", [])), res.get("error", ""))
