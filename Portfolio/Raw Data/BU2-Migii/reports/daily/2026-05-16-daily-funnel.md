# Migii JLPT — Báo cáo Daily Funnel — 2026-05-16

**Ngày tạo:** 2026-05-17 08:03 | **Data ngày:** 2026-05-16 | **Nguồn:** GA4 BigQuery | **Platforms:** iOS + Android
**Baseline so sánh:** Avg 7 ngày (2026-05-08 → 2026-05-14) + Ngày trước D-1 (2026-05-15)

> Flag trong section 1–4 dựa trên so sánh vs avg 7d. Section 5 chia 2 phần: 5a vs avg 7d, 5b vs D-1.
> Lưu ý: Cả ngày 2026-05-16 và 2026-05-15 chỉ có `events_intraday_*` (daily export chưa xuất). Trong baseline 7d, 2026-05-13 và 2026-05-14 cũng dùng intraday; còn lại (08–12) là daily table chuẩn. Khi paywall_view/payment_view có biên độ giảm lớn, một phần có thể đến từ sai lệch phương pháp luận (intraday < daily); ưu tiên đọc kết hợp với so sánh DoD intraday-vs-intraday ở section 5b.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-----------|
| **Tổng** | 10.604 | 1.136 | 10,7% 🔴 | 25,8% 🔴 | 377 | 25,2% 🟢 | 3,6% 🟢 | 194 | 204,2% 🟡 |
| JP | 5.015 | 465 | 9,3% 🔴 | 27,3% 🔴 | 177 | 29,9% 🟢 | 3,5% 🟡 | 83 | 156,6% 🟡 |
| KR | 307 | 29 | 9,4% 🔴 | 17,2% 🟢 | 6 | 50,0% 🔴 | 2,0% 🔴 | 2 | 66,7% 🔴 |
| VN | 965 | 131 | 13,6% 🟡 | 20,6% 🟡 | 38 | 29,0% 🔴 | 3,9% 🟢 | 18 | 163,6% 🔴 |
| TW | 1.001 | 115 | 11,5% 🔴 | 16,5% 🟢 | 31 | 22,6% 🟢 | 3,1% 🟢 | 19 | 271,4% 🟡 |
| ID | 3.319 | 396 | 11,9% 🟡 | 29,0% 🔴 | 125 | 16,8% 🟢 | 3,8% 🟢 | 72 | 342,9% 🟡 |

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
| **Tổng** | Từ vựng | 2.344 | 1.714 | 1.058 | 73,1% 🟢 | 61,7% 🟢 |
| | Ngữ pháp | 1.227 | 789 | 445 | 64,3% 🟢 | 56,4% 🟢 |
| | Nghe | 596 | 184 | 91 | 30,9% 🟢 | 49,5% 🟢 |
| | Đọc | 589 | 177 | 71 | 30,1% 🟢 | 40,1% 🟢 |
| JP | Từ vựng | 1.185 | 931 | 638 | 78,6% 🟢 | 68,5% 🟢 |
| | Ngữ pháp | 645 | 457 | 268 | 70,9% 🟢 | 58,6% 🟢 |
| | Nghe | 279 | 68 | 40 | 24,4% 🟢 | 58,8% 🟢 |
| | Đọc | 286 | 76 | 43 | 26,6% 🟢 | 56,6% 🟢 |
| KR | Từ vựng | 86 | 74 | 40 | 86,0% 🟢 | 54,1% 🟢 |
| | Ngữ pháp | 43 | 25 | 14 | 58,1% 🟢 | 56,0% 🟢 |
| | Nghe | 26 | 6 | 4 | 23,1% 🟡 | 66,7% 🟢 |
| | Đọc | 30 | 9 | 3 | 30,0% 🔴 | 33,3% 🔴 |
| VN | Từ vựng | 210 | 151 | 85 | 71,9% 🟢 | 56,3% 🟢 |
| | Ngữ pháp | 104 | 62 | 30 | 59,6% 🟢 | 48,4% 🟢 |
| | Nghe | 55 | 11 | 8 | 20,0% 🟡 | 72,7% 🟢 |
| | Đọc | 39 | 6 | 2 | 15,4% 🟡 | 33,3% 🔴 |
| TW | Từ vựng | 198 | 153 | 118 | 77,3% 🟢 | 77,1% 🟢 |
| | Ngữ pháp | 143 | 113 | 75 | 79,0% 🟢 | 66,4% 🟢 |
| | Nghe | 62 | 23 | 15 | 37,1% 🟢 | 65,2% 🟢 |
| | Đọc | 39 | 18 | 11 | 46,2% 🔴 | 61,1% 🟢 |
| ID | Từ vựng | 665 | 406 | 177 | 61,1% 🟢 | 43,6% 🟢 |
| | Ngữ pháp | 292 | 132 | 58 | 45,2% 🟢 | 43,9% 🟢 |
| | Nghe | 174 | 76 | 24 | 43,7% 🟢 | 31,6% 🟡 |
| | Đọc | 195 | 68 | 12 | 34,9% 🟡 | 17,6% 🟡 |

