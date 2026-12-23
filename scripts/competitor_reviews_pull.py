#!/usr/bin/env python3
"""Pull public competitor reviews from App Store RSS and Google Play.

Output lands in the product's vertical Market Metrics branch resolved by
scripts/product.py.

Google Play note: google-play-scraper review pulls are treated as language
filtered only. This script does not treat country as an effective Play review
filter; when --countries is provided for Play, rows keep that value only as
provenance and coverage records country_filter_effective=false.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from product import ctx, raw_dir, taxonomy, vertical_kb_dir  # noqa: E402


if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


COLUMNS = [
    "store",
    "app_id",
    "app_name",
    "country",
    "lang",
    "review_id",
    "author",
    "rating",
    "title",
    "content",
    "app_version",
    "review_date",
    "vote_sum",
    "vote_count",
    "thumbs_up",
    "reply_content",
    "reply_date",
    "pulled_at",
]

RETRY_STATUSES = {403, 429, 500, 502, 503, 504}
IOS_RSS_URL = "https://itunes.apple.com/{cc}/rss/customerreviews/page={page}/id={app_id}/sortby=mostrecent/json"
IOS_LOOKUP_URL = "https://itunes.apple.com/lookup?id={app_id}&country={cc}"
PACKAGE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+$")
COUNTRY_RE = re.compile(r"^[a-z]{2}$")
LANG_RE = re.compile(r"^[a-z]{2,3}(?:[-_][a-z0-9]+)?$")


class PullError(RuntimeError):
    """User-actionable pull failure."""


@dataclass(frozen=True)
class PullTarget:
    store: str
    app_id: str
    country: str = ""
    lang: str = ""


@dataclass
class FetchResult:
    rows: list[dict[str, str]]
    app_name: str = ""
    pages_read: int = 0
    error: str = ""
    notes: list[str] | None = None


@dataclass
class WriteResult:
    path: Path
    fetched_rows: int
    new_rows: int
    total_rows: int
    oldest_review_date: str
    newest_review_date: str


def utc_stamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse_ymd(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid date {value!r}; expected YYYY-MM-DD.") from exc


def split_list(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in re.split(r"[,\s]+", value) if item.strip()]


def normalize_countries(value: str | None) -> list[str]:
    out = []
    bad = []
    for item in split_list(value):
        norm = item.lower()
        if COUNTRY_RE.match(norm):
            out.append(norm)
        else:
            bad.append(item)
    if bad:
        raise PullError("Invalid country code(s): " + ", ".join(bad))
    return unique(out)


def normalize_langs(value: str | None) -> list[str]:
    out = []
    bad = []
    for item in split_list(value):
        norm = item.lower()
        if LANG_RE.match(norm):
            out.append(norm)
        else:
            bad.append(item)
    if bad:
        raise PullError("Invalid language code(s): " + ", ".join(bad))
    return unique(out)


def unique(items: Iterable[str]) -> list[str]:
    seen = set()
    out = []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def safe_file_token(value: str) -> str:
    token = re.sub(r"[^A-Za-z0-9_.-]+", "_", value.strip())
    token = token.strip("._-")
    if not token:
        raise PullError(f"Cannot use empty token in filename for value {value!r}.")
    return token


def label(obj: Any) -> str:
    if isinstance(obj, dict):
        val = obj.get("label")
        return "" if val is None else str(val)
    if obj is None:
        return ""
    return str(obj)


def nested_label(obj: dict[str, Any], key: str) -> str:
    return label(obj.get(key))


def normalize_dt(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, datetime):
        dt = value
    else:
        text = str(value).strip()
        if not text:
            return ""
        try:
            dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return text
    if dt.tzinfo is None:
        return dt.isoformat(timespec="seconds")
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def review_day(row: dict[str, str]) -> str:
    value = row.get("review_date") or ""
    return value[:10] if len(value) >= 10 else ""


def synthetic_review_id(store: str, app_id: str, row: dict[str, str]) -> str:
    payload = "\x1f".join(
        [
            store,
            app_id,
            row.get("author", ""),
            row.get("rating", ""),
            row.get("title", ""),
            row.get("content", ""),
            row.get("review_date", ""),
        ]
    )
    return "synthetic_" + hashlib.sha1(payload.encode("utf-8")).hexdigest()[:20]


def http_json(url: str, *, sleep_seconds: float, tries: int = 4) -> dict[str, Any]:
    last_error = ""
    for attempt in range(tries):
        req = urllib.request.Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0 public-review-puller",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=90) as response:
                raw = response.read()
                return json.loads(raw.decode("utf-8-sig"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            last_error = f"HTTP {exc.code} {exc.reason}: {body}"
            if exc.code in RETRY_STATUSES and attempt + 1 < tries:
                time.sleep(max(sleep_seconds, 1.0) * (attempt + 1))
                continue
            raise PullError(last_error) from exc
        except urllib.error.URLError as exc:
            last_error = f"URL error: {exc}"
            if attempt + 1 < tries:
                time.sleep(max(sleep_seconds, 1.0) * (attempt + 1))
                continue
            raise PullError(last_error) from exc
        except json.JSONDecodeError as exc:
            raise PullError(f"JSON decode error for {url}: {exc}") from exc
    raise PullError(last_error or f"Request failed for {url}")


def as_entries(feed: dict[str, Any]) -> list[dict[str, Any]]:
    entries = feed.get("entry") or []
    if isinstance(entries, dict):
        return [entries]
    if isinstance(entries, list):
        return [entry for entry in entries if isinstance(entry, dict)]
    return []


def parse_ios_entries(
    payload: dict[str, Any],
    *,
    app_id: str,
    country: str,
    since: date | None,
    pulled_at: str,
) -> tuple[list[dict[str, str]], str, bool, int]:
    feed = payload.get("feed") if isinstance(payload, dict) else {}
    feed = feed if isinstance(feed, dict) else {}
    rows: list[dict[str, str]] = []
    app_name = ""
    saw_older_than_since = False
    raw_review_count = 0

    for entry in as_entries(feed):
        candidate_name = nested_label(entry, "im:name")
        if candidate_name and not app_name:
            app_name = candidate_name
        if "im:rating" not in entry:
            continue
        raw_review_count += 1
        review_date = normalize_dt(nested_label(entry, "updated"))
        day = review_date[:10] if len(review_date) >= 10 else ""
        if since and day and day < since.isoformat():
            saw_older_than_since = True
            continue
        row = {
            "store": "ios",
            "app_id": app_id,
            "app_name": app_name,
            "country": country,
            "lang": "",
            "review_id": nested_label(entry, "id"),
            "author": label(((entry.get("author") or {}).get("name") or {}) if isinstance(entry.get("author"), dict) else ""),
            "rating": nested_label(entry, "im:rating"),
            "title": nested_label(entry, "title"),
            "content": nested_label(entry, "content"),
            "app_version": nested_label(entry, "im:version"),
            "review_date": review_date,
            "vote_sum": nested_label(entry, "im:voteSum"),
            "vote_count": nested_label(entry, "im:voteCount"),
            "thumbs_up": "",
            "reply_content": "",
            "reply_date": "",
            "pulled_at": pulled_at,
        }
        if not row["review_id"]:
            row["review_id"] = synthetic_review_id("ios", app_id, row)
        rows.append(row)
    return rows, app_name, saw_older_than_since, raw_review_count


def lookup_ios_name(app_id: str, country: str, sleep_seconds: float) -> str:
    url = IOS_LOOKUP_URL.format(app_id=app_id, cc=country)
    payload = http_json(url, sleep_seconds=sleep_seconds, tries=2)
    results = payload.get("results") if isinstance(payload, dict) else None
    if isinstance(results, list) and results:
        name = results[0].get("trackName") if isinstance(results[0], dict) else ""
        return str(name or "")
    return ""


def fetch_ios_reviews(target: PullTarget, args: argparse.Namespace, pulled_at: str) -> FetchResult:
    rows: list[dict[str, str]] = []
    app_name = ""
    pages_read = 0
    notes: list[str] = []
    try:
        for page in range(1, args.max_pages + 1):
            url = IOS_RSS_URL.format(cc=target.country, page=page, app_id=target.app_id)
            payload = http_json(url, sleep_seconds=args.sleep)
            pages_read += 1
            page_rows, page_app_name, saw_older, raw_review_count = parse_ios_entries(
                payload,
                app_id=target.app_id,
                country=target.country,
                since=args.since,
                pulled_at=pulled_at,
            )
            if page_app_name and not app_name:
                app_name = page_app_name
            if raw_review_count == 0:
                notes.append(f"empty_page={page}")
                if args.sleep and page < args.max_pages:
                    time.sleep(args.sleep)
                continue
            rows.extend(page_rows)
            if saw_older:
                break
            if args.sleep and page < args.max_pages:
                time.sleep(args.sleep)
        if not app_name and target.country:
            try:
                app_name = lookup_ios_name(target.app_id, target.country, args.sleep)
            except PullError as exc:
                notes.append(f"lookup_error: {exc}")
        if app_name:
            for row in rows:
                row["app_name"] = row.get("app_name") or app_name
        return FetchResult(rows=rows, app_name=app_name, pages_read=pages_read, notes=notes)
    except PullError as exc:
        return FetchResult(rows=rows, app_name=app_name, pages_read=pages_read, error=str(exc), notes=notes)


def fetch_play_reviews(target: PullTarget, args: argparse.Namespace, pulled_at: str) -> FetchResult:
    try:
        from google_play_scraper import Sort
        from google_play_scraper import app as play_app
        from google_play_scraper import reviews as play_reviews
    except ImportError as exc:  # pragma: no cover - depends on local environment
        raise PullError(
            "Missing dependency google-play-scraper. Install repo dependencies with "
            "python -m pip install -r requirements.txt."
        ) from exc

    app_name = ""
    notes: list[str] = []
    try:
        try:
            info = play_app(target.app_id, lang=target.lang)
            if isinstance(info, dict):
                app_name = str(info.get("title") or "")
        except Exception as exc:  # noqa: BLE001
            notes.append(f"lookup_error: {exc}")

        raw_rows, _token = play_reviews(
            target.app_id,
            lang=target.lang,
            sort=Sort.NEWEST,
            count=args.count,
        )
    except Exception as exc:  # noqa: BLE001
        return FetchResult(rows=[], app_name=app_name, pages_read=1, error=str(exc), notes=notes)

    rows: list[dict[str, str]] = []
    country_value = ",".join(args.countries or [])
    for item in raw_rows:
        if not isinstance(item, dict):
            continue
        review_date = normalize_dt(item.get("at"))
        day = review_date[:10] if len(review_date) >= 10 else ""
        if args.since and day and day < args.since.isoformat():
            continue
        row = {
            "store": "play",
            "app_id": target.app_id,
            "app_name": app_name,
            "country": country_value,
            "lang": target.lang,
            "review_id": str(item.get("reviewId") or ""),
            "author": str(item.get("userName") or ""),
            "rating": "" if item.get("score") is None else str(item.get("score")),
            "title": "",
            "content": str(item.get("content") or ""),
            "app_version": str(item.get("reviewCreatedVersion") or ""),
            "review_date": review_date,
            "vote_sum": "",
            "vote_count": "",
            "thumbs_up": "" if item.get("thumbsUpCount") is None else str(item.get("thumbsUpCount")),
            "reply_content": str(item.get("replyContent") or ""),
            "reply_date": normalize_dt(item.get("repliedAt")),
            "pulled_at": pulled_at,
        }
        if not row["review_id"]:
            row["review_id"] = synthetic_review_id("play", target.app_id, row)
        rows.append(row)
    return FetchResult(rows=rows, app_name=app_name, pages_read=1, notes=notes)


def output_path(out_dir: Path, target: PullTarget) -> Path:
    axis = target.country if target.store == "ios" else target.lang
    return out_dir / f"{target.store}_reviews_{safe_file_token(target.app_id)}_{safe_file_token(axis)}.csv"


def read_existing(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return [{col: str(row.get(col) or "") for col in COLUMNS} for row in reader]


def review_date_bounds(rows: list[dict[str, str]]) -> tuple[str, str]:
    days = sorted({review_day(row) for row in rows if review_day(row)})
    if not days:
        return "", ""
    return days[0], days[-1]


def write_upsert(path: Path, rows: list[dict[str, str]]) -> WriteResult:
    existing = read_existing(path)
    by_id: dict[str, dict[str, str]] = {}
    for row in existing:
        rid = row.get("review_id") or synthetic_review_id(row.get("store", ""), row.get("app_id", ""), row)
        row["review_id"] = rid
        by_id[rid] = row

    new_rows = 0
    for row in rows:
        clean = {col: str(row.get(col) or "") for col in COLUMNS}
        rid = clean.get("review_id") or synthetic_review_id(clean.get("store", ""), clean.get("app_id", ""), clean)
        clean["review_id"] = rid
        if rid not in by_id:
            new_rows += 1
        by_id[rid] = clean

    merged = list(by_id.values())
    merged.sort(key=lambda item: (item.get("review_date") or "", item.get("review_id") or ""), reverse=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(merged)

    oldest, newest = review_date_bounds(merged)
    return WriteResult(
        path=path,
        fetched_rows=len(rows),
        new_rows=new_rows,
        total_rows=len(merged),
        oldest_review_date=oldest,
        newest_review_date=newest,
    )


def read_file_status(path: Path) -> tuple[int, str, str]:
    rows = read_existing(path)
    oldest, newest = review_date_bounds(rows)
    return len(rows), oldest, newest


def load_coverage(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {
            "_doc": (
                "Public competitor review pull ledger. Each run records store, app, "
                "storefront/language, new rows, total rows, review date coverage, "
                "pages read, raw error text if any, and pulled_at."
            ),
            "runs": [],
        }
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = {}
    if not isinstance(data, dict):
        data = {"_legacy": data}
    if not isinstance(data.get("runs"), list):
        data["runs"] = []
    data.setdefault(
        "_doc",
        "Public competitor review pull ledger. See runs[] for per-target pull records.",
    )
    return data


def append_coverage(
    coverage_path: Path,
    *,
    target: PullTarget,
    app_name: str,
    write: WriteResult | None,
    existing_status: tuple[int, str, str] | None,
    fetched_rows: int,
    pages_read: int,
    error: str,
    notes: list[str],
    pulled_at: str,
    requested_countries: list[str] | None = None,
) -> None:
    if write is not None:
        total_rows = write.total_rows
        new_rows = write.new_rows
        oldest = write.oldest_review_date
        newest = write.newest_review_date
        out = write.path
    else:
        total_rows, oldest, newest = existing_status or (0, "", "")
        new_rows = 0
        out = output_path(coverage_path.parent, target)

    entry = {
        "store": target.store,
        "app_id": target.app_id,
        "app_name": app_name,
        "country": target.country if target.store == "ios" else "",
        "lang": target.lang if target.store == "play" else "",
        "country_filter_effective": target.store == "ios",
        "new_rows": new_rows,
        "fetched_rows": fetched_rows,
        "total_rows": total_rows,
        "oldest_review_date": oldest,
        "newest_review_date": newest,
        "pages_read": pages_read,
        "output": out.relative_to(ROOT).as_posix() if out.is_absolute() else out.as_posix(),
        "error": error,
        "notes": notes,
        "pulled_at": pulled_at,
    }
    if target.store == "play":
        entry["requested_countries"] = ",".join(requested_countries or [])
        entry["country_filter_effective"] = False

    coverage = load_coverage(coverage_path)
    coverage["runs"].append(entry)
    coverage_path.parent.mkdir(parents=True, exist_ok=True)
    coverage_path.write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def split_markdown_row(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return []
    return [cell.strip() for cell in stripped.strip("|").split("|")]


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell.strip()) for cell in cells)


def backtick_values(cell: str) -> list[str]:
    return [match.strip() for match in re.findall(r"`([^`]+)`", cell)]


def parse_kb_competitors(path: Path) -> tuple[list[str], list[str]]:
    if not path.exists():
        raise PullError(f"Competitor KB file not found: {path.relative_to(ROOT).as_posix()}")
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    tables: list[list[str]] = []
    current: list[str] = []
    for line in lines + [""]:
        if line.strip().startswith("|"):
            current.append(line)
        elif current:
            tables.append(current)
            current = []

    preferred_ios: list[str] = []
    preferred_play: list[str] = []
    fallback_ios: list[str] = []
    fallback_play: list[str] = []

    for table in tables:
        if len(table) < 3:
            continue
        headers = split_markdown_row(table[0])
        if not headers:
            continue
        lowered = [h.strip().lower() for h in headers]
        try:
            ios_idx = lowered.index("ios")
        except ValueError:
            continue
        play_idx = next((idx for idx, h in enumerate(lowered) if h in {"android", "play", "google play"}), None)
        if play_idx is None:
            continue
        if not is_separator_row(split_markdown_row(table[1])):
            continue

        target_ios = preferred_ios if "#" in lowered else fallback_ios
        target_play = preferred_play if "#" in lowered else fallback_play
        for row_line in table[2:]:
            cells = split_markdown_row(row_line)
            if len(cells) <= max(ios_idx, play_idx):
                continue
            for token in backtick_values(cells[ios_idx]):
                if token.isdigit():
                    target_ios.append(token)
            for token in backtick_values(cells[play_idx]):
                if PACKAGE_RE.match(token):
                    target_play.append(token)

    ios = preferred_ios or fallback_ios
    play = preferred_play or fallback_play
    return unique(ios), unique(play)


def parse_direct_apps(store: str, raw_apps: str | None) -> tuple[list[str], list[str]]:
    tokens = split_list(raw_apps)
    ios: list[str] = []
    play: list[str] = []
    for token in tokens:
        if store == "ios":
            if not token.isdigit():
                raise PullError(f"iOS app id must be numeric: {token}")
            ios.append(token)
        elif store == "play":
            if not PACKAGE_RE.match(token):
                raise PullError(f"Play app id must be a package name: {token}")
            play.append(token)
        else:
            if token.isdigit():
                ios.append(token)
            elif PACKAGE_RE.match(token):
                play.append(token)
            else:
                raise PullError(f"Cannot classify app id for --store both: {token}")
    return unique(ios), unique(play)


def resolve_apps(args: argparse.Namespace, product_code: str) -> tuple[list[str], list[str], Path | None]:
    ios_apps, play_apps = parse_direct_apps(args.store, args.apps)
    kb_path = None
    if args.from_kb:
        kb_path = vertical_kb_dir("competitors.md", code=product_code)
        kb_ios, kb_play = parse_kb_competitors(kb_path)
        ios_apps.extend(kb_ios)
        play_apps.extend(kb_play)
    return unique(ios_apps), unique(play_apps), kb_path


def build_targets(
    store: str,
    ios_apps: list[str],
    play_apps: list[str],
    countries: list[str],
    langs: list[str],
) -> list[PullTarget]:
    targets: list[PullTarget] = []
    if store in {"ios", "both"}:
        for app_id in ios_apps:
            for country in countries:
                targets.append(PullTarget(store="ios", app_id=app_id, country=country))
    if store in {"play", "both"}:
        for app_id in play_apps:
            for lang in langs:
                targets.append(PullTarget(store="play", app_id=app_id, lang=lang))
    return targets


def print_plan(
    *,
    product_code: str,
    vertical: str,
    out_dir: Path,
    ios_apps: list[str],
    play_apps: list[str],
    countries: list[str],
    langs: list[str],
    kb_path: Path | None,
) -> None:
    print("competitor_reviews_pull dry-run")
    print(f"product: {product_code}")
    print(f"vertical: {vertical}")
    print(f"output_dir: {out_dir.relative_to(ROOT).as_posix()}")
    if kb_path:
        print(f"kb_source: {kb_path.relative_to(ROOT).as_posix()}")
    print("ios_apps: " + (", ".join(ios_apps) if ios_apps else "(none)"))
    print("play_apps: " + (", ".join(play_apps) if play_apps else "(none)"))
    print("countries: " + (", ".join(countries) if countries else "(not provided)"))
    print("langs: " + (", ".join(langs) if langs else "(not provided)"))
    if not countries:
        print("note: live iOS pulls require --countries.")
    if not langs:
        print("note: live Play pulls require --langs.")


def run_selftest() -> int:
    import tempfile
    from types import SimpleNamespace

    pulled_at = "2000-01-02T03:04:05Z"
    ios_payload = {
        "feed": {
            "entry": [
                {"im:name": {"label": "Fixture App"}},
                {
                    "id": {"label": "r1"},
                    "author": {"name": {"label": "author"}},
                    "im:rating": {"label": "5"},
                    "title": {"label": "title"},
                    "content": {"label": "content"},
                    "im:version": {"label": "1.0"},
                    "updated": {"label": "2000-01-02T00:00:00-00:00"},
                    "im:voteSum": {"label": "2"},
                    "im:voteCount": {"label": "3"},
                },
                {
                    "id": {"label": "old"},
                    "author": {"name": {"label": "author"}},
                    "im:rating": {"label": "1"},
                    "title": {"label": "old"},
                    "content": {"label": "old"},
                    "updated": {"label": "1999-12-31T00:00:00-00:00"},
                },
            ]
        }
    }
    rows, app_name, saw_older, raw_count = parse_ios_entries(
        ios_payload,
        app_id="1" * 10,
        country="zz",
        since=date(2000, 1, 1),
        pulled_at=pulled_at,
    )
    assert app_name == "Fixture App", app_name
    assert saw_older is True and raw_count == 2, (saw_older, raw_count)
    assert len(rows) == 1 and rows[0]["review_id"] == "r1", rows

    md = """
