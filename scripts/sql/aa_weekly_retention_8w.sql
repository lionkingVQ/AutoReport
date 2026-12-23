-- UA Weekly Report (AA): retention D1/D3 + kích hoạt theo NGÀY CÀI (cohort first_open), 57 ngày gần nhất, Android + iOS, tách US/OTHER.
-- "còn dùng Dk" = có session_start đúng ngày d0+k (cùng định nghĩa bản daily). fm_d0 = cài xong và vào màn tô tự do (color_fm_scr_view) CÙNG ngày cài = tỉ lệ kích hoạt ngày 0.
-- Cohort chưa đủ k ngày quan sát thì d{k}_active chưa đầy đủ → bước dựng chỉ dùng cohort đã đủ ngày. Cửa sổ tính từ CURRENT_DATE.
WITH fo AS (
  SELECT
    user_pseudo_id AS uid,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0,
    ARRAY_AGG(platform ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS plat,
    ARRAY_AGG(IF(geo.country = 'United States', 'US', 'OTHER') ORDER BY event_timestamp LIMIT 1)[OFFSET(0)] AS region
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 57 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
    AND event_name = 'first_open' AND platform IN ('IOS', 'ANDROID')
  GROUP BY uid
),
act AS (
  SELECT DISTINCT user_pseudo_id AS uid, PARSE_DATE('%Y%m%d', event_date) AS d, event_name AS ev
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE(), INTERVAL 57 DAY)) AND FORMAT_DATE('%Y%m%d', CURRENT_DATE())
    AND event_name IN ('session_start', 'color_fm_scr_view') AND platform IN ('IOS', 'ANDROID')
)
SELECT
  f.d0 AS cohort_date,
  f.plat AS platform,
  f.region AS region,
  COUNT(DISTINCT f.uid) AS new_users,
  COUNT(DISTINCT IF(a.ev = 'session_start' AND a.d = DATE_ADD(f.d0, INTERVAL 1 DAY), f.uid, NULL)) AS d1_active,
  COUNT(DISTINCT IF(a.ev = 'session_start' AND a.d = DATE_ADD(f.d0, INTERVAL 3 DAY), f.uid, NULL)) AS d3_active,
  COUNT(DISTINCT IF(a.ev = 'color_fm_scr_view' AND a.d = f.d0, f.uid, NULL)) AS fm_d0
FROM fo f
LEFT JOIN act a ON a.uid = f.uid
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
