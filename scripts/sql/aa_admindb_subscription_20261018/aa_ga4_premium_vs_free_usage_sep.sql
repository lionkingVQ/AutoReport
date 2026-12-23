-- Artasy (AA) GA4 (BigQuery): người dùng trả tiền (user_type = 'premium') so với người dùng free dùng app thế nào trong 01-30/09/2026 — tô màu, tải tranh, đăng bài, nghe nhạc.
-- Một user là 'premium' nếu có ít nhất một event mang tham số user_type = 'premium' trong cửa sổ; còn lại là 'free'. Tách thêm nhóm US (user có event ở United States).
-- Mỗi user được gộp thành một dòng rồi tóm tắt theo nhóm; KHÔNG có cột cấp user. Loại event debug_event = 1. Thời lượng một phiên tô tối đa 4 giờ (14.400 giây).
-- music_share = tỉ lệ phiên tô (color_fm_session_end) có nghe nhạc (music_mood_used = TRUE). Quét khoảng 8,8 GiB (khoảng 0,05 USD).
-- Bảng GA4 tự xoá sau 60 ngày: cửa sổ 01-30/09/2026 chỉ chạy lại được tới khoảng 31/10/2026 (xem products/AA/knowledge-base/data-notes/global.md); sau đó chỉ còn file đã trích.
-- MÃ TRÍCH từ phiên phân tích 07/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. KHÔNG khai trong config/bq_query_registry.json: chạy một lần bằng ga4_bq_query.py.
-- Dùng cho: insights/retention-and-activity.md mục "Người trả tiền dùng app nhiều hay ít" (nghe nhạc 45% số phiên ở US premium so với 22% của US free).
-- Chạy (tính tiền BigQuery): python scripts/ga4_bq_query.py --product AA --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_ga4_premium_vs_free_usage_sep.sql --max-gb 10 --max-rows 100 --format csv --out "products/AA/Raw Data/GA4/adhoc/ga4_premium_vs_free_usage_AA_2026-09-01_2026-09-30.csv"
WITH ev AS (
  SELECT user_pseudo_id AS uid, event_name AS en, event_date AS d, platform, geo.country AS country,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64), CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_completed') AS comp,
    (SELECT COALESCE(value.string_value, CAST(value.int_value AS STRING)) FROM UNNEST(event_params) WHERE key = 'is_published') AS pub,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'music_mood_used') AS mus,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20260930'
    AND platform IN ('IOS', 'ANDROID')
    AND event_name IN ('color_fm_session_end', 'myzone_comp_dl_click', 'myzone_comp_restart_click', 'community_publish_click',
                       'color_fm_palette_color_save', 'artist_collection_pic_click', 'community_post_like', 'session_start')
),
u AS (
  SELECT uid,
    IF(COUNTIF(ut = 'premium') > 0, 'premium', 'free') AS grp,
    LOGICAL_OR(country = 'United States') AS us,
    COUNT(DISTINCT d) AS days,
    COUNTIF(en = 'color_fm_session_end') AS cs,
    SUM(IF(en = 'color_fm_session_end', LEAST(IFNULL(dur, 0), 14400), 0)) / 60 AS mins,
    COUNTIF(en = 'color_fm_session_end' AND comp IN ('TRUE', '1', 'true')) AS completed,
    COUNTIF(en = 'color_fm_session_end' AND mus = 'TRUE') AS music_sessions,
    COUNTIF(en = 'myzone_comp_dl_click') AS dl,
    COUNTIF(en = 'myzone_comp_restart_click') AS restart,
    COUNTIF(en = 'community_publish_click') AS publish,
    COUNTIF(en = 'color_fm_palette_color_save') AS palsave,
    COUNTIF(en = 'artist_collection_pic_click') AS artist,
    COUNTIF(en = 'community_post_like') AS likes
  FROM ev WHERE IFNULL(dbg, 0) = 0
  GROUP BY uid
)
SELECT grp, us, COUNT(*) AS users, COUNTIF(cs > 0) AS users_coloring,
  ROUND(AVG(days), 1) AS avg_days, APPROX_QUANTILES(days, 2)[OFFSET(1)] AS med_days,
  ROUND(AVG(cs), 1) AS avg_sessions,
  ROUND(AVG(mins), 0) AS avg_min, APPROX_QUANTILES(CAST(mins AS INT64), 2)[OFFSET(1)] AS med_min,
  APPROX_QUANTILES(CAST(mins AS INT64), 10)[OFFSET(9)] AS p90_min,
  ROUND(SUM(mins) / NULLIF(SUM(cs), 0), 1) AS min_per_session,
  ROUND(AVG(completed), 1) AS avg_completed,
  ROUND(SAFE_DIVIDE(SUM(music_sessions), SUM(cs)), 3) AS music_share,
  COUNTIF(dl > 0) AS users_dl, SUM(dl) AS dl_events,
  COUNTIF(restart > 0) AS users_restart, COUNTIF(publish > 0) AS users_publish,
  COUNTIF(palsave > 0) AS users_palsave, COUNTIF(artist > 0) AS users_artist, COUNTIF(likes > 0) AS users_like,
  COUNTIF(mins >= 600) AS users_10h_plus, SUM(IF(mins >= 600, mins, 0)) AS mins_by_10h_plus, SUM(mins) AS mins_total
FROM u GROUP BY grp, us ORDER BY grp, us
