-- Artasy (AA) admin DB: số dòng mua ở cửa hàng (purchase, platforms = ios / android) trong 06/08-04/10/2026 (ngày UTC, cùng cửa sổ với bảng GA4 còn lại lúc phân tích),
-- theo nền tảng: rows_in_win = số dòng; first_ever_in_win = số dòng là lần mua ĐẦU TIÊN của user trong toàn lịch sử (ios + android); users_in_win = số user khác nhau;
-- recorded_on_time = số dòng ghi vào DB không muộn hơn 60 phút so với purchase_date. Bảng purchase KHÔNG có cột nguồn paywall nên chỉ cho tổng, dùng để đối chiếu với số lượt
-- paywall_payment_complete của GA4. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 05/10/2026 (bản gốc không còn trong repo); đã thay `p.*` trong truy vấn con bằng bốn cột cần dùng, kết quả không đổi.
-- LƯU Ý: lần chạy gốc (05/10/2026 03:02 UTC, DB lúc đó có dữ liệu tới 04/10 14:53 UTC) ra iOS 627 + Android 71 = 698 dòng, 552 lần mua đầu (iOS 486 + Android 66).
-- DB sau đó được làm mới tới 05/10/2026 17:50 UTC và có thêm các dòng ghi muộn, nên chạy lại bây giờ không còn ra đúng 627/71.
-- Chạy thật ngày 28/10/2026: iOS 636 (lần mua đầu 490) + Android 71 (66) = 707 dòng, 556 lần mua đầu.
-- Dùng cho: insights/paywall-conversion.md ("698 dòng mua ở cửa hàng trong 06/08-04/10/2026 (iOS 627, Android 71; 552 là lần mua đầu của user) so với 610 lượt paywall_payment_complete").
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_purchase_rows_in_window.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_purchase_rows_in_window_<YYYYMMDD>.csv"
SELECT t.platforms, COUNT(*) rows_in_win, SUM(t.is_first) first_ever_in_win, COUNT(DISTINCT t.user_id) users_in_win,
       SUM(t.created_at <= DATE_ADD(t.purchase_date, INTERVAL 60 MINUTE)) recorded_on_time
FROM (SELECT p.user_id, p.platforms, p.purchase_date, p.created_at,
             (p.purchase_date = (SELECT MIN(q.purchase_date) FROM purchase q WHERE q.user_id=p.user_id AND q.platforms IN ('ios','android'))) is_first
      FROM purchase p
      WHERE p.platforms IN ('ios','android') AND p.purchase_date >= '2026-08-06' AND p.purchase_date < '2026-10-05') t
GROUP BY t.platforms
