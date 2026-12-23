-- Số event và số user theo event_name × nền tảng × kỳ (T9 = 03–30/09, T10 = 01–31/10/2026) — Artasy (AA). Không đọc event_params.
-- Phục vụ báo cáo tháng 10: event nào làm event/user giảm. GA4 AA xoá bảng sau 60 ngày nên 03/09 là mốc xa nhất.
SELECT IF(event_date <= '20260930', 'T9', 'T10') AS period, platform, event_name,
  COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031' AND platform IN ('IOS','ANDROID')
GROUP BY 1,2,3 ORDER BY 1,2,4 DESC
