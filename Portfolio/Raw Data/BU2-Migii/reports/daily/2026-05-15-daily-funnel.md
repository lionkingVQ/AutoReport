# Migii JLPT — Báo cáo Daily Funnel — 2026-05-15

**Ngày tạo:** 2026-05-16 08:03 | **Data ngày:** 2026-05-15 | **Nguồn:** GA4 BigQuery | **Platforms:** iOS + Android
**Baseline so sánh:** Avg 7 ngày (2026-05-07 → 2026-05-13) + Ngày trước D-1 (2026-05-14)

> Flag trong section 1–4 dựa trên so sánh vs avg 7d. Section 5 chia 2 phần: 5a vs avg 7d, 5b vs D-1.
> Lưu ý: Cả ngày 2026-05-15 và 2026-05-14 chỉ có `events_intraday_*` (daily export chưa xuất). 2026-05-13 trong baseline cũng dùng intraday. Các ngày còn lại của baseline dùng daily table chuẩn.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-----------|
| **Tổng** | 10.571 | 1.544 | 14,6% 🟡 | 22,8% 🟡 | 427 | 22,2% 🟢 | 4,0% 🟢 | 236 | 248,4% 🟢 |
| JP | 5.205 | 689 | 13,2% 🟡 | 22,2% 🟡 | 199 | 27,6% 🟢 | 3,8% 🟢 | 110 | 200,0% 🟢 |
| KR | 281 | 37 | 13,2% 🟡 | 24,3% 🟢 | 11 | 27,3% 🟢 | 3,9% 🟢 | 4 | 133,3% 🟢 |
| VN | 996 | 174 | 17,5% 🟢 | 25,9% 🔴 | 50 | 20,0% 🟢 | 5,0% 🟡 | 33 | 330,0% 🟢 |
| TW | 906 | 144 | 15,9% 🟡 | 16,7% 🟡 | 33 | 15,2% 🔴 | 3,6% 🟢 | 17 | 340,0% 🔴 |
| ID | 3.184 | 501 | 15,7% 🟢 | 24,2% 🟡 | 134 | 16,4% 🟢 | 4,2% 🟢 | 72 | 327,3% 🟡 |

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
| **Tổng** | Từ vựng | 2.513 | 1.877 | 1.197 | 74,7% 🟢 | 63,8% 🟢 |
| | Ngữ pháp | 1.268 | 825 | 513 | 65,1% 🟢 | 62,2% 🟢 |
| | Nghe | 622 | 192 | 114 | 30,9% 🟢 | 59,4% 🟢 |
| | Đọc | 641 | 195 | 77 | 30,4% 🟢 | 39,5% 🟢 |
| JP | Từ vựng | 1.336 | 1.089 | 749 | 81,5% 🟢 | 68,8% 🟢 |
| | Ngữ pháp | 689 | 488 | 310 | 70,8% 🟢 | 63,5% 🟢 |
| | Nghe | 338 | 87 | 55 | 25,7% 🟢 | 63,2% 🟢 |
| | Đọc | 355 | 86 | 47 | 24,2% 🟢 | 54,7% 🟢 |
| KR | Từ vựng | 77 | 60 | 37 | 77,9% 🟢 | 61,7% 🟢 |
| | Ngữ pháp | 39 | 30 | 14 | 76,9% 🟢 | 46,7% 🟢 |
| | Nghe | 16 | 3 | 3 | 18,8% 🟡 | 100,0% 🔴 |
| | Đọc | 14 | 4 | 3 | 28,6% 🔴 | 75,0% 🟡 |
| VN | Từ vựng | 229 | 165 | 86 | 72,1% 🟢 | 52,1% 🟢 |
| | Ngữ pháp | 102 | 54 | 29 | 52,9% 🟢 | 53,7% 🟢 |
| | Nghe | 52 | 12 | 8 | 23,1% 🟡 | 66,7% 🟢 |
| | Đọc | 41 | 12 | 6 | 29,3% 🟡 | 50,0% 🟡 |
| TW | Từ vựng | 218 | 171 | 135 | 78,4% 🟢 | 78,9% 🟢 |
| | Ngữ pháp | 172 | 131 | 91 | 76,2% 🟢 | 69,5% 🟢 |
| | Nghe | 68 | 25 | 20 | 36,8% 🟢 | 80,0% 🟢 |
| | Đọc | 41 | 14 | 7 | 34,1% 🟢 | 50,0% 🟢 |
| ID | Từ vựng | 653 | 392 | 190 | 60,0% 🟢 | 48,5% 🟢 |
| | Ngữ pháp | 267 | 122 | 69 | 45,7% 🟢 | 56,6% 🟡 |
| | Nghe | 148 | 65 | 28 | 43,9% 🟢 | 43,1% 🟢 |
| | Đọc | 190 | 79 | 14 | 41,6% 🟢 | 17,7% 🟡 |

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
| **Tổng** | Full Test | 1.428 | 626 | 13,5% 🟢 | 43,8% 🟢 |
| | Mini Test | 142 | 68 | 1,3% 🟢 | 47,9% 🟢 |
| | Skill Test | 184 | 122 | 1,7% 🟢 | 66,3% 🟢 |
| JP | Full Test | 651 | 309 | 12,5% 🟢 | 47,5% 🟢 |
| | Mini Test | 69 | 33 | 1,3% 🟢 | 47,8% 🟢 |
| | Skill Test | 91 | 61 | 1,7% 🟢 | 67,0% 🟢 |
| KR | Full Test | 31 | 14 | 11,0% 🟢 | 45,2% 🟢 |
| | Mini Test | 3 | 2 | 1,1% 🔴 | 66,7% 🟡 |
| | Skill Test | 3 | 1 | 1,1% 🔴 | 33,3% 🔴 |
| VN | Full Test | 106 | 46 | 10,6% 🟢 | 43,4% 🟢 |
| | Mini Test | 10 | 5 | 1,0% 🔴 | 50,0% 🟢 |
| | Skill Test | 14 | 12 | 1,4% 🔴 | 85,7% 🟢 |
| TW | Full Test | 94 | 42 | 10,4% 🟢 | 44,7% 🟢 |
| | Mini Test | 8 | 4 | 0,9% 🟡 | 50,0% 🟢 |
| | Skill Test | 15 | 12 | 1,7% 🟢 | 80,0% 🟢 |
| ID | Full Test | 546 | 215 | 17,1% 🟢 | 39,4% 🟢 |
| | Mini Test | 52 | 24 | 1,6% 🟢 | 46,2% 🟢 |
| | Skill Test | 61 | 36 | 1,9% 🟢 | 59,0% 🟢 |

