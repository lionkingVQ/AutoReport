WITH fo AS (
  SELECT user_pseudo_id, geo.country AS country,
         MIN(PARSE_DATE('%Y%m%d', event_date)) AS c
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260501' AND '20260908'
    AND event_name = 'first_open'
    AND geo.country IN ('United States','United Kingdom','Canada','Australia','Germany',
      'Philippines','Vietnam','Mexico','Indonesia','France','Saudi Arabia','Netherlands',
      'United Arab Emirates','Israel','Spain')
  GROUP BY 1,2
),
act AS (
  SELECT DISTINCT user_pseudo_id, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260502' AND '20260915'
)
SELECT f.country,
  COUNT(DISTINCT f.user_pseudo_id) AS cohort,
  COUNT(DISTINCT IF(a1.user_pseudo_id IS NOT NULL, f.user_pseudo_id, NULL)) AS d1,
  COUNT(DISTINCT IF(a7.user_pseudo_id IS NOT NULL, f.user_pseudo_id, NULL)) AS d7
FROM fo f
LEFT JOIN act a1 ON a1.user_pseudo_id=f.user_pseudo_id AND a1.d=DATE_ADD(f.c, INTERVAL 1 DAY)
LEFT JOIN act a7 ON a7.user_pseudo_id=f.user_pseudo_id AND a7.d=DATE_ADD(f.c, INTERVAL 7 DAY)
GROUP BY 1
ORDER BY cohort DESC
