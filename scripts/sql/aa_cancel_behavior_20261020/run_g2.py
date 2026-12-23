"""GA4 event extraction for the iOS subscriber panel (cost-guarded via scripts/ga4_bq_query.py, chunked by date).
raw  = every event except the high-volume Free-Mode micro events, event-level, curated params + device/geo/user-property columns
micro = Free-Mode micro events aggregated per (user, session, image, event_name)
"""
import subprocess, sys
from pathlib import Path
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
ROOT, D = paths.REPO, paths.DATA
paths.SQL.mkdir(parents=True, exist_ok=True)   # câu SQL có danh sách ID nhúng được sinh ở đây (ngoài git)
m = pd.read_csv(D / "ga4_user_map.csv", dtype=str)
ids = ",".join("'%s'" % x for x in sorted(m.user_pseudo_id.unique()))

MICRO = ["color_fm_tool_use", "color_fm_color_pick", "color_fm_zoom", "color_fm_action_undo_click", "color_fm_action_redo_click",
         "color_fm_tool_click", "color_fm_zoom_reset_click", "color_number_cell_click", "color_peek_floating_eyedrop", "color_peek_floating_resize"]
MICRO_SQL = ",".join("'%s'" % e for e in MICRO)

PARAMS = ["engagement_time_msec", "ga_session_id", "ga_session_number", "firebase_screen", "firebase_screen_class", "firebase_previous_screen", "combo",
          "collection_id", "subcollection_id", "artist_id", "post_ID", "canvas_id", "paywall_source", "source", "type", "package",
          "has_intro_offer", "intro_eligible", "intro_offer_type", "purchased_with_intro", "status", "state", "time_spent", "brush_type", "palette_id",
          "image_type", "level", "position", "route", "gift_kind", "popup_type", "streak_day", "opt", "view_post_source", "like_source", "pin_source",
          "share_source", "profile_source", "community_source", "community_tab", "newpost_source", "color_source", "reason_key", "mode", "name", "value",
          "price", "product_id", "currency", "fatal", "stroke_count", "duration_seconds", "is_completed", "is_published", "music_mood_used",
          "music_mood_switch_count", "active_color_peek", "frame", "appearance", "color_version", "tag", "start_time", "end_time", "session_id",
          "previous_app_version", "previous_first_open_count", "update_with_analytics", "ad_unit_code", "ad_format", "placement", "reward_type",
          "reward_value", "user_type", "debug_event", "engaged_session_event", "more", "is_reported", "validated", "price_is_discounted", "original_price"]


def p(key):
    if key == "collection_id":
        pass
    return f"(SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING), CAST(value.double_value AS STRING)) FROM UNNEST(event_params) WHERE key='{key}') AS p_{key}"


def up(key, alias=None):
    alias = alias or "u_" + key
    return f"(SELECT COALESCE(x.value.string_value, CAST(x.value.int_value AS STRING)) FROM UNNEST(user_properties) x WHERE x.key='{key}') AS {alias}"


RAW_COLS = ",\n  ".join(
    ["event_date", "event_timestamp", "event_name", "user_pseudo_id", "user_id", "device.category AS dev_cat", "device.mobile_model_name AS dev_model",
     "device.operating_system_version AS os_ver", "device.language AS dev_lang", "app_info.version AS app_ver", "geo.country AS country",
     "traffic_source.source AS ts_source", "traffic_source.medium AS ts_medium", "traffic_source.name AS ts_name",
     up("user_type"), up("mood_adopter"), up("combo"), up("ambient_sound_enabled"), up("first_open_time"),
     "(SELECT STRING_AGG(CONCAT(x.key,'=',COALESCE(x.value.string_value,CAST(x.value.int_value AS STRING))), ';') FROM UNNEST(user_properties) x WHERE x.key LIKE 'firebase_exp_%') AS u_exps"]
    + ["COALESCE((SELECT value.string_value FROM UNNEST(event_params) WHERE key='image_id'), (SELECT value.string_value FROM UNNEST(event_params) WHERE key='image_ID'), (SELECT CAST(value.int_value AS STRING) FROM UNNEST(event_params) WHERE key='image_id')) AS p_image_id"]
    + [p(k) for k in PARAMS])

CHUNKS = [("20260514", "20260612"), ("20260617", "20260626"), ("20260701", "20260712"), ("20260821", "20260905"), ("20260906", "20260920"),
          ("20260921", "20261005"), ("20261006", "20261019")]


def run(name, sql, max_gb=40, max_rows=8_000_000):
    f = paths.SQL / f"{name}.sql"
    f.write_text(sql + "\n", encoding="utf-8")
    out = paths.rel(paths.DATA / f"{name}.csv")
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", "scripts/ga4_bq_query.py", "--product", "AA", "--sql-file", paths.rel(f), "--format", "csv",
                        "--max-rows", str(max_rows), "--max-gb", str(max_gb), "--out", out], capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT))
    tail = " | ".join((r.stderr.strip().splitlines() or [""])[-3:])
    print(f"{name}: rc={r.returncode} {tail[:260]}", flush=True)
    return r.returncode


for a, b in CHUNKS:
    raw = f"""SELECT
  {RAW_COLS}
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '{a}' AND '{b}' AND platform='IOS' AND user_pseudo_id IN ({ids})
  AND event_name NOT IN ({MICRO_SQL})"""
    mic = f"""SELECT event_date, user_pseudo_id, user_id AS top_user_id,
  (SELECT value.int_value FROM UNNEST(event_params) WHERE key='ga_session_id') AS ga_session_id,
  COALESCE((SELECT value.string_value FROM UNNEST(event_params) WHERE key='image_id'), (SELECT value.string_value FROM UNNEST(event_params) WHERE key='image_ID')) AS image_id,
  event_name, COUNT(*) AS n, MIN(event_timestamp) AS first_ts, MAX(event_timestamp) AS last_ts,
  SUM(IFNULL((SELECT value.int_value FROM UNNEST(event_params) WHERE key='engagement_time_msec'),0)) AS eng_ms
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '{a}' AND '{b}' AND platform='IOS' AND user_pseudo_id IN ({ids})
  AND event_name IN ({MICRO_SQL})
GROUP BY 1,2,3,4,5,6"""
    run(f"g2_raw_{a}_{b}", raw)
    run(f"g2_micro_{a}_{b}", mic)
print("DONE", flush=True)