**Event definitions:**
| Loại thi | Start (event) | Submit (event) |
|---|---|---|
| Full Test | `trial_exam_jlpt_full_test_click` | `trial_exam_jlpt_full_test_submit_click` |
| Mini Test | `trial_exam_jlpt_mini_test_click` | `trial_exam_jlpt_mini_test_submit_click` |
| Skill Test | `trial_exam_jlpt_skill_test_click` | `trial_exam_jlpt_skill_test_submit_click` |

**Công thức:** Adoption = Start / DAU. Completion = Submit / Start. Tất cả đếm COUNT(DISTINCT user_pseudo_id).

---

## 4. Lộ trình & Hồ sơ học tập

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Complete | Roadmap Completion | LP View | LP Rate | Placement Start | Placement Complete | Start Rate | Finish Rate |
|------------|--------------|----------------|-----------------|--------------------|---------|---------|----------------|-------------------|------------|-------------|
| **Tổng** | 645 | 337 | 184 | 18,7% 🟢 | 616 | 5,8% 🟢 | 156 | 48 | 25,3% 🟢 | 30,8% 🟢 |
| JP | 236 | 83 | 64 | 20,1% 🟡 | 338 | 6,5% 🟢 | 76 | 16 | 22,5% 🟢 | 21,1% 🟡 |
| KR | 26 | 19 | 12 | 26,7% 🟢 | 17 | 6,0% 🟢 | 10 | 4 | 58,8% 🟡 | 40,0% 🟢 |
| VN | 97 | 53 | 31 | 20,7% 🟢 | 77 | 7,7% 🟢 | 12 | 9 | 15,6% 🟡 | 75,0% 🔴 |
| TW | 123 | 36 | 37 | 23,3% 🟢 | 75 | 8,3% 🟢 | 19 | 12 | 25,3% 🟢 | 63,2% 🟡 |
| ID | 163 | 146 | 40 | 12,9% 🟢 | 109 | 3,4% 🟢 | 39 | 7 | 35,8% 🟢 | 17,9% 🟡 |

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
- **Start Rate** = Placement Start / LP View
- **Finish Rate** = Placement Complete / Placement Start
- **Roadmap Completion** = Roadmap Complete / (Roadmap Basic + Roadmap Express)

