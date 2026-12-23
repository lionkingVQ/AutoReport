-- Event iOS theo phiên bản app — Artasy (AA), 01/09–12/10/2026: so event bản mới với bản trước để thấy tính năng thêm/bỏ.
-- Mỗi dòng = app_info.version × event_name: lượt, số người, ngày đầu và ngày cuối thấy event đó ở bản này.
-- Không đọc event_params → quét nhỏ.
SELECT
  app_info.version AS app_version,
  event_name,
  COUNT(*) AS events,
  COUNT(DISTINCT user_pseudo_id) AS users,
  MIN(PARSE_DATE('%Y%m%d', event_date)) AS first_day,
  MAX(PARSE_DATE('%Y%m%d', event_date)) AS last_day
FROM `artasy-68fd4.analytics_479360879.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20261012'
  AND platform = 'IOS'
GROUP BY 1, 2
ORDER BY 1, 2
