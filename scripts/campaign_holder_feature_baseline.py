"""Aggregate GA4 feature usage baseline cho campaign-holder skill.

Query BigQuery events_* aggregate unique_users + event_count theo:
  - date (event_date YYYYMMDD)
  - market (JP/VN/ID/TW/US từ geo.country)
  - feature_group (Tra_Cuu / So_Tay / Thi_Thu_JLPT)

Output CSV: Raw Data/GA4/feature_baseline/campaign_holder_feature_baseline_{start}_{end}.csv

Usage:
  python scripts/campaign_holder_feature_baseline.py --start-date 2026-04-01 --end-date 2026-06-30 --market VN --dry-run
  python scripts/campaign_holder_feature_baseline.py --start-date 2026-04-01 --end-date 2026-06-30 --market VN --max-gb 30
  python scripts/campaign_holder_feature_baseline.py --start-date 2025-10-01 --end-date 2025-12-31 --market VN --max-gb 30
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date, datetime
from pathlib import Path

from ga4_bq_query import (
    DEFAULT_SA,
    configure_windows_utf8,
    repo_path,
)

from google.cloud import bigquery
from google.oauth2 import service_account

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402
from registry import bq_defaults  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
# Nguon GA4 theo SAN PHAM: dataset dung chung nghia la doc so cua app khac ma khong bao loi,
# va hoa don truy van ghi sai du an. Thieu khai bao -> registry bao loi ro.
GA4_BILLING_PROJECT, GA4_DATASET = bq_defaults(PROJECT)

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
OUTPUT_DIR = raw_dir(code=PROJECT) / "GA4" / "feature_baseline"

FEATURE_GROUPS: dict[str, list[str]] = {
    "Tra_Cuu": [
        "HomeScr_Search_Clicked",
        "DictScr_Query_Submit",
        "DictScr_Word_AddToNotebook_Clicked",
        "DictScr_Kanji_AddToNotebook_Clicked",
        "DictScr_Kanji_Example_Clicked",
        "DictScr_Banner_Show",
    ],
    "So_Tay": [
        "MyNoteScr_Show",
        "HomeScr_Notebook_Clicked",
        "NotebookDetailScr_Show",
        "AddToNotebookScr_Show",
        "MyNoteScr_ChoseItem_Clicked",
        "MyNoteScr_Review_Clicked",
    ],
    "Thi_Thu_JLPT": [
        "HomeScr_Exam_Clicked",
        "HomeScr_ExamTab_Clicked",
        "Home_ExamTab_Clicked",
        "MockTestScr_Answer_Clicked",
        "jlpt_test",
        "check_click_jlpttest",
    ],
}

MARKET_COUNTRY: dict[str, str] = {
    "JP": "Japan",
    "VN": "Vietnam",
    "ID": "Indonesia",
    "TW": "Taiwan",
    "US": "United States",
}


def parse_date(text: str) -> date:
    return datetime.strptime(text, "%Y-%m-%d").date()


def build_query(start: date, end: date, market: str | None) -> str:
    all_events = sorted({ev for group in FEATURE_GROUPS.values() for ev in group})
    event_list_sql = ",\n      ".join(f"'{ev}'" for ev in all_events)

    case_lines = []
    for group_name, events in FEATURE_GROUPS.items():
        events_in = ",".join(f"'{e}'" for e in events)
        case_lines.append(f"      WHEN event_name IN ({events_in}) THEN '{group_name}'")
    case_when_sql = "\n".join(case_lines)

    market_filter_sql = ""
    if market:
        country = MARKET_COUNTRY.get(market.upper())
        if not country:
            raise ValueError(f"Unknown market: {market}. Choices: {list(MARKET_COUNTRY.keys())}")
        market_filter_sql = f"\n    AND geo.country = '{country}'"

    return f"""
SELECT
  event_date,
  geo.country AS country,
  CASE
{case_when_sql}
    ELSE 'OTHER'
  END AS feature_group,
  COUNT(DISTINCT user_pseudo_id) AS unique_users,
  COUNT(*) AS event_count
FROM `{GA4_DATASET}.events_*`
WHERE _TABLE_SUFFIX BETWEEN '{start.strftime('%Y%m%d')}' AND '{end.strftime('%Y%m%d')}'
  AND event_name IN (
      {event_list_sql}
  ){market_filter_sql}
