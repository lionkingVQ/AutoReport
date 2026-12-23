-- CR mua hàng theo từng loại paywall (paywall_source × type × platform) — Artasy (AA), GA4 raw export.
-- Một dòng = paywall_source × type × platform. Đếm lượt (events), lượt khử trùng (user + timestamp) và số user riêng
-- ở 3 bước: paywall_scr_view → paywall_upgrade_click → paywall_payment_complete.
-- Loại: debug_event = 1, paywall_source = 'debug'. Chỉ IOS/ANDROID.
-- Cửa sổ: 06/08/2026–04/10/2026 (60 ngày — toàn bộ bảng GA4 còn trên BigQuery; đổi _TABLE_SUFFIX để lấy kỳ khác).
-- Paywall_source / type là PARAM (event_params). type = normal | intro_offer (có trên cả 3 event).
WITH e AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    COALESCE((SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source'), '(not set)') AS src,
    COALESCE((SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'type'), '(not set)') AS typ
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260806' AND '20261004'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('paywall_scr_view', 'paywall_upgrade_click', 'paywall_payment_complete')
    AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
)
SELECT
  src AS paywall_source,
  typ AS paywall_type,
  platform,
  COUNTIF(en = 'paywall_scr_view') AS view_events,
  COUNT(DISTINCT IF(en = 'paywall_scr_view', CONCAT(uid, '|', CAST(ts AS STRING)), NULL)) AS view_dedup,
  COUNT(DISTINCT IF(en = 'paywall_scr_view', uid, NULL)) AS view_users,
  COUNTIF(en = 'paywall_upgrade_click') AS upgrade_events,
  COUNT(DISTINCT IF(en = 'paywall_upgrade_click', uid, NULL)) AS upgrade_users,
  COUNTIF(en = 'paywall_payment_complete') AS pay_events,
  COUNT(DISTINCT IF(en = 'paywall_payment_complete', CONCAT(uid, '|', CAST(ts AS STRING)), NULL)) AS pay_dedup,
  COUNT(DISTINCT IF(en = 'paywall_payment_complete', uid, NULL)) AS pay_users
FROM e
WHERE src != 'debug'
GROUP BY src, typ, platform
ORDER BY view_events DESC
