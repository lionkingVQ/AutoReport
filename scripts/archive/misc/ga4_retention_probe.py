"""Cheap GA4 BigQuery probe for UAC Android D1 retention inflation.

The script reuses the BigQuery client configuration from ga4_bq_query.py:
billing project, service-account path, dataset parsing, UTF-8 stdout, and
read-only SQL validation.

Default probe:
  cohort table: events_20260610
  D1 table:     events_20260611
  cohort: first_open, Android, google/cpc
"""

from __future__ import annotations

import argparse
import re
import sys
from typing import Any

from google.cloud import bigquery
from google.oauth2 import service_account

from ga4_bq_query import (
    DEFAULT_DATASET,
    DEFAULT_PROJECT,
    DEFAULT_SA,
    configure_windows_utf8,
    format_bytes,
    parse_dataset_ref,
    repo_path,
    validate_select_only,
)
from ga4_event_classes import passive_event_sql_condition, load_event_classes


DEFAULT_COHORT_DATE = "20260610"
DEFAULT_D1_DATE = "20260611"
DEFAULT_MAX_GIB = 10.0
DEFAULT_TOP_N = 25


def yyyymmdd(value: str) -> str:
    if not re.fullmatch(r"\d{8}", value):
        raise argparse.ArgumentTypeError("date must be YYYYMMDD")
    return value


def pct(numerator: int, denominator: int) -> str:
    if denominator <= 0:
        return "n/a"
    return f"{numerator / denominator * 100:.2f}%"


def table_ref(dataset_ref: bigquery.DatasetReference, suffix: str) -> str:
    return f"`{dataset_ref.project}.{dataset_ref.dataset_id}.events_{suffix}`"