GROUP BY event_date, country, feature_group
ORDER BY event_date, country, feature_group
""".strip()


def bq_client(sa_path: Path) -> bigquery.Client:
    creds = service_account.Credentials.from_service_account_file(str(sa_path))
    return bigquery.Client(project=GA4_BILLING_PROJECT, credentials=creds)


def bytes_to_gb(bytes_val: int) -> float:
    return bytes_val / (1024**3)


def format_bytes(bytes_val: int) -> str:
    gb = bytes_to_gb(bytes_val)
    if gb >= 1:
        return f"{gb:.2f} GB"
    mb = bytes_val / (1024**2)
    if mb >= 1:
        return f"{mb:.2f} MB"
    return f"{bytes_val} B"


def estimate_cost_usd(bytes_processed: int) -> float:
    """BigQuery pricing: $6.25 per TiB on-demand (Sep 2023+)."""
    tib = bytes_processed / (1024**4)
    return tib * 6.25


def main() -> int:
    configure_windows_utf8()

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--start-date", required=True, help="YYYY-MM-DD")
    parser.add_argument("--end-date", required=True, help="YYYY-MM-DD")
    parser.add_argument(
        "--market",
        default=None,
        help=f"Optional market filter. Choices: {','.join(MARKET_COUNTRY.keys())}",
    )
    parser.add_argument("--sa", default=DEFAULT_SA)
    parser.add_argument("--out", default=None, help="Output CSV path (repo-relative). Auto if omitted.")
    parser.add_argument("--dry-run", action="store_true", help="Print query + BQ dry-run bytes estimate, do not execute.")
    parser.add_argument("--max-gb", type=float, default=50.0, help="Abort if dry-run bytes exceed this. Default 50.")
    args = parser.parse_args()

    start = parse_date(args.start_date)
    end = parse_date(args.end_date)
    if end < start:
        raise SystemExit("--end-date must be >= --start-date")

    sql = build_query(start, end, args.market)

    sa_path = repo_path(args.sa, must_exist=True)
    client = bq_client(sa_path)

    job_config = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)
    dry_job = client.query(sql, job_config=job_config)
    bytes_processed = dry_job.total_bytes_processed
    gb = bytes_to_gb(bytes_processed)
    cost_usd = estimate_cost_usd(bytes_processed)

    print(f"Query dry-run:")
    print(f"  Period: {start} → {end}")
    print(f"  Market filter: {args.market or 'all-market'}")
    print(f"  Feature groups: {list(FEATURE_GROUPS.keys())}")
    print(f"  Bytes processed (estimate): {format_bytes(bytes_processed)} ({gb:.3f} GB)")
    print(f"  Cost estimate: ${cost_usd:.4f} USD (${cost_usd * 26000:.0f} VND @ 26k/USD)")
    print(f"  Max-gb guard: {args.max_gb} GB")

    if args.dry_run:
        print(f"\nDry-run only. No real query executed. No output written.")
        return 0

    if gb > args.max_gb:
        print(f"\n[ABORT] Dry-run bytes ({gb:.2f} GB) exceeds --max-gb ({args.max_gb}). Re-run with higher --max-gb if intended.", file=sys.stderr)
        return 2

    print(f"\nRunning real query (billed)...")
    job_config = bigquery.QueryJobConfig(dry_run=False, use_query_cache=True)
    job = client.query(sql, job_config=job_config)
    rows = list(job.result())
    actual_bytes = job.total_bytes_billed or job.total_bytes_processed
    print(f"  Actual bytes billed: {format_bytes(actual_bytes)}")
    print(f"  Rows returned: {len(rows)}")

    out_path_rel = args.out
    if not out_path_rel:
        market_slug = (args.market or "all").upper()
        out_path_rel = str(OUTPUT_DIR / f"campaign_holder_feature_baseline_{market_slug}_{start.strftime('%Y%m%d')}_{end.strftime('%Y%m%d')}.csv")
    out_path = repo_path(out_path_rel)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["event_date", "country", "feature_group", "unique_users", "event_count"])
        for row in rows:
            writer.writerow([row.event_date, row.country, row.feature_group, row.unique_users, row.event_count])
    print(f"  Wrote: {out_path.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
