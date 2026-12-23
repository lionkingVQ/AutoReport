#!/usr/bin/env python3
"""Kiem chung doc lap (Reddit, lan 2): (1) chay lai 5 lenh Arctic Shift bi timeout o lan quet truoc bang cua so 3-4 ngay;
(2) quet them cac subreddit chua toi duoc (ipad, iosapps, apple, ColorByNumber, ...) bang 1 lenh/kieu cho ca cua so 13/10-01/11 (timeout thi chia 3 doan).
Tim bai (title/selftext) + binh luan (body) co chu 'colora'/'getcolora'/'didi plums'. Ghi verify/arctic_sweep2_status.csv + arctic_sweep2_hits.csv.
Khong luu ten nguoi dung. Gioi han thoi gian chay bang tham so --budget (giay)."""
from __future__ import annotations

import argparse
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
FULL = ("2026-10-13T00:00:00Z", "2026-11-01T00:00:00Z")
RETRY = [
    ("Coloring", "posts", "2026-10-20", "2026-10-27"),
    ("Ohuhu", "posts", "2026-10-27", "2026-11-01"),
    ("AdultColoring", "posts", "2026-10-13", "2026-10-20"),
    ("ColoringCozy", "posts", "2026-10-13", "2026-10-20"),
    ("AlcoholMarkers", "posts", "2026-10-20", "2026-10-27"),
]
EXTRA = ["ipad", "iosapps", "apple", "ColorByNumber", "cozygames", "iphone", "AppHookup", "ADHD", "SideProject", "iPadPro", "Coloringbookspastime",
         "coloringtherapy", "coloringpages", "coloringbooks", "adultcoloringbook", "colouringchallenge", "MarkerArt", "copic", "CozyPlaces", "selfcare",
         "art", "drawing", "artsupplies", "cozy", "digitalart", "Marker", "androidapps", "AndroidGaming", "mobilegaming", "iosgaming"]
_last = [0.0]
status: list = []
hits: dict = {}


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def call(path, **params):
    last = ""
    for attempt in range(3):
        wait = 2.2 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        try:
            r = S.get(BASE + path, params=params, timeout=75)
        except Exception as e:  # noqa: BLE001
            _last[0] = time.time()
            last = f"EXC {type(e).__name__}"
            time.sleep(5)
            continue
        _last[0] = time.time()
        if r.status_code == 200:
            return r.json().get("data") or [], "ok"
        last = f"HTTP {r.status_code} {r.text[:60]}"
        if r.status_code in (422, 429, 502, 503, 504):
            time.sleep(8 * (attempt + 1))
            continue
        return None, last
    return None, last


def run(sub, kind, a, b, tag):
    if kind == "posts":
        d, st = call("posts/search", subreddit=sub, query="colora", after=a, before=b, limit=100, sort="desc")
    else:
        d, st = call("comments/search", subreddit=sub, body="colora", after=a, before=b, limit=100, sort="desc")
    status.append([sub, kind, a[:10], b[:10], tag, st, "" if d is None else len(d)])
    if d is None:
        return False
    for x in d:
        txt = f"{x.get('title','')} {x.get('selftext','')} {x.get('url','')}" if kind == "posts" else x.get("body", "")
        if WORD.search(txt):
            link = "https://www.reddit.com" + (x.get("permalink") or "")
            hits[(kind, x["id"])] = [kind, sub, x["id"], iso(x["created_utc"]), x.get("score"), bool(APP.search(txt)), (x.get("title") or "")[:120], txt[:400].replace("\n", " "), link]
            print(f"HIT {kind} r/{sub} {iso(x['created_utc'])} app_word={bool(APP.search(txt))} :: {txt[:120]!r} {link}", flush=True)
    return True


def split_windows(a, b):
    t0 = dt.datetime.fromisoformat(a.replace("Z", "+00:00"))
    t1 = dt.datetime.fromisoformat(b.replace("Z", "+00:00"))
    mid1 = t0 + (t1 - t0) / 3
    mid2 = t0 + 2 * (t1 - t0) / 3
    f = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    return [(f(t0), f(mid1)), (f(mid1), f(mid2)), (f(mid2), f(t1))]


def save():
    with (VERIFY / "arctic_sweep2_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["subreddit", "kind", "after", "before", "mode", "status", "returned"])
        w.writerows(status)
    with (VERIFY / "arctic_sweep2_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["kind", "subreddit", "id", "date_utc", "score", "app_word", "title", "text", "link"])
        w.writerows(sorted(hits.values(), key=lambda r: r[3]))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=540)
    a = ap.parse_args()
    t_end = time.time() + a.budget
    for sub, kind, d0, d1 in RETRY:
        if time.time() > t_end:
            break
        for (x0, x1) in split_windows(d0 + "T00:00:00Z", d1 + "T00:00:00Z"):
            run(sub, kind, x0, x1, "retry-split")
        save()
        print(f"retry done r/{sub} {kind} {d0}->{d1}", flush=True)
    for sub in EXTRA:
        if time.time() > t_end:
            print("BUDGET REACHED before r/" + sub, flush=True)
            break
        for kind in ("posts", "comments"):
            ok = run(sub, kind, FULL[0], FULL[1], "full")
            if not ok:
                for (x0, x1) in split_windows(*FULL):
                    run(sub, kind, x0, x1, "split-after-fail")
        save()
        print(f"r/{sub} done", flush=True)
    save()
    print("DONE", len(status), "calls;", sum(1 for s in status if s[5] != "ok"), "failed;", len(hits), "hits", flush=True)


if __name__ == "__main__":
    main()
