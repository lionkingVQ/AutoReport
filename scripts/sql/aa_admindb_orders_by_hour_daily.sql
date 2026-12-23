-- Số đơn mua theo NGÀY × GIỜ (giờ Việt Nam = UTC+7) — Artasy (AA), 06/09–05/10/2026 (30 ngày VN trọn, bản sao DB dừng cập nhật 05/10 17:50 UTC).
-- Đơn = dòng `purchase` của store (platforms ios / android); bỏ ios-sandbox (mua thử) và system (cấp tay). Giờ theo `purchase_date` (UTC) + 7 giờ.
-- late = số dòng ghi vào DB muộn hơn 60 phút so với lúc mua (khôi phục / đồng bộ trễ) — vẫn tính vào n.
-- Chỉ số tổng hợp, không có cột cá nhân.
SELECT
  DATE(DATE_ADD(purchase_date, INTERVAL 7 HOUR)) AS d_vn,
  HOUR(DATE_ADD(purchase_date, INTERVAL 7 HOUR)) AS h_vn,
  platforms,
  COUNT(*) AS n,
  SUM(TIMESTAMPDIFF(MINUTE, purchase_date, created_at) > 60) AS late
FROM purchase
WHERE platforms IN ('ios', 'android')
  AND purchase_date >= '2026-09-05 17:00:00'
  AND purchase_date <  '2026-10-05 17:00:00'
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
