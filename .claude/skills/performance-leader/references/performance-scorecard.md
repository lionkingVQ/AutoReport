# Performance Scorecard — Rubric chấm điểm 100 điểm

> Reference cho Performance Leader (Mode 1) khi tổng hợp output từ 3 specialists thành Performance Health Score.

---

## Tổng quan

Performance Health = sức khỏe post-install của app, tính qua 5 dimensions:

| # | Dimension | Weight | Ownership |
|---|-----------|--------|-----------|
| 1 | Funnel Health (Activation) | 25 | per-growth |
| 2 | Retention & Engagement | 20 | per-growth |
| 3 | Monetization CR | 25 | per-monet-specialist |
| 4 | Subscriber Quality | 15 | per-monet-specialist (+ per-iam-specialist cho giữ chân người trả phí) |
| 5 | Cross-Domain Synergy | 15 | Performance Leader |

**Tier:** S (85-100), A (70-84), B (55-69), C (40-54), D (<40)

Mỗi dimension chấm theo 4 mức: Tốt (full điểm), Khá (75%), Trung bình (50%), Kém (25%), Rất kém (0).

---

## Dimension 1 — Funnel Health / Activation (25 điểm)

**Input từ:** per-growth Mode 1 (funnel + activation) + per-funnel-specialist (định nghĩa segment).

**Metrics:**

| Sub-metric | Weight | Tốt | Khá | Trung bình | Kém |
|------------|--------|-----|-----|------------|-----|
| D1 Retention | 8 | ≥35% | 28-34% | 20-27% | <20% |
| D7 Retention | 8 | ≥15% | 10-14% | 5-9% | <5% |
| Activation rate (hit aha moment D1-D3) | 5 | ≥40% | 30-39% | 20-29% | <20% |
| Lifecycle stage clarity (criteria defined, measured) | 4 | Defined + measured | Defined only | Partial | Chưa define |

**Điều chỉnh:**
- Period có UA spike (paid campaign mạnh) → D1/D7 tự nhiên giảm (quality mix). Điều chỉnh benchmark thấp hơn 10% cho period này.

---

## Dimension 2 — Retention & Engagement (20 điểm)

**Input từ:** per-growth Mode 2 (retention + churn).

**Metrics:**

| Sub-metric | Weight | Tốt | Khá | Trung bình | Kém |
|------------|--------|-----|-----|------------|-----|
| D30 Retention | 6 | ≥8% | 5-7% | 3-4% | <3% |
| Session frequency (/user/week) | 5 | ≥4 | 3-3.9 | 2-2.9 | <2 |
| Push open rate (all types) | 5 | ≥15% | 10-14% | 6-9% | <6% |
| Push opt-out rate | 4 | <5% | 5-9% | 10-15% | >15% |

**Điều chỉnh:**
- Seasonal lapse (post-JLPT, post-Tết) là bình thường — không phạt D30 drop <2 tháng sau exam.

---

## Dimension 3 — Monetization CR (25 điểm)

**Input từ:** per-monet-specialist Mode 2 (CR Audit).

**Metrics:**

| Sub-metric | Weight | Tốt | Khá | Trung bình | Kém |
|------------|--------|-----|-----|------------|-----|
| Paywall → Purchase CR (GA4 funnel purchased/PaywallScr_Show; cross-check Số đơn/paywall_shown) | 10 | ≥5% | 3-4.9% | 1.5-2.9% | <1.5% |
| paywall_shown / User Active (reach) | 5 | ≥40% | 25-39% | 15-24% | <15% |
| Trial start rate (nếu có trial) | 5 | ≥15% | 10-14% | 5-9% | <5% |
| ARPPU trend (PoP) | 5 | ≥+5% | 0 to +4% | -5 to 0% | <-5% |

**Nguồn CR (cập nhật 28/06/2026):** GA4 funnel `monetization_feature` (`PaywallScr_Show → PaywallScr_Buy_Click → PreOrderScr_Show → OrderScr_Show → purchased`, data từ 27/04/2026) → CR paywall từng bước tính trực tiếp. BusMetrics Số đơn = nguồn tài chính (cross-check). Còn thiếu `trial_start` → Trial start rate có thể N/A (áp quy tắc chấm-khi-thiếu-data bên dưới).

---

## Dimension 4 — Subscriber Quality (15 điểm)

**Input từ:** per-monet-specialist (dữ liệu gia hạn) + per-iam-specialist (chiến dịch giữ chân người trả phí).

**Metrics:**

| Sub-metric | Weight | Tốt | Khá | Trung bình | Kém |
|------------|--------|-----|-----|------------|-----|
| Renewal rate (annual subs) | 6 | ≥60% | 45-59% | 30-44% | <30% |
| Churn rate (monthly subs) | 4 | <8% | 8-12% | 13-20% | >20% |
| Refund rate | 3 | <2% | 2-4% | 4-7% | >7% |
| LTV / CAC ratio | 2 | ≥3 | 2-2.9 | 1-1.9 | <1 |

**Điều chỉnh:**
- Mazii có gói Vĩnh viễn → renewal rate không applicable cho tỷ trọng này. Weight phân bổ lại sang Churn rate + Refund rate.

---

## Dimension 5 — Cross-Domain Synergy (15 điểm)

**Input từ:** Performance Leader (Mode 2 Cross-Domain Analysis).

**Metrics (qualitative + signal-based):**

| Sub-metric | Weight | Tốt | Khá | Trung bình | Kém |
|------------|--------|-----|-----|------------|-----|
| Domain alignment (Growth segment ↔ Monetization target ↔ In-App MKT send) | 5 | Full alignment, shared segment definitions | Partial, some misalignment | Mỗi domain tự định nghĩa | Conflict rõ |
| Positive cross-domain signals detected | 4 | ≥3 signals confirmed với evidence | 1-2 signals | Có signals nhưng chưa verify | Không có |
| Negative trade-offs managed | 3 | Trade-off identified + mitigation in place | Identified, no mitigation | Trade-off xảy ra nhưng chưa flag | Trade-off không detect |
| Hypothesis in flight (Mode 3) | 3 | ≥2 hypothesis RUNNING với guardrail | 1 hypothesis RUNNING | Chỉ PROPOSED | Không có |

---

## Quy tắc chấm khi thiếu data (BẮT BUỘC)

Khi một sub-metric KHÔNG có data (chưa đo, event chưa map, period thiếu) → KHÔNG chấm 0, KHÔNG đoán điểm:

- Sub-metric thiếu data → đánh dấu `[Cần data X]`, **loại weight của nó khỏi mẫu số**, chấm dimension trên các sub-metric CÓ data rồi normalize về thang gốc.
- Ghi rõ "Max score khả dụng = Y/Z" cho dimension đó trong Notes.
- Nếu ≥50% weight của một dimension thiếu data → dimension chỉ báo "Partial (Y/Z khả dụng)", KHÔNG quy Tier, KHÔNG cộng vào tổng như điểm đầy đủ.
- Tổng scorecard ghi kèm "Confidence: Full / Partial (thiếu [dimensions])".

**Hiện trạng data (cập nhật 28/06/2026):**
- ✅ Có: D1/D7/D30 (`Raw Data/Product Performance Metrics/`), CR paywall step (GA4 funnel `monetization_feature`), ARPPU/Số đơn/Re (BM), push open rate + session (GA4 events), activation funnel (GA4 `activation_onboarding`).
- ❌ Thiếu/proxy: Trial start rate (chưa có `trial_start`), Renewal rate + LTV/CAC (cần subscription cohort), Refund rate (cần voided purchases mapping) → áp quy tắc trên, KHÔNG fake điểm.

---

## Scorecard Output format

```markdown
## Performance Scorecard: [Period]

| # | Dimension | Score | Max | % | Tier | Trend |
|---|-----------|-------|-----|---|------|-------|
| 1 | Funnel Health | X | 25 | X% | Tốt/Khá/TB/Kém | ↑↓→ |
| 2 | Retention & Engagement | X | 20 | X% | | |
| 3 | Monetization CR | X | 25 | X% | | |
| 4 | Subscriber Quality | X | 15 | X% | | |
| 5 | Cross-Domain Synergy | X | 15 | X% | | |
| | **TỔNG** | **X** | **100** | **X%** | **[S/A/B/C/D]** | |

### Breakdown per market

| Market | D1 | D2 | D3 | D4 | D5 | Total | Tier |
|--------|----|----|----|----|----|-------|------|
| JP | | | | | | | |
| VN | | | | | | | |
| TW | | | | | | | |
| ID | | | | | | | |
| US | | | | | | | |

### Notes
- [Tracking gaps ảnh hưởng scoring]
- [Period adjustments đã áp dụng (seasonal, UA spike)]
- [Dimensions có confidence thấp]
```
