#!/usr/bin/env python3
"""VERIFY ads_other — TikTok Creative Center Top Ads: chạy lại ĐÚNG cách của agent thu thập (import tt_topads.run_one) cho 'colora' US 7/30/180 ngày + 'getcolora' + đối chứng 'finch'."""
import json, re, sys, urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import tt_topads as T  # noqa: E402
RAW = HERE.parent / "_raw" / "tt_topads_v"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
JOBS = [("US", 180, "finch"), ("US", 7, "colora"), ("US", 30, "colora"), ("US", 180, "colora"), ("US", 180, "getcolora"), ("US", 180, "colora app")]
def main():
    res = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=T.UA)
        pg = ctx.new_page(); caps = []
        def on(r):
            if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
                try: caps.append({"url": r.url, "status": r.status, "json": r.json()})
                except Exception as e: caps.append({"url": r.url, "status": r.status, "json": None})
        pg.on("response", on)
        for region, period, kw in JOBS:
            err = T.run_one(pg, caps, region, period, kw)
            mats, total = [], None
            for c in caps:
                d = (c.get("json") or {}).get("data") or {}
                mats += d.get("materials") or []
                total = (d.get("pagination") or {}).get("total_count", total)
            hit = [m for m in mats if re.search(r"colora(?!d)", f"{m.get('ad_title','')} {m.get('brand_name','')}", re.I)]
            brands = sorted({(m.get("brand_name") or "")[:32] for m in mats})
            res[f"{region}_{period}_{kw}"] = {"n": len(mats), "total": total, "hits_colora": len(hit), "brands": brands[:25], "err": err}
            print(f"[{region} {period}d {kw!r}] n={len(mats)} total_count={total} Colora-hit={len(hit)} brands={brands[:8]} err={err}", flush=True)
        br.close()
    (RAW / "v_tt_topads_colora.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    main()
