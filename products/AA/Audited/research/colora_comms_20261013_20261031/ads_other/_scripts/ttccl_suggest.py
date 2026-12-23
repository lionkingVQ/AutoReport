#!/usr/bin/env python3
"""TikTok Commercial Content Library: gõ từng từ khoá vào ô 'Advertiser name or keyword' (trang tự gọi /api/v1/suggestion)
và ghi danh sách tên nhà quảng cáo + từ khoá gợi ý — bằng chứng phủ cho 'không có nhà quảng cáo tên Colora/Ume Labs/AF10'.

Chạy:  python ttccl_suggest.py
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "ttccl_suggest"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
QUERIES = ["Colora", "Colora app", "Colora Coloring", "Ume Labs", "AF10", "AF10 S.r.l.", "getcolora", "Duolingo"]


def main():
    res_all = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        got = []

        def on_resp(r):
            if "/api/v1/suggestion" in r.url:
                try:
                    got.append((r.status, r.request.post_data, r.text()))
                except Exception as e:  # noqa: BLE001
                    got.append((r.status, r.request.post_data, f"<<{e}>>"))

        pg.on("response", on_resp)
        pg.goto("https://library.tiktok.com/ads", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        kw = pg.locator("input[placeholder*='name or keyword']").first
        for q in QUERIES:
            got.clear()
            kw.click()
            kw.fill("")
            kw.type(q, delay=70)
            pg.wait_for_timeout(3500)
            last = got[-1] if got else None
            res_all[q] = last
            if last and last[0] == 200:
                j = json.loads(last[2])
                d = j.get("data") or {}
                print(f"[{q!r}] nhà QC: {[(a['name'], a['ids']) for a in d.get('adv_names', [])]} | từ khoá: {d.get('ad_keywords')}")
            else:
                print(f"[{q!r}] không có phản hồi hợp lệ: {last[:2] if last else None}")
        (OUT / "suggest.json").write_text(json.dumps(res_all, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
