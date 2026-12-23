-- Mỗi người từng có sự kiện thanh toán trong app (paywall_payment_complete / in_app_purchase) — Artasy (AA), 14/05–30/09/2026.
-- Một dòng = một người: loại máy (device.category), nước, mốc cài (first_open / user_first_touch), mốc trả tiền đầu tiên (UTC micro-giây), gói.
-- Dùng để: đo độ trễ cài → mua, và giờ/thứ mua theo giờ địa phương của người mua, tách theo máy tính bảng / điện thoại.
-- Không đọc event_params nào ngoài product_id của in_app_purchase → quét nhỏ. uid được băm MD5 trước khi ghi ra file.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    device.category AS dev_cat,
    geo.country AS country,
    user_first_touch_timestamp AS uft,
    IF(event_name = 'in_app_purchase', (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'product_id'), NULL) AS pid
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('first_open', 'paywall_payment_complete', 'in_app_purchase')
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  ANY_VALUE(platform) AS platform,
  ANY_VALUE(dev_cat) AS dev_cat,
  ANY_VALUE(country) AS country,
  MIN(uft) AS uft_ts,
  MIN(IF(en = 'first_open', ts, NULL)) AS fo_ts,
  MIN(IF(en = 'paywall_payment_complete', ts, NULL)) AS pay_ts,
  MIN(IF(en = 'in_app_purchase', ts, NULL)) AS iap_ts,
  COUNTIF(en = 'paywall_payment_complete') AS n_pay,
  COUNTIF(en = 'in_app_purchase') AS n_iap,
  ANY_VALUE(pid) AS iap_product
FROM ev
GROUP BY uid
HAVING COUNTIF(en IN ('paywall_payment_complete', 'in_app_purchase')) > 0