def build_query(
    dataset_ref: bigquery.DatasetReference,
    cohort_date: str,
    d1_date: str,
    top_n: int,
    event_classes: dict[str, Any],
) -> str:
    cohort_table = table_ref(dataset_ref, cohort_date)
    d1_table = table_ref(dataset_ref, d1_date)

    passive_condition = passive_event_sql_condition("event_name", event_classes)

    active_raw_condition = """
        (
          event_name IN ('session_start', 'user_engagement', 'screen_view', 'DictScr_Query_Submit')
          OR REGEXP_CONTAINS(event_name, r'Scr')
          OR ENDS_WITH(event_name, '_Show')
        )
    """

    strict_active_raw_condition = """
        (
          event_name IN ('screen_view', 'DictScr_Query_Submit')
          OR REGEXP_CONTAINS(event_name, r'Scr')
          OR ENDS_WITH(event_name, '_Show')
        )
    """

    return f"""
WITH cohort AS (
  SELECT DISTINCT user_pseudo_id
  FROM {cohort_table}
  WHERE event_date = @cohort_event_date
    AND event_name = 'first_open'
    AND user_pseudo_id IS NOT NULL
    AND (device.operating_system = 'Android' OR platform = 'ANDROID')
    AND traffic_source.source = @source
    AND traffic_source.medium = @medium
),
d1_events AS (
  SELECT
    e.user_pseudo_id,
    e.event_name
  FROM {d1_table} AS e
  JOIN cohort AS c
    USING (user_pseudo_id)
  WHERE e.event_date = @d1_event_date
    AND e.user_pseudo_id IS NOT NULL
),
event_labeled AS (
  SELECT
    user_pseudo_id,
    event_name,
    {passive_condition} AS is_passive,
    {active_raw_condition} AS is_active_raw,
    {strict_active_raw_condition} AS is_strict_active_raw,
    event_name = 'session_start' AS is_session_start,
    event_name = 'user_engagement' AS is_user_engagement,
    event_name = 'screen_view' AS is_screen_view,
    event_name IN ('session_start', 'user_engagement') AS is_session_or_engagement,
    STARTS_WITH(event_name, 'aud_enter_') AS is_audience_event,
    event_name = 'daily_active' AS is_daily_active,
    (
      event_name IN ('screen_view', 'DictScr_Query_Submit')
      OR REGEXP_CONTAINS(event_name, r'Scr')
      OR ENDS_WITH(event_name, '_Show')
    ) AS is_screen_or_feature_raw,
    LOWER(event_name) = 'notification_open' AS is_notification_open,
    LOWER(event_name) IN ('notification_receive', 'notification_received') AS is_notification_receive,
    LOWER(event_name) IN ('notification_shown', 'notification_local_shown') AS is_notification_shown,
    LOWER(event_name) IN ('notification_dismiss', 'notification_dismissed') AS is_notification_dismiss,
    event_name = 'app_update' AS is_app_update,
    event_name = 'app_remove' AS is_app_remove
  FROM d1_events
),
event_classified AS (
  SELECT
    user_pseudo_id,
    event_name,
    is_passive,
    is_active_raw AND NOT is_passive AS is_active,
    is_strict_active_raw AND NOT is_passive AS is_strict_active,
    is_session_start,
    is_user_engagement,
    is_screen_view,
    is_session_or_engagement,
    is_audience_event,
    is_daily_active,
    is_screen_or_feature_raw AND NOT is_passive AS is_screen_or_feature,
    is_notification_open,
    is_notification_receive,
    is_notification_shown,
    is_notification_dismiss,
    is_app_update,
    is_app_remove
  FROM event_labeled
),
user_flags AS (
  SELECT
    user_pseudo_id,
    COUNTIF(is_active) > 0 AS has_active,
    COUNTIF(is_strict_active) > 0 AS has_strict_active,
    COUNTIF(is_passive) > 0 AS has_passive,
    COUNTIF(NOT is_active AND NOT is_passive) > 0 AS has_other_non_active,
    COUNTIF(is_session_start) > 0 AS has_session_start,
    COUNTIF(is_user_engagement) > 0 AS has_user_engagement,
    COUNTIF(is_screen_view) > 0 AS has_screen_view,
    COUNTIF(is_session_or_engagement) > 0 AS has_session_or_engagement,
    COUNTIF(is_screen_or_feature) > 0 AS has_screen_or_feature,
    COUNTIF(is_audience_event) > 0 AS has_audience_event,
    COUNTIF(is_daily_active) > 0 AS has_daily_active,
    COUNTIF(is_notification_open) > 0 AS has_notification_open,
    COUNTIF(is_notification_receive) > 0 AS has_notification_receive,
    COUNTIF(is_notification_shown) > 0 AS has_notification_shown,
    COUNTIF(is_notification_dismiss) > 0 AS has_notification_dismiss,
    COUNTIF(is_app_update) > 0 AS has_app_update,
    COUNTIF(is_app_remove) > 0 AS has_app_remove
  FROM event_classified
  GROUP BY user_pseudo_id
),
summary AS (
  SELECT
    (SELECT COUNT(*) FROM cohort) AS n_cohort,
    COUNT(*) AS d1_retained_any,
    COUNTIF(has_active) AS d1_active,
    COUNT(*) - COUNTIF(has_active) AS d1_passive_only,
    COUNTIF(has_strict_active) AS d1_active_excluding_session_engagement,
    COUNTIF(has_session_start) AS session_start_users,
    COUNTIF(has_user_engagement) AS user_engagement_users,
    COUNTIF(has_screen_view) AS screen_view_users,
    COUNTIF(has_screen_or_feature) AS screen_or_feature_users,
    COUNTIF(has_session_or_engagement AND NOT has_screen_or_feature)
      AS session_or_engagement_only_no_screen_feature_users,
    COUNTIF(has_session_or_engagement AND has_passive AND NOT has_screen_or_feature)
      AS session_or_engagement_with_passive_no_screen_feature_users,
    COUNTIF(has_passive) AS passive_event_users,
    COUNTIF(has_passive AND NOT has_active) AS non_active_with_passive_users,
    COUNTIF(has_passive AND NOT has_active AND NOT has_other_non_active) AS known_passive_only_users,
    COUNTIF(NOT has_active AND has_other_non_active) AS non_active_with_other_users,
    COUNTIF(has_audience_event) AS audience_event_users,
    COUNTIF(has_daily_active) AS daily_active_users,
    COUNTIF(has_notification_open) AS notification_open_users,
    COUNTIF(has_notification_receive) AS notification_receive_users,
    COUNTIF(has_notification_shown) AS notification_shown_users,
    COUNTIF(has_notification_dismiss) AS notification_dismiss_users,
    COUNTIF(has_app_update) AS app_update_users,
    COUNTIF(has_app_remove) AS app_remove_users
  FROM user_flags
),
event_counts AS (
  SELECT
    event_name,
    CASE
      WHEN MAX(is_active) THEN 'ACTIVE'
      ELSE 'PASSIVE'
    END AS event_class,
    COUNT(DISTINCT user_pseudo_id) AS distinct_users,
    COUNT(*) AS event_count
  FROM event_classified
  GROUP BY event_name
)
SELECT
  (SELECT AS STRUCT * FROM summary) AS summary,
  ARRAY(
    SELECT AS STRUCT
      event_name,
      event_class,
      distinct_users,
      event_count
    FROM event_counts
    ORDER BY distinct_users DESC, event_count DESC, event_name
    LIMIT {top_n}
  ) AS top_events
"""


