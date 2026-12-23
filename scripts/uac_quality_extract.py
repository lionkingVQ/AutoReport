#!/usr/bin/env python3
"""Kéo bảng chất lượng user theo camp UAC từ GA4/BigQuery (R1, R3, R7, onboarding, bounce, event D0, phiên D0,
app_remove D0). Chủ: quality. Hợp đồng: contract.md §4.17 + §3.7 (cột = uac_autopilot.types.QUALITY_COLUMNS).

    python scripts/uac_quality_extract.py --product <MÃ> --week YYYY-MM-DD --dry-run      # nhịp chuẩn: 1 tuần T2–CN
    python scripts/uac_quality_extract.py --product <MÃ> --week YYYY-MM-DD
    python scripts/uac_quality_extract.py --product <MÃ> --start YYYY-MM-DD --end YYYY-MM-DD --max-gb <N>  # ad-hoc
    python scripts/uac_quality_extract.py --selftest

NHỊP TUẦN (LuongTD chốt 07/11/2026 — kiểm chất lượng user 1 lần/tuần để bớt quét BigQuery): `--week <T2>` = cohort
T2…CN của đúng một tuần, bảng event tới CN + 3 (R1, R3 chín; R7 KHÔNG trích — ô TRỐNG, gộp file giữ R7 đã có từ
lượt bù/ad-hoc). Ngày không phải thứ Hai → lỗi; chạy thật khi bảng CN + 3 chưa chắc về (trước 13:30 ngày CN + 4) →
lỗi (R3 cohort CN sẽ trống), chỉ --dry-run được. `--end` (do bq_extract.py truyền theo --period) nếu có phải đúng CN của tuần đó.
`--start/--end` giữ cho bù/ad-hoc (bảng event tới min(end + 7, bảng chắc chắn đã về)).

Khuôn chạy giống scripts/pfm_daily_ga4.py: SQL tự sinh ở scripts/sql/_autogen_uac_quality_<MÃ>.sql (xoá sau lượt),
chạy qua scripts/ga4_bq_query.py --product <MÃ> --max-gb <MAX_GB> (entry `uac_quality` trong
config/bq_query_registry.json, max_gb = MAX_GB, supports_dry_run). Dataset qua registry.bq_defaults(code) — thiếu khai báo → báo lỗi, KHÔNG mượn
dataset sản phẩm khác. Ra: product.raw_dir("GA4", "uac_quality", code=code) /
f"{code}_uac_quality_<start>_<end>.csv" — GỘP theo khoá (cohort_date, nhóm, camp, ad group, nước, nền tảng, bản app),
dòng trích sau thắng (bảng GA4 có thể hết hạn nên tích luỹ local).

Định nghĩa:
- Cohort = user có `first_open` trong [start, end] (lần đầu tiên), nền tảng ANDROID/IOS.
- Nhóm `uac` = first_open có `session_traffic_source_last_click.google_ads_campaign.campaign_id` (kèm
  `ad_group_name`); nhóm `organic_play` = nguồn first-touch khớp `organic_reference_only.match` của
  config/user_quality_scorecard.json (chưa khai → quy ước GA4 chung `google-play` / `organic`).
- Ngày hoạt động: config/ga4_event_classes.json `_default` (event không nằm trong `passive_events_exact` và không
  bắt đầu bằng `passive_events_prefix`). Cột `active_rule` = 8 ký tự đầu sha256 của định nghĩa.
- r1/r3/r7_users = user có event chủ động đúng ngày cohort+1/+3/+7; ô TRỐNG khi ngày đó chưa có bảng (chưa chín).
- onboarding_users = user có `validity_funnel.completion_event` (user_quality_scorecard.json của sản phẩm) trong D0;
  sản phẩm chưa khai → ô TRỐNG (không đo), không phải 0.
- bounce_users = user không có event chủ động nào ngoài `first_open` trong D0 · app_remove_d0_users = có
  `app_remove` trong D0 · trung vị D0: số event chủ động (trừ first_open), engagement_time_msec, số `session_start`.
- Mọi cột đếm NGƯỜI (cộng được qua ngày/tuần); không xuất tỉ lệ.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional, Sequence

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

REGISTRY_ID = "uac_quality"
MAX_GB = 35          # = max_gb của entry `uac_quality` (một lượt tuần, xem _note_cost của entry)
WEEK_EVENT_LAG_DAYS = 3   # nhịp tuần: bảng event tới CN + 3 → R1, R3 của cả tuần chín; R7 để trống
MAX_ROWS = 1_000_000
MAX_COHORT_DAYS = 31
EVENT_CLASSES_FILE = "ga4_event_classes.json"
UQS_FILE = "user_quality_scorecard.json"
DEFAULT_ORGANIC_MATCH = ("google-play", "organic")   # quy ước nguồn GA4 chung của Google Play organic
# Bảng GA4 ngày D-1 về khoảng 13:15 (plan §9): trước mốc này lượt trích chỉ coi bảng tới D-2 là có — wildcard
# `events_*` thiếu bảng KHÔNG báo lỗi, nên cột rN của cohort cần bảng chưa về sẽ ra 0 thay vì NULL.
GA4_D1_READY_HHMM = (13, 30)


def default_event_end(end: date, now: Optional[datetime] = None) -> date:
    """Ngày bảng event cuối mặc định = min(end + 7, bảng mới nhất chắc chắn đã về): hôm qua nếu giờ máy (runner đặt
    theo global.schedule_tz) ≥ 13:30, ngược lại hôm kia."""
    now = now or datetime.now()
    lag = 1 if (now.hour, now.minute) >= GA4_D1_READY_HHMM else 2
    return min(end + timedelta(days=7), now.date() - timedelta(days=lag))


def week_window(monday: date, now: Optional[datetime] = None) -> tuple[date, date, date]:
    """(T2, CN, bảng event cuối) của lượt tuần. Bảng event = min(CN + 3, bảng chắc chắn đã về) — chạy sớm thì cột
    rN chưa chín để TRỐNG (không ra 0). Không phải thứ Hai → ExtractError."""
    if monday.weekday() != 0:
        raise ExtractError(f"--week {monday.isoformat()} không phải thứ Hai — nhịp tuần là cohort T2…CN.")
    sunday = monday + timedelta(days=6)
    return monday, sunday, min(sunday + timedelta(days=WEEK_EVENT_LAG_DAYS), default_event_end(sunday, now))


QUALITY_FAMILY = ("GA4", "uac_quality")
KEY_COLS = ("cohort_date", "traffic_group", "campaign_id", "ad_group", "country", "platform", "app_version")
_DATASET_RE = re.compile(r"^[A-Za-z0-9_\-]+\.[A-Za-z0-9_]+$")
_RULE_RE = re.compile(r"^[0-9a-f]{8}$")
_EVENT_RE = re.compile(r"^[A-Za-z0-9_\-. ]{1,100}$")
_EST_RE = re.compile(r"Estimated bytes processed:\s*([\d,]+)\s*bytes")
_TRUNC_TOKEN = "CẮT CỤT"


class ExtractError(RuntimeError):
    """Lỗi khai báo / chạy — thông điệp tiếng Việt, in ra cho người."""


def _columns() -> tuple[str, ...]:
    from uac_autopilot import types as T  # noqa: WPS433 — chỉ đọc hằng số cột dùng chung
    return tuple(T.QUALITY_COLUMNS)


def _repo_root() -> Path:
    import registry  # noqa: WPS433
    return registry.repo_root()


# ============================================================================ định nghĩa
def active_rule() -> tuple[list[str], list[str], str]:
    """(passive_events_exact, passive_events_prefix, mã 8 ký tự) từ config/ga4_event_classes.json `_default`."""
    path = _repo_root() / "config" / EVENT_CLASSES_FILE
    if not path.exists():
        raise ExtractError(f"Không thấy config/{EVENT_CLASSES_FILE} — thiếu định nghĩa ngày hoạt động.")
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    d = raw.get("_default") or {}
    exact = sorted({str(x) for x in (d.get("passive_events_exact") or []) if str(x).strip()})
    prefix = sorted({str(x) for x in (d.get("passive_events_prefix") or []) if str(x).strip()})
    if not exact and not prefix:
        raise ExtractError(f"config/{EVENT_CLASSES_FILE} `_default` không có event thụ động nào — định nghĩa "
                           "'mọi event' từng thổi D1 lên gấp 5 lần, không chạy.")
    canon = json.dumps({"exact": exact, "prefix": prefix, "rule": str(d.get("active_day_rule") or "")},
                       sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return exact, prefix, hashlib.sha256(canon.encode("utf-8")).hexdigest()[:8]


def product_settings(code: str) -> dict[str, Any]:
    """Tham số riêng sản phẩm từ config/user_quality_scorecard.json (qua product.product_config — không mượn khối
    sản phẩm khác). Thiếu khối → onboarding không đo, organic theo quy ước chung."""
    out: dict[str, Any] = {"onboarding_event": None, "organic_source": DEFAULT_ORGANIC_MATCH[0],
                           "organic_medium": DEFAULT_ORGANIC_MATCH[1], "declared": False}
    try:
        import product  # noqa: WPS433
        cfg = product.product_config(UQS_FILE, code)
    except Exception:  # noqa: BLE001 — sản phẩm chưa khai khối UQS
        return out
    out["declared"] = bool(cfg)
    ev = ((cfg.get("validity_funnel") or {}).get("completion_event") or "").strip()
    out["onboarding_event"] = ev or None
    match = ((cfg.get("organic_reference_only") or {}).get("match") or {})
    if match.get("source"):
        out["organic_source"] = str(match["source"]).strip().lower()
    if match.get("medium"):
        out["organic_medium"] = str(match["medium"]).strip().lower()
    return out


def _lit(s: str) -> str:
    """Chuỗi SQL đã thoát (chỉ nhận tên event/nguồn hợp lệ)."""
    if not _EVENT_RE.match(str(s)):
        raise ExtractError(f"Giá trị không hợp lệ để đưa vào SQL: {s!r}")
    return "'" + str(s).replace("\\", "\\\\").replace("'", "\\'") + "'"


def _active_cond(col: str, passive_exact: Sequence[str], passive_prefix: Sequence[str]) -> str:
    parts = []
    if passive_exact:
        parts.append(f"{col} NOT IN ({', '.join(_lit(x) for x in passive_exact)})")
    for p in passive_prefix:
        parts.append(f"NOT STARTS_WITH({col}, {_lit(p)})")
    return " AND ".join(parts) if parts else "TRUE"


def build_sql(dataset: str, start: date, end: date, *, passive_exact: Sequence[str], passive_prefix: Sequence[str],
              rule_id: str, event_end: Optional[date] = None, onboarding_event: Optional[str] = None,
              organic_source: str = DEFAULT_ORGANIC_MATCH[0], organic_medium: str = DEFAULT_ORGANIC_MATCH[1],
              with_engagement: bool = True, with_r7: bool = True) -> str:
    """SQL cohort theo ngày first_open × nhóm traffic × campaign_id × ad_group × country × platform × app_version.
    Đếm NGƯỜI (r1_users, r3_users …), trung vị D0 — không tỉ lệ (tỉ lệ không cộng được).

    `event_end` = ngày bảng event cuối được quét (mặc định end + 7); cột rN để trống khi cohort + N > event_end.
    `with_r7=False` (nhịp tuần): cột r7_users luôn TRỐNG — R7 chỉ để báo cáo, không trích ở lượt tuần."""
    if not _DATASET_RE.match(str(dataset or "")):
        raise ExtractError(f"Dataset GA4 không hợp lệ: {dataset!r} (cần PROJECT.DATASET).")
    if not _RULE_RE.match(str(rule_id or "")):
        raise ExtractError(f"Mã active_rule không hợp lệ: {rule_id!r}")
    if end < start:
        raise ExtractError("--end trước --start.")
    ev_end = event_end or (end + timedelta(days=7))
    if ev_end < end:
        ev_end = end
    s0, s1, e1 = start.strftime("%Y%m%d"), end.strftime("%Y%m%d"), ev_end.strftime("%Y%m%d")
    active = _active_cond("e.event_name", passive_exact, passive_prefix)
    if onboarding_event:
        onb_flag = f"LOGICAL_OR(ev.d = 0 AND ev.event_name = {_lit(onboarding_event)})"
        onb_select = "COUNTIF(IFNULL(onb, FALSE))"
    else:
        onb_flag = "CAST(NULL AS BOOL)"
        onb_select = "CAST(NULL AS INT64)"
    ev_end_lit = ev_end.isoformat()
    # Bảng NGÀY tường minh cho các cột nặng (first_open + event_params): BigQuery gộp mọi tham chiếu tới cùng một
    # bảng wildcard thành một lượt quét, nên cột nặng bị tính trên CẢ cửa sổ event (đo 1 ngày cohort: 15,9 GiB).
    days = [start + timedelta(days=i) for i in range((end - start).days + 1)]
    if len(days) > MAX_COHORT_DAYS:
        raise ExtractError(f"Cửa sổ cohort {len(days)} ngày > {MAX_COHORT_DAYS} — chia nhỏ lượt trích.")
    fo_scan = "\n  UNION ALL\n".join(
        f"""  SELECT
    user_pseudo_id,
    DATE '{d.isoformat()}' AS cohort_date,
    event_timestamp,
    UPPER(platform) AS platform,
    IFNULL(app_info.version, '') AS app_version,
    IFNULL(geo.country, '') AS country,
    NULLIF(TRIM(CAST(session_traffic_source_last_click.google_ads_campaign.campaign_id AS STRING)), '') AS campaign_id,
    IFNULL(TRIM(session_traffic_source_last_click.google_ads_campaign.ad_group_name), '') AS ad_group,
    LOWER(TRIM(IFNULL(traffic_source.source, ''))) AS src,
    LOWER(TRIM(IFNULL(traffic_source.medium, ''))) AS med
  FROM `{dataset}.events_{d.strftime('%Y%m%d')}`
  WHERE event_name = 'first_open'
    AND platform IN ('ANDROID', 'IOS')
    AND user_pseudo_id IS NOT NULL""" for d in days)
    if with_engagement:
        # event_params là cột NẶNG nhất (~2/3 byte): chỉ đọc ở bảng ngày cohort (D0), không quét cả cửa sổ event.
        # Lọc _TABLE_SUFFIX phải là HẰNG trong CTE quét riêng — điều kiện nối/không-hằng làm BigQuery bỏ cắt bảng.
        eng_scan = "\n  UNION ALL\n".join(
            f"""  SELECT user_pseudo_id, DATE '{d.isoformat()}' AS ev_date,
    (SELECT ep.value.int_value FROM UNNEST(event_params) AS ep
     WHERE ep.key = 'engagement_time_msec' LIMIT 1) AS eng_ms
  FROM `{dataset}.events_{d.strftime('%Y%m%d')}`
  WHERE platform IN ('ANDROID', 'IOS')""" for d in days)
        eng_cte = f"""
eng_raw AS (
{eng_scan}
),
eng AS (
  SELECT r.user_pseudo_id, SUM(r.eng_ms) AS d0_eng_ms
  FROM eng_raw AS r
  JOIN cohort_f AS c ON c.user_pseudo_id = r.user_pseudo_id AND r.ev_date = c.cohort_date
  GROUP BY r.user_pseudo_id
),"""
        eng_select = "IFNULL(ANY_VALUE(eng.d0_eng_ms), 0)"
        eng_join = "\n  LEFT JOIN eng ON eng.user_pseudo_id = c.user_pseudo_id"
        eng_median = "APPROX_QUANTILES(d0_eng_ms, 2)[OFFSET(1)]"
    else:
        eng_cte, eng_select, eng_join, eng_median = "", "CAST(NULL AS INT64)", "", "CAST(NULL AS INT64)"

    def matured(k: int, col: str) -> str:
        return (f"IF(DATE_ADD(cohort_day, INTERVAL {k} DAY) <= DATE '{ev_end_lit}', "
                f"COUNTIF(IFNULL({col}, FALSE)), NULL)")

    return f"""-- {REGISTRY_ID}: sinh tự động bởi scripts/uac_quality_extract.py — active_rule={rule_id}
-- cohort first_open {start.isoformat()}..{end.isoformat()}, bảng event tới {ev_end_lit}
WITH fo AS (
{fo_scan}
),
cohort AS (
  SELECT
    user_pseudo_id, cohort_date, platform, app_version, country, ad_group,
    IFNULL(campaign_id, '') AS campaign_id,
    CASE
      WHEN campaign_id IS NOT NULL THEN 'uac'
      WHEN src = {_lit(organic_source)} AND med = {_lit(organic_medium)} THEN 'organic_play'
    END AS traffic_group
  FROM fo
  WHERE TRUE
  QUALIFY ROW_NUMBER() OVER (PARTITION BY user_pseudo_id ORDER BY event_timestamp, cohort_date) = 1
),
cohort_f AS (
  SELECT * FROM cohort WHERE traffic_group IS NOT NULL
),
ev_raw AS (
  SELECT user_pseudo_id, PARSE_DATE('%Y%m%d', _TABLE_SUFFIX) AS ev_date, event_name
  FROM `{dataset}.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '{s0}' AND '{e1}'
    AND platform IN ('ANDROID', 'IOS')
),
ev AS (
  SELECT
    e.user_pseudo_id,
    DATE_DIFF(e.ev_date, c.cohort_date, DAY) AS d,
    e.event_name,
    ({active}) AS active
  FROM ev_raw AS e
  JOIN cohort_f AS c ON c.user_pseudo_id = e.user_pseudo_id
  WHERE DATE_DIFF(e.ev_date, c.cohort_date, DAY) IN ({'0, 1, 3, 7' if with_r7 else '0, 1, 3'})
),{eng_cte}
per_user AS (
  SELECT
    c.cohort_date AS cohort_day, c.traffic_group, c.campaign_id, c.ad_group, c.country, c.platform, c.app_version,
    c.user_pseudo_id,
    LOGICAL_OR(ev.d = 1 AND ev.active) AS r1,
    LOGICAL_OR(ev.d = 3 AND ev.active) AS r3,
    LOGICAL_OR(ev.d = 7 AND ev.active) AS r7,
    {onb_flag} AS onb,
    COUNTIF(ev.d = 0 AND ev.active AND ev.event_name != 'first_open') AS d0_events,
    {eng_select} AS d0_eng_ms,
    COUNTIF(ev.d = 0 AND ev.event_name = 'session_start') AS d0_sessions,
    LOGICAL_OR(ev.d = 0 AND ev.event_name = 'app_remove') AS removed
  FROM cohort_f AS c
  LEFT JOIN ev ON ev.user_pseudo_id = c.user_pseudo_id{eng_join}
  GROUP BY c.cohort_date, c.traffic_group, c.campaign_id, c.ad_group, c.country, c.platform, c.app_version,
           c.user_pseudo_id
)
SELECT
  CAST(cohort_day AS STRING) AS cohort_date,
  traffic_group,
  campaign_id,
  ad_group,
  country,
  platform,
  app_version,
  COUNT(*) AS n,
  {matured(1, 'r1')} AS r1_users,
  {matured(3, 'r3')} AS r3_users,
  {matured(7, 'r7') if with_r7 else 'CAST(NULL AS INT64)'} AS r7_users,
  {onb_select} AS onboarding_users,
  COUNTIF(d0_events = 0) AS bounce_users,
  COUNTIF(IFNULL(removed, FALSE)) AS app_remove_d0_users,
  APPROX_QUANTILES(d0_events, 2)[OFFSET(1)] AS d0_active_events_median,
  {eng_median} AS d0_engagement_ms_median,
  APPROX_QUANTILES(d0_sessions, 2)[OFFSET(1)] AS d0_sessions_median,
  '{rule_id}' AS active_rule
FROM per_user
GROUP BY cohort_day, traffic_group, campaign_id, ad_group, country, platform, app_version
ORDER BY cohort_day, traffic_group, campaign_id, ad_group, country, platform, app_version
"""


# ============================================================================ đường ghi
def out_path(code: str, start: date, end: date) -> Path:
    import product  # noqa: WPS433
    p = product.raw_dir(*QUALITY_FAMILY, code=code) / f"{code}_uac_quality_{start.isoformat()}_{end.isoformat()}.csv"
    return product.assert_owner(p, code)


def _norm_country(name: str) -> str:
    try:
        import registry  # noqa: WPS433
        return registry.normalize_market(name) or str(name or "").strip()
    except Exception:  # noqa: BLE001
        return str(name or "").strip()


def normalize_rows(rows: Sequence[dict[str, Any]], extracted_at: str) -> list[dict[str, Any]]:
    """Kết quả truy vấn → khuôn QUALITY_COLUMNS: nước về mã thị trường (registry, giữ tên gốc khi không khớp),
    thêm extracted_at."""
    cols = _columns()
    out = []
    for r in rows:
        d = {c: ("" if r.get(c) is None else r.get(c)) for c in cols}
        d["country"] = _norm_country(str(d.get("country") or ""))
        d["platform"] = str(d.get("platform") or "").upper()
        d["extracted_at"] = extracted_at
        out.append(d)
    return out


RETENTION_COLS = ("r1_users", "r3_users", "r7_users")


def merge_rows(existing: Sequence[dict[str, Any]], new: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Gộp theo KEY_COLS; dòng có extracted_at mới hơn thắng (cohort chín hơn) — riêng cột rN: dòng mới để TRỐNG
    (chưa chín / không trích, vd R7 của lượt tuần) thì giữ số của dòng cũ (số chỉ có khi đã chín nên luôn đúng)."""
    best: dict[tuple, dict[str, Any]] = {}
    for r in list(existing) + list(new):
        k = tuple(str(r.get(c) or "") for c in KEY_COLS)
        cur = best.get(k)
        if cur is None or str(r.get("extracted_at") or "") >= str(cur.get("extracted_at") or ""):
            if cur is not None:
                r = dict(r, **{c: cur[c] for c in RETENTION_COLS
                               if str(r.get(c) or "") == "" and str(cur.get(c) or "") != ""})
            best[k] = r
        else:
            best[k] = dict(cur, **{c: r[c] for c in RETENTION_COLS
                                   if str(cur.get(c) or "") == "" and str(r.get(c) or "") != ""})
    return [best[k] for k in sorted(best)]


def write_rows(path: Path, rows: Sequence[dict[str, Any]]) -> int:
    cols = _columns()
    existing: list[dict[str, Any]] = []
    if path.exists():
        with open(path, encoding="utf-8-sig", newline="") as fh:
            existing = list(csv.DictReader(fh))
    merged = merge_rows(existing, rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".csv.tmp")
    with open(tmp, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cols), extrasaction="ignore")
        w.writeheader()
        for r in merged:
            w.writerow({c: r.get(c, "") for c in cols})
    os.replace(tmp, path)
    return len(merged)


# ============================================================================ chạy
def _run_query(code: str, sql: str, *, max_gb: float, dry_run: bool, result_path: Optional[Path]) -> tuple[int, str]:
    root = _repo_root()
    sql_path = root / "scripts" / "sql" / f"_autogen_uac_quality_{code}.sql"
    sql_path.parent.mkdir(parents=True, exist_ok=True)
    sql_path.write_text(sql, encoding="utf-8")
    cmd = [sys.executable, str(root / "scripts" / "ga4_bq_query.py"), "--product", code,
           "--sql-file", sql_path.relative_to(root).as_posix(), "--max-gb", str(max_gb), "--format", "csv",
           "--max-rows", str(MAX_ROWS)]
    if dry_run:
        cmd.append("--dry-run")
    elif result_path is not None:
        cmd += ["--out", str(result_path)]
    try:
        proc = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8")
    finally:
        try:
            sql_path.unlink()
        except OSError:
            pass
    return proc.returncode, (proc.stderr or "") + ("\n" + proc.stdout if dry_run and proc.stdout else "")


def main(argv: Optional[list[str]] = None) -> int:
    """--product (bắt buộc) (--week T2 | --start --end) [--dry-run] [--max-gb N] [--selftest]."""
    ap = argparse.ArgumentParser(description="Kéo bảng chất lượng user theo camp UAC (GA4/BigQuery).")
    ap.add_argument("--product", "-P", help="Mã sản phẩm (bắt buộc, trừ --selftest)")
    ap.add_argument("--week", help="Nhịp tuần: thứ Hai YYYY-MM-DD của tuần cohort T2…CN (bảng event tới CN + 3)")
    ap.add_argument("--start", help="Ngày cohort đầu YYYY-MM-DD (bù / ad-hoc)")
    ap.add_argument("--end", help="Ngày cohort cuối YYYY-MM-DD (với --week: phải là CN của tuần đó)")
    ap.add_argument("--event-end", help="Ngày bảng event cuối (mặc định min(end + 7, hôm qua nếu đã qua 13:30, "
                                        "ngược lại hôm kia))")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ đo dung lượng quét (miễn phí)")
    ap.add_argument("--max-gb", type=float, default=float(MAX_GB), help=f"Trần quét GiB (≤ {MAX_GB})")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.product or not (a.week or (a.start and a.end)):
        ap.error("cần --product và --week (hoặc --start + --end) (strict_product_scope: không lùi về sản phẩm "
                 "mặc định)")
    code = str(a.product).strip().upper()
    if a.week and (a.start or a.event_end):
        ap.error("--week không đi cùng --start/--event-end (tuần cố định T2…CN, bảng event tới CN + 3)")
    try:
        if a.week:
            start, end, ev_end = week_window(date.fromisoformat(a.week))
            if a.end and date.fromisoformat(a.end) != end:
                print(f"[LỖI] --end {a.end} khác CN {end.isoformat()} của tuần --week — nhịp tuần chỉ nhận đúng một "
                      "tuần T2…CN (khoảng khác: gọi thẳng --start/--end).", file=sys.stderr)
                return 2
        else:
            start, end = date.fromisoformat(a.start), date.fromisoformat(a.end)
            ev_end = date.fromisoformat(a.event_end) if a.event_end else default_event_end(end)
    except ExtractError as e:
        print(f"[LỖI] {e}", file=sys.stderr)
        return 2
    except ValueError:
        ap.error("--week/--start/--end/--event-end phải là YYYY-MM-DD")
    if a.week and ev_end < end + timedelta(days=WEEK_EVENT_LAG_DAYS):
        # chạy sớm (trước 13:30 ngày CN + 4, hoặc đồng hồ máy lệch múi giờ lịch): bảng CN + 3 chưa chắc về → R3 của
        # cohort CN trống; lượt tuần không chạy thật nửa vời (lượt QUALITY thử lại sau), chỉ cho đo dung lượng
        msg = (f"tuần {start.isoformat()}: bảng event mới tới {ev_end.isoformat()} < CN + {WEEK_EVENT_LAG_DAYS} "
               f"({(end + timedelta(days=WEEK_EVENT_LAG_DAYS)).isoformat()}) — R3 của cohort cuối tuần chưa chín")
        if not a.dry_run:
            print(f"[LỖI] {msg}; chạy lại từ 13:30 ngày "
                  f"{(end + timedelta(days=WEEK_EVENT_LAG_DAYS + 1)).isoformat()}.", file=sys.stderr)
            return 2
        print(f"[CẢNH BÁO] {msg} (chỉ đo dung lượng).", file=sys.stderr)
    if a.max_gb <= 0 or a.max_gb > MAX_GB:
        print(f"[LỖI] --max-gb {a.max_gb:g} ngoài khoảng (0; {MAX_GB}] của entry `{REGISTRY_ID}`.", file=sys.stderr)
        return 2
    try:
        import registry  # noqa: WPS433
        registry.project(code)
        _proj, dataset = registry.bq_defaults(code)
        exact, prefix, rule_id = active_rule()
        ps = product_settings(code)
        sql = build_sql(dataset, start, end, passive_exact=exact, passive_prefix=prefix, rule_id=rule_id,
                        event_end=ev_end, onboarding_event=ps["onboarding_event"],
                        organic_source=ps["organic_source"], organic_medium=ps["organic_medium"],
                        with_r7=not a.week)
        dest = out_path(code, start, end)
    except Exception as e:  # noqa: BLE001
        print(f"[LỖI] {code}: {e}", file=sys.stderr)
        return 2
    if not ps["onboarding_event"]:
        print(f"[CẢNH BÁO] {code} chưa khai validity_funnel.completion_event trong config/{UQS_FILE} — cột "
              "onboarding_users để trống (không đo).", file=sys.stderr)
    if a.dry_run:
        rc, log = _run_query(code, sql, max_gb=a.max_gb, dry_run=True, result_path=None)
        m = _EST_RE.search(log)
        if rc != 0 or not m:
            print(f"[LỖI] dry-run thất bại (mã {rc}):\n{log.strip()}", file=sys.stderr)
            return rc or 1
        nbytes = int(m.group(1).replace(",", ""))
        gib = nbytes / 1024 ** 3
        print(f"{code} · {'tuần ' if a.week else ''}cohort {start.isoformat()}..{end.isoformat()} · bảng event tới "
              f"{ev_end.isoformat()} · active_rule {rule_id}")
        print(f"Ước tính quét: {nbytes:,} bytes ({gib:.3f} GiB) — trần {a.max_gb:g} GiB")
        if gib > a.max_gb:
            print(f"[ĐỎ] vượt trần {a.max_gb:g} GiB — thu hẹp cửa sổ trước khi chạy thật.", file=sys.stderr)
            return 4
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="_tmp_uacq_", dir=str(dest.parent)))   # trong repo: ga4_bq_query chỉ ghi trong repo
    result = tmp_dir / "result.csv"
    try:
        rc, log = _run_query(code, sql, max_gb=a.max_gb, dry_run=False, result_path=result)
        if rc != 0:
            print(f"[LỖI] truy vấn thất bại (mã {rc}):\n{log.strip()}", file=sys.stderr)
            return rc
        if _TRUNC_TOKEN in log:
            print(f"[ĐỎ] kết quả bị cắt cụt ở {MAX_ROWS:,} dòng — không ghi (tổng/đếm sẽ thiếu). Thu hẹp cửa sổ.",
                  file=sys.stderr)
            return 3
        with open(result, encoding="utf-8-sig", newline="") as fh:
            raw = list(csv.DictReader(fh))
        stamp = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        n = write_rows(dest, normalize_rows(raw, stamp))
    finally:
        for f in tmp_dir.glob("*"):
            try:
                f.unlink()
            except OSError:
                pass
        try:
            tmp_dir.rmdir()
        except OSError:
            pass
    print(f"{code}: ghi {n} dòng cohort (gộp) → {dest.relative_to(_repo_root()).as_posix()} · active_rule {rule_id}")
    return 0


# ============================================================================ tự kiểm
def selftest() -> int:
    """Offline: dựng SQL cho dataset giả, kiểm có đủ cột QUALITY_COLUMNS, có loại event thụ động, không chạy BQ."""
    fails: list[str] = []
    total = 0

    def check(name: str, ok: Any) -> None:
        nonlocal total
        total += 1
        if not ok:
            fails.append(name)

    exact, prefix, rid = active_rule()
    check("active_rule có event thụ động", bool(exact) and bool(prefix))
    check("active_rule mã 8 hex", bool(_RULE_RE.match(rid)))
    check("active_rule tất định", active_rule()[2] == rid)
    ds = "example-proj.analytics_000"
    sql = build_sql(ds, date(2026, 10, 1), date(2026, 10, 7), passive_exact=exact, passive_prefix=prefix,
                    rule_id=rid, event_end=date(2026, 10, 9), onboarding_event="Home_Show")
    final_sel = sql[sql.rfind("\nSELECT"):]
    for c in _columns():
        if c == "extracted_at":
            continue
        check(f"SQL có cột {c}", re.search(rf"\bAS {c}\b", final_sel) or (c in ("traffic_group", "campaign_id",
              "ad_group", "country", "platform", "app_version") and f"  {c}," in final_sel))
    check("SQL loại event thụ động chính xác", all(f"'{x}'" in sql for x in exact) and " NOT IN (" in sql)
    check("SQL loại event thụ động theo tiền tố", all(f"NOT STARTS_WITH(e.event_name, '{p}')" in sql for p in prefix))
    check("SQL nối last-click camp + ad group",
          "session_traffic_source_last_click.google_ads_campaign.campaign_id" in sql
          and "session_traffic_source_last_click.google_ads_campaign.ad_group_name" in sql)
    check("SQL chỉ đọc dataset khai báo", set(re.findall(r"`([^`]+)\.events_(?:\*|\d{8})`", sql)) == {ds})
    check("SQL bảng ngày tường minh cho cột nặng", "events_20261001`" in sql and "events_20261007`" in sql
          and "events_20261008`" not in sql)
    check("SQL rN trống khi chưa chín", "DATE '2026-10-09'" in sql and "INTERVAL 7 DAY" in sql)
    check("SQL chỉ SELECT/WITH", not re.search(r"\b(INSERT|UPDATE|DELETE|MERGE|CREATE|DROP)\b", sql))
    check("SQL có nhóm organic", "'organic_play'" in sql and "'google-play'" in sql)
    # bảng D-1 chưa về trước 13:30 → mặc định chỉ tới D-2 (cột rN cần bảng D-1 ra NULL, không ra 0)
    check("trước 13:30: bảng event tới D-2",
          default_event_end(date(2026, 11, 3), datetime(2026, 11, 5, 10, 0)) == date(2026, 11, 3))
    check("từ 13:30: bảng event tới D-1",
          default_event_end(date(2026, 11, 3), datetime(2026, 11, 5, 13, 30)) == date(2026, 11, 4))
    check("không vượt end + 7", default_event_end(date(2026, 10, 1), datetime(2026, 11, 5, 15, 0)) == date(2026, 10, 8))
    # nhịp tuần: T2…CN, bảng event tới CN + 3 (R1/R3 chín, R7 trống); không phải thứ Hai → lỗi
    late = datetime(2026, 11, 5, 14, 0)
    check("tuần 26/10: T2…CN, event tới CN + 3",
          week_window(date(2026, 10, 26), late) == (date(2026, 10, 26), date(2026, 11, 1), date(2026, 11, 4)))
    check("tuần chạy sớm (trước 13:30 thứ Năm): event lùi về bảng đã về",
          week_window(date(2026, 10, 26), datetime(2026, 11, 5, 10, 0))[2] == date(2026, 11, 3))
    try:
        week_window(date(2026, 10, 27))
        check("--week không phải thứ Hai → lỗi", False)
    except ExtractError:
        check("--week không phải thứ Hai → lỗi", True)
    w0, w1, we = week_window(date(2026, 10, 26), late)
    sqlw = build_sql(ds, w0, w1, passive_exact=exact, passive_prefix=prefix, rule_id=rid, event_end=we, with_r7=False)
    check("SQL tuần: bảng event 26/10…04/11", "BETWEEN '20261026' AND '20261104'" in sqlw)
    check("SQL tuần: R7 luôn trống (không trích)", "CAST(NULL AS INT64) AS r7_users" in sqlw
          and "DAY) IN (0, 1, 3)" in sqlw and "r7, FALSE" not in sqlw)
    check("SQL tuần: R3 chín cả tuần", w1 + timedelta(days=3) <= we)
    check("tuần: 7 bảng ngày tường minh", all(f"events_{(w0 + timedelta(days=i)):%Y%m%d}`" in sqlw for i in range(7))
          and "events_20261102`" not in sqlw)
    import contextlib
    import io
    for argv in (["--product", "ZZ", "--week", "2026-10-27", "--dry-run"],
                 ["--product", "ZZ", "--week", "2026-10-26", "--start", "2026-10-26", "--dry-run"],
                 ["--product", "ZZ", "--week", "2026-10-26", "--end", "2026-10-31", "--dry-run"]):
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                rc = main(argv)
        except SystemExit as e:  # argparse.error → mã 2
            rc = e.code
        check(f"CLI từ chối {' '.join(argv[2:-1])}", rc == 2)
    sql2 = build_sql(ds, date(2026, 10, 1), date(2026, 10, 7), passive_exact=exact, passive_prefix=prefix, rule_id=rid)
    check("không khai onboarding → NULL", "CAST(NULL AS INT64) AS onboarding_users" in sql2)
    for bad in ("bad dataset", "x.y; DROP", ""):
        try:
            build_sql(bad, date(2026, 10, 1), date(2026, 10, 7), passive_exact=exact, passive_prefix=prefix,
                      rule_id=rid)
            check(f"từ chối dataset {bad!r}", False)
        except ExtractError:
            check(f"từ chối dataset {bad!r}", True)
    try:
        _lit("a'; DROP TABLE x --")
        check("từ chối event lạ", False)
    except ExtractError:
        check("từ chối event lạ", True)
    old = {"cohort_date": "2026-10-01", "traffic_group": "uac", "campaign_id": "1", "ad_group": "a", "country": "M1",
           "platform": "ANDROID", "app_version": "1.0", "n": "10", "r1_users": "", "extracted_at": "2026-10-02T00:00:00+00:00"}
    new = dict(old, r1_users="3", extracted_at="2026-10-05T00:00:00+00:00")
    other = dict(old, ad_group="b", n="5")
    merged = merge_rows([old, other], [new])
    check("gộp theo khoá: 2 dòng", len(merged) == 2)
    check("gộp: dòng mới thắng", any(r["ad_group"] == "a" and r["r1_users"] == "3" for r in merged))
    # F6: dòng tuần (R7 trống, trích sau) không xoá R7 của lượt bù/ad-hoc trước đó; rN có số mới thì số mới thắng
    adhoc = dict(old, r1_users="3", r3_users="2", r7_users="1", extracted_at="2026-10-09T00:00:00+00:00")
    weekly = dict(old, r1_users="4", r3_users="", r7_users="", extracted_at="2026-10-12T00:00:00+00:00")
    m2 = merge_rows([adhoc], [weekly])[0]
    check("gộp: rN trống ở dòng mới giữ số cũ, rN có số thì số mới thắng",
          m2["r7_users"] == "1" and m2["r3_users"] == "2" and m2["r1_users"] == "4"
          and m2["extracted_at"] == weekly["extracted_at"])
    m3 = merge_rows([weekly], [adhoc])[0]
    check("gộp: dòng cũ hơn chỉ lấp ô rN trống của dòng mới", m3["r1_users"] == "4" and m3["r7_users"] == "1")
    # W6: lượt tuần chạy thật khi bảng CN + 3 chưa chắc về → mã 2, không chạm BigQuery
    nxt = date.today() + timedelta(days=7 - date.today().weekday())
    try:
        with contextlib.redirect_stderr(io.StringIO()) as err:
            rc = main(["--product", "ZZ", "--week", nxt.isoformat()])
    except SystemExit as e:
        rc, err = e.code, io.StringIO()
    check("W6 lượt tuần chạy sớm (bảng CN + 3 chưa về) → từ chối chạy thật", rc == 2 and "chưa chín" in err.getvalue())
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "t.csv"
        write_rows(p, normalize_rows([old], "2026-10-02T00:00:00+00:00"))
        n = write_rows(p, normalize_rows([new, other], "2026-10-05T00:00:00+00:00"))
        check("ghi tích luỹ khử trùng", n == 2)
        with open(p, encoding="utf-8-sig", newline="") as fh:
            hdr = next(csv.reader(fh))
        check("ghi đúng thứ tự cột", tuple(hdr) == _columns())
    for f in fails:
        print(f"  ✗ {f}")
    print(f"uac_quality_extract selftest: {total - len(fails)}/{total} {'ĐẠT' if not fails else 'TRƯỢT'}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
