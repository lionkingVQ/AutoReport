-- AA: dò số lượt dùng thử Color Peek của user free trước khi gặp paywall Color Peek (07/09–31/10/2026)
WITH ev AS (
  SELECT user_pseudo_id AS u, event_name AS e, event_timestamp AS ts, event_date AS d,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS sid,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_id') AS img,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS ps
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260907' AND '20261031'
    AND (event_name IN ('color_peek_icon_click','color_peek_scr_view','color_peek_version_selected','color_peek_floating_view','color_peek_floating_eyedrop')
         OR (event_name = 'paywall_scr_view'))
),
pw AS (SELECT u, MIN(ts) AS pw_ts FROM ev WHERE e = 'paywall_scr_view' AND ps = 'color_peek' GROUP BY u),
pre AS (
  SELECT ev.u, ev.e, ev.sid, ev.img, ev.d
  FROM ev JOIN pw USING (u)
  WHERE ev.ts < pw.pw_ts AND ev.e LIKE 'color_peek%' AND ev.ut = 'free'
),
per_user AS (
  SELECT u,
    COUNTIF(e = 'color_peek_floating_view') AS fv,
    COUNTIF(e = 'color_peek_version_selected') AS vs,
    COUNTIF(e = 'color_peek_scr_view') AS sv,
    COUNTIF(e = 'color_peek_icon_click') AS ic,
    COUNT(DISTINCT IF(e = 'color_peek_floating_view', sid, NULL)) AS fv_sess,
    COUNT(DISTINCT IF(e = 'color_peek_floating_view', img, NULL)) AS fv_img,
    COUNT(DISTINCT IF(e = 'color_peek_floating_view', d, NULL)) AS fv_days
  FROM pre GROUP BY u
)
SELECT 'fv' AS k, fv AS n, COUNT(*) AS users FROM per_user GROUP BY 1,2
UNION ALL SELECT 'fv_sess', fv_sess, COUNT(*) FROM per_user GROUP BY 1,2
UNION ALL SELECT 'fv_img', fv_img, COUNT(*) FROM per_user GROUP BY 1,2
UNION ALL SELECT 'vs', vs, COUNT(*) FROM per_user GROUP BY 1,2
UNION ALL SELECT 'sv', sv, COUNT(*) FROM per_user GROUP BY 1,2
UNION ALL SELECT 'pw_users_total', NULL, (SELECT COUNT(*) FROM pw)
UNION ALL SELECT 'pw_users_with_free_pre', NULL, (SELECT COUNT(*) FROM per_user)
ORDER BY k, n