def scalar_params(args: argparse.Namespace) -> list[bigquery.ScalarQueryParameter]:
    return [
        bigquery.ScalarQueryParameter("cohort_event_date", "STRING", args.cohort_date),
        bigquery.ScalarQueryParameter("d1_event_date", "STRING", args.d1_date),
        bigquery.ScalarQueryParameter("source", "STRING", args.source),
        bigquery.ScalarQueryParameter("medium", "STRING", args.medium),
    ]


def query_config(
    *,
    dataset_ref: bigquery.DatasetReference,
    args: argparse.Namespace,
    dry_run: bool,
    max_bytes: int,
) -> bigquery.QueryJobConfig:
    return bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        dry_run=dry_run,
        maximum_bytes_billed=max_bytes,
        query_parameters=scalar_params(args),
        use_query_cache=False,
    )


def row_to_dict(row: Any) -> dict[str, Any]:
    if row is None:
        return {}
    if hasattr(row, "items"):
        return dict(row.items())
    return dict(row)


def as_int(value: Any) -> int:
    if value is None:
        return 0
    return int(value)


def print_table(rows: list[dict[str, Any]], columns: list[tuple[str, str]]) -> None:
    if not rows:
        print("(no rows)")
        return

    widths: dict[str, int] = {}
    for key, label in columns:
        widths[key] = len(label)
    for row in rows:
        for key, _label in columns:
            widths[key] = max(widths[key], len(str(row.get(key, ""))))

    header = " | ".join(label.ljust(widths[key]) for key, label in columns)
    divider = "-+-".join("-" * widths[key] for key, _label in columns)
    print(header)
    print(divider)
    for row in rows:
        print(" | ".join(str(row.get(key, "")).ljust(widths[key]) for key, _label in columns))


