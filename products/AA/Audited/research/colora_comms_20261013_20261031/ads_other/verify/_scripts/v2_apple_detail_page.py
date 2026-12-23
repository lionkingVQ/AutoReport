#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, 04/11/2026) — mục ads-01..03: URL trang chi tiết quảng cáo của kho Apple có MỞ ĐƯỢC không?
Bản chụp ngày 03/11 (cả của agent thu thập lẫn của lượt kiểm trước) chỉ thấy vòng xoay tải. Thử lại: mở URL trực tiếp, chờ tới 40 giây,
bắt mọi yêu cầu graphql/api và mã trả về, chụp màn hình. Đầu ra: media/ads_other/verify/apple_detail_*.png + ../_raw/v2/apple_detail_page_20261104.json"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
MEDIA = HERE.parents[7] / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
ADS = {"12a596b2": "12a596b25d202353aded7dca12dc2f72", "8d66ec4d": "8d66ec4d0b32a49d4f44f80696f38d5f", "1ccd3a77": "1ccd3a774fd24b567c91fd537d67d22d"}


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        for short, full in ADS.items():
            ctx = br.new_context(viewport={"width": 1300, "height": 1500}, locale="en-US", user_agent=UA)
            pg = ctx.new_page()
            calls = []
            pg.on("response", lambda r, calls=calls: calls.append((r.status, r.url[:110])) if ("adrepository.apple.com" in r.url and ("graphql" in r.url or "/api/" in r.url)) else None)
            url = f"https://adrepository.apple.com/ad-repository-ads/{full}"
            try:
                resp = pg.goto(url, wait_until="domcontentloaded", timeout=60000)
                st = resp.status if resp else None
            except Exception as e:  # noqa: BLE001
                st = f"ERR {type(e).__name__}"
            rendered = None
            for _ in range(40):
                pg.wait_for_timeout(1000)
                t = pg.inner_text("body")
                if "Latest Impression" in t or "First Impression" in t or "Legal Name" in t:
                    rendered = True
                    break
            txt = pg.inner_text("body")
            pg.screenshot(path=str(MEDIA / f"apple_detail_{short}_20261104.png"), full_page=False)
            out[short] = {"url": url, "http": st, "rendered_details": bool(rendered), "calls": calls[:10], "text_head": txt[:500].replace("\n", " | ")}
            print(f"[{short}] HTTP {st} rendered={bool(rendered)} calls={calls[:6]}", flush=True)
            print("    text:", txt[:300].replace("\n", " | "), flush=True)
            ctx.close()
        br.close()
    (RAW / "apple_detail_page_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
