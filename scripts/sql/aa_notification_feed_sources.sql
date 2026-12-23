-- Artasy (AA): nguồn vào màn chi tiết bài đăng cộng đồng và nguồn vào màn Community, theo NGÀY × nền tảng.
-- view_post_source = notification nghĩa là bấm từ danh sách thông báo trong app; community_source = noti_open nghĩa là mở từ push.
-- Cột events = số lượt, users = số user_pseudo_id khác nhau. Cửa sổ cố định 14/05/2026–01/10/2026; loại dòng debug_event.
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS d,
  platform,
  event_name,
  COALESCE(
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'view_post_source'),
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'community_source'),
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'profile_source')
  ) AS source,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
  AND event_name IN ('community_post_detail_view', 'community_post_view', 'community_scr_view', 'community_profile_view')
  AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
GROUP BY d, platform, event_name, source
ORDER BY d, platform, event_name
