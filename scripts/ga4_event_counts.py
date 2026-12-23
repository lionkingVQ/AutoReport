"""Count GA4 event names from the local events_slim cache.

This script never queries BigQuery. It reads CSV.GZ cache files produced by
scripts/ga4_single_pass_extract.py and emits per-event counts.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable

from ga4_bq_query import (
    configure_windows_utf8,
    repo_path,
)

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, load_product_json, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DEFAULT_CONFIG = "config/growth_config.json"
SLIM_DIR = raw_dir(code=PROJECT) / "GA4" / "events_slim"
OUTPUT_FIELDS = ["event_name", "market", "platform", "param_value", "count", "unique_users"]
EVENT_ABSENT_MARKER = "__event_absent_from_cache__"

MARKET_COUNTRY = {
    "JP": "Japan",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "TW": "Taiwan",
    "US": "United States",
}
COUNTRY_MARKET = {country.lower(): market for market, country in MARKET_COUNTRY.items()}

LEGACY_FILE_RE = re.compile(
    r"^events_slim_(?P<market>[A-Za-z]+)_(?P<platform>[A-Za-z]+)_"
    r"(?P<start>\d{8})_(?P<end>\d{8})\.csv\.gz$"
)


@dataclass(frozen=True)
class CacheInfo:
    path: Path
    layout: str
    market: str | None = None
    platform: str | None = None
    start: date | None = None
    end: date | None = None


@dataclass
class CountBucket:
    count: int
    users: set[str]


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(repo_path("."))).replace("\\", "/")


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def parse_yyyymmdd(value: str, arg_name: str) -> date:
    text = (value or "").replace("-", "")
    if not re.fullmatch(r"\d{8}", text):
        raise ValueError(f"{arg_name} must be YYYYMMDD or YYYY-MM-DD: {value}")
    try:
        return datetime.strptime(text, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def daterange(start: date, end: date) -> Iterable[date]:
    for offset in range((end - start).days + 1):
        yield start + timedelta(days=offset)


def date_from_suffix(value: str) -> date | None:
    text = str(value or "").strip()
    if not re.fullmatch(r"\d{8}", text):
        return None
    try:
        return datetime.strptime(text, "%Y%m%d").date()
    except ValueError:
        return None


def param_column(key: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_]+", "_", key.strip().lower()).strip("_")
    if safe and safe[0].isdigit():
        safe = f"p_{safe}"
    return f"param_{safe or 'value'}"


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def open_slim_text(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", newline="")
    return path.open("r", encoding="utf-8-sig", newline="")


def slim_manifest_for(path: Path) -> Path:
    return path.with_suffix(path.suffix + ".manifest.json")


def read_manifest(path: Path) -> dict[str, Any]:
    manifest = slim_manifest_for(path)
    if not manifest.exists():
        return {}
    try:
        return json.loads(manifest.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return {}


def manifest_event_names(path: Path) -> set[str]:
    manifest = read_manifest(path)
    schema = manifest.get("schema") if isinstance(manifest.get("schema"), dict) else {}
    names: set[str] = set()
    for key in ("event_name_union", "event_level_event_names", "user_day_aggregate_event_names"):
        values = schema.get(key)
        if isinstance(values, list):
            names.update(str(value) for value in values if str(value))
    return names


def read_header(path: Path) -> list[str]:
    with open_slim_text(path) as handle:
        reader = csv.reader(handle)
        try:
            return next(reader)
        except StopIteration:
            return []


def load_json(path_text: str) -> dict[str, Any]:
    # Tham số phân tích đọc theo SẢN PHẨM: khối của sản phẩm đang xét, không mượn khối
    # của sản phẩm khác (mượn thì tra event không tồn tại và trả 0 chứ không báo lỗi).
    return load_product_json(repo_path(path_text, must_exist=True))


def resolve_dotted_path(config: dict[str, Any], dotted_path: str) -> Any:
    current: Any = config
    for part in dotted_path.split("."):
        if isinstance(current, dict) and part in current:
            current = current[part]
            continue
        raise ValueError(f"config/growth_config.json has no dotted path: {dotted_path}")
    return current


def resolve_events(value: str, config_path: str = DEFAULT_CONFIG) -> list[str]:
    text = (value or "").strip()
    if not text:
        raise ValueError("--events must not be empty")
    if text.startswith("@"):
        config = load_json(config_path)
        resolved = resolve_dotted_path(config, text[1:])
        if isinstance(resolved, list):
            events = [str(item).strip() for item in resolved]
        elif isinstance(resolved, str):
            events = [item.strip() for item in resolved.split(",")]
        else:
            raise ValueError(f"{text} must resolve to a list or comma-separated string")
    else:
        events = [item.strip() for item in text.split(",")]
    events = [event for event in events if event]
    if not events:
        raise ValueError("--events resolved to an empty event list")
    return list(dict.fromkeys(events))


def parse_path_part(path: Path, prefix: str) -> str | None:
    for part in path.parts:
        if part.startswith(prefix):
            return part[len(prefix):]
    return None


def parse_legacy_info(path: Path) -> CacheInfo:
    match = LEGACY_FILE_RE.match(path.name)
    market = platform = None
    start = end = None
    if match:
        market = match.group("market").upper()
        platform = normalize_platform(match.group("platform"))
        start = date_from_suffix(match.group("start"))
        end = date_from_suffix(match.group("end"))

    manifest = read_manifest(path)
    window = manifest.get("window") if isinstance(manifest.get("window"), dict) else {}
    market = str(manifest.get("market_filter") or market or parse_path_part(path, "market=") or "").upper() or None
    platform = normalize_platform(str(manifest.get("platform_filter") or platform or parse_path_part(path, "platform=") or "")) or None
    start = date_from_suffix(str(window.get("start_date") or manifest.get("date") or "")) or start
    end = date_from_suffix(str(window.get("end_date") or manifest.get("date") or "")) or end
    return CacheInfo(path=path, layout="legacy", market=market, platform=platform, start=start, end=end)


def is_under_daily_partition(path: Path) -> bool:
    return any(re.fullmatch(r"date=\d{8}", part or "") for part in path.parts)


def discover_legacy_files(slim_dir: Path) -> list[CacheInfo]:
    if not slim_dir.exists():
        return []
    output = []
    for path in sorted(slim_dir.rglob("*.csv.gz")):
        if not path.is_file() or is_under_daily_partition(path):
            continue
        output.append(parse_legacy_info(path))
    return output


def daily_cache_files(slim_dir: Path, day: date) -> list[CacheInfo]:
    day_dir = slim_dir / f"date={suffix(day)}"
    if not day_dir.exists():
        return []
    output = []
    for path in sorted(day_dir.glob("part-*.csv.gz")):
        if path.is_file():
            output.append(CacheInfo(path=path, layout="daily", start=day, end=day))
    return output


def cache_covers_day(info: CacheInfo, day: date) -> bool:
    if info.start is None or info.end is None:
        return False
    return info.start <= day <= info.end


def cache_matches_filters(info: CacheInfo, market: str | None, platform: str | None) -> bool:
    if market and info.market and info.market.upper() != market:
        return False
    if platform and info.platform and info.platform.lower() != platform:
        return False
    return True


def cache_group_key(info: CacheInfo) -> tuple[str, str, str]:
    return (info.market or "", info.platform or "", info.path.parent.as_posix())


def span_days(info: CacheInfo) -> int:
    if info.start is None or info.end is None:
        return 10**9
    return (info.end - info.start).days


def choose_narrower(existing: CacheInfo | None, candidate: CacheInfo) -> CacheInfo:
    if existing is None:
        return candidate
    if span_days(candidate) != span_days(existing):
        return candidate if span_days(candidate) < span_days(existing) else existing
    if candidate.path.stat().st_mtime != existing.path.stat().st_mtime:
        return candidate if candidate.path.stat().st_mtime > existing.path.stat().st_mtime else existing
    return candidate if str(candidate.path) < str(existing.path) else existing


def build_cache_plan(
    *,
    slim_dir: Path,
    start: date,
    end: date,
    market: str | None,
    platform: str | None,
) -> tuple[dict[Path, set[date]], list[date], list[date], list[date]]:
    assigned: dict[Path, set[date]] = defaultdict(set)
    daily_days: list[date] = []
    legacy_days: list[date] = []
    missing_days: list[date] = []
    legacy_files = discover_legacy_files(slim_dir)

    for day in daterange(start, end):
        daily_infos = [
            info for info in daily_cache_files(slim_dir, day)
            if cache_matches_filters(info, market, platform)
        ]
        if daily_infos:
            daily_days.append(day)
            for info in daily_infos:
                assigned[info.path].add(day)
            continue

        by_group: dict[tuple[str, str, str], CacheInfo] = {}
        for info in legacy_files:
            if not cache_covers_day(info, day):
                continue
            if not cache_matches_filters(info, market, platform):
                continue
            key = cache_group_key(info)
            by_group[key] = choose_narrower(by_group.get(key), info)

        if by_group:
            legacy_days.append(day)
            for info in by_group.values():
                assigned[info.path].add(day)
        else:
            missing_days.append(day)

    return assigned, missing_days, daily_days, legacy_days


def normalize_market(row: dict[str, str]) -> str:
    market = str(row.get("market") or "").strip().upper()
    if market:
        return market
    country = str(row.get("country") or "").strip().lower()
    return COUNTRY_MARKET.get(country, country.upper() if country else "")


def normalize_platform(value: str) -> str:
    text = str(value or "").strip().lower()
    if text == "ios":
        return "ios"
    if text == "android":
        return "android"
    return text


def row_platform(row: dict[str, str]) -> str:
    platform = normalize_platform(str(row.get("platform") or ""))
    if platform:
        return platform
    return normalize_platform(str(row.get("ga4_platform") or ""))


def row_matches_market(row: dict[str, str], market: str | None) -> bool:
    if not market:
        return True
    country = MARKET_COUNTRY[market]
    return normalize_market(row) == market or str(row.get("country") or "") == country


def row_matches_platform(row: dict[str, str], platform: str | None) -> bool:
    if not platform:
        return True
    return row_platform(row) == platform


def parse_event_count(row: dict[str, str]) -> int:
    value = str(row.get("event_count") or "").strip()
    if not value:
        return 1
    try:
        count = int(float(value))
    except ValueError:
        return 1
    return max(count, 0)


def scalar_param_value(value: Any) -> str:
    if isinstance(value, dict):
        for key in ("string_value", "int_value", "float_value", "double_value"):
            if value.get(key) not in (None, ""):
                return value_to_text(value[key])
        if "value" in value:
            return scalar_param_value(value["value"])
        return ""
    if isinstance(value, list):
        return json.dumps(value, ensure_ascii=False)
    return value_to_text(value)


def params_cell_value(cell: str, key: str) -> str:
    if not cell:
        return ""
    try:
        payload = json.loads(cell)
    except json.JSONDecodeError:
        return ""
    if isinstance(payload, dict):
        if key in payload:
            return scalar_param_value(payload[key])
        params = payload.get("event_params") or payload.get("params")
        if isinstance(params, list):
            return params_list_value(params, key)
    if isinstance(payload, list):
        return params_list_value(payload, key)
    return ""


def params_list_value(items: list[Any], key: str) -> str:
    for item in items:
        if not isinstance(item, dict):
            continue
        if str(item.get("key") or item.get("name") or "") != key:
            continue
        if "value" in item:
            return scalar_param_value(item["value"])
        return scalar_param_value(item)
    return ""


def extract_param_value(row: dict[str, str], param_key: str, fields: set[str]) -> str:
    column = param_column(param_key)
    if column in fields:
        return str(row.get(column) or "")
    if "params" in fields:
        return params_cell_value(str(row.get("params") or ""), param_key)
    if "event_params" in fields:
        return params_cell_value(str(row.get("event_params") or ""), param_key)
    return ""


def write_csv(handle, rows: list[dict[str, Any]]) -> None:
    writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({field: value_to_text(row.get(field)) for field in OUTPUT_FIELDS})


def output_rows(
    groups: dict[tuple[str, str, str, str], CountBucket],
    present_combos: set[tuple[str, str]],
    cache_event_names: set[str],
    events: list[str],
    *,
    param_requested: bool,
    param_available: bool,
    param_key: str | None,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if param_requested and not param_available:
        rows.append(
            {
                "event_name": "__caveat__",
                "market": "",
                "platform": "",
                "param_value": f"param {param_key!r} unavailable in events_slim; totals shown without breakdown",
                "count": 0,
                "unique_users": 0,
            }
        )

    effective_groups = dict(groups)
    if present_combos:
        for event_name in events:
            marker = EVENT_ABSENT_MARKER if event_name not in cache_event_names else ""
            for market, platform in present_combos:
                key = (event_name, market, platform, marker)
                if not param_requested or not param_available:
                    effective_groups.setdefault(key, CountBucket(0, set()))
                elif not any(group[0] == event_name and group[1] == market and group[2] == platform for group in groups):
                    effective_groups.setdefault(key, CountBucket(0, set()))

    for event_name, market, platform, param_value in sorted(effective_groups):
        bucket = effective_groups[(event_name, market, platform, param_value)]
        rows.append(
            {
                "event_name": event_name,
                "market": market,
                "platform": platform,
                "param_value": param_value,
                "count": bucket.count,
                "unique_users": len(bucket.users),
            }
        )
    return rows


def count_events(
    *,
    file_dates: dict[Path, set[date]],
    events: list[str],
    start: date,
    end: date,
    market: str | None,
    platform: str | None,
    param_key: str | None,
) -> tuple[list[dict[str, Any]], int, int, bool, list[Path], list[str]]:
    event_set = set(events)
    groups: dict[tuple[str, str, str, str], CountBucket] = {}
    present_combos: set[tuple[str, str]] = set()
    cache_event_names: set[str] = set()
    source_rows = 0
    matched_rows = 0
    param_available = False
    files_missing_param: list[Path] = []

    for path in sorted(file_dates):
        allowed_dates = file_dates[path]
        fields_list = read_header(path)
        fields = set(fields_list)
        cache_event_names.update(manifest_event_names(path))
        file_param_available = False
        if param_key:
            file_param_available = (
                param_column(param_key) in fields
                or "params" in fields
                or "event_params" in fields
            )
            param_available = param_available or file_param_available
            if not file_param_available:
                files_missing_param.append(path)

        with open_slim_text(path) as handle:
            reader = csv.DictReader(handle)
            row_fields = set(reader.fieldnames or fields_list)
            for row in reader:
                event_day = date_from_suffix(str(row.get("event_date") or row.get("event_day") or ""))
                if event_day is None:
                    continue
                if event_day < start or event_day > end or event_day not in allowed_dates:
                    continue
                if not row_matches_market(row, market) or not row_matches_platform(row, platform):
                    continue

                row_market = normalize_market(row)
                platform_value = row_platform(row)
                if row_market and platform_value:
                    present_combos.add((row_market, platform_value))
                source_rows += 1

                event_name = str(row.get("event_name") or "")
                if event_name:
                    cache_event_names.add(event_name)
                if event_name not in event_set:
                    continue
                matched_rows += 1
                param_value = ""
                if param_key and param_available and file_param_available:
                    param_value = extract_param_value(row, param_key, row_fields)
                key = (event_name, row_market, platform_value, param_value)
                bucket = groups.setdefault(key, CountBucket(0, set()))
                bucket.count += parse_event_count(row)
                user = str(row.get("user_pseudo_id") or "")
                if user:
                    bucket.users.add(user)

    rows = output_rows(
        groups,
        present_combos,
        cache_event_names,
        events,
        param_requested=bool(param_key),
        param_available=param_available,
        param_key=param_key,
    )
    absent_events = [event for event in events if event not in cache_event_names]
    return rows, source_rows, matched_rows, param_available, files_missing_param, absent_events


def write_output(path_text: str | None, rows: list[dict[str, Any]]) -> None:
    if path_text:
        out_path = repo_path(path_text)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", encoding="utf-8", newline="") as handle:
            write_csv(handle, rows)
        print(f"CSV written: {rel(out_path)}", file=sys.stderr)
        return
    write_csv(sys.stdout, rows)


def print_missing_days(missing_days: list[date]) -> None:
    if not missing_days:
        print("Missing local cache partitions: none", file=sys.stderr)
        return
    values = ", ".join(f"date={suffix(day)}" for day in missing_days[:40])
    if len(missing_days) > 40:
        values += f", ... (+{len(missing_days) - 40} more)"
    print(f"Missing local cache partitions: {values}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Count GA4 events from local events_slim CSV.GZ cache only; BigQuery bytes billed: 0."
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--events", required=True, help="Comma-list of event_name values, or @dotted.path in config/growth_config.json.")
    parser.add_argument("--start", required=True, help="Start date YYYYMMDD or YYYY-MM-DD.")
    parser.add_argument("--end", required=True, help="End date YYYYMMDD or YYYY-MM-DD, inclusive.")
    parser.add_argument("--market", choices=sorted(MARKET_COUNTRY), help="Optional market filter: JP/VN/ID/TW/US.")
    parser.add_argument("--platform", choices=("ios", "android"), help="Optional platform filter.")
    parser.add_argument("--param", help="Optional GA4 event param key to break counts down by.")
    parser.add_argument("--out", help="Repo-relative CSV output path. Default: stdout.")
    parser.add_argument("--dry-run", action="store_true", help="List missing local date partitions and exit 0 without counting.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()

    try:
        events = resolve_events(args.events)
        start = parse_yyyymmdd(args.start, "--start")
        end = parse_yyyymmdd(args.end, "--end")
        if start > end:
            raise ValueError("--start must be before or equal to --end")
        market = args.market.upper() if args.market else None
        platform = args.platform.lower() if args.platform else None
        slim_dir = repo_path(str(SLIM_DIR))

        file_dates, missing_days, daily_days, legacy_days = build_cache_plan(
            slim_dir=slim_dir,
            start=start,
            end=end,
            market=market,
            platform=platform,
        )

        print(f"Cache root: {rel(slim_dir)}", file=sys.stderr)
        print_missing_days(missing_days)
        if daily_days:
            print(f"Daily date= partitions used: {len(daily_days)}", file=sys.stderr)
        if legacy_days:
            print(f"Legacy range cache days used: {len(legacy_days)}", file=sys.stderr)
        print(f"Cache files selected: {len(file_dates)}", file=sys.stderr)
        print("BigQuery bytes billed: 0 B (local events_slim only)", file=sys.stderr)

        if args.dry_run:
            print(
                f"Summary: events={','.join(events)}; date_range={suffix(start)}..{suffix(end)}; total rows=0; mode=dry-run",
                file=sys.stderr,
            )
            return 0

        rows, source_rows, matched_rows, param_available, files_missing_param, absent_events = count_events(
            file_dates=file_dates,
            events=events,
            start=start,
            end=end,
            market=market,
            platform=platform,
            param_key=args.param,
        )
        if args.param and not param_available:
            print(
                f"Caveat: param {args.param!r} is not available in selected events_slim columns; emitted totals without param breakdown.",
                file=sys.stderr,
            )
        elif args.param and files_missing_param:
            print(
                f"Caveat: param {args.param!r} is unavailable in {len(files_missing_param)} selected file(s); those rows use empty param_value.",
                file=sys.stderr,
            )
        if absent_events:
            print(
                f"Caveat: events absent from selected events_slim cache schema/rows: {','.join(absent_events)}; marked with {EVENT_ABSENT_MARKER}.",
                file=sys.stderr,
            )

        write_output(args.out, rows)
        print(
            f"Summary: events={','.join(events)}; date_range={suffix(start)}..{suffix(end)}; total rows={source_rows}; matched event rows={matched_rows}; output rows={len(rows)}",
            file=sys.stderr,
        )
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
