"""Hồ sơ user tự khai trong GA4 (câu trả lời onboarding, lựa chọn chủ đề, nguồn paywall…)
ghép với kết quả sau cài: mua trong N ngày, còn hoạt động D1/D7.

Vì sao có script này: persona dựng từ quảng cáo chỉ phản ánh NGƯỜI BẤM QUẢNG CÁO, không phải
người dùng thật; câu trả lời user tự chọn trong app là nguồn nhân khẩu học/khẩu vị duy nhất
nằm trong dữ liệu của chính mình. Bảng event (và tên tham số) khác nhau giữa các sản phẩm nên
KHÔNG gõ cứng ở đây — đọc khối `profile` của sản phẩm trong config/ga4_funnels.json:

    "profile": {
      "cohort_event": "first_open",              # mốc ngày 0 của mỗi user
      "purchase_events": ["<event mua>", ...],  # hành vi mua quan sát được
      "purchase_window_days": 7,
      "answers": [                              # mỗi câu hỏi = (event, tham số) → một chiều
        {"dim": "age", "event": "<event>", "param": "<tham số>"},
        {"dim": "theme", "event": "<event>", "param": "<tham số>", "multi": true}  # "a,b,c"
      ]
    }

Đầu ra (dạng dài, gộp sẵn trong SQL nên nhỏ): country · platform · dim · value · users ·
purchasers · d1_eligible · d1_retained · d7_eligible · d7_retained. Dòng `dim=_all` là toàn bộ
đoàn hệ trong kỳ — mẫu số để tính tỉ trọng và mức chênh của từng lựa chọn.

Đọc số cho đúng:
- Một user chọn nhiều giá trị (multi) được đếm ở MỖI giá trị → tổng theo value > số user.
- Chỉ user ĐÃ trả lời mới có dòng ở chiều đó: bỏ qua câu hỏi = không có dòng, không phải "0".
- Retention Dn = có bất kỳ event nào đúng ngày d0+n. Đoàn hệ chưa đủ n ngày dữ liệu thì không
  vào mẫu số (cột *_eligible).
- `country` là tên nước GA4 nguyên văn; quy về mã thị trường bằng registry.normalize_market.

    python scripts/ga4_profile_extract.py --product <MÃ> --start 20260514 --end 20260917 --dry-run
    python scripts/ga4_profile_extract.py --product <MÃ> --start 20260514 --end 20260917 \
        --out "products/<MÃ>/Raw Data/GA4/profile/ga4_profile_<MÃ>_20260514_20260917.csv"
    python scripts/ga4_profile_extract.py --selftest      # dựng SQL từ cấu hình giả, không gọi mạng
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

FUNNELS_CFG = REPO_ROOT / "config" / "ga4_funnels.json"
_IDENT = re.compile(r"^[A-Za-z0-9_]+$")


def _ident(value: str, what: str) -> str:
    """Tên event / tham số đi thẳng vào SQL → chỉ nhận ký tự an toàn."""
    if not isinstance(value, str) or not _IDENT.match(value):
        raise ValueError(f"{what} không hợp lệ cho SQL: {value!r}")
    return value


def load_profile_cfg(code: str, cfg_path: Path = FUNNELS_CFG) -> dict:
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    block = (cfg.get(code) or {}).get("profile")
    if not block:
        raise SystemExit(
            f"Sản phẩm {code} chưa khai khối `profile` trong {cfg_path.relative_to(REPO_ROOT)} — "
            "khai event/tham số câu trả lời trước (xem docstring), không đoán tên event.")
    if not block.get("answers"):
        raise SystemExit(f"Khối `profile` của {code} không có `answers` nào.")
    return block


def build_sql(profile: dict, start: str, end: str, data_end: str) -> str:
    """start/end = cửa sổ ngày 0 (YYYYMMDD); data_end = ngày cuối được đọc để đo D7/mua."""
    cohort = _ident(profile.get("cohort_event", "first_open"), "cohort_event")
    buys = [_ident(e, "purchase_events") for e in profile.get("purchase_events") or []]
    window = int(profile.get("purchase_window_days", 7))
    answer_sql = []
    for a in profile["answers"]:
        dim = _ident(a["dim"], "dim")
        ev = _ident(a["event"], "event")
        par = _ident(a["param"], "param")
        val = ("COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING), "
               "CAST(ep.value.double_value AS STRING))")
        if a.get("multi"):
            val_expr = "TRIM(v)"
            src = (f"FROM ev_params, UNNEST(event_params) ep, UNNEST(SPLIT({val}, ',')) v "
                   f"WHERE event_name = '{ev}' AND ep.key = '{par}'")
        else:
            val_expr = val
            src = f"FROM ev_params, UNNEST(event_params) ep WHERE event_name = '{ev}' AND ep.key = '{par}'"
        answer_sql.append(f"  SELECT DISTINCT user_pseudo_id, '{dim}' AS dim, {val_expr} AS value {src}")
    answer_events = sorted({_ident(a["event"], "event") for a in profile["answers"]})
    buy_clause = (f"MIN(IF(ev.event_name IN ({', '.join(repr(b) for b in buys)}), ev.d, NULL))" if buys
                  else "CAST(NULL AS DATE)")
    return f"""
