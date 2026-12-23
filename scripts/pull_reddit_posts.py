"""
Pull posts from one or more subreddits (last N days) via Reddit public JSON API.
Combines top/hot/new/controversial/rising for max coverage. Dedup by post id.

Usage:
    python scripts/pull_reddit_posts.py learnjapanese
    python scripts/pull_reddit_posts.py WriteStreakJP LearnJapaneseNovice movingtojapan
    python scripts/pull_reddit_posts.py --days 180 WaniKani Renshuu Bunpro Anki

Output: Raw Data/Social Data/reddit/reddit_<subreddit>_<period>.csv
"""

import argparse
import csv
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

DEFAULT_DAYS = 180
USER_AGENT = "mazii-research-script/1.0 (contact: nguyettm@eupgroup.net)"
PAGE_LIMIT = 100
REQUEST_SLEEP = 1.2

LISTINGS = [
    ("top", "year", "top_year"),
    ("top", "month", "top_month"),
    ("controversial", "year", "controversial_year"),
    ("hot", None, "hot"),
    ("new", None, "new"),
    ("rising", None, "rising"),
]

FIELDS = [
    "id",
    "created_utc",
    "created_date_utc",
    "title",
    "selftext",
    "score",
    "upvote_ratio",
    "upvotes",
    "downvotes",
    "num_comments",
    "author",
    "flair",
    "domain",
    "is_self",
    "over_18",
    "stickied",
    "num_crossposts",
    "url",
    "permalink",
    "source_sort",
]


def estimate_votes(score, ratio):
    """Estimate upvotes/downvotes from score + upvote_ratio.

    score = U - D, ratio = U / (U + D)
    => U = score * ratio / (2*ratio - 1), D = score * (1 - ratio) / (2*ratio - 1)
    Returns ("", "") when ratio ~= 0.5 (formula unstable).
    """
    try:
        score = float(score)
        ratio = float(ratio)
    except (TypeError, ValueError):
        return "", ""
    denom = 2 * ratio - 1
    if abs(denom) < 0.01:
        return "", ""
    u = score * ratio / denom
    d = score * (1 - ratio) / denom
    return max(0, round(u)), max(0, round(d))


def fetch_listing(subreddit: str, sort: str, t: str | None, cutoff_ts: float) -> list[dict]:
    posts = []
    after = None
    seen = 0
    page = 0
    base_url = f"https://www.reddit.com/r/{subreddit}/{sort}.json"
    headers = {"User-Agent": USER_AGENT}

    while page < 10:
        params = {"limit": PAGE_LIMIT}
        if t:
            params["t"] = t
        if after:
            params["after"] = after

        try:
            resp = requests.get(base_url, params=params, headers=headers, timeout=20)
            resp.raise_for_status()
        except requests.RequestException as e:
            print(f"  [!] request failed on page {page}: {e}", file=sys.stderr)
            break

        data = resp.json().get("data", {})
        children = data.get("children", [])
        if not children:
            break

        all_older = True
        for child in children:
            p = child.get("data", {})
            seen += 1
            if p.get("created_utc", 0) >= cutoff_ts:
                posts.append(p)
                all_older = False

        after = data.get("after")
        page += 1

        if not after:
            break
        if sort == "new" and all_older:
            break

        time.sleep(REQUEST_SLEEP)

    print(f"  [{sort}{'/' + t if t else ''}] fetched {seen} posts, {len(posts)} within window")
    return posts


def normalize(post: dict, source_sort: str) -> dict:
    created = post.get("created_utc", 0)
    score = post.get("score", 0)
    ratio = post.get("upvote_ratio", "")
    upvotes, downvotes = estimate_votes(score, ratio)
    return {
        "id": post.get("id", ""),
        "created_utc": int(created) if created else "",
        "created_date_utc": datetime.fromtimestamp(created, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S") if created else "",
        "title": (post.get("title") or "").replace("\r", " ").replace("\n", " "),
        "selftext": post.get("selftext") or "",
        "score": score,
        "upvote_ratio": ratio,
        "upvotes": upvotes,
        "downvotes": downvotes,
        "num_comments": post.get("num_comments", 0),
        "author": post.get("author", ""),
        "flair": post.get("link_flair_text") or "",
        "domain": post.get("domain", ""),
        "is_self": post.get("is_self", ""),
        "over_18": post.get("over_18", ""),
        "stickied": post.get("stickied", ""),
        "num_crossposts": post.get("num_crossposts", 0),
        "url": post.get("url", ""),
        "permalink": "https://www.reddit.com" + (post.get("permalink") or ""),
        "source_sort": source_sort,
    }


def pull_subreddit(subreddit: str, days: int, out_dir: Path) -> tuple[int, Path | None]:
    now = datetime.now(tz=timezone.utc)
    cutoff = now - timedelta(days=days)
    cutoff_ts = cutoff.timestamp()

    print(f"\n=== r/{subreddit} ===")
    print(f"Cutoff: {cutoff.strftime('%Y-%m-%d')} -> Now: {now.strftime('%Y-%m-%d')}")

    by_id: dict[str, dict] = {}
    any_success = False

    for sort, t, label in LISTINGS:
        print(f"Fetching {label}...")
        posts = fetch_listing(subreddit, sort, t, cutoff_ts)
        if posts:
            any_success = True
        for p in posts:
            pid = p.get("id")
            if pid and pid not in by_id:
                by_id[pid] = normalize(p, label)
        time.sleep(REQUEST_SLEEP)

    if not any_success and not by_id:
        print(f"  [!] No posts fetched for r/{subreddit}. Sub may not exist or is private.")
        return 0, None

    rows = sorted(by_id.values(), key=lambda r: r["created_utc"] or 0, reverse=True)

    period = f"{cutoff.strftime('%Y-%m')}_{now.strftime('%Y-%m')}"
    out_path = out_dir / f"reddit_{subreddit.lower()}_{period}.csv"

    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Done. {len(rows)} unique posts -> {out_path}")
    if rows:
        oldest = datetime.fromtimestamp(rows[-1]["created_utc"], tz=timezone.utc)
        newest = datetime.fromtimestamp(rows[0]["created_utc"], tz=timezone.utc)
        print(f"Date range: {oldest.strftime('%Y-%m-%d')} -> {newest.strftime('%Y-%m-%d')}")
    return len(rows), out_path


def main():
    parser = argparse.ArgumentParser(description="Pull Reddit posts from one or more subreddits.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("subreddits", nargs="+", help="Subreddit names (without r/ prefix)")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS, help=f"Days back to fetch (default: {DEFAULT_DAYS})")
    args = parser.parse_args()

    out_dir = raw_dir("Social Data", "reddit", code=PROJECT)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = []
    for sub in args.subreddits:
        sub_clean = sub.lstrip("r/").lstrip("/")
        count, path = pull_subreddit(sub_clean, args.days, out_dir)
        summary.append((sub_clean, count, path))
        time.sleep(2)  # polite pause between subreddits

    print("\n\n=== SUMMARY ===")
    for sub, count, path in summary:
        status = f"{count} posts -> {path.name}" if path else "FAILED"
        print(f"  r/{sub}: {status}")


if __name__ == "__main__":
    main()
