-- Artasy (AA): mọi lượt xem paywall (paywall_scr_view) của user mới trong 7 ngày đầu (d0..d0+7), cohort giống aa_onboarding_segments_userlevel_v2.sql.
-- Một dòng = một lượt xem, kèm ngữ cảnh TÍNH TỚI ngay trước lượt xem (đếm luỹ kế bằng hàm cửa sổ, không join bùng nổ) và kết quả SAU lượt xem:
--   * nhóm khoảnh khắc (G1/G2/O1/U1/U2/U3/X theo paywall_source), thứ tự lượt xem của user và trong nhóm, phiên tự dựng (nghỉ > 30 phút,
--     sự kiện ồn gộp theo 30 giây), giây vào phiên, lượt thoát paywall trước đó trong cùng phiên;
--   * trước lượt xem: phiên tô có thao tác, tranh tô xong, phút tô, số nét (gộp 30 giây), cộng đồng, quà, lượt paywall / thoát trước đó,
--     đã từng mua chưa (purchased_before → lượt KHÔNG còn rủi ro);
--   * sau lượt xem: giây tới sự kiện mua kế tiếp, giây tới lượt xem paywall kế tiếp, mua trong 120 / 600 / 1800 giây mà không có lượt xem khác chen giữa
--     (mỗi lượt mua chỉ gán cho đúng một lượt xem: lượt gần nhất trước nó), có bấm nâng cấp / chọn gói trước lượt xem kế tiếp.
-- uid_hash = MD5(user_pseudo_id); dbid_hash = MD5(user_id). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, user_id AS dbid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft, platform, device.category AS dev, geo.country AS country,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS image_id,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'palette_id') AS palette_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'brush_type') AS brush_type,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'collection_id') AS collection_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0,
         ARRAY_AGG(STRUCT(platform, dev, country) ORDER BY ts LIMIT 1)[OFFSET(0)] AS a
  FROM base WHERE en = 'first_open' GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
