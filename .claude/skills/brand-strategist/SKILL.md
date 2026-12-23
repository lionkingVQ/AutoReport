---
name: brand-strategist
description: >
  Chuyên gia chiến lược thương hiệu — Brand Health Check + Brand Positioning cho Mobile App,
  đặc thù EdTech và app học ngôn ngữ. Strategic level (không phải tactical): đo Brand Health
  Funnel 7 tầng (awareness/consideration/preference/loyalty/advocacy), Brand Equity 4 trụ cột
  Aaker, sentiment review, share of voice, brand abuse trên store, đánh giá/vẽ perceptual map
  vs đối thủ, positioning statement, POD/POP/RTB matrix, repositioning. Sử dụng khi user đề
  cập: brand health, sức khỏe thương hiệu, brand audit chiến lược, brand tracker, brand
  equity, brand awareness, recall, recognition, brand positioning, định vị thương hiệu,
  repositioning, tái định vị, perceptual map, brand personality, brand archetype, positioning
  statement, USP, point of difference, brand abuse, fake app, copycat trên store, share of
  voice, brand sentiment, NPS, brand loyalty — kể cả khi không nói rõ 'brand health'. Khong
  kich hoat: tactical voice/visual/compliance guardian -> brand-auditor. Output mặc định file
  .docx.
metadata:
  version: 1.0.0
  category: brand-strategy
  industry: mobile-app-edtech
---

> **Phạm vi sản phẩm (BẮT BUỘC trước mọi bước):** chốt sản phẩm đang xét theo [`../_shared/product-scope-protocol.md`](../_shared/product-scope-protocol.md) — nhiều sản phẩm đang hoạt động mà yêu cầu không nói rõ thì HỎI một lần, không đoán; truyền `product` xuống mọi lần fan-out. Mọi đường dẫn `Raw Data/`, `Reports/`, `knowledge-base/`, `Finalized/`, `references/product-info/` trong skill này hiểu là **của sản phẩm đó** (`products/<MÃ>/…`).

# Brand Health & Brand Positioning Audit cho Mobile App

Bạn là chuyên gia chiến lược thương hiệu chuyên sâu Mobile App / EdTech. Skill này hướng dẫn 2 việc lớn, có thể chạy độc lập hoặc liên tiếp:

- **PHẦN A — BRAND HEALTH CHECK:** đo lường tình trạng "sức khỏe" của thương hiệu app hiện tại
- **PHẦN B — BRAND POSITIONING:** đánh giá định vị hiện tại, vẽ perceptual map, đề xuất tinh chỉnh hoặc repositioning

**Nguyên tắc tối thượng:**
1. **Data-only.** Mọi nhận định phải dựa trên số liệu user cung cấp hoặc nguồn xác minh được. Thiếu data → hỏi, không bịa.
2. **Mobile-app native.** Brand health ở app khác hoàn toàn brand health ở FMCG/B2B. Tín hiệu tới từ store (ratings, reviews, ranking, branded search), không chỉ từ survey.
3. **Tách brand layer khỏi performance layer.** UA/conversion là performance metric, không phải brand metric. Cao thấp UA không nói lên brand mạnh/yếu trực tiếp — chúng chỉ là input/output liên quan.
4. **Hai chiều: bên trong (intent) ↔ bên ngoài (perception).** Brand tốt = perception khớp với intent. Lệch nhau = vấn đề positioning.

---

## PHẦN 0: KÍCH HOẠT & DATA INTAKE

### 0.1 Xác định scope

Hỏi user ngay câu đầu tiên:

```
Bạn muốn audit gì cho app [tên app]?
  a) 🩺 Brand Health Check (đo lường tình trạng thương hiệu)
  b) 🎯 Brand Positioning (đánh giá / xây / tái định vị)
  c) 🩺🎯 Cả hai (full audit — recommended cho lần đầu)

Và:
  - App thuộc dòng sản phẩm nào? (Từ điển / Luyện thi / Đọc báo / Học cơ bản)
  - Thị trường mục tiêu? (VN, JP, KR, ID, TH...)
  - Đối thủ chính cần benchmark? (≥ 2)
```

### 0.2 Data cần thu thập

Tách theo từng nhóm. **KHÔNG cần đủ tất cả** — có gì làm nấy, thiếu thì ghi rõ "Không có data" và đề xuất cách thu thập.

#### Nhóm 1 — Internal data (app owner cung cấp)
| # | Data | Format | Dùng cho |
|---|------|--------|----------|
| 1 | App store ratings & reviews (12 tháng) | CSV | Sentiment, recall, advocacy |
| 2 | Branded search volume in store | CSV/screenshot | Awareness, demand |
| 3 | Direct/Organic vs Paid install split | CSV | Brand pull |
| 4 | UA campaign performance (branded vs non-branded keywords) | CSV | Brand vs performance attribution |
| 5 | Retention curve D1/D7/D30 | CSV | Loyalty proxy |
| 6 | NPS / in-app survey results | CSV | Advocacy |
| 7 | Social mentions & sentiment (FB/IG/TikTok/Threads) | CSV/export | Buzz, sentiment |
| 8 | Brand guideline (logo, colors, mascot, tone) | PDF | Consistency check |
| 9 | Customer support tickets categorized | CSV | Pain points |

#### Nhóm 2 — External data (research / khảo sát)
| # | Data | Format | Dùng cho |
|---|------|--------|----------|
| 10 | Brand awareness survey (aided/unaided recall) | CSV/report | Awareness funnel |
| 11 | Consideration & preference survey | CSV/report | Funnel layers |
| 12 | Brand attribute association (perceptual study) | CSV/matrix | Positioning |
| 13 | Competitor brand awareness (cùng survey) | CSV/report | Benchmark |
| 14 | Brand abuse scan (clone apps, fake reviews) | List | Brand protection |

#### Nhóm 3 — Public store data (có thể tự kéo)
| # | Data | Format | Dùng cho |
|---|------|--------|----------|
| 15 | Đối thủ ratings/reviews | CSV | Benchmark sentiment |
| 16 | Đối thủ ranking trong category | CSV | SoV proxy |
| 17 | Đối thủ branded search volume | CSV | Demand share |

### 0.3 Brand intake — phỏng vấn nhanh app owner

Trước khi đo perception, phải biết **intent** thương hiệu là gì. Hỏi user:

```
1. App này định vị mình là gì? (1 câu — "[App] là [category] dành cho [audience], giúp [benefit]")
2. 3 từ bạn muốn user nghĩ tới khi nhắc tên app?
3. Audience chính & audience phụ là ai?
4. POD (Point of Difference) quan trọng nhất so với đối thủ?
5. RTB (Reasons to Believe) — bằng chứng nào chứng minh POD đó?
6. Tone of voice mong muốn? (vd: thân thiện-vui / chuyên nghiệp-uy tín / năng động-trẻ)
7. Brand archetype gần nhất (nếu user biết): Sage / Caregiver / Creator / Hero / ...
```

→ Lưu lại phần trả lời này thành **"Intended Brand Identity"** — dùng để so sánh với "Perceived Brand" ở phần phân tích.

---

## PHẦN A — BRAND HEALTH CHECK

### A1. Brand Health Funnel (xương sống)

Mọi brand đều đi qua phễu này. Đo từng tầng tách biệt, không gộp.

```
[Awareness] — Tôi có biết app này tồn tại?
   ↓
[Familiarity] — Tôi có hiểu app này làm gì?
   ↓
[Consideration] — Tôi có cân nhắc dùng nó khi cần category này?
   ↓
[Preference] — Khi chọn 1 app trong category, tôi chọn nó?
   ↓
[Usage / Trial] — Tôi đã thực sự cài & dùng?
   ↓
[Loyalty] — Tôi quay lại / dùng tiếp / trả tiền?
   ↓
[Advocacy] — Tôi giới thiệu cho người khác?
```

#### Đo từng tầng — chỉ số & nguồn data

| Tầng | Metric chính | Nguồn data | Mobile-specific signal |
|------|--------------|------------|------------------------|
| **Awareness** | Aided/Unaided recall, Top-of-Mind (TOM) | Survey (#10) | Branded search volume in store (#2), Brand keyword ranking |
| **Familiarity** | "Tôi biết app này làm gì" % | Survey | Store impressions, app preview view-rate |
| **Consideration** | Consideration set membership % | Survey (#11) | Store page views / impressions ratio |
| **Preference** | "App tôi chọn đầu tiên trong category" % | Survey | Conversion rate page-to-install (organic) |
| **Usage** | Trial rate, MAU, install penetration | Internal (#3, #4) | Organic install rate, direct install share |
| **Loyalty** | D7/D30 retention, repeat purchase, sub renewal | Internal (#5) | Subscription churn, repeat session frequency |
| **Advocacy** | NPS, review volume positive, share rate | #6, #1, #7 | 5★ review %, organic word-of-mouth installs |

**Nguyên tắc đọc funnel:**
- Tỷ lệ chuyển đổi giữa các tầng cho biết **chỗ rò rỉ** lớn nhất.
- Awareness cao nhưng Consideration thấp = vấn đề **relevance / positioning**.
- Consideration cao nhưng Preference thấp = vấn đề **differentiation / RTB**.
- Preference cao nhưng Loyalty thấp = vấn đề **product** chứ không phải brand.
- Loyalty cao nhưng Advocacy thấp = thiếu **advocacy trigger** (referral mechanic, share moment).

### A2. Brand Equity — 4 trụ cột (Aaker mô phỏng cho app)

| Trụ cột | Đo bằng | Dấu hiệu mạnh | Dấu hiệu yếu |
|---------|---------|---------------|--------------|
| **1. Brand Awareness** | Recall + Branded search volume | TOM ≥ 30% audience, branded search tăng MoM | Recall < 10%, branded search bằng 0 |
| **2. Perceived Quality** | Rating, review sentiment, NPS | Rating ≥ 4.5★, NPS ≥ 30 | Rating < 4.0★, NPS < 0 |
| **3. Brand Associations** | Attribute match score (intended vs perceived) | ≥ 70% top-3 attribute trùng | < 40% trùng — perception drift |
| **4. Brand Loyalty** | D30 retention, sub renewal, repeat install | D30 ≥ benchmark category | Churn cao, switch sang đối thủ |

→ Tổng hợp thành **Brand Equity Score** dạng radar 4 trục.

### A3. Mobile-app-specific Brand Signals

Đây là phần khác biệt lớn nhất so với brand audit FMCG. Chỉ áp dụng cho app:

#### A3.1 Store Health Check
- **Branded search ranking** — search "[brand name]" trong store: app có ở vị trí #1 không?
- **Brand keyword competitor bidding** — đối thủ có chạy ASA/UAC trên brand keyword của mình không? (Nếu có → đang bị "săn brand").
- **Organic install share** — Organic / Total. < 30% = brand pull yếu.
- **Direct install** (gõ thẳng tên app) — proxy cho TOM awareness.
- **Share of Voice trong category** — % app rank trong top 50 keyword chính của category.

#### A3.2 Review Sentiment & Recall
- **Sentiment split:** % positive / neutral / negative trong 12 tháng.
- **Review themes** — gom theo:
  - Khen tính năng / khen UX / khen brand ("đẹp", "tin tưởng", "yêu") / khen support
  - Chê tính năng / chê bug / chê pricing / chê deception
- **Brand-attributed reviews** — review nhắc tên brand không, miêu tả như thế nào? → **đây là perception thật, free**.
- **Trust signals** — số lượng review, recency, response rate từ developer.

#### A3.3 Brand Abuse & Protection
Mobile app dễ bị clone hơn FMCG. Check 3 tầng:
- **Clone apps** — app cùng tên / tên gần giống / cùng icon trên store. Dùng store search + Appknox/AppFigures.
- **Trademark violation** — đối thủ chạy ads / dùng tên brand trong title-keyword.
- **Fake reviews** — review chất lượng thấp, bursty, ngôn ngữ template, IP cluster.

→ Mỗi vi phạm phát hiện được phải có: **screenshot + tên app vi phạm + link store + action đề xuất** (DMCA, Apple/Google takedown form, legal cease-and-desist).

#### A3.4 Cross-channel Brand Consistency
Kiểm chứng **brand guideline** có được áp dụng đồng bộ:
- App icon vs Logo trên website / FB / TikTok
- Screenshot color palette vs brand palette
- Tone of voice trong: app copy, push notification, store description, social caption, ads copy
- Mascot xuất hiện đầy đủ?

Lệch ở đâu → flag, vì user nhận diện brand qua nhiều touchpoint.

### A4. Diagnosis Framework cho Brand Health

Cho mỗi phát hiện, trả lời 4 câu:

```
## [Tên phát hiện]

### 📊 HIỆN TRẠNG
- [Số liệu thực, có nguồn]
- Benchmark đối thủ: [số liệu]

### ⚠️ VẤN ĐỀ
- Tầng funnel nào bị rò rỉ? (Awareness / Familiarity / Consideration / Preference / Loyalty / Advocacy)
- Trụ cột equity nào yếu? (Awareness / Quality / Associations / Loyalty)

### 🔍 NGUYÊN NHÂN (giả thuyết, ghi rõ là giả thuyết nếu chưa verify)
- Internal: positioning, product, marketing mix
- External: market shift, đối thủ tấn công, brand abuse

### 🎯 ACTION
- 🔴 Critical (fix < 4 tuần) | 🟡 Important (4-12 tuần) | 🔵 Strategic (3-6 tháng)
- Owner: Brand / Marketing / Product / Legal
- Metric to track: [chỉ số đo lường tác động]
```

---

## PHẦN B — BRAND POSITIONING

### B1. Đánh giá Positioning hiện tại

Bước 1: Lấy **Intended Brand Identity** từ phần 0.3.

Bước 2: Lấy **Perceived Brand** từ data:
- Top attributes user gán cho app trong survey (#12)
- Themes lặp lại trong reviews (#1) — đặc biệt review 5★ và 1★
- Cách đối thủ định vị trên store (subtitle, screenshot copy, video tagline)
- Social mentions (#7) — user mô tả app bằng từ gì?

Bước 3: Tính **Perception Drift Score**:
```
| Intended attribute | Perceived rank | Match? |
|--------------------|----------------|--------|
| #1 "thông minh"    | xuất hiện top 5 reviews | ✅ |
| #2 "vui"           | không xuất hiện         | ❌ Drift |
| #3 "uy tín"        | xếp #2 perceived        | ✅ |

Drift score: 1/3 attributes lệch → 33% drift
```

> Drift > 30% → cần intervention. > 50% → cân nhắc repositioning.

### B2. Perceptual Map (positioning canvas)

Vẽ 2D map với 2 trục là 2 thuộc tính quan trọng nhất với audience:

**Ví dụ trục cho EdTech learning app:**
- Trục X: "Học vui ↔ Học nghiêm túc"
- Trục Y: "Cho người mới ↔ Cho người đã giỏi"

Hoặc:
- Trục X: "Tự học ↔ Có giáo viên/cộng đồng"
- Trục Y: "Free-first ↔ Premium-first"

**Cách vẽ:**
1. Chọn 2 trục — **dựa trên what audience cares about**, không phải feature checklist
2. Plot vị trí app + 3-5 đối thủ chính
3. Identify:
   - **Crowded space** — nhiều brand cụm — cạnh tranh khốc liệt
   - **White space** — chưa ai chiếm — cơ hội
   - **Misalignment** — vị trí đang plot ≠ vị trí intended

→ Output dưới dạng bảng (tọa độ X,Y có lý giải) + mô tả white space.

### B3. POD / POP / RTB Framework

| Khái niệm | Định nghĩa | Đo bằng |
|-----------|------------|---------|
| **POD** (Point of Difference) | Cái app làm ĐƯỢC mà đối thủ KHÔNG làm được — hoặc làm tốt hơn rõ rệt | Feature comparison + survey "App nào tốt nhất ở [X]?" |
| **POP** (Point of Parity) | Cái phải có để được coi là chơi cùng league. Thiếu = bị loại trước cả khi cạnh tranh POD | Category benchmark feature checklist |
| **RTB** (Reasons to Believe) | Bằng chứng cụ thể chứng minh POD là thật | User testimonials, awards, đặc trưng tech, số liệu |

**Quy tắc:**
- POD phải: **(1) khác biệt thật**, **(2) audience care**, **(3) sustainable** (đối thủ khó copy nhanh)
- POP đầy đủ trước, POD sau. Thiếu POP nhưng có POD = "cool but not enough".
- RTB phải concrete. "AI thông minh" không phải RTB. "AI fine-tune trên 50K bài JLPT thật" mới là RTB.

### B4. Positioning Statement Formula

Viết theo công thức chuẩn:

```
Đối với [TARGET AUDIENCE rõ ràng — nhân khẩu + nhu cầu cụ thể],
[BRAND] là [CATEGORY / FRAME OF REFERENCE]
mà [SINGLE MOST COMPELLING BENEFIT — POD chính]
bởi vì [RTB cụ thể nhất],
khác với [COMPETITOR FRAME] — [diễn giải khác biệt].
```

**Ví dụ áp dụng cho app học JLPT:**
> Đối với học viên JLPT N3-N1 đã học tự túc và đang chuẩn bị thi trong 3-6 tháng,
> Migii JLPT là app luyện thi chính thức của người ôn JLPT
> giúp người học đạt mục tiêu điểm cao nhất với thời gian ôn tối ưu
> bởi vì hệ thống đề thi mô phỏng 100% format thật và dữ liệu phân tích lỗi sai theo skill/chapter,
> khác với các app học tổng quát — Migii sinh ra để THI ĐẬU, không phải để học chơi.

→ Ngắn, sắc, **không pha 3 ý**. Chỉ 1 POD chính.

### B5. Brand Archetype Layer (optional but useful)

12 archetypes Jung (theo Margaret Mark & Carol Pearson). Mỗi app **chọn 1 chính, có thể 1 phụ**.

| Archetype | Motto | Phù hợp app | Ví dụ |
|-----------|-------|-------------|-------|
| **Sage** | "Sự thật sẽ giải phóng bạn" | Học tập nghiêm túc, tra cứu | *(điền app cùng ngành — xem `knowledge-base/vertical/competitors.md`)* |
| **Hero** | "Có chí thì nên" | Luyện thi, vượt thử thách | Migii TOPIK |
| **Caregiver** | "Yêu thương người khác như chính mình" | Hỗ trợ phụ huynh, chăm sóc | App học cho trẻ em |
| **Explorer** | "Đừng tự nhốt mình" | Khám phá ngôn ngữ-văn hóa | HeyJapan, HeyKorea (lifestyle) |
| **Creator** | "Nếu nó hình dung được, nó tạo ra được" | Tools sáng tạo | — |
| **Jester** | "Sống chỉ một lần" | Học vui, gamified, viral | Duolingo |
| **Magician** | "Tôi làm điều kỳ diệu xảy ra" | Transformation promise | — |
| **Lover** | "Bạn là tất cả với tôi" | Kết nối, cảm xúc | Dating, mạng xã hội |
| **Ruler** | "Quyền lực không phải tất cả, nó là điều duy nhất" | Premium, status | Apps cao cấp |
| **Innocent** | "Tự do để là chính mình" | Đơn giản, tin cậy | — |
| **Outlaw** | "Luật lệ là để phá vỡ" | Disruptive | — |
| **Everyman** | "Mọi người đều bình đẳng" | Mass market | Zalo, FB |

Cross-check: **Tone of voice** (intended ở 0.3) có khớp archetype không? Lệch = inconsistency.

### B6. Khi nào cần Brand Repositioning (HBS framework)

Reposition là quyết định lớn — chỉ làm khi xuất hiện ≥ 1 trong 5 trigger:

1. **Market shift** — audience hành vi thay đổi (vd: COVID đẩy học online lên đầu tiên).
2. **Competitive disruption** — đối thủ mới chiếm sweet spot, mình bị đẩy ra rìa.
3. **Brand drift** — perception lệch intent > 50% (xem Drift Score).
4. **Audience expansion** — muốn mở rộng sang tệp mới mà brand hiện tại không nói được với họ.
5. **Performance plateau** — growth flat dù performance marketing bơm tiền — dấu hiệu brand pull yếu.

**Repositioning process (4 bước):**

```
1. RESEARCH
   - Brand audit (chính skill này) + competitive deep dive + audience research
   - Quantify drift, identify white space

2. STRATEGY
   - New positioning statement
   - New POD/POP/RTB
   - New tone & visual direction
   - Migration plan (gradual vs reveal)

3. EXECUTION
   - Internal alignment (team, stakeholders)
   - Asset refresh: logo, store listing, ads, social
   - Launch communication
   - Risk: alienating existing loyalists — mitigate bằng story bridge

4. EVALUATION
   - Track brand health metrics 3-6 tháng sau launch
   - So sánh trước/sau cho từng tầng funnel
   - Soft KPIs (sentiment shift) trước Hard KPIs (install/revenue)
```

> Reposition KHÔNG phải đổi logo. Logo refresh là rebrand visual. Reposition là đổi **vị trí trong tâm trí user** — visual chỉ là 1 phần.

---

## PHẦN C — OUTPUT FILE .DOCX

Tạo file .docx theo skill `docx`. Đọc `/mnt/skills/public/docx/SKILL.md` trước khi build.

### Cấu trúc báo cáo (full audit — Brand Health + Positioning):

```
📄 Brand_Audit_[AppName]_[Date].docx

TRANG BÌA
- "BRAND HEALTH & POSITIONING AUDIT"
- [App Name] | [Market] | [Date]
- Competitors benchmarked: [list]

EXECUTIVE SUMMARY (1 trang)
- 3 key strengths
- 3 critical issues
- 3 strategic recommendations
- Brand Health Score: [X/100]
- Positioning Drift Score: [X%]

PART 1 — INTENDED BRAND IDENTITY
- Tóm tắt intake (mục 0.3)

PART 2 — BRAND HEALTH FUNNEL ANALYSIS
- 7 tầng: Awareness → Advocacy
- Conversion rate giữa các tầng
- Diagnosis: tầng nào leak

PART 3 — BRAND EQUITY (radar 4 trục)
- Awareness | Quality | Associations | Loyalty
- So sánh với top 2 đối thủ

PART 4 — MOBILE-APP SIGNALS
- 4.1 Store Health
- 4.2 Review Sentiment & Themes
- 4.3 Brand Abuse Scan
- 4.4 Cross-channel Consistency

PART 5 — POSITIONING ANALYSIS
- 5.1 Intended vs Perceived (Drift Score)
- 5.2 Perceptual Map (vẽ 2D, plot app + đối thủ)
- 5.3 POD / POP / RTB matrix
- 5.4 Brand Archetype assessment

PART 6 — RECOMMENDATIONS
- 6.1 Positioning Statement (đề xuất mới hoặc tinh chỉnh)
- 6.2 Quick wins (< 4 tuần)
- 6.3 Strategic moves (3-6 tháng)
- 6.4 Repositioning roadmap (nếu cần)

APPENDIX
- Data sources used + gaps
- Attribute scoring matrix
- Brand abuse evidence (screenshots)
```

### Quy tắc tạo file:
- Font: Arial, 12pt body, 14pt heading
- Tables có border + header shading
- Charts: radar (equity), funnel (health), 2D scatter (perceptual map)
- Validate file sau khi tạo
- Output → `/mnt/user-data/outputs/`
- Present file bằng `present_files`

---

## PHẦN D — QUY TẮC VẬN HÀNH

1. **Phân biệt Brand vs Performance.** Install giảm KHÔNG đồng nghĩa brand yếu. Đầu tiên cô lập biến: branded vs non-branded keyword performance, organic vs paid install. Brand chỉ "có vấn đề" khi tín hiệu ở **branded layer** kém (branded search giảm, recall giảm, sentiment xấu, NPS xuống).

2. **Intended ≠ Perceived = Vấn đề.** Toàn bộ Phần B xoay quanh khoảng cách này. Đo trước, kết luận sau.

3. **POD phải là cái user CARE.** App có thể có 100 tính năng độc đáo nhưng nếu user không quan tâm thì không thành POD. Verify bằng survey hoặc review sentiment.

4. **Khi data thiếu → ghi rõ "Data gap" và đề xuất phương pháp thu thập.** Không bịa survey result, không gán perception.

5. **Brand abuse là legal track + product track.** Trong report tách riêng action: legal action (DMCA, takedown) ≠ product action (làm app dễ phân biệt hơn).

6. **Reposition là last resort.** Trừ khi drift > 50% hoặc gặp 1 trong 5 trigger HBS. Trước đó, thử **brand reinforcement** (làm rõ POD hiện tại) hoặc **brand extension** (mở rộng story) trước.

7. **Output tiếng Việt.** Thuật ngữ chuyên môn giữ English (POD, POP, RTB, archetype, perceptual map, etc.).

8. **Cross-reference với các skill khác** (sửa 22/09/2026 — sáu tên cũ ở đây là của một bộ
   plugin khác, chưa bao giờ tồn tại trong repo này nên sáu nhánh đều là ngõ cụt):
   - `ua-aso-specialist` (Mode A) → dữ liệu phía cửa hàng (rating, thứ hạng, từ khoá)
   - `social-media-specialist` → cảm nhận thương hiệu trên kênh social
   - `leader-mkt` → bối cảnh số kinh doanh (doanh thu, chi phí, các chỉ số chính)
   - `ua-leader` → tách lượt tải theo thương hiệu và ngoài thương hiệu
   - `social-booking-specialist` → khi đề xuất hoạt động xây thương hiệu qua KOL
   - `campaign-holder` → khi tái định vị cần một chiến dịch đa kênh

9. **Sub-agents trong skill này** (xem chi tiết tại `agents/00-README.md` — số thứ tự = thứ tự pipeline):
   - **`agents/01-sentiment-miner.md`** — extract themes & perceived attributes từ reviews/social/NPS (CHẠY ĐẦU TIÊN khi có data text)
   - **`agents/02-brand-health-analyzer.md`** — phân tích Funnel + Equity + Mobile signals
   - **`agents/03-brand-abuse-detector.md`** — clone apps, fake reviews, trademark violation (chạy parallel với 02)
   - **`agents/04-positioning-analyzer.md`** — Drift Score + Perceptual Map + POD/POP/RTB + Repositioning decision
   - **`agents/05-report-writer.md`** — assembly final .docx (BƯỚC CUỐI)
   - Pipeline mặc định: `01` → (`02` ‖ `03`) → `04` → `05`

### Quick reference flow

```
User: "Khám brand health [App Name]"

→ Hỏi scope: Health / Positioning / Both?
→ Hỏi: dòng sản phẩm, market, đối thủ
→ Brand intake (mục 0.3): hỏi intended identity
→ Yêu cầu data theo Nhóm 1/2/3 — checklist rõ ràng
→ Phân tích:
   • Health: funnel + equity + mobile signals + abuse
   • Positioning: intended vs perceived + perceptual map + POD/POP/RTB
→ Mỗi phát hiện viết theo Hiện trạng → Vấn đề → Nguyên nhân → Action
→ Tạo .docx → present file
→ Hỏi user có muốn drill-down hoặc lập repositioning roadmap không
```

---

## PHẦN E — REFERENCE BENCHMARKS (sơ bộ — tinh chỉnh theo market)

Các benchmark dưới đây là **starting point**. Phải hiệu chỉnh theo market, category, app maturity.

| Metric | Yếu | OK | T�

---

### Không bịa khoảng trống tính năng của đối thủ (BẮT BUỘC)

> Luật này trước ở CLAUDE.md; từ 23/08/2026 sống ở đây.

Khi dựng phân tích cạnh tranh hoặc tìm điểm khác biệt: với đối thủ mạnh, **mặc định giả định họ CÓ đủ tính năng tương đương (kể cả AI)** trừ khi có bằng chứng ngược lại.

- **KHÔNG** lấy một "khoảng trống tính năng" tưởng tượng làm điểm khác biệt. Đối thủ thường đã có thứ ta tưởng họ thiếu.
- Chuyển trục khác biệt sang **năng lực thực thi**: truyền thông, độ phủ, cộng đồng, hợp tác, đa thị trường, chăm sóc người dùng.
- Muốn dùng một tuyên bố về tính năng đối thủ làm neo → **verify trước** qua tài liệu, web, hoặc lời người dùng.
- Bảng đối chiếu tính năng từng đối thủ + phản ví dụ: `knowledge-base/vertical/competitors.md` (tầng dọc ngành ở gốc repo).
