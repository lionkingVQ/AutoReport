-- MA (Mazii) · retention theo NGÀY CÀI (cohort first_open) · CHỈ Nhật Bản · tách iOS / Android.
-- Cohort JP = user có first_open với geo.country = 'Japan'; ngày d0 = ngày first_open đầu tiên trong kỳ quét.
-- "còn dùng Dk" = có session_start đúng ngày d0+k (bất kể nước của event đó). Cohort chưa đủ k ngày quan sát
-- thì d{k}_active chưa đầy đủ → bước phân tích loại cohort chưa đủ ngày. Quét 05/09 → 03/11/2026.
WITH fo AS (
  SELECT
    user_pseudo_id AS uid,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
    ARRAY_AGG(platform ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS plat,
    ARRAY_AGG(geo.country ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS ctry
  FROM `handy-platform-656.analytics_151427231.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261103'
    AND event_name = 'first_open' AND platform IN ('IOS', 'ANDROID')
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `handy-platform-656.analytics_151427231.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261103'
    AND event_name = 'session_start' AND platform IN ('IOS', 'ANDROID')
)
SELECT
  f.d0 AS cohort_date,
  f.plat AS platform,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.d = f.d0, f.uid, NULL)) AS d0_session,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 2 DAY), f.uid, NULL)) AS d2_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 3 DAY), f.uid, NULL)) AS d3_active,
  COUNT(DISTINCT IF(a.d = DATE_ADD(f.d0, INTERVAL 7 DAY), f.uid, NULL)) AS d7_active
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
WHERE f.ctry = 'Japan'
GROUP BY cohort_date, platform
ORDER BY cohort_date, platform
