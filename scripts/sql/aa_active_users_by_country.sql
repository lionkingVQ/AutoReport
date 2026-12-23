-- DAU / WAU / MAU theo NGÀY báo cáo × nhóm nước × nền tảng — Artasy (AA), 01/09–12/10/2026.
-- "Hoạt động" = user_pseudo_id có ít nhất một event trong ngày (cùng định nghĩa cột active_users của aa_hourly_device.sql;
-- GA4 giao diện đếm thêm điều kiện phiên có tương tác nên số tuyệt đối có thể lệch nhẹ, xu hướng giống).
-- Nước và nền tảng của một user = nước/nền tảng ở event MỚI NHẤT của user đó trong cửa sổ (mỗi user đúng một nhóm → các nhóm cộng lại ra tổng).
-- WAU(d) = user hoạt động trong d-6..d; MAU(d) = d-29..d. Bảng GA4 hết hạn 60 ngày nên MAU chỉ đủ từ ngày có đủ 30 ngày dữ liệu (cột mau_full = 1).
-- Cột new_users = user có first_open đúng ngày d. Không đọc event_params → quét nhỏ.
WITH ud AS (
  SELECT
    user_pseudo_id AS uid,
    PARSE_DATE('%Y%m%d', event_date) AS d,
    ARRAY_AGG(geo.country ORDER BY event_timestamp DESC LIMIT 1)[OFFSET(0)] AS ctry,
    ARRAY_AGG(platform ORDER BY event_timestamp DESC LIMIT 1)[OFFSET(0)] AS plat,
    LOGICAL_OR(event_name = 'first_open') AS is_fo
  FROM `artasy-68fd4.analytics_479360879.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20260814' AND '20261012'
    AND platform IN ('IOS', 'ANDROID')
  GROUP BY uid, d
),
u AS (
  SELECT
    uid,
    ARRAY_AGG(ctry ORDER BY d DESC LIMIT 1)[OFFSET(0)] AS ctry,
    ARRAY_AGG(plat ORDER BY d DESC LIMIT 1)[OFFSET(0)] AS plat
  FROM ud
  GROUP BY uid
),
days AS (
  SELECT d FROM UNNEST(GENERATE_DATE_ARRAY(DATE '2026-09-01', DATE '2026-10-12')) AS d
)
SELECT
  days.d AS report_date,
  IF(u.ctry = 'Indonesia', 'Indonesia', IF(u.ctry = 'United States', 'United States', 'Other')) AS ctry_grp,
  u.plat AS platform,
  COUNT(DISTINCT IF(ud.d = days.d, ud.uid, NULL)) AS dau,
  COUNT(DISTINCT IF(ud.d >= DATE_SUB(days.d, INTERVAL 6 DAY), ud.uid, NULL)) AS wau,
  COUNT(DISTINCT ud.uid) AS mau,
  COUNT(DISTINCT IF(ud.d = days.d AND ud.is_fo, ud.uid, NULL)) AS new_users,
  IF(DATE_SUB(days.d, INTERVAL 29 DAY) >= DATE '2026-08-14', 1, 0) AS mau_full
FROM days
JOIN ud ON ud.d BETWEEN DATE_SUB(days.d, INTERVAL 29 DAY) AND days.d
JOIN u ON u.uid = ud.uid
GROUP BY 1, 2, 3, 8
ORDER BY 1, 2, 3
