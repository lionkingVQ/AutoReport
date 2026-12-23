#!/usr/bin/env python3
"""Fill per-post metrics in one campaign Tracking worksheet.

Default mode is dry-run: read the worksheet, extract public post metrics for
rows with "Link to Post", print planned cell updates, and do not write. Use
--commit explicitly to update Google Sheets.
"""
from __future__ import annotations

import argparse
import sys
import time
import unicodedata
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import gspread
from google.oauth2.service_account import Credentials


if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import meta_organic_pull, social_extract  # noqa: E402


DEFAULT_CREDENTIALS = ROOT / "config" / "sa-workspace.json"
DEFAULT_META_CREDENTIALS = ROOT / "config" / "meta-credentials.json"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
OUTPUT_COLUMNS = [
    "total_reach",
    "total_engagement",
    "like",
    "comment",
    "share",
    "save",
]

COLUMN_ALIASES = {
    "content": ["content"],
    "creation_date": ["creation date"],
    "time_to_check": ["time to check"],
    "platform": ["platform", "channel", "social platform"],
    "link": ["link to post", "post link", "link", "url"],
    "total_reach": ["total reach", "reach"],
    "total_engagement": ["total engagement", "engagement"],
    "like": ["like on post", "likes on post", "like", "likes"],
    "comment": ["comment on post", "comments on post", "comment", "comments"],
    "share": ["share on post", "shares on post", "share", "shares"],
    "save": ["save post", "saves post", "save", "saves"],
}

PLATFORM_ALIASES = {
    "fb": "facebook",
    "facebook": "facebook",
    "facebook page": "facebook",
    "ig": "instagram",
    "instagram": "instagram",
    "thread": "threads",
    "threads": "threads",
    "tiktok": "tiktok",
    "tik tok": "tiktok",
    "youtube": "youtube",
    "yt": "youtube",
    "reddit": "reddit",
}


@dataclass
class RowPlan:
    row: int
    platform: str | None
    url: str
    status: str
    reason: str | None
    metrics: dict[str, int | float | None]
    updates: dict[str, str]
    changed_cells: list[gspread.Cell]
    notes: list[str]


@dataclass
class MetaOwnedContext:
    client: meta_organic_pull.MetaClient
    pages: list[meta_organic_pull.PageInfo]
    max_search_pages: int
    notes: list[str]


def norm(value: Any) -> str:
    raw = str(value or "").replace("\xa0", " ").strip()
    decomposed = unicodedata.normalize("NFKD", raw)
    ascii_like = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return " ".join(ascii_like.casefold().split())


def compact(text: str, limit: int = 160) -> str:
    return text if len(text) <= limit else text[: limit - 3] + "..."


def rowcol_to_a1(row: int, col: int) -> str:
    letters = ""
    value = col
    while value:
        value, rem = divmod(value - 1, 26)
        letters = chr(65 + rem) + letters
    return f"{letters}{row}"


def parse_decimal(value: Any) -> Decimal | None:
    text = str(value or "").strip()
    if not text:
        return None
    text = text.replace(",", "").replace(" ", "")
    try:
        return Decimal(text)
    except InvalidOperation:
        return None


def values_equal(existing: str, planned: str) -> bool:
    left = parse_decimal(existing)
    right = parse_decimal(planned)
    if left is not None and right is not None:
        return left == right
    return str(existing or "").strip() == planned.strip()


def format_metric(value: int | float | None) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and not value.is_integer():
        text = f"{value:.6f}".rstrip("0").rstrip(".")
        return text or "0"
    return str(int(value))


def find_header(values: list[list[str]]) -> tuple[int, dict[str, int]]:
    alias_lookup = {
        norm(alias): key
        for key, aliases in COLUMN_ALIASES.items()
        for alias in aliases
    }
    best_row = -1
    best_cols: dict[str, int] = {}
    best_score = 0
    for idx, row in enumerate(values[:30], start=1):
        cols: dict[str, int] = {}
        for col_idx, cell in enumerate(row, start=1):
            key = alias_lookup.get(norm(cell))
            if key and key not in cols:
                cols[key] = col_idx
        score = len({"link", "total_reach", "like", "comment"} & set(cols))
        if score > best_score:
            best_row = idx
            best_cols = cols
            best_score = score
    required = ["link", *OUTPUT_COLUMNS]
    missing = [key for key in required if key not in best_cols]
    if missing:
        raise SystemExit(f"Cannot resolve Tracking columns. Missing: {', '.join(missing)}")
    return best_row, best_cols


