#!/usr/bin/env python3
"""Reddit search RSS (cong khai, khong dang nhap) cho Colora — loc chu 'colora' dung nghia.

Ghi: ../reddit_rss_log.txt, ../reddit_rss_hits.csv, media/earned/reddit_rss/*.xml (ngoai git).
Giu nhip >= 9s giua hai lan goi; gap 429 thi cho 20/45/75s roi thu lai.
Khong luu ten/username nguoi dung: chi giu subreddit, tieu de, noi dung, ngay, link.
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import re
import sys
import time
import urllib.parse
from pathlib import Path
import xml.etree.ElementTree as ET

import requests

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "reddit_rss"
MEDIA.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "reddit_rss_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
NS = {"a": "http://www.w3.org/2005/Atom"}
COLORA = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|didiplums", re.I)


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def fetch(url: str, label: str):
    for attempt, wait in enumerate((0, 20, 45, 75)):
        if wait:
            time.sleep(wait)
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
        except Exception as e:  # noqa: BLE001
            log(f"{label} EXC {type(e).__name__}: {e}")
            continue
        if r.status_code == 200:
            return r.content
        log(f"{label} HTTP {r.status_code} len={len(r.text)} head={r.text[:120]!r} (attempt {attempt+1})")
        if r.status_code not in (429, 503):
            return None
    return None


def parse(xml: bytes):
    root = ET.fromstring(xml)
    out = []
    for e in root.findall("a:entry", NS):
        content = html.unescape(e.findtext("a:content", default="", namespaces=NS) or "")
        text = re.sub(r"<[^>]+>", " ", content)
        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"submitted by\s*/u/\S+", "submitted", text)
        cat = e.find("a:category", NS)
        link = e.find("a:link", NS)
        out.append(
            {
                "id": e.findtext("a:id", default="", namespaces=NS),
                "date_utc": (e.findtext("a:published", default="", namespaces=NS) or "")[:19] + "Z",
                "subreddit": (cat.get("label") if cat is not None else "") or "",
                "title": e.findtext("a:title", default="", namespaces=NS) or "",
                "link": link.get("href") if link is not None else "",
                "text": text[:1500],
            }
        )
    return out


def main() -> None:
    log("=== reddit_rss_probe start ===")
    queries = []
    for q in ["colora", '"colora"', "colora app", "colora coloring", "getcolora", '"Didi Plums"', "didiplums",
              "colora ohuhu", "colora ipad coloring app", "colora social coloring app"]:
        for sort, t in (("new", "month"), ("relevance", "year")):
            queries.append((f"https://www.reddit.com/search.rss?q={urllib.parse.quote(q)}&sort={sort}&t={t}", f"all|{q}|{sort}|{t}"))
    subs = ["coloring", "AdultColoring", "ipad", "iosapps", "procreate", "AppHookup", "cozygames", "Ohuhu",
            "ColoringBooks", "alcoholmarkers", "ADHD", "apple", "iphone", "SideProject"]
    for s in subs:
        queries.append(
            (f"https://www.reddit.com/r/{s}/search.rss?q=colora&restrict_sr=on&sort=new&t=year", f"r/{s}|colora|new|year")
        )
    rows = {}
    stats = []
    for url, label in queries:
        xml = fetch(url, label)
        time.sleep(9)
        if xml is None:
            stats.append((label, "FAIL", 0, 0))
            continue
        fn = MEDIA / (re.sub(r"[^A-Za-z0-9]+", "_", label)[:80] + ".xml")
        fn.write_bytes(xml)
        try:
            ents = parse(xml)
        except Exception as e:  # noqa: BLE001
            log(f"{label} parse error {e}")
            stats.append((label, "PARSEERR", 0, 0))
            continue
        hit = [x for x in ents if COLORA.search(x["title"] + " " + x["text"])]
        stats.append((label, "OK", len(ents), len(hit)))
        log(f"{label}: entries={len(ents)} exact-match={len(hit)} newest={max([x['date_utc'] for x in ents], default='-')} oldest={min([x['date_utc'] for x in ents], default='-')}")
        for x in hit:
            rows[x["id"]] = {**x, "query": label}
    out = sorted(rows.values(), key=lambda r: r["date_utc"])
    with (EARNED / "reddit_rss_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
        fields = ["id", "date_utc", "subreddit", "title", "link", "text", "query"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    with (EARNED / "reddit_rss_stats.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["query", "status", "entries", "exact_match"])
        w.writerows(stats)
    log(f"=== done: unique exact-match posts={len(out)} ===")
    for r in out:
        log(f"HIT {r['date_utc']} {r['subreddit']} :: {r['title'][:120]!r} {r['link']}")


if __name__ == "__main__":
    main()
