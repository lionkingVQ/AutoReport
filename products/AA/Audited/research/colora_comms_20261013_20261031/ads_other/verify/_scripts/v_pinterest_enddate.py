#!/usr/bin/env python3
"""VERIFY ads_other (mục ads-04) — Pinterest Ads Repository: 'end_date' của pin có phải NGÀY KẾT THÚC chiến dịch hay chỉ là ngày cuối của cửa sổ truy vấn / ngày cuối dữ liệu?
Thử nhiều cửa sổ cho nhà QC 'colora' ở Bỉ (BE) + một đối chứng (Temu.France ở FR) và in start_date/end_date từng pin theo cửa sổ.
Đầu ra: ../_raw/pinterest_v/v_pinterest_enddate.json + in tóm tắt."""
import json
import sys
import time
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import pinterest_repo_query as P  # noqa: E402

RAW = HERE.parent / "_raw" / "pinterest_v"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
WINDOWS = [("2026-10-13", "2026-10-20"), ("2026-10-13", "2026-10-29"), ("2026-10-13", "2026-10-30"), ("2026-10-13", "2026-10-31"), ("2026-10-13", "2026-11-03"),
           ("2026-10-28", "2026-11-03"), ("2026-10-31", "2026-11-03"), ("2026-11-01", "2026-11-03"), ("2026-11-02", "2026-11-03")]


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()
        pg.on("request", lambda r: P.HDRS.__setitem__("x-app-version", r.headers.get("x-app-version")) if ("ads_repository" in urllib.parse.unquote(r.url) and not P.HDRS["x-app-version"] and r.headers.get("x-app-version")) else None)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        for name, cc in (("colora", "BE"), ("Temu.France", "FR")):
            for s, e in WINDOWS:
                st, data = P.ads(pg, cc, name, start=s, end=e)
                pins = ((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else []
                rows = [((p.get("ad_details") or {}).get("start_date"), (p.get("ad_details") or {}).get("end_date")) for p in pins]
                ends = sorted({r[1] for r in rows})
                starts = sorted({r[0] for r in rows})
                out[f"{name}|{cc}|{s}..{e}"] = {"http": st, "n": len(pins), "starts": starts[:6], "ends": ends[:6]}
                print(f"[{name} {cc} {s}..{e}] HTTP {st} n={len(pins)} start_dates={starts[:4]} end_dates={ends[:6]}", flush=True)
                time.sleep(1.5)
        br.close()
    (RAW / "v_pinterest_enddate.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
