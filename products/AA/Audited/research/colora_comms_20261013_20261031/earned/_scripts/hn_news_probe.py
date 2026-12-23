#!/usr/bin/env python3
"""Hacker News (Algolia, API cong khai) + Google News RSS + Bing News RSS cho Colora, cua so 13-31/10/2026 UTC.

Ghi:  ../hn_news_probe_log.txt, ../hn_hits.csv, ../news_rss_hits.csv
      media/earned/hn_*.json, media/earned/news_*.xml (ngoai git)
"""
from __future__ import annotations

import csv
import datetime as dt
import email.utils
import json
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
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned"
MEDIA.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "hn_news_probe_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
W0 = int(dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc).timestamp())
W1 = int(dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc).timestamp())


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def iso(ts: int) -> str:
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get(url: str, **kw):
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=40, **kw)
        return r
    except Exception as e:  # noqa: BLE001
        log(f"GET {url} EXC {type(e).__name__}: {e}")
        return None


def hn() -> list[dict]:
    rows = []
    queries = ["colora", "getcolora", "Didi Plums", "colora coloring app", "Ume Labs"]
    for q in queries:
        for tag in ("story", "comment"):
            for label, lo, hi in (("WINDOW", W0, W1), ("PRE", W0 - 200 * 86400, W0), ("POST", W1, W1 + 5 * 86400)):
                url = (
                    "https://hn.algolia.com/api/v1/search_by_date?"
                    + urllib.parse.urlencode(
                        {
                            "query": q,
                            "tags": tag,
                            "numericFilters": f"created_at_i>={lo},created_at_i<{hi}",
                            "hitsPerPage": 100,
                        }
                    )
                )
                r = get(url)
                if r is None:
                    continue
                if r.status_code != 200:
                    log(f"HN {q!r} {tag} {label} HTTP {r.status_code} {r.text[:160]!r}")
                    time.sleep(2)
                    continue
                j = r.json()
                hits = j.get("hits", [])
                log(f"HN q={q!r} tag={tag} {label}: nbHits={j.get('nbHits')} returned={len(hits)}")
                for h in hits:
                    text = " ".join(str(h.get(k) or "") for k in ("title", "story_title", "comment_text", "story_text", "url"))
                    ok = bool(re.search(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|ume\s*labs", text, re.I))
                    rows.append(
                        {
                            "range": label,
                            "q": q,
                            "tag": tag,
                            "objectID": h.get("objectID"),
                            "date_utc": h.get("created_at"),
                            "title": h.get("title") or h.get("story_title"),
                            "url": h.get("url") or h.get("story_url"),
                            "points": h.get("points"),
                            "num_comments": h.get("num_comments"),
                            "text": (h.get("comment_text") or h.get("story_text") or "")[:600],
                            "relevant": ok,
                            "hn_link": f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                        }
                    )
                time.sleep(0.7)
    uniq = {}
    for r in rows:
        uniq[(r["objectID"], r["tag"])] = r
    out = sorted(uniq.values(), key=lambda r: r["date_utc"] or "")
    if out:
        with (EARNED / "hn_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
            w.writeheader()
            w.writerows(out)
    rel = [r for r in out if r["relevant"]]
    log(f"HN total unique={len(out)} relevant(colora/getcolora/didi/ume labs text)={len(rel)}")
    for r in rel:
        log(f"HN-REL {r['date_utc']} {r['tag']} {r['range']} pts={r['points']} {r['title']!r} {r['url']} {r['hn_link']} :: {r['text'][:120]!r}")
    return out


def rss(label: str, url: str) -> list[dict]:
    r = get(url)
    if r is None:
        return []
    fn = MEDIA / f"news_{label}.xml"
    fn.write_bytes(r.content)
    if r.status_code != 200:
        log(f"RSS {label} HTTP {r.status_code} {r.text[:200]!r}")
        return []
    try:
        root = ET.fromstring(r.content)
    except Exception as e:  # noqa: BLE001
        log(f"RSS {label} XML error {e}: {r.text[:200]!r}")
        return []
    items = []
    for it in root.iter("item"):
        pub = it.findtext("pubDate") or ""
        try:
            d = email.utils.parsedate_to_datetime(pub).astimezone(dt.timezone.utc)
            ds = d.strftime("%Y-%m-%dT%H:%M:%SZ")
        except Exception:  # noqa: BLE001
            ds = ""
        src = it.find("source")
        items.append(
            {
                "label": label,
                "date_utc": ds,
                "title": (it.findtext("title") or "").strip(),
                "link": (it.findtext("link") or "").strip(),
                "source": (src.text if src is not None else ""),
                "desc": re.sub(r"<[^>]+>", " ", it.findtext("description") or "")[:300],
            }
        )
    log(f"RSS {label}: {len(items)} items")
    return items


def news() -> list[dict]:
    allitems = []
    gq = {
        "g_colora_app": '"Colora" app coloring after:2026-10-12 before:2026-11-02',
        "g_colora_app_loose": 'colora coloring app',
        "g_didiplums": '"Didi Plums"',
        "g_didiplums_win": '"Didi Plums" after:2026-10-12 before:2026-11-02',
        "g_getcolora": 'getcolora.com',
        "g_umelabs": '"Ume Labs" coloring',
        "g_ohuhu_didi": 'Ohuhu "Didi Plums"',
        "g_ohuhu_advent": 'Ohuhu advent calendar 2026',
        "g_ohuhu_colora": 'Ohuhu Colora app',
        "g_bestcoloring": 'best coloring apps 2026',
        "g_cozycoloring": 'cozy coloring app real artists never AI',
    }
    for label, q in gq.items():
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
            {"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"}
        )
        allitems += rss(label, url)
        time.sleep(5)
    bq = {
        "b_colora_app": '"Colora" coloring app',
        "b_didiplums": '"Didi Plums"',
        "b_ohuhu_didi": 'Ohuhu "Didi Plums" advent',
        "b_colora_social": '"Colora" "social app for color lovers"',
    }
    for label, q in bq.items():
        url = "https://www.bing.com/news/search?" + urllib.parse.urlencode({"q": q, "format": "rss", "setlang": "en-US"})
        allitems += rss(label, url)
        time.sleep(3)
    if allitems:
        uniq = {}
        for r in allitems:
            uniq[(r["link"] or r["title"])] = r
        out = sorted(uniq.values(), key=lambda r: r["date_utc"])
        with (EARNED / "news_rss_hits.csv").open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
            w.writeheader()
            w.writerows(out)
        for r in out:
            flag = "WIN" if "2026-10-13" <= r["date_utc"][:10] <= "2026-10-31" else "   "
            log(f"NEWS {flag} {r['date_utc']} [{r['label']}] {r['source']} :: {r['title'][:120]!r} {r['link'][:100]}")
    return allitems


if __name__ == "__main__":
    log("=== hn_news_probe start ===")
    hn()
    news()
    log("=== done ===")
