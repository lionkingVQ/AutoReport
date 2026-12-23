-- MA (Mazii) · thời gian tương tác (engagement_time_msec) nằm ở event nào · CHỈ Nhật Bản · iOS / Android.
-- Dùng để biết bước nhảy thời gian tương tác/event mới (screen_view, ad_impression…) đến từ bản app nào, và có gắn
-- thời gian tương tác mới hay không. 2 ngày: 27/10 (trước nấc) và 28/10 (sau nấc).
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS report_date,
  platform,
  app_info.version AS app_version,
  event_name,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users,
  SUM(IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0)) AS eng_msec
FROM `handy-platform-656.analytics_151427231.events_*`
WHERE _TABLE_SUFFIX IN ('20261027', '20261028')
  AND platform IN ('IOS', 'ANDROID')
  AND geo.country = 'Japan'
  AND event_name IN ('screen_view', 'ad_impression', 'DictScr_Performance', 'user_engagement', 'ad_session_summary', 'session_start')
GROUP BY report_date, platform, app_version, event_name
HAVING COUNT(*) >= 500
ORDER BY report_date, platform, events DESC
