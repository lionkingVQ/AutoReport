# Post-Launch Evaluation — Learning Profile v3 — 21/5 to 9/6

**Feature**: learning-profile-v3 — Prediction Visibility & Goal Clarity
**Product**: JLPT | **GA4 Property**: 217236032
**Evaluation period**: 21/5 → 9/6/2026 (20 ngày)
**Pre-launch baseline**: 5/5 → 15/5/2026 (11 ngày)
**Ship date**: 16/5/2026
**Generated**: 2026-06-10 | Source: GA4 API + BQ cross-validated
**Event source**: Tracking page + code-verified corrections
**PRD**: [[2026-05-learning-profile-v3-prd-draft-v2]]
**Tracking page**: [[2026-05-learning-profile-v3-tracking]]
**Evaluation trước**: bản 28/5 (v4) + bản 05/6 (v2) — đã gộp vào báo cáo này, file cũ đã xoá (xem git history)
**eUp Docs PRD**: https://baocao.eup.ai/dashboard/docs/spaces/migii-jlpt (page cũ: 109084969)

---

## 1. Kết quả tổng quan

| # | Metric | Baseline | Target | Actual (20d) | Δ vs Baseline | 🚦 |
|---|--------|----------|--------|-------------|---------------|-----|
| **P1** | % active có predicted score | 0.66% | ≥5% MAU | **1.53%** (3,288/215,147) | +0.87pp (+132%) | 🔴 |
| **P2** ⚠️ | Placement starts/tuần (old events) | ~920/tuần | ≥1,800/tuần | **1,196 users/tuần** | +30% | 🔴 |
| **P2★** | Placement starts/tuần (`test_start_click`) | 1,406/tuần | ≥1,800/tuần | **6,099 users/tuần** | **+334%** | 🟢🟢 |
| **M1** | Home card CTR | 0 | Monitor | **❌ Không đo được** | view event chưa implement | ⚠️ |
| **M2** | LP served rate | 44.6% | Drop >5pp | **36.6%** (78,699/215,147) | -8.0pp | 🔴 |
| **M3** | Goal completion rate | 82.2% | Monitor | **84.4%** (19,307/22,881) | +2.2pp | 🟢 |
| **M4** ⚠️ | Placement completion rate (old events) | 44.8% | Monitor | **205%** (broken) | Overcounting | ⚠️ |
| **M4★** | Placement completion rate (`test_start_click` → `loading`) | 44.8% | Monitor | **40.3%** (7,024/17,424) | -4.5pp | 🟡 |
| **M5a** | Daily reminder CTR — no_score | 0 | Monitor | **21.4%** (3,348/15,673 users) | Mới | 🟢 |
| **M5b** | Daily reminder CTR — below_target | 0 | Monitor | **45.4%** (1,658/3,653 users) | Mới | 🟢 |
| **M5c** | Daily reminder CTR — above_target | 0 | Monitor | **37.5%** (190/506 users) | Mới | 🟢 |

> ⚠️ **P2 và M4 có 2 dòng**: dòng ⚠️ = tính theo tracking page definition (sai), dòng ★ = tính theo code-verified event `test_start_click`.

**Verdict**: Feature đạt **5/7** metrics khả dụng (P2★, M3, M5a, M5b, M5c). P1 chưa đạt target tuyệt đối nhưng tăng +132%. M2 vượt ngưỡng monitoring.

---

## 2. Chi tiết từng metric

### P1: % MAU có predicted score

- **Formula (tracking page)**: `DISTINCT(predict_score_result_view_scr)` / `DISTINCT(session_start)`
- **Actual (21/5→9/6, 20d)**: **1.53%** (3,288 users có score / 215,147 active users)
- **Baseline (5/5→15/5, 11d)**: **0.66%** (724 / 110,538)
- **Target**: ≥5%
- **Delta vs baseline**: +0.87pp (+132%)
- **Progress to target**: (1.53 − 0.66) / (5 − 0.66) = **20.0%** → 🔴
- **Nhận xét**: Tăng gấp 2.3× so baseline — improvement rõ nhưng cách xa target 5×. Lý do: served pool vẫn nhỏ — chỉ users hoàn thành Placement Test mới có score, và completion rate ~40%. Cần interventions: guest preview, LP default tab, tối ưu test completion để tăng served pool.

