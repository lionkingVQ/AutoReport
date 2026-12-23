#!/usr/bin/env python3
"""Extract public TikTok, Instagram, Facebook, and Threads post metadata and images.

This tool only reads public pages. It does not log in, bypass consent/CAPTCHA,
or call private APIs. Playwright is imported lazily so TikTok's public embed
path remains usable when Playwright or Chromium is unavailable.
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import html
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import quote, urljoin, urlparse
import xml.etree.ElementTree as ET

import requests

try:
    from scripts import tiktok_extract
except ImportError:  # Running this file directly adds scripts/ to sys.path.
    import tiktok_extract  # type: ignore[no-redef]


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
)
ROOT = Path(__file__).resolve().parents[1]
REDDIT_USER_AGENT = "mazii-strategy-campaign-tracking/1.0 (contact: nguyettm@eupgroup.net)"
REQUEST_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept-Language": "en-US,en;q=0.9,vi;q=0.8",
}
PLATFORM_HOSTS = {
    "tiktok": ("tiktok.com", "tiktokv.com"),
    "instagram": ("instagram.com", "instagr.am"),
    "facebook": ("facebook.com", "fb.watch", "fb.com"),
    "threads": ("threads.com", "threads.net"),
    "youtube": ("youtube.com", "youtu.be", "youtube-nocookie.com"),
    "reddit": ("reddit.com", "redd.it"),
}
IMAGE_KEYS = {
    "display_url",
    "display_src",
    "image_url",
    "imageurl",
    "thumbnail_url",
    "thumbnailurl",
    "contenturl",
}
LOGIN_URL_MARKERS = ("/accounts/login", "/login.php", "/checkpoint/")
LOGIN_TEXT_MARKERS = (
    "log in to continue",
    "login to continue",
    "you must log in",
    "đăng nhập để tiếp tục",
    "sign up to see photos",
)
CAPTCHA_MARKERS = (
    "captcha",
    "verify you are human",
    "security check required",
    "xác minh bạn là con người",
)
UNAVAILABLE_MARKERS = (
    "the link to this photo or video may be broken",
    "the post may have been removed",
    "isn't available",
    "post isn't available",
    "post is not available",
    "this content isn't available",
    "this content is not available",
    "this page isn't available",
    "page isn't available",
    "sorry, this page isn't available",
    "nội dung này hiện không hiển thị",
    "trang này hiện không khả dụng",
)
PRIVATE_MARKERS = (
    "this account is private",
    "account is private",
    "tài khoản này là riêng tư",
)
JUNK_CONTENT_MARKERS = (
    "meta.ai site",
    "intern site in general",
    "post isn't available",
    "post is not available",
)


class BrowserUnavailable(RuntimeError):
    """Playwright or its Chromium executable is not installed."""


class MetaParser(HTMLParser):
    """Small, dependency-free parser used by the requests fallback."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.metas: list[dict[str, str]] = []
        self.images: list[str] = []
        self.json_scripts: list[str] = []
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []
        self._in_title = False
        self._json_script = False
        self._script_parts: list[str] = []
        self._skip_text_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_name = tag.lower()
        values = {key.lower(): value or "" for key, value in attrs}
        if tag_name in {"script", "style", "noscript"}:
            self._skip_text_depth += 1
        if tag_name == "meta":
            self.metas.append(values)
        elif tag_name == "img" and values.get("src"):
            self.images.append(values["src"])
        elif tag_name == "title":
            self._in_title = True
        elif tag_name == "script" and "json" in values.get("type", "").lower():
            self._json_script = True
            self._script_parts = []

    def handle_endtag(self, tag: str) -> None:
        tag_name = tag.lower()
        if tag_name == "title":
            self._in_title = False
        elif tag_name == "script" and self._json_script:
            text = "".join(self._script_parts).strip()
            if text:
                self.json_scripts.append(text)
            self._json_script = False
            self._script_parts = []
        if tag_name in {"script", "style", "noscript"} and self._skip_text_depth:
            self._skip_text_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        if self._json_script:
            self._script_parts.append(data)
        elif not self._skip_text_depth and data.strip():
            self.text_parts.append(data)


def empty_result(platform: str | None, source_url: str) -> dict[str, Any]:
    return {
        "platform": platform,
        "source_url": source_url,
        "url": source_url,
        "resolved_url": None,
        "status": "error",
        "reason": None,
        "post_type": None,
        "caption": None,
        "author": None,
        "timestamp": None,
        "image_urls": [],
        "downloaded_images": [],
        "stats": {},
        "reach": None,
        "impressions": None,
        "views": None,
        "likes": None,
        "comments": None,
        "shares": None,
        "saves": None,
        "notes": [],
    }


def normalize_url(source: str) -> str:
    source = source.strip()
    if not re.match(r"^https?://", source, re.I):
        source = "https://" + source.lstrip("/")
    return source


def detect_platform(source: str) -> str | None:
    try:
        host = (urlparse(normalize_url(source)).hostname or "").lower().rstrip(".")
    except ValueError:
        return None
    for platform, suffixes in PLATFORM_HOSTS.items():
        if any(host == suffix or host.endswith("." + suffix) for suffix in suffixes):
            return platform
    return None


def unique_strings(values: list[Any], limit: int | None = None) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for value in values:
        if not isinstance(value, str):
            continue
        value = html.unescape(value).replace("\\u0026", "&").strip()
        if not value or value in seen:
            continue
        seen.add(value)
        found.append(value)
        if limit is not None and len(found) >= limit:
            break
    return found


def unique_image_urls(values: list[Any], limit: int | None = None) -> list[str]:
    """Deduplicate CDN resize/signature variants that share the same image path."""
    found: list[str] = []
    seen: set[str] = set()
    for value in unique_strings(values):
        parsed = urlparse(value)
        identity = f"{parsed.hostname or ''}{parsed.path}".lower() or value
        if identity in seen:
            continue
        seen.add(identity)
        found.append(value)
        if limit is not None and len(found) >= limit:
            break
    return found


def clean_text(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    value = html.unescape(value).replace("\\n", "\n")
    value = re.sub(r"[ \t\r\f\v]+", " ", value)
    value = re.sub(r"\n{3,}", "\n\n", value).strip()
    return value or None


def meta_values(metas: list[dict[str, str]], *names: str) -> list[str]:
    wanted = {name.lower() for name in names}
    values = []
    for meta in metas:
        key = (meta.get("property") or meta.get("name") or "").lower()
        if key in wanted and meta.get("content"):
            values.append(meta["content"])
    return values


def parse_number(value: str) -> int | float | str:
    raw = value.strip().replace(" ", "")
    suffix = raw[-1:].lower()
    multiplier = {"k": 1_000, "m": 1_000_000, "b": 1_000_000_000}.get(suffix)
    if multiplier:
        try:
            return int(float(raw[:-1].replace(",", ".")) * multiplier)
        except ValueError:
            return value
    digits = re.sub(r"[^0-9]", "", raw)
    return int(digits) if digits else value


def number_or_none(value: Any) -> int | float | None:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else value
    if isinstance(value, str):
        text = value.strip()
        if not text or text.upper() in {"NA", "N/A", "NONE", "NULL"}:
            return None
        parsed = parse_number(text)
        if isinstance(parsed, (int, float)) and not isinstance(parsed, bool):
            return parsed
    return None


def first_metric(stats: dict[str, Any], *keys: str) -> int | float | None:
    for key in keys:
        if key in stats:
            value = number_or_none(stats.get(key))
            if value is not None:
                return value
    return None


def apply_unified_schema(result: dict[str, Any]) -> dict[str, Any]:
    """Add campaign-level metric fields while preserving raw platform stats."""
    stats = result.get("stats") if isinstance(result.get("stats"), dict) else {}
    reach = first_metric(stats, "reach", "post_total_media_view_unique")
    impressions = first_metric(stats, "impressions", "post_media_view")
    views = first_metric(stats, "views", "view_count", "viewCount", "playCount")
    likes = first_metric(stats, "likes", "like_count", "diggCount", "score", "upvotes")
    comments = first_metric(
        stats,
        "comments",
        "comment_count",
        "comments_count",
        "commentCount",
        "num_comments",
        "replies",
    )
    shares = first_metric(stats, "shares", "share_count", "shareCount")
    if shares is None:
        reposts = first_metric(stats, "reposts") or 0
        quotes = first_metric(stats, "quotes") or 0
        shares = reposts + quotes if reposts or quotes else None
    saves = first_metric(stats, "saves", "saved", "save_count", "collectCount")

    result["url"] = result.get("resolved_url") or result.get("url") or result.get("source_url")
    for key, value in (
        ("reach", reach),
        ("impressions", impressions),
        ("views", views),
        ("likes", likes),
        ("comments", comments),
        ("shares", shares),
        ("saves", saves),
    ):
        result[key] = value
    return result


def extract_stats_from_text(text: str) -> dict[str, Any]:
    stats: dict[str, Any] = {}
    patterns = {
        "likes": r"([\d][\d.,]*\s*[KMB]?)\s+(?:likes?|lượt thích)",
        "comments": r"([\d][\d.,]*\s*[KMB]?)\s+(?:comments?|bình luận)",
        "shares": r"([\d][\d.,]*\s*[KMB]?)\s+(?:shares?|lượt chia sẻ)",
        "views": r"([\d][\d.,]*\s*[KMB]?)\s+(?:views?|lượt xem)",
    }
    for name, pattern in patterns.items():
        match = re.search(pattern, text, re.I)
        if match:
            stats[name] = parse_number(match.group(1))
    return stats


def strip_html_text(value: str) -> str:
    text = re.sub(r"<[^>]+>", " ", value)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def extract_facebook_embed_stats(html_text: str) -> dict[str, Any]:
    """Parse public Facebook plugin counters without rendering full facebook.com."""
    stats: dict[str, Any] = {}
    label_map = {
        "like": "likes",
        "comment": "comments",
        "share": "shares",
        "view": "views",
    }
    for label, key in label_map.items():
        pattern = rf'title=["\']{label}["\'][^>]*>(?P<body>.*?)</div>'
        for match in re.finditer(pattern, html_text, flags=re.I | re.S):
            text = strip_html_text(match.group("body"))
            count_match = re.search(r"([\d][\d.,]*\s*[KMB]?)", text, flags=re.I)
            if count_match:
                stats[key] = parse_number(count_match.group(1))
                break
    text_stats = extract_stats_from_text(strip_html_text(html_text))
    for key, value in text_stats.items():
        stats.setdefault(key, value)
    return stats


def walk_json(value: Any, state: dict[str, list[Any]], parent_key: str = "") -> None:
    if isinstance(value, dict):
        lowered = {str(key).lower(): item for key, item in value.items()}

        author = lowered.get("author") or lowered.get("owner")
        if isinstance(author, dict):
            for key in ("alternateName", "username", "uniqueId", "name"):
                candidate = author.get(key) or author.get(key.lower())
                if isinstance(candidate, str):
                    state["authors"].append(candidate)

        interaction_type = lowered.get("interactiontype")
        count = lowered.get("userinteractioncount")
        if isinstance(interaction_type, str) and count is not None:
            name = interaction_type.rsplit("/", 1)[-1].replace("Action", "").lower()
            name = {
                "like": "likes",
                "comment": "comments",
                "share": "shares",
                "view": "views",
                "watch": "views",
            }.get(name, name)
            if name:
                state["interactions"].append((name, count))

        for key, item in value.items():
            lowered_key = str(key).lower()
            if lowered_key in IMAGE_KEYS and isinstance(item, str):
                state["images"].append(item)
            elif lowered_key == "image":
                if isinstance(item, str):
                    state["images"].append(item)
                elif isinstance(item, list):
                    state["images"].extend(candidate for candidate in item if isinstance(candidate, str))
            elif lowered_key in {"caption", "articlebody", "headline", "description"}:
                if isinstance(item, str):
                    state["captions"].append(item)
                elif isinstance(item, dict) and isinstance(item.get("text"), str):
                    state["captions"].append(item["text"])
            elif lowered_key in {"username", "alternateName".lower()} and parent_key in {"author", "owner"}:
                if isinstance(item, str):
                    state["authors"].append(item)
            walk_json(item, state, lowered_key)
    elif isinstance(value, list):
        for item in value:
            walk_json(item, state, parent_key)


def parse_json_scripts(scripts: list[str]) -> dict[str, list[Any]]:
    state: dict[str, list[Any]] = {
        "images": [],
        "captions": [],
        "authors": [],
        "interactions": [],
    }
    for script in scripts:
        try:
            root = json.loads(script)
        except (json.JSONDecodeError, TypeError):
            continue
        walk_json(root, state)
    return state


def instagram_shortcode(source_url: str) -> str | None:
    match = re.search(r"/(?:p|reel|tv)/([^/?#]+)", urlparse(source_url).path, re.I)
    return match.group(1) if match else None


def threads_url_parts(source_url: str) -> tuple[str | None, str | None]:
    match = re.search(r"/@([^/]+)/post/([^/?#]+)", urlparse(source_url).path, re.I)
    return (match.group(1), match.group(2)) if match else (None, None)


def youtube_video_id(source_url: str) -> str | None:
    parsed = urlparse(source_url)
    host = (parsed.hostname or "").lower()
    if host.endswith("youtu.be"):
        candidate = parsed.path.strip("/").split("/", 1)[0]
        return candidate if re.fullmatch(r"[\w-]{11}", candidate) else None
    parts = [part for part in parsed.path.split("/") if part]
    for marker in ("shorts", "embed", "live", "v"):
        if marker in parts:
            index = parts.index(marker)
            if index + 1 < len(parts) and re.fullmatch(r"[\w-]{11}", parts[index + 1]):
                return parts[index + 1]
    query = dict(piece.split("=", 1) for piece in parsed.query.split("&") if "=" in piece)
    candidate = query.get("v")
    return candidate if candidate and re.fullmatch(r"[\w-]{11}", candidate) else None


def find_ytdlp_binary() -> str | None:
    exe = "yt-dlp.exe" if os.name == "nt" else "yt-dlp"
    repo_binary = ROOT / "tools" / "bin" / exe
    if repo_binary.exists():
        return str(repo_binary)
    return shutil.which("yt-dlp")


def extract_youtube(source_url: str) -> dict[str, Any]:
    result = empty_result("youtube", source_url)
    video_id = youtube_video_id(source_url)
    if not video_id:
        result["status"] = "unavailable"
        result["reason"] = "youtube_video_id_missing"
        result["notes"].append("Không parse được YouTube video id.")
        return result

    ytdlp = find_ytdlp_binary()
    if not ytdlp:
        result["status"] = "blocked"
        result["reason"] = "dependency_missing"
        result["notes"].append("yt-dlp missing: chạy python setup.py để cài tools/bin/yt-dlp.")
        return result

    fields = [
        "id",
        "title",
        "view_count",
        "like_count",
        "comment_count",
        "uploader",
        "timestamp",
        "webpage_url",
    ]
    command = [ytdlp, "--encoding", "utf-8", "--skip-download", "--no-warnings", "--no-playlist"]
    for field in fields:
        command.extend(["--print", f"{field}=%({field})s"])
    command.append(source_url)
    try:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
    except subprocess.TimeoutExpired as exc:
        result["status"] = "unavailable"
        result["reason"] = "youtube_ytdlp_timeout"
        result["notes"].append(f"yt-dlp timeout: {exc}")
        return result
    except OSError as exc:
        result["status"] = "blocked"
        result["reason"] = "dependency_error"
        result["notes"].append(f"yt-dlp launch failed: {type(exc).__name__}: {exc}")
        return result

    if completed.returncode != 0:
        result["status"] = "unavailable"
        result["reason"] = "youtube_ytdlp_failed"
        result["notes"].append((completed.stderr or completed.stdout or "").strip()[:1000])
        return result

    values: dict[str, str] = {}
    for line in completed.stdout.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()

    stats = {
        "view_count": number_or_none(values.get("view_count")),
        "like_count": number_or_none(values.get("like_count")),
        "comment_count": number_or_none(values.get("comment_count")),
    }
    result.update(
        {
            "status": "ok",
            "post_type": "video",
            "caption": clean_text(values.get("title")),
            "author": clean_text(values.get("uploader")),
            "timestamp": number_or_none(values.get("timestamp")),
            "resolved_url": values.get("webpage_url") or f"https://www.youtube.com/watch?v={video_id}",
            "stats": {key: value for key, value in stats.items() if value is not None},
        }
    )
    return result


def reddit_post_id(source_url: str) -> str | None:
    match = re.search(r"/comments/([0-9a-z]+)/", urlparse(source_url).path + "/", re.I)
    return match.group(1).lower() if match else None


def reddit_headers(*, accept: str = "text/html") -> dict[str, str]:
    return {
        "User-Agent": f"{USER_AGENT} {REDDIT_USER_AGENT}",
        "Accept": accept,
        "Accept-Language": "en-US,en;q=0.9",
    }


def resolve_reddit_url(session: requests.Session, source_url: str) -> tuple[str, list[str]]:
    notes: list[str] = []
    parsed = urlparse(source_url)
    needs_resolve = "/s/" in parsed.path or (parsed.hostname or "").lower().endswith("redd.it")
    if not needs_resolve:
        return source_url, notes
    try:
        response = session.get(
            source_url,
            headers=reddit_headers(),
            allow_redirects=True,
            timeout=20,
        )
        if response.url and response.url != source_url:
            notes.append(f"reddit_short_resolved: {response.url}")
            return response.url, notes
        notes.append(f"reddit_short_resolve_no_redirect: HTTP {response.status_code}")
    except requests.RequestException as exc:
        notes.append(f"reddit_short_resolve_failed: {type(exc).__name__}: {exc}")
    return source_url, notes


def old_reddit_url(permalink_url: str, post_id: str) -> str:
    parsed = urlparse(permalink_url)
    if post_id not in parsed.path:
        return f"https://old.reddit.com/comments/{post_id}/"
    return parsed._replace(scheme="https", netloc="old.reddit.com", query="", fragment="").geturl()


def html_attr(tag: str, name: str) -> str | None:
    match = re.search(rf'\b{name}=["\'](.*?)["\']', tag, flags=re.I | re.S)
    return html.unescape(match.group(1)) if match else None


def parse_old_reddit_html(html_text: str, post_id: str) -> dict[str, Any]:
    tag_match = re.search(
        rf'<div\b[^>]*\bdata-fullname=["\']t3_{re.escape(post_id)}["\'][^>]*>',
        html_text,
        flags=re.I | re.S,
    )
    if not tag_match:
        tag_match = re.search(
            rf'<div\b[^>]*\bid-t3_{re.escape(post_id)}\b[^>]*>',
            html_text,
            flags=re.I | re.S,
        )
    if not tag_match:
        return {}
    tag = tag_match.group(0)
    title = None
    title_match = re.search(
        r'<a\b[^>]*class=["\'][^"\']*\btitle\b[^"\']*["\'][^>]*>(.*?)</a>',
        html_text[tag_match.end() : tag_match.end() + 8000],
        flags=re.I | re.S,
    )
    if title_match:
        title = strip_html_text(title_match.group(1))
    permalink = html_attr(tag, "data-permalink")
    resolved_url = urljoin("https://www.reddit.com", permalink or "")
    score = number_or_none(html_attr(tag, "data-score"))
    comments = number_or_none(html_attr(tag, "data-comments-count"))
    timestamp = None
    raw_timestamp = number_or_none(html_attr(tag, "data-timestamp"))
    if raw_timestamp is not None:
        try:
            timestamp = dt.datetime.fromtimestamp(float(raw_timestamp) / 1000, tz=dt.timezone.utc).isoformat()
        except (OSError, ValueError):
            timestamp = raw_timestamp
    stats: dict[str, Any] = {}
    if score is not None:
        stats["score"] = score
        # Reddit public HTML exposes score, not exact upvote count. For campaign
        # "Like on Post", score is the only public proxy available.
        stats["upvotes"] = score
    if comments is not None:
        stats["num_comments"] = comments
        stats["comments"] = comments
    return {
        "caption": title,
        "author": clean_text(html_attr(tag, "data-author")),
        "timestamp": timestamp,
        "post_type": "text" if (html_attr(tag, "data-domain") or "").startswith("self.") else "link",
        "resolved_url": resolved_url if resolved_url != "https://www.reddit.com" else None,
        "stats": stats,
    }


def fetch_pullpush_submission(session: requests.Session, post_id: str) -> tuple[dict[str, Any], list[str]]:
    notes: list[str] = []
    url = "https://api.pullpush.io/reddit/submission/search/"
    try:
        response = session.get(
            url,
            params={"ids": post_id},
            headers=reddit_headers(accept="application/json"),
            timeout=20,
        )
        if response.status_code != 200:
            notes.append(f"pullpush_submission_http_{response.status_code}")
            return {}, notes
        payload = response.json()
    except (requests.RequestException, ValueError) as exc:
        notes.append(f"pullpush_submission_failed: {type(exc).__name__}: {exc}")
        return {}, notes
    rows = payload.get("data") if isinstance(payload, dict) else None
    if not isinstance(rows, list) or not rows:
        notes.append("pullpush_submission_empty")
        return {}, notes
    row = rows[0] if isinstance(rows[0], dict) else {}
    stats: dict[str, Any] = {}
    score = number_or_none(row.get("score"))
    comments = number_or_none(row.get("num_comments"))
    if score is not None:
        stats["score"] = score
        stats["upvotes"] = score
    if comments is not None:
        stats["num_comments"] = comments
        stats["comments"] = comments
    return {
        "caption": clean_text(row.get("title")),
        "author": clean_text(row.get("author")),
        "timestamp": row.get("created_utc"),
        "post_type": "text" if row.get("is_self") else "link",
        "resolved_url": urljoin("https://www.reddit.com", str(row.get("permalink") or "")),
        "stats": stats,
    }, notes


def fetch_reddit_rss(session: requests.Session, resolved_url: str, post_id: str) -> tuple[dict[str, Any], list[str]]:
    notes: list[str] = []
    path = urlparse(resolved_url).path
    sub_match = re.search(r"/r/([^/]+)/comments/", path, flags=re.I)
    if sub_match:
        rss_url = f"https://www.reddit.com/r/{sub_match.group(1)}/comments/{post_id}/.rss"
    else:
        rss_url = f"https://www.reddit.com/comments/{post_id}/.rss"
    try:
        response = session.get(
            rss_url,
            headers=reddit_headers(accept="application/atom+xml,application/xml"),
            timeout=20,
        )
        if response.status_code != 200:
            notes.append(f"reddit_rss_http_{response.status_code}")
            return {}, notes
        root = ET.fromstring(response.text)
    except (requests.RequestException, ET.ParseError) as exc:
        notes.append(f"reddit_rss_failed: {type(exc).__name__}: {exc}")
        return {}, notes
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    entries = root.findall("atom:entry", ns)
    if not entries:
        notes.append("reddit_rss_empty")
        return {}, notes
    first = entries[0]
    title = first.findtext("atom:title", default="", namespaces=ns)
    author = first.findtext("atom:author/atom:name", default="", namespaces=ns)
    link = first.find("atom:link", ns)
    resolved = link.attrib.get("href") if link is not None else resolved_url
    comments = max(0, len(entries) - 1)
    notes.append("reddit_rss_comment_count_is_feed_entry_count_minus_one")
    return {
        "caption": clean_text(title),
        "author": clean_text(author.replace("/u/", "")),
        "resolved_url": resolved,
        "post_type": "text",
        "stats": {"num_comments": comments, "comments": comments},
    }, notes


async def reddit_browser_html(url: str) -> tuple[str, str]:
    node_options = os.environ.get("NODE_OPTIONS", "")
    if "--max-old-space-size" not in node_options:
        os.environ["NODE_OPTIONS"] = (node_options + " --max-old-space-size=2048").strip()
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:
        raise BrowserUnavailable("cần cài playwright: python setup.py") from exc

    async with async_playwright() as playwright:
        launch_args = [
            "--disable-background-networking",
            "--disable-component-update",
            "--disable-dev-shm-usage",
            "--disable-extensions",
            "--mute-audio",
            "--no-first-run",
            "--js-flags=--max-old-space-size=512",
        ]
        browser = await playwright.chromium.launch(headless=True, args=launch_args)
        try:
            context = await browser.new_context(
                user_agent=USER_AGENT,
                locale="en-US",
                extra_http_headers={"Accept-Language": "en-US,en;q=0.9"},
            )

            async def route_request(route: Any) -> None:
                resource_type = route.request.resource_type
                if resource_type in {"image", "media", "font", "stylesheet"}:
                    await route.abort()
                    return
                await route.continue_()

            await context.route("**/*", route_request)
            page = await context.new_page()
            await page.goto(url, wait_until="domcontentloaded", timeout=45_000)
            await page.wait_for_timeout(2_000)
            return await page.content(), page.url
        finally:
            await browser.close()


def extract_reddit(source_url: str, no_browser: bool = False) -> dict[str, Any]:
    result = empty_result("reddit", source_url)
    session = requests.Session()
    session.trust_env = False
    resolved_url, notes = resolve_reddit_url(session, source_url)
    result["notes"].extend(notes)
    post_id = reddit_post_id(resolved_url) or reddit_post_id(source_url)
    if not post_id:
        result["status"] = "unavailable"
        result["reason"] = "reddit_post_id_missing"
        result["notes"].append("Không parse được Reddit post id.")
        return result

    old_url = old_reddit_url(resolved_url, post_id)
    try:
        response = session.get(old_url, headers=reddit_headers(), timeout=30)
        if response.status_code == 200:
            parsed = parse_old_reddit_html(response.text, post_id)
            if parsed.get("stats") or parsed.get("caption"):
                result.update(parsed)
                result["status"] = "ok"
                result["notes"].append("reddit_old_html")
                if result.get("stats", {}).get("score") is not None:
                    result["notes"].append("reddit_public_html_exposes_score_not_exact_upvotes")
                return result
            result["notes"].append("reddit_old_html_parse_empty")
        else:
            result["notes"].append(f"reddit_old_html_http_{response.status_code}")
    except requests.RequestException as exc:
        result["notes"].append(f"reddit_old_html_failed: {type(exc).__name__}: {exc}")

    if not no_browser:
        try:
            html_text, browser_url = asyncio.run(reddit_browser_html(old_url))
            parsed = parse_old_reddit_html(html_text, post_id)
            if parsed.get("stats") or parsed.get("caption"):
                if not parsed.get("resolved_url"):
                    parsed["resolved_url"] = browser_url
                result.update(parsed)
                result["status"] = "ok"
                result["notes"].append("reddit_old_browser")
                if result.get("stats", {}).get("score") is not None:
                    result["notes"].append("reddit_public_html_exposes_score_not_exact_upvotes")
                return result
            result["notes"].append("reddit_old_browser_parse_empty")
        except BrowserUnavailable as exc:
            result["notes"].append(str(exc))
        except Exception as exc:
            result["notes"].append(f"reddit_old_browser_failed: {type(exc).__name__}: {exc}")
    else:
        result["notes"].append("reddit_browser_disabled")

    pullpush, pullpush_notes = fetch_pullpush_submission(session, post_id)
    result["notes"].extend(pullpush_notes)
    if pullpush.get("stats") or pullpush.get("caption"):
        result.update(pullpush)
        result["status"] = "ok"
        return result

    rss, rss_notes = fetch_reddit_rss(session, resolved_url, post_id)
    result["notes"].extend(rss_notes)
    if rss.get("stats") or rss.get("caption"):
        result.update(rss)
        result["status"] = "ok"
        return result

    result["status"] = "blocked"
    result["reason"] = "reddit_public_surfaces_blocked_or_empty"
    return result


def _instagram_best_image(media: dict[str, Any]) -> str | None:
    candidates: list[tuple[int, str]] = []
    versions = media.get("image_versions2")
    if isinstance(versions, dict):
        for item in versions.get("candidates") or []:
            if not isinstance(item, dict) or not isinstance(item.get("url"), str):
                continue
            area = int(item.get("width") or 0) * int(item.get("height") or 0)
            candidates.append((area, item["url"]))
    for key in ("display_uri", "display_url", "display_src", "thumbnail_url"):
        value = media.get(key)
        if isinstance(value, str):
            candidates.append((0, value))
    return max(candidates, key=lambda item: item[0])[1] if candidates else None


def extract_instagram_media_json(scripts: list[str], shortcode: str) -> dict[str, Any]:
    """Chỉ lấy media object khớp shortcode từ Instagram Relay payload."""
    matches: list[dict[str, Any]] = []

    def visit(value: Any) -> None:
        if isinstance(value, dict):
            if value.get("code") == shortcode or value.get("shortcode") == shortcode:
                gated = value.get("if_not_gated_logged_out")
                if isinstance(gated, dict):
                    matches.append(gated)
                matches.append(value)
            for item in value.values():
                visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    for script in scripts:
        if shortcode not in script:
            continue
        try:
            visit(json.loads(script))
        except (json.JSONDecodeError, TypeError, RecursionError):
            continue

    def score(media: dict[str, Any]) -> int:
        caption = media.get("caption")
        caption_text = caption.get("text") if isinstance(caption, dict) else caption
        return sum(
            (
                20 if isinstance(caption_text, str) and caption_text.strip() else 0,
                10 if media.get("image_versions2") else 0,
                10 if media.get("carousel_media") else 0,
                5 if isinstance(media.get("user"), dict) else 0,
                2 if media.get("media_type") else 0,
            )
        )

    if not matches:
        return {}
    media = max(matches, key=score)
    caption_value = media.get("caption")
    caption = caption_value.get("text") if isinstance(caption_value, dict) else caption_value
    user = media.get("user") if isinstance(media.get("user"), dict) else {}

    image_urls: list[str] = []
    carousel = media.get("carousel_media")
    if isinstance(carousel, list):
        for child in carousel:
            if isinstance(child, dict):
                image_urls.append(_instagram_best_image(child) or "")
    if not image_urls:
        image_urls.append(_instagram_best_image(media) or "")

    media_type = media.get("media_type")
    post_type = {1: "image", 2: "video", 8: "carousel"}.get(media_type)
    if not post_type:
        post_type = "carousel" if len(image_urls) > 1 else "image" if image_urls else None
    stats = {
        key: media[source]
        for key, source in (("likes", "like_count"), ("comments", "comment_count"))
        if media.get(source) is not None
    }
    return {
        "caption": clean_text(caption),
        "author": clean_text(user.get("username")),
        "image_urls": unique_image_urls(image_urls),
        "post_type": post_type,
        "stats": stats,
    }


def extract_threads_post_data(snapshot: dict[str, Any], max_images: int) -> dict[str, Any]:
    """Read the Threads post block selected in the rendered logged-out DOM."""
    threads_post = snapshot.get("threads_post")
    if not isinstance(threads_post, dict):
        threads_post = {}

    current_url = str(snapshot.get("url") or "")
    url_author, _shortcode = threads_url_parts(current_url)
    body_text = clean_text(snapshot.get("body_text")) or ""
    title = clean_text(snapshot.get("title"))
    title_caption = title if title and title.lower() != "threads" else None
    caption = clean_text(threads_post.get("caption")) or title_caption
    author = clean_text(threads_post.get("author")) or clean_text(url_author)

    stats: dict[str, Any] = {}
    views_text = clean_text(threads_post.get("views_text"))
    if views_text:
        stats.update(extract_stats_from_text(views_text))
    if "views" not in stats:
        body_views = extract_stats_from_text(body_text).get("views")
        if body_views is not None:
            stats["views"] = body_views

    action_map = {
        "like": "likes",
        "comment": "replies",
        "reply": "replies",
        "repost": "reposts",
        "quote": "quotes",
    }
    actions = threads_post.get("actions")
    if isinstance(actions, list):
        for action in actions:
            if not isinstance(action, dict):
                continue
            label = clean_text(action.get("label"))
            count = clean_text(action.get("text"))
            if not label or not count:
                continue
            stat_name = action_map.get(label.lower())
            if stat_name and stat_name not in stats:
                stats[stat_name] = parse_number(count)

    image_candidates: list[Any] = []
    image_candidates.extend(threads_post.get("image_urls") or [])
    images = [
        url
        for url in unique_image_urls(image_candidates)
        if is_probable_post_image(url)
    ][:max_images]

    has_video = bool(threads_post.get("has_video")) or bool(snapshot.get("has_video"))
    if len(images) > 1:
        post_type = "carousel"
    elif has_video:
        post_type = "video"
    elif images:
        post_type = "image"
    else:
        post_type = None

    return {
        "caption": caption,
        "author": author,
        "timestamp": clean_text(threads_post.get("timestamp")),
        "image_urls": images,
        "stats": stats,
        "post_type": post_type,
        "body_text": body_text,
        "current_url": snapshot.get("url"),
        "page_title": snapshot.get("title"),
        "has_real_media": any(is_real_meta_post_image(url) for url in images),
        "only_static_images": False,
        "has_junk_caption": False,
    }


def is_probable_post_image(url: str) -> bool:
    if not re.match(r"^https?://", url, re.I):
        return False
    lowered = url.lower()
    return not any(
        marker in lowered
        for marker in (
            "emoji",
            "static.xx.fbcdn.net",
            "favicon",
            "sprite",
            "profile_pic",
            "t51.2885-19",
            "s150x150",
            "rsrc.php",
        )
    )


def is_real_meta_post_image(url: str) -> bool:
    """Identify actual Meta post media, excluding embed UI/static assets."""
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.lower()
    return (
        (host.endswith(".fbcdn.net") or host.endswith(".cdninstagram.com"))
        and "/v/t" in path
        and is_probable_post_image(url)
    )


def is_static_meta_asset(url: str) -> bool:
    lowered = url.lower()
    return "rsrc.php" in lowered or "static.xx.fbcdn.net" in lowered


def is_junk_content(value: str | None) -> bool:
    lowered = (clean_text(value) or "").lower()
    return bool(lowered and any(marker in lowered for marker in JUNK_CONTENT_MARKERS))


def embed_url(source_url: str, platform: str) -> str:
    """Return the documented anonymous embed surface for a public post."""
    if platform == "instagram":
        match = re.search(r"/(p|reel|tv)/([^/?#]+)", urlparse(source_url).path, re.I)
        if not match:
            raise ValueError("URL Instagram không chứa shortcode post/reel/tv hợp lệ")
        kind, shortcode = match.groups()
        return f"https://www.instagram.com/{kind.lower()}/{shortcode}/embed/captioned/"
    if platform == "facebook":
        path = urlparse(source_url).path.lower()
        if any(marker in path for marker in ("/reel/", "/watch/", "/videos/", "/video/")):
            return (
                "https://www.facebook.com/plugins/video.php?href="
                + quote(source_url, safe="")
                + "&show_text=true&width=500"
            )
        return "https://www.facebook.com/plugins/post.php?href=" + quote(source_url, safe="")
    return source_url


def is_platform_cdn_image(url: str, content_type: str, platform: str) -> bool:
    """Keep post-sized image responses from Meta CDNs, excluding static UI assets."""
    if not content_type.lower().startswith("image/"):
        return False
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.lower()
    is_meta_cdn = host.endswith(".fbcdn.net") or host.endswith(".cdninstagram.com")
    if not is_meta_cdn or host == "static.xx.fbcdn.net":
        return False
    if platform == "instagram":
        return ("/v/t51" in path or "/t51" in path) and is_probable_post_image(url)
    if platform == "threads":
        return ("/v/t" in path or "/t" in path) and is_probable_post_image(url)
    return ("/v/t" in path or "/t" in path) and is_probable_post_image(url)


def clean_platform_caption(platform: str, value: str | None) -> tuple[str | None, str | None]:
    value = clean_text(value)
    if not value or is_junk_content(value):
        return None, None
    author = None
    if platform == "instagram":
        author_match = re.search(r"-\s+(@?[\w.]+)\s+on\s+[^:]+:", value, re.I)
        if author_match:
            author = author_match.group(1).lstrip("@")
        quoted = re.search(r":\s*[\"“](.*?)[\"”]\s*\.?$", value, re.S)
        if quoted:
            return clean_text(quoted.group(1)), author
    return value, author


def looks_like_caption(value: str | None) -> bool:
    """Reject common embed chrome/author labels without assuming caption language."""
    text = clean_text(value)
    if not text or is_junk_content(text):
        return False
    lowered = text.lower()
    if lowered in {
        "instagram",
        "facebook",
        "view profile",
        "xem trang cá nhân",
        "follow",
        "theo dõi",
        "more",
        "see more",
    }:
        return False
    # A lone handle/name is usually the author node selected beside a caption.
    if len(text) <= 80 and re.fullmatch(r"@?[\w.]+", text, re.UNICODE):
        return False
    return True


def data_from_snapshot(platform: str, snapshot: dict[str, Any], max_images: int) -> dict[str, Any]:
    metas = snapshot.get("metas") or []
    scripts = snapshot.get("json_scripts") or []
    profile_context = snapshot.get("profile_context") or {}
    if platform == "threads":
        return extract_threads_post_data(snapshot, max_images)

    shortcode = snapshot.get("instagram_shortcode")
    if platform == "instagram" and isinstance(shortcode, str):
        media = extract_instagram_media_json(scripts, shortcode)
        if media:
            media["image_urls"] = list(media.get("image_urls") or [])[:max_images]
            media.update(
                {
                    "body_text": clean_text(snapshot.get("body_text")) or "",
                    "current_url": snapshot.get("url"),
                    "page_title": snapshot.get("title"),
                    "has_real_media": any(
                        is_real_meta_post_image(url) for url in media["image_urls"]
                    ),
                    "only_static_images": False,
                    "has_junk_caption": False,
                    "profile_context": profile_context,
                    "resolved_post_url": snapshot.get("resolved_post_url"),
                }
            )
            return media

    if platform == "instagram" and profile_context:
        representative = profile_context.get("representative_image")
        name = clean_text(profile_context.get("name"))
        biography = clean_text(profile_context.get("biography"))
        return {
            "caption": " — ".join(value for value in (name, biography) if value) or None,
            "author": clean_text(profile_context.get("username")),
            "image_urls": [representative] if isinstance(representative, str) else [],
            "stats": profile_context.get("stats") or {},
            "post_type": "profile",
            "body_text": clean_text(snapshot.get("body_text")) or "",
            "current_url": snapshot.get("url"),
            "page_title": snapshot.get("title"),
            "has_real_media": (
                isinstance(representative, str) and is_real_meta_post_image(representative)
            ),
            "only_static_images": False,
            "has_junk_caption": False,
            "profile_context": profile_context,
        }

    json_data = parse_json_scripts(scripts)

    image_candidates: list[Any] = []
    image_candidates.extend(snapshot.get("network_images") or [])
    image_candidates.extend(meta_values(metas, "og:image", "og:image:url", "twitter:image"))
    image_candidates.extend(json_data["images"])
    for image in snapshot.get("images") or []:
        if not isinstance(image, dict):
            continue
        rendered_size = max(image.get("width") or 0, image.get("height") or 0)
        width = image.get("naturalWidth") or image.get("width") or 0
        height = image.get("naturalHeight") or image.get("height") or 0
        natural_size = max(width, height)
        alt = str(image.get("alt") or "").lower()
        large_enough = rendered_size >= 180 or (rendered_size >= 100 and natural_size >= 500)
        if large_enough and not any(word in alt for word in ("profile picture", "avatar")):
            image_candidates.append(image.get("src"))
    raw_image_urls = unique_image_urls(
        [
            image.get("src") if isinstance(image, dict) else image
            for image in (snapshot.get("images") or [])
        ]
        + list(snapshot.get("network_images") or [])
    )
    images = [url for url in unique_image_urls(image_candidates) if is_probable_post_image(url)][:max_images]

    caption_candidates: list[str] = []
    meta_captions = meta_values(metas, "og:description", "twitter:description", "description")
    dom_captions = snapshot.get("caption_candidates") or []
    if platform == "instagram":
        caption_candidates.extend(meta_captions)
        caption_candidates.extend(json_data["captions"])
        caption_candidates.extend(dom_captions)
    else:
        caption_candidates.extend(dom_captions)
        caption_candidates.extend(json_data["captions"])
        caption_candidates.extend(meta_captions)
    caption = None
    inferred_author = None
    has_junk_caption = False
    for candidate in caption_candidates:
        if is_junk_content(candidate):
            has_junk_caption = True
        cleaned, candidate_author = clean_platform_caption(platform, candidate)
        if looks_like_caption(cleaned):
            caption = cleaned
            inferred_author = candidate_author
            break

    author_candidates: list[Any] = []
    author_candidates.extend(meta_values(metas, "author", "article:author"))
    author_candidates.extend(json_data["authors"])
    author_candidates.extend(snapshot.get("author_candidates") or [])
    if inferred_author:
        author_candidates.insert(0, inferred_author)
    author = extract_author(platform, author_candidates, snapshot.get("title") or "")
    if is_junk_content(author):
        author = None

    body_text = clean_text(snapshot.get("body_text")) or ""
    stats_text = " ".join(meta_values(metas, "og:description", "description")) + " " + body_text
    stats = extract_stats_from_text(stats_text)
    for name, count in json_data["interactions"]:
        stats.setdefault(name, count)

    has_video = bool(snapshot.get("has_video")) or bool(meta_values(metas, "og:video", "og:video:url"))
    source_url = str(snapshot.get("url") or "").lower()
    if platform == "instagram" and "/reel/" in source_url:
        post_type = "video"
    elif len(images) > 1:
        post_type = "carousel"
    elif has_video:
        post_type = "video"
    elif images:
        post_type = "image"
    else:
        post_type = None

    return {
        "caption": caption,
        "author": author,
        "image_urls": images,
        "stats": stats,
        "post_type": post_type,
        "body_text": body_text,
        "current_url": snapshot.get("url"),
        "page_title": snapshot.get("title"),
        "has_real_media": any(is_real_meta_post_image(url) for url in image_candidates if isinstance(url, str)),
        "only_static_images": bool(raw_image_urls) and all(is_static_meta_asset(url) for url in raw_image_urls),
        "has_junk_caption": has_junk_caption,
    }


def extract_author(platform: str, candidates: list[Any], title: str) -> str | None:
    ignored = {
        "p",
        "reel",
        "reels",
        "explore",
        "accounts",
        "stories",
        "watch",
        "photo",
        "share",
        "groups",
        "facebook",
        "instagram",
        "profile.php",
    }
    for candidate in candidates:
        if not isinstance(candidate, str):
            continue
        text = clean_text(candidate) or ""
        parsed = urlparse(text)
        if parsed.hostname:
            parts = [part for part in parsed.path.split("/") if part]
            text = parts[0] if parts else ""
        elif text.startswith("/"):
            parts = [part for part in text.split("/") if part]
            text = parts[0] if parts else ""
        text = text.strip().lstrip("@").split(" • ", 1)[0]
        if text and text.lower() not in ignored and len(text) <= 100:
            return text
    if platform == "instagram":
        match = re.search(r"@([\w.]+)", title)
        if match:
            return match.group(1)
    if title:
        title = re.split(r"\s*[|•-]\s*(?:Instagram|Facebook)\b", title, maxsplit=1, flags=re.I)[0]
        return clean_text(title)
    return None


def light_fetch(session: requests.Session, url: str, platform: str, max_images: int) -> tuple[dict[str, Any], list[str]]:
    notes: list[str] = []
    try:
        response = session.get(url, headers=REQUEST_HEADERS, allow_redirects=True, timeout=30)
        response.raise_for_status()
    except requests.RequestException as exc:
        notes.append(f"Light OG fetch không khả dụng: {type(exc).__name__}: {exc}")
        return {}, notes

    parser = MetaParser()
    try:
        parser.feed(response.text)
    except Exception as exc:
        notes.append(f"Không parse được HTML fallback: {type(exc).__name__}: {exc}")

    snapshot = {
        "url": response.url,
        "title": clean_text("".join(parser.title_parts)),
        "metas": parser.metas,
        "images": [{"src": src, "naturalWidth": 0, "naturalHeight": 0} for src in parser.images],
        "json_scripts": parser.json_scripts,
        "caption_candidates": [],
        "author_candidates": [],
        "body_text": clean_text(" ".join(parser.text_parts)) or "",
        "has_video": bool(meta_values(parser.metas, "og:video", "og:video:url")),
    }
    data = data_from_snapshot(platform, snapshot, max_images)
    if platform == "facebook":
        plugin_stats = extract_facebook_embed_stats(response.text)
        if plugin_stats:
            data["stats"] = {**(data.get("stats") or {}), **plugin_stats}
            notes.append("Đã parse Facebook plugin counters từ HTML public.")
    return data, notes


async def browser_snapshot(url: str, platform: str, max_images: int) -> dict[str, Any]:
    node_options = os.environ.get("NODE_OPTIONS", "")
    if "--max-old-space-size" not in node_options:
        os.environ["NODE_OPTIONS"] = (node_options + " --max-old-space-size=2048").strip()
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:
        raise BrowserUnavailable("cần cài playwright: python setup.py") from exc

    try:
        async with async_playwright() as playwright:
            launch_args = [
                "--disable-blink-features=AutomationControlled",
                "--disable-background-networking",
                "--disable-component-update",
                "--disable-dev-shm-usage",
                "--disable-extensions",
                "--disable-renderer-backgrounding",
                "--mute-audio",
                "--no-first-run",
                "--js-flags=--max-old-space-size=512",
            ]
            browser = None
            launch_errors: list[Exception] = []
            for launch_options in (
                {"channel": "chrome", "headless": True, "args": launch_args},
                {"headless": True, "args": launch_args},
            ):
                try:
                    browser = await playwright.chromium.launch(**launch_options)
                    break
                except Exception as exc:
                    launch_errors.append(exc)
            if browser is None and os.name == "nt":
                try:
                    browser = await playwright.chromium.launch(headless=False, args=launch_args)
                except Exception as exc:
                    launch_errors.append(exc)
            if browser is None:
                message = " ".join(str(exc).lower() for exc in launch_errors)
                if "executable doesn't exist" in message or "playwright install" in message:
                    raise BrowserUnavailable("cần cài playwright: python setup.py")
                raise launch_errors[-1]

            try:
                context = await browser.new_context(
                    viewport={"width": 1365, "height": 900},
                    user_agent=USER_AGENT,
                    locale="en-US",
                    timezone_id="Asia/Ho_Chi_Minh",
                    color_scheme="light",
                    extra_http_headers={"Accept-Language": "en-US,en;q=0.9,vi;q=0.8"},
                )
                await context.add_init_script(
                    """
                    Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
                    Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en', 'vi']});
                    Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]});
                    window.chrome = window.chrome || {runtime: {}};
                    """
                )
                page = await context.new_page()
                network_images: list[str] = []
                network_json: list[str] = []
                response_tasks: list[asyncio.Task[Any]] = []

                async def route_request(route: Any) -> None:
                    request = route.request
                    resource_type = request.resource_type
                    path = urlparse(request.url).path.lower()
                    if resource_type in {"media", "font", "stylesheet"} or path.endswith(
                        (".mp4", ".webm", ".m4v", ".mov", ".avi", ".mp3", ".m3u8")
                    ):
                        await route.abort()
                        return
                    await route.continue_()

                await context.route("**/*", route_request)

                async def capture_response(response: Any) -> None:
                    try:
                        content_type = response.headers.get("content-type", "")
                        if is_platform_cdn_image(response.url, content_type, platform):
                            network_images.append(response.url)
                        if (
                            platform == "instagram"
                            and response.request.resource_type in {"xhr", "fetch"}
                            and ("graphql" in response.url or "api/v1" in response.url)
                            and len(network_json) < 4
                        ):
                            body = await response.body()
                            if len(body) <= 1_000_000:
                                network_json.append(body.decode("utf-8", errors="replace"))
                    except Exception:
                        # A detached/failed response must not abort extraction.
                        return

                page.on(
                    "response",
                    lambda response: response_tasks.append(
                        asyncio.create_task(capture_response(response))
                    ),
                )

                async def settle_page() -> None:
                    media_selector = (
                        "img, video, [style*='background-image'], [class*='EmbedFrame'], "
                        "[class*='Media']"
                    )
                    try:
                        await page.wait_for_selector(media_selector, state="attached", timeout=10_000)
                    except Exception:
                        pass
                    await page.wait_for_timeout(1_500)
                    try:
                        await page.mouse.wheel(0, 420)
                    except Exception:
                        pass
                    await page.wait_for_timeout(900)
                    if platform == "instagram":
                        await page.evaluate(
                            """() => {
                                for (const dialog of document.querySelectorAll('[role="dialog"]')) {
                                    dialog.remove();
                                }
                                document.documentElement.style.overflow = 'auto';
                                if (document.body) document.body.style.overflow = 'auto';
                            }"""
                        )

                await page.goto(url, wait_until="domcontentloaded", timeout=45_000)
                await settle_page()

                profile_context: dict[str, Any] = {}
                resolved_post_url = None
                if platform == "instagram" and instagram_shortcode(url) is None:
                    profile_context = await page.evaluate(
                        r"""() => {
                            const path = location.pathname.split('/').filter(Boolean);
                            const username = path[0] || '';
                            const title = document.title || '';
                            const titleMatch = title.match(/^(.*?)\s*\(@[^)]+\)/);
                            const post = document.querySelector('a[href*="/p/"], a[href*="/reel/"]');
                            const image = post && post.querySelector('img');
                            const body = (document.body && document.body.innerText || '');
                            const lines = body.split('\n').map(x => x.trim()).filter(Boolean);
                            const usernameAt = lines.indexOf(username);
                            const name = titleMatch ? titleMatch[1].trim() : (lines[usernameAt + 1] || '');
                            const stats = {};
                            for (const line of lines.slice(usernameAt + 1, usernameAt + 8)) {
                                const match = line.match(/^([\d,.]+[KMB]?)\s+(posts|followers|following)$/i);
                                if (match) stats[match[2].toLowerCase()] = match[1];
                            }
                            return {
                                username, name, stats,
                                latest_post_url: post ? post.href : null,
                                representative_image: image ? (image.currentSrc || image.src) : null,
                                representative_alt: image ? image.alt : null
                            };
                        }"""
                    )
                    resolved_post_url = profile_context.get("latest_post_url")
                    if isinstance(resolved_post_url, str):
                        await page.goto(resolved_post_url, wait_until="domcontentloaded", timeout=45_000)
                        await settle_page()

                if response_tasks:
                    await asyncio.gather(*response_tasks, return_exceptions=True)

                snapshots = [await evaluate_page(page, platform)]
                snapshots[0]["json_scripts"].extend(network_json)
                snapshots[0]["profile_context"] = profile_context
                snapshots[0]["resolved_post_url"] = resolved_post_url
                snapshots[0]["instagram_shortcode"] = instagram_shortcode(resolved_post_url or url)
                carousel_selector = None
                if platform == "instagram":
                    carousel_selector = (
                        'button[aria-label="Next"], button[aria-label="Tiếp"], '
                        'button[aria-label*="Next"], [role="button"][aria-label*="Next"], '
                        '[class*="NavigationArrow"][class*="next" i]'
                    )
                elif platform == "facebook":
                    carousel_selector = (
                        '[aria-label="Next photo"], [aria-label="Next Photo"], '
                        '[aria-label="Ảnh tiếp theo"]'
                    )
                if carousel_selector and max_images > 1:
                    for _ in range(max_images - 1):
                        next_button = page.locator(carousel_selector).first
                        try:
                            if not await next_button.is_visible(timeout=500):
                                break
                            await next_button.click(timeout=2_000)
                            await page.wait_for_timeout(500)
                            snapshots.append(await evaluate_page(page, platform))
                        except Exception:
                            break

                merged = snapshots[0]
                for current in snapshots[1:]:
                    merged["images"].extend(current.get("images") or [])
                    merged["caption_candidates"].extend(current.get("caption_candidates") or [])
                    merged["author_candidates"].extend(current.get("author_candidates") or [])
                merged["network_images"] = unique_image_urls(network_images, max_images)
                return merged
            finally:
                await browser.close()
    except BrowserUnavailable:
        raise


async def evaluate_page(page: Any, platform: str) -> dict[str, Any]:
    """Read rendered public embed DOM; CDN responses are captured separately."""
    return await page.evaluate(
        r"""(platform) => {
            const text = (el) => (el && el.textContent || '').trim();
            const metas = Array.from(document.querySelectorAll('meta')).map((el) => ({
                property: el.getAttribute('property') || '',
                name: el.getAttribute('name') || '',
                content: el.getAttribute('content') || ''
            }));
            const scopedImages = Array.from(document.querySelectorAll(
                platform === 'instagram' ? 'article img' : '[role="main"] img'
            ));
            const imageNodes = scopedImages.length ? scopedImages : Array.from(document.images);
            const images = imageNodes.map((el) => ({
                src: el.currentSrc || el.src || '',
                alt: el.alt || '',
                width: el.width || 0,
                height: el.height || 0,
                naturalWidth: el.naturalWidth || 0,
                naturalHeight: el.naturalHeight || 0
            }));
            for (const el of document.querySelectorAll('*')) {
                const background = getComputedStyle(el).backgroundImage || '';
                const match = background.match(/url\(["']?(https?:\/\/[^"')]+)["']?\)/i);
                if (match) {
                    images.push({src: match[1], alt: '', width: el.clientWidth || 0,
                        height: el.clientHeight || 0, naturalWidth: 0, naturalHeight: 0});
                }
            }
            const scriptSelector = [
                'script[type="application/ld+json"]',
                'script[type="application/json"]',
                'script#__NEXT_DATA__',
                'script[data-sjs]'
            ].join(', ');
            const scriptNodes = Array.from(document.querySelectorAll(scriptSelector));
            let scriptBytes = 0;
            const json_scripts = [];
            for (const el of scriptNodes) {
                const value = el.textContent || '';
                if (!value || scriptBytes + value.length > 1000000) continue;
                scriptBytes += value.length;
                json_scripts.push(value);
            }
            const captionSelectors = platform === 'instagram'
                ? ['.CaptionComments', '.CaptionText',
                   '[data-testid="post-comment-root"] span[dir="auto"]',
                   '[data-testid*="caption" i]', '[class*="Caption"] blockquote',
                   'blockquote', '.Caption', 'article h1',
                   'article span[dir="auto"]', 'article div[dir="auto"]']
                : ['[data-ad-preview="message"]', '[data-ad-comet-preview="message"]',
                   '[role="main"] div[dir="auto"]'];
            const caption_candidates = [];
            for (const selector of captionSelectors) {
                for (const el of document.querySelectorAll(selector)) {
                    const value = text(el);
                    if (value && value.length <= 20000) caption_candidates.push(value);
                }
            }
            const authorSelectors = platform === 'instagram'
                ? ['a.Username', '[class*="Username"] a[href]',
                   'article header a[href]', 'main article a[href]']
                : ['[role="main"] h2 a[href]', '[role="main"] h3 a[href]',
                   'meta[property="article:author"]'];
            const author_candidates = [];
            for (const selector of authorSelectors) {
                for (const el of document.querySelectorAll(selector)) {
                    const value = platform === 'facebook'
                        ? (text(el) || el.getAttribute('content') || el.getAttribute('href'))
                        : (el.getAttribute('content') || el.getAttribute('href') || text(el));
                    if (value) author_candidates.push(value);
                }
            }
            let threads_post = null;
            if (platform === 'threads') {
                const clean = (value) => (value || '').replace(/\s+/g, ' ').trim();
                const targetPath = location.pathname.replace(/\/$/, '');
                const pathParts = targetPath.split('/').filter(Boolean);
                const urlAuthor = (pathParts[0] || '').replace(/^@/, '');
                const titleText = clean(document.title || '');
                const actionLabels = new Set(['Like', 'Comment', 'Reply', 'Repost', 'Quote']);
                const targetLinks = Array.from(document.querySelectorAll('a[href]')).filter((el) => {
                    try {
                        return new URL(el.href).pathname.replace(/\/$/, '') === targetPath;
                    } catch {
                        return false;
                    }
                });
                const timePattern = /^(?:\d{1,2}\/\d{1,2}\/\d{2,4}|\d+[smhdw]|now|yesterday|today|[A-Z][a-z]{2}\s+\d{1,2})$/i;
                const timestampLink = targetLinks.find((el) => timePattern.test(clean(el.innerText)));
                const permalink = timestampLink || targetLinks.find((el) => /views?/i.test(clean(el.innerText))) || targetLinks[0] || null;
                let block = null;
                if (permalink) {
                    const candidates = [];
                    let node = permalink;
                    for (let depth = 0; node && depth < 12; depth += 1, node = node.parentElement) {
                        const labels = Array.from(node.querySelectorAll('svg[aria-label]'))
                            .map((svg) => svg.getAttribute('aria-label') || '');
                        if (!labels.some((label) => actionLabels.has(label))) continue;
                        const blockText = clean(node.innerText);
                        const hasTitle = !titleText || titleText === 'Threads'
                            || blockText.includes(titleText.slice(0, Math.min(80, titleText.length)));
                        const hasAuthor = !urlAuthor || blockText.toLowerCase().includes(urlAuthor.toLowerCase());
                        if (!hasTitle && !hasAuthor) continue;
                        const rect = node.getBoundingClientRect();
                        candidates.push({node, area: Math.max(1, rect.width) * Math.max(1, rect.height), depth});
                    }
                    candidates.sort((a, b) => a.area - b.area || a.depth - b.depth);
                    block = candidates.length ? candidates[0].node : null;
                }
                const root = block || document.querySelector('main') || document.body;
                const actions = [];
                for (const el of root.querySelectorAll('[role="button"]')) {
                    const label = Array.from(el.querySelectorAll('svg[aria-label]'))
                        .map((svg) => svg.getAttribute('aria-label') || '')
                        .find((value) => actionLabels.has(value));
                    if (!label) continue;
                    actions.push({label, text: clean(el.innerText)});
                }
                const images = [];
                for (const el of root.querySelectorAll('img')) {
                    const rect = el.getBoundingClientRect();
                    const width = el.naturalWidth || rect.width || 0;
                    const height = el.naturalHeight || rect.height || 0;
                    const rendered = Math.max(rect.width || 0, rect.height || 0);
                    const natural = Math.max(width, height);
                    const alt = (el.alt || '').toLowerCase();
                    if ((rendered >= 180 || natural >= 500) && !alt.includes('profile picture')) {
                        images.push(el.currentSrc || el.src || '');
                    }
                }
                const viewsText = targetLinks.map((el) => clean(el.innerText)).find((value) => /views?/i.test(value)) || '';
                threads_post = {
                    author: urlAuthor,
                    caption: titleText && titleText !== 'Threads' ? titleText : '',
                    timestamp: timestampLink ? clean(timestampLink.innerText) : '',
                    views_text: viewsText,
                    actions,
                    image_urls: images,
                    has_video: Boolean(root.querySelector('video'))
                };
            }
            return {
                url: location.href,
                title: document.title || '',
                metas,
                images,
                json_scripts,
                caption_candidates,
                author_candidates,
                body_text: (document.body && document.body.innerText || '').slice(0, 50000),
                has_video: Boolean(document.querySelector('video')),
                threads_post
            };
        }""",
        platform,
    )


def blocked_reason(
    platform: str,
    current_url: str,
    body_text: str,
    has_content: bool,
    page_title: str = "",
    *,
    has_real_media: bool = False,
    only_static_images: bool = False,
    has_junk_caption: bool = False,
    has_real_caption: bool = False,
) -> str | None:
    url = current_url.lower()
    text = f"{page_title}\n{body_text}".lower()
    if any(marker in url for marker in LOGIN_URL_MARKERS):
        return "login_required"
    if any(marker in text for marker in CAPTCHA_MARKERS):
        return "captcha_required"
    if platform == "instagram" and any(marker in text for marker in PRIVATE_MARKERS):
        return "instagram_private"
    if any(marker in url for marker in ("/consent/", "consent.facebook.com")):
        return "consent_required"
    # An unavailable title/body is authoritative even if the wall contains a
    # generic image or stray text that superficially resembles post content.
    if any(marker in text for marker in UNAVAILABLE_MARKERS):
        return f"{platform}_wall_or_removed"
    if not has_real_media and not has_real_caption and (only_static_images or has_junk_caption):
        return f"{platform}_wall_or_removed"
    if not has_content and any(marker in text for marker in LOGIN_TEXT_MARKERS):
        return "login_required"
    return None


def merge_extracted(primary: dict[str, Any], fallback: dict[str, Any]) -> dict[str, Any]:
    merged = dict(fallback)
    for key in (
        "caption",
        "author",
        "timestamp",
        "post_type",
        "body_text",
        "current_url",
        "page_title",
        "profile_context",
        "resolved_post_url",
    ):
        if primary.get(key):
            merged[key] = primary[key]
    merged["image_urls"] = unique_image_urls(
        list(primary.get("image_urls") or []) + list(fallback.get("image_urls") or [])
    )
    stats = dict(fallback.get("stats") or {})
    stats.update(primary.get("stats") or {})
    merged["stats"] = stats
    return merged


def extract_browser_platform(url: str, platform: str, max_images: int, no_browser: bool) -> dict[str, Any]:
    result = empty_result(platform, url)
    try:
        if platform == "instagram":
            public_browser_url = url
            public_light_url = embed_url(url, platform) if instagram_shortcode(url) else url
        else:
            public_browser_url = public_light_url = embed_url(url, platform)
    except ValueError as exc:
        result["status"] = "unavailable"
        result["notes"].append(str(exc))
        return result

    session = requests.Session()
    session.headers.update(REQUEST_HEADERS)
    session.trust_env = False

    fallback, fallback_notes = light_fetch(session, public_light_url, platform, max_images)
    result["notes"].extend(fallback_notes)
    has_fallback = bool(fallback.get("caption") or fallback.get("image_urls") or fallback.get("stats"))
    fallback_reason = blocked_reason(
        platform,
        str(fallback.get("current_url") or public_light_url),
        str(fallback.get("body_text") or ""),
        has_fallback,
        str(fallback.get("page_title") or ""),
        has_real_media=bool(fallback.get("has_real_media")),
        only_static_images=bool(fallback.get("only_static_images")),
        has_junk_caption=bool(fallback.get("has_junk_caption")),
        has_real_caption=bool(fallback.get("caption")),
    )

    if no_browser:
        extracted = fallback
        if fallback_reason:
            result["status"] = "blocked"
            result["reason"] = fallback_reason
            result["notes"].append(fallback_reason)
            extracted = {}
        elif has_fallback:
            result["status"] = "ok"
            result["notes"].append("Đã dùng light OG fallback vì --no-browser được bật.")
        else:
            result["status"] = "blocked"
            result["reason"] = "browser_disabled"
            result["notes"].append("browser_disabled: IG/FB/Threads cần browser khi OG tags không có dữ liệu.")
    else:
        try:
            snapshot = asyncio.run(browser_snapshot(public_browser_url, platform, max_images))
            browser_data = data_from_snapshot(platform, snapshot, max_images)
            extracted = merge_extracted(browser_data, fallback)
            has_content = bool(extracted.get("caption") or extracted.get("image_urls"))
            reason = blocked_reason(
                platform,
                str(browser_data.get("current_url") or public_browser_url),
                str(browser_data.get("body_text") or ""),
                has_content,
                str(browser_data.get("page_title") or ""),
                has_real_media=bool(browser_data.get("has_real_media")),
                only_static_images=bool(browser_data.get("only_static_images")),
                has_junk_caption=bool(browser_data.get("has_junk_caption")),
                has_real_caption=bool(browser_data.get("caption")),
            )
            if reason:
                result["status"] = "blocked"
                result["reason"] = reason
                result["notes"].append(reason)
                extracted = {}
            elif has_content:
                result["status"] = "ok"
                profile_context = extracted.get("profile_context") or {}
                if profile_context:
                    result["profile"] = profile_context
                if extracted.get("resolved_post_url"):
                    result["notes"].append(
                        "Profile URL đã được resolve sang latest public post: "
                        + str(extracted["resolved_post_url"])
                    )
            else:
                result["status"] = "unavailable"
                result["notes"].append("Không tìm thấy nội dung public sau khi render trang.")
        except BrowserUnavailable as exc:
            message = str(exc)
            print(message, file=sys.stderr)
            extracted = fallback
            result["notes"].append(message)
            if fallback_reason:
                result["status"] = "blocked"
                result["reason"] = fallback_reason
                result["notes"].append(fallback_reason)
                extracted = {}
            else:
                result["status"] = "ok" if has_fallback else "blocked"
            if not has_fallback and not fallback_reason:
                result["reason"] = "dependency_missing"
                result["notes"].append("dependency_missing")
        except Exception as exc:
            extracted = fallback
            result["notes"].append(f"Browser extraction thất bại: {type(exc).__name__}: {exc}")
            if fallback_reason:
                result["status"] = "blocked"
                result["reason"] = fallback_reason
                result["notes"].append(fallback_reason)
                extracted = {}
            else:
                result["status"] = "ok" if has_fallback else "unavailable"

    for key in ("post_type", "caption", "author", "timestamp", "image_urls", "stats"):
        result[key] = extracted.get(key) or ([] if key == "image_urls" else {} if key == "stats" else None)
    resolved_candidate = extracted.get("resolved_post_url") or extracted.get("current_url")
    if resolved_candidate:
        candidate_path = urlparse(str(resolved_candidate)).path.lower()
        if "/plugins/" not in candidate_path and "/embed/" not in candidate_path:
            result["resolved_url"] = resolved_candidate
    result["image_urls"] = result["image_urls"][:max_images]
    return result


def extract_tiktok(url: str, max_images: int, no_browser: bool) -> dict[str, Any]:
    result = empty_result("tiktok", url)
    session = tiktok_extract.make_session()
    final_url = url
    try:
        final_url = tiktok_extract.resolve_final_url(session, url)
        item_id = tiktok_extract.extract_item_id(final_url) or tiktok_extract.extract_item_id(url)
        if not item_id:
            result["status"] = "unavailable"
            result["notes"].append("Không xác định được TikTok item ID.")
            return result

        payload: dict[str, Any] = {}
        try:
            embed_html = tiktok_extract.fetch_embed_page(session, item_id)
            payload = tiktok_extract.parse_embed_payload(embed_html)
        except Exception as exc:
            result["notes"].append(f"TikTok embed không khả dụng: {type(exc).__name__}: {exc}")

        stats = payload.get("stats") or {}
        if not no_browser and (not payload or stats.get("playCount") is None):
            try:
                browser_payload, attempts = asyncio.run(tiktok_extract.fetch_browser_payload(item_id, final_url))
                if browser_payload:
                    payload = tiktok_extract.merge_payload(payload, browser_payload)
                elif attempts:
                    missing = any("Playwright not available" in str(item.get("error")) for item in attempts)
                    if missing:
                        result["notes"].append("cần cài playwright: python setup.py")
            except Exception as exc:
                result["notes"].append(
                    f"TikTok browser fallback không khả dụng: {type(exc).__name__}: {exc}"
                )

        author_data = payload.get("author") or {}
        author = (
            author_data.get("uniqueId") or author_data.get("nickName")
            if isinstance(author_data, dict)
            else None
        )
        image_urls = unique_strings(list(payload.get("image_urls") or []), max_images)
        result.update(
            {
                "post_type": "carousel" if payload.get("post_type") == "photo" else payload.get("post_type"),
                "caption": payload.get("caption"),
                "author": author,
                "resolved_url": final_url,
                "image_urls": image_urls,
                "stats": {key: value for key, value in (payload.get("stats") or {}).items() if value is not None},
            }
        )
        blocked_marker = payload.get("browser_blocked_marker")
        if blocked_marker and not (result["caption"] or result["image_urls"]):
            result["status"] = "blocked"
            result["notes"].append(str(blocked_marker))
        elif payload:
            result["status"] = "ok"
        else:
            result["status"] = "unavailable"
            result["notes"].append("Không lấy được public TikTok embed metadata.")
    except requests.RequestException as exc:
        result["status"] = "unavailable"
        result["notes"].append(f"TikTok request thất bại: {type(exc).__name__}: {exc}")
    except Exception as exc:
        result["status"] = "unavailable"
        result["notes"].append(f"TikTok extraction thất bại: {type(exc).__name__}: {exc}")
    return result


def choose_extension(response: requests.Response, url: str) -> str:
    content_type = response.headers.get("content-type", "").split(";", 1)[0].lower()
    extension = mimetypes.guess_extension(content_type) if content_type.startswith("image/") else None
    if extension == ".jpe":
        extension = ".jpg"
    if not extension:
        suffix = Path(urlparse(url).path).suffix.lower()
        extension = suffix if suffix in {".jpg", ".jpeg", ".png", ".webp", ".gif"} else ".jpg"
    return extension


def download_images(result: dict[str, Any], out_dir: Path, max_images: int) -> None:
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        result["notes"].append(f"Không tạo được download dir: {type(exc).__name__}: {exc}")
        return
    session = requests.Session()
    session.headers.update({**REQUEST_HEADERS, "Referer": result["source_url"]})
    session.trust_env = False
    downloaded: list[str] = []
    for index, url in enumerate(result.get("image_urls", [])[:max_images], 1):
        try:
            response = session.get(url, timeout=60)
            response.raise_for_status()
            content_type = response.headers.get("content-type", "")
            if content_type and not content_type.lower().startswith("image/"):
                raise RuntimeError(f"content-type không phải image: {content_type}")
            extension = choose_extension(response, url)
            path = out_dir / f"{result['platform']}_{index:02d}{extension}"
            path.write_bytes(response.content)
            downloaded.append(str(path.resolve()))
        except Exception as exc:
            result["notes"].append(f"Không tải được image {index}: {type(exc).__name__}: {exc}")
    result["downloaded_images"] = downloaded


def extract_url(source_url: str, max_images: int = 10, no_browser: bool = False) -> dict[str, Any]:
    source_url = normalize_url(source_url)
    platform = detect_platform(source_url)
    try:
        if platform is None:
            result = empty_result(None, source_url)
            result["status"] = "unavailable"
            result["reason"] = "unsupported_platform"
            result["notes"].append(
                "unsupported_platform: chỉ hỗ trợ TikTok, Instagram, Facebook, Threads, YouTube và Reddit."
            )
        elif platform == "tiktok":
            result = extract_tiktok(source_url, max_images, no_browser)
        elif platform == "youtube":
            result = extract_youtube(source_url)
        elif platform == "reddit":
            result = extract_reddit(source_url, no_browser=no_browser)
        else:
            result = extract_browser_platform(source_url, platform, max_images, no_browser)
    except Exception as exc:
        result = empty_result(platform, source_url)
        result["status"] = "unavailable"
        result["notes"].append(f"Extraction thất bại: {type(exc).__name__}: {exc}")
    return apply_unified_schema(result)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Trích xuất public post TikTok/Instagram/Facebook/Threads/YouTube/Reddit thành JSON thống nhất."
    )
    parser.add_argument("url", help="Public post URL")
    parser.add_argument("--download-dir", type=Path, help="Thư mục lưu ảnh để Claude đọc bằng vision")
    parser.add_argument("--max-images", type=int, default=10, help="Số ảnh tối đa (mặc định: 10)")
    parser.add_argument("--no-browser", action="store_true", help="Không dùng Playwright browser fallback")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Xuất JSON machine-readable (JSON vốn là format mặc định; flag dùng cho compatibility)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.max_images < 1:
        parser.error("--max-images phải >= 1")

    source_url = normalize_url(args.url)
    result = extract_url(source_url, max_images=args.max_images, no_browser=args.no_browser)

    if args.download_dir and result.get("image_urls"):
        download_images(result, args.download_dir, args.max_images)

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
