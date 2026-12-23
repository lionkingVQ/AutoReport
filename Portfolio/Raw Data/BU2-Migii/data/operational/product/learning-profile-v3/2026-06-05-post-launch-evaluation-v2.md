# Post-Launch Evaluation v2 — Learning Profile v3 — Cập nhật 5/6/2026

**Feature**: Learning Profile v3 — Prediction Visibility & Goal Clarity
**Product**: JLPT | **GA4 Property**: 217236032
**Pre-launch baseline**: 5/5 → 15/5/2026 (11 ngày, 8 ngày có BQ data)
**Post-launch clean**: 21/5 → 26/5/2026 (6 ngày) + 3/6/2026 (1 ngày)
**Ship date**: 16/5/2026
**Generated**: 2026-06-05
**Source**: BigQuery `mytest-1cbde.analytics_217236032` + GA4 API cross-validated
**Báo cáo trước**: [[2026-05-27-post-launch-evaluation]] (v4, 28/5)
**PRD**: [[2026-05-learning-profile-v3-prd-draft-v2]]
**Tracking page**: [[2026-05-learning-profile-v3-tracking]]

> ⚠️ **BQ export gap 27/5-2/6**: BQ tables bị thiếu/rất ít data từ 27/5 đến 2/6. GA4 API vẫn có data liên tục (đã cross-validate). BQ analysis sử dụng clean periods: 21-26/5 + 3/6. GA4 API dùng cho engagement metrics liên tục.
>
> ⚠️ **Evaluation này dùng `test_start_click`** (code-verified, fire cho MỌI entry point) thay vì `start_placement_test_click` (chỉ LP tab). Xem [[2026-05-27-post-launch-evaluation]] Section 8-9 cho code verification chi tiết.
>
> ⚠️ **Practice event limitation**: `preparepracticevc` chỉ fire trên iOS (ViewController name). Android practice event khác tên — chưa xác định. So sánh practice intensity chỉ áp dụng cho iOS users.

---

## 1. Kết quả tổng quan — PRD Success Metrics

### 1a. Primary Metrics

| # | Metric | Baseline (Pre) | Target | Post 6d (21-26/5) | Post Jun (3/6) | 🚦 |
|---|--------|----------------|--------|-------------------|----------------|-----|
| **P1** | % active có predicted score | 0.66% (552/83,030) | ≥5% MAU | **1.18%** (819/69,276) | **1.31%** (273/20,816) | 🔴 |
| **P2** | Placement Test starts/tuần (`test_start_click`) | 1,411 users/tuần | ≥1,800/tuần | **4,960 users/tuần** | **7,588 users/tuần** (ext.) | 🟢🟢 |

**P1 — vẫn 🔴 nhưng trend tích cực:**
- Tăng 1.8× (post 6d) → 2.0× (Jun) so baseline
- Progress: (1.31 − 0.66) / (5 − 0.66) = **15.0%** (lên từ 12.2% tại evaluation trước)
- Target 5% cần interventions bổ sung (guest preview, LP default tab, tối ưu Placement Test completion)

**P2 — 🟢🟢 VƯỢT TARGET 2.8×:**
- **Phát hiện quan trọng**: Khi đo đúng bằng `test_start_click` (tất cả entry points), P2 đã **vượt target từ tuần đầu tiên**
- Pre: 1,411 → Post: 4,960 users/tuần → **+251%**
- Evaluation trước đo bằng `start_placement_test_click` (chỉ LP tab) → undercounting 71%, báo P2 = ~1,092/tuần (🔴)
- Jun 3 extrapolated: 1,084 users/ngày × 7 = 7,588/tuần — trend tiếp tục tăng

### 1b. Monitoring Metrics