WITH ev AS (
  SELECT user_pseudo_id, event_name, PARSE_DATE('%Y%m%d', event_date) AS d, geo.country AS country, platform
  FROM `events_*`
  WHERE _TABLE_SUFFIX BETWEEN '{start}' AND '{data_end}'
),
fo AS (
  SELECT user_pseudo_id, MIN(d) AS d0, ANY_VALUE(country) AS country, ANY_VALUE(platform) AS platform
  FROM ev WHERE event_name = '{cohort}' GROUP BY 1
  HAVING MIN(d) BETWEEN PARSE_DATE('%Y%m%d', '{start}') AND PARSE_DATE('%Y%m%d', '{end}')
),
act AS (
  SELECT fo.user_pseudo_id,
    LOGICAL_OR(ev.d = DATE_ADD(fo.d0, INTERVAL 1 DAY)) AS d1,
    LOGICAL_OR(ev.d = DATE_ADD(fo.d0, INTERVAL 7 DAY)) AS d7,
    {buy_clause} AS first_buy
  FROM fo JOIN ev USING (user_pseudo_id)
  GROUP BY 1
),
u AS (
  SELECT fo.*, act.d1, act.d7,
    (act.first_buy IS NOT NULL AND act.first_buy <= DATE_ADD(fo.d0, INTERVAL {window} DAY)) AS bought,
    DATE_ADD(fo.d0, INTERVAL 1 DAY) <= PARSE_DATE('%Y%m%d', '{data_end}') AS d1_ok,
    DATE_ADD(fo.d0, INTERVAL 7 DAY) <= PARSE_DATE('%Y%m%d', '{data_end}') AS d7_ok
  FROM fo JOIN act USING (user_pseudo_id)
),
ev_params AS (
  SELECT user_pseudo_id, event_name, event_params
  FROM `events_*`
  WHERE _TABLE_SUFFIX BETWEEN '{start}' AND '{data_end}'
    AND event_name IN ({', '.join(repr(e) for e in answer_events)})
),
ans AS (
{chr(10).join(('  UNION ALL' + chr(10) if i else '') + s for i, s in enumerate(answer_sql))}
),
tagged AS (
  SELECT u.*, '_all' AS dim, '_all' AS value FROM u
  UNION ALL
  SELECT u.*, ans.dim, ans.value FROM u JOIN ans USING (user_pseudo_id)
)
SELECT country, platform, dim, value,
  COUNT(DISTINCT user_pseudo_id) AS users,
  COUNT(DISTINCT IF(bought, user_pseudo_id, NULL)) AS purchasers,
  COUNT(DISTINCT IF(d1_ok, user_pseudo_id, NULL)) AS d1_eligible,
  COUNT(DISTINCT IF(d1_ok AND d1, user_pseudo_id, NULL)) AS d1_retained,
  COUNT(DISTINCT IF(d7_ok, user_pseudo_id, NULL)) AS d7_eligible,
  COUNT(DISTINCT IF(d7_ok AND d7, user_pseudo_id, NULL)) AS d7_retained
