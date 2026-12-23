-- AA: dò cơ chế dùng thử Color Peek — đếm lượt bật (icon on), lượt mở danh sách, số tranh, số ngày
-- của user free trước lần đầu gặp paywall Color Peek, và event ngay trước paywall (07/09–31/10/2026)
WITH ev AS (
  SELECT user_pseudo_id AS u, event_name AS e, event_timestamp AS ts, event_date AS d,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'ga_session_id') AS sid,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_id') AS img,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'mode') AS mode,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS ps
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260907' AND '20261031'
    AND (event_name LIKE 'color_peek%' OR event_name IN ('paywall_scr_view', 'color_fm_scr_view'))
),
pw AS (SELECT u, MIN(ts) AS pw_ts FROM ev WHERE e = 'paywall_scr_view' AND ps = 'color_peek' GROUP BY u),
prev AS (
  SELECT ev.u, ARRAY_AGG(STRUCT(ev.e AS e, ev.mode AS mode) ORDER BY ev.ts DESC LIMIT 1)[OFFSET(0)] AS p
  FROM ev JOIN pw USING (u) WHERE ev.ts < pw.pw_ts AND ev.e != 'paywall_scr_view' GROUP BY ev.u
),
per_user AS (
  SELECT ev.u,
    COUNTIF(e = 'color_peek_icon_click' AND mode = 'on') AS on_clicks,
    COUNT(DISTINCT IF(e = 'color_peek_scr_view', img, NULL)) AS sv_img,
    COUNT(DISTINCT IF(e = 'color_peek_scr_view', sid, NULL)) AS sv_sess,
    COUNT(DISTINCT IF(e = 'color_peek_scr_view', d, NULL)) AS sv_days,
    COUNT(DISTINCT IF(e LIKE 'color_peek%', d, NULL)) AS peek_days
  FROM ev JOIN pw USING (u) WHERE ev.ts < pw.pw_ts GROUP BY ev.u
)
SELECT 'on_clicks' AS k, CAST(on_clicks AS STRING) AS v, COUNT(*) AS users FROM per_user GROUP BY 1, 2
UNION ALL SELECT 'sv_img', CAST(sv_img AS STRING), COUNT(*) FROM per_user GROUP BY 1, 2
UNION ALL SELECT 'sv_sess', CAST(sv_sess AS STRING), COUNT(*) FROM per_user GROUP BY 1, 2
UNION ALL SELECT 'sv_days', CAST(sv_days AS STRING), COUNT(*) FROM per_user GROUP BY 1, 2
UNION ALL SELECT 'peek_days', CAST(peek_days AS STRING), COUNT(*) FROM per_user GROUP BY 1, 2
UNION ALL SELECT 'prev_event', CONCAT(p.e, ':', IFNULL(p.mode, '')), COUNT(*) FROM prev GROUP BY 1, 2
ORDER BY k, users DESC
