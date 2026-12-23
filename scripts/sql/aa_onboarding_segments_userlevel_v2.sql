-- Artasy (AA) — bản 2 của aa_onboarding_segments_userlevel.sql: mỗi user mới một dòng, cho MỌI cohort cài có đủ 7 ngày dữ liệu GA4.
-- Cohort (theo ngày property, UTC+7) chỉ lấy ngày d0 mà d0..d0+7 không chạm lỗ export: 13–16/06, 27–30/06, 13/07–02/08/2026.
--   Cửa sổ: W1 14/05–05/06 · W2 17/06–19/06 · W3 01/07–05/07 · W4 01/08–22/09 (W4 = đúng cohort bản 1; thực tế bắt đầu 03/08 vì lỗ export).
--   Điều kiện first touch giữ như bản 1: ngày UTC của user_first_touch_timestamp nằm trong CÙNG cửa sổ với d0.
-- Thêm so với bản 1: dbid_hash (= MD5 của user_id GA4 = user.id DB, lấy giá trị xuất hiện nhiều nhất), múi giờ thiết bị, bản OS,
--   mốc mua đầu (ts), các chỉ số usage CẮT TẠI LÚC MUA (*_pre), mốc thời gian phiên đầu, sự kiện cuối trước khi rời.
-- Mua = paywall_payment_complete (bỏ paywall_source='debug') hoặc in_app_purchase; bỏ debug_event=1; bỏ user_type='premium'.
-- Cột total_rows để kiểm không bị cắt khi tải. uid_hash = MD5(user_pseudo_id) như bản 1; không xuất id thô.
-- Chạy: python scripts/bq_extract.py --product AA --only aa_ga4_onboarding_segments_userlevel_v2 --period 2026-05-14:2026-09-30
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, user_id AS dbid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft, platform, device.category AS dev, geo.country AS country, app_info.version AS ver,
    traffic_source.source AS tsrc, traffic_source.medium AS tmed, device.time_zone_offset_seconds AS tzo,
    device.operating_system_version AS osv,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen') AS scr,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'themes') AS themes,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'age') AS age,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'gender') AS gender,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'value') AS pvalue,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'package') AS package,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'product_id') AS product_id,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS utype,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'has_action') AS has_action,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng_ms,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND event_name IN (
      'first_open', 'session_start', 'user_engagement',
      'obd_scr_view', 'obd_name_click', 'obd_name_skip', 'obd_quote_click', 'obd_quote_skip',
      'obd_theme_click', 'obd_theme_skip', 'obd_brush_click', 'obd_brush_skip', 'obd_sign_click', 'obd_sign_skip',
      'obd_complete_click', 'obd_age_click', 'obd_gender_click', 'obd_type_click',
      'obd_age_skip_click', 'obd_gender_skip_click', 'obd_type_skip_click', 'noti_permission',
      'color_fm_scr_view', 'color_fm_session_end', 'community_scr_view',
      'paywall_scr_view', 'paywall_exit_click', 'paywall_upgrade_click', 'paywall_payment_complete', 'in_app_purchase',
      'home_scr_view', 'gallery_scr_view', 'myzone_scr_view', 'collection_scr_view', 'search_src_view',
      'picture_gift_click', 'popup_view', 'notification_open', 'app_remove')
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0,
         ARRAY_AGG(STRUCT(platform, dev, country, ver, tsrc, tmed, tzo, osv) ORDER BY ts LIMIT 1)[OFFSET(0)] AS a
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window
  FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
j AS (
  SELECT c.uid, c.d0, c.fo_ts, c.a, c.cohort_window, e.* EXCEPT (uid)
  FROM cohort c JOIN ev e ON e.uid = c.uid
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
),
fp AS (
  SELECT uid, MIN(ts) AS fp_ts
  FROM j
  WHERE d <= DATE_ADD(d0, INTERVAL 6 DAY) AND IFNULL(dbg, 0) != 1 AND IFNULL(utype, 'free') != 'premium'
    AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')
  GROUP BY uid
),
uidmap AS (
  SELECT uid, ARRAY_AGG(dbid ORDER BY n DESC, dbid LIMIT 1)[OFFSET(0)] AS dbid
  FROM (SELECT uid, dbid, COUNT(*) AS n FROM j WHERE dbid IS NOT NULL GROUP BY 1, 2)
  GROUP BY uid
),
jj AS (
  SELECT j.*, fp.fp_ts, (fp.fp_ts IS NULL OR j.ts < fp.fp_ts) AS pre
  FROM j LEFT JOIN fp USING (uid)
),
agg AS (
  SELECT
    uid,
    ANY_VALUE(d0) AS d0, ANY_VALUE(cohort_window) AS cohort_window, ANY_VALUE(fo_ts) AS fo_ts, ANY_VALUE(fp_ts) AS fp_ts,
    ANY_VALUE(a.platform) AS platform, ANY_VALUE(a.dev) AS device, ANY_VALUE(a.country) AS country, ANY_VALUE(a.ver) AS app_version,
    ANY_VALUE(a.tsrc) AS traffic_source, ANY_VALUE(a.tmed) AS traffic_medium, ANY_VALUE(a.tzo) AS tz_offset_s, ANY_VALUE(a.osv) AS os_version,
    COUNTIF(dbg = 1) > 0 AS debug_user,
    -- onboarding (giống bản 1)
    ARRAY_AGG(IF(event_name = 'obd_scr_view', scr, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS obd_flow,
    COUNTIF(event_name = 'obd_scr_view' AND d <= DATE_ADD(d0, INTERVAL 1 DAY)) > 0 AS obd_seen,
    COUNTIF(event_name = 'obd_complete_click' AND d <= DATE_ADD(d0, INTERVAL 1 DAY)) > 0 AS obd_completed,
    SAFE_DIVIDE(MIN(IF(event_name = 'obd_complete_click', ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_obd_complete,
    CASE WHEN COUNTIF(event_name = 'obd_name_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_name_skip') > 0 THEN 'skip' END AS step_name,
    CASE WHEN COUNTIF(event_name = 'obd_quote_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_quote_skip') > 0 THEN 'skip' END AS step_quote,
    CASE WHEN COUNTIF(event_name = 'obd_theme_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_theme_skip') > 0 THEN 'skip' END AS step_theme,
    CASE WHEN COUNTIF(event_name = 'obd_brush_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_brush_skip') > 0 THEN 'skip' END AS step_brush,
    CASE WHEN COUNTIF(event_name = 'obd_sign_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_sign_skip') > 0 THEN 'skip' END AS step_sign,
    CASE WHEN COUNTIF(event_name = 'obd_age_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_age_skip_click') > 0 THEN 'skip' END AS step_age,
    CASE WHEN COUNTIF(event_name = 'obd_gender_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_gender_skip_click') > 0 THEN 'skip' END AS step_gender,
    CASE WHEN COUNTIF(event_name = 'obd_type_click') > 0 THEN 'click' WHEN COUNTIF(event_name = 'obd_type_skip_click') > 0 THEN 'skip' END AS step_type,
    ARRAY_AGG(IF(event_name = 'obd_theme_click', themes, NULL) IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS themes,
    ARRAY_AGG(IF(event_name = 'obd_age_click', age, NULL) IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS age,
    ARRAY_AGG(IF(event_name = 'obd_gender_click', gender, NULL) IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS gender,
    ARRAY_AGG(IF(event_name = 'obd_type_click', ptype, NULL) IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS content_type,
    ARRAY_AGG(IF(event_name = 'noti_permission', pvalue, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS noti_permission,
    -- retention (giống bản 1)
    COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 1 DAY)) > 0 AS active_d1,
    COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 3 DAY)) > 0 AS active_d3,
    COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 7 DAY)) > 0 AS active_d7,
    COUNT(DISTINCT IF(event_name IN ('session_start', 'user_engagement') AND d <= DATE_ADD(d0, INTERVAL 6 DAY), d, NULL)) AS active_days_7d,
    -- usage 7 ngày (giống bản 1, GỒM cả sau khi mua)
    COUNTIF(event_name = 'session_start' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS sessions_7d,
    ROUND(SUM(IF(event_name = 'user_engagement' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), eng_ms, 0)) / 60000, 2) AS engaged_min_7d,
    COUNTIF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS color_sessions_7d,
    ROUND(SUM(IF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), dur, 0)) / 60, 2) AS color_min_7d,
    COUNTIF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY) AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_7d,
    COUNTIF(event_name = 'community_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS community_views_7d,
    COUNTIF(event_name = 'paywall_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS paywall_views_7d,
    COUNTIF(event_name = 'paywall_upgrade_click' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS upgrade_clicks_7d,
    -- usage CẮT TẠI LÚC MUA (trong d0..d0+6)
    COUNTIF(pre AND event_name = 'session_start' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS sessions_pre,
    ROUND(SUM(IF(pre AND event_name = 'user_engagement' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), eng_ms, 0)) / 60000, 2) AS engaged_min_pre,
    COUNT(DISTINCT IF(pre AND event_name IN ('session_start', 'user_engagement') AND d <= DATE_ADD(d0, INTERVAL 6 DAY), d, NULL)) AS active_days_pre,
    COUNTIF(pre AND event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS color_sessions_pre,
    COUNTIF(pre AND event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY) AND UPPER(has_action) IN ('TRUE', '1')) AS color_sessions_action_pre,
    ROUND(SUM(IF(pre AND event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), dur, 0)) / 60, 2) AS color_min_pre,
    COUNTIF(pre AND event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY) AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_pre,
    COUNTIF(pre AND event_name = 'community_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS community_views_pre,
    COUNTIF(pre AND event_name = 'home_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS home_views_pre,
    COUNTIF(pre AND event_name = 'gallery_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS gallery_views_pre,
    COUNTIF(pre AND event_name = 'collection_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS collection_views_pre,
    COUNTIF(pre AND event_name = 'search_src_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS search_views_pre,
    COUNTIF(pre AND event_name = 'myzone_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS myzone_views_pre,
    COUNTIF(pre AND event_name = 'picture_gift_click' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS gift_clicks_pre,
    COUNTIF(pre AND event_name = 'notification_open' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS noti_opens_pre,
    COUNTIF(pre AND event_name = 'paywall_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS paywall_views_pre,
    COUNTIF(pre AND event_name = 'paywall_exit_click' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS paywall_exits_pre,
    COUNTIF(pre AND event_name = 'paywall_upgrade_click' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS upgrade_clicks_pre,
    -- mua
    COUNTIF(d <= DATE_ADD(d0, INTERVAL 6 DAY) AND IFNULL(dbg, 0) != 1
            AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')) > 0 AS purchased_7d,
    COUNTIF(d = d0 AND IFNULL(dbg, 0) != 1
            AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')) > 0 AS purchased_d0,
    ARRAY_AGG(IF(event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug', package, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_package,
    ARRAY_AGG(IF(event_name = 'in_app_purchase', product_id, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_product_id,
    ARRAY_AGG(IF(event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug', pw_src, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_purchase_paywall_source,
    -- mốc phiên đầu (giây kể từ first_open)
    SAFE_DIVIDE(MIN(IF(event_name = 'paywall_scr_view', ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_first_paywall,
    ARRAY_AGG(IF(event_name = 'paywall_scr_view', pw_src, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_paywall_source,
    SAFE_DIVIDE(MIN(IF(event_name = 'paywall_exit_click', ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_first_paywall_exit,
    SAFE_DIVIDE(MIN(IF(event_name = 'color_fm_scr_view', ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_first_fm,
    SAFE_DIVIDE(MIN(IF(event_name = 'color_fm_session_end' AND UPPER(has_action) IN ('TRUE', '1'), ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_first_action_session,
    SAFE_DIVIDE(MIN(IF(event_name = 'color_fm_session_end' AND UPPER(is_completed) IN ('TRUE', '1'), ts, NULL)) - ANY_VALUE(fo_ts), 1e6) AS sec_to_first_completed,
    SAFE_DIVIDE(MAX(ts) - ANY_VALUE(fo_ts), 1e6) AS sec_to_last_event_7d,
    ARRAY_TO_STRING(ARRAY_AGG(IF(event_name IN ('session_start', 'user_engagement'), NULL,
        CONCAT(event_name, IF(pw_src IS NULL, '', CONCAT(':', pw_src)))) IGNORE NULLS ORDER BY ts DESC LIMIT 3), '>') AS last3_events,
    COUNTIF(event_name = 'app_remove') > 0 AS app_removed_7d
  FROM jj
  GROUP BY uid
)
SELECT
  TO_HEX(MD5(agg.uid)) AS uid_hash,
  IF(m.dbid IS NULL, NULL, TO_HEX(MD5(CAST(m.dbid AS STRING)))) AS dbid_hash,
  agg.* EXCEPT (uid),
  COUNT(*) OVER () AS total_rows
FROM agg LEFT JOIN uidmap m USING (uid)