FROM tagged
WHERE value IS NOT NULL AND value != ''
GROUP BY 1, 2, 3, 4
ORDER BY dim, users DESC
""".strip()


def _selftest() -> int:
    prof = {"cohort_event": "first_open", "purchase_events": ["buy_done"], "purchase_window_days": 7,
            "answers": [{"dim": "age", "event": "q_age", "param": "age"},
                        {"dim": "theme", "event": "q_theme", "param": "themes", "multi": True}]}
    sql = build_sql(prof, "20260101", "20260131", "20260207")
    checks = [
        ("cửa sổ đọc tới data_end", "BETWEEN '20260101' AND '20260207'" in sql),
        ("mốc ngày 0 cắt theo end", "PARSE_DATE('%Y%m%d', '20260131')" in sql),
        ("multi tách dấu phẩy", "SPLIT(" in sql and "'theme' AS dim" in sql),
        ("single không tách", "'age' AS dim, COALESCE" in sql),
        ("event mua đúng tên", "'buy_done'" in sql),
        ("có dòng mẫu số _all", "'_all' AS dim" in sql),
    ]
    bad = False
    try:
        build_sql({**prof, "answers": [{"dim": "x", "event": "a;DROP", "param": "p"}]}, "20260101", "20260131", "20260207")
    except ValueError:
        checks.append(("chặn tên event không an toàn", True))
    else:
        checks.append(("chặn tên event không an toàn", False))
    try:
        from ga4_bq_query import validate_select_only
        validate_select_only(sql)
        checks.append(("qua cổng SELECT-only của ga4_bq_query", True))
    except Exception as exc:  # noqa: BLE001
        checks.append((f"qua cổng SELECT-only của ga4_bq_query ({exc})", False))
    for name, ok in checks:
        print(("  OK   " if ok else "  FAIL ") + name)
        bad |= not ok
    print("ga4_profile_extract selftest: " + ("KHÔNG ĐẠT" if bad else f"{len(checks)}/{len(checks)} đạt"))
    return 1 if bad else 0


def main() -> int:
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            if hasattr(s, "reconfigure"):
                s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--product")
    ap.add_argument("--start", help="Ngày 0 đầu tiên, YYYYMMDD")
    ap.add_argument("--end", help="Ngày 0 cuối cùng, YYYYMMDD")
    ap.add_argument("--data-end", help="Ngày cuối đọc để đo D7/mua (mặc định end + max(7, cửa sổ mua), không quá hôm qua)")
    ap.add_argument("--out", help="CSV đầu ra, trong repo (products/<MÃ>/Raw Data/GA4/profile/...)")
    ap.add_argument("--max-gb", type=float, default=60.0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--print-sql", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return _selftest()
    if not (args.start and args.end):
        ap.error("--start và --end là bắt buộc")

    from google.cloud import bigquery
    from google.oauth2 import service_account
    from ga4_bq_query import (format_bytes, parse_dataset_ref, repo_path, rows_to_dicts,
                              validate_select_only, write_csv)
    from product import focus
    from registry import bq_defaults, project_field_or_none

    code = args.product or focus()
    profile = load_profile_cfg(code)
    window = max(7, int(profile.get("purchase_window_days", 7)))
    yesterday = date.today() - timedelta(days=1)
    end_d = datetime.strptime(args.end, "%Y%m%d").date()
    data_end = args.data_end or min(end_d + timedelta(days=window), yesterday).strftime("%Y%m%d")
    sql = validate_select_only(build_sql(profile, args.start, args.end, data_end))
    if args.print_sql:
        print(sql)

    project, dataset = bq_defaults(code)
    sa = repo_path(project_field_or_none("ga4_sa_key", code) or "config/sa-bigquery.json", must_exist=True)
    creds = service_account.Credentials.from_service_account_file(str(sa))
    client = bigquery.Client(project=project, credentials=creds)
    ds_ref = parse_dataset_ref(dataset, project)
    location = client.get_dataset(ds_ref).location
    job_cfg = bigquery.QueryJobConfig(default_dataset=ds_ref, dry_run=args.dry_run,
                                      maximum_bytes_billed=int(args.max_gb * 1024 ** 3), use_query_cache=False)
    job = client.query(sql, job_config=job_cfg, location=location)
    if args.dry_run:
        print(f"[{code}] dry-run: ước tính quét {format_bytes(int(job.total_bytes_processed or 0))} "
              f"(ngày 0 {args.start}→{args.end}, đọc tới {data_end})")
        return 0
    it = job.result()
    fields = [f.name for f in it.schema]
    rows = rows_to_dicts(it)
    print(f"[{code}] quét {format_bytes(int(job.total_bytes_billed or 0))} · {len(rows)} dòng "
          f"(ngày 0 {args.start}→{args.end}, đọc tới {data_end})")
    if args.out:
        out = repo_path(args.out)
        write_csv(out, rows, fields)
        print(f"→ {out.relative_to(REPO_ROOT)}")
    else:
        print(json.dumps(rows[:20], ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
