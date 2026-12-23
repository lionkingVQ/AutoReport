#!/usr/bin/env python3
"""Collect public Nepali user voice for Nepal Japanese-learning research.

Mirrors scripts/archive/reddit-voice/collect_mm_japanese_voice.py (Myanmar precedent) for Nepal.

Outputs (Raw Data/Social Data/research_voice/nepal/):
  np_play_reviews.csv       - Play reviews in Nepali script / from Nepali learners
  np_youtube_comments.csv   - comments on Nepali-language Japanese teaching videos
  np_channels_found.csv     - discovered channels / apps
  MANIFEST.md               - capability map + re-run command

Dependencies (already in repo env):
  google-play-scraper yt-dlp deep-translator langdetect
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from google_play_scraper import Sort, app as gp_app, reviews as gp_reviews, search as gp_search

try:
    import yt_dlp
except ImportError:
    yt_dlp = None

try:
    from deep_translator import GoogleTranslator
except ImportError:
    GoogleTranslator = None

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[3]  # scripts/archive/<domain>/ -> gốc repo
OUT_DIR = REPO_ROOT / "Raw Data" / "Social Data" / "research_voice" / "nepal"

DEVANAGARI_RE = re.compile(r"[ऀ-ॿ]")

# Nepali-distinctive tokens (absent or rare in Hindi) - used to separate NE from HI
NEPALI_MARKERS = [
    "छ", "छु", "छन्", "गर्न", "गर्ने", "भयो", "हुन्छ", "राम्रो", "धेरै",
    "नेपाली", "नेपाल", "तपाईं", "हामी", "गरेको", "लाग्छ", "पनि", "भन्ने",
    "सक्छ", "हो", "थियो", "अनि", "यो", "मलाई", "जापान", "जापानी",
]
HINDI_ONLY_MARKERS = ["है", "हैं", "नहीं", "क्या", "करना", "हुआ", "बहुत अच्छा", "मुझे", "आपको"]

# Romanised-Nepali / Nepal-context markers inside English reviews
ROMAN_NEPALI_MARKERS = [
    "nepali", "nepal", "ramro", "dherai", "cha ", "hunchha", "malai",
    "kasari", "sikne", "vayo", "bhayo", "garna", "japan janu", "kaam",
]

PLAY_SEED_PACKAGES = [
    ("Mazii", "com.mazii.dictionary"),
    ("Migii JLPT", "com.eup.mytest"),
    ("Todaii Japanese", "mobi.eup.jpnews"),
    ("Takoboto", "jp.takoboto"),
    ("Duolingo", "com.duolingo"),
    ("renshuu", "com.renshuu.renshuu_org"),
]

PLAY_DISCOVERY_QUERIES = [
    "JLPT in Nepali",
    "Japanese Nepali dictionary",
    "Nepali to Japanese",
    "जापानी भाषा",
    "जापानिज भाषा नेपाली",
    "JLPT N5 Nepali",
    "Japanese language Nepal",
    "NAT test Japanese",
    "JFT Basic Japanese",
    "Japanese Nepali translator",
    "Mazii Japanese dictionary",
    "Japanese learning Nepali",
]

YOUTUBE_QUERIES = [
    "जापानी भाषा नेपाली",
    "Japanese language class Nepali",
    "JLPT N5 Nepali",
    "जापान जाने तरिका",
    "Japan jane tarika Nepali",
    "SSW Japan Nepali",
    "Japanese bhasa sikne Nepali",
    "NAT test Nepali",
    "JFT Basic Nepali",
    "Japan ma kaam Nepali",
]


def is_devanagari(text: str) -> bool:
    return bool(DEVANAGARI_RE.search(text or ""))


def looks_nepali(text: str) -> tuple[bool, str]:
    """Return (is_nepali_voice, reason)."""
    if not text:
        return False, ""
    t = unicodedata.normalize("NFC", text)
    low = t.lower()
    if is_devanagari(t):
        ne_hits = sum(1 for m in NEPALI_MARKERS if m in t)
        hi_hits = sum(1 for m in HINDI_ONLY_MARKERS if m in t)
        if ne_hits > hi_hits:
            return True, f"devanagari+nepali_markers({ne_hits}v{hi_hits})"
        if ne_hits == 0 and hi_hits > 0:
            return False, "devanagari_hindi"
        return True, "devanagari_ambiguous"
    hits = [m for m in ROMAN_NEPALI_MARKERS if m in low]
    if hits:
        return True, "roman_nepali:" + ",".join(hits[:3])
    return False, ""


def translate(text: str) -> str:
    if not text or not GoogleTranslator:
        return ""
    try:
        return GoogleTranslator(source="auto", target="en").translate(text[:4000]) or ""
    except Exception:
        return ""


def collect_play(max_per_app: int, do_translate: bool) -> tuple[list[dict], list[dict], list[str]]:
    rows: list[dict] = []
    apps_found: list[dict] = []
    notes: list[str] = []
    seen_pkgs: dict[str, str] = {name: pkg for name, pkg in PLAY_SEED_PACKAGES}

    for q in PLAY_DISCOVERY_QUERIES:
        try:
            res = gp_search(q, lang="ne", country="np", n_hits=12)
            notes.append(f"search '{q}': {len(res)} hits")
            for r in res:
                seen_pkgs.setdefault(r.get("title", "?"), r.get("appId"))
                apps_found.append({
                    "platform": "GooglePlay",
                    "name": r.get("title"),
                    "url": f"https://play.google.com/store/apps/details?id={r.get('appId')}&gl=NP",
                    "size": r.get("installs") or r.get("score") or "",
                    "note": f"query={q}",
                })
        except Exception as e:
            notes.append(f"search '{q}' FAILED: {e}")

    for name, pkg in seen_pkgs.items():
        if not pkg:
            continue
        for lang in ("ne", "en"):
            try:
                res, _ = gp_reviews(
                    pkg, lang=lang, country="np", sort=Sort.NEWEST, count=max_per_app
                )
            except Exception as e:
                notes.append(f"reviews {pkg} lang={lang} FAILED: {e}")
                continue
            for rv in res:
                body = (rv.get("content") or "").strip()
                ok, reason = looks_nepali(body)
                if not ok:
                    continue
                rows.append({
                    "app_name": name,
                    "package": pkg,
                    "rating": rv.get("score"),
                    "review_text_ne": body,
                    "review_text_en": translate(body) if do_translate and is_devanagari(body) else (body if not is_devanagari(body) else ""),
                    "date": str(rv.get("at") or ""),
                    "source_url": f"https://play.google.com/store/apps/details?id={pkg}&gl=NP",
                    "thumbs_up": rv.get("thumbsUpCount"),
                    "match_reason": reason,
                    "lang_param": lang,
                })
    # dedupe
    uniq = {}
    for r in rows:
        uniq[(r["package"], r["review_text_ne"][:120])] = r
    return list(uniq.values()), apps_found, notes


def collect_youtube(search_limit: int, max_videos: int, comments_per_video: int,
                    max_rows: int, do_translate: bool) -> tuple[list[dict], list[dict], list[str]]:
    rows: list[dict] = []
    channels: list[dict] = []
    notes: list[str] = []
    if yt_dlp is None:
        notes.append("yt_dlp not installed")
        return rows, channels, notes

    videos: list[dict] = []
    flat_opts = {"quiet": True, "skip_download": True, "extract_flat": True,
                 "ignoreerrors": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(flat_opts) as ydl:
        for q in YOUTUBE_QUERIES:
            try:
                info = ydl.extract_info(f"ytsearch{search_limit}:{q}", download=False)
            except Exception as e:
                notes.append(f"yt search '{q}' FAILED: {e}")
                continue
            entries = (info or {}).get("entries") or []
            notes.append(f"yt search '{q}': {len(entries)} videos")
            for e in entries:
                if not e:
                    continue
                videos.append({"id": e.get("id"), "title": e.get("title"),
                               "channel": e.get("channel") or e.get("uploader"),
                               "url": e.get("url") or f"https://www.youtube.com/watch?v={e.get('id')}"})
                channels.append({"platform": "YouTube", "name": e.get("channel") or e.get("uploader"),
                                 "url": e.get("channel_url") or "", "size": e.get("channel_follower_count") or "",
                                 "note": f"query={q}"})

    seen = set()
    picked = []
    for v in videos:
        if v["id"] in seen:
            continue
        seen.add(v["id"])
        picked.append(v)
    picked = picked[:max_videos]

    copts = {"quiet": True, "skip_download": True, "getcomments": True,
             "ignoreerrors": True, "no_warnings": True,
             "ignore_no_formats_error": True, "skip_unavailable_fragments": True,
             "extractor_args": {"youtube": {"max_comments": [str(comments_per_video), "all", str(comments_per_video), "10"],
                                            "player_client": ["web"]}}}
    with yt_dlp.YoutubeDL(copts) as ydl:
        for v in picked:
            if len(rows) >= max_rows:
                break
            try:
                info = ydl.extract_info(v["url"], download=False)
            except Exception as e:
                notes.append(f"yt comments {v['id']} FAILED: {e}")
                continue
            for c in ((info or {}).get("comments") or []):
                txt = (c.get("text") or "").strip()
                ok, reason = looks_nepali(txt)
                if not ok or len(txt) < 8:
                    continue
                rows.append({
                    "channel": v["channel"],
                    "video_title": v["title"],
                    "video_url": v["url"],
                    "comment_ne": txt,
                    "comment_en": translate(txt) if do_translate and is_devanagari(txt) else (txt if not is_devanagari(txt) else ""),
                    "likes": c.get("like_count"),
                    "date": str(c.get("timestamp") or ""),
                    "match_reason": reason,
                })
                if len(rows) >= max_rows:
                    break
    return rows, channels, notes


def write_csv(path: Path, rows: list[dict], cols: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--play-max-per-app", type=int, default=200)
    ap.add_argument("--youtube-search-limit", type=int, default=6)
    ap.add_argument("--youtube-max-videos", type=int, default=10)
    ap.add_argument("--youtube-comments-per-video", type=int, default=80)
    ap.add_argument("--youtube-max-rows", type=int, default=250)
    ap.add_argument("--no-translate", action="store_true")
    ap.add_argument("--skip-youtube", action="store_true")
    ap.add_argument("--skip-play", action="store_true")
    args = ap.parse_args()

    do_tr = not args.no_translate
    notes_all: list[str] = []
    play_rows: list[dict] = []
    apps_found: list[dict] = []
    yt_rows: list[dict] = []
    yt_channels: list[dict] = []

    if not args.skip_play:
        play_rows, apps_found, n = collect_play(args.play_max_per_app, do_tr)
        notes_all += ["[play] " + x for x in n]
        print(f"play rows: {len(play_rows)}")

    if not args.skip_youtube:
        yt_rows, yt_channels, n = collect_youtube(
            args.youtube_search_limit, args.youtube_max_videos,
            args.youtube_comments_per_video, args.youtube_max_rows, do_tr)
        notes_all += ["[youtube] " + x for x in n]
        print(f"youtube rows: {len(yt_rows)}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUT_DIR / "np_play_reviews.csv", play_rows,
              ["app_name", "package", "rating", "review_text_ne", "review_text_en",
               "date", "source_url", "thumbs_up", "match_reason", "lang_param"])
    write_csv(OUT_DIR / "np_youtube_comments.csv", yt_rows,
              ["channel", "video_title", "video_url", "comment_ne", "comment_en",
               "likes", "date", "match_reason"])
    chans = apps_found + yt_channels
    write_csv(OUT_DIR / "np_channels_found.csv", chans,
              ["platform", "name", "url", "size", "note"])

    manifest = OUT_DIR / "MANIFEST.md"
    manifest.write_text(
        "# Nepal Japanese-Learning Public Voice Manifest\n\n"
        f"- Generated at: `{datetime.now(timezone.utc).isoformat()}`\n"
        "- Scope: public content only; no login; no CAPTCHA bypass.\n"
        f"- Play rows: {len(play_rows)} | YouTube rows: {len(yt_rows)} | channels/apps: {len(chans)}\n\n"
        "## Re-run\n```\npython scripts/archive/reddit-voice/collect_np_japanese_voice.py\n```\n\n"
        "## Capability notes\n" + "\n".join(f"- {x}" for x in notes_all) + "\n",
        encoding="utf-8")
    print(f"wrote -> {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
