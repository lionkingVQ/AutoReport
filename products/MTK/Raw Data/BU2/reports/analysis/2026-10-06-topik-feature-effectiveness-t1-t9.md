---
title: "Đánh giá hiệu quả tính năng Migii TOPIK — T1→T9/2026"
date: 2026-10-06
role: product
product: migii-topik
source: GA4 Data API (property TOPIK, 01/01–30/09/2026) · BigQuery `migiitopik.analytics_309406280` (06/08–30/09/2026) · data/raw/purchase-history-2024-06_2026-10.xlsx · báo cáo marketing tháng
tags: [topik, feature-effectiveness, analysis, ytd-2026]
---

# Đánh giá hiệu quả tính năng Migii TOPIK — T1→T9/2026

**Kỳ đánh giá:** 01/01 → 30/09/2026 (9 tháng)
**Đơn vị phân tích:** chỉ tính **user chủ động**. Đã loại user chỉ nhận thông báo, gỡ app, cập nhật app/OS (xem Phụ lục B).
**File đi kèm:**
- [[2026-10-06-topik-feature-effectiveness-t1-t9.xlsx]]: 15 sheet số liệu theo tháng.
- `2026-10-06-topik-feature-effectiveness-t1-t9.html`: dashboard biểu đồ, có phụ lục phương pháp và cách lấy dữ liệu.

---

## Executive Summary

> Dành cho BO, đọc trong khoảng 1 phút. Số liệu đã QC lại ngày 06/10: loại event tự động `EPS` khỏi DAU/MAU, gộp event nâng cấp mới `practice_unclock_click` của Luyện tập. Chi tiết ở TL;DR, mục A–F và mục G (đánh giá Senior PM).

**Nhận định chung:** TOPIK 2026 là sản phẩm **có lãi, chuyển đổi tốt nhưng không lớn lên**. Doanh thu 9 tháng chỉ nhỉnh hơn cùng kỳ, trong khi tệp user co lại và thói quen dùng app hằng ngày đi lùi. Tăng trưởng đến từ việc khai thác tốt tệp cũ chứ không từ mở rộng tệp.

**Sức khỏe sản phẩm cuối T9/2026:**

| Chỉ số | Thực tế | Mục tiêu | Đánh giá |
|---|---|---|---|
| Doanh thu T1–T9 | 3.894,8M = 72% kế hoạch năm 5,4B; ~+3% YoY (kế hoạch +30%) | Q4 cần ~500M/tháng | 🔴 |
| MAU chủ động T9 | 53,5K, −8,1% YoY; New User (PBI) −24,9% YoY | – | 🔴 |
| DAU/MAU T9 | 7,75% (BQ) / 6,86% (GA4); T9/2025 7,18% | ≥9% cuối Q3; North Star 10% | 🔴 đi lùi YoY |
| D30 user mới (cohort T8) | 2,15% (TOPIK II 3,41%; Android 1,82%) | 2,5% Q3, 3,0% Q4 | 🟡 cải thiện so với Q2 nhưng chưa đạt |
| Practice adoption | 35,6% | 45% Q3 | 🔴 |
| CR (PBI) T9 | 2,42% | >2,2% | 🟢 |
| Renewal / upsell (số sạch) | 5,9% / 6,1% | – | 🔴 renewal yếu |

**5 điều quan trọng nhất:**
1. **Từ vựng là trụ cột.** 40–44% MAU dùng mỗi tháng, là nguồn #1 đưa user vào màn thanh toán. Hai đợt nâng cấp module (T8–T9) tăng độ sâu sử dụng, không làm giảm lượt luyện tập.
2. **TOPIK II là nửa số người mua** (≈22% MAU, ≈50% người mua). Khi so trong cùng level, tín hiệu ra tiền bền nhất là **Lộ trình (~2,6x)** và **Từ vựng nâng cao (2,1–3,7x)**. Viết/Nói hữu ích nhưng lift chỉ 1,4–1,6x, thấp hơn nhiều so với con số toàn app.
3. **Module Đề thi có vấn đề sau UI v2 (25/5).** Đề Full TOPIK II chỉ 14% user hoàn thành, kể cả Premium cũng chỉ 18%. Với TOPIK I, tỷ lệ hoàn thành giảm vì user free được làm đề, không phải vì ít người nộp hơn. Lượng user chạm paywall Đề thi giảm mạnh và cần kiểm tra lại luồng gating.
4. **Doanh thu phụ thuộc mùa thi, và vòng đời người mua bị bỏ ngỏ.** Đơn Đề dự đoán giảm qua các kỳ (165 → 81 → 98; kỳ 108 mới có 6 đơn vì mở bán muộn 29–30/9, cần hậu kiểm cuối T10). Có ~2.800 kỳ premium sắp hết hạn trong khi renewal chỉ 5,9%. Người mua vẫn dùng app (51,5% còn active tuần 4), nên đây là đòn bẩy rẻ nhất: đưa renewal lên 15% ≈ +200M/năm.
5. **Đo lường đang làm sai lệch quyết định.** Ba lỗi đã phát hiện và sửa trong báo cáo này: event `EPS` làm phồng DAU/MAU (8,8% → 7,75%); nút nâng cấp Luyện tập đổi event từ v1.9.99 khiến tỷ lệ chuyển đổi trông như giảm từ 34% xuống 8% (thực tế ~25–29%); Premium V2 không gắn `source`. Ngoài ra Retention Bundle (Streak/Daily Mission), ưu tiên P0 của chiến lược từ Q2, vẫn chưa ship.

**Ưu tiên Q4/2026:**
1. Hậu kiểm và đẩy bán Đề dự đoán 108; dựng luồng nhắc gia hạn trước hạn (D-14/D-7) trước khi gói 12M đầu tiên hết hạn (01/2027).
2. Audit luồng Đề thi sau UI v2: gating, lưu tiến độ và làm theo phần cho Đề Full TOPIK II.
3. Sửa tracking P0: event `EPS`, `source` cho `practice_unclock_click`, `paywall_topik_view_scr` và Premium V2, tracking Tài liệu.
4. Dừng phát triển Đấu trường TOPIK (0 chuyển đổi); gắn monetization vào Đấu trường Từ vựng.

**Đề xuất 2027 (chi tiết ở G3):** chiến lược năm *"Giữ người học giữa các kỳ thi, bán theo vòng đời kỳ thi, thắng TOPIK II bằng kỹ năng đầu ra"*.
- Q1: Habit loop (SRS, Nhiệm vụ hôm nay, streak) và renewal engine.
- Q2: luồng Viết TOPIK II từng câu với AI chấm; Đề Full TOPIK II có lưu tiến độ.
- Q3: Exam-Readiness Score; chấm Gate T.
- Q4: scale có kiểm soát.
- Mục tiêu đề xuất: doanh thu ~6,2B (+20%), DAU/MAU 9% (BQ), D30 2,8%, renewal 15%.

**Cần BO quyết:**
1. Cho TOPIK chạy Habit loop (Trục 0) từ Q1/2027 mà không chờ kết quả Gate của HSK?
2. Có thêm **Gate T (Q3/2027)** riêng cho TOPIK không, để TOPIK có thể pilot Học+Luyện độc lập nếu HSK fail?
3. Chốt baseline doanh thu 2025: repo đang có 3 con số mâu thuẫn, nên mục tiêu 2027 phụ thuộc vào con số được chọn.
4. "STAR scale aggressively" trong 2027 nghĩa là mở rộng tệp (chấp nhận Me/Re cao hơn) hay tiếp tục khai thác tệp hiện có?

---

## TL;DR

| # | Kết luận | Bằng chứng chính |
|---|---|---|
| 1 | **Từ vựng là trụ cột về cả quy mô lẫn doanh thu**, ổn định suốt 9 tháng | Reach 40–44% MAU. Là **nguồn #1 vào màn thanh toán**, chiếm 58% lượt có source trong 9 tháng (T1: 44% → T9: 69%). W1 retention 44,1% (toàn app 33,3%). Độ sâu tăng 19,2 → 23,1 event/user |
| 2 | **UI v2 (25/5) gây tác dụng phụ lớn ở module Đề thi** 🔴 | Completion Đề Full TOPIK I **40% → 26%** (số user nộp không đổi; giảm vì free được làm đề), TOPIK II **23% → 14%** (giảm thật, Premium cũng chỉ 18%) từ T6. Traffic paywall từ `full_test` **2,1K → 0,3K user/tháng (−85%)**. Lý thuyết dạng bài −67% so với đỉnh. Tài liệu mất tracking từ T8 |
| 3 | **TOPIK II là nửa số người mua; Lộ trình và TV nâng cao là tín hiệu ra tiền bền nhất** | Lift toàn app: Viết 3,65x, Nói 3,22x, TV nâng cao 3,06x. Nhưng so trong cùng tệp TOPIK II thì Viết chỉ 1,61x, Nói 1,36x; **Lộ trình ~2,6x và TV nâng cao 2,1–3,7x ở cả hai level** (mục G). TOPIK II ≈ 22% MAU, ≈ 50% người mua |
| 4 | **Gamification giữ chân tốt nhưng chưa ra doanh thu** | Đấu trường TV: reach 13–14,5%, W1 48,5%, nhưng chỉ khoảng 10 đơn. Đấu trường TOPIK: reach 12%, **0 chuyển đổi** sau 2 phase |
| 5 | **Bright spot: Làm lại câu sai / Wrong drill** | Reach 2,7% → 7,3% (×2,7). **W1 57,4%, cao nhất trong các tính năng** |
| 6 | **Monetization 2026 dựa vào mùa thi + Đề dự đoán**, nhưng **kỳ 108 đang hụt** 🔴 | 105: 165 đơn · 106: 81 · 107: 98 · **108: 6 đơn trong T9** (mở bán muộn 29–30/9; thẻ home chỉ 138 user thấy; hậu kiểm cuối T10) |
| 7 | **KPI cấp sản phẩm cuối Q3 chưa đạt** | Practice adoption **35,6%** (mục tiêu Q3 45%). DAU/MAU T9 **7,75%** (BQ) / 6,86% (GA4), thấp hơn T9/2025 (7,18% GA4); mục tiêu ≥9%, North Star 10%. Doanh thu T7–T9 377 / 468 / 413M (mục tiêu ≥520M/tháng) |

**Ưu tiên Q4:**
1. Audit và sửa luồng Đề thi sau UI v2.
2. Mở bán Đề dự đoán 108 ngay.
3. Đẩy Viết/Nói/TV nâng cao tới tệp TOPIK II.
4. Gắn monetization vào Đấu trường TV, dừng phát triển Đấu trường TOPIK.
5. Làm Retention Bundle (Streak/Daily Mission), vì đến giờ vẫn chưa triển khai.

> 🔎 **Mục G** có đánh giá độc lập của Senior PM: scorecard chỉ số 2026, 9 vấn đề cần cải thiện, phản biện các kết luận trong báo cáo (lift theo level, DAU/MAU, UI v2), và **khuyến nghị 2027** (chiến lược năm, hệ thống chỉ số, Gate T, roadmap theo quý, danh sách dừng/giảm, tracking bắt buộc), kèm 11 truy vấn tự chạy.

---

## 0. Bối cảnh & nguồn dữ liệu

> **Tóm tắt**
> - Xu hướng T1–T9 lấy từ GA4 Data API; BigQuery chỉ có từ 06/08/2026 nên chỉ dùng phân tích sâu T8–T9. Đơn hàng lấy từ file purchase-history, doanh thu từ báo cáo marketing.
> - MAU chủ động dao động 46–68K/tháng theo mùa thi (đỉnh T6). T9 là 53,5K. Thời gian dùng đạt đỉnh T3 (kỳ 105).
> - Doanh thu lũy kế 3.894,8M = 72% kế hoạch 5,4B sau 75% thời gian; Q4 cần ~500M/tháng.

