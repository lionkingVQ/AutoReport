-- Artasy (AA) admin DB: mỗi lần iOS TẮT TỰ GIA HẠN (thông báo DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED, có từ 25/08/2026),
-- kèm vị trí trong chu kỳ trả phí (purchaseDate, expiresDate, originalPurchaseDate của lần trả gần nhất, đọc từ payload — không lấy biên nhận)
-- và số tranh người đó đã BẮT ĐẦU tô (user_picture_action, status = 'started') trong 24 giờ / 7 ngày / trọn kỳ trả phí / từ trước tới giờ, tính tới lúc tắt.
-- Mã người dùng và mã giao dịch gốc được băm MD5; không có cột dữ liệu cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), chỉ làm sạch ghi chú. Bản sao DB dừng ở 05/10/2026 17:50 UTC.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 3 (nguồn 2: phân bố thời điểm tắt) và mục 4 ("Mô tả theo ghi chú 19/10, không có đối chứng").
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_autorenew_off_usage.sql --format csv --out products/AA/scratchpad/subscription-20261018/ios_off.csv
-- Xử lý: python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_autorenew_off_usage.py --in products/AA/scratchpad/subscription-20261018/ios_off.csv
SELECT MD5(CAST(w.user_id AS CHAR)) uh, MD5(w.original_transaction_id) oh, w.product_id, w.event_time,
 CAST(JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.purchaseDate')) AS UNSIGNED) pd_ms,
 CAST(JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.expiresDate')) AS UNSIGNED) exp_ms,
 CAST(JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.originalPurchaseDate')) AS UNSIGNED) opd_ms,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.transactionReason')) treason,
 JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.storefront')) store,
 u.country ucountry, u.created_at ucreated,
 (SELECT MAX(a.created_at) FROM user_picture_action a WHERE a.user_id=w.user_id AND a.created_at<=w.event_time) last_act,
 (SELECT COUNT(*) FROM user_picture_action a WHERE a.user_id=w.user_id AND a.status='started' AND a.created_at<=w.event_time AND a.created_at>TIMESTAMPADD(SECOND, CAST(JSON_UNQUOTE(JSON_EXTRACT(w.payload,'$.decoded.data.signedTransactionInfo.purchaseDate')) AS UNSIGNED)/1000, '1970-01-01')) started_in_period,
 (SELECT COUNT(*) FROM user_picture_action a WHERE a.user_id=w.user_id AND a.status='started' AND a.created_at<=w.event_time AND a.created_at>TIMESTAMPADD(HOUR,-24,w.event_time)) started_24h_before,
 (SELECT COUNT(*) FROM user_picture_action a WHERE a.user_id=w.user_id AND a.status='started' AND a.created_at<=w.event_time AND a.created_at>TIMESTAMPADD(DAY,-7,w.event_time)) started_7d_before,
 (SELECT COUNT(*) FROM user_picture_action a WHERE a.user_id=w.user_id AND a.status='started' AND a.created_at<=w.event_time) started_ever
FROM purchase_webhook_messages w LEFT JOIN `user` u ON u.id=w.user_id
WHERE w.platforms='ios' AND w.raw_type='DID_CHANGE_RENEWAL_STATUS/AUTO_RENEW_DISABLED'
