-- Artasy (AA) admin DB: kiểm chất lượng bảng purchase cho đơn thật trên store (platforms = ios / android), theo nền tảng:
--   n = số dòng; null_orig = số dòng KHÔNG có original_transaction_id (không gộp được gia hạn về đơn gốc);
--   has_purchase_country = số dòng có cột purchase.country (KB: 0 — cột này trống ở mọi đơn store); has_user_country = số dòng nối được user có nước;
--   bad_date = số dòng có purchase_date trước 2025 (KB: 7 dòng 1970-01-01); created_after_pd = số dòng ghi vào DB muộn hơn 60 phút so với purchase_date (khôi phục / đồng bộ trễ).
-- Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- DỰNG LẠI ngày 28/10/2026 để tái lập: gộp hai câu của lần chạy gốc 02/10/2026 (một câu đếm toàn bộ, một câu GROUP BY nền tảng) thành một câu GROUP BY nền tảng; cộng hai dòng ra số toàn bộ.
-- Đã chạy thật ngày 28/10/2026 (rc=0). LƯU Ý: số trong KB là của ngày 02/10/2026; DB sau đó được làm mới tới 05/10/2026 17:50 UTC nên chạy lại bây giờ cho số lớn hơn.
-- Dùng cho: data-notes/admin-db.md mục "Bẫy khi đọc" (3.239 đơn store = 2.573 iOS + 666 Android; 3.211/3.239 nối được user; 2.776/3.239 không có original_transaction_id = iOS 2.157 + Android 619;
-- 7 dòng 1970-01-01; iOS 531 dòng ghi muộn hơn 60 phút; purchase.country trống).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_store_integrity.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_purchase_store_integrity_<YYYYMMDD>.csv"
SELECT p.platforms, COUNT(*) AS n,
       SUM(p.original_transaction_id IS NULL) AS null_orig,
       SUM(p.country IS NOT NULL) AS has_purchase_country,
       SUM(u.country IS NOT NULL) AS has_user_country,
       SUM(p.purchase_date < '2025-01-01') AS bad_date,
       SUM(TIMESTAMPDIFF(MINUTE, p.purchase_date, p.created_at) > 60) AS created_after_pd
FROM purchase p LEFT JOIN `user` u ON u.id = p.user_id
WHERE p.platforms IN ('ios', 'android')
GROUP BY p.platforms