**Event definitions:**
| Tính năng | View (event) | Start (event) | Submit (event) |
|---|---|---|---|
| Từ vựng | `vocab_scr_view` | `vocab_kind_start_click` | `vocab_kind_submit_click` |
| Ngữ pháp | `grammar_scr_view` | `grammar_kind_start_click` | `grammar_kind_submit_click` |
| Nghe | `listen_scr_view` | `listen_kind_start_click` | `listen_kind_submit_click` |
| Đọc | `read_scr_view` | `read_kind_start_click` | `read_kind_submit_click` |

**Công thức:** Adoption = Start / View. Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 3. Phòng thi — Adoption & Completion

| Thị trường | Loại | Start | Submit | Adoption (vs DAU) | Completion |
|------------|------|-------|--------|-------------------|------------|
| **Tổng** | Full Test | 1.409 | 638 | 13,3% 🟢 | 45,3% 🟢 |
| | Mini Test | 139 | 89 | 1,3% 🟢 | 64,0% 🟡 |
| | Skill Test | 189 | 128 | 1,8% 🟢 | 67,7% 🟢 |
| JP | Full Test | 652 | 293 | 13,0% 🟢 | 44,9% 🟢 |
| | Mini Test | 66 | 39 | 1,3% 🟢 | 59,1% 🟡 |
| | Skill Test | 85 | 62 | 1,7% 🟢 | 72,9% 🟢 |
| KR | Full Test | 36 | 19 | 11,7% 🟢 | 52,8% 🟢 |
| | Mini Test | 6 | 3 | 2,0% 🟢 | 50,0% 🟡 |
| | Skill Test | 5 | 4 | 1,6% 🟢 | 80,0% 🟡 |
| VN | Full Test | 97 | 50 | 10,1% 🟢 | 51,5% 🟢 |
| | Mini Test | 11 | 9 | 1,1% 🟡 | 81,8% 🔴 |
| | Skill Test | 9 | 8 | 0,9% 🟢 | 88,9% 🟡 |
| TW | Full Test | 97 | 50 | 9,7% 🟢 | 51,5% 🟡 |
| | Mini Test | 12 | 12 | 1,2% 🟢 | 100,0% 🔴 |
| | Skill Test | 17 | 15 | 1,7% 🟢 | 88,2% 🟢 |
| ID | Full Test | 527 | 226 | 15,9% 🟢 | 42,9% 🟢 |
| | Mini Test | 44 | 26 | 1,3% 🟡 | 59,1% 🟡 |
| | Skill Test | 73 | 39 | 2,2% 🟢 | 53,4% 🟢 |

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
| **Tổng** | 582 | 280 | 221 | 687 | 6,5% 🟢 | 123 | 120 | 97,6% 🔴 |
| JP | 221 | 62 | 113 | 333 | 6,6% 🟢 | 48 | 64 | 133,3% 🔴 |
| KR | 25 | 17 | 12 | 25 | 8,1% 🔴 | 4 | 8 | 200,0% 🔴 |
| VN | 69 | 38 | 20 | 76 | 7,9% 🟢 | 15 | 14 | 93,3% 🔴 |
| TW | 123 | 38 | 47 | 120 | 12,0% 🟡 | 21 | 25 | 119,0% 🔴 |
| ID | 144 | 125 | 29 | 133 | 4,0% 🟢 | 35 | 9 | 25,7% 🟢 |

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