def render_report(
    *,
    summary: dict[str, Any],
    top_events: list[dict[str, Any]],
    estimated_bytes: int,
    processed_bytes: int,
    billed_bytes: int,
    args: argparse.Namespace,
) -> None:
    n_cohort = as_int(summary.get("n_cohort"))
    d1_retained_any = as_int(summary.get("d1_retained_any"))
    d1_active = as_int(summary.get("d1_active"))
    d1_passive_only = as_int(summary.get("d1_passive_only"))
    d1_active_strict = as_int(summary.get("d1_active_excluding_session_engagement"))

    print()
    print("GA4 D1 retention probe")
    print("======================")
    print(f"Dataset: {args.dataset}")
    print(f"Cohort table/date: events_{args.cohort_date} / {args.cohort_date}")
    print(f"D1 table/date: events_{args.d1_date} / {args.d1_date}")
    print(f"Cohort filter: first_open, Android, source={args.source!r}, medium={args.medium!r}")
    print(f"Dry-run estimated bytes processed: {format_bytes(estimated_bytes)}")
    print(f"Total bytes processed: {format_bytes(processed_bytes)}")
    print(f"Total bytes billed: {format_bytes(billed_bytes)}")

    print()
    print("Summary")
    print("-------")
    print(f"1. n_cohort: {n_cohort:,}")
    print(
        "2. D1_retained_any: "
        f"{d1_retained_any:,} ({pct(d1_retained_any, n_cohort)} of cohort)"
    )
    print(
        "3. D1_active: "
        f"{d1_active:,} ({pct(d1_active, n_cohort)} of cohort)"
    )
    print(
        "4. D1_passive_only = retained_any - active: "
        f"{d1_passive_only:,} ({pct(d1_passive_only, n_cohort)} of cohort; "
        f"{pct(d1_passive_only, d1_retained_any)} of retained_any)"
    )
    print(
        "5. D1_active excluding session_start/user_engagement: "
        f"{d1_active_strict:,} ({pct(d1_active_strict, n_cohort)} of cohort)"
    )

    print()
    print("Session/user_engagement inflation check")
    print("---------------------------------------")
    diagnostics = [
        ("session_start users", "session_start_users"),
        ("user_engagement users", "user_engagement_users"),
        ("screen_view users", "screen_view_users"),
        ("screen/feature users (strict lower bound)", "screen_or_feature_users"),
        (
            "session/user_engagement users with no screen/feature event",
            "session_or_engagement_only_no_screen_feature_users",
        ),
        (
            "session/user_engagement + passive users with no screen/feature event",
            "session_or_engagement_with_passive_no_screen_feature_users",
        ),
        ("any known passive/background event users", "passive_event_users"),
        ("non-active users with known passive/background event", "non_active_with_passive_users"),
        ("known passive/background-only users", "known_passive_only_users"),
        ("non-active users with unclassified non-active events", "non_active_with_other_users"),
        ("aud_enter_* audience event users", "audience_event_users"),
        ("daily_active users", "daily_active_users"),
        ("notification_open users", "notification_open_users"),
        ("notification_receive/received users", "notification_receive_users"),
        ("notification_shown/local_shown users", "notification_shown_users"),
        ("notification_dismiss/dismissed users", "notification_dismiss_users"),
        ("app_update users", "app_update_users"),
        ("app_remove users", "app_remove_users"),
    ]
    for label, key in diagnostics:
        value = as_int(summary.get(key))
        print(f"- {label}: {value:,} ({pct(value, n_cohort)} of cohort)")

    print()
    print(f"Top {args.top_n} D1 event_name among cohort users")
    print("----------------------------------------------")
    table_rows = []
    for event in top_events:
        distinct_users = as_int(event.get("distinct_users"))
        table_rows.append(
            {
                "event_name": event.get("event_name", ""),
                "class": event.get("event_class", ""),
                "distinct_users": f"{distinct_users:,}",
                "pct_cohort": pct(distinct_users, n_cohort),
                "event_count": f"{as_int(event.get('event_count')):,}",
            }
        )
    print_table(
        table_rows,
        [
            ("event_name", "event_name"),
            ("class", "class"),
            ("distinct_users", "distinct_users"),
            ("pct_cohort", "% cohort"),
            ("event_count", "event_count"),
        ],
    )

    print()
    if n_cohort == 0:
        print("Conclusion: no cohort users matched the requested filter, so retention cannot be evaluated.")
    else:
        print(
            "Conclusion input: passive/non-active inflation is "
            f"{d1_passive_only:,} users, {pct(d1_passive_only, n_cohort)} of cohort and "
            f"{pct(d1_passive_only, d1_retained_any)} of retained_any. "
            "Compare D1_active with the stricter screen/feature lower bound above before treating "
            "session_start/user_engagement as genuine app use."
        )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Dry-run then execute a cheap GA4 BigQuery D1 retention probe."
    )
    parser.add_argument("--cohort-date", type=yyyymmdd, default=DEFAULT_COHORT_DATE)
    parser.add_argument("--d1-date", type=yyyymmdd, default=DEFAULT_D1_DATE)
    parser.add_argument("--source", default="google")
    parser.add_argument("--medium", default="cpc")
    parser.add_argument("--top-n", type=int, default=DEFAULT_TOP_N)
    parser.add_argument(
        "--max-gib",
        type=float,
        default=DEFAULT_MAX_GIB,
        help=f"Abort unless dry-run estimate is strictly below this GiB limit. Default: {DEFAULT_MAX_GIB}.",
    )
    parser.add_argument(
        "--dry-run-only",
        action="store_true",
        help="Print only the dry-run estimate and do not execute the billed query.",
    )
    parser.add_argument("--project", default=DEFAULT_PROJECT, help=f"Billing/job project. Default: {DEFAULT_PROJECT}.")
    parser.add_argument("--sa", default=DEFAULT_SA, help=f"Repo-relative service-account key. Default: {DEFAULT_SA}.")
    parser.add_argument("--dataset", default=DEFAULT_DATASET, help=f"GA4 dataset. Default: {DEFAULT_DATASET}.")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()

    if args.top_n <= 0:
        parser.error("--top-n must be positive")
    if args.max_gib <= 0:
        parser.error("--max-gib must be greater than 0")

    try:
        dataset_ref = parse_dataset_ref(args.dataset, args.project)
        sa_path = repo_path(args.sa, must_exist=True)
        credentials = service_account.Credentials.from_service_account_file(str(sa_path))
        client = bigquery.Client(project=args.project, credentials=credentials)
        dataset = client.get_dataset(dataset_ref)
        location = dataset.location
        event_classes = load_event_classes()

        sql = validate_select_only(
            build_query(
                dataset_ref=dataset_ref,
                cohort_date=args.cohort_date,
                d1_date=args.d1_date,
                top_n=args.top_n,
                event_classes=event_classes,
            )
        )

        max_bytes = int(args.max_gib * 1024**3)
        strict_max_bytes = max_bytes - 1
        dry_job = client.query(
            sql,
            job_config=query_config(
                dataset_ref=dataset_ref,
                args=args,
                dry_run=True,
                max_bytes=strict_max_bytes,
            ),
            location=location,
        )
        estimated_bytes = int(dry_job.total_bytes_processed or 0)
        print(f"Dry-run estimated bytes processed: {format_bytes(estimated_bytes)}")
        print(f"Strict run threshold: < {format_bytes(max_bytes)}")

        if estimated_bytes >= max_bytes:
            print("ABORTED: dry-run estimate is not strictly below the configured limit.")
            return 3
        if args.dry_run_only:
            print("Dry-run only requested; billed query was not executed.")
            return 0

        job = client.query(
            sql,
            job_config=query_config(
                dataset_ref=dataset_ref,
                args=args,
                dry_run=False,
                max_bytes=strict_max_bytes,
            ),
            location=location,
        )
        rows = list(job.result(max_results=1))
        if not rows:
            print("ERROR: query returned no rows", file=sys.stderr)
            return 1

        row = rows[0]
        summary = row_to_dict(row["summary"])
        top_events = [row_to_dict(event) for event in row["top_events"]]
        render_report(
            summary=summary,
            top_events=top_events,
            estimated_bytes=estimated_bytes,
            processed_bytes=int(job.total_bytes_processed or 0),
            billed_bytes=int(job.total_bytes_billed or 0),
            args=args,
        )
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
