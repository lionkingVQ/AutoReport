-- Artasy (AA): cohort user mới ở US theo ngày cài × nền tảng × loại máy × nguồn cài (traffic_source của user).
-- Cửa sổ cohort 03/09–31/10/2026; bảng quét tới 06/11 để đủ D7.
-- Mỗi dòng: new_users; d1 / d7 = có session_start đúng d0+1 / d0+7; d7_ok = cohort đã đủ 7 ngày quan sát;
-- act_d0 = có color_fm_scr_view trong ngày d0; done_d0 = có color_fm_session_end ngày d0;
-- pw_d0 = thấy paywall ngày d0; buy_7d = có paywall_payment_complete trong d0..d0+7.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, event_timestamp AS ts, user_pseudo_id AS uid, event_name,
         geo.country AS country, platform, device.category AS dev,
         CONCAT(IFNULL(traffic_source.source, '(none)'), ' / ', IFNULL(traffic_source.medium, '(none)')) AS src
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261106'
    AND platform IN ('IOS', 'ANDROID')
),
md AS (SELECT MAX(d) AS m FROM ev),
fo AS (
  SELECT uid, MIN(d) AS d0,
         ARRAY_AGG(STRUCT(country, platform, dev, src) ORDER BY ts LIMIT 1)[OFFSET(0)] AS a
  FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
c AS (SELECT * FROM fo WHERE a.country = 'United States' AND d0 BETWEEN DATE '2026-09-03' AND DATE '2026-10-31'),
f AS (
  SELECT c.uid, c.d0, c.a.platform AS platform, c.a.dev AS dev, c.a.src AS src,
    LOGICAL_OR(e.event_name = 'session_start' AND e.d = DATE_ADD(c.d0, INTERVAL 1 DAY)) AS d1,
    LOGICAL_OR(e.event_name = 'session_start' AND e.d = DATE_ADD(c.d0, INTERVAL 7 DAY)) AS d7,
    LOGICAL_OR(e.event_name = 'color_fm_scr_view' AND e.d = c.d0) AS act_d0,
    LOGICAL_OR(e.event_name = 'color_fm_session_end' AND e.d = c.d0) AS done_d0,
    LOGICAL_OR(e.event_name = 'paywall_scr_view' AND e.d = c.d0) AS pw_d0,
    LOGICAL_OR(e.event_name = 'paywall_payment_complete' AND e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)) AS buy_7d
  FROM c JOIN ev e ON e.uid = c.uid AND e.d BETWEEN c.d0 AND DATE_ADD(c.d0, INTERVAL 7 DAY)
  GROUP BY c.uid, c.d0, platform, dev, src
)
SELECT d0 AS cohort_date, platform, dev, src,
  COUNT(*) AS new_users, COUNTIF(d1) AS d1, COUNTIF(d7) AS d7,
  COUNTIF(DATE_ADD(d0, INTERVAL 7 DAY) <= (SELECT m FROM md)) AS d7_ok,
  COUNTIF(act_d0) AS act_d0, COUNTIF(done_d0) AS done_d0, COUNTIF(pw_d0) AS pw_d0, COUNTIF(buy_7d) AS buy_7d
FROM f GROUP BY 1, 2, 3, 4
ORDER BY 1, 2, 3, 4
