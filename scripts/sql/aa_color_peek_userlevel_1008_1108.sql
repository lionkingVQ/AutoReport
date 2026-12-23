-- AA: Color Peek — mỗi người dùng 1 dòng, 08/10–08/11/2026 (Android + iOS, mọi thị trường).
-- Dùng để so chất lượng + engagement của người đã dùng Color Peek với người chưa dùng: retention D1/D3/D7 (session_start đúng ngày d0+k, chỉ cohort first_open trong kỳ),
-- thời gian dùng app, số ngày hoạt động, tô tranh, paywall, mua. user_type = tham số user_type của event (free/premium).
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, event_name AS e, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    platform AS plat, geo.country AS country, app_info.version AS ver,
    traffic_source.medium AS src_medium, traffic_source.name AS src_name,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS ps,
    IFNULL((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'engagement_time_msec'), 0) AS eng,
    (SELECT UPPER(IFNULL(value.string_value, CAST(value.int_value AS STRING))) FROM UNNEST(event_params) WHERE key = 'is_completed') AS done,
    (SELECT UPPER(IFNULL(value.string_value, CAST(value.int_value AS STRING))) FROM UNNEST(event_params) WHERE key = 'active_color_peek') AS apk,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261008' AND '20261108' AND platform IN ('IOS', 'ANDROID')
)
SELECT
  uid,
  ARRAY_AGG(plat ORDER BY ts LIMIT 1)[OFFSET(0)] AS plat,
  ARRAY_AGG(country ORDER BY ts LIMIT 1)[OFFSET(0)] AS country,
  ARRAY_AGG(ver ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS ver_last,
  ARRAY_AGG(src_medium ORDER BY ts LIMIT 1)[OFFSET(0)] AS src_medium,
  ARRAY_AGG(src_name ORDER BY ts LIMIT 1)[OFFSET(0)] AS src_name,
  ARRAY_AGG(ut IGNORE NULLS ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS ut_last,
  MIN(IF(e = 'first_open', d, NULL)) AS first_open_d,
  MIN(d) AS first_seen_d,
  COUNT(DISTINCT d) AS active_days,
  COUNTIF(e = 'session_start') AS sessions,
  SUM(eng) AS eng_msec,
  ARRAY_TO_STRING(ARRAY_AGG(DISTINCT IF(e = 'session_start', CAST(d AS STRING), NULL) IGNORE NULLS ORDER BY IF(e = 'session_start', CAST(d AS STRING), NULL)), ',') AS sess_days,
  COUNTIF(e = 'color_fm_scr_view') AS color_scr_view,
  COUNTIF(e = 'color_fm_session_end') AS color_sessions,
  SUM(IF(e = 'color_fm_session_end', IFNULL(dur, 0), 0)) AS color_sec,
  COUNTIF(e = 'color_fm_session_end' AND done IN ('TRUE', '1')) AS color_done,
  COUNTIF(e = 'color_fm_session_end' AND apk IN ('TRUE', '1')) AS color_sessions_peek,
  COUNTIF(e = 'color_fm_session_end' AND apk IN ('TRUE', '1') AND done IN ('TRUE', '1')) AS color_done_peek,
  COUNTIF(e = 'color_peek_icon_click') AS pk_icon_click,
  COUNTIF(e = 'color_peek_scr_view') AS pk_scr_view,
  COUNTIF(e = 'color_peek_version_selected') AS pk_version_selected,
  COUNTIF(e = 'color_peek_floating_view') AS pk_floating_view,
  COUNTIF(e = 'color_peek_floating_eyedrop') AS pk_eyedrop,
  COUNTIF(e = 'color_peek_floating_resize') AS pk_resize,
  COUNTIF(e = 'color_peek_floating_palette_click') AS pk_palette_click,
  COUNT(DISTINCT IF(STARTS_WITH(e, 'color_peek'), d, NULL)) AS pk_days,
  MIN(IF(STARTS_WITH(e, 'color_peek'), d, NULL)) AS pk_first_d,
  COUNTIF(e = 'paywall_scr_view') AS pw_view,
  COUNTIF(e = 'paywall_scr_view' AND ps = 'color_peek') AS pw_view_peek,
  COUNTIF(e = 'paywall_payment_complete') AS pay_complete,
  COUNTIF(e = 'paywall_payment_complete' AND ps = 'color_peek') AS pay_complete_peek,
  MIN(IF(e = 'paywall_payment_complete', d, NULL)) AS pay_first_d
FROM ev
GROUP BY uid