| # | Metric | Baseline | Post 6d | Post Jun (3/6) | Δ | 🚦 |
|---|--------|----------|---------|----------------|---|-----|
| **M2** | LP served rate (LP viewers / DAU) | 44.6% | 41.5% | 38.7% | -3.1pp → -5.9pp | 🟡 |
| **M5** | Daily reminder CTR — no_score | 0 | **19.3%** | **19.6%** | Ổn định | 🟢 |
| **M5** | Daily reminder CTR — below_target | 0 | **48.8%** | **35.1%** | Giảm nhẹ | 🟢 |
| **M5** | Daily reminder CTR — above_target | 0 | **40.6%** | **38.7%** | Ổn định | 🟢 |
| **G3** | Full Test starts/ngày | 1,845 | **1,962** | **2,654** | +6.3% → +43.8% | 🟢 |

> M1 (Home card CTR) vẫn chưa đo được — `home_prediction_card_view` chưa implement.

### 1c. So sánh với evaluation trước (28/5)

| Metric | Eval 28/5 (6d) | Eval 5/6 (+Jun) | Thay đổi |
|--------|----------------|-----------------|----------|
| P1 | 1.19% | 1.18% → **1.31%** | Ổn định, Jun tăng nhẹ |
| P2 (test_start_click) | 4,960/tuần* | 4,960/tuần (6d), **7,588/tuần** (Jun) | Jun tăng mạnh |
| Full Test/ngày | 1,070 | 1,962 (6d), **2,654** (Jun) | Tăng đáng kể |
| Daily reminder below_target CTR | 49.7% | 48.8% → 35.1% | Giảm — cần theo dõi |

*P2 evaluation trước dùng `start_placement_test_click` = 1,092/tuần (🔴). Khi re-measure bằng `test_start_click` = 4,960/tuần (🟢).

---

## 2. Ảnh hưởng tới Engagement

### 2a. Session Metrics (GA4 API — data liên tục, bao gồm 27/5-2/6)

| Metric | Pre (5/5-15/5, 11d avg) | Post A (21-26/5, 6d avg) | Post B (27/5-3/6, 8d avg) | Δ A vs Pre | Δ B vs Pre |
|--------|--------------------------|--------------------------|---------------------------|------------|------------|
| **Avg DAU** | 15,401 | 15,733 | 16,860 | +2.2% | **+9.5%** |
| **Avg daily sessions** | 23,540 | 24,198 | 26,271 | +2.8% | **+11.6%** |
| **Sessions/User** | 1.53 | 1.54 | 1.56 | +0.7% | **+1.8%** |
| **Engagement Rate** | 0.702 | 0.702 | 0.700 | Ổn định | Ổn định |
| **Avg Session Duration (s)** | 1,439 | 1,404 | 1,520 | -2.4% | **+5.6%** |

**Nhận xét:**
- **Engagement không bị ảnh hưởng tiêu cực** — engagement rate ổn định ở ~70%
- **DAU tăng dần**: 15,401 → 15,733 → 16,860 (+9.5% over 3 weeks) — có thể do mùa thi JLPT T7 gần (kỳ thi 5/7/2026)
- **Sessions/User tăng nhẹ**: 1.53 → 1.56 — users quay lại nhiều hơn một chút
- **Session duration tăng** trong Post B (+5.6%) — có thể do thêm Placement Test activity (test dài 20-29 phút)
- **Jun 3 peak**: DAU = 20,421 (cao nhất trong 30 ngày), sessions/user = 1.67 — có thể do catch-up sau BQ gap hoặc seasonal JLPT effect

### 2b. LP-Driven Engagement (Daily Rates)

| Touchpoint | Pre/ngày | Post 6d/ngày | Post Jun/ngày | Δ Post 6d | Δ Jun |
|-----------|----------|-------------|---------------|-----------|-------|
| **Home card clicks** | 0 | **792** | **868** | Mới | Mới |
| **Placement Test starts** (`test_start_click`) | 211 | **690** | **1,084** | **+227%** | **+414%** |
| **Predictions generated** | 90 | **268** | **430** | **+198%** | **+377%** |
| **Goal completions** | — | **790** | **1,231** | Mới | Mới |
| **Resume practice (LP CTA)** | 45 | **85** | **158** | **+91%** | **+255%** |
| **Prob practice (LP CTA)** | 23 | **38** | **64** | **+64%** | **+182%** |
| **Predicted practice click** | 195 | **204** | **304** | +5% | **+56%** |

