# PRD: Lò Luyện AI Tutor — Sprint 30 ngày (v1.0 = 4 Mắt)

> **Version**: 2.0 — Rescoped theo concept v3.0 (4 mắt)
> **Ngày**: 2026-09-09 | **Cập nhật**: 2026-09-11
> **Owner**: Product Lead (Chris)
> **Status**: Draft — chờ review BO/CTO
> **Concept doc**: [[2026-09-ai-tutor-final-sprint-30-45-concept]] v3.0
> **Strategy ref**: [[STRATEGY_4M_2026-2028]] Trục 0 + Trục 1 Phase 3
> **Roadmap ref**: [[2026-H2-JLPT-product-roadmap]] WS1 + WS2

---

## 0. Executive Summary

**Một câu**: Lò Luyện AI Tutor v1.0 ship đúng **4 mắt xích** — Thấy khoảng cách → Có phác đồ → Làm mỗi ngày → Nhìn khoảng cách đóng lại — và dùng chính vòng đó để kích hoạt Score Prediction + Hồ sơ Học tập (2 module đã launch nhưng chỉ 1,7% served rate).

**Scope v1.0 — chỉ 4 mắt, không hơn**:

| Mắt | Tên | Free/Paid | Vai trò |
|---|---|---|---|
| **Mắt 1** | Gap Reveal | **Free** | Hook — tạo nhận thức khoảng cách |
| **Mắt 2** | Prescription | **Paid** | Trái tim — thứ defensible, là cái mở khóa trả tiền |
| **Mắt 3** | Daily Brief | Paid | Engine giữ chân — Trục 0, kéo D30 |
| **Mắt 4** | Readiness Update | Paid | Chính đáng hóa số tiền + cảm xúc |

Mọi thứ ngoài 4 mắt (Error Autopsy 4 loại, Exam Tactics, SRS "Học 1 ôn 5" 5-touch, 3 giai đoạn sư phạm Junbi/Taisaku/Luyện đề, 3 Target Tiers, Pass Guarantee, AI Chat, Virtual Exam Mode, Anxiety Thermometer, Sprint Buddy) → **OUT of v1**, xem §11 và concept §8.

**Tại sao bây giờ**:
- Kỳ thi JLPT T12/2026 (thi 6/12) → 30 ngày Sprint bắt đầu ~6/11 → ship T10 là deadline cứng
- Score Prediction + Hồ sơ HT đã launch nhưng 56K viewers chỉ 939 served (1,7%) → thiếu activation vehicle
- D30 retention 1,84% → Mắt 3 (Daily Brief) là prototype Daily Mission cho Trục 0
- Revenue add-on $34K–142K/năm, one-time, không cannibalize subscription

**Thay đổi lớn so với PRD v1.0**:

| Hạng mục | PRD v1.0 (cũ) | PRD v2.0 (này) |
|---|---|---|
| Số feature ship | 10 (§4.1–4.10) | 4 (một per mắt) |
| Entry points | E1–E7 (7 điểm) | E1–E4 (4 điểm) |
| FOMO triggers | F1–F5 (5 trigger) | F1–F3 (3 trigger) |
| Pricing tier | 2 tier + Guarantee ở Phase 2 | 2 tier, không Guarantee |
| Target Tier | 3 tier (Survival/Comfortable/Excellence) | Không có — 1 plan/user |
| Dev effort | 10–14 tuần | **8–10 tuần** |
| Revenue/năm | $45K–238K | $34K–142K |
| North Star | Sprint Pass Rate Lift | **Readiness Lift ≥ +20pp** |

Cắt scope làm revenue projection giảm ~40%, nhưng đổi lại: ship kịp kỳ T12, dev effort giảm 30%, và thu được data calibration để mở Guarantee tier ở v2 (tier đó mới là thứ nâng average ticket).

---

## 1. Bối cảnh: Vấn đề Score Prediction & Hồ sơ HT

### 1.1 Hiện trạng 2 module

| Module | Launch | Chức năng | Adoption |
|---|---|---|---|
| **AI Dự đoán điểm** | 16/03/2026 | Ensemble (Statistical + Ridge) → xxx/180 + per-skill 0–60. Input: Placement Test (IRT 3PL) + Full/Mini history | LP viewers 56.269, served **939 (1,7%)** 🔴 |
| **Hồ sơ HT Phase 2** | 26/03/2026 | Mục tiêu 3 mốc điểm, xác suất đạt mục tiêu, radar 4 KN, auto-detect "Cần cải thiện" | CTA CTR 53,8% 🟢 nhưng funnel vào chưa tối ưu |

### 1.2 Tại sao adoption thấp

| Root cause | Chi tiết | Mắt nào giải quyết |
|---|---|---|
| **Không có "lý do" để check** | Prediction chỉ cập nhật khi hoàn thành test, mà user ít làm test | Mắt 1 (tạo lý do làm test) + Mắt 4 (tạo lý do quay lại xem) |
| **Thiếu action sau prediction** | Biết "92/180" rồi làm gì? Không có kế hoạch kèm theo | Mắt 2 (prediction → phác đồ) |
| **Funnel bị ngắt** | Hồ sơ HT thay tab Cài đặt → user không biết ở đâu. iOS onboarding popup chưa implement | E1–E4 (4 entry points đều dẫn qua Score Prediction) |
| **Confidence Level thấp** | User mới 1–3 tests = "Đang cải thiện" → prediction chưa đáng tin → bỏ qua | Mắt 3 + 4 (Sprint bắt buộc 5+ tests/30 ngày) |
| **One-way data** | Prediction chỉ "show", không "act" | Vòng 4 mắt = two-way loop |

### 1.3 Insight cốt lõi

> **Score Prediction thiếu ACTIVATION VEHICLE. Bốn mắt chính là activation vehicle đó.**

- **Urgency** → Mắt 1: "Còn 30 ngày. Bạn thiếu 8 điểm."
- **Action** → Mắt 2: "3 việc cần làm, theo thứ tự này."
- **Habit** → Mắt 3: "Hôm nay học cái này. Tap là chạy."
- **Feedback** → Mắt 4: "52% → 66% ↑. Khoảng cách đang đóng." → quay lại Hồ sơ HT

---

## 2. Product Definition

### 2.1 Tên sản phẩm

**Lò Luyện AI Tutor** (AI Tutor Sprint)

| Market | Tên hiển thị |
|---|---|
| VN | "Lò Luyện 30 Ngày" |
| KR | "30일 AI 스프린트" |
| JP | "AI チューター 30日スプリント" |
| EN | "AI Tutor: 30-Day Sprint" |

### 2.2 Đối tượng

| Persona | Context | v1 phục vụ thế nào |
|---|---|---|
| **Cruncher Jiwon** (KR, 19–28) | Deadline-driven, 2–4h/ngày, WTP $10–15 | Session 60' — drill sâu 3 ROI skills |
| **Hải** (JP worker, 30) | Visa pressure, 10–20'/ngày | Session 15' — plan compress còn 1–2 skill |
| **User JLPT chung** | 30–45 ngày trước thi, đã dùng Migii ≥1 tháng | Session 30' — mặc định |

v1 KHÔNG có Target Tier. Cá nhân hóa v1 đến từ **2 biến**: (a) ROI ranking từ diagnostic, (b) available minutes/day. Không phải từ tier user tự chọn.

### 2.3 Scope — In/Out

**IN — v1.0 (PRD này)**

| # | Feature | Mắt |
|---|---|---|
| 1 | Rapid Diagnostic 15' (extend Placement Test IRT) | Mắt 1 |
| 2 | Gap Reveal screen (3 thành phần: số gap, 3 chỗ thiếu, câu hứa) | Mắt 1 |
| 3 | ROI Score Engine v1 (rule-based improvability) | Mắt 2 |
| 4 | Prescription screen (ROI ranking + Transparent Reasoning + 70-20-10) | Mắt 2 |
| 5 | Sprint Plan Generator (ROI → 30-day schedule) | Mắt 2 |
| 6 | Daily Brief card + Session Player (warm-up + drill + reflection) | Mắt 3 |
| 7 | SRS warm-up cơ bản (PracticeWrongDB → scheduling) | Mắt 3 |
| 8 | Accountability push (morning / evening / miss / weekly) | Mắt 3 |
| 9 | Re-planning logic (miss days / ahead / late entry) | Mắt 3 |
| 10 | Readiness Score engine + update triggers | Mắt 4 |
| 11 | Readiness UI + Hồ sơ HT Sprint widget | Mắt 4 |
| 12 | Entry points E1–E4 + FOMO triggers F1–F3 | Cross |
| 13 | Sprint Paywall 2 tier ($0 / $15–25) | Cross |
| 14 | Event tracking Sprint-specific | Cross |

