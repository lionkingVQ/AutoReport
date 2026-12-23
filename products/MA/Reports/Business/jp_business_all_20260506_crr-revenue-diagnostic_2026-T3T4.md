# Báo cáo CRR — Mazii JP Revenue Diagnostic (MZ003)

> **Report Date:** 06/05/2026 (v2 — bổ sung GA4 funnel + currency breakdown)  
> **Period:** T3+T4/2026 (01/03–30/04) so sánh YoY T3+T4/2025, PoP T1+T2/2026  
> **Nguồn dữ liệu:** Business Metrics daily (iOS + Android + Web), Paid Ads Cleaned, GA4 Funnel (Màn Nâng cấp → Nâng cấp), Chuyển khoản orders by currency  
> **Phân tích bởi:** CRR Flow Optimizer  
> **Yêu cầu bởi:** Performance - Monet  
> **Scope:** Revenue trừ Admob (Admob chưa tác động được, tách riêng monitor)  
> **Methodology:** Daily avg cho PoP (59d vs 61d). Anomaly-adjusted baseline cho YoY (JP iOS 2025-03-04 trừ institutional dump ~10.177 User Organic, ~10.132 NU).

---

## 1. Required Inputs for Precision

| # | Dữ liệu | Trạng thái | Ảnh hưởng kết luận |
|---|---------|-----------|-------------------|
| 1 | BM JP T3+T4/2025 + T3+T4/2026 (iOS, Android, Web) | ✅ Đầy đủ | — |
| 2 | Paid Ads cleaned JP | ✅ Đầy đủ | — |
| 3 | Changes During Period Log | ✅ | Paywall T10/25, UI updates T8/25–T3/26, pricing JPY +10% Vĩnh viễn T6/25, VND +50% & IDR +60% T1/26 |
| 4 | GA4 Funnel (Màn Nâng cấp → Nâng cấp), Country=JP | ✅ Mới | 6 Mar–30 Apr, YoY comparison |
| 5 | Chuyển khoản orders by currency (JPY/VND/IDR) | ✅ Mới | T3+T4 YoY |
| 6 | **Segment NU vs Returning funnel** | ❌ Chưa có | Không tính được Weighted CR |
| 7 | **Segment Paid vs Organic funnel** | ❌ Chưa có | Không phân bổ chính xác Mix Shift vs Product issue |
| 8 | **GA4 Funnel tách iOS vs Android** | ❌ Chưa có | Không biết platform nào drop nhiều hơn trong funnel |
| 9 | **GA4 Funnel tách T3 vs T4** | ❌ Chưa có | Không confirm nguyên nhân T4 hồi phục |
| 10 | Admob eCPM data | ⏸ Ngoài scope | Monitor riêng |

**Trạng thái Lớp 6:** ⏸ Có signal Mix Shift (Ads% +13.2pp). Cần segment funnel để confirm.

---

## 2. Executive Summary

**Trận:** MZ003 — Tối đa user mua hàng (Conversion & Revenue)

**Revenue ex-Admob JP giảm -477.9M VND (-33.5%)**, từ 1,426.4M → 948.6M. Chuyển khoản (bank transfer) là kênh thanh toán bị ảnh hưởng nặng nhất (-49.1%), trong khi IAP giảm ít hơn (-18.6%).

**Phát hiện chính: Funnel conversion KHÔNG phải vấn đề.** GA4 cho thấy lượng user xem Màn Nâng cấp tăng +28.5% (252.8K → 324.9K), CR Màn Nâng cấp → Nâng cấp tăng từ 2.62% → 2.75%, và số event Nâng cấp tăng +34.95% (6,623 → 8,938). Funnel đang hoạt động tốt hơn YoY.

**Vấn đề thực sự nằm ở lớp thanh toán — cụ thể là pricing elasticity cho user trả bằng VND tại JP:**
- VND orders: -76.83% (777 → 180) sau khi tăng giá +50%. Elasticity = -1.54 → mỗi 1% tăng giá mất 1.54% đơn hàng. Revenue VND ước tính giảm -65.3%.
- IDR orders: -35.99% (289 → 185) sau khi tăng giá +60%. Elasticity = -0.60 → inelastic, revenue gần như không đổi (+2.4%).
- JPY orders: -27.68% (838 → 606) sau khi tăng +10% gói Vĩnh viễn. Nhiều yếu tố ngoài pricing.

