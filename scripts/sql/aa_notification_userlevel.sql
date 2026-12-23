-- Artasy (AA): dòng sự kiện mức USER phục vụ đo phản hồi sau thông báo (Android: notification_receive → quay lại app trong cửa sổ N phút),
-- và so sánh nhóm cho phép / không cho phép thông báo. uid_hash = MD5(user_pseudo_id). KHÔNG commit file kết quả (dữ liệu mức người dùng).
-- Sự kiện lấy: thông báo (receive/open/dismiss/foreground), noti_permission (value), session_start, first_open.
-- Cột: ts = event_timestamp (micro giây UTC), uft = user_first_touch_timestamp, tzo = lệch múi giờ thiết bị (giây).
-- Cửa sổ cố định 14/05/2026–01/10/2026; loại dòng debug_event.
SELECT
  TO_HEX(MD5(user_pseudo_id)) AS uid_hash,
  platform,
  geo.country AS country,
  device.category AS dev_cat,
  event_name,
  event_timestamp AS ts,
  user_first_touch_timestamp AS uft,
  device.time_zone_offset_seconds AS tzo,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'value') AS v,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'message_name') AS message_name,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS user_type,
  (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS ga_session_id,
  (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_number') AS ga_session_number,
  app_info.version AS app_version
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
  AND event_name IN (
    'notification_receive', 'notification_open', 'notification_dismiss', 'notification_foreground',
    'noti_permission', 'session_start', 'first_open'
  )
  AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
