#!/usr/bin/env python3
"""Pinterest Ads Repository (DSA): gọi API công khai mà chính trang dùng, từ trong trang (fetch cùng nguồn gốc):
  GET /resource/ApiResource/get/?source_url=/ads-repository/&data={"options":{"url":"/ads/v4/ads_repository/advertiser_names",
        "data":{"search_text":"<từ khoá>"}},"context":{}}
  GET ... {"url":"/ads/v4/ads_repository/ad_library","data":{"start_date","end_date","country","advertiser_name","page_size"}}
Bước 1: gợi ý tên nhà quảng cáo cho nhiều từ khoá (Colora, Ume Labs, AF10, getcolora, Didi...).
Bước 2: với nhà quảng cáo trùng tên 'colora' (chữ thường), quét 30 nước x 12 tháng gần nhất; in số quảng cáo và vài trường.
Lưu thô vào ../_raw/pinterest_repo/.
"""
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "pinterest_repo"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
COUNTRIES = {"AT": "Austria", "BE": "Belgium", "BR": "Brazil", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czech Republic",
             "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE": "Germany", "GR": "Greece", "HU": "Hungary",
             "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg", "MT": "Malta", "NL": "Netherlands",
             "NO": "Norway", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia", "SI": "Slovenia", "ES": "Spain",
             "SE": "Sweden", "TR": "Turkey"}

JS = """
async ([url, hdrs]) => {
  const r = await fetch(url, {credentials: 'include', headers: hdrs});
  return {status: r.status, text: await r.text()};
}
"""
HDRS = {"accept": "application/json, text/javascript, */*, q=0.01", "x-requested-with": "XMLHttpRequest",
        "x-pinterest-appstate": "active", "x-pinterest-source-url": "/ads-repository/",
        "x-pinterest-pws-handler": "sterling/ads-repository.js", "x-app-version": ""}


def api(pg, inner, tries=2):
    data = json.dumps({"options": inner, "context": {}}, separators=(",", ":"))
    url = "/resource/ApiResource/get/?source_url=" + urllib.parse.quote("/ads-repository/", safe="") + "&data=" + urllib.parse.quote(data, safe="") + f"&_={int(time.time() * 1000)}"
    last = None
    for i in range(tries):
        res = pg.evaluate(JS, [url, HDRS])
        last = res
        if res["status"] == 200:
            try:
                return res["status"], json.loads(res["text"])
            except Exception:  # noqa: BLE001
                return res["status"], {"raw": res["text"][:300]}
        time.sleep(2 * (i + 1))
    return last["status"], {"raw": last["text"][:300]}


def suggest(pg, text):
    st, j = api(pg, {"url": "/ads/v4/ads_repository/advertiser_names", "data": {"search_text": text}})
    try:
        return st, j["resource_response"]["data"]["advertiser_names"]
    except Exception:  # noqa: BLE001
        return st, j


def ads(pg, country, name, start="2025-11-04", end="2026-11-03", page_size=24):
    d = {"start_date": start, "end_date": end, "country": country, "page_size": page_size}
    if name:
        d["advertiser_name"] = name
    st, j = api(pg, {"url": "/ads/v4/ads_repository/ad_library", "data": d})
    try:
        return st, j["resource_response"]["data"]
    except Exception:  # noqa: BLE001
        return st, j


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_req(r):
            if "ads_repository" in urllib.parse.unquote(r.url) and not HDRS["x-app-version"]:
                v = r.headers.get("x-app-version")
                if v:
                    HDRS["x-app-version"] = v

        pg.on("request", on_req)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        print("x-app-version bắt được:", HDRS["x-app-version"])
        # Bước 1: gợi ý
        sug = {}
        for t in ["Colora", "colora", "Colora App", "Ume Labs", "Ume", "AF10", "AF10 S.r.l.", "getcolora", "Didi Plums", "Duolingo"]:
            st, names = suggest(pg, t)
            sug[t] = names if isinstance(names, list) else f"HTTP {st}: {str(names)[:150]}"
            near = [n for n in names if re.search(r"colora(?!d)|ume labs|af10|didi", n, re.I)] if isinstance(names, list) else names
            print(f"[suggest {t!r}] n={len(names) if isinstance(names, list) else '-'} khớp={near}")
            time.sleep(1.2)
        (RAW / "suggestions.json").write_text(json.dumps(sug, ensure_ascii=False, indent=1), encoding="utf-8")
        # Bước 2: quét 30 nước cho 'colora'
        found = {}
        for cc in COUNTRIES:
            st, data = ads(pg, cc, "colora")
            pins = (data.get("pin_ids_with_metadata") if isinstance(data, dict) else None) or []
            print(f"[colora {cc}] HTTP {st}: {len(pins)} quảng cáo" + ("" if pins else f" | {str(data)[:120] if not isinstance(data, dict) or 'pin_ids' not in data else ''}"))
            if pins:
                found[cc] = pins
            time.sleep(1.2)
        (RAW / "colora_ads_by_country.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
        # đối chứng: một nhà quảng cáo thật ở FR trong 5 ngày gần nhất (trang mặc định) và 12 tháng
        st, data = ads(pg, "FR", "Temu.France", start="2026-10-29", end="2026-11-03")
        print("[control FR Temu.France 5 ngày]", st, len((data or {}).get("pin_ids_with_metadata") or []) if isinstance(data, dict) else data)
        br.close()


if __name__ == "__main__":
    main()
