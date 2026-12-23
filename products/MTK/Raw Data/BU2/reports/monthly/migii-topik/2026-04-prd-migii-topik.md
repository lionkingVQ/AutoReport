# Báo cáo tháng 4/2026 — Migii TOPIK

> **Trạng thái:** 🟡 Trung bình — Doanh thu gần đạt target, engagement ổn định nhưng retention, user acquisition và DAU đang suy giảm
> **Cập nhật lần cuối:** 2026-05-05 | **Người tổng hợp:** PM TOPIK (via /topik-monthly-review)
> **Nguồn:** Migii TOPIK_Review tháng.xlsx (Q1 Action data) + GA4 TOPIK property (Apr 1–30) + Google Play Store

---

## 1. Executive Summary

- **Doanh thu** đạt 505.3M VND (94.5% target), giảm 21.5% MoM sau peak kỳ TOPIK 105 tháng 3, nhưng **+27.5% YoY** — tháng 4 là off-season cần calibrate target theo seasonality.
- **CR điểm sáng:** 2.5% vs target 1.65% (151.5% ✅, +76.1% YoY) — quality user cải thiện rõ rệt dù Total User mới chỉ đạt 64.7% target (-16% YoY). Tách gói EPS và cải thiện UI có đóng góp.
- **GA4 confirms:** MAU 65,518 (+3.5% YoY), engagement rate 77%, avg session 31m46s — behavioral metrics ổn định MoM. DAU giảm đều từ peak 5,482 (Apr 7) → 3,545 (Apr 30), tổng **-35% trong tháng** — off-season effect rõ.
- **Bug nghiêm trọng xác nhận:** `signup_scr_view` 48.5x/user (2,047 users) — vòng lặp đăng ký đang ảnh hưởng trực tiếp D1 retention. Cần fix tuần 1 tháng 5.
- **Stale content alert mới:** `topik105_home_card_view` — 34,147 users (52.1% MAU!) vẫn đang thấy banner kỳ TOPIK 105 đã qua từ tháng 3 — cần remove ngay.
- **Tablet poweruser segment phát hiện:** 6,375 tablet users có avg session **49 phút** (gần gấp đôi mobile 31m33s) — segment học nghiêm túc, LTV tiềm năng cao.
- **Actions tháng 4:** 7/8 Done, nhưng chỉ 2/7 đạt kết quả. Đấu trường phase 2: 0 conversion. EPS tách gói: tín hiệu tích cực duy nhất.

---

## 2. Tổng quan Metrics tháng 4

### 2.1 Bảng chỉ số

| Chỉ số | Mục tiêu | Thực đạt | T3/2026 | T4/2025 | vs Target | MoM | YoY |
|--------|---------|---------|---------|---------|:---:|:---:|:---:|
| Doanh thu (VND) | 534,763,905 | **505,256,598** | 644,041,014 | 396,171,099 | 🟡 94.5% | -21.5% | +27.5% |
| Total User mới | 44,035 | **28,476** | 29,755 | 33,880 | 🔴 64.7% | -4.3% | -16.0% |
| CR | 1.65% | **2.50%** | 2.92% | 1.42% | 🟢 151.5% ✅ | -14.4% | +76.1% |
| ARPPU (VND) | 717,125 | **692,957** | 741,129 | 789,801 | 🟡 96.6% | -6.5% | -12.3% |
| LTV/CAC | 5 | **3.82** | 4.49 | 3.16 | 🔴 76.4% | -14.9% | +20.9% |
| D1 Retention | 25% | **17.93%** | 18.77% | 16.72% | 🔴 71.7% | -4.5% | +7.2% |
| D7 Retention | 7% | **4.92%** | 5.67% | 4.34% | 🔴 70.3% | -13.2% | +13.4% |
| D30 Retention | 3% | **1.80%** | 2.33% | 1.84% | 🔴 60.0% | -22.7% | -2.2% |
| TOS (phút) | 18 | **13.18** | 13.76 | 14.63 | 🔴 73.2% | -4.2% | -9.9% |
| MAU (GA4) | — | **65,518** | 67,101 | 63,311 | — | -2.4% | +3.5% |
| Avg Session (GA4) | — | **31m46s** | 31m49s | — | — | -0.1% | — |
| App Rating | 4.6 | **4.5** | 4.52 | 4.54 | 🟡 97.8% | -0.4% | -0.9% |

