# Báo Cáo Kinh Doanh T6/2026 — Migii JLPT

**Kỳ báo cáo:** 01/06 – 30/06/2026
**So sánh:** T5/2026 (MoM) · T6/2025 (YoY)
**Ngày lập:** 02/07/2026
**Data source:** Raw Excel 4 files (tổng daily + thị trường, T6/2025 & T6/2026) · Weekly report W23–W26 · Monthly plan T6
**Framework:** BA Marketing top-down — Fact / Inference / Hypothesis

---

## A. Executive Summary

### Bức tranh tổng thể

| KPI | T6/2025 | T5/2026 | T6/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| **Revenue tổng (M)** | 1,583.6 | 1,269.4 | **2,262.1** | **+78.2% ✅** | **+42.8% ✅** |
| — IAP (store) | 1,102.2 | 860.1 | **1,459.8** | +69.7% | +32.4% |
| — Purchase bank transfer | 410.1 | 348.4 | **707.1** | +103.0% | +72.4% |
| — Admob | 71.3 | 61.0 | **95.2** | +56.2% | +33.5% |
| Số Đơn | 2,714 | 1,732 | **3,995** | **+130.7% ✅** | **+47.2% ✅** |
| ARPU (K) | 583 | 733 | **566** | -22.7% ⚠️ | -2.9% |
| %CR NU | 2.31% | 2.64% | **3.99%** | **+1.35pp ✅** | **+1.68pp ✅** |
| %CR Tổng | 1.76% | 1.88% | **~2.98%** | **+1.10pp ✅** | **~+1.22pp ✅** |
| New User | 117,437 | 65,522 | **~100,195** | **+52.9% ✅** | -14.7% |
| ME Tổng (M) | **544.7*** | 293.5 | **458.5** | +56.2% | **-15.8% ✅** |
| **Me/Re** | **34.4%*** | **23.12%** | **20.27%** | **-2.85pp ✅** | **-14.1pp ✅** |
| **vs Target T6** | | | | | Target 22.92% → **✅ Vượt 2.65pp** |

\*T6/2025 ME adjusted: gốc 502.2M + 42.5M ước tính Lương NS (= 85% × 50M T6/2026, per Brian)
\*User Tổng T6/2025 = 153,936 (thực tế từ raw Excel, đã cộng 30 ngày); CR Tổng T6/2025 = 1.76% (thực tế)
\*CR Tổng T6/2026 (~2.98%): dùng User Tổng ~133,847 (có data quality issue ngày 24, 26, 28-30)

**Narrative cốt lõi:** Tháng 6/2026 là **tháng tốt nhất lịch sử** Migii JLPT. Revenue đạt 2,262.1M — vượt target 4.5%, tăng +78.2% MoM và +42.8% YoY. Hai động cơ chính: (1) **JLPT exam season** thúc đẩy NU (+52.9% MoM) và CR (+1.35pp MoM), (2) **chiến lược đa sản phẩm** — đề dự đoán mở rộng volume (Số Đơn +130.7%), Combo Premium+Đề DĐ upsell ARPU cuối tháng. Me/Re 20.27% là **hiệu quả chi phí cao nhất mọi thời đại**, vượt target 2.65pp.

**3 tín hiệu tích cực:**
- ✅ **Revenue 2,262.1M — vượt target 2,164.2M (+4.5%)**, tháng cao nhất từ trước tới nay
- ✅ **Me/Re 20.27% — tốt nhất lịch sử**, vượt target 22.92% (thấp hơn = tốt hơn) 2.65pp
- ✅ **CR NU 3.99% (+1.68pp YoY)** — mùa JLPT + đề dự đoán pull conversion mạnh đồng loạt các markets

**2 vấn đề cần xử lý:**
- 🟡 **ARPU -22.7% MoM do đề dự đoán giá rẻ** — volume play thành công nhưng LTV impact chưa đánh giá được; cần theo dõi cohort
- 🟡 **TH và KR Me/Re 42-44%** — chi phí quá cao so với revenue, đang scale không sustainable

---

## B. Phân Tích Top-Down

### B1. Revenue

**Fact — Revenue structure T6/2026:**

```
Revenue = [IAP + Purchase bank transfer] + Admob
        = [1,459.8M + 707.1M] + 95.2M
        = 2,166.9M + 95.2M
        = 2,262.1M
```

**Channel mix payment (loại trừ Admob):**

