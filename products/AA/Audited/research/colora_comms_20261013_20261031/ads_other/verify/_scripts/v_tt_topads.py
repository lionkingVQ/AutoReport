#!/usr/bin/env python3
"""VERIFY ads_other — TikTok Creative Center Top Ads, ĐƯỜNG KHÁC: tìm theo NỘI DUNG (từ khoá tổng quát về app tô màu), không theo tên 'colora',
ở US (7/30/180 ngày) + GB/CA/AU; liệt kê thương hiệu + tiêu đề, đánh dấu bản ghi có dấu hiệu Colora (brand_name/ad_title chứa colora, didi plums, ohuhu...).
Dùng lại hàm run_one của agent thu thập (chỉ import). Đối chứng: 'finch' US 180 ngày.
Đầu ra: ../_raw/tt_topads_v/*.json + in tóm tắt (không lưu username người dùng thường: Top Ads chỉ có thương hiệu/nhà QC)."""
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "_scripts"))
import tt_topads as T  # noqa: E402

RAW = HERE.parent / "_raw" / "tt_topads_v"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
SIGN = re.compile(r"colora(?!d)|didi\s?plum|ohuhu|getcolora|\baf\s?10\b|ume\s?labs|real artist|never ai|cozy pages|marker feel|color lovers|colour lovers", re.I)
JOBS = [("US", 180, "finch")]  # đối chứng
for kw in ["coloring", "coloring app", "colouring", "coloring book", "color by number", "adult coloring", "cozy coloring", "alcohol markers", "didi plums"]:
    JOBS.append(("US", 30, kw))
    JOBS.append(("US", 180, kw))
JOBS += [("US", 7, "coloring"), ("GB", 180, "coloring"), ("CA", 180, "coloring"), ("AU", 180, "coloring"), ("GB", 180, "colouring")]


def main():
    allrows = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1700}, locale="en-US", user_agent=T.UA)
        pg = ctx.new_page()
        caps = []

        def on(r):
            if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
                try:
                    caps.append({"url": r.url, "status": r.status, "json": r.json()})
                except Exception as e:  # noqa: BLE001
                    caps.append({"url": r.url, "status": r.status, "json": None, "err": str(e)[:150]})

        pg.on("response", on)
        for region, period, kw in JOBS:
            err = T.run_one(pg, caps, region, period, kw)
            mats, kws, total = [], set(), None
            for c in caps:
                j = c.get("json") or {}
                d = j.get("data") or {}
                mats += d.get("materials") or []
                pag = d.get("pagination") or {}
                total = pag.get("total_count", total)
                m = re.search(r"keyword=([^&]*)", c["url"])
                if m:
                    kws.add(urllib.parse.unquote(m.group(1)))
            sign = [m for m in mats if SIGN.search(f"{m.get('ad_title', '')} {m.get('brand_name', '')}")]
            brands = sorted({(m.get("brand_name") or "") for m in mats})
            label = f"{region}_{period}d_{re.sub(r'[^A-Za-z0-9]+', '_', kw)}"
            allrows[label] = {"http": [c["status"] for c in caps], "n_materials": len(mats), "total_count": total, "kw_seen": sorted(kws), "error": err,
                              "brands": brands[:60], "sign_hits": [{"brand": m.get("brand_name"), "title": (m.get("ad_title") or "")[:140], "id": m.get("id")} for m in sign[:20]]}
            print(f"[{label}] HTTP={[c['status'] for c in caps]} n={len(mats)} total={total} khớp-dấu-hiệu={len(sign)} kw={sorted(kws)} lỗi={err}", flush=True)
            if mats:
                print("    thương hiệu:", brands[:25], flush=True)
            for m in sign[:6]:
                print("    SIGN>", m.get("brand_name"), "|", (m.get("ad_title") or "")[:120], flush=True)
        br.close()
    (RAW / "v_tt_topads_results.json").write_text(json.dumps(allrows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
