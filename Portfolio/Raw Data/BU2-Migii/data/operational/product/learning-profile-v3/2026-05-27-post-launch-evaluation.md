# Post-Launch Evaluation — Learning Profile v3 — 16/5 to 26/5

**Feature**: learning-profile-v3 — Prediction Visibility & Goal Clarity
**Product**: JLPT | **GA4 Property**: 217236032
**Evaluation period**: 16/5 → 26/5/2026 (11 ngày) — **Early Signal**
**Pre-launch baseline**: 5/5 → 11/5/2026 (7 ngày, clean)
**Post-launch clean**: 21/5 → 26/5/2026 (6 ngày, sau tracking gap)
**Ship date**: 16/5/2026 | **Feature active from**: ~20/5/2026
**Generated**: 2026-05-27 | Updated: 2026-05-28 (v3 — code-verified)
**Source**: BigQuery `mytest-1cbde.analytics_217236032` + GA4 API cross-validated
**PRD**: [[2026-05-learning-profile-v3-prd-draft-v2]]
**Tracking page**: [[2026-05-learning-profile-v3-tracking]]

> ⚠️ **Early signal** — 6 ngày clean data (21-26/5). Cần đánh giá lại T+28d (13/6) để kết luận chính thức.
>
> ⚠️ **Tracking gap 13-18/5**: Release rollout khiến TOÀN BỘ events gần như chết (17/5: 30 active users, 0 new users). So sánh dùng clean periods: pre 5-11/5 vs post 21-26/5.
>
> ⚠️ **Event measurement correction (v3)**: Codebase review phát hiện `start_placement_test_click` chỉ fire từ LP tab, KHÔNG fire cho Home card flow. Event đúng cho Placement Test starts là `test_start_click` (fire tại `OverviewTestPersonalActivity` / `OverviewAdaptiveTestVM` — chỉ Placement Test, không bao gồm Full/Mini/Skill). Xem Section 8 để biết chi tiết.

---

## 1. Kết quả tổng quan

### 1a. New User Metrics (code-verified, clean periods)

| Metric | Event đo (code-verified) | Pre 7d (5-11/5) | Post 6d (21-26/5) | Δ | 🚦 |
|--------|-------------------------|-----------------|-------------------|---|----|
| **Tỉ lệ new user làm Placement Test** | `test_start_click` | 745/16,234 = **4.59%** | 1,381/14,176 = **9.74%** | **+5.15pp (+112%)** | 🟢 |
| **Tỉ lệ new user có predicted score** | `predict_score_loading_view_scr` | 312/16,234 = **1.92%** | 510/14,176 = **3.60%** | **+1.68pp (+87.5%)** | 🟢 |
| Test completion (start → prediction) | loading / test_start | 312/745 = **41.9%** | 510/1,381 = **36.9%** | -5.0pp | 🟡 |

### 1b. All-User Metrics (PRD success criteria)

| Metric | Baseline | Target | Actual (11d) | Δ vs Baseline | 🚦 |
|--------|----------|--------|-------------|---------------|-----|
| **P1**: % active có predicted score | 0.66% (11d match) | ≥5% MAU | **1.19%** | +0.53pp (1.8×) | 🔴 |
| **P2**: Placement Test starts/tuần (old event) | ~887/tuần | ≥1,800/tuần | **~1,092/tuần** | +23.1% | 🔴 |
| **M1**: Home card CTR | 0 | — | ❌ Không đo được | Thiếu view event | ⚠️ |
| **M2**: LP served rate | 47.7% | Monitor (drop >5pp) | **44.0%** | -3.7pp | 🟢 |
| **M3**: Goal completion rate | — | Monitor | — | 4.2× daily rate | 🟢 |
| **M5**: Daily reminder CTR (no_score) | 0 | — | **19.6%** | Mới | 🟢 |
| **M5**: Daily reminder CTR (below_target) | 0 | — | **49.7%** | Mới | 🟢 |
| **M5**: Daily reminder CTR (above_target) | 0 | — | **40.2%** | Mới | 🟢 |
| **G3**: Full Test starts (guardrail) | 756/ngày | Drop >10% | **1,070/ngày** | +41.5% | 🟢 |

