# Migii JLPT — Báo cáo Daily Funnel — 2026-05-17

**Ngày tạo:** 2026-05-18 | **Data ngày:** 2026-05-17 | **Nguồn:** GA4 BigQuery | **Platforms:** iOS + Android
**Baseline so sánh:** Avg 7 ngày (2026-05-09 → 2026-05-15) + Ngày trước D-1 (2026-05-16)

> Flag trong section 1-4 dựa trên so sánh vs avg 7d. Section 5 chia 2 phần: 5a vs avg 7d, 5b vs D-1.
> Lưu ý: Ngày báo cáo 2026-05-17 chỉ có `events_intraday_*` (BQ daily export lag). 7d baseline UNION daily (05-09 → 05-12) + intraday (05-13 → 05-15).

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment Rate | Payment Fail | Fail/View |
|------------|-----|-------------|-------------|-------------|-------------|-------------|-------------|----------|
| **Tổng** | 10,852 | 1,176 | **10.8%** 🔴 | 26.8% | 391 | 3.6% | 217 | 55.5% |
| JP | 5,283 | 452 | **8.6%** 🔴 | 30.3% | 191 | 3.6% | 105 | 55.0% |
| KR | 329 | 35 | **10.6%** 🔴 | 25.7% | 10 | 3.0% | 4 | 40.0% |
| VN | 1,064 | 131 | **12.3%** 🔴 | 22.1% | 35 | 3.3% | 20 | 57.1% |
| TW | 996 | 133 | **13.4%** 🟡 | 18.0% | 31 | 3.1% | 19 | 61.3% |
| ID | 3,183 | 425 | **13.3%** 🟡 | 27.3% | 124 | 3.9% | 69 | 55.6% |

**Baseline so sánh (ALL):**
| Metric | Hôm qua (17/5) | D-1 (16/5) | 7d Avg | vs D-1 | vs 7d |
|--------|---------------|-----------|--------|--------|-------|
| DAU | 10,852 | 10,604 | 10,965 | +2.3% | -1.0% |
| Paywall View | 1,176 | 1,136 | 2,207 | +3.5% 🟢 | -46.7% 🔴 |
| Paywall Rate | 10.8% | 10.7% | 20.1% | +0.1pp 🟢 | -9.3pp 🔴 |
| Paywall CTR | 26.8% | 25.8% | 17.4% | +1.0pp 🟢 | +9.4pp 🟢 |
| Payment View | 391 | 377 | 466 | +3.7% 🟢 | -16.1% 🟢 |

> 🔴 **Paywall Rate giảm sâu vs 7d nhưng ổn định DoD** — drift bắt đầu từ ~05-13, không phải hôm qua. Paywall CTR tăng mạnh (+54% vs 7d) — ít impression hơn nhưng quality cao hơn. Cần xác nhận trigger paywall có thay đổi không.

**Event definitions:**
| Cột | Event GA4 | Công thức |
|-----|-----------|-----------|
| Paywall Rate | `premium_scr_view` | COUNT(DISTINCT user_pseudo_id) / DAU |
| Paywall CTR | `premium_package_click` | COUNT(DISTINCT) / Paywall View |
| Payment Rate | `premium_payment_scr_view` | COUNT(DISTINCT) / DAU |
| Payment Fail | `dialog_payment_fail_scr_view` | COUNT(DISTINCT) |
| Fail/View | — | Payment Fail / Payment View |

---

## 2. Luyện tập — Adoption & Completion

**Công thức:**
- **Section Conv** = Start / View — hiệu quả trong section (user vào rồi có thực hành không)
- **DAU Adoption** = Start / DAU — mức độ penetration toàn app
- **Completion** = Submit / Start
- Tất cả đếm `COUNT(DISTINCT user_pseudo_id)`

**Event definitions:**
| Tính năng | View | Start | Submit |
|-----------|------|-------|--------|
| Từ vựng | `vocab_scr_view` | `vocab_kind_start_click` | `vocab_kind_submit_click` |
| Ngữ pháp | `grammar_scr_view` | `grammar_kind_start_click` | `grammar_kind_submit_click` |
| Nghe | `listen_scr_view` | `listen_kind_start_click` | `listen_kind_submit_click` |
| Đọc | `read_scr_view` | `read_kind_start_click` | `read_kind_submit_click` |

