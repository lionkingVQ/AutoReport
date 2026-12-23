-- Artasy (AA): mốc thời gian + giá trị của mọi lượt noti_permission trong d0..d0+7 của user mới (cohort giống aa_onboarding_segments_userlevel_v2.sql:
-- W1 14/05–05/06 · W2 17/06–19/06 · W3 01/07–05/07 · W4 01/08–22/09, first touch cùng cửa sổ với d0).
-- Mục đích: cắt quyền thông báo TẠI MỐC (1 giờ / 24 giờ sau first_open) hoặc tại lúc mua — bản v2 chỉ lấy giá trị đầu tiên trong d0..d0+7
-- mà không có mốc giờ, nên không cắt được tại lúc mua (report onboarding-segment-why-buy 02/10/2026, câu Q2).
-- Một dòng = một user có ≥ 1 lượt noti_permission: lượt đầu (mốc micro-giây + giá trị), lượt cuối, chuỗi giá trị theo giây sau first_open.
-- uid_hash = MD5(user_pseudo_id) — khớp users_p1. total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, event_name, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, user_first_touch_timestamp AS uft,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'value') AS pvalue,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND event_name IN ('first_open', 'noti_permission')
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window
  FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
np AS (
  SELECT c.uid, c.fo_ts, e.ts, e.pvalue
  FROM cohort c JOIN ev e ON e.uid = c.uid
  WHERE e.event_name = 'noti_permission' AND IFNULL(e.dbg, 0) != 1
    AND e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash,
  COUNT(*) AS noti_events,
  MIN(ts) AS first_noti_ts,
  ARRAY_AGG(pvalue IGNORE NULLS ORDER BY ts LIMIT 1)[SAFE_OFFSET(0)] AS first_noti_value,
  SAFE_DIVIDE(MIN(ts) - ANY_VALUE(fo_ts), 1000000) AS sec_first_noti_from_fo,
  MAX(ts) AS last_noti_ts,
  ARRAY_AGG(pvalue IGNORE NULLS ORDER BY ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS last_noti_value,
  ARRAY_TO_STRING(ARRAY_AGG(CONCAT(IFNULL(pvalue, '?'), '@', CAST(DIV(ts - fo_ts, 1000000) AS STRING)) ORDER BY ts LIMIT 10), '|') AS noti_seq,
  COUNT(*) OVER () AS total_rows
FROM np
GROUP BY uid
