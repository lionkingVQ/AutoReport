-- Artasy (AA) admin DB: mọi dòng mua GÓI THUÊ BAO (product_id có 'sub') của iOS và Android trong bảng purchase — mã người dùng băm MD5, nền tảng, gói, ngày mua (UTC).
-- Dùng để đo tỉ lệ người mua gói tháng lần đầu trên iOS có thêm dòng mua gói tháng sau đó (cách DB ghi nhận gia hạn). KB ghi DB ghi gia hạn iOS KHÔNG đủ
-- (giả thuyết chưa kiểm: gia hạn chỉ đồng bộ khi người dùng mở app) nên kết quả chỉ là CẬN DƯỚI so với số của App Store Connect.
-- Không lấy biên nhận, mã giao dịch, mã người dùng thật. Bao gồm cả dòng có purchase_date = 1970-01-01 (script lọc bằng ngày). Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 05/10/2026 (bản gốc không còn trong repo; bản gốc xuất user_id thật và vài cột không dùng, đã đổi sang mã băm và bỏ cột thừa).
-- Dùng cho: insights/subscription-renewal-cancel.md mục 9 ("DB admin purchase ghi gia hạn iOS không đủ": lứa ~25% so với 43% của ASC; theo lứa tháng 26/32/34/25%, n = 58/41/118/102).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_sub_rows.sql --format csv --out products/AA/scratchpad/subscription-20261018/purchase_sub_rows.csv
-- Xử lý: python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_monthly_cohort_renewal.py --in products/AA/scratchpad/subscription-20261018/purchase_sub_rows.csv
SELECT MD5(CAST(user_id AS CHAR)) AS dbid_hash, platforms, product_id, purchase_date
FROM purchase
WHERE platforms IN ('ios', 'android') AND product_id LIKE '%sub%'
ORDER BY user_id, purchase_date
