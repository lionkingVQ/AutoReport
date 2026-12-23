# Migii JLPT — Báo cáo Daily Funnel — 2026-05-12

**Ngày tạo:** 2026-05-13 08:03 | **Data ngày:** 2026-05-12 | **Nguồn:** GA4 BigQuery (`events_intraday_20260512`) | **Platforms:** iOS + Android

> ⚠️ **Lưu ý dữ liệu:** Ngày 2026-05-12 dùng `events_intraday` (daily table chưa export). 7-day rolling (05-05 → 05-11) dùng daily tables đầy đủ.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|-------------:|-------------:|-------------:|-------------:|-------------:|-------------:|-------------:|----------:|
| **Tổng (ALL)** | 12.027 | 4.117 | 34,2% 🔴 | 11,1% 🔴 | 526 | 26,2% 🟢 | 4,4% 🟢 | 393 | 284,8% 🔴 |
| JP | 6.153 | 2.178 | 35,4% 🔴 | 11,0% 🔴 | 293 | 31,4% 🟡 | 4,8% 🟢 | 221 | 240,2% 🟢 |
| KR | 389 | 119 | 30,6% 🔴 | 10,9% 🔴 | 13 | 30,8% 🟢 | 3,3% 🟡 | 2 | 50,0% 🔴 |
| VN | 1.021 | 333 | 32,6% 🔴 | 9,3% 🔴 | 38 | 18,4% 🟢 | 3,7% 🟢 | 20 | 285,7% 🟢 |
| TW | 1.175 | 401 | 34,1% 🔴 | 10,5% 🟡 | 46 | 21,7% 🟢 | 3,9% 🟢 | 35 | 350,0% 🔴 |
| ID | 3.291 | 1.086 | 33,0% 🔴 | 12,2% 🔴 | 136 | 18,4% 🟡 | 4,1% 🟢 | 115 | 460,0% 🟢 |

**So sánh với avg 7 ngày (05-05 → 05-11):**

| Thị trường | DAU avg7d | Paywall Rate avg7d | Paywall CTR avg7d | Payment CTR avg7d | Fail Rate avg7d |
|------------|----------:|-------------------:|------------------:|------------------:|----------------:|
| ALL | 10.814 | 19,0% | 18,7% | 22,2% | 267,6% |
| JP | 5.360 | 18,4% | 18,7% | 25,9% | 231,7% |
| KR | 326 | 19,3% | 20,6% | 26,7% | 200,0% |
| VN | 942 | 20,5% | 16,6% | 22,9% | 262,5% |
| TW | 1.012 | 21,3% | 14,4% | 23,7% | 233,3% |
| ID | 3.178 | 18,7% | 20,7% | 13,7% | 422,2% |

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
- **Paywall Rate** = Paywall View / DAU
- **Paywall CTR** = Paywall Click / Paywall View
- **Payment Rate** = Payment View / DAU
- **Payment CTR** = Payment Click / Payment View
- **Fail Rate** = Payment Fail / Payment Click (có thể >100% vì 1 user có thể trigger fail event nhiều lần khi retry)

---

## 2. Luyện tập — Adoption & Completion