**Ước tính ~405 đơn chuyển khoản mất thêm do pricing** (so với decline tự nhiên theo benchmark JPY). Phần lớn từ VND (~381 đơn).

**Tín hiệu tích cực:** T4/2026 revenue ex-Admob phục hồi so với T3 (IAP +51% MoM, Mobile +27% MoM). CR cải thiện trên cả hai platform.

**Top 3 priorities:**
1. **[Actionable ngay]** Xem xét rollback hoặc điều chỉnh pricing VND tại JP — đang mất ròng revenue
2. Khôi phục organic traffic (-41.5% YoY) → ảnh hưởng tổng volume đơn
3. Phân tích sâu funnel segment (Paid/Organic, NU/Returning) để hiểu CR BM giảm trong khi GA4 funnel CR tăng

---

## 3. Revenue Funnel Data Table

### 3.1 Revenue ex-Admob — Tổng hợp (VND)

| Metric | T3+T4/2025 | T3+T4/2026 | YoY | PoP daily avg (vs T1+T2/26) |
|--------|-----------|-----------|------|---------------------------|
| **Revenue ex-Admob** | **1,426.4M** | **948.6M** | **-33.5%** | — |
| — IAP | 428.3M | 371.3M | -13.3% | +5.2% |
| — Mobile | 864.4M | 524.6M | -39.3% | +7.5% |
| — Web | 133.8M | 52.7M | -60.6% | -20.0% |
| **Số đơn tổng** | 3,235 | 2,053 | -36.5% | +9.8% |
| — Chuyển khoản | 1,906 | 971 | **-49.1%** | — |
| — Non-CK (IAP) | 1,329 | 1,082 | -18.6% | — |
| CK share trong tổng đơn | 58.9% | 47.3% | -11.6pp | — |

**Contribution to ex-Admob drop (-477.9M):**

| Stream | Δ Absolute | % of ex-Admob drop |
|--------|-----------|-------------------|
| **Mobile** | -339.8M | **71.1%** |
| **Web** | -81.1M | 17.0% |
| **IAP** | -57.0M | 11.9% |

### 3.2 GA4 Funnel — Màn Nâng cấp → Nâng cấp (Country=JP, 6 Mar–30 Apr)

| Step | 2025 | 2026 | % change |
|------|------|------|----------|
| **Màn Nâng cấp** (Active users) | 252,833 | 324,891 | **+28.5%** |
| **Nâng cấp** (Active users) | 6,623 | 8,938 | **+34.95%** |
| **Completion rate** (Màn → Nâng cấp) | 2.62% | 2.75% | +5.02% (relative) |
| Abandonment rate | 97.38% | 97.25% | -0.14pp |

**Nhận xét:**
- Nhiều user hơn đến Màn Nâng cấp (+28.5%) và tỷ lệ convert tăng (+5.02% relative) → funnel đang hoạt động tốt hơn 2025.
- GA4 ghi nhận 8,938 user "Nâng cấp" vs BM 2,053 "Số đơn". Chênh lệch do: GA4 đếm unique users trigger event (bao gồm trial activation, restore, renewal), BM đếm completed paid transactions mới.
- **Kết luận: Drop-point KHÔNG nằm trong conversion funnel (Trận 2→3 transition). Drop-point nằm ở lớp thanh toán/pricing.**

### 3.3 Chuyển khoản Orders by Currency — Pricing Elasticity

| Đơn vị tiền tệ | Đơn 2025 | Đơn 2026 | % tăng giảm | Price increase | Revenue impact | Elasticity |
|----------------|---------|---------|------------|---------------|---------------|-----------|
| **JPY** | 838 | 606 | -27.68% | +10% (Vĩnh viễn) | -20.5% | -2.77 |
| **VND** | 777 | 180 | **-76.83%** | +50% (T1/26) | **-65.3%** | **-1.54** |
| **IDR** | 289 | 185 | -35.99% | +60% (T1/26) | +2.4% | -0.60 |
| **Tổng CK** | 1,906 | 971 | -49.06% | — | — | — |

