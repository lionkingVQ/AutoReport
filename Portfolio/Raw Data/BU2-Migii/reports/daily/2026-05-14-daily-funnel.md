# Migii JLPT — Báo cáo Daily Funnel — 2026-05-14

**Ngày tạo:** 2026-05-15 08:03 | **Data ngày:** 2026-05-14 | **Nguồn:** GA4 BigQuery | **Platforms:** iOS + Android
**Baseline so sánh:** Avg 7 ngày (2026-05-06 → 2026-05-12) + Ngày trước D-1 (2026-05-13)

> Flag trong section 1-4 dựa trên so sánh vs avg 7d. Section 5 chia 2 phần: 5a vs avg 7d, 5b vs D-1.
>
> **Lưu ý chất lượng dữ liệu:** Bảng `events_20260514` chưa được BQ finalize, báo cáo dùng `events_intraday_20260514`. Bảng D-1 (2026-05-13) cũng chỉ có intraday. DAU và các feature luyện tập gần như đồng nhất với baseline 7d (khác biệt <10%), cho thấy intraday đã capture phần lớn dữ liệu trong ngày. Tuy nhiên các event paywall (`premium_scr_view`) giảm bất thường ở cả 5 thị trường — xem Section 5 và Insight nhanh.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-----------|
| **Tổng** | 11.401 🟢 | 1.435 🟡 | 12,6% 🟡 | 23,3% 🟡 | 428 🟢 | 22,0% 🟢 | 3,8% 🟢 | 237 🟢 | 252,1% 🟢 |
| JP | 5.787 🟢 | 618 🔴 | 10,7% 🔴 | 25,1% 🔴 | 222 🟢 | 25,7% 🟢 | 3,8% 🟢 | 117 🟢 | 205,3% 🟢 |
| KR | 317 🟢 | 40 🟡 | 12,6% 🟡 | 20,0% 🟢 | 11 🟡 | 36,4% 🟡 | 3,5% 🟢 | 6 🟢 | 150,0% 🟢 |
| VN | 1.013 🟢 | 134 🟡 | 13,2% 🟡 | 27,6% 🔴 | 43 🟡 | 20,9% 🟢 | 4,2% 🟢 | 20 🟡 | 222,2% 🟡 |
| TW | 996 🟢 | 130 🟡 | 13,1% 🟡 | 11,5% 🟡 | 27 🟡 | 33,3% 🟡 | 2,7% 🟡 | 12 🔴 | 133,3% 🔴 |
| ID | 3.290 🟢 | 513 🟢 | 15,6% 🟢 | 23,4% 🟢 | 125 🟢 | 12,0% 🟢 | 3,8% 🟢 | 82 🟢 | 546,7% 🟡 |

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
| **Tổng** | Từ vựng | 2.825 | 2.158 | 1.355 | 76,4% 🟢 | 62,8% 🟢 |
| | Ngữ pháp | 1.365 | 921 | 531 | 67,5% 🟢 | 57,7% 🟢 |
| | Nghe | 681 | 229 | 133 | 33,6% 🟢 | 58,1% 🟢 |
| | Đọc | 730 | 226 | 92 | 31,0% 🟢 | 40,7% 🟢 |
| JP | Từ vựng | 1.584 | 1.281 | 877 | 80,9% 🟢 | 68,5% 🟢 |
| | Ngữ pháp | 764 | 542 | 308 | 70,9% 🟢 | 56,8% 🟢 |
| | Nghe | 346 | 93 | 67 | 26,9% 🟢 | 72,0% 🟢 |
| | Đọc | 399 | 103 | 60 | 25,8% 🟢 | 58,3% 🟢 |
| KR | Từ vựng | 99 | 75 | 44 | 75,8% 🟢 | 58,7% 🟢 |
| | Ngữ pháp | 45 | 27 | 15 | 60,0% 🟢 | 55,6% 🟢 |
| | Nghe | 23 | 9 | 5 | 39,1% 🟡 | 55,6% 🟡 |
| | Đọc | 23 | 5 | 3 | 21,7% 🟢 | 60,0% 🟢 |
| VN | Từ vựng | 212 | 153 | 85 | 72,2% 🟢 | 55,6% 🟢 |
| | Ngữ pháp | 113 | 75 | 38 | 66,4% 🟢 | 50,7% 🟢 |
| | Nghe | 70 | 18 | 15 | 25,7% 🟢 | 83,3% 🟡 |
| | Đọc | 43 | 8 | 5 | 18,6% 🟡 | 62,5% 🟢 |
| TW | Từ vựng | 264 | 209 | 151 | 79,2% 🟢 | 72,2% 🟢 |
| | Ngữ pháp | 187 | 148 | 117 | 79,1% 🟢 | 79,1% 🟢 |
| | Nghe | 67 | 30 | 23 | 44,8% 🟢 | 76,7% 🟢 |
| | Đọc | 62 | 14 | 11 | 22,6% 🟡 | 78,6% 🟡 |
| ID | Từ vựng | 666 | 440 | 198 | 66,1% 🟢 | 45,0% 🟢 |
| | Ngữ pháp | 257 | 130 | 53 | 50,6% 🟢 | 40,8% 🟢 |
| | Nghe | 175 | 79 | 23 | 45,1% 🟢 | 29,1% 🟡 |
| | Đọc | 203 | 96 | 13 | 47,3% 🟢 | 13,5% 🟢 |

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
| **Tổng** | Full Test | 1.616 | 731 | 14,2% 🟢 | 45,2% 🟢 |
| | Mini Test | 177 | 95 | 1,6% 🟢 | 53,7% 🟢 |
| | Skill Test | 218 | 141 | 1,9% 🟢 | 64,7% 🟢 |
| JP | Full Test | 854 | 390 | 14,8% 🟢 | 45,7% 🟢 |
| | Mini Test | 83 | 41 | 1,4% 🟢 | 49,4% 🟢 |
| | Skill Test | 95 | 62 | 1,6% 🟢 | 65,3% 🟢 |
| KR | Full Test | 29 | 16 | 9,1% 🟡 | 55,2% 🟢 |
| | Mini Test | 6 | 3 | 1,9% 🟢 | 50,0% 🟢 |
| | Skill Test | 5 | 3 | 1,6% 🔴 | 60,0% 🟢 |
| VN | Full Test | 96 | 46 | 9,5% 🟢 | 47,9% 🟢 |
| | Mini Test | 10 | 5 | 1,0% 🔴 | 50,0% 🟡 |
| | Skill Test | 11 | 8 | 1,1% 🟡 | 72,7% 🟢 |
| TW | Full Test | 101 | 43 | 10,1% 🟢 | 42,6% 🟢 |
| | Mini Test | 13 | 9 | 1,3% 🟢 | 69,2% 🔴 |
| | Skill Test | 22 | 16 | 2,2% 🟢 | 72,7% 🟢 |
| ID | Full Test | 537 | 236 | 16,3% 🟢 | 43,9% 🟢 |
| | Mini Test | 65 | 37 | 2,0% 🟢 | 56,9% 🟡 |
| | Skill Test | 85 | 52 | 2,6% 🟡 | 61,2% 🟢 |