### 1c. Verdict

**New users**: LP v3 hiệu quả rõ ràng — Placement Test starts **+112%**, predicted score **+87.5%** (code-verified events, clean periods).

**All users (PRD targets)**: P1 = 1.19% (target 5%) và P2 = ~1,092/tuần (target 1,800) — chưa đạt target tuyệt đối nhưng trend tích cực. P2 đo bằng `start_placement_test_click` bị **undercounting** vì event không fire cho Home card flow (chiếm ~71% entries post-launch).

**Cross-validation**: BQ vs GA4 API consistent (new users: <1.2% sai lệch; P1: 1.19% vs 1.21%). Data reliable.

---

## 2. Chi tiết New User Analysis

### Tại sao đo bằng `test_start_click` và `predict_score_loading_view_scr`?

| Event | Ý nghĩa | Tại sao dùng/không dùng |
|-------|---------|------------------------|
| `test_start_click` | Click "Bắt đầu" trên màn overview Placement Test | ✅ Fire cho MỌI entry point (Home card + LP tab). Chỉ Placement Test (code confirmed) |
| `start_placement_test_click` | Click CTA trên LP tab | ❌ Chỉ fire từ LP tab — miss 71% entries qua Home card |
| `predict_score_loading_view_scr` | Loading screen tính điểm dự đoán | ✅ Chỉ fire khi prediction freshly calculated. Không fire khi re-visit LP |
| `predict_score_result_view_scr` | Xem màn kết quả prediction | ❌ Có thể fire khi re-visit → overcounting |

### New User Funnel (post 21-26/5)

```
New users ─────────────────── 14,176
  │
  ├── Click Home card ─────── 1,630 (11.5% new users)
  │
  ├── Set goal ────────────── 1,822 (12.9%)
  │
  ├── Start Placement Test ── 1,381 (9.74%)     🟢 +112% vs pre 4.59%
  │     ├── từ LP tab (start_placement_test_click): ~400 est.
  │     └── từ Home card flow: ~980 est. (71%)
  │
  └── Có predicted score ──── 510 (3.60%)        🟢 +87.5% vs pre 1.92%
```

### Placement Test completion rate

| | Pre | Post | Δ |
|---|---|---|---|
| Started test (`test_start_click`) | 745 | 1,381 | +85.4% |
| Got prediction (`predict_score_loading`) | 312 | 510 | +63.5% |
| **Completion rate** | **41.9%** | **36.9%** | -5.0pp 🟡 |

Completion rate giảm nhẹ 5pp. Nhiều user hơn bắt đầu test (do Home card drive volume) nhưng tỉ lệ bỏ giữa chừng cao hơn một chút. Đây là trade-off chấp nhận được vì tổng prediction tăng +63.5%.

---

## 3. Chi tiết All-User Metrics

### P1: % active users có predicted score

- **Formula**: Distinct `predict_score_result_view_scr` / Distinct `session_start`
- **Actual (16-26/5, 11d)**: **1.19%** (932 / 78,570)
- **Baseline (5-15/5, 11d match)**: **0.66%** (552 / 83,030)
- **Cross-validate GA4 API**: 1,370 / 113,336 = **1.21%** ✅
- **Target**: ≥5%
- **Progress**: (1.19 − 0.66) / (5 − 0.66) = **12.2%** → 🔴
- **Nhận xét**: Tăng 1.8× nhưng vẫn cách xa target 5%. Cần thêm thời gian (T+28d) và có thể cần interventions bổ sung.

### P2: Placement Test starts/tuần

> ⚠️ **Event chính xác**: `start_placement_test_click` + `btnStartPlacementTest` chỉ đo LP tab entry. Dùng `test_start_click` cho tổng Placement Test starts.

- **Measured by `start_placement_test_click`**: ~1,092/tuần post vs ~887/tuần pre (+23.1%) — **UNDERCOUNTING**, miss Home card flow
- **Target**: ≥1,800/tuần — cần re-evaluate bằng `test_start_click` ở T+28d

### M1: Home Prediction Card CTR

