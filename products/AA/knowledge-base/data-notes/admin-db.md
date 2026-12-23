# Data notes — Database quản trị của Artasy (AA)

> **Cập nhật:** 28/10/2026 | **Nguồn:** database `artasy` (MySQL, user gọi là DB_DEV_ARTASY), đọc read-only qua `scripts/admin_db_query.py --product AA --db artasy`; mục "Bản sao đứng yên" và độ phủ so với BusMetrics bổ sung 28/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Đọc khi: cần dữ liệu phía máy chủ của app (danh mục tranh, câu trả lời onboarding, lượt tô, mua, quà, cộng đồng, khảo sát) mà GA4 không có hoặc không đủ.

---

## Truy cập

- Khoá ở `config/admin-db-AA-credentials.json` (gitignored, không commit). Tài khoản là `admin` đầy quyền; công cụ chỉ cho chạy SELECT/SHOW/DESCRIBE.
- Dù tên là "DEV", dữ liệu là bản đang chạy lúc ghi (02/10/2026): bảng `user` có 171.192 dòng (14/04/2025–01/10/2026), lượt tô và giao dịch mới nhất ngày 01/10/2026. **Sau đó bản này đứng yên** — xem dòng ngay dưới.
- **Bản sao đứng yên từ 05/10/2026 17:50 UTC** (đã kiểm hai lần, 13/10 và 20/10/2026):
  - Kiểm 13/10/2026 (07:56 UTC): mọi bảng đã thử (`user`, `purchase`, `purchase_log`, `purchase_webhook_messages`, `gems_transaction`, `user_picture_action`, `notification`, `device`) có `MAX(created_at)` trong khoảng 05/10 17:50–18:00 UTC. Bản sao không được làm mới 8 ngày, không phải hết đơn: trước điểm dừng vẫn có khoảng 10–20 dòng mua mỗi ngày. Mốc 17:50 UTC cũng ghi ở đầu `scripts/sql/aa_admindb_orders_by_hour_daily.sql`.
  - Kiểm lại 20/10/2026 (khi dựng bộ dữ liệu hành vi huỷ gia hạn): DB và `purchase_webhook_messages` vẫn dừng ở 05/10 17:50 UTC. Sau 20/10 chưa kiểm lại; muốn biết còn đứng yên không thì chạy `SELECT MAX(created_at) FROM purchase` bằng `scripts/admin_db_query.py`.
  - Cách đọc: mọi cửa sổ "N ngày gần nhất" lấy từ DB kết thúc ở 06/10/2026 01:00 giờ VN. Từ 06/10 trở đi dùng GA4 (`paywall_payment_complete`, `in_app_purchase` trên BigQuery) hoặc báo cáo bán hàng của ASC và Play.
  - Chưa có xác nhận (tính tới 20/10) về việc DB có được thiết kế để làm mới liên tục hay không: câu hỏi này dành cho Leader MKT hoặc Product.
- **Mã dựng các số trong file này** (số dòng bảng ngày 02/10, giá trị cột, bẫy, 63% so với BusMetrics, phân bố đơn theo giờ): `scripts/sql/aa_admindb_subscription_20261018/` (README ghi số nào do file nào sinh ra). Chạy lại 28/10/2026 trên DB: số dòng hiện lớn hơn số ngày 02/10 (user 173.843, purchase 3.713, user_picture_action 271.579) vì bản sao DB được làm mới tới 05/10 17:50 UTC sau lần đếm đó.
- **Có dữ liệu cá nhân** (email, tên, số điện thoại, ngày sinh, mật khẩu đã băm, token thiết bị, biên nhận mua). Chỉ trích số tổng hợp hoặc mã tranh; không trích các cột này ra file.

## Bảng dùng được cho phân tích (số dòng đếm ngày 02/10/2026)

