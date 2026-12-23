#!/usr/bin/env python3
"""Pull organic Facebook Page post metrics from the Meta Graph API.

The script is stdlib-only and reads credentials from config/meta-credentials.json.
It never prints access tokens. Example:

  python scripts/meta_organic_post_pull.py --links URL1 URL2 \
      --dates 2026-07-23 2026-07-25 --page-name Mazii
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "meta-credentials.json"
BASE_URL = "https://graph.facebook.com"
DEFAULT_VERSION = "v21.0"
INSIGHT_FALLBACK_VERSIONS = ("v20.0", "v19.0", "v18.0", "v17.0")
REACH_METRICS = (
    "post_impressions_unique",
    "post_impressions_organic_unique",
    "post_impressions",
    "post_impressions_organic",
)
SAVE_METRICS = ("post_saves", "post_saved", "post_activity_by_action_type")
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
MOBILE_USER_AGENT = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 Mobile/15E148 FBAN/FBIOS"
)
TRANSIENT_HTTP = {429, 500, 502, 503, 504}


class PullError(RuntimeError):
    """An API/network failure whose message includes the response body."""


def load_credentials(path: Path) -> tuple[str, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PullError(f"Cannot read credentials at {path}: {exc}") from exc
    token, business_id = data.get("access_token"), data.get("business_id")
    if not token or not business_id:
        raise PullError("Credential JSON must contain non-empty access_token and business_id")
    return str(token), str(business_id)


def request_json(url: str, *, step: str, retries: int = 4) -> dict[str, Any]:
    safe_url = re.sub(r"([?&]access_token=)[^&]+", r"\1<redacted>", url)
    for attempt in range(retries + 1):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                body = response.read().decode("utf-8", errors="replace")
            payload = json.loads(body)
            if not isinstance(payload, dict):
                raise PullError(f"{step} returned non-object JSON: {body}")
            if "error" in payload:
                raise PullError(f"{step} failed for {safe_url}: {body}")
            return payload
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            message = f"{step} failed: HTTP {exc.code} for {safe_url}: {body}"
            if exc.code not in TRANSIENT_HTTP or attempt == retries:
                raise PullError(message) from exc
            print(f"WARNING: {message}; retrying", file=sys.stderr)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            if attempt == retries:
                raise PullError(f"{step} failed for {safe_url}: {exc}") from exc
            print(f"WARNING: {step} transient failure: {exc}; retrying", file=sys.stderr)
        time.sleep(min(2**attempt, 12))
    raise AssertionError("unreachable")


def graph(node: str, token: str, params: dict[str, Any], version: str, step: str) -> dict[str, Any]:
    query = {**params, "access_token": token}
    url = f"{BASE_URL}/{version}/{node.lstrip('/')}?{urllib.parse.urlencode(query)}"
    return request_json(url, step=step)


def paginate(node: str, token: str, params: dict[str, Any], version: str, step: str) -> list[dict[str, Any]]:
    payload = graph(node, token, params, version, step)
    rows: list[dict[str, Any]] = []
    while True:
        rows.extend(item for item in payload.get("data", []) if isinstance(item, dict))
        next_url = payload.get("paging", {}).get("next")
        if not next_url:
            return rows
        payload = request_json(next_url, step=f"{step} pagination")


def get_page(page_name: str, user_token: str, version: str) -> tuple[str, str]:
    pages = paginate("me/accounts", user_token, {"fields": "id,name,access_token", "limit": 100}, version, "list managed pages")
    matches = [p for p in pages if p.get("name") == page_name]
    if len(matches) != 1:
        names = [str(p.get("name")) for p in pages]
        raise PullError(f"Expected exactly one managed page named {page_name!r}; found {len(matches)}. Managed pages: {names}")
    page = matches[0]
    if not page.get("id") or not page.get("access_token"):
        raise PullError(f"Managed page {page_name!r} response lacks id or access_token")
    return str(page["id"]), str(page["access_token"])


def resolve_share_url(url: str) -> tuple[str | None, str | None]:
    """Follow a public share link; return (final URL, error text)."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": MOBILE_USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as response:
            body = response.read().decode("utf-8", errors="replace")
            canonical = re.search(
                r'<meta\s+(?:property=["\']og:url["\']\s+content|content)=["\']([^"\']+)',
                body, flags=re.IGNORECASE,
            )
            if canonical:
                return html.unescape(canonical.group(1)), None
            link = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)', body, re.IGNORECASE)
            return (html.unescape(link.group(1)) if link else response.geturl()), None
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return None, f"HTTP {exc.code}: {body}"
    except (urllib.error.URLError, TimeoutError) as exc:
        return None, str(exc)


