-- JP, Android — so sánh "mua tại D0/D1" vs "không mua tại D0/D1" theo cohort cài đặt.
-- Cohort cài đặt: first_open 2026-08-01..2026-09-30 (theo yêu cầu AnhBTN 15/10).
-- D30 chỉ đủ chín cho cohort cài <=2026-09-15 tính đến hôm nay 2026-10-15; cohort cài
-- cuối tháng 9 sẽ CHƯA có D30 đầy đủ (thiếu dữ liệu tự nhiên do hạn chót chưa tới).
-- Trả 3 khối trong 1 lượt quét: (1) cờ payer_d0d1 + retention D1/D3/D7/D14/D30 theo ngày quan sát,
-- (2) hành vi CHỈ trong D0-D1 so sánh 2 nhóm, (3) với nhóm mua D0/D1: event ngay TRƯỚC giao dịch đầu
-- tiên (độ trễ tính bằng phút) để tìm "điểm chạm oh-wow".
WITH cohort AS (
  SELECT DISTINCT user_pseudo_id, PARSE_DATE('%Y%m%d', event_date) AS install_date
  FROM `handy-platform-656.analytics_151427231.events_*`
  WHERE event_name = 'first_open'
    AND _TABLE_SUFFIX BETWEEN '20260801' AND '20260930'
    AND platform = 'ANDROID'
    AND geo.country = 'Japan'
),
ev AS (
  SELECT
    e.user_pseudo_id,
    c.install_date,
    PARSE_DATE('%Y%m%d', e.event_date) AS ev_date,
    DATE_DIFF(PARSE_DATE('%Y%m%d', e.event_date), c.install_date, DAY) AS day_offset,
    e.event_name,
    e.event_timestamp,
    (SELECT value.string_value FROM UNNEST(e.event_params) WHERE key = 'product_id') AS p_product_id,
    (SELECT value.string_value FROM UNNEST(e.event_params) WHERE key = 'package_id') AS p_package_id,
    (SELECT COALESCE(value.double_value, CAST(value.int_value AS FLOAT64)) FROM UNNEST(e.event_params) WHERE key = 'price') AS p_price
  FROM `handy-platform-656.analytics_151427231.events_*` e
  JOIN cohort c USING (user_pseudo_id)
  WHERE e.platform = 'ANDROID'
    AND e._TABLE_SUFFIX BETWEEN '20260801' AND '20261015'
),
-- Cờ mua tại D0/D1 + mốc thời gian giao dịch đầu tiên trong D0-D1
payer_flag AS (
  SELECT
    user_pseudo_id,
    MIN(IF(event_name IN ('purchased','in_app_purchase','subscription_started') AND day_offset IN (0,1), event_timestamp, NULL)) AS first_purchase_ts
  FROM ev
  GROUP BY user_pseudo_id
),
-- Retention: active (user_engagement) theo từng day_offset
retention AS (
  SELECT
    p.user_pseudo_id,
    IF(p.first_purchase_ts IS NOT NULL, 'payer_d0d1', 'non_payer_d0d1') AS cohort_flag,
    MAX(IF(ev.day_offset = 1 AND ev.event_name = 'user_engagement', 1, 0)) AS d1,
    MAX(IF(ev.day_offset = 3 AND ev.event_name = 'user_engagement', 1, 0)) AS d3,
    MAX(IF(ev.day_offset = 7 AND ev.event_name = 'user_engagement', 1, 0)) AS d7,
    MAX(IF(ev.day_offset = 14 AND ev.event_name = 'user_engagement', 1, 0)) AS d14,
    MAX(IF(ev.day_offset = 30 AND ev.event_name = 'user_engagement', 1, 0)) AS d30
  FROM payer_flag p
  JOIN ev ON ev.user_pseudo_id = p.user_pseudo_id
  GROUP BY p.user_pseudo_id, cohort_flag
),
retention_summary AS (
  SELECT cohort_flag, COUNT(*) AS n_users,
    ROUND(AVG(d1),4) AS d1_rate, ROUND(AVG(d3),4) AS d3_rate, ROUND(AVG(d7),4) AS d7_rate,
    ROUND(AVG(d14),4) AS d14_rate, ROUND(AVG(d30),4) AS d30_rate
  FROM retention
  GROUP BY cohort_flag
),
-- Hành vi CHỈ trong D0-D1, theo cohort_flag
behavior_d0d1 AS (
  SELECT
    p.user_pseudo_id,
    IF(p.first_purchase_ts IS NOT NULL, 'payer_d0d1', 'non_payer_d0d1') AS cohort_flag,
    COUNT(*) AS n_events,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)dict')) AS n_dict,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)study|lesson|learn|course')) AS n_study,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)community|social|post|comment')) AS n_community,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)note')) AS n_note,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)test|jlpt|exam|quiz')) AS n_test,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)^ai|aichat|_ai')) AS n_ai,
    COUNTIF(REGEXP_CONTAINS(ev.event_name, r'(?i)trans|camera|ocr')) AS n_trans,
    COUNTIF(ev.event_name = 'PaywallScr_Show') AS n_paywall_show,
    COUNTIF(ev.event_name = 'PaywallScr_Buy_Click') AS n_buy_click,
    COUNTIF(ev.event_name = 'screen_view') AS n_screen_view,
    COUNT(DISTINCT ev.ev_date) AS active_days_d0d1
  FROM payer_flag p
  JOIN ev ON ev.user_pseudo_id = p.user_pseudo_id AND ev.day_offset IN (0,1)
  GROUP BY p.user_pseudo_id, cohort_flag
),
behavior_summary AS (
  SELECT cohort_flag, COUNT(*) AS n_users,
    ROUND(AVG(n_events),2) AS avg_events, ROUND(AVG(n_dict),2) AS avg_dict,
    ROUND(AVG(n_study),2) AS avg_study, ROUND(AVG(n_community),2) AS avg_community,
    ROUND(AVG(n_note),2) AS avg_note, ROUND(AVG(n_test),2) AS avg_test,
    ROUND(AVG(n_ai),2) AS avg_ai, ROUND(AVG(n_trans),2) AS avg_trans,
    ROUND(AVG(n_paywall_show),3) AS avg_paywall_show, ROUND(AVG(n_buy_click),3) AS avg_buy_click,
    ROUND(AVG(n_screen_view),2) AS avg_screen_view, ROUND(AVG(active_days_d0d1),2) AS avg_active_days_d0d1
  FROM behavior_d0d1
  GROUP BY cohort_flag
),
-- Điểm chạm ngay TRƯỚC giao dịch đầu tiên (payer_d0d1 only)
pre_purchase_event AS (
  SELECT
    ev.user_pseudo_id,
    ev.event_name,
    ROUND((p.first_purchase_ts - ev.event_timestamp)/60000000, 2) AS minutes_before_purchase,
    ROW_NUMBER() OVER (PARTITION BY ev.user_pseudo_id ORDER BY ev.event_timestamp DESC) AS rn
  FROM payer_flag p
  JOIN ev ON ev.user_pseudo_id = p.user_pseudo_id
  WHERE p.first_purchase_ts IS NOT NULL
    AND ev.event_timestamp < p.first_purchase_ts
    AND ev.day_offset IN (0,1)
),
pre_purchase_summary AS (
  SELECT event_name AS touchpoint_before_purchase, COUNT(*) AS n_users,
    ROUND(AVG(minutes_before_purchase),2) AS avg_minutes_before
  FROM pre_purchase_event
  WHERE rn = 1
  GROUP BY event_name
  ORDER BY n_users DESC
  LIMIT 20
)
SELECT 'retention' AS block, TO_JSON_STRING(t) AS row_json FROM retention_summary t
UNION ALL
SELECT 'behavior_d0d1', TO_JSON_STRING(t) FROM behavior_summary t
UNION ALL
SELECT 'pre_purchase_touchpoint', TO_JSON_STRING(t) FROM pre_purchase_summary t
