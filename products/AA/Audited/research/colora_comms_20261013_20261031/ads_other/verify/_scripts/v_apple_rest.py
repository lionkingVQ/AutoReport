#!/usr/bin/env python3
"""VERIFY ads_other — Apple Ad Repository qua API REST CHÍNH THỨC (developer.apple.com/support/downloads/Ad-Repository.pdf, v1),
khác đường GraphQL mà agent thu thập đã dùng.
  1) ad-repository-entities?name=...   (gợi ý APP / DEVELOPER)
  2) ad-repository-ads?ql=type==APP;id==...;datePreset==...   (có/không countryOrRegion)
  3) ad-repository-ads/{adId}?datePreset=...   (ad variations — kiểm trang chi tiết thật sự có dữ liệu)
  4) quét từng nước EU cho APP + DEVELOPER (LAST_YEAR)
Giãn nhịp để tránh 429. Đầu ra: ../_raw/apple_rest/*.json  (không đăng nhập, không khoá).
"""
import json
import sys
import time
import urllib.parse
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "apple_rest"
RAW.mkdir(parents=True, exist_ok=True)
BASE = "https://adrepository.apple.com/api/v1"
HDR = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "en-US,en;q=0.9",
}
COUNTRIES = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LU NL PL PT RO SK SI ES SE".split()
APP_ID = "6755427681"
DEV_ID = "1853816863"


def get(path, params=None, delay=2.0, tries=5):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params, safe="=;(),'")
    last = None
    for i in range(1, tries + 1):
        time.sleep(delay)
        try:
            r = requests.get(url, headers=HDR, timeout=60)
        except Exception as e:  # noqa: BLE001
            last = {"status": None, "error": str(e)[:200], "url": url}
            time.sleep(10 * i)
            continue
        ct = r.headers.get("content-type", "")
        if r.status_code == 429:
            print(f"   429 lần {i}: chờ {30 * i}s", flush=True)
            last = {"status": 429, "url": url, "text": r.text[:200]}
            time.sleep(30 * i)
            continue
        try:
            body = r.json()
        except Exception:  # noqa: BLE001
            body = {"raw": r.text[:400]}
        return {"status": r.status_code, "ct": ct, "url": url, "body": body}
    return last


def ads_query(typ, id_, preset, country=None, limit=50):
    ql = f"type=={typ};id=={id_};datePreset=={preset}"
    if country:
        ql += f";countryOrRegion=in=({','.join(country)})"
    out, offset, meta = [], 0, {}
    while True:
        res = get("/ad-repository-ads", {"ql": ql, "offset": offset, "limit": limit})
        if not res or res.get("status") != 200:
            return out, {"error": res}
        b = res["body"]
        data = b.get("data") or []
        out.extend(data)
        meta = {k: b.get(k) for k in ("dataStartDate", "dataEndDate", "pagination")}
        tot = (b.get("pagination") or {}).get("totalResults", 0)
        offset += limit
        if offset >= tot or not data:
            break
    return out, meta


def main():
    summary = {}
    # 1) entities
    ent = {}
    for name in ["Colora", "Colora: Adult", "Colora Coloring", "Ume Labs", "Ume", "AF10", "Didi Plums", "Plums", "Coloring Community", "Cozy Pages", "getcolora", "colouring"]:
        res = get("/ad-repository-entities", {"name": name, "types": "APP,DEVELOPER", "offset": 0, "limit": 50})
        body = (res or {}).get("body") or {}
        ent[name] = {"status": (res or {}).get("status"), "data": body.get("data"), "pagination": body.get("pagination"), "raw": body.get("raw")}
        print(f"[entities {name!r}] status={ent[name]['status']} data={json.dumps(ent[name]['data'], ensure_ascii=False)[:300]}")
    (RAW / "entities.json").write_text(json.dumps(ent, ensure_ascii=False, indent=1), encoding="utf-8")
    summary["entities"] = {k: (v["data"] if v["data"] is not None else v) for k, v in ent.items()}

    # 2) ads: APP + DEVELOPER × 3 khoảng
    summary["ads_all_countries"] = {}
    for typ, id_ in (("APP", APP_ID), ("DEVELOPER", DEV_ID)):
        for preset in ("LAST_90_DAYS", "LAST_180_DAYS", "LAST_YEAR"):
            ads, meta = ads_query(typ, id_, preset)
            (RAW / f"ads_{typ}_{id_}_{preset}.json").write_text(json.dumps({"meta": meta, "ads": ads}, ensure_ascii=False, indent=1), encoding="utf-8")
            row = [(a["adId"][:8], a["countryOrRegion"], a["placement"], a["format"], str(a["firstImpressionDate"])[:10], str(a["lastImpressionDate"])[:10], a.get("appName")) for a in ads]
            print(f"[ads {typ} {id_} {preset}] meta={meta} n={len(ads)}")
            for r in row:
                print("    ", r)
            summary["ads_all_countries"][f"{typ}_{preset}"] = {"meta": meta, "n": len(ads), "rows": row}

    # 3) ad variations cho từng adId
    var = {}
    ads, _ = ads_query("APP", APP_ID, "LAST_YEAR")
    for a in ads:
        res = get(f"/ad-repository-ads/{a['adId']}", {"datePreset": "LAST_YEAR"})
        var[a["adId"]] = res
        b = (res or {}).get("body") or {}
        d = b.get("data") if isinstance(b, dict) else None
        print(f"[variations {a['adId'][:8]}] status={(res or {}).get('status')} keys={list(d.keys()) if isinstance(d, dict) else str(b)[:200]}")
        if isinstance(d, dict):
            print("    appIconVariations:", len(d.get("appIconVariations") or []), "adLocaleVariations:", json.dumps(d.get("adLocaleVariations"), ensure_ascii=False)[:500])
    (RAW / "variations.json").write_text(json.dumps(var, ensure_ascii=False, indent=1), encoding="utf-8")

    # 4) quét từng nước EU
    summary["per_country"] = {}
    for typ, id_ in (("APP", APP_ID), ("DEVELOPER", DEV_ID)):
        for cc in COUNTRIES:
            ads_c, meta_c = ads_query(typ, id_, "LAST_YEAR", country=[cc])
            n = len(ads_c)
            summary["per_country"][f"{typ}_{cc}"] = {"n": n, "meta": meta_c if n == 0 else None, "rows": [(a["adId"][:8], str(a["firstImpressionDate"])[:10], str(a["lastImpressionDate"])[:10], a["placement"]) for a in ads_c]}
            print(f"[{typ} {cc} LAST_YEAR] n={n} {meta_c if (n == 0 or 'error' in (meta_c or {})) else ''}", flush=True)
    (RAW / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
