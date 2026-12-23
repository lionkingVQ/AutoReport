-- Cài mới (first_open) theo NGÀY × nền tảng × nguồn/medium (traffic_source) — Artasy (AA), 03/09–31/10/2026. Không đọc event_params.
-- `google / cpc` = UAC. GA4 AA xoá bảng sau 60 ngày nên 03/09 là mốc xa nhất.
SELECT PARSE_DATE('%Y%m%d', event_date) AS report_date, platform, IFNULL(traffic_source.source,'(none)') AS src, IFNULL(traffic_source.medium,'(none)') AS medium, COUNT(DISTINCT user_pseudo_id) AS new_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031' AND event_name = 'first_open' AND platform IN ('IOS','ANDROID')
GROUP BY 1,2,3,4 ORDER BY 1,2,5 DESC
