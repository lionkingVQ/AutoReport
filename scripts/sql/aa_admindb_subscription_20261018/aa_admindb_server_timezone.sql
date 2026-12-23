-- Artasy (AA) admin DB: múi giờ của máy chủ MySQL — NOW() so với UTC_TIMESTAMP(). Kết quả tz_offset_h = 0 nghĩa là purchase_date và created_at (và mọi cột giờ khác) lưu GIỜ UTC;
-- đổi sang giờ Việt Nam thì cộng 7 giờ. Một dòng kết quả, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 02/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Lần chạy gốc 02/10/2026: NOW() = UTC_TIMESTAMP() (chênh 0 giờ).
-- Dùng cho: data-notes/admin-db.md mục "Bẫy khi đọc" (purchase.purchase_date và created_at lưu giờ UTC).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_server_timezone.sql
SELECT NOW() server_now, UTC_TIMESTAMP() utc_now, TIMESTAMPDIFF(HOUR, UTC_TIMESTAMP(), NOW()) tz_offset_h
