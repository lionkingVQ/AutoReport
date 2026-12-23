#!/usr/bin/env python3
"""Kho luu Arctic Shift (Reddit, cong khai): tim BAI + BINH LUAN nhac 'colora' / 'getcolora' / 'didi plums'
trong cua so 2026-10-13..2026-11-03 (doc 03/11), theo tung subreddit (API bat buoc subreddit hoac author khi dung query).

- Cua so hep (de tranh 'Timeout. Maybe slow down a bit'), toi da 3 lan thu / lenh.
- Khong luu ten nguoi dung: chi giu subreddit, tieu de, noi dung, ngay, diem, link.
Ghi: ../reddit_arctic_log.txt, ../reddit_arctic_hits.csv, media/earned/reddit_arctic_window_raw.json
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned"
LOG = EARNED / "reddit_arctic_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
BASE = "https://arctic-shift.photon-reddit.com/api/"
AFTER = "2026-10-13T00:00:00Z"
BEFORE = "2026-11-04T00:00:00Z"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|didiplums", re.I)
APP = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora", re.I)

SUBS = [
    "Coloring", "Ohuhu", "AdultColoring", "ColoringCozy", "AlcoholMarkers", "ColoringBooks",
    "procreate", "ipad", "iosapps", "apple",
]


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


S = requests.Session()
S.headers["User-Agent"] = UA
_last = [0.0]


def call(path: str, **params):
    for attempt in range(2):
        wait = 2.0 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        try:
            r = S.get(BASE + path, params=params, timeout=90)
        except Exception as e:  # noqa: BLE001
            log(f"{path} {params} EXC {type(e).__name__}: {e}")
            time.sleep(5)
            continue
        _last[0] = time.time()
        if r.status_code == 200:
            return r.json().get("data") or []
        log(f"{path} {params.get('subreddit')} q={params.get('query') or params.get('body')} HTTP {r.status_code} {r.text[:90]!r} (attempt {attempt+1})")
        if r.status_code in (422, 429, 502, 503, 504):
            time.sleep(8 * (attempt + 1))
            continue
        return None
    return None


def _dump(rows, status) -> None:
    out = sorted(rows.values(), key=lambda r: r["created_utc"])
    with (EARNED / "reddit_arctic_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["type", "subreddit", "id", "created_utc", "date_utc", "score", "num_comments", "title", "text", "link", "app_word"])
        w.writeheader()
        w.writerows(out)
    with (EARNED / "reddit_arctic_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["kind", "subreddit", "query", "returned"])
        w.writerows(status)


def main() -> None:
    log("=== reddit_arctic_window start ===")
    raw = {"posts": {}, "comments": {}}
    rows = {}
    status = []
    for sub in SUBS:
        for q in ("colora",):
            d = call("posts/search", subreddit=sub, query=q, after=AFTER, before=BEFORE, limit=100, sort="desc")
            status.append(("post", sub, q, None if d is None else len(d)))
            if d is None:
                continue
            raw["posts"][f"{sub}|{q}"] = d
            for p in d:
                t = f"{p.get('title','')} {p.get('selftext','')} {p.get('url','')}"
                if WORD.search(t):
                    rows[("post", p["id"])] = dict(
                        type="post", subreddit=p.get("subreddit"), id=p["id"], created_utc=p["created_utc"],
                        date_utc=dt.datetime.fromtimestamp(p["created_utc"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                        score=p.get("score"), num_comments=p.get("num_comments"), title=p.get("title"),
                        text=(p.get("selftext") or "")[:1200], link="https://www.reddit.com" + (p.get("permalink") or ""),
                        app_word=bool(APP.search(t)),
                    )
        for body in ("colora",):
            d = call("comments/search", subreddit=sub, body=body, after=AFTER, before=BEFORE, limit=100, sort="desc")
            status.append(("comment", sub, body, None if d is None else len(d)))
            if d is None:
                continue
            raw["comments"][f"{sub}|{body}"] = d
            for c in d:
                t = c.get("body", "")
                if WORD.search(t):
                    rows[("comment", c["id"])] = dict(
                        type="comment", subreddit=c.get("subreddit"), id=c["id"], created_utc=c["created_utc"],
                        date_utc=dt.datetime.fromtimestamp(c["created_utc"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                        score=c.get("score"), num_comments="", title="", text=t[:1200],
                        link="https://www.reddit.com" + (c.get("permalink") or ""), app_word=bool(APP.search(t)),
                    )
        log(f"r/{sub}: cumulative exact hits={len(rows)} (app-word={sum(1 for r in rows.values() if r['app_word'])})")
        _dump(rows, status)
    (MEDIA / "reddit_arctic_window_raw.json").write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")
    out = sorted(rows.values(), key=lambda r: r["created_utc"])
    with (EARNED / "reddit_arctic_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()) if out else ["type"])
        w.writeheader()
        w.writerows(out)
    with (EARNED / "reddit_arctic_status.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["kind", "subreddit", "query", "returned"])
        w.writerows(status)
    log(f"=== done: hits={len(out)} (app-word={sum(1 for r in out if r['app_word'])}); failed calls={sum(1 for s in status if s[3] is None)} ===")
    for r in out:
        log(f"HIT {r['date_utc']} r/{r['subreddit']} {r['type']} app_word={r['app_word']} :: {(r['title'] or r['text'])[:140]!r} {r['link']}")


if __name__ == "__main__":
    main()
