# Paid Ads Report: Tháng 3/2026

**Report Date:** 07/04/2026
**Period:** 01/03/2026 — 31/03/2026
**So sánh với:** T2/2026 (liền kỳ) + T3/2025 (cùng kỳ năm trước) + KPI Target T3/2026
**Nguồn dữ liệu:** `Raw Data/Paid Ads Data/2025/ua_paid_ads_*.xlsx`, `Project Information/kpi-targets-2026.md`
**Sản phẩm:** Mazii (MA)
**Phân tích bởi:** UA Paid Ads Specialist

---

## 1. Executive Summary

### Tổng quan toàn hệ thống

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY | Target T3 | vs Target |
|--------|---------|---------|-------|---------|-------|-----------|-----------|
| **ME Ads (Spend ads)** | 219.9M | 209.4M | **+5.0%** | 830.4M | -73.5% | 242.4M | **-9.3%** (under-spend) |
| **Install (từ ads)** | 50,244 | 49,408 | **+1.7%** | 279,018 | -82.0% | 54,757 | **-8.2%** ⚠️ |
| **CPI ads** | 4,377 | 4,238 | **+3.3%** | 2,976 | +47.1% | 4,428 | **-1.2%** ✅ |

**Nhận định:**
- **vs Target:** CPI ads 4,377 **đạt target** 4,428 (-1.2%). Tuy nhiên install 50,244 **thấp hơn target** 54,757 (-8.2%) — do under-spend: chi 219.9M vs target 242.4M (-9.3%). Nếu chi đủ budget → install có thể đạt target.
- **MoM:** Spend tăng 5% nhưng install chỉ tăng 1.7% → CPI tăng 3.3%. Hiệu quả giảm nhẹ.
- **YoY:** Spend giảm 73.5% (chiến lược 2026 cắt giảm ads budget, tăng booking/branding). CPI tăng 47.1% — phù hợp trend eCPM tăng hàng năm + budget nhỏ hơn = ít flexibility bidding.

### Vấn đề chính theo thị trường

| Thị trường | ME Ads T3 | Target ME Ads | vs Target | CPI Ads | Target CPI Ads | vs Target | Vấn đề chính | Giải pháp |
|------------|----------|---------------|-----------|---------|---------------|-----------|-------------|-----------|
| **JP** | 107.9M | 135.0M | -20.1% | 8,188 | 8,853 | **-7.5%** ✅ | FB JP CPI 14,737. Under-spend 27M | Kill FB JP, shift budget sang ASA/Google |
| **TW** | 64.9M | 51.3M | +26.5% ⚠️ | 9,803 | 12,000 | **-18.3%** ✅ | Over-spend 13.6M. ASA TW CPI tăng 87% MoM | Review ASA TW keyword bids |
| **ID** | 24.6M | 28.9M | -14.9% | 1,105 | 1,050 | **+5.2%** ⚠️ | CPI vượt nhẹ target. FB ID install giảm 76% | Monitor Google ID, review FB ID |
| **VN** | 12.1M | 13.0M | -6.9% | 1,695 | 1,928 | **-12.1%** ✅ | Không vấn đề lớn | Scale nhẹ Google VN |

---

## 2. Báo cáo theo thị trường

### JP — Spend: 107.9M (49.1% tổng)

#### Tổng quan

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY | Target T3 | vs Target |
|--------|---------|---------|-------|---------|-------|-----------|-----------|
| ME Ads | 107.9M | 101.8M | +6.0% | 242.6M | -55.5% | 135.0M | -20.1% (under-spend) |
| Install Ads | 13,174 | 12,434 | +6.0% | 39,401 | -66.6% | 15,249 | -13.6% ⚠️ |
| CPI Ads | 8,188 | 8,188 | **0%** | 6,157 | +33.0% | 8,853 | **-7.5%** ✅ |

CPI JP đạt target (-7.5%). Install thấp hơn target 13.6% do under-spend (chi 107.9M vs target 135M). YoY CPI tăng 33% phù hợp trend CPI tăng hàng năm tại JP.

#### Spend/CPI/Install theo Network

