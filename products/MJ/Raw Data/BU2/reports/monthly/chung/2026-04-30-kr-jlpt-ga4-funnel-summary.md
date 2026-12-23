# GA4 KR JLPT Funnel Analysis — April 2026

**Period:** Apr 3–30, 2026 (28 days) | **Region:** Korea (KR) | **App:** JLPT
**Data Source:** GA4 Report (18,901 rows, daily granularity)

---

## Executive Summary

iOS showing severe funnel degradation with paywall CTR collapsing to 0% in W3 and zero payment events across all weeks. Android more stable on DAU but faces zero click-through on paywall and virtually no payment volume (2 events in 28 days). **Critical: Revenue funnel is broken on both platforms as of W3–W4.**

---

## 1. WEEKLY FUNNEL METRICS (Daily Avg Users)

### iOS

| Event | W1 (Apr 3–9) | W2 (Apr 10–16) | W3 (Apr 17–23) | W4 (Apr 24–30) | Change |
|-------|--------|--------|--------|--------|---------|
| session_start (DAU) | 232 | 195 | 161 | 150 | -35% |
| first_open (New Install) | 99 | 79 | 57 | 52 | -47% |
| obd_feature_scr_view (OBD Done) | 104 | 82 | 64 | 55 | -47% |
| home_scr_view (Home) | 195 | 161 | 138 | 128 | -34% |
| unlock_scr_view (Paywall) | 37 | 28 | 24 | 16 | -57% |
| unlock_upgrade_click (Upgrade Click) | 13 | 5 | 0 | 0 | -100% |
| premium_scr_view (Premium) | 68 | 47 | 44 | 33 | -51% |
| premium_package_click (Pkg Click) | 0 | 0 | 0 | 0 | — |
| premium_payment_scr_view (Checkout) | 0 | 0 | 0 | 0 | — |
| dialog_payment_fail_scr_view (Pay Fail) | 0 | 0 | 0 | 0 | — |

**Pattern:** Consistent decline across all metrics. **Critical:** Upgrade clicks dropped from 13 → 5 → 0 between W1–W3, indicating W3 introduced a breaking change.

---

### Android

| Event | W1 (Apr 3–9) | W2 (Apr 10–16) | W3 (Apr 17–23) | W4 (Apr 24–30) | Change |
|-------|--------|--------|--------|--------|---------|
| session_start (DAU) | 176 | 213 | 188 | 192 | +9% |
| first_open (New Install) | 42 | 69 | 47 | 56 | +33% |
| obd_feature_scr_view (OBD Done) | 35 | 58 | 40 | 47 | +34% |
| home_scr_view (Home) | 146 | 173 | 156 | 157 | +8% |
| unlock_scr_view (Paywall) | 10 | 29 | 19 | 24 | +140% |
| unlock_upgrade_click (Upgrade Click) | 0 | 0 | 0 | 0 | — |
| premium_scr_view (Premium) | 21 | 37 | 33 | 31 | +48% |
| premium_package_click (Pkg Click) | 0 | 2 | 0 | 2 | — |
| premium_payment_scr_view (Checkout) | 0 | 2 | 0 | 2 | — |
| dialog_payment_fail_scr_view (Pay Fail) | 0 | 0 | 0 | 0 | — |

**Pattern:** Healthier DAU trend (+9% net) but **zero paywall CTR across all 4 weeks.** Payment events extremely sparse (2 total).

---

## 2. CONVERSION RATIO ANALYSIS

### iOS Conversion Rates

| Metric | W1 | W2 | W3 | W4 | Trend |
|--------|--------|--------|--------|--------|---------|
| **OBD Rate** (OBD Done / New Install) | 104.5% | 104.0% | 112.1% | 105.8% | ✓ Stable |
| **Paywall Hit Rate** (Paywall / DAU) | 16.0% | 14.2% | 14.9% | 10.7% | ⚠ Declining -28.4% (W3→W4) |
| **Paywall CTR** (Upgrade Click / Paywall) | 35.9% | 18.6% | **0.0%** | **0.0%** | 🔴 **-100% (W2→W3)** |
| **Premium Conversion** (Checkout / Premium) | 0.0% | 0.0% | 0.0% | 0.0% | 🔴 **No events** |
| **Payment Fail Rate** (Fail / Checkout) | N/A | N/A | N/A | N/A | 🔴 **No data** |

**Key Issue:** Paywall CTR fell 48.3% in W2, then **completely collapsed (-100%)** in W3 and stayed at 0% in W4.

---

### Android Conversion Rates

| Metric | W1 | W2 | W3 | W4 | Trend |
|--------|--------|--------|--------|--------|---------|
| **OBD Rate** (OBD Done / New Install) | 84.3% | 85.0% | 84.8% | 83.8% | ✓ Stable |
| **Paywall Hit Rate** (Paywall / DAU) | 5.7% | 13.6% | 9.9% | 12.4% | 🟡 **Volatile (±27–139%)** |
| **Paywall CTR** (Upgrade Click / Paywall) | **0.0%** | **0.0%** | **0.0%** | **0.0%** | 🔴 **Zero all 4 weeks** |
| **Premium Conversion** (Checkout / Premium) | 0.0% | 6.6% | 0.0% | 7.9% | 🟡 **Unreliable (sparse)** |
| **Payment Fail Rate** (Fail / Checkout) | N/A | N/A | N/A | N/A | 🔴 **No data** |

**Key Issue:** Zero paywall CTR across all weeks suggests button is **not instrumented or functional.** Premium conversion data too sparse (2 events total) to be reliable.

---

## 3. WEEK-OVER-WEEK TRENDS (>15% Change Highlighted)

### iOS

| Period | Metric | Change | Status |
|--------|--------|--------|--------|
| W1→W2 | Paywall CTR | **-48.3%** | 🔴 Major drop |
| W2→W3 | Paywall CTR | **-100.0%** | 🔴 Collapsed |
| W3→W4 | Paywall Hit Rate | **-28.4%** | 🔴 Declining |
| W2→W3 | OBD Rate | +7.8% | Acceptable variance |
| W1→W4 | DAU | **-35.2%** | 🔴 Sustained decline |

---

### Android

| Period | Metric | Change | Status |
|--------|--------|--------|--------|
| W1→W2 | Paywall Hit Rate | **+139.5%** | 🟡 Volatile spike |
| W2→W3 | Paywall Hit Rate | **-27.3%** | 🟡 Sharp correction |
| W3→W4 | Paywall Hit Rate | **+26.1%** | 🟡 Swinging back up |
| W2→W3 | Premium Conversion | **-100.0%** | 🟡 Too sparse to interpret |
| W1→W4 | DAU | +9.1% | ✓ Stable/growing |

---

## 4. CRITICAL FINDINGS

### 🔴 BLOCKING ISSUES

**Issue 1: iOS Paywall CTR Collapsed in W3**
- W1: 35.9% (13 clicks / 37 paywall views)
- W2: 18.6% (5 clicks / 28 paywall views)  
- W3–W4: 0.0% (0 clicks / 24–16 paywall views)
- **Impact:** Zero upgrade button interactions for 2 consecutive weeks = revenue blocked
- **Root Cause:** Likely iOS app update in W3 that removed or broke the "unlock_upgrade_click" tracking/button

**Issue 2: Zero Payment Completions on Both Platforms**
- iOS: 0 checkout events in 28 days (0% of paywall visitors)
- Android: 2 checkout events in 28 days (0.1% of paywall visitors)
- **Impact:** Revenue generation negligible
- **Root Cause:** Payment flow broken, or paywall funnel doesn't progress to checkout

**Issue 3: iOS DAU Declining -35% (4-week trend)**
- Week 1: 232 daily active users
- Week 4: 150 daily active users
- **Pattern:** Consistent decline every week (232 → 195 → 161 → 150)
- **Impact:** Engagement/retention issue; not seasonal
- **Root Cause:** Unknown; correlate with app updates, marketing pauses, or product changes

### 🟡 MEDIUM PRIORITY ISSUES

**Issue 4: Android Paywall Hit Rate Volatility**
- Swings: 5.7% (W1) → 13.6% (W2) → 9.9% (W3) → 12.4% (W4)
- **Pattern:** Large spikes and corrections suggest inconsistent onboarding flow or test variations
- **Action:** Investigate if A/B tests were running; check paywall placement changes

**Issue 5: Zero Paywall CTR on Android (All 4 Weeks)**
- Unlike iOS, Android never had paywall clicks—suggesting tracking gap or button never existed
- **Action:** Verify if Android app has paywall upgrade button implemented; check GA4 event configuration

**Issue 6: Data Quality — OBD Rate >100% on iOS**
- Range: 104–112% (should max at 100%)
- **Root Cause:** Event duplication, or OBD screen can be triggered multiple times per install
- **Action:** Audit GA4 event deduplication rules

### ✓ POSITIVE NOTES

- **Android OBD Rate:** Stable at 84–85% (good onboarding completion)
- **Paywall Hit Rate (iOS):** Still reaching 10–16% of DAU despite decline
- **Android DAU Trend:** Positive (+9% over period), suggesting growth potential

---

## 5. ROOT CAUSE HYPOTHESIS

| Component | Issue | Evidence | Priority |
|-----------|-------|----------|----------|
| **iOS App (W3 build)** | Paywall upgrade button broken/removed | CTR: 35.9% → 0% on W2→W3 | 🔴 P0 |
| **Payment Gateway** | Stripe/Apple Pay integration failing | 0 events in 28 days across both platforms | 🔴 P0 |
| **GA4 Event Tracking** | unlock_upgrade_click not sent on Android | 0 clicks all 4 weeks vs. 13–5 on iOS W1–W2 | 🔴 P0 |
| **Android App** | Paywall upgrade button not implemented | 0 clicks across all weeks | 🔴 P0 |
| **iOS Retention** | Onboarding or engagement issue | DAU -35% over 4 weeks | 🟡 P1 |

---

## 6. IMMEDIATE ACTIONS

### Today (Severity: CRITICAL)
1. **Check iOS W3 app release notes:**
   - What changed in paywall/payment UI?
   - Was "unlock_upgrade_click" event tracking added/modified?
   - Compare W2 vs. W3 APK/build changes
   
2. **Verify GA4 event configuration:**
   - Confirm "unlock_upgrade_click" event is defined and being sent
   - Confirm "premium_payment_scr_view" event is being sent
   - Check if events are being filtered out by GA4 rules

3. **Check payment gateway logs (Stripe/Apple Pay/Google Pay):**
   - Are payment requests being received at all?
   - Any error patterns in W3–W4?
   - Confirm webhook failures not masking payment events

### This Week (Severity: HIGH)
4. **Debug paywall flow on both platforms:**
   - Add logging to paywall screen to capture user interactions
   - Verify upgrade button is visible and clickable (iOS & Android)
   - Trace user path from paywall → checkout → payment processor

5. **A/B test paywall redesign:**
   - If W3 redesign caused the collapse, test rollback
   - Compare CTR before/after design change

### Going Forward
6. **Set conversion funnel alerts:**
   - Alert if paywall hit rate < 10% (iOS) or < 5% (Android)
   - Alert if paywall CTR < 20% (iOS) or shows 0% for >1 week
   - Alert if daily checkout events < 1

---

## 7. DATA QUALITY NOTES

- **Coverage:** 28-day period, 4 complete weeks (Apr 3–30)
- **Sample Size:** 18,901 total rows parsed from GA4
- **Events Tracked:** 197 unique events (filtered to 10 funnel events)
- **Platforms:** iOS, Android (web data excluded from analysis)
- **Anomalies:**
  - OBD rate >100% on iOS (event duplication suspected)
  - Payment event volume extremely low relative to paywall traffic (0.1% on both platforms)
  - Android "unlock_upgrade_click" events absent for entire period (tracking gap or not implemented)

---

## 8. QUESTIONS FOR PRODUCT/ENG TEAM

1. **iOS:** What changed between W2 and W3 app releases related to paywall?
2. **Android:** Is the paywall upgrade button implemented and instrumented with GA4 tracking?
3. **Payment:** Are payment requests being sent to Stripe/Apple Pay? Any errors?
4. **Data:** When was GA4 property configured for JLPT app? Any recent tracking changes?
5. **Business:** What is the target paywall hit rate? Target paywall CTR? Target premium conversion rate?

---

## Summary Metrics Reference

**iOS Status:** 🔴 CRITICAL
- DAU: 232 → 150 (-35%)
- Paywall Hit: 16.0% → 10.7% (-33%)
- Paywall CTR: 35.9% → 0% (-100%)
- Checkout Events: 0

**Android Status:** 🟡 AT RISK
- DAU: 176 → 192 (+9%)
- Paywall Hit: 5.7% → 12.4% (volatile)
- Paywall CTR: 0% (all weeks)
- Checkout Events: 2 total

**Recommendation:** Halt any non-critical feature work. Focus engineering on (1) iOS W3 regression, (2) payment flow debugging, (3) Android paywall instrumentation.


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[operations/README.md]] — Operations folder index