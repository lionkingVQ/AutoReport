-- Giá trị tham số GA4 thật của Artasy (AA), 01–30/09/2026: mỗi (event_name × tên tham số) → kiểu giá trị,
-- số giá trị khác nhau và 12 giá trị phổ biến nhất. Dùng để đối chiếu cột Param_Value trong bảng khai event tracking.
-- Bỏ tham số tự sinh của Firebase (ga_session_*, engagement_time_msec, firebase_*, entrances…) vì không nằm trong bảng khai.
-- Cửa sổ cố định trong SQL.
WITH p AS (
  SELECT e.event_name, ep.key,
         COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING),
                  CAST(ep.value.double_value AS STRING), CAST(ep.value.float_value AS STRING)) AS val,
         CASE WHEN ep.value.string_value IS NOT NULL THEN 'string'
              WHEN ep.value.int_value IS NOT NULL THEN 'int'
              WHEN ep.value.double_value IS NOT NULL OR ep.value.float_value IS NOT NULL THEN 'double'
              ELSE 'null' END AS vtype
  FROM `artasy-68fd4.analytics_479360879.events_*` e, UNNEST(e.event_params) ep
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20260930'
    AND NOT STARTS_WITH(ep.key, 'ga_session')
    AND NOT STARTS_WITH(ep.key, 'firebase_')
    AND ep.key NOT IN ('engagement_time_msec', 'entrances', 'session_engaged', 'engaged_session_event',
                       'previous_first_open_count', 'system_app', 'system_app_update', 'update_with_analytics',
                       'previous_app_version', 'previous_os_version', 'synthetic_bundle', 'freeride_screen')
),
agg AS (
  SELECT event_name, key,
         STRING_AGG(DISTINCT vtype, '|') AS vtypes,
         COUNT(*) AS n,
         COUNT(DISTINCT val) AS n_distinct,
         APPROX_TOP_COUNT(val, 12) AS top
  FROM p
  GROUP BY 1, 2
)
SELECT event_name, key, vtypes, n, n_distinct,
       ARRAY_TO_STRING(ARRAY(SELECT CONCAT(IFNULL(t.value, '(null)'), '=', CAST(t.count AS STRING)) FROM UNNEST(top) t), ' ; ') AS top_values
FROM agg
ORDER BY 1, 2
