#!/usr/bin/env python3
"""Pull all Facebook Page post comments/replies and test Page Insights access.

This script is stdlib-only. Credentials are read by meta_organic_post_pull.py
from config/meta-credentials.json and are never written to output or logs.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import meta_organic_post_pull as organic
from product import raw_dir

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402

DEFAULT_OUT = raw_dir("Social Data") / "comments_VN_owned_20260723-29.json"
COMMENT_FIELDS = "id,from{name,id},message,created_time,like_count,comment_count"
PAGE_METRICS = ("page_impressions_unique", "page_impressions", "page_post_engagements")


def fetch_comment_edge(node_id: str, token: str, version: str) -> list[dict[str, Any]]:
    return organic.paginate(
        f"{node_id}/comments",
        token,
        {"fields": COMMENT_FIELDS, "filter": "stream", "limit": 100},
        version,
        f"fetch comments for {node_id}",
    )


def fetch_comment_tree(node_id: str, token: str, version: str) -> list[dict[str, Any]]:
    # filter=stream on a post returns the full stream, including replies.
    # De-duplicate defensively across pagination boundaries without fetching
    # each reply edge again (which would duplicate those replies).
    comments = fetch_comment_edge(node_id, token, version)
    normalized = [
        {
            "id": comment.get("id"),
            "from": comment.get("from"),
            "message": comment.get("message"),
            "created_time": comment.get("created_time"),
            "like_count": comment.get("like_count"),
            "comment_count": comment.get("comment_count"),
        }
        for comment in comments
    ]
    return list({str(comment["id"]): comment for comment in normalized}.values())


def flatten_comments(comments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return comments


def probe_page_insights(page_id: str, token: str) -> dict[str, dict[str, Any]]:
    results: dict[str, dict[str, Any]] = {}
    for metric in PAGE_METRICS:
        try:
            payload = organic.graph(
                f"{page_id}/insights", token, {"metric": metric, "period": "day"},
                "v20.0", f"page insight {metric}",
            )
            # Meta paging URLs embed the Page token; never persist or print them.
            results[metric] = {"status": "success", "data": payload.get("data", [])}
        except organic.PullError as exc:
            results[metric] = {"status": "error", "error": str(exc)}
    return results


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--links", nargs="+", required=True)
    parser.add_argument("--dates", nargs="+", required=True, help="One YYYY-MM-DD per link")
    parser.add_argument("--page-name", default="Mazii")
    parser.add_argument("--since", required=True)
    parser.add_argument("--until", required=True)
    parser.add_argument("--api-version", default="v21.0")
    parser.add_argument("--config", type=Path, default=organic.DEFAULT_CONFIG)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    args = parser.parse_args()
    if len(args.links) != len(args.dates):
        parser.error("--dates must contain exactly one date per link")
    return args


def main() -> int:
    args = parse_args()
    try:
        user_token, business_id = organic.load_credentials(args.config)
        if not business_id.strip():
            raise organic.PullError("business_id is empty")
        page_id, page_token = organic.get_page(args.page_name, user_token, args.api_version)
        fields = "id,created_time,permalink_url,message"
        posts = organic.paginate(
            f"{page_id}/published_posts", page_token,
            {"fields": fields, "since": args.since, "until": args.until, "limit": 100},
            args.api_version, "list published posts for comments",
        )
        matches, errors, methods = organic.match_posts(args.links, args.dates, posts)
        output: dict[str, Any] = {}
        failures = 0
        for index, (share_link, post, error) in enumerate(zip(args.links, matches, errors), 1):
            if post is None:
                failures += 1
                print(f"UNMATCHED {index} {share_link}: {error}", file=sys.stderr)
                continue
            permalink = str(post["permalink_url"])
            tree = fetch_comment_tree(str(post["id"]), page_token, args.api_version)
            flat = flatten_comments(tree)
            output[permalink] = {
                "share_link": share_link,
                "post_id": post["id"],
                "created_time": post.get("created_time"),
                "match_method": methods[index - 1],
                "stream_comment_count": len(tree),
                "total_comments_including_replies": len(flat),
                "comments": tree,
            }
            print(f"COMMENTS post {index}: top_level={len(tree)} including_replies={len(flat)}", file=sys.stderr)

        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"WROTE {args.out}", file=sys.stderr)

        diagnostics = probe_page_insights(page_id, page_token)
        print("PAGE_INSIGHTS_DIAGNOSTIC=" + json.dumps(diagnostics, ensure_ascii=False), file=sys.stderr)
        return 2 if failures else 0
    except (organic.PullError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
