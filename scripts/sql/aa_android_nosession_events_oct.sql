-- Android "ngày hoạt động" không có session_start — Artifact AA, 06–31/10/2026: những event nào tạo ra các ngày đó (top 15 theo số người-ngày).
-- Dùng để xác định DAU "≥1 event" có lẫn event nền (không mở app) hay không.
WITH ud AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid,
         COUNTIF(event_name='session_start') AS ss, COUNT(*) AS n,
         ARRAY_AGG(DISTINCT event_name LIMIT 40) AS evs
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261006' AND '20261031' AND platform='ANDROID'
  GROUP BY d, uid
)
SELECT e AS event_name, COUNT(*) AS user_days, ROUND(COUNT(*)/ (SELECT COUNTIF(ss=0) FROM ud),3) AS share_of_nosession_ud
FROM ud, UNNEST(evs) e
WHERE ss=0
GROUP BY e ORDER BY user_days DESC LIMIT 15
