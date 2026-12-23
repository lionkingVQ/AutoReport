"""Incremental single-pass GA4 BigQuery extractor for slim local daily cache.

Each daily GA4 export table is scanned at most once by default. The local cache
is written under Raw Data/GA4/events_slim/date=YYYYMMDD/part-*.csv.gz.
No BigQuery tables are created or modified.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable

from google.cloud import bigquery
from google.oauth2 import service_account

from ga4_bq_query import (
    configure_windows_utf8,
    format_bytes,
    parse_dataset_ref,
    repo_path,
    validate_select_only,
)
from ga4_event_classes import active_event_sql_condition, event_class_manifest, load_event_classes

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, load_product_json, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

DEFAULT_CONFIG = "config/user_quality_scorecard.json"
DEFAULT_FUNNELS = "config/ga4_funnels.json"
DEFAULT_GROWTH_CONFIG = "config/growth_config.json"
DEFAULT_MAX_GB = 120.0
OUTPUT_DIR = raw_dir(code=PROJECT) / "GA4" / "events_slim"
SCHEMA_VERSION = 4

MARKET_COUNTRY = {
    "JP": "Japan",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "TW": "Taiwan",
    "US": "United States",
}
COUNTRY_MARKET = {country.lower(): market for market, country in MARKET_COUNTRY.items()}

MONET_FUNNEL_EVENTS = [
    "PaywallScr_Show",
    "Upg_Scr_Show",
    "premium_package_click",
    "PreOrderScr_Show",
    "OrderScr_Show",
    "purchased",
]

UQS_PARAM_KEYS = [
    "ga_session_id",
    "session_engaged",
    "engagement_time_msec",
    "price",
    "revenue",
    "value",
]


def sql_literal(value: str) -> str:
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def daterange(start: date, end: date) -> Iterable[date]:
    for offset in range((end - start).days + 1):
        yield start + timedelta(days=offset)


def parse_yyyymmdd(value: str, arg_name: str) -> date:
    text = (value or "").replace("-", "")
    if not re.fullmatch(r"\d{8}", text):
        raise ValueError(f"{arg_name} must be YYYYMMDD or YYYY-MM-DD: {value}")
    try:
        return datetime.strptime(text, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def safe_part(value: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_-]+", "_", value.strip()).strip("_")
    return safe or "unknown"


def param_column(key: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_]+", "_", key.strip().lower()).strip("_")
    if safe and safe[0].isdigit():
        safe = f"p_{safe}"
    return f"param_{safe or 'value'}"


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(repo_path("."))).replace("\\", "/")


def load_json(path_text: str) -> dict[str, Any]:
    return load_product_json(repo_path(path_text, must_exist=True))


def load_optional_json(path_text: str) -> dict[str, Any]:
    path = repo_path(path_text)
    if not path.exists():
        return {}
    return load_product_json(path)


def validate_dataset_name(dataset: str) -> str:
    parts = dataset.split(".")
    if len(parts) == 1:
        pattern = r"^[A-Za-z_][A-Za-z0-9_]*$"
    elif len(parts) == 2:
        pattern = r"^[A-Za-z0-9_-]+\.[A-Za-z_][A-Za-z0-9_]*$"
    else:
        raise ValueError("dataset must be DATASET or PROJECT.DATASET")
    if not re.fullmatch(pattern, dataset):
        raise ValueError(f"Invalid dataset name: {dataset}")
    return dataset


def make_client(project: str, dataset: str, sa: str) -> tuple[bigquery.Client, bigquery.DatasetReference, str]:
    sa_path = repo_path(sa, must_exist=True)
    dataset_ref = parse_dataset_ref(validate_dataset_name(dataset), project)
    credentials = service_account.Credentials.from_service_account_file(str(sa_path))
    client = bigquery.Client(project=project, credentials=credentials)
    dataset_obj = client.get_dataset(dataset_ref)
    return client, dataset_ref, dataset_obj.location


def string_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def collect_growth_events(growth_config: dict[str, Any]) -> set[str]:
    events: set[str] = set()
    sources = growth_config.get("sources") if isinstance(growth_config.get("sources"), dict) else {}
    churn_app = sources.get("churn_app") if isinstance(sources.get("churn_app"), dict) else {}
    if "app_remove" in str(churn_app.get("android") or ""):
        events.add("app_remove")

    iam = growth_config.get("iam") if isinstance(growth_config.get("iam"), dict) else {}
    for key in ("banner_events", "banner_click_events", "popup_events", "noti_events"):
        events.update(string_list(iam.get(key)))

    aha = growth_config.get("aha") if isinstance(growth_config.get("aha"), dict) else {}
    events.update(string_list(aha.get("event")))

    paywall_mix = growth_config.get("paywall_mix") if isinstance(growth_config.get("paywall_mix"), dict) else {}
    for key in ("show_event", "intent_event"):
        events.update(string_list(paywall_mix.get(key)))

    return events


def collect_union_schema(
    config: dict[str, Any],
    funnels: dict[str, Any],
    growth_config: dict[str, Any] | None = None,
) -> tuple[list[str], list[str], dict[str, Any]]:
    event_names: set[str] = set()
    event_level_names: set[str] = set()
    param_keys: set[str] = set(UQS_PARAM_KEYS)

    for funnel in funnels.get("funnels", []):
        for step in funnel.get("steps", []):
            if step.get("event_name"):
                event_name = str(step["event_name"])
                event_names.add(event_name)
                event_level_names.add(event_name)
            for key in (step.get("param_filters") or {}):
                param_keys.add(str(key).strip().lower())
        for breakdown in funnel.get("breakdowns", []):
            dim = str(breakdown).strip().lower()
            if dim == "market":
                param_keys.add("currency")
            elif dim not in {"platform"}:
                param_keys.add(dim)

    event_names.update(MONET_FUNNEL_EVENTS)
    event_level_names.update(MONET_FUNNEL_EVENTS)
    validity = config.get("validity_funnel", {})
    validity_events = {str(step) for step in validity.get("steps", [])}
    event_names.update(validity_events)
    event_level_names.update(validity_events)
    event_level_names.add("first_open")
    activation = config.get("activation_milestone", {})
    if activation.get("event"):
        event_names.add(str(activation["event"]))
    monet = config.get("monetization", {})
    for key in ("purchase_event", "paywall_event", "trial_event"):
        if monet.get(key):
            event_name = str(monet[key])
            event_names.add(event_name)
            event_level_names.add(event_name)
    event_names.update(["session_start", "user_engagement"])
    core_events = (config.get("engagement") or {}).get("core_action_events")
    if isinstance(core_events, list):
        event_names.update(str(event) for event in core_events)

    growth_events = collect_growth_events(growth_config or {})
    event_names.update(growth_events)
    event_level_names.update(growth_events)

    schema = {
        "base_columns": [
            "row_type",
            "event_date",
            "event_timestamp",
            "event_previous_timestamp",
            "event_bundle_sequence_id",
            "event_server_timestamp_offset",
            "batch_event_index",
            "batch_page_id",
            "batch_ordering_id",
            "user_pseudo_id",
            "event_name",
            "event_count",
            "platform",
            "ga4_platform",
            "country",
            "market",
            "traffic_source_source",
            "traffic_source_medium",
            "traffic_source_name",
            "google_ads_campaign_id",
            "google_ads_campaign_name",
            "google_ads_ad_group_name",
            "purchase_revenue_value",
            "event_value_in_usd",
        ],
        "event_params": sorted(param_keys),
        "param_columns": [param_column(key) for key in sorted(param_keys)],
        "event_name_union": sorted(event_names),
        "event_level_event_names": sorted(event_level_names),
        "user_day_aggregate_event_names": sorted(set(event_names) - event_level_names),
        "row_types": ["event", "user_day_event", "active_day"],
        "retention_requires_all_events": True,
    }
    return sorted(event_names), sorted(param_keys), schema


def param_value_expr() -> str:
    return """COALESCE(
      param.value.string_value,
      CAST(param.value.int_value AS STRING),
      CAST(param.value.float_value AS STRING),
      CAST(param.value.double_value AS STRING)
    )"""


def build_sql(
    dataset: str,
    param_keys: list[str],
    *,
    platform: str | None,
    event_scope: str,
    event_names: list[str],
    event_level_event_names: list[str],
    user_day_aggregate_event_names: list[str],
    event_classes: dict[str, Any],
) -> str:
    param_key_list = ", ".join(sql_literal(key) for key in param_keys)
    event_list = ", ".join(sql_literal(event) for event in event_names)
    event_level_list = ", ".join(sql_literal(event) for event in event_level_event_names) or "''"
    aggregate_list = ", ".join(sql_literal(event) for event in user_day_aggregate_event_names) or "''"
    param_selects = []
    for key in param_keys:
        param_selects.append(f"MAX(IF(param.key = {sql_literal(key)}, {param_value_expr()}, NULL)) AS {param_column(key)}")
    params_sql = ",\n      " + ",\n      ".join(param_selects) if param_selects else ""

    filters = [
        "_TABLE_SUFFIX BETWEEN @start_date AND @end_date",
        "REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{8}$')",
        "user_pseudo_id IS NOT NULL",
    ]
    if platform:
        filters.append("platform = @ga4_platform")
    if event_scope == "union":
        filters.append(f"event_name IN ({event_list})")
        row_types_expr = f"""
          CASE
            WHEN event_name IN ({event_level_list}) THEN ['event']
            WHEN event_name IN ({aggregate_list}) THEN ['user_day_event']
            ELSE []
          END
        """
    else:
        active_event_condition = active_event_sql_condition("event_name", event_classes)
        row_types_expr = f"""
          CASE
            WHEN event_name IN ({event_level_list}) AND {active_event_condition} THEN ['event', 'active_day']
            WHEN event_name IN ({event_level_list}) THEN ['event']
            WHEN event_name IN ({aggregate_list}) AND {active_event_condition} THEN ['user_day_event', 'active_day']
            WHEN event_name IN ({aggregate_list}) THEN ['user_day_event']
            WHEN {active_event_condition} THEN ['active_day']
            ELSE []
          END
        """

    where_sql = "\n      AND ".join(filters)
    join_sql = ""
    if param_keys:
        join_sql = f"""
    CROSS JOIN UNNEST({row_types_expr}) AS row_type
    LEFT JOIN UNNEST(event_params) AS param ON row_type = 'event' AND param.key IN ({param_key_list})"""
    else:
        join_sql = f"\n    CROSS JOIN UNNEST({row_types_expr}) AS row_type"

    return f"""
    SELECT
      row_type,
      _TABLE_SUFFIX AS event_date,
      IF(row_type = 'event', event_timestamp, NULL) AS event_timestamp,
      IF(row_type = 'event', event_previous_timestamp, NULL) AS event_previous_timestamp,
      IF(row_type = 'event', event_bundle_sequence_id, NULL) AS event_bundle_sequence_id,
      IF(row_type = 'event', event_server_timestamp_offset, NULL) AS event_server_timestamp_offset,
      IF(row_type = 'event', batch_event_index, NULL) AS batch_event_index,
      IF(row_type = 'event', batch_page_id, NULL) AS batch_page_id,
      IF(row_type = 'event', batch_ordering_id, NULL) AS batch_ordering_id,
      user_pseudo_id,
      CASE
        WHEN row_type IN ('event', 'user_day_event') THEN event_name
        ELSE '__active_day'
      END AS event_name,
      CASE
        WHEN row_type = 'event' THEN 1
        ELSE COUNT(1)
      END AS event_count,
      LOWER(COALESCE(NULLIF(TRIM(platform), ''), 'unknown')) AS platform,
      COALESCE(NULLIF(TRIM(platform), ''), 'unknown') AS ga4_platform,
      COALESCE(NULLIF(TRIM(geo.country), ''), '(not set)') AS country,
      CASE
        WHEN LOWER(TRIM(geo.country)) = 'japan' THEN 'JP'
        WHEN LOWER(TRIM(geo.country)) = 'vietnam' THEN 'VN'
        WHEN LOWER(TRIM(geo.country)) = 'indonesia' THEN 'ID'
        WHEN LOWER(TRIM(geo.country)) = 'taiwan' THEN 'TW'
        WHEN LOWER(TRIM(geo.country)) = 'united states' THEN 'US'
        ELSE 'OTHER'
      END AS market,
      IF(row_type = 'event', COALESCE(traffic_source.source, ''), '') AS traffic_source_source,
      IF(row_type = 'event', COALESCE(traffic_source.medium, ''), '') AS traffic_source_medium,
      IF(row_type = 'event', COALESCE(traffic_source.name, ''), '') AS traffic_source_name,
      IF(row_type = 'event', session_traffic_source_last_click.google_ads_campaign.campaign_id, NULL) AS google_ads_campaign_id,
      IF(row_type = 'event', session_traffic_source_last_click.google_ads_campaign.campaign_name, NULL) AS google_ads_campaign_name,
      IF(row_type = 'event', session_traffic_source_last_click.google_ads_campaign.ad_group_name, NULL) AS google_ads_ad_group_name,
      IF(row_type = 'event', COALESCE(ecommerce.purchase_revenue_in_usd, ecommerce.purchase_revenue, event_value_in_usd), NULL) AS purchase_revenue_value,
      IF(row_type = 'event', event_value_in_usd, NULL) AS event_value_in_usd{params_sql}
    FROM `{dataset}.events_*`
    {join_sql}
    WHERE {where_sql}
    GROUP BY
      1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
      13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24
    """


def query_params(start: date, end: date, platform: str | None) -> list[bigquery.ScalarQueryParameter]:
    params: list[bigquery.ScalarQueryParameter] = [
        bigquery.ScalarQueryParameter("start_date", "STRING", suffix(start)),
        bigquery.ScalarQueryParameter("end_date", "STRING", suffix(end)),
    ]
    if platform:
        params.append(bigquery.ScalarQueryParameter("ga4_platform", "STRING", platform.upper()))
    return params


def run_query(
    client: bigquery.Client,
    dataset_ref: bigquery.DatasetReference,
    location: str,
    sql: str,
    params: list[bigquery.ScalarQueryParameter],
    max_bytes: int,
    dry_run: bool,
) -> tuple[Any, list[str], int, int, int]:
    validate_select_only(sql)
    dry_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        query_parameters=params,
        dry_run=True,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )
    dry_job = client.query(sql, job_config=dry_config, location=location)
    estimated = int(dry_job.total_bytes_processed or 0)
    print(f"Dry-run estimated bytes: {format_bytes(estimated)}", file=sys.stderr)
    print(f"maximum_bytes_billed guard: {format_bytes(max_bytes)}", file=sys.stderr)
    if estimated > max_bytes:
        raise RuntimeError(f"estimate {format_bytes(estimated)} exceeds maximum_bytes_billed {format_bytes(max_bytes)}")
    if dry_run:
        return None, [], estimated, 0, 0

    run_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        query_parameters=params,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )
    job = client.query(sql, job_config=run_config, location=location)
    row_iter = job.result()
    fields = [field.name for field in row_iter.schema]
    return row_iter, fields, estimated, int(job.total_bytes_processed or 0), int(job.total_bytes_billed or 0)


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, default=str)
    return str(value)


def output_path(base_dir: Path, day: date, platform_filter: str | None) -> Path:
    day_suffix = suffix(day)
    part_name = "part-00000.csv.gz" if not platform_filter else f"part-platform-{safe_part(platform_filter)}.csv.gz"
    return (
        base_dir
        / f"date={day_suffix}"
        / part_name
    )


def manifest_path(data_path: Path) -> Path:
    return data_path.with_suffix(data_path.suffix + ".manifest.json")


def complete_marker_path(base_dir: Path, day: date, platform: str | None) -> Path:
    scope = f"platform={safe_part(platform)}" if platform else "all"
    return base_dir / f"date={suffix(day)}" / f"_complete_{scope}.json"


def is_day_cached(base_dir: Path, day: date, platform: str | None) -> bool:
    day_dir = base_dir / f"date={suffix(day)}"
    expected_part = output_path(base_dir, day, platform)
    marker = complete_marker_path(base_dir, day, platform)
    if not expected_part.exists() or not manifest_path(expected_part).exists():
        return False
    if not marker.exists():
        return True
    try:
        payload = json.loads(marker.read_text(encoding="utf-8-sig"))
    except Exception:
        return False
    if int(payload.get("schema_version", -1)) != SCHEMA_VERSION:
        return False
    files = payload.get("files")
    if not isinstance(files, list) or not files:
        return False
    for path_text in files:
        try:
            data_path = repo_path(str(path_text))
        except Exception:
            return False
        if not data_path.exists() or not manifest_path(data_path).exists():
            return False
        try:
            data_path.relative_to(day_dir.resolve())
        except ValueError:
            return False
    return True


def write_partitions(
    rows: Iterable[bigquery.table.Row],
    fields: list[str],
    base_dir: Path,
    day: date,
    platform_filter: str | None,
) -> tuple[dict[str, int], list[str]]:
    path = output_path(base_dir, day, platform_filter)
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    try:
        handle = gzip.open(path, "wt", encoding="utf-8", newline="")
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            row_dict = dict(row.items())
            writer.writerow({field: value_to_text(row_dict.get(field)) for field in fields})
            count += 1
    finally:
        try:
            handle.close()
        except UnboundLocalError:
            pass
    path_text = rel(path)
    return {path_text: count}, [path_text]


def write_manifest(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Incremental daily GA4 slim local cache extractor.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--start-date", required=True, help="Start table suffix YYYYMMDD or YYYY-MM-DD.")
    parser.add_argument("--end-date", required=True, help="End table suffix YYYYMMDD or YYYY-MM-DD.")
    parser.add_argument("--market", choices=sorted(MARKET_COUNTRY), help=argparse.SUPPRESS)
    parser.add_argument("--platform", choices=("android", "ios", "web"), help="Optional platform partition to extract.")
    parser.add_argument("--event-scope", choices=("all", "union"), default="all", help="all preserves UQS active-return retention; union is cheaper but not retention-complete.")
    parser.add_argument("--dry-run", action="store_true", help="Print schema and planned event allowlist; do not query BigQuery or write files.")
    parser.add_argument("--overwrite", action="store_true", help="Rebuild cached days even if the completion marker exists.")
    parser.add_argument("--max-gb", type=float, default=DEFAULT_MAX_GB, help=f"maximum_bytes_billed in GiB. Default: {DEFAULT_MAX_GB:g}.")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help=f"Repo-relative UQS config. Default: {DEFAULT_CONFIG}.")
    parser.add_argument("--funnels", default=DEFAULT_FUNNELS, help=f"Repo-relative GA4 funnel registry. Default: {DEFAULT_FUNNELS}.")
    parser.add_argument("--project", help="Override billing/job project from config.ga4.project.")
    parser.add_argument("--dataset", help="Override GA4 dataset from config.ga4.dataset.")
    parser.add_argument("--sa", help="Override service account path from config.ga4.service_account.")
    parser.add_argument("--out-dir", default=str(OUTPUT_DIR).replace("\\", "/"), help="Repo-relative output directory.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()
    if args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")

    try:
        config = load_json(args.config)
        event_classes = load_event_classes()
        funnels = load_json(args.funnels)
        growth_config = load_optional_json(DEFAULT_GROWTH_CONFIG)
        ga4 = config["ga4"]
        project = args.project or ga4["project"]
        dataset = args.dataset or ga4["dataset"]
        sa = args.sa or ga4["service_account"]
        start = parse_yyyymmdd(args.start_date, "--start-date")
        end = parse_yyyymmdd(args.end_date, "--end-date")
        if start > end:
            raise ValueError("--start-date must be <= --end-date")
        if args.market:
            raise ValueError("--market pre-filter is no longer supported; events_slim cache is all-market by design")
        event_names, param_keys, schema = collect_union_schema(config, funnels, growth_config)
        schema.update(event_class_manifest(event_classes))
        out_dir = repo_path(args.out_dir)
        requested_days = list(daterange(start, end))
        missing_days = [
            day for day in requested_days
            if args.overwrite or not is_day_cached(out_dir, day, args.platform)
        ]
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    print("Union schema:", json.dumps(schema, ensure_ascii=False, sort_keys=True), file=sys.stderr)
    print(f"Retention active-day rule: {event_classes['active_day_rule']}", file=sys.stderr)
    if args.dry_run:
        sample = [
            event
            for event in ("app_remove", "HomeScr_Banner_Show", "HomeScr_Popup_Show", "notification_shown")
            if event in event_names
        ]
        print(f"Dry-run event allowlist: size={len(event_names)}; sample={','.join(sample)}", file=sys.stderr)
    print(f"Event scope: {args.event_scope}", file=sys.stderr)
    print(f"Window: {suffix(start)}..{suffix(end)}", file=sys.stderr)
    print("Market filter: none (all-market daily cache)", file=sys.stderr)
    if args.platform:
        print(f"Platform filter: {args.platform.upper()}", file=sys.stderr)
    print(f"Requested days: {len(requested_days)}", file=sys.stderr)
    print(f"Cached days skipped: {len(requested_days) - len(missing_days)}", file=sys.stderr)
    print(f"Missing days to query: {len(missing_days)}", file=sys.stderr)
    if not missing_days:
        print("All requested days are already cached. BigQuery bytes billed: 0 B", file=sys.stderr)
        return 0
    if args.dry_run:
        print("Dry run only. No BigQuery query executed; no local slim files written.", file=sys.stderr)
        print("BigQuery bytes billed: 0 B", file=sys.stderr)
        return 0

    try:
        client, dataset_ref, location = make_client(project, dataset, sa)
        dataset_name = validate_dataset_name(dataset)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    total_estimated = 0
    total_processed = 0
    total_billed = 0
    written_total = 0

    for day in missing_days:
        sql = build_sql(
            dataset_name,
            param_keys,
            platform=args.platform,
            event_scope=args.event_scope,
            event_names=event_names,
            event_level_event_names=schema["event_level_event_names"],
            user_day_aggregate_event_names=schema["user_day_aggregate_event_names"],
            event_classes=event_classes,
        )
        params = query_params(day, day, args.platform)
        print(f"== cache day {suffix(day)} ==", file=sys.stderr)
        try:
            row_iter, fields, estimated, processed, billed = run_query(
                client,
                dataset_ref,
                location,
                sql,
                params,
                int(args.max_gb * 1024**3),
                args.dry_run,
            )
        except Exception as exc:
            print(f"Error: query failed for {suffix(day)}: {exc}", file=sys.stderr)
            return 1
        total_estimated += estimated
        total_processed += processed
        total_billed += billed
        if args.dry_run:
            continue

        counts, paths = write_partitions(row_iter, fields, out_dir, day, args.platform)
        written_total += sum(counts.values())
        for path, count in counts.items():
            print(f"Slim CSV written: {path} ({count:,} rows)", file=sys.stderr)
            write_manifest(
                repo_path(path).with_suffix(repo_path(path).suffix + ".manifest.json"),
                {
                    "file": path,
                    "rows": count,
                    "date": suffix(day),
                    "event_scope": args.event_scope,
                    "market_filter": None,
                    "platform_filter": args.platform,
                    "schema_version": SCHEMA_VERSION,
                    "bytes": {"estimated": estimated, "processed": processed, "billed": billed},
                    "schema": schema,
                    "columns": fields,
                    "updated_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
                },
            )
        write_manifest(
            complete_marker_path(out_dir, day, args.platform),
            {
                "date": suffix(day),
                "scope": f"platform={args.platform}" if args.platform else "all",
                "event_scope": args.event_scope,
                "schema_version": SCHEMA_VERSION,
                "files": paths,
                "rows": sum(counts.values()),
                "bytes": {"estimated": estimated, "processed": processed, "billed": billed},
                "updated_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
            },
        )
        if not paths:
            print(f"No rows returned for {suffix(day)}; completion marker written.", file=sys.stderr)

    print(f"Incremental summary: scanned {len(missing_days)} day(s), skipped {len(requested_days) - len(missing_days)} cached day(s)", file=sys.stderr)
    print(f"Total estimated bytes: {format_bytes(total_estimated)}", file=sys.stderr)
    print(f"Total bytes processed: {format_bytes(total_processed)}", file=sys.stderr)
    print(f"Total bytes billed: {format_bytes(total_billed)}", file=sys.stderr)
    if args.dry_run:
        print("Dry run only. No local slim files written.", file=sys.stderr)
    else:
        print(f"Total slim rows written: {written_total:,}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
