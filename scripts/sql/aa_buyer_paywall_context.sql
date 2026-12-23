-- RQ1/RQ2 hỗ trợ — Ngữ cảnh paywall của NGƯỜI MUA + có phải mua NGÀY ĐẦU (Artasy, GA4)
-- Mục tiêu: kiểm cơ chế "mua sớm ngay ngày cài" -> nguồn paywall nào chốt đơn, tỉ lệ same-day.
-- paywall_source là PARAM (event_params) trên paywall_payment_complete. Cửa sổ T8/2026.
WITH fo AS (
  SELECT user_pseudo_id, MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
    AND event_name = 'first_open'
    AND platform IN ('IOS', 'ANDROID')
  GROUP BY user_pseudo_id
),
pay AS (
  SELECT
    e.user_pseudo_id,
    e.platform,
    PARSE_DATE('%Y%m%d', e.event_date) AS pay_date,
    (SELECT ep.value.string_value FROM UNNEST(e.event_params) ep WHERE ep.key = 'paywall_source') AS paywall_source
  FROM `artasy-68fd4.analytics_479360879.events_*` e
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
    AND e.event_name = 'paywall_payment_complete'
    AND e.platform IN ('IOS', 'ANDROID')
)
SELECT
  COALESCE(pay.paywall_source, '(none)') AS paywall_source,
  pay.platform,
  COUNT(*) AS pay_events,
  COUNT(DISTINCT pay.user_pseudo_id) AS pay_users,
  COUNTIF(fo.d0 IS NOT NULL) AS matched_to_aug_install,
  COUNTIF(fo.d0 IS NOT NULL AND pay.pay_date = fo.d0) AS same_day_as_install,
  COUNTIF(fo.d0 IS NOT NULL AND DATE_DIFF(pay.pay_date, fo.d0, DAY) BETWEEN 0 AND 2) AS within_3d_of_install
FROM pay
LEFT JOIN fo USING (user_pseudo_id)
GROUP BY paywall_source, platform
ORDER BY pay_events DESC
