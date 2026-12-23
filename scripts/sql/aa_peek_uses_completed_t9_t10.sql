-- AA: (1) số lần dùng Color Peek mỗi user (lượt mở cửa sổ tham chiếu color_peek_floating_view), tách free/premium
--     (2) số tranh hoàn thành mỗi ngày (color_fm_session_end, is_completed đúng) và trên mỗi user hoạt động
-- Kỳ: T9 = 07–30/09/2026, T10 = 04–31/10/2026; thị trường US / NON_US theo nước của event
WITH base AS (
  SELECT
    CASE WHEN _TABLE_SUFFIX BETWEEN '20260907' AND '20260930' THEN 'T9'
         WHEN _TABLE_SUFFIX BETWEEN '20261004' AND '20261031' THEN 'T10' END AS per,
    event_date AS d, user_pseudo_id AS u, event_name AS e,
    IF(geo.country = 'United States', 'US', 'NON_US') AS mk,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS done,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_id') AS img
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE (_TABLE_SUFFIX BETWEEN '20260907' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261004' AND '20261031')
),
daily AS (
  SELECT per, d, mk,
    COUNT(DISTINCT u) AS dau,
    COUNTIF(e = 'color_fm_session_end' AND UPPER(done) IN ('TRUE', '1')) AS completed,
    COUNT(DISTINCT IF(e = 'color_fm_session_end' AND UPPER(done) IN ('TRUE', '1'), u, NULL)) AS completers,
    COUNT(DISTINCT IF(e = 'color_fm_scr_view', u, NULL)) AS coloring_users
  FROM base GROUP BY 1, 2, 3
),
peek AS (
  SELECT per, u, mk, IFNULL(ut, 'unknown') AS ut,
    COUNT(*) AS uses, COUNT(DISTINCT img) AS imgs, COUNT(DISTINCT d) AS days
  FROM base WHERE e = 'color_peek_floating_view' GROUP BY 1, 2, 3, 4
)
SELECT 'daily' AS section, per, mk, d AS k, 'dau' AS metric, CAST(dau AS FLOAT64) AS value FROM daily
UNION ALL SELECT 'daily', per, mk, d, 'completed', completed FROM daily
UNION ALL SELECT 'daily', per, mk, d, 'completers', completers FROM daily
UNION ALL SELECT 'daily', per, mk, d, 'coloring_users', coloring_users FROM daily
UNION ALL SELECT 'peek_uses', per, mk, CONCAT(ut, ':', CAST(LEAST(uses, 10) AS STRING)), 'users', COUNT(*) FROM peek GROUP BY 1, 2, 3, 4, 5
UNION ALL SELECT 'peek_days', per, mk, CONCAT(ut, ':', CAST(LEAST(days, 5) AS STRING)), 'users', COUNT(*) FROM peek GROUP BY 1, 2, 3, 4, 5
