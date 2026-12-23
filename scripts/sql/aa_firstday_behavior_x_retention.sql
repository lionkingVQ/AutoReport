-- RQ2 — Hành vi NGÀY ĐẦU (D0) × giữ chân (D1/D7) × mua (Artasy, GA4)
-- Mục tiêu: kiểm ứng viên "aha" (mở >=2 bức / xong onboarding / lưu palette / xem paywall ngày đầu)
--           có DỰ BÁO D7 & mua không — dose-response cho từng chiều (tương quan, không phải nhân quả).
-- Cohort: user first_open trong T8/2026. Cửa sổ quan sát tới 09/09 để phủ D7 của người cài 31/08.
-- Chỉ event ✅. D1/D7 = có bất kỳ event vào đúng ngày offset 1 / 7 kể từ D0.
WITH fo AS (
  SELECT
    user_pseudo_id,
    MIN(PARSE_DATE('%Y%m%d', event_date)) AS d0
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260831'
    AND event_name = 'first_open'
    AND platform IN ('IOS', 'ANDROID')
  GROUP BY user_pseudo_id
),
ev AS (
  SELECT
    user_pseudo_id,
    PARSE_DATE('%Y%m%d', event_date) AS d,
    event_name
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260801' AND '20260909'
    AND platform IN ('IOS', 'ANDROID')
),
j AS (
  SELECT
    fo.user_pseudo_id,
    fo.d0,
    DATE_DIFF(ev.d, fo.d0, DAY) AS off,
    ev.event_name
  FROM fo
  JOIN ev USING (user_pseudo_id)
  WHERE ev.d >= fo.d0
),
pu AS (
  SELECT
    user_pseudo_id,
    CASE
      WHEN COUNTIF(off = 0 AND event_name = 'color_fm_session_start') = 0 THEN '0_pics'
      WHEN COUNTIF(off = 0 AND event_name = 'color_fm_session_start') = 1 THEN '1_pic'
      ELSE '2plus_pics'
    END AS start_bucket,
    COUNTIF(off = 0 AND event_name = 'obd_complete_click')        > 0 AS obd_done,
    COUNTIF(off = 0 AND event_name = 'color_fm_palette_color_save') > 0 AS saved_palette,
    COUNTIF(off = 0 AND event_name = 'paywall_scr_view')         > 0 AS saw_paywall,
    COUNTIF(off = 1)                                             > 0 AS ret_d1,
    COUNTIF(off = 7)                                             > 0 AS ret_d7,
    COUNTIF(event_name = 'paywall_payment_complete')            > 0 AS buyer
  FROM j
  GROUP BY user_pseudo_id
)
SELECT 'd0_start_pics' AS segment, start_bucket AS value,
       COUNT(*) AS users,
       ROUND(100 * AVG(CAST(ret_d1 AS INT64)), 1) AS d1_pct,
       ROUND(100 * AVG(CAST(ret_d7 AS INT64)), 1) AS d7_pct,
       ROUND(100 * AVG(CAST(buyer AS INT64)), 2)  AS buyer_pct
FROM pu GROUP BY value
UNION ALL
SELECT 'd0_obd_done', CAST(obd_done AS STRING),
       COUNT(*), ROUND(100*AVG(CAST(ret_d1 AS INT64)),1), ROUND(100*AVG(CAST(ret_d7 AS INT64)),1), ROUND(100*AVG(CAST(buyer AS INT64)),2)
FROM pu GROUP BY 2
UNION ALL
SELECT 'd0_saved_palette', CAST(saved_palette AS STRING),
       COUNT(*), ROUND(100*AVG(CAST(ret_d1 AS INT64)),1), ROUND(100*AVG(CAST(ret_d7 AS INT64)),1), ROUND(100*AVG(CAST(buyer AS INT64)),2)
FROM pu GROUP BY 2
UNION ALL
SELECT 'd0_saw_paywall', CAST(saw_paywall AS STRING),
       COUNT(*), ROUND(100*AVG(CAST(ret_d1 AS INT64)),1), ROUND(100*AVG(CAST(ret_d7 AS INT64)),1), ROUND(100*AVG(CAST(buyer AS INT64)),2)
FROM pu GROUP BY 2
UNION ALL
SELECT 'ALL_cohort', 'all',
       COUNT(*), ROUND(100*AVG(CAST(ret_d1 AS INT64)),1), ROUND(100*AVG(CAST(ret_d7 AS INT64)),1), ROUND(100*AVG(CAST(buyer AS INT64)),2)
FROM pu
ORDER BY segment, value
