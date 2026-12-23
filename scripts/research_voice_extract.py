#!/usr/bin/env python3
"""Extract public user voice from forum sources for research workflows.

Initial implementation: Reddit public JSON endpoints, no OAuth.
Future sources should implement SourceAdapter without changing output code.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import quote, urljoin

import requests

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_ROOT = raw_dir("Social Data", "research_voice", code=PROJECT)
DEFAULT_USER_AGENT = (
    "MaziiStrategyResearchVoiceExtractor/1.0 "
    "(public forum research; no OAuth; contact: mazii-strategy repo)"
)
PULLPUSH_SUBMISSION_URL = "https://api.pullpush.io/reddit/search/submission/"
PULLPUSH_COMMENT_URL = "https://api.pullpush.io/reddit/search/comment/"
CSV_COLUMNS = [
    "source",
    "subreddit",
    "thread_id",
    "type",
    "author_hash",
    "title",
    "text",
    "score",
    "num_comments",
    "created_utc",
    "permalink",
    "query",
]


class VoiceExtractError(RuntimeError):
    """Raised for expected extraction failures with actionable messages."""


@dataclass(frozen=True)
class VoiceRow:
    source: str
    subreddit: str
    thread_id: str
    type: str
    author_hash: str
    title: str
    text: str
    score: int | str
    num_comments: int | str
    created_utc: str
    permalink: str
    query: str

    def as_dict(self) -> dict[str, Any]:
        return {column: getattr(self, column) for column in CSV_COLUMNS}


@dataclass
class ExtractResult:
    rows: list[VoiceRow]
    params: dict[str, Any]
    warnings: list[str]
    source: str

    @property
    def post_count(self) -> int:
        return sum(1 for row in self.rows if row.type == "post")

    @property
    def comment_count(self) -> int:
        return sum(1 for row in self.rows if row.type == "comment")


class SourceAdapter(ABC):
    source_name: str

    @abstractmethod
    def fetch(self, args: argparse.Namespace) -> ExtractResult:
        """Fetch normalized public voice rows."""


class RedditClient:
    """Small resilient client for Reddit public JSON endpoints."""

    def __init__(
        self,
        user_agent: str,
        min_interval_seconds: float,
        max_retries: int,
        backoff_seconds: float,
    ) -> None:
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": user_agent,
                "Accept": "application/json",
            }
        )
        self.min_interval_seconds = min_interval_seconds
        self.max_retries = max_retries
        self.backoff_seconds = backoff_seconds
        self.last_request_at = 0.0
        self.base_urls = ("https://www.reddit.com", "https://old.reddit.com")

    def get_json(self, path: str, params: dict[str, Any]) -> Any:
        """GET JSON with rate limit, retries, and old.reddit fallback."""
        last_error = ""
        for base_url in self.base_urls:
            url = urljoin(base_url, path)
            try:
                return self._get_json_from_url(url, params)
            except VoiceExtractError as exc:
                last_error = str(exc)
                if "HTTP 403" in last_error or "HTTP 429" in last_error:
                    warn(f"Thử fallback endpoint sau lỗi từ {base_url}: {last_error}")
                    continue
                raise
        raise VoiceExtractError(last_error or f"Không fetch được endpoint: {path}")

    def get_url_json(self, url: str, params: dict[str, Any]) -> Any:
        """GET an absolute JSON URL with the same rate limit/retry policy."""
        return self._get_json_from_url(url, params)

    def _get_json_from_url(self, url: str, params: dict[str, Any]) -> Any:
        last_error = ""
        for attempt in range(self.max_retries + 1):
            self._wait_for_rate_limit()
            response = self.session.get(url, params=params, timeout=30)
            if response.status_code == 429:
                wait_seconds = self._retry_wait_seconds(response, attempt)
                last_error = self._format_http_error(response)
                warn(f"Reddit trả 429, sleep {wait_seconds:.1f}s rồi retry: {url}")
                time.sleep(wait_seconds)
                continue
            if response.status_code in {500, 502, 503, 504}:
                wait_seconds = self.backoff_seconds * (2**attempt)
                last_error = self._format_http_error(response)
                warn(
                    f"Reddit trả {response.status_code}, sleep {wait_seconds:.1f}s "
                    f"rồi retry: {url}"
                )
                time.sleep(wait_seconds)
                continue
            if response.status_code != 200:
                raise VoiceExtractError(self._format_http_error(response))
            try:
                return response.json()
            except ValueError as exc:
                body = response.text.replace("\n", " ")[:300]
                raise VoiceExtractError(
                    f"JSON parse failed for {url}: {exc}; body={body!r}"
                ) from exc
        raise VoiceExtractError(last_error or f"Retry exhausted for {url}")

    def _wait_for_rate_limit(self) -> None:
        elapsed = time.monotonic() - self.last_request_at
        if elapsed < self.min_interval_seconds:
            time.sleep(self.min_interval_seconds - elapsed)
        self.last_request_at = time.monotonic()

    def _retry_wait_seconds(self, response: requests.Response, attempt: int) -> float:
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            try:
                return max(float(retry_after), self.min_interval_seconds)
            except ValueError:
                pass
        return self.backoff_seconds * (2**attempt)

    @staticmethod
    def _format_http_error(response: requests.Response) -> str:
        body = response.text.replace("\n", " ")[:300]
        return (
            f"HTTP {response.status_code} for {response.url}; "
            f"body={body!r}"
        )


class RedditAdapter(SourceAdapter):
    source_name = "reddit"

    def fetch(self, args: argparse.Namespace) -> ExtractResult:
        subreddit = normalize_subreddit(args.subreddit)
        client = RedditClient(
            user_agent=args.user_agent,
            min_interval_seconds=args.sleep,
            max_retries=args.max_retries,
            backoff_seconds=args.backoff,
        )
        warnings: list[str] = []
        fetch_method = "reddit_json"
        try:
            posts = self._fetch_posts(client, subreddit, args)
        except VoiceExtractError as exc:
            if not args.archive_fallback or not is_network_security_block(str(exc)):
                raise
            fetch_method = "pullpush_archive_fallback"
            message = (
                "Reddit JSON endpoint bị chặn từ môi trường shell; "
                f"dùng PullPush public archive fallback. Lỗi gốc: {exc}"
            )
            warnings.append(message)
            warn(message)
            posts = self._fetch_archive_posts(client, subreddit, args, warnings)

        rows = [self._post_to_row(post, subreddit, args.query) for post in posts]

        if args.with_comments:
            for post in posts:
                if fetch_method == "reddit_json":
                    try:
                        comment_rows = self._fetch_comment_rows(
                            client=client,
                            post=post,
                            subreddit=subreddit,
                            query=args.query,
                            limit_per_post=args.comment_limit_per_post,
                        )
                    except VoiceExtractError as exc:
                        if not args.archive_fallback or not is_network_security_block(str(exc)):
                            raise
                        fetch_method = "reddit_json_posts_pullpush_comments"
                        message = (
                            "Reddit comment endpoint bị chặn; dùng PullPush comment "
                            f"archive fallback. Lỗi gốc: {exc}"
                        )
                        warnings.append(message)
                        warn(message)
                        comment_rows = self._fetch_archive_comment_rows(
                            client=client,
                            post=post,
                            subreddit=subreddit,
                            query=args.query,
                            limit_per_post=args.comment_limit_per_post,
                        )
                else:
                    comment_rows = self._fetch_archive_comment_rows(
                        client=client,
                        post=post,
                        subreddit=subreddit,
                        query=args.query,
                        limit_per_post=args.comment_limit_per_post,
                    )
                rows.extend(comment_rows)

        if not rows:
            warning = "Không lấy được dòng nào từ Reddit endpoint."
            warnings.append(warning)
            warn(warning)

        params = {
            "source": self.source_name,
            "subreddit": subreddit,
            "sort": args.sort,
            "time": args.time,
            "limit": args.limit,
            "query": args.query or "",
            "with_comments": bool(args.with_comments),
            "comment_limit_per_post": args.comment_limit_per_post,
            "sleep": args.sleep,
            "max_retries": args.max_retries,
            "backoff": args.backoff,
            "user_agent": args.user_agent,
            "archive_fallback": bool(args.archive_fallback),
            "fetch_method": fetch_method,
        }
        return ExtractResult(
            rows=rows,
            params=params,
            warnings=warnings,
            source=self.source_name,
        )

    def _fetch_posts(
        self, client: RedditClient, subreddit: str, args: argparse.Namespace
    ) -> list[dict[str, Any]]:
        after = None
        posts: list[dict[str, Any]] = []
        while len(posts) < args.limit:
            page_limit = min(100, args.limit - len(posts))
            path, params = self._listing_endpoint(subreddit, args, page_limit, after)
            listing = client.get_json(path, params)
            data = listing.get("data", {})
            children = data.get("children", [])
            for child in children:
                if child.get("kind") == "t3":
                    posts.append(child.get("data", {}))
                    if len(posts) >= args.limit:
                        break
            after = data.get("after")
            if not after or not children:
                break
        return posts

    def _fetch_archive_posts(
        self,
        client: RedditClient,
        subreddit: str,
        args: argparse.Namespace,
        warnings: list[str],
    ) -> list[dict[str, Any]]:
        params: dict[str, Any] = {
            "subreddit": subreddit,
            "size": min(args.limit, 100),
            "sort": "desc",
            "sort_type": archive_sort_type(args.sort),
        }
        after = archive_after_epoch(args.time)
        if after is not None:
            params["after"] = after
        if args.query:
            params["q"] = args.query
        payload = client.get_url_json(PULLPUSH_SUBMISSION_URL, params)
        if payload.get("error"):
            raise VoiceExtractError(f"PullPush error: {payload['error']}")
        data = payload.get("data", [])
        if not isinstance(data, list):
            raise VoiceExtractError("PullPush response không có data list")
        if not data and after is not None:
            message = (
                "PullPush archive fallback không có rows trong time-window "
                f"{args.time}; retry archive với time=all. Reddit JSON direct vẫn "
                "là nguồn đúng time-window khi môi trường không bị chặn."
            )
            warnings.append(message)
            warn(message)
            params.pop("after", None)
            payload = client.get_url_json(PULLPUSH_SUBMISSION_URL, params)
            if payload.get("error"):
                raise VoiceExtractError(f"PullPush retry error: {payload['error']}")
            data = payload.get("data", [])
            if not isinstance(data, list):
                raise VoiceExtractError("PullPush retry response không có data list")
        if args.limit > 100 and len(data) >= 100:
            warn(
                "PullPush fallback chỉ lấy 100 rows/page; Reddit JSON direct mới "
                "hỗ trợ pagination đầy đủ cho limit > 100."
            )
        return data[: args.limit]

    def _listing_endpoint(
        self,
        subreddit: str,
        args: argparse.Namespace,
        page_limit: int,
        after: str | None,
    ) -> tuple[str, dict[str, Any]]:
        quoted_subreddit = quote(subreddit, safe="")
        params: dict[str, Any] = {
            "limit": page_limit,
            "raw_json": 1,
        }
        if after:
            params["after"] = after
        if args.query:
            params.update(
                {
                    "q": args.query,
                    "restrict_sr": 1,
                    "sort": args.sort,
                    "t": args.time,
                }
            )
            return f"/r/{quoted_subreddit}/search.json", params
        if args.sort in {"top", "controversial"}:
            params["t"] = args.time
        return f"/r/{quoted_subreddit}/{args.sort}.json", params

    def _fetch_comment_rows(
        self,
        client: RedditClient,
        post: dict[str, Any],
        subreddit: str,
        query: str | None,
        limit_per_post: int,
    ) -> list[VoiceRow]:
        permalink = post.get("permalink")
        if not permalink:
            return []
        path = f"{permalink.rstrip('/')}.json"
        payload = client.get_json(
            path,
            {
                "limit": limit_per_post,
                "sort": "top",
                "raw_json": 1,
            },
        )
        if not isinstance(payload, list) or len(payload) < 2:
            return []
        comments_listing = payload[1].get("data", {}).get("children", [])
        comments: list[dict[str, Any]] = []
        self._collect_comments(comments_listing, comments, limit_per_post)
        return [
            self._comment_to_row(comment, post, subreddit, query)
            for comment in comments[:limit_per_post]
        ]

    def _fetch_archive_comment_rows(
        self,
        client: RedditClient,
        post: dict[str, Any],
        subreddit: str,
        query: str | None,
        limit_per_post: int,
    ) -> list[VoiceRow]:
        post_id = clean_text(post.get("id"))
        if not post_id:
            return []
        payload = client.get_url_json(
            PULLPUSH_COMMENT_URL,
            {
                "link_id": post_id,
                "sort_type": "score",
                "sort": "desc",
                "size": min(limit_per_post, 100),
            },
        )
        if payload.get("error"):
            raise VoiceExtractError(f"PullPush comment error: {payload['error']}")
        comments = payload.get("data", [])
        if not isinstance(comments, list):
            return []
        return [
            self._comment_to_row(comment, post, subreddit, query)
            for comment in comments[:limit_per_post]
        ]

    def _collect_comments(
        self,
        children: list[dict[str, Any]],
        out: list[dict[str, Any]],
        limit: int,
    ) -> None:
        for child in children:
            if len(out) >= limit:
                return
            if child.get("kind") != "t1":
                continue
            data = child.get("data", {})
            out.append(data)
            replies = data.get("replies")
            if isinstance(replies, dict):
                reply_children = replies.get("data", {}).get("children", [])
                self._collect_comments(reply_children, out, limit)

    def _post_to_row(
        self, post: dict[str, Any], subreddit: str, query: str | None
    ) -> VoiceRow:
        return VoiceRow(
            source=self.source_name,
            subreddit=subreddit,
            thread_id=clean_text(post.get("id")),
            type="post",
            author_hash=hash_author(post.get("author")),
            title=clean_text(post.get("title")),
            text=clean_text(post.get("selftext")),
            score=safe_int(post.get("score")),
            num_comments=safe_int(post.get("num_comments")),
            created_utc=iso_from_epoch(post.get("created_utc")),
            permalink=absolute_reddit_url(post.get("permalink")),
            query=query or "",
        )

    def _comment_to_row(
        self,
        comment: dict[str, Any],
        post: dict[str, Any],
        subreddit: str,
        query: str | None,
    ) -> VoiceRow:
        return VoiceRow(
            source=self.source_name,
            subreddit=subreddit,
            thread_id=clean_text(post.get("id")),
            type="comment",
            author_hash=hash_author(comment.get("author")),
            title=clean_text(post.get("title")),
            text=clean_text(comment.get("body")),
            score=safe_int(comment.get("score")),
            num_comments=safe_int(post.get("num_comments")),
            created_utc=iso_from_epoch(comment.get("created_utc")),
            permalink=absolute_reddit_url(comment.get("permalink")),
            query=query or "",
        )


class PTTAdapter(SourceAdapter):
    source_name = "ptt"

    def fetch(self, args: argparse.Namespace) -> ExtractResult:
        raise NotImplementedError(
            "PTT adapter chưa implement. TODO: thêm parser public board HTML, "
            "cookie age-check hợp lệ nếu cần, rate-limit và schema mapping."
        )


class DcardAdapter(SourceAdapter):
    source_name = "dcard"

    def fetch(self, args: argparse.Namespace) -> ExtractResult:
        raise NotImplementedError(
            "Dcard adapter chưa implement. TODO: dùng public endpoints/HTML được phép, "
            "rate-limit và schema mapping."
        )


def normalize_subreddit(subreddit: str) -> str:
    cleaned = subreddit.strip()
    if cleaned.startswith("r/"):
        cleaned = cleaned[2:]
    if not cleaned:
        raise VoiceExtractError("--subreddit không được rỗng")
    return cleaned


def hash_author(author: Any) -> str:
    if not author or str(author) in {"[deleted]", "AutoModerator"}:
        return ""
    digest = hashlib.sha256(str(author).encode("utf-8")).hexdigest()
    return f"sha256:{digest[:16]}"


def iso_from_epoch(value: Any) -> str:
    if value in {None, ""}:
        return ""
    try:
        return datetime.fromtimestamp(float(value), tz=timezone.utc).isoformat()
    except (TypeError, ValueError, OSError):
        return ""


def clean_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("\r\n", "\n").replace("\r", "\n").strip()


def safe_int(value: Any) -> int | str:
    if value in {None, ""}:
        return ""
    try:
        return int(value)
    except (TypeError, ValueError):
        return ""


def absolute_reddit_url(permalink: Any) -> str:
    text = clean_text(permalink)
    if not text:
        return ""
    if text.startswith("http://") or text.startswith("https://"):
        return text
    return f"https://www.reddit.com{text}"


def is_network_security_block(message: str) -> bool:
    markers = (
        "HTTP 403",
        "HTTP 429",
        "network security",
        "Please wait for verification",
        "developer token",
    )
    return any(marker in message for marker in markers)


def archive_sort_type(sort: str) -> str:
    if sort in {"new", "rising"}:
        return "created_utc"
    if sort == "comments":
        return "num_comments"
    return "score"


def archive_after_epoch(time_window: str) -> int | None:
    if time_window == "all":
        return None
    delta_by_window = {
        "hour": timedelta(hours=1),
        "day": timedelta(days=1),
        "week": timedelta(weeks=1),
        "month": timedelta(days=31),
        "year": timedelta(days=365),
    }
    delta = delta_by_window.get(time_window)
    if delta is None:
        return None
    return int((datetime.now(timezone.utc) - delta).timestamp())


def output_paths(result: ExtractResult) -> tuple[Path, Path]:
    date_slug = datetime.now(timezone.utc).strftime("%Y%m%d")
    subreddit = safe_filename(result.params.get("subreddit", "unknown"))
    sort = safe_filename(result.params.get("sort", "unknown"))
    csv_path = OUTPUT_ROOT / result.source / f"reddit_{subreddit}_{sort}_{date_slug}.csv"
    return csv_path, csv_path.with_suffix(".manifest.json")


def safe_filename(value: Any) -> str:
    text = str(value).strip() or "unknown"
    return "".join(ch if ch.isalnum() or ch in {"-", "_"} else "_" for ch in text)


def write_outputs(result: ExtractResult) -> tuple[Path, Path]:
    csv_path, manifest_path = output_paths(result)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for row in result.rows:
            writer.writerow(row.as_dict())

    manifest = {
        "source": result.source,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "csv_path": str(csv_path.relative_to(REPO_ROOT)),
        "row_count": len(result.rows),
        "post_count": result.post_count,
        "comment_count": result.comment_count,
        "columns": CSV_COLUMNS,
        "params": result.params,
        "warnings": result.warnings,
    }
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return csv_path, manifest_path


def print_summary(
    result: ExtractResult,
    csv_path: Path | None,
    manifest_path: Path | None,
    dry_run: bool,
    sample_size: int,
) -> None:
    print(
        f"OK source={result.source} rows={len(result.rows)} "
        f"posts={result.post_count} comments={result.comment_count}"
    )
    if dry_run:
        planned_csv, planned_manifest = output_paths(result)
        print(f"DRY-RUN no-write csv={planned_csv.relative_to(REPO_ROOT)}")
        print(f"DRY-RUN no-write manifest={planned_manifest.relative_to(REPO_ROOT)}")
    elif csv_path and manifest_path:
        print(f"CSV={csv_path.relative_to(REPO_ROOT)}")
        print(f"MANIFEST={manifest_path.relative_to(REPO_ROOT)}")
    if result.warnings:
        for message in result.warnings:
            warn(message)
    print_samples(result.rows, sample_size)


def print_samples(rows: list[VoiceRow], sample_size: int) -> None:
    if sample_size <= 0:
        return
    print(f"SAMPLES first={min(sample_size, len(rows))}")
    for index, row in enumerate(rows[:sample_size], start=1):
        title = truncate(row.title, 80)
        text = truncate(row.text, 120)
        print(f"{index}. type={row.type} score={row.score} title={title!r} text={text!r}")


def truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 1)].rstrip() + "…"


def warn(message: str) -> None:
    print(f"WARNING: {message}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Trích xuất public user-voice từ forum source về CSV chuẩn hoá. "
            "Hiện implement Reddit public JSON; PTT/Dcard là adapter stub."
        )
    )
    subparsers = parser.add_subparsers(dest="source", required=True)

    reddit = subparsers.add_parser(
        "reddit",
        help="Fetch public posts/comments from Reddit JSON endpoints without OAuth.",
    )
    reddit.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    reddit.add_argument("--subreddit", required=True, help="Subreddit name, e.g. LearnJapanese")
    reddit.add_argument(
        "--sort",
        default="top",
        choices=["top", "hot", "new", "rising", "controversial", "relevance", "comments"],
        help="Listing/search sort. Non-search listings support top/hot/new/rising/controversial.",
    )
    reddit.add_argument(
        "--time",
        default="year",
        choices=["hour", "day", "week", "month", "year", "all"],
        help="Time window for top/controversial/search.",
    )
    reddit.add_argument("--limit", type=positive_int, default=100, help="Max posts to fetch.")
    reddit.add_argument("--query", default="", help="Optional subreddit search query.")
    reddit.add_argument(
        "--with-comments",
        action="store_true",
        help="Fetch top comments for each post via <permalink>.json.",
    )
    reddit.add_argument(
        "--comment-limit-per-post",
        type=positive_int,
        default=50,
        help="Max comments to keep per post when --with-comments is set.",
    )
    reddit.add_argument(
        "--no-archive-fallback",
        dest="archive_fallback",
        action="store_false",
        help=(
            "Disable PullPush public archive fallback when Reddit JSON endpoints "
            "return network-security/429 blocks."
        ),
    )
    reddit.set_defaults(archive_fallback=True)
    add_common_args(reddit)
    reddit.set_defaults(adapter=RedditAdapter())

    ptt = subparsers.add_parser("ptt", help="Adapter stub only; not implemented yet.")
    add_common_args(ptt)
    ptt.set_defaults(adapter=PTTAdapter())

    dcard = subparsers.add_parser("dcard", help="Adapter stub only; not implemented yet.")
    add_common_args(dcard)
    dcard.set_defaults(adapter=DcardAdapter())
    return parser


def add_common_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Fetch and print summary, but do not write CSV/manifest.",
    )
    parser.add_argument(
        "--sample-size",
        type=non_negative_int,
        default=3,
        help="Number of sample rows to print after extraction.",
    )
    parser.add_argument(
        "--sleep",
        type=non_negative_float,
        default=1.0,
        help="Minimum seconds between HTTP requests.",
    )
    parser.add_argument(
        "--max-retries",
        type=non_negative_int,
        default=3,
        help="Retry count for 429/5xx responses.",
    )
    parser.add_argument(
        "--backoff",
        type=non_negative_float,
        default=2.0,
        help="Base backoff seconds for 429/5xx retries.",
    )
    parser.add_argument(
        "--user-agent",
        default=DEFAULT_USER_AGENT,
        help="HTTP User-Agent for public endpoints.",
    )


def positive_int(value: str) -> int:
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be > 0")
    return parsed


def non_negative_int(value: str) -> int:
    parsed = int(value)
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be >= 0")
    return parsed


def non_negative_float(value: str) -> float:
    parsed = float(value)
    if parsed < 0:
        raise argparse.ArgumentTypeError("must be >= 0")
    return parsed


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = args.adapter.fetch(args)
        if args.dry_run:
            print_summary(result, None, None, dry_run=True, sample_size=args.sample_size)
            return 0
        csv_path, manifest_path = write_outputs(result)
        print_summary(
            result,
            csv_path,
            manifest_path,
            dry_run=False,
            sample_size=args.sample_size,
        )
        return 0
    except NotImplementedError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    except (requests.RequestException, VoiceExtractError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
