-- Artasy (AA): mỗi sự kiện MUA trên GA4 14/05–30/09/2026 (cùng định nghĩa với aa_purchase_moment_paths.sql: paywall_payment_complete bỏ
-- paywall_source='debug', hoặc in_app_purchase; bỏ debug_event=1) — chuỗi sự kiện NGAY SAU lúc mua.
-- Mục đích: tách hai cách giải thích của phép thử "dùng thứ vừa trả tiền" (report onboarding-segment-why-buy 02/10/2026):
--   (a) app tự mở màn tô của tranh vừa mở khoá sau khi thanh toán; (b) user tự quay lại Home/Gallery/My Zone rồi bấm lại tranh đó.
--   * nav_seq: 25 sự kiện đầu tiên trong 600 giây sau lúc mua (bỏ user_engagement + thao tác trong màn tô), dạng
--     tên[:màn | paywall_source | source][<màn trước][#image_id]@mili-giây-sau-mua.
--   * color_fm_scr_view đầu tiên trong 24 giờ sau mua: mili-giây sau mua, source, image_id.
--   * Giữa lúc mua và lần mở màn tô đó: số lượt home/gallery/myzone/collection/search/community scr_view, số lượt bấm tranh
--     (…_pic_click, picture_gift_click, home_collection_click, gallery_unfinished_shortcut_click), paywall_scr_view, paywall_exit_click,
--     screen_view, session_start; screen_view gần lần mở màn tô nhất và screen_view đầu tiên sau mua (màn + màn trước).
-- uid_hash = MD5(user_pseudo_id) — khớp moments_p2 bằng (uid_hash, p_ts). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, platform,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'source') AS src,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS image_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen') AS scr,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen_class') AS scr_class,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_previous_screen') AS prev_scr,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_previous_class') AS prev_class,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name NOT IN ('user_engagement', 'color_fm_tool_use', 'color_fm_color_pick', 'color_fm_zoom', 'color_fm_tool_click',
      'color_fm_zoom_reset_click', 'color_fm_action_undo_click', 'color_fm_action_redo_click', 'color_number_cell_click',
      'color_peek_floating_eyedrop', 'color_peek_floating_resize', 'home_swipe', 'community_swipe', 'community_post_impression')
),
purch AS (
  SELECT uid, ts AS p_ts, d AS p_date, platform, en AS p_event, pw_src AS p_src
  FROM base
  WHERE IFNULL(dbg, 0) != 1 AND ((en = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR en = 'in_app_purchase')
    AND d BETWEEN '2026-05-14' AND '2026-09-30'
),
ev AS (SELECT b.* FROM base b JOIN (SELECT DISTINCT uid FROM purch) USING (uid)),
fc AS (  -- lần mở màn tô đầu tiên trong 24 giờ sau mua
  SELECT p.uid, p.p_ts,
    ARRAY_AGG(STRUCT(e.ts AS ts, e.src AS src, e.image_id AS image_id) ORDER BY e.ts LIMIT 1)[SAFE_OFFSET(0)] AS c
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.en = 'color_fm_scr_view' AND e.ts > p.p_ts AND e.ts <= p.p_ts + 86400000000
  GROUP BY p.uid, p.p_ts
),
mid AS (  -- giữa lúc mua và lần mở màn tô đầu tiên
  SELECT p.uid, p.p_ts,
    COUNTIF(e.en = 'home_scr_view') AS home_views_mid,
    COUNTIF(e.en = 'gallery_scr_view') AS gallery_views_mid,
    COUNTIF(e.en = 'myzone_scr_view') AS myzone_views_mid,
    COUNTIF(e.en = 'collection_scr_view') AS collection_views_mid,
    COUNTIF(e.en IN ('search_src_view', 'search_scr_view')) AS search_views_mid,
    COUNTIF(e.en = 'community_scr_view') AS community_views_mid,
    COUNTIF(ENDS_WITH(e.en, '_pic_click') OR e.en IN ('picture_gift_click', 'home_collection_click', 'gallery_unfinished_shortcut_click')) AS pic_clicks_mid,
    COUNTIF(e.en = 'paywall_scr_view') AS pw_views_mid,
    COUNTIF(e.en = 'paywall_exit_click') AS pw_exits_mid,
    COUNTIF(e.en = 'screen_view') AS screen_views_mid,
    COUNTIF(e.en = 'session_start') AS sessions_mid
  FROM purch p JOIN fc ON fc.uid = p.uid AND fc.p_ts = p.p_ts
  JOIN ev e ON e.uid = p.uid AND e.ts > p.p_ts AND e.ts < fc.c.ts
  GROUP BY p.uid, p.p_ts
),
sv AS (  -- screen_view gần lần mở màn tô nhất (trong khoảng từ lúc mua tới 5 giây sau lần mở)
  SELECT p.uid, p.p_ts,
    ARRAY_AGG(STRUCT(e.ts AS ts, e.scr AS scr, e.scr_class AS scr_class, e.prev_scr AS prev_scr, e.prev_class AS prev_class)
              ORDER BY ABS(e.ts - fc.c.ts) LIMIT 1)[SAFE_OFFSET(0)] AS s
  FROM purch p JOIN fc ON fc.uid = p.uid AND fc.p_ts = p.p_ts
  JOIN ev e ON e.uid = p.uid AND e.en = 'screen_view' AND e.ts > p.p_ts AND e.ts <= fc.c.ts + 5000000
  GROUP BY p.uid, p.p_ts
),
sv1 AS (  -- screen_view đầu tiên trong 600 giây sau mua
  SELECT p.uid, p.p_ts,
    ARRAY_AGG(STRUCT(e.ts AS ts, e.scr AS scr, e.scr_class AS scr_class, e.prev_scr AS prev_scr, e.prev_class AS prev_class)
              ORDER BY e.ts LIMIT 1)[SAFE_OFFSET(0)] AS s
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.en = 'screen_view' AND e.ts > p.p_ts AND e.ts <= p.p_ts + 600000000
  GROUP BY p.uid, p.p_ts
),
seq AS (
  SELECT p.uid, p.p_ts,
    ARRAY_TO_STRING(ARRAY_AGG(CONCAT(
        e.en,
        IFNULL(CONCAT(':', IF(e.en = 'screen_view', COALESCE(e.scr, e.scr_class), COALESCE(e.pw_src, e.src))), ''),
        IF(e.en = 'screen_view' AND COALESCE(e.prev_scr, e.prev_class) IS NOT NULL, CONCAT('<', COALESCE(e.prev_scr, e.prev_class)), ''),
        IF(e.image_id IS NOT NULL, CONCAT('#', e.image_id), ''),
        '@', CAST(DIV(e.ts - p.p_ts, 1000) AS STRING)) ORDER BY e.ts LIMIT 25), '|') AS nav_seq
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.ts > p.p_ts AND e.ts <= p.p_ts + 600000000
  GROUP BY p.uid, p.p_ts
)
SELECT
  TO_HEX(MD5(p.uid)) AS uid_hash, p.p_ts, p.p_date, p.platform, p.p_event, p.p_src,
  SAFE_DIVIDE(fc.c.ts - p.p_ts, 1000) AS ms_to_first_color, fc.c.src AS first_color_source, fc.c.image_id AS first_color_image,
  IFNULL(m.home_views_mid, 0) AS home_views_mid, IFNULL(m.gallery_views_mid, 0) AS gallery_views_mid,
  IFNULL(m.myzone_views_mid, 0) AS myzone_views_mid, IFNULL(m.collection_views_mid, 0) AS collection_views_mid,
  IFNULL(m.search_views_mid, 0) AS search_views_mid, IFNULL(m.community_views_mid, 0) AS community_views_mid,
  IFNULL(m.pic_clicks_mid, 0) AS pic_clicks_mid, IFNULL(m.pw_views_mid, 0) AS pw_views_mid, IFNULL(m.pw_exits_mid, 0) AS pw_exits_mid,
  IFNULL(m.screen_views_mid, 0) AS screen_views_mid, IFNULL(m.sessions_mid, 0) AS sessions_mid,
  sv.s.scr AS color_sv_scr, sv.s.scr_class AS color_sv_class, sv.s.prev_scr AS color_sv_prev_scr, sv.s.prev_class AS color_sv_prev_class,
  SAFE_DIVIDE(sv.s.ts - fc.c.ts, 1000) AS color_sv_ms_from_color,
  sv1.s.scr AS first_sv_scr, sv1.s.scr_class AS first_sv_class, sv1.s.prev_scr AS first_sv_prev_scr, sv1.s.prev_class AS first_sv_prev_class,
  SAFE_DIVIDE(sv1.s.ts - p.p_ts, 1000) AS first_sv_ms,
  q.nav_seq,
  COUNT(*) OVER () AS total_rows
FROM purch p
LEFT JOIN fc ON fc.uid = p.uid AND fc.p_ts = p.p_ts
LEFT JOIN mid m ON m.uid = p.uid AND m.p_ts = p.p_ts
LEFT JOIN sv ON sv.uid = p.uid AND sv.p_ts = p.p_ts
LEFT JOIN sv1 ON sv1.uid = p.uid AND sv1.p_ts = p.p_ts
LEFT JOIN seq q ON q.uid = p.uid AND q.p_ts = p.p_ts
