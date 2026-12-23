-- Usage + chất lượng user theo NGÀY — Artasy (AA), tháng 10/2026, tách nền tảng × quốc gia.
-- Hạt: ngày × platform × country. Xuất SỐ ĐẾM (không xuất tỷ lệ) để gộp lại đúng khi cộng nhiều dòng.
-- dau = user có ≥1 event trong ngày; au = user có engagement_time_msec>0 (khớp "AU" của Power BI Product Performance). events = mọi event (kể cả user_engagement/screen_view). eng_ms = tổng engagement_time_msec.
-- Cohort = user có first_open trong ngày d0. "Còn dùng ngày d0+k" = có session_start đúng ngày d0+k (cùng định nghĩa aa_retention_d1d3_us_ios.sql).
-- Cohort cuối tháng chưa đủ ngày quan sát → r1/r3 chưa đầy đủ; đọc kèm new_users và ngày dữ liệu cuối.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, platform, geo.country AS country, event_name,
    (SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec') AS eng_ms
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261031'
),
ud AS (
  SELECT d, uid, ANY_VALUE(platform) AS platform, ANY_VALUE(country) AS country,
    COUNT(*) AS events, COUNTIF(event_name = 'session_start') AS sessions, SUM(IFNULL(eng_ms, 0)) AS eng_ms
  FROM ev
  GROUP BY d, uid
),
fo AS (
  SELECT uid, MIN(d) AS d0 FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
cohort AS (
  SELECT f.d0 AS d, u0.platform, u0.country,
    COUNT(*) AS new_users,
    SUM(u0.events) AS nu_events_d0, SUM(u0.sessions) AS nu_sessions_d0, SUM(u0.eng_ms) AS nu_eng_ms_d0,
    COUNTIF(r1.uid IS NOT NULL) AS r1_users,
    COUNTIF(r3.uid IS NOT NULL) AS r3_users
  FROM fo f
  JOIN ud u0 ON u0.uid = f.uid AND u0.d = f.d0
  LEFT JOIN ud r1 ON r1.uid = f.uid AND r1.d = DATE_ADD(f.d0, INTERVAL 1 DAY) AND r1.sessions > 0
  LEFT JOIN ud r3 ON r3.uid = f.uid AND r3.d = DATE_ADD(f.d0, INTERVAL 3 DAY) AND r3.sessions > 0
  GROUP BY 1, 2, 3
),
act AS (
  SELECT d, platform, country, COUNT(*) AS dau, SUM(events) AS events, SUM(sessions) AS sessions, SUM(eng_ms) AS eng_ms,
    COUNTIF(eng_ms > 0) AS au, SUM(IF(eng_ms > 0, events, 0)) AS au_events, SUM(IF(eng_ms > 0, sessions, 0)) AS au_sessions
  FROM ud
  GROUP BY 1, 2, 3
)
SELECT a.d AS date, a.platform, a.country, a.dau, a.events, a.sessions, a.eng_ms, a.au, a.au_events, a.au_sessions,
  IFNULL(c.new_users, 0) AS new_users, IFNULL(c.nu_events_d0, 0) AS nu_events_d0,
  IFNULL(c.nu_sessions_d0, 0) AS nu_sessions_d0, IFNULL(c.nu_eng_ms_d0, 0) AS nu_eng_ms_d0,
  IFNULL(c.r1_users, 0) AS r1_users, IFNULL(c.r3_users, 0) AS r3_users
FROM act a
LEFT JOIN cohort c ON c.d = a.d AND c.platform = a.platform AND c.country = a.country
ORDER BY 1, 2, 3
