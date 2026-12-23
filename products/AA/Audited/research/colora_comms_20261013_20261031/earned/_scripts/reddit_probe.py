#!/usr/bin/env python3
"""Reddit: tim nhac den Colora trong cua so 2026-10-13..2026-10-31 (UTC).

Thu cac duong truc tiep truoc (ghi LOI NGUYEN VAN), sau do keo kho luu Arctic Shift
(archive cong khai, khong dang nhap) theo tung subreddit vi API yeu cau `subreddit` hoac `author`
khi dung `query`.

Chay:  python reddit_probe.py            (cwd bat ky)
Ghi:   ../reddit_probe_log.txt            (nhat ky lenh + loi)
       media/earned/reddit_*.json         (JSON tho, ngoai git)
       ../reddit_hits.csv                 (cac bai/binh luan co chu 'colora' dung nghia)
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
AA = EARNED.parents[3]  # .../products/AA
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned"
MEDIA.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "reddit_probe_log.txt"

sys.stdout.reconfigure(encoding="utf-8")

UA_BROWSER = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
UA_ARCHIVE = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"

W0 = int(dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc).timestamp())
W1 = int(dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc).timestamp())  # exclusive
ANCHOR0 = int(dt.datetime(2026, 9, 1, tzinfo=dt.timezone.utc).timestamp())

COLORA_RE = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def direct_probes() -> None:
    """Cac duong truc tiep — chi de ghi ban do nang luc (loi nguyen van)."""
    urls = [
        "https://www.reddit.com/search.json?q=colora+app&sort=new&t=month",
        "https://old.reddit.com/search.json?q=colora+app&sort=new&t=month",
        "https://www.reddit.com/search.rss?q=colora+app&sort=new&t=month",
        "https://old.reddit.com/search/.rss?q=colora+app&sort=new&t=month",
        "https://api.reddit.com/search?q=colora+app&sort=new&t=month",
        "https://redlib.catsarch.com/search?q=colora+app&sort=new&t=month",
        "https://safereddit.com/search?q=colora+app&sort=new&t=month",
        "https://redlib.perennialte.ch/search?q=colora+app&sort=new&t=month",
    ]
    for u in urls:
        try:
            r = requests.get(u, headers={"User-Agent": UA_BROWSER}, timeout=25, allow_redirects=True)
            snippet = r.text[:160].replace("\n", " ")
            log(f"DIRECT {u} -> HTTP {r.status_code} len={len(r.text)} head={snippet!r}")
        except Exception as e:  # noqa: BLE001
            log(f"DIRECT {u} -> EXC {type(e).__name__}: {e}")
        time.sleep(1.5)


class Arctic:
    BASE = "https://arctic-shift.photon-reddit.com/api/"

    def __init__(self) -> None:
        self.s = requests.Session()
        self.s.headers["User-Agent"] = UA_ARCHIVE
        self.last = 0.0
        self.errors = 0

    def get(self, path: str, **params):
        wait = 1.6 - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        for attempt in range(6):
            try:
                r = self.s.get(self.BASE + path, params=params, timeout=90)
            except Exception as e:  # noqa: BLE001
                log(f"ARCTIC {path} {params} EXC {type(e).__name__}: {e}")
                time.sleep(5)
                continue
            self.last = time.time()
            if r.status_code == 200:
                try:
                    return r.json().get("data") or []
                except Exception as e:  # noqa: BLE001
                    log(f"ARCTIC {path} JSON error {e}: {r.text[:200]!r}")
                    return []
            body = r.text[:200].replace("\n", " ")
            log(f"ARCTIC {path} {params} HTTP {r.status_code} {body!r} (attempt {attempt+1})")
            if r.status_code in (422, 429, 502, 503, 504):
                time.sleep(6 * (attempt + 1))
                continue
            self.errors += 1
            return None
        self.errors += 1
        return None


SUBS = [
    "coloring", "AdultColoring", "ColoringBooks", "coloringpages", "ColorByNumber", "colorpencils",
    "ipad", "iPadPro", "iosapps", "ios", "iphone", "apple", "AppHookup", "appsonsale", "iOSsetups",
    "procreate", "cozygames", "cozy", "CozyPlaces", "ADHD", "adhdwomen", "Anxiety", "selfcare",
    "crafts", "Ohuhu", "alcoholmarkers", "copicmarkers", "markers", "ArtSupplies", "SideProject",
    "indiehackers", "startups", "AppStoreOptimization", "mobileapps", "androidapps", "Android",
    "artbookadvice", "DigitalArt", "ArtistLounge", "Art", "drawing", "kawaii", "BobbieGoods",
    "Journaling", "bulletjournal", "stationery", "pens", "sketchbooks",
]
QUERIES = ["colora", "getcolora", "\"Didi Plums\""]


def main() -> None:
    log("=== reddit_probe start (window 2026-10-13..2026-10-31 UTC) ===")
    direct_probes()

    a = Arctic()
    rows = []
    allraw = {"posts": {}, "comments": {}}
    seen_sub_empty = []
    for sub in SUBS:
        for q in QUERIES:
            data = a.get(
                "posts/search", subreddit=sub, query=q, after=ANCHOR0, before=W1 + 3 * 86400, limit=100,
                sort="desc",
            )
            if data is None:
                continue
            allraw["posts"][f"{sub}|{q}"] = data
            for p in data:
                text = f"{p.get('title','')} {p.get('selftext','')} {p.get('url','')}"
                if COLORA_RE.search(text) or re.search(r"getcolora|didi\s*plums", text, re.I):
                    rows.append(
                        {
                            "type": "post",
                            "subreddit": p.get("subreddit"),
                            "id": p.get("id"),
                            "created_utc": p.get("created_utc"),
                            "date_utc": dt.datetime.fromtimestamp(p.get("created_utc", 0), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                            "score": p.get("score"),
                            "num_comments": p.get("num_comments"),
                            "title": p.get("title"),
                            "permalink": "https://www.reddit.com" + (p.get("permalink") or ""),
                            "url": p.get("url"),
                            "text": (p.get("selftext") or "")[:1500],
                            "q": q,
                        }
                    )
        # comments
        data = a.get(
            "comments/search", subreddit=sub, body="colora", after=ANCHOR0, before=W1 + 3 * 86400, limit=100,
            sort="desc",
        )
        if data is not None:
            allraw["comments"][sub] = data
            for c in data:
                text = c.get("body", "")
                if COLORA_RE.search(text) or re.search(r"getcolora|didi\s*plums", text, re.I):
                    rows.append(
                        {
                            "type": "comment",
                            "subreddit": c.get("subreddit"),
                            "id": c.get("id"),
                            "created_utc": c.get("created_utc"),
                            "date_utc": dt.datetime.fromtimestamp(c.get("created_utc", 0), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                            "score": c.get("score"),
                            "num_comments": "",
                            "title": "",
                            "permalink": "https://www.reddit.com" + (c.get("permalink") or ""),
                            "url": c.get("link_id"),
                            "text": text[:1500],
                            "q": "body:colora",
                        }
                    )
        log(f"sub r/{sub}: cumulative hits={len(rows)}")

    (MEDIA / "reddit_arctic_raw.json").write_text(json.dumps(allraw, ensure_ascii=False), encoding="utf-8")
    # dedupe
    uniq = {}
    for r in rows:
        uniq[(r["type"], r["id"])] = r
    out = sorted(uniq.values(), key=lambda r: r["created_utc"] or 0)
    with (EARNED / "reddit_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()) if out else ["type"])
        w.writeheader()
        for r in out:
            w.writerow(r)
    log(f"=== done: {len(out)} unique hits; archive errors={a.errors} ===")
    for r in out:
        log(f"HIT {r['date_utc']} r/{r['subreddit']} {r['type']} {r['id']} score={r['score']} :: {(r['title'] or r['text'])[:140]!r}")


if __name__ == "__main__":
    main()
