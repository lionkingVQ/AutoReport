"""
Fetch top comments for selected Reddit threads to enrich peer-voice reference.

Reads: Raw Data/Social Data/reddit/voice_samples/top_threads_for_comment_fetch.csv
Writes: Raw Data/Social Data/reddit/voice_samples/top_comments.csv

For each thread, fetch top 12 comments (sort=top, depth-1 only — no nested replies).

Usage:
    python scripts/fetch_reddit_comments.py
"""

import csv
import io
import sys
import time
from pathlib import Path

import requests

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

# Force UTF-8 stdout so JP characters in titles don't crash on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

USER_AGENT = "mazii-research-script/1.0 (contact: nguyettm@eupgroup.net)"
SLEEP = 1.5
COMMENTS_PER_THREAD = 12

IN = raw_dir("Social Data", "reddit", "voice_samples", "top_threads_for_comment_fetch.csv", code=PROJECT)
OUT = raw_dir("Social Data", "reddit", "voice_samples", "top_comments.csv", code=PROJECT)

FIELDS = [
    "thread_id", "subreddit", "thread_title", "thread_buckets",
    "comment_id", "parent_kind", "comment_score", "comment_body",
    "author", "author_flair", "depth", "permalink",
]


def fetch_comments(permalink: str) -> list[dict]:
    """Fetch top comments via Reddit JSON API. Returns list of comment dicts."""
    url = permalink.rstrip("/") + ".json"
    params = {"limit": 50, "sort": "top", "depth": 2}
    headers = {"User-Agent": USER_AGENT}
    try:
        resp = requests.get(url, params=params, headers=headers, timeout=20)
        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"  [!] failed: {e}")
        return []

    data = resp.json()
    if not isinstance(data, list) or len(data) < 2:
        return []

    comments_listing = data[1].get("data", {}).get("children", [])
    out = []
    for c in comments_listing:
        if c.get("kind") != "t1":
            continue  # skip "more" placeholders
        d = c.get("data", {})
        body = (d.get("body") or "").strip()
        if not body or body == "[deleted]" or body == "[removed]":
            continue
        out.append({
            "comment_id": d.get("id", ""),
            "parent_kind": "thread",
            "comment_score": d.get("score", 0),
            "comment_body": body,
            "author": d.get("author", ""),
            "author_flair": d.get("author_flair_text") or "",
            "depth": d.get("depth", 0),
        })
    # Sort by score desc, take top N
    out.sort(key=lambda x: x["comment_score"], reverse=True)
    return out[:COMMENTS_PER_THREAD]


def main():
    if not IN.exists():
        print(f"[!] missing input: {IN}")
        sys.exit(1)

    threads = []
    with IN.open(encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            threads.append(row)

    print(f"Fetching comments for {len(threads)} threads...")

    rows_out = []
    for i, t in enumerate(threads, 1):
        print(f"[{i}/{len(threads)}] r/{t['subreddit']} - {t['title'][:60]}...")
        comments = fetch_comments(t["permalink"])
        for c in comments:
            rows_out.append({
                "thread_id": t["id"],
                "subreddit": t["subreddit"],
                "thread_title": t["title"],
                "thread_buckets": t["buckets"],
                "permalink": t["permalink"],
                **c,
            })
        print(f"  -> {len(comments)} comments")
        time.sleep(SLEEP)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows_out)

    print(f"\nDone. {len(rows_out)} comments saved to {OUT}")


if __name__ == "__main__":
    main()
