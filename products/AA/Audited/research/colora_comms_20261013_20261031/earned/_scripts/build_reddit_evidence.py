#!/usr/bin/env python3
"""Gop bang chung Reddit da kiem (khong ten nguoi dung) thanh 2 file CSV trong thu muc earned/:

  reddit_colora_app_mentions.csv  - cac BINH LUAN nhac ten app Colora (nguon: trang thread qua Playwright; 2 muc cu hon lay tu Arctic Shift)
  reddit_didi_posts.csv           - cac BAI trong cua so nhac Didi Plums (sach giay), khong nhac Colora

Dau vao: media/earned/pw/reddit_threads/<md5(url)[:8]>.json do reddit_thread_pw.py ghi.
Chay: python build_reddit_evidence.py
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
AA = EARNED.parents[3]
TH = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned" / "pw" / "reddit_threads"
sys.stdout.reconfigure(encoding="utf-8")
WORD = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])", re.I)
W0, W1 = "2026-10-13", "2026-10-31"

COLORA_THREADS = [  # (url da mo bang Playwright, thingid cua binh luan, permalink binh luan)
    ("https://www.reddit.com/r/Coloring/comments/1x99oz0/choosing_markers_for_palettes/", "t1_phjik2h",
     "https://www.reddit.com/r/Coloring/comments/1x99oz0/choosing_markers_for_palettes/phjik2h/"),
    ("https://www.reddit.com/r/Coloring/comments/1wyjb5o/digital_coloring/", "t1_pe3b2uf",
     "https://www.reddit.com/r/Coloring/comments/1wyjb5o/digital_coloring/pe3b2uf/"),
    ("https://www.reddit.com/r/Ohuhu/comments/1w9g4fu/blending_alcohol_markers/", "t1_p8b2716",
     "https://www.reddit.com/r/Ohuhu/comments/1w9g4fu/blending_alcohol_markers/p8b2716/"),
    ("https://www.reddit.com/r/Coloring/comments/1vvimda/36_done_lava_gummy_chocolate_cake/p5b4fq6/", "t1_p5b4fq6",
     "https://www.reddit.com/r/Coloring/comments/1vvimda/36_done_lava_gummy_chocolate_cake/p5b4fq6/"),
]
DIDI_THREADS = [
    "https://www.reddit.com/r/ColoringCozy/comments/1x6ninb/someof_the_pages_i_have_coloured_in_didi_plums/",
    "https://www.reddit.com/r/Coloring/comments/1x9z2s9/autumn_coloring/",
    "https://www.reddit.com/r/Coloring/comments/1xbc22v/galaxy_sky_in_didi_plums_summer_cuties/",
    "https://www.reddit.com/r/Coloring/comments/1xkcddc/first_two_pages_ever_i_already_love_this_so_much/",
]
UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"


def slug(u: str) -> str:
    return hashlib.md5(u.encode()).hexdigest()[:8]


def arctic(kind: str, ids: str):
    for i in range(5):
        r = requests.get(f"https://arctic-shift.photon-reddit.com/api/{kind}/ids", params={"ids": ids}, headers={"User-Agent": UA}, timeout=90)
        if r.status_code == 200:
            return r.json().get("data") or []
        time.sleep(8 * (i + 1))
    return []


def iso(ts: int) -> str:
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> None:
    rows = []
    for url, tid, permalink in COLORA_THREADS:
        j = json.loads((TH / f"{slug(url)}.json").read_text(encoding="utf-8"))
        post = j["post"]
        c = next(x for x in j["comments"] if x["thingid"] == tid)
        assert WORD.search(c["text"]), tid
        rows.append(
            dict(
                date_utc=c["ts"][:19] + "Z", in_window=W0 <= c["ts"][:10] <= W1, subreddit=post["subreddit"], thread_title=post["title"],
                thread_created_utc=post["created"][:19] + "Z", thread_score_on_page=post["score"], thread_comments_on_page=post["comment_count"],
                comment_id=tid, comment_score_on_page=c["score"], text=c["text"].replace("\n", " "), link=permalink,
                source="trang thread Reddit (Playwright, doc 2026-11-03)",
            )
        )
    # hai muc cu hon: Arctic Shift (khong mo trang thread)
    old_c = arctic("comments", "op97a07,ohostv7")
    time.sleep(3)
    old_p = {p["id"]: p for p in arctic("posts", "1tub0xs,1sojohi")}
    for c in old_c:
        pid = c["link_id"].split("_")[1]
        p = old_p.get(pid, {})
        rows.append(
            dict(
                date_utc=iso(c["created_utc"]), in_window=False, subreddit="r/" + c["subreddit"], thread_title=p.get("title", ""),
                thread_created_utc=iso(p["created_utc"]) if p else "", thread_score_on_page="", thread_comments_on_page="",
                comment_id="t1_" + c["id"], comment_score_on_page=c.get("score"), text=(c.get("body") or "").replace("\n", " "),
                link=f"https://www.reddit.com/r/{c['subreddit']}/comments/{pid}/_/{c['id']}/", source="kho Arctic Shift (diem la luc kho chup)",
            )
        )
    rows.sort(key=lambda r: r["date_utc"])
    with (EARNED / "reddit_colora_app_mentions.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("colora mentions:", len(rows))
    for r in rows:
        print(r["date_utc"], r["subreddit"], r["in_window"], r["text"][:90])

    didi = []
    for url in DIDI_THREADS:
        j = json.loads((TH / f"{slug(url)}.json").read_text(encoding="utf-8"))
        p = j["post"]
        didi.append(
            dict(
                date_utc=p["created"][:19] + "Z", subreddit=p["subreddit"], title=p["title"], post_type=p["type"], score_on_page=p["score"],
                comments_on_page=p["comment_count"], colora_word_in_loaded_comments=any(WORD.search(c["text"]) for c in j["comments"]),
                link=url, source="trang thread Reddit (Playwright, doc 2026-11-03); anh chi xem voi bai 21/10",
            )
        )
    with (EARNED / "reddit_didi_posts.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(didi[0].keys()))
        w.writeheader()
        w.writerows(didi)
    print("didi posts:", len(didi))


if __name__ == "__main__":
    main()
