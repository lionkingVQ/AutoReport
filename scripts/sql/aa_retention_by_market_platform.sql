-- The Evil #4 — Retention D1/D7 chia US (paid-heavy) vs non-US (organic) × nền tảng
-- Mục tiêu: iOS D7 thấp là undercount consent ĐỒNG ĐỀU, hay churn paid THẬT (US iOS << non-US iOS)?
WITH fo AS (
  SELECT user_pseudo_id,
    ANY_VALUE(IF(geo.country = 'United States', 'US', 'nonUS')) AS grp,
    ANY_VALUE(platform) AS platform,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
    AND event_name = 'first_open' AND platform IN ('IOS','ANDROID')
  GROUP BY user_pseudo_id
),
ev AS (
  SELECT user_pseudo_id, PARSE_DATE('%Y%m%d', event_date) AS d
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260909' AND platform IN ('IOS','ANDROID')
),
pu AS (
  SELECT fo.grp, fo.platform, fo.user_pseudo_id,
    MAX(IF(DATE_DIFF(ev.d, fo.d0, DAY)=1,1,0)) d1,
    MAX(IF(DATE_DIFF(ev.d, fo.d0, DAY)=7,1,0)) d7
  FROM fo JOIN ev USING(user_pseudo_id) WHERE ev.d >= fo.d0
  GROUP BY 1,2,3
)
SELECT platform, grp, COUNT(*) cohort,
  ROUND(100*AVG(d1),1) d1_pct, ROUND(100*AVG(d7),1) d7_pct
FROM pu GROUP BY platform, grp ORDER BY platform, grp