### P2: Placement Test starts/tuần

**Theo tracking page (start_placement_test_click + btnStartPlacementTest):**
- **Post**: start_placement_test_click = 3,382 users + btnStartPlacementTest = 35 users = **3,417 users / 20d → 1,196 users/tuần**
- **Baseline**: ~920/tuần
- **Target**: ≥1,800/tuần
- **Kết quả**: +30% → 🔴 Chưa đạt target

**Theo code-verified event (test_start_click — fire cho MỌI entry point):**
- **Post**: test_start_click = **17,424 users / 20d → 6,099 users/tuần**
- **Baseline**: 2,209 users / 11d → **1,406 users/tuần**
- **Target**: ≥1,800/tuần
- **Kết quả**: +334%, **VƯỢT TARGET 3.4×** → 🟢🟢

**Root cause sai lệch**: `start_placement_test_click` chỉ fire từ LP tab CTA (`PersonalLearningProfileFragment.kt:112`, `LearningProfileVC.swift:711`). Home card flow navigate thẳng `SetTargetActivity` → `OverviewTestPersonal` → fire `test_start_click` tại đó, KHÔNG fire `start_placement_test_click`. Post-launch ~80% entries đến từ Home card → old events miss phần lớn volume.

`btnStartPlacementTest` (Android) gần như chết: 35 users (trước đây 769) — Android users chuyển sang Home card flow.

> ⚠️ **ACTION REQUIRED**: Cập nhật tracking page P2 definition → dùng `test_start_click`.

### M1: Home prediction card CTR

- **Formula**: `home_prediction_card_click` / `home_prediction_card_view`
- **Actual**: home_prediction_card_click = **15,129 users** (20,845 events) / home_prediction_card_view = **❌ KHÔNG CÓ DATA**
- **Lý do**: Event `home_prediction_card_view` (impression) **chưa được implement** bởi dev. Chỉ có click event.
- **Kết quả**: ⚠️ Không đo được CTR. Chỉ biết volume: ~15,129 unique users click Home card trong 20 ngày (~757/ngày).

### M2: LP served rate

- **Formula**: `DISTINCT(pofile_tab_view_scr)` / `DISTINCT(session_start)`
- **Actual (20d)**: 78,699 / 215,147 = **36.6%**
- **Baseline**: 49,344 / 110,538 = **44.6%** (tracking page ghi 45.5%)
- **Monitoring threshold**: drop >5pp
- **Delta**: -8.0pp → 🔴 **VƯỢT NGƯỠNG**
- **Nhận xét**: LP served rate giảm đáng kể. Tuy nhiên, đây có thể là kết quả MONG ĐỢI: Home card trên Home tab giờ drive users trực tiếp tới Placement Test mà không cần mở LP tab. Users vẫn tiếp cận LP flow nhưng qua Home card (15,129 users) thay vì LP tab. Nếu cộng Home card users: (78,699 + 15,129) / 215,147 ≈ 43.6% — gần bằng baseline.

### M3: Goal setting completion rate

- **Formula**: `profile_set_goal_next_click` / `profile_set_goal_view`
- **Actual (20d, user-level)**: 19,307 / 22,881 = **84.4%**
- **Actual (event-level)**: 28,568 / 35,481 = **80.5%**
- **Baseline**: 82.2%
- **Delta**: +2.2pp (user-level) → 🟢
- **Nhận xét**: Goal completion ổn định → cải thiện nhẹ. Text update màn Đặt mục tiêu (US-03) không ảnh hưởng tiêu cực đến flow.