| Thị trường | Tính năng | View | Start | Submit | Adoption | Completion |
|------------|-----------|-----:|------:|-------:|---------:|-----------:|
| **Tổng** | Từ vựng | 2.775 | 2.043 | 1.349 | 73,6% 🟢 | 66,0% 🟢 |
| | Ngữ pháp | 1.405 | 943 | 537 | 67,1% 🟢 | 56,9% 🟢 |
| | Nghe | 670 | 236 | 154 | 35,2% 🟢 | 65,3% 🟡 |
| | Đọc | 702 | 222 | 104 | 31,6% 🟢 | 46,8% 🟢 |
| JP | Từ vựng | 1.537 | 1.223 | 860 | 79,6% 🟢 | 70,3% 🟢 |
| | Ngữ pháp | 793 | 570 | 324 | 71,9% 🟢 | 56,8% 🟢 |
| | Nghe | 355 | 114 | 84 | 32,1% 🟡 | 73,7% 🟢 |
| | Đọc | 391 | 108 | 66 | 27,6% 🟢 | 61,1% 🟢 |
| KR | Từ vựng | 108 | 87 | 57 | 80,6% 🟢 | 65,5% 🟡 |
| | Ngữ pháp | 56 | 45 | 21 | 80,4% 🟡 | 46,7% 🟡 |
| | Nghe | 24 | 8 | 6 | 33,3% 🟢 | 75,0% 🟡 |
| | Đọc | 21 | 6 | 6 | 28,6% 🟢 | 100,0% 🔴 |
| VN | Từ vựng | 212 | 138 | 70 | 65,1% 🟢 | 50,7% 🟢 |
| | Ngữ pháp | 97 | 44 | 30 | 45,4% 🔴 | 68,2% 🟡 |
| | Nghe | 60 | 12 | 11 | 20,0% 🟡 | 91,7% 🟡 |
| | Đọc | 44 | 12 | 9 | 27,3% 🟢 | 75,0% 🔴 |
| TW | Từ vựng | 295 | 233 | 193 | 79,0% 🟢 | 82,8% 🟢 |
| | Ngữ pháp | 193 | 145 | 93 | 75,1% 🟢 | 64,1% 🟢 |
| | Nghe | 80 | 33 | 25 | 41,3% 🟢 | 75,8% 🟢 |
| | Đọc | 61 | 17 | 7 | 27,9% 🟢 | 41,2% 🟡 |
| ID | Từ vựng | 624 | 362 | 169 | 58,0% 🟢 | 46,7% 🟢 |
| | Ngữ pháp | 266 | 139 | 69 | 52,3% 🟢 | 49,6% 🟡 |
| | Nghe | 151 | 69 | 28 | 45,7% 🟢 | 40,6% 🟢 |
| | Đọc | 185 | 79 | 16 | 42,7% 🟢 | 20,3% 🟡 |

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
|------------|------|------:|-------:|------------------:|-----------:|
| **Tổng** | Full Test | 1.590 | 704 | 13,2% 🟢 | 44,3% 🟢 |
| | Mini Test | 174 | 86 | 1,4% 🟢 | 49,4% 🟢 |
| | Skill Test | 238 | 154 | 2,0% 🟡 | 64,7% 🟢 |
| JP | Full Test | 829 | 381 | 13,5% 🟢 | 46,0% 🟢 |
| | Mini Test | 89 | 43 | 1,4% 🟢 | 48,3% 🟢 |
| | Skill Test | 111 | 76 | 1,8% 🟢 | 68,5% 🟢 |
| KR | Full Test | 47 | 20 | 12,1% 🟢 | 42,6% 🟢 |
| | Mini Test | 6 | 6 | 1,5% 🟢 | 100,0% 🔴 |
| | Skill Test | 5 | 2 | 1,3% 🔴 | 40,0% 🔴 |
| VN | Full Test | 86 | 43 | 8,4% 🟢 | 50,0% 🟢 |
| | Mini Test | 8 | 4 | 0,8% 🟢 | 50,0% 🟢 |
| | Skill Test | 7 | 3 | 0,7% 🟡 | 42,9% 🟡 |
| TW | Full Test | 115 | 46 | 9,8% 🟢 | 40,0% 🟢 |
| | Mini Test | 15 | 8 | 1,3% 🟡 | 53,3% 🟡 |
| | Skill Test | 35 | 24 | 3,0% 🔴 | 68,6% 🟢 |
| ID | Full Test | 513 | 214 | 15,6% 🟢 | 41,7% 🟢 |
| | Mini Test | 56 | 25 | 1,7% 🟢 | 44,6% 🟢 |
| | Skill Test | 80 | 49 | 2,4% 🟡 | 61,3% 🟢 |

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
|------------|--------------:|---------------:|----------------:|-------------------:|--------:|--------:|---------------:|------------------:|-----------:|
| **Tổng** | 748 | 356 | 236 | 21,4% 🟢 | 745 | 6,2% 🟢 | 181 | 54 | 29,8% 🟡 |
| JP | 344 | 110 | 121 | 26,7% 🟢 | 409 | 6,6% 🟢 | 84 | 23 | 27,4% 🟡 |
| KR | 34 | 26 | 14 | 23,3% 🟢 | 23 | 5,9% 🟢 | 11 | 3 | 27,3% 🟡 |
| VN | 82 | 45 | 24 | 18,9% 🟢 | 83 | 8,1% 🟢 | 20 | 5 | 25,0% 🟡 |
| TW | 151 | 54 | 43 | 21,0% 🟢 | 106 | 9,0% 🟢 | 21 | 12 | 57,1% 🟢 |
| ID | 137 | 121 | 34 | 13,2% 🟢 | 124 | 3,8% 🟢 | 45 | 11 | 24,4% 🟢 |

**So sánh Finish Rate với avg 7d:** ALL 37,2% → 29,8% (-20%); JP 36,1% → 27,4% (-24%); KR 44,4% → 27,3% (-39%); VN 35,7% → 25,0% (-30%); TW 51,7% → 57,1% (+10%); ID 26,3% → 24,4% (-7%).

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

## 5. Cảnh báo bất thường (vs avg 7 ngày)

### 🔴 Mức nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|--------:|-------:|----:|:------:|
| JP | Paywall View | 2.178 | 985 | +121,1% | 🔴 |
| ALL | Paywall View | 4.117 | 2.053 | +100,5% | 🔴 |
| KR | Paywall View | 119 | 63 | +88,9% | 🔴 |
| TW | Paywall View | 401 | 216 | +85,6% | 🔴 |
| ID | Paywall View | 1.086 | 595 | +82,5% | 🔴 |
| VN | Paywall View | 333 | 193 | +72,5% | 🔴 |
| JP | Paywall Rate | 35,4% | 18,4% | +92,4% | 🔴 |
| ALL | Paywall Rate | 34,2% | 19,0% | +80,0% | 🔴 |
| ID | Paywall Rate | 33,0% | 18,7% | +76,5% | 🔴 |
| TW | Paywall Rate | 34,1% | 21,3% | +60,1% | 🔴 |
| VN | Paywall Rate | 32,6% | 20,5% | +59,0% | 🔴 |
| KR | Paywall Rate | 30,6% | 19,3% | +58,5% | 🔴 |
| KR | Paywall CTR | 10,9% | 20,6% | -47,1% | 🔴 |
| ID | Paywall CTR | 12,2% | 20,7% | -41,1% | 🔴 |
| JP | Paywall CTR | 11,0% | 18,7% | -41,2% | 🔴 |
| ALL | Paywall CTR | 11,1% | 18,7% | -40,6% | 🔴 |
| VN | Paywall CTR | 9,3% | 16,6% | -44,0% | 🔴 |
| TW | Payment Fail | 35 | 21 | +66,7% | 🔴 |
| ID | Payment Fail | 115 | 76 | +51,3% | 🔴 |
| JP | Payment Fail | 221 | 146 | +51,4% | 🔴 |
| KR | Payment Fail | 2 | 8 | -75,0% | 🔴 |
| ALL | Payment Fail | 393 | 273 | +44,0% | 🔴 |
| JP | Payment Click | 92 | 63 | +46,0% | 🔴 |
| TW | Skill Test Start | 35 | 16 | +118,8% | 🔴 |
| TW | Skill Test Submit | 24 | 12 | +100,0% | 🔴 |
| KR | Skill Test Start | 5 | 9 | -44,4% | 🔴 |
| KR | Roadmap Express | 26 | 17 | +52,9% | 🔴 |
| KR | Skill Test Submit | 2 | 6 | -66,7% | 🔴 |
| VN | Grammar Adoption | 45,4% | 60,6% | -25,1% | 🔴 (Start 44 vs 57 avg) |
| KR | LP View | 23 | 19 | +21,1% | 🟡 |
| VN | LP View | 83 | 70 | +18,6% | 🟢 |
| KR | Read Submit | 6 | 3 | +100,0% | 🔴 |
| VN | Read Submit | 9 | 5 | +80,0% | 🔴 |
| JP | Listen Submit | 84 | 58 | +44,8% | 🔴 |
| VN | Placement Start | 20 | 14 | +42,9% | 🔴 |

### 🟡 Mức cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|--------:|-------:|----:|:------:|
| TW | Paywall CTR | 10,5% | 14,4% | -27,1% | 🟡 |
| KR | Payment Rate | 3,3% | 4,6% | -28,3% | 🟡 |
| JP | Payment CTR | 31,4% | 25,9% | +21,2% | 🟡 |
| ID | Payment CTR | 18,4% | 13,7% | +34,3% | 🟡 |
| ALL | Payment Click | 138 | 102 | +35,3% | 🟡 |
| ID | Payment Click | 25 | 18 | +38,9% | 🟡 |
| JP | Payment View | 293 | 243 | +20,6% | 🟡 |
| TW | Payment View | 46 | 38 | +21,1% | 🟡 |
| JP | Paywall Click | 239 | 184 | +29,9% | 🟡 |
| TW | Paywall Click | 42 | 31 | +35,5% | 🟡 |
| ALL | Skill Test Start | 238 | 186 | +28,0% | 🟡 |
| TW | Roadmap Express | 54 | 43 | +25,6% | 🟡 |
| TW | Listen Submit | 25 | 19 | +31,6% | 🟡 |
| ALL | Listen Submit | 154 | 120 | +28,3% | 🟡 |
| JP | Read Submit | 66 | 51 | +29,4% | 🟡 |
| ALL | Read Submit | 104 | 82 | +26,8% | 🟡 |
| ID | Read Submit | 16 | 13 | +23,1% | 🟡 |
| TW | Placement Start | 21 | 29 | -27,6% | 🟡 |
| KR | Placement Start | 11 | 9 | +22,2% | 🟡 |
| KR | Roadmap Basic | 34 | 28 | +21,4% | 🟡 |
| ALL | Finish Rate | 29,8% | 37,2% | -19,9% | 🟡 |
| JP | Finish Rate | 27,4% | 36,1% | -24,1% | 🟡 |
| VN | Finish Rate | 25,0% | 35,7% | -30,0% | 🟡 |
| KR | Finish Rate | 27,3% | 44,4% | -38,5% | 🔴 |

### Nhận định nhanh

1. **Paywall View tăng đột biến (+72% đến +121%)** đồng loạt ở tất cả thị trường. Paywall CTR sụt mạnh tương ứng → kéo người dùng không có intent vào paywall (có thể do thay đổi placement/trigger paywall hoặc campaign push). Cần check release/A-B test gần đây.
2. **Payment Fail tăng mạnh** ở JP/TW/ID/ALL (+44% đến +67%) — cần kiểm tra integration billing (cả store và bank/IAP).
3. **TW Skill Test Start +119%** và **Submit +100%** — bất thường tích cực, kiểm tra xem có campaign/feature push không.
4. **Placement Finish Rate giảm 20-39%** ở hầu hết thị trường — funnel placement test mất hiệu quả conversion.
5. **DAU tăng +11% ALL** (đa số thị trường +8% đến +19%) — base lớn hơn, nhưng vẫn không giải thích được mức tăng paywall view gấp đôi.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc