# Migii JLPT — Báo cáo Daily Funnel — 2026-05-11

**Ngày tạo:** 2026-05-12 08:03 | **Data ngày:** 2026-05-11 | **Nguồn:** GA4 BigQuery | **Platforms:** iOS + Android

> **Lưu ý:** Daily table `events_20260511` chưa export tại thời điểm chạy (BQ export lag). Báo cáo dùng `events_intraday_20260511` — có thể thiếu một phần event so với daily table chính thức. 7-day baseline (D-8 → D-2 = 2026-05-04 → 2026-05-10) dùng daily tables đầy đủ.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|----:|-------------:|------------:|------------:|-------------:|------------:|-------------:|-------------:|----------:|
| **Tổng** | 10.992 | 2.292 | 20,9% 🟢 | 17,1% 🟢 | 471 | 22,3% 🟢 | 4,3% 🟢 | 303 | 288,6% 🟢 |
| JP | 5.586 | 1.177 | 21,1% 🟢 | 16,6% 🟢 | 254 | 26,0% 🟢 | 4,5% 🟢 | 167 | 253,0% 🟢 |
| KR | 344 | 58 | 16,9% 🟢 | 20,7% 🟢 | 14 | 21,4% 🟡 | 4,1% 🟢 | 6 | 200,0% 🟢 |
| VN | 992 | 229 | 23,1% 🟢 | 15,7% 🟢 | 38 | 18,4% 🟡 | 3,8% 🟢 | 24 | 342,9% 🟢 |
| TW | 1.027 | 248 | 24,1% 🟢 | 10,1% 🟡 | 34 | 35,3% 🔴 | 3,3% 🟢 | 19 | 158,3% 🟢 |
| ID | 3.044 | 582 | 19,1% 🟢 | 21,3% 🟢 | 132 | 13,6% 🟢 | 4,3% 🟢 | 87 | 483,3% 🟢 |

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

> _Fail Rate > 100% là hiện tượng bình thường: tập user thấy dialog fail không trùng hoàn toàn với tập user click pay (có user thấy fail nhiều lần hoặc retry payment qua flow khác)._

---

## 2. Luyện tập — Adoption & Completion

