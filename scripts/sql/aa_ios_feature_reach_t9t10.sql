-- Độ phủ tính năng trên iOS — Artasy (AA): số user duy nhất dùng từng tính năng trong kỳ ÷ số user hoạt động của kỳ. T9 = 05–30/09/2026, T10 = 01–31/10/2026.
-- Mỗi dòng = kỳ × tính năng: users = user iOS duy nhất có ≥1 event thuộc tính năng đó; base = user iOS duy nhất có ≥1 event bất kỳ; color_users = user có ≥1 color_fm_session_end.
-- Không đọc event_params → quét nhỏ.
WITH e AS (
  SELECT
    CASE WHEN _TABLE_SUFFIX BETWEEN '20260905' AND '20260930' THEN 'T9' ELSE 'T10' END AS period,
    user_pseudo_id AS uid, event_name
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE (_TABLE_SUFFIX BETWEEN '20260905' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261001' AND '20261031') AND platform = 'IOS'
),
f AS (
  SELECT period, uid,
    CASE
      WHEN event_name = 'color_peek_icon_click' THEN 'Color Peek'
      WHEN event_name = 'color_fm_session_end' THEN 'Tô tranh (hoàn tất một phiên)'
      WHEN event_name = 'color_fm_zoom' THEN 'Zoom khi tô'
      WHEN event_name = 'color_fm_action_undo_click' THEN 'Hoàn tác'
      WHEN event_name = 'color_fm_palette_scr_view' THEN 'Bảng màu'
      WHEN event_name = 'color_fm_palette_color_add' THEN 'Thêm màu vào bảng'
      WHEN event_name = 'color_appearance_scr_view' THEN 'Tuỳ chỉnh màu (appearance)'
      WHEN event_name = 'music_mood_play' THEN 'Nhạc nền khi tô'
      WHEN event_name = 'gallery_scr_view' THEN 'Gallery'
      WHEN event_name = 'community_scr_view' THEN 'Cộng đồng'
      WHEN event_name = 'collection_scr_view' THEN 'Collection'
      WHEN event_name = 'myzone_scr_view' THEN 'My Zone'
      WHEN event_name = 'search_click' THEN 'Tìm kiếm'
      WHEN event_name = 'home_swipe' THEN 'Vuốt Home'
      WHEN event_name = 'paywall_scr_view' THEN 'Paywall'
    END AS feat
  FROM e
)
SELECT f.period, f.feat, COUNT(DISTINCT f.uid) AS users,
  (SELECT COUNT(DISTINCT uid) FROM e WHERE e.period = f.period) AS base,
  (SELECT COUNT(DISTINCT uid) FROM e WHERE e.period = f.period AND e.event_name = 'color_fm_session_end') AS color_users
FROM f WHERE f.feat IS NOT NULL GROUP BY 1, 2 ORDER BY 1, 3 DESC