| Network | Spend | Install | CPI | CPI MoM | Đánh giá |
|---------|-------|---------|-----|---------|----------|
| ASA | 52.7M | 6,204 | 8,487 | -5.7% (vs 8,999) | ✅ Cải thiện |
| Google | 49.7M | 6,595 | 7,534 | +9.6% (vs 6,877) | ⚠️ Tăng nhẹ |
| Facebook | 5.5M | 375 | 14,737 | +17.2% (vs 12,574) | 🔴 CPI cực cao |

#### Root Cause & Action

- **Vấn đề:** Facebook JP CPI 14,737 — gấp đôi benchmark JP (Google 7,534, ASA 8,487). Chỉ 375 install với 5.5M spend.
- **YoY context:** T3/2025 Facebook JP CPI 43,500 → T3/2026 CPI 14,737 — thực ra CẢI THIỆN so với năm trước. Nhưng volume quá nhỏ (375 vs 210 cùng kỳ) nên CPI vẫn cao do thiếu data cho algorithm optimize.
- **Nguyên nhân:** Volume quá nhỏ → Facebook algorithm không đủ data optimize → CPI cao. Đây là vấn đề structural, không phải creative.
- **Action:**
  - **Option A:** Kill FB JP → tiết kiệm 5.5M/tháng, shift sang ASA/Google JP
  - **Option B:** Tăng budget FB JP lên 15-20M để cho algorithm đủ data → nếu CPI vẫn >12K sau 2 tuần → kill
  - Recommend Option A vì history cho thấy FB JP luôn CPI cao (43K năm trước, 14.7K năm nay)

---

### TW — Spend: 64.9M (29.5% tổng)

#### Tổng quan

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY | Target T3 | vs Target |
|--------|---------|---------|-------|---------|-------|-----------|-----------|
| ME Ads | 64.9M | 54.5M | +19.1% | 292.7M | -77.8% | 51.3M | **+26.5%** (over-spend) ⚠️ |
| Install Ads | 6,624 | 6,385 | +3.7% | 28,199 | -76.5% | 4,276 | **+54.9%** ✅ |
| CPI Ads | 9,803 | 8,541 | **+14.8%** ⚠️ | 10,381 | -5.6% | 12,000 | **-18.3%** ✅ |

CPI TW thực ra **dưới target CPI ads 12,000** (-18.3%). Tuy nhiên **over-spend 26.5%** (chi 64.9M vs target 51.3M) — chi nhiều hơn plan nhưng CPI vẫn hiệu quả hơn kỳ vọng. Install vượt target 54.9% nhờ over-spend + CPI tốt hơn plan. MoM CPI tăng 14.8% cần theo dõi.

#### Spend/CPI/Install theo Network

| Network | Spend | Install | CPI | CPI MoM | Đánh giá |
|---------|-------|---------|-----|---------|----------|
| Facebook | 32.9M | 3,333 | 9,868 | +3.9% (vs 9,493) | ⚠️ Tăng nhẹ, chiếm 51% budget |
| ASA | 19.4M | 1,461 | 13,256 | **+87.1%** (vs 7,087) | 🔴 Tăng đột ngột |
| Google | 12.7M | 1,830 | 6,928 | -6.8% (vs 7,434) | ✅ Kênh hiệu quả nhất TW |

#### Funnel Decomposition — ASA TW (bottleneck)

| Metric | T3 | T2 | Δ |
|--------|----|----|---|
| Spend | 19.4M | 6.9M | **+180.7%** |
| Install | 1,461 | 974 | +50.0% |
| CPI | 13,256 | 7,087 | **+87.1%** |

Spend ASA TW tăng 180% nhưng install chỉ tăng 50% → CPI tăng 87%. Có thể do bid tăng mạnh hoặc mở rộng keyword đắt.

#### Root Cause & Action

- **Vấn đề:** ASA TW CPI tăng từ 7,087 → 13,256 (+87%) trong 1 tháng. Đây là driver chính kéo CPI TW vượt target.
- **Nguyên nhân có thể:** (1) Tăng bid/budget ASA TW quá aggressive, (2) Mở rộng keyword generic đắt, (3) Competition tăng (mùa JLPT warm-up)
- **Action:**
  - Review keyword bids ASA TW — kill keywords CPI >15K
  - Giảm ASA TW budget về mức T2 (~7M) nếu không xác định được keyword group hiệu quả
  - Shift budget sang Google TW (CPI 6,928, đang hiệu quả nhất)
  - Cần keyword-level report từ ASA dashboard để chẩn đoán chính xác

---

### ID — Spend: 24.6M (11.2% tổng)

#### Tổng quan

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY | Target T3 | vs Target |
|--------|---------|---------|-------|---------|-------|-----------|-----------|
| ME Ads | 24.6M | 29.5M | -16.6% | 89.3M | -72.4% | 28.9M | -14.9% (under-spend) |
| Install Ads | 22,282 | 23,108 | -3.6% | 119,860 | -81.4% | 27,539 | -19.1% ⚠️ |
| CPI Ads | 1,105 | 1,277 | **-13.5%** ✅ | 745 | +48.3% | 1,050 | **+5.2%** ⚠️ |

CPI ID vượt nhẹ target CPI ads 1,050 (+5.2%). Install thấp hơn target 19.1% do under-spend. YoY CPI tăng 48.3% — trend CPI tăng rõ ở ID.

#### Spend/CPI/Install theo Network

| Network | Spend | Install | CPI | CPI MoM | Đánh giá |
|---------|-------|---------|-----|---------|----------|
| Google | 20.1M | 20,307 | 991 | +19.8% (vs 827) | ⚠️ Tăng nhưng vẫn rẻ |
| Facebook | 3.2M | 1,326 | 2,450 | +67.5% (vs 1,463) | ⚠️ CPI tăng mạnh MoM |
| TikTok | 1.2M | 647 | 1,928 | New | 🆕 Monitor |
| ASA | 0 | 2 | — | — | Gần như không chạy |

#### Root Cause & Action

- **Vấn đề:** Facebook ID CPI tăng 67.5% MoM (1,463 → 2,450) và install giảm 76% (5,554 → 1,326). Budget giảm từ 8.1M → 3.2M nhưng CPI vẫn tăng.
- **YoY context:** FB ID T3/2025 CPI 934 → T3/2026 CPI 2,450 — tăng 162%. Trend xấu.
- **Google ID:** CPI 991, vẫn tốt. Chiếm 91% install ID. Kênh chủ lực.
- **Action:**
  - Google ID: đang carry toàn market. CPI tăng nhẹ (827→991) có thể do scale. Monitor, nếu CPI vượt 1,200 → review targeting
  - TikTok ID: CPI 1,928 mới 1 tháng, 647 install. Tiếp tục monitor 2 tuần
  - Facebook ID: CPI trend xấu YoY. Nếu T4 CPI vẫn >2,000 → cân nhắc giảm/kill

---

### VN — Spend: 12.1M (5.5% tổng)

#### Tổng quan

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY | Target T3 | vs Target |
|--------|---------|---------|-------|---------|-------|-----------|-----------|
| ME Ads | 12.1M | 11.0M | +10.3% | 46.2M | -73.8% | 13.0M | -6.9% (under-spend nhẹ) |
| Install Ads | 7,128 | 6,016 | +18.5% | 34,400 | -79.3% | 6,744 | **+5.7%** ✅ |
| CPI Ads | 1,695 | 1,821 | **-6.9%** ✅ | 1,342 | +26.3% | 1,928 | **-12.1%** ✅ |

VN đạt target cả CPI (-12.1%) lẫn install (+5.7%) dù under-spend nhẹ. Thị trường hiệu quả nhất vs plan.

#### Spend/CPI/Install theo Network

| Network | Spend | Install | CPI | CPI MoM | Đánh giá |
|---------|-------|---------|-----|---------|----------|
| ASA | 9.0M | 4,062 | 2,227 | -13.4% (vs 2,573) | ✅ Cải thiện |
| Google | 3.0M | 3,066 | 992 | -1.4% (vs 1,006) | ✅ Ổn định, rẻ |

VN chỉ chạy 2 kênh (ASA + Google), không chạy Facebook và TikTok.

#### Root Cause & Action

- **Không có vấn đề.** Cả 2 kênh CPI giảm MoM, dưới target.
- **Cơ hội:** Budget VN rất nhỏ (12.1M = 5.5% tổng). CPI thấp → scale room. Nhưng VN organic chiếm 75% user (KB) → paid ads đóng vai trò bổ trợ, không phải chủ lực.
- **YoY:** T3/2025 VN spend 46.2M (gấp 3.8x hiện tại) với CPI 1,342. Nếu tăng budget lại → CPI có thể tăng do diminishing returns.
- **Action:** Tăng nhẹ budget Google VN (CPI 992) 20-30%. Không cần hành động khẩn cấp.

---

## 3. Keyword Performance (Apple Search Ads)

*Data hiện tại chỉ có aggregate level — không có keyword breakdown. Đặc biệt cần keyword report ASA TW để chẩn đoán CPI tăng 87%.*

**Cần từ anh:** Export Search Terms report từ ASA cho TW, JP, VN.

---

## 4. Action Plan tổng hợp

### Kill List

| # | Market | Target | Lý do | Tiết kiệm |
|---|--------|--------|-------|-----------|
| 1 | JP | Facebook JP campaigns | CPI 14,737, chỉ 375 install, history luôn CPI cao | ~5.5M/tháng |

### Scale List

| # | Market | Target | CPI hiện tại | Đề xuất |
|---|--------|--------|-------------|---------|
| 1 | VN | Google VN | 992 | Tăng 20-30% budget |
| 2 | ID | TikTok ID | 1,928 | Tăng nhẹ nếu CPI ổn 2 tuần nữa |

### A/B Test Plan

| # | Market | Test | Hypothesis | Metric | Duration |
|---|--------|------|-----------|--------|----------|
| 1 | TW | ASA keyword bid reduction | "Giảm bid keyword CPI >15K sẽ giảm blended CPI TW 15%+" | CPI, Install | 14 ngày |

### Budget Reallocation

| Market | Từ | Sang | Số tiền | Lý do |
|--------|-----|------|--------|-------|
| JP | Facebook (kill) | ASA + Google | 5.5M | CPI FB 14.7K vs ASA 8.5K / Google 7.5K |
| TW | ASA (giảm) | Google TW | 6-7M | ASA CPI 13.3K vs Google CPI 6.9K |

---

## 5. KPI Tracking

| Market | Metric | T3 Actual | Target T3 | vs Target | Ghi chú |
|--------|--------|-----------|-----------|-----------|---------|
| **Total** | CPI Ads | 4,377 | 4,428 | **-1.2%** ✅ | Đạt target CPI |
| | ME Ads | 219.9M | 242.4M | -9.3% | Under-spend → install thiếu |
| | Install Ads | 50,244 | 54,757 | -8.2% ⚠️ | Chi đủ budget → có thể đạt |
| **JP** | CPI Ads | 8,188 | 8,853 | -7.5% ✅ | Under-spend 20% → install thiếu 13.6% |
| **TW** | CPI Ads | 9,803 | 12,000 | -18.3% ✅ | Over-spend 26.5% nhưng CPI tốt hơn plan |
| **ID** | CPI Ads | 1,105 | 1,050 | +5.2% ⚠️ | Vượt nhẹ, under-spend 14.9% |
| **VN** | CPI Ads | 1,695 | 1,928 | -12.1% ✅ | Đạt cả CPI lẫn install |

**Tổng kết vs Target:** CPI ads đạt target ở 3/4 markets (JP ✅, TW ✅, VN ✅). ID vượt nhẹ +5.2%. Vấn đề chính không phải CPI mà là **under-spend** — chi ít hơn plan nên install thấp hơn target. Nếu chi đúng plan 242.4M (thêm 22.5M) với cùng CPI → ước tính thêm ~5,100 install → đạt target.

---

*Report này chưa qua The Evil phản biện. Gọi "the evil phản biện report paid ads" để review trước khi trình.*
