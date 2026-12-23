#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): đường 'gợi ý nhà quảng cáo' (typeahead) của Ad Library mà agent thu thập báo là bị chặn.
Mở trang Ad Library trống, chọn danh mục 'All ads', gõ từng từ khoá vào ô tìm, chụp ảnh + lưu chữ của danh sách gợi ý.
KHÔNG đăng nhập. Ghi vào media/ads_meta/verify/live/typeahead_<n>/ (ngoài git).

  python adlib_typeahead.py colora "colora app" "ume labs" "af10" "didi plums"
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
LIVE = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "live"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all"


def main(queries):
    from playwright.sync_api import sync_playwright
    out = LIVE / "typeahead"
    out.mkdir(parents=True, exist_ok=True)
    res = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1100}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto(URL, wait_until="domcontentloaded", timeout=70000)
        try:
            pg.wait_for_function("() => document.body && /Ad Library/.test(document.body.innerText)", timeout=60000)
        except Exception:
            pass
        pg.wait_for_timeout(4500)
        for label in ("Decline optional cookies", "Allow all cookies", "Only allow essential cookies"):
            try:
                b = pg.get_by_role("button", name=label)
                if b.count():
                    b.first.click(timeout=2500)
                    pg.wait_for_timeout(1200)
                    break
            except Exception:
                pass
        pg.screenshot(path=str(out / "00_start.png"))
        info = pg.evaluate("""() => Array.from(document.querySelectorAll('input,[role=combobox],[role=button],[role=textbox]'))
            .slice(0,40).map(e => ({tag:e.tagName, role:e.getAttribute('role'), ph:e.getAttribute('placeholder'), dis:e.disabled||e.getAttribute('aria-disabled'), txt:(e.innerText||'').slice(0,40)}))""")
        (out / "00_controls.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
        # chọn danh mục 'All ads'
        chosen = False
        for sel in ("div[role=combobox]:has-text('Ad category')", "div[role=button]:has-text('Ad category')", "text=Ad category"):
            try:
                el = pg.locator(sel).first
                if el.count():
                    el.click(timeout=6000)
                    pg.wait_for_timeout(1200)
                    pg.screenshot(path=str(out / "01_category_open.png"))
                    for opt in ("All ads", "All"):
                        o = pg.get_by_role("option", name=re.compile(rf"^{opt}", re.I))
                        if o.count():
                            o.first.click(timeout=6000)
                            chosen = True
                            break
                        t = pg.locator(f"div[role=menuitem]:has-text('{opt}')")
                        if t.count():
                            t.first.click(timeout=6000)
                            chosen = True
                            break
                    if chosen:
                        break
            except Exception as e:  # noqa: BLE001
                res.append({"step": "category", "sel": sel, "err": f"{type(e).__name__}: {str(e)[:160]}"})
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(out / "02_after_category.png"))
        res.append({"step": "category", "chosen": chosen})
        for q in queries:
            r = {"q": q}
            try:
                box = None
                for sel in ("input[placeholder*='Search by keyword']", "input[type=search]", "input[placeholder*='Search']"):
                    loc = pg.locator(sel)
                    if loc.count():
                        box = loc.first
                        break
                if box is None:
                    r["err"] = "không thấy ô tìm"
                else:
                    box.click(timeout=6000)
                    box.fill("")
                    box.type(q, delay=90)
                    pg.wait_for_timeout(3500)
                    safe = re.sub(r"[^a-z0-9]+", "_", q.lower())[:30]
                    pg.screenshot(path=str(out / f"q_{safe}.png"))
                    lb = pg.locator("[role=listbox], ul[role=listbox], div[role=listbox]")
                    r["listbox_count"] = lb.count()
                    r["listbox_text"] = (lb.first.inner_text(timeout=4000) if lb.count() else "")[:1500]
                    r["options"] = pg.evaluate("() => Array.from(document.querySelectorAll('[role=option]')).map(e => (e.innerText||'').replace(/\\n+/g,' | ').slice(0,160))")
                    box.fill("")
            except Exception as e:  # noqa: BLE001
                r["err"] = f"{type(e).__name__}: {str(e)[:200]}"
            res.append(r)
            time.sleep(2)
        ctx.close()
        br.close()
    (out / "result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main(sys.argv[1:] or ["colora"])
