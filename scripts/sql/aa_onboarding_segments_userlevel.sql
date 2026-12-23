-- Artasy (AA): mỗi user mới một dòng — lựa chọn ở onboarding, mức dùng app 7 ngày đầu, retention D1/D7, paywall và mua trong 7 ngày.
-- Dùng để chia segment theo hành vi onboarding và so usage + CR giữa các segment (tách nền tảng × loại máy × thị trường khi đọc).
-- Cohort: user có user_first_touch_timestamp và first_open trong 01/08–22/09/2026 (quan sát tới d0+7 ≤ 29/09/2026).
-- uid băm MD5, không xuất user_pseudo_id. Cửa sổ cố định trong SQL nên chạy với --period 2026-08-01:2026-09-30.
-- Mua = paywall_payment_complete (bỏ paywall_source='debug') hoặc in_app_purchase, bỏ lượt debug_event=1.
-- "Còn dùng ngày d0+k" = có session_start đúng ngày d0+k (event_date theo múi giờ property), cùng định nghĩa aa_retention_d1d3_us_ios.sql.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft, platform, device.category AS dev, geo.country AS country, app_info.version AS ver,
    traffic_source.source AS tsrc, traffic_source.medium AS tmed,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'firebase_screen') AS scr,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'themes') AS themes,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'age') AS age,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'gender') AS gender,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'value') AS pvalue,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'package') AS package,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'product_id') AS product_id,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS is_completed,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'engagement_time_msec') AS eng_ms,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260930'
    AND event_name IN (
      'first_open', 'session_start', 'user_engagement',
      'obd_scr_view', 'obd_name_click', 'obd_name_skip', 'obd_quote_click', 'obd_quote_skip',
      'obd_theme_click', 'obd_theme_skip', 'obd_brush_click', 'obd_brush_skip', 'obd_sign_click', 'obd_sign_skip',
      'obd_complete_click', 'obd_age_click', 'obd_gender_click', 'obd_type_click',
      'obd_age_skip_click', 'obd_gender_skip_click', 'obd_type_skip_click', 'noti_permission',
      'color_fm_scr_view', 'color_fm_session_end', 'community_scr_view',
      'paywall_scr_view', 'paywall_upgrade_click', 'paywall_payment_complete', 'in_app_purchase')
),
cohort AS (
  SELECT uid,
         MIN(d) AS d0, MIN(ts) AS fo_ts,
         ARRAY_AGG(STRUCT(platform, dev, country, ver, tsrc, tmed) ORDER BY ts LIMIT 1)[OFFSET(0)] AS a
  FROM ev
  WHERE event_name = 'first_open'
  GROUP BY uid
  HAVING MIN(d) BETWEEN '2026-08-01' AND '2026-09-22'
     AND DATE(TIMESTAMP_MICROS(MIN(uft))) BETWEEN '2026-08-01' AND '2026-09-22'
),
j AS (
  SELECT c.uid, c.d0, c.fo_ts, c.a, e.*  EXCEPT (uid)
  FROM cohort c JOIN ev e ON e.uid = c.uid
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  ANY_VALUE(d0) AS d0,
  ANY_VALUE(a.platform) AS platform, ANY_VALUE(a.dev) AS device, ANY_VALUE(a.country) AS country, ANY_VALUE(a.ver) AS app_version,
  ANY_VALUE(a.tsrc) AS traffic_source, ANY_VALUE(a.tmed) AS traffic_medium,
  COUNTIF(dbg = 1) > 0 AS debug_user,
  -- onboarding (d0..d0+1)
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
  -- retention
  COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 1 DAY)) > 0 AS active_d1,
  COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 3 DAY)) > 0 AS active_d3,
  COUNTIF(event_name = 'session_start' AND d = DATE_ADD(d0, INTERVAL 7 DAY)) > 0 AS active_d7,
  COUNT(DISTINCT IF(event_name IN ('session_start', 'user_engagement') AND d <= DATE_ADD(d0, INTERVAL 6 DAY), d, NULL)) AS active_days_7d,
  -- usage 7 ngày đầu (d0..d0+6)
  COUNTIF(event_name = 'session_start' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS sessions_7d,
  ROUND(SUM(IF(event_name = 'user_engagement' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), eng_ms, 0)) / 60000, 2) AS engaged_min_7d,
  COUNTIF(event_name = 'color_fm_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS fm_views_7d,
  COUNTIF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS color_sessions_7d,
  ROUND(SUM(IF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY), dur, 0)) / 60, 2) AS color_min_7d,
  COUNTIF(event_name = 'color_fm_session_end' AND d <= DATE_ADD(d0, INTERVAL 6 DAY) AND UPPER(is_completed) IN ('TRUE', '1')) AS completed_7d,
  COUNTIF(event_name = 'color_fm_session_end' AND d = d0) AS color_sessions_d0,
  COUNTIF(event_name = 'community_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS community_views_7d,
  -- paywall và mua 7 ngày đầu
  COUNTIF(event_name = 'paywall_scr_view' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS paywall_views_7d,
  COUNTIF(event_name = 'paywall_upgrade_click' AND d <= DATE_ADD(d0, INTERVAL 6 DAY)) AS upgrade_clicks_7d,
  COUNTIF(d <= DATE_ADD(d0, INTERVAL 6 DAY) AND IFNULL(dbg, 0) != 1
          AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')) > 0 AS purchased_7d,
  COUNTIF(d = d0 AND IFNULL(dbg, 0) != 1
          AND ((event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug') OR event_name = 'in_app_purchase')) > 0 AS purchased_d0,
  ARRAY_AGG(IF(event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug', package, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_package,
  ARRAY_AGG(IF(event_name = 'in_app_purchase', product_id, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_product_id,
  ARRAY_AGG(IF(event_name = 'paywall_payment_complete' AND IFNULL(pw_src, '') != 'debug', pw_src, NULL) IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_purchase_paywall_source
FROM j
GROUP BY uid
