-- UA Daily Report (AA): mức tương tác theo NGÀY × nền tảng × vùng, 8 ngày gần nhất (cửa sổ tính từ CURRENT_DATE → chạy hằng ngày không cần sửa).
-- region = US (chiến dịch đang chạy US) | OTHER | ALL (GROUPING SETS: user đếm duy nhất trên cả hai nhóm, không cộng tay).
-- active_users = user có ≥1 event; events = tổng event; sessions = session_start; engagement_msec = Σ engagement_time_msec (ĐÂY là "duration").
-- Chia ở bước dựng email: event/user = events ÷ active_users · session/user = sessions ÷ active_users · phút/user = engagement_msec ÷ 60000 ÷ active_users.
-- Chỉ đọc 1 tham số event_params → quét nhỏ. Android + iOS mọi thị trường (khớp aa_engagement_per_user_daily.sql).
SELECT report_date, platform, IFNULL(region, 'ALL') AS region, active_users, events, sessions, new_users, engagement_msec
FROM (
SELECT
  report_date,
  platform,
  region,
  COUNT(DISTINCT user_pseudo_id) AS active_users,
  COUNT(*) AS events,
  COUNTIF(event_name = 'session_start') AS sessions,
  COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users,
  SUM(msec) AS engagement_msec
FROM (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS report_date,
    platform,
    IF(geo.country = 'United States', 'US', 'OTHER') AS region,
    user_pseudo_id,
    event_name,
    IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0) AS msec
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 8 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
    AND platform IN ('IOS', 'ANDROID')
)
GROUP BY GROUPING SETS ((report_date, platform, region), (report_date, platform))
)
ORDER BY 1, 2, 3