| Thị trường | Tính năng | View | Start | Submit | Section Conv | DAU Adoption | Completion |
|------------|-----------|------|-------|--------|-------------|-------------|-----------|
| **Tổng** | Từ vựng | 2,965 | 1,819 | 1,157 | 61.4% 🟢 | 16.8% 🟢 | 63.6% 🟢 |
| **Tổng** | Ngữ pháp | 1,232 | 849 | 487 | 68.9% 🟢 | 7.8% 🟢 | 57.4% 🟢 |
| **Tổng** | Nghe | 610 | 191 | 112 | 31.3% 🟢 | 1.8% 🟢 | 58.6% 🟢 |
| **Tổng** | Đọc | 659 | 202 | 69 | 30.7% 🟢 | 1.9% 🟢 | 34.2% 🟢 |
| JP | Từ vựng | 1,498 | 994 | 682 | 66.4% 🟢 | 18.8% 🟢 | 68.6% 🟢 |
| JP | Ngữ pháp | 640 | 504 | 298 | 78.8% 🟢 | 9.5% 🟢 | 59.1% 🟢 |
| JP | Nghe | 309 | 74 | 52 | 23.9% 🟢 | 1.4% 🟢 | 70.3% 🟢 |
| JP | Đọc | 329 | 78 | 39 | 23.7% 🟢 | 1.5% 🟢 | 50.0% 🟢 |
| KR | Từ vựng | 133 | 88 | 54 | 66.2% 🟢 | 26.7% 🟢 | 61.4% 🟢 |
| KR | Ngữ pháp | 43 | 33 | 20 | 76.7% 🟢 | 10.0% 🟢 | 60.6% 🟢 |
| KR | Nghe | 27 | 10 | 6 | 37.0% 🟢 | 3.0% 🟢 | 60.0% 🟢 |
| KR | Đọc | 30 | 11 | 5 | 36.7% 🟢 | 3.3% 🟢 | 45.5% 🟢 |
| VN | Từ vựng | 278 | 172 | 91 | 61.9% 🟢 | 16.2% 🟢 | 52.9% 🟢 |
| VN | Ngữ pháp | 92 | 54 | 29 | 58.7% 🟢 | 5.1% 🟢 | 53.7% 🟢 |
| VN | Nghe | 57 | 10 | 8 | 17.5% 🟡 | 0.9% 🟢 | 80.0% 🟢 |
| VN | Đọc | 46 | 10 | 3 | 21.7% 🟢 | 0.9% 🟢 | 30.0% 🟡 |
| TW | Từ vựng | 311 | 183 | 145 | 58.8% 🟢 | 18.4% 🟢 | 79.2% 🟢 |
| TW | Ngữ pháp | 146 | 110 | 74 | 75.3% 🟢 | 11.0% 🟢 | 67.3% 🟢 |
| TW | Nghe | 61 | 24 | 18 | 39.3% 🟢 | 2.4% 🟢 | 75.0% 🟢 |
| TW | Đọc | 51 | 15 | 10 | 29.4% 🟢 | 1.5% 🟢 | 66.7% 🟢 |
| ID | Từ vựng | 746 | 383 | 186 | 51.3% 🟢 | 12.0% 🟢 | 48.6% 🟢 |
| ID | Ngữ pháp | 311 | 148 | 66 | 47.6% 🟢 | 4.6% 🟢 | 44.6% 🟢 |
| ID | Nghe | 156 | 74 | 28 | 47.4% 🟢 | 2.3% 🟢 | 37.8% 🟢 |
| ID | Đọc | 203 | 88 | 12 | 43.3% 🟢 | 2.8% 🟢 | 13.6% 🟡 |

**So sánh 7d avg (ALL markets):**
| Tính năng | View (7d) | Start (7d) | Section Conv (7d) | DAU Adoption (7d) |
|-----------|-----------|-----------|------------------|-----------------|
| Từ vựng | 2,598 | 1,950 | 75.1% | 17.8% |
| Ngữ pháp | 1,314 | 884 | 67.3% | 8.1% |
| Nghe | 635 | 210 | 33.1% | 1.9% |
| Đọc | 677 | 213 | 31.5% | 1.9% |

