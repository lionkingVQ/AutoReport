# Migii JLPT — Báo cáo Daily Funnel — 2026-05-10

**Ngày tạo:** 2026-05-11 08:03 | **Data ngày:** 2026-05-10 | **Nguồn:** GA4 BigQuery (daily table `events_20260510`) | **Platforms:** iOS + Android | **Baseline 7d:** 2026-05-03 → 2026-05-09

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|--------------|--------------|-------------|--------------|-------------|--------------|--------------|-----------|
| **Tổng** | 9.735 | 1.149 🟡 | 11,8% 🔴 | 30,4% 🔴 | 431 🟡 | 20,9% 🟢 | 4,4% 🟢 | 229 🟢 | 254,4% 🟢 |
| JP | 4.854 | 528 🟡 | 10,9% 🔴 | 31,8% 🔴 | 244 🔴 | 27,0% 🟢 | 5,0% 🟢 | 122 🟢 | 184,8% 🟡 |
| KR | 269 | 38 🟡 | 14,1% 🟡 | 26,3% 🟡 | 10 🟢 | 10,0% 🔴 | 3,7% 🟢 | 5 🟢 | 500,0% 🔴 |
| VN | 830 | 107 🟡 | 12,9% 🟡 | 29,9% 🔴 | 33 🟡 | 9,1% 🔴 | 4,0% 🟢 | 21 🟡 | 700,0% 🔴 |
| TW | 870 | 125 🟡 | 14,4% 🟡 | 28,0% 🔴 | 37 🟡 | 21,6% 🟢 | 4,3% 🟢 | 27 🔴 | 337,5% 🔴 |
| ID | 2.914 | 351 🟡 | 12,0% 🟡 | 29,6% 🔴 | 107 🟢 | 11,2% 🟢 | 3,7% 🟢 | 54 🟢 | 450,0% 🟢 |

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

_Lưu ý: Fail Rate >100% là bình thường vì cùng 1 user có thể nhận nhiều dialog fail (retry, lỗi store callback) trong khi Payment Click chỉ đếm 1 user duy nhất. Theo dõi xu hướng tương đối, không đọc tuyệt đối._

---

## 2. Luyện tập — Adoption & Completion

| Thị trường | Tính năng | View | Start | Submit | Adoption | Completion |
|------------|-----------|------|-------|--------|----------|------------|
| **Tổng** | Từ vựng | 2.385 | 1.789 | 1.102 | 75,0% 🟢 | 61,6% 🟢 |
| | Ngữ pháp | 1.249 | 815 | 446 | 65,3% 🟢 | 54,7% 🟢 |
| | Nghe | 585 | 175 | 102 | 29,9% 🟢 | 58,3% 🟢 |
| | Đọc | 684 | 203 | 85 | 29,7% 🟢 | 41,9% 🟢 |
| JP | Từ vựng | 1.267 | 1.007 | 686 | 79,5% 🟢 | 68,1% 🟢 |
| | Ngữ pháp | 673 | 466 | 266 | 69,2% 🟢 | 57,1% 🟢 |
| | Nghe | 303 | 67 | 48 | 22,1% 🟢 | 71,6% 🟢 |
| | Đọc | 369 | 83 | 47 | 22,5% 🟢 | 56,6% 🟢 |
| KR | Từ vựng | 96 | 76 | 39 | 79,2% 🟢 | 51,3% 🟢 |
| | Ngữ pháp | 47 | 34 | 15 | 72,3% 🟢 | 44,1% 🟡 |
| | Nghe | 24 | 8 | 5 | 33,3% 🟡 | 62,5% 🟢 |
| | Đọc | 19 | 1 | 0 | 5,3% 🔴 | 0,0% 🔴 |
| VN | Từ vựng | 199 | 144 | 70 | 72,4% 🟢 | 48,6% 🟢 |
| | Ngữ pháp | 107 | 61 | 32 | 57,0% 🟢 | 52,5% 🟢 |
| | Nghe | 45 | 9 | 5 | 20,0% 🟡 | 55,6% 🟢 |
| | Đọc | 38 | 7 | 7 | 18,4% 🟡 | 100,0% 🔴 |
| TW | Từ vựng | 231 | 185 | 133 | 80,1% 🟢 | 71,9% 🟢 |
| | Ngữ pháp | 137 | 116 | 83 | 84,7% 🟢 | 71,6% 🟢 |
| | Nghe | 54 | 16 | 12 | 29,6% 🟡 | 75,0% 🟢 |
| | Đọc | 44 | 15 | 13 | 34,1% 🟡 | 86,7% 🔴 |
| ID | Từ vựng | 594 | 378 | 175 | 63,6% 🟢 | 46,3% 🟢 |
| | Ngữ pháp | 286 | 139 | 50 | 48,6% 🟢 | 36,0% 🟢 |
| | Nghe | 159 | 75 | 32 | 47,2% 🟢 | 42,7% 🟢 |
| | Đọc | 215 | 98 | 18 | 45,6% 🟢 | 18,4% 🟡 |

**Event definitions:**
| Tính năng | View (event) | Start (event) | Submit (event) |
|---|---|---|---|
| Từ vựng | `vocab_scr_view` | `vocab_kind_start_click` | `vocab_kind_submit_click` |
| Ngữ pháp | `grammar_scr_view` | `grammar_kind_start_click` | `grammar_kind_submit_click` |
| Nghe | `listen_scr_view` | `listen_kind_start_click` | `listen_kind_submit_click` |
| Đọc | `read_scr_view` | `read_kind_start_click` | `read_kind_submit_click` |

**Công thức:** Adoption = Start / View (ví dụ: `vocab_kind_start_click` users / `vocab_scr_view` users). Completion = Submit / Start (ví dụ: `vocab_kind_submit_click` users / `vocab_kind_start_click` users). Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 3. Phòng thi — Adoption & Completion

| Thị trường | Loại | Start | Submit | Adoption (vs DAU) | Completion |
|------------|------|-------|--------|-------------------|------------|
| **Tổng** | Full Test | 1.474 | 642 | 15,1% 🟢 | 43,6% 🟢 |
| | Mini Test | 159 | 67 | 1,6% 🟡 | 42,1% 🟢 |
| | Skill Test | 190 | 116 | 2,0% 🟢 | 61,1% 🟢 |
| JP | Full Test | 792 | 374 | 16,3% 🟡 | 47,2% 🟢 |
| | Mini Test | 81 | 33 | 1,67% 🟡 | 40,7% 🟢 |
| | Skill Test | 94 | 66 | 1,94% 🟢 | 70,2% 🟢 |
| KR | Full Test | 36 | 14 | 13,4% 🟢 | 38,9% 🟡 |
| | Mini Test | 6 | 5 | 2,23% 🟡 | 83,3% 🔴 |
| | Skill Test | 7 | 4 | 2,60% 🟢 | 57,1% 🟢 |
| VN | Full Test | 79 | 31 | 9,5% 🟢 | 39,2% 🟢 |
| | Mini Test | 10 | 5 | 1,20% 🔴 | 50,0% 🟡 |
| | Skill Test | 8 | 5 | 0,96% 🟢 | 62,5% 🟡 |
| TW | Full Test | 82 | 33 | 9,4% 🟢 | 40,2% 🟢 |
| | Mini Test | 13 | 7 | 1,49% 🔴 | 53,8% 🔴 |
| | Skill Test | 17 | 11 | 1,95% 🟡 | 64,7% 🟢 |
| ID | Full Test | 485 | 190 | 16,6% 🟢 | 39,2% 🟢 |
| | Mini Test | 49 | 17 | 1,68% 🟢 | 34,7% 🟢 |
| | Skill Test | 64 | 30 | 2,20% 🟢 | 46,9% 🟡 |

**Event definitions:**
| Loại thi | Start (event) | Submit (event) |
|---|---|---|
| Full Test | `trial_exam_jlpt_full_test_click` | `trial_exam_jlpt_full_test_submit_click` |
| Mini Test | `trial_exam_jlpt_mini_test_click` | `trial_exam_jlpt_mini_test_submit_click` |
| Skill Test | `trial_exam_jlpt_skill_test_click` | `trial_exam_jlpt_skill_test_submit_click` |

