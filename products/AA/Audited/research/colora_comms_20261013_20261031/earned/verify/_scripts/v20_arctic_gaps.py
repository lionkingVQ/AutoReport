#!/usr/bin/env python3
"""Kiem chung doc lap: lap cac khoang con thieu cua quet Arctic Shift (bai Reddit co chu 'colora') bang cua so 1 ngay: r/Coloring 20-21/10, r/AdultColoring 15-19/10,
r/AlcoholMarkers 20-21/10 va 24-26/10. Ghi verify/arctic_gaps_0411.csv. Khong luu ten nguoi dung. Gioi han thoi gian bang --budget."""
from __future__ import annotations

import csv
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://arctic-shift.photon-reddit.com/api/"
S = requests.Session()
S.headers["User-Agent"] = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|didiplums", re.I)
GAPS = [("Coloring", ["2026-10-20", "2026-10-21", "2026-10-22"]), ("AdultColoring", ["2026-10-15", "2026-10-16", "2026-10-17", "2026-10-18", "2026-10-19", "2026-10-20"]),
        ("AlcoholMarkers", ["2026-10-20", "2026-10-21", "2026-10-22", "2026-10-24", "2026-10-25", "2026-10-26", "2026-10-27"])]
budget = int(sys.argv[1]) if len(sys.argv) > 1 else 300
t_end = time.time() + budget
rows = []
last = 0.0
for sub, days in GAPS:
    for d0 in days:
        if time.time() > t_end:
            break
        y, m, d = map(int, d0.split("-"))
        import datetime as dt
        d1 = (dt.date(y, m, d) + dt.timedelta(days=1)).isoformat()
        st = ""
        n = ""
        hit = []
        for attempt in range(2):
            wait = 2.5 - (time.time() - last)
            if wait > 0:
                time.sleep(wait)
            try:
                r = S.get(BASE + "posts/search", params={"subreddit": sub, "query": "colora", "after": d0 + "T00:00:00Z", "before": d1 + "T00:00:00Z", "limit": 100, "sort": "desc"}, timeout=70)
            except Exception as e:  # noqa: BLE001
                st = f"EXC {type(e).__name__}"
                last = time.time()
                time.sleep(5)
                continue
            last = time.time()
            if r.status_code == 200:
                data = r.json().get("data") or []
                st, n = "ok", len(data)
                hit = [x.get("id") for x in data if WORD.search(f"{x.get('title','')} {x.get('selftext','')}")]
                break
            st = f"HTTP {r.status_code} {r.text[:50]}"
            time.sleep(10)
        rows.append([sub, d0, d1, st, n, ";".join(hit)])
        print(rows[-1], flush=True)
        with (VERIFY / "arctic_gaps_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["subreddit", "after", "before", "status", "returned", "hit_ids"])
            w.writerows(rows)
print("DONE", len(rows))
