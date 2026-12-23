#!/usr/bin/env python3
"""Kéo bảng xu hướng công khai của TikTok theo nước, không cần đăng nhập.

Vì sao có script này:
TikTok không có API chính thống cho tổ chức thương mại đọc dữ liệu công khai. Research API
chỉ dành cho một số tổ chức nghiên cứu đủ điều kiện; API quảng cáo chỉ đọc tài khoản của
chính mình. Nguồn gần nhất với "thị trường đang quan tâm gì trên TikTok" là Creative Center
(nay nằm trong TikTok One). Script này đọc đúng trang công khai đó, không tài khoản, không
giải CAPTCHA, không tái tạo chữ ký bảo vệ và không lọc theo app/thương hiệu/từ khoá ngành.

Lấy được gì — đã live-test ngày 21/08/2026:
  * `hashtag`: bảng Trending Hashtags theo nước, có lượt xem (`vv`), số bài, đường phổ biến,
    industry ID và creator đại diện. Khẩu độ anonymous hiện bị ép còn 3 dòng/nước.
  * `video`: bảng Top Contents/creative theo nước, có video views, organic views, engagement,
    completion 6 giây, tác giả và content tags. Khẩu độ anonymous hiện là 4 dòng/nước.
  * `creator`: fact creator trong `topCreators` của hashtag và tác giả top video. Đây là tập
    DẪN XUẤT, không phải bảng creator độc lập (tab Creator hiện "Coming soon").
  * `song`: âm thanh thật gắn trong top video, đọc qua oEmbed công khai của TikTok. Đây cũng
    là tập DẪN XUẤT, không phải Top Songs độc lập; TikTok không cho tổng view/usage của sound.

Các đường đã thử và thứ tự tụt cấp:
  1. HTML SSR `/creative/creativeCenter/trends/<tab>` — CHẠY. JSON nằm trong
     `__MODERN_ROUTER_DATA__`; script tải bằng `trendkit.fetch` rồi kiểm query key.
  2. API mà frontend mới tự gọi — CHẠY, không cookie/token:
       POST `/CreativeOne/KnowledgeAPI/GetHashtagList`
       GET  `/CreativeOne/Report/GetTopContentsOverview`
       GET  `/CreativeOne/Report/CreativeCenterGetTopContentsList`
  3. Playwright headless đọc đúng document SSR — fallback lazy; thiếu Playwright không làm
     hỏng hai đường trên. Không dùng stealth/CAPTCHA/signing bypass.
  4. API `creative_radar_api` cũ — CHẶN/DEPRECATED. Probe anonymous bình thường trả nguyên
     văn `{"code":40101,"msg":"no permission",...}`. Endpoint standalone creator/song
     mới đoán theo bundle trả `HTTP 404 Not Found: 404 Page not found`; video detail trả
     `{"BaseResp":{"StatusCode":38001001,"StatusMessage":"InvalidLogin"}}`.

Cảnh báo đọc số:
  * `--limit` là trần mong muốn, không phá được public cap 3 hashtag/4 video. Video API còn
    ép page=1 dù pagination công bố totalCount=100; script không giả vờ đã lấy đủ 100.
  * `vv`/`videoViews` là snapshot TikTok trả. Cửa sổ dùng để xếp/chọn bảng; không đủ căn cứ
    coi số đó là "lượt xem mới phát sinh trong đúng 7/30 ngày".
  * UI mới hỗ trợ hashtag 7/30/90 và video 7/30. CLI vẫn nhận 7/30/120 theo brief cũ, nhưng
    120 hiện không có dữ liệu. HTML period=120 âm thầm tráo thành hashtag 7 ngày/video 30
    ngày; parser kiểm period/dimension rồi TỪ CHỐI, không ghi sai kỳ.
  * Creative Center phục vụ người làm quảng cáo, nghiêng về nội dung an toàn thương hiệu;
    không phải census toàn TikTok. Không so lượng giữa hai nước như quy mô dân số/người dùng.

Cách dùng:
    python scripts/tiktok_trends_pull.py
    python scripts/tiktok_trends_pull.py --markets JP,VN --kinds hashtag,video
    python scripts/tiktok_trends_pull.py --markets JP --window 30 --limit 20
    python scripts/tiktok_trends_pull.py --markets JP --industry 23000000000
    python scripts/tiktok_trends_pull.py --dry-run
    python scripts/tiktok_trends_pull.py --markets JP --check-sources

Đầu ra:
    Raw Data/Market Trends/tiktok/tiktok_trends_<YYYYMMDD>.csv
    Raw Data/Market Trends/tiktok/manifest_tiktok_<YYYYMMDD-HHMMSS>.md

Mọi dòng được tạo bằng `trendkit.signal`; CSV được ghi bằng `trendkit.write_signals` theo
`CLASSIFIED_COLS` (lược đồ tín hiệu chung + nhãn chủ đề `tk.classify` gán ngay lúc kéo,
để tầng tổng hợp gom được nguồn này vào cùng bảng chủ đề với các nguồn khác), UTF-8 BOM
và khoá khử trùng chung.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trendkit as tk  # noqa: E402

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

BASE = "https://ads.tiktok.com"
US_BASE = "https://ads.us.tiktok.com"
EU_BASE = "https://ads-useast2a.tiktok.com"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

SSR_HEADERS = {
    "User-Agent": UA,
    "Accept": ("text/html,application/xhtml+xml,application/xml;q=0.9,"
               "image/avif,image/webp,image/apng,*/*;q=0.8"),
    "Accept-Language": "en-US,en;q=0.9",
    "Upgrade-Insecure-Requests": "1",
}
API_HEADERS = {
    "User-Agent": UA,
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Agw-Js-Conv": "str",
}
KINDS = ("hashtag", "song", "creator", "video")
ALIASES = {
    "hashtag": "hashtag", "hashtags": "hashtag",
    "song": "song", "songs": "song", "sound": "song", "music": "song",
    "creator": "creator", "creators": "creator",
    "video": "video", "videos": "video", "creative": "video",
}
VIDEO_DIMENSION = {7: 3, 30: 5}
EU_MARKETS = {
    "GB", "DE", "FR", "IT", "ES", "NL", "BE", "AT", "CH", "SE", "NO", "DK",
    "FI", "PL", "CZ", "HU", "RO", "BG", "HR", "SK", "SI", "LT", "LV", "EE",
    "IE", "PT", "GR", "CY", "MT", "LU",
}
CAVEATS = [
    "Khẩu độ anonymous hiện bị TikTok ép tối đa 3 hashtag và 4 video/nước, bất kể --limit lớn hơn.",
    "vv/videoViews là snapshot TikTok trả; cửa sổ điều khiển bảng, không chứng minh đây là view mới trong kỳ.",
    "Creator là creator đại diện cho hashtag/tác giả top video; không phải bảng creator độc lập.",
    "Song là âm thanh xuất hiện trong top video qua oEmbed; không phải Top Songs và không có tổng view sound.",
    "Cửa sổ 120 hiện không được frontend mới hỗ trợ; script từ chối HTML bị normalize sang 7/30.",
    "Endpoint/HTML Creative Center không có SLA; chạy --check-sources khi nguồn rỗng hoặc đổi schema.",
]


class SourceError(RuntimeError):
    """Lỗi nguồn giữ nguyên bằng chứng để ghi manifest."""


@dataclass
class Outcome:
    items: list[dict]
    route: str
    meta: dict = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


class RouterJSONParser(HTMLParser):
    """Nhặt JSON router không phụ thuộc thứ tự attribute của thẻ script."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.active = False
        self.blocks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        self.active = tag.lower() == "script" and values.get("id") in {
            "__MODERN_ROUTER_DATA__", "__NEXT_DATA__", "SIGI_STATE"}

    def handle_data(self, data: str) -> None:
        if self.active:
            self.blocks.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script":
            self.active = False


