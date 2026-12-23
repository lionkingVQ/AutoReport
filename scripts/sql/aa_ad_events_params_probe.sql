-- AA: dò tên event quảng cáo trong app và tham số của chúng (1 ngày, rẻ) — 20/10/2026
SELECT event_name, p.key,
  COUNT(*) AS n,
  STRING_AGG(DISTINCT COALESCE(p.value.string_value, CAST(p.value.int_value AS STRING)), ' | ' LIMIT 12) AS sample_values
FROM `artasy-68fd4.analytics_479360879.events_20261020`, UNNEST(event_params) AS p
WHERE (event_name LIKE 'ad%' OR event_name LIKE '%reward%' OR event_name LIKE '%_ad_%')
  AND p.key NOT IN ('ga_session_id', 'ga_session_number', 'engagement_time_msec', 'firebase_screen_id', 'firebase_event_origin', 'firebase_screen_class', 'engaged_session_event')
GROUP BY 1, 2
ORDER BY 1, 3 DESC