- **Actual**: ❌ **Không đo được** — `home_prediction_card_view` (impression) chưa implement. Chỉ có click: 6,842 events, 5,179 unique users.
- **Daily clicks** (20-26/5): trung bình ~792/ngày
- **Action**: Dev implement `home_prediction_card_view` event.

### M2: LP Served Rate (Guardrail)

- **Post (11d)**: **44.0%** (34,581 / 78,570)
- **Baseline**: 47.7%
- **Delta**: -3.7pp — trong ngưỡng an toàn (<5pp) → 🟢

### M5: Daily Reminder CTR

> Event naming khác SRS: dev dùng event riêng theo state (`daily_reminder_{state}_scr_view`) thay vì param `case`.

| State | Views (users) | Clicks (users) | CTR |
|-------|--------------|----------------|-----|
| no_score | 7,400 | 1,447 | **19.6%** |
| below_target | 1,430 | 710 | **49.7%** |
| above_target | 224 | 90 | **40.2%** |

below_target user phản ứng mạnh nhất (49.7% CTR). `no_score` CTR 19.6% drive ~1,447 users vào prediction flow — nguồn bổ sung quan trọng ngoài Home card.

### G3: Full Test Starts (Guardrail)

- **Pre daily**: 756/ngày → **Post daily**: 1,070/ngày → **+41.5%** 🟢
- LP v3 không cannibalize core practice.

---

## 4. Cross-Test Comparison — New Users (code-verified, 3-day window)

### 4a. Tỉ lệ / tổng new users (cross-platform)

| Feature              | Metric                | Event (code-verified)                    |  Pre 7d (16,234)   |  Post 6d (14,176)  | Δ         | 🚦  |
| -------------------- | --------------------- | ---------------------------------------- | :----------------: | :----------------: | --------- | :-: |
| **LP Placement**     | Start                 | `test_start_click`                       |  734 (**4.52%**)   | 1,365 (**9.63%**)  | **+113%** | 🟢  |
| **LP Placement**     | Complete → prediction | `predict_score_loading_view_scr`         |  307 (**1.89%**)   |  506 (**3.57%**)   | **+89%**  | 🟢  |
| **Full Test**        | Start                 | `trial_exam_jlpt_full_test_start_click`  | 4,601 (**28.34%**) | 3,839 (**27.08%**) | -4.4%     | 🟢  |
| **Full Test**        | Submit                | `trial_exam_jlpt_full_test_submit_click` | 2,249 (**13.85%**) | 1,873 (**13.21%**) | -4.6%     | 🟢  |
| **Roadmap**          | Flow start            | `roadmap_get_started_click`              | 1,774 (**10.93%**) | 1,300 (**9.17%**)  | -16.1%    | 🟡  |
| **Roadmap Entrance** | Complete              | `roadmap_finish_scr_view`                | 1,040 (**6.40%**)  |  579 (**4.08%**)   | -36.3%    | 🟡  |

### 4b. Completion rate (start → complete)

| Feature | Formula | Pre | Post | Δ | 🚦 |
|---------|---------|:---:|:---:|---|:---:|
| **LP Placement** | prediction / test_start | 307/734 = **41.8%** | 506/1,365 = **37.1%** | -4.7pp | 🟡 |
| **Full Test** | submit / start | 2,249/4,601 = **48.9%** | 1,873/3,839 = **48.8%** | -0.1pp | 🟢 |
| **Roadmap** | entrance_finish / get_started | 1,040/1,774 = **58.6%** | 579/1,300 = **44.5%** | -14.1pp | 🟡 |

> ⚠️ **Correction Roadmap completion**: Report trước tính `overviewentrancetestvc` → `resultentrancetestvc` = 95.7%. Sai vì: (1) events chỉ iOS (ViewController names), (2) đo view→view không phải start→complete. Đúng: `roadmap_get_started_click` → `roadmap_finish_scr_view` = **58.6%** pre → **44.5%** post (cả 2 platforms).
>
> ⚠️ **Roadmap event caveat**: `roadmap_finish_scr_view` trên iOS fire ở 2 nơi (code-verified): `OverviewEntranceTestVC` (LP-skip path) + `RoadmapEntranceResultVC` (actual test result). Post-launch data có thể bao gồm LP-skip users → real entrance test completions có thể thấp hơn 579.

### 4c. Platform split (Post 6d — new users có ≥1 tracked event)

| Feature | Metric | Android (3,375) | iOS (2,014) |
|---------|--------|:---:|:---:|
| **LP Placement** start | `test_start_click` | 823 (24.4%) | 542 (26.9%) |
| **LP Placement** complete | `predict_score_loading` | 220 (6.5%) | 286 (14.2%) |
| **Full Test** start | `full_test_start_click` | 2,436 (72.2%) | 1,403 (69.7%) |
| **Full Test** submit | `full_test_submit_click` | 1,216 (36.0%) | 657 (32.6%) |
| **Roadmap** flow start | `roadmap_get_started` | 804 (23.8%) | 496 (24.6%) |
| **Roadmap Entrance** finish | `roadmap_finish_scr_view` | 153 (4.5%) | 426 (21.2%) |

> ⚠️ iOS `roadmap_finish_scr_view` = 426 bao gồm LP-skip path (`OverviewEntranceTestVC.swift:254`). iOS entrance test thực sự ≈ `resultentrancetestvc` = 286 users.
>
> Platform gap LP Placement completion: **iOS 14.2% vs Android 6.5%** — iOS conversion tốt hơn 2.2×. Cần investigate Android LP completion bottleneck.

### 4d. Nhận xét cross-test

1. **LP Placement Test cải thiện lớn nhất** (+113% start, +89% complete) — kết quả trực tiếp của Home card + above-fold CTA. Trước LP v3 chỉ 4.52% new users thử, giờ 9.63%.

2. **Full Test ổn định** (27-28% start rate, completion 48.8-48.9%) — vẫn là test phổ biến nhất, gấp ~3× LP Placement. LP v3 không cannibalize.

3. **Roadmap entrance giảm (-36.3%) — kết quả MONG ĐỢI**. LP v3 thiết kế để users có LP data skip entrance test khi vào Roadmap (PRD scope). Entrance test giảm vì LP đang thay thế vai trò đánh giá năng lực ban đầu.

4. **Roadmap completion rate giảm mạnh hơn (-14.1pp)** — do LP-skip path inflate iOS data + ít users thực sự cần làm entrance test. Roadmap flow start chỉ giảm nhẹ (-16.1%) → users vẫn vào Roadmap nhưng bớt cần entrance test.

5. **LP Placement vẫn có room to grow**: so với Full Test (27%) thì LP Placement (9.63%) còn thấp ~3×. Cải thiện Home card CTA + giảm friction goal-first flow có thể tiếp tục tăng.

---

## 5. Market Breakdown (Post-launch 11d, `start_placement_test_click` only — cần re-measure bằng `test_start_click`)

| Thị trường | Active | LP Viewers | Placement Starts | Predictions | Home Card Clicks | Entry Rate | Baseline | Δ |
|-----------|--------|-----------|-----------------|------------|-----------------|------------|----------|----|
| **Japan** | 28,008 | 7,673 | 323 | 329 | 1,868 | **4.21%** | 6.68% | -2.5pp 🟡 |
| **Indonesia** | 17,827 | 11,272 | 246 | 121 | 751 | **2.18%** | 0.75% | +1.43pp 🟢 |
| **Vietnam** | 5,698 | 1,913 | 54 | 64 | 305 | **2.82%** | 3.12% | -0.3pp 🟢 |
| **Taiwan** | 4,742 | 1,433 | 101 | 141 | 537 | **7.05%** | 9.36% | -2.3pp 🟡 |
| **South Korea** | 1,723 | 952 | 46 | 37 | 238 | **4.83%** | 10.10% | -5.3pp 🔴 |

> Ghi chú: Placement Starts ở bảng trên dùng `start_placement_test_click` (LP tab only) → undercounting cho tất cả markets. Cần re-measure bằng `test_start_click` tại T+28d.

- **Indonesia** 🟢: Entry rate gần ×3 (0.75% → 2.18%) — Home card giải quyết discovery gap tại market lớn nhất.
- **Japan & Taiwan** 🟡: Entry rate giảm khi đo bằng event cũ — có thể do Home card flow fire event khác. Cần verify lại bằng `test_start_click`.

---

## 6. Event Implementation Gaps

| # | Issue | Severity | Action |
|---|-------|----------|--------|
| 1 | `home_prediction_card_view` chưa implement → không đo Home card CTR (M1) | **High** | Dev implement event impression |
| 2 | `start_placement_test_click` không fire cho Home card → Placement flow → P2 bị undercounting 71% | **Critical** | Dev fire `start_placement_test_click` tại `OverviewTestPersonalActivity` (cả Android + iOS) HOẶC tracking page chuyển sang dùng `test_start_click` |
| 3 | Param `source=home/lp` trên placement events chưa implement | **High** | Dev thêm param — code đã có `RouteV4Extras.EXTRA_SOURCE` nhưng chưa log vào GA4 |
| 4 | Daily reminder event naming khác SRS: event riêng thay vì param `case` | **Medium** | Tracking page cần update mapping |
| 5 | Tracking gap 13-18/5 — toàn bộ events chết trong 6 ngày release rollout | **Info** | Đã xảy ra, cần lưu ý khi so sánh data pre/post |

---

## 7. Insights & Recommendations

### Tín hiệu tích cực
- 🟢 **LP Placement Test starts +113% cho new users** (code-verified: 4.52% → 9.63%) — cải thiện lớn nhất trong 3 loại test
- 🟢 **Predicted score +89% cho new users** (1.89% → 3.57%)
- 🟢 **Home card là driver chính**: ~71% Placement Test entries post-launch đến từ Home card flow
- 🟢 **Full Test ổn định** (27-28%, -4.4%) — LP v3 không cannibalize core exam practice
- 🟢 **Roadmap entrance giảm = mong đợi** (-36.3%) — LP thay thế vai trò entrance test
- 🟢 **Daily reminder CTR xuất sắc**: below_target 49.7%
- 🟢 **Full Test starts tăng +41.5%** overall

### Vấn đề cần giải quyết
- 🔴 **P1 & P2 (PRD targets) chưa đạt**: 1.19% MAU (target 5%), ~1,092 starts/tuần (target 1,800) — cần thêm thời gian
- 🟡 **LP completion rate giảm nhẹ**: 41.8% → 37.1% — Home card drive thêm volume nhưng một phần users bỏ giữa chừng
- 🟡 **Roadmap completion rate giảm**: 58.6% → 44.5% — cần clarify do LP-skip inflate hay real drop
- 🟡 **Platform gap LP completion**: iOS 14.2% vs Android 6.5% — Android conversion thấp hơn 2.2×
- 🟡 **Tracking gaps**: 3 events quan trọng chưa implement đúng (xem Section 6)

### Đề xuất tiếp theo

| # | Action | Owner | Deadline | Linked Metric |
|---|--------|-------|----------|---------------|
| 1 | Fix tracking: fire `start_placement_test_click` cho Home card flow HOẶC chuyển P2 sang `test_start_click` | Dev + BA | Sprint hiện tại | P2 |
| 2 | Implement `home_prediction_card_view` event | Dev Mobile | Sprint hiện tại | M1 |
| 3 | Thêm param `source=home/lp` — code có `EXTRA_SOURCE` nhưng chưa gửi GA4 | Dev Mobile | Sprint hiện tại | P2 source breakdown |
| 4 | Investigate Android LP completion bottleneck (6.5% vs iOS 14.2%) | Dev Android + PO | W23 | Platform parity |
| 5 | Investigate Roadmap completion drop: real decline hay LP-skip inflate? | PO + BA | W23 | Section 4 |
| 6 | Full evaluation T+28d (13/6) dùng `test_start_click` cho P2, thêm market × platform breakdown | PO TrungTK | 2026-06-13 | P1, P2 |

---

## 8. Raw Data

### Full Funnel Pre vs Post (all users)

| Period | Active Users | LP Viewers | Placement Starts (old event) | Prediction Viewers | Goal Completions | Full Test Starts |
|--------|-------------|-----------|------------------------------|-------------------|-----------------|-----------------|
| Pre 28d (18/4-15/5) | 138,115 | 65,897 | 3,379 | 917 | 3,176 | 21,158 |
| Post 11d (16/5-26/5) | 78,570 | 34,581 | 1,098 | 932 | 5,223 | 11,768 |
| **Post daily rate** | **7,143** | **3,144** | **100** | **85** | **475** | **1,070** |
| **Pre daily rate** | **4,933** | **2,353** | **121** | **33** | **113** | **756** |

### Home Card Daily Performance (post-launch)

| Ngày | Home Card Clicks | Prediction Viewers | Placement Starts (old) |
|------|-----------------|-------------------|----------------------|
| 20/5 | 802 | 152 | 182 |
| 21/5 | 862 | 168 | 143 |
| 22/5 | 830 | 141 | 164 |
| 23/5 | 766 | 147 | 122 |
| 24/5 | 806 | 173 | 157 |
| 25/5 | 724 | 151 | 200 |
| 26/5 | 757 | 169 | 150 |

### Daily Reminder Breakdown

| State | Views (users) | Clicks (users) | CTR |
|-------|--------------|----------------|-----|
| no_score | 7,400 | 1,447 | 19.6% |
| below_target | 1,430 | 710 | 49.7% |
| above_target | 224 | 90 | 40.2% |

### New User Event Pattern (prediction users only)

**Pre (5-11/5) — 164 new users có prediction:**

| Event | Users | % |
|-------|-------|---|
| predict_score_loading_view_scr | 155 | 94.5% |
| test_start_click | 155 | 94.5% |
| start_placement_test_click | 120 | 73.2% |
| btnStartPlacementTest | 15 | 9.1% |
| pofile_tab_view_scr | 164 | 100% |

**Post (21-26/5) — 212 new users có prediction:**

| Event | Users | % |
|-------|-------|---|
| predict_score_loading_view_scr | 206 | 97.2% |
| test_start_click | 204 | 96.2% |
| start_placement_test_click | 51 | 24.1% |
| profile_start_test_click | 9 | 4.2% |
| pofile_tab_view_scr | 89 | 42.0% |

→ Pre: 87% test starters fire `start_placement_test_click` (LP tab entry)
→ Post: chỉ 29% fire `start_placement_test_click` — **71% đi qua Home card flow** (không fire event CTA truyền thống)

---

## 9. Codebase Verification — Event Flow (v3)

### Verified từ source code (Android + iOS, branch `main`):

**`test_start_click`** — Placement Test ONLY:
- Android: `OverviewTestPersonalActivity.kt:34` — click "Bắt đầu" trên overview, params: `IS_LEARN_PROFILE=true`, 15-25 câu, 20-29 phút
- iOS: `OverviewAdaptiveTestVM.swift:49` — cùng màn hình overview
- Fire cho MỌI entry point (Home card + LP tab + Roadmap)

**`start_placement_test_click`** — LP tab CTA ONLY:
- Android: `PersonalLearningProfileFragment.kt:112` — click `btnStartPlacementTest` trên LP tab
- iOS: `LearningProfileVC.swift:711` — click CTA trên LP
- KHÔNG fire khi user đến từ Home card

**`home_prediction_card_click`** — Home card:
- Android: `PracticeFragment.java:552` — click CTA → navigate thẳng `SetTargetActivity` (skip LP tab)

**Full/Mini/Skill Test** — event names khác hoàn toàn:
- Full: `trial_exam_jlpt_full_test_start_click` (Android: `PrepareTestActivity.java:357`, iOS: `JLPTPrepareView2.swift:101`)
- Mini: `trial_exam_jlpt_mini_test_start_click`
- Skill: `trial_exam_jlpt_skill_test_start_click`

### Flow diagram (code-verified):

