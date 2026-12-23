#!/usr/bin/env python3
"""PFM daily metrics (D1/D3/D7 retention, New User, DAU, Event/User) from GA4 BigQuery.

Công thức đã xác minh khớp CHÍNH XÁC với Báo cáo ngày (sheet AnhBTN) cho 29/09-04/10/2026:
- Dn của ngày T = retained(cohort first_open ngày T-n, có user_engagement ngày T) / cohort_size(T-n).
  Scope App = platform IN ('ANDROID','IOS'). Đây là retention ĐO TRÊN NGÀY T (không phải forward-cohort).
- New User ngày T = cohort_size của chính T (số user first_open trong ngày T, scope App).
- DAU ngày T = distinct user_pseudo_id có event user_engagement ngày T, scope App.
- Event/User ngày T = tổng SỐ DÒNG mọi event_name ngày T (scope App) / DAU ngày T.
- "Time on site" KHÔNG lấy ở đây — lấy từ Power BI productPerf CSV cột `Duration/AU` dòng (Market=Total, Platform=App),
  đã xác minh khớp sheet, rẻ hơn nhiều so với tính lại từ event_params GA4 (chênh ~10% nếu tự tính bằng engagement_time_msec).

Chi phí đo thực tế (sản phẩm MA, 6 ngày + 7 ngày lookback cho D7): retention ~6 GiB, events-per-user ~2 GiB — tổng dưới $0.10.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def daterange_str(d: dt.date) -> str:
    return d.strftime("%Y%m%d")


def build_retention_sql(start: dt.date, end: dt.date) -> str:
    lookback_start = start - dt.timedelta(days=30)
    suf_start, suf_end = daterange_str(lookback_start), daterange_str(end)
    return f"""
WITH first_opens AS (
  SELECT user_pseudo_id, PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS cohort_date
  FROM `{{dataset}}.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '{suf_start}' AND '{suf_end}'
    AND event_name = 'first_open'
    AND platform IN ('ANDROID','IOS')
  GROUP BY user_pseudo_id, cohort_date
),
engaged AS (
  SELECT DISTINCT user_pseudo_id, PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS active_date
  FROM `{{dataset}}.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '{suf_start}' AND '{suf_end}'
    AND event_name = 'user_engagement'
    AND platform IN ('ANDROID','IOS')
),
new_user AS (
  SELECT cohort_date AS active_date, COUNT(DISTINCT user_pseudo_id) AS new_users
  FROM first_opens
  WHERE cohort_date BETWEEN '{start.isoformat()}' AND '{end.isoformat()}'
  GROUP BY cohort_date
),
retention AS (
  SELECT
    DATE_ADD(f.cohort_date, INTERVAL n DAY) AS active_date,
    n AS day_offset,
    COUNT(DISTINCT f.user_pseudo_id) AS cohort_size,
    COUNT(DISTINCT e.user_pseudo_id) AS retained
  FROM first_opens f
  CROSS JOIN UNNEST([1,3,7,30]) AS n
  LEFT JOIN engaged e
    ON e.user_pseudo_id = f.user_pseudo_id
    AND e.active_date = DATE_ADD(f.cohort_date, INTERVAL n DAY)
  WHERE DATE_ADD(f.cohort_date, INTERVAL n DAY) BETWEEN '{start.isoformat()}' AND '{end.isoformat()}'
  GROUP BY active_date, n
)
SELECT
  r.active_date,
  MAX(IF(r.day_offset=1, SAFE_DIVIDE(r.retained, r.cohort_size), NULL)) AS d1_rate,
  MAX(IF(r.day_offset=3, SAFE_DIVIDE(r.retained, r.cohort_size), NULL)) AS d3_rate,
  MAX(IF(r.day_offset=7, SAFE_DIVIDE(r.retained, r.cohort_size), NULL)) AS d7_rate,
  MAX(IF(r.day_offset=30, SAFE_DIVIDE(r.retained, r.cohort_size), NULL)) AS d30_rate,
  ANY_VALUE(nu.new_users) AS new_users
