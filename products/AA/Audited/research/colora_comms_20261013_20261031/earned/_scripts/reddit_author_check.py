#!/usr/bin/env python3
"""Kho Arctic Shift theo TAC GIA: kiem tra tai khoan Reddit cua nguoi sang lap (u/didiplums — ten khop thuong hieu, danh tinh la T4)
va 7 ten thu cho tai khoan chinh thuc cua app. Dem bai/binh luan, ngay moi nhat, so muc nhac chu 'Colora'.

Ghi: media/earned/reddit_didiplums_author.json (noi dung cong khai cua tai khoan thuong hieu); in ket qua ra man hinh.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
AA = HERE.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "earned"
sys.stdout.reconfigure(encoding="utf-8")
UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
B = "https://arctic-shift.photon-reddit.com/api/"


def call(path: str, **p):
    for i in range(4):
        r = requests.get(B + path, params=p, headers={"User-Agent": UA}, timeout=90)
        if r.status_code == 200:
            return r.json().get("data") or []
        time.sleep(8 * (i + 1))
    return None


def main() -> None:
    for n in ["colora_app", "ColoraApp", "getcolora", "Colora_App", "coloraapp", "DidiPlumsColoring", "Didi_Plums"]:
        a, b = call("posts/search", author=n, limit=5, sort="desc"), None
        time.sleep(2)
        b = call("comments/search", author=n, limit=5, sort="desc")
        print(n, "-> posts:", None if a is None else len(a), "comments:", None if b is None else len(b))
        time.sleep(2)
    P = call("posts/search", author="didiplums", limit=100, sort="desc") or []
    time.sleep(3)
    C = call("comments/search", author="didiplums", limit=100, sort="desc") or []
    hits = [x for x in P + C if re.search(r"(?<![A-Za-z])colora(?![A-Za-z])", (x.get("title") or "") + " " + (x.get("selftext") or "") + " " + (x.get("body") or ""), re.I)]
    latest = max([x["created_utc"] for x in P + C], default=0)
    print("didiplums: posts", len(P), "comments", len(C), "| mention Colora:", len(hits), "| latest:", dt.datetime.fromtimestamp(latest, dt.timezone.utc).isoformat())
    (MEDIA / "reddit_didiplums_author.json").write_text(
        json.dumps(
            {
                "posts": [{k: p.get(k) for k in ("id", "created_utc", "subreddit", "title", "selftext", "score", "num_comments", "permalink", "url")} for p in P],
                "comments": [{k: c.get(k) for k in ("id", "created_utc", "subreddit", "body", "score", "permalink", "link_id")} for c in C],
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
