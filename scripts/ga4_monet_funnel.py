"""Build a monetization funnel from the GA4 BigQuery export.

The cohort is anchored on each user's earliest PaywallScr_Show per normalized
paywall type in the selected date range. A user can therefore appear in more
than one paywall type row if they triggered multiple feature paywalls.

Examples:
  python scripts/ga4_monet_funnel.py --out D:\\tmp\\ga4_monet_funnel_last14d.csv
  python scripts/ga4_monet_funnel.py --start 20260601 --end 20260625 --window-days 7 --out tmp\\funnel.csv
  python scripts/ga4_monet_funnel.py --start 20260601 --end 20260625 --dry-run
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime, timedelta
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

# Nguồn GA4 KHÔNG còn là hằng cấp module: nó phụ thuộc sản phẩm đang chạy, giải trong main().
DEFAULT_SA = "config/sa-bigquery.json"
DEFAULT_WINDOW_DAYS = 7
DEFAULT_MAX_GB = 60.0
DEFAULT_MIN_ANCHOR = 50
DEFAULT_LOOKBACK_DAYS = 14
AUTO_SHRINK_GB = 60.0

FUNNEL_STEPS = [
    ("paywall_scr_show", "PaywallScr_Show"),
    ("upg_scr_show", "Upg_Scr_Show"),
    ("premium_package_click", "premium_package_click"),
    ("preorder_scr_show", "PreOrderScr_Show"),
    ("order_scr_show", "OrderScr_Show"),
    ("purchased", "purchased"),
]


def configure_windows_utf8() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8")


def repo_path(relative_path: str, *, must_exist: bool = False) -> Path:
    path = Path(relative_path)
    if path.is_absolute():
        raise ValueError(f"Use a repo-relative path, not an absolute path: {relative_path}")

    resolved = (REPO_ROOT / path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"Path escapes repo root: {relative_path}") from exc

    if must_exist and not resolved.exists():
        raise FileNotFoundError(f"Path not found: {relative_path}")
    return resolved


def resolve_output_path(path_text: str) -> Path:
    path = Path(path_text)
    if path.is_absolute():
        return path.resolve()
    return (REPO_ROOT / path).resolve()


def parse_dataset_ref(dataset: str, default_project: str) -> bigquery.DatasetReference:
    parts = dataset.split(".")
    if len(parts) == 1:
        return bigquery.DatasetReference(default_project, parts[0])
    if len(parts) == 2:
        return bigquery.DatasetReference(parts[0], parts[1])
    raise ValueError("--dataset must be DATASET or PROJECT.DATASET")


def validate_dataset_name(dataset: str) -> str:
    parts = dataset.split(".")
    if len(parts) == 1:
        pattern = r"^[A-Za-z_][A-Za-z0-9_]*$"
    elif len(parts) == 2:
        pattern = r"^[A-Za-z0-9_-]+\.[A-Za-z_][A-Za-z0-9_]*$"
    else:
        raise ValueError("--dataset must be DATASET or PROJECT.DATASET")

    if not re.match(pattern, dataset):
        raise ValueError(f"Invalid dataset name: {dataset}")
    return dataset


def parse_yyyymmdd(value: str, arg_name: str) -> date:
    if not re.fullmatch(r"\d{8}", value):
        raise ValueError(f"{arg_name} must be YYYYMMDD: {value}")
    try:
        return datetime.strptime(value, "%Y%m%d").date()
    except ValueError as exc:
        raise ValueError(f"{arg_name} is not a valid date: {value}") from exc


def suffix(value: date) -> str:
    return value.strftime("%Y%m%d")


def format_bytes(value: int) -> str:
    gib = value / (1024**3)
    return f"{value:,} bytes ({gib:.3f} GiB)"


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, default=str)
    return str(value)


def rows_to_dicts(rows: Iterable[bigquery.table.Row]) -> list[dict[str, str]]:
    output: list[dict[str, str]] = []
    for row in rows:
        output.append({key: value_to_text(value) for key, value in row.items()})
    return output


def write_csv(path: Path, rows: list[dict[str, str]], field_names: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=field_names, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def print_table(rows: list[dict[str, str]], field_names: list[str]) -> None:
    if not field_names:
        print("(no columns)")
        return
    if not rows:
        print("(no rows)")
        return

    widths = {name: len(name) for name in field_names}
    for row in rows:
        for name in field_names:
            widths[name] = min(max(widths[name], len(row.get(name, ""))), 42)

    def trim(text: str, width: int) -> str:
        return text if len(text) <= width else text[: width - 3] + "..."

    header = " | ".join(name.ljust(widths[name]) for name in field_names)
    divider = "-+-".join("-" * widths[name] for name in field_names)
    print(header)
    print(divider)
    for row in rows:
        print(" | ".join(trim(row.get(name, ""), widths[name]).ljust(widths[name]) for name in field_names))


def make_client(args: argparse.Namespace) -> tuple[bigquery.Client, bigquery.DatasetReference, str]:
    sa_path = repo_path(args.sa, must_exist=True)
    dataset = validate_dataset_name(args.dataset)
    dataset_ref = parse_dataset_ref(dataset, args.project)
    credentials = service_account.Credentials.from_service_account_file(str(sa_path))
    client = bigquery.Client(project=args.project, credentials=credentials)
    dataset_obj = client.get_dataset(dataset_ref)
    return client, dataset_ref, dataset_obj.location


def query_table_bounds(client: bigquery.Client, dataset: str, location: str) -> tuple[str, str]:
    sql = f"""
    SELECT
      MIN(_TABLE_SUFFIX) AS min_suffix,
      MAX(_TABLE_SUFFIX) AS max_suffix
    FROM `{dataset}.events_*`
    WHERE REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{{8}}$')
    """
    job_config = bigquery.QueryJobConfig(use_query_cache=False)
    row = next(iter(client.query(sql, job_config=job_config, location=location).result()))
    if not row["min_suffix"] or not row["max_suffix"]:
        raise RuntimeError(f"No daily events_YYYYMMDD tables found in {dataset}")
    return str(row["min_suffix"]), str(row["max_suffix"])


def default_date_range(min_table: str, max_table: str) -> tuple[date, date]:
    min_date = parse_yyyymmdd(min_table, "min table suffix")
    max_date = parse_yyyymmdd(max_table, "max table suffix")
    start_date = max(min_date, max_date - timedelta(days=DEFAULT_LOOKBACK_DAYS - 1))
    return start_date, max_date


def grouping_queries(by_type: bool, by_platform: bool) -> str:
    metric_select = """
      COUNT(DISTINCT user_pseudo_id) AS paywall_scr_show_users,
      COUNT(DISTINCT IF(upg_scr_show_ts IS NOT NULL, user_pseudo_id, NULL)) AS upg_scr_show_users,
      COUNT(DISTINCT IF(premium_package_click_ts IS NOT NULL, user_pseudo_id, NULL)) AS premium_package_click_users,
      COUNT(DISTINCT IF(preorder_scr_show_ts IS NOT NULL, user_pseudo_id, NULL)) AS preorder_scr_show_users,
      COUNT(DISTINCT IF(order_scr_show_ts IS NOT NULL, user_pseudo_id, NULL)) AS order_scr_show_users,
      COUNT(DISTINCT IF(purchased_ts IS NOT NULL, user_pseudo_id, NULL)) AS purchased_users
    """

    queries: list[str] = []
    if by_type and by_platform:
        queries.append(
            f"""
            SELECT
              'detail' AS row_level,
              type_bucket AS paywall_type,
              platform_bucket AS platform,
              {metric_select}
            FROM labeled
            GROUP BY type_bucket, platform_bucket
            """
        )
        queries.append(
            f"""
            SELECT
              'all_types_by_platform' AS row_level,
              'ALL_TYPES' AS paywall_type,
              platform_bucket AS platform,
              {metric_select}
            FROM labeled
            GROUP BY platform_bucket
            """
        )
    elif by_type and not by_platform:
        queries.append(
            f"""
            SELECT
              'detail' AS row_level,
              type_bucket AS paywall_type,
              'ALL_PLATFORMS' AS platform,
              {metric_select}
            FROM labeled
            GROUP BY type_bucket
            """
        )
    elif not by_type and by_platform:
        queries.append(
            f"""
            SELECT
              'all_types_by_platform' AS row_level,
              'ALL_TYPES' AS paywall_type,
              platform_bucket AS platform,
              {metric_select}
            FROM labeled
            GROUP BY platform_bucket
            """
        )

    queries.append(
        f"""
        SELECT
          'grand_total' AS row_level,
          'ALL_TYPES' AS paywall_type,
          'ALL_PLATFORMS' AS platform,
          {metric_select}
        FROM labeled
        """
    )
    return "\nUNION ALL\n".join(queries)


def build_funnel_sql(dataset: str, by_type: bool, by_platform: bool) -> str:
    grouped_sql = grouping_queries(by_type=by_type, by_platform=by_platform)
    event_names = ", ".join(f"'{name}'" for _, name in FUNNEL_STEPS)
    return f"""
    WITH source AS (
      SELECT
        user_pseudo_id,
        event_name,
        event_timestamp,
        COALESCE(NULLIF(TRIM(device.operating_system), ''), 'unknown') AS platform,
        CASE
          WHEN event_name = 'PaywallScr_Show' THEN COALESCE(
            NULLIF(
              LOWER(TRIM((
                SELECT COALESCE(
                  param.value.string_value,
                  CAST(param.value.int_value AS STRING),
                  CAST(param.value.float_value AS STRING),
                  CAST(param.value.double_value AS STRING)
                )
                FROM UNNEST(event_params) AS param
                WHERE param.key = 'type'
                LIMIT 1
              ))),
              ''
            ),
            '(not set)'
          )
          ELSE NULL
        END AS paywall_type
      FROM `{dataset}.events_*`
      WHERE _TABLE_SUFFIX BETWEEN @start_date AND @end_date
        AND REGEXP_CONTAINS(_TABLE_SUFFIX, r'^\\d{{8}}$')
        AND user_pseudo_id IS NOT NULL
        AND event_name IN ({event_names})
    ),
    anchor_candidates AS (
      SELECT
        user_pseudo_id,
        paywall_type,
        platform,
        event_timestamp AS paywall_scr_show_ts,
        ROW_NUMBER() OVER (
          PARTITION BY user_pseudo_id, paywall_type
          ORDER BY event_timestamp, platform
        ) AS anchor_rank
      FROM source
      WHERE event_name = 'PaywallScr_Show'
    ),
    anchors AS (
      SELECT
        user_pseudo_id,
        paywall_type,
        platform,
        paywall_scr_show_ts,
        paywall_scr_show_ts + @window_micros AS deadline_ts
      FROM anchor_candidates
      WHERE anchor_rank = 1
    ),
    events_by_user AS (
      SELECT
        user_pseudo_id,
        ARRAY_AGG(STRUCT(event_name, event_timestamp) ORDER BY event_timestamp, event_name) AS events
      FROM source
      GROUP BY user_pseudo_id
    ),
    step2 AS (
      SELECT
        a.*,
        (
          SELECT MIN(event_timestamp)
          FROM UNNEST(e.events)
          WHERE event_name = 'Upg_Scr_Show'
            AND event_timestamp >= a.paywall_scr_show_ts
            AND event_timestamp <= a.deadline_ts
        ) AS upg_scr_show_ts
      FROM anchors AS a
      JOIN events_by_user AS e USING (user_pseudo_id)
    ),
    step3 AS (
      SELECT
        s.*,
        (
          SELECT MIN(event_timestamp)
          FROM UNNEST(e.events)
          WHERE event_name = 'premium_package_click'
            AND event_timestamp >= s.upg_scr_show_ts
            AND event_timestamp <= s.deadline_ts
        ) AS premium_package_click_ts
      FROM step2 AS s
      JOIN events_by_user AS e USING (user_pseudo_id)
    ),
    step4 AS (
      SELECT
        s.*,
        (
          SELECT MIN(event_timestamp)
          FROM UNNEST(e.events)
          WHERE event_name = 'PreOrderScr_Show'
            AND event_timestamp >= s.premium_package_click_ts
            AND event_timestamp <= s.deadline_ts
        ) AS preorder_scr_show_ts
      FROM step3 AS s
      JOIN events_by_user AS e USING (user_pseudo_id)
    ),
    step5 AS (
      SELECT
        s.*,
        (
          SELECT MIN(event_timestamp)
          FROM UNNEST(e.events)
          WHERE event_name = 'OrderScr_Show'
            AND event_timestamp >= s.preorder_scr_show_ts
            AND event_timestamp <= s.deadline_ts
        ) AS order_scr_show_ts
      FROM step4 AS s
      JOIN events_by_user AS e USING (user_pseudo_id)
    ),
    matched AS (
      SELECT
        s.*,
        (
          SELECT MIN(event_timestamp)
          FROM UNNEST(e.events)
          WHERE event_name = 'purchased'
            AND event_timestamp >= s.order_scr_show_ts
            AND event_timestamp <= s.deadline_ts
        ) AS purchased_ts
      FROM step5 AS s
      JOIN events_by_user AS e USING (user_pseudo_id)
    ),
    type_counts AS (
      SELECT
        paywall_type,
        COUNT(DISTINCT user_pseudo_id) AS anchor_users
      FROM matched
      GROUP BY paywall_type
    ),
    labeled AS (
      SELECT
        m.user_pseudo_id,
        IF(t.anchor_users < @min_anchor, 'other', m.paywall_type) AS type_bucket,
        m.platform AS platform_bucket,
        m.paywall_scr_show_ts,
        m.upg_scr_show_ts,
        m.premium_package_click_ts,
        m.preorder_scr_show_ts,
        m.order_scr_show_ts,
        m.purchased_ts
      FROM matched AS m
      JOIN type_counts AS t USING (paywall_type)
    ),
    grouped AS (
      {grouped_sql}
    )
    SELECT
      @start_date AS start_date,
      @end_date AS end_date,
      @window_days AS window_days,
      row_level,
      paywall_type,
      platform,
      paywall_scr_show_users,
      upg_scr_show_users,
      premium_package_click_users,
      preorder_scr_show_users,
      order_scr_show_users,
      purchased_users,
      ROUND(SAFE_DIVIDE(upg_scr_show_users, paywall_scr_show_users) * 100, 2) AS paywall_to_upg_pct,
      ROUND(SAFE_DIVIDE(premium_package_click_users, upg_scr_show_users) * 100, 2) AS upg_to_package_click_pct,
      ROUND(SAFE_DIVIDE(preorder_scr_show_users, premium_package_click_users) * 100, 2) AS package_click_to_preorder_pct,
      ROUND(SAFE_DIVIDE(order_scr_show_users, preorder_scr_show_users) * 100, 2) AS preorder_to_order_pct,
      ROUND(SAFE_DIVIDE(purchased_users, order_scr_show_users) * 100, 2) AS order_to_purchased_pct,
      ROUND(SAFE_DIVIDE(purchased_users, paywall_scr_show_users) * 100, 2) AS paywall_to_purchased_pct
    FROM grouped
    ORDER BY
      paywall_scr_show_users DESC,
      CASE row_level
        WHEN 'grand_total' THEN 0
        WHEN 'all_types_by_platform' THEN 1
        ELSE 2
      END,
      paywall_type,
      platform
    """


def build_query_parameters(start_date: date, end_date: date, window_days: int, min_anchor: int) -> list[bigquery.ScalarQueryParameter]:
    return [
        bigquery.ScalarQueryParameter("start_date", "STRING", suffix(start_date)),
        bigquery.ScalarQueryParameter("end_date", "STRING", suffix(end_date)),
        bigquery.ScalarQueryParameter("window_days", "INT64", window_days),
        bigquery.ScalarQueryParameter("window_micros", "INT64", window_days * 24 * 60 * 60 * 1_000_000),
        bigquery.ScalarQueryParameter("min_anchor", "INT64", min_anchor),
    ]


def estimate_bytes(
    client: bigquery.Client,
    sql: str,
    location: str,
    start_date: date,
    end_date: date,
    window_days: int,
    min_anchor: int,
) -> int:
    job_config = bigquery.QueryJobConfig(
        dry_run=True,
        use_query_cache=False,
        query_parameters=build_query_parameters(start_date, end_date, window_days, min_anchor),
    )
    job = client.query(sql, job_config=job_config, location=location)
    return int(job.total_bytes_processed or 0)


def shrink_range_to_budget(
    client: bigquery.Client,
    sql: str,
    location: str,
    start_date: date,
    end_date: date,
    window_days: int,
    min_anchor: int,
    max_bytes: int,
) -> tuple[date, int, bool]:
    estimate = estimate_bytes(client, sql, location, start_date, end_date, window_days, min_anchor)
    if estimate <= max_bytes:
        return start_date, estimate, False

    current_start = start_date
    while current_start < end_date:
        current_start += timedelta(days=1)
        estimate = estimate_bytes(client, sql, location, current_start, end_date, window_days, min_anchor)
        if estimate <= max_bytes:
            return current_start, estimate, True

    return current_start, estimate, True


def run_query(
    client: bigquery.Client,
    sql: str,
    dataset_ref: bigquery.DatasetReference,
    location: str,
    start_date: date,
    end_date: date,
    window_days: int,
    min_anchor: int,
    max_bytes_billed: int,
) -> tuple[list[dict[str, str]], list[str], int, int]:
    job_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        maximum_bytes_billed=max_bytes_billed,
        use_query_cache=False,
        query_parameters=build_query_parameters(start_date, end_date, window_days, min_anchor),
    )
    job = client.query(sql, job_config=job_config, location=location)
    row_iter = job.result()
    field_names = [field.name for field in row_iter.schema]
    rows = rows_to_dicts(row_iter)
    processed = int(job.total_bytes_processed or 0)
    billed = int(job.total_bytes_billed or 0)
    return rows, field_names, processed, billed


def add_bool_flags(parser: argparse.ArgumentParser) -> None:
    type_group = parser.add_mutually_exclusive_group()
    type_group.add_argument("--by-type", dest="by_type", action="store_true", default=True, help="Break out rows by normalized paywall type. Default.")
    type_group.add_argument("--no-by-type", dest="by_type", action="store_false", help="Only output ALL_TYPES rows.")

    platform_group = parser.add_mutually_exclusive_group()
    platform_group.add_argument("--by-platform", dest="by_platform", action="store_true", default=True, help="Break out rows by anchor platform. Default.")
    platform_group.add_argument("--no-by-platform", dest="by_platform", action="store_false", help="Collapse platform into ALL_PLATFORMS.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build a sequential monetization funnel from GA4 BigQuery events.")
    parser.add_argument("--start", help="Start daily table suffix, YYYYMMDD. Default: latest full table minus 13 days.")
    parser.add_argument("--end", help="End daily table suffix, YYYYMMDD. Default: latest full daily table.")
    parser.add_argument("--window-days", type=int, default=DEFAULT_WINDOW_DAYS, help=f"Sequential conversion window after PaywallScr_Show. Default: {DEFAULT_WINDOW_DAYS}.")
    parser.add_argument("--max-gb", type=float, default=DEFAULT_MAX_GB, help=f"maximum_bytes_billed guard in GiB. Default: {DEFAULT_MAX_GB:g}.")
    parser.add_argument("--dry-run", action="store_true", help="Estimate bytes and print the final SQL date range without executing.")
    parser.add_argument("--out", help="CSV output path. Relative paths resolve from repo root; absolute paths are accepted.")
    parser.add_argument("--project", default=None,
                        help="Dự án tính tiền truy vấn. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_billing_project).")
    parser.add_argument("--product", "-P", default=None,
                        help="Mã sản phẩm cần lấy nguồn GA4. Bỏ trống = sản phẩm đang focus (nhiều sản phẩm hoạt động → báo lỗi, không tự chọn).")
    # default=None chứ KHÔNG phải DEFAULT_SA: để mặc định là chuỗi thì `args.sa or ...`
    # luôn lấy nhánh đầu, và chìa riêng của sản phẩm không bao giờ được dùng tới.
    parser.add_argument("--sa", default=None,
                        help=f"Repo-relative service-account key. Mặc định: ga4_sa_key của sản phẩm, không khai thì {DEFAULT_SA}.")
    parser.add_argument("--dataset", default=None,
                        help="PROJECT.DATASET chứa data GA4. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_dataset).")
    parser.add_argument("--min-anchor", type=int, default=DEFAULT_MIN_ANCHOR, help=f"Collapse paywall types with fewer anchor users into other. Default: {DEFAULT_MIN_ANCHOR}.")
    add_bool_flags(parser)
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

    if args.window_days <= 0:
        parser.error("--window-days must be a positive integer")
    if args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")
    if args.min_anchor < 0:
        parser.error("--min-anchor must be zero or greater")

    try:
        client, dataset_ref, location = make_client(args)
        dataset = validate_dataset_name(args.dataset)
        min_table, max_table = query_table_bounds(client, dataset, location)
        if args.start:
            start_date = parse_yyyymmdd(args.start, "--start")
        else:
            start_date, _ = default_date_range(min_table, max_table)

        if args.end:
            end_date = parse_yyyymmdd(args.end, "--end")
        else:
            _, end_date = default_date_range(min_table, max_table)

        if start_date > end_date:
            raise ValueError("--start must be on or before --end")

        out_path = resolve_output_path(args.out) if args.out else None
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    sql = build_funnel_sql(dataset, by_type=args.by_type, by_platform=args.by_platform)
    max_bytes_billed = int(args.max_gb * 1024**3)
    shrink_limit_bytes = int(min(args.max_gb, AUTO_SHRINK_GB) * 1024**3)

    try:
        final_start, estimated, shrunk = shrink_range_to_budget(
            client=client,
            sql=sql,
            location=location,
            start_date=start_date,
            end_date=end_date,
            window_days=args.window_days,
            min_anchor=args.min_anchor,
            max_bytes=shrink_limit_bytes,
        )
    except Exception as exc:
        print(f"Error: dry-run estimate failed: {exc}", file=sys.stderr)
        return 1

    print(f"Available daily tables: {min_table}..{max_table}", file=sys.stderr)
    if shrunk:
        print(
            "Notice: dry-run estimate exceeded "
            f"{format_bytes(shrink_limit_bytes)}; date range shrunk "
            f"from {suffix(start_date)}..{suffix(end_date)} to {suffix(final_start)}..{suffix(end_date)}.",
            file=sys.stderr,
        )
    print(f"Date range used: {suffix(final_start)}..{suffix(end_date)}", file=sys.stderr)
    print(f"Dry-run estimated bytes: {format_bytes(estimated)}", file=sys.stderr)
    print(f"maximum_bytes_billed: {format_bytes(max_bytes_billed)}", file=sys.stderr)
    print(
        "Cohort note: type rows are anchored per user_pseudo_id + lower(type); "
        "users can appear under multiple paywall types. ALL_TYPES rows deduplicate users.",
        file=sys.stderr,
    )

    if args.dry_run:
        print("Dry run only. Query was not executed.", file=sys.stderr)
        return 0

    try:
        rows, field_names, processed, billed = run_query(
            client=client,
            sql=sql,
            dataset_ref=dataset_ref,
            location=location,
            start_date=final_start,
            end_date=end_date,
            window_days=args.window_days,
            min_anchor=args.min_anchor,
            max_bytes_billed=max_bytes_billed,
        )
    except Exception as exc:
        print(f"Error: query failed: {exc}", file=sys.stderr)
        return 1

    print(f"Bytes processed: {format_bytes(processed)}", file=sys.stderr)
    print(f"Bytes billed: {format_bytes(billed)}", file=sys.stderr)
    print(f"Rows returned: {len(rows)}", file=sys.stderr)

    if out_path:
        write_csv(out_path, rows, field_names)
        print(f"CSV written: {out_path}", file=sys.stderr)

    print_table(rows, field_names)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
