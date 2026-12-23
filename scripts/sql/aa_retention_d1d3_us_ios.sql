-- Retention D1 / D2 / D3 / D7 theo NGÀY cài (cohort first_open) — Artasy (AA), US iOS, cohort 01/08–30/09/2026.
-- Cohort = user có first_open trên iOS, nước United States, trong ngày d0. "Còn dùng ở ngày d0+k" = có session_start đúng ngày d0+k
-- (event_date theo múi giờ báo cáo của property GA4). Tách theo loại máy (device.category lúc cài) vì ~90% người mua dùng máy tính bảng.
-- Không đọc event_params → quét nhỏ. Cohort gần đây chưa đủ ngày quan sát thì cột d_k tương ứng chưa đầy đủ (đọc kèm cohort_date).
WITH fo AS (
  SELECT user_pseudo_id AS uid, MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0, ANY_VALUE(device.category) AS dev_cat
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260930'
    AND event_name = 'first_open' AND platform = 'IOS' AND geo.country = 'United States'
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20261001'
    AND event_name = 'session_start' AND platform = 'IOS'
)
SELECT
  f.d0 AS cohort_date,
  f.dev_cat,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 2 DAY), f.uid, NULL)) AS d2_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 3 DAY), f.uid, NULL)) AS d3_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 7 DAY), f.uid, NULL)) AS d7_active
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
GROUP BY 1, 2
ORDER BY 1, 2
