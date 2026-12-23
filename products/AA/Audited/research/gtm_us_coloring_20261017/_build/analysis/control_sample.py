# -*- coding: utf-8 -*-
"""Mẫu đối chứng: app tô màu ra mắt 2025-2026 tìm được qua iTunes Search nhưng không nằm trong top-100 bảng xếp hạng đã chụp.
Đọc trang App Store để xem có dùng thẻ sự kiện (appEvents), ghi chú biên tập, số SKU IAP (T1/T2)."""
import csv, json, re, subprocess, sys, time, urllib.parse
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "store" / "control_sample_new_coloring_apps_us_20261017.csv"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
QUERIES = ["coloring book", "coloring app", "color by number", "paint by number", "adult coloring", "cozy coloring", "coloring games",
           "coloring pages", "digital coloring book", "mandala coloring", "coloring book for ipad", "relaxing coloring", "pixel art coloring"]


def curl(url, timeout=60):
    r = subprocess.run(["curl", "-s", "-L", "--compressed", "-m", str(timeout), "-A", UA, url], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def search(q):
    url = "https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": q, "country": "us", "entity": "software", "limit": 200})
    try:
        return json.loads(curl(url))["results"]
    except Exception:
        return []


def page_features(tid):
    html = curl(f"https://apps.apple.com/us/app/id{tid}")
    m = re.search(r'<script[^>]*id="serialized-server-data"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return None
    try:
        sm = json.loads(m.group(1))["data"][0]["data"]["shelfMapping"]
    except Exception:
        return None
    ev = sm.get("appEvents")
    n_ev = len(ev.get("items", [])) if isinstance(ev, dict) else 0
    ec = sm.get("editorsChoiceProductReviews")
    return {"app_events_n": n_ev, "editors_notes": bool(ec and ec.get("items"))}


def main():
    tracked = {r["track_id"] for r in csv.DictReader(open(BASE / "store/apps_us_snapshot_20261017.csv", encoding="utf-8-sig"))}
    tracked.add("6744361460")
    charts = {r["track_id"] for r in csv.DictReader(open(BASE / "store/charts_us_20261017_full.csv", encoding="utf-8-sig"))}
    cands = {}
    for q in QUERIES:
        for a in search(q):
            tid = str(a.get("trackId"))
            rel = (a.get("releaseDate") or "")[:10]
            if rel >= "2025-01-01" and tid not in tracked and tid not in cands:
                cands[tid] = {"app": a.get("trackName", "")[:50], "release": rel, "ratings": a.get("userRatingCount"), "genre": a.get("primaryGenreName"),
                              "seller": (a.get("sellerName") or "")[:40], "query": q}
        time.sleep(0.6)
    print("candidates", len(cands), flush=True)
    rows = []
    for tid, c in list(cands.items())[:90]:
        feat = page_features(tid)
        rows.append([tid, c["app"], c["release"], c["ratings"], c["genre"], c["seller"], c["query"], "Y" if tid in charts else "N",
                     feat["app_events_n"] if feat else "", feat["editors_notes"] if feat else ""])
        time.sleep(0.8)
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["track_id", "app", "release_date", "rating_count_us", "genre", "seller", "found_by_query", "in_captured_top100_charts", "app_events_n", "editors_notes_block"])
        w.writerows(rows)
    print("done", OUT, len(rows))


if __name__ == "__main__":
    main()
