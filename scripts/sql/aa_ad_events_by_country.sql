-- Sự kiện quảng cáo trong app (IAA) và người dùng bản 2.1.6/2.2.0 theo nước — Artasy (AA), 01/09–13/10/2026 (13/10 lấy từ bảng intraday).
-- kind = 'ad_event': mỗi dòng = ngày × nền tảng × bản app × nước × event_name (event bắt đầu bằng ad_ hoặc popup sale user mới) — lượt, người.
-- kind = 'ver_users': ngày 12–13/10, người có event bất kỳ trên bản 2.1.6 / 2.2.0 theo nước (event_name = '(any)') — để thấy bản mới lan tới nước nào.
-- Không đọc event_params → quét nhỏ.
WITH ad AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, platform, app_info.version AS app_version, geo.country AS country, event_name,
         COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20261012'
    AND platform IN ('IOS', 'ANDROID')
    AND (STARTS_WITH(event_name, 'ad_') OR STARTS_WITH(event_name, 'sale_new_user_pop_up'))
  GROUP BY 1, 2, 3, 4, 5
),
ad_today AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, platform, app_info.version AS app_version, geo.country AS country, event_name,
         COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
  FROM `artasy-68fd4.analytics_479360879.events_intraday_20261013`
  WHERE platform IN ('IOS', 'ANDROID')
    AND (STARTS_WITH(event_name, 'ad_') OR STARTS_WITH(event_name, 'sale_new_user_pop_up'))
  GROUP BY 1, 2, 3, 4, 5
),
ver AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, platform, app_info.version AS app_version, geo.country AS country, '(any)' AS event_name,
         COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX = '20261012' AND platform IN ('IOS', 'ANDROID') AND app_info.version IN ('2.1.6', '2.2.0')
  GROUP BY 1, 2, 3, 4, 5
),
ver_today AS (
  SELECT PARSE_DATE('%Y%m%d', event_date) AS d, platform, app_info.version AS app_version, geo.country AS country, '(any)' AS event_name,
         COUNT(*) AS events, COUNT(DISTINCT user_pseudo_id) AS users
  FROM `artasy-68fd4.analytics_479360879.events_intraday_20261013`
  WHERE platform IN ('IOS', 'ANDROID') AND app_info.version IN ('2.1.6', '2.2.0')
  GROUP BY 1, 2, 3, 4, 5
)
SELECT 'ad_event' AS kind, * FROM ad
UNION ALL SELECT 'ad_event', * FROM ad_today
UNION ALL SELECT 'ver_users', * FROM ver
UNION ALL SELECT 'ver_users', * FROM ver_today
ORDER BY kind, d, platform, app_version, country, event_name
