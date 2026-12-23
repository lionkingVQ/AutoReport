-- Artasy (AA) admin DB: số dòng mua mỗi ngày (theo ngày UTC của created_at, từ 20/09/2026, bỏ ios-sandbox và system) — để thấy bản sao DB đứng yên là do DB không được làm mới
-- chứ không phải hết đơn: trước điểm dừng 05/10/2026 17:50 UTC vẫn có khoảng 4-21 dòng mỗi ngày. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 13/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Lần chạy gốc: từ 4 đến 21 dòng mỗi ngày trong 20/09-05/10 (ngày 05/10 chỉ tới 17:50 UTC).
-- Dùng cho: data-notes/admin-db.md mục "Truy cập" (kiểm 13/10/2026: trước điểm dừng vẫn có khoảng 10-20 dòng mua mỗi ngày). Cột `den` của aa_admindb_table_counts.sql cho mốc dừng của mọi bảng.
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_rows_per_day.sql
SELECT DATE(created_at) d, COUNT(*) n_purchase
FROM purchase
WHERE created_at >= '2026-09-20' AND platforms NOT IN ('ios-sandbox','system')
GROUP BY 1
ORDER BY 1
