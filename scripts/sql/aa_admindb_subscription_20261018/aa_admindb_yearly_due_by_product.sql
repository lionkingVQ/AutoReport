-- Artasy (AA) admin DB: các dòng mua GÓI NĂM đã quá một năm (mua trước 05/10/2025) theo nền tảng × gói, và bao nhiêu dòng có thêm một dòng mua gói năm của cùng người
-- cách 330-420 ngày (dấu hiệu gia hạn trong bảng purchase). Phần lớn dòng Android `artasy_sub_trial_yearly` tháng 06/2025 là thuê bao thử tăng tốc (hết hạn trong ngày mua)
-- nên cột renewed_row của chúng không phải gia hạn thật; câu aa_admindb_yearly_due_users.sql loại các dòng đó. Chỉ số tổng hợp, không có cột cá nhân. Một câu lệnh, chỉ đọc.
-- MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc không còn trong repo), giữ nguyên câu lệnh. Mốc "mua trước 05/10/2025" là của bản gốc; đổi mốc nếu chạy lại ở ngày khác.
-- Dùng cho: insights/subscription-renewal-cancel.md mục 2 (cấu thành 14 người iOS: 8 người gói dùng thử `trial_yearly`, 2 người `yearly_sale50`).
-- Chạy (cần mạng nội bộ/VPN): python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_subscription_20261018/aa_admindb_yearly_due_by_product.sql --format csv --out "products/AA/Raw Data/AdminDB/AA_yearly_due_by_product_<YYYYMMDD>.csv"
SELECT p1.platforms, p1.product_id, COUNT(*) due,
       SUM(EXISTS(SELECT 1 FROM purchase p2
                  WHERE p2.user_id=p1.user_id AND p2.platforms=p1.platforms AND p2.product_id LIKE '%year%' AND p2.id<>p1.id
                    AND p2.purchase_date BETWEEN TIMESTAMPADD(DAY,330,p1.purchase_date) AND TIMESTAMPADD(DAY,420,p1.purchase_date))) renewed_row
FROM purchase p1
WHERE p1.platforms IN ('ios','android') AND p1.product_id LIKE '%year%' AND p1.purchase_date < '2025-10-05'
GROUP BY 1,2
ORDER BY 1,2