**Giải thích elasticity:**
- |Elasticity| > 1 = elastic → tăng giá GIẢM tổng revenue (volume mất nhanh hơn giá tăng)
- |Elasticity| < 1 = inelastic → tăng giá TĂNG tổng revenue (volume chịu được)
- **VND (-1.54): elastic** → mỗi 1% tăng giá mất 1.54% volume. +50% giá → mất 76.83% đơn → net revenue -65.3%
- **IDR (-0.60): inelastic** → +60% giá → mất 36% đơn → net revenue +2.4% (gần breakeven)
- **JPY (-2.77): đa yếu tố** → chỉ Vĩnh viễn tăng 10%, nhưng đơn giảm 27.68%. Elasticity cao bất thường → có yếu tố khác ngoài pricing (organic traffic giảm, market decline)

### 3.4 Ước tính đơn mất do pricing vs market decline

Giả sử JPY decline rate (-27.68%) đại diện cho decline tự nhiên (organic + market + product), đơn mất thêm riêng do pricing:

| Currency | Counterfactual (nếu chỉ giảm tự nhiên) | Thực tế | Đơn mất thêm do pricing |
|----------|---------------------------------------|---------|------------------------|
| VND | ~561 | 180 | **~381 đơn** |
| IDR | ~209 | 185 | ~24 đơn |
| **Tổng** | — | — | **~405 đơn** |

⚠️ **GIẢ ĐỊNH:** JPY decline rate là proxy cho "natural decline" không bị pricing influence. Thực tế JPY cũng có +10% Vĩnh viễn → natural decline có thể thấp hơn → đơn mất do pricing có thể nhiều hơn 405.

### 3.5 BM CR% — YoY so sánh (daily avg)

| Platform | T3/2025 | T4/2025 | T3/2026 | T4/2026 | YoY T3 | YoY T4 |
|----------|---------|---------|---------|---------|--------|--------|
| **iOS CR_Tổng** | 9.52% | 8.81% | 5.76% | 7.68% | -3.76pp | -1.13pp |
| **iOS CR_NU** | 18.49% | 15.67% | 12.78% | 15.54% | -5.71pp | -0.13pp |
| **Adr CR_Tổng** | 1.74% | 1.76% | 1.42% | 1.98% | -0.32pp | +0.22pp |
| **Adr CR_NU** | 4.04% | 3.76% | 3.40% | 5.02% | -0.64pp | +1.26pp |

**Nghịch lý: GA4 funnel CR tăng (2.62% → 2.75%) nhưng BM CR giảm.** Giải thích có thể:
1. BM CR = Số đơn paid / User install. GA4 CR = Nâng cấp event / Màn Nâng cấp view. Hai metric khác nhau.
2. GA4 CR đo "intent → action" (user đã xem paywall rồi có upgrade không) → CẢI THIỆN.
3. BM CR đo "install → paid order" (từ lúc cài đến lúc mua) → GIẢM vì nhiều yếu tố ngoài funnel (pricing block ở chuyển khoản, organic traffic quality shift, NU mix).
4. **Kết luận: Funnel UX/content không phải bottleneck. Pricing và traffic quality mới là.**

### 3.6 ARPPU subscription (BM column, ex-Admob)

| Platform | T3+T4/2025 avg | T3+T4/2026 avg | YoY |
|----------|---------------|---------------|------|
| iOS | ~457K | ~462K | +1.1% |
| Android | ~407K | ~447K | +10.0% |

ARPPU ổn định → user trả tiền vẫn trả đúng mức. Vấn đề không phải giá trị đơn hàng mà là **số lượng đơn hàng**.

### 3.7 Monthly trend 2026 (ex-Admob)

| Tháng | Re ex-Admob | IAP | Mobile | Web | Đơn |
|-------|------------|-----|--------|-----|-----|
| T1 | 496.1M | 193.9M | 268.4M | 33.8M | 1,020 |
| T2 | 381.1M | 147.5M | 203.6M | 29.9M | 789 |
| T3 | 409.8M | 147.9M | 230.9M | 31.0M | 897 |
| **T4** | **538.9M** | **223.3M** | **293.7M** | **21.7M** | **1,156** |

T4 ex-Admob revenue cao nhất 4 tháng đầu năm. IAP +51% MoM, Mobile +27% MoM.

### 3.8 Acquisition Mix Shift

| Period | NU% | RU% | Ads% | Organic% |
|--------|-----|-----|------|----------|
| T3+T4/2025 (adj) | 48.5% | 51.5% | 39.2% | 60.8% |
| T3+T4/2026 | 44.2% | 55.8% | 52.4% | 47.6% |
| **Δ** | -4.3pp | +4.3pp | **+13.2pp** | **-13.2pp** |

---

## 4. Drop-Point Deep Dive

### 4.1 Drop-Point A: VND Pricing Shock (-76.83% đơn CK VND) 🔴

**Classification:** Pricing/Value Gap (PVG) — Catalog: CON03

**Context:** T1/2026 tăng giá VND +50% cho user tại JP (người Việt tại Nhật). Đây là nhóm user trả qua chuyển khoản bằng VND — thường là du học sinh hoặc lao động Việt Nam tại Nhật, thu nhập VND-denominated hoặc gửi tiền từ VN.

```
DROP-POINT: VND chuyển khoản orders (-76.83%, 777 → 180)
├── H1: CON03 — Price elasticity vượt ngưỡng chịu đựng
│   ├── Confidence: ●●●●○ (80%)
│   ├── Evidence FOR:
│   │   - Elasticity = -1.54 (elastic). Revenue net giảm -65.3% dù giá tăng +50%.
│   │   - Timing khớp hoàn toàn: T1/2026 tăng giá, T3+T4 thấy hậu quả.
│   │   - IDR cùng tăng (+60%) nhưng elasticity chỉ -0.60 (inelastic) → VND đặc biệt nhạy cảm.
│   │   - User VND tại JP = người Việt, income thấp hơn JPY user → willingness-to-pay thấp hơn.
│   ├── Evidence AGAINST:
│   │   - Có thể một phần user VND chuyển sang trả JPY (migration, không phải mất hẳn).
│   │   - Không có data confirm user VND thực sự rời app hay chỉ chuyển hình thức thanh toán.
│   └── Validation:
│       - Check: IAP orders tăng có tương ứng VND CK giảm không? (migration effect)
│       - Check: VND user retention D30 pre vs post pricing change
│       - A/B test: rollback VND pricing cho 50% traffic → đo CR recovery
├── H2: VND user tại JP giảm tự nhiên (du học sinh về nước, hết hợp đồng)
│   ├── Confidence: ●●○○○ (40%)
│   ├── Evidence FOR: Decline tự nhiên có thể xảy ra (graduation season T3-T4)
│   ├── Evidence AGAINST: -76.83% quá lớn cho demographic shift tự nhiên
│   └── Validation: Check VND user count T3+T4/2024 (pre-pricing era)
```

**Severity Score:**
- Impact: 4/5 (VND = 40.8% of all CK orders 2025, giờ chỉ 18.5%)
- Confidence: 4/5 (timing + elasticity calculation + so sánh IDR control)
- Fixability: 5/5 (pricing rollback = config change, không cần dev)
- **Priority = 4 × 4 × 5 / 25 = 3.2 → 🟠 High** → Action ngay

---

### 4.2 Drop-Point B: Organic User Decline (-41.5% YoY adj) 🟠

**Classification:** Traffic Quality (TQ) + Discovery/Awareness Gap (DAG) — Catalog: TRA02, TRA08

```
DROP-POINT: User Organic (-41.5%, từ 39.7K adj → 23.2K)
├── H1: ASO ranking/impression giảm
│   ├── Confidence: ●●●○○ (60%)
│   ├── Evidence FOR: Organic installs giảm cả iOS và Android.
│   │   Organic giờ chỉ 47.6% vs 60.8%. ASO JP đã có diagnostic report.
│   ├── Evidence AGAINST: Chưa so sánh keyword ranking YoY T3-T4
│   └── Validation: Check ASO diagnostic. So keyword impressions YoY.
├── H2: Market saturation + competitor growth
│   ├── Confidence: ●●○○○ (40%)
│   ├── Evidence FOR: JP = "Contender" mature. Drop consistent across months.
│   ├── Evidence AGAINST: -41.5% quá nhanh cho saturation tự nhiên
│   └── Validation: Sensor Tower competitor organic trend cùng period
├── H3: UI/UX changes ảnh hưởng retention → gỡ app → ít organic word-of-mouth
│   ├── Confidence: ●●○○○ (40%)
│   ├── Evidence FOR: 3 UI updates lớn trong 8 tháng. Timing trùng.
│   ├── Evidence AGAINST: T4 CR hồi phục, GA4 engagement tăng. UI updates thường cải thiện.
│   └── Validation: Retention D7/D30 pre/post mỗi update. App rating trend.
```

**Severity Score:**
- Impact: 5/5 (organic = nền tảng cho toàn bộ revenue)
- Confidence: 3/5 (aggregate, thiếu ASO YoY detail)
- Fixability: 3/5 (ASO optimization cần 2-3 sprints)
- **Priority = 5 × 3 × 3 / 25 = 1.8 → 🟡 Medium**

---

### 4.3 Drop-Point C: JPY Orders Decline (-27.68%) 🟡

**Classification:** Pricing/Value Gap (PVG) + Traffic Quality (TQ) — Catalog: CON03, TRA01

```
DROP-POINT: JPY chuyển khoản orders (-27.68%, 838 → 606)
├── H1: Natural market decline (organic traffic + user base giảm)
│   ├── Confidence: ●●●○○ (60%)
│   ├── Evidence FOR: User tổng giảm -25.2%. Organic -41.5%.
│   │   JPY user decline tỷ lệ thuận user tổng.
│   ├── Evidence AGAINST: Chưa tách được bao nhiêu % do pricing Vĩnh viễn +10%
│   └── Validation: Tách đơn theo gói (Vĩnh viễn vs Monthly vs Yearly). Nếu chỉ Vĩnh viễn giảm → pricing.
├── H2: Pricing Vĩnh viễn +10% (T6/25) ảnh hưởng
│   ├── Confidence: ●●○○○ (40%)
│   ├── Evidence FOR: Elasticity tính được = -2.77 (nếu toàn bộ decline do pricing, quá cao)
│   ├── Evidence AGAINST: Vĩnh viễn chỉ 1 trong nhiều gói. Effective price increase <10%.
│   │   GA4 funnel CR tăng → pricing không block ở funnel.
│   └── Validation: Breakdown đơn theo package type YoY. ARPPU không tăng tương ứng → mix shift sang gói rẻ?
├── H3: User migrate từ chuyển khoản sang IAP (App Store/Google Play)
│   ├── Confidence: ●●○○○ (40%)
│   ├── Evidence FOR: Non-CK orders chỉ giảm -18.6% vs CK -49%.
│   │   GA4 upgrade events +34.95% trong khi CK orders -49% → gap có thể là IAP.
│   ├── Evidence AGAINST: Không có data tách IAP by currency/user segment
│   └── Validation: So sánh IAP revenue by platform vs CK revenue. User survey.
```

**Severity Score:**
- Impact: 3/5 (JPY = 44% of CK orders, nhưng chưa chắc toàn bộ do pricing)
- Confidence: 2/5 (nhiều yếu tố chồng chéo)
- Fixability: 3/5 (tùy nguyên nhân — nếu pricing thì dễ, nếu market thì khó)
- **Priority = 3 × 2 × 3 / 25 = 0.7 → 🟢 Low** → Cần thêm data trước khi action

---

### 4.4 Drop-Point D: Web Revenue Decline (-60.6%) 🟡

**Classification:** Traffic Quality (TQ) — Catalog: TRA02, TRA10

Web revenue: 133.8M → 52.7M (-60.6%), đơn: 293 → 103 (-64.8%).
ARPPU web: ~473K → ~485K → ổn định.
Web không có user data trong BM → khó phân tích sâu.

**Severity:** 17% of ex-Admob drop. Cần check: web traffic source analytics, pricing change ảnh hưởng, SEO ranking.

---

### 4.5 Cohort/Acquisition Analysis (Lớp 6)

**Trigger:** Ads% tăng +13.2pp (39.2% → 52.4%). CPI +35.7%.

| Metric | T3+T4/2025 adj | T3+T4/2026 | Δ |
|--------|---------------|-----------|---|
| NU% | 48.5% | 44.2% | -4.3pp |
| Ads% | 39.2% | 52.4% | +13.2pp |
| Organic% | 60.8% | 47.6% | -13.2pp |

**Cơ chế khả nghi:**

1. **Mix Shift Effect** — Ads% tăng mạnh. BM CR giảm YoY nhưng GA4 funnel CR tăng → phần CR BM giảm có thể do Paid users có lower CR (từ install đến paid order) so với Organic.
   - Status: ⚠️ Cần GA4 segment Paid vs Organic funnel để confirm
   - Nếu confirm → BM CR drop là artifact của mix shift, không phải product issue

2. **Pricing-Driven Cohort Exit** — VND users (người Việt tại JP) là một cohort riêng. Khi pricing tăng +50%, cohort này gần như exit khỏi paid base (-76.83% đơn). Đây không phải lỗi funnel hay product, mà là pricing decision.
   - Status: ✅ Confirmed bằng data currency breakdown
   - Owner: Performance - Monet (pricing decision)

---

## 5. Quick Wins

| # | Thay đổi | Drop-point | Expected lift | Risk | Owner | Timeline |
|---|---------|-----------|--------------|------|-------|----------|
| 1 | **Xem xét rollback VND pricing JP** về mức pre-T1/26 hoặc mức trung gian (+20-25% thay vì +50%) | A (VND) | Est. +200-300 đơn CK/period, revenue recovery +30-40% vs hiện tại | Medium — cần tính toán breakeven | Performance - Monet | 1-2 tuần |
| 2 | Phân tích migration effect: bao nhiêu VND user chuyển sang IAP thay vì rời đi? | A (VND) | Nếu migration cao → impact pricing nhỏ hơn tưởng | Low | Performance - Monet | 3-5 ngày |
| 3 | Export GA4 Funnel segment Paid/Organic + NU/Returning | C (Mix Shift) | Confirm/deny → định hướng đúng chiến lược | Low | Performance - Monet | 1-2 ngày |
| 4 | Review ASO JP diagnostic (đã có `Reports/ASO/`) → quick ASO fixes | B (Organic) | Est. +5-10% organic installs | Low | UA - ASO | 1 tuần |

---

## 6. A/B Test Plans

### Test 1: VND Pricing Optimization — JP Market

**Gắn với:** Drop-Point A (VND Pricing Shock) — CON03

- **Hypothesis:** VND pricing +50% vượt willingness-to-pay của user Việt tại Nhật. Giảm về mức +20-25% (thay vì +50%) sẽ phục hồi đủ volume để tăng tổng revenue.
- **Control:** Pricing VND hiện tại (+50% vs mức cũ)
- **Variant A:** VND +25% vs mức cũ (giảm nửa mức tăng)
- **Variant B:** VND +0% (rollback hoàn toàn về mức cũ)
- **Primary metric:** Revenue per VND user (volume × price)
- **Secondary:** Đơn CK VND, CR VND segment, retention D30
- **Guardrail:** Không cannibalize JPY orders (user không chuyển sang trả VND rẻ hơn)
- **Sample:** VND-paying users tại JP, minimum 200 users/variant (VND user ít, cần 4-6 tuần)
- **Decision:** Variant thắng nếu Revenue per user ≥ Control

**Lưu ý:** VND user tại JP là người Việt. Nếu rollback VND mà JPY user có thể chuyển sang trả VND → cần logic lock currency theo region hoặc payment method.

### Test 2: Package Mix — JPY Vĩnh viễn vs alternatives

**Gắn với:** Drop-Point C (JPY orders) — CON03, CON04

- **Hypothesis:** Vĩnh viễn +10% khiến một số user không mua, nhưng họ cũng không chọn gói khác → dead-end. Thêm option trung gian (6-month với giá hấp dẫn hơn) sẽ capture user này.
- **Control:** Paywall hiện tại (Monthly, Yearly, Vĩnh viễn)
- **Variant:** Thêm gói 6-month với pricing attractive (ví dụ: 70% giá Yearly, highlight "人気" badge)
- **Primary:** Total revenue per user (tất cả gói)
- **Secondary:** Package distribution shift, ARPPU
- **Guardrail:** Vĩnh viễn CR không giảm >30% (cho phép cannibalize một phần)
- **Sample:** JP iOS, 2,000 users/variant, 3-4 tuần
- **Decision:** Total revenue per user ≥ Control

### Test 3: Paywall Social Proof — JP Localized

**Gắn với:** GA4 funnel CR cải thiện nhưng vẫn ở 2.75% → còn room. — CON08

- **Hypothesis:** Thêm social proof tiếng Nhật trên paywall tăng CR thêm.
- **Control:** Paywall hiện tại
- **Variant:** Thêm "500,000人以上が利用中" + 2 review quotes JP + rating badge
- **Primary:** CR Màn Nâng cấp → Nâng cấp
- **Secondary:** Time-on-paywall, scroll depth
- **Sample:** JP iOS + Android, 1,500 users/variant, 2 tuần
- **Decision:** CR tăng ≥0.3pp (stat sig p<0.05)

---

## 7. Strategic Pillars

### Pillar 1: Pricing Recalibration — Currency-specific Strategy 🔴

**Thesis:** Pricing increase không phải "one size fits all". VND +50% đang **mất ròng revenue** (elasticity -1.54). User Việt tại JP có income profile khác JPY users — cùng mức giá tuyệt đối nhưng sức mua khác nhau hoàn toàn. Cần pricing chiến lược theo currency, không theo market.

**Evidence:**
- VND: +50% giá → -76.83% đơn → net revenue -65.3% (mất ròng)
- IDR: +60% giá → -36% đơn → net revenue +2.4% (neutral)
- JPY: +10% Vĩnh viễn → -27.68% đơn (đa yếu tố)
- ~381 đơn VND mất thêm so với decline tự nhiên = doanh thu mất ước tính ~381 × ARPPU

**Actions:**
1. **[Ưu tiên cao — T5]** Tính toán breakeven pricing VND: mức tăng nào vừa tăng ARPPU vừa giữ đủ volume? (est. +15-25%)
2. **[Ưu tiên cao — T5]** Kiểm tra migration effect VND → IAP/JPY trước khi quyết định rollback
3. Xem xét tiered pricing theo currency group: JPY (local), VND/IDR/TWD (foreign worker)
4. IDR pricing: giữ nguyên (inelastic, revenue neutral-to-positive)
5. Long-term: Regional pricing model dựa trên purchasing power parity

**Timeline:** Analysis + decision T5/2026. Implementation T6/2026.
**Owner:** Performance - Monet + Product

---

### Pillar 2: Khôi phục Organic Install Base 🟠

**Thesis:** Organic user sụt -41.5% là nền tảng kéo toàn bộ metric giảm. Dù funnel CR tốt hơn, volume đầu vào ít → output vẫn giảm.

**Evidence:**
- User Organic: 39.7K adj → 23.2K (-41.5%)
- Acquisition mix đảo: 60.8% Organic → 47.6% → phụ thuộc Paid nhiều hơn → margin pressure
- GA4: Nhiều user hơn vào Màn Nâng cấp (+28.5%) dù organic giảm → Paid đang bù, nhưng không bền vững

**Actions:**
1. Review ASO JP diagnostic report (đã có) → thực thi recommendations
2. Keyword ranking audit YoY T3-T4 → xác định keyword mất position
3. App Store rating campaign cho JP
4. Content marketing / SEO → cross-sell app install từ web

**Timeline:** Sprint 1-2 (T5-T6/2026)
**Owner:** UA Leader + ASO Specialist

---

### Pillar 3: Tận dụng Momentum T4 🟡

**Thesis:** T4/2026 cho thấy revenue ex-Admob phục hồi (+31% vs T3), CR cải thiện, Số đơn tăng. Cần hiểu tại sao T4 tốt hơn.

**Evidence:**
- Re ex-Admob T4: 538.9M vs T3: 409.8M (+31%)
- IAP T4: +51% MoM. Mobile: +27% MoM.
- CR_NU iOS T4: 15.54% (gần bằng T4/2025: 15.67%)
- Adr CR_NU T4: 5.02% (cao hơn T4/2025: 3.76%)

**Actions:**
1. GA4 Funnel T3 vs T4/2026 tách riêng → step nào cải thiện?
2. Kiểm tra seasonal: Golden Week (cuối T4), thi JLPT tháng 7 (prep bắt đầu T4?)
3. Kiểm tra: có offer/promotion nào chạy T4 không? (Changes Log chưa ghi)
4. Nếu T4 hồi phục do product (Tra cứu update T3) → scale adoption

**Timeline:** T5/2026
**Owner:** Performance - Monet + Product

---

## 8. Next Steps

| # | Việc cần làm | Ai | Deadline | Ưu tiên |
|---|-------------|------|----------|---------|
| 1 | **Tính breakeven VND pricing** — mức tăng nào maximize revenue (volume × price)? Dùng elasticity -1.54 làm baseline. | Performance - Monet | 09/05/2026 | 🔴 |
| 2 | **Check migration VND → IAP**: Số đơn IAP (non-CK) từ VND users tăng/giảm bao nhiêu? Nếu VND users chuyển sang trả qua App Store → actual loss nhỏ hơn -76.83%. | Performance - Monet + Dev | 09/05/2026 | 🔴 |
| 3 | **GA4 Funnel segment**: Paid vs Organic, NU vs Returning — confirm Mix Shift | Performance - Monet | 12/05/2026 | 🟠 |
| 4 | **GA4 Funnel tách T3 vs T4/2026** — giải thích momentum T4 | Performance - Monet | 12/05/2026 | 🟠 |
| 5 | Review ASO JP diagnostic + keyword ranking T3-T4 YoY | UA - ASO | 15/05/2026 | 🟠 |
| 6 | Breakdown đơn CK JPY theo package type (Vĩnh viễn vs Monthly vs Yearly) | Finance/Analytics | 15/05/2026 | 🟡 |

### Dữ liệu cần bổ sung (theo thứ tự ưu tiên)

| # | Data | Thay đổi kết luận nếu có |
|---|------|-------------------------|
| 1 | **IAP orders từ VND users** | Nếu VND users migrate sang IAP → pricing impact nhỏ hơn, có thể không cần rollback |
| 2 | **GA4 Funnel Paid vs Organic** | Confirm Mix Shift → BM CR drop không phải lỗi product |
| 3 | **CK orders by package type (JPY)** | Nếu chỉ Vĩnh viễn giảm → pricing elasticity. Nếu tất cả gói giảm → market issue |
| 4 | **Keyword ranking YoY** | Nguyên nhân organic decline |

**Ngày review tiếp theo:** 12/05/2026

---

## Phụ lục: Admob Monitor (ngoài scope, theo dõi riêng)

| Metric | T3+T4/2025 | T3+T4/2026 | YoY |
|--------|-----------|-----------|------|
| Admob Revenue | 1.33B | 594.4M | -55.2% |
| Admob share of total Re | 48.2% | 38.5% | -9.7pp |

Admob chiếm 60.5% of total revenue drop nhưng hiện không tác động được. Khi có eCPM data → phân tách volume vs rate effect → xác định có action nào khả thi không (ad format, mediation waterfall, placement optimization).
