-- Artasy (AA): chỉ số in-app tách US / ngoài US / toàn app, T9 = 03–30/09/2026, T10 = 04–31/10/2026 (cùng 28 ngày).
-- Đầu ra dạng dài: section, market, per, k, metric, value.
--   usage    : user hoạt động, user-ngày, session_start, phút (engagement_time_msec), người xem paywall, người mua.
--   ret      : cohort first_open trong kỳ; D1 = có session_start đúng d0+1; D7 = có session_start đúng d0+7
--              (D7 chỉ tính cohort đã đủ 7 ngày quan sát tới ngày cuối của bảng).
--   feat     : số user và số event theo event màn hình (*_scr_view) + vài event tính năng chính.
--   buy_src  : mỗi lượt mua (paywall_payment_complete) gắn với paywall_scr_view gần nhất trước đó của cùng user
--              (cùng ga_session_id): nguồn paywall và image_id của tranh dẫn tới paywall.
--   pic      : theo image_id: số user xem paywall từ tranh đó (premium_pic) và số người mua gắn với tranh đó.
-- Market của event = geo.country của chính event; market của cohort = country của first_open.
WITH ev AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS d,
    event_timestamp AS ts,
    user_pseudo_id AS uid,
    event_name,
    IF(geo.country = 'United States', 'US', 'NON_US') AS mkt,
    (SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'ga_session_id') AS sid,
    (SELECT COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING)) FROM UNNEST(event_params) ep WHERE ep.key = 'image_id') AS image_id,
    (SELECT ep.value.string_value FROM UNNEST(event_params) ep WHERE ep.key = 'paywall_source') AS pw_src,
    IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0) AS eng
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261106'
    AND platform IN ('IOS', 'ANDROID')
),
maxd AS (SELECT MAX(d) AS md FROM ev),
tg AS (
  SELECT *,
    CASE WHEN d BETWEEN DATE '2026-09-03' AND DATE '2026-09-30' THEN 'T9'
         WHEN d BETWEEN DATE '2026-10-04' AND DATE '2026-10-31' THEN 'T10' END AS per
  FROM ev
),
p AS (SELECT * FROM tg WHERE per IS NOT NULL),
pm AS (
  SELECT * FROM p
  UNION ALL
  SELECT * REPLACE ('ALL' AS mkt) FROM p
),
usage AS (
  SELECT 'usage' AS section, mkt AS market, per, '' AS k, metric, value FROM (
    SELECT mkt, per,
      CAST(COUNT(DISTINCT uid) AS FLOAT64) AS active_users,
      CAST(COUNT(DISTINCT CONCAT(uid, CAST(d AS STRING))) AS FLOAT64) AS user_days,
      CAST(COUNTIF(event_name = 'session_start') AS FLOAT64) AS sessions,
      CAST(SUM(eng) / 60000 AS FLOAT64) AS minutes,
      CAST(COUNT(*) AS FLOAT64) AS events,
      CAST(COUNT(DISTINCT IF(event_name = 'paywall_scr_view', uid, NULL)) AS FLOAT64) AS paywall_users,
      CAST(COUNT(DISTINCT IF(event_name = 'paywall_payment_complete', uid, NULL)) AS FLOAT64) AS buyers,
      CAST(COUNTIF(event_name = 'paywall_payment_complete') AS FLOAT64) AS purchases,
      CAST(COUNT(DISTINCT IF(event_name = 'color_fm_scr_view', uid, NULL)) AS FLOAT64) AS coloring_users,
      CAST(COUNTIF(event_name = 'color_fm_session_end') AS FLOAT64) AS color_sessions_end
    FROM pm GROUP BY mkt, per
  ) UNPIVOT (value FOR metric IN (active_users, user_days, sessions, minutes, events, paywall_users, buyers, purchases, coloring_users, color_sessions_end))
),
fo AS (
  SELECT uid, MIN(d) AS d0, ARRAY_AGG(mkt ORDER BY ts LIMIT 1)[OFFSET(0)] AS mkt
  FROM ev WHERE event_name = 'first_open' GROUP BY uid
),
ss AS (SELECT DISTINCT uid, d FROM ev WHERE event_name = 'session_start'),
coh AS (
  SELECT fo.uid, fo.mkt, fo.d0,
    CASE WHEN fo.d0 BETWEEN DATE '2026-09-03' AND DATE '2026-09-30' THEN 'T9'
         WHEN fo.d0 BETWEEN DATE '2026-10-04' AND DATE '2026-10-31' THEN 'T10' END AS per,
    EXISTS(SELECT 1 FROM ss WHERE ss.uid = fo.uid AND ss.d = DATE_ADD(fo.d0, INTERVAL 1 DAY)) AS r1,
    EXISTS(SELECT 1 FROM ss WHERE ss.uid = fo.uid AND ss.d = DATE_ADD(fo.d0, INTERVAL 7 DAY)) AS r7,
    DATE_ADD(fo.d0, INTERVAL 7 DAY) <= (SELECT md FROM maxd) AS ok7
  FROM fo
),
cohm AS (
  SELECT * FROM coh WHERE per IS NOT NULL
  UNION ALL
  SELECT * REPLACE ('ALL' AS mkt) FROM coh WHERE per IS NOT NULL
),
ret AS (
  SELECT 'ret' AS section, mkt AS market, per, '' AS k, metric, value FROM (
    SELECT mkt, per,
      CAST(COUNT(*) AS FLOAT64) AS new_users,
      CAST(COUNTIF(r1) AS FLOAT64) AS d1_active,
      CAST(COUNTIF(ok7) AS FLOAT64) AS d7_base,
      CAST(COUNTIF(ok7 AND r7) AS FLOAT64) AS d7_active
    FROM cohm GROUP BY mkt, per
  ) UNPIVOT (value FOR metric IN (new_users, d1_active, d7_base, d7_active))
),
feat AS (
  SELECT 'feat' AS section, mkt AS market, per, event_name AS k, metric, value FROM (
    SELECT mkt, per, event_name,
      CAST(COUNT(DISTINCT uid) AS FLOAT64) AS users,
      CAST(COUNT(*) AS FLOAT64) AS events
    FROM pm
    WHERE ENDS_WITH(event_name, '_scr_view')
       OR event_name IN ('color_fm_session_end', 'color_fm_tool_use', 'color_peek_icon_click', 'color_number_cell_click',
                         'community_post_view', 'color_fm_palette_color_add', 'artist_collection_pic_click', 'home_banner_click')
    GROUP BY mkt, per, event_name
  ) UNPIVOT (value FOR metric IN (users, events))
),
pw AS (
  SELECT uid, sid, ts, mkt, per, pw_src, image_id FROM pm WHERE event_name = 'paywall_scr_view'
),
buy AS (
  SELECT uid, sid, ts, mkt, per FROM pm WHERE event_name = 'paywall_payment_complete'
),
buy_ctx AS (
  SELECT b.mkt, b.per, b.uid,
    ARRAY_AGG(STRUCT(w.pw_src, w.image_id) ORDER BY w.ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS c
  FROM buy b
  LEFT JOIN pw w ON w.uid = b.uid AND w.mkt = b.mkt AND w.sid = b.sid AND w.ts <= b.ts
  GROUP BY b.mkt, b.per, b.uid, b.ts
),
buy_src AS (
  SELECT 'buy_src' AS section, mkt AS market, per, IFNULL(c.pw_src, '(không có paywall cùng phiên)') AS k,
    'buyers' AS metric, CAST(COUNT(DISTINCT uid) AS FLOAT64) AS value
  FROM buy_ctx GROUP BY 1, 2, 3, 4
),
pic_buy AS (
  SELECT mkt, per, c.image_id AS image_id, COUNT(DISTINCT uid) AS buyers
  FROM buy_ctx WHERE c.pw_src = 'premium_pic' AND c.image_id IS NOT NULL GROUP BY 1, 2, 3
),
pic_view AS (
  SELECT mkt, per, image_id, COUNT(DISTINCT uid) AS pw_users
  FROM pw WHERE pw_src = 'premium_pic' AND image_id IS NOT NULL GROUP BY 1, 2, 3
),
pic AS (
  SELECT 'pic' AS section, mkt AS market, per, image_id AS k, metric, value FROM (
    SELECT v.mkt, v.per, v.image_id, CAST(v.pw_users AS FLOAT64) AS pw_users, CAST(IFNULL(b.buyers, 0) AS FLOAT64) AS buyers
    FROM pic_view v LEFT JOIN pic_buy b USING (mkt, per, image_id)
    WHERE v.pw_users >= 20 OR b.buyers > 0
  ) UNPIVOT (value FOR metric IN (pw_users, buyers))
)
SELECT section, market, per, k, metric, CAST(value AS FLOAT64) AS value FROM usage
UNION ALL SELECT section, market, per, k, metric, CAST(value AS FLOAT64) FROM ret
UNION ALL SELECT * FROM feat
UNION ALL SELECT * FROM buy_src
UNION ALL SELECT * FROM pic
