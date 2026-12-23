#!/usr/bin/env python3
"""Apple Ad Repository (https://adrepository.apple.com/, DSA Điều 39): gọi thẳng GraphQL công khai `/graphql` từ trong trang.
  - search(text): gợi ý APP / DEVELOPER
  - searchResults(page, type, id, country, dateRange): các quảng cáo App Store do Apple phân phối ở 25 nước EU
    (dateRange hợp lệ theo giao diện: LAST_90_DAYS, LAST_180_DAYS, LAST_YEAR)
Chạy:  python apple_repo_query.py
Đầu ra: ../_raw/apple_repo/*.json (thô) + in tóm tắt
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "apple_repo"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

Q_SEARCH = "query Search($text: String!) { search(text: $text) { id name type __typename } }"
Q_RESULTS = """{
  searchResults(page: %(page)d, type: "%(type)s", id: %(id)s, country: [%(country)s], dateRange: "%(range)s") {
    data { adId appId appName developerId developerName legalName placement format subFormat countryOrRegion
      audienceRefinement { ageTarget genderTarget locationTarget customerTypeTarget }
      firstImpressionDate lastImpressionDate defaultLanguageTag defaultLanguageDisplayName defaultPreviewDevice
      adBanner { joeColor iconPictureUrl subtitle inAppPurchases editorialBadge primaryCategory shortDescription }
      adAssets { videoUrl pictureUrl order height width orientation } }
    dataStartDate dataEndDate pagination { totalResults startIndex itemsPerPage }
  }
}"""
JS = """
async (payload) => {
  const r = await fetch('/graphql', {method: 'POST', headers: {'content-type': 'application/json'},
                                     body: JSON.stringify(payload), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def gql(pg, payload, base_delay=7.0, max_attempts=6):
    """Gọi GraphQL có giãn nhịp: kho quảng cáo của Apple trả HTTP 429 (trang HTML) sau vài lệnh liên tiếp ở 03/11/2026,
    nên mỗi lệnh cách nhau base_delay giây và khi gặp 429 thì chờ 45·n giây rồi thử lại."""
    import time
    res = None
    for attempt in range(1, max_attempts + 1):
        time.sleep(base_delay)
        res = pg.evaluate(JS, payload)
        if res["status"] != 429:
            break
        print(f"   429 (lần {attempt}) — chờ {45 * attempt}s", flush=True)
        time.sleep(45 * attempt)
    try:
        return res["status"], json.loads(res["text"])
    except Exception:  # noqa: BLE001
        return res["status"], {"raw": res["text"][:500]}


def results_all(pg, typ, id_, range_, country="", max_pages=20):
    out, meta = [], {}
    for page in range(1, max_pages + 1):
        q = Q_RESULTS % {"page": page, "type": typ, "id": id_, "country": country, "range": range_}
        st, j = gql(pg, {"variables": {}, "query": q})
        sr = ((j.get("data") or {}).get("searchResults")) if isinstance(j, dict) else None
        if st != 200 or not sr:
            meta["error"] = f"HTTP {st}: {json.dumps(j)[:300]}"
            break
        out.extend(sr["data"])
        meta = {"dataStartDate": sr["dataStartDate"], "dataEndDate": sr["dataEndDate"], "totalResults": sr["pagination"]["totalResults"]}
        if len(out) >= sr["pagination"]["totalResults"] or not sr["data"]:
            break
    return out, meta


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adrepository.apple.com/", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(5000)

        # 1) gợi ý theo nhiều từ khoá
        sugg = {}
        for t in ["AF10 S.r.l.", "getcolora", "Duolingo"]:
            st, j = gql(pg, {"operationName": "Search", "variables": {"text": t}, "query": Q_SEARCH})
            sugg[t] = [(s["id"], s["type"], s["name"]) for s in ((j.get("data") or {}).get("search") or [])] if st == 200 else f"HTTP {st}"
            print(f"[search {t!r}] {sugg[t]}")
        (RAW / "suggestions.json").write_text(json.dumps(sugg, ensure_ascii=False, indent=1), encoding="utf-8")

        # 2) quảng cáo của Colora theo 3 khoảng
        for rng in ("LAST_90_DAYS", "LAST_180_DAYS", "LAST_YEAR"):
            ads, meta = results_all(pg, "APP", 6755427681, rng)
            (RAW / f"colora_app_{rng}.json").write_text(json.dumps({"range": rng, "meta": meta, "ads": ads}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[APP 6755427681 {rng}] meta={meta} n={len(ads)}")
            for a in ads:
                print("    ", a["adId"][:8], a["countryOrRegion"], a["placement"], a["format"], a["firstImpressionDate"][:10], a["lastImpressionDate"][:10], a["legalName"])
        # 3) theo nhà phát triển Ume Labs (id 1853816863)
        for rng in ("LAST_90_DAYS", "LAST_YEAR"):
            ads, meta = results_all(pg, "DEVELOPER", 1853816863, rng)
            (RAW / f"ume_labs_dev_{rng}.json").write_text(json.dumps({"range": rng, "meta": meta, "ads": ads}, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"[DEVELOPER 1853816863 {rng}] meta={meta} n={len(ads)} apps={sorted({(a['appId'], a['appName']) for a in ads})}")
        br.close()


if __name__ == "__main__":
    main()