---

## 3. Phòng thi — Funnel & Activation

**Định nghĩa sự kiện:**
| Sự kiện | Mô tả |
|---------|-------|
| `trial_exam_scr_view` | Vào màn hình Phòng thi (entry toàn section) |
| `trial_exam_jlpt_*_scr_view` | Vào màn danh sách đề theo loại (full / mini / skill) |
| `trial_exam_jlpt_*_start_click` | **Xác nhận bắt đầu** làm bài (bấm Start sau khi đã chọn đề) |
| `trial_exam_jlpt_*_submit_click` | Nộp bài hoàn thành |
| `first_open` | Cài đặt và mở app lần đầu (GA4 auto-collected) |

> Phòng thi **không có** event screen_view riêng cho từng màn danh sách đề — section reach dùng `trial_exam_scr_view` (entry chung). Lưu ý: `*_click` (chọn card trong danh sách) ≠ `*_start_click` (xác nhận bắt đầu bài thi).

**Công thức:**
| Metric | Công thức | Ý nghĩa |
|--------|-----------|---------|
| Section Reach | exam_scr_view / DAU | % DAU vào section Phòng thi |
| Section Conv | start_click / type_scr_view | Trong số user xem ds đề loại đó, bao nhiêu % bắt đầu làm |
| DAU Adoption | start_click / DAU | Penetration toàn app |
| Completion | submit_click / start_click | Tỉ lệ hoàn thành sau khi bắt đầu |
| FO Activation | users có cả first_open VÀ start_click cùng ngày / first_open | Cohort JOIN — KHÔNG tính đơn giản start/first_open |

---

### Section Reach (trial_exam_scr_view / DAU)

| Thị trường | DAU | Exam Scr View | Section Reach | D-1 (16/5) | 7d Avg |
|------------|-----|--------------|--------------|-----------|--------|
| **Tổng** | 10,852 | 2,895 | **26.7%** 🟢 | 24.9% | 26.0% |
| JP | 5,283 | 1,292 | 24.5% | 22.4% | 24.3% |
| KR | 329 | 87 | 26.4% | 21.5% | 24.2% |
| VN | 1,064 | 271 | 25.5% | 22.9% | 23.3% |
| TW | 996 | 245 | 24.6% | 21.0% | 22.9% |
| ID | 3,183 | 1,001 | 31.5% | 30.8% | 30.9% |

---

### Đề thi đầy đủ (Full Test — `trial_exam_jlpt_full_test_*`)

| Thị trường | scr_view | start_click | submit | Section Conv | DAU Adoption | Completion | FO Activation |
|------------|----------|------------|--------|-------------|-------------|-----------|--------------|
| **Tổng** | 1,982 | 1,334 | 683 | **67.3%** 🟢 | **12.3%** 🟢 | **51.2%** 🟢 | **25.5%** |
| JP | 983 | 667 | 365 | 67.8% | 12.6% | 54.7% | 30.3% |
| KR | 53 | 34 | 16 | 64.2% | 10.3% | 47.1% | 23.3% |
| VN | 151 | 91 | 43 | 60.3% | 8.6% | 47.3% | 11.3% |
| TW | 169 | 80 | 46 | 47.3% | 8.0% | 57.5% | 21.7% |
| ID | 627 | 462 | 213 | 73.7% | 14.5% | 46.1% | 27.5% |

**vs D-1 (16/5):** scr=1,834 | start=1,210 | submit=638 → Conv=**66.0%** | Adoption=**11.4%** | Completion=**52.7%**
**vs 7d Avg:** scr=1,940 | start=1,301 | submit=669 → Conv=**67.1%** | Adoption=**11.9%** | Completion=**51.4%**

> FO Activation 25.5%: trong 1,696 user first_open hôm nay, 432 user đã làm ít nhất 1 đề full trong ngày đầu (cohort JOIN).

---

### Đề thi mini (Mini Test — `trial_exam_jlpt_mini_test_*`)

