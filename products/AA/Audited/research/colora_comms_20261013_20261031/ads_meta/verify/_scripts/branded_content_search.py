#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): đường 'Branded content' của Meta Ad Library (bài/reel/story hợp tác trả phí trên Facebook/Instagram),
KHÔNG đăng nhập — đường agent thu thập chưa dùng. Chọn nền tảng + khoảng ngày (UTC) + gõ handle doanh nghiệp/creator, bấm gợi ý, đọc "N results".

  python branded_content_search.py <Instagram|Facebook> <gõ vào ô tìm> <chữ trong gợi ý> <thẻ> <custom:13-31 | preset: 'This quarter'|'Last 28 days'|...>
Ví dụ:
  python branded_content_search.py Instagram colora_app @colora_app ig_colora custom:13-31
  python branded_content_search.py Instagram didierdrogba @didierdrogba ig_control "Last 28 days"
Ghi ảnh + chữ vào media/ads_meta/verify/live/branded/<thẻ>_results.* (ngoài git). Mọi thứ chỉ-đọc.
"""
from __future__ import annotations

import re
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
OUT = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "live" / "branded"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = "https://www.facebook.com/ads/library/branded_content/?source=fb-logo"
RNG_JS = r"() => { const b=Array.from(document.querySelectorAll('div[role=button]')).find(e => /20\d\d/.test(e.innerText||'')); return b ? b.innerText : null }"
OPTS_JS = r"""() => { const out=[]; document.querySelectorAll('[role=listbox] [role=option], [role=option]').forEach(e => { const t=(e.innerText||'').split(String.fromCharCode(10)).join(' | ').slice(0,200); if(t && !out.includes(t)) out.push(t); }); return out; }"""


def run(platform, query, pick, tag, when):
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", timezone_id="UTC", user_agent=UA)
        pg = ctx.new_page()
        pg.goto(URL, wait_until="domcontentloaded", timeout=70000)
        pg.wait_for_timeout(7000)
        for label in ("Decline optional cookies", "Allow all cookies"):
            b = pg.get_by_role("button", name=label)
            if b.count():
                try:
                    b.first.click(timeout=2500)
                    pg.wait_for_timeout(1000)
                    break
                except Exception:
                    pass
        pg.get_by_role("combobox").first.click(timeout=6000)
        pg.wait_for_timeout(800)
        pg.get_by_text(platform, exact=True).first.click(timeout=6000)
        pg.wait_for_timeout(1200)
        pg.locator("div[role=button]:has-text('Last 7 days')").first.click(timeout=6000)
        pg.wait_for_timeout(1000)
        if when.startswith("custom:"):
            d0, d1 = when.split(":")[1].split("-")
            pg.get_by_text("Custom", exact=True).first.click(timeout=5000)
            pg.wait_for_timeout(800)
            pg.locator("div[role=gridcell] div[role=button]", has_text=re.compile(rf"^{d0}$")).first.click(timeout=4000)
            pg.wait_for_timeout(400)
            pg.locator("div[role=gridcell] div[role=button]", has_text=re.compile(rf"^{d1}$")).first.click(timeout=4000)
            pg.wait_for_timeout(400)
        else:
            pg.get_by_text(when, exact=True).first.click(timeout=5000)
            pg.wait_for_timeout(800)
        upd = pg.get_by_text("Update", exact=True)
        if upd.count():
            try:
                upd.first.click(timeout=3000)
            except Exception as e:  # noqa: BLE001
                print("update click lỗi:", type(e).__name__)
        pg.wait_for_timeout(1500)
        rng = pg.evaluate(RNG_JS)
        box = pg.locator("input[placeholder*='Search for a business']")
        box.first.click(timeout=6000)
        box.first.type(query, delay=110)
        pg.wait_for_timeout(4000)
        sugg = pg.evaluate(OPTS_JS)
        pg.get_by_role("option").filter(has_text=pick).first.click(timeout=6000)
        pg.wait_for_timeout(10000)
        for _ in range(2):
            pg.mouse.wheel(0, 2500)
            pg.wait_for_timeout(2000)
        t = pg.evaluate("() => document.body.innerText").replace("​", "")
        (OUT / f"{tag}_results.txt").write_text(t, encoding="utf-8")
        pg.screenshot(path=str(OUT / f"{tag}_results.png"), full_page=False)
        m = re.search(r"(\d[\d,\.]*\s*(?:K|M)?)\s+results?", t)
        print(f"{tag} | {platform} | khoảng ngày: {rng} | gợi ý: {sugg} | kết quả: {m.group(0) if m else None}".encode("ascii", "replace").decode())
        ctx.close()
        br.close()


if __name__ == "__main__":
    run(*sys.argv[1:6])
