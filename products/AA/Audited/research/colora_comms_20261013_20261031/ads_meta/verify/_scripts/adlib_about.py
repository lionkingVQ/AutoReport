#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): mở thẻ 'About' (minh bạch Page) của Page quảng cáo trên Ad Library, KHÔNG đăng nhập.
  python adlib_about.py 1292076903990306 388920220967179
Lưu chữ + ảnh chụp vào media/ads_meta/verify/live/about_<page_id>/ (ngoài git).
"""
from __future__ import annotations

import json
import sys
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


def main(page_ids):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        for pid in page_ids:
            d = LIVE / f"about_{pid}"
            d.mkdir(parents=True, exist_ok=True)
            pg = ctx.new_page()
            url = f"https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all&view_all_page_id={pid}&search_type=page"
            rec = {"page_id": pid, "url": url}
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=70000)
                try:
                    pg.wait_for_function("() => document.body && (/Library ID:/.test(document.body.innerText) || /No ads match/.test(document.body.innerText))", timeout=90000)
                except Exception:
                    pass
                pg.wait_for_timeout(4000)
                for label in ("Decline optional cookies", "Allow all cookies"):
                    try:
                        b = pg.get_by_role("button", name=label)
                        if b.count():
                            b.first.click(timeout=2500)
                            pg.wait_for_timeout(1000)
                            break
                    except Exception:
                        pass
                clicked = False
                for sel in ("div[role=tab]:has-text('About')", "a:has-text('About')", "text=About"):
                    loc = pg.locator(sel)
                    if loc.count():
                        try:
                            loc.first.click(timeout=6000)
                            clicked = True
                            break
                        except Exception as e:  # noqa: BLE001
                            rec.setdefault("click_err", []).append(f"{sel}: {type(e).__name__}")
                pg.wait_for_timeout(3000)
                rec["about_clicked"] = clicked
                txt = pg.evaluate("() => document.body ? document.body.innerText : ''")
                (d / "about_text.txt").write_text(txt, encoding="utf-8")
                pg.screenshot(path=str(d / "about.png"), full_page=False)
                rec["text_head"] = txt[:1800]
            except Exception as e:  # noqa: BLE001
                rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
            (d / "summary.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            print(json.dumps(rec, ensure_ascii=True)[:2500], flush=True)
            pg.close()
        ctx.close()
        br.close()


if __name__ == "__main__":
    main(sys.argv[1:] or ["1292076903990306"])
