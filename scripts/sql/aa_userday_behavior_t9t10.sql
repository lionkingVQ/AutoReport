-- Hành vi in-app Artasy (AA) theo NGƯỜI × NGÀY — Android + iOS mọi thị trường, 05/09–03/11/2026 (bảng cũ hơn 05/09 đã tự hết hạn 60 ngày).
-- Dùng cho báo cáo T9 (05–30/09) vs T10 (06–31/10), mỗi bên 26 ngày; phần đuôi tới 03/11 chỉ để quan sát retention D1/D3/D7 của cohort cuối kỳ.
-- Mỗi dòng = 1 user_pseudo_id × 1 ngày có ≥1 event. Mọi phép chia (event/user, phiên/user, phút/user…) làm ở bước phân tích: tổng ÷ tổng user-ngày hoạt động.
-- "Còn dùng Dk" = có session_start đúng ngày d0+k (cùng định nghĩa aa_retention_d1d3d7_app_daily.sql). Thời gian dùng app = tổng engagement_time_msec (mọi event).
-- Thời gian tô tranh = tổng duration_seconds của color_fm_session_end. Lượt tô xong = is_completed TRUE. Color Peek = các event color_peek_*.
-- Paywall: thấy = paywall_scr_view; mua = paywall_payment_complete. pw_last_ts / day_last_ts (micro giây) để đo "rời app ngay sau paywall".
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS d,
  user_pseudo_id AS uid,
  ARRAY_AGG(platform ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS plat,
  ARRAY_AGG(geo.country ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS country,
  COUNT(*) AS events,
  COUNTIF(event_name = 'session_start') AS sessions,
  SUM(IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0)) AS eng_msec,
  COUNTIF(event_name = 'first_open') AS first_open,
  COUNTIF(event_name = 'color_fm_scr_view') AS color_scr_view,
  COUNTIF(event_name = 'color_fm_session_end') AS color_sessions,
  SUM(IF(event_name = 'color_fm_session_end',
      IFNULL((SELECT COALESCE(ep.value.int_value, SAFE_CAST(ep.value.string_value AS INT64)) FROM UNNEST(event_params) ep WHERE ep.key = 'duration_seconds'), 0), 0)) AS color_sec,
  COUNTIF(event_name = 'color_fm_session_end' AND (SELECT UPPER(IFNULL(ep.value.string_value, CAST(ep.value.int_value AS STRING))) IN ('TRUE', '1') FROM UNNEST(event_params) ep WHERE ep.key = 'is_completed')) AS color_done,
  COUNTIF(event_name = 'color_fm_session_end' AND (SELECT UPPER(IFNULL(ep.value.string_value, CAST(ep.value.int_value AS STRING))) IN ('TRUE', '1') FROM UNNEST(event_params) ep WHERE ep.key = 'active_color_peek')) AS color_sessions_peek,
  SUM(IF(event_name = 'color_fm_session_end' AND (SELECT UPPER(IFNULL(ep.value.string_value, CAST(ep.value.int_value AS STRING))) IN ('TRUE', '1') FROM UNNEST(event_params) ep WHERE ep.key = 'active_color_peek'),
      IFNULL((SELECT COALESCE(ep.value.int_value, SAFE_CAST(ep.value.string_value AS INT64)) FROM UNNEST(event_params) ep WHERE ep.key = 'duration_seconds'), 0), 0)) AS color_sec_peek,
  COUNTIF(event_name = 'color_fm_session_end' AND (SELECT UPPER(IFNULL(ep.value.string_value, CAST(ep.value.int_value AS STRING))) IN ('TRUE', '1') FROM UNNEST(event_params) ep WHERE ep.key = 'active_color_peek')
          AND (SELECT UPPER(IFNULL(ep.value.string_value, CAST(ep.value.int_value AS STRING))) IN ('TRUE', '1') FROM UNNEST(event_params) ep WHERE ep.key = 'is_completed')) AS color_done_peek,
  COUNTIF(event_name = 'color_peek_icon_click') AS peek_icon_click,
  COUNTIF(event_name = 'color_peek_scr_view') AS peek_scr_view,
  COUNTIF(event_name = 'color_peek_version_selected') AS peek_version_selected,
  COUNTIF(event_name = 'color_peek_floating_view') AS peek_floating_view,
  COUNTIF(event_name = 'color_peek_floating_eyedrop') AS peek_eyedrop,
  COUNTIF(event_name = 'color_peek_floating_resize') AS peek_resize,
  COUNTIF(event_name = 'color_peek_floating_palette_click') AS peek_palette_click,
  COUNTIF(event_name = 'paywall_scr_view') AS pw_view,
  COUNTIF(event_name = 'paywall_exit_click') AS pw_exit,
  COUNTIF(event_name = 'paywall_upgrade_click') AS pw_upgrade_click,
  COUNTIF(event_name = 'paywall_package_click') AS pw_package_click,
  COUNTIF(event_name = 'paywall_payment_complete') AS pw_pay_complete,
  COUNTIF(event_name = 'in_app_purchase') AS iap,
  MAX(IF(event_name = 'paywall_scr_view', event_timestamp, NULL)) AS pw_last_ts,
  MAX(event_timestamp) AS day_last_ts
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260905' AND '20261103'
  AND platform IN ('IOS', 'ANDROID')
GROUP BY d, uid