**Key insight**: LP v3 tạo ra **luồng engagement mới** — Home card → Goal setting → Placement Test → Prediction → LP CTA practice. Luồng này ADDITIVE (không thay thế các luồng cũ).

---

## 3. Ảnh hưởng tới Thi thử (Exam)

### 3a. Daily Exam Rates (users / DAU)

| Loại test | Pre rate | Post 6d rate | Post Jun rate | Δ Post 6d | Δ Jun | 🚦 |
|-----------|----------|-------------|---------------|-----------|-------|-----|
| **Placement Test** (`test_start_click`) | 1.34% | **4.19%** | **5.21%** | **+213%** | **+289%** | 🟢 |
| **Full Test** | 11.72% | **11.91%** | **12.75%** | +1.6% | +8.8% | 🟢 |
| **Full Test submit** | — | 5.29% | 6.77% | — | — | — |
| **Mini Test** | 1.17% | **1.27%** | **1.52%** | +8.2% | +29.9% | 🟢 |
| **Skill Test** | 1.58% | **1.63%** | **1.90%** | +3.1% | +20.0% | 🟢 |

### 3b. Daily Exam Volume (absolute)

| Loại test | Pre/ngày | Post 6d/ngày | Post Jun/ngày | Δ Post 6d | Δ Jun |
|-----------|----------|-------------|---------------|-----------|-------|
| **Placement Test** | 211 | **690** | **1,084** | **+227%** | **+414%** |
| **Full Test starts** | 1,845 | **1,962** | **2,654** | +6.3% | **+43.8%** |
| **Full Test submits** | 796 | **872** | **1,409** | +9.5% | **+77.0%** |
| **Mini Test** | 185 | **209** | **317** | +13.0% | **+71.4%** |
| **Skill Test** | 249 | **269** | **395** | +8.0% | **+58.6%** |

### 3c. Full Test Completion Rate

| Period | Starts/ngày | Submits/ngày | Completion |
|--------|-------------|-------------|------------|
| Pre | 1,845 | 796 | **43.1%** |
| Post 6d | 1,962 | 872 | **44.4%** |
| Post Jun | 2,654 | 1,409 | **53.1%** |

### 3d. Nhận xét

1. **LP v3 không cannibalize exam activity** — tất cả loại test đều tăng hoặc ổn định:
   - Full Test +6.3% (post 6d) → +43.8% (Jun)
   - Mini Test +13.0% → +71.4%
   - Skill Test +8.0% → +58.6%

2. **Full Test completion rate cải thiện**: 43.1% → 44.4% → 53.1% — users hoàn thành test tốt hơn. Có thể do LP tạo motivation rõ ràng (biết khoảng cách tới target) → user có mục đích hơn khi làm test.

3. **Jun 3 tăng mạnh toàn diện** — DAU +32% và exam volume tăng +44-77%. Kỳ thi JLPT 5/7/2026 còn đúng 1 tháng → seasonal effect rõ ràng, cộng hưởng với LP v3 (daily reminder countdown + probability gap tạo urgency).

4. **Placement Test là loại test tăng mạnh nhất** (+227-414%) — kết quả trực tiếp từ Home card + LP CTA above fold. Các loại test khác tăng nhẹ → toàn bộ exam ecosystem đều hưởng lợi.

---

## 4. Ảnh hưởng tới Luyện tập (Practice)

### 4a. Practice Volume (iOS only — `preparepracticevc`)

| Period | Events/ngày | Users/ngày | Δ events | Δ users |
|--------|-------------|------------|----------|---------|
| Pre (8d) | 5,215 | 1,283 | — | — |
| Post 6d | 5,175 | 1,347 | -0.8% | **+5.0%** |
| Post Jun (1d) | 6,867 | 2,611 | **+31.7%** | **+103.5%** |

