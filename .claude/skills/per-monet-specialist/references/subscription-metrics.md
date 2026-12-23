# Subscription Metrics — Định nghĩa & Benchmarks

> Reference cho Monetization Specialist khi phân tích, audit, và report.

---

## Core Metrics

### 1. Conversion Rate (CR) — Tỷ lệ chuyển đổi

| Metric | Công thức | Đọc từ đâu |
|--------|----------|-----------|
| **Paywall CR** | purchased / PaywallScr_Show | GA4 funnel `monetization_feature` (đủ bước, data từ 27/04/2026) |
| **Trial Start Rate** | Trial Starts / Paywall Shown | GA4: `trial_start` — ❌ CHƯA có event |
| **Trial → Paid CR** | Paid / Trial Starts | GA4 hoặc RevenueCat — ❌ chờ `trial_start` |
| **Free → Paid CR (overall)** | All Subscribers / All Free Users | RevenueCat / internal |

> ⚠️ **Lưu ý Mazii (cập nhật 28/06/2026):** CR paywall ĐÃ tính trực tiếp được — GA4 funnel `monetization_feature` có đủ `PaywallScr_Show → PaywallScr_Buy_Click → PreOrderScr_Show → OrderScr_Show → purchased`. Cross-check tài chính bằng Số đơn (BusMetrics). CHỈ còn thiếu `trial_start` (Trial Start/Trial→Paid chưa tính được). Bỏ claim cũ "chỉ có paywall_shown".

**Industry benchmark (learning apps):**
- Paywall CR: 2-5% (subscription), 5-15% (one-time purchase)
- Trial Start Rate: 20-40% (nếu offer trial)
- Trial → Paid CR: 50-70% (trial ngắn 3-7 ngày), 30-50% (trial dài 14 ngày)

---

### 2. Revenue Metrics

| Metric | Công thức | Ý nghĩa |
|--------|----------|---------|
| **MRR** | Tổng subscription revenue trong tháng | Sức khỏe revenue tháng này |
| **ARR** | MRR × 12 | Run-rate hàng năm |
| **ARPU** | MRR / Total Active Users | Revenue bình quân mỗi user |
| **ARPPU** | MRR / Paying Users | Revenue bình quân mỗi paying user |
| **LTV** | ARPPU × (1 / Churn Rate) | Lifetime value của 1 subscriber |

**Ví dụ tính LTV:**
```
ARPPU = 99K/tháng
Monthly Churn = 5%
LTV = 99.000 / 0.05 = 1.980.000đ ≈ 1,98 triệu
```

---

### 3. Churn Metrics

| Metric | Công thức | Tốt khi |
|--------|----------|---------|
| **Monthly Churn Rate** | Subscribers lost / Subscribers start of month | < 5% (subscription app) |
| **Annual Churn Rate** | 1 - (1 - Monthly Churn)^12 | < 40% |
| **Voluntary Churn** | User chủ động cancel | → Fix: retention, engagement |
| **Involuntary Churn** | Billing failure (thẻ hết hạn) | → Fix: grace period, dunning |

**Benchmark learning apps:**
- Monthly churn: 3-8% là acceptable
- Dưới 3%: rất tốt
- Trên 10%: cần investigate ngay

---

### 4. Payback Period

**Công thức:**
```
Payback Period = CPI / (ARPU × Gross Margin)

Ví dụ:
CPI = 15.000đ (từ paid ads)
ARPU = 5.000đ/tháng (tính trên toàn bộ user base)
Gross Margin = 70% (sau Apple/Google 30% cut)

Payback = 15.000 / (5.000 × 0.70) = 4.3 tháng
```

**Target:** Payback < 12 tháng cho subscription app. < 6 tháng là tốt.

---

### 5. Retention Metrics (liên quan Monetization)

| Metric | Ý nghĩa với Monetization |
|--------|------------------------|
| **D1 Retention** | User quay lại ngày 2 — nếu thấp → onboarding/value demo có vấn đề |
| **D7 Retention** | Habit formation — nếu thấp → khó convert vì user chưa đủ "attachment" |
| **D30 Retention** | Loyalty — user D30 active là subscriber candidate tốt nhất |
| **DAU/MAU** | Stickiness — cao = user dùng thường xuyên = willing to pay |

**Nguyên tắc:** Chỉ nên show paywall SAU KHI user đã có dấu hiệu engagement (D3+, đã dùng tính năng cốt lõi). Show quá sớm → CR thấp.

---

## Benchmarks theo app category

### Mobile Subscription App (Learning/Education)

| Metric | Low | Average | Good | Excellent |
|--------|-----|---------|------|-----------|
| Free → Paid CR | <1% | 2-3% | 4-5% | >7% |
| Monthly Churn | >10% | 5-8% | 3-5% | <3% |
| Trial → Paid | <30% | 40-50% | 55-65% | >70% |
| D1 Retention | <20% | 30-35% | 40-45% | >50% |
| D7 Retention | <8% | 12-18% | 20-25% | >30% |
| D30 Retention | <3% | 5-8% | 10-15% | >20% |

### Lưu ý về benchmark
- Benchmark trên là global average — Mazii cần build baseline từ data thực tế của mình
- Market JP thường có retention cao hơn VN (user behavior khác nhau)
- Seasonal variation: JLPT season → CR tăng tự nhiên

---

## GA4 Tracking Setup — Events cần có

### Current state (chỉ có)
- `paywall_shown` ✅

### Cần add (Priority order)

| Event | Parameters quan trọng | Priority |
|-------|----------------------|---------|
| `paywall_cta_tap` | package_id, billing_cycle, market | P0 |
| `purchase_complete` | package_id, billing_cycle, revenue, market | P0 |
| `paywall_dismissed` | time_on_paywall, scroll_depth | P1 |
| `trial_start` | trial_length, package_id | P1 |
| `offer_viewed` | offer_id, discount_pct, market | P2 |
| `paywall_scroll` | scroll_depth (% user scroll đến gói rẻ nhất) | P2 |

### Funnel đủ để tính CR:
```
paywall_shown → paywall_cta_tap → purchase_complete
                                  └── (hoặc trial_start → purchase_complete)

CR = purchase_complete / paywall_shown
```

---

## Dashboard Template — Báo cáo định kỳ

```
## Monetization Report — [Tháng/Tuần]

### Revenue Health
- MRR: [X] (vs tháng trước: [+/-]%)
- New MRR: [X] (từ new subscribers)
- Churned MRR: [X] (từ cancellations)
- Net MRR: [X]

### Conversion Funnel
- Paywall Shown: [X] (nguồn: GA4)
- → CTA Tap: [X] ([X]%) [khi có data]
- → Purchase: [X] ([X]%) [khi có data]
- Overall CR: [X]%

### Churn
- Monthly Churn Rate: [X]%
- Involuntary vs Voluntary: [X%] / [X%]
- At-risk cohort: [...]

### Sale Campaign Performance
- Camp: [Tên]
- Period: [...]
- Impact: [Revenue lift vs baseline]

### Top Issues
1. [...]
2. [...]

### Actions này tháng
1. [...]
```
