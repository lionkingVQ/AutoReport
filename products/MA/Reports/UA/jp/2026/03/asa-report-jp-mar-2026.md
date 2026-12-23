# Apple Search Ads Report: JP — Tháng 3/2026

| | |
|---|---|
| **Report Date** | 07/04/2026 |
| **Period** | 01/03/2026 — 31/03/2026 |
| Sản phẩm | Mazii (MA) |
| **So sánh với** | T2/2026 (liền kỳ) + T3/2025 (cùng kỳ) + KPI Target T3 |
| **Nguồn dữ liệu** | `Raw Data/Paid Ads Data/2025/ua_paid_ads_jp_download.xlsx`, `Project Information/kpi-targets-2026.md` |
| **Phân tích bởi** | UA Paid Ads Specialist |
| **Yêu cầu bởi** | MKT Leader — Lương Thân |

---

## 1. Executive Summary

### Tổng quan ASA JP

| Metric | T3/2026 | T2/2026 | Δ MoM | T3/2025 | Δ YoY |
|--------|---------|---------|-------|---------|-------|
| **Spend** | 52.7M | 47.7M | +10.5% | 27.3M | +93.2% |
| **Install** | 6,204 | 5,295 | +17.2% | 4,467 | +38.9% |
| **CPI** | 8,487 | 8,999 | **-5.7%** ✅ | 6,104 | +39.0% |
| **Impression** | 25,367 | 23,036 | +10.1% | 18,997 | +33.5% |
| **Click (Tap)** | 5,396 | 4,709 | +14.6% | 4,785 | +12.8% |
| **TTR** | 21.27% | 20.44% | +0.83pp | 25.19% | -3.92pp |
| **CR** | 115.0% | 112.4% | +2.6pp | 93.4% | +21.6pp |
| **CPT** | 9,758 | 10,119 | -3.6% | 5,698 | +71.2% |

### vs KPI Target T3

KPI không tách riêng ASA — chỉ có target JP tổng (ME Ads 135M, CPI Ads 8,853). ASA JP chiếm 52.7M/107.9M (48.8%) tổng spend JP.

| Metric | ASA JP | JP tổng Target | Đánh giá |
|--------|--------|---------------|----------|
| CPI | 8,487 | 8,853 | **Dưới target -4.1%** ✅ |

### Nhận định

**CPI cải thiện MoM (-5.7%)** — tín hiệu positive. Spend tăng 10.5% nhưng install tăng 17.2% → efficiency tăng. Tuy nhiên **cuối tháng 25-31/03 CPI tăng lên ~10,100** do team chủ đích tăng bid/budget (đã confirm). Cần theo dõi xem action này mang lại install incremental hay chỉ tăng CPI.

**CR >100% (115%)** — do ASA Attribution API tính cả reinstall/multi-device download. Không phải lỗi — nhưng install số thực tế (first-time download) thấp hơn 6,204. Cần cross-check với App Store Connect first-time downloads nếu muốn CR chính xác.

---

## 2. Funnel Decomposition — Tìm nguồn cải thiện CPI

```
Impression (25,367, +10.1%)
    ↓ TTR 21.27% (+0.83pp MoM)
Click/Tap (5,396, +14.6%)
    ↓ CR 115.0% (+2.6pp MoM)
Install (6,204, +17.2%)
```

**Phân tích:**
- **Impression tăng 10.1%**: Có thể do tăng bid/budget hoặc competition giảm → nhiều auction thắng hơn
- **TTR cải thiện 0.83pp** (20.44% → 21.27%): Store listing hiệu quả hơn — screenshot/icon/rating hấp dẫn hơn khi hiển thị trong search results. Hoặc keyword targeting chính xác hơn (relevant keywords → user có intent → tap nhiều hơn)
- **CR cải thiện 2.6pp**: Store listing page thuyết phục hơn sau khi tap. Hoặc attribution API count nhiều hơn (reinstall tăng)

**Kết luận:** CPI giảm chủ yếu nhờ **TTR + CR cải thiện đồng thời** — cả 2 tầng funnel đều tốt hơn. Không phải nhờ giảm bid (CPT giảm nhẹ 3.6% nhưng impression tăng 10.1% → spend vẫn tăng).

---

## 3. Daily Pattern — Anomaly cuối tháng

### Chia 2 phase trong tháng

| Phase | Ngày | Avg CPI | Avg Impression/ngày | Avg Install/ngày |
|-------|------|---------|--------------------|-----------------| 
| **Nửa đầu (01-17)** | 17 ngày | 8,036 | 734 | 195 |
| **Nửa sau (18-31)** | 14 ngày | 9,050 | 921 | 200 |
| **Cuối tháng (25-31)** | 7 ngày | 10,071 | 1,073 | 213 |

**Action đã confirm:** Team chủ đích tăng bid/budget ASA JP cuối T3.

**Đánh giá hiệu quả action:**
- Impression tăng 46% (734 → 1,073/ngày) — reach mở rộng rõ
- Install tăng chỉ 9% (195 → 213/ngày) — install KHÔNG tăng tương ứng
- CPI tăng 25% (8,036 → 10,071) — đang trả premium cho install ít hơn tương đối

→ **Action tăng bid cuối T3 có vẻ gặp diminishing returns.** Impression tăng nhưng phần lớn impression mới không convert — có thể do mở rộng sang keyword generic/competitive có TTR và CR thấp hơn. Cần keyword-level breakdown để xác nhận.

---

## 4. So sánh YoY — Trend dài hạn

| Metric | T3/2025 | T3/2026 | Δ YoY | Đánh giá |
|--------|---------|---------|-------|----------|
| Spend | 27.3M | 52.7M | +93.2% | Gấp đôi budget |
| Install | 4,467 | 6,204 | +38.9% | Tăng nhưng không tỷ lệ |
| CPI | 6,104 | 8,487 | +39.0% | Tăng đáng kể |
| Impression | 18,997 | 25,367 | +33.5% | |
| TTR | 25.19% | 21.27% | -3.92pp | Giảm rõ |
| CR | 93.4% | 115.0% | +21.6pp | Tăng (attribution?) |
| CPT | 5,698 | 9,758 | +71.2% | Tăng mạnh |

**YoY insight:**
- **Budget gấp đôi** (+93%) nhưng **install chỉ tăng 39%** → diminishing returns rõ ràng khi scale ASA JP
- **CPT tăng 71%** — cạnh tranh keyword JP tăng đáng kể so với năm trước, hoặc bid strategy aggressive hơn
- **TTR giảm 3.92pp** — khi mở rộng sang nhiều keyword hơn (volume up), keyword mới có thể ít relevant → TTR thấp hơn
- **CR tăng 21.6pp** — nhưng T3/2025 CR = 93.4% (hợp lý), T3/2026 CR = 115% (>100%, attribution inflate). Nên KHÔNG kết luận "CR cải thiện" từ YoY — cần first-time download data

---

## 5. Lưu ý Attribution

**CR >100% = attribution issue, KHÔNG phải hiệu suất thực.**

ASA JP dùng ASA Attribution API (đã confirm). API này count:
- First-time downloads ✅
- Reinstalls ⚠️ (user đã cài trước, xóa, cài lại)
- Multi-device ⚠️ (cùng Apple ID cài trên iPhone + iPad)
- Family Sharing ⚠️

**Impact:** Install 6,204 bao gồm reinstall + multi-device → first-time install thực tế thấp hơn. CPI thực tế (first-time only) sẽ CAO HƠN 8,487.

**Để có CR chính xác:** Dùng formula: `First-time Downloads ÷ Total Impressions` từ App Store Connect (không phải ASA dashboard).

---

## 6. Action Plan

| # | Action | Lý do | Priority |
|---|--------|-------|----------|
| 1 | **Review hiệu quả action tăng bid cuối T3** — so sánh T4 tuần 1 nếu vẫn giữ bid cao: CPI có tiếp tục >10K? Install có tăng đủ bù? | Diminishing returns rõ: impression +46% nhưng install chỉ +9% | P0 |
| 2 | **Cần keyword-level report** — breakdown CPI/TTR/CR theo keyword group (Brand vs Generic vs Competitor vs Discovery) | Không có keyword data → không biết keyword nào gây CPI tăng cuối tháng | P0 |
| 3 | **Cross-check first-time downloads** từ App Store Connect cho T3 JP | CR 115% → install thực tế thấp hơn report → CPI thực tế cao hơn | P1 |
| 4 | **Monitor T4 CPI** — nếu CPI JP vượt 9,500 liên tiếp 2 tuần → giảm bid về mức nửa đầu T3 | CPI nửa đầu T3 = 8,036 vs cuối T3 = 10,071 — gap 25% | P1 |

---

## 7. KPI Tracking

| Metric | T3 Actual | Target (JP CPI Ads) | vs Target | Recommend T4 |
|--------|-----------|--------------------|-----------|--------------| 
| CPI | 8,487 | 8,853 | **-4.1%** ✅ | Duy trì <9,000. Nếu bid cuối T3 giữ nguyên → CPI T4 có thể vượt target |
| Install | 6,204 | — (không tách ASA) | — | Nếu giảm bid → install giảm nhưng CPI tốt hơn |

**Tóm lại:** ASA JP T3 đạt target CPI, efficiency cải thiện MoM. Rủi ro chính: action tăng bid cuối tháng có thể kéo CPI T4 vượt target nếu không điều chỉnh.
