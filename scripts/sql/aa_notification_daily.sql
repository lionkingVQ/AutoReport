-- Artasy (AA): sự kiện thông báo theo NGÀY × nền tảng × loại event × giá trị tham số.
-- Gồm: noti_permission (value allow / not allow), notification_receive (Firebase, chỉ Android), notification_open,
-- notification_dismiss (chỉ Android; có message_name/label khi là tin từ Firebase composer), notification_foreground,
-- community_noti_scr_view / community_noti_click (màn danh sách noti trong app).
-- Cột events = số lượt, users = số user_pseudo_id khác nhau trong ngày. Cột total_rows để kiểm không bị cắt.
-- Cửa sổ cố định 14/05/2026–01/10/2026 (đổi _TABLE_SUFFIX để lấy kỳ khác); loại dòng debug_event.
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS d,
  platform,
  event_name,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'value') AS v,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'message_name') AS message_name,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'label') AS label,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'message_type') AS message_type,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS user_type,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users,
  COUNT(*) OVER () AS total_rows
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
  AND event_name IN (
    'noti_permission', 'notification_receive', 'notification_open', 'notification_dismiss', 'notification_foreground',
    'community_noti_scr_view', 'community_noti_click'
  )
  AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
GROUP BY d, platform, event_name, v, message_name, label, message_type, user_type
ORDER BY d, platform, event_name
