-- Artasy (AA) GA4 (BigQuery): người dùng premium (user_type = 'premium') trong 01-30/09/2026 — phân bố số ngày tô màu trong tháng, loại máy, giờ trong ngày và thứ trong tuần.
-- Chỉ tính phiên tô màu (color_fm_session_end). Một user là 'premium' nếu có ít nhất một phiên tô mang user_type = 'premium'. Số ngày tô = số ngày có phiên tô; phút tô mỗi phiên tối đa 4 giờ.
-- Giờ và thứ tính theo GIỜ MÁY của user (event_timestamp cộng device.time_zone_offset_seconds); thứ: 1 = Chủ nhật ... 7 = Thứ bảy. seg = 'true' là user có event ở United States.
-- Bốn loại dòng trong một kết quả: days_bucket (nhóm số ngày tô), device (loại máy), local_hour_us_premium (số phiên và phút theo giờ, chỉ US premium), dow_us_premium (theo thứ, chỉ US premium).
-- n ở days_bucket và device là SỐ USER; ở local_hour_us_premium và dow_us_premium là SỐ PHIÊN. Loại event debug_event = 1. Không có cột cấp user. Quét khoảng 9,4 GiB (khoảng 0,06 USD).
-- Bảng GA4 tự xoá sau 60 ngày: cửa sổ 01-30/09/2026 chỉ chạy lại được tới khoảng 31/10/2026 (xem products/AA/knowledge-base/data-notes/global.md); sau đó chỉ còn file đã trích.
-- MÃ TRÍCH từ phiên phân tích 07/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. KHÔNG khai trong config/bq_query_registry.json: chạy một lần bằng ga4_bq_query.py.
-- Dùng cho: insights/retention-and-activity.md mục "Người trả tiền dùng app nhiều hay ít" (nhóm tô từ 10 ngày ≈ 10 giờ mỗi tháng; US premium 93% máy tính bảng, 46% số phiên 19:00-02:00).
-- Chạy (tính tiền BigQuery): python scripts/ga4_bq_query.py --product AA --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_ga4_premium_depth_hour_device_sep.sql --max-gb 10 --max-rows 200 --format csv --out "products/AA/Raw Data/GA4/adhoc/ga4_premium_depth_hour_device_AA_2026-09-01_2026-09-30.csv"
WITH ev AS (
  SELECT user_pseudo_id AS uid, event_name AS en, event_date AS d, geo.country AS country, device.category AS dev,
    EXTRACT(HOUR FROM TIMESTAMP_ADD(TIMESTAMP_MICROS(event_timestamp), INTERVAL IFNULL(device.time_zone_offset_seconds, 0) SECOND)) AS lh,
    EXTRACT(DAYOFWEEK FROM TIMESTAMP_ADD(TIMESTAMP_MICROS(event_timestamp), INTERVAL IFNULL(device.time_zone_offset_seconds, 0) SECOND)) AS dow,
    (SELECT value.string_value FROM UNNEST(event_params) WHERE key = 'user_type') AS ut,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64), CAST(value.double_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'duration_seconds') AS dur,
    (SELECT COALESCE(value.int_value, SAFE_CAST(value.string_value AS INT64)) FROM UNNEST(event_params) WHERE key = 'debug_event') AS dbg
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260901' AND '20260930'
    AND platform IN ('IOS', 'ANDROID') AND event_name = 'color_fm_session_end'
),
p AS (SELECT DISTINCT uid FROM ev WHERE ut = 'premium' AND IFNULL(dbg, 0) = 0),
u AS (
  SELECT e.uid, LOGICAL_OR(e.country = 'United States') AS us, ANY_VALUE(e.dev) AS dev,
    COUNT(DISTINCT e.d) AS days, SUM(LEAST(IFNULL(e.dur, 0), 14400)) / 60 AS mins
  FROM ev e JOIN p USING (uid) WHERE IFNULL(e.dbg, 0) = 0 GROUP BY e.uid
)
SELECT 'days_bucket' AS kind, CAST(us AS STRING) AS seg,
  CASE WHEN days = 1 THEN '1' WHEN days <= 3 THEN '2-3' WHEN days <= 9 THEN '4-9' WHEN days <= 19 THEN '10-19' ELSE '20+' END AS bucket,
  COUNT(*) AS n, ROUND(SUM(mins)) AS mins
FROM u GROUP BY 1, 2, 3
UNION ALL
SELECT 'device', CAST(us AS STRING), dev, COUNT(*), ROUND(SUM(mins)) FROM u GROUP BY 1, 2, 3
UNION ALL
SELECT 'local_hour_us_premium', 'true', CAST(e.lh AS STRING), COUNT(*), ROUND(SUM(LEAST(IFNULL(e.dur, 0), 14400)) / 60)
FROM ev e JOIN p USING (uid) WHERE e.country = 'United States' AND IFNULL(e.dbg, 0) = 0 GROUP BY 1, 2, 3
UNION ALL
SELECT 'dow_us_premium', 'true', CAST(e.dow AS STRING), COUNT(*), ROUND(SUM(LEAST(IFNULL(e.dur, 0), 14400)) / 60)
FROM ev e JOIN p USING (uid) WHERE e.country = 'United States' AND IFNULL(e.dbg, 0) = 0 GROUP BY 1, 2, 3