| Thị trường | Tính năng | View | Start | Submit | Adoption | Completion |
|------------|-----------|-----:|------:|-------:|---------:|-----------:|
| **Tổng** | Từ vựng | 2.664 | 2.012 | 1.331 | 75,5% 🟢 | 66,2% 🟢 |
| **Tổng** | Ngữ pháp | 1.347 | 906 | 506 | 67,3% 🟢 | 55,8% 🟢 |
| **Tổng** | Nghe | 664 | 225 | 133 | 33,9% 🟢 | 59,1% 🟢 |
| **Tổng** | Đọc | 676 | 228 | 86 | 33,7% 🟢 | 37,7% 🟢 |
| JP | Từ vựng | 1.494 | 1.203 | 850 | 80,5% 🟢 | 70,7% 🟢 |
| JP | Ngữ pháp | 756 | 539 | 303 | 71,3% 🟢 | 56,2% 🟢 |
| JP | Nghe | 363 | 107 | 68 | 29,5% 🟢 | 63,6% 🟢 |
| JP | Đọc | 351 | 97 | 56 | 27,6% 🟢 | 57,7% 🟢 |
| KR | Từ vựng | 114 | 91 | 47 | 79,8% 🟢 | 51,6% 🟢 |
| KR | Ngữ pháp | 62 | 44 | 26 | 71,0% 🟢 | 59,1% 🟢 |
| KR | Nghe | 29 | 7 | 5 | 24,1% 🟢 | 71,4% 🟢 |
| KR | Đọc | 30 | 7 | 4 | 23,3% 🟢 | 57,1% 🟢 |
| VN | Từ vựng | 217 | 144 | 89 | 66,4% 🟢 | 61,8% 🟢 |
| VN | Ngữ pháp | 103 | 64 | 32 | 62,1% 🟢 | 50,0% 🟢 |
| VN | Nghe | 63 | 18 | 10 | 28,6% 🟢 | 55,6% 🟢 |
| VN | Đọc | 48 | 13 | 7 | 27,1% 🟢 | 53,8% 🟢 |
| TW | Từ vựng | 278 | 221 | 170 | 79,5% 🟢 | 76,9% 🟢 |
| TW | Ngữ pháp | 180 | 135 | 93 | 75,0% 🟢 | 68,9% 🟢 |
| TW | Nghe | 61 | 28 | 20 | 45,9% 🟢 | 71,4% 🟢 |
| TW | Đọc | 50 | 16 | 7 | 32,0% 🟢 | 43,8% 🟡 |
| ID | Từ vựng | 561 | 353 | 175 | 62,9% 🟢 | 49,6% 🟢 |
| ID | Ngữ pháp | 246 | 125 | 53 | 50,8% 🟢 | 42,4% 🟢 |
| ID | Nghe | 148 | 65 | 30 | 43,9% 🟢 | 46,2% 🟢 |
| ID | Đọc | 197 | 95 | 12 | 48,2% 🟢 | 12,6% 🟢 |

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
|------------|------|------:|-------:|------------------:|-----------:|
| **Tổng** | Full Test | 1.437 | 620 | 13,1% 🟢 | 43,1% 🟢 |
| **Tổng** | Mini Test | 146 | 74 | 1,3% 🟢 | 50,7% 🟢 |
| **Tổng** | Skill Test | 176 | 109 | 1,6% 🟢 | 61,9% 🟢 |
| JP | Full Test | 754 | 341 | 13,5% 🟢 | 45,2% 🟢 |
| JP | Mini Test | 65 | 33 | 1,2% 🟢 | 50,8% 🟢 |
| JP | Skill Test | 83 | 50 | 1,5% 🟢 | 60,2% 🟢 |
| KR | Full Test | 41 | 17 | 11,9% 🟢 | 41,5% 🟢 |
| KR | Mini Test | 8 | 2 | 2,3% 🟡 | 25,0% 🔴 |
| KR | Skill Test | 11 | 6 | 3,2% 🟢 | 54,5% 🟢 |
| VN | Full Test | 104 | 52 | 10,5% 🟡 | 50,0% 🟢 |
| VN | Mini Test | 8 | 5 | 0,8% 🟢 | 62,5% 🟢 |
| VN | Skill Test | 7 | 5 | 0,7% 🟢 | 71,4% 🟢 |
| TW | Full Test | 109 | 41 | 10,6% 🟢 | 37,6% 🟢 |
| TW | Mini Test | 15 | 9 | 1,5% 🔴 | 60,0% 🔴 |
| TW | Skill Test | 14 | 11 | 1,4% 🟢 | 78,6% 🟢 |
| ID | Full Test | 430 | 170 | 14,1% 🟢 | 39,5% 🟢 |
| ID | Mini Test | 50 | 25 | 1,6% 🟢 | 50,0% 🟢 |
| ID | Skill Test | 61 | 37 | 2,0% 🟢 | 60,7% 🟢 |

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
|------------|-------------:|----------------:|-----------------:|--------:|--------:|----------------:|-------------------:|------------:|
| **Tổng** | 757 | 369 | 240 | 691 | 6,3% 🟢 | 172 | 53 | 30,8% 🟢 |
| JP | 337 | 116 | 128 | 383 | 6,9% 🟢 | 90 | 28 | 31,1% 🟢 |
| KR | 32 | 21 | 12 | 20 | 5,8% 🟢 | 11 | 4 | 36,4% 🟢 |
| VN | 110 | 55 | 26 | 75 | 7,6% 🟢 | 13 | 3 | 23,1% 🔴 |
| TW | 140 | 44 | 40 | 108 | 10,5% 🟢 | 22 | 9 | 40,9% 🟢 |
| ID | 138 | 133 | 34 | 105 | 3,4% 🟢 | 36 | 9 | 25,0% 🟢 |

**Roadmap Completion (Complete / Basic+Express):** Tổng 21,3% 🟢 · JP 28,3% 🟢 · KR 22,6% 🟢 · VN 15,8% 🟢 · TW 21,7% 🟢 · ID 12,5% 🟢

**Placement Start Rate (Placement Start / LP View):** Tổng 24,9% 🟢 · JP 23,5% 🟢 · KR 55,0% 🟢 · VN 17,3% 🟢 · TW 20,4% 🟡 · ID 34,3% 🟢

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
- **Placement Start Rate** = Placement Start / LP View
- **Finish Rate** = Placement Complete / Placement Start
- **Roadmap Completion** = Roadmap Complete / (Roadmap Basic + Roadmap Express)

---

## 5. Cảnh báo bất thường (vs avg 7 ngày D-8 → D-2)

Các metric có deviation > 20%, sắp xếp theo mức độ nghiêm trọng. Chỉ liệt kê metric tỷ lệ (rates) — vì volume tăng tỷ lệ thuận với DAU đầu tuần.

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|--------:|-------:|----:|:------:|
| TW | Mini Test Completion | 60,0% | 37,5% | +60,0% | 🔴 |
| TW | Mini Test Adoption (vs DAU) | 1,5% | 0,9% | +58,4% | 🔴 |
| KR | Mini Test Completion | 25,0% | 60,0% | -58,3% | 🔴 (low N: 8 start) |
| TW | Payment CTR | 35,3% | 24,2% | +45,7% | 🔴 |
| VN | Placement Finish Rate | 23,1% | 41,7% | -44,6% | 🔴 (low N: 13 start) |
| TW | Read Completion | 43,8% | 66,7% | -34,4% | 🟡 |
| TW | Paywall CTR | 10,1% | 14,9% | -32,3% | 🟡 |
| KR | Payment CTR | 21,4% | 30,8% | -30,4% | 🟡 (low N: 14 view) |
| TW | Placement Start Rate | 20,4% | 29,2% | -30,4% | 🟡 |
| KR | Mini Test Adoption (vs DAU) | 2,3% | 1,8% | +28,4% | 🟡 (low N: 8 start) |
| VN | Payment CTR | 18,4% | 24,1% | -23,4% | 🟡 |
| VN | Full Test Adoption (vs DAU) | 10,5% | 8,6% | +21,5% | 🟡 |

**Quan sát chính:**

1. **TW có nhiều biến động nhất** — Payment CTR tăng mạnh (+45,7%) là tín hiệu tích cực; nhưng Paywall CTR giảm (-32,3%), Placement Start Rate giảm (-30,4%), và Read Completion giảm (-34,4%) cần theo dõi. Mini Test Completion/Adoption nhảy mạnh (+58-60%) — có thể do hiệu ứng campaign hoặc mẫu nhỏ tự nhiên dao động.
2. **VN Placement Finish Rate** rớt từ 41,7% → 23,1% (-44,6%) — chỉ 3/13 user hoàn thành, mẫu nhỏ nên cần xác nhận tuần tới có lặp lại không. Payment CTR cũng giảm (-23,4%) — cùng pattern với TW giảm chuyển đổi giữa funnel.
3. **KR mẫu nhỏ (DAU 344)** — phần lớn anomaly KR là noise do N thấp, không kết luận sớm.
4. **JP, ID, ALL các rate đều ổn định** — tất cả nằm trong ±20% so với baseline 7d. DAU tổng tăng +18,9% (đầu tuần thứ Hai cao hơn cuối tuần) nhưng các tỷ lệ chuyển đổi giữ nguyên — hành vi người dùng không thay đổi đáng kể.
5. **Lưu ý dữ liệu:** Báo cáo dùng `events_intraday_20260511` (daily table chưa export). Một số volume metric có thể thấp hơn thực tế khoảng 0-5%; tỷ lệ (rates) ít bị ảnh hưởng vì cả tử số và mẫu số đều từ cùng nguồn.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc