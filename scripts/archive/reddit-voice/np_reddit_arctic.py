#!/usr/bin/env python3
"""Pull Nepali public Reddit voice about Japan / Japanese language via Arctic Shift archive.

Rationale: reddit.com JSON + PullPush are blocked from this environment (403 / 429).
Arctic Shift (https://arctic-shift.photon-reddit.com) is a public Pushshift successor
that answers from the shell.

Output: Raw Data/Social Data/research_voice/nepal/np_reddit_posts.csv
        Raw Data/Social Data/research_voice/nepal/np_reddit_comments.csv
"""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[3]  # scripts/archive/<domain>/ -> gốc repo
OUT = REPO_ROOT / "Raw Data" / "Social Data" / "research_voice" / "nepal"
BASE = "https://arctic-shift.photon-reddit.com/api"

SUBS = ["Nepal", "NepalSocial", "Nepali", "nepalis", "japanlife", "movingtojapan"]
QUERIES = [
    "japan", "japanese", "jlpt", "nihongo", "japan work", "japan study",
    "language school japan", "tokutei ginou", "specified skilled worker",
    "nat test", "jft", "japanese class", "japan visa",
]
NEPAL_TOKENS = ["nepal", "nepali", "nepalese", "kathmandu", "pokhara"]


def get(path: str, params: dict, tries: int = 4):
    url = f"{BASE}{path}?" + urllib.parse.urlencode(params)
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-voice/1.0"})
            with urllib.request.urlopen(req, timeout=45) as r:
                d = json.loads(r.read().decode("utf-8"))
            return d.get("data", d) if isinstance(d, dict) else d
        except Exception as e:
            if i == tries - 1:
                print(f"  FAIL {path} {params}: {e}")
                return []
            time.sleep(2 * (i + 1))
    return []


def main() -> int:
    posts: dict[str, dict] = {}
    for sub in SUBS:
        for q in QUERIES:
            items = get("/posts/search", {"subreddit": sub, "query": q, "limit": 100, "sort": "desc"})
            print(f"{sub} q='{q}': {len(items)}")
            for p in items:
                pid = p.get("id")
                if not pid:
                    continue
                text = f"{p.get('title','')} {p.get('selftext','')}"
                low = text.lower()
                # for non-Nepali subs, require a Nepal token so we do not import other nationalities
                if sub in ("japanlife", "movingtojapan") and not any(t in low for t in NEPAL_TOKENS):
                    continue
                if not any(k in low for k in ("japan", "japanese", "jlpt", "nihongo", "jft", "nat test", "tokutei")):
                    continue
                posts[pid] = {
                    "id": pid,
                    "subreddit": p.get("subreddit"),
                    "title": p.get("title", "").replace("\n", " "),
                    "selftext": (p.get("selftext") or "").replace("\n", " ")[:4000],
                    "score": p.get("score"),
                    "num_comments": p.get("num_comments"),
                    "created": datetime.fromtimestamp(p.get("created_utc", 0), timezone.utc).strftime("%Y-%m-%d"),
                    "url": "https://reddit.com" + (p.get("permalink") or ""),
                }
            time.sleep(0.4)

    print(f"\nTOTAL posts kept: {len(posts)}")

    # comments on the most-discussed posts
    ranked = sorted(posts.values(), key=lambda x: (x.get("num_comments") or 0), reverse=True)
    comments: list[dict] = []
    for p in ranked[:90]:
        if (p.get("num_comments") or 0) < 2:
            continue
        items = get("/comments/search", {"link_id": p["id"], "limit": 100})
        for c in items:
            body = (c.get("body") or "").replace("\n", " ").strip()
            if len(body) < 25 or body in ("[deleted]", "[removed]"):
                continue
            comments.append({
                "post_id": p["id"],
                "subreddit": p["subreddit"],
                "post_title": p["title"],
                "comment": body[:3000],
                "score": c.get("score"),
                "created": datetime.fromtimestamp(c.get("created_utc", 0), timezone.utc).strftime("%Y-%m-%d"),
                "post_url": p["url"],
            })
        time.sleep(0.35)
    print(f"TOTAL comments: {len(comments)}")

    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "np_reddit_posts.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "subreddit", "title", "selftext", "score", "num_comments", "created", "url"])
        w.writeheader()
        for p in sorted(posts.values(), key=lambda x: -(x.get("score") or 0)):
            w.writerow(p)
    with (OUT / "np_reddit_comments.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["post_id", "subreddit", "post_title", "comment", "score", "created", "post_url"])
        w.writeheader()
        for c in sorted(comments, key=lambda x: -(x.get("score") or 0)):
            w.writerow(c)
    print(f"wrote -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
