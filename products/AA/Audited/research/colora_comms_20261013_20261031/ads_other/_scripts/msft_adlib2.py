#!/usr/bin/env python3
"""Microsoft Ad Library API (công khai): (1) in thân lỗi HTTP 400 của /Advertisers để biết giới hạn tham số khi không đăng nhập;
(2) phân trang /Ads?searchText=Colora (13–31/10/2026 và 01/01–12/10/2026), lấy mọi quảng cáo, lọc theo đích đến/ chữ có dấu hiệu của app Colora
(getcolora, 6755427681, app.getcolora, 'Colora: ', Ume Labs, AF10) và liệt kê nhà quảng cáo + tiêu đề + URL đích để loại các quảng cáo chỉ trùng động từ
tiếng Ý 'colora' (= tô màu).

Chạy:  python msft_adlib2.py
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
SIGN = re.compile(r"getcolora|6755427681|app\.getcolora|colora:|ume labs|af10|didi\s?plums", re.I)


def get(path, params):
    for i in range(4):
        r = requests.get(BASE + path, params=params, headers=H, timeout=60)
        if r.status_code == 429:
            time.sleep(15 * (i + 1))
            continue
        return r
    return r


def main():
    r = get("Advertisers", {"searchText": "Colora", "top": 30})
    print("Advertisers top=30 ->", r.status_code, r.text[:400])
    for top in (3, 5, 10):
        r = get("Advertisers", {"searchText": "Colora", "top": top})
        print(f"Advertisers top={top} -> {r.status_code}", r.text[:300].replace("\n", " "))
        if r.status_code == 200:
            break
    out = {}
    for wname, s, e in (("A_13oct_31oct", "2026-10-13", "2026-10-31"), ("B_1jan_12oct", "2026-01-01", "2026-10-12")):
        allads, skip = [], 0
        while skip < 600:
            rr = get("Ads", {"searchText": "Colora", "startDate": s, "endDate": e, "top": 12, "skip": skip})
            if rr.status_code != 200:
                print(wname, "skip", skip, "HTTP", rr.status_code, rr.text[:200])
                break
            j = rr.json()
            ads = j.get("value") if isinstance(j, dict) else j
            if not ads:
                break
            allads.extend(ads)
            if len(ads) < 12:
                break
            skip += 12
            time.sleep(1.2)
        out[wname] = allads
        hits = [a for a in allads if SIGN.search(json.dumps(a, ensure_ascii=False))]
        advs = sorted({a.get("AdvertiserName") or "" for a in allads})
        print(f"[{wname}] ads={len(allads)} nhà QC khác nhau={len(advs)} khớp-dấu-hiệu-app={len(hits)}")
        for a in hits[:10]:
            print("   HIT:", a.get("AdvertiserName"), "|", (a.get("Title") or "")[:80], "|", a.get("DestinationUrl"))
        print("   mẫu nhà QC:", advs[:25])
        print("   URL đích mẫu:", [a.get("DestinationUrl") for a in allads[:6]])
    (RAW / "ads_colora_search.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
