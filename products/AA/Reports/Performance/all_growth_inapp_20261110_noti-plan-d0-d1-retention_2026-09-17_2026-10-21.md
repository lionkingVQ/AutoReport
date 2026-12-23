# Plan noti mass tăng Retention D1, giảm churn D0 — AA (Artasy), dựa trên hành vi user mới cài 17/09–20/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude. Bốn góc phân tích chạy song song từ dữ liệu có sẵn, rồi ba lượt kiểm độc lập: tính lại số, soi nhân quả, soi khả thi và brand. Không qua The Evil.
**Period so sánh:** không có PoP/YoY (GA4 AA chỉ có từ 14/05/2026); so nội bộ giữa các nhóm user mới trong cùng cohort
**Nguồn dữ liệu:** GA4 `artasy-68fd4.analytics_479360879`, dùng các file đã trích sẵn, không chạy truy vấn mới:
- [F1] `products/AA/Raw Data/GA4/adhoc/ga4_all_markets_newuser_timeonsite_churnpoint_AA_2026-09-17_2026-10-21.csv` (theo user, 23.160 user mới)
- [F2] `products/AA/Raw Data/GA4/adhoc/ga4_all_markets_newuser_d0_funnel_retention_AA_2026-09-17_2026-10-21.csv` (theo user, cùng uid với [F1])
- [F3] `products/AA/Raw Data/GA4/adhoc/ga4_newuser_noti_permission_daily_AA_2026-10-01_2026-10-31.csv` (SQL `scripts/sql/aa_newuser_noti_permission_daily.sql`)
- [F4] `products/AA/Raw Data/GA4/adhoc/ga4_notification_daily_AA_2026-05-14_2026-10-01.csv` (SQL `scripts/sql/aa_notification_daily.sql`)
- [F5] `products/AA/Raw Data/GA4/adhoc/ga4_hourly_device_AA_2026-05-14_2026-09-30.csv` (SQL `scripts/sql/aa_hourly_device.sql`)
- [F6] `products/AA/scratchpad/feature-retention-20261104/pull/ga4/ga4_feature_usage_d0_retention_userlevel_AA_2026-09-05_2026-11-02.csv` (SQL `scripts/sql/aa_feature_usage_d0_retention.sql`)
- [F7] `products/AA/Raw Data/GA4/adhoc/ga4_all_markets_newuser_ads_d0_AA_2026-09-25_2026-10-21.csv`
- [F8] `products/AA/Reports/Social/all/2026/Artasy_notification_logic_master_2026-09.xlsx` (bản đồ noti N1–N14 và chữ nhắc 13 ngôn ngữ)
- [F9] Review store: `products/AA/Raw Data/Reviews/asc_reviews_AA_*.csv`, `products/AA/Raw Data/UA/ASO/Reviews/play_reviews_*.csv` (333 review)
- KB: `products/AA/knowledge-base/product/noti-system.md`, `products/AA/knowledge-base/brand/brand-voice.md`, `products/AA/knowledge-base/insights/retention-and-activity.md`

**Scope:** User mới (`first_open`) cài 17/09–20/10/2026, mọi thị trường, iOS + Android, n=22.399. Cohort 21/10 bị loại vì chưa đủ dữ liệu D1. Riêng quyền thông báo dùng cohort 01–30/10/2026, không có VN/ID (n=14.081). Plan là noti **mass**: mọi user mới nhận cùng một nội dung, chưa chia segment.

**Định nghĩa:**
- **Retention D1 (D1)** = cột `a1` ([F1]/[F2]) hoặc `r1` ([F3]): user có `session_start` vào ngày d0+1 **theo lịch GA4 UTC+7 (giờ VN)**, không theo giờ địa phương của user. Đã kiểm: `d0` trùng ngày UTC+7 của `fo_ts` ở 100% dòng. iOS cài 23/09–17/10 ra D1 23,9% (n=9.628), khớp số đã ghi trong KB.
- **Churn D0** = 1 − D1.
- Không có SQL nguồn của [F1], [F2], [F7] trong `scripts/sql/`. Nghĩa của `a1` đã kiểm bằng cách khớp số KB. Nghĩa của `sess_completed` và `color_d1` mới suy từ tên cột.

---

## 0. Chốt (TL;DR — đọc 30 giây)

- **Tình hình:** D1 = **23,2%**, tức 76,8% user mới không quay lại hôm sau (5.197/22.399) [F1]. Không quay lại D1 gần như là mất hẳn: 90,4% nhóm này cũng vắng cả D2 lẫn D3. User churn rời rất sớm: trung vị 7,5 phút tính từ lúc mở app, 76,8% đã rời trước phút 30, 84,7% chỉ có đúng một phiên.
- **Rời ở đâu:** 42,9% rời trong màn tô (đang tô dở hoặc vừa kết thúc phiên tô), 30,5% ở Home/duyệt tranh, 12,6% ở paywall, 6,5% ở splash/onboarding [F1]. Paywall không phải điểm mất chính.
- **Noti chạm được ít người:** chỉ **30,9%** user mới có event cho phép thông báo ngay trong ngày cài (iOS 26,6%, Android 43,0%) [F3]. Trên Android, 50,2% người churn đã gỡ app ngay trong D0 [F1]. Mỗi tháng (ngoài VN/ID), trong 11.037 user không quay lại D1 chỉ khoảng 3.302 người nhận được push. Đây là cận dưới của tầm với, vì định nghĩa chỉ đếm người cho phép trong ngày cài.
- **Định cỡ tác động:** nếu kéo về được 1,1–3% số người cho phép mà không quay lại, D1 toàn bộ chỉ tăng **+0,3 đến +0,7 điểm** (nền 21,6%). Đây là kịch bản định cỡ, không phải dự báo. Nhắc 24h đang chạy chưa đo được lift (ghi chú phiên 02/10/2026, chưa kiểm lại).
- **Quyết định đề xuất:**
  1. **Làm ngay, không cần dev (Giai đoạn 0):**
     - Viết lại chữ của bộ nhắc 1/3/7 ngày, vì đang trái brand voice.
     - **Cập nhật 10/11/2026 theo quyết định của Leader MKT:** gửi broadcast **mass cho mọi user, không A/B, không segment**: mỗi ngày 1 tin lúc 19:00 giờ máy người nhận, 7 nội dung xoay theo thứ trong tuần. Bộ copy 13 ngôn ngữ ở `products/AA/Reports/Social/all/2026/all_social_inapp_20261110_noti-copy-mass-d0-d1_2026-11.md`.
  2. **Cần dev (Giai đoạn 1):**
     - App tự lên lịch nhắc theo mốc tính từ lúc cài: +2h kể từ lúc rời app ở D0, và một mốc trong cửa sổ D1.
     - Chạm vào thì mở thẳng tranh đang tô dở.
     - Đây là cách có cơ chế hợp lý nhất cho D0/D1, nhưng **chưa có bằng chứng tác động**, và dùng chung trần tiếp cận với broadcast.
  3. **Song song:** đổi thời điểm xin quyền thông báo. Đây là biến số chặn trần tác động của mọi loại noti.
