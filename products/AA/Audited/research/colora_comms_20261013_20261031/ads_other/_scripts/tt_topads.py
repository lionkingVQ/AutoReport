#!/usr/bin/env python3
"""TikTok Creative Center (Top Ads) — bản tự dựng thay cho `competitor_ads_library_pull.py` (lần chạy 03/11 hết hạn ở bước
tải trang vì chờ 'networkidle'): mở trang bằng 'domcontentloaded', gõ từ khoá, bắt JSON `/top_ads/v2/list` và LƯU THÔ
mọi quảng cáo trả về (không chỉ cái khớp) để chứng minh phạm vi tìm; kèm từ khoá đối chứng.

Chạy:  python tt_topads.py            (mặc định: Colora ở US x {7,30,180} ngày + vài nước khác + đối chứng)
Đầu ra: ../_raw/tt_topads/<nhãn>.json
"""
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "tt_topads"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
BRAND = re.compile(r"colora(?!d)\b|colora\b", re.I)


def run_one(pg, caps, region, period, kw, wait_ms=9000):
    caps.clear()
    url = ("https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en"
           f"?period={period}&region={region}")
    err = None
    try:
        pg.goto(url, wait_until="domcontentloaded", timeout=60000)
    except Exception as e:  # noqa: BLE001
        err = f"goto: {str(e)[:200]}"
    pg.wait_for_timeout(9000)  # chờ trang yên (danh sách mặc định + bộ lọc) rồi mới gõ — gõ sớm làm /list trả 0
    try:
        pg.mouse.click(1014, 556)  # đóng popup quảng bá nếu có (toạ độ ứng với khung 1400x1700)
    except Exception:  # noqa: BLE001
        pass
    pg.wait_for_timeout(1000)
    try:
        inp = pg.locator("input").first
        inp.click()
        inp.fill(kw, timeout=15000)
        pg.wait_for_timeout(1500)
        inp.press("Enter")
        pg.wait_for_timeout(wait_ms)
    except Exception as e:  # noqa: BLE001
        err = (err or "") + f" | input: {str(e)[:200]}"
    return err


def main():
    jobs = []
    for period in (7, 30, 180):
        jobs.append(("US", period, "colora"))
    for region in ("GB", "CA", "AU", "DE", "FR", "IT", "ES", "BR", "MX", "JP", "VN"):
        jobs.append((region, 180, "colora"))
    jobs += [("US", 30, "colora app"), ("US", 180, "colora coloring"), ("US", 180, "getcolora")]
    jobs += [("US", 180, "finch"), ("US", 30, "duolingo")]  # đối chứng
    if len(sys.argv) > 1 and sys.argv[1] == "--control":
        jobs = [("US", 180, "finch"), ("US", 30, "duolingo")]
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        caps = []

        def on(r):
            if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
                try:
                    caps.append({"url": r.url, "status": r.status, "json": r.json()})
                except Exception as e:  # noqa: BLE001
                    caps.append({"url": r.url, "status": r.status, "json": None, "err": str(e)[:150]})

        pg.on("response", on)
        for region, period, kw in jobs:
            err = run_one(pg, caps, region, period, kw)
            mats, kws = [], set()
            for c in caps:
                j = c.get("json") or {}
                mats += ((j.get("data") or {}).get("materials") or [])
                m = re.search(r"keyword=([^&]*)", c["url"])
                if m:
                    kws.add(urllib.parse.unquote(m.group(1)))
            hits = [m for m in mats if BRAND.search(f"{m.get('ad_title', '')} {m.get('brand_name', '')}")]
            label = f"{region}_{period}d_{re.sub(r'[^A-Za-z0-9]+', '_', kw)}"
            (RAW / f"{label}.json").write_text(json.dumps(
                {"region": region, "period": period, "keyword": kw, "error": err, "keyword_params_seen": sorted(kws),
                 "http": [c["status"] for c in caps], "urls": [c["url"] for c in caps], "n_materials": len(mats), "hits": hits,
                 "brands": sorted({m.get("brand_name") or "" for m in mats}), "responses": [c.get("json") for c in caps]},
                ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[{label}] HTTP={[c['status'] for c in caps]} quảng cáo={len(mats)} khớp-Colora={len(hits)} "
                  f"từ khoá thấy={sorted(kws)} lỗi={err}")
            if mats:
                print("    mẫu thương hiệu:", sorted({(m.get('brand_name') or '')[:30] for m in mats})[:8])
        br.close()


if __name__ == "__main__":
    main()
