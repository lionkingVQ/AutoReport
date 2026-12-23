# Customer Journey Framework

> Reference cho Leader MKT khi cần hiểu user states, chuyển đổi giữa các giai đoạn trong hành trình khách hàng, và xác định skill nào phụ trách giai đoạn nào.

---

## 1. User States (8 + 1 temporary)

| # | State | Định nghĩa | Criteria (observable) | Chuyển từ | Chuyển đến |
|---|-------|-----------|---------------------|-----------|-----------|
| 1 | **Unaware** | Chưa biết app tồn tại | Không có data — population ước lượng từ TAM | — | Aware |
| 2 | **Aware** | Biết app tồn tại, chưa tìm hiểu | Social impression, ad impression, word-of-mouth (khó đo) | Unaware | Exploring |
| 3 | **Exploring** | Đang tìm hiểu — xem store listing, đọc review, so sánh đối thủ | Store page view, website visit | Aware | Installed |
| 4 | **Installed** | Đã tải app, chưa activate | First open event (GA4: `first_open`) | Exploring | Activated |
| 5 | **Activated** | Đã hit aha moment — nhận ra giá trị core | **Chưa define chính thức.** Candidates đang test: tra ≥5 từ, tạo 1 flashcard, dùng OCR. Cần cohort validation (xem Growth-Strategist Mode 3) | Installed | Engaged |
| 6 | **Engaged** | Dùng app regularly | Session frequency ≥ 4 lần/tuần trong 4 tuần gần nhất (cần validate threshold) | Activated | Paying |
| 7 | **Paying** | Đang có subscription active | `purchase_complete` + subscription status active | Engaged | Churned |
| 8 | **Churned** | Từng subscribe, đã cancel/expire | Subscription expired + không renew trong 30 ngày | Paying | — (hoặc re-entry) |
| T | **Lapsed** *(temporary)* | Từng active ở bất kỳ stage ≥ Activated, không mở app ≥ 7 ngày | Applicable từ Activated trở lên. Không phải 1 dept sở hữu — re-entry theo trigger type | Any (≥ Activated) | Re-entry qua trigger |

**Lưu ý:** Criteria cụ thể (≥5 từ, ≥4 lần/tuần, ≥7 ngày...) là khởi điểm — cần validate bằng data thực tế qua cohort analysis. Cập nhật file này khi có kết quả validate.

---

## 2. Stage Ownership

| Stage(s) | Dept sở hữu | Skill chính | Scope |
|----------|------------|------------|-------|
| Unaware → Aware *(via social)* | Social | social-media-specialist | **CHỈ** social-driven awareness. ASO browse/search = UA. Word-of-mouth = untracked |
| Aware → Exploring → Installed | UA | ua-leader | Organic (ASO) + Paid. Bao gồm awareness KHÔNG qua social (search ads, store browse) |
| Installed → Activated → Engaged | Growth | per-funnel-specialist | In-app funnel **MICRO** view. Chi tiết sub-segmentation trong Mode 3 lifecycle stages |
| Engaged ↔ Retained *(ngăn Lapse)* | In-App MKT | per-iam-specialist | Duy trì engagement, ngăn lapse. Shared responsibility với Monetization cho subscriber retention |
| Engaged → Paying + Subscriber Retention | Monetization | per-monet-specialist | Paywall conversion + subscriber health. GA4 tracking gaps limit Tier 1 metrics |
| **MACRO journey health** | Leader MKT | leader-mkt | Cross-dept transition check. KHÔNG drill-down within-stage — route đến dept owner |

---

## 3. Handoff Metrics

### Tier 1 — Đang đo được

| # | Transition | Metric | Nguồn data | Owner đo | Ghi chú |
|---|-----------|--------|-----------|---------|---------|
| T1.1 | Exploring → Installed | Store CVR (page views → installs) | ASC / Play Console | UA | Per market, per traffic source |
| T1.2 | Installed → D1 | D1 retention | GA4 | Growth | By install source nếu có attribution |
| T1.3 | Installed → D7 | D7 retention | GA4 | Growth | By install source nếu có attribution |
| T1.4 | Engaged → Paying | Paywall CR (paywall_shown → purchase) | GA4 | Monetization | **Partial** — cần P0 events (purchase_complete) để tính chính xác |
| T1.5 | Paying → Renewed | M2 renewal rate | Subscription dashboard | Monetization | Tách iOS/Android (behavior khác nhau) |
| T1.6 | Engaged (health) | Session frequency per week | GA4 | In-App MKT | Proxy cho engagement level |

### Tier 2 — Cần setup tracking mới

| # | Transition | Metric | Cần gì để đo | Owner setup | Priority |
|---|-----------|--------|-------------|------------|---------|
| T2.1 | Installed → Activated | Aha moment hit rate | Define aha moment + track event | Growth | P1 — prerequisite cho journey health |
| T2.2 | Activated → Engaged | Engagement score | Composite: features used + session depth + frequency | Growth + In-App MKT | P2 |
| T2.3 | In-App → Monetization | Noti-to-paywall rate | Track chuỗi: noti_opened → paywall_shown | In-App MKT | P2 |
| T2.4 | Social → UA | Click-to-store rate từ social | UTM tracking trên social links | Social + UA | P2 |
| T2.5 | Social → UA | Branded search lift sau social campaign | ASA Search Popularity vs social campaign timing | Social + UA | P3 — proxy, không chính xác |
| T2.6 | Growth → Monetization | Paywall-ready user rate | Define criteria "ready" + track composite | Growth | P2 |
| T2.7 | UA → Growth | Install quality score | Composite: D1 ret + first session depth + feature usage D0 | UA + Growth | P3 |

---

## 4. Chaos Patterns

### Pattern 1: Seasonal Loop (JLPT Cycle)

| Element | Chi tiết |
|---------|---------|
| **Mô tả** | User quay lại theo chu kỳ thi JLPT (2 lần/năm: T7, T12). Lapsed 3-6 tháng rồi quay lại pre-exam |
| **Detection signal** | Returning user rate tăng >30% vs non-exam period, 6-8 tuần trước kỳ thi. D7 retention spike ở returning cohort |
| **Response protocol** | **UA:** tăng budget JLPT keywords 8 tuần trước thi. **Growth:** pre-exam re-onboarding flow cho returning users. **Monetization:** exam-prep offer timing (bundle N3/N2/N1 content) |
| **Exit criteria** | Post-exam 2 tuần: nếu D7 retention returning users > baseline → retained thật. Nếu < baseline → seasonal-only, không count as re-engaged |
| **Owner(s)** | UA (acquisition), Growth (re-onboarding), Monetization (offer timing) |

### Pattern 2: Social Re-trigger

| Element | Chi tiết |
|---------|---------|
| **Mô tả** | Bài social viral → trigger brand recall → lapsed user quay lại hoặc new user tìm kiếm |
| **Detection signal** | Branded search volume spike >50% trong 3-7 ngày sau bài viral (check ASA Search Popularity hoặc Play Console search terms). Returning user rate tăng cùng window |
| **Response protocol** | **UA:** capture branded search (đảm bảo ASA brand keyword active, ASO listing fresh). **Growth:** prepare re-onboarding flow nếu returning user surge. **Social:** document content type/angle gây viral để replicate |
| **Exit criteria** | 2 tuần post-viral: branded search returns to baseline → one-time spike. Nếu maintain >120% baseline → sustained awareness shift |
| **Owner(s)** | Social (trigger source), UA (capture), Growth (re-onboarding) |

### Pattern 3: Price Sensitivity Loop

| Element | Chi tiết |
|---------|---------|
| **Mô tả** | User thấy paywall → dismiss → tiếp tục dùng free → thấy paywall lại → dismiss lại. Chờ đợi giảm giá hoặc chưa perceived enough value |
| **Detection signal** | Cùng user có ≥3 `paywall_shown` events mà không purchase trong 14 ngày. Paywall dismiss rate >90% ở segment D14+ users |
| **Response protocol** | **Monetization:** test lower entry price hoặc trial offer cho segment này. **Growth:** review flow — user có đủ value perception trước paywall chưa? Test value-first flow trước paywall. **In-App:** targeted noti highlighting premium features user chưa thử |
| **Exit criteria** | Segment CR cải thiện >1pp sau intervention, HOẶC user churn (>30 ngày không mở) → exit loop |
| **Owner(s)** | Monetization (offer), Growth (flow redesign), In-App (targeting) |

### Pattern 4: Multi-app Exploration

| Element | Chi tiết |
|---------|---------|
| **Mô tả** | User cài 3-5 app cùng category → so sánh → chọn 1. Hành vi phổ biến khi mới bắt đầu học ngôn ngữ |
| **Detection signal** | D1 install có session, D3-D7 session = 0 hoặc rất thấp. Pattern này khác "chỉ quên mở app" vì D1 engagement thường cao (đang explore) |
| **Response protocol** | **UA-ASO:** đảm bảo store listing highlight differentiator vs competitors (feature comparison, review highlights). **Growth:** strong D1-D3 onboarding push — surface core value fast. **In-App:** aggressive D1-D3 push sequence (feature discovery, quick win moments) |
| **Exit criteria** | D7 session > 0 → retained (survived comparison). D7 = 0 → lost to competitor (post-mortem: xem competitor nào đang win — UA-ASO competitor research) |
| **Owner(s)** | UA-ASO (positioning), Growth (onboarding), In-App (early engagement) |

### Pattern 5: Feature Discovery Re-engage

| Element | Chi tiết |
|---------|---------|
| **Mô tả** | Lapsed user mở app (trigger: noti, social, curiosity) → phát hiện feature mới → engagement tăng → quay lại regular use |
| **Detection signal** | Lapsed user (>7 ngày inactive) mở app → session depth cao hơn trung bình (dùng feature mới: OCR, flashcard AI, v.v.). Feature usage event tại first-return session |
| **Response protocol** | **In-App:** surface new features cho lapsed segment qua push notification (highlight what's new since they left). **Growth:** track features nào trigger re-engagement → input cho product roadmap. **Social:** feature showcase content targeting lapsed-lookalike audience |
| **Exit criteria** | 3 sessions trong 7 ngày post-re-engage → re-engaged thành công. Nếu < 3 sessions → one-time visit, cần different approach |
| **Owner(s)** | In-App (trigger), Growth (tracking), Social (amplification) |

---

## 5. Current Data Availability

### Đang đo được

| Data | Nguồn | Dùng cho Tier |
|------|-------|--------------|
| Store impressions, page views, installs (per source, per country) | ASC + Play Console | T1.1 |
| D1/D7/D30 retention (aggregate, by platform) | GA4 | T1.2, T1.3 |
| Session frequency, session duration | GA4 | T1.6 |
| Paywall shown count | GA4 | T1.4 (partial) |
| Install source (organic/paid, per channel) | ASC + Ads platforms | T1.2, T1.3 attribution |
| Subscription status, renewal, churn | Revenue dashboard | T1.5 |
| Paid ads performance (CPI, spend, installs per channel) | Ads platforms + cleaned CSVs | UA analysis |
| Social content performance (reach, ER, per post) | Social exports + audited CSVs | Social analysis |

### Chưa đo / cần setup

| Data | Cần gì | Block Tier nào | Priority |
|------|--------|---------------|---------|
| Aha moment event | Define aha moment + implement GA4 custom event | T2.1 | **P1** |
| `paywall_cta_tap` | GA4 custom event | T1.4 (làm chính xác hơn) | **P0** |
| `purchase_complete` | GA4 custom event | T1.4 | **P0** |
| `trial_start` | GA4 custom event | T1.4 | **P1** |
| `paywall_dismissed` | GA4 custom event | T2.6 | **P1** |
| Engagement score (composite) | Define formula + implement | T2.2 | **P2** |
| Social → store UTM tracking | UTM trên mọi social bio link + post link | T2.4 | **P2** |
| Noti → paywall conversion chain | Link `noti_opened` → `paywall_shown` events | T2.3 | **P2** |
| Install quality score (composite) | Define formula + implement | T2.7 | **P3** |

---

## 6. Attribution — Honest State

**Hiện tại: last-click proxy qua UTM + install source.**

| Khả năng | Hiện trạng |
|----------|-----------|
| Biết user đến từ kênh paid nào | ✅ Có — Ads platform attribution |
| Biết user đến từ organic search vs browse | ✅ Có — ASC/Play Console traffic source |
| Biết user đến từ social post nào | ❌ Không — UTM tracking incomplete |
| Multi-touch attribution (social impression + ad click + install) | ❌ Không — không có MMP (Adjust/AppsFlyer) |
| Halo effect (paid → organic lift) | ⚠️ Estimate only — time-series correlation (xem `ua-leader` Mode 3 Attribution) |

**Khi có MMP:** Upgrade lên multi-touch attribution. Đến lúc đó cập nhật file này + Tier 2 metrics.

**Methodology advanced nhất hiện có:** `ua-leader/references/attribution-model.md` — Incremental Lift Analysis, Cannibalization Detection. Dùng cho handoff Social → UA khi cần estimate.

---

## 7. Re-entry Trigger Ownership

Khi user lapse hoặc churn, re-entry có thể đến từ nhiều kênh. Bảng dưới map trigger type → dept sở hữu response.

| Trigger type | Dept sở hữu | Response | Ví dụ |
|-------------|------------|----------|-------|
| Remarketing ads | UA | Retargeting campaign cho lapsed/churned segment | Google/Meta remarketing |
| ASA brand defense | UA | Brand keyword bidding cho churned users searching lại | User search "mazii" sau khi churn |
| Brand recall via social | Social | Social content triggers memory → user quay lại | Bài viral làm user nhớ app |
| Win-back push sequence | In-App MKT | Notification campaign cho lapsed segment | "Bạn đã bỏ lỡ 50 từ mới tuần này" |
| Price drop / seasonal sale | Monetization | Discount offer cho churned subscribers | JLPT sale 30% off cho churned |
| Feature discovery announcement | Growth + In-App | New feature noti → re-onboarding flow | "OCR mới: chụp & tra từ" |

**Lưu ý:** Một user có thể nhận trigger từ nhiều dept cùng lúc. Để tránh spam:
- In-App MKT tuân thủ daily cap (2 noti/ngày thường, 3 noti/ngày sale)
- Remarketing ads không overlap với push timing (coordination UA ↔ In-App)
- Khi nhiều dept cùng target lapsed segment → Leader-MKT coordination