- **Noti KHÔNG giải quyết được (chuyển Growth/Monet):**
  - Nhóm rời ngay lúc gặp paywall onboarding, trước khi vào tô: D1 8,0%, Android gỡ app 61%.
  - Nhóm bỏ ở splash/onboarding: gần như chưa được hỏi quyền.
  - Khoảng cách D1 giữa điện thoại và tablet.
  - User gỡ app trong vài phút đầu.
- **Rủi ro lớn nhất:** mọi quan hệ giữa hành vi D0 và D1 trong báo cáo là tương quan. Test 8 tuần chỉ phát hiện được tác động từ khoảng 2,7 điểm trở lên trong nhóm cho phép.

---

## 1. Bức tranh D0/D1

### 1.1 D1 hiện tại

Nguồn: [F1], cột `a1`, cohort 17/09–20/10.

| Nhóm | n | D1 | Churn D0 |
|---|---:|---:|---:|
| **Tổng** | 22.399 | **23,2%** | 76,8% |
| iOS – tablet | 9.684 | 26,3% | 73,7% |
| Android – tablet | 3.392 | 26,2% | 73,8% |
| Android – mobile | 5.974 | 19,7% | 80,3% |
| iOS – mobile | 3.349 | **17,4%** | 82,6% |
| US | 5.463 | 21,0% (iOS 22,1% · Android 12,7%, n=644) | 79,0% |
| ID | 5.044 | 22,7% | 77,3% |
| VN | 981 | 18,3% | 81,7% |
| Nước khác gộp | 10.911 | 25,0% | 75,0% |

- **Tablet giữ tốt hơn điện thoại 7–9 điểm.** Chênh lệch này vẫn còn khi tách theo nước.
- **VN iOS-mobile nghi lẫn máy thử nội bộ.** Nhóm này (n=412) có 55,1% user dùng dưới 30 giây và D1 chỉ 8,0%. Có 253 user dưới 30 giây mang nguồn `(direct)` và dồn vào vài ngày (14/10: 45 user, 04/10: 31 user). Chưa có danh sách máy test để loại.
- **Không quay lại D1 gần như là mất hẳn.** 69,2% không quay lại cả D1, D2 lẫn D3 (n=21.072, cohort ≤18/10). Trong nhóm `a1=False`, chỉ 11,5% quay lại vào D2, D3 hoặc D7 (1.655/14.445, cohort ≤14/10) [F1][F2].

### 1.2 User rời KHI NÀO

Khoảng cách từ `first_open` tới event cuối trong D0 (`last_ts − fo_ts`) [F1]:

| Rời trước mốc | Người không quay lại (n=16.770) | Người quay lại D1 (n=5.117) |
|---|---:|---:|
| Trung vị | **7,5 phút** | 38,5 phút |
| 1 phút | 9,6% | 2,9% |
| 5 phút | **40,8%** | 13,4% |
| 30 phút | **76,8%** | 45,2% |
| 2 giờ | 87,6% | 65,9% |
| 6 giờ | 93,6% | 80,5% |

- **Thời gian dùng D0** (`eng_d0`), trung vị: người không quay lại 5,5 phút, người quay lại 19,4 phút.
- **Số phiên D0:** 84,7% người không quay lại chỉ có 1 phiên (n=17.099); ở người quay lại là 62,8%.
- **D1 theo số phiên D0:**
  - 1 phiên 18,4% (n=17.742)
  - 2 phiên 36,8% (n=3.156)
  - 3 phiên 50,9% (n=909)
  - từ 4 phiên 66,4% (n=428)
  - Chỉ tính cohort từ 08/10 (giai đoạn `ga_session_id` đáng tin): 1 phiên 16,7%, 2 phiên 35,8%.
- **Gỡ app trên Android:** trung vị thời điểm gỡ là 6,5 phút tính từ `first_open` [F1].

**Hệ quả cho noti:** người churn rời ngay trong phiên đầu, nên noti không chen được vào lúc họ đang dùng. Cơ hội nằm **ở lúc họ đã rời app**: kéo họ mở phiên thứ 2 trong D0, hoặc mở lại trong cửa sổ D1. Liên hệ giữa số phiên và D1 là tương quan, vì người vốn thích app thì vừa dùng nhiều phiên vừa quay lại. Chưa biết phiên thứ 2 do noti kéo về có giữ được D1 như phiên thứ 2 tự nhiên hay không.

### 1.3 User rời Ở ĐÂU

**(a) Event chủ động cuối cùng trong D0** [F1]

| Điểm dừng cuối | % người không quay lại (n=17.202) | % người quay lại (n=5.197) | D1 của nhóm dừng ở đây | Android gỡ app D0 |
|---|---:|---:|---:|---:|
| Trong màn tô (gộp hai dòng dưới) | **42,9%** | 56,0% | — | — |
| — đang tô dở | 21,4% | 15,9% | 18,3% | 32,8% |
| — vừa kết thúc phiên tô | 21,5% | 40,1% | 36,1% | 33,0% |
| Home / duyệt tranh | **30,5%** | 28,1% | 21,8% | 43,8% |
| Paywall | 12,6% | 6,4% | 13,3% | 53,3% |
| Splash / onboarding | 6,5% | 3,7% | 14,6% | 37,5% |
| Hộp xin quyền noti | 1,0% | 0,4% | 11,7% | 52,1% (n=48, n nhỏ) |

Hai lưu ý khi đọc bảng (a):
- **Không so riêng "đang tô dở" với "vừa kết thúc phiên tô" giữa iOS và Android.** Ở người churn iOS, 31–33% là đang tô dở; Android thì ngược lại. Nhiều khả năng `color_fm_session_end` ít được ghi trên iOS khi app xuống nền. Gộp hai nhóm thì đồng đều hơn: 37–47% ở mọi ô nền tảng × thiết bị.
- **Paywall không phải điểm mất chính.** Trong người churn đã thấy paywall (n=15.508), chỉ 14,0% rời app ngay tại paywall.

**(b) Bước xa nhất đạt được trong D0** ([F2] nối [F1], n=22.399; mỗi user thuộc đúng một bậc)

| Bước xa nhất D0 | % user | % người không quay lại | D1 (KTC 95%) | Trung vị phút tới event cuối (người không quay lại) | Android gỡ D0 |
|---|---:|---:|---:|---:|---:|
| (1a) Chỉ tới splash | 4,3% | 4,8% | 14,4% | 0,2 | 24,9% |
| (1b) Bỏ giữa onboarding | 4,4% | 5,1% | 11,2% | 0,5 | 44,5% |
| (2) Xong onboarding, thấy paywall, chưa vào tô | 17,3% | 21,0% | **8,0%** (7,1–8,8) | 2,0 | **61,3%** |
| (3a) Vào màn tô, chưa thao tác | 11,4% | 13,4% | 9,6% | 4,1 | 48,8% |
| (3b) Tô thử, chưa xong tranh | 37,2% | **35,9%** | 25,9% (25,0–26,8) | 11,0 | 37,8% |
| (4) Tô xong ≥1 tranh | 25,1% | 19,8% | 39,5% (38,2–40,8) | 33,5 | 22,0% |

- **Nhóm (2)** có n=3.873. 56 user xong onboarding nhưng không thấy paywall và chưa vào tô đã được tách ra khỏi dòng này.
- **Nhóm cắt ngang (6) "dùng tốt ở D0":** tô xong ≥1 tranh hoặc dùng ≥15 phút. n=8.400, D1 39,2%, chiếm 29,7% người không quay lại. Nhóm này chồng lên (3b) và (4).

Điểm đáng chú ý của bảng (b):
- **D1 tăng đều theo số phút tô:** 0 phút 9,6%, 30–60 phút 53,9% [F2]. Không có ngưỡng nhảy vọt.
- **Trong cùng mức phút tô, D1 của user đã xong tranh (`sess_completed`) không cao hơn.** Ở mức thấp hai nhóm bằng nhau (1–5 phút: 17,9% và 18,0%). Ở 10–15 phút, nhóm đã xong thấp hơn: 28,6% (n=846) so với 35,5% (n=850) của nhóm chưa xong.
- **Ba lý do chưa dùng được kết luận trên:** đây là tương quan; nghĩa cột `sess_completed` chưa có SQL xác nhận; hai nhóm lệch cơ cấu iOS (56% so với 63%). Vì vậy "noti nên nhắm tô thêm một phiên, không nhắm hoàn thành tranh" mới là giả thuyết.

### 1.4 Trần tiếp cận của noti

| Lớp chặn | Giá trị | Mẫu số / nguồn |
|---|---:|---|
| Được hỏi quyền thông báo | 90,9% | n=14.081, ngoài VN/ID, 01–30/10 [F3] |
| Có event cho phép trong ngày cài / user mới | **30,9%** (4.344) | [F3] |
| — iOS tablet / iOS mobile | 26,5% / 27,1% | n=7.812 / 2.638 |
| — Android mobile / Android tablet | 44,7% / 41,0% | n=1.948 / 1.683 |
| User không xong onboarding được hỏi quyền | Android ≈0,2%, iOS ≈8–9% | [F6], cohort 05/09–26/10. Ngoài VN/ID: 1/596 và 76/852; mọi nước: 2/1.371 và 101/1.298 |
| Android gỡ app trong D0 | 39,1% | n=9.366, mọi thị trường [F1] |
| Người không quay lại (Android) đã gỡ app trong D0 | 50,2% | n=7.301 [F1] |
| Gỡ app iOS | không đo được | GA4 iOS không có `app_remove` |
| User mới Android nhận **push FCM** trong D0 | 0,4% (51/12.738) | [F6] |

- **Hộp xin quyền hiện ở cuối onboarding**, ngay lúc user vừa đóng paywall onboarding: 96–97% user xong onboarding có `noti_permission` trong D0 [F6].
- **Tầm với ước tính:** trong 11.037 user không quay lại D1 mỗi tháng (ngoài VN/ID), 3.302 người (29,9%) có event cho phép, khoảng 110 user/ngày.
- **Đây là cận dưới.** Định nghĩa chỉ đếm câu trả lời trong ngày d0 GA4, nên bỏ sót Android dưới 13 (bật thông báo mặc định, không có hộp hỏi) và user cho phép muộn hơn mốc 24:00 giờ VN. Ngược lại, con số này chưa trừ máy Android đã gỡ app.

### 1.5 Giờ hoạt động và cửa sổ đo D1

**Giờ hoạt động.** Phiên quy về giờ địa phương, mỗi nước lấy một múi giờ, nên US/CA sai số ±2 giờ [F5].

| Nhóm nước | Đỉnh phiên |
|---|---|
| US, DE, PH | 20h |
| UK, FR, AU, MX | trải 20–22h (đường phân bố phẳng, giờ đỉnh đổi theo kỳ) |
| ID | 17–19h; sau 21h sụt hẳn (22h chỉ 2,3%) |
| VN | 15–16h và 20–22h |

- Tháng 9, khung 22:00–08:00 chiếm khoảng 21% số phiên (10 nước có múi giờ xác định), chia gần đều giữa 22–24h (≈9%) và 00–08h (≈11,5%). Mỗi giờ trong khoảng 02–07h có dưới 2% số phiên.
- Số phiên/ngày toàn app tháng 9: cuối tuần ≈2.323, ngày thường ≈1.970 (gấp ≈1,18 lần).

**Cửa sổ D1 của GA4 (UTC+7) lệch với ngày địa phương của user:**
- **US (giờ Central):** ngày GA4 chạy từ khoảng 12h trưa hôm trước tới 12h trưa hôm sau; từ 01/11 (giờ CST) là 11h. Với user US cài buổi sáng, "D1" bắt đầu ngay chiều hôm cài. Theo giờ cài ở US, D1 là 27,1% nếu cài 09–11h (n=532) và 14,3% nếu cài 12–13h (n=505). Chênh lệch vẫn còn khi chỉ tính iOS: 28,3% so với 14,9% [F1].
- **DE:** ngày GA4 kết thúc lúc 18–19h giờ địa phương.
- **VN/ID:** D1 trùng ngày lịch địa phương.
- **Theo số giờ còn lại tới 24:00 giờ VN ở thời điểm cài:** còn dưới 3 giờ thì D1 32,9% (n=2.917); còn 18–24 giờ thì D1 18,1% (n=5.596) [F1]. Một phần chênh lệch đến từ cách đo, phần còn lại có thể là hành vi thật. Chưa tách được hai phần.

**Hệ quả cho thiết kế:**
- Mốc nhắc D1 phải tính theo cửa sổ D1 của GA4, không theo "tối D1 địa phương".
- Song song phải theo dõi "quay lại trong 24h/48h kể từ lúc cài" để không tối ưu nhầm theo cách đo.

---

## 2. Điểm churn → tâm lý → giả thuyết

**Quy ước độ tin:**
- **Verified** = số đã tính lại trong phiên.
- **Likely** = hành vi đã đo, phần tâm lý mới suy ra.
- **Assumption** = chưa có dữ liệu trực tiếp.

Mọi quan hệ giữa hành vi D0 và D1 dưới đây là tương quan.

### H1. Tô dở rồi rời: nhắc "trang đang chờ" kéo được phiên thứ 2

- **Điểm churn:** nhóm (3b), 35,9% người không quay lại.
- **Tâm lý giả định:** bị ngắt giữa chừng (việc khác, mệt, hết thời gian rảnh) nên còn để lại việc dở. Người ta có xu hướng muốn làm tiếp việc dở (hiệu ứng Ovsiankina). Báo cáo không dựa vào hiệu ứng Zeigarnik ("nhớ việc dở tốt hơn"), vì meta-analysis Ghibellini & Meier 2025 không tái lập được hiệu ứng này.
- **Bằng chứng:**
  - Nhóm tô dở chiếm 37,2% user, D1 25,9% [F2].
  - 48,4% nhóm này đã tô ≥5 phút. D1 tăng theo số phút đã bỏ ra: 5–10 phút 24,8%, 15–30 phút 41,2%.
  - Trong người quay lại D1 thuộc nhóm này, 71,9% có tô lại (`color_d1`).
- **Bằng chứng ngược:** nhắc 24h hiện tại không có lift đo được: +0,3 điểm, KTC −1,0…+1,4 (ghi chú phiên 02/10/2026, chưa kiểm lại).
- **Phát biểu kiểm được:** trong user cho phép thông báo thuộc nhóm tô dở, nhóm nhận A0/A1 (mở thẳng tranh dở) có tỉ lệ mở phiên 2 trong 24h cao hơn nhóm chứng. Đây là phân tích khám phá, vì MDE của nhóm con khoảng 4,5 điểm.
- **Độ tin:** likely.
- **Noti giúp được gì:** đây là nhóm có lý do cơ chế để noti phát huy nhất: đã bỏ thời gian tô, có tranh dở để quay về. Chưa có bằng chứng noti kéo được họ. Điều kiện cần là deep link mở thẳng tranh dở; hiện nhắc 1/3/7 ngày chỉ mở Màn hình chính [F8].

### H2. Dùng tốt nhưng không mở lại: thiếu gợi nhớ đúng lúc

- **Điểm churn:** nhóm (6), 29,7% người không quay lại, D1 39,2%.
- **Tâm lý giả định:** chưa thành thói quen, coi app là thứ "dùng lúc rảnh"; hôm sau không có gì gợi nhớ.
- **Bằng chứng:**
  - D1 tăng theo phút dùng: dưới 1 phút 9,7%, từ 30 phút 51,5% [F1].
  - Giờ cài và giờ dùng tập trung 14–21h [F1][F5].
  - Bằng chứng ngược: giống H1.
- **Phát biểu kiểm được:** thay nhắc 1 ngày hiện tại bằng A1 (đặt trong cửa sổ D1 GA4, mở vào tranh) cho D1 trong nhóm cho phép cao hơn nhóm giữ nhắc cũ. Nếu không có khác biệt thì chỉ kết luận chưa đủ bằng chứng (MDE ≈2,7 điểm), không phải đã bác bỏ.
- **Độ tin:** assumption.
- **Noti giúp được gì:** nhắc cũ chưa có lift, nên thứ còn thử được là **thời điểm, deep link và giọng**, không phải "thêm noti".

### H3. Tô xong rồi rời: noti phải đem lại lý do mới

- **Điểm churn:** nhóm (4), 19,8% người không quay lại, D1 39,5%.
- **Tâm lý giả định:** đã thỏa mãn, không còn việc gì để quay về.
- **Bằng chứng:**
  - Event cuối hay gặp là `home_banner_view` (1.055 user), tức đã về Home rồi rời đi [F1].
  - Android gỡ app 22,0%, thấp nhất trong các nhóm.
  - Đối thủ (Recolor, Lake) công bố dùng "tranh free mới mỗi ngày" làm lý do quay lại. Đây là công bố tính năng, không có số hiệu quả.
- **Phát biểu kiểm được:** broadcast "bộ/tranh mới" có tỉ lệ chạm ở user mới cao hơn nhắc không tên hiện tại (Android 1,10%, 09/2026 [F4]).
- **Độ tin:** likely.
- **Noti giúp được gì:** có, **với điều kiện nội dung mới là thật**, tức cần lịch ra tranh của team nội dung. Không khen thành tích, không nói chuỗi ngày.

### H4. Rời ngay lúc gặp paywall onboarding: thấy giá trước khi thấy giá trị

- **Điểm churn:** nhóm (2), 21,0% người không quay lại.
- **Tâm lý giả định:** nghĩ app "không thật sự free", chuyển sang phòng thủ.
- **Bằng chứng:**
  - D1 8,0%, trung vị 2,0 phút tới event cuối, Android gỡ app 61,3% [F1][F2].
  - 61/74 review 1–3 sao có chữ (82,4%) than phải trả tiền hoặc nội dung bị khoá [F9]. Người viết review gắn bó hơn số đông, nên đây chỉ là tín hiệu giọng.
- **Độ tin:** likely về hành vi, assumption về tâm lý.
- **Noti giúp được gì:** **rất ít.** Hộp quyền hiện ngay lúc đóng paywall, nhưng đa số đã gỡ app hoặc không cho phép. Gốc vấn đề là thời điểm và mức khoá của paywall, nên chuyển Monet/Growth.
- **Metric:** chỉ theo dõi mô tả trong A/B, không dùng để kết luận (MDE ≈2,3 điểm trên nền 8,0%, ITT 8 tuần).

### H5. Bỏ ở splash/onboarding, hoặc vào màn tô mà chưa thao tác

- **Điểm churn:** (1a)+(1b) chiếm 9,9% và (3a) chiếm 13,4% người không quay lại.
- **Bằng chứng:**
  - (1a)/(1b) rời trong 0,2–0,5 phút và gần như chưa được hỏi quyền [F6].
  - (3a) có D1 9,6%, ngang nhóm (2); Android gỡ app 48,8%.
  - Có review báo không mở được app [F9].
- **Độ tin:** likely.
- **Noti giúp được gì:** **không, hoặc rất ít.** Chuyển Growth/dev: luồng onboarding, lỗi mở app, gợi ý tranh đầu tiên.

### H6. Quảng cáo không phải điểm rời lớn ở D0

- **Bằng chứng:**
  - 2,9% user mới thấy quảng cáo trong D0, nhưng tập trung ở VN/ID: 15,3% user VN/ID thấy quảng cáo, ngoài VN/ID chỉ 7/13.063 [F7].
  - So trong cùng mức phút tô: D1 nhóm có quảng cáo 29,7%, nhóm không có 30,8% (n=165, n nhỏ).
  - 3/74 review thấp sao nhắc quảng cáo [F9].
- **Độ tin:** verified về độ phủ ngoài VN/ID. Tác động lên D1 ở VN/ID chưa đo đủ (n nhỏ).
- **Noti giúp được gì:** không liên quan.

### H7. Mốc nhắc D1 phải đặt theo cửa sổ D1 của GA4

- **Bằng chứng:**
  - US cài 09–11h có D1 27,1%, cài 12–13h có 14,3% [F1].
  - Đã mô phỏng quy tắc của bản nháp ("+20–22h, không sớm hơn 12:00 giờ máy") trên giờ cài thật. Quy tắc này làm mất lượt gửi ở 27–49% user tuỳ nước; tỉ lệ gửi được là US 69,3%, VN 65,3%, DE 73,6%, ID 50,7%.
  - Ở DE, chỉ 50,9% số lượt gửi rơi vào D1 GA4. Vì vậy quy tắc đã đổi (mục 3.2).
- **Phát biểu kiểm được:** ≥80% lượt hiện A1 rơi vào ngày d0+1 GA4. Đo được khi có event `noti_shown` mang timestamp.
- **Độ tin:** likely.

### H8. Quyền thông báo là biến số chặn trần

- **Bằng chứng:**
  - 30,9% user mới cho phép trong ngày cài (iOS 26,6%) [F3].
  - Trung vị bên ngoài do Airship công bố (2025): iOS 48,85%, Android 53,3%. Đây là số vendor, chỉ để định khung.
  - Hộp hỏi hiện ngay lúc đóng paywall, trước khi user tô.
- **Phát biểu kiểm được:** dời hộp xin quyền tới lúc xong phiên tô đầu, kèm màn giải thích trước, làm tỉ lệ cho phép tăng mà D1 không giảm.
- **Độ tin:** likely.
- **Noti giúp được gì:** nội dung noti không sửa được biến số này. **Cần dev** (mục 7).

**Tóm tắt điểm churn → noti**

| Điểm churn | % người không quay lại | D1 | Noti giúp? | Touchpoint |
|---|---:|---:|---|---|
| (3b) Tô dở | 35,9% | 25,9% | **Có lý do cơ chế**, chưa có bằng chứng | A0, A1 |
| (6) Dùng tốt, không mở lại | 29,7% (chồng nhóm) | 39,2% | Có, nếu đúng thời điểm | A1, B2 |
| (4) Tô xong rồi rời | 19,8% | 39,5% | Có, nếu có nội dung mới thật | A2, B1 |
| (2) Rời ngay lúc gặp paywall onboarding | 21,0% | 8,0% | Rất ít, chuyển Monet/Growth | — |
| (1a/1b) Splash/onboarding, (3a) vào tô chưa thao tác | 9,9% / 13,4% | 9,6–14,4% | Không hoặc rất ít, chuyển Growth | — |
| Quảng cáo | nhỏ ngoài VN/ID | — | Không | — |

---

## 3. Plan noti mass

**Nguyên tắc "mass, chưa segment":**
- Mọi user mới nhận cùng một nội dung ở mỗi mốc.
- Thứ duy nhất đổi theo máy là đích mở khi chạm: tranh dở nếu có, không có thì tranh gợi ý.
- Vì vậy **câu chữ phải đúng cho cả người đã tô lẫn người chưa tô**.

### 3.1 Giai đoạn 0 — làm ngay, không cần dev (tuần 10–16/11)

> **Cập nhật 10/11/2026 (Leader MKT - LuongTD):** bỏ A/B và bỏ lọc user mới; gửi mass cho mọi user. G0.2 và G0.3 dưới đây được thay bằng **broadcast hằng ngày cho mọi user, 19:00 giờ máy người nhận, 7 nội dung xoay theo thứ (Thứ Hai → Chủ nhật)**. Ngày có bộ tranh mới thật thì thay tin của ngày đó bằng tin báo bộ mới. Một user không mở app có thể nhận tối đa 2 noti/ngày (broadcast + nhắc N1/N2/N3). Lưu ý dữ liệu: nhắc 1/3/7 ngày vẫn đang gửi (10.358 lượt nhận Android tháng 9/2026, [F4]), nên "chưa có noti" chỉ đúng với broadcast.

| # | Việc | Kênh | Chi tiết | Phục vụ | Metric |
|---|---|---|---|---|---|
| G0.1 | **Viết lại chữ nhắc 1/3/7 ngày (N1–N3)** ở cả 13 ngôn ngữ | FCM máy chủ (nhắc đang chạy) | Bỏ giọng níu kéo, gây tội lỗi. Chữ hiện tại có "Artasy miss you", "Tap now & finish your art" và ẩn dụ chia tay "Heartbreak… get back together" [F8]. Các câu này trái brand voice v1; ẩn dụ chia tay còn sát ranh giới chủ đề quan hệ tình cảm. Áp cho mọi user, chạy ổn định ≥1 tuần trước khi chia nhóm test | Rủi ro brand; nền sạch cho test | Tỉ lệ chạm và vuốt bỏ của nhắc không tên (Android) so với 09/2026 |
| G0.2 | **B2 — chiến dịch lặp lại cho user mới** | Firebase Console (Notifications composer), lặp hằng ngày, **19:00 giờ máy người nhận** | Đối tượng: user cài trong khoảng 1 ngày gần nhất, dùng bộ lọc "First open" (cần mở Console artasy-68fd4 xác nhận ô lọc này). Chạy dạng **A/B Testing của Firebase, 50% baseline để trống tin** (baseline không nhận gì) | H2, H3 | D1 trong A/B của Firebase; tỉ lệ chạm theo `message_name` |
| G0.3 | **B1 — broadcast nội dung mới** | Firebase Console, Thứ 3 · Thứ 5 · Chủ nhật, 20:00 giờ máy người nhận | Chỉ gửi khi có bộ/tranh mới **thật** trong tuần. Gắn `message_name` cho mọi tin | H3, giữ user cũ | Tỉ lệ chạm, vuốt bỏ |

**Vì sao chọn 19:00 cho B2:**
- Trước đỉnh 20h của US/DE/PH, và còn trong khung 17–19h của ID.
- Với user VN/ID cài hôm trước, 19:00 nằm trọn trong D1 GA4.
- Với user US cài buổi sáng, lượt 19:00 của chính hôm cài đã thuộc D1 GA4. Đây là lý do B2 phải được đo bằng A/B.

**Giới hạn của B2:**
- Console chỉ lọc theo ngày, không theo giờ, nên một phần user nhận B2 vào tối D0 thay vì D1.
- Chạm vào B2 hiện chỉ mở Màn hình chính, vì chưa có deep link vào tranh.
- B2 trùng ngày với nhắc 1 ngày (N1) ở một phần user. Trong thời gian test chấp nhận tối đa 2 noti/ngày cho user mới trong 48 giờ đầu (mục 3.3).

### 3.2 Giai đoạn 1 — nhắc theo mốc từ lúc cài, app tự lên lịch (cần dev)

**Vì sao cần lớp này:**
- Console và `fcm_send.py` không đặt được mốc theo giờ tính từ lúc cài; `fcm_send.py` chỉ gửi theo topic hoặc từng máy.
- Người churn rời trong phiên đầu (76,8% trước phút 30), nên mốc "vài giờ kể từ lúc rời app" chỉ app mới tự lên lịch được.
- Bản đồ noti ghi N4 ("tô nốt sau 5 phút") đang chạy và mở thẳng tranh dở [F8]. Không có dấu vết push FCM của N4, nhiều khả năng vì N4 là noti local. Nếu dev xác nhận, A0/A1 **tái dùng cơ chế lên lịch local và deep link tranh dở của N4**, nên công dev giảm.

| Mốc | Kênh | Góc thông điệp | Mở khi chạm | Giả thuyết | Metric |
|---|---|---|---|---|---|
| **A0**: +2h kể từ lần cuối app xuống nền trong D0, chỉ khi chưa mở lại. Chỉ gửi trong 08:00–21:30 giờ máy; rơi vào khung im lặng thì bỏ, không dời | Local (huỷ khi user mở lại) | Một trang màu đang chờ, vài phút là đủ | Tranh dở gần nhất; không có thì tranh gợi ý dễ tô | H1 | % có phiên 2 trong 24h kể từ lúc cài · `noti_open` · D1 |
| **A1**: thời điểm sớm nhất ≥ first_open + 20h, nằm trong cửa sổ D1 GA4 (00:00–24:00 UTC+7 của ngày d0+1, máy tự tính từ giờ UTC) **và** trong 08:00–21:30 giờ máy. Giao của hai cửa sổ rỗng thì bỏ. Chỉ gửi nếu không mở app trong 8h gần nhất. **Thay nhắc 1 ngày (N1)** ở nhóm thử | Local | Vài phút màu sắc cho hôm nay; có tranh đang chờ hoặc tranh gợi ý | Tranh dở; không có thì tranh gợi ý hôm nay | H2, H7, H1 | **D1** · % lượt hiện rơi vào ngày d0+1 GA4 · vuốt bỏ |
| **A2** (giai đoạn sau, chỉ bật khi guardrail của A0/A1 ổn): +44–46h, cùng khung giờ, chỉ khi chưa mở lại từ hết D0 | Local | Có tranh/bộ mới để chọn, tô lúc nào cũng được | Bộ mới / tranh gợi ý | H3 | D2 (`a2`), D3 (`a3`) |
| N4 (+5 phút, nếu đang chạy) | Local | — | Tranh dở | — | **Giữ y nguyên ở cả hai nhóm** trong thời gian test. Mốc 5 phút trùng khung gỡ app (trung vị 6,5 phút). Chưa biết push sớm làm tăng hay giảm gỡ app, nên không đổi giữa chừng |

Ví dụ minh hoạ quy tắc A1. Dev phải mô phỏng lại trên phân bố giờ cài thật trước khi bật.

| Giờ cài | Cửa sổ D1 GA4 theo giờ địa phương | A1 |
|---|---|---|
| VN cài 15h | 00:00–24:00 hôm sau | 11:00 hôm sau |
| US cài 09h CST | 11:00 hôm cài – 11:00 hôm sau | +20h = 05:00 hôm sau, ngoài khung giờ máy → dời tới 08:00 hôm sau (vẫn trong cửa sổ) |
| US cài 15h CST | 11:00 hôm sau – 11:00 ngày kế | +20h = 11:00 hôm sau, đúng mép cửa sổ → cần mô phỏng thêm |
| DE cài 20h CET | 18:00 hôm sau – 18:00 ngày kế | +20h = 16:00 hôm sau, còn trong D0 → dời tới 18:00 hôm sau |

### 3.3 Quy tắc tần suất, khung im lặng, chống trùng

1. **Lớp A (local) tự giới hạn tối đa 1 noti/ngày giờ máy.** Hai noti local cách nhau tối thiểu 4 giờ.
   - App không thấy được push máy chủ (N1–N3, push cộng đồng, B1/B2), vì Android và iOS tự hiện các push này mà không chạy code của app.
   - Vì vậy **không thể đặt cap chung "cộng mọi nguồn" ở phía app** với hạ tầng hiện tại. Muốn cap chung thật thì phải chuyển nhắc máy chủ sang data message, hoặc để máy chủ điều phối tất cả. Đây là hạng mục dev riêng (mục 7, #1).
2. **Cap tổng cho user mới trong 48 giờ đầu: tối đa 2 noti/ngày.**
   - Mức này cao hơn đề xuất ~1 push/ngày trong báo cáo định hướng noti 22/09/2026 (chưa chốt).
   - Lý do: 48 giờ đầu là cửa sổ duy nhất trước khi user mất hẳn (90,4% người không quay lại D1 cũng vắng D2–D3).
   - **Leader cần chốt mức cap này.** Guardrail vuốt bỏ và gỡ app ở mục 5 dùng để canh.
3. **Khung im lặng (không bắt đầu gửi): 22:00–08:00 giờ máy**, khớp đề xuất trong KB. Mọi lượt gửi local xong trước 21:30.
4. **Chống trùng:**
   - Ở nhóm thử, máy chủ bỏ N1 cho user cài dưới 48 giờ, vì A1 thay thế. Việc này cần cờ từ app hoặc user property đồng bộ về máy chủ.
   - N2/N3 giữ giống nhau ở hai nhóm.
5. **Mở lại app thì huỷ** mọi nhắc local đang chờ, rồi tính lại mốc.

---

## 4. Định cỡ tác động (không phải trần, không phải dự báo)

**Nguồn của tỉ lệ 1,1%:** tỉ lệ mở/nhận **theo lượt event**, chỉ Android, trên mọi user (đa số là user cũ), tháng 9/2026 (114/10.358) [F4]. Báo cáo dùng nó làm giả định tác động gia tăng, dù chưa có cơ sở cho user mới. Mở thông báo cũng không đồng nghĩa với quay lại nhờ push.

| Kịch bản (ngoài VN/ID, 1 tháng, n=14.081, D1 nền 21,6%) | User thêm quay lại D1 | Tăng D1 |
|---|---:|---:|
| Quyền giữ 30,9%; kéo về 1,1% trong 3.302 người cho phép mà không quay lại | ≈36 | +0,26 điểm |
| Quyền giữ 30,9%; kéo về 3% | ≈99 | +0,70 điểm |
| Quyền tăng lên 45% (ngang Android hiện tại); kéo về 1,1–3% | ≈53–144 | +0,38 đến +1,03 điểm |

**Cách tính dòng 3:** 14.081 × 45% × (1 − 24,0%) ≈ 4.816 người cho phép mà không quay lại. Nhân 1,1–3% ra 53–144 user, rồi chia cho 14.081.

**Giới hạn của bảng:**
- Chưa trừ máy Android đã gỡ app.
- Nếu tăng quyền bằng iOS provisional authorization thì không được cộng thẳng vào bảng: noti provisional chỉ vào Notification Center một cách lặng lẽ, không banner, không âm thanh.

**Đọc bảng:** với tầm với hiện tại, kể cả kịch bản lạc quan cũng chỉ thêm khoảng +0,3 đến +0,7 điểm D1. Trong tầm của noti, chỉ có nâng tỉ lệ cho phép mới nâng được trần này lên nhiều.

---

## 5. Thử nghiệm và đo

> **Cập nhật 10/11/2026:** Leader MKT quyết định gửi cho mọi user, không giữ nhóm đối chứng. Khi đó cách đo đổi thành so trước/sau:
> - D1 của user mới cài 4 tuần sau ngày bật so với 4 tuần trước, tách iOS/Android × mobile/tablet × nhóm nước (US, ID, VN, khác) để trừ hiệu ứng cơ cấu UA.
> - Tỉ lệ mở và vuốt bỏ của từng tin, theo `message_name` trên Firebase Console.
> - Guardrail giữ như bảng 5.2.
> - So trước/sau không tách được tác động của noti khỏi thay đổi khác cùng kỳ (chiến dịch UA, bản app, mùa lễ). Nếu D1 thay đổi dưới ~2 điểm thì không quy được cho noti.
>
> Thiết kế A/B dưới đây giữ lại để dùng khi bật Giai đoạn 1 (cần dev).

### 5.1 Thiết kế

**Test B2 (Giai đoạn 0, chạy ngay):**
- Dùng A/B Testing của Firebase cho Notifications composer, 50% baseline để trống tin.
- Theo tài liệu Firebase, để trống ô tin của nhóm baseline nghĩa là nhóm đó không nhận tin.
- Thí nghiệm cần Google Analytics đã bật trong project; AA đã có GA4.

**Test 1 (Giai đoạn 1): gói Lớp A so với hiện trạng.**
- Chia ngẫu nhiên 50/50 user mới ngay lúc `first_open`, theo app instance.
- Nhóm thử nhận A0 + A1 và bỏ N1 cho user dưới 48h. Nhóm chứng giữ nguyên.
- B1, B2, N2/N3, N4 và luồng xin quyền giống hệt nhau ở hai nhóm.
- Test này **chỉ trả lời "gói Lớp A có hơn hiện trạng không"**, không kiểm riêng H1, H2 hay H7.
- **Không đổi luồng xin quyền trong thời gian Test 1.** Hộp quyền hiện trước mọi noti của Lớp A, nên trạng thái cho phép không bị nhóm tác động; vì vậy được phép phân tích riêng trong nhóm đã cho phép.

**Kết thúc test:** giữ holdout cố định 10% không nhận noti mới, để theo dõi dài hạn.

### 5.2 Metric

- **Metric chính (để có đủ power):** % user có phiên thứ 2 trong 24 giờ kể từ `first_open`, tính trong nhóm đã cho phép.
- **Metric xác nhận:** Retention D1 (`r1`, có `session_start` ngày d0+1 theo lịch GA4 UTC+7) trong nhóm đã cho phép. Kèm D1 trên toàn bộ user mới (ITT).
- **Metric phụ:** quay lại trong 24h/48h kể từ lúc cài; % mở tranh từ noti; D2, D3.

| Guardrail | Baseline | Ngưỡng dừng |
|---|---|---|
| Vuốt bỏ / nhận (Android) | 31,4% (09/2026) [F4] | Cao hơn nhóm chứng rõ rệt ở tuần 1–2 thì xem lại giờ gửi |
| Số noti nhận/user/ngày (48h đầu) | chưa đo được | Cần event #3 ở mục 7 |
| Thu hồi quyền thông báo | chưa đo được | Cần user property `noti_status`; trước khi có thì ghi rõ là chưa canh được |
| Gỡ app Android trong 24h kể từ lúc nhận noti | chưa có truy vấn ghép | Nhóm thử cao hơn có ý nghĩa thì dừng |
| `app_remove` Android trong D0 | 39,1% [F1] | Không cao hơn nhóm chứng |
| CR paywall / mua trong 7 ngày | lấy baseline 2 tuần trước test | Không thấp hơn nhóm chứng |

### 5.3 Cỡ mẫu và thời gian

**Dòng user:** khoảng 659 user mới/ngày mọi thị trường, khoảng 469/ngày ngoài VN/ID; trong đó khoảng 145/ngày có event cho phép [F1][F3]. Chưa có tỉ lệ cho phép của VN/ID.

**Cách tính MDE:** α=0,05 hai phía, power 80%, D1 nền trong nhóm cho phép 24,0%.

| Phương án (ngoài VN/ID) | n mỗi nhóm | MDE |
|---|---:|---:|
| 50/50, 4 tuần, trong nhóm cho phép | ≈2.030 | ≈3,8 điểm |
| **50/50, 8 tuần, trong nhóm cho phép** | ≈4.060 | **≈2,7 điểm** |
| Nhóm con tô dở (H1), 8 tuần | ≈1.510 | ≈4,5 điểm (khám phá) |
| ITT trên mọi user mới, 50/50, 8 tuần | ≈13.130 | ≈1,4 điểm trên nền 21,6% |

**Cách đọc bảng:**
- Kịch bản ở mục 4 tương đương +0,8 đến +2,3 điểm trong nhóm cho phép, **nhỏ hơn MDE**. Test chỉ phát hiện được tác động từ khoảng 2,7 điểm trở lên.
- **Đề xuất: 50/50, chạy 8 tuần, đọc giữa kỳ ở tuần 4 chỉ để kiểm guardrail.**
- Thêm VN/ID sẽ tăng cỡ mẫu, nhưng phải đo tỉ lệ cho phép của VN/ID trước.

### 5.4 Tiêu chí thắng / thua

- **Thắng:** metric chính và D1 trong nhóm cho phép của nhóm thử cao hơn nhóm chứng (p<0,05), guardrail không xấu hơn. Khi đó bật cho 90% user, giữ holdout 10%.
- **Thua:** guardrail gỡ app hoặc vuốt bỏ xấu hơn rõ rệt thì tắt ngay.
- **Không phát hiện khác biệt:** không kết luận có hiệu quả, cũng không kết luận vô hiệu.
  - Chỉ giữ Lớp A nếu chi phí vận hành thấp và guardrail trung tính. Ghi rõ đây là quyết định theo chi phí, không theo hiệu quả.
  - "Mở vào tranh" so với "mở Màn hình chính" phải là một nhánh test riêng trước khi khẳng định cái nào tốt hơn.

---

## 6. Brief copywriter (chỉ hướng thông điệp, chưa viết copy)

**Luật chung cho mọi touchpoint:**
- Title dưới 30 ký tự, Desc dưới 50 ký tự; đủ 13 ngôn ngữ như bộ nhắc hiện có [F8].
- Giọng brand voice v1: nhẹ nhàng, mời chứ không ép, chân thực.
- Câu phải đúng cho cả người đã tô lẫn người chưa tô, vì gửi mass.
- **Cấm:**
  - Níu kéo, gây tội lỗi, ẩn dụ tình cảm/chia tay ("miss you", "heartbreak", đếm ngày vắng mặt).
  - Nhấn thành tích, chuỗi ngày, "hoàn thành", before/after, "xem bạn tiến bộ".
  - Ngôn ngữ y khoa/trị liệu: chữa lành, điều trị, giảm stress/lo âu, tốt cho sức khoẻ tâm thần.
  - Nhắm hoặc nhắc người dưới 18 tuổi (trường học, bài tập, bố mẹ cho phép…).
  - Tôn giáo, LGBTQ+, hôn nhân, kể cả dịp lễ mang tính tôn giáo.
  - Nêu tên đối thủ; tuyên bố độc quyền kiểu "chỉ Artasy mới…".
  - "after a long day", "you deserve".
  - Nếu có ảnh: không dùng dải cầu vồng đủ 7 màu.
- **Chất liệu nên dùng:** những gì user hay khen trong review: dễ tô, nhạc/âm thanh, tranh cute, cảm giác dễ chịu [F9]. "calm/relax" dùng được nhưng không làm câu chủ đạo.

| Touchpoint | Channel | Loại | Market | Segment | Message direction | Tone | Key message |
|---|---|---|---|---|---|---|---|
| G0.1 Nhắc 1/3/7 ngày (viết lại, trước test) | FCM máy chủ | Nhắc | All (13 ngôn ngữ) | All (mass) | Mời quay lại bằng một trang màu đang chờ; không níu kéo, không đếm ngày | Nhẹ, không áp lực | "Một trang màu mới đang chờ bạn" |
| B2 (19:00, user mới) | Firebase Console | Nhắc mốc ngày | All | All (mass, user mới) | Gợi khoảnh khắc tô thư thả buổi tối; vài phút là đủ | Ấm, mời gọi | "Vài phút màu sắc cho tối nay" |
| B1 (T3/T5/CN 20:00) | Firebase Console | Broadcast | All | All | Bộ/tranh mới **có thật** trong tuần; chủ đề trung tính (thiên nhiên, động vật, đồ ăn, mùa) | Tươi, ngắn | "Bộ tranh mới vừa có" |
| A0 (+2h trong D0) | Local push | Nhắc phiên 2 | All | All | Một trang đang chờ, quay lại lúc nào cũng được; không nói "tô xong", không đặt hạn | Nhẹ, bình thản | "Một trang màu đang chờ, vài phút là đủ" |
| A1 (cửa sổ D1) | Local push (thay N1) | Nhắc giờ quen | All | All | Có tranh đang chờ hoặc tranh gợi ý hôm nay; không nói "hôm qua bạn bỏ đi" | Ấm, mời gọi | "Vài phút màu sắc cho hôm nay" |
| A2 (+44–46h, giai đoạn sau) | Local push | Lý do mới | All | All | Có tranh/bộ mới để chọn, tô lúc nào cũng được | Tò mò, nhẹ | "Có trang mới hợp tâm trạng bạn" |
| (Không viết) noti "có tranh free" | — | — | — | — | Chỉ viết khi Monet xác nhận số tranh free thật cho user mới | — | — |

---

## 7. Việc cần dev và tracking gap

| # | Việc | Chi tiết | Phục vụ |
|---|---|---|---|
| 1 | Lớp A: lên lịch local theo mốc từ `first_open` và lần xuống nền cuối; huỷ khi mở lại; cap 1/ngày và khung im lặng theo giờ máy; tính cửa sổ D1 GA4 từ giờ UTC | Ưu tiên tái dùng cơ chế local và deep link tranh dở của N4, nếu dev xác nhận N4 là local. Remote Config của artasy-68fd4 đang có 0 tham số (ghi chú phiên 27/10/2026, chưa kiểm lại). Nếu app chưa đọc Remote Config thì nhúng giá trị mặc định trong app, và chấp nhận đổi lịch phải ra bản mới. Cap chung với push máy chủ là hạng mục riêng | Mục 3.2, 3.3 |
| 2 | Gắn nhóm thử nghiệm | User property `exp_noti_arm` (control/treatment/holdout), ghi lúc `first_open` | Mục 5 |
| 3 | Log mọi noti local | `noti_scheduled`, `noti_shown`, `noti_open`, `noti_dismiss`, kèm `touchpoint_id` (A0/A1/A2/N4), `message_name`, `lang`, `deeplink_target`, `arm` | Tỉ lệ chạm, H7, guardrail số noti/ngày |
| 4 | Gắn tên tin cho push máy chủ | `fcm_options.analytics_label` / `message_name` cho N1–N3 (hiện không có tên tin) | So sánh từng tin |
| 5 | Deep link khi chạm noti máy chủ | Key `deeplink` trong data FCM: mở tranh dở, tranh gợi ý, bộ mới. N1–N3 và B1/B2 hiện chỉ mở Màn hình chính | H1, H3 |
| 6 | Máy chủ bỏ N1 cho user cài dưới 48h ở nhóm thử | Cờ từ app hoặc user property đồng bộ về máy chủ | Chống trùng |
| 7 | Trạng thái quyền thông báo mỗi phiên | User property `noti_status` (authorized / denied / provisional / not_determined) | Guardrail thu hồi quyền, đo tầm với thật |
| 8 | Đổi luồng xin quyền (làm **lúc đã xong** Test 1) | Màn giải thích trước hộp hệ thống; xin ở cuối phiên tô đầu, không xin ngay lúc đóng paywall. iOS provisional chỉ giao lặng lẽ: đo riêng, không gộp vào tỉ lệ cho phép | H8 |
| 9 | Xác nhận N4 | Có chạy không, ở bản nào, app tự gửi hay máy chủ gửi | Điều kiện tiên quyết của Giai đoạn 1 |
| 10 | Truy vấn ghép "nhận push → gỡ app trong X giờ" (Android) | Thêm `app_remove` vào `scripts/sql/aa_notification_userlevel.sql`; không cần sửa app | Guardrail |
| 11 | Thời điểm quay lại D1 | Timestamp event đầu tiên ngày d0+1 theo user | Metric 24h/48h, chọn giờ gửi |
| 12 | Tách nhóm "từ chối" khỏi nhóm "chưa được hỏi"; mở rộng cho VN/ID | Thêm cột vào `scripts/sql/aa_newuser_noti_permission_daily.sql` | Đo trần chính xác, tăng cỡ mẫu test |
| 13 | Commit SQL tạo [F1], [F2], [F7] | Hiện không có trong `scripts/sql/` | Xác nhận nghĩa `a1`, `sess_completed`, `color_d1` |
| 14 | Tranh dở ở cấp tranh | `image_id` và % đã tô trong `color_fm_session_end` | Deep link chính xác |

---

## 8. Hạn chế và câu hỏi mở

**Hạn chế dữ liệu**
- Nghĩa của `sess_completed`, `color_d1` mới suy từ tên cột, vì không có SQL nguồn.
- iOS chiếm 59,7% cohort nhưng GA4 iOS không có `app_remove` và `notification_receive`.
- Quyền thông báo chỉ có tháng 10, không có VN/ID, và chỉ đếm câu trả lời trong ngày cài.
- Lift của nhắc 24h/72h (+0,3 điểm, KTC −1,0…+1,4) lấy từ ghi chú phiên 02/10/2026, chưa đối chiếu bằng file trong repo.
- GA4 không có múi giờ theo user. US, CA, ID trải nhiều múi giờ nên sai số ±1–2 giờ. Giờ phiên lấy từ dữ liệu mọi user, không riêng user mới.
- Nghi lẫn máy thử ở VN iOS-mobile, chưa có danh sách để loại.
- Không con số nào trong báo cáo là nhân quả. D1 theo phút tô, theo số phiên, theo trạng thái cho phép thông báo (24,0% so với 20,6%) đều là tương quan có tự chọn.

**Câu hỏi mở**
1. N4 ("tô nốt sau 5 phút") có đang chạy không? Là noti local hay máy chủ gửi?
2. Chữ của N1–N3 nằm ở máy chủ (đổi được mà không ra bản app) hay nằm trong app?
3. Console của artasy-68fd4 có ô lọc "First open" cho Notifications composer không?
4. Tỉ lệ cho phép thông báo ở VN và ID là bao nhiêu?
5. Lịch ra tranh/bộ mới của team nội dung thế nào? B1 và A2 chỉ hợp lệ khi có nội dung mới thật.
6. Leader chốt cap 2 noti/ngày cho user mới trong 48 giờ đầu, hay giữ ~1/ngày như đề xuất 22/09?

**Nguồn ngoài:**
- [Firebase — Create Messaging Experiments with A/B Testing](https://firebase.google.com/docs/ab-testing/abtest-with-console)
- [Firebase — Remote Config A/B Testing (điều kiện "First open")](https://firebase.google.com/docs/ab-testing/abtest-config)
- Airship, tỉ lệ cho phép thông báo trung vị 2025 (agent phân tích tra ngày 10/11/2026)
- Ghibellini & Meier 2025, meta-analysis về hiệu ứng Zeigarnik