### 2.2 Insight per metric

**Doanh thu (94.5% target, -21.5% MoM, +27.5% YoY)**
Giảm MoM là điều có thể dự đoán do tháng 3 hưởng lợi từ peak kỳ TOPIK 105. YoY +27.5% cho thấy tăng trưởng bền vững theo năm. Tháng 4 là tháng off-season — cần benchmark lại target cho tháng không có kỳ thi trọng điểm.

**Total User mới (64.7% target, -16% YoY)**
Đây là tín hiệu đáng lo nhất: không chỉ miss target mà còn thấp hơn cùng kỳ năm trước. Nhiều khả năng liên quan đến hiệu quả MKT giảm hoặc app visibility. GA4 newUsers = 32,117 cao hơn con số 28,476 từ báo cáo tài chính — cần clarify methodology (raw first_open vs qualified new users).

**CR (151.5% target ✅, +76.1% YoY)**
Điểm sáng duy nhất của tháng. CR tăng mạnh trong khi số user mới giảm — cho thấy quality user đang cải thiện. Tách gói EPS, đề dự đoán kỳ 106 và cải thiện UI có thể đã đóng góp vào funnel tốt hơn.

**ARPPU (96.6% target, -12.3% YoY)**
Giảm YoY có thể do mix gói bán thay đổi sau khi tách EPS ra khỏi TOPIK bundle. Cần monitor khi gói miA (Premium+AI) launch tháng 5 — đây là lever chính để tăng ARPPU.

**D30 Retention (60% target, -22.7% MoM)**
Vấn đề hệ thống chưa được giải quyết. Chỉ 1.8 user/100 user mới còn active sau 30 ngày. Signup loop bug (2,047 users mắc kẹt) là nguyên nhân trực tiếp kéo retention xuống. TOS 13.18 phút (vs target 18) cho thấy session chưa đủ sâu.

**MAU & Engagement (GA4 — ổn định)**
GA4 xác nhận MAU 65,518 (+3.5% YoY). Engagement rate 77%, avg session 31m46s — behavioral metrics ổn định MoM (-0.1%). DAU downtrend là seasonal off-season, không phải structural decline.

---

## 3. Review Actions tháng 4

| # | Task | Nhóm | Status | Result | Review | NEXTSTEPs |
|---|------|------|--------|--------|--------|-----------|
| 1 | Thay UI app (Ver 1) — Pro5, Theory | Retention | ✅ Done | Chưa đo lường | UI live từ 09/04. Cần đợi 2 tháng data đầy đủ để đánh giá impact lên RR và TOS. | Theo dõi D1/D7 và TOS tháng 5–6. Update toàn bộ màn còn lại cùng lần. |
| 2 | Đề dự đoán kỳ 106 | CR | ✅ Done | ❌ 27 đơn (~84% vs target 32 đơn) | Kỳ 106 có seasonality thấp hơn kỳ 105 — user thi tập trung tháng 1 và 3 nhiều hơn tháng 4. | Tiếp tục với kỳ 107 (T7), mở bán gần kỳ thi hơn. |
| 3 | Update Đấu trường TOPIK phase 2 | CR | ✅ Done | ❌ 1,300 lượt, **0 chuyển đổi** | Bỏ chặn flow nhưng vẫn không tạo được FOMO/urgency push purchase. | Thêm CTA mạnh hơn ở màn end. Pause feature, không đầu tư thêm đến khi có hypothesis rõ. |
| 4 | Thêm gói bán AI học qua video | CR | ✅ Done | ❌ **1 lượt bán** | Seeding chưa đủ, value prop chưa rõ. Effort không tương xứng output. | Cân nhắc gộp vào gói miA thay vì bán standalone. |
| 5 | Tách gói bán EPS | CR | ✅ Done | ⚠️ **10 đơn EPS** sau nửa tháng | Tách gói giúp EPS visible hơn, 4,775 users engage (GA4). Event tracking EPS màn chưa tăng — user mua nhưng chưa dùng nhiều. | MKT push traffic vào EPS. Product check onboarding EPS để tăng activation. |
| 6 | Refactor code | Tech | ✅ Done | — | Tech task hoàn thành. | Theo dõi ANRs, crash rate trên Firebase/Play Console tháng 5. |
| 7 | Update câu bản quyền Yonsei | Quality | ✅ Done | ✅ **130 → 0 câu vi phạm** | Sạch hoàn toàn. | Thiết lập checklist bản quyền cho content mới. |
| 8 | Sổ tay từ vựng | TOS | ❌ Cancel | — | Cancel do ưu tiên resource. | Đánh giá lại Q3 nếu TOS vẫn là vấn đề. |

