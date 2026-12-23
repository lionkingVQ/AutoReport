-- Artasy (AA) — dùng tính năng NGÀY ĐẦU (D0) × giữ chân D1/D3/D7/D14 của user mới.
-- Cohort: first_open 05/09–26/10/2026 (GA4 AA chỉ giữ bảng 60 ngày nên 05/09 là mốc xa nhất lúc kéo 04/11/2026; 26/10 để D7 còn nằm trong dữ liệu tới 02/11).
-- Mỗi dòng = (user, event_name) với n_d0 = số lần event trong NGÀY D0, kèm cột cấp user lặp lại (ret_*, eng_ms_d0, nước, nền tảng, nguồn).
-- Retention = có session_start đúng ngày d0+k (cùng định nghĩa D1 trong knowledge-base/insights/retention-and-activity.md). ret_d14 = NULL khi d0+14 vượt 02/11.
-- Event dùng ở D0, retention đo SAU D0 → tính năng đứng trước kết quả (tương quan, không phải nhân quả). Loại lượt debug_event = 1.
-- Dòng giả: x_color_completed (color_fm_session_end có is_completed TRUE/1), x_color_has_action (has_action TRUE/1). Bỏ screen_view, user_engagement.
-- uid_hash = MD5(user_pseudo_id). Output đặt ở thư mục làm việc đã gitignore. Chạy với --period 2026-09-05:2026-11-02.
WITH base AS (
  SELECT user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
         platform, geo.country AS country, device.category AS dev_cat,
         user_first_touch_timestamp AS uft, traffic_source.source AS src, traffic_source.medium AS med,
         (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg,
         (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261102' AND platform IN ('IOS', 'ANDROID')
),
fo AS (
  SELECT uid, MIN(d) AS d0, ANY_VALUE(platform) AS platform,
         ARRAY_AGG(country ORDER BY ts LIMIT 1)[OFFSET(0)] AS country,
         ARRAY_AGG(dev_cat ORDER BY ts LIMIT 1)[OFFSET(0)] AS dev_cat,
         ARRAY_AGG(src ORDER BY ts LIMIT 1)[OFFSET(0)] AS src,
         ARRAY_AGG(med ORDER BY ts LIMIT 1)[OFFSET(0)] AS med,
         MIN(uft) AS uft0
  FROM base WHERE event_name = 'first_open' AND IFNULL(dbg, 0) != 1
  GROUP BY uid
),
cohort AS (
  SELECT * FROM fo
  WHERE d0 BETWEEN DATE '2026-09-05' AND DATE '2026-10-26'
    AND DATE(TIMESTAMP_MICROS(uft0)) BETWEEN DATE_SUB(d0, INTERVAL 1 DAY) AND DATE_ADD(d0, INTERVAL 1 DAY)
),
j AS (
  SELECT c.uid, c.d0, DATE_DIFF(b.d, c.d0, DAY) AS off, b.event_name, b.eng, b.is_completed, b.has_action
  FROM cohort c JOIN base b ON b.uid = c.uid
  WHERE b.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 14 DAY) AND IFNULL(b.dbg, 0) != 1
),
u AS (
  SELECT uid, d0,
         COUNTIF(off = 1 AND event_name = 'session_start') > 0 AS ret_d1,
         COUNTIF(off = 3 AND event_name = 'session_start') > 0 AS ret_d3,
         COUNTIF(off = 7 AND event_name = 'session_start') > 0 AS ret_d7,
         IF(DATE_ADD(d0, INTERVAL 14 DAY) <= DATE '2026-11-02', COUNTIF(off = 14 AND event_name = 'session_start') > 0, NULL) AS ret_d14,
         COUNT(DISTINCT IF(off BETWEEN 1 AND 7 AND event_name = 'session_start', off, NULL)) AS days_1_7,
         SUM(IF(off = 0, IFNULL(eng, 0), 0)) AS eng_ms_d0,
         COUNTIF(off = 0 AND event_name = 'session_start') AS n_sess_d0,
         COUNTIF(off BETWEEN 0 AND 7 AND event_name = 'paywall_payment_complete') > 0 AS buyer_7d
  FROM j GROUP BY uid, d0
),
ev AS (
  SELECT uid, event_name, COUNT(*) AS n_d0 FROM j
  WHERE off = 0 AND event_name NOT IN ('screen_view', 'user_engagement') GROUP BY uid, event_name
  UNION ALL
  SELECT uid, 'x_color_completed', COUNT(*) FROM j
  WHERE off = 0 AND event_name = 'color_fm_session_end' AND UPPER(is_completed) IN ('TRUE', '1') GROUP BY uid
  UNION ALL
  SELECT uid, 'x_color_has_action', COUNT(*) FROM j
  WHERE off = 0 AND event_name = 'color_fm_session_end' AND UPPER(has_action) IN ('TRUE', '1') GROUP BY uid
)
SELECT TO_HEX(MD5(u.uid)) AS uid_hash, u.d0, c.platform, c.country, c.dev_cat, c.src, c.med,
       u.ret_d1, u.ret_d3, u.ret_d7, u.ret_d14, u.days_1_7, u.eng_ms_d0, u.n_sess_d0, u.buyer_7d,
       ev.event_name, ev.n_d0
FROM u JOIN cohort c USING (uid) LEFT JOIN ev USING (uid)
