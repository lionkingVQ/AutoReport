# Positioning Decision Patterns — 8 patterns tránh lỗi thường gặp

> Reference cho Strategic Consultant khi làm Mode B (Positioning Strategy). Đọc ở Bước 1 để apply các check points xuyên suốt workflow. Mode C cũng reference patterns 3, 4, 7 khi handoff messaging direction.
>
> Mỗi pattern đúc kết từ case work thực tế — emerge khi làm JP positioning cho Mazii 15/04/2026. Tham chiếu báo cáo gốc trong `Reports/Brand/jp/2026/04/jp_brand_all_20260415_positioning-strategy-revised.md`, `Reports/Brand/jp/2026/04/jp_brand_all_20260415_action-plan-option-c-layered.md`, `Reports/Research/jp/2026/04/jp_research_all_20260415_mazii-user-segment-intent.md`.

---

## Mục lục

1. [Internal Ceiling vs Competitive Ceiling](#pattern-1--internal-ceiling-vs-competitive-ceiling)
2. [Behavior Data vs External Evidence Reconciliation](#pattern-2--behavior-data-vs-external-evidence-reconciliation)
3. [Message vs Category Distinction](#pattern-3--message-vs-category-distinction)
4. [Channel-Role Layered Hero Pattern](#pattern-4--channel-role-layered-hero-pattern)
5. [Positioning Hypothesis Falsification in Paid A/B](#pattern-5--positioning-hypothesis-falsification-in-paid-ab)
6. [User Base Composition vs TAM Composition Gap Check](#pattern-6--user-base-composition-vs-tam-composition-gap-check)
7. [Hero Feature = Test Variable, Không Assumption](#pattern-7--hero-feature--test-variable-không-assumption)
8. [Multi-source Cross-reference Protocol for Data Gaps](#pattern-8--multi-source-cross-reference-protocol-for-data-gaps)

---

## Pattern 1 — Internal Ceiling vs Competitive Ceiling

**When to apply:** Khi argue "không nên push thêm hero X" hoặc "cân nhắc shift từ X sang Y". Dùng trong Mode B Bước 4 (Options Assessment — evidence AGAINST) và anti-messages section của Bước 6 Key Message Brief.

**Rule — phân biệt 2 loại ceiling:**

| Loại | Định nghĩa | Evidence |
|------|-----------|----------|
| **Internal ceiling** | Growth limit của chính brand trên 1 narrative. Brand **tự plateau** — đã maximize storytelling, push thêm không unlock growth mới. | Organic decay, Discovery Search drop YoY, hero keyword impression stall dù ASO optimize, share flat dù execution tốt |
| **Competitive ceiling** | Khó take share vì competitor đã own niche. **External constraint** — market đã có leader. | Red ocean, Revenue leader đối thủ, brand recognition gap, keyword space crowded |

**Decision rule:** **Lead với loại dominant**, loại còn lại làm secondary. KHÔNG blend thành 1 lý do mơ hồ ("ceiling vs competitor").

**Case reference — JP 15/04/2026** (`Reports/Brand/jp/2026/04/jp_brand_all_20260415_positioning-strategy-revised.md`):

- Anti-message "Best Japanese dictionary" cho Mazii JP
- **Initial framing sai**: "Red ocean vs MOJi辞書 Revenue leader" (competitive ceiling only)
- **Leader MKT sửa**: Lý do ĐÚNG là internal ceiling — Dict narrative của Mazii tại JP đã maximize (Discovery Search -80% YoY, Organic -50% YoY). Mazii không stop push Dict vì MOJi mạnh, mà vì chính Mazii đã hết room grow organic trên narrative này.
- **Final framing**: Lead internal ceiling (Dict growth đã plateau cho Mazii), competitive context (MOJi Revenue leader) = secondary reason.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| "Can't compete với MOJi" khi thực sự vấn đề là Mazii's own narrative saturated | Misdirect strategic response — fix competitive gap (khó) thay vì expand narrative (dễ hơn) |
| "Red ocean" framing khi data cho thấy organic stall mới là dominant signal | Miss chance để reference evidence cụ thể (organic %) và hide real root cause |

**Cross-reference:** `feature-positioning-framework.md` section "Decision Framework: Khi nào consider shift" — trigger signals #1 (Hero keyword organic đã plateau) = internal ceiling signal. Trigger #4 (Competitor đang chiếm adjacent niche) = competitive ceiling signal. Khi 2 signals cùng xuất hiện, pattern này giúp phân biệt nào dominant.

---

## Pattern 2 — Behavior Data vs External Evidence Reconciliation

**When to apply:** Khi external evidence (Reddit, forums, blogs, industry reports) support hero X **nhưng** internal behavior data (GA4, analytics, in-app usage) contradict. Dùng trong Mode B Bước 2 (Market Demand Signals) để avoid commit sai.

**Rule — External ≠ Internal evidence:**

- **External evidence về MARKET** = what foreigners in Japan talk about, recommend, search for
- **Internal behavior data về YOUR USER BASE** = what YOUR users actually do in YOUR app

Hai data sets này có thể **cả 2 đều true** nhưng cho 2 tập user khác nhau. Khi conflict → check **segment overlap** trước khi commit.

**Decision rule:**

| Context | Data dominant |
|---------|---------------|
| Positioning cho CURRENT user base | **Internal behavior data** dominant |
| Expansion opportunity assessment (TAM mới) | **External evidence** dominant |
| Cả hai — không biết user base có match external audience | **Flag hypothesis** → cần validation trước commit |

External evidence without internal validation = hypothesis về expansion opportunity, KHÔNG phải evidence về current base.

**Case reference — JP 15/04/2026** (`Reports/Research/jp/2026/04/jp_research_all_20260415_mazii-user-segment-intent.md`):

- OCR hero hypothesis cho Mazii JP
- **External (Reddit r/japanlife, GaijinPot, JLPT Samurai)** ✅ đồng thuận: OCR = killer use case cho foreigners in Japan
- **Internal (Firebase GA4 T3-T4/2026)** ❌ contradict: OCR = 0.5% views, 3.2 views/user (low stickiness) cho Mazii JP users
- **Resolution**: "Foreigners who need OCR" (Western expats Yomiwa/Google Translate users) ≠ "Mazii's actual JP users" (Vietnamese/Asian study-oriented learners)
- **Decision**: External valid cho "TAM expansion Life Tools" hypothesis, KHÔNG valid cho "current positioning" decision. Option B Life Tools Replace rejected.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| Commit positioning shift dựa trên external evidence mà chưa verify internal behavior | Rebrand serves audience Mazii chưa có, mất user base Mazii đang có |
| Reject external evidence khi internal contradict, mà không check segment overlap | Miss expansion opportunity — external có thể true cho segment chưa reach |
| "Internal data nhỏ hơn external → external đúng" | Internal có sample size real user, bias từ research methodology thấp hơn secondary sources |

**Cross-reference:** `strategic-methodology.md` Bước 4 Evidence Assessment — pattern này là specific application của "Evidence AGAINST" discipline: nếu external support + internal contradict, đây CHÍNH LÀ evidence against, phải surface không hide.

---

## Pattern 3 — Message vs Category Distinction

**When to apply:** Khi user propose positioning shift kèm specific message ("Easy Life in Japan", "Your Japanese Companion", etc.). Dùng trong Mode B Bước 6 Key Message Brief + Bước 4 Options Assessment.

**Rule — Message ≠ Category:**

| Layer | Định nghĩa | Cross-compatibility |
|-------|-----------|---------------------|
| **Message** | Emotional/functional frame trong copy. HOW positioning được communicate. | **Can cross-layer** — 1 emotional message có thể serve nhiều category positioning |
| **Category** | Product positioning determining WHERE brand competes. WHAT brand is. | **Requires product + behavior match** — nếu category claim không match product delivery → user disappointment, churn |

**Key question:** "User reads this message → what do they expect product to deliver?" Nếu expectation ≠ actual product → message đang claim category mà product không fit.

**Case reference — JP 15/04/2026** (`Reports/Brand/jp/2026/04/jp_brand_all_20260415_positioning-strategy-revised.md`):

- User proposal "Easy Life in Japan" + shift category sang Life Tool
- **Separation**:
  - Message "Easy Life in Japan" = emotional frame (life-level pain point "Nhật khó", giải pháp empathetic)
  - Category "Life Tool" = product claim (app giúp sống ở Nhật — OCR, navigate, survival)
- **Decision**:
  - ✅ KEEP message "Easy Life in Japan" như emotional frame cho Learning Companion
  - ❌ REJECT category shift sang Life Tool (OCR 0.5% views contradicts)
  - Final framing: "Life becomes easier BECAUSE you learn with Mazii" ≠ "Mazii is a life tool"
- **Saved**: 100% cost of full rebrand, 0% rebrand risk. Only messaging discipline required.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| Confuse emotional message với category positioning → commit full rebrand khi chỉ cần message adjustment | Tốn 3-6 months + ASO rework + creative rework cho something có thể fix bằng messaging discipline |
| Assume category shift = message shift (và vice versa) | 2 quyết định tách biệt với cost khác nhau — gộp lại lãng phí |
| "Message hay quá, phải change category để match" | Message craft tốt không biện minh category shift. Evidence category shift phải tách biệt. |

**Cross-reference:** Bước 6 Key Message Brief section "Quy tắc" — đã có "Core message phải **umbrella**" (mọi feature fit dưới message này). Pattern 3 extends: message có thể umbrella nhiều category options, nhưng category positioning phải match product + behavior reality.

---

## Pattern 4 — Channel-Role Layered Hero Pattern

**When to apply:** Khi market có multi-segment với different psychological states, hoặc behavior data cho thấy different feature dominance ở different touchpoints. Dùng trong Mode B Bước 4 nếu Layer strategy + Mode C Bước 4-5 channel action planning.

**Rule — Hero có thể khác per CHANNEL ROLE:**

Extend Strategy "Layer" từ `feature-positioning-framework.md`. Thay vì 1 hero cho toàn bộ marketing, hero emphasis varies theo touchpoint context:

| Channel role | Hero type | Why |
|--------------|-----------|-----|
| **ASO organic** | SEARCH-INTENT hero (functional) | Match user's explicit query — user search "từ điển" → serve Dict hero. CVR cao khi intent match |
| **Paid Ads / Brand / KOL** | POSITIONING hero (differentiation) | User chưa intent specific — cần unique combo/differentiation (e.g., Learning Companion = Dict+Study combo) |
| **Seasonal campaigns** | TIMELY hero (event-driven) | Leverage external triggers — JLPT peaks T6-T7/T11-T12, exam seasons, new year resolutions |
| **In-app / Retention** | ENGAGEMENT hero (deep use) | User đã install — elevate features drive D7-D30 (learning/community/progress) |

**Discipline mandatory:**
- **Core message consistent** cross-layer (umbrella 1 message)
- **Hero emphasis varies** within message umbrella
- **Not scatter** — hero khác nhau không = brand dilute, mỗi hero vẫn trace về core positioning

**Case reference — JP 15/04/2026** (`Reports/Brand/jp/2026/04/jp_brand_all_20260415_action-plan-option-c-layered.md`):

- Option C Layered Learning Companion:
  - ASO iOS + Android: Dict hero (functional, title "日本語辞書", match 43% actual usage search intent)
  - Paid Ads (Google UAC, Meta): Learning Companion hero (Dict+Study+Flashcard combo = differentiation vs MOJi pure dict / Migii pure JLPT)
  - Seasonal: JLPT hero (T6-T7 peak)
  - In-app MKT: Retention via Flashcard + Community + learning progress
- **Core message umbrella**: "Your Japanese Learning Companion" (all 4 channel roles trace back)
- Output: 4 channel-specific hero đều different but coherent, no brand dilute.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| Single hero across all channels | Inefficient — ASO miss search intent match; Paid miss differentiation |
| Hero scatter without message discipline | Brand dilute — mỗi channel pitch khác nhau, user confused |
| Assume "layered = complicated" → default single hero | Miss optimization opportunity. Layered is sophisticated, not complicated, khi có message discipline |

**Cross-reference:** `feature-positioning-framework.md` Strategy table — "Layer" strategy existing description focus on "hero cũ thành foundation, hero mới thành front-facing". Pattern 4 extends: hero cũng vary theo channel role trong cùng 1 time period, không chỉ theo stage lifecycle.

---

## Pattern 5 — Positioning Hypothesis Falsification in Paid A/B

**When to apply:** Mode B Bước 5 (Migration Assessment) — Test plan section. Cả khi recommend shift VÀ khi recommend giữ nguyên, đều cần falsification experiment.

**Rule — Genuine falsification trong execution:**

Extend Nguyên tắc 3 Falsifiability từ `../../the-evil/references/anti-rationalization-checklist.md` specifically cho positioning:

1. **Positioning recommendation phải có 1 execution experiment test rejected hypothesis** (không chỉ confirm chosen)
2. **Paid creative A/B = best falsification vehicle**:
   - Volume: đủ sample size statistical significance
   - Speed: 4 tuần có kết quả
   - Measurable: CTR, CVR, CPI, D7 retention trackable
3. **Experiment design minimum standard**:
   - ≥3 variants: recommended option + 1-2 rejected options
   - Equal budget allocation (không underfund rejected variant)
   - ≥4 weeks run
   - Clear success criteria pre-defined
   - Decision rule written before experiment start
4. **Decision rule**: nếu rejected option wins ≥20% on primary metric AND ≥ baseline on retention → **REOPEN positioning discussion**, không rationalize win away

**Case reference — JP 15/04/2026** (`Reports/Brand/jp/2026/04/jp_brand_all_20260415_action-plan-option-c-layered.md` Bước 5.2):

- Recommendation: Option C Layered Learning Companion (reject Option B Life Tools)
- **BUT**: Google UAC creative A/B designed với 3 variants:
  - Variant 1: Dict-led (baseline)
  - Variant 2: **Learning Companion (recommended)**
  - Variant 3: **Life Tool/OCR-led (rejected option — genuine falsification test)**
- Equal budget, 4 weeks, minimum 1,000 installs per variant
- **Decision rule pre-written**: "Nếu Life variant wins CVR ≥20% AND D7 retention ≥ Learning variant → REOPEN positioning, reconsider Option B"
- Em không pre-committed — genuine intellectual honesty.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| "Test để confirm recommendation" — test biased toward winning option | Không phải test, là theater. Waste budget, miss real learning |
| Rejected variant underfunded | Guarantees recommended wins regardless of truth. Falsification theater, not real test |
| "Test nhỏ cho có" — insufficient sample size | Can't reach significance, conclusion noise, decision unreliable |
| No decision rule pre-written | Cho phép post-hoc rationalization — "variant A won but probably noise", "variant B might win with more data" |

**Cross-reference:** `../../the-evil/references/anti-rationalization-checklist.md` Nguyên tắc 3 Falsifiability — pattern này là Mode B specific application. Generic rule "có condition nào disprove recommendation" → Mode B: "có paid A/B variant test rejected option không".

---

## Pattern 6 — User Base Composition vs TAM Composition Gap Check

**When to apply:** Mode B Bước 1 Current Positioning Audit — after Hero Feature Assessment, before proceeding to Bước 2 Market Demand Signals.

**Rule — Compare 2 compositions:**

1. **User base composition**: Mazii's current users — nationality, segment, intent distribution
2. **TAM composition**: Total Addressable Market — overall market demographic

**Check:**
- Compute % per segment ở cả 2 composition
- Identify **skew**: segments over-indexed trong user base vs TAM, hoặc under-indexed
- **Flag threshold**: >50% skew trên bất kỳ segment nào

**If skew >50%:** Positioning decision **applies cho subset** of TAM (user base reality), **NOT full TAM**. Gap = expansion opportunity, must be separate initiative với localization/acquisition strategy riêng.

**Case reference — JP 15/04/2026** (`Reports/Research/jp/2026/04/jp_research_all_20260415_mazii-user-segment-intent.md`):

| Nationality | Mazii JP users | Foreigner JP population | Skew |
|-------------|---------------:|------------------------:|------|
| Vietnamese | 40-50% | 16.5% (681K) | **+142% over** (way over-indexed) |
| Japanese natives | 20-25% | N/A (host) | — |
| Chinese/Taiwanese | 10-15% | 24.2% (1M combined) | **-40% under** |
| Indonesian | 5-10% | 3.6% (150K) | +108% over |
| Korean | ~2-3% | 9.9% (407K) | **-70% under** |
| Nepalese | ~1-2% | 7.3% (300K, +71% YoY) | **-80% under** |

**Implications:**
- Positioning decision "Learning Companion" serves Vietnamese/ID expat trust-established segments (Mazii over-indexed, spillover from source Dominant markets)
- **Chinese/Korean/Nepalese = expansion opportunity** — 30%+ foreigner population, zero Mazii touchpoint. Not positioning decision, separate initiative với localization requirement.
- Flag ghi rõ: Q2 positioning serves current user base, Q3+ consider expansion initiative

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| Generalize positioning từ current user base sang full TAM | Miss segments với different needs — e.g., Chinese residents dùng MOJi (CN localized), Mazii positioning không reach |
| Assume user base = market → commit positioning mà không flag gap | Silent assumption — khi scale run into wall at segment boundaries, nguyên nhân không rõ |
| "Market growing X%" without checking which segment of X% Mazii reaching | Growth doesn't help nếu Mazii không có channel to reach growing segments |

**Cross-reference:** `strategic-methodology.md` Cross-market Prioritization section — principle tương tự nhưng ở level cross-market. Pattern 6 là within-market version, apply trước khi cross-market prioritization.

---

## Pattern 7 — Hero Feature = Test Variable, Không Assumption

**When to apply:** Every Mode B Bước 6 Key Message Brief — per market có positioning decision.

**Rule — Hero feature in brand messaging = A/B test variable:**

KHÔNG default 1 feature nào làm hero. Hero feature là **biến cần A/B test** với data quyết định.

**Minimum variant set per market listing:**

| Variant | Role | Example (Mazii context) |
|---------|------|-------------------------|
| **V1 — Current/baseline hero** | Starting reference — đang dùng | Dictionary (current ASO lead) |
| **V2 — Primary recommendation hero** | Strategic direction based on analysis | Learning Companion combo |
| **V3 — Challenger hero** | Seasonal/functional alternative | JLPT-seasonal |
| **V4 — Falsification test hero** (if Pattern 5 applies) | Rejected option from positioning analysis | Life Tool/OCR-led |

**Copywriter role:**
- Refine LANGUAGE per variant (natural, memorable, character count)
- **KHÔNG pick winner hero** — that's A/B test's job
- Prepare ≥3 variants ready for deployment

**Strategic Consultant role:**
- Define hero candidates + rationale per variant
- Define test design (Pattern 5)
- **KHÔNG write final copy** — copywriter job

**Case reference — JP 15/04/2026** (`Reports/Brand/jp/2026/04/jp_brand_all_20260415_positioning-strategy-revised.md` Bước 6):

Key Message Brief explicit note: *"Feature hero: KHÔNG default 1 feature nào làm hero trong message tổng thể. Feature hero = **biến A/B test** — test Dictionary vs Learning-combo vs JLPT hero variants, để data quyết định. Lưu ý: research 15/04 cho thấy Life/OCR hero không được hypothesis support → loại khỏi candidate pool hero test."*

Output: 3 hero variants prepared per listing (VN/EN/JP/TW/ID) cho ASO + Paid A/B test. Copywriter refine language, không pick winner.

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| "OCR is killer feature (external says so)" → single hero assumption → no test → commit | Pattern 2 violation — external evidence ≠ evidence về user base. Commit without internal validation = high risk |
| Copywriter picks final hero based on "which one sounds best" | Copywriter not responsible for positioning decision — that's strategic. Aesthetic ≠ performance |
| Only 1 variant prepared "because we know hero is X" | Pre-commit without falsification. Patterns 5 + 7 both violated |

**Cross-reference:** `feature-positioning-framework.md` Per-market Feature Positioning Template — "Recommendation" field + "Test design" field. Pattern 7 enforces: recommendation ≠ single commit, recommendation = hypothesis + test design.

---

## Pattern 8 — Multi-source Cross-reference Protocol for Data Gaps

**When to apply:** Khi metric hoặc composition không có **single source of truth**. Dùng trong Mode B Bước 1-2 (Audit, Demand Signals), Mode C Bước 2 (Signal Collection).

**Rule — Cross-reference thresholds:**

| Sources | Agreement | Confidence |
|---------|-----------|------------|
| ≥3 independent sources | Agree within 5pp | ✅ **Verified** |
| ≥3 independent sources | Agree within 10pp | 🟡 **Likely** |
| ≥3 independent sources | Conflict >15pp | ⚠️ **Assumption** + flag investigation |
| 2 sources | Agree | ⚠️ **Assumption** |
| **Single source only** | N/A | ⚠️ **Assumption maximum** — cannot upgrade confidence |

**Principle:** Single source ≠ ground truth dù nó "official". Always triangulate.

**Source independence check:**
- 2 sources đều citing same 3rd party (e.g., same Sensor Tower report) = 1 effective source
- In-app feedback + Store reviews + Analytics = 3 independent sources
- Brand self-claim + Marketing page + Sales deck = 1 effective source (all Mazii internal)

**Case reference — JP 15/04/2026** (`Reports/Research/jp/2026/04/jp_research_all_20260415_mazii-user-segment-intent.md`):

Nationality estimate Mazii JP users — không có single source of truth (no Firebase user_language × country cross-tab). Cross-referenced 4 independent sources:

| # | Source | VN estimate | Confidence |
|---|--------|-------------|------------|
| 1 | Play Store JP reviews (audit 05/04) | 40% tiếng Việt | Self-selection bias — vocal reviewers |
| 2 | In-app feedback form language global (10,809 rows) | 60% vi — adjusted for JP subset ~45% | Volunteering bias — active users only |
| 3 | External brand perception research | Vietnamese learner community dominant | Qualitative — directional |
| 4 | Research 13/04 foreigner JP population (Japan Immigration 2025) | 681K VN / 4.13M = 16.5% foreigner pop | Market context — not user-specific |

**Output**: Estimate 40-50% VN, confidence 🟡 **Likely** (sources 1, 2, 3 agree within 10pp range for VN segment; source 4 market context differs from user base — expected given Pattern 6 skew). Flagged data gap: "Cần Firebase user_language × country cross-tab — P0 research request."

**Anti-pattern:**

| Vi phạm | Tại sao sai |
|---------|-------------|
| Cite single source as "Verified" without cross-ref | Single source bias not surfaced → false confidence → bad decisions downstream |
| 2 sources citing same primary = claim "2 sources" | Not independent → not triangulation → effectively single source |
| Confidence stated without source count disclosure | Reader can't assess reliability independently |
| "This is the only data we have" → use it as Verified | Acknowledge limitation explicit với ⚠️ Assumption, not upgrade confidence |

**Cross-reference:** `strategic-methodology.md` Confidence Calibration — existing 3 levels (High/Medium/Low). Pattern 8 extends with explicit threshold protocol — không dựa trên "feel", có criteria cụ thể.

---

## Application Protocol — Sử dụng patterns trong workflow

### Mode B workflow integration

```
Bước 1 Current Positioning Audit
├─ Apply Pattern 6 (User Base vs TAM Gap Check) — flag skew >50%
└─ Apply Pattern 8 (Multi-source Cross-reference) cho data composition claims

Bước 2 Market Demand Signals
└─ Apply Pattern 2 (Behavior vs External Reconciliation) — check conflict resolution

Bước 3 Competitive Positioning Map
└─ (No pattern-specific — standard framework)

Bước 4 Positioning Options
├─ Apply Pattern 1 (Internal vs Competitive Ceiling) per option evidence AGAINST
└─ Apply Pattern 4 (Channel-Role Layered Hero) nếu Layer strategy được consider

Bước 5 Migration Assessment
└─ Apply Pattern 5 (Positioning Falsification) — test plan must include rejected option

Bước 6 Key Message Brief
├─ Apply Pattern 3 (Message vs Category) — clarify separation
└─ Apply Pattern 7 (Hero = Test Variable) — ≥3 hero variants prepared
```

### Mode C workflow integration

```
Bước 2 Signal Collection
└─ Apply Pattern 8 (Cross-reference) cho signal claims

Bước 4-5 Channel Role + Action
├─ Apply Pattern 4 (Channel-Role Layered Hero) per channel role assignment
└─ Apply Pattern 7 (Hero Variants) cho creative A/B design
```

### Quality Gate additions

Trước khi finalize Mode B output, check:

- [ ] Pattern 6 applied — user base vs TAM composition flagged
- [ ] Pattern 2 applied — external/internal evidence conflict resolved with segment overlap analysis
- [ ] Pattern 1 applied — ceiling language distinguish internal vs competitive, lead với dominant
- [ ] Pattern 3 applied — message vs category separation explicit
- [ ] Pattern 5 applied — falsification experiment designed với rejected option as variant
- [ ] Pattern 7 applied — ≥3 hero variants per listing prepared
- [ ] Pattern 8 applied — confidence calibration follows multi-source protocol

---

## Self-check trước khi output

- [ ] **Every pattern referenced cites evidence** — không abstract claim
- [ ] **Anti-patterns specific** — 1-2 concrete anti-patterns per pattern
- [ ] **Case reference concrete** — report paths cited, verifiable
- [ ] **Decision rules actionable** — thresholds/criteria cụ thể (pp, %, weeks)
- [ ] **Cross-references correct** — patterns link đúng existing references
- [ ] **Không over-prescribe** — patterns là framework tư duy, không phải checklist cứng