> ⚠️ `preparepracticevc` = iOS ViewController name, Android = 0 events. So sánh chỉ áp dụng iOS users.

### 4b. LP-Driven Practice Actions (Cross-platform)

| Action | Event | Pre/ngày | Post 6d/ngày | Jun/ngày | Δ Post 6d | Δ Jun |
|--------|-------|----------|-------------|----------|-----------|-------|
| **"Tiếp tục luyện thi"** (Phase 1 CTA) | `resume_exam_practice_click` | 45 | **85** | **158** | **+91%** | **+255%** |
| **"Luyện tập ngay"** (Phase 2 CTA) | `profile_prob_practice_click` | 23 | **38** | **64** | **+64%** | **+182%** |
| **Practice từ prediction** | `predicted_practice_result_click` | 195 | **204** | **304** | +5% | **+56%** |
| **Roadmap practice** | `roadmap_practice_q_scr_view` | 259 | **234** | **551** | -9.6% | **+112.8%** |

### 4c. Nhận xét

1. **Practice tổng thể ổn định → tăng**: iOS practice users +5% (post 6d) → +103.5% (Jun). Không có dấu hiệu LP v3 giảm practice activity.

2. **LP CTAs drive thêm practice**: `resume_exam_practice_click` gần gấp đôi (+91%) ngay tuần đầu, gấp 3.5× vào Jun. Đây là practice actions TRỰC TIẾP từ LP → users biết điểm yếu → tap CTA → luyện tập có mục đích.

3. **Roadmap practice giảm nhẹ ban đầu** (-9.6%) → **phục hồi mạnh tại Jun** (+112.8%). Phù hợp với pattern: LP thay thế entrance test (giảm ngắn hạn) → users tạo route tốt hơn (tăng dài hạn).

4. **Jun 3 multiplier**: Tất cả practice metrics tăng mạnh tại Jun. Nguyên nhân: kỳ thi gần + LP v3 tạo urgency rõ ràng qua countdown + probability gap → users luyện tập nhiều hơn.

---

## 5. New User Funnel Comparison

### 5a. Funnel Overview

| Metric | Pre 7d (16,234) | Post 6d (14,176) | Jun 1d (2,809) | Δ Post | Δ Jun |
|--------|-----------------|------------------|----------------|--------|-------|
| **Home card click** | 0 | 1,374 (**9.69%**) | 216 (**7.69%**) | Mới | Mới |
| **Goal set** | — | 1,546 (**10.91%**) | 478 (**17.02%**) | — | — |
| **Placement Test start** | 717 (**4.42%**) | 1,381 (**9.74%**) | 432 (**15.38%**) | **+120%** | **+248%** |
| **Predicted score** | 295 (**1.82%**) | 510 (**3.60%**) | 173 (**6.16%**) | **+98%** | **+238%** |
| **Full Test start** | 4,572 (**28.16%**) | 3,859 (**27.22%**) | 713 (**25.38%**) | -3.3% | -9.9% |
| **Full Test submit** | 2,234 (**13.76%**) | 1,883 (**13.28%**) | 349 (**12.42%**) | -3.5% | -9.7% |
| **Mini Test** | 503 (**3.10%**) | 388 (**2.74%**) | 88 (**3.13%**) | -11.6% | +1.0% |
| **Skill Test** | 736 (**4.53%**) | 620 (**4.37%**) | 111 (**3.95%**) | -3.5% | -12.8% |

### 5b. Placement Test Completion Rate (New Users)

| Period | Starts | Predictions | Completion |
|--------|--------|------------|------------|
| Pre | 717 | 295 | **41.1%** |
| Post 6d | 1,381 | 510 | **36.9%** |
| Jun | 432 | 173 | **40.0%** |

