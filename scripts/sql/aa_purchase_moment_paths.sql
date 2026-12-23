-- Artasy (AA): mỗi sự kiện MUA trên GA4 (paywall_payment_complete / in_app_purchase, bỏ debug), 14/05–30/09/2026 — kèm ngữ cảnh
-- tới đúng lúc mua để phân loại "khoảnh khắc mua" và đối chiếu với đơn đầu của admin DB (nối bằng dbid_hash).
--   * Lượt chốt = lượt paywall_scr_view cuối cùng trong 600 giây trước sự kiện mua: nguồn, type, image_id, palette_id, brush_type, collection_id.
--   * Tính đến lúc mua: thời gian từ first_open (null nếu first_open trước 14/05 → left_censored), số lượt paywall / thoát / bấm nâng cấp,
--     phiên tô (có thao tác, tô xong), phút tô, quà, cộng đồng; phiên tự dựng theo nghỉ > 30 phút (sự kiện ồn gộp theo 30 giây).
--   * 12 sự kiện có nghĩa gần nhất trước lúc mua (tên[:nguồn]@giây trước mua).
--   * Trong lượt chốt → mua: số lượt chọn gói, gói đã chọn, thời gian xem video, ưu đãi có hiện.
--   * 24 giờ SAU lúc mua: phiên tô có thao tác, phút tô, tranh tô đầu tiên, có tô đúng image_id của lượt chốt không,
--     các brush_type đã dùng, có mở bộ sưu tập / Color Peek / canvas trắng không.
-- uid_hash = MD5(user_pseudo_id); dbid_hash = MD5(user_id). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, user_id AS dbid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft, platform, device.category AS dev, geo.country AS country, app_info.version AS ver,
    device.time_zone_offset_seconds AS tzo,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS image_id,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'palette_id') AS palette_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'brush_type') AS brush_type,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'collection_id') AS collection_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'package') AS package,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'product_id') AS product_id,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'price') AS price_micros,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'original_price') AS original_price_micros,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'price_is_discounted') AS price_is_discounted,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'currency') AS currency,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'purchased_with_intro') AS purchased_with_intro,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'intro_offer_type') AS intro_offer_type,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
    AND platform IN ('IOS', 'ANDROID')
),
buyers AS (
  SELECT DISTINCT uid FROM base
  WHERE IFNULL(dbg, 0) != 1 AND ((en = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR en = 'in_app_purchase')
    AND d BETWEEN '2026-05-14' AND '2026-09-30'
),
ev AS (SELECT b.*, b.en IN UNNEST(['color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click','color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view','picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize','color_number_cell_click','screen_view','user_engagement','paywall_intro_offer_shown','paywall_video_playtime']) AS is_noise FROM base b JOIN buyers USING (uid)),
-- luồng sự kiện để dựng phiên: sự kiện ồn gộp theo 30 giây
stream AS (
  SELECT uid, MIN(ts) AS ts, en, COUNT(*) AS n FROM ev WHERE is_noise GROUP BY uid, en, DIV(ts, 30000000)
  UNION ALL
  SELECT uid, ts, en, 1 AS n FROM ev WHERE NOT is_noise
),
sess AS (
  SELECT uid, ts, en,
         SUM(IF(prev_ts IS NULL OR ts - prev_ts > 1800000000, 1, 0)) OVER (PARTITION BY uid ORDER BY ts, en) AS sess_no
  FROM (SELECT uid, ts, en, LAG(ts) OVER (PARTITION BY uid ORDER BY ts, en) AS prev_ts FROM stream)
),
sess_start AS (SELECT uid, sess_no, MIN(ts) AS s_ts FROM sess GROUP BY 1, 2),
purch AS (
  SELECT uid, ts AS p_ts, en AS p_event, d AS p_date, dbid, platform, dev, country, ver, tzo, pw_src AS p_src, package AS p_package,
         product_id, price_micros, original_price_micros, price_is_discounted, currency, purchased_with_intro, intro_offer_type, utype AS p_user_type
  FROM ev
  WHERE IFNULL(dbg, 0) != 1 AND ((en = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR en = 'in_app_purchase')
    AND d BETWEEN '2026-05-14' AND '2026-09-30'
),
fo AS (SELECT uid, MIN(ts) AS fo_ts, MIN(uft) AS uft0 FROM ev WHERE en = 'first_open' GROUP BY uid),
umap AS (
  SELECT uid, ARRAY_AGG(dbid ORDER BY n DESC, dbid LIMIT 1)[OFFSET(0)] AS dbid_mode
  FROM (SELECT uid, dbid, COUNT(*) AS n FROM ev WHERE dbid IS NOT NULL GROUP BY 1, 2) GROUP BY uid
),
pv AS (  -- mọi lượt xem paywall của người mua
  SELECT uid, ts AS v_ts, pw_src AS v_src, ptype AS v_type, image_id AS v_image, palette_id AS v_palette, brush_type AS v_brush, collection_id AS v_collection
  FROM ev WHERE en = 'paywall_scr_view'
),
pw AS (  -- lượt chốt: lượt xem cuối cùng trong 600 giây trước lúc mua
  SELECT p.uid, p.p_ts, ARRAY_AGG(STRUCT(v.v_ts, v.v_src, v.v_type, v.v_image, v.v_palette, v.v_brush, v.v_collection) ORDER BY v.v_ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS cv,
         COUNTIF(v.v_ts BETWEEN p.p_ts - 1800000000 AND p.p_ts) AS views_30min
  FROM purch p LEFT JOIN pv v ON v.uid = p.uid AND v.v_ts BETWEEN p.p_ts - 1800000000 AND p.p_ts
  GROUP BY p.uid, p.p_ts
),
before AS (
  SELECT p.uid, p.p_ts,
    COUNTIF(e.en = 'paywall_scr_view') AS pw_views_before,
    COUNTIF(e.en = 'paywall_exit_click') AS pw_exits_before,
    COUNTIF(e.en = 'paywall_upgrade_click') AS pw_upgrades_before,
    COUNTIF(e.en = 'color_fm_session_end') AS color_sessions_before,
    COUNTIF(e.en = 'color_fm_session_end' AND UPPER(e.has_action) IN ('TRUE', '1')) AS color_sessions_action_before,
    COUNTIF(e.en = 'color_fm_session_end' AND UPPER(e.is_completed) IN ('TRUE', '1')) AS completed_before,
    ROUND(SUM(IF(e.en = 'color_fm_session_end', e.dur, 0)) / 60, 2) AS color_min_before,
    COUNTIF(e.en = 'color_fm_tool_use') AS strokes_before,
    COUNTIF(e.en = 'community_scr_view') AS community_views_before,
    COUNTIF(e.en = 'picture_gift_click') AS gift_clicks_before,
    COUNTIF(e.en = 'session_start') AS sessions_before,
    COUNTIF(e.en IN ('paywall_payment_complete', 'in_app_purchase') AND IFNULL(e.dbg, 0) != 1 AND IFNULL(e.pw_src, '') != 'debug') AS purchase_events_before,
    ARRAY_TO_STRING(ARRAY_AGG(IF(e.is_noise OR e.en = 'session_start', NULL,
        CONCAT(e.en, IF(e.pw_src IS NULL, '', CONCAT(':', e.pw_src)), '@', CAST(DIV(p.p_ts - e.ts, 1000000) AS STRING))) IGNORE NULLS ORDER BY e.ts DESC LIMIT 12), '|') AS last12
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.ts < p.p_ts
  GROUP BY p.uid, p.p_ts
),
during AS (  -- từ lượt chốt tới lúc mua
  SELECT p.uid, p.p_ts,
    COUNTIF(e.en = 'paywall_package_click') AS package_clicks,
    ARRAY_TO_STRING(ARRAY_AGG(IF(e.en = 'paywall_package_click', e.package, NULL) IGNORE NULLS ORDER BY e.ts), '>') AS packages_clicked,
    COUNTIF(e.en = 'paywall_upgrade_click') AS upgrade_clicks,
    COUNTIF(e.en IN ('paywall_video_playtime', 'paywall_video_continue_click')) AS video_events,  -- sửa 02/10/2026: chỉ đếm playtime thì ra 0 ở cả 814 đơn đã neo, trong khi 12 sự kiện trước mua có continue_click
    COUNTIF(e.en = 'paywall_intro_offer_shown') > 0 AS intro_shown
  FROM purch p JOIN pw ON pw.uid = p.uid AND pw.p_ts = p.p_ts
  JOIN ev e ON e.uid = p.uid AND e.ts BETWEEN IFNULL(pw.cv.v_ts, p.p_ts) AND p.p_ts
  GROUP BY p.uid, p.p_ts
),
after AS (
  SELECT p.uid, p.p_ts,
    COUNTIF(e.en = 'color_fm_session_end' AND UPPER(e.has_action) IN ('TRUE', '1')) AS color_sessions_action_24h,
    ROUND(SUM(IF(e.en = 'color_fm_session_end', e.dur, 0)) / 60, 2) AS color_min_24h,
    COUNTIF(e.en = 'color_fm_session_end' AND UPPER(e.is_completed) IN ('TRUE', '1')) AS completed_24h,
    ARRAY_AGG(IF(e.en = 'color_fm_scr_view', e.image_id, NULL) IGNORE NULLS ORDER BY e.ts LIMIT 1)[SAFE_OFFSET(0)] AS first_image_after,
    STRING_AGG(DISTINCT IF(e.en = 'color_fm_session_end' AND UPPER(e.has_action) IN ('TRUE', '1'), e.image_id, NULL), '|') AS images_action_24h,
    STRING_AGG(DISTINCT IF(e.en = 'color_fm_session_end', e.image_id, NULL), '|') AS images_any_24h,
    SUM(IF(e.en = 'color_fm_session_end', e.dur, 0)) AS _dur_all,
    STRING_AGG(DISTINCT IF(e.en IN ('color_fm_tool_use', 'color_fm_tool_click'), e.brush_type, NULL), '|') AS brushes_24h,
    STRING_AGG(DISTINCT IF(e.en = 'collection_scr_view', e.collection_id, NULL), '|') AS collections_24h,
    COUNTIF(e.en IN ('color_peek_icon_click', 'color_peek_scr_view')) > 0 AS color_peek_24h,
    COUNTIF(e.en IN ('blank_canvas_scr_view', 'blank_canvas_first_stroke')) > 0 AS blank_canvas_24h,
    COUNTIF(e.en = 'session_start') AS sessions_24h
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.ts > p.p_ts AND e.ts <= p.p_ts + 86400000000
  GROUP BY p.uid, p.p_ts
),
img_dur AS (  -- phút tô đúng tranh của lượt chốt trong 24 giờ sau mua
  SELECT p.uid, p.p_ts, ROUND(SUM(IF(e.en = 'color_fm_session_end' AND e.image_id = pw.cv.v_image, e.dur, 0)) / 60, 2) AS min_on_cv_image_24h,
         COUNTIF(e.en = 'color_fm_session_end' AND e.image_id = pw.cv.v_image AND UPPER(e.has_action) IN ('TRUE', '1')) AS action_sessions_on_cv_image_24h,
         COUNTIF(e.en = 'color_fm_session_end' AND e.image_id = pw.cv.v_image AND UPPER(e.is_completed) IN ('TRUE', '1')) AS completed_cv_image_24h
  FROM purch p JOIN pw ON pw.uid = p.uid AND pw.p_ts = p.p_ts
  LEFT JOIN ev e ON e.uid = p.uid AND e.ts > p.p_ts AND e.ts <= p.p_ts + 86400000000
  GROUP BY p.uid, p.p_ts
),
sessinfo AS (
  SELECT p.uid, p.p_ts, MAX(s.sess_no) AS sess_no_at_purchase
  FROM purch p JOIN sess s ON s.uid = p.uid AND s.ts <= p.p_ts
  GROUP BY p.uid, p.p_ts
)
SELECT
  TO_HEX(MD5(p.uid)) AS uid_hash,
  IF(COALESCE(p.dbid, m.dbid_mode) IS NULL, NULL, TO_HEX(MD5(CAST(COALESCE(p.dbid, m.dbid_mode) AS STRING)))) AS dbid_hash,
  p.p_ts, p.p_event, p.p_date, p.platform, p.dev, p.country, p.ver, p.tzo,
  MOD(CAST(FLOOR((p.p_ts / 1e6 + IFNULL(p.tzo, 0)) / 3600) AS INT64), 24) AS local_hour,
  EXTRACT(DAYOFWEEK FROM TIMESTAMP_SECONDS(CAST(p.p_ts / 1e6 + IFNULL(p.tzo, 0) AS INT64))) AS local_dow,
  p.p_src, p.p_package, p.product_id, p.price_micros, p.original_price_micros, p.price_is_discounted, p.currency,
  p.purchased_with_intro, p.intro_offer_type, p.p_user_type,
  f.fo_ts, f.uft0, (f.fo_ts IS NULL) AS left_censored,
  SAFE_DIVIDE(p.p_ts - f.fo_ts, 1e6) AS sec_since_first_open,
  SAFE_DIVIDE(p.p_ts - f.uft0, 1e6) AS sec_since_first_touch,
  si.sess_no_at_purchase,
  SAFE_DIVIDE(p.p_ts - ss.s_ts, 1e6) AS sec_into_session,
  pw.cv.v_ts AS cv_ts, pw.cv.v_src AS cv_src, pw.cv.v_type AS cv_type, pw.cv.v_image AS cv_image, pw.cv.v_palette AS cv_palette,
  pw.cv.v_brush AS cv_brush, pw.cv.v_collection AS cv_collection, SAFE_DIVIDE(p.p_ts - pw.cv.v_ts, 1e6) AS sec_visit_to_purchase,
  pw.views_30min,
  b.* EXCEPT (uid, p_ts),
  du.package_clicks, du.packages_clicked, du.upgrade_clicks, du.video_events, du.intro_shown,
  a.* EXCEPT (uid, p_ts, _dur_all),
  im.min_on_cv_image_24h, im.action_sessions_on_cv_image_24h, im.completed_cv_image_24h,
  COUNT(*) OVER () AS total_rows
FROM purch p
LEFT JOIN fo f USING (uid)
LEFT JOIN umap m USING (uid)
LEFT JOIN pw ON pw.uid = p.uid AND pw.p_ts = p.p_ts
LEFT JOIN before b ON b.uid = p.uid AND b.p_ts = p.p_ts
LEFT JOIN during du ON du.uid = p.uid AND du.p_ts = p.p_ts
LEFT JOIN after a ON a.uid = p.uid AND a.p_ts = p.p_ts
LEFT JOIN img_dur im ON im.uid = p.uid AND im.p_ts = p.p_ts
LEFT JOIN sessinfo si ON si.uid = p.uid AND si.p_ts = p.p_ts
LEFT JOIN sess_start ss ON ss.uid = p.uid AND ss.sess_no = si.sess_no_at_purchase
