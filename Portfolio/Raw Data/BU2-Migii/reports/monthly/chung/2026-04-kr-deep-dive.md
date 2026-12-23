# Phân tích KR Market Deep-Dive — T4/2026 vs T3/2026 (Migii JLPT)

**Ngày phân tích:** 06/05/2026
**Tác giả:** TrungTK (Product)
**Phạm vi:** South Korea, JLPT app, iOS + Android (loại web)
**Period:** T3 = 01–31/03/2026 | T4 = 01–30/04/2026
**Source:** BigQuery `mytest-1cbde.analytics_217236032.events_*` + `events_intraday_*`
**Aligned with:** [[strategy/STRATEGY_4M_2026-2028.md]] — KR GTM stage, NSM Target (DAU/MAU ≥10%, D30 Android ≥2.5%, D1 ≥22%), Trục 0 Retention prerequisite Q2-Q3
**Baseline tham chiếu:** [[15-feature-adoption-completion-by-country-2026-03]] (12/04/2026), [[2026-04-feature-effectiveness-ho-so-hoc-tap]] (26/04/2026)
**Verification status:** v1.1 — đã chạy auto-research verify 6 insights (xem Section IX)

---

## ⚠️ Corrections từ Verification Pass (v1.1)

Auto-research đã verify 6 insights chính. **2 insights cần điều chỉnh:**

