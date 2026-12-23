# JP — Multi-channel Action Plan (Option C: Layered Learning Companion)

|  |  |
|---|---|
| **Report Date** | 15/04/2026 |
| **Period** | Q2/2026 execution (T4-T6), with Q3 extension milestones |
| **So sánh** | PoP T2/2026 vs T1/2026, YoY Q1/2026 vs Q1/2025 |
| **Nguồn dữ liệu** | Research 15/04 (segment × intent), Research 13/04 (foreigners JP), KB insights/jp.md, positioning-jp.md, Business Metrics JP 2025+Q1/2026, Paid Ads JP performance, ASO audit 05/04, Firebase GA4 behavior T3-T4 |
| **Phân tích bởi** | Strategic Consultant Mode C |
| **Yêu cầu bởi** | Leader MKT - LuongTD |

---

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
**STRATEGIC DIRECTION**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Mode:** C — Multi-channel Action Plan — JP — Q2/2026

**Context:** Option C (Layered Learning Companion) đã approved từ positioning report 15/04. Report này define actions cụ thể per channel với evidence chain + falsification + handoff.

**Key finding (psychology-channel alignment):** Mazii JP có 5 segments với psychological states khác nhau — **không thể dùng 1 channel strategy cho cả JP**. Segment dominant (VN expat 40-50%) đã ở state *Aware + Validated* (trust qua VN Dominant source spillover) → nhu cầu là **Retention + Upsell**, không phải Awareness. Segment JP native (20-25%) ở state *Unknown* → cần Awareness channels nhưng low ROI Q2 do Yomiwa/MOJi lock-in. Segment Chinese/Korean/Nepalese (zero touchpoint) cần separate initiative, không đưa vào Q2 scope.

**Direction Q2:** 
- **P0 (critical path)**: ASO organic refine (both platforms) + Diagnostic Discovery Search -80% Adr + Paid Ads A/B hero (falsification test Learning vs Life) + per-monet JP pricing review
**Sản phẩm:** Mazii (MA)
- **P1 (parallel)**: KOL Expat Booking (VN/ID), Meta retargeting VN expat, In-app messaging align Learning Companion
- **P2 (test/explore)**: TikTok Ads experiment, social JP native seeding

**Confidence:** Medium-High overall. ASO/ASA/Paid creative test = High confidence (capability + mechanism validated). KOL Booking = Medium (brand equity Contender, need script A/B). Product life-context features = Long-term recommendation, NOT Q2 commit.

**Risk chính:**
1. **Root cause Discovery Search -80% Adr chưa biết** — nếu là quality signal issue (rating, retention), fix ASO metadata không solve
2. **Budget discipline** — CPI ASA +87% scale Q1-Q4/2025 cần kỷ luật, không scale aggressive trước khi optimize
3. **Message consistency cross-channel** — thiếu governance → mỗi specialist tự chọn angle, brand dilute. Mitigate bằng Key Message Brief embed trong mọi handoff

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
**EVIDENCE & DETAIL**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━



---

## Bước 1 — Strategic Objective

### 1.1 Mục tiêu cụ thể Q2/2026

| Objective dimension | Target | Baseline (latest data) | Source |
|---------------------|--------|------------------------|--------|
| Defense market share | Giữ ≥18% (không để rơi <15%) | 19.3% DL share iOS 2025 | Sensor Tower |
| Stop organic decay | Adr Organic T6/2026 ≥ T3/2026 (không tiếp tục giảm) | Adr Organic -50% YoY, -58% T7-T12/2025 | BusMetrics Adr |
| Improve Me/Re excl Admob | Giảm về ≤18% T6/2026 | ~20% T12/2025 | BusMetrics JP iOS |
| Paid efficiency | CPI không tăng quá 15% QoQ | ASA CPI 8,487 T3/2026 (improvement từ peak 11,437 T12/2025) | Paid Ads data |
| Message consistency score | ≥90% channels embed Key Message Brief | N/A (baseline mới) | Internal audit |

### 1.2 Không-objectives (exclude Q2)

- ❌ Shift positioning sang Life Tools (rejected trong Option B)
- ❌ Expand sang Chinese/Korean/Nepalese segments (separate initiative, cần localization roadmap)
- ❌ Launch product life-context features (6M+ roadmap, không Q2)
- ❌ Rebrand master brand (Contender giữ Learning Companion)

### 1.3 Budget constraint

Chưa có budget specific cho Q2 trong KB — propose framework:
- Paid Ads: discipline — không scale >15% QoQ khi CPI chưa optimize
- ASO rework: low-cost (internal team)
- KOL Booking: start small pilot (3-5 KOL, $1-3K per KOL range), evaluate trước scale
- Product/engineering: không commit Q2 budget cho new features

---

## Bước 2 — Signal Collection + Current State (recap, không duplicate)

### 2.1 Market signals (từ KB + research)

| Signal | Fact + số | Nguồn | Period |
|--------|-----------|-------|--------|
| Adr Organic decay | -50% YoY, -58% T7-T12/2025, Discovery Search Term -80% | BusMetrics Adr + Play Console | T7-T12/2025 |
| iOS organic real | -22.8% YoY T3/2026 (sau trừ ASA) | ASC + ASA reconciliation | T3/2026 |
| ASA CPI scaling | 6,104 (T3/25) → 11,437 (T12/25) = +87% | Paid Ads JP iOS | 2025 full |
| ASA CPI recovery | 8,487 (T3/2026) | Paid Ads JP iOS | T3/2026 |
| FO count decay | Peak Q2 3,694 → Q4 2,140 = -42% | BusMetrics JP iOS | 2025 |
| CR | 10.6% (T5/25) → 5.7% (Q4 avg 2025) | BusMetrics JP iOS | 2025 |
| ASO Score iOS | 48/100 (below average) | ASO audit | 05/04/2026 |
| ASO Score Adr | 52/100 (below average) | ASO audit | 05/04/2026 |
| Dict actual usage | 43% views, 75% pure feature | Firebase GA4 | T3-T4/2026 |
| OCR actual usage | 0.5% views, 3.2 views/user stickiness | Firebase GA4 | T3-T4/2026 |
| Admob share revenue | 47% (2025 avg) → 41% (T2/2026) | BusMetrics JP | T2/2026 |
| AppReferrer drop | Q1→Q2/25 -63%, chưa hồi phục | ASC AppReferrer | 2025-Q1/2026 |

### 2.2 Competitive signals

| Signal | Impact on Mazii |
|--------|-----------------|
| MOJi辞書 Revenue leader ($103K iOS, 25% market rev share) | Dict pure reference niche red ocean — secondary reason avoid pure Dict positioning |
| Migii JLPT #1 download (62K iOS) | JLPT standalone red ocean — compete via combo positioning |
| Yomiwa + Google Translate own OCR/Life niche | Reinforces research finding — Mazii no moat ở Life positioning |
| Todaii $38K revenue rank 3 iOS | Learn Japanese broad space competitive |
| JLPT Test AI Sensei new entrant (13K iOS, small scale) | Watch-list, not threat chính |

### 2.3 Product/Behavior signals

| Signal | Implication |
|--------|-------------|
| Dict 43% views + Learning secondary 11% | Align Learning Companion positioning |
| JP users ≈ VN users (feature mix <1pp difference) | Không cần JP-specific behavior-driven strategy |
| VN reviews theme "đồng hành" | Emotional message "đồng hành cùng Mazii" resonates |
| Community 0.8% views | Underused asset for Relatedness (SDT) — opportunity |
| Retention D7-D30 JP data gap | Flagged in KB — cần per-iam-specialist analysis |

---

## Bước 3 — Market Psychology Assessment & Channel Filter

### 3.1 Segment-level Psychology Assessment (BẮT BUỘC per SOP Mode C)

Per segment trong JP user pool, identify psychological state + dominant barrier:

| Segment | Share | Psych State | Evidence | Dominant Barrier | Conversion goal |
|---------|-------|-------------|----------|------------------|-----------------|
| **VN expat in JP** | 40-50% | **Aware + Validated** | VN source market Dominant 50%, 40% FB VN reach to JP, brand recognition cao trong VN expat community | **Retention/upsell** — user đã install, cần activate deep + monetize | Engagement D7-D30 + Conversion Paid |
| **Indonesian expat in JP** | 5-10% | **Aware + Familiar** | ID source market Contender 16.6%, ID social spillover | Activation + trust building cho WTP | D7 retention + small pricing upsell |
| **Taiwanese expat in JP** | 5-8% | **Aware + Familiar** | TW Contender 19.7%, TW social presence | Activation + WTP | Same |
| **Japanese natives** | 20-25% | **Unknown to Aware-skeptical** | Mazii brand Vietnamese origin, minimal JP native marketing, brand マジー low recognition | **Credibility + category clarity** — cần hiểu Mazii không chỉ Vietnamese app | Install trial + D1-D7 |
| **Chinese expat in JP** | 10-15% | **Unknown** | Zero Mazii social/brand touchpoint Chinese market, Chinese residents dùng MOJi (CN localized) | Brand awareness + localization | Not Q2 priority — separate initiative |
| **Korean expat in JP** | ~2-3% | **Unknown** | Zero touchpoint | Same | Not Q2 |
| **Nepalese expat in JP** | ~1-2% | **Unknown** | Zero touchpoint, fastest-growing segment (+71% YoY students) | Same | Not Q2 — flag P1 research for Q3 |
| **Western/Other foreigners** | ~3-5% | **Unknown** | Yomiwa/Jisho lock-in, Mazii not in "foreigner apps" top lists | Category perception + differentiation | Low priority Q2 |

### 3.2 Dominant barriers across segments

**Insight:** Mazii JP có **2 nhóm psychology distinct**:
1. **Trusted Asian segments** (VN/ID/TW, 50-65% user base) — barrier là **activation + retention + monetization**, không phải awareness
2. **Unknown segments** (JP native + CN/KR/NP/Other, 35-50% pool) — barrier là **awareness + credibility**, khác nhu cầu

→ Channel strategy **Q2 focus nhóm 1** (high-leverage, existing trust), **flag nhóm 2** (long-term expansion initiative, not Q2 commit).

### 3.3 Channel Strategic Filter — 3 layers

Apply filter qua Layer 1 (psychology), Layer 2 (capability), Layer 3 (mechanism):

| Channel | Archetype | Segment target | Layer 1 (Psych) | Layer 2 (Capability) | Layer 3 (Mechanism) | Verdict |
|---------|-----------|----------------|-----------------|----------------------|---------------------|---------|
| **ASO iOS organic** | Exposure | All Aware segments (catch search intent) | ✓ Match Aware state (user đã search intent) | ✓ Team expertise, budget low | ✓ Direct conversion, validated | 🟢 **PASS — P0** |
| **ASO Android organic** | Exposure | All Aware segments | ✓ | ✓ | ✓ | 🟢 **PASS — P0** |
| **ASA (Apple Search Ads)** | Exposure (paid search) | Aware — defend brand/dict queries | ✓ defensive use | ✓ but budget discipline (CPI +87% history) | ✓ direct | 🟢 **PASS — defensive only P0** |
| **Google UAC** | Exposure (paid) | Aware-skeptical re-engage | ✓ broader reach | ✓ | ? Need creative A/B (Learning vs Life vs Dict falsification test) | 🟡 **Test needed — P0** |
| **Meta Ads (retargeting)** | Familiarity (paid social) | VN expat validated (retention) | ✓ Match Validated segment | ✓ team có | ✓ direct retargeting + lookalike | 🟢 **PASS — P1** |
| **Meta Ads (prospecting)** | Exposure (paid social) | Lookalike VN source | ✓ | ✓ | ✓ | 🟢 **PASS — P1** |
| **TikTok Ads** | Exposure (paid) | Young expat segment | 🟡 unclear fit (young demo) | 🟡 less experience team | ? need test | 🟡 **Test needed — P2** |
| **Social organic cross-market (VN/TW/ID pages)** | Familiarity | VN/TW/ID expats in JP (40% FB reach JP) | ✓ Aware+Validated reinforcement | ✓ existing channels | ✓ downstream (brand recall → organic search) | 🟢 **PASS — P1, leverage existing** |
| **Social JP native page** | Familiarity | JP natives | ✓ for Unknown state | 🔴 No current JP social content pipeline | 🟡 unclear downstream | 🔴 **FAIL Q2 — capability gap, revisit Q3** |
| **KOL/Booking Expat (VN/ID)** | Social Proof | VN/ID expat in JP + referral ke VN source | ✓ Match Validated segment — peer voice cao CR | 🟡 Brand equity Contender medium, need test script | ✓ if authentic voice + link tracking | 🟡 **Test needed — P1 pilot** |
| **KOL JP native** | Social Proof | JP natives | ✓ for credibility barrier | 🔴 Brand equity chưa đủ trong JP native community | 🔴 Mechanism weak (JP natives skeptical foreign apps) | 🔴 **FAIL Q2** |
| **In-app MKT (push/banner)** | Familiarity | All active users (retention) | ✓ Match Aware+Validated | ✓ team có (per-iam-specialist) | ✓ direct activation | 🟢 **PASS — P1** |
| **Monetization (paywall/pricing)** | Conversion mechanism | Validated users | ✓ Match Validated segment | ✓ per-monet-specialist ready | ✓ direct conversion | 🟢 **PASS — P0 drill** |
| **Partnership/OBD** | Familiarity + Social Proof | Various | ✓ for trusted segments | 🟡 Partnership pipeline không mature JP | ? Need define partners | 🟡 **Test needed — P2** |
| **Community (in-app forum/Discord)** | Familiarity + Social Proof | VN expat (Relatedness gap SDT) | ✓ for existing community 0.8% views (underused) | 🟡 need moderation | ✓ downstream engagement | 🟡 **Test needed — P2** |
| **Product life-context features** | Enabler | All segments | N/A (not channel) | 🔴 6M+ roadmap | N/A | 🔴 **Not Q2** |

### 3.4 Psychology gap flagging

| Gap | Segment | Evidence | Proposal |
|-----|---------|----------|----------|
| **Chinese/Korean/Nepalese = Unknown với no addressable channel Q2** | 3 segments = ~15% foreign pop JP | Zero localization, zero social presence, zero KOL in those languages | **Separate track**: Q3 research expansion opportunity (researcher), Q4 evaluate. NOT Q2 commit. |
| **Western/Other foreigners locked in Yomiwa/Jisho** | ~3-5% | External search "essential apps foreigners Japan" → Yomiwa/Jisho/Google, Mazii absent | Low priority Q2 — monitor only, không invest |
| **JP native credibility gap** | 20-25% | Brand recognition low, マジー katakana unfamiliar | Flag P2 — ASO JP metadata improve (Bước 4), consider JP native KOL Q3 nếu brand equity grow |

### 3.5 Channel set vào Role Matrix (Bước 4)

**PASS** (7 channels): ASO iOS, ASO Android, ASA defensive, Meta retargeting, Meta prospecting, Social cross-market, In-app MKT, Monetization

**Test needed** (4 channels): Google UAC creative A/B, TikTok Ads, KOL Expat Booking, Community

**FAIL Q2** (4 channels): Social JP native, KOL JP native, Partnership/OBD, Product features

---

## Bước 4 — Channel Role Matrix

Per channel × JP × Q2/2026:

| Channel | Role | Evidence | Primary Action | Confidence | Key Experiment |
|---------|------|----------|----------------|------------|----------------|
| **ASO iOS** | Organic foundation — catch Dict search + expand Learning perception description | Dict 43% views, ASO Score 48/100 below avg, title dùng hết 30/30 chars nhưng thiếu katakana マジー, description 29% quota | Refine metadata per Key Message Brief (Dict lead + Learning secondary in description); add App Preview Video; schedule In-App Events (JLPT peak) | High | A/B test subtitle: current (functional) vs Dict+Learning combo — 2 tuần |
| **ASO Android** | Organic foundation + engagement leverage (4.69★ high rating) | Dict 43%, ASO Score 52/100, title 29/50 (58%), description 728/4000 (18%), rating 4.69★ | Expand description to 70%+ quota; add `<b>` tags; update What's New consistently; leverage rating in copy | High | A/B test short description: keep functional vs add emotional companion frame |
| **ASA** | Defend Brand + Dict keywords, minimal niche bidding | CPI +87% scale history, Brand + Dict giữ được; niche product fit weak | Exact match only on Brand + core Dict. No broad match. Bid cap discipline. Review weekly | Medium | — |
| **Google UAC** | Audience re-engage + **hero creative falsification test** (P0) | eCPM +23% YoY, CPI +30%. Google UAC = high volume channel test bed | Run 3-variant creative A/B: (1) Dict-led, (2) Learning Companion combo, (3) **Life Tool/OCR-led** (falsification). Equal budget split for 4 weeks. | Medium | **P0 FALSIFICATION**: Nếu Life variant win CVR ≥20% + D7 ≥ Learning variant → reopen positioning |
| **Meta Ads (retargeting)** | VN expat in JP — reinforce Validated → activate → upsell | 40% FB VN reach to JP confirmed; VN expat = 40-50% user base | Retargeting pool: installed but inactive 30+ days, lapsed Subscribers. Creative Learning Companion + "đồng hành" theme | Medium | Creative A/B: emotional "đồng hành" vs functional feature benefit |
| **Meta Ads (prospecting)** | Lookalike VN source expand | VN source Dominant, reach cross-market proven | Lookalike seed: Mazii Subscribers from VN + JP. Target: Japan residents device VN language | Medium | Test 3 hero angles per segment (VN expat vs JP general) |
| **Social cross-market (VN/TW/ID)** | Brand spillover — leverage existing without JP-specific channels | 40% FB reach JP from VN, cross-market reach "content tiếng Nhật đến cả 2 nhóm" (KB verified) | Align social content Learning Companion angle; feature stories VN expat + Mazii daily use | High | — (baseline content alignment, no experiment) |
| **KOL/Booking Expat (VN/ID primary)** | Social proof — peer voice for Validated segment | Zero JP brand campaign currently; research 13/04 recommend VN expat KOL; KOL scripts can A/B | Pilot 3-5 KOL VN expat in JP + 1-2 ID expat. Script direction: Learning Companion daily use + Life context (không survival-shock) | Medium | **P1 TEST**: Script A/B — Learning script vs Life script. Metric: post engagement + App Store click-through + installs (UTM tracked) |
| **In-app MKT (push + banner)** | Retention activation + Learning messaging align | FO count -42% H2/25; CR 10.6% → 5.7%; D7-D30 JP data gap | Content calendar push: Learning Companion frame weekly; banner JLPT seasonal push (T6-T7); retention push lapsed users | Medium | Push open rate A/B: Learning frame vs Life frame |
| **Monetization (paywall/pricing)** | Revenue/quality drill | Me/Re excl Admob ~20% T12/25; FO -42%; subscription quality data gap | per-monet Mode 4 pricing review + Mode 2 CR audit + Mode 3 paywall A/B design | Medium | **P0**: per-monet specialist full drill |
| **TikTok Ads** (test) | Young expat exploration | Small budget hypothesis — JP foreigner young demo growing | Test $1-2K pilot 4 weeks, creative native-style expat stories | Low | Test metric: CPI, D1 retention |
| **Community (in-app)** (test) | Relatedness (SDT) — underused | 0.8% views (11K users) — small but present | Activate moderation, weekly VN expat spotlight post, leverage "CỘNG ĐỒNG" existing | Low | Test engagement growth 4 weeks — baseline then measure |

---

## Bước 5 — Evidence Chain per Action (detailed)

Per action P0/P1, evidence chain đầy đủ:

### 5.1 P0 — ASO iOS Refine Metadata

| Element | Content |
|---------|---------|
| **Signal** | ASO Score iOS 48/100. Title 30/30 chars nhưng thiếu katakana マジー + keyword "辞書" suboptimal. Description 1,162/4,000 chars (29%) — lãng phí 71% quota. No App Preview Video. No In-App Events. Rating 4.31★ thấp hơn Play Store 4.69★. |
| **Mechanism** | Google & Apple ASO algorithm prioritize: (a) keyword density in title/subtitle, (b) description completeness signals quality, (c) visual assets (Preview Video) increase CR. Fixing 3/3 → organic discoverability + CR increase. |
| **Evidence FOR** | ASO audit 05/04 benchmark, category average better execution; competitor MOJi title more optimized |
| **Evidence AGAINST** | Discovery Search -80% YoY COULD be algorithm-level change Apple side (ưu tiên app quality signals like retention, ratings) — metadata fix alone không solve |
| **Evidence MISSING** | Chưa biết root cause Discovery Search -80% — cần ua-aso-specialist Mode A diagnostic TRƯỚC khi Mode B refine |
| **Expected Outcome** | Impression +15-30% recovery trong 4-6 tuần sau deployment (range, không point estimate). CVR impression-to-install +10-20% nếu Preview Video added |
| **Falsification** | Nếu metadata refine deploy xong 6 tuần mà Discovery Search vẫn flat → root cause là quality signals không phải metadata → shift focus sang product (rating recovery, retention fix) |
| **Channel** | ASO iOS (organic) — chọn vì align 43% actual usage + search intent high volume |
| **Confidence** | High (execution) / Medium (outcome) — metadata fix validated pattern, root cause uncertainty |
| **Test Design** | Phase 1: Mode A diagnostic (1-2 tuần) → identify root cause. Phase 2: Mode B refine (2 tuần). Phase 3: Monitor 4-6 tuần post-deploy. A/B subtitle variant cuối cùng 2 tuần. |

### 5.2 P0 — Google UAC Creative Falsification Test

| Element | Content |
|---------|---------|
| **Signal** | Leader MKT hypothesized "Life Tools > Learning" for JP. Research 15/04 finding suggests Learning fits better. Hypothesis needs empirical test ở paid channel scale. |
| **Mechanism** | Creative message tests hypothesis: CVR + D7 retention per variant reveals which positioning actually resonates with paid audience. Google UAC = large audience, fast signal. |
| **Evidence FOR (Learning win)** | Dict 43% usage + Study 11% = 54% of behavior; brand recognition Vietnamese learner community; research 15/04 evidence |
| **Evidence AGAINST (Life could win)** | Leader MKT intuition; foreigner JP population growing +9.5% YoY; OCR use case externally validated (Reddit/GaijinPot); new audience expansion potential |
| **Evidence MISSING** | Actual paid audience response to Life positioning — never tested |
| **Expected Outcome** | 3 variants: Dict-led (baseline), Learning Companion (recommended), Life/OCR-led (falsification). Expected Learning CVR ≥ Dict AND D7 ≥ Life. If Life wins clearly, positioning hypothesis wrong. |
| **Falsification** | Nếu Life variant win CVR ≥20% AND D7 retention ≥ Learning variant after 4 weeks with statistical significance → **research hypothesis wrong, reopen positioning discussion**. Nếu no clear winner → keep Layer strategy with message discipline |
| **Channel** | Google UAC — chọn vì: (1) high volume fast signal, (2) creative-level tracking, (3) CPI already tracked baseline |
| **Confidence** | Medium (test design solid, outcome genuinely uncertain — which is the point) |
| **Test Design** | 4 weeks equal budget split 3 variants. Minimum 1,000 installs per variant. Metrics: CTR, CVR, CPI, D7 retention. Decision rule as above. Secondary metric: qualitative rating of in-creative appeal (post-test user survey optional) |

### 5.3 P0 — Discovery Search -80% Adr Diagnostic

| Element | Content |
|---------|---------|
| **Signal** | Discovery Search Term impressions Adr -80% YoY (T7-T12/2025 vs 2024). Organic -50% YoY overall. Cause UNKNOWN. |
| **Mechanism** | Possible causes: (a) Google Play algorithm change prioritize app quality signals, (b) competitor metadata attack taking keyword share, (c) Mazii quality signal decay (rating drops, retention drops), (d) institutional data artifact, (e) cannibalization by paid scale |
| **Evidence FOR (metadata)** | ASO Score Adr 52/100 room for improvement |
| **Evidence FOR (quality)** | Ratings 4.69★ high but Reviews complaint "quảng cáo nhiều" 13%; D7-D30 Adr data gap |
| **Evidence FOR (competitor)** | Migii/Todaii scale comparable to Mazii 2025 |
| **Evidence MISSING** | Root cause — này là diagnostic output |
| **Expected Outcome** | Diagnostic report output: root cause identified + recommended fix path (metadata refine vs quality recovery vs competitor response vs combo) |
| **Falsification** | Nếu 3 weeks diagnostic vẫn không identify được root cause → escalate external (ask Apple/Google Support, benchmark vs competitors) |
| **Channel** | ASO Android (organic) — chọn vì highest leverage per organic decay |
| **Confidence** | N/A (diagnostic activity, not execution) |
| **Test Design** | ua-aso-specialist Mode A 1-2 tuần: (1) keyword share analysis vs competitors, (2) quality signal audit (ratings trend, review sentiment, retention proxy), (3) algorithm change research, (4) metadata diagnostic. Output feed into Mode B plan |

### 5.4 P0 — per-monet JP Monetization Drill

| Element | Content |
|---------|---------|
| **Signal** | Me/Re excl Admob ~20% T12/2025 (high). FO count Q2 peak 3,694 → Q4 trough 2,140 = -42% decay. CR Tổng 10.6% T5/25 → 5.7% Q4 avg. Admob share drop 47% → 41% (structural shift toward user-paid). |
| **Mechanism** | Revenue decay có thể do: (a) paid user quality drop (scaling ASA with low intent), (b) paywall CR issue (pricing, offer, timing), (c) subscription churn/renewal, (d) product-value gap for high-intent users |
| **Evidence FOR (user quality)** | ASA CPI scaling 2x, conversion chỉ 1.3x — diminishing returns signal |
| **Evidence FOR (paywall)** | Data gap — chưa có CR per paywall variant |
| **Evidence MISSING** | Paywall CR per source, subscription renewal rate JP, ARPPU per cohort |
| **Expected Outcome** | per-monet Mode 4 (pricing review): identify JP pricing fit/misfit. Mode 2 (CR audit): identify paywall drop zones. Mode 3 (A/B test design): test pricing/offer variants. |
| **Falsification** | Nếu per-monet drill cho thấy user quality là root cause (not paywall/pricing) → solution không phải Monet, mà là UA audience quality → route back ua-leader |
| **Channel** | Monetization (in-app conversion) |
| **Confidence** | Medium — mechanism có evidence partial, cần drill để confirm specifics |
| **Test Design** | per-monet-specialist full 4-mode drill, 2-3 tuần. Output: pricing review report + A/B test design for paywall variants. |

### 5.5 P1 — KOL Expat Booking Pilot (VN/ID primary)

| Element | Content |
|---------|---------|
| **Signal** | Zero JP brand campaign currently. Research 13/04 recommend VN expat KOL. Social proof channel = gap in Mazii JP strategy. |
| **Mechanism** | VN expat Validated segment = peer voice higher CR than brand ads. KOL story-based content taps into Relatedness (SDT). Authentic voice convert + reinforce brand trust. |
| **Evidence FOR** | VN social reach JP 40% proven; VN expat Mazii in JP Reviews "đồng hành" theme authentic; KOL in adjacent niche (study abroad, working in Japan VN) have engaged audiences |
| **Evidence AGAINST** | Brand equity Contender — không đủ aspirational như Dominant brand. Script quality risk if not co-authored carefully |
| **Evidence MISSING** | KOL list shortlisted (need social-booking-specialist Discovery Mode A), script variants tested |
| **Expected Outcome** | Pilot 3-5 VN KOL + 1-2 ID KOL, 4-6 tuần. Expected range: 200-800 installs per KOL (low confidence — new channel), 2-3x app store click-through vs baseline organic, cost $3-15K total pilot |
| **Falsification** | Nếu CPI effective (cost per install) >2x current Paid Ads avg AND engagement rate <1% → channel không work at current brand equity, pause. Nếu engagement good but installs <50 per KOL → audience mismatch, re-shortlist |
| **Channel** | KOL Booking (Social Proof archetype) |
| **Confidence** | Medium — channel proven adjacent markets (VN, TW), uncertain for JP context |
| **Test Design** | social-booking-specialist Mode A Discovery (1 tuần) → Mode B Evaluation scorecard (1 tuần) → Mode C Shortlist + brief + script A/B (Learning vs Life script variants) → 4-6 weeks pilot. UTM tracking mandatory. |

### 5.6 P1 — Meta Ads Retargeting (VN expat)

| Element | Content |
|---------|---------|
| **Signal** | VN expat = 40-50% user base. CR decay (10.6% → 5.7%). FO count -42%. Lapsed users = large retargeting pool. |
| **Mechanism** | Retargeting installed-inactive + lapsed Subscribers với Learning Companion + "đồng hành" message → re-activate → convert. Validated segment respond to familiarity + emotional frame. |
| **Evidence FOR** | Meta retargeting industry validated for app re-engagement; VN expat emotionally engaged per reviews |
| **Evidence AGAINST** | Tracking attribution complexity (iOS ATT, Android privacy) |
| **Evidence MISSING** | Current Meta retargeting performance JP (if any) — baseline TBD |
| **Expected Outcome** | Re-engage lapsed pool 5-10% reactivation rate. Convert 1-2% of reactivated to Paid. |
| **Falsification** | Nếu reactivation <2% and Paid conversion <0.5% after 4 weeks → mechanism weak, pause |
| **Channel** | Meta retargeting (Familiarity archetype) |
| **Confidence** | Medium |
| **Test Design** | 4 weeks pilot retargeting pool (installed-inactive 30d+). Creative A/B: emotional "đồng hành" vs functional feature. Metric: reactivation rate, Paid conversion, CPI reactivation. |

### 5.7 P1 — In-app MKT Retention Content Calendar

| Element | Content |
|---------|---------|
| **Signal** | FO -42% H2/25. D7-D30 retention JP data gap. Push open rate data gap. Session frequency decay likely. |
| **Mechanism** | Push + banner align Learning Companion messaging → reinforce positioning per interaction → tăng session frequency → tăng D7+ retention → tăng CR Subscribe. |
| **Evidence FOR** | Per-iam-specialist standard practice retention; aligned messaging validated approach |
| **Evidence AGAINST** | Push fatigue risk nếu daily cap không disciplined |
| **Evidence MISSING** | Current push open rate baseline, push frequency current |
| **Expected Outcome** | Weekly push Learning Companion → open rate 10-15%, +5% D7 retention mục tiêu |
| **Falsification** | Nếu push volume tăng mà open rate <5% → message không resonate, revise frame. Nếu D7 not improve after 4 weeks → push alone insufficient, need product intervention |
| **Channel** | In-app MKT (Familiarity archetype) |
| **Confidence** | Medium |
| **Test Design** | per-iam-specialist Mode 1 content calendar 4 weeks. Push A/B: Learning frame vs Life frame. Suppress rules applied (max 3 push/week). Metric: open rate, session frequency, D7 retention delta. |

### 5.8 P2 — TikTok Ads Experiment

| Element | Content |
|---------|---------|
| **Signal** | JP foreigner population young demographic (20-39 dominant). TikTok JP growing. Channel unexplored by Mazii. |
| **Mechanism** | Native-style video ads on TikTok reach young expat — potential low CPI for small-volume acquisition |
| **Evidence FOR** | TikTok growing globally, young demo fit |
| **Evidence AGAINST** | Team less experience, creative format different, attribution complex |
| **Evidence MISSING** | TikTok Mazii performance any market — baseline TBD |
| **Expected Outcome** | Pilot $1-2K 4 weeks. Target CPI within 1.5x Google UAC baseline. |
| **Falsification** | Nếu CPI >2x Google UAC after $1K spend → pause, revisit 6M |
| **Channel** | TikTok Ads (Exposure archetype) |
| **Confidence** | Low |
| **Test Design** | ua-paid-ads-specialist small pilot. Creative native-style VN expat story. 4 weeks. |

### 5.9 P2 — Community Activation (test)

| Element | Content |
|---------|---------|
| **Signal** | Community pages exist (99K views, 11K users, 0.8% — small but present). Relatedness (SDT) currently weak. |
| **Mechanism** | Active moderation + weekly VN expat spotlight → engagement increase → relatedness satisfied → retention + advocacy compound |
| **Evidence FOR** | SDT academic validation, VN expat community proven engaged in VN source |
| **Evidence AGAINST** | Moderation resource cost, slow ROI |
| **Evidence MISSING** | Current community engagement baseline, moderation capacity |
| **Expected Outcome** | 4 weeks test: community engagement +30%, user participants +15% |
| **Falsification** | Nếu engagement không tăng after 4 weeks moderation → channel weak fit Mazii JP |
| **Channel** | Community (Familiarity + Social Proof hybrid) |
| **Confidence** | Low |
| **Test Design** | Minimal-cost 4-week pilot, designated moderator, weekly content post, measure engagement delta |

---

## Bước 6 — Dependencies & Sequencing

### 6.1 Critical path Q2/2026

```
T4/2026 (April late - week 3-4):
├─ P0: ua-aso-specialist Mode A diagnostic Discovery Search -80% Adr
├─ P0: per-monet-specialist JP Me/Re review + CR audit + Mode 2
├─ P0: Copywriter refine all listings (VN/EN/JP/TW/ID) based on Key Message Brief
└─ P1: social-booking-specialist Mode A Discovery KOL Expat

T5/2026 (May):
├─ P0: ua-aso-specialist Mode B metadata deploy (depends on Mode A result)
├─ P0: ua-paid-ads-specialist Google UAC creative A/B 4 weeks (Learning vs Life vs Dict — falsification)
├─ P0: per-monet-specialist A/B test design deploy (Firebase Remote Config)
├─ P1: Meta retargeting creative pilot
├─ P1: social-booking-specialist Mode B-C KOL shortlist + brief + script A/B
└─ P1: per-iam-specialist content calendar push + banner Learning Companion frame

T6/2026 (June):
├─ P0: Google UAC A/B results → DECISION hero feature for scale (or reopen positioning)
├─ P1: KOL pilot execution 4-6 weeks
├─ P1: Meta retargeting Creative A/B results
├─ P1: per-iam push A/B results
├─ P2: TikTok Ads pilot (small budget)
└─ P2: Community activation pilot

Milestone T6/2026 end:
├─ ASO Mode A+B complete, deployed 4-6 tuần
├─ Organic Adr trend: improvement OR confirm root cause is quality signals not metadata
├─ Monet drill complete, pricing/paywall A/B live
├─ Hero feature decided based on Google UAC A/B
├─ KOL pilot results: scale or pause
└─ Quarterly review T7 beginning

T7/2026 (early July — quarterly review):
├─ Performance assessment against Bước 1 objectives
├─ Adjust Q3 plan based on evidence
└─ Go/no-go decision on scaling Option C vs revisiting positioning (nếu Life won Google UAC)
```

### 6.2 Dependencies map

```
ASO Mode A diagnostic ──→ ASO Mode B deploy
                       ╲
                        ↓
                 ASO A/B subtitle test

Google UAC A/B ──→ Hero feature decision ──→ ASO Mode B hero alignment (if needed)
                                          ╲
                                           ↓
                                    Scale Paid creative + KOL script direction

per-monet drill ──→ Pricing/Paywall A/B ──→ In-app offer campaign design
                                          ╲
                                           ↓
                                    per-iam sale camp brief

Copywriter refine ──→ ASO metadata + Paid creative + KOL script + In-app message

social-booking Mode A ──→ Mode B evaluate ──→ Mode C shortlist ──→ KOL pilot execution
```

### 6.3 Resource contention

| Resource | Contention | Resolution |
|----------|------------|------------|
| Copywriter capacity | 5 listings + ASO + Paid creative + KOL script + In-app message + paywall copy = high load | Prioritize: ASO + Paid creative first (P0), KOL script + paywall second (P1), in-app message third |
| ua-paid-ads-specialist | Google UAC A/B + Meta retargeting + TikTok experiment + ASA monitoring | Sequence: UAC A/B primary focus 4 tuần; Meta retargeting secondary parallel; TikTok only after UAC decision |
| ua-aso-specialist | Mode A (1-2 tuần) + Mode B (2-3 tuần) + ongoing monitoring | Sequential A → B, not parallel |
| per-monet-specialist | 4-mode drill requires deep focus | Dedicated 2-3 tuần T5 |

---

## Bước 7 — Budget Allocation Framework

**Note: No specific JP Q2 budget given in KB — propose framework cho Leader MKT decide.**

### 7.1 Budget discipline principles

- **Không scale Paid Ads >15% QoQ** khi CPI chưa optimize (ASA peak 11,437 T12/25 still fresh memory)
- **Budget pilot allowance**: P2 experiments (TikTok, Community) = max 5% total JP budget
- **Commit vs test separation**: P0/P1 = committed budget, P2 = test budget (cap clear)

### 7.2 Proposed allocation ratio Q2/2026

| Bucket | % of JP total marketing spend | Rationale |
|--------|-------------------------------|-----------|
| Defensive Paid Ads (ASA Brand + Dict core) | 30-40% | Biggest existing spend, defensive priority |
| Paid Ads test & acquisition (Google UAC A/B, Meta retargeting + prospecting) | 25-35% | Test critical hero + scale validated audience |
| ASO rework (internal cost, attributed) | 5% | Low-cost high-leverage organic |
| KOL Expat Booking pilot | 5-10% | Test channel value, small to prove |
| In-app MKT + per-monet drill | 5% (tools/A/B infra) | Retention/conversion levers |
| TikTok + Community test | 3-5% | Learning investment |
| Reserve (unexpected) | 10-15% | Discipline buffer |

### 7.3 Me/Re target

Current JP Me/Re excl Admob ~20%. Target Q2: reduce to ≤18%. Mechanism:
- Hold scale (no aggressive expansion until per-monet optimizes)
- Improve conversion rate through paywall/pricing A/B  
- Improve ASO organic (reduce paid dependency)

---

## Bước 8 — Success Criteria & Review Cadence

### 8.1 Leading indicators (weekly check)

| Metric | Target direction Q2 | Review frequency |
|--------|---------------------|------------------|
| ASO impression (both platforms) | Stabilize or recover | Weekly |
| ASA CPI weekly | No >10% spike WoW | Weekly |
| Google UAC A/B variant performance | Accumulate sample ≥1000 installs/variant | Weekly |
| Meta retargeting reactivation rate | Baseline establish then optimize | Bi-weekly |
| Push open rate | Baseline then >10% | Weekly |
| per-monet A/B paywall | Statistical significance collection | Bi-weekly |

### 8.2 Lagging indicators (monthly + quarterly)

| Metric | T4 check | T5 check | T6 check (quarterly) |
|--------|----------|----------|----------------------|
| Adr Organic installs | Baseline | Trend direction | Recovery status vs T3/2026 baseline |
| iOS Organic installs | Baseline | Trend | Recovery status |
| Market share DL % | N/A | Interim | Hold ≥18% |
| Me/Re excl Admob | Current ~20% | Trend | Reduce ≤18% |
| CR Tổng | Current 5-6% | Trend | Improve ≥7% |
| Brand recall (if survey deploy) | N/A | Baseline survey | Measure delta |

### 8.3 Decision gates

| Gate | Timing | Decision criteria |
|------|--------|-------------------|
| **Gate 1: Hero feature** | End T5 (Google UAC A/B 4 weeks done) | Learning wins → scale. Dict wins → keep single-hero. Life wins → REOPEN positioning (falsification triggered) |
| **Gate 2: ASO root cause** | End T4 (Mode A done) | Metadata cause → Mode B deploy. Quality signal cause → route Product. Competitor → strengthen messaging + ASA defense |
| **Gate 3: KOL pilot** | End T6 (pilot done) | Effective CPI within 1.5x Paid avg → scale. Not → pause, revisit with different KOL tier |
| **Gate 4: per-monet results** | End T5 | Pricing/paywall fix validated → deploy. Root cause elsewhere → route back UA (audience quality) |
| **Gate 5: Quarterly review** | Start T7 | Assess all gates, adjust Q3 scope. Confirm or revise Option C direction. |

---

## Bước 9 — Handoff Briefs (Key Message embed mandatory)

Per SOP Mode C, mỗi handoff brief embed Key Message Brief từ positioning-jp.md + report 15/04:

### 9.1 → ua-aso-specialist

**Input:**
- positioning-jp.md section "Key truyền thông" (revised 15/04)
- Report `jp_brand_20260415_positioning-strategy-revised.md` Bước 6 Key Message Brief VN/EN/JP/TW/ID
- This action plan Bước 5.1 (ASO iOS) + 5.3 (Diagnostic)

**Key message embed:**
- ASO subtitle: functional "Dictionary + JLPT prep + Learning tools" (EN) / "日本語辞書 × 学習" (JP) / balanced Dict+Learning (VN/TW/ID)
- Description hook: lead với Dictionary functional, expand to Learning Companion ecosystem

**Deliverables:**
1. Mode A diagnostic report (1-2 tuần) — root cause Discovery Search -80% Adr
2. Mode B deployment plan (2 tuần) — metadata refine per platform per listing
3. A/B test design for subtitle (2 tuần execution) — Dict-only vs Dict+Learning combo

**Timeline:** T4 weeks 3-4 Mode A, T5 Mode B, T5-T6 monitor

### 9.2 → ua-paid-ads-specialist

**Input:**
- Report Bước 6 Key Message Brief
- This action plan Bước 5.2 (Google UAC falsification) + 5.6 (Meta retargeting) + 5.8 (TikTok)

**Key message embed:**
- Google UAC 3 variants:
  - Dict-led: "Best Japanese dictionary — 170K words, instant lookup"
  - **Learning Companion (recommended)**: "Your Japanese Companion — Dictionary + JLPT Prep + Learning Tools in One"
  - Life-led (falsification): "Your Japan Life Tool — Scan, Translate, Navigate"
- Meta retargeting VN: "Mazii — đồng hành cùng bạn ở Nhật" emotional frame
- Meta prospecting EN: "Japanese doesn't have to be hard" (EN catch-all)

**Deliverables:**
1. Google UAC A/B 3-variant deploy (T5), 4 weeks run
2. Meta retargeting creative pilot (T5), 4 weeks
3. Small TikTok pilot (T6), 4 weeks
4. ASA defense monitoring (ongoing T4-T6)
5. A/B results report + hero feature decision recommendation (end T5)

**Timeline:** T5 deploy, T5-T6 run, end T6 decision report

### 9.3 → social-booking-specialist

**Input:**
- Report Bước 6 Key Message Brief (VN + ID listings)
- This action plan Bước 5.5 (KOL pilot)
- Research 13/04 foreigners-in-japan (HVU segments)

**Key message embed (script direction):**
- Core talking point VN: "Mazii giúp mình từ lúc sang Nhật — tra từ, học JLPT để lên lương, đồng hành cuộc sống ở đây"
- Core talking point ID: "Mazii bantu gue dari waktu datang Jepang — cari kata, belajar JLPT, companion di Jepang"
- Scripts NOT allowed: "Mazii survival tool", "Mazii for OCR/camera translation hero"
- Story angle: Specific daily life scenarios (doctor visit, work Japanese, JLPT prep, interview) grounded in Learning value

**Deliverables:**
1. Mode A Discovery VN + ID expat KOL in Japan (1 tuần) — list 15-20 candidates
2. Mode B Evaluation scorecard 100-point (1 tuần) — shortlist top 5-7
3. Mode C Shortlist + brief + script A/B variants (1 tuần) — co-author với Copywriter
4. KOL pilot execution 4-6 tuần với UTM tracking
5. Post-pilot results report (script A/B + overall performance)

**Timeline:** T4 Mode A-B, T5 Mode C + launch, T5-T6 execution, end T6 results

**Script A/B test:** Learning Companion script vs Life context script — measure engagement, App Store CTR, installs

### 9.4 → per-monet-specialist

**Input:**
- Report Bước 6 Key Message Brief (In-app sub-messages, proof points)
- This action plan Bước 5.4 (Monet drill)
- KB insights/jp.md signals (Me/Re ~20%, FO -42%, CR decay, Admob 41% share)

**Key message embed (paywall copy direction):**
- Paywall headline direction: Learning Companion proof points (500 JLPT mock tests, 170K+ words, unlimited lookup)
- NOT pitch as "Life tool upgrade" or "Premium survival features"
- Emotional frame available: "Upgrade để đồng hành sâu hơn" (VN), "Commit to your Japanese journey" (EN)

**Deliverables:**
1. Mode 4 Pricing Review JP — evaluate current pricing psychology, fit with segment WTP
2. Mode 2 CR Audit — paywall CR drop zones identification
3. Mode 3 A/B Test Design — paywall variants (layout, pricing display, offer, CTA)
4. Subscription quality analysis — renewal rate, ARPPU per cohort
5. Handoff brief to per-iam-specialist for any sale camp (if offer-led action triggered)

**Timeline:** T5 full drill (2-3 tuần), end T5 results + A/B design ready for T6 deployment

### 9.5 → per-iam-specialist

**Input:**
- Report Bước 6 Key Message Brief (In-app sub-messages)
- This action plan Bước 5.7 (Content calendar push)
- per-monet-specialist output (if sale camp triggered)

**Key message embed (push/banner copy direction):**
- Learning Companion retention message: "Bạn đã không tra từ 7 ngày — trở lại với Mazii"
- Life context use (OK as specific scenarios): "Mùa thi JLPT gần tới — ôn cùng Mazii"
- NOT as category: Avoid "Survive Japan with Mazii" framing
- JLPT seasonal push (T6-T7 peak) align Learning Companion with study urgency

**Deliverables:**
1. Mode 1 Content calendar T5-T6 (push + banner weekly plan) apply daily cap + suppression rules
2. Push A/B: Learning frame vs Life frame variants — measure open rate + D7 impact
3. Mode 3 Retention analysis D7-D30 (currently data gap) — baseline + improvement target
4. (If triggered) Mode 2 Sale camp distribution plan from per-monet handoff

**Timeline:** T5 deploy calendar, T5-T6 execute + measure, end T6 A/B results

### 9.6 → Copywriter

**Input:** Full Report Bước 6 Key Message Brief + tone/voice constraints

**Deliverables:**
1. Refined copy per listing VN/EN/JP/TW/ID (title + subtitle + description hook + promotional text)
2. ≥3 hero feature variants per listing for A/B test readiness (Dict-led, Learning-combo-led, JLPT-seasonal-led)
3. Google UAC creative copy 3 variants (for falsification test)
4. Meta retargeting creative copy (VN emotional, EN functional)
5. KOL script variants (Learning vs Life frame) co-author với social-booking-specialist
6. Paywall copy variants co-author với per-monet-specialist
7. Push/banner copy template per scenario co-author với per-iam-specialist

**Timeline:** T4-T5 (2 weeks load-heavy), ongoing support T5-T6

**Constraint:** Feature hero = A/B TEST variable. Prepare variants, không assume winner. Key Message Brief anti-messages mandatory avoid.

### 9.7 → em-thu-ky

**Deliverables:**
1. Update KB `knowledge-base/actions/JP/brand.md` — create action tracking entries per P0/P1 deliverables
2. Archive strategy cũ "Defense & Monet + Life Tools" reasoning trong `proposals/JP/Brand/Rejected/`
3. Track quarterly review milestones T7/2026
4. Log all A/B test results into `knowledge-base/insights/jp.md` as learnings

---

## Bước 10 — Anti-Rationalization Self-Check

| # | Nguyên tắc | Check |
|---|-----------|-------|
| 1 | Sequence (Observe → Analyze → Conclude → Recommend) | ✅ Actions derive từ signals (research 15/04 behavior) + psychology filter (3 layers), không reverse-engineered |
| 2 | Evidence Chain complete | ✅ Mỗi P0/P1 action (5.1-5.9) có Signal/Mechanism/FOR/AGAINST/MISSING/Outcome/Falsification/Channel/Confidence/Test Design |
| 3 | Falsifiability | ✅ Per action có clear falsification condition. Notable: Google UAC A/B có falsification cho cả positioning hypothesis (nếu Life wins → reopen) |
| 4 | Mechanism specific | ✅ Mỗi action có WHY work specific to context, không generic |
| 5 | No labels for action derivation | ✅ Không dùng "Contender → do X". Actions derive từ psychology assessment + evidence |
| 6 | Alternatives (≥2 options per decision) | 🟡 Action level chỉ chọn 1 execution per channel — nhưng A/B variants within action provide alternatives |

**Bonus self-checks cho Mode C specific:**

- ✅ Evidence-based psychology assessment per segment (3.1)
- ✅ Barrier-mechanism match (channel filter Bước 3)
- ✅ Capability realistic (Bước 3.3 flagged Social JP native FAIL Q2 do capability gap)
- ✅ Mechanism validated or flagged hypothesis (KOL pilot = hypothesis với test design)
- ✅ Multi-segment accounted — không 1 channel strategy cho cả JP
- ✅ Innovation proposals have test design (Community activation, TikTok = explicit test design)
- ✅ Downstream channels measured correctly (Social cross-market = leading indicator, không direct conversion)

**Red flag check:**
- Có pre-commit decision nào không? → Không. Google UAC A/B cho Life variant fair chance → nếu win → reopen positioning.
- Confirmation bias favor Layer strategy? → Mitigated bằng falsification design cho hero feature test.
- Overreach? → Không tự drill monet (→ per-monet), không tự design flow (→ per-funnel future), không tự audit paid creative history (→ ua-paid-ads Mode B).

---

## Kết luận cho Leader MKT

### Đây là bản "Làm thế nào" sau khi anh approve "Làm gì và tại sao"

- **Positioning strategy** = Option C Layered Learning Companion (approved via Mode B report 15/04)
- **Action plan** = This report (Mode C) — 5 P0 + 4 P1 + 2 P2 actions across 10 channels
- **Critical path** = ASO diagnostic + metadata refine → Paid A/B falsification → Monet drill → KOL pilot + In-app retention

### 4 decision gates anh sẽ gặp trong Q2

1. **End T4 (Gate 2)**: ASO root cause identified → decide metadata deploy vs product route
2. **End T5 (Gate 1)**: Google UAC A/B results → decide hero feature OR reopen positioning (nếu Life wins)
3. **End T5 (Gate 4)**: per-monet drill results → decide pricing/paywall A/B scope
4. **End T6 (Gate 3)**: KOL pilot results → decide scale vs pause
5. **Start T7 (Gate 5)**: Quarterly review → Q3 plan adjustment

### Success definition Q2/2026

- Dominant: Adr Organic trend stop decay (không tiếp tục giảm), preferably recover
- Defensive: Share ≥18% hold
- Efficiency: Me/Re excl Admob ≤18%
- Learning: Hero feature decision made evidence-based (not intuition)
- Channel: KOL channel proven or paused definitively
- Foundation: Monet lever identified cho Q3 scale

### Không commit Q2 (flagged for future)

- Chinese/Korean/Nepalese expansion (Q3 research initiative)
- JP native social channel (Q3+ if brand equity grow)
- Product life-context features (6M+ roadmap)
- Positioning full rebrand (rejected per Option B)

---

## Nguồn dữ liệu

**Strategy chain:**
- `Reports/Brand/jp_brand_all_20260415_positioning-strategy-revised.md` (Mode B — parent)
- `Reports/Research/jp_research_all_20260415_mazii-user-segment-intent.md` (research primary)
- `Reports/Research/jp_research_all_20260413_foreigners-in-japan.md` (research foundation)

**KB:**
- `knowledge-base/strategy/positioning-jp.md` (current positioning)
- `knowledge-base/strategy/positioning-global.md` (cross-market context)
- `knowledge-base/insights/jp.md` (signals + metrics)

**Skill references:**
- `.claude/skills/strategic-consultant/references/strategic-methodology.md`
- `.claude/skills/strategic-consultant/references/anti-rationalization-checklist.md`
- `.claude/skills/strategic-consultant/references/channel-strategy-principles.md`
- `.claude/skills/strategic-consultant/references/feature-positioning-framework.md`

**Reference format:**
- `Reports/Brand/id_brand_all_20260414_positioning-strategy-key-message.md` (Mode B Brand template)
