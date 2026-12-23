-- Artasy (AA) admin DB: mỗi người mua LẦN ĐẦU một gói iOS (thông báo SUBSCRIBED/INITIAL_BUY, có từ 25/08/2026) một dòng,
-- kèm thời điểm tắt tự gia hạn ĐẦU TIÊN của cùng giao dịch gốc (nếu có). Dùng để tính tỉ lệ tắt trong 1 giờ / 24 giờ / 7 ngày / 30 ngày kể từ lúc mua.
-- Người dùng nối qua bảng purchase (thông báo INITIAL_BUY không mang user_id). Mã người dùng và mã giao dịch gốc được băm MD5; không có cột cá nhân.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo). Bản gốc còn các cột đếm tranh sau lúc mua (24 giờ, 7 ngày) và
-- tuổi tài khoản; không số nào trong KB dùng tới nên đã bỏ cho câu nhẹ hơn. Bản sao DB dừng ở 05/10/2026 17:50 UTC.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 ("Cận trên gián tiếp": gói năm 9/29 và yearly_offer 3/18 tắt trong 30 ngày) và mục 3 (365 người mua lần đầu).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_buyers_autorenew.sql --format csv --out products/AA/scratchpad/subscription-20261018/ios_buyers.csv
-- Xử lý: python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_buyers_autorenew.py --in products/AA/scratchpad/subscription-20261018/ios_buyers.csv
SELECT MD5(w.original_transaction_id) oh, MD5(CAST(p.user_id AS CHAR)) uh, w.product_id, w.event_time buy_time,
 (SELECT MIN(o.event_time) FROM purchase_webhook_messages o WHERE o.original_transaction_id=w.original_transaction_id AND o.raw_type='DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED') off_time
FROM purchase_webhook_messages w JOIN purchase p ON p.transaction_id=w.transaction_id
WHERE w.platforms='ios' AND w.raw_type='SUBSCRIBED/INITIAL_BUY'