def url_tokens(url: str | None) -> set[str]:
    if not url:
        return set()
    decoded = urllib.parse.unquote(url)
    tokens = set(re.findall(r"(?:story_fbid=|/posts/|/videos/)([A-Za-z0-9]+)", decoded))
    path = urllib.parse.urlparse(decoded).path.rstrip("/")
    trailing = path.rsplit("/", 1)[-1]
    if trailing.isdigit():
        tokens.add(trailing)
    tokens.update(re.findall(r"\b(pfbid[A-Za-z0-9]+)\b", decoded))
    return tokens


def post_tokens(post: dict[str, Any]) -> set[str]:
    result = url_tokens(str(post.get("permalink_url", "")))
    post_id = str(post.get("id", ""))
    if post_id:
        result.add(post_id)
        result.add(post_id.rsplit("_", 1)[-1])
    return result


def match_posts(
    links: list[str], dates: list[str] | None, posts: list[dict[str, Any]],
) -> tuple[list[dict[str, Any] | None], list[str | None], list[str]]:
    matches: list[dict[str, Any] | None] = [None] * len(links)
    errors: list[str | None] = [None] * len(links)
    methods: list[str] = [""] * len(links)
    used: set[str] = set()
    unresolved: list[int] = []

    for i, link in enumerate(links):
        final_url, redirect_error = resolve_share_url(link)
        wanted = url_tokens(final_url)
        candidates = [p for p in posts if wanted & post_tokens(p)]
        if len(candidates) == 1:
            matches[i], methods[i] = candidates[0], "redirect_id"
            used.add(str(candidates[0].get("id")))
        else:
            unresolved.append(i)
            detail = f"final_url={final_url!r}; extracted_tokens={sorted(wanted)}"
            if redirect_error:
                detail += f"; redirect_error={redirect_error}"
            if len(candidates) > 1:
                detail += f"; ambiguous redirect match ({len(candidates)} posts)"
            errors[i] = detail

    if dates:
        groups: dict[str, list[int]] = {}
        for i in unresolved:
            groups.setdefault(dates[i], []).append(i)
        for date, indices in groups.items():
            candidates = sorted(
                [p for p in posts if str(p.get("created_time", ""))[:10] == date and str(p.get("id")) not in used],
                key=lambda p: str(p.get("created_time", "")),
            )
            if len(candidates) == len(indices):
                for i, post in zip(indices, candidates):
                    matches[i], methods[i] = post, "date_order_fallback"
                    errors[i] = None
                    used.add(str(post.get("id")))
            elif len(candidates) == 1 and len(indices) == 1:
                matches[indices[0]], methods[indices[0]] = candidates[0], "date_fallback"
                errors[indices[0]] = None
                used.add(str(candidates[0].get("id")))
            else:
                for i in indices:
                    errors[i] = (errors[i] or "") + f"; date fallback ambiguous: {len(candidates)} unmatched posts for {len(indices)} links on {date}"
    return matches, errors, methods


def extract_insight_value(payload: dict[str, Any], metric: str) -> int | None:
    data = payload.get("data", [])
    if not data and isinstance(payload.get("insights"), dict):
        data = payload["insights"].get("data", [])
    if not data:
        return None
    values = data[0].get("values", [])
    if not values:
        return None
    value = values[-1].get("value")
    if metric == "post_activity_by_action_type" and isinstance(value, dict):
        for key, candidate in value.items():
            if "sav" in str(key).lower():
                try:
                    return int(candidate)
                except (TypeError, ValueError):
                    return None
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def post_id_forms(post: dict[str, Any], graph_page_id: str) -> list[tuple[str, str]]:
    graph_id = str(post["id"])
    story_id = graph_id.rsplit("_", 1)[-1]
    permalink = str(post.get("permalink_url", ""))
    permalink_match = re.search(r"facebook\.com/(\d+)/posts/", permalink)
    candidates = [
        ("page_full", f"{graph_page_id}_{story_id}"),
        ("bare_story", story_id),
    ]
    if permalink_match:
        candidates.insert(1, ("permalink_full", f"{permalink_match.group(1)}_{story_id}"))
    unique: list[tuple[str, str]] = []
    seen: set[str] = set()
    for label, value in candidates:
        if value not in seen:
            unique.append((label, value))
            seen.add(value)
    return unique


