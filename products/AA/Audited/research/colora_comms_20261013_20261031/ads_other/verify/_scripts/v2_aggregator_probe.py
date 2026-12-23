#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, 04/11/2026) — đường MỚI cho các mục 'blocked' của agent thu thập, không đăng nhập:
 (1) trang tổng quan miền công khai cho getcolora.com (Similarweb / Semrush): có tín hiệu quảng cáo hiển thị/tìm kiếm trả phí không?
 (2) X Ads Repository: URL CSV thay thế (ads.x.com / ton.x.com) ngoài ton.twitter.com đã thử (HTTP 404).
Đầu ra: ../_raw/v2/aggregator_probe_20261104.json + ảnh chụp ở media/ads_other/verify/."""
import json
import re
import sys
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[7] / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
PAGES = {
    "similarweb_getcolora": "https://www.similarweb.com/website/getcolora.com/",
    "semrush_getcolora": "https://www.semrush.com/website/getcolora.com/overview/",
    "appmagic_colora": "https://appmagic.rocks/iphone/colora-adult-coloring-book/6755427681",
}
CSVS = ["https://ads.x.com/ads-repository/commercial_communications.csv", "https://ton.x.com/ads-repository/commercial_communications.csv",
        "https://ton.twitter.com/ads-repository/commercial_communications.csv"]


def main():
    out = {"pages": {}, "csv": {}}
    for u in CSVS:
        try:
            r = requests.get(u, headers={"User-Agent": UA}, timeout=30, allow_redirects=True)
            out["csv"][u] = {"status": r.status_code, "len": len(r.content), "final": r.url}
        except Exception as e:  # noqa: BLE001
            out["csv"][u] = {"error": f"{type(e).__name__}: {str(e)[:120]}"}
        print("[csv]", u, out["csv"][u], flush=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1300, "height": 1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for k, u in PAGES.items():
            try:
                resp = pg.goto(u, wait_until="domcontentloaded", timeout=60000)
                pg.wait_for_timeout(6000)
                txt = pg.inner_text("body")
                pg.screenshot(path=str(MEDIA / f"agg2_{k}.png"))
                (RAW / f"agg2_{k}.txt").write_text(f"# GET {u} -> HTTP {resp.status if resp else '?'} (đọc 2026-11-04)\n" + txt, encoding="utf-8")
                flags = [w for w in ("Display Ads", "Paid Search", "Paid", "Not enough data", "not enough data", "Sign up", "Log in", "Verify you are human", "Access Denied", "captcha") if w in txt]
                out["pages"][k] = {"status": resp.status if resp else None, "final": pg.url, "len": len(txt), "flags": flags, "head": txt[:300].replace("\n", " | ")}
            except Exception as e:  # noqa: BLE001
                out["pages"][k] = {"error": f"{type(e).__name__}: {str(e)[:160]}"}
            print(f"[{k}]", json.dumps(out["pages"][k], ensure_ascii=False)[:420], flush=True)
        br.close()
    (RAW / "aggregator_probe_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
