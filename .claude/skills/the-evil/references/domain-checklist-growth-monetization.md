# Domain Checklist — Growth & Monetization

> Reference cho The Evil khi review output từ: **per-funnel-specialist**, **per-monet-specialist**, **per-iam-specialist**.

---

## 1. Data Hygiene — "Data có đúng không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 1.1 | Funnel data đúng stage definitions? (Install → Active → Trial → Paid — mỗi stage có definition rõ ràng) | Stages mập mờ hoặc overlap |
| 1.2 | Retention data: D1/D7/D30 tính từ install date hay first active date? | Không khai báo calculation method |
| 1.3 | Revenue data tách IAP vs Admob vs Transfer vs Web? | Gộp chung "revenue" không tách nguồn |
| 1.4 | Cohort data: cohort by install date hay by first purchase? | Không khai báo cohort definition |
| 1.5 | Conversion rate denominator rõ ràng? (CR = paid users / active users vs / total installs — rất khác nhau) | CR không ghi denominator |
| 1.6 | Platform scope (iOS/Android) rõ ràng? Monetization patterns khác nhau per platform (iOS IAP > Android) | Mix platform data |

## 2. Comparison Rules — "So sánh có hợp lệ không?"

| # | Check | Flag nếu |
|---|-------|----------|
| 2.1 | CR cross-market: sức mua khác nhau (JP >> ID), pricing khác nhau → CR không comparable | So CR cross-market |
| 2.2 | ARPPU cross-market: giá gói khác nhau per market → ARPPU chỉ so cùng market MoM/YoY | So ARPPU cross-market |
| 2.3 | LTV calculation: attribution window consistent? Discount rate applied? | LTV methodology không ghi |
| 2.4 | Before/after campaign: control group? Seasonal adjustment? | So trước/sau campaign không control |
| 2.5 | Paywall CR: app version changes in same period? | CR thay đổi attribute cho paywall design khi app cũng update |

## 3. Must-Have Sections — "Output có đủ không?"

### Growth Strategist Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.1 | Funnel visualization với drop-off % per stage | Chỉ final CR, thiếu per-stage |
| 3.2 | Bottleneck identification (stage nào drop-off lớn nhất) | Liệt kê issues mà không prioritize |
| 3.3 | Lifecycle stage definitions + segmentation | Không define stages |
| 3.4 | Hypothesis format (testable, metric, timeline, success criteria) | Vague recommendations |

### Monetization Specialist Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.5 | Pricing analysis per market (không cross-market comparison) | Cross-market pricing comparison |
| 3.6 | Competitor pricing intelligence | Chỉ phân tích Mazii |
| 3.7 | Cannibalization risk assessment (promo → giảm willingness to pay full price) | Promotion recommendation không xét cannibalization |
| 3.8 | Revenue forecast with confidence interval | Point estimate không có range |

### In-App Marketing Output:

| # | Section | Flag nếu thiếu |
|---|---------|---------------|
| 3.9 | Push notification frequency analysis (too many → opt-out, too few → forgotten) | Calendar không xét fatigue |
| 3.10 | Segmentation (new vs active vs churned users — messaging khác nhau) | Same message cho tất cả users |
| 3.11 | Timing optimization (khi nào user active nhất per market/segment) | Fixed timing không per-segment |

## 4. Domain-Specific Fallacies

| # | Fallacy | Check |
|---|---------|-------|
| 4.1 | **"More features = more conversion"** — Feature overload giảm clarity → giảm conversion. Simplicity often wins | Feature-heavy recommendation có evidence từ data? |
| 4.2 | **"Discount = more revenue"** — Short-term revenue spike nhưng trains users to wait for discounts → long-term revenue decline. Cobra effect | Promotion plan xét long-term impact? |
| 4.3 | **"Low CR = paywall problem"** — CR thấp có thể do: wrong audience (UA problem), poor onboarding (UX problem), bad timing (lifecycle problem), pricing (monetization problem) | Root cause analysis xét multi-factor? |
| 4.4 | **"Copy competitor pricing"** — Competitor pricing works cho competitor audience/product. Mazii có different value prop, different audience willingness | Pricing recommendation evidence-based hay copy competitor? |
| 4.5 | **"Push more notifications = more engagement"** — Diminishing returns → negative returns. Mỗi push thêm = thêm user opt-out | Notification plan có diminishing returns analysis? |
| 4.6 | **"ARPU tăng = thành công"** — ARPU tăng có thể vì user base giảm (chỉ heavy spenders còn lại). Check absolute revenue + user count trend đồng thời | ARPU interpret kèm volume check? |
| 4.7 | **"Free trial → paid conversion"** — Free trial users có thể churn hơn direct purchasers (lower commitment). Trial length matters | Trial recommendation có data backing optimal length? |