def probe_insight(
    id_forms: list[tuple[str, str]], metrics: tuple[str, ...], token: str,
    *, allow_unique_field_expansion: bool = False,
) -> tuple[int | None, dict[str, str] | None, list[dict[str, str]]]:
    errors: list[dict[str, str]] = []
    for metric in metrics:
        for version in INSIGHT_FALLBACK_VERSIONS:
            for id_form, post_id in id_forms:
                try:
                    payload = graph(
                        f"{post_id}/insights", token, {"metric": metric}, version,
                        f"insight probe {version} {metric} {id_form} {post_id}",
                    )
                    value = extract_insight_value(payload, metric)
                    if value is not None:
                        return value, {"version": version, "metric": metric, "id_form": id_form, "post_id": post_id, "path": "edge"}, errors
                    errors.append({"version": version, "metric": metric, "id_form": id_form, "path": "edge", "error": "response contained no usable value"})
                except PullError as exc:
                    errors.append({"version": version, "metric": metric, "id_form": id_form, "path": "edge", "error": str(exc)})
        if metric == "post_impressions_unique" and allow_unique_field_expansion:
            for version in INSIGHT_FALLBACK_VERSIONS:
                for id_form, post_id in id_forms:
                    try:
                        payload = graph(
                            post_id, token, {"fields": "insights.metric(post_impressions_unique)"}, version,
                            f"field expansion probe {version} post_impressions_unique {id_form} {post_id}",
                        )
                        value = extract_insight_value(payload, metric)
                        if value is not None:
                            return value, {"version": version, "metric": metric, "id_form": id_form, "post_id": post_id, "path": "field_expansion"}, errors
                        errors.append({"version": version, "metric": metric, "id_form": id_form, "path": "field_expansion", "error": "response contained no usable value"})
                    except PullError as exc:
                        errors.append({"version": version, "metric": metric, "id_form": id_form, "path": "field_expansion", "error": str(exc)})
    return None, None, errors


def count_summary(post: dict[str, Any], field: str) -> int:
    try:
        return int(post.get(field, {}).get("summary", {}).get("total_count", 0))
    except (TypeError, ValueError, AttributeError):
        return 0


def cell(value: Any) -> str:
    return "null" if value is None else str(value).replace("\n", " ")


def print_table(rows: list[dict[str, Any]]) -> None:
    columns = ["index", "share_link", "matched_permalink", "created_time", "reach", "reach_organic", "reactions", "comments", "shares", "saves", "engagement"]
    rendered = [[cell(row.get(c)) for c in columns] for row in rows]
    widths = [max(len(columns[i]), *(len(row[i]) for row in rendered)) for i in range(len(columns))]
    print(" | ".join(c.ljust(widths[i]) for i, c in enumerate(columns)))
    print("-+-".join("-" * w for w in widths))
    for row in rendered:
        print(" | ".join(row[i].ljust(widths[i]) for i in range(len(columns))))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--links", nargs="+", required=True, help="Facebook share/permalink URLs")
    parser.add_argument("--dates", nargs="+", help="Optional YYYY-MM-DD per link for fallback matching")
    parser.add_argument("--page-name", default="Mazii")
    parser.add_argument("--since", help="Published-post lower bound (default: min date minus 1 day)")
    parser.add_argument("--until", help="Published-post upper bound, exclusive (default: max date plus 2 days)")
    parser.add_argument("--api-version", default=DEFAULT_VERSION)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = parser.parse_args()
    if args.dates and len(args.dates) != len(args.links):
        parser.error("--dates must contain exactly one date per --links URL")
    if not args.dates and (not args.since or not args.until):
        parser.error("Supply --dates, or supply both --since and --until")
    return args