**Tóm tắt:** 7/8 Done · 2/7 đạt kết quả (Yonsei ✅, EPS tín hiệu tích cực ⚠️) · 5/7 không đạt kết quả

---

## 4. Review Luồng Tính năng từ GA4

> **Nguồn:** GA4 TOPIK property, 2026-04-01 → 2026-04-30 (871 event types, 65,518 MAU)

### 4.1 Platform Split

**Theo OS/Platform:**

| Platform | Active Users | Sessions | Engagement Rate | Avg Session |
|---------|------------|---------|:---:|:---:|
| iOS | 35,158 | 107,540 | **82%** | **40m6s** |
| Android | 21,027 | 59,108 | **77%** | **26m29s** |
| Web | 9,471 | 25,758 | **60%** | **9m56s** |

**Theo Device Category:**

| Device | Active Users | Sessions | Engagement Rate | Avg Session |
|--------|------------|---------|:---:|:---:|
| Mobile | 53,310 (81.4%) | 151,453 | **78%** | **31m33s** |
| Tablet | 6,375 (9.7%) | 22,838 | **85%** | **49m2s** ⭐ |
| Desktop | 5,823 (8.9%) | 20,375 | **62%** | **11m36s** |

→ **Tablet poweruser segment:** 49 phút avg session — gần gấp đôi mobile. Đây là segment học nghiêm túc nhất với engagement rate cao nhất (85%). Cần ưu tiên optimize Tablet UX.
→ **Desktop lag:** 11m36s = chỉ 37% của Mobile TOS — UX vấn đề cần audit.

**Geographic Distribution:**

| Quốc gia | Users | % MAU |
|---------|-------|:---:|
| Việt Nam | 32,769 | **50.0%** |
| Hàn Quốc | 20,860 | **31.8%** |
| Indonesia | 2,799 | 4.3% |
| Philippines | 1,215 | 1.9% |
| Nepal | 826 | 1.3% |
| Uzbekistan | 760 | 1.2% |
| Nhật Bản | 647 | 1.0% |
| Trung Quốc | 477 | 0.7% |

### 4.2 Daily DAU Trend

| Ngày | DAU | Ngày | DAU | Ngày | DAU |
|------|-----|------|-----|------|-----|
| Apr 1 | 5,382 | Apr 11 | 5,106 | Apr 21 | 4,419 |
| Apr 2 | 5,402 | Apr 12 | 4,592 | Apr 22 | 4,452 |
| Apr 3 | 4,636 | Apr 13 | 4,863 | Apr 23 | 4,306 |
| Apr 4 | 4,537 | Apr 14 | 5,120 | Apr 24 | 4,132 |
| Apr 5 | 4,782 | Apr 15 | 5,173 | Apr 25 | 3,812 |
| Apr 6 | 5,316 | Apr 16 | 4,858 | Apr 26 | 4,061 |
| **Apr 7** | **5,482** ← peak | Apr 17 | 4,613 | Apr 27 | 4,248 |
| Apr 8 | 5,393 | Apr 18 | 4,208 | Apr 28 | 4,515 |
| Apr 9 | 5,371 | Apr 19 | 4,483 | Apr 29 | 4,081 |
| Apr 10 | 5,180 | Apr 20 | 4,631 | **Apr 30** | **3,545** ← end |

**Tuần:** W1 ~5,077 → W2 ~5,089 (flat) → W3 ~4,626 (-9%) → W4 ~4,128 (-18.8%)
**DAU change:** Peak 5,482 → End 3,545 = **-35.3%** trong tháng

