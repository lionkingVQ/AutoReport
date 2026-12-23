-- Hành vi in-app Artasy (AA): US iOS so với toàn app (Android + iOS mọi thị trường), T9 = 03–30/09/2026, T10 = 04–31/10/2026 (cùng 28 ngày).
-- Mỗi dòng = phân khúc × kỳ. Retention: cohort first_open, "còn dùng Dk" = có session_start đúng ngày d0+k; D1 chỉ tính cohort d0 ≤ 30/10, D3 chỉ cohort d0 ≤ 28/10 (đủ thời gian quan sát tới 31/10).
-- Kích hoạt ngày 0 = first_open và có color_fm_scr_view cùng ngày ÷ cài mới. Lượt tô xong = color_fm_session_end. Thấy paywall = có paywall_scr_view; mua = có paywall_payment_complete (cùng kỳ).
-- event/user, session/user, phút/user, lượt tô xong/user chia theo user-ngày hoạt động (tổng ÷ tổng DAU) — cùng cách với aa_engagement_per_user_daily.
WITH ev AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS d,
    user_pseudo_id AS uid,
    event_name,
    platform,
    geo.country AS country,
    IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0) AS eng
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031'
    AND platform IN ('IOS', 'ANDROID')
),
tagged AS (
  SELECT
    seg,
    CASE WHEN d BETWEEN DATE '2026-09-03' AND DATE '2026-09-30' THEN 'T9'
         WHEN d BETWEEN DATE '2026-10-04' AND DATE '2026-10-31' THEN 'T10' END AS per,
    e.*
  FROM ev e
  CROSS JOIN UNNEST(['app', 'us_ios']) AS seg
  WHERE seg = 'app' OR (platform = 'IOS' AND country = 'United States')
),
tg AS (SELECT * FROM tagged WHERE per IS NOT NULL),
daily AS (
  SELECT seg, per, d,
    COUNT(DISTINCT uid) AS dau,
    COUNT(*) AS events,
    COUNTIF(event_name = 'session_start') AS sessions,
    COUNTIF(event_name = 'color_fm_session_end') AS color_done,
    SUM(eng) AS eng_msec
  FROM tg GROUP BY 1, 2, 3
),
daily_sum AS (
  SELECT seg, per, SUM(dau) AS dau_days, AVG(dau) AS dau_avg, SUM(events) AS events, SUM(sessions) AS sessions,
         SUM(color_done) AS color_done, SUM(eng_msec) AS eng_msec
  FROM daily GROUP BY 1, 2
),
win AS (
  SELECT seg, per,
    COUNT(DISTINCT uid) AS active_users,
    COUNT(DISTINCT IF(event_name = 'paywall_scr_view', uid, NULL)) AS paywall_users,
    COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', uid, NULL)) AS buyers
  FROM tg GROUP BY 1, 2
),
fo AS (
  SELECT seg, per, uid, d AS d0,
    LOGICAL_OR(FALSE) AS _x
  FROM tg WHERE event_name = 'first_open' GROUP BY 1, 2, 3, 4
),
colored AS (
  SELECT DISTINCT seg, uid, d FROM tg WHERE event_name = 'color_fm_scr_view'
),
sess AS (
  SELECT DISTINCT seg, uid, d FROM tg WHERE event_name = 'session_start'
),
sess_all AS (
  SELECT DISTINCT seg, uid, d FROM (
    SELECT seg, uid, d, event_name FROM tagged
  ) WHERE event_name = 'session_start'
),
cohort AS (
  SELECT f.seg, f.per,
    COUNT(DISTINCT f.uid) AS new_users,
    COUNT(DISTINCT IF(c.uid IS NOT NULL, f.uid, NULL)) AS activated_d0,
    COUNT(DISTINCT IF(f.d0 <= DATE '2026-10-30', f.uid, NULL)) AS d1_base,
    COUNT(DISTINCT IF(f.d0 <= DATE '2026-10-30' AND s1.uid IS NOT NULL, f.uid, NULL)) AS d1_active,
    COUNT(DISTINCT IF(f.d0 <= DATE '2026-10-28', f.uid, NULL)) AS d3_base,
    COUNT(DISTINCT IF(f.d0 <= DATE '2026-10-28' AND s3.uid IS NOT NULL, f.uid, NULL)) AS d3_active
  FROM fo f
  LEFT JOIN colored c ON c.seg = f.seg AND c.uid = f.uid AND c.d = f.d0
  LEFT JOIN sess_all s1 ON s1.seg = f.seg AND s1.uid = f.uid AND s1.d = DATE_ADD(f.d0, INTERVAL 1 DAY)
  LEFT JOIN sess_all s3 ON s3.seg = f.seg AND s3.uid = f.uid AND s3.d = DATE_ADD(f.d0, INTERVAL 3 DAY)
  GROUP BY 1, 2
)
SELECT ds.seg AS segment, ds.per AS period,
  c.new_users, c.activated_d0, c.d1_base, c.d1_active, c.d3_base, c.d3_active,
  ds.dau_days, ds.dau_avg, ds.events, ds.sessions, ds.color_done, ds.eng_msec,
  w.active_users, w.paywall_users, w.buyers
FROM daily_sum ds
JOIN win w USING (seg, per)
JOIN cohort c USING (seg, per)
ORDER BY 1, 2 DESC