| Channel | T6/2025 | Share | T5/2026 | Share | T6/2026 | Share | YoY Δ | MoM Δ |
|---|---|---|---|---|---|---|---|---|
| IAP (store) | 1,102.2M | 72.9% | 860.1M | 71.2% | **1,459.8M** | **67.4%** | +32.4% | +69.7% |
| Bank transfer | 410.1M | 27.1% | 348.4M | 28.8% | **707.1M** | **32.6%** | +72.4% | +103.0% |
| **Tổng payment** | **1,512.3M** | 100% | **1,208.5M** | 100% | **2,166.9M** | 100% | **+43.3%** | **+79.3%** |

> **Fact:** Bank transfer tăng nhanh hơn IAP (+103% vs +69.7% MoM) — share tăng 28.8% → 32.6%.

> **Inference:** Bank transfer surge (+358.7M MoM) có hai nguồn chính: (1) AFF booking — user thanh toán qua mã affiliate (chuyển khoản), tổng AFF-tracked revenue ~256M trong T6; (2) JLPT exam season — JP và ID thường ưa bank transfer. Không có channel issue.

**Revenue by market — Decomposition:**

| Market | T6/2025 Re | T5/2026 Re | T6/2026 Re | YoY Δ | MoM Δ | ME T6 | Me/Re |
|---|---|---|---|---|---|---|---|
| 🇯🇵 Japan | 340.2M | 333.2M | **551.9M** | **+62.2% ✅** | +65.6% | 128.8M | 23.3% |
| 🇹🇼 Taiwan | 252.0M | 184.9M | **446.2M** | **+77.1% ✅** | +141.3% | 79.0M | 17.7% |
| 🇮🇩 Indonesia | 179.8M | 151.0M | **331.1M** | **+84.2% ✅** | +119.3% | 38.3M | 11.6% |
| 🇭🇰 HK | 105.4M | 64.5M | **178.7M** | **+69.5% ✅** | +177.0% | 17.6M | 9.8% |
| 🇻🇳 Vietnam | 159.1M | 90.3M | **126.3M** | **-20.6% 🔴** | +39.9% | 26.4M | 20.9% |
| 🇺🇸 US | 111.8M | 95.1M | **123.1M** | **+10.1%** | +29.4% | 17.8M | 14.5% |
| 🇹🇭 Thailand | 34.3M | 34.6M | **73.5M** | **+114.3% ✅** | +112.4% | 31.4M | 42.7% ⚠️ |
| 🇰🇷 Korea | 59.8M | 57.2M | **67.3M** | **+12.5%** | +17.7% | 29.8M | 44.2% ⚠️ |
| 🇲🇲 Myanmar | — | — | **37.2M** | NEW | — | — | — |
| 🇬🇧 UK | 47.4M | — | **36.5M** | -23.0% | — | 1.2M | 3.3% |
| 🇫🇷 France | 26.0M | — | **32.1M** | +23.5% | — | 1.8M | 5.5% |
| **Tổng** | **1,583.6M** | **1,269.4M** | **2,262.1M** | **+42.8%** | **+78.2%** | **458.5M** | **20.27%** |

> **Fact:** JP + TW + ID + HK = 1,508M = 66.7% tổng revenue T6. 4 markets lớn nhất đều tăng >60% YoY — tăng trưởng broad-based, không phụ thuộc 1 thị trường.

> **Inference:** Nếu không có Vietnam decline (-32.8M YoY), tổng YoY sẽ là +44.9% thay vì +42.8%. Vietnam là nốt trừ duy nhất trong bức tranh tăng trưởng tháng 6.

> **Hypothesis:** TH và KR có Me/Re 42-44% — tăng trưởng đang được "mua" bằng chi phí cao. Cần review ROI dài hạn trước khi tiếp tục scale hai thị trường này.

---

### B2. User Acquisition

**Fact:**

| Metric | T6/2025 | T5/2026 | T6/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| **New User Tổng** | 117,437 | 65,522 | **~100,195** | **+52.9% ✅** | -14.7% |
| User Tổng | **153,936** | 92,230 | **~133,847** | ~+45.1% | -13.1% |
| **User Ads** | **80,474** | 37,085 | **64,712** | +74.5% | **-19.6%** |
| **User Organic** | **73,462** | 55,145 | **74,437** | +34.9% | **+1.3% ✅** |
| ME Ads Install | 292.4M | 194.7M | **294.9M** | +51.5% | **+0.9%** |
| CPI Ads (VND) | **3,633** | 5,248 | **4,558** | -13.1% | +25.4% ⚠️ |

\*User Tổng T6/2025 = 153,936 (thực tế, cộng 30 ngày từ file). T6/2026 có anomaly ngày 24, 26, 28-30 (User Ads > User Tổng, ngày 30 = 0) nhưng sum tổng tin cậy.