| Thị trường | scr_view | start_click | submit | Section Conv | DAU Adoption | Completion | FO Activation |
|------------|----------|------------|--------|-------------|-------------|-----------|--------------|
| **Tổng** | 473 | 124 | 71 | **26.2%** 🟢 | **1.1%** 🟢 | **57.3%** 🟢 | **1.8%** |
| JP | 225 | 67 | 40 | 29.8% | 1.3% | 59.7% | 2.3% |
| KR | 15 | 3 | 2 | 20.0% | 0.9% | 66.7% | 1.7% |
| VN | 41 | 9 | 4 | 22.0% | 0.8% | 44.4% | 0.8% |
| TW | 42 | 8 | 6 | 19.0% | 0.8% | 75.0% | 1.4% |
| ID | 150 | 37 | 19 | 24.7% | 1.2% | 51.4% | 1.7% |

**vs D-1 (16/5):** scr=447 | start=123 | submit=89 → Conv=**27.5%** | Adoption=**1.2%** | Completion=**72.4%** 🟡
**vs 7d Avg:** scr=471 | start=135 | submit=77 → Conv=**28.7%** | Adoption=**1.2%** | Completion=**57.0%**

> Mini Completion giảm từ 72.4% (D-1) xuống 57.3% — đáng theo dõi, có thể noise sample nhỏ (124 users).

---

### Luyện kỹ năng (Skill Test — `trial_exam_jlpt_skill_test_*`)

| Thị trường | scr_view | start_click | submit | Section Conv | DAU Adoption | Completion | FO Activation |
|------------|----------|------------|--------|-------------|-------------|-----------|--------------|
| **Tổng** | 398 | 185 | 147 | **46.5%** 🟢 | **1.7%** 🟢 | **79.5%** 🟢 | **2.9%** |
| JP | 187 | 88 | 75 | 47.1% | 1.7% | 85.2% | 3.3% |
| KR | 13 | 7 | 5 | 53.8% | 2.1% | 71.4% | 5.0% |
| VN | 32 | 14 | 11 | 43.8% | 1.3% | 78.6% | 1.6% |
| TW | 39 | 14 | 13 | 35.9% | 1.4% | 92.9% | 0.7% |
| ID | 127 | 62 | 43 | 48.8% | 1.9% | 69.4% | 3.4% |

**vs D-1 (16/5):** scr=379 | start=174 | submit=128 → Conv=**45.9%** | Adoption=**1.6%** | Completion=**73.6%**
**vs 7d Avg:** scr=390 | start=178 | submit=131 → Conv=**45.6%** | Adoption=**1.6%** | Completion=**73.6%**

> Skill Test ổn định hoàn toàn (DoD lẫn 7d). Completion 79.5% cao nhất trong 3 loại thi.

---

## 4a. Hồ sơ học tập — LP Placement Test Funnel

Funnel đo luồng user làm bài test đánh giá trình độ (Placement Test) trong Hồ sơ học tập.
Tất cả metric dùng **cohort same-day** — chỉ đếm user fire event trong cùng ngày, tránh re-view artifact.

| Thị trường | LP View | Goal Set | Placement Start | Quiz Progress | Placement Complete | Goal Rate | Start Rate | Completion Rate |
|------------|---------|----------|----------------|--------------|-------------------|-----------|------------|-----------------|
| **Tổng** | 983 ⚠️ | 501 ⚠️ | 145 ✅ | 32 | **35** | 51.0% ⚠️ | 14.8% ⚠️ | **24.1%** ✅ |
| JP | 518 ⚠️ | 254 ⚠️ | 68 ✅ | 16 | **18** | 49.0% ⚠️ | 13.1% ⚠️ | **26.5%** ✅ |
| KR | 28 | 16 | 4 | 1 | **1** | 57.1% | 14.3% | **25.0%** |
| VN | 113 ⚠️ | 59 ⚠️ | 14 ✅ | 3 | **4** | 52.2% ⚠️ | 12.4% ⚠️ | **28.6%** ✅ |
| TW | 163 ⚠️ | 86 ⚠️ | 15 ✅ | 7 | **7** | 52.8% ⚠️ | 9.2% ⚠️ | **46.7%** ✅ |
| ID | 161 ⚠️ | 86 ⚠️ | 44 ✅ | 5 | **5** | 53.4% ⚠️ | 27.3% | **11.4%** ✅ |

> ⚠️ = metric bị iOS 6.0.1 artifact inflate (xem Section 6.2). ✅ = metric sạch, đáng tin.

