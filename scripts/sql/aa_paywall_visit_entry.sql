-- Artasy (AA): người dùng ĐANG Ở ĐÂU ngay trước mỗi lượt xem paywall — user mới, 7 ngày đầu (d0..d0+7), cohort giống aa_paywall_visits_atrisk.sql.
-- Mục đích (report onboarding-segment-why-buy, Leader hỏi 03/10/2026 "40% đơn đầu gắn với thứ cụ thể thì do trải nghiệm nào trong app"):
--   so lượt bấm vào tranh / công cụ bị khoá CÓ mua với KHÔNG mua theo nơi bấm (Home, thư viện theo chủ đề, bộ sưu tập, tìm kiếm, màn tô…).
-- Một dòng = một paywall_scr_view (mọi paywall_source) — khớp visits_atrisk bằng (uid_hash, visit_ts).
--   * nav_*: sự kiện điều hướng / thao tác gần nhất TRƯỚC lượt xem (bỏ sự kiện ồn như aa_paywall_visits_atrisk.sql, mọi paywall_*, popup_view,
--     screen_view tự thu, session_start, first_open, app_update, os_update, notification_receive), kèm tham số chính
--     (type của gallery_scr_view; source của collection_scr_view / color_fm_scr_view; community_source; gift_kind; collection_id) và số giây trước lượt xem.
--   * scr_*: màn *_scr_view / search_src_view gần nhất trước lượt xem (không tính paywall_scr_view).
--   * gal_*: gallery_scr_view gần nhất (type = tab thư viện: all, for you, collection, new, cute, creatures…).
--   * col_*: collection_scr_view gần nhất (source + collection_id).
--   * fm_open_sec / fm_end_sec: giây từ color_fm_scr_view / color_fm_session_end gần nhất — lượt xem nằm trong màn tô khi fm_open_sec < fm_end_sec
--     hoặc chưa có end sau lần mở.
-- Mọi khoảng cách tính bằng giây trước lượt xem; không cắt cửa sổ trong SQL (phân tích tự đặt ngưỡng). Bỏ debug_event = 1.
-- uid_hash = MD5(user_pseudo_id). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'source') AS src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'community_source') AS csrc,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'gift_kind') AS gift_kind,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'collection_id') AS collection_id,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS image_id,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name NOT IN ('color_fm_tool_use', 'color_fm_color_pick', 'color_fm_zoom', 'color_fm_action_undo_click', 'color_fm_action_redo_click',
      'color_fm_tool_click', 'color_fm_zoom_reset_click', 'home_swipe', 'community_post_impression', 'home_banner_view', 'picture_gift_impression',
      'community_swipe', 'color_peek_floating_eyedrop', 'color_peek_floating_resize', 'color_number_cell_click', 'screen_view', 'user_engagement',
      'paywall_intro_offer_shown', 'paywall_video_playtime')
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0
  FROM base WHERE en = 'first_open' GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
ev AS (
  SELECT e.uid, e.en, e.ts, e.pw_src, e.ptype, e.src, e.csrc, e.gift_kind, e.collection_id, e.image_id
  FROM base e JOIN cohort c USING (uid)
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY) AND IFNULL(e.dbg, 0) != 1
),
x AS (
  SELECT *,
    (NOT STARTS_WITH(en, 'paywall_') AND en NOT IN ('popup_view', 'session_start', 'first_open', 'app_update', 'os_update', 'notification_receive')) AS is_nav,
    ((ENDS_WITH(en, '_scr_view') OR en = 'search_src_view') AND en != 'paywall_scr_view') AS is_scr,
    COALESCE(IF(en = 'gallery_scr_view', ptype, NULL), src, csrc, gift_kind, ptype) AS p
  FROM ev
),
y AS (
  SELECT *,
    LAST_VALUE(IF(is_nav, STRUCT(en AS en, ts AS ts, p AS p, collection_id AS cid), NULL) IGNORE NULLS) OVER w AS nav,
    LAST_VALUE(IF(is_scr, STRUCT(en AS en, ts AS ts, p AS p), NULL) IGNORE NULLS) OVER w AS scr,
    LAST_VALUE(IF(en = 'gallery_scr_view', STRUCT(ts AS ts, ptype AS p), NULL) IGNORE NULLS) OVER w AS gal,
    LAST_VALUE(IF(en = 'collection_scr_view', STRUCT(ts AS ts, src AS p, collection_id AS cid), NULL) IGNORE NULLS) OVER w AS col,
    LAST_VALUE(IF(en = 'color_fm_scr_view', ts, NULL) IGNORE NULLS) OVER w AS fm_open_ts,
    LAST_VALUE(IF(en = 'color_fm_session_end', ts, NULL) IGNORE NULLS) OVER w AS fm_end_ts
  FROM x
  WINDOW w AS (PARTITION BY uid ORDER BY ts, en ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING)
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  ts AS visit_ts,
  pw_src, image_id, collection_id AS pw_collection_id,
  nav.en AS nav_en, nav.p AS nav_param, nav.cid AS nav_collection_id, SAFE_DIVIDE(ts - nav.ts, 1e6) AS nav_sec,
  scr.en AS scr_en, scr.p AS scr_param, SAFE_DIVIDE(ts - scr.ts, 1e6) AS scr_sec,
  gal.p AS gal_type, SAFE_DIVIDE(ts - gal.ts, 1e6) AS gal_sec,
  col.p AS col_src, col.cid AS col_id, SAFE_DIVIDE(ts - col.ts, 1e6) AS col_sec,
  SAFE_DIVIDE(ts - fm_open_ts, 1e6) AS fm_open_sec,
  SAFE_DIVIDE(ts - fm_end_ts, 1e6) AS fm_end_sec,
  COUNT(*) OVER () AS total_rows
FROM y
WHERE en = 'paywall_scr_view'