Completion rate phục hồi gần baseline tại Jun (40.0% vs 41.1%) sau drop ban đầu ở tuần 1 (36.9%). Home card drive thêm volume trong tuần đầu → drop nhẹ; users đã quen flow → completion phục hồi.

### 5c. Trend Analysis

```
Placement Test adoption (% new users):

Pre    ████░░░░░░░░░░░░  4.42%
Post   █████████░░░░░░░░  9.74%    +120%
Jun    ███████████████░░  15.38%   +248%

Full Test adoption (% new users):

Pre    ████████████████████████████  28.16%
Post   ███████████████████████████░  27.22%   -3.3% (stable)
Jun    █████████████████████████░░░  25.38%   -9.9%
```

**Key insight**: Placement Test adoption **tiếp tục tăng mạnh** theo thời gian (4.42% → 9.74% → 15.38%). Đây KHÔNG phải novelty effect — trend tăng cho thấy users mới ngày càng adopt LP flow nhiều hơn. Full Test giảm nhẹ ở Jun (-9.9%) nhưng vẫn trong biên 10% — cần theo dõi tại T+28d.

---

## 6. Market Breakdown (dùng `test_start_click`)

### 6a. Placement Test Rate per Active User

| Thị trường | Active (Pre) | Rate Pre | Active (Post 6d) | Rate Post | Δ | 🚦 |
|-----------|-------------|----------|------------------|-----------|---|-----|
| **South Korea** | 1,845 | 3.41% | 1,505 | **11.76%** | **+8.35pp (×3.4)** | 🟢 |
| **Taiwan** | 5,185 | 3.53% | 4,194 | **9.16%** | **+5.63pp (×2.6)** | 🟢 |
| **Japan** | 29,397 | 1.72% | 24,763 | **5.49%** | **+3.77pp (×3.2)** | 🟢 |
| **Vietnam** | 6,021 | 1.49% | 4,979 | **4.66%** | **+3.17pp (×3.1)** | 🟢 |
| **Indonesia** | 18,517 | 1.59% | 15,650 | **4.19%** | **+2.60pp (×2.6)** | 🟢 |

### 6b. So sánh với evaluation trước

Evaluation trước (28/5) dùng `start_placement_test_click` → undercounting Home card flow. Kết quả:
- Japan: 4.21% (thực tế 5.49%)
- Indonesia: 2.18% (thực tế 4.19%)
- South Korea: 4.83% (thực tế 11.76%)

**Mọi thị trường đều cải thiện ×2.6-3.4** khi đo bằng event đúng. Indonesia — thị trường lớn thứ 2 — từ 1.59% lên 4.19% (×2.6), giải quyết discovery gap đã identified trong báo cáo Phase 1/2.

### 6c. Additional: Prediction + Full Test by Market (Post 6d)

| Thị trường | Predictions | Prediction Rate | Home Card | Full Test | Full Test Rate |
|-----------|------------|-----------------|-----------|-----------|---------------|
| **Japan** | 606 | 2.45% | 1,626 | 3,700 | 14.94% |
| **Indonesia** | 209 | 1.34% | 631 | 2,754 | 17.60% |
| **Vietnam** | 96 | 1.93% | 260 | 525 | 10.55% |
| **Taiwan** | 201 | 4.79% | 448 | 470 | 11.21% |
| **South Korea** | 63 | 4.19% | 201 | 174 | 11.56% |

Taiwan + South Korea có prediction rate cao nhất (4-5%) — user quality cao, respond tốt với LP flow.

---

## 7. Daily Reminder Effectiveness

### 7a. CTR by State (6 ngày 21-26/5 → Jun 3)

| State | Views 6d | Clicks 6d | CTR 6d | Views Jun | Clicks Jun | CTR Jun | Trend |
|-------|----------|-----------|--------|-----------|------------|---------|-------|
| **no_score** | 6,369 | 1,231 | **19.3%** | 823 | 161 | **19.6%** | Ổn định |
| **below_target** | 1,246 | 608 | **48.8%** | 288 | 101 | **35.1%** | Giảm 🟡 |
| **above_target** | 207 | 84 | **40.6%** | 31 | 12 | **38.7%** | Ổn định |

