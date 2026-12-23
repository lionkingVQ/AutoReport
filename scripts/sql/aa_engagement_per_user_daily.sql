-- Mức độ tương tác theo NGÀY — Artasy (AA), Android + iOS mọi thị trường, 03/09–31/10/2026.
-- Mỗi dòng = ngày × nền tảng: người hoạt động (có ≥1 event), số event, số phiên (session_start), tổng thời gian tương tác (engagement_time_msec).
-- Chia sẵn ở bước phân tích: event/user = events ÷ active_users; session/user = sessions ÷ active_users; phút/user = engagement_msec ÷ 60000 ÷ active_users.
-- Chỉ đọc 1 tham số (engagement_time_msec) nên quét nhỏ. GA4 AA xoá bảng sau 60 ngày → 03/09 là mốc xa nhất còn lấy được.
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS report_date,
  platform,
  COUNT(DISTINCT user_pseudo_id) AS active_users,
  COUNT(*) AS events,
  COUNTIF(event_name = 'session_start') AS sessions,
  COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users,
  SUM(IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0)) AS engagement_msec
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031'
  AND platform IN ('IOS', 'ANDROID')
GROUP BY 1, 2
ORDER BY 1, 2
