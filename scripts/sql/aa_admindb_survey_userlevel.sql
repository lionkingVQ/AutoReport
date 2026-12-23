-- Artasy (AA) admin DB: khảo sát trong app (survey: fail_purchase, color_free_mode, color_by_number, ai_generated_picture) — câu trả lời dạng JSON mã lựa chọn + chữ tự do.
-- Chữ PHẢI đi qua bộ che (redact) bằng pipe trước khi ghi đĩa. Nội dung câu hỏi KHÔNG có trong DB. Một câu lệnh, chỉ đọc.
SELECT MD5(CAST(s.user_id AS CHAR)) AS dbid_hash, s.type, s.country, s.survey, s.created_at
FROM survey s
