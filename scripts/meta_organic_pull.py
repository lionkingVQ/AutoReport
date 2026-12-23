#!/usr/bin/env python3
"""Pull organic Facebook Page and Instagram media insights from Meta Graph API.

Read-only to Meta. Output CSV lands under Raw Data/Social Data by default.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "meta-credentials.json"
DEFAULT_OUT_DIR = raw_dir("Social Data", code=PROJECT)
DEFAULT_API_VERSION = "v25.0"
BASE_URL = "https://graph.facebook.com"
PAGE_LIMIT = 100
FB_INSIGHT_METRICS = [
    "post_media_view",
    "post_total_media_view_unique",
    "post_reactions_by_type_total",
    "post_activity_by_action_type",
    "post_clicks",
]
IG_INSIGHT_METRICS = ["reach", "views", "likes", "comments", "shares", "saved", "total_interactions"]
CSV_FIELDS = [
    "platform",
    "page/account",
    "post_url",
    "post_id",
    "created_time",
    "reach",
    "impressions",
    "likes",
    "comments",
    "shares",
    "saved",
    "engagement_total",
]


class MetaApiError(RuntimeError):
    def __init__(
        self,
        *,
        step: str,
        method: str,
        node: str,
        status_code: int | None,
        body: str,
    ) -> None:
        self.step = step
        self.method = method
        self.node = node
        self.status_code = status_code
        self.body = body
        http_part = f"HTTP {status_code}" if status_code is not None else "API"
        super().__init__(f"{step} failed: {http_part} for {method} {node}: {body}")


@dataclass
class PageInfo:
    id: str
    name: str = ""
    access_token: str = ""
    link: str = ""
    instagram_id: str = ""
    instagram_username: str = ""


@dataclass
class PullIssue:
    url_or_id: str
    step: str
    error: str


@dataclass
class OrganicRow:
    platform: str
    account: str
    post_url: str
    post_id: str
    created_time: str
    reach: str = ""
    impressions: str = ""
    likes: str = ""
    comments: str = ""
    shares: str = ""
    saved: str = ""
    engagement_total: str = ""

    def to_csv_row(self) -> dict[str, str]:
        return {
            "platform": self.platform,
            "page/account": self.account,
            "post_url": self.post_url,
            "post_id": self.post_id,
            "created_time": self.created_time,
            "reach": self.reach,
            "impressions": self.impressions,
            "likes": self.likes,
            "comments": self.comments,
            "shares": self.shares,
            "saved": self.saved,
            "engagement_total": self.engagement_total,
        }


@dataclass
class PullResult:
    rows: list[OrganicRow] = field(default_factory=list)
    issues: list[PullIssue] = field(default_factory=list)
    pages: list[PageInfo] = field(default_factory=list)
    output_path: Path | None = None


def compact(text: str, limit: int = 4000) -> str:
    return text if len(text) <= limit else text[:limit] + "\n...[truncated]"


def compact_path(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def encode_params(params: dict[str, Any]) -> str:
    encoded: dict[str, str] = {}
    for key, value in params.items():
        if value is None or value == "":
            continue
        if isinstance(value, (list, dict)):
            encoded[key] = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        else:
            encoded[key] = str(value)
    return urllib.parse.urlencode(encoded)


class MetaClient:
    def __init__(
        self,
        token: str,
        *,
        api_version: str = DEFAULT_API_VERSION,
        base_url: str = BASE_URL,
        timeout: int = 120,
    ) -> None:
        self.token = token
        self.api_version = api_version.strip().lstrip("/")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def with_token(self, token: str) -> "MetaClient":
        return MetaClient(token, api_version=self.api_version, base_url=self.base_url, timeout=self.timeout)

    def _redact(self, text: str) -> str:
        return text.replace(self.token, "[REDACTED]") if self.token else text

    def request_json(
        self,
        method: str,
        node: str,
        *,
        step: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        url = f"{self.base_url}/{self.api_version}/{node.lstrip('/')}"
        query = encode_params({"access_token": self.token, **(params or {})})
        if query:
            url += "?" + query
        request = urllib.request.Request(
            url,
            method=method.upper(),
            headers={"Accept": "application/json"},
        )
        return self._open_json(request, step=step, method=method.upper(), node=node)

    def request_next(self, url: str, *, step: str) -> dict[str, Any]:
        request = urllib.request.Request(url, method="GET", headers={"Accept": "application/json"})
        return self._open_json(request, step=step, method="GET", node="paging.next")

    def _open_json(self, request: urllib.request.Request, *, step: str, method: str, node: str) -> dict[str, Any]:
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                status = response.status
                text = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            text = exc.read().decode("utf-8", errors="replace")
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=exc.code,
                body=compact(self._redact(text)),
            ) from exc
        except urllib.error.URLError as exc:
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=None,
                body=self._redact(str(exc)),
            ) from exc
        try:
            payload = json.loads(text) if text else {}
        except ValueError as exc:
            raise MetaApiError(step=step, method=method, node=node, status_code=status, body=compact(self._redact(text))) from exc
        if isinstance(payload, dict) and payload.get("error"):
            raise MetaApiError(
                step=step,
                method=method,
                node=node,
                status_code=status,
                body=compact(self._redact(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))),
            )
        return payload if isinstance(payload, dict) else {}

    def get_all(self, node: str, *, step: str, params: dict[str, Any], max_pages: int = 100) -> list[dict[str, Any]]:
        payload = self.request_json("GET", node, step=f"{step}_page_1", params=params)
        rows = payload.get("data") if isinstance(payload.get("data"), list) else []
        next_url = payload.get("paging", {}).get("next") if isinstance(payload.get("paging"), dict) else None
        page = 1
        while next_url and page < max_pages:
            page += 1
            payload = self.request_next(next_url, step=f"{step}_page_{page}")
            chunk = payload.get("data") if isinstance(payload.get("data"), list) else []
            rows.extend(row for row in chunk if isinstance(row, dict))
            next_url = payload.get("paging", {}).get("next") if isinstance(payload.get("paging"), dict) else None
        return [row for row in rows if isinstance(row, dict)]


def load_credentials(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Meta credentials not found: {path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not payload.get("access_token"):
        raise SystemExit("config/meta-credentials.json missing access_token")
    return payload


def int_value(value: Any) -> int:
    try:
        return int(float(str(value or "0").replace(",", "")))
    except (TypeError, ValueError):
        return 0


def first_lifetime_value(insight: dict[str, Any]) -> Any:
    values = insight.get("values")
    if not isinstance(values, list) or not values:
        return None
    first = values[0]
    return first.get("value") if isinstance(first, dict) else None


def insights_to_map(rows: list[dict[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for row in rows:
        name = str(row.get("name") or "")
        if name:
            out[name] = first_lifetime_value(row)
    return out


def discover_pages(client: MetaClient, business_id: str | None) -> tuple[list[PageInfo], list[PullIssue]]:
    pages: dict[str, PageInfo] = {}
    issues: list[PullIssue] = []
    fields = "id,name,access_token,link,instagram_business_account{id,username}"
    calls: list[tuple[str, str]] = []
    if business_id:
        calls.append((f"{business_id}/owned_pages", "business_owned_pages"))
    calls.append(("me/accounts", "me_accounts"))

    for node, step in calls:
        try:
            rows = client.get_all(node, step=step, params={"fields": fields, "limit": PAGE_LIMIT})
        except MetaApiError as exc:
            issues.append(PullIssue(node, step, str(exc)))
            continue
        for row in rows:
            page_id = str(row.get("id") or "")
            if not page_id:
                continue
            ig = row.get("instagram_business_account") if isinstance(row.get("instagram_business_account"), dict) else {}
            pages[page_id] = PageInfo(
                id=page_id,
                name=str(row.get("name") or ""),
                access_token=str(row.get("access_token") or ""),
                link=str(row.get("link") or ""),
                instagram_id=str(ig.get("id") or ""),
                instagram_username=str(ig.get("username") or ""),
            )
    return list(pages.values()), issues


def page_lookup(pages: list[PageInfo]) -> dict[str, PageInfo]:
    out: dict[str, PageInfo] = {}
    for page in pages:
        for key in [page.id, page.name, page.link.rstrip("/")]:
            if key:
                out[key.casefold()] = page
        if page.link:
            parsed = urllib.parse.urlparse(page.link)
            slug = parsed.path.strip("/")
            if slug:
                out[slug.casefold()] = page
    return out


def parse_fb_direct_url(url: str, pages: list[PageInfo]) -> tuple[str | None, str | None]:
    parsed = urllib.parse.urlparse(url)
    path_parts = [part for part in parsed.path.split("/") if part]
    query = urllib.parse.parse_qs(parsed.query)
    page_id = None
    post_id = None

    if "story_fbid" in query:
        post_id = query["story_fbid"][0]
        page_id = (query.get("id") or [""])[0] or None
    if len(path_parts) >= 3 and path_parts[-2] in {"posts", "videos", "reel"}:
        post_id = path_parts[-1]
        page_key = path_parts[-3] if len(path_parts) >= 3 else ""
        page = page_lookup(pages).get(page_key.casefold())
        page_id = page.id if page else (page_key if page_key.isdigit() else None)
    if len(path_parts) >= 2 and path_parts[0].isdigit() and path_parts[1].isdigit():
        page_id, post_id = path_parts[0], path_parts[1]
    if page_id and post_id:
        return page_id, f"{page_id}_{post_id}" if "_" not in post_id else post_id
    return None, post_id


def resolve_open_graph_url(client: MetaClient, url: str) -> str | None:
    payload = client.request_json(
        "GET",
        "",
        step="resolve_url_open_graph",
        params={"id": url, "fields": "og_object{id},engagement"},
    )
    og = payload.get("og_object") if isinstance(payload.get("og_object"), dict) else {}
    og_id = str(og.get("id") or "")
    return og_id or None


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # type: ignore[no-untyped-def]
        return None


def first_redirect_location(url: str) -> str | None:
    request = urllib.request.Request(
        url,
        method="GET",
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            )
        },
    )
    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(request, timeout=60) as response:
            return response.headers.get("Location")
    except urllib.error.HTTPError as exc:
        if exc.code in {301, 302, 303, 307, 308}:
            return exc.headers.get("Location")
        raise


def mbasic_share_url(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    parts = [part for part in parsed.path.split("/") if part]
    if len(parts) >= 3 and parts[0] == "share" and parts[1] == "p":
        return f"https://mbasic.facebook.com/share/p/{parts[2]}/"
    return None


def fetch_public_redirect(url: str) -> str:
    candidates = [candidate for candidate in [mbasic_share_url(url), url] if candidate]
    last_error: Exception | None = None
    for candidate in candidates:
        try:
            location = first_redirect_location(candidate)
            if location:
                return urllib.parse.urljoin(candidate, location)
        except Exception as exc:
            last_error = exc
    if last_error:
        raise last_error
    return url


def find_fb_post_by_permalink(
    clients_by_page: dict[str, MetaClient],
    pages: list[PageInfo],
    url: str,
    *,
    max_pages: int,
) -> tuple[PageInfo, dict[str, Any]] | None:
    target = normalize_url_for_match(url)
    for page in pages:
        page_client = clients_by_page.get(page.id)
        if not page_client:
            continue
        rows = page_client.get_all(
            f"{page.id}/posts",
            step=f"search_page_posts_{page.id}",
            params={"fields": "id,permalink_url,created_time", "limit": PAGE_LIMIT},
            max_pages=max_pages,
        )
        for row in rows:
            permalink = str(row.get("permalink_url") or "")
            if normalize_url_for_match(permalink) == target:
                return page, row
    return None


def normalize_url_for_match(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    host = parsed.netloc.lower().replace("www.", "").replace("m.", "")
    path = parsed.path.rstrip("/")
    return f"{host}{path}"


def get_fb_object(client: MetaClient, post_id: str) -> dict[str, Any]:
    fields = ",".join(
        [
            "id",
            "created_time",
            "permalink_url",
            "from{id,name}",
            "comments.limit(0).summary(true)",
            "shares",
            "reactions.limit(0).summary(true)",
        ]
    )
    return client.request_json("GET", post_id, step="fb_object_fields", params={"fields": fields})


def get_fb_insights(client: MetaClient, post_id: str) -> dict[str, Any]:
    try:
        rows = client.get_all(
            f"{post_id}/insights",
            step="fb_post_insights",
            params={"metric": ",".join(FB_INSIGHT_METRICS), "period": "lifetime"},
        )
        return insights_to_map(rows)
    except MetaApiError:
        pass
    insights: dict[str, Any] = {}
    for metric in FB_INSIGHT_METRICS:
        try:
            rows = client.get_all(
                f"{post_id}/insights",
                step=f"fb_post_insight_{metric}",
                params={"metric": metric, "period": "lifetime"},
            )
            insights.update(insights_to_map(rows))
        except MetaApiError:
            continue
    return insights


def fb_row_from_object(post: dict[str, Any], insights: dict[str, Any], fallback_url: str) -> OrganicRow:
    comments = post.get("comments") if isinstance(post.get("comments"), dict) else {}
    comments_summary = comments.get("summary") if isinstance(comments.get("summary"), dict) else {}
    reactions = post.get("reactions") if isinstance(post.get("reactions"), dict) else {}
    reactions_summary = reactions.get("summary") if isinstance(reactions.get("summary"), dict) else {}
    shares = post.get("shares") if isinstance(post.get("shares"), dict) else {}
    from_obj = post.get("from") if isinstance(post.get("from"), dict) else {}
    reaction_breakdown = insights.get("post_reactions_by_type_total")
    if isinstance(reaction_breakdown, dict):
        likes = sum(int_value(v) for v in reaction_breakdown.values())
    else:
        likes = int_value(reactions_summary.get("total_count"))
    action_breakdown = insights.get("post_activity_by_action_type")
    comments_count = int_value(comments_summary.get("total_count"))
    shares_count = int_value(shares.get("count"))
    if isinstance(action_breakdown, dict):
        comments_count = int_value(action_breakdown.get("comment")) or comments_count
        shares_count = int_value(action_breakdown.get("share")) or shares_count
        likes = int_value(action_breakdown.get("like")) or likes
    engagement_total = likes + comments_count + shares_count
    return OrganicRow(
        platform="facebook",
        account=str(from_obj.get("name") or from_obj.get("id") or ""),
        post_url=str(post.get("permalink_url") or fallback_url),
        post_id=str(post.get("id") or ""),
        created_time=str(post.get("created_time") or ""),
        reach=str(int_value(insights.get("post_total_media_view_unique"))),
        impressions=str(int_value(insights.get("post_media_view"))),
        likes=str(likes),
        comments=str(comments_count),
        shares=str(shares_count),
        saved="",
        engagement_total=str(engagement_total),
    )


def resolve_and_pull_fb_url(
    system_client: MetaClient,
    pages: list[PageInfo],
    url: str,
    *,
    max_search_pages: int,
) -> tuple[OrganicRow | None, list[PullIssue]]:
    issues: list[PullIssue] = []
    clients_by_page = {
        page.id: system_client.with_token(page.access_token)
        for page in pages
        if page.id and page.access_token
    }
    page_id, post_id = parse_fb_direct_url(url, pages)
    if not post_id:
        try:
            final_url = fetch_public_redirect(url)
            if final_url != url:
                page_id, post_id = parse_fb_direct_url(final_url, pages)
                url = final_url
        except Exception as exc:
            issues.append(PullIssue(url, "fetch_public_redirect", str(exc)))
    if not post_id:
        try:
            og_id = resolve_open_graph_url(system_client, url)
            if og_id:
                post_id = og_id
        except MetaApiError as exc:
            issues.append(PullIssue(url, "resolve_open_graph_url", str(exc)))
    page_client = clients_by_page.get(page_id or "") if page_id else None
    if not page_client and page_id:
        issues.append(PullIssue(url, "page_token_lookup", f"No page access token for page_id={page_id}"))
    if post_id and page_client:
        try:
            post = get_fb_object(page_client, post_id)
            insights = get_fb_insights(page_client, post_id)
            return fb_row_from_object(post, insights, url), issues
        except MetaApiError as exc:
            issues.append(PullIssue(url, "fb_direct_pull", str(exc)))
    if post_id and not page_client:
        for page in pages:
            candidate_client = clients_by_page.get(page.id)
            if not candidate_client:
                continue
            candidate_id = post_id if "_" in post_id else f"{page.id}_{post_id}"
            try:
                post = get_fb_object(candidate_client, candidate_id)
                insights = get_fb_insights(candidate_client, candidate_id)
                return fb_row_from_object(post, insights, url), issues
            except MetaApiError as exc:
                issues.append(PullIssue(candidate_id, f"fb_candidate_pull_{page.id}", str(exc)))
    try:
        found = find_fb_post_by_permalink(clients_by_page, pages, url, max_pages=max_search_pages)
        if found:
            page, post_summary = found
            page_client = clients_by_page[page.id]
            post = get_fb_object(page_client, str(post_summary.get("id")))
            insights = get_fb_insights(page_client, str(post_summary.get("id")))
            return fb_row_from_object(post, insights, url), issues
    except MetaApiError as exc:
        issues.append(PullIssue(url, "fb_permalink_search", str(exc)))
    return None, issues


def is_instagram_url(url: str) -> bool:
    return "instagram.com" in urllib.parse.urlparse(url).netloc.lower()


def is_facebook_url(url: str) -> bool:
    host = urllib.parse.urlparse(url).netloc.lower()
    return "facebook.com" in host or "fb.watch" in host


def parse_instagram_shortcode(url: str) -> str | None:
    parts = [part for part in urllib.parse.urlparse(url).path.split("/") if part]
    for marker in ["p", "reel", "tv"]:
        if marker in parts:
            idx = parts.index(marker)
            if idx + 1 < len(parts):
                return parts[idx + 1]
    return None


def ig_accounts_from_pages(pages: list[PageInfo]) -> list[PageInfo]:
    return [page for page in pages if page.instagram_id]


def find_ig_media_by_shortcode(
    client: MetaClient,
    ig_id: str,
    shortcode: str,
    *,
    max_pages: int,
) -> dict[str, Any] | None:
    fields = "id,caption,media_type,media_product_type,permalink,shortcode,timestamp,like_count,comments_count"
    rows = client.get_all(
        f"{ig_id}/media",
        step=f"ig_media_search_{ig_id}",
        params={"fields": fields, "limit": PAGE_LIMIT},
        max_pages=max_pages,
    )
    for row in rows:
        if str(row.get("shortcode") or "") == shortcode or shortcode in str(row.get("permalink") or ""):
            return row
    return None


def get_ig_insights(client: MetaClient, media_id: str) -> tuple[dict[str, Any], list[PullIssue]]:
    issues: list[PullIssue] = []
    try:
        rows = client.get_all(
            f"{media_id}/insights",
            step="ig_media_insights",
            params={"metric": ",".join(IG_INSIGHT_METRICS)},
        )
        return insights_to_map(rows), issues
    except MetaApiError as exc:
        issues.append(PullIssue(media_id, "ig_media_insights_all", str(exc)))
    insights: dict[str, Any] = {}
    for metric in IG_INSIGHT_METRICS:
        try:
            rows = client.get_all(
                f"{media_id}/insights",
                step=f"ig_media_insight_{metric}",
                params={"metric": metric},
            )
            insights.update(insights_to_map(rows))
        except MetaApiError as exc:
            issues.append(PullIssue(media_id, f"ig_media_insight_{metric}", str(exc)))
    return insights, issues


def ig_row_from_media(account_name: str, media: dict[str, Any], insights: dict[str, Any]) -> OrganicRow:
    likes = int_value(insights.get("likes")) or int_value(media.get("like_count"))
    comments = int_value(insights.get("comments")) or int_value(media.get("comments_count"))
    shares = int_value(insights.get("shares"))
    saved = int_value(insights.get("saved"))
    engagement_total = int_value(insights.get("total_interactions")) or (likes + comments + shares + saved)
    return OrganicRow(
        platform="instagram",
        account=account_name,
        post_url=str(media.get("permalink") or ""),
        post_id=str(media.get("id") or ""),
        created_time=str(media.get("timestamp") or ""),
        reach=str(int_value(insights.get("reach"))),
        impressions=str(int_value(insights.get("impressions")) or int_value(insights.get("views"))),
        likes=str(likes),
        comments=str(comments),
        shares=str(shares),
        saved=str(saved),
        engagement_total=str(engagement_total),
    )


def resolve_and_pull_ig_url(
    system_client: MetaClient,
    pages: list[PageInfo],
    url: str,
    *,
    max_search_pages: int,
) -> tuple[OrganicRow | None, list[PullIssue]]:
    issues: list[PullIssue] = []
    shortcode = parse_instagram_shortcode(url)
    if not shortcode:
        return None, [PullIssue(url, "parse_instagram_shortcode", "Cannot parse Instagram shortcode")]
    for page in ig_accounts_from_pages(pages):
        try:
            media = find_ig_media_by_shortcode(system_client, page.instagram_id, shortcode, max_pages=max_search_pages)
            if not media:
                continue
            insights, insight_issues = get_ig_insights(system_client, str(media.get("id")))
            issues.extend(insight_issues)
            account_name = page.instagram_username or page.name or page.instagram_id
            return ig_row_from_media(account_name, media, insights), issues
        except MetaApiError as exc:
            issues.append(PullIssue(url, f"ig_search_{page.instagram_id}", str(exc)))
    return None, issues


def list_page_posts(
    client: MetaClient,
    page: PageInfo,
    since: str,
    until: str,
    *,
    max_pages: int,
) -> tuple[list[OrganicRow], list[PullIssue]]:
    issues: list[PullIssue] = []
    if not page.access_token:
        return [], [PullIssue(page.id, "page_token_lookup", f"No page access token for {page.name or page.id}")]
    page_client = client.with_token(page.access_token)
    rows = page_client.get_all(
        f"{page.id}/posts",
        step=f"page_posts_{page.id}",
        params={"fields": "id,permalink_url,created_time", "since": since, "until": until, "limit": PAGE_LIMIT},
        max_pages=max_pages,
    )
    out: list[OrganicRow] = []
    for post_summary in rows:
        post_id = str(post_summary.get("id") or "")
        if not post_id:
            continue
        try:
            post = get_fb_object(page_client, post_id)
            insights = get_fb_insights(page_client, post_id)
            out.append(fb_row_from_object(post, insights, str(post_summary.get("permalink_url") or "")))
        except MetaApiError as exc:
            issues.append(PullIssue(post_id, "page_post_pull", str(exc)))
    return out, issues


def write_csv(path: Path, rows: list[OrganicRow]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow(row.to_csv_row())


def parse_links(args: argparse.Namespace) -> list[str]:
    links: list[str] = []
    for raw in args.link or []:
        links.extend(piece.strip() for piece in raw.split(",") if piece.strip())
    if args.links_file:
        path = Path(args.links_file)
        if not path.is_absolute():
            path = ROOT / path
        links.extend(line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
    return links


def find_page(pages: list[PageInfo], raw: str) -> PageInfo | None:
    lookup = page_lookup(pages)
    key = str(raw or "").strip()
    if not key:
        return None
    return lookup.get(key.casefold())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--credentials", default=str(DEFAULT_CONFIG))
    parser.add_argument("--api-version", default=DEFAULT_API_VERSION)
    parser.add_argument("--market", default="VN", help="Market used in output filename, e.g. VN, EN, JP.")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--link", action="append", help="FB/IG post URL. Can be repeated or comma-separated.")
    parser.add_argument("--links-file", help="Text file containing one FB/IG URL per line.")
    parser.add_argument("--page", help="Page id/name/link to list posts from.")
    parser.add_argument("--since", help="YYYY-MM-DD for --page listing.")
    parser.add_argument("--until", help="YYYY-MM-DD for --page listing.")
    parser.add_argument("--max-search-pages", type=int, default=10, help="Pagination cap when resolving links by search.")
    parser.add_argument("--no-write", action="store_true", help="Read-only probe: do not write CSV.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    credentials_path = Path(args.credentials)
    if not credentials_path.is_absolute():
        credentials_path = ROOT / credentials_path
    out_dir = Path(args.out_dir)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir

    credentials = load_credentials(credentials_path)
    client = MetaClient(str(credentials["access_token"]), api_version=args.api_version)
    pages, discover_issues = discover_pages(client, str(credentials.get("business_id") or ""))
    result = PullResult(pages=pages, issues=discover_issues)

    print(f"Discovered pages: {len(pages)}")
    for page in pages:
        ig_part = f", IG={page.instagram_username or page.instagram_id}" if page.instagram_id else ""
        token_part = "page_token=yes" if page.access_token else "page_token=no"
        print(f"- {page.name or page.id} ({page.id}, {token_part}{ig_part})")

    links = parse_links(args)
    if links:
        for link in links:
            if is_instagram_url(link):
                row, issues = resolve_and_pull_ig_url(client, pages, link, max_search_pages=args.max_search_pages)
            elif is_facebook_url(link):
                row, issues = resolve_and_pull_fb_url(client, pages, link, max_search_pages=args.max_search_pages)
            else:
                row, issues = None, [PullIssue(link, "route_url", "URL is neither facebook.com nor instagram.com")]
            result.issues.extend(issues)
            if row:
                result.rows.append(row)
                print(f"OK\t{link}\t{row.platform}\t{row.post_id}\treach={row.reach}\tengagement_total={row.engagement_total}")
            else:
                print(f"FAIL\t{link}")

    if args.page:
        if not args.since or not args.until:
            raise SystemExit("--page requires --since and --until")
        page = find_page(pages, args.page)
        if not page:
            raise SystemExit(f"Page not found from discovered pages: {args.page}")
        rows, issues = list_page_posts(client, page, args.since, args.until, max_pages=args.max_search_pages)
        result.rows.extend(rows)
        result.issues.extend(issues)
        print(f"Page listing rows: {len(rows)} for {page.name or page.id}")

    if result.rows and not args.no_write:
        date_tag = dt.date.today().strftime("%Y%m%d")
        out_path = out_dir / f"organic_posts_{args.market}_{date_tag}.csv"
        write_csv(out_path, result.rows)
        result.output_path = out_path
        print(f"Wrote {len(result.rows)} rows to {compact_path(out_path)}")
    elif result.rows:
        print("--no-write enabled; CSV not written.")
    else:
        print("No rows pulled; CSV not written.")

    if result.issues:
        print("\nISSUES")
        for issue in result.issues:
            print(f"- {issue.step} | {issue.url_or_id}: {issue.error}")

    return 0 if result.rows else 2


if __name__ == "__main__":
    raise SystemExit(main())
