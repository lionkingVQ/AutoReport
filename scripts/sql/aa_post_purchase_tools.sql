-- Artasy (AA): mỗi sự kiện MUA trên GA4 14/05–30/09/2026 mà paywall_source là công cụ (demo_brush, premium_palette, color_peek, blank_canvas)
-- — chuỗi thao tác công cụ trong 24 giờ sau lúc mua, để biết cọ / bảng màu vừa mở khoá được user CHỌN LẠI hay chỉ còn đang được chọn sẵn
-- (report onboarding-segment-why-buy 02/10/2026, lý do "công cụ"). Định nghĩa mua như aa_purchase_moment_paths.sql.
--   * cv_*: lượt paywall cuối trong 600 giây trước mua (brush_type, palette_id).
--   * tool_seq: 30 sự kiện công cụ đầu tiên sau mua (color_fm_tool_click / color_fm_tool_use gộp theo 30 giây / color_fm_palette_* /
--     color_peek_* / blank_canvas_* / color_fm_session_start|end), dạng tên[:brush_type][#palette_id]@giây-sau-mua.
--   * first_tool_use_brush: brush_type của lượt tô đầu tiên sau mua; first_tool_click_brush: cọ được bấm chọn đầu tiên sau mua;
--     clicked_cv_brush_before_first_use: có bấm chọn đúng cọ của lượt chốt trước lượt tô đầu tiên không;
--     sessions_with_cv_brush_24h: số phiên tô (color_fm_session_start) có ít nhất một lượt tô bằng cọ của lượt chốt.
-- uid_hash = MD5(user_pseudo_id) — khớp moments_p2 bằng (uid_hash, p_ts). total_rows để kiểm không bị cắt. Chạy với --period 2026-05-14:2026-09-30.
WITH base AS (
  SELECT
    user_pseudo_id AS uid, event_name AS en, event_timestamp AS ts, PARSE_DATE('%Y%m%d', event_date) AS d, platform,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'paywall_source') AS pw_src,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'brush_type') AS brush,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'palette_id') AS palette_id,
    (SELECT value.int_value FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20261001'
    AND platform IN ('IOS', 'ANDROID')
    AND (event_name IN ('paywall_payment_complete', 'in_app_purchase', 'paywall_scr_view', 'color_fm_tool_click', 'color_fm_tool_use',
                        'color_fm_session_start', 'color_fm_session_end', 'color_peek_icon_click', 'color_peek_scr_view',
                        'blank_canvas_scr_view', 'blank_canvas_first_stroke')
         OR STARTS_WITH(event_name, 'color_fm_palette'))
),
purch AS (
  SELECT uid, ts AS p_ts, d AS p_date, platform, en AS p_event, pw_src AS p_src
  FROM base
  WHERE IFNULL(dbg, 0) != 1 AND en = 'paywall_payment_complete'
    AND pw_src IN ('demo_brush', 'premium_palette', 'color_peek', 'blank_canvas')
    AND d BETWEEN '2026-05-14' AND '2026-09-30'
),
ev AS (SELECT b.* FROM base b JOIN (SELECT DISTINCT uid FROM purch) USING (uid)),
cv AS (
  SELECT p.uid, p.p_ts,
    ARRAY_AGG(STRUCT(e.ts AS ts, e.brush AS brush, e.palette_id AS palette_id) ORDER BY e.ts DESC LIMIT 1)[SAFE_OFFSET(0)] AS c
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.en = 'paywall_scr_view' AND e.ts BETWEEN p.p_ts - 600000000 AND p.p_ts
  GROUP BY p.uid, p.p_ts
),
aft AS (  -- thao tác công cụ 24 giờ sau mua; lượt tô gộp theo 30 giây để chuỗi không bị nét vẽ lấp đầy
  SELECT p.uid, p.p_ts, e.en, e.brush, e.palette_id, MIN(e.ts) AS ts
  FROM purch p JOIN ev e ON e.uid = p.uid AND e.ts > p.p_ts AND e.ts <= p.p_ts + 86400000000
  WHERE e.en NOT IN ('paywall_payment_complete', 'in_app_purchase', 'paywall_scr_view')
  GROUP BY p.uid, p.p_ts, e.en, e.brush, e.palette_id, IF(e.en = 'color_fm_tool_use', DIV(e.ts, 30000000), e.ts)
),
sess AS (  -- gán lượt tô vào phiên tô gần nhất bắt đầu trước nó
  SELECT a.uid, a.p_ts, a.ts, a.brush,
    (SELECT MAX(s.ts) FROM aft s WHERE s.uid = a.uid AND s.p_ts = a.p_ts AND s.en = 'color_fm_session_start' AND s.ts <= a.ts) AS s_ts
  FROM aft a WHERE a.en = 'color_fm_tool_use'
),
agg AS (
  SELECT a.uid, a.p_ts,
    ARRAY_TO_STRING(ARRAY_AGG(CONCAT(a.en, IFNULL(CONCAT(':', a.brush), ''), IFNULL(CONCAT('#', a.palette_id), ''),
        '@', CAST(DIV(a.ts - a.p_ts, 1000000) AS STRING)) ORDER BY a.ts LIMIT 30), '|') AS tool_seq,
    ARRAY_AGG(IF(a.en = 'color_fm_tool_use', a.brush, NULL) IGNORE NULLS ORDER BY a.ts LIMIT 1)[SAFE_OFFSET(0)] AS first_tool_use_brush,
    MIN(IF(a.en = 'color_fm_tool_use', a.ts, NULL)) AS first_tool_use_ts,
    ARRAY_AGG(IF(a.en = 'color_fm_tool_click', a.brush, NULL) IGNORE NULLS ORDER BY a.ts LIMIT 1)[SAFE_OFFSET(0)] AS first_tool_click_brush,
    MIN(IF(a.en = 'color_fm_tool_click', a.ts, NULL)) AS first_tool_click_ts
  FROM aft a GROUP BY a.uid, a.p_ts
),
cvclick AS (
  SELECT p.uid, p.p_ts,
    MIN(IF(a.en = 'color_fm_tool_click' AND LOWER(REPLACE(a.brush, '_', '')) = LOWER(REPLACE(cv.c.brush, '_', '')), a.ts, NULL)) AS first_cv_brush_click_ts,
    MIN(IF(a.en = 'color_fm_tool_use' AND LOWER(REPLACE(a.brush, '_', '')) = LOWER(REPLACE(cv.c.brush, '_', '')), a.ts, NULL)) AS first_cv_brush_use_ts
  FROM purch p JOIN cv ON cv.uid = p.uid AND cv.p_ts = p.p_ts
  JOIN aft a ON a.uid = p.uid AND a.p_ts = p.p_ts
  GROUP BY p.uid, p.p_ts
),
cvsess AS (
  SELECT s.uid, s.p_ts, COUNT(DISTINCT s.s_ts) AS sessions_with_cv_brush_24h
  FROM sess s JOIN cv ON cv.uid = s.uid AND cv.p_ts = s.p_ts
  WHERE LOWER(REPLACE(s.brush, '_', '')) = LOWER(REPLACE(cv.c.brush, '_', ''))
  GROUP BY s.uid, s.p_ts
)
SELECT
  TO_HEX(MD5(p.uid)) AS uid_hash, p.p_ts, p.p_date, p.platform, p.p_src,
  cv.c.brush AS cv_brush, cv.c.palette_id AS cv_palette, SAFE_DIVIDE(p.p_ts - cv.c.ts, 1000000) AS sec_visit_to_purchase,
  g.first_tool_use_brush, SAFE_DIVIDE(g.first_tool_use_ts - p.p_ts, 1000000) AS sec_to_first_tool_use,
  g.first_tool_click_brush, SAFE_DIVIDE(g.first_tool_click_ts - p.p_ts, 1000000) AS sec_to_first_tool_click,
  SAFE_DIVIDE(cc.first_cv_brush_click_ts - p.p_ts, 1000000) AS sec_to_first_cv_brush_click,
  SAFE_DIVIDE(cc.first_cv_brush_use_ts - p.p_ts, 1000000) AS sec_to_first_cv_brush_use,
  (cc.first_cv_brush_click_ts IS NOT NULL AND (g.first_tool_use_ts IS NULL OR cc.first_cv_brush_click_ts <= g.first_tool_use_ts)) AS clicked_cv_brush_before_first_use,
  IFNULL(cs.sessions_with_cv_brush_24h, 0) AS sessions_with_cv_brush_24h,
  g.tool_seq,
  COUNT(*) OVER () AS total_rows
FROM purch p
LEFT JOIN cv ON cv.uid = p.uid AND cv.p_ts = p.p_ts
LEFT JOIN agg g ON g.uid = p.uid AND g.p_ts = p.p_ts
LEFT JOIN cvclick cc ON cc.uid = p.uid AND cc.p_ts = p.p_ts
LEFT JOIN cvsess cs ON cs.uid = p.uid AND cs.p_ts = p.p_ts
