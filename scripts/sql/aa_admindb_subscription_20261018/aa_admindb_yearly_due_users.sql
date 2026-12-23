-- Artasy (AA) admin DB: số NGƯỜI MUA GÓI NĂM đã đủ 1 năm tính đến 19/10/2026 (mua trước 20/10/2025), theo nền tảng, sau khi bỏ dòng Android thử tăng tốc
-- (hết hạn trong vòng 24 giờ kể từ lúc mua: tài khoản kiểm thử giấy phép). trial_rows = số dòng thuộc gói dùng thử 3 ngày (`trial_yearly`). Giờ UTC.
-- Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc. Mốc 20/10/2025 = ngày chạy trừ 1 năm; chạy ngày khác thì đổi mốc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 (khoảng 17 người đủ 1 năm: iOS 14 gồm 8 `trial_yearly`, Android 3).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_yearly_due_users.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_yearly_due_users_<YYYYMMDD>.csv"
SELECT p.platforms pf, COUNT(DISTINCT p.user_id) users, COUNT(*) rows_, SUM(p.product_id LIKE '%trial%') trial_rows,
       MIN(DATE(p.purchase_date)) d0, MAX(DATE(p.purchase_date)) d1
FROM purchase p
WHERE p.platforms IN ('ios','android') AND p.product_id LIKE '%year%' AND p.purchase_date < '2025-10-20'
  AND NOT (p.platforms='android' AND p.time_expired/1000 < UNIX_TIMESTAMP(p.purchase_date)+86400)
GROUP BY 1
