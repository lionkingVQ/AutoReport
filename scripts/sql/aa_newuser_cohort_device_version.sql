-- Cohort user mới theo NGÀY cài × platform × loại máy × phiên bản app lúc cài × quốc gia — Artasy (AA), tháng 10/2026.
-- Xuất SỐ ĐẾM để gộp lại đúng. Cohort = user có first_open trong ngày d0; device.category và app_info.version lấy tại first_open.
-- "Còn dùng ngày d0+k" = có session_start đúng ngày d0+k (cùng định nghĩa aa_usage_quality_daily.sql).
-- eng_ms_d0 = tổng engagement_time_msec của user trong ngày cài. Cohort cuối tháng chưa đủ ngày quan sát → r1/r3 chưa đầy đủ.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, event_name, platform, geo.country AS country,
    device.category AS dev_cat, app_info.version AS ver,
    (SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec') AS eng_ms
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261031'
),
fo AS (
  SELECT uid, MIN(d) AS d0, ARRAY_AGG(STRUCT(platform, country, dev_cat, ver) ORDER BY d LIMIT 1)[OFFSET(0)] AS a
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
),
ud AS (
  SELECT d, uid, COUNTIF(event_name = 'session_start') AS sessions, SUM(IFNULL(eng_ms, 0)) AS eng_ms
  FROM ev
  GROUP BY d, uid
)
SELECT f.d0 AS date, f.a.platform AS platform, f.a.dev_cat AS dev_cat, f.a.ver AS ver, f.a.country AS country,
  COUNT(*) AS new_users,
  SUM(u0.eng_ms) AS eng_ms_d0,
  COUNTIF(r1.uid IS NOT NULL) AS r1_users,
  COUNTIF(r3.uid IS NOT NULL) AS r3_users
FROM fo f
JOIN ud u0 ON u0.uid = f.uid AND u0.d = f.d0
LEFT JOIN ud r1 ON r1.uid = f.uid AND r1.d = DATE_ADD(f.d0, INTERVAL 1 DAY) AND r1.sessions > 0
LEFT JOIN ud r3 ON r3.uid = f.uid AND r3.d = DATE_ADD(f.d0, INTERVAL 3 DAY) AND r3.sessions > 0
GROUP BY 1, 2, 3, 4, 5
ORDER BY 1, 2, 3, 4, 5
