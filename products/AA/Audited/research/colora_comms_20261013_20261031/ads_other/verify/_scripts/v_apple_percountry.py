#!/usr/bin/env python3
"""VERIFY ads_other — Apple Ad Repository API REST chính thức: quét TỪNG nước EU (25) cho APP 6755427681 và DEVELOPER 1853816863
(datePreset LAST_YEAR) — đường khác với truy vấn 'country: []' (tất cả nước) của agent thu thập; thêm 'ad-repository-ads/{adId}' cho adId còn thiếu
và đối chứng độ mới: một nhà phát triển lớn ở NL (Duolingo 570060151) để xem lastImpressionDate muộn nhất.
Đầu ra: ../_raw/apple_rest/percountry.json + in tóm tắt."""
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
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
       "Accept": "application/json"}
COUNTRIES = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LU NL PL PT RO SK SI ES SE".split()
sys.stdout.reconfigure(encoding="utf-8")


def get(path, params, to=25, tries=3, delay=1.5):
    url = BASE + path + "?" + urllib.parse.urlencode(params, safe="=;(),'")
    for i in range(1, tries + 1):
        time.sleep(delay)
        try:
            r = requests.get(url, headers=HDR, timeout=to)
        except Exception as e:  # noqa: BLE001
            print(f"   lỗi {type(e).__name__} lần {i} ({path})", flush=True)
            time.sleep(8 * i)
            continue
        if r.status_code == 429:
            print(f"   429 lần {i}", flush=True)
            time.sleep(30 * i)
            continue
        try:
            return r.status_code, r.json()
        except Exception:  # noqa: BLE001
            return r.status_code, {"raw": r.text[:200]}
    return None, {"error": "hết lần thử"}


def ads(typ, id_, cc, preset="LAST_YEAR"):
    ql = f"type=={typ};id=={id_};countryOrRegion=in=({cc});datePreset=={preset}"
    out, off = [], 0
    meta = {}
    while True:
        st, b = get("/ad-repository-ads", {"ql": ql, "offset": off, "limit": 50})
        if st != 200:
            return None, {"status": st, "body": str(b)[:200]}
        out.extend(b.get("data") or [])
        meta = {k: b.get(k) for k in ("dataStartDate", "dataEndDate")}
        tot = (b.get("pagination") or {}).get("totalResults", 0)
        off += 50
        if off >= tot or not b.get("data"):
            break
    return out, meta


def main():
    res = {"per_country": {}, "control": {}}
    for typ, id_ in (("APP", 6755427681), ("DEVELOPER", 1853816863)):
        for cc in COUNTRIES:
            a, meta = ads(typ, id_, cc)
            n = None if a is None else len(a)
            res["per_country"][f"{typ}|{cc}"] = {"n": n, "rows": [(x["adId"][:8], str(x["firstImpressionDate"])[:10], str(x["lastImpressionDate"])[:10], x["placement"], x["format"]) for x in (a or [])], "meta": meta}
            print(f"[{typ} {cc}] n={n} {[(x['adId'][:8], str(x['firstImpressionDate'])[:10], str(x['lastImpressionDate'])[:10]) for x in (a or [])]}", flush=True)
    # đối chứng độ mới: Duolingo developer ở NL, LAST_90_DAYS -> lastImpressionDate muộn nhất
    out, off, mx, tot = [], 0, "", None
    for _ in range(3):
        st, b = get("/ad-repository-ads", {"ql": "type==DEVELOPER;id==570060151;countryOrRegion=in=(NL);datePreset==LAST_90_DAYS", "offset": off, "limit": 50})
        if st != 200:
            break
        out.extend(b.get("data") or [])
        tot = (b.get("pagination") or {}).get("totalResults")
        off += 50
        if off >= (tot or 0):
            break
    if out:
        mx = max(str(x["lastImpressionDate"])[:10] for x in out)
    res["control"]["Duolingo_NL_90d"] = {"total": tot, "retrieved": len(out), "max_lastImpressionDate": mx, "dataEndDate": (b or {}).get("dataEndDate")}
    print("[control Duolingo NL 90d]", res["control"]["Duolingo_NL_90d"], flush=True)
    (RAW / "percountry.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
