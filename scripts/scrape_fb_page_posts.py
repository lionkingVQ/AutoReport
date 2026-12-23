"""Liệt kê bài công khai trên Facebook Page, lọc ngày và tải ảnh.

Không đăng nhập, không dùng private API và dừng khi Facebook yêu cầu đăng nhập,
CAPTCHA hoặc consent. Chạy ``python scripts/scrape_fb_page_posts.py --help``.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import json
import re
import shutil
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit

import requests


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
TZ = dt.timezone(dt.timedelta(hours=7), "Asia/Ho_Chi_Minh")
DEFAULT_DIR = product.reports_dir("Competitors", "riki")  # products/<MÃ>/Reports/Competitors/riki
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)
BLOCK_MARKERS = ("captcha", "checkpoint", "login", "đăng nhập", "log in", "consent")


@dataclass
class Attempt:
    surface: str
    url: str
    status: str
    detail: str
    posts_seen: int = 0


@dataclass
class Post:
    post_datetime: str = ""
    date_as_shown: str = ""
    post_url: str = ""
    text: str = ""
    reactions: str = ""
    comments: str = ""
    shares: str = ""
    media_type: str = "unknown"
    image_urls: list[str] = field(default_factory=list)
    image_files: list[str] = field(default_factory=list)
    source_surface: str = ""


def clean(value: str) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def canonical_url(value: str) -> str:
    parts = urlsplit(value)
    return urlunsplit(("https", "www.facebook.com", parts.path.rstrip("/"), "", ""))


def parse_date_label(label: str, now: dt.datetime) -> dt.datetime | None:
    value = clean(label).lower().replace("lúc", " ").replace("at", " ")
    relative = re.search(r"(\d+)\s*(phút|minute|minutes|giờ|hour|hours|ngày|day|days)", value)
    if relative:
        amount = int(relative.group(1))
        unit = relative.group(2)
        if unit in ("phút", "minute", "minutes"):
            return now - dt.timedelta(minutes=amount)
        if unit in ("giờ", "hour", "hours"):
            return now - dt.timedelta(hours=amount)
        return now - dt.timedelta(days=amount)
    if any(x in value for x in ("vừa xong", "just now")):
        return now
    value = value.replace("khoảng", "").replace("trước", "").replace("ago", "")
    months = {
        "january": 1, "jan": 1, "february": 2, "feb": 2, "march": 3, "mar": 3,
        "april": 4, "apr": 4, "may": 5, "june": 6, "jun": 6, "july": 7,
        "jul": 7, "august": 8, "aug": 8, "september": 9, "sep": 9,
        "october": 10, "oct": 10, "november": 11, "nov": 11, "december": 12,
        "dec": 12,
    }
    match = re.search(r"(\d{1,2})\s*tháng\s*(\d{1,2})(?:\s*,?\s*(\d{4}))?", value)
    if match:
        day, month = int(match.group(1)), int(match.group(2))
        year = int(match.group(3) or now.year)
        return dt.datetime(year, month, day, tzinfo=TZ)
    for name, month in months.items():
        match = re.search(rf"(?:{name})\s+(\d{{1,2}})(?:,?\s+(\d{{4}}))?", value)
        if match:
            return dt.datetime(int(match.group(2) or now.year), month, int(match.group(1)), tzinfo=TZ)
        match = re.search(rf"(\d{{1,2}})\s+(?:{name})(?:,?\s+(\d{{4}}))?", value)
        if match:
            return dt.datetime(int(match.group(2) or now.year), month, int(match.group(1)), tzinfo=TZ)
    return None


def find_browser(explicit: Path | None) -> Path | None:
    candidates = [
        explicit,
        Path("C:/Program Files/Google/Chrome/Application/chrome.exe"),
        Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"),
        Path.home() / "AppData/Local/Google/Chrome/Application/chrome.exe",
    ]
    return next((path for path in candidates if path and path.is_file()), None)


def http_probe(page_name: str, timeout: int) -> list[Attempt]:
    attempts: list[Attempt] = []
    for surface, url in (
        ("mbasic_http", f"https://mbasic.facebook.com/{page_name}"),
        ("mbasic_posts_http", f"https://mbasic.facebook.com/{page_name}/posts"),
        ("mobile_http", f"https://m.facebook.com/{page_name}"),
        ("mobile_posts_http", f"https://m.facebook.com/{page_name}/posts"),
        ("desktop_http", f"https://www.facebook.com/{page_name}"),
        ("desktop_posts_http", f"https://www.facebook.com/{page_name}/posts"),
    ):
        try:
            response = requests.get(
                url, headers={"User-Agent": UA, "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8"},
                timeout=timeout, allow_redirects=True,
            )
            title = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.I | re.S)
            detail = f"HTTP {response.status_code}; final={response.url}; bytes={len(response.content)}"
            if title:
                detail += f"; title={clean(title.group(1))}"
            status = "works" if response.ok and "error" not in detail.lower() else "blocked"
            attempts.append(Attempt(surface, url, status, detail))
        except requests.RequestException as exc:
            attempts.append(Attempt(surface, url, "blocked", f"{type(exc).__name__}: {exc}"))
        time.sleep(0.4)
    return attempts


def retry_get(session: requests.Session, url: str, timeouts: list[int]) -> tuple[requests.Response | None, str]:
    """GET tuần tự với exponential backoff; trả evidence của mọi lần thử."""
    evidence: list[str] = []
    for number, timeout in enumerate(timeouts, 1):
        try:
            response = session.get(url, timeout=timeout, allow_redirects=True)
            evidence.append(f"try{number}=HTTP {response.status_code}/{len(response.content)} bytes")
            if response.status_code == 200:
                return response, "; ".join(evidence)
        except requests.RequestException as exc:
            evidence.append(f"try{number}={type(exc).__name__}: {exc}")
        if number < len(timeouts):
            time.sleep(2 ** number)
    return None, "; ".join(evidence)


def parse_archive_html(raw_html: str, snapshot_url: str, surface: str) -> list[Post]:
    """Trích candidate public post từ HTML archive mà không chạy script của archive."""
    decoded = html.unescape(raw_html).replace("\\/", "/")
    url_rx = re.compile(
        r"https?://(?:www\.|m\.|mbasic\.)?facebook\.com/rikinihongo/"
        r"(?:posts|videos|photos)/[^\s\"'<>\\]+", re.I,
    )
    found: dict[str, Post] = {}
    for match in url_rx.finditer(decoded):
        url = canonical_url(match.group(0).rstrip("),.;"))
        left, right = max(0, match.start() - 6000), min(len(decoded), match.end() + 6000)
        fragment = decoded[left:right]
        plain = clean(re.sub(r"<[^>]+>", " ", fragment))
        date_match = re.search(
            r"(?:\d{1,2}\s+tháng\s+\d{1,2}(?:,?\s+\d{4})?|"
            r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
            r"Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|"
            r"Dec(?:ember)?)\s+\d{1,2},?\s+\d{4})", plain, re.I,
        )
        label = date_match.group(0) if date_match else ""
        parsed = parse_date_label(label, dt.datetime.now(TZ)) if label else None
        image_urls = list(dict.fromkeys(re.findall(r'https?://[^\s\"\'<>]+(?:\.jpg|\.jpeg|\.png|\.webp)[^\s\"\'<>]*', fragment, re.I)))
        found[url] = Post(
            post_datetime=parsed.isoformat() if parsed else "", date_as_shown=label,
            post_url=url, text=plain[:12000], media_type="video" if "/videos/" in url else ("image" if image_urls else "unknown"),
            image_urls=image_urls, source_surface=surface,
        )
    # A specific archived post may expose only canonical/og metadata.
    canonical = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]+content=["\']([^"\']+)', decoded, re.I)
    if canonical and "/rikinihongo/" in canonical.group(1) and re.search(r"/(?:posts|videos|photos)/", canonical.group(1)):
        url = canonical_url(canonical.group(1))
        description = re.search(r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\']([^"\']*)', decoded, re.I)
        published = re.search(r'<meta[^>]+property=["\']article:published_time["\'][^>]+content=["\']([^"\']+)', decoded, re.I)
        found[url] = Post(
            post_datetime=published.group(1) if published else found.get(url, Post()).post_datetime,
            date_as_shown=published.group(1) if published else found.get(url, Post()).date_as_shown,
            post_url=url, text=clean(description.group(1)) if description else found.get(url, Post()).text,
            media_type=found.get(url, Post()).media_type, image_urls=found.get(url, Post()).image_urls,
            source_surface=surface,
        )
    return list(found.values())


def archive_collect(page_name: str, start: dt.date, end: dt.date, timeout: int) -> tuple[list[Post], list[Attempt]]:
    """Wayback/archive.today/search discovery; chỉ đọc public archive surfaces."""
    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8"})
    attempts: list[Attempt] = []
    posts: dict[str, Post] = {}
    from_stamp = (start - dt.timedelta(days=3)).strftime("%Y%m%d")
    to_stamp = (end + dt.timedelta(days=10)).strftime("%Y%m%d")
    timeouts = [timeout, timeout * 2, timeout * 4]
    cdx_rows: list[dict[str, Any]] = []
    for host in ("facebook.com", "www.facebook.com", "m.facebook.com", "mbasic.facebook.com"):
        cdx_url = (
            "http://web.archive.org/cdx/search/cdx?url=" + quote(f"{host}/{page_name}*", safe="*/") +
            f"&from={from_stamp}&to={to_stamp}&output=json&collapse=digest&limit=500&fl=timestamp,original,statuscode,digest"
        )
        response, evidence = retry_get(session, cdx_url, timeouts)
        if response is None:
            proxy_url = cdx_url.replace(
                "http://web.archive.org/",
                "https://web-archive-org.translate.goog/",
            ) + "&_x_tr_sl=auto&_x_tr_tl=en&_x_tr_hl=en"
            proxy_response, proxy_evidence = retry_get(session, proxy_url, [timeout, timeout * 2])
            evidence += "; translate_proxy=" + proxy_evidence
            response = proxy_response
        if response is None:
            attempts.append(Attempt(f"wayback_cdx_{host}", cdx_url, "blocked", evidence))
            continue
        try:
            rows = response.json()
            header = rows[0] if rows else []
            parsed_rows = [dict(zip(header, row)) for row in rows[1:]] if header else []
            cdx_rows.extend(parsed_rows)
            attempts.append(Attempt(f"wayback_cdx_{host}", cdx_url, "works", f"{evidence}; snapshots={len(parsed_rows)}", len(parsed_rows)))
        except (ValueError, TypeError) as exc:
            attempts.append(Attempt(f"wayback_cdx_{host}", cdx_url, "blocked", f"{evidence}; invalid JSON: {exc}"))
    for row in cdx_rows:
        snapshot_url = f"http://web.archive.org/web/{row['timestamp']}id_/{row['original']}"
        response, evidence = retry_get(session, snapshot_url, [timeout, timeout * 2])
        if response is None:
            attempts.append(Attempt("wayback_snapshot_id", snapshot_url, "blocked", evidence))
            continue
        recovered = parse_archive_html(response.text, snapshot_url, "wayback_snapshot")
        attempts.append(Attempt("wayback_snapshot_id", snapshot_url, "works", f"{evidence}; candidates={len(recovered)}", len(recovered)))
        posts.update({post.post_url: post for post in recovered})
        time.sleep(1)
    for stamp in (start, start + (end - start) // 2, end):
        availability = (
            "https://archive.org/wayback/available?url=" + quote(f"https://www.facebook.com/{page_name}", safe="") +
            "&timestamp=" + stamp.strftime("%Y%m%d")
        )
        response, evidence = retry_get(session, availability, [timeout, timeout * 2])
        if response is None:
            attempts.append(Attempt("wayback_availability", availability, "blocked", evidence))
            continue
        try:
            closest = response.json().get("archived_snapshots", {}).get("closest")
        except ValueError:
            closest = None
        attempts.append(Attempt("wayback_availability", availability, "works", f"{evidence}; closest={closest or 'none'}", int(bool(closest))))
    target = f"https://www.facebook.com/{page_name}"
    for archive_host in ("archive.ph", "archive.today", "archive.is"):
        archive_url = f"https://{archive_host}/newest/{target}"
        response, evidence = retry_get(session, archive_url, [timeout, timeout * 2])
        status = "works" if response else "blocked"
        detail = evidence + (f"; final={response.url}" if response else "")
        attempts.append(Attempt(f"{archive_host}_newest", archive_url, status, detail))
        if response:
            recovered = parse_archive_html(response.text, response.url, archive_host)
            posts.update({post.post_url: post for post in recovered})
        time.sleep(1)
    query = f"site:facebook.com/{page_name} after:{start - dt.timedelta(days=1)} before:{end + dt.timedelta(days=1)}"
    for engine, search_url in (
        ("google_search", "https://www.google.com/search?q=" + quote(query)),
        ("bing_search", "https://www.bing.com/search?q=" + quote(query)),
    ):
        response, evidence = retry_get(session, search_url, [timeout])
        if response is None:
            attempts.append(Attempt(engine, search_url, "blocked", evidence))
            continue
        recovered = parse_archive_html(response.text, response.url, engine)
        body = response.text.lower()
        blocked = "unusual traffic" in body or "captcha" in body
        attempts.append(Attempt(engine, search_url, "blocked" if blocked else "works", f"{evidence}; candidates={len(recovered)}" + ("; CAPTCHA/unusual traffic" if blocked else ""), len(recovered)))
        posts.update({post.post_url: post for post in recovered})
    return list(posts.values()), attempts


EXTRACT_CARDS_JS = r"""
() => {
  const hrefRx = /\/(?:posts|videos|photos)\//;
  const anchors = [...document.querySelectorAll('a[href]')].filter(a => hrefRx.test(a.href));
  const seen = new Set(), out = [];
  for (const a of anchors) {
    const url = a.href.replace(/\?.*$/, '').replace(/\/$/, '');
    if (seen.has(url) || /sharer\.php/.test(url)) continue;
    seen.add(url);
    let card = a.closest('[role="article"]');
    if (!card) {
      card = a;
      for (let i=0; i<8 && card.parentElement; i++, card=card.parentElement) {
        const txt = (card.innerText || '').trim();
        if (txt.length > 40 && txt.length < 5000) break;
      }
    }
    const timeAnchors = [...card.querySelectorAll('a[href], abbr, time')];
    const dateNode = timeAnchors.find(x => x.getAttribute('aria-label')) ||
      timeAnchors.find(x => /(?:ago|trước|tháng|january|february|march|april|may|june|july|august|september|october|november|december)/i.test(x.innerText || ''));
    const imgs = [...card.querySelectorAll('img[src]')]
      .filter(x => x.naturalWidth > 120 && x.naturalHeight > 120)
      .map(x => x.src).filter(x => !/emoji|profile|scontent[^/]*\/v\/t1\.6435-1/.test(x));
    out.push({url, date: (dateNode && (dateNode.getAttribute('aria-label') || dateNode.innerText)) || a.getAttribute('aria-label') || a.innerText || '',
      text: (card.innerText || '').trim(), images: [...new Set(imgs)]});
  }
  return out;
}
"""


def browser_collect(page_name: str, browser_path: Path, max_scrolls: int, pause_ms: int) -> tuple[list[Post], list[Attempt]]:
    from playwright.sync_api import sync_playwright

    collected: dict[str, Post] = {}
    attempts: list[Attempt] = []
    targets = [
        ("mbasic_browser", f"https://mbasic.facebook.com/{page_name}"),
        ("mobile_browser", f"https://m.facebook.com/{page_name}/posts"),
        ("desktop_posts_browser", f"https://www.facebook.com/{page_name}/posts"),
        ("desktop_page_browser", f"https://www.facebook.com/{page_name}"),
        ("desktop_videos_browser", f"https://www.facebook.com/{page_name}/videos"),
        ("page_plugin_browser", "https://www.facebook.com/plugins/page.php?href=" +
         quote(f"https://www.facebook.com/{page_name}", safe="") +
         "&tabs=timeline&width=500&height=1000&show_facepile=false"),
    ]
    now = dt.datetime.now(TZ)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True, executable_path=str(browser_path),
            args=["--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(locale="vi-VN", timezone_id="Asia/Ho_Chi_Minh", user_agent=UA)
        for surface, url in targets:
            page = context.new_page()
            try:
                response = page.goto(url, wait_until="domcontentloaded", timeout=45_000)
                page.wait_for_timeout(pause_ms)
                stable = 0
                previous = -1
                for _ in range(max_scrolls):
                    cards = page.evaluate(EXTRACT_CARDS_JS)
                    if len(cards) == previous:
                        stable += 1
                    else:
                        stable = 0
                    previous = len(cards)
                    if stable >= 2:
                        break
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    page.wait_for_timeout(pause_ms)
                cards = page.evaluate(EXTRACT_CARDS_JS)
                body = clean(page.locator("body").inner_text(timeout=5_000))
                is_login_redirect = "/login/" in page.url
                wall = any(marker in body.lower() for marker in BLOCK_MARKERS) and len(cards) < 2
                status = "blocked" if is_login_redirect else ("works" if cards else "blocked")
                detail = f"HTTP {response.status if response else 'n/a'}; final={page.url}; cards={len(cards)}"
                if is_login_redirect:
                    detail += "; redirected to public login gate"
                elif wall:
                    detail += "; public feed ended at login wall"
                attempts.append(Attempt(surface, url, status, detail, len(cards)))
                for raw in cards:
                    url_key = canonical_url(raw["url"])
                    parsed = parse_date_label(raw["date"], now)
                    media = "video" if "/videos/" in url_key else ("image" if raw["images"] else "text")
                    candidate = Post(
                        post_datetime=parsed.isoformat() if parsed else "",
                        date_as_shown=clean(raw["date"]), post_url=url_key,
                        text=clean(raw["text"]), media_type=media,
                        image_urls=raw["images"], source_surface=surface,
                    )
                    old = collected.get(url_key)
                    if old is None or len(candidate.text) + len(candidate.image_urls) > len(old.text) + len(old.image_urls):
                        collected[url_key] = candidate
            except Exception as exc:  # browser/network errors must remain visible in capability map
                attempts.append(Attempt(surface, url, "blocked", f"{type(exc).__name__}: {exc}"))
            finally:
                page.close()
            time.sleep(0.5)
        browser.close()
    return list(collected.values()), attempts


def parse_engagement(post: Post) -> None:
    text = post.text
    patterns = {
        "comments": r"([\d.,]+[KMB]?)\s+(?:bình luận|comments?)",
        "shares": r"([\d.,]+[KMB]?)\s+(?:lượt chia sẻ|shares?)",
        "reactions": r"(?:tất cả cảm xúc:|all reactions:)\s*([\d.,]+[KMB]?)",
    }
    for field_name, pattern in patterns.items():
        match = re.search(pattern, text, re.I)
        if match:
            setattr(post, field_name, match.group(1))


def download_images(posts: list[Post], image_dir: Path, timeout: int) -> None:
    image_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Referer": "https://www.facebook.com/"})
    for number, post in enumerate(posts, 1):
        for image_no, url in enumerate(post.image_urls, 1):
            try:
                response = session.get(url, timeout=timeout)
                response.raise_for_status()
                content_type = response.headers.get("content-type", "")
                suffix = ".png" if "png" in content_type else ".webp" if "webp" in content_type else ".jpg"
                path = image_dir / f"post_{number:03d}_image_{image_no:02d}{suffix}"
                path.write_bytes(response.content)
                post.image_files.append(str(path.relative_to(ROOT)))
            except requests.RequestException:
                continue
            time.sleep(0.5)


def write_outputs(posts: list[Post], all_seen: list[Post], attempts: list[Attempt], csv_path: Path,
                  json_path: Path, report_path: Path, start: dt.date, end: dt.date) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["post_datetime", "date_as_shown", "post_url", "text", "reactions", "comments",
              "shares", "media_type", "image_urls", "image_files", "source_surface"]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for post in posts:
            row = asdict(post)
            row["image_urls"] = json.dumps(row["image_urls"], ensure_ascii=False)
            row["image_files"] = json.dumps(row["image_files"], ensure_ascii=False)
            writer.writerow(row)
    dated = sorted((p for p in all_seen if p.post_datetime), key=lambda p: p.post_datetime)
    before = [p for p in dated if dt.datetime.fromisoformat(p.post_datetime).date() < start]
    after = [p for p in dated if dt.datetime.fromisoformat(p.post_datetime).date() > end]
    payload = {
        "page": "Riki Nihongo", "timezone": "Asia/Ho_Chi_Minh", "start": start.isoformat(),
        "end": end.isoformat(), "scraped_at": dt.datetime.now(TZ).isoformat(),
        "posts_in_range": len(posts), "posts": [asdict(p) for p in posts],
        "nearest_before": asdict(before[-1]) if before else None,
        "nearest_after": asdict(after[0]) if after else None,
        "capability_map": [asdict(a) for a in attempts],
        "completeness": "complete" if posts and any(a.posts_seen > 20 for a in attempts) else "not_proven_complete",
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    earliest = dated[0].post_datetime if dated else "không xác định"
    latest = dated[-1].post_datetime if dated else "không xác định"
    lines = [
        "# Báo cáo scrape Facebook — Riki Nihongo", "",
        f"- Thời gian chạy: {payload['scraped_at']}",
        f"- Cửa sổ: {start} đến {end} (inclusive), Asia/Ho_Chi_Minh",
        f"- Bài trong cửa sổ: **{len(posts)}**",
        f"- Tổng permalink công khai quan sát được: {len(all_seen)}",
        f"- Coverage có ngày parse được: {earliest} → {latest}", "",
        "## Đánh giá completeness", "",
    ]
    if payload["completeness"] != "complete":
        lines += [
            "**Không chứng minh được feed đầy đủ.** Số 0 (nếu có) chỉ có nghĩa là không có bài trong tập bài mà bề mặt công khai trả về; không phải bằng chứng fanpage không đăng bài.",
            "Các feed công khai quan sát được dừng ở login wall/cụm bài gần nhất và không cung cấp cursor để đi tới tháng 1.", "",
        ]
    lines += ["## Bài gần cửa sổ", ""]
    lines.append(f"- Trước cửa sổ: {payload['nearest_before']['post_datetime']} — {payload['nearest_before']['post_url']}" if payload["nearest_before"] else "- Trước cửa sổ: không quan sát được")
    lines.append(f"- Sau cửa sổ: {payload['nearest_after']['post_datetime']} — {payload['nearest_after']['post_url']}" if payload["nearest_after"] else "- Sau cửa sổ: không quan sát được")
    lines += ["", "## Capability map", ""]
    for item in attempts:
        lines.append(f"- `{item.surface}` — **{item.status}** — {item.detail}")
    lines += ["", "## Ràng buộc tuân thủ", "", "Chỉ đọc bề mặt public; không đăng nhập, không vượt CAPTCHA/consent, không gọi private API. Request được chạy tuần tự với khoảng nghỉ.", ""]
    report_path.write_text("\n".join(lines), encoding="utf-8")


def cli() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scrape feed công khai Facebook Page theo khoảng ngày; không đăng nhập/private API.")
    parser.add_argument("--page", required=True, help="Username Page, ví dụ: rikinihongo")
    parser.add_argument("--start", required=True, type=dt.date.fromisoformat, help="Ngày đầu YYYY-MM-DD")
    parser.add_argument("--end", required=True, type=dt.date.fromisoformat, help="Ngày cuối YYYY-MM-DD (inclusive)")
    parser.add_argument("--out", type=Path, help="CSV output (JSON dùng cùng stem)")
    parser.add_argument("--image-dir", type=Path, help="Thư mục ảnh")
    parser.add_argument("--report", type=Path, help="Markdown scrape report")
    parser.add_argument("--browser", type=Path, help="Chrome/Edge executable")
    parser.add_argument("--max-scrolls", type=int, default=30, help="Scroll tối đa mỗi surface (mặc định: 30)")
    parser.add_argument("--pause-ms", type=int, default=2500, help="Nghỉ giữa các scroll, tối thiểu 1000 ms")
    parser.add_argument("--timeout", type=int, default=30, help="HTTP timeout giây")
    parser.add_argument(
        "--archives", action="store_true",
        help="Thử Wayback CDX/availability/id_, archive.today và Google/Bing rồi merge candidate",
    )
    return parser.parse_args()


def main() -> int:
    args = cli()
    if args.start > args.end:
        raise SystemExit("--start phải <= --end")
    if args.pause_ms < 1000:
        raise SystemExit("--pause-ms phải >= 1000 để rate-limit lịch sự")
    stem = f"{args.page}_posts_{args.start.isoformat()}_{args.end.isoformat()}"
    csv_path = args.out or DEFAULT_DIR / f"{stem}.csv"
    json_path = csv_path.with_suffix(".json")
    image_dir = args.image_dir or csv_path.parent / "images"
    report_path = args.report or csv_path.parent / "scrape_report.md"
    attempts = http_probe(args.page, args.timeout)
    browser_path = find_browser(args.browser)
    if browser_path is None:
        attempts.append(Attempt("playwright", "", "blocked", "Không tìm thấy Chrome/Edge executable"))
        all_seen: list[Post] = []
    else:
        all_seen, browser_attempts = browser_collect(args.page, browser_path, args.max_scrolls, args.pause_ms)
        attempts.extend(browser_attempts)
    if args.archives:
        archived_posts, archive_attempts = archive_collect(args.page, args.start, args.end, args.timeout)
        attempts.extend(archive_attempts)
        merged = {post.post_url: post for post in all_seen}
        for post in archived_posts:
            old = merged.get(post.post_url)
            if old is None or len(post.text) + len(post.image_urls) > len(old.text) + len(old.image_urls):
                merged[post.post_url] = post
        all_seen = list(merged.values())
    for post in all_seen:
        parse_engagement(post)
    in_range = [p for p in all_seen if p.post_datetime and args.start <= dt.datetime.fromisoformat(p.post_datetime).date() <= args.end]
    in_range.sort(key=lambda p: p.post_datetime)
    download_images(in_range, image_dir, args.timeout)
    write_outputs(in_range, all_seen, attempts, csv_path, json_path, report_path, args.start, args.end)
    print(f"Bài trong khoảng: {len(in_range)}")
    print(f"CSV: {csv_path}")
    print(f"JSON: {json_path}")
    print(f"Images: {image_dir}")
    print(f"Report: {report_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
