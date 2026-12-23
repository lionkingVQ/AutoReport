#!/usr/bin/env python3
"""Đối chứng cho Apple Ad Repository: lấy trang 1 quảng cáo của một nhà quảng cáo lớn (Duolingo, app 570060128) trong
LAST_90_DAYS để chứng minh kho CÓ dữ liệu sát dataEndDate (29/10/2026) — nghĩa là 'không có Colora cuối tháng 10' có ý nghĩa."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
import apple_repo_query as A

def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1500}, locale="en-US", user_agent=A.UA)
        pg = ctx.new_page()
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)
        q = A.Q_RESULTS % {"page": 1, "type": "APP", "id": 570060128, "country": "", "range": "LAST_90_DAYS"}
        st, j = A.gql(pg, {"variables": {}, "query": q})
        sr = (j.get("data") or {}).get("searchResults") if isinstance(j, dict) else None
        if not sr:
            print("lỗi", st, str(j)[:300]); br.close(); return
        ads = sr["data"]
        last = sorted(a["lastImpressionDate"][:10] for a in ads)
        first = sorted(a["firstImpressionDate"][:10] for a in ads)
        print("Duolingo APP 570060128:", sr["pagination"], sr["dataStartDate"], sr["dataEndDate"])
        print("  trang 1:", len(ads), "quảng cáo; last impression min/max:", last[0], last[-1], "| first min/max:", first[0], first[-1])
        print("  nước:", sorted({a["countryOrRegion"] for a in ads}), "| placement:", sorted({a["placement"] for a in ads}), "| format:", sorted({a["format"] for a in ads}))
        (A.RAW / "control_duolingo_90d_page1.json").write_text(json.dumps({"meta": {k: sr[k] for k in ("dataStartDate","dataEndDate","pagination")}, "ads": ads}, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()
if __name__ == "__main__":
    main()
