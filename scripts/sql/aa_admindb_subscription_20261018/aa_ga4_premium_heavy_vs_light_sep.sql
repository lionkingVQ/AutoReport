-- Artasy (AA) GA4 (BigQuery): trong người dùng premium (user_type = 'premium') 01-30/09/2026, nhóm theo SỐ NGÀY TÔ MÀU trong tháng (0 / 1-3 / 4-9 / 10 trở lên) và so các hành vi:
-- tỉ lệ phiên nghe nhạc, số tranh hoàn thành trung bình, % user tải tranh đã tô, đăng bài, lưu màu tuỳ chỉnh, mở bộ sưu tập nghệ sĩ, bật âm thanh nền, xem bộ sưu tập, tìm kiếm, thích bài, tô lại.
-- "Ngày tô màu" = ngày có ít nhất một event color_fm_session_end của user đó (cách tính này trước đây chưa được ghi lại). Một user là 'premium' nếu có ít nhất một event trong danh sách mang user_type = 'premium'.
-- Loại event debug_event = 1. Không có cột cấp user. Quét khoảng 8,5 GiB (khoảng 0,05 USD).
-- Bảng GA4 tự xoá sau 60 ngày: cửa sổ 01-30/09/2026 chỉ chạy lại được tới khoảng 31/10/2026 (xem products/AA/knowledge-base/data-notes/global.md); sau đó chỉ còn file đã trích.
-- MÃ TRÍCH từ phiên phân tích 07/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. KHÔNG khai trong config/bq_query_registry.json: chạy một lần bằng ga4_bq_query.py.
-- Dùng cho: insights/retention-and-activity.md mục "Người trả tiền dùng app nhiều hay ít" (659 user premium: 56% tô 1-3 ngày, 33% 4-9, 10% từ 10 ngày; hành vi nhóm 10+ ngày so với nhóm 1-3 ngày).
-- Chạy (tính tiền BigQuery): python scripts/ga4_bq_query.py --product AA --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_ga4_premium_heavy_vs_light_sep.sql --max-gb 15 --max-rows 20 --format csv --out "products/AA/Raw Data/GA4/adhoc/ga4_premium_heavy_vs_light_AA_2026-09-01_2026-09-30.csv"
WITH ev AS (
  SELECT user_pseudo_id AS uid, event_name AS en, event_date AS d,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64), CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'music_mood_used') AS mus,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'active_color_peek') AS peek,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS comp,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'image_type') AS itype,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('color_fm_session_end', 'myzone_comp_dl_click', 'community_publish_click', 'color_fm_palette_color_save',
                       'artist_collection_pic_click', 'ambient_sound_enabled', 'music_mood_play', 'collection_scr_view', 'search_src_view',
                       'community_post_like', 'myzone_comp_restart_click')
),
p AS (SELECT DISTINCT uid FROM ev WHERE ut = 'premium' AND IFNULL(dbg, 0) = 0),
u AS (
  SELECT e.uid,
    COUNT(DISTINCT IF(en = 'color_fm_session_end', d, NULL)) AS cdays,
    COUNTIF(en = 'color_fm_session_end') AS cs,
    COUNTIF(en = 'color_fm_session_end' AND mus = 'TRUE') AS mus_s,
    COUNTIF(en = 'color_fm_session_end' AND peek IN ('TRUE', '1', 'true')) AS peek_s,
    COUNTIF(en = 'color_fm_session_end' AND comp IN ('TRUE', '1', 'true')) AS comp_s,
    COUNTIF(en = 'color_fm_session_end' AND itype = 'premium') AS prem_img_s,
    COUNTIF(en = 'myzone_comp_dl_click') AS dl, COUNTIF(en = 'community_publish_click') AS pub,
    COUNTIF(en = 'color_fm_palette_color_save') AS pal, COUNTIF(en = 'artist_collection_pic_click') AS art,
    COUNTIF(en = 'ambient_sound_enabled') AS amb, COUNTIF(en = 'collection_scr_view') AS coll,
    COUNTIF(en = 'search_src_view') AS srch, COUNTIF(en = 'community_post_like') AS lk, COUNTIF(en = 'myzone_comp_restart_click') AS rst
  FROM ev e JOIN p USING (uid) WHERE IFNULL(e.dbg, 0) = 0 GROUP BY e.uid
)
SELECT CASE WHEN cdays = 0 THEN '0' WHEN cdays <= 3 THEN '1-3' WHEN cdays <= 9 THEN '4-9' ELSE '10+' END AS seg,
  COUNT(*) AS users,
  ROUND(SAFE_DIVIDE(SUM(mus_s), SUM(cs)), 3) AS music_share, ROUND(SAFE_DIVIDE(SUM(peek_s), SUM(cs)), 3) AS peek_share,
  ROUND(SAFE_DIVIDE(SUM(comp_s), SUM(cs)), 3) AS completed_share, ROUND(SAFE_DIVIDE(SUM(prem_img_s), SUM(cs)), 3) AS premium_img_share,
  ROUND(AVG(comp_s), 1) AS avg_completed,
  ROUND(COUNTIF(dl > 0) / COUNT(*), 3) AS pct_dl, ROUND(COUNTIF(pub > 0) / COUNT(*), 3) AS pct_pub,
  ROUND(COUNTIF(pal > 0) / COUNT(*), 3) AS pct_palsave, ROUND(COUNTIF(art > 0) / COUNT(*), 3) AS pct_artist,
  ROUND(COUNTIF(amb > 0) / COUNT(*), 3) AS pct_ambient, ROUND(COUNTIF(coll > 0) / COUNT(*), 3) AS pct_collection,
  ROUND(COUNTIF(srch > 0) / COUNT(*), 3) AS pct_search, ROUND(COUNTIF(lk > 0) / COUNT(*), 3) AS pct_like, ROUND(COUNTIF(rst > 0) / COUNT(*), 3) AS pct_restart
FROM u GROUP BY 1 ORDER BY 1
