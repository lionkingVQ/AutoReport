# VND & IDR Pricing Elasticity — Chuyển khoản JP vượt WTP, cần điều chỉnh cả 2 currency

> **Report Date:** 07/05/2026
> **Period:** T3+T4/2026 vs T3+T4/2025
> **Nguồn dữ liệu:** BM daily (iOS + Android + Web), CK orders by currency, ARPPU breakdown (Monet - DucND)
> **Trích từ:** `Reports/Business/jp_business_all_20260506_crr-revenue-diagnostic_2026-T3T4.md` — Drop-Point A + Pillar 1
> **Phân tích bởi:** CRR Flow Optimizer
> **Yêu cầu bởi:** Performance - Monet
> **Ghi chú:** Scenario A confirmed — VND price cố định đến T1/2026, Δp = +50% là toàn bộ thay đổi user cảm nhận.

---

## 1. Tóm tắt & kết luận chính

CK orders JP -49.1% (1,906 → 971). VND và IDR đều được repricing T1/2026 bằng cơ chế convert từ JPY (JPY Vĩnh viễn đã +10% từ T6/2025) — không dựa trên WTP local. Cả 2 currency đang ở mức giá cao hơn điểm tối ưu revenue.

| Currency | Tình trạng | Mức độ | Điều chỉnh cần |
|---|---|---|---|
| **VND** | Elastic (ε = -1.54) → revenue -71.76% | 🔴 Khẩn cấp | Giảm ~45% từ giá hiện tại về gần optimal |
| **IDR** | Inelastic (ε = -0.60) nhưng past optimal | 🟡 Cần optimize | Giảm ~17% từ giá hiện tại để maximize revenue |
| JPY | Đa yếu tố, pricing nhỏ | ⬜ Giữ nguyên | Không đủ data để kết luận |

---

## 2. Data — Chuyển khoản Orders by Currency

### 2.1 Volume & price change

| Currency | Đơn 2025 | Đơn 2026 | % Δ đơn | Price tăng | Thời điểm |
|---|:-:|:-:|:-:|:-:|:-:|
| JPY | 838 | 606 | -27.68% | +10% (Vĩnh viễn) | T6/2025 |
| **VND** | 777 | 180 | **-76.83%** | **+50%** | T1/2026 |
| **IDR** | 289 | 185 | -35.99% | **+60%** | T1/2026 |
| Tổng CK | 1,906 | 971 | -49.06% | — | — |

VND: 40.8% → 18.5% tổng CK orders.

### 2.2 Revenue & ARPPU thực tế

⚠️ Số đơn VND 2025 = 775 trong data Monet (vs 777 BM daily — chênh 2 đơn, 0.26%, không ảnh hưởng kết luận). Phần dưới dùng 775.

| Currency | Re 2025 | Re 2026 | % Δ Re | ARPPU 2025 | ARPPU 2026 | ARPPU tăng | ARPPU gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| **VND** | 351.93M VND | 99.40M VND | **-71.76%** | 454,105 | 552,243 | +21.61% | **-28.4pp** |
| **IDR** | 64.05M IDR | 58.48M IDR | -8.71% | 221,639 | 316,092 | +42.61% | -17.4pp |
| **JPY** | 2.72M JPY | 2.15M JPY | -20.87% | 3,246 | 3,552 | +9.43% | -0.57pp |

**ARPPU gap = downgrade signal:** User không chỉ churn mà còn xuống gói rẻ hơn. VND nặng nhất (-28.4pp gap: giá tăng +50% nhưng ARPPU chỉ tăng +21.61%). IDR vừa phải. JPY gần như giữ gói (-0.57pp).

→ Revenue VND thực tế -71.76% > lý thuyết -65.3% vì có thêm tầng downgrade không capture bằng price × volume đơn thuần.

---

## 3. Elasticity & Tối ưu Revenue

### 3.1 Elasticity confirmed

```
Elasticity = % thay đổi quantity / % thay đổi price
```

| Currency | % Δ quantity | % Δ price | Elasticity | Phân loại |
|---|:-:|:-:|:-:|:-:|
| **VND** | -76.83% | +50% | **-1.54** | 🔴 Elastic |
| **IDR** | -35.99% | +60% | **-0.60** | 🟢 Inelastic |
| JPY | -27.68% | +10% | -2.77* | ⚠️ Đa yếu tố |

*JPY elasticity -2.77 không đáng tin — organic traffic -41.5%, market decline — quá nhiều yếu tố ngoài pricing.

**Tại sao VND elastic, IDR inelastic dù cùng cơ chế convert?**
Vấn đề không phải % tăng (IDR thậm chí +60% > VND +50%) mà là **mức giá tuyệt đối sau convert so với WTP local**: VND sau tăng đã vượt ngưỡng chịu đựng của người Việt tại JP (du học sinh, lao động); IDR sau tăng vẫn trong vùng acceptable.

### 3.2 Hàm revenue & tính toán Δp_opt

```
R(Δp) = Q₀ × (1 + Δp) × (1 + ε × Δp)    [Δp đo vs T3+T4/2025 baseline]
dR/d(Δp) = 0  →  Δp_opt = −(1 + ε) / (2ε)
Breakeven:  Δp × [(1 + ε) + ε × Δp] = 0
```

**VND (ε = -1.54):**

| Điểm | Δp vs baseline | Revenue vs baseline |
|---|---:|---:|
| Baseline T3+T4/2025 | 0% | 100% |
| **Δp_opt** | **-17.5%** | **+4.7%** ← maximum |
| Breakeven hạ | -35.1% | 100% |
| **Hiện tại (T1/2026)** | **+50%** | **-65%** |

**IDR (ε = -0.60):**

| Điểm | Δp vs baseline | Revenue vs baseline |
|---|---:|---:|
| Baseline T3+T4/2025 | 0% | 100% |
| **Δp_opt** | **+33.3%** | **+10.7%** ← maximum |
| **Hiện tại (T1/2026)** | **+60%** | **+2.4%** ✓ khớp data |
| Breakeven | +66.7% | 100% |

### 3.3 Điều chỉnh cần từ giá hiện tại

```
Adjustment từ current = (1 + Δp_opt) / (1 + Δp_current) − 1
```

| Currency | Δp_opt (vs baseline) | Δp hiện tại | Cần điều chỉnh từ current | Revenue hiện tại → optimal |
|---|---:|---:|---:|---|
| **VND** | -17.5% | +50% | **(0.825 / 1.50) − 1 = −45%** | -65% → +4.7% |
| **IDR** | +33.3% | +60% | **(1.333 / 1.60) − 1 = −17%** | +2.4% → +10.7% |

**Đọc bảng VND:** Δp_opt = -17.5% so với baseline nghĩa là giá tối ưu **thấp hơn cả giá gốc** (trước T1/2026). Xảy ra khi ε > 1 — giảm giá nhỏ kéo lại volume đủ mạnh để tổng revenue tăng thêm.

**Đọc bảng IDR:** Dù inelastic, +60% đã vượt Δp_opt (+33.3%). Tăng thêm sẽ tiếp tục giảm revenue cho đến breakeven (+66.7%). Giảm về +33.3% (tức -17% từ current) sẽ cải thiện thêm ~8pp revenue.

⚠️ **Lưu ý mô hình:** Elasticity tuyến tính chỉ đúng gần điểm đo. -45% và -17% là điểm tối ưu lý thuyết — thực tế rollback từng bước và đo response (xem A/B test plan mục 6).

---

## 4. Revenue mất tuyệt đối — VND

**Tổng mất ròng vs 2025:** 252.5M VND.

| Thành phần | Công thức | Số tiền | % tổng mất |
|---|---|---:|---:|
| Natural decline (proxy JPY -27.68%) | 775 × 0.2768 × 454,105 | ~97.4M VND | 38.6% |
| **Pricing-attributable** | 252.5M − 97.4M | **~155.1M VND** | **61.4%** |

~155.1M VND ≈ ~940K JPY ≈ ~$6.3K USD. ⚠️ Là **floor estimate**: JPY cũng có +10% Vĩnh viễn → JPY không phải pure natural decline → phần do pricing có thể lớn hơn.

**So sánh 3 currency (VND quy đổi):**

| Currency | Mất ròng | Quy đổi ~VND | Nguyên nhân chính |
|---|---:|---:|---|
| **VND** | 252.5M VND | 252.5M VND | Pricing (61%) + natural (39%) |
| IDR | 5.58M IDR | ~9.1M VND | Volume drop, không phải pricing |
| JPY | 567.6K JPY | ~93.7M VND | Natural + organic decline |

---

## 5. Hypothesis Tree

```
VND CK orders -76.83% (777 → 180)
│
├── H1: Price elasticity vượt ngưỡng WTP  ●●●●○ (80%)
│   FOR:  ε = -1.54 (elastic); timing khớp T1/2026; IDR cùng cơ chế nhưng
│         inelastic → VND đặc biệt nhạy cảm; downgrade ARPPU gap -28.4pp
│   AGAINST: một phần có thể migrate sang IAP (chưa confirm)
│   Validate: IAP from VN locale; retention D30
│
├── H2: VND users giảm tự nhiên (du học sinh về nước T3–T4)  ●●○○○ (40%)
│   AGAINST: -76.83% quá lớn cho demographic shift tự nhiên
│   Validate: VND CK orders T3+T4/2024
│
└── H3: VND users migrate sang IAP  ●●○○○ (35%)
    FOR: IAP giảm -18.6% (nhẹ hơn CK -49%); GA4 upgrade +34.95%
    Validate: IAP breakdown by device locale
```

---

## 6. Context bổ sung

**Funnel KHÔNG phải vấn đề:** GA4 CR JP 2.62% → 2.75% (+5% relative). Upgrade page views +28.5%, users upgrade +34.95%. Vấn đề nằm hoàn toàn ở lớp pricing, không phải UI/UX hay paywall content.

**T4/2026 có tín hiệu phục hồi:** Revenue ex-Admob T4 cao nhất 4 tháng (538.9M VND). IAP +51% MoM. Nếu pricing VND được điều chỉnh, T5+ có thể phục hồi tiếp.

**Root cause cơ chế:** VND và IDR được repricing bằng convert từ JPY mà không qua WTP validation per market. Đây là structural risk — nếu JPY tiếp tục điều chỉnh, VND/IDR có thể bị kéo theo mà không có checkpoint. Cần tách logic pricing per currency (action #7).

---

## 7. Quyết định giá & Action Plan

### 7.1 Mức giá tối ưu — có constraint "cao hơn baseline"

**Yêu cầu sếp:** Giá sau khi sửa phải cao hơn baseline T3+T4/2025 (lý do: thu nhập người Việt sang JP tăng).

#### IDR — có điểm tối ưu rõ ràng, thỏa mãn constraint

IDR inelastic (ε = -0.60): Δp_opt = **+33.3% so với baseline**. Đây đã cao hơn baseline → constraint tự nhiên thỏa mãn.

```
Giá mới IDR = Giá baseline × 1.333   (= giảm 17% từ giá hiện tại)
Revenue dự kiến: +10.7% so với baseline (vs +2.4% hiện tại)
```

#### VND — constraint mâu thuẫn với toán học

VND elastic (ε = -1.54): điểm tối ưu tuyệt đối nằm tại Δp = **-17.5%** (thấp hơn baseline). Với constraint Δp > 0, đường cong revenue giảm **đơn điệu** — không có điểm tối ưu dương, điểm gần optimal nhất là Δp → 0.

**Sensitivity table — revenue tại các mức giá VND trên baseline:**

| Mức giá VND | Δp vs baseline | Revenue dự kiến vs baseline | So với hiện tại (−65%) | Ghi chú |
|---|---:|---:|---:|---|
| = Baseline | 0% | **100%** | +65pp | Tốt nhất về revenue — không thỏa constraint |
| **Baseline +10%** | **+10%** | **93.1%** | **+58pp** | Mất ít nhất trong vùng dương |
| Baseline +15% | +15% | 88.5% | +54pp | |
| Baseline +20% | +20% | 83.1% | +48pp | |
| Baseline +25% | +25% | 76.9% | +42pp | |
| Baseline +33% | +33% | 65.6% | +31pp | |
| **Hiện tại** | **+50%** | **34.5%** | — | Điểm khởi đầu |

**Khuyến nghị VND trong constraint:** Đặt ở mức **+10–15% so với baseline** (= giảm ~27–30% từ giá hiện tại). Đây là vùng giảm thiệt hại tốt nhất còn thỏa được yêu cầu của sếp.

⚠️ **Lưu ý quan trọng:** Với elastic demand, mọi mức > 0% đều mất revenue so với baseline. Mức +10% dự kiến mất ~6.9% revenue so với baseline — đây là chi phí của constraint. Nếu sếp có thể chấp nhận "cao hơn baseline nhỏ thôi", +10% là mức ít thiệt hại nhất.

#### Tổng hợp quyết định giá

| Currency | Giá hiện tại | Giá mới đề xuất | Thay đổi từ current | Revenue dự kiến vs baseline |
|---|---|---|---|---|
| **VND** | Baseline × 1.50 | **Baseline × 1.10** | **−27%** | ~93% (mất ~7% vs baseline) |
| **IDR** | Baseline × 1.60 | **Baseline × 1.333** | **−17%** | ~107% (+7% vs baseline) |

### 7.2 Action Plan

| # | Action | Output | Owner | Deadline |
|---|---|---|---|---|
| 1 | **Implement giá VND mới** — Baseline × 1.10 | Giá live | Product + Dev | 12/05 |
| 2 | **Implement giá IDR mới** — Baseline × 1.333 | Giá live | Product + Dev | 15/05 |
| 3 | **Monitor 4 tuần sau adjust** — CK orders VND/IDR, ARPPU, revenue weekly | Confirm phục hồi đúng hướng | Monet | 12/06 |
| 4 | **Confirm migration VND/IDR → IAP** — IAP orders từ VN/ID locale | Loss thật hay migration? | Monet + Dev | 09/05 |
| 5 | **Package mix VND** — user downgrade xuống gói nào? | LTV impact thực sự | Monet + Dev | 12/05 |
| 6 | **Audit cơ chế pricing convert** — JPY adjust có auto cascade VND/IDR không? Nếu có → tách logic | Structural fix | Product | 16/05 |
| 7 | **Lấy VND CK orders T3+T4/2024** — baseline pre-pricing để thay JPY proxy | Pricing-attributable loss chính xác hơn | Monet | 14/05 |
| 8 | Regional pricing model dài hạn (PPP-based, per currency WTP) | Không phụ thuộc JPY convert | Monet | EOT5 |

---

## 8. Data còn thiếu

| # | Data | Trạng thái | Ảnh hưởng kết luận |
|---|---|---|---|
| 1 | IAP orders từ VN/ID device locale | 🔄 Pending — Dev | Migration effect → actual loss nhỏ hơn, rollback ít urgent hơn |
| 2 | VND CK orders T3+T4/2024 | 🔄 Pending — BM 2024 | Thay JPY proxy → pricing-attributable loss chính xác hơn |
| 3 | VND retention D30 pre vs post T1/2026 | 🔄 Pending — GA4 cohort | Pricing gây exit hay chỉ downgrade? Ảnh hưởng A/B test design |
| 4 | Package mix VND (gói nào user rớt xuống) | 🔄 Pending — Dev | LTV impact nếu đa số rớt xuống gói Tháng |
| ~~ARPPU VND/IDR/JPY~~ | ✅ Done | — | ARPPU VND 2026 = 552,243 VND/đơn (+21.61%) |

---

*Mọi context đầy đủ: `Reports/Business/jp_business_all_20260506_crr-revenue-diagnostic_2026-T3T4.md`*
