-- Kiểm kê event GA4 của Artasy (AA): mọi event_name đã từng bắn × nền tảng, kèm lần đầu/lần cuối thấy,
-- lượng 30 ngày gần nhất (01–30/09/2026), bản app mới nhất có event, và danh sách tên tham số (event_params.key).
-- Dùng để đối chiếu bảng khai event tracking của đội sản phẩm với dữ liệu thật.
-- Cửa sổ cố định trong SQL: toàn bộ lịch sử 01/01/2025–01/10/2026 cho first/last seen; 01–30/09/2026 cho lượng + tham số.
-- Chỉ phần tham số đọc event_params (30 ngày); phần lịch sử chỉ đọc event_name, platform, event_date, app_info.version.
WITH base AS (
  SELECT event_name, platform, PARSE_DATE('%Y%m%d', event_date) AS d, app_info.version AS v, user_pseudo_id AS uid
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20250101' AND '20261001'
),
alltime AS (
  SELECT event_name, platform, MIN(d) AS first_seen, MAX(d) AS last_seen, COUNT(*) AS events_all,
         ARRAY_AGG(v IGNORE NULLS ORDER BY d DESC LIMIT 1)[SAFE_OFFSET(0)] AS last_version,
         ARRAY_AGG(v IGNORE NULLS ORDER BY d ASC LIMIT 1)[SAFE_OFFSET(0)] AS first_version
  FROM base GROUP BY 1, 2
),
recent AS (
  SELECT event_name, platform, COUNT(*) AS events_30d, COUNT(DISTINCT uid) AS users_30d
  FROM base WHERE d BETWEEN '2026-09-01' AND '2026-09-30' GROUP BY 1, 2
),
pkeys AS (
  SELECT event_name, platform, STRING_AGG(DISTINCT p.key, '|' ORDER BY p.key) AS param_keys
  FROM `artasy-68fd4.analytics_479360879.events_*`, UNNEST(event_params) AS p
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20260930'
  GROUP BY 1, 2
)
SELECT a.event_name, a.platform, a.first_seen, a.last_seen, a.first_version, a.last_version, a.events_all,
       IFNULL(r.events_30d, 0) AS events_30d, IFNULL(r.users_30d, 0) AS users_30d, k.param_keys
FROM alltime a
LEFT JOIN recent r USING (event_name, platform)
LEFT JOIN pkeys k USING (event_name, platform)
ORDER BY a.event_name, a.platform