1. **iOS retention "crisis" overstated** — Số liệu D7 4% / D30 1.4% là retention **EXACT day** (chỉ user active đúng ngày 7 / ngày 30), không phải cumulative. Range retention thực tế: iOS D1-D7 = 36.1%, D8-D14 = 14.8%, D15-D30 = 16.2%. Gap iOS vs Android = 2x (không phải 11x). Vẫn cần improve nhưng không catastrophic.
2. **Roadmap Express "+622%" misleading — TRACKING FIX, không phải feature launch** — Feature đã có từ T12/2025 (per Product Lead) nhưng tracking event broken. Verified qua daily series toàn cục: typo `express_roadmap_src_view` (sai) → `_scr_view` (đúng) chuyển đổi 13/3, sau đó `express_roadmap_click` rate jump ~26/3 (fix #2). T3 41 users là **undercounted vì tracking bug**, không phải baseline thực tế. T4 là first-month-with-reliable-tracking — completion 48.6% là baseline cho T5+, KHÔNG so sánh fair với T3 70.7%.

4 insights khác (MAU growth, DAU/MAU stickiness, Cross-market position, Placement Test comparison) đều confirmed. Chi tiết Section IX.

---

## TL;DR — Executive Summary (v1.1 — corrected)

| # | Insight | Trạng thái |
|---|---------|-----------|
| 1 | **MAU KR T4 +27% MoM** (6,121 → 7,785), driven chủ yếu bởi iOS (+53%). Android +16% | 🟢 Confirmed |
| 2 | **DAU/MAU 31% T4** (giảm 5.6pp từ 36.6%) — well above target ≥10% nhưng stickiness suy giảm | 🟡 Confirmed |
| 3 | **iOS retention gap (KHÔNG phải crisis)** — iOS D1-D7 36% vs Android 77%, D15-D30 16% vs Android 57%. Gap ~2x, vẫn cần improve nhưng không phải "11x catastrophic" | 🟡 Revised |
| 4 | **Roadmap Express tracking fix gradual 13-26/3 (feature có từ T12/2025)** — T3 41 users undercounted do tracking bug (typo `src_view` → `scr_view` 13/3 + click rate fix 26/3). T4 = first-month-with-reliable-tracking. T3↔T4 KHÔNG so sánh fair được | 🟡 Revised |
| 5 | **Cross-market: KR adoption #1 toàn bộ 6 features** nhưng completion thấp nhất 4/6 features — "High Intent, Low Follow-Through" pattern | 🟢 Confirmed |
| 6 | **TTV aggregate KR Android 20.9s** chậm 9x JP — nhưng per-feature TTV cho thấy Vocab/Full Test KR Android FAST (64-74s, comparable iOS). Gap thực = Roadmap/LP Placement Android slow. KR iOS activation rate 57.6% **TỐT NHẤT 3 markets** | 🟡 nuanced |
| 7 | **Per-feature TTV KR**: Vocab + Full Test FAST (anchor strengths). **Grammar iOS 259s = OUTLIER** (vs Android 116s, TW 77s). Mini Test slowest 208s (discoverability). Skill Test KR FASTEST 3 markets 98s | 🔴 Grammar iOS + Mini Test discoverability / 🟢 Skill Test |
| 8 | **Onboarding TTV (new user) — Full Test = "default destination"** ở 3/3 markets. KR new user reach Full Test 80s (FASTEST), Vocab 117s, Skill Test 143s — onboarding effective. **🔴 Skill Test KR Android new user bug:** 684s vs iOS 109s = gap 575s (~10 phút). KR cohort = 39% MAU (UA stage) | 🟢 Onboarding effective / 🔴 Skill Test Android |

**Chỉ đạo chiến lược (revised):** Trục 0 Retention vẫn là priority — iOS retention gap 2x (D1-D7: 36% vs 77%) đáng investigate, đặc biệt D8-D30 drop iOS xuống 14-16%. KHÔNG còn là "blocker urgent" mà là "important fix" sequence với Daily Mission + Streak rollout. **Priority mới T5: investigate KR Android TTV lag 20s (vs JP/TW 1-2s) — có thể là quick-win UX (loại prompt thừa, optimize launch path).**

---

## I. Engagement — DAU / MAU / WAU / MAU

| Chỉ số | T3 | T4 | Δ MoM | Strategy Target | Status |
|--------|----:|----:|------:|----------------:|:------:|
| MAU (total) | 6,121 | 7,785 | +27.2% | — | 🟢 |
| MAU iOS | 1,831 | 2,804 | +53.1% | — | 🟢 |
| MAU Android | 4,290 | 4,981 | +16.1% | — | 🟢 |
| Avg DAU (normal days) | 2,243 | 2,417 | +7.8% | — | 🟢 |
| Avg WAU (3 weeks) | 3,404 | 3,826 | +12.4% | — | 🟢 |
| **DAU/MAU** | **36.6%** | **31.0%** | **-5.6pp** | **≥10%** | **🟢 (above target) / 🟡 (declining)** |
| WAU/MAU | 55.6% | 49.1% | -6.5pp | — | 🟡 |

**Diễn giải:**
- **Stickiness vẫn giữ trên target**, nhưng pattern giảm là cảnh báo — user mới T4 (chủ yếu iOS) không quay lại đều đặn.
- **MAU growth iOS 3.3x Android** (+53% vs +16%) → câu hỏi: nguồn user iOS này đến từ đâu? Marketing push? Organic? Cross-check với Marketing UA report cần thiết.
- **DAU stable ~2,400**, MAU tăng → tỷ lệ "tourist" (user vào 1 lần rồi không quay lại) tăng.

---

## II. Cohort Retention — D1/D7/D14/D30

### II.1 Tổng quan (iOS + Android)

| Cohort | Size | D1 | D7 | D14 | D30 |
|--------|-----:|---:|---:|----:|----:|
| **T3** | 2,021 | 40.8% | 19.9% | 22.8% | 12.1% |
| **T4** | 3,015 | 41.6% | 22.6% | 17.0% | _partial 1.1%_ |

D1 ≥ 22% target: 🟢 Cả T3 và T4 đều well above. D14 T4 giảm 5.8pp — cần monitor.

### II.2 Tách theo Platform — iOS Gap (v1.1 — corrected)

**EXACT day retention** (user active ĐÚNG ngày N — không cumulative):

| Cohort | Size | D1 exact | D7 exact | D14 exact | D30 exact |
|--------|-----:|---------:|---------:|----------:|----------:|
| T3 Android | 789 | 71.7% | 44.9% | 53.2% | **28.9%** |
| T3 iOS | 1,232 | 20.9% | 4.0% | 3.2% | 1.4% |
| T4 Android | 1,297 | 73.3% | 46.9% | 37.2% | _partial_ |
| T4 iOS | 1,718 | 17.6% | 4.2% | 1.9% | _partial_ |

**RANGE retention** (user active BẤT KỲ ngày nào trong window — verified bằng auto-research):

| Cohort T3 | Size | D1-D7 | D8-D14 | D15-D30 |
|-----------|-----:|------:|-------:|--------:|
| Android | 789 | **76.7%** | **61.5%** | **56.8%** |
| iOS | 1,232 | **36.1%** | 14.8% | 16.2% |
| **Gap** | — | **40.6pp** | **46.7pp** | **40.6pp** |

**Diễn giải:**
- iOS D1-D7 range = 36.1% — vẫn **above** strategy target ≥22% — KHÔNG còn "crisis" như báo cáo v1.0.
- Gap iOS vs Android stable ~40-47pp across all windows (D1-D7, D8-D14, D15-D30) — pattern bền: iOS user khoảng 1/2 Android về retention.
- iOS D8-D14 drop xuống 14.8% (từ 36% D1-D7) — **drop sâu hơn Android** (61.5% → users vẫn active 61% trong D8-D14). iOS có "honeymoon effect" rồi flat. Android maintain engagement đều.
- D15-D30 iOS = 16.2% — concerning nhưng KHÔNG catastrophic.

**Methodology note:** "D7 exact" là phương pháp standard của GA4 retention reports. "D7 cumulative" hoặc "D1-D7 range" thường dùng cho mobile app product reports. Cả 2 đều valid — chọn methodology phù hợp với decision context.

**Strategy Target Alignment (revised):**
- D1 ≥ 22%: T4 overall 41.6% 🟢, iOS riêng 17.6% (D1 exact) hoặc 36% (D1-D7 range) 🟡
- D30 Android ≥ 2.5%: T3 Android D30 exact 28.9% 🟢🟢, range D15-D30 56.8% 🟢🟢🟢

---

## III. Feature Adoption × Completion (9 rows)

**Methodology:**
- Adoption % = users fire start event trong tháng / Total MAU tháng đó
- Completion % = users fire BOTH start AND complete events cùng tháng / users fire start (sequential check qua user_pseudo_id)
- _Lưu ý: methodology stricter so với baseline doc 12/04/2026 (đó dùng % Home MAU + view events). Adoption ở đây thấp hơn baseline ~2x là expected, không phải data drop._

| # | Tính năng | T3 adopt% | T3 complete% | T4 adopt% | T4 complete% | Δ adopt | Δ complete | Status |
|---|-----------|----------:|-------------:|----------:|-------------:|--------:|-----------:|:------:|
| 1 | Practice (4 kỹ năng) | 22.2% | 50.4% | **25.4%** | **50.8%** | +3.2pp | +0.4pp | 🟢 |
| 2 | Full Test | 11.8% | 40.5% | 13.8% | 40.7% | +2.0pp | +0.2pp | 🟢 |
| 3 | Mini Test | 1.4% | 54.7% | 2.0% | 53.3% | +0.6pp | -1.4pp | 🟡 (under-adopted) |
| 4 | Roadmap **Total** | 6.1% | 50.4% | **10.4%** | **41.8%** | +4.3pp | -8.6pp | 🟡 |
| 4a | ↳ Roadmap Basic | 6.0% | 50.5% | 10.2% | 41.4% | +4.2pp | -9.1pp | 🟡 |
| 4b | ↳ Roadmap Express | 0.7% | 70.7% | **3.8%** | 48.6% | **+3.1pp** | **-22.1pp** | 🟡 (boom) |
| 5 | Learning Profile | 30.3% | **3.5%** | 35.4% | **3.4%** | +5.1pp | -0.1pp | 🔴 (view-only) |
| 6 | Placement Test (LP) | 4.2% | 23.8% | 5.1% | 19.7% | +0.9pp | -4.1pp | 🟡 |
| 7 | Placement Test (Roadmap Entrance) ⚠️iOS-only | 4.7% | **58.2%** | 5.3% | **51.3%** | +0.6pp | -6.9pp | 🟢 |

### Diễn giải chi tiết

- **Practice = top feature ổn định**: 25% MAU T4, completion stable ~50%. Đây là backbone — luôn được dùng, không có growth spectacular nhưng không suy.

- **🟡 Roadmap Express T3↔T4 KHÔNG comparable do tracking fix** — Feature đã tồn tại từ T12/2025 (per Product Lead). Tracking event broken trong T1-T2/2026 và partial T3. Auto-research xác nhận 2 phase fix:
  - **Phase 1 (~13/3):** typo `express_roadmap_src_view` → đúng `_scr_view` (transition gradual 13-25/3, app users update version dần)
  - **Phase 2 (~26/3):** `express_roadmap_click` event firing rate fix (jump 89→358 users/day toàn cục trong 5 ngày)
  - **T3 41 users là undercounted**, không phải baseline thực tế. T4 296 users là **first-month-with-reliable-tracking** → baseline cho T5+ comparison.
  - **Completion T3 70.7% (n=41) vs T4 48.6% (n=296)**: T3 sample quá nhỏ + tracking bias → drop -22pp KHÔNG kết luận được. T4 48.6% là baseline đáng tin để monitor.
  - **Caveat:** 35% Roadmap users T4 dùng CẢ Basic VÀ Express trong cùng tháng (282/806) — bây giờ tracking đã đúng, overlap cao là behavior thực sự (users explore cả 2 modes).

- **🔴 Learning Profile = view-only feature**: Adoption cao nhất (35% MAU) nhưng completion CHỈ 3.4%. User vào tab Profile rất nhiều nhưng KHÔNG hoàn thành Placement Test để có predicted score. **UX gap nghiêm trọng** giữa "view tab" và "start placement". Đề xuất investigate: button placement, copy, perceived value của test.

- **Mini Test under-adopted**: 2% MAU, completion 53% — feature chất lượng nhưng ẩn. Discoverability issue.

---

## IV. Placement Test Comparison — LP vs Roadmap Entrance

| Metric T4/2026 | LP Placement | Roadmap Entrance | Both modes | Tổng |
|-----|-----:|-----:|-----:|-----:|
| Total users | 396 | 413 | 109 (overlap) | 700 (any) |
| Exclusive users | 287 | 304 | — | — |
| Adoption % MAU | 5.1% | 5.3% | 1.4% | 9.0% |
| Completion % | 19.7% | **51.3%** | — | — |
| Tracking | iOS+Android (union 2 events C4) | **iOS only** ⚠️ | — | — |

**iOS-only deep view (T4):**
- LP iOS: 317 users → adoption iOS 11.3%
- Roadmap Entrance iOS: 433 users → adoption iOS **15.4%** (cao hơn LP)
- iOS users prefer Roadmap entrance flow

### Implications cho PRD "bỏ Roadmap entrance test"

1. **304 unique Roadmap-entrance users (T4) KHÔNG dùng LP placement** — 43% of any-placement users sẽ mất nếu cut entrance test thẳng tay → cần migration plan.
2. **Completion rate Roadmap entrance gấp 2.6x LP** (51% vs 20%) — test flow Roadmap entrance designed tốt hơn (despite paywall). Nếu thay bằng LP, **chất lượng placement giảm**.
3. **Android tracking gap**: `roadmapentrancevc` chỉ iOS. Android user vào Roadmap entrance test không được track → real volume cao hơn 413. Fix tracking trước khi quyết định bỏ feature.

**Đề xuất:** Trước khi kill Roadmap entrance test, (a) fix Android tracking event, (b) chạy A/B test LP placement vs Roadmap entrance trên cùng entry path để measure equivalent quality, (c) data-driven decision sau khi có 4 tuần A/B.

---

## V. Sequential Funnel — T3 vs T4 (split iOS / Android)

| Step | T3 Android | T4 Android | T3 iOS | T4 iOS |
|------|-----------:|-----------:|-------:|-------:|
| MAU | 4,290 | 4,981 | 1,831 | 2,804 |
| First Open (new) | 789 | 1,297 | 1,232 | 1,718 |
| OBD complete | 668 | 1,023 | 1,197 | 1,687 |
| Home view | 1,645 | 2,127 | 1,483 | 2,249 |
| Used feature | 1,476 | 2,059 | 1,150 | 1,810 |
| Premium view | 549 | 645 | 748 | 1,017 |
| Package click | 106 | 198 | 29 | 52 |
| Payment scr view | 106 | 197 | 62 | 109 |
| Payment click* | 28 | 56 | 23 | 35 |
| Payment success (no fail) | 10 | 21 | 8 | 16 |

_*Android: union of `premium_payment_store_click` + `premium_payment_bank_click`. iOS: `premium_payment_click`._

### Stage Conversion T4 (% chuyển bước)

| Stage | Android | iOS |
|-------|--------:|----:|
| Home → Used feature | 96.8% 🟢 | 80.5% 🟡 |
| Feature → Premium view | 31.3% | **56.2%** 🟢 |
| Premium view → Package click | **30.7%** 🟢 | **5.1%** 🔴 |
| Package click → Payment click | 28.3% | 67.3% |
| Payment click → Success | 37.5% | 45.7% |
| **MAU → Payment success** | **0.42%** | **0.57%** |

**Insight:**
- iOS browse Premium view nhiều (56% feature users vào Premium) NHƯNG drop nặng ở Premium → Package click (chỉ 5%) — **UX bottleneck chọn gói trên iOS**.
- Một khi iOS users đã chọn package, conversion tốt (67% → pay click). Vấn đề trước đó.
- Android funnel ổn định, conversion mỗi stage 28-38%.
- Both OS có +100% pay success T4 vs T3 (số tuyệt đối) — trend tích cực.

---

## VI. Cross-market Benchmark T4 — KR vs JP vs TW

| Tính năng | KR adopt% | JP adopt% | TW adopt% | KR rank | KR complete% | JP complete% | TW complete% | KR rank |
|-----------|----------:|----------:|----------:|:-------:|-------------:|-------------:|-------------:|:-------:|
| Practice | **25.4%** | 17.4% | 16.5% | #1 🥇 | 50.8% | 62.9% | **73.3%** | #3 🥉 |
| Full Test | **13.8%** | 12.4% | 8.9% | #1 🥇 | 40.7% | **47.2%** | 46.2% | #3 🥉 |
| Mini Test | **2.0%** | 1.3% | 0.8% | #1 🥇 | **53.3%** | 50.2% | 47.4% | #1 🥇 |
| Roadmap | **10.4%** | 4.4% | 10.2% | #1 🥇 | 41.8% | 43.0% | **45.7%** | #3 🥉 |
| Learning Profile | **35.4%** | 22.4% | 26.0% | #1 🥇 | 3.4% | 2.0% | **4.9%** | #2 🥈 |
| Placement Test | **5.1%** | 2.0% | 3.2% | #1 🥇 | 19.7% | 16.1% | **27.5%** | #3 🥉 |

**KR position summary:**
- 🟢 **Adoption: KR #1 toàn bộ 6/6 features** — onboarding/marketing đẩy user vào tính năng tốt
- 🔴 **Completion: KR #3 (thấp nhất) trên 4/6 features** — Practice, Full Test, Roadmap, Placement Test
- TW best-in-class Practice completion (73%) và Roadmap (46%) — pattern engagement sâu

**Diễn giải:** Pattern "High Intent, Low Follow-Through" (xuất hiện từ T3 baseline) **vẫn duy trì ở T4 và xuất hiện trên nhiều features hơn**. KR market có acquisition + activation tốt nhất 3 markets nhưng deep engagement yếu nhất.

**Strategy implication:** Gap không nằm ở "đẩy user vào" mà ở "giữ user complete". Trục 0 Retention (Daily Mission, Streak, Onboarding Fix) align với gap này. KHÔNG nên scale acquisition KR thêm cho đến khi completion gap thu hẹp.

---

## VI.B Time-to-Value (TTV) — Session Start → First Feature Use

### Methodology — TTV được tính ra sao

**A. Định nghĩa TTV**
TTV trong analysis này = **thời gian (giây) từ khi user mở app (`session_start`) đến khi user thực sự dùng tính năng học (feature event đầu tiên)**. Đo trải nghiệm "user mở app, mất bao lâu reach learning content".

**B. Anchor event: `session_start`**
- Mỗi user T4 → tìm record `session_start` ĐẦU TIÊN trong T4: `MIN(event_timestamp) WHERE event_name='session_start'`
- 1 user = 1 anchor (per-user, KHÔNG per-session)
- `session_start` là GA4 auto-event, fire mỗi khi user mở app sau >30 phút idle
- Khác `first_open` (chỉ fire 1 lần khi cài đặt — Section VI.D dùng anchor này)

**C. Target events: feature event đầu tiên**
| Feature group | Events |
|---|---|
| Practice | `vocab_kind_start_click`, `grammar_kind_start_click`, `listen_kind_start_click`, `read_kind_start_click` |
| Tests | `trial_exam_jlpt_full_test_click`, `trial_exam_jlpt_mini_test_click`, `trial_exam_jlpt_skill_test_click` |
| Roadmap | `basic_roadmap_click` ∪ `express_roadmap_click` |
| Learning Profile | `pofile_tab_view_scr` (chỉ aggregate VI.B) |
| Placement Test | `start_placement_test_click` ∪ `btnStartPlacementTest` (LP); `roadmapentrancevc` (Roadmap entrance, iOS-only) |

- **Aggregate TTV (VI.B):** UNION tất cả → "first feature of ANY kind"
- **Per-feature TTV (VI.C):** chỉ feature event cụ thể → "first occurrence of THIS feature"

**D. Window 1 giờ**
- Chỉ tính feature events trong `[ss_ts, ss_ts + 3,600 seconds]`
- Vì sao 1 giờ? GA4 default session timeout 30 phút; 1h là buffer thoáng. Loại outliers (user mở app, đóng, mở lại sau vài giờ — không phải same-session experience).
- User không reach feature trong 1h → counted as **NOT activated** (vào denominator activation rate, không vào median TTV).

**E. Compute**
- Per user: `TTV = (target_event_timestamp - session_start_timestamp) / 1,000,000` (microseconds → seconds)
- BigQuery `event_timestamp` đơn vị microseconds → chia `1e6` ra giây
- Aggregate: percentiles **P25, P50 (median), P75, P90** qua `APPROX_QUANTILES`
- Vì sao **median (P50)** thay vì mean? Mean bị skew bởi long-tail outliers (1 user 50 phút làm lệch). Median robust hơn cho user behavior data.

**F. Activation rate**
- `activation_rate = users_reach_feature_in_1h / users_with_session_start`
- KHÔNG dùng MAU làm denominator (loại users không có session_start tracked, e.g., Android KR session_start gap 53%)

**G. Worked example (KR Android)**
- User `ABC123` mở app lần đầu T4 ngày 05/04 lúc 10:00:15.234 → `session_start` ts = `1712311215234567` µs
- 47 giây sau (10:01:02.456), user tap Practice Vocab → `vocab_kind_start_click` ts = `1712311262456789` µs
- TTV = `(1712311262456789 - 1712311215234567) / 1,000,000` = **47.22 giây**
- User `ABC123` → activation = TRUE, contribute 47.22s vào vocab_p50
- User `XYZ789` mở app cùng ngày, không tap feature nào trong 1h → activation = FALSE, KHÔNG contribute median TTV

**H. Limitations**
- Per-user T4 first session only — không capture session 2+ trong tháng (có thể nhanh hơn vì user đã quen)
- Aggregate TTV bị influence bởi quick UI events (e.g., `pofile_tab_view_scr` fire ngay khi mở Profile tab) → per-feature TTV chính xác hơn cho "feature evaluation"
- Tracking gap KR Android 53% session_start → số liệu Android KR có thể bias subset users tracked đúng
- `session_start` không fire trên một số user paths (background events, system-only) → ~30% MAU JP không có session_start trong T4

---

### Số liệu

**Feature events:** Practice (4 skills) ∪ Full/Mini Test ∪ Roadmap (Basic/Express) ∪ Learning Profile ∪ Placement Test (LP/Roadmap entrance).

### Activation rate (% users reach feature within 1h after session_start)

| Country | OS | Users w/ session | Activated 1h | % Activated | Status |
|---------|-----|------------------:|-------------:|------------:|:------:|
| KR | Android | 2,663 | 1,864 | **70.0%** | 🟢 |
| KR | iOS | 2,781 | 1,603 | **57.6%** | 🟢 BEST 3 markets |
| JP | Android | 24,314 | 16,342 | 67.2% | 🟢 |
| JP | iOS | 44,083 | 18,607 | 42.2% | 🟡 |
| TW | Android | 4,988 | 3,540 | 71.0% | 🟢 |
| TW | iOS | 7,924 | 3,490 | 44.0% | 🟡 |

### Median TTV (seconds) — speed reach feature

| Country | OS | P25 | **P50 median** | P75 | P90 | Status |
|---------|-----|----:|---------------:|----:|----:|:------:|
| KR | Android | 0.57s | **20.93s** 🐢 | 34.91s | 58.64s | 🔴 anomaly |
| KR | iOS | 45.92s | **66.80s** | 99.62s | 190.81s | 🟡 |
| JP | Android | 1.03s | **2.40s** ⚡ | 38.28s | 65.71s | 🟢 |
| JP | iOS | 33.95s | 75.15s | 140.32s | 278.73s | 🟡 |
| TW | Android | 0.49s | **1.17s** ⚡⚡ | 27.61s | 44.26s | 🟢 BEST |
| TW | iOS | 28.12s | 58.06s | 101.95s | 218.74s | 🟡 |

### Diễn giải

**🔴 KR Android TTV anomaly — chậm gấp 9x JP và 18x TW**
- KR Android median 20.9s vs TW 1.2s, JP 2.4s. Distribution bimodal: P25 = 0.57s (power users tap ngay) nhưng P50 nhảy lên 21s — có 2 cohort riêng biệt.
- Hypothesis: KR Android có UX prompt/dialog/onboarding extra trước khi user reach feature. Hoặc app launch path khác do localization/version split.
- Investigate path: app launch logs, KR-specific dialogs (e.g., terms popup, language setup), version distribution.

**🟢 KR iOS TỐT NHẤT 3 markets về activation rate (57.6%)**
- iOS user KR 1,603/2,781 reach feature trong 1h — gấp 1.3x JP/TW iOS (42-44%).
- Median TTV 66.8s — comparable TW iOS (58s), nhanh hơn JP iOS (75s).
- iOS friction (premium prompt, paywall) là pattern chung 3 markets — không phải KR-specific.

**Pattern chung Android vs iOS:**
- Android median 1-21s — fast feature reach (no paywall on app open)
- iOS median 58-75s — friction layer trước feature (premium prompt, onboarding screens)
- Activation rate Android 67-71% gần bằng → UX consistency. iOS 42-58% với KR cao nhất → KR iOS user intent mạnh hơn.

**Strategy implication:**
- **Action:** Investigate KR Android median 20s lag — có thể là quick-win UX (loại bỏ prompt thừa, tối ưu launch path)
- **Watch:** iOS friction chung 3 markets — Trục 0 Retention bundle (Daily Mission) có thể giảm friction này
- KR iOS không cần intervention — đã performing tốt nhất

⚠️ **Caveat:** Android KR users với session_start chỉ 53% MAU (2,663/4,981) — tracking gap. iOS KR 99% (2,781/2,804) đầy đủ. Số liệu KR Android có thể lệch về subset users có session_start tracking đúng.

⚠️ **Caveat methodology**: Aggregate TTV (Section VI.B) đo "first feature event of ANY kind" → bị influence bởi quick UI events như `pofile_tab_view_scr` (LP tab view 35% MAU adoption). KR Android median 21s phản ánh chủ yếu nhanh tap LP tab. Per-feature TTV (Section VI.C bên dưới) chính xác hơn cho "feature evaluation".

---

## VI.C Time-to-Value per Feature — 9 features × 3 markets

**Methodology:** Same as VI.B (anchor `session_start`, 1h window) — chỉ khác ở target event: thay vì UNION mọi feature events, mỗi cell tính riêng cho 1 feature event cụ thể. Chi tiết methodology xem Section VI.B (block A-H).

**Base users_with_session T4:** KR 5,444 / JP 68,397 / TW 12,912.

### VI.C.1 — Activation rate per feature (% users reach feature trong 1h)

| Feature | KR % | JP % | TW % | KR rank | Note |
|---------|-----:|-----:|-----:|:-------:|------|
| **Practice Vocab** | **23.4%** | 16.6% | 15.1% | 🥇 #1 | Anchor feature, KR LEAD |
| **Practice Grammar** | 6.3% | 5.5% | 5.8% | 🥇 #1 | Slight lead |
| **Practice Listen** | 0.2% ⚠️ | 0.3% | 0.5% | #3 | Sample <50 — unreliable |
| **Practice Reading** | 0.1% ⚠️ | 0.4% | 0.3% | #3 | Sample <50 — unreliable |
| **Test Full** | **15.8%** | 15.0% | 10.5% | 🥇 #1 | Sweet spot KR |
| **Test Mini** | **1.7%** | 1.1% | 0.8% | 🥇 #1 | Adoption #1 nhưng absolute thấp |
| **Test Skill** | **2.8%** | 1.5% | 1.8% | 🥇 #1 | KR LEAD |
| **Roadmap** | 10.7% | 4.2% | 11.4% | #2 | KR ≈ TW, JP behind |
| **LP Placement Test** | **5.5%** | 1.9% | 3.3% | 🥇 #1 | KR LEAD |

**KR adoption rate per feature confirms cross-market #1 pattern** từ Section VI: Vocab, Grammar, Full Test, Mini Test, Skill Test, LP Placement → 6/9 features KR #1, Roadmap #2 (sát TW). Listen/Reading bỏ qua vì sample quá nhỏ.

### VI.C.2 — Median TTV per feature (seconds, lower = faster)

| Feature | **KR** | JP | TW | KR vs best | Status |
|---------|-------:|----:|----:|------------|:------:|
| Practice Vocab | **76.0s** | 82.3s | 66.2s ⚡ | +9.8s vs TW | 🟢 |
| Practice Grammar | **180.2s** 🐢 | 156.3s | 77.2s ⚡ | **+103s vs TW** | 🔴 |
| Practice Listen | 26.7s* | 52.7s | 40.3s | (sample 12) | ⚠️ |
| Practice Reading | 91.2s* | 68.1s | 37.1s | (sample 8) | ⚠️ |
| **Test Full** | **71.7s** | 105.8s | 70.7s ⚡ | +1s vs TW | 🟢 |
| **Test Mini** | **208.4s** 🐢 | 191.4s | 103.5s ⚡ | **+105s vs TW** | 🔴 discover gap |
| **Test Skill** | **97.8s** ⚡ | 256.7s 🐢 | 106.1s | KR LEAD | 🟢 |
| **Roadmap** | **124.6s** | 118.0s | 88.6s ⚡ | +36s vs TW | 🟡 |
| **LP Placement Test** | **162.1s** ⚡ | 241.2s 🐢 | 174.4s | KR LEAD (slow toàn cục) | 🟡 |

### VI.C.3 — KR by OS (focus market)

| Feature | KR Android median (n) | KR iOS median (n) | iOS vs Android |
|---------|---------------------:|-------------------:|:--------------:|
| Practice Vocab | 74.4s (593) | 77.4s (682) | ≈ equal |
| Practice Grammar | 116.1s (171) | **259.5s** (173) 🔴 | iOS +143s slower |
| Test Full | 64.4s (344) | 79.3s (514) | Android faster +15s |
| Test Mini | 212.4s (44) | 187.0s (48) | iOS faster -25s |
| Test Skill | 113.3s (55) | 92.5s (98) | iOS faster -21s |
| Roadmap | 165.7s (173) | **115.5s** (407) | **iOS faster -50s** |
| LP Placement | 231.0s (48) | **151.1s** (249) | **iOS faster -80s** |

### Diễn giải

**🟢 Tốt — KR strengths:**
- **Practice Vocab + Full Test** = anchor features (TTV 72-76s, comparable best market). Adoption #1.
- **Test Skill TTV nhanh nhất 3 markets** (98s vs JP 257s, TW 106s) — KR users discover Skill Test sớm.
- **LP Placement Test slow toàn cục** (162-241s) nhưng KR fastest 162s — iOS KR 151s đặc biệt tốt.

**🔴 Cần investigate — KR friction points:**
1. **Practice Grammar 180s median** (vs TW 77s) — chậm 2.3x. Specifically iOS 260s là outlier nghiêm trọng. Grammar menu/UX path trên iOS có vấn đề.
2. **Test Mini 208s median** (vs TW 103s) — discoverability issue confirmed. Feature ẩn sâu, user mất hơn 3 phút để tìm.
3. **Roadmap 125s** (vs TW 89s) — gap 36s, không lớn nhưng nhất quán. iOS KR (116s) ổn, Android KR (166s) chậm.

**Pattern KR Android vs iOS:**
- iOS faster cho **deep features** (Roadmap -50s, LP Placement -80s, Mini Test -25s, Skill Test -21s) — iOS menu/navigation hiệu quả hơn cho features ẩn sâu.
- Android faster cho **shallow features** (Full Test -15s, Vocab -3s) — Android home screen layout dễ tap.
- Outlier: Grammar iOS +143s slower — bất thường, không match pattern.

**Strategy implication per feature:**
- **Vocab + Full Test:** không cần intervention TTV-wise, focus completion
- **Grammar:** investigate iOS UX path immediately (bug? menu hidden?)
- **Mini Test:** add discoverability — surface trong home screen hoặc roadmap
- **Roadmap:** tối ưu Android entry point để bắt kịp iOS
- **LP Placement:** đã có investigation Action #3 (UX gap LP)
- **Skill Test:** maintain — đang làm tốt nhất 3 markets

---

## VI.D Onboarding TTV — TTV từ first_open (NEW USERS only)

**Khác biệt vs VI.B/C:** Section VI.B/C đo `session_start` → trải nghiệm session-level cho **cả user mới + cũ**. Section VI.D đo `first_open` → onboarding flow cho **NEW USERS only** (cohort install T4). Trả lời: "User mới install, mất bao lâu tìm tính năng? Họ tìm tính năng nào ngắn nhất?"

**Methodology Section VI.D:**
- **Anchor:** `first_open` event timestamp (per user, MIN nếu fire nhiều lần do reset)
- **Cohort:** users có `first_open` trong T4/2026 (1 install = 1 cohort entry)
- **Window:** **24 giờ** sau first_open (onboarding kéo dài qua nhiều sessions ngày đầu — user xem tutorial, nghỉ, quay lại; 1h quá ngắn cho new user discovery)
- **Per feature:** `MIN(event_timestamp)` của feature event trong window 24h
- **TTV:** `(feature_ts - first_open_ts) / 1,000,000` seconds
- **Activation rate:** users reach feature trong 24h / cohort_size

### VI.D.1 — Cohort size T4

| Market | Cohort size (first_open T4) | % MAU | Note |
|--------|----------------------------:|------:|------|
| **KR** | 3,015 | **38.7%** | UA stage mạnh — 1/3 MAU là user mới |
| JP | 19,890 | 17.8% | Mature market |
| TW | 3,859 | 18.0% | Mature market |

KR có tỷ lệ user mới gấp 2x JP/TW → onboarding TTV ảnh hưởng lớn đến KR engagement chung.

### VI.D.2 — Activation rate per feature (% cohort reach feature trong 24h)

| Feature | KR % | JP % | TW % | KR rank |
|---------|-----:|-----:|-----:|:-------:|
| **Practice Vocab** | **33.7%** | 29.3% | 24.6% | 🥇 #1 |
| **Test Full** | 25.3% | **32.7%** | 22.6% | #2 |
| **Roadmap** | **18.4%** | 8.2% | 23.4% | #2 |
| **LP Placement Test** | **10.4%** | 5.5% | 8.8% | 🥇 #1 |
| **Practice Grammar** | 7.9% | 9.1% | 7.0% | #2 |
| **Test Skill** | 4.8% | 3.7% | 4.5% | 🥇 #1 |
| **Test Mini** | 2.8% | 2.4% | 1.6% | 🥇 #1 |

KR user mới reach **5/7 features cao nhất 3 markets** (Vocab, Roadmap, LP Placement, Skill Test, Mini Test). Onboarding KR effective trong việc steer user khám phá nhiều features.

### VI.D.3 — Median TTV per feature (24h window) — Discovery speed

| Feature | KR median | JP median | TW median | KR vs best | Status |
|---------|----------:|----------:|----------:|------------|:------:|
| **Test Full** | **79.8s** ⚡ | 153.8s | 92.5s | KR FASTEST | 🟢 |
| Practice Vocab | **117.2s** ⚡ | 170.2s | 152.6s | KR FASTEST | 🟢 |
| Test Skill | **142.8s** ⚡ | 540.6s 🐢 | 173.8s | KR FASTEST | 🟢 |
| Roadmap | 174.8s | 336.7s 🐢 | **169.5s** ⚡ | +5s vs TW | 🟢 |
| LP Placement Test | **206.6s** ⚡ | 411.2s 🐢 | 236.8s | KR FASTEST | 🟢 |
| Test Mini | 471.1s | 531.9s | **139.7s** ⚡ | +331s vs TW | 🔴 |
| Practice Grammar | **538.4s** ⚡ | 726.3s | 758.7s | KR FASTEST | 🟡 (slow toàn cục) |

### VI.D.4 — Discovery winner per market

| Market | Winner | Median TTV | Activation | Diễn giải |
|--------|--------|-----------:|-----------:|-----------|
| 🇰🇷 KR | **Test Full** | 79.8s | 25.3% | Onboarding lead user đến mock exam đầu tiên — 80 giây sau install |
| 🇯🇵 JP | **Test Full** | 153.8s | **32.7%** | Highest adoption (1/3 user mới làm Full Test trong 24h), TTV 2.5 phút |
| 🇹🇼 TW | **Test Full** | 92.5s | 22.6% | Cũng Full Test fastest |

**Pattern toàn cục:** **Full Test = "default landing point" cho user mới** ở cả 3 markets. Onboarding flow Migii JLPT hiệu quả guide new user đến mock exam ngay.

### VI.D.5 — KR by OS (Onboarding focus)

| Feature | KR Android (n=1,297) | KR iOS (n=1,718) | iOS vs Android |
|---------|--------------------:|-----------------:|:--------------:|
| Practice Vocab | 144.7s (n=426) | 104.1s (n=589) | iOS -41s |
| Practice Grammar | 679.1s (n=103) | 509.9s (n=135) | iOS -169s |
| **Test Full** | **69.0s** (n=310) | 88.0s (n=453) | Android -19s |
| Test Mini | 454.2s (n=42) | 530.5s (n=43) | Android -77s |
| **Test Skill** | **683.6s** 🔴 (n=48) | **109.3s** ⚡ (n=97) | **iOS -575s outlier** |
| Roadmap | 251.2s (n=166) | 141.9s (n=388) | iOS -109s |
| LP Placement | 426.5s (n=49) | 197.2s (n=264) | iOS -230s |

### Diễn giải

**🟢 Onboarding KR KHÔNG có vấn đề lớn:**
- Full Test 80s (FASTEST 3 markets), Vocab 117s (FASTEST), Skill Test 143s (FASTEST), LP Placement 207s (FASTEST) — **5/7 features KR fastest**
- Onboarding flow effective: user mới đến core features trong 1-3 phút sau install

**🔴 Phát hiện outlier nghiêm trọng — Skill Test KR Android:**
- iOS user mới reach Skill Test trong **109 giây** (~2 phút).
- Android user mới mất **684 giây** (~11 phút).
- Gap **575 giây** (10 phút) — **bug discoverability nghiêm trọng** trên Android cho new users.
- Hypothesis: Skill Test menu trên Android ẩn sâu hơn iOS, hoặc onboarding flow Android không show Skill Test entry.

**🔴 Mini Test discoverability cho new users:**
- KR 471s (~8 phút), JP 532s (~9 phút), TW 140s (~2 phút).
- Adoption new user 1.6-2.8% — feature gần như invisible cho user mới.
- TW làm tốt nhất (140s) — cần investigate UI khác biệt TW vs KR/JP.

**🟡 Grammar onboarding chậm 3 markets:**
- 538-759s (9-13 phút) — feature ẩn cho user mới.
- Activation chỉ 7-9% trong 24h — chỉ user chủ động tìm Grammar mới đến được.

**Pattern OS KR onboarding:** iOS faster cho 5/7 features (Vocab, Grammar, Skill Test, Roadmap, LP). Android faster cho Full Test + Mini Test. iOS onboarding flow KR đang work tốt hơn Android.

**So sánh session_start TTV vs first_open TTV (KR):**

| Feature | session_start P50 (VI.C) | first_open P50 (VI.D) | Δ for new users |
|---------|------------------------:|----------------------:|----------------:|
| Full Test | 71.7s | 79.8s | **+8s** (gần như equal) |
| Vocab | 76.0s | 117.2s | +41s |
| Roadmap | 124.6s | 174.8s | +50s |
| LP Placement | 162.1s | 206.6s | +45s |

Full Test gap chỉ +8s → user mới tìm Full Test gần như nhanh bằng user cũ → onboarding default destination thật. Vocab/Roadmap/LP gap +40-50s → user mới mất thêm thời gian discover so với user cũ đã quen menu.

---

## VII. Strategy Alignment — vs NSM Target

| KPI | Target (Strategy 4M) | T3 KR | T4 KR | Status |
|-----|---------------------:|------:|------:|:------:|
| DAU/MAU | ≥ 10% | 36.6% | 31.0% | 🟢 well above (warning trend) |
| D1 retention overall | ≥ 22% | 40.8% | 41.6% | 🟢 well above |
| D1 retention iOS | ≥ 22% | 20.9% | 17.6% | 🟡 below target |
| D30 Android | ≥ 2.5% | **28.9%** | _partial_ | 🟢🟢🟢 well above |
| D30 iOS | ≥ 2.5% | 1.4% | _partial_ | 🔴 below target |

### Trục 0 Retention Prerequisite

Strategy quy định Trục 0 (Daily Mission, Streak, Onboarding Fix) phải hoàn thành Q2-Q3/2026 trước khi scale GTM. Data T4 ủng hộ priority này:
- iOS retention crisis (D7 4%) cho thấy onboarding iOS chưa effective
- Stickiness DAU/MAU đang giảm trend (-5.6pp MoM)
- Cross-market completion gap (KR last #4/6 features) → cần retention mechanics để giữ user trong learning loop

**Verdict:** 🟡 **Phía Engagement & Retention tổng thể vẫn trên target (driven by Android healthy)** nhưng iOS layer kéo trung bình xuống. KHÔNG được scale acquisition cho đến khi Trục 0 Retention ship + iOS gap fix.

---

## VIII. Insights & Actions

### Suggested Actions

⚠️ **Đây là suggested actions từ phân tích — owner và timeline pending team alignment. KHÔNG phải commitments.** Owner column gợi ý role nào nên handle, không phải đã assigned.

| # | Suggested Action | Suggested Owner | Linked OKR |
|---|------------------|----------------|------------|
| 1 | **Investigate iOS retention "honeymoon→flat" pattern** — iOS D1-D7 range 36% (acceptable) drop xuống D8-D14 14.8% (vs Android 61%). Why? Check: push notification frequency D7-D14, daily mission engagement, content pacing, premium prompt timing. Output: 1-pager findings + fix backlog | Product Lead + iOS Tech Lead | Trục 0 Retention sequence |
| 2 | **Fix Roadmap Entrance Test Android tracking** (event `roadmapentrancevc` chỉ iOS) — block dữ liệu cho PRD bỏ entrance test. Sau fix, chạy A/B LP vs Roadmap entrance để decision data-driven | Tech Lead Android + Analytics | PRD Roadmap simplification |
| 3 | **Learning Profile UX gap** — view 35% MAU nhưng complete 3.4%. Ship A/B test variants: (a) auto-prompt placement test khi vào tab profile, (b) shorter placement (5 câu thay 10), (c) inline progress save | Product Designer + Frontend | Trục 1 Depth Learning Profile |
| 4 | **Investigate KR Android TTV anomaly + tracking gap** — Aggregate TTV Android 21s vs JP 2.4s, TW 1.2s (likely là pofile_tab_view fast tap). Per-feature TTV: Vocab/Full Test KR Android FAST (~64-74s), Roadmap/LP Placement SLOW (166-231s). Fix Android session_start tracking gap (chỉ 53% MAU có session_start vs iOS 99%). Output: root cause + UX fix backlog | Tech Lead Android + Product Designer | Trục 0 Activation friction |
| 5 | **Investigate Grammar iOS KR friction** — median TTV 259.5s, gấp 2.2x KR Android (116s) và 3.4x TW (77s). Outlier nghiêm trọng. Check: Grammar menu path trên iOS, có dialog/paywall chặn không, version-specific bug. Fix có thể là quick-win lớn (Grammar adoption 6.3% MAU = #2 Practice skill) | iOS Tech Lead + Product Designer | Practice depth quality |
| 6 | **Mini Test discoverability** — TTV 208s slowest 3 markets (vs TW 103s), adoption chỉ 1.7% MAU. New user activation chỉ 2.8% trong 24h, TTV 471s. Test surfacing options: (a) home screen card, (b) roadmap-suggested mini test, (c) post-Full Test prompt. TW Mini Test new user TTV 140s — investigate UI khác biệt | Product Designer | Feature discoverability |
| 7 | **🆕 Skill Test KR Android onboarding bug** — new user reach Skill Test trong 684s (Android) vs 109s (iOS). Gap 575s (~10 phút) — anomaly nghiêm trọng. Check menu path Skill Test trên Android cho user mới, onboarding flow Android có show Skill Test entry không | Tech Lead Android + Product Designer | Trục 0 Onboarding |

### Quan sát phụ (theo dõi, chưa cần action)

- **Roadmap Express T5 monitoring** — T4 = first-month-with-reliable-tracking baseline. T5 cần có MoM fair comparison đầu tiên (cả tracking đã reliable)
- **iOS package click drop 5%** (vs Android 31%) — UI/UX issue cần investigate riêng (out of this report scope)
- **KR iOS strength** — activation rate 57.6% TỐT NHẤT 3 markets, không cần intervention; tận dụng pattern này cho marketing/UA target iOS KR
- **Onboarding KR effective overall** — 5/7 features KR fastest discovery cho new user (Full Test 80s, Vocab 117s, Skill Test 143s, LP 207s, Grammar 538s). KR cohort 39% MAU = UA stage; tận dụng "Full Test default destination" pattern

---

## IX. Verification Pass (Auto-Research)

Mỗi insight chính được verify bằng cross-check query / alternative methodology để loại trừ giải thích bịa hoặc artifact.

| # | Insight v1.0 | Verification approach | Result | Status v1.1 |
|---|-------------|----------------------|--------|------------|
| H1 | MAU +27% MoM | Query T2 (Feb 2026) baseline để xem có phải seasonal | T2 không có data (BQ export bắt đầu 06/3) → không thể verify backward | 🟡 Stand alone, không có baseline trước |
| H2 | iOS retention crisis (D7 4%) | Compute D1-D7 RANGE retention thay vì D7 EXACT | iOS D1-D7 range = 36.1% (vs Android 76.7%) — gap 2x, KHÔNG 11x | 🔄 **Revised** (xem Section II.2) |
| H3 | Roadmap Express +622% adoption | Daily series Express T2-T4 toàn cục check launch event + typo events | **Tracking fix gradual** (feature có từ T12/2025): Phase 1 ~13/3 (`src_view` typo → `scr_view` đúng), Phase 2 ~26/3 (click event firing rate). T3 data **undercounted do bug**, không phải baseline thật. T4 = first-month-with-reliable-tracking | 🔄 **Revised** (xem Section III) |
| H4 | Roadmap Entrance > LP Placement (completion 51% vs 20%) | Same-user overlap analysis qua user_pseudo_id | Confirmed: 304 unique RM-only T4 users không dùng LP | 🟢 Confirmed |
| H5 | KR adoption #1 trên 6/6 features | Same query methodology applied to JP, TW | Confirmed: KR adoption % MAU cao nhất tất cả | 🟢 Confirmed |
| H6 | DAU/MAU 31% T4 (declining trend) | Recompute DAU avg với multiple inclusion methods | Stable 31% regardless of anomaly day handling | 🟢 Confirmed |

### Hidden findings từ verification

1. **iOS engagement pattern khác Android**: iOS user "honeymoon" D1-D7 (36% return) rồi flat về 14% D8-D14. Android maintain ~60% xuyên suốt 30 ngày. Đây là pattern mobile thông thường (iOS users hay churn sớm) nhưng KR iOS có gap đặc biệt lớn — có thể do localization, paywall first-session, hoặc iOS-specific UX.

2. **Roadmap Express tracking đã reliable từ ~01/4** — global daily ~450-580 users là steady state THẬT (không phải "ramp"). Câu hỏi đúng cho T5: (a) completion 48.6% có giữ được không, (b) actual usage vs original launch T12/2025 đã có baseline nào (cần check Firebase/internal database không qua GA4)?

3. **iOS new user T3 cohort engagement mật độ cao**: D0 install day 168 events/user, D1-D7 range 191 events/user — users WHO DO RETURN engage HEAVILY. Pattern "binge or quit" — không có mid-tier user.

### Verification queries reference

Tất cả queries verification + raw output saved trong session log. Reproducible bằng `mcp__ga4__ga4_bq_query` với BigQuery dataset `mytest-1cbde.analytics_217236032`.

---

## Appendix A — Data Caveats

1. **GA4 export gaps**: T3 missing 1-5/3 (data start 06/3). Một số ngày trong T3 (16-19, 30-31) và T4 (1-3, 14-17, 28-30) chỉ available trong `events_intraday_*` — query đã UNION ALL cả 2 nguồn.
2. **Anomaly low-DAU days**: T3 (06-08, 20-22) và T4 (04-06, 18-20) có DAU < 200 — đây là ramp-up data export, KHÔNG phải engagement drop. Loại khỏi tính DAU avg.
3. **D30 T4 partial**: chỉ T4 cohort install ngày 1-7/4 đã đủ 30 ngày data tính đến hôm nay 6/5. Skip D30 T4 trong comparison.
4. **Roadmap Basic+Express overlap**: 35% T4 users dùng cả 2 modes (282/806). Total adoption ≠ Sum(Basic, Express) × 0.5; computed via UNION distinct.
4a. **Roadmap Express tracking fix history** — Feature có từ T12/2025 nhưng `express_roadmap_click` event broken (typo + firing rate). Fix gradual 13-26/3/2026. T3 KR Express data (41 users) UNDERCOUNTED do tracking bug. T4 KR (296 users) là first-month-with-reliable-tracking. Mọi T3↔T4 Express MoM comparison KHÔNG fair — chỉ T4 đáng tin để baseline T5+.
5. **Placement Test (Roadmap Entrance) iOS-only**: event `roadmapentrancevc` không track Android. Real adoption Android = 0 trong data, nhưng có thể có usage thực tế chưa track. Action #2 fix.
6. **Methodology stricter than baseline 12/04**: baseline dùng `% Home MAU` + view events; report này dùng `% Total MAU` + start-click events. Adoption thấp hơn baseline ~2x là expected.
7. **iOS Placement Test event split**: `start_placement_test_click` (iOS+Android cũ) + `btnStartPlacementTest` (Android C4 bug) — đã UNION cả 2 cho LP placement.
8. **KR JLPT GTM stage**: benchmark theo GTM markets (TW JLPT, JP JLPT giai đoạn early), KHÔNG so với TOPIK KR mature.

## Appendix B — Methodology

- **Country filter**: `geo.country = 'South Korea'`
- **Platform filter**: `device.operating_system IN ('iOS','Android')` (loại web)
- **MAU**: COUNT(DISTINCT user_pseudo_id) per month (any event in month)
- **DAU**: COUNT(DISTINCT user_pseudo_id) per `event_date`
- **WAU**: COUNT(DISTINCT user_pseudo_id) trong rolling 7-day windows
- **Cohort retention**: anchor = MIN(event_date) where `event_name='first_open'`; D_n = active EXACTLY on day n after install (not cumulative)
- **Feature adoption**: SUM(IF user fired start event in month=1, 1, 0) per month / MAU month
- **Feature completion**: SUM(IF user fired BOTH start AND complete events same month=1, 1, 0) / users fired start

## Appendix C — Raw Data Files

- `workspace/bq_kr_engagement_apr_vs_mar.json` — DAU/MAU/WAU
- `workspace/bq_kr_cohort_retention_apr_vs_mar.json` — D1/D7/D14/D30
- `workspace/bq_kr_feature_funnel_apr_vs_mar.json` — 9 features × 4 metrics + Placement comparison
- `workspace/bq_kr_funnel_pipeline_apr_vs_mar.json` — sequential funnel
- `workspace/bq_3market_feature_benchmark_apr.json` — KR vs JP vs TW
- `workspace/bq_3market_ttv_apr.json` — Time-to-Value aggregate (session_start anchor) 3 markets × OS
- `workspace/bq_3market_ttv_per_feature_apr.json` — TTV per feature (session_start anchor, 9 features × 3 markets, KR by OS)
- `workspace/bq_3market_ttv_first_open_per_feature_apr.json` — Onboarding TTV (first_open anchor, 7 features × 3 markets, KR by OS)

---

**Tài liệu liên quan:**
- [[reports/monthly/2026-04-migii-jlpt]] — overall April monthly report
- [[strategy/STRATEGY_4M_2026-2028]] — KR GTM strategy + NSM target
- [[15-feature-adoption-completion-by-country-2026-03]] — T3 baseline
- [[2026-04-feature-effectiveness-ho-so-hoc-tap]] — Learning Profile T4 deep-dive


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[operations/README.md]] — Operations folder index