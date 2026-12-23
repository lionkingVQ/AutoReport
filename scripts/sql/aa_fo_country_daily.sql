-- Cài mới (first_open) theo NGÀY × nền tảng × nước — Artasy (AA), 03/09–31/10/2026. Không đọc event_params → quét nhỏ.
-- Phục vụ báo cáo Paid Ads tháng (User tổng theo thị trường). GA4 AA xoá bảng sau 60 ngày nên 03/09 là mốc xa nhất.
SELECT PARSE_DATE('%Y%m%d', event_date) AS report_date, platform, geo.country AS country, COUNT(DISTINCT user_pseudo_id) AS new_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031' AND event_name = 'first_open' AND platform IN ('IOS','ANDROID')
GROUP BY 1,2,3 ORDER BY 1,2,4 DESC
