#!/usr/bin/env python3
"""Danh sach 'best coloring apps' / 'alternatives': tim bang Bing RSS + DuckDuckGo (loc ngay cua so), tai tung trang,
dem chu 'Colora' dung nghia (khong tinh 'Colorado', 'ColorAndBlend'...) + ngay dang/sua.

Ghi: ../listicle_probe.csv ; ../listicle_probe_log.txt ; media/earned/pages/listicles/*.html|txt (ngoai git)
"""
from __future__ import annotations

import csv
import datetime as dt
import sys
import time
import urllib.parse
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import page_probe as PP  # noqa: E402
import web_search_probe as WS  # noqa: E402

EARNED = HERE.parent
AA = EARNED.parents[3]
OUT = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pages" / "listicles"
OUT.mkdir(parents=True, exist_ok=True)
LOG = EARNED / "listicle_probe_log.txt"
sys.stdout.reconfigure(encoding="utf-8")

QUERIES = [
    "best coloring apps 2026",
    "best coloring apps for adults 2026",
    "best coloring apps for iPad Apple Pencil 2026",
    "best coloring apps iPhone 2026",
    "cozy coloring apps",
    "coloring apps no ads real artists",
    "Lake coloring app alternatives",
    "Recolor app alternatives",
    "Pigment coloring app alternatives",
    "best digital coloring apps that feel like real markers",
    "social coloring app community share finished pages",
    "best free coloring apps 2026",
    "new coloring apps 2026",
    "coloring apps October 2026",
    "apps like Colorfy Recolor Lake Colora",
    "best apps for adult coloring books digital",
]
SKIP = ("apps.apple.com", "play.google.com", "apkpure", "appbrain", "apppage", "youtube.com", "tiktok.com", "facebook.com",
        "instagram.com", "pinterest.", "reddit.com", "zhihu", "bestbuy.com")


def log(msg: str) -> None:
    line = f"[{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%SZ')}] {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    log("=== listicle_probe start ===")
    urls = {}
    for q in QUERIES:
        for res in WS.bing_rss(q):
            urls.setdefault(res["url"], (q, res["title"], "bing"))
        time.sleep(4)
        for res in WS.ddg_html(q, df="2026-10-13..2026-10-31"):
            urls.setdefault(res["url"], (q, res["title"], "ddg_window"))
        time.sleep(5)
        for res in WS.ddg_html(q):
            urls.setdefault(res["url"], (q, res["title"], "ddg_any"))
        time.sleep(5)
        log(f"{q!r}: cumulative unique urls={len(urls)}")
    cand = [u for u in urls if not any(s in u for s in SKIP)]
    log(f"candidates after skip list: {len(cand)} (from {len(urls)})")
    with (EARNED / "listicle_candidates.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["url", "first_query", "title", "found_by"])
        for u in cand:
            w.writerow([u, urls[u][0], urls[u][1], urls[u][2]])
    prev = {}
    prev_path = EARNED / "listicle_probe.csv"
    if prev_path.exists():
        prev = {r["url"]: r for r in csv.DictReader(prev_path.open(encoding="utf-8-sig"))}
        log(f"da co {len(prev)} trang tu lan chay truoc; chi tai phan con thieu")
    rows = list(prev.values())
    for u in [x for x in cand if x not in prev][:170]:
        try:
            r = requests.get(u, headers={"User-Agent": PP.UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=30)
            body, st = r.content, r.status_code
        except Exception as e:  # noqa: BLE001
            body, st = b"", 0
            log(f"fetch {u} EXC {type(e).__name__}: {str(e)[:100]}")
        fn = OUT / (PP.slug(u) + ".html")
        fn.write_bytes(body)
        info = PP.extract(u, body, st, dump_to=fn.with_suffix(".txt"))
        rows.append({"url": u, "status": st, "query": urls[u][0], "found_by": urls[u][2], "title": info["title"],
                     "dates": info["dates"], "word_hits": info["colora_n"], "ctx": info["ctx"][:700], "file": str(fn.relative_to(AA))})
        log(f"[{st}] hits={info['colora_n']} {u[:100]} | {info['title'][:60]!r} | {info['dates'][:70]}")
        time.sleep(1.0)
    with (EARNED / "listicle_probe.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    log("=== done ===")


if __name__ == "__main__":
    main()
