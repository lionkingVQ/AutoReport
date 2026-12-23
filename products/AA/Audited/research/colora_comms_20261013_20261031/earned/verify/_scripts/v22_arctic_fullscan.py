#!/usr/bin/env python3
"""Kiem chung doc lap (Reddit): QUET TOAN BO binh luan + bai trong cua so 13/10-31/10/2026 cua cac subreddit chinh bang Arctic Shift, KHONG dung tham so query/body
(liet ke het, phan trang theo 'before'), loc chu 'colora|getcolora|didiplums' phia client -> doc lap voi cach so khop token cua may chu. Chay tung ngay.
Ghi verify/arctic_fullscan_0411.csv (tung sub/kieu/ngay: so muc liet ke, trang thai) + arctic_fullscan_hits_0411.csv. Khong luu ten nguoi dung. --budget giay."""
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
WORD = re.compile(r"\bcolora(?:app)?\b|getcolora|didi\s*plums|didiplums", re.I)
APP = re.compile(r"\bcolora(?:app)?\b|getcolora", re.I)
SUBS = ["Coloring", "AdultColoring", "Ohuhu", "ColoringCozy", "AlcoholMarkers"]
DAYS = [dt.date(2026, 10, 13) + dt.timedelta(days=i) for i in range(19)]
budget = int(sys.argv[1]) if len(sys.argv) > 1 else 400
t_end = time.time() + budget
last = [0.0]
status_rows, hits = [], {}


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get(path, params):
    st = "fail"
    for attempt in range(2):
        w = 2.0 - (time.time() - last[0])
        if w > 0:
            time.sleep(w)
        try:
            r = S.get(BASE + path, params=params, timeout=60)
        except Exception as e:  # noqa: BLE001
            last[0] = time.time()
            st = f"EXC {type(e).__name__}"
            time.sleep(4)
            continue
        last[0] = time.time()
        if r.status_code == 200:
            return r.json().get("data") or [], "ok"
        st = f"HTTP {r.status_code}"
        time.sleep(8)
    return None, st


def save():
    with (VERIFY / "arctic_fullscan_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["subreddit", "kind", "day", "status", "items_listed", "pages"])
        w.writerows(status_rows)
    with (VERIFY / "arctic_fullscan_hits_0411.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["kind", "subreddit", "id", "date_utc", "app_word", "text"])
        w.writerows(sorted(hits.values(), key=lambda r: r[3]))


for sub in SUBS:
    for kind in ("comments", "posts"):
        for day in DAYS:
            if time.time() > t_end:
                break
            after = day.isoformat() + "T00:00:00Z"
            before = (day + dt.timedelta(days=1)).isoformat() + "T00:00:00Z"
            n, pages, st = 0, 0, "ok"
            for page in range(12):
                if time.time() > t_end:
                    st = "budget"
                    break
                params = {"subreddit": sub, "after": after, "before": before, "limit": 100, "sort": "desc"}
                params["fields"] = "id,created_utc,body" if kind == "comments" else "id,created_utc,title,selftext,url"
                d, s = get(f"{kind}/search", params)
                if d is None:
                    st = s
                    break
                pages += 1
                n += len(d)
                for x in d:
                    txt = x.get("body", "") if kind == "comments" else f"{x.get('title','')} {x.get('selftext','')} {x.get('url','')}"
                    if WORD.search(txt):
                        hits[(kind, x["id"])] = [kind, sub, x["id"], iso(x["created_utc"]), bool(APP.search(txt)), txt[:200].replace("\n", " ")]
                        print(f"HIT {kind} r/{sub} {iso(x['created_utc'])} app={bool(APP.search(txt))} :: {txt[:110]!r}", flush=True)
                if len(d) < 100:
                    break
                before = iso(d[-1]["created_utc"])
            status_rows.append([sub, kind, day.isoformat(), st, n, pages])
        save()
        print(f"r/{sub} {kind}: days_done={sum(1 for r in status_rows if r[0]==sub and r[1]==kind)} ok={sum(1 for r in status_rows if r[0]==sub and r[1]==kind and r[3]=='ok')} items={sum(r[4] for r in status_rows if r[0]==sub and r[1]==kind)}", flush=True)
save()
print("DONE")
