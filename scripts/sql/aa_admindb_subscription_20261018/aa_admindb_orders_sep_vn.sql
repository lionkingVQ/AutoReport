-- Artasy (AA) admin DB: số dòng mua ở cửa hàng (purchase, platforms = ios / android) trong THÁNG 09/2026 THEO NGÀY VIỆT NAM (UTC+7: purchase_date từ 31/08 17:00 đến 30/09 17:00 UTC), theo nền tảng.
-- late = số dòng ghi vào DB muộn hơn 60 phút so với purchase_date (khôi phục / đồng bộ trễ), vẫn tính vào n. Bỏ ios-sandbox (mua thử) và system (cấp tay).
-- Dùng để so với cột `Số đơn` của Business Metrics cùng tháng. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 13/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Lần chạy gốc ra iOS 333 (late 50) + Android 39 (late 1) = 372 dòng. Bản sao DB lúc đó đã đứng yên
-- (dừng ở 05/10/2026 17:50 UTC) nên chạy lại ra cùng số, trừ khi DB được làm mới.
-- Dùng cho: data-notes/admin-db.md bẫy "Số đơn trong DB chỉ bằng khoảng 63% Số đơn của BusMetrics" (tháng 09: 372 đơn = iOS 333 + Android 39, so với 586 của BusMetrics).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_sep_vn.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_orders_sep_vn_<YYYYMMDD>.csv"
-- Đối chiếu: python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_vs_busmetrics.py --orders-sep "products/AA/Raw Data/AdminDB/AA_orders_sep_vn_<YYYYMMDD>.csv"
SELECT platforms, COUNT(*) n, SUM(TIMESTAMPDIFF(MINUTE, purchase_date, created_at) > 60) late
FROM purchase
WHERE platforms IN ('ios','android')
  AND purchase_date >= '2026-08-31 17:00:00' AND purchase_date < '2026-09-30 17:00:00'
GROUP BY platforms
