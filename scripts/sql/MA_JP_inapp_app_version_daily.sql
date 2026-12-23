-- MA (Mazii) · phiên bản app của user hoạt động (có session_start) theo ngày · CHỈ Nhật Bản · tách iOS / Android.
-- Dùng để đối chiếu các ngày event/user hoặc thời gian tương tác đổi nấc với ngày bản app mới lên.
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS report_date,
  platform,
  app_info.version AS app_version,
  COUNT(DISTINCT user_pseudo_id) AS users_session,
  COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users
FROM `handy-platform-656.analytics_151427231.events_*`
WHERE _TABLE_SUFFIX IN ('20260929', '20261006', '20261013', '20261019', '20261020', '20261027', '20261028', '20261103')
  AND platform IN ('IOS', 'ANDROID')
  AND geo.country = 'Japan'
  AND event_name IN ('session_start', 'first_open')
GROUP BY report_date, platform, app_version
HAVING COUNT(DISTINCT user_pseudo_id) >= 20
ORDER BY report_date, platform, users_session DESC
