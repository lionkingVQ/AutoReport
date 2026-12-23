-- Số lần người mua đã thấy paywall TRƯỚC khi mua, theo loại paywall — Artasy (AA), GA4 raw export.
-- Một dòng = một lượt paywall_payment_complete (đã hash user). Cột:
--   views_same_src = số lượt paywall_scr_view CÙNG paywall_source đã thấy tới lúc mua (gồm lượt dẫn tới mua);
--   views_all      = số lượt paywall_scr_view mọi nguồn tới lúc mua;
--   new_in_window  = user có first_touch từ 06/08/2026 (thấy hết lịch sử paywall trong cửa sổ, không bị cắt đầu).
-- Nguồn lượt mua = paywall_source của chính event; nếu thiếu thì lấy nguồn của lượt xem gần nhất trước đó, chỉ khi cách ≤ 1 giờ.
-- Loại debug_event = 1 và paywall_source = 'debug'. Lượt xem khử trùng theo (user, timestamp). Cửa sổ 06/08–04/10/2026.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid,
    event_timestamp AS ts,
    event_name AS en,
    platform,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source') AS src,
    user_first_touch_timestamp AS uft
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260806' AND '20261004'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('paywall_scr_view', 'paywall_payment_complete')
    AND COALESCE((SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event'), 0) = 0
),
payers AS (SELECT DISTINCT uid FROM ev WHERE en = 'paywall_payment_complete'),
views AS (
  SELECT DISTINCT uid, ts, src FROM ev
  WHERE en = 'paywall_scr_view' AND uid IN (SELECT uid FROM payers) AND COALESCE(src, '') != 'debug'
),
pays AS (
  SELECT uid, ts, ANY_VALUE(platform) AS platform, ANY_VALUE(src) AS src, MIN(uft) AS uft
  FROM ev WHERE en = 'paywall_payment_complete' AND COALESCE(src, '') != 'debug'
  GROUP BY uid, ts
),
j AS (
  SELECT
    p.uid, p.ts AS pay_ts, p.platform, p.src AS src_raw, p.uft,
    COUNT(DISTINCT v.ts) AS views_all,
    ARRAY_AGG(v.src ORDER BY v.ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS last_view_src,
    MAX(v.ts) AS last_view_ts
  FROM pays p
  LEFT JOIN views v ON v.uid = p.uid AND v.ts <= p.ts
  GROUP BY p.uid, p.ts, p.platform, p.src, p.uft
),
a AS (
  SELECT j.*,
    COALESCE(src_raw, IF((pay_ts - last_view_ts) / 1000000 <= 3600, last_view_src, NULL)) AS assigned_src
  FROM j
)
SELECT
  TO_HEX(MD5(a.uid)) AS uid_hash,
  a.platform,
  a.pay_ts,
  a.src_raw,
  a.assigned_src,
  ROW_NUMBER() OVER (PARTITION BY a.uid ORDER BY a.pay_ts) AS pay_rank,
  a.views_all,
  (SELECT COUNT(DISTINCT v.ts) FROM views v WHERE v.uid = a.uid AND v.ts <= a.pay_ts AND v.src = a.assigned_src) AS views_same_src,
  (SELECT MIN(v.ts) FROM views v WHERE v.uid = a.uid AND v.ts <= a.pay_ts AND v.src = a.assigned_src) AS first_same_src_ts,
  a.uft >= UNIX_MICROS(TIMESTAMP('2026-08-06')) AS new_in_window
FROM a
ORDER BY a.pay_ts
