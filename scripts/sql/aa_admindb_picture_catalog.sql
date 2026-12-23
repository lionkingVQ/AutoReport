-- Artasy (AA) admin DB: danh mục tranh — mỗi tranh một dòng, kèm chủ đề (category), tag, bộ sưu tập, thuộc tính.
-- Không có dữ liệu người dùng. Chạy: python scripts/admin_db_query.py --product AA --db artasy --sql-file scripts/sql/aa_admindb_picture_catalog.sql --out "products/AA/Raw Data/AdminDB/AA_picture_catalog_<YYYYMMDD>.csv"
SELECT p.id AS picture_id,
       p.purchase, p.difficulty, p.feeling, p.aspect_ratio, p.main_color,
       (p.deleted_flg = 1 OR p.deleted_at IS NOT NULL) AS is_deleted,
       p.created_at,
       (SELECT GROUP_CONCAT(c.name ORDER BY c.name SEPARATOR '|') FROM picture_category pc JOIN category c ON c.id = pc.category_id WHERE pc.picture_id = p.id) AS categories,
       (SELECT GROUP_CONCAT(t.name ORDER BY t.name SEPARATOR '|') FROM picture_tag pt JOIN tag t ON t.id = pt.tag_id WHERE pt.picture_id = p.id) AS tags,
       (SELECT GROUP_CONCAT(co.name ORDER BY co.name SEPARATOR '|') FROM picture_collection pcl JOIN collection co ON co.id = pcl.collection_id WHERE pcl.picture_id = p.id) AS collections,
       (SELECT GROUP_CONCAT(ct.name ORDER BY ct.name SEPARATOR '|') FROM picture_custom_tab_item ti JOIN picture_custom_tab ct ON ct.id = ti.tab_id WHERE ti.picture_id = p.id) AS home_tabs,
       (SELECT pt2.title FROM picture_translate pt2 WHERE pt2.picture_id = p.id AND pt2.language_code = 'en' LIMIT 1) AS title_en
FROM picture p
ORDER BY p.id
