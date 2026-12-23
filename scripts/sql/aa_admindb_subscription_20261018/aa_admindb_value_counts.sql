-- Artasy (AA) admin DB: đếm số dòng theo giá trị của vài cột trong bảng user, device, user_picture_action, purchase, survey — các con số mô tả bảng ở data-notes/admin-db.md.
-- Cột chieu = bảng.cột; gia_tri = giá trị (NULL là chưa có); n = số dòng. Riêng favourite_category chỉ chia ba nhóm: trống (NULL hoặc rỗng), mảng rỗng '[]', có chủ đề.
-- Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- DỰNG LẠI ngày 28/10/2026 để tái lập: mỗi nhánh là câu `SELECT <cột>, COUNT(*) ... GROUP BY <cột>` của lần chạy gốc 02/10/2026 (lần gốc chạy từng cột một); gộp bằng UNION ALL để chạy được
-- bằng --sql-file, ép giá trị về chuỗi (CAST ... AS CHAR) để các cột khác kiểu/collation không lỗi khi gộp. Đã chạy thật ngày 28/10/2026 (rc=0).
-- LƯU Ý: số trong KB là của ngày 02/10/2026; DB sau đó được làm mới tới 05/10/2026 17:50 UTC nên chạy lại bây giờ cho số lớn hơn.
-- Dùng cho: data-notes/admin-db.md — membership CONFIRMED 9.315; user có trả lời tuổi 42.730 (cộng các giá trị age_group khác NULL), trong đó dưới 13 = Under 13 + Menos de 13 + Dưới 13 = 10.666;
-- favourite_category có giá trị 155.316 (mảng rỗng 33.185 + có chủ đề); device iOS 108.913 / Android 62.588; user_picture_action started 165.641 / completed 92.135;
-- purchase ios-sandbox 342 / system 66 / ios 2.573 / android 666; survey fail_purchase 1.245 · color_free_mode 1.215 · color_by_number 164 · ai_generated_picture 60.
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_value_counts.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_value_counts_<YYYYMMDD>.csv"
SELECT 'user.membership' AS chieu, CAST(membership AS CHAR) AS gia_tri, COUNT(*) AS n FROM `user` GROUP BY membership
UNION ALL SELECT 'user.age_group', CAST(age_group AS CHAR), COUNT(*) FROM `user` GROUP BY age_group
UNION ALL SELECT 'user.favourite_category',
  CASE WHEN favourite_category IS NULL OR favourite_category = '' THEN '(trong)' WHEN favourite_category = '[]' THEN '[] (mang rong)' ELSE '(co chu de)' END,
  COUNT(*) FROM `user` GROUP BY 2
UNION ALL SELECT 'device.platforms', CAST(platforms AS CHAR), COUNT(*) FROM device GROUP BY platforms
UNION ALL SELECT 'user_picture_action.status', CAST(status AS CHAR), COUNT(*) FROM user_picture_action GROUP BY status
UNION ALL SELECT 'purchase.platforms', CAST(platforms AS CHAR), COUNT(*) FROM purchase GROUP BY platforms
UNION ALL SELECT 'survey.type', CAST(type AS CHAR), COUNT(*) FROM survey GROUP BY type
ORDER BY 1, 3 DESC
