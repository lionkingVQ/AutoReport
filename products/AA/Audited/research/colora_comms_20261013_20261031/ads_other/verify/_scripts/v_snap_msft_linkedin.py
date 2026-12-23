#!/usr/bin/env python3
"""VERIFY ads_other — chạy lại + đường khác cho Snap Ads Gallery, Microsoft Ad Library, Pinterest (gợi ý tên mở rộng), LinkedIn (từ khoá theo nội dung).
  Snap: POST adsapi.snapchat.com/v1/ads_library/ads/search (paying_advertiser_name) — tên Colora (biến thể mới) + đối chứng; in cấu trúc ad_preview để biết trường ngày/nước.
  Microsoft: GET adlibrary.api.bingads.microsoft.com/api/v1/Advertisers|Ads — chữ tìm khác ('Colora: Adult Coloring Book', 'getcolora', 'Didi Plums', 'coloring app'...), cửa sổ 13-31/10.
Không đăng nhập. Đầu ra: ../_raw/libs/*.json + in tóm tắt."""
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "libs"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
SNAP_URL = "https://adsapi.snapchat.com/v1/ads_library/ads/search?limit=10"
SNAP_H = {"User-Agent": UA, "Content-Type": "application/json", "Origin": "https://adsgallery.snap.com", "Referer": "https://adsgallery.snap.com/", "Accept": "application/json, text/plain, */*"}
SNAP_NAMES = ["Colora", "colora", "Colora Inc", "Colora LLC", "Colora Labs", "Colora App", "Colora Coloring", "Colora - Coloring Community", "Colora: Coloring Community", "getcolora",
              "Ume Labs", "UME LABS", "Ume Labs LLC", "AF10", "AF10 S.R.L.", "AF10 Srl", "Didi Plums", "Supercell", "Duolingo", "Spotify", "King", "Calm"]
HIT = re.compile(r"colora(?!d)|ume labs|af10|didi plums|getcolora", re.I)
MS_BASE = "https://adlibrary.api.bingads.microsoft.com/api/v1/"
MS_H = {"User-Agent": UA, "Accept": "application/json"}
MS_SIGN = re.compile(r"getcolora|6755427681|app\.getcolora|colora:|ume labs|af10|didi\s?plums", re.I)


def snap_fetch(name, max_pages=6):
    out, errs, url, n = [], [], SNAP_URL, 0
    body = {"countries": [], "paying_advertiser_name": name}
    while url and n < max_pages:
        try:
            r = requests.post(url, headers=SNAP_H, json=body, timeout=60)
        except Exception as e:  # noqa: BLE001
            errs.append(f"requests: {e}")
            break
        if r.status_code != 200:
            errs.append(f"HTTP {r.status_code}: {r.text[:160]}")
            if r.status_code == 429:
                time.sleep(20)
            break
        j = r.json()
        out.extend(j.get("ad_previews") or [])
        url = (j.get("paging") or {}).get("next_link")
        n += 1
        time.sleep(1.0)
    return out, errs, n


def ms_get(path, params):
    r = None
    for i in range(4):
        r = requests.get(MS_BASE + path, params=params, headers=MS_H, timeout=60)
        if r.status_code == 429:
            time.sleep(15 * (i + 1))
            continue
        return r
    return r


def main():
    out = {"snap": {}, "msft": {}}
    # ---- Snap
    sample_printed = False
    for name in SNAP_NAMES:
        ads, errs, pages = snap_fetch(name)
        accts = sorted({(a.get("ad_preview") or {}).get("ad_account_name") or (a.get("ad_preview") or {}).get("paying_advertiser_name") or "" for a in ads})
        hits = [a for a in ads if HIT.search(json.dumps(a.get("ad_preview") or {}, ensure_ascii=False)[:3000])]
        out["snap"][name] = {"pages": pages, "n": len(ads), "errs": errs, "accounts": accts[:10], "name_hits": len(hits)}
        print(f"[snap {name!r}] trang={pages} n={len(ads)} lỗi={errs} tài khoản={accts[:6]} khớp-tên={len(hits)}", flush=True)
        if ads and not sample_printed:
            print("   cấu trúc ad_preview (khoá):", sorted((ads[0].get("ad_preview") or ads[0]).keys())[:30])
            print("   mẫu:", json.dumps(ads[0], ensure_ascii=False)[:900])
            sample_printed = True
        time.sleep(1.0)
    # ---- Microsoft
    for text in ["Colora", "Colora: Adult Coloring Book", "Colora Coloring Community", "getcolora", "getcolora.com", "Ume Labs", "AF10", "Didi Plums", "Ohuhu Palette Generator", "coloring app", "colouring app", "adult coloring book"]:
        rr = ms_get("Advertisers", {"searchText": text, "top": 24})
        n_adv, names = None, []
        try:
            j = rr.json()
            v = j.get("value") if isinstance(j, dict) else j
            names = [x.get("AdvertiserName") or x.get("Name") for x in (v or [])]
            n_adv = len(names)
        except Exception:  # noqa: BLE001
            names = [rr.text[:100]]
        out["msft"][f"Advertisers|{text}"] = {"http": rr.status_code, "n": n_adv, "names": names[:24]}
        print(f"[msft Advertisers {text!r}] HTTP {rr.status_code} n={n_adv} {names[:8]}", flush=True)
        time.sleep(1.0)
    for text in ["Colora", "Colora: Adult Coloring Book", "getcolora", "Colora Coloring Community", "coloring app", "colouring app", "adult coloring book", "Didi Plums"]:
        allads, skip = [], 0
        while skip < 240:
            rr = ms_get("Ads", {"searchText": text, "startDate": "2026-10-13", "endDate": "2026-10-31", "top": 12, "skip": skip})
            if rr.status_code != 200:
                print(f"   [msft Ads {text!r}] skip={skip} HTTP {rr.status_code} {rr.text[:100]}")
                break
            j = rr.json()
            ads = j.get("value") if isinstance(j, dict) else j
            if not ads:
                break
            allads.extend(ads)
            if len(ads) < 12:
                break
            skip += 12
            time.sleep(1.0)
        hits = [a for a in allads if MS_SIGN.search(json.dumps(a, ensure_ascii=False))]
        advs = sorted({a.get("AdvertiserName") or "" for a in allads})
        out["msft"][f"Ads|{text}"] = {"n": len(allads), "n_adv": len(advs), "app_hits": len(hits), "advertisers_sample": advs[:12],
                                      "dest_sample": [a.get("DestinationUrl") for a in allads[:4]]}
        print(f"[msft Ads {text!r} 13-31/10] n={len(allads)} nhà QC={len(advs)} khớp-dấu-hiệu-app={len(hits)} mẫu={advs[:8]}", flush=True)
        for a in hits[:5]:
            print("      HIT:", a.get("AdvertiserName"), "|", (a.get("Title") or "")[:80], "|", a.get("DestinationUrl"))
        time.sleep(1.0)
    (RAW / "v_snap_msft_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
