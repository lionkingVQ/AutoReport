-- Retention D1 theo NGÀY cài (cohort first_open) — Artasy (AA), iOS mọi thị trường, cohort 23/09–17/10/2026, quan sát tới 18/10.
-- Cohort = user có first_open trên iOS trong ngày d0 (event_date theo múi giờ báo cáo của property GA4). "Còn dùng D1" = có session_start đúng ngày d0+1
-- (cùng định nghĩa với aa_retention_d1d3_us_ios.sql). Tách nước (United States / Other) và loại máy lúc cài (tablet / mobile / khác).
-- Không đọc event_params → quét nhỏ.
WITH fo AS (
  SELECT
    user_pseudo_id AS uid,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
    ARRAY_AGG(geo.country ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS ctry,
    ARRAY_AGG(device.category ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS dev
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260923' AND '20261017'
    AND event_name = 'first_open' AND platform = 'IOS'
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260924' AND '20261018'
    AND event_name = 'session_start' AND platform = 'IOS'
)
SELECT
  f.d0 AS cohort_date,
  IF(f.ctry = 'United States', 'US', 'Other') AS ctry_grp,
  IF(f.dev IN ('tablet', 'mobile'), f.dev, 'other') AS dev_cat,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