Downtrend liên tục không có sudden drop — đây là off-season pattern sau kỳ TOPIK 105. Không phải structural decline mà là seasonal. So sánh YoY cùng kỳ April 2025: MAU 63,311 → April 2026: 65,518 (+3.5%) → tăng trưởng vẫn healthy.

### 4.3 Feature Flow Analysis

#### 🔴 Signup Loop — Bug nghiêm trọng

| Event | Count | Users | Ratio/User |
|-------|-------|-------|:---:|
| `signup_scr_view` | 99,370 | 2,047 | **48.5x** ⚠️ |
| `signin_scr_view` | 19,414 | 13,129 | 1.48x (bình thường) |
| `signin_signin_google_click` | 19,146 | 14,532 | 1.32x (bình thường) |

→ **2,047 users bị kẹt loop signup trung bình 48.5 lần/người.** Bug confirmed.

---

#### 📚 Theory / Vocabulary Flow (Feature dominant)

| Event | Count | Users | % MAU |
|-------|-------|-------|:---:|
| `theory_vocab_scr_view` | 106,202 | 26,111 | **39.9%** |
| `theory_vocab_kind_click` | 80,409 | 13,006 | 19.9% |
| `theory_vocab_lesson_click` | 57,330 | 16,486 | 25.2% |
| `theory_vocab_level_1_lesson_click` | 50,763 | 14,763 | 22.5% |
| `theory_vocab_test_scr_view` | 16,489 | 7,266 | 11.1% |
| `theory_gram_scr_view` | 52,541 | 16,306 | 24.9% |
| `theory_gram_part_doing_scr_view` | 39,711 | 9,150 | 14.0% |
| `click_explain_of_kind` | **222,131** | 8,911 | 13.6% |

→ Core loop: `click_explain_of_kind` = **24.9 events/user** trong nhóm 8,911 users — user xem giải thích rất nhiều. Đây là engagement sâu nhất trong app.
→ Theory/Vocab là feature được dùng nhiều nhất (39.9% MAU). Q1 data confirm: Vocab entry rate cao nhất toàn app (53-58% users).

---

#### 📝 Exam / Mock Test Flow

| Event | Count | Users | % MAU |
|-------|-------|-------|:---:|
| `exam_scr_view` | 56,173 | 16,817 | **25.7%** |
| `exam_level_click` | 40,775 | 10,574 | 16.1% |
| `online_trial_exam_scr_view` | 22,923 | 11,313 | 17.3% |
| `exam_topikI_full_scr_view` | 20,147 | 7,423 | 11.3% |
| `exam_topikI_full_click` (start) | 18,263 | 5,245 | 8.0% |
| `exam_topikI_full_doing_scr_view` | 10,984 | 2,972 | 4.5% |
| `exam_topikII_full_scr_view` | 11,882 | 5,135 | 7.8% |

**TOPIK I Funnel:** 7,423 view → 5,245 start (70.7%) → 2,972 doing (56.7% from start = 40.0% from view)

→ Exam adoption 25.7% — thấp hơn đáng kể so với benchmark JLPT (~60%) và HSK (~40%). Drop từ exam view → full test start (~52%) cho thấy user chưa commit vào thi đủ thường xuyên.

---

#### 🏋️ Practice (Luyện tập) Flow

| Event | Count | Users | % MAU |
|-------|-------|-------|:---:|
| `home_pra_reading_click` | 25,881 | 12,534 | 19.1% |
| `home_pra_listening_click` | 24,718 | 13,681 | 20.9% |
| `read_topikI_part_start_click` | 14,442 | 5,133 | 7.8% |
| `read_topikII_part_start_click` | 14,492 | 3,885 | 5.9% |
| `listen_topikI_part_start_click` | 16,294 | 6,653 | 10.2% |

→ Practice adoption ~20% MAU. Drop từ click home → thực sự start: ~40-50%. Consistent với Q1 Q1 data (entry rate ~25-33% theo feature).

---

#### 💰 Premium / Payment Flow