| # | Name | iOS | Android |
|---|------|-----|---------|
| 1 | A | `1111111111` - label `bundle.fixture` | `pkg.fixture.app` - label |
| 2 | B | no | none |
| 3 | C | `2222222222` | `pkg.fixture.other` |
"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        kb = root / "competitors.md"
        kb.write_text(md, encoding="utf-8")
        kb_ios, kb_play = parse_kb_competitors(kb)
        assert kb_ios == ["1111111111", "2222222222"], kb_ios
        assert kb_play == ["pkg.fixture.app", "pkg.fixture.other"], kb_play

        out = root / "out.csv"
        wr1 = write_upsert(out, rows)
        wr2 = write_upsert(out, rows)
        assert wr1.new_rows == 1 and wr1.total_rows == 1, wr1
        assert wr2.new_rows == 0 and wr2.total_rows == 1, wr2

        args = SimpleNamespace(countries=[], since=date(2000, 1, 1), count=1)
        play_target = PullTarget(store="play", app_id="pkg.fixture.app", lang="xx")
        play_item = {
            "reviewId": "p1",
            "userName": "u",
            "score": 4,
            "content": "body",
            "thumbsUpCount": 7,
            "reviewCreatedVersion": "2.0",
            "at": datetime(2000, 1, 2, tzinfo=timezone.utc),
            "replyContent": "reply",
            "repliedAt": datetime(2000, 1, 3, tzinfo=timezone.utc),
        }
        row = {
            "store": "play",
            "app_id": play_target.app_id,
            "app_name": "",
            "country": "",
            "lang": play_target.lang,
            "review_id": str(play_item["reviewId"]),
            "author": str(play_item["userName"]),
            "rating": str(play_item["score"]),
            "title": "",
            "content": str(play_item["content"]),
            "app_version": str(play_item["reviewCreatedVersion"]),
            "review_date": normalize_dt(play_item["at"]),
            "vote_sum": "",
            "vote_count": "",
            "thumbs_up": str(play_item["thumbsUpCount"]),
            "reply_content": str(play_item["replyContent"]),
            "reply_date": normalize_dt(play_item["repliedAt"]),
            "pulled_at": pulled_at,
        }
        assert row["reply_date"].startswith("2000-01-03"), row
        assert args.count == 1
    print("competitor_reviews_pull selftest OK")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Pull public competitor reviews into vertical Market Metrics CSV files.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--product", help="Product code from config/projects.json.")
    parser.add_argument("--store", choices=["ios", "play", "both"], default="both")
    parser.add_argument("--apps", help="Comma or space separated app ids: numeric for iOS, package name for Play.")
    parser.add_argument("--from-kb", action="store_true", help="Read app ids from vertical competitors.md.")
    parser.add_argument("--countries", help="Comma separated iOS storefront codes. For Play this is provenance only.")
    parser.add_argument("--langs", help="Comma separated Play language codes.")
    parser.add_argument("--max-pages", type=int, default=10, help="Maximum App Store RSS pages per storefront.")
    parser.add_argument("--count", type=int, default=500, help="Maximum Google Play reviews per language.")
    parser.add_argument("--since", type=parse_ymd, help="Keep reviews on or after this YYYY-MM-DD date.")
    parser.add_argument("--sleep", type=float, default=0.0, help="Seconds to sleep between network calls.")
    parser.add_argument("--dry-run", action="store_true", help="Print the pull plan without network or writes.")
    parser.add_argument("--selftest", action="store_true", help="Run offline fixtures and exit.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.selftest:
        try:
            return run_selftest()
        except AssertionError as exc:
            print(f"SELFTEST FAIL: {exc}", file=sys.stderr)
            return 1

    try:
        if not args.product:
            raise PullError("--product is required.")
        if not args.apps and not args.from_kb:
            raise PullError("Provide --apps, --from-kb, or both.")
        if args.max_pages < 1:
            raise PullError("--max-pages must be >= 1.")
        if args.count < 1:
            raise PullError("--count must be >= 1.")
        if args.sleep < 0:
            raise PullError("--sleep must be >= 0.")

        product_code = ctx(args.product).code
        vertical = str(taxonomy(product_code).get("language") or "")
        countries = normalize_countries(args.countries)
        langs = normalize_langs(args.langs)
        ios_apps, play_apps, kb_path = resolve_apps(args, product_code)

        if args.store in {"ios", "both"} and not ios_apps and not args.dry_run:
            raise PullError("No iOS app ids resolved for this pull.")
        if args.store in {"play", "both"} and not play_apps and not args.dry_run:
            raise PullError("No Play app ids resolved for this pull.")
        if args.store in {"ios", "both"} and ios_apps and not countries and not args.dry_run:
            raise PullError("--countries is required for live iOS pulls.")
        if args.store in {"play", "both"} and play_apps and not langs and not args.dry_run:
            raise PullError("--langs is required for live Play pulls.")

        year = str(date.today().year)
        out_dir = raw_dir("Market Metrics", year, "Reviews", code=product_code, ensure=not args.dry_run)
        if args.dry_run:
            print_plan(
                product_code=product_code,
                vertical=vertical,
                out_dir=out_dir,
                ios_apps=ios_apps if args.store in {"ios", "both"} else [],
                play_apps=play_apps if args.store in {"play", "both"} else [],
                countries=countries,
                langs=langs,
                kb_path=kb_path,
            )
            return 0

        targets = build_targets(args.store, ios_apps, play_apps, countries, langs)
        pulled_at = utc_stamp()
        coverage_path = out_dir / "_pull_coverage.json"
        had_error = False

        for target in targets:
            path = output_path(out_dir, target)
            if target.store == "ios":
                fetched = fetch_ios_reviews(target, args, pulled_at)
            else:
                fetched = fetch_play_reviews(target, args, pulled_at)
            notes = list(fetched.notes or [])
            write = None
            existing_status = None
            if fetched.error:
                had_error = True
                existing_status = read_file_status(path)
                print(f"ERROR {target.store} {target.app_id}: {fetched.error}", file=sys.stderr)
            else:
                write = write_upsert(path, fetched.rows)
                print(
                    f"{target.store} {target.app_id} "
                    f"{target.country or target.lang}: fetched={write.fetched_rows} "
                    f"new={write.new_rows} total={write.total_rows} -> "
                    f"{write.path.relative_to(ROOT).as_posix()}"
                )
            append_coverage(
                coverage_path,
                target=target,
                app_name=fetched.app_name,
                write=write,
                existing_status=existing_status,
                fetched_rows=len(fetched.rows),
                pages_read=fetched.pages_read,
                error=fetched.error,
                notes=notes,
                pulled_at=pulled_at,
                requested_countries=countries,
            )
        print(f"coverage: {coverage_path.relative_to(ROOT).as_posix()}")
        return 1 if had_error else 0
    except PullError as exc:
        parser.exit(2, f"ERROR: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
