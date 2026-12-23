-- Artasy (AA) admin DB: thông báo "gia hạn" (raw_type 2) và "hết hạn" (13) của Google Play cho gói năm — để nhận ra thuê bao TĂNG TỐC của tài khoản kiểm thử giấy phép:
-- cùng một startTimeMillis nhưng expiryTimeMillis nhích đúng 30 phút mỗi thông báo, cách nhau 30 phút (ngày 28/08/2026). Lấy mốc thời gian từ payload; KHÔNG lấy mã mua. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Bản sao DB dừng ở 05/10/2026 17:50 UTC.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 9 ("Thuê bao thử nghiệm": thông báo Android `yearly_offer` "renewed" mỗi 30 phút ngày 28/08 — loại khỏi mọi phép đếm).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_license_test_webhooks.sql
SELECT platforms, raw_type, product_id, event_time,
       JSON_UNQUOTE(JSON_EXTRACT(payload,'$.decoded.purchaseTokenDetails.startTimeMillis')) st,
       JSON_UNQUOTE(JSON_EXTRACT(payload,'$.decoded.purchaseTokenDetails.expiryTimeMillis')) ex
FROM purchase_webhook_messages
WHERE platforms='android' AND raw_type IN ('2','13') AND product_id LIKE '%year%'
ORDER BY event_time
