-- Artasy (AA) admin DB: đánh giá trong app (user_feedbacks) — điểm 1–5 + chữ. Chữ PHẢI đi qua bộ che (redact) bằng pipe trước khi ghi đĩa. Một câu lệnh, chỉ đọc.
SELECT MD5(CAST(f.user_id AS CHAR)) AS dbid_hash, f.rating, f.feedback, f.created_at
FROM user_feedbacks f