class MusicParser(HTMLParser):
    """Bóc anchor `/music/` trong HTML oEmbed."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.current: dict | None = None
        self.links: list[dict] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        href = values.get("href") or ""
        if tag.lower() == "a" and "/music/" in href:
            self.current = {"url": href, "title": values.get("title") or "", "text": []}

    def handle_data(self, data: str) -> None:
        if self.current is not None:
            self.current["text"].append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self.current is not None:
            self.current["text"] = "".join(self.current["text"]).strip()
            self.links.append(self.current)
            self.current = None


def number(value: Any) -> int | float | None:
    if value is None or value == "" or isinstance(value, bool):
        return None
    try:
        n = float(value)
    except (TypeError, ValueError):
        return None
    return int(n) if n.is_integer() else n


def error_text(exc: BaseException) -> str:
    if isinstance(exc, (SourceError, tk.FetchError)):
        return str(exc)
    return f"{type(exc).__name__}: {exc}"


def check_api(data: dict, url: str) -> dict:
    base = data.get("BaseResp") or {}
    status = base.get("StatusCode")
    code = data.get("code")
    if status not in (None, 0, "0") or code not in (None, 0, "0"):
        raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        raise SourceError(f"{url} -> {raw}")
    return data


def post_json(url: str, body: dict, *, headers: dict | None = None,
              pause: float = 1.0, retries: int = 3, timeout: int = 45) -> dict:
    """POST JSON bằng stdlib; trendkit.fetch chỉ hỗ trợ GET."""
    hdrs = {**API_HEADERS, "Content-Type": "application/json", "Accept-Encoding": "gzip"}
    if headers:
        hdrs.update(headers)
    payload = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    last = ""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=payload, headers=hdrs, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            if pause:
                time.sleep(pause)
            return json.loads(raw.decode("utf-8", "replace"))
        except urllib.error.HTTPError as exc:
            raw = exc.read()
            if exc.headers.get("Content-Encoding") == "gzip":
                try:
                    raw = gzip.decompress(raw)
                except OSError:
                    pass
            body_text = raw.decode("utf-8", "replace").strip()
            last = f"HTTP {exc.code} {exc.reason}" + (f" {body_text}" if body_text else "")
            if pause:
                time.sleep(pause)
            if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < retries:
                time.sleep(2 * (attempt + 1))
                continue
            break
        except json.JSONDecodeError as exc:
            raise SourceError(f"{url} -> JSON hỏng: {exc}") from exc
        except Exception as exc:  # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            if pause:
                time.sleep(pause)
            if attempt + 1 < retries:
                time.sleep(2 * (attempt + 1))
                continue
            break
    raise SourceError(f"{url} -> {last}")


def router_json(raw: bytes | str) -> dict:
    text = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw
    parser = RouterJSONParser()
    parser.feed(text)
    for block in parser.blocks:
        try:
            data = json.loads(block.strip())
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict):
            return data
    raise SourceError("HTML không có __MODERN_ROUTER_DATA__/__NEXT_DATA__/SIGI_STATE đọc được")


def all_queries(node: Any) -> list[dict]:
    out: list[dict] = []
    if isinstance(node, dict):
        if isinstance(node.get("queries"), list):
            out.extend(q for q in node["queries"] if isinstance(q, dict))
        for value in node.values():
            out.extend(all_queries(value))
    elif isinstance(node, list):
        for value in node:
            out.extend(all_queries(value))
    return out


def page_url(kind: str, market: str, window: int) -> str:
    tab = "hashtag" if kind == "hashtag" else "video"
    return f"{BASE}/creative/creativeCenter/trends/{tab}?" + urllib.parse.urlencode(
        {"region": market, "period": window})


def parse_ssr(raw: bytes | str, kind: str, market: str, window: int, limit: int) -> Outcome:
    target = "hashtags" if kind == "hashtag" else "videos"
    expected_dim = VIDEO_DIMENSION.get(window)
    wrong: list[str] = []
    chosen: dict | None = None
    for query in all_queries(router_json(raw)):
        key = query.get("queryKey")
        if not (isinstance(key, list) and key[:2] == ["popular", target]):
            continue
        params = key[2] if len(key) > 2 and isinstance(key[2], dict) else {}
        got_market = str(params.get("countryCode") or market).upper()
        if got_market != market:
            wrong.append(f"countryCode={got_market}")
            continue
        if kind == "hashtag" and int(params.get("period") or 0) != window:
            wrong.append(f"period={params.get('period')}")
            continue
        if kind == "video" and params.get("periodDimension") != expected_dim:
            wrong.append(f"periodDimension={params.get('periodDimension')}")
            continue
        chosen = query
        break
    if chosen is None:
        detail = f"; query bị normalize: {', '.join(wrong)}" if wrong else ""
        raise SourceError(f"SSR không có query {target} đúng {market}/{window} ngày{detail}")

    data = (chosen.get("state") or {}).get("data") or {}
    pages = data.get("pages") if isinstance(data, dict) else None
    if not isinstance(pages, list):
        pages = [data]
    items: list[dict] = []
    pagination: dict = {}
    for page in pages:
        if not isinstance(page, dict):
            continue
        block = page.get("data") if kind == "hashtag" else page.get("entityInfos")
        if isinstance(block, list):
            items.extend(x for x in block if isinstance(x, dict))
        if isinstance(page.get("pagination"), dict):
            pagination = page["pagination"]
    return Outcome(items[:limit], "html-ssr", {
        "query_key": chosen.get("queryKey"), "pagination": pagination})


def fetch_ssr(kind: str, market: str, window: int, limit: int, pause: float) -> Outcome:
    if window not in (7, 30):
        raise SourceError(f"SSR {kind} không hỗ trợ {window} ngày mà không normalize sai kỳ")
    url = page_url(kind, market, window)
    raw = tk.fetch(url, retries=2, timeout=45, headers=SSR_HEADERS, pause=pause)
    out = parse_ssr(raw, kind, market, window, limit)
    out.meta["url"] = url
    return out


def fetch_playwright(kind: str, market: str, window: int,
                     limit: int, pause: float) -> Outcome:
    """Fallback lazy; chỉ đọc document public, không stealth hay giải challenge."""
    if window not in (7, 30):
        raise SourceError(f"Playwright không mở {window} ngày vì frontend normalize sai kỳ")
    try:
        from playwright.sync_api import sync_playwright  # type: ignore
    except Exception as exc:  # noqa: BLE001
        raise SourceError(f"Playwright không khả dụng: {type(exc).__name__}: {exc}") from exc
    url = page_url(kind, market, window)
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            context = browser.new_context(user_agent=UA, locale="en-US")
            response = context.new_page().goto(url, wait_until="domcontentloaded", timeout=45_000)
            if response is None:
                raise SourceError(f"Playwright {url} -> không có document response")
            status, raw = response.status, response.body()
            browser.close()
        if pause:
            time.sleep(pause)
        if status >= 400:
            raise SourceError(f"Playwright {url} -> HTTP {status} body={raw[:300]!r}")
        out = parse_ssr(raw, kind, market, window, limit)
        out.route = "playwright-html-ssr"
        out.meta["url"] = url
        return out
    except SourceError:
        raise
    except Exception as exc:  # noqa: BLE001
        raise SourceError(f"Playwright {url} -> {type(exc).__name__}: {exc}") from exc


def fetch_hashtag_api(market: str, window: int, industry: int | None,
                      limit: int, pause: float) -> Outcome:
    url = f"{BASE}/CreativeOne/KnowledgeAPI/GetHashtagList"
    body: dict[str, Any] = {"timeRange": window, "countryCode": market,
                            "page": 1, "limit": min(limit, 100)}
    if industry is not None:
        body["industryID"] = industry
    data = check_api(post_json(url, body, pause=pause, headers={
        "Origin": BASE, "Referer": page_url("hashtag", market, window)}), url)
    items = [x for x in data.get("items", []) if isinstance(x, dict)]
    return Outcome(items[:limit], "creativeone-knowledge-api", {
        "url": url, "pagination": data.get("pagination") or {}})


def video_base(market: str) -> str:
    if market == "US":
        return US_BASE
    if market in EU_MARKETS:
        return EU_BASE
    return BASE


def fetch_video_api(market: str, window: int, limit: int, pause: float) -> Outcome:
    dimension = VIDEO_DIMENSION.get(window)
    if dimension is None:
        raise SourceError(f"CreativeOne video không hỗ trợ {window} ngày (chỉ 7/30)")
    base = video_base(market)
    overview_url = f"{base}/CreativeOne/Report/GetTopContentsOverview"
    overview = check_api(tk.fetch_json(overview_url, retries=2, timeout=45,
        headers={**API_HEADERS, "Referer": page_url("video", market, window)}, pause=pause),
        overview_url)
    end_ts = overview.get("lastDailyEndTimestamp")
    if not end_ts:
        raise SourceError(f"{overview_url} -> thiếu lastDailyEndTimestamp: "
                          f"{json.dumps(overview, ensure_ascii=False)[:400]}")
    params = {
        "periodDimension": dimension, "periodEndTimestamp": str(end_ts),
        "orderByMetric": 1, "countryCode": market, "contentLabelIDs": "",
        "organicOnly": "false", "limit": min(limit, 100), "page": 1,
    }
    url = f"{base}/CreativeOne/Report/CreativeCenterGetTopContentsList?" + urllib.parse.urlencode(params)
    data = check_api(tk.fetch_json(url, retries=2, timeout=45,
        headers={**API_HEADERS, "Referer": page_url("video", market, window)}, pause=pause), url)
    items = [x for x in data.get("entityInfos", []) if isinstance(x, dict)]
    return Outcome(items[:limit], "creativeone-report-api", {
        "url": url, "period_dimension": dimension, "period_end_timestamp": str(end_ts),
        "pagination": data.get("pagination") or {}})


def get_outcome(kind: str, market: str, window: int, industry: int | None,
                limit: int, pause: float) -> Outcome:
    errors: list[str] = []
    if kind == "hashtag":
        if industry is None:
            try:
                out = fetch_ssr(kind, market, window, limit, pause)
                if out.items:
                    return out
                errors.append("html-ssr: 0 hashtag")
            except Exception as exc:  # noqa: BLE001
                errors.append(f"html-ssr: {error_text(exc)}")
        try:
            out = fetch_hashtag_api(market, window, industry, limit, pause)
            if out.items:
                out.warnings.extend(errors)
                return out
            errors.append("creativeone-knowledge-api: HTTP 200/StatusCode 0 nhưng items=[]")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"creativeone-knowledge-api: {error_text(exc)}")
    elif kind == "video":
        try:
            out = fetch_ssr(kind, market, window, limit, pause)
            if out.items:
                return out
            errors.append("html-ssr: 0 video")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"html-ssr: {error_text(exc)}")
        try:
            out = fetch_video_api(market, window, limit, pause)
            if out.items:
                out.warnings.extend(errors)
                return out
            errors.append("creativeone-report-api: HTTP 200/StatusCode 0 nhưng entityInfos=[]")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"creativeone-report-api: {error_text(exc)}")
    else:
        raise ValueError(kind)

    if window in (7, 30):
        try:
            out = fetch_playwright(kind, market, window, limit, pause)
            if out.items:
                out.warnings.extend(errors)
                return out
            errors.append("playwright-html-ssr: 0 dòng")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"playwright-html-ssr: {error_text(exc)}")
    raise SourceError(" | ".join(errors))


class MarketCache:
    def __init__(self, market: str, window: int, industry: int | None,
                 limit: int, pause: float) -> None:
        self.market, self.window = market, window
        self.industry, self.limit, self.pause = industry, limit, pause
        self.values: dict[str, Outcome | BaseException] = {}

    def get(self, kind: str) -> Outcome:
        if kind not in self.values:
            try:
                self.values[kind] = get_outcome(
                    kind, self.market, self.window, self.industry, self.limit, self.pause)
            except BaseException as exc:
                self.values[kind] = exc
        value = self.values[kind]
        if isinstance(value, BaseException):
            raise value
        return value


def lang(market: str) -> str:
    return tk.market_conf(market).get("lang") or ""


def hashtag_rows(market: str, window: int, outcome: Outcome) -> list[dict]:
    rows: list[dict] = []
    for fallback_rank, item in enumerate(outcome.items, 1):
        name = str(item.get("hashtagName") or item.get("hashtag_name") or "").strip()
        if not name:
            continue
        views = number(item.get("vv") if "vv" in item else item.get("video_views"))
        posts = number(item.get("publishCnt") if "publishCnt" in item else item.get("publish_cnt"))
        rank = number(item.get("rankIndex")) or fallback_rank
        hashtag_id = str(item.get("hashtagID") or item.get("hashtag_id") or "")
        industries = item.get("industryIDs") or item.get("industry_ids") or []
        creators = [{
            "creator_rank": c.get("creatorRank"), "handle": c.get("handleName"),
            "nickname": c.get("nickname"), "followers": c.get("followedCnt"),
            "tt_uid": str(c.get("ttUID") or ""),
        } for c in item.get("topCreators") or [] if isinstance(c, dict)]
        context = []
        if posts is not None:
            context.append(f"{posts} bài đăng")
        if industries:
            context.append("industry IDs: " + ",".join(str(x) for x in industries))
        url = (f"{BASE}/creative/creativeCenter/trends/hashtag/{hashtag_id}?" +
               urllib.parse.urlencode({"region": market, "period": window})) if hashtag_id else (
               f"https://www.tiktok.com/tag/{urllib.parse.quote(name)}")
        rows.append(tk.signal(
            market, "tiktok", source_detail="hashtag", rank=rank, item_raw=name,
            context_text="; ".join(context), volume_value=views if views is not None else "",
            volume_type="views" if views is not None else "none", lang=lang(market), url=url,
            extra={"window_days": window, "hashtag_id": hashtag_id, "publish_count": posts,
                   "industry_ids": industries, "popularity_curve": item.get("popularityCurve") or [],
                   "top_creators": creators, "route": outcome.route,
                   "rank_semantics": "Creative Center hashtag rank"}))
    return rows


def video_parts(item: dict) -> tuple[dict, dict, dict, dict]:
    return (item.get("itemInfo") or {}, item.get("itemMetrics") or {},
            item.get("itemAuthorInfo") or {}, item.get("itemAuthorMetrics") or {})


def video_rows(market: str, window: int, outcome: Outcome) -> list[dict]:
    rows: list[dict] = []
    for rank, item in enumerate(outcome.items, 1):
        info, metrics, author, author_metrics = video_parts(item)
        item_id = str(info.get("itemID") or "")
        title = str(info.get("title") or "").strip()
        handle = str(author.get("handlerName") or author.get("handleName") or "").strip()
        nickname = str(author.get("nickName") or author.get("nickname") or "").strip()
        views = number(metrics.get("videoViews"))
        tags = [x for x in item.get("contentTags") or [] if isinstance(x, dict)]
        item_raw = title or (f"TikTok video {item_id}" if item_id else f"TikTok video hạng {rank}")
        url = (f"https://www.tiktok.com/@{urllib.parse.quote(handle, safe='._')}/video/{item_id}"
               if handle and item_id else page_url("video", market, window))
        tag_names = ", ".join(str(x.get("contentLabelName") or "") for x in tags
                              if x.get("contentLabelName"))
        context = " · ".join(x for x in (nickname, f"@{handle}" if handle else "", tag_names) if x)
        rows.append(tk.signal(
            market, "tiktok", source_detail="video", rank=rank, item_raw=item_raw,
            context_text=context, volume_value=views if views is not None else "",
            volume_type="views" if views is not None else "none", lang=lang(market), url=url,
            extra={"window_days": window, "item_id": item_id,
                   "create_time": info.get("createTime"), "author_id": str(info.get("authorID") or ""),
                   "creator_id": str(info.get("creatorID") or ""), "author_handle": handle,
                   "author_nickname": nickname, "author_followers": number(author_metrics.get("followers")),
                   "content_tags": tags, "metrics": {k: number(v) for k, v in metrics.items()},
                   "content_type": info.get("contentType"), "route": outcome.route,
                   "rank_semantics": "Creative Center top content ordered by videoViews",
                   "organic_only": False}))
    return rows


def creator_rows(market: str, window: int, cache: MarketCache,
                 limit: int) -> tuple[list[dict], list[str]]:
    candidates: dict[str, dict] = {}
    warnings: list[str] = []
    try:
        hashtags = cache.get("hashtag")
        for fallback_rank, item in enumerate(hashtags.items, 1):
            tag = str(item.get("hashtagName") or "")
            h_rank = int(number(item.get("rankIndex")) or fallback_rank)
            for c in item.get("topCreators") or []:
                if not isinstance(c, dict):
                    continue
                handle = str(c.get("handleName") or "").strip()
                nickname = str(c.get("nickname") or "").strip()
                key = handle.lower() or str(c.get("ttUID") or c.get("aioCreatorID") or nickname)
                if not key:
                    continue
                row = candidates.setdefault(key, {
                    "handle": handle, "nickname": nickname, "followers": number(c.get("followedCnt")),
                    "tt_uid": str(c.get("ttUID") or ""), "evidence": [], "best": (9999, 9999)})
                c_rank = int(number(c.get("creatorRank")) or 9999)
                row["best"] = min(row["best"], (h_rank, c_rank))
                row["evidence"].append({"basis": "top_creator_of_trending_hashtag",
                    "hashtag": tag, "hashtag_rank": h_rank, "creator_rank": c_rank})
    except BaseException as exc:
        warnings.append(f"hashtag dependency: {error_text(exc)}")
    try:
        videos = cache.get("video")
        for v_rank, item in enumerate(videos.items, 1):
            info, metrics, author, author_metrics = video_parts(item)
            handle = str(author.get("handlerName") or author.get("handleName") or "").strip()
            nickname = str(author.get("nickName") or author.get("nickname") or "").strip()
            key = handle.lower() or str(info.get("authorID") or nickname)
            if not key:
                continue
            row = candidates.setdefault(key, {
                "handle": handle, "nickname": nickname, "followers": number(author_metrics.get("followers")),
                "tt_uid": str(info.get("authorID") or ""), "evidence": [], "best": (9999, 9999)})
            row["best"] = min(row["best"], (v_rank, 0))
            row["evidence"].append({"basis": "author_of_top_video", "video_rank": v_rank,
                "video_id": str(info.get("itemID") or ""), "video_views": number(metrics.get("videoViews"))})
    except BaseException as exc:
        warnings.append(f"video dependency: {error_text(exc)}")

    ordered = sorted(candidates.values(), key=lambda x: (
        x["best"], -len(x["evidence"]), -int(x.get("followers") or 0), x.get("handle") or ""))
    rows: list[dict] = []
    for rank, c in enumerate(ordered[:limit], 1):
        handle, nickname = c.get("handle") or "", c.get("nickname") or ""
        item_raw = f"@{handle}" if handle else nickname
        if not item_raw:
            continue
        evidence_names = [f"#{x['hashtag']}" if x.get("hashtag") else f"video hạng {x['video_rank']}"
                          for x in c["evidence"][:4]]
        rows.append(tk.signal(
            market, "tiktok", source_detail="creator", rank=rank, item_raw=item_raw,
            context_text=" · ".join(x for x in (nickname, ", ".join(evidence_names)) if x),
            volume_type="none", lang=lang(market),
            url=f"https://www.tiktok.com/@{urllib.parse.quote(handle, safe='._')}" if handle else "",
            extra={"window_days": window, "nickname": nickname, "handle": handle,
                   "followers": c.get("followers"), "tt_uid": c.get("tt_uid"),
                   "evidence": c["evidence"], "independent_creator_board": False,
                   "rank_semantics": "best associated hashtag/video rank; KHÔNG phải creator rank độc lập"}))
    return rows, warnings


def music_from_oembed(data: dict) -> dict | None:
    parser = MusicParser()
    parser.feed(str(data.get("html") or ""))
    if not parser.links:
        return None
    link = parser.links[0]
    title = re.sub(r"^\s*♬\s*", "", str(link.get("text") or link.get("title") or "").strip())
    url = str(link.get("url") or "")
    match = re.search(r"-(\d+)(?:\?|$)", url)
    return {"title": title, "url": url, "music_id": match.group(1) if match else ""}


def song_rows(market: str, window: int, cache: MarketCache,
              limit: int, pause: float) -> tuple[list[dict], list[str]]:
    videos = cache.get("video")
    sounds: dict[str, dict] = {}
    warnings: list[str] = []
    for v_rank, item in enumerate(videos.items, 1):
        info, metrics, author, _ = video_parts(item)
        handle, item_id = str(author.get("handlerName") or "").strip(), str(info.get("itemID") or "")
        if not (handle and item_id):
            warnings.append(f"video hạng {v_rank}: thiếu handle/itemID")
            continue
        video_url = f"https://www.tiktok.com/@{urllib.parse.quote(handle, safe='._')}/video/{item_id}"
        url = "https://www.tiktok.com/oembed?" + urllib.parse.urlencode({"url": video_url})
        try:
            data = tk.fetch_json(url, retries=2, timeout=30, headers=API_HEADERS, pause=pause)
            sound = music_from_oembed(data)
        except Exception as exc:  # noqa: BLE001
            warnings.append(f"oEmbed video {item_id}: {error_text(exc)}")
            continue
        if not sound or not sound["title"]:
            warnings.append(f"oEmbed video {item_id}: không có link /music/")
            continue
        # Dùng nhãn hiển thị làm khoá vì write_signals cũng khử theo item_norm, không theo music ID.
        key = re.sub(r"\W+", "", sound["title"].lower(), flags=re.UNICODE)
        row = sounds.setdefault(key, {**sound, "best": v_rank, "evidence": []})
        row["best"] = min(row["best"], v_rank)
        row["evidence"].append({"video_rank": v_rank, "video_id": item_id,
            "author_handle": handle, "video_views": number(metrics.get("videoViews")), "video_url": video_url})
    rows: list[dict] = []
    for rank, sound in enumerate(sorted(sounds.values(), key=lambda x: (x["best"], x["title"]))[:limit], 1):
        context = ", ".join(f"video hạng {x['video_rank']} của @{x['author_handle']}"
                            for x in sound["evidence"])
        rows.append(tk.signal(
            market, "tiktok", source_detail="song", rank=rank, item_raw=sound["title"],
            context_text=context, volume_type="none", lang=lang(market), url=sound["url"],
            extra={"window_days": window, "music_id": sound["music_id"],
                   "evidence": sound["evidence"], "independent_song_board": False,
                   "rank_semantics": "best associated top-video rank; KHÔNG phải sound rank độc lập",
                   "sound_total_views_available": False}))
    return rows, warnings


def label_rows(rows: list[dict]) -> list[dict]:
    """Gán nhãn chủ đề phổ quát cho từng dòng, tại chỗ (giống các puller còn lại của bộ)."""
    for r in rows:
        r.update(tk.classify(r.get("item_raw", ""), r.get("context_text", "")))
    return rows


def unique_rows(rows: list[dict]) -> list[dict]:
    merged: dict[tuple[str, ...], dict] = {}
    for row in rows:
        key = tuple(str(row.get(k, "")) for k in (
            "market", "source", "source_detail", "date_utc", "item_norm"))
        merged[key] = row
    return list(merged.values())


def parse_kinds(value: str) -> list[str]:
    out, bad = [], []
    for raw in value.split(","):
        key = raw.strip().lower()
        if not key:
            continue
        kind = ALIASES.get(key)
        if not kind:
            bad.append(raw.strip())
        elif kind not in out:
            out.append(kind)
    if bad:
        raise SystemExit(f"Kind không có: {', '.join(bad)}. Chọn: {', '.join(KINDS)}")
    if not out:
        raise SystemExit("--kinds rỗng.")
    return out


def parse_industry(value: str | None) -> int | None:
    if value is None or value.strip().lower() in {"", "all", "none", "-1"}:
        return None
    try:
        industry = int(value)
    except ValueError as exc:
        raise SystemExit("--industry phải là một TikTok industry ID dạng số, hoặc 'all'.") from exc
    if industry <= 0:
        raise SystemExit("--industry phải là số nguyên dương, hoặc 'all'.")
    return industry


def result(market: str, kind: str, status: str, rows: int, note: str) -> dict:
    return {"market": market, "source": f"tiktok/{kind}", "status": status,
            "rows": rows, "note": note}


def probe_legacy(market: str, window: int, pause: float) -> tuple[str, int, str]:
    """Chỉ probe anonymous bình thường; không tái tạo signing để vượt no permission."""
    url = f"{BASE}/creative_radar_api/v1/popular_trend/hashtag/list?" + urllib.parse.urlencode({
        "page": 1, "limit": 3, "period": window, "country_code": market, "sort_by": "popular"})
    try:
        raw = tk.fetch(url, retries=1, timeout=30,
                       headers={**API_HEADERS, "Referer": page_url("hashtag", market, window)}, pause=pause)
    except Exception as exc:  # noqa: BLE001
        return "BLOCKED", 0, error_text(exc)
    text = raw.decode("utf-8", "replace").strip()
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return "BLOCKED", 0, f"không phải JSON: {text[:250]}"
    payload = data.get("data")
    if data.get("code") in (0, "0") and payload:
        n = len(payload) if isinstance(payload, list) else 1
        return "WORKS", n, text[:300]
    return "BLOCKED", 0, text[:300]


def check_sources(market: str, window: int, industry: int | None,
                  limit: int, pause: float) -> int:
    """In capability map; không gọi out_dir/write_signals/write_manifest."""
    checks: list[tuple[str, str, int, str]] = []
    try:
        out = fetch_ssr("hashtag", market, window, limit, pause)
        checks.append(("HTML SSR hashtag", "WORKS" if out.items else "EMPTY", len(out.items),
                       str(out.meta.get("pagination") or "")))
    except Exception as exc:  # noqa: BLE001
        checks.append(("HTML SSR hashtag", "BLOCKED", 0, error_text(exc)))
    try:
        out = fetch_hashtag_api(market, window, industry, limit, pause)
        checks.append(("CreativeOne hashtag API", "WORKS" if out.items else "EMPTY", len(out.items),
                       str(out.meta.get("pagination") or "")))
    except Exception as exc:  # noqa: BLE001
        checks.append(("CreativeOne hashtag API", "BLOCKED", 0, error_text(exc)))
    video: Outcome | None = None
    try:
        video = fetch_video_api(market, window, limit, pause)
        checks.append(("CreativeOne video API", "WORKS" if video.items else "EMPTY", len(video.items),
                       str(video.meta.get("pagination") or "")))
    except Exception as exc:  # noqa: BLE001
        checks.append(("CreativeOne video API", "BLOCKED", 0, error_text(exc)))
    if video and video.items:
        info, _, author, _ = video_parts(video.items[0])
        video_url = f"https://www.tiktok.com/@{author.get('handlerName')}/video/{info.get('itemID')}"
        url = "https://www.tiktok.com/oembed?" + urllib.parse.urlencode({"url": video_url})
        try:
            sound = music_from_oembed(tk.fetch_json(url, retries=1, timeout=30,
                                                     headers=API_HEADERS, pause=pause))
            checks.append(("TikTok oEmbed sound", "WORKS" if sound else "EMPTY", 1 if sound else 0,
                           (sound or {}).get("title", "không có /music/")))
        except Exception as exc:  # noqa: BLE001
            checks.append(("TikTok oEmbed sound", "BLOCKED", 0, error_text(exc)))
    try:
        out = fetch_playwright("hashtag", market, window, limit, pause)
        checks.append(("Playwright HTML fallback", "WORKS" if out.items else "EMPTY",
                       len(out.items), out.route))
    except Exception as exc:  # noqa: BLE001
        checks.append(("Playwright HTML fallback", "BLOCKED", 0, error_text(exc)))
    state, n, note = probe_legacy(market, window, pause)
    checks.extend([
        ("creative_radar_api cũ", state, n, note),
        ("Creator standalone tab", "BLOCKED", 0,
         "frontend disabled=true / Coming soon; không có query data"),
        ("Song standalone tab", "BLOCKED", 0,
         "frontend không có tab/query; endpoint trả HTTP 404 Not Found: 404 Page not found"),
    ])
    print(f"== Bản đồ nguồn TikTok (probe {market}, kỳ {window} ngày; KHÔNG ghi file)")
    print(f"{'Cơ chế':<30} {'Trạng thái':<10} {'Dòng':>5}  Ghi chú / lỗi nguyên văn")
    print("-" * 112)
    for name, state, rows, note in checks:
        print(f"{name:<30} {state:<10} {rows:>5}  {str(note)[:300]}")
    works = sum(1 for _, state, rows, _ in checks if state == "WORKS" and rows > 0)
    print(f"\n{works}/{len(checks)} cơ chế có dữ liệu thật.")
    return 0 if works else 1


def print_sample(rows: list[dict], count: int = 5) -> None:
    if not rows:
        return
    print(f"\n== {min(count, len(rows))} dòng mẫu")
    for row in rows[:count]:
        volume = row.get("volume_value")
        vtext = f"{volume} {row.get('volume_type')}" if volume not in (None, "") else "không có volume"
        print(f"  {row['market']:<3} {row['source_detail']:<8} #{str(row['rank']):<3} "
              f"{str(row['item_raw']).replace(chr(10), ' ')[:80]} | {vtext}")


def _stamp() -> str:
    """Dấu thời gian UTC cho tên manifest — cùng khuôn với các puller khác."""
    return tk.now_utc().replace("-", "").replace(":", "").replace("T", "-").rstrip("Z")


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Kéo TikTok Creative Center trends công khai theo nước, không đăng nhập.")
    tk.add_common_args(ap)
    ap.add_argument("--kinds", default="hashtag,song,creator,video",
                    help="hashtag,song,creator,video; ngăn bằng dấu phẩy")
    ap.add_argument("--window", type=int, choices=(7, 30, 120), default=7,
                    help="cửa sổ bảng; 120 được giữ tương thích nhưng UI mới không còn hỗ trợ")
    ap.add_argument("--industry", help="một TikTok industry ID dạng số; all/bỏ trống = mọi ngành")
    ap.add_argument("--limit", type=int, default=20, help="trần dòng/kind/nước (1..100)")
    args = ap.parse_args()

    markets = tk.resolve_markets(args.markets, allow_guessed=args.allow_guessed_locale or args.dry_run or args.check_sources)
    kinds = parse_kinds(args.kinds)
    industry = parse_industry(args.industry)
    if not markets:
        raise SystemExit("Không có thị trường nào để chạy.")
    if not 1 <= args.limit <= 100:
        raise SystemExit("--limit phải trong khoảng 1..100.")
    configured_pause = (args.pause if args.pause is not None
                        else float(tk.defaults().get("request_pause_sec", 1.0)))
    pause = max(1.0, configured_pause)
    repo = Path(__file__).resolve().parents[1]
    display_out = Path(args.out) if args.out else tk.out_dir("tiktok")
    if not display_out.is_absolute():
        display_out = repo / display_out
    display_csv = display_out / f"tiktok_trends_{tk.today_utc().replace('-', '')}.csv"

    print("== Kế hoạch TikTok Creative Center")
    print(f"Thị trường: {', '.join(markets)}")
    print(f"Kinds: {', '.join(kinds)} · kỳ: {args.window} ngày · limit: {args.limit} · pause: {pause:.1f}s")
    print(f"Industry: {industry if industry is not None else 'all'} (chỉ hashtag)")
    print(f"Đầu ra: {display_csv}")
    if configured_pause < 1.0:
        print(f"⚠ --pause={configured_pause} được nâng lên 1.0s để không gọi dồn.")
    if args.window == 120:
        print("⚠ UI mới không còn kỳ 120; script không nhận HTML bị tráo sang 7/30.")

    if args.dry_run:
        print("\n[dry-run] Không gọi mạng, không tạo thư mục/file.")
        for market in markets:
            print(f"  {market}: SSR/API hashtag + video; creator/song dùng fact dẫn xuất")
        return 0
    if args.check_sources:
        return check_sources(markets[0], args.window, industry, args.limit, pause)

    outdir = Path(args.out) if args.out else tk.out_dir("tiktok")
    if not outdir.is_absolute():
        outdir = repo / outdir
    outdir.mkdir(parents=True, exist_ok=True)
    csv_path = outdir / f"tiktok_trends_{tk.today_utc().replace('-', '')}.csv"
    rows_all: list[dict] = []
    results: list[dict] = []
    for market in markets:
        print(f"\n-- {market}")
        if not re.fullmatch(r"[A-Z]{2}", market):
            note = f"{market} không phải country code ISO-2"
            for kind in kinds:
                results.append(result(market, kind, "FAIL", 0, note))
            continue
        cache = MarketCache(market, args.window, industry, args.limit, pause)
        for kind in kinds:
            try:
                if kind == "hashtag":
                    outcome = cache.get("hashtag")
                    rows, warnings = hashtag_rows(market, args.window, outcome), outcome.warnings
                    note = f"route={outcome.route}; pagination={outcome.meta.get('pagination') or {}}"
                elif kind == "video":
                    outcome = cache.get("video")
                    rows, warnings = video_rows(market, args.window, outcome), outcome.warnings
                    note = f"route={outcome.route}; pagination={outcome.meta.get('pagination') or {}}"
                elif kind == "creator":
                    rows, warnings = creator_rows(market, args.window, cache, args.limit)
                    note = "dẫn xuất từ topCreators hashtag + tác giả top video; không phải creator board"
                else:
                    rows, warnings = song_rows(market, args.window, cache, args.limit, pause)
                    note = "âm thanh từ oEmbed top video; không phải song board; không có tổng view sound"
                rows = unique_rows(rows)
                if warnings:
                    note += "; cảnh báo/tụt cấp: " + " | ".join(warnings)
                status = "OK" if rows else "EMPTY"
                results.append(result(market, kind, status, len(rows), note))
                if rows:
                    rows_all.extend(rows)
                print(f"  [{status}] {kind}: {len(rows)} dòng ({note[:150]})")
            except BaseException as exc:
                note = error_text(exc)
                results.append(result(market, kind, "FAIL", 0, note))
                print(f"  [FAIL] {kind}: {note[:220]}")

    rows_all = unique_rows(rows_all)
    if rows_all:
        label_rows(rows_all)
        # Dòng cũ trong file kéo bằng bản chưa gán nhãn (14 cột) → gán bù, đặt TRƯỚC dòng mới
        # để dòng mới vẫn thắng khi trùng khoá.
        backfill = [r for r in tk.read_signals(csv_path) if not r.get("topic_primary")]
        if backfill:
            label_rows(backfill)
            print(f"  (gán nhãn chủ đề bù cho {len(backfill)} dòng cũ chưa có nhãn)")
        added, total = tk.write_signals(csv_path, backfill + rows_all,
                                        cols=tk.CLASSIFIED_COLS)
        print(f"\n== Ghi {csv_path}: +{added} dòng mới · {total} tổng ({len(rows_all)} lượt này)")
    else:
        print("\nKhông có dòng nào để ghi — coi là LỖI nguồn/parser, không phải 'không có trend'.")
    command = "python scripts/tiktok_trends_pull.py " + " ".join(sys.argv[1:])
    # Manifest ĐÓNG DẤU THỜI GIAN như bốn puller kia. Bản trước ghi đè một file "MANIFEST.md" duy
    # nhất, nên bản đồ năng lực của lượt trước (đường nào chạy, đường nào bị chặn, lỗi nguyên văn)
    # mất sạch mỗi lượt — đúng ở nguồn DỄ VỠ NHẤT của bộ, nơi cần lịch sử nhất.
    tk.write_manifest(outdir / f"manifest_tiktok_{_stamp()}.md", tool="tiktok_trends_pull.py",
                      command=command,
                      markets=markets, results=results,
                      caveats=CAVEATS + [f"File dữ liệu: {csv_path.as_posix()}",
                                         f"Kinds={','.join(kinds)}; window={args.window}; industry={industry or 'all'}"])
    print(f"Manifest: {outdir.name}/manifest_tiktok_*.md")
    print_sample(rows_all, 5)
    return tk.report(results)


if __name__ == "__main__":
    raise SystemExit(main())