**OUT — v1.0**

| Feature | Lý do OUT | Khi nào |
|---|---|---|
| 3 giai đoạn sư phạm (Junbi→Taisaku→Luyện đề) | v1 ưu tiên ROI-first hơn timeline-first; cần content architecture nặng | v2 |
| SRS "Học 1 ôn 5" (5-touch đầy đủ) | Cần 5 variant per concept → content cost. v1 dùng SRS cơ bản | v2 |
| Error Autopsy (4 loại lỗi) | Cần classification model train trên chính data Sprint v1 | v2 |
| Exam Tactics module (5 dạng bài) | Content-heavy, 15–25 bài content | v2 |
| Pass Guarantee tier ($30–50) | Cần prediction accuracy ≥85% sau calibration kỳ T12 | v2 |
| Exam Trend Prediction | Cần 5+ năm frequency analysis | v2 |
| Virtual Exam Mode | Full mock + proctoring lite | v2 |
| AI Chat Tutor | LLM integration | v2 |
| 3 Target Tiers | v1 = 1 plan/user | v3 |
| Anxiety Thermometer / Sprint Buddy | Emotional + social layer | v3 |
| Sprint 60 ngày / Cross-cert (TOPIK, HSK) | Scale sau khi validate JLPT | v4 |

### 2.4 Điều kiện kích hoạt Sprint

| Điều kiện | Giá trị |
|---|---|
| Level hỗ trợ v1 | **N2 only** (40% users, question bank tag N2 trước — xem D4) |
| Cửa sổ Sprint | 45 → 0 ngày trước exam date |
| Yêu cầu user | Có `target_exam_date` (từ Hồ sơ HT Phase 2). Nếu chưa có → prompt set trong flow Mắt 1 |
| Platform v1 | App-first (iOS + Android). Web sau — xem D5 |

---

## 3. Kiến trúc tích hợp — Nối với luồng hiện tại

### 3.1 Bản đồ 4 mắt trong app

```
┌──────────────────────────────────────────────────────────────────────┐
│                          MIGII JLPT APP                              │
│                                                                      │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌──────┐  ┌──────────────┐ │
│  │Luyện tập│  │Lộ trình │  │  Thi    │  │Nâng  │  │  Hồ sơ HT    │ │
│  │ (Tab 1) │  │ (Tab 2) │  │ (Tab 3) │  │ cấp  │  │   (Tab 5)    │ │
│  └────┬────┘  └─────────┘  └────┬────┘  └──────┘  └──────┬───────┘ │
│       │                         │                         │         │
│    E1 │ Banner              E3  │ Post-test CTA       E2  │ Card    │
│       │                         │                         │         │
│       └──────────┬──────────────┴────────────┬────────────┘         │
│                  │      E4: Push (35/30/25d) │                      │
│                  ▼                            ▼                      │
│       ┌──────────────────────────────────────────────┐              │
│       │  MẮT 1 — GAP REVEAL  (FREE)                  │              │
│       │  Rapid Diagnostic 15' ──► "Thiếu 8đ, 3 chỗ" │              │
│       └────────────────────┬─────────────────────────┘              │
│                            ▼                                         │
│       ┌──────────────────────────────────────────────┐              │
│       │  ═══ PAYWALL  $15–25 one-time ═══           │              │
│       └────────────────────┬─────────────────────────┘              │
│                            ▼                                         │
│       ┌──────────────────────────────────────────────┐              │
│       │  MẮT 2 — PRESCRIPTION  (PAID)                │              │
│       │  ROI ranking + Reasoning ──► Sprint Plan 30d │              │
│       └────────────────────┬─────────────────────────┘              │
│                            ▼                                         │
│       ┌──────────────────────────────────────────────┐              │
│       │  MẮT 3 — DAILY BRIEF  (30 ngày)     ◄──────┐│              │
│       │  "Hôm nay: cái này" ──► Session Player     ││              │
│       └────────────────────┬─────────────────────────┘│             │
│                            ▼                          │             │
│       ┌──────────────────────────────────────────────┐│             │
│       │  MẮT 4 — READINESS UPDATE                   ││             │
│       │  "52% → 66% ↑"  ───────────────────────────┘│             │
│       └────────────────────┬─────────────────────────┘              │
│                            │                                         │
│                            ▼  F3: Progress FOMO                      │
│       ┌──────────────────────────────────────────────┐              │
│       │  AI DỰ ĐOÁN ĐIỂM (Ensemble) — Hồ sơ HT      │              │
│       │  Prediction sống, cập nhật, có lý do xem     │              │
│       └──────────────────────────────────────────────┘              │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### 3.2 Entry Points — E1 đến E4

Nguyên tắc: **mọi entry đều dẫn qua Score Prediction trước khi vào Sprint.** User phải thấy con số của mình → FOMO → Mắt 1.

| # | Vị trí | Trigger | UI Element | Điều kiện |
|---|---|---|---|---|
| **E1** | **Home** (Tab 1) | 45 ngày trước exam (từ 22/10 cho kỳ T12) | Banner hero thay slot promo hiện tại. Copy: *"Còn X ngày. Bạn đang thiếu bao nhiêu điểm?"* CTA: **"Kiểm tra 15 phút →"** | Có `target_exam_date`, level = N2, chưa mua Sprint |
| **E2** | **Hồ sơ HT** (Tab 5) | Luôn hiện trong cửa sổ Sprint | Card dưới "Điểm dự đoán": *"Điểm của bạn: 92/180. Cần 90 để đỗ — margin quá mỏng. AI Tutor có phác đồ 30 ngày."* CTA: **"Xem khoảng cách →"** | Có prediction (≥1 test) |
| **E3** | **Post-test result** (Placement / Full / Mini) | Hoàn thành test bất kỳ | Section thêm vào màn kết quả: *"So với mức đỗ: thiếu X điểm. Xem X điểm này nằm ở đâu →"* | Trong cửa sổ Sprint |
| **E4** | **Push notification** | 35, 30, 25 ngày trước exam | *"JLPT T12 còn X ngày. Điểm dự đoán: [Y]/180. Đủ đỗ chưa? →"* | Opt-in push |

**Đã cắt khỏi v1**: E5 Lộ trình banner (cạnh tranh nhận thức với Sprint — gây nhầm lẫn "Lộ trình vs Sprint khác gì"), E6 post-exam score-release event (là campaign theo mùa, không phải product surface thường trực). Cân nhắc lại ở v2.

### 3.3 Data Feeds — mỗi mắt lấy data từ đâu

| Mắt | Data source hiện có | Dùng thế nào | Effort |
|---|---|---|---|
| **Mắt 1** | Placement Test API `adaptive-testing/survey` | Rapid Diagnostic = Placement + 10–15 câu per-skill deep-dive | Thấp — extend |
| **Mắt 1** | IRT 3PL Engine (production) | Item selection (Fisher Information), EAP θ estimation | Zero |
| **Mắt 1** | Ensemble Score Prediction | Con số gap: predicted vs pass threshold | Thấp — thêm trigger |
| **Mắt 2** | Question bank 5.528 items (IRT calibrated a, b, c) | Exam Weight + difficulty cho ROI Score | **Cần tag thêm** sub-skill + frequency |
| **Mắt 2** | Hồ sơ HT radar 4 KN | Cross-validate ROI ranking với "Cần cải thiện" auto-detect | Thấp — read |
| **Mắt 2** | Full/Mini Test history | FeatureBuilder input (last 10 tests, time-weighted) | Zero |
| **Mắt 3** | `PracticeWrongDB` | SRS warm-up scheduling (5 câu review/session) | Thấp — thêm scheduling |
| **Mắt 3** | Push Notification system | Accountability Loop templates | Thấp — thêm template |
| **Mắt 3** | Practice/Drill engine hiện có | Main Drill nội dung | Zero |
| **Mắt 4** | Ensemble prediction + Sprint session data | Readiness formula input | Trung bình — engine mới |
| **Mắt 4** | Hồ sơ HT UI (Tab 5) | Sprint widget slot | Trung bình — UI mới |
| Cross | User profile `target_exam_date` | Countdown + Sprint window trigger | Zero |

**Chỉ 1 hạng mục cần đầu tư content thật**: question bank tagging (sub-skill + exam frequency). Đây là blocker cứng của Mắt 2 — xem §8 Phase 0 và D4.

### 3.4 Prediction vs Readiness — phân biệt rõ

Đây là điểm dễ gây nhầm lẫn nhất khi implement. Hai số khác nhau, hai cadence khác nhau:

| | **Score Prediction** | **Readiness Score** |
|---|---|---|
| Thang | 0–180 (điểm JLPT) | 0–100% |
| Câu hỏi trả lời | "Bạn đang ở đâu?" | "Bạn sẵn sàng chưa?" |
| Nguồn | Ensemble model, CHỈ từ test (Placement/Full/Mini) | Prediction + completion + accuracy trend |
| Cadence update | Khi hoàn thành test | Sau MỖI session |
| Owner | Module hiện có | Sprint module (mới) |
| Hiển thị ở | Hồ sơ HT (đã có) | Sprint dashboard + Hồ sơ HT widget (mới) |

**Rule cứng**: daily drill KHÔNG update prediction (drill ≠ test, sẽ làm nhiễu Ensemble). Daily drill CHỈ update Readiness.

| Event trong Sprint | Update Prediction? | Update Readiness? |
|---|---|---|
| Rapid Diagnostic (Day 1) | ✅ | ✅ (baseline) |
| Daily drill session | ❌ | ✅ |
| Mini Checkpoint (Day 8, 15) | ✅ | ✅ |
| Mock Test (Day 23, 26) | ✅ | ✅ |

Tổng test/Sprint = 1 Diagnostic + 2 Checkpoint + 2 Mock = **5 tests** → đủ đẩy Confidence Level lên "Trung bình", tiến gần "Cao" (9+).

### 3.5 FOMO Triggers — F1 đến F3

| # | Trigger | Timing | Message | Dẫn đến |
|---|---|---|---|---|
| **F1** | **Countdown FOMO** | E1 banner + E4 push (35/30/25 ngày) | "Còn X ngày. Điểm dự đoán: Y/180. Cần 90." | → Hồ sơ HT → Mắt 1 |
| **F2** | **Gap FOMO** | Sau mỗi test (E3) + sau Diagnostic | "Bạn thiếu X điểm. X điểm này nằm ở 3 chỗ — và bù được trong 30 ngày." | → Paywall → Mắt 2 |
| **F3** | **Progress FOMO** | Cuối mỗi session (Mắt 4) + weekly report CN | "Readiness 64% → 66%. Tuần trước 52%. Xem prediction cập nhật →" | → Hồ sơ HT → prediction sống |

**Đã cắt khỏi v1**: F4 Social FOMO ("87% Sprint users đạt ≥70%") và F5 Peer FOMO (so sánh phút học với trung bình). Cả hai cần **cohort baseline chưa tồn tại** — không có data kỳ đầu thì con số là bịa. Bật ở v2 sau khi có data kỳ T12.

### 3.6 FOMO Loop giải quyết adoption thế nào

| Root cause (§1.2) | Mắt / Trigger giải quyết |
|---|---|
| Không có lý do check | F1 (countdown) + F3 (progress mỗi ngày) |
| Thiếu action sau prediction | Mắt 2 — prediction → phác đồ trực tiếp |
| Funnel bị ngắt | E1–E4, tất cả dẫn qua Score Prediction |
| Confidence Level thấp | Mắt 3+4 buộc 5 tests/30 ngày (§3.4) |
| One-way data | Mắt 4 → Hồ sơ HT → Mắt 3 = vòng kín |

**Projection adoption Score Prediction sau launch:**

| Metric | Trước Sprint | Sau Sprint (target) | Logic |
|---|---|---|---|
| LP viewers | 56.269/tháng | 70.000+ | E1/E4 dẫn vào Hồ sơ HT |
| Served users | 939 (1,7%) | ≥8.000 (≥15%) | Mắt 1 miễn phí → nhiều user làm test hơn |
| Confidence "Cao" (9+ tests) | <5% | ≥30% Sprint users | 5 tests/Sprint + history trước đó |
| CTA CTR | 53,8% | ≥60% | Sprint context = urgency cao hơn |
| KR-G served rate | 1,7% | ≥15% (Q3) → ≥30% (Q4) | Sprint + WS3 fix funnel |

---

## 4. Feature Spec — MẮT 1: GAP REVEAL (Free)

### 4.1 Rapid Diagnostic

| Thuộc tính | Chi tiết |
|---|---|
| **Tên UI** | "Kiểm tra nhanh AI" / "AI 진단 테스트" |
| **Độ dài** | 15 phút, 30–40 câu adaptive |
| **Engine** | Placement Test IRT 3PL hiện có. `P(θ) = c + (1-c)/(1+e^(-a(θ-b)))`, c=0.25. Item selection: Fisher Information. θ estimation: EAP |
| **Branching** | Nếu user có Placement Test <30 ngày: **skip sàng lọc**, chỉ chạy 10–15 câu per-skill deep-dive (~7 phút). Nếu chưa: full 30–40 câu |
| **Stopping rule** | SE(θ) < 0.3 per skill, hoặc đạt max items |
| **Output** | θ per sub-skill → Ensemble prediction → Gap Reveal payload |
| **Free/Paid** | **FREE, không giới hạn số lần** (rate limit: 1 lần/7 ngày để tránh farm) |

### 4.2 Gap Reveal Screen — đúng 3 thành phần

Nguyên tắc thiết kế: **không radar 8 trục, không competency map 4 zone, không heatmap.** Ba thứ, theo thứ tự đọc.

**Thành phần 1 — Con số khoảng cách**

```
┌────────────────────────────────────┐
│  Điểm dự đoán:      82 / 180      │
│  Điểm cần đỗ:       90 / 180      │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━   │
│  Thiếu:              8 điểm        │
└────────────────────────────────────┘
```

**Thành phần 2 — 8 điểm nằm ở đâu**

```
1. 聴解 即時応答      thiếu ~4 điểm    ← bù được
2. 文法 条件表現      thiếu ~3 điểm    ← bù được
3. 読解 情報検索      thiếu ~2 điểm    ← bù được

   (6 sub-skill khác đang ổn — không cần đụng)
```

**Thành phần 3 — Một câu hứa hẹn + CTA duy nhất**

```
"8 điểm này có thể bù trong 30 ngày.
 AI Tutor có phác đồ."

        [ Xem phác đồ → ]
```

### 4.3 Acceptance Criteria — Mắt 1

| # | AC |
|---|---|
| M1-1 | Diagnostic hoàn thành trong ≤15 phút với ≥80% user (p80 duration) |
| M1-2 | Chỉ list sub-skill có gap > 0 VÀ improvability ≥ 0.5. Không list skill đã đạt/vượt threshold |
| M1-3 | Số sub-skill hiển thị: **tối đa 3**. Nếu có >3 chỗ thiếu → hiện top 3 theo ROI, gộp phần còn lại thành 1 dòng |
| M1-4 | Nếu predicted ≥ threshold (user đã đủ đỗ) → đổi copy sang margin framing: *"Bạn đang ở 92/180, trên mức đỗ 2 điểm. Margin quá mỏng — 3 chỗ này giúp bạn đỗ chắc."* |
| M1-5 | Diagnostic xong → trigger Ensemble prediction update trong ≤5s, số mới hiện trên Hồ sơ HT |
| M1-6 | CTA "Xem phác đồ" là **CTA duy nhất** trên màn hình (không có secondary CTA cạnh tranh) |
| M1-7 | Màn hình render đầy đủ khi offline-cached prediction; nếu Ensemble fail → fallback dùng θ thô + disclaimer |

### 4.4 Conversion logic

Gap Reveal miễn phí không phải vì hào phóng: **thấy khoảng cách mà không có phác đồ = khó chịu hơn không biết gì**. Đó là conversion pressure tự nhiên, thay cho hard-sell.

Hệ quả thiết kế: màn Gap Reveal **không được** tự giải quyết vấn đề. Không gợi ý "vào Luyện tập làm bài Nghe", không link sang Lộ trình. Lối ra duy nhất là Mắt 2.

---

## 5. Feature Spec — MẮT 2: PRESCRIPTION (Paid — trái tim)

### 5.1 ROI Score Engine

```
ROI Score = (Score Impact × Improvability × Exam Weight) ÷ Time Cost
```

| Factor | Định nghĩa | Nguồn v1 | Calibration v2 |
|---|---|---|---|
| **Score Impact** | Điểm tổng tăng nếu master sub-skill này | `gap × question_frequency` từ IRT item bank | Từ delta thực tế Sprint kỳ 1 |
| **Improvability** | Bù được trong 30 ngày? (0–1) | **Rule-based**: reflex skills (聴解 即時応答, 文法 pattern) = 0.8–0.9; deep knowledge (読解 長文, 語彙 類義語) = 0.2–0.4 | Regression trên accuracy delta thực tế |
| **Exam Weight** | % đề thi chiếm bởi sub-skill | Question bank tag `exam_frequency` | Cập nhật theo đề T12 |
| **Time Cost** | Giờ cần để master | Rule-based: `base_hours[sub_skill_type] × (1 / available_minutes_normalized)` | Từ actual time-to-target |

**Bảng improvability v1 (rule-based, N2)** — cần Content review trước khi code:

| Sub-skill type | Improvability | Lý do |
|---|---|---|
| 聴解 即時応答 (instant response) | 0.85 | Phản xạ + pattern, luyện là lên |
| 文法 条件表現 / pattern-based | 0.80 | Hữu hạn pattern, học được |
| 文法 並べ替え | 0.70 | Pattern + kỹ thuật |
| 読解 情報検索 (scan/retrieve) | 0.70 | Kỹ thuật scan, luyện được |
| 聴解 課題理解 | 0.60 | Cần vocab nền |
| 語彙 類義語 | 0.60 | Cần khối lượng từ lớn |
| 語彙 用法 | 0.50 | Cần khối lượng + nuance |
| 読解 長文 | 0.30 | Cần vocab + đọc nhanh, không lên nhanh |
| 漢字 読み | 0.25 | Khối lượng lớn, 30 ngày không đủ |

### 5.2 Ví dụ tính toán (Jiwon, N2, 30 ngày)

| Sub-skill | Gap | Impact | Improv. | Weight | Time | **ROI** | Rank |
|---|---|---|---|---|---|---|---|
| 聴解 即時応答 | -18 | 15 | 0.85 | 12% | 8h | **19.1** | #1 |
| 文法 条件表現 | -12 | 10 | 0.80 | 8% | 6h | **10.7** | #2 |
| 読解 情報検索 | -15 | 12 | 0.70 | 10% | 10h | **8.4** | #3 |
| 読解 長文 | -25 | 18 | 0.30 | 15% | 25h | **3.2** | #5 |
| 語彙 類義語 | -20 | 8 | 0.60 | 6% | 12h | **2.4** | #7 |

**Đây là bằng chứng của luận điểm sản phẩm**: 語彙 類義語 có gap LỚN NHẤT (-20) nhưng ROI THẤP NHẤT. Logic phổ thông "học cái yếu nhất" → xếp #1 → **sai**. Logic ROI → xếp #7 → **đúng**.

### 5.3 Prescription Screen — 3 card

**Card 1 — Xếp hạng ROI: "3 việc cần làm, theo thứ tự này"**

```
#1  聴解 即時応答                    ROI 19.1
    Ước tính +15 điểm trong 2 tuần
    8 giờ tổng · 25 phút/ngày

#2  文法 条件表現                    ROI 10.7
    Ước tính +10 điểm trong 10 ngày
    6 giờ tổng · 20 phút/ngày

#3  読解 情報検索                    ROI 8.4
    Ước tính +8 điểm trong 2 tuần
    10 giờ tổng · 30 phút/ngày
```

**Card 2 — Transparent Reasoning: "Tại sao thứ tự này"**

Đây là phần defensible nhất của sản phẩm. Template có 3 slot lý do CÓ + 1 slot lý do KHÔNG:

```
Tại sao 即時応答 trước?

1. Hiệu quả cao — chiếm 12% đề N2. Bạn đang sai 30%.
   Giảm còn 10% = +15 điểm.
2. Cải thiện nhanh — dạng này là phản xạ + pattern.
   User tương tự cải thiện 50–60% trong 2 tuần.
3. Đòn bẩy — Listening tốt hơn làm Reading dễ hơn
   (nhiều bài N2 Reading dựa trên Listening pattern).

Tại sao KHÔNG ôn 類義語?
Gap lớn (-20) nhưng improvability thấp (0.6),
time cost cao (12h). 30 ngày không đủ để tăng
đáng kể. Dồn vào 3 skill trên hiệu quả hơn.
```

**Card 3 — Phân bổ thời gian 70-20-10**

| % | Zone | Nội dung |
|---|---|---|
| **70%** | Strike Zone | Top 3 ROI sub-skills |
| **20%** | Buffer Zone | Skill gần ngưỡng đỗ — duy trì, không để trượt |
| **10%** | Checkpoint | Mini test để cập nhật Readiness (Mắt 4) |

### 5.4 Sprint Plan Generator

| Thuộc tính | Chi tiết |
|---|---|
| **Input** | ROI rankings, `days_remaining`, `available_minutes_per_day`, pass threshold, current predicted score |
| **Output** | `sprint_plan` + 30 bản ghi `sprint_session` (planned) |
| **Cấu trúc plan** | Không chia giai đoạn sư phạm (v2). v1 = **sequential ROI focus**: dồn vào ROI#1 đến khi đạt target accuracy → chuyển ROI#2 → ROI#3. Checkpoint chèn Day 8, 15; Mock Day 23, 26; Day 29–30 = buffer |
| **Target accuracy per skill** | `min(0.80, current_accuracy + improvability × 0.4)` |
| **Số skill theo thời gian** | ≥25 ngày & ≥30'/ngày → 3 skill · 20–24 ngày hoặc 15'/ngày → 2 skill · <20 ngày → 1–2 skill |

### 5.5 Paywall

| Vị trí | Ngay sau Gap Reveal, trước Prescription Card 1 |
|---|---|
| **Preview cho user free** | Thấy TÊN 3 sub-skill (đã hiện ở Mắt 1) nhưng **KHÔNG** thấy: ROI score, ước tính điểm, thứ tự ưu tiên, reasoning, daily plan |
| **Giá** | $15–25 one-time (xem D2 về A/B range per market) |
| **Framing** | *"Phí thi JLPT = $50–65. Đỗ ngay lần đầu = tiết kiệm $50 + 6 tháng chờ kỳ sau."* |
| **Refund** | Hoàn tiền nếu request trong 7 ngày đầu và completion <3 ngày |

### 5.6 Acceptance Criteria — Mắt 2

| # | AC |
|---|---|
| M2-1 | ROI ranking hiển thị **đúng 3 item**. Nếu <3 sub-skill đủ điều kiện → hiện số có, không pad |
| M2-2 | Mỗi item có: sub-skill name (JP + bản dịch), ROI score, ước tính điểm, tổng giờ, phút/ngày |
| M2-3 | Transparent Reasoning có **≥2 lý do CÓ** và **≥1 lý do KHÔNG** (skill ROI thấp bị loại). Nếu không có skill nào bị loại → bỏ slot KHÔNG |
| M2-4 | Mọi con số trong reasoning phải trace được về data thật (exam weight từ tag, accuracy từ history). **Không hardcode con số minh họa** |
| M2-5 | Ước tính điểm ("+15 điểm") kèm disclaimer: *"ước tính, không phải cam kết"* |
| M2-6 | Plan generator trả về plan hợp lệ cho mọi `days_remaining` ∈ [7, 45] và `available_minutes` ∈ {15, 30, 60, 120} |
| M2-7 | Nếu question bank chưa tag đủ sub-skill của user's level → **không hiện Sprint entry** cho level đó (fail closed, không đoán) |
| M2-8 | Paid user reload prescription → thấy đúng plan đã sinh, không sinh lại (plan immutable trừ khi re-plan trigger) |

---

## 6. Feature Spec — MẮT 3: DAILY BRIEF (Paid — engine giữ chân)

### 6.1 Daily Brief Card

Vị trí: **thay slot banner promo trên Home (Tab 1)** cho Sprint active user.

```
┌─────────────────────────────────────┐
│  Day 12/30 — Lò Luyện N2            │
│                                     │
│  Hôm nay: 聴解 即時応答 Drill #9     │
│  ⏱ 25 phút  ·  🎯 75% accuracy     │
│                                     │
│  Hôm qua: +3% accuracy             │
│  Readiness: 64% → 66% ↑            │
│                                     │
│  [ Bắt đầu ngay ]                   │
│                                     │
│  "Giữ nhịp 5 ngày nữa để đạt       │
│   75% target ở 即時応答."           │
└─────────────────────────────────────┘
```

**Zero decision cost là yêu cầu chức năng, không phải mỹ từ**: user không chọn học gì, không chọn số câu, không chọn độ khó. AI đã quyết. Một tap → vào session.

### 6.2 Session Player — 3 block

| Block | Tỷ lệ | Nội dung | Nguồn |
|---|---|---|---|
| **Warm-up** | ~10% | 5 câu review lỗi sai gần nhất (SRS cơ bản) | `PracticeWrongDB` |
| **Main Drill** | ~80% | Drill tập trung ROI skill hiện hành | Question bank, IRT-matched difficulty |
| **Reflection** | ~10% | AI feedback: accuracy delta + readiness delta | Sprint engine |

Scaling theo `available_minutes_per_day`:

| Tổng | Warm-up | Main Drill | Reflection |
|---|---|---|---|
| 15' | 2' (3 câu) | 11' | 2' |
| 30' | 3' (5 câu) | 24' | 3' |
| 60' | 5' (8 câu) | 50' | 5' |
| 120' | 8' (12 câu) | 104' | 8' |

v1 **không có** Exam Tactics block, **không có** Buffer Touch block, **không có** 5-touch SRS. Ba block, hết.

### 6.3 Accountability Loop (AI Tracker)

| Timing | Loại | Message | Kênh |
|---|---|---|---|
| 07:00 | Morning nudge | "Day 12/30. Hôm nay: 聴解 drill 25 phút. Khi nào bắt đầu?" | Push |
| 20:00 (nếu chưa học) | Evening reminder | "Còn 4 giờ. 10 phút cũng được — bài hôm nay có thể rút gọn." | Push |
| Sau session | Summary | "+2% accuracy. Streak: 8 ngày. Readiness: 64% → 66%." | In-app |
| Miss 1 ngày | Recovery soft | "Không sao — plan tự điều chỉnh." | Push |
| Miss 2+ ngày | Recovery + re-plan | "Bạn chậm hơn plan. Rút từ 3 skill xuống 2 skill trọng tâm?" | Push + in-app |
| Chủ nhật | Weekly report | Prediction delta + readiness delta + so sánh tuần | In-app + push |

Giờ push theo timezone user. Cap **2 push/ngày** (morning + 1 trong evening/recovery) để tránh notification fatigue.

### 6.4 Re-planning Logic (v1 — 3 trigger)

| Trigger | Điều kiện | Hành động |
|---|---|---|
| **Compress (miss)** | Miss ≥2 ngày liên tiếp | Giảm số skill (3→2, 2→1), giữ top ROI. Giữ nguyên Mock schedule |
| **Accelerate** | Accuracy ROI#1 ≥ target trước hạn | Chuyển sang ROI#2 sớm; nếu còn thời gian, thêm ROI#4 |
| **Late entry** | `days_remaining` < 20 tại thời điểm tạo plan | Plan sinh với 2 skill (hoặc 1 nếu <12 ngày), bỏ Checkpoint Day 15 |

v1 không có re-plan theo score drop hay tier change (không có tier).

### 6.5 Acceptance Criteria — Mắt 3

| # | AC |
|---|---|
| M3-1 | Daily Brief render trong ≤1s khi mở Home (dùng cached plan, không chờ network) |
| M3-2 | Từ Home → câu hỏi đầu tiên của session: **đúng 1 tap**, không màn trung gian |
| M3-3 | Session có thể pause/resume; resume giữa block trở lại đúng câu đang làm |
| M3-4 | Warm-up chỉ lấy câu từ `PracticeWrongDB` của chính user; nếu <3 câu khả dụng → skip warm-up, dồn thời gian vào Main Drill |
| M3-5 | Session partial (<50% hoàn thành) vẫn ghi `sprint_session` status=partial và update Readiness theo phần đã làm |
| M3-6 | Re-plan chạy tự động (không cần user confirm) nhưng **phải thông báo** thay đổi gì |
| M3-7 | Cap 2 push/ngày/user. Không push trong 22:00–07:00 local |
| M3-8 | Nếu user hoàn thành session Day N, Daily Brief chuyển sang trạng thái "Đã xong hôm nay" + preview Day N+1 (không cho học trước quá 1 ngày) |

### 6.6 Vì sao Mắt 3 = Trục 0

Daily Brief không chỉ là feature của Sprint — nó là **prototype của Daily Mission + Streak cho Trục 0 Retention**. Nếu Sprint cohort đạt D30 ≥25% và active days ≥22/30, cùng mechanic được tách ra thành standalone Daily Mission cho toàn app (không cần mua Sprint).

Đây là cơ sở cho quyết định **D1** (§12): Sprint = implementation vehicle cho WS1.

---

## 7. Feature Spec — MẮT 4: READINESS UPDATE (Paid — chính đáng hóa)

### 7.1 Readiness Score

```
Readiness = f(Predicted Score, Pass Threshold, Completion Rate, Accuracy Trend)
```

| Component | Weight v1 | Nguồn |
|---|---|---|
| Score margin `(predicted - threshold) / threshold` normalized | 0.50 | Ensemble prediction |
| Accuracy trend 7 ngày ở ROI skills | 0.25 | `sprint_session.accuracy_rate` |
| Completion rate (sessions done / planned to date) | 0.15 | `sprint_session` status |
| Prediction confidence `c` | 0.10 | IRT confidence heuristic |

Weight cần review + calibrate sau kỳ 1 — xem §10 rủi ro R1.

### 7.2 Readiness Display

```
Readiness: 66% ↑
━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░
"Tuần trước: 52%. Khoảng cách đang đóng."

Từng kỹ năng:
  聴解  ████████░░  72%  ↑ +15%
  文法  ██████░░░░  58%  ↑ +8%
  読解  █████░░░░░  52%  ↑ +4%
```

### 7.3 Verdict — honest, không optimistic

| Readiness | Verdict |
|---|---|
| ≥80% | "Bạn sẵn sàng. Tự tin bước vào phòng thi." |
| 60–79% | "Có thể đỗ. Tập trung [X] trong [Y] ngày còn lại." |
| <60% | "Xác suất chưa cao. [Chiến lược cụ thể]. Cân nhắc dời thi nếu có thể." |

Nếu user chưa sẵn sàng, AI phải dám nói thật. Đây là trust builder — và là điều kiện tiên quyết để v2 mở được Pass Guarantee tier.

### 7.4 Hồ sơ HT Sprint Widget

Mắt 4 là **lý do user quay lại Hồ sơ HT mỗi tuần**. Widget mới trên Tab 5, ngay trên card "Điểm dự đoán", chỉ hiện khi Sprint active.

```
┌──────────────────────────────────────┐
│  Hồ sơ học tập            ⚙️        │
├──────────────────────────────────────┤
│  📅 JLPT N2 — 6/12/2026             │
│     ⏰ Còn 28 ngày                   │
│                                      │
│  ┌──────────────────────────────────┐│
│  │  🔥 LÒ LUYỆN 30 NGÀY            ││
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ││
│  │  Readiness: 66% 🟡              ││
│  │  ████████████████░░░░░░          ││
│  │  (Tuần trước: 52% → +14%)       ││
│  │                                  ││
│  │  Day 12/30 · Streak 8 ngày      ││
│  │  Đang tập trung: 聴解 即時応答    ││
│  │                                  ││
│  │  [Vào Sprint →]                 ││
│  └──────────────────────────────────┘│
│                                      │
│  ┌──────────────────────────────────┐│
│  │  Điểm dự đoán                   ││
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━   ││
│  │  112 / 180  (trước Sprint: 105) ││
│  │  ↑ +7 điểm sau 12 ngày           ││
│  │  Đỗ: 90/180                     ││
│  │  Confidence: Trung bình (7 tests)││
│  │  Xác suất đỗ: 74% 🟢            ││
│  │  (trước Sprint: 62%)            ││
│  └──────────────────────────────────┘│
│                                      │
│  ┌──────────────────────────────────┐│
│  │  [Radar 4 kỹ năng]              ││
│  │  Từ vựng:  ██████░░ 35/60       ││
│  │  Ngữ pháp: █████░░░ 27/60 ↑+5   ││
│  │  Đọc hiểu: █████░░░ 30/60 ↑+2   ││
│  │  Nghe hiểu:██████░░ 32/60 ↑+12  ││
│  │  ─── Sprint focus ───            ││
│  └──────────────────────────────────┘│
│                                      │
│  ┌──────────────────────────────────┐│
│  │  Tiến độ phác đồ                ││
│  │  #1 聴解 即時応答  ███████░ 82%  ││
│  │  #2 文法 条件表現  ███░░░░░ 34%  ││
│  │  #3 読解 情報検索  ░░░░░░░░ Chưa ││
│  └──────────────────────────────────┘│
└──────────────────────────────────────┘
```

Lưu ý: card "Tiến độ phác đồ" thay cho card "Sprint Progress GĐ1/GĐ2/GĐ3" của PRD v1 — v1.0 không có giai đoạn sư phạm, tiến độ đo theo **3 ROI skill**.

### 7.5 Acceptance Criteria — Mắt 4

| # | AC |
|---|---|
| M4-1 | Readiness update trong ≤2s sau khi session complete |
| M4-2 | Luôn hiện **so sánh mốc trước** (tuần trước, hoặc Day 1 nếu <7 ngày). Không bao giờ hiện số trần không context |
| M4-3 | Readiness **không được giảm** do lý do thời gian trôi đơn thuần — chỉ giảm khi accuracy trend giảm hoặc completion giảm |
| M4-4 | Prediction và Readiness hiển thị tách biệt, có tooltip giải thích khác nhau (§3.4) |
| M4-5 | Verdict <60% phải kèm action cụ thể, không chỉ cảnh báo |
| M4-6 | Widget Hồ sơ HT ẩn hoàn toàn khi không Sprint active (không hiện empty state) |
| M4-7 | Deep link từ session summary → Hồ sơ HT phải scroll tới đúng widget Sprint |

---

## 8. Technical Architecture

### 8.1 Kiến trúc hệ thống

```
┌──────────────────────────────────────────────────────────────┐
│                  CLIENT (iOS / Android)                       │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌──────────────────┐   │
│  │Mắt 1    │ │Mắt 2    │ │Mắt 3    │ │Mắt 4             │   │
│  │Diagnostic│ │Prescrip.│ │Daily    │ │Readiness +       │   │
│  │+ Gap UI │ │+ Paywall│ │Brief +  │ │Hồ sơ HT widget   │   │
│  │         │ │         │ │Session  │ │                  │   │
│  └────┬────┘ └────┬────┘ └────┬────┘ └────────┬─────────┘   │
└───────┼───────────┼───────────┼───────────────┼─────────────┘
        ▼           ▼           ▼               ▼
┌──────────────────────────────────────────────────────────────┐
│               API LAYER (migii-jlpt-api)                      │
│  ┌────────────────────┐ ┌──────────────┐ ┌────────────────┐  │
│  │ Sprint Module (NEW)│ │Existing APIs │ │Score Predict   │  │
│  │                    │ │              │ │(Existing)      │  │
│  │ POST /sprint/      │ │ adaptive-    │ │                │  │
│  │   diagnostic/start │ │ testing/     │ │ Ensemble       │  │
│  │ POST /sprint/      │ │ survey       │ │ FeatureBuilder │  │
│  │   diagnostic/submit│ │              │ │                │  │
│  │ GET  /sprint/gap   │ │ PracticeWrong│ │ prediction     │  │
│  │ GET  /sprint/      │ │ DB           │ │ update trigger │  │
│  │   prescription     │ │              │ │                │  │
│  │ POST /sprint/create│ │ Full/Mini    │ │ confidence     │  │
│  │ GET  /sprint/today │ │ Test engine  │ │ heuristic      │  │
│  │ POST /sprint/      │ │              │ │                │  │
│  │   session/complete │ │ Practice/    │ │                │  │
│  │ GET  /sprint/      │ │ Drill engine │ │                │  │
│  │   readiness        │ │              │ │                │  │
│  └─────────┬──────────┘ └──────┬───────┘ └───────┬────────┘  │
└────────────┼───────────────────┼─────────────────┼───────────┘
             ▼                   ▼                 ▼
┌──────────────────────────────────────────────────────────────┐
│                        DATA LAYER                             │
│  ┌──────────────┐ ┌────────────────┐ ┌──────────────────┐    │
│  │Sprint DB(NEW)│ │Existing DB     │ │IRT Item Bank     │    │
│  │              │ │                │ │(Existing)        │    │
│  │sprint_plan   │ │User profile    │ │5.528 items       │    │
│  │sprint_session│ │Practice history│ │a, b, c params    │    │
│  │sprint_       │ │PracticeWrongDB │ │+ sub_skill (NEW) │    │
│  │  progress    │ │Test results    │ │+ exam_freq (NEW) │    │
│  │sprint_srs_   │ │IRT θ           │ │                  │    │
│  │  item        │ │                │ │                  │    │
│  └──────────────┘ └────────────────┘ └──────────────────┘    │
└──────────────────────────────────────────────────────────────┘
```

### 8.2 API Contract

| Endpoint | Method | Mắt | Input | Output | Auth |
|---|---|---|---|---|---|
| `/sprint/eligibility` | GET | Cross | — | `{eligible, reason, days_remaining, level}` | User |
| `/sprint/diagnostic/start` | POST | 1 | `{level}` | `{session_id, first_items, mode: full\|deep_dive}` | User |
| `/sprint/diagnostic/submit` | POST | 1 | `{session_id, item_id, answer, response_time_ms}` | `{next_item}` hoặc `{done: true}` | User |
| `/sprint/gap` | GET | 1 | `{diagnostic_session_id}` | `{predicted, threshold, gap, top_gaps[3], promise_copy}` | User (free) |
| `/sprint/prescription` | GET | 2 | — | Full nếu entitled, preview nếu không | User |
| `/sprint/create` | POST | 2 | `{available_minutes_per_day}` | `{sprint_plan_id, sessions[30]}` | **Entitled** |
| `/sprint/today` | GET | 3 | — | `{day_number, activity, target_accuracy, yesterday_delta, readiness}` | Entitled |
| `/sprint/session/complete` | POST | 3 | `{session_id, items[], duration, accuracy}` | `{readiness_before, readiness_after, message, replan?}` | Entitled |
| `/sprint/readiness` | GET | 4 | — | `{score, delta_week, per_skill[], verdict, trend[]}` | Entitled |

**Entitlement check**: `/sprint/create` và mọi endpoint Mắt 3–4 phải verify Sprint Pass server-side. Không tin client flag.

### 8.3 Database Tables (mới)

```sql
-- Phác đồ Sprint cho mỗi user
sprint_plan:
  id, user_id, level,
  target_score,                    -- pass threshold (+ margin, xem D6)
  available_minutes_per_day,       -- 15 | 30 | 60 | 120
  exam_date, start_date, end_date, total_days,
  status,                          -- active | completed | abandoned | paused
  roi_rankings (JSON),             -- [{sub_skill, roi, impact, improvability,
                                   --   weight, time_cost, est_points, rank}]
  reasoning (JSON),                -- {why_first[], why_not[]} — Transparent Reasoning
  focus_skills (JSON),             -- 1-3 sub_skill được chọn
  created_at, updated_at

-- Session hàng ngày (30 bản ghi planned khi create, update khi thực hiện)
sprint_session:
  id, sprint_plan_id, day_number, session_date,
  session_type,                    -- drill | checkpoint | mock | buffer
  focus_sub_skill,
  planned_minutes, planned_items (JSON),
  actual_minutes, actual_items (JSON),
  accuracy_rate, warmup_items_count,
  status,                          -- completed | partial | skipped | pending
  created_at, completed_at

-- Readiness tracking (1 bản ghi/ngày có activity)
sprint_progress:
  id, sprint_plan_id, date,
  readiness_score,                 -- 0-100
  readiness_delta,
  predicted_score, predicted_score_delta,
  prediction_confidence,
  streak_days, completion_rate,
  skill_readiness (JSON),          -- {sub_skill: {score, delta}}
  created_at

-- SRS warm-up queue (cơ bản, không phải 5-touch)
sprint_srs_item:
  id, user_id, question_id, sub_skill,
  wrong_count, last_seen_at, next_review_at,
  interval_days,                   -- 1, 3, 7 (3 mức, không phải 5-touch)
  status,                          -- pending | retired
  created_at
```

**Đã bỏ so với PRD v1**: `sprint_error_log` (Error Autopsy 4 loại = v2), `target_tier` column (không có tier), `competency_map` column (không có 4 zone), `phase` column trên session (không có giai đoạn sư phạm).

### 8.4 Thay đổi trên hạ tầng hiện có

| Component | Thay đổi cần thiết | Effort |
|---|---|---|
| Question bank | **Thêm 2 field**: `sub_skill` (enum), `exam_frequency` (%) cho toàn bộ items N2 | **Cao — blocker** |
| `adaptive-testing/survey` | Thêm mode `deep_dive` (per-skill, bỏ sàng lọc) | Thấp |
| Ensemble prediction | Thêm trigger từ Sprint events (diagnostic, checkpoint, mock) | Thấp |
| `PracticeWrongDB` | Thêm scheduling layer → `sprint_srs_item` | Thấp |
| Push Notification | 6 template mới (§6.3) + timezone + cap logic | Thấp |
| Hồ sơ HT UI (Tab 5) | Sprint widget + prediction delta display | Trung bình |
| Home (Tab 1) | Banner slot logic: promo → Sprint entry → Daily Brief theo state | Trung bình |
| Payment | Sprint Pass SKU one-time + entitlement check | Thấp |

### 8.5 Event Tracking Spec

Đo được 4 mắt là điều kiện để đánh giá v1. Phụ thuộc WS0 (iOS Analytics fix) — xem R5.

| Event | Mắt | Props chính |
|---|---|---|
| `sprint_entry_viewed` | Cross | `entry_point` (E1–E4), `days_remaining` |
| `sprint_entry_clicked` | Cross | `entry_point`, `days_remaining` |
| `diagnostic_started` | 1 | `mode` (full/deep_dive), `has_prior_placement` |
| `diagnostic_completed` | 1 | `duration_s`, `items_count`, `predicted_score`, `gap` |
| `diagnostic_abandoned` | 1 | `items_answered`, `duration_s` |
| `gap_reveal_viewed` | 1 | `gap`, `top_gaps_count`, `is_above_threshold` |
| `paywall_viewed` | 2 | `gap`, `days_remaining`, `price_variant` |
| `sprint_purchased` | 2 | `price`, `currency`, `market`, `days_remaining` |
| `prescription_viewed` | 2 | `focus_skills_count`, `top_roi` |
| `reasoning_expanded` | 2 | `card` (why_first / why_not) |
| `daily_brief_viewed` | 3 | `day_number`, `streak`, `readiness` |
| `session_started` | 3 | `day_number`, `focus_sub_skill`, `planned_minutes` |
| `session_completed` | 3 | `day_number`, `accuracy`, `actual_minutes`, `status` |
| `session_abandoned` | 3 | `day_number`, `block` (warmup/drill/reflection), `progress_pct` |
| `replan_triggered` | 3 | `trigger` (compress/accelerate/late_entry), `skills_before`, `skills_after` |
| `readiness_updated` | 4 | `before`, `after`, `delta`, `day_number` |
| `readiness_deeplink_clicked` | 4 | `destination` (ho_so_ht) |
| `sprint_completed` | 4 | `active_days`, `readiness_day1`, `readiness_final` |
| `sprint_abandoned` | 4 | `last_active_day`, `readiness_at_abandon` |

---

## 9. Metrics & Success Criteria

### 9.1 North Star

> **Readiness Lift**: Readiness Score trung bình Day 28 − Day 1 cho Sprint users.
> **Target: ≥ +20 percentage points.**

Đổi từ "Sprint Pass Rate Lift" (PRD v1) vì pass rate chỉ đo được sau kỳ thi T12 (≥3 tháng sau launch) — quá chậm để lái sản phẩm. Readiness Lift đo được liên tục. Pass Rate Lift trở thành **validation metric** sau kỳ 1, và là cơ sở mở Pass Guarantee ở v2.

### 9.2 Funnel 4 mắt

| Mắt | Stage | Metric | Target |
|---|---|---|---|
| — | Awareness | Entry viewed → Diagnostic start | 30% |
| **1** | Diagnostic | Start → Complete (≤15') | 80% |
| **1→2** | Conversion | Gap Reveal viewed → Sprint Pass | **8–15%** |
| **2** | Activation | Purchased → Prescription viewed → Plan created | 95% |
| **3** | Engagement | Active days / 30 | **≥ 73% (22/30)** |
| **4** | Value | Readiness Day 28 − Day 1 | **≥ +20pp** |
| — | Retention | Post-exam return (next level / next cycle) | ≥ 25% |

Conversion target 8–15% (PRD v1 đặt 10–15%) — hạ sàn xuống 8% vì paywall v1 mỏng hơn (không có Guarantee tier, không có Exam Tactics làm giá trị cảm nhận).

### 9.3 Score Prediction Activation (KR-G)

| Metric | Baseline | Target |
|---|---|---|
| **Hồ sơ HT served rate** (KR-G) | 1,7% | **≥15% (Q3) → ≥30% (Q4)** |
| Prediction update frequency | ~1 test/user/tháng | ≥4 tests/user/Sprint |
| Confidence Level "Cao" | <5% | ≥30% Sprint users |
| Hồ sơ HT return visits | ~1/user/tháng | ≥8/user/Sprint |

### 9.4 Product Health

| Metric | Baseline app | Sprint cohort target |
|---|---|---|
| D30 Retention | 1,84% | **≥ 25%** |
| TOS | 11,6 phút | ≥ 20 phút |
| DAU/MAU | ~6,4% | ≥ 50% |

### 9.5 Business

| Metric | Conservative | Moderate | Optimistic |
|---|---|---|---|
| MAU JLPT trong cửa sổ Sprint | 15.000 | 15.000 | 15.000 |
| Diagnostic completion (free) | 40% = 6.000 | 50% = 7.500 | 60% = 9.000 |
| Sprint Pass conversion | 8% = 480 | 12% = 900 | 18% = 1.620 |
| Average ticket | $18 | $20 | $22 |
| **Net / cycle** | **$8.640** | **$18.000** | **$35.640** |
| **Annual (2 kỳ × 2 tháng)** | **$34.560** | **$72.000** | **$142.560** |

Thấp hơn PRD v1 ($45K–238K) vì bỏ Guarantee tier ($30–50) — tier đó mới là thứ nâng average ticket. **v1 mục tiêu chính = validate 4 mắt + thu data calibration**, không maximize revenue.

---

## 10. Rủi ro & Giảm thiểu

| # | Rủi ro | Impact | Xác suất | Giảm thiểu |
|---|---|---|---|---|
| **R1** | **ROI Score không chính xác** — improvability rule-based sai → prescription sai → user mất tin. Đây là rủi ro lớn nhất vì Mắt 2 là trái tim | Cao | Trung bình | Bảng improvability (§5.1) phải qua Content review trước code. Disclaimer "ước tính, không cam kết" (M2-5). Log actual accuracy delta per sub-skill → sau kỳ 1, nếu ROI#1 thực tế không tăng nhiều nhất → adjust weights. Xem D7 |
| **R2** | **Question bank tagging chậm** → Mắt 2 không có data → block toàn bộ | Cao | Trung bình | Tag **N2 only** cho v1 (40% users). Fail closed: level chưa tag → không hiện Sprint entry (M2-7). Bắt đầu tag từ tuần 1 Phase 0, song song với dev |
| **R3** | **Daily Brief completion drop sau tuần 1** → Mắt 3 không chạy → cả vòng hở | Cao | Trung bình | Accountability push + re-plan compress. Session ngắn (15' floor). Event `session_abandoned` có prop `block` → biết chính xác drop ở đâu để fix |
| **R4** | **Dev resource conflict** với WS1/WS2 H2 → ship trễ, miss kỳ T12 | Cao | Cao | Sprint tận dụng ~70% hạ tầng hiện có. Đề xuất Sprint = implementation vehicle cho WS1 (D1). Effort đã cắt từ 10–14 tuần xuống 8–10 tuần |
| **R5** | **WS0 Foundation trễ** (iOS Analytics disabled — 52,3% revenue invisible) → không đo được Sprint | Cao | Trung bình | WS0 phải xong T7–T8 (đã trong plan H2). Sprint ship T10 = buffer 2–3 tháng. Nếu WS0 trễ quá T9 → escalate, cân nhắc lùi Sprint sang kỳ T7/2027 |
| **R6** | **Readiness formula weight sai** → số nhảy vô lý, user mất tin ở Mắt 4 | Trung bình | Trung bình | AC M4-3 (không giảm do thời gian trôi). Smoothing 3 ngày. Review weight sau 2 tuần data thật |
| **R7** | **Sprint cannibalize subscription** | Trung bình | Thấp | Sprint = one-time add-on mùa thi; sub = quanh năm. Monitor Sprint buyer churn sub theo cohort |
| **R8** | **Paywall v1 quá mỏng** (không Guarantee/Tactics) → conversion dưới 8% | Trung bình | Trung bình | Transparent Reasoning là giá trị cảm nhận chính — phải làm thật tốt (M2-3, M2-4). Nếu conversion <8% sau 2 tuần → A/B pricing (D2) trước khi thêm feature |

---

## 11. Alignment Check

### 11.1 vs Strategy

| Chỉ đạo chiến lược | v1.0 phản hồi | ✅ |
|---|---|---|
| Trục 0 Retention là prerequisite | Mắt 3 = prototype Daily Mission + Streak. Sprint cohort D30 ≥25% vs 1,84% app | ✅ |
| JLPT = Cash Cow → protect margin | Sprint Pass = add-on $34K–142K/năm, one-time, đúng mùa T10–T11 | ✅ |
| Confidence Layer = white space | 4 mắt = Confidence Layer MVP. Không app nào chạy đủ 4 mắt trong 1 vòng kín | ✅ |
| Học+Luyện JLPT chờ HSK Gate 1a | Sprint = exam prep, KHÔNG phải Học+Luyện. Nhưng data Sprint = input tốt cho spec sau | ✅ |
| NSM DAU/MAU ≥ 10% | Sprint cohort DAU/MAU ≥ 50% | ✅ |

### 11.2 vs H2 Roadmap

| Workstream | Sprint v1.0 đóng góp |
|---|---|
| **WS0 Foundation** | Sprint PHẢI chờ WS0 (analytics, event spec). Sprint event spec §8.5 build trên WS0 event taxonomy |
| **WS1 Retention** | Mắt 3 = implementation vehicle cho Daily Mission + Streak + SRS cơ bản. Không duplicate — Sprint là nơi retention mechanic sống trong mùa thi, tách standalone sau nếu validate |
| **WS2 Cash Cow** | Sprint Pass = revenue stream mới đúng mùa T10–T11 |
| **WS3 Hồ sơ HT fix funnel** | Sprint = activation vehicle cho Hồ sơ HT. **Sprint giải quyết KR-G** (1,7% → ≥15%) |

### 11.3 vs KRs H2

| KR | v1.0 contribution |
|---|---|
| KR-A: D30 ≥ 3% | Sprint cohort D30 ≥ 25% → kéo average lên |
| KR-B: D1 ≥ 25% | Mắt 3 Daily Brief = lý do quay lại từ Day 1 |
| KR-D: TOS ≥ 16 phút | Sprint session 15–120 phút |
| KR-E: CR ≥ 2,3% | Sprint Pass = funnel conversion mới (8–15%) |
| KR-G: Hồ sơ HT ≥ 30% | Mắt 1 + Mắt 4 buộc dùng Score Prediction |

---

## 12. Phân kỳ phát triển

### Phase 0 — Foundation (3–4 tuần)

**Prerequisite**: WS0 Foundation (iOS Analytics, event spec) xong trước hoặc song song.

| Task | Effort | Owner | Blocker cho |
|---|---|---|---|
| Question bank tagging (`sub_skill` + `exam_frequency`) — **N2 first** | 2w | Content + PM | Mắt 2 |
| Bảng improvability review + chốt (§5.1) | 0.5w | Content + PM | Mắt 2 |
| ROI Score algorithm v1 (rule-based) | 1w | Backend | Mắt 2 |
| Sprint DB schema + core APIs (§8.2, §8.3) | 1w | Backend | Mắt 2, 3, 4 |
| Rapid Diagnostic extension (mode `deep_dive`) | 1w | Backend | Mắt 1 |

### Phase 1 — Ship v1.0 (5–6 tuần)

| Task | Effort | Owner | Mắt |
|---|---|---|---|
| Diagnostic flow + Gap Reveal UI | 1w | FE | 1 |
| Prescription UI (ROI ranking + Reasoning + 70-20-10) | 1w | FE | 2 |
| Sprint Plan Generator (ROI → 30-day schedule) | 2w | Backend | 2 |
| Sprint Paywall + payment integration | 1w | FE + Backend | 2 |
| Daily Brief card + Session Player (3 block) | 2w | FE + Backend | 3 |
| SRS warm-up scheduling (`sprint_srs_item`) | 1w | Backend | 3 |
| Accountability push (6 template + timezone + cap) | 1w | Backend | 3 |
| Re-planning logic (3 trigger) | 1w | Backend | 3 |
| Readiness Score engine + update triggers | 1w | Backend | 4 |
| Readiness UI + Hồ sơ HT Sprint widget | 1w | FE | 4 |
| Entry points E1–E4 + FOMO F1–F3 | 1w | FE | Cross |
| Event tracking (§8.5) | 1w | PM + Backend | Cross |

**Tổng Phase 0 + 1: 8–10 tuần** (có parallelization). Ship target **T10/2026**, buffer 2 tuần QA → kịp cửa sổ Sprint kỳ T12 (bắt đầu ~6/11).

### Sau v1.0 — xem concept §8

| Version | Nội dung chính | Điều kiện mở |
|---|---|---|
| **v2** | Pass Guarantee, 3 giai đoạn sư phạm, "Học 1 ôn 5" 5-touch, Error Autopsy, Exam Tactics, Exam Trend Prediction, Virtual Exam Mode, AI Chat | v1 đạt Readiness Lift ≥+20pp và active days ≥22/30. Pass Guarantee thêm điều kiện: prediction accuracy ≥85% sau calibration kỳ T12 |
| **v3** | Anxiety Thermometer, Sprint Buddy, 3 Target Tiers, AI kèm 6-in-1 đầy đủ | Sau v2 |
| **v4** | Cross-cert Sprint (TOPIK/HSK), Prep Sprint 60 ngày, L1-specific tuning, partnership offline | Sau v3 |

---

## 13. Quyết định cần BO/CTO

| # | Quyết định | Context | Deadline |
|---|---|---|---|
| **D1** | **Sprint = implementation vehicle cho WS1?** Yes → Daily Mission/Streak/SRS build inside Mắt 3 trước, tách standalone sau. No → build song song, risk duplicate | Mắt 3 chứa đúng các component WS1 cần. Build riêng = double effort | **T9 tuần 2** |
| **D2** | **Sprint pricing** — $15–25 fixed hay A/B test range theo market? | KR WTP $10–15, VN thấp hơn. R8 phụ thuộc quyết định này | **T9 tuần 3** |
| **D3** | **Dev resource allocation** — bao nhiêu % dev cho Sprint vs WS2/WS3 khác? | Sprint cần 8–10 tuần. Overlap WS1/WS2 | **T9 tuần 1** |
| **D4** | **Tagging scope** — N2 only cho v1, hay N3 luôn? | N2 = 40% users, tag 2 tuần. Thêm N3 = +2 tuần → đẩy ship sang T11, **miss cửa sổ T12** | **T9 tuần 2** |
| **D5** | **Platform** — App-only v1, hay có Web? | Web ARPU cao nhất (710K) nhưng D1 chỉ 3,9%. App-first hợp lý hơn cho engine giữ chân | **T9 tuần 3** |
| **D6** | **Target score = pass threshold hay threshold + margin?** | Concept dùng pass threshold (N2 = 90). Nhưng user đã ở 92 thì gap = -2, plan gần như trống. Đề xuất: `target = max(threshold × 1.15, threshold + 15)` để luôn có margin đáng học | **T9 tuần 2** |
| **D7** | **Ai own calibration ROI/Readiness sau kỳ T12?** | R1 + R6 đều cần một owner phân tích actual vs predicted sau kỳ thi. Không có owner = v2 không mở được Guarantee | **T10 tuần 1** |

---

## Phụ lục

### A. Tài liệu tham chiếu

- [[2026-09-ai-tutor-final-sprint-30-45-concept]] — Concept v3.0 (4 mắt + benchmark Riki + tầm nhìn dài hạn)
- [[2026-09-jlpt-jtbd-timing-package-opportunities]] — JTBD × Timing analysis (Gói 3: Final Sprint)
- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể
- [[2026-H2-JLPT-product-roadmap]] — Roadmap H2 (WS0–WS3, KR-A→KR-G)
- [[jlpt-overview]] — Product overview snapshot
- [[jlpt-irt-knowledge]] — IRT 3PL & Score Prediction technical doc
- [[learning-cycle-analysis-v2-converted]] — 4-Layer Benchmark, JTBD, Journey Map
- [[2026-04-10-jlpt-app-ux-review]] — UX Review (47 findings)

### B. Glossary

| Thuật ngữ | Giải thích |
|---|---|
| **4 Mắt** | Bốn mắt xích của v1.0: Gap Reveal → Prescription → Daily Brief → Readiness Update |
| **Mắt 1 — Gap Reveal** | Diagnostic 15' → chỉ ra khoảng cách bằng số cụ thể. Miễn phí, là hook |
| **Mắt 2 — Prescription** | Xếp hạng ROI + 3 việc cần làm + lý do minh bạch. Trả tiền, là trái tim |
| **Mắt 3 — Daily Brief** | "Hôm nay học gì", tap là chạy, zero decision cost. Engine giữ chân (Trục 0) |
| **Mắt 4 — Readiness Update** | "52% → 66% ↑". Bằng chứng tiền bỏ ra đang sinh kết quả |
| **Score Prediction** | Điểm dự đoán 0–180 từ Ensemble model, chỉ update khi hoàn thành test |
| **Readiness Score** | % sẵn sàng 0–100, update sau mỗi session (khác Score Prediction — xem §3.4) |
| **ROI Score** | `(Impact × Improvability × Weight) ÷ Time Cost` — chỉ số "đáng đầu tư" của sub-skill |
| **Improvability** | Khả năng cải thiện sub-skill trong 30 ngày (0–1). v1 rule-based, v2 calibrated |
| **Transparent Reasoning** | Giải thích "tại sao học cái này trước" + "tại sao KHÔNG học cái kia" |
| **Strike / Buffer Zone** | Strike = top 3 ROI (70% thời gian). Buffer = skill gần ngưỡng đỗ (20%) |
| **FOMO Loop** | Vòng: Trigger → Score Prediction → 4 Mắt → Update → Trigger |
| **Served rate** | % users thực sự nhận được prediction (KR-G: 1,7% → ≥30%) |
| **Confidence Level** | Độ tin cậy prediction theo số test: 1–3 "Đang cải thiện", 4–8 "Trung bình", 9+ "Cao" |