| Nhóm | Bảng | Có gì | Từ – tới |
|---|---|---|---|
| Danh mục tranh | `picture` (1.464), `category` (16), `picture_category`, `tag`, `picture_tag`, `collection` (34), `picture_collection`, `picture_custom_tab` (13 tab Home) + `_item`, `artists` (12) | Mã tranh trùng `image_id` của GA4; mỗi tranh đúng 1 chủ đề; free/premium, độ khó, cảm xúc, tỉ lệ khung | 04/2025 – 09/2026 |
| Người dùng | `user` | Nước; `favourite_category` = chủ đề chọn ở onboarding, dạng mảng mã chủ đề (155.316 user có giá trị, trong đó 33.185 là mảng rỗng); `age_group`, `gender`, `difficulty_level` chỉ có ở luồng onboarding cũ (≈42.700 user); `streak`; `membership` (9.315 tài khoản đã xác nhận email) | 04/2025 – 10/2026 |
| Thiết bị | `device` (171.506) | Nền tảng (iOS 108.913 · Android 62.588), mẫu máy (iPad chiếm đa số), bản app | 04/2025 – 10/2026 |
| Lượt tô | `user_picture_action` (257.776) | Mỗi dòng: user × tranh × `started`/`completed` (165.641 / 92.135) | 28/01/2026 – 01/10/2026 |
| Mua | `purchase` (3.647), `purchase_webhook_messages` (1.227), `purchase_log` (30.013) | SKU, nền tảng, ngày mua/hết hạn, tự gia hạn; thông báo từ store; kết quả xác thực biên nhận | 05/2025 – 10/2026 (webhook từ 25/08/2026) |
| Quà và tiền ảo | `picture_gift` (50.663), `picture_gift_catalog`, `gems_transaction` (427.600), `package_gems` | Chuỗi quà onboarding 8 ngày + quà tuần (danh sách cố định, không theo lựa chọn onboarding); đổi xu → gem, gói gem | 08/2025 – 10/2026 |
| Cộng đồng | `post` (11.883), `post_like`, `comment`, `user_follow`, `post_pin`, `notification` (52.578), `community_post_report` | Bài đăng, thích, bình luận, theo dõi, báo cáo | 02/2026 – 10/2026 |
| Khảo sát và đánh giá | `survey` (2.684: fail_purchase 1.245 · color_free_mode 1.215 · color_by_number 164 · ai 60), `user_feedbacks` (4.869, điểm 1–5 + chữ) | Câu trả lời khảo sát lưu dạng số thứ tự lựa chọn; **nội dung câu hỏi/lựa chọn không có trong DB**. Khảo sát mới nhất 19/08/2026 | 09/2025 – 10/2026 |
| Khác | `mission`, `user_mission_progress` (87.811), `event` (Halloween 2025, Christmas 2025), `color_peek_daily`, `log_gen_picture_by_ai` (691) | | |

## Bẫy khi đọc

- `purchase.platforms` có `ios-sandbox` (342 dòng, mua thử) và `system` (66 dòng, cấp tay). Bỏ cả hai khi đếm đơn thật.
- Lifetime (`artasy_iap_lifetime`, `_sale30`): 22 dòng, trong đó 7 dòng là đơn thật trên store (Android 5, iOS 2, 05–10/2025). Còn lại là sandbox hoặc cấp tay. Từ 05/04/2026 không có đơn Lifetime thật nào.
- `user.age_group`, `gender`, `difficulty_level` có giá trị theo nhiều ngôn ngữ (vd `Under 13` / `Menos de 13` / `Dưới 13`) và hai bộ khoảng tuổi (`13-17` và `13-18`). Phải gộp trước khi đếm. Trong 42.730 user có trả lời tuổi, 10.666 (25,0%) chọn dưới 13.
- `purchase_log.status_code = 400` phần lớn là sandbox (24.869 dòng / 6 user). Riêng Android: 1.120 lỗi 400 / 54 user, so với 618 lượt thành công / 316 user.
- `purchase.purchase_date` và `created_at` lưu **giờ UTC** (đối chiếu `NOW()` = `UTC_TIMESTAMP()` ngày 02/10/2026); đổi sang giờ VN thì cộng 7 giờ.
- `purchase.country` trống ở toàn bộ đơn iOS và Android (chỉ có ở đơn `system`). Muốn tách theo nước thì lấy `user.country` (3.211/3.239 đơn store khớp được user), đây là nước trong hồ sơ user chứ không phải nước tài khoản store.
- `purchase.original_transaction_id` trống ở 2.776/3.239 đơn store (iOS 2.157, Android 619), nên không gộp được gia hạn về đơn gốc; 7 dòng có `purchase_date` = 1970-01-01. Đơn ghi nhận đúng lúc mua = `purchase_date` lệch `created_at` ≤ 60 phút; iOS có 531 dòng ghi muộn hơn 60 phút (khôi phục/đồng bộ trễ).
- Chỉ 28 tranh đang dùng là `free`; phần còn lại là premium. GA4 `image_type = free` gồm cả tranh quà đã mở khoá.
- **Số đơn trong DB chỉ bằng khoảng 63% `Số đơn` của BusMetrics — không trộn hai nguồn.** Đối chiếu 28/10/2026 với file trong repo:
  - Tháng 09/2026: BusMetrics có 586 `Số đơn` (iOS 537, Android 49; cộng mọi thị trường trong `Raw Data/Business Metrics/2026/AA_busMetrics_*_Q3_2026.csv`). DB có 372 đơn store theo ngày VN (iOS 333, Android 39; `purchase` có `platforms` là `ios` hoặc `android`, bỏ `ios-sandbox` và `system`, theo `purchase_date`) = 63,5% (iOS 62,0%, Android 79,6%). Số của DB lấy từ truy vấn ngày 13/10/2026 (`scripts/sql/aa_admindb_orders_daily.sql` và `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_sep_vn.sql`, chưa chạy lại); đối chiếu với BusMetrics bằng `scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_vs_busmetrics.py` (13 số khớp từ file trong repo, 6 số phía DB tháng 09 cần chạy lại câu SQL).
  - Cửa sổ 06/09–05/10/2026 (30 ngày VN): DB 384 đơn (iOS 348, Android 36; `Raw Data/AdminDB/AA_orders_by_hour_daily_20260906_20261005.csv`) so với 609 `Số đơn` ở BusMetrics (iOS 556, Android 53) = 63,1%.
  - Nguyên nhân chưa tách được. Giả thuyết chưa kiểm: BusMetrics tính cả đơn gia hạn (cơ cấu gói T9/2026 ghi 587 `Order number` và 296 `Renew User`, file `Raw Data/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv`) còn `purchase` chỉ ghi một phần; chưa đối chiếu từng đơn.
  - Dùng DB cho phân bố (giờ, gói, nước); tổng số đơn lấy từ `Số đơn` của BusMetrics.

## File đã trích

- `products/AA/Raw Data/AdminDB/AA_picture_catalog_20261002.csv`: 1.464 tranh, mỗi tranh một dòng (chủ đề, tag, bộ sưu tập, tab Home, thuộc tính, tên tiếng Anh). Không có dữ liệu người dùng. Lệnh: `scripts/sql/aa_admindb_picture_catalog.sql`.
- `products/AA/Raw Data/AdminDB/AA_us_orders_by_hour_20261002.csv`: số đơn mua của user US theo giờ VN (24 dòng), 01/03–01/10/2026, bỏ `ios-sandbox` và `system`; tách theo gói (weekly/monthly/yearly), nền tảng và riêng quý 3. Chỉ số tổng hợp, không có cột cá nhân. Lệnh: `scripts/sql/aa_admindb_us_orders_by_hour.sql`.
  - **Kết quả đọc được:** 922 đơn ghi nhận đúng lúc mua; 07:00–12:59 giờ VN chiếm 422 đơn (45,8%), đỉnh 10:00–10:59 có 87 đơn (9,4%); 16:00–19:59 chỉ 28 đơn (3,0%). Riêng quý 3 (từ 01/07) khung 07:00–12:59 vẫn cao nhất (193/412 đơn, 46,8%). Dùng cả 1.291 dòng giao dịch kể cả ghi muộn thì ra 45,1%. Chưa so với giờ chạy ads hay giờ install.
- `products/AA/Raw Data/AdminDB/AA_orders_by_hour_daily_20260906_20261005.csv`: số đơn mua của mọi nước theo ngày × giờ VN (UTC+7), 06/09–05/10/2026 (30 ngày VN trọn, đến đúng lúc DB đứng yên), bỏ `ios-sandbox` và `system`; có thêm hàng trung bình 30 ngày. Chỉ số tổng hợp, không có cột cá nhân. Lệnh: `scripts/sql/aa_admindb_orders_by_hour_daily.sql`.
  - **Kết quả đọc được:** 384 đơn (iOS 348, Android 36), 12,8 đơn mỗi ngày, 0,53 đơn mỗi giờ. 00:00–10:59 giờ VN có 239 đơn (62,2%); 12:00–17:59 chỉ 47 đơn (12,2%). Trung bình theo khối 4 giờ (đơn mỗi giờ mỗi ngày) cho 00–03, 04–07, 08–11, 12–15, 16–19, 20–23: 0,68 · 0,72 · 0,72 · 0,28 · 0,31 · 0,48. Chủ nhật cao nhất (16,6 đơn mỗi ngày), thứ Hai 13,6. Mỗi ô giờ chỉ có 0–4 đơn nên mẫu nhỏ. DB chỉ có khoảng 63% số đơn của BusMetrics cùng kỳ (xem bẫy "Số đơn trong DB" ở trên), nên đọc phân bố theo giờ, không đọc tổng. Khi DB được làm mới thì chạy lại lệnh với cửa sổ mới; luôn ghi múi giờ (DB lưu UTC) và ngày DB dừng.
