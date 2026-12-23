"""Thống kê số lượng rating/review của các app học tiếng Hàn (iOS + Android, VN).

iOS: iTunes lookup/search API (userRatingCount = tổng số rating VN storefront).
Android: fetch trang Google Play + parse JSON-LD aggregateRating (ratingCount).
Chỉ đọc số công khai, không scrape nội dung.
"""
from __future__ import annotations
import json, re, sys
import requests
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")

# name, iOS id (0 = search theo term), Android package, search term
APPS = [
    ("HeyKorea",            "6449217947", "com.eup.heykorea",   "heykorea học tiếng hàn"),
    ("LingoDeer",           "1261193709", "com.lingodeer",      "lingodeer"),
    ("Eggbun Learn Korean", "1082966024", "com.eggbun.chatlearn", "eggbun learn korean"),
    ("Memrise",             "635966718",  "com.memrise.android.memrisecompanion", "memrise"),
    ("Todaii Easy Korean",  "1441601041", "mobi.eup.konews",    "todaii easy korean"),
    ("Duolingo",            "570060128",  "com.duolingo",       "duolingo"),
]

def ios_counts(ios_id, term):
    s = requests.Session(); s.headers.update({"User-Agent": UA})
    try:
        if ios_id and ios_id != "0":
            r = s.get(f"https://itunes.apple.com/lookup?id={ios_id}&country=vn", timeout=25)
        else:
            r = s.get("https://itunes.apple.com/search", params={
                "term": term, "country": "vn", "entity": "software", "limit": 1}, timeout=25)
        d = r.json()
        if not d.get("results"):
            return {"found": False}
        a = d["results"][0]
        return {"found": True, "id": a.get("trackId"), "name": a.get("trackName"),
                "count": a.get("userRatingCount"), "avg": a.get("averageUserRating"),
                "count_cur": a.get("userRatingCountForCurrentVersion")}
    except Exception as e:
        return {"found": False, "err": f"{type(e).__name__}"}

def android_counts(pkg):
    s = requests.Session(); s.headers.update({"User-Agent": UA, "Accept-Language": "vi-VN,vi;q=0.9"})
    try:
        r = s.get(f"https://play.google.com/store/apps/details?id={pkg}&hl=vi&gl=VN", timeout=25)
        html = r.text
        # JSON-LD aggregateRating
        m_cnt = re.search(r'"ratingCount"\s*:\s*"?(\d[\d,\.]*)"?', html)
        m_val = re.search(r'"ratingValue"\s*:\s*"?([\d\.]+)"?', html)
        cnt = m_cnt.group(1).replace(",", "").replace(".", "") if m_cnt else None
        # fallback: chuỗi "N nghìn/N tr bài đánh giá" khó parse chính xác -> ưu tiên JSON-LD
        return {"found": r.status_code == 200 and cnt is not None,
                "count": int(cnt) if cnt else None,
                "avg": float(m_val.group(1)) if m_val else None,
                "http": r.status_code}
    except Exception as e:
        return {"found": False, "err": f"{type(e).__name__}"}

def main():
    print(f"{'App':22s} {'iOS ratings':>12s} {'iOS avg':>8s} {'Android ratings':>16s} {'Adr avg':>8s}")
    print("-" * 72)
    tot_ios = tot_adr = 0
    rows = []
    for name, iid, pkg, term in APPS:
        io = ios_counts(iid, term)
        ad = android_counts(pkg)
        ic = io.get("count") or 0
        ac = ad.get("count") or 0
        tot_ios += ic; tot_adr += ac
        rows.append((name, io, ad))
        print(f"{name:22s} {ic:>12,d} {str(io.get('avg') or '-'):>8s} {ac:>16,d} {str(ad.get('avg') or '-'):>8s}"
              + ("" if io.get("found") else f"  [iOS:{io}]")
              + ("" if ad.get("found") else f"  [Adr:{ad}]"))
    print("-" * 72)
    print(f"{'TỔNG 5 app':22s} {tot_ios:>12,d} {'':>8s} {tot_adr:>16,d}")
    print(f"\nTổng rating cả 2 nền: {tot_ios + tot_adr:,d}")
    print("\nGhi chú: iOS 'ratings' = userRatingCount VN storefront (rating, gồm cả không có text).")
    print("Android 'ratings' = ratingCount toàn cầu (Play không tách theo quốc gia).")

if __name__ == "__main__":
    main()
