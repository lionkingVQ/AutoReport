#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — Reddit: tìm đường MỚI tới thư viện quảng cáo công khai (agent thu thập chỉ thử 3 URL + tìm trong reddithelp.com).
Mở các URL ứng viên bằng Playwright (không đăng nhập), in URL cuối, mã HTTP, tiêu đề, đoạn chữ đầu. Đầu ra: ../_raw/v2/reddit_probe_20261104.json"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
URLS = [
    "https://www.reddit.com/ad-library",
    "https://www.reddit.com/ads-library",
    "https://adlibrary.reddit.com/",
    "https://ads.reddit.com/transparency",
    "https://www.redditinc.com/policies/digital-services-act",
    "https://www.redditinc.com/policies/ad-transparency",
    "https://www.reddit.com/policies/ad-transparency",
    "https://www.business.reddit.com/ads-transparency",
    "https://support.reddithelp.com/hc/en-us/search?query=ad%20library",
    "https://support.reddithelp.com/hc/en-us/search?query=transparency%20center%20advertisers",
    "https://www.redditinc.com/policies/transparency-report",
    "https://www.redditinc.com/dsa",
]


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1300, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for u in URLS:
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(3500)
                txt = (pg.inner_text("body") or "")[:600].replace("\n", " | ")
                rec = {"final_url": pg.url, "status": resp.status if resp else None, "title": pg.title()[:120], "text": txt}
            except Exception as e:  # noqa: BLE001
                rec = {"error": f"{type(e).__name__}: {str(e)[:160]}"}
            out[u] = rec
            print(f"== {u}\n   -> {rec.get('final_url')} HTTP {rec.get('status')} | {rec.get('title')} | {str(rec.get('text') or rec.get('error'))[:220]}", flush=True)
        br.close()
    (RAW / "reddit_probe_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
