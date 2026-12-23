"""Focused GA4 BigQuery extractor for Android UAC UQS metrics by ad group.

This script intentionally returns only aggregate scorecard rows. It does not
download raw GA4 events and it never unnests event_params.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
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
from ga4_event_classes import active_event_sql_condition, load_event_classes

import sys as _sys_pc
from pathlib import Path as _Path_pc
_sys_pc.path.insert(0, str(_Path_pc(__file__).resolve().parents[0]))
from product import load_product_json  # noqa: E402


DEFAULT_CONFIG = "config/user_quality_scorecard.json"
DEFAULT_OUTPUT = "Raw Data/GA4/user_quality/uqs_by_adgroup_ALL_android_2026-06.csv"
DEFAULT_COHORT_START = "2026-06-01"
DEFAULT_COHORT_END = "2026-06-24"
DEFAULT_MAX_GB = 200.0

MARKET_COUNTRIES = {
    "Japan": "JP",
    "Vietnam": "VN",
    "Indonesia": "ID",
    "Taiwan": "TW",
    "United States": "US",
}

OUTPUT_FIELDS = [
    "market",
    "ad_group",
    "campaign_name_sample",
    "n_install",
    "thin",
    "unattributed_flag",
    "onboarding_completion",
    "activation_rate",
    "activation_touch_rate",
    "retention_d1",
    "retention_d3",
    "retention_d7",
    "paid_cr",
    "paywall_reach",
]


def rel(path: Path) -> str:
    return str(path.resolve().relative_to(repo_path("."))).replace("\\", "/")


def parse_date_arg(value: str, arg_name: str) -> date:
    text = (value or "").replace("-", "")
    if not re.fullmatch(r"\d{8}", text):
        raise ValueError(f"{arg_name} must be YYYY-MM-DD or YYYYMMDD: {value}")
    try:
        return datetime.strptime(text, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def date_from_suffix(value: str) -> date:
    return datetime.strptime(value, "%Y%m%d").date()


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


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, float):
        if math.isnan(value) or math.isinf(value):
            return ""
        return f"{value:.10g}"
    return str(value)


def pct_text(value: Any) -> str:
    if value in (None, ""):
        return ""
    try:
        return f"{float(value):.4f}"
    except (TypeError, ValueError):
        return str(value)


def load_config(path_text: str) -> dict[str, Any]:
    config_path = repo_path(path_text, must_exist=True)
    config = load_product_json(config_path)
    required = [
        "ga4",
        "platforms",
        "channels",
        "scoring_target",
        "validity_funnel",
        "activation_milestone",
        "retention",
        "monetization",
        "min_cohort_n",
    ]
    missing = [key for key in required if key not in config]
    if missing:
        raise ValueError(f"Config missing required key(s): {', '.join(missing)}")
    return config


def target_channel(config: dict[str, Any]) -> dict[str, Any]:
    target_key = str(config["scoring_target"])
    for channel in config["channels"]:
        if channel.get("key") == target_key:
            match = channel.get("match") or {}
            if not match.get("source") or not match.get("medium"):
                raise ValueError(f"Channel {target_key} needs match.source and match.medium")
            return channel
    raise ValueError(f"config.scoring_target references unknown channel: {target_key}")


def uqs_settings(config: dict[str, Any]) -> dict[str, Any]:
    android = (config.get("platforms") or {}).get("android")
    if not isinstance(android, dict) or not android.get("ga4_platform"):
        raise ValueError("config.platforms.android.ga4_platform is required")

    validity = config["validity_funnel"]
    steps = validity.get("steps") or []
    if not steps:
        raise ValueError("config.validity_funnel.steps must be non-empty")
    completion_event = str(validity.get("completion_event") or "").strip()
    if not completion_event:
        raise ValueError("config.validity_funnel.completion_event is required")

    activation = config["activation_milestone"]
    monetization = config["monetization"]
    retention = config["retention"]
    channel = target_channel(config)
    match = channel["match"]

    settings = {
        "first_open_event": str(steps[0]),
        "completion_event": completion_event,
        "activation_event": str(activation["event"]),
        "activation_count": int(activation["count"]),
        "activation_window_days": int(activation["window_days"]),
        "purchase_event": str(monetization["purchase_event"]),
        "paywall_event": str(monetization["paywall_event"]),
        "retention_points": [int(point) for point in retention.get("points_days", [])],
        "report_only_retention_points": [int(point) for point in retention.get("report_only_points_days", [])],
        "min_cohort_n": int(config["min_cohort_n"]),
        "ga4_platform": str(android["ga4_platform"]).upper(),
        "uac_source": str(match["source"]).strip().lower(),
        "uac_medium": str(match["medium"]).strip().lower(),
    }
    if 1 not in settings["retention_points"] or 3 not in settings["retention_points"]:
        raise ValueError("config.retention.points_days must include D1 and D3 for this report")
    return settings


def make_client(project: str, dataset: str, sa: str) -> tuple[bigquery.Client, bigquery.DatasetReference, str]:
    sa_path = repo_path(sa, must_exist=True)
    dataset_ref = parse_dataset_ref(validate_dataset_name(dataset), project)
    credentials = service_account.Credentials.from_service_account_file(str(sa_path))
    client = bigquery.Client(project=project, credentials=credentials)
    dataset_obj = client.get_dataset(dataset_ref)
    return client, dataset_ref, dataset_obj.location


def latest_suffix_sql(dataset: str) -> str:
    return f"""
    SELECT
      MAX(_TABLE_SUFFIX) AS latest_suffix
    FROM `{dataset}.events_*`
    WHERE REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{{8}}$')
    """


def main_sql(dataset: str, event_classes: dict[str, Any]) -> str:
    market_case = """
        CASE TRIM(geo.country)
          WHEN 'Japan' THEN 'JP'
          WHEN 'Vietnam' THEN 'VN'
          WHEN 'Indonesia' THEN 'ID'
          WHEN 'Taiwan' THEN 'TW'
          WHEN 'United States' THEN 'US'
          ELSE NULL
        END
    """
    active_retention_event = active_event_sql_condition("e.event_name", event_classes)
    return f"""
    WITH cohort_candidates AS (
      SELECT
        user_pseudo_id,
        PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS install_day,
        event_timestamp,
        {market_case} AS market,
        COALESCE(
          NULLIF(TRIM(session_traffic_source_last_click.google_ads_campaign.ad_group_name), ''),
          '(unattributed)'
        ) AS ad_group,
        NULLIF(TRIM(session_traffic_source_last_click.google_ads_campaign.campaign_name), '') AS campaign_name
      FROM `{dataset}.events_*`
      WHERE REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{{8}}$')
        AND _TABLE_SUFFIX BETWEEN @cohort_start_suffix AND @cohort_end_suffix
        AND user_pseudo_id IS NOT NULL
        AND event_name = @first_open_event
        AND (
          UPPER(COALESCE(platform, '')) = @ga4_platform
          OR LOWER(COALESCE(device.operating_system, '')) = 'android'
        )
        AND LOWER(TRIM(COALESCE(traffic_source.source, ''))) = @uac_source
        AND LOWER(TRIM(COALESCE(traffic_source.medium, ''))) = @uac_medium
        AND {market_case} IS NOT NULL
    ),
    cohort AS (
      SELECT user_pseudo_id, install_day, market, ad_group, campaign_name
      FROM cohort_candidates
      QUALIFY ROW_NUMBER() OVER (
        PARTITION BY user_pseudo_id
        ORDER BY event_timestamp, install_day
      ) = 1
    ),
    user_flags AS (
      SELECT
        c.market,
        c.ad_group,
        c.campaign_name,
        c.user_pseudo_id,
        c.install_day,
        DATE_ADD(c.install_day, INTERVAL 7 DAY) <= @event_end_date AS d7_available,
        COUNTIF(
          e.event_name = @completion_event
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) BETWEEN 0 AND 7
        ) > 0 AS onboarding_completion,
        COUNTIF(
          e.event_name = @activation_event
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY)
            BETWEEN 0 AND @activation_window_days - 1
        ) >= @activation_count AS activated,
        COUNTIF(
          e.event_name = @activation_event
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY)
            BETWEEN 0 AND @activation_window_days - 1
        ) > 0 AS activation_touched,
        COUNTIF(
          {active_retention_event}
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) = 1
        ) > 0 AS retained_d1,
        COUNTIF(
          {active_retention_event}
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) = 3
        ) > 0 AS retained_d3,
        IF(
          DATE_ADD(c.install_day, INTERVAL 7 DAY) <= @event_end_date,
          COUNTIF(
            {active_retention_event}
            AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) = 7
          ) > 0,
          NULL
        ) AS retained_d7,
        COUNTIF(
          e.event_name = @purchase_event
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) BETWEEN 0 AND 7
        ) > 0 AS paid,
        COUNTIF(
          e.event_name = @paywall_event
          AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) BETWEEN 0 AND 7
        ) > 0 AS paywall_reached
      FROM cohort AS c
      LEFT JOIN `{dataset}.events_*` AS e
        ON e.user_pseudo_id = c.user_pseudo_id
       AND REGEXP_CONTAINS(e._TABLE_SUFFIX, r'^\\d{{8}}$')
       AND e._TABLE_SUFFIX BETWEEN @cohort_start_suffix AND @event_end_suffix
       AND (
         UPPER(COALESCE(e.platform, '')) = @ga4_platform
         OR LOWER(COALESCE(e.device.operating_system, '')) = 'android'
       )
       AND DATE_DIFF(PARSE_DATE('%Y%m%d', e._TABLE_SUFFIX), c.install_day, DAY) BETWEEN 0 AND 7
      GROUP BY
        c.market,
        c.ad_group,
        c.campaign_name,
        c.user_pseudo_id,
        c.install_day
    ),
    by_ad_group AS (
      SELECT
        market,
        ad_group,
        ARRAY_TO_STRING(ARRAY_AGG(DISTINCT campaign_name IGNORE NULLS ORDER BY campaign_name LIMIT 3), ' | ') AS campaign_name_sample,
        COUNT(*) AS n_install,
        COUNT(*) < @min_cohort_n AS thin,
        ad_group = '(unattributed)' AS unattributed_flag,
        SAFE_DIVIDE(COUNTIF(onboarding_completion), COUNT(*)) AS onboarding_completion,
        SAFE_DIVIDE(COUNTIF(activated), COUNT(*)) AS activation_rate,
        SAFE_DIVIDE(COUNTIF(activation_touched), COUNT(*)) AS activation_touch_rate,
        SAFE_DIVIDE(COUNTIF(retained_d1), COUNT(*)) AS retention_d1,
        SAFE_DIVIDE(COUNTIF(retained_d3), COUNT(*)) AS retention_d3,
        SAFE_DIVIDE(COUNTIF(retained_d7), COUNTIF(d7_available)) AS retention_d7,
        SAFE_DIVIDE(COUNTIF(paid), COUNT(*)) AS paid_cr,
        SAFE_DIVIDE(COUNTIF(paywall_reached), COUNT(*)) AS paywall_reach,
        0 AS sort_total
      FROM user_flags
      GROUP BY market, ad_group
    ),
    by_market AS (
      SELECT
        market,
        '(TOTAL)' AS ad_group,
        ARRAY_TO_STRING(ARRAY_AGG(DISTINCT campaign_name IGNORE NULLS ORDER BY campaign_name LIMIT 3), ' | ') AS campaign_name_sample,
        COUNT(*) AS n_install,
        COUNT(*) < @min_cohort_n AS thin,
        FALSE AS unattributed_flag,
        SAFE_DIVIDE(COUNTIF(onboarding_completion), COUNT(*)) AS onboarding_completion,
        SAFE_DIVIDE(COUNTIF(activated), COUNT(*)) AS activation_rate,
        SAFE_DIVIDE(COUNTIF(activation_touched), COUNT(*)) AS activation_touch_rate,
        SAFE_DIVIDE(COUNTIF(retained_d1), COUNT(*)) AS retention_d1,
        SAFE_DIVIDE(COUNTIF(retained_d3), COUNT(*)) AS retention_d3,
        SAFE_DIVIDE(COUNTIF(retained_d7), COUNTIF(d7_available)) AS retention_d7,
        SAFE_DIVIDE(COUNTIF(paid), COUNT(*)) AS paid_cr,
        SAFE_DIVIDE(COUNTIF(paywall_reached), COUNT(*)) AS paywall_reach,
        1 AS sort_total
      FROM user_flags
      GROUP BY market
    )
    SELECT * EXCEPT(sort_total)
    FROM (
      SELECT * FROM by_market
      UNION ALL
      SELECT * FROM by_ad_group
    )
    ORDER BY market, sort_total DESC, n_install DESC, ad_group
    """


def query_parameters(
    *,
    cohort_start: date,
    cohort_end: date,
    event_end: date,
    settings: dict[str, Any],
) -> list[bigquery.ScalarQueryParameter]:
    return [
        bigquery.ScalarQueryParameter("cohort_start_suffix", "STRING", suffix(cohort_start)),
        bigquery.ScalarQueryParameter("cohort_end_suffix", "STRING", suffix(cohort_end)),
        bigquery.ScalarQueryParameter("event_end_suffix", "STRING", suffix(event_end)),
        bigquery.ScalarQueryParameter("event_end_date", "DATE", event_end.isoformat()),
        bigquery.ScalarQueryParameter("first_open_event", "STRING", settings["first_open_event"]),
        bigquery.ScalarQueryParameter("completion_event", "STRING", settings["completion_event"]),
        bigquery.ScalarQueryParameter("activation_event", "STRING", settings["activation_event"]),
        bigquery.ScalarQueryParameter("activation_count", "INT64", settings["activation_count"]),
        bigquery.ScalarQueryParameter("activation_window_days", "INT64", settings["activation_window_days"]),
        bigquery.ScalarQueryParameter("purchase_event", "STRING", settings["purchase_event"]),
        bigquery.ScalarQueryParameter("paywall_event", "STRING", settings["paywall_event"]),
        bigquery.ScalarQueryParameter("min_cohort_n", "INT64", settings["min_cohort_n"]),
        bigquery.ScalarQueryParameter("ga4_platform", "STRING", settings["ga4_platform"]),
        bigquery.ScalarQueryParameter("uac_source", "STRING", settings["uac_source"]),
        bigquery.ScalarQueryParameter("uac_medium", "STRING", settings["uac_medium"]),
    ]


def dry_run_query(
    *,
    client: bigquery.Client,
    dataset_ref: bigquery.DatasetReference,
    location: str,
    label: str,
    sql: str,
    params: list[bigquery.ScalarQueryParameter],
    max_bytes: int,
) -> int:
    validate_select_only(sql)
    job_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        query_parameters=params,
        dry_run=True,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )
    job = client.query(sql, job_config=job_config, location=location)
    estimated = int(job.total_bytes_processed or 0)
    print(f"{label} dry-run estimated bytes: {format_bytes(estimated)}", file=sys.stderr)
    return estimated


def execute_query(
    *,
    client: bigquery.Client,
    dataset_ref: bigquery.DatasetReference,
    location: str,
    label: str,
    sql: str,
    params: list[bigquery.ScalarQueryParameter],
    max_bytes: int,
) -> tuple[list[dict[str, Any]], list[str], int, int]:
    validate_select_only(sql)
    job_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        query_parameters=params,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )
    job = client.query(sql, job_config=job_config, location=location)
    row_iter = job.result()
    fields = [field.name for field in row_iter.schema]
    rows = [dict(row.items()) for row in row_iter]
    processed = int(job.total_bytes_processed or 0)
    billed = int(job.total_bytes_billed or 0)
    print(f"{label} bytes processed: {format_bytes(processed)}", file=sys.stderr)
    print(f"{label} bytes billed: {format_bytes(billed)}", file=sys.stderr)
    return rows, fields, processed, billed


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(path.name + ".tmp")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS, lineterminator="\n", extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow({field: value_to_text(row.get(field)) for field in OUTPUT_FIELDS})
        tmp_path.replace(path)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise


def print_table(rows: list[dict[str, Any]]) -> None:
    if not rows:
        print("(no rows)")
        return
    display_rows: list[dict[str, str]] = []
    for row in rows:
        display: dict[str, str] = {}
        for field in OUTPUT_FIELDS:
            value = row.get(field)
            if field in {
                "onboarding_completion",
                "activation_rate",
                "activation_touch_rate",
                "retention_d1",
                "retention_d3",
                "retention_d7",
                "paid_cr",
                "paywall_reach",
            }:
                display[field] = pct_text(value)
            else:
                display[field] = value_to_text(value)
        display_rows.append(display)

    widths = {field: len(field) for field in OUTPUT_FIELDS}
    for row in display_rows:
        for field in OUTPUT_FIELDS:
            cap = 60 if field == "campaign_name_sample" else 36
            widths[field] = min(max(widths[field], len(row[field])), cap)

    def trim(text: str, width: int) -> str:
        return text if len(text) <= width else text[: width - 1] + "..."

    header = " | ".join(field.ljust(widths[field]) for field in OUTPUT_FIELDS)
    divider = "-+-".join("-" * widths[field] for field in OUTPUT_FIELDS)
    print(header)
    print(divider)
    for row in display_rows:
        print(" | ".join(trim(row[field], widths[field]).ljust(widths[field]) for field in OUTPUT_FIELDS))


def market_totals(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    total_by_market = {str(row["market"]): row for row in rows if row.get("ad_group") == "(TOTAL)"}
    unattributed_by_market = {
        str(row["market"]): row
        for row in rows
        if row.get("ad_group") == "(unattributed)"
    }
    output = []
    for market in sorted(total_by_market):
        total_row = total_by_market[market]
        unattributed_row = unattributed_by_market.get(market, {})
        total = int(total_row.get("n_install") or 0)
        unattributed = int(unattributed_row.get("n_install") or 0)
        share = (unattributed / total) if total else 0.0
        output.append(
            {
                "market": market,
                "n_install": total,
                "unattributed_n": unattributed,
                "unattributed_share": share,
                "high_unattributed": share > 0.5,
            }
        )
    return output


def print_market_summary(rows: list[dict[str, Any]]) -> None:
    print("\nPer-market totals and unattributed share:")
    summary = market_totals(rows)
    if not summary:
        print("(no market totals)")
        return
    widths = {
        "market": len("market"),
        "n_install": len("n_install"),
        "unattributed_n": len("unattributed_n"),
        "unattributed_pct": len("unattributed_pct"),
        "flag": len("flag"),
    }
    rendered = []
    for item in summary:
        row = {
            "market": item["market"],
            "n_install": f"{item['n_install']}",
            "unattributed_n": f"{item['unattributed_n']}",
            "unattributed_pct": f"{item['unattributed_share']:.2%}",
            "flag": ">50%" if item["high_unattributed"] else "",
        }
        rendered.append(row)
        for key, value in row.items():
            widths[key] = max(widths[key], len(value))
    fields = ["market", "n_install", "unattributed_n", "unattributed_pct", "flag"]
    print(" | ".join(field.ljust(widths[field]) for field in fields))
    print("-+-".join("-" * widths[field] for field in fields))
    for row in rendered:
        print(" | ".join(row[field].ljust(widths[field]) for field in fields))


def print_metric_notes(settings: dict[str, Any], event_end: date) -> None:
    print("\nMetric notes:")
    print(
        "- onboarding_completion is an approximation of the strict sequential funnel: "
        f">=1 {settings['completion_event']} event on/after install within D0-D7."
    )
    print(
        "- retention_d1/d3/d7 use exact calendar-day active-return retention: "
        ">=1 non-passive Android GA4 event on install_day+N; "
        f"event scan ended at {suffix(event_end)}."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extract Android UAC UQS raw metrics by GA4 Google Ads ad group.")
    parser.add_argument("--start-date", default=DEFAULT_COHORT_START, help=f"Cohort start date. Default: {DEFAULT_COHORT_START}.")
    parser.add_argument("--end-date", default=DEFAULT_COHORT_END, help=f"Cohort end date inclusive. Default: {DEFAULT_COHORT_END}.")
    parser.add_argument("--out", default=DEFAULT_OUTPUT, help=f"Repo-relative CSV output path. Default: {DEFAULT_OUTPUT}.")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help=f"Repo-relative UQS config path. Default: {DEFAULT_CONFIG}.")
    parser.add_argument("--project", help="Override billing/job project from config.ga4.project.")
    parser.add_argument("--dataset", help="Override GA4 dataset from config.ga4.dataset.")
    parser.add_argument("--sa", help="Override service account path from config.ga4.service_account.")
    parser.add_argument("--max-gb", type=float, default=DEFAULT_MAX_GB, help=f"Total dry-run guard in GiB. Default: {DEFAULT_MAX_GB:g}.")
    parser.add_argument("--dry-run", action="store_true", help="Dry-run queries and print estimates; do not execute the main aggregate or write CSV.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()
    if args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")

    total_estimated = 0
    total_processed = 0
    total_billed = 0

    try:
        config = load_config(args.config)
        event_classes = load_event_classes()
        settings = uqs_settings(config)
        ga4 = config["ga4"]
        project = args.project or ga4["project"]
        dataset = validate_dataset_name(args.dataset or ga4["dataset"])
        sa = args.sa or ga4["service_account"]
        cohort_start = parse_date_arg(args.start_date, "--start-date")
        cohort_end = parse_date_arg(args.end_date, "--end-date")
        if cohort_start > cohort_end:
            raise ValueError("--start-date must be before or equal to --end-date")
        max_bytes = int(args.max_gb * 1024**3)
        out_path = repo_path(args.out)

        client, dataset_ref, location = make_client(project, dataset, sa)

        latest_sql_text = latest_suffix_sql(dataset)
        latest_estimated = dry_run_query(
            client=client,
            dataset_ref=dataset_ref,
            location=location,
            label="latest-table",
            sql=latest_sql_text,
            params=[],
            max_bytes=max_bytes,
        )
        total_estimated += latest_estimated
        latest_rows, _, latest_processed, latest_billed = execute_query(
            client=client,
            dataset_ref=dataset_ref,
            location=location,
            label="latest-table",
            sql=latest_sql_text,
            params=[],
            max_bytes=max_bytes,
        )
        total_processed += latest_processed
        total_billed += latest_billed
        latest_suffix = latest_rows[0].get("latest_suffix") if latest_rows else None
        if not latest_suffix:
            raise RuntimeError("No GA4 daily events_YYYYMMDD tables found")

        latest_date = date_from_suffix(str(latest_suffix))
        requested_event_end = cohort_end + timedelta(days=7)
        event_end = min(requested_event_end, latest_date)
        if event_end < cohort_start:
            raise RuntimeError(
                f"Latest GA4 table {latest_suffix} is before cohort start {suffix(cohort_start)}"
            )

        print(f"Latest daily GA4 events table: events_{latest_suffix}", file=sys.stderr)
        print(f"Cohort first_open window: {suffix(cohort_start)}..{suffix(cohort_end)}", file=sys.stderr)
        print(f"Event scan window: {suffix(cohort_start)}..{suffix(event_end)}", file=sys.stderr)
        print(
            "Metric config: "
            f"completion={settings['completion_event']}, "
            f"activation={settings['activation_event']} >= {settings['activation_count']} "
            f"in {settings['activation_window_days']} day(s), "
            f"purchase={settings['purchase_event']}, paywall={settings['paywall_event']}, "
            f"min_cohort_n={settings['min_cohort_n']}",
            file=sys.stderr,
        )

        print(f"Retention active-day rule: {event_classes['active_day_rule']}", file=sys.stderr)

        main_sql_text = main_sql(dataset, event_classes)
        params = query_parameters(
            cohort_start=cohort_start,
            cohort_end=cohort_end,
            event_end=event_end,
            settings=settings,
        )
        main_estimated = dry_run_query(
            client=client,
            dataset_ref=dataset_ref,
            location=location,
            label="uqs-adgroup-main",
            sql=main_sql_text,
            params=params,
            max_bytes=max_bytes,
        )
        total_estimated += main_estimated
        print(f"Total dry-run estimated bytes: {format_bytes(total_estimated)}", file=sys.stderr)
        print(f"Total maximum_bytes_billed guard: {format_bytes(max_bytes)}", file=sys.stderr)
        if total_estimated > max_bytes:
            raise RuntimeError(
                f"estimate {format_bytes(total_estimated)} exceeds guard {format_bytes(max_bytes)}"
            )
        if args.dry_run:
            print("Dry run only. Main aggregate was not executed; CSV was not written.", file=sys.stderr)
            print(f"Total bytes billed: {format_bytes(total_billed)}", file=sys.stderr)
            return 0

        rows, fields, main_processed, main_billed = execute_query(
            client=client,
            dataset_ref=dataset_ref,
            location=location,
            label="uqs-adgroup-main",
            sql=main_sql_text,
            params=params,
            max_bytes=max_bytes,
        )
        total_processed += main_processed
        total_billed += main_billed
        missing_fields = [field for field in OUTPUT_FIELDS if field not in fields]
        if missing_fields:
            raise RuntimeError(f"Main query missing output field(s): {', '.join(missing_fields)}")

        write_csv(out_path, rows)
        print(f"CSV written: {rel(out_path)} ({len(rows)} rows)", file=sys.stderr)
        print(f"Total bytes processed: {format_bytes(total_processed)}", file=sys.stderr)
        print(f"Total bytes billed: {format_bytes(total_billed)}", file=sys.stderr)

        print_metric_notes(settings, event_end)
        print_table(rows)
        print_market_summary(rows)
        print(f"\nTotal bytes billed: {format_bytes(total_billed)}")
        tw_total = next((item for item in market_totals(rows) if item["market"] == "TW"), None)
        if tw_total and tw_total["n_install"] < 100:
            print(
                "WARNING: TW Android UAC cohort is below 100 installs. "
                "Investigate cohort attribution fields before using this output.",
                file=sys.stderr,
            )
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        if total_estimated:
            print(f"Total dry-run estimated bytes before failure: {format_bytes(total_estimated)}", file=sys.stderr)
        print(f"Total bytes processed before failure: {format_bytes(total_processed)}", file=sys.stderr)
        print(f"Total bytes billed before failure: {format_bytes(total_billed)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
