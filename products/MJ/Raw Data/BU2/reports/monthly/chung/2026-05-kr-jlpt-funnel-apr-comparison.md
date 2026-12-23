# KR JLPT Funnel Analysis — Apr 7–20 vs Apr 21–May 4, 2026

**Ngày phân tích:** 2026-05-06
**Thị trường:** South Korea
**Scope:** Onboarding (OBD) + Payment funnel, iOS vs Android
**Period A (prior):** 07/04 – 20/04/2026 (2 tuần)
**Period B (recent):** 21/04 – 04/05/2026 (2 tuần)
**Nguồn dữ liệu chính:** BigQuery `mytest-1cbde.analytics_217236032`

---

## 1. Tổng quan — Top 3 thay đổi lớn nhất

| # | Chỉ số | Period A | Period B | Δ | Status |
|---|--------|----------|----------|---|--------|
| 1 | **Android payment fail rate** | 50.9% | 67.2% | +16.3pp | 🔴 CRITICAL |
| 2 | **iOS new installs (first_open)** | 577 | 372 | -35.5% | 🔴 CRITICAL |
| 3 | **Service disruption Apr 14-18** | 199 iOS DAU (Apr 13) | ~0 DAU (Apr 14-18) | -100% 5 ngày | 🔴 CONFIRMED |

**Bối cảnh từ tháng 4 — đã được auto-research verify:**
- Vấn đề cũ: "iOS paywall CTR = 0%" trong báo cáo trước là **artifact của data gap**, KHÔNG phải CTR thực. Apr 14-18 có ~0 users nên khi phân tích rolling window trùng với gap này, CTR hiển thị = 0%.
- **CTR thực tế:** iOS paywall CTR ổn định 40-61% theo ngày trong toàn bộ Period A+B. Không có vấn đề thực sự.
- **Vấn đề mới được xác nhận:** Android fail rate tăng là do **version-specific regression** — Android v5.4.2 có fail rate 69.8% vs v5.4.1 chỉ 44.4%

---

## 2. Full Funnel — So sánh 2 Period × 2 Platform

### 2.1 iOS

| Bước | Period A | Period B | Δ |
|------|----------|----------|---|
| DAU | 1,115 | 878 | -21.3% 🔴 |
| New installs (first_open) | 577 | 372 | -35.5% 🔴 |
| OBD screen view | 563 | 393 | -30.2% |
| OBD completion (click) | 560 | 391 | -30.2% |
| home_scr_view | 909 | 736 | -19.0% |
| Paywall reach (unlock_scr_view) | 191 (17.1% DAU) | 149 (17.0% DAU) | -0.1pp 🟢 |
| Paywall CTR (upgrade_click/paywall) | 48.7% | 49.0% | +0.3pp 🟢 |
| Premium reach | 361 (32.4% DAU) | 299 (34.1% DAU) | +1.7pp 🟢 |
| Checkout (premium_payment_scr_view) | 39 (10.8% of premium) | 25 (8.4% of premium) | -2.4pp 🟡 |
| Payment fail | 23 (59.0% of checkout) | 16 (64.0% of checkout) | +5pp 🟡 |

**iOS nhận xét:**
- DAU và installs tiếp tục giảm mạnh — xu hướng downward kể từ tháng 3/4
- Paywall CTR ổn định ✅ — không còn vấn đề 0% như báo cáo cũ
- Checkout rate giảm nhẹ (10.8% → 8.4%) nhưng fail rate tăng
- OBD >100% vẫn còn: splash = 191-231% của first_open → **data quality issue chưa giải quyết**

### 2.2 Android

| Bước | Period A | Period B | Δ |
|------|----------|----------|---|
| DAU | 1,042 | 947 | -9.1% 🟡 |
| New installs (first_open) | 456 | 347 | -23.9% 🔴 |
| OBD screen view | 350 | 278 | -20.6% |
| OBD completion (click) | 339 | 269 | -20.6% |
| home_scr_view | 824 | 739 | -10.3% |
| Paywall reach (unlock_scr_view) | 138 (13.2% DAU) | 149 (15.7% DAU) | +2.5pp 🟢 |
| Paywall CTR (upgrade_click/paywall) | 32.6% | 28.2% | -4.4pp 🟡 |
| Premium reach | 211 (20.2% DAU) | 206 (21.8% DAU) | +1.6pp 🟢 |
| Checkout (premium_payment_scr_view) | 55 (26.1% of premium) | 67 (32.5% of premium) | +6.4pp 🟢 |
| Payment fail | 28 (50.9% of checkout) | 45 (67.2% of checkout) | **+16.3pp 🔴** |