| Hạng mục | Chi tiết |
|---|---|
| Xu hướng T1–T9 | **GA4 Data API** (`ga4_run_report`, product=topik). BigQuery export chỉ có dữ liệu từ **06/08/2026**, nên không dùng BQ cho T1–T7 |
| Phân tích sâu T8–T9 | **BigQuery** `migiitopik.analytics_309406280`: retention theo tính năng, free/premium, level, người mua |
| Đơn hàng | `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet TOPIK (giao dịch active=1, dedupe theo order_id) |
| Doanh thu | Báo cáo marketing tháng: [[2026-Q1-TOPIK-marketing]], [[2026-05-marketing-migii-topik]] … [[2026-09-marketing-migii-topik]] |
| Đánh giá đã có (dùng lại kết luận, không tính lại) | [[2026-09-05-topik-module-tu-vung-phase1-evaluation]], [[2026-09-24-topik-module-tu-vung-phase2-evaluation]], [[2026-09-28-topik-widget-flow-funnel]], [[2026-09-30-topik-su-kien-tho-ngoc-evaluation]], [[2026-10-05-topik-writing-flow]], [[2026-10-06-topik-upsell-renewal]] |
| Action log | [[2026-Q1-topik-action-converted]], [[2026-Q2-topik-action-converted]], [[2026-Q3-topik-action-converted]] |

### Nền tảng theo tháng

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| **MAU chủ động** | 56.277 | 46.472 | 63.412 | 61.727 | 52.541 | **68.101** | 66.934 | 60.951 | 53.520 |
| activeUsers thô | 59.213 | 48.383 | 67.101 | 65.518 | 55.967 | 72.322 | 69.863 | 64.372 | 56.624 |
| New users | 27.375 | 18.998 | 34.446 | 32.117 | 24.013 | 40.993 | 36.072 | 30.697 | 24.441 |
| Phút engagement/MAU/tháng | 22,5 | 21,1 | **29,3** | 28,0 | 24,0 | 20,8 | 21,0 | 21,8 | 23,0 |
| Practice adoption (% MAU) | 33,1% | 28,4% | 36,9% | 37,2% | 34,0% | 37,1% | 36,9% | 37,3% | 35,6% |
| Doanh thu (triệu VND) | 405,1 | 363,0 | **618,3** | 503,9 | 336,5 | 409,7 | 376,9 | 468,0 | 413,4 |

- **Mùa vụ chi phối toàn bộ chỉ số.** Các kỳ thi là TOPIK 105 (T3), 106 (T4), 107 (T7) và 108 (T10). T3 là tháng đỉnh về doanh thu và thời gian dùng. T6–T7 đỉnh MAU nhờ NU từ TW/TH/HK, nhưng thời gian/user lại thấp nhất.
- Lũy kế doanh thu T1–T9 là **3.894,8M**, đạt **72%** mục tiêu năm 5,4B sau 75% thời gian. Q4 cần trung bình **~500M/tháng**.

---

## A. Tính năng lõi: xu hướng T1→T9

### A1. Reach (% MAU chủ động)

> **Tóm tắt**
> - Từ vựng giữ reach ổn định 40–44% MAU; Nghe, Đọc, Lộ trình tăng nhẹ trong năm.
> - Ngữ pháp giảm từ 29,5% xuống 22,0% sau khi bị gating (T5); Đề thi giảm từ ~19% xuống 14–16% từ T5.
> - Làm lại câu sai tăng gấp 2,7 lần (2,7% → 7,3%). Đấu trường TV ra mắt T6, đạt 13–14,5%.
> - ⚠️ Tài liệu gần như về 0 từ T8, nghi mất tracking hoặc mất entry point sau UI v2.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Xu hướng |
|---|---|---|---|---|---|---|---|---|---|---|
| **Từ vựng** | 40,7 | 35,9 | 44,5 | 42,9 | 41,9 | 43,8 | 44,1 | 42,6 | **40,5** | → ổn định |
| **Nghe** | 23,1 | 20,2 | 25,4 | 25,6 | 23,6 | 27,1 | 27,2 | 27,5 | 25,2 | ↗ |
| **Đọc** | 21,7 | 18,6 | 24,7 | 25,1 | 22,2 | 23,8 | 23,4 | 23,9 | 23,5 | ↗ nhẹ |
| **Ngữ pháp** | 27,3 | 22,7 | 29,5 | 28,2 | 25,9 | 24,7 | 25,6 | 24,8 | **22,0** | ↘ từ T5 |
| **Lộ trình** | 13,6 | 11,5 | 16,1 | 16,5 | 15,9 | 19,1 | 19,4 | 18,9 | 17,3 | ↗ |
| **Đề thi TOPIK** | 17,8 | 15,3 | 19,3 | 17,7 | 14,1 | 13,9 | 14,3 | 14,8 | 15,8 | ↘ |
| Đấu trường TV | – | – | – | – | – | 0,6 | 7,9 | **14,5** | 13,0 | mới (T6) |
| Đấu trường TOPIK | – | – | 11,5 | **18,6** | 14,7 | 16,6 | 15,2 | 12,2 | 11,9 | ↘ |
| Video | 11,1 | 9,8 | 16,6 | 15,5 | 14,7 | 15,5 | 15,0 | 13,2 | 12,1 | ↘ từ T3 |
| TV nâng cao | 12,7 | 9,8 | 12,9 | 12,2 | 11,2 | 11,2 | 11,4 | 10,6 | **9,5** | ↘ |
| **Làm lại câu sai** | 2,7 | 2,2 | 3,3 | 3,3 | 3,4 | 3,8 | 7,3 | 7,5 | **7,3** | ↑ ×2,7 |
| Viết | 5,0 | 3,8 | 5,8 | 5,8 | 4,7 | 4,2 | 4,2 | 4,3 | 4,9 | → |
| Tra cứu | 3,3 | 2,5 | 3,1 | 3,3 | 3,4 | 4,1 | 4,7 | 4,7 | 4,3 | ↗ |
| EPS | 4,0 | 3,7 | 4,8 | **6,5** | 4,6 | 4,7 | 4,5 | 3,8 | 3,1 | ↘ sau mùa thi EPS |
| Nói | 2,9 | 2,3 | 3,2 | 3,3 | 2,7 | 2,7 | 2,8 | 3,0 | 2,9 | → |
| Phát âm | 1,5 | 1,2 | 1,2 | 1,7 | 1,9 | 2,9 | 2,8 | 2,6 | 2,2 | ↗ |
| Tài liệu | 14,5 | 11,6 | 15,7 | 14,9 | 12,1 | 12,6 | 6,3 | **0,4** | **0,4** | ⚠️ mất tracking/entry |

**Đọc bảng:**
- **Từ vựng giữ reach khoảng 40–44%** bất chấp MAU dao động mạnh. Đây là thói quen cốt lõi của app. Hai đợt nâng cấp P1 (24/8) và P2 (11/9) không làm reach tăng, nhưng làm **độ sâu tăng** (19,2 → 23,1 event/user).
- **Ngữ pháp giảm từ 29,5% xuống 22,0%, độ sâu giảm 15,4 → 10,7 event/user**, trùng thời điểm Ngữ pháp bắt đầu bị gating (source `theory_grammar` xuất hiện ở paywall từ T5). Đổi lại, Ngữ pháp tạo thêm khoảng 330–450 user/tháng vào màn thanh toán.
- **Tài liệu gần như về 0 từ T8**: từ 8–10K user/tháng còn khoảng 200. Song song, `unlock_upgrade_click` từ source `document` lớn hơn `unlock_scr_view` (tỷ lệ >100%), dấu hiệu tracking hỏng hoặc entry point đã bị gỡ trong UI. **Cần Tech xác nhận** (xem mục Tracking issues).
- **Đề thi giảm reach từ T5** (19% → 14–16%), cùng lúc với UI v2 (xem A3).

### A2. Độ sâu (event/user/tháng)

> **Tóm tắt**
> - Người dùng Từ vựng và Đọc dùng sâu hơn rõ rệt: Từ vựng 19,2 → 23,1, Đọc 8,2 → 12,8 event/user.
> - Ngữ pháp dùng nông hơn sau gating (15,4 → 10,7). EPS là tệp nhỏ nhưng dùng sâu nhất (~18–22 event/user).

| Tính năng | T1 | T3 | T5 | T7 | T9 | Nhận xét |
|---|---|---|---|---|---|---|
| Từ vựng | 19,2 | 19,7 | 18,3 | 20,1 | **23,1** | Tăng sau Module Từ vựng P1/P2 |
| Đọc | 8,2 | 10,4 | 10,5 | 9,0 | **12,8** | Tăng mạnh T8–T9 (mùa ôn 108) |
| Nghe | 7,4 | 8,0 | 7,9 | 7,5 | 9,8 | ↗ |
| Ngữ pháp | 15,4 | 12,0 | 12,4 | 9,8 | **10,7** | ↘ sau gating |
| EPS | 11,3 | 14,8 | 20,4 | 22,0 | 18,3 | Tệp nhỏ nhưng dùng sâu |
| Đấu trường TV | – | – | – | 9,7 | 6,4 | Giảm khi hết mùa đấu trường (23/9) |
| Làm lại câu sai | 1,2 | 1,3 | 1,3 | 3,6 | 3,9 | Wrong drill (T7) tăng độ sâu gấp 3 |

### A3. Completion (user hoàn thành / user bắt đầu)

> **Tóm tắt**
> - Đọc TOPIK II tăng từ 30% lên ~62% từ T2–T3, sau khi chuẩn hóa format đề: vượt mục tiêu 40%.
> - Đề Full giảm khoảng 1/3 từ T6, sau UI v2. TOPIK I 41% → 26%, nhưng số user nộp bài không đổi (giảm vì user free được làm đề). TOPIK II 23% → 14% là giảm thật; Premium cũng chỉ 18%.
> - Các phần luyện tập khác ổn định: Nghe ~41–46%, Viết ~19–26%, Lộ trình ~33–40%.

| Tính năng | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| Nghe TOPIK I | 41,4 | 41,9 | 42,1 | 44,6 | 40,0 | 40,9 | 40,7 | 41,6 | 46,2 |
| Nghe TOPIK II | 40,7 | 38,6 | 40,6 | 40,5 | 38,8 | 38,7 | 41,1 | 42,2 | 43,7 |
| Đọc TOPIK I | 48,2 | 48,3 | 49,3 | 52,1 | 48,2 | 46,5 | 45,6 | 47,9 | 52,4 |
| **Đọc TOPIK II** | **30,0** | 54,9 | **61,9** | 59,9 | 61,6 | 59,1 | 59,9 | 60,0 | **62,2** |
| Viết (luyện tập) | 18,6 | 18,3 | 24,6 | 23,4 | 25,9 | 22,8 | 25,0 | 19,5 | 24,1 |
| AI chấm Viết | 58,2 | 50,1 | 59,4 | 62,0 | 54,7 | 47,9 | 53,4 | 49,9 | 49,4 |
| Nói | 30,7 | 31,1 | 29,7 | 28,2 | 30,2 | 38,8 | 31,0 | 28,0 | 25,6 |
| **Đề Full TOPIK I** | 38,8 | 40,3 | 39,7 | **41,2** | 33,9 | **28,3** | 26,7 | 26,2 | **26,4** |
| **Đề Full TOPIK II** | 23,0 | 23,5 | 23,3 | 22,9 | 22,8 | **15,2** | 15,9 | 14,3 | **14,4** |
| Đề Mini TOPIK I | 23,7 | 24,1 | 26,3 | 28,1 | 34,2 | 31,0 | 30,1 | 27,5 | 27,7 |
| Đề Mini TOPIK II | 13,1 | 16,0 | 15,1 | 17,0 | 18,6 | 15,5 | 16,1 | 11,5 | 14,0 |
| Đề Full EPS | 38,6 | 36,5 | 36,3 | 39,6 | 43,8 | 43,6 | 48,1 | 43,4 | 34,5 |
| Lộ trình (started → result) | 38,5 | 39,9 | 37,1 | 37,0 | 34,3 | 32,9 | 33,2 | 37,6 | 38,1 |
| Đấu trường TV | – | – | – | – | – | – | 43,4 | 38,5 | 48,4 |

**Phát hiện quan trọng nhất của báo cáo:**
- **Đọc TOPIK II tăng từ 30% lên 62% từ T2–T3**, sau action "Update kind id phần luyện thi / Chuẩn hoá format đề thi". Phần luyện tập **đã vượt** mục tiêu Q1 (40%).
- **Đề Full TOPIK I/II giảm khoảng 1/3 ngay từ T6** và chưa hồi phục: TOPIK I từ 39–41% xuống 26%, TOPIK II từ 23% xuống 14%. Thời điểm trùng UI v2 (Premium/Exam/Practice, 25/5).
- Đồng thời, số user **bắt đầu** Đề Full TOPIK I tăng (2.435 ở T5 lên 3.427 ở T6), nhưng số **submit** gần như giữ nguyên (826 → 970). Cùng lúc, **unlock từ `full_test` giảm từ khoảng 5K xuống khoảng 1,1K user/tháng**.
- **Giả thuyết:** UI v2 đã đổi chỗ chặn paywall của Đề thi, cho free user vào làm rồi chặn hoặc bỏ dở bên trong bài. Hệ quả là nhiều người bắt đầu, ít người nộp, và paywall Đề thi không còn được đo đúng source. **Cần kiểm tra code/remote config.**

### A4. Monetization: tính năng nào đưa user tới paywall

> **Tóm tắt**
> - Từ vựng là nguồn #1 vào màn thanh toán (44% lượt có source ở T1, 69% ở T9).
> - Đề thi (`full_test`) có tỷ lệ bấm nâng cấp cao nhất (~40%), nhưng số user vào paywall Đề thi giảm ~85% sau T5.
> - Luyện tập: tỷ lệ bấm nâng cấp ~34–36% → ~25–29% sau cap 10 câu. Con số 34% → 8% trong bản đầu là lỗi đo, do nút nâng cấp đổi sang event `practice_unclock_click` từ v1.9.99.
> - Premium V2 (từ cuối T5) không gắn `source`, nên phần `(not set)` ở màn thanh toán tăng gấp 2.

**Màn thanh toán (`premium_payment_scr_view`) theo `source`, số user:**

| Source | T1 | T3 | T5 | T6 | T7 | T8 | T9 | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| **theory_vocab** | 2.886 | 3.695 | 2.185 | 2.870 | 3.178 | 2.839 | 2.154 | Luôn là nguồn #1: 44% (T1) → 69% (T9) lượt có source |
| **full_test** | 2.081 | 2.164 | 464 | 295 | 251 | 371 | 320 | 🔴 **−85% sau T5** |
| theory_grammar | – | – | 81 | 452 | 454 | 402 | 327 | Mới từ T5 (gating Ngữ pháp) |
| pdf_ebook_preview (Tài liệu) | 538 | 675 | 359 | 450 | 210 | 39 | 19 | Mất cùng Tài liệu |
| practice_* (Nghe/Đọc/Viết/Nói) | 787 | 153 | 87 | 98 | 92 | 116 | 78 | ⚠️ Đếm thiếu từ T2: luồng mới (`practice_unclock_click` → `paywall_topik_view_scr`) không gắn source |
| (not set) | 1.237 | 1.696 | 1.231 | 3.164 | 2.011 | 2.123 | 1.906 | Tăng từ T6 (Premium V2 không gắn source) |

**Tỷ lệ unlock → upgrade theo source:**

| Source | T1 | T2 | T5 | T9 | Ghi chú |
|---|---|---|---|---|---|
| full_test | 43,1% | 42,7% | 38,1% | 38,8% | Tỷ lệ tốt nhất, nhưng lượng user vào giảm 78% |
| practice_listening (chỉ `unlock_upgrade_click`) | 33,9% | ~~10,4%~~ | ~~8,1%~~ | ~~7,7%~~ | ⚠️ **Lỗi đo từ T2**, xem ghi chú dưới bảng |
| practice_reading (chỉ `unlock_upgrade_click`) | 23,8% | ~~5,4%~~ | ~~5,4%~~ | ~~3,9%~~ | ⚠️ Như trên |
| **Luyện tập gộp (nghe/đọc/viết/nói), có `practice_unclock_click`** | **34,4%** | **27,3%** | **26,0%** | **28,9%** | Số đã sửa. T11–T12/2025 (Nghe): 34–36% |
| theory_advance | 31,3% | 29,0% | 33,7% | 30,2% | Ổn định |
| pronunciation | 25,2% | 25,4% | 32,8% | 34,3% | ↗ |
| theory_vocab_cap (mới T8) | – | – | – | 11,4% | 1.035 user chạm cap Từ vựng trong T9 |

- ⚠️ **QC 06/10: mức giảm 34% → 8% của Luyện nghe/Luyện đọc là lỗi đo, không phải hành vi user.**
  - Từ **v1.9.99** (rollout khoảng 20–31/1/2026), nút nâng cấp của Luyện tập log bằng event mới **`practice_unclock_click`** (sai chính tả "unclock"). Event này chỉ có param `practice`, **không có `source`**, và dẫn sang paywall mới `paywall_topik_view_scr` (767/800 lượt trong T9 đi thẳng tới paywall này). Vì vậy `unlock_upgrade_click` có `source=practice_*` gần như biến mất.
  - Bằng chứng theo version, Luyện nghe: v1.9.97–1.9.98 có 36–41% user unlock bấm nâng cấp; v1.9.99 → 1.10.3 chỉ còn 0–2,3% trên `unlock_upgrade_click`. Phần còn lại chủ yếu đến từ version `(not set)` (web, ~61%). Cùng giai đoạn, `full_test` giữ nguyên ~43% ở mọi version, nên đây không phải biến động chung của paywall.
  - `practice_unclock_click` xuất hiện từ cuối T1 (122 user) và ổn định 340–810 user/tháng từ T2. **Gộp event này vào tử số**, tỷ lệ bấm nâng cấp của Luyện tập là **~25–29%** từ T2, so với ~34–36% trước đó (T11/2025–T1/2026). Event mới cũng fire từ màn danh sách bài (không chỉ sau màn unlock), nên đây là cận trên.
  - **Kết luận:** sau cap 10 câu và đổi luồng paywall, tỷ lệ bấm nâng cấp ở Luyện tập giảm khoảng **6–9 điểm %**, không phải 3–4 lần. Hai thay đổi ra cùng một version nên không tách được tác động riêng của cap 10 câu.
  - Cùng lý do, số user vào màn thanh toán có `source=practice_*` (787 ở T1 xuống ~100/tháng) cũng bị đếm thiếu: luồng mới đi qua `paywall_topik_view_scr` / `Desire_Payment_Premium_view`, đều không gắn `source`.
- **Đề thi (full_test) là paywall chuyển đổi tốt nhất** (~40%). Việc mất phần lớn traffic sau T5 có thể là nguyên nhân chính khiến CR giảm trong Q2 (2,50% → 1,54% ở T6, theo [[2026-09-22-topik-q4-planning-data-brief]]).

### A5. Đơn hàng theo nhóm SKU (purchase-history)

> **Tóm tắt**
> - Premium TOPIK chiếm ~84% đơn (4.997/5.967), đỉnh T3 (877 đơn).
> - Đề dự đoán theo kỳ: 105 có 165 đơn, 106 có ~81, 107 có 98; kỳ 108 mới 6 đơn ở T9.
> - EPS ~30 đơn/tháng từ T4. MIA/AI tăng sau khi ra gói Premium+ (19 → 79 đơn, T5 → T8). Gói Video gần như không bán (18 đơn).

| Nhóm SKU | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Tổng |
|---|---|---|---|---|---|---|---|---|---|---|
| Premium TOPIK | 519 | 449 | **877** | 705 | 424 | 524 | 437 | 524 | 538 | 4.997 |
| Đề dự đoán | – | – | 95 | 101 | 50 | 69 | 29 | 1 | **6** | 351 |
| EPS | – | 1 | – | 18 | 39 | 26 | 40 | 21 | 33 | 178 |
| MIA/AI | 12 | 8 | 10 | 3 | 19 | 38 | 44 | 79 | 210* | 423 |
| Video | – | – | – | 3 | 9 | – | 1 | 2 | 3 | 18 |

\* T9 có 151 đơn `migii_topik_mia_25uses`, tăng đột biến. Cần xác minh đây là đơn trả phí hay quà tặng/sự kiện. Không tính 151 đơn này, MIA/AI T9 là 59 đơn.

### A6. Phân tích sâu T8–T9 (BigQuery)

> **Tóm tắt**
> - User dùng Làm lại câu sai, TV nâng cao, Viết, Nói quay lại trong tuần cao nhất (W1 52–57%, toàn app 33,3%). Đây là tương quan, không phải nhân quả.
> - 60% người mua từng dùng Từ vựng trước khi mua. Lift toàn app cao nhất ở Viết/Nói/TV nâng cao, nhưng khi so trong cùng level thì tín hiệu bền là Lộ trình và TV nâng cao.
> - Premium dùng mọi tính năng nhiều hơn free 1,2–3,5 lần. Tệp EPS gần như là một app riêng (65% dùng EPS, hầu như không dùng Nghe/Đọc TOPIK).
> - Đã sửa định nghĩa user chủ động: loại event tự động `EPS`. DAU/MAU T9 là 7,75%, không phải 8,8%.

**Kiểm tra chéo việc loại user thụ động:**
- T9: BQ có **72.505 user thô → 52.360 user chủ động** (27,8% thụ động).
- Định nghĩa thụ động trên BQ loại thêm event tự động **`EPS`** (không kèm `user_engagement`, mang param `previous_os_version`; khoảng 600 user-ngày/ngày) và `first_open`. Bản đầu của báo cáo chưa loại event này, nên đã ghi nhầm DAU/MAU T9 là 8,8%. Số đúng là **7,75%** (BQ) và 6,86% (GA4); xem mục G.
- GA4 MAU chủ động là 53.520, **lệch 2,2%** so với BQ. Mức lệch chấp nhận được: hai nguồn nhất quán về xu hướng.

**Retention theo tính năng.** Cohort là ngày đầu dùng tính năng trong khoảng 06/08–23/09; W1 = user quay lại trong ngày 1–7 sau đó.

| Tính năng | Users | D1 | W1 | W1 vs toàn app |
|---|---|---|---|---|
| Toàn app (user chủ động) | 76.909 | 15,6% | 33,3% | – |
| **Làm lại câu sai** | 6.438 | 32,7% | 57,4% | +24,1pp |
| TV nâng cao | 8.056 | 31,0% | 55,2% | +21,9pp |
| Viết | 3.467 | 29,0% | 52,5% | +19,2pp |
| Nói | 2.297 | 28,6% | 51,7% | +18,4pp |
| Thi thử online | 8.963 | 27,7% | 51,3% | +18,0pp |
| Tra cứu | 4.027 | 28,0% | 50,1% | +16,8pp |
| Video | 11.047 | 26,6% | 49,6% | +16,3pp |
| Ngữ pháp | 18.483 | 26,5% | 49,5% | +16,2pp |
| Đề thi TOPIK | 11.417 | 26,7% | 49,2% | +15,9pp |
| Đấu trường TOPIK | 10.649 | 26,4% | 49,2% | +15,9pp |
| Đấu trường TV | 12.060 | 25,7% | 48,5% | +15,2pp |
| Phát âm | 2.110 | 27,2% | 48,3% | +15,0pp |
| Lộ trình | 14.201 | 25,3% | 46,3% | +13,0pp |
| Đọc | 19.111 | 24,6% | 45,6% | +12,3pp |
| Từ vựng | 31.570 | 23,1% | 44,1% | +10,8pp |
| Nghe | 19.877 | 23,7% | 44,1% | +10,8pp |
| EPS | 2.473 | 19,7% | 38,1% | +4,8pp |

> ⚠️ Đây là **tương quan**: user chủ động dùng tính năng vốn đã tích cực hơn. Bảng chỉ dùng để **so sánh tương đối giữa các tính năng**, không dùng làm bằng chứng nhân quả.

**Tính năng người mua dùng trước khi mua.** Mẫu gồm 1.037 người mua (`popup_after_premium`, chỉ tính luồng in-app) và 82.935 user chủ động không mua, giai đoạn 06/08–30/09.

| Tính năng | % người mua đã dùng | % không mua đã dùng | **Lift** |
|---|---|---|---|
| **Viết** | 15,6% | 4,3% | **3,65** |
| **Nói** | 9,1% | 2,8% | **3,22** |
| **TV nâng cao** | 30,3% | 9,9% | **3,06** |
| Thi thử online | 29,4% | 11,3% | 2,60 |
| Đề thi TOPIK | 37,2% | 14,5% | 2,57 |
| Lộ trình | 46,2% | 18,1% | 2,55 |
| Video | 32,0% | 14,0% | 2,28 |
| Đấu trường TOPIK | 31,1% | 13,6% | 2,28 |
| Đấu trường TV | 32,5% | 15,2% | 2,13 |
| Làm lại câu sai | 17,2% | 8,1% | 2,12 |
| Ngữ pháp | 45,4% | 23,4% | 1,94 |
| Tra cứu | 8,5% | 5,0% | 1,68 |
| Đọc | 39,5% | 24,6% | 1,61 |
| Nghe | 40,1% | 25,7% | 1,56 |
| Từ vựng | 60,7% | 40,5% | 1,50 |
| Phát âm | 3,8% | 2,7% | 1,40 |
| EPS | 2,2% | 3,2% | 0,70 |

- **Từ vựng có độ phủ lớn nhất** (61% người mua từng dùng), còn **Viết/Nói/TV nâng cao có lift toàn app cao nhất**.
- ⚠️ **Lift toàn app bị nhiễu theo level.** Viết/Nói gần như chỉ dành cho TOPIK II, mà tệp này mua nhiều gấp 2,75 lần TOPIK I. So trong cùng tệp TOPIK II: Viết chỉ **1,61x**, Nói 1,36x, TV nâng cao 2,06x, Đề thi 1,83x, **Lộ trình 2,61x**. Tín hiệu bền ở cả hai level là Lộ trình và TV nâng cao (xem G2.10, Q-10).
- EPS có lift <1 vì người mua EPS phần lớn qua luồng khác (gói EPS riêng, web), và tệp EPS rất nhỏ.

**Reach theo phân khúc (T9, % user chủ động của từng phân khúc):**

| Tính năng | Free | Premium | TOPIK I | TOPIK II | EPS |
|---|---|---|---|---|---|
| Từ vựng | 34,2 | 58,8 | 43,9 | 43,8 | 22,1 |
| Ngữ pháp | 18,2 | 40,1 | 23,8 | 27,3 | 9,7 |
| Đọc | 20,8 | 35,0 | 22,1 | 39,2 | 1,7 |
| Nghe | 21,6 | 26,3 | 27,0 | 25,2 | 1,9 |
| Đề thi TOPIK | 12,3 | 25,6 | 14,3 | 22,2 | 4,9 |
| Lộ trình | 14,6 | 24,4 | 18,4 | 17,3 | 23,4 |
| TV nâng cao | 7,0 | 23,3 | 9,4 | 13,3 | 6,1 |
| Viết | 3,3 | 11,5 | 0,4 | 17,6 | 0,2 |
| Nói | 2,0 | 7,0 | 0,3 | 10,4 | 0,2 |
| EPS | 2,6 | 2,6 | 0,6 | 0,6 | 65,1 |
| Tra cứu | 3,9 | 8,5 | 4,9 | 3,2 | 22,5 |
| Phát âm | 2,0 | 3,6 | 2,4 | 0,8 | 17,3 |
| N (mẫu số) | 46.594 | 5.767 | 31.088 | 11.545 | 1.695 |

- Premium dùng **mọi** tính năng nhiều gấp 1,2–3,5 lần free. Chênh lệch lớn nhất là Viết (×3,5), Nói (×3,5), TV nâng cao (×3,3) và Ngữ pháp (×2,2); nhỏ nhất là Nghe (×1,2).
- **Tệp EPS có hành vi riêng:** dùng EPS (65%), Lộ trình, Tra cứu, Phát âm. Gần như không dùng Nghe/Đọc TOPIK. Đây đúng là một "app trong app".

---

## B. Scorecard tính năng ra mắt/cập nhật trong 2026

> **Tóm tắt**
> - 19 hạng mục ra mắt hoặc cập nhật trong T1–T9. 🟢 Giữ: Đề dự đoán 105/107, AI chấm Viết, gói EPS, Premium+, Wrong drill, Module Từ vựng P1.
> - 🔴 Không đạt / dừng: Đấu trường TOPIK (0 chuyển đổi), gói Video, Đề dự đoán 106, Thỏ Ngọc. UI v2 cần audit; Đề dự đoán 108 đang rủi ro.
> - 8 hạng mục trong plan chưa triển khai, trong đó Streak/Daily Mission là ưu tiên P0 của chiến lược.

| Tháng | Tính năng | KPI | Kết quả | Verdict |
|---|---|---|---|---|
| T1 | Lý thuyết từng dạng bài | Adoption 60% user luyện tập | 25% (Q1 review). User click đạt đỉnh 8,9K (T4) rồi còn khoảng 3K sau UI v2; view_full −89% | 🟡 **Tối ưu**: đưa lại entry point trong màn làm bài |
| T1 | Giảm câu free từ 30 xuống 10 | CR từ luyện tập ≥1% | Tỷ lệ bấm nâng cấp ở Luyện tập ~34–36% → ~25–29% (đã gộp event mới `practice_unclock_click`). Không đo được CR vì paywall mới không có `source` | 🟡 **Tối ưu**: offer theo ngữ cảnh thay cho chặn cứng |
| T2 | Video v2 + gói video | 10 triệu doanh thu tháng đầu | 18 đơn Video cả 9 tháng; gói AI video 1 đơn | 🔴 **Dừng bán gói**, giữ làm nội dung |
| T1–T2 | AI chấm Viết Q53 (Q51–52) | ARPPU +5% | 172–570 user chấm/tháng. Lift người mua 3,65x toàn app, 1,61x trong tệp TOPIK II | 🟢 **Giữ** |
| T2 | Event "Lời nhắn từ năm trước" | 500 lời nhắn | 497/500 | 🟢 Đạt |
| T3 | Đề dự đoán 105 | Đơn lẻ, tăng trưởng | 165 đơn, doanh thu T3 618M (+32% so với cùng kỳ) | 🟢 **Giữ**: sản phẩm upsell chủ lực |
| T3–T4 | Đấu trường TOPIK P1/P2 | CR từ mã đấu trường | 1.000 rồi 1.300 lượt tham gia, **0 chuyển đổi** | 🔴 **Dừng / tái định vị** |
| T3 | Chuẩn hoá format đề, kind id | Completion phần thi TOPIK II ≥40% | Đọc II **30% → 62%** 🟢; Đề Full II **23% → 14%** 🔴 | 🟡 Một phần |
| T4 | Đề dự đoán 106 | ≥ kỳ 105 | Khoảng 81 đơn, tăng trưởng 19% | 🔴 Không đạt (mùa vụ) |
| T4 | Gói EPS riêng | Đơn và doanh thu EPS | 178 đơn T4–T9 (~30/tháng) | 🟢 **Giữ**: chuẩn bị renewal trước kỳ 04/2027 |
| T4–T5 | UI mới P1 + P2 | Retention | Cohort T8 D30 2,06% (Q2: 1,72%), nhưng gây tác dụng phụ ở Đề thi, Tài liệu, Lý thuyết dạng bài | 🔴 **Cần audit** |
| T5 | Premium+ (Premium + AI) | Số đơn Premium+ | MIA/AI: 19 → 38 → 44 → 79 (T5→T8) | 🟢 **Giữ** |
| T6 | Đề dự đoán 107 | Số đơn | 98 đơn | 🟢 Giữ |
| T6–T7 | Đấu trường Từ vựng | Số đơn | Khoảng 10 đơn; reach 14,5%, W1 48,5%; chỉ 74 user bấm nâng cấp ở popup | 🟡 **Tối ưu monetization** |
| T6–T7 | Làm lại câu sai / Wrong drill | – | Reach ×2,7; W1 57,4%, cao nhất | 🟢 **Giữ (bright spot)** |
| T8 | Module Từ vựng P1 | Guardrail lượt luyện tập/user | +11,7%; 438 user bấm nâng cấp từ gift (T9) | 🟢 Giữ |
| T9 | Module Từ vựng P2 | Chip level, widget, sổ tay | Sổ tay 71,5% 🟢; widget 7,3% premium; chip chưa có tác động | 🟡 Tối ưu, sửa tracking |
| T9 | Sự kiện Thỏ Ngọc | DAU +10%; ≥20 đơn mã | DAU −3,7%; 0 đơn | 🔴 Không đạt |
| T9 | **Đề dự đoán 108** | So với 105/107 | **6 đơn trong T9**; thẻ home 138 user | 🔴 **Rủi ro**: kỳ thi vào T10 |

**Chưa triển khai** dù có trong plan hoặc chiến lược:
- Streak / Daily Mission (Retention Bundle Q2 trong [[STRATEGY_4M_2026-2028]]).
- Leaderboard toàn app, Community Hub (T7), AI dịch (T8), AI dự đoán điểm (T8).
- Practice UX redesign (T9), Đề dự đoán trên web (T9), Đặt mục tiêu + đếm ngược ngày thi (T9).

> ⚠️ **Xung đột chiến lược:** chiến lược đặt **Retention lên trước** với Retention Bundle trong Q2/2026. Đến hết T9, các tính năng retention đã ra mắt (Đấu trường TV, Wrong drill, Widget) đều là sáng kiến riêng lẻ, **chưa có Streak/Daily Mission**. DAU/MAU T9 là 7,75% (BQ) / 6,86% (GA4), chưa đạt mục tiêu ≥9% cuối Q3 và thấp hơn cùng kỳ 2025.

---

## C. Ma trận tổng hợp Reach × Giá trị

> **Tóm tắt**
> - Core (bảo vệ, sửa lỗi): Từ vựng, Lộ trình, Đề thi, Nghe/Đọc.
> - Monetization ngách TOPIK II (tăng reach có chủ đích): Viết, Nói, TV nâng cao, Đề dự đoán.
> - Engagement chưa ra tiền: giữ Wrong drill và Đấu trường TV, dừng Đấu trường TOPIK và gói Video.
> - Cần xem lại: Tài liệu (mất tracking); EPS, Phát âm, Tra cứu là lõi của tệp EPS.

Giá trị được đánh giá kết hợp từ completion, đóng góp vào paywall, lift người mua và W1 retention.

| Nhóm | Tính năng | Đặc điểm | Hướng Q4 |
|---|---|---|---|
| **Core**: reach cao, giá trị cao | Từ vựng, Lộ trình, Đề thi, Nghe/Đọc | Reach 16–44%. Nguồn paywall chính. Lift 1,5–2,6 | Bảo vệ và sửa lỗi (đặc biệt Đề thi) |
| **Monetization driver ngách** | Viết (+AI), Nói, TV nâng cao, Đề dự đoán | Reach 3–10%, lift toàn app 3–3,7x (trong tệp TOPIK II: 1,4–2,1x), W1 52–55% | **Tăng reach có chủ đích cho TOPIK II** (entry trên Home, gợi ý sau bài Đọc II) |
| **Engagement chưa ra tiền** | Đấu trường TV, Đấu trường TOPIK, Video, Làm lại câu sai | Reach 7–14%, W1 cao, đơn ≈ 0 | Giữ Wrong drill và Đấu trường TV (gắn trial premium). Dừng Đấu trường TOPIK và gói Video |
| **Cần xem lại / niche** | Tài liệu (mất tracking), EPS, Phát âm, Tra cứu | Tài liệu cần xác minh. EPS, Phát âm, Tra cứu là lõi của tệp EPS | Khôi phục Tài liệu nếu bị gỡ nhầm. Gom nhóm EPS thành Korea Track |

---

## D. Tracking issues (ảnh hưởng đến đo lường)

> **Tóm tắt**
> - 4 lỗi P0 làm sai lệch quyết định: event `EPS` làm phồng DAU/MAU; nút nâng cấp Luyện tập đổi event không có `source`; Premium V2 không gắn `source`; Tài liệu mất tracking.
> - Các lỗi còn lại giới hạn phạm vi phân tích: `level` không dùng được trên GA4, phễu mua đổi từ T5, BQ chỉ có từ 06/08.

| # | Vấn đề | Ảnh hưởng | Ưu tiên |
|---|---|---|---|
| 1 | `document_*` gần như về 0 từ T8; `unlock_upgrade_click` source `document` lớn hơn `unlock_scr_view` | Không đánh giá được Tài liệu | P0 |
| 2 | Premium V2 (`premium_screen_view`, từ cuối T5) **không gắn `source`**; `(not set)` ở màn thanh toán tăng gấp 2 từ T6 | Mất khả năng gán paywall cho tính năng | P0 |
| 3 | Param `level` trên GA4 Data API phần lớn là `(not set)`, vì param lưu dạng số trong khi custom dimension là chuỗi | Không chia được level qua GA4 (phải dùng BQ) | P1 |
| 4 | `purchase_initiated` chỉ có từ T5 (~50 → ~900 user/tháng); `purchase_completed` bị spam TW | Không so sánh được phễu mua trước/sau T5 | P1 |
| 5 | `theory_vocab_result_scr_view` chỉ có từ T8 | Completion Từ vựng chỉ đo được T8–T9 | P2 |
| 6 | `roadmap_started_click` giảm ~1/2 từ v2.0.26; `vocab_widget_open_click` = 0 | Đã ghi trong [[2026-09-24-topik-feature-comparison-w38-w39]] và [[2026-09-24-topik-module-tu-vung-phase2-evaluation]] | P1 |
| 7 | BigQuery export chỉ có từ 06/08/2026 | Không phân tích được cohort/retention theo tính năng cho T1–T7 | P2 (xin backfill nếu cần) |
| 8 | Event tự động **`EPS`** (không kèm `user_engagement`, param `previous_os_version`/`previous_app_version`; ~600 user-ngày/ngày) bị tính là hoạt động chủ động | DAU/MAU trên BQ bị thổi phồng: 8,76% → 7,75% khi loại event này. Mọi báo cáo dùng định nghĩa BQ cũ cần tính lại | P0 (Tech xác nhận event là gì) |
| 9 | Từ v1.9.99, nút nâng cấp Luyện tập log bằng **`practice_unclock_click`** (không có `source`) và dẫn tới `paywall_topik_view_scr` (cũng không có `source`), thay cho `unlock_upgrade_click` / `premium_payment_scr_view` có `source=practice_*` | Tỷ lệ unlock→upgrade và nguồn thanh toán của Luyện tập từ T2 bị đếm thiếu (bản đầu báo cáo ghi nhầm 34% → 8%) | P0 |

---

## E. Khuyến nghị Q4/2026

> **Tóm tắt**
> - P0: đẩy bán Đề dự đoán 108; audit luồng Đề thi sau UI v2; sửa tracking `source` và Tài liệu.
> - P1: đưa Viết/Nói/TV nâng cao tới TOPIK II (A/B trước); thay cap cứng 10 câu bằng offer theo ngữ cảnh; gắn monetization vào Đấu trường TV; làm Streak/Daily Mission.
> - P2: đưa lại entry Lý thuyết dạng bài; xác minh 151 đơn `mia_25uses`.

| # | Hành động | Owner | Ưu tiên | Lý do |
|---|---|---|---|---|
| 1 | **Đẩy bán Đề dự đoán 108** (thẻ Home, push, paywall riêng; kiểm tra remote config) và hậu kiểm cuối T10 | PO + MKT | P0 | Kỳ 105 tạo 165 đơn và tháng doanh thu đỉnh; kỳ 108 mới có 6 đơn (mở bán muộn 29–30/9) |
| 2 | **Audit luồng Đề thi sau UI v2**: vị trí gating, source paywall, nguyên nhân completion Đề Full giảm 1/3 | PO + Tech | P0 | Đề thi là paywall chuyển đổi tốt nhất (~40%), đã mất ~85% traffic |
| 3 | Gắn `source` cho Premium V2 (`premium_screen_view`, `premium_payment_scr_view`); sửa tracking Tài liệu | Tech | P0 | Không đo được thì không tối ưu monetization được |
| 4 | **Đẩy Viết/Nói/TV nâng cao tới TOPIK II**: entry trên Home TOPIK II, gợi ý "chấm AI" sau bài Đọc II | PO + Design | P1 | Reach chỉ 3–10%; lift trong tệp TOPIK II 1,4–2,1x (A/B trước khi đầu tư lớn, xem G3.4) |
| 5 | Đổi paywall Luyện tập từ chặn cứng 10 câu sang offer theo ngữ cảnh (trial 3–7 ngày, bundle đề dự đoán); A/B test | PO | P1 | Tỷ lệ bấm nâng cấp giảm ~6–9 điểm % (34–36% → 25–29%) sau cap 10 câu và đổi paywall; cần gắn `source` cho `practice_unclock_click` trước khi A/B |
| 6 | Đấu trường TV: gắn trial premium hoặc mã giảm giá vào mission/reward; **dừng đầu tư Đấu trường TOPIK** | PO | P1 | Engagement tốt, đơn ≈ 0 |
| 7 | Triển khai **Streak / Daily Mission**, tận dụng Wrong drill (W1 57,4%) làm "nhiệm vụ ngày" | PO + Design | P1 | Retention Bundle là ưu tiên chiến lược nhưng chưa có |
| 8 | Đưa lại entry "Lý thuyết dạng bài" trong màn làm bài | Design | P2 | −67% so với đỉnh T4, sau UI v2 |
| 9 | Xác minh 151 đơn `mia_25uses` trong T9 (trả phí hay tặng) | BO/Data | P2 | Ảnh hưởng đánh giá Premium+ |

---

## F. Cross-check với chiến lược

> **Tóm tắt**
> - Chưa đạt: DAU/MAU (7,75% so với ≥9%, đi lùi so với cùng kỳ), Retention Bundle (chậm 1–2 quý), practice adoption (35,6% so với 45%), doanh thu Q3 (377–468M so với ≥520M/tháng).
> - Đúng hướng: EPS vẫn nằm trong app TOPIK; TOPIK không làm Học+Luyện trong 2026.

| Mục tiêu (nguồn) | Thực tế T9/2026 | Đánh giá |
|---|---|---|
| North Star leading: DAU/MAU ≥10% ([[STRATEGY_4M_2026-2028]]) | 7,75% (BQ, đã loại event `EPS`) / 6,86% (GA4); T9/2025: 7,18% | 🔴 Chưa đạt và đi lùi so với cùng kỳ; mục tiêu cuối Q3 là ≥9% |
| Retention Bundle Q2 (Daily Mission, Streak, Error Notebook) | Mới có Error Notebook ở dạng Wrong drill; Streak/Daily Mission chưa có | 🔴 Chậm 1–2 quý |
| Practice adoption Q3 45% ([[2026-product-plan-topik-may-dec]]) | 35,6% (GA4) / 32,5% (BQ) | 🔴 |
| Doanh thu ≥520M/tháng Q3 | 377 / 468 / 413M | 🔴 |
| EPS: chỉ cập nhật UI trong app TOPIK, không tách app | Đúng hướng; gói EPS riêng ~30 đơn/tháng | 🟢 |
| TOPIK không làm Học+Luyện trong 2026 | Đúng; không có hạng mục nào vượt phạm vi | 🟢 |

---

## G. Đánh giá Senior PM & Khuyến nghị 2027

> **Tóm tắt**
> - Đánh giá độc lập: TOPIK có lãi và chuyển đổi tốt nhưng không lớn lên (doanh thu ~+3% YoY, MAU −8,1% YoY). Thói quen dùng hằng ngày đi lùi.
> - Đòn bẩy lớn nhất 2027 là vòng đời người mua (renewal 5,9%, ~2.800 kỳ sắp hết hạn), không phải tính năng mới.
> - Đề xuất: Habit loop từ Q1/2027 không chờ HSK, thêm Gate T riêng cho TOPIK ở Q3/2027. Mục tiêu ~6,2B (+20%), DAU/MAU 9% (BQ), D30 2,8%, renewal 15%.

> Đánh giá độc lập, do một agent đóng vai Senior Product Manager thực hiện ngày 06/10/2026, dựa trên chiến lược, kế hoạch và các báo cáo TOPIK trong repo, cộng thêm 11 truy vấn read-only tự chạy trên GA4/BQ (Q-1 → Q-11, liệt kê ở cuối mục). Số liệu đã được đối chiếu lại với file nguồn. Một số nhận định **phản biện kết luận ở mục A–F** (xem G2.10). Mục tiêu 2027 là đề xuất, chưa được BO duyệt; chỗ xung đột với chiến lược được đánh dấu ⚠️.

**Nhận định tổng (đọc trong 30 giây):**
- TOPIK 2026 là một **sản phẩm có lãi, chuyển đổi tốt nhưng không lớn lên**. Doanh thu T1–T9 là 3.894,8M, chỉ **+3,0% YoY** (kế hoạch +30%). MAU chủ động T9 −8,1% YoY, New User PBI −24,9% YoY. Tăng trưởng đến gần như hoàn toàn từ CR trên một tệp user co lại. Với nhãn STAR "scale aggressively", đây là quỹ đạo **khai thác tệp**, chưa phải mở rộng tệp.
- **DAU/MAU 8,8% trong bản đầu của báo cáo bị thổi phồng** (đã sửa ở A6, F). Một event tự động tên `EPS` (mang param `previous_os_version`, không đi kèm `user_engagement`) được tính là "chủ động". Bỏ event này, DAU/MAU T9 là **7,75% (BQ)**, hoặc **6,86% theo GA4**, thấp hơn T9/2025 (7,18%). Khoảng cách tới North Star 10% lớn hơn báo cáo nói.
- Retention TOPIK **khá hơn HSK nhưng vẫn là "app mở theo mùa thi"**. 57,2% MAU T9 chỉ mở app 1 ngày/tháng. D30 cohort T8 là 2,15% (Android 1,82%), dưới mục tiêu 2,5% (Q3) và 3,0% (Q4). Retention Bundle (Streak/Daily Mission) vẫn chưa ship sau 2 quý.
- **Đòn bẩy doanh thu lớn nhất của 2027 không phải tính năng mới mà là vòng đời người mua.** 2.822 kỳ premium TOPIK đang còn hạn sẽ hết hạn trong 2026–2027, trong khi renewal sạch chỉ 5,9% và upsell sạch 6,1%. Người mua lại khá "sống": trung vị 6 ngày active trong 30 ngày sau mua, 51,5% còn active tuần 4.
- Nhiều kết luận "tính năng ra tiền" (lift toàn app Viết 3,65x, Nói 3,22x) **chủ yếu là nhiễu do level**. Tính trong cùng tệp TOPIK II, lift của Viết chỉ còn 1,61x, Nói 1,36x. Lộ trình (2,6x ở cả hai level) và TV nâng cao (2,1x ở TOPIK II, 3,7x ở TOPIK I) mới là tín hiệu bền.
- Với việc HSK nhiều khả năng fail Gate 1, **TOPIK sẽ không nhận Học+Luyện theo lịch Gate 1a (Q1/2027)**. Đề xuất cho 2027: TOPIK chạy song song **lớp thói quen (Trục 0)** và **kỹ năng đầu ra TOPIK II**, không chờ HSK, và có một Gate riêng ở Q3/2027 để BO cân nhắc cho TOPIK pilot Học+Luyện độc lập ⚠️.

### G1. Scorecard chỉ số 2026

> **Tóm tắt**
> - Tốt hơn HSK rõ rệt ở CR (2,42%), upsell (6,1%) và hành vi người mua sau mua (51,5% còn active tuần 4).
> - Kém ở acquisition (User Tổng −23,7% YoY), DAU/MAU, practice adoption, completion Đề Full TOPIK II và renewal.
> - Một số ô 🔴 là do mục tiêu thiếu baseline (D30 3,0%, TOS 18 phút), không hoàn toàn do sản phẩm.

Quy ước:
- GA4 = GA4 Data API, app iOS+Android, chỉ tính user chủ động (`eventName*=(user_engagement|screen_view)`).
- PBI = Power BI, lấy từ báo cáo marketing tháng. "User Tổng" của PBI (21.202 ở T9) là định nghĩa khác hẳn MAU GA4 (53.520), nên CR PBI không so được với CR proxy BQ.
- BQ = BigQuery, chỉ có dữ liệu từ 06/08/2026. Các số [Q-n] dùng định nghĩa chủ động đã **loại thêm event `EPS` và `first_open`** (xem Q-3).
- Benchmark HSK lấy từ mục G của `2026-10-06-hsk-feature-effectiveness-t1-t9`.

| Tầng | Chỉ số | Thực tế 2026 (kỳ) | Mục tiêu (nguồn) | Benchmark | Đánh giá |
|---|---|---|---|---|---|
| Acquisition | MAU chủ động (GA4) | TB T1–T9 58.882; T9 53.520, **−8,1% YoY** (T9/25: 58.237). Tổng MAU T1–T9 −4,8% YoY [Q-1] | – | HSK T9 −2,3% YoY | 🔴 co lại |
| Acquisition | User Tổng / New User (PBI) | 21.202 / 14.609 (T9); **−23,7% / −24,9% YoY** | ~26.000 / ~19.600 (KH T9) | – | 🔴 81,5% / 74,5% KH |
| Acquisition | User Organic (PBI) | 12.241 (T9), −13,2% YoY; Organic VN/ngày 191,8 so với 298,3 (T9/25) | ≥17.450 (KH T9) | – | 🔴 70,1% KH |
| Acquisition | CPI Ads / Me/Re | 6.919đ (+39,8% YoY) / 27,73% | ≤5.800đ / ≤24,43% | HSK Me/Re 34,75% | 🔴 |
| Acquisition | Cơ cấu thị trường (PBI, doanh thu T9) | VN 68,4% · KR 13,6% (**−23,0% YoY**) · TW 6,6% · TH 0,9% · Others 10,5% | TW doanh thu x2 Q4/2026 (STRATEGY KR4) | – | 🔴 KR giảm, TW user −51,7% MoM |
| Activation | first_open → Home | 83,9% (cohort T8) (`q4-planning-data-brief` 4.1) | – | HSK 80,4% | 🟢 |
| Activation | NU không chọn level ở onboarding | **15,3%** cohort 06–31/08, D1 chỉ **4,3%** [Q-4] | – | HSK 18%, D1 8,3% | 🔴 |
| Activation | Hoàn thành ≥1 bài/đề/kết quả ngày 0 | **25,5%** NU (Android 21,5%, iOS 27,9%). Nhóm hoàn thành D1 30,5% so với 17,7%, D7 8,7% so với 4,7% [Q-6] | – | HSK 28,1% (định nghĩa gần tương đương) | 🟡 đòn bẩy chưa khai thác |
| Activation | Thấy paywall/popup sale ngày 0 | 35,6% NU [Q-6]; 39,4% (`data-brief` 4.1) | – | HSK 42,8% | 🟡 |
| Engagement | **DAU/MAU** | GA4 **6,5–7,2%** cả 9 tháng, T9 **6,86%** [Q-2]. BQ T9: 8,76% (định nghĩa báo cáo) → **7,75%** khi bỏ event `EPS` [Q-3] | ≥9% cuối Q3 (Trục 0); ≥10% NSM | T9/2025 GA4 **7,18%**; HSK GA4 5,9% | 🔴 đi lùi YoY |
| Engagement | % MAU active ≥4 ngày/tháng | **14,8%** (T9). Free mới 10,4% · free cũ 12,7% · Premium 38,9%. **57,2% MAU chỉ active 1 ngày** [Q-5] | – | HSK 9,8%, 61,3% chỉ 1 ngày | 🟡 hơn HSK, vẫn thấp |
| Engagement | Phút engagement/MAU/tháng | 20,8–29,3; T9 23,0 (GA4) | TOS 18 phút (plan, định nghĩa không rõ) | T9/2025 21,6 [Q-1]; HSK 16,2 | 🟢 so với HSK, ⚪ không chấm được TOS |
| Engagement | Practice adoption | 35,6% (T9, GA4) / 31,9% (BQ) | 45% Q3; 55% Q4 (plan) | HSK 38,6% | 🔴 |
| Engagement | Completion Đề Full TOPIK II | 14,4% (T9). Premium chỉ **18,2%**, free 10,4% [Q-11] | 40% (Q1 action) | EPS Full 34,5% | 🔴 |
| Retention | D1 / D7 / D30 NU | **21,0% / 5,4% / 2,15%** (cohort `first_open` 06–31/08) [Q-4]. Q2 Firebase: 17,73% / 4,62% / 1,72% | D30 2,5% Q3, **3,0% Q4** (plan); D1 ≥22%, D30 Android ≥2,5% (Trục 0) | HSK D30 1,54% | 🟡 cải thiện so với Q2 nhưng 🔴 so với mục tiêu |
| Retention | D30 theo level × nền tảng | TOPIK II **3,41%** (iOS 3,84%); TOPIK I 2,12%; EPS 1,79%; không chọn level 0,93%. Android 1,82%, iOS 2,36% [Q-4] | Như trên | HSK HSK4+ 2,5–3,5% | 🟡 TOPIK II iOS đã vượt 3% |
| Retention | D30 theo nguồn cài | Paid 1,78% · Google Play organic 2,02% · direct (phần lớn iOS) 2,29% [Q-7] | – | HSK paid 1,20% | 🟡 |
| Retention | W1 toàn app (BQ, T8–T9) | 33,3%; Wrong drill 57,4% (tương quan) | – | HSK 36,1% | 🟡 |
| Monetization | CR tổng (PBI) | 2,50 · 2,24 · 1,54 · 1,38 · 1,95 · **2,42%** (T4→T9); Q1 2,47% | >2,0% (Q3), **>2,2% (Q4)** | HSK 1,123% | 🟢 nhưng trên tệp co lại |
| Monetization | Tỷ lệ người mua theo level (proxy BQ T9) | TOPIK II **2,42%** · TOPIK I 0,88% · EPS 0,35%. TOPIK II = 22% MAU nhưng 49,7% người mua [Q-9] | – | – | ⚪ đặc điểm tệp |
| Monetization | ARPPU (PBI, không gồm Admob) | 795K (T9), +1,2% YoY | **850K** (plan Q4) | HSK 650K | 🔴 94% |
| Monetization | Renewal (số sạch) | **5,9%** (28/473 kỳ); 43% renewal xảy ra sau >90 ngày | – | HSK 8,6% | 🔴 |
| Monetization | Upsell (số sạch) | **6,1%** (260/4.260); prediction dẫn dắt (304/430 user upsell) | ARPPU +10% (plan) | HSK 2,4% | 🟡 |
| Monetization | Người mua còn active sau mua | 476 người mua proxy 06–31/08: trung vị **6 ngày** active/30 ngày; 8,2% không quay lại; W1 84,2%; **W4 51,5%** [Q-8] | – | HSK: 4 ngày; 13,9%; 76,2%; 37,4% | 🟢 nền tốt cho renewal |
| Monetization | Đề dự đoán theo kỳ | 105: 165 đơn · 106: ~81 · 107: 98 · 108: 6 đơn trong T9 | ≥ kỳ 105 | – | 🔴 giảm dần |
| Monetization | Doanh thu | T1–T9 **3.894,8M** (72% của 5,4B). Q3 1.258,6M = **82,8%** KH Q3 (1.520,7M). YoY T1–T9 **+3,0%** (tự cộng từ báo cáo marketing) | 5,4B/năm; ≥520M/tháng Q3; ≥540M Q4 (plan) | HSK 33% KH | 🔴 |
| Monetization | Sale | Flashsale 12h +85–107%; sale 2 ngày +31%; 2 mốc cuối T9 −33% và −38%; trial Trung thu 0/17 nâng cấp | – | – | 🟡 công thức đã rõ |
| Quality/đo lường | Tracking | DAU/MAU lẫn event `EPS`; Premium V2 không gắn `source` (`(not set)` 1.906 user ở T9); Tài liệu mất từ T8; 2/4 event widget không fire; Thỏ Ngọc chỉ có 1 event | – | HSK 4 lỗi P0 | 🔴 |
| Quality/đo lường | Refund / CSAT / NPS | Refund rate T9 chưa có số; KR xuất hiện refund IAP từ giữa T9. Không có CSAT/NPS TOPIK định kỳ trong repo | Refund <1,5% (KH T9) | HSK CSAT 84,3% (Q1) | ⚪ thiếu |

**Đọc scorecard:**
- **Thật sự 🔴 do sản phẩm:** DAU/MAU (đi lùi YoY), practice adoption, completion Đề Full TOPIK II (kể cả Premium chỉ 18%), renewal 5,9%, nhóm không chọn level (D1 4,3%).
- **🔴 do thị trường/marketing nhiều hơn do sản phẩm:** user và organic co lại (mất ranking store VN, TW hết hiệu ứng seeding, UAC iOS KR không giải ngân), CPI +39,8% YoY. Product không tự giải được nhóm này, nhưng có thể giúp bằng giữ chân user giữa kỳ thi.
- **🔴 do mục tiêu thiếu baseline:** D30 3,0% cuối 2026 trong khi Q1 chỉ 1,96% và chưa có sản phẩm retention nào ship; TOS 18 phút nhưng repo có ít nhất 3 cách đo "TOS" (12,26 phút Q1; 8,5 phút/phiên; 23 phút/MAU/tháng); doanh thu 5,4B "= +30% so với 2025" nhưng 2025 lúc thì ước 4,5B (`topik-overview`), lúc suy ra 4,15B (`2026-product-plan-topik-may-dec`).
- **Điểm không xấu như báo cáo gợi ý:** CR, upsell và hành vi người mua sau mua đều tốt hơn HSK rõ rệt. TOPIK II iOS đã có D30 3,84%. Bài toán lớn nhất là **tệp đầu phễu và tần suất giữa kỳ thi**, không phải giá trị sản phẩm với người đã trả tiền.

### G2. Vấn đề cần cải thiện

> **Tóm tắt**
> - 9 vấn đề, xếp theo tác động: (1) không lớn lên; (2) chưa có thói quen giữa các kỳ thi; (3) vòng đời người mua bị bỏ ngỏ; (4) nợ UX Đề thi sau UI v2; (5) đo lường thiếu tin cậy; (6) danh mục thị trường lệch chiến lược; (7) kỹ năng đầu ra TOPIK II yếu; (8) kỷ luật thực thi; (9) EPS.
> - G2.10 phản biện 11 kết luận trong báo cáo: lift theo level, DAU/MAU, UI v2, Đề dự đoán 108, tỷ trọng doanh thu TW…

Xếp theo mức tác động lên doanh thu 2027 và Gate. Ký hiệu: **[DK]** = dữ kiện có trong file hoặc từ query [Q-n], **[GT]** = giả thuyết của tôi.

**1. Không lớn lên: tăng trưởng chỉ đến từ CR trên một tệp co lại.**
- *Hiện trạng:*
  - Doanh thu T1–T9 3.894,8M so với 3.779,6M cùng kỳ 2025 (cộng từ `2026-Q1-TOPIK-marketing` và các báo cáo tháng T4–T9): **+3,0%**, trong khi kế hoạch năm là +30%.
  - MAU GA4 T9 −8,1% YoY; DAU −12,1% YoY (4.181 → 3.674) [Q-1, Q-2].
  - PBI T9: User Tổng −23,7%, NU −24,9%, Organic −13,2% YoY. Revenue bridge YoY: ΔUser −86,3M, ΔCR +137,1M (`2026-09-marketing-migii-topik` B2).
  - KR, thị trường lõi của Korea Track, giảm 23,0% YoY ở T9.
- *Vì sao:*
  - [DK] Organic VN mất ranking từ khóa "topik", "luyện thi topik"; tài khoản ASA bị on hold; TW và JP mất hiệu ứng seeding; UAC iOS KR không giải ngân hai tháng liền.
  - [DK] Theo phân tích backend của team, người mua chủ yếu là user đã đăng ký 1–2 năm; tệp D0–D7 gần như không chuyển đổi.
  - [GT] Sản phẩm không có cơ chế "kéo user mới" tự thân (chia sẻ kết quả, giới thiệu bạn). Community Hub, vốn được đặt cược cho organic, chưa ship.
- *Tác động:*
  - CR có trần: khi tệp cũ đã mua hết thì doanh thu phẳng.
  - Lộ trình STRATEGY (TOPIK+EPS ~$680K năm 2028, tức ~17B VND theo tỷ giá ngầm định 23,05B = $920K) đòi hỏi ~+80%/năm trong 2027–2028 (từ mức ước ~5,15B năm 2026), trong khi 9 tháng 2026 chỉ +3,0% YoY.

**2. Thói quen giữa các kỳ thi chưa có. DAU/MAU đi lùi YoY.**
- *Hiện trạng:*
  - DAU/MAU GA4 6,5–7,2% suốt 9 tháng; T9/2026 6,86% so với 7,18% T9/2025 [Q-2].
  - 57,2% MAU T9 chỉ active 1 ngày; chỉ 3,1% active ≥10 ngày [Q-5].
  - D30 cohort T8 2,15%, Android 1,82% [Q-4]; mục tiêu Trục 0 là D30 Android ≥2,5%.
  - Lộ trình: 20,2% MAU xem, nhưng chỉ **3,4%** submit (`data-brief` 2.6); D7 của Lộ trình TOPIK I chỉ 1,5% (`feature-by-level`).
- *Vì sao:*
  - [DK] Retention Bundle (Daily Mission, Streak) là P0 Q2/2026 theo STRATEGY nhưng đến hết T9 chưa có. Error Notebook mới có ở dạng Wrong drill.
  - [DK] Các bet retention của plan H2 (Community Hub T7, Practice UX T9, Dashboard T10) đều chưa ship; capacity bị kéo sang campaign (Đấu trường TOPIK, Thỏ Ngọc, Trung thu).
  - [DK] PRD SRS Từ vựng Phase 3 (`2026-08-module-tu-vung-phase3-PRD-draft`) đã có nhưng chưa có sprint.
  - [GT] Lịch thi TOPIK dồn vào 4 tháng (T3, T4, T7, T10). Ngoài 4–6 tuần trước kỳ thi, user không có lý do nhỏ để mở app mỗi ngày.
- *Tác động:* Trục 0 fail; mọi đồng UA bị "đánh thuế"; renewal yếu vì user premium không gắn bó giữa các kỳ.

**3. Vòng đời người mua bị bỏ ngỏ: renewal 5,9% trên một "làn sóng hết hạn" lớn.**
- *Hiện trạng:*
  - 2.822 kỳ premium TOPIK còn hạn (53%), chủ yếu gói 6M/12M, sẽ hết hạn trong 2026–2027 (`2026-10-06-topik-upsell-renewal` 3.1).
  - Renewal sạch 5,9%; renewal trong 30 ngày sau hết hạn 5,6%; 43% lượt renewal sau >90 ngày.
  - Gói 12M mua từ 01/2026 bắt đầu hết hạn từ 01/2027; EPS 6M đầu tiên hết hạn 16/10/2026.
  - Upsell do prediction dẫn dắt, nhưng đơn Đề dự đoán giảm qua từng kỳ (165 → 81 → 98 → 6 trong T9).
- *Vì sao:*
  - [DK] Không có luồng nhắc trước hạn, offer gia hạn hay win-back nào trong action log Q1–Q3.
  - [DK] Người mua vẫn active: W4 51,5%, trung vị 6 ngày active/30 ngày [Q-8]. Nghĩa là họ còn dùng app nhưng không được "bán lại".
  - [GT] Gói 6M được mua cho một kỳ thi; khi kỳ thi qua, không có lý do để gia hạn nếu app không gắn với kỳ thi tiếp theo.
- *Tác động:* [GT] Nếu nâng renewal của ~2.800 kỳ từ 5,9% lên 15%, doanh thu thêm ~255 đơn × ~800K ≈ **~200M/năm** với chi phí UA gần bằng 0. Đây là đòn bẩy rẻ nhất của 2027.

**4. Module Đề thi và kiến trúc paywall sau UI v2 (25/5) có nợ UX, nhưng thiệt hại doanh thu chưa được chứng minh.**
- *Hiện trạng:*
  - Completion Đề Full TOPIK I 39–41% → 26%, TOPIK II 23% → 14% từ T6.
  - Traffic paywall từ `full_test` 2,1K → 0,3K user/tháng.
  - Lý thuyết dạng bài −67% so với đỉnh; Tài liệu mất tracking/entry từ T8.
  - Cap 10 câu ở Luyện tập: tỷ lệ bấm nâng cấp ~34–36% → ~25–29% (đã gộp event mới `practice_unclock_click`; bản đầu ghi nhầm 33,9% → 7,7% do đổi event từ v1.9.99).
- *Vì sao:*
  - [DK] Số user **nộp** Đề Full TOPIK I gần như không đổi (770 ở T1, 778 ở T9); completion giảm vì số user **bắt đầu** tăng (1.984 → 2.948). Ở T9 có 550 user free nộp Đề Full TOPIK I [Q-11], nên sau UI v2 free user được làm đề, tức điểm chặn paywall đã dời.
  - [DK] TOPIK II thì giảm thật: số user nộp Đề Full 360 (T1) → 246 (T9). Ngay cả Premium cũng chỉ 18,2% hoàn thành [Q-11].
  - [GT] Đề TOPIK II dài (Nghe+Viết+Đọc, khoảng 3 tiếng), thiếu lưu tiến độ và làm theo phần. Đây là vấn đề sản phẩm có từ trước UI v2.
- *Tác động:* trải nghiệm thi thử của đúng tệp trả tiền nhiều nhất (TOPIK II) kém; "Mở đề thi" vẫn là lý do mua #1 (33,8%, `data-brief` 3.6).

**5. Đo lường không đủ tin cậy để ra quyết định.**
- *Hiện trạng [DK]:*
  - DAU/MAU có 3 con số cho cùng tháng T9: 8,76% (BQ, báo cáo), 7,75% (BQ bỏ event `EPS`), 6,86% (GA4) [Q-2, Q-3].
  - D30 có 3 nguồn: Firebase Q2 1,72%; BQ data brief 2,06% (chỉ loại 3 event notification); BQ [Q-4] 2,15%.
  - CR có 3 định nghĩa: PBI 2,42%; proxy BQ 561 người mua / 52.361 user = 1,07%; theo level (`feature-by-level`) 0,97% / 3,75%.
  - "Thị trường" có 2 định nghĩa: geo BQ (KR 30% MAU, 263 người mua proxy ở T9 [Q-9]) và PBI (KR 69 đơn). "TW 21% doanh thu" (`CONTEXT.md`, GA4 IAP T7) trái ngược "TW 6,6% doanh thu" (PBI T9).
  - Premium V2 không gắn `source`; popup sự kiện chỉ có event show; mỗi release đều làm hỏng event (Đấu trường TV hỏng 4 tầng, widget, Tài liệu).
  - Firestore đã có 6 A/B experiment (`CONTEXT.md`), nhưng chưa release lớn nào (UI v2, cap 10 câu, gating Ngữ pháp) có A/B hay holdout.
- *Tác động:* không chấm được Trục 0, không biết UI v2 có làm mất tiền không, không gán được doanh thu cho tính năng. Mọi khuyến nghị đều chỉ ở mức "tương quan".

**6. Danh mục thị trường lệch so với chiến lược.**
- *Hiện trạng:*
  - KR: doanh thu −23,0% YoY (T9), User Ads −52,6% YoY do UAC iOS không giải ngân. Riêng Organic KR +36,3% MoM nhờ seeding.
  - TW: user −51,7% MoM; Me/Re 31,91%. Báo cáo 05/09 ghi **44/46 user TW khởi tạo thanh toán gặp payment fail (95,7%)** (`2026-09-05-topik-taiwan-market-behavior` §7). Tuy vậy, tỷ lệ người mua proxy TW vẫn 1,60%, gấp đôi VN (0,78%) [Q-9].
  - TH thực chất là thị trường EPS (55,9% NU chọn EPS, `CONTEXT.md`); quyết định "pivot EPS hay rút" quá hạn 12/9.
  - Affiliate ~25% doanh thu Q1, nhưng 2 publisher chiếm 80% doanh thu AFF.
- *Vì sao:* [DK] Năng lực creative yếu (CPI +39,8% YoY, video Đấu trường không kịp); [GT] scale ngân sách TW trước khi sửa thanh toán và rating.
- *Tác động:* KR4 (TW x2 Q4/2026) và KR5 (KR+TH profitable 2027) của STRATEGY khó đạt.

**7. TOPIK II là nửa số người mua, nhưng kỹ năng đầu ra (Viết/Nói) còn yếu.**
- *Hiện trạng:*
  - TOPIK II = 22% MAU, 49,7% người mua proxy T9, tỷ lệ mua 2,42% so với 0,88% TOPIK I [Q-9].
  - Viết: 17,6% user TOPIK II vào, chỉ **1,9%** user TOPIK II nộp một bài; AI chấm Viết 2,4% (`2026-10-05-topik-writing-flow`).
  - Nói: reach 10,4% TOPIK II; completion 25,6%.
  - Upsell MIA/AI chỉ 2,9% user premium; 151 đơn `mia_25uses` T9 chưa rõ trả phí hay quà.
- *Vì sao:* [DK] Rớt lớn sau màn hướng dẫn (−48%) và trong lúc làm bài (−67%); AI chấm câu 51–52 trên app bị Cancel ở T2; `part_No` không đo được từng câu 51–54. [GT] Viết TOPIK II khó và lâu; user cần được dẫn từng câu, không phải một đề.
- *Tác động:* khác biệt cạnh tranh duy nhất được chính plan thừa nhận ("FunPik không có AI", plan §2.4) đang chưa được biến thành giá trị dùng hằng ngày.

**8. Kỷ luật thực thi: kế hoạch H2 quá tải, chi phí cơ hội lớn.**
- *Hiện trạng [DK]:*
  - Plan T5–T12 có **13 launch** (§8.1). Đến T9, các bet lớn (Community Hub, AI biên phiên dịch, Practice UX redesign, Dashboard cá nhân hóa) **đều chưa ship**; Gen đề AI còn In Progress vì lỗi nghĩa/format.
  - Campaign-feature có KPI chuyển đổi nhưng ra 0: Đấu trường TOPIK (0 chuyển đổi sau 2 phase), Thỏ Ngọc (0 đơn mã), Trung thu (trial 0/17).
  - Q3 action log không có số trước/sau cho task nào.
- *Vì sao:* [GT] Roadmap được viết theo dạng danh sách tính năng, không gắn với một chỉ số dẫn dắt duy nhất, nên dễ bị campaign ngắn hạn chen ngang.
- *Tác động:* Gate 0 ("Retention Bundle shipped") đã trễ; mục tiêu D30 3,0% cuối năm gần như chắc chắn trượt.

**9. EPS: nhỏ, theo năm, nhưng là cửa vào Korea Track.**
- *Hiện trạng:* 157 user premium EPS, 178 đơn T4–T9 (~30/tháng); reach EPS 3,1% MAU (T9); upsell EPS 7,0%; 42/157 user EPS đồng thời có premium TOPIK (`topik-upsell-renewal` §5). D30 nhóm chọn EPS 1,79% [Q-4].
- *Vì sao:* [DK] EPS thi 1 lần/năm (T4), nên giữa kỳ hầu như không có lý do dùng app.
- *Tác động:* renewal EPS sẽ dồn vào trước 04/2027; nếu không chuẩn bị luồng gia hạn từ Q4/2026 thì mất trọn một vòng.

#### G2.10 Phản biện các kết luận hiện có

| Kết luận trong báo cáo | Vấn đề | Cần làm |
|---|---|---|
| "DAU/MAU T9 8,8%, sát mục tiêu 9%" (bản đầu, **đã sửa**) | Bị thổi phồng bởi event `EPS` (~600 user-ngày/ngày không có `user_engagement`, mang param `previous_os_version`). Bỏ event này: 7,75% (BQ); GA4: 6,86%; T9/2025: 7,18% [Q-2, Q-3] | Loại `EPS` khỏi định nghĩa chủ động; chốt **một** nguồn DAU/MAU cho toàn dòng Migii |
| "Viết 3,65x, Nói 3,22x, TV nâng cao 3,06x: tính năng ngách TOPIK II mới là nơi ra tiền" (bản đầu ghi 3,78x/3,28x/3,09x) | **Nhiễu do level.** Viết/Nói gần như chỉ hiện với TOPIK II, mà TOPIK II mua nhiều gấp 2,75 lần. Trong cùng TOPIK II: Viết **1,61x**, Nói **1,36x**, TV nâng cao 2,06x, Đề thi 1,83x, Lộ trình 2,61x [Q-10] | Ưu tiên theo lift trong cùng level; A/B entry Viết/Nói trên Home TOPIK II trước khi đổ thêm nguồn lực |
| "UI v2 làm completion Đề Full giảm 1/3" 🔴 | Ở TOPIK I, số user **nộp** không giảm (770 → 778); completion giảm vì nhiều user bắt đầu hơn, trong đó có user free (550 user free nộp ở T9 [Q-11]). Ở TOPIK II mới giảm thật (360 → 246), và Premium cũng chỉ 18,2% | Tách 2 câu hỏi: (1) chính sách gating đề có đổi không (PO xác nhận); (2) UX đề TOPIK II (lưu tiến độ, làm theo phần) |
| "Mất ~85% traffic paywall `full_test` có thể là nguyên nhân chính khiến CR giảm Q2" | CR T6 1,54% được marketing giải thích bằng mix NU TW/TH; CR T8–T9 đã lên 1,95% → 2,42% dù `full_test` vẫn thấp; `(not set)` tăng gấp 2 từ T6 vì Premium V2 không gắn `source`. Người mua proxy T1 626 so với T9 561 (−10%) | Gắn `source` cho Premium V2 rồi mới kết luận; holdout gating đề 10% |
| "Đấu trường TOPIK 0 chuyển đổi" | "0" là số đơn dùng **mã đấu trường**. Người mua có dùng Đấu trường trước khi mua với lift 2,28 (tương quan) | Giữ kết luận "dừng phát triển", nhưng đổi KPI campaign sang người mua trong 7 ngày sau tham gia so với nhóm đối chứng |
| "Wrong drill W1 57,4%, bright spot" | Self-selection: user làm sai rồi chủ động làm lại vốn là user tích cực. Cohort là "ngày đầu dùng tính năng", gồm cả user cũ | Đúng hướng để làm "nhiệm vụ ngày", nhưng đo bằng A/B (push Wrong drill so với không) |
| "TOPIK II 25% MAU nhưng 57% người mua" | Mẫu 301 người mua proxy trên 17.928 user có level (`feature-by-level`), không có EPS. Đo lại T9: TOPIK II 22% MAU, **49,7%** người mua [Q-9] | Dùng "≈50%". Kết luận hướng vẫn đúng |
| "TW 7% user nhưng ~21% doanh thu" (`CONTEXT.md`) | Số GA4 T7 chỉ gồm IAP. PBI: TW 7,3% (T8), **6,6%** (T9) doanh thu | Dùng PBI cho tỷ trọng doanh thu; TW vẫn là thị trường giá trị cao trên đầu user (tỷ lệ mua proxy 1,60%) |
| "Retention Q3 lần đầu đạt cả 3 target (D30 2,06%)" (`data-brief`) | So Firebase (Q2) với BQ (Q3) là khác định nghĩa; BQ chỉ loại 3 event notification; cohort T8 trùng mùa ôn 108 | So cùng định nghĩa. Theo [Q-4]: D30 2,15%, chưa đạt 2,5% (Q3) |
| "Đề dự đoán 108 chỉ 6 đơn: rủi ro" | Kỳ thi 108 ở T10; mở bán muộn (pre-order 29–30/9). Đánh giá theo T9 là sớm, nhưng xu hướng theo kỳ đúng là giảm (165 → 81 → 98) | Hậu kiểm 108 vào cuối T10; đặt KPI đơn **theo kỳ**, không theo tháng |
| "Monetization dựa vào mùa thi" | Đúng, nhưng thiếu vế renewal: 43% renewal xảy ra sau >90 ngày, tức user quay lại theo kỳ thi kế tiếp mà không được đón | Thêm luồng win-back theo lịch thi (G3.4) |

#### G2.11 Chỉ số đang thiếu hẳn

| Chỉ số | Vì sao cần | Trạng thái |
|---|---|---|
| **Exam-readiness** (NSM lagging của STRATEGY) | North Star chính thức nhưng chưa từng được định nghĩa hay đo cho TOPIK | Không có |
| Ngày thi mục tiêu + cấp mục tiêu (TOPIK 1–6) của user | Cá nhân hóa, renewal và win-back theo lịch thi | Kế hoạch "Đặt mục tiêu + đếm ngược" (T9) chưa ship |
| Kết quả thi thật (tự báo) | Cơ sở cho marketing kết quả và readiness | Không có |
| `onboarding_level` bất biến | Param `level` bị ghi đè theo level hiện tại; 15,3% NU không chọn level | Không có user property |
| Renewal/upsell theo `userId` gắn với hành vi app | Biết tính năng nào giữ người mua | Đơn hàng chưa join được vào BQ |
| CR theo **mọi kênh** (gồm web, chuyển khoản, AFF) theo level và thị trường | Proxy `popup_after_premium` chỉ bắt luồng in-app; geo ≠ thị trường PBI | Không có |
| Refund rate, crash/ANR theo version | Guardrail chất lượng | Refund T9 chưa có số |
| NPS / CSAT định kỳ | Đo chất lượng, đặc biệt AI chấm Viết | Không có trong repo |
| D30 theo cohort tháng × level × nền tảng × version | Chấm Trục 0 và Gate | Chỉ có cohort lẻ (Q2 Firebase, T8 BQ) |

### G3. Khuyến nghị 2027

> **Tóm tắt**
> - Chiến lược năm: "Giữ người học giữa các kỳ thi, bán theo vòng đời kỳ thi, thắng TOPIK II bằng kỹ năng đầu ra".
> - Roadmap: Q1 renewal engine + Habit MVP + onboarding v2; Q2 Viết TOPIK II từng câu + Đề Full có lưu tiến độ + Gate 2; Q3 Readiness Score + Gate T; Q4 scale có kiểm soát.
> - Dừng: Đấu trường TOPIK, gói Video, campaign không có tracking, trial làm quà, release lớn không A/B.

#### G3.1 Chiến lược năm

**"Giữ người học giữa các kỳ thi, bán theo vòng đời kỳ thi, thắng TOPIK II bằng kỹ năng đầu ra."**

Ba trụ cột và một nền:
1. **Exam-cycle Habit loop (Trục 0).** SRS Từ vựng (PRD Phase 3 đã có), "Nhiệm vụ hôm nay" dựng trên Wrong drill và Sổ tay, streak, đếm ngược ngày thi, first-win ngày 0. Từ vựng đã là anchor (49% user quay lại D1 vào Từ vựng, `data-brief` 4.2), nên không cần xây từ đầu.
2. **TOPIK II Output Skills + sửa Đề thi.** AI chấm Viết theo từng câu 51–54, luồng Viết dẫn từng bước; luyện Nói; Đề Full TOPIK II có lưu tiến độ và làm theo phần.
3. **Lifecycle monetization theo lịch thi.** Renewal engine cho làn sóng 6M/12M, Đề dự đoán bán kèm gia hạn, flashsale 12h có kỷ luật, thử giá 12M so với vĩnh viễn, Korea Track (TOPIK+EPS).
4. **Nền: đo lường và thử nghiệm.** Một định nghĩa chỉ số, đơn hàng join vào BQ, A/B + holdout cho mọi release lớn.

Phân bổ nguồn lực đề xuất trong phần dev của TOPIK+EPS (STRATEGY 2027 cấp 15%, đã gồm Học+Luyện nếu Gate 1a pass):

| Hạng mục | Nếu **không** có Học+Luyện (kịch bản dự kiến) | Nếu Gate 1a pass |
|---|---|---|
| Trụ cột 1: Habit loop | 35% | 25% |
| Trụ cột 2: TOPIK II Output + Đề thi | 30% | 20% |
| Trụ cột 3: Lifecycle monetization | 15% | 10% |
| Nền: đo lường, chất lượng | 15% | 10% |
| EPS | 5% | 5% |
| Học+Luyện TOPIK | 0% | 30% |

Đây là đề xuất, cần BO duyệt. Phần Habit loop có thể lấy từ ngân sách Trục 0 (10% năm 2027) thay vì từ 15% của TOPIK.

#### G3.2 Hệ thống chỉ số 2027

| Cấp | Chỉ số | Định nghĩa / cách đo | Baseline 2026 | Mục tiêu 2027 |
|---|---|---|---|---|
| **NSM lagging** | **Exam-Ready Learners/tháng** | User có ngày thi + cấp mục tiêu, trong 30 ngày đạt điểm thi thử ≥ ngưỡng cấp đó (TOPIK I: cấp 1 ≥80, cấp 2 ≥140/200; TOPIK II: cấp 3 ≥120, cấp 4 ≥150, cấp 5 ≥190, cấp 6 ≥230/300) **và** đã luyện đủ kỹ năng của đề (TOPIK II gồm Viết). Đo bằng BQ + user property mới | Chưa có | Q1: chốt định nghĩa. Q2: baseline. Q4: +40% so với baseline Q2 |
| **NSM leading** | **% MAU active ≥4 ngày/tháng** | BQ, user chủ động (loại notification, `EPS`, `first_open`, `session_start`…) | **14,8%** (T9) [Q-5] | 17% (Q2) → **20%** (Q4/2027) |
| Leading (STRATEGY) | DAU/MAU | Một định nghĩa thống nhất toàn dòng: BQ, bỏ event `EPS` | **7,75%** (BQ T9); GA4 6,86% | **9,0%** BQ (Q4/2027) ⚠️ |
| Activation | % NU hoàn thành ≥1 bài/đề/kết quả ngày 0 | Như [Q-6] | 25,5% | ≥35% |
| Activation | % NU không có level sau onboarding | Như [Q-4] | 15,3% (D1 4,3%) | ≤7% |
| Retention | D1 / D7 / D30 NU | Cohort tháng × level × nền tảng, định nghĩa [Q-4] | 21,0% / 5,4% / 2,15% | 24% / 6,5% / **2,5% (Q2) → 2,8% (Q4)** ⚠️ |
| Retention | D30 Android | Như trên | 1,82% | ≥2,3% |
| Retention | Người mua còn active tuần 4 | Như [Q-8] | 51,5% | ≥60% |
| Monetization | CR tổng (PBI) | Đơn / User Tổng PBI | 2,42% (T9); Q1 2,47%, T6–T7 1,38–1,54% | TB năm ≥2,2%, không tháng nào <1,8% |
| Monetization | **Renewal sạch** | `topik-upsell-renewal`, kỳ bắt đầu từ 2026 | 5,9% | **15%** (đo trên làn sóng 12M) |
| Monetization | Renewal trong 30 ngày sau hết hạn | Như trên | 5,6% | 10% |
| Monetization | Upsell sạch | Như trên | 6,1% | 8% |
| Monetization | ARPPU (PBI, không gồm Admob) | Re/đơn | 795K | ≥830K |
| Monetization | Đơn Đề dự đoán / kỳ | purchase-history | 165 · 81 · 98 · (108 chờ) | ≥120/kỳ, ≥40% bán kèm gia hạn |
| Business | Doanh thu năm | PBI | ~5,15B (ước: T1–T9 3.894,8M + Q4 bằng TB T7–T9 419M/tháng) | **~6,2B (+20%)**; stretch 7,0B ⚠️ |
| Business | User Tổng (PBI) YoY | PBI | −23,7% (T9) | ≥0% từ Q2/2027 |
| Business | Me/Re | PBI | 27,73% (T9) | ≤26% |
| Quality | Refund rate; NPS quý; CSAT AI chấm Viết | Survey in-app, CS | Chưa có | Refund <1,5%; NPS và CSAT có baseline Q1 |

#### G3.3 Gate và kịch bản (gắn với Gate của STRATEGY)

Theo STRATEGY, TOPIK chỉ nhận Học+Luyện nếu HSK qua **Gate 1a (Q1/2027)**. Mục G của báo cáo HSK đánh giá HSK gần như chắc chắn fail Gate 1 (Q4/2026) và đề xuất gia hạn tới Gate 1b (Q2/2027). Hệ quả cho TOPIK:

| Kịch bản HSK | Xác suất (ước) | Quyết định cho TOPIK 2027 |
|---|---|---|
| HSK pass Gate 1a (Q1/2027) | Thấp | TOPIK bắt đầu Học+Luyện từ Q2/2027 (Gate 2), **nhưng** chỉ khi TOPIK đã đạt điều kiện riêng: D30 ≥2,5%, % MAU ≥4 ngày ≥17%. Nếu chưa, Học+Luyện sẽ chạy trên một nền thói quen yếu |
| **HSK fail mềm, gia hạn tới Gate 1b (Q2/2027)** | **Dự kiến** | TOPIK **giữ Ôn+Thi** theo STRATEGY, nhưng chạy ngay từ Q1/2027 lớp Habit (Daily Mission, Streak, SRS, Error Notebook). Đây là **Trục 0**, không phải Học+Luyện, nên không vi phạm Gate 1a. Đề xuất thêm **Gate T (Q3/2027)** riêng cho TOPIK ⚠️: D30 ≥2,5%, % MAU ≥4 ngày ≥18%, doanh thu 6 tháng đầu ≥ +15% YoY → BO cân nhắc cho TOPIK pilot "Học" hẹp (lộ trình TOPIK I sơ cấp, tận dụng PRD Lộ trình học `2026-05-01-lo-trinh-hoc-topik-PRD-draft`) từ Q4/2027, độc lập với HSK |
| HSK fail cứng (D30 <1,5% sau Q2/2027) → harvest | Trung bình | TOPIK trở thành **ứng viên pilot Depth thay HSK** cho 2028 nếu qua Gate T ⚠️. Waterfall STRATEGY (TOPIK/EPS Học+Luyện +$300–500K năm 2027) cần được dời sang 2028 |
| Không đạt Gate T | – | Giữ Ôn+Thi + Habit; dồn nguồn lực vào lifecycle monetization và TOPIK II; không mở Học+Luyện trong 2027 |

Gate khác áp cho TOPIK:
- **Gate 2 (Q2/2027):** "Bundle Track live, Pricing tiers live". Với TOPIK, đề xuất Korea Track bản tối thiểu = gói TOPIK + EPS (42/157 user EPS đã có premium TOPIK) và thử giá 12M so với vĩnh viễn.
- **Gate 3 (Q4/2027):** "5+ sản phẩm có Học+Luyện". Nếu HSK fail, mục tiêu này không đạt; TOPIK không nên bị ép ship Học+Luyện vội chỉ để đủ số.

#### G3.4 Roadmap 2027 theo quý

**Trước 31/12/2026 (điều kiện vào 2027):**
- Xong tracking bắt buộc (G3.6), đặc biệt định nghĩa DAU/MAU bỏ event `EPS` và `source` cho Premium V2.
- Hậu kiểm Đề dự đoán 108 theo kỳ (số đơn, ngày mở bán, kênh).
- **Renewal reminder D-14/D-7 + offer nâng lên 12M/vĩnh viễn live trước 01/2027**, khi gói 12M đầu tiên của 2026 bắt đầu hết hạn. EPS: luồng gia hạn cho kỳ 6M hết hạn từ 16/10/2026.
- Sửa thanh toán TW (95,7% payment fail theo báo cáo 05/09) trước khi tăng ngân sách TW.
- Chốt quyết định TH (EPS-only organic hay rút).

**Q1/2027: Đo đúng, đón làn sóng gia hạn, xây thói quen.** Có kỳ thi khoảng T3 và EPS T4 (dự kiến, cần xác nhận lịch chính thức).

| Hành động | Vấn đề | KPI (baseline → mục tiêu) | Owner | Ưu tiên |
|---|---|---|---|---|
| Renewal engine: nhắc trước hạn, offer gia hạn theo kỳ thi kế tiếp, win-back user hết hạn >90 ngày trước mỗi kỳ | #3 | Renewal 30 ngày 5,6% → 9%; renewal sạch 5,9% → 10% | PO + MKT (Monet) | P0 |
| Habit MVP: SRS Từ vựng (PRD Phase 3) + "Nhiệm vụ hôm nay" 3 việc (ôn SRS, 1 bài Wrong drill, 1 bài kỹ năng) + streak + push deep-link khung giờ vàng | #2 | % MAU ≥4 ngày 14,8% → 16%; D7 5,4% → 6% | PO + Tech | P0 |
| Onboarding v2: bắt buộc chọn level (hoặc test 3 câu), hỏi ngày thi + cấp mục tiêu, dẫn vào 1 bài ngắn đúng level, dời popup sale tới sau bài đầu | #2, #5 | NU không level 15,3% → 8%; hoàn thành D0 25,5% → 30% | PO + UIUX | P0 |
| Khung A/B + holdout 10% (tận dụng Firestore experiments), dashboard cohort thống nhất | #5 | 100% release lớn có A/B/holdout | Data + Tech | P0 |
| EPS: renewal và đề dự đoán EPS trước kỳ T4 | #9 | Đơn EPS T1–T4/2027 ≥ 2× cùng kỳ (T4/2026: 18 đơn) | PO + MKT | P1 |
| Thử giá: 12M so với vĩnh viễn so với 6M, đo CR × ARPPU | #1, #3 | Có dữ liệu cho ≥2 tier | PO + BO | P1 |

**Q2/2027: Kỹ năng đầu ra TOPIK II, chấm Gate 2.**

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| Luồng Viết dẫn từng câu 51–54 + AI chấm theo câu, bán lượt AI **trong ngữ cảnh** khi hết lượt | #7 | % TOPIK II nộp bài Viết 1,9% → 4%; upsell MIA/AI 2,9% → 4,5% | PO + Tech (AI) | P0 |
| Đề Full TOPIK II: lưu tiến độ, làm theo phần, kết quả theo kỹ năng | #4 | Completion Đề Full TOPIK II 14,4% → 22%; Premium 18,2% → 30% | PO + Tech | P0 |
| Thay cap cứng 10 câu bằng offer theo ngữ cảnh (A/B) | #4 | Tỷ lệ bấm nâng cấp Luyện tập (gộp `practice_unclock_click`) 28,9% → ≥33%, không giảm lượt luyện tập/user; gắn `source` trước khi test | PO | P1 |
| Korea Track tối thiểu: gói TOPIK + EPS; giá 12M chính thức nếu test Q1 dương | #3, #9 | ARPPU 795K → 830K | PO + BO | P1 |
| Luyện Nói có chấm (nếu công nghệ speech đạt ngưỡng; nếu không, giữ luyện nói tự ghi âm + mẫu) | #7 | Completion Nói 25,6% → 35% | PO + Tech (AI) | P2 |
| **Chấm Gate 2 (STRATEGY) + kiểm tra giữa kỳ Gate T** | – | D30 ≥2,5%; % MAU ≥4 ngày ≥17% | BO | P0 |

**Q3/2027: Readiness và chấm Gate T.** Kỳ thi khoảng T7.

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| Exam-Readiness Score + kế hoạch tới ngày thi (tận dụng PRD Dự đoán điểm `2026-04-01-hệ-thống-dự-đoán-điểm-PRD-draft`) | NSM | Exam-Ready Learners +20% so với baseline Q2 | PO + Data | P0 |
| Khảo sát kết quả thi sau mỗi kỳ (tự báo) | G2.11 | ≥300 phản hồi/kỳ | PO + MKT | P1 |
| Lộ trình: rút ngắn milestone, gắn vào Nhiệm vụ hôm nay | #2 | Submit Lộ trình 3,4% → 8% | PO + UIUX | P1 |
| **Chấm Gate T** (đề xuất mới) | – | D30 ≥2,5%; % MAU ≥4 ngày ≥18%; doanh thu H1 ≥ +15% YoY | BO | P0 |

**Q4/2027: Scale có kiểm soát.** Kỳ thi khoảng T10.

| Hành động | Vấn đề | KPI | Owner | Ưu tiên |
|---|---|---|---|---|
| Phân bổ UA theo D30/LTV cohort thay vì CPI; tăng ASO/ASA VN, KR | #1, #6 | User Tổng PBI YoY ≥0%; D30 paid 1,78% → ≥2,1% | MKT | P1 |
| Nếu qua Gate T: pilot "Học" hẹp cho TOPIK I sơ cấp | Gate T | Theo PRD; D30 nhóm pilot ≥ nhóm đối chứng +0,5pp | PO | P1 ⚠️ |
| Chấm Gate 3 (STRATEGY) và chốt kế hoạch 2028 | – | Doanh thu năm ~6,2B; DAU/MAU 9% (BQ) | BO | P0 |

#### G3.5 Dừng / giảm (stop doing)

- **Dừng phát triển Đấu trường TOPIK** (0 chuyển đổi qua mã sau 2 phase). Giữ Đấu trường TV theo mùa thi, gắn vào Nhiệm vụ hôm nay.
- **Dừng bán gói Video riêng** (18 đơn trong 9 tháng; gói AI video 1 đơn). Giữ Video làm nội dung.
- **Dừng campaign-feature không có tracking SRS và KPI phễu từ ngày đầu** (Thỏ Ngọc chỉ có 1 event, 0 đơn mã). **Dừng phát trial làm quà** (Trung thu 0/17).
- **Tối đa 2–3 mốc sale/tháng, chỉ flashsale 12h**, không chồng mã trong tuần sale (sale 2 ngày +31%, flashsale 12h +85–107%; 2 mốc chồng mã cuối T9 −33% và −38%).
- **Hoãn** Community Hub dạng XL, AI biên phiên dịch, AI Chatbot, Gen đề theo lỗi sai: không cái nào ship trong 2026, và chưa cái nào gắn với chỉ số dẫn dắt của 2027. Chỉ mở lại khi Habit loop và TOPIK II Output đạt KPI Q2.
- **Không tăng ngân sách TW trước khi sửa thanh toán và rating**; giữ cap 0đ cho TH và tắt Ads Android KR (đã chứng minh: cắt 68,7% chi phí, doanh thu Android KR +36,4%).
- **Dừng báo cáo DAU/MAU theo định nghĩa BQ cũ** (gồm event `EPS`) và **dừng release lớn không có A/B, holdout và checklist tracking** (UI v2, cap 10 câu, gating Ngữ pháp).
- **Bỏ** các mục tiêu thiếu baseline: D30 3,0% cuối 2026, TOS 18 phút (chưa có định nghĩa), practice adoption 55% (TOPIK I không có Viết/Nói nên trần thấp). Thay bằng G3.2.

#### G3.6 Tracking bắt buộc trước khi chạy 2027 (hạn 31/12/2026)

1. **Định nghĩa user chủ động thống nhất**: loại `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, **`EPS`**, `first_open`. Tech xác nhận event `EPS` là gì và đổi tên/loại khỏi luồng analytics.
2. `source` trên `premium_screen_view` và `premium_payment_scr_view` (Premium V2); khôi phục tracking Tài liệu.
3. Event mua server-side (gồm web, chuyển khoản, AFF) join theo `userId` vào BQ; xác minh `popup_after_premium` có fire cho premium tặng/trial hay không (T9 có 561 người mua proxy, trong khi PBI ghi 514 đơn tổng gồm cả web).
4. User property: `onboarding_level` (bất biến), `target_level` (1–6), `exam_date`, `premium_type` (none, 6M, 12M, lifetime, EPS, MIA).
5. Đủ event cho Viết theo câu (`part_No` 51–54), widget (`vocab_widget_open_click`), popup sự kiện (show/click/close/CTA).
6. Spec tracking diff + checklist QA cho mỗi release; cảnh báo khi event tăng/giảm >50% sau release.
7. Một dashboard cohort D1/D7/D30 theo tháng × level × nền tảng × version, chung định nghĩa với HSK.
8. Tách doanh thu chuyển khoản theo quốc gia user (KR đang bị ghi sang VN) và đo refund rate.