### 7b. Nhận xét

- **no_score (19.3-19.6%)**: Ổn định — drive ~200 users/ngày vào prediction flow. Nguồn bổ sung quan trọng ngoài Home card.
- **below_target**: CTR giảm từ 48.8% xuống 35.1% — có thể do users đã thấy reminder nhiều lần (fatigue effect). Cần theo dõi; nếu tiếp tục giảm → cần variation trong messaging.
- **above_target**: Volume nhỏ (31 views/ngày Jun) nhưng CTR cao (38.7%) — users đạt target vẫn engaged.
- **Tổng pool daily reminder users tăng**: no_score views Jun 823/ngày (vs 6d avg 1,062/ngày) — giảm nhẹ vì nhiều users đã có score.

---

## 8. Platform Split (Post 6d)

| Metric | iOS (25,564 active) | Android (40,276 active) | iOS Rate | Android Rate | Gap |
|--------|---------------------|------------------------|----------|-------------|-----|
| Placement starts | 1,738 | 2,169 | **6.80%** | **5.39%** | iOS +1.41pp |
| Predictions | 900 | 678 | **3.52%** | **1.68%** | iOS **2.1×** |
| Full Test starts | 3,813 | 5,755 | 14.92% | 14.29% | Comparable |
| Full Test submits | 1,928 | 3,144 | 7.54% | 7.81% | Comparable |

**Platform gap LP completion persists**: iOS prediction rate 3.52% vs Android 1.68% — iOS **2.1× cao hơn**. Consistent với evaluation trước (2.2×). Android users bắt đầu Placement Test (5.39%) nhưng ít hoàn thành hơn iOS.

**Full Test**: Không có platform gap đáng kể — iOS 14.92% vs Android 14.29%.

→ Android LP completion bottleneck là vấn đề **specific to Placement Test flow**, không phải app-wide.

---

## 9. So sánh với Findings tuần trước

### Từ evaluation 28/5 (v4):

| Finding | Status tại 5/6 | Verdict |
|---------|----------------|---------|
| LP Placement +112% new users | **Confirmed & tăng**: 4.42% → 9.74% → **15.38%** (Jun) | 🟢 Trend tăng, không phải novelty |
| Home card = 71% entries | Consistent — Home card vẫn là driver chính | 🟢 Confirmed |
| Full Test stable | Confirmed: rate 11.7% → 11.9% → 12.8% | 🟢 Không cannibalize |
| Roadmap entrance giảm (mong đợi) | Consistent — LP thay thế entrance test | 🟢 Expected |
| P1 & P2 chưa đạt | **P2 RE-EVALUATED**: vượt target 2.8× khi dùng đúng event. P1 vẫn 🔴 | ⚠️ P2 cần update metric definition |
| Completion rate giảm | **Phục hồi**: 41.1% → 36.9% → **40.0%** (Jun) | 🟢 Phục hồi |
| Android LP gap 2.2× | **Persists**: 2.1× (iOS 3.52% vs Android 1.68%) | 🟡 Cần investigate |
| Daily reminder below_target 49.7% | **Giảm**: 48.8% → **35.1%** | 🟡 Fatigue effect |

### Từ báo cáo Phase 1/2 (26/4):

| Finding | Status tại 5/6 | Verdict |
|---------|----------------|---------|
| Served rate 1.7% (98.3% unserved) | Cải thiện nhẹ: **P1 = 1.31%** (active có prediction) | 🟡 Chậm |
| Auth wall 25% LP viewers | Chưa re-measure — vẫn là rào cản | 🔴 Chưa giải quyết |
| Placement entry rate 4.9% LP viewers | **Tăng mạnh**: dùng `test_start_click` per DAU = 4.19-5.21% | 🟢 Home card bypass LP tab |
| Indonesia discovery gap (0.75%) | **Giải quyết**: 1.59% → **4.19%** (×2.6) | 🟢 Fixed |
| Goal setting > Placement (6.2% vs 4.9%) | Consistent: goal set 10.91% vs placement 9.74% (new users) | Confirmed pattern |
| Urgency framing 2.7× roadmap | Chưa re-measure event level — roadmap practice giảm 10% ban đầu → phục hồi +113% Jun | 🟡 |
| Tracking bug C4 (Android event name) | Workaround: dùng `test_start_click`. Fix event chưa deploy | 🟡 Workaround |

