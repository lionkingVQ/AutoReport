-- Người xem paywall / người mua LOẠI máy thử (debug_event = 1 hoặc paywall_source = 'debug') — Artasy (AA), Android + iOS, T9 = 05–30/09, T10 = 06–31/10/2026.
-- Đối chiếu với số chưa lọc trong aa_userday_behavior_t9t10.sql (luật 1 của products/AA/knowledge-base/product/event-tracking.md).
WITH e AS (
  SELECT
    CASE WHEN _TABLE_SUFFIX BETWEEN '20260905' AND '20260930' THEN 'T9' ELSE 'T10' END AS period,
    user_pseudo_id AS uid, event_name, platform,
    (SELECT COALESCE(CAST(ep.value.int_value AS STRING), ep.value.string_value) FROM UNNEST(event_params) ep WHERE ep.key='debug_event') AS dbg,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key='paywall_source') AS src
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE (_TABLE_SUFFIX BETWEEN '20260905' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261006' AND '20261031')
    AND platform IN ('IOS','ANDROID') AND event_name IN ('paywall_scr_view','paywall_payment_complete','in_app_purchase')
)
SELECT period, platform,
  COUNT(DISTINCT IF(event_name='paywall_scr_view', uid, NULL)) AS pw_users_all,
  COUNT(DISTINCT IF(event_name='paywall_scr_view' AND IFNULL(dbg,'0')!='1' AND IFNULL(src,'')!='debug', uid, NULL)) AS pw_users_clean,
  COUNT(DISTINCT IF(event_name='paywall_payment_complete', uid, NULL)) AS buyers_all,
  COUNT(DISTINCT IF(event_name='paywall_payment_complete' AND IFNULL(dbg,'0')!='1' AND IFNULL(src,'')!='debug', uid, NULL)) AS buyers_clean,
  COUNT(DISTINCT IF(event_name='in_app_purchase' AND IFNULL(dbg,'0')!='1', uid, NULL)) AS iap_users_clean
FROM e GROUP BY 1,2 ORDER BY 1,2