```
[Home card] → home_prediction_card_click → SetTargetActivity → OverviewTestPersonal → test_start_click → TestEvaluate → PredictScore → predict_score_loading_view_scr

[LP tab]    → start_placement_test_click → SetTargetActivity → OverviewTestPersonal → test_start_click → TestEvaluate → PredictScore → predict_score_loading_view_scr

[Full Test] → trial_exam_jlpt_full_test_start_click (event KHÁC, Activity KHÁC)
```

### Kết luận code review:
- `test_start_click` = event đúng cho ALL Placement Test starts
- `start_placement_test_click` = chỉ 1 trong nhiều entry points → undercounting post-launch
- `predict_score_loading_view_scr` = event đúng cho "prediction freshly calculated"
- Không có risk lẫn với Full/Mini/Skill Test (event names và Activities hoàn toàn khác)

---

## 10. Verification Log

| # | Version | Issue | Trước | Sau | Method |
|---|---------|-------|-------|-----|--------|
| 1 | v1→v2 | P1 baseline dùng 28d vs 11d | 0.76% | **0.66%** (11d match) | BQ: pre 5-15/5 vs post 16-26/5 |
| 2 | v1→v2 | Home card funnel dùng tổng starts | 21% conversion | **5.58%** (user-level join) | BQ: JOIN home_clickers ∩ placement_starters |
| 3 | v1→v2 | P2 baseline bao gồm tracking gap | +14.7% | **+23.1%** (clean) | BQ: loại 13-18/5 gap |
| 4 | v1→v2 | Tracking gap scope | Chỉ placement | **Toàn bộ events** chết 13-18/5 | BQ: daily all-events scan |
| 5 | v1→v2 | BQ vs GA4 API | Chỉ BQ | BQ 1.19% ≈ GA4 1.21% ✅ | GA4 run_report |
| 6 | v2→v3 | Prediction source sai | "49% từ Full Test" | **96.8% đã làm Placement** (prerequisite) | BQ: user-level join all placement events since Apr |
| 7 | v2→v3 | `predict_score_result_view_scr` overcounting | Dùng cho prediction rate | **`predict_score_loading_view_scr`** (chỉ fresh calc) | BQ: cross-check loading vs result events |
| 8 | v2→v3 | `start_placement_test_click` undercounting | Dùng cho placement rate → giảm 35% 🔴 | **`test_start_click`** → tăng 112% 🟢 | **GitLab code review** Android + iOS: `OverviewTestPersonalActivity` chỉ cho Placement, Home card skip LP tab CTA |
| 9 | v2→v3 | Exposure window bias | Period-level count | **3-day post-first_open window** | BQ: timestamp diff ≤ 3 days |
| 10 | v2→v3 | New user contamination from gap | 252 prediction users incl. gap users | **Post 21-26/5** (loại gap) = 14,176 clean new users | BQ: shift post start to 21/5 |
| 11 | v3→v4 | Roadmap completion = 95.7% | `overviewentrancetestvc`→`resultentrancetestvc` (iOS only, view→view) | **58.6%** pre → **44.5%** post (`get_started`→`finish_scr_view`, cross-platform) | **GitLab code review** + BQ platform split |
| 12 | v3→v4 | Roadmap entrance events cross-platform | Assumed cross-platform | `overviewentrancetestvc`/`resultentrancetestvc` = **iOS only**. Android dùng `roadmap_finish_scr_view` (RouteEntranceActivity.java:152, không có start event) | GitLab: RouteEntranceActivity.java |
| 13 | v3→v4 | `roadmap_finish_scr_view` iOS inflate | Assumed entrance test only | iOS fire ở **2 nơi**: `OverviewEntranceTestVC.swift:254` (LP-skip) + `RoadmapEntranceResultVC.swift:289` (real test) | GitLab: iOS code review |

---

*Evaluation generated by `/evaluate-feature` skill — Migii Product Team*
*Event mapping source: Tracking page + codebase verification (Android `eup-repo/migii_jlpt_android`, iOS `eup-repo/migii_jlpt_ios`, branch `main` — migrated từ GitLab sang GitHub)*
*Cross-validated: BQ vs GA4 API (<1.2% sai lệch)*
*Version: v4 (code-verified + cross-test comparison) — 2026-05-28*
*Next evaluation: T+28d = 13/6/2026*
