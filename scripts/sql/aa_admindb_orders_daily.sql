-- AA — số đơn mua thật theo ngày × nền tảng, 01/07/2026–03/10/2026, để đối chiếu với cột `Số đơn` của Business Metrics.
-- DB lưu giờ UTC (NOW() = UTC_TIMESTAMP()). Trả cả ngày UTC lẫn ngày VN (UTC+7) vì chưa chốt Business Metrics tính ngày theo giờ nào.
-- Bỏ ios-sandbox, system và gói gem. all_rows = mọi dòng; realtime = purchase_date lệch created_at ≤ 60 phút (loại khôi phục/ghi muộn).
-- Chỉ trả số tổng hợp, không có cột cá nhân.
-- Chạy: python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_orders_daily.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_orders_daily_20261003.csv"
SELECT DATE(p.purchase_date) AS ngay_utc,
       DATE(DATE_ADD(p.purchase_date, INTERVAL 7 HOUR)) AS ngay_vn,
       p.platforms AS nen_tang,
       COUNT(*) AS all_rows,
       SUM(ABS(TIMESTAMPDIFF(MINUTE, p.created_at, p.purchase_date)) <= 60) AS realtime
FROM purchase p
WHERE p.platforms IN ('ios', 'android')
  AND p.product_id NOT LIKE '%gem%'
  AND p.purchase_date >= '2026-06-30'
  AND p.purchase_date < '2026-10-04'
GROUP BY 1, 2, 3
ORDER BY 1, 2, 3
