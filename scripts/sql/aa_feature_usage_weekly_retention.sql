-- Artasy (AA) — dùng tính năng TRONG TUẦN × quay lại TUẦN SAU, mọi user đang hoạt động (cả user cũ lẫn mới).
-- Hai cửa sổ để lặp lại kết quả: A = dùng 12–18/10 → quay lại 19–25/10; B = dùng 19–25/10 → quay lại 26/10–01/11/2026.
-- "Đang hoạt động trong tuần" = có session_start trong tuần dùng. ret_next = có session_start trong tuần sau; act_days_next = số ngày có session_start tuần sau.
-- ft_date = ngày chạm đầu của user (user_first_touch_timestamp) để tách user mới trong tuần với user cũ. premium = có event mang user_type = premium trong tuần.
-- Mỗi dòng = (cửa sổ, user, event_name) với n_w = số lần event trong tuần dùng; cột cấp user lặp lại. Bỏ screen_view, user_engagement. Loại lượt debug_event = 1.
-- Dòng giả: x_color_completed, x_color_has_action (như aa_feature_usage_d0_retention.sql). uid_hash = MD5(user_pseudo_id).
-- Output đặt ở thư mục làm việc đã gitignore. Chạy với --period 2026-10-12:2026-11-01.
WITH base AS (
  SELECT user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
         platform, geo.country AS country, device.category AS dev_cat, user_first_touch_timestamp AS uft,
         (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261012' AND '20261101' AND platform IN ('IOS', 'ANDROID')
),
win AS (
  SELECT 'A' AS w, DATE '2026-10-12' AS a, DATE '2026-10-18' AS b, DATE '2026-10-19' AS na, DATE '2026-10-25' AS nb UNION ALL
  SELECT 'B', DATE '2026-10-19', DATE '2026-10-25', DATE '2026-10-26', DATE '2026-11-01'
),
j AS (
  SELECT w.w, w.a, w.b, w.na, w.nb, b.* EXCEPT (dbg)
  FROM base b JOIN win w ON b.d BETWEEN w.a AND w.nb
  WHERE IFNULL(b.dbg, 0) != 1
),
u AS (
  SELECT w, uid,
         MIN(DATE(TIMESTAMP_MICROS(uft))) AS ft_date,
         ANY_VALUE(platform) AS platform,
         ARRAY_AGG(country ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS country,
         ARRAY_AGG(dev_cat ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS dev_cat,
         COUNT(DISTINCT IF(d BETWEEN a AND b AND event_name = 'session_start', d, NULL)) AS act_days_w,
         SUM(IF(d BETWEEN a AND b, IFNULL(eng, 0), 0)) AS eng_ms_w,
         COUNTIF(d BETWEEN a AND b AND utype = 'premium') > 0 AS premium,
         COUNTIF(d BETWEEN na AND nb AND event_name = 'session_start') > 0 AS ret_next,
         COUNT(DISTINCT IF(d BETWEEN na AND nb AND event_name = 'session_start', d, NULL)) AS act_days_next
  FROM j GROUP BY w, uid
  HAVING act_days_w > 0
),
ev AS (
  SELECT w, uid, event_name, COUNT(*) AS n_w FROM j
  WHERE d BETWEEN a AND b AND event_name NOT IN ('screen_view', 'user_engagement') GROUP BY w, uid, event_name
  UNION ALL
  SELECT w, uid, 'x_color_completed', COUNT(*) FROM j
  WHERE d BETWEEN a AND b AND event_name = 'color_fm_session_end' AND UPPER(is_completed) IN ('TRUE', '1') GROUP BY w, uid
  UNION ALL
  SELECT w, uid, 'x_color_has_action', COUNT(*) FROM j
  WHERE d BETWEEN a AND b AND event_name = 'color_fm_session_end' AND UPPER(has_action) IN ('TRUE', '1') GROUP BY w, uid
)
SELECT u.w, TO_HEX(MD5(u.uid)) AS uid_hash, u.ft_date, u.platform, u.country, u.dev_cat, u.premium,
       u.act_days_w, u.eng_ms_w, u.ret_next, u.act_days_next, ev.event_name, ev.n_w
FROM u LEFT JOIN ev USING (w, uid)