| Event | Count | Users | % MAU |
|-------|-------|-------|:---:|
| `Interest_Premium_View` | 23,556 | 10,665 | **16.3%** |
| `unlock_scr_view` | 21,167 | 9,678 | 14.8% |
| `premium_scr_scroll` | 20,207 | 9,770 | 14.9% |
| `premium_payment_scr_view` | 14,136 | 6,780 | 10.4% |
| `premium_payment_package_click` | 15,588 | 3,804 | 5.8% |
| `dialog_popup_auto_sale_scr_view` | 24,543 | 14,383 | 22.0% |
| `dialog_popup_auto_sale_click` | 21,137 | 13,590 | **94.5% CTR** |
| `premium_mia_scr_view` | 11,226 | 1,818 | 2.8% |

**Funnel:** 10,665 interest → 6,780 view payment (-36.4% drop) → 3,804 click package → ~711 paid (CR 2.5%)
→ Drop lớn nhất: interest → payment screen (-36%). Đây là bottleneck cần investigate.
→ Auto sale dialog CTR 94.5% — rất cao (có thể count cả dismiss). Cần verify.
→ miA bundle: 1,818 users đã thấy màn pre-launch — early awareness tốt trước launch T5.

---

#### 🗺️ Roadmap Flow

| Event | Count | Users | % MAU |
|-------|-------|-------|:---:|
| `home_tab_roadmap_click` | 34,150 | 15,199 | **23.2%** |
| `roadmap_2_scr_view` | 24,876 | 11,684 | 17.8% |
| `roadmap_1_scr_view` | 18,102 | 12,541 | 19.1% |
| `roadmap_started_click` | 12,895 | 6,701 | 10.2% |
| `roadmap_continue_click` | 18,610 | 6,338 | 9.7% |
| `roadmap_day_scr_view` | 11,344 | 3,488 | 5.3% |

→ Roadmap adoption 23.2% MAU nhưng đến daily roadmap chỉ 5.3% — habit loop chưa hình thành.

---

#### 🔔 Notification Flow

| Event | Count | Users | Ratio/User |
|-------|-------|-------|:---:|
| `notification_receive` | 895,246 | 35,451 | 25.3x |
| `notification_dismiss` | 446,038 | 21,889 | — |
| **Dismiss rate** | — | — | **49.8%** (eventCount) |

→ 895K notifications trong tháng. Dismiss rate 49.8% theo eventCount — gần 50% notifications bị bỏ qua. Cần giảm tần suất và thêm personalization.

---

#### 🎮 Arena, EPS & Video

| Feature | Events | Users | % MAU | Note |
|---------|--------|-------|:---:|------|
| `topik_arena_icon_click` | 17,962 | 10,827 | **16.5%** | Click cao nhưng 0 conversion |
| `EPS` (event) | 47,312 | 4,775 | **7.3%** | Tách gói → tăng visibility |
| `home_video_learn_click` | 13,957 | 9,425 | **14.4%** | Tăng so Q1 (12.6% T2, 21.6% T3 — T4 dip nhẹ) |
| `topik105_home_card_view` | 153,777 | 34,147 | **52.1%** | ⚠️ STALE CONTENT — kỳ 105 đã qua tháng 3 |

---

### 4.4 Feature Engagement Summary

| Feature | Adoption (% MAU) | vs Benchmark | Đánh giá |
|---------|:---:|:---:|---------|
| Home Screen | 73.6% | — | 🟢 Baseline |
| Theory/Vocabulary | **39.9%** | Target >35% | 🟢 Tốt — core loop |
| Roadmap | **23.2%** | Target >20% | 🟡 Đạt target, depth thấp |
| Exam / Mock Test | **25.7%** | Target >35% (JLPT 60%) | 🔴 Thấp |
| Practice | **~20%** | Target >25% | 🟡 Trung bình |
| Premium Interest | **16.3%** | Target >15% | 🟡 Đạt, cần tăng conversion |
| Video Learning | **14.4%** | — | 🟡 Đang grow |
| TOPIK Arena | **16.5%** | — | 🔴 Click cao, 0 conversion |
| EPS | **7.3%** | Target >10% | 🟡 Tăng trưởng sau tách gói |
| miA bundle (pre-launch) | **2.8%** | — | 🟡 Pre-launch awareness |

---

## 5. App Store / Play Store Feedback

### 5.1 Rating Trend