---

## 5a. Cảnh báo bất thường vs avg 7 ngày (2026-05-07 → 2026-05-13)

### 🔴 Nghiêm trọng (>40% deviation)
| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| KR | Listen Completion | 100,0% | 62,5% | +60,0% (tích cực, n=3) | 🔴 |
| KR | Skill Test Adoption | 1,1% | 2,5% | −56,0% (n=3) | 🔴 |
| VN | Paywall CTR | 25,9% | 16,8% | +54,2% (tích cực) | 🔴 |
| TW | Fail Rate | 340,0% | 220,0% | +54,5% | 🔴 |
| KR | Skill Test Completion | 33,3% | 62,5% | −46,7% (n=3) | 🔴 |
| TW | Payment CTR | 15,2% | 27,0% | −43,7% | 🔴 |
| KR | Read Adoption | 28,6% | 20,0% | +43,0% (tích cực, n=4) | 🔴 |
| KR | Mini Test Adoption | 1,1% | 1,9% | −42,1% (n=3) | 🔴 |

### 🟡 Cảnh báo (20–40% deviation)
| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Status |
|------------|--------|---------|--------|-----|--------|
| KR | Listen Adoption | 18,8% | 30,8% | −39,0% (n=3) | 🟡 |
| JP | Placement Finish Rate | 21,1% | 33,7% | −37,4% | 🟡 |
| ID | Grammar Completion | 56,6% | 42,4% | +33,5% (tích cực) | 🟡 |
| KR | Mini Test Completion | 66,7% | 50,0% | +33,4% (tích cực, n=3) | 🟡 |
| VN | Read Adoption | 29,3% | 22,0% | +33,2% (tích cực) | 🟡 |
| JP | Paywall Rate | 13,2% | 19,4% | −32,0% | 🟡 |
| ID | Placement Finish Rate | 17,9% | 25,6% | −30,1% | 🟡 |
| KR | Paywall Rate | 13,2% | 18,3% | −27,9% | 🟡 |
| JP | Paywall CTR | 22,2% | 17,4% | +27,6% (tích cực) | 🟡 |
| TW | Placement Finish Rate | 63,2% | 50,0% | +26,4% (tích cực) | 🟡 |
| JP | Roadmap Completion | 20,1% | 27,3% | −26,4% | 🟡 |
| ALL | Paywall Rate | 14,6% | 19,6% | −25,5% | 🟡 |
| ID | Fail Rate | 327,3% | 438,9% | −25,4% (tích cực) | 🟡 |
| KR | Read Completion | 75,0% | 60,0% | +25,0% (tích cực, n=4) | 🟡 |
| VN | Read Completion | 50,0% | 66,7% | −25,0% | 🟡 |
| KR | Placement Start Rate | 58,8% | 47,1% | +24,8% (tích cực) | 🟡 |
| TW | Paywall Rate | 15,9% | 20,9% | −23,9% | 🟡 |
| ID | Paywall CTR | 24,2% | 19,8% | +22,2% (tích cực) | 🟡 |
| TW | Paywall CTR | 16,7% | 13,8% | +21,0% (tích cực) | 🟡 |
| VN | Listen Adoption | 23,1% | 29,1% | −20,6% | 🟡 |
| VN | Payment Rate | 5,0% | 3,7% | +35,1% (tích cực) | 🟡 |

---

## 5b. So sánh ngày trước (DoD vs 2026-05-14)

### 🔴 Nghiêm trọng (>40% deviation)
| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| TW | Fail Rate | 340,0% | 133,3% | +155,1% | 🔴 |
| TW | Payment CTR | 15,2% | 33,3% | −54,4% (n=5) | 🔴 |
| VN | Fail Rate | 330,0% | 222,2% | +48,5% | 🔴 |
| TW | Paywall CTR | 16,7% | 11,5% | +45,2% (tích cực) | 🔴 |
| ID | Fail Rate | 327,3% | 546,7% | −40,1% (tích cực) | 🔴 |

