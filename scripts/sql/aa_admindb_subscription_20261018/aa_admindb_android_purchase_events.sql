-- Artasy (AA) admin DB: số thông báo MUA MỚI của Google Play theo gói (purchase_webhook_messages, platforms = 'android', raw_type = '4' = SUBSCRIPTION_PURCHASED).
-- Bảng thông báo chỉ có từ 25/08/2026 và bản sao DB dừng ở 05/10/2026 17:50 UTC, nên đây là số giao dịch mua Android trong cửa sổ 25/08-05/10/2026.
-- Chỉ số tổng hợp, không có cột cá nhân. MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo).
-- Dùng cho: insights/subscription-renewal-cancel.md mục 5 ("Android có 46 giao dịch mua trong kỳ này").
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_purchase_events.sql --format csv --out products/AA/scratchpad/subscription-20261018/android_purchases.csv
SELECT product_id, COUNT(*) n FROM purchase_webhook_messages WHERE platforms='android' AND raw_type='4' GROUP BY 1
