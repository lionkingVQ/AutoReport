# Business — Global — Introductory Offer & Win-back Offer Strategy T5/2026

> **Report Date:** 27/04/2026 | **Period:** T5/2026 (pilot launch) + T8/2026 (win-back)
> **Nguồn dữ liệu:** Business Metrics iOS + Android (Q1/2026), GA4 paywall_shown Q1/2026, ASC/GPC subscription config, KB packages-pricing.md, US pricing test report 13/04/2026
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** per-monet-specialist + strategic-consultant
> **Yêu cầu bởi:** Monetization - DucND

---

## Tóm tắt điều hành (30 giây)

**Đề xuất:** Launch **Annual subscription + Pay Upfront 3-tháng intro -30%** (Config 5) tại **JP + TW** trong tháng 5/2026.

**Cơ sở:**
- 70% đơn hàng từ Lifetime → cần anchor rõ hơn để sub trông compelling
- Free Trial đã fail → Pay Upfront loại bỏ drop risk trong intro period
- Config 5 (Annual + 3T intro): Year 1 total < Lifetime tại VN, Year 1 > Lifetime tại JP + TW → low-risk entry
- Win-back defer đến T8/2026 (pool churned sub quá nhỏ để đo lường)

**Guardrail:** Dừng ngay nếu Lifetime volume giảm >10% PoP.

---

## Phần 1: Tại sao Annual Intro Offer (không phải Monthly, không phải Free Trial)

### 1.1 Tại sao không Free Trial

Free Trial đã được test và cho kết quả kém. Lý do structural:

- **Language learning cần thói quen (habit formation).** Free Trial = user không bỏ tiền → không có "skin in the game" → tỷ lệ engage thấp → cancel sau trial
- **Mazii không có onboarding campaign đủ mạnh** để convert trial user trong 7-14 ngày
- **Benchmark ngành:** EdTech free trial convert rate thường 15-25%, nhưng language learning thấp hơn vì không có deadline ngoại cảnh trong trial period
- **Quyết định:** Bỏ Free Trial. Chỉ xem xét Pay As You Go hoặc Pay Upfront.

### 1.2 Tại sao không Monthly Intro Offer

Kết hợp "Monthly subscription + intro" có thể cho entry barrier thấp nhất, nhưng:

| Vấn đề | Lý do |
|--------|-------|
| ARPPU thấp bền vững | Sau intro, auto-renew chỉ ₫69K/tháng (VN) → LTV thấp hơn nhiều so với Annual |
| Không có natural upgrade path | Monthly sub không tự chuyển sang Annual sau intro |
| Dilute subscription quality | Monthly sub dễ cancel bất kỳ tháng nào → churn cao |
| Signal sai cho user | "Monthly" positioning reinforces "thử xem" mindset thay vì commit |

Monthly intro có thể xem xét nếu Annual intro không đủ CR — ghi nhận là fallback option.

### 1.3 Tại sao Annual Intro Offer

Annual subscription là **natural choice** tại US market (58% đơn, 78% revenue trong test Q1/2026). Áp dụng sang JP + TW với lý do:

1. **ARPPU bền vững:** ¥3,900/năm (JP), TW$800/năm (TW) — renewal ARPPU cao hơn Monthly nhiều lần
2. **Commit signal:** User chọn Annual = cam kết học ≥1 năm → JLPT cycle align
3. **LTV trajectory:** Sau 2 năm, Annual cumulative > Lifetime tại JP + TW (xem Phần 2)
4. **Store native support:** ASC + GPC đều support intro period ngắn (1M, 3M) cho Annual subscription

### 1.4 Tại sao Pay Upfront (không phải Pay As You Go)

| Tiêu chí | Pay As You Go | Pay Upfront |
|---------|--------------|-------------|
| Cơ chế | Billed TỪNG THÁNG theo giá intro | Trả MỘT LẦN cho toàn bộ intro period |
| Barrier entry | Thấp hơn (₫48,300 tháng đầu) | Cao hơn (₫144,900 cho 3 tháng) |
| Drop risk trong intro | Cao — cancel bất kỳ tháng | Không có — đã trả, không hoàn |
| Revenue guaranteed | Chỉ tháng 1 | Toàn 3 tháng |
| User engagement | Thấp hơn | Cao hơn (đã bỏ tiền nhiều hơn) |
| Align Free Trial failure reason | Không | Có — skin in the game |

**Kết luận:** Pay Upfront loại bỏ vấn đề chính của Free Trial (không engage). User đã bỏ ₫144,900 → có động lực dùng để "lấy lại giá trị".

### 1.5 Tại sao -30% (không phải -20% hay -40%)

| Discount | Intro 3T VN | Logic | Verdict |
|----------|------------|-------|---------|
| -20% | ₫165,600 | Entry quá cao so với Lifetime ₫699K. Khoảng cách không đủ hấp dẫn | ❌ |
| **-30%** | **₫144,900** | Year 1 total ₫563,900 < Lifetime ₫699K → compelling. JP Year 1 vượt Lifetime nhẹ (+1.3%) | ✅ |
| -40% | ₫124,200 | ARPPU dilution quá cao nếu user cancel trước Day 91 (-79% VN, -72% JP). Risk train user chờ deal | ❌ |

**Lộ trình điều chỉnh:**
- Sau 4 tuần nếu sub uptake thấp (<15% tăng so với baseline sub orders) → thử -40%
- Nếu Lifetime volume giảm >10% → KHÔNG giảm discount, phân tích cannibalization segment

---

## Phần 2: Offer Design Per Market — Giá Thực Tế

### 2.1 Cấu hình đề xuất: Config 5

**Cơ chế:**
- Subscription: **Annual**
- Intro type: **Pay Upfront** (trả 1 lần cho 3 tháng)
- Intro discount: **-30% so với 3× Monthly full price**
- Sau ngày 91: auto-renew **Annual full price** mỗi năm
- User KHÔNG thể cancel trong 3 tháng đầu (đã trả)
- Từ tháng 4 trở đi: có thể cancel bất kỳ lúc nào trước ngày gia hạn

**Công thức:**
```
Intro_3T_price = Monthly_full_price × 3 × (1 - 30%) = Monthly × 2.1
Year_1_total = Intro_3T_price + Annual_full_price
```

### 2.2 Bảng giá thực tế per market

| Market | Lifetime | Monthly full | **Intro 3T (-30%)** | Annual full | Year 1 total | LTV so sánh |
|--------|---------|-------------|-------------------|------------|-------------|-------------|
| **JP** | ¥5,300 | ¥700/tháng | **¥1,470** upfront | ¥3,900/năm | **¥5,370** | Year 1 > Lifetime ✅ (biên +¥70) |
| **TW** | TW$1,200 | TW$150/tháng | **TW$315** upfront | TW$800/năm | **TW$1,115** | Year 1 < LT; Year 2: TW$1,915 > LT ✅ |
| VN | ₫699,000 | ₫69,000/tháng | **₫144,900** upfront | ₫419,000/năm | **₫563,900** | Year 1 < LT; Year 2: ₫982,900 > LT ✅ |

*JP intro 3M: ¥700 × 3 × 0.7 = ¥1,470*
*TW intro 3M: TW$150 × 3 × 0.7 = TW$315*
*VN intro 3M: ₫69,000 × 3 × 0.7 = ₫144,900*

> **⚠️ Lưu ý JP:** Year 1 total (¥5,370) chỉ vượt Lifetime (¥5,300) ¥70 — biên rất mỏng. Nếu JP Annual price thay đổi, cần tính lại ngay.

### 2.3 LTV equalization timeline

| Market | Khi Year_N cumulative sub > Lifetime |
|--------|-------------------------------------|
| JP | **Ngay Year 1** (¥1,470+¥3,900 = ¥5,370 > ¥5,300) — biên ¥70 |
| TW | **Year 2** (TW$315+TW$800+TW$800 = TW$1,915 > TW$1,200) |
| VN | **Year 2** (₫144,900+₫419,000+₫419,000 = ₫982,900 > ₫699,000) |

**Insight JP:** Year 1 total vượt Lifetime nhưng chỉ ¥70 — không có buffer. JP vẫn là market ưu tiên vì Annual full price (¥3,900) cao, nhưng cần theo dõi chặt nếu giá điều chỉnh.

### 2.4 Bốn kịch bản revenue (VN, Config 5 — 4 user type độc lập, không liên tiếp)

| Kịch bản | Người dùng | Revenue Year 1 | Revenue Year 2 (cộng dồn) | vs Lifetime |
|----------|-----------|---------------|--------------------------|------------|
| **A — Baseline** | Mua Lifetime như hiện tại, không đổi | ₫699,000 | ₫699,000 | — |
| **B — Worst case** | Mua Config 5, cancel trước Day 91 | ₫144,900 (chỉ intro) | ₫144,900 | -₫554,100 |
| **C — Target** | Mua Config 5, renew annual Year 2 | ₫563,900 | ₫982,900 | +₫283,900 |
| **D — Incremental** | Không mua gì nếu không có intro → now mua Config 5 | ₫563,900 | ₫982,900+ | +₫563,900 thuần |

*Kịch bản B thực tế: user đã trả ₫144,900 upfront, KHÔNG thể cancel trong 3T → "worst case" thực ra là cancel SAU intro period (không renew annual). Revenue vẫn là ₫563,900 (₫144,900 + ₫419,000 annual đầu).*

**Clarification kịch bản B (corrected):**
- Ngày 1: user trả ₫144,900 upfront cho 3 tháng → LOCKED, không hoàn
- Ngày 91: auto-renew ₫419,000 annual — user CÓ THỂ cancel TRƯỚC ngày 91
- Nếu cancel trước Day 91: revenue = ₫144,900 (chỉ intro paid)
- Nếu không cancel, bị charge ₫419,000: revenue Year 1 = ₫563,900

| Kịch bản B (chi tiết) | Revenue | Ghi chú |
|----------------------|---------|---------|
| Cancel trước Day 91 (trước annual billing) | ₫144,900 | Tệ nhất — chỉ intro |
| Không cancel, bị charge annual, rồi cancel trước Year 2 | ₫563,900 | Moderate — 1 annual cycle |
| Renew Year 2 | ₫982,900 | Target |

### 2.5 ARPPU risk framework

Ngưỡng chấp nhận: ARPPU giảm tối đa **-25%** so với baseline (Year 1).

| ARPPU giảm | Số đơn sub phải tăng tối thiểu (để neutral revenue) |
|-----------|---------------------------------------------------|
| -10% | +11% |
| -20% | +25% |
| -25% | +33% |
| -30% | +43% |

**Áp dụng Config 5 (JP, Year 1):**
- ARPPU Year 1 nếu renew annual = ¥5,370 → tăng +1.3% vs Lifetime ¥5,300 → ARPPU dương nhưng biên rất mỏng
- ARPPU nếu cancel trước annual billing = ¥1,470 → giảm **72.3%** vs Lifetime → cần sub orders tăng **+261%** để neutral
- **Key guard:** cancel rate trước Day 91 là rủi ro lớn nhất với giá hiện tại. Nếu >30% cancel → tạm dừng, analyze (không đợi đến 50%)

---

## Phần 3: Paywall Layout Đề xuất

### 3.1 Vấn đề với paywall hiện tại

Paywall hiện tại (từ ảnh):
- **Left button (highlight):** "Ưu đãi trọn đời 290K" (giá demo) + badge "Chỉ còn hôm nay"
- **Right button (muted):** "Hàng tháng 129K/tháng"
- Psychology: Monthly trông đắt theo thời gian → anchor đẩy user về Lifetime

Khi thêm Annual + Intro Offer:
- Cần thêm Annual option hoặc thay Monthly bằng Annual
- Giữ Lifetime làm anchor (left, highlight)

### 3.2 Paywall layout đề xuất (text wireframe)

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│  [HIGHLIGHTED / PRIMARY]    [SECONDARY]             │
│                                                     │
│  ┌───────────────────┐   ┌────────────────────┐    │
│  │  Trọn đời         │   │  3 tháng đầu       │    │
│  │                   │   │  ~~₫207,000~~      │    │
│  │  ₫699,000         │   │  ₫144,900          │    │
│  │                   │   │  ───────────────── │    │
│  │  Mua 1 lần        │   │  Rồi ₫419,000/năm  │    │
│  │  dùng mãi         │   │  Hủy trước ngày 91 │    │
│  └───────────────────┘   └────────────────────┘    │
│                                                     │
│  Micro-copy dưới Annual:                            │
│  "3 tháng thử nghiệm · Sau đó ₫419,000/năm         │
│   Hủy bất cứ lúc nào trước ngày 91"                │
│                                                     │
└─────────────────────────────────────────────────────┘
```

*Giá trên là VN. JP: ¥1,470 upfront / ¥3,900 per year. TW: TW$315 upfront / TW$800 per year.*

### 3.3 Nguyên tắc layout

| Element | Quyết định | Lý do |
|---------|-----------|-------|
| Lifetime = Left, highlighted | Giữ nguyên | Anchor — vẫn là primary; giữ Lifetime volume |
| Annual intro = Right, secondary | Mới thêm | Alternative cho user ngại commit Lifetime |
| Monthly = Bỏ khỏi paywall | Remove | Thay bằng Annual intro — Monthly không strategic |
| Strikethrough price trên intro | Hiện | ~~₫207,000~~ → ₫144,900 = -30% rõ ràng |
| Micro-copy renewal | Bắt buộc | Transparency tránh surprise billing |
| "Hủy trước ngày 91" | Bắt buộc | Giảm anxiety → tăng CR |

### 3.4 Upg_Scr (màn nâng cấp — upgrade screen)

**KHÔNG thêm intro offer vào Upg_Scr.** Giữ nguyên Vĩnh viễn chủ đạo.

Lý do:
- Upg_Scr fire khi user trigger feature lock (ý định cao, sẵn sàng mua)
- Intro offer designed cho user chưa chắc chắn (paywall general)
- Mixing messaging sẽ giảm Upg_Scr CR (user sẽ so sánh, hesitate)

### 3.5 External channels (push, banner, popup)

Giữ messaging **Vĩnh viễn** cho tất cả push/banner/popup campaigns trong T5.

Lý do: Intro offer là store-native feature. External channels không cần mention — paywall sẽ tự show khi user đến đúng moment.

---

## Phần 4: Funnel Estimate

### 4.1 Data có sẵn Q1/2026

| Metric | Giá trị | Nguồn |
|--------|---------|-------|
| paywall_shown Q1/2026 | 259,362 (all markets) | GA4 |
| paywall_shown/tháng (avg) | ~86,454 | Tính: 259,362 ÷ 3 |
| paywall_cta_tap rate | 7.23% | GA4 Q1/2026 |
| paywall_cta_tap/tháng (est) | ~6,251 | 86,454 × 7.23% |

### 4.2 Tracking gap hiện tại

| Event cần | Status | Impact |
|-----------|--------|--------|
| `paywall_cta_tap` | Có (7.23%) | ✅ |
| `purchase_complete` | **Thiếu** | Không tính CR trực tiếp |
| `trial_start` / `subscription_start` | **Thiếu** | Không track intro uptake |
| `paywall_dismissed` | **Thiếu** | Không biết drop rate |

**Proxy:** CR = Số đơn sub (BM daily) / paywall_shown (GA4) per market per platform.

### 4.3 Funnel estimate với intro offer

```
86,454 paywall_shown/tháng (avg Q1/2026)
    ↓ ×7.23% cta_tap
6,251 tap/tháng (est)
    ↓ ×[Current purchase CR — cần pull từ BM]
X purchases hiện tại/tháng
    ↓ ×[Expected uplift +20-40% với intro offer]
X×1.2 to X×1.4 purchases/tháng với intro offer
```

*Uplift benchmark Pay Upfront intro offer EdTech: +20-40% so với no-offer baseline. Source: industry benchmark — chưa có data internal.*

**Cần verify:** Pull Số đơn sub per market (JP, TW) từ BM daily Q1/2026 để điền vào funnel trước khi launch.

### 4.4 Thị trường scope và lý do chọn JP + TW

| Market | Transfer % revenue | IAP store pool | Ưu tiên |
|--------|-------------------|---------------|---------|
| JP | Rất thấp (~5%) | Lớn nhất | ✅ T5/2026 |
| TW | Thấp (~10%) | Trung bình | ✅ T5/2026 |
| VN | Cao (~60%) | Nhỏ (40% còn lại) | T6-T7/2026 (nếu JP/TW tốt) |
| ID | Cao | Rất nhỏ | Defer |
| US | Thấp | Nhỏ (GTM stage) | Defer — đang test sub pricing riêng |

---

## Phần 5: Win-back Offer — Defer & Infrastructure Plan

### 5.1 Tại sao defer T5/2026

**Vấn đề:** Pool churned subscribers quá nhỏ để đo lường.

US case study (T5/2026):
- Monthly subscribers từ Test 1 (24/3-30/3) = ~5 đơn
- Expire ~23/4-30/4
- Pool win-back = <5 users → không đủ statistical significance
- Chi phí setup win-back infrastructure ÷ 5 users = không efficient

**Rule of thumb:** Win-back test cần tối thiểu 200-300 churned subscribers per market để có đủ power.

### 5.2 Khi nào nên làm win-back

| Milestone | Điều kiện |
|-----------|----------|
| T8/2026 (target) | Intro offer T5 đã tích lũy 3 tháng sub cohort tại JP + TW |
| Điều kiện min | ≥200 churned subscribers per market (cancel sau intro period) |
| Platform ready | ASC Promotional Offer + GPC Subscription Offer đã configure |

### 5.3 Infrastructure setup trong T5 (chuẩn bị cho T8)

**ASC — Promotional Offers:**
1. App Store Connect → Your App → Subscriptions → [Annual subscription] → Promotional Offers
2. Create offer: Code (internal name), Reference Name, Discount %, Duration
3. Configure: không assign offer code → chỉ để eligible, distribute bằng code khi ready
4. No review required (unlike intro offers)

**GPC — Subscription Offers:**
1. Google Play Console → Monetize → Subscriptions → [Annual subscription]
2. Add offer → type: "Subscription offer" (for existing/lapsed subscribers)
3. Set eligibility: "Lapsed subscribers" (user đã cancel, chưa resubscribe X ngày)
4. Set discount type + duration
5. Pending approval ~1-3 ngày

**Timeline setup:**
- T5/2026 (tuần 3-4): Configure promotional offer slots trong ASC + GPC. Không activate, chỉ setup.
- T7/2026: Check pool size JP + TW churned subs
- T8/2026: Activate nếu pool ≥200

### 5.4 Win-back measurement (không cần custom event)

Store native dashboard — không cần Firebase:
- **ASC:** App Store Connect → Analytics → Subscriptions → "Resubscriptions" tab
- **GPC:** Play Console → Monetize → Subscriptions → "Subscriber wins" report

**Win-back CR formula:**
```
Win-back CR = Resubscriptions within 30 days of offer / Total eligible expired subscribers
```
Lấy cả 2 số từ store dashboard — không cần custom event.

---

## Phần 6: ASC/GPC Setup Steps (Kỹ thuật)

### 6.1 Kiểm tra pre-condition

Trước khi config intro offer, verify:

- [ ] Annual subscription product đã **Active** trên ASC + GPC cho JP + TW
- [ ] Annual price đã set đúng per market (JP: ¥3,900/năm, TW: TW$800/năm)
- [ ] App binary hỗ trợ StoreKit 2 (iOS 15+) và Google Play Billing Library v4+ (Adr)
- [ ] Dev team confirm: subscription UI trên app sẽ hiển thị Annual option + intro price đúng

### 6.2 App Store Connect — Introductory Offer Setup

**Path:** ASC → [App] → Subscriptions → [Annual subscription group] → [Annual product] → Introductory Offer

1. **Eligibility:** "New subscribers" (users chưa từng subscribe gói này hoặc gói trong cùng group)
2. **Type:** `Pay Upfront`
3. **Duration:** `3 months`
4. **Price:** Nhập giá intro trực tiếp
   - JP: ¥1,470
   - TW: TW$315
5. **Submit for review:** Apple review intro offers — allow 24-48h
6. **Xác nhận:** Sau khi approve, test trên sandbox environment trước khi go-live

**Lưu ý ASC:**
- Intro offer áp dụng cho **new subscribers only** (tự động, không cần code)
- User đã từng subscribe (kể cả cancel) KHÔNG nhận được intro offer
- Annual subscription có thể set intro period ngắn hơn subscription length (3T intro cho annual sub = fully supported)

### 6.3 Google Play Console — Introductory Pricing Setup

**Path:** Play Console → Monetize → Subscriptions → [Annual subscription] → Add offer → Introductory offer

1. **Offer type:** `Introductory pricing` (không phải Free trial)
2. **Eligibility:** "New subscribers"
3. **Phases:**
   - Phase 1 (intro): Duration = 3 months, Billing period = `upfront` (charge toàn bộ 3 tháng một lần)
   - Phase 2 (regular): Annual price hiện tại
4. **Price per market:**
   - JP: ¥1,470 upfront for 3 months
   - TW: TW$315 upfront for 3 months
5. **Status:** Activate ngay sau khi save (không cần review nếu không đổi app binary)

**Lưu ý GPC:**
- GPC gọi là "Introductory pricing" (không gọi là "Pay Upfront")
- Billing period "upfront" = charge 1 lần cho toàn bộ phase duration
- Introductory phase không thể cancel để refund (tương tự ASC Pay Upfront)

### 6.4 Paywall UI — Dev Brief

Cần dev update paywall UI (target: 5/5/2026 theo kế hoạch):

```
BRIEF CHO DEV:
- Bỏ Monthly option khỏi paywall
- Thêm Annual option với intro price hiển thị đúng:
  - iOS: StoreKit fetchCurrentEntitlement → hiển thị intro price nếu user eligible
  - Android: Google Play Billing → queryProductDetailsAsync → check offerDetails
- Hiển thị: "[intro price upfront] cho 3 tháng đầu, sau đó [annual price]/năm"
- Strikethrough: original 3M price (Monthly × 3)
- Micro-copy bắt buộc: "Hủy bất cứ lúc nào trước ngày 91" hoặc tương đương
- KHÔNG hiển thị intro offer trên Upg_Scr — giữ nguyên Vĩnh viễn
```

---

## Phần 7: The Evil — Phản Biện

### 7.1 "Config 5 sẽ cannibalize Lifetime — toàn bộ người mua Lifetime sẽ switch sang intro rẻ hơn"

**Phản biện:**
- Annual intro Year 1 (JP: ¥5,370) cao hơn Lifetime (JP: ¥5,300) nhưng biên chỉ ¥70 — user chọn Annual intro không "rẻ hơn" Lifetime theo Year 1
- VN Year 1 (₫563,900) thấp hơn Lifetime (₫699,000) → risk có, nhưng user VN cần thấy value trước khi commit annual
- Lifetime + Annual intro cùng hiển thị trên paywall → user tự chọn. User muốn "1 lần dùng mãi" vẫn chọn Lifetime
- **Guard:** Monitor Lifetime volume hàng tuần. Nếu giảm >10% PoP → dừng phân tích kịch bản

**Acceptance:** Partial. Cannibalization risk là thực tại VN. Đây là lý do defer VN pilot sang T6-T7 (sau khi JP/TW cho kết quả rõ hơn).

### 7.2 "Pay Upfront 3 tháng rồi tự động charge annual ₫419K — user sẽ bị surprise charge"

**Phản biện:**
- ASC và GPC đều gửi reminder email 3-7 ngày trước renewal
- Paywall micro-copy bắt buộc: "Hủy bất cứ lúc nào trước ngày 91"
- User tự chọn Pay Upfront → legally acknowledged renewal terms

**Action:** Cần per-iam-specialist bổ sung **push notification D-7 trước ngày 91** nhắc nhở user về upcoming annual charge (xem Phần 8).

**Acceptance:** Valid risk. Mitigate bằng communication proactive. Không block launch.

### 7.3 "Chưa có renewal data nội bộ — toàn bộ LTV projection là speculation"

**Phản biện:**
- Annual subscription US mới từ T3/2026 → first renewal T3/2027. Đúng là không có renewal data nội bộ.
- Benchmark EdTech annual sub renewal: 40-70% (industry).
- Config 5 design deliberately: JP Year 1 > Lifetime ngay → không phụ thuộc renewal để recover ARPPU
- TW và VN: Year 1 < Lifetime → **cần** renewal để long-term positive. Risk thực.

**Action:** Setup renewal tracking từ ngày launch. Đặt checkpoint T8/2026: nếu JP renewal rate <30% → re-evaluate config cho TW + VN.

**Acceptance:** Valid. Projection có uncertainty. Đây là lý do gọi là "test" — không rollout toàn bộ market ngay.

### 7.4 "Sample size JP + TW nhỏ — test sẽ không có statistical significance"

**Phản biện:**
- JP: ~86K paywall_shown/tháng × JP share (est ~30%) ≈ 26K/tháng JP paywall reach
- TW: tương tự ~15K/tháng
- Số đơn sub JP hiện tại: cần pull BM để confirm, nhưng nếu ~50-100 đơn/tháng → 4-8 tuần đủ detect 20% uplift với 80% power
- **Ngưỡng thực tế:** Không cần statistical significance cho pilot — cần directional signal để quyết định scale

**Action:** Chạy minimum 4 tuần trước đọc kết quả. Không stop sớm dù thấy early signal tốt.

### 7.5 "Annual sub không có trên paywall hiện tại — dev phải làm thêm, có thể delay"

**Phản biện:** Đây là blocker thực. Nếu dev không kịp implement Annual option trên paywall trước 5/5 → intro offer không có surface để display.

**Action (critical path):**
- Confirm với dev team: Annual paywall option có trong sprint 5/5 không?
- Nếu không: delay launch đến khi paywall UI ready, KHÔNG launch intro offer mà không có Annual option trên paywall

---

## Phần 8: Brief → per-iam-specialist

### 8.1 Context

Introductory offer tạo một cohort user mới: **Annual sub đang trong intro period (3 tháng Pay Upfront)**. Cohort này có risk cao ở 2 điểm:
- **D14:** User chưa thấy value JLPT → bỏ app, nhưng vẫn bị charge ngày 91
- **D85:** Gần ngày 91 → nếu không remind → surprise charge → chargeback, bad review

### 8.2 Brief IAM — Onboarding Nudge Intro Cohort

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BRIEF TỪ: per-monet-specialist
Campaign: Intro Offer Onboarding Nudge — JP + TW
Đối tượng: User đã activate Annual intro offer (mới mua trong T5/2026)
Segment: Annual_Intro_Cohort (user_property: subscription_type = annual_intro)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Trigger D+7 (7 ngày sau mua):
- Channel: Push notification
- Goal: Onboarding — đảm bảo user đã setup xong và dùng được tính năng Premium
- Message direction: "Hướng dẫn bắt đầu" — feature discovery (JLPT drills, Sổ tay, OCR)
- Tone: Helpful, educational (không upsell)
- Frequency: 1 push
- Guardrail: Nếu user đã active (session > 3 ngày/tuần) → skip push này

Trigger D+14 (14 ngày sau mua):
- Channel: Push notification
- Goal: Engagement check — user đã thấy value chưa?
- Message direction: Remind 1 tính năng Premium quan trọng nhất user CHƯA dùng
- Tone: Educational
- Personalization: Dựa trên feature_used_list (nếu có)
- Frequency: 1 push

Trigger D+84 (7 ngày trước ngày 91 — upcoming annual charge):
- Channel: Push notification + In-app banner
- Goal: Transparency — nhắc user về upcoming annual renewal charge
- Message direction: "Gói của bạn sẽ tự động gia hạn 1 năm vào ngày [DATE] — [Annual price]. Để tiếp tục, không cần làm gì."
- Tone: Neutral, informational (KHÔNG urgency, KHÔNG scare)
- Bắt buộc include: Hướng dẫn cancel nếu muốn (link store subscription management)
- Frequency: 1 push + 1 banner (2 ngày liên tiếp)

Guardrail chung:
- D+7 push chỉ fire nếu user đã mở app ít nhất 1 lần sau khi mua
- D+84 push bắt buộc fire cho toàn bộ cohort (transparency obligation)
- Không upsell trong tất cả messages — chỉ onboarding + transparency
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Phần 9: Brief → Copywriter — Paywall Copy Annual Intro

### 9.1 Context

Paywall mới (5/5/2026) sẽ có 2 buttons: Lifetime (left, highlight) + Annual intro (right, secondary). Cần copy cho Annual intro button và micro-copy bên dưới per market.

### 9.2 Brief Copywriter

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BRIEF TỪ: per-monet-specialist
Task: Paywall copy — Annual Intro offer button
Markets: JP + TW (launch T5), VN (dự phòng)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

THÔNG TIN OFFER:
- Offer: Pay Upfront 3 tháng, -30% so với giá thường
- JP: ¥1,470 cho 3 tháng đầu → ¥3,900/năm sau ngày 91
- TW: TW$315 cho 3 tháng đầu → TW$800/năm sau ngày 91
- VN: ₫144,900 cho 3 tháng đầu → ₫419,000/năm sau ngày 91

BUTTON ELEMENT CẦN COPY (cho mỗi market):
1. Button label (ngắn gọn, max 20 ký tự / ngôn ngữ):
   - Tên option: ví dụ "3 tháng + 1 năm" hoặc "Gói thử nghiệm"
   
2. Intro price display:
   - Giá intro upfront (nổi bật)
   - Strikethrough giá gốc 3 tháng (Monthly × 3): JP ¥2,100 / TW TW$450 / VN ₫207,000
   - Tag discount: "-30%"

3. Renewal line (dưới button, nhỏ hơn, max 40 ký tự):
   - Sau intro: giá annual + "Hủy trước ngày 91"
   
4. Trust badge (optional, max 20 ký tự):
   - Ví dụ: "Không rủi ro" / "Có thể hủy"

FRAMEWORK tâm lý áp dụng:
- Anchoring: Lifetime bên trái là anchor → Annual intro trông "affordable" + "smart choice"
- Loss aversion nhẹ: Strikethrough cho thấy đang tiết kiệm
- Risk reduction: "Hủy trước ngày 91" giảm anxiety commitment
- KHÔNG dùng urgency (countdown, limited) — offer không time-limited

TONE:
- JP: Formal, trust-focused (じっくり学ぶ / しっかり試せる)
- TW: Modern, value-focused (繁體中文)
- VN: Friendly, clear

OUTPUT yêu cầu:
- 1 variant per market (JP, TW, VN) cho tất cả 4 elements trên
- Mỗi element ghi rõ character count
- Ghi lý do chọn từ ngữ (1 dòng)

KHÔNG viết cho:
- Lifetime button (đang dùng copy hiện tại)
- Upg_Scr (giữ nguyên)
- Push/banner/popup channels
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Phần 10: Timeline & Action Plan

### 10.1 Timeline T5/2026

> **Quyết định 28/04/2026:** Tách thành 2 phase để đảm bảo measurement sạch. Phase 1 (routing change) phải ổn định trước khi Phase 2 (intro offer) launch — tránh confounding giữa channel shift và demand signal.

**Phase 0 — Chuẩn bị (trước 5/5)**

| Milestone | Date | Action | Owner |
|-----------|------|--------|-------|
| D-7 | ~28/4 | Confirm dev sprint: (1) Routing paywall → IAP ready 5/5; (2) Annual paywall option + intro offer ready 19/5 | Product |
| D-7 | ~28/4 | Brief copywriter (Phần 9) → copy JP + TW | Monetization → Copywriter |
| D-5 | ~30/4 | Configure Annual Intro -40% trong ASC (JP + TW) + GPC (JP + TW) — submit review ngay để approve trước 19/5 | Monetization + Dev |
| D-5 | ~30/4 | Submit ASC intro offer for review (allow 48h — nhưng cần approve trước 17/5) | Monetization |
| D-3 | ~2/5 | QA: verify routing paywall → IAP trên sandbox (iOS + Android JP + TW) | Product |
| D-3 | ~2/5 | QA: verify intro price trên sandbox (iOS + Android JP + TW) | Product |
| D-3 | ~2/5 | Setup win-back infrastructure ASC + GPC (Promotional Offer slots) | Monetization |

**Phase 1 — Routing Change only (5/5–18/5)**

| Milestone | Date | Action | Owner |
|-----------|------|--------|-------|
| P1-D0 | 5/5 | **Launch:** Paywall → IAP routing active. Intro offer CHƯA active. | Product |
| P1-D3 | ~8/5 | Sanity check: Transfer JP giảm? IAP tăng tương đương? Total Revenue ổn định? | Monetization |
| P1-D7 | ~12/5 | Routing W1 readout: Total Revenue PoP <-3%? Nếu có → dừng lại, diagnose trước khi tiếp tục | Monetization |
| P1-D14 | ~18/5 | Routing W2 readout + quyết định go/no-go Phase 2 | Monetization |

**Điều kiện go Phase 2:** Total Revenue (IAP + Transfer) JP PoP so với Q1 baseline trong khoảng ±3%. Nếu ngoài ngưỡng → hold, investigate.

**Phase 2 — Intro Offer active (từ 19/5)**

| Milestone | Date | Action | Owner |
|-----------|------|--------|-------|
| P2-D0 | ~19/5 | **Launch:** Annual Intro offer -40% active trên paywall JP + TW | Product |
| P2-D3 | ~22/5 | Sanity check: Lifetime volume bình thường? Intro offer hiển thị đúng trên store? | Monetization |
| P2-D7 | ~26/5 | Intro W1 check: Annual Sub New Orders > 0? Lifetime PoP vs Routing W2? | Monetization |
| P2-D14 | ~2/6 | Intro W2 check: ARPPU trend; Sub orders uptake | Monetization |
| P2-D28 | ~16/6 | **First formal readout** (4 tuần intro offer) | Monetization |
| T7/2026 | — | Quyết định: Scale (add VN), adjust discount, hoặc switch Pay As You Go | — |
| T7/2026 | — | Check pool size JP + TW churned subs | Monetization |
| T8/2026 | — | Win-back offer launch JP + TW (nếu pool ≥200) | Monetization |

### 10.2 Guardrails (auto-stop conditions)

**Phase 1 — Routing Change:**

| Condition | Threshold | Action |
|-----------|-----------|--------|
| Total Revenue (IAP + Transfer) JP | PoP >-3% vs Q1 baseline | Nếu vượt → hold Phase 2, investigate routing issue |
| Transfer giảm mạnh | Expected — không phải vi phạm | Transfer → ~0 là kết quả đúng của routing change |

**Phase 2 — Intro Offer:**

| Condition | Threshold | Action |
|-----------|-----------|--------|
| Lifetime volume JP/TW giảm | >10% PoP vs Routing W2 | Pause intro offer, analyze cannibalization |
| IAP revenue tổng giảm | >5% PoP vs Routing W2 | Escalate, review |
| Annual Sub New Orders sau W2 | = 0 | Intro offer không hiển thị đúng — check store config |
| Support tickets về "surprise charge" | >5 tickets/tuần | Add micro-copy urgently, alert D+84 push |
| Sub orders tăng | <5% sau 4 tuần | Review discount level (thử -50%) |
| Cancel rate trước Day 91 | >50% của intro cohort | Pause, analyze onboarding issue |

### 10.3 Measurement checklist

**Phase 1 — weekly từ BM daily:**
- [ ] Total Revenue (IAP + Transfer) JP — PoP vs Q1 baseline: trong ±3%?
- [ ] Transfer JP — giảm về ~0 như expected?
- [ ] IAP JP — tăng tương đương phần Transfer đã shift?

**Phase 2 — weekly từ BM daily (team điền vào Excel tracker):**
- [ ] Annual Sub New Orders JP + TW — primary metric của intro offer
- [ ] Lifetime JP orders — PoP % vs Routing W2
- [ ] Lifetime TW orders — PoP % vs Routing W2
- [ ] ARPPU JP + TW
- [ ] Total Revenue (IAP + Transfer) JP + TW

**Tháng 2-3 (từ store dashboards):**
- [ ] Cancel rate trước Day 91 (ASC: Subscriptions → Churn; GPC: Subscriber cancellations)
- [ ] Annual renewal rate (T8/2026+)
- [ ] Win-back pool size (T7/2026)

---

## Phụ lục: So Sánh Config Đầy Đủ

*Tham khảo khi cần adjust offer design.*

| Config | Subscription | Intro type | Intro period | Discount | User trả upfront (VN) | Sau intro | Year 1 total (VN) |
|--------|-------------|-----------|-------------|---------|-----------------|----------|------------------|
| 1 | Monthly | Pay Upfront | 1 tháng | -30% | ₫48,300 | ₫69K/tháng | ₫875,300 |
| 2 | Monthly | Pay Upfront | 3 tháng | -30% | ₫144,900 | ₫69K/tháng | ₫972,900 |
| 3 | Monthly | Pay Upfront | 6 tháng | -30% | ₫289,800 | ₫69K/tháng | ₫913,800 |
| 4 | Annual | Pay Upfront | 1 năm (full) | -30% | ₫293,300 | ₫419K/năm | ₫293,300 (Year 1) |
| **5 ⭐** | **Annual** | **Pay Upfront** | **3 tháng** | **-30%** | **₫144,900** | **₫419K/năm** | **₫563,900** |
| 6 | Annual | Pay Upfront | 1 tháng | -30% | ₫48,300 | ₫419K/năm | ₫467,300 |

**Config 5 tối ưu vì:** Entry thấp (₫144,900) + Sau 3T committed → annual billing ₫419K → ARPPU bền vững. Config 6 ngắn hơn nhưng 1 tháng chưa đủ để user thấy value JLPT → cancel rate cao hơn. Config 4 entry cao hơn (₫293K) không cần thiết.

---

*Report này là nền tảng cho launch introductory offer T5/2026. Sau khi có data D+28, sẽ cập nhật analysis và quyết định T6 scaling.*
