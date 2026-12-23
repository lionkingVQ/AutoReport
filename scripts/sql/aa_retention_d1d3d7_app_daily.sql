-- Retention D1/D3/D7 theo NGÀY cài (cohort first_open) — Artasy (AA), Android + iOS mọi thị trường, cohort 20/09–19/10/2026, quan sát tới 26/10.
-- Cohort = user có first_open trong ngày d0 (event_date theo múi giờ báo cáo của property GA4). "Còn dùng Dk" = có session_start đúng ngày d0+k
-- (cùng định nghĩa với aa_retention_d1_ios_daily.sql / aa_retention_d1d3_us_ios.sql). Không đọc event_params → quét nhỏ.
WITH fo AS (
  SELECT
    user_pseudo_id AS uid,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
    ARRAY_AGG(platform ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS plat
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260920' AND '20261019'
    AND event_name = 'first_open' AND platform IN ('IOS', 'ANDROID')
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260921' AND '20261026'
    AND event_name = 'session_start' AND platform IN ('IOS', 'ANDROID')
)
SELECT
  f.d0 AS cohort_date,
  f.plat AS platform,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 3 DAY), f.uid, NULL)) AS d3_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 7 DAY), f.uid, NULL)) AS d7_active
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
GROUP BY 1, 2
ORDER BY 1, 2