#### G3.7 Xung đột với chiến lược đã chốt (cần BO xác nhận)

| Đề xuất | Xung đột | Lý do vẫn đề xuất |
|---|---|---|
| DAU/MAU 9% (BQ, định nghĩa mới) cho Q4/2027 | NSM ≥10%; Trục 0 ≥9% cuối Q3/2026 | Baseline thật là 7,75% (BQ) / 6,86% (GA4), đi ngang 9 tháng và thấp hơn YoY. 10% chỉ khả thi sau khi Habit loop đã chứng minh |
| D30 2,8% cuối 2027 | Plan TOPIK: 3,0% cuối 2026 | Chưa có sản phẩm retention nào ship trong 2026; D30 cohort T8 mới 2,15% |
| Doanh thu ~6,2B (+20%), stretch 7,0B | Waterfall STRATEGY: TOPIK/EPS Học+Luyện +$300–500K năm 2027; mix 2028 TOPIK+EPS ~$680K (~17B VND) | 2026 chỉ +3% YoY (T1–T9) trên tệp co lại. Mục tiêu cao hơn cần Học+Luyện, mà Học+Luyện phụ thuộc HSK |
| TOPIK chạy Habit loop (Daily Mission, Streak, SRS, Error Notebook) từ Q1/2027 không chờ HSK | STRATEGY: "Học+Luyện chỉ rollout TOPIK sau HSK validated" | Đây là **Trục 0**, vốn là P0 cho mọi app từ Q2/2026, không phải Học+Luyện. Cần BO xác nhận cách hiểu này |
| **Gate T (Q3/2027)** cho phép TOPIK pilot "Học" độc lập với HSK | Gate 1a gắn rollout TOPIK với kết quả HSK | Nếu HSK fail, giữ nguyên Gate 1a nghĩa là TOPIK, sản phẩm STAR, không có Depth tới 2028 ⚠️ |
| Không tăng ngân sách TW cho tới khi sửa thanh toán; TH chỉ EPS organic | STRATEGY: TW 22% ngân sách, KR4 TW doanh thu x2 (Q4/2026); TH 7% năm 2027 | TW user −51,7% MoM, payment fail 95,7%; TH chủ yếu là tệp EPS, doanh thu 3,81M/tháng |
| Ưu tiên renewal và giá 12M trước tiers Plus/Max | STRATEGY Gate 2: Pricing tiers live | Renewal là đòn bẩy rẻ nhất, cần dữ liệu thử giá trước khi chia tier |