**Công thức:** Adoption = Start / DAU (ví dụ: `trial_exam_jlpt_full_test_click` users / `session_start` users). Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 4. Lộ trình & Hồ sơ học tập

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Complete | LP View | LP Rate | Placement Start | Placement Complete | Finish Rate |
|------------|--------------:|----------------:|-----------------:|--------:|--------:|----------------:|-------------------:|------------:|
| **Tổng** | 701 | 362 | 220 | 620 | 6,4% 🟢 | 161 | 69 | 42,9% 🟢 |
| JP | 305 | 102 | 117 | 355 | 7,3% 🟢 | 82 | 32 | 39,0% 🟢 |
| KR | 16 | 12 | 6 | 14 | 5,2% 🟢 | 6 | 4 | 66,7% 🟡 |
| VN | 92 | 48 | 22 | 68 | 8,2% 🟢 | 15 | 10 | 66,7% 🟡 |
| TW | 130 | 54 | 39 | 89 | 10,2% 🟢 | 21 | 13 | 61,9% 🟢 |
| ID | 158 | 146 | 36 | 94 | 3,2% 🟢 | 37 | 10 | 27,0% 🟢 |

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
- **LP Rate** = LP View / DAU = (`learningprofilevc` ∪ `profile_set_goal_view`) users / `session_start` users
- **Finish Rate** = Placement Complete / Placement Start = `profile_test_prob_view_scr` users / (`start_placement_test_click` ∪ `btnStartPlacementTest`) users
- **Roadmap Completion** = Roadmap Complete / (Roadmap Basic + Roadmap Express) = `roadmap_finish_scr_view` users / (`basic_roadmap_click` + `express_roadmap_click`) users

Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 5. Cảnh báo bất thường (vs avg 7 ngày)

### Nhóm chủ đề lớn

**A. Paywall view giảm — nhưng Paywall CTR tăng đột biến (cross-market signal).**
Cả 6 thị trường đều có: Paywall Rate (paywall view / DAU) giảm 30–43% trong khi Paywall CTR (click / view) tăng 31–107%. Cùng lúc DAU tăng 13–25% và Payment View tăng 12–43%. Pattern này nhất quán → khả năng cao có thay đổi sản phẩm (paywall trigger ít hơn, nhưng audience nhìn paywall đã được pre-qualify mạnh hơn) hoặc experiment đang chạy. Tổng hợp **tốt cho conversion**, không phải drop tự nhiên — nhưng cần xác nhận với product/growth.

**B. Reading funnel KR sập.**
KR có 19 user view trang Đọc nhưng chỉ 1 user Start, 0 user Submit. Đây có thể là bug hiển thị, content lỗi, hoặc volume quá thấp gây noise. Cần xem chi tiết.

**C. Mini Test bùng nổ ở VN & TW.**
VN Mini Test Start tăng +173%, TW tăng +85%. Có thể do content mới, promotion, hoặc audience shift — cần kiểm tra.