def get_cell(row: list[str], col_1based: int) -> str:
    index = col_1based - 1
    return row[index] if 0 <= index < len(row) else ""


def normalize_platform_hint(value: str) -> str | None:
    text = norm(value)
    if not text:
        return None
    if text in PLATFORM_ALIASES:
        return PLATFORM_ALIASES[text]
    for alias, platform in PLATFORM_ALIASES.items():
        if alias in text:
            return platform
    return None


def metric_number(result: dict[str, Any], key: str) -> int | float | None:
    return social_extract.number_or_none(result.get(key))


def engagement_value(result: dict[str, Any], metrics: dict[str, int | float | None]) -> int | float | None:
    stats = result.get("stats") if isinstance(result.get("stats"), dict) else {}
    total = social_extract.first_metric(stats, "total_interactions", "engagement_total")
    if total is not None:
        return total
    parts = [metrics["like"], metrics["comment"], metrics["share"], metrics["save"]]
    known = [value for value in parts if value is not None]
    return sum(known) if known else None


def metrics_from_result(result: dict[str, Any]) -> dict[str, int | float | None]:
    reach = metric_number(result, "reach")
    if reach is None:
        reach = metric_number(result, "impressions")
    if reach is None:
        reach = metric_number(result, "views")
    metrics: dict[str, int | float | None] = {
        "total_reach": reach,
        "total_engagement": None,
        "like": metric_number(result, "likes"),
        "comment": metric_number(result, "comments"),
        "share": metric_number(result, "shares"),
        "save": metric_number(result, "saves"),
    }
    metrics["total_engagement"] = engagement_value(result, metrics)
    return metrics


def read_sheet(spreadsheet_id: str, worksheet_name: str, credentials_path: Path) -> tuple[Any, list[list[str]]]:
    if not credentials_path.exists():
        raise SystemExit(f"Google credentials not found: {credentials_path}")
    creds = Credentials.from_service_account_file(str(credentials_path), scopes=SCOPES)
    client = gspread.authorize(creds)
    worksheet = client.open_by_key(spreadsheet_id).worksheet(worksheet_name)
    return worksheet, worksheet.get_all_values()


def load_meta_owned_context(
    credentials_path: Path,
    *,
    api_version: str,
    max_search_pages: int,
) -> MetaOwnedContext | None:
    if not credentials_path.exists():
        return None
    credentials = meta_organic_pull.load_credentials(credentials_path)
    client = meta_organic_pull.MetaClient(
        str(credentials["access_token"]),
        api_version=api_version,
    )
    pages, issues = meta_organic_pull.discover_pages(client, str(credentials.get("business_id") or ""))
    notes = [f"meta_discovered_pages={len(pages)}"]
    notes.extend(f"{issue.step}: {issue.error}" for issue in issues)
    return MetaOwnedContext(client=client, pages=pages, max_search_pages=max_search_pages, notes=notes)


def owned_row_to_result(row: meta_organic_pull.OrganicRow, source_url: str) -> dict[str, Any]:
    stats = {
        "reach": social_extract.number_or_none(row.reach),
        "impressions": social_extract.number_or_none(row.impressions),
        "likes": social_extract.number_or_none(row.likes),
        "comments": social_extract.number_or_none(row.comments),
        "shares": social_extract.number_or_none(row.shares),
        "saved": social_extract.number_or_none(row.saved),
        "total_interactions": social_extract.number_or_none(row.engagement_total),
    }
    result = social_extract.empty_result(row.platform, source_url)
    result.update(
        {
            "status": "ok",
            "author": row.account,
            "timestamp": row.created_time,
            "resolved_url": row.post_url or source_url,
            "stats": {key: value for key, value in stats.items() if value is not None},
            "notes": ["meta_owned_graph"],
        }
    )
    return social_extract.apply_unified_schema(result)


def extract_meta_owned(url: str, ctx: MetaOwnedContext | None) -> tuple[dict[str, Any] | None, list[str]]:
    if ctx is None:
        return None, []
    platform = social_extract.detect_platform(url)
    if platform not in {"facebook", "instagram"}:
        return None, []
    try:
        if platform == "instagram":
            row, issues = meta_organic_pull.resolve_and_pull_ig_url(
                ctx.client,
                ctx.pages,
                url,
                max_search_pages=ctx.max_search_pages,
            )
        else:
            row, issues = meta_organic_pull.resolve_and_pull_fb_url(
                ctx.client,
                ctx.pages,
                url,
                max_search_pages=ctx.max_search_pages,
            )
    except Exception as exc:
        return None, [f"meta_owned_exception: {type(exc).__name__}: {exc}"]
    notes = [f"meta_owned_{issue.step}: {issue.error}" for issue in issues]
    if row:
        return owned_row_to_result(row, url), notes
    return None, notes or ["meta_owned_not_found"]


def build_row_plan(
    row_number: int,
    row: list[str],
    cols: dict[str, int],
    *,
    no_browser: bool,
    max_images: int,
    meta_owned: MetaOwnedContext | None,
) -> RowPlan | None:
    url = get_cell(row, cols["link"]).strip()
    if not url:
        return None
    platform_hint = normalize_platform_hint(get_cell(row, cols.get("platform", 0))) if cols.get("platform") else None
    result, meta_notes = extract_meta_owned(url, meta_owned)
    if result is None:
        result = social_extract.extract_url(url, max_images=max_images, no_browser=no_browser)
    else:
        result.setdefault("notes", []).extend(meta_notes)
    detected = result.get("platform")
    notes = [str(note) for note in result.get("notes") or []]
    if platform_hint and detected and platform_hint != detected:
        notes.append(f"platform_hint_mismatch: sheet={platform_hint}, url={detected}")
    metrics = metrics_from_result(result)
    updates = {
        key: format_metric(value)
        for key, value in metrics.items()
        if value is not None
    }
    changed_cells: list[gspread.Cell] = []
    for key, value in updates.items():
        col = cols[key]
        existing = get_cell(row, col)
        if not values_equal(existing, value):
            changed_cells.append(gspread.Cell(row=row_number, col=col, value=value))
    return RowPlan(
        row=row_number,
        platform=str(detected or platform_hint or ""),
        url=str(result.get("url") or url),
        status=str(result.get("status") or ""),
        reason=result.get("reason"),
        metrics=metrics,
        updates=updates,
        changed_cells=changed_cells,
        notes=notes,
    )


def build_plans(
    values: list[list[str]],
    header_row: int,
    cols: dict[str, int],
    *,
    no_browser: bool,
    max_images: int,
    meta_owned: MetaOwnedContext | None,
    limit: int,
    sleep_seconds: float,
) -> list[RowPlan]:
    plans: list[RowPlan] = []
    scanned = 0
    for row_number, row in enumerate(values[header_row:], start=header_row + 1):
        if not get_cell(row, cols["link"]).strip():
            continue
        if limit and scanned >= limit:
            break
        scanned += 1
        plan = build_row_plan(
            row_number,
            row,
            cols,
            no_browser=no_browser,
            max_images=max_images,
            meta_owned=meta_owned,
        )
        if plan:
            plans.append(plan)
        if sleep_seconds > 0:
            time.sleep(sleep_seconds)
    return plans


def print_plans(plans: list[RowPlan], cols: dict[str, int]) -> None:
    header = [
        "row",
        "platform",
        "status",
        "reach",
        "engagement",
        "like",
        "comment",
        "share",
        "save",
        "changed_cells",
        "url",
        "notes",
    ]
    print("\t".join(header))
    for plan in plans:
        changed = ",".join(rowcol_to_a1(cell.row, cell.col) for cell in plan.changed_cells)
        values = [
            str(plan.row),
            str(plan.platform or ""),
            plan.status + (f":{plan.reason}" if plan.reason else ""),
            format_metric(plan.metrics["total_reach"]),
            format_metric(plan.metrics["total_engagement"]),
            format_metric(plan.metrics["like"]),
            format_metric(plan.metrics["comment"]),
            format_metric(plan.metrics["share"]),
            format_metric(plan.metrics["save"]),
            changed,
            compact(plan.url, 120),
            compact("; ".join(plan.notes), 180),
        ]
        print("\t".join(values))


def commit_plans(worksheet: Any, plans: list[RowPlan]) -> None:
    cells = [cell for plan in plans for cell in plan.changed_cells]
    if not cells:
        print("No changed cells to update.")
        return
    worksheet.update_cells(cells, value_input_option="USER_ENTERED")
    print(f"Updated {len(cells)} cells.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spreadsheet-id", required=True)
    parser.add_argument("--worksheet", required=True, help="Tracking worksheet name")
    parser.add_argument("--credentials", default=str(DEFAULT_CREDENTIALS))
    parser.add_argument("--meta-credentials", default=str(DEFAULT_META_CREDENTIALS))
    parser.add_argument(
        "--meta-owned",
        choices=["auto", "on", "off"],
        default="auto",
        help="Use Meta Graph fallback for owned FB/IG. auto enables it for worksheet names containing Owned.",
    )
    parser.add_argument("--meta-api-version", default=meta_organic_pull.DEFAULT_API_VERSION)
    parser.add_argument("--meta-max-search-pages", type=int, default=10)
    parser.add_argument("--commit", action="store_true", help="Write changed metric cells. Default is dry-run.")
    parser.add_argument("--dry-run", action="store_true", help="Explicit dry-run flag for readability.")
    parser.add_argument("--no-browser", action="store_true", help="Disable Playwright fallback for IG/FB/Threads.")
    parser.add_argument("--max-images", type=int, default=1, help="Image extraction budget passed to social_extract.")
    parser.add_argument("--limit", type=int, default=0, help="Max linked rows to process; 0 means all.")
    parser.add_argument("--sleep", type=float, default=0.5, help="Pause between public post requests.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.commit and args.dry_run:
        raise SystemExit("Use either --commit or --dry-run, not both.")
    if args.max_images < 1:
        raise SystemExit("--max-images must be >= 1")
    if args.limit < 0:
        raise SystemExit("--limit must be >= 0")

    credentials_path = Path(args.credentials)
    if not credentials_path.is_absolute():
        credentials_path = ROOT / credentials_path
    meta_credentials_path = Path(args.meta_credentials)
    if not meta_credentials_path.is_absolute():
        meta_credentials_path = ROOT / meta_credentials_path

    worksheet, values = read_sheet(args.spreadsheet_id, args.worksheet, credentials_path)
    header_row, cols = find_header(values)
    use_meta_owned = args.meta_owned == "on" or (
        args.meta_owned == "auto" and "owned" in norm(args.worksheet)
    )
    meta_owned = (
        load_meta_owned_context(
            meta_credentials_path,
            api_version=args.meta_api_version,
            max_search_pages=args.meta_max_search_pages,
        )
        if use_meta_owned
        else None
    )
    plans = build_plans(
        values,
        header_row,
        cols,
        no_browser=args.no_browser,
        max_images=args.max_images,
        meta_owned=meta_owned,
        limit=args.limit,
        sleep_seconds=args.sleep,
    )

    print(
        f"Worksheet={args.worksheet} header_row={header_row} linked_rows={len(plans)} "
        f"mode={'COMMIT' if args.commit else 'DRY-RUN'} meta_owned={'on' if meta_owned else 'off'}"
    )
    if meta_owned:
        for note in meta_owned.notes[:20]:
            print(f"META\t{note}")
    print_plans(plans, cols)
    changed = sum(len(plan.changed_cells) for plan in plans)
    print(f"\nPlanned changed cells: {changed}")
    if args.commit:
        commit_plans(worksheet, plans)
    else:
        print("No Google Sheet write executed. Rerun with --commit to write changed cells.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
