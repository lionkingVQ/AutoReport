-- MA (Mazii) · số user hoạt động THEO TUẦN (distinct, KHÔNG cộng DAU) · CHỈ Nhật Bản · tách iOS / Android.
-- Tuần Thứ Hai → Chủ nhật (DATE_TRUNC WEEK(MONDAY)). User hoạt động = có session_start trong tuần.
SELECT
  DATE_TRUNC(PARSE_DATE('%Y%m%d', event_date), WEEK(MONDAY)) AS week_start,
  platform,
  COUNT(DISTINCT user_pseudo_id) AS wau_session,
  COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users_first_open
FROM `handy-platform-656.analytics_151427231.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261103'
  AND platform IN ('IOS', 'ANDROID')
  AND geo.country = 'Japan'
  AND event_name IN ('session_start', 'first_open')
GROUP BY week_start, platform
ORDER BY week_start, platform
