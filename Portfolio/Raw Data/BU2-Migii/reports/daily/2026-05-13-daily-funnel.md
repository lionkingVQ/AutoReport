# Migii JLPT — Báo cáo Daily Funnel — 2026-05-13

**Ngày tạo:** 2026-05-14 08:03 | **Data ngày:** 2026-05-13 | **Nguồn:** GA4 BigQuery (`events_intraday_20260513`) | **Platforms:** iOS + Android
**Baseline so sánh:** Avg 7 ngày (2026-05-05 → 2026-05-11) + Ngày trước D-1 (2026-05-12)

> **Lưu ý:** Daily table `events_20260513` chưa export, báo cáo dùng `events_intraday_20260513`. Số liệu có thể lệch nhẹ so với daily final.
> **Flag trong section 1-4** dựa trên so sánh vs avg 7d (baseline ổn định). Section 5 chia 2 phần: 5a vs avg 7d, 5b vs D-1.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|--------------|--------------|-------------|--------------|-------------|--------------|--------------|-----------|
| **Tổng** | 11.917 🟢 | 3.785 🔴 | 31,8% 🔴 | 12,8% 🟡 | 572 🟡 | 27,1% 🟡 | 4,8% 🟢 | 379 🟡 | 244,5% 🟢 |
| JP | 6.112 🟢 | 1.993 🔴 | 32,6% 🔴 | 12,1% 🟡 | 316 🟡 | 31,6% 🟡 | 5,2% 🟢 | 203 🟡 | 203,0% 🟢 |
| KR | 341 🟢 | 94 🔴 | 27,6% 🔴 | 14,9% 🟡 | 15 🟢 | 20,0% 🟡 | 4,4% 🟢 | 8 🟢 | 266,7% 🟡 |
| VN | 1.083 🟢 | 330 🔴 | 30,5% 🔴 | 13,3% 🟢 | 49 🔴 | 12,2% 🔴 | 4,5% 🟡 | 33 🔴 | 550,0% 🔴 |
| TW | 1.084 🟢 | 329 🔴 | 30,4% 🔴 | 10,6% 🟡 | 43 🟢 | 41,9% 🔴 | 4,0% 🟢 | 24 🟢 | 133,3% 🔴 |
| ID | 3.305 🟢 | 1.040 🔴 | 31,5% 🔴 | 14,3% 🟡 | 150 🟢 | 18,7% 🟡 | 4,5% 🟢 | 112 🔴 | 400,0% 🟢 |

**Event definitions:**
| Cột báo cáo | Event GA4 | Cách đếm |
|---|---|---|
| DAU | `session_start` | COUNT(DISTINCT user_pseudo_id) |
| Paywall View | `premium_scr_view` | COUNT(DISTINCT user_pseudo_id) |
| Paywall Click | `premium_package_click` | COUNT(DISTINCT user_pseudo_id) |
| Payment View | `premium_payment_scr_view` | COUNT(DISTINCT user_pseudo_id) |
| Payment Click | `premium_payment_click` HOẶC `premium_payment_store_click` HOẶC `premium_payment_bank_click` | COUNT(DISTINCT user_pseudo_id) — bất kỳ 1 trong 3 event |
| Payment Fail | `dialog_payment_fail_scr_view` | COUNT(DISTINCT user_pseudo_id) |

**Công thức tính rate:**
- **Paywall Rate** = Paywall View / DAU = `premium_scr_view` users / `session_start` users
- **Paywall CTR** = Paywall Click / Paywall View = `premium_package_click` users / `premium_scr_view` users
- **Payment Rate** = Payment View / DAU = `premium_payment_scr_view` users / `session_start` users
- **Payment CTR** = Payment Click / Payment View = (`premium_payment_click` ∪ `premium_payment_store_click` ∪ `premium_payment_bank_click`) users / `premium_payment_scr_view` users
- **Fail Rate** = Payment Fail / Payment Click = `dialog_payment_fail_scr_view` users / Payment Click users

---

## 2. Luyện tập — Adoption & Completion