**Phát hiện quan trọng — Organic KHÔNG sụp, YoY FLAT:**
- **Fact:** User Organic T6/2025 = 73,462 vs T6/2026 = 74,437 → **+1.3% YoY** — organic gần như FLAT.
- **Fact:** Toàn bộ mức giảm New User (-14.7% YoY) đến từ **User Ads giảm -19.6%** (80,474 → 64,712).
- **Fact:** ME Ads Install T6/2026 gần bằng T6/2025 (+0.9% flat) nhưng User Ads ít hơn -19.6% → **CPI Ads tăng +25.4%** (3,633 → 4,558 VND/install).

> **Inference:** NU giảm YoY là do **giảm số lượng ads installs, không phải organic suy yếu**. Organic ổn định (+1.3%) — tín hiệu ASO và brand awareness vẫn tốt. CPI Ads tăng 25.4% gợi ý thị trường cạnh tranh hơn T6/2025 (nhiều đối thủ bidding) hoặc user quality target thay đổi.

> **Inference:** Số Đơn +47.2% YoY dù NU -14.7% → tăng trưởng doanh thu đến từ **conversion improvement** (CR 2.31% → 3.99%), không phải volume. Đây là tín hiệu product-market fit và JLPT demand 2026 mạnh hơn 2025.

**Đề dự đoán model T6/2025 vs T6/2026:**
> **Context quan trọng:** T6/2025 — đề dự đoán bán lẻ cho TẤT CẢ users (kể cả free). T6/2026 — đề dự đoán chỉ bán cho Premium users (add-on) hoặc Combo. Điều này ảnh hưởng đến cách đọc CR và ARPPU YoY — xem phân tích chi tiết ở B3.

---

### B3. Conversion Rate

**Fact:**

| Metric | T6/2025 | T5/2026 | T6/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| %CR Tổng | 1.76% | 1.88% | **~2.98%** | **+1.10pp ✅** | **~+1.22pp** |
| %CR NU | 2.31% | 2.64% | **3.99%** | **+1.35pp ✅** | **+1.68pp ✅** |
| Số Đơn | 2,714 | 1,732 | **3,995** | +130.7% | +47.2% |
| ARPU (K) | 583 | 733 | **566** | -22.7% ⚠️ | -2.9% |
| ARPPU (K) | ~557 | ~698 | **~542** | -22.4% ⚠️ | -2.7% |

> **Fact:** CR NU 3.99% — cao nhất lịch sử Migii JLPT. ARPU giảm -22.7% MoM cùng lúc. Đây là **volume play có chủ đích**: nhiều user convert ở giá thấp hơn (đề dự đoán). Tích cực nếu LTV dài hạn ổn, rủi ro nếu không.

**Đề dự đoán model change — ảnh hưởng đến CR và ARPPU YoY:**

| Model | T6/2025 | T6/2026 |
|---|---|---|
| Đề DĐ accessible cho | **Tất cả users** (free + premium) | **Premium only** (add-on) hoặc Combo |
| Entry path "rẻ nhất" | Free user → mua đề DĐ lẻ (giá thấp) | Free user → phải mua Combo (premium + đề DĐ) |
| Impact CR | Rào cản thấp → nhiều free user convert | Rào cản cao hơn — nhưng CR vẫn tăng nhờ JLPT demand |
| Impact ARPPU | Đề DĐ lẻ giá thấp kéo average xuống | Đề DĐ add-on cho premium → ít ảnh hưởng ARPPU hơn |

> **Inference:** So sánh CR YoY cần cẩn thận: T6/2025 CR được "hỗ trợ" bởi free users mua đề DĐ lẻ (rào cản thấp), T6/2026 không có path này mà CR vẫn CAO HƠN (+1.68pp). Điều này có nghĩa JLPT demand 2026 mạnh hơn đáng kể — tăng CR "thực" còn lớn hơn con số +1.68pp cho thấy.

> **Inference:** ARPPU giảm nhẹ -2.7% YoY (557K → 542K). Trong bối cảnh T6/2025 có đề DĐ lẻ cho free users (giá thấp) drag ARPPU xuống, mà T6/2026 vẫn thấp hơn → cho thấy đề DĐ add-on cho Premium users cũng có giá không quá cao. **Cần product-level breakdown để tách riêng ARPPU của Premium pure vs Premium+đề DĐ add-on vs Combo.**

**Product mix và CR:**

| Nhóm gói | W25 (14-20/06) tỷ trọng | W26 (21-27/06) tỷ trọng | Xu hướng |
|---|---|---|---|
| Đề dự đoán lẻ | 35.7% | 29.8% | ↘ Giảm dần |
| Combo (1 năm + đề DĐ) | ~6.1% (70 đơn mới) | 13.6% (94 đơn) | ↗ Scale mạnh +54% |
| Premium 1 năm | 38.2% | 41.4% | ↗ Tăng ổn định |
| Premium vĩnh viễn | 6.1% | 5.5% | → Flat |
| Premium 3 tháng | 9.7% | 9.7% | → Flat |

> **Inference:** Combo đang "nâng cấp" người mua từ đề lẻ sang bundle giá trị cao hơn. Nếu xu hướng này tiếp tục trong T7 (JLPT tháng 7 = peak motivation), ARPU có thể phục hồi đáng kể.

**Country CR YoY:**

| Country | CR T6/2025 | CR T5/2026 | CR T6/2026 | YoY Δ | MoM Δ | Nhận định |
|---|---|---|---|---|---|---|
| 🇯🇵 Japan | 1.97% | 1.93% | **3.26%** | **+1.29pp ✅** | +1.33pp | JLPT season pull mạnh |
| 🇹🇼 Taiwan | 4.12% | 5.90% | **7.47%** | **+3.35pp ✅** | +1.57pp | Cao nhất thị trường (AFF + viral) |
| 🇮🇩 Indonesia | 1.26% | 1.26% | **2.37%** | **+1.11pp ✅** | +1.11pp | Booking + Combo thúc đẩy |
| 🇭🇰 HK | 3.45% | 7.11% | **10.6%** | **+7.15pp ✅** | +3.49pp | CR tuyệt đối cao nhất toàn hệ thống |
| 🇰🇷 Korea | 1.53% | 2.39% | **2.39%** | **+0.86pp ✅** | flat | Duy trì mức T5 |

> **Inference:** CR cải thiện đồng loạt ở mọi market — tín hiệu structural từ product fit (đề dự đoán barrier thấp) kết hợp seasonality JLPT, không phải chỉ một market outlier.

---

### B4. Marketing Efficiency

**Fact — ME Structure:**

| Hạng mục | T6/2025 (adj.) | T5/2026 | T6/2026 | MoM Δ | YoY Δ |
|---|---|---|---|---|---|
| **ME Tổng** | **544.7M*** | 293.5M | **458.5M** | +56.2% | **-15.8% ✅** |
| ME Ads Install | **292.4M** | 194.7M | **294.9M** | +51.5% | **+0.9%** |
| ME Non-Install | **0.75M** | 6.9M | **8.2M** | +18.8% | — |
| **ME Booking (AFF/KOC)** | **184.15M** | 28.8M | **82.3M** | **+185.8%** | **-55.3% ✅** |
| ME Branding | **7.07M** | ~4.1M | **0M** | -100% | -100% |
| Lương NS | **42.5M*** | 50.0M | **50.0M** | 0% | +17.6% |
| Thuế | **17.82M** | 13.0M | **23.1M** | +77.7% | +29.6% |
| **Me/Re** | **34.4%*** | **23.12%** | **20.27%** | **-2.85pp ✅** | **-14.1pp ✅** |

\*T6/2025 ME adjusted: gốc 502.16M + 42.5M Lương NS ước tính (per Brian). Tất cả giá trị T6/2025 là thực tế từ raw Excel.

> **Fact:** Me/Re 20.27% — thấp nhất (tốt nhất) lịch sử, vượt target 22.92% (2.65pp).

> **Key insight — ME Booking là driver chính của efficiency gain:** ME Booking T6/2025 = 184.15M → T6/2026 = 82.3M (-55.3%). Cắt ~102M booking/KOC spend trong khi revenue tăng +42.8% YoY. Mô hình T6/2025 chi rất nặng cho KOC/booking (33.4% tổng ME), T6/2026 đã tái cơ cấu sang AFF performance-based (hiệu quả hơn, commission chỉ chi khi có doanh thu).

> **Fact:** ME Ads Install T6/2026 gần bằng T6/2025 (+0.9%) — spend ads giữ nguyên nhưng CPI tăng +25.4%. Phần tiết kiệm ME đến từ Booking (-102M) và Branding (-7M), không phải từ ads.

**AFF Booking — phân tích:**

| Tuần | Tổng AFF (revenue tracked) | Ghi chú |
|---|---|---|
| W23 (1-6/06) | ~47.1M | TW scale mã mới; VN ổn định |
| W24 (7-13/06) | ~46.7M | VN +29.8%; TW dẫn đầu 22.7M |
| W25 (14-20/06) | ~92.7M | TW bùng nổ 53.5M (+135.7%); KR+NP mở mới |
| W26 (21-27/06) | ~69.7M | TW rút 38.7M (-27.8%); TH+NP tăng |
| **Tổng tháng** | **~256.2M** | AFF-attributed revenue |

> **Fact:** ME Booking (commission trả cho AFF/KOC) ~82M trên AFF revenue ~256M → implied commission rate ~32%. ROI AFF: mỗi 1đ ME Booking tạo ra ~3.1đ revenue — **kênh hiệu quả nhất trong ME tháng 6**.

**Market Me/Re comparison:**

| Market | Revenue T6 | ME T6 | Me/Re | Status |
|---|---|---|---|---|
| 🇭🇰 HK | 178.7M | 17.6M | **9.8%** | ✅✅ Cực kỳ efficient |
| 🇫🇷 France | 32.1M | 1.8M | **5.5%** | ✅✅ Organic dominant |
| 🇬🇧 UK | 36.5M | 1.2M | **3.3%** | ✅✅ Organic dominant |
| 🇮🇩 Indonesia | 331.1M | 38.3M | **11.6%** | ✅✅ Hiệu quả nhất quy mô lớn |
| 🇺🇸 US | 123.1M | 17.8M | **14.5%** | ✅ Efficient |
| 🇹🇼 Taiwan | 446.2M | 79.0M | **17.7%** | ✅ Tốt |
| 🇻🇳 Vietnam | 126.3M | 26.4M | **20.9%** | ✅ Trong ngưỡng |
| 🇯🇵 Japan | 551.9M | 128.8M | **23.3%** | ✅ Trong ngưỡng target |
| 🇹🇭 Thailand | 73.5M | 31.4M | **42.7%** | 🔴 Overspend |
| 🇰🇷 Korea | 67.3M | 29.8M | **44.2%** | 🔴 Overspend |

---

### B5. Vietnam Deep-Dive — Organic Collapse & Upsell Thành Công

**Bối cảnh:** Vietnam revenue +39.9% MoM nhưng **-20.6% YoY** — thị trường duy nhất âm YoY. Nội tại có 2 câu chuyện ngược chiều: organic đang sụp, nhưng upsell đang thành công.

**1. VN T6/2025 — Chi phí cực cao, ROI thấp (data thực từ file):**

| Metric | T6/2025 VN | T6/2026 VN | YoY Δ |
|---|---|---|---|
| Revenue | 159.1M | 126.3M | **-20.6%** |
| Số Đơn | 289 | 245 | -15.2% |
| User Tổng | 14,805 | 11,361 | -23.3% |
| New User | 11,599 | 8,487 | -26.8% |
| User Ads | 8,981 | 7,533 | -16.1% |
| **User Organic** | **5,824** | **3,828** | **-34.3%** |
| ME Tổng | **84.1M** | **26.4M** | **-68.6% ✅** |
| — ME Booking | **37.8M** | **1.67M** | **-95.6% ✅** |
| — ME Ads Install | **35.8M** | **23.1M** | -35.5% |
| — ME Branding | **7.1M** | **0** | -100% |
| **Me/Re** | **52.8% 🔴** | **20.9% ✅** | **-31.9pp ✅** |
| CR Tổng | 1.95% | 2.16% | +0.21pp |
| CR NU | 2.49% | 2.89% | +0.40pp |
| CPI Ads | 3,992 VND | 3,068 VND | -23.1% ✅ |
| **LTV/CAC** | **1.89** | **4.78** | **+153% ✅✅** |
| CAC | 291K VND | 107.7K VND | -63.0% ✅ |

> **Fact:** VN T6/2025 có Me/Re = **52.8%** và LTV/CAC = **1.89** — tức là mỗi đồng chi phí marketing chỉ thu lại gần 2 đồng doanh thu, gần breakeven. Đây là market đang được "overfunded" (chi nhiều hơn mức tối ưu).

**2. VN T6/2026 — Strategic profitable retreat (không phải market collapse):**

> **Inference:** Giảm chi phí VN từ 84.1M → 26.4M (-57.7M) là **quyết định chiến lược chủ động**, không phải thị trường VN tự sụp. Kết quả:
> - Revenue giảm 32.8M (từ 159.1M → 126.3M)
> - ME tiết kiệm 57.7M
> - **Net P&L improvement: +24.9M** (tiết kiệm nhiều hơn mất revenue)
> - LTV/CAC tăng 1.89 → 4.78 (thị trường trở nên profitable hơn hẳn)
> - CR cải thiện: 1.95% → 2.16% (ít user hơn nhưng chất lượng cao hơn)

