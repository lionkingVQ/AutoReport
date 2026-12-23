-- Hành vi DÙNG APP (chọn tranh, tô tranh, duyệt thư viện...) TRƯỚC mỗi lượt paywall_scr_view — Artasy (AA), GA4 raw export.
-- Một dòng = một lượt paywall_scr_view (khoá ghép với paywall_prepath_features_AA_*.csv.gz: uid_hash + view_ts).
-- Phiên tự dựng theo khoảng nghỉ >30 phút. Tiền tố s_ = trong CÙNG PHIÊN trước lượt xem; u_ = tích luỹ trong cả cửa sổ dữ liệu trước lượt xem.
-- Tranh: color_fm_session_start (image_id, image_type free/premium) = user mở một tranh để tô; color_fm_session_end có duration_seconds,
-- is_completed, is_published, has_action, music_mood_used; color_fm_scr_view.source = nơi chọn tranh (home/gallery/myzone/community_post...).
WITH ev AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    IF(event_name = 'paywall_scr_view', (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source'), NULL) AS pw_src,
    IF(event_name IN ('color_fm_session_start', 'color_fm_session_end', 'color_fm_scr_view', 'picture_gift_click'),
       (SELECT COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING)) FROM UNNEST(event_params) ep WHERE ep.key = 'image_id'), NULL) AS image_id,
    IF(event_name IN ('color_fm_session_start', 'color_fm_session_end'),
       (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'image_type'), NULL) AS image_type,
    IF(event_name = 'color_fm_session_end',
       (SELECT UPPER(COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING))) FROM UNNEST(event_params) ep WHERE ep.key = 'is_completed'), NULL) AS is_completed,
    IF(event_name = 'color_fm_session_end',
       (SELECT UPPER(COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING))) FROM UNNEST(event_params) ep WHERE ep.key = 'is_published'), NULL) AS is_published,
    IF(event_name = 'color_fm_session_end',
       (SELECT UPPER(COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING))) FROM UNNEST(event_params) ep WHERE ep.key = 'has_action'), NULL) AS has_action,
    IF(event_name = 'color_fm_session_end',
       (SELECT UPPER(COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING))) FROM UNNEST(event_params) ep WHERE ep.key = 'music_mood_used'), NULL) AS music_used,
    IF(event_name = 'color_fm_session_end',
       (SELECT COALESCE(ep.value.int_value, CAST(ep.value.double_value AS INT64), SAFE_CAST(ep.value.string_value AS INT64)) FROM UNNEST(event_params) ep WHERE ep.key = 'duration_seconds'), NULL) AS dur,
    IF(event_name IN ('color_fm_scr_view', 'collection_scr_view'),
       (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'source'), NULL) AS src,
    IF(event_name = 'gallery_scr_view',
       (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'type'), NULL) AS gtype,
    IF(event_name = 'picture_gift_click',
       (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'gift_kind'), NULL) AS gift_kind
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260823' AND '20260929'
    AND platform IN ('IOS', 'ANDROID')
),
noise AS (
  SELECT uid, MIN(ts) AS ts, en, COUNT(*) AS n
  FROM ev
  WHERE en IN ('color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
               'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view',
               'picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize',
               'color_number_cell_click','screen_view','user_engagement')
  GROUP BY uid, en, DIV(ts, 30000000)
),
stream AS (
  SELECT uid, ts, en, 1 AS n, pw_src, image_id, image_type, is_completed, is_published, has_action, music_used, dur, src, gtype, gift_kind
  FROM ev
  WHERE en NOT IN ('color_fm_tool_use','color_fm_color_pick','color_fm_zoom','color_fm_action_undo_click','color_fm_action_redo_click',
                   'color_fm_tool_click','color_fm_zoom_reset_click','home_swipe','community_post_impression','home_banner_view',
                   'picture_gift_impression','community_swipe','color_peek_floating_eyedrop','color_peek_floating_resize',
                   'color_number_cell_click','screen_view','user_engagement')
  UNION ALL
  SELECT uid, ts, en, n, CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS STRING),
         CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS INT64), CAST(NULL AS STRING), CAST(NULL AS STRING), CAST(NULL AS STRING)
  FROM noise
),
gap AS (
  SELECT *, IF(ts - LAG(ts) OVER (PARTITION BY uid ORDER BY ts) > 1800000000, 1, 0) AS newsess FROM stream
),
sess AS (
  SELECT *, SUM(newsess) OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS sidx FROM gap
),
sess2 AS (
  SELECT *,
    -- lần đầu một tranh được mở trong phiên / trong cả cửa sổ (để đếm số tranh KHÁC NHAU)
    IF(en = 'color_fm_session_start' AND image_id IS NOT NULL,
       IF(ROW_NUMBER() OVER (PARTITION BY uid, sidx, IF(en = 'color_fm_session_start', image_id, NULL) ORDER BY ts) = 1, 1, 0), 0) AS img_new_s,
    IF(en = 'color_fm_session_start' AND image_id IS NOT NULL,
       IF(ROW_NUMBER() OVER (PARTITION BY uid, IF(en = 'color_fm_session_start', image_id, NULL) ORDER BY ts) = 1, 1, 0), 0) AS img_new_u,
    IF(ROW_NUMBER() OVER (PARTITION BY uid, DATE(TIMESTAMP_MICROS(ts), 'Asia/Ho_Chi_Minh') ORDER BY ts) = 1, 1, 0) AS day_first
  FROM sess
),
feat AS (
  SELECT
    uid, ts, en, pw_src, sidx,
    -- ===== trong cùng phiên, trước lượt xem =====
    SUM(IF(en = 'color_fm_session_start', n, 0)) OVER ws AS s_pic_open,
    SUM(img_new_s) OVER ws AS s_pic_distinct,
    SUM(IF(en = 'color_fm_session_start' AND image_type = 'premium', n, 0)) OVER ws AS s_pic_prem,
    SUM(IF(en = 'color_fm_session_end', n, 0)) OVER ws AS s_cs_end,
    SUM(IF(en = 'color_fm_session_end' AND has_action IN ('TRUE', '1'), n, 0)) OVER ws AS s_cs_action,
    SUM(IF(en = 'color_fm_session_end' AND is_completed IN ('TRUE', '1'), n, 0)) OVER ws AS s_cs_done,
    SUM(IF(en = 'color_fm_session_end' AND is_published IN ('TRUE', '1'), n, 0)) OVER ws AS s_cs_pub,
    SUM(IF(en = 'color_fm_session_end', COALESCE(dur, 0), 0)) OVER ws AS s_cs_secs,
    SUM(IF(en = 'color_fm_session_end' AND music_used IN ('TRUE', '1'), n, 0)) OVER ws AS s_cs_music,
    SUM(IF(en = 'color_fm_session_end' AND image_type = 'premium', n, 0)) OVER ws AS s_cs_end_prem,
    SUM(IF(en = 'color_fm_scr_view' AND src = 'home', n, 0)) OVER ws AS s_pick_home,
    SUM(IF(en = 'color_fm_scr_view' AND src = 'gallery', n, 0)) OVER ws AS s_pick_gallery,
    SUM(IF(en = 'color_fm_scr_view' AND src = 'myzone', n, 0)) OVER ws AS s_pick_myzone,
    SUM(IF(en = 'color_fm_scr_view' AND src = 'community_post', n, 0)) OVER ws AS s_pick_community,
    SUM(IF(en = 'color_fm_scr_view' AND (src IS NULL OR src NOT IN ('home', 'gallery', 'myzone', 'community_post')), n, 0)) OVER ws AS s_pick_other,
    SUM(IF(en = 'collection_scr_view', n, 0)) OVER ws AS s_coll_view,
    SUM(IF(en = 'collection_scr_view' AND src = 'home_collection_list', n, 0)) OVER ws AS s_coll_from_home,
    SUM(IF(en = 'collection_scr_view' AND src = 'artist_collection_touchpoint', n, 0)) OVER ws AS s_coll_from_artist,
    SUM(IF(en = 'collection_scr_view' AND src = 'gallery_collection_list', n, 0)) OVER ws AS s_coll_from_gallery,
    SUM(IF(en = 'gallery_scr_view', n, 0)) OVER ws AS s_gal_view,
    SUM(IF(en = 'gallery_scr_view' AND gtype = 'all', n, 0)) OVER ws AS s_gal_all,
    SUM(IF(en = 'gallery_scr_view' AND gtype = 'new', n, 0)) OVER ws AS s_gal_new,
    SUM(IF(en = 'gallery_scr_view' AND gtype = 'for you', n, 0)) OVER ws AS s_gal_foryou,
    SUM(IF(en = 'gallery_scr_view' AND gtype = 'collection', n, 0)) OVER ws AS s_gal_collection,
    SUM(IF(en IN ('search_src_view', 'search_click', 'search_result_scr_view', 'search_complete_click', 'search_trending_click', 'search_result_pic_click'), n, 0)) OVER ws AS s_search,
    SUM(IF(en IN ('artist_collection_pic_click', 'artist_collection_click', 'artist_profile_view'), n, 0)) OVER ws AS s_artist,
    SUM(IF(en = 'picture_gift_click', n, 0)) OVER ws AS s_gift_click,
    SUM(IF(en = 'picture_gift_click' AND gift_kind = 'onboarding', n, 0)) OVER ws AS s_gift_onboarding,
    SUM(IF(en = 'picture_gift_click' AND gift_kind = 'editors_pick', n, 0)) OVER ws AS s_gift_editors,
    SUM(IF(en = 'picture_gift_click' AND gift_kind = 'weekly', n, 0)) OVER ws AS s_gift_weekly,
    SUM(IF(en LIKE 'blank_canvas%', n, 0)) OVER ws AS s_blank_canvas,
    SUM(IF(en = 'color_fm_palette_color_save', n, 0)) OVER ws AS s_palette_save,
    SUM(IF(en = 'music_mood_play', n, 0)) OVER ws AS s_music_play,
    SUM(IF(en LIKE 'myzone_%', n, 0)) OVER ws AS s_myzone,
    SUM(IF(en LIKE 'community_%', n, 0)) OVER ws AS s_community,
    SUM(IF(en = 'color_fm_tool_use', n, 0)) OVER ws AS s_strokes,
    -- tranh/phiên tô gần nhất trong phiên
    LAST_VALUE(IF(en = 'color_fm_session_end', dur, NULL) IGNORE NULLS) OVER ws AS last_cs_dur,
    LAST_VALUE(IF(en = 'color_fm_session_end', image_type, NULL) IGNORE NULLS) OVER ws AS last_cs_img_type,
    LAST_VALUE(IF(en = 'color_fm_session_end', is_completed, NULL) IGNORE NULLS) OVER ws AS last_cs_completed,
    LAST_VALUE(IF(en = 'color_fm_session_end', has_action, NULL) IGNORE NULLS) OVER ws AS last_cs_has_action,
    LAST_VALUE(IF(en = 'color_fm_session_end', ts, NULL) IGNORE NULLS) OVER ws AS last_cs_end_ts,
    LAST_VALUE(IF(en = 'color_fm_session_start', image_type, NULL) IGNORE NULLS) OVER ws AS last_open_img_type,
    LAST_VALUE(IF(en = 'color_fm_scr_view', src, NULL) IGNORE NULLS) OVER ws AS last_pick_src,
    -- ===== tích luỹ trong cả cửa sổ dữ liệu (nhiều phiên), trước lượt xem =====
    SUM(IF(en = 'color_fm_session_start', n, 0)) OVER wu AS u_pic_open,
    SUM(img_new_u) OVER wu AS u_pic_distinct,
    SUM(IF(en = 'color_fm_session_start' AND image_type = 'premium', n, 0)) OVER wu AS u_pic_prem,
    SUM(IF(en = 'color_fm_session_end' AND is_completed IN ('TRUE', '1'), n, 0)) OVER wu AS u_cs_done,
    SUM(IF(en = 'color_fm_session_end' AND is_published IN ('TRUE', '1'), n, 0)) OVER wu AS u_cs_pub,
    SUM(IF(en = 'color_fm_session_end' AND has_action IN ('TRUE', '1'), n, 0)) OVER wu AS u_cs_action,
    SUM(IF(en = 'color_fm_session_end', COALESCE(dur, 0), 0)) OVER wu AS u_cs_secs,
    SUM(IF(en = 'color_fm_session_end' AND music_used IN ('TRUE', '1'), n, 0)) OVER wu AS u_cs_music,
    SUM(IF(en = 'color_fm_tool_use', n, 0)) OVER wu AS u_strokes,
    SUM(IF(en = 'color_fm_palette_color_save', n, 0)) OVER wu AS u_palette_save,
    SUM(IF(en = 'collection_scr_view', n, 0)) OVER wu AS u_coll_view,
    SUM(IF(en = 'gallery_scr_view', n, 0)) OVER wu AS u_gal_view,
    SUM(IF(en IN ('search_src_view', 'search_click', 'search_result_scr_view', 'search_complete_click', 'search_trending_click', 'search_result_pic_click'), n, 0)) OVER wu AS u_search,
    SUM(IF(en = 'picture_gift_click', n, 0)) OVER wu AS u_gift_click,
    SUM(IF(en LIKE 'community_%', n, 0)) OVER wu AS u_community,
    SUM(IF(en LIKE 'myzone_%', n, 0)) OVER wu AS u_myzone,
    SUM(day_first) OVER wu AS u_active_days,
    LAST_VALUE(IF(en = 'color_fm_session_end', ts, NULL) IGNORE NULLS) OVER wu AS u_last_cs_end_ts
  FROM sess2
  WINDOW
    ws AS (PARTITION BY uid, sidx ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING),
    wu AS (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING)
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  ts AS view_ts,
  COALESCE(pw_src, '(not set)') AS paywall_source,
  s_pic_open, s_pic_distinct, s_pic_prem, s_cs_end, s_cs_action, s_cs_done, s_cs_pub, s_cs_secs, s_cs_music, s_cs_end_prem,
  s_pick_home, s_pick_gallery, s_pick_myzone, s_pick_community, s_pick_other,
  s_coll_view, s_coll_from_home, s_coll_from_artist, s_coll_from_gallery,
  s_gal_view, s_gal_all, s_gal_new, s_gal_foryou, s_gal_collection,
  s_search, s_artist, s_gift_click, s_gift_onboarding, s_gift_editors, s_gift_weekly, s_blank_canvas,
  s_palette_save, s_music_play, s_myzone, s_community, s_strokes,
  last_cs_dur, last_cs_img_type, last_cs_completed, last_cs_has_action,
  ROUND((ts - last_cs_end_ts) / 1000000, 1) AS sec_since_last_cs_end,
  last_open_img_type, last_pick_src,
  u_pic_open, u_pic_distinct, u_pic_prem, u_cs_done, u_cs_pub, u_cs_action, u_cs_secs, u_cs_music, u_strokes, u_palette_save,
  u_coll_view, u_gal_view, u_search, u_gift_click, u_community, u_myzone, u_active_days,
  ROUND((ts - u_last_cs_end_ts) / 1000000, 1) AS sec_since_u_last_cs_end,
  sidx AS session_idx_in_window
FROM feat
WHERE en = 'paywall_scr_view'
