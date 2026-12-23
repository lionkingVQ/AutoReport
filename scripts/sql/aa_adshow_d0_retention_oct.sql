-- Quảng cáo trong app (ad_show) × retention D1 của cohort cài mới — Artasy (AA), Android + iOS, cohort 06/10–31/10/2026, quan sát tới 03/11.
-- Mỗi dòng = ngày cài (d0) × nền tảng × có/không thấy ad_show trong ngày d0: số cài mới, số còn dùng D1 (có session_start đúng d0+1), số lượt ad_show ngày d0.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, platform, event_name
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261103' AND platform IN ('IOS','ANDROID')
    AND event_name IN ('first_open','ad_show','session_start')
),
fo AS (SELECT uid, MIN(d) AS d0, ANY_VALUE(platform) AS plat FROM ev WHERE event_name='first_open' AND d BETWEEN DATE '2026-10-06' AND DATE '2026-11-02' GROUP BY uid)
SELECT f.d0, f.plat,
  COUNT(DISTINCT IF(a.uid IS NOT NULL, f.uid, NULL)) AS new_ad_d0,
  COUNT(DISTINCT IF(a.uid IS NOT NULL AND s.uid IS NOT NULL, f.uid, NULL)) AS d1_ad_d0,
  COUNT(DISTINCT IF(a.uid IS NULL, f.uid, NULL)) AS new_noad_d0,
  COUNT(DISTINCT IF(a.uid IS NULL AND s.uid IS NOT NULL, f.uid, NULL)) AS d1_noad_d0
FROM fo f
LEFT JOIN (SELECT DISTINCT uid, d FROM ev WHERE event_name='ad_show') a ON a.uid=f.uid AND a.d=f.d0
LEFT JOIN (SELECT DISTINCT uid, d FROM ev WHERE event_name='session_start') s ON s.uid=f.uid AND s.d=DATE_ADD(f.d0, INTERVAL 1 DAY)
GROUP BY 1,2 ORDER BY 1,2