| Thị trường | Tính năng | View | Start | Submit | Adoption | Completion |
|------------|-----------|------|-------|--------|----------|------------|
| **Tổng** | Từ vựng | 2.641 | 2.006 | 1.298 | 76,0% 🟢 | 64,7% 🟢 |
| | Ngữ pháp | 1.339 | 926 | 552 | 69,2% 🟢 | 59,6% 🟢 |
| | Nghe | 598 | 213 | 134 | 35,6% 🟢 | 62,9% 🟢 |
| | Đọc | 654 | 224 | 74 | 34,3% 🟢 | 33,0% 🟢 |
| JP | Từ vựng | 1.481 | 1.199 | 827 | 81,0% 🟢 | 69,0% 🟢 |
| | Ngữ pháp | 766 | 552 | 329 | 72,1% 🟢 | 59,6% 🟢 |
| | Nghe | 331 | 102 | 71 | 30,8% 🟢 | 69,6% 🟢 |
| | Đọc | 350 | 102 | 48 | 29,1% 🟢 | 47,1% 🟢 |
| KR | Từ vựng | 86 | 72 | 47 | 83,7% 🟢 | 65,3% 🟢 |
| | Ngữ pháp | 45 | 30 | 19 | 66,7% 🟢 | 63,3% 🟢 |
| | Nghe | 23 | 7 | 7 | 30,4% 🟢 | 100,0% 🔴 |
| | Đọc | 22 | 6 | 2 | 27,3% 🟢 | 33,3% 🟡 |
| VN | Từ vựng | 231 | 167 | 78 | 72,3% 🟢 | 46,7% 🟢 |
| | Ngữ pháp | 92 | 57 | 27 | 62,0% 🟢 | 47,4% 🟢 |
| | Nghe | 58 | 20 | 13 | 34,5% 🟢 | 65,0% 🟢 |
| | Đọc | 42 | 7 | 5 | 16,7% 🟡 | 71,4% 🟢 |
| TW | Từ vựng | 266 | 211 | 168 | 79,3% 🟢 | 79,6% 🟢 |
| | Ngữ pháp | 178 | 155 | 116 | 87,1% 🟢 | 74,8% 🟢 |
| | Nghe | 66 | 25 | 18 | 37,9% 🟢 | 72,0% 🟢 |
| | Đọc | 53 | 19 | 9 | 35,8% 🟡 | 47,4% 🟡 |
| ID | Từ vựng | 580 | 359 | 179 | 61,9% 🟢 | 49,9% 🟢 |
| | Ngữ pháp | 260 | 133 | 61 | 51,2% 🟢 | 45,9% 🟢 |
| | Nghe | 120 | 59 | 25 | 49,2% 🟢 | 42,4% 🟢 |
| | Đọc | 187 | 90 | 10 | 48,1% 🟢 | 11,1% 🟢 |

**Event definitions:**
| Tính năng | View (event) | Start (event) | Submit (event) |
|---|---|---|---|
| Từ vựng | `vocab_scr_view` | `vocab_kind_start_click` | `vocab_kind_submit_click` |
| Ngữ pháp | `grammar_scr_view` | `grammar_kind_start_click` | `grammar_kind_submit_click` |
| Nghe | `listen_scr_view` | `listen_kind_start_click` | `listen_kind_submit_click` |
| Đọc | `read_scr_view` | `read_kind_start_click` | `read_kind_submit_click` |

**Công thức:** Adoption = Start / View (ví dụ: `vocab_kind_start_click` users / `vocab_scr_view` users). Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 3. Phòng thi — Adoption & Completion

| Thị trường | Loại | Start | Submit | Adoption (vs DAU) | Completion |
|------------|------|-------|--------|-------------------|------------|
| **Tổng** | Full Test | 1.620 | 679 | 13,6% 🟢 | 41,9% 🟢 |
| | Mini Test | 165 | 77 | 1,4% 🟢 | 46,7% 🟢 |
| | Skill Test | 226 | 152 | 1,9% 🟢 | 67,3% 🟢 |
| JP | Full Test | 874 | 399 | 14,3% 🟢 | 45,7% 🟢 |
| | Mini Test | 92 | 45 | 1,5% 🟢 | 48,9% 🟢 |
| | Skill Test | 120 | 81 | 2,0% 🟢 | 67,5% 🟢 |
| KR | Full Test | 40 | 17 | 11,7% 🟢 | 42,5% 🟢 |
| | Mini Test | 7 | 3 | 2,1% 🟢 | 42,9% 🟢 |
| | Skill Test | 5 | 5 | 1,5% 🔴 | 100,0% 🔴 |
| VN | Full Test | 120 | 53 | 11,1% 🟡 | 44,2% 🟢 |
| | Mini Test | 9 | 4 | 0,8% 🟡 | 44,4% 🟢 |
| | Skill Test | 11 | 9 | 1,0% 🟢 | 81,8% 🟡 |
| TW | Full Test | 105 | 33 | 9,7% 🟢 | 31,4% 🟡 |
| | Mini Test | 16 | 5 | 1,5% 🔴 | 31,3% 🟡 |
| | Skill Test | 23 | 18 | 2,1% 🟡 | 78,3% 🟢 |
| ID | Full Test | 481 | 177 | 14,6% 🟢 | 36,8% 🟢 |
| | Mini Test | 41 | 20 | 1,2% 🟡 | 48,8% 🟢 |
| | Skill Test | 67 | 39 | 2,0% 🟢 | 58,2% 🟢 |

