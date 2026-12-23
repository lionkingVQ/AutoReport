# Tính năng được dùng nhiều và tính năng giữ chân user AA — user mới 05/09–26/10/2026, user hoạt động 12/10–01/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-04
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude (chạy trực tiếp từ GA4, không qua phản biện)
**Period so sánh:** không có PoP/YoY (GA4 AA có từ 14/05/2026 và chỉ giữ bảng 60 ngày); so nội bộ giữa user có và không dùng tính năng, lặp lại ở hai tuần 12–18/10 và 19–25/10
**Nguồn dữ liệu:** GA4 `artasy-68fd4.analytics_479360879`, bảng ngày 05/09–02/11/2026, kéo ngày 04/11/2026 qua sổ truy vấn (`aa_ga4_feature_usage_d0_retention`, `aa_ga4_feature_usage_weekly_retention`, `aa_ga4_newuser_screen_time_color_sessions`; SQL ở `scripts/sql/aa_feature_usage_*.sql` và `scripts/sql/aa_newuser_screen_time_color_sessions.sql`). Số theo user (đã băm, gitignore): `products/AA/scratchpad/feature-retention-20261104/pull/ga4/ga4_feature_usage_d0_retention_userlevel_AA_2026-09-05_2026-11-02.csv`, `ga4_feature_usage_weekly_retention_userlevel_AA_2026-10-12_2026-11-01.csv`, `ga4_newuser_screen_time_color_sessions_userlevel_AA_2026-09-05_2026-11-01.csv`. Số lượt theo event: `Raw Data/GA4/adhoc/ga4_event_name_monthly_compare_AA_2026-09-03_2026-10-31.csv`
**Scope:** User mới = `first_open` 05/09–26/10/2026 (32.732 user, iOS + Android, mọi thị trường; Indonesia 18,1%, US 26,1%). Tính năng đo ở ngày cài (D0); Retention D1/D3/D7 = có `session_start` đúng ngày d0+k. User hoạt động trong tuần = có `session_start` trong tuần. "Tô màu thật" = `color_fm_session_end` có `has_action` TRUE/1. Loại lượt `debug_event = 1`.

**Định nghĩa:** *Hệ số* (tỉ số odds) = mức chênh khả năng quay lại giữa user có và không dùng tính năng đã cân bằng các biến nền; 1,00 = không chênh, dấu \* = khoảng tin cậy 95% không chứa 1,00. *(nền)* = cân bằng nền tảng, loại thiết bị, nhóm nước (US / Indonesia / khác), có đi quảng cáo trả phí, tuần cài. *(+ thời gian)* = thêm số phút dùng và số phiên ngày cài (cận dưới thận trọng, vì thời gian một phần là hệ quả của tính năng).

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Tình hình:** Tuần 19–25/10: 57,2% user hoạt động tô màu thật, 52,4% dùng Zoom, 42,2% Hoàn tác, 39,9% mở MyZone. Có thao tác tô thật ở ngày cài: D1 30,9% so 9,7%.
- **Giữ chân độc lập:** Đã cân bằng thời gian dùng, chưa tính năng nào còn tách biệt rõ. Dương cùng chiều ở hai tuần: MyZone tranh đã xong (1,31), Tải tranh về (1,30; mục 3.2). Thư viện, Cộng đồng, Nghệ sĩ âm (0,79–0,85).
- **Thời gian ngày cài:** Do số tranh tô: 1 tranh trung vị 10,9 phút, 4 tranh trở lên 60,6 phút. 68% user tô thật chỉ tô 1 tranh. Phiên có Color Peek dài ×1,27 (cùng user).
- **Cần quyết:** Duyệt hai A/B: gợi ý tranh thứ hai sau tranh đầu; gợi ý Color Peek và nhạc ở phiên tô đầu.
- **Rủi ro lớn nhất:** Toàn bộ là tương quan trong dữ liệu quan sát; chưa có nhân quả.

---

## 1. Executive Summary

### AA — iOS + Android, mọi thị trường

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 68% user có thao tác tô thật chỉ tô 1 tranh ở ngày cài (14.036 / 20.603). Nhóm 2 tranh: 24,2 phút, D1 36,1%; nhóm 4 tranh trở lên: 60,6 phút, D1 57,2% | Likely: số tranh cộng dồn thời gian, không phải độ dài phiên (trung vị phiên 240s ở nhóm 15–30 phút và 228s ở nhóm trên 30 phút, số phiên tô 3,3 → 7,7). Hoàn thành tranh đi cùng tô tiếp: 55,6% tô ≥2 tranh so 15,0%; trình tự trước/sau chưa tách | A/B: lúc user hoàn thành hoặc rời tranh đầu, gợi ý tranh tiếp theo (cùng chủ đề) cho nhánh thử, nhánh đối chứng giữ nguyên | Tỉ lệ ≥2 tranh ngày cài ↑ từ 32%; D1 ↑ |
| P2 | 37,1% user mới (12.129 / 32.732) không có thao tác tô thật ở ngày cài; D1 9,7% so 30,9% | Assumption: user rời trước nét tô đầu. 74,7% mở phiên tô nhưng 62,9% có thao tác; 91,9% thấy paywall ngày cài. Điểm rơi chưa tách: thiếu thứ tự sự kiện trong phiên đầu (`paywall_scr_view.paywall_source` và `color_fm_session_start` theo `event_timestamp`, chưa kéo) | Kéo thứ tự sự kiện của nhóm này, rồi: nếu điểm rơi là paywall chèn trước nét tô đầu → A/B hoãn paywall sau nét đầu; nếu là màn tô trống hoặc tranh khó → đổi tranh gợi ý đầu tiên | Tỉ lệ có thao tác tô thật ↑ từ 62,9%; D1 ↑ |
| P2 | Color Peek: phiên dài ×1,27 (phiên ≥60s, so các phiên của cùng một user); nhạc ×1,06. Chỉ 6,9% user mới dùng mỗi tính năng | Likely: quan hệ hai chiều (phiên dài có nhiều thời gian để bật tính năng). Chưa tách bằng thứ tự thời gian trong phiên | A/B gợi ý Color Peek và nhạc ở phiên tô đầu | Độ dài phiên ↑; tô ≥2 tranh ↑ |
| P2 | MyZone tranh đã xong và Tải tranh về: hệ số quay lại tuần sau 1,31 và 1,30 (hai tuần gộp); dùng bởi 5,7% và 5,2% user hoạt động | Likely: giữ thành phẩm tăng gắn bó; user có ý định cao cũng tự tìm tới hai tính năng này, chưa tách | Thử lối vào MyZone / Tải tranh ngay màn hoàn thành tranh | Quay lại tuần sau ↑; % user tải tranh ↑ từ 5,2% |
| P3 | Thư viện, Cộng đồng (mở tab), Bộ sưu tập nghệ sĩ, Giao diện/cài đặt ở ngày cài: hệ số D1 0,79–0,86 | Likely: user tìm nội dung thay vì tô trong cùng số phút. Thời gian theo từng tab chưa tách được: GA4 gộp ba tab vào một khung màn hình (xem mục 3.3) | Không thêm lối vào các tab này ở ngày cài với mục tiêu kéo retention; đo lại sau hai A/B trên | D1 giữ ≥ 23,0% |

---

## 2. Bảng số tổng

### 2.1 Tính năng được dùng nhiều

User hoạt động = có `session_start` trong tuần (12–18/10: 7.359 user; 19–25/10: 8.517 user, trong đó 50% là user mới trong tuần, 61% iOS). "Số lần dùng" = số event của nhóm tính năng, trung bình trên user có dùng.

| Tính năng | % user hoạt động 19–25/10 | Số lần dùng / user dùng | % user hoạt động 12–18/10 | % user mới dùng ở ngày cài |
|---|---:|---:|---:|---:|
| Tô màu có thao tác thật | 57,2% | 4,9 | 55,0% | 62,9% |
| Zoom | 52,4% | 149,4 | 51,4% | 56,3% |
| Hoàn tác / làm lại (undo, redo) | 42,2% | 52,6 | 41,9% | 44,6% |
| MyZone: mở | 39,9% | 2,4 | 40,3% | 32,0% |
| Nhận quà tranh (picture gift) | 35,6% | 1,2 | 31,8% | 38,2% |
| Thư viện / bộ sưu tập | 32,9% | 7,0 | 30,9% | 31,3% |
| Hoàn thành tranh | 25,9% | 2,4 | 23,9% | 26,2% |
| Giao diện / cài đặt tô màu | 24,3% | 2,4 | 24,0% | 23,8% |
| Cộng đồng: mở tab | 22,4% | 4,4 | 21,0% | 21,4% |
| Bảng màu mới (xem) | 18,8% | 1,7 | 19,6% | 27,0% |
| Bảng màu: thêm / lưu / sửa màu | 14,0% | 6,6 | 13,8% | 18,5% |
| Bộ sưu tập nghệ sĩ | 10,4% | 1,8 | 9,2% | 9,6% |
| Tìm kiếm tranh | 10,3% | 5,4 | 9,8% | 10,1% |
| Color Peek (xem màu mẫu) | 9,1% | 10,8 | 9,2% | 6,9% |
| Nhạc nền (music mood) | 8,4% | 4,8 | 8,8% | 6,9% |
| MyZone: mở tranh đang tô dở | 7,3% | 1,5 | 7,0% | 5,6% |
| Bấm banner Home | 5,9% | 1,5 | 5,4% | 4,2% |
| MyZone: mở tranh đã xong | 5,7% | 1,6 | 5,9% | 4,4% |
| Cộng đồng: tương tác sâu (like/bình luận/đăng/mở bài/tô theo bài) | 5,5% | 8,3 | 5,5% | 3,9% |
| Tải tranh đã tô về | 5,2% | 1,4 | 5,3% | 3,8% |
| Tô lại tranh (restart) | 4,6% | 1,7 | 4,6% | 2,9% |
| Canvas trống | 4,4% | 1,4 | 3,5% | 4,2% |
| Âm thanh môi trường (ambient) | 4,2% | 1,2 | 4,4% | 5,2% |
| Đăng nhập Google/Apple | 3,9% | 1,4 | 3,4% | 4,3% |
| Tô theo số | 1,4% | 13,1 | 1,2% | 1,0% |

### 2.2 Dùng tính năng và giữ chân

D1 / D7 = Retention của user mới 05/09–26/10 (n = 32.732) theo việc dùng tính năng ở ngày cài. Hai cột cuối: user hoạt động trong tuần dùng tính năng → có `session_start` ở tuần sau, hệ số đã cân bằng nền + số ngày hoạt động + phút dùng trong tuần.

| Tính năng dùng ở ngày cài | User mới dùng | D1 có / không | D7 có / không | Hệ số D1 (nền) | Hệ số D1 (+ thời gian) | Hệ số tuần→tuần sau, 12–18/10 | Hệ số tuần→tuần sau, 19–25/10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tô màu có thao tác thật | 20.603 | 30,9% / 9,7% | 5,9% / 1,8% | 3,98\* | 1,45\* | 1,01 | 1,08 |
| Zoom | 18.424 | 30,8% / 13,0% | 6,1% / 2,2% | 2,88\* | 1,06 | 1,06 | 0,84\* |
| Hoàn tác / làm lại (undo, redo) | 14.585 | 33,5% / 14,7% | 6,8% / 2,5% | 2,78\* | 1,02 | 0,94 | 1,06 |
| Nhận quà tranh (picture gift) | 12.507 | 28,3% / 19,8% | 5,8% / 3,5% | 1,59\* | 0,95 | 1,05 | 1,08 |
| MyZone: mở | 10.484 | 29,6% / 19,9% | 6,1% / 3,6% | 1,66\* | 0,91\* | 1,09 | 1,17\* |
| Thư viện / bộ sưu tập | 10.256 | 27,9% / 20,8% | 5,9% / 3,7% | 1,46\* | 0,79\* | 0,96 | 0,86\* |
| Bảng màu mới (xem) | 8.853 | 34,2% / 18,9% | 6,9% / 3,5% | 2,12\* | 0,96 | 0,94 | 0,85\* |
| Hoàn thành tranh | 8.567 | 38,3% / 17,6% | 8,1% / 3,1% | 2,79\* | 1,02 | 1,01 | 1,39\* |
| Giao diện / cài đặt tô màu | 7.804 | 30,9% / 20,6% | 6,7% / 3,7% | 1,68\* | 0,86\* | 0,91 | 0,99 |
| Cộng đồng: mở tab | 7.016 | 28,2% / 21,6% | 6,1% / 3,9% | 1,43\* | 0,85\* | 1,02 | 0,97 |
| Bảng màu: thêm / lưu / sửa màu | 6.062 | 35,7% / 20,1% | 7,1% / 3,8% | 2,12\* | 0,93 | 0,88 | 0,92 |
| Tìm kiếm tranh | 3.309 | 29,3% / 22,3% | 5,9% / 4,2% | 1,47\* | 0,91 | 1,10 | 0,99 |
| Bộ sưu tập nghệ sĩ | 3.156 | 28,9% / 22,4% | 6,7% / 4,1% | 1,45\* | 0,80\* | 0,95 | 0,83 |
| Nhạc nền (music mood) | 2.265 | 41,4% / 21,7% | 8,6% / 4,1% | 2,45\* | 1,16\* | 0,94 | 1,23\* |
| Color Peek (xem màu mẫu) | 2.260 | 37,1% / 22,0% | 9,0% / 4,1% | 2,02\* | 0,92 | 1,17 | 0,97 |
| MyZone: mở tranh đang tô dở | 1.833 | 37,0% / 22,2% | 8,3% / 4,2% | 2,07\* | 1,00 | 1,23 | 1,08 |
| Âm thanh môi trường (ambient) | 1.693 | 28,2% / 22,8% | 6,9% / 4,3% | 1,29\* | 0,82\* | 0,86 | 1,06 |
| MyZone: mở tranh đã xong | 1.436 | 41,7% / 22,2% | 10,2% / 4,1% | 2,47\* | 1,05 | 1,33\* | 1,27\* |
| Đăng nhập Google/Apple | 1.410 | 36,6% / 22,4% | 9,7% / 4,2% | 2,01\* | 0,97 | 1,01 | 1,09 |
| Canvas trống | 1.362 | 25,1% / 22,9% | 5,8% / 4,3% | 1,16\* | 0,95 | 0,86 | 0,79 |
| Bấm banner Home | 1.359 | 34,7% / 22,5% | 6,9% / 4,3% | 1,78\* | 1,01 | 1,05 | 1,04 |
| Cộng đồng: tương tác sâu (like/bình luận/đăng/mở bài/tô theo bài) | 1.280 | 39,0% / 22,4% | 9,7% / 4,2% | 2,18\* | 0,97 | 1,18 | 0,98 |
| Tải tranh đã tô về | 1.238 | 43,4% / 22,2% | 10,3% / 4,2% | 2,55\* | 1,05 | 1,33\* | 1,24 |
| Tô lại tranh (restart) | 941 | 42,0% / 22,5% | 9,9% / 4,2% | 2,41\* | 1,03 | 1,14 | 1,02 |
| Tô theo số | 338 | 40,8% / 22,9% | 8,3% / 4,4% | 2,24\* | 0,97 | n<150 | n<150 |

### 2.3 Thời gian dùng ngày cài và số tranh

| Phút dùng ngày cài (tổng thời gian ghi nhận) | User mới | D1 | D7 |
|---|---:|---:|---:|
| Dưới 1 phút | 3.373 | 10,0% | 1,7% |
| 1–5 phút | 9.856 | 10,7% | 1,9% |
| 5–15 phút | 8.668 | 19,4% | 3,3% |
| 15–30 phút | 5.711 | 32,4% | 5,4% |
| Trên 30 phút | 5.124 | 51,1% | 11,6% |

| Số tranh có thao tác tô ở ngày cài (nhóm tô thật, n = 20.603) | User | % | Phút trung vị | Trung bình phút | D1 | D7 |
|---|---:|---:|---:|---:|---:|---:|
| 1 tranh | 14.036 | 68,1% | 10,9 | 15,7 | 25,4% | 4,5% |
| 2 tranh | 3.841 | 18,6% | 24,2 | 30,5 | 36,1% | 6,6% |
| 3 tranh | 1.417 | 6,9% | 36,6 | 45,0 | 46,6% | 9,0% |
| 4 tranh trở lên | 1.309 | 6,4% | 60,6 | 75,7 | 57,2% | 16,0% |

Tổng thể: D1 23,0%, D3 8,2%, D7 4,4%. Có thao tác tô thật (62,9% user mới): D1 30,9% / D7 5,9%; không có: D1 9,7% / D7 1,8%.

---

## 3. Detail

### 3.1 Nhóm con của hệ số D1 | D7 (ngày cài, đã cân bằng nền + thời gian)

| Tính năng | Tất cả | iOS | Android | Không Indonesia | Bỏ người mua 7 ngày | Chỉ US |
|---|---|---|---|---|---|---|
| Nhạc nền | 1,16\* \| 1,04 | 1,14\* \| 1,08 | 1,17 \| 0,94 | 1,13\* \| 1,03 | 1,16\* \| 1,03 | 1,38\* \| 1,24 |
| MyZone: mở tranh đã xong | 1,05 \| 1,21 | 1,13 \| 1,22 | 0,97 \| 1,19 | 1,06 \| 1,21 | 1,07 \| 1,25\* | 1,28 \| 1,24 |
| Tải tranh đã tô về | 1,05 \| 1,13 | 1,19\* \| 1,08 | 0,88 \| 1,22 | 1,05 \| 1,06 | 1,07 \| 1,18 | 1,36\* \| 1,06 |
| Đăng nhập Google/Apple | 0,97 \| 1,29\* | 1,04 \| 1,53\* | 0,84 \| 0,84 | 0,97 \| 1,33\* | 0,91 \| 1,19 | 1,07 \| 1,32 |
| Hoàn thành tranh | 1,02 \| 1,10 | 1,02 \| 1,05 | 1,00 \| 1,21 | 0,99 \| 1,07 | 1,02 \| 1,10 | 1,11 \| 1,08 |
| MyZone: mở tranh đang tô dở | 1,00 \| 1,08 | 1,06 \| 1,05 | 0,95 \| 1,13 | 1,03 \| 1,05 | 1,01 \| 1,13 | 1,21 \| 1,05 |
| Color Peek | 0,92 \| 1,13 | 0,92 \| 1,09 | 0,90 \| 1,20 | 0,96 \| 1,17 | 0,89\* \| 1,19 | 0,92 \| 0,84 |
| Thư viện / bộ sưu tập | 0,79\* \| 0,95 | 0,80\* \| 0,97 | 0,77\* \| 0,91 | 0,77\* \| 0,98 | 0,78\* \| 0,92 | 0,79\* \| 0,93 |
| Cộng đồng: mở tab | 0,85\* \| 1,01 | 0,89\* \| 1,00 | 0,80\* \| 1,00 | 0,88\* \| 1,02 | 0,84\* \| 1,02 | 0,99 \| 1,03 |
| Bộ sưu tập nghệ sĩ | 0,80\* \| 1,06 | 0,79\* \| 1,13 | 0,80\* \| 0,97 | 0,79\* \| 1,06 | 0,79\* \| 1,00 | 0,89 \| 1,15 |
| Giao diện / cài đặt tô màu | 0,86\* \| 1,00 | 0,86\* \| 1,03 | 0,87\* \| 0,93 | 0,85\* \| 1,00 | 0,85\* \| 0,97 | 0,88 \| 1,04 |

Đã kiểm trong nhóm đã tô thật (n = 20.603) riêng: cùng chiều với bảng trên (Thư viện D1 0,80\*, Cộng đồng mở tab 0,85\*, Nghệ sĩ 0,83\*, Nhạc 1,11\*, Đăng nhập D7 1,31\*); riêng Hoàn thành tranh D1 là 0,91\* trong nhóm này, trong khi toàn cohort là 1,02. Độ rộng tính năng: mỗi nhóm tính năng thêm vào ngày cài, đã cân bằng số phút, cho hệ số D1 0,85 (0,82–0,88), D7 0,96 (0,90–1,04).

### 3.2 Nhóm con của hệ số tuần→tuần sau (hai tuần gộp, cân bằng nền + số ngày hoạt động + phút)

| Tính năng | Hai tuần gộp | iOS | Android | User cũ (≥7 ngày) | User mới trong tuần |
|---|---|---|---|---|---|
| MyZone: mở tranh đã xong | 1,31\* (n=920) | 1,34\* (587) | 1,26 (333) | 1,27 (289) | 1,30\* (424) |
| Tải tranh đã tô về | 1,30\* (830) | 1,30\* (531) | 1,29 (299) | 1,10 (260) | 1,34\* (383) |
| MyZone: mở tranh đang tô dở | 1,16\* (1.135) | 1,26\* (684) | 1,03 (451) | 1,18 (372) | 1,19 (533) |
| Hoàn thành tranh | 1,19\* (3.964) | 1,07 (2.756) | 1,45\* (1.208) | 1,09 (1.007) | 1,06 (2.158) |
| Nhạc nền | 1,09 (1.364) | 1,09 (988) | 1,10 (376) | 1,02 (502) | 1,02 (581) |
| Color Peek | 1,06 (1.447) | 1,07 (1.049) | 1,05 (398) | 1,22 (538) | 0,92 (602) |
| Đăng nhập Google/Apple | 1,05 (578) | 1,03 (387) | 1,07 (191) | n<120 | 1,03 (414) |
| Thư viện / bộ sưu tập | 0,91\* (5.072) | 0,91 (3.447) | 0,91 (1.625) | 1,00 (1.471) | 0,86\* (2.648) |
| Cộng đồng: mở tab | 1,00 (3.448) | 1,08 (2.318) | 0,81\* (1.130) | 1,07 (956) | 0,96 (1.813) |
| Bộ sưu tập nghệ sĩ | 0,88 (1.569) | 0,89 (968) | 0,89 (601) | 0,85 (358) | 0,96 (898) |
| Giao diện / cài đặt tô màu | 0,96 (3.835) | 0,97 (2.709) | 0,93 (1.126) | 1,03 (1.043) | 0,92 (2.013) |

### 3.3 Thời gian ngày cài theo màn hình (31.853 user mới có dữ liệu)

| Màn hình (`firebase_screen`) | % thời gian ghi nhận | % user có thời gian ở màn | Phút trung bình / user ghé |
|---|---:|---:|---:|
| `coloringFreeMode` (màn tô) | 73,3% | 67,4% | 13,2 |
| Khung chung `AudioAwareFlutterViewController`, `UIViewController`, `MainActivity` (chứa Thư viện, MyZone, Cộng đồng, không tách được) | 14,5% | 52,7% (riêng khung iOS Flutter) | 0,9–2,0 |
| `onboardingVer2` + `onboarding` | 7,3% | 63,4% | 1,3 |
| `home` | 1,8% | 38,8% | 0,6 |
| `iap` (màn paywall: user có màn cuối là `iap` có event cuối là `paywall_*`) | 1,0% | 40,4% | 0,3 |
| `search` | 0,8% | 10,7% | 0,9 |
| `splash` | 0,7% | 65,6% | 0,1 |
| `coloringByNumber` | 0,4% | 0,9% | 5,4 |

Tổng thời gian từ event `user_engagement` bằng 71,9% tổng `engagement_time_msec` của mọi event (tương quan theo user 0,86); GA4 gán thời gian cho màn hình tại lúc ghi event, nên phần của màn tô có thể bị tính nhỉnh hơn thực tế.

### 3.4 Độ dài phiên tô trong 7 ngày đầu (121.457 phiên có thao tác, 21.654 user)

| Cờ của phiên | Trung vị có / không (giây) | Dài hơn, mọi phiên (cùng user) | Dài hơn, phiên ≥60s (cùng user) |
|---|---|---:|---:|
| Dùng Color Peek (`active_color_peek`) | 205 / 163 | ×1,74 (1,64–1,84) | ×1,27 (1,22–1,31) |
| Bật nhạc (`music_mood_used`) | 178 / 164 | ×1,41 (1,32–1,51) | ×1,06 (1,02–1,10) |
| Tranh premium (`image_type`) | 187 / 161 | ×1,10 (1,07–1,14) | ×1,02 (1,00–1,04) |
| Tô xong (`is_completed`) | 415 / 125 | không đưa vào mô hình (kết quả của phiên dài) | - |

"Cùng user" = hồi quy trên log độ dài phiên, khử hiệu ứng từng user (115.419 phiên của 15.616 user có ≥2 phiên; ≥60s: 80.972 phiên, 12.867 user), sai số gộp theo user, cân bằng ngày thứ mấy sau cài.

Theo nhóm thời gian ngày cài (nhóm tô thật):

| Nhóm phút | User | Số tranh TB | Số phiên TB | Trung vị giây / phiên | Tranh xong TB | % dùng nhạc | % dùng Color Peek | % chạm tranh premium |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dưới 5 phút | 2.913 | 1,05 | 1,27 | 67 | 0,06 | 3% | 1% | 10% |
| 5–15 phút | 7.075 | 1,22 | 1,97 | 152 | 0,25 | 7% | 6% | 16% |
| 15–30 phút | 5.528 | 1,62 | 3,28 | 240 | 0,73 | 10% | 10% | 25% |
| Trên 30 phút | 5.087 | 2,88 | 7,74 | 228 | 1,77 | 21% | 20% | 44% |

Hoàn thành tranh và số tranh: user hoàn thành ≥1 tranh ở ngày cài (8.549) tô trung bình 2,15 tranh, 55,6% tô ≥2 tranh, D1 38,3%; user chưa hoàn thành tranh nào (12.054) tô 1,23 tranh, 15,0% tô ≥2 tranh, D1 25,6%.

---

## 4. Note

- **Thiết kế:** (a) user mới 05/09–26/10: tính năng ở D0, kết quả sau D0 (D1, D3, D7) nên tính năng đứng trước kết quả; (b) user hoạt động hai tuần liền nhau (12–18/10 → 19–25/10 và 19–25/10 → 26/10–01/11): tính năng trong tuần, kết quả ở tuần sau; (c) phiên tô và thời gian theo màn hình của user mới. Mọi số là **tương quan**; chưa tách nhân quả.
- **Đối chiếu nguồn:** D1 iOS cohort 23/09–17/10 tính lại = 23,91% (n = 9.625), khớp 23,9% (n = 9.626) trong `products/AA/knowledge-base/insights/retention-and-activity.md`. Tổng user mới của cohort: 32.732, trung bình 629 user/ngày.
- **Hai biến nền cần cân bằng:** thời gian dùng ngày cài (D1 từ ~10% dưới 5 phút lên 51,1% trên 30 phút) và có thao tác tô thật. Cột "+ thời gian" của bảng 2.2 có thể kéo hệ số về 1,00 vì thời gian một phần là hệ quả của tính năng; đọc hai cột như cận trên (nền) và cận dưới (+ thời gian).
- **Số phép so sánh:** 24 tính năng × (D1, D7, hai tuần) ≈ 96 phép; ở mức 5% có khoảng 5 dấu \* xuất hiện do ngẫu nhiên. Chỉ coi là tín hiệu khi cùng chiều ở ≥2 góc nhìn: MyZone tranh đã xong, Tải tranh về (tuần, hai cửa sổ; D0 D7 cùng chiều), nhóm Thư viện/Cộng đồng/Nghệ sĩ (D0 D1, iOS và Android; tuần chỉ Thư viện). Nhạc dương ở D0 D1 nhưng tuần 1,09 không có dấu \*; Hoàn thành tranh và Đăng nhập chỉ một góc nhìn.
- **Giới hạn mẫu:** D7 = đúng ngày thứ 7, 1.437 user quay lại; tính năng dưới 1.000 user (Tô theo số 338 user, Canvas trống, Tô lại tranh, Cộng đồng sâu) chỉ là gợi ý; Tô theo số không đủ mẫu để tính hệ số tuần.
- **Chưa tách được (kèm địa chỉ dữ liệu):** thời gian theo từng tab Thư viện / MyZone / Cộng đồng — cột `firebase_screen` trong `ga4_newuser_screen_time_color_sessions_userlevel_AA_2026-09-05_2026-11-01.csv` chỉ có tên khung chung `AudioAwareFlutterViewController` / `UIViewController` / `MainActivity`; thứ tự sự kiện trong phiên đầu (để biết bật Color Peek/nhạc trước hay sau lúc phiên đã dài) — cần `event_timestamp` theo từng event trong GA4, chưa kéo.
- **Dữ liệu hết hạn:** GA4 AA xoá bảng ngày sau 60 ngày; các bảng ngày 05/09–03/11 dùng ở đây không kéo lại được sau khoảng 05/11/2026. File theo user và mã phân tích ở `products/AA/scratchpad/feature-retention-20261104/` (không theo git, máy dựng).
- **Khai báo truy vấn:** ba mục mới trong `config/bq_query_registry.json` (tổng ≈ 42,2 GiB quét, ≈ 0,26 USD): `aa_ga4_feature_usage_d0_retention` (19,25 GiB), `aa_ga4_feature_usage_weekly_retention` (6,15 GiB), `aa_ga4_newuser_screen_time_color_sessions` (16,77 GiB).
