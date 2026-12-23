-- Artasy (AA) admin DB: mỗi người từng có đơn thật (ios/android, không phải gói gem) một dòng — đơn ĐẦU TIÊN trong toàn lịch sử,
-- số đơn về sau, gói gem đã mua trước đó, thuộc tính tài khoản (ngày tạo, nước, chủ đề chọn ở onboarding, trạng thái tài khoản) và loại máy.
-- Không có cột dữ liệu cá nhân; khoá dbid_hash = MD5(user.id) để nối GA4 (TO_HEX(MD5(user_id))). Một câu lệnh, chỉ đọc.
-- Chạy: python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_buyers_userlevel.sql --format csv --out products/AA/scratchpad/seg-behavior-20261002/pull/db/admindb_buyers_userlevel_AA_20261002.csv
WITH r AS (
  SELECT p.user_id, p.purchase_date, p.created_at, p.product_id, p.platforms, p.country, p.active, p.auto_renew_status, p.original_transaction_id
  FROM purchase p WHERE p.platforms IN ('ios', 'android')
),
ranked AS (  -- 3 dòng iOS có purchase_date = 1970-01-01: xếp theo created_at để không thành "đơn đầu" giả (sửa 02/10/2026, lệch thứ tự ở 3 user)
  SELECT r.*, ROW_NUMBER() OVER (PARTITION BY r.user_id
                                 ORDER BY CASE WHEN r.purchase_date < '2000-01-01' THEN r.created_at ELSE r.purchase_date END, r.created_at) AS rn
  FROM r WHERE r.product_id NOT LIKE '%gem%'
),
gem AS (SELECT user_id, MIN(purchase_date) AS first_gem_at, COUNT(*) AS n_gem FROM r WHERE product_id LIKE '%gem%' GROUP BY user_id),
cnt AS (
  SELECT user_id, COUNT(*) AS n_rows, COUNT(DISTINCT original_transaction_id) AS n_otx, MAX(purchase_date) AS last_purchase_at,
         MAX(active) AS any_active, MIN(auto_renew_status) AS min_auto_renew
  FROM r WHERE product_id NOT LIKE '%gem%' GROUP BY user_id
),
dv AS (
  SELECT d.user_id,
         CASE WHEN d.device LIKE 'iPad%' THEN 'ipad' WHEN d.device LIKE 'iPhone%' THEN 'iphone'
              WHEN LOWER(d.platforms) = 'android' THEN 'android' ELSE 'other' END AS device_class,
         ROW_NUMBER() OVER (PARTITION BY d.user_id ORDER BY d.created_at) AS dn
  FROM device d
)
SELECT MD5(CAST(f.user_id AS CHAR)) AS dbid_hash,
       f.purchase_date AS first_purchase_at, f.created_at AS first_purchase_row_at, f.product_id AS first_product_id,
       f.platforms AS first_platform, f.country AS first_country, f.active AS first_active, f.auto_renew_status AS first_auto_renew_status,
       u.created_at AS account_created_at, u.country AS user_country, u.favourite_category, u.membership,
       g.first_gem_at, g.n_gem, c.n_rows, c.n_otx, c.last_purchase_at, c.any_active, c.min_auto_renew,
       dv.device_class
FROM ranked f
JOIN user u ON u.id = f.user_id
LEFT JOIN gem g ON g.user_id = f.user_id
LEFT JOIN cnt c ON c.user_id = f.user_id
LEFT JOIN dv ON dv.user_id = f.user_id AND dv.dn = 1
WHERE f.rn = 1
