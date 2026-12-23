-- Artasy (AA) GA4 raw export: sự kiện in_app_purchase trên iOS, 21/08–19/10/2026. Dùng kiểm user_id của GA4 có khớp user.id của DB theo giao dịch mua
-- (khớp trong ±180 giây) và tìm người mua chưa có liên kết. Quét lớn: chạy bằng scripts/ga4_bq_query.py kèm --max-gb (đã dùng 25).
SELECT user_id, user_pseudo_id, event_timestamp,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key='product_id') AS product_id,
  (SELECT COALESCE(CAST(value.double_value AS STRING), CAST(value.int_value AS STRING), value.string_value) FROM UNNEST(event_params) WHERE key='price') AS price,
  (SELECT value.string_value FROM UNNEST(event_params) WHERE key='currency') AS currency,
  (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key='debug_event') AS dbg,
  geo.country AS country
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260821' AND '20261019' AND platform='IOS' AND event_name='in_app_purchase'