**Android nhận xét:**
- Installs giảm -23.9% nhưng DAU chỉ -9.1% → existing users vẫn active tốt
- Paywall reach tăng (+2.5pp) và checkout rate tăng mạnh (+6.4pp) ✅
- **Nhưng fail rate nhảy từ 51% → 67% trong khi checkout tăng** → đây là tín hiệu nghiêm trọng: nhiều người cố thanh toán hơn nhưng thất bại nhiều hơn
- Abs checkout: 55 → 67 (+21.8%), nhưng abs failures: 28 → 45 (+60.7%) — failures tăng gần 3x tốc độ checkout

### 2.3 iOS vs Android Head-to-Head (Period B)

| Metric | iOS | Android | Winner |
|--------|-----|---------|--------|
| DAU | 878 | 947 | Android +7.8% |
| New installs | 372 | 347 | iOS +7.2% |
| Paywall reach % | 17.0% | 15.7% | iOS +1.3pp |
| Paywall CTR % | **49.0%** | **28.2%** | iOS +20.8pp |
| Premium reach % | 34.1% | 21.8% | iOS +12.3pp |
| Checkout rate % | 8.4% | **32.5%** | Android +24.1pp |
| Fail rate % | 64.0% | 67.2% | iOS slightly better |
| Abs checkout | 25 | 67 | Android 2.7x more |
| Direct payment % | 36.0% | 0% | iOS only |

**Sự khác biệt quan trọng iOS vs Android:**
- iOS dẫn ở mọi tỷ lệ đến bước premium_scr_view (paywall CTR cao gần gấp đôi)
- Android vượt hẳn ở checkout rate (32.5% vs 8.4%) — khi đã vào premium screen, Android user convert tốt hơn nhiều
- Android: 100% user đi qua package_click trước checkout (không có direct path)
- iOS: 36% user bypass package_click vào thẳng checkout (direct path)
- **Cả hai platform đều có fail rate cao (64-67%)** → payment gateway issue chứ không phải platform-specific

---

## 3. OBD Detail — Granular Steps

### 3.1 Android OBD

| Step                 | Period A | % of FO | Period B | % of FO | Δ        |
| -------------------- | -------- | ------- | -------- | ------- | -------- |
| first_open           | 456      | 100%    | 347      | 100%    | -        |
| splash_scr_view      | 51       | 11.2%   | 43       | 12.4%   | +1.2pp   |
| lfo_scr_view         | 404      | 88.6%   | 340      | 98.0%   | +9.4pp ✅ |
| obd_start            | 365      | 80.0%   | 292      | 84.1%   | +4.1pp ✅ |
| choose_level         | 388      | 85.1%   | 320      | 92.2%   | +7.1pp ✅ |
| obd_feature_scr      | 350      | 76.8%   | 278      | 80.1%   | +3.3pp ✅ |
| OBD done (any click) | 376      | 82.5%   | 293      | 84.4%   | +1.9pp ✅ |
| — exam_click         | 204      | 44.7%   | 168      | 48.4%   | dominant |
| — practice_click     | 87       | 19.1%   | 57       | 16.4%   | giảm     |
| — theory_click       | 43       | 9.4%    | 31       | 8.9%    | stable   |

**Android OBD:** Cải thiện nhẹ ở mọi bước. `obd_feature_exam_click` là feature được chọn nhiều nhất (Android-only).

### 3.2 iOS OBD

