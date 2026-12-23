# Mazii JP Users — Segment × Intent Deep-Dive

## Họ là ai, họ dùng Mazii để làm gì, và positioning nào fit với thực tế?

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 15/04/2026 |
| Loại research | Mode A (User Insight Deep-dive) |
| Market/Segment | Japan — Mazii JP active user base hiện tại |
| Period analyzed | 06/03 – 02/04/2026 (27 ngày, Firebase GA4) + reviews 2025-Q1 – 2026-01 |
| Sản phẩm | Mazii (MA) |
| So sánh với | VN (core market) + ID + TW (secondary markets) |
| Frameworks áp dụng | JTBD (Jobs-to-be-Done) + SDT (Self-Determination Theory) |
| Nguồn dữ liệu | Firebase GA4 Page/Screen by Country, In-app review feedback, KB Research 13/04, External web evidence |
| Phân tích bởi | Researcher |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Data confidence tổng thể | 🟡 Likely (internal behavior ✅ Verified; nationality split 🟡 Likely; future intent ⚠️ cần validate) |

---

## Mục lục

1. [Executive Summary — Decision Layer](#1-executive-summary--decision-layer)
2. [Nationality Distribution — Mazii JP users là ai?](#2-nationality-distribution--mazii-jp-users-là-ai)
3. [Intent Distribution — Họ dùng Mazii để làm gì?](#3-intent-distribution--họ-dùng-mazii-để-làm-gì)
4. [Feature Usage Ranking — Cái gì là killer thực sự?](#4-feature-usage-ranking--cái-gì-là-killer-thực-sự)
5. [JP vs VN — Hai thị trường có khác nhau không?](#5-jp-vs-vn--hai-thị-trường-có-khác-nhau-không)
6. [OCR Hero Hypothesis — Contrarian Finding](#6-ocr-hero-hypothesis--contrarian-finding)
7. [Life Stage Interpretation](#7-life-stage-interpretation)
8. [Framework Analysis — JTBD + SDT](#8-framework-analysis--jtbd--sdt)
9. [Positioning Recommendation](#9-positioning-recommendation)
10. [Self-Challenge — Devil's Advocate Section](#10-self-challenge--devils-advocate-section)
11. [Data Gaps + Next Research](#11-data-gaps--next-research)

---

## 1. Executive Summary — Decision Layer

> Đọc 60 giây. Chi tiết ở các section dưới.

### Câu hỏi cốt lõi Leader MKT đặt ra
*"Mazii JP users 70%+ là ai, intent chủ đạo là gì — nếu phần lớn là du học sinh VN intent JLPT thì shift sang Life tools sẽ mất core user base."*

### Finding chính — theo 3 lớp evidence

**🟢 Layer 1 — Internal behavior (✅ Verified, Firebase GA4):**

Mazii JP user behavior 27 ngày (T3-T4/2026):

| Feature category | Views | % views | Active users | Ghi chú |
|------------------|-------|---------|--------------|---------|
| **Dictionary** | 6.58M | **43%** | 617K | **Dominant** |
| Home/Nav | 4.41M | 29% | 448K | Overhead |
| Other (Q&A pages, content) | 1.13M | 7% | 418K | Mixed |
| System/Ads | 1.10M | 7% | 345K | Overhead |
| Learning (Service/Sheet/Question) | 567K | 3.7% | 97K | Practice |
| Flashcard/Notebook | 494K | 3.2% | 30K | Study |
| **JLPT** | 485K | **3.2%** | 87K | Exam |
| News | 152K | 1.0% | 20K | Content |
| Community | 126K | 0.8% | 12K | Engagement |
| Grammar | 110K | 0.7% | 16K | Study |
| Translate | 85K | 0.6% | 29K | Utility |
| **OCR/Camera** | 71K | **0.5%** | 25K | Utility |

→ **Dictionary dominate** (43% views, ~75% nếu excl Home/Nav/Ads overhead). OCR + Translate = 1.1% tổng. JLPT = 3.2%.

**🟡 Layer 2 — User base composition (🟡 Likely):**

- Play Store JP reviews (audit 05/04/2026): **40% tiếng Việt, 25% tiếng Nhật, 35% khác**
- In-app feedback form language globally: 60% vi, 14% id, 8% zh-TW, 8% en (không JP-specific nhưng reinforces VN dominance)
- External brand positioning: Mazii được reference top trong "Best JLPT apps" + "Vietnamese-Japanese learning" context; NOT top trong "Essential apps for foreigners in Japan"

→ **User base dominant Vietnamese** (~40-50%), Japanese natives ~20-25%, other foreigners (CN/KR/PH/NP/ID) ~25-30%. Vietnamese segment là core.

**🔴 Layer 3 — External perception (✅ Verified):**

- **Yomiwa + Google Translate + Jisho** = owned territory "essential apps for foreigners/expats in Japan" (OCR, survival utility, English-first interface)
- **Migii** = owned territory "JLPT prep cram school"
- **Mazii** = perceived as "Japanese learning tool với dictionary + JLPT + community for Vietnamese/Asian learners"

### Kết luận — đảo ngược positioning hypothesis của Leader MKT

Hypothesis ban đầu: *"Expat ở JP không chỉ học, mà nhu cầu survival còn lớn hơn"* → nên shift sang Life tools.

**Evidence không support hypothesis này cho Mazii specifically:**

| Claim của hypothesis | Evidence thực tế | Verdict |
|---------------------|------------------|---------|
| Expat ở JP cần survival > học | ✅ Verified cho foreigner market tổng thể (Reddit r/japanlife, GaijinPot) | Đúng nhưng **not Mazii-specific** |
| Mazii JP users là expat survival-focused | ❌ 0.5% OCR + 0.6% Translate views = segment này KHÔNG chọn Mazii | **SAI** — họ dùng Yomiwa/Google Translate |
| OCR = killer feature JP | ❌ 0.5% views, 25K active users | **Không đúng** cho user base Mazii |
| Shift message → attract expat | ⚠️ Có thể attract TAM mới, nhưng mất 57% existing user base (dict+study) | Rủi ro rebrand cao |

### Positioning recommendation

**🟢 Chọn: "Japanese Learning Companion" với Dictionary-first layered approach.**

Không phải Life tools. Không phải pure Dictionary (ceiling thấp vs MOJi). Không phải pure Learning (Migii owns JLPT).

**Unique Mazii angle (ít competitor own)**: **"Dict + Study in One"** — dictionary lookup + JLPT prep + flashcard + grammar tích hợp. MOJi chỉ dict, Migii chỉ JLPT, Yomiwa chỉ OCR. Mazii là app duy nhất có combo này ở scale.

**Message layer:** "Easy Life in Japan" vẫn usable — nhưng là **EMOTIONAL FRAME cho Learning Tool**, không phải positioning shift. *"Life dễ hơn BECAUSE bạn học tiếng Nhật nhanh hơn với Mazii"* ≠ *"Mazii là Life tool"*.

### 3 actions P0 (chưa cụ thể, theo yêu cầu)

1. **Keep Dictionary ASO foundation** — 43% usage = 43% of organic install intent. Đừng bỏ.
2. **Elevate Learning angle trong Paid/KOL messaging** — flashcard + grammar + JLPT làm differentiation vs MOJi/Yomiwa
3. **Không rebrand sang Life tools** — mất core user base, lose to Yomiwa/Google on new target, no moat

### Data Gaps quan trọng nhất

- **Nationality breakdown active users JP** (hiện chỉ biết Play Store reviews 40/25/35, cần Firebase user language breakdown cho full JP user pool)
- **Usage pattern theo nationality** (VN users có dùng OCR nhiều hơn other segments không? cần language × screen cross-tab)
- **Seasonal validation** — data 27 ngày T3-T4 không cover JLPT peak (T6-T7, T11-T12). Có thể JLPT usage peak lên đáng kể các mùa thi.

---

## 2. Nationality Distribution — Mazii JP users là ai?

### 2.1 Evidence sources

| Source | Data | Confidence | Limitation |
|--------|------|------------|------------|
| Play Store JP reviews (audit 05/04/2026) | 40% VN, 25% JP, 35% other | 🟡 Likely | Store reviewers ≠ total user base (biased toward vocal users) |
| In-app feedback form (app_review_from_2025.csv, 10,809 rows) | vi 60%, id 14%, zh-TW 8%, en 8%, my 2%, zh-CN 1%, khác rải | 🟡 Likely | Global data, không JP-specific |
| Mazii's own positioning page | Targets "foreigners living/working in Japan" + Vietnamese learners | ✅ Verified | Self-stated, aspirational |
| External search JLPT context | Mazii top-of-mind trong Vietnamese learner community + JLPT student community | ✅ Verified | Brand perception proxy |
| Research 13/04/2026 (foreigners-in-japan) | 681K Vietnamese residents JP (#2 country); Technical Intern + Du học sinh VN = highest priority segments | ✅ Verified | Market context, không specific Mazii user data |

### 2.2 Estimated breakdown

Ghép 4 source cross-reference, nationality distribution **ước tính**:

| Segment | Share ước tính | Evidence |
|---------|---------------|----------|
| **Vietnamese (trong JP: expat + du học sinh)** | ~40-50% | Reviews 40% tiếng Việt + source market spillover + external VN learner community lock-in |
| **Japanese natives** | ~20-25% | Reviews 25% tiếng Nhật; likely language learners (study CN/EN, ít hơn) |
| **Chinese/Taiwanese users** | ~10-15% | zh-TW 8% + zh-CN 1% global feedback; TW market spillover |
| **Indonesian** | ~5-10% | id 14% global feedback; 150K residents JP |
| **Other (KR, PH, NP, MY, Western)** | ~10-15% | Mixed; individual ≤3% each |

> **Confidence: 🟡 Likely.** Cross-reference 4 sources đồng thuận VN dominant + diverse long tail. Không có single source of truth cho active user nationality breakdown.

### 2.3 So với foreigner market tổng thể (research 13/04)

| Nationality | % foreigner JP | % Mazii JP user (estimated) | Over/Under-indexed |
|-------------|---------------|----------------------------|---------------------|
| Chinese | 22.5% (930K) | ~10-15% | **UNDER** (zero touchpoint) |
| Vietnamese | 16.5% (681K) | **~40-50%** | **OVER** (source market spillover mạnh) |
| Korean | 9.9% (407K) | ~2-3% | **UNDER** (no touchpoint) |
| Filipino | 8.6% (356K) | ~2-3% | **UNDER** |
| Nepalese | 7.3% (300K) | ~1-2% | **UNDER** (gap lớn, growing +71% YoY) |
| Indonesian | 3.6% (150K) | ~5-10% | **OVER** (ID social spillover) |
| Taiwanese | 1.7% (70K) | ~5-8% | **OVER** (TW spillover) |
| Japanese natives | N/A (host) | ~20-25% | N/A |

> **Insight quan trọng:** Mazii JP user base hiện tại **không đại diện cho foreigner JP tổng thể**. Mazii reach được VN/ID/TW segments (nơi có source market spillover) nhưng miss Chinese/Korean/Filipino/Nepalese (majority foreigner population nhưng zero Mazii touchpoint).

---

## 3. Intent Distribution — Họ dùng Mazii để làm gì?

### 3.1 Behavior data (Firebase GA4 country-level, 06/03-02/04/2026)

Raw breakdown đã trình bày ở Section 1. Ở đây diễn giải **intent** (reason for using):

| Intent | % Total Views | % Active Users | Diễn giải |
|--------|--------------|----------------|-----------|
| **Dictionary lookup** (daily utility) | 43% | 29% | Tra từ để đọc/hiểu/viết tiếng Nhật. Intent #1 rõ ràng. |
| **Navigation/System overhead** | 36% | ~50% (user journey) | Home, Splash, Ads — không phải intent, là friction |
| **Study/Exam prep** (JLPT + Flashcard + Grammar + Learning) | 11% | ~10% | Chuẩn bị thi / củng cố kiến thức |
| **Content consumption** (News + Community) | 1.8% | 1.5% | Engagement với content học tập |
| **Translation utility** (OCR + Translate) | 1.1% | 2.5% | Dịch nhanh text/image |

### 3.2 Excl. overhead (nav/ads), intent share thực sự

| Intent | % của "pure feature usage" |
|--------|----------------------------|
| Dictionary | **75%** |
| Study/Exam prep | 14% |
| Translation utility | 2% |
| Content/Community | 3% |
| Other (Q&A pages, misc) | 6% |

> **Evidence-level: ✅ Verified.** Firebase GA4 data là behavioral truth — user thực sự làm gì, không phải say.

### 3.3 Interpretation cho positioning

JP users dùng Mazii như **"Daily Japanese dictionary with light study support"**, KHÔNG phải như:
- ❌ "Life survival tool" (OCR + Translate = 2% of pure feature usage — contradicts Life tools hypothesis)
- ⚠️ "JLPT cram app" (JLPT = 3.2% — modest, không phải primary driver)
- ❌ "Content/News app" (1.8% — peripheral)
- ✅ "Dictionary-first utility + learning supplement" (89% combined)

---

## 4. Feature Usage Ranking — Cái gì là killer thực sự?

### 4.1 Top 15 screens by Active Users (JP, T3-T4/2026)

| Rank | Screen | Platform | Views | Active Users | Category |
|------|--------|----------|-------|--------------|----------|
| 1 | SearchVC | iOS | 3.07M | 249,683 | Dictionary |
| 2 | MainViewController | iOS | 2.73M | 238,437 | Home |
| 3 | DetailSearchVC | iOS | 1.33M | 116,236 | Dictionary |
| 4 | SearchViewController | iOS | 666K | 102,882 | Dictionary |
| 5 | SKStoreProductView (system) | iOS | 425K | 101,341 | System |
| 6 | UIAlertController | iOS | 281K | 90,434 | System |
| 7 | MaziiMainActivity | Android | 731K | 76,215 | Home |
| 8 | SplashActivity | Android | 328K | 69,246 | Home |
| 9 | ServiceCardContainerVC | iOS | 150K | 58,633 | Learning |
| 10 | LookupActivity | Android | 578K | 58,573 | Dictionary |
| 11 | FADFullScreenViewController | iOS | 103K | 61,013 | Ads |
| 12 | GADFullScreenAdView | iOS | 196K | 56,420 | Ads |
| 13 | HomeVC | iOS | 560K | 51,213 | Home |
| 14 | Mazii - Rated #1 Dict (landing) | Web/Web-view | 141K | 38,773 | Dictionary |
| 15 | SheetViewController | iOS | 202K | 24,838 | Learning |

**Top 15 analysis:** 6/15 screens là Dictionary/Lookup, 4/15 là Home/Nav, 3/15 là Ads/System, 2/15 là Learning (Service/Sheet). JLPT VC rank 16-17. OCR/Camera ranks below top 30.

### 4.2 So sánh Views vs Active Users ratio

Ratio Views/Users cao = user quay lại screen nhiều lần (sticky feature).
Ratio thấp = user ghé qua rồi ra.

| Feature | Views/User ratio | Interpretation |
|---------|-----------------|----------------|
| Dictionary (SearchVC) | 12.3 | Rất sticky — user lookup nhiều từ mỗi session |
| DetailSearchVC | 11.5 | Explore detail per word heavily |
| JLPTVC | 14.3 | Sticky trong cohort JLPT users (nhỏ nhưng engaged) |
| **OCR (Camera2VC)** | **3.2** | **Low stickiness** — user dùng 1-2 lần rồi thôi |
| Translate (TabTranslate) | 6.7 | Medium |
| Flashcard | 18.1 | Rất sticky trong cohort flashcard users |
| Community pages | 25+ | High trong cohort small |

> **OCR không chỉ few users (25K) mà còn low stickiness (3.2 views/user)** — user thử 1-2 lần, không quay lại. Đây là signal mạnh rằng OCR **không phải killer feature** cho actual user base.

---

## 5. JP vs VN — Hai thị trường có khác nhau không?

### 5.1 Feature mix comparison

| Feature | JP % views | VN % views | Δ (JP-VN) | Interpretation |
|---------|-----------|-----------|-----------|----------------|
| Dictionary | 43.0% | 39.1% | +3.9pp | JP over-index |
| JLPT | 3.2% | 4.1% | -0.9pp | VN MORE JLPT-focused |
| Flashcard/Notebook | 3.2% | 3.0% | +0.2pp | ≈ |
| Learning | 3.7% | 4.3% | -0.6pp | ≈ |
| Grammar | 0.7% | 0.7% | 0 | Same |
| News | 1.0% | 1.2% | -0.2pp | ≈ |
| Translate | 0.6% | 0.5% | +0.1pp | ≈ |
| **OCR/Camera** | **0.5%** | **0.5%** | 0 | **Identical — not JP-specific!** |
| Community | 0.8% | 0.3% | +0.5pp | JP slightly more |

### 5.2 Key insight — JP users ≈ VN users

**Feature mix JP vs VN nearly identical** (all deltas <1pp except Dictionary +3.9pp).

→ **JP users behaviorally ARE VN users who happen to be in Japan** (plus some natives + other foreigners with similar usage pattern).

→ **Không có "JP-specific behavior pattern" đáng kể** — ngoại trừ:
1. JP slightly over-index Dictionary (+4pp) — expat daily usage cao hơn learner domestic
2. JP slightly under-index JLPT (-1pp) — expat đã qua phase cram, dùng maintenance
3. OCR KHÔNG khác biệt (0%) — không phải JP pain point specific cho Mazii users

### 5.3 Implication cho positioning

Nếu JP users ≈ VN users → **không có lý do positioning JP phải khác VN hoàn toàn.**

VN positioning (KB): *"Bạn đồng hành tiếng Nhật tin cậy"* — Dictionary + Learning companion.
JP positioning logic nhất quán: *"Japanese Learning Companion — for foreigners living in Japan"* — same core, đặt trong JP life context.

**Không cần rebrand category** (Dict/Learning → Life). Chỉ cần **adjust messaging context** (add "living in Japan" framing).

---

## 6. OCR Hero Hypothesis — Contrarian Finding

### 6.1 Hypothesis cũ (KB positioning-jp.md line 44-48)

> *"OCR camera = killer use case cho foreigners tại JP. Evidence upgrade 🟡 Likely (từ ⚠️ Assumption) dựa trên Reddit r/japanlife + GaijinPot + JLPT Samurai đồng thuận Yomiwa OCR = top recommendation cho 'living in Japan'."*

### 6.2 Challenge từ internal behavior data

**External evidence**: ✅ OCR là top recommendation cho foreigner market tổng thể
**Internal evidence**: ❌ OCR = 0.5% views, 25K active users, 3.2 views/user — **KHÔNG phải killer feature** cho Mazii's actual user base

### 6.3 Hai hypothesis giải thích gap

**Hypothesis A (Selection bias — user pool wrong)**:
- Foreigners who NEED OCR = **not using Mazii** (họ dùng Yomiwa, Google Translate)
- Foreigners who DO use Mazii = Vietnamese/Asian learners (study-oriented, OCR peripheral)
- → Mazii reach wrong segment for OCR hero positioning

**Hypothesis B (Product gap — OCR feature UX weak)**:
- OCR functionality có trong Mazii nhưng UX poor / entry point khó tìm
- Users who want OCR open Mazii, fail to find feature, go elsewhere
- → Need UX fix, not positioning change

**Evidence for A > B:**
- External brand perception: Yomiwa owns "camera translation" (dedicated app, $29.99), Google Translate owns "free translation". Mazii không được recommend cho OCR in top lists.
- Internal: 25K active OCR users là KHÔNG ZERO — người có nhu cầu vẫn dùng được. 3.2 views/user cho thấy họ thử thật.
- Competitive context: nếu Mazii OCR UX tệ, feedback form sẽ có complaints OCR → 0 mentions "OCR"/"camera" trong 6,450 VN reviews. User không kỳ vọng Mazii về OCR.

→ **Conclusion: Hypothesis A dominant.** OCR không phải false claim — mà là Mazii targeting wrong segment if position around OCR.

### 6.4 Implication cho Leader MKT strategy

Strategy cũ: *"Expat ở JP không chỉ học, mà nhu cầu survival còn lớn hơn → position sang Life tools"*

Reality:
- **Foreigner JP population**: Yes, survival > study cho nhiều segment (specially Western expats, Technical Interns initial phase)
- **Mazii JP user base**: Mostly Vietnamese study-oriented, not survival-focused
- **Gap**: "Foreigner survival" TA không overlap với "Mazii current users"

→ Shifting Mazii to Life tools = chasing TAM mới (foreigner survival) trong khi mất TAM hiện tại (Asian learners). **Double risk**:
1. Không thắng được Yomiwa/Google ở mới TA (brand not trusted, product not fit)
2. Mất existing user base (Asian learners confused by shift)

---

## 7. Life Stage Interpretation

### 7.1 3 moments per research 13/04 + evidence từ review content

Research 13/04/2026 đã đưa ra 3 moments foreigner JP user journey:
1. Pre-departure (chuẩn bị đi JP)
2. First weeks (mới đến, shock)
3. Settled (đã quen)

Review content mining từ `app_review_from_2025.csv` (VN language, 6,450 reviews):

| Life stage signal | Sample quotes | Mentions |
|-------------------|---------------|----------|
| **Pre-departure / Du học** | *"mình bây giờ có thể du học tại Nhật hiện tại mình đã có thể giao tiếp tốt"* | "du học" ~25 mentions |
| **Work/Life in Japan** | *"Rất hữu ích cho những bạn đang học tập và làm việc ở nhật"*, *"Cảm ơn mazii đã đồng hành cùng mình từ lúc sang Nhật tới giờ"* | "ở nhật"/"sang nhật" ~15 mentions |
| **Life practical** | *"từ vựng về chủ đề giao thông hoặc chủ đề thi bằng lái xe ở Nhật"* | Specific life utility request |
| **Language learning general** | "học": 41 mentions, "dịch": 34 mentions, "ngữ pháp": 6 mentions | Study intent dominant |

### 7.2 Life stage distribution ước tính

| Life stage | Estimated share (Mazii JP users) | Confidence |
|-----------|----------------------------------|------------|
| Pre-departure (still in source country) | Không ở JP, không phải Mazii JP users | N/A |
| Recent arrival (0-12 months) | ~20-30% | ⚠️ Assumption |
| Settled (1-5 years, active student/worker) | ~50-60% | 🟡 Likely — dominant based on dict maintenance usage |
| Long-term settled (5+ years, maintenance only) | ~15-20% | 🟡 Likely |

> **Evidence: ⚠️ Assumption to 🟡 Likely.** Dựa trên behavior inference (dict-heavy usage → settled learners) + review quotes. Không có direct data.

### 7.3 Implication

Mazii JP user lifecycle dominant là **"settled student/worker maintaining Japanese proficiency"**. Khác với "new arrival shock" hypothesis. Positioning cần fit "ongoing learning companion" rather than "survival guide for newcomers".

---

## 8. Framework Analysis — JTBD + SDT

### 8.1 Jobs-to-be-Done

**Mazii JP users đang "thuê" Mazii để làm gì?**

| Job type | Job statement | Evidence | Competing alternatives |
|----------|--------------|----------|----------------------|
| **Functional (primary)** | *"Tra từ/cụm tiếng Nhật nhanh để đọc/hiểu/viết"* — daily dictionary lookup | 43% views, 75% of pure feature usage | MOJi辞書 (dict pure), Jisho (EN-first), built-in iOS/Android dict |
| **Functional (secondary)** | *"Củng cố từ vựng đã lookup để nhớ được"* — flashcard + learning | 3% flashcard + 4% learning views | Anki, Quizlet, Renshuu |
| **Functional (tertiary)** | *"Ôn thi JLPT để xin visa/học bổng/công việc"* | 3.2% JLPT views, higher in peak seasons | Migii (pure JLPT), Todaii |
| **Social** | *"Chứng minh tiến bộ tiếng Nhật cho nghiệp đoàn/gia đình/bạn bè"* | Community pages 0.8% + review language patterns | JLPT certification ecosystem |
| **Emotional** | *"Cảm thấy đồng hành, không lạc lõng khi học tiếng Nhật"* | Review quotes: *"đồng hành"*, *"cảm ơn"* | Không competing alternative rõ |

**Key insight**: Functional primary job = **Dictionary**. Social + Emotional jobs = **Learning/Companion**. 

"Life survival" KHÔNG phải job Mazii được "thuê" để làm — OCR + Translate tổng 1.1% views = user không hire Mazii cho việc này.

→ **JTBD confirms positioning = Learning Companion với Dictionary utility core.**

### 8.2 Self-Determination Theory (SDT)

3 nhu cầu bẩm sinh (Autonomy, Competence, Relatedness) — Mazii delivery thế nào cho JP users?

| Need | Mazii delivery hiện tại | Evidence | Gap |
|------|------------------------|----------|-----|
| **Autonomy** | User chọn pace, chọn feature (dict hay flashcard hay JLPT) | Feature mix đa dạng, tự quyết | ✅ Tốt |
| **Competence** | Flashcard progress, JLPT mock test results, vocabulary saved | ServiceCardContainer 58K users, FlashcardVC 11K, JLPTPrepareTestVC 11K | 🟡 Moderate — visible progress limited |
| **Relatedness** | Community pages (CỘNG ĐỒNG HỌC TIẾNG NHẬT CÙNG MAZII) 99K views | Small base (3,864 active users) | ⚠️ Weak — community presence nhỏ |

**SDT analysis cho positioning decision:**

- **Life tools positioning** (survival frame) → không thỏa mãn SDT needs tốt. "Survival" = utility, không phải intrinsic motivation driver. Autonomy OK, Competence weak (survival không có progress metric), Relatedness weak (alone with OCR).
- **Learning Companion positioning** → align SDT tốt hơn. Autonomy (tự chọn pace), Competence (progress visible qua JLPT/flashcard), Relatedness (community voice VN expats).

→ **SDT supports Learning Companion > Life tools** for sustainable engagement.

---

## 9. Positioning Recommendation

### 9.1 Summary table — 3 options revisited

| Option | Internal usage support | External brand support | TAM | Competitive position | Verdict |
|--------|----------------------|----------------------|-----|---------------------|---------|
| **Dictionary primary** | 🟢 Very strong (43% views) | 🟢 Strong (Mazii ASO "辞書" title) | Large | ⚠️ Red ocean — MOJi revenue leader | Ceiling capped |
| **Learning Tools primary** | 🟢 Strong (43% dict + 14% study = 57% = Learning in broad sense) | 🟢 Strong (top JLPT/Vietnamese learner lists) | Medium | ⚠️ Migii owns JLPT, but Mazii has combo unique | **RECOMMENDED** |
| **Life Tools primary** | 🔴 Weak (OCR 0.5% + Translate 0.6% = 1.1%) | 🔴 Weak (Yomiwa/Google own) | Medium but different TA | ⚠️ Blue ocean but Mazii no moat | **NOT RECOMMENDED** |

### 9.2 Recommended: Learning Companion with Dictionary-first ASO layer

**Core positioning:**
> *"Mazii — Your Japanese Learning Companion.*
> *Dictionary + Study + Practice, in one app."*

**Positioning breakdown theo layer (nhất quán với framework em đề xuất ở conversation):**

| Layer | Primary message | Audience | Rationale |
|-------|----------------|----------|-----------|
| **ASO organic (iOS + Android)** | Dictionary hero (辞書, Japanese Dictionary) | Search intent users — high CVR | Align với 43% actual usage + search intent volume |
| **Paid Ads + KOL + Brand** | Learning Companion + "Easy Life in Japan" emotional frame | Expat VN/ID/TW + study-oriented foreigners | Differentiate vs Migii (pure JLPT) + MOJi (pure dict) |
| **Seasonal campaign** | JLPT prep hero | JLPT takers (T6-T7, T11-T12) | Catch peak demand, 3.2% usage jumps significantly in peak |

### 9.3 Critical distinction — Message vs Category

Leader MKT's message **"Easy Life in Japan"** vẫn **rất tốt** như EMOTIONAL FRAME.

Nhưng nó KHÔNG bằng "Mazii là Life tool". Phân biệt:

- ✅ **"Life in Japan becomes easier because you learn Japanese faster with Mazii"** — Learning Tool với Life-use-context framing
- ❌ **"Mazii is your life companion in Japan — scan menus, decode signs, navigate daily life"** — Life Tool positioning (conflicts with 0.5% OCR usage reality)

Message của Leader MKT có thể giữ. Category positioning cần stay Learning.

### 9.4 Dictionary ≠ abandon

Dictionary là **43% actual usage** → phải giữ nó làm ASO + organic foundation. Không promote làm BRAND primary (ceiling capped vs MOJi), nhưng KHÔNG BẮT BUỘC abandon.

**Layered approach (nhất quán đề xuất ở conversation):**
- Dictionary = ASO organic foundation (catch search intent)
- Learning Companion = Paid/Brand/KOL positioning  
- JLPT = seasonal tactical

---

## 10. Self-Challenge — Devil's Advocate Section

Trước khi finalize, em đã tự challenge 4 điểm yếu chính của analysis:

### 10.1 "Dict dominant 43% có thể do product design, không phải user need"

**Challenge**: Mazii mở app = Search screen. User lookup 1 từ rồi close = tính 1 view. Selection bias?

**Counter-evidence**:
- Views/User ratio SearchVC = 12.3 = user lookup TRUNG BÌNH 12 từ per session, không phải 1. Sticky behavior.
- 617K active users Dictionary vs 25K OCR → 24.7× gap. Không thể giải thích hoàn toàn bằng UI design default.
- Nếu user không cần dict, họ sẽ tap nơi khác (home, JLPT, flashcard). Data cho thấy họ stay in dict.

**Verdict**: Selection bias có nhưng không đủ explain 43%. Dict IS dominant.

### 10.2 "OCR 0.5% có thể do entry point khó tìm, không phải user không cần"

**Challenge**: OCR embedded trong Translate tab, 2 taps depth. Maybe users want OCR but can't find it.

**Counter-evidence**:
- 25K active users found OCR trong 27 ngày → discoverable
- 3.2 views/user OCR = user tried, không return = not value, not discoverability issue
- 0 mentions "OCR"/"camera" trong 6,450 VN reviews → user không kỳ vọng Mazii cho OCR
- External: Yomiwa brand = OCR; Mazii brand ≠ OCR in user perception

**Verdict**: UX có thể improve, nhưng core issue là Mazii user segment không prioritize OCR. Fixing UX won't move needle 5-10× to make OCR hero.

### 10.3 "JP users như VN users có thể là artifact của data collection"

**Challenge**: 60% feedback form language = vi (global). Japanese natives + Chinese residents có thể không submit feedback in-app. Họ có thể behave khác.

**Counter-evidence**:
- Firebase GA4 data là **screen views**, không phải voluntary feedback. Bias thấp hơn.
- Data collected theo country (GA4 geo-location), không theo user language → bao gồm tất cả nationalities in Japan.
- 2.14M active users trong JP cho period, đủ sample size.

**Limitation**: Không biết breakdown Japanese natives vs Vietnamese expats vs Chinese residents behavior split. Có thể natives dùng Dict ít hơn, dùng learning features nhiều hơn. Cần Firebase user language cross-tab để confirm.

**Verdict**: Aggregate finding valid (Dict dominant, OCR low). Nationality cross-tab = data gap cần P1 research.

### 10.4 "Sampling period 27 ngày có thể không cover JLPT peaks"

**Challenge**: T3-T4 không phải JLPT peak (T6-T7, T11-T12 là peak). JLPT usage 3.2% trong data có thể jump to 10-15% trong peak → rebalance positioning.

**Counter-evidence + validation needed**:
- Research 13/04 confirmed JLPT seasonality existing
- Ngay cả ở peak, JLPT vẫn là seasonal spike — Dict baseline vẫn dominant year-round
- Positioning dựa trên baseline usage, seasonal campaigns dành cho JLPT peaks

**Verdict**: Seasonal JLPT campaigns OK, nhưng không shift year-round positioning. Recommend: **verify với 12-month data** trước final commit.

### 10.5 Additional challenge: "Present user ≠ Future user"

**Challenge**: Analysis dựa trên CURRENT Mazii JP users. Nhưng strategy có thể muốn TARGET future/new users (Chinese, Korean, Nepalese — under-indexed). Ở those segments, OCR/survival intent có thể mạnh.

**Counter-response**:
- Đúng. Nhưng rebrand sang Life tools để target Chinese/Korean = vẫn phải build localization + social presence ở China/Korea trước (zero touchpoint hiện tại).
- Rebrand Mazii global = risk mất VN core + gain questionable.
- Nếu muốn target new segments → localized products + localized positioning (e.g., Mazii Chinese variant với Life tool angle) thay vì rebrand master brand.

**Verdict**: Multi-market rebrand = risk. Keep master positioning Learning Companion; test Life tool angle as SUB-campaign for new-segment expansion (experiment, don't commit).

---

## 11. Data Gaps + Next Research

### 11.1 Gaps quan trọng nhất

| Gap | Severity | Recommended next research |
|-----|----------|---------------------------|
| Firebase user language × screen cross-tab (JP user by nationality behavior split) | P0 | Extract Firebase custom dimension `user_language` in Japan geo; compare Dict/JLPT/OCR usage per language |
| 12-month seasonal validation (JLPT peaks T6-T7, T11-T12) | P0 | Extract Page/Screen by country cho rolling 12 months → verify positioning conclusion |
| Active user nationality survey (Mazii JP users thực sự) | P1 | In-app survey 1,000 JP users: "quốc tịch + purpose dùng Mazii" |
| OCR churn cohort analysis | P2 | Users tried OCR → did they return? How many → convert to paid? |
| Chinese/Korean expansion opportunity | P2 | Separate research — KB jp.md đã note zero touchpoint gap |

### 11.2 Validation experiments recommended

Nếu Leader MKT vẫn muốn test "Life tools" hypothesis:

**A/B test (không commit, chỉ experiment)**:
- Paid Ads creative: "Life tools" angle (OCR demo + Japan daily life) vs "Learning Companion" angle (dict + study + progress) vs current
- Metric: CTR, CVR, D7 retention, effective CPI
- Budget: 20% of JP paid budget for 4 weeks
- Decision rule: nếu Life tools variant has >30% better D7 AND <10% worse CVR → consider partial shift; nếu không → không shift

---

## 12. Action cho Leader MKT

### 12.1 Decision framework để Leader MKT commit

Trước khi commit strategy "Defense & Monet + Life tools":

| Câu hỏi | Trả lời từ research này |
|---------|-------------------------|
| Mazii JP users là ai? | VN dominant (~40-50%), JP natives (~20-25%), other foreigners (~25-30%). 🟡 Likely |
| Intent chủ đạo là gì? | Dictionary lookup (43% views, 75% pure feature). Learning/Study secondary (14%). OCR 0.5%. ✅ Verified |
| "Life tools" fit với user base hiện tại không? | ❌ NO. OCR + Translate = 1.1% of views. Hypothesis unsupported by actual behavior. |
| Nên shift sang Life tools primary? | ❌ Recommend AGAINST. Rebrand risk cao, TAM mới không có moat (Yomiwa/Google own), TAM hiện tại rebrand confusion. |
| Nên giữ positioning nào? | 🟢 "Japanese Learning Companion" với Dictionary ASO + Learning brand layer. Message "Easy Life in Japan" OK như emotional frame, KHÔNG như category shift. |

### 12.2 Strategy revised suggestion (high-level, không cụ thể action)

Leader MKT strategy cũ có 3 parts: Defense | Monet | Key message "Easy Life in Japan".

**Recommended revision:**
- **Keep**: Key message "Easy Life in Japan" (vẫn tốt) — EMOTIONAL FRAME
- **Keep**: Defense core keyword Brand + Dict (align với 43% usage)
- **Revise**: "Life tools primary positioning" → "Learning Companion primary + Dictionary ASO + Life-use-context messaging"
- **Add**: Verify monetization angle cụ thể (Monet component hiện chưa clear trong strategy)

---

## Nguồn dữ liệu đầy đủ

**Internal:**
- `Raw Data/Product Performance Metrics/Page_title_and_screen_class_by_country.csv` (Firebase GA4, T3-T4/2026)
- `Raw Data/app_review_from_2025.csv` (10,809 in-app feedback rows)
- `Raw Data/_filtered/app_reviews_2025-Q1.csv`, `app_reviews_2026-01.csv`
- `knowledge-base/insights/jp.md` (baseline context)
- `knowledge-base/strategy/positioning-jp.md` (OCR hypothesis)
- `knowledge-base/strategy/positioning-global.md` (cross-market context)
- `Reports/Research/jp_research_all_20260413_foreigners-in-japan.md` (market foundation)

**External:**
- [Mazii App Store listing](https://apps.apple.com/us/app/mazii-dict-to-learn-japanese/id933081417)
- [Mazii Google Play listing](https://play.google.com/store/apps/details?id=com.mazii.dictionary)
- [Best Japanese dictionary apps 2025 — CotoAcademy](https://cotoacademy.com/best-japanese-dictionaries-2019-apps-paper-electronic/)
- [Essential apps for foreigners Japan 2025 — Japan Living Life](https://japanlivinglife.com/articles/essential-apps-foreigners-japan)
- [Top JLPT apps 2025 — Migii](https://migii.net/en/blog/jlpt-application)
- [Top 10 Japanese learning apps — JLPT Samurai](https://jlptsamurai.com/2026/01/02/top-10-best-free-japanese-learning-apps-that-actually-work/)
- [Translation apps for living in Japan — Jobs in Japan](https://jobsinjapan.com/living-in-japan-guide/your-digital-lifeline-the-best-translation-apps-for-living-in-japan/)

**Frameworks reference:**
- `.claude/skills/researcher/references/behavioral-frameworks.md` (JTBD + SDT theory)
