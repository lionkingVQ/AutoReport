-- Artasy (AA): mỗi lượt xem paywall (paywall_scr_view) của user mới trong d0..d0+7 (cohort giống aa_paywall_visits_atrisk.sql) — lượt đó có
-- hiện ưu đãi giới thiệu (paywall_intro_offer_shown, có từ 09–10/07/2026) hay không, và type của paywall (normal / intro_offer).
-- Mục đích: mẫu số phơi nhiễm cho lý do "ưu đãi" (report onboarding-segment-why-buy 02/10/2026) — so CR mỗi lượt có / không hiện ưu đãi
-- trong cùng nhóm khoảnh khắc × kỳ × loại máy.
-- Lượt xem = từ visit_ts tới lượt paywall_scr_view kế tiếp của cùng user (tối đa 600 giây); sự kiện ưu đãi bắn trước lượt xem tối đa
-- 2 giây vẫn tính cho lượt đó. Khớp visits_atrisk bằng (uid_hash, visit_ts). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH ev AS (
  SELECT
    user_pseudo_id AS uid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, user_first_touch_timestamp AS uft,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS ptype,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('first_open', 'paywall_scr_view', 'paywall_intro_offer_shown')
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0
  FROM ev WHERE en = 'first_open' GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
),
cev AS (
  SELECT e.* FROM ev e JOIN cohort c USING (uid)
  WHERE e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY) AND IFNULL(e.dbg, 0) != 1
),
v AS (
  SELECT uid, ts AS visit_ts, pw_src, ptype,
         LEAD(ts) OVER (PARTITION BY uid ORDER BY ts) AS next_visit_ts
  FROM cev WHERE en = 'paywall_scr_view'
),
io AS (SELECT uid, ts AS io_ts, pw_src AS io_src FROM cev WHERE en = 'paywall_intro_offer_shown')
SELECT
  TO_HEX(MD5(v.uid)) AS uid_hash, v.visit_ts, v.pw_src, v.ptype,
  COUNT(io.io_ts) AS intro_events,
  COUNT(io.io_ts) > 0 AS intro_shown,
  SAFE_DIVIDE(MIN(io.io_ts) - v.visit_ts, 1000) AS ms_to_intro,
  COUNTIF(io.io_src = v.pw_src) AS intro_events_same_src,
  COUNT(*) OVER () AS total_rows
FROM v
LEFT JOIN io ON io.uid = v.uid
  AND io.io_ts >= v.visit_ts - 2000000
  AND io.io_ts < LEAST(IFNULL(v.next_visit_ts - 2000000, v.visit_ts + 600000000), v.visit_ts + 600000000)
GROUP BY v.uid, v.visit_ts, v.pw_src, v.ptype
