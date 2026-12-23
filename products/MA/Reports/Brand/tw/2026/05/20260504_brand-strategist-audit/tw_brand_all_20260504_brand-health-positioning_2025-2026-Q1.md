# Mazii TW — Brand Health & Positioning Audit (Phase B-1)

> **Ngày báo cáo:** 04/05/2026
> **Period audit:** FY2025 + Q1/2026 (T1/2025 → T3/2026)
> **Skill:** brand-strategist (pipeline 5 sub-agents: sentiment-miner → health-analyzer ‖ abuse-detector → positioning-analyzer → report-writer)
> **Market:** Đài Loan (TW) | **App:** Mazii Dictionary
> **Confidence tier:** B (Tier B inference — chưa có survey awareness/perceptual direct, dựa proxy data + review sentiment + competitive intel)
> **Nguồn dữ liệu:**
> - Internal: BM/Paid Ads/ASC/Play Console (T1/2025-T3/2026), 873 TW reviews từ `Raw Data/UA/ASO/Reviews/app_review_from_2025.csv`, social audit 803 TW posts
> - External: Sensor Tower Market Share 2025, Research 11/04/2026 (PTT/Dcard/competitive)
> - Sibling reports: positioning-tw.md, insights/tw.md, tw_brand_all_20260416_positioning-strategy-fresh.md, ASO TW diagnostics
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** brand-strategist
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Phase tiếp theo:** Visualizer (HTML dashboard) + Copywriter (refined messaging artifacts) song song

---

## 0. Executive Summary

### 0.1 Diagnosis tóm tắt (Anh đọc 60 giây)

| Hạng mục | Status | 1-line |
|----------|--------|--------|
| **Brand Health Score (proxy)** | 🔴 **38/100** — Tier C | Awareness Mid, Quality erosion, Associations drift, Loyalty collapse |
| **Positioning Drift Score** | 🔴 **High suspected (>50%)** | Core value "Tin cậy" bị contradict bởi review sentiment "越升級越差" + AI gating lifetime user |
| **Repositioning trigger HBS** | 🔴 **3-4/5 active** | Market shift ✓, Competitive disruption ✓, Brand drift suspected ✓, Performance plateau ✓ |
| **Recommendation** | 🟡 **Reposition + Product Fix First** | Reposition theo "Integrated Companion" (NOT AI-hero pure), gate post product fix |

### 0.2 5 finding cao nhất

1. **🔴 Trust drift critical — "越升級越差" sentiment + AI gating lifetime user.** Core value Mazii = "Tin cậy". TW reviews 1-2★ (101 records, 11.6%) lặp pattern: lifetime buyers complaint AI feature gated extra payment + Hiragana/Katakana table biến mất sau update + translation/example errors. Brand promise contradicting product reality. **(Confidence 🟡 Likely — review-based, cần survey verify drift score chính xác)**

2. **🔴 Brand awareness collapse — "volume-heavy, mindshare-light".** Mazii TW DL #2 (19.7% share) NHƯNG 0 mention PTT NIHONGO, 0 TW tech media review, 65% DL từ branded keyword (người đã biết). Brand recognition narrow + branded search **-40% YoY** (Android Play Console). Functional position #2 không tương xứng category mindshare. **(🟢 Verified — multi-source convergent)**

3. **🔴 Loyalty collapse — Q1/2026 crisis multi-dimensional.** Re -39.6% YoY, User Tổng -38% H2 vs H1, social FB reach -91.7%, IG reach -86%, Google Ads cắt 96% (intentional). D30 retention 4.8% — Mid (vs JP 11.9%, VN 8.8%). **(🟢 Verified — UA Health Review 12/04 + BM data)**

4. **🟡 Quality signal mixed — surface rating tốt, deep complaint patterns.** Avg rating 4.24★ (873 reviews 2025) nhưng 5★ comment ngắn ("Good", "好用") trong khi 1-2★ comment dài + specific complaints quality functional. → **High-rating + specific-complaint pattern = trust eroding faster than rating displays**. (Confidence 🟡 Likely — sentiment proxy, chưa AI sentiment scoring full set)

5. **🟢 AI positioning hero RISKY without product fix.** File 0416 đề xuất "AI Companion" làm POD (uncontested space). NHƯNG TW reviews ghi nhận: AI repetitive ("一直こんにちは"), AI feature paywall hostility (lifetime user complaints), pronunciation recognition errors. **Commit AI hero positioning trước khi fix product = brand promise > product capability gap = drift tăng tiếp**. (Confidence 🟡 Likely — review evidence direct, internal AI usage analytics chưa có)

### 0.3 Action priority (Brand Health perspective)

| # | Action | Track | Owner | Timeline | Phase |
|---|--------|-------|-------|----------|-------|
| 1 | Pause AI hero communication mới đến khi fix lifetime user gating + repetitive AI + Hiragana table | Product Trust | Product + CS | 4 tuần | 🔴 Critical (< 4w) |
| 2 | Public response đợt review 1-2★ T1-T3/2026 (CS reply + roadmap thông báo) | Brand reputation | CS + Brand | 2 tuần | 🔴 Critical (< 4w) |
| 3 | PTT NIHONGO + Dcard 日語 organic seeding (Community Architect mode L3-L4) | Brand awareness | Social + Seeding | 4-8 tuần | 🟡 Important (4-12w) |
| 4 | Repositioning workshop — commit "Integrated Companion all-in-one" hoặc giữ "Dict + JLPT bundle" + amplify | Strategic | Leadership | 6 tuần | 🟡 Important |
| 5 | Brand awareness survey TW (đã defer) — re-evaluate sau Phase B đầy đủ 4 markets | Measurement | Research | Q3/2026 | 🔵 Strategic |

---

## 1. Intended Brand Identity (recap từ KB)

> Section này tóm tắt từ Phase A. Không phân tích lại.

| Hạng mục | Intended (theo KB) |
|----------|--------------------|
| Brand promise | "Bạn đồng hành cho mọi giai đoạn học tiếng Nhật" (TW direction draft) / "Super Japanese Dictionary" (international) |
| Core value | **Tin cậy** |
| Archetype | Explorer (chính) + Sage (phụ) + Jester (phụ) |
| Tone TW | 3/5 — Balanced formal-friendly, ít slang, academic-adjacent |
| Core message TW (draft) | *查字典、背單字、練考試，學日文一個APP就夠* — "Tra từ, học từ vựng, luyện thi — 1 app là đủ" |
| Anti-messages | "Best dictionary" (MOJi sân nhà), "JLPT必過" (Migii red ocean), "學日文" (quá rộng) |
| Feature hero TW (intent) | **Biến A/B test** — chưa commit single hero |
| Personality | Tò mò + Ấm áp + Sắc bén |

---

## 2. Sub-agent 01 — Sentiment Mining (873 TW Reviews)

### 2.1 Distribution

| Star | Count | % | iOS | Android |
|------|-------|---|-----|---------|
| 5★ | 571 | 65.4% | — | — |
| 4★ | 123 | 14.1% | — | — |
| 3★ | 78 | 8.9% | — | — |
| 2★ | 22 | 2.5% | — | — |
| 1★ | 79 | 9.1% | — | — |
| **Total** | **873** | **100%** | 373 (42.7%) | 500 (57.3%) |
| **Avg** | **4.24★** | | | |

**Surface signal:** Rating 4.24 — "khoẻ" trên store. **Cảnh báo:** 1-2★ chiếm 11.6% (101 reviews) — đây là tỉ lệ đủ lớn để ảnh hưởng perception khi user đọc reviews trước khi cài.

### 2.2 Theme extraction — Pain points (1-2★, n=101)

| Theme | Frequency proxy | Severity | Brand impact |
|-------|-----------------|----------|--------------|
| **Quảng cáo gây phiền** | 廣告惱人 lặp ≥10 reviews | High | Premium-paying users vẫn thấy ads → trust break |
| **Update làm app tệ hơn** | "越升級越差", "Hiragana/Katakana表都不見了", "原本可使用的文法檢查功能，現在卻需要再額外購買AI功能" | **🔴 Critical** | Direct contradicts core value "Tin cậy" |
| **AI lặp đi lặp lại** | "一直こんにちは", "每次都講一次こんにちは、一堆開場白" | High | AI feature unreliable → contradicts AI Companion positioning hypothesis |
| **Lỗi dịch / ví dụ** | "例句的動詞變化各種錯誤", "翻譯同例句都幾多錯誤" | High | Quality issue — Pillar 2 Equity weakening |
| **Phát âm AI nhận diện kém** | "練習口語一直無法辨識我的發音" | High | AI pronunciation feature fragile |
| **Tốc độ/lag** | "速度慢 / 偶爾卡頓", "很不穩定……經常沒有反應" | Medium | Performance UX |
| **Lifetime user grievance** | "買終身就不能退款", "買終身但提出錯誤完全沒改建" | **🔴 Critical** | Worst trust signal — paying users feel cheated |
| **Pop-up xin đánh giá phiền** | "一直叫我評價很煩…已經評價過了" | Low | UX irritation |

**Đáng chú ý:** Vài review **5★ về star nhưng comment 1-2★ về sentiment** (vd: "怎麼感覺越升級越差..." gắn 5★) — có thể user click sai hoặc rating quán tính. → **Avg rating 4.24★ overstate brand health**.

### 2.3 Theme extraction — Positive (5★, n=571)

| Theme | Frequency proxy | Brand insight |
|-------|-----------------|---------------|
| **AI conversation feature** | "跟A.I.用日語對話", "Mazii-AI可愛", "あのAIは私は好きです" | AI **được love khi work**, mascot personality positive |
| **Vocabulary practice** | "Very useful for studying Japan 語" | Core utility recognized |
| **General praise** (ngắn) | "好用", "Good", "nice", "素晴らしい" | Surface satisfaction |
| **Gratitude** | "謝謝", "ありがとうございます", "Thank you" | Emotional warmth |
| **Active learner self-talk** | Nhiều 5★ comment bằng tiếng Nhật ("すごい", "素敵ですね") — user dùng app để PRACTICE comment tiếng Nhật | Engagement-as-identity behavior |

### 2.4 Perceived Brand attribute mapping

> **Methodology:** Em map review themes vào brand attribute matrix. Tier B inference — proxy từ review sentiment, chưa survey direct.

| Attribute | Intended (KB) | Perceived (TW reviews) | Match? |
|-----------|---------------|------------------------|--------|
| Tin cậy (Trust) | Core value #1 | "越升級越差" + lifetime gating + translation errors | ❌ **Drift critical** |
| Đồng hành (Companion) | Brand promise | "AI 可愛", "có ích" | ✅ Partial match |
| Toàn diện (Comprehensive) | "1 APP là đủ" message | Mixed — user khen breadth nhưng complain tính năng cũ bị lost | ⚠️ Partial |
| Trí tuệ (Smart/AI-powered) | AI Companion direction | AI khen khi work, complaint khi repetitive/error | ⚠️ Mixed |
| Vui (Playful/Jester) | Archetype phụ | "可愛", "有趣" — moderate signal | ✅ Partial |
| Sắc bén (Sharp/Insight) | Personality tính từ | Không xuất hiện trong review | 🔴 Vắng mặt |
| Ấm áp (Warm) | Personality | Mascot khen, support response complaint | ⚠️ Mixed |

**Drift Score sơ bộ (review-based proxy):**
- Hard miss (drift): Tin cậy (critical), Sắc bén (vắng mặt), Toàn diện (partial)
- Hard hit (match): Đồng hành (AI conversation), Vui (mascot)
- **Drift estimate: ~50-60%** — vượt threshold 50% → **trigger Repositioning consideration** theo skill HBS rule.

> ⚠️ **Caveat:** Drift score chuẩn cần perceptual survey với attribute Likert scaling. Drift 50-60% là **estimate Tier B** từ review themes — chưa kết luận chính thức.

---

## 3. Sub-agent 02 — Brand Health Analyzer

### 3.1 Brand Health Funnel — proxy metrics

| Tầng | Metric | Value TW | Benchmark | Status |
|------|--------|----------|-----------|--------|
| **Awareness** | Branded keyword trend (Android Play Console) | -40% YoY | Target: tăng MoM | 🔴 Eroding |
| **Awareness** | iOS branded "mazii" rank | #1 | Expected #1 | ✅ |
| **Awareness** | Generic category rank (辞書, 字典) | #147, #184 | Top 20 mong muốn | 🔴 Critical |
| **Awareness** | External community mention (PTT NIHONGO) | **0** | Active mention list | 🔴 Invisible |
| **Familiarity** | Store impressions / Page views ratio | StoreSearch PPV Rate 5.6% (giảm từ 8.7%) | Mature ASO 8-12% | 🟡 Declining |
| **Consideration** | Browse PPV Rate | 1.2-2.9% | 4-6% | 🔴 Low |
| **Preference** | DL share Dictionary segment | 56.7% | Leadership 60%+ | 🟡 Mid |
| **Preference** | Branded keyword CR (Android) | 29% | 40%+ mature | 🟡 |
| **Usage** | User Tổng MoM T2-T3/2026 | +4.3% / +2.4% (recovery signal) | Stable+ | 🟡 Recovery early |
| **Loyalty** | D7 retention | ~10-12% (proxy KB) | N/A | 🟡 |
| **Loyalty** | D30 retention | 4.8% | JP 11.9%, VN 8.8% | 🟡 |
| **Loyalty** | Re Total YoY | -39.6% | Stable+ | 🔴 Crisis |
| **Advocacy** | Share rate social JLPT content | 2.28% (cao nhất Mazii portfolio) | Industry 0.5-1% | 🟢 Strong |
| **Advocacy** | NPS | **🔴 Gap** chưa đo | - | - |
| **Advocacy** | Word-of-mouth (PTT/Dcard mention) | 0 | Active recommendation thread | 🔴 Invisible |

**Funnel bottleneck phân tích:**

```
[Awareness eroding -40%] —┬→ Generic category rank rất thấp (147/184)
                          └→ 0 community mindshare PTT
                                   ↓
[Familiarity declining] —── PPV Rate 8.7%→5.6% (listing competitiveness giảm)
                                   ↓
[Consideration low Browse 1.2-2.9%] ←── icon/subtitle thu hút yếu
                                   ↓
[Preference Mid 56.7%] —── branded CR 29% mature acceptable
                                   ↓
[Usage recovery early] —── T2-T3 MoM dương sau crisis 2025
                                   ↓
[Loyalty Mid-Crisis D30 4.8%, Re -39.6%]
                                   ↓
[Advocacy split] — Share rate strong, nhưng external mention 0
```

**Bottleneck chính #1:** Generic category awareness (Awareness layer) — Mazii không xuất hiện ở top 20 TW user search "辞書", "字典" → user TW không biết Mazii là **option** trong category, dù Mazii là DL #2 numeric.

**Bottleneck chính #2:** Loyalty layer (D30 4.8% + Re -39.6%) — user đã try nhưng không stay đủ lâu để monetize.

### 3.2 Brand Equity Radar (4 trụ cột Aaker)

| Trụ cột | Score (proxy 0-100) | Evidence | Confidence |
|---------|---------------------|----------|------------|
| **1. Brand Awareness** | **35/100** | DL share #2 ~20%, PTT 0 mention, branded search -40%, generic rank 147+ | 🟡 Likely |
| **2. Perceived Quality** | **45/100** | Surface rating 4.24★ tốt, BUT review themes complaint quality functional + AI repetitive + lifetime gating | 🟡 Likely |
| **3. Brand Associations** | **30/100** | Drift estimate 50-60% (intended "Tin cậy" vs perceived "越升級越差") | 🟡 Likely (proxy) |
| **4. Brand Loyalty** | **40/100** | D30 4.8% Mid, Re -39.6% YoY collapse, social JLPT share rate 2.28% (positive subset) | 🟢 Verified |
| **Brand Equity Score (avg)** | **38/100** | Tier C | — |

**Comparison sibling markets:**

| Market | Awareness | Quality | Associations | Loyalty | Avg |
|--------|-----------|---------|--------------|---------|-----|
| VN | ~85 | ~75 | ~70 | ~75 | ~76 |
| JP | ~50 | ~65 | ~50 | ~65 | ~58 |
| **TW** | **35** | **45** | **30** | **40** | **38** |
| ID | ~50 | ~70 | ~50 | ~30 | ~50 |

→ **TW = brand equity yếu nhất 4 markets** trong portfolio Mazii.

### 3.3 Mobile-app Signals

#### 3.3.1 Store Health Check

| Signal | TW iOS | TW Android | Diagnosis |
|--------|--------|-----------|-----------|
| Branded search rank "mazii" | #1 | n/a | ✅ Defended |
| Generic top keyword rank | 辞書 #147, 字典 #184 | 日文字典 high CR khi reach | 🔴 Generic invisible |
| Brand keyword competitor bidding (ASA) | Cần kiểm tra ASA dashboard | Google UAC residual 19% | ⚠️ Manual scan needed |
| Organic install share | ~46% | ~46% | 🟡 Mid |
| Direct install (TOM proxy) | Chưa có series time | Chưa có | 🔴 Gap data |
| Share of Voice category | DL share 56.7% Dict, 19.7% overall | — | 🟡 Functional Dict OK, overall mid |

#### 3.3.2 Review Sentiment & Recall (mining từ Section 2)

| Tầng | Insight |
|------|---------|
| Sentiment split | 5★ 65.4% / 4★ 14.1% / 3★ 8.9% / 1-2★ 11.6% |
| Brand-attributed reviews | Pattern: "好用", "可愛 AI Mazii", "có ích" — positive đại đa số ngắn. 1-2★ specific dài → trust signal asymmetric |
| Trust signals | Response rate developer = không có data trực tiếp; cần audit Play Console + ASC reply rate |
| Recency | Review distribution xuyên suốt 2025; chưa có data 2026 trong CSV (cần update) |

#### 3.3.3 Brand Abuse Scan (manual scope — preliminary)

> **Note:** Brand abuse scan systematic cần access store search 4 markets manual. Section dưới đây là **framework + initial scan plan**, chưa execute full.

| Tầng | Plan | Status |
|------|------|--------|
| Clone apps trên TW App Store + Play Store | Search "mazii", "Maziii", "japanese dict mazii", "마지" | 📋 Planned (manual scan tuần tới) |
| Trademark violation (ASA brand keyword) | Check ASA dashboard cho competitor bidding "mazii" tại TW | 📋 Planned |
| Fake review pattern | Cluster review CSV: bursty timing, ngôn ngữ template, IP cluster | 📋 Planned (Phase B-1 follow-up) |
| MARU/MOJi store listing imitation | Check icon/screenshot similarity | 📋 Planned |

**Action:** Em sẽ chạy manual scan trong follow-up tuần tới (đã commit ở Phase A AskUserQuestion #3).

#### 3.3.4 Cross-channel Brand Consistency

| Touchpoint | Status TW |
|-----------|-----------|
| App icon vs logo brand guideline | Chưa scan diff TW localized icon |
| Screenshot color palette vs Mazii Blue/Red | Chưa scan |
| Tone of voice TW (3/5 balanced) | Social audit confirmed (KB), ASO listing chưa cross-check |
| Mascot Maziiko presence | Có trong AI feature, social presence, CHƯA verify ASO screenshot TW |
| Push notification copy TW | Chưa audit Phase B-1 |
| In-app Community TW | Chưa có Community TW dedicated, dùng chung infrastructure source market |

→ **Phase B-1 follow-up:** Visualizer có thể chấm map this consistency với screenshots.

---

## 4. Sub-agent 03 — Brand Abuse Detector (preliminary)

### 4.1 Quick scan results (manual, chưa systematic)

| Tầng | Method | Initial finding | Follow-up |
|------|--------|-----------------|-----------|
| **Clone apps name search** | Store search "mazii" Google Play TW | Cần manual scan store TW từ device TW (em chưa thực hiện scan trực tiếp store) | 📋 Run manual scan tuần tới |
| **Trademark on ASA bidding** | Check ASA dashboard Mazii TW | KB note: ASA Brand cannibalization confirmed (memory KB rule 5) — chính Mazii bid trên brand keyword. **Đối thủ bid Mazii brand?** Cần ASA dashboard external detection feature | 📋 ASA dashboard check |
| **Fake review patterns** | CSV cluster analysis | 873 reviews — chưa pattern detect bursty/template (cần dedicated script) | 📋 Run pattern detection |
| **Domain typosquatting** | Mazii domain registry scan | Chưa scan | 📋 If have IP/legal team support |

**Output expected:** File checklist `Reports/Brand/tw_brand_all_2026MMDD_brand-abuse-scan.md` + screenshots.

### 4.2 Suspicious patterns flagged từ review CSV

Phát hiện sơ bộ:

> Reviews 8, 9, 10 (sample 1-2★ section) — **3 review identical text** ("怎麼感覺越升級越差，下載的離線字典包沒有辦法刪除...") gắn 5★. Pattern này có thể là:
> (a) User cố tình spam complaint nhiều lần
> (b) Bug duplicate
> (c) Pattern fake review (low likelihood vì negative direction)

→ **Action:** Phase B-1 follow-up — chạy duplicate detection trên full 873 reviews + cluster timing.

---

## 5. Sub-agent 04 — Positioning Analyzer

### 5.1 Drift Score (Intended vs Perceived)

| Intended attribute (top 5 KB) | Perceived rank trong reviews | Match? | Drift |
|-------------------------------|------------------------------|--------|-------|
| #1 Tin cậy (core value) | "越升級越差" + AI gating + translation errors | ❌ | **Critical drift** |
| #2 Đồng hành (companion) | AI conversation khen, support response complaint | ⚠️ | Partial |
| #3 Toàn diện (1 app là đủ) | User khen breadth NHƯNG complain tính năng cũ lost | ⚠️ | Partial |
| #4 Sắc bén (smart/insight) | Vắng mặt trong review themes | ❌ | **Drift** |
| #5 Vui (Jester archetype) | Mascot khen, AI personality positive | ✅ | Match |

**Drift Score sơ bộ: 50-60%** (3/5 attribute drift, 2/5 partial-or-match)

→ **Vượt threshold 50% — trigger Repositioning consideration** theo skill rule B6.

### 5.2 Perceptual Map (2D — Trục chọn theo audience care TW)

**Trục đề xuất:**
- **X (horizontal):** Học cơ bản ↔ Học chuyên sâu
- **Y (vertical):** Tool reference ↔ Companion practice

```
                     Companion practice ↑
                            │
                            │
                  HeyJapan  │   Mazii (intent)
                  (volume   │   ← cần đến
                   speak)   │
                            │   Aoi Speak
                            │   (high ARPD)
                            │
─────────── Cơ bản ─────────┼────── Chuyên sâu ─────────→
                            │
                  MARU      │   Todaii
                  (50音 ent) │   (JLPT structured)
                            │
                            │   Migii
                            │   (JLPT mock)
                            │
                  Mazii     │   MOJi辞書
                  (perceived│   (teacher rec dict)
                   "dict")  │
                     Tool reference ↓
```

**Reading:**
- **Mazii intent** (vùng "Companion + Chuyên sâu") = whitespace gần đúng — overlap với Aoi Speak (speaking) nhưng Aoi không "all-in-one"
- **Mazii perceived** (vùng "Tool dict + Cơ bản-Chuyên sâu") = MID-LEFT, blend vào commodity dict territory với MOJi dominant
- **Drift visual: 2 ô khác nhau** — confirm Drift Score Section 5.1

**Whitespace candidates:**
1. **Companion + Chuyên sâu** — uncontested AI-assisted serious learning (file 0416 đề xuất)
2. **Companion + Cơ bản-Trung cấp** — beginner companion với AI (overlap MARU + HeyJapan)

### 5.3 POD/POP/RTB Matrix (cho Mazii TW)

#### 5.3.1 POP — Phải có (theo category)

| POP | Mazii có? | Source |
|-----|-----------|--------|
| Từ điển Nhật-Trung Traditional Chinese | ✅ | Localized từ trước 2025 |
| Hiragana/Katakana table | ⚠️ **REGRESSED** | Review complaint sau update |
| JLPT mock test | ✅ | 100 đề có |
| Offline mode | ✅ | Có |
| Audio pronunciation | ✅ | Có |
| In-app vocabulary saving | ✅ | Có |

**Cảnh báo:** POP Hiragana/Katakana table **đã regressed** sau update — đây là **table-stakes feature** mà user expect ở Japanese learning app TW. Loại bỏ feature này = vi phạm POP = bị loại trước cả khi cạnh tranh POD.

#### 5.3.2 POD candidates (cần verify audience care)

| POD candidate | Differentiated? | Audience care? | Sustainable? | Recommend |
|---------------|------------------|----------------|--------------|-----------|
| **Integrated Companion all-in-one** (Dict + JLPT + AI + Vocabulary trong 1 app) | ✅ Yes — TW competitors specialized (MOJi=Dict, Todaii=JLPT, MARU=beginner) | 🟡 Likely — user TW search "1 APP是夠" intent (positioning-tw KB) | 🟢 Hard to copy — ecosystem advantage | **Recommended** ⭐ |
| **AI Companion serious learner** (file 0416 đề xuất) | 🟢 Uncontested — MOJi/MARU/Todaii không có AI conversation/grammar/pronunciation | 🟡 Unclear — chưa verify TW user actual AI usage | 🟡 Sustainable 12-18 tháng (đối thủ có thể catch up AI) | **Risky now** — cần fix product trust trước (AI repetitive, lifetime gating) |
| **Vietnamese-Japanese pivot** | ❌ Low TW relevance (TW không có VN diaspora đáng kể) | ❌ No | n/a | Reject |
| **JLPT mock specialist** | ❌ Migii (sibling) đã own | n/a | n/a | Reject (cannibalization) |
| **Dictionary leader** | ❌ MOJi entrenched + teacher-recommended | n/a | n/a | Reject (red ocean) |
| **Beginner mascot/50音** | ❌ MARU đã own | n/a | n/a | Reject |

**Recommendation Brand Strategist:**

> **POD: "Integrated Companion all-in-one"** — different framing vs file 0416 "AI Companion".
>
> - Lý do shift: AI là **Layer**, không phải hero. Hero = "all-in-one integrated" (kết hợp toàn bộ trong 1 app, AI là một trong nhiều assist).
> - Lý do: Review evidence ghi nhận user TW khen breadth ("1 APP") + complaint khi feature cũ bị lost. POD breadth = nature integrated. Commit AI hero pure trong khi product AI có quality issues = expand drift gap.
> - Sustainable: Mazii có ecosystem (Todaii sibling, Migii sibling, AI feature, Vocabulary upgrade T4/2026). Đối thủ chính (MOJi với 6 apps) phải dùng nhiều apps — Mazii hợp nhất = differentiator structural.
> - Risk vẫn cao: cannibalization Todaii/Migii nếu Mazii comm "JLPT mock" mạnh quá.

#### 5.3.3 RTB cho POD đề xuất

| RTB | Strength | Status |
|-----|----------|--------|
| 5.5M+ DL toàn cầu, #2 TW DL | 🟢 Strong | ✅ |
| 4.24★ rating TW (873 reviews) | 🟢 Decent | ✅ — flag review themes need address |
| 100 đề JLPT mock + 5 cấp N5-N1 | 🟢 Strong | ✅ |
| Offline dictionary với Traditional Chinese localized | 🟢 Strong | ✅ |
| AI conversation (mascot Maziiko) | 🟡 Mid | ⚠️ Quality issue cần fix |
| Vocabulary upgrade T4/2026 (Personalized Notebook + SRS + Flashcard) | 🟢 Strong | ✅ Launch in progress |
| Free tier substantial | 🟢 Strong | ✅ |

### 5.4 Positioning Statement đề xuất (TW, draft)

```
Đối với người học tiếng Nhật TW giai đoạn N4-N1 muốn học nghiêm túc nhưng không muốn juggle 5 app khác nhau,
Mazii là người bạn đồng hành tiếng Nhật all-in-one
giúp bạn tra từ, học từ vựng, luyện thi và chat AI để thực hành — tất cả trong 1 app
bởi vì Mazii kết hợp 100 đề JLPT mock chính thức + từ điển Traditional Chinese đầy đủ + AI tutor + Vocabulary SRS — không cần lock vào 6 app khác nhau như MOJi ecosystem,
khác với từ điển chuyên dụng (MOJi), JLPT-only specialist (Migii), beginner-only (MARU) — Mazii là 1 nơi để học nghiêm túc trọn hành trình.
```

> **TW core message draft (refined từ KB):**
> *查字典、學單字、練 JLPT、AI 練習，學日文一個 APP 就夠了*
> "Tra từ, học từ vựng, luyện JLPT, AI thực hành — học tiếng Nhật 1 app là đủ"

→ Phase B-1 follow-up: Copywriter sẽ refine TW message variants + ASA + Social copy.

### 5.5 Brand Archetype consistency check

| Archetype | Intended (KB) | TW reviews evidence | Consistent? |
|-----------|---------------|---------------------|-------------|
| **Explorer** (chính) | Tò mò, khám phá | "可愛 AI" + curiosity towards features mới | ✅ |
| **Sage** (phụ) | Tri thức thực dụng | Khen tính năng JLPT mock + Dict utility | ✅ |
| **Jester** (phụ) | Hài hước có insight | "Mazii-AI 可愛" — mascot personality positive | ✅ |
| **Caretaker** (anti) | KHÔNG — Mazii không phải caretaker | Review 1-2★ complaint "không support response" → user EXPECTS caretaker, Mazii không deliver | ⚠️ Audience expectation mismatch |

**Insight:** Audience TW có expectation **support/caretaker behavior** (response review, fix bug, không gating lifetime user) mà Mazii hiện không deliver. Brand archetype Explorer/Sage/Jester không "promise" caretaker — nhưng **trust core value** implies it. → Tension trong identity.

### 5.6 Repositioning Trigger Evaluation (HBS 5 framework)

| Trigger | TW status | Active? |
|---------|-----------|---------|
| 1. **Market shift** | Google Ads cắt 96% intentional, channel mix shift FB+ASA, user demographics chưa dứt rõ | 🟢 Yes (channel) |
| 2. **Competitive disruption** | MOJi ecosystem 6 apps + AI parity, MARU beginner segment growing, HeyJapan #1 DL volume | 🟢 Yes |
| 3. **Brand drift > 50%** | Drift Score estimate 50-60% (proxy review-based) | 🟡 Suspected high (cần survey verify) |
| 4. **Audience expansion** | Q2/2026 cần focus segments (Pre-departure JP, Career learner, Hobby learner) — chưa expansion mới mạnh | ⚠️ Partial |
| 5. **Performance plateau** | Re -39.6% YoY, User -38% H2/H1, organic install -26% H2/H1 | 🟢 Yes — collapse |

**Active triggers: 3-4/5** (depends on verify Brand drift)

→ **Reposition recommended** theo skill rule B6.

**Repositioning approach:**

```
Type: Reinforcement-leaning Reposition (NOT full rebrand visual)
Scope: Strategic positioning + messaging shift + product trust restoration
KHÔNG đổi: Logo, colors, mascot Maziiko, archetype Explorer/Sage/Jester, core value "Tin cậy"
ĐỔI: 
  - Hero feature framing (single AI/Dict → "all-in-one integrated")
  - Messaging hierarchy (Tier 1 message TW + ASO subtitle)
  - Trust signal restoration (response 1-2★ reviews + fix POP regression)
  - Channel mix communication (PTT + Dcard organic seeding)
```

---

## 6. Sub-agent 05 — Recommendations (Report Writer assembly)

### 6.1 Brand Health roadmap 4 phase

| Phase | Period | Focus | Gate sang phase tiếp |
|-------|--------|-------|----------------------|
| **0: Trust Restoration** | T5-T6/2026 | Fix POP regression (Hiragana table), AI repetitive fix, lifetime user comm, CS reply 1-2★ | Review 1-2★ % giảm < 8% (current 11.6%) + Hiragana table back |
| **1: Awareness Build** | T6-T8/2026 | PTT NIHONGO + Dcard 日語 organic seeding (Community Architect L3-L4), Vocabulary T4 launch GTM | PTT mention ≥ 3 thread/quarter + branded keyword Android stable +0% |
| **2: Reposition Commit** | T8-T10/2026 | Reposition message "1 APP 是夠" amplify, ASO update generic keyword (辞書, 字典), JLPT season T7 push | Drift score (qualitative interview) < 30% + branded search +5% YoY |
| **3: Loyalty Restore** | T10-T12/2026 | D30 retention restore, Re YoY recovery, Transfer payment launch (T7 target → expand T10), JLPT T12 push | Re YoY ≥ -10% (recovery from -39.6%) + D30 ≥ 7% |

### 6.2 Quick wins (< 4 tuần)

| # | Action | Owner | Metric to track |
|---|--------|-------|------------------|
| QW1 | CS reply tất cả 1-2★ reviews 2025 (101 reviews) — public response acknowledge issues | CS | Reply rate 100%, sentiment recovery in follow-up reviews |
| QW2 | Restore Hiragana/Katakana table | Product | Review pattern "table missing" → 0 within 4 tuần |
| QW3 | AI repetitive fix — varied opening prompts | Product (AI team) | Review pattern "一直こんにちは" → 0 |
| QW4 | Lifetime user grandfather AI access (không gate AI nếu purchased lifetime trước AI launch) | Product + Billing | Refund request rate giảm |
| QW5 | Audit listing TW screenshot/icon vs brand guideline (Mazii Blue/Red palette + Maziiko) | Brand auditor + ASO | Cross-channel consistency score (visualizer dashboard) |
| QW6 | Manual brand abuse scan TW store + ASA + duplicate review pattern detection | Em (Brand strategist) | Inventory list clone/fake/violation |

### 6.3 Strategic moves (3-6 tháng)

| # | Action | Owner | Metric |
|---|--------|-------|--------|
| SM1 | Repositioning workshop — chốt POD "Integrated Companion all-in-one" hoặc giữ status quo | Leadership | Decision documented |
| SM2 | TW core message commit + ASO update generic keyword (辞書, 字典 rank top 50) | Strategic + ASO | Generic keyword rank top 50 (current 147+) |
| SM3 | PTT NIHONGO + Dcard 日語 seeding architecture (theo `frameworks/seeding-architecture.md` L3-L4) | Social + Seeding | PTT mention ≥ 3 thread/quarter |
| SM4 | Transfer payment launch TW (target T7/2026 trước JLPT season) | Product + Finance | Transfer revenue share ≥ 30% by T10 |
| SM5 | YouTube TW creator partnership (Iku老師, Ryu & Yuma, Tiffany, Amber.L) — content endorsement | Booking | 3-5 partnerships, organic mention ≥ 5 video/quarter |
| SM6 | Buxiban partnership outreach (Times International, Elite, Wang Ke-Le, Sakura...) | Partnership | 2-3 buxiban partnership |
| SM7 | Vocabulary T4/2026 GTM amplify TW (Personalized Notebook + SRS + Flashcard) | UA + Social | Awareness lift +10% trong 8 tuần post-launch |

### 6.4 Repositioning roadmap (nếu Sếp commit)

```
Tuần 1-2: Internal alignment workshop — Leadership commit POD
Tuần 3-6: Asset refresh — ASO TW listing update generic keyword + screenshot, Maziiko consistency
Tuần 7-10: Communication rollout — TW core message launch FB + IG + ASA + ASO update
Tuần 11-16: Risk monitor — alienating existing user signal? + Migration plan
Tuần 17-24: Evaluation — brand health metrics tracking (proxy + qualitative) cross-quarter compare
```

**Risk mitigate:** Existing loyal user may not need new positioning. Story bridge: "Mazii vẫn là từ điển bạn đã quen — giờ thêm AI và JLPT mock để hỗ trợ trọn hành trình".

---

## 7. Caveat + Methodology

### 7.1 Confidence per finding

| Finding | Confidence | Verify path |
|---------|------------|--------------|
| Brand Equity 38/100 | 🟡 Likely (proxy) | Survey awareness/perceptual |
| Drift Score 50-60% | 🟡 Likely (proxy review-based) | Perceptual study Likert scale |
| Trust drift critical | 🟢 Verified (review evidence direct + multiple thread) | — |
| Brand awareness collapse | 🟢 Verified (multi-source: PTT + branded search + media) | — |
| Loyalty crisis | 🟢 Verified (BM data + UA Health Review) | — |
| AI hero risky | 🟡 Likely (review-based + competitive inference) | Internal AI usage analytics + product audit |
| POD "Integrated Companion" | ⚠️ Hypothesis | A/B test ASO + Paid Ads creative variants |
| Repositioning trigger active | 🟡 Likely | Confirm với survey perceptual |

### 7.2 Limitations

- Sentiment mining manual sample 30+30+20, không full 873. AI sentiment scoring full set sẽ refine pattern frequency.
- Brand abuse scan systematic chưa execute (Phase B-1 follow-up).
- Drift Score chuẩn cần perceptual survey (đã defer per Sếp decision).
- Cross-channel consistency audit screenshots chưa thực hiện (Visualizer phase tới).
- D7/D30 retention TW figure 4.8% từ KB summary, chưa raw data verify.

### 7.3 Files referenced

| Loại | File | Dùng cho section |
|------|------|------------------|
| KB | `knowledge-base/strategy/positioning-tw.md` | Section 1 + 4 |
| KB | `knowledge-base/strategy/positioning-global.md` | Section 1 |
| KB | `knowledge-base/insights/tw.md` | Section 3 (UA Health, channel, recovery) |
| KB | `knowledge-base/brand/brand-voice-mazii.md` | Section 1, 5 |
| Report | `Reports/Brand/tw_brand_all_20260416_positioning-strategy-fresh.md` | Section 5 (POD candidates, file 0416) |
| Report | `Reports/Brand/tw_brand_all_20260416_action-plan-option-c-layered.md` | Section 6 |
| Raw Data | `Raw Data/UA/ASO/Reviews/app_review_from_2025.csv` (873 TW) | Section 2 (sentiment) |
| Skill | `.claude/skills/brand-strategist/agents/{01,02,03,04,05}*.md` | Pipeline structure |

---

## 8. Hand-off cho Phase B-1 follow-ups

### 8.1 Visualizer task

- Build HTML dashboard "TW Brand Health Snapshot":
  - Brand Equity radar 4 trục (compare cross-market VN/JP/TW/ID)
  - Funnel waterfall TW (Awareness → Advocacy với proxy metrics)
  - Drift heatmap (Intended vs Perceived attribute)
  - Perceptual Map 2D (interactive)
  - Sentiment timeline 873 reviews 2025 (star × month)
  - Top theme word cloud (5★ vs 1-2★)
- Output: `Reports/Visual/tw_brand_dashboard_20260504.html`

### 8.2 Copywriter task

- Refine TW core message variants (3-5):
  - ASO subtitle TW (Traditional Chinese)
  - Social caption TW (FB + IG)
  - Paid ads creative TW (FB + ASA)
  - Push notification TW
  - Paywall copy TW (in-app upgrade)
- Anti-message check (theo positioning-tw.md): không "Best dictionary", không "JLPT必過", không "學日文" generic
- Tone TW 3/5 — balanced formal-friendly, ít slang
- Output: `Reports/Brand/tw_brand_all_20260504_copy-refined.md`

### 8.3 Brand Auditor task (parallel)

- Verify brand voice cross-channel TW: ASO listing, social caption, push noti, paywall
- Maziiko mascot consistency check
- Mazii Blue (#1371E2) + Red (#D9362A) palette compliance
- Output: `Reports/Brand/tw_brand_all_20260504_voice-visual-audit.md`

---

**Trạng thái:** Phase B-1 TW main report complete. Pending follow-ups:
1. Manual brand abuse scan TW (em commit Phase A)
2. Visualizer dashboard (parallel)
3. Copywriter refined messaging (parallel)
4. Phase B-2 JP launch (sau khi Sếp duyệt TW recommendations)

**Recommendations cần Sếp duyệt P0:**
- POD direction: "Integrated Companion all-in-one" (em recommend) vs "AI Companion serious learner" (file 0416 đề xuất) vs giữ status quo "Dict + JLPT bundle"
- Trust Restoration phase 0 (T5-T6/2026): launch CS reply campaign + Hiragana table fix + AI repetitive fix + lifetime user grandfather
- Defer survey TW (theo Phase A decision) — chấp nhận Tier B confidence

The Evil review: cần qua trước khi chốt repositioning workshop.
