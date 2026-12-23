# TOPIK Q2–Q4 2026 Roadmap Review

**Ngày review:** 2026-05-07 | **Reviewer:** Chris TK (AI-assisted)
**Nguồn:** CSV Roadmap Q2-Q4, Strategy v2.4, TOPIK Product Bible, PRD Learning Roadmap (eUp Docs, page cũ: 109085020), PRD Gap Recommendation (eUp Docs, page cũ: 109085053), T4 Performance Report, User Research (5 interviews)

---

## 1. Executive Summary

| Trục đánh giá | Status | Ghi chú |
|---|---|---|
| Strategy Alignment | 🔴 Critical | 2 critical mismatches — retention bundle 5 tháng trễ |
| PRD Readiness | 🟡 At Risk | Sign-off done, nhưng DoR thiếu cho cả 2 PRD |
| Sequencing & Dependencies | 🟡 At Risk | Core chain đúng, nhưng practice gap chưa có sprint |
| Persona-Feature Fit | 🟢 On Track | Đúng Segment A / B target cho từng feature nhóm |
| Feature Investment ROI | 🟡 At Risk | Gap Recommendation mạnh, Learning Roadmap uncertain |

**Verdict tổng thể: 🟡 AT RISK** — Roadmap có nền tảng đúng (đúng persona, đúng chuỗi features) nhưng 2 vấn đề timing với Trục 0 retention và trạng thái PRD chưa sẵn sàng deploy có thể làm miss D30 target 2026.

### 3 hành động cần làm ngay (trong tuần này)

| # | Hành động | Owner | Deadline | OKR linked |
|---|---|---|---|---|
| 1 | **Dời Daily Streak + Leaderboard từ T11 → T6-T7** — Streak là core Trục 0, để T11 là lãng phí 5 tháng marketing spend trên D30 1.96% | Thắng ND | T5W1 (trước 11/5) | D30 ≥ 2.5% |
| 2 | **Pull GA4 và định nghĩa success metrics cụ thể cho 2 PRD** — Baseline TBD là blocker của mọi post-launch decision | BA Thuỷ PTT | T5W2 (trước 15/5) | DAU/MAU ≥ 9% |
| 3 | **Hoàn thành tech spike tool gen video trước T5W4** — Nếu không xong trước sprint planning T6, T6 sprint at risk hoàn toàn | Dev lead + Thắng ND | 30/5 (T5W4) | Learning Roadmap T6 gate |

---

## 2. Persona Foundation — Ai là người dùng mục tiêu?

Roadmap Q2-Q4 phục vụ 3 nhóm người dùng có nhu cầu khác nhau. Đánh giá các feature dựa trên 5 cuộc phỏng vấn thực tế trong `data/converted/user-research-migii-topik-phong-van-khach-hang.md`.

| Persona | Đại diện | Segment | Mục tiêu học | Pain point #1 | Pain point #2 |
|---|---|---|---|---|---|
| **P1 — Du học sinh tại Hàn** | Võ Phương Dung, TOPIK 5 | B (advanced) | Học bổng + nâng cấp | App không đáp ứng nhu cầu advanced | Thanh toán từ Hàn về VN phức tạp |
| **P2 — SV Korean Major** | Nguyễn Thị Tuyết Chinh, TOPIK 5 | B | Tốt nghiệp + career | Speaking 5/10 — app không có | Grammar word-level, thiếu sentence structure |
| **P3 — SV mới bắt đầu** | Ngô Ngọc Nguyên Ngân, TOPIK 3 | **A (target)** | Career + lộ trình cấu trúc | Home screen cluttered, không biết bắt đầu từ đâu | Listening là kỹ năng yếu nhất |
| **P4 — EPS Worker** | (composite) | C | Visa E-9 | UI phức tạp cho người mới | Cần gói EPS riêng |

**Map feature vào persona target:**

| Feature cluster | Persona target | Alignment |
|---|---|---|
| Learning Roadmap (T6) | P3 — Segment A | ✅ Đúng |
| Gap Recommendation (T7) | P1 + P2 — Segment B | ✅ Đúng |
| AI grading Q51-52 (T5) | P1 + P2 — advanced | ✅ Đúng |
| Score Prediction (T5) | P1 + P2 | ✅ Prerequisite cho Gap Recommendation |
| Gamification — Streak, Leaderboard (T11) | All segments | ✅ Đúng nhưng timing sai |
| EPS module update (T4 done) | P4 | ✅ Done |
| Grammar upgrade (T12) | P2 | ✅ Đúng — nhưng T12 rất trễ |

---

## 3. Strategy Alignment — Feature-by-Feature

### 3.1 Baseline metrics Q1 2026

| Metric | Target 2026 | Q1 Actual | Status |
|---|---|---|---|
| Revenue | 5.4B VND (full year) | 1.386B (Q1) | 🟢 Pace tốt |
| D30 Retention | ≥ 2.5% | 1.96% | 🔴 -22% vs target |
| D1 Retention | ≥ 22% | 17.74% | 🟡 Close |
| Practice adoption | 60% | 30% | 🔴 -50% vs target |
| DAU/MAU | ≥ 9% | ~6.85% | 🟡 Trending up (KR) |
| TOS | 18 min | 12.26 min | 🔴 -32% |
| CR (conversion) | 1.70% | 2.47% | 🟢 Vượt target |

### 3.2 Feature alignment theo Trục chiến lược

**Trục 0 — Retention Infrastructure (D30 ≥ 2.5%, PREREQUISITE)**

| Feature trong CSV | Tháng | Kỳ vọng strategy | Đánh giá |
|---|---|---|---|
| Daily Streak | T11 | Q2 (T5-T6) | 🔴 Trễ 5 tháng |
| Leaderboard | T11 | Q2 bundle | 🔴 Trễ 5 tháng |
| In-app notifications | T11 | Q2 trigger system | 🔴 Trễ |
| Community Hub / sharing | T10 (từ Take Note) | T7 hard deadline | 🔴 Trễ 3 tháng |
| Score-boosting missions | T9 | T5-T6 (early engagement loop) | 🟡 Có nhưng T9 trễ |
| Goal setting + hours | T8 | Phần của retention bundle | 🟡 Gần hơn nhưng vẫn chậm |
| Learning Roadmap | T6 | Trục 0 retention cho Segment A | 🟢 Đúng timing |
| AI grading Q51-52 | T5 | Value prop premium → CR | 🟢 Đúng |

**Trục 1 — Depth (Học+Luyện)** — Strategy: KHÔNG làm với TOPIK 2026, đợi HSK gate Q1/2027

| Feature | Đánh giá |
|---|---|
| Learning Roadmap (T6) | 🟢 Đây là lộ trình học có hướng dẫn — không phải Học+Luyện đầy đủ. Đúng scope. |
| Grammar upgrade (T12) | 🟢 Enhancement, không phải new depth pillar |
| Vocabulary Hán-Hàn (T11) | 🟢 Content expansion, không cross strategy gate |

**Trục 2 — Breadth (EPS, TOEIC, IELTS)**

| Feature | Tháng | Đánh giá |
|---|---|---|
| Update EPS module | T4 (done) | 🟢 Done |
| MiA → Premium+ migration | T5 | 🟢 Monetization optimization |
| IBT papers update | T9 | 🟢 Content refresh |
| Exam prediction 106-109 | T4/T6/T10/T11 | 🟢 Revenue driver aligned với kỳ thi TOPIK |

### 3.3 Critical Mismatch #1 — Retention Bundle quá trễ

**Vấn đề:** Strategy xác định Daily Streak + Missions + Notification là Trục 0 *prerequisite* phải deploy Q2 (T5-T6) để tạo engagement loop trước khi scale marketing H2. CSV đặt toàn bộ bundle này vào T11.

**Hậu quả cụ thể:**
- Mọi marketing spend T7-T10 sẽ đổ vào người dùng có D30 = 1.96% → churn trước khi được nurture
- Gap Recommendation (T7) có plan nhưng user không có habit loop để execute plan → plan follow-through rate thấp
- Exam prediction T10 burst revenue sẽ đến nhưng repeat purchase rate vẫn 7% (KR) nếu không có streak

**Khuyến nghị:** Tách Daily Streak ra khỏi cluster T11. Deploy Streak + Notification cơ bản ở T6, Leaderboard T7-T8.

### 3.4 Critical Mismatch #2 — Community Hub bị lùi

