-- Artasy (AA) admin DB: quà tranh (picture_gift, từ 10/08/2026) — loại quà, mốc, tranh, thời điểm nhận/xác nhận. Một câu lệnh, chỉ đọc.
SELECT MD5(CAST(g.user_id AS CHAR)) AS dbid_hash, g.kind, g.milestone, g.picture_id, g.granted_at, g.acked_at, g.bookmarked, g.created_at
FROM picture_gift g
