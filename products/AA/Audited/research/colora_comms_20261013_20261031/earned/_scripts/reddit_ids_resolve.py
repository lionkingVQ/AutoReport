#!/usr/bin/env python3
"""Tra ngay chinh xac + noi dung cua binh luan / bai Reddit theo id tu kho Arctic Shift (cong khai).
Khong ghi ten nguoi dung.

Chay: python reddit_ids_resolve.py comments phjik2h,pe3b2uf  |  python reddit_ids_resolve.py posts 1x99oz0
"""
from __future__ import annotations

import datetime as dt
import sys
import time

import requests

sys.stdout.reconfigure(encoding="utf-8")
UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"


def main() -> None:
    kind, ids = sys.argv[1], sys.argv[2]
    for i in range(5):
        r = requests.get(f"https://arctic-shift.photon-reddit.com/api/{kind}/ids", params={"ids": ids}, headers={"User-Agent": UA}, timeout=90)
        if r.status_code == 200:
            for x in r.json().get("data") or []:
                when = dt.datetime.fromtimestamp(x["created_utc"], dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                text = (x.get("body") or x.get("title") or "").replace("\n", " ")[:400]
                print(when, "r/" + x.get("subreddit", ""), x["id"], "score", x.get("score"), "|", text)
            return
        print("HTTP", r.status_code, r.text[:80])
        time.sleep(8 * (i + 1))


if __name__ == "__main__":
    main()
