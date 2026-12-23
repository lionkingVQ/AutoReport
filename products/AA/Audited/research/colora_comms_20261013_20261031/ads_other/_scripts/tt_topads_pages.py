#!/usr/bin/env python3
"""TikTok Creative Center Top Ads: sau khi tìm 'colora' (US, 180 ngày) bằng giao diện, gọi tiếp page=2,3 của /top_ads/v2/list
bằng fetch trong trang (cùng search_id) để xem bản không đăng nhập có cho xem hết 54 kết quả không; lọc chữ 'colora' (không phải Colorado)."""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "tt_topads"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
BRAND = re.compile(r"colora(?!d)", re.I)
JS = """async (u) => { const r = await fetch(u, {credentials:'include'}); return {status:r.status, text: await r.text()}; }"""

def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        caps = []
        def on(r):
            if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
                caps.append(r.url)
        pg.on("response", on)
        pg.goto("https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en?period=180&region=US", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(9000)
        try:
            pg.mouse.click(1014, 556)  # đóng popup quảng bá
        except Exception: pass
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(1000)
        inp = pg.locator("input").first
        inp.click(timeout=15000); inp.fill("colora"); pg.wait_for_timeout(1500); inp.press("Enter"); pg.wait_for_timeout(9000)
        print("URL keyword bắt được:", caps[-1] if caps else None)
        if not caps: 
            br.close(); return
        base = caps[-1]
        allm = []
        for page in (1, 2, 3, 4):
            u = re.sub(r"page=\d+", f"page={page}", base)
            res = pg.evaluate(JS, u)
            try:
                j = json.loads(res["text"])
            except Exception:
                print("page", page, "HTTP", res["status"], res["text"][:200]); continue
            d = j.get("data") or {}
            mats = d.get("materials") or []
            print(f"page {page}: HTTP {res['status']} code={j.get('code')} msg={j.get('msg')} n={len(mats)} pagination={d.get('pagination')}")
            allm += mats
        hits = [m for m in allm if BRAND.search(f"{m.get('ad_title','')} {m.get('brand_name','')}")]
        print("tổng", len(allm), "khớp 'colora' (không phải Colorado):", len(hits))
        (RAW / "US_180d_colora_pages.json").write_text(json.dumps({"base_url": base, "n": len(allm), "materials": allm, "hits": hits}, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()
if __name__ == "__main__":
    main()
