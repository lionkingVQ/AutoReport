-- Artasy (AA) admin DB: số thông báo máy chủ của store (purchase_webhook_messages, có từ 25/08/2026) của các gói NĂM, theo nền tảng × loại thông báo × gói,
-- bỏ thông báo mua mới (SUBSCRIBED...) và loại '4' (Android mua mới) để chỉ còn gia hạn, tắt tự gia hạn, hết hạn, hoàn tiền. Bản sao DB dừng ở 05/10/2026 17:50 UTC.
-- Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc. MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 (3 lần EXPIRED/VOLUNTARY của `yearly_sale50` trên iOS; 43 và 34 lần tắt tự gia hạn của `yearly` và `yearly_offer`).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_webhook_yearly_types.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_webhook_yearly_types_<YYYYMMDD>.csv"
SELECT platforms, raw_type, product_id, COUNT(*) n
FROM purchase_webhook_messages
WHERE product_id LIKE '%year%' AND raw_type NOT LIKE 'SUBSCRIBED%' AND raw_type<>'4'
GROUP BY 1,2,3
ORDER BY 1,2,3
