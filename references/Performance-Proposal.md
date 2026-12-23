# Đề xuất: In-App Marketing Skills cho Mazii

> **Loại:** Proposal
> **Cập nhật:** 07/04/2026 | **Nguồn:** Phiên làm việc nội bộ
>
> Tài liệu này ghi lại phân tích toàn cảnh In-App Marketing và đề xuất 3 skills mới.
> Chờ duyệt trước khi triển khai.

---

## Kiến trúc Skills — Generic Framework + Knowledge Base

> Cập nhật 07/04/2026 — phản ánh thiết kế cuối cùng sau khi tạo xong 3 skills.

3 skills được thiết kế theo nguyên tắc **tách biệt framework và data**:

```
.claude/skills/*/SKILL.md           → Methodology (generic, không Mazii-specific)
.claude/skills/*/references/        → Framework files (reusable cho mọi subscription app)
knowledge-base/product/             → Data Mazii: pricing, packages, noti system, features
knowledge-base/performance/         → Metrics data: event tracking, funnel baseline (anh tự thêm)
```

| Loại file | Ở đâu | Ví dụ | Cập nhật khi nào |
|-----------|-------|-------|-----------------|
| **Framework** | `skills/*/references/` | `pricing-psychology.md`, `subscription-metrics.md` | Hiếm — chỉ khi methodology thay đổi |
| **Data Mazii** | `knowledge-base/product/` | `packages-pricing.md`, `noti-system.md` | Mỗi khi giá/tính năng/rule thay đổi |
| **Metrics/Context** | `knowledge-base/performance/` | `event-tracking.md`, funnel data | Thêm mới khi có data mới |

**Lợi ích:** Khi Mazii thay đổi giá, tính năng, hay quy tắc noti — chỉ cần cập nhật 1 file trong `knowledge-base/`, không cần đụng vào skill logic.

---

## Bối cảnh

Project hiện tại có 11 AI skills cover tốt **UA (User Acquisition)** — đưa user đến app. Nhưng **In-App Marketing** — mọi thứ xảy ra SAU khi user install — gần như chưa có skill nào cover trực tiếp.

Copywriter viết được copy cho paywall, notification, email... nhưng chỉ là EXECUTION (viết gì). Thiếu hoàn toàn STRATEGY layer (gửi cho ai, lúc nào, flow ra sao, test gì).

Đây là gap lớn nhất trong bộ skills hiện tại — đặc biệt với Mazii (subscription app, revenue phụ thuộc vào conversion free→paid và retention).

---

## 12 hoạt động In-App Marketing

### Tổng quan

| # | Hoạt động | Mô tả | Metrics chính |
|---|-----------|-------|--------------|
| 1 | **Onboarding Flow** | Trải nghiệm lần đầu: tutorial, chọn level, permission prompts, demo value nhanh nhất | D1 retention, onboarding completion rate, permission opt-in rate |
| 2 | **Paywall / Monetization** | Màn hình upgrade: pricing display, trial offers, feature comparison free vs premium, upgrade prompts | Trial start rate, CR free→paid, revenue/user, payback period |
| 3 | **Push Notifications** | Nhắc ôn từ vựng, streak reminder, re-engagement, feature mới, seasonal events | Open rate, CTR, opt-in rate, uninstall rate after push |
| 4 | **In-App Messages** | Banners, modals, tooltips, bottom sheets — trigger theo hành vi user trong app | Impression, CTR, conversion, dismiss rate |
| 5 | **Email Lifecycle** | Onboarding sequence, trial expiring, churn prevention, win-back lapsed users | Open rate, CTR, reactivation rate |
| 6 | **Rating/Review Prompts** | Timing hỏi review, sentiment routing (happy → Store, unhappy → feedback form), copy prompt | Rating velocity, avg rating, review sentiment |
| 7 | **Retention Mechanics** | Streaks, daily goals, progress tracking, gamification, badges, rewards | D7/D30 retention, DAU/MAU, session frequency |
| 8 | **Feature Adoption** | Giới thiệu feature mới/chưa dùng: tooltip, spotlight, contextual prompt | Feature discovery rate, usage after prompt |
| 9 | **In-App Events** (Store) | Events hiển thị trên App Store/Play Store — seasonal, challenges, feature highlights | Event impressions, event-driven installs/reactivations |
| 10 | **Personalization** | Segment-based content: user mới vs cũ, level N5 vs N1, market VN vs JP | Conversion lift per segment, engagement per cohort |
| 11 | **Referral / Viral Loops** | Mời bạn, share achievement, social proof trong app | Invite send rate, invite conversion rate, K-factor |
| 12 | **A/B Testing In-App** | Test paywall design, copy, pricing, flow variants — foundation cho mọi optimization | Statistical significance, conversion lift, revenue impact |

### Relevance cho Mazii

| Hoạt động | Mazii relevance | Lý do |
|-----------|----------------|-------|
| Onboarding | **Cao** | Learning app cần show value nhanh (tra từ đầu tiên, chọn level JLPT) |
| Paywall | **Rất cao** | Revenue driver chính — subscription model, cần optimize conversion |
| Push Notifications | **Rất cao** | Flashcard AI nhắc ôn = core feature, push = delivery mechanism |
| In-App Messages | **Cao** | Highlight features chưa dùng (OCR, flashcard, JLPT, cộng đồng) |
| Email Lifecycle | **Trung bình** | VN dùng email ít hơn push, nhưng quan trọng cho market global |
| Rating Prompts | **Cao** | 4.8★ cần maintain, review velocity = ranking signal |
| Retention Mechanics | **Rất cao** | Learning app sống chết ở retention — streak, daily goal |
| Feature Adoption | **Cao** | Nhiều features (OCR, flashcard, JLPT, cộng đồng) mà user có thể chưa biết |
| In-App Events | **Cao** | JLPT season, Tết, back-to-school |
| Personalization | **Cao** | Level tiếng Nhật khác nhau = nhu cầu khác nhau |
| Referral | **Trung bình** | Learning apps có viral potential qua study groups |
| A/B Testing | **Quan trọng** | Foundation cho mọi optimization ở trên |

---

## Skills hiện có cover được gì?

| Hoạt động | Skill hiện có | Mức độ cover | Gap |
|-----------|--------------|-------------|-----|
| Onboarding | Không | ❌ | Thiếu hoàn toàn — flow design, permission strategy, value demo |
| Paywall | **copywriter** | ⚠️ Copy only | Thiếu pricing psychology, trial strategy, feature gating, A/B design |
| Push Notifications | **copywriter** | ⚠️ Copy only | Thiếu timing, frequency cap, segmentation, trigger rules |
| In-App Messages | **copywriter** | ⚠️ Copy only | Thiếu trigger design, placement strategy, targeting |
| Email Lifecycle | **copywriter** | ⚠️ Copy only | Thiếu sequence design, automation flow, lifecycle stages |
| Rating Prompts | **ua-aso-specialist** | ⚠️ Sơ lược | Nhắc đến nhưng không chuyên sâu (timing, routing, copy) |
| Retention | Không | ❌ | Thiếu hoàn toàn — streak design, gamification, churn prediction |
| Feature Adoption | Không | ❌ | Thiếu hoàn toàn — discovery flow, tooltip strategy |
| In-App Events | **ua-aso-specialist** + **producer** | ✅ | Cover được |
| Personalization | Không | ❌ | Thiếu hoàn toàn — segmentation, dynamic content |
| Referral | Không | ❌ | Thiếu hoàn toàn |
| A/B Testing | **ua-paid-ads-specialist** | ⚠️ Ads only | Framework A/B cho ads, không cho in-app |

**Tóm lại:** Copywriter cover COPY. ASO cover In-App Events. Phần còn lại — STRATEGY, TIMING, SEGMENTATION, UX FLOW, METRICS — trống hoàn toàn.

---

## Đề xuất: 3 Skills mới (Option A)

### Tại sao 3 skills, không phải 1 hoặc 2?

- **Mazii là subscription app** → paywall/monetization đủ phức tạp và quan trọng để xứng 1 skill riêng
- **Retention là sống còn** cho learning app — streak, push timing, gamification cần depth
- **Lifecycle strategy** cần bird's-eye view — khác mindset "tối ưu từng touchpoint"
- **Pattern tương tự UA:** đã tách ASO Specialist (strategy) vs ASO Producer (execution) vs Paid Ads (media buying) — 3 vai trò khác nhau cùng mục tiêu

### Skill 1: Monetization Specialist

**Vai trò:** Chuyên gia tối ưu chuyển đổi free → paid và tối đa revenue per user.

**Cover (theo thứ tự ưu tiên thực tế):**

**[P0 — Công việc hàng tuần] Sale Promotion Planning**
- Lên kế hoạch mini camp sale theo tuần/tháng: thông điệp chủ đạo, % discount, quà tặng kèm, đối tượng nhận offer
- Lịch sale trong tháng: phân bổ sự kiện, tránh cannibalization giữa các đợt, timing theo mùa (JLPT season, Tết, back-to-school)
- Coordination với In-App-Marketing Specialist: xác định offer → bàn giao brief để plan noti + banner
- Brief cho Copywriter: thông điệp sale, urgency copy, CTA

**[P1 — Tối ưu ongoing] CR Optimization — Chiến thuật bào tiền**
- Paywall screen strategy: layout, feature comparison, trigger điểm (sau bao nhiêu hành vi mới show)
- Upgrade prompt timing: trigger events sau khi user thấy value, hit limit, hoặc trong seasonal window
- A/B test design: test gì, sample size, duration, primary metric (trial start rate vs CR)
- Subscription analytics: MRR, churn rate, LTV by cohort, trial→paid CR, payback period
- Win-back offers cho expired subscribers

**[P2 — Quyết định định kỳ] Pricing, Packaging & Trial**
- Pricing psychology: anchoring, decoy effect, charm pricing, price-per-day framing
- Packaging: số gói, feature gating (cái gì free / premium), usage limit strategy
- Trial strategy: trial length, free trial vs freemium vs hybrid, grace period
- Market-specific pricing: VN vs JP vs TW vs ID — sức mua và elasticity khác nhau

**Không cover (để skill khác):**
- Viết copy paywall / promotion → Copywriter
- Lên plan gửi noti/banner cho sale → In-App-Marketing Specialist
- Onboarding flow → Growth Strategist

**Output Format & Modes (Kiểu C — Mixed):**

| Mode | Khi nào dùng | Output |
|------|-------------|--------|
| **Sale Planning** | Đầu tuần / đầu tháng | Kế hoạch sale: ngày, offer, segment, brief cho Copywriter + In-App-Marketing |
| **CR Audit** | Khi CR drop hoặc theo định kỳ | Báo cáo: CR hiện tại vs benchmark, root cause, đề xuất 3 action ưu tiên |
| **A/B Test Design** | Khi cần test paywall/offer mới | Test plan: hypothesis, variants, sample size, duration, primary metric, success criteria |
| **Pricing Review** | Khi đổi gói / vào market mới | Recommendation: packaging model, giá, trial length, kèm rationale |

**SOP tóm tắt:**
1. Thu thập context: đang cần sale planning hay CR optimization? Market nào? Data có sẵn gì?
2. Phân tích hoặc lên plan theo mode
3. Output: plan/report + brief sẵn dùng cho Copywriter và/hoặc In-App-Marketing Specialist
4. (Nếu strategy lớn) → The Evil phản biện trước khi finalize

**Integration:**
- **Input từ:** ua-paid-ads-specialist (CPI by source → tính payback), ua-aso-specialist (store conversion data), Growth Strategist (lifecycle stage → biết khi nào show offer)
- **Output cho:** copywriter (brief viết paywall copy, promotion copy), per-iam-specialist (brief để plan noti/banner cho sale)
- **Phối hợp:** the-evil (phản biện pricing strategy), visualizer (dashboard MRR/churn)

**Metrics chịu trách nhiệm:**
- Trial start rate
- Trial → Paid CR
- Free → Paid CR (overall)
- Revenue per user (ARPU)
- Subscriber churn rate
- Payback period
- LTV by acquisition source

**Ưu tiên:** P0 — ảnh hưởng revenue trực tiếp nhất.

#### Pricing & Packaging Framework (chi tiết bổ sung)

Pricing/packaging là quyết định ẢNH HƯỞNG LỚN NHẤT đến revenue — trước cả paywall copy hay CTA. Giá sai thì copy hay cũng không cứu được. Paywall Specialist cần cover đầy đủ:

**1. Packaging — Bao nhiêu gói, gói nào chứa gì?**

| Model | Khi nào dùng | Ví dụ |
|-------|-------------|-------|
| **1 gói duy nhất** (all-or-nothing) | App đơn giản, feature set nhỏ, không cần phân tầng | Premium = mở khóa tất cả |
| **2 gói** (free + premium) | Phổ biến nhất cho utility/learning apps. Free đủ dùng, Premium = power user | Mazii Free vs Mazii Premium |
| **3 gói** (basic + pro + premium) | Khi cần decoy pricing — gói giữa là target, gói cao làm anchor | Basic 49K / Pro 99K (★) / Premium 149K |
| **Freemium + Usage limit** | Feature mở hết nhưng giới hạn lượng dùng (số từ tra/ngày, số flashcard) | Tra 20 từ/ngày free, unlimited = Premium |
| **Freemium + Ads** | Free có ads, Premium bỏ ads + thêm features | Mazii hiện tại: giảm ads → CR tăng 84% |

Skill cần phân tích: model nào phù hợp Mazii từng market? VN (giá thấp, volume cao) có thể khác JP (giá cao, quality-focused).

**2. Pricing — Giá bao nhiêu, hiển thị thế nào?**

Pricing psychology mà skill cần master:

| Kỹ thuật | Mô tả | Ví dụ Mazii |
|----------|-------|-------------|
| **Anchoring** | Hiện gói đắt nhất trước → gói target trông "rẻ" | Hiện Premium 149K trước → Pro 99K trông hợp lý |
| **Decoy effect** | Gói "bẫy" làm gói target hấp dẫn hơn | Basic 49K (ít feature) vs Pro 99K (đủ feature) vs Premium 149K (thêm ít) → Pro win |
| **Charm pricing** | 99K thay vì 100K — não đọc "chín mươi mấy" thay "một trăm" | 99.000đ, $4.99, ¥490 |
| **Price-per-day framing** | Chia giá năm thành giá/ngày → nghe rẻ hơn | "Chỉ 2.700đ/ngày" thay "99K/tháng" |
| **Annual vs Monthly** | Annual discount khuyến khích commitment + reduce churn | Tháng 99K vs Năm 799K (tiết kiệm 33%) |
| **Market-specific pricing** | Sức mua khác nhau → giá khác nhau | VN: 99K, JP: ¥980, TW: NT$299, ID: Rp49.000 (KB: ID có giá riêng, thấp hơn) |
| **Introductory offer** | Giá ưu đãi tháng đầu → lock user vào subscription | Tháng đầu 49K, sau đó 99K/tháng |

**3. Trial Strategy — Dùng thử thế nào?**

| Chiến lược | Ưu điểm | Nhược điểm | Phù hợp khi |
|-----------|---------|-----------|------------|
| **Free trial 3 ngày** | Urgency cao, quyết định nhanh | Chưa đủ thấy value → CR thấp | App simple, value rõ ràng ngay |
| **Free trial 7 ngày** | Balance urgency + value discovery | Nhiều user quên hủy → complaint | App cần vài ngày để show value (learning app) |
| **Free trial 14 ngày** | User fully experience product | Urgency thấp, procrastination | App complex, cần thời gian build habit |
| **No trial, freemium** | Không commitment barrier | Khó convert nếu free "đủ xài" | App có feature gap rõ free vs paid |
| **Trial + Soft paywall** | Trial mở hết, sau trial chuyển freemium (không lock hoàn toàn) | Phức tạp | Learning app — không muốn block user hoàn toàn |

Skill cần recommend trial length dựa trên: time-to-value (Mazii: tra từ đầu tiên = nhanh, nhưng flashcard cần 3-5 ngày thấy hiệu quả), industry benchmark, và churn data.

**4. Feature Gating — Cái gì free, cái gì premium?**

Nguyên tắc: Free phải đủ VALUE để user MUỐN premium, nhưng không quá đủ để user KHÔNG CẦN premium.

| Chiến lược | Ví dụ Mazii | Risk |
|-----------|-------------|------|
| **Core free, Advanced premium** | Tra từ free, OCR + flashcard AI + JLPT premium | Core quá mạnh → user không upgrade |
| **All features, Usage limit** | Mọi feature nhưng giới hạn 20 từ/ngày | Limit quá thấp = frustrating, quá cao = đủ dùng |
| **Time-limited full access** | 7 ngày full → sau đó freemium | User biết "mất gì" → loss aversion mạnh |
| **Tiered unlock** | N5 free, N4-N1 premium | Phù hợp learning progression |

Skill cần phân tích: feature nào của Mazii tạo "aha moment" (khoảnh khắc user thấy value)? Feature đó nên FREE (để hook) hay PREMIUM (để convert)?

**5. Phối hợp Pricing → Copywriter**

Sau khi Paywall Specialist quyết định pricing/packaging → brief cho Copywriter viết copy tương ứng:

```
Pricing decision (Paywall Specialist):     Copy execution (Copywriter):
├── 3 gói: Free / Pro 99K / Premium 149K  ├── Tên gói hấp dẫn + feature list copy
├── Pro là "recommended" (decoy)           ├── Visual highlight "Phổ biến nhất" badge
├── Trial 7 ngày                           ├── CTA: "Dùng thử 7 ngày miễn phí"
├── Show paywall sau khi user tra 5 từ     ├── Copy match context: "Bạn vừa tra 5 từ..."
├── Annual discount 33%                    ├── Anchoring copy: "Chỉ 2.700đ/ngày"
└── Market-specific giá VN                 └── Localize: giá VNĐ, ngôn ngữ VN
```

---

### Skill 2: In-App-Marketing Specialist

**Vai trò:** Chuyên gia lên kế hoạch và tối ưu toàn bộ communication trong app — notification, banner, popup — đồng thời phân tích retention/engagement để đề xuất action cụ thể.

**Cover (theo thứ tự ưu tiên thực tế):**

**[P0 — Công việc hàng ngày/tuần] Notification & Banner/Popup Planning**
- Lên content calendar cho push notification + in-app message theo ngày/tuần/tháng
- Cover cả sale promotion từ Monetization Specialist: nhận offer brief → plan noti + banner tương ứng (timing, segment, frequency)
- Push notification strategy: timing, frequency cap, segmentation theo behavior, trigger rules, opt-in optimization
- In-app message strategy: trigger events, placement (banner/modal/bottom sheet), targeting rules, dismiss vs snooze
- Notification fatigue management: priority ranking, quiet hours, không spam cùng 1 message nhiều channel
- Brief cho Copywriter: message copy, CTA, tone per segment

**[P1 — Phân tích & đề xuất action] Retention & Engagement Optimization**
- Đọc và diễn giải chỉ số từ GA4 + event tracking: D1/D7/D30 retention, session frequency, feature usage
- Xác định điểm drop và nguyên nhân (cohort analysis, retention curve shape, churn timing)
- Đề xuất action cụ thể để giải quyết: re-engagement push sequence, streak/gamification tweak, feature spotlight
- Re-engagement flows: lapsed user → push sequence → in-app welcome back → value reminder
- Streak & gamification: streak rules, daily goals, badges, difficulty curve

**[P2 — Ongoing] Engagement Mechanics**
- Rating/review prompt strategy: timing, sentiment routing (happy → Store, unhappy → internal form)
- Feature adoption: discovery flow, tooltip sequencing, contextual prompt
- Referral/viral loop: invite mechanics, incentive, share triggers

**Không cover (để skill khác):**
- Viết notification/message copy → Copywriter
- Pricing/offer decision → Monetization Specialist
- Overall funnel analysis & flow design → Growth Strategist
- Store-level In-App Events → ua-aso-specialist

**Output Format & Modes (Kiểu C — Mixed):**

| Mode | Khi nào dùng | Output |
|------|-------------|--------|
| **Weekly/Monthly Plan** | Đầu tuần / đầu tháng | Content calendar: ngày, channel (push/banner/popup), segment, mục tiêu, brief cho Copywriter |
| **Sale Execution Plan** | Nhận brief từ Monetization Specialist | Plan chi tiết: timing, segment, creative brief — sẵn sàng để execute |
| **Retention Analysis** | Khi chỉ số drop hoặc review định kỳ | Báo cáo: chỉ số hiện tại, điểm drop, root cause, 3 action đề xuất (ưu tiên cao → thấp) |
| **Campaign Design** | Khi cần thiết kế flow re-engagement / streak | Thiết kế flow: trigger, message sequence, timing, segment, success metric |

**SOP tóm tắt:**
1. Thu thập context: planning tuần/tháng mới hay phân tích chỉ số đang có vấn đề? Có sale event incoming không?
2. Nếu planning: lấy input từ Monetization Specialist (offer) + Growth Strategist (segment) → build content calendar
3. Nếu analysis: đọc GA4/event data → xác định điểm drop → đề xuất action + brief cho Copywriter
4. Output artifact: calendar / brief / analysis report tùy mode

**Integration:**
- **Input từ:** per-monet-specialist (sale offer brief), per-funnel-specialist (segment definitions, lifecycle stage), GA4/event tracking data
- **Output cho:** copywriter (brief viết push/banner/popup copy), per-monet-specialist (feedback loop: noti performance ảnh hưởng CR)
- **Phối hợp:** the-evil (phản biện retention strategy), visualizer (retention dashboard, cohort charts)

**Metrics chịu trách nhiệm:**
- D1 / D7 / D30 retention
- DAU / MAU ratio
- Session frequency & duration
- Push opt-in rate, open rate, CTR
- Streak completion rate
- Feature discovery & adoption rate
- Rating velocity & average rating
- Churn rate (identify WHERE users drop)
- Reactivation rate (lapsed → active)

**Ưu tiên:** P1 — planning hàng tuần là việc thường xuyên nhất; retention analysis đi sau khi có data.

---

### Skill 3: Growth Strategist

**Vai trò:** Chuyên gia phân tích và thiết kế hệ thống growth — tìm điểm tắc trong funnel, đề xuất giả thuyết, thiết kế flow để tháo gỡ. Nhìn big picture từ Install → Active User → Paid User và biết CAN THIỆP ở đâu để impact lớn nhất.

**2 use case chính trong thực tế:**

**Use Case A — Funnel Analysis & Growth Hypothesis**
Tình huống: "Chỉ số business đang có vấn đề — không biết drop ở đâu và phải làm gì."

Methodology:
1. **Funnel decomposition**: Map toàn bộ funnel Install → DAU → MAU → Trial Start → Paid — tính conversion rate từng bước
2. **Bottleneck identification**: Bước nào có CR thấp nhất tương đối so với benchmark hoặc so với tuần trước? → Đây là điểm tắc ưu tiên
3. **Root cause hypotheses**: Với mỗi điểm tắc, đặt 3-5 giả thuyết có thể giải thích (ví dụ: "D3 drop 40% → giả thuyết: push D2 không đủ mạnh / streak chưa đủ habit / user chưa thấy aha moment")
4. **Growth actions**: Với mỗi giả thuyết, đề xuất action kiểm chứng (A/B test, campaign, flow thay đổi) — ưu tiên theo impact × effort

Output: **Bottleneck Map** + **Hypothesis Table** + **Prioritized Action List**

```
Funnel:          Install → D1 Retention → D7 Retention → Trial → Paid
CR hiện tại:       100%  →     35%      →     12%      →  8%  →  2.1%
Benchmark:         100%  →     40%      →     20%      → 10%  →  4%
Gap:                          -5pts         -8pts       -2pts  -1.9pts
Điểm tắc:                                  ← D7 LỚN NHẤT
```

**Use Case B — Flow Design**
Tình huống: "Cần thiết kế hoặc redesign một flow cụ thể."

Ví dụ flows thường gặp:
- **Permission flow** (notification opt-in): Hỏi khi nào? Framing thế nào? Fallback nếu từ chối?
- **Payment/checkout flow**: Bước nào, friction point ở đâu, trust signal cần đặt đâu?
- **Onboarding flow**: Step sequence, personalization fork (level JLPT?), time-to-first-value
- **Email lifecycle sequence**: Welcome → activation → trial expiring → churn prevention → win-back

Methodology:
1. **Define the goal**: Flow này convert ai sang hành động gì? Primary metric là gì?
2. **Map current flow** (nếu có): Vẽ từng bước, ghi conversion rate từng bước nếu có data
3. **Identify friction**: Bước nào drop nhiều nhất? Lý do friction là gì? (Cognitive load? Trust gap? Wrong timing?)
4. **Redesign**: Đề xuất flow mới với rationale từng bước — khi nào trigger, framing gì, fallback ra sao
5. **Handoff**: Brief cho In-App-Marketing Specialist (implement noti/banner), Monetization Specialist (nếu liên quan paywall), Copywriter (copy từng bước)

**Cover thêm:**
- Lifecycle stage definition + segmentation framework (dùng để In-App-Marketing + Monetization target đúng)
- Activation metric definition (aha moment của Mazii là gì theo từng segment?)
- Churn prediction signals (hành vi nào báo hiệu user sắp churn?)
- Cross-channel orchestration (đảm bảo push + in-app + email không conflict)
- Personalization strategy (user N5 khác N1 khác N3 — content và offer phải khác)

**Không cover (để skill khác):**
- Viết copy cho từng touchpoint → Copywriter
- Chi tiết paywall/pricing decision → Monetization Specialist
- Thực thi noti/banner calendar → In-App-Marketing Specialist
- Paid acquisition → ua-paid-ads-specialist

**Output Format & Modes (Kiểu C — Mixed):**

| Mode | Khi nào dùng | Output |
|------|-------------|--------|
| **Funnel Analysis** | Khi có chỉ số business drop hoặc review định kỳ | Bottleneck Map + Hypothesis Table + Prioritized Action List |
| **Flow Design** | Khi cần thiết kế / redesign 1 flow cụ thể | Flow diagram (text-based) + rationale từng bước + brief cho skill liên quan |
| **Segmentation Framework** | Khi cần define segment cho campaign/personalization | Segment table: định nghĩa, size estimate, trigger behavior, offer phù hợp |
| **Growth Review** | Monthly / quarterly | Scorecard: funnel health, stage distribution, LTV trajectory, top 3 growth lever |

**SOP tóm tắt:**
1. Thu thập context: Funnel analysis hay Flow design? Có data gì (GA4, RevenueCat, event tracking)?
2. Nếu Funnel: decompose → tìm bottleneck → hypothesize → prioritize actions
3. Nếu Flow: define goal → map current → identify friction → redesign → handoff brief
4. Output artifact cụ thể (không output "gợi ý chung chung") + handoff brief cho skill liên quan

**Integration:**
- **Input từ:** tất cả skill khác (data, performance), GA4/event tracking/RevenueCat data
- **Output cho:** per-monet-specialist (khi nào show paywall, offer gì theo lifecycle stage), per-iam-specialist (segment definitions, flow trigger rules), copywriter (messaging framework per stage + flow copy brief)
- **Phối hợp:** em-thu-ky (ghi strategy + hypothesis vào KB), the-evil (phản biện growth hypothesis)

**Metrics chịu trách nhiệm:**
- Funnel conversion rate từng bước (Install → D1 → D7 → Trial → Paid)
- Activation rate (% user đạt aha moment)
- Onboarding completion rate
- Stage transition rates (new → activated → engaged → subscriber)
- Permission opt-in rate (notification, tracking)
- Flow completion rate (payment flow, onboarding flow)
- Overall LTV trajectory

**Ưu tiên:** P2 — là "tầng tư duy" phối hợp P0 + P1. Nhưng Flow Design có thể triển khai song song với P0/P1 khi cần redesign flow cụ thể.

---

## Collaboration Model: 3 Skills mới + Copywriter

```
                    GROWTH STRATEGIST (P2)
                    Funnel analysis, flow design,
                    segmentation, bottleneck → hypothesis
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
    MONETIZATION      IN-APP-MARKETING  (Các skill UA
    SPECIALIST        SPECIALIST        hiện có)
    (P0)              (P1)
    Sale promotion,   Noti/banner plan,
    CR optimize,      retention analysis,
    pricing/trial     re-engagement
              │            │
              ▼            ▼
         ┌─────────────────────┐
         │     COPYWRITER      │
         │  Viết copy cho mọi  │
         │  touchpoint ở trên  │
         └─────────────────────┘
              │            │
              ▼            ▼
         THE EVIL      BRAND AUDITOR
         (phản biện)   (đúng tone?)
```

### Flow cụ thể — Ví dụ: Optimize paywall

```
1. Paywall Specialist phân tích CR hiện tại, xác định vấn đề
   → "CR 2.3%, thấp hơn benchmark 4%. Nguyên nhân: show paywall quá sớm, 
      pricing không anchor đúng, CTA yếu"

2. Paywall Specialist đề xuất strategy
   → "Delay paywall đến sau khi user tra 5 từ. Test 3 pricing layouts. 
      Trial 7 ngày thay vì 3 ngày."

3. Brief cho Copywriter
   → "Viết 3 bản copy paywall: headline + sub + feature list + CTA. 
      Tone: educational-empathetic. Target: user đã tra 5+ từ, 
      biết app có giá trị. Framework: PAS (problem = giới hạn free, 
      agitate = bỏ lỡ OCR + JLPT, solution = premium)."

4. Copywriter viết 3 bản A/B test

5. The Evil phản biện pricing strategy + copy

6. Brand Auditor check tone consistency

7. Paywall Specialist thiết kế A/B test plan
   → "Test A: current. Test B: new copy + 7-day trial. 
      Test C: new copy + 3-day trial. Primary metric: trial start rate. 
      Duration: 14 ngày. Sample: 5000 users/variant."
```

### Flow cụ thể — Ví dụ: Giảm churn D7

```
1. Engagement Specialist phân tích retention data
   → "D7 retention 12% — drop lớn nhất giữa D2→D3. 
      Users churn không quay lại sau ngày đầu."

2. Engagement Specialist đề xuất
   → "Push sequence D1-D3: 
      D1 +4h: nhắc ôn 5 từ đã tra hôm nay (personalized)
      D2 sáng: streak motivation
      D3: feature discovery (OCR camera — chưa dùng)"

3. Brief cho Copywriter
   → "3 push notifications, mỗi cái <100 ký tự. 
      Peer voice, personalized (chèn từ vựng user đã tra). 
      D1: reciprocity (tặng flashcard sẵn). 
      D2: loss aversion (streak sắp mất). 
      D3: curiosity (feature chưa biết)."

4. Copywriter viết + The Evil review

5. Engagement Specialist thiết kế test plan + frequency cap
```

---

## Thứ tự triển khai

| Phase | Skill | Timeline đề xuất | Dependency |
|-------|-------|-----------------|------------|
| **Phase 1** | Monetization Specialist | Tạo trước | Không — standalone, impact revenue ngay |
| **Phase 2** | In-App-Marketing Specialist | Sau Phase 1 | Cần product data (retention, push performance) |
| **Phase 3** | Growth Strategist | Sau Phase 1 + 2 | Cần P0 + P1 hoạt động để có execution layer |
| **Phase 1-3** | Cập nhật Copywriter integration table | Mỗi khi tạo skill mới | Thêm integration point trong Copywriter SKILL.md |

---

## Input cần thiết để tạo 3 skills

Proposal đã được finalize. Để bắt đầu tạo SKILL.md cho cả 3 skills, cần anh input thêm các file/thông tin sau:

### Nhóm 1 — Monetization Specialist
Dùng để skill biết context thực tế thay vì chỉ dùng benchmark chung:

| Cần | Dạng file | Mục đích |
|-----|----------|---------|
| Pricing & packaging hiện tại | Google Sheet / screenshot / text | Các gói sub (giá, tính năng, trial length) cho từng market (VN/JP/TW/ID) |
| Sale promotion history | Doc / sheet | Các đợt sale đã chạy: % discount, quà, thông điệp, kết quả nếu có |
| Paywall trigger hiện tại | Text mô tả / flow diagram | User gặp paywall ở bước nào, sau hành vi gì |
| Tools | Text | RevenueCat? Firebase? Appsflyer? Custom? Dùng tool nào để A/B test |

### Nhóm 2 — In-App-Marketing Specialist
| Cần | Dạng file | Mục đích |
|-----|----------|---------|
| Noti/banner template hiện tại | Screenshot / doc | Format đang dùng — để skill hiểu quy trình thực tế |
| Cấu trúc kênh gửi | Text | Push qua tool gì? In-app banner qua tool gì? (OneSignal, Braze, Firebase, custom?) |
| GA4 events đang track | Export / doc | Event nào đang có → skill biết dùng data gì để phân tích |

### Nhóm 3 — Growth Strategist
| Cần | Dạng file | Mục đích |
|-----|----------|---------|
| Funnel hiện tại (nếu có) | Sheet / dashboard link | Conversion rate từng bước Install → Paid — để có baseline |
| Flow đã có (onboarding, payment,...) | Screenshot / flow diagram | Để skill biết điểm xuất phát khi redesign |
| Aha moment / activation event hiện tại | Text | Team hiện định nghĩa "user activated" là gì? |

---

**Không có file nào thì cũng không sao** — skill sẽ bắt đầu bằng bước audit + thu thập context từ anh khi được gọi. Có file thì skill sẽ được "nạp sẵn" context để output sâu hơn ngay từ đầu.

Anh muốn bắt đầu với skill nào trước?

---

*Proposal finalized 07/04/2026. Ready để tạo skill.*

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Sharp** | Scope: **Đề xuất tạo AI skill** | Ngày: 07/04/2026

### Tổng quan
- **Số lỗ hổng**: 1 Critical, 1 Major (lưu ý), 1 Minor
- **Đánh giá tổng thể**: **Reasonable** (7/10)
- **Tóm tắt 1 dòng**: Phân chia 3 skills hợp lý về logic, nhưng proposal thiếu thứ quan trọng nhất để tạo skill tốt: mô tả cụ thể SKILL.md sẽ chứa gì, user gọi skill thì nhận được output dạng nào.

### Điểm mạnh
- Gap analysis 12 hoạt động × skills hiện có: rõ ràng, actionable
- Phân chia "Không cover (để skill khác)" cho mỗi skill: tránh overlap tốt
- Integration table (Input từ / Output cho / Phối hợp): pattern đã proven ở skills hiện có
- 2 flow ví dụ cụ thể (paywall optimize + giảm churn D7): cho thấy collaboration thực tế

### Chi tiết phản biện

#### [CRITICAL] Proposal thiếu Skill Design — chỉ có "skill làm gì", không có "skill HOẠT ĐỘNG thế nào"

- **Góc phản biện**: Blind Spots
- **Vấn đề**: Proposal mô tả chi tiết mỗi skill **cover gì** (danh sách hoạt động, metrics) nhưng hoàn toàn không mô tả:

  1. **SKILL.md structure**: Skill có bao nhiêu sections? Quy trình phân tích mấy bước? Bước 0 thu thập context hỏi gì?
  2. **Output format**: User nói "phân tích paywall giúp tôi" → skill deliver gì? File .md report? Bảng điểm? Proposal cho product team? Brief cho Copywriter?
  3. **References cần tạo**: Copywriter có 6 reference files. UA ASO Specialist có 5. Skills mới cần reference gì? `pricing-psychology.md`? `paywall-benchmarks.md`? `subscription-metrics.md`?
  4. **Modes**: Copywriter có 4 modes (Write, Review, A/B, Localize). Skills mới có modes nào? "Audit paywall" khác "optimize pricing" khác "design A/B test" — có phải 3 modes riêng?

- **Tại sao nghiêm trọng**: Không có skill design → khi bắt tay tạo SKILL.md sẽ thiếu blueprint → dễ viết skill quá generic. Skills hiện có mạnh vì có **methodology** (Pareto, Variance Decomposition, 5 Whys ở Social Specialist; 14-hạng-mục scoring rubric ở ASO Specialist) — skills mới cần tương đương.

- **Gợi ý**: Bổ sung cho mỗi skill:
  - Draft outline SKILL.md (sections chính, quy trình mấy bước)
  - Danh sách reference files cần tạo
  - Output format template (user nhận gì sau khi skill chạy xong)
  - Modes hoạt động (audit? optimize? design? compare?)

#### [MAJOR — Lưu ý] Paywall Specialist có thể overlap với ASO Producer ở store-level content

- **Góc phản biện**: Logic — Overlap
- **Vấn đề**: Paywall Specialist cover "Upgrade prompt, A/B test paywall, Win-back offers". Nhưng ranh giới giữa "in-app paywall" và "store-level subscription offer" không rõ. Apple đang blur ranh giới này — subscription offers hiển thị cả trong app lẫn trên Store. In-App Events cho subscription campaign, App Store pricing display, promotional offer codes — ai own?

- **Gợi ý**: Khi tạo SKILL.md, ghi rõ ranh giới:
  - **Paywall Specialist** own: mọi thứ TRONG APP (paywall screen, upgrade prompt, in-app offer, trial flow)
  - **ASO Specialist/Producer** own: mọi thứ TRÊN STORE (store listing, In-App Events, promotional offer hiển thị trên Store)
  - Overlap zone (subscription offer codes) assign rõ cho 1 skill

- **Status**: Lưu ý — sẽ cân nhắc chỉnh sửa khi tạo skill.

#### [MAJOR] Growth Strategist scope quá rộng cho 1 SKILL.md

- **Góc phản biện**: Feasibility (tạo skill)
- **Vấn đề**: Growth Strategist cover 9 hoạt động: user journey mapping, lifecycle stages, onboarding design, email sequences, personalization, cross-channel orchestration, activation metrics, churn prediction, segmentation framework. Nếu viết SKILL.md đủ depth → file vượt xa 500 lines. Nếu viết shallow để giữ ngắn → skill output generic.

  So sánh: Copywriter cover 1 domain (viết copy) với ~350 lines SKILL.md + 6 reference files. Social Specialist cover 1 domain (phân tích social) với ~750 lines. Growth Strategist cover 9 domains → hoặc SKILL.md >1000 lines hoặc mỗi domain chỉ 50-80 lines (quá shallow).

- **Tại sao nghiêm trọng**: Skill quá rộng → 2 kết quả xấu: viết đủ depth → quá dài, hoặc viết ngắn → shallow, output không khác generic AI.

- **Gợi ý**: 3 options:
  - **Bỏ P2** — gom onboarding vào P1 (Retention), email sequences vào P1, segmentation thành shared reference cho P0 + P1
  - **Thu hẹp P2** — chỉ giữ "User Segmentation + Cross-channel Orchestration"
  - **Biến P2 thành reference** — `references/lifecycle-framework.md` mà P0 + P1 cùng đọc, không phải skill riêng

#### [MINOR] Integration với Copywriter chưa define brief format

- **Góc phản biện**: Blind Spots
- **Vấn đề**: Proposal nói "Output cho: Copywriter (brief viết paywall copy)" nhưng brief format chưa define. Khi skill brief cho Copywriter thay vì user brief trực tiếp → cần format chuẩn.

- **Gợi ý**: Define **Inter-skill Brief Template** khi tạo skill:
  ```
  Brief từ: [Skill name]
  Task: [Viết gì]
  Target: [Ai đọc copy này]
  Context: [User đang ở đâu trong journey]
  Constraints: [Character limit, format, tone]
  Framework gợi ý: [PAS, AIDA, etc.]
  Số variants: [1 hay A/B]
  ```
  Thêm vào Copywriter SKILL.md section "Nhận brief từ skill khác".

### Pre-mortem: 3 kịch bản thất bại (scope: tạo skill)

1. **"Skill output generic recommendations"** (Xác suất: **Cao**)
   - Nguyên nhân: Tạo SKILL.md mà không có methodology cụ thể (scoring rubric, decision framework) → skill chỉ liệt kê "best practices" → output giống Google search hơn chuyên gia
   - Dấu hiệu sớm: SKILL.md draft toàn "nên làm X", "cần xem xét Y" mà không có quy trình step-by-step hay scoring system

2. **"Growth Strategist skill quá shallow"** (Xác suất: **Cao**)
   - Nguyên nhân: 9 domains trong 1 skill → mỗi domain 50-80 lines → không đủ depth
   - Dấu hiệu sớm: SKILL.md >500 lines mà vẫn thiếu depth, hoặc <300 lines mà mỗi section chỉ 5-10 dòng

3. **"Skills mới tự viết copy thay vì brief Copywriter"** (Xác suất: **Trung bình**)
   - Nguyên nhân: Không define rõ handoff point → skill mới viết luôn copy thay vì brief Copywriter → quality copy giảm
   - Dấu hiệu sớm: Paywall Specialist tự viết "headline: Nâng cấp Premium ngay" trong output thay vì brief Copywriter

### Kill Question

> **Mỗi skill hiện có mạnh vì có METHODOLOGY riêng (Social Specialist: Pareto + Variance Decomposition + 5 Whys; ASO Specialist: 14-hạng-mục scoring rubric 100 điểm; Copywriter: 5-tầng momentum + peer voice framework). 3 skills mới sẽ có methodology gì TƯƠNG ĐƯƠNG — hay chỉ là danh sách "best practices" được format thành SKILL.md?**