**Event definitions:**
| Cột | Event GA4 | Cách đếm |
|-----|-----------|----------|
| LP View | `learningprofilevc` (iOS) OR `profile_set_goal_view` (Android) | COUNT DISTINCT UNION |
| Goal Set | `profile_set_goal_next_click` | User advance qua bước đặt mục tiêu |
| Placement Start | `start_placement_test_click` OR `btnStartPlacementTest` | User bấm bắt đầu bài test đánh giá |
| Quiz Progress | `profile_test_next_click` | User trả lời câu hỏi trong bài test — **cohort**: chỉ đếm user cũng có Start cùng ngày |
| Placement Complete | `test_result_view_scr` | User xem kết quả (điểm dự đoán + xác suất đạt mục tiêu) — **cohort**: chỉ đếm user cũng có Start cùng ngày |

**Công thức:**
- **Goal Rate** = Goal Set / LP View — tỉ lệ user đặt xong mục tiêu
- **Start Rate** = Placement Start / LP View — tỉ lệ user bắt đầu làm test
- **Completion Rate** = Placement Complete / Placement Start — tỉ lệ hoàn thành test (cohort same-day)

> **Lưu ý về cohort same-day:** Một số user bắt đầu test hôm nay nhưng complete ngày khác (multi-session). Same-day completion đo conversion tức thì, là proxy đáng tin cho funnel health. Raw `test_result_view_scr` count = 289, nhưng 207/289 (71.6%) là re-view không qua Start cùng ngày — không dùng raw.

**So sánh baseline (ALL):**
| Metric | 17/5 | D-1 (16/5) | 7d Avg | vs D-1 | vs 7d | Tin cậy |
|--------|------|-----------|--------|--------|-------|---------|
| LP View | 983 | 687 | 670 | +43.1% | +46.7% | ⚠️ iOS 6.0.1 inflate |
| Goal Set | 501 | 270 | 160 | +85.6% | +213.1% | ⚠️ iOS 6.0.1 inflate |
| Placement Start | 145 | 123 | 170 | +17.9% 🟢 | -14.7% 🟢 | ✅ sạch |
| Quiz Progress (cohort) | 32 | 35 | 46 | -8.6% 🟢 | -30.4% 🟡 | ✅ sạch |
| Placement Complete (cohort) | 35 | 41 | 51 | -14.6% 🟢 | -31.4% 🟡 | ✅ sạch |
| Completion Rate | 24.1% | 33.3% | 30.2% | -9.2pp | -6.1pp | ✅ sạch |

> **Insight LP Funnel:** Khi loại bỏ iOS 6.0.1 artifact, LP funnel thực ra **hơi yếu hơn baseline**: Placement Start -14.7% vs 7d, Completion Rate 24.1% vs avg 30.2%. Quiz Progress -30.4% vs 7d là cảnh báo nhẹ — ít user đang trả lời câu hỏi test hơn bình thường. Tuy nhiên Completion Rate chỉ giảm 6pp, nằm trong biên độ ngày thường (24-33% range 4 ngày gần nhất). Không có vấn đề nghiêm trọng.

---

## 4b. Lộ trình (Roadmap)

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Finish | Completion |
|------------|--------------|----------------|---------------|------------|
| **Tổng** | 685 | 352 | 327 | 31.5% |
| JP | 258 | 90 | 173 | 49.7% |
| KR | 22 | 17 | 8 | 20.5% |
| VN | 88 | 47 | 49 | 36.3% |
| TW | 146 | 43 | 60 | 31.7% |
| ID | 171 | 155 | 37 | 11.3% |

**Event definitions:**
| Cột | Event GA4 |
|-----|-----------|
| Roadmap Basic | `basic_roadmap_click` — chọn lộ trình Cơ bản |
| Roadmap Express | `express_roadmap_click` — chọn lộ trình Nhanh |
| Roadmap Finish | `roadmap_finish_scr_view` — hoàn thành thiết lập lộ trình |

**Công thức:** Completion = Roadmap Finish / (Roadmap Basic + Roadmap Express)

