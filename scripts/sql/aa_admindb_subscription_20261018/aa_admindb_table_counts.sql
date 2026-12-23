-- Artasy (AA) admin DB: với mỗi bảng chính — thời điểm created_at đầu tiên, cuối cùng và SỐ DÒNG chính xác (COUNT(*), không phải ước lượng của --schema).
-- Dùng để dựng lại bảng "số dòng đếm ngày 02/10/2026" của data-notes/admin-db.md và để kiểm bản sao DB có còn ĐỨNG YÊN không: cột den (MAX created_at) của mọi bảng cùng dừng ở
-- 05/10/2026 17:50-18:00 UTC nghĩa là DB chưa được làm mới. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- DỰNG LẠI ngày 28/10/2026 để tái lập: mỗi nhánh là câu `SELECT MIN(created_at), MAX(created_at), COUNT(*) FROM <bảng>` của lần chạy gốc 02/10/2026 (lần gốc chạy từng bảng một);
-- gộp bằng UNION ALL để chạy được bằng --sql-file. Đã chạy thật ngày 28/10/2026 (rc=0): user 173.843, purchase 3.713, user_picture_action 271.579 dòng.
-- LƯU Ý: số trong KB là của ngày 02/10/2026 (DB lúc đó dừng ở 01/10/2026 18:00 UTC). Sau đó DB được làm mới tới 05/10/2026 17:50 UTC nên chạy lại bây giờ cho số LỚN HƠN,
-- và cắt theo created_at < '2026-10-02' cũng không ra đúng số cũ (bản làm mới có thêm dòng ghi muộn).
-- Bảng category (16), collection (34), artists (12), picture_custom_tab (13) và log_gen_picture_by_ai (691) trong KB lấy từ --schema (ước lượng của MySQL); ở đây đếm chính xác.
-- Dùng cho: data-notes/admin-db.md mục "Bảng dùng được cho phân tích" (user 171.192; user_picture_action 257.776; purchase 3.647; purchase_log 30.013; device 171.506;
-- picture_gift 50.663; gems_transaction 427.600; notification 52.578; post 11.883; survey 2.684; user_feedbacks 4.869; purchase_webhook_messages 1.227; user_mission_progress 87.811; picture 1.464).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_table_counts.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_table_counts_<YYYYMMDD>.csv"
SELECT 'user' AS bang, MIN(created_at) AS tu, MAX(created_at) AS den, COUNT(*) AS n FROM `user`
UNION ALL SELECT 'user_picture_action', MIN(created_at), MAX(created_at), COUNT(*) FROM user_picture_action
UNION ALL SELECT 'purchase', MIN(created_at), MAX(created_at), COUNT(*) FROM purchase
UNION ALL SELECT 'purchase_log', MIN(created_at), MAX(created_at), COUNT(*) FROM purchase_log
UNION ALL SELECT 'device', MIN(created_at), MAX(created_at), COUNT(*) FROM device
UNION ALL SELECT 'picture_gift', MIN(created_at), MAX(created_at), COUNT(*) FROM picture_gift
UNION ALL SELECT 'gems_transaction', MIN(created_at), MAX(created_at), COUNT(*) FROM gems_transaction
UNION ALL SELECT 'notification', MIN(created_at), MAX(created_at), COUNT(*) FROM notification
UNION ALL SELECT 'post', MIN(created_at), MAX(created_at), COUNT(*) FROM post
UNION ALL SELECT 'survey', MIN(created_at), MAX(created_at), COUNT(*) FROM survey
UNION ALL SELECT 'user_feedbacks', MIN(created_at), MAX(created_at), COUNT(*) FROM user_feedbacks
UNION ALL SELECT 'picture_progress', MIN(created_at), MAX(created_at), COUNT(*) FROM picture_progress
UNION ALL SELECT 'purchase_webhook_messages', MIN(created_at), MAX(created_at), COUNT(*) FROM purchase_webhook_messages
UNION ALL SELECT 'user_mission_progress', MIN(created_at), MAX(created_at), COUNT(*) FROM user_mission_progress
UNION ALL SELECT 'picture', MIN(created_at), MAX(created_at), COUNT(*) FROM picture
UNION ALL SELECT 'category', MIN(created_at), MAX(created_at), COUNT(*) FROM category
UNION ALL SELECT 'collection', MIN(created_at), MAX(created_at), COUNT(*) FROM collection
UNION ALL SELECT 'artists', MIN(created_at), MAX(created_at), COUNT(*) FROM artists
UNION ALL SELECT 'picture_custom_tab', MIN(created_at), MAX(created_at), COUNT(*) FROM picture_custom_tab
UNION ALL SELECT 'log_gen_picture_by_ai', MIN(created_at), MAX(created_at), COUNT(*) FROM log_gen_picture_by_ai
