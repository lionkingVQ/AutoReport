-- AA — số sự kiện mua trong app theo ngày × nền tảng (GA4 BigQuery), 01/09–03/10/2026, để đếm thử đối chiếu `Số đơn` của Business Metrics.
-- Hai event mua: in_app_purchase (SDK ghi theo giao dịch store) và paywall_payment_complete (app tự bắn sau paywall).
-- ngay_ga4 = event_date theo múi giờ cấu hình của property; ngay_vn = ngày theo giờ VN (UTC+7) tính từ event_timestamp.
-- Chỉ đọc cột event_name, platform, event_date, event_timestamp, user_pseudo_id → quét nhỏ.
SELECT
  event_date AS ngay_ga4,
  DATE(TIMESTAMP_MICROS(event_timestamp), 'Asia/Ho_Chi_Minh') AS ngay_vn,
  platform,
  COUNTIF(event_name = 'in_app_purchase') AS iap_events,
  COUNT(DISTINCT IF(event_name = 'in_app_purchase', user_pseudo_id, NULL)) AS iap_users,
  COUNTIF(event_name = 'paywall_payment_complete') AS pay_complete_events,
  COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', user_pseudo_id, NULL)) AS pay_complete_users
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260831' AND '20261003'
  AND event_name IN ('in_app_purchase', 'paywall_payment_complete')
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