def main() -> int:
    args = parse_args()
    try:
        user_token, business_id = load_credentials(args.config)
        # Reading business_id is intentional: validate the required credential contract.
        if not business_id.strip():
            raise PullError("business_id is empty")
        page_id, page_token = get_page(args.page_name, user_token, args.api_version)
        if args.dates:
            parsed = [dt.date.fromisoformat(value) for value in args.dates]
            since = args.since or (min(parsed) - dt.timedelta(days=1)).isoformat()
            until = args.until or (max(parsed) + dt.timedelta(days=2)).isoformat()
        else:
            since, until = args.since, args.until
        fields = "id,created_time,permalink_url,message,shares,reactions.limit(0).summary(true),comments.limit(0).summary(true)"
        posts = paginate(
            f"{page_id}/published_posts", page_token,
            {"fields": fields, "since": since, "until": until, "limit": 100},
            args.api_version, "list published posts",
        )
        matches, match_errors, methods = match_posts(args.links, args.dates, posts)
        if any(post is None for post in matches):
            inventory: dict[str, int] = {}
            for post in posts:
                day = str(post.get("created_time", ""))[:10] or "<missing>"
                inventory[day] = inventory.get(day, 0) + 1
            print(f"PUBLISHED_POST_INVENTORY: {json.dumps(inventory, sort_keys=True)}", file=sys.stderr)
        rows: list[dict[str, Any]] = []
        warnings: list[str] = []
        for i, (link, post) in enumerate(zip(args.links, matches), 1):
            if post is None:
                rows.append({"index": i, "share_link": link})
                continue
            post_id = str(post["id"])
            id_forms = post_id_forms(post, page_id)
            reach, reach_source, reach_errors = probe_insight(
                id_forms, REACH_METRICS, page_token, allow_unique_field_expansion=True,
            )
            organic, organic_source, organic_errors = probe_insight(
                id_forms, ("post_impressions_organic_unique", "post_impressions_organic"), page_token,
            )
            saves, saves_source, saves_errors = probe_insight(id_forms, SAVE_METRICS, page_token)
            for label, source in (("reach", reach_source), ("reach_organic", organic_source), ("saves", saves_source)):
                if source:
                    print(
                        f"INSIGHT SUCCESS post {i} {label}: version={source['version']} "
                        f"metric={source['metric']} id_form={source['id_form']} path={source['path']}",
                        file=sys.stderr,
                    )
            if reach is None:
                unique_errors = [error for error in reach_errors if error["metric"] == "post_impressions_unique"]
                warnings.append(f"post {i} reach unavailable; post_impressions_unique probes: {json.dumps(unique_errors, ensure_ascii=False)}")
            if organic is None:
                warnings.append(f"post {i} reach_organic unavailable: {json.dumps(organic_errors, ensure_ascii=False)}")
            if saves is None:
                warnings.append(f"post {i} saves unavailable: {json.dumps(saves_errors, ensure_ascii=False)}")
            reactions = count_summary(post, "reactions")
            comments = count_summary(post, "comments")
            try:
                shares = int(post.get("shares", {}).get("count", 0))
            except (TypeError, ValueError, AttributeError):
                shares = 0
            rows.append({
                "index": i, "share_link": link, "matched_permalink": post.get("permalink_url"),
                "created_time": post.get("created_time"), "reach": reach,
                "reach_organic": organic, "reactions": reactions, "comments": comments,
                "shares": shares, "saves": saves, "engagement": reactions + comments + shares,
            })
            print(f"MATCH {i}: {methods[i - 1]} -> {post_id}", file=sys.stderr)
        print_table(rows)
        failures = [(i + 1, args.links[i], error) for i, error in enumerate(match_errors) if matches[i] is None]
        if failures:
            print("\nUNMATCHED POSTS:", file=sys.stderr)
            for i, link, error in failures:
                print(f"{i}. {link}: {error}", file=sys.stderr)
        if warnings:
            print("\nWARNINGS:", file=sys.stderr)
            for warning in warnings:
                print(warning, file=sys.stderr)
        return 2 if failures else 0
    except (PullError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
