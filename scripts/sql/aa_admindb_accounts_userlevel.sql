-- Artasy (AA) admin DB: mọi tài khoản tạo từ 14/05/2026 một dòng — ngày tạo, nước, chủ đề chọn ở onboarding, loại máy, mốc đơn thật đầu tiên (nếu có).
-- Dùng cho đường cong thời gian tới đơn đầu (Kaplan–Meier) trên tài khoản 14/05–31/08 theo dõi 30 ngày. Không có cột dữ liệu cá nhân. Một câu lệnh, chỉ đọc.
-- Đơn đầu chọn như aa_admindb_buyers_userlevel.sql: xếp theo purchase_date, dòng iOS có purchase_date = 1970-01-01 xếp theo created_at
-- (sửa 02/10/2026; bản trước lấy MIN(purchase_date) nên rơi đúng các dòng 1970-01-01). first_purchase_row_at = created_at, khớp mốc GA4.
WITH fp AS (
  SELECT user_id, purchase_date AS first_purchase_at, created_at AS first_purchase_row_at
  FROM (
    SELECT user_id, purchase_date, created_at,
           ROW_NUMBER() OVER (PARTITION BY user_id
                              ORDER BY CASE WHEN purchase_date < '2000-01-01' THEN created_at ELSE purchase_date END, created_at) AS rn
    FROM purchase WHERE platforms IN ('ios', 'android') AND product_id NOT LIKE '%gem%'
  ) x
  WHERE rn = 1
),
dv AS (
  SELECT d.user_id,
         CASE WHEN d.device LIKE 'iPad%' THEN 'ipad' WHEN d.device LIKE 'iPhone%' THEN 'iphone'
              WHEN LOWER(d.platforms) = 'android' THEN 'android' ELSE 'other' END AS device_class,
         d.app_version,
         ROW_NUMBER() OVER (PARTITION BY d.user_id ORDER BY d.created_at) AS dn
  FROM device d
)
SELECT MD5(CAST(u.id AS CHAR)) AS dbid_hash, u.created_at AS account_created_at, u.country AS user_country, u.favourite_category,
       dv.device_class, dv.app_version, fp.first_purchase_at, fp.first_purchase_row_at
FROM user u
LEFT JOIN fp ON fp.user_id = u.id
LEFT JOIN dv ON dv.user_id = u.id AND dv.dn = 1
WHERE u.created_at >= '2026-05-14'
