-- AA: quảng cáo thưởng (ad_show, ad_format = rewarded) hiện bao nhiêu lần mỗi ngày, từ khi có quảng cáo trong app (bản 2.1.6, 12/10/2026)
-- Kèm: số user thấy, lượt/user, theo vị trí (placement), lượt nhận thưởng (ad_reward_earned), phân bố lượt/user-ngày; US / ngoài US theo nước của event
WITH ev AS (
  SELECT event_date AS d, user_pseudo_id AS u, event_name AS e,
    IF(geo.country = 'United States', 'US', 'NON_US') AS mk,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'ad_format') AS fmt,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'placement') AS plc
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20261012' AND '20261105'
),
dau_t AS (SELECT d, mk, COUNT(DISTINCT u) AS n_dau FROM ev GROUP BY 1, 2),
rw AS (SELECT * FROM ev WHERE e = 'ad_show' AND fmt = 'rewarded'),
ud AS (SELECT d, mk, u, COUNT(*) AS n FROM rw GROUP BY 1, 2, 3)
SELECT 'daily' AS section, d AS k, mk, 'dau' AS metric, CAST(n_dau AS FLOAT64) AS value FROM dau_t
UNION ALL SELECT 'daily', d, mk, 'rewarded_shows', COUNT(*) FROM rw GROUP BY 2, 3
UNION ALL SELECT 'daily', d, mk, 'rewarded_viewers', COUNT(DISTINCT u) FROM rw GROUP BY 2, 3
UNION ALL SELECT 'daily', d, mk, 'reward_earned', COUNTIF(e = 'ad_reward_earned') FROM ev WHERE e = 'ad_reward_earned' GROUP BY 2, 3
UNION ALL SELECT 'daily', d, mk, 'interstitial_shows', COUNT(*) FROM ev WHERE e = 'ad_show' AND fmt = 'interstitial' GROUP BY 2, 3
UNION ALL SELECT 'placement', IFNULL(plc, '(none)'), mk, 'rewarded_shows', COUNT(*) FROM rw GROUP BY 2, 3
UNION ALL SELECT 'placement', IFNULL(plc, '(none)'), mk, 'rewarded_viewers', COUNT(DISTINCT u) FROM rw GROUP BY 2, 3
UNION ALL SELECT 'per_user_day', CAST(LEAST(n, 10) AS STRING), mk, 'user_days', COUNT(*) FROM ud GROUP BY 2, 3
