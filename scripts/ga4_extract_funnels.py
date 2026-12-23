"""Extract GA4 funnel slim cache from BigQuery, then compute funnels locally.

Default mode is incremental: cache only closed daily tables that are newer than
the local watermark, then recompute enabled funnels from local slim cache.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable

from google.cloud import bigquery
from google.oauth2 import service_account


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

# Dự án tính tiền + dataset GA4 đọc từ khai báo (config/bq_query_registry.json).
# KHÔNG nhúng cứng ở đây: nhân bản sang sản phẩm khác mà quên sửa = truy vấn chạy vào
# dataset cũ và hoá đơn ghi vào dự án cũ, im lặng. Thiếu khai báo → registry báo lỗi rõ.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import bq_defaults, project_field_or_none  # noqa: E402
from product import focus  # noqa: E402
from product import file_prefix, focus, load_product_json, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

# Nguồn GA4 KHÔNG còn là hằng cấp module: nó phụ thuộc sản phẩm đang chạy, giải trong main().
DEFAULT_SA = "config/sa-bigquery.json"
DEFAULT_REGISTRY = "config/ga4_funnels.json"
DEFAULT_DATA_START = "20260427"
DEFAULT_MAX_GB = 30.0

CACHE_DIR = raw_dir("GA4", "_cache", code=PROJECT)
FUNNEL_DIR = raw_dir("GA4", "funnels", code=PROJECT)
STATE_PATH = CACHE_DIR / "_state.json"
BASE_DIMENSIONS = {"platform", "market"}
NOT_SET = "(not set)"
# Cột cố định của kho đệm (đứng trước các cột param_*). device_category = device.category của GA4
# (mobile | tablet | desktop | smart tv) — KHÔNG phải chiều của phễu trong registry, chỉ để bộ dựng
# trang đọc thẳng kho đệm cắt được theo phone/tablet.
SLIM_FIXED_COLUMNS = ["event_date", "event_timestamp", "user_pseudo_id", "event_name",
                      "platform", "country", "market", "device_category"]


def configure_windows_utf8() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8")


def repo_path(relative_path: str, *, must_exist: bool = False) -> Path:
    path = Path(relative_path)
    if path.is_absolute():
        raise ValueError(f"Use repo-relative path, not absolute path: {relative_path}")
    resolved = (REPO_ROOT / path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"Path escapes repo root: {relative_path}") from exc
    if must_exist and not resolved.exists():
        raise FileNotFoundError(f"Path not found: {relative_path}")
    return resolved


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")


def parse_yyyymmdd(value: str, arg_name: str) -> date:
    if not re.fullmatch(r"\d{8}", value or ""):
        raise ValueError(f"{arg_name} must be YYYYMMDD: {value}")
    try:
        return datetime.strptime(value, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def daterange(start: date, end: date) -> list[date]:
    if start > end:
        return []
    return [start + timedelta(days=i) for i in range((end - start).days + 1)]


def group_contiguous(days: list[date]) -> list[tuple[date, date]]:
    if not days:
        return []
    ordered = sorted(days)
    ranges: list[tuple[date, date]] = []
    start = previous = ordered[0]
    for current in ordered[1:]:
        if current == previous + timedelta(days=1):
            previous = current
            continue
        ranges.append((start, previous))
        start = previous = current
    ranges.append((start, previous))
    return ranges


def format_bytes(value: int) -> str:
    gib = value / (1024**3)
    return f"{value:,} bytes ({gib:.3f} GiB)"


def gb_to_bytes(value: float) -> int:
    return int(value * 1024**3)


def normalize_text(value: Any) -> str:
    if value is None:
        return NOT_SET
    text = str(value).strip().lower()
    return text if text else NOT_SET


def sql_literal(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def parse_dataset_ref(dataset: str, default_project: str) -> bigquery.DatasetReference:
    parts = dataset.split(".")
    if len(parts) == 1:
        return bigquery.DatasetReference(default_project, parts[0])
    if len(parts) == 2:
        return bigquery.DatasetReference(parts[0], parts[1])
    raise ValueError("--dataset must be DATASET or PROJECT.DATASET")


def validate_dataset_name(dataset: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_-]+\.[A-Za-z_][A-Za-z0-9_]*|[A-Za-z_][A-Za-z0-9_]*", dataset):
        raise ValueError(f"Invalid dataset name: {dataset}")
    return dataset


def param_column(key: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_]+", "_", key.strip().lower()).strip("_")
    if not safe:
        raise ValueError(f"Invalid empty param key: {key!r}")
    if safe[0].isdigit():
        safe = f"p_{safe}"
    return f"param_{safe}"


def load_json(path: Path) -> dict[str, Any]:
    return load_product_json(path)


def load_registry(path: Path) -> dict[str, Any]:
    registry = load_json(path)
    funnels = registry.get("funnels")
    if not isinstance(funnels, list) or not funnels:
        raise ValueError("Registry must contain a non-empty funnels array")
    seen: set[str] = set()
    for funnel in funnels:
        funnel_id = funnel.get("id")
        if not isinstance(funnel_id, str) or not funnel_id:
            raise ValueError("Each funnel needs a non-empty id")
        if funnel_id in seen:
            raise ValueError(f"Duplicate funnel id: {funnel_id}")
        seen.add(funnel_id)
        if not isinstance(funnel.get("enabled"), bool):
            raise ValueError(f"{funnel_id}: enabled must be boolean")
        if int(funnel.get("window_days", 0)) <= 0:
            raise ValueError(f"{funnel_id}: window_days must be positive")
        steps = funnel.get("steps")
        if not isinstance(steps, list) or len(steps) < 2:
            raise ValueError(f"{funnel_id}: steps must contain at least 2 events")
        for step in steps:
            if not isinstance(step.get("event_name"), str) or not step["event_name"]:
                raise ValueError(f"{funnel_id}: each step needs event_name")
            filters = step.get("param_filters", {})
            if filters and not isinstance(filters, dict):
                raise ValueError(f"{funnel_id}: param_filters must be an object")
            for key, allowed in filters.items():
                if not isinstance(key, str) or not isinstance(allowed, list):
                    raise ValueError(f"{funnel_id}: param_filters values must be arrays")
        breakdowns = funnel.get("breakdowns", [])
        if not isinstance(breakdowns, list):
            raise ValueError(f"{funnel_id}: breakdowns must be an array")
    return registry


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {"version": 1, "cached_days": {}}
    state = load_json(STATE_PATH)
    state.setdefault("version", 1)
    state.setdefault("cached_days", {})
    return state


def save_state(state: dict[str, Any]) -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    tmp_path = STATE_PATH.with_suffix(".tmp")
    tmp_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp_path.replace(STATE_PATH)


def cache_path(day: date) -> Path:
    return CACHE_DIR / f"slim_{suffix(day)}.csv.gz"


def cached_days_from_files() -> set[str]:
    if not CACHE_DIR.exists():
        return set()
    days: set[str] = set()
    for path in CACHE_DIR.glob("slim_*.csv.gz"):
        match = re.fullmatch(r"slim_(\d{8})\.csv\.gz", path.name)
        if match:
            days.add(match.group(1))
    return days


def state_cached_days(state: dict[str, Any]) -> set[str]:
    return {day for day in state.get("cached_days", {}) if re.fullmatch(r"\d{8}", day)}


def all_cached_days(state: dict[str, Any]) -> set[str]:
    valid_days: set[str] = set()
    for day in state_cached_days(state):
        path = cache_path(parse_yyyymmdd(day, "cached day"))
        if path.exists() and path.stat().st_size > 0:
            valid_days.add(day)
    return valid_days


def max_cached_day(state: dict[str, Any]) -> date | None:
    days = all_cached_days(state)
    if not days:
        return None
    return parse_yyyymmdd(max(days), "cached day")


def min_cached_day(state: dict[str, Any]) -> date | None:
    days = all_cached_days(state)
    if not days:
        return None
    return parse_yyyymmdd(min(days), "cached day")


def selected_funnels(registry: dict[str, Any], funnel_id: str | None) -> list[dict[str, Any]]:
    funnels = registry["funnels"]
    if funnel_id:
        matches = [f for f in funnels if f["id"] == funnel_id]
        if not matches:
            raise ValueError(f"Unknown funnel id: {funnel_id}")
        return matches
    return [f for f in funnels if f.get("enabled")]


def cache_scope_funnels(registry: dict[str, Any], funnel_id: str | None) -> list[dict[str, Any]]:
    enabled = [f for f in registry["funnels"] if f.get("enabled")]
    if not funnel_id:
        return enabled
    requested = selected_funnels(registry, funnel_id)[0]
    by_id = {f["id"]: f for f in enabled}
    by_id[requested["id"]] = requested
    return list(by_id.values())


def collect_requirements(funnels: Iterable[dict[str, Any]]) -> tuple[list[str], list[str]]:
    event_names: set[str] = set()
    params: set[str] = set()
    for funnel in funnels:
        for step in funnel["steps"]:
            event_names.add(step["event_name"])
            for key in step.get("param_filters", {}):
                params.add(key.strip().lower())
        for breakdown in funnel.get("breakdowns", []):
            dim = str(breakdown).strip().lower()
            if dim == "market":
                params.add("currency")
            elif dim not in BASE_DIMENSIONS:
                params.add(dim)
    return sorted(event_names), sorted(params)


def make_client(args: argparse.Namespace) -> tuple[bigquery.Client, bigquery.DatasetReference, str]:
    sa_path = repo_path(args.sa, must_exist=True)
    dataset_name = validate_dataset_name(args.dataset)
    dataset_ref = parse_dataset_ref(dataset_name, args.project)
    credentials = service_account.Credentials.from_service_account_file(str(sa_path))
    client = bigquery.Client(project=args.project, credentials=credentials)
    dataset = client.get_dataset(dataset_ref)
    return client, dataset_ref, dataset.location


def list_daily_table_bounds(client: bigquery.Client, dataset_ref: bigquery.DatasetReference) -> tuple[str, str]:
    suffixes: list[str] = []
    for table in client.list_tables(dataset_ref):
        match = re.fullmatch(r"events_(\d{8})", table.table_id)
        if match:
            suffixes.append(match.group(1))
    if not suffixes:
        dataset = f"{dataset_ref.project}.{dataset_ref.dataset_id}"
        raise RuntimeError(f"No daily events_YYYYMMDD tables found in {dataset}")
    return min(suffixes), max(suffixes)


def closed_until(max_table: str) -> date:
    yesterday = date.today() - timedelta(days=1)
    return min(parse_yyyymmdd(max_table, "max table suffix"), yesterday)


def resolve_period(args: argparse.Namespace, registry: dict[str, Any], state: dict[str, Any], closed_end: date) -> tuple[date, date]:
    data_start = parse_yyyymmdd(str(registry.get("data_start") or DEFAULT_DATA_START), "data_start")
    if args.since:
        start = parse_yyyymmdd(args.since, "--since")
    elif args.backfill:
        start = data_start
    else:
        watermark = max_cached_day(state)
        start = data_start if watermark is None else watermark + timedelta(days=1)

    until = parse_yyyymmdd(args.until, "--until") if args.until else closed_end
    if until > closed_end:
        print(f"Notice: --until {suffix(until)} is not closed; using {suffix(closed_end)}.", file=sys.stderr)
        until = closed_end
    if start < data_start:
        start = data_start
    return start, until


def default_compute_period(args: argparse.Namespace, load_start: date, load_end: date, state: dict[str, Any]) -> tuple[date | None, date | None]:
    if args.since or args.until or args.backfill:
        return load_start, load_end
    cached_min = min_cached_day(state)
    cached_max = max_cached_day(state)
    if cached_min and cached_max:
        return cached_min, cached_max
    return load_start, load_end


def param_value_expr(key: str) -> str:
    literal = sql_literal(key)
    return f"""(
      SELECT COALESCE(
        param.value.string_value,
        CAST(param.value.int_value AS STRING),
        CAST(param.value.float_value AS STRING),
        CAST(param.value.double_value AS STRING)
      )
      FROM UNNEST(event_params) AS param
      WHERE param.key = {literal}
      LIMIT 1
    )"""


def normalized_expr(expr: str) -> str:
    return f"COALESCE(NULLIF(LOWER(TRIM({expr})), ''), '{NOT_SET}')"


def build_slim_sql(dataset: str, start_day: date, end_day: date, event_names: list[str], param_keys: list[str]) -> str:
    event_list = ", ".join(sql_literal(name) for name in event_names)
    if "currency" in param_keys:
        market_expr = f"COALESCE(NULLIF(LOWER(TRIM(geo.country)), ''), NULLIF(LOWER(TRIM({param_value_expr('currency')})), ''), '{NOT_SET}')"
    else:
        market_expr = normalized_expr("geo.country")
    param_selects = []
    for key in param_keys:
        col = param_column(key)
        param_selects.append(f"        {normalized_expr(param_value_expr(key))} AS {col}")
    params_sql = ",\n" + ",\n".join(param_selects) if param_selects else ""
    return f"""
    SELECT
      _TABLE_SUFFIX AS event_date,
      event_timestamp,
      user_pseudo_id,
      event_name,
      {normalized_expr("COALESCE(platform, device.operating_system)")} AS platform,
      {normalized_expr("geo.country")} AS country,
      {market_expr} AS market,
      {normalized_expr("device.category")} AS device_category{params_sql}
    FROM `{dataset}.events_*`
    WHERE _TABLE_SUFFIX BETWEEN '{suffix(start_day)}' AND '{suffix(end_day)}'
      AND REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{{8}}$')
      AND user_pseudo_id IS NOT NULL
      AND event_name IN ({event_list})
    """


def estimate_ranges(
    client: bigquery.Client,
    dataset_ref: bigquery.DatasetReference,
    dataset: str,
    location: str,
    ranges: list[tuple[date, date]],
    event_names: list[str],
    param_keys: list[str],
    max_bytes: int,
) -> tuple[int, list[dict[str, Any]]]:
    total = 0
    details: list[dict[str, Any]] = []
    for start, end in ranges:
        sql = build_slim_sql(dataset, start, end, event_names, param_keys)
        job_config = bigquery.QueryJobConfig(
            default_dataset=dataset_ref,
            dry_run=True,
            maximum_bytes_billed=max_bytes,
            use_query_cache=False,
        )
        job = client.query(sql, job_config=job_config, location=location)
        estimated = int(job.total_bytes_processed or 0)
        total += estimated
        details.append({"start": start, "end": end, "bytes": estimated})
    return total, details


def row_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, default=str)
    return str(value)


def write_slim_csv(path: Path, rows: Iterable[bigquery.table.Row], field_names: list[str]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(path.name + ".tmp")
    count = 0
    try:
        with gzip.open(tmp_path, "wt", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=field_names, lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({name: row_to_text(row[name]) for name in field_names})
                count += 1
        tmp_path.replace(path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise
    return count


def extract_day(
    client: bigquery.Client,
    dataset_ref: bigquery.DatasetReference,
    dataset: str,
    location: str,
    day: date,
    event_names: list[str],
    param_keys: list[str],
    max_bytes: int,
) -> tuple[int, int, int, list[str]]:
    sql = build_slim_sql(dataset, day, day, event_names, param_keys)
    job_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )
    job = client.query(sql, job_config=job_config, location=location)
    row_iter = job.result()
    field_names = [field.name for field in row_iter.schema]
    rows_written = write_slim_csv(cache_path(day), row_iter, field_names)
    processed = int(job.total_bytes_processed or 0)
    billed = int(job.total_bytes_billed or 0)
    return rows_written, processed, billed, field_names


def step_matches(row: dict[str, str], step: dict[str, Any]) -> bool:
    if row.get("event_name") != step["event_name"]:
        return False
    for key, allowed_values in step.get("param_filters", {}).items():
        allowed = {normalize_text(value) for value in allowed_values}
        if row.get(param_column(key), NOT_SET) not in allowed:
            return False
    return True


def cache_days_for_compute(period_start: date, period_end: date, window_days: int, state: dict[str, Any]) -> tuple[list[date], date | None]:
    cached = sorted(parse_yyyymmdd(day, "cached day") for day in all_cached_days(state))
    if not cached:
        return [], None
    max_needed = period_end + timedelta(days=window_days)
    max_available = max(cached)
    end = min(max_needed, max_available)
    return [day for day in cached if period_start <= day <= end], max_available


def load_cache_rows(days: list[date], event_names: set[str]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for day in days:
        path = cache_path(day)
        if not path.exists():
            continue
        with gzip.open(path, "rt", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if row.get("event_name") in event_names:
                    rows.append(row)
    return rows


def anchor_breakdown_values(row: dict[str, str], breakdowns: list[str]) -> tuple[str, ...]:
    values: list[str] = []
    for dim in breakdowns:
        key = str(dim).strip().lower()
        if key in BASE_DIMENSIONS:
            values.append(row.get(key) or NOT_SET)
        else:
            values.append(row.get(param_column(key)) or NOT_SET)
    return tuple(values)


def safe_pct(numerator: int, denominator: int) -> str:
    if denominator <= 0:
        return ""
    return f"{(numerator / denominator) * 100:.2f}"


def compute_funnel(
    funnel: dict[str, Any],
    period_start: date,
    period_end: date,
    state: dict[str, Any],
) -> tuple[list[dict[str, str]], list[str], list[str]]:
    steps = funnel["steps"]
    breakdowns = [str(dim).strip().lower() for dim in funnel.get("breakdowns", [])]
    event_names = {step["event_name"] for step in steps}
    cache_days, max_available = cache_days_for_compute(period_start, period_end, int(funnel["window_days"]), state)
    warnings: list[str] = []

    anchor_days = set(suffix(day) for day in daterange(period_start, period_end))
    cached_anchor_days = set(suffix(day) for day in cache_days if period_start <= day <= period_end)
    missing_anchor_days = sorted(anchor_days - cached_anchor_days)
    if missing_anchor_days:
        warnings.append(f"{funnel['id']}: missing cache days for anchors: {', '.join(missing_anchor_days[:10])}")

    cache_until = suffix(max_available) if max_available else ""
    window_complete = bool(max_available and max_available >= period_end + timedelta(days=int(funnel["window_days"])))
    rows = load_cache_rows(cache_days, event_names)
    by_user: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_user[row.get("user_pseudo_id", "")].append(row)
    for user_rows in by_user.values():
        user_rows.sort(key=lambda item: int(item.get("event_timestamp") or 0))

    anchors: dict[tuple[str, tuple[str, ...]], dict[str, Any]] = {}
    first_step = steps[0]
    for user_id, user_rows in by_user.items():
        if not user_id:
            continue
        for row in user_rows:
            if row.get("event_date") not in anchor_days:
                continue
            if not step_matches(row, first_step):
                continue
            values = anchor_breakdown_values(row, breakdowns)
            key = (user_id, values)
            timestamp = int(row.get("event_timestamp") or 0)
            existing = anchors.get(key)
            if existing is None or timestamp < existing["timestamp"]:
                anchors[key] = {"row": row, "timestamp": timestamp, "values": values}

    counts: dict[tuple[str, ...], list[set[str]]] = defaultdict(lambda: [set() for _ in steps])
    window_micros = int(funnel["window_days"]) * 24 * 60 * 60 * 1_000_000

    for (user_id, values), anchor in anchors.items():
        matched_steps = 1
        previous_ts = int(anchor["timestamp"])
        deadline_ts = previous_ts + window_micros
        user_rows = by_user[user_id]
        for step in steps[1:]:
            found_ts: int | None = None
            for row in user_rows:
                ts = int(row.get("event_timestamp") or 0)
                if ts < previous_ts:
                    continue
                if ts > deadline_ts:
                    break
                if step_matches(row, step):
                    found_ts = ts
                    break
            if found_ts is None:
                break
            previous_ts = found_ts
            matched_steps += 1
        for index in range(matched_steps):
            counts[values][index].add(user_id)

    output_rows: list[dict[str, str]] = []
    sorted_groups = sorted(
        counts.items(),
        key=lambda item: (-len(item[1][0]), item[0]),
    )
    for values, step_user_sets in sorted_groups:
        previous_count = 0
        anchor_count = len(step_user_sets[0])
        for index, step in enumerate(steps):
            step_count = len(step_user_sets[index])
            row = {
                "anchor_start_date": suffix(period_start),
                "anchor_end_date": suffix(period_end),
                "cache_event_until": cache_until,
                "window_complete": "true" if window_complete else "false",
                "funnel_id": funnel["id"],
                "funnel_name": funnel["name"],
                "window_days": str(funnel["window_days"]),
                "row_level": "detail",
                "step_index": str(index + 1),
                "step_event_name": step["event_name"],
                "step_users": str(step_count),
                "previous_step_conversion_pct": "100.00" if index == 0 else safe_pct(step_count, previous_count),
                "anchor_conversion_pct": safe_pct(step_count, anchor_count),
            }
            for dim, value in zip(breakdowns, values):
                row[dim] = value
            output_rows.append(row)
            previous_count = step_count

    field_names = [
        "anchor_start_date",
        "anchor_end_date",
        "cache_event_until",
        "window_complete",
        "funnel_id",
        "funnel_name",
        "window_days",
        "row_level",
        *breakdowns,
        "step_index",
        "step_event_name",
        "step_users",
        "previous_step_conversion_pct",
        "anchor_conversion_pct",
    ]
    return output_rows, field_names, warnings


def write_funnel_csv(path: Path, rows: list[dict[str, str]], field_names: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=field_names, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def print_list(registry: dict[str, Any], state: dict[str, Any]) -> None:
    cached = sorted(all_cached_days(state))
    watermark = cached[-1] if cached else "(empty)"
    print("GA4 funnel registry")
    print(f"- registry_version: {registry.get('version', 1)}")
    print(f"- data_start: {registry.get('data_start', DEFAULT_DATA_START)}")
    print(f"- cache_dir: {rel(CACHE_DIR)}")
    print(f"- funnel_dir: {rel(FUNNEL_DIR)}")
    print(f"- cached_days: {len(cached)}")
    print(f"- watermark: {watermark}")
    if cached:
        print(f"- cache_range: {cached[0]}..{cached[-1]}")
    print("")
    for funnel in registry["funnels"]:
        enabled = "enabled" if funnel.get("enabled") else "disabled"
        steps = " -> ".join(step["event_name"] for step in funnel["steps"])
        breakdowns = ", ".join(funnel.get("breakdowns", [])) or "(none)"
        print(f"{funnel['id']} [{enabled}]")
        print(f"  name: {funnel['name']}")
        print(f"  window_days: {funnel['window_days']}")
        print(f"  breakdowns: {breakdowns}")
        print(f"  steps: {steps}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Incrementally extract GA4 slim funnel cache and compute local funnel CSVs.")
    parser.add_argument("--list", action="store_true", help="Print registry and local cache state.")
    parser.add_argument("--funnel", help="Run one funnel id. Cache still uses the enabled registry superset.")
    parser.add_argument("--since", help="Anchor/cache start date YYYYMMDD.")
    parser.add_argument("--until", help="Anchor/cache end date YYYYMMDD. Today/intraday is ignored.")
    parser.add_argument("--backfill", action="store_true", help="Load all closed daily tables from registry data_start.")
    parser.add_argument("--dry-run", action="store_true", help="Estimate BigQuery bytes for missing cache days only; do not write.")
    parser.add_argument("--max-gb", type=float, default=DEFAULT_MAX_GB, help=f"Cost guard in GiB. Default: {DEFAULT_MAX_GB:g}.")
    parser.add_argument("--registry", default=DEFAULT_REGISTRY, help=f"Repo-relative registry path. Default: {DEFAULT_REGISTRY}.")
    parser.add_argument("--project", default=None,
                        help="Dự án tính tiền truy vấn. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_billing_project).")
    parser.add_argument("--product", "-P", default=None,
                        help="Mã sản phẩm cần lấy nguồn GA4. Bỏ trống = sản phẩm đang focus (nhiều sản phẩm hoạt động → báo lỗi, không tự chọn).")
    parser.add_argument("--dataset", default=None,
                        help="PROJECT.DATASET chứa data GA4. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_dataset).")
    # default=None chứ KHÔNG phải DEFAULT_SA: để mặc định là chuỗi thì `args.sa or ...`
    # luôn lấy nhánh đầu, và chìa riêng của sản phẩm không bao giờ được dùng tới.
    parser.add_argument("--sa", default=None,
                        help=f"Repo-relative service-account key. Mặc định: ga4_sa_key của sản phẩm, không khai thì {DEFAULT_SA}.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()

    # Nguồn GA4 giải theo SẢN PHẨM lúc chạy (không phải lúc import): mỗi app là một property
    # GA4 riêng, nên dataset dùng chung = sản phẩm này đọc số của sản phẩm khác mà không có
    # cảnh báo nào, và hoá đơn truy vấn ghi sai dự án.
    if not args.project or not args.dataset or not args.sa:
        _code = getattr(args, "product", None) or focus()
        _proj, _ds = bq_defaults(_code)
        args.project = args.project or _proj
        args.dataset = args.dataset or _ds
        # CHÌA cũng phải theo sản phẩm, y như dataset. Sản phẩm có dự án GCP riêng mà dùng
        # chìa chung thì mọi truy vấn trả `403 bigquery.datasets.get denied` — lỗi đó đọc y
        # như "chưa được cấp quyền" nên dễ đi xin quyền thay vì sửa chỗ chọn chìa. Đo
        # 16/09/2026: chìa riêng của sản phẩm chạy list_datasets + get_dataset + dry-run đều
        # được, nhưng đường qua bq_extract nạp chìa của dự án khác.
        args.sa = args.sa or project_field_or_none("ga4_sa_key", _code) or DEFAULT_SA
    if args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")

    try:
        registry = load_registry(repo_path(args.registry, must_exist=True))
        state = load_state()
        if args.list:
            print_list(registry, state)
            return 0
        funnels_to_compute = selected_funnels(registry, args.funnel)
        scope = cache_scope_funnels(registry, args.funnel)
        event_names, param_keys = collect_requirements(scope)
        if not event_names:
            raise ValueError("No enabled funnel/event to extract")
        client, dataset_ref, location = make_client(args)
        min_table, max_table = list_daily_table_bounds(client, dataset_ref)
        closed_end = closed_until(max_table)
        load_start, load_end = resolve_period(args, registry, state, closed_end)
        no_new_default_incremental = (
            load_start > load_end
            and not args.since
            and not args.until
            and not args.backfill
        )
        if load_start > load_end and not no_new_default_incremental:
            print(f"No closed date to load: {suffix(load_start)}..{suffix(load_end)}", file=sys.stderr)
            return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    requested_days = [] if load_start > load_end else daterange(load_start, load_end)
    cached = all_cached_days(state)
    # Ngày đã đệm nhưng lược đồ cột khác lược đồ hiện hành (vd thêm device_category) cũng tính là thiếu:
    # không thì cột mới chỉ có ở ngày kéo sau và kho đệm trộn hai lược đồ mà không báo.
    expected_columns = SLIM_FIXED_COLUMNS + [param_column(key) for key in param_keys]
    cached_columns = {day: info.get("columns") for day, info in state.get("cached_days", {}).items()}
    missing_days = [
        day for day in requested_days
        if suffix(day) not in cached
        or not cache_path(day).exists()
        or cached_columns.get(suffix(day)) != expected_columns
    ]
    ranges = group_contiguous(missing_days)
    max_bytes = gb_to_bytes(args.max_gb)
    dataset_name = validate_dataset_name(args.dataset)

    print(f"Available daily tables: {min_table}..{max_table}; closed_until: {suffix(closed_end)}", file=sys.stderr)
    if load_start > load_end:
        print(f"Cache request range: no new closed day after watermark ({suffix(load_start)}..{suffix(load_end)})", file=sys.stderr)
    else:
        print(f"Cache request range: {suffix(load_start)}..{suffix(load_end)}", file=sys.stderr)
    print(f"Missing closed cache days: {len(missing_days)}", file=sys.stderr)
    print(f"Cache scan scope: {len(event_names)} event_name(s), {len(param_keys)} param field(s)", file=sys.stderr)
    print(f"Events: {', '.join(event_names)}", file=sys.stderr)
    print(f"Params: {', '.join(param_keys) if param_keys else '(none)'}", file=sys.stderr)

    try:
        estimated_total, estimate_details = estimate_ranges(
            client=client,
            dataset_ref=dataset_ref,
            dataset=dataset_name,
            location=location,
            ranges=ranges,
            event_names=event_names,
            param_keys=param_keys,
            max_bytes=max_bytes,
        )
    except Exception as exc:
        print(f"Error: BigQuery dry-run estimate failed: {exc}", file=sys.stderr)
        return 1

    for detail in estimate_details:
        print(
            f"Dry-run {suffix(detail['start'])}..{suffix(detail['end'])}: {format_bytes(detail['bytes'])}",
            file=sys.stderr,
        )
    print(f"Dry-run total estimated bytes: {format_bytes(estimated_total)}", file=sys.stderr)
    print(f"maximum_bytes_billed guard: {format_bytes(max_bytes)}", file=sys.stderr)
    print(
        "Cost model: one slim scan per missing day for the registry cache; funnel computation reads local CSV only.",
        file=sys.stderr,
    )

    if estimated_total > max_bytes:
        print(
            f"STOP: estimate {format_bytes(estimated_total)} exceeds --max-gb {args.max_gb:g}. "
            "Use a smaller --since/--until range or raise --max-gb after review.",
            file=sys.stderr,
        )
        return 0 if args.dry_run else 1
    if args.dry_run:
        print("Dry run only. BigQuery was not executed and local cache was not changed.", file=sys.stderr)
        return 0

    processed_total = 0
    billed_total = 0
    for day in missing_days:
        try:
            rows_written, processed, billed, field_names = extract_day(
                client=client,
                dataset_ref=dataset_ref,
                dataset=dataset_name,
                location=location,
                day=day,
                event_names=event_names,
                param_keys=param_keys,
                max_bytes=max_bytes,
            )
        except Exception as exc:
            print(f"Error: query failed for {suffix(day)}: {exc}", file=sys.stderr)
            return 1
        processed_total += processed
        billed_total += billed
        state.setdefault("cached_days", {})[suffix(day)] = {
            "file": rel(cache_path(day)),
            "rows": rows_written,
            "bytes_processed": processed,
            "bytes_billed": billed,
            "event_names": event_names,
            "param_keys": param_keys,
            "columns": field_names,
            "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        }
        save_state(state)
        print(
            f"Cached {suffix(day)}: {rows_written:,} rows, processed {format_bytes(processed)}, billed {format_bytes(billed)}",
            file=sys.stderr,
        )

    if not missing_days:
        print("No BigQuery query executed; requested days are already cached.", file=sys.stderr)
    print(f"Total bytes processed this run: {format_bytes(processed_total)}", file=sys.stderr)
    print(f"Total bytes billed this run: {format_bytes(billed_total)}", file=sys.stderr)

    compute_start, compute_end = default_compute_period(args, load_start, load_end, state)
    if compute_start is None or compute_end is None:
        print("No local cache available for funnel computation.", file=sys.stderr)
        return 0

    for funnel in funnels_to_compute:
        rows, field_names, warnings = compute_funnel(funnel, compute_start, compute_end, state)
        period = f"{suffix(compute_start)}_{suffix(compute_end)}"
        out_path = FUNNEL_DIR / f"{funnel['id']}_{period}.csv"
        write_funnel_csv(out_path, rows, field_names)
        print(f"Funnel CSV written: {rel(out_path)} ({len(rows):,} rows)", file=sys.stderr)
        for warning in warnings:
            print(f"Warning: {warning}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
