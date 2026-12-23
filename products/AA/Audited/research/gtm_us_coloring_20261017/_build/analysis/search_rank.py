# -*- coding: utf-8 -*-
"""Vị trí tìm kiếm hữu cơ (proxy) trên App Store Mỹ: iTunes Search API, entity=software, limit=200.
Thứ tự trả về của API xấp xỉ nhưng không bằng thứ tự hiển thị trong ứng dụng (T2, proxy)."""
import csv, json, sys, time, urllib.parse, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "store" / "search_rank_us_20261017.csv"
QUERIES = [
    "coloring book", "coloring book for adults", "adult coloring book", "coloring app", "coloring games", "coloring pages",
    "color by number", "paint by number", "coloring book for ipad", "digital coloring book", "apple pencil coloring", "ipad coloring app",
    "coloring for adults ipad", "procreate coloring", "marker coloring", "watercolor coloring", "mandala coloring", "relaxing coloring",
    "stress relief coloring", "cozy coloring", "calm coloring", "aesthetic coloring", "coloring book no ads", "free coloring book",
    "coloring book offline", "coloring with pencil", "coloring pages for adults", "digital coloring pages", "coloring book for seniors",
    "pixel art", "color therapy", "art coloring", "sketch and color", "coloring book ai",
]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}


def search(q):
    url = "https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": q, "country": "us", "entity": "software", "limit": 200})
    for i in range(3):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode("utf-8"))["results"]
        except Exception:
            time.sleep(2)
    return []


def main():
    snap = list(csv.DictReader(open(BASE / "store/apps_us_snapshot_20261017.csv", encoding="utf-8-sig")))
    tracked = {r["track_id"]: r["app"] for r in snap}
    tracked["6744361460"] = "Artasy - Cozy Coloring Book (tham chiếu công khai)"
    rows = []
    for q in QUERIES:
        res = search(q)
        for pos, a in enumerate(res, 1):
            tid = str(a.get("trackId"))
            if tid in tracked:
                rows.append([q, pos, tid, tracked[tid][:40], len(res)])
        time.sleep(0.6)
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["query", "rank_in_search_api", "track_id", "app", "results_returned"])
        w.writerows(rows)
    print("wrote", OUT, len(rows))


if __name__ == "__main__":
    main()
