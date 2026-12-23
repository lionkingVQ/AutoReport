-- AA: (1) lượt dùng Color Peek của user free theo phiên bản app — tìm phiên bản có giới hạn 2 lượt dùng miễn phí
--     (lượt = color_peek_floating_view; bị chặn = gặp paywall_source color_peek)
--     (2) số TRANH KHÁC NHAU hoàn thành mỗi user-ngày (is_completed đúng, đếm image_id khác nhau)
-- Kỳ: T9 = 07–30/09/2026, T10 = 04–31/10/2026
WITH base AS (
  SELECT
    CASE WHEN _TABLE_SUFFIX BETWEEN '20260907' AND '20260930' THEN 'T9' ELSE 'T10' END AS per,
    event_date AS d, event_timestamp AS ts, user_pseudo_id AS u, event_name AS e, app_info.version AS ver,
    IF(geo.country = 'United States', 'US', 'NON_US') AS mk,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS ps,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS done,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_id') AS img
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE (_TABLE_SUFFIX BETWEEN '20260907' AND '20260930' OR _TABLE_SUFFIX BETWEEN '20261004' AND '20261031')
    AND event_name IN ('color_peek_floating_view', 'paywall_scr_view', 'color_fm_session_end')
),
pw AS (SELECT u, ver, MIN(ts) AS pw_ts FROM base WHERE e = 'paywall_scr_view' AND ps = 'color_peek' GROUP BY 1, 2),
fu AS (  -- user free × phiên bản
  SELECT b.u, b.ver, COUNT(*) AS uses,
    COUNTIF(pw.pw_ts IS NULL OR b.ts < pw.pw_ts) AS uses_before_pw,
    MAX(IF(pw.pw_ts IS NOT NULL, 1, 0)) AS hit_pw
  FROM base b LEFT JOIN pw USING (u, ver)
  WHERE b.e = 'color_peek_floating_view' AND b.ut = 'free'
  GROUP BY 1, 2
),
pv AS (
  SELECT ver,
    COUNT(*) AS users, COUNTIF(uses = 1) AS u1, COUNTIF(uses = 2) AS u2, COUNTIF(uses >= 3) AS u3p,
    COUNTIF(hit_pw = 1) AS hit_pw, COUNTIF(uses_before_pw >= 3) AS over2_before_pw
  FROM fu GROUP BY 1
),
comp AS (
  SELECT per, mk, d, u, COUNT(*) AS sessions_done, COUNT(DISTINCT img) AS pics_done
  FROM base WHERE e = 'color_fm_session_end' AND UPPER(done) IN ('TRUE', '1')
  GROUP BY 1, 2, 3, 4
)
SELECT 'peek_ver' AS section, ver AS k, 'users' AS metric, CAST(users AS FLOAT64) AS value FROM pv
UNION ALL SELECT 'peek_ver', ver, 'u1', u1 FROM pv
UNION ALL SELECT 'peek_ver', ver, 'u2', u2 FROM pv
UNION ALL SELECT 'peek_ver', ver, 'u3p', u3p FROM pv
UNION ALL SELECT 'peek_ver', ver, 'hit_pw', hit_pw FROM pv
UNION ALL SELECT 'peek_ver', ver, 'over2_before_pw', over2_before_pw FROM pv
UNION ALL SELECT 'comp', CONCAT(per, ':', mk), 'user_days', COUNT(*) FROM comp GROUP BY 1, 2
UNION ALL SELECT 'comp', CONCAT(per, ':', mk), 'sessions_done', SUM(sessions_done) FROM comp GROUP BY 1, 2
UNION ALL SELECT 'comp', CONCAT(per, ':', mk), 'pics_done', SUM(pics_done) FROM comp GROUP BY 1, 2
UNION ALL SELECT 'comp_dist', CONCAT(per, ':', mk, ':', CAST(LEAST(pics_done, 6) AS STRING)), 'user_days', COUNT(*) FROM comp GROUP BY 1, 2