**Event definitions:**
| Loại thi | Start (event) | Submit (event) |
|---|---|---|
| Full Test | `trial_exam_jlpt_full_test_click` | `trial_exam_jlpt_full_test_submit_click` |
| Mini Test | `trial_exam_jlpt_mini_test_click` | `trial_exam_jlpt_mini_test_submit_click` |
| Skill Test | `trial_exam_jlpt_skill_test_click` | `trial_exam_jlpt_skill_test_submit_click` |

**Công thức:** Adoption = Start / DAU. Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 4. Lộ trình & Hồ sơ học tập

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Complete | LP View | LP Rate | Placement Start | Placement Complete | Finish Rate |
|------------|--------------|----------------|-----------------|---------|---------|----------------|-------------------|-------------|
| **Tổng** | 706 🟢 | 349 🟢 | 226 🟢 | 730 🟢 | 6,4% 🟢 | 175 🟢 | 67 🟢 | 38,3% 🟢 |
| JP | 285 🟢 | 106 🟢 | 95 🟢 | 409 🟢 | 7,1% 🟢 | 78 🟢 | 24 🟢 | 30,8% 🟢 |
| KR | 27 🟢 | 14 🟡 | 11 🟢 | 15 🟢 | 4,7% 🟢 | 6 🟡 | 2 🟡 | 33,3% 🟢 |
| VN | 88 🟢 | 55 🟡 | 31 🔴 | 81 🟢 | 8,0% 🟢 | 18 🟢 | 9 🔴 | 50,0% 🟡 |
| TW | 146 🟢 | 37 🟢 | 44 🟢 | 99 🟢 | 9,9% 🟢 | 28 🟢 | 17 🟡 | 60,7% 🟡 |
| ID | 160 🟢 | 137 🟢 | 45 🟡 | 126 🟢 | 3,8% 🟢 | 45 🟢 | 15 🔴 | 33,3% 🟡 |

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

