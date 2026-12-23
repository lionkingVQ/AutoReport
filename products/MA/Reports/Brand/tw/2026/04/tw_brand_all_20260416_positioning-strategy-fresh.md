# Positioning Strategy — Đài Loan (TW) — Q2/2026

| Hạng mục | Thông tin |
|----------|-----------|
| Report Date | 16/04/2026 |
| Mode | B — Positioning Strategy (fresh, không dựa bản cũ) |
| Market | Đài Loan (TW) |
| Period đánh giá | 2025 full + Q1/2026 |
| Sản phẩm | Mazii (MA) |
| Nguồn dữ liệu | Sensor Tower Market Share 2025, ASC + Play Console T1-T3/2026, Social audit 803 bài T1/2025-T3/2026, Research report 11/04/2026, UA Health Review 12/04/2026, insights/tw.md |
| Phân tích bởi | Strategic Consultant |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Methodology note | KHÔNG đọc `positioning-tw.md` cũ và `tw_brand_all_20260414_positioning-strategy-key-message.md` — làm từ evidence độc lập theo yêu cầu tránh bias |
| Review | Cần qua The Evil trước khi finalize (Mode B bắt buộc) |
| Correction 16/04/2026 | **ASO TW đã full localized Traditional Chinese từ trước 2025** (title, subtitle, keyword field, short description, screenshot) — Leader MKT confirm. Các phân tích ASO trong báo cáo này đã được reframe: signals keyword rank erosion + PPV Rate decline KHÔNG phải do thiếu localize (đã localize) mà là quality signal / competitive pressure / keyword refinement gap. ASO diagnostic 12/04 có nội dung sai về current metadata state — flag trong `knowledge-base/data-notes/tw-aso-metadata-state.md` |

---

## Strategic Direction — Anh đọc 30 giây

| Hạng mục | Nội dung |
|----------|----------|
| **Key finding** | Mazii TW có vị thế mâu thuẫn: **#2 downloads** (19.2% share, 97K DL 2025) nhưng **vô hình trên community** (0 mention PTT, 0 TW media review). Brand recognition narrow — 65% DL từ keyword "mazii" (người đã biết), generic TW keywords coverage mỏng. Social JLPT content tạo share rate 2.28% — **cao nhất trong tất cả market Mazii** — chứng tỏ content JLPT đang resonance rất mạnh với audience TW nhưng không convert thành brand mindshare. |
| **Direction** | Shift từ "từ điển + học đa năng" (positioning hiện tại có thiên hướng feature bundle) sang **"Bạn luyện tiếng Nhật AI cho người học nghiêm túc"** — target học viên N4→N1 với AI-assisted practice (pronunciation + grammar check + JLPT mock) là hero differentiation, vì: (a) dictionary red ocean do MOJi, (b) JLPT learning cơ bản đã có Todaii + Migii trong ecosystem, (c) AI feature là uncontested space với MOJi/MARU. |
| **Top action** | Áp dụng Channel-Role Layered Hero (Pattern 4): ASO = hero "Dict + JLPT" match search intent 日文字典/日語/JLPT, Paid/Brand = hero "AI Companion" differentiation, Social = hero "JLPT identity + văn hóa" tiếp tục cơ chế share-as-identity đã proven. |
| **Confidence** | 🟡 **Medium-High** — Evidence behavior internal mạnh (social share rate, ASO CR, AppReferrer social), nhưng evidence AI feature usage internal CHƯA có (không có Firebase event tracking TW user dùng AI feature nào). Cần validate trước khi commit full. |
| **Risk** | (1) AI hype fatigue — user TW có thể đã saturate với ChatGPT/AI tools chung, không phân biệt Mazii AI. (2) Cannibalization ecosystem — Todaii + Migii cùng target JLPT. (3) Brand invisibility gốc rễ không được positioning giải quyết — cần community building song song. |

---

## 1. Current Positioning Audit (từ evidence, không đọc file cũ)

### 1.1 Mazii TW đang được user cảm nhận là gì?

| Source | Evidence | Implication |
|--------|----------|-------------|
| ASO keyword download (Android, 2025-Q1/2026) | "mazii" = 52% visitors (8,838/17,170), "日文" = 1,313, "日文字典" = 594, "日語" = 386 | Brand recognition có ở user đã biết Mazii (branded 52%), nhưng generic category coverage hẹp (只 ~2,300 visitors từ top 3 generic TW keywords) |
| PTT NIHONGO board (Research 11/04) | **0 mention xác nhận được** | Invisible trên forum chính của cộng đồng học tiếng Nhật TW |
| Dcard 日語 (Research 11/04) | Scattered, không phải default recommendation | Không có mindshare ở student community |
| TW tech media (Research 11/04) | **0 bài review** | Không có earned media, brand narrative do Mazii tự tạo |
| App Store ranking | ~#17 Google Play Education / ~#45 iOS Education | Mid-tier visibility |
| Actual download share 2025 | 97,735 DL / 509,809 tổng = **19.2%** DL share (rank #2 sau HeyJapan 103K) | Numeric #2 nhưng không tương xứng mindshare |
| Actual revenue share 2025 | $57,216 / $466,879 = **12.3%** Rev share (rank #4 sau Todaii, MOJi, HeyJapan) | ARPD thấp hơn Todaii + MOJi + Aoi Speak → monetization dưới tiềm năng volume |

**Kết luận audit:** Mazii TW là **"volume-heavy, mindshare-light"** — có traffic tốt nhưng không có narrative đi kèm.

### 1.2 Hero feature hiện tại (suy ra từ listing + keyword data)

**⚠️ Correction 16/04/2026:** TW listing đã được full localize Traditional Chinese từ trước 2025 (title, subtitle, keyword field, short description, screenshot). Các signal dưới đây phản ánh state ĐÃ LOCALIZED — không phải English-only listing.

| Component | Evidence trong T3/2026 (localized state) | Hero signal |
|-----------|------------------------------------------|-------------|
| iOS listing | Localized Traditional Chinese (title/subtitle/keyword/description/screenshot) — Leader MKT confirm 16/04 | Đã localize từ trước 2025 |
| Android listing | Localized Traditional Chinese | Đã localize từ trước 2025 |
| Top keyword downloads (Android) | mazii (65%), 日文字典 (6%), 日文 (4%), JLPT variants (thấp) | **Search intent dominant = Dict** (converts ở localized state) |
| iOS keyword rank (localized) | mazii #1, 日文字典 #2 safe, 日本語辞書 #7 critical, 日本語 #11, 日文學習 #13, jlpt #14, 辞書 #147, 字典 #184 | **Localized nhưng nhiều generic TW keyword vẫn rank thấp — không phải metadata gap, mà là competitive erosion hoặc quality signal issue** |
| User actual usage | KHÔNG CÓ DATA — Firebase event tracking chưa có breakdown feature usage TW | ⚠️ Assumption — chưa verify user TW dùng gì trong app |

**Hero feature assessment:** Hero hiện tại là **Dictionary (primary) + JLPT (secondary)**. Dict có search intent match (日文字典 CR 50.5% cao nhất) — điều này xảy ra **ở trạng thái đã localized**, chứng tỏ intent-product fit tốt. **Nhưng** 辞書 rank #147 (Traffic Score 7.9 cao nhất) + 字典 rank #184 dù đã có Traditional Chinese trong listing → không phải metadata gap, mà là **competitive pressure + keyword field choice + page authority / quality signals** làm mất rank. Cần ua-aso-specialist Mode A deeper diagnostic, không phải re-localize.

### 1.3 User Base vs TAM Composition (Pattern 6)

**TAM composition (TW Japanese learner market, từ Research):**

| Segment | Size | Motivation |
|---------|------|-----------|
| HS learners (15-18) | 24,634 (48.2% ngoại ngữ 2) | Anime, curiosity |
| SV khoa Nhật (18-22) | ~39 khoa ĐH | Structured study, JLPT N3-N2 |
| Người đi làm (23-40) | N/A | Career, JLPT N2-N1, buxiban |
| JLPT test-takers | 80,000+/năm | Certification urgency |
| Self-learners (tổng) | 1.7-2.4M | Mixed (49%) + intrinsic (22%) + instrumental (29%) |

**Mazii TW user base composition:** ⚠️ **Unknown** — không có Firebase user segment data cho TW.

**Proxy evidence:**
- Social behavior: JLPT content chiếm 58% posts, đạt 76% reach + 2.28% share rate → audience TW của Mazii social skew về JLPT-serious
- ASO search behavior: 日文字典 có CR cao nhất (50.5%) → user tìm dictionary khi convert
- AppReferrer 54% iOS = YouTube/FB/IG (UA Health Review 12/04) → social audience = organic user base overlap cao

**Gap flag:** Không thể tính skew chính xác user base vs TAM mà không có Firebase segment tracking. Proxy cho thấy **positioning decision applies cho subset "JLPT-serious self-learner"**, KHÔNG phải full TAM (HS/beginner/travel-only segment có thể không match). **P0 research request:** Firebase user segmentation TW.

---

## 2. Market Demand Signals

### 2.1 User đang tìm gì? (Search behavior evidence)

**Android Play Store TW — Top keywords 2025-Q1/2026:**

| Keyword | Visitors | CR | Ý nghĩa |
|---------|----------|-----|---------|
| mazii + variants | 8,838 | 29% | Branded, giảm -40% YoY → brand awareness eroding |
| 日文 | 1,313 | 34% | Generic intent học tiếng Nhật |
| 日文字典 | **594** | **50.5%** | **Highest CR** — dictionary intent match strong khi discoverable |
| 日語 | 386 | 32% | Generic |
| jlpt | 23 | 26% | Visibility thấp (nên cao hơn) |

**iOS App Store TW keyword ranking:**

| Keyword | Rank | Traffic Score | Status |
|---------|------|--------------|--------|
| mazii | 1 | 3.8 | Branded |
| 日文字典 | 2 | 3.0 | Safe |
| 日本語辞書 | 7 | **6.6** | Critical (cao traffic, rank trung) |
| 日本語 | 11 | 5.1 | Threatened |
| 日文學習 | 13 | 5.1 | Threatened |
| jlpt | 14 | 3.0 | Threatened |
| 辞書 | **147** | **7.9** | Critical (traffic cao nhất, gần invisible) |
| 字典 | 184 | 5.1 | Threatened |

**Signal:** User TW search ưu tiên **Traditional Chinese generic category** (日文字典, 辞書, 字典, 日本語). Mazii rank 147-184 cho 2 keyword traffic cao nhất (辞書, 字典) **dù đã localized Traditional Chinese từ trước 2025**. Vấn đề KHÔNG phải "thiếu Traditional Chinese indexing" — mà là **competitive erosion + keyword field choice + page authority / quality signals** ở state đã localize. **Search demand có, Mazii có localized nhưng rank thấp — cần deeper ASO Mode A diagnostic, không phải re-localize.**

### 2.2 Pain points (Research Section 5)

| Pain | Severity | Implication positioning |
|------|----------|------------------------|
| 助詞 (trợ từ) — 8/10 stuck | Critical | AI grammar correction relevant |
| 敬語 (kính ngữ) | Critical | Advanced learner feature, không beginner |
| Chia động từ (15+ dạng) | High | Grammar reference + AI check |
| Phát âm (interference Mandarin) | High | AI pronunciation scoring relevant |
| N4→N3 dropout | Critical | **Retention window** — positioning cho post-N4 learner |

**Insight:** Pain points cao nhất (trợ từ, kính ngữ, phát âm) là **post-N4 territory**. Beginner pain (katakana) nhỏ hơn trong bối cảnh TW vì Kanji advantage sớm. → Mazii's AI features (pronunciation, grammar) fit **serious/post-N4 learner** hơn là beginner.

### 2.3 Pattern 2 — Behavior vs External Reconciliation

| Source | Evidence về Hero candidate | Interpretation |
|--------|---------------------------|----------------|
| External (Research Section 4) | MOJi辞書 dominant dictionary; Anki dominant flashcard serious learner; YouTube Iku老師/Ryu & Yuma dominant video learning | MOJi owns dict space; Anki owns SRS; nhưng nobody owns "AI-assisted study" |
| External (Research Section 7.4) | AI features = **uncontested space** (MOJi không có pronunciation scoring, grammar correction, AI conversation) | AI differentiation có support từ competitive analysis |
| Internal (Social audit T1/2025-T3/2026) | JLPT Reel = 58% content, 76% reach, share rate 2.28% (highest across all Mazii markets); Fun/văn hóa = ER 7.45% (cao); Sale content fail ER < 0.74% | JLPT identity + cultural content = proven engagement mechanism trong current user base |
| Internal (ASO T3/2026) | 日文字典 CR 50.5% (Android); Branded search 52%; Generic TW coverage narrow | Dict intent converts khi reach, nhưng generic coverage là bottleneck |
| Internal (UA Health Review 12/04) | AppReferrer 54% iOS = YouTube/FB/IG | Social là direct acquisition channel, không chỉ awareness |
| Internal (Firebase user feature usage TW) | ⚠️ **DATA GAP** | Không verify được AI feature usage actual |

**Reconciliation:** 
- External + Internal **đồng ý**: JLPT content drives engagement (social), Dict matches search intent (ASO)
- External proposes AI differentiation; Internal **chưa verify** actual AI usage
- **Decision rule:** AI positioning = hypothesis cần test (Pattern 5 falsification). KHÔNG commit dựa trên external evidence đơn thuần.

---

## 3. Competitive Positioning Map

### 3.1 Vị thế thực tế 2025 (Sensor Tower aggregated)

| App | 2025 DL (TW) | 2025 Rev (TW) | DL Rank | Rev Rank | Positioning chiếm |
|-----|-------------:|--------------:|---------|----------|-------------------|
| HeyJapan | 103,668 | $58,778 | **#1** | #3 | Speaking practice volume play |
| **Mazii** | **97,735** | **$57,216** | **#2** | **#4** | — (chưa định vị rõ) |
| MARU | 78,555 | $47,851 | #3 | #6 | Beginner mascot, 50音 entry point |
| Todaii *(sibling Mazii)* | 59,257 | **$77,658** | #4 | **#1** | JLPT N5-N1 structured reading/listening |
| Migii JLPT *(sibling Mazii)* | 44,426 | $52,986 | #5 | #5 | JLPT testing specialist |
| MOJi辞書 | 30,923 | **$65,146** | #6 | **#2** | Dictionary reference (high-ARPD) |
| MOJiTest | 26,262 | $20,111 | #7 | #8 | JLPT dict extension |
| Aoi Speak | 14,202 | $44,347 | #8 | #7 | Speaking (high ARPD $3.12/DL) |
| 學學日文 | 11,876 | $4,351 | #9 | — | TW-local beginner JLPT |
| Bunpo | 2,349 | $6,975 | — | — | Grammar drills |

**Total market 2025: 509,809 DL / $466,879 Rev**

### 3.2 Positioning space map

| Positioning space | Owner | Evidence |
|-------------------|-------|----------|
| **Dictionary reference** | MOJi辞書 | Teacher-recommended (Research), $2.11/DL ARPD, ecosystem 6+ apps |
| **JLPT structured study** | Todaii (sibling Mazii) | $1.31/DL ARPD, #1 Rev |
| **JLPT testing** | Migii (sibling Mazii) | $1.19/DL ARPD |
| **Beginner / 50音** | MARU | Character mascot, native TW visuals |
| **Speaking practice** | HeyJapan (volume) / Aoi Speak (ARPD) | HeyJapan low ARPD $0.57, Aoi $3.12 |
| **Grammar drills** | Bunpo / LingoDeer | Niche |
| **AI-assisted practice** | **EMPTY** | MOJi/MARU/Todaii không có pronunciation scoring + grammar correction + AI conversation (Research Section 7.4 ✅ verified) |
| **Travel/OCR** | Google Translate (not learning app) | Learning apps chưa own niche này ở TW — demand chưa validated internal |

### 3.3 Mazii ecosystem opportunity và risk

| App | Category | Risk/Opportunity |
|-----|----------|-----------------|
| Mazii | Dict + AI + JLPT bundle | **Cannibalization risk** với Todaii/Migii nếu shift sang JLPT hero thuần |
| Todaii | JLPT structured reading/listening | Đã own JLPT learning — Mazii không nên compete direct |
| Migii | JLPT mock test | Đã own JLPT testing — Mazii integrated mock tests là "companion", không thay thế |

**Implication:** Mazii positioning cần **differentiate vs sibling** — không thể là "JLPT-only" vì Todaii/Migii đã chiếm. Phải là **integrated practice companion** — dict (daily use) + AI (unique) + JLPT mock (convenience), target user muốn all-in-one thay vì juggle 3 apps.

### 3.4 Pattern 1 — Internal vs Competitive Ceiling per option

| Direction | Internal ceiling evidence | Competitive ceiling evidence | Dominant ceiling |
|-----------|--------------------------|-----------------------------|------------------|
| Push pure Dictionary hero | Branded keywords giảm -40% YoY; generic Dict keyword rank 147-184 → organic push chưa full → **ceiling chưa chạm internal** | MOJi entrenched teacher-recommended, $65K Rev, ecosystem 6+ apps → **red ocean rõ rệt** | **Competitive** — không nên make Dict thành primary positioning hero |
| Push pure JLPT hero | Social JLPT share rate 2.28% vẫn tăng (1.44%→3.72%) → **internal chưa plateau** | Todaii/Migii (sibling) đã own space → cannibalization risk | **Competitive/Internal-family** — không nên duplicate sibling positioning |
| Push AI differentiation | Chưa push → chưa có data → **chưa biết ceiling** | MOJi/MARU không có → **uncontested** | Không có ceiling hiện tại, đây là blue ocean hypothesis |
| Push JLPT-serious/Japan-bound integrated | Research Persona 1 = ★★★★★ priority chưa được messaging address | Todaii structured lessons ≠ "integrated companion" | Gap opportunity |

---

## 4. Options Assessment

### 4.1 Option A — Giữ nguyên "Dict + JLPT feature bundle"

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| Product thực sự có đủ features (dict + JLPT + AI + flashcard) — no product work required | **Generic bundle** không differentiate → không giải quyết brand invisibility |
| Branded search 52% DL → existing user recognize bundle | Competitive ceiling: MOJi dict dominance + Todaii JLPT sibling → bundle không có unique narrative |
| Search intent match (日文字典 CR 50.5%) | Internal ceiling: branded keyword -40% YoY → bundle không ngăn được erosion |
| Bảo toàn current revenue $57K | Không leverage được social JLPT momentum (2.28% share rate) thành brand narrative |

**Risk:** Nguy cơ cao — status quo tiếp tục declining (User Tổng -38% H2 vs H1/2025, DL share 2026 có xu hướng giảm).

**Confidence recommend A:** 🔴 Low — không có evidence A reverse decline.

### 4.2 Option B — Shift sang "AI-Assisted Japanese Companion for serious learners"

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| **Competitive ceiling**: MOJi/MARU/Todaii/Migii chưa ai own "AI-assisted practice" trong TW (Research 7.4 ✅ verified) | ⚠️ **Internal usage data gap**: chưa verify user TW thực sự dùng AI feature (không có Firebase event tracking breakdown) |
| Pain point match: 助詞, 敬語, phát âm = post-N4 pain critical → AI grammar + pronunciation đáp ứng | AI hype fatigue risk — user đã quen ChatGPT/Claude, có thể không phân biệt Mazii AI (cần proof point cụ thể) |
| Research Persona 1 (Japan-bound, Jason ★★★★★) + Persona 3 (career climber, Kevin ★★★★) explicit muốn AI pronunciation + grammar correction | AI keyword search volume TW chưa có data — user có search "AI 日文" không? (Pattern 8 data gap) |
| Differentiation vs ecosystem sibling: Todaii = structured lessons, Migii = tests, Mazii = **AI-assisted practice** → không cannibalize | Dịch chuyển từ "dictionary" sang "AI companion" = rebrand effort: ASO rework, creative rework, screenshot redesign (cost 6-8 weeks execution) |
| Target segment ★★★★★ (Japan-bound) có highest WTP + urgency + reachability | Risk loss casual/beginner segment (MARU/Duolingo users) — nhưng conversion segment này vốn đã thấp |

**Risk:** Medium — execution cost cao nhưng addressable. AI actual usage gap là điểm yếu chính.

**Confidence recommend B:** 🟡 Medium — evidence differentiation mạnh, evidence user adoption yếu.

### 4.3 Option C — Layered (Channel-Role Hero Pattern 4)

Áp dụng Pattern 4 — hero emphasis vary per channel role, message umbrella consistent.

| Channel role | Hero | Evidence |
|--------------|------|----------|
| **ASO organic (iOS + Android)** | **Dict + JLPT** — functional, match search intent (đã localized, tập trung keyword refinement + rank recovery) | 日文字典 CR 50.5%, 日文 34% CR (Android); 日文字典 rank #2 iOS. Listing đã localize từ trước 2025 — ASO leg = optimize keyword field choice + rank recovery cho 辞書/字典, KHÔNG phải add Traditional Chinese |
| **Paid Ads (Google UAC, Meta, ASA brand+generic)** | **AI Companion for serious learners** — differentiation positioning | User không có specific query → cần unique value prop. AI + Dict + JLPT integrated = không trùng MOJi/MARU/Todaii/Migii/HeyJapan |
| **Social (FB + IG Reel)** | **JLPT identity + cultural content** — leverage proven engagement | IG JLPT share rate 2.28% (highest); Fun/văn hóa ER 7.45%, avg reach 257K. Tiếp tục formula đã verified. |
| **Seasonal (T4-5 pre-JLPT T7, T9-10 pre-JLPT T12)** | **JLPT countdown** — timely trigger | 80K+ JLPT registrants/năm, peak prep T4-5 + T9-10 (Research). Seasonality verified. |
| **In-app / Retention** | **AI practice + JLPT mock integration** — engagement hero | Pain point target: post-N4 retention (N4→N3 dropout). AI grammar check + mock test integrated = reason to return daily. |

**Core message umbrella**: *"App học tiếng Nhật tích hợp — Dict, AI, JLPT trong 1 nơi, cho người học nghiêm túc"* — mọi channel trace về message này.

| Evidence FOR | Evidence AGAINST |
|--------------|------------------|
| Match evidence per channel (ASO = search intent, Paid = differentiation, Social = proven mechanism) | Execution complexity cao hơn single-hero → require message discipline cross-team (Copywriter, Paid Specialist, Social Specialist, UA ASO) |
| Tối ưu CVR cho từng touchpoint thay vì compromise | Risk hero scatter nếu discipline yếu — brand dilute |
| Pattern 4 đã được validate ở JP positioning 15/04 — precedent exists | Performance measurement phức tạp — attribution per channel role yêu cầu UTM + Firebase event discipline |
| Cho phép test AI differentiation ở Paid (low-stake, có thể pivot nếu CPI xấu) trong khi bảo vệ ASO organic volume | Paid/Social hero khác ASO có thể tạo **brand inconsistency perception** nếu user cross-channel — cần kiểm tra perceived consistency |

**Risk:** Medium. Cost cao hơn A, thấp hơn full rebrand của B. Benefit matches evidence per channel role.

**Confidence recommend C:** 🟢 Medium-High — leverage both functional search intent + strategic differentiation + proven social mechanism.

### 4.4 So sánh options

| Option | Primary ceiling type | Addresses brand invisibility? | Execution cost | Risk rebrand | Falsifiable? | Confidence |
|--------|---------------------|-------------------------------|----------------|--------------|--------------|-----------|
| A — Giữ nguyên | N/A (status quo) | ❌ Không | Rất thấp | Không | ⚠️ Không có falsification mới | 🔴 Low |
| B — Full shift AI | Blue ocean (uncontested) | ⚠️ Gián tiếp (AI = reason to talk about Mazii) | Cao (6-8 weeks) | Cao | ✅ Paid A/B hero | 🟡 Medium |
| C — Layered | Channel-specific | ⚠️ Gián tiếp (cần community building song song) | Medium (3-4 weeks) | Thấp (không full rebrand) | ✅ Paid A/B + ASO A/B hero | 🟢 Medium-High |

---

## 5. Recommendation — Option C (Layered)

### 5.1 Evidence chain

| # | Signal | Mechanism | Evidence FOR | Evidence AGAINST | Evidence MISSING | Expected Outcome | Falsification |
|---|--------|-----------|--------------|------------------|------------------|------------------|---------------|
| 1 | 日文字典 CR 50.5% (highest Android) + iOS rank #2 ở state đã localized | ASO Dict hero match search intent trước khi user có specific brand preference | Highest CR keyword; search intent dominant; branded 52% = existing users đã biết Mazii | Keyword rank 147-184 cho 辞書/字典 **dù đã localized** — competitive erosion / keyword field choice / page authority, không phải metadata gap | iOS category optimal (Ref vs Edu) chưa confirmed sau 26/03 revert; root cause rank drop chưa biết — cần Mode A diagnostic | ASO Mode A diagnostic identify root cause → Mode B refinement → StoreSearch PPV Rate tăng 5.56% → 7%+ trong 4-6 tuần | Nếu ASO Mode A diagnostic + Mode B refinement deploy xong 6 tuần mà rank 辞書/字典 vẫn #100+ AND PPV Rate <6.5% → ceiling là quality signals (rating, retention, reviews) không phải ASO, route product team |
| 2 | MOJi/MARU/Todaii/Migii không có AI features (Research 7.4 ✅ verified) | AI hero ở Paid nơi user chưa có specific query tạo differentiation, break "generic bundle" perception | Uncontested competitive space; pain point fit (助詞, 敬語, phát âm); Persona 1+3 explicit muốn AI | AI usage actual trong app chưa có Firebase data; AI hype fatigue risk | User TW search "AI 日文" volume; retention impact AI onboarding | AI Companion paid creative CTR +15% vs Dict-led baseline; D7 retention ≥ baseline | Nếu Dict-led wins CTR ≥20% AND D7 retention ≥ AI variant → reopen positioning, reconsider Option A |
| 3 | Social JLPT IG share rate 2.28% (highest all Mazii markets, tăng 1.44%→3.72%) | Share-as-identity-signal mechanism: user TW share JLPT content để thể hiện "tôi đang học tiếng Nhật" | 2.28% share rate proven 15 tháng; Save rate 0.59%; AppReferrer 54% iOS từ YouTube/FB/IG | Audience TW "thầm lặng" (ít comment) → engage format cần match | Comment rate post-Engage test; Conversion từ social traffic → install → activation | Continue social strategy, add Engage content để break algorithm decay. Share rate target 3.5%+ | Nếu thêm Engage không tăng ER hoặc share rate giảm → hypothesis sai, cơ chế identity signal weak hơn dự đoán |
| 4 | Research Persona 1 (Japan-bound) = ★★★★★ priority (WTP + urgency + reachability) | Target serious learner segment với integrated tool positioning, thay vì phân mảnh HS/beginner/travel | Persona 1 explicit want AI pronunciation + dict + JLPT mock integrated; WTP cao; conversion nhanh | Persona có thể ít hơn segment HS/beginner về volume | Segment size actual; Firebase user segmentation data | Paid ads targeting "JLPT N2/N1 prep" + "Japan-bound" convert higher CVR + lower CPI vs generic | Nếu CPI targeting Japan-bound cao hơn generic + conversion không cao hơn → segment chưa reach được qua paid ads |

### 5.2 Tại sao C thắng B

C là B's ASO leg rollback + B's Paid leg kept + Social keep proven. Cụ thể:
- **ASO keep Dict/JLPT hero** vì search intent user TW về Dict (日文字典 CR 50.5%, đã converts tốt ở state localized) — chuyển sang AI hero trên ASO = mismatch search intent, CVR sẽ giảm. Không có lý do hy sinh CVR ASO. ASO action = Mode A diagnostic + Mode B keyword refinement, KHÔNG phải add Traditional Chinese (đã có từ trước 2025).
- **Paid use AI hero** vì paid ads serve user không có specific query → differentiation matters.
- **Social keep JLPT/cultural hero** vì 15 tháng data proven, share rate 2.28% highest = đừng fix what works.

C cost thấp hơn B (không phải full rebrand ASO listing), rủi ro thấp hơn B (không all-in AI hypothesis), nhưng vẫn test AI ở Paid để validate B's hypothesis.

### 5.3 Scope & caveat

**C applies cho current user base subset = "JLPT-serious self-learner"**, NOT full TAM.
- HS beginner segment có thể không resonance với AI companion (cần visual playful như MARU)
- Travel/casual segment có thể không relevant với JLPT hero
- **Expansion initiative riêng** cho các segment này — NOT include trong Q2 positioning (Pattern 6).

---

## 6. Migration Plan

### 6.1 Risk assessment

| Risk | Mitigation |
|------|-----------|
| Loss current user recognition (branded keyword -40% YoY đang giảm) | Keep "Mazii" brand name prominent ở mọi channel; không rebrand product name |
| AI hype fatigue → creative không convert | A/B test AI creative ≥3 variants với proof point cụ thể (e.g., "AI chấm phát âm" không chỉ "AI-powered") |
| Cannibalization Todaii/Migii | Clear messaging: Mazii = integrated practice; Todaii = structured lessons; Migii = pure testing. Cross-app navigation in-app |
| Social JLPT formula break nếu thêm AI content | Duy trì 55-60% JLPT Reel core, AI content limited 10-15% test portion |
| ASO category change impact (26/03 Reference+Education) | Already P1 recommendation trong ASO report 12/04 — evaluate revert nếu Browse install tiếp tục drop |
| **ASO rank recovery nếu Mode A reveal root cause là quality signals** | Nếu ASO Mode A cho thấy rank erosion do rating / retention / reviews (không phải metadata) → escalate product team, không còn là ASO scope |

### 6.2 Timeline phased

| Phase | Tuần | Action | Owner |
|-------|------|--------|-------|
| **Phase 1 — Foundation** (Weeks 1-3) | T17-T19/2026 (cuối T4-đầu T5) | ASO Mode A diagnostic (root cause rank erosion 辞書/字典 ở state localized), evaluate iOS category revert, prepare Paid creative 3 variants (Pattern 5), prepare Social AI feature content test | UA ASO, Paid Specialist, Social Media Leader |
| **Phase 2 — Launch** (Weeks 4-7) | T20-T23/2026 (T5-T6) | Run Paid A/B 4 weeks (Dict baseline + AI Companion + falsification variant); Launch Social AI content 10% test; Track CVR/CTR/CPI/D7/share rate per channel | All |
| **Phase 3 — Validate + Decide** (Week 8) | T23-T24/2026 (giữa T6) | Analyze Paid A/B result; decision rule application (Pattern 5); commit or reopen | Strategic Consultant + UA Leader |
| **Phase 4 — Scale or Pivot** (Weeks 9-12) | T24-T27/2026 (T6-T7) | Nếu AI Companion win → scale paid budget + social AI increase. Nếu falsified → revisit B hypothesis, pivot | Leadership decision |

### 6.3 Test plan — Pattern 5 Falsification (BẮT BUỘC)

**Google UAC + Meta Paid creative A/B — 4 weeks, equal budget:**

| Variant | Hero | Headline example (draft — Copywriter refine) | Role |
|---------|------|---------------------------------------------|------|
| V1 (baseline) | Dict + JLPT bundle | "日文字典 + JLPT 練習 — 學日文全部功能在一個APP" | Current positioning baseline |
| V2 (recommended) | **AI Companion** | "AI 幫你改發音 + 文法 — 日語進階的最強夥伴" | **Primary recommendation** |
| V3 (falsification) | Pure JLPT (rejected option) | "JLPT N5-N1 完整練習題庫 — 考試準備必備" | **Genuine test rejected hypothesis** |

**Success criteria pre-written:**

| Metric | V2 win threshold | V3 reopen trigger |
|--------|------------------|-------------------|
| CVR (install rate) | V2 ≥ V1 + 10%, V2 ≥ V3 | V3 wins ≥20% vs V2 → reopen |
| CPI | V2 ≤ V1, V2 ≤ V3 + 15% | V3 CPI <V2 -20% AND D7 ≥ V2 → reopen |
| D7 retention | V2 ≥ V1, V2 ≥ V3 - 5% | V3 D7 ≥ V2 + 10% → reopen |

**Decision rule: Nếu V3 (JLPT pure) wins CVR ≥20% AND D7 ≥ V2 → REOPEN positioning, reconsider pivot sang JLPT hero dù có cannibalization risk với Todaii. Em không pre-commit — genuine intellectual honesty.**

**Minimum sample:** 1,000 installs per variant để reach statistical significance.

---

## 7. Key truyền thông — TW (Mode B Bước 6)

### Core message (draft — cần Copywriter refine)

**TW (Traditional Chinese):** *日文從入門到考試，AI 幫你練到過 — Mazii* (≤15 chars optional)

**EN fallback:** *Japanese doesn't have to be hard — AI practice + dict + JLPT mock in one app*

### Tại sao message này

| Evidence | Support |
|----------|---------|
| Pain point 助詞 + 敬語 + 發音 critical post-N4 | "AI 幫你練" = direct pain match |
| Uncontested AI differentiation (Research 7.4) | Không đụng MOJi/MARU/Todaii/Migii messaging |
| Persona 1 (Japan-bound) want integrated tool | "一個 APP" = anti-fragmentation message |
| TW audience "save-oriented serious" (save rate 0.59% IG) | Tone nghiêm túc, empowering, không childish |

### Sub-messages per channel (Pattern 4)

| Channel | Sub-message direction | Rationale evidence |
|---------|----------------------|---------------------|
| **ASO title iOS + Android** | *"Mazii 日文字典 — JLPT 練習・AI 發音"* (functional hero) — Copywriter refine existing localized title, không phải add Traditional Chinese (đã có) | 日文字典 search intent match; JLPT credibility signal; AI hint but not primary |
| **ASO subtitle** | *"從入門到 N1，字典＋題庫＋AI 一次搞定"* — refine from existing Traditional Chinese subtitle | Differentiation integrated vs MOJi pure dict |
| **Paid Google UAC headline** | *"AI 幫你改日文發音和文法"* (AI hero) | Differentiation trong bối cảnh user chưa có brand preference |
| **Paid Meta ads** | *"日文學到 N3 卡住了？Mazii AI 幫你突破"* (pain point hook, post-N4 dropout target) | Pain match + target segment signal |
| **Social FB/IG Reel (JLPT)** | *"JLPT N[X] 必考重點 — Mazii 每日一題"* (JLPT identity hero, keep proven) | Share rate 2.28% proven; save-intent target |
| **Social IG Fun** | Văn hóa Nhật Bản + từ vựng liên quan | ER 7.45%, avg reach 257K proven |
| **KOL/KOC brief** | *"Japanese teacher/study KOL show AI grammar correction fix real mistakes"* | Authentic proof point AI; address "AI hype fatigue" qua demo cụ thể |
| **In-app onboarding** | *"Hôm nay luyện phát âm → AI chấm điểm → sửa lỗi"* | Retention hero — AI practice daily loop |

### Proof points (user có thể verify)

- AI pronunciation scoring: screenshot result + voice recording demo
- AI grammar correction: screenshot email Nhật draft với AI suggestion
- 100+ JLPT mock tests integrated: count visible trong app
- 1M+ dictionary entries: size comparison vs MOJi (ecosystem depth)
- Traditional Chinese UI complete: screenshot

### Anti-messages (KHÔNG dùng, lý do)

| Message tránh | Lý do |
|--------------|-------|
| "Better than MOJi" / "Thay MOJi" | MOJi teacher-recommended, red ocean dictionary — Pattern 1 competitive ceiling. Positioning trực tiếp chống MOJi = lose |
| "Free & Easy Japanese" | Red ocean Duolingo territory. Mazii không compete casual segment |
| "学日文最快" / "Học tiếng Nhật nhanh nhất" | Broad claim, không falsifiable, audience TW nghiêm túc không buy |
| "All-in-one" (generic bundle) | Option A evidence AGAINST — generic bundle không differentiate |
| "AI-powered" (không cụ thể) | AI hype fatigue risk — cần proof point cụ thể (phát âm, grammar) |

### Tone & Voice

| Dimension | Guidance | Evidence |
|-----------|----------|----------|
| Target segment | Post-N4 serious learner / Japan-bound / SV khoa Nhật / career climber | Research Persona 1+2+3 ★★★★+ |
| Tone | Practical, empowering, technical-friendly. KHÔNG childish, KHÔNG academic overload | Save rate 0.59% IG = study intent; low comment = "thầm lặng" |
| Ngôn ngữ | Traditional Chinese (繁體) primary; Japanese keyword native (日文字典, JLPT, 日本語); English for AI/tech terms OK | ASO evidence: 繁體 UI là baseline MOJi cũng có |
| Emotional frame | "Tiếng Nhật có thể khó, nhưng bạn có đồng đội" (companion, không hero solo) | Match "dependable tool" perception từ save-oriented behavior |

### Hero Feature = Test Variable (Pattern 7)

**BẮT BUỘC: Không default hero single feature.**

Minimum 3 hero variants per Paid A/B:
1. **V1 — Dict baseline** (functional, search-intent align)
2. **V2 — AI Companion** (recommended, differentiation)
3. **V3 — Pure JLPT** (falsification, rejected option per Pattern 5)

Copywriter role: refine LANGUAGE per variant, KHÔNG pick winner hero — đó là A/B test job.

Strategic Consultant role: define candidates + rationale + test design.

---

## 8. Data Gaps (BẮT BUỘC surface)

| # | Data missing | Impact nếu không có | Cách lấy |
|---|-------------|-------------------|----------|
| 1 | Firebase user segment TW (nationality, JLPT level, feature usage breakdown) | Không verify được user base composition skew; không verify AI feature actual usage | Firebase event tracking setup — P0 |
| 2 | Mazii current metadata exact text (iOS subtitle, keyword field, Android short description) | Baseline cho before/after ASO A/B | Export từ ASC + Play Console — ASO Specialist |
| 3 | MARU và MOJi metadata detail | Competitive hero comparison exact | Sensor Tower hoặc manual — UA Leader 12/04 đã flag cần audit MARU |
| 4 | AI keyword search volume TW (有 user search "AI 日文" không?) | Validate AI hero has search demand or only makes sense in paid/brand layer | Sensor Tower keyword research — P1 |
| 5 | AppReferrer breakdown detail (YouTube vs FB vs IG %) | Optimize social channel mix — YouTube/FB/IG không equal | Branch.io / Firebase Deep Link analytics — UA Leader |
| 6 | D7/D30 retention per feature usage | Confirm AI feature stickiness before commit Paid hero | Firebase event — P0 |
| 7 | Post-install segment Japan-bound vs casual vs HS | Confirm target segment sizing trước khi push positioning target | Survey + Firebase — Research P1 |

---

## 9. Next Steps & Handoff

### Immediate (Tuần 1-2, T17-T18/2026)

| Action | Handoff | Output expected |
|--------|---------|-----------------|
| Audit MARU + MOJi metadata exact (title, subtitle, keyword field) | **ua-aso-specialist** | Competitive metadata comparison table |
| Setup Firebase event tracking: AI pronunciation uses, AI grammar uses, JLPT mock session | **per-funnel-specialist** | Firebase event schema + dashboard |
| Prepare 3 Paid creative variants (V1 Dict + V2 AI + V3 JLPT pure) | **copywriter** + **ua-paid-ads-specialist** | 3 creative sets ready for launch, Traditional Chinese refined |
| Research AI keyword search volume TW | **researcher** | Volume data 10-15 keywords AI + Japanese combinations |
| Evaluate iOS category revert (Ref → Edu+Prod) based on Browse decline | **ua-aso-specialist** | Decision recommendation với data |

### Medium-term (Tuần 3-8, T19-T24/2026)

| Action | Handoff | Output expected |
|--------|---------|-----------------|
| Launch Paid A/B 4 weeks, equal budget | **ua-paid-ads-specialist** | Weekly CTR/CVR/CPI/D7 tracking |
| Launch Social AI content 10% test (mix với JLPT 60% + Fun 15% + Other 15%) | **social-media-leader** | Share rate + ER tracking, identify AI content archetype |
| ASO metadata localize TW (Traditional Chinese trong title + keyword field) | **ua-aso-specialist** | Store listing update both platforms |
| Build Data Gap #1 (Firebase user segmentation) | **researcher** + **per-funnel-specialist** | User base composition confirmed, Pattern 6 re-verify |

### Decision gate (Tuần 8, giữa T24/2026)

Leadership review Paid A/B result → decision per Pattern 5 success criteria → commit Option C full, pivot sang Option B (full AI rebrand), hoặc reopen.

---

## 10. Self-check (Anti-rationalization Checklist + Pattern Gate)

| Check | Status |
|-------|--------|
| Nguyên tắc 1 — Evidence trước action: ✅ Mỗi option + recommendation có evidence chain table với FOR/AGAINST/MISSING | ✅ |
| Nguyên tắc 2 — Alternatives exist: ✅ 3 options (A/B/C), mỗi option có evidence FOR + AGAINST | ✅ |
| Nguyên tắc 3 — Falsifiability: ✅ Pattern 5 test plan với V3 (pure JLPT rejected) + decision rule pre-written | ✅ |
| Nguyên tắc 4 — Confidence calibrated: ✅ Low/Medium/High mỗi recommendation | ✅ |
| Nguyên tắc 5 — No input bias: ✅ Đã **không đọc** `positioning-tw.md` cũ và `tw_brand_20260414` report, chỉ dựa data sources độc lập | ✅ |
| Nguyên tắc 6 — No labels: ✅ "Contender 19.7%" là observation numeric, không label action | ✅ |
| **Pattern 1 (Internal vs Competitive Ceiling):** ✅ Distinguish per option (Dict = competitive ceiling; JLPT = competitive/sibling; AI = blue ocean) | ✅ |
| **Pattern 2 (Behavior vs External):** ✅ AI differentiation external support, internal usage data gap flagged; external positioning hypothesis, NOT commit | ✅ |
| **Pattern 3 (Message vs Category):** ✅ "Companion" = message frame, NOT full category shift. Category vẫn = Japanese learning/dict reference app | ✅ |
| **Pattern 4 (Channel-Role Layered):** ✅ Option C explicit 5 channel roles với hero different but umbrella consistent | ✅ |
| **Pattern 5 (Falsification):** ✅ V3 variant pure JLPT = rejected option genuinely tested, decision rule pre-written | ✅ |
| **Pattern 6 (User base vs TAM):** ✅ Flagged skew "JLPT-serious self-learner" subset, HS/casual = expansion initiative separate | ✅ |
| **Pattern 7 (Hero = Test Variable):** ✅ ≥3 hero variants per listing, Copywriter refine language, không pick winner | ✅ |
| **Pattern 8 (Multi-source Cross-reference):** ✅ Data confidence calibrated — single source Firebase = ⚠️ flagged; social 15 tháng + 4 sources verified = ✅ |
| The Evil review | ⏳ **Pending** — Mode B output phải qua The Evil trước finalize |

---

## Appendix A — Source evidence summary

| Source | Date | Key data point |
|--------|------|----------------|
| `Raw Data/Market Metrics/2025/Market Share/MA_marketMetrics_TW_{iOS,Adr}_2025.csv` | Full 2025 | Mazii #2 DL 19.2%, #4 Rev 12.3%; Todaii #1 Rev; MOJi #2 Rev |
| `Reports/Research/tw_research_all_20260411_japanese-learning-market.md` | 11/04/2026 | Personas, TAM, competitive landscape, PTT/Dcard zero mention |
| `Reports/ASO/tw_aso_all_20260412_diagnostic_2026-03.md` | 12/04/2026 | Keyword ranking, CR per keyword, iOS category change, metadata gap |
| `Reports/Social/tw_social_all_20260404_analysis_2025-01_2026-03.md` | 04/04/2026 | JLPT share rate 2.28%, Fun/văn hóa ER 7.45%, Reel dominance |
| `knowledge-base/insights/tw.md` | 12/04/2026 | UA Health 44/100; AppReferrer 54% iOS từ YouTube/FB/IG; T3 MoM recovery |
| `knowledge-base/strategy/positioning-global.md` | 08/04/2026 | TW DL share 19.7% (iOS), Contender status — Growth market |

**Sources KHÔNG đọc (để tránh bias theo yêu cầu user):**
- `knowledge-base/strategy/positioning-tw.md` (bản cũ)
- `Reports/Brand/tw_brand_all_20260414_positioning-strategy-key-message.md` (bản cũ 2 ngày trước)

---

*Báo cáo này cần qua The Evil phản biện trước khi trình Leadership. Mode B output BẮT BUỘC the-evil review per Quality Gate strategic-consultant skill.*
