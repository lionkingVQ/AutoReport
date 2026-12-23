---
title: "Migii JLPT — Tổng kết 9 tháng 2026: hiệu quả tính năng, action product và đối thủ"
date: 2026-10-07
role: product
product: migii-jlpt
period: 2026-01-01 → 2026-09-30
status: draft — Chris xem trước, chưa đưa ra team
spec: 2026-10-06-jlpt-raw-data-spec.md (v2)
tags: [jlpt, 9m-2026, feature-effectiveness, product-actions, competitors]
---

# Migii JLPT — Tổng kết 9 tháng đầu năm 2026

**Phạm vi:** 01/01–30/09/2026, app Android + iOS, so với cùng kỳ 2025.
**Chuẩn đánh giá:** chiến lược [[STRATEGY_4M_2026-2028]] (Trục 0 Retention) và target doanh thu 9 tháng 14.052M.
**Ký hiệu:** 🟢 đạt / tốt · 🟡 cần theo dõi · 🔴 không đạt / rủi ro.

**Mục lục:**
- [Executive Summary](#executive-summary)
- [1. Kết quả tổng so với mục tiêu](#1-ket-qua-tong)
- [2. Người dùng mới: onboarding và D0](#2-nguoi-dung-moi)
- [3. Hiệu quả tính năng](#3-hieu-qua-tinh-nang)
- [4. Monetization](#4-monetization)
- [5. Hiệu quả action product](#5-hieu-qua-action)
- [6. So sánh đối thủ](#6-doi-thu)
- [7. Đối chiếu chiến lược và khuyến nghị Q4](#7-khuyen-nghi)
- [Phụ lục](#phu-luc)

---

<a id="executive-summary"></a>
## Executive Summary

### Bảng điểm 9 tháng

| Chỉ số | Mục tiêu | Kết quả 9T/2026 | So cùng kỳ 2025 | 🚦 |
|---|---|---|---|---|
| Doanh thu | 14.052M | **12.701M (90,4%)** | +17,5% | 🟡 |
| DAU/MAU app (độ đều đặn quay lại) | ≥ 9% (NSM ≥ 10%) | **6,61%** | 6,70%, đi ngang | 🔴 |
| D1 retention | ≥ 22% | Chỉ T6 đạt (22,58%); T8 19,51% | T7–T9 thấp hơn 2025 | 🔴 |
| D30 retention Android | ≥ 2,5% | Chưa có số chính thức theo Android; D30 tổng cao nhất 2,74% (T6) | — | 🔴 |
| **D0 action** (user mới làm bài ngay phiên đầu) | — | **49,1%** | 43,7% → +5,4pp | 🟢 |
| KPI dự đoán điểm (user xem điểm dự đoán / user mở app) | ≥ 5% | Cao nhất 2,54% (T6); T9 1,47% | Mới có từ T3/2026 | 🔴 |
| CSAT | — | 4,15–4,25 / 5 | Ổn định | 🟢 |
| Rating store | 4,7 | 4,67 → 4,62 (T1 → T8) | Giảm nhẹ | 🟡 |

**Nhận xét:** doanh thu tăng tốt nhưng chưa tới target. Toàn bộ nhóm chỉ số giữ chân người học (Trục 0) đều không đạt. Chỉ số duy nhất cải thiện rõ là số user mới làm bài ngay ngày đầu.

### 9 điều quan trọng nhất của 9 tháng

1. **Doanh thu tăng nhờ bán tốt hơn, không nhờ thêm người học.**
   - Doanh thu +17,5% YoY. CR tăng từ 1,64% lên 1,95%.
   - MAU app trung bình chỉ +1,2%, T9 thấp hơn năm trước 6,6%. User mới (`first_open`) 9 tháng ít hơn năm trước 3%.
   - Động lực bán: tăng giá 10%, màn thanh toán mới, Đề dự đoán + combo, chuyển khoản.

2. **🔴 Giữ chân người học không tiến triển.**
   - DAU/MAU app 6,61%, bằng năm trước, xa target 9%.
   - Retention Bundle (Daily Mission, Streak, Error Notebook) là P0 của chiến lược Q2/2026 nhưng **chưa có trên JLPT**: không có event nào chứa `mission`, `streak` hay `notebook`.
   - Nhắc học hằng ngày theo mục tiêu (`daily_reminder_no_score_scr_view`, `daily_reminder_below_target_scr_view`…) **về 0 từ T8**.

3. **Ngày đầu tốt hơn, nhưng user không quay lại nhiều hơn.**
   - User mới làm bài ngay phiên đầu tăng từ 43,7% lên 49,1%. Onboarding đi hết (`obd_feature_scr_view`) tăng từ 88,5% lên 94,5%.
   - D1 không tăng theo. Điểm nghẽn nằm **sau ngày đầu**, tức thói quen quay lại.

4. **Người học chuyển từ Luyện tập sang Thi thử.**
   - Reach Thi thử (`trial_exam_jlpt_full_test_start_click`…) cao hơn năm trước trung bình +8,1pp.
   - Reach Luyện tập (`vocab_kind_start_click`, `grammar_kind_start_click`…) thấp hơn −5,4pp.
   - Ở ngày đầu, Thi thử thành cửa vào số 1: 24,8% user mới, năm trước 14,2%.

5. **🔴 Tỷ lệ làm xong bài thi thử giảm cả năm, rồi sụt mạnh từ T8 ở mọi market.**
   - Full Test (`trial_exam_jlpt_full_test_submit_click` / `trial_exam_jlpt_full_test_start_click`) T9 còn 34,8%, năm trước 51,8%.
   - Với user mới ở ngày đầu: 21,5%, năm trước 43,1%.
   - Mini Test và Skill Test giảm cùng lúc, ở cả 5 market. Đây là **vấn đề lớn nhất cần điều tra**, nhiều khả năng đến từ bản phát hành T8.

6. **Hồ sơ học tập (AI dự đoán điểm) phủ rộng hơn, nhưng nghẽn ở bài test xếp trình độ.**
   - Reach tăng từ 2,4% (T3) lên 18,6% (T6), T9 còn 12,5%.
   - Sau khi có điểm, 56–65% bấm luyện tiếp (`resume_exam_practice_click`). Phần giá trị hoạt động tốt.
   - Nhưng chỉ 36% người bắt đầu bài test (`test_start_click`) làm xong. KPI dự đoán điểm mới đạt tối đa 2,54% so với mục tiêu 5%.

7. **Người dùng trả tiền để làm đề và luyện tập.**
   - Lý do mua: mở đề thi 35,0% (`survey_after_purchase_openexam`), mở luyện tập 24,1% (`survey_after_purchase_openpractice`).
   - Luyện tập chiếm 63–69% lượt xem màn khóa (`unlock_scr_view`). Nghe là điểm chạm chuyển đổi tốt nhất: 46–52% bấm nâng cấp.
   - Sau mùa thi: tỷ lệ chọn gói giảm ở mọi market. Tỷ lệ bỏ thanh toán giữa chừng (`dialog_payment_fail_scr_view`) lên 68–71%, năm trước 52–63%.

8. **Action product: thắng ở bán hàng và nội dung, yếu ở giữ chân.**
   - 53 action, chỉ 40% đo được kết quả, 9 action đạt.
   - Thắng: giá, thanh toán, Đề dự đoán, audio, giải thích TW.
   - Không đạt: khóa nội dung, event không gắn việc học, Đấu trường (tỷ lệ vào thi `arena_exam_start` / `arena_home_view` giảm từ 14% xuống 6,8%).

9. **Đối thủ:** JLPT Plus (SRS từ vựng, mua 1 lần dùng trọn đời) ra mắt khoảng 09/2025, đã chiếm 33,8% doanh thu nhóm tại KR và 24,5% tại TW.
   - KR: doanh thu store của Migii −21% trong khi cả nhóm +53%.
   - TW: Migii +54%, vẫn #1, nhưng mất share.
   - JP: Migii giữ vững.

### 5 ưu tiên cho Q4

| # | Việc | Gắn với | Ưu tiên |
|---|---|---|---|
| 1 | Tìm nguyên nhân completion Thi thử sụt từ T8 và sửa | D1, Trục 0 | P0 |
| 2 | Xác nhận `daily_reminder_*` bị tắt hay mất tracking từ T8; bật lại nếu tắt | Trục 0 | P0 |
| 3 | Quyết định đưa tối thiểu Streak / Daily Mission vào JLPT trong Q4 | Trục 0 (đang lệch chiến lược) | P0 — Chris quyết |
| 4 | Giảm rơi ở bài test xếp trình độ của Hồ sơ học tập | KPI dự đoán điểm 5% | P1 |
| 5 | KR: xem lại gói và định vị trước JLPT Plus | KR5 | P1 |

**Nhận xét:** cả 3 việc P0 đều thuộc Trục 0 (giữ chân người học). Việc số 3 cần Chris quyết vì đang lệch chiến lược.

Chi tiết owner và OKR ở [mục 7](#7-khuyen-nghi).

---

<a id="1-ket-qua-tong"></a>
## 1. Kết quả tổng so với mục tiêu

### 1.1 Doanh thu theo tháng

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | **9T** |
|---|---|---|---|---|---|---|---|---|---|---|
| Doanh thu (M) | 968 | 1.009 | 1.318 | 1.311 | 1.265 | 2.263 | 1.525 | 1.515 | 1.527 | **12.701** |
| Target (M) | 1.330 | 1.218 | 1.423 | 1.471 | 1.605 | 2.164 | 1.508 | 1.572 | 1.760 | **14.052** |
| % target | 🔴 72,8% | 🔴 82,9% | 🟡 92,6% | 🔴 89,1% | 🔴 78,8% | 🟢 104,6% | 🟢 101,1% | 🟡 96,4% | 🔴 86,8% | 🟡 **90,4%** |
| YoY | +5,5% | +3,8% | +21,4% | +20,2% | +7,9% | +42,9% | +22,8% | +17,0% | +5,4% | **+17,5%** |

**Nhận xét:**
- Q1 hụt nặng nhất (83% target). Q2 đạt 92,3%, Q3 đạt 94,4%.
- Chỉ T6–T7 (mùa thi tháng 7) vượt target.
- T9 tụt lại 86,8%, và YoY chỉ còn +5,4%, thấp nhất kể từ T2. Đây là tín hiệu cần theo dõi trước mùa thi tháng 12.

### 1.2 User, chuyển đổi và giá trị đơn

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| User (Power BI) | 91.671 | 85.719 | 90.744 | 93.729 | 94.127 | 155.897 | 123.370 | 107.415 | 98.665 |
| CR | 1,42% | 1,57% | 1,92% | 1,93% | 1,84% | 2,57% | 1,78% | 1,97% | 2,21% |
| ARPPU (K) | 750 | 750 | 756 | 725 | 732 | 565 | 696 | 692 | 681 |

**Nhận xét:**
- CR tăng gần như liên tục, T9 2,21% là mức cao nhất ngoài mùa thi.
- ARPPU giảm từ khoảng 750K xuống khoảng 690K do combo Đề dự đoán và gói 3 tháng bán nhiều hơn.
- User T9 thấp hơn năm trước 19,4%. Doanh thu đang dựa vào việc bán tốt hơn trên một tệp user không lớn lên.

### 1.3 Mức độ quay lại: DAU/MAU app

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | **9T** |
|---|---|---|---|---|---|---|---|---|---|---|
| DAU/MAU 2026 | 5,86% | 6,73% | 6,52% | 6,93% | 6,80% | 7,33% | 6,22% | 6,10% | 6,82% | **6,61%** |
| DAU/MAU 2025 | 6,22% | 7,24% | 6,73% | 7,05% | 6,26% | 7,05% | 6,57% | 6,36% | 6,77% | 6,70% |
| MAU app 2026 | 171K | 166K | 179K | 183K | 185K | 254K | 238K | 206K | 205K | TB 198K |
| MAU app YoY | +10,6% | +7,8% | +11,9% | +11,8% | −11,8% | −9,3% | +2,7% | +7,2% | −6,6% | +1,2% |

**Nhận xét:**
- Không tháng nào chạm 9%. Đường 2026 gần như trùng 2025: các action trong năm chưa thay đổi được tần suất học.
- iOS luôn cao hơn Android (T9: iOS 7,43%, Android 6,42%).
- MAU app T5–T6 (mùa thi) thấp hơn năm trước khoảng 10%, T9 thấp hơn 6,6%.

### 1.4 Retention (số chính thức)

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| D1 (target ≥ 22%) | 🔴 18,07% | 🔴 19,15% | 🔴 19,85% | 🟡 21,95% | 🔴 20,43% | 🟢 22,58% | 🔴 19,87% | 🔴 19,51% | chờ số |
| D7 | 4,38% | 4,66% | 5,37% | 6,22% | 5,78% | 6,75% | 5,07% | 5,26% | chờ số |
| D30 (tổng) | 1,33% | 1,54% | 1,84% | 2,20% | 2,31% | 2,74% | 1,83% | 1,77% | chờ số |
| TOS (phút) | 10,1 | 11,5 | 11,6 | 12,8 | 13,6 | 17,0 | 13,0 | 11,3 | chờ số |

**Nhận xét:**
- D1 chỉ đạt target ở T6, nhờ mùa thi. Sau mùa thi, D1 quay về khoảng 19,5%, thấp hơn cùng kỳ 2025.
- D30 tốt nhất 2,74% (T6). Target của chiến lược tính trên Android (≥ 2,5%), nhưng hiện chưa có số D30 chính thức tách Android.
- Số T9 đang chờ file metric chính thức (ước tính tham khảo ở [Phụ lục D](#phu-luc-d)).

### 1.5 Hài lòng người dùng

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| CSAT trung bình | 4,20 | 4,21 | 4,22 | 4,19 | 4,17 | 4,15 | 4,21 | 4,25 | 4,21 |
| % đánh giá ≥ 4 sao (CSAT) | 88,2% | 88,2% | 87,4% | 85,4% | 85,0% | 83,9% | 86,2% | 87,1% | 86,2% |
| Rating store | 4,67 | 4,66 | 4,66 | 4,65 | 4,64 | 4,63 | 4,63 | 4,62 | chờ số |

**Nhận xét:**
- CSAT ổn định. Mức thấp nhất rơi vào T5–T6, đúng giai đoạn tải cao mùa thi.
- Rating store giảm nhẹ nhưng đều (−0,05 trong 8 tháng), cần theo dõi.

→ Cách lấy dữ liệu và định nghĩa: [Phụ lục B1](#phu-luc-b1).

---

<a id="2-nguoi-dung-moi"></a>
## 2. Người dùng mới: onboarding và D0

### 2.1 Onboarding

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| User mới (`first_open`) | 72.765 | 71.369 | 74.980 | 77.062 | 75.737 | 127.271 | 100.146 | 84.929 | 80.684 |
| Chọn trình độ (`choose_level_scr_view`) | 97,9% | 97,5% | 98,1% | 101,1% | 102,0% | 100,4% | 101,3% | 101,6% | 102,4% |
| Đi hết onboarding (`obd_feature_scr_view`) | 88,5% | 87,8% | 89,3% | 93,0% | 93,5% | 93,9% | 93,4% | 93,2% | 94,5% |
| — Android | 87,0% | 84,6% | 84,6% | 88,8% | 89,0% | 89,7% | 88,3% | 88,7% | 89,3% |

**Nhận xét:**
- Tỷ lệ đi hết onboarding tăng từ 88,5% lên 94,5%, cao hơn hẳn cuối 2025 (77–88%).
- Không bước nào bị rơi bất thường. **Onboarding không phải điểm nghẽn.**

**Theo market (T3 → T9/2026):**

| Market | User mới T3 | User mới T9 | Thay đổi | Đi hết onboarding T3 | T9 |
|---|---|---|---|---|---|
| Indonesia | 23.338 | 30.849 | 🟢 +32% | 81,3% | 90,7% |
| Nhật | 19.323 | 18.062 | −6,5% | 97,7% | ~100% |
| Việt Nam | 6.942 | 6.787 | −2% | 90,1% | 91,7% |
| Đài Loan | 6.181 | 4.582 | 🔴 −26% | 94,0% | 92,6% |
| Hàn Quốc | 2.769 | 1.246 | 🔴 −55% | 92,7% | 89,5% |

**Nhận xét:**
- Biến động lớn nằm ở số lượng user mới, không nằm ở chất lượng onboarding.
- Hàn Quốc giảm hơn một nửa, Đài Loan giảm 1/4, đi ngược mục tiêu GTM KR (KR5) và Dominance TW (KR4).
- Indonesia tăng mạnh nhất cả về số lượng lẫn tỷ lệ hoàn thành.

**User mới học tiếng Nhật để làm gì (`obd_purpose_*_click`):**

| | T1 | T3 | T6 | T9 |
|---|---|---|---|---|
| Luyện thi (`obd_purpose_practice_click`) | 35,7% | 42,4% | 45,9% | 42,6% |
| Từ vựng (`obd_purpose_vocabulary_click`) | 27,2% | 24,7% | 22,5% | 25,1% |
| Giao tiếp (`obd_purpose_communicate_click`) | 15,1% | 14,0% | 12,8% | 13,1% |

**Nhận xét:** tệp user mới nghiêng dần về luyện thi (từ khoảng 36% lên 43–46%), đúng định vị exam-prep của app.

### 2.2 Đặt mục tiêu và nhắc học (thành phần Trục 0 đã ship)

| | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|
| Thấy màn đặt mục tiêu (`profile_set_goal_view`) / user mới | 1,1% | 11,0% | 24,0% | 44,8% | 40,0% | 37,4% | 38,3% |
| Đặt mục tiêu xong (`profile_set_goal_next_click` / `profile_set_goal_view`) | 80,5% | 82,4% | 83,6% | 87,6% | 86,8% | 86,1% | 86,1% |

**Nhận xét:**
- Màn đặt mục tiêu phủ khoảng 38–45% user mới, và gần như ai thấy cũng đặt xong.
- Dù vậy, D1 T7–T9 vẫn thấp hơn năm trước: đặt mục tiêu chưa đủ để kéo user quay lại.

| Nhắc học hằng ngày (CTR) | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|
| Chưa có điểm (`daily_reminder_no_score_click` / `_scr_view`) | 20,7% | 35,0% | 36,7% | 🔴 0 | 🔴 0 |
| Dưới mục tiêu (`daily_reminder_below_target_click` / `_scr_view`) | 51,5% | 42,1% | 35,6% | 🔴 0 | 🔴 0 |

**Nhận xét:**
- Khi còn chạy, nhắc học có CTR rất tốt (21–52%).
- **Từ T8 các event này về 0**, trùng giai đoạn D1 giảm. Cần dev xác nhận tính năng đã tắt hay mất tracking.

### 2.3 D0 action: user mới làm bài ngay phiên đầu

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | **9T** |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | 44,6% | 45,7% | 47,3% | 50,3% | 50,0% | 50,1% | 50,1% | 50,8% | 51,6% | **49,1%** |
| 2025 | 39,1% | 42,8% | 45,8% | 44,8% | 43,7% | 38,2% | 46,4% | 49,8% | 46,5% | 43,7% |
| Chênh (pp) | +5,5 | +2,9 | +1,5 | +5,5 | +6,3 | +11,9 | +3,7 | +1,0 | +5,1 | **+5,4** |
| Android 2026 | 42,9% | 42,3% | 43,3% | 47,4% | 47,7% | 46,9% | 47,6% | 48,8% | 49,3% | |
| iOS 2026 | 49,7% | 54,6% | 54,9% | 54,5% | 54,6% | 56,0% | 55,2% | 54,5% | 56,0% | |

**Nhận xét:**
- Tháng nào năm 2026 cũng cao hơn năm trước, và tăng đều từ 44,6% lên 51,6%.
- iOS cao hơn Android khoảng 7–12pp.
- Nếu tính thêm các hành động của Hồ sơ học tập (`test_start_click`, `predict_score_result_view_scr`), 9T/2026 lên 52,7%.
- **Ghép với mục 1.4:** user mới làm bài ngay nhiều hơn, nhưng D1 không tăng. Ngày đầu đã tốt hơn; phần thiếu là lý do để quay lại ngày hôm sau.

**Theo market (9T/2026 so với 9T/2025):**

| Market | 2025 | 2026 | Chênh | Q3/2026 so với Q3/2025 |
|---|---|---|---|---|
| Nhật | 58,0% | 57,2% | −0,8pp | −1,5pp |
| Hàn Quốc | 54,3% | 55,7% | +1,4pp | ~ |
| Đài Loan | 47,5% | 48,1% | +0,6pp | 🔴 −2,0pp |
| Indonesia | 37,2% | 46,5% | 🟢 +9,3pp | +8,4pp |
| Việt Nam | 32,1% | 42,2% | 🟢 +10,1pp | +4,1pp |

**Nhận xét:**
- Mức tăng đến gần như hoàn toàn từ Indonesia và Việt Nam.
- Nhật, Hàn, Đài Loan đi ngang. Riêng Đài Loan, thị trường Dominance, đang giảm nhẹ trong Q3.

### 2.4 User mới bắt đầu bằng tính năng nào (D0 theo module, 9T)

| Cửa vào ở phiên đầu | 2025 | 2026 | Chênh |
|---|---|---|---|
| Thi thử (`trial_exam_jlpt_*_test_start_click`) | 14,2% | **24,8%** | 🟢 +10,6pp |
| Luyện tập (`vocab_kind_start_click`, `grammar_kind_start_click`…) | 29,3% | **24,4%** | 🔴 −4,9pp |
| Hồ sơ học tập (`test_start_click`, `predict_score_result_view_scr`) | — | 9,7% (T6: 19,1%) | mới |
| Lý thuyết (`theory_*_unit_click`, `theory_*_test_click`…) | 6,5% | 6,3% | ~ |
| JFT + Đề chính thức (`jft_test_start_click`…) | 0,7% | 2,2% | +1,5pp |
| Ghi chú (`takenote_write_click`…) | 1,7% | 1,7% | ~ |
| Đề dự đoán (`predicted_exam_click`) | 1,1% | 2,0% (T6: 8,8%) | theo mùa |
| Đấu trường (`arena_exam_start`) | — | 0,2% | rất nhỏ |

**Nhận xét:**
- Thi thử đã ngang Luyện tập ở vị trí cửa vào số 1.
- Hồ sơ học tập thành cửa vào thứ ba từ T6.
- Đấu trường gần như không phải điểm đến của user mới.

### 2.5 User mới có làm xong bài đầu tiên không (completion ở D0)

| Bài (submit / start ở phiên đầu) | T1–T7/2026 | T8/2026 | T9/2026 | T8–T9/2025 | 9T: 2026 so với 2025 |
|---|---|---|---|---|---|
| Full Test (`trial_exam_jlpt_full_test_submit_click` / `_start_click`) | 33–43% | 🔴 22,3% | 🔴 21,5% | 42–43% | 34,6% / 46,2% |
| Mini Test (`trial_exam_jlpt_mini_test_*`) | 38–45% | 🔴 25,6% | 🔴 26,9% | 41% | 38,2% / 46,7% |
| Skill Test (`trial_exam_jlpt_skill_test_*`) | 55–67% | 🔴 35,4% | 🔴 46,0% | 58–59% | 56,3% / 62,4% |
| Từ vựng (`vocab_kind_submit_click` / `vocab_kind_start_click`) | 42–51% | 42,0% | 43,1% | 47% | 45,0% / 49,6% |
| Ngữ pháp (`grammar_kind_submit_click` / `grammar_kind_start_click`) | 31–40% | 30,4% | 34,3% | 35–36% | 34,6% / 39,1% |

**Nhận xét:**
- **Ba loại bài thi thử cùng sụt mạnh từ T8.** Full Test ở D0 giảm từ khoảng 40% xuống khoảng 22%, trong khi cùng kỳ 2025 vẫn giữ 42–43%.
- Đây là cú giảm bậc thang, không phải mùa vụ. Luyện tập (Từ vựng, Ngữ pháp) không bị ảnh hưởng.
- Nghi vấn chính: một thay đổi trong module Thi thử ở bản phát hành T8, có thể là cổng premium, giới hạn câu free, hoặc cách ghi nhận nộp bài.

→ Cách lấy dữ liệu, định nghĩa D0 và whitelist: [Phụ lục B2](#phu-luc-b2).

---

<a id="3-hieu-qua-tinh-nang"></a>
## 3. Hiệu quả tính năng

### 3.1 Reach: bao nhiêu % user hoạt động dùng từng tính năng (2026)

| Tính năng (event đo) | T1 | T3 | T5 | T6 | T7 | T8 | T9 | Chênh TB 9T so với 2025 |
|---|---|---|---|---|---|---|---|---|
| Có luyện/thi bất kỳ (gộp) | 38,5% | 43,7% | 48,5% | 56,4% | 51,4% | 47,7% | 49,3% | 🟢 +3,8pp |
| Luyện tập (`vocab/grammar/read/listen_kind_start_click`) | 25,7% | 28,2% | 29,3% | 29,9% | 28,1% | 26,9% | 28,4% | 🔴 −5,4pp |
| Thi thử (`trial_exam_jlpt_full/mini/skill_test_start_click`) | 16,9% | 20,7% | 23,8% | 28,5% | 25,0% | 23,4% | 24,3% | 🟢 +8,1pp |
| Hồ sơ học tập (`test_start_click`, `predict_score_result_view_scr`) | — | 2,4% | 7,6% | 18,6% | 14,2% | 12,7% | 12,5% | mới |
| Lộ trình (`basic_roadmap_click`, `express_roadmap_click`…) | 8,9% | 10,3% | 11,2% | 11,5% | 10,5% | 10,6% | 10,4% | ~ −0,2pp |
| Lý thuyết (`theory_*_unit_click`, `theory_*_test_click`, `theory_*_flc_click`) | 9,1% | 9,4% | 9,0% | 7,9% | 7,8% | 7,9% | 8,9% | ~ −0,5pp |
| Nhập môn (`beginner_*_unit_start`) | 9,4% | 7,6% | 8,2% | 7,9% | 6,9% | 4,2% | 4,4% | 🔴 −5,0pp |
| Đề dự đoán (`predicted_exam_click`, `forecast_exam_N*_click`) | 0,1% | 0,0% | 0,1% | 11,9% | 6,0% | 0,2% | 0,2% | theo mùa |
| JFT + Đề chính thức (`jft_test_start_click`…) | 3,0% | 2,3% | 2,8% | 2,6% | 2,9% | 3,2% | 3,4% | tăng nhẹ |
| Ghi chú (`takenote_write_click`, `takenote_save_click`…) | 2,1% | 2,2% | 2,0% | 2,4% | 1,8% | 1,9% | 2,1% | ~ |

**Nhận xét:**
- Tổng thể user luyện/thi nhiều hơn năm trước (+3,8pp), nhưng **cơ cấu đổi**: Thi thử tăng, Luyện tập giảm. Ra mắt tab Ngữ pháp (T5) không kéo được Luyện tập lên.
- Hồ sơ học tập là tính năng tăng nhanh nhất năm, nhờ thành màn mặc định từ T5.
- Nhập môn thấp hơn năm trước ngay từ T1. Từ T8 còn bị đếm thiếu do mất event.
- Lộ trình và Lý thuyết đi ngang.

### 3.2 Completion: user làm xong / user bắt đầu (cả năm, mọi user)

| Bài | T1 | T3 | T5 | T6 | T7 | T8 | T9 | Chênh TB 9T so với 2025 |
|---|---|---|---|---|---|---|---|---|
| Full Test (`trial_exam_jlpt_full_test_submit_click` / `_start_click`) | 44,7% | 51,6% | 52,2% | 58,4% | 50,6% | 🔴 35,1% | 🔴 34,8% | 🔴 −8,2pp (T9: −17,0) |
| Mini Test (`trial_exam_jlpt_mini_test_*`) | 51,5% | 54,2% | 56,5% | 63,2% | 60,7% | 🔴 40,1% | 🔴 42,2% | 🔴 −6,5pp |
| Skill Test (`trial_exam_jlpt_skill_test_*`) | 67,0% | 71,5% | 72,8% | 77,2% | 72,8% | 🔴 48,7% | 59,5% | 🔴 −6,9pp |
| Từ vựng (`vocab_kind_*`) | 54,8% | 59,6% | 59,9% | 63,6% | 57,9% | 55,7% | 58,7% | ~ −0,7pp |
| Ngữ pháp (`grammar_kind_*`) | 45,1% | 50,4% | 52,3% | 56,2% | 53,4% | 46,8% | 50,2% | ~ −1,2pp |
| Test Kanji lý thuyết (`theory_kanji_test_click` → `theory_kanji_test_result_scr_view`) | 51,2% | 54,1% | 52,8% | 54,5% | 53,6% | 52,9% | 54,4% | 🔴 −5,9pp |
| JFT (`jft_test_start_click` → `jft_test_submit_click`) | 62,4% | 66,0% | 65,9% | 67,2% | 62,8% | 53,1% | 55,8% | — |

**Nhận xét:**
- **Thi thử hoàn thành kém năm trước suốt cả năm** (thấp hơn 2–9pp ở T1–T7), rồi sụt sâu từ T8 (thấp hơn 15–17pp). Luyện tập gần như không đổi.
- Kết hợp mục 3.1: user vào Thi thử nhiều hơn, nhưng làm xong ít hơn. Có thể Thi thử đang hút cả những user chưa đủ trình độ hoặc chưa đủ thời gian để làm một đề dài.
- JFT cũng giảm ở T8–T9, trùng thời điểm với Thi thử.

### 3.3 Completion Thi thử theo market: cùng giảm ở cả 5 nước

| Market | Full Test T9/2025 | Full Test T9/2026 | Chênh | Từ vựng T9/2025 | Từ vựng T9/2026 |
|---|---|---|---|---|---|
| Nhật | 58,5% | 43,2% | 🔴 −15,3pp | 68,9% | 68,7% |
| Đài Loan | 54,4% | 37,5% | 🔴 −16,9pp | 75,1% | 72,1% |
| Hàn Quốc | 50,1% | 18,8% | 🔴 −31,3pp | 56,7% | 55,4% |
| Việt Nam | 48,2% | 37,6% | 🔴 −10,6pp | 51,0% | 48,0% |
| Indonesia | 46,2% | 27,1% | 🔴 −19,1pp | 46,9% | 47,9% |

**Nhận xét:**
- Full Test giảm ở **mọi** market, trong khi Từ vựng đứng yên ở mọi market.
- Cùng chiều ở 5 nước khác nhau nghĩa là nguyên nhân nằm ở sản phẩm hoặc tracking, không phải hành vi riêng của từng thị trường.
- Hàn Quốc giảm nặng nhất, chỉ còn 18,8%.

**Phủ tính năng theo market (% user hoạt động, T3 → T9/2026):**

| Market | Từ vựng | Thi thử Full | Hồ sơ học tập (`test_start_click`) | Lộ trình |
|---|---|---|---|---|
| Nhật | 26,4% → 26,1% | 20,9% → 23,5% | 1,8% → 8,5% | 6,3% → 6,7% |
| Indonesia | 15,2% → 21,9% | 17,0% → 26,6% | 1,2% → 9,6% | 1,3% → 7,6% |
| Việt Nam | 12,9% → 15,3% | 8,7% → 11,3% | 1,2% → 10,1% | 4,6% → 10,3% |
| Đài Loan | 25,9% → 23,5% | 18,1% → 14,4% | 6,2% → 16,9% | 14,9% → 17,2% |
| Hàn Quốc | 27,9% → 18,2% | 15,3% → 24,4% | 5,2% → 11,0% | 7,8% → 7,0% |

**Nhận xét:**
- Hồ sơ học tập phủ tốt nhất ở Đài Loan (16,9%) và yếu nhất ở Nhật (8,5%), dù Nhật là market lớn nhất.
- Hàn Quốc chuyển mạnh từ Từ vựng sang Thi thử, đúng market có completion Thi thử thấp nhất.
- Indonesia tăng ở mọi tính năng, khớp với mức tăng D0.

### 3.4 Hồ sơ học tập / AI dự đoán điểm

| | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|
| Bắt đầu bài xếp trình độ (`test_start_click`) | 4.340 | 6.335 | 13.707 | 46.024 | 31.841 | 25.056 | 24.283 |
| Làm xong bài (`test_result_view_scr` / `test_start_click`) | 21,1% | 45,4% | 43,5% | 46,1% | 38,0% | 35,6% | 36,4% |
| Nhận điểm dự đoán (`predict_score_result_view_scr` / `test_start_click`) | 31,2% | 27,7% | 21,2% | 22,0% | 20,8% | 17,4% | 19,2% |
| Luyện tiếp sau khi có điểm (`resume_exam_practice_click` / `predict_score_result_view_scr`) | 35,1% | 54,9% | 63,1% | 65,0% | 60,4% | 56,6% | 57,9% |
| Luyện theo gợi ý từ màn xác suất đậu (`profile_prob_practice_click` / `profile_test_prob_view_scr`) | — | 54,2% | 15,8% | 14,3% | 13,0% | 12,4% | 13,6% |
| **KPI dự đoán điểm** (`predict_score_result_view_scr` / `session_start`; mục tiêu 5%) | 0,50% | 0,67% | 1,12% | 🟡 2,54% | 1,96% | 1,36% | 1,47% |

**Nhận xét:**
- Số người bắt đầu bài test tăng gấp 10 lần từ T3 đến T6, khi Hồ sơ học tập thành màn mặc định.
- **Điểm nghẽn là bước làm xong bài test.** Chỉ 36% làm xong, và chỉ khoảng 1/5 người bắt đầu nhận được điểm dự đoán.
- **Phần sau khi có điểm hoạt động tốt:** 56–65% bấm luyện tiếp. Ngược lại, gợi ý từ màn xác suất đậu chỉ được bấm 12–16%.
- KPI chưa tháng nào đạt 5%. Tính riêng app thì đỉnh T6 là 4,01%, T9 2,28%.

### 3.5 Tab Lý thuyết

| Tab (user xem tab mỗi tháng) | T1 | T6 | T9 | Vào bài | Mở flashcard | Làm test (T9) |
|---|---|---|---|---|---|---|
| Kanji (`theory_kanji_scr_view`) | 21,4K | 30,6K | 25,9K | 61% (`theory_kanji_unit_click`) | 13% (`theory_kanji_flc_click`) | 15% (`theory_kanji_test_click`) |
| Từ vựng (`theory_vocab*_scr_view`) | 9,2K | 14,1K | 11,1K | 66% | 32% (`theory_vocab_flc_click`) | 36% (`theory_vocab_test_click`) |
| Nâng cao (`theory_advance_scr_view`) | 1,8K | 3,2K | 3,1K | 49% | — | 7% (`theory_advance_test_click`) |
| Ngữ pháp (`theory_grammar_scr_view`) | 9,1K | 14,6K | 4,9K | không đọc được (event gãy) | | |

**Nhận xét:**
- Kanji là tab lớn nhất và ổn định; khoảng 6/10 user vào bài, nhưng chỉ khoảng 1/7 làm test.
- Từ vựng có tỷ lệ dùng flashcard và test cao nhất.
- Tab Ngữ pháp không đánh giá được: số liệu gãy ở T3–T5 và T8–T9, trùng giai đoạn làm lại tab.

### 3.6 Đấu trường

| | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|
| Xem màn chính (`arena_home_view`) | 13.912 | 39.653 | 33.026 | 24.604 | 28.226 |
| Vào thi (`arena_exam_start` / `arena_home_view`) | 14,0% | 12,9% | 7,6% | không có chặng | 🔴 6,8% |
| Nộp bài (`arena_exam_submit` / `arena_exam_start`) | 62,7% | 62,7% | 62,5% | — | 🔴 44,6% |
| Bỏ giữa chừng (`arena_exam_abandon` / `arena_exam_start`) | 23,2% | 26,8% | 24,8% | — | 🔴 40,0% |
| Hết lượt → bấm nâng cấp (`arena_out_of_attempts_upgrade_tap`) | 42,1% | 47,5% | 34,2% | — | 38,0% |

**Nhận xét:**
- Màn chính có lượng xem lớn (25–40K user/tháng), nhưng tỷ lệ vào thi giảm một nửa (14% xuống 6,8%) và tỷ lệ nộp bài giảm từ 63% xuống 45%.
- Mỗi người chơi chỉ nộp khoảng 1,1 lượt/tháng.
- Điểm sáng: khi hết lượt, 34–48% bấm nâng cấp. Người chơi thật có ý định trả tiền cao.
- Đấu trường chưa đạt mục tiêu ban đầu là tăng độ đều đặn quay lại: DAU/MAU sau khi ra mắt không khác năm trước (mục 1.3).

### 3.7 Đề dự đoán

| | T6 | T7 |
|---|---|---|
| Phủ user hoạt động (`predicted_exam_click`, `forecast_exam_N*_click`) | 11,9% | 6,0% |
| Giao dịch Đề dự đoán lẻ | 1.302 | 308 |
| Giao dịch combo 12 tháng + Đề dự đoán | 210 | 105 |

**Nhận xét:**
- Đề dự đoán là đòn bẩy mùa thi hiệu quả: 1.927 giao dịch trong 2 tháng, khoảng 3,6% doanh thu năm.
- Combo hút chủ yếu khách mới.
- Tổng số đơn mùa T7 (khoảng 2.360) vẫn thấp hơn mùa T12/2025 (khoảng 2.700). Q4 cần chạy lại theo lịch thi tháng 12.

### 3.8 Ma trận tổng hợp tính năng

| | Giá trị cao (giữ chân / chuyển đổi tốt) | Giá trị trung bình | Đang có vấn đề |
|---|---|---|---|
| **Phủ rộng (≥ 20%)** | — | **Luyện tập:** cửa doanh thu số 1, completion ổn | **Thi thử:** phủ tăng nhưng completion giảm cả năm, sụt từ T8 |
| **Phủ vừa (5–20%)** | **Hồ sơ học tập:** luyện tiếp 56–65% · **Đề dự đoán:** đòn bẩy mùa thi | **Lộ trình**, **Lý thuyết:** đi ngang | **Nhập môn:** thấp hơn năm trước cả năm |
| **Phủ hẹp (< 5%)** | **Sổ điểm / Flexzone:** mùa công bố điểm | **Ghi chú**, **JFT** | **Đấu trường:** vào thi và nộp bài cùng giảm |

**Nhận xét:**
- Ưu tiên 1: sửa Thi thử, vì đây là tính năng phủ rộng nhất đang đi xuống.
- Ưu tiên 2: mở rộng Hồ sơ học tập bằng cách giảm rơi ở bài test. Có thể gợi ý Hồ sơ ngay sau khi user nộp một đề thi thử.
- Ưu tiên 3: giữ và tối ưu các điểm chạm của Luyện tập, vì đây là nguồn doanh thu lớn nhất.

→ Cách lấy dữ liệu, mapping tính năng → event: [Phụ lục A](#phu-luc-a), [Phụ lục B3](#phu-luc-b3).

---

<a id="4-monetization"></a>
## 4. Monetization

### 4.1 Phễu thanh toán trên app

| | T1 | T3 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|
| User vào màn thanh toán (`premium_payment_scr_view`) | 11.948 | 14.932 | 17.699 | 34.336 | 20.979 | 15.517 | 15.926 |
| So với cùng tháng 2025 | +63% | +54% | +75% | +68% | −3% | +2% | 🔴 −10% |
| Bỏ thanh toán giữa chừng 2026 (`dialog_payment_fail_scr_view` / `premium_payment_scr_view`) | 67,8% | 68,0% | 66,7% | 61,9% | 67,9% | 70,6% | 🔴 70,8% |
| Bỏ thanh toán giữa chừng 2025 | 64,9% | 68,1% | 63,8% | 51,6% | 52,2% | 62,7% | 58,3% |

**Nhận xét:**
- Nửa đầu năm, lượng user vào màn thanh toán tăng mạnh (+54% đến +91% so với năm trước). Từ T7 thì chững lại, T9 thấp hơn năm trước 10%.
- Tỷ lệ bỏ giữa chừng T7–T9 lên 68–71%, cao hơn cùng kỳ năm trước 8–16pp. Cần tìm hiểu lý do bỏ, ví dụ giá, phương thức thanh toán hay lỗi store.

### 4.2 Điểm chạm dẫn tới mua

**Màn khóa nội dung theo nguồn (`unlock_scr_view` → `unlock_upgrade_click`):**

| Nguồn | % lượt xem màn khóa (T9) | Tỷ lệ bấm nâng cấp (T1 → T9) |
|---|---|---|
| Luyện tập (`practice_*`, `premium_practice_click`…) | 68,7% | 39,8% → 39,2% |
| Thi thử (`full_test`, `mini_test`, `skill_test`) | 16,9% | 43,9% → 46,5% |
| Lý thuyết (`theory_*`) | 11,2% | 40,1% → 37,1% |
| Lộ trình | 0,8% | 50,0% → 55,4% |

**Nhận xét:**
- Luyện tập tạo ra khoảng 2/3 lượt chạm paywall, và tỷ trọng này còn tăng trong năm.
- Thi thử có tỷ lệ bấm nâng cấp cao hơn Luyện tập.

**Nghe và Đọc (100% khóa với user free):**

| | T1 | T3 | T6 | T9 |
|---|---|---|---|---|
| Bấm Nghe ở trang chủ (`home_listen_click`) | 17,3K | 19,4K | 28,2K | 20,1K |
| Màn khóa từ Nghe → bấm nâng cấp | 46,3% | 48,8% | 48,9% | 46,0% |
| Bấm Đọc ở trang chủ (`home_read_click`) | 16,8K | 19,6K | 28,7K | 22,0K |
| Màn khóa từ Đọc → bấm nâng cấp | 37,5% | 39,2% | 40,8% | 36,4% |

**Nhận xét:** Nghe là điểm chạm paywall chuyển đổi tốt nhất trong nhóm luyện tập (46–52%). Mỗi tháng có khoảng 20K user bấm Nghe, nên đây là nơi đáng thử tối ưu ưu đãi.

### 4.3 Tỷ lệ chọn gói trên màn Premium theo market

CTR = `premium_package_click` / `premium_scr_view`.

| Market | T1 | T3 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|
| Indonesia | 25,5% | 25,1% | 24,5% | 27,8% | 20,6% | 18,4% | 19,8% |
| Nhật | 16,0% | 19,5% | 21,5% | 23,9% | 17,5% | 19,4% | 17,8% |
| Đài Loan | 14,8% | 15,0% | 17,9% | 19,7% | 15,7% | 16,5% | 14,8% |
| Hàn Quốc | 14,9% | 11,6% | 22,4% | 18,3% | 13,5% | 13,9% | 14,4% |
| Việt Nam | 15,1% | 17,0% | 18,5% | 16,6% | 13,6% | 13,0% | 13,9% |

**Nhận xét:**
- Mọi market đạt đỉnh trong mùa thi T5–T6 rồi giảm về T9.
- Việt Nam thấp nhất và giảm đều từ T5.
- Màn Premium được xem nhiều hơn nhưng tỷ lệ bấm chọn gói thấp hơn. Cần làm mới ưu đãi ngoài mùa thi.

### 4.4 Phương thức thanh toán và lý do mua

| Phương thức (trên app) | T1 | T3 | T6 | T9 |
|---|---|---|---|---|
| Store (`premium_payment_store_click`) | 53,7% | 48,6% | 49,2% | 49,4% |
| Chuyển khoản (`premium_payment_bank_click`) | 22,9% | 29,7% | 29,7% | 30,8% |
| Mã code (`premium_payment_code_click`) | 23,5% | 21,6% | 21,1% | 19,8% |

**Nhận xét:** chuyển khoản tăng từ khoảng 23% lên khoảng 31% và giữ ổn định. Doanh thu ngoài store ngày càng quan trọng, nên đo lường cần dựa vào Power BI thay vì event mua trên store.

| Lý do mua (khảo sát sau mua, 9T) | Tỷ trọng |
|---|---|
| Mở khóa đề thi (`survey_after_purchase_openexam`) | 35,0% |
| Mở khóa luyện tập (`survey_after_purchase_openpractice`) | 24,1% |
| Bỏ quảng cáo (`survey_after_purchase_removeads`) | 12,6% |
| Mở lộ trình (`survey_after_purchase_openroadmap`) | 9,6% |
| Tạo động lực (`survey_after_purchase_motivation`) | 6,1% |
| Học offline (`survey_after_purchase_offline`) | 6,0% |
| Mở lý thuyết (`survey_after_purchase_opentheory`) | 3,7% |

**Nhận xét:**
- Người mua trả tiền để làm đề và luyện tập; hai lý do này chiếm khoảng 60%.
- Cơ cấu ổn định qua các tháng. Lý do mở đề thi cao nhất ở T6 (38,1%).

### 4.5 Đơn hàng theo loại gói

| Gói | T1 | T3 | T5 | T6 | T7 | T8 | T9 | 9T |
|---|---|---|---|---|---|---|---|---|
| 12 tháng | 859 | 1.156 | 986 | 1.707 | 1.283 | 1.485 | 1.426 | 10.838 |
| 3 tháng | 180 | 386 | 500 | 456 | 181 | 251 | 445 | 3.083 |
| Trọn đời | 126 | 155 | 143 | 217 | 222 | 173 | 156 | 1.452 |
| Đề dự đoán lẻ | 0 | 0 | 0 | 1.302 | 308 | 0 | 0 | 1.611 |
| Combo 12 tháng + Đề dự đoán | 0 | 0 | 0 | 210 | 105 | 1 | 0 | 316 |
| JFT | 79 | 87 | 79 | 123 | 102 | 93 | 109 | 842 |

**Nhận xét:**
- Gói 12 tháng là trụ cột, chiếm khoảng 60% đơn.
- Gói 3 tháng tăng mạnh ở T3–T5 và T9, thường là user mua sát kỳ thi.
- JFT bán đều 80–120 đơn/tháng, là một tệp khách riêng.

→ Cách lấy dữ liệu: [Phụ lục B4](#phu-luc-b4).

---

<a id="5-hieu-qua-action"></a>
## 5. Hiệu quả action product

### 5.1 Tổng quan 53 action T1–T9

| Kết quả | Số action | Tỷ lệ |
|---|---|---|
| 🟢 Đạt | 9 | 17% |
| 🟡 Đạt một phần | 3 | 6% |
| 🔴 Không đạt | 9 | 17% |
| Hoàn thành nhưng không có KPI kết quả | 8 | 15% |
| Không đo được / thiếu event / chưa có verdict | 11 | 21% |
| Chưa triển khai / đang làm / hủy | 13 | 25% |

**Nhận xét:**
- Chỉ 21/53 action (40%) có kết quả đo được, và trong số đó khoảng một nửa đạt.
- Nút thắt lớn nhất là **đo lường**: nhiều action không có KPI kết quả hoặc thiếu event ngay từ đầu.

### 5.2 Theo trục chiến lược

| Trục | Số action | Đạt / đo được | Chưa triển khai | Ghi chú |
|---|---|---|---|---|
| Trục 0: giữ chân người học (P0 chiến lược) | 10 | 🔴 1 / 5 | 4 | Yếu nhất, dù là ưu tiên số 1 |
| Monetization | 15 | 🟢 2 / 7 (+2 một phần) | 1 | Nơi có nhiều action thắng nhất |
| Nội dung và chất lượng | 15 | 🟢 4 / 5 | 1 | Tỷ lệ đạt cao nhất |
| Thị trường TW, KR, ID | 4 | 1 / 3 (+1 một phần) | 0 | |
| Chiều sâu sản phẩm (AI, Hồ sơ, Lý thuyết) | 6 | 1 / 1 | 2 | |
| Hạ tầng và tracking | 3 | — | 0 | |

**Nhận xét:**
- Phân bổ công sức đang ngược với chiến lược: trục được xếp P0 có ít action thành công nhất và nhiều action chưa làm nhất.
- Monetization và nội dung chiếm hơn một nửa số action.

### 5.3 Action thắng và action không đạt

| | Action | Kết quả chính |
|---|---|---|
| 🟢 | Tăng giá 10% (T1) | Giá trị đơn trung bình 901,9K → 1.049,2K; JP, KR giữ được giá |
| 🟢 | Màn thanh toán mới, A/B (T1) | Android bản v3 tốt hơn có ý nghĩa |
| 🟢 | Kiểm duyệt khoảng 4.000 audio (T1) | Tỷ lệ đánh giá < 4 sao Luyện nghe: TW 20,4% → 15,1%, KR 27,2% → 18,4% |
| 🟢 | Fine-tune giải thích TW (T5) | CSAT TW 4,33 → 4,48 |
| 🟢 | Hồ sơ học tập thành màn mặc định (T5) | % user có điểm dự đoán 4,5% → 9,6% |
| 🟡 | Đề dự đoán lên app (T6) | T6 CR +46% YoY; cả mùa T6–T7 CR +11,6%, doanh thu +34% |
| 🟡 | Flexzone (T8) | Khoảng 400 chứng chỉ (gấp 4); chưa quy được doanh thu |
| 🟡 | Mở free N4/N5 cho KR (T8) | Doanh thu KR/ngày +70%; D1 user mới 13,2% → 25,0% (mẫu nhỏ) |
| 🔴 | Đấu trường (T4) | Mục tiêu tăng độ đều đặn quay lại không đạt; vào thi và nộp bài cùng giảm (mục 3.6) |
| 🔴 | Khóa luyện tập MM/KR/TH (T4), khóa giải thích câu khó TW (T4) | Không tăng CR |
| 🔴 | Sự kiện biết điểm (T1), sự kiện sinh nhật (T7) | CR 1,11% → 0,81%; tham gia 0,64% (mục tiêu ≥ 30%) |
| 🔴 | Cải thiện Hồ sơ học tập (T3) | Hoàn thành bài xếp trình độ 46% < 50% |

**Nhận xét:**
- Action thắng đều nằm ở giá, thanh toán, mùa thi và chất lượng nội dung.
- Action thua có điểm chung: khóa thêm nội dung, hoặc tổ chức sự kiện không gắn với việc học.

### 5.4 Có trong kế hoạch / chiến lược nhưng chưa làm

| Việc | Lần dời | Ảnh hưởng |
|---|---|---|
| **Daily Mission, Streak, Error Notebook** (P0 chiến lược Q2) | Chưa ship | 🔴 Lệch chiến lược, trực tiếp liên quan D1 và DAU/MAU |
| Zone tăng điểm (kho lỗi) | T5 → T6 → T9 → gộp vào Premium Plus | Trục 0 |
| AI Companion / AI Tutor | T6, T9 → Migii Sensei (launch 05/10) | Ngoài kỳ báo cáo |
| Cá nhân hóa lộ trình | T7 → T9 "xem lại ưu tiên" | Trục 0 |
| Bỏ đăng nhập để mua | T4 | CR TW/US |
| Phòng thi ảo | Hủy T6, T8 mới ở bước research | |
| Cải thiện audio | T8 → Q4 | |

**Nhận xét:** hầu hết việc bị dời đều thuộc nhóm giữ chân người học. Đây là lý do trực tiếp nhất khiến D1 và DAU/MAU không thay đổi trong năm.

→ Danh sách đầy đủ 53 action: [Phụ lục E](#phu-luc-e). Cách chấm: [Phụ lục B5](#phu-luc-b5).

---

<a id="6-doi-thu"></a>
## 6. So sánh đối thủ

Số liệu Sensor Tower (doanh thu store ước tính, không gồm web và chuyển khoản), so cùng kỳ 01/01–10/08 năm 2025 và 2026.

### 6.1 Theo thị trường

| Market | Migii: doanh thu store YoY | Share của Migii trong nhóm (2025 → 2026) | Đối thủ đáng chú ý | 🚦 |
|---|---|---|---|---|
| Hàn Quốc | −21,2% (DL −22,5%) | 9,5% → 4,9% | 회독JLPT 45,9%, **JLPT Plus 33,8%** (mới), 일단공부 14,9% | 🔴 |
| Đài Loan | +53,9% (DL +42,0%) | 67,2% → 56,8% (vẫn #1) | **JLPT Plus 24,5%** (mới), MOJiTest 17,5% | 🟡 |
| Nhật | +31,1% (DL +32,0%) | 77,9% trong nhóm đã đo | MOJiTest 19,3% (nhóm chưa có Bunpo, Chopin) | 🟢 |
| Hồng Kông | −3,5% | 73,8% → 65,2% | JLPT Plus 14,7% (mới) | 🟡 |

**Nhận xét:**
- JLPT Plus là đối thủ mới nguy hiểm nhất: chỉ sau khoảng 11 tháng đã chiếm 1/3 doanh thu nhóm ở Hàn và 1/4 ở Đài Loan.
- Hàn Quốc là thị trường Migii yếu nhất và đang yếu đi, trong khi cả nhóm tăng +53%.
- Đài Loan tăng tốt nhưng chưa tới mục tiêu x2 và đang mất share.

### 6.2 Sản phẩm, giá và giữ chân

| | Migii | JLPT Plus | MOJiTest | 회독JLPT |
|---|---|---|---|---|
| Mô hình bán | Subscription (KR: 1 năm ₩44.900–50.900) | **Mua 1 lần, dùng trọn đời** (₩29.900–59.900) | Mua lẻ theo nội dung | App trả phí (tăng giá $12,99 → $24,99) |
| Điểm mạnh nổi bật | Đề thi, dự đoán điểm, đa thị trường | SRS từ vựng / Kanji theo đường cong quên | Đề mô phỏng của giáo viên | Cập nhật gần như hằng tuần |
| D1 / D7 (ước tính) | 21,8% / 6,1% (2026) | — | 25,9% / 10,1% (2025) | — |
| Rating | 4,62–4,67 | 4,7 | 3,7 | 4,6 |

**Nhận xét:**
- Ở Hàn, giá mua đứt của JLPT Plus bằng khoảng giá 1 năm Premium của Migii.
- Đối thủ thắng đúng ở mảng ôn từ vựng lặp lại (SRS / Error Notebook), là mảng Trục 0 của Migii đã lên kế hoạch nhưng chưa ship.
- Rating không phải điểm yếu của Migii.

### 6.3 Xu hướng sản phẩm của đối thủ năm 2026

| Đối thủ | Động thái |
|---|---|
| JLPT Plus | SRS từ vựng, phát âm bản xứ; mở rộng sang TW, HK, VN |
| MOJiTest | Đổi tên app 3 lần, chuyển sang "đề mô phỏng của giáo viên", có khóa học 1-1 |
| 회독JLPT | 25–29 phiên bản đến T8, ASO tiếng Hàn liên tục |
| Bunpo | Đẩy quảng cáo Google, Meta, KOC tại Indonesia; DL tại KR +321% |
| 烧饼日语 / Chopin | Định vị lại thành "trợ lý luyện thi" có AI giải thích |

**Nhận xét:** thông điệp của đối thủ đang hội tụ về AI giải thích lỗi sai, chấm điểm và SRS từ vựng. Migii Sensei (launch 05/10) đi đúng hướng này, nhưng cần ôn từ vựng lặp lại để cạnh tranh trực diện với JLPT Plus.

→ Nguồn, độ phủ dữ liệu đối thủ và phần còn thiếu: [Phụ lục B6](#phu-luc-b6).

---

<a id="7-khuyen-nghi"></a>
## 7. Đối chiếu chiến lược và khuyến nghị Q4

### 7.1 Đối chiếu chiến lược

| Chiến lược | Mục tiêu | Thực tế 9T | 🚦 |
|---|---|---|---|
| JLPT = Cash Cow, bảo vệ | Giữ #1, tăng doanh thu | +17,5% YoY, 90,4% target; giữ #1 ở JP, TW, HK | 🟡 |
| Trục 0: giữ chân người học | D1 ≥ 22%, D30 Android ≥ 2,5%, DAU/MAU ≥ 9% | D1 khoảng 19,5%, DAU/MAU 6,61%; Retention Bundle chưa ship | 🔴 |
| KR4: Dominance Đài Loan | Doanh thu TW x2 | Store +54%; user mới T3 → T9 −26%; D0 Q3 −2pp | 🟡 |
| KR5: GTM Hàn Quốc | SOV 2,4% → 8% | Doanh thu store −21%; user mới −55%; share 4,9% | 🔴 |
| NSM leading | DAU/MAU ≥ 10% | 6,61% | 🔴 |

**Nhận xét:**
- JLPT đang làm tốt vai trò mang doanh thu, nhưng nền tảng giữ chân và hai thị trường mở rộng (KR, TW) đều chưa đạt.
- ⚠️ **Cảnh báo lệch chiến lược:** kế hoạch Q4 hiện chưa có action nào thuộc Trục 0 gắn với D1, D30 hay DAU/MAU.

### 7.2 Khuyến nghị Q4

Deadline: Chris chốt.

| # | Action | Owner | OKR / chỉ số | Ưu tiên |
|---|---|---|---|---|
| 1 | Tìm nguyên nhân completion Thi thử sụt từ T8: tách theo phiên bản app, free/premium, kiểm tra cổng premium và event `trial_exam_jlpt_*_test_submit_click`. Sửa nếu là lỗi sản phẩm | PM JLPT + Dev JLPT | Completion Full Test về ≥ 50% (mức 2025); D1 | P0 |
| 2 | Xác nhận `daily_reminder_*` tắt hay mất tracking từ T8; bật lại nếu đang tắt | PM JLPT + Dev JLPT | D1, DAU/MAU | P0 |
| 3 | Quyết định đưa tối thiểu Streak / Daily Mission vào JLPT trong Q4, song song mùa thi tháng 12 | Chris | Trục 0: D1 ≥ 22%, DAU/MAU ≥ 9% | P0 |
| 4 | Hồ sơ học tập: rút ngắn hoặc chia nhỏ bài xếp trình độ, cho xem điểm sớm hơn; gợi ý Hồ sơ ngay sau khi nộp một đề thi thử | PM JLPT | KPI dự đoán điểm 5% | P1 |
| 5 | Giảm bỏ thanh toán giữa chừng (68–71%): khảo sát lý do bỏ, kiểm tra lỗi store theo market | PM JLPT + Marketing | CR | P1 |
| 6 | Ưu đãi ngoài mùa thi ở điểm chạm mạnh (màn khóa Nghe, Thi thử) để kéo lại CTR chọn gói | Marketing + PM | CR, doanh thu T10–T11 | P1 |
| 7 | Hàn Quốc: thử gói mua 1 lần / gói theo kỳ thi ngang giá JLPT Plus, ASO tiếng Hàn | Marketing KR + PM | KR5 | P1 |
| 8 | Sửa tracking: `premium_payment_scr_view` thiếu source, `read_kind_start_click` / `listen_kind_start_click` mất từ T9, tab Ngữ pháp, `beginner_alphabet_unit_*` | Dev JLPT | Đo lường | P1 |
| 9 | Đặt KPI kết quả cho mọi action trước khi làm (40% đo được → mục tiêu ≥ 80%) | PM JLPT | Đo lường | P1 |
| 10 | Đấu trường: cải thiện bước vào thi (6,8%) và nộp bài (45%), hoặc giảm đầu tư nếu Q4 không cải thiện | PM JLPT | Entry rate, completion | P2 |

**Nhận xét:** 3 việc P0 tập trung vào giữ chân người học (Trục 0). Nhóm P1 xử lý điểm nghẽn chuyển đổi, thị trường Hàn Quốc và đo lường.

---

<a id="phu-luc"></a>
## Phụ lục

<a id="phu-luc-a"></a>
### Phụ lục A. Định nghĩa chỉ số và tên event

| Thuật ngữ | Định nghĩa |
|---|---|
| User hoạt động (MAU app) | User Android + iOS có `user_engagement` hoặc `screen_view` trong tháng. Không tính web |
| DAU/MAU | DAU trung bình các ngày trong tháng / MAU tháng |
| Reach | User dùng tính năng / MAU app cùng tháng |
| Completion | User làm xong / user bắt đầu, cùng tháng |
| D0 action | User mới (`first_open`) có ít nhất 1 action trong whitelist WL_CORE ngay phiên đầu / số `first_open` |
| KPI dự đoán điểm | User `predict_score_result_view_scr` / user `session_start` |
| Bỏ thanh toán giữa chừng | User `dialog_payment_fail_scr_view` / user `premium_payment_scr_view` |
| YoY | So với cùng tháng 2025 |

**Mapping tính năng → event:**

| Tính năng | Event bắt đầu / dùng | Event hoàn thành |
|---|---|---|
| Luyện tập | `vocab_kind_start_click`, `grammar_kind_start_click`, `read_kind_start_click`, `listen_kind_start_click` | `*_kind_submit_click` |
| Thi thử | `trial_exam_jlpt_full_test_start_click`, `trial_exam_jlpt_mini_test_start_click`, `trial_exam_jlpt_skill_test_start_click` | `trial_exam_jlpt_*_test_submit_click` |
| Lý thuyết | `theory_(kanji\|vocab\|vocabulary\|grammar\|advance)_unit_click`, `theory_*_test_click`, `theory_*_flc_click` | `theory_*_test_result_scr_view` |
| Lộ trình | `basic_roadmap_click`, `express_roadmap_click`, `roadmap_get_started_click`, `roadmap_continue_click` | — |
| Hồ sơ học tập | `test_start_click` | `test_result_view_scr` → `predict_score_loading_view_scr` → `predict_score_result_view_scr` → `resume_exam_practice_click` |
| Nhập môn | `beginner_*_unit_start` | `beginner_*_unit_finish` |
| Đề dự đoán | `predicted_exam_click`, `forecast_exam_N[1-5]_click` | — |
| Đấu trường | `arena_home_view` → `arena_exam_start` | `arena_exam_submit` (bỏ: `arena_exam_abandon`) |
| JFT / Đề chính thức | `jft_test_start_click`, `official_(full\|listen)_test_start_click` | `jft_test_submit_click` |
| Ghi chú | `takenote_write_click`, `takenote_save_click`, `takenote_add_explanation_click` | — |
| Onboarding | `first_open` → `lfo_scr_view` → `obd_scr_view` → `obd_source_scr_view` → `obd_purpose_scr_view` → `choose_level_scr_view` → `noti_permission` → `obd_feature_scr_view` | |
| Thanh toán | `premium_scr_view` → `premium_package_click` → `premium_payment_scr_view` → `premium_payment_(store\|bank\|code)_click` | `in_app_purchase` (chỉ store) |

**Whitelist D0 (WL_CORE):** Luyện tập start/submit, Thi thử start/submit, `trial_exam_full_result_scr_view`, Lý thuyết unit/test/flashcard, JFT, Đề chính thức, `arena_exam_start` / `arena_exam_submit`, `predicted_exam_click`, `forecast_exam_N[1-5]_click`, `takenote_(write|save|add_explanation)_click`. Hồ sơ học tập (WL_LP) và Nhập môn (WL_BEGIN) tính riêng. Regex đầy đủ ở spec v2, mục A7.

<a id="phu-luc-b1"></a>
### Phụ lục B1. Cách lấy dữ liệu — Kết quả tổng
- **Doanh thu, user, CR, ARPPU:** Power BI chốt 06/10. Nguồn: [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]], báo cáo marketing tháng. Target: file metric quý (T1–T6) và yearly plan bản tháng 7 (T7–T9).
- **D1/D7/D30/TOS/Rating:** file metric sản phẩm chính thức (`q-metrics` Q1, Q2, báo cáo quý Q3). T9 chưa có.
- **DAU/MAU, MAU app:** GA4 Data API: `dims=yearMonth,platform` và `dims=date,platform`, `metrics=activeUsers`, lọc `eventName*=(user_engagement|screen_view)`, chỉ Android + iOS. DAU/MAU = DAU trung bình / MAU, không dùng `dauPerMau` của GA4.
- **CSAT:** file CSAT T1–T7, T8, T9.

<a id="phu-luc-b2"></a>
### Phụ lục B2. Cách lấy dữ liệu — Người dùng mới và D0
- **Onboarding:** GA4 `dims=yearMonth,platform,eventName` (8 event onboarding). Theo market: thêm `country`.
- **D0 action:**
  - Tử số: GA4 `dims=yearMonth,platform,newVsReturning`, lọc `eventName` theo whitelist, lấy dòng `newVsReturning = new`.
  - Mẫu số: `first_open` theo `yearMonth × platform`.
  - Cách này chỉ đếm phiên đầu tiên của ngày D0, nên thấp hơn D0 đầy đủ khoảng 4%. Đã kiểm tra bằng cách chính xác (`date = firstSessionDate`) trên 9 ngày mẫu: 93,6–97,3%, trung bình 95,7%. Độ lệch ổn định, nên so xu hướng và YoY được.
- **D0 theo module, completion D0, D0 theo market:** cùng cách, thêm `eventName` hoặc `country`.
- File raw: `_raw/E43-E45_*.csv`, `E46`, `E47`, `E48`. Query nguyên văn: `_raw/pull-1-queries.md`.

<a id="phu-luc-b3"></a>
### Phụ lục B3. Cách lấy dữ liệu — Tính năng
- **Reach:** GA4 `dims=yearMonth,platform,eventName`, `metrics=activeUsers,eventCount`, regex theo mapping ở Phụ lục A. Mẫu số là MAU app.
- **Completion:** cùng query, user hoàn thành / user bắt đầu. GA4 không lọc được đồng thời platform và event, nên completion tính trên mọi platform (gồm web). Web chiếm phần nhỏ.
- **Theo market:** thêm `country`, mẫu số là MAU hoạt động của từng country.
- **Hồ sơ học tập:** dùng event đã verify qua code (`test_start_click` là bước bắt đầu).
- **Đấu trường, tab Lý thuyết:** GA4 theo tháng.
- File raw: `_raw/E01`, `E50`, `E51`, `E52`, `E55`, `E56`, `E18`. Query: `_raw/pull-2-queries.md`.

<a id="phu-luc-b4"></a>
### Phụ lục B4. Cách lấy dữ liệu — Monetization
- **Phễu thanh toán, CTR, Nghe/Đọc, phương thức, lý do mua:** GA4 `dims=yearMonth,platform,eventName` (+ `country`, + `customEvent:source` cho màn khóa).
- **Đơn hàng theo gói:** purchase-history 2026 đã làm sạch (dedupe `order_id`, GMT+7).
- File raw: `_raw/E07…E58`. Query: `_raw/pull-3-queries.md`.

<a id="phu-luc-b5"></a>
### Phụ lục B5. Cách chấm action
- Nguồn: action log Q1, Q2, Q3, báo cáo quý Q3, plan Q2 và Q4.
- Chấm theo KPI gốc của action. Có 4 action được chấm lại: Đấu trường, Đề dự đoán, Flexzone, Free N4/N5 KR.
- Đối với action thiếu số, so trước/sau bằng GA4, có kiểm soát mùa thi và so YoY.

<a id="phu-luc-b6"></a>
### Phụ lục B6. Nguồn dữ liệu đối thủ
- Sensor Tower crawl ngày 12/08/2026: dữ liệu đến 10/08/2026, gồm KR, TW, JP, HK.
- **Chưa có:** số đối thủ ở VN (JLPT Test) và ID (Bunpo), T8 (từ 11/08) và T9. Script crawl bổ sung đã sẵn (`crawl-jlpt-competitors-2026-10.js`), chờ Chris chạy trên trình duyệt đã đăng nhập.
- Share là share trong nhóm app đã đo, không phải toàn ngách. Doanh thu chỉ tính store, nên share thực tế của Migii cao hơn.
- Chi tiết: `part-4-competitors.md`.

<a id="phu-luc-c"></a>
### Phụ lục C. Cảnh báo dữ liệu

**Tracking:**
1. `read_kind_start_click` và `listen_kind_start_click` gần như mất từ T9 (Android), trong khi submit vẫn giữ. Completion Đọc/Nghe T9 bị thổi phồng, không dùng.
2. `beginner_alphabet_unit_start` / `beginner_alphabet_unit_finish` gần như mất từ T8, nên Nhập môn T8–T9 bị đếm thiếu.
3. Tab Ngữ pháp: `theory_grammar_unit_click` gãy ở T3–T5 và T8–T9 (rơi xuống 180–1.411 user), nên không đánh giá được tab này.
4. `daily_reminder_(no_score|below_target|above_target)_*` không có dữ liệu từ T8. Chưa rõ tính năng bị tắt hay mất event.
5. `premium_payment_scr_view` không có `source`, nên không gán được đơn hàng theo tính năng.
6. `premium_scr_view` năm 2025 chưa bắn đầy đủ (Android đến T10/2025, iOS T1–T5/2025), nên CTR chọn gói không so YoY được.
7. `roadmap_finish_scr_view` không tin cậy (iOS bị thổi phồng). `roadmap_day_start_click` chỉ bắn trên web, nên không đo Lộ trình ở D0.
8. `profile_test_prob_view_scr` bắn mỗi câu trên Android, nên chỉ đếm user. Tỷ lệ ở T3 không dùng.
9. `in_app_purchase` chỉ gồm giao dịch store, không gồm chuyển khoản, mã code, web. Doanh thu lấy từ Power BI.

**Phạm vi và nguồn:**
10. Traffic web nghi là bot (China T6: 43K, T8: 50K; Singapore T3, T6; Hong Kong T9: 36K). Mọi chỉ số chính dùng số app-only nên không bị ảnh hưởng.
11. Funnel onboarding 2025 thiếu 3 bước trước T8/2025, nên chỉ so YoY được `first_open`, `lfo_scr_view`, `obd_scr_view`, `choose_level_scr_view`. Tỷ lệ onboarding có thể vượt 100% do user cũ mở lại màn.
12. KPI dự đoán điểm theo GA4 tháng (T8: 1,36%) khác số 3,58% trong báo cáo cũ (12/09), do khác mẫu số và nguồn.
13. Số user theo tháng là tổng 2 platform, có thể đếm trùng khoảng 1%.
14. Hàn Quốc Q3/2025 (D0 theo market) chỉ có Android.

<a id="phu-luc-d"></a>
### Phụ lục D. Số tham khảo từ BigQuery (chỉ T8–T9, không dùng để kết luận cả năm)

BigQuery JLPT chỉ có dữ liệu từ 05/08/2026, nên các số dưới đây **chỉ để tham khảo và verify**.

| Chỉ số | Giá trị | Ghi chú |
|---|---|---|
| D1 T8 tự tính / chính thức | 20,40% / 19,51% | Tự tính cao hơn khoảng 0,9pp |
| D7 T8 tự tính / chính thức | 5,76% / 5,26% | Cao hơn khoảng 0,5pp |
| D1 / D7 T9 tự tính | 19,43% / 5,74% | Sau khi trừ độ lệch: khoảng 18,5% / 5,2% |
| D30 Android T8 tự tính | 1,72% | Số chính thức thường thấp hơn |
| D1 so với baseline theo tính năng (T8–T9) | Hồ sơ học tập 2,19x · Lý thuyết 1,83x · Thi thử 1,73x · Luyện tập 1,64x | Tương quan, không phải nhân quả |
| Người mua dùng trước khi mua so với người không mua | Hồ sơ học tập 3,32x · Lộ trình 2,32x · Luyện tập 1,32x · Thi thử 0,85x | Tương quan |
| Tính năng dùng ngay trước lần mua đầu | Luyện tập 39,7% · Lộ trình 17,5% · Thi thử 14,3% · Hồ sơ học tập 13,9% | Trong nhóm người mua có dùng tính năng |

<a id="phu-luc-e"></a>
### Phụ lục E. Scorecard đầy đủ 53 action

| Tháng | Action | Trục | KPI | Kết quả | Trạng thái | 🚦 |
|---|---|---|---|---|---|---|
| T1 | Kiểm duyệt ~4.000 audio | Content-Quality | Giảm tỉ lệ <4 sao Luyện nghe KR, TW | TW 20,39%→15,09%; KR 27,22%→18,42% | Đạt | 🟢 |
| T1 | Sửa lỗi tồn giải thích KR + TW | Content-Quality | Hoàn thiện | Xong 18/01 (KR), 31/01 (TW) | Hoàn thành (chỉ output) | 🟢 |
| T1 | Cải thiện ngôn ngữ App KR + TW | Market TW-KR-ID | Tăng feature adoption core | CSAT TW 4,27→4,33; KR 4,20→4,23 (không đo adoption) | Đạt | 🟢 |
| T1 | Gán nhãn cá nhân hóa câu hỏi | Trục 1 Depth | Hoàn thiện | Xong 10/3, đã lên DB | Hoàn thành (chỉ output) | 🟢 |
| T1 | Thay đổi FlexZone (luồng chuyển đổi) | Monetization | Tăng CR | Không thấy khác biệt CR | Không đo được | ⚪ |
| T1 | A/B test màn Payment | Monetization | Tăng CR | Android v3 tốt hơn có ý nghĩa; iOS chờ sửa icon | Đạt | 🟢 |
| T1 | A/B test tăng giá 10% | Monetization | Tìm mốc giá | AOV 901.880→1.049.165; JP, KR tăng được | Đạt | 🟢 |
| T1 | Thay ngữ pháp nguồn Bunpro | Content-Quality | Giảm rủi ro pháp lý | Đang trao đổi luật sư | Không đo được | ⚪ |
| T1 | Sự kiện biết điểm | Monetization | Tăng CR | CR 1,11%→0,81%; 1 user áp mã | Không đạt | 🔴 |
| T2 | AI dự đoán điểm | Trục 1 Depth | Tăng tỉ lệ hoàn thành test | Thiếu event | Thiếu event | ⚪ |
| T2 | Hồ sơ học tập v1 | Trục 0 Retention | Tăng Retention | Thiếu event | Thiếu event | ⚪ |
| T2 | Bộ đề JLCT (web) | Market TW-KR-ID | Tăng doanh thu Indo | 1 đơn / 302 traffic | Không đạt | 🔴 |
| T2 | Sửa giải thích KR + TW (đợt 2) | Content-Quality | Hoàn thiện | — | Không đo được | ⚪ |
| T2 | Đánh giá độ chính xác đề dự đoán T12/2025 | Content-Quality | Hoàn thiện | — | Hoàn thành (chỉ output) | 🟢 |
| T2 | Số tài khoản chuyển khoản MM + TW | Monetization | Tăng CR thị trường mục tiêu | TW đã bỏ CK; MM không khác biệt | Không đo được | ⚪ |
| T2 | Event Ramadan Indo | Market TW-KR-ID | Tăng CR Indo | CR +40–50% nhưng doanh thu không tăng, không quy được cho event | Không đo được | ⚪ |
| T3 | Module tạo Đề thi thử | Content-Quality | Hoàn thiện | Đang triển khai (chuyển kỳ) | Đang triển khai | ⚪ |
| T3 | Fine-tune dịch giải thích tiếng Hàn | Content-Quality | Giảm review xấu | Chuyển T4 | Đang triển khai | ⚪ |
| T3 | Module tạo Đề dự đoán | Monetization | Hoàn thiện | Chuyển T5–T6 | Đang triển khai | ⚪ |
| T3 | Cải thiện Hồ sơ học tập (AI xác suất đạt mục tiêu) | Trục 0 Retention | Tăng Retention | Hoàn thành placement 46% < Roadmap ~50% | Không đạt | 🔴 |
| T4 | Đấu trường JLPT (publish 06/05) | Trục 0 Retention | Tăng stickiness WAU/MAU (action log) · +10% Retention (plan Q2) | Log ghi Đạt theo tiến độ. Đo lại: DAU/MAU T5–T9 so cùng kỳ −0,31→+0,21pp; D30 YoY dao động −8,8%→+5,5%; reach arena_home 11–13% MAU; T9 chặng 1 đạt 35,9% KPI lượt thi | Không đạt | 🔴 |
| T4 | Khóa luyện tập MM/KR/TH (A/B) | Monetization | +5% CR KR, TH | Không có ý nghĩa thống kê | Không đạt | 🔴 |
| T4 | Fine-tune tool giải thích tiếng Hàn | Content-Quality | Tăng CSAT KR (trước 4,2) | CSAT tiếng Hàn T8 79,4% (n=68) so với T1–T7 84,7% | Không đạt | 🔴 |
| T4 | Bỏ Login để Purchase | Monetization | Tăng CR TW, US | — | Chưa triển khai | ⚪ |
| T4 | Khóa giải thích câu khó TW | Monetization | +5% CR TW | Không tăng CR; tracking mất từ 27/4 | Không đạt | 🔴 |
| T4 | Responsive Web | Infra-tracking | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 |
| T5 | Learning Profile thành màn mặc định + gộp placement Roadmap | Trục 0 Retention | Tăng % user có điểm dự đoán | 4,52%→9,63% | Đạt | 🟢 |
| T5 | Công nghệ gen đề thi | Content-Quality | Hoàn thành | Gen được toàn bộ dạng | Đạt | 🟢 |
| T5 | Fine-tune giải thích TW | Content-Quality | Tăng CSAT TW | CSAT TW 4,33→4,48 | Đạt | 🟢 |
| T5 | Dashboard / daily report hành vi user | Infra-tracking | Hoàn thành | Daily report trên repo | Hoàn thành (chỉ output) | 🟢 |
| T5 | Cải thiện giao diện Web JLPT | Infra-tracking | Hoàn thành | Chưa đạt yêu cầu, chuyển cùng đề dự đoán web | Chưa có verdict | ⚪ |
| T5 | Tab Ngữ pháp (thay nội dung bị gỡ) | Content-Quality | Hoàn thành | Đúng hạn | Đạt | 🟢 |
| T6 | Đề dự đoán lên App (combo, bỏ bán lẻ) | Monetization | +25% CR thị trường chính | CR T6 2,57% vs 1,76% (+46% YoY). Cả mùa T6+T7: CR 2,22% vs 1,99% (+11,6%), doanh thu +34%. Đơn đề DĐ ~2.360 (lẻ 2.030 + combo 332) < T12/2025 ~2.700 | Đạt một phần | 🟡 |
| T6 | Module ôn lý thuyết | Trục 1 Depth | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 |
| T6 | Làm + tải đề dự đoán trên Web | Monetization | Hoàn thành | Hoàn thành | Hoàn thành (chỉ output) | 🟢 |
| T6 | Phòng thi ảo | Monetization | +10% CR tuần sát thi | Hủy: không đủ value | Hủy | ⚪ |
| T6 | Thêm điểm chạm paywall Arena/LP, sửa luồng thi | Monetization | — | Không có KPI, không có kết quả | Chưa có verdict | ⚪ |
| T6 | AI Companion (chatbot) | Trục 1 Depth | +10% TOS | — | Chưa triển khai | ⚪ |
| T6 | Zone tăng điểm (luyện câu hay sai) | Trục 0 Retention | Tăng stickiness | — | Chưa triển khai | ⚪ |
| T7 | Event sinh nhật (wrapped + vòng quay) | Trục 0 Retention | Tăng engagement | Tham gia 0,64% (≥30%); sticky 1,75% (≥25%) | Không đạt | 🔴 |
| T7 | Chuẩn bị đề dự đoán T12 | Monetization | ≥2.700 đơn (Q4) | Đang triển khai | Đang triển khai | ⚪ |
| T7 | Xử lý bản quyền đề thi (gen lại nghe JLPT/JFT, xóa ngữ pháp) | Content-Quality | — | Hoàn thành | Hoàn thành (chỉ output) | 🟢 |
| T7 | UI/UX dạng nhiều câu con, chuyển phần thi thử | Content-Quality | Tăng TOS | Hoàn thành, không đo | Không đo được | ⚪ |
| T7 | Cá nhân hóa lộ trình học/thi dài ngày | Trục 0 Retention | Tăng tỉ lệ luyện tập & làm test | Không có trong action T7 thực tế; T9 ghi "review lại độ ưu tiên"; không thấy event mới | Chưa triển khai | ⚪ |
| T8 | Báo cáo học tập 3 tầng (kèm Flexzone) | Trục 1 Depth | Tăng tỉ lệ luyện tập | View báo cáo 30% lượt submit; CR sang paywall 10,5% (1 đơn); ~400 chứng chỉ duyệt | Đạt | 🟢 |
| T8 | Flexzone (dữ liệu điểm thật, biết điểm) | Monetization | Tăng doanh thu giai đoạn biết điểm | ~400 chứng chỉ (×4 kỳ trước); doanh thu T8 +17,0% YoY chủ yếu sau biết điểm; click paywall trong Flexzone chỉ 1–3 user/tháng | Đạt một phần | 🟡 |
| T8 | Cải thiện chất lượng audio nghe | Content-Quality | Tăng TOS | Thiếu nhân sự AI | Chưa triển khai | ⚪ |
| T8 | Mở free N4/N5 thị trường KR | Market TW-KR-ID | Tăng retention KR | Revenue KR/ngày +70%; D1 user mới N4/N5 13,2%→25,0% (p≈0,06); engagement dưới seasonal | Đạt một phần | 🟡 |
| T8 | Đấu trường: chế độ phòng thi ảo | Trục 0 Retention | Tăng retention | Mới ở bước Research | Chưa triển khai | ⚪ |
| T9 | Zone tăng điểm (kho lỗi hay sai) | Trục 0 Retention | Cải thiện điểm dự đoán | Không có event mới trong T9 | Chưa triển khai | ⚪ |
| T9 | AI Tutor / Migii Sensei | Trục 1 Depth | Tăng engagement | ai_sensei_* ≤8 user (test nội bộ); launch 05/10 | Chưa triển khai | ⚪ |
| T9 | Đấu trường chặng 1 (vận hành) | Trục 0 Retention | ≥4.000 lượt thi | 1.436 lượt (35,9%); arena_exam_start 1.933 user, submit 862 (45%) | Không đạt | 🔴 |
| T9 | Cải thiện UI/UX theo feedback | Content-Quality | Tăng TOS | Không có bằng chứng triển khai | Chưa có verdict | ⚪ |

### Phụ lục F. File và nguồn
- Spec dữ liệu: `2026-10-06-jlpt-raw-data-spec.md` (v2).
- Dữ liệu raw theo schema chuẩn: `_raw/*.csv`. Query log: `_raw/pull-1/2/3-queries.md`.
- Bảng tổng hợp: `pull-1-d0-lp.json`, `pull-2-features.json`, `pull-3-monetization-onboarding.json`, `part-1-3-data.json`, `part-4-competitors-data.json`.
- Review báo cáo cũ: `2026-10-07-review-prior-reports.md`.

## Related
- [[STRATEGY_4M_2026-2028]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-Q4-JLPT-plan]] · [[sop-feature-effectiveness-ytd]] · [[2026-10-06-hsk-feature-effectiveness-t1-t9]]
