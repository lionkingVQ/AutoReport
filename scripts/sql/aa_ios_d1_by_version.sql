-- Retention D1 của cohort cài mới iOS theo phiên bản app (app_info.version tại first_open) — Artasy (AA), cohort 05/09–31/10/2026, quan sát tới 03/11.
-- Mỗi dòng = tuần cài (thứ Hai) × phiên bản: số cài mới, số còn dùng D1 (có session_start đúng d0+1). Chỉ iOS, mọi thị trường; cột US_new = số cài mới ở Mỹ.
WITH fo AS (
  SELECT user_pseudo_id AS uid, MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
         ANY_VALUE(app_info.version) AS ver, ANY_VALUE(geo.country) AS country
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261031' AND event_name='first_open' AND platform='IOS'
  GROUP BY uid
),
s AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260906' AND '20261103' AND event_name='session_start' AND platform='IOS'
)
SELECT DATE_TRUNC(f.d0, WEEK(MONDAY)) AS wk, f.ver, COUNT(*) AS new_users, COUNTIF(f.country='United States') AS us_new,
       COUNTIF(s.uid IS NOT NULL) AS d1_active
FROM fo f LEFT JOIN s ON s.uid=f.uid AND s.d=DATE_ADD(f.d0, INTERVAL 1 DAY)
WHERE f.d0 BETWEEN DATE '2026-09-05' AND DATE '2026-10-31'
GROUP BY 1,2 HAVING new_users >= 100 ORDER BY 1,3 DESC
