---
title: "Đánh giá hiệu quả tính năng Migii HSK — T1→T9/2026"
date: 2026-10-06
role: product
product: migii-hsk
source: GA4 Data API (property HSK, stream app iOS + Android, 01/01–30/09/2026) · BigQuery `migii-hsk.analytics_283900292` (07/08–30/09/2026) · data/raw/purchase-history-2024-06_2026-10.xlsx · báo cáo marketing tháng
tags: [hsk, feature-effectiveness, analysis, ytd-2026]
---

# Đánh giá hiệu quả tính năng Migii HSK — T1→T9/2026

**Kỳ đánh giá:** 01/01 → 30/09/2026 (9 tháng)
**Đơn vị phân tích:** chỉ tính **user chủ động trên app** (iOS + Android). Đã loại user chỉ nhận thông báo, gỡ app, cập nhật app/OS và stream web (xem Phụ lục B).
**File đi kèm:**
- [[2026-10-06-hsk-feature-effectiveness-t1-t9.xlsx]]: 20 sheet số liệu theo tháng.
- `2026-10-06-hsk-feature-effectiveness-t1-t9.html`: dashboard biểu đồ, có phụ lục phương pháp.

Báo cáo cùng khung với [[2026-10-06-topik-feature-effectiveness-t1-t9]] để so sánh được hai sản phẩm.

---

## Executive Summary

**Migii HSK 2026 là sản phẩm ôn thi có lãi nhưng không lớn lên.** Sau 9 tháng, app có thêm nhiều user mới nhưng thói quen học không tăng, chuyển đổi giảm so với cùng kỳ, và HSK nhiều khả năng **không đạt Gate 1 (Q4/2026)** của Depth Pilot.

**Tình hình T1–T9/2026**

| Mảng | Số chính | Đánh giá |
|---|---|---|
| Quy mô | MAU app 66,9K (T9), +11% từ T1; user mới +57% | 🟢 |
| Thói quen | DAU/MAU **5,9%**, đi ngang 9 tháng, thấp hơn T9/2025 (6,25%). **61% MAU chỉ mở app 1 ngày/tháng** | 🔴 North Star ≥10% |
| Giữ chân | D30 cohort T8 **1,54%** so với ngưỡng Gate 1 **2,5%**. Nhóm chọn HSK1–6 ở onboarding đã đạt 2,1–3,5%; **Beginner 1,08%** và nhóm không chọn level 1,25% (cộng lại 63% user mới) kéo cả cohort xuống | 🔴 |
| Doanh thu | Lũy kế **2.065M** (33% mục tiêu). T9 273M = 39% mục tiêu 700M/tháng. CR 1,12%, giảm 0,33pp so với cùng kỳ | 🔴 |
| Ai trả tiền, vì sao | Người mua trả tiền để **ôn thi**: Đề + Luyện tập = 53% lý do mua. Gói vĩnh viễn chiếm ~80% doanh thu. MIA có trong 32% đơn, nhưng số user dùng AI đang giảm | 🟡 |
| Đo lường | 4 lỗi tracking P0 (nguồn vào màn thanh toán, trạng thái premium, event mua). Một số chỉ số độ sâu trước T6–T7 không so sánh được | 🔴 |

**Ba kết luận chính**
1. **Vấn đề retention nằm ở người mới bắt đầu, không phải toàn app.** User có mục tiêu thi giữ chân gần đạt Gate. Beginner hub (T6) phủ 26–36% MAU nhưng không kéo được nhóm này lên. Ngày đầu là đòn bẩy rẻ nhất: user mới nộp một đề ngay ngày cài có D1 30,8%, so với 19,1% ở user không nộp.
2. **Doanh thu đến từ nhóm ôn thi chuyên sâu, nhưng Home mới v2.3.45 lại đẩy nhóm này xuống.** Người mua dùng Lộ trình, HSKK, Đề HSK 3.0 nhiều gấp hơn 3 lần người không mua. Một phần chênh lệch này có thể do người mua tập trung ở HSK3+. Sau v2.3.45, reach các tính năng này giảm 44–63%. CR T9 vẫn đi ngang, nên chưa chứng minh được thiệt hại doanh thu.
3. **9 tháng qua chủ yếu ship tính năng theo campaign, chưa có hệ thống giữ chân.** Đấu trường, Đề dự đoán (142 đơn/9 tháng), Trung thu tạo traffic nhưng không tạo đơn bền. Retention System (Daily Quest, Streak) được chiến lược đặt ở Q2 nhưng đến nay chưa triển khai.

**Cần BO quyết định**
- **Cách chấm Gate 1:** dùng D30 nguồn nào, có chấm theo phân khúc level không. Nếu không đạt, có chấp nhận gia hạn pilot tới **Gate 1b cuối Q2/2027** (D30 ≥2,0%, DAU/MAU ≥7%, Me/Re ≤30%) thay vì dừng không?
- **Mục tiêu 2027 mới** thay cho mục tiêu 2026 đặt trên nền sai (D7 35%, CR 6–8%). Đề xuất: DAU/MAU 8%, CR ≥1,5%, doanh thu khoảng 3,9 tỷ (+36%). Các mức này ⚠️ thấp hơn STRATEGY.
- **Tỷ lệ nguồn lực** giữa Beginner/HSK1 (phần lớn user mới, ít trả tiền) và ôn thi HSK2–4 (nguồn tiền chính).
- **Mô hình giá:** tiếp tục dựa vào gói vĩnh viễn, hay thử gói 12 tháng/subscription và gói Starter.

**Làm ngay trong Q4/2026**
1. A/B đưa lại entry Thi thử, Đề HSK 3.0, Lộ trình, Tài liệu lên Home cho user HSK2+, trước 3 đợt thi Q4.
2. Onboarding: đưa user vào hoàn thành 1 bài ngắn đúng level ngay ngày đầu; không để trống level.
3. Sửa 4 lỗi tracking P0; thêm `onboarding_level` cố định để đo retention theo level.
4. Bắt đầu Streak và ôn từ theo lịch (SRS), thay Beginner hub bằng learning tools trong [[2026-Q4-product-hsk]].
5. Ngừng bán lẻ Đề dự đoán; giới hạn 2–3 mốc sale/tháng.

**Hướng 2027:** thói quen học là ưu tiên đầu; AI chấm Nói/Viết theo chuẩn HSK 3.0 là điểm khác biệt (bắt buộc từ cấp 2–3, áp dụng từ 13/12/2026); ôn thi là dòng tiền. Chi tiết ở mục **G**: scorecard đầy đủ, phản biện các kết luận, roadmap theo quý, danh sách việc dừng/giảm, và số liệu bổ sung ở G5.

---

## TL;DR

| # | Kết luận | Bằng chứng chính |
|---|---|---|
| 1 | **Luyện Nghe/Đọc và Thi thử là phần lõi về quy mô**, ổn định cả 9 tháng, nhưng không phải nơi ra tiền | Practice adoption 34% (T1) → 44–46% (T3–T8). Nghe 25 → 36% MAU, Thi thử 25–31%. Lift người mua chỉ 1,2–1,6x. Survey sau mua: Đề thi + Luyện tập = **53%** lượt chọn lý do mua |
| 2 | **Tiền nằm ở nhóm "ôn thi chuyên sâu" có reach nhỏ**: Lộ trình, HSKK, Đề HSK 3.0, Viết, Ngữ pháp, Tài liệu | Lift người mua **2,5–3,4x** (Lộ trình 3,41 · HSKK 3,29 · Đề HSK 3.0 3,12). W1 retention **55–57%** (toàn app 36,1%). Reach mỗi tính năng chỉ 4–13% MAU |
| 3 | **Home mới v2.3.45 (10/9) đẩy traffic từ nhóm ra tiền sang nhóm Lý thuyết** 🔴 | T8 → T9: Thi thử 31,2 → 21,3%, Đề HSK 3.0 13,4 → 5,4%, Tài liệu 12,3 → 4,6%, Lộ trình 9,9 → 5,5%. Ngược lại Từ vựng 11,7 → 24,2%, Ngữ pháp 4,7 → 7,9%. Lộ trình đã giảm từ T8 (15,9 → 9,9%) |
| 4 | **Beginner hub (T6) phủ rộng nhất nhưng giữ chân kém nhất** 🔴 | Reach 26–36% MAU; 51–62% user onboarding chọn Beginner. **W1 42,6% (thấp nhất)**, lift người mua **0,93** (duy nhất <1). User mới dùng hub ngày 0: D1 18,9% so với 21,3% của user không dùng |
| 5 | **Các tính năng theo campaign tạo traffic nhưng không tạo đơn bền** | Đề dự đoán: reach 29,5% (T8), **142 đơn trong 9 tháng (3,3%)**, doanh thu Prediction T9 đạt 12,9% KPI, đã tắt 14/9. Đấu trường HSK 3.0: CR mã ARENA60 2,01% (mục tiêu 3%). Trung thu: 57 lượt quay ≈ 57 đơn |
| 6 | **AI chưa chứng minh được giá trị dù gói MIA chiếm 32% đơn** | Đơn có MIA: 1.177/3.667 (không tính 586 dòng quà `mia_custom`). Nhưng AI chấm viết giảm 190 → 78 user/tháng, AI HSKK ~500 user/tháng, lý do mua "AI" trong survey giảm 97 → 57. Đơn MIA giảm từ 152 (T2) xuống 106–124 (T4–T7), KPI +10M/tháng không đạt. Gói lượt AI bán lẻ chỉ có 6–19 đơn/tháng |
| 7 | **KPI cấp sản phẩm không dịch chuyển sau 9 tháng** 🔴 | DAU/MAU **5,8–6,1%** cả 9 tháng (North Star ≥10%). Phút/MAU 14–19. Doanh thu T9 **273M = 39% mục tiêu 700M/tháng**; lũy kế T1–T9 2.065M. Retention System (Daily Quest, Streak) chưa triển khai |

> 🔎 **Mục G** có đánh giá độc lập của Senior PM: scorecard chỉ số 2026, 10 vấn đề cần cải thiện, phản biện các kết luận trong báo cáo, và **khuyến nghị 2027** (North Star mới, roadmap theo quý, Gate 1b, danh sách dừng/giảm). **G5** bổ sung số liệu tự query từ một đánh giá độc lập thứ hai: D30 theo level onboarding (HSK1–6 đạt 2,1–3,5%, Beginner 1,08%), 61,3% MAU chỉ dùng 1 ngày/tháng, D30 kênh paid so với organic, người mua "ngủ" sau khi mua, và hiệu chỉnh baseline D1 Beginner.

**Ưu tiên Q4:**
1. Đưa lại entry Thi thử, Đề HSK 3.0, Lộ trình, Tài liệu lên Home cho user HSK2+ (A/B), trước 3 đợt thi Q4.
2. Kéo HSKK/Viết/Lộ trình tới đúng tệp HSK3–4: đây là nhóm có lift và W1 cao nhất.
3. Thay Beginner hub bằng learning tools trong [[2026-Q4-product-hsk]], đặt mục tiêu W1 Beginner ≥ mức toàn app.
4. Làm Retention Bundle (Daily Quest/Streak): chiến lược đặt ở Q2, đến cuối Q3 vẫn chưa có.
5. Sửa tracking P0: `source` paywall, `is_premium`, event mua.

---

## 0. Bối cảnh & nguồn dữ liệu

> **Tóm tắt:**
> - Xu hướng T1–T9 lấy từ GA4 (app iOS + Android, chỉ user chủ động). Phân tích sâu lấy từ BigQuery, chỉ có từ 07/08. Đơn hàng lấy từ purchase-history, doanh thu lấy từ báo cáo marketing.
> - MAU tăng 11% nhờ user mới (+57%), nhưng DAU/MAU đứng yên 5,8–6,1%. Doanh thu lũy kế 2.065M, đạt 33% mục tiêu.

| Hạng mục | Chi tiết |
|---|---|
| Xu hướng T1–T9 | **GA4 Data API** (`ga4_run_report`, product=hsk), cộng 2 stream app `Migii HSK` (iOS) + `Migii HSK Android`. BigQuery chỉ có từ **07/08/2026**, nên không dùng BQ cho T1–T7 |
| Phân tích sâu T8–T9 | **BigQuery** `migii-hsk.analytics_283900292`: retention theo tính năng, lift người mua, user mới, phân khúc level |
| Đơn hàng | `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet HSK (dedupe theo `order_id`, 01/01–30/09/2026; nhóm SKU theo [[2026-10-06-hsk-upsell-renewal]]) |
| Doanh thu | [[2026-Q1-HSK-marketing]], [[2026-04-marketing-migii-hsk]] … [[2026-09-marketing-migii-hsk]] |
| Đánh giá đã có (dùng lại kết luận) | [[2026-08-26-hsk-de-du-doan-evaluation]], [[2026-09-15-hsk-version-comparison-v2344-v2345]], [[2026-09-23-hsk-vocab-v2347-vs-v2346]], [[2026-09-28-hsk-cr-drop-v2345-root-cause]], [[2026-09-28-hsk-premium-entry-flow-by-feature-level]], [[2026-09-30-hsk-vong-quay-trung-thu-evaluation]], [[2026-09-21-hsk-q4-planning-data-brief]] |
| Action log | [[2026-Q1-hsk-action-converted]], [[2026-H1-hsk-action-converted]], [[2026-Q3-hsk-action-converted]] |

### Phần dùng lại và phần tính mới

| Nội dung | Dùng lại (nguồn) | Tính mới trong báo cáo này |
|---|---|---|
| MAU, DAU/MAU, reach, độ sâu, completion, phễu premium, survey T1–T9 | – | ✅ GA4 Data API |
| Retention W1, lift người mua, user mới D0, phân khúc T9 | – | ✅ BigQuery 07/08–30/09 |
| Đơn hàng theo nhóm SKU | Taxonomy SKU từ [[2026-10-06-hsk-upsell-renewal]] | ✅ Đếm lại theo tháng từ purchase-history |
| Doanh thu tháng | [[2026-Q1-HSK-marketing]], báo cáo marketing T4–T9 | – |
| D1/D7/D30 internal T1–T6, CR theo level | [[2026-09-21-hsk-q4-planning-data-brief]] | – |
| Đề dự đoán (completion, số đề/user) | [[2026-08-26-hsk-de-du-doan-evaluation]] | Reach, W1, lift, số đơn |
| v2.3.45 (D0→D1), nguyên nhân CR giảm | [[2026-09-15-hsk-version-comparison-v2344-v2345]], [[2026-09-28-hsk-cr-drop-v2345-root-cause]], [[2026-09-28-hsk-premium-entry-flow-by-feature-level]] | Reach T8 → T9 theo tính năng |
| Module Từ vựng v2.3.47 | [[2026-09-23-hsk-vocab-v2347-vs-v2346]] | – |
| Vòng quay Trung thu | [[2026-09-30-hsk-vong-quay-trung-thu-evaluation]] | – |
| KPI Đấu trường HSK 3.0 (CR ARENA60) | [[2026-Q1-hsk-action-converted]] | Reach, W1, lift |

### Nền tảng theo tháng

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| **MAU chủ động (app)** | 60.528 | 45.997 | 62.606 | 61.398 | 61.128 | 68.918 | 67.969 | **70.774** | 66.940 |
| DAU trung bình | 3.503 | 2.774 | 3.681 | 3.730 | 3.625 | **4.204** | 3.971 | 4.086 | 3.963 |
| **DAU/MAU** | 5,8% | 6,0% | 5,9% | 6,1% | 5,9% | 6,1% | 5,8% | 5,8% | 5,9% |
| New users | 20.456 | 17.813 | 30.153 | 28.571 | 26.320 | 34.361 | 33.306 | 37.266 | 32.020 |
| Phút engagement/MAU/tháng | 15,5 | 14,0 | 17,5 | 18,3 | **18,7** | 17,4 | 16,8 | 16,5 | 16,2 |
| Practice adoption (% MAU) | 34,1% | 36,1% | 44,6% | 43,9% | 42,6% | 46,2% | **46,3%** | 44,7% | 38,6% |
| Doanh thu (triệu VND) | 165,2 | 218,7 | 245,5 | 224,2 | 194,5 | 230,1 | 241,9 | 271,6 | **273,0** |
| Tổng đơn (purchase-history, không gồm quà `mia_custom`) | 327 | 370 | 397 | 368 | 312 | 395 | 401 | **599** | 498 |

- **MAU tăng 11% (T1 → T9) nhờ new user (+57%), nhưng DAU/MAU đứng yên ở 5,8–6,1%** suốt 9 tháng. Tăng trưởng hiện đến từ việc đổ thêm user mới chứ không phải từ việc user cũ dùng nhiều hơn.
- Doanh thu lũy kế T1–T9 là **2.064,7M**, tương đương **33%** của mục tiêu 700M/tháng × 9 tháng trong [[migii-hsk-strategy-2026]]. Đơn T8–T9 tăng là do Đề dự đoán và gói MIA, giá trị đơn trung bình giảm (xem A5).
- Web có thêm 2–6K MAU/tháng, không tính trong báo cáo này.

> 📝 **Ghi chú dữ liệu (bảng nền tảng)**
> - **T2 thấp nhất** (MAU 46K, DAU 2,8K): Tết Nguyên đán, không phải lỗi đo.
> - **Practice adoption T9 giảm 6pp**: Home mới v2.3.45 (10/9) đẩy entry luyện tập xuống. Xem A1.
> - **Tổng đơn không gồm `mia_custom`**: đây là dòng quà/cấp tay lượt AI, không phải đơn bán. Xem A5.

---

## A. Tính năng lõi: xu hướng T1→T9

### A1. Reach (% MAU chủ động)

> **Tóm tắt:**
> - Nghe, Đọc, Thi thử là nhóm có reach lớn và ổn định (20–36% MAU) suốt T3–T8.
> - T9 dịch chuyển mạnh sau Home mới v2.3.45: Từ vựng ×2, Ngữ pháp tăng; Thi thử giảm 32%; Đề HSK 3.0, Tài liệu, Lộ trình giảm 44–63%.
> - Beginner hub (T6) phủ 26–36% MAU, Đề dự đoán (T8) phủ 29,5% ngay tháng đầu. Đấu trường chạy theo mùa.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Xu hướng |
|---|---|---|---|---|---|---|---|---|---|---|
| **Nghe** | 25,2 | 27,0 | 33,7 | 33,3 | 32,4 | 35,9 | 36,0 | 34,1 | 29,8 | ↗ rồi ↘ T9 |
| **Thi thử** | 26,2 | 24,9 | 30,0 | 30,9 | 31,0 | 30,6 | 30,3 | 31,2 | **21,3** | 🔴 −10pp T9 |
| **Đọc** | 19,8 | 21,0 | 26,5 | 25,8 | 24,8 | 27,1 | 26,9 | 26,9 | 21,2 | ↘ T9 |
| **Từ vựng** | 16,0 | 16,5 | 19,5 | 18,8 | 18,1 | 15,1 | 12,8 | 11,7 | **24,2** | ↘ rồi ×2 T9 (module mới) |
| Beginner hub | – | – | – | – | – | 28,6 | **35,8** | 33,3 | 25,8 | mới (T6) |
| Đề dự đoán | – | – | – | – | – | – | – | **29,5** | 19,3 | mới (T8), tắt 14/9 |
| Giải thích câu hỏi | 13,4 | 13,3 | 15,5 | 15,1 | 15,2 | 16,3 | 16,3 | 15,6 | 12,2 | → |
| Hán tự | 10,0 | 10,3 | 12,2 | 11,8 | 11,6 | 13,3 | 12,4 | 10,3 | 8,8 | ↘ từ T7 |
| **Lộ trình** | 12,5 | 12,4 | 15,1 | 14,6 | 14,3 | **16,4** | 15,9 | 9,9 | **5,5** | 🔴 −66% từ đỉnh |
| **Tài liệu** | 11,8 | 11,3 | 14,3 | 14,1 | 13,4 | 15,4 | 14,9 | 12,3 | **4,6** | 🔴 −70% từ đỉnh |
| **Đề HSK 3.0** | – | 7,7 | 11,8 | 12,6 | 12,4 | 13,2 | 13,1 | **13,4** | **5,4** | 🔴 −60% T9 |
| Đấu trường / Thi online | 5,7 | 8,8 | 15,8 | 17,9 | **19,8** | 10,7 | 6,0 | 6,0 | 6,2 | theo mùa |
| Ngữ pháp | 4,9 | 4,8 | 5,6 | 5,4 | 5,1 | 5,3 | 5,1 | 4,7 | **7,9** | ↗ T9 |
| Viết | 4,4 | 4,3 | 6,4 | 6,7 | 6,4 | 6,3 | 6,1 | 6,4 | 5,2 | → |
| HSKK (Nói) | 4,2 | 3,9 | 4,7 | 4,4 | 4,1 | 3,9 | 4,0 | 4,7 | 5,1 | → |

**Đọc bảng:**
- **Nhóm luyện thi (Nghe, Đọc, Thi thử) ổn định suốt T3–T8**, đúng với định vị "luyện thi HSK". Practice adoption cao nhất ở T6–T7 (46%), khi Beginner hub đưa user mới vào luyện tập sớm hơn.
- **T9 có một cú dịch chuyển lớn** do Home mới v2.3.45 (10/9) và module Từ vựng v2.3.47:
  - Lý thuyết được đưa lên trên: Từ vựng tăng gấp đôi (11,7 → 24,2%), Ngữ pháp +3,2pp.
  - Các entry ôn thi bị đẩy xuống: Thi thử −9,9pp, Đề HSK 3.0 −8pp, Tài liệu −7,7pp, Lộ trình −4,4pp.
  - Theo [[2026-09-15-hsk-version-comparison-v2344-v2345]], D0→D1 tăng 5,3pp. Nhưng nhóm bị giảm reach lại là nhóm có lift người mua cao nhất (xem A6).
- **Lộ trình giảm từ T8**, trước v2.3.45: lượt bấm tab Lộ trình giảm từ 13,2K xuống 6,9K user (T7 → T8). Thời điểm này trùng việc Đề dự đoán chiếm vị trí tab (`home_tab_forecast_click` xuất hiện từ T8).
- **Đấu trường / Thi online chạy theo mùa:** đỉnh T3–T5 (Đấu trường HSK 3.0 + "Minh Kinh Bác Học"), sau đó chỉ còn ~6% vì Thi online chỉ mở vài đợt (29–31/8, 12–18/9).

> 📝 **Ghi chú dữ liệu (bảng reach)**
> - **Từ vựng, Hán tự, Ngữ pháp đo bằng event cấp bài** (vào bài, làm test, flashcard), không dùng `theory_*_scr_view`. Lý do: từ v2.3.45, các event `theory_*_scr_view` bắn ngay khi mở tab Lý thuyết, kể cả khi user chưa vào bài. Nếu dùng chúng, reach T9 sẽ bị thổi lên (ví dụ `theory_vocab_scr_view` T9: 23,8K user so với 7,2K ở T8).
> - **Từ vựng T9 ×2 có một phần do đo thêm hành động mới.** Module Từ vựng v2.3.47 thêm các event chưa từng có: xem chi tiết từ, bấm từ, lọc, đánh dấu trạng thái, Flip card, Shooter. Các hành động này đều cần vào danh sách từ, nên vẫn là user thật. Nhưng so với T1–T8 sẽ không hoàn toàn cùng thước đo.
> - **Thi thử không tính `trial_exam_scr_view`**: event này chỉ là màn landing của tab.
> - **Beginner hub T1–T5 ghi "–"**: chỉ có 25–68 user/tháng, là nhiễu trước khi ra mắt (T6).

### A2. Độ sâu và tần suất

> **Tóm tắt:**
> - Phần lớn tính năng giữ 10–13 event/user/tháng. HSKK sâu nhất (23–33). Beginner hub nông nhất (2–2,5).
> - Độ sâu Thi thử giảm từ T7, Ngữ pháp từ T6 là do **sửa lỗi tracking**, không phải user dùng ít đi. Từ vựng T9 bị thổi phồng do spam màn Shooter.
> - Mỗi user chỉ dùng một tính năng 1,2–1,8 ngày/tháng. Chưa tính năng nào tạo được thói quen dùng hằng ngày.

**Event/user/tháng** (chỉ các tính năng không bị lỗi tracking):

| Tính năng | T1 | T3 | T5 | T7 | T9 | Nhận xét |
|---|---|---|---|---|---|---|
| HSKK | 28,9 | 31,0 | 33,3 | 28,4 | 22,7 | Sâu nhất (mic, chấm điểm), giảm ở T9 |
| Đọc | 13,3 | 12,2 | 12,4 | 12,0 | 11,9 | → |
| Nghe | 12,6 | 11,8 | 12,0 | 11,5 | 11,1 | → |
| Lộ trình | 13,1 | 12,1 | 11,9 | 10,2 | 11,6 | ↘ nhẹ |
| Hán tự | 11,7 | 12,2 | 12,4 | 10,8 | 10,0 | ↘ |
| Giải thích câu hỏi | 13,9 | 11,1 | 11,1 | 9,3 | 10,1 | ↘ |
| Viết | 9,1 | 7,6 | 8,0 | 6,7 | 7,5 | ↘ |
| Đề dự đoán | – | – | – | – | 4,6 | T8: 5,1 |
| Tài liệu | 4,8 | 4,5 | 4,3 | 4,8 | 5,2 | → |
| Beginner hub | – | – | – | 2,5 | 2,0 | Rất nông: chủ yếu bấm 1–2 nút rồi rời |
| ⚠️ Thi thử | 58,4 | 48,2 | 49,9 | 15,4 | 13,4 | Giảm do sửa lỗi tracking, không phải dùng ít đi (xem ghi chú) |
| ⚠️ Ngữ pháp | 47,7 | 52,8 | 44,6 | 4,7 | 4,4 | Như trên |
| ⚠️ Từ vựng | 12,8 | 12,9 | 12,8 | 11,9 | 46,9 | T9 tăng do spam event màn Shooter (xem ghi chú) |

> 📝 **Ghi chú dữ liệu (bảng độ sâu): vì sao Thi thử giảm từ T7, Ngữ pháp giảm từ T6**
> - **Nguyên nhân:** event "xem màn hình" được ghi trong hàm vẽ lại giao diện `build()`. Mỗi lần màn hình vẽ lại (chuyển câu, đồng hồ đếm giờ chạy, cuộn trang), app bắn thêm 1 event. Hai event bị lỗi chiếm 90–95% số event của mỗi tính năng:
>   - Thi thử: `trial_exam_full_doing_scr_view` (màn làm đề, file `exam_question_page.dart`).
>   - Ngữ pháp: `theory_gram_unit_scr_view` (màn bài ngữ pháp, file `theory_grammar_detail_page.dart`).
> - **Bản sửa:** commit `9c5d4d65` "KB-3199 event tracking" trong repo `migii_hsk_flutter` chuyển log sang `initState()`, mỗi lần mở màn chỉ ghi 1 event. Commit này ghi ngày 07/07/2026 trên `develop`, muộn hơn ngày phát hành hai version bên dưới; có thể code đã sửa trên nhánh release trước. Cần Tech xác nhận.
> - **Thời điểm hết lỗi theo GA4** (event/user):
>   - Ngữ pháp: v2.3.29 là 75 (iOS) / 30 (Android) → **từ v2.3.30** còn 3–4. v2.3.30 lên tháng 6 nên độ sâu giảm từ T6.
>   - Thi thử: v2.3.29 là 83 (iOS) / 21 (Android) → **từ v2.3.34** còn ~2. v2.3.34 phủ rộng tháng 7 nên giảm hẳn từ T7.
>   - iOS bị nặng hơn Android vì màn hình vẽ lại nhiều hơn.
> - **Hành vi thật gần như không đổi:**
>   - Thi thử: reach giữ ~30% MAU (T3–T8), tỷ lệ nộp đề ổn định 55–58%, số lần nộp/user 1,9–2,0 (T8: 1,8; T9: 1,7).
>   - Ngữ pháp: reach đi ngang ~5% MAU.
> - **Không so được kể cả khi bỏ event lỗi**, vì T6 có thêm event mới (`trial_exam_full_start_click`, `trial_exam_full_result_ans_click`, `theory_gram_unit_click`). Đánh giá hai tính năng này bằng reach và completion, không dùng độ sâu.
> - **Thi thử T1 còn bị đội thêm** bởi `trial_exam_full_result_scr_view` (15 event/user ở v2.3.20–2.3.23), cũng do ghi log trong `build()`.
> - **Từ vựng T9 (46,9):** màn Shooter (v2.3.47–2.3.50) ghi `theory_vocab_shooter_scr_view` trong `build()`. Animation bàn phím làm màn hình vẽ lại mỗi frame (~16ms), nên app bắn event liên tục. Chi tiết: [[2026-09-29-hsk-shooter-event-spam-root-cause]].

**Tần suất:** tính trên GA4 theo ngày, mỗi user chỉ dùng một tính năng **1,2–1,8 ngày/tháng**. Toàn app trung bình ~1,95 ngày/tháng. Không tính năng nào đang tạo thói quen dùng hằng ngày. Cao nhất là Từ vựng/Hán tự/Ngữ pháp ở T9 (1,7–1,8 ngày).

### A3. Completion (user hoàn thành / user bắt đầu)

> **Tóm tắt:**
> - Luyện tập và đề full ổn định ở 49–58%. Lộ trình dừng ở 35–38%, Đề nâng cao 26–28%.
> - HSKK thi thử tăng từ ~20% lên 32–35% từ T8, trùng thay đổi luồng chấm AI.
> - Từ vựng test T9 thấp do mất event kết quả, không phải giảm thật.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Nghe (start → submit) | 54,5 | 50,6 | 51,2 | 52,5 | 52,0 | 48,7 | 49,0 | 49,0 | 48,9 |
| Đọc | 57,0 | 55,7 | 56,6 | 56,7 | 57,5 | 56,2 | 55,7 | 55,2 | 54,8 |
| Viết | 65,7 | 66,7 | 66,2 | 68,8 | 68,0 | 69,7 | 63,9 | 63,1 | 66,4 |
| Viết → bấm AI chấm | 72,8 | 37,4 | 28,4 | 48,6 | 49,5 | 48,4 | 51,1 | 42,8 | **25,6** |
| Đề full (doing → submit) | 56,6 | 54,3 | 54,9 | 57,5 | 58,6 | 58,0 | 57,3 | 54,7 | 54,6 |
| Đề kỹ năng | – | – | – | – | – | 62,0 | 60,2 | 59,2 | 59,9 |
| Đề nâng cao | – | – | – | – | – | 27,2 | 25,9 | 28,1 | 25,8 |
| **HSKK thi thử (start → kết quả)** | 23,3 | 18,7 | **8,9** | 18,7 | 22,0 | 21,8 | 20,4 | 32,5 | **34,7** |
| Lộ trình (bắt đầu → nộp) | 35,0 | 35,2 | 35,2 | 36,9 | 37,2 | 38,2 | 36,3 | 38,0 | 37,6 |
| Thi online (start → finish) | 39,5 | 34,5 | 34,3 | 40,8 | 41,4 | 41,1 | 41,7 | 39,7 | 34,8 |
| Từ vựng test | 53,6 | 52,5 | 52,8 | 54,4 | 52,6 | 50,3 | 48,1 | 48,7 | 32,7⚠️ |
| Hán tự test | 32,0 | 32,3 | 30,3 | 30,6 | 32,8 | 31,5 | 29,8 | 31,8 | 28,2 |

- **Completion luyện tập ổn định**, khoảng 50–57%. Nghe giảm nhẹ từ T6 (54 → 49%), cùng lúc Beginner hub đưa nhiều user mới vào bài nghe.
- **HSKK là điểm cải thiện rõ nhất**: 9–23% (T1–T7) lên **32–35% (T8–T9)**. Quit rate giảm từ 67% (T3) xuống 55% (T9).
- **Đề nâng cao chỉ 26–28%**, thấp nhất trong nhóm đề. Lộ trình dừng ở 35–38% (2/3 user bắt đầu không nộp bài).
- Từ vựng test T9 (32,7%) **bị đánh giá thấp** vì event kết quả mất ở v2.3.47. Đây không phải tín hiệu giảm thật.

> 📝 **Ghi chú dữ liệu (bảng completion)**
> - **Completion tính theo số user, không theo số event**, nên lỗi bắn lặp event (A2) không làm sai bảng này.
> - **Đề full dùng cặp doing → submit, không dùng màn kết quả.** Event màn kết quả `trial_exam_full_result_scr_view` không ổn định:
>   - v2.3.20–2.3.23: bắn ~15 lần/user (ghi trong `build()`).
>   - v2.3.24–2.3.30: chỉ 20–60% user nộp đề có event này (phần lớn version ~20%). Trùng commit `de91b270` (03/02/2026, cập nhật màn kết quả luyện đề). Nguyên nhân chi tiết cần Tech xác nhận.
>   - Từ v2.3.31: trở lại ~100%.
> - **Từ vựng test T9:** event kết quả `theory_vocab_test_result_scr_view` mất ở v2.3.47, dù vẫn có user làm test ([[2026-09-23-hsk-vocab-v2347-vs-v2346]]).
> - **HSKK thi thử tăng từ ~20% lên 32–35% (T8–T9):** tỷ lệ tăng từ v2.3.38. Thời điểm này trùng commit `6cb0fa51` (31/07/2026, "hskk AI scoring, sync data hskk exam"), thay đổi luồng chấm AI và đồng bộ bài thi HSKK. Chưa tách được bao nhiêu là do user hoàn thành nhiều hơn, bao nhiêu do màn kết quả hiện ổn định hơn. Event `hskk_trial_exam_result_scr_view` vẫn ghi trong `build()`, nên số event bị thổi phồng; số user thì không bị ảnh hưởng.
> - **HSKK T3 (8,9%):** số user bắt đầu tăng vọt (1.035) nhưng chỉ 92 user có màn kết quả. Chưa rõ nguyên nhân.
> - **Viết → AI chấm T1 (72,8%):** mẫu nhỏ (190 user). Từ T2 về 28–51%. Chưa rõ nguyên nhân.

### A4. Monetization: phễu premium & lý do mua

> **Tóm tắt:**
> - Lượt xem màn Premium gần gấp đôi từ T8, nhưng số user tới màn thanh toán gần như không đổi (4,2–5,9K/tháng).
> - Paywall khóa nội dung chuyển đổi tốt nhất (~46%). Ở T9, Thi thử và HSKK thi thử đạt 47–57%. CTR popup auto-sale giảm từ 24% xuống 10%.
> - Người mua trả tiền để ôn thi: Đề + Luyện tập chiếm 53% lý do mua. Lý do "AI" đang giảm.

Tham số `source` trên các màn premium chỉ có từ **cuối T8**, nên không gán được paywall theo tính năng cho T1–T7. Phần này dùng phễu tổng và survey sau mua.

**Phễu premium (user/tháng):**

| Bước | T1 | T3 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|
| Popup premium Home (hiện) | 17.322 | 23.603 | 25.243 | 31.980 | 29.604 | 29.131 | 27.143 |
| Popup auto-sale (hiện) | 7.813 | 12.339 | 9.746 | 12.585 | 13.353 | 17.267 | 14.685 |
| → CTR auto-sale | **24,3%** | 24,0% | 22,9% | 16,3% | 16,4% | **9,6%** | 9,8% |
| Unlock nội dung (hiện) | 1.703 | 2.203 | 1.940 | 2.532 | 2.405 | 1.936 | **881** |
| → tỷ lệ bấm nâng cấp | 47,0% | 48,0% | 46,0% | 46,6% | 46,6% | 46,5% | 43,7% |
| Màn Premium | 12.676 | 10.640 | 9.784 | 11.763 | 13.078 | **24.651** | 20.353 |
| Màn thanh toán | 4.299 | 4.750 | 4.231 | 5.645 | 5.604 | 5.899 | 4.301 |
| `purchase_initiated` | 821 | 740 | 608 | 756 | 701 | 891 | 833 |
| `subscription_renewed` | 537 | 518 | 486 | 500 | 507 | 560 | 611 |

- **Lượt xem màn Premium gần gấp đôi từ T8** (13K → 24,7K), nhờ Đề dự đoán, paywall sau thi online và popup Premium MIA mới. Nhưng **user tới màn thanh toán gần như không đổi** (5,6K → 5,9K). Traffic tăng thêm chủ yếu là user ít ý định mua.
- **CTR popup auto-sale giảm từ 24% xuống 10%** (T1–T5 → T8–T9). Đây là dấu hiệu popup fatigue, và từ T8 popup còn chồng lấn với Đề dự đoán, Đấu trường, Trung thu.
- **Paywall khóa nội dung (unlock) chuyển đổi tốt nhất và ổn định**, ~46–48% user bấm nâng cấp. Tuy vậy, lượng user chạm unlock giảm còn 881 ở T9.

> 📝 **Ghi chú dữ liệu (phễu premium)**
> - **Màn Premium T8 gần gấp đôi** do có thêm điểm vào mới: paywall Đề dự đoán (06/08), paywall sau Thi online, màn Premium MIA và popup paywall mới (từ v2.3.35+). Đây là traffic thật, không phải lỗi đo.
> - **Unlock T9 giảm còn 881 user:** trùng v2.3.45 làm Tài liệu mất 63% reach. Tài liệu (`document`) là nguồn unlock lớn nhất ở T9.
> - **CTR auto-sale giảm** từ T6 và T8: số lần hiện popup tăng (12K → 17K user) trong khi lượt bấm giảm. Từ T8 popup còn chồng lấn Đề dự đoán, Đấu trường, Trung thu.

**Lý do mua (survey sau thanh toán, T1–T9, chọn nhiều):**

| Lý do | Lượt | % | Xu hướng T1 → T9 |
|---|---|---|---|
| Đề thi / Thi thử | 2.213 | **29,6%** | 318 → 241 |
| Luyện tập | 1.762 | **23,6%** | 253 → 197 |
| Tính năng AI | 674 | 9,0% | **97 → 57** ↘ |
| Lộ trình | 641 | 8,6% | 85 → 53 |
| Lý thuyết | 539 | 7,2% | 75 → 54 |
| Gỡ quảng cáo | 498 | 6,7% | → |
| Ebook / PDF / Offline | 1.001 | 13,4% | → |

→ **Người mua trả tiền để ôn thi**, không phải để học lý thuyết. Kết quả này khớp với [[2026-09-21-hsk-q4-planning-data-brief]] (Đề + Luyện tập = 61% ở T8–T9).

**Nguồn vào màn Premium khi đã có `source` (T8–T9, user):**

| Source | T8 | T9 | Ghi chú |
|---|---|---|---|
| `tab` (tab Premium) | 1.445 | **10.530** | Nguồn lớn nhất |
| `exam_online_result_paywall` (sau Thi online/Thi thử) | 792 | **5.303** | Thi online chỉ mở 12–18/9 |
| `paywall` | 339 | 2.752 | Paywall chung |
| `practice_result` (sau bài luyện tập) | 377 | 1.872 | |
| `home_popup_sale_ads_in_house` | 25 | 1.784 | Popup sale |
| `home_widget_premium` | 364 | 1.546 | Ở v2.3.44 bắn từ màn Đề dự đoán |
| `midautumn_event` | – | 1.445 | Trung thu 22–27/9 |
| `home_popup_sale_new_user` | 163 | 1.395 | |
| `ads_banner_mia` / `ads_banner_premium` | 38 / 38 | 704 / 503 | |
| `setting_payment_gate` | 75 | 591 | |
| `(not set)` | **22.230** | 1.169 | `source` được gắn dần trong T8–T9 |

**Paywall khóa nội dung (`unlock_scr_view` → `unlock_upgrade_click`), T9:**

| Source | Thấy unlock | Bấm nâng cấp | Tỷ lệ |
|---|---|---|---|
| `document` (Tài liệu) | 452 | 176 | 38,9% |
| `HSKK_practice_ans` | 339 | 75 | 22,1% |
| `mock-test` (Thi thử) | 239 | 113 | **47,3%** |
| `HSKK_trial_exam` | 88 | 50 | **56,8%** |
| `practice-listening` | 38 | 13 | 34,2% |

- Paywall chuyển đổi tốt nhất là **Thi thử và HSKK thi thử** (47–57%), đúng nhóm "ôn thi chuyên sâu" ở A6. Mẫu T9 còn nhỏ, nên cần theo dõi thêm 1–2 tháng.
- **Màn thanh toán (`premium_payment_scr_view`) vẫn 100% `(not set)` đến hết T9**, nên chưa có bảng "nguồn vào màn thanh toán" như báo cáo TOPIK.

### A5. Đơn hàng theo nhóm SKU (purchase-history)

> **Tóm tắt:**
> - 3.667 đơn trong 9 tháng (không tính quà `mia_custom`). Premium thường chiếm 61%, Premium kèm MIA 29%.
> - Lượt AI bán lẻ chỉ 102 đơn, Đề dự đoán 142 đơn. `mia_custom` là quà/cấp tay lượt AI, đã tách khỏi tổng đơn.

| Nhóm SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng | % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Premium thường | 181 | 216 | 254 | 252 | 203 | 277 | 263 | 306 | 293 | 2.245 | 61,2% |
| Premium kèm MIA | 96 | 134 | 125 | 103 | 98 | 101 | 117 | 137 | 164 | 1.075 | 29,3% |
| MIA/AI add-on (mia_token*, hskk_ai) | 17 | 18 | 9 | 6 | 8 | 8 | 7 | 19 | 10 | 102 | 2,8% |
| Đề dự đoán | – | – | – | – | – | – | – | 119 | 23 | 142 | 3,9% |
| Premium ngắn/tặng | 33 | 2 | 9 | 7 | 3 | 9 | 14 | 18 | 8 | 103 | 2,8% |
| **Tổng đơn** | 327 | 370 | 397 | 368 | 312 | 395 | 401 | **599** | 498 | **3.667** | |
| *Quà lượt AI `mia_custom` (không phải đơn bán, không tính vào tổng)* | *64* | *54* | *54* | *65* | *68* | *68* | *55* | *58* | *100* | *586* | |

- **Gói có MIA chiếm 32% đơn**, gần như toàn bộ là gói Premium kèm MIA (1.075 đơn). Lượt AI bán lẻ chỉ có 102 đơn trong 9 tháng. Trong khi đó, nhu cầu dùng AI trong app đang giảm (A4, mục B). Cần tách hai khả năng: user mua MIA vì AI, hay vì gói MIA lifetime là lựa chọn "đầy đủ nhất" về giá.
- **`migii_hsk_mia_custom` không phải đơn bán** (đã xác minh trong code `migii_hsk_api_v2`). Đây là dòng hệ thống ghi khi tặng hoặc cấp tay lượt AI, gồm: admin cấp, dùng thử MiA, giải thi thử online, vòng quay Đấu trường, vòng quay Trung thu. Mức tăng ở T9 (100 dòng) trùng lịch thi online 12–18/9 và Trung thu 22–27/9. Bảng trên đã tách dòng này ra khỏi tổng đơn. Chi tiết xem [[2026-10-06-hsk-upsell-renewal]], mục 2.1.
- Đếm theo purchase-history (mọi kênh, kể cả web/chuyển khoản) cao hơn số đơn trong báo cáo marketing (T9: 498 so với 421 đơn IAP + chuyển khoản). Bảng này dùng để so cơ cấu, không dùng để đối soát doanh thu.

### A6. Phân tích sâu T8–T9 (BigQuery)

> **Tóm tắt:**
> - Ngữ pháp, Đấu trường, HSKK, Lộ trình, Viết có W1 retention 55–57% (toàn app 36,1%). Beginner hub thấp nhất (42,6%).
> - Người mua dùng Lộ trình, HSKK, Đề HSK 3.0 nhiều gấp hơn 3 lần người không mua. Đây là tương quan, và một phần có thể do người mua tập trung ở HSK3+.
> - User mới nộp một đề ngay ngày cài có D1 30,8%, so với 19,1% ở user không nộp. HSKK và Viết là tính năng của tệp HSK3–4 (reach 20–23%).

**Đối chiếu user thô, user chủ động và GA4** (BQ có từ 07/08/2026, nên T8 trên BQ thiếu 6 ngày đầu tháng):

| Kỳ | Nền tảng | BQ user thô | BQ user chủ động | % thụ động | GA4 MAU chủ động | BQ so với GA4 |
|---|---|---|---|---|---|---|
| T8 (07–31/8) | Android | 62.820 | 29.598 | 52,9% | 32.204 (cả tháng) | không so được |
| T8 (07–31/8) | iOS | 38.362 | 38.249 | 0,3% | 38.570 (cả tháng) | không so được |
| **T9** | Android | 63.707 | 29.751 | **53,3%** | 27.933 | +6,5% |
| **T9** | iOS | 44.275 | 44.101 | 0,4% | 39.007 | +13,1% |
| **T9** | **App** | 107.982 | **73.852** | 31,6% | **66.940** | **+10,3%** |

- **User thụ động gần như chỉ có trên Android** (53%: chỉ nhận thông báo/cập nhật). Trên iOS gần như không có. Có thể iOS không ghi event thông báo khi app chạy nền; điểm này chưa xác minh với Tech.
- BQ chủ động vẫn cao hơn GA4 ~10% (TOPIK chỉ lệch 0,4%). Vì vậy báo cáo **không trộn mẫu số**: xu hướng dùng GA4, còn retention/lift/phân khúc dùng BQ với mẫu số BQ.

**Retention theo tính năng.** Cohort là ngày đầu dùng tính năng trong 07/08–23/09; W1 = quay lại ít nhất 1 ngày trong ngày 1–7.

| Tính năng | Users | D1 | W1 | W1 vs toàn app |
|---|---|---|---|---|
| Toàn app (user chủ động) | 126.988 | 19,0% | 36,1% | – |
| **Ngữ pháp** | 6.422 | **34,1%** | **56,9%** | **+20,8pp** |
| Đấu trường / Thi online | 7.964 | 32,9% | 56,3% | +20,2pp |
| **HSKK** | 5.146 | 33,5% | 56,0% | +19,9pp |
| **Lộ trình** | 7.970 | 33,4% | 55,3% | +19,2pp |
| **Viết** | 6.734 | 31,8% | 55,3% | +19,2pp |
| Giải thích câu hỏi | 15.280 | 30,4% | 52,3% | +16,2pp |
| Từ vựng | 18.006 | 29,5% | 50,8% | +14,7pp |
| Đề HSK 3.0 | 11.095 | 29,2% | 50,7% | +14,6pp |
| Hán tự | 10.384 | 29,1% | 50,1% | +14,0pp |
| Tài liệu | 9.937 | 27,8% | 48,7% | +12,6pp |
| Thi thử | 28.821 | 27,4% | 48,1% | +12,0pp |
| Đọc | 27.461 | 26,3% | 46,9% | +10,8pp |
| Đề dự đoán | 31.531 | 24,8% | 44,9% | +8,8pp |
| Nghe | 37.687 | 24,9% | 44,4% | +8,3pp |
| **Beginner hub** | 33.773 | 23,9% | **42,6%** | +6,5pp (thấp nhất) |

> ⚠️ Đây là **tương quan**: user chủ động dùng tính năng vốn đã tích cực hơn. Bảng chỉ dùng để **so sánh tương đối giữa các tính năng**.

**Tính năng người mua dùng trước khi mua.** Mẫu gồm 665 người mua (proxy: `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*` ∪ `midautumn_spin`) và 138.028 user không mua, 07/08–30/09.

| Tính năng | % người mua đã dùng | % không mua đã dùng | **Lift** |
|---|---|---|---|
| **Lộ trình** | 20,5% | 6,0% | **3,41** |
| **HSKK** | 13,5% | 4,1% | **3,29** |
| **Đề HSK 3.0** | 24,7% | 7,9% | **3,12** |
| Viết | 13,4% | 5,1% | 2,62 |
| Ngữ pháp | 13,5% | 5,5% | 2,47 |
| Tài liệu | 17,3% | 7,1% | 2,45 |
| Đấu trường / Thi online | 10,5% | 5,6% | 1,87 |
| Đề dự đoán | **39,5%** | 22,7% | 1,74 |
| Giải thích câu hỏi | 19,7% | 11,9% | 1,66 |
| Thi thử | 34,3% | 21,9% | 1,57 |
| Từ vựng | 24,8% | 15,8% | 1,57 |
| Hán tự | 12,6% | 8,2% | 1,54 |
| Đọc | 27,7% | 21,4% | 1,29 |
| Nghe | 37,0% | 29,9% | 1,24 |
| **Beginner hub** | 24,5% | 26,3% | **0,93** |

- **Đề dự đoán, Nghe, Thi thử có độ phủ lớn nhất trong người mua** (34–40%), nhưng lift thấp vì ai cũng dùng.
- **Lộ trình, HSKK, Đề HSK 3.0 có lift cao nhất (>3x)**. Đây là các tính năng v2.3.45 đã giảm reach (A1).
- Beginner hub là tính năng duy nhất có lift <1.

**User mới: dùng gì ở ngày cài thì quay lại nhiều hơn** (first_open 07/08–22/09, có vào Home ngày 0; nền: D1 20,3%, D7 4,7%):

| Dùng ở ngày 0 | Users | D1 (dùng / không dùng) | D7 (dùng / không dùng) |
|---|---|---|---|
| Thi thử: nộp đề full | 4.475 | **30,8%** / 19,1% | **6,9%** / 4,5% |
| HSKK | 1.817 | 27,0% / 20,0% | **7,7%** / 4,6% |
| Ngữ pháp (vào bài) | 1.949 | 28,4% / 19,9% | 6,7% / 4,6% |
| Nghe: nộp bài | 5.998 | 25,8% / 19,4% | 6,4% / 4,5% |
| Từ vựng (vào bài) | 6.787 | 26,4% / 19,2% | 5,7% / 4,6% |
| Đề dự đoán | 17.171 | 20,3% / 20,3% | 4,7% / 4,7% |
| **Beginner hub** | 18.739 | **18,9% / 21,3%** | **4,1% / 5,2%** |

→ **"Hoàn thành một bài/đề ngay ngày đầu" là tín hiệu giữ chân mạnh nhất** (+11pp D1). Beginner hub là bước duy nhất có tương quan **âm**.

**Reach theo phân khúc (T9, % user của phân khúc):**

| Tính năng | Free | Premium* | Beginner | HSK1 | HSK2 | HSK3 | HSK4 | HSK5+ |
|---|---|---|---|---|---|---|---|---|
| Nghe | 26,8 | 33,4 | 28,2 | **38,9** | 35,5 | 33,3 | 34,3 | 30,8 |
| Thi thử | 19,1 | 24,5 | 14,5 | 26,2 | 31,3 | **31,7** | 29,2 | 25,3 |
| Từ vựng | 21,8 | 27,4 | 29,0 | **32,1** | 23,3 | 23,1 | 23,1 | 27,7 |
| Beginner hub | 23,7 | 16,8 | **71,4** | 33,3 | 6,8 | 6,1 | 5,6 | 4,9 |
| Hán tự | 7,9 | 10,0 | 7,4 | **16,1** | 11,5 | 0,9 | 0,3 | 0,4 |
| Lộ trình | 4,7 | **18,6** | 2,4 | 6,7 | 7,3 | 8,8 | 8,6 | 10,6 |
| HSKK | 4,5 | 13,5 | 0,9 | 1,4 | 2,4 | **21,8** | **22,6** | 17,9 |
| Viết | 4,5 | 15,2 | 0,1 | 0,7 | 12,0 | **20,6** | **20,5** | 17,8 |
| Đề HSK 3.0 | 4,7 | 11,1 | 3,6 | 6,0 | 9,0 | 9,2 | 7,8 | 7,8 |
| N (mẫu số) | 72.354 | 1.498 | 9.598 | 28.270 | 4.553 | 5.614 | 4.421 | 3.522 |

\* Premium = `is_premium='true'` hoặc có event mua. Thuộc tính này thiếu ở phần lớn user, nên cột Premium chỉ để tham khảo.

- **Tệp app thiên mạnh về người mới:** trong user có level, HSK1 chiếm 50% và Beginner 17%. HSK3+ chỉ 24%.
- **HSKK và Viết là tính năng của HSK3–4** (reach 20–23%). Đây là tệp nhỏ nhưng có lift cao, khớp với CR tăng theo level (Beginner 0,10% → HSK4 0,39% theo data brief Q4).
- Premium dùng Lộ trình gấp ~4 lần free, HSKK và Viết gấp ~3 lần.

---

## B. Scorecard tính năng ra mắt/cập nhật trong 2026

> **Tóm tắt:**
> - 14 tính năng/cập nhật trong 2026. Giữ: Đề thi HSK 3.0, luồng Thi thử mới. Không đạt hoặc dừng: AI chấm nói HSKK (theo KPI doanh thu), Beginner hub, Đề dự đoán dạng bán lẻ, Vòng quay Trung thu. Cần audit: Home mới v2.3.45.
> - Retention System, Learning Intelligence, Prep Hub đầy đủ và các task Depth Pilot trong chiến lược/kế hoạch đều chưa triển khai.

| Tháng | Tính năng | KPI | Kết quả | Verdict |
|---|---|---|---|---|
| T1–T5 | Đấu trường HSK 3.0 (mã ARENA60) | CR từ mã ≥3% | CR 2,01%. Reach đỉnh 19,8% (T5) rồi còn ~6%. W1 56,3%, lift 1,87 | 🟡 **Tối ưu**: giữ theo mùa thi, tách khỏi popup sale |
| T4–T5 | Đấu trường "Minh Kinh Bác Học" (Yangdexin) | Engagement | 1,3K → 3,0K user (T4–T5), ~0 từ T7 | 🟡 Chiến dịch ngắn hạn |
| T1–T3 | AI chấm nói HSKK | Doanh thu MIA +10M/tháng | ~500–590 user AI HSKK/tháng. Đơn có MIA giảm từ 152 (T2) xuống 106–124 (T4–T7). Gói `hskk_ai`: 6 đơn trong 9 tháng | 🔴 **Không đạt** KPI doanh thu |
| T1–T7 | Màn kết quả mới + AI nhận xét + nút nâng cấp | Doanh thu MIA +10M/tháng | Xem đáp án 4,5–6,4K user/tháng; nút nâng cấp 2,0–2,2K user/tháng | 🟡 Chưa đo được doanh thu (thiếu `source`) |
| T2 | **Đề thi HSK 3.0** | Tăng CR | Reach 7,7 → 13,4%. View → bấm premium 2,5 → 11,8%. **Lift 3,12** | 🟢 **Giữ**: đưa lại entry sau v2.3.45 |
| T2 | Tổng hợp đề HSKK | CR điểm chạm HSKK 4% | Không đo được. Reach 4–5%, W1 56%, lift 3,29 | 🟡 Cần `source` để đo |
| T3 | Lý thuyết TV + NP HSK 3.0 | TOS | Từ vựng 16,5 → 19,5% (T3) rồi giảm về 11,7% (T8). Phút/MAU 14,0 → 17,5 | 🟡 Một phần |
| T6 | **Beginner hub + onboarding mới** | Giữ chân người mới | Reach 26–36%. **W1 42,6% (thấp nhất), lift 0,93**, D1 user mới thấp hơn 2,4pp | 🔴 **Không đạt**: thay bằng learning tools Q4 |
| T6 | Luồng Thi thử mới (đề kỹ năng, nâng cao, xem đáp án) | Completion | Đề full giữ 55–58%. Đề kỹ năng 59–62%. Đề nâng cao 26–28% | 🟢 Giữ; xem lại Đề nâng cao |
| T7 | Màn Premium MIA + paywall mới | CR | Lượt xem Premium ×1,9 nhưng màn thanh toán chỉ +5% | 🟡 Tối ưu |
| T8 | Đề dự đoán (06/08 → tắt 14/09) | Doanh thu Prediction ≥12M/tháng | 142 đơn; T9 1,55M (12,9% KPI). W1 44,9%, lift 1,74. 70–81% user chỉ làm 1 đề | 🔴 **Dừng** dạng SKU lẻ |
| T9 | Home mới v2.3.45 | D0→D1, CR | D0→D1 +5,3pp; nhưng nhóm lift cao mất 44–63% reach | 🔴 **Cần audit** |
| T9 | Module Từ vựng v2.3.47 | Adoption, retention | Adoption +5,3pp; D1 user mới không đổi; user chuyển từ Test sang Flashcard | 🟡 Tối ưu, sửa tracking |
| T9 | Vòng quay Trung thu | Đơn trong sự kiện | 57 lượt quay ≈ 57 đơn; doanh thu T9 +0,3% MoM | 🔴 Không đạt |

**Chưa triển khai** dù có trong chiến lược hoặc kế hoạch:
- **Retention System** (Q2 trong [[migii-hsk-strategy-2026]], Trục 0 trong [[STRATEGY_4M_2026-2028]]): Daily Quest, Streak, Study Squad, HSK Coin.
- **Learning Intelligence** (Q3): Smart Weakness Engine, radar kỹ năng. AI Writing Coach mới chưa có; AI chấm viết cũ đang giảm (190 → 78 user/tháng).
- **HSK 3.0 Prep Hub** (Q3): mới có đề và lý thuyết. Chưa có Format Advisor, bảng so sánh định dạng.
- **Monetization Q4:** Premium Analytics Dashboard, Cam kết thi đỗ, gói Plus/Max.
- **Tự tạo flashcard** (action log T2, mục tiêu Retention): chưa phát hành.
- **Depth Pilot** ([[2026-Q2-HSK-plan]]): pricing test (H-05), PRD Học+Luyện (H-06), UX research (H-08). Chưa thấy output trong repo. Personas mới bắt đầu ở T9.

> ⚠️ **Xung đột chiến lược:**
> - Chiến lược HSK 2026 đặt Q2 là **"Retention First"** và Q3 là **"Learning Breakthrough"**. 9 tháng qua, các tính năng ra mắt chủ yếu phục vụ **campaign/monetization ngắn hạn** (Đấu trường, Đề dự đoán, Trung thu, popup). Không có hệ thống retention nào được triển khai.
> - Kết quả là DAU/MAU vẫn 5,9% (North Star ≥10%), D30 ~1,3–1,5% ([[2026-09-21-hsk-q4-planning-data-brief]]) so với ngưỡng **Gate 1 D30 ≥2,5%** ở Q4/2026. HSK đang có rủi ro **không qua Gate 1** của Depth Pilot.

---

## C. Ma trận tổng hợp Reach × Giá trị

> **Tóm tắt:**
> - Nghe/Đọc/Thi thử kéo traffic. Lộ trình, HSKK, Đề HSK 3.0, Viết, Ngữ pháp, Tài liệu là nhóm ra tiền nhưng reach nhỏ. Đấu trường và Đề dự đoán chạy theo mùa.
> - Beginner hub, Hán tự, Từ vựng mới cần làm lại. Vai trò của MIA/AI chưa rõ.

Giá trị được đánh giá kết hợp từ lift người mua, W1 retention, completion và lý do mua.

| Nhóm | Tính năng | Đặc điểm | Hướng Q4 |
|---|---|---|---|
| **Core traffic**: reach cao, giá trị trung bình | Nghe, Đọc, Thi thử, Giải thích câu hỏi | Reach 12–36%. Lift 1,2–1,7. Là lý do mua #1–2 (53% survey). Nộp đề ngày 0 → D1 +11pp | **Bảo vệ entry trên Home**; đẩy user "hoàn thành 1 bài ngày đầu" |
| **Monetization driver ngách** | Lộ trình, HSKK, Đề HSK 3.0, Viết, Ngữ pháp, Tài liệu | Reach 4–13%. **Lift 2,5–3,4x, W1 49–57%** | **Tăng reach có chủ đích** cho HSK2–4: entry trên Home, gợi ý sau bài Đọc/Nghe |
| **Engagement theo mùa** | Đấu trường / Thi online, Đề dự đoán | Reach đột biến 6–30%, W1 45–56%, đơn ít | Chạy theo lịch thi; dùng làm **quà kèm gói Premium**, không bán lẻ |
| **Cần làm lại** | Beginner hub, Hán tự, Từ vựng (mới) | Reach rộng ở Beginner/HSK1, lift ≤1,6, Beginner hub W1 thấp nhất | Thay bằng learning tools Q4 (SRS, Character Mastery), đo lại W1 |
| **Chưa rõ vai trò** | MIA/AI | MIA 32% đơn nhưng usage AI giảm | Đo usage AI trong người mua MIA |

---

## D. Tracking issues (ảnh hưởng đến đo lường)

> **Tóm tắt:**
> - 10 lỗi đang mở, 4 lỗi P0: thiếu `source` ở paywall (T1–T7) và ở màn thanh toán (cả 9 tháng), thiếu trạng thái premium, event mua bị hỏng.
> - Nhiều event màn hình từng ghi log trong `build()`, gây bắn lặp. Đã sửa cho Thi thử và Ngữ pháp; HSKK vẫn còn lỗi.

| # | Vấn đề | Ảnh hưởng | Ưu tiên |
|---|---|---|---|
| 1 | `source` trên `premium_scr_view` / `unlock_scr_view` chỉ có từ cuối T8. T1–T7: 100% `(not set)` | Không gán được paywall cho tính năng trong 7/9 tháng | P0 |
| 2 | `premium_payment_scr_view` vẫn 100% `(not set)` đến hết T9 (màn Premium và unlock đã có `source` từ T8–T9) | Chưa biết tính năng nào đưa user tới màn thanh toán | P0 |
| 3 | User property `is_premium` chỉ có trên ~9% event, không có `premium_status` | Không có phân khúc Premium tin cậy | P0 |
| 4 | `purchase_success_click` chết từ v2.3.45; `purchase_completed` = 0 trên iOS ([[hsk-bq-purchase-tracking-gotchas]]) | Người mua trên BQ phải dùng proxy | P0 |
| 5 | `theory_vocab_test_result_scr_view` mất ở v2.3.47; `theory_vocab_shooter_scr_view` spam mỗi frame (log trong `build()`, animation bàn phím làm vẽ lại mỗi ~16ms) | Completion TV test T9 bị thấp, độ sâu TV T9 bị thổi phồng | P1 |
| 6 | `trial_exam_full_result_scr_view`: ~15 event/user ở v2.3.20–2.3.23 (log trong `build()`); chỉ 20–60% user nộp đề có event ở v2.3.24–2.3.30 (trùng commit `de91b270`, 03/02); ổn định từ v2.3.31 | Không dùng màn kết quả để đo Thi thử T2–T5 | P1 |
| 7 | `trial_exam_full_doing_scr_view` và `theory_gram_unit_scr_view` log trong `build()` → 40–80 event/user. Đã sửa ở commit `9c5d4d65` (KB-3199); hết lỗi từ v2.3.30 (Ngữ pháp) và v2.3.34 (Thi thử). `hskk_trial_exam_result_scr_view` vẫn log trong `build()` | Độ sâu Thi thử/Ngữ pháp không so được trước/sau T6–T7; nên sửa nốt HSKK | P1 |
| 8 | Từ v2.3.45, `theory_*_scr_view` bắn khi mở tab Lý thuyết, chưa cần vào bài | Reach Lý thuyết phải dùng event cấp bài | P1 |
| 9 | ~24% user app T9 không có `level` (chưa tới Home) | Phân khúc level chỉ tính trên user có level | P2 |
| 10 | BigQuery chỉ có từ 07/08/2026; BQ T9 cao hơn GA4 ~10% (73.852 so với 66.940) | Retention/lift chỉ cho T8–T9 | P2 |

---

## E. Khuyến nghị Q4/2026

> **Tóm tắt:**
> - P0: đưa lại entry ôn thi lên Home cho HSK2+ (A/B), sửa tracking paywall và event mua.
> - P1: onboarding "hoàn thành 1 bài ngày đầu", thay Beginner hub, đẩy HSKK/Viết/Lộ trình tới HSK3–4, làm Streak/Daily Quest, ngừng bán lẻ Đề dự đoán.
> - P2: giảm popup auto-sale, đo usage AI của người mua MIA.

| # | Hành động | Owner | Ưu tiên | Lý do |
|---|---|---|---|---|
| 1 | **Đưa lại entry Thi thử, Đề HSK 3.0, Lộ trình, Tài liệu lên Home** cho user HSK2+ (giữ layout Lý thuyết cho Beginner/HSK1). A/B theo level | PO + Design | P0 | Nhóm lift 2,5–3,4x mất 44–63% reach sau v2.3.45; Q4 có 3 đợt thi HSK |
| 2 | Gắn `source` cho mọi paywall (giữ từ T8), thêm `is_premium` ổn định, sửa event mua và 2 event Từ vựng | Tech | P0 | Không đo được thì không tối ưu được monetization |
| 3 | **"Hoàn thành 1 bài/đề ngay ngày đầu"** làm mục tiêu onboarding: đưa user sau chọn level vào 1 bài Nghe/đề ngắn đúng level | PO + Design | P1 | Nộp đề ngày 0 → D1 30,8% so với 19,1% |
| 4 | **Thay Beginner hub** bằng learning tools trong [[2026-Q4-product-hsk]] (Character Mastery/SRS, Pronunciation Lab). KPI: W1 Beginner ≥ toàn app (36%) | PO | P1 | Hub W1 thấp nhất, lift 0,93, tương quan âm với D1 |
| 5 | Kéo **HSKK, Viết, Lộ trình** tới tệp HSK3–4: gợi ý sau bài Đọc/Nghe, thẻ trên Home theo level | PO | P1 | Reach chỉ 20–23% trong HSK3–4 nhưng lift >2,6, W1 55–56% |
| 6 | **Retention Bundle** (Daily Quest/Streak) dùng bài Nghe/Đề ngắn làm nhiệm vụ ngày | PO + Design | P1 | Chiến lược Q2 chưa làm; DAU/MAU 5,9%; rủi ro Gate 1 |
| 7 | Đề dự đoán: không bán lẻ nữa, dùng làm **quà kèm gói Premium/Lifetime** quanh ngày thi. Không chạy Meta cho Đề dự đoán | PO + MKT | P1 | SKU lẻ kéo ARPU xuống, 142 đơn trong 9 tháng; campaign Meta đánh giá không hiệu quả (W39) |
| 8 | Giảm tần suất popup auto-sale; lập lịch để popup sale, Đấu trường, sự kiện không chồng nhau | PO + MKT | P2 | CTR auto-sale 24% → 10% |
| 9 | Đo usage AI trong người mua MIA (30 ngày sau mua) | PO + Data | P2 | MIA 32% đơn nhưng AI usage giảm |

---

## F. Cross-check với chiến lược

> **Tóm tắt:**
> - Gần như mọi mục tiêu chiến lược đều chưa đạt: DAU/MAU, Gate 1 D30, doanh thu 700M/tháng, Retention System. Chỉ đạt một phần mục tiêu doanh thu Q2 và HSK 3.0 Prep Hub.
> - Hướng tool-first cho Beginner của Q4 plan là đúng cho retention, nhưng cần chạy song song với khôi phục entry ôn thi để giữ doanh thu.

| Mục tiêu (nguồn) | Thực tế T9/2026 | Đánh giá |
|---|---|---|
| North Star leading: DAU/MAU ≥10% ([[STRATEGY_4M_2026-2028]]) | **5,9%** (GA4, app, user chủ động), đi ngang 9 tháng | 🔴 |
| DAU/MAU 15% → 25% Q2 ([[migii-hsk-strategy-2026]]) | 5,8–6,1% (định nghĩa khác: user chủ động) | 🔴 |
| Gate 1 Depth Pilot: D30 ≥2,5% (Q4/2026) | ~1,3–1,5% (T1–T6, internal metrics) | 🔴 Rủi ro không qua Gate |
| Doanh thu 700M/tháng ([[migii-hsk-strategy-2026]]) | 273M (39%); lũy kế T1–T9 2.065M | 🔴 |
| Doanh thu ≥220M/tháng Q2 ([[2026-Q2-HSK-plan]]) | T4 224M · T5 194M · T6 230M | 🟡 2/3 tháng đạt |
| Retention System Q2 (Daily Quest, Streak, Study Squad, Coin) | Chưa triển khai | 🔴 Chậm 2 quý |
| HSK 3.0 Prep Hub Q3 | Có đề HSK 3.0 (lift 3,12) và lý thuyết; thiếu Format Advisor | 🟡 Một phần |
| Q4 plan: Tool-first cho Beginner → HSK3 ([[2026-Q4-product-hsk]]) | Khớp với vấn đề Beginner hub (W1 42,6%) | 🟢 Đúng hướng retention |

> ⚠️ **Cảnh báo cho Q4 plan:** Q4 plan tập trung vào tệp Beginner–HSK3, đây là hướng đúng để xử lý retention. Nhưng **doanh thu Q4 đang đến từ tệp ôn thi HSK2–4+** (lift cao ở HSKK/Viết/Lộ trình/Đề 3.0; CR Beginner 0,10% so với HSK4 0,39%). Nếu chỉ đầu tư cho Beginner mà không khôi phục entry ôn thi (khuyến nghị #1, #5), doanh thu Q4 có rủi ro giảm thêm trong mùa thi. Hai hướng cần chạy song song.

---

## G. Đánh giá Senior PM & Khuyến nghị 2027

> **Tóm tắt:**
> - HSK là ngân hàng đề có lãi nhưng không lớn lên. Gate 1 Q4/2026 gần như chắc chắn không đạt. Không nên dừng HSK, mà đề xuất Gate 1b vào cuối Q2/2027.
> - Nhiều chỉ số đỏ là do mục tiêu 2026 đặt trên nền sai. 2027 cần bộ mục tiêu mới và North Star đo được.
> - Định hướng 2027: thói quen trước, AI chấm Nói/Viết HSK 3.0 để khác biệt, ôn thi làm dòng tiền.

> Đánh giá độc lập, do một agent đóng vai Senior Product Manager thực hiện ngày 06/10/2026, dựa trên chiến lược, kế hoạch và các báo cáo HSK trong repo. Các số liệu đã được đối chiếu lại với file nguồn. Một số nhận định **phản biện kết luận ở mục A–F** (xem G2.11). Mục tiêu 2027 là đề xuất, chưa được BO duyệt; chỗ xung đột với chiến lược được đánh dấu ⚠️.

**Nhận định tổng (đọc trong 30 giây):**
- HSK 2026 là một **ngân hàng đề có lãi nhưng không lớn lên**. Doanh thu đi ngang so với cùng kỳ, trong khi thị trường HSK tăng +36,4% YoY. DAU/MAU và D30 đứng yên suốt 9 tháng.
- Depth Pilot (Học+Luyện) **chưa thực sự bắt đầu**. Toàn bộ task H-03→H-11 của Q2 đều "Chưa triển khai". Retention Bundle chậm 2 quý.
- Gate 1 (Q4/2026) gần như chắc chắn fail. Lý do không chỉ ở D30: tiêu chí "HSK Học+Luyện live" cũng chưa đạt.
- Không nên "kill". HSK vẫn có contribution dương (Re–ME T9 178M). Hướng đề xuất cho 2027 là **làm lại nền đo lường, xây vòng lặp thói quen và đi trước ở kỹ năng đầu ra HSK 3.0 (Nói/Viết)**. Kèm theo đó là một Gate mới ở Q2/2027.
- Nhiều ô 🔴 trong các scorecard hiện tại là do **mục tiêu đặt trên baseline sai**, không hoàn toàn do sản phẩm kém. Cần tách hai chuyện này ra.

### G1. Scorecard chỉ số 2026

> **Tóm tắt:**
> - Đỏ thật sự do sản phẩm: DAU/MAU, D7/D30, activation Beginner, CR giảm so với cùng kỳ, upsell 2,4%.
> - Không xấu như báo cáo gợi ý: W1 (36,1%), renewal (8,6%) và practice adoption của HSK đều cao hơn TOPIK.

Quy ước:
- GA4 = GA4 Data API, app iOS+Android, chỉ tính user chủ động.
- PBI = Power BI, lấy từ báo cáo marketing.
- BQ = BigQuery, chỉ có dữ liệu từ 07/08/2026.
- "Internal" = internal metrics T1–T6 trong data brief.
- Benchmark TOPIK lấy từ `2026-10-06-topik-feature-effectiveness-t1-t9` và `2026-10-06-topik-upsell-renewal`.

| Tầng | Chỉ số | Thực tế 2026 (kỳ) | Mục tiêu (nguồn) | Benchmark | Đánh giá |
|---|---|---|---|---|---|
| Acquisition | New users (GA4) | 20,5K (T1) → 32–37K/tháng (T6–T9) | – | TOPIK 24–41K | 🟢 tăng +57% T1→T9 |
| Acquisition | User tổng (PBI) | 37.496 (T9), −16,3% MoM | ~51.000 (KH T9) | – | 🔴 73,5% KH |
| Acquisition | Organic share | 56,6% (T9) so với 65,7% (T9/25). Organic VN −20,6% YoY | 61,8% (KH T9) | – | 🔴 |
| Acquisition | CPI Ads | 3.545đ (T9) | ≤2.700đ | – | 🔴 vượt 31% |
| Acquisition | Me/Re | 34,75% (T9) | trần 33% | – | 🔴 |
| Acquisition | Cơ cấu thị trường | VN 87,8% doanh thu. TH: Me/Re 108,5%. ID đạt 102,6% KH với ME ≈0 | Q4 plan: VN+TH | – | 🟡 VN phụ thuộc 1 thị trường |
| Activation | first_open → Home | 80,4%. Gỡ app ngay D0 **12,9%** (T8) | – | – | 🔴 |
| Activation | Beginner trong NU | 44–49% NU chọn Beginner (T8–T9) | – | – | ⚪ đặc điểm tệp |
| Activation | D1 theo level (T8) | Beginner **7,1%**, HSK1 22,9%, HSK2–3 ~28% | – | – | 🔴 Beginner |
| Activation | Hoàn thành bài/đề ngày 0 | Nghe nộp bài 13,5%, nộp đề full 10,1% NU (`10_User_moi_D0_BQ`). Nhóm hoàn thành có D1 cao hơn ~+11pp | – | – | 🟡 đòn bẩy chưa khai thác |
| Activation | Skip đăng ký | 62% (Q1) | <40% (Q1 health) | – | 🔴 |
| Engagement | DAU/MAU | **5,8–6,1%** cả 9 tháng (GA4) | ≥10% NSM; ≥9% cuối Q3 (Trục 0); 15→25% (HSK strategy) | TOPIK 6,86% (GA4, cùng nguồn); BQ 7,75% sau khi loại event tự động `EPS` | 🔴 |
| Engagement | Phút engagement/MAU/tháng | 14,0–18,7, T9 16,2 | TOS 12 phút (Q2 plan) | TOPIK 23,0 (T9) | 🔴 |
| Engagement | Ngày dùng/tháng; phút/phiên | ~1,95 ngày; 5,4–5,9 phút/phiên (BQ) | – | Q1 health: 5–8 phiên/user | 🔴 |
| Engagement | Practice adoption | 34% (T1) → 46% (T7) → 38,6% (T9) | – | TOPIK 35,6% | 🟡 tốt hơn TOPIK, giảm ở T9 |
| Retention | D1 (internal) | 15,8% → 18,4% (T1→T6) | 20% (Q2 plan); 22% (Trục 0) | TOPIK D1 cohort tính năng 16,4% | 🟡 |
| Retention | D7 (internal) | 3,7–4,3% | 7% (internal); 35% (HSK strategy) | – | 🔴 |
| Retention | D30 (internal) | **1,19–1,54%**, −39% YoY (T6). **Không có số cho T7–T9** | 2,0% (Q2); **≥2,5% Gate 1** | TOPIK cohort T8 2,06%; ngành 8–12% (STRATEGY) | 🔴 |
| Retention | W1 toàn app (BQ, T8–T9) | 36,1%; tính năng ngách 55–57% | – | TOPIK 33,8% | 🟢 nhỉnh hơn TOPIK |
| Monetization | CR tổng (PBI) | 1,123% (T9) so với 1,456% (T9/25) | 1,40% (KH T9); 2% (HSK strategy); 6–8% Q4 (HSK strategy) | iOS CR dòng Migii 2,4% (STRATEGY) | 🔴 −0,33pp YoY |
| Monetization | CR theo level (GA4, thiếu web) | Beginner 0,10% · HSK1 0,13% · HSK2–3 0,33–0,34% · HSK4 0,39% | – | – | 🔴 Beginner/HSK1 |
| Monetization | ARPU / ARPPU CORE | 648K / 650K (T9), ARPPU CORE +8,7% YoY | ~542K (KH T9) | – | 🟢 |
| Monetization | Cơ cấu gói | Gói vĩnh viễn 80,6% doanh thu; 71% kỳ premium là vĩnh viễn | – | – | 🟡 rủi ro mô hình |
| Monetization | Renewal (số sạch) | **8,6%** (30/350). Renew CORE PBI 7,7% | Renew CORE ≥8% | TOPIK 5,9% | 🟡 |
| Monetization | Upsell (số sạch) | **2,4%** (73/3.079) | ARPU +40% (HSK strategy) | TOPIK 6,1% | 🔴 |
| Monetization | Doanh thu | T1–T9 **2.064,7M** (33% của 700M×9). T9 273M (39%). Đi ngang YoY | 700M/tháng; ≥220M/tháng Q2 | TOPIK đạt 72% mục tiêu năm | 🔴 |
| Monetization | Đề dự đoán | 142 đơn/9 tháng; T9 1,55M | ≥12M/tháng | – | 🔴 12,9% |
| Monetization | Premium "ngủ" | 44% Premium dormant (data brief) | – | – | 🔴 |
| Quality/đo lường | Tracking | 10 lỗi đang mở, 4 lỗi P0 (`source` thanh toán, `is_premium`, event mua) | – | – | 🔴 |
| Quality/đo lường | CSAT | 84,3% (Q1); HSKK 57,9%. Sau Q1 không còn theo dõi | – | – | 🟡 thiếu |
| Quality/đo lường | Personas | n=1 phỏng vấn (09/2026) | n≥10, 3–5 personas trước 25/04 | – | 🔴 |

**Đọc scorecard:**
- **Thật sự 🔴 do sản phẩm:** DAU/MAU, D7/D30, activation Beginner, CR giảm YoY, upsell. Các chỉ số này kém cả so với chính TOPIK, cùng team và cùng khung đo.
- **🔴 do mục tiêu sai baseline:** HSK strategy đặt D7 "20% → 35%", DAU/MAU "15% → 25%", CR "3% → 6–8%", trong khi thực tế là D7 ~4%, DAU/MAU 5,9%, CR ~1,1%. Ngay trong cùng tài liệu, CR được ghi cả "0,9% → 2%" lẫn "3% → 6–8%". Các mục tiêu này không dùng được để quản trị 2027.
- **Điểm không xấu như báo cáo gợi ý:** W1 HSK (36,1%) cao hơn TOPIK (33,3%). Renewal HSK (8,6%) cũng cao hơn TOPIK (5,9%). Practice adoption HSK cao hơn TOPIK. Khoảng cách DAU/MAU 5,9% so với 8,8% một phần có thể do khác nguồn đo (GA4 so với BQ).

### G2. Vấn đề cần cải thiện

> **Tóm tắt:**
> - 10 vấn đề xếp theo tác động. Ba vấn đề lớn nhất: không có vòng lặp thói quen, activation ngày 0 yếu (nhất là Beginner), CR giảm và phụ thuộc lịch campaign.
> - Đo lường chưa đủ tin cậy là điều kiện tiên quyết. Mô hình doanh thu dựa vào gói vĩnh viễn, không có doanh thu lặp lại.
> - Phản biện báo cáo: lift >3x có thể do khác level; Beginner hub vẫn có W1 cao hơn toàn app; mẫu người mua có thể sót ~40% đơn. Còn thiếu North Star exam-readiness, pass rate, NPS.

Xếp theo mức tác động lên doanh thu 2027 và Gate. Ký hiệu: **[DK]** = dữ kiện có trong file, **[GT]** = giả thuyết của tôi.

**1. Không có vòng lặp thói quen. Retention đứng yên 9 tháng.**
- *Hiện trạng:*
  - DAU/MAU 5,8–6,1% suốt T1–T9 (`hsk-feature-effectiveness`).
  - D30 1,19–1,54% (T1–T6), −39% YoY (`q4-planning-data-brief`).
  - Mỗi user dùng ~1,95 ngày/tháng. Không tính năng nào vượt 1,8 ngày/tháng.
- *Vì sao:*
  - [DK] Retention Bundle (Streak, Daily Mission, SRS) được chốt là P0 Q2 nhưng đến cuối Q3 chưa có.
  - [DK] 9 tháng qua chủ yếu ship tính năng campaign: Đấu trường, Đề dự đoán, Trung thu.
  - [GT] App được dùng theo kiểu "mở trước kỳ thi". Không có lý do nhỏ nào để quay lại hằng ngày, ví dụ deck ôn hôm nay hay streak.
- *Tác động:*
  - Gate 1 fail.
  - Mỗi đồng UA đổ vào một phễu giữ được ~1,4% sau 30 ngày.
  - MAU tăng chỉ vì "đổ thêm" user mới (+57% NU T1→T9, DAU/MAU không đổi).

**2. Activation ngày 0 yếu, nhất là với Beginner.**
- *Hiện trạng:*
  - 12,9% gỡ app ngay D0.
  - Beginner D1 7,1% so với HSK2–3 ~28% (`data-brief` 1.1A).
  - 74% Beginner tự chuyển sang nội dung HSK1. App không có nội dung riêng cho Beginner.
- *Vì sao:*
  - [DK] Nhóm hoàn thành 1 đề ngày 0 có D1 30,8%, so với 19,1% ở nhóm không hoàn thành.
  - [DK] Chỉ ~10–14% NU nộp bài/đề ngay D0.
  - [DK] 42,8% NU thấy popup Premium ngay D0.
  - [GT] Popup Premium xuất hiện trước "khoảnh khắc thành công đầu tiên". Review đối thủ cho thấy "paywall sớm" là pain point phổ biến nhất (`hsk-app-review-pain-points`).
- *Tác động:* gần một nửa NU (Beginner) bị lãng phí. Đây là đòn bẩy rẻ nhất để kéo D1/D7.

**3. Chuyển đổi giảm YoY và phụ thuộc lịch campaign/sale.**
- *Hiện trạng:*
  - CR PBI 1,456% → 1,123% (T9 YoY).
  - Đơn CORE −24,4% YoY.
  - Tỷ lệ user thật tới màn thanh toán giảm ~6,75% → ~5,3–5,8% từ 11–12/9 (`premium-entry-flow`).
  - CTR popup auto-sale 24% → 10%.
  - 6 mốc sale/tháng. Doanh thu nền trước mỗi mốc chỉ 5,8–9,4M/ngày (`2026-09-marketing`).
- *Vì sao:*
  - [DK] Hai đường "vào thẳng thanh toán" mạnh nhất đều là sự kiện có lịch (Thi online, Đề dự đoán). Khi tắt, phễu tụt.
  - [DK] Năm 2025 có mức sale 70% cho gói vĩnh viễn, năm 2026 không có.
  - [GT] Sale dày dạy user chờ sale. Popup chồng nhau gây fatigue.
- *Tác động:* phễu không có "trạng thái nền" khỏe. Doanh thu bám vào lịch event, nên khó dự báo và khó scale.

**4. Đo lường chưa đủ tin cậy để ra quyết định. Đây là điều kiện tiên quyết.**
- *Hiện trạng:*
  - `premium_payment_scr_view` 100% `(not set)`.
  - `is_premium` chỉ có trên ~9% event.
  - `purchase_success_click` chết từ v2.3.45; `purchase_completed` = 0 trên iOS.
  - BQ chỉ có từ 07/08.
  - Mỗi release lớn đều làm hỏng event: v2.3.45, v2.3.47 (Shooter spam, mất event kết quả test).
- *Vì sao [DK]:*
  - Bốn báo cáo về v2.3.45 cho ba kết luận khác nhau:
    - Marketing cho rằng redesign làm giảm CR.
    - `cr-drop-root-cause` cho rằng chủ yếu do lỗi tracking và lịch campaign.
    - `premium-entry-flow` thấy bậc giảm thật ~15–20% lượt tới màn thanh toán.
    - Báo cáo tính năng đánh giá 🔴.
  - Lý do không chốt được: không có A/B và holdout.
  - Định nghĩa D1 không thống nhất: Beginner 7,1% (`data-brief`), NU 20,3% (BQ), internal 18,4%.
  - Q1 health ghi "phiên 25 phút, tốt", nhưng thực ra đó là số của tất cả app. Số đúng cho HSK là 5,4–5,9 phút.
- *Tác động:*
  - Không chấm được Gate 1, vì không có D30 sau T6.
  - Không biết tính năng nào ra tiền ở bước thanh toán.
  - Mọi khuyến nghị đều chỉ ở mức "tương quan".

**5. Lệch giữa tệp user và tệp trả tiền. Q4 plan dồn trọng tâm sai chỗ cho doanh thu.**
- *Hiện trạng:*
  - HSK1 + Beginner ~70% Free nhưng chỉ ~34% Premium.
  - HSK3–6 chiếm 57,8% Premium (`data-brief` 1.1B).
  - Init/View của Beginner 2,0–2,3%, HSK3–4 ~5%.
  - Q4 plan "tool-first cho Beginner→HSK3, VN+TH".
- *Vì sao:*
  - [DK] Người mua trả tiền để ôn thi: Đề + Luyện tập = 53% lý do mua.
  - [DK] Persona #01 (HSK1, đi làm) đã chi 3 triệu cho trung tâm, trả cho app 0đ, "chưa chắc đi thi".
  - [GT] Beginner là khoản đầu tư LTV dài hạn, cần 6–12 tháng để lên HSK2–3. Doanh thu 2027 vẫn đến từ HSK2–4 ôn thi.
- *Tác động:* nếu chỉ làm Beginner tools, DAU/MAU có thể lên nhưng doanh thu 2027 không theo kịp. Ngược lại, nếu chỉ làm ôn thi thì không qua được Gate retention. Cần chạy song song và có tỷ lệ nguồn lực rõ ràng.

**6. HSK 3.0 biến Nói/Viết thành phần thi bắt buộc, nhưng AI của Migii đang yếu.**
- *Hiện trạng:*
  - HSK 3.0 bắt buộc Nói từ cấp 3, Viết từ cấp 2; chính thức từ 13/12/2026 (`hsk30-research`).
  - AI chấm viết giảm từ 190 xuống 78 user/tháng. Viết → bấm AI chấm chỉ 25,6% (T9).
  - CSAT HSKK 57,9% (Q1).
  - SuperTest và Prep HSK đã có AI Writing/Speaking (`data-brief` 2.3).
- *Vì sao:*
  - [DK] HSKK và Viết hiện là tính năng "ngách" (reach 4–7%), nhưng reach ở HSK3–4 đạt 20–23%.
  - [DK] Các tài liệu nội bộ mâu thuẫn về sự thật HSK 3.0:
    - Data brief: "viết tay bắt buộc từ L1", HSK2 = 600 từ, chứng chỉ 2.0 "vô thời hạn".
    - Research: Viết từ cấp 2, thi máy thì gõ phím, HSK2 = 500 từ, chứng chỉ 2.0 hiệu lực 2 năm.
    - Q4 plan: "L1–4 không thi viết tay".
- *Tác động:* từ 2027, phần "ngách" thành phần lõi của đề thi. Nếu không có AI chấm Nói/Viết theo rubric 3.0 đủ tốt, Migii mất lợi thế ở đúng tệp trả tiền. Content làm sai spec thì rủi ro uy tín.

**7. Mô hình doanh thu lifetime-heavy, không có doanh thu lặp lại.**
- *Hiện trạng:*
  - Gói vĩnh viễn 80,6% doanh thu; 71% kỳ premium là vĩnh viễn.
  - Upsell số sạch 2,4% (TOPIK 6,1%).
  - MIA có trong 32% đơn, nhưng lý do mua "AI" giảm 97 → 57. Lượt AI bán lẻ chỉ 102 đơn/9 tháng.
  - Quà `mia_custom` phát cho 517 user; sau đó chỉ 3,7% mua token.
- *Vì sao:*
  - [GT] LTV ≈ giá trị lần mua đầu. Chiến lược "daily companion" chưa nối với cơ chế thu tiền: user dùng nhiều hơn không trả thêm.
  - [DK] Pricing test H-05 (Q2) chưa làm.
- *Tác động:*
  - Tăng trưởng doanh thu = NU × CR, mà cả hai đang yếu.
  - Mục tiêu ARPU +40% và tiers Plus/Max không có cơ sở.
  - Vòng sale sâu có rủi ro bào mòn giá gói vĩnh viễn.

**8. Acquisition kém hiệu quả, organic dễ tổn thương.**
- *Hiện trạng:*
  - Organic VN −20,6% YoY.
  - Android mất ranking keyword phụ; organic iOS phụ thuộc bài seeding viral.
  - Ads vượt trần, trong khi Booking/Branding giải ngân 51,9% / 7,1%.
  - Booking TH T8 (8,55M) không ra đơn; Booking VN T9 không đo được tác động (`2026-09-marketing`).
- *Vì sao:*
  - [DK] KOC không có mã affiliate riêng; nội dung vẫn nói về HSK 2.0.
  - [GT] Positioning HSK 3.0 chưa có "lý do để tải" khác đối thủ.
- *Tác động:* Me/Re vượt trần, đi ngược điều kiện margin của Gate 1.

**9. Kỷ luật thực thi và mục tiêu sai baseline.**
- *Hiện trạng:*
  - Q2 plan: 9/9 task Depth Pilot (H-03 → H-11) đều "Chưa triển khai".
  - GATE 14/9 (nhánh đỏ): 3/4 việc phải làm không được ghi nhận.
  - Kết luận điều tra KR/JP/ID (P0) trễ hạn.
- *Vì sao:*
  - [GT] Roadmap bị kéo bởi các campaign ngắn hạn.
  - [GT] Mục tiêu phi thực tế (D7 35%, CR 6–8%) khiến team bỏ qua scorecard.
- *Tác động:* Gate 1 fail cả về "process", không chỉ về số.

**10. Chất lượng và niềm tin.**
- *Hiện trạng:*
  - Review đề cập lỗi dịch, UI lẫn tiếng Việt, crash/lag sau update, lỗi đăng nhập (`hsk-app-review-pain-points`).
  - 44% Premium dormant.
  - CSAT không được theo dõi sau Q1.
  - Campaign Trung thu "phát sinh nhiều lỗi khi phát hành".
- *Tác động:*
  - [GT] Người mua gói vĩnh viễn không quay lại thì không giới thiệu, không renewal, không upsell.
  - [GT] Persona #01 đã bỏ Baolingo vì "lag, lỗi", nên ngưỡng chịu đựng lỗi của user thấp.

#### G2.11 Phản biện các kết luận hiện có

| Kết luận trong báo cáo | Vấn đề | Cần làm |
|---|---|---|
| "Lộ trình/HSKK/Đề 3.0 lift >3x → tính năng ra tiền" | **Nhiễu do level.** HSKK reach HSK3–4 21,8–22,6% so với HSK1 1,4%; CR HSK3–4 cao gấp ~2,6–3 lần HSK1. Phần lớn lift có thể chỉ phản ánh tệp HSK3+ | Tính lift **trong cùng level**. Đo nhân quả bằng A/B entry trên Home |
| Mẫu người mua 665 (proxy) | Proxy gồm `midautumn_spin` và survey; thiếu web (24% doanh thu T9) và iOS (`purchase_completed` = 0). So với 1.097 đơn T8–T9, proxy có thể sót ~40% | Join đơn backend theo `userId` vào BQ |
| BQ T8–T9 đại diện cho cả năm | Hai tháng này trùng FOMO HSK 3.0, Đề dự đoán, Thi online, Trung thu, tức là không phải trạng thái nền | Chỉ dùng để xếp hạng tương đối; chờ 1 quý "sạch" |
| "Home v2.3.45 đẩy traffic khỏi nhóm ra tiền" 🔴 | Reach dịch chuyển là thật, nhưng CR PBI T9 đi ngang MoM (1,103 → 1,123%), đơn CORE 402 → 405. v2.3.45 có D0→D1 +5,3pp, Beginner +102% phút. Chưa chứng minh được thiệt hại doanh thu | A/B theo level, không revert toàn bộ |
| "Beginner hub giữ chân kém nhất, tương quan âm" | W1 Beginner hub 42,6% vẫn **cao hơn** toàn app (36,1%). So D1 18,9% với 21,3% là so tệp Beginner với tệp lẫn HSK2–4 | So trong nội bộ Beginner (dùng hub và không dùng) |
| HSK 5,9% so với TOPIK 8,8% DAU/MAU (số TOPIK bản đầu) | Khác nguồn đo (GA4 so với BQ), và 8,8% của TOPIK bị thổi phồng bởi event tự động EPS. Cùng nguồn GA4: HSK 5,9% so với TOPIK 6,86%. BQ HSK cao hơn GA4 ~10%. W1 HSK lại cao hơn TOPIK | Chuẩn hóa một định nghĩa DAU/MAU cho toàn dòng Migii |
| "Retention System chưa làm nên D30 đứng yên" | Hợp lý nhưng chưa kiểm chứng. TOPIK có Wrong drill (W1 57,6%) mà DAU/MAU cũng chưa đạt 9% | Đặt kỳ vọng thận trọng cho Streak/SRS |

#### G2.12 Chỉ số đang thiếu hẳn

| Chỉ số | Vì sao cần | Trạng thái |
|---|---|---|
| **Exam-readiness** (NSM lagging của STRATEGY) | Là North Star chính thức nhưng chưa từng được định nghĩa hay đo | Không có |
| Pass rate / điểm thi thật | Cơ sở cho "Cam kết thi đỗ" và marketing kết quả | Không có |
| Ngày thi mục tiêu + phiên bản (2.0/3.0) của user | Cá nhân hóa, win-back theo lịch thi | Không thu thập |
| D30 theo cohort tháng × level × platform × version | Gate 1 | Dừng ở T6 |
| NPS; CSAT định kỳ | Đo chất lượng | Chỉ có CSAT Q1 |
| Usage AI 30 ngày sau mua MIA | Xác định giá trị thật của MIA | Không có |
| CR theo level trên **mọi kênh** (gồm web, chuyển khoản) | GA4 chỉ bắt giao dịch store | Không có |

### G3. Khuyến nghị 2027

> **Tóm tắt:**
> - Ba trụ cột: vòng lặp thói quen (SRS, streak, first-win ngày 0), AI chấm Nói/Viết HSK 3.0, ôn thi có kiểm soát.
> - North Star mới: Exam-Ready Learners và Weekly Learning Days. Mục tiêu đề xuất: DAU/MAU 8%, D30 2,5% vào Q4/2027, CR ≥1,5%, doanh thu ~3,9 tỷ. Các mức này thấp hơn STRATEGY ⚠️.
> - Roadmap: Q1 đo đúng và onboarding v2 → Q2 AI Nói/Viết và Gate 1b → Q3 readiness và pricing → Q4 scale hoặc thu hẹp đầu tư. Kèm danh sách dừng/giảm và tracking bắt buộc trước 31/12/2026.

#### G3.1 Chiến lược năm

**"Thói quen trước, kỹ năng đầu ra HSK 3.0 làm khác biệt, ôn thi làm dòng tiền."**

Ba trụ cột:
1. **Habit loop.** SRS chữ Hán + streak + "Hôm nay ôn gì", và một first-win ở ngày 0.
2. **HSK 3.0 Output Skills.** AI chấm Nói/Viết theo rubric 3.0 cho HSK2–6. Đây là khoảng trống thị trường lớn nhất (`hsk30-research` §7).
3. **Exam-prep monetization có kiểm soát.** Bảo vệ entry Thi thử/Đề 3.0 cho HSK2+, giảm phụ thuộc sale/event, thử mô hình giá.

Phân bổ nguồn lực đề xuất trong phần dev của HSK (STRATEGY 2027 cấp 10% cho HSK):
- 40% cho trụ cột 1.
- 35% cho trụ cột 2.
- 15% cho đo lường.
- 10% cho monetization.

Đây là đề xuất, cần BO duyệt.

#### G3.2 Hệ thống chỉ số 2027

| Cấp | Chỉ số | Định nghĩa / cách đo | Baseline 2026 | Mục tiêu 2027 |
|---|---|---|---|---|
| **NSM lagging** | **Exam-Ready Learners/tháng** | User có ngày thi + level mục tiêu, trong 30 ngày đạt điểm thi thử ≥ ngưỡng đỗ ở level đó (ví dụ HSK3 3.0 pilot 180/300) **và** đã luyện cả Nghe, Đọc, Nói/Viết. Đo bằng BQ + user property mới | Chưa có | Q1: chốt định nghĩa và baseline. Q4: +50% so với baseline Q2 |
| **NSM leading** | **Weekly Learning Days** | Số ngày/tuần có ≥1 bài hoàn thành (không tính notification/landing) trên WAU | Chưa có; proxy ~1,95 ngày/tháng | ≥2,0 ngày/tuần với WAU |
| Leading (STRATEGY) | DAU/MAU | Một định nghĩa thống nhất toàn dòng (đề xuất BQ, user chủ động) | 5,9% (GA4) | **8% Q4/2027** ⚠️ |
| Activation | % NU hoàn thành ≥1 bài/đề ngày 0 | BQ, NU có Home ngày 0 | Thành phần: Nghe 13,5%, đề 10,1% | ≥30% |
| Activation | Gỡ app D0 | `app_remove` D0 / first_open | 12,9% | ≤9% |
| Retention | D1 / D7 / D30 NU | Một định nghĩa, cohort tháng × level × platform | 18,4% / 4,3% / 1,3–1,5% | 24% / 6% / **2,0% (Q2) → 2,5% (Q4)** |
| Retention | D1 Beginner | Như trên | 7,1% | ≥15% |
| Monetization | CR tổng (PBI) | Đơn / user | 1,123% (T9) | ≥1,5% TB năm ⚠️ |
| Monetization | Renewal sạch / Renew CORE | `hsk-upsell-renewal` / PBI | 8,6% / 7,7% | 12% / ≥10% |
| Monetization | Upsell sạch | Như trên | 2,4% | ≥5% (gần TOPIK 6,1%) |
| Monetization | ARPPU CORE | PBI | 650K | ≥650K, không mua tăng trưởng bằng sale sâu |
| Business | Doanh thu năm | PBI | ~2,88B (ước: T1–T9 2.064,7M + Q4 giữ mức T9) | **~3,9B (+36%, giữ thị phần)**; stretch 4,5B ⚠️ |
| Business | Me/Re | PBI | 34,75% (T9) | ≤30% |
| Quality | NPS quý; CSAT HSKK | Survey in-app | CSAT HSKK 57,9% (Q1) | NPS baseline Q1; CSAT HSKK ≥75% |

#### G3.3 Gate và kịch bản sau Gate 1 (Q4/2026)

| Kết quả Gate 1 | Điều kiện | Quyết định 2027 |
|---|---|---|
| Pass | D30 ≥2,5%, margin đạt, Học+Luyện live | Scale theo STRATEGY; rollout sang TOPIK theo Gate 1a. **Khả năng thấp** |
| **Fail mềm (dự kiến)** | D30 1,5–2,5%, contribution dương, có Habit MVP/AI Output ship trong Q4–Q1 | **Gia hạn pilot đến Gate 1b cuối Q2/2027**: D30 ≥2,0%, DAU/MAU ≥7%, Me/Re ≤30%. Không rollout Học+Luyện sang TOPIK/JLPT trước Gate 1b |
| Fail cứng | D30 <1,5% sau Q2/2027 **hoặc** contribution âm 2 quý liền | **Harvest**: dừng đầu tư Depth, giữ dev ≤5% cho HSK 3.0 exam-prep, Me/Re ≤25%. Gate 3 (Q4/2027) quyết định kill |
| Kill | Chỉ khi contribution âm kéo dài | Không khuyến nghị hiện tại, vì Re–ME T9 vẫn 178M |

#### G3.4 Roadmap 2027 theo quý

**Trước 31/12/2026 (điều kiện vào 2027):**
- Xong tracking P0 (G3.6).
- Có D30 cohort T7–T11.
- A/B entry Thi thử/Đề 3.0 cho HSK2+.
- Một tài liệu "HSK 3.0 spec" duy nhất, chốt theo syllabus 11/2025.

**Q1/2027: Đo đúng và chuyển đổi sang HSK 3.0.** Kỳ thi 3.0 đầu tiên vừa xong; T2 có Tết.

| Hành động | Vấn đề | KPI (baseline → mục tiêu) | Owner | Ưu tiên |
|---|---|---|---|---|
| Hoàn tất nội dung + đề thi thử 3.0 cấp 1–6 theo syllabus 11/2025 (sách chính thức mới đến cấp 3) | #6 | Phủ 3.0 cấp 1–6: 4/6 → 6/6 cấp | Content + PO | P0 |
| Onboarding v2: hỏi level 3.0 + ngày thi; dời đăng ký; ẩn popup Premium tới sau bài đầu; dẫn vào **1 bài ngắn đúng level** | #2 | % NU hoàn thành bài D0 ~10–14% → 25%; gỡ D0 12,9% → 11% | PO + UIUX | P0 |
| Habit MVP: SRS chữ Hán/từ vựng + streak + "Hôm nay ôn gì" + push deep-link (Q4 plan P0) | #1 | D7 4,3% → 5%; DAU/MAU 5,9% → 6,5% | PO + Tech | P0 |
| Dashboard cohort thống nhất + khung A/B (Remote Config, holdout 10%) | #4 | 100% release lớn có A/B/holdout | Data + Tech | P0 |
| Pricing test (H-05 trễ từ Q2/2026): vĩnh viễn, 12M, Starter cho Beginner/HSK1 | #5, #7 | Có dữ liệu CR × ARPPU cho ≥2 tier | PO + BO | P1 |

**Q2/2027: Kỹ năng đầu ra HSK 3.0, chấm Gate 1b.**

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| AI chấm Nói 3.0 (4 bài Nói cấp 3–6) theo rubric; sửa ghi âm trước khi tăng độ chính xác | #6, #10 | CSAT HSKK 57,9% → 70%; reach HSKK HSK3–4 ~22% → 35% | PO + Tech (AI) | P0 |
| AI chấm Viết 3.0 cho HSK2+ (đoạn 80 chữ ở cấp 4, …); bán token **trong ngữ cảnh** khi hết lượt | #6, #7 | Viết → bấm AI 25,6% → 45%; upsell 2,4% → 3,5% | PO + Tech | P0 |
| Entry ôn thi theo level trên Home (theo kết quả A/B Q4) | #3, #5 | Tỷ lệ user thật tới màn thanh toán ~5,3% → ≥6,5% (`premium-entry-flow`) | PO + UIUX | P1 |
| Win-back theo lịch thi cho user hết hạn và user vĩnh viễn đang "ngủ" | #7, #10 | Renew CORE 7,7% → 9% | MKT + PO | P1 |
| **Chấm Gate 1b** | – | D30 ≥2,0%, DAU/MAU ≥7%, Me/Re ≤30% | BO | P0 |

**Q3/2027: Readiness và monetization.**

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| Exam-Readiness Score + kế hoạch tới ngày thi (dùng tag kỹ năng, chưa cần "Smart Weakness Engine" đầy đủ) | NSM | Exam-Ready Learners: +25% so với baseline Q2 | PO + Data | P0 |
| Khảo sát kết quả thi sau mỗi kỳ (pass rate tự báo) | Thiếu NSM | ≥500 phản hồi/kỳ | PO + MKT | P1 |
| Pricing tiers chính thức (nếu test Q1 dương) | #7 | ARPPU CORE ≥650K; upsell → 5% | PO + BO | P1 |
| Pronunciation Lab (tone drill VN) cho Beginner/HSK1 | #2, #5 | D1 Beginner 7,1% → 12% | PO + Tech | P2 |

**Q4/2027: Scale hoặc harvest (Gate 3).**

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| Nếu đạt Gate 1b: tăng UA VN có gate theo tuần; mở thị trường thứ hai qua organic/affiliate (ID có tín hiệu) | #8 | Doanh thu năm ~3,9B; organic share 56,6% → 62% | MKT | P1 |
| Chỉ cân nhắc "Cam kết thi đỗ" nếu đã có pass rate ≥2 kỳ thi | NSM | Pass rate có dữ liệu | BO + PO | P2 |
| Chấm Gate 3 (STRATEGY): HSK profitable hay harvest/kill | – | D30 2,5%; DAU/MAU 8%; Me/Re ≤30% | BO | P0 |

#### G3.5 Dừng / giảm (stop doing)

- **Dừng bán lẻ Đề dự đoán.** Chỉ dùng làm quà kèm gói quanh ngày thi (142 đơn/9 tháng, T9 12,9% KPI).
- **Tối đa 2–3 mốc sale/tháng**, mỗi mốc 1 ngày. Sale 1 ngày (25/9) có CR iOS 1,42%, so với 0,57% của sale 2 ngày.
- **Dừng quà `mia_custom` phát rộng.** Chuyển sang quà có điều kiện (517 user nhận, 3,7% mua sau đó).
- **Dừng campaign-feature không có KPI phễu đo được từ ngày đầu**: Vòng quay, Đấu trường dạng sự kiện. Đấu trường chỉ chạy theo mùa thi.
- **Dừng Booking không có mã affiliate riêng; dừng paid ở TH** (Me/Re 108,5%).
- **Dừng release lớn không có A/B, holdout và tracking QA** (v2.3.45, v2.3.47).
- **Hoãn** Study Squad, HSK Coin economy, nội dung HSK 7–9 (HSK5+ chỉ ~6% user) và Exam Guarantee cho tới khi các KPI lõi đạt.
- **Bỏ** các mục tiêu D7 35%, DAU/MAU 25%, CR 6–8% trong HSK strategy 2026. Thay bằng G3.2.

#### G3.6 Tracking bắt buộc trước khi chạy 2027 (hạn 31/12/2026)

1. `source` trên `premium_payment_scr_view`. Thêm event `purchase_success` server-side vào BQ (gồm web/chuyển khoản) và join theo `userId`.
2. User property `premium_type` (none, 3M, 12M, lifetime, MIA) có trên 100% user. Thêm `target_level`, `exam_version`, `exam_date`.
3. Toàn bộ `*_scr_view` log trong `initState()`, kể cả HSKK result và Shooter. Khôi phục event kết quả test Từ vựng.
4. Tracking spec diff + checklist QA event cho mỗi release. Dashboard cảnh báo khi event giảm hoặc tăng >50% sau release.
5. Một định nghĩa DAU/MAU, D1/D7/D30 cho cả HSK và TOPIK, và một dashboard cohort.
6. Xin backfill BQ (nếu được) để có baseline năm.

#### G3.7 Xung đột với chiến lược đã chốt (cần BO xác nhận)

| Đề xuất | Xung đột | Lý do vẫn đề xuất |
|---|---|---|
| D30 ≥2,5% dời sang Q4/2027, thêm Gate 1b | Gate 1 STRATEGY đặt ở Q4/2026 | Không có sản phẩm retention nào ship trong 2026, nên không có gì để chấm |
| DAU/MAU 8% (2027) | NSM ≥10%; Trục 0 ≥9% | 9 tháng đứng yên ở 5,9%. TOPIK chưa đạt 9% dù có Wrong drill |
| CR ≥1,5%; doanh thu ~3,9B | HSK strategy: 700M/tháng, CR 2% → 6–8%. Lộ trình $400K/2028 (≈10B VND theo tỷ giá ngầm định 23,05B = $920K) cần ~+86%/năm | Mục tiêu cũ không có baseline. +36% là mức giữ được thị phần |
| "Học" = tools (SRS, Pronunciation) + kỹ năng đầu ra, không xây Learning Path bài bản | STRATEGY Trục 1 định nghĩa "Học = Learning Path"; Q4 plan đã chọn tool-first | Persona và dữ liệu cho thấy user dùng app bổ trợ trung tâm. Cần BO chốt định nghĩa "Học+Luyện live" cho Gate |
| Không rollout Học+Luyện sang TOPIK trước Gate 1b | Đúng với Gate 1 STRATEGY | – |
| Thị trường VN-first, ID organic, dừng TH paid | Q4 plan chọn VN + TH | TH lỗ nặng nhất T8–T9 |

### G4. Câu hỏi mở cho BO/PO

> **Tóm tắt:**
> - 5 câu cần trả lời trước khi chốt plan 2027: cách chấm Gate 1, mô hình giá, tỷ lệ nguồn lực Beginner/ôn thi, baseline doanh thu 2025, thứ tự pilot HSK/TOPIK.

1. **Gate 1 đo bằng D30 nào?** Internal, GA4 hay BQ; Android hay toàn bộ; cohort tháng nào? "Học+Luyện live" theo định nghĩa của STRATEGY (Learning Path) hay của Q4 plan (tool-first)? Nếu fail, BO có chấp nhận phương án gia hạn tới Gate 1b (Q2/2027) thay vì kill không, và ngưỡng margin [BO-only] là bao nhiêu?
2. **Mô hình giá:** tiếp tục để gói vĩnh viễn chiếm ~80% doanh thu, hay chấp nhận rủi ro doanh thu ngắn hạn để thử 12M/subscription và gói Starter?
3. **Ưu tiên tệp 2027:** chia nguồn lực giữa Beginner/HSK1 (~2/3 NU, CR 0,10–0,13%) và HSK2–4 ôn thi (nguồn tiền chính) theo tỷ lệ nào? 10% dev cho HSK trong STRATEGY 2027 có đủ cho cả nội dung 3.0 cấp 4–6 lẫn AI Nói/Viết không?
4. **Baseline doanh thu:** bảng 2.2 STRATEGY ghi HSK FY2025 "$36K (12,5%)", nhưng 12,5% của $920K là ~$115K. Doanh thu chính thức 2025 là bao nhiêu, và mục tiêu 700M/tháng có còn hiệu lực cho 2027 không?
5. **Thứ tự pilot:** TOPIK có tín hiệu tốt hơn (DAU/MAU GA4 6,86% so với HSK 5,9%, cohort D30 2,06%, upsell 6,1%). Có nên giữ thứ tự "HSK validate → TOPIK" không, hay cho TOPIK chạy song song một phần Habit/Error Notebook để không phụ thuộc vào HSK?

### G5. Bổ sung từ đánh giá độc lập thứ hai (06/10/2026)

> **Tóm tắt:**
> - D30 cohort T8 là 1,54%. Nhóm chọn HSK1–6 ở onboarding đã đạt 2,1–3,5%; Beginner (1,08%) và nhóm không chọn level (1,25%) kéo cả cohort xuống.
> - 61,3% MAU chỉ mở app 1 ngày/tháng. DAU/MAU thấp hơn cùng kỳ (6,25% → 5,9%). User từ quảng cáo trả phí có D30 1,20%, thấp hơn organic Google Play (1,94%).
> - Baseline D1 Beginner 7,1% nhiều khả năng sai (đo lại 18,0%). Cần chốt `onboarding_level` cố định và một định nghĩa activation.

> Một agent Senior PM thứ hai rà lại cùng bộ dữ liệu và tự chạy thêm 9 query read-only trên BQ/GA4 (Q-1 → Q-9, danh sách ở G5.4). Kết luận chung **trùng với G1–G4**. Mục này chỉ ghi phần **mới**: số liệu chưa có, chỗ cần hiệu chỉnh baseline, và khuyến nghị 2027 bổ sung. Q-4 đã được chạy lại độc lập và khớp (70.516 user; 61,3% chỉ active 1 ngày; DAU/MAU 6,26%).
>
> Lưu ý định nghĩa: Q-1/2/4/5/6/9 dùng active = có `session_start` hoặc `user_engagement` trong ngày, chỉ tính ANDROID+IOS. `session_start` nằm trong danh sách event thụ động của báo cáo chính, nhưng luôn đi kèm `user_engagement` nên lệch không đáng kể.

#### G5.1 Số liệu mới

| # | Phát hiện | Số liệu | Nguồn | Hàm ý cho 2027 |
|---|---|---|---|---|
| 1 | **Gap Gate 1 nằm ở Beginner và onboarding, không phải toàn app** | D30 cohort `first_open` 07–31/8: tổng **1,54%** (Android 1,40%, iOS 1,70%). Theo level chọn ở onboarding: HSK1 2,12% · HSK2 2,12% · HSK3 2,08% · **HSK4 2,50%** · HSK5 3,09% · HSK6 3,50%. **Beginner 1,08%** (14.219 user, 45% cohort). **Không chọn level 1,25%**, D1 chỉ 8,3% (5.617 user, 18%) | Q-1, Q-2 | Tệp có ý định thi đã sát hoặc đạt ngưỡng 2,5%. Gate 1b nên báo cáo **theo phân khúc level**; nguồn lực retention dồn vào Beginner + luồng không chọn level |
| 2 | **Thói quen gần như bằng 0, kể cả ở user cũ** | T9: **61,3% MAU chỉ active 1 ngày/tháng**; 28,9% active 2–3 ngày; 8,7% active 4–9 ngày; **1,1% active ≥10 ngày**. User cũ: DAU/MAU 6,36%, 63,2% chỉ 1 ngày. User mới: 6,14% | Q-4, Q-5 | Bác bỏ giả thuyết "user mới làm loãng". Củng cố NSM Weekly Learning Days (G3.2). Baseline đề xuất: **% MAU active ≥4 ngày/tháng = 9,8%** |
| 3 | **Đi lùi so với cùng kỳ** | T9/2025: MAU app 68.517, DAU/MAU **6,25%**. T9/2026: MAU 66.940 (−2,3%), DAU/MAU 5,9% | Q-7 (GA4) | Đặt mục tiêu DAU/MAU 2027 so với cả baseline YoY, không chỉ T9/2026 |
| 4 | **User từ quảng cáo trả phí giữ chân kém nhất** | D30 cohort T8: paid (cpc) **1,20%** · Google Play organic **1,94%** · direct 1,64% · Facebook 1,45%. Ads chiếm 60,8% ME T9 ([[2026-09-marketing-migii-hsk]]) | Q-6 | UA tối ưu theo D30/LTV của cohort, không theo CPI. Cần MMP/SKAN vì phần lớn iOS bị ghi là "direct" |
| 5 | **Activation ngày 0 (định nghĩa rộng)** | 28,1% user mới (01–22/9) hoàn thành ≥1 bài, đề hoặc flashcard ngày 0. Android 23,4%, iOS 32,0% | Q-8 | G3.2 dùng baseline thành phần (Nghe 13,5%, đề 10,1%), nên hai con số không mâu thuẫn mà khác định nghĩa. Cần chốt **một** định nghĩa activation trước Q1/2027 |
| 6 | **Người mua "ngủ" sớm sau khi mua** | 281 người mua proxy 07–31/8, trong 30 ngày sau mua: trung vị **4 ngày active**; **13,9% không quay lại ngày nào**; 76,2% active tuần 1; **37,4% còn active tuần 4** | Q-9 | Chỉ báo churn sớm cho renewal/upsell. Đề xuất KPI "người mua active tuần 4" và onboarding riêng cho premium (kế hoạch học tới ngày thi) |
| 7 | **Tỷ lệ người mua theo thị trường và nền tảng** (proxy BQ) | T9: VN 62.616 user chủ động, 275 người mua (0,44%). JP và US 1,81% nhưng chỉ 884 và 386 user; ID 0,28%; TH 0,26%. 278/345 người mua là iOS: tỷ lệ ~0,63% iOS so với ~0,23% Android | Q-3 | Proxy thiếu đơn chuyển khoản/Web nên lệch về iOS. Chưa đủ cơ sở mở thị trường mới; JP/US chỉ đáng thử organic |

#### G5.2 Hiệu chỉnh baseline trong G3.2

| KPI | Baseline đang ghi ở G3.2 | Đo lại | Đề xuất |
|---|---|---|---|
| **D1 Beginner** | 7,1% (lấy từ data brief) | **18,0%** khi level = level chọn ở onboarding (Q-2) | Baseline 7,1% nhiều khả năng sai, vì param `level` bị ghi đè khi ~74% Beginner chuyển sang HSK1. **Chốt level = `onboarding_level` bất biến**, rồi đặt lại mục tiêu (đề xuất D1 Beginner ≥22%, D30 Beginner ≥2,0%) |
| D30 NU | 1,3–1,5% | 1,54% (cohort T8) | Khớp. Thêm cột D30 theo phân khúc level |
| Activation D0 | Thành phần ~10–14% | 28,1% (định nghĩa rộng) | Chọn một định nghĩa. Nếu dùng định nghĩa rộng: mục tiêu ≥40% |
| **CR** | 1,123% (PBI) | Repo đang có **3 định nghĩa**: đơn/User tổng (PBI) 1,123%; `in_app_purchase`/active (GA4) 0,10–0,39% theo level; người mua proxy/active (BQ) 0,47% | Dùng PBI làm KPI chính thức; thêm CR theo `userId` backend sau khi join được đơn hàng (G3.6 #1) |

#### G5.3 Khuyến nghị 2027 bổ sung

| Quý | Bổ sung | Lý do (G5.1) | KPI đề xuất |
|---|---|---|---|
| Trước 31/12/2026 | Thêm `onboarding_level` (bất biến) vào G3.6 #2. Tính lại D1/D7/D30 theo level cho cohort T7–T11 | #1, G5.2 | Có baseline D30 theo level cho ≥3 cohort |
| Q1/2027 | Onboarding v2 xử lý riêng **luồng không chọn level** (18% NU, D1 8,3%): mặc định đề xuất level qua 3 câu test, không để trống | #1 | % NU không có level: 18% → ≤8% |
| Q1/2027 | Theo dõi KPI thói quen: **% MAU active ≥4 ngày/tháng** song song với Weekly Learning Days | #2 | 9,8% → 14% (Q2) → 18% (Q4/2027) |
| Q2/2027 | Gate 1b chấm D30 **toàn cohort và theo phân khúc** (Beginner / HSK1–3 / HSK4+) | #1 | Toàn cohort ≥2,0%; HSK1+ ≥2,5% |
| Q2/2027 | Premium onboarding: kế hoạch học tới ngày thi ngay sau mua, push theo deck ôn | #6 | Người mua active tuần 4: 37,4% → ≥50% |
| Q3/2027 | Phân bổ UA theo D30/LTV cohort; giảm tỷ trọng kênh paid có D30 < organic | #4 | D30 paid 1,20% → ≥1,8%; Me/Re ≤30% |
| Q4/2027 | Chỉ thử JP/US qua organic/ASO nếu tỷ lệ người mua (theo đơn backend) vẫn > VN | #7 | Không chi paid trước khi có dữ liệu đơn backend |

#### G5.4 Truy vấn tự chạy

BQ `migii-hsk.analytics_283900292`, GA4 Data API `product=hsk`, chạy read-only ngày 06/10/2026, chỉ ANDROID+IOS.

| Mã | Nội dung | Khung / định nghĩa |
|---|---|---|
| Q-1 | D1/D7/D30 cohort `first_open` 07–31/08 theo nền tảng | Active = `session_start`/`user_engagement` đúng ngày N; quét tới 01/10. Tổng 31.330 user |
| Q-2 | D1/D7/D30 cùng cohort theo level chọn ở onboarding | Level = `choose_level_(beginner\|HSK\d)_click` cuối cùng |
| Q-3 | User chủ động T9 theo quốc gia × nền tảng; người mua proxy | Loại event thụ động; quốc gia lấy giá trị phổ biến nhất; người mua = `in_app_purchase` ∪ `purchase_completed` ∪ `survey_after_purchase_*`. 73.852 user, 345 người mua |
| Q-4 | Phân bổ số ngày active/user T9; DAU/MAU từ số ngày active | `COUNT(DISTINCT event_date)` có `session_start`/`user_engagement`. 70.516 user (đã chạy lại, khớp) |
| Q-5 | Như Q-4, tách user mới T9 và user cũ | 38.820 user cũ, 31.696 user mới |
| Q-6 | D1/D7/D30 cohort T8 theo `traffic_source` | cpc gộp thành "paid" |
| Q-7 | MAU, DAU T9/2025 | GA4, `eventName*=(user_engagement\|screen_view)`, theo `streamName` (2 stream app) và theo ngày |
| Q-8 | % user mới (01–22/9) hoàn thành ≥1 bài ngày 0 | `(listen\|read\|write)_kind_submit_click`, `trial_exam_(full\|skill\|adv)_submit_click`, `roadmap_get_submit_click`, `*_result_scr_view`, `theory_vocab_flc_doing_scr_view`, `theory_character_flc_scr_view` |
| Q-9 | Số ngày active trong 30 ngày sau mua của người mua proxy 07–31/08 | 281 người mua |

**Giới hạn:**
- Q-2 mới đo trên một cohort (T8, mùa FOMO HSK 3.0), chưa kiểm định mùa vụ.
- Q-3 và Q-9 dùng proxy người mua thiếu đơn chuyển khoản/Web.
- Q-6: phần lớn user iOS bị ghi là "direct".

<!-- SOURCES: strategy/STRATEGY_4M_2026-2028.md; strategy/migii-hsk-strategy-2026.md; reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md (+ .xlsx: 0_README, 1_Nen_tang, 2b_Users, 8_Retention_W1_BQ, 9_Lift_nguoi_mua_BQ, 10_User_moi_D0_BQ, 11_Phan_khuc_T9_BQ, 13_Tracking_issues); operations/quarterly/2026-Q2-HSK-plan.md; operations/quarterly/2026-Q4-product-hsk.md; reports/analysis/2026-09-21-hsk-q4-planning-data-brief.md; reports/analysis/2026-10-06-hsk-upsell-renewal.md; reports/monthly/marketing/migii-hsk/2026-09-marketing-migii-hsk.md; reports/analysis/2026-09-28-hsk-premium-entry-flow-by-feature-level.md; reports/analysis/2026-09-28-hsk-cr-drop-v2345-root-cause.md; reports/quarterly/2026-Q1-HSK-product-health.md; data/operational/research/chinese/market-research/2026-09-hsk-beginner-h4-pain-points-pool-consolidated.md; data/operational/product/2026-09-22-hsk-user-persona-interview-01.md; data/operational/product/2026-08-03-hsk30-research.md; data/operational/research/chinese/competitors/2026-09-21-hsk-app-review-pain-points-converted.md; reports/analysis/2026-10-06-topik-feature-effectiveness-t1-t9.md; reports/analysis/2026-10-06-topik-upsell-renewal.md -->

---

## Phụ lục A. Mapping tính năng → event (GA4 Data API, `eventName` full-match regex)

> **Tóm tắt:**
> - Regex xác định mỗi tính năng gồm những event nào. Bỏ các event landing/impression tự hiện (tab, popup, banner). Lý thuyết đo bằng event cấp bài.

| Tính năng | Regex |
|---|---|
| Thi thử | `trial_exam_(level_click\|full_.*\|skill_.*\|adv_.*)` (không gồm `trial_exam_scr_view`: tab landing) |
| Đề HSK 3.0 | `trial_exam_hsk3_.*` |
| Đấu trường / Thi online | `online_trial_exam_(start_click\|doing_scr_view\|finish_click\|result)\|online_exem_scr_view\|click_special_arena` |
| Đề dự đoán | `forecast_(list_scr_view\|item_click\|detail_scr_view\|start_click\|result_scr_view\|view_answer_click\|paywall_scr_view\|package_click\|payment_.*\|ai_.*)` (không gồm popup tự hiện) |
| Nghe | `listen_.*\|listening_.*` |
| Đọc | `read_.*\|reading_.*` |
| Viết | `write_.*\|writing_.*` |
| HSKK | `hskk_.*\|HSKK_.*` |
| Lộ trình | `roadmap_(get_started_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_.*\|get_submit_click\|accomplishment_.*)` (không gồm `roadmap_scr_view`, `roadmap_start_scr_view`: tab landing) |
| Từ vựng | `theory_vocab_(unit_scr_view\|unit_click\|kind_click\|test_.*\|flc_.*\|flip_card_.*\|shooter_.*\|word_click\|detail_scr_view\|practice_btn_click\|all_words_scr_view\|search_click\|status_click\|filter_click)\|home_saved_vocabulary_click` |
| Hán tự | `theory_character_(unit_.*\|kind_click\|flc_.*\|test_.*\|writing_click\|choose_word_click\|type_word_click\|search_click)\|theory_hanzi_.*` |
| Ngữ pháp | `theory_gram_(unit_.*\|search_click)\|theory_grammar_.*\|home_saved_grammar_click` |
| Giải thích câu hỏi | `explain_question_.*` |
| Tài liệu | `document_scr_view\|home_document_click` |
| Beginner hub | `beginner_.*` |
| Practice adoption | `listen_.*\|read_.*\|write_.*\|hskk_.*\|HSKK_.*` |

Cặp completion được ghi trong sheet `4_Completion` của file xlsx. BigQuery dùng cùng mapping, viết bằng `REGEXP_CONTAINS`.

## Phụ lục B. Phương pháp & cách lấy dữ liệu

> **Tóm tắt:**
> - Cách lọc user thụ động, các truy vấn GA4/BQ đã dùng, cách đếm đơn hàng theo SKU và version theo tháng, đủ để tái lập báo cáo kỳ sau.

**1. Phạm vi và loại user thụ động**
- Chỉ tính 2 stream app (`Migii HSK` = iOS, `Migii HSK Android`), không tính stream web.
- **GA4 API:** MAU chủ động = `activeUsers` với `dimension_filter = eventName*=(user_engagement|screen_view)`, `dimensions=month,streamName`, cộng 2 stream app. DAU = cùng filter với `dimensions=date,streamName`; DAU/MAU = DAU trung bình tháng / MAU.
- **BigQuery:** loại event `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, `first_open`. Phần phân khúc lọc thêm `platform IN ('ANDROID','IOS')`.

**2. Các truy vấn GA4 Data API** (`ga4_run_report`, `product=hsk`, `start_date=2026-01-01`, `end_date=2026-09-30`)

| Nhóm chỉ số | dimensions | metrics | dimension_filter |
|---|---|---|---|
| MAU chủ động, engagement | `month,streamName` | `activeUsers,newUsers,userEngagementDuration,sessions` | `eventName*=(user_engagement\|screen_view)` |
| DAU | `date,streamName` | `activeUsers` | như trên |
| Reach & độ sâu | `month,streamName` | `activeUsers,eventCount` | `eventName*=<regex>` (Phụ lục A) |
| Event × tháng (completion, phễu, survey) | `eventName,month` | `activeUsers,eventCount` | `streamName~=Migii HSK` |
| Tần suất tính năng | `date,eventName` | `activeUsers` | regex các event chính |
| Nguồn paywall | `month,customEvent:source` | `activeUsers,eventCount` | `eventName==premium_scr_view` / `unlock_scr_view` / `premium_payment_scr_view` |

**3. Truy vấn BigQuery** (`ga4_bq_query`, `product=hsk`, `_TABLE_SUFFIX BETWEEN '20260806' AND '20260930'`)
- **Retention theo tính năng:** d0 = MIN(ngày) user dùng tính năng (07/08–23/09). D1 = active đúng ngày d0+1; W1 = active ít nhất 1 ngày trong d0+1…d0+7.
- **Người mua:** buyer = MIN timestamp của `in_app_purchase` / `purchase_completed` / `survey_after_purchase_*` / `midautumn_spin`. Tính năng "dùng trước khi mua" là event có timestamp < thời điểm mua. Lift = %buyer / %non-buyer.
- **User mới:** first_open 07/08–22/09, có `home_scr_view` ngày 0. D1/D7 = có `session_start`/`user_engagement` đúng ngày d0+1 / d0+7.
- **Phân khúc T9:** level = giá trị `level` xuất hiện nhiều nhất trên `home_scr_view`; Premium = `is_premium='true'` hoặc có event mua.

**4. Đơn hàng:** sheet HSK được unpivot từ `goi_mua_i / order_id_i / thoi_gian_tao_i`, dedupe theo `order_id`, lọc 01/01–30/09/2026, bỏ `manual_grant_ai_quota_10`. Nhóm SKU:
- `pre3/6/12/forevermonths` → Premium thường
- `migii_hsk_mia_3months/12months/lifetime` → Premium kèm MIA
- `mia_token*`, `migii_hskk_ai_*` → MIA/AI add-on
- `migii_hsk_mia_custom` → quà tặng / cấp tay lượt AI, tách khỏi tổng đơn
- `prediction_*` → Đề dự đoán
- `pre5/7/15days`, `pre1months` → Premium ngắn/tặng

**5. Version theo tháng** (version chiếm đa số): T1 2.3.20–22 · T2 2.3.23–25 · T3 2.3.26–27 · T4–T5 2.3.28–29 · T6 2.3.30–34 · T7 2.3.35–37 · T8 2.3.38–42 · T9 2.3.43–50.

---

## Related

- Chiến lược: [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]] · [[2026-Q2-HSK-plan]] · [[2026-Q4-product-hsk]]
- Phương pháp: [[sop-feature-effectiveness-ytd]] · báo cáo cùng khung [[2026-10-06-topik-feature-effectiveness-t1-t9]]
- Đánh giá HSK trước đó: [[2026-09-05-hsk-feature-effectiveness-3week]] · [[2026-09-18-hsk-event-tracking-audit]] · [[2026-09-29-hsk-shooter-event-spam-root-cause]] · [[2026-10-06-hsk-upsell-renewal]]
- Bẫy tracking: [[hsk-bq-purchase-tracking-gotchas]]
