-- Phiên bản app iOS đang chạy theo NGÀY — Artasy (AA), 14/08–12/10/2026 (bảng GA4 chỉ còn từ 14/08).
-- Mỗi dòng = ngày × app_info.version (iOS): số người có event, cài mới (first_open), phiên (session_start), tổng event.
-- Để biết bản nào lên kệ ngày nào và chiếm bao nhiêu người dùng. Không đọc event_params → quét nhỏ.
SELECT
  PARSE_DATE('%Y%m%d', event_date) AS d,
  app_info.version AS app_version,
  COUNT(DISTINCT user_pseudo_id) AS users,
  COUNT(DISTINCT IF(event_name = 'first_open', user_pseudo_id, NULL)) AS new_users,
  COUNTIF(event_name = 'session_start') AS sessions,
  COUNT(*) AS events
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260814' AND '20261012'
  AND platform = 'IOS'
GROUP BY 1, 2
ORDER BY 1, 2
