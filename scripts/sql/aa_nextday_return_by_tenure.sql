-- Tỷ lệ quay lại NGÀY HÔM SAU theo thâm niên user — Artasy (AA), tháng 10/2026, loại Vietnam + Indonesia.
-- Với mỗi ngày D: trong số user có session_start ngày D, bao nhiêu user có session_start ngày D+1.
-- Thâm niên theo ngày first_open trong tháng 10: 'new' = cài đúng ngày D (chính là R1), 'recent' = cài 1–13 ngày trước (trong T10),
-- 'older' = không có first_open trong T10 (đã cài từ trước 01/10). Xuất SỐ ĐẾM để gộp lại đúng.
WITH ev AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, user_pseudo_id AS uid, event_name, platform, geo.country AS country
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261001' AND '20261031'
),
fo AS (
  SELECT uid, MIN(d) AS d0 FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
act AS (
  SELECT d, uid, ANY_VALUE(platform) AS platform, ANY_VALUE(country) AS country
  FROM ev WHERE event_name = 'session_start'
  GROUP BY d, uid
)
SELECT a.d AS date, a.platform,
  CASE WHEN f.d0 = a.d THEN 'new' WHEN f.d0 IS NOT NULL AND DATE_DIFF(a.d, f.d0, DAY) <= 13 THEN 'recent' ELSE 'older' END AS tenure,
  COUNT(*) AS active_users,
  COUNTIF(n.uid IS NOT NULL) AS next_day_users
FROM act a
LEFT JOIN fo f ON f.uid = a.uid
LEFT JOIN act n ON n.uid = a.uid AND n.d = DATE_ADD(a.d, INTERVAL 1 DAY)
WHERE a.country NOT IN ('Vietnam', 'Indonesia')
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