**Event definitions:**
| Loại thi | Start (event) | Submit (event) |
|---|---|---|
| Full Test | `trial_exam_jlpt_full_test_click` | `trial_exam_jlpt_full_test_submit_click` |
| Mini Test | `trial_exam_jlpt_mini_test_click` | `trial_exam_jlpt_mini_test_submit_click` |
| Skill Test | `trial_exam_jlpt_skill_test_click` | `trial_exam_jlpt_skill_test_submit_click` |

**Công thức:** Adoption = Start / DAU. Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 4. Lộ trình & Hồ sơ học tập

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Complete | Roadmap Completion | LP View | LP Rate | Placement Start | Placement Complete | Finish Rate |
|------------|---------------|-----------------|------------------|--------------------|---------|---------|-----------------|--------------------|-------------|
| **Tổng** | 763 🟢 | 371 🟢 | 216 🟢 | 19,0% 🟢 | 694 🟢 | 5,8% 🟢 | 182 🟢 | 55 🟢 | 30,2% 🟢 |
| JP | 320 🟢 | 103 🟢 | 103 🟢 | 24,3% 🟢 | 401 🟢 | 6,6% 🟢 | 104 🟡 | 28 🟢 | 26,9% 🟡 |
| KR | 34 🟡 | 20 🟢 | 16 🔴 | 29,6% 🟡 | 17 🟢 | 5,0% 🟢 | 5 🔴 | 3 🟡 | 60,0% 🟡 |
| VN | 96 🟢 | 57 🟡 | 26 🟢 | 17,0% 🟢 | 77 🟢 | 7,1% 🟢 | 15 🟢 | 10 🔴 | 66,7% 🔴 |
| TW | 150 🟢 | 48 🟢 | 34 🟡 | 17,2% 🟡 | 79 🟡 | 7,3% 🟡 | 16 🔴 | 4 🔴 | 25,0% 🔴 |
| ID | 163 🟢 | 143 🟢 | 38 🟢 | 12,4% 🟢 | 120 🟢 | 3,6% 🟢 | 42 🟢 | 10 🟢 | 23,8% 🟢 |

**Event definitions:**
| Cột báo cáo | Event GA4 | Ghi chú |
|---|---|---|
| Roadmap Basic | `basic_roadmap_click` | User chọn lộ trình Cơ bản |
| Roadmap Express | `express_roadmap_click` | User chọn lộ trình Nhanh |
| Roadmap Complete | `roadmap_finish_scr_view` | User hoàn thành thiết lập lộ trình |
| LP View | `learningprofilevc` (iOS) HOẶC `profile_set_goal_view` (Android) | Khác funnel depth giữa 2 platform |
| Placement Start | `start_placement_test_click` HOẶC `btnStartPlacementTest` | User bắt đầu bài test đánh giá trình độ |
| Placement Complete | `profile_test_prob_view_scr` | User hoàn thành bài test đánh giá |

**Công thức:**
- **LP Rate** = LP View / DAU
- **Finish Rate** = Placement Complete / Placement Start
- **Roadmap Completion** = Roadmap Complete / (Roadmap Basic + Roadmap Express)

---