## 5a. Cảnh báo bất thường vs avg 7 ngày (2026-05-06 → 2026-05-12)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| JP | Paywall Rate | 10,7% | 19,0% | -43,7% | 🔴 |
| JP | Paywall CTR | 25,1% | 17,8% | +41,0% (tích cực) | 🔴 |
| JP | Paywall View | 618 | 1.045 | -40,9% | 🔴 |
| KR | Skill Test Adoption (vs DAU) | 1,6% | 2,7% | -40,7% | 🔴 |

### 🟡 Cảnh báo (20-40% deviation)

**Paywall/Payment (cross-market drop):**
| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| TW | Paywall View | 130 | 216 | -39,8% | 🟡 |
| TW | Paywall Rate | 13,1% | 21,2% | -38,2% | 🟡 |
| TW | Payment CTR | 33,3% | 24,3% | +37,0% (tích cực) | 🟡 |
| KR | Paywall View | 40 | 62 | -35,5% | 🟡 |
| ALL | Paywall Rate | 12,6% | 19,4% | -35,1% | 🟡 |
| VN | Paywall Rate | 13,2% | 20,3% | -35,0% | 🟡 |
| ALL | Paywall View | 1.435 | 2.122 | -32,4% | 🟡 |
| KR | Paywall Rate | 12,6% | 18,8% | -33,0% | 🟡 |
| ALL | Paywall CTR | 23,3% | 17,9% | +30,2% (tích cực) | 🟡 |
| VN | Paywall View | 134 | 191 | -29,8% | 🟡 |
| ID | Fail Rate | 546,7% | 427,8% | +27,8% | 🟡 |
| KR | Payment CTR | 36,4% | 28,6% | +27,3% (tích cực) | 🟡 |
| TW | Payment View | 27 | 37 | -27,0% | 🟡 |
| TW | Payment Rate | 2,7% | 3,6% | -25,0% | 🟡 |
| VN | Fail Rate | 222,2% | 285,7% | -22,2% (tích cực) | 🟡 |
| KR | Payment View | 11 | 14 | -21,4% | 🟡 |
| TW | Paywall CTR | 11,5% | 14,4% | -20,1% | 🟡 |
| VN | Payment View | 43 | 33 | +30,3% (tích cực) | 🟡 |

**Phòng thi & Lộ trình:**
| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| VN | Mini Test Adoption (vs DAU) | 1,0% | 0,6% | +66,7% (tích cực, sample nhỏ) | 🔴 |
| VN | Roadmap Complete (count) | 31 | 22 | +40,9% (tích cực) | 🔴 |
| TW | Mini Test Completion | 69,2% | 45,5% | +52,1% (tích cực) | 🔴 |
| VN | Placement Complete (count) | 9 | 6 | +50,0% (tích cực) | 🔴 |
| ID | Placement Complete (count) | 15 | 10 | +50,0% (tích cực) | 🔴 |
| VN | Skill Test Adoption (vs DAU) | 1,1% | 0,8% | +37,5% (tích cực) | 🟡 |
| ID | Mini Test Completion | 56,9% | 43,4% | +31,1% (tích cực) | 🟡 |
| ID | Finish Rate | 33,3% | 25,6% | +30,1% (tích cực) | 🟡 |
| ID | Skill Test Adoption (vs DAU) | 2,6% | 2,0% | +30,0% (tích cực) | 🟡 |
| KR | Full Test Adoption (vs DAU) | 9,1% | 12,7% | -28,3% | 🟡 |
| VN | Roadmap Completion | 21,7% | 17,1% | +26,9% (tích cực) | 🟡 |
| KR | Roadmap Express (count) | 14 | 19 | -26,3% | 🟡 |
| TW | Finish Rate | 60,7% | 48,1% | +26,2% (tích cực) | 🟡 |
| KR | Placement Complete (count) | 2 | 3 | -33,3% (sample nhỏ) | 🟡 |
| VN | Finish Rate | 50,0% | 40,0% | +25,0% (tích cực) | 🟡 |
| VN | Mini Test Completion | 50,0% | 66,7% | -25,0% (sample nhỏ) | 🟡 |
| KR | Placement Start (count) | 6 | 8 | -25,0% (sample nhỏ) | 🟡 |

**Luyện tập (Practice features):**
| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| VN | Listen Completion | 83,3% | 60,0% | +38,9% (tích cực, sample nhỏ) | 🟡 |
| KR | Listen Adoption (start/view) | 39,1% | 29,6% | +32,1% (tích cực, sample nhỏ) | 🟡 |
| TW | Read Completion | 78,6% | 60,0% | +31,0% (tích cực) | 🟡 |
| VN | Read Adoption (start/view) | 18,6% | 25,0% | -25,6% | 🟡 |
| KR | Listen Completion | 55,6% | 75,0% | -25,9% (sample nhỏ) | 🟡 |
| ID | Listen Completion | 29,1% | 38,7% | -24,8% | 🟡 |
| TW | Read Adoption (start/view) | 22,6% | 28,8% | -21,5% | 🟡 |

---

## 5b. So sánh ngày trước (DoD vs 2026-05-13)

### 🔴 Nghiêm trọng (>40% deviation)

**Paywall / Payment funnel sụp đổ trên toàn thị trường:**

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| JP | Paywall View | 618 | 1.993 | -69,0% | 🔴 |
| JP | Paywall Rate | 10,7% | 32,6% | -67,2% | 🔴 |
| ALL | Paywall View | 1.435 | 3.785 | -62,1% | 🔴 |
| ALL | Paywall Rate | 12,6% | 31,8% | -60,4% | 🔴 |
| TW | Paywall View | 130 | 329 | -60,5% | 🔴 |
| VN | Paywall View | 134 | 330 | -59,4% | 🔴 |
| TW | Paywall Rate | 13,1% | 30,4% | -56,9% | 🔴 |
| VN | Paywall Rate | 13,2% | 30,5% | -56,7% | 🔴 |
| KR | Paywall View | 40 | 94 | -57,4% | 🔴 |
| KR | Paywall Rate | 12,6% | 27,6% | -54,3% | 🔴 |
| ID | Paywall View | 513 | 1.040 | -50,7% | 🔴 |
| ID | Paywall Rate | 15,6% | 31,5% | -50,5% | 🔴 |
| KR | Paywall Click | 8 | 14 | -42,9% | 🔴 |
| TW | Paywall Click | 15 | 35 | -57,1% | 🔴 |