---

## 10. Insights & Recommendations

### Tín hiệu tích cực

- 🟢 **P2 VƯỢT TARGET** khi đo đúng: 4,960 users/tuần (target 1,800) → 2.8×
- 🟢 **Placement Test adoption tăng liên tục**: 4.42% → 9.74% → 15.38% — KHÔNG phải novelty effect
- 🟢 **Tất cả loại exam tăng**: Full +6-44%, Mini +13-71%, Skill +8-59%
- 🟢 **Full Test completion cải thiện**: 43.1% → 44.4% → 53.1% — LP tạo motivation
- 🟢 **Practice tăng qua LP CTAs**: resume +91-255%, prob +64-182%
- 🟢 **Engagement ổn định**: rate 70%, sessions/user +1.8%
- 🟢 **Mọi market cải thiện ×2.6-3.4** — không có market bị ảnh hưởng tiêu cực
- 🟢 **Indonesia discovery gap giải quyết**: 1.59% → 4.19%
- 🟢 **Placement completion phục hồi**: 36.9% → 40.0%
- 🟢 **Jun cộng hưởng seasonal**: Kỳ thi T7 + LP countdown + probability gap → tăng toàn diện

### Vấn đề cần giải quyết

- 🔴 **P1 vẫn xa target**: 1.31% (target 5%) — tăng 2× nhưng cần 7.6× tổng cộng
- 🟡 **Android LP completion gap**: iOS 3.52% vs Android 1.68% — persist từ tuần 1
- 🟡 **Daily reminder fatigue**: below_target CTR giảm 48.8% → 35.1%
- 🟡 **LP served rate giảm nhẹ**: 44.6% → 38.7% — ít users mở LP tab (Home card thay thế?)
- 🟡 **3 tracking gaps chưa fix** từ evaluation trước
- 🔴 **Auth wall chưa giải quyết**: 25% LP viewers chưa login → không thể dùng LP

### Đề xuất cập nhật

| # | Action | Owner | Priority | Linked Metric | Status |
|---|--------|-------|----------|---------------|--------|
| 1 | **Update P2 metric definition** → chuyển sang `test_start_click`, retire `start_placement_test_click` cho P2 | PO + BA | P0 | P2 | **MỚI** — P2 thực tế đã 🟢 |
| 2 | Implement `home_prediction_card_view` | Dev Mobile | P0 | M1 | Từ eval trước — chưa fix |
| 3 | Investigate Android LP completion bottleneck | Dev Android + PO | P1 | Platform parity | Từ eval trước — persist |
| 4 | Explore P1 interventions: guest preview / LP default tab | PO + Design | P1 | P1 | **MỚI** — P1 cần leap |
| 5 | Daily reminder messaging variation (chống fatigue) | PO + Content | P2 | M5 | **MỚI** |
| 6 | **Full evaluation T+28d** dùng `test_start_click`, market × platform | PO TrungTK | P0 | All | **13/6/2026** — 8 ngày nữa |
| 7 | Auth wall reduction: guest LP preview | PO + Dev | P2 | P1 | Từ Phase 1/2 report |

---

## 11. Raw Data

### Daily Funnel (BQ — clean days only)