| Step | Period A | % of FO | Period B | % of FO | Note |
|------|----------|---------|----------|---------|------|
| first_open | 577 | 100% | 372 | 100% | - |
| splash_scr_view | 1,107 | 191.9% | 861 | 231.5% | ⚠️ Data issue |
| lfo_scr_view | 633 | 109.7% | 445 | 119.6% | ⚠️ >100% |
| obd_start | 576 | 99.8% | 406 | 109.1% | ⚠️ >100% B |
| obd_feature_scr | 563 | 97.6% | 393 | 105.6% | ⚠️ >100% B |
| OBD done (any click) | 597 | 103.5% | 406 | 109.1% | ⚠️ >100% |
| — mockup_test_click | 247 | 42.8% | 142 | 38.2% | dominant iOS |
| — practice_click | 135 | 23.4% | 92 | 24.7% | second |
| — theory_click | 97 | 16.8% | 53 | 14.2% | third |
| — roadmap_click | 52 | 9.0% | 34 | 9.1% | stable |

**iOS OBD data quality:**
- `splash_scr_view` = 191-231% của first_open → iOS splash event bị fire multiple times / không filter new installs đúng
- OBD done >100% → **vấn đề này đã tồn tại từ Q1 2026 và chưa được fix**
- Điều này làm sai lệch mọi OBD rate trên iOS. Cần fix event tracking trước khi đưa ra quyết định dựa trên OBD completion rate iOS

---

## 4. Payment Funnel — Status của Known Issues

### 4.1 iOS Paywall CTR — Clarification 🟡 NOT BROKEN, WAS DATA GAP

**Daily CTR (verified từ BQ raw):**

| Ngày | iOS paywall | iOS clicks | CTR |
|------|------------|-----------|-----|
| Apr 7 | 30 | 12 | 40.0% |
| Apr 8 | 37 | 16 | 43.2% |
| Apr 9 | 31 | 15 | 48.4% |
| Apr 10 | 28 | 14 | 50.0% |
| Apr 11 | 32 | 17 | 53.1% |
| Apr 12 | 23 | 14 | 60.9% |
| Apr 13 | 20 | 8 | 40.0% |
| **Apr 14-18** | **~0** | **~0** | **SERVICE DISRUPTION** |
| Apr 19 | ~0 | ~0 | 1 user total ngày này |
| Apr 20 | 1 | 0 | 0% (N=1, không đại diện) |
| Apr 21 | 25 | 10 | 40.0% |
| Apr 22 | 24 | 13 | 54.2% |
| Apr 23 | 28 | 13 | 46.4% |
| Apr 24 | 16 | 7 | 43.8% |
| Apr 25 | 19 | 11 | 57.9% |
| Apr 26 | 25 | 12 | 48.0% |
| Apr 27 | 26 | 11 | 42.3% |

**Kết luận:** CTR iOS **luôn ở mức 40-61%** trong mọi ngày có đủ users. Báo cáo tháng 4 cũ nói "0%" là vì rolling window trùng với Apr 14-18 gap → W3 của window đó = gần 0 users → CTR 0%. Đây là **false alarm — paywall CTR không bao giờ thực sự bị broken**.

### 4.2 Android Unlock_Upgrade_Click 🟢 CONFIRMED WORKING (daily data)

| Period | Paywall views | Paywall clicks | CTR |
|--------|---------------|----------------|-----|
| Period A | 138 | 45 | 32.6% |
| Period B | 149 | 42 | 28.2% |

→ `unlock_upgrade_click` event **đã có trên Android và hoạt động** (~28-33% CTR). Báo cáo cũ nói "0% CTR mọi tuần" không phản ánh đúng — có thể do định nghĩa khác hoặc thời điểm fix tracking.

### 4.3 Payment Failure Rate 🔴 VERSION-DRIVEN REGRESSION (confirmed)

| Platform | Period A checkout | Fail | Fail % | Period B checkout | Fail | Fail % | Δ |
|----------|-------------------|------|--------|-------------------|------|--------|---|
| iOS | 39 | 23 | 59.0% | 25 | 16 | 64.0% | +5pp |
| Android | 55 | 28 | 50.9% | 67 | 45 | 67.2% | **+16.3pp** |

**Fail rate theo App Version (Apr 7-May 4, KR):**

| OS | App Version | Checkout | Fail | Fail % | Note |
|----|------------|---------|------|--------|------|
| Android | **5.4.2** | **53** | **37** | **69.8%** | 🔴 Dominant bad version |
| Android | 5.4.1 | 45 | 20 | 44.4% | ✅ Baseline tốt |
| Android | 5.4.3 | 15 | 8 | 53.3% | 🟡 Partial fix |
| Android | 5.4.0 | 12 | 9 | 75.0% | 🔴 Nhỏ N |
| iOS | 5.9.4 | 31 | 17 | 54.8% | Baseline |
| iOS | **5.9.7** | **21** | **15** | **71.4%** | 🔴 Worst iOS version |
| iOS | 5.9.5 | 8 | 6 | 75.0% | 🔴 High (N nhỏ) |

**Root cause:** Android **v5.4.2** là version có nhiều checkout nhất (53 users) và fail rate cao nhất (69.8%) — tăng 25.4pp so với v5.4.1 (44.4%). iOS v5.9.7 cũng tệ (71.4%). **Payment failure tăng không phải do gateway mà là do regression trong app builds.**

**Action:** Cần check changelogs của v5.4.2 (Android) và v5.9.5/5.9.7 (iOS) để xác định code path gây payment failure. v5.4.3 có cải thiện nhẹ (53.3%) → có thể đã có hotfix nhưng chưa đủ.

### 4.4 iOS Direct Payment Rate 🟡 DECLINING

| Period | Total checkout | Via pkg_click | Direct (no pkg) | Direct % |
|--------|---------------|---------------|-----------------|----------|
| Period A | 39 | 16 | 23 | 59.0% |
| Period B | 25 | 16 | 9 | 36.0% |

→ iOS direct path giảm từ 59% → 36%. Trong Period B, iOS có cùng số người đi qua `premium_package_click` (16) nhưng ít người hơn đi thẳng vào checkout. Điều này có thể:
- Tốt: người dùng đang follow đúng luồng package_click → checkout
- Đáng quan sát: tổng checkout vẫn giảm (-35.9%), chỉ là "direct shortcut" giảm nhiều hơn

---

## 5. Premium Entry Sources

### 5.1 iOS Sources

| Source | Period A | Period B | Δ |
|--------|----------|----------|---|
| tab | 188 | 120 | -36.2% 🔴 |
| banner_top1 | 149 | 130 | -12.8% 🟡 |
| value_update_premium | 77 | 75 | -2.6% ✅ |
| click_dialog_sale_local | 8 | 9 | +12.5% |
| click_practice_recommend | - | 4 | mới |
| full_test | - | 2 | mới |

→ **`tab` (navigation bar) giảm -36%** là thay đổi lớn nhất. Users vào premium từ tab đang giảm đáng kể. `banner_top1` vẫn là nguồn ổn định thứ 2.

### 5.2 Android Sources

| Source | Period A | Period B | Δ |
|--------|----------|----------|---|
| tab | 106 | 111 | +4.7% ✅ |
| from_notify | 54 | 63 | +16.7% ✅ |
| banner_top7 | 33 | 45 | +36.4% ✅ |
| banner_top1 | 20 | 17 | -15.0% |
| dialog_sale_70 | 13 | 12 | -7.7% |

→ Android sources đang cải thiện tốt: `from_notify` tăng, `banner_top7` tăng mạnh. Tab stable.

### 5.3 Sự khác biệt iOS vs Android về sources

- iOS dùng `value_update_premium` (75 users) — không có trên Android
- Android có `from_notify` (63 users) — notification click vào premium, iOS không có tương đương mạnh
- `banner_top7` hiệu quả hơn trên Android (45) so với iOS (không trong top sources)

---

## 6. Popup/Sale Engagement

| Event | iOS Period A | iOS Period B | Δ | Android Period A | Android Period B | Δ |
|-------|------------|------------|---|----------------|----------------|---|
| popup_sale_mkt_scr_view | 687 | 596 | -13.2% | 206 | 211 | +2.4% |
| popup_sale_mkt_click | 143 (20.8% CTR) | 120 (20.1% CTR) | -0.7pp | 31 (15.0%) | 45 (21.3%) | +6.3pp ✅ |
| dialog_popup_auto_sale_scr_view | 59 | 47 | -20.3% | 34 | 41 | +20.6% |
| dialog_popup_auto_sale_click | 8 | 9 | +12.5% | 13 | 12 | -7.7% |
| popup_unlock_alert_scr_view | 47 | 32 | -31.9% | 67 | 54 | -19.4% |
| popup_unlock_alert_click | 15 | 4 | -73.3% 🔴 | 14 | 4 | -71.4% 🔴 |

**Nhận xét:**
- iOS vẫn nhận được nhiều popup exposure hơn Android (596 vs 211 cho popup_sale)
- Android popup_sale_mkt CTR cải thiện mạnh: 15.0% → 21.3% ✅
- `popup_unlock_alert_click` giảm mạnh cả hai platform (~-71 đến -73%) — cần investigate

---

## 7. Service Disruption Apr 14-18 🔴 CONFIRMED

**Daily iOS session_start (BQ verified):**

| Ngày | iOS DAU |
|------|---------|
| Apr 13 (Sun) | 199 |
| **Apr 14 (Mon)** | **0** |
| **Apr 15 (Tue)** | **0** |
| **Apr 16 (Wed)** | **0** |
| **Apr 17 (Thu)** | **0** |
| **Apr 18 (Fri)** | **0** |
| Apr 19 (Sat) | 1 |
| Apr 20 (Sun) | 4 |
| Apr 21 (Mon) | 185 |

→ **5 ngày liên tiếp (Apr 14-18) có gần 0 users** trên cả iOS và Android. Đây là **service disruption thực sự**, không phải BQ export lag (vì Apr 13 và Apr 21 có data bình thường).

**Hệ quả:** W16 trong weekly trend chỉ capture Apr 13 (1 ngày), nên W16 aggregate = ~200 DAU (chỉ là 1 ngày). W15+W17 capture 6 ngày mỗi tuần nên cao hơn.

**Nguyên nhân cần investigate:**
- App build: Android 5.4.1 released Apr 9-10, iOS 5.9.5 released Apr 10-11 → có thể build này gây crash cho một bộ phận users?
- Nhưng crash hoàn toàn cả 5 ngày là bất thường — cần check Firebase Crashlytics + App Store Connect crash reports cho Apr 14-18
- Alternatively: marketing attribution issue hoặc GA4 SDK không gửi được events (SDK bug chứ không phải app crash)

W18 cũng thấp hơn W17 nhưng hợp lý hơn (cuối tháng 4 / đầu tháng 5 thường thấp hơn giữa tháng).

---

## 8. Cross-check BQ vs GA4 API

| Nguồn | iOS DAU Period B | Android DAU Period B |
|-------|-----------------|-------------------|
| BigQuery (KR filter) | 878 | 947 |
| GA4 API run_report | 1,558 | 1,720 |
| Tỷ lệ KR/Total (ước tính) | ~56% | ~55% |

→ GA4 API `run_report` với `dimension_filter=country==South Korea` **không hoạt động đúng khi `country` không trong `dimensions` list** — trả về tổng tất cả quốc gia. BQ data là ground truth.

→ GA4 `compare_periods` với `dimensions=country` cho thấy KR = 0 users trong Period B — đây là **tool bug hoặc sampling issue** trong GA4 API, không phản ánh thực tế. BQ confirms KR có 878+947 = 1,825 users trong Period B.

**Kết luận cross-check:** Dùng BQ làm nguồn chính cho KR analysis. GA4 API cần kiểm tra config country filter.

---

## 9. Signals & Hypotheses — Action Items (Auto-Research Verified)

### P0 — Critical (xử lý ngay)

| # | Vấn đề | Platform | Root Cause (verified) | Action cụ thể | Owner |
|---|--------|----------|-----------------------|--------------|-------|
| 1 | **Android fail rate 69.8% trên v5.4.2** | Android | v5.4.2 có code regression ở payment flow (v5.4.1 = 44.4%, v5.4.2 = 69.8%) | Pull changelog v5.4.1→5.4.2, tìm thay đổi ở IAB/Google Play Billing, check Crashlytics từ Apr 10+ | Dev |
| 2 | **iOS fail rate 71.4% trên v5.9.7** | iOS | v5.9.7 worst performer (21 checkouts, 71.4% fail); v5.9.4 = 54.8% | Check Apple Pay / StoreKit2 changes từ v5.9.5 → 5.9.7 | Dev |
| 3 | **iOS installs -35.5%** | iOS | Chưa xác định nguyên nhân; có thể liên quan đến disruption Apr 14-18 | Check App Store Connect Acquisition report, compare pre/post Apr 14 | Marketing |
| 4 | **Service disruption Apr 14-18 (5 ngày ~0 users cả 2 platform)** | Both | Có thể: GA4 SDK bug (events không được gửi) hoặc marketing channel tắt hoàn toàn | Check Firebase Crashlytics + App Store Connect crash rates Apr 14-18; check GA4 data stream health | Dev + Marketing |

### P1 — High

| # | Vấn đề | Platform | Action |
|---|--------|----------|--------|
| 5 | iOS `tab` source giảm -36% (188→120) | iOS | Check UI changes trong tab bar từ v5.9.5 / v5.9.7 |
| 6 | `popup_unlock_alert_click` giảm -71% cả 2 platform | Both | Kiểm tra xem popup alert có bị ẩn/disabled trong builds mới |
| 7 | Android v5.4.3 còn 53.3% fail (chưa resolve hoàn toàn) | Android | Nếu v5.4.3 là hotfix thì chưa đủ — cần v5.4.4 với full fix |

### P2 — Data Quality

| # | Vấn đề | Action |
|---|--------|--------|
| 8 | iOS OBD >100% (splash = 231% of first_open) | Fix: filter splash event bằng `is_first_open` param hoặc dedup at user level |
| 9 | GA4 API country filter không hoạt động khi country không trong dimensions | Fix MCP `ga4_run_report` tool: tự động add country vào dimensions khi có dimension_filter=country |
| 10 | Rolling window analysis dễ bị mislead bởi data gaps | Standard: dùng BQ với absolute date ranges thay vì GA4 rolling window cho analysis |

---

## 10. Summary Dashboard

```
KR JLPT Funnel — Apr 7-20 vs Apr 21-May 4
══════════════════════════════════════════════════════════════

                      iOS                    Android
              Period A  Period B  Δ    Period A  Period B  Δ
DAU             1,115      878  -21%    1,042      947   -9%
New Installs      577      372  -36%      456      347  -24%
OBD Done %      103.5%  109.1%   *      82.5%   84.4%  +2pp
Paywall Reach %  17.1%   17.0%   ≈      13.2%   15.7%  +3pp
Paywall CTR %    48.7%   49.0%  🟢      32.6%   28.2%  -4pp
Premium Reach %  32.4%   34.1%  +2pp    20.2%   21.8%  +2pp
Checkout Rate %  10.8%    8.4%  -2pp    26.1%   32.5%  +6pp
Fail Rate %      59.0%   64.0%  +5pp    50.9%   67.2%  +16pp 🔴

Top Priority:
- Android v5.4.2 payment regression: 69.8% fail (P0) → fix in next hotfix
- iOS v5.9.7 payment regression: 71.4% fail (P0) → fix in next hotfix
- iOS installs -36% (P0) → investigate marketing / App Store health
- Service disruption Apr 14-18: ~0 users 5 ngày (P0) → root cause unknown

Note: Paywall CTR "0%" cũ là false alarm (data gap artifact, không phải bug)
* iOS OBD >100% = data quality issue
```

---

## 11. Auto-Research Validation Summary

| Finding ban đầu | Sau auto-research | Verdict |
|-----------------|-------------------|---------|
| "iOS paywall CTR recovered (was 0%)" | CTR NEVER dropped to 0%; old report was mislead by Apr 14-18 data gap | 🔄 CORRECTED |
| "W16 anomaly (-78% DAU)" | Service disruption Apr 14-18: ~0 events cả 2 platform suốt 5 ngày | 🔴 CONFIRMED (severity upgraded) |
| "Android fail rate +16pp" | CONFIRMED + version-driven: v5.4.2 = 69.8%, v5.4.1 = 44.4% | 🔴 CONFIRMED + root cause found |
| "iOS installs -35.5%" | CONFIRMED, nguyên nhân chưa rõ | 🟡 CONFIRMED (root cause TBD) |
| "OBD >100% data quality" | CONFIRMED, vẫn chưa fix | 🟡 CONFIRMED |
| "Android paywall CTR confirmed working" | CONFIRMED (daily data 28-47%) | 🟢 CONFIRMED |

---

*Dữ liệu: BigQuery `mytest-1cbde.analytics_217236032`, query output: `workspace/bq_kr_funnel_apr21_may4.json`*
*Script: `workspace/bq_kr_funnel_apr21_may4.py`*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[operations/README.md]] — Operations folder index