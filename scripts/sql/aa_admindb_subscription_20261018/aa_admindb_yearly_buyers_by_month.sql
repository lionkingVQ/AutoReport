-- Artasy (AA) admin DB: số dòng mua GÓI NĂM (product_id có 'year') theo gói × nền tảng × tháng mua — để biết khi nào mẫu gia hạn gói năm đủ lớn.
-- Nguồn: bảng purchase, platforms = ios / android (bỏ ios-sandbox và system), cả lịch sử. Giờ UTC. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 ("Khi nào có mẫu đủ": người mua 02/2026 iOS 28 + Android 6; người mua 03/2026 iOS 67 + Android 17).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_yearly_buyers_by_month.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_yearly_buyers_by_month_<YYYYMMDD>.csv"
SELECT product_id, platforms, DATE_FORMAT(purchase_date,'%Y-%m') m, COUNT(*) n, MIN(DATE(purchase_date)) d0, MAX(DATE(purchase_date)) d1
FROM purchase
WHERE platforms IN ('ios','android') AND product_id LIKE '%year%'
GROUP BY 1,2,3
ORDER BY 3,1,2
