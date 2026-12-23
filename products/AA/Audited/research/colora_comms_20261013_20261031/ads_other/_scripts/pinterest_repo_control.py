#!/usr/bin/env python3
"""Đối chứng cho Pinterest Ads Repository: cùng nhà quảng cáo thật (Temu.France, FR) với khoảng ngày 5 ngày, 31 ngày,
92 ngày và 12 tháng — để biết API có trả quảng cáo khi khoảng rộng hay không (nếu khoảng rộng trả 0 thì kết quả 0 của 'colora' ở
khoảng rộng không có giá trị và phải quét theo cửa sổ hẹp)."""
import sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pinterest_repo_query as P
import urllib.parse

def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()
        def on_req(r):
            if "ads_repository" in urllib.parse.unquote(r.url) and not P.HDRS["x-app-version"]:
                v = r.headers.get("x-app-version")
                if v: P.HDRS["x-app-version"] = v
        pg.on("request", on_req)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        for start, end in [("2026-10-29","2026-11-03"), ("2026-10-04","2026-11-03"), ("2026-08-03","2026-11-03"), ("2025-11-04","2026-11-03")]:
            st, data = P.ads(pg, "FR", "Temu.France", start=start, end=end)
            n = len((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else data
            print(f"[control FR Temu.France {start}..{end}] HTTP {st}: {n}")
            time.sleep(2)
        # kiểm cả tên nhà quảng cáo 'colora' ở khoảng hẹp 13-31/10 cho vài nước
        for cc in ("FR", "DE", "NL", "IT", "ES"):
            st, data = P.ads(pg, cc, "colora", start="2026-10-13", end="2026-10-31")
            n = len((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else data
            print(f"[colora {cc} 2026-10-13..2026-10-31] HTTP {st}: {n}")
            time.sleep(2)
        br.close()
if __name__ == "__main__":
    main()
