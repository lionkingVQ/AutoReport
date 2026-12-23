#!/usr/bin/env python3
"""Kiem chung doc lap: tra ngay tao + diem + noi dung cua cac bai/binh luan Reddit trong items bang kho Arctic Shift (theo id),
doi chieu voi ngay ma agent thu thap ghi. Khong luu ten nguoi dung (bo khoa author*)."""
from __future__ import annotations

import datetime as dt
import json
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
VERIFY = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")
BASE = "https://arctic-shift.photon-reddit.com/api/"
UA = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
S = requests.Session()
S.headers["User-Agent"] = UA

POSTS = {
    "earned-01": ("1x6ninb", "2026-10-15T14:43:25Z"),
    "earned-05": ("1x9z2s9", "2026-10-19T14:55:22Z"),
    "earned-06": ("1xbc22v", "2026-10-21T03:06:36Z"),
    "earned-10": ("1xkcddc", "2026-10-31T14:58:32Z"),
    "thread-of-03": ("1x86m8u", None),
    "thread-of-04": ("1x99oz0", "2026-10-18T17:57:09Z"),
    "thread-of-13": ("1wyjb5o", "2026-10-05T20:26:36Z"),
    "thread-of-20": ("1w9g4fu", "2026-09-07T02:57:50Z"),
    "thread-of-21": ("1vvimda", "2026-08-22T17:36:57Z"),
}
COMMENTS = {
    "earned-03": ("phcsia2", "2026-10-17T18:50:58Z"),
    "earned-04": ("phjik2h", "2026-10-18T18:11:18Z"),
    "earned-13": ("pe3b2uf", "2026-10-05T20:49:32Z"),
    "earned-20": ("p8b2716", "2026-09-07T06:45:22Z"),
    "earned-21": ("p5b4fq6", "2026-08-22T23:04:55Z"),
}


def call(path, **params):
    for attempt in range(3):
        try:
            r = S.get(BASE + path, params=params, timeout=60)
        except Exception as e:  # noqa: BLE001
            print("EXC", type(e).__name__, str(e)[:120])
            time.sleep(5)
            continue
        if r.status_code == 200:
            return r.json().get("data") or []
        print("HTTP", r.status_code, r.text[:100])
        time.sleep(6 * (attempt + 1))
    return None


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


if __name__ == "__main__":
    out = {"posts": {}, "comments": {}}
    ids = ",".join(v[0] for v in POSTS.values())
    d = call("posts/ids", ids=ids)
    for p in d or []:
        label = next((k for k, v in POSTS.items() if v[0] == p["id"]), p["id"])
        claim = POSTS[label][1]
        rec = {
            "id": p["id"], "subreddit": p.get("subreddit"), "created": iso(p["created_utc"]), "claimed": claim,
            "match": (claim == iso(p["created_utc"])) if claim else None,
            "score": p.get("score"), "num_comments": p.get("num_comments"), "title": p.get("title"),
            "selftext": (p.get("selftext") or "")[:400], "url": p.get("url"),
            "is_gallery": p.get("is_gallery"), "post_hint": p.get("post_hint"), "domain": p.get("domain"),
            "removed_by_category": p.get("removed_by_category"),
            "retrieved_on": iso(p["retrieved_on"]) if p.get("retrieved_on") else None,
        }
        out["posts"][label] = rec
        print(label, json.dumps(rec, ensure_ascii=False))
    ids = ",".join(v[0] for v in COMMENTS.values())
    d = call("comments/ids", ids=ids)
    for c in d or []:
        label = next((k for k, v in COMMENTS.items() if v[0] == c["id"]), c["id"])
        claim = COMMENTS[label][1]
        rec = {
            "id": c["id"], "subreddit": c.get("subreddit"), "created": iso(c["created_utc"]), "claimed": claim,
            "match": claim == iso(c["created_utc"]), "score": c.get("score"), "link_id": c.get("link_id"),
            "parent_id": c.get("parent_id"), "body": (c.get("body") or "")[:500],
        }
        out["comments"][label] = rec
        print(label, json.dumps(rec, ensure_ascii=False))
    (VERIFY / "reddit_ids_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
