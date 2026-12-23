#!/usr/bin/env python3
"""Collect public Burmese user voice for Myanmar Japanese-learning research.

Outputs:
  Raw Data/Social Data/research_voice/myanmar/mm_play_reviews.csv
  Raw Data/Social Data/research_voice/myanmar/mm_youtube_comments.csv
  Raw Data/Social Data/research_voice/myanmar/mm_tiktok.csv
  Raw Data/Social Data/research_voice/myanmar/mm_channels_found.csv
  Raw Data/Social Data/research_voice/myanmar/MANIFEST.md

Dependencies:
  python -m pip install google-play-scraper yt-dlp deep-translator myanmartools langdetect beautifulsoup4
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import time
import unicodedata
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from deep_translator import GoogleTranslator
from google_play_scraper import Sort, app, reviews, search

try:
    from myanmartools import ZawgyiDetector
except ImportError:  # pragma: no cover
    ZawgyiDetector = None

try:
    import yt_dlp
except ImportError:  # pragma: no cover
    yt_dlp = None


if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


REPO_ROOT = Path(__file__).resolve().parents[3]  # scripts/archive/<domain>/ -> gốc repo
DEFAULT_OUTPUT_DIR = (
    REPO_ROOT / "Raw Data" / "Social Data" / "research_voice" / "myanmar"
)
MYANMAR_RE = re.compile(r"[\u1000-\u109F\uAA60-\uAA7F\uA9E0-\uA9FF]")

PLAY_COLUMNS = [
    "app_name",
    "package",
    "rating",
    "review_text_my",
    "review_text_en",
    "date",
    "source_url",
    "thumbs_up",
]
YOUTUBE_COLUMNS = [
    "channel",
    "video_title",
    "video_url",
    "comment_my",
    "comment_en",
    "likes",
    "date",
]
TIKTOK_COLUMNS = [
    "creator",
    "handle",
    "followers",
    "caption_my",
    "caption_en",
    "comment_my",
    "comment_en",
    "url",
]
CHANNEL_COLUMNS = ["platform", "name", "url", "size", "note"]

PLAY_SEED_PACKAGES = [
    ("Migii JLPT", "com.eup.mytest"),
    ("Mazii", "com.mazii.dictionary"),
    ("Todaii Japanese", "mobi.eup.jpnews"),
    ("renshuu", "com.renshuu.renshuu_org"),
    ("Takoboto", "jp.takoboto"),
    ("Duolingo", "com.duolingo"),
    (
        "Myanmar Japanese Dictionary",
        "com.pasawahanappmaker.myanmar.burmese.japanese.dictionary.translator",
    ),
    ("JLPT Vocab Myanmar", "com.atwappdev.jlptvocabmm"),
    ("ဂျပန်စာ N5 (စာကြည့်တိုက်)", "com.sarkyitite.jpn5"),
    ("ဂျပန်စာ N4 (စာကြည့်တိုက်)", "com.sarkyitite.jpn4"),
    ("ဂျပန်စာ N3 (စာကြည့်တိုက်)", "com.sarkyitite.jpn3"),
    ("ဂျပန်စာ N2 (စာကြည့်တိုက်)", "com.sarkyitite.jpn2"),
    ("ဂျပန်စာဝေါဟာရ", "com.njaistudio.japanese_kotoba"),
    ("JLPT Practice Myanmar", "com.njaistudio.jlptpractice"),
    ("JLPT Kanji Myanmar", "com.njaistudio.jp_kanji_game"),
]
PLAY_DISCOVERY_QUERIES = [
    "Myanmar Japanese Dictionary",
    "JLPT Myanmar",
    "ဂျပန်စာ",
    "ဂျပန်စာသင်",
    "Mazii Japanese dictionary",
    "Todai Japanese",
    "Renshuu Japanese",
    "Takoboto",
    "Duolingo",
]
YOUTUBE_QUERIES = [
    "ဂျပန်စာ",
    "ဂျပန်စာသင်",
    "JLPT N5 မြန်မာ",
    "ဂျပန်နိုင်ငံ အလုပ်",
]
TIKTOK_HANDLES = [
    "yangon_jls",
    "tenpos.myanmar.jp",
    "yumeyukijls",
    "mtlhikari",
    "tjls279",
]
TIKTOK_VIDEO_SEEDS = [
    "https://www.tiktok.com/@yangon_jls/video/7670192901883792648",
    "https://www.tiktok.com/@yangon_jls/video/7669815925385858322",
    "https://www.tiktok.com/@yangon_jls/video/7669421537119833351",
    "https://vt.tiktok.com/ZSyHsULpo/",
]
FACEBOOK_PUBLIC_DISCOVERY = [
    (
        "ဂျပန်နိုင်ငံ အလုပ်အကိုင်သတင်း",
        "https://www.facebook.com/groups/728952288595920/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "ဂျပန်စာသင်ကြမယ် | Myanmar Japan Class",
        "https://www.facebook.com/groups/myanmarjapaneseclass/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "Japan-Myanmar Community ဂျပန် မြန်မာ",
        "https://www.facebook.com/groups/jpmmcom/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "Online Class ဂျပန်စာ",
        "https://www.facebook.com/groups/771727596574146/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "အခြေခံ ဂျပန်စာ",
        "https://www.facebook.com/groups/821069258514610/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "ဂျပန်စာ လေ့လာကြမယ်",
        "https://www.facebook.com/groups/570724847138083/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "ဂျပန်စာလေ့လာနေသော ဝေမျှမည့်သူငယ်ချင်းများ",
        "https://www.facebook.com/groups/Myan.Buddy.Who.study.and.sharing.Japanese.language/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
    (
        "ဂျပန်စာသင်တန်းကျောင်းများ",
        "https://www.facebook.com/groups/1330088370488635/",
        "Public search result; Facebook page blocks unauthenticated fetch in this environment.",
    ),
]


@dataclass
class SourceStatus:
    source: str
    status: str
    count: int = 0
    details: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def add_detail(self, message: str) -> None:
        self.details.append(message)

    def add_error(self, message: str) -> None:
        self.errors.append(message)


class Translator:
    def __init__(self, enabled: bool, sleep_seconds: float) -> None:
        self.enabled = enabled
        self.sleep_seconds = sleep_seconds
        self.cache: dict[str, str] = {}
        self.errors: list[str] = []
        self._translator = None
        if enabled:
            self._translator = GoogleTranslator(source="myanmar", target="english")

    def translate(self, text: str) -> str:
        cleaned = text.strip()
        if not cleaned or not self.enabled:
            return ""
        if cleaned in self.cache:
            return self.cache[cleaned]
        try:
            if self.sleep_seconds:
                time.sleep(self.sleep_seconds)
            translated = self._translator.translate(cleaned) if self._translator else ""
            translated = normalize_text(translated or "")
            self.cache[cleaned] = translated
            return translated
        except Exception as exc:  # noqa: BLE001 - preserve exact translator errors
            message = f"{type(exc).__name__}: {exc}"
            self.errors.append(message)
            self.cache[cleaned] = ""
            return ""


class YtdlpLogger:
    def __init__(self, warnings: list[str]) -> None:
        self.warnings = warnings

    def debug(self, msg: str) -> None:
        return

    def warning(self, msg: str) -> None:
        self.warnings.append(msg)

    def error(self, msg: str) -> None:
        self.warnings.append(msg)


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    text = str(value).replace("\r\n", "\n").replace("\r", "\n").strip()
    return unicodedata.normalize("NFC", text)


def has_myanmar(text: str) -> bool:
    return bool(MYANMAR_RE.search(text or ""))


def iso_date(value: Any) -> str:
    if isinstance(value, datetime):
        return value.date().isoformat()
    if value in (None, ""):
        return ""
    return str(value)


def iso_from_timestamp(value: Any) -> str:
    if value in (None, ""):
        return ""
    try:
        return datetime.fromtimestamp(float(value), tz=timezone.utc).date().isoformat()
    except (ValueError, TypeError, OSError):
        return ""


def write_csv(path: Path, columns: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in columns})


def play_source_url(package: str) -> str:
    return f"https://play.google.com/store/apps/details?id={package}&hl=my&gl=MM"


def is_japanese_relevant_app(title: str, package: str, seed_packages: set[str]) -> bool:
    if package in seed_packages:
        return True
    text = f"{title} {package}".lower()
    markers = (
        "japanese",
        "jlpt",
        "kanji",
        "hiragana",
        "katakana",
        "nihongo",
        "todai",
        "mazii",
        "takoboto",
        "renshuu",
        "duolingo",
        "ဂျပန်",
        "ဂ်ပန္",
        "kotoba",
    )
    return any(marker in text for marker in markers)


def collect_play(
    translator: Translator,
    max_per_app: int,
    page_size: int,
    search_hits: int,
    sleep_seconds: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], SourceStatus, dict[str, Any]]:
    status = SourceStatus("Google Play reviews", "works")
    packages: dict[str, str] = {package: label for label, package in PLAY_SEED_PACKAGES}
    seed_package_ids = set(packages)
    discovery_errors: list[str] = []

    for query in PLAY_DISCOVERY_QUERIES:
        try:
            results = search(query, lang="my", country="mm", n_hits=search_hits)
            for item in results:
                package = item.get("appId")
                title = normalize_text(item.get("title"))
                if package and title and is_japanese_relevant_app(title, package, seed_package_ids):
                    packages.setdefault(package, title)
            status.add_detail(f"search query={query!r}: {len(results)} result(s)")
        except Exception as exc:  # noqa: BLE001
            message = f"search query={query!r}: {type(exc).__name__}: {exc}"
            discovery_errors.append(message)
            status.add_error(message)

    rows: list[dict[str, Any]] = []
    channels: list[dict[str, Any]] = []
    per_app_stats: list[dict[str, Any]] = []

    for package, fallback_title in sorted(packages.items()):
        app_name = fallback_title
        app_reviews_declared = ""
        app_error = ""
        raw_count = 0
        kept_count = 0
        try:
            meta = app(package, lang="my", country="mm")
            app_name = normalize_text(meta.get("title")) or fallback_title
            app_reviews_declared = meta.get("reviews") or ""
            channels.append(
                {
                    "platform": "google_play",
                    "name": app_name,
                    "url": play_source_url(package),
                    "size": app_reviews_declared,
                    "note": f"package={package}; score={meta.get('score') or ''}",
                }
            )
        except Exception as exc:  # noqa: BLE001
            app_error = f"app metadata {package}: {type(exc).__name__}: {exc}"
            status.add_error(app_error)

        token = None
        pages = 0
        seen_review_ids: set[str] = set()
        try:
            while raw_count < max_per_app:
                count = min(page_size, max_per_app - raw_count)
                batch, token = reviews(
                    package,
                    lang="my",
                    country="mm",
                    sort=Sort.NEWEST,
                    count=count,
                    continuation_token=token,
                )
                pages += 1
                if not batch:
                    break
                raw_count += len(batch)
                for review in batch:
                    review_id = normalize_text(review.get("reviewId"))
                    if review_id and review_id in seen_review_ids:
                        continue
                    if review_id:
                        seen_review_ids.add(review_id)
                    content = normalize_text(review.get("content"))
                    if not has_myanmar(content):
                        continue
                    rows.append(
                        {
                            "app_name": app_name,
                            "package": package,
                            "rating": review.get("score") or "",
                            "review_text_my": content,
                            "review_text_en": translator.translate(content),
                            "date": iso_date(review.get("at")),
                            "source_url": play_source_url(package),
                            "thumbs_up": review.get("thumbsUpCount") or 0,
                        }
                    )
                    kept_count += 1
                if not token:
                    break
                if sleep_seconds:
                    time.sleep(sleep_seconds)
        except Exception as exc:  # noqa: BLE001
            message = f"reviews {package}: {type(exc).__name__}: {exc}"
            status.add_error(message)
            app_error = f"{app_error}; {message}" if app_error else message

        per_app_stats.append(
            {
                "package": package,
                "app_name": app_name,
                "declared_reviews": app_reviews_declared,
                "raw_reviews_fetched": raw_count,
                "myanmar_script_reviews_kept": kept_count,
                "pages": pages,
                "error": app_error,
            }
        )

    status.count = len(rows)
    if not rows:
        status.status = "blocked"
    status.add_detail(f"apps attempted={len(packages)}; Burmese review rows={len(rows)}")
    extra = {"per_app_stats": per_app_stats, "discovery_errors": discovery_errors}
    return rows, channels, status, extra


def search_youtube(query: str, limit: int) -> tuple[list[dict[str, Any]], str]:
    if yt_dlp is None:
        return [], "yt_dlp import failed"
    warnings: list[str] = []
    options = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": True,
        "playlistend": limit,
        "logger": YtdlpLogger(warnings),
    }
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(f"ytsearch{limit}:{query}", download=False)
        return list(info.get("entries") or []), "; ".join(warnings)
    except Exception as exc:  # noqa: BLE001
        return [], f"{type(exc).__name__}: {exc}; warnings={'; '.join(warnings)}"


def fetch_youtube_video(url: str, max_comments: int) -> tuple[dict[str, Any] | None, str]:
    return run_json_command(
        [
            "yt-dlp",
            "--dump-single-json",
            "--skip-download",
            "--ignore-no-formats-error",
            "--write-comments",
            "--extractor-args",
            f"youtube:max_comments={max_comments};player_client=web",
            "--js-runtimes",
            "node",
            "--no-warnings",
            url,
        ],
        timeout_seconds=120,
    )


def fetch_youtube_channel_size(channel_url: str) -> tuple[str, str]:
    if not channel_url:
        return "", ""
    info, err = run_json_command(
        [
            "yt-dlp",
            "--dump-single-json",
            "--flat-playlist",
            "--playlist-end",
            "1",
            "--ignore-no-formats-error",
            "--js-runtimes",
            "node",
            "--no-warnings",
            channel_url,
        ],
        timeout_seconds=90,
    )
    if not info:
        return "", err
    count = info.get("channel_follower_count") or info.get("subscriber_count") or ""
    return str(count), err


def collect_youtube(
    translator: Translator,
    search_limit: int,
    max_videos: int,
    max_comments_per_video: int,
    max_rows: int,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], SourceStatus, dict[str, Any]]:
    status = SourceStatus("YouTube comments", "works")
    videos: dict[str, dict[str, Any]] = {}
    search_log: list[dict[str, str]] = []

    for query in YOUTUBE_QUERIES:
        entries, err = search_youtube(query, search_limit)
        search_log.append({"query": query, "results": str(len(entries)), "error": err})
        if err:
            status.add_error(f"ytsearch query={query!r}: {err}")
        for entry in entries:
            url = entry.get("url") or entry.get("webpage_url")
            video_id = entry.get("id") or url
            if not url or not video_id:
                continue
            if not str(url).startswith("http"):
                url = f"https://www.youtube.com/watch?v={video_id}"
            videos.setdefault(
                str(video_id),
                {
                    "url": url,
                    "title": normalize_text(entry.get("title")),
                    "channel": normalize_text(entry.get("channel") or entry.get("uploader")),
                    "channel_url": entry.get("channel_url") or entry.get("uploader_url") or "",
                    "view_count": entry.get("view_count") or "",
                },
            )

    rows: list[dict[str, Any]] = []
    channels_by_url: dict[str, dict[str, Any]] = {}
    video_log: list[dict[str, Any]] = []

    for video in list(videos.values())[:max_videos]:
        info, err = fetch_youtube_video(str(video["url"]), max_comments_per_video)
        if err:
            status.add_error(f"video={video['url']}: {err}")
        if not info:
            video_log.append({"url": video["url"], "comments_raw": 0, "kept": 0, "error": err})
            continue

        channel = normalize_text(info.get("channel") or info.get("uploader") or video["channel"])
        channel_url = info.get("channel_url") or info.get("uploader_url") or video["channel_url"]
        video_title = normalize_text(info.get("title") or video["title"])
        comments = info.get("comments") or []
        kept = 0

        if channel_url and channel_url not in channels_by_url:
            size, channel_err = fetch_youtube_channel_size(str(channel_url))
            note_parts = []
            if channel_err:
                note_parts.append(f"channel size fetch warning: {channel_err}")
            channels_by_url[str(channel_url)] = {
                "platform": "youtube",
                "name": channel,
                "url": channel_url,
                "size": size,
                "note": f"found via ytsearch; sample_video={video['url']}; {'; '.join(note_parts)}".strip(),
            }

        for comment in comments:
            if len(rows) >= max_rows:
                break
            text = normalize_text(comment.get("text"))
            if not text or not has_myanmar(text):
                continue
            if comment.get("author_is_uploader"):
                continue
            rows.append(
                {
                    "channel": channel,
                    "video_title": video_title,
                    "video_url": info.get("webpage_url") or video["url"],
                    "comment_my": text,
                    "comment_en": translator.translate(text),
                    "likes": comment.get("like_count") or 0,
                    "date": iso_from_timestamp(comment.get("timestamp")),
                }
            )
            kept += 1
        video_log.append(
            {
                "url": video["url"],
                "title": video_title,
                "comments_raw": len(comments),
                "kept": kept,
                "error": err,
            }
        )
        if len(rows) >= max_rows:
            break

    status.count = len(rows)
    if not rows:
        status.status = "blocked"
    status.add_detail(
        f"search videos discovered={len(videos)}; attempted={min(len(videos), max_videos)}; Burmese learner comments={len(rows)}"
    )
    extra = {"search_log": search_log, "video_log": video_log}
    return rows, list(channels_by_url.values()), status, extra


def run_json_command(args: list[str], timeout_seconds: int) -> tuple[dict[str, Any] | None, str]:
    try:
        proc = subprocess.run(
            args,
            cwd=str(REPO_ROOT),
            text=True,
            encoding="utf-8",
            errors="replace",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout_seconds,
            check=False,
        )
    except Exception as exc:  # noqa: BLE001
        return None, f"{type(exc).__name__}: {exc}"
    stderr = proc.stderr.strip()
    if proc.returncode != 0:
        return None, f"exit={proc.returncode}; stderr={stderr}"
    try:
        return json.loads(proc.stdout), stderr
    except json.JSONDecodeError as exc:
        return None, f"JSONDecodeError: {exc}; stderr={stderr}; stdout={proc.stdout[:300]!r}"


def collect_tiktok(
    translator: Translator,
    videos_per_profile: int,
    timeout_seconds: int,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], SourceStatus, dict[str, Any]]:
    status = SourceStatus("TikTok captions", "works")
    rows: list[dict[str, Any]] = []
    channels: list[dict[str, Any]] = []
    profile_log: list[dict[str, Any]] = []
    seen_video_urls: set[str] = set()

    for handle in TIKTOK_HANDLES:
        url = f"https://www.tiktok.com/@{handle}"
        data, err = run_json_command(
            [
                "yt-dlp",
                "--dump-single-json",
                "--flat-playlist",
                "--playlist-end",
                str(videos_per_profile),
                "--no-warnings",
                url,
            ],
            timeout_seconds,
        )
        if err:
            status.add_error(f"profile {url}: {err}")
        if not data:
            channels.append(
                {
                    "platform": "tiktok",
                    "name": handle,
                    "url": url,
                    "size": "",
                    "note": f"profile fetch blocked/error: {err}",
                }
            )
            profile_log.append({"handle": handle, "entries": 0, "error": err})
            continue

        entries = data.get("entries") or []
        creator = normalize_text(data.get("uploader") or data.get("title") or handle)
        followers = data.get("channel_follower_count") or data.get("follower_count") or ""
        channels.append(
            {
                "platform": "tiktok",
                "name": creator,
                "url": url,
                "size": followers,
                "note": f"public profile via yt-dlp; entries_sampled={len(entries)}",
            }
        )

        kept = 0
        for entry in entries:
            video_url = entry.get("url") or entry.get("webpage_url")
            caption = normalize_text(entry.get("title") or entry.get("description"))
            if not video_url or not caption or not has_myanmar(caption):
                continue
            seen_video_urls.add(str(video_url))
            rows.append(
                {
                    "creator": creator,
                    "handle": handle,
                    "followers": followers,
                    "caption_my": caption,
                    "caption_en": translator.translate(caption),
                    "comment_my": "",
                    "comment_en": "",
                    "url": video_url,
                }
            )
            kept += 1
        profile_log.append({"handle": handle, "entries": len(entries), "kept": kept, "error": err})

    direct_log: list[dict[str, Any]] = []
    for video_url in TIKTOK_VIDEO_SEEDS:
        if video_url in seen_video_urls:
            continue
        data, err = run_json_command(
            ["yt-dlp", "--dump-single-json", "--skip-download", "--no-warnings", video_url],
            timeout_seconds,
        )
        if err:
            status.add_error(f"video {video_url}: {err}")
        if not data:
            direct_log.append({"url": video_url, "kept": 0, "error": err})
            continue
        creator = normalize_text(data.get("uploader") or data.get("channel") or "")
        handle = normalize_text(data.get("uploader_id") or creator)
        followers = data.get("channel_follower_count") or data.get("follower_count") or ""
        caption = normalize_text(data.get("description") or data.get("title"))
        resolved_url = data.get("webpage_url") or video_url
        if caption and has_myanmar(caption):
            rows.append(
                {
                    "creator": creator,
                    "handle": handle,
                    "followers": followers,
                    "caption_my": caption,
                    "caption_en": translator.translate(caption),
                    "comment_my": "",
                    "comment_en": "",
                    "url": resolved_url,
                }
            )
            seen_video_urls.add(str(resolved_url))
            direct_log.append({"url": video_url, "kept": 1, "error": err})
            if creator:
                channels.append(
                    {
                        "platform": "tiktok",
                        "name": creator,
                        "url": f"https://www.tiktok.com/@{creator}",
                        "size": followers,
                        "note": f"public direct video seed; sample_video={resolved_url}",
                    }
                )
        else:
            direct_log.append({"url": video_url, "kept": 0, "error": err})

    status.count = len(rows)
    if not rows:
        status.status = "blocked"
    status.add_detail(f"profiles attempted={len(TIKTOK_HANDLES)}; Burmese captions={len(rows)}")
    status.add_detail("TikTok comments were not exposed by yt-dlp for tested public videos; captions only.")
    return rows, channels, status, {"profile_log": profile_log, "direct_video_log": direct_log}


def probe_facebook_groups() -> tuple[list[dict[str, Any]], SourceStatus, dict[str, Any]]:
    status = SourceStatus("Facebook public groups/pages", "works")
    channels = [
        {
            "platform": "facebook",
            "name": name,
            "url": url,
            "size": "",
            "note": note,
        }
        for name, url, note in FACEBOOK_PUBLIC_DISCOVERY
    ]
    errors: list[str] = []
    for _, url, _ in FACEBOOK_PUBLIC_DISCOVERY[:3]:
        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0 public research bot-check"},
                timeout=20,
            )
            text = response.text.replace("\n", " ")[:250]
            if "Temporarily Blocked" in response.text or "Log In" in response.text:
                errors.append(
                    f"{url}: HTTP {response.status_code}; body={text!r}"
                )
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{url}: {type(exc).__name__}: {exc}")
    for error in errors:
        status.add_error(error)
    status.add_detail(
        f"public search found {len(channels)} group/page candidates; direct unauthenticated fetch tested on 3; member counts unavailable."
    )
    status.count = len(channels)
    return channels, status, {"probe_errors": errors}


def zawgyi_summary(rows_by_source: dict[str, list[dict[str, Any]]]) -> tuple[list[str], list[str]]:
    if ZawgyiDetector is None:
        return ["myanmartools import failed; Zawgyi detection unavailable."], []
    detector = ZawgyiDetector()
    lines: list[str] = []
    warnings: list[str] = []
    fields_by_source = {
        "Google Play": "review_text_my",
        "YouTube": "comment_my",
        "TikTok": "caption_my",
    }
    for source, rows in rows_by_source.items():
        field = fields_by_source.get(source)
        if not field:
            continue
        probs: list[float] = []
        likely = 0
        for row in rows:
            text = row.get(field) or ""
            if not text:
                continue
            prob = float(detector.get_zawgyi_probability(text))
            probs.append(prob)
            if prob >= 0.8:
                likely += 1
        max_prob = max(probs) if probs else 0.0
        lines.append(
            f"- {source}: checked={len(probs)}, likely_zawgyi={likely}, max_probability={max_prob:.4f}"
        )
        if likely:
            warnings.append(
                f"{source}: {likely} row(s) likely Zawgyi. Converter package was not available; text kept as fetched."
            )
    return lines, warnings


def write_manifest(
    path: Path,
    statuses: list[SourceStatus],
    extras: dict[str, Any],
    translator: Translator,
    zawgyi_lines: list[str],
    zawgyi_warnings: list[str],
    args: argparse.Namespace,
) -> None:
    generated_at = datetime.now(timezone.utc).isoformat()
    lines: list[str] = [
        "# Myanmar Japanese-Learning Public Voice Manifest",
        "",
        f"- Generated at: `{generated_at}`",
        "- Requester identity: `[chưa xác nhận - request_user_input unavailable in this session]`",
        "- Scope: public content only; no login; no CAPTCHA/security bypass.",
        f"- Output directory: `{path.parent.relative_to(REPO_ROOT)}`",
        "",
        "## Tools / Libraries",
        "",
        "- Python 3 script: `scripts/archive/reddit-voice/collect_mm_japanese_voice.py`",
        "- Google Play: `google-play-scraper` with `lang='my'`, `country='mm'`, `Sort.NEWEST`.",
        "- YouTube: `yt-dlp` public `ytsearch` + `--write-comments` equivalent with `youtube:max_comments`, `player_client=web`, `--ignore-no-formats-error`, and `--js-runtimes node`.",
        "- TikTok: `yt-dlp` public profile/video extraction; no login.",
        "- Translation: `deep-translator` GoogleTranslator, source `myanmar`, target `english`; machine translation.",
        "- Unicode/Zawgyi: NFC normalization + `myanmartools.ZawgyiDetector`; no reliable converter package available in this environment.",
        "",
        "## Re-run Command",
        "",
        "```powershell",
        (
            "python scripts/archive/reddit-voice/collect_mm_japanese_voice.py "
            f"--play-max-per-app {args.play_max_per_app} "
            f"--youtube-search-limit {args.youtube_search_limit} "
            f"--youtube-max-videos {args.youtube_max_videos} "
            f"--youtube-comments-per-video {args.youtube_comments_per_video} "
            f"--youtube-max-rows {args.youtube_max_rows} "
            f"--tiktok-videos-per-profile {args.tiktok_videos_per_profile}"
        ),
        "```",
        "",
        "## Capability Map",
        "",
    ]

    for status in statuses:
        lines.append(f"### {status.source}")
        lines.append("")
        lines.append(f"- Status: `{status.status}`")
        lines.append(f"- Rows/items collected: `{status.count}`")
        if status.details:
            lines.append("- Details:")
            lines.extend(f"  - {detail}" for detail in status.details)
        if status.errors:
            lines.append("- Errors / blocks observed verbatim:")
            lines.extend(f"  - `{error}`" for error in status.errors)
        lines.append("")

    lines.extend(
        [
            "## Output Files",
            "",
            f"- `mm_play_reviews.csv`: {extras.get('play_rows', 0)} row(s)",
            f"- `mm_youtube_comments.csv`: {extras.get('youtube_rows', 0)} row(s)",
            f"- `mm_tiktok.csv`: {extras.get('tiktok_rows', 0)} row(s)",
            f"- `mm_channels_found.csv`: {extras.get('channel_rows', 0)} row(s)",
            "",
            "## Translation",
            "",
            f"- Machine translation enabled: `{not args.no_translate}`",
            f"- Unique translation cache entries: `{len(translator.cache)}`",
            f"- Translation errors: `{len(translator.errors)}`",
        ]
    )
    if translator.errors:
        lines.append("- Translation error samples:")
        lines.extend(f"  - `{error}`" for error in translator.errors[:20])
    lines.extend(["", "## Unicode / Zawgyi", ""])
    lines.extend(zawgyi_lines or ["- Zawgyi detection unavailable."])
    if zawgyi_warnings:
        lines.append("")
        lines.append("Warnings:")
        lines.extend(f"- {warning}" for warning in zawgyi_warnings)

    lines.extend(
        [
            "",
            "## Detailed Logs",
            "",
            "```json",
            json.dumps(extras, ensure_ascii=False, indent=2, default=str),
            "```",
            "",
            "## Known Gaps",
            "",
            "- Facebook member counts and post/comment content were not reliably exposed without login; only public search-result names/URLs are included.",
            "- TikTok comments were not available through the tested public `yt-dlp` paths; captions are included where profile extraction worked.",
            "- Untried by design: cookies, account login, private/closed groups, CAPTCHA flows, or any authenticated endpoint.",
            "- `rabbit-python` was not found on PyPI; `pyidaungsu` install failed because `fasttext` needs Microsoft Visual C++ Build Tools. No Zawgyi conversion was performed.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect public Burmese voice about Japanese learning in Myanmar."
    )
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--play-max-per-app", type=int, default=500)
    parser.add_argument("--play-page-size", type=int, default=100)
    parser.add_argument("--play-search-hits", type=int, default=10)
    parser.add_argument("--youtube-search-limit", type=int, default=8)
    parser.add_argument("--youtube-max-videos", type=int, default=12)
    parser.add_argument("--youtube-comments-per-video", type=int, default=80)
    parser.add_argument("--youtube-max-rows", type=int, default=200)
    parser.add_argument("--tiktok-videos-per-profile", type=int, default=5)
    parser.add_argument("--tiktok-timeout", type=int, default=90)
    parser.add_argument("--sleep", type=float, default=0.4)
    parser.add_argument("--translate-sleep", type=float, default=0.1)
    parser.add_argument("--no-translate", action="store_true")
    parser.add_argument("--skip-play", action="store_true")
    parser.add_argument("--skip-youtube", action="store_true")
    parser.add_argument("--skip-tiktok", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = (REPO_ROOT / output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    translator = Translator(enabled=not args.no_translate, sleep_seconds=args.translate_sleep)
    statuses: list[SourceStatus] = []
    extras: dict[str, Any] = {
        "args": vars(args),
        "dependency_install_notes": [
            "googletrans==4.0.0rc1 was briefly installed but removed because it downgraded httpx; httpx restored to 0.28.1.",
            "rabbit-python: ERROR: No matching distribution found.",
            "pyidaungsu: failed building fasttext; Microsoft Visual C++ 14.0 or greater is required.",
        ],
    }

    play_rows: list[dict[str, Any]] = []
    youtube_rows: list[dict[str, Any]] = []
    tiktok_rows: list[dict[str, Any]] = []
    channel_rows: list[dict[str, Any]] = []

    if args.skip_play:
        statuses.append(SourceStatus("Google Play reviews", "untried", 0, ["Skipped by CLI flag."]))
    else:
        play_rows, play_channels, play_status, play_extra = collect_play(
            translator=translator,
            max_per_app=args.play_max_per_app,
            page_size=args.play_page_size,
            search_hits=args.play_search_hits,
            sleep_seconds=args.sleep,
        )
        statuses.append(play_status)
        extras["play"] = play_extra
        channel_rows.extend(play_channels)

    if args.skip_youtube:
        statuses.append(SourceStatus("YouTube comments", "untried", 0, ["Skipped by CLI flag."]))
    else:
        youtube_rows, youtube_channels, youtube_status, youtube_extra = collect_youtube(
            translator=translator,
            search_limit=args.youtube_search_limit,
            max_videos=args.youtube_max_videos,
            max_comments_per_video=args.youtube_comments_per_video,
            max_rows=args.youtube_max_rows,
        )
        statuses.append(youtube_status)
        extras["youtube"] = youtube_extra
        channel_rows.extend(youtube_channels)

    if args.skip_tiktok:
        statuses.append(SourceStatus("TikTok captions", "untried", 0, ["Skipped by CLI flag."]))
    else:
        tiktok_rows, tiktok_channels, tiktok_status, tiktok_extra = collect_tiktok(
            translator=translator,
            videos_per_profile=args.tiktok_videos_per_profile,
            timeout_seconds=args.tiktok_timeout,
        )
        statuses.append(tiktok_status)
        extras["tiktok"] = tiktok_extra
        channel_rows.extend(tiktok_channels)

    facebook_channels, facebook_status, facebook_extra = probe_facebook_groups()
    statuses.append(facebook_status)
    extras["facebook"] = facebook_extra
    channel_rows.extend(facebook_channels)

    deduped_channels: list[dict[str, Any]] = []
    seen_urls: set[str] = set()
    for row in channel_rows:
        url = str(row.get("url") or "")
        if url in seen_urls:
            continue
        seen_urls.add(url)
        deduped_channels.append(row)

    write_csv(output_dir / "mm_play_reviews.csv", PLAY_COLUMNS, play_rows)
    write_csv(output_dir / "mm_youtube_comments.csv", YOUTUBE_COLUMNS, youtube_rows)
    write_csv(output_dir / "mm_tiktok.csv", TIKTOK_COLUMNS, tiktok_rows)
    write_csv(output_dir / "mm_channels_found.csv", CHANNEL_COLUMNS, deduped_channels)

    extras.update(
        {
            "play_rows": len(play_rows),
            "youtube_rows": len(youtube_rows),
            "tiktok_rows": len(tiktok_rows),
            "channel_rows": len(deduped_channels),
        }
    )
    zawgyi_lines, zawgyi_warnings = zawgyi_summary(
        {"Google Play": play_rows, "YouTube": youtube_rows, "TikTok": tiktok_rows}
    )
    write_manifest(
        output_dir / "MANIFEST.md",
        statuses=statuses,
        extras=extras,
        translator=translator,
        zawgyi_lines=zawgyi_lines,
        zawgyi_warnings=zawgyi_warnings,
        args=args,
    )

    print(
        "OK "
        f"play={len(play_rows)} youtube={len(youtube_rows)} "
        f"tiktok={len(tiktok_rows)} channels={len(deduped_channels)} "
        f"out={output_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
