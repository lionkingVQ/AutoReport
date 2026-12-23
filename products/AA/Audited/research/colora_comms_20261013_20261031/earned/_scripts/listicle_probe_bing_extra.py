#!/usr/bin/env python3
"""Bo sung cho listicle_probe.py: chi dung Bing RSS (on dinh, khong bi gioi han toc do) voi them cac bien the truy van
'best coloring apps' / 'alternatives'; tai cac trang CHUA tai o lan truoc, dem chu 'Colora' dung nghia + ngay.

Ghi: ../listicle_probe.csv (gop voi ket qua cu), ../listicle_probe_log.txt
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import page_probe as PP  # noqa: E402
import web_search_probe as WS  # noqa: E402

EARNED = HERE.parent
AA = EARNED.parents[3]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pages" / "listicles"
LOG = EARNED / "listicle_probe_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

QUERIES = [
    "best coloring app for adults 2026", "adult coloring apps ranked 2026 review", "best coloring apps iPad 2026 review",
    "Lake coloring app alternatives 2026", "Recolor alternatives 2026 coloring app", "apps like Lake coloring book",
    "cozy coloring apps iPad", "best coloring apps without ads", "coloring apps with community social feed",
    "coloring apps drawn by real artists no AI", "best alcohol marker coloring apps digital", "best coloring apps Apple Pencil iPad",
    "Pigment vs Lake vs Recolor 2026", "best relaxing coloring apps 2026 anxiety", "digital coloring app that feels like real markers",
    "best coloring book apps iPhone October 2026", "new coloring apps launched 2026 cozy", "Colora app vs Lake app", "coloring app daily free page subscription review 2026",
    "best coloring apps for adults reddit recommendations 2026",
]
SKIP = ("apps.apple.com", "play.google.com", "apkpure", "appbrain", "apppage", "youtube.com", "tiktok.com", "facebook.com",
        "instagram.com", "pinterest.", "reddit.com", "zhihu", "bestbuy.com", "stackoverflow", "dictionary.", "merriam-webster", "gov.vn")


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    prev_path = EARNED / "listicle_probe.csv"
    prev = {r["url"]: r for r in csv.DictReader(prev_path.open(encoding="utf-8-sig"))}
    log(f"=== listicle_probe_bing_extra start; da co {len(prev)} trang ===")
    found = {}
    for q in QUERIES:
        for res in WS.bing_rss(q):
            found.setdefault(res["url"], (q, res["title"]))
        time.sleep(3)
    cand = [u for u in found if u not in prev and not any(s in u for s in SKIP)]
    log(f"Bing: {len(found)} URL, {len(cand)} URL moi can tai")
    rows = list(prev.values())
    for u in cand[:150]:
        try:
            r = requests.get(u, headers={"User-Agent": PP.UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=30)
            body, st = r.content, r.status_code
        except Exception as e:  # noqa: BLE001
            body, st = b"", 0
            log(f"fetch {u} EXC {type(e).__name__}: {str(e)[:100]}")
        fn = OUT / (PP.slug(u) + ".html")
        fn.write_bytes(body)
        info = PP.extract(u, body, st, dump_to=fn.with_suffix(".txt"))
        rows.append({"url": u, "status": st, "query": found[u][0], "found_by": "bing_extra", "title": info["title"], "dates": info["dates"],
                     "word_hits": info["colora_n"], "ctx": info["ctx"][:700], "file": str(fn.relative_to(AA))})
        log(f"[{st}] hits={info['colora_n']} {u[:100]} | {info['title'][:60]!r} | {info['dates'][:70]}")
        time.sleep(1.0)
    with prev_path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    with (EARNED / "listicle_candidates.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["url", "first_query", "title"])
        for u, (q, t) in found.items():
            w.writerow([u, q, t])
    log(f"=== done; tong {len(rows)} trang ===")


if __name__ == "__main__":
    main()
