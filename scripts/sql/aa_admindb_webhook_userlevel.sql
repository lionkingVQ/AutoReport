-- Artasy (AA) admin DB: thông báo máy chủ của store (purchase_webhook_messages, có từ 25/08/2026) — gia hạn, tắt tự gia hạn, hết hạn, hoàn tiền.
-- Không lấy payload (có biên nhận). Mã giao dịch gốc được băm. Một câu lệnh, chỉ đọc.
SELECT MD5(CAST(w.user_id AS CHAR)) AS dbid_hash, w.platforms, w.raw_type, w.message_code, w.product_id,
       MD5(CAST(w.original_transaction_id AS CHAR)) AS otx_hash, w.event_time, w.created_at
FROM purchase_webhook_messages w