> ⚠️ **Cảnh báo đo lường — Finish Rate placement:** Hôm nay Placement Complete (120 user, ALL) đã VƯỢT Placement Start (123 user), đẩy Finish Rate lên 97,6% (vs 34,5% trung bình 7d). JP/KR/VN/TW đều ghi nhận Finish Rate ≥ 93%, riêng JP và KR có complete > start (133% và 200%). Pattern bất thường này gần như chắc chắn không phản ánh cải thiện UX thật mà là vấn đề định nghĩa event: `profile_test_prob_view_scr` có thể fire ở các tình huống ngoài "hoàn thành placement" (ví dụ user xem lại kết quả cũ, hoặc đổi mục tiêu rồi vào lại). Cần tech/data team kiểm tra điều kiện trigger event này trước khi diễn giải số.

---

## 5a. Cảnh báo bất thường vs avg 7 ngày (2026-05-08 → 2026-05-14)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| KR | Placement Start Rate | 16,0% | 47,1% | −66,0% | 🔴 |
| JP | Paywall Rate | 9,3% | 19,4% | −52,1% | 🔴 |
| KR | Paywall Rate | 9,4% | 18,3% | −48,4% | 🔴 |
| KR | Payment Rate | 2,0% | 3,7% | −47,6% | 🔴 |
| ALL | Paywall Rate | 10,7% | 19,6% | −45,3% | 🔴 |
| TW | Paywall Rate | 11,5% | 20,7% | −44,5% | 🔴 |
| KR | Đọc Completion | 33,3% | 60,0% | −44,4% | 🔴 |
| VN | Đọc Completion | 33,3% | 66,7% | −50,0% | 🔴 |
| KR | Finish Rate (Placement) | 200,0% | 37,5% | +433,3% (tích cực, nhưng xem cảnh báo đo lường) | 🔴 |
| JP | Finish Rate (Placement) | 133,3% | 31,8% | +319,8% (tích cực, nhưng xem cảnh báo đo lường) | 🔴 |
| ALL | Finish Rate (Placement) | 97,6% | 34,5% | +182,8% (tích cực, nhưng xem cảnh báo đo lường) | 🔴 |
| TW | Mini Test Completion | 100,0% | 46,2% | +116,7% (tích cực) | 🔴 |
| TW | Finish Rate (Placement) | 119,0% | 52,2% | +128,1% (tích cực, nhưng xem cảnh báo đo lường) | 🔴 |
| VN | Finish Rate (Placement) | 93,3% | 46,7% | +100,0% (tích cực, nhưng xem cảnh báo đo lường) | 🔴 |
| JP | Paywall CTR | 27,3% | 17,2% | +58,9% (tích cực) | 🔴 |
| TW | Đọc Adoption | 46,2% | 29,6% | +55,7% (tích cực) | 🔴 |
| KR | LP Rate | 8,1% | 5,3% | +54,2% (tích cực) | 🔴 |
| VN | Payment CTR | 29,0% | 18,9% | +53,0% (tích cực) | 🔴 |
| JP | Roadmap Completion | 39,9% | 26,4% | +51,0% (tích cực) | 🔴 |
| KR | Payment CTR | 50,0% | 33,3% | +50,0% (tích cực, nhưng sample n=3) | 🔴 |
| ID | Paywall CTR | 29,0% | 19,7% | +47,6% (tích cực) | 🔴 |
| ALL | Paywall CTR | 25,8% | 17,6% | +46,4% (tích cực) | 🔴 |
| VN | Fail Rate | 163,6% | 314,3% | −47,9% (tích cực) | 🔴 |
| KR | Fail Rate | 66,7% | 150,0% | −55,6% (tích cực, sample n=3) | 🔴 |
| VN | Mini Test Completion | 81,8% | 50,0% | +63,6% (tích cực) | 🔴 |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| ID | Paywall Rate | 11,9% | 19,7% | −39,3% | 🟡 |
| KR | Listen Adoption | 23,1% | 32,0% | −27,8% | 🟡 |
| VN | Paywall Rate | 13,6% | 20,1% | −32,3% | 🟡 |
| VN | Listen Adoption | 20,0% | 28,6% | −30,1% | 🟡 |
| VN | Đọc Adoption | 15,4% | 22,0% | −29,9% | 🟡 |
| ID | Đọc Adoption | 34,9% | 45,9% | −24,0% | 🟡 |
| JP | Payment Rate | 3,5% | 4,5% | −20,7% | 🟡 |
| ID | Mini Test Adoption | 1,3% | 1,7% | −20,9% | 🟡 |
| ID | Listen Completion | 31,6% | 40,0% | −21,1% | 🟡 |
| VN | Mini Test Adoption | 1,1% | 0,8% | +37,6% (tích cực) | 🟡 |
| JP | Fail Rate | 156,6% | 217,1% | −27,9% (tích cực) | 🟡 |
| TW | Full Test Completion | 51,5% | 41,4% | +24,5% (tích cực) | 🟡 |
| ID | Mini Test Completion | 59,1% | 47,2% | +25,3% (tích cực) | 🟡 |
| ALL | Roadmap Completion | 25,6% | 20,9% | +22,9% (tích cực) | 🟡 |
| ID | Fail Rate | 342,9% | 444,4% | −22,9% (tích cực) | 🟡 |
| VN | Paywall CTR | 20,6% | 17,0% | +21,2% (tích cực) | 🟡 |
| ALL | Fail Rate | 204,2% | 257,8% | −20,8% (tích cực) | 🟡 |
| ID | Đọc Completion | 17,6% | 14,6% | +20,7% (tích cực) | 🟡 |
| TW | Fail Rate | 271,4% | 220,0% | +23,4% | 🟡 |
| ALL | Mini Test Completion | 64,0% | 48,4% | +32,2% (tích cực) | 🟡 |
| JP | Mini Test Completion | 59,1% | 48,1% | +22,8% (tích cực) | 🟡 |
| TW | LP Rate | 12,0% | 9,6% | +24,8% (tích cực) | 🟡 |

---

## 5b. So sánh ngày trước (DoD vs 2026-05-15)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| KR | Placement Start Rate | 16,0% | 58,8% | −72,8% | 🔴 |
| KR | Đọc Completion | 33,3% | 75,0% | −55,6% | 🔴 |
| KR | Payment Rate | 2,0% | 3,9% | −50,1% | 🔴 |
| VN | Đọc Adoption | 15,4% | 29,3% | −47,4% | 🔴 |
| JP | Finish Rate (Placement) | 133,3% | 21,1% | +533,3% (tích cực, xem cảnh báo đo lường) | 🔴 |
| KR | Finish Rate (Placement) | 200,0% | 40,0% | +400,0% (tích cực, xem cảnh báo đo lường) | 🔴 |
| ALL | Finish Rate (Placement) | 97,6% | 30,8% | +217,1% (tích cực, xem cảnh báo đo lường) | 🔴 |
| KR | Skill Test Completion | 80,0% | 33,3% | +140,0% (tích cực, sample n=4) | 🔴 |
| TW | Mini Test Completion | 100,0% | 50,0% | +100,0% (tích cực) | 🔴 |
| JP | Roadmap Completion | 39,9% | 20,1% | +99,0% (tích cực) | 🔴 |
| KR | Mini Test Adoption | 2,0% | 1,1% | +82,2% (tích cực, sample n=6) | 🔴 |
| VN | Mini Test Completion | 81,8% | 50,0% | +63,6% (tích cực) | 🔴 |
| KR | Skill Test Adoption | 1,6% | 1,1% | +52,3% (tích cực, sample n=5) | 🔴 |
| KR | Fail Rate | 66,7% | 133,3% | −50,0% (tích cực, sample n=3) | 🔴 |
| VN | Fail Rate | 163,6% | 330,0% | −50,4% (tích cực) | 🔴 |
| TW | Payment CTR | 22,6% | 15,2% | +49,0% (tích cực) | 🔴 |
| TW | LP Rate | 12,0% | 8,3% | +44,7% (tích cực) | 🔴 |
| VN | Payment CTR | 29,0% | 20,0% | +44,7% (tích cực) | 🔴 |
| ID | Finish Rate (Placement) | 25,7% | 17,9% | +43,3% (tích cực) | 🔴 |
| KR | Payment CTR | 50,0% | 27,3% | +83,3% (tích cực, sample n=3) | 🔴 |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| KR | Listen Completion | 66,7% | 100,0% | −33,3% | 🟡 |
| VN | Skill Test Adoption | 0,9% | 1,4% | −33,7% | 🟡 |
| VN | Đọc Completion | 33,3% | 50,0% | −33,3% | 🟡 |
| JP | Placement Start Rate | 14,4% | 22,5% | −35,9% | 🟡 |
| TW | Placement Start Rate | 17,5% | 25,3% | −30,9% | 🟡 |
| JP | Paywall Rate | 9,3% | 13,2% | −29,9% | 🟡 |
| KR | Paywall CTR | 17,2% | 24,3% | −29,1% | 🟡 |
| KR | Paywall Rate | 9,4% | 13,2% | −28,2% | 🟡 |
| TW | Paywall Rate | 11,5% | 15,9% | −27,7% | 🟡 |
| ALL | Paywall Rate | 10,7% | 14,6% | −26,7% | 🟡 |
| ID | Placement Start Rate | 26,3% | 35,8% | −26,4% | 🟡 |
| ID | Listen Completion | 31,6% | 43,1% | −26,7% | 🟡 |
| KR | Grammar Adoption | 58,1% | 76,9% | −24,4% | 🟡 |
| ID | Paywall Rate | 11,9% | 15,7% | −24,2% | 🟡 |
| ID | Grammar Completion | 43,9% | 56,6% | −22,4% | 🟡 |
| VN | Paywall Rate | 13,6% | 17,5% | −22,3% | 🟡 |
| VN | Payment Rate | 3,9% | 5,0% | −21,5% | 🟡 |
| VN | Paywall CTR | 20,6% | 25,9% | −20,3% | 🟡 |
| JP | Fail Rate | 156,6% | 200,0% | −21,7% (tích cực) | 🟡 |
| TW | Fail Rate | 271,4% | 340,0% | −20,2% (tích cực) | 🟡 |
| TW | Read Adoption | 46,2% | 34,1% | +35,2% (tích cực) | 🟡 |
| TW | Mini Test Adoption | 1,2% | 0,9% | +36,5% (tích cực) | 🟡 |
| KR | LP Rate | 8,1% | 6,1% | +34,5% (tích cực) | 🟡 |
| ID | Mini Test Completion | 59,1% | 46,2% | +28,1% (tích cực) | 🟡 |
| TW | Roadmap Completion | 29,2% | 23,3% | +25,4% (tích cực) | 🟡 |
| TW | Đọc Completion | 61,1% | 50,0% | +22,2% (tích cực) | 🟡 |
| JP | Paywall CTR | 27,3% | 22,2% | +23,0% (tích cực) | 🟡 |
| KR | Listen Adoption | 23,1% | 18,8% | +23,4% (tích cực, sample n=6) | 🟡 |
| ID | Paywall CTR | 29,0% | 24,2% | +20,2% (tích cực) | 🟡 |
| JP | Mini Test Completion | 59,1% | 47,8% | +23,6% (tích cực) | 🟡 |

