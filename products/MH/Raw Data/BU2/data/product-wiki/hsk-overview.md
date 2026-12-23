---
date: 2026-04-08
owner: Product Lead (Chris)
purpose: Tóm lược feature map Migii HSK — snapshot 2026-04-08
sources:
  - eUp Docs Space MH (Migii HSK)
  - eUp Docs "1. Thông tin sản phẩm" (52363290)
  - eUp Docs "251225_HSK 3.0" (85034942)
  - eUp Docs "Feature Quý II.2026" (99812658)
  - operations/quarterly/2026-Q2-HSK-plan.md
  - data/operational/product/2026-Q1-HSK-lions-converted.md
  - data/operational/product/2026-04-07-hsk-feature-engagement-by-level.md
  - data/operational/research/chinese/competitors/241021_bom_migii-hsk_competitors-research-converted.md
audience: Team Migii HSK (Product, BA, DevLead, Content, UIUX, MKT)
---

# Migii HSK — Feature Summary (snapshot 2026-04-08)

## 1. Executive Summary

- **Vị thế BCG**: **QUESTION MARK** — Depth Pilot. Thị trường +36,4% YoY nhưng Migii 0% growth → đang mất market share.
- **Định vị 2026**: *"Depth Pilot — Pilot mô hình Học+Luyện trên HSK (Q2-Q3/2026), đánh giá tại Gate 1 (Q4/2026) để quyết định scale hoặc kill"*.
- **Chiến lược Q2**: Chuyển từ "Marketing-only" → **Depth Pilot** (Strategy v2.2, BO duyệt 08/04/2026).
- **Total features active/planned 2026**: ~30 features trải 8 nhóm.
- **Q1 highlight**: DT trung bình 210M/tháng (miss target -20%), CR 1,21%, D30 1,41% 🔴, TOS 8,65 phút 🔴. Doanh thu T1 chỉ đạt 59% mục tiêu.
- **Đánh giá cạnh tranh**: Migii HSK đứng #5 niche share (3,6%), margin [BO-only]. Thiếu HSKK test (đã bổ sung Q1), thiếu gamification so với đối thủ (Learn Chinese-HSK, Chinesimple).
- **Gate 1 criteria (Q4/2026)**: D30 ≥ 2,5% + Margin [BO-only] → pass thì scale, fail thì kill.

---

## 2. Feature Map — 8 nhóm

*Nguồn: eUp Docs MH + LIONS Q1 + Q2 Plan + Competitor Research.*

### 2.1 Core Learning & Content (8 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Từ vựng HSK 1-6 (theo chuẩn HSK 3.0) | Active | Content | TOS | eUp Docs 52363290 |
| Ngữ pháp HSK 1-6 | Active | Content | Adoption | eUp Docs 52363290 |
| Hán tự (50 bộ thủ + bài tập viết/ghép câu, level 1-2) | Active | Content | 8,6K users/30 ngày | eUp Docs / GA4 |
| Lý thuyết từ vựng + ngữ pháp HSK 3.0 | Done T3 | Content | TOS | LIONS Q1 T3 |
| Lộ trình cá nhân hóa (30/60/90/180 ngày) | Active | PO | 14,3K users, 22,8% completion | eUp Docs / GA4 |
| Từ điển Trung-Việt (tra từ chi tiết) | Active | Content | Usage | eUp Docs 52363290 |
| **Tự tạo flashcard** | In Progress Q2 | PO | D7 Retention | LIONS Q1 T2 |
| **Lý thuyết format HSK 3.0 (bổ sung)** | Done T3 | Content | TOS +1 phút | LIONS Q1 T3 |

### 2.2 Assessment & Testing (9 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Thi thử HSK 1-6 (400+ đề, format 2.0) | Active | BA | 53,7% completion HSK1, 65,8% HSK2 | eUp Docs / GA4 |
| **Thi thử HSK 3.0** (tab riêng trong Thi thử) | In Progress — Phase 2 | BA | Adoption | eUp Docs 85034942 |
| Thi thử theo kỹ năng (Skill Test) | Active | BA | ~116 users/30 ngày 🔴 | GA4 |
| Thi thử nâng cao (Advance Test) | Planned | BA | Chưa deploy 🔴 | GA4 |
| **Đấu trường HSK 3.0** (format mới, 3 phase rollout) | Done Phase 1 (HSK 3-4) / In Progress (5-6, 1-2) | BA | CR từ ARENA60: 2,01% (target 3%) 🔴 | eUp Docs 85034942 / LIONS Q1 |
| Thi thử Online (hàng tháng, có quà) | Active | PO | 16,7K users, 6,3% completion 🔴 | GA4 |
| In đề thi PDF + QR code | Active | BA | Usage | eUp Docs 52363290 |
| Phòng thi ảo (giấy chứng nhận) | Active | BA | Completion | eUp Docs 52363290 |
| Kiểm tra trình độ đầu vào | Active | PO | Onboarding CR | eUp Docs 52363290 |