**Vấn đề:** Strategy yêu cầu Community Hub launch T7 để cải thiện D30 qua social motivation. CSV chỉ có "Take Note → Community sharing" ở T10 — tức là feature đang được build từ giao năng Take Note, không phải Community Hub đầy đủ.

**Hậu quả:** User KR (renew rate 7%) cần community loop để convert từ one-time buyer sang repeat. T10 launch nghĩa là feature này không có dữ liệu thực tế cho đến T11, quá trễ để impact 2026 target.

---

## 4. JTBD Fit — Features có giải quyết đúng Job của người dùng không?

### 4.1 Learning Roadmap vs P3 (Segment A)

**P3 Core Job:** "Khi tôi bắt đầu học tiếng Hàn từ đầu, tôi muốn có lộ trình rõ ràng để cảm nhận tiến bộ và không bỏ cuộc trước khi đến được TOPIK."

| P3 Pain Point | Learning Roadmap có giải quyết không? | Đánh giá |
|---|---|---|
| P1 — Không biết mình đang ở đâu | Progress tracking Lesson/Unit ✅ | 🟢 |
| P2 — Không biết bắt đầu từ đâu | Cấu trúc Unit→Lesson rõ, điểm vào Lesson 1 ✅ | 🟢 |
| P3 — Thiếu ngữ cảnh thực tế | Video + bài tập tình huống theo timestamp ✅ | 🟢 |
| P4 — Không có phản hồi tức thì | Bài tập timestamp + đúng/sai + giải thích ✅ | 🟢 |
| P5 — Học thụ động | Video tự phát + bài tập dẫn dắt ✅ | 🟢 |
| P6 — Phát âm sai từ đầu | Phần phát âm trong mỗi Lesson ✅ | 🟢 |
| P3 dùng Naver rất nhiều | V1 NOT integrated với vocab/external resources | 🟡 Giảm friction nhưng chưa replace Naver |
| Home screen cluttered (P3 feedback thực tế) | PRD không đề cập redesign màn hình chính | 🟡 Entry point mới nhưng Home vẫn cluttered |

**Verdict:** 🟢 Learning Roadmap address đúng và đủ P3 pain points. Một điểm cần theo dõi: PRD không đề cập đến Home screen redesign — nếu entry point vào Learning Roadmap bị chôn trong Home screen cluttered, adoption sẽ thấp dù feature tốt.

**Gap cần bổ sung vào PRD (trước sprint):** Xác định entry point rõ ràng trên Home screen cho Learning Roadmap.

### 4.2 Gap Recommendation vs P1/P2 (Segment B)

**P1/P2 Core Job:** "Khi tôi biết điểm dự đoán của mình, tôi muốn biết chính xác cần luyện gì và mất bao lâu để đạt được level mục tiêu — không muốn đoán mò."

| P1/P2 Pain Point | Gap Recommendation có giải quyết không? | Đánh giá |
|---|---|---|
| Không biết cần cải thiện kỹ năng nào | Δ Nghe / Đọc / Viết rõ ràng ✅ | 🟢 |
| Không biết mất bao lâu | Timeline ước tính (tuần + tổng giờ) ✅ | 🟢 |
| Không biết chiến lược nào tối ưu | 4 presets + fitness score ✅ | 🟢 |
| Khi nào có thể thi? | Exam Session Recommendation ✅ | 🟢 |
| Speaking 5/10 — P2's #1 pain | TOPIK không có Speaking component → out of scope | 🟡 Không thể giải quyết, nhưng đây là TOPIK constraint, không phải PRD gap |

**Verdict:** 🟢 Gap Recommendation address đúng P1/P2 jobs. Dependency quan trọng: feature này hoàn toàn phụ thuộc Score Prediction (T5) có đủ data per user. Cần đặt minimum data threshold rõ ràng — PRD đã có edge case "< 10 câu/dạng bài" ✅.

---

## 5. PRD Quality Review

### 5.1 Learning Roadmap PRD (eUp Docs, page cũ: 109085020)

| Dimension | Trạng thái | Ghi chú |
|---|---|---|
| Business Objective | ✅ Rõ | Tăng retention Segment A — đúng mục tiêu |
| Problem Statement | ✅ Chi tiết | 6 pain points × persona × nguyên lý học tập |
| Success Metrics | 🔴 TBD toàn bộ | Cả baseline lẫn target đều TBD — không thể đánh giá post-launch |
| Scope In/Out | ✅ Rõ ràng | Không làm AI adaptive, không tích hợp vocab/mock exam ở V1 |
| Happy Path | ✅ Đủ 2 flows | Flow rõ ràng |
| Edge Cases | ✅ 6 cases | Bao gồm cả Premium expiry + video fail |
| User Stories | ✅ 8 US + AC | Chi tiết, testable |
| Design | 🔴 Designer TBD | Figma chưa có — sprint T6 là 4 tuần nữa |
| Tech readiness | 🔴 Tool gen video chưa chọn | "Cần tech spike + cost estimate trước sprint" — đây là hard gate |
| Persona alignment | ✅ Segment A | Đúng |
| **DoR overall** | 🔴 **Chưa đủ** | 3 blockers: metrics TBD + Designer TBD + video tool TBD |

**Blockers phải resolve trước T6 sprint planning:**
1. Chọn tool gen video + cost estimate → quyết định build vs buy vs hybrid
2. Assign Designer + bắt đầu Figma ngay tuần này (T5W1)
3. Pull GA4 để có adoption baseline (có thể proxy bằng % user vào Learning tab hiện tại)

### 5.2 Gap Recommendation PRD (eUp Docs, page cũ: 109085053)

| Dimension | Trạng thái | Ghi chú |
|---|---|---|
| Business Objective | ✅ Rõ | Tăng engagement luyện tập có trọng tâm |
| Problem Statement | ✅ Đúng P1/P2 | "Không biết phải làm gì tiếp theo sau khi có điểm dự đoán" |
| Success Metrics | 🔴 4/4 metrics TBD | Plan Adoption Rate, Follow-through Rate, Score Improvement, 14-day Retention — tất cả TBD |
| Algorithm logic | ✅ Chi tiết trong demo | Score gap → difficulty coefficient → improvement rate (r) per band — có demo v2.0 |
| Happy Path | ✅ 3 flows | Flow 3 (BE/AI team config) — good for maintenance |
| Edge Cases | ✅ 10 cases | Bao gồm cả offline + outdated exam calendar |
| User Stories | ✅ 6 US + AC | Đủ |
| Design | 🔴 Designer TBD | Figma chưa có |
| Tech readiness | 🟡 Score Prediction prerequisite | Score Prediction T5 phải xong trước khi test Gap Recommendation |
| Free vs Premium | 🟡 Chưa differentiate | V1 Free = Premium — không có monetization lever ở feature này |
| **DoR overall** | 🟡 **Gần đủ** | 3 TBD cần resolve: Success Metrics targets + Designer + verify min score TOPIK II |

**Blockers phải resolve trước T7 sprint planning:**
1. Định nghĩa Success Metrics targets (có thể reference benchmark từ Duolingo, Elsa — 14-day retention sau onboarding ~40-50%)
2. Verify minimum per-skill score TOPIK II (data từ BE team)
3. Assign Designer + Figma T5-T6

---

## 6. Feature Investment — ROI Snapshot

Đánh giá 3 nhóm feature có investment lớn nhất:

### Learning Roadmap (T6)

| Dimension | Đánh giá | Ghi chú |
|---|---|---|
| Development cost | 🔴 Cao | Video infra (tech spike), AI video gen cost ongoing, content curriculum build |
| Retention impact | 🟢 Cao nếu lands well | D7 target +15% — credible nếu Segment A adoption đủ lớn |
| Revenue impact | 🟡 Medium | Freemium gate (3 free lessons) tạo upgrade CTA — ARPPU chưa tăng trực tiếp |
| Time to value | 🔴 Dài | Cần produce video content + build curriculum trước khi user trải nghiệm |
| Risk | 🔴 Cao | Tool gen video chưa chọn — nếu cost quá cao hoặc quality thấp, toàn bộ feature at risk |
| **ROI rating** | 🟡 | **High potential nhưng execution-heavy. Cần tech spike confirm trước khi commit sprint.** |

### Gap Recommendation (T7)

| Dimension | Đánh giá | Ghi chú |
|---|---|---|
| Development cost | 🟢 Thấp-Medium | Build trên Score Prediction infra sẵn có; algorithm đã có demo v2.0 |
| Retention impact | 🟢 Cao | 14-day retention target sau tạo plan — user có commitment loop |
| Revenue impact | 🟢 Medium-High | Plan → practice → milestone → upsell chuỗi tự nhiên |
| Time to value | 🟢 Nhanh | Score Prediction data sẵn → Gap Analysis tính ngay |
| Risk | 🟡 Thấp-Medium | Phụ thuộc Score Prediction T5 landing tốt; algorithm đã validate qua demo |
| **ROI rating** | 🟢 | **Highest ROI trong Q2-Q4. Nên bảo vệ timeline T7 bằng mọi giá.** |

### Gamification Bundle — Daily Streak + Leaderboard (T11)

| Dimension | Đánh giá | Ghi chú |
|---|---|---|
| Development cost | 🟢 Medium | Standard features, không phức tạp về tech |
| Retention impact | 🟢 Cao (về tác động) | Streak là proven retention mechanic |
| Timing impact | 🔴 Sai | T11 → chỉ tác động T11-T12 (2 tháng), quá ngắn để move D30 metric 2026 |
| Opportunity cost | 🔴 Cao | 5 tháng delay = 5 tháng marketing spend lãng phí trên low retention |
| **ROI rating** | 🔴 | **Feature đúng, timing sai. Move lên T6-T7 để maximize 2026 impact.** |

---

## 7. Risk Matrix

| # | Rủi ro | Severity | Xác suất | Tác động | Mitigation | Owner | Deadline |
|---|---|---|---|---|---|---|---|
| R1 | Tool gen video không ready trước T6 sprint | 🔴 Critical | Cao | T6 bị skip hoặc delay toàn bộ Learning Roadmap | Tech spike phải xong T5W4 (30/5); nếu fail → điều chỉnh sang record video thủ công + outsource | Dev lead | 30/5 |
| R2 | Daily Streak ở T11 khiến D30 không đạt 2.5% cuối năm | 🔴 Critical | Cao | Miss retention OKR → impact 2027 budget planning | Move Streak + Notification lên T6, Leaderboard T7-T8 | Thắng ND | T5W1 |
| R3 | Success metrics TBD → không thể đánh giá feature sau launch | 🟡 High | Chắc chắn nếu không act | "Blind" post-launch evaluation, không học được gì | Pull GA4 baselines T5W2; set proxy targets nếu cần (D7 +15%, Adoption rate >30%) | BA Thuỷ | T5W2 |
| R4 | Score Prediction T5 không đủ data per user → Gap Recommendation T7 không có gì để recommend | 🟡 High | Trung bình | Feature T7 ra mà 60-70% users không được trải nghiệm | Đặt threshold entry point rõ ràng; design "nudge" để users hoàn thành đủ bài luyện | Thắng ND + Dev | T6W2 |
| R5 | Practice adoption 30% không được address → Gap Recommendation plan không được execute | 🟡 High | Cao | Plan adoption rate thấp → feature perceived là "nice to have" | Kết hợp Goal Setting T8 + Missions T9 như execution path; consider nhỏ UX sprint cho practice flow T7-T8 | Thắng ND | T7 |

---

## 8. Recommendations

### Priority 1 — Phải làm trong 2 tuần (trước T5W2)

**R-01: Dời Daily Streak + In-app Notification lên T6**
- Tách khỏi cluster T11, deploy cùng Learning Roadmap T6
- Streak không cần nhiều custom content — có thể reuse game loop từ JLPT nếu applicable
- Owner: Thắng ND | Deadline: Confirm sprint plan T5W1 | OKR: D30 ≥ 2.5%

**R-02: Pull GA4 baselines cho cả 2 PRD ngay tuần này**
- Learning Roadmap: proxy = % user vào Learning tab hiện tại + D7 của users vào tab này
- Gap Recommendation: proxy = % users xem Score Prediction dashboard
- Owner: BA Thuỷ PTT | Deadline: 15/5 | OKR: DoR cho T6/T7 sprint

**R-03: Assign Designer cho cả 2 PRD và bắt đầu Figma T5W1**
- Nếu không có designer, PM tự wireframe → Figma hi-fi sau
- Owner: Thắng ND (assign) | Deadline: 11/5

### Priority 2 — Trong T5 (trước 31/5)

**R-04: Hoàn thành tech spike tool gen video**
- Evaluate ≥ 2 options: HeyGen / Synthesia / in-house TTS + animation
- Output: cost per video, quality sample, build time estimate
- Nếu cost không khả thi → pivot sang recorded video (giáo viên thật) hoặc slide-based lesson
- Owner: Dev lead + Thắng ND | Deadline: 30/5 | Gate: T6 sprint planning

**R-05: Bổ sung entry point Learning Roadmap vào Home screen redesign scope**
- PRD hiện tại không đề cập đến entry point trên Home
- P3 feedback: "Home cluttered" — nếu không fix, adoption rate Learning Roadmap sẽ thấp
- Owner: Designer + Thắng ND | Deadline: T5W3

**R-06: Dời Leaderboard lên T7-T8 (sau Streak T6)**
- Gamification bundle cần deploy trước Community T10 để tạo engagement layer
- Leaderboard phát huy mạnh nhất khi kết hợp với Community feature
- Owner: Thắng ND | Deadline: Confirm trong sprint planning T6

### Priority 3 — T6-T7 (trước khi đi vào sprint)

**R-07: Xem xét UX sprint nhỏ cho Practice flow trước Gap Recommendation**
- Practice adoption 30% là bottleneck của Gap Recommendation execution
- Không cần full redesign — chỉ cần UX polish: entry point rõ hơn, progress indicator, "tiếp tục từ chỗ dừng"
- Owner: Designer + PO | Deadline: T7W1

**R-08: Xác định differentiation Free vs Premium cho Gap Recommendation**
- V1 Free = Premium — không có monetization lever
- Cân nhắc: Free chỉ xem Gap (không tạo plan) / Premium mới tạo full plan → tạo CTA upsell tự nhiên
- Owner: Thắng ND | Deadline: Trước T7 sprint planning

---

## Appendix: Roadmap CSV — Feature-by-Feature Status

| Tháng | Feature | Trục | Persona | Strategy Alignment |
|---|---|---|---|---|
| T4 (done) | Update UI toàn app | Trục 0 | All | 🟢 |
| T4 (done) | Đề dự đoán 106 | Revenue | P1/P2 | 🟢 |
| T4 (done) | Refactor code | Tech debt | — | 🟢 |
| T4 (done) | Update EPS module | Trục 2 | P4 | 🟢 |
| T4 (done) | Complete video learning | Prerequisite | P3 | 🟢 |
| T5 | Learning through mistakes | Trục 0 | P1/P2 | 🟢 |
| T5 | AI grading Q51-52 | CR + ARPPU | P1/P2 | 🟢 |
| T5 | MiA → Premium+ | Monetization | All | 🟢 |
| T5 | Score Prediction | Prerequisite T7 | P1/P2 | 🟢 |
| T6 | Practice by difficulty | Trục 0 | All | 🟡 Cần track adoption |
| T6 | Đề dự đoán 107 | Revenue | P1/P2 | 🟢 |
| T6 | Video L1 + quiz | Trục 0 (Roadmap) | P3 | 🟡 Phụ thuộc tech spike |
| T7 | Video L2 + quiz | Trục 0 (Roadmap) | P3 | 🟡 Phụ thuộc tech spike |
| T7 | Refactor code | Tech debt | — | 🟢 |
| T8 | ODB optimization | Tech | — | 🟢 |
| T8 | Goal setting + hours | Trục 0 | All | 🟡 Tốt nhưng trễ |
| T9 | Score-boosting missions | Trục 0 | P1/P2 | 🟡 Đúng nhưng nên T6-T7 |
| T9 | IBT papers update | Content | P1/P2 | 🟢 |
| T10 | Đề dự đoán 108 | Revenue | P1/P2 | 🟢 |
| T10 | Take Note → Community | Trục 0 | All | 🔴 Nên T7 |
| T11 | Đề dự đoán 109 | Revenue | P1/P2 | 🟢 |
| T11 | In-app notifications | Trục 0 | All | 🔴 Nên T6 |
| T11 | Leaderboard | Trục 0 | All | 🔴 Nên T7-T8 |
| T11 | Daily Streak | Trục 0 | All | 🔴 Nên T6 |
| T11 | Vocab Hán-Hàn | Content | P1/P2 | 🟢 |
| T12 | Wrapped Up | Engagement | All | 🟢 |
| T12 | Grammar upgrade | Depth-lite | P2 | 🟢 |


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[data/README.md]] — Data folder index