-- Gán nguồn cho các lượt paywall_payment_complete KHÔNG có paywall_source — Artasy (AA), GA4 raw export.
-- Cách gán: lấy paywall_source của lượt paywall_scr_view gần nhất TRƯỚC lượt mua của cùng user_pseudo_id.
-- Phép kiểm đi kèm: chạy cùng luật trên các lượt mua CÓ nguồn để xem luật khớp bao nhiêu % (cột match).
-- Loại debug_event = 1 và paywall_source = 'debug'. Cửa sổ 06/08/2026–04/10/2026.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source') AS src
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260806' AND '20261004'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('paywall_scr_view', 'paywall_payment_complete')
    AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
),
w AS (
  SELECT
    uid, ts, en, platform, src,
    LAST_VALUE(IF(en = 'paywall_scr_view', src, NULL) IGNORE NULLS)
      OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS last_view_src,
    LAST_VALUE(IF(en = 'paywall_scr_view', ts, NULL) IGNORE NULLS)
      OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS last_view_ts
  FROM ev
)
SELECT
  platform,
  IF(src IS NULL, 'no_source', 'has_source') AS pay_has_source,
  COALESCE(IF(src IS NULL, last_view_src, src), '(no earlier view)') AS assigned_source,
  CASE
    WHEN last_view_ts IS NULL THEN 'no_view'
    WHEN (ts - last_view_ts) / 1000000 <= 300 THEN 'le_5min'
    WHEN (ts - last_view_ts) / 1000000 <= 3600 THEN 'le_1h'
    ELSE 'gt_1h'
  END AS gap_since_last_view,
  IF(src IS NOT NULL, src = last_view_src, NULL) AS match_with_own_source,
  COUNT(*) AS pay_events
FROM w
WHERE en = 'paywall_payment_complete' AND COALESCE(src, '') != 'debug'
GROUP BY platform, pay_has_source, assigned_source, gap_since_last_view, match_with_own_source
ORDER BY pay_events DESC
