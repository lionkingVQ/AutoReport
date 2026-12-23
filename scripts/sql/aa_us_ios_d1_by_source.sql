-- Retention D1 của cohort cài mới US iOS theo nguồn (traffic_source tại first_open) — Artasy (AA), cohort 05/09–31/10/2026, quan sát tới 03/11.
-- Mỗi dòng = kỳ (T9 05–30/09, T10 06–31/10) × nguồn/medium: số cài mới, số còn dùng D1 (có session_start đúng d0+1).
WITH fo AS (
  SELECT user_pseudo_id AS uid, MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
         ANY_VALUE(traffic_source.source) AS src, ANY_VALUE(traffic_source.medium) AS med
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261031' AND event_name='first_open'
    AND platform='IOS' AND geo.country='United States'
  GROUP BY uid
),
s AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260906' AND '20261103' AND event_name='session_start' AND platform='IOS'
)
SELECT
  CASE WHEN f.d0 BETWEEN DATE '2026-09-05' AND DATE '2026-09-30' THEN 'T9'
       WHEN f.d0 BETWEEN DATE '2026-10-06' AND DATE '2026-10-31' THEN 'T10' END AS period,
  IFNULL(f.src,'(null)') AS src, IFNULL(f.med,'(null)') AS med,
  COUNT(*) AS new_users,
  COUNTIF(s.uid IS NOT NULL) AS d1_active
FROM fo f LEFT JOIN s ON s.uid=f.uid AND s.d=DATE_ADD(f.d0, INTERVAL 1 DAY)
WHERE f.d0 BETWEEN DATE '2026-09-05' AND DATE '2026-09-30' OR f.d0 BETWEEN DATE '2026-10-06' AND DATE '2026-10-31'
GROUP BY 1,2,3 HAVING new_users >= 30 ORDER BY 1, new_users DESC