**Paywall CTR tăng vọt (mặt tích cực — tỉ lệ click tăng dù lượng view giảm):**

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| VN | Paywall CTR | 27,6% | 13,3% | +107,5% (tích cực) | 🔴 |
| JP | Paywall CTR | 25,1% | 12,1% | +107,4% (tích cực) | 🔴 |
| ALL | Paywall CTR | 23,3% | 12,8% | +82,0% (tích cực) | 🔴 |
| ID | Paywall CTR | 23,4% | 14,3% | +63,6% (tích cực) | 🔴 |

**Payment Click & Fail (đa số tích cực):**

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| JP | Payment Click | 57 | 100 | -43,0% | 🔴 |
| JP | Payment Fail | 117 | 203 | -42,4% (tích cực) | 🔴 |
| TW | Payment Click | 9 | 18 | -50,0% | 🔴 |
| TW | Payment Fail | 12 | 24 | -50,0% (tích cực) | 🔴 |
| ID | Payment Click | 15 | 28 | -46,4% | 🔴 |
| VN | Payment Click | 9 | 6 | +50,0% (tích cực, sample nhỏ) | 🔴 |

**Test, Roadmap, Placement (đa số tích cực — small sample):**

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| TW | Placement Complete | 17 | 4 | +325,0% (tích cực, sample nhỏ) | 🔴 |
| TW | Mini Test Submit | 9 | 5 | +80,0% (tích cực, sample nhỏ) | 🔴 |
| TW | Placement Start | 28 | 16 | +75,0% (tích cực) | 🔴 |
| ID | Mini Test Submit | 37 | 20 | +85,0% (tích cực) | 🔴 |
| ID | Mini Test Start | 65 | 41 | +58,5% (tích cực) | 🔴 |
| ID | Listen View | 175 | 120 | +45,8% (tích cực) | 🔴 |
| ID | Placement Complete | 15 | 10 | +50,0% (tích cực) | 🔴 |
| KR | Read Submit | 3 | 2 | +50,0% (sample nhỏ) | 🔴 |
| VN | Grammar Submit | 38 | 27 | +40,7% (tích cực) | 🔴 |
| KR | Skill Test Submit | 3 | 5 | -40,0% (sample nhỏ) | 🔴 |
| KR | Finish Rate | 33,3% | 60,0% | -44,4% (sample nhỏ) | 🔴 |
| TW | Finish Rate | 60,7% | 25,0% | +142,8% (tích cực, sample nhỏ) | 🔴 |

### 🟡 Cảnh báo (20-40% deviation)

**Paywall/Payment (tiếp):**
| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| ALL | Payment Click | 94 | 155 | -39,4% | 🟡 |
| ALL | Payment Fail | 237 | 379 | -37,5% (tích cực) | 🟡 |
| VN | Payment Fail | 20 | 33 | -39,4% (tích cực) | 🟡 |
| TW | Payment View | 27 | 43 | -37,2% | 🟡 |
| ALL | Paywall Click | 335 | 483 | -30,6% | 🟡 |
| JP | Paywall Click | 155 | 242 | -36,0% | 🟡 |
| JP | Payment View | 222 | 316 | -29,7% | 🟡 |
| KR | Payment View | 11 | 15 | -26,7% | 🟡 |
| ID | Payment Fail | 82 | 112 | -26,8% (tích cực) | 🟡 |
| ALL | Payment View | 428 | 572 | -25,2% | 🟡 |
| KR | Payment Fail | 6 | 8 | -25,0% (tích cực, sample nhỏ) | 🟡 |
| KR | Paywall CTR | 20,0% | 14,9% | +34,2% (tích cực) | 🟡 |
| KR | Payment Click | 4 | 3 | +33,3% (tích cực, sample nhỏ) | 🟡 |

