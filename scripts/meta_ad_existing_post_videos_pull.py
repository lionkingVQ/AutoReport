#!/usr/bin/env python3
"""Pull Meta ad videos from existing-post ad previews.

This is the fallback for ads whose creative points at an existing creator
post. In that shape the normal creative object often has no object_story_spec,
and the library video id is not readable with an ads token. The ad preview
iframe can still render the ad, so this script opens that preview with
Playwright, captures media URLs requested by Chromium, and downloads the MP4.

The script intentionally avoids writing preview HTML to disk because the iframe
URL can contain signed parameters. Logs redact the configured access token.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any


if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
DEFAULT_CONFIG = ROOT / "config" / "meta-credentials.json"
DEFAULT_API_VERSION = "v23.0"
GRAPH_BASE_URL = "https://graph.facebook.com"
DEFAULT_FORMATS = ("MOBILE_FEED_STANDARD", "INSTAGRAM_STANDARD")
MIN_VIDEO_BYTES = 50_000
USER_AGENT = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
    "Mobile/15E148 Safari/604.1"
)


class SafeError(RuntimeError):
    pass


class GraphError(SafeError):
    pass


class IframeParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.src = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.src or tag.lower() != "iframe":
            return
        for key, value in attrs:
            if key.lower() == "src" and value:
                self.src = html.unescape(value)
                return


@dataclass
class Candidate:
    url: str
    source: str
    content_type: str = ""
    status: int = 0
    content_length: str = ""
    response: Any | None = None


def log(message: str) -> None:
    print(message, flush=True)


def compact(text: str, limit: int = 1200) -> str:
    return text if len(text) <= limit else text[:limit] + "...[truncated]"


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Meta credentials file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not data.get("access_token"):
        raise SystemExit(f"{path} missing access_token")
    return data


class GraphClient:
    def __init__(self, token: str, *, api_version: str, timeout: int = 120) -> None:
        self.token = token
        self.api_version = api_version.strip().strip("/")
        self.timeout = timeout

    def redact(self, text: str) -> str:
        out = str(text or "")
        if self.token:
            out = out.replace(self.token, "[REDACTED]")
        out = re.sub(r"access_token=[^&\s'\"]+", "access_token=[REDACTED]", out)
        return out

    def get(self, node: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        query = urllib.parse.urlencode(
            {
                "access_token": self.token,
                **{k: v for k, v in (params or {}).items() if v not in ("", None)},
            }
        )
        url = f"{GRAPH_BASE_URL}/{self.api_version}/{node.lstrip('/')}"
        if query:
            url = f"{url}?{query}"
        request = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                text = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise GraphError(f"HTTP {exc.code}: {compact(self.redact(body))}") from exc
        except urllib.error.URLError as exc:
            raise GraphError(self.redact(str(exc))) from exc

        try:
            payload = json.loads(text) if text else {}
        except ValueError as exc:
            raise GraphError(f"non-json response: {compact(self.redact(text))}") from exc
        if isinstance(payload, dict) and payload.get("error"):
            raise GraphError(compact(self.redact(json.dumps(payload, ensure_ascii=False))))
        return payload if isinstance(payload, dict) else {}


def import_product_helpers():
    sys.path.insert(0, str(SCRIPTS))
    from product import raw_dir  # noqa: PLC0415

    return raw_dir


def parse_ids(values: list[str] | None) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for raw in values or []:
        for item in str(raw).split(","):
            ad_id = item.strip()
            if ad_id and ad_id not in seen:
                seen.add(ad_id)
                out.append(ad_id)
    return out


def latest_snapshot(base: Path, product: str) -> Path:
    candidates = sorted(base.glob(f"meta_creative_snapshot_{product}_*.csv"))
    if not candidates:
        raise SystemExit(f"No creative snapshot found in {base}")
    return candidates[-1]


def load_rows(snapshot: Path) -> list[dict[str, str]]:
    with snapshot.open("r", encoding="utf-8-sig", newline="") as handle:
        return [row for row in csv.DictReader(handle) if row.get("ad_id")]


def preview_body(client: GraphClient, ad_id: str, ad_format: str) -> str:
    payload = client.get(f"{ad_id}/previews", {"ad_format": ad_format})
    data = payload.get("data") if isinstance(payload.get("data"), list) else []
    if not data or not isinstance(data[0], dict):
        raise GraphError("preview returned no data rows")
    body = str(data[0].get("body") or "")
    if not body:
        raise GraphError("preview body is empty")
    return body


def iframe_src(body: str) -> str:
    parser = IframeParser()
    parser.feed(body)
    return parser.src


def redact_url(url: str, token: str = "") -> str:
    out = str(url or "")
    if token:
        out = out.replace(token, "[REDACTED]")
    out = re.sub(r"access_token=[^&\s'\"]+", "access_token=[REDACTED]", out)
    return out


def is_media_candidate(url: str, content_type: str = "") -> bool:
    low_url = url.lower()
    low_type = content_type.lower()
    if low_url.startswith(("blob:", "data:")):
        return False
    if "video" in low_type or "mpegurl" in low_type or "application/vnd.apple.mpegurl" in low_type:
        return True
    media_tokens = (
        ".mp4",
        ".m4v",
        ".m3u8",
        "video_redirect",
        "video-",
        "/v/t42.",
        "/v/t50.",
        "cdninstagram.com",
        "fbcdn.net",
    )
    if any(token in low_url for token in media_tokens) and not any(
        ext in low_url for ext in (".jpg", ".jpeg", ".png", ".webp", ".gif")
    ):
        return True
    return False


def add_candidate(candidates: list[Candidate], seen: set[str], candidate: Candidate) -> None:
    if not candidate.url or candidate.url in seen:
        return
    seen.add(candidate.url)
    candidates.append(candidate)


def collect_frame_resources(page: Any, candidates: list[Candidate], seen: set[str]) -> None:
    script = """
    () => {
      const urls = [];
      for (const item of performance.getEntriesByType('resource')) {
        if (item && item.name) urls.push(item.name);
      }
      for (const video of document.querySelectorAll('video')) {
        if (video.currentSrc) urls.push(video.currentSrc);
        if (video.src) urls.push(video.src);
        for (const source of video.querySelectorAll('source')) {
          if (source.src) urls.push(source.src);
        }
      }
      return urls;
    }
    """
    for frame in page.frames:
        try:
            urls = frame.evaluate(script)
        except Exception:
            continue
        for url in urls or []:
            if is_media_candidate(str(url)):
                add_candidate(candidates, seen, Candidate(url=str(url), source="dom/performance"))


def poke_video_playback(page: Any) -> None:
    play_script = """
    () => {
      for (const video of document.querySelectorAll('video')) {
        video.muted = true;
        video.play().catch(() => {});
      }
    }
    """
    for frame in page.frames:
        try:
            frame.evaluate(play_script)
        except Exception:
            pass
    for x, y in ((210, 420), (210, 650), (120, 420), (300, 420)):
        try:
            page.mouse.click(x, y)
            page.wait_for_timeout(700)
        except Exception:
            pass


def capture_candidates(
    *,
    body: str,
    wait_ms: int,
    headful: bool,
    screenshot: Path | None,
    token: str,
) -> tuple[list[Candidate], list[str]]:
    try:
        from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise SafeError("Playwright is missing. Run: pip install -r requirements.txt") from exc

    candidates: list[Candidate] = []
    failures: list[str] = []
    seen: set[str] = set()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=not headful)
        try:
            context = browser.new_context(
                user_agent=USER_AGENT,
                viewport={"width": 420, "height": 900},
                device_scale_factor=2,
                is_mobile=True,
                has_touch=True,
                locale="en-US",
            )
            page = context.new_page()

            def on_response(response: Any) -> None:
                url = response.url
                headers = response.headers
                ctype = headers.get("content-type", "")
                if is_media_candidate(url, ctype):
                    add_candidate(
                        candidates,
                        seen,
                        Candidate(
                            url=url,
                            source="network",
                            content_type=ctype,
                            status=response.status,
                            content_length=headers.get("content-length", ""),
                            response=response,
                        ),
                    )

            def on_request_failed(request: Any) -> None:
                url = request.url
                if not is_media_candidate(url):
                    return
                failure = request.failure or {}
                if isinstance(failure, dict):
                    reason = failure.get("errorText", "request failed")
                else:
                    reason = str(failure or "request failed")
                failures.append(f"{redact_url(url, token)} :: {reason}")

            page.on("response", on_response)
            page.on("requestfailed", on_request_failed)
            page.set_content(body, wait_until="domcontentloaded", timeout=30_000)
            try:
                page.wait_for_load_state("networkidle", timeout=12_000)
            except PlaywrightTimeoutError:
                failures.append("preview did not reach networkidle within 12s")
            poke_video_playback(page)
            page.wait_for_timeout(wait_ms)
            collect_frame_resources(page, candidates, seen)
            if screenshot:
                screenshot.parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(screenshot), full_page=False, animations="disabled", caret="hide")
            return candidates, failures
        finally:
            browser.close()


def validate_mp4(path: Path) -> tuple[bool, str]:
    if not path.exists():
        return False, "file missing"
    size = path.stat().st_size
    if size < MIN_VIDEO_BYTES:
        return False, f"file too small ({size} bytes)"
    with path.open("rb") as handle:
        head = handle.read(4096)
    if b"ftyp" not in head and b"moov" not in head and b"mdat" not in head:
        return False, "download does not look like mp4"
    return True, f"{size} bytes"


def download_direct(url: str, dest: Path, *, referer: str = "", timeout: int = 60) -> tuple[bool, str]:
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    tmp.unlink(missing_ok=True)
    headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    if referer:
        headers["Referer"] = referer
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response, tmp.open("wb") as handle:
            while True:
                chunk = response.read(1024 * 512)
                if not chunk:
                    break
                handle.write(chunk)
    except Exception as exc:
        tmp.unlink(missing_ok=True)
        return False, str(exc)
    ok, note = validate_mp4(tmp)
    if not ok:
        tmp.unlink(missing_ok=True)
        return False, note
    tmp.replace(dest)
    return True, note


def download_response_body(candidate: Candidate, dest: Path) -> tuple[bool, str]:
    if candidate.response is None:
        return False, "no Playwright response object"
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    tmp.unlink(missing_ok=True)
    try:
        body = candidate.response.body()
    except Exception as exc:
        return False, str(exc)
    try:
        tmp.write_bytes(body)
    except OSError as exc:
        tmp.unlink(missing_ok=True)
        return False, str(exc)
    ok, note = validate_mp4(tmp)
    if not ok:
        tmp.unlink(missing_ok=True)
        return False, note
    tmp.replace(dest)
    return True, note


def download_hls(url: str, dest: Path, *, referer: str = "") -> tuple[bool, str]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return False, "ffmpeg not found"
    tmp = dest.with_suffix(dest.suffix + ".tmp.mp4")
    tmp.unlink(missing_ok=True)
    headers = f"User-Agent: {USER_AGENT}\r\n"
    if referer:
        headers += f"Referer: {referer}\r\n"
    cmd = [
        ffmpeg,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-headers",
        headers,
        "-i",
        url,
        "-c",
        "copy",
        str(tmp),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=360)
    if result.returncode != 0:
        tmp.unlink(missing_ok=True)
        return False, compact(result.stderr.strip() or result.stdout.strip() or f"ffmpeg exit {result.returncode}")
    ok, note = validate_mp4(tmp)
    if not ok:
        tmp.unlink(missing_ok=True)
        return False, note
    tmp.replace(dest)
    return True, note


def save_first_working_candidate(
    candidates: list[Candidate],
    dest: Path,
    *,
    referer: str,
    token: str,
) -> tuple[bool, str, str]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []

    def priority(item: tuple[int, Candidate]) -> tuple[int, int]:
        index, candidate = item
        low_url = candidate.url.lower()
        low_type = candidate.content_type.lower()
        if "video" in low_type and ".mp4" in low_url:
            return (0, index)
        if ".mp4" in low_url:
            return (1, index)
        if ".m3u8" in low_url or "mpegurl" in low_type:
            return (2, index)
        if "video" in low_type:
            return (3, index)
        return (4, index)

    for original_index, candidate in sorted(enumerate(candidates, 1), key=priority):
        low_url = candidate.url.lower()
        if ".m3u8" in low_url or "mpegurl" in candidate.content_type.lower():
            ok, note = download_hls(candidate.url, dest, referer=referer)
            method = "ffmpeg_hls"
        else:
            ok, note = download_direct(candidate.url, dest, referer=referer)
            method = "direct"
            if not ok and candidate.response is not None:
                ok, note = download_response_body(candidate, dest)
                method = "playwright_response_body"
        if ok:
            return True, f"{method}; candidate={original_index}; {note}", candidate.url
        errors.append(
            f"candidate={original_index} source={candidate.source} status={candidate.status or '-'} "
            f"type={candidate.content_type or '-'} error={compact(note, 220)} "
            f"url={redact_url(candidate.url, token)[:260]}"
        )
    return False, " | ".join(errors[:6]) if errors else "no candidates captured", ""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Download existing-post Meta ad videos through ad preview iframes.")
    parser.add_argument("--product", required=True, help="Product code, e.g. AA.")
    parser.add_argument("--ad-id", action="append", help="Ad id to fetch. Can be repeated or comma-separated.")
    parser.add_argument("--snapshot", help="Creative snapshot CSV. Default: latest product snapshot.")
    parser.add_argument("--out-dir", help="Output dir. Default: Raw Data/UA/Paid Ads/Meta/creative_videos.")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="Meta credentials JSON.")
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION, help=f"Graph API version. Default {DEFAULT_API_VERSION}.")
    parser.add_argument(
        "--preview-format",
        action="append",
        help="Preview ad_format. Can be repeated or comma-separated. Default: MOBILE_FEED_STANDARD,INSTAGRAM_STANDARD.",
    )
    parser.add_argument("--wait-ms", type=int, default=15_000, help="Extra wait after preview load. Default 15000.")
    parser.add_argument("--headful", action="store_true", help="Open Chromium visibly for debugging.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing MP4 files.")
    parser.add_argument("--screenshot-dir", help="Optional folder for preview screenshots.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    product = str(args.product or "").strip().upper()
    if not product:
        raise SystemExit("--product is required")
    raw_dir = import_product_helpers()
    base = raw_dir("UA", "Paid Ads", code=product)
    snapshot = Path(args.snapshot) if args.snapshot else latest_snapshot(base, product)
    out_dir = Path(args.out_dir) if args.out_dir else base / "Meta" / "creative_videos"
    if not out_dir.is_absolute():
        out_dir = (ROOT / out_dir).resolve()
    screenshot_dir = Path(args.screenshot_dir) if args.screenshot_dir else None
    if screenshot_dir and not screenshot_dir.is_absolute():
        screenshot_dir = (ROOT / screenshot_dir).resolve()

    requested_ids = parse_ids(args.ad_id)
    rows = load_rows(snapshot)
    if requested_ids:
        wanted = set(requested_ids)
        rows = [row for row in rows if row.get("ad_id") in wanted]
        missing_from_snapshot = [ad_id for ad_id in requested_ids if ad_id not in {row.get("ad_id") for row in rows}]
        if missing_from_snapshot:
            raise SystemExit(f"Ad id(s) not found in snapshot: {', '.join(missing_from_snapshot)}")
    else:
        rows = [row for row in rows if not (out_dir / f"{row.get('ad_id')}.mp4").exists()]

    formats = parse_ids(args.preview_format) or list(DEFAULT_FORMATS)
    creds = load_credentials(Path(args.config))
    token = str(creds["access_token"])
    client = GraphClient(token, api_version=str(args.api_version))
    log(f"Snapshot: {snapshot.relative_to(ROOT) if snapshot.is_absolute() and ROOT in snapshot.parents else snapshot}")
    log(f"Output: {out_dir.relative_to(ROOT) if out_dir.is_absolute() and ROOT in out_dir.parents else out_dir}")
    log(f"Ads to fetch: {len(rows)} formats={','.join(formats)}")

    ok_count = 0
    failures: list[tuple[str, str]] = []
    for index, row in enumerate(rows, 1):
        ad_id = str(row.get("ad_id") or "").strip()
        ad_name = str(row.get("ad_name") or "").strip()
        dest = out_dir / f"{ad_id}.mp4"
        if dest.exists() and dest.stat().st_size >= MIN_VIDEO_BYTES and not args.force:
            ok_count += 1
            log(f"[{index}/{len(rows)}] {ad_id} {ad_name} -> cached ({dest.stat().st_size} bytes)")
            continue

        ad_errors: list[str] = []
        ad_ok = False
        for preview_format in formats:
            try:
                body = preview_body(client, ad_id, preview_format)
            except GraphError as exc:
                ad_errors.append(f"{preview_format}: preview failed: {exc}")
                continue
            src = iframe_src(body)
            if not src:
                ad_errors.append(f"{preview_format}: preview body has no iframe")
            screenshot = screenshot_dir / f"{ad_id}_{preview_format}.png" if screenshot_dir else None
            try:
                candidates, render_failures = capture_candidates(
                    body=body,
                    wait_ms=max(0, int(args.wait_ms)),
                    headful=bool(args.headful),
                    screenshot=screenshot,
                    token=token,
                )
            except SafeError as exc:
                ad_errors.append(f"{preview_format}: render failed: {exc}")
                continue
            if render_failures:
                ad_errors.extend(f"{preview_format}: {item}" for item in render_failures[:3])
            ok, note, used_url = save_first_working_candidate(candidates, dest, referer=src, token=token)
            if ok:
                ok_count += 1
                ad_ok = True
                log(
                    f"[{index}/{len(rows)}] {ad_id} {ad_name} -> ok "
                    f"format={preview_format} candidates={len(candidates)} {note}"
                )
                if used_url:
                    log(f"  media_url={redact_url(used_url, token)[:300]}")
                break
            ad_errors.append(f"{preview_format}: download failed: {note}")
            time.sleep(0.5)

        if not ad_ok:
            detail = " || ".join(ad_errors) if ad_errors else "no route attempted"
            failures.append((ad_id, detail))
            log(f"[{index}/{len(rows)}] {ad_id} {ad_name} -> failed: {detail}")

    log(f"Done: ok={ok_count}/{len(rows)} failed={len(failures)}")
    for ad_id, detail in failures:
        log(f"FAIL {ad_id}: {detail}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