ev AS (
  SELECT e.*, c.d0, c.fo_ts, c.cohort_window, c.a,
         e.en IN UNNEST(['color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
           'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view','picture_gift_impression',
           'community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize','color_number_cell_click','screen_view','user_engagement',
           'paywall_intro_offer_shown','paywall_video_playtime']) AS is_noise,
         (IFNULL(e.dbg, 0) != 1 AND IFNULL(e.utype, 'free') != 'premium'
           AND ((e.en = 'paywall_payment_complete' AND IFNULL(e.pw_src, '') != 'debug') OR e.en = 'in_app_purchase')) AS is_purchase
  FROM base e JOIN cohort c USING (uid)
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
),
umap AS (
  SELECT uid, ARRAY_AGG(dbid ORDER BY n DESC, dbid LIMIT 1)[OFFSET(0)] AS dbid_mode
  FROM (SELECT uid, dbid, COUNT(*) AS n FROM ev WHERE dbid IS NOT NULL GROUP BY 1, 2) GROUP BY uid
),
stream AS (  -- sự kiện ồn gộp theo 30 giây, sự kiện có nghĩa giữ nguyên
  SELECT uid, MIN(ts) AS ts, en, COUNT(*) AS n, ANY_VALUE(pw_src) AS pw_src, ANY_VALUE(ptype) AS ptype, ANY_VALUE(image_id) AS image_id,
         ANY_VALUE(palette_id) AS palette_id, ANY_VALUE(brush_type) AS brush_type, ANY_VALUE(collection_id) AS collection_id,
         ANY_VALUE(has_action) AS has_action, ANY_VALUE(is_completed) AS is_completed, SUM(IFNULL(dur, 0)) AS dur, LOGICAL_OR(is_purchase) AS is_purchase
  FROM ev WHERE is_noise GROUP BY uid, en, DIV(ts, 30000000)
  UNION ALL
  SELECT uid, ts, en, 1, pw_src, ptype, image_id, palette_id, brush_type, collection_id, has_action, is_completed, IFNULL(dur, 0), is_purchase
  FROM ev WHERE NOT is_noise
),
s1 AS (
  SELECT *, SUM(IF(prev_ts IS NULL OR ts - prev_ts > 1800000000, 1, 0)) OVER (PARTITION BY uid ORDER BY ts, en) AS sess_no
  FROM (SELECT *, LAG(ts) OVER (PARTITION BY uid ORDER BY ts, en) AS prev_ts FROM stream)
),
s2 AS (
  SELECT *,
    CASE
      WHEN pw_src = 'onboarding' THEN 'G1'
      WHEN pw_src = 'app_launch' THEN 'G2'
      WHEN pw_src IN ('intro_offer_paywall', 'after_fm_session') THEN 'O1'
      WHEN pw_src IN ('premium_pic', 'premium_collection') THEN 'U1'
      WHEN pw_src IN ('premium_palette', 'demo_brush', 'color_peek', 'blank_canvas') THEN 'U2'
      WHEN pw_src IN ('app_bar', 'intro_floating_button', 'home_banner', 'remove_ads') THEN 'U3'
      WHEN pw_src = 'debug' THEN 'DBG'
      ELSE 'X' END AS mclass,
    MIN(ts) OVER (PARTITION BY uid, sess_no) AS sess_start_ts,
    SUM(IF(en = 'session_start', 1, 0)) OVER w_prev AS sessions_before,
    SUM(IF(en = 'color_fm_session_end' AND UPPER(has_action) IN ('TRUE', '1'), 1, 0)) OVER w_prev AS action_sessions_before,
    SUM(IF(en = 'color_fm_session_end' AND UPPER(is_completed) IN ('TRUE', '1'), 1, 0)) OVER w_prev AS completed_before,
    SUM(IF(en = 'color_fm_session_end', dur, 0)) OVER w_prev AS color_sec_before,
    SUM(IF(en = 'color_fm_tool_use', n, 0)) OVER w_prev AS strokes_before,
    SUM(IF(en = 'community_scr_view', 1, 0)) OVER w_prev AS community_views_before,
    SUM(IF(en = 'picture_gift_click', 1, 0)) OVER w_prev AS gift_clicks_before,
    SUM(IF(en = 'paywall_scr_view', 1, 0)) OVER w_prev AS pw_views_before,
    SUM(IF(en = 'paywall_exit_click', 1, 0)) OVER w_prev AS pw_exits_before,
    SUM(IF(is_purchase, 1, 0)) OVER w_prev AS purchases_before,
    SUM(IF(en = 'paywall_exit_click', 1, 0)) OVER (PARTITION BY uid, sess_no ORDER BY ts, en ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS exits_in_session_before,
    LAST_VALUE(IF(en = 'paywall_scr_view', pw_src, NULL) IGNORE NULLS) OVER w_prev AS prev_pw_src,
    LAST_VALUE(IF(en = 'paywall_scr_view', ts, NULL) IGNORE NULLS) OVER w_prev AS prev_pw_ts,
    MIN(IF(is_purchase, ts, NULL)) OVER w_next AS next_purchase_ts,
    MIN(IF(en = 'paywall_scr_view', ts, NULL)) OVER w_next AS next_view_ts,
    MIN(IF(en = 'paywall_upgrade_click', ts, NULL)) OVER w_next AS next_upgrade_ts,
    MIN(IF(en = 'paywall_package_click', ts, NULL)) OVER w_next AS next_package_ts,
    MIN(IF(en = 'paywall_exit_click', ts, NULL)) OVER w_next AS next_exit_ts,
    MAX(ts) OVER (PARTITION BY uid) AS last_ts_7d
  FROM s1
  WINDOW w_prev AS (PARTITION BY uid ORDER BY ts, en ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),
         w_next AS (PARTITION BY uid ORDER BY ts, en ROWS BETWEEN 1 FOLLOWING AND UNBOUNDED FOLLOWING)
),
v AS (
  SELECT *,
    ROW_NUMBER() OVER (PARTITION BY uid ORDER BY ts) AS visit_no,
    ROW_NUMBER() OVER (PARTITION BY uid, mclass ORDER BY ts) AS class_visit_no
  FROM s2 WHERE en = 'paywall_scr_view'
)
SELECT
  TO_HEX(MD5(v.uid)) AS uid_hash,
  IF(m.dbid_mode IS NULL, NULL, TO_HEX(MD5(CAST(m.dbid_mode AS STRING)))) AS dbid_hash,
  c.d0, c.cohort_window, c.a.platform AS platform, c.a.dev AS device, c.a.country AS country,
  v.ts AS visit_ts, DATE_DIFF(DATE(TIMESTAMP_MICROS(v.ts), '+07:00'), c.d0, DAY) AS day_offset,
  SAFE_DIVIDE(v.ts - c.fo_ts, 1e6) AS sec_since_first_open,
  v.pw_src, v.mclass, v.ptype AS pw_type, v.image_id, v.palette_id, v.brush_type, v.collection_id,
  v.visit_no, v.class_visit_no, v.sess_no, (v.sess_no = 1) AS first_session, SAFE_DIVIDE(v.ts - v.sess_start_ts, 1e6) AS sec_into_session,
  v.sessions_before, v.action_sessions_before, v.completed_before, ROUND(v.color_sec_before / 60, 2) AS color_min_before, v.strokes_before,
  v.community_views_before, v.gift_clicks_before, v.pw_views_before, v.pw_exits_before, v.exits_in_session_before,
  v.prev_pw_src, SAFE_DIVIDE(v.ts - v.prev_pw_ts, 1e6) AS sec_since_prev_view,
  (v.purchases_before > 0) AS purchased_before,
  SAFE_DIVIDE(v.next_purchase_ts - v.ts, 1e6) AS sec_to_next_purchase,
  SAFE_DIVIDE(v.next_view_ts - v.ts, 1e6) AS sec_to_next_view,
  SAFE_DIVIDE(v.next_upgrade_ts - v.ts, 1e6) AS sec_to_next_upgrade,
  SAFE_DIVIDE(v.next_package_ts - v.ts, 1e6) AS sec_to_next_package,
  SAFE_DIVIDE(v.next_exit_ts - v.ts, 1e6) AS sec_to_next_exit,
  SAFE_DIVIDE(v.last_ts_7d - v.ts, 1e6) AS sec_to_last_event_7d,
  (v.next_purchase_ts IS NOT NULL AND v.next_purchase_ts - v.ts <= 120000000 AND (v.next_view_ts IS NULL OR v.next_purchase_ts < v.next_view_ts)) AS conv_2m,
  (v.next_purchase_ts IS NOT NULL AND v.next_purchase_ts - v.ts <= 600000000 AND (v.next_view_ts IS NULL OR v.next_purchase_ts < v.next_view_ts)) AS conv_10m,
  (v.next_purchase_ts IS NOT NULL AND v.next_purchase_ts - v.ts <= 1800000000 AND (v.next_view_ts IS NULL OR v.next_purchase_ts < v.next_view_ts)) AS conv_30m,
  COUNT(*) OVER () AS total_rows
FROM v
JOIN cohort c USING (uid)
LEFT JOIN umap m USING (uid)