**Tính năng học tập & lộ trình:**
| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| ID | Listen Start | 79 | 59 | +33,9% (tích cực) | 🟡 |
| ID | Skill Test Submit | 52 | 39 | +33,3% (tích cực) | 🟡 |
| ID | Full Test Submit | 236 | 177 | +33,3% (tích cực) | 🟡 |
| ID | Skill Test Start | 85 | 67 | +26,9% (tích cực) | 🟡 |
| ID | Vocab Start | 440 | 359 | +22,6% (tích cực) | 🟡 |
| ID | Read Submit | 13 | 10 | +30,0% (tích cực) | 🟡 |
| VN | Grammar Start | 75 | 57 | +31,6% (tích cực) | 🟡 |
| VN | Grammar View | 113 | 92 | +22,8% (tích cực) | 🟡 |
| VN | Listen View | 70 | 58 | +20,7% (tích cực) | 🟡 |
| TW | LP View | 99 | 79 | +25,3% (tích cực) | 🟡 |
| TW | Read Start | 14 | 19 | -26,3% | 🟡 |
| TW | Listen Submit | 23 | 18 | +27,8% (tích cực) | 🟡 |
| TW | Full Test Submit | 43 | 33 | +30,3% (tích cực) | 🟡 |
| TW | Roadmap Complete | 44 | 34 | +29,4% (tích cực) | 🟡 |
| TW | Roadmap Express | 37 | 48 | -22,9% | 🟡 |
| KR | Listen Start | 9 | 7 | +28,6% (tích cực, sample nhỏ) | 🟡 |
| KR | Listen Submit | 5 | 7 | -28,6% (sample nhỏ) | 🟡 |
| KR | Grammar Submit | 15 | 19 | -21,1% (sample nhỏ) | 🟡 |
| KR | Roadmap Basic | 27 | 34 | -20,6% (sample nhỏ) | 🟡 |
| KR | Roadmap Express | 14 | 20 | -30,0% (sample nhỏ) | 🟡 |
| KR | Roadmap Complete | 11 | 16 | -31,3% (sample nhỏ) | 🟡 |
| KR | Full Test Start | 29 | 40 | -27,5% (sample nhỏ) | 🟡 |
| JP | Placement Start | 78 | 104 | -25,0% | 🟡 |
| JP | Skill Test Start | 95 | 120 | -20,8% | 🟡 |
| JP | Skill Test Submit | 62 | 81 | -23,5% | 🟡 |
| ALL | Read Submit | 92 | 74 | +24,3% (tích cực) | 🟡 |
| ALL | Mini Test Submit | 95 | 77 | +23,4% (tích cực) | 🟡 |
| JP | Read Submit | 60 | 48 | +25,0% (tích cực) | 🟡 |
| TW | Read Submit | 11 | 9 | +22,2% (tích cực) | 🟡 |
| ALL | Placement Complete | 67 | 55 | +21,8% (tích cực) | 🟡 |
| TW | Roadmap Completion | 24,0% | 17,2% | +39,5% (tích cực) | 🟡 |
| VN | Roadmap Completion | 21,7% | 17,0% | +27,6% (tích cực) | 🟡 |
| ID | Roadmap Completion | 15,2% | 12,4% | +22,6% (tích cực) | 🟡 |
| TW | LP Rate | 9,9% | 7,3% | +35,6% (tích cực) | 🟡 |
| ALL | Finish Rate | 38,3% | 30,2% | +26,8% (tích cực) | 🟡 |
| VN | Finish Rate | 50,0% | 66,7% | -25,0% (sample nhỏ) | 🟡 |

### Pattern DoD nổi bật

