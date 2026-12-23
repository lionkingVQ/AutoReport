-- Artasy (AA) admin DB: các dòng mua gói LIFETIME (product_id có 'lifetime': artasy_iap_lifetime, artasy_iap_lifetime_sale30) theo gói × nền tảng × tháng mua (giờ UTC).
-- platforms = ios-sandbox (mua thử) và system (cấp tay) KHÔNG phải đơn thật; đơn thật là ios và android. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 02/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Số trong KB là của ngày 02/10/2026.
-- Dùng cho: data-notes/admin-db.md mục "Bẫy khi đọc" (Lifetime: 22 dòng, trong đó 7 dòng là đơn thật trên store — Android 5, iOS 2, 05-10/2025; từ 05/04/2026 không có đơn Lifetime thật nào).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_lifetime_rows.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_purchase_lifetime_rows_<YYYYMMDD>.csv"
SELECT product_id, platforms, DATE_FORMAT(purchase_date,'%Y-%m') m, COUNT(*) n
FROM purchase
WHERE product_id LIKE '%lifetime%'
GROUP BY 1,2,3
ORDER BY 3