> ⚠️ **Event name mismatch**: Tracking page ghi `profile_set_goal_scr_view` nhưng event thực tế là `profile_set_goal_view` (không có `_scr`). GA4 query cần dùng đúng tên.

### M4: Placement Test completion rate

**Theo tracking page (predict_score_result_scr_view / old events):**
- 3,288 / 3,417 = **96.2%** → **SAI** — `predict_score_result_view_scr` includes re-visits, không chỉ fresh calculation.

**Corrected (predict_score_loading_view_scr / test_start_click):**
- **Actual**: 7,024 / 17,424 = **40.3%**
- **Baseline**: 44.8%
- **Delta**: -4.5pp → 🟡
- **Nhận xét**: Completion giảm nhẹ — consistent với evaluation v2 (đã phục hồi từ 36.9% lên 40.0% tại Jun). Home card drive thêm volume → một phần users mới bỏ test giữa chừng, nhưng tổng predictions vẫn tăng mạnh (+870%).

> ⚠️ **2 issues trong tracking page M4:**
> 1. Numerator `predict_score_result_scr_view` includes re-visits → overcounting. Đúng: `predict_score_loading_view_scr`
> 2. Denominator dùng old events → undercounting. Đúng: `test_start_click`

### M5: Daily reminder pop-up CTR

> ⚠️ **Event naming mismatch**: Tracking page định nghĩa `daily_reminder_view/click` với param `state`. Actual: dev implement events riêng theo state (`daily_reminder_no_score_scr_view`, `daily_reminder_below_target_click`, etc.) — không dùng param.

**a) no_score (user chưa có predicted score):**
- Views: 15,673 users (18,509 events) | Clicks: 3,348 users (3,444 events)
- **CTR user-level: 21.4%** | event-level: 18.6%
- Drive ~167 users/ngày vào prediction flow

**b) below_target (dưới điểm mục tiêu):**
- Views: 3,653 users (5,210 events) | Clicks: 1,658 users (2,054 events)
- **CTR user-level: 45.4%** | event-level: 39.4%
- Nhóm motivated nhất — gần 1/2 click ngay

**c) above_target (đạt/vượt mục tiêu):**
- Views: 506 users (854 events) | Clicks: 190 users (270 events)
- **CTR user-level: 37.5%** | event-level: 31.6%
- Volume nhỏ nhưng CTR cao — users đạt target vẫn engaged

**d) Generic `daily_reminder_click`:** 2,052 users — có thể overlap hoặc fallback event.

---

## 3. Insights & Recommendations

### Tín hiệu tích cực
- 🟢 **P2 VƯỢT TARGET 3.4×** khi đo bằng event đúng (test_start_click): 6,099 users/tuần vs target 1,800
- 🟢 **Home card drive 15,129 unique users** click trong 20 ngày (~757/ngày) — entry point mới cực kỳ hiệu quả
- 🟢 **Goal completion cải thiện**: 82.2% → 84.4% — text update không gây friction
- 🟢 **Daily reminder CTR xuất sắc**: below_target 45.4%, no_score 21.4%
- 🟢 **P1 tăng 132%**: 0.66% → 1.53% — trend tích cực dù chưa đạt target

### Vấn đề cần giải quyết
- 🔴 **P1 = 1.53% (target 5%)**: Progress 20% — cần interventions bổ sung
- 🔴 **M2 LP served rate giảm -8.0pp**: Vượt monitoring threshold, nhưng có thể do Home card cannibalize LP tab visits (tổng reach ổn định nếu cộng Home card)
- 🟡 **M4 completion giảm nhẹ -4.5pp**: 44.8% → 40.3% — Home card users ít committed hơn
- ⚠️ **M1 không đo được**: `home_prediction_card_view` chưa implement

### 🔴 Tracking Page Issues — Cần update ngay

| # | Issue | Impact | Fix |
|---|-------|--------|-----|
| 1 | **P2 dùng sai events** (start_placement_test_click + btnStartPlacementTest) | P2 undercounting 80% → báo 🔴 thay vì 🟢🟢 | Đổi sang `test_start_click` |
| 2 | **M4 numerator overcounting** (predict_score_result_scr_view includes re-visits) | M4 = 96.2% (vô nghĩa) | Đổi sang `predict_score_loading_view_scr` |
| 3 | **M4 denominator undercounting** (old events miss Home card) | M4 broken | Đổi denominator sang `test_start_click` |
| 4 | **M3 event name sai** (profile_set_goal_scr_view) | Query trả về 0 data | Đổi sang `profile_set_goal_view` |
| 5 | **M5 event structure khác SRS** (events riêng thay vì param state) | Skill query trả về 0 | Update event names trong tracking page |
| 6 | **M1 denominator chưa implement** (home_prediction_card_view) | Không đo được CTR | Dev implement event |

### Đề xuất tiếp theo

| # | Action | Owner | Priority | Linked |
|---|--------|-------|----------|--------|
| 1 | **Update tracking page**: fix P2, M3, M4, M5 event definitions | PO TrungTK | P0 | Tất cả evaluations sau |
| 2 | **Dev: implement home_prediction_card_view** | Dev Mobile | P0 | M1 |
| 3 | **Evaluate lại M2**: cộng Home card reach vào LP served rate hoặc redefine metric | PO + BA | P1 | M2 |
| 4 | **P1 interventions**: guest preview, LP default tab (A/B test) | PO + Design | P1 | P1 |
| 5 | **Full T+28d evaluation**: 13/6/2026 | PO TrungTK | P0 | All |

---

## 4. Raw Data

### Post-launch (21/5 → 9/6, 20 ngày — GA4 API)

| Metric | Event | Users | Events | Detail |
|--------|-------|-------|--------|--------|
| P1 numerator | predict_score_result_view_scr | 3,288 | — | Includes re-visits |
| P1 denominator | session_start | 215,147 | — | MAU proxy |
| P2 (old) | start_placement_test_click | 3,382 | 4,213 | LP tab only |
| P2 (old) | btnStartPlacementTest | 35 | 49 | Android LP tab (gần chết) |
| P2 (correct) | test_start_click | 17,424 | 26,148 | All entry points |
| M1 click | home_prediction_card_click | 15,129 | 20,845 | View event missing |
| M2 | pofile_tab_view_scr | 78,699 | 245,934 | LP screen views |
| M3 views | profile_set_goal_view | 22,881 | 35,481 | Goal screen |
| M3 clicks | profile_set_goal_next_click | 19,307 | 28,568 | Goal confirmed |
| M4 correct | predict_score_loading_view_scr | 7,024 | 8,344 | Fresh prediction only |
| M5 no_score views | daily_reminder_no_score_scr_view | 15,673 | 18,509 | |
| M5 no_score clicks | daily_reminder_no_score_click | 3,348 | 3,444 | |
| M5 below views | daily_reminder_below_target_scr_view | 3,653 | 5,210 | |
| M5 below clicks | daily_reminder_below_target_click | 1,658 | 2,054 | |
| M5 above views | daily_reminder_above_target_scr_view | 506 | 854 | |
| M5 above clicks | daily_reminder_above_target_click | 190 | 270 | |

### Pre-launch baseline (5/5 → 15/5, 11 ngày — GA4 API)

| Event | Users | Events |
|-------|-------|--------|
| predict_score_result_view_scr | 724 | — |
| session_start | 110,538 | — |
| start_placement_test_click | 2,174 | 2,814 |
| test_start_click | 2,209 | 3,147 |
| pofile_tab_view_scr | 49,344 | 126,597 |
| profile_set_goal_view | 3,015 | 4,112 |

---

*Evaluation generated by `/evaluate-feature` skill — Migii Product Team*
*Event mapping source: Tracking page `JLPT/tracking/2026-05-learning-profile-v3-tracking.md` + code-verified corrections (xem eval v1 Section 8-9)*
*Tracking page issues: 6 items cần fix (xem Section 3)*
