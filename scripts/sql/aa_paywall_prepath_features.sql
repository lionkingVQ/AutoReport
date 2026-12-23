-- Hành vi TRƯỚC khi user chạm màn paywall (mọi nguồn paywall_source) — Artasy (AA), GA4 raw export.
-- Một dòng = một lượt paywall_scr_view. Đặc trưng tính TRONG SQL (đầu ra nhỏ):
--   * phiên tự dựng theo khoảng nghỉ >30 phút (ga_session_id thiếu ~1/3 event, nên không dùng);
--   * sự kiện ồn (nét vẽ, chọn màu, zoom, impression...) gộp theo bucket 30 giây rồi đếm — không giữ từng dòng;
--   * p1..p8 = 8 sự kiện có nghĩa gần nhất TRƯỚC lượt xem, KHÔNG tính event của chính màn paywall
--     (g1..g8 = số giây cách lượt xem); chuỗi paywall được ghi riêng (last_pw_event, sec_since_last_pw_event);
--   * kết quả sau lượt xem: bấm nâng cấp / chọn gói / thoát trong 10 phút, mua trong 7 ngày.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    geo.country AS country,
    IF(event_name LIKE 'paywall%', (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source'), NULL) AS pw_src,
    IF(event_name = 'paywall_scr_view', (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'type'), NULL) AS pw_type,
    IF(event_name = 'paywall_scr_view', (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'intro_eligible'), NULL) AS intro_elig,
    IF(event_name = 'paywall_scr_view', (SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'ga_session_number'), NULL) AS sess_no,
    (SELECT up.value.int_value FROM UNNEST(user_properties) up WHERE up.key = 'first_open_time') AS fo_ms,
    user_first_touch_timestamp AS uft
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260823' AND '20260929'
    AND platform IN ('IOS', 'ANDROID')
),
noise AS (
  SELECT uid, MIN(ts) AS ts, en, ANY_VALUE(platform) AS platform, ANY_VALUE(country) AS country, COUNT(*) AS n
  FROM ev
  WHERE en IN ('color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
               'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view',
               'picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize',
               'color_number_cell_click','screen_view','user_engagement')
  GROUP BY uid, en, DIV(ts, 30000000)
),
stream AS (
  SELECT uid, ts, en, 1 AS n, pw_src, pw_type, intro_elig, sess_no, fo_ms, uft, platform, country
  FROM ev
  WHERE en NOT IN ('color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
                   'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view',
                   'picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize',
                   'color_number_cell_click','screen_view','user_engagement')
  UNION ALL
  SELECT uid, ts, en, n, CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS INT64),
         CAST(NULL AS INT64), CAST(NULL AS INT64), platform, country
  FROM noise
),
gap AS (
  SELECT *, IF(ts - LAG(ts) OVER (PARTITION BY uid ORDER BY ts) > 1800000000, 1, 0) AS newsess FROM stream
),
sess AS (
  SELECT *,
    SUM(newsess) OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS sidx,
    -- sự kiện "có nghĩa" = không phải ồn, không phải hệ thống, không phải event của màn paywall
    IF(en NOT LIKE 'paywall%'
       AND en NOT IN ('session_start', 'app_update', 'os_update', 'app_remove', 'firebase_campaign', 'notification_receive',
                      'notification_foreground', 'notification_dismiss', 'system_surface_open',
                      'color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
                      'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view',
                      'picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize',
                      'color_number_cell_click','screen_view','user_engagement'), 1, 0) AS is_mean
  FROM gap
),
feat AS (
  SELECT
    uid, ts, en, pw_src, pw_type, intro_elig, sess_no, platform, country, sidx,
    MIN(ts) OVER (PARTITION BY uid, sidx) AS sess_start_ts,
    MAX(fo_ms) OVER (PARTITION BY uid) AS fo_ms_u,
    MIN(uft) OVER (PARTITION BY uid) AS uft_u,
    MAX(IF(en = 'first_open', 1, 0)) OVER (PARTITION BY uid) AS fo_in_window,
    SUM(n) OVER ws AS s_events,
    SUM(IF(en = 'color_fm_tool_use', n, 0)) OVER ws AS s_tool_use,
    SUM(IF(en = 'color_fm_color_pick', n, 0)) OVER ws AS s_color_pick,
    SUM(IF(en = 'color_fm_zoom', n, 0)) OVER ws AS s_zoom,
    SUM(IF(en = 'color_fm_action_undo_click', n, 0)) OVER ws AS s_undo,
    SUM(IF(en = 'color_fm_session_start', n, 0)) OVER ws AS s_col_sess,
    SUM(IF(en = 'color_fm_scr_view', n, 0)) OVER ws AS s_col_scr,
    SUM(IF(en = 'color_fm_palette_scr_view', n, 0)) OVER ws AS s_palette_scr,
    SUM(IF(en IN ('color_fm_palette_color_add', 'color_fm_palette_color_save'), n, 0)) OVER ws AS s_palette_edit,
    SUM(IF(en = 'color_fm_palette_tab_view', n, 0)) OVER ws AS s_palette_tab,
    SUM(IF(en LIKE 'color_peek%' AND en NOT IN ('color_peek_floating_eyedrop', 'color_peek_floating_resize'), n, 0)) OVER ws AS s_peek,
    SUM(IF(en = 'home_scr_view', n, 0)) OVER ws AS s_home,
    SUM(IF(en = 'home_collection_click', n, 0)) OVER ws AS s_home_coll_click,
    SUM(IF(en = 'gallery_scr_view', n, 0)) OVER ws AS s_gallery,
    SUM(IF(en = 'collection_scr_view', n, 0)) OVER ws AS s_collection,
    SUM(IF(en IN ('search_src_view', 'search_click', 'search_result_scr_view', 'search_complete_click'), n, 0)) OVER ws AS s_search,
    SUM(IF(en = 'community_scr_view', n, 0)) OVER ws AS s_community,
    SUM(IF(en = 'community_post_view', n, 0)) OVER ws AS s_comm_post,
    SUM(IF(en LIKE 'myzone%', n, 0)) OVER ws AS s_myzone,
    SUM(IF(en IN ('profile_scr_view', 'profile_click', 'setting_scr_view'), n, 0)) OVER ws AS s_profile_setting,
    SUM(IF(en IN ('popup_view', 'popup_interaction', 'picture_gift_click'), n, 0)) OVER ws AS s_popup_gift,
    SUM(IF(en IN ('collection_premium_click', 'intro_offer_floating_click'), n, 0)) OVER ws AS s_premium_click,
    SUM(IF(en LIKE 'obd_%', n, 0)) OVER ws AS s_onboarding,
    SUM(IF(en = 'paywall_scr_view', n, 0)) OVER ws AS s_pw_views,
    SUM(IF(en = 'paywall_exit_click', n, 0)) OVER ws AS s_pw_exits,
    SUM(IF(en = 'paywall_upgrade_click', n, 0)) OVER ws AS s_pw_upg,
    LAST_VALUE(pw_src IGNORE NULLS) OVER ws AS s_prev_pw_src,
    LAST_VALUE(IF(en = 'color_fm_tool_use', ts, NULL) IGNORE NULLS) OVER ws AS s_last_stroke_ts,
    LAST_VALUE(IF(en LIKE 'paywall%', ts, NULL) IGNORE NULLS) OVER wu AS last_pw_ts,
    LAST_VALUE(IF(en LIKE 'paywall%', en, NULL) IGNORE NULLS) OVER wu AS last_pw_en,
    LAST_VALUE(IF(is_mean = 1, ts, NULL) IGNORE NULLS) OVER wu AS lm_ts,
    LAST_VALUE(IF(is_mean = 1, en, NULL) IGNORE NULLS) OVER wu AS lm_en,
    SUM(IF(en = 'paywall_scr_view', n, 0)) OVER wu AS u_pw_views,
    SUM(IF(en = 'paywall_upgrade_click', n, 0)) OVER wu AS u_pw_upg,
    SUM(IF(en = 'color_fm_session_start', n, 0)) OVER wu AS u_col_sess,
    SUM(IF(en = 'color_fm_tool_use', n, 0)) OVER wu AS u_tool_use,
    SUM(IF(en = 'color_fm_palette_color_save', n, 0)) OVER wu AS u_palette_save,
    SUM(IF(en = 'paywall_scr_view', n, 0)) OVER wf10 AS o_views_10m,
    SUM(IF(en = 'paywall_upgrade_click', n, 0)) OVER wf10 AS o_upg_10m,
    SUM(IF(en = 'paywall_package_click', n, 0)) OVER wf10 AS o_pkg_10m,
    SUM(IF(en = 'paywall_exit_click', n, 0)) OVER wf10 AS o_exit_10m,
    SUM(IF(en IN ('paywall_payment_complete', 'in_app_purchase'), n, 0)) OVER wf7d AS o_pay_7d,
    MAX(ts) OVER (PARTITION BY uid) AS u_last_ts
  FROM sess
  WINDOW
    ws AS (PARTITION BY uid, sidx ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),
    wu AS (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),
    wf10 AS (PARTITION BY uid ORDER BY ts RANGE BETWEEN CURRENT ROW AND 600000000 FOLLOWING),
    wf7d AS (PARTITION BY uid ORDER BY ts RANGE BETWEEN CURRENT ROW AND 604800000000 FOLLOWING)
),
seq AS (
  SELECT uid, ts, en,
    LAG(en, 1) OVER p AS p2, LAG(en, 2) OVER p AS p3, LAG(en, 3) OVER p AS p4, LAG(en, 4) OVER p AS p5,
    LAG(en, 5) OVER p AS p6, LAG(en, 6) OVER p AS p7, LAG(en, 7) OVER p AS p8,
    LAG(ts, 1) OVER p AS t2, LAG(ts, 2) OVER p AS t3, LAG(ts, 3) OVER p AS t4, LAG(ts, 4) OVER p AS t5,
    LAG(ts, 5) OVER p AS t6, LAG(ts, 6) OVER p AS t7, LAG(ts, 7) OVER p AS t8
  FROM sess
  WHERE is_mean = 1
  WINDOW p AS (PARTITION BY uid ORDER BY ts)
)
SELECT
  DATE(TIMESTAMP_MICROS(f.ts), 'Asia/Ho_Chi_Minh') AS view_date_vn,
  f.ts AS view_ts,
  TO_HEX(MD5(f.uid)) AS uid_hash,
  f.platform, f.country,
  COALESCE(f.pw_src, '(not set)') AS paywall_source,
  COALESCE(f.pw_type, '(not set)') AS paywall_type,
  f.intro_elig, f.sess_no,
  ROUND((f.ts - COALESCE(f.uft_u, f.fo_ms_u * 1000)) / 86400000000, 2) AS days_since_install,
  f.fo_in_window,
  ROUND((f.ts - f.sess_start_ts) / 1000000, 0) AS sec_in_session,
  f.sidx AS session_idx_in_window,
  f.s_events, f.s_tool_use, f.s_color_pick, f.s_zoom, f.s_undo, f.s_col_sess, f.s_col_scr, f.s_palette_scr, f.s_palette_edit,
  f.s_palette_tab, f.s_peek, f.s_home, f.s_home_coll_click, f.s_gallery, f.s_collection, f.s_search, f.s_community, f.s_comm_post,
  f.s_myzone, f.s_profile_setting, f.s_popup_gift, f.s_premium_click, f.s_onboarding, f.s_pw_views, f.s_pw_exits, f.s_pw_upg,
  f.s_prev_pw_src,
  ROUND((f.ts - f.s_last_stroke_ts) / 1000000, 1) AS sec_since_last_stroke,
  f.last_pw_en AS last_pw_event,
  ROUND((f.ts - f.last_pw_ts) / 1000000, 1) AS sec_since_last_pw_event,
  f.u_pw_views, f.u_pw_upg, f.u_col_sess, f.u_tool_use, f.u_palette_save,
  f.lm_en AS p1, q.p2, q.p3, q.p4, q.p5, q.p6, q.p7, q.p8,
  ROUND((f.ts - f.lm_ts) / 1000000, 1) AS g1, ROUND((f.ts - q.t2) / 1000000, 1) AS g2, ROUND((f.ts - q.t3) / 1000000, 1) AS g3,
  ROUND((f.ts - q.t4) / 1000000, 1) AS g4, ROUND((f.ts - q.t5) / 1000000, 1) AS g5, ROUND((f.ts - q.t6) / 1000000, 1) AS g6,
  ROUND((f.ts - q.t7) / 1000000, 1) AS g7, ROUND((f.ts - q.t8) / 1000000, 1) AS g8,
  f.o_views_10m, f.o_upg_10m, f.o_pkg_10m, f.o_exit_10m, f.o_pay_7d,
  ROUND((f.u_last_ts - f.ts) / 86400000000, 2) AS days_observed_after
FROM feat f
LEFT JOIN seq q ON q.uid = f.uid AND q.ts = f.lm_ts AND q.en = f.lm_en
WHERE f.en = 'paywall_scr_view'
