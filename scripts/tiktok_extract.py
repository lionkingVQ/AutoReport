#!/usr/bin/env python3
"""Claude-runnable copy of the canonical TikTok post probe in the tiktok-post-analysis skill.

Resolve and inspect a TikTok post using public embed metadata.

Full browser fallback (stats khi embed sparse) cần `pip install playwright && playwright install chromium`; mặc định embed path chỉ cần requests.

The script:
- follows a short link or canonical post URL
- extracts the post item ID
- fetches the embed page
- parses public metadata from the embedded JSON payload
- optionally downloads photomode images

It intentionally avoids private APIs and signing logic.
"""

from __future__ import annotations

import asyncio
import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Tuple

import requests

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

UA = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
    )
}
MOBILE_UA = {
    "User-Agent": (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1"
    )
}
POST_ID_RE = re.compile(r"/@[^/]+/(?:photo|video)/(\d+)")
JSON_SCRIPT_IDS = (
    "__UNIVERSAL_DATA_FOR_REHYDRATION__",
    "__FRONTITY_CONNECT_STATE__",
    "__NEXT_DATA__",
    "SIGI_STATE",
)
BLOCKED_PAGE_MARKERS = (
    "drag the slider",
    "view this post on tiktok",
    "this page isn't available",
    "video currently unavailable",
    "page isn't available",
    "verify to continue",
)


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(UA)
    session.trust_env = False
    return session


def resolve_final_url(session: requests.Session, source: str) -> str:
    if not re.match(r"^https?://", source):
        source = "https://" + source.lstrip("/")
    resp = session.get(source, allow_redirects=True, timeout=30)
    resp.raise_for_status()
    return resp.url


def extract_item_id(url: str) -> str | None:
    match = POST_ID_RE.search(url)
    if match:
        return match.group(1)
    match = re.search(r"[?&]itemId=(\d+)", url)
    if match:
        return match.group(1)
    if re.fullmatch(r"\d+", url):
        return url
    return None


def extract_balanced_json(text: str, marker: str, start: int = 0) -> Tuple[str | None, int]:
    idx = text.find(marker, start)
    if idx == -1:
        return None, -1

    brace_start = text.find("{", idx)
    if brace_start == -1:
        return None, -1

    depth = 0
    in_string = False
    escaped = False

    for pos in range(brace_start, len(text)):
        ch = text[pos]
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
        else:
            if ch == '"':
                in_string = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return text[brace_start : pos + 1], pos + 1
    return None, -1


def extract_json_script(text: str, script_id: str) -> Any | None:
    pattern = rf'<script id="{re.escape(script_id)}"[^>]*>(.*?)</script>'
    match = re.search(pattern, text, re.S)
    if not match:
        return None

    script_text = html.unescape(match.group(1).strip())
    if not script_text:
        return None

    try:
        return json.loads(script_text)
    except json.JSONDecodeError:
        return None


