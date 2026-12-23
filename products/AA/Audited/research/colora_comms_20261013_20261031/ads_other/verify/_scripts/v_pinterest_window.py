#!/usr/bin/env python3
"""VERIFY ads_other — Pinterest Ads Repository: kiểm 'bẫy cửa sổ rộng' mà agent thu thập nêu (cửa sổ >= ~92 ngày trả 0 im lặng) bằng nhà QC đối chứng Temu.France (FR) và 'colora' (BE)."""
import json, sys, time, urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import pinterest_repo_query as P  # noqa: E402
RAW = HERE.parent / "_raw" / "pinterest_v"
sys.stdout.reconfigure(encoding="utf-8")
WIN = [("2026-10-28", "2026-10-31"), ("2026-10-01", "2026-10-31"), ("2026-09-01", "2026-10-31"), ("2026-08-15", "2026-10-31"), ("2026-08-01", "2026-10-31"), ("2026-07-15", "2026-10-31"), ("2026-05-01", "2026-10-31"), ("2025-11-04", "2026-10-31")]
def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        for name, cc in (("Temu.France", "FR"), ("colora", "BE")):
            for s, e in WIN:
                import datetime as dt
                days = (dt.date.fromisoformat(e) - dt.date.fromisoformat(s)).days + 1
                st, data = P.ads(pg, cc, name, start=s, end=e)
                n = len(((data or {}).get("pin_ids_with_metadata") or [])) if isinstance(data, dict) else None
                out[f"{name}|{cc}|{s}..{e}"] = {"days": days, "http": st, "n": n}
                print(f"[{name} {cc} {s}..{e} = {days} ngày] HTTP {st} n={n}", flush=True)
                time.sleep(1.5)
        br.close()
    (RAW / "v_pinterest_window.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    main()
