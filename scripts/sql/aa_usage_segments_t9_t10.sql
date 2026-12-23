-- Usage theo nhóm hành vi của TOÀN BỘ user hoạt động Artasy (AA): người hoàn thành tranh, người tô nhiều tranh, người nhiều thao tác, người vào MyZone.
-- T9 = 03–30/09/2026, T10 = 04–31/10/2026 (cùng 28 ngày). Hai phạm vi: all = Android + iOS mọi máy, ipad = iOS + device.category = tablet.
-- Mỗi dòng = kỳ × phạm vi × kiểu phân khúc × giá trị phân khúc. Một user thuộc đúng một giá trị của mỗi kiểu phân khúc trong mỗi kỳ.
-- Định nghĩa (đều tính trong cả kỳ, theo user):
--   hoan_thanh      : có ≥1 color_fm_session_end với is_completed = TRUE (is_completed là chuỗi 'TRUE'/'FALSE', vài dòng cũ là 1/0).
--   so_tranh        : số image_id khác nhau trên color_fm_session_end (tranh có phiên tô kết thúc); 0 / 1 / 2-3 / 4+.
--   so_thao_tac     : số color_fm_tool_use trong kỳ; 0 / 1-99 / 100-499 / 500-1999 / 2000+.
--   myzone          : có ≥1 myzone_scr_view.
-- Chỉ số mỗi dòng: users, trung bình event, ngày hoạt động, phút (Σ engagement_time_msec ÷ 60000), session_start, lượt tô xong,
-- số tranh khác nhau, tool use mỗi user; tỷ lệ user vào MyZone, thấy paywall, mua (paywall_payment_complete); tỷ lệ user mới trong kỳ (có first_open).
-- Nước và máy của user = event mới nhất của user đó trong kỳ (cùng cách với aa_active_users_by_country). Bảng GA4 hết hạn sau 60 ngày:
-- các ngày 03–05/09 có thể đã bị xoá, khi đó T9 thực tế ngắn hơn 28 ngày (trung bình theo user vẫn dùng được, tổng thì không).
WITH ev AS (
  SELECT
    PARSE_DATE('%Y%m%d', event_date) AS d,
    event_timestamp AS ts,
    user_pseudo_id AS uid,
    event_name,
    platform,
    device.category AS dev,
    (SELECT COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING)) FROM UNNEST(event_params) ep WHERE ep.key = 'image_id') AS image_id,
    UPPER((SELECT COALESCE(ep.value.string_value, CAST(ep.value.int_value AS STRING)) FROM UNNEST(event_params) ep WHERE ep.key = 'is_completed')) AS is_completed,
    IFNULL((SELECT ep.value.int_value FROM UNNEST(event_params) ep WHERE ep.key = 'engagement_time_msec'), 0) AS eng
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260903' AND '20261031'
    AND platform IN ('IOS', 'ANDROID')
),
tg AS (
  SELECT *,
    CASE WHEN d BETWEEN DATE '2026-09-03' AND DATE '2026-09-30' THEN 'T9'
         WHEN d BETWEEN DATE '2026-10-04' AND DATE '2026-10-31' THEN 'T10' END AS per
  FROM ev
),
u AS (
  SELECT
    per, uid,
    ARRAY_AGG(platform ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS plat,
    ARRAY_AGG(dev ORDER BY ts DESC LIMIT 1)[OFFSET(0)] AS dev,
    COUNT(*) AS events,
    COUNT(DISTINCT d) AS active_days,
    SUM(eng) / 60000 AS minutes,
    COUNTIF(event_name = 'session_start') AS sessions,
    COUNTIF(event_name = 'color_fm_session_end' AND is_completed IN ('TRUE', '1')) AS n_done,
    COUNT(DISTINCT IF(event_name = 'color_fm_session_end', image_id, NULL)) AS n_images,
    COUNTIF(event_name = 'color_fm_tool_use') AS tool_use,
    COUNTIF(event_name = 'myzone_scr_view') AS myzone,
    COUNTIF(event_name = 'paywall_scr_view') > 0 AS saw_paywall,
    COUNTIF(event_name = 'paywall_payment_complete') > 0 AS bought,
    COUNTIF(event_name = 'first_open') > 0 AS is_new
  FROM tg
  WHERE per IS NOT NULL
  GROUP BY per, uid
),
scoped AS (
  SELECT u.*, scope
  FROM u
  CROSS JOIN UNNEST(['all', 'ipad']) AS scope
  WHERE scope = 'all' OR (plat = 'IOS' AND dev = 'tablet')
),
seg AS (
  SELECT per, scope, 'hoan_thanh' AS seg_type,
    IF(n_done >= 1, '1_co_hoan_thanh', '0_khong_hoan_thanh') AS seg_value, * EXCEPT (per, scope)
  FROM scoped
  UNION ALL
  SELECT per, scope, 'so_tranh',
    CASE WHEN n_images = 0 THEN '0_tranh' WHEN n_images = 1 THEN '1_tranh' WHEN n_images <= 3 THEN '2_3_tranh' ELSE '4_tranh_tro_len' END,
    * EXCEPT (per, scope)
  FROM scoped
  UNION ALL
  SELECT per, scope, 'so_thao_tac',
    CASE WHEN tool_use = 0 THEN '0' WHEN tool_use < 100 THEN '1_99' WHEN tool_use < 500 THEN '100_499' WHEN tool_use < 2000 THEN '500_1999' ELSE '2000_tro_len' END,
    * EXCEPT (per, scope)
  FROM scoped
  UNION ALL
  SELECT per, scope, 'myzone',
    IF(myzone > 0, '1_co_vao_myzone', '0_khong_vao_myzone'),
    * EXCEPT (per, scope)
  FROM scoped
)
SELECT
  per, scope, seg_type, seg_value,
  COUNT(*) AS users,
  ROUND(AVG(events), 1) AS avg_events,
  ROUND(AVG(active_days), 2) AS avg_active_days,
  ROUND(AVG(minutes), 2) AS avg_minutes,
  ROUND(AVG(sessions), 2) AS avg_sessions,
  ROUND(AVG(n_done), 2) AS avg_completed,
  ROUND(AVG(n_images), 2) AS avg_images,
  ROUND(AVG(tool_use), 1) AS avg_tool_use,
  ROUND(AVG(IF(myzone > 0, 1, 0)), 4) AS pct_myzone,
  ROUND(AVG(IF(saw_paywall, 1, 0)), 4) AS pct_paywall,
  ROUND(AVG(IF(bought, 1, 0)), 4) AS pct_bought,
  ROUND(AVG(IF(is_new, 1, 0)), 4) AS pct_new_in_period
FROM seg
GROUP BY per, scope, seg_type, seg_value
ORDER BY scope, seg_type, seg_value, per
