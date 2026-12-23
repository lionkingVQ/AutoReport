#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — Apple Ad Repository qua API REST chính thức (https://adrepository.apple.com/api/v1):
 (1) đọc lại quảng cáo của APP 6755427681 và DEVELOPER 1853816863 (LAST_90_DAYS, LAST_YEAR): còn đúng 3 quảng cáo NL 14-16/09/2026?
 (2) 'dataEndDate' hôm nay là ngày nào (kho trễ tới 29/10 hôm 03/11 — đã phủ 30-31/10 chưa?)
 (3) đối chứng độ mới: NL / DE / FR trang 1 -> lastImpressionDate muộn nhất.
Giãn nhịp 2 giây/lệnh. Đầu ra: ../_raw/v2/apple_recheck_20261104.json
"""
import json
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://adrepository.apple.com/api/v1"
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
       "Accept": "application/json"}


def get(path, params, tries=4, delay=2.0):
    url = BASE + path + "?" + urllib.parse.urlencode(params, safe="=;(),'")
    for i in range(1, tries + 1):
        time.sleep(delay)
        try:
            r = requests.get(url, headers=HDR, timeout=40)
        except Exception as e:  # noqa: BLE001
            print(f"   lỗi {type(e).__name__} lần {i}", flush=True)
            time.sleep(8 * i)
            continue
        if r.status_code == 429:
            print(f"   429 lần {i}, chờ {30 * i}s", flush=True)
            time.sleep(30 * i)
            continue
        try:
            return r.status_code, r.json()
        except Exception:  # noqa: BLE001
            return r.status_code, {"raw": r.text[:300]}
    return None, {"error": "hết lần thử"}


def ads(ql, limit=50, maxpages=3):
    out, off, meta = [], 0, {}
    for _ in range(maxpages):
        st, b = get("/ad-repository-ads", {"ql": ql, "offset": off, "limit": limit})
        if st != 200:
            return out, {"status": st, "body": str(b)[:300]}
        out.extend(b.get("data") or [])
        meta = {k: b.get(k) for k in ("dataStartDate", "dataEndDate", "pagination")}
        tot = (b.get("pagination") or {}).get("totalResults", 0)
        off += limit
        if off >= tot or not b.get("data"):
            break
    return out, meta


def main():
    res = {"read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    for typ, id_ in (("APP", "6755427681"), ("DEVELOPER", "1853816863")):
        for preset in ("LAST_90_DAYS", "LAST_YEAR"):
            a, meta = ads(f"type=={typ};id=={id_};datePreset=={preset}")
            rows = [(x["adId"][:8], x["countryOrRegion"], str(x["firstImpressionDate"])[:10], str(x["lastImpressionDate"])[:10], x["placement"], x["format"]) for x in a]
            res[f"{typ}_{preset}"] = {"meta": meta, "n": len(a), "rows": rows}
            print(f"[{typ} {id_} {preset}] n={len(a)} meta={meta}", flush=True)
            for r in rows:
                print("    ", r, flush=True)
    # đối chứng độ mới
    for cc in ("NL", "DE", "FR"):
        st, b = get("/ad-repository-ads", {"ql": f"type==COUNTRY;countryOrRegion=in=({cc});datePreset==LAST_90_DAYS", "offset": 0, "limit": 50})
        print(f"[ql thử type==COUNTRY {cc}] HTTP {st} {str(b)[:200]}", flush=True)
        break
    res["control"] = {}
    for cc in ("NL", "DE", "FR"):
        st, b = get("/ad-repository-ads", {"ql": f"countryOrRegion=in=({cc});datePreset==LAST_90_DAYS", "offset": 0, "limit": 50})
        if st == 200:
            data = b.get("data") or []
            mx = max((str(x["lastImpressionDate"])[:10] for x in data), default="")
            res["control"][cc] = {"total": (b.get("pagination") or {}).get("totalResults"), "n_page1": len(data), "max_last_page1": mx, "dataEndDate": b.get("dataEndDate")}
        else:
            res["control"][cc] = {"http": st, "body": str(b)[:200]}
        print(f"[control {cc} 90d] {res['control'][cc]}", flush=True)
    (RAW / "apple_recheck_20261104.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
