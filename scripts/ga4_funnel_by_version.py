#!/usr/bin/env python3
"""Phễu GA4 tách theo PHIÊN BẢN APP — để biết một điểm rơi có tập trung ở một bản app (hay loại máy, hay ngày cài) không.

Cùng định nghĩa phễu với `ga4_extract_funnels.py` (bước + cửa sổ ngày đọc từ `config/ga4_funnels.json` của sản phẩm,
mỗi người neo ở lần đầu thấy bước 1 trong kỳ, các bước sau phải theo đúng thứ tự trong `window_days`), nhưng đọc
thẳng BigQuery để có thêm cột `app_info.version` mà bộ đệm slim không lưu. Mỗi dòng ra:
market × platform × app_version × loại máy × ngày neo (× các chiều phụ của phễu như type/paywall_source) + số người từng bước.

Chạy qua `ga4_bq_query.py` nên có đủ cổng chi phí (`--dry-run` miễn phí, `--max-gb` trần byte) và giải nguồn GA4 theo sản phẩm.

Ví dụ:
  python scripts/ga4_funnel_by_version.py --product <MÃ> --funnel activation_onboarding --since 20261004 --until 20261017 \
      --market taiwan --platform android --dry-run
  python scripts/ga4_funnel_by_version.py --product <MÃ> --funnel monetization_feature --since 20261011 --until 20261017 \
      --market japan --platform ios --max-gb 20 --out "products/<MÃ>/Raw Data/GA4/adhoc/funnel_by_version_x.csv"
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import product  # noqa: E402

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

PARAM_DIMS_SKIP = {"market", "platform"}


def _lit(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9_ .\-]+", value):
        raise SystemExit(f"Giá trị không hợp lệ cho câu lọc: {value!r}")
    return "'" + value.replace("'", "") + "'"


def _alias(event_name: str) -> str:
    return "u__" + re.sub(r"[^A-Za-z0-9]+", "_", event_name)


def build_sql(funnel: dict, since: str, until: str, markets: list[str], platforms: list[str], extra_dims: list[str] | None = None, bin_days: int = 0) -> str:
    steps = [s["event_name"] for s in funnel["steps"]]
    window_us = int(funnel["window_days"]) * 86_400 * 1_000_000
    dims = [d for d in funnel.get("breakdowns", []) if d not in PARAM_DIMS_SKIP]
    dims += [d for d in (extra_dims or []) if d not in dims]  # chiều phụ thêm từ dòng lệnh (tham số của event neo)
    last_day = (datetime.strptime(until, "%Y%m%d") + timedelta(days=int(funnel["window_days"]))).strftime("%Y%m%d")
    dim_cols = "".join(
        f",\n    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING), CAST(value.double_value AS STRING)) "
        f"FROM UNNEST(event_params) WHERE key = {_lit(d)}) AS p_{d}"
        for d in dims
    )
    where_extra = ""
    if markets:
        where_extra += f"\n    AND LOWER(geo.country) IN ({', '.join(_lit(m.lower()) for m in markets)})"
    if platforms:
        where_extra += f"\n    AND LOWER(platform) IN ({', '.join(_lit(p.lower()) for p in platforms)})"
    in_events = ", ".join(_lit(s) for s in steps)
    if bin_days:  # mỗi người được neo MỖI khung bin_days ngày (khớp với chạy riêng từng tuần), không chỉ lần đầu cả kỳ
        dims_sql_bin = f"DIV(DATE_DIFF(d, PARSE_DATE('%Y%m%d', {_lit(since)}), DAY), {int(bin_days)})"
    dim_group = "".join(f", p_{d}" for d in dims) + (", bin" if bin_days else "")
    dim_key = "".join(f", '|', IFNULL(p_{d}, '')" for d in dims) + (", '|', CAST(bin AS STRING)" if bin_days else "")

    parts = [
        "WITH ev AS (",
        "  SELECT user_pseudo_id, event_name, event_timestamp,",
        "    PARSE_DATE('%Y%m%d', event_date) AS d,",
        "    LOWER(geo.country) AS market, LOWER(platform) AS platform,",
        "    IFNULL(app_info.version, '(không có)') AS app_version,",
        "    IFNULL(device.category, '') AS device_category" + dim_cols,
        "  FROM `events_*`",
        f"  WHERE _TABLE_SUFFIX BETWEEN {_lit(since)} AND {_lit(last_day)}",
        f"    AND event_name IN ({in_events}){where_extra}",
        "),",
        "ev2 AS (SELECT *" + (f", {dims_sql_bin} AS bin" if bin_days else "") + " FROM ev),",
        "a AS (",
        f"  SELECT user_pseudo_id, market, platform{dim_group},",
        "    ARRAY_AGG(STRUCT(app_version, device_category, event_timestamp AS ts, d) ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS x,",
        f"    CONCAT(user_pseudo_id, '|', market, '|', platform{dim_key}) AS k",
        "  FROM ev2",
        f"  WHERE event_name = {_lit(steps[0])} AND d BETWEEN PARSE_DATE('%Y%m%d', {_lit(since)}) AND PARSE_DATE('%Y%m%d', {_lit(until)})",
        f"  GROUP BY user_pseudo_id, market, platform{dim_group}",
        ")",
    ]
    prev_ts = "a.x.ts"
    prev_cte = None
    for i, step in enumerate(steps[1:], start=2):
        src_prev = f"JOIN t{i-1} p ON p.k = a.k" if prev_cte else ""
        low = prev_ts if not prev_cte else "p.ts"
        parts[-1] = parts[-1] + ","
        parts += [
            f"t{i} AS (",
            "  SELECT a.k, MIN(e.event_timestamp) AS ts",
            "  FROM a",
            f"  {src_prev}",
            "  JOIN ev e ON e.user_pseudo_id = a.user_pseudo_id AND e.market = a.market AND e.platform = a.platform",
            f"    AND e.event_name = {_lit(step)}",
            f"    AND e.event_timestamp BETWEEN {low} AND a.x.ts + {window_us}",
            "  GROUP BY a.k",
            ")",
        ]
        prev_cte = f"t{i}"
    select = [
        "SELECT a.market, a.platform, a.x.app_version AS app_version, a.x.device_category AS device_category,",
        "  a.x.d AS anchor_date" + "".join(f", a.p_{d}" for d in dims) + (", a.bin AS week_bin" if bin_days else "") + ",",
        f"  COUNT(*) AS {_alias(steps[0])}",
    ]
    for i, step in enumerate(steps[1:], start=2):
        select[-1] += ","
        select.append(f"  COUNTIF(t{i}.ts IS NOT NULL) AS {_alias(step)}")
    froms = ["FROM a"] + [f"LEFT JOIN t{i} ON t{i}.k = a.k" for i in range(2, len(steps) + 1)]
    group_n = 5 + len(dims) + (1 if bin_days else 0)
    tail = [f"GROUP BY {', '.join(str(n) for n in range(1, group_n + 1))}", f"ORDER BY {', '.join(str(n) for n in range(1, group_n + 1))}"]
    return "\n".join(parts + select + froms + tail)


def main() -> int:
    ap = argparse.ArgumentParser(description="Phễu GA4 theo phiên bản app (đọc BigQuery qua ga4_bq_query.py, có cổng chi phí).")
    product.add_product_args(ap)
    ap.add_argument("--funnel", required=True, help="id phễu trong config/ga4_funnels.json của sản phẩm")
    ap.add_argument("--since", required=True, help="Ngày neo đầu YYYYMMDD")
    ap.add_argument("--until", required=True, help="Ngày neo cuối YYYYMMDD")
    ap.add_argument("--market", default="", help="Lọc market (tên quốc gia GA4, chữ thường), cách nhau dấu phẩy")
    ap.add_argument("--platform", default="", help="Lọc platform (ios,android), cách nhau dấu phẩy")
    ap.add_argument("--param", default="", help="Thêm chiều phụ = tham số của event NEO (vd previous_first_open_count), cách nhau dấu phẩy")
    ap.add_argument("--bin-days", type=int, default=0, help="Neo mỗi người MỖI khung N ngày tính từ --since (vd 7 = từng tuần), cột week_bin = 0,1,…")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-gb", type=float, default=10.0)
    ap.add_argument("--max-rows", type=int, default=20000)
    ap.add_argument("--out", help="CSV đầu ra (đường dẫn tương đối repo)")
    ap.add_argument("--print-sql", action="store_true", help="Chỉ in SQL rồi thoát")
    ap.add_argument("--project", default=None)
    ap.add_argument("--sa", default=None)
    args = ap.parse_args()

    code = product.codes(args.product)[0] if args.product else product.focus()
    block = product.product_config("ga4_funnels.json", code) or {}
    funnel = next((f for f in block.get("funnels", []) if f.get("id") == args.funnel and f.get("enabled")), None)
    if funnel is None:
        raise SystemExit(f"Phễu `{args.funnel}` chưa khai hoặc đang tắt cho {code} trong config/ga4_funnels.json.")
    markets = [m.strip() for m in args.market.split(",") if m.strip()]
    platforms = [p.strip() for p in args.platform.split(",") if p.strip()]
    sql = build_sql(funnel, args.since, args.until, markets, platforms, [x.strip() for x in args.param.split(",") if x.strip()], args.bin_days)
    if args.print_sql:
        print(sql)
        return 0

    cmd = [sys.executable, str(ROOT / "scripts" / "ga4_bq_query.py"), "--product", code, "--sql", sql,
           "--format", "csv", "--max-rows", str(args.max_rows), "--max-gb", str(args.max_gb)]
    if args.dry_run:
        cmd.append("--dry-run")
    if args.out:
        cmd += ["--out", args.out]
    if args.project:
        cmd += ["--project", args.project]
    if args.sa:
        cmd += ["--sa", args.sa]
    return subprocess.run(cmd, cwd=ROOT).returncode


if __name__ == "__main__":
    raise SystemExit(main())