FROM retention r
LEFT JOIN new_user nu ON nu.active_date = r.active_date
GROUP BY r.active_date
ORDER BY r.active_date
"""


def build_events_sql(start: dt.date, end: dt.date) -> str:
    suf_start, suf_end = daterange_str(start), daterange_str(end)
    return f"""
SELECT
  PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS active_date,
  COUNT(DISTINCT IF(event_name='user_engagement', user_pseudo_id, NULL)) AS dau,
  COUNT(*) AS total_events
FROM `{{dataset}}.events_*`
WHERE _TABLE_SUFFIX BETWEEN '{suf_start}' AND '{suf_end}'
  AND platform IN ('ANDROID','IOS')
GROUP BY active_date
ORDER BY active_date
"""


def run_query(sql_template: str, dataset: str, product: str, max_gb: float, dry_run: bool, label: str) -> list[dict]:
    sql = sql_template.replace("{dataset}", dataset)
    sql_path = ROOT / "scripts" / "sql" / f"_autogen_pfm_{label}.sql"
    sql_path.write_text(sql, encoding="utf-8")
    rel = sql_path.relative_to(ROOT).as_posix()
    cmd = [sys.executable, "scripts/ga4_bq_query.py", "--product", product,
           "--sql-file", rel, "--max-gb", str(max_gb), "--max-rows", "400", "--format", "csv"]
    if dry_run:
        cmd.append("--dry-run")
    else:
        out_path = ROOT / "scripts" / "sql" / f"_autogen_pfm_{label}_result.csv"
        cmd += ["--out", out_path.relative_to(ROOT).as_posix()]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if proc.stdout:
        print(proc.stdout)
    if proc.stderr:
        print(proc.stderr, file=sys.stderr)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
    if dry_run:
        return []
    out_path = ROOT / "scripts" / "sql" / f"_autogen_pfm_{label}_result.csv"
    with open(out_path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--product", required=True)
    ap.add_argument("--start-date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--end-date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-gb", type=float, default=10.0)
    ap.add_argument("--out", help="Repo-relative CSV output path")
    args = ap.parse_args()

    sys.path.insert(0, str(ROOT / "scripts"))
    from registry import bq_defaults  # type: ignore

    _billing_project, dataset = bq_defaults(args.product)

    start = dt.date.fromisoformat(args.start_date)
    end = dt.date.fromisoformat(args.end_date)

    ret_sql = build_retention_sql(start, end)
    ev_sql = build_events_sql(start, end)

    if args.dry_run:
        run_query(ret_sql, dataset, args.product, args.max_gb, True, "retention")
        run_query(ev_sql, dataset, args.product, args.max_gb, True, "events")
        return 0

    ret_rows = run_query(ret_sql, dataset, args.product, args.max_gb, False, "retention")
    ev_rows = run_query(ev_sql, dataset, args.product, args.max_gb, False, "events")

    ev_by_date = {r["active_date"]: r for r in ev_rows}
    merged = []
    for r in ret_rows:
        d = r["active_date"]
        ev = ev_by_date.get(d, {})
        dau = float(ev.get("dau") or 0)
        total_events = float(ev.get("total_events") or 0)
        merged.append({
            "date": d,
            "d1_pct": round(float(r["d1_rate"] or 0) * 100, 2),
            "d3_pct": round(float(r["d3_rate"] or 0) * 100, 2),
            "d7_pct": round(float(r["d7_rate"] or 0) * 100, 2),
            "d30_pct": round(float(r["d30_rate"] or 0) * 100, 2) if r.get("d30_rate") else "",
            "new_user": int(float(r["new_users"] or 0)),
            "dau": int(dau),
            "event_per_user": round(total_events / dau, 1) if dau else 0,
        })

    out_path = ROOT / (args.out or f"products/{args.product}/Raw Data/GA4/pfm_daily/pfm_daily_{args.product}_{args.start_date}_{args.end_date}.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", "d1_pct", "d3_pct", "d7_pct", "d30_pct", "new_user", "dau", "event_per_user"])
        w.writeheader()
        w.writerows(merged)
    print(f"Wrote {len(merged)} rows to {out_path.relative_to(ROOT)}")
    for row in merged:
        print(row)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
