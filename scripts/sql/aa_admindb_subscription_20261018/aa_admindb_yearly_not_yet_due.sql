-- Artasy (AA) admin DB: số dòng và số người mua GÓI NĂM từ 20/10/2025 trở đi — nhóm CHƯA ĐẾN HẠN gia hạn tính đến 19/10/2026. Giờ UTC.
-- Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc. Mốc 20/10/2025 = ngày chạy trừ 1 năm; chạy ngày khác thì đổi mốc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh (tên cột yearly_rows_2026 là của bản gốc).
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 (859 dòng mua / 838 người từ 20/10/2025 chưa đến hạn, nên chỉ khoảng 2% người mua gói năm đã đến hạn).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_yearly_not_yet_due.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_yearly_not_yet_due_<YYYYMMDD>.csv"
SELECT COUNT(*) yearly_rows_2026, COUNT(DISTINCT user_id) users
FROM purchase
WHERE platforms IN ('ios','android') AND product_id LIKE '%year%' AND purchase_date >= '2025-10-20'
