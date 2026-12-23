-- AA — đơn mua của user US theo giờ trong ngày (giờ VN = UTC+7), 01/03/2026–01/10/2026.
-- DB lưu giờ UTC (NOW() = UTC_TIMESTAMP()). Bỏ ios-sandbox và system.
-- purchase.country trống với đơn store → quốc gia lấy từ user.country.
-- realtime = purchase_date lệch created_at ≤ 60 phút (đơn ghi nhận đúng lúc mua; loại đơn khôi phục/ghi muộn).
-- Chỉ trả số tổng hợp, không có cột cá nhân.
SELECT HOUR(DATE_ADD(p.purchase_date, INTERVAL 7 HOUR)) AS gio_vn,
       COUNT(*) AS all_rows,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60) AS realtime,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.purchase_date >= '2026-07-01') AS realtime_q3,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.product_id LIKE '%weekly%') AS rt_weekly,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.product_id LIKE '%monthly%') AS rt_monthly,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.product_id LIKE '%yearly%') AS rt_yearly,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.platforms = 'ios') AS rt_ios,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60 AND p.platforms = 'android') AS rt_android
FROM purchase p
JOIN user u ON u.id = p.user_id
WHERE p.platforms IN ('ios', 'android')
  AND u.country = 'US'
  AND p.purchase_date >= '2026-03-01'
  AND p.purchase_date < '2026-10-02'
GROUP BY 1
ORDER BY 1
