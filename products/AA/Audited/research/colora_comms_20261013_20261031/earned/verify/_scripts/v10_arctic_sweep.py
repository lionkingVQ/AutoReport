#!/usr/bin/env python3
"""Kiem chung doc lap (Reddit): quet lai kho Arctic Shift bang CUA SO HEP (3 doan: 13-19/10, 20-26/10, 27-31/10) va MO RONG danh sach subreddit
(liet ke subreddit lien quan to mau/marker/ung dung bang tien to), de bu cho 7 lenh bi timeout cua agent thu thap.
Tim bai (title/selftext) + binh luan (body) co chu 'colora'/'getcolora'/'didi plums'. Ghi verify/arctic_sweep_status.csv (tung lenh) + arctic_sweep_hits.csv.
Khong luu ten nguoi dung."""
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
WINDOWS = [("2026-10-13T00:00:00Z", "2026-10-20T00:00:00Z"), ("2026-10-20T00:00:00Z", "2026-10-27T00:00:00Z"), ("2026-10-27T00:00:00Z", "2026-11-01T00:00:00Z")]
CORE = ["Coloring", "Ohuhu", "AdultColoring", "ColoringCozy", "AlcoholMarkers", "ColoringBooks", "procreate", "ipad", "iosapps", "apple"]
EXTRA = ["ColorByNumber", "cozygames", "ADHD", "SideProject", "iphone", "drawing", "art", "artsupplies", "AppHookup", "copicmarkers", "ArtJournaling", "colouring", "ColoringBookArt", "digitalcoloring", "DigitalArt", "selfcare", "cozyplaces", "iPadPro", "Illustration", "MarkerArt", "alcoholmarkerart", "coloringcommunity", "Adultcoloringbooks", "ColoringApps", "ipadapps", "applewatch", "iOSBeta", "androidapps", "AndroidGaming", "ProCreate"]
_last = [0.0]
status = []
hits = {}


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def call(path, **params):
    for attempt in range(4):
        wait = 2.2 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        try:
            r = S.get(BASE + path, params=params, timeout=75)
        except Exception as e:  # noqa: BLE001
            _last[0] = time.time()
            time.sleep(6)
            last = f"EXC {type(e).__name__}"
            continue
        _last[0] = time.time()
        if r.status_code == 200:
            return r.json().get("data") or [], "ok"
        last = f"HTTP {r.status_code} {r.text[:60]}"
        if r.status_code in (422, 429, 502, 503, 504):
            time.sleep(10 * (attempt + 1))
            continue
        return None, last
    return None, last


def discover_subs():
    out = []
    for pref in ("coloring", "colouring", "adultcolor", "adultcolour", "colorbook", "markers", "alcoholmarker", "copic", "ohuhu", "cozycolor", "coloringbook", "colorpalette", "digitalcolor", "ipadart", "marker"):
        d, st = call("subreddits/search", subreddit_prefix=pref, limit=25)
        names = [x.get("display_name") for x in (d or []) if (x.get("subscribers") or 0) >= 500]
        print(f"prefix {pref}: {st} {len(d or [])} found, >=500 subs: {names}", flush=True)
        out += [n for n in names if n and n not in out]
    return out


def main() -> None:
    subs = list(dict.fromkeys(CORE + discover_subs() + EXTRA))
    print("subs to sweep:", len(subs), subs, flush=True)
    for sub in subs:
        for a, b in WINDOWS:
            for kind in ("posts", "comments"):
                if kind == "posts":
                    d, st = call("posts/search", subreddit=sub, query="colora", after=a, before=b, limit=100, sort="desc")
                else:
                    d, st = call("comments/search", subreddit=sub, body="colora", after=a, before=b, limit=100, sort="desc")
                status.append([sub, kind, a[:10], b[:10], st, "" if d is None else len(d)])
                if d is None:
                    continue
                for x in d:
                    txt = f"{x.get('title','')} {x.get('selftext','')} {x.get('url','')}" if kind == "posts" else x.get("body", "")
                    if WORD.search(txt):
                        link = "https://www.reddit.com" + (x.get("permalink") or "")
                        hits[(kind, x["id"])] = [kind, sub, x["id"], iso(x["created_utc"]), x.get("score"), bool(APP.search(txt)), (x.get("title") or "")[:120], txt[:500].replace("\n", " "), link]
                        print(f"HIT {kind} r/{sub} {iso(x['created_utc'])} app_word={bool(APP.search(txt))} :: {txt[:140]!r} {link}", flush=True)
        n_ok = sum(1 for s in status if s[0] == sub and s[4] == "ok")
        print(f"r/{sub}: {n_ok}/6 calls ok", flush=True)
        with (VERIFY / "arctic_sweep_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["subreddit", "kind", "after", "before", "status", "returned"])
            w.writerows(status)
        with (VERIFY / "arctic_sweep_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["kind", "subreddit", "id", "date_utc", "score", "app_word", "title", "text", "link"])
            w.writerows(sorted(hits.values(), key=lambda r: r[3]))
    print("DONE", len(status), "calls;", sum(1 for s in status if s[4] != "ok"), "failed;", len(hits), "hits", flush=True)


if __name__ == "__main__":
    main()
