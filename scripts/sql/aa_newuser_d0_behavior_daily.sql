-- Hành vi NGÀY CÀI của user mới theo ngày cài × platform × loại máy × (US / ngoài US) — Artasy (AA), tháng 10/2026, loại Vietnam + Indonesia.
-- Xuất SỐ ĐẾM để gộp lại đúng. Cờ ngày cài lấy từ event của chính user trong ngày d0 (obd_scr_view, obd_complete_click, color_fm_scr_view, paywall_scr_view, paywall_upgrade_click).
-- short = tổng engagement_time_msec ngày d0 < 2 phút. r1 = có session_start đúng ngày d0+1 (cùng định nghĩa aa_usage_quality_daily.sql).
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, event_name, platform, geo.country AS country, device.category AS dev_cat,
    (SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec') AS eng_ms
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261031'
),
fo AS (
  SELECT uid, MIN(d) AS d0, ARRAY_AGG(STRUCT(platform, country, dev_cat) ORDER BY d LIMIT 1)[OFFSET(0)] AS a
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
),
ud AS (
  SELECT d, uid,
    COUNTIF(event_name = 'session_start') AS sessions,
    SUM(IFNULL(eng_ms, 0)) AS eng_ms,
    LOGICAL_OR(event_name = 'obd_scr_view') AS obd_view,
    LOGICAL_OR(event_name = 'obd_complete_click') AS obd_done,
    LOGICAL_OR(event_name = 'color_fm_scr_view') AS color_view,
    LOGICAL_OR(event_name = 'paywall_scr_view') AS pw_view,
    LOGICAL_OR(event_name = 'paywall_upgrade_click') AS upgrade
  FROM ev
  GROUP BY d, uid
),
u AS (
  SELECT f.d0 AS date, f.a.platform AS platform, f.a.dev_cat AS dev_cat,
    IF(f.a.country = 'United States', 'US', 'non-US') AS grp,
    u0.eng_ms < 120000 AS short, u0.obd_view, u0.obd_done, u0.color_view, u0.pw_view, u0.upgrade, u0.eng_ms,
    r1.uid IS NOT NULL AS r1
  FROM fo f
  JOIN ud u0 ON u0.uid = f.uid AND u0.d = f.d0
  LEFT JOIN ud r1 ON r1.uid = f.uid AND r1.d = DATE_ADD(f.d0, INTERVAL 1 DAY) AND r1.sessions > 0
  WHERE f.a.country NOT IN ('Vietnam', 'Indonesia')
)
SELECT date, platform, dev_cat, grp,
  COUNT(*) AS new_users,
  COUNTIF(obd_view) AS obd_view, COUNTIF(obd_done) AS obd_done, COUNTIF(color_view) AS color_view,
  COUNTIF(pw_view) AS pw_view, COUNTIF(upgrade) AS upgrade,
  COUNTIF(short) AS short_users, SUM(eng_ms) AS eng_ms_d0,
  COUNTIF(r1) AS r1_users, COUNTIF(r1 AND short) AS r1_short, COUNTIF(r1 AND NOT short) AS r1_long
FROM u
GROUP BY 1, 2, 3, 4
ORDER BY 1, 2, 3, 4