### Pattern DoD nổi bật
- **Paywall view rớt mạnh cả vs 7d lẫn vs D-1** trên hầu hết thị trường (ALL Paywall Rate −45% vs 7d và −27% vs D-1; JP, KR, TW, ID đồng loạt giảm cả hai chiều). Đây không phải dao động một ngày — drift đã bắt đầu trước D-1 và tiếp tục. Kết hợp với việc DAU ổn định (ALL −3,9% vs 7d, +0,3% vs D-1), khả năng cao là **paywall trigger logic** đã thay đổi (giảm tần suất show paywall), hoặc một thay đổi remote-config / segment-targeting gần đây làm thu hẹp tệp user thấy paywall. Cần Tech/Product kiểm tra paywall trigger config trong vài ngày gần đây.
- **Paywall CTR và Payment CTR cùng tăng** ở nhiều thị trường (JP, VN, TW, ID, ALL) — ngược chiều với Paywall view. Đây là minh chứng nữa cho giả thuyết "show paywall ít hơn nhưng đúng đối tượng hơn": tệp user thấy paywall hôm qua là người có intent cao hơn, dẫn tới CTR tốt hơn. Tuy nhiên Payment Rate (payment_view / DAU) ở JP và KR vẫn rớt, cho thấy thu hẹp tệp đang gây mất top-of-funnel paid mặc dù chất lượng tệp còn lại cao hơn.
- **Placement Finish Rate vọt đột biến lên >93% ở 5 thị trường (riêng JP, KR có complete > start)** — pattern này xuất hiện cả ở so sánh 7d lẫn DoD, gần như chắc chắn là vấn đề định nghĩa event chứ không phải cải thiện UX (xem cảnh báo đo lường ở Section 4). Cần ưu tiên kiểm tra trước khi diễn giải.
- **KR Paywall Rate tụt mạnh và Payment Rate cũng tụt −47% vs 7d, −50% vs D-1** — sample nhỏ (n=307 DAU, 6 payment_view), nhưng pattern đồng nhất 7d + DoD nên không phải nhiễu thuần túy. Có thể KR cũng bị ảnh hưởng bởi cùng thay đổi paywall trigger nhưng tệp KR quá nhỏ để CTR bù lại.
- **Roadmap Completion ALL +23% vs 7d và Roadmap Express tăng đều ở các thị trường lớn** — đây có vẻ là tín hiệu tích cực thật (không phụ thuộc event đáng nghi). JP roadmap completion +99% DoD và +51% 7d đặc biệt đáng chú ý.

---

### Insight nhanh
- **Pattern lớn nhất hôm qua: paywall ecosystem dịch chuyển — show ít hơn, chất lượng cao hơn.** Paywall View giảm 26–52% trên 5 thị trường (so với cả 7d lẫn D-1 — drift đã bắt đầu trước D-1), trong khi Paywall CTR và Payment CTR tăng mạnh ở JP/VN/TW/ID/ALL. DAU không đổi đáng kể. Khả năng cao: thay đổi trigger paywall hoặc segment-targeting trong vài ngày gần đây. **Action:** Tech/Product kiểm tra paywall trigger config + remote-config changelog 7 ngày gần đây; nếu là thay đổi có chủ đích, document lại; nếu không, rollback và đo lại.
- **Cảnh báo đo lường: Finish Rate placement test bất thường nghiêm trọng.** ALL 97,6% (vs 34,5% 7d, 30,8% D-1); JP và KR có Placement Complete VƯỢT Placement Start (133% và 200%). Pattern này không thể là cải thiện UX thuần túy — gần như chắc chắn event `profile_test_prob_view_scr` đang fire trong các tình huống ngoài "hoàn thành placement" (ví dụ: user xem lại kết quả cũ, đổi mục tiêu rồi quay lại). **Action:** Data/Tech rà event trigger condition trước khi báo cáo này được dùng để ra quyết định.
- **Payment Rate JP/KR vẫn rớt vs 7d (−21% và −48%)** dù CTR tăng. Nếu paywall trigger đã thu hẹp, đây là cost mà team cần cân nhắc: ít user thấy paywall → ít người đi vào trang payment dù conversion rate trong tệp đó tốt hơn. JP có volume lớn nên ảnh hưởng tài chính có thể đáng kể; **cần kiểm tra revenue daily của 2 ngày gần đây** để xác nhận impact thật.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc