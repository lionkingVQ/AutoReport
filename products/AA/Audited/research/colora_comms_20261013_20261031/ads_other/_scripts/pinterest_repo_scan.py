#!/usr/bin/env python3
"""Pinterest Ads Repository: quét nhà quảng cáo 'colora' (tên có trong gợi ý) theo CỬA SỔ NGÀY HẸP (<= 31 ngày; đã kiểm bằng nhà QC
đối chứng Temu.France: khoảng 92 ngày / 12 tháng trả 0 — nên KHÔNG dùng khoảng rộng) cho 30 nước của kho.

Cửa sổ: W0 = 13/10–31/10/2026 (cửa sổ nghiên cứu); các cửa sổ trước đó để tìm quảng cáo neo.
Đầu ra: ../_raw/pinterest_repo/scan_colora.json + in những ô có quảng cáo.

Chạy:  python pinterest_repo_scan.py [tên_nhà_QC]
"""
import json
import sys
import time
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pinterest_repo_query as P  # noqa: E402

WINDOWS = [("W0_in", "2026-10-13", "2026-10-31"), ("W-1", "2026-09-12", "2026-10-12"), ("W-2", "2026-08-12", "2026-09-11"),
           ("W-3", "2026-07-12", "2026-08-11"), ("W-4", "2026-06-11", "2026-07-11"), ("W-5", "2026-05-12", "2026-06-10"),
           ("W+1", "2026-11-01", "2026-11-03")]


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "colora"
    res = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()

        def on_req(r):
            if "ads_repository" in urllib.parse.unquote(r.url) and not P.HDRS["x-app-version"]:
                v = r.headers.get("x-app-version")
                if v:
                    P.HDRS["x-app-version"] = v

        pg.on("request", on_req)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        for wname, s, e in WINDOWS:
            for cc in P.COUNTRIES:
                data = None
                for attempt in range(4):
                    st, data = P.ads(pg, cc, name, start=s, end=e)
                    if st == 200:
                        break
                    time.sleep(20 * (attempt + 1))
                pins = ((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else []
                res[f"{wname}|{cc}"] = {"http": st, "n": len(pins), "pins": pins}
                if pins:
                    print(f"[{wname} {s}..{e} {cc}] {len(pins)} quảng cáo", flush=True)
                time.sleep(1.4)
            n_ok = sum(1 for k, v in res.items() if k.startswith(wname + "|") and v["http"] == 200)
            n_pins = sum(v["n"] for k, v in res.items() if k.startswith(wname + "|"))
            print(f"== {wname} {s}..{e}: {n_ok}/30 nước HTTP 200, tổng quảng cáo {n_pins}", flush=True)
            (P.RAW / f"scan_{name.replace(' ', '_')}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            if wname == "W0_in" and n_pins == 0 and n_ok < 30:
                print("   còn nước chưa đọc được trong cửa sổ W0 — sẽ thử lại sau", flush=True)
        br.close()


if __name__ == "__main__":
    main()