## 5a. Cảnh báo bất thường vs avg 7 ngày (2026-05-05 → 2026-05-11)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| VN | Fail Rate (Payment) | 550,0% | 262,5% | +109,5% | 🔴 |
| JP | Paywall View | 1.993 | 986 | +102,1% | 🔴 |
| TW | Payment Click | 18 | 9 | +100,0% | 🔴 |
| VN | Placement Complete | 10 | 5 | +100,0% | 🔴 |
| VN | Finish Rate | 66,7% | 35,7% | +86,7% | 🔴 |
| ALL | Paywall View | 3.785 | 2.057 | +84,0% | 🔴 |
| JP | Paywall Rate | 32,6% | 18,3% | +77,8% | 🔴 |
| TW | Payment CTR | 41,9% | 23,7% | +76,8% | 🔴 |
| ID | Paywall View | 1.040 | 597 | +74,2% | 🔴 |
| VN | Paywall View | 330 | 193 | +71,0% | 🔴 |
| ALL | Paywall Rate | 31,8% | 19,0% | +67,4% | 🔴 |
| ID | Paywall Rate | 31,5% | 18,7% | +68,1% | 🔴 |
| KR | Skill Test Completion | 100,0% | 60,0% | +66,7% | 🔴 |
| KR | Listen Completion | 100,0% | 62,5% | +60,0% | 🔴 |
| JP | Payment Click | 100 | 63 | +58,7% | 🔴 |
| VN | Payment Fail | 33 | 21 | +57,1% | 🔴 |
| ID | Payment Click | 28 | 18 | +55,6% | 🔴 |
| ALL | Payment Click | 155 | 102 | +52,0% | 🔴 |
| TW | Paywall View | 329 | 217 | +51,6% | 🔴 |
| TW | Mini Test Adoption | 1,5% | 1,0% | +49,8% | 🔴 |
| KR | Paywall View | 94 | 63 | +49,2% | 🔴 |
| VN | Paywall Rate | 30,5% | 20,4% | +49,0% | 🔴 |
| ID | Payment Fail | 112 | 77 | +45,5% | 🔴 |
| KR | Roadmap Complete | 16 | 11 | +45,5% | 🔴 |
| KR | Skill Test Adoption | 1,5% | 3,1% | -52,0% | 🔴 |
| TW | Placement Complete | 4 | 15 | -73,3% | 🔴 |
| TW | Finish Rate | 25,0% | 51,7% | -51,7% | 🔴 |
| TW | Placement Start | 16 | 29 | -44,8% | 🔴 |
| KR | Placement Start | 5 | 9 | -44,4% | 🔴 |
| KR | Paywall Rate | 27,6% | 19,3% | +43,1% | 🔴 |
| TW | Paywall Rate | 30,4% | 21,4% | +42,0% | 🔴 |
| TW | Fail Rate (Payment) | 133,3% | 233,3% | -42,9% | 🔴 |
| VN | Payment View | 49 | 35 | +40,0% | 🔴 |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| ALL | Payment Fail | 379 | 273 | +38,8% | 🟡 |
| TW | Payment CTR Δ ngược dấu | — | — | (xem 🔴 trên) | — |
| ID | Payment CTR | 18,7% | 13,7% | +35,7% | 🟡 |
| JP | Payment Click Δ | (xem 🔴 trên) | — | — | — |
| KR | Finish Rate | 60,0% | 44,4% | +35,0% | 🟡 |
| JP | Paywall CTR | 12,1% | 18,7% | -35,0% | 🟡 |
| TW | Adoption Skill Test | 2,1% | 1,6% | +34,6% | 🟡 |
| VN | Mini Test Adoption | 0,8% | 0,6% | +30,8% | 🟡 |
| TW | Đọc Adoption | 35,8% | 27,5% | +30,5% | 🟡 |
| ID | Paywall CTR | 14,3% | 20,6% | -30,5% | 🟡 |
| TW | Roadmap Completion | 17,2% | 24,5% | -29,7% | 🟡 |
| TW | LP Rate | 7,3% | 10,2% | -28,9% | 🟡 |
| KR | Paywall CTR | 14,9% | 20,6% | -27,9% | 🟡 |
| TW | Đọc Completion | 47,4% | 64,3% | -26,3% | 🟡 |
| TW | Mini Test Completion | 31,3% | 40,0% | -21,9% | 🟡 |
| TW | LP View | 79 | 104 | -24,0% | 🟡 |
| VN | Roadmap Express | 57 | 45 | +26,7% | 🟡 |
| JP | Placement Start | 104 | 83 | +25,3% | 🟡 |
| ID | Mini Test Adoption | 1,2% | 1,7% | -25,4% | 🟡 |
| TW | Full Test Completion | 31,4% | 41,9% | -25,0% | 🟡 |
| KR | Roadmap Basic | 34 | 28 | +21,4% | 🟡 |
| VN | Full Test Adoption | 11,1% | 8,9% | +24,5% | 🟡 |
| VN | Đọc Adoption | 16,7% | 25,6% | -34,9% | 🟡 |
| KR | Placement Complete | 3 | 4 | -25,0% | 🟡 |
| ALL | Payment CTR | 27,1% | 22,2% | +22,3% | 🟡 |
| VN | Skill Test Completion | 81,8% | 66,7% | +22,7% | 🟡 |
| JP | Finish Rate | 26,9% | 36,1% | -25,5% | 🟡 |
| KR | Fail Rate (Payment) | 266,7% | 200,0% | +33,3% | 🟡 |

---

