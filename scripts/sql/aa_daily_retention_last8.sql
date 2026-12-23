-- UA Daily Report (AA): retention D1/D3 theo NGÀY CÀI (cohort first_open), 8 ngày gần nhất, Android + iOS mọi thị trường.
-- "còn dùng Dk" = có session_start đúng ngày d0+k (cùng định nghĩa aa_retention_d1d3_app_daily_oct.sql). Cohort chưa đủ k ngày quan sát thì d{k}_active
-- chưa đầy đủ → bước dựng email chỉ dùng ô đã đủ ngày. Không đọc event_params → quét nhỏ. Cửa sổ tính từ CURRENT_DATE.
WITH fo AS (
  SELECT
    user_pseudo_id AS uid,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
    ARRAY_AGG(platform ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS plat,
    ARRAY_AGG(IF(geo.country = 'United States', 'US', 'OTHER') ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS region
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 8 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
    AND event_name = 'first_open' AND platform IN ('IOS', 'ANDROID')
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 8 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
    AND event_name = 'session_start' AND platform IN ('IOS', 'ANDROID')
)
SELECT
  f.d0 AS cohort_date,
  f.plat AS platform,
  f.region AS region,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 3 DAY), f.uid, NULL)) AS d3_active
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
