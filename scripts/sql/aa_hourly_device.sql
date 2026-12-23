-- Hoạt động theo GIỜ UTC × nền tảng × loại máy × nước — Artasy (AA), 14/05–30/09/2026.
-- Để đổi sang thứ/giờ địa phương của từng nước ở bước phân tích. Cột đếm: cài mới (first_open), phiên (session_start),
-- lượt xem paywall (+ số người), thanh toán (paywall_payment_complete, in_app_purchase), số người hoạt động trong giờ đó.
-- Không đọc event_params → quét nhỏ. Cột *_users là "người-giờ" (cộng qua giờ sẽ đếm một người nhiều lần), không phải DAU.
SELECT
  FORMAT_TIMESTAMP('%Y-%m-%d %H', TIMESTAMP_TRUNC(TIMESTAMP_MICROS(event_timestamp), HOUR)) AS utc_hour,
  platform,
  device.category AS dev_cat,
  IF(geo.country IN ('United States', 'Canada', 'United Kingdom', 'Australia', 'Germany', 'France', 'Vietnam', 'Indonesia', 'Philippines', 'Mexico'), geo.country, 'Other') AS ctry,
  COUNTIF(event_name = 'first_open') AS fo,
  COUNTIF(event_name = 'session_start') AS sess,
  COUNTIF(event_name = 'paywall_scr_view') AS pw_views,
  COUNT(DISTINCT IF(event_name = 'paywall_scr_view', user_pseudo_id, NULL)) AS pw_users,
  COUNTIF(event_name = 'paywall_upgrade_click') AS upg_clicks,
  COUNTIF(event_name = 'paywall_payment_complete') AS pay_ev,
  COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', user_pseudo_id, NULL)) AS pay_users,
  COUNTIF(event_name = 'in_app_purchase') AS iap_ev,
  COUNT(DISTINCT user_pseudo_id) AS active_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
  AND platform IN ('IOS', 'ANDROID')
GROUP BY 1, 2, 3, 4