- **Paywall view sụp đổ ~50-70% DoD trên toàn 5 thị trường**, trong khi DAU chỉ giảm 4-8% và các tính năng luyện tập (Vocab/Grammar/Listen/Read) gần như đồng nhất với baseline. Sai lệch 7d cùng dấu (-30% đến -41%) nhưng DoD cực đại hơn → khả năng cao có **deploy hoặc sự cố tracking paywall trong ngày 2026-05-14**, không phải drift dài hạn. Tín hiệu này cần điều tra ngay (Product/Tech).
- **Paywall CTR DoD tăng +60% đến +107%** trên JP/VN/ID/ALL — cùng chiều với việc paywall view giảm. Hai khả năng: (1) Paywall mới hiển thị có chọn lọc hơn (chỉ user có ý định mua thấy), hoặc (2) một class user nào đó đang không log được `premium_scr_view` (nhưng vẫn log `premium_package_click`). Cần kiểm tra cùng nhóm event trong 24h tới khi daily table finalize.
- **Payment Click & Payment Fail cùng giảm mạnh DoD** (-39% click, -38% fail toàn cục) — Fail Rate vẫn cao bất thường (~250%) do định nghĩa cho phép user xem dialog fail nhiều lần, nhưng xu hướng giảm về 7d baseline là tín hiệu tích cực.
- **KR sample nhỏ (DAU ~317)** tạo nhiều noise DoD: hầu hết flag KR trong section 5b đều sample <10. Ưu tiên tín hiệu 7d cho KR.
- **TW & ID có nhiều flag tích cực DoD** ở phòng thi và lộ trình (Mini Test, Full Test Submit, Placement Complete). Có thể D-1 thấp bất thường ở TW (Placement Complete 4, Mini Test Submit 5) làm DoD đẩy ngược.

---

### Insight nhanh

**Pattern lớn nhất 2026-05-14: Paywall funnel có gián đoạn nghiêm trọng — duy nhất ở phần "Paywall View" (event `premium_scr_view`).** Đây là tín hiệu đáng báo động cần ưu tiên xử lý:
- DAU bình thường (gap chỉ -4 đến -8% DoD), feature học tập bình thường → user vẫn vào app và dùng tính năng học.
- Nhưng paywall view giảm 50-70% DoD trên cả 5 thị trường, đồng đều → hành vi này khó giải thích bằng yếu tố thị trường/seasonality. Khả năng cao là **vấn đề SDK/tracking** trên client hoặc **change hiển thị paywall trong release deploy 2026-05-14**.
- Đáng chú ý: paywall CTR và payment CTR đều tăng (good direction) → user còn lại đi qua flow nhanh và mua nhiều hơn. Nếu là deploy có chủ ý (ví dụ: ẩn paywall pop-up tự động, chỉ hiện khi user chủ động click "Premium"), thì hôm nay là ngày đầu chạy → cần theo dõi 2-3 ngày tới.

**Drift dài hạn (7d) vs đột biến (DoD):** Hầu hết flag 7d cũng theo cùng pattern paywall giảm → nghĩa là đã có drift nhẹ trước 05-14 (ví dụ A/B test, gradual rollout). DoD đẩy mạnh nó lên cho thấy 05-14 là ngày tăng tốc/release đầy đủ. Không phải sự kiện "1 ngày một lần".

**Action items đề xuất (cần xác nhận với team):**
1. **Product/Tech:** Kiểm tra release notes & deploy log 2026-05-14 — có thay đổi gì liên quan đến trigger `premium_scr_view`? So sánh paywall display logic giữa 05-13 và 05-14.
2. **Analytics/Tech:** Khi `events_20260514` finalize (dự kiến 05-15 tối hoặc 05-16), chạy lại baseline để confirm con số không phải do intraday lag. Cũng kiểm tra `premium_scr_view` event firing trên A/B segment.
3. **Marketing/CRM:** Tạm thời chưa cần can thiệp — payment funnel cuối cùng (CTR + Rate) chưa xấu, fail rate giảm. Nhưng nếu pattern tiếp tục 2-3 ngày nữa thì revenue sẽ ảnh hưởng (paywall view -50% → impression giảm → cơ hội bán giảm).
4. **KR market:** Skill Test Adoption (-40,7% vs 7d, 🔴) là tín hiệu rõ hơn so với sample noise — đáng theo dõi nếu xu hướng tiếp diễn 3-5 ngày.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc