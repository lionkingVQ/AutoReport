-- MA (Mazii) · tìm event nào làm event/user đổi · CHỈ Nhật Bản · tách iOS / Android.
-- Mỗi dòng = ngày × nền tảng × event_name: số event + số user có event đó (chỉ giữ event ≥ 300 lượt/ngày/nền tảng).
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS report_date,
  platform,
  event_name,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users
FROM `handy-platform-656.analytics_151427231.events_*`
WHERE _TABLE_SUFFIX IN ('20260929', '20261006', '20261013', '20261019', '20261020', '20261027', '20261028', '20261103')
  AND platform IN ('IOS', 'ANDROID')
  AND geo.country = 'Japan'
GROUP BY report_date, platform, event_name
HAVING COUNT(*) >= 300
ORDER BY report_date, platform, events DESC
