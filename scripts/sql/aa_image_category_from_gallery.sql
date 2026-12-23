-- Artasy (AA): suy ra chủ đề (category) của từng tranh từ chính hành vi trong GA4, vì event tô màu chỉ mang image_id.
-- Cách suy: một lượt mở tranh (color_appearance_scr_view, hoặc color_fm_scr_view có source = 'gallery') xảy ra trong 10 phút
-- sau lượt xem tab gallery gần nhất (gallery_scr_view.type), và không có màn khác (home/search/myzone/collection/community) chen giữa.
-- Đầu ra: image_id × gallery type × số lượt mở + số user. Đây là SUY DIỄN (T4): bảng tranh–chủ đề thật nằm ở admin DB (picture_category).
-- Cửa sổ cố định trong SQL (14/05–30/09/2026) nên chạy với --period 2026-05-14:2026-09-30.
WITH e AS (
  SELECT user_pseudo_id AS uid, event_timestamp AS ts, event_name,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'type') AS typ,
         (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'source') AS src,
         (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'image_id') AS img
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260514' AND '20260930'
    AND event_name IN ('gallery_scr_view', 'color_fm_scr_view', 'color_appearance_scr_view',
                       'home_scr_view', 'search_src_view', 'search_scr_view', 'myzone_scr_view',
                       'collection_scr_view', 'community_scr_view', 'artist_profile_view')
),
s AS (
  SELECT *,
    LAST_VALUE(IF(event_name = 'gallery_scr_view', typ, NULL) IGNORE NULLS)
      OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS gal_type,
    LAST_VALUE(IF(event_name = 'gallery_scr_view', ts, NULL) IGNORE NULLS)
      OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS gal_ts,
    LAST_VALUE(IF(event_name NOT IN ('color_fm_scr_view', 'color_appearance_scr_view'), event_name, NULL) IGNORE NULLS)
      OVER (PARTITION BY uid ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) AS last_screen
  FROM e
)
SELECT img AS image_id, gal_type, COUNT(*) AS opens, COUNT(DISTINCT uid) AS users
FROM s
WHERE event_name IN ('color_appearance_scr_view', 'color_fm_scr_view')
  AND img IS NOT NULL
  AND (event_name = 'color_appearance_scr_view' OR src = 'gallery')
  AND last_screen = 'gallery_scr_view'
  AND gal_type IS NOT NULL
  AND ts - gal_ts <= 600 * 1000000
GROUP BY 1, 2
ORDER BY 1, 3 DESC
