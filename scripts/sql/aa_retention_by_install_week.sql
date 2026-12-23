-- RQ3 — Retention D1/D7 theo TUẦN-INSTALL × nền tảng (Artasy, GA4)
-- Mục tiêu: tách mùa vụ (hè -> tựu trường) khỏi mức retention; xem D7 có trượt theo tuần cài không.
-- Cohort: first_open T8/2026, chia theo tuần (Mon). Cửa sổ tới 09/09 phủ D7 của người cài cuối T8.
WITH fo AS (
  SELECT
    user_pseudo_id,
    ANY_VALUE(platform) AS platform,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
    AND event_name = 'first_open'
    AND platform IN ('IOS', 'ANDROID')
  GROUP BY user_pseudo_id
),
ev AS (
  SELECT user_pseudo_id, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260909'
    AND platform IN ('IOS', 'ANDROID')
),
pu AS (
  SELECT
    fo.user_pseudo_id,
    fo.platform,
    DATE_TRUNC(fo.d0, WEEK(MONDAY)) AS install_week,
    MAX(IF(DATE_DIFF(ev.d, fo.d0, DAY) = 1, 1, 0)) AS d1,
    MAX(IF(DATE_DIFF(ev.d, fo.d0, DAY) = 7, 1, 0)) AS d7
  FROM fo
  JOIN ev USING (user_pseudo_id)
  WHERE ev.d >= fo.d0
  GROUP BY fo.user_pseudo_id, fo.platform, install_week
)
SELECT
  install_week,
  platform,
  COUNT(*) AS cohort,
  ROUND(100 * AVG(d1), 1) AS d1_pct,
  ROUND(100 * AVG(d7), 1) AS d7_pct
FROM pu
GROUP BY install_week, platform
ORDER BY install_week, platform
