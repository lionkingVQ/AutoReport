-- Artasy (AA): hành trình theo NGÀY của user mới (cùng cohort với aa_onboarding_segments_userlevel_v2.sql) — mỗi dòng = user × ngày offset 0..7 có hoạt động.
-- Phiên, phút tương tác, giờ địa phương (theo device.time_zone_offset_seconds) của sự kiện đầu ngày, số sự kiện theo nhóm tính năng,
-- lượt paywall theo nhóm khoảnh khắc (G1/G2/O1/U1/U2/U3/X), lượt thoát/nâng cấp, mua; tách phần TRƯỚC và SAU lúc mua đầu.
-- Nhóm khoảnh khắc theo paywall_source: G1 onboarding · G2 app_launch · O1 intro_offer_paywall, after_fm_session ·
--   U1 premium_pic, premium_collection · U2 premium_palette, demo_brush, color_peek, blank_canvas ·
--   U3 app_bar, intro_floating_button, home_banner, remove_ads · X còn lại (debug bị loại ở bước đọc).
-- uid_hash = MD5(user_pseudo_id). Cột total_rows để kiểm không bị cắt. Cửa sổ cố định: chạy với --period 2026-05-14:2026-09-30.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft, device.time_zone_offset_seconds AS tzo,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng_ms,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND event_name IN (
      'first_open', 'session_start', 'user_engagement', 'color_fm_scr_view', 'color_fm_session_end',
      'home_scr_view', 'gallery_scr_view', 'collection_scr_view', 'search_src_view', 'myzone_scr_view', 'community_scr_view',
      'community_post_detail_view', 'community_post_like', 'community_publish_click', 'picture_gift_click', 'popup_view',
      'notification_open', 'color_peek_icon_click', 'color_fm_palette_color_save', 'music_mood_play', 'blank_canvas_scr_view',
      'intro_offer_floating_click', 'home_banner_click',
      'paywall_scr_view', 'paywall_exit_click', 'paywall_upgrade_click', 'paywall_payment_complete', 'in_app_purchase')
),
win AS (
  SELECT DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0
  FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
cohort AS (
  SELECT f.* FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
j AS (
  SELECT c.uid, c.d0, c.fo_ts, e.* EXCEPT (uid),
    CASE
      WHEN e.pw_src = 'onboarding' THEN 'G1'
      WHEN e.pw_src = 'app_launch' THEN 'G2'
      WHEN e.pw_src IN ('intro_offer_paywall', 'after_fm_session') THEN 'O1'
      WHEN e.pw_src IN ('premium_pic', 'premium_collection') THEN 'U1'
      WHEN e.pw_src IN ('premium_palette', 'demo_brush', 'color_peek', 'blank_canvas') THEN 'U2'
      WHEN e.pw_src IN ('app_bar', 'intro_floating_button', 'home_banner', 'remove_ads') THEN 'U3'
      WHEN e.pw_src = 'debug' THEN 'DBG'
      ELSE 'X' END AS mclass
  FROM cohort c JOIN ev e ON e.uid = c.uid
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
),
fp AS (
  SELECT uid, MIN(ts) AS fp_ts FROM j
  WHERE IFNULL(dbg, 0) != 1 AND IFNULL(utype, 'free') != 'premium'
    AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')
  GROUP BY uid
),
jj AS (SELECT j.*, fp.fp_ts, (fp.fp_ts IS NULL OR j.ts < fp.fp_ts) AS pre FROM j LEFT JOIN fp USING (uid))
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  DATE_DIFF(d, ANY_VALUE(d0), DAY) AS day_offset,
  ANY_VALUE(d0) AS d0,
  LOGICAL_OR(fp_ts IS NOT NULL AND DATE(TIMESTAMP_MICROS(fp_ts), '+07:00') = d) AS purchase_day,
  MOD(CAST(FLOOR((MIN(ts) / 1e6 + IFNULL(ANY_VALUE(tzo), 0)) / 3600) AS INT64), 24) AS first_local_hour,
  COUNTIF(event_name = 'session_start') AS sessions,
  COUNTIF(event_name = 'session_start' AND pre) AS sessions_pre,
  ROUND(SUM(IF(event_name = 'user_engagement', eng_ms, 0)) / 60000, 2) AS engaged_min,
  ROUND(SUM(IF(event_name = 'user_engagement' AND pre, eng_ms, 0)) / 60000, 2) AS engaged_min_pre,
  COUNTIF(event_name = 'color_fm_scr_view' AND pre) AS fm_views_pre,
  COUNTIF(event_name = 'color_fm_session_end' AND pre) AS color_sessions_pre,
  COUNTIF(event_name = 'color_fm_session_end' AND pre AND UPPER(has_action) IN ('TRUE', '1')) AS color_sessions_action_pre,
  ROUND(SUM(IF(event_name = 'color_fm_session_end' AND pre, dur, 0)) / 60, 2) AS color_min_pre,
  COUNTIF(event_name = 'color_fm_session_end' AND pre AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_pre,
  COUNTIF(event_name = 'color_fm_session_end' AND NOT pre) AS color_sessions_post,
  ROUND(SUM(IF(event_name = 'color_fm_session_end' AND NOT pre, dur, 0)) / 60, 2) AS color_min_post,
  COUNTIF(event_name = 'home_scr_view' AND pre) AS home_pre,
  COUNTIF(event_name = 'gallery_scr_view' AND pre) AS gallery_pre,
  COUNTIF(event_name = 'collection_scr_view' AND pre) AS collection_pre,
  COUNTIF(event_name = 'search_src_view' AND pre) AS search_pre,
  COUNTIF(event_name = 'myzone_scr_view' AND pre) AS myzone_pre,
  COUNTIF(event_name = 'community_scr_view' AND pre) AS community_pre,
  COUNTIF(event_name IN ('community_post_detail_view', 'community_post_like', 'community_publish_click') AND pre) AS community_actions_pre,
  COUNTIF(event_name = 'picture_gift_click' AND pre) AS gift_clicks_pre,
  COUNTIF(event_name = 'popup_view' AND pre) AS popup_views_pre,
  COUNTIF(event_name = 'notification_open' AND pre) AS noti_opens_pre,
  COUNTIF(event_name = 'color_peek_icon_click' AND pre) AS color_peek_pre,
  COUNTIF(event_name = 'color_fm_palette_color_save' AND pre) AS palette_saves_pre,
  COUNTIF(event_name = 'music_mood_play' AND pre) AS music_pre,
  COUNTIF(event_name = 'blank_canvas_scr_view' AND pre) AS blank_canvas_pre,
  COUNTIF(event_name IN ('intro_offer_floating_click', 'home_banner_click') AND pre) AS offer_button_clicks_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'G1') AS pw_G1_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'G2') AS pw_G2_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'O1') AS pw_O1_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'U1') AS pw_U1_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'U2') AS pw_U2_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'U3') AS pw_U3_pre,
  COUNTIF(event_name = 'paywall_scr_view' AND pre AND mclass = 'X') AS pw_X_pre,
  COUNTIF(event_name = 'paywall_exit_click' AND pre) AS pw_exits_pre,
  COUNTIF(event_name = 'paywall_upgrade_click' AND pre) AS pw_upgrades_pre,
  COUNTIF(IFNULL(dbg, 0) != 1 AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')) AS purchase_events,
  COUNT(*) OVER () AS total_rows
FROM jj
GROUP BY uid, d