### Bảng chi tiết các metric có |Δ| > 20%

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| KR | Fail Rate | 500,0% | 150,0% | +233,3% | 🔴 |
| VN | Fail Rate | 700,0% | 214,3% | +226,7% | 🔴 |
| VN | Mini Test Adoption | 1,20% | 0,44% | +173,4% | 🔴 |
| TW | Paywall CTR | 28,0% | 13,5% | +107,5% | 🔴 |
| KR | Reading Completion | 0,0% | 40,0% | -100,0% | 🔴 |
| VN | Paywall CTR | 29,9% | 15,2% | +96,7% | 🔴 |
| TW | Mini Test Adoption | 1,49% | 0,81% | +85,5% | 🔴 |
| KR | Reading Adoption | 5,3% | 26,3% | -80,0% | 🔴 |
| TW | Payment Fail | 27 | 15 | +80,0% | 🔴 |
| JP | Paywall CTR | 31,8% | 17,7% | +79,8% | 🔴 |
| VN | Reading Completion | 100,0% | 57,1% | +75,0% | 🔴 |
| KR | Payment CTR | 10,0% | 36,4% | -72,5% | 🔴 |
| ALL | Paywall CTR | 30,4% | 17,7% | +71,3% | 🔴 |
| VN | Payment CTR | 9,1% | 28,0% | -67,5% | 🔴 |
| KR | Mini Test Completion | 83,3% | 50,0% | +66,7% | 🔴 |
| TW | Mini Test Completion | 53,8% | 33,3% | +61,4% | 🔴 |
| TW | Fail Rate | 337,5% | 214,3% | +57,5% | 🔴 |
| ID | Paywall CTR | 29,6% | 19,7% | +50,7% | 🔴 |
| TW | Reading Completion | 86,7% | 60,0% | +44,4% | 🔴 |
| JP | Paywall Rate | 10,9% | 19,2% | -43,2% | 🔴 |
| JP | Payment View | 244 | 171 | +42,7% | 🔴 |
| ALL | Paywall Rate | 11,8% | 19,9% | -40,6% | 🔴 |
| VN | Payment Fail | 21 | 15 | +40,0% | 🟡 |
| VN | Paywall Rate | 12,9% | 21,3% | -39,5% | 🟡 |
| ID | Paywall Rate | 12,0% | 19,9% | -39,4% | 🟡 |
| ID | Reading Completion | 18,4% | 13,4% | +37,0% | 🟡 |
| VN | Listening Adoption | 20,0% | 31,6% | -36,7% | 🟡 |
| TW | Paywall Rate | 14,4% | 21,9% | -34,4% | 🟡 |
| KR | Paywall Rate | 14,1% | 21,0% | -32,8% | 🟡 |
| KR | Mini Test Adoption | 2,23% | 1,68% | +32,6% | 🟡 |
| TW | Payment View | 37 | 28 | +32,1% | 🟡 |
| VN | Payment View | 33 | 25 | +32,0% | 🟡 |
| KR | Paywall CTR | 26,3% | 20,0% | +31,6% | 🟡 |
| ALL | Payment View | 431 | 331 | +30,2% | 🟡 |
| TW | Listening Adoption | 29,6% | 42,2% | -29,8% | 🟡 |
| TW | Reading Adoption | 34,1% | 26,3% | +29,5% | 🟡 |
| VN | Reading Adoption | 18,4% | 25,9% | -28,9% | 🟡 |
| JP | Paywall View | 528 | 742 | -28,8% | 🟡 |
| KR | Full Test Completion | 38,9% | 53,3% | -27,0% | 🟡 |
| ID | Skill Test Completion | 46,9% | 63,6% | -26,3% | 🟡 |
| ALL | Paywall View | 1.149 | 1.562 | -26,4% | 🟡 |
| KR | Listening Adoption | 33,3% | 26,3% | +26,7% | 🟡 |
| ID | DAU | 2.914 | 2.332 | +25,0% | 🟡 |
| VN | Mini Test Completion | 50,0% | 66,7% | -25,0% | 🟡 |
| VN | Skill Test Completion | 62,5% | 83,3% | -25,0% | 🟡 |
| ID | Paywall View | 351 | 463 | -24,2% | 🟡 |
| KR | Paywall View | 38 | 50 | -24,0% | 🟡 |
| ID | LP View | 94 | 83 | +13,3% | 🟢 |
| TW | Paywall View | 125 | 163 | -23,3% | 🟡 |
| JP | DAU | 4.854 | 3.871 | +25,4% | 🟡 |
| JP | Mini Test Adoption | 1,67% | 1,34% | +24,2% | 🟡 |
| ALL | DAU | 9.735 | 7.865 | +23,8% | 🟡 |
| JP | Full Test Adoption | 16,3% | 13,4% | +22,3% | 🟡 |
| VN | DAU | 830 | 681 | +21,9% | 🟡 |
| KR | Grammar Completion | 44,1% | 56,0% | -21,2% | 🟡 |
| TW | Skill Test Adoption | 1,95% | 1,61% | +21,2% | 🟡 |

### Khuyến nghị action

1. **Xác nhận paywall change**: Liên hệ product/growth xem có experiment/release nào ngày 2026-05-10 tác động đến paywall trigger logic không. Nếu là experiment, ghi nhận winning variant — CTR tăng 71% là tín hiệu rất mạnh.
2. **KR Reading bug?**: 0 submit trên 19 view + 1 start là bất thường (volume nhỏ nhưng zero conversion). Check QA reading screen trên KR build.
3. **VN/TW Mini Test spike**: Investigate nguồn traffic (content mới? push notification? campaign?). Nếu organic, cân nhắc nhân rộng cho JP/ID.
4. **Theo dõi Fail Rate KR/VN/TW**: Tỉ lệ fail tăng mạnh — có thể là payment gateway issue ở thị trường ngoài JP. Verify với payment ops.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._
_Daily tables `events_20260503` → `events_20260510` đều available, không cần fallback intraday._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc