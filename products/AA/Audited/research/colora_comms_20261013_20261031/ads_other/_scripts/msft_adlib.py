#!/usr/bin/env python3
"""Microsoft Ad Library (Bing, EU/EEA, công khai; API không cần đăng nhập, giới hạn chặt hơn):
  GET https://adlibrary.api.bingads.microsoft.com/api/v1/Advertisers?searchText=<tên>&top=<n>&skip=<k>
  GET https://adlibrary.api.bingads.microsoft.com/api/v1/Ads?searchText=<chữ>&advertiserId=<id>&startDate=yyyy-MM-dd&endDate=...&top=12
Thử tìm nhà quảng cáo Colora / Ume Labs / AF10 / getcolora và quảng cáo có chữ 'Colora' (cửa sổ 13–31/10/2026), kèm đối chứng.

Chạy:  python msft_adlib.py
"""
import json
import re
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "msft_adlib"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
BASE = "https://adlibrary.api.bingads.microsoft.com/api/v1/"
H = {"User-Agent": UA, "Accept": "application/json"}


def get(path, params):
    last = None
    for i in range(3):
        try:
            r = requests.get(BASE + path, params=params, headers=H, timeout=60)
        except Exception as e:  # noqa: BLE001
            last = ("ERR", str(e)[:200])
            time.sleep(3)
            continue
        if r.status_code == 200:
            try:
                return r.status_code, r.json()
            except Exception:  # noqa: BLE001
                return r.status_code, {"raw": r.text[:300]}
        last = (r.status_code, r.text[:300])
        if r.status_code == 429:
            time.sleep(20 * (i + 1))
        else:
            break
    return last


def main():
    out = {}
    for name in ["Colora", "Ume Labs", "AF10", "AF10 S.r.l.", "getcolora", "Duolingo"]:
        st, j = get("Advertisers", {"searchText": name, "top": 30})
        advs = (j.get("value") if isinstance(j, dict) else None) or (j if isinstance(j, list) else [])
        names = [(a.get("AdvertiserName"), a.get("AdvertiserCountry"), a.get("IsVerified"), a.get("AdvertiserId")) for a in advs] if isinstance(advs, list) else advs
        out[f"adv:{name}"] = {"http": st, "result": names if isinstance(names, list) else str(j)[:300]}
        hit = [n for n in names if isinstance(n, tuple) and re.search(r"colora(?!d)|ume labs|af10", str(n[0]), re.I)] if isinstance(names, list) else []
        print(f"[Advertisers {name!r}] HTTP {st}: n={len(names) if isinstance(names, list) else '-'} khớp={hit} mẫu={names[:4] if isinstance(names, list) else names}")
        time.sleep(2)
    for txt in ["Colora", "getcolora", "Colora coloring app"]:
        st, j = get("Ads", {"searchText": txt, "startDate": "2026-10-13", "endDate": "2026-10-31", "top": 12})
        ads = (j.get("value") if isinstance(j, dict) else None) or []
        out[f"ads:{txt}"] = {"http": st, "n": len(ads) if isinstance(ads, list) else None, "sample": [(a.get("AdvertiserName"), a.get("Title")) for a in ads[:5]] if isinstance(ads, list) else str(j)[:300]}
        print(f"[Ads searchText={txt!r} 13–31/10/2026] HTTP {st}: n={len(ads) if isinstance(ads, list) else '-'} mẫu={[(a.get('AdvertiserName'), (a.get('Title') or '')[:40]) for a in ads[:4]] if isinstance(ads, list) else str(j)[:200]}")
        time.sleep(2)
    (RAW / "msft_adlib_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
