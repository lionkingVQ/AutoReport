-- Artasy (AA) admin DB: kết quả xác thực biên nhận (purchase_log) theo nền tảng × mã trạng thái: số dòng và số người dùng khác nhau.
-- status_code 200 = thành công; 400 = lỗi (phần lớn là ios-sandbox mua thử); 402, 409 = mã khác. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 02/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Số trong KB là của ngày 02/10/2026.
-- Dùng cho: data-notes/admin-db.md mục "Bẫy khi đọc" (status_code 400 phần lớn là sandbox: 24.869 dòng / 6 user; riêng Android 1.120 lỗi 400 / 54 user so với 618 lượt thành công / 316 user).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_log_status.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_purchase_log_status_<YYYYMMDD>.csv"
SELECT platforms, status_code, COUNT(*) n, COUNT(DISTINCT user_id) users
FROM purchase_log
GROUP BY 1,2
ORDER BY 1,2