### 🟡 Cảnh báo (20–40% deviation)
| Thị trường | Metric | Hôm qua | D-1 | Δ% | Status |
|------------|--------|---------|-----|-----|--------|
| ID | Payment CTR | 16,4% | 12,0% | +36,7% (tích cực) | 🟡 |
| TW | Payment Rate | 3,6% | 2,7% | +33,3% (tích cực) | 🟡 |
| VN | Paywall Rate | 17,5% | 13,2% | +32,6% (tích cực) | 🟡 |
| KR | Payment CTR | 27,3% | 36,4% | −25,0% (n=3) | 🟡 |
| JP | Paywall Rate | 13,2% | 10,7% | +23,4% (tích cực) | 🟡 |
| TW | Paywall Rate | 15,9% | 13,1% | +21,4% (tích cực) | 🟡 |
| KR | Paywall CTR | 24,3% | 20,0% | +21,5% (tích cực, n=9) | 🟡 |

### Pattern DoD nổi bật
- **TW payment funnel rung lắc mạnh**: Fail Rate vọt +155% DoD và +54% vs 7d cùng lúc → đây không phải noise, có khả năng sự cố cổng thanh toán hoặc bug hiển thị dialog fail trên TW (Android-heavy). Payment CTR cùng lúc rớt 54% DoD (5/33 users) — sample nhỏ nên tỉ lệ rất nhạy, nhưng đặt cạnh fail spike thì đáng nghi → cần kiểm tra logs payment store/bank trên TW.
- **Fail Rate VN cũng tăng +48% DoD** (20→33 users) trong khi 7d ổn → có thể cùng nguyên nhân với TW nếu là sự cố platform-side, hoặc do retry behavior tự nhiên — cần theo dõi 1-2 ngày tới.
- **Paywall Rate giảm broad-based vs 7d** (ALL −25%, JP −32%, KR −28%, TW −24%) nhưng DoD lại **tăng** ở JP/VN/TW (+21–33%) → drift xảy ra trước D-1; hôm qua bắt đầu hồi phục so với D-1 nhưng vẫn dưới baseline đầu tuần. Có thể do campaign/notification đẩy paywall mạnh ngày 2026-05-07 → 2026-05-10 đã kết thúc.
- **KR sample size siêu nhỏ** (DAU 281, một số bucket chỉ 3 user) → toàn bộ flag 🔴 ở KR (Listen/Read/Skill/Mini Test) chỉ phản ánh dao động ngẫu nhiên, KHÔNG kết luận được. Skip khi ưu tiên insight; chỉ giữ để bookkeeping.
- **ID Fail Rate giảm −40% DoD và −25% vs 7d** → tín hiệu tích cực, payment dialog fail trên ID (Android-heavy) đang giảm tải sau khi đạt đỉnh trước đó.

---

### Insight nhanh

**Pattern lớn nhất hôm qua**: Paywall View giảm trên diện rộng so với baseline 7d (ALL −28%, JP −36%, TW −31%), nhưng downstream funnel (Payment View, Payment Rate) gần như không đổi → kết luận: lượng impression paywall ít hơn nhưng quality cao hơn (Paywall CTR ALL tăng +28% vs 7d, JP +28%, TW +21%, ID +22%, VN +54%). Có thể campaign/push notification trigger paywall trong tuần trước đã hết liều — không phải vấn đề product.

**Drift 7d vs đột biến DoD**:
- **Drift dài hạn**: Paywall Rate giảm broad (đang ổn định ở mức thấp hơn baseline, không tiếp tục xấu đi DoD).
- **Đột biến gần đây**: TW Payment Fail Rate tăng +155% DoD — đây là cảnh báo thực sự cần action. Sample tuy chỉ 17 user fail trên TW nhưng pattern đột ngột (133% → 340%) trong khi 7d avg cũng đã cao (220%) gợi ý vấn đề leo thang, không phải noise.
- **JP Placement Finish Rate −37% vs 7d** (21,1% so với 33,7%) → user JP bắt đầu placement test nhưng bỏ giữa chừng nhiều hơn — cần kiểm tra UX/độ dài bài test JP.

**Action items**:
1. **Tech/Payment team**: Pull logs `dialog_payment_fail_scr_view` trên TW ngày 2026-05-15 (Android subdivide theo `premium_payment_store_click` vs `premium_payment_bank_click`) → xác nhận xem fail là store-side hay bank-side. Nếu store-side → liên hệ Google Play TW.
2. **Product JP**: Review funnel placement test (số câu, thời lượng, abandon point) — Finish Rate đã rớt từ 33,7% xuống 21,1%.
3. **Marketing**: Xác nhận có campaign paywall push nào kết thúc tuần trước (2026-05-07 → 2026-05-10) làm baseline paywall_view cao bất thường — nếu có thì drift hiện tại là expected, không cần action.

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc