-- Artasy (AA) admin DB: lượt tô ở máy chủ (user_picture_action) từ 16/07/2026 — vùng log đã ghi lại sau lỗ 24/04–14/07.
-- Mỗi dòng = user × tranh × trạng thái (started/completed) × thời điểm. Không có cột dữ liệu cá nhân. Một câu lệnh, chỉ đọc.
SELECT MD5(CAST(a.user_id AS CHAR)) AS dbid_hash, a.picture_id, a.status, a.created_at
FROM user_picture_action a
WHERE a.created_at >= '2026-07-16'
