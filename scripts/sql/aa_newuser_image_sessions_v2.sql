-- Artasy (AA) — bản 2 của aa_newuser_image_sessions.sql: user mới (cohort như aa_onboarding_segments_userlevel_v2.sql) × tranh đã mở/tô
-- trong 7 ngày đầu (d0..d0+6), TÁCH phần TRƯỚC và SAU lúc mua đầu (mua = paywall_payment_complete bỏ debug hoặc in_app_purchase; bỏ user_type premium).
-- Mỗi dòng = (user, image_id): lượt mở Free Mode, phiên tô, phiên có thao tác (has_action), phút tô, phiên tô xong — mỗi chỉ số có bản _pre và _post.
-- uid_hash = MD5(user_pseudo_id). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH ev AS (
  SELECT user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, user_first_touch_timestamp AS uft,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS img,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'source') AS src,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_type') AS image_type,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
         (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND event_name IN ('first_open', 'color_fm_scr_view', 'color_fm_session_end', 'paywall_payment_complete', 'in_app_purchase')
),
win AS (
  SELECT DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (SELECT uid, MIN(d) AS d0, MIN(uft) AS uft0 FROM ev WHERE event_name = 'first_open' GROUP BY uid),
cohort AS (
  SELECT f.uid, f.d0 FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
j AS (
  SELECT c.d0, e.* FROM cohort c JOIN ev e ON e.uid = c.uid
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 6 DAY)
),
fp AS (
  SELECT uid, MIN(ts) AS fp_ts FROM j
  WHERE IFNULL(dbg, 0) != 1 AND IFNULL(utype, 'free') != 'premium'
    AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')
  GROUP BY uid
),
jj AS (SELECT j.*, (fp.fp_ts IS NULL OR j.ts < fp.fp_ts) AS pre FROM j LEFT JOIN fp USING (uid))
SELECT TO_HEX(MD5(uid)) AS uid_hash, img AS image_id,
       ANY_VALUE(d0) AS d0,
       ARRAY_AGG(IF(event_name = 'color_fm_scr_view', src, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_open_source,
       ARRAY_AGG(image_type IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS image_type_first,
       MIN(ts) AS first_ts,
       COUNTIF(event_name = 'color_fm_scr_view' AND pre) AS fm_opens_pre,
       COUNTIF(event_name = 'color_fm_session_end' AND pre) AS sessions_pre,
       COUNTIF(event_name = 'color_fm_session_end' AND pre AND UPPER(has_action) IN ('TRUE', '1')) AS action_sessions_pre,
       ROUND(SUM(IF(event_name = 'color_fm_session_end' AND pre, dur, 0)) / 60, 2) AS minutes_pre,
       COUNTIF(event_name = 'color_fm_session_end' AND pre AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_pre,
       COUNTIF(event_name = 'color_fm_session_end' AND NOT pre) AS sessions_post,
       COUNTIF(event_name = 'color_fm_session_end' AND NOT pre AND UPPER(has_action) IN ('TRUE', '1')) AS action_sessions_post,
       ROUND(SUM(IF(event_name = 'color_fm_session_end' AND NOT pre, dur, 0)) / 60, 2) AS minutes_post,
       COUNTIF(event_name = 'color_fm_session_end' AND NOT pre AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_post,
       COUNT(*) OVER () AS total_rows
FROM jj
WHERE event_name IN ('color_fm_scr_view', 'color_fm_session_end') AND img IS NOT NULL
GROUP BY uid, img