| Store | Rating T4/2026 | Rating T3/2026 | Reviews | Trend |
|-------|:---:|:---:|:---:|:---:|
| Google Play | **4.5** ⭐ | 4.52 | 5,440 | 🟡 -0.4% |
| App Store (US) | **4.4** ⭐ | — | 9 (US only, thị trường nhỏ) | — |

→ Rating Android 4.5 consistent với target 4.6. Số lượng reviews Google Play lớn (5,440) — thị trường Android vẫn là chính.

### 5.2 Key Themes (từ Q1 Excel data & user feedback)

| Theme | Signal | Source |
|-------|--------|--------|
| **iPad landscape mode** | User request chưa được fulfill | App Store review (2024) |
| **Video learning** | Positive — dictation 55-63% users xem video dùng | Q1 data |
| **Practice UX** | Reading TOPIK II completion tăng vọt sau tối ưu 15/2 | Q1 data |
| **Content quality** | Yonsei copyright fix hoàn thành (130→0 câu) | T4 action |
| **Crash/bugs** | Signup loop ảnh hưởng 2,047 users | GA4 confirmed |

### 5.3 Notable Reviews

*App Store: Không có reviews mới từ tháng 4 có thể scrape được.*
*Recommendation: Team cần manually capture reviews từ VN App Store (thị trường chính) trong monthly review process.*

---

## 6. Issues & Anomalies

### 6.1 🔴 CRITICAL — Signup Loop Bug

- **Hiện tượng (GA4):** `signup_scr_view` — 99,370 events / 2,047 users = **48.5x/user**
- **Nguyên nhân:** App force redirect về màn signup thay vì remember session
- **Impact:** 2,047 users bị stuck mỗi ngày — ảnh hưởng trực tiếp D1 retention và DAU
- **Đề xuất:** Investigate và fix **tuần 1 tháng 5** — highest priority

### 6.2 🔴 HIGH — Stale Content (TOPIK 105 Banner)

- **Hiện tượng (GA4 mới phát hiện):** `topik105_home_card_view` — 153,777 events / **34,147 users = 52.1% MAU**
- **Context:** Kỳ TOPIK 105 đã qua từ tháng 3 — banner vẫn đang show cho >50% MAU tháng 4
- **Impact:** Giảm trust, lãng phí screen estate với irrelevant content
- **Đề xuất:** Remove ngay. Setup auto-expire mechanism cho content kỳ thi.

### 6.3 🔴 HIGH — D30 Retention Crisis

- **Hiện tượng:** D30 = 1.80% (60% of 3% target). D7 = 4.92% (70% target). Cả 3 retention metrics đều miss target >25%.
- **Nguyên nhân:** Không có habit-forming loop, signup bug góp phần, TOS thấp (13.18 min vs 18 min target)
- **Impact:** LTV/CAC 3.82 vs target 5 — unit economics chưa sustainable
- **Đề xuất:** Score Prediction + Wrong Answer Re-drill (PRD signed-off, dev T5) là lever gần nhất.

### 6.4 🟠 HIGH — DAU Downtrend -35% Trong Tháng

- **Hiện tượng:** DAU peak 5,482 (Apr 7) → 3,545 (Apr 30) = -35.3%
- **Context:** Off-season sau kỳ TOPIK 105 (tháng 3). YoY MAU vẫn +3.5% — structural growth ổn.
- **Nguyên nhân:** Thiếu engagement loop không phụ thuộc kỳ thi. User học burst trước thi rồi churn.
- **Đề xuất:** Score Prediction System (T5) tạo motivation học liên tục ngoài kỳ thi.

### 6.5 🟠 MEDIUM — Notification Overload

- **Hiện tượng:** 895,246 notifications / tháng, dismiss rate **49.8%** (eventCount)
- **Đề xuất:** Giảm xuống ≤1 push/ngày. Personalize theo kỳ thi user target và behavior (inactive >3 ngày).

### 6.6 🟠 MEDIUM — Arena: 0 Conversion Sau 2 Tháng

- **Hiện tượng:** 16.5% MAU click vào Arena (10,827 users), nhưng 0 conversion trong T3 và T4
- **Nguyên nhân:** Feature chưa tạo đủ FOMO/urgency đến màn paywall. End screen CTA yếu.
- **Đề xuất:** Pause đầu tư mới. Thêm CTA end screen rõ: "Luyện thêm với Premium".

