#!/usr/bin/env python3
"""Kiem chung doc lap: lap khoang thieu cua Arctic Shift bang cach LIET KE het bai trong cua so (khong dung tham so query -> tranh timeout tim toan van),
phan trang bang 'before', loc chu 'colora|getcolora|didi plums' phia client. Khoang: r/Coloring 20-22/10, r/AdultColoring 15-20/10, r/AlcoholMarkers 20-22/10 + 24-27/10.
Ghi verify/arctic_gaps_nolist_0411.csv (so bai liet ke duoc moi khoang, bai som nhat/muon nhat, so hit). Khong luu ten nguoi dung."""
from __future__ import annotations

import csv
import datetime as dt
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
APP = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)
GAPS = [("Coloring", "2026-10-20", "2026-10-22"), ("AdultColoring", "2026-10-15", "2026-10-20"), ("AlcoholMarkers", "2026-10-20", "2026-10-22"), ("AlcoholMarkers", "2026-10-24", "2026-10-27")]
budget = int(sys.argv[1]) if len(sys.argv) > 1 else 200
t_end = time.time() + budget
last = [0.0]


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get(params):
    for attempt in range(2):
        w = 2.2 - (time.time() - last[0])
        if w > 0:
            time.sleep(w)
        try:
            r = S.get(BASE + "posts/search", params=params, timeout=60)
        except Exception as e:  # noqa: BLE001
            last[0] = time.time()
            time.sleep(4)
            continue
        last[0] = time.time()
        if r.status_code == 200:
            return r.json().get("data") or [], "ok"
        time.sleep(8)
        st = f"HTTP {r.status_code}"
    return None, st if 'st' in dir() else "fail"


rows = []
for sub, a, b in GAPS:
    if time.time() > t_end:
        break
    before = b + "T00:00:00Z"
    after = a + "T00:00:00Z"
    n_total, hits, status, oldest, newest = 0, [], "ok", "", ""
    for page in range(8):
        if time.time() > t_end:
            status = "budget"
            break
        d, st = get({"subreddit": sub, "after": after, "before": before, "limit": 100, "sort": "desc", "fields": "id,created_utc,title,selftext,url"})
        if d is None:
            status = st
            break
        n_total += len(d)
        for x in d:
            txt = f"{x.get('title','')} {x.get('selftext','')} {x.get('url','')}"
            if WORD.search(txt):
                hits.append((x["id"], iso(x["created_utc"]), bool(APP.search(txt)), (x.get("title") or "")[:80]))
        if d:
            newest = newest or iso(d[0]["created_utc"])
            oldest = iso(d[-1]["created_utc"])
        if len(d) < 100:
            break
        before = iso(d[-1]["created_utc"])
    rows.append([sub, a, b, status, n_total, newest, oldest, len(hits), str(hits)[:300]])
    print(rows[-1], flush=True)
    with (VERIFY / "arctic_gaps_nolist_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["subreddit", "after", "before", "status", "posts_listed", "newest", "oldest", "word_hits", "hits_detail"])
        w.writerows(rows)
print("DONE")