| Ngày | DAU | LP Viewers | Home Card | Placement | Predictions | Goals | Full Test | Full Submit | Mini | Skill |
|------|-----|-----------|-----------|-----------|------------|-------|-----------|-------------|------|-------|
| 21/5 | 17,345 | 7,355 | 862 | 740 | 281 | 845 | 2,130 | 1,086 | 257 | 313 |
| 22/5 | 16,405 | 6,851 | 830 | 721 | 265 | 828 | 1,887 | 939 | 213 | 298 |
| 23/5 | 15,530 | 6,459 | 766 | 654 | 253 | 755 | 1,935 | 1,032 | 228 | 275 |
| 24/5 | 15,705 | 6,353 | 806 | 704 | 312 | 796 | 1,964 | 1,067 | 213 | 295 |
| 25/5 | 16,292 | 6,648 | 724 | 645 | 251 | 748 | 1,845 | 898 | 211 | 304 |
| 26/5 | 17,558 | 7,335 | 757 | 674 | 247 | 768 | 2,010 | 994 | 217 | 290 |
| *(27/5-2/6: BQ export gap)* | | | | | | | | | | |
| 3/6 | 20,816 | 8,061 | 868 | 1,084 | 430 | 1,231 | 2,654 | 1,409 | 317 | 395 |

### GA4 API Engagement (selected days)

| Ngày | Active Users | Sessions | Engagement Rate | Session Duration (s) | Sessions/User |
|------|-------------|----------|-----------------|---------------------|---------------|
| 5/5 | 16,128 | 24,622 | 0.71 | 1,283 | 1.53 |
| 5/10 | 13,355 | 19,908 | 0.70 | 1,554 | 1.49 |
| 5/15 | 14,774 | 22,251 | 0.70 | 1,369 | 1.51 |
| 5/21 | 16,868 | 24,905 | 0.71 | 1,281 | 1.48 |
| 5/26 | 16,898 | 26,762 | 0.72 | 1,325 | 1.58 |
| 5/31 | 16,978 | 24,952 | 0.66 | 1,368 | 1.47 |
| 6/3 | 20,421 | 34,022 | 0.70 | 1,473 | 1.67 |
| 6/4 | 20,258 | 30,416 | 0.53 | 1,636 | 1.50 |

### Daily Reminder (6d: 21-26/5)

| State | Views (users) | Clicks (users) | CTR |
|-------|--------------|----------------|-----|
| no_score | 6,369 | 1,231 | 19.3% |
| below_target | 1,246 | 608 | 48.8% |
| above_target | 207 | 84 | 40.6% |

### Daily Reminder (Jun 3)

| State | Views (users) | Clicks (users) | CTR |
|-------|--------------|----------------|-----|
| no_score | 823 | 161 | 19.6% |
| below_target | 288 | 101 | 35.1% |
| above_target | 31 | 12 | 38.7% |

### New User Funnel Pre vs Post

| Metric | Pre 7d (16,234) | Post 6d (14,176) | Jun 1d (2,809) |
|--------|-----------------|------------------|----------------|
| Home card click | 0 | 1,374 (9.69%) | 216 (7.69%) |
| Goal set | — | 1,546 (10.91%) | 478 (17.02%) |
| Placement start | 717 (4.42%) | 1,381 (9.74%) | 432 (15.38%) |
| Prediction | 295 (1.82%) | 510 (3.60%) | 173 (6.16%) |
| Full Test start | 4,572 (28.16%) | 3,859 (27.22%) | 713 (25.38%) |
| Full Test submit | 2,234 (13.76%) | 1,883 (13.28%) | 349 (12.42%) |
| Mini Test | 503 (3.10%) | 388 (2.74%) | 88 (3.13%) |
| Skill Test | 736 (4.53%) | 620 (4.37%) | 111 (3.95%) |

---

*Evaluation v2 generated 2026-06-05 — Migii Product Team*
*Event mapping: `test_start_click` (code-verified, xem eval v1 Section 8-9)*
*BQ data: clean periods 21-26/5 + 3/6. GA4 API: continuous 5/5-4/6*
*Next: Full T+28d evaluation 13/6/2026 với đầy đủ BQ data*