## 5b. So sánh ngày trước (DoD vs 2026-05-12)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| KR | Fail Rate (Payment) | 266,7% | 50,0% | +433,3% | 🔴 |
| KR | Payment Fail | 8 | 2 | +300,0% | 🔴 |
| VN | Fail Rate (Payment) | 550,0% | 285,7% | +92,5% | 🔴 |
| TW | Payment CTR | 41,9% | 21,7% | +93,1% | 🔴 (tích cực) |
| VN | Paywall CTR | 13,3% | 9,3% | +43,6% | 🔴 (tích cực) |
| VN | Payment Fail | 33 | 20 | +65,0% | 🔴 |
| TW | Fail Rate (Payment) | 133,3% | 350,0% | -61,9% | 🔴 (tích cực) |
| TW | Placement Complete | 4 | 12 | -66,7% | 🔴 |
| KR | Placement Start | 5 | 11 | -54,5% | 🔴 |
| VN | Placement Complete | 10 | 5 | +100,0% | 🔴 (tích cực) |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| KR | Paywall CTR | 14,9% | 11,0% | +35,2% | 🟡 (tích cực) |
| KR | Payment CTR | 20,0% | 30,8% | -35,0% | 🟡 |
| KR | Payment Rate | 4,4% | 3,4% | +31,3% | 🟡 (tích cực) |
| KR | Paywall View | 94 | 118 | -20,3% | 🟡 |
| VN | Payment View | 49 | 38 | +28,9% | 🟡 (tích cực) |
| VN | Payment Rate | 4,5% | 3,7% | +21,6% | 🟡 (tích cực) |
| VN | Payment CTR | 12,2% | 18,4% | -33,4% | 🟡 |
| VN | Roadmap Express | 57 | 45 | +26,7% | 🟡 (tích cực) |
| VN | Placement Start | 15 | 20 | -25,0% | 🟡 |
| TW | Payment Fail | 24 | 35 | -31,4% | 🟡 (tích cực) |
| TW | Skill Test Start | 23 | 35 | -34,3% | 🟡 |
| TW | Skill Test Submit | 18 | 24 | -25,0% | 🟡 |
| TW | Placement Start | 16 | 21 | -23,8% | 🟡 |
| ALL | Read Submit | 74 | 104 | -28,8% | 🟡 |
| JP | Read Submit | 48 | 66 | -27,3% | 🟡 |
| ID | Roadmap Express | 143 | 120 | +19,2% | 🟡 (tích cực, sát ngưỡng) |
| ID | Mini Test Start | 41 | 56 | -26,8% | 🟡 |

### Pattern DoD nổi bật

- **DAU ALL ổn định** (-1,0% DoD) — số DAU hôm qua không biến động vs hôm trước.
- **Paywall traffic giảm nhẹ DoD** (-8,2% Paywall View ALL) — nhưng vẫn cao đáng kể vs avg 7d (+84%). → Paywall trigger thay đổi đã xảy ra TRƯỚC D-1 (ít nhất từ 2026-05-12), không phải mới.
- **Payment funnel cải thiện DoD** ở hầu hết thị trường — Payment View +8,7% ALL, Payment CTR cải thiện đáng kể ở TW (+93%) và KR.
- **KR data nhiễu** vì sample size nhỏ (DAU ~340) — các Δ% lớn không đáng tin một mình, cần xem cùng absolute value.
- **TW Placement funnel xấu đi cả 2 chiều** (vs D-1 và vs 7d) → consistent signal, không phải outlier.

---

### Insight nhanh

**Pattern lớn nhất hôm qua:** Paywall View tăng đột biến trên TẤT CẢ thị trường (+49% đến +102% vs 7d), kéo Paywall Rate tăng tương ứng. Tuy nhiên Paywall CTR (click vào package) GIẢM ở hầu hết market → suggest có thay đổi trigger paywall (impression nhiều hơn nhưng conversion giảm). **DoD cho thấy paywall spike đã có từ D-1 trở về trước**, không phải mới xảy ra hôm qua.

**Payment Fail spike nghiêm trọng:**
- VN: +109% Fail Rate (550% vs 263%) — payment retry loop đáng lo
- ID: +45% Payment Fail tuyệt đối
- ALL: +39% Payment Fail tuyệt đối → cần check payment gateway

**TW có vấn đề nghiêm trọng ở Learning Profile funnel:**
- Placement Start -45%, Placement Complete -73%, Finish Rate -52%
- LP View -24%, LP Rate -29%
- Đề xuất: PM TW kiểm tra LP entry point và placement flow

**Tin tốt:**
- TW Payment Click +100% và Payment CTR +77% → conversion paywall→payment cải thiện rõ
- VN Placement Complete +100% và Finish Rate +87%
- Practice/Test funnels cơ bản giữ ổn định (>20% deviation chủ yếu ở thị trường nhỏ như KR — sample size effect)

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc