#!/usr/bin/env python3
"""Kiem chung doc lap cho 'khong thay bao chi / Hacker News':
 (1) Hacker News Algolia: truy van lai co numericFilters theo created_at_i cho 13-31/10, loc tu 'colora' dung nghia trong title/story_text/comment_text/url;
 (2) Google News RSS voi nhieu vung/ngon ngu (en-GB, en-AU, en-CA, it-IT, de-DE, fr-FR, es-ES, pt-BR, ja-JP, vi-VN) va toan tu after:/before:, khac vung en-US cua agent thu thap.
Ghi verify/hn_recheck.json, verify/gnews_locales.csv."""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
import time
import urllib.parse as up
import xml.etree.ElementTree as ET
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|ume\s*labs", re.I)
T0 = int(dt.datetime(2026, 10, 13, tzinfo=dt.timezone.utc).timestamp())
T1 = int(dt.datetime(2026, 11, 1, tzinfo=dt.timezone.utc).timestamp())


def hn() -> dict:
    out = {}
    for q in ("colora", "getcolora", "didi plums", "ume labs", "colora app", "colora coloring"):
        for tag in ("story", "comment"):
            n_total = 0
            n_hit = []
            page = 0
            while True:
                url = ("https://hn.algolia.com/api/v1/search_by_date?query=" + up.quote(q) + f"&tags={tag}&numericFilters=created_at_i>={T0},created_at_i<{T1}&hitsPerPage=100&page={page}")
                try:
                    r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
                    d = r.json()
                except Exception as e:  # noqa: BLE001
                    print("HN EXC", q, tag, type(e).__name__)
                    break
                hits = d.get("hits") or []
                n_total += len(hits)
                for h in hits:
                    txt = " ".join(str(h.get(k) or "") for k in ("title", "story_title", "story_text", "comment_text", "url", "story_url"))
                    if WORD.search(txt):
                        n_hit.append({"id": h.get("objectID"), "date": h.get("created_at"), "title": h.get("title") or h.get("story_title"), "url": h.get("url") or h.get("story_url"), "snip": re.sub(r"<[^>]+>", " ", txt)[:200]})
                page += 1
                if page >= (d.get("nbPages") or 0) or page >= 10:
                    break
                time.sleep(0.5)
            out[f"{q}|{tag}"] = {"nbHits_seen": n_total, "exact_word_hits": n_hit}
            print(f"HN {q!r} {tag}: scanned {n_total}, exact-word hits {len(n_hit)}", flush=True)
            time.sleep(0.5)
    (VERIFY / "hn_recheck.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


LOCALES = [("en-GB", "GB", "GB:en"), ("en-AU", "AU", "AU:en"), ("en-CA", "CA", "CA:en"), ("it", "IT", "IT:it"), ("de", "DE", "DE:de"), ("fr", "FR", "FR:fr"), ("es", "ES", "ES:es"), ("pt-BR", "BR", "BR:pt-419"), ("ja", "JP", "JP:ja"), ("vi", "VN", "VN:vi")]
QUERIES = ['"Colora" app coloring', '"Didi Plums"', '"Colora" "Ume Labs"', 'Ohuhu "Didi Plums"']


def gnews() -> None:
    rows = []
    for q in QUERIES:
        for hl, gl, ceid in LOCALES:
            full = f"{q} after:2026-10-12 before:2026-11-01"
            url = f"https://news.google.com/rss/search?q={up.quote(full)}&hl={hl}&gl={gl}&ceid={up.quote(ceid)}"
            try:
                r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
            except Exception as e:  # noqa: BLE001
                print("GN EXC", q, hl, type(e).__name__)
                continue
            n = 0
            hits = 0
            if r.status_code == 200:
                try:
                    root = ET.fromstring(r.content)
                    for it in root.iter("item"):
                        n += 1
                        t = (it.findtext("title") or "")
                        src = (it.findtext("source") or "")
                        pub = it.findtext("pubDate") or ""
                        link = it.findtext("link") or ""
                        hit = bool(WORD.search(t))
                        hits += hit
                        rows.append([q, hl, pub, src, t, link, hit])
                except Exception as e:  # noqa: BLE001
                    print("GN parse", type(e).__name__)
            print(f"GN {q} [{hl}] HTTP {r.status_code} items={n} exact-word-in-title={hits}", flush=True)
            time.sleep(1.5)
    with (VERIFY / "gnews_locales.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["query", "hl", "pubDate", "source", "title", "link", "word_in_title"])
        w.writerows(rows)
    for r in rows:
        if r[6]:
            print("GN HIT |", r[2], "|", r[3], "|", r[4][:100], "|", r[5][:100])


if __name__ == "__main__":
    hn()
    gnews()