### 2.3 HSK 3.0 Migration (đặc biệt)

*Nguồn: eUp Docs 85034942 — Đặc tả chi tiết migration HSK 2.0 → 3.0*

| Level | Nghe | Đọc | Viết | Dạng mới hoàn toàn |
|---|---|---|---|---|
| **HSK3** | V3_310001-3 (30 câu) | V3_320001-3 (30 câu) | V3_330001-2 (10 câu) | Nghe đoạn văn ngắn |
| **HSK4** | V3_410001-2 (32 câu) | V3_420001-3 (32 câu) | V3_430001-2 (6 câu) | Điền vào chỗ trống đoạn văn, Viết đoạn văn >80 chữ |
| **HSK5** | V3_510001-2 (35 câu) | V3_520001-3 (35 câu) | V3_530001-2 (2 bài) | Sắp xếp đoạn văn, Viết đoạn văn >100/200 chữ |
| **HSK6** | V3_610001-3 (40 câu) | V3_620001-3 (40 câu) | V3_630001-2 (2 bài) | Điền từ vào chỗ trống (văn dài), Viết >150/300 chữ |

**Rollout plan**: Phase 1 (HSK 3-4 ✅) → Phase 2 (HSK 5-6) → Phase 3 (HSK 1-2). Đấu trường rollout trước, sau đó Thi thử, cuối cùng Luyện tập.

### 2.4 AI Features (4 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **AI chấm viết HSK 5-6** (miA — đánh giá ngữ pháp, từ vựng, mạch lạc, gợi ý nâng cấp) | Active | DevLead | Gói miA DT | eUp Docs 52363290 |
| **AI HSKK** (chấm nói 3 cấp độ: sơ/trung/cao) | Done Q1 T2 | Content/DevLead | DT gói miA +10tr/tháng | LIONS Q1 |
| **Điều hướng màn kết quả + AI nhận xét** | In Progress | PO | DT gói miA +10tr | LIONS Q1 |
| AI gen câu chuyện từ từ vựng + ngữ pháp | **Huỷ bỏ** | PO | — | LIONS Q1 T2 |

### 2.5 UI/UX & Navigation (3 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **Format lại bố cục HSK 3.0** (xếp lại khung chương trình) | In Progress | Content/UIUX | Adoption | LIONS Q1 T1 |
| UI dạng mới: Sắp xếp đoạn văn (HSK5) | Done | UIUX | Completion | eUp Docs 85034942 |
| UI dạng mới: Điền vào chỗ trống (HSK6) | Done | UIUX | Completion | eUp Docs 85034942 |

### 2.6 Monetization & Pricing (3 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Gói Premium (Lifetime / 1y / 6m / 3m) | Active | PO | CR 1,21% | — |
| Gói AI miA (chấm viết + HSKK) | Active | PO | DT gói miA | LIONS Q1 |
| **Premium pricing test** (2-3 tiers, đo CR × ARPPU) | Planned T4 | PO HSK | Data CR × ARPPU từ ≥2 tiers | Q2 Plan H-05 |

**ARPU gap**: Migii HSK ARPU = 1/24 so với top competitor → cơ hội premium pricing lớn.

### 2.7 Engagement & Community (3 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **Đấu trường HSK** (thi đấu online, concept "Minh Kinh Bác Học") | Active | BA/PO | Engagement, CR | LIONS Q1 / Q2 Plan H-02 |
| HSKK (3 cấp độ: sơ/trung/cao + đề thi thử) | Active | Content | 2,9K users, 2,9% completion 🔴 | GA4 |
| **Hợp tác Yangdexin** (Đấu trường HSK theo concept mới) | Planned T4 | — | Tăng engagement | Q2 Plan H-02 |

### 2.8 Business, B2B & Partnerships (3 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **Hệ thống LMS** (quản lý học sinh + giao bài tập cho đối tác B2B) | Planned T4 | PM | Module hoàn thành | Q2 Plan H-01 |
| B2B: Trường Trung cấp nghề Hà Tĩnh | In Progress | PM | Pilot B2B | Q2 Plan H-01 |
| Affiliate (KOC + livestream) | Active | MKT | DT AFF impact lớn | LIONS Q1 |

---

## 3. Roadmap Timeline — Depth Pilot (Q2-Q3/2026)

### Now — T4/2026
1. **H-03**: Personas Research (n≥10 users, 3-5 personas validated) — **Deadline 25/04** 🔴
2. **H-04**: Competitive audit HSK Depth (SuperChinese, HelloChinese, DuChinese) — **Deadline 30/04** 🔴
3. **H-05**: Premium pricing test (2-3 tiers) — CR
4. **H-01**: Xây dựng LMS (B2B Hà Tĩnh) — Ops
5. **H-02**: Hợp tác Yangdexin — Đấu trường HSK — Engagement
6. HSK 3.0 migration Phase 2 (HSK 5-6) — Content
7. Giải thích chi tiết H1, H2 (QC ≥80% không lỗi) — Content

### Next — T5/2026
1. **H-06**: Học+Luyện MVP PRD (Learning Path HSK1-4 + Practice Lab AI feedback) — **Deadline 25/05**
2. **H-07**: Content audit + gap analysis — **Deadline 31/05**
3. **H-08**: UX Research Học+Luyện (prototype test 5-8 users) — Deadline 15/06

### Later — T6-T12/2026
- **T6**: H-09 Dev kickoff Học+Luyện sprint 1 (HSK1-2) — **Gate 0 deadline 30/06**
- **T6**: H-10 Content production HSK1 (100%) + HSK2 (≥50%)
- **T6**: H-11 Pricing model design (subscription vs one-time vs tiered)
- **T7**: Internal alpha Học+Luyện
- **Q3**: Beta + iteration
- **Q4**: Gate 1 evaluation — D30 ≥ 2,5%, Margin [BO-only]

### Critical Path
```
T4: Personas (H-03) ──→ Competitive Audit (H-04) ──→ Pricing Test (H-05)
                                                           │
T5:                     PRD (H-06) ──→ Content Audit (H-07) ──→ UX Research (H-08)
                                                                      │
T6:                                             Dev Kickoff (H-09) ──→ Content Production (H-10)
```

**Rủi ro**: Chuỗi 7 tasks nối tiếp (H-03 → H-09). Bất kỳ delay nào ở T4-T5 đều đe dọa Gate 0.

### Parking Lot
- **Rollout Học+Luyện sang TOPIK/JLPT** — chờ Gate 1a Q1/2027 (HSK phải pass trước)
- **AI Chatbot HSK** — chờ HSK validated
- **Gamification** (Leaderboard, Badge, Streak) — chờ Retention Bundle từ Trục 0
- **Community Hub** — chờ sau TOPIK triển khai trước
- **HSK 3.0 Phase 3** (HSK 1-2 migration) — chờ Phase 2 hoàn thành

---

## 4. Monetization & Premium Model

| Tầng | Nội dung | Ghi chú |
|---|---|---|
| Free | Core luyện tập cơ bản, giới hạn đề | Funnel |
| **Premium** (Lifetime / 1y / 6m / 3m) | Full luyện thi + unlock nội dung | CR 1,21% — cần pricing test Q2 |
| **AI miA** | AI chấm viết HSK 5-6 + AI HSKK | Gói riêng, target +10tr/tháng |
| **Học+Luyện** (Q3-Q4/2026) | Learning Path + Practice Lab | Pricing model chưa xác định (test T4, design T6) |

**ARPU gap insight**: Migii HSK ARPU ≈ 670K VND vs top competitor ≈ 16M VND → room tăng giá rất lớn nếu product-market fit đạt.

---

## 5. Metrics Snapshot Q1/2026

| Chỉ số | Target | T1 Actual | T2 Actual | T3 Actual | Q1 TB | vs Target | 🚦 |
|---|---|---|---|---|---|---|---|
| Doanh thu | ~286M/tháng | **166M** | **219M** | **245M** | **210M** | **73%** | 🔴 |
| Total User | ~30K | 24,180 | 21,681 | 34,285 | 26,715 | — | 🟡 |
| CR | 1,3-1,6% | 1,05% | **1,46%** | 1,11% | **1,21%** | ~85% | 🟡 |
| ARPU | 669K | 653K | 692K | 669K | **671K** | 100% | 🟢 |
| LTV/CAC | 3,5-5 | 2,23 | 4,35 | 4,11 | **3,56** | ~80% | 🟡 |
| D1 Retention | 25% | 15,80% | 17% | 17,79% | **16,86%** | 67% | 🔴 |
| D7 Retention | 7% | 3,74% | 3,89% | 4,27% | **3,97%** | 57% | 🔴 |
| D30 Retention | 3% | 1,50% | 1,19% | 1,54% | **1,41%** | 47% | 🔴 |
| TOS (phút) | 15 | 8,38 | 8,15 | 9,41 | **8,65** | 58% | 🔴 |
| P/L | Break-even | — | — | — | **[BO-only]** | — | 🔴 |

**Target Q2/2026**: DT ≥220M, CR ≥1,3%, D1 20%, D30 2,0%, TOS 12 phút, P/L target: [BO-only].

---

## 6. Feature Engagement (GA4 — 30 ngày gần nhất)

### 6.1 Tỷ lệ vào tính năng theo Level (% so với home users)

| Level (Home Users) | Listening | Reading | Writing | Trial Exam Full | HSKK |
|---|---|---|---|---|---|
| **HSK1** (30.569) | **47,1%** | 34,9% | — | 28,7% | — |
| **HSK2** (4.953) | 31,6% | 29,3% | 23,1%* | **48,8%** | — |
| **HSK3** (5.909) | 31,3% | 31,3% | 23,9% | 41,3% | — |
| **HSK4** (4.684) | 30,1% | 29,7% | 24,3% | 34,9% | — |
| **HSK5** (2.507) | 29,3% | 32,8% | 21,5% | 24,3% | — |
| **HSK6** (948) | 25,9% | 28,5% | 15,8% | 43,0% | — |

*HSK2 Writing: chỉ view, không submit được*

### 6.2 Tỷ lệ hoàn thành theo Level

| Level | Listening | Reading | Writing | Trial Exam Full |
|---|---|---|---|---|
| **HSK1** | 37,5% | 42,2% | — | **53,7%** |
| **HSK2** | **57,1%** | **54,3%** | — | **65,8%** |
| **HSK3** | 53,1% | 31,8% | 9,0% 🔴 | 48,7% |
| **HSK4** | 43,8% | 36,9% | 12,5% 🔴 | 45,0% |
| **HSK5** | **54,6%** | 30,6% | **24,0%** | 42,5% |
| **HSK6** | 36,6% | 23,3% 🔴 | 0,7% 🔴 | 23,8% 🔴 |

### 6.3 Tính năng không breakdown theo Level

| Tính năng | Users | Completion | Tỷ lệ |
|---|---|---|---|
| **Online Trial Exam** | 16.694 | 1.047 | 6,3% 🔴 |
| **Roadmap** | 14.323 | 3.267 | 22,8% |
| **Theory Vocab** | 7.546 | 2.180 | 28,9% |
| **Theory Hán tự** | 8.581 | — | — |
| **Theory Grammar** | 4.988 | — | — |
| **HSKK** | 2.948 | 86 | 2,9% 🔴 |

---

## 7. Competitive Landscape

*Nguồn: 241021_BOM_Migii HSK_Competitors Research (14 sheets, 1.232 dòng)*

| Feature | Migii HSK | SK Study & Exam (SuperTest) | Learn Chinese-HSK | Chinesimple | HSK Test Online |
|---|---|---|---|---|---|
| HSK Test | ✔ HSK1-6, đề dự đoán | ✔ HSK + Simulation + Authorized | ✔ HSK1-6 | ✔ Easy→Difficult | ✔ Real past tests |
| HSKK Test | ✔ (mới thêm Q1/2026) | ✔ | ✘ | ✘ | ✘ |
| Answer Explanation | ✔ Detail | ✔ Detail | ✔ Detail | ✔ Detail | ✘ Answer only |
| Dictionary | ✔ | ✔ | ✘ | ✘ | ✘ |
| Learn HSK | ✔ Vocab, Grammar | ✔ Vocab, Grammar | ✔ Vocab, Grammar | ✘ | ✘ |
| Skill Practice | ✔ Vocab, Listen, Read, Write | ✔ Listen, Read, Write | ✔ Vocab, Listen, Read | ✔ Vocab, Sentences, Stories | ✔ Listen, Read |
| Study Roadmap | ✔ Goal + Time based | ✔ Goal based | ✔ Goal based | ✘ | ✘ |
| Gamification | ✘ **Gap** | ✘ | ✔ Pinyin, Poetry, Idioms | ✔ All practical skills | ✘ |
| Entry Test | ✔ | ✔ | ✔ | ✘ | ✘ |

**Đối thủ Depth cần audit Q2** (chưa có trong bảng trên — khác segment):
- **SuperChinese**: Learning + AI conversation + Gamification
- **HelloChinese**: Full learning path HSK1→HSK6, gamification
- **DuChinese**: Reading-focused learning

---

## 8. Vấn đề cần giải quyết

| Vấn đề | Mức | Giải pháp đang triển khai |
|---|---|---|
| **P/L lỗ [BO-only]** | 🔴 | Cắt chi phí product + pricing test Q2 |
| **D30 1,41% vs target 3%** | 🔴 | Retention Bundle (Trục 0) + Depth Pilot Học+Luyện |
| **D1 16,86% vs target 25%** | 🔴 | Onboarding Fix (Trục 0) |
| **Doanh thu miss target -20% Q1** | 🔴 | Pricing test + AFF scale |
| **Writing completion cực thấp** (9-24%) | 🔴 | Cần review UX Writing, giảm friction |
| **HSK6 dropout nghiêm trọng** (completion <25% mọi feature) | 🔴 | Nội dung quá khó hoặc ít đa dạng |
| **Online Trial Exam completion 6,3%** | 🔴 | Phần lớn user chỉ vào xem, không tham gia |
| **HSKK completion 2,9%** | 🔴 | Tính năng ít hấp dẫn hoặc khó tiếp cận |
| **HSK1 = 45% users nhưng completion thấp nhất** | 🟡 | Cải thiện onboarding + guide vào Listening/Reading trước |
| **Gamification gap vs đối thủ** | 🟡 | Chờ Retention Bundle (Trục 0) |
| **Personas UNDEFINED** | 🔴 | H-03 Personas Research — **deadline 25/04** |
| **Niche share chỉ 3,6% (#5)** | 🟡 | Depth Pilot → nếu pass Gate 1 thì scale |
| **Trial Exam Skill gần như không ai dùng** (~116 users) | 🟡 | Review entry point + giá trị tính năng |
| **Advance Test chưa deploy** | 🟡 | Chưa có timeline |

---

## 9. Alignment vs Strategy v2.4

| Strategy Direction | Roadmap Status | Alignment |
|---|---|---|
| HSK = Question Mark → Depth Pilot | Q2 Plan: 11 tasks (H-01 → H-11) theo critical path | ✅ Aligned |
| Trục 0 Retention Infrastructure | Retention Bundle (Daily Mission, Streak, Onboarding, SRS) Q2 | ✅ Aligned — prerequisite cho HSK |
| Trục 1 Depth: Pilot Học+Luyện trên HSK | PRD T5, Dev kickoff T6, Alpha T7 | ✅ Aligned |
| Gate 0 (Q2): Profit > 0, Dev started | DT cần ≥220M + cắt chi phí. Dev kickoff 30/06 | ⚠️ P/L [BO-only] → khó break-even T6 |
| Gate 1 (Q4): D30 ≥ 2,5%, Margin [BO-only] | Phụ thuộc Retention Bundle + Học+Luyện impact | ⚠️ Rủi ro cao — D30 hiện 1,41% |
| Personas validated trước khi PRD | H-03 deadline 25/04, H-06 PRD 25/05 | ✅ Aligned nhưng chưa triển khai 🔴 |
| HSK 3.0 migration | Phase 1 done (HSK 3-4), Phase 2-3 in progress | ✅ Aligned |
| LMS B2B (module tái sử dụng) | H-01 Hà Tĩnh — đang triển khai | ✅ Aligned |

---

## 10. Key Insights từ GA4 Data

1. **HSK1 = volume lớn, engagement thấp**: 45% users nhưng completion thấp nhất → newbie cần onboarding tốt hơn
2. **HSK2 = user chất lượng cao nhất**: Completion consistently cao nhất (57-66%) → nhóm trung thành, nghiêm túc
3. **Writing là bottleneck lớn nhất**: 9-24% completion vs 30-65% các tính năng khác → UX cần review
4. **Theory Hán tự > Vocab**: 8,6K vs 7,5K users → nhu cầu học chữ Hán cao, thiếu completion tracking
5. **Trial Exam Full phổ biến nhất** sau Listening → user muốn thi thử, đây là core value
6. **HSK2 thi thử nhiều nhất**: 48,8% entry + 65,8% completion → segment "sắp thi" mạnh nhất
7. **Listening là entry point #1**: Tỷ lệ vào cao nhất ở mọi level (25-47%)

---

## 11. Khuyến nghị

1. **[URGENT] Personas Research không được delay**: H-03 là blocker cho toàn bộ critical path. Delay 1 tuần = delay Gate 0.
2. **Fix Writing UX trước khi Học+Luyện**: Completion 9-24% → cần giảm friction, thêm gợi ý, rút ngắn bài. Nếu không fix, module Luyện (Practice Lab) sẽ gặp vấn đề tương tự.
3. **Focus Học+Luyện vào HSK1-2 trước**: HSK1 chiếm 45% users + HSK2 là segment engaged nhất. Learning Path HSK1-2 sẽ cover >70% user base.
4. **Thêm level param cho events chưa breakdown**: Roadmap, Theory, HSKK, Online Trial Exam → cần tracking sâu hơn để inform Depth decisions.
5. **Review HSKK positioning**: 2,9% completion → hoặc ẩn đi để focus, hoặc redesign entry point. AI HSKK đã launch nhưng chưa rõ impact.
6. **Pricing test T4 phải chạy song song Personas**: Không cần đợi personas xong mới test pricing — data pricing giúp inform PRD.
7. **Đấu trường HSK 3.0 cần rút kinh nghiệm**: Phase 1 CR 2,01% (target 3%) → Phase 2-3 cần adjust logic trước khi rollout.
8. **AFF là revenue driver ngắn hạn**: Q1 doanh thu AFF impact lớn — scale thêm KOC trong khi chờ Depth Pilot.

---

## 12. Tech Stack & Architecture (từ source code review 2026-04-11)

*Nguồn: github.com/eup-repo/migii_hsk_flutter, branch main (migrated từ gitlab.com/eup/migii-hsk-flutter)*

### 12.1 Tổng quan platform

| | Flutter |
|---|---|
| **Framework** | Flutter SDK >=3.2.5 <4.0.0 |
| **App Version** | 2.1.8+3 |
| **Architecture** | Clean Architecture (data/domain/presentation per feature) |
| **State Management** | flutter_bloc ^9.1.0 (Cubit pattern) |
| **DI** | get_it ^8.0.1 |
| **Network** | Dio ^5.7.0 |
| **Local Storage** | Hive ^2.2.3 (KV) + sqflite ^2.4.1 (theory content) |
| **Error Handling** | either_dart ^1.0.0 (Result pattern) |
| **Auth** | Google Sign-In, Apple Sign-In, Email/Password (custom backend) |
| **IAP** | in_app_purchase ^3.2.0 |
| **Audio** | just_audio ^0.9.40 |
| **Speech** | speech_to_text ^7.0.0 (HSKK speaking) |
| **Video** | video_player + chewie |
| **PDF** | flutter_cached_pdfview ^0.4.3 |
| **i18n** | 6 ngôn ngữ: en, vi, ko, ja, fr, ru |
| **Firebase** | Core, Analytics, Crashlytics, Messaging, Performance, Remote Config |
| **Firebase Project** | `migii-hsk` — 3 apps (1 Android + 1 iOS + 1 Web), **KHÔNG có Firestore database**, Remote Config 22 params v153, **không có A/B testing** (từ Firebase audit 2026-04-11) |
| **Ads** | google_mobile_ads ^5.2.0 + in-house ads |

### 12.2 Backend & API

| Service | Base URL |
|---|---|
| V1 (legacy) | `hsk.migii.net/resapi` |
| V2 (primary) | `hsk-v2.migii.net` |
| Dictionary | `api.hanzii.net/api` |
| Ads | `product.eupgroup.net/resapi/ads` |
| Voucher | `voucher.eup.ai/voucher` |
| Payments | `payments.eup.ai/migii-hsk` |

### 12.3 Database local

| Database | Chức năng |
|---|---|
| **Hive** (box: `migii_hsk_data_box`) | User profile, language, theme, practice/exam history, bookmarks, roadmap, sale timers, sync objects |
| **SQLite** (per language: `/theory/{lang}/{lang}.db`) | Tables: `hanziis` (Hán tự), `words` (từ vựng), `grammars`, `exercises`, `examples`. Indexed by level + lesson |

### 12.4 Technical debt đáng chú ý

- **Event tracking ✅ deployed**: ~260+ custom events đã active trên production (xác nhận 16/09/2026 qua BQ). Trước đó code nằm trên branch `develop`, nay đã merge sang `main`.
- **iOS analytics ✅ working**: Đã hoạt động (xác nhận 16/09/2026 qua BQ — iOS chiếm ~77% events `home_scr_view`). Plist vẫn có `IS_ANALYTICS_ENABLED = false` nhưng đã được override ở runtime (tương tự TOPIK)
- **Crashlytics collection không enable** 🔴: `setCrashlyticsCollectionEnabled` không được gọi trong `main.dart`
- **Crashlytics error hooks missing** 🔴: `FlutterError.onError` và `PlatformDispatcher.instance.onError` chưa wire
- **Token in URL query strings** (11 endpoints): access_token truyền qua URL thay vì Authorization header
- **SQL injection** trong `TheoryDBHelper`: 3 search methods dùng string interpolation thay vì parameterized queries
- **0 tests**: Chỉ có boilerplate placeholder
- **DI bypass**: 16 files tạo repositories inline thay vì qua get_it

Chi tiết: xem [[2026-04-11-hsk-flutter-code-review]] và [[2026-04-11-firebase-audit-cross-app]]

---

## 13. App Feature Flows (từ source code review 2026-04-11)

### 13.1 Onboarding Flow

```
SplashPage → SplashCubit.configureApp()
  ├─ Animate: logo → star+migii → hsk → loading (300ms each)
  └─ _checkNextPage()
       ├─ isFirstOpenApp == true → OnboardingPage (8 steps):
       │   0: ChooseLanguageView (en/vi/ko/ja/fr/ru)
       │   1: StartView (welcome intro)
       │   2: RemindView (study reminder — skip → step 4)
       │   3: RemindSetupView (configure reminder time)
       │   4: SignInRegisterView (auth prompt — skip → step 7)
       │   5: SignInView (login form)
       │   6: RegisterView (signup form)
       │   7: ChooseLevelView (HSK1-6, HSK7-8-9)
       │   8: → Navigate to HomePage
       └─ isFirstOpenApp == false → HomePage (direct)
```

### 13.2 Main Tab Structure

| Tab | Page | Chức năng |
|---|---|---|
| **Practice** (default) | HomePracticePage | Luyện tập theo kỹ năng, saved, history |
| **Exam** | HomeExamPage | Thi thử HSK 1-6 |
| **Roadmap** | HomeRoadmapPage | Lộ trình cá nhân hóa |
| **Premium** | HomePremiumPage | Gói Premium + miA |
| **Setting** | HomeSettingPage | Profile, language, theme, download |

Bottom nav tự ẩn khi scroll down, hiện khi scroll up.

### 13.3 Practice Flow

```
HomePracticePage (scrollable sections)
├── PracticeTrainingCellView (Listening, Reading, Writing)
│   └── Tap skill → PracticeTrainingSectionPage (list of KindObject)
│        └── PracticeQuestionPreparePage (config: số câu, mode, timer)
│             └── PracticeQuestionPage (UI câu hỏi + countdown)
│                  └── PracticeQuestionResultPage
├── PracticePreparationCellView (quick start)
├── HistoryCellView (lịch sử)
└── PracticeSavedCellView (bookmarks)

Modes: Practice (no timer, xem đáp án) | Test (timer, chấm điểm)
```

### 13.4 Exam Flow

```
HomeExamPage → Grid HSK 1-6
  └── Tap level → ExamPage (list ExamObject)
       │  Types: fullTest, listeningTest, readingTest, writingTest, advancedTest
       └── Tap exam → ExamQuestionPreparePage
            └── ExamQuestionPage (timed, chia sections)
                 └── ExamQuestionResultPage
                      └── ExamQuestionCertificatePage (giấy chứng nhận)
  AI Writing: POST /scoring (hsk-v2.migii.net)
```

### 13.5 Online Exam Flow

```
ExamOnlinePage → Fetch event list API
  ├── Coming Soon | Live | Past events
  └── Tap → ExamOnlineDetailPage → ExamOnlinePreparePage
       → ExamOnlineQuestionPage → ExamOnlineResultPage → CertificatePage
```

### 13.6 Theory Flow

```
TheoryPage → TabBar: [Chinese Character | Vocab | Grammar]
  HSK 1-2: 3 tabs | HSK 3-6: Vocab + Grammar | HSK 7+: Vocab only

  Chinese Character: Units → Detail → Flash Card / Word Game / Test Result
  Vocab: Units (20 words/unit) → Detail → Flash Card / Vocab Game / Test
  Grammar: Units → Grammar Detail (HTML content)
  
  Data: SQLite DBs per language (/theory/{lang}/{lang}.db)
```

### 13.7 Roadmap Flow

```
HomeRoadmapPage
  ├── First time → RoadmapIntroduceView
  ├── Not logged in → RoadmapEntranceView
  │   └── Entrance Test → EntranceQuestionPage → EntranceResultPage
  │        → Creates personalized roadmap via API
  ├── Has roadmap → RoadmapOverviewView → RoadmapContentView (daily plan)
  │        └── Practice within roadmap → PracticeQuestionPage (isRoadmap=true)
  └── RoadmapEvaluatePreparePage (periodic evaluation)
```

### 13.8 HSKK Flow (Speaking Test)

```
HSKKPage → Level: Elementary(3) / Intermediate(4) / Advanced(5-6)
  ├── Practice: List HskkItem → HskkPracticePreparePage → QuestionPage → ResultPage
  └── Exam: Grid (2 free, rest premium) → HskkExamPreparePage → QuestionPage → ResultPage
  Uses: speech_to_text (recording), just_audio (playback)
```

### 13.9 Premium/Paywall Flow

```
HomePremiumPage (2 tabs: Premium | Mia)
  Premium: Forever / 12mo / 6mo / 3mo / 1mo
  Mia: Forever / 12mo / 3mo / Token
  
  Paywall triggers: Bottom tab, Locked content, Sale popups, Push notifications
  Sale system: New user sale, Auto sale 1 & 2 (Remote Config), Ads in-house
```

### 13.10 Document (E-book)

```
DocumentPage → Fetch list from API → Filter → List DocumentItem
  └── Tap → DocumentDetailPage (PDF viewer)
  Sync: POST /ebook/synchronize (reading progress)
```

### 13.11 Settings Flow

```
HomeSettingPage
├── Personal Info (avatar, name, email — tap to edit)
├── Migii User Guide | Language | Dark Mode | Study Reminder
├── Download Manager | Feedback & Support | Rate App
├── Terms & Policy | User Manual | Version
└── Sign Out
```

---

## Sources

- **eUp Docs (MH space)**:
  - Thông tin sản phẩm `52363290`
  - HSK 3.0 đặc tả `85034942`
  - Feature Quý II.2026 `99812658`
  - Feature Quý I.2025 `50921495`
- **Local repo**:
  - [[2026-Q2-HSK-plan]] — Kế hoạch Q2/2026
  - [[2026-Q1-HSK-lions-converted]] — LIONS Q1/2026
  - [[2026-04-07-hsk-feature-engagement-by-level]] — GA4 engagement data
  - [[241021_bom_migii-hsk_competitors-research-converted]] — Competitor research
- **Strategy**: [[STRATEGY_4M_2026-2028]] v2.4

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028
- [[migii-overview]] — Migii portfolio overview
- [[topik-overview]] — Migii TOPIK feature map (đối chiếu)
- [[2026-Q2-HSK-plan]] — Kế hoạch Q2/2026 HSK
- [[2026-Q1-HSK-lions-converted]] — LIONS Report Q1/2026
- [[2026-04-07-hsk-feature-engagement-by-level]] — Feature engagement by level
- [[migii-hsk-event-tracking]] — Event tracking spec (~260+ events)
- [[241021_bom_migii-hsk_competitors-research-converted]] — Competitor research (14 sheets)
- [[hsk-report-converted]] — Sensor Tower market data
- [[2026-03-chinese-learners-research-converted]] — Chinese learners research
- [[2026-04-11-hsk-flutter-code-review]] — Flutter code review (architecture, events, health)
- [[2026-04-11-flutter-cross-app-comparison]] — Cross-app comparison TOPIK vs HSK