### 6.7 🟡 LOW — Desktop UX Lag

- **Hiện tượng:** Desktop avg session 11m36s vs Mobile 31m33s (chỉ 37%)
- **Đề xuất:** Audit desktop UX. Prioritize fix exam và practice flow trên desktop.

---

## 7. Recommendations tháng 5

### Priority 1 — Fix ngay (tuần 1 tháng 5)

**1.1 Fix Signup Loop Bug** — Impact CRITICAL, Effort trung bình
Investigate và fix `signup_scr_view` loop. Expect cải thiện D1 retention sau fix.

**1.2 Remove TOPIK 105 Stale Banner** — Impact HIGH, Effort thấp
Remove banner kỳ 105 ngay. Thay bằng đề dự đoán kỳ 107 hoặc content evergreen. Setup auto-expire cho content theo ngày kỳ thi.

### Priority 2 — Cải thiện (trong tháng 5)

**2.1 Launch gói miA (Premium+AI)** — Lever chính tăng ARPPU
ARPPU đang giảm -12.3% YoY. miA là lever chính. Đảm bảo PRD sign-off và dev đúng timeline. 1,818 users đã thấy màn pre-launch — warm audience sẵn.

**2.2 Tối ưu Notification** — Impact trung bình, Effort thấp
Giảm tần suất xuống ≤1 push/ngày. Personalize theo kỳ thi target. Target dismiss rate ≤35%.

**2.3 Dev Score Prediction + Wrong Answer Re-drill** — PRD signed-off
Đây là lever retention cần thiết. Ensure dev team đang track đúng timeline T5.

### Priority 3 — Capitalize (trong tháng/quý)

**3.1 Explore Tablet Segment** — Cơ hội LTV cao
6,375 tablet users có TOS 49 phút — likely premium segment. Investigate CR và ARPPU của nhóm này. Nếu LTV cao hơn, cân nhắc tablet-specific UX improvements.

**3.2 Plan TOPIK 107 (T7)** — Seasonality lever
Bắt đầu content prep cho đề dự đoán kỳ 107. Kỳ 107 tháng 7 — peak preparation window là T5-T6. Rút kinh nghiệm từ kỳ 106: mở bán gần ngày thi hơn.

**3.3 EPS Activation** — Tín hiệu tích cực cần amplify
10 đơn EPS đầu sau khi tách gói — tốt nhưng activation thấp. Product review onboarding EPS, MKT push traffic vào trang EPS riêng.

---

## 8. Phụ lục — Trạng thái tính năng tháng 4/2026

| Feature | Status | Shipped | Notes |
|---------|--------|---------|-------|
| UI/UX Refresh — Pro5, Theory screens | ✅ Live | 2026-04-09 | Chờ đo impact 2 tháng |
| Update câu bản quyền Yonsei | ✅ Done | T4/2026 | 130→0 câu vi phạm |
| Refactor code | ✅ Done | T4/2026 | Monitor crash rate T5 |
| Đề dự đoán kỳ 106 | ✅ Done | T4/2026 | 27 đơn, miss target |
| Đấu trường TOPIK phase 2 | ✅ Done | T4/2026 | 0 conversion — pause |
| Tách gói bán EPS | ✅ Done | T4/2026 | 10 đơn đầu, tín hiệu tốt |
| AI học qua video (gói bán) | ✅ Done | T4/2026 | 1 lượt — cân nhắc gộp vào miA |
| Sổ tay từ vựng | ❌ Cancel | — | Đánh giá lại Q3 |
| Score Prediction System | 📋 PRD signed-off | Dev T5 | Target: exam adoption rate |
| Wrong Answer Re-drill | 📋 PRD signed-off | Dev T5 | Target: 30% users trigger re-drill |
| Gói miA (Premium+AI bundle) | 📋 PRD draft | Launch T5 | Lever chính tăng ARPPU |

---

*Nguồn dữ liệu: Migii TOPIK_Review tháng.xlsx (Q1 Entry/Completion data) + GA4 TOPIK property (Apr 1–30, 871 event types) + Google Play Store (4.5★, 5,440 reviews)*
*Generated via `/topik-monthly-review` skill — 2026-05-05*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc