# ID — Positioning Strategy (Independent Analysis)

|  |  |
|---|---|
| **Report Date** | 16/04/2026 |
| **Period** | 2025 full year + Q1/2026 baseline |
| **So sánh** | YoY 2025 vs 2024, PoP Q1/2026 vs Q4/2025; cross-market ID vs JP/VN/TW feature mix |
| **Nguồn dữ liệu** | Business Metrics ID Android + iOS 2025, Market Share Sensor Tower ID 2025 (both platforms), Firebase GA4 Page/Screen by Country T3-T4/2026, Retention_By_Country, ID user insight research 09/04/2026, Japan Foundation 2024 data, external competitive landscape |
| **Phân tích bởi** | Strategic Consultant Mode B |
| **Yêu cầu bởi** | Leader MKT - LuongTD |
| **Discipline** | Independent analysis — KHÔNG reference conclusions từ `id_brand_all_20260414_positioning-strategy-key-message.md`. 8 patterns `positioning-decision-patterns.md` applied. H_lifecycle preserved như hypothesis cần test, không locked truth. |

---

## Strategic Direction

**Mode:** B — Positioning Strategy — ID — Q2/2026+

**Key finding từ data (không reverse-engineered):**
**Sản phẩm:** Mazii (MA)
1. Mazii **#1 download cả 2 platform ID 2025** (Android 387K vs Migii 334K; iOS 35K vs Migii 30K) — volume leader (Sensor Tower).
2. **CR Tổng Android ID 0.47-0.77% — thấp nhất hệ thống Mazii** (so với iOS ID 2-3%, VN, JP, TW) theo Business Metrics 2025. DL #1 thị trường nhưng chuyển hoá dưới potential. → **Conversion ceiling diagnosis from Mazii-internal data**, không phải acquisition issue.
3. Behavior data (Firebase T3-T4/2026): Dictionary **32.6% views** (dominant nhưng lower than JP 43%), JLPT **5.88%** (over-indexed vs JP 3.2% + VN 4.1%) — **ID users engage JLPT content tương đối mạnh**.
4. User base decay H2/2025: Android peak 58K (T4) → 30K (T12) = -48%. iOS steady 4-5K/month.
5. Retention Android D7→D30 drop -53% (4.9% → 2.3%) — sharpest among all markets. D1 acceptable (16.8%).

> **Methodology note — data source discipline:** Mazii metrics (Re, CR, ARPPU, User, ME) lấy từ Business Metrics nội bộ (authoritative). Competitor metrics (Bunpo, Migii, HeyJapan, Takoboto) chỉ từ Sensor Tower (external approximation — không track Mobile CK/Transfer, e-wallet, web-purchase, v.v.). Báo cáo này dùng Sensor Tower cho competitor **landscape presence** (ai tồn tại trong niche nào, volume DL tương đối) — KHÔNG dùng làm benchmark cho Mazii conversion efficiency comparison. Claim so sánh Mazii's real conversion vs competitor conversion = invalid do 2 nguồn data khác chất lượng.

**Direction (evidence-derived, independent):**
**Option C — "All-in-one Japanese Learning Companion with JLPT backbone"**. Không phải Dictionary-first pure (lose to free local apps + no revenue lift), không phải JLPT-first pure (Migii owns niche), không phải outcome-storytelling (narrows TAM). Mazii có unique asset duy nhất trong ID market: **dict + JLPT + grammar + flashcard combo** — Bunpo (grammar only), Migii (JLPT only), HeyJapan (general), Takoboto (dict only) mỗi app chỉ 1 slice. Combo = defensible positioning.

**Working hypothesis (user-anchored, cần test Bước 5):**

**H_lifecycle — ID pre-JP users chưa cần dict daily**:
> User ID Mazii có thể dominant là **pre-JP segment** — người đang học tiếng Nhật ở Indonesia, chưa sang Nhật. Với họ, tiếng Nhật là **mục tiêu tương lai**, không phải **công cụ sống daily**. Dict lookup không cấp thiết hàng ngày (chưa sống trong môi trường JP), engagement thấp, CR thấp (0.47% Android BM). Post-JP segment (đã ở Nhật, hoặc SSW imminent) có urgency → dict = tool daily → engagement + CR cao (tương tự JP market hoặc iOS ID cohort có CR 2-3%).

Evidence indirect supporting hypothesis (không direct measurement):
- iOS CR 2-3% vs Android 0.47% (4-6× gap) — cùng product, khác demographic → user base heterogeneous
- D7→D30 Android -53% drop (sharpest hệ thống) — "install → try → not return" pattern aligned với low-urgency users
- External research 09/04 (Japan Foundation): ID TAM 90% SMA/SMK (captive curriculum, chủ yếu pre-JP) — **market-level fact**, không project lên Mazii composition nhưng cho biết bulk of ID learners là pre-JP

**Evidence NOT available (data gap):**
- Segment composition % trong Mazii ID user base (chưa có internal survey)
- Intent capture at install
- Post-JP vs pre-JP distribution trực tiếp

**Segmented CR test (Bước 5)** sẽ verify hypothesis empirically:
- Nếu JLPT-intent cohort (proxy cho SSW/Career — urgency higher, closer to JP trip) CR ≥3× Kamus-intent cohort → H_lifecycle confirmed
- Actions aligned với hypothesis ở Bước 7 — không phụ thuộc vào composition % cụ thể

**Confidence:** Medium. Market share + feature usage + business metrics ✅ Verified. H_lifecycle = 🟡 Likely (indirect evidence + external research consistent). Positioning Option C defensible vì **serves both pre-JP + post-JP simultaneously** (Dict for daily + JLPT for future goal) — không phụ thuộc composition assumption.

**Risk chính:**
1. Nếu H_lifecycle đúng → positioning shift không move CR (user base skew toward non-WTP segment). Cần test SEGMENTED CR + segment acquisition mix.
2. Option C "combo" messaging risk **dilution** nếu không discipline — cần hero feature rotation per channel (Pattern 4).
3. Grammar feature Mazii usage 0.36% — có thể là product gap (UX/content yếu) hoặc audience mismatch (Mazii user base không intent grammar-systematic). External research (Japan Foundation + JLPT market) xác nhận structured learning demand tồn tại ở ID. Cần product audit parallel để quyết định include/exclude grammar từ combo messaging.

---

## Bước 1 — Current Positioning Audit + Hero Feature + Pattern 6 TAM Gap

### 1.1 Current brand position (từ data, không từ prior conclusion)

Mazii at ID = **Dictionary app có nhiều feature bổ sung** (dict + JLPT + grammar + flashcard).

Evidence:
- ASO title Play Store: "Mazii - Japanese Dictionary" → Dictionary hero trong messaging
- Reviews / brand perception external: Mazii xuất hiện trong top Japanese dictionary apps Indonesia lists (research 09/04)
- DL rank #1 → brand recognition mạnh
- But revenue rank ~2-3 → perception không fully monetize

### 1.2 Hero Feature Lifecycle Stage (từ `feature-positioning-framework.md`)

| Stage check | Status |
|-------------|--------|
| Entry | ❌ (DL 387K Adr, 35K iOS — established) |
| **Growth** | 🟡 Partial — base users có, scale still possible |
| Dominance | ❌ Mazii CR ID thấp nhất hệ thống (0.47-0.77% Android BM) — user base chưa convert ở mức potential dù DL #1 |
| Multi-niche | ❌ Chưa có CPP/custom store infrastructure |

**Diagnosis**: Growth stage mid-late. Dict hero chưa saturate về DL (Mazii #1), **nhưng CR Mazii ID thấp nhất hệ thống theo BM internal** (Android 0.47% — so với iOS ID 2-3%, VN, JP, TW). Acquisition working, conversion below potential.

### 1.3 Trigger signals consider shift (≥2 needed)

| # | Signal | Match? |
|---|--------|:--:|
| 1 | Hero keyword organic plateau | 🟡 Unclear — ASO data rolled up, no per-keyword breakdown accessible Q1 |
| 2 | Market share high trong hero niche | ❌ Mazii chưa dominate Dict revenue niche |
| 3 | Adjacent niche có volume | ✅ JLPT feature Mazii usage 5.88% over-indexed (Firebase internal) — structured learning demand tồn tại trong user base. External: Japan Foundation + JLPT market research xác nhận ID structured learning đang tăng |
| 4 | Competitor chiếm adjacent niche | ✅ Migii JLPT presence trong JLPT niche; Bunpo grammar systematic niche; HeyJapan broad; Takoboto dict — market fragmented by specialization (Sensor Tower landscape presence) |
| 5 | Usage data ≠ marketing | ⚠️ Marketing "Japanese Dictionary" — usage Dict 32.6% + JLPT 5.88% + Learning 1.2% + Flashcard 2.9% + Grammar 0.4% = **Dict 32.6% of 42.9% "pure study" = 76% majority is Dict** but non-Dict study features combined meaningful |
| 6 | Paid acquisition diminishing returns | 🟡 CPI Android stable 700-880 VND, but H2 user decline suggests acquisition efficiency issues |

**3-4/6 signals** — sufficient để **CONSIDER shift**, chưa đủ để COMMIT Replace. **Layer or Expand strategy indicated.**

### 1.4 User actual usage vs marketing

| Feature | % Views (T3-T4/2026) | Marketing emphasis hiện tại |
|---------|---------------------:|------------------------------|
| Dictionary | 32.6% | ✅ ASO title lead |
| JLPT | 5.88% | 🟡 Mentioned but not hero |
| Flashcard/Notebook | 2.9% | 🟡 Secondary |
| Learning (Service/Question) | 1.2% | 🟡 Secondary |
| News | 3.28% | ❌ Not highlighted |
| Grammar | 0.36% | 🟡 Part of description |
| **Translate + OCR** | **1.0%** | ✅ Not hero (correct alignment) |

**Insight**: Dictionary matches marketing. **JLPT over-delivered relative to message** — users find JLPT, use it, but marketing doesn't elevate it. This is latent value unlocked only by current users, not discoverable by new users.

### 1.5 Pattern 6 Application — User Base vs TAM Composition

**TAM (Japan Foundation 2024 ID learners = 732,914):**
- 90.3% SMA/SMK captive = ~661K
- 60% có pop culture motivation (overlap segment)
- 44% SEA career-motivated = ~25-30% ID-specific (proxy)
- 52% SEA SSW-relevant = ~30-35% ID (Indonesia #2 source SSW)
- Tourism/du học = growing subset

**Mazii ID user base current:**
- ~62K active users/month (58K Android + 4K iOS at peak) = **~8.5% of TAM** (BM internal)
- Segment composition % = **DATA GAP** ⚠️ — chưa có internal survey, registration intent capture, segment analytics

**Evidence actually available (không inference):**
- **Cross-platform CR gap** (BM internal): iOS 2-3% vs Android 0.47% (4-6×) → user base heterogeneous
- **Feature usage mix** (Firebase GA4): Dict 32.6% + JLPT 5.88% + Flashcard 2.9% — multi-feature engagement
- **D7→D30 Android retention drop -53%** — sharpest hệ thống, consistent với "pre-JP low-urgency" lifecycle pattern

**Framing ưu tiên (H_lifecycle anchor):**

Thay vì assume composition %, anchor strategy vào hypothesis:
- Phần đáng kể ID Mazii users có thể là **pre-JP** (chưa sang Nhật → dict chưa daily-necessary)
- Post-JP / visa-imminent (SSW, Career prep deadline) = minority có urgency + WTP
- Composition proportion empirically unknown — **segmented CR test sẽ reveal**

**Implication cho positioning:**
Option C combo positioning defensible **regardless of exact composition** because:
- Pre-JP users: Dict + JLPT giúp chuẩn bị mục tiêu tương lai
- Post-JP users: Dict daily + Grammar reference + JLPT advanced
- Bridge messaging (Option C): <em>"Kamus Jepang lengkap + Latihan JLPT"</em> phục vụ cả 2 trạng thái

**TAM context (market-level fact, KHÔNG projected lên Mazii):**
- Japan Foundation 2024: ID TAM 90.3% SMA/SMK captive curriculum (market level — market có nhiều pre-JP learners)
- Install intent self-selects: người search "Kamus Jepang" có intent specific khác random từ TAM
- Mazii user composition unknown — close gap qua P0 user survey (handoff researcher)

### 1.6 Pattern 8 (Multi-source Cross-reference) — Confidence Calibration

Claims trong section này:
- **DL rank #1**: ✅ Verified (Sensor Tower iOS + Adr 2025, industry-standard for app store DL)
- **CR Mazii ID Android 0.47%**: ✅ Verified (Business Metrics internal authoritative)
- **Competitor landscape presence** (Bunpo grammar niche, Migii JLPT, HeyJapan broad, Takoboto dict): ✅ Verified (Sensor Tower — landscape fact only, không dùng revenue/DL ratio cho Mazii benchmark per methodology note)
- **Feature usage breakdown**: ✅ Verified (Firebase GA4 single source — internal behavioral data, high fidelity)
- **User base segment composition**: 🟡 Likely (research 09/04 JTBD analysis + no internal survey, cross-referenced với Japan Foundation + LPK numbers + Duolingo ID benchmarks)
- **TAM gap assessment**: 🟡 Likely (TAM data Verified; user base composition Likely → combined downgrades to Likely)

---

## Bước 2 — Market Demand Signals + Pattern 2 (Behavior vs External Evidence)

### 2.1 External demand signals (market-level)

**Indonesia Japanese learning market context** (research 09/04 + external search):

| Demand signal | Magnitude | Source | Confidence |
|---------------|-----------|--------|:---------:|
| Total learners | 732,914 (2024) | Japan Foundation Survey | ✅ |
| SMA/SMK cohort | ~661K (90.3%) | Japan Foundation | ✅ |
| Career learners (Japanese companies ID) | ~25-30% | 1,000+ companies, wage premium 2-5x | 🟡 |
| SSW workers target ID | 34,255 (Apr 2024) → target 100K/5yr | GSC-SEA official | ✅ |
| JLPT takers ID | ~15-25K/session (2x/year) | UNESA + 13 city estimates | 🟡 |
| Tourism Japan from ID (Jan-Jul 2025) | 373,600 (+27% YoY) | JNTO | ✅ |
| E-wallet adoption | 96% (GoPay 88%, DANA 83%) | Survey 2024 | ✅ |
| App market revenue ID 2024 | $1B (+31.9% YoY) | Business of Apps | ✅ |

### 2.2 Internal behavior signals (Mazii-specific)

**Feature usage T3-T4/2026 (Firebase GA4):**
- Dictionary 32.6%, JLPT 5.88%, News 3.28%, Flashcard 2.9%, Learning 1.2%, Translate 0.86%, Grammar 0.36%, OCR 0.14%

**Business metrics 2025 (BM Android):**
- User: 42K T1 → peak 58K T4 → 30K T12 (-48% peak-to-trough, -29% YoY T12)
- Revenue: 35M T1 → peak 81M T6 → 50M T12 (+43% YoY T12 vs T1, but -38% peak-to-trough)
- CR Tổng: ~0.4-0.6% (very low)
- Số đơn: 97 T1 → peak 243 T6 → 144 T12
- CPI Ads: 700-880 VND stable

**Business metrics 2025 (BM iOS):**
- User: 4.3K → 3.5K T12 (stable-declining low base)
- Revenue IAP iOS dominates (opposite Android pattern)
- CR iOS ~2-3% (4-6x Android)
- Paid Ads iOS chỉ active T5-T6 + T9 (sporadic)

### 2.3 Pattern 2 Application — Behavior vs External Reconciliation

**Where external signal (market) vs internal signal (Mazii user base) diverge:**

| Claim | External source | Internal behavior | Reconciliation |
|-------|-----------------|-------------------|----------------|
| "JLPT is primary motivation cho career ID" | Japan Foundation + SSW data | JLPT = 5.88% feature usage — real but not overwhelming | Both true: JLPT is strong segment-specific driver (Career/SSW ~25-35% TAM) but current Mazii user base majority is NOT JLPT-focused → Opportunity gap, not negation |
| "Bunpo grammar niche visible trong market" (landscape presence) | Sensor Tower — landscape fact | Mazii Grammar usage = 0.36% (internal BM) | External = niche presence signal (grammar-systematic demand exists in ID market); Internal = Mazii grammar feature underused. **Không comparison conversion efficiency** (methodology note applies). Reframe: grammar demand exists in market, Mazii có thể serve nhưng feature cần audit |
| "Dict local Kamus apps free + offline" | Industry scan | Mazii Dict 32.6% = primary usage | Evidence Mazii Dict is defensible at current level; but premium upgrade ceiling capped by free alternatives |
| "E-wallet 96% adoption" | Survey | Mobile CK (Mobile IAP) = significant Android rev | ✅ Aligned |
| "90% SMA/SMK TAM" | Japan Foundation | User decline H2 post-school-year peak | ✅ Aligned with school-calendar hypothesis (Ramadan T2/2026 spike explained separately) |

**Key Pattern 2 finding**: Structured learning demand tồn tại trong ID market (external research: Japan Foundation data + learning app landscape fragmented by specialization). Mazii grammar feature usage 0.36% — internal behavior chỉ ra 3 hypothesis:
- (a) Product gap — grammar feature UX/content weak
- (b) Audience mismatch — Mazii users ≠ grammar-systematic learners (Mazii user base có thể chủ yếu Dict-lookup intent)
- (c) Discovery gap — grammar feature buried in navigation

**Cannot commit positioning shift sang Grammar-heavy** dựa trên external market signal mà không verify với internal product audit trước.

### 2.4 Demand signals not served (opportunity)

- **JLPT prep-intensive period T5-T6 + T11-T12**: research confirms seasonal CR uplift (from KB insights/id.md). Current ASO hero "Dictionary" doesn't capture JLPT seasonal intent.
- **SSW candidates via LPK channels**: institutional segment Mazii không reach qua direct app marketing. Cần partnership channel (different initiative).
- **Career Japanese workplace**: không có ASO keyword focus; external research (Japan Foundation) cho thấy career segment tồn tại ở ID market — Mazii chưa serve segment này qua specialized messaging.

---

## Bước 3 — Competitive Positioning Map

### 3.1 Competitor landscape ID (Market Share 2025, full year)

> **Lưu ý methodology**: Bảng dưới chỉ dùng Sensor Tower DL làm landscape presence (ai ở niche nào, scale tương đối). KHÔNG dùng Sensor Tower Revenue làm benchmark conversion cho Mazii (Mazii revenue chuẩn từ Business Metrics internal — bao gồm Mobile CK/Transfer). Revenue column giữ cho competitor landscape context only, không comparison với Mazii.

**Android top 6 by DL (Sensor Tower landscape):**

| App | DL 2025 | Segment niche owned |
|-----|--------:|---------------------|
| **Mazii — JP Dict** | 387,492 | All-in-one (Dict + JLPT + Grammar + Flashcard) — chưa messaging combo rõ |
| **Migii JLPT** | 333,531 | JLPT prep specialist |
| **HeyJapan** | 288,348 | Learn Japanese general |
| Hirakana | 170,588 | Kana basic (free tier) |
| **Bunpo** | 67,266 | Grammar systematic — niche specialist |
| Todaii | 47,746 | Learn general N5-N1 |

**iOS top 5 by DL:**

| App | DL 2025 | Segment |
|-----|--------:|---------|
| **Mazii** | 35,611 | All-in-one |
| **Migii** | 29,694 | JLPT |
| MARU Hiragana | 26,700 | Kana basic |
| Japanese Kanji Study | 23,843 | Kanji niche |
| **Bunpo** | 9,614 | Grammar |
| Todaii | 9,892 | Learn general |

### 3.2 Competitive Positioning Map

```
                High specialization
                        |
         Bunpo ────────────── Todaii
         (Grammar systematic)   (Learn general)
                        |
                        |
         Migii ────────────── Mazii
         (JLPT niche)        (All-in-one combo — unclaimed)
                        |
         Hirakana ──────────── Kanji Study
         (Free kana)           (Kanji niche)
                        |
                Low specialization
        
    Specialist (one thing)  ←→  Generalist (combo)

Trục dọc: specialization depth trong niche riêng.
Trục ngang: broad coverage vs single-focus.
Mazii's position (generalist combo) là unclaimed space — competitor map cho thấy
không app nào messaging "combo depth" ở ID market.
```

### 3.3 White space analysis

| Niche | Owner | Mazii chance |
|-------|-------|--------------|
| Pure Dict reference | (fragmented — Takoboto, Kamus Jepang local free) | 🟡 Red ocean free tier, ceiling competitively |
| JLPT cram school | Migii (333K DL = 86% Mazii scale, rev $8.7K) | ⚠️ Contested — Mazii JLPT feature usage 5.88% suggests demand but competing head-on |
| Grammar systematic | Bunpo (specialist presence trong niche này) | 🔴 Mazii grammar feature usage 0.36% (BM internal) = currently weak, can't credibly claim without audit + fix |
| Learn general broad | HeyJapan, Todaii, Duolingo | 🔴 Commoditized |
| Kana/Kanji niche | Multiple specialists | ❌ Not Mazii strength |
| **All-in-one combo** | **Nobody clearly owns** | 🟢 **Mazii's natural white space** — only app with Dict + JLPT + Grammar + Flashcard depth |
| Free local dict (Bahasa-first) | Kamus Jepang (Bali Media, Think Digital) | ❌ Free competitive below |

**Key insight**: ID market **fragmented by specialization** — each competitor owns 1 slice. Mazii có khả năng unique: **combo depth in one app** — nếu không execute combo properly → default to lose to each specialist.

### 3.4 Internal diagnosis: Why Mazii CR ID thấp nhất hệ thống?

Dựa trên Business Metrics Mazii (authoritative internal data):
- CR Tổng Android ID 2025: 0.47-0.77% (thấp nhất so với iOS ID 2-3%, VN, JP, TW cross-market)
- ARPPU Rp 250K (~$15.6) — thấp nhất markets
- User base Android ID: 30-58K/tháng (cao nhất volume trong hệ thống Mazii)

**3 hypothesis độc lập cho CR low Mazii ID** (cần test, không assume):

**H_lifecycle (anchor hypothesis)**: ID Mazii users dominant là **pre-JP** segment (chưa sang Nhật) → tiếng Nhật là mục tiêu tương lai, dict không cấp thiết daily → engagement thấp, CR thấp. Post-JP / visa-imminent users có urgency + WTP cao hơn. Composition proportion unknown (cần segmented CR test verify).

**H_positioning**: Mazii messaging hiện tại chưa khớp với segment có intent + WTP. User tìm được Mazii nhưng value proposition chưa rõ để convert.

**H_product**: Product có gap ở depth cho từng segment (broad nhưng không deep enough) → user churn to specialists khi cần depth. 

**Diagnostic approach**: Segmented CR test (Bước 5) sẽ distinguish:
- Nếu per-cohort CR uniform low → H_product dominant
- Nếu JLPT-intent cohort CR cao hơn Dict-intent cohort → H_lifecycle + H_positioning mixed, positioning adjustment có thể move needle
- External competitor landscape cho thấy niche specialists tồn tại (Bunpo grammar, Migii JLPT) = demand for depth exists in ID market — không phải không có WTP, chỉ là Mazii chưa reach đúng segment với đúng message

---

## Bước 4 — Positioning Options Assessment

### 4.1 Four options framed independently

| Option | Mô tả | Strategy type |
|--------|-------|---------------|
| **A — Status Quo** | "Japanese Dictionary" hero, current messaging | Maintain |
| **B — JLPT-first pivot** | Shift hero sang "JLPT prep" direct compete Migii | Replace |
| **C — All-in-one Learning Companion with JLPT backbone** | Combo positioning, JLPT as organizing principle | Layer + Expand |
| **D — Segment-specific hero** | Different hero cho SMA / Anime / Career / SSW via CPP | Segment |

### 4.2 Evidence FOR/AGAINST per option

**Option A — Status Quo (Dictionary hero only)**

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| Dict 32.6% usage = dominant feature | **CR Mazii ID Android 0.47% — thấp nhất hệ thống Mazii** (BM internal) — conversion ceiling hiện tại |
| #1 DL market share | Free local dict alternatives (Takoboto, Kamus Jepang Bali) → premium upgrade ceiling |
| Low migration cost | User base H2/2025 -48% decline unaddressed |
| ASO pattern proven organic | JLPT 5.88% usage (2nd non-overhead feature) under-messaged → missing natural upgrade hook |

**Pattern 1 ceiling diagnosis:**
- **Internal ceiling dominant**: Mazii's Dict narrative đã scale to #1 DL nhưng CR stuck 0.47% — narrative không unlock WTP thêm (Mazii-internal evidence only, không so với competitor conversion)
- **Competitive ceiling secondary**: Free local Kamus apps (Takoboto, Kamus Jepang Bali) ở free tier → Mazii premium upgrade path chưa clear

**Verdict**: ❌ Insufficient response — accepts revenue ceiling + user decline

---

**Option B — JLPT-first pivot (replace hero)**

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| JLPT feature over-indexed 5.88% > JP/VN (Firebase internal) | **Competitive ceiling dominant** — Migii owns JLPT niche (333K DL Adr = 86% Mazii DL scale, Sensor Tower landscape) |
| SSW visa requirement creates urgency | Mazii không có "JLPT-only" brand credibility vs Migii's exam-specialist positioning |
| JLPT season (T5-T6, T11-T12) = high-intent conversion windows | Losing Dict hero = mất 32.6% current feature usage signal strength |
| External research (Japan Foundation + JLPT market) xác nhận exam-prep demand tồn tại ID | Risk users switch to Migii (pure JLPT) khi Mazii position as JLPT |

**Pattern 1 ceiling diagnosis:**
- **Competitive ceiling dominant**: direct confrontation with Migii's established JLPT brand

**Verdict**: ❌ Head-on compete with entrenched specialist without differentiation advantage

---

**Option C — All-in-one Learning Companion with JLPT backbone** (em recommend)

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| **Unique combo**: only Mazii has Dict + JLPT + Grammar + Flashcard depth in one app in ID market | Messaging "everything" risk dilution (Pattern 3 discipline required) |
| JLPT backbone organizing principle: Dict → lookup → JLPT vocab → Flashcard review → Grammar → JLPT test — feature flow maps to JLPT journey | Grammar feature usage 0.36% = weak signal; claiming "combo" requires grammar fit-for-purpose |
| Addresses both H_lifecycle (SMA use Dict free tier) AND Career/SSW (JLPT + Grammar premium tier) | Capability limit: no CPP infrastructure currently |
| External research (Japan Foundation + JLPT market) signals systematic learning demand exists → combo can capture | Requires product audit — some features may need UX work |
| Channel-layered hero possible (Pattern 4): Dict for ASO organic, JLPT for Paid seasonal, Learning Combo for brand | — |
| Low rebrand cost — messaging adjustment not category shift | — |

**Pattern 1 ceiling:**
- Internal ceiling: current Dict narrative plateau
- Competitive ceiling: no single specialist dominate combo — open territory
- Dominant = internal (fixable)

**Pattern 4 Channel-Layered Hero applied:**

| Channel role | Hero per context | Evidence |
|--------------|-------------------|----------|
| ASO organic (Play Store + App Store) | Dictionary hero ("Kamus Jepang LENGKAP") | 32.6% usage match + search intent high volume ID |
| Paid Ads seasonal (T5-T6, T11-T12) | JLPT hero ("Persiapan JLPT") | JLPT seasonality + over-indexed usage 5.88% |
| Brand + KOL + Social | All-in-one Learning Companion | Combo differentiation vs specialists |
| In-app onboarding | JLPT pathway backbone | Maps user intent → structured journey |
| Partnership LPK/SSW training | JLPT + Business Japanese | Channel-specific for institutional segment |

**Verdict**: ✅ **RECOMMENDED** — addresses conversion ceiling, white space defensible, minimal rebrand

---

**Option D — Segment-specific hero (CPP-dependent)**

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| ID has distinct segments với different jobs (Anime, SMA, Career, SSW) | **Infrastructure gap**: no CPP iOS / custom store listings Android — hard to execute technically |
| Per-segment messaging = highest CVR potential per segment | Requires analytics capability to track per-segment funnel |
| Addresses H_lifecycle explicitly (SMA vs Career vs SSW different value prop) | Complex execution — team capability scale requirement |

**Verdict**: ⚠️ Future consideration (Q3-Q4 when infrastructure ready) — not Q2 actionable

### 4.3 Recommendation matrix

| Criterion | A Status Quo | B JLPT Pivot | **C All-in-one** | D Segment |
|-----------|:---:|:---:|:---:|:---:|
| Align actual usage | 🟡 | 🟡 | 🟢 | 🟢 |
| White space capture | ❌ | ❌ | 🟢 | 🟡 |
| Rebrand risk | 🟢 None | 🔴 High | 🟡 Low | 🔴 Infra |
| Falsifiable | 🟡 | 🟡 | 🟢 | 🟡 |
| Address conversion ceiling | ❌ | 🟡 | 🟢 | 🟡 |
| Address user decline | ❌ | 🟡 | 🟡 | 🟡 |
| Executable Q2 | 🟢 | 🟡 | 🟢 | ❌ |
| Capture H_lifecycle insight | ❌ | ❌ | 🟢 (via tier separation) | 🟢 (explicit) |

→ **Option C wins 6/8 criteria**. D future consideration.

### 4.4 H_lifecycle hypothesis — preserved for test

**Statement**: "ID Mazii users dominant là pre-JP segment (chưa sang Nhật, tiếng Nhật là mục tiêu tương lai). Với họ, dict không phải tool daily-necessary → engagement thấp → CR thấp. CR 0.47% Android reflects lifecycle-intent misalignment (pre-JP skew), không phải product gap. Composition proportion unknown — segmented CR test cần empirical verification."

| Evidence FOR H_lifecycle | Evidence AGAINST H_lifecycle |
|--------------------------|------------------------------|
| TAM 90.3% SMA/SMK | CR iOS (4-6x higher) = same product, different user → could be demographic (wealthier) not lifecycle |
| ARPPU low Rp 250K | External market landscape shows specialists (Bunpo, Migii, Todaii) all present in ID — structured learning demand exists in market (Japan Foundation research), so WTP exists somewhere — CR low có thể là Mazii không reach đúng segment, không purely lifecycle |
| User peak T4 aligns with school calendar | Revenue peak T6 (JLPT prep) suggests motivated segment exists in Mazii base |
| Volume high + CR low pattern = funnel artifact | D7→D30 -53% drop suggests product engagement gap, not just WTP |
| IAP iOS > Mobile iOS (IAP = deeper commitment) | — |

**Test design (Pattern 5 — see Bước 5):** Segmented CR test — cohort users by acquisition intent signal (ASA keyword "JLPT" vs "Kamus" vs "anime"), measure CR per cohort. Hypothesis confirmed if JLPT-intent cohort CR ≥3x Kamus-intent cohort.

**Importance**: H_lifecycle affects execution emphasis but NOT positioning choice. Option C works regardless of H_lifecycle outcome because combo serves both segments. **Position-agnostic testing.**

---

## Bước 5 — Migration Assessment + Pattern 5 Falsification

### 5.1 Option C migration magnitude

Minimal migration — adjustment, not rebrand:

| Channel | Current state | Target state | Effort |
|---------|---------------|--------------|--------|
| ASO Play Store title | "Mazii - Japanese Dictionary" | Keep Dict lead, expand short desc with JLPT + Learning combo language | 🟢 Low |
| ASO App Store title | "Mazii: Kamus Jepang" | Same approach | 🟢 Low |
| Paid Ads creative | Generic "Belajar Jepang" mix | Channel-layered: Dict-led prospecting, JLPT-led seasonal, Combo-led brand | 🟡 Medium |
| In-app onboarding | No JLPT pathway | Add JLPT journey backbone | 🟡 Medium-High (product) |
| KOL/Booking | Minimal current | Combo narrative với JLPT anchor | 🟡 Medium (new briefs) |
| Paywall copy | Generic "Unlock all" | Combo-specific "Full access: Kamus + JLPT + Latihan" | 🟢 Low |
| Partnership LPK | Not active | New channel for Career/SSW segment | 🔴 High (new) — tách thành P2 initiative |

### 5.2 Risk assessment

| Risk | Likelihood | Impact | Mitigation |
|------|:---:|:---:|------------|
| Messaging dilution "combo" = "nothing" | 🟡 Medium | 🟡 Medium | Channel-layered hero discipline (Pattern 4) — hero emphasis varies, message discipline consistent |
| Grammar feature 0.36% usage không support "combo" claim | 🟡 Medium | 🔴 High | Product audit parallel — if grammar UX weak → fix first OR exclude grammar from combo (use Dict + JLPT + Flashcard combo only) |
| H_lifecycle true → positioning doesn't move CR | 🟢 Low (Option C addresses both sides) | 🟡 Medium | Segmented CR test (Bước 5.4) isolates product gap vs lifecycle effect |
| Competitor specialists strengthen localization ID (Bunpo, Migii, etc.) | 🟡 Medium | 🟡 Medium | Monitor competitor ID updates — competitive intelligence watch |
| SSW institutional channel = different game | 🟢 Low | 🟡 Medium | Separate initiative, not Q2 execution |

### 5.3 Cost + timeline

| Component | Effort | Owner | Timeline |
|-----------|--------|-------|----------|
| Product audit grammar feature | 1-2 weeks | Product team | T5 (May) |
| ASO metadata refine | 1-2 weeks | ua-aso-specialist Mode B | T5 |
| Paid Ads A/B hero test (Pattern 5) | 4 weeks | ua-paid-ads-specialist | T5-T6 |
| In-app JLPT pathway design | 3-4 weeks | per-funnel-specialist Mode 2 | T5-T6 |
| KOL brief (combo + JLPT) | 2 weeks | social-booking-specialist | T6 |
| Paywall copy refresh | 1 week | Copywriter + per-monet-specialist | T5 |

**Total**: ~8-10 weeks parallel. Quarterly review T7.

### 5.4 Pattern 5 — Falsification Test Design

**3-variant Paid Ads creative A/B (Google UAC or Meta) — Q2/2026:**

| Variant | Hero | Copy direction | Rationale |
|---------|------|----------------|-----------|
| **V1 (Baseline)** | Dictionary | "Kamus Jepang LENGKAP — 170,000+ kata, offline" | Current positioning — status quo |
| **V2 (Recommended)** | Combo with JLPT backbone | "Persiapan JLPT komplit: Kamus + Latihan + Grammar, 1 app" | Option C — all-in-one with JLPT anchor |
| **V3 (Falsification — JLPT pure)** | JLPT-first | "JLPT N5-N4: 500 soal latihan + kamus terintegrasi" | Option B rejected — falsification test |
| **V4 (optional)** | Career-outcome | "Bahasa Jepang untuk karir di perusahaan Jepang" | Alternative direction test |

**Methodology:**
- Equal budget allocation per variant (Rp 5-10M each / 4 weeks)
- Minimum 1,500 installs per variant (statistical significance at ID scale)
- Primary metrics: CPI, CVR (impression → install), D7 retention
- Secondary metrics: paywall view rate D7, premium conversion D30

**Decision rules (pre-defined):**
- If **V2 wins** CVR ≥15% AND D7 ≥ V1 → scale Option C Learning Companion
- If **V3 wins** CVR ≥20% AND D7 ≥ V1 → **REOPEN positioning**, consider Option B JLPT pivot
- If **V1 wins** → accept Status Quo OR interpret as messaging effectiveness (not positioning issue)
- If **V4 wins** → consider D segment-specific expansion

**Parallel test — H_lifecycle segmented CR:**
- Filter Mazii install cohort by ASA keyword used (JLPT vs Dict vs Career vs Anime)
- Measure D30 paid conversion per cohort
- H_lifecycle confirmed if JLPT/Career cohort CR ≥3x Dict/Anime cohort
- **Decision rule**: If confirmed → positioning works (Option C serves both), messaging per-channel serves segments. If rejected → product gap is root issue, all segments convert poorly → need product intervention, not positioning

---

## Bước 6 — Communication Key Message Brief

### 6.1 Core message per language listing

**ID listing (primary, Bahasa Indonesia) — ~95% user base:**

```
Core message: Kamus Jepang lengkap + Latihan JLPT, semua di satu aplikasi
            ("Complete Japanese Dictionary + JLPT Practice, all in one app")

Abstraction: Functional-emotional 70/30
F/E ratio: Functional-forward (product clarity for price-sensitive market)

Evidence supporting:
1. Mazii #1 DL share ID Android — brand recognition established
2. Unique combo vs competitors (Bunpo=grammar, Migii=JLPT, Takoboto=dict) — defensible
3. JLPT over-indexed 5.88% usage + SSW/Career segment demand verified

Sub-messages per context:
├─ ASO title: "Mazii: Kamus Jepang + JLPT" (hero Dict, subtitle JLPT)
├─ ASO subtitle: "Belajar Jepang — Kamus, JLPT, Tata Bahasa, Flashcard"
├─ Paid Ads Dict-led (baseline): "Kamus Jepang LENGKAP 170K+ kata, offline"
├─ Paid Ads JLPT-led (seasonal T5-T6, T11-T12): "Persiapan JLPT: 500 soal + kamus terintegrasi"
├─ Paid Ads Brand: "Semua yang kamu butuhkan untuk belajar Jepang, 1 app"
├─ Social angle: Stories of JLPT pass + career progression (SSW + company ID)
├─ KOL talking point: "Gue pake Mazii buat kamus + latihan JLPT. Semua di sini, gak perlu app lain"
└─ In-app/Onboarding: "Pilih tujuan belajarmu" → JLPT prep path | Career path | General learning path
     Paywall: "Akses 500 soal JLPT + kamus offline + grammar lengkap"

Proof points (verifiable):
- 170,000+ entries JP→ID dictionary
- 500 JLPT mock tests (100 per N1-N5)
- 500+ grammar patterns with examples
- OCR camera translation (secondary feature)
- E-wallet payment support (GoPay, DANA, etc.)

Anti-messages:
| Message | Lý do |
|---------|-------|
| "Kamus Jepang Terbaik" standalone | Red ocean + internal ceiling — Mazii đã #1 DL, thêm "terbaik" không unlock WTP |
| "Lulus JLPT 100%" | Competitive ceiling — Migii territory; Mazii không muốn head-on confrontation |
| "Belajar Jepang dari Nol" | Too broad — Duolingo territory, commoditized |
| "Aplikasi Anime Jepang" | Narrows audience; pop culture hook works for acquisition, positioning captures users post-gateway |
| "Bahasa Jepang Praktis untuk Karir" alone | Quá narrow — excludes pre-JP exploratory users (majority likely per H_lifecycle); use as sub-message cho Paid Ads career-intent cohort, không core broad |

Tone & Voice:
- Target primary: Indonesian Japanese learner (state-mixed pre-JP + post-JP, intent-mixed casual + structured) — hypothesis-driven framing, không fixed demographic assumption
- Giọng điệu: Practical, direct, supportive (không academic, không sales-pushy)
- Ngôn ngữ: Bahasa Indonesia natural, technical terms anchor JP (JLPT, kanji)
- Culturally align: respect study discipline, acknowledge JLPT importance, celebrate achievement
```

**EN listing (catch-all non-Indonesian device):**

```
Core message: Your Japanese Learning Companion — Dictionary + JLPT + Grammar in One
F/E ratio: 50/50

Sub-messages:
- ASO subtitle: "JP-EN dictionary, JLPT prep, grammar, flashcards"
- Paid Ads: similar combo positioning for ID users on English-device or expats
- Proof points: same as ID listing, expressed in English

Anti-messages: same principles
```

**JP listing** — minimal relevance for ID market (low JP native in ID), follow JP market positioning.

### 6.2 Pattern 3 — Message vs Category discipline

**Message (emotional/functional frame):** "Kamus Jepang lengkap + Latihan JLPT" — emphasizes BOTH dictionary value AND JLPT practice in one frame. Can flex per channel (Dict-forward ASO, JLPT-forward seasonal Paid, Combo-forward Brand).

**Category:** Japanese Language Learning App — broad enough to accommodate dict + JLPT + grammar features without contradiction. NOT "JLPT exam prep app" (would trigger Migii direct compete). NOT pure "Kamus app" (too narrow for JLPT feature).

**Discipline**: Message can vary emphasis cross-channel; category stays stable. Example:
- ✅ "Kamus Jepang lengkap" (ASO Dict-led) traces back to "Learning Companion with Dictionary as entry"
- ✅ "Persiapan JLPT" (Paid seasonal) traces back to "Learning Companion with JLPT as milestone"
- ❌ "Aplikasi JLPT terbaik" (Full JLPT category shift) = category jump, avoid

### 6.3 Pattern 7 — Hero Feature = Test Variable

Key Message Brief specifies **hero variants for test**:

| Variant | Hero emphasis | For A/B test |
|---------|---------------|--------------|
| V1 Dict-led | "Kamus Jepang LENGKAP" | Baseline |
| V2 Combo-led | "Kamus + JLPT + Tata Bahasa, 1 app" | Recommended |
| V3 JLPT-led (falsification) | "Persiapan JLPT lengkap" | Rejected option test |
| V4 Career-led (optional) | "Bahasa Jepang untuk karir" | Alternative direction |

Copywriter role: refine language per variant (natural Bahasa, memorable). KHÔNG pick winner — data decides.

---

## Bước 7 — Executable Playbook (Q2/2026 focus)

### 7.1 P0 — Critical path (T4 end - T5)

| Priority | Task | Owner | Timeline | Deliverable |
|----------|------|-------|----------|-------------|
| P0.1 | Product audit grammar feature (UX + content depth) | Product team | T5 week 1-2 | Decision: include grammar in combo OR fix first OR exclude |
| P0.2 | ASO metadata refine per Key Message Brief ID listing | ua-aso-specialist Mode B | T5 | New title/subtitle/description Play + App Store |
| P0.3 | Paid Ads 3-variant A/B test (V1/V2/V3) | ua-paid-ads-specialist | T5-T6 (4 weeks) | Hero decision report |
| P0.4 | Segmented CR test H_lifecycle | ua-paid-ads-specialist + analytics | T5-T6 | Per-cohort CR analysis |
| P0.5 | Copywriter refine all hero variants | Copywriter | T5 week 1-2 | 4 hero variants per listing + proof points |

### 7.2 P1 — Parallel work (T5-T6)

| Priority | Task | Owner | Timeline |
|----------|------|-------|----------|
| P1.1 | In-app JLPT pathway onboarding flow | per-funnel-specialist Mode 2 | T5-T6 |
| P1.2 | Paywall copy refresh combo-specific | per-monet-specialist + Copywriter | T5 |
| P1.3 | JLPT seasonal campaign T5-T6 (JLPT July prep) | ua-paid-ads + per-iam | T5-T6 |
| P1.4 | KOL brief combo narrative | social-booking-specialist | T6 |

### 7.3 P2 — Future (Q3+)

| Priority | Task | Rationale |
|----------|------|-----------|
| P2.1 | LPK/SSW training center partnership channel | Career/SSW segment reach — institutional channel |
| P2.2 | CPP iOS / Custom Store Listings Android setup | Option D future path — segment hero |
| P2.3 | Internal user survey nationality + segment composition | Close data gap Pattern 6 + H_lifecycle verification |

### 7.4 Decision gates Q2/2026

| Gate | Timing | Decision criteria |
|------|--------|-------------------|
| **1. Product audit grammar** | End T5 week 2 | Include/exclude grammar from combo messaging |
| **2. Paid A/B hero test** | End T6 (4-week run) | V1/V2/V3 winner → scale OR reopen positioning (if V3 wins ≥20%) |
| **3. Segmented CR test** | End T6 | H_lifecycle confirmed/rejected → adjust tier strategy |
| **4. Quarterly review** | Early T7 | Confirm Option C scale vs revise based on gates 1-3 |

---

## Bước 7 Self-Check (Anti-rationalization)

| # | Nguyên tắc | Self-assessment |
|---|-----------|-----------------|
| 1 | Sequence (Signal → Analyze → Conclude → Recommend) | ✅ Data gathered INDEPENDENT trước analysis; 4 options framed balanced; recommendation DERIVED not pre-committed |
| 2 | Evidence Chain complete | ✅ Per option có Signal + Mechanism + Evidence FOR/AGAINST + Outcome + Falsification (Bước 5.4) |
| 3 | Falsifiability | ✅ Pattern 5 applied — V3 JLPT variant = genuine falsification. Decision rule pre-defined. Segmented CR test falsifies H_lifecycle. |
| 4 | Mechanism specific | ✅ Combo positioning mechanism = unique-in-market (no competitor has combo depth) + channel-layered serves multi-segment |
| 5 | No labels for action | ✅ "Contender 16.6%" referenced as fact trong header, KHÔNG derive action từ label |
| 6 | Alternatives ≥2 | ✅ 4 options assessed với evidence balanced; Option B (JLPT pivot) + Option D (segment) acknowledge legitimately |

### Pattern-specific self-check (new quality gate)

| Pattern | Applied? | Where |
|---------|:---:|-------|
| P1 Internal vs Competitive Ceiling | ✅ | Bước 4.2 per option (Option A internal, B competitive, C internal-fixable) |
| P2 Behavior vs External Evidence | ✅ | Bước 2.3 (External structured learning demand ID market vs Mazii grammar 0.36% internal reconciliation — external = market signal, internal = Mazii-specific fit gap) |
| P3 Message vs Category | ✅ | Bước 6.2 (combo message cross-layer, category stays "Learning App" not shift to "JLPT app") |
| P4 Channel-Layered Hero | ✅ | Bước 4.2 Option C table + Bước 6.1 sub-messages per context |
| P5 Positioning Falsification | ✅ | Bước 5.4 3-variant A/B with V3 falsification + decision rule pre-defined |
| P6 User Base vs TAM Gap | ✅ | Bước 1.5 — flagged Mazii user composition as DATA GAP (chưa có internal survey). TAM composition (Japan Foundation) documented as market-level fact, KHÔNG projected lên user base. Strategy anchored vào H_lifecycle hypothesis thay vì assumed composition |
| P7 Hero = Test Variable | ✅ | Bước 6.3 — 4 hero variants for test, Copywriter refine not pick |
| P8 Multi-source Cross-reference | ✅ | Bước 1.6 — confidence calibrated per claim; user base composition 🟡 Likely due to single-research-source proxy |

### Independent from previous report — verification

| Concept from bản cũ id_brand_20260414 | Referenced in this report? | Verdict |
|---------------------------------------|:--:|--------|
| "Bước đệm cho sự nghiệp Nhật Bản" framing | ❌ Not used | Independent ✅ |
| Anime → Career layered upgrade narrative | ❌ Not used | Independent ✅ |
| Tier 1 ID + Tier 2 Paywall EN split | ❌ Not used (used ID + EN catch-all instead, different rationale) | Independent ✅ |
| "Serius mau ke Jepang?" question-hook | ❌ Not used | Independent ✅ |
| Pre-JP lifecycle hypothesis (H_lifecycle) | ✅ Explicitly preserved as testable hypothesis per user flag | Intentional (user-preserved) |
| Convergent with prior: "fix CR trước, tăng giá sau" | 🟡 Partial convergence — this report ALSO concludes CR needs fix but via different mechanism (combo positioning + segment CR test) vs prior "product hook" | Independent derivation, convergent outcome |

**Observation**: Where this report converges with prior, convergence is driven by **underlying data** (CR low, segment diversity), not by adopting prior conclusions. Where it diverges, divergence is principled:
- Prior: "Bước đệm sự nghiệp" as emotional frame
- This: Combo functional frame — derived from Pattern 2 (external market research shows structured learning demand ID, not just career-outcome storytelling) + Pattern 3 (category clarity)
- Prior: Layered anime→career
- This: Channel-layered hero (Dict/JLPT/Combo per channel) + JLPT backbone — derived from Firebase JLPT over-index 5.88%

---

## Compare vs Current Positioning KB State

**positioning-global.md current state (16/04/2026):**
- ID ~16.6% Contender, DL Rank #1, Growth, Strategy "Fix CR trước → tăng giá sau"

**This report's convergence/divergence:**

| Current KB element | This report position |
|--------------------|----------------------|
| 16.6% Contender share | ✅ Confirmed (Sensor Tower 2025 iOS) |
| DL Rank #1 | ✅ Confirmed both platforms |
| Growth trạng thái | ✅ Confirmed — DL still scaling, not mature |
| Strategy "Fix CR trước" | 🟡 **Partial convergence** — this report agrees CR fix priority BUT mechanism different. Current KB implies product hook / pricing fix. This report proposes combo positioning + segmented CR test to isolate root cause (product gap vs lifecycle composition) BEFORE committing pricing/product changes. |
| "Tăng giá sau" | ⚠️ **Caution** — this report flags pricing lift should wait for: (a) segmented CR test result, (b) Paid A/B hero winner, (c) grammar product audit. Premature pricing lift without conversion fix = risk. |

---

## Data Gaps + P0 Research Needs

| Gap | Priority | Owner |
|-----|:---:|-------|
| Internal user segment survey ID (nationality/intent breakdown) | P0 | researcher |
| Grammar feature product audit (UX + content depth) | P0 | Product team |
| Per-keyword ASO data ID (impression per keyword/seasonal pattern) | P1 | ua-aso-specialist Mode A |
| Segmented CR data (cohort by ASA keyword intent) | P1 | ua-paid-ads + analytics |
| ID structured learning demand landscape — which segments drive specialist success (research qualitative, không comparison quantitative với Mazii) | P1 | researcher |

---

## Handoff Briefs

**→ ua-aso-specialist (Mode A + B):**
- Mode A: Diagnostic — per-keyword ID Android ASO data, seasonal JLPT impression patterns
- Mode B: Refine metadata per Bước 6.1 Key Message Brief
- Key message embed: Dict-led ASO title, JLPT + combo subtitle, combo description

**→ ua-paid-ads-specialist:**
- 3-variant A/B hero test (V1 Dict, V2 Combo, V3 JLPT falsification) + optional V4 Career
- Segmented CR cohort analysis by ASA keyword intent
- Key message embed: V1/V2/V3 copy per Bước 6.1
- Decision gate: V3 wins ≥20% → reopen positioning; V2 wins → scale Option C

**→ per-monet-specialist:**
- Paywall copy refresh combo-specific ("Akses 500 soal JLPT + kamus offline + grammar lengkap")
- Review pricing **AFTER** Paid A/B + segmented CR results, không simultaneous
- Key message embed: Combo value proposition in paywall

**→ per-funnel-specialist Mode 2:**
- Design JLPT pathway onboarding — user selects "Tujuan belajar" (JLPT prep / Career / General / Anime) → content flow
- Key message embed: In-app journey aligns with combo pathway

**→ social-booking-specialist:**
- KOL brief combo narrative (Mazii = complete learning app, not just dictionary)
- JLPT success stories + SSW stories
- Discovery Indonesian expat in JP + career professionals + SMA/SMK influencers for different segments

**→ Copywriter:**
- ≥4 hero variants per ID listing (V1-V4)
- Refine proof points in Bahasa Indonesia natural
- Sub-messages per context (ASO, Paid Ads, Social, KOL, In-app, Paywall)

**→ researcher:**
- P0: Internal user survey ID segment composition + intent + WTP
- P1: ID structured learning demand research (segment + intent landscape, qualitative focus, không benchmark Mazii vs competitors)

**→ em-thu-ky:**
- Update knowledge-base/strategy/positioning-id.md với revised Key truyền thông section
- Archive old `id_brand_20260414` conclusions trong history folder
- Track P0/P1 actions trong actions/ID/brand.md
- Flag "Tăng giá" decision to wait for gates

---

## Recommendation for Leader MKT

**Option C — All-in-one Japanese Learning Companion with JLPT backbone** — recommended với Medium confidence.

**Chọn framework:**
- Nếu Product audit xác nhận grammar feature UX đủ → message "Kamus + JLPT + Tata Bahasa + Flashcard" full combo
- Nếu grammar UX weak → message "Kamus + JLPT + Flashcard" combo (exclude grammar), fix grammar product parallel
- Nếu Paid A/B cho thấy V3 JLPT wins ≥20% → reopen positioning, consider hybrid (Option B-C) với JLPT lead
- Nếu segmented CR test cho thấy ALL cohort CR low (not skewed) → problem is product not positioning → route back Product team, không push positioning shift

**Không commit pricing lift** cho đến khi 3 gates (product audit + Paid A/B + segmented CR) có data. Current KB strategy "tăng giá sau" đúng hướng nhưng timing phải evidence-backed.

**H_lifecycle treated correctly**: hypothesis preserved for testing (Bước 5.4), KHÔNG locked as truth, positioning Option C works regardless of outcome.

---

## Nguồn dữ liệu đầy đủ

**Internal:**
- `Raw Data/Business Metrics/2025/MA_busMetrics_ID_Adr_2025.xlsx` + `_iOS_2025.xlsx`
- `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_ID_Adr_2025.csv` + `_iOS_2025.csv`
- `Raw Data/Product Performance Metrics/Page_title_and_screen_class_by_country.csv` (Firebase GA4)
- `Raw Data/Product Performance Metrics/Android_Retention_overview_By_Country.csv` + `IOS_Retention_overview_By_Country.csv`
- `Raw Data/_filtered/aso_android_2025-01_to_2026-03_ID_keyword.csv` (aggregate only — per-keyword detail pending)
- `Raw Data/_filtered/paid_ads_2025-01_to_2026-03_ID.csv`

**Research:**
- `Reports/Research/id_research_all_20260409_user-insight.md` (JTBD + SDT + COM-B analysis — data observations only)
- `Reports/Research/jp_research_all_20260413_foreigners-in-japan.md` (Indonesian residents in JP context, 150K)

**KB (data observations):**
- `knowledge-base/insights/id.md` (observations + hypotheses — no conclusion sections referenced)
- `knowledge-base/strategy/positioning-global.md` (ID share row 16.6% Contender — fact only)

**External:**
- Japan Foundation 2024 Survey: 732K learners, 90.3% SMA/SMK
- Sensor Tower 2025: Market Share ID both platforms
- [Bunpo APK](https://apkpure.com/bunpo-learn-japanese/com.bunpoapp) — 2.5M DL, 4.73★
- [Bunpo vs Duolingo 2025](https://www.krioda.com/bunpo-vs-duolingo/) — competitive positioning
- [Japanese Language Proficiency Test](https://www.jlpt.jp/e/) — JLPT framework
- [Aplikasi Belajar Bahasa Jepang ID 2026](https://www.pelajarwajo.com/2026/01/27/7-aplikasi-belajar-bahasa-jepang-untuk-pemula/) — local market landscape

**Skill references:**
- `.claude/skills/strategic-consultant/references/positioning-decision-patterns.md` (8 patterns applied)
- `.claude/skills/strategic-consultant/references/strategic-methodology.md`
- `.claude/skills/strategic-consultant/references/anti-rationalization-checklist.md`
- `.claude/skills/strategic-consultant/references/feature-positioning-framework.md`

**Explicitly NOT referenced (per user constraint):**
- `Reports/Brand/id_brand_all_20260414_positioning-strategy-key-message.md` conclusion sections
- `knowledge-base/strategy/positioning-id.md` "Recommendation" + "Key truyền thông final" sections