### G4. Câu hỏi mở cho BO/PO

> **Tóm tắt**
> - 7 câu hỏi cần BO/PO trả lời trước khi chốt kế hoạch 2027: baseline doanh thu 2025, Habit loop và Gate T, nghĩa của "scale aggressively", mô hình giá, thị trường TW/TH/KR, bản chất event `EPS`, và gating Đề thi sau UI v2.

1. **Baseline doanh thu 2025 của TOPIK là bao nhiêu?** `topik-overview` ghi "2025 est 4,5 tỷ" và "5,4B = +30%" (thực ra là +20%); plan ghi +30%, tức 2025 ≈ 4,15B. Nhưng cộng T1–T9/2025 từ các báo cáo marketing đã là 3.779,6M, tức Q4/2025 chỉ ~374M nếu 2025 = 4,15B. STRATEGY 2.2 ghi "$56K (19,7%)", trong khi 19,7% của $920K là ~$181K. Mục tiêu năm 2027 phụ thuộc con số này.
2. **TOPIK có được chạy Habit loop (Trục 0) ngay Q1/2027 mà không chờ HSK không?** Và BO có chấp nhận một Gate T riêng cho TOPIK ở Q3/2027 nếu HSK fail Gate 1a?
3. **"STAR scale aggressively" nghĩa là gì trong 2027:** mở rộng tệp (chấp nhận Me/Re cao hơn để phục hồi user/organic) hay tiếp tục khai thác tệp (CR cao, Me/Re ≤26%)? Hai hướng cần ngân sách UA và KPI khác nhau.
4. **Mô hình giá:** tiếp tục 6M/12M là chủ đạo (renewal là đòn bẩy) hay đẩy vĩnh viễn (tiền ngay, mất renewal)? Có chấp nhận thử giá trong Q1/2027, đúng mùa thi, không?
5. **Thị trường:** TW có còn là "Dominance" khi doanh thu TW chỉ 6,6% (PBI T9) và thanh toán đang lỗi? TH chốt "EPS-only" hay rút? KR: ai chịu trách nhiệm lỗi giải ngân UAC iOS lặp lại?
6. **Event `EPS` là gì** (đổi tên event hệ thống hay event app tự bắn)? Nếu báo cáo Trục 0 và North Star của toàn dòng Migii đang dùng định nghĩa BQ có event này, các con số đã báo lên BO cần được tính lại.
7. **Gating Đề thi sau UI v2 là chủ đích hay lỗi?** Ở T9 có 550 user free nộp Đề Full TOPIK I. Nếu chủ đích (mở đề để tăng engagement), KPI đánh giá phải đổi; nếu là lỗi, cần sửa trước kỳ thi T3/2027.

#### Truy vấn tự chạy

GA4 Data API `product=topik` và BQ `migiitopik.analytics_309406280`, chạy read-only ngày 06/10/2026. Trừ khi ghi khác, "user chủ động" trên BQ = có ≥1 event ngoài `notification_*`, `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start`, `EPS`, `first_open`.

| Mã | Nội dung | Khung / định nghĩa | Kết quả chính |
|---|---|---|---|
| Q-1 | MAU chủ động và phút engagement theo tháng, 01/2025–09/2026 | GA4, `dimensions=year,month`, `eventName*=(user_engagement\|screen_view)` | T9/2025 58.237 → T9/2026 53.520 (−8,1%); tổng MAU T1–T9 556.822 → 529.935 (−4,8%); phút/MAU T9 21,6 → 23,0 |
| Q-2 | DAU/MAU theo tháng 2026 và T9/2025 | GA4, `dimensions=date`, cùng filter; DAU TB tháng / MAU tháng. T9/2025 bỏ 23–25/9 (dữ liệu gần 0) | 2026: 6,51 · 6,68 · 7,07 · 7,23 · 6,78 · 6,47 · 6,48 · 6,50 · **6,86%** (T1→T9). T9/2025 **7,18%** (DAU 4.181) |
| Q-3 | DAU/MAU T9/2026 trên BQ theo 3 định nghĩa; tìm event gây lệch | (a) loại event thụ động như báo cáo; (b) chỉ `user_engagement`/`screen_view`; (c) như (a) + loại `EPS`, `first_open` | (a) 4.673/53.326 = **8,76%**; (b) 4.056/52.296 = 7,76%; (c) 4.060/52.360 = **7,75%**. Event `EPS` có ở ~600 user-ngày/ngày không kèm engagement (15–21/9: 4.253 user-ngày; 940 user Android, 324 iOS), param gồm `previous_os_version`, `previous_app_version` |
| Q-4 | D1/D7/D30 cohort `first_open` 06–31/08 theo level chọn ở onboarding × nền tảng | Level = `choose_level_topik_(I\|II\|EPS)_click` cuối cùng; active đúng ngày N; quét tới 30/09. 19.650 user | Tổng 21,03 / 5,39 / **2,15%**. TOPIK I 24,06 / 5,68 / 2,12; TOPIK II 25,09 / 7,45 / **3,41** (iOS 3,84); EPS 19,71 / 5,50 / 1,79; không chọn 4,30 / 1,83 / 0,93 (3.003 user, 15,3%). Android D30 ~1,82%, iOS ~2,36% (cộng có trọng số) |
| Q-5 | Phân bổ số ngày active/user T9, theo free mới / free cũ / premium | `COUNT(DISTINCT event_date)`; mới = có `first_open` trong T9; premium = `user_premium='true'` | 52.361 user: 1 ngày 57,2% · 2–3 ngày 27,9% · 4–9 ngày 11,8% · ≥10 ngày 3,1%; **≥4 ngày 14,8%**. Free mới 10,4%, free cũ 12,7%, premium 38,9% (5.768 user, DAU/MAU 14,95%) |
| Q-6 | Activation ngày 0 và D1/D7 theo việc hoàn thành | NU `first_open` 06/08–22/09 (32.984). Hoàn thành = `(listen\|read\|write\|speak)_(topik\|eps)*submit_click`, `exam_*submit_click`, `write_AI_grade_click`, `theory_vocab_result_scr_view`, `roadmap_result_scr_view`, `arena_vocab_result*`, hoặc `screen_view` có `firebase_screen` kết thúc bằng `result_scr_view`. Paywall D0 = `premium_payment_scr_view`/`premium_screen_view`/`unlock_scr_view`/`dialog_pre_logic_scr_view` | Hoàn thành D0 **25,5%** (Android 21,5%, iOS 27,9%). D1 30,5% so với 17,7%; D7 8,7% so với 4,7%. Paywall D0 35,6% |
| Q-7 | D1/D7/D30 cohort 06–31/08 theo nguồn cài | `traffic_source` của user; cpc/paid/ASA gộp "paid"; chỉ nhóm ≥200 user | Direct 12.733 user: 22,09 / 5,73 / 2,29%; Google Play organic 3.562: 18,61 / 4,97 / 2,02%; paid 3.210: 19,63 / 4,49 / **1,78%** |
| Q-8 | Hoạt động 30 ngày sau mua của người mua proxy | Người mua = `popup_after_premium` lần đầu trong 06–31/08 (476 user); đếm ngày active ngày 1–30 sau mua | Trung vị **6 ngày**, TB 8,09; 8,2% không quay lại; W1 84,2%; **W4 (ngày 22–30) 51,5%**; 42,2% active ≥8 ngày |
| Q-9 | Tỷ lệ người mua proxy T9 theo quốc gia, nền tảng, level | Quốc gia, nền tảng, level = giá trị phổ biến nhất của user trong T9 | VN 193/24.863 (0,78%) · KR 263/15.870 (1,66%) · TW 44/2.756 (1,60%) · TH 3/779 (0,39%) · ID 0,72% · JP 0,93% · HK 2,18%. iOS 1,22%, Android 0,76%. Level 1: 0,88% · Level 2: **2,42%** · Level 3: 0,35%. TOPIK II = 279/561 người mua (49,7%), 22% MAU |
| Q-10 | Lift tính năng (người mua dùng trước khi mua so với không mua) **trong cùng level** | 06/08–30/09; người mua = `popup_after_premium`; level = giá trị phổ biến nhất; regex tính năng như Phụ lục A | TOPIK II (525 / 18.525): Viết 28,4 so với 17,6% (**1,61x**); Nói 15,6 so với 11,5% (1,36x); TV nâng cao 2,06x; Đề thi 1,83x; Lộ trình 2,61x; Từ vựng 1,30x; Câu sai 1,63x. TOPIK I (504 / 58.683): TV nâng cao 3,66x; Đề thi 2,64x; Lộ trình 2,55x; Câu sai 2,47x; Từ vựng 1,57x |
| Q-11 | Completion Đề Full T9 theo free/premium | `exam_topik(I\|II)_full_start_click` → `_submit_click`, user-level; premium = `user_premium='true'` trên event | TOPIK I: free 550/2.352 (23,4%), premium 161/418 (38,5%). TOPIK II: free 105/1.010 (10,4%), premium 88/484 (**18,2%**) |

**Giới hạn:**
- Q-4, Q-6, Q-7, Q-8 chỉ có một cohort (T8–T9, mùa ôn kỳ 108), chưa kiểm định mùa vụ. BQ chỉ có từ 06/08/2026 nên không so được YoY trên BQ.
- Q-8, Q-9, Q-10 dùng proxy `popup_after_premium`: chỉ bắt luồng mua in-app, thiếu web/chuyển khoản/AFF, và chưa loại trừ được khả năng event fire cho premium tặng hoặc trial. Quốc gia theo geo BQ khác "thị trường" của PBI (nhiều người Việt tại Hàn mua bằng tài khoản store VN).
- Q-10 là tương quan; Lộ trình, TV nâng cao và Đề thi đồng thời là điểm chạm paywall, nên một phần lift mang tính cơ học.
- Q-2: GA4 T9/2025 thiếu dữ liệu 23–25/9, MAU tháng có thể bị đếm thiếu nhẹ (DAU/MAU 7,18% có thể hơi cao).
- Q-3: chưa xác nhận được bản chất event `EPS`; kết luận "bị thổi phồng" dựa trên việc event này không đi kèm `user_engagement` và mang param của event hệ thống.
- Q-5: property `user_premium` dao động theo ngày và có sai số, nên nhóm premium chỉ mang tính tham khảo.
- Doanh thu YoY (+3,0%) và ước doanh thu 2026 (~5,15B) là số tự cộng/ước từ các báo cáo marketing, không phải số PBI chính thức cả năm.

---

## Phụ lục A. Mapping tính năng → event (GA4 Data API, `eventName` full-match regex)

| Tính năng | Regex |
|---|---|
| Từ vựng | `theory_vocab_.*\|vocab_.*\|theory_(custom\|all_custom\|create_custom\|unlearned)_notebook.*` |
| Ngữ pháp | `theory_gram_.*` |
| TV nâng cao | `theory_advance_.*` |
| Nghe | `listen_topik.*` |
| Đọc | `read_topik.*` |
| Viết | `write_.*` |
| Nói | `speak_.*` |
| Đề thi TOPIK | `exam_topik.*\|exam_full_doing_scr_view` (không gồm `exam_scr_view`, `exam_level_click`: tab landing) |
| EPS | `eps_(feature_click\|learn_click\|section_click\|review.*\|spec.*\|practice_start\|interview.*\|registration.*\|physical.*\|work.*\|competency.*\|specialization.*)\|listen_eps.*\|read_eps.*\|exam_eps.*` (không gồm `eps_home_view`, `eps_session_end`, `eps_hidden_feature_suppressed`: tự động) |
| Lộ trình | `roadmap_(started_click\|continue_click\|start_click\|doing_scr_view\|day_scr_view\|practice_.*\|assessment_.*\|exam_.*\|result_scr_view\|submit_click)\|RoadmapEvaluatePrepareScreen` (không gồm `roadmap_1..4_scr_view`: onboarding) |
| Video | `video_.*` |
| Phát âm | `pron_lesson.*` |
| Làm lại câu sai | `redo_wrong.*\|wrong_drill.*` |
| Đấu trường TV | `arena_vocab_(overview\|mission\|mode\|prepare\|level\|start\|xp\|result\|answer\|kimbap\|paywall\|leaderboard\|practice\|no_more\|home_banner_click).*` (không gồm impression banner/icon, popup nhắc) |
| Đấu trường TOPIK | `topik_(arena\|lucky).*` |
| Tra cứu | `search_verb_.*\|home_dictionary_.*\|theory_dictionary_.*` |
| Tài liệu | `document_.*` |

Cặp completion được ghi trong sheet `5_Completion` của file xlsx. BigQuery dùng cùng mapping, viết bằng `REGEXP_CONTAINS` / `STARTS_WITH`.

## Phụ lục B. Phương pháp & cách lấy dữ liệu

**1. Loại user thụ động (áp dụng cho mọi chỉ số)**
- **Event thụ động:** `notification_*` (receive/dismiss/open/foreground/remind_receive), `app_remove`, `app_update`, `os_update`, `app_clear_data`, `app_exception`, `firebase_campaign`, `session_start` (khi không có event khác). Trên BQ loại thêm event tự động `EPS` và `first_open`.
- **GA4 API:** MAU chủ động = `activeUsers` với `dimension_filter = eventName*=(user_engagement|screen_view)`, `dimensions=month`. Tử số của tính năng là event click/screen của tính năng, nên vốn đã là user chủ động.
- **BigQuery:** CTE giữ user có ≥1 event ngoài danh sách thụ động. Kết quả T9: 72.505 thô → 52.360 chủ động (−27,8%), lệch 2,2% so với GA4 (53.520).

**2. Các truy vấn GA4 Data API** (`ga4_run_report`, `product=topik`, `start_date=2026-01-01`, `end_date=2026-09-30`)

| Nhóm chỉ số | dimensions | metrics | dimension_filter |
|---|---|---|---|
| MAU chủ động | `month` | `activeUsers,newUsers,userEngagementDuration,sessions` | `eventName*=(user_engagement\|screen_view)` |
| MAU thô, new users | `month` | `activeUsers,newUsers,eventCount` | – |
| Reach và độ sâu tính năng | `month` | `activeUsers,eventCount` | `eventName*=<regex tính năng>` (Phụ lục A) |
| Completion | `month,eventName` | `activeUsers,eventCount` | `eventName*=(<các event start/submit>)` |
| Phễu premium | `month,eventName` | `activeUsers,eventCount` | `eventName*=(unlock_scr_view\|unlock_upgrade_click\|premium_payment_scr_view\|…\|popup_after_premium)` |
| Nguồn paywall | `month,customEvent:source` | `activeUsers,eventCount` | `eventName==premium_payment_scr_view` / `unlock_scr_view` / `unlock_upgrade_click` |
| Practice adoption | `month` | `activeUsers` | `eventName*=(listen_topik.*\|read_topik.*\|write_.*\|speak_.*)` |
| Sự kiện riêng | `month,eventName` | `activeUsers,eventCount` | `eventName*=(topik10[5-8]_.*\|click_explain_of_kind\|view_full_explain_of_kind\|online_trial_exam_(scr_view\|start_click))` |

**3. Truy vấn BigQuery** (`ga4_bq_query`, `product=topik`, `_TABLE_SUFFIX BETWEEN '20260806' AND '20260930'`)
- **Retention theo tính năng:** `first_f` = MIN(ngày) user dùng tính năng (≤23/09). Join với bảng ngày active (đã loại user thụ động). D1 = active đúng ngày d0+1; W1 = active ít nhất một ngày trong d0+1…d0+7.
- **Người mua:** buyer = user có `popup_after_premium` (lấy MIN timestamp). Tính năng "dùng trước khi mua" = event của tính năng có `event_timestamp` < thời điểm mua. Lift = %buyer / %non-buyer.
- **Phân khúc (T9):** premium = `user_premium='true'` ở bất kỳ event nào. Level = `APPROX_TOP_COUNT` của param `level` (int 1/2/3, chuẩn hóa `topikI/topikII/eps`).

**4. Đơn hàng:** sheet TOPIK được unpivot từ `goi_mua_i / order_id_i / thoi_gian_tao_i`, dedupe theo `order_id`, lọc 01/01–30/09/2026, rồi nhóm SKU:
- `eps` → EPS
- `prediction` → Đề dự đoán
- `mia|ai_|grammar_ana` → MIA/AI
- `video` → Video
- còn lại → Premium TOPIK

Script tổng hợp và tạo xlsx do Claude chạy cục bộ. Toàn bộ số raw được chép nguyên từ kết quả query.

**5. Caveat**
- GA4 Data API không cho union ở mức user giữa các nhóm event khác nhau. Mỗi reach tính năng là union của các event khớp regex của tính năng đó.
- GA4 và BQ lệch nhẹ ở event `*_scr_view`, vì một số screen chỉ được log thành `screen_view` + `firebase_screen` trong BQ. Ví dụ practice adoption T9 là 35,6% (GA4) so với 32,5% (BQ).
- Retention và lift là **tương quan**, không phải nhân quả.
- `popup_after_premium` chỉ bắt luồng mua in-app (~60% đơn VN), không gồm web/AFF/chuyển khoản.
- Tháng 8 trên BQ chỉ có từ 06/08.

## Related
- [[2026-09-05-topik-feature-effectiveness-3week]] · [[2026-09-16-topik-feature-by-level]] · [[2026-09-24-topik-feature-comparison-w38-w39]]
- [[2026-09-18-topik-event-tracking-inventory]] · [[2026-09-22-topik-q4-planning-data-brief]]
- [[2026-09-24-topik-module-tu-vung-phase2-evaluation]] · [[2026-09-30-topik-su-kien-tho-ngoc-evaluation]] · [[2026-10-06-topik-upsell-renewal]]
- [[STRATEGY_4M_2026-2028]] · [[2026-product-plan-topik-may-dec]] · [[product-roadmap-topik]]
