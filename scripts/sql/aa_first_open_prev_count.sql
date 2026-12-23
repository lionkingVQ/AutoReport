-- Artasy (AA): user mới có phải CÀI LẠI không — tham số previous_first_open_count của sự kiện first_open (GA4 tự ghi số lần first_open
-- trước đó trên cùng bản cài/thiết bị; 0 = lần đầu). Cohort giống aa_paywall_visit_entry.sql (cùng bốn cửa sổ cài, cùng luật first_touch).
-- Mục đích (report onboarding-segment-why-buy, phản biện phần làm thêm 04/10/2026): tách người cài lại khỏi "người mua mới" theo GA4,
--   nhất là nhóm mua ngay ở màn mời mua sau onboarding.
-- Một dòng = một user của cohort. prev_count_max = giá trị lớn nhất của previous_first_open_count trên mọi first_open của user
--   (NULL nếu sự kiện không mang tham số); n_first_open = số sự kiện first_open của user trong khoảng quét.
-- Bỏ debug_event = 1. uid_hash = MD5(user_pseudo_id). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d,
    user_first_touch_timestamp AS uft,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'previous_first_open_count') AS prev_cnt,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name = 'first_open'
),
win AS (
  SELECT 'W1' AS w, DATE '2026-05-14' AS a, DATE '2026-06-05' AS b UNION ALL
  SELECT 'W2', DATE '2026-06-17', DATE '2026-06-19' UNION ALL
  SELECT 'W3', DATE '2026-07-01', DATE '2026-07-05' UNION ALL
  SELECT 'W4', DATE '2026-08-01', DATE '2026-09-22'
),
fo AS (
  SELECT uid, MIN(d) AS d0, MIN(ts) AS fo_ts, MIN(uft) AS uft0,
    MAX(prev_cnt) AS prev_count_max, COUNTIF(prev_cnt IS NOT NULL) AS n_with_param, COUNT(*) AS n_first_open
  FROM base WHERE dbg IS NULL OR dbg != 1 GROUP BY uid
),
cohort AS (
  SELECT f.*, w.w AS cohort_window FROM fo f JOIN win w ON f.d0 BETWEEN w.a AND w.b
  WHERE DATE(TIMESTAMP_MICROS(f.uft0)) BETWEEN w.a AND w.b
)
SELECT
  TO_HEX(MD5(uid)) AS uid_hash, d0, cohort_window, fo_ts, prev_count_max, n_with_param, n_first_open,
  COUNT(*) OVER () AS total_rows
FROM cohort
