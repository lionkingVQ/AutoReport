# BÁO CÁO LEADER MKT — VIETNAM T1+T2 2026

| Hạng mục | Thông tin |
|---|---|
| Ngày báo cáo | 2026-04-19 |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Phân tích bởi | Leader MKT skill |
| Period so sánh | PoP: T11+T12/2025 (daily avg normalize, 61d vs 59d) · YoY: T1+T2/2025 |
| Nguồn dữ liệu | `bm_current_T1T2_2026.csv`, `bm_pop_T11T12_2025.csv`, `bm_yoy_T1T2_2025.csv`, Campaign KPI files, Social audit FB/TikTok VN |
| Scope | Re = Transfer + Web (loại Admob). Me/Re default = Me/Re_NoAdmob. Admob route Product Leader. |

---

## 1. Bảng số tổng

| Platform | Re (M VND) | Δ PoP (daily) | Δ YoY | Me/Re_NoAdmob | Net Profit (M) | LTV proxy (K/user) | Trọng số Δ Re tổng |
|---|---:|---:|---:|---:|---:|---:|---:|
| VN iOS | 383.6 | +3.8% 🟢 | +64.3% 🟢 | 17.85% | 293.9 | 15.3 | — |
| VN Adr | 186.4 | -10.2% 🔴 | +47.9% 🟢 | 36.88% ⚠️ | 103.1 | 8.2 | ~100% PoP drop (từ Admob -53%) |
| VN Web | 59.3 | -12.8% 🔴 | -48.2% 🔴 | 76.9% 🔴 | 13.7 | — | ~35% PoP drop tổng |
| **VN Tổng** | **629.3** | **-5.7%** | **+32.8%** | **29.2%** | **410.7** | **11.2** | — |

**Pattern judgment (3-dim cost eval):**
**Sản phẩm:** Mazii (MA)
- VN iOS: Me/Re ↑ nhẹ + Net ↑ + LTV ↑ = Growth profitable
- VN Adr: Me/Re ↑ mạnh (22.7% → 36.9%) + Net ↓ = Kém hiệu quả chi phí
- VN Web: Me/Re ↑ rất mạnh (21.7% → 76.9%) + Net ↓ = Pending verify ME allocation

**Admob status (caveat, route Product):** -55.5% PoP all-platform (iOS -57.1%, Adr -53.5%) — systemic.

---

## 2. Executive Summary

### VN iOS

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Admob -57.1% PoP kéo Re tổng chỉ +3.8% dù NoAdmob +14.9% | H1: UA throttle → impression pool shrink (User Ads -31% PoP); H2: ad yield/placement; H3: seasonal CPM drop | Kiểm tra Admob impression volume daily → nếu giảm ~30% = UA issue, nếu flat = Product yield issue. Route theo kết quả | Admob ≥60% PoP baseline by T5 |
| P2 | Số đơn -6.7% PoP + User -9.6% PoP (momentum slow dù YoY +56%) | Nhả vía hiệu quả nhưng không expand base. UA iOS throttled (CPI -27.6% PoP) | Apply Nhả vía concept theo event-trigger (post-JLPT T5-T12 + Tết), không always-on → giữ timing psychology | Số đơn daily iOS +10% vs T3 baseline trong 2 tháng |

### VN Android

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Admob -53.5% PoP là culprit duy nhất của Re drop (Re NoAdmob +2.4% PoP flat) | Giống iOS — cần check impression volume trước route Product | Tương tự iOS: check Admob impression delta | Admob ≥60% PoP baseline by T5 |
| P2 | Me/Re_NoAdmob nhảy 22.7% → 36.9% do ME +60.7% PoP, NoAdmob Re flat | Campaign ME Booking 33.9M + Branding 8.3M dồn Android audience, concept "tái định vị" không resonate với segment price-sensitive | Audit ME allocation Adr vs platform Re contribution. Nếu ME Android proportional Re share → accept spend. Nếu không → reallocate | Me/Re_NoAdmob Adr ≤25% by T5 |
| P3 | TikTok Ads Adr CPI 55K (48 conv / 2.6M spend) vs Adr benchmark 992 | Creative mismatch audience, không optimize | Kill TikTok creative hiện tại, test angle Nhả vía/Tết winning | CPI Android ≤2,000 by T4, save ≥2M/tháng |

### VN Web

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Me/Re 76.9% (vs YoY 16.15%) — ME 45.6M dồn Web mà Re chỉ 59.3M | H1: Accounting — ME Booking/Branding dồn Web column theo rule nào? H2: Strategic — Web là branding platform 2026 plan | Verify ME allocation logic qua BM raw + KB strategy. Nếu accounting issue → reallocate. Nếu strategic → Me/Re Web không phải metric judge | Me/Re Web ≤30% sau fix accounting, hoặc justify ≥70% nếu branding strategy |
| P2 | Số đơn -21.9% PoP, -50.4% YoY; FO -35.5% YoY | Organic discovery suy giảm — SEO ranking drop hoặc content strategy 2026 không invest Web | Reactivate SEO + content strategy Web. Alternative: accept Web decline, reallocate 45.6M ME sang Adr CRM | FO ≥100K/2 tháng by T6 (+35% vs T1T2 2026) |

### VN Tổng

| Priority | Vấn đề | Root cause (ước đoán) | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | PoP daily -5.7% dù YoY +32.8% | Admob systemic drop (all platform) + Web volume shrink. Campaign không expand user base. | (a) Resolve Admob route + (b) Event-trigger campaign strategy + (c) Web ME allocation verify | Re daily ≥6.5M T3+T4 (≥ T1T2 baseline) |

---

## 3. Detail Report

### VN iOS

#### 1. Bảng số liệu

| Metric | T1T2 2026 | T11T12 2025 | T1T2 2025 | Δ PoP (daily) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re (Tổng) | 383.6M | 382.2M | 233.5M | +3.8% 🟢 | +64.3% 🟢 |
| Re_NoAdmob | 357.7M | 321.8M | 179.0M | +14.9% 🟢 | +99.9% 🟢 |
| IAP | 42.6M | 39.2M | 47.2M | +8.7% | -9.8% |
| Mobile (Transfer) | 315.1M | 282.6M | 131.7M | +11.5% 🟢 | +139.2% 🟢 |
| Admob | 25.9M | 60.5M | 54.6M | -57.1% 🔴 | -52.5% 🔴 |
| Số đơn | 775 | 831 | 496 | -6.7% | +56.2% 🟢 |
| ARPPU | 461,546 | 387,192 | 360,809 | +19.2% 🟢 | +27.9% 🟢 |
| ME tổng | 63.8M | 56.1M | 28.0M | +13.8% | +127.8% |
| Me/Re_NoAdmob | 17.85% | 17.43% | 15.66% | +0.4pts | +2.2pts |
| User tổng | 23,391 | 25,873 | 30,202 | -9.6% ⚠️ | -22.6% |
| Returning User (re-install) | 12,109 | 12,814 | 14,145 | -5.5% | -14.4% |
| User Ads | 6,493 | 9,429 | 5,782 | -31.1% | +12.3% |
| User Organic | 16,898 | 16,444 | 24,420 | +2.8% | -30.8% |
| CPI Ads | 2,677 | 3,699 | 1,575 | -27.6% | +70.0% |

#### 2. Actions đã triển khai T1+T2

| Action | Triển khai | Period | Kết quả đo được | Ghi chú |
|---|---|---|---|---|
| Campaign Better Me | Multi-channel (social + inapp) | 05-20/01 | VN Orders 60, Re ~27.3M; Engage vượt plan 178% | Re hụt plan 28.5% |
| Campaign Nhả vía đỗ đạt | Multi-channel | 21-31/01 | VN Orders 123, Re ~73.6M, ARPPU 478K; Engage vượt 191% | Re hụt plan 36%, ARPPU đạt |
| Campaign Tết Minicamp | Multi-channel | 10-26/02 | VN Re ~120.6M (partial, file KPI còn #REF!) | Cần team Campaign chốt số cuối |
| UA iOS paid spend throttle | Budget reallocate Android | T1T2 | User Ads iOS -31.1% PoP, CPI -27.6% | Intentional shift |

#### 3. Yếu tố chính gây thay đổi + trọng số

| Yếu tố | Δ metric | Trọng số | Note ngắn |
|---|---|---:|---|
| ARPPU +19.2% PoP | Re NoAdmob +14.9% | ~70% | Campaign Nhả vía target post-JLPT high-intent |
| Số đơn -6.7% PoP | Re NoAdmob offset | ~-30% | User Ads throttle + volume shrink |
| Admob -57.1% PoP | Re tổng drag | ~-12pts gap vs NoAdmob | Systemic (cả Adr), route Product |

#### 4. Next Steps

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Check Admob impression volume daily T1T2 vs T11T12 trước route Product | Xác định Admob drop là derivative UA hay systemic yield | Admob iOS | Verify by T4 week 3 | UA Leader check first, rồi Product |
| P2 | Apply Nhả vía concept event-trigger (pre/post JLPT T5, T7, T11 + Tết cycle) | ARPPU +19% xác nhận segment convert; always-on risk Cobra effect | Số đơn iOS + ARPPU | Số đơn daily +10% vs T3 baseline trong 2 tháng (đo T5 end) | Performance Leader |
| P3 | Expand UA iOS budget nếu Admob recovery + campaign event-trigger validated | User Ads iOS -31% PoP + CPI -27.6% cho thấy budget capacity còn | User Ads iOS | User Ads iOS ≥9K/period by T6 | UA Leader |

### VN Android

#### 1. Bảng số liệu

| Metric | T1T2 2026 | T11T12 2025 | T1T2 2025 | Δ PoP (daily) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re (Tổng) | 186.4M | 214.5M | 126.1M | -10.2% 🔴 | +47.9% 🟢 |
| Re_NoAdmob | 163.4M | 164.9M | 98.5M | +2.4% | +65.8% 🟢 |
| IAP | 8.2M | 10.8M | 18.4M | -23.6% | -55.1% 🔴 |
| Mobile (Transfer) | 155.1M | 154.2M | 80.2M | +0.6% | +93.5% 🟢 |
| Admob | 23.0M | 49.6M | 27.5M | -53.5% 🔴 | -16.3% |
| Số đơn | 339 | 399 | 257 | -15.0% | +31.9% 🟢 |
| ARPPU | 481,903 | 413,355 | 383,431 | +16.6% 🟢 | +25.7% 🟢 |
| ME tổng | 60.3M | 37.5M | 26.7M | +60.7% 🔴 | +125.8% |
| Me/Re_NoAdmob | 36.88% 🔴 | 22.73% | 27.08% | +14.2pts | +9.8pts |
| User tổng | 19,836 | 20,558 | 23,279 | -3.5% | -14.8% |
| Returning User | 10,627 | 11,109 | 11,798 | -4.3% | -9.9% |
| User Ads | 5,989 | 6,217 | 9,083 | -3.7% | -34.1% 🔴 |
| User Organic | 13,847 | 14,341 | 14,196 | -3.4% | -2.5% |
| CPI Ads | 992 | 977 | 790 | +1.5% | +25.6% |

#### 2. Actions đã triển khai T1+T2

| Action | Triển khai | Period | Kết quả đo được | Ghi chú |
|---|---|---|---|---|
| 3 campaigns (Better Me + Nhả vía + Tết) | Branding + Booking spend | 05/01-26/02 | ME Booking 33.9M + Branding 8.3M (vs PoP 4.4M + 10.4M) | Spend tăng 5.7x PoP, ROI thấp |
| TikTok Ads Android | Spend 2.6M | T1T2 | 48 conversion, CPI 55K | CPI 55x vs Adr benchmark 992 |
| FB + GG Ads Android | Spend FB 5.4M + GG 5.9M | T1T2 | Conversion 4,124 + 5,989; CPI FB 1,305 / GG 992 | Baseline efficient |

#### 3. Yếu tố chính gây thay đổi + trọng số

| Yếu tố | Δ metric | Trọng số | Note ngắn |
|---|---|---:|---|
| Admob -53.5% PoP | Re tổng -10.2% PoP | ~100% của Re drop | Delta -26.5M ≈ Re total drop 28M |
| ME Booking +253% YoY, Branding +5% | Me/Re_NoAdmob leap | ~80% của Me/Re spike | Campaign branding dominate spend |
| TikTok Ads CPI 55K | CPI blended drag | ~19% spend ra 0.8% conv | Creative inefficient |

#### 4. Next Steps

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Kill TikTok Ads Android creative, test angle campaign winning | CPI 55K vs 992 benchmark — save 2.6M/tháng | CPI Android + User Ads | CPI ≤2,000 by T4; save ≥2M/tháng | UA Leader |
| P2 | Audit ME Booking/Branding allocation Android | Verify campaign spend proportional platform Re contribution | Me/Re_NoAdmob Adr | ≤25% by T5 | Social Leader + MKT Ops |
| P3 | Admob hypothesis check (cùng iOS) | Systemic drop có thể là derivative UA throttle | Admob Adr | ≥60% PoP baseline by T5 | UA Leader → Product |

### VN Web

#### 1. Bảng số liệu

| Metric | T1T2 2026 | T11T12 2025 | T1T2 2025 | Δ PoP (daily) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re (Web) | 59.3M | 70.3M | 114.4M | -12.8% 🔴 | -48.2% 🔴 |
| Số đơn | 118 | 151 | 238 | -21.9% | -50.4% 🔴 |
| ARPPU | 502,143 | 465,277 | 480,524 | +7.9% | +4.5% |
| FO (First Open) | 74,670 | 91,588 | 115,724 | -18.5% | -35.5% 🔴 |
| ME tổng | 45.6M | 15.3M | 18.5M | +198.6% 🔴 | +146.9% |
| Me/Re | 76.9% 🔴 | 21.7% | 16.2% | +55.2pts | +60.8pts |

#### 2. Actions đã triển khai T1+T2

| Action | Triển khai | Period | Kết quả đo được | Ghi chú |
|---|---|---|---|---|
| ME Booking + Branding allocate Web | Accounting system | T1T2 | ME Booking 33.9M + Branding 8.3M trong Web column | Rule allocation chưa verify |
| Campaign T1T2 không có CTA Web | — | T1T2 | Web traffic không receive campaign driver | Campaign focus app, không Web |

#### 3. Yếu tố chính gây thay đổi + trọng số

| Yếu tố | Δ metric | Trọng số | Note ngắn |
|---|---|---:|---|
| FO -35.5% YoY | Số đơn drag volume | ~80% của Re drop | Organic Web discovery suy giảm |
| ARPPU flat (+4.5% YoY) | Không bù volume | ~0% | ARPPU không phải cause |
| ME allocation +198.6% PoP | Me/Re spike | Chủ cause Me/Re | Pending verify accounting |

#### 4. Next Steps

| Priority | Action | Lý do (1 câu) | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Verify ME Booking/Branding allocation logic (BM raw + KB strategy) | Nếu accounting → reallocate; nếu strategic → Me/Re Web không phải metric judge | Me/Re Web | Quyết định by T4 week 2 | MKT Ops |
| P2 | Nếu SEO issue → reactivate content/keyword strategy; nếu strategic exit → reallocate ME Web 45.6M sang Adr CRM | FO -35% YoY signal organic discovery suy giảm | FO + Số đơn Web | FO ≥100K/2 tháng by T6, hoặc ME Web → 0 by T5 | Performance Leader + MKT Ops |

---

## 4. Note

### Phương pháp phân tích (đã thực hiện trong đầu)

- Đã check correlation Paid Ads spend × User Organic T1T2 VN → không detect cannibalization rõ
- Đã normalize PoP daily avg: T1T2 59d vs T11T12 61d
- Đã apply 3-dimension cost eval: iOS = Growth profitable; Adr = Cost inefficient; Web = Pending verify
- Đã cross-check paying user math: Số đơn iOS YoY +56% (install-to-pay CR cải thiện), PoP -6.7% (momentum slow)
- Đã verify Campaign impact vs seasonality: ARPPU +19% PoP không thể 100% attribute Nhả vía (T1T2 2025 cùng seasonal pattern, ARPPU 361K)
- Đã check Admob systemic hypothesis: cả iOS + Adr drop đồng bộ 55% → 3 hypothesis (UA throttle / yield / CPM seasonal)

### Caveats

- **Campaign Tết Minicamp:** File KPI còn #REF!, VN Re ghi nhận ~120.6M (partial). Cần team Campaign chốt.
- **ASO iOS VN Jan 2026:** File standalone không có (chỉ Feb). Nếu cần deep-dive organic T1 → yêu cầu UA Leader bổ sung.
- **ME Web allocation:** Rule allocation chưa verify, Me/Re 77% có thể là accounting hoặc strategic — pending MKT Ops.
- **Admob root cause:** Chưa đặt test cheapest (impression volume check) trước khi route Product.

### Nguồn dữ liệu

- `Raw Data/_filtered/bm_current_T1T2_2026.csv`
- `Raw Data/_filtered/bm_pop_T11T12_2025.csv`
- `Raw Data/_filtered/bm_yoy_T1T2_2025.csv`
- `Raw Data/_filtered/paid_ads_2026-01_to_2026-02_VN.csv`
- `Raw Data/[Mazii] Campaign - New Year Help ___ Better Me.xlsx`
- `Raw Data/[Mazii] Campaign Nhả vía đỗ đạt 0126.xlsx`
- `Raw Data/[Mazii] Minicamp Tết Nguyên đán 2026.xlsx`
- `Raw Data/Social Data/Audited/audit_facebook_mazii.csv` + `audit_facebook_mazii_vn.csv` + `audit_tiktok_mazii_vn.csv`

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — report trình leadership, mọi lỗ hổng phải xử lý | Năng lực dùng: **Cả 2** (Broad Critic + Anti-Rationalization Lens) | Góc phản biện: Logic & Data, Blind Spots, Feasibility, Pre-mortem | Bỏ qua: Second-order (period report ngắn hạn, ưu tiên flaw trong kết luận hiện tại) | Ngày: 19/04/2026

### Tổng quan

- **Số lỗ hổng**: 3 Critical, 5 Major, 3 Minor
- **Đánh giá tổng thể**: **Weak** (5/10)
- **Tóm tắt 1 dòng**: Data extraction + structure đạt, nhưng nhiều kết luận rationalize từ correlation không control seasonality/cannibalization, recommendation thiếu alternative + falsifiability.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---:|------|
| 1 | Sequence Rule | ✓ | Observe → Analyze → Conclude order hợp lý |
| 2 | Evidence Chain | ✗ | Rec "Convert Nhả vía always-on" thiếu mechanism phân tách timing vs concept |
| 3 | Falsifiability | ✗ | Rec "SEO audit Web", "Product audit Admob" không nêu falsification condition cụ thể |
| 4 | Mechanism | ✗ | "Admob -55% systemic, route Product" không có hypothesis mechanism (policy? app update? placement?) |
| 5 | No Labels | ✓ | Không gán label market/platform |
| 6 | Alternative Paths | ✗ | Mỗi rec chỉ 1 option, không argue ngược |
| 7 | Non-Obvious | ✗ | "SEO audit", "kill TikTok CPI 55K", "audit Admob yield" — actions user đã nghĩ ra 30s đầu |

### Chi tiết phản biện

#### [CRITICAL] Campaign → ARPPU impact claim confound seasonality

- **Nguồn flag**: Logic & Data (correlation ≠ causation), Anti-Rationalization Nguyên tắc 2 (Evidence Chain)
- **Vấn đề**: Em claim "Nhả vía campaign drive iOS ARPPU +19.2% PoP" dựa trên overlap timing. Nhưng T1+T2 2026 trùng 2 driver seasonal độc lập: (1) JLPT kết quả cuối T12 → post-exam behavior, (2) Tết Âm lịch rơi vào T2/2026. T1+T2 2025 cũng có 2 driver này nhưng không có campaign Nhả vía, ARPPU 361K. Nếu ARPPU tự nhiên tăng theo brand organic growth YoY, Nhả vía attribution bị overclaim.
- **Tại sao nghiêm trọng**: Leadership có thể approve action "Convert Nhả vía thành always-on quarterly" dựa trên causal claim sai → Q3 2026 triển khai ngoài exam season sẽ flop.
- **Gợi ý**: (a) So sánh ARPPU **daily window non-campaign** (15 ngày trong 59) vs **campaign window** (44 ngày) để tách baseline; (b) YoY ARPPU T1T2 2025 = 361K (cũng có Tết + JLPT), T1T2 2026 = 462K → delta +28% YoY mixed giữa brand growth organic + campaign. Không thể attribute 100% cho campaign.

#### [CRITICAL] Cobra effect risk — 75% period có sales campaign

- **Nguồn flag**: Domain Fallacy 4.2 ("Discount = revenue"), Cognitive Bias (Cobra Effect), Feasibility
- **Vấn đề**: Better Me (05-20/01) + Nhả vía (21-31/01) + Tết Minicamp (10-26/02) = **44/59 ngày (75%) có campaign sales**. Users được trained "luôn có sale trong app" → willingness to pay full price giảm. Rec "Convert Nhả vía thành always-on quarterly" làm trầm trọng thêm Cobra effect.
- **Tại sao nghiêm trọng**: Volume short-term tăng nhưng long-term ARPPU baseline (non-sale) có thể đã shift xuống. Không check được vì báo cáo không compare price elasticity.
- **Gợi ý**: (a) Extract ARPPU trong 15 ngày không campaign (01-04/01 + 01-09/02 + 27-28/02) vs ARPPU 44 ngày campaign → nếu non-campaign ARPPU < 360K (YoY baseline) → Cobra đã kích; (b) Thay "always-on" bằng **event-triggered** (post-JLPT July, November + Tết) để giữ urgency; (c) Thêm falsification: "Nếu T4/2026 (không campaign) ARPPU < 380K → always-on hypothesis sai."

#### [CRITICAL] Admob -55% PoP: Route Product không có hypothesis mechanism

- **Nguồn flag**: Anti-Rationalization Nguyên tắc 4 (Mechanism), Blind Spots, Memory `feedback_exec_summary_structure`
- **Vấn đề**: Admob iOS -57.1%, Adr -53.5% đồng bộ → em đúng khi flag systemic. Nhưng route Product Leader chỉ nói "review ad placement/fill rate" — KHÔNG đặt hypothesis cụ thể. Memory explicit: "Route phải kèm lý do ước đoán, không chỉ flag cần drill-down."
- **Tại sao nghiêm trọng**: Product Leader có thể tốn 1-2 tuần investigate vòng vòng. Nếu root cause là data pipeline error thì không phải issue Product. Nếu là ad network policy change thì khác với app placement change.
- **Gợi ý**: Trước khi route, đặt **≥3 hypotheses** + **test cheapest trước**:
  - H1: App update T12/2025-T01/2026 changed ad placement → check release notes
  - H2: Ad network CPM seasonal drop (T1-T2 advertising budget thấp post-Christmas) → check eCPM trend
  - H3: User Ads iOS -31% PoP → impression pool shrink proportionally → Admob drop là **derivative** của UA throttle, không phải systemic yield issue
  - H3 đặc biệt quan trọng: nếu đúng, **Admob không cần action — action thực là UA acquisition recovery**.

#### [MAJOR] Me/Re Web 77% attribute "accounting issue" without verify

- **Nguồn flag**: Anti-Rationalization Nguyên tắc 4 (Mechanism), Data Hygiene 1.3
- **Vấn đề**: Em ghi "Cần verify ME Booking/Branding allocation" nhưng phần "Route + hypothesis" lại kết luận "accounting issue". Contradict — chưa verify mà đã kết luận.
- **Tại sao nghiêm trọng**: Nếu ME Booking/Branding **thật sự allocate cho Web** (vì Web là branding platform trong mkt plan 2026), không phải accounting issue mà là strategic choice. Routing sai → MKT Ops tốn thời gian verify, kết quả confirm "không có issue" → wasted effort.
- **Gợi ý**: Đọc `knowledge-base/strategy/` xem 2026 plan có mention Web branding focus không. Kiểm tra ME allocation logic trong script extract_bm_period hoặc BM xlsx raw. Verify trước khi route.

#### [MAJOR] Paying user interpretation chỉ 1 chiều

- **Nguồn flag**: Logic & Data (Fallacy 4.6 ARPU = thành công), Blind Spots
- **Vấn đề**: Em claim "iOS user chất lượng cải thiện" dựa trên ARPPU +28% YoY + User -22% YoY. Fact check: Số đơn iOS YoY 496 → 775 (**+56%**) → YoY interpretation đúng (install-to-pay CR tăng mạnh). Nhưng **PoP** paying user -6.7% (831 → 775) cùng với install -9.6% → **momentum giảm đồng thời cả funnel top và bottom**. Em không flag PoP slowing trong Exec Summary.
- **Tại sao nghiêm trọng**: YoY positive mask PoP negative. Leadership đọc chỉ thấy "+64% YoY" sẽ không biết T3+T4 có thể tiếp tục giảm nếu momentum không reverse.
- **Gợi ý**: Phân tách interpretation: **"YoY vững (install-to-pay CR tăng mạnh), PoP slowing cả install + paying user → cần Q2 momentum check."** Action: tracking iOS Số đơn daily T3-T4 vs T1T2 daily baseline.

#### [MAJOR] Returning User = re-install — interpretation mơ hồ

- **Nguồn flag**: Memory `feedback_reinstall_positive_signal`, `feedback_returning_user_definition`
- **Vấn đề**: Em flag RU iOS -14.4% YoY, Adr -9.9% YoY là signal âm với hypothesis "campaign reach existing user ít hơn". Nhưng re-install có **2 diễn giải ngược nhau**:
  - (a) Negative: Lapsed user không được reactivate (CRM lifecycle yếu)
  - (b) Positive: Current user không uninstall → không cần re-install (retention tốt hơn)
- Em chỉ ghi (a). Memory explicit: "Re-install là POSITIVE signal, không dùng từ 'ảo/inflate/noise'."
- **Gợi ý**: Check D7/D30 retention từ per-funnel-specialist (nếu data có). Nếu retention D30 T1T2 2026 ≥ T1T2 2025 → RU giảm = (b) positive. Nếu retention drop → (a) negative. Không attribute trước khi verify.

#### [MAJOR] Recommendations thiếu Alternative Paths

- **Nguồn flag**: Anti-Rationalization Nguyên tắc 6
- **Vấn đề**: Mỗi phương án cải thiện chỉ 1 option, không có counter-option. Ví dụ:
  - "Convert Nhả vía always-on" → alternative: "Giữ episodic, ramp cadence trong exam season (T6+T12)". Alternative mitigate Cobra effect — không được xét.
  - "Kill TikTok Ads Android" → alternative: "Audit creative trước khi kill — có thể creative flaw, không phải channel"
  - "SEO audit Web" → alternative: "Accept Web declining, reallocate ME Web 45M sang Adr CRM" (nếu Web strategic exit)
- **Gợi ý**: Mỗi rec ≥2 options với evidence FOR/AGAINST. Technique: argue ngược 5 phút sau khi draft.

#### [MAJOR] Falsification condition thiếu trong 3/6 recommendations

- **Nguồn flag**: Anti-Rationalization Nguyên tắc 3
- **Vấn đề**:
  - "SEO audit Web" — không nêu "nếu thấy X → SEO không phải cause"
  - "Product audit Admob" — "recovery 60%" là target success, nhưng không có disprove condition
  - "Verify ME allocation" — không có disprove
- **Gợi ý**: Mỗi rec thêm dòng "Falsification: Nếu [condition cụ thể] → rec này sai, switch sang [alternative]."

#### [MINOR] "Kill TikTok CPI 55K" — Non-Obvious fail

- **Nguồn flag**: Anti-Rationalization Nguyên tắc 7
- **Vấn đề**: CPI 55K vs 992 là obvious, UA Leader đã biết. Skill Leader MKT không add value nếu chỉ flag.
- **Gợi ý**: Add asymmetric insight — "TikTok VN organic post = 1 T1T2 vs 16 YoY; TikTok Ads Android creative theo concept nào? Nếu creative Ads đi ngược concept owned (kênh owned đang die, Ads vẫn run) → disconnection UA vs Social insight mà UA Leader chưa spot."

#### [MINOR] Daily PoP normalize — nhưng không note trong bảng BM

- **Nguồn flag**: Data Hygiene, Transparency
- **Vấn đề**: Em note "PoP dùng daily avg" ở header. Nhưng bảng BM cột "Δ PoP (daily)" có giá trị khác cột % tổng — reader dễ tưởng em compare total (59d vs 61d = sai period length).
- **Gợi ý**: Footer mỗi bảng BM ghi lại "PoP daily normalize: T1T2 59d vs T11T12 61d."

#### [MINOR] Tổng VN section không có "Phương án cải thiện"

- **Nguồn flag**: Exec Summary format memory (5 phần)
- **Vấn đề**: Section "VN Tổng" chỉ liệt kê số. Memory bắt buộc 5 phần đủ, kể cả market-level aggregate insight.
- **Gợi ý**: Hoặc bỏ section aggregate (vì per platform đã cover), hoặc thêm 1 dòng aggregate insight + action.

### Pre-mortem: 3 kịch bản thất bại

1. **Kịch bản #1: Always-on Nhả vía rollout Q3 2026 → ARPPU drop** (Xác suất: **Cao**)
   - Nguyên nhân: Nhả vía hiệu quả vì event-triggered (post-JLPT result anxiety drive purchase urgency). Always-on mất timing psychology + cannibalize willingness to pay. T6 2026 không có JLPT result milestone, sale message không resonate.
   - Dấu hiệu cảnh báo sớm: T4/2026 ARPPU (không campaign) < 380K (vs T1T2 baseline 462K và YoY baseline 361K); Số đơn T4 daily < 10

2. **Kịch bản #2: Product Leader investigate Admob 2 tuần → root cause là User Ads iOS drop (UA issue)** (Xác suất: **Trung bình**)
   - Nguyên nhân: Em không đặt hypothesis H3 (Admob drop = derivative của User Ads iOS -31% PoP). Product tốn 2 tuần check placement/fill rate rồi kết luận "không phải Product issue, route UA". Wasted cycle.
   - Dấu hiệu cảnh báo sớm: Check ngay Admob impression volume daily T1T2 vs T11T12 — nếu impression volume giảm ~30%, không phải eCPM giảm → UA issue; nếu impression flat nhưng eCPM giảm → Product issue

3. **Kịch bản #3: Leadership đọc "Re YoY +32%" → approve giữ nguyên strategy → Q2 momentum tiếp tục slow (PoP negative)** (Xác suất: **Trung bình**)
   - Nguyên nhân: Exec Summary highlight YoY positive (+64% iOS), PoP +3.8% nhẹ nhưng não leadership anchor YoY. PoP paying user -6.7% iOS + install -9.6% không được flag đủ mạnh trong Exec Summary.
   - Dấu hiệu cảnh báo sớm: T3/2026 Re iOS daily avg < 6.0M (vs T1T2 baseline 6.5M); User tổng T3 < 12K

### Kill Question

> **Nếu em loại Nhả vía attribution khỏi ARPPU +19.2% PoP (tính ARPPU iOS 15 ngày non-campaign window T1T2 2026), con số còn lại có >= ARPPU T1T2 2025 (361K) không? Nếu không → báo cáo đang overclaim campaign impact, toàn bộ rec "Convert Nhả vía always-on" phải re-evaluate.**