**So sánh baseline (ALL):**
| Metric | 17/5 | D-1 (16/5) | 7d Avg | vs D-1 | vs 7d |
|--------|------|-----------|--------|--------|-------|
| Roadmap Basic | 685 | 582 | 712 | +17.7% 🟢 | -3.8% 🟢 |
| Roadmap Express | 352 | 280 | 353 | +25.7% 🟡 | -0.3% 🟢 |
| Roadmap Finish | 327 | 221 | 218 | +47.9% 🔴 | +50.0% 🔴 |

> ⚠️ Roadmap Finish tăng mạnh vs cả D-1 (+48%) và 7d (+50%). `roadmap_finish_scr_view` cũng nằm trong danh sách event bị iOS 6.0.1 artifact (xem Section 6.2: iOS 112→169→253). Cần tách app version trước khi kết luận user completion thực tăng.

---

## 5a. Cảnh báo bất thường vs avg 7 ngày (2026-05-09 → 2026-05-15)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Hướng |
|------------|--------|---------|--------|-----|-------|
| JP | Paywall View | 452 | 1,099 | -58.9% | 🔴 xấu |
| JP | Paywall Rate | 8.6% | 19.9% | -56.8% | 🔴 xấu |
| ALL | Paywall View | 1,176 | 2,207 | -46.7% | 🔴 xấu |
| ALL | Paywall Rate | 10.8% | 20.1% | -46.1% | 🔴 xấu |
| KR | Paywall Rate | 10.6% | 18.6% | -42.7% | 🔴 xấu |
| KR | Paywall View | 35 | 59 | -40.7% | 🔴 xấu |
| VN | Paywall Rate | 12.3% | 20.6% | -40.3% | 🔴 xấu |
| ALL | Placement Quiz View | 233 | 59 | +294.9% | 🟢 tích cực |
| JP | Placement Quiz View | 114 | 26 | +338.5% | 🟢 tích cực |
| TW | Placement Quiz View | 50 | 12 | +316.7% | 🟢 tích cực |
| VN | Placement Quiz View | 33 | 7 | +371.4% | 🟢 tích cực |
| ALL | Roadmap Finish | 327 | 218 | +50.0% | 🟡 kiểm tra |
| JP | Paywall CTR | 30.3% | 16.8% | +80.4% | 🟢 tích cực |
| ALL | Paywall CTR | 26.8% | 17.4% | +54.0% | 🟢 tích cực |
| JP | Roadmap Finish | 173 | 105 | +64.8% | 🟢 tích cực |
| ALL | LP View | 983 | 670 | +46.7% | 🟢 tích cực |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | Avg 7d | Δ% | Hướng |
|------------|--------|---------|--------|-----|-------|
| TW | Paywall View | 133 | 212 | -37.3% | 🟡 xấu |
| TW | Paywall Rate | 13.4% | 21.2% | -37.0% | 🟡 xấu |
| VN | Paywall View | 131 | 201 | -34.8% | 🟡 xấu |
| ID | Paywall View | 425 | 637 | -33.3% | 🟡 xấu |
| ID | Paywall Rate | 13.3% | 20.2% | -34.0% | 🟡 xấu |
| VN | Listen DAU Adoption | 0.9% | 1.5% | -40.0% | 🟡 xấu |
| ALL | LP Rate | 9.1% | 6.1% | +49.2% | 🟢 tích cực |
| VN | LP View | 113 | 74 | +52.7% | 🟢 tích cực |
| TW | LP View | 163 | 92 | +77.2% | 🟢 tích cực |
| ID | Vocab View | 746 | 607 | +22.9% | 🟢 tích cực |

---

## 5b. So sánh ngày trước (DoD vs 2026-05-16)

