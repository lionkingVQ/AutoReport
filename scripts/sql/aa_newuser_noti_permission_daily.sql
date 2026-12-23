-- Quyền thông báo (noti_permission) của user mới ngày cài × platform × loại máy — Artasy (AA), tháng 10/2026, loại Vietnam + Indonesia.
-- allow = có event noti_permission với tham số value = 'allow' trong ngày d0; asked = có event noti_permission bất kỳ giá trị.
-- r1 = có session_start đúng ngày d0+1. Xuất SỐ ĐẾM để gộp lại đúng.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, event_name, platform, geo.country AS country, device.category AS dev_cat,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'value') AS v
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261031'
    AND event_name IN ('first_open', 'session_start', 'noti_permission')
),
fo AS (
  SELECT uid, MIN(d) AS d0, ARRAY_AGG(STRUCT(platform, country, dev_cat) ORDER BY d LIMIT 1)[OFFSET(0)] AS a
  FROM ev WHERE event_name = 'first_open'
  GROUP BY uid
),
np AS (
  SELECT d, uid, LOGICAL_OR(event_name = 'noti_permission') AS asked, LOGICAL_OR(event_name = 'noti_permission' AND v = 'allow') AS allowed
  FROM ev GROUP BY d, uid
),
ss AS (
  SELECT DISTINCT d, uid FROM ev WHERE event_name = 'session_start'
)
SELECT f.d0 AS date, f.a.platform AS platform, f.a.dev_cat AS dev_cat,
  COUNT(*) AS new_users,
  COUNTIF(n.asked) AS asked, COUNTIF(n.allowed) AS allowed,
  COUNTIF(r.uid IS NOT NULL) AS r1_users,
  COUNTIF(r.uid IS NOT NULL AND n.allowed) AS r1_allowed,
  COUNTIF(r.uid IS NOT NULL AND NOT IFNULL(n.allowed, FALSE)) AS r1_not_allowed
FROM fo f
LEFT JOIN np n ON n.uid = f.uid AND n.d = f.d0
LEFT JOIN ss r ON r.uid = f.uid AND r.d = DATE_ADD(f.d0, INTERVAL 1 DAY)
WHERE f.a.country NOT IN ('Vietnam', 'Indonesia')
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3

