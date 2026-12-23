-- Artasy (AA) admin DB: bảng purchase của iOS (kèm ios-sandbox và system để lọc sau), dùng ghép người dùng với giao dịch cũ chưa có thông báo.
-- Đầu ra có ID người dùng và ID giao dịch: chỉ lưu ở thư mục làm việc không theo git. Một câu lệnh, chỉ đọc.
SELECT p.id, p.user_id, p.product_id, p.platforms, p.purchase_date, p.time_expired, p.active, p.transaction_id, p.original_transaction_id, p.product_id_sale, p.country, p.exchange, p.transaction_channel, p.created_at, p.updated_at, p.auto_renew_status, p.pending_product_id, p.pending_change_subtype
FROM purchase p WHERE p.platforms IN ('ios','ios-sandbox','system') ORDER BY p.purchase_date, p.id
