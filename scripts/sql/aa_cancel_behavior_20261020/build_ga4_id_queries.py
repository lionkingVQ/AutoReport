"""Sinh ba câu SQL GA4 cần danh sách ID của người trong panel (nguồn: các đoạn dựng ngày 20/10/2026).

Danh sách ID được dựng LÚC CHẠY từ file trung gian trong thư mục làm việc, câu SQL ghi vào thư mục làm việc (ngoài git) — không có ID nào trong repo.
    map         g1_user_map.sql    ánh xạ user_id (DB) -> user_pseudo_id (GA4); đầu vào data/panel_periods.csv (build_panel.py)
    extra       g4_extra.sql       tham số bổ sung của vài sự kiện (chủ đề onboarding, popup, nhạc...); đầu vào data/ga4_user_map.csv
    has_action  g5_has_action.sql  cờ has_action của các phiên tô màu; đầu vào data/ga4_user_map.csv

Chạy:  python -X utf8 scripts/sql/aa_cancel_behavior_20261020/build_ga4_id_queries.py --step map
Script chỉ GHI câu SQL và IN lệnh kéo (BigQuery tính tiền theo byte quét: chạy lệnh in ra bằng scripts/ga4_bq_query.py, có trần --max-gb).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
import pandas as pd  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


def dataset():
    cfg = json.loads((paths.REPO / "config" / "projects.json").read_text(encoding="utf-8-sig"))
    return (cfg.get("projects") or cfg)[paths.PRODUCT]["ga4_dataset"]


def p(k, alias=None):
    alias = alias or "p_" + k
    return f"(SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING), CAST(value.double_value AS STRING)) FROM UNNEST(event_params) WHERE key='{k}') AS {alias}"


def pseudo_ids():
    m = pd.read_csv(paths.DATA / "ga4_user_map.csv", dtype=str)
    return ",".join("'%s'" % x for x in sorted(m.user_pseudo_id.unique()))


def step_map():
    pr = pd.read_csv(paths.DATA / "panel_periods.csv")
    ids = sorted(set(int(x) for x in pr.uid.dropna().unique()))
    lst = ",".join("'%d'" % i for i in ids)
    sql = f"""SELECT user_id, user_pseudo_id, MIN(event_timestamp) AS first_ts, MAX(event_timestamp) AS last_ts, COUNT(*) AS n_events
FROM `{dataset()}.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261019' AND platform='IOS' AND user_id IN ({lst})
GROUP BY 1,2"""
    return "g1_user_map", sql, "ga4_user_map", "--max-rows 20000 --max-gb 8", len(ids)


def step_extra():
    ids = pseudo_ids()
    cols = ",\n  ".join(["event_date", "event_timestamp", "user_pseudo_id", "event_name", "user_id AS top_user_id",
                          p("ga_session_id"), p("themes"), p("response_type"), p("mood"), p("play_seconds"), p("is_auto_resume"), p("session_engaged"),
                          p("previous_os_version"), p("age"), p("gender"), p("language"), p("ugc_source"), p("popup_type"), p("debug_event")])
    sql = f"""SELECT
  {cols}
FROM `{dataset()}.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261019' AND platform='IOS' AND user_pseudo_id IN ({ids})
  AND event_name IN ('obd_theme_click','popup_interaction','popup_view','music_mood_play','session_start','os_update','obd_age_click','obd_gender_click','setting_language_scr_view','ugc_icon_click')"""
    return "g4_extra", sql, "g4_extra", "--max-rows 3000000 --max-gb 120", None


def step_has_action():
    ids = pseudo_ids()
    sql = f"""SELECT event_date, event_timestamp, user_pseudo_id, user_id AS top_user_id, event_name,
  (SELECT value.int_value FROM UNNEST(event_params) WHERE key='ga_session_id') AS ga_session_id,
  (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key='has_action') AS has_action,
  (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key='debug_event') AS debug_event
FROM `{dataset()}.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261019' AND platform='IOS' AND user_pseudo_id IN ({ids})
  AND EXISTS (SELECT 1 FROM UNNEST(event_params) WHERE key='has_action')
"""
    return "g5_has_action", sql, "g5_has_action", "--max-rows 3000000 --max-gb 120", None


STEPS = {"map": step_map, "extra": step_extra, "has_action": step_has_action}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--step", required=True, choices=sorted(STEPS))
    a = ap.parse_args()
    name, sql, out, limits, n = STEPS[a.step]()
    paths.SQL.mkdir(parents=True, exist_ok=True)
    f = paths.SQL / f"{name}.sql"
    f.write_text(sql + "\n", encoding="utf-8")
    print(f"đã ghi {paths.rel(f)} ({len(sql)} ký tự" + (f", {n} user" if n else "") + ")")
    print("lệnh kéo (BigQuery, tính tiền theo byte quét; chạy dry-run trước):")
    print(f"  python -X utf8 scripts/ga4_bq_query.py --product {paths.PRODUCT} --sql-file {paths.rel(f)} --format csv {limits} --out {paths.rel(paths.DATA / (out + '.csv'))}")


if __name__ == "__main__":
    main()
