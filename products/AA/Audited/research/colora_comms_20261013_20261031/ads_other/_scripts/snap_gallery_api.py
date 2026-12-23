#!/usr/bin/env python3
"""Snap Ads Gallery API công khai (do chính trang adsgallery.snap.com gọi):
  POST https://adsapi.snapchat.com/v1/ads_library/ads/search?limit=10
       {"countries": [], "paying_advertiser_name": "<tên>"}   -> ad_previews[], paging.next_link
Thử nhiều tên nhà quảng cáo (Colora, Ume Labs, AF10...), phân trang tới hết hoặc tối đa N trang; lọc tên có chữ colora (không phải Colorado),
ume labs, af10; kèm đối chứng (Duolingo). Lưu thô.

Chạy:  python snap_gallery_api.py
"""
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "snap_gallery_api"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
URL = "https://adsapi.snapchat.com/v1/ads_library/ads/search?limit=10"
H = {"User-Agent": UA, "Content-Type": "application/json", "Origin": "https://adsgallery.snap.com",
     "Referer": "https://adsgallery.snap.com/", "Accept": "application/json, text/plain, */*"}
NAMES = ["Colora", "Colora App", "Colora: Adult Coloring Book", "Ume Labs", "AF10", "AF10 S.r.l.", "AF10 SRL", "Didi Plums",
         "Duolingo"]
HIT = re.compile(r"colora(?!d)|ume labs|af10|didi plums", re.I)


def fetch(name, max_pages=6):
    out, errs, url, n = [], [], URL, 0
    body = {"countries": [], "paying_advertiser_name": name}
    while url and n < max_pages:
        try:
            r = requests.post(url, headers=H, json=body if n == 0 else None, timeout=60) if n == 0 else requests.post(url, headers=H, json=body, timeout=60)
        except Exception as e:  # noqa: BLE001
            errs.append(f"requests: {e}")
            break
        if r.status_code != 200:
            errs.append(f"HTTP {r.status_code}: {r.text[:200]}")
            break
        j = r.json()
        out.extend(j.get("ad_previews") or [])
        url = (j.get("paging") or {}).get("next_link")
        n += 1
        time.sleep(0.8)
    return out, errs, n


def main():
    for name in NAMES:
        ads, errs, pages = fetch(name)
        (RAW / f"snap_{re.sub(r'[^A-Za-z0-9]+', '_', name)}.json").write_text(json.dumps({"name": name, "pages": pages, "errs": errs, "ads": ads}, ensure_ascii=False, indent=1), encoding="utf-8")
        accts = sorted({(a.get("ad_preview") or {}).get("ad_account_name") or "" for a in ads})
        hits = [a for a in ads if HIT.search(json.dumps(a.get("ad_preview") or {}, ensure_ascii=False)[:3000])]
        print(f"[{name!r}] trang={pages} quảng cáo={len(ads)} lỗi={errs} tài khoản={accts[:8]} khớp-tên={len(hits)}")


if __name__ == "__main__":
    sys.exit(main())