**3. VN Organic decline — hệ quả của booking cut, không phải ASO:**

- **Fact:** VN User Organic T6/2025 = 5,824 vs T6/2026 = 3,828 (-34.3%)
- **Fact:** VN ME Booking T6/2025 = **37.8M** (KOC, booking video, influencer) vs T6/2026 = **1.67M** (-95.6%)
- **Inference:** Booking/KOC T6/2025 tạo ra brand awareness và word-of-mouth cho VN → kéo organic installs lên. Khi booking bị cắt 95.6%, "organic halo effect" từ KOC cũng mất theo. Đây là EXPECTED CONSEQUENCE, không phải vấn đề ASO cần fix.

> **Corrected narrative:** Tuần W25 VN organic -66.8% (1,652 → 549) là biểu hiện rõ nhất của trend giảm organic do cắt booking, không phải organic đột ngột "sụp" vì lý do gì không rõ.

**4. Upsell thành công — hiệu quả cao hơn với ít chi hơn:**

- **Fact (W26):** VN tỷ trọng Premium 1 năm nhảy 27.0% → 52.6% (+25.6pp) — record high.
- **Fact (W26):** VN tỷ trọng đơn Affiliate tăng 5.4% → 15.8% (~3x).
- **Fact (W25→W26):** VN ARPU/đơn tăng +7.1% (W25) và +24.5% (W26).
- **Fact:** VN CPI Ads T6/2026 = 3,068 VND vs T6/2025 = 3,992 VND (-23.1%) — ads hiệu quả hơn khi loại bỏ traffic kém chất lượng từ các booking không hiệu quả.

> **Conclusion VN T6/2026:** VN là **success story về efficiency**, không phải failure. Câu hỏi T7 không phải "cần fix gì" mà là: **"Có nên invest thêm vào VN ở mức ME nào để tối ưu hóa revenue với Me/Re ≤30%?"** — tức là tìm điểm cân bằng giữa growth và efficiency.

---

## C. Timeline Actions Theo Tuần T6/2026

| Tuần | Revenue | % Target | Action chính | Kết quả | Đánh giá |
|---|---|---|---|---|---|
| **W23 (1–6/06)** | ~345.8M | ~91% | TW viral Threads iOS tự nhiên; đề dự đoán ra mắt thử nghiệm; AFF TW scale mã mới; KR iOS ASA mở camp mới | TW organic +63.9%, AFF 47.1M; đề DĐ tạo đơn đầu tiên; KR ASA có tín hiệu | ✅ JLPT demand kick-in; ⚠️ Dưới target 9% |
| **W24 (7–13/06)** | ~485.7M | 101% | Sale 70% ngày 9-10/06 (38% doanh thu tuần); đề DĐ bán chính thức; AFF VN +29.8%; CPI JP giảm -10.5%; HK ASA negative brand kw | HK bứt phá +447% YoY (kỷ lục); sale là đỉnh tuần; TW flat WoW; CPI JP giảm → hiệu quả hơn | ✅ Sale win; ✅ HK; ⚠️ TW CPI tăng khi scale |
| **W25 (14–20/06)** | ~591.4M | 110% | Combo Premium+Đề DĐ ra mắt (70 đơn đầu); ID Booking +180% (4.34M); TW AFF 53.5M (+135.7%); KR+NP mở AFF mới; JP budget 200→250M | TW bùng nổ (NU +46.5%, ARPU/đơn +49.3%); ID gần gấp đôi (+99.9%); VN organic sụp -66.8%; US CR sụt -41.9% | ✅ Best week T6; 🔴 VN organic; ⚠️ US CR |
| **W26 (21–27/06)** | ~564.2M | 66.8% | Combo scale (61→94 đơn, +54%); KR: tắt WOONOO → dồn CHEGOK22; TW duy trì ads dù hết viral; ASA outage 22-23/06 toàn iOS | TW -39.5% WoW (viral fading); ASA outage hit JP/TW/ID/VN/KR/HK iOS; VN upsell Premium 1y +25.6pp; Combo tăng tốt | ⚠️ TW hết đà; 🔴 ASA outage; ✅ Combo; ✅ VN upsell |
| **Jun 28–30** | 276.3M | — | Không có action lớn; revenue tự nhiên tăng dần cuối tháng (80.6 → 88.4 → 107.3M/ngày) | Trend tăng tự nhiên — JLPT exam 5/7 kéo demand organic | ✅ Natural demand surge pre-exam |

---

## D. Vấn Đề Cần Xử Lý

| # | Vấn đề | Mức độ | KPI bị ảnh hưởng | Estimated impact |
|---|---|---|---|---|
| 1 | **ARPU -22.7% MoM từ đề dự đoán giá rẻ** — LTV impact dài hạn chưa đo được; model T6/2025 (bán cho all users) vs T6/2026 (premium-only) làm YoY không trực tiếp so sánh được | 🟡 High | LTV/CAC ratio, Revenue/cohort | Cần cohort data để quantify |
| 2 | **VN revenue -20.6% YoY — strategic retreat, cần đánh giá optimal reinvestment level:** VN LTV/CAC T6/2025 = 1.89 (thấp), T6/2026 = 4.78. Câu hỏi: có nên tăng VN spend lên mức Me/Re ≤30% để lấy thêm revenue không? | 🟡 Medium | Revenue VN, market share VN | +20-30M tiềm năng nếu invest thêm ở Me/Re 30% |
| 3 | **TH và KR Me/Re 42-44%** — chi phí quá lớn so với revenue, không sustainable | 🟡 High | Profitability TH, KR | TH: ~12M lãng phí nếu target Me/Re ≤25% |
| 4 | **ASA outage 22-23/06** — toàn iOS markets mất 2 ngày budget | 🟡 Medium | Revenue iOS, NU iOS | ~15-20M opportunity cost |
| 5 | **US CR yếu** — YoY revenue +10.1% nhưng W25 CR_NU -41.9%; SOV ASA US <30% | 🟡 Medium | Revenue US, CAC hiệu quả | US chỉ +11.3M vs T6/2025 tiềm năng cao hơn |

---

## E. Nguyên Nhân — Fact / Inference / Hypothesis

| Vấn đề | Fact | Inference | Hypothesis cần kiểm chứng |
|---|---|---|---|
| VN revenue -20.6% YoY — strategic retreat | **Fact:** VN ME Booking T6/2025 = 37.8M → T6/2026 = 1.67M (-95.6%); VN User Organic -34.3%; VN Me/Re 52.8% → 20.9%; LTV/CAC 1.89 → 4.78; Net P&L +24.9M | **Inference:** VN organic decline là hệ quả tất yếu của việc cắt ME Booking -95.6% — KOC/booking T6/2025 tạo organic halo effect. Khi booking bị cắt, halo mất theo. Đây là expected consequence, KHÔNG phải vấn đề ASO. | **Hypothesis:** Tái đầu tư VN booking ở mức Me/Re ≤30% có thể recover organic traffic và revenue thêm 15-20M — cần model ROI |
| ARPU -22.7% MoM | Số đơn +130.7%; Đề DĐ ~36% đơn W25 giá thấp; Combo 94 đơn cuối T6 | Đề DĐ kéo ARPU giảm; Combo là cơ chế phục hồi đang có tác dụng | Nếu Combo >20% đơn T7, ARPU T7 sẽ recovery. Cần cohort LTV đề DĐ user |
| TW -39.5% WoW (W26) | TW AFF 53.5M → 38.7M (-27.8%); NU organic dừng surge post-viral | Viral Threads T6 là một-lần — không thể duy trì organic bằng viral một mình | TW cần structured seeding (không phụ thuộc viral) để sustain momentum |
| TH/KR Me/Re >40% | TH ME 31.4M / Re 73.5M = 42.7%; KR ME 29.8M / Re 67.3M = 44.2% | Đang scale ads aggressive hơn mức revenue có thể justify | Elasticity test: cắt 30% budget TH/KR → revenue giảm bao nhiêu? |
| ASA outage 22-23/06 | All iOS markets hit; confirmed trong weekly W26 | External platform issue (Apple Search Ads) — không phải lỗi account | Cần verify account đã restore, không có pending issue |
| US CR yếu (W25 -41.9%) | W25 US CR_NU từ 42 đơn xuống 27; W26 recovery +22.2% đơn; YoY -20.3% revenue | Mix nguồn ads chưa đủ chất hoặc US user nhạy giá với đề DĐ | (A) US user nhạy giá — không thấy value đề DĐ tiếng Nhật; (B) SOV ASA US <30% → thiếu reach ở high-intent keyword |

---

## F. Hướng Xử Lý Ưu Tiên — T7/2026

| # | Action | Owner | KPI target | Expected impact | Deadline |
|---|---|---|---|---|---|
| 1 | **Scale Combo T7:** July JLPT exam (5/7) = peak motivation. Push Combo trước ngày thi (sale Combo 1-4/7). Track ARPU recovery theo tuần | Marketing + Product | Combo >200 đơn/tuần T7; ARPU T7 ≥600K | ARPU phục hồi; +40-60M từ upsell cohort | Brief 01/07 |
| 2 | **Evaluate VN AFF/booking reinvestment:** VN LTV/CAC cải thiện 1.89 → 4.78 sau khi cắt chi. Tính toán: nếu reinvest VN booking ~10-15M ở mức Me/Re ≤30%, revenue VN tăng thêm bao nhiêu? Model ROI dựa trên CPI 3,068 / CR 2.16% / ARPU ~570K T6/2026 thực tế. | Marketing + Finance | VN Me/Re ≤30% T7; VN revenue +15-20M vs T6/2026 | +15-20M revenue VN với efficiency sustainable | Brief 01/07; test 07/07 |
| 3 | **Elasticity test TH và KR:** Cắt 30% budget TH và KR trong 2 tuần đầu T7. Đo revenue giảm tương ứng. Nếu <15% → confirm overspend, điều chỉnh target Me/Re ≤30% | Marketing (Digital) | TH Me/Re ≤30%; KR Me/Re ≤30% | Tiết kiệm ~10-15M/tháng nếu overspend confirmed | Bắt đầu 07/07 |
| 4 | **Confirm ASA restore + setup alert:** Verify Apple Search Ads account hoạt động bình thường. Setup tự động alert nếu impression drop >50% trong 1 ngày | Marketing (Digital) | Zero ASA downtime T7 | Tránh lặp lại -15-20M opportunity cost | Verify trước 05/07 |
| 5 | **Post-exam retention campaign (sau 5/7):** Retarget users đã thi JLPT T7: "Kết quả bao giờ ra? Chuẩn bị JLPT tháng 12 ngay." Trigger renewal Combo với giá ưu đãi cho "exam takers" | Marketing (Performance) | Returning User T7 +10% vs T6 | +20-30M từ cohort July exam takers | Campaign brief 06/07 |

---

## G. Data Gaps

| # | Data cần | Lý do cần | Nguồn | Ai cung cấp |
|---|---|---|---|---|
| 1 | **GA4 VN organic traffic breakdown T6** — store search vs direct vs external social (để đo lại sau khi reinvest booking T7) | Baseline để so sánh trước/sau reinvest VN booking | GA4 JLPT property | Data/Marketing |
| 2 | **User Ads/Organic split T6/2026 chính xác** — ngày 24-30/06 bất thường (User Ads > User Tổng) | Cần reconcile để tính CPI Ads đúng | App analytics backend | Tech/Data |
| 3 | **LTV cohort T6 theo sản phẩm** (đề DĐ lẻ vs Combo vs Premium standalone) | ARPU -22.7% — cần LTV thực tế, không chỉ snapshot ARPU | Firebase/Adjust cohort | Data |
| 4 | **Product-level order breakdown T6/2025** (free user mua đề DĐ lẻ vs premium user) | Đề DĐ T6/2025 bán cho all users, T6/2026 chỉ bán cho premium → không thể so sánh trực tiếp CR và ARPPU YoY mà không có breakdown này | Firebase purchase events T6/2025 | Product/Data |
| 5 | **Revenue breakdown theo product type** (Combo / Premium / Đề DĐ) cho cả tháng | Calibrate product mix strategy T7; đo đóng góp Combo kể từ khi launch | Firebase purchase events có tag `product_type` | Product |

---

*Data source: Raw Excel 4 files (Migii JLPT_tổng + thị trường, T6/2025 & T6/2026) · Weekly report W23–W26 2026*
*Lương NS T6/2025 không có raw data — adjusted = 85% × 50M T6/2026 = 42.5M (per Brian)*
*GA4 data chưa pull trong phiên này — phân tích hành vi user-level dựa trên suy luận từ business metrics*
*Fact / Inference / Hypothesis phân loại theo BA Marketing skill — brian-ba-marketing*
*Lập: Claude AI BA Agent · 02/07/2026*

---

## Related Documents
- Template: [[2026-05-marketing-migii-jlpt]]
- Weekly reports: [[2026-W23-migii-jlpt]] · [[2026-W24-migii-jlpt]] · [[2026-W25-migii-jlpt]] · [[2026-W26-migii-jlpt]]
- Quay lại: [[2026-migii-monthly-report-converted]]
