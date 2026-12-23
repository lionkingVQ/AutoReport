-- Artasy (AA) — user mới (first_open 05/09–26/10/2026, cùng cohort aa_feature_usage_d0_retention.sql) × (a) THỜI GIAN dùng app NGÀY ĐẦU theo từng màn hình,
-- (b) từng phiên tô màu trong 7 ngày đầu (d0..d0+6) kèm cờ tính năng của phiên.
-- kind = 'screen': mỗi dòng (user, màn hình) ngày D0; v_ms = tổng engagement_time_msec của event user_engagement trên màn hình đó; n = số event user_engagement.
--   màn hình = firebase_screen, thiếu thì firebase_screen_class.
-- kind = 'session': mỗi dòng = 1 event color_fm_session_end; v_ms = duration_seconds × 1000; k1 = image_id; k2 = image_type; off = d - d0.
--   cờ: has_action, is_completed, is_published, music_used (music_mood_used), music_switch, peek (active_color_peek), utype (user_type).
-- Loại lượt debug_event = 1. uid_hash = MD5(user_pseudo_id), nối được với file aa_feature_usage_d0_retention. Chạy với --period 2026-09-05:2026-11-01.
WITH base AS (
  SELECT user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, user_first_touch_timestamp AS uft,
         (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng,
         COALESCE((SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen'),
                  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen_class')) AS scr,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_published') AS is_published,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'music_mood_used') AS music_used,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'music_mood_switch_count') AS music_switch,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'active_color_peek') AS peek,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_type') AS image_type,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS image_id,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261101' AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('first_open', 'user_engagement', 'color_fm_session_end')
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(uft) AS uft0 FROM base WHERE event_name = 'first_open' AND IFNULL(dbg, 0) != 1 GROUP BY uid
),
cohort AS (
  SELECT * FROM fo
  WHERE d0 BETWEEN DATE '2026-09-05' AND DATE '2026-10-26'
    AND DATE(TIMESTAMP_MICROS(uft0)) BETWEEN DATE_SUB(d0, INTERVAL 1 DAY) AND DATE_ADD(d0, INTERVAL 1 DAY)
),
j AS (
  SELECT c.uid, c.d0, DATE_DIFF(b.d, c.d0, DAY) AS off, b.* EXCEPT (uid)
  FROM cohort c JOIN base b ON b.uid = c.uid
  WHERE b.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 6 DAY) AND IFNULL(b.dbg, 0) != 1
)
SELECT 'screen' AS kind, TO_HEX(MD5(uid)) AS uid_hash, 0 AS off, scr AS k1, CAST(NULL AS STRING) AS k2,
       SUM(IFNULL(eng, 0)) AS v_ms, COUNT(*) AS n,
       CAST(NULL AS STRING) AS has_action, CAST(NULL AS STRING) AS is_completed, CAST(NULL AS STRING) AS is_published,
       CAST(NULL AS STRING) AS music_used, CAST(NULL AS INT64) AS music_switch, CAST(NULL AS STRING) AS peek, CAST(NULL AS STRING) AS utype
FROM j WHERE event_name = 'user_engagement' AND off = 0 GROUP BY uid, scr
UNION ALL
SELECT 'session', TO_HEX(MD5(uid)), off, image_id, image_type, IFNULL(dur, 0) * 1000, 1,
       has_action, is_completed, is_published, music_used, music_switch, peek, utype
FROM j WHERE event_name = 'color_fm_session_end'