def iter_dicts(obj: Any):
    if isinstance(obj, dict):
        yield obj
        for value in obj.values():
            yield from iter_dicts(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from iter_dicts(value)


def find_first_scalar_value(obj: Any, key: str) -> Any | None:
    if isinstance(obj, dict):
        if key in obj and not isinstance(obj[key], (dict, list)):
            return obj[key]
        for value in obj.values():
            found = find_first_scalar_value(value, key)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for value in obj:
            found = find_first_scalar_value(value, key)
            if found is not None:
                return found
    return None


def find_first_mapping(obj: Any, predicate) -> dict[str, Any] | None:
    if isinstance(obj, dict):
        if predicate(obj):
            return obj
        for value in obj.values():
            found = find_first_mapping(value, predicate)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for value in obj:
            found = find_first_mapping(value, predicate)
            if found is not None:
                return found
    return None


def coerce_int(value: Any) -> int | None:
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.isdigit():
        return int(value)
    return None


def parse_post_payload(root: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(root, dict):
        return None

    item_infos = root.get("itemInfos")
    if isinstance(item_infos, dict):
        container = root
        post_info = item_infos
    else:
        container = root
        post_info = root

    text = post_info.get("text", "") if isinstance(post_info, dict) else ""
    hashtags = re.findall(r"#([^\s#]+)", text) if isinstance(text, str) else []

    created_at = post_info.get("createTime") if isinstance(post_info, dict) else None
    created_at_int = coerce_int(created_at)
    created_at_utc = (
        datetime.fromtimestamp(created_at_int, tz=timezone.utc).isoformat() if created_at_int is not None else None
    )

    image_post_info = container.get("imagePostInfo", {}) if isinstance(container, dict) else {}
    if not isinstance(image_post_info, dict):
        image_post_info = {}
    display_images = image_post_info.get("displayImages", []) or []
    image_urls = []
    for image in display_images:
        urls = image.get("urlList") or []
        if urls:
            image_urls.append(html.unescape(urls[0]))

    video_urls = (container.get("video") or {}).get("urls") or [] if isinstance(container, dict) else []
    author_infos = container.get("authorInfos", {}) or {} if isinstance(container, dict) else {}
    author_stats = container.get("authorStats", {}) or {} if isinstance(container, dict) else {}

    stats = {
        "playCount": post_info.get("playCount") if isinstance(post_info, dict) else None,
        "diggCount": post_info.get("diggCount") if isinstance(post_info, dict) else None,
        "shareCount": post_info.get("shareCount") if isinstance(post_info, dict) else None,
        "commentCount": post_info.get("commentCount") if isinstance(post_info, dict) else None,
    }

    return {
        "item_id": post_info.get("id") if isinstance(post_info, dict) else None,
        "caption": text,
        "created_at_utc": created_at_utc,
        "post_type": "photo" if image_urls or image_post_info else "video",
        "stats": stats,
        "hashtags": hashtags,
        "author": {
            "uniqueId": author_infos.get("uniqueId"),
            "nickName": author_infos.get("nickName"),
            "userId": author_infos.get("userId"),
            "secUid": author_infos.get("secUid"),
        },
        "author_stats": author_stats,
        "music": {
            "musicId": (container.get("musicInfos") or {}).get("musicId") if isinstance(container, dict) else None,
            "musicName": (container.get("musicInfos") or {}).get("musicName") if isinstance(container, dict) else None,
            "authorName": (container.get("musicInfos") or {}).get("authorName") if isinstance(container, dict) else None,
        },
        "image_count": len(display_images),
        "image_urls": image_urls,
        "display_images": display_images,
        "video_urls": video_urls,
        "raw": {"videoData": container},
    }


def extract_post_payload_from_tree(root: Any) -> dict[str, Any] | None:
    candidate = find_first_mapping(
        root,
        lambda mapping: "itemInfos" in mapping
        or (
            "playCount" in mapping
            and ("text" in mapping or "createTime" in mapping or "id" in mapping)
        ),
    )
    if candidate is None:
        return None
    return parse_post_payload(candidate)


def extract_stats_from_tree(root: Any) -> dict[str, Any] | None:
    stats = {
        "playCount": find_first_scalar_value(root, "playCount"),
        "diggCount": find_first_scalar_value(root, "diggCount"),
        "shareCount": find_first_scalar_value(root, "shareCount"),
        "commentCount": find_first_scalar_value(root, "commentCount"),
    }
    if all(value is None for value in stats.values()):
        return None
    return stats


def extract_json_roots_from_html(page_html: str) -> list[tuple[str, Any]]:
    roots: list[tuple[str, Any]] = []
    for script_id in JSON_SCRIPT_IDS:
        payload = extract_json_script(page_html, script_id)
        if payload is not None:
            roots.append((script_id, payload))
    return roots


def detect_blocked_page(page_html: str) -> str | None:
    lowered = page_html.lower()
    for marker in BLOCKED_PAGE_MARKERS:
        if marker in lowered:
            return marker
    return None


def merge_payload(base: dict[str, Any], overlay: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)

    for key, value in overlay.items():
        if key == "stats" and isinstance(value, dict):
            existing_stats = dict(merged.get("stats") or {})
            for stat_key, stat_value in value.items():
                if existing_stats.get(stat_key) is None and stat_value is not None:
                    existing_stats[stat_key] = stat_value
            merged["stats"] = existing_stats
            continue

        if key in {"author", "music"} and isinstance(value, dict):
            existing = dict(merged.get(key) or {})
            for nested_key, nested_value in value.items():
                if existing.get(nested_key) in (None, "", [], {}) and nested_value not in (None, "", [], {}):
                    existing[nested_key] = nested_value
            merged[key] = existing
            continue

        if key not in merged or merged[key] in (None, "", [], {}):
            merged[key] = value

    return merged


def fetch_embed_page(session: requests.Session, item_id: str) -> str:
    url = f"https://www.tiktok.com/embed/v2/{item_id}"
    resp = session.get(url, timeout=30)
    resp.raise_for_status()
    return resp.text


def parse_embed_payload(embed_html: str) -> dict[str, Any]:
    video_block, _ = extract_balanced_json(embed_html, '"videoData":')
    if not video_block:
        raise RuntimeError("Could not find videoData in embed HTML")

    video_data = json.loads(video_block)
    payload = parse_post_payload(video_data)
    if payload is None:
        raise RuntimeError("Could not extract stats from embed payload")
    return payload


async def fetch_browser_payload(item_id: str, final_url: str) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:  # pragma: no cover - dependency may be missing in some environments
        return None, [{"error": f"Playwright not available: {exc}"}]

    candidate_urls = [final_url]
    if "/photo/" in final_url:
        candidate_urls.append(final_url.replace("/photo/", "/video/"))

    attempts: list[dict[str, Any]] = []
    contexts = [
        ("desktop", {"viewport": {"width": 1280, "height": 900}, "user_agent": UA["User-Agent"]}),
        (
            "mobile",
            {
                "viewport": {"width": 390, "height": 844},
                "is_mobile": True,
                "has_touch": True,
                "user_agent": MOBILE_UA["User-Agent"],
            },
        ),
    ]

    async with async_playwright() as p:
        for candidate_url in candidate_urls:
            for context_name, context_kwargs in contexts:
                browser = await p.chromium.launch(headless=True)
                try:
                    context = await browser.new_context(**context_kwargs)
                    page = await context.new_page()
                    captured_item_responses: list[dict[str, Any]] = []

                    async def on_response(resp):
                        if "/api/item/detail/" not in resp.url:
                            return
                        try:
                            body = await resp.text()
                        except Exception as exc:  # pragma: no cover - best-effort network probing
                            captured_item_responses.append(
                                {
                                    "url": resp.url,
                                    "status": resp.status,
                                    "error": str(exc),
                                }
                            )
                            return
                        captured_item_responses.append(
                            {
                                "url": resp.url,
                                "status": resp.status,
                                "content_type": resp.headers.get("content-type"),
                                "body": body,
                            }
                        )

                    page.on("response", on_response)

                    try:
                        await page.goto(candidate_url, wait_until="domcontentloaded", timeout=90000)
                    except Exception as exc:
                        attempts.append(
                            {
                                "candidate_url": candidate_url,
                                "context": context_name,
                                "error": str(exc),
                            }
                        )
                        await context.close()
                        continue

                    try:
                        await page.wait_for_load_state("networkidle", timeout=15000)
                    except Exception:
                        pass

                    await page.wait_for_timeout(2500)
                    page_html = await page.content()
                    blocked_marker = detect_blocked_page(page_html)

                    roots = extract_json_roots_from_html(page_html)
                    for source_name, root in roots:
                        payload = extract_post_payload_from_tree(root)
                        if payload is None:
                            stats_only = extract_stats_from_tree(root)
                            if stats_only is not None:
                                payload = {"stats": stats_only}
                        if payload is not None:
                            payload["browser_source"] = source_name
                            payload["browser_context"] = context_name
                            payload["browser_url"] = candidate_url
                            if blocked_marker:
                                payload["browser_blocked_marker"] = blocked_marker
                            await context.close()
                            return payload, attempts

                    for response_info in captured_item_responses:
                        body = response_info.get("body") or ""
                        if not body:
                            continue
                        try:
                            root = json.loads(body)
                        except json.JSONDecodeError:
                            continue
                        payload = extract_post_payload_from_tree(root)
                        if payload is None:
                            stats_only = extract_stats_from_tree(root)
                            if stats_only is not None:
                                payload = {"stats": stats_only}
                        if payload is not None:
                            payload["browser_source"] = "/api/item/detail/"
                            payload["browser_context"] = context_name
                            payload["browser_url"] = candidate_url
                            payload["browser_response_status"] = response_info.get("status")
                            if blocked_marker:
                                payload["browser_blocked_marker"] = blocked_marker
                            await context.close()
                            return payload, attempts

                    attempts.append(
                        {
                            "candidate_url": candidate_url,
                            "context": context_name,
                            "blocked_marker": blocked_marker,
                            "item_response_count": len(captured_item_responses),
                        }
                    )
                    await context.close()
                finally:
                    await browser.close()

    return None, attempts


def download_images(session: requests.Session, image_urls: list[str], out_dir: Path, max_images: int) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[str] = []

    for index, url in enumerate(image_urls[:max_images], 1):
        response = session.get(url, timeout=60)
        response.raise_for_status()
        path = out_dir / f"slide_{index:02d}.jpg"
        path.write_bytes(response.content)
        saved.append(str(path))

    return saved


def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve and inspect a TikTok post from a short link or canonical URL.")
    parser.add_argument("source", help="TikTok short link, canonical post URL, or item ID")
    parser.add_argument("--download-dir", help="Directory to save photomode images")
    parser.add_argument("--max-images", type=int, default=0, help="Maximum number of photomode images to download")
    parser.add_argument(
        "--no-browser-fallback",
        action="store_true",
        help="Skip the heavier browser-based fallback when the embed payload is missing or sparse.",
    )
    args = parser.parse_args()

    session = make_session()
    source = args.source
    final_url = source

    if re.match(r"^https?://", source) or source.startswith("www.") or source.startswith("vt.tiktok.com"):
        final_url = resolve_final_url(session, source)

    item_id = extract_item_id(final_url) or extract_item_id(source)
    if not item_id:
        raise SystemExit("Could not determine the TikTok item ID from the source URL.")

    payload: dict[str, Any] = {}
    browser_attempts: list[dict[str, Any]] = []
    embed_error: str | None = None

    try:
        embed_html = fetch_embed_page(session, item_id)
        payload = parse_embed_payload(embed_html)
    except Exception as exc:
        embed_error = str(exc)

    if (not payload.get("stats") or payload.get("stats", {}).get("playCount") is None) and not args.no_browser_fallback:
        browser_payload, browser_attempts = asyncio.run(fetch_browser_payload(item_id, final_url))
        if browser_payload:
            payload = merge_payload(payload, browser_payload)

    result = {
        "source": source,
        "final_url": final_url,
        "embed_url": f"https://www.tiktok.com/embed/v2/{item_id}",
        "item_id": item_id,
        "canonical_id": payload.get("item_id") or item_id,
        "post_type": payload.get("post_type"),
        "caption": payload.get("caption"),
        "created_at_utc": payload.get("created_at_utc"),
        "author": payload.get("author"),
        "author_stats": payload.get("author_stats"),
        "music": payload.get("music"),
        "hashtags": payload.get("hashtags"),
        "stats": payload.get("stats"),
        "image_count": payload.get("image_count"),
        "image_urls": payload.get("image_urls"),
        "video_urls": payload.get("video_urls"),
    }

    if embed_error:
        result["embed_error"] = embed_error
    if browser_attempts:
        result["browser_attempts"] = browser_attempts
    if payload.get("browser_source"):
        result["browser_source"] = payload.get("browser_source")
    if payload.get("browser_context"):
        result["browser_context"] = payload.get("browser_context")
    if payload.get("browser_url"):
        result["browser_url"] = payload.get("browser_url")
    if payload.get("browser_blocked_marker"):
        result["browser_blocked_marker"] = payload.get("browser_blocked_marker")
    if payload.get("browser_response_status") is not None:
        result["browser_response_status"] = payload.get("browser_response_status")

    if args.download_dir and payload.get("image_urls"):
        saved = download_images(
            session,
            payload["image_urls"],
            Path(args.download_dir),
            max_images=args.max_images or len(payload["image_urls"]),
        )
        result["downloaded_images"] = saved

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
