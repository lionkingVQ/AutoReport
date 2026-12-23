#!/usr/bin/env python3
"""Duong doc lap cho bao chi: GDELT DOC 2.0 (api.gdeltproject.org, cong khai, khong khoa) -- tim bai bao nhac Colora / Didi Plums / Ume Labs /
AF10 / getcolora trong 13-31/10/2026; kem phep thu duong (sanity) bang truy van Ohuhu advent (bai Verge 29/10 phai hien ra)."""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.parse as up
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
QUERIES = [
    ('"Colora" app', "en"),
    ('"Colora" coloring', "en"),
    ('"Didi Plums"', "en"),
    ('"Ume Labs"', "en"),
    ('"getcolora"', "en"),
    ('"AF10 S.r.l."', "en"),
    ('"AF10" app', "en"),
    ('"Colora" "coloring app"', "en"),
    ('Ohuhu "advent calendar"', "sanity"),
    ('Ohuhu markers', "sanity"),
    ('"coloring app" "adult coloring"', "context"),
    ('Colora app colorare', "it"),
]
START, END = "20261013000000", "20261031235959"


def main() -> None:
    rows = []
    for q, tag in QUERIES:
        url = ("https://api.gdeltproject.org/api/v2/doc/doc?query=" + up.quote(q) +
               f"&mode=artlist&maxrecords=250&format=json&sort=datedesc&startdatetime={START}&enddatetime={END}")
        for attempt in range(3):
            try:
                r = requests.get(url, headers={"User-Agent": UA}, timeout=30)
            except Exception as e:  # noqa: BLE001
                print(f"[{q}] EXC {type(e).__name__}: {str(e)[:100]}")
                time.sleep(6)
                continue
            if r.status_code == 429 or "Please limit requests" in r.text[:200]:
                print(f"[{q}] rate-limited, waiting", flush=True)
                time.sleep(12)
                continue
            break
        else:
            continue
        txt = r.text.strip()
        try:
            data = json.loads(txt)
        except Exception:  # noqa: BLE001
            print(f"[{q}] HTTP {r.status_code} non-JSON: {txt[:160]!r}")
            time.sleep(6)
            continue
        arts = data.get("articles") or []
        print(f"[{q}] ({tag}) HTTP {r.status_code} articles={len(arts)}", flush=True)
        for a in arts:
            rows.append([q, tag, a.get("seendate"), a.get("domain"), a.get("language"), a.get("sourcecountry"), a.get("title"), a.get("url")])
        time.sleep(8)
    with (VERIFY / "gdelt_results.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["query", "tag", "seendate", "domain", "lang", "country", "title", "url"])
        w.writerows(rows)
    print("rows", len(rows))
    import re
    word = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|didi\s*plums|ume labs|getcolora", re.I)
    for r in rows:
        if word.search(f"{r[6]} {r[7]}") or r[1] == "sanity":
            print(r[2], r[3], "|", (r[6] or "")[:90], "|", r[7][:100])


if __name__ == "__main__":
    main()
