-- Cài mới (first_open) từ UAC (traffic_source google / cpc) theo NGÀY × nền tảng × nước — Artasy (AA), 03/09–31/10/2026. Không đọc event_params.
SELECT PARSE_DATE('%Y%m%d', event_date) AS report_date, platform, geo.country AS country, COUNT(DISTINCT user_pseudo_id) AS new_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031' AND event_name = 'first_open' AND platform IN ('IOS','ANDROID')
  AND traffic_source.source = 'google' AND traffic_source.medium = 'cpc'
GROUP BY 1,2,3 ORDER BY 1,2,4 DESC
