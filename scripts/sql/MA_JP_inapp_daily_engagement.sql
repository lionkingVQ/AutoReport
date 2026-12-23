-- MA (Mazii) · chỉ số in-app chung · CHỈ Nhật Bản (geo.country = 'Japan') · tách iOS / Android.
-- Mỗi dòng = ngày × nền tảng. "User hoạt động" = user có session_start trong ngày (KHÔNG dùng "có event bất kỳ"
-- vì notification_receive làm phồng số user); users_any_event / users_home giữ lại chỉ để đối chiếu.
-- Event/user và thời gian tương tác chỉ tính trên các user có session_start trong ngày (cùng tập với mẫu số).
-- engagement_time_msec = thời gian tương tác GA4 (ms), cộng trên mọi event của user-ngày.
-- GA4 MA chỉ giữ bảng ngày ~60 ngày (05/09/2026 là bảng xa nhất còn lại khi chạy).
WITH ud AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS d,
    platform,
    user_pseudo_id AS uid,
    COUNTIF(event_name = 'session_start') AS sessions,
    COUNT(*) AS events,
    COUNTIF(event_name = 'notification_receive') AS notif_events,
    LOGICAL_OR(event_name = 'HomeScr_Show') AS has_home,
    LOGICAL_OR(event_name = 'first_open') AS has_fo,
    SUM(IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0)) AS eng_msec
  FROM `handy-platform-656.analytics_151427231.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261103'
    AND platform IN ('IOS', 'ANDROID')
    AND geo.country = 'Japan'
  GROUP BY d, platform, uid
)
SELECT
  d AS report_date,
  platform,
  COUNT(*) AS users_any_event,
  COUNTIF(sessions > 0) AS users_session,
  COUNTIF(has_home) AS users_home,
  COUNTIF(has_fo) AS new_users_first_open,
  SUM(IF(sessions > 0, sessions, 0)) AS sessions,
  SUM(IF(sessions > 0, events, 0)) AS events_session_users,
  SUM(IF(sessions > 0, events - notif_events, 0)) AS events_excl_notif_session_users,
  SUM(IF(sessions > 0, eng_msec, 0)) AS eng_msec_session_users
FROM ud
GROUP BY report_date, platform
ORDER BY report_date, platform