### 🔴 Nghiêm trọng (>40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Hướng |
|------------|--------|---------|-----|-----|-------|
| ALL | Placement Quiz View | 233 | 120 | +94.2% | 🟢 tích cực |
| ALL | Roadmap Finish | 327 | 221 | +47.9% | 🟡 kiểm tra |
| ALL | LP View | 983 | 687 | +43.1% | 🟢 tích cực |
| JP | Placement Quiz View | 114 | 64 | +78.1% | 🟢 tích cực |
| JP | Roadmap Finish | 173 | 113 | +53.1% | 🟢 tích cực |
| JP | LP View | 518 | 333 | +55.6% | 🟢 tích cực |
| JP | Roadmap Express | 90 | 62 | +45.2% | 🟢 tích cực |
| JP | Payment Fail | 105 | 83 | +26.5% | 🔴 theo dõi |
| VN | Roadmap Finish | 49 | 20 | +145.0% | 🟢 tích cực |
| VN | Placement Quiz View | 33 | 14 | +135.7% | 🟢 tích cực |
| VN | LP View | 113 | 76 | +48.7% | 🟢 tích cực |
| VN | Read Start | 10 | 6 | +66.7% | 🟢 tích cực |
| VN | Mini Test Submit | 4 | 9 | -55.6% | 🟡 sample nhỏ |
| TW | Vocab View | 311 | 198 | +57.1% | 🟢 tích cực |
| TW | Placement Quiz View | 50 | 25 | +100.0% | 🟢 tích cực |
| ID | Placement Quiz View | 28 | 9 | +211.1% | 🟢 tích cực |
| KR | Paywall Click | 9 | 5 | +80.0% | 🟢 tích cực |
| KR | Vocab View | 133 | 86 | +54.7% | 🟢 tích cực |

### 🟡 Cảnh báo (20-40% deviation)

| Thị trường | Metric | Hôm qua | D-1 | Δ% | Hướng |
|------------|--------|---------|-----|-----|-------|
| ALL | Vocab View | 2,965 | 2,344 | +26.5% | 🟢 tích cực |
| ALL | Roadmap Express | 352 | 280 | +25.7% | 🟢 tích cực |
| ALL | Mini Test Submit | 71 | 89 | -20.2% | 🟡 theo dõi |
| JP | Vocab View | 1,498 | 1,185 | +26.4% | 🟢 tích cực |
| JP | Full Test Submit | 365 | 293 | +24.6% | 🟢 tích cực |
| TW | LP View | 163 | 120 | +35.8% | 🟢 tích cực |
| TW | Roadmap Finish | 60 | 47 | +27.7% | 🟢 tích cực |
| ID | Roadmap Express | 155 | 125 | +24.0% | 🟢 tích cực |
| ID | Roadmap Finish | 37 | 29 | +27.6% | 🟢 tích cực |
| VN | Roadmap Basic | 88 | 69 | +27.5% | 🟢 tích cực |

### Pattern DoD nổi bật

- **LP/Placement/Roadmap funnel bùng nổ cross-market**: LP View +43%, Placement Quiz View +94%, Roadmap Finish +48% trên ALL. Pattern đồng loạt JP/KR/VN/TW/ID — không phải noise. Gợi ý: deploy LP-v4 (~05-15) đang push user vào funnel LP nhiều hơn.
- **Paywall stable DoD nhưng sụt sâu vs 7d**: DoD ổn định (+3.5%), drift vs 7d avg tiếp tục (-47%). Paywall CTR tăng → intent cao hơn, quantity ít hơn. Cần xác nhận trigger thay đổi có chủ ý không.
- **JP Payment Fail tăng DoD**: 83 → 105 (+26.5%). Monitor 1-2 ngày, nếu tiếp tục thì check payment gateway log.
- **Mini Test Completion giảm DoD**: 72.4% → 57.3% (-21%). Sample nhỏ (124 users), có thể noise.

---

### Insight Nhanh

🟢 **Core hoạt động vững**: DAU ổn định (+2.3% DoD). Full Test funnel healthy — Reach 26.7%, Adoption 12.3%, Completion 51.2%. FO Activation 25.5% — 1/4 user mới ngày đầu đã thử đề full.

🟡 **LP-v4 deployment cần verify event**: Roadmap Finish +50% vs 7d, Placement Quiz View tăng 3-4x, LP View +47% — đồng loạt cross-market từ ~05-15. Cần xác nhận các event LP có đúng không sau deploy.

🔴 **Paywall drift chưa giải thích**: Paywall Rate giảm từ 20.1% xuống 10.8% — drift từ ~05-13, đang kéo dài. Action: kiểm tra logic trigger paywall, xác minh A/B test hoặc deploy nào thay đổi tần suất.

---

_Báo cáo tự động. Queries: GA4 BigQuery `analytics_217236032`._


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc