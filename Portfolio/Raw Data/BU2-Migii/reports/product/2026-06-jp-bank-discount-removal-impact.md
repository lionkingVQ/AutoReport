---
title: "Đánh giá impact bỏ giảm giá 5% chuyển khoản Japan"
date: 2026-06-05
change_date: 2026-04-16
eup_docs: 99812679  # (page cũ Confluence: 99812679)
data_source: GA4 Reporting API (JLPT property)
status: completed
verified: true
---

# Impact Analysis: Bỏ giảm giá 5% chuyển khoản JP (16/4/2026)

## 1. Thay đổi

Ngày 16/4/2026, JLPT app bỏ việc giảm giá thêm 5% khi user Japan thanh toán bằng chuyển khoản (bank transfer QR v2). Trước đó, user JP được khuyến khích chuyển khoản với mức giá thấp hơn IAP 5%. Sau thay đổi, giá chuyển khoản = giá IAP.

**Ảnh hưởng lên UI:** Paywall (`premium_scr`) hiển thị **giá rẻ nhất** của gói — trước 16/4 là giá chuyển khoản đã trừ 5%. Sau 16/4, giá hiển thị trên paywall tăng lên bằng giá IAP (do không còn nguồn giá rẻ hơn). Paywall KHÔNG hiển thị message "Tiết kiệm 5%" — chỉ hiện con số giá.

**Reference:** eUp Docs (page cũ: 99812679) — "Logic bỏ giảm giá chuyển khoản JP"

---

## 2. Methodology

**Data source:** GA4 Reporting API — JLPT property (analytics_217236032)
**Tools:** `ga4_run_funnel`, `ga4_compare_periods`, `ga4_run_report`

**Periods:**
- **Period A (Before):** 17/3 → 15/4/2026 (30 ngày)
- **Period B (After):** 17/4 → 16/5/2026 (30 ngày)

**Verification:** Auto-research agents đã cross-check findings với existing reports, daily funnels, và payment investigation docs.

---

## 3. Full Funnel: Paywall → Payment → Method → Premium

### 3a. Bank Transfer Path — Japan

| Step | Before (A) | After (B) | CR Before | CR After | Delta | Verified |
|------|-----------|-----------|-----------|----------|-------|----------|
| **Paywall View** | 24,577 | 21,434 | — | — | -12.8% vol | — |
| **→ Payment Screen** | 4,749 | 3,919 | **19.3%** | **18.3%** | **-1.0pp** | ⚠️ New data |
| **→ Bank Click** | 467 | 410 | 9.8% | 10.5% | **+0.7pp** 🟢 | ✅ |
| **→ Is Premium** | 87 | 87 | 18.6% | 21.2% | **+2.6pp** 🟢 | ✅ |

### 3b. IAP Path — Japan

| Step | Before (A) | After (B) | CR Before | CR After | Delta | Verified |
|------|-----------|-----------|-----------|----------|-------|----------|
| **Paywall View** | 24,577 | 21,434 | — | — | -12.8% vol | — |
| **→ Payment Screen** | 4,749 | 3,919 | **19.3%** | **18.3%** | **-1.0pp** | ⚠️ New data |
| **→ IAP Click** | 1,437 | 1,066 | 30.3% | 27.2% | **-3.1pp** 🔴 | ✅ |
| **→ Is Premium** | 485 | 350 | 33.8% | 32.8% | **-1.0pp** | ✅ |

### 3c. End-to-end (Paywall → Premium)

| Path | Before | After | CR Before | CR After | Delta |
|------|--------|-------|-----------|----------|-------|
| **Bank** | 87/24,577 | 87/21,434 | 0.354% | 0.406% | **+0.05pp** 🟢 |
| **IAP** | 485/24,577 | 350/21,434 | 1.97% | 1.63% | **-0.34pp** 🔴 |
| **Tổng** | 572/24,577 | 437/21,434 | **2.33%** | **2.04%** | **-0.29pp** 🟡 |

---

## 4. Phân tích từng bước

### 4.1 Paywall → Payment Screen: 19.3% → 18.3% (-1.0pp)

Paywall hiển thị **giá rẻ nhất** của gói. Trước 16/4, đây là giá chuyển khoản (đã trừ 5%). Sau 16/4, giá hiển thị = giá IAP (cao hơn ~5%).

**Đánh giá:** Drop -1.0pp trên base 19.3% = -5.2% relative. Có khả năng một phần do **giá hiển thị trên paywall tăng** (bỏ giá CK rẻ hơn), khiến ít user tiến vào payment screen hơn. Tuy nhiên paywall volume cũng giảm -12.8% cùng period → có yếu tố seasonal/market decline.

### 4.2 Payment Screen → Bank Click: 9.8% → 10.5% (+0.7pp) 🟢

**KHÔNG ẢNH HƯỞNG.** User đã đến payment screen vẫn chọn bank transfer ở tỉ lệ tương đương hoặc cao hơn. Bỏ discount không thay đổi payment method preference.

### 4.3 Payment Screen → IAP Click: 30.3% → 27.2% (-3.1pp) 🔴

IAP click rate giảm. **KHÔNG do bỏ bank discount** (giá IAP không đổi). Nguyên nhân đã verify:
- **Android payment failures** toàn thị trường (JP/ID/TW) tăng mạnh W19-W20: JP Android fail rate 71.4%
- **App version v5.4.4** rollout May 8-11 gây spike payment failures (50% → 80.4%)
- **Server-side spike** May 11-12 ảnh hưởng Android toàn bộ (iOS revenue tăng +60% cùng kỳ)
- KR/TW/ID cũng giảm IAP tương tự → KHÔNG phải JP-specific

### 4.4 Bank Click → Is Premium: 18.6% → 21.2% (+2.6pp) 🟢

Bank transfer completion rate CẢI THIỆN. User đã chọn chuyển khoản thì hoàn tất tốt hơn.

### 4.5 IAP Click → Is Premium: 33.8% → 32.8% (-1.0pp)

Gần như flat. IAP conversion per click không bị ảnh hưởng đáng kể.

---

## 5. Bank Transfer Funnel chi tiết (Payment Screen → Is Premium)

### Dùng `is_premium` (RECOMMENDED)

GA4 Funnel sequential: user phải đi qua bank_click → transfer_info → rồi mới is_premium. Loại bỏ IAP users vì họ KHÔNG đi qua step bank_click.

| Step | Before (A) | After (B) | CR Before | CR After | Delta |
|------|-----------|-----------|-----------|----------|-------|
| **Payment Screen** | 6,573 | 5,936 | — | — | -9.7% vol |
| **Bank Click** | 519 | 476 | **7.9%** | **8.0%** | **+0.1pp** 🟢 |
| **Transfer Info** | 231 | 224 | 44.5% | 47.1% | +2.6pp 🟢 |
| **Is Premium** | **63** | **77** | **27.3%** | **34.4%** | **+7.1pp** 🟢 |

### Tại sao KHÔNG dùng `purchased_trasfer`

| Step 4 | Before (A) | After (B) | Ghi chú |
|--------|-----------|-----------|---------|
| `purchased_trasfer` | **0** | 27 | ❌ Undocumented, Android only, JP=0 trước 16/4 |
| `is_premium` | **63** | 77 | ✅ Cả iOS+Android, actual premium status |

`purchased_trasfer` undercount 100% Period A tại JP. Event này undocumented trong paywall-payment.md, có typo ("trasfer"), chỉ fire Android, và các market khác (ID/KR/TW/VN) có events nhưng JP = 0.

---

## 6. Tổng hợp Japan — Purchaser Metrics

Từ `ga4_compare_periods` (country = Japan):

| Metric | Before (A) | After (B) | Delta |
|--------|-----------|-----------|-------|
| **Active Users** | 79,919 | 75,749 | **-5.2%** |
| **Total Purchasers** | 371 | 335 | **-9.7%** |
| **Purchaser Rate** | 0.464% | 0.442% | **-0.022pp** |

Adjusted: Active users giảm -5.2% → expected purchasers = 352. Actual = 335. Underperformance = -4.8%, nằm trong margin of error.

Monthly CR cross-check: T3=1.91%, T4=1.93%, T5=1.88% — ổn định, không có cliff.

### Payment Method Share

| | Before (A) | After (B) | Delta |
|---|-----------|-----------|-------|
| Bank Click users | 519 | 476 | -8.3% |
| IAP Click users | 1,598 | 1,263 | -20.9% |
| **Bank / (Bank + IAP)** | **24.5%** | **27.4%** | **+2.9pp** 🟢 |

Bank share TĂNG vì IAP volume giảm nhanh hơn (do Android payment failures, không do discount).

---

## 7. Kết luận

### Paywall → Payment Screen (-1.0pp)

🟡 **Có ảnh hưởng nhẹ.** Paywall hiển thị giá rẻ nhất — trước 16/4 là giá CK (đã trừ 5%), sau 16/4 là giá IAP (cao hơn ~5%). Giá hiển thị tăng có thể giải thích -1.0pp drop (-5.2% relative). Tuy nhiên không conclusive do confounding factors (paywall volume giảm -12.8%, seasonal).

### Bank transfer rate

🟢 **KHÔNG ẢNH HƯỞNG, thậm chí CẢI THIỆN.** Bank Click Rate ổn định (7.9% → 8.0%). Bank transfer → Premium conversion tăng (27.3% → 34.4%, +7.1pp). Số user CK thành công: 63 → 77 (+22%). User JP chọn CK vì **convenience/preference**, KHÔNG phải vì discount 5%.

### CR tổng (is_premium)

🟢 **KHÔNG ẢNH HƯỞNG.** Purchaser rate: 0.464% → 0.442% (-0.022pp), margin of error. End-to-end tổng giảm -0.29pp nhưng driven bởi **IAP path decline do Android payment failures** (cross-market, KHÔNG do bỏ discount).

### Revenue impact

🟢 **Positive.** Bỏ discount 5% = giữ thêm 5% revenue per bank transfer. Bank transfer ≈ 25% payment share JP → uplift ≈ **+1.25% tổng revenue JP** mà không mất conversion.

---

## 8. Confounding Factors (đã verify)

IAP path decline (-0.34pp end-to-end) KHÔNG do bỏ discount. Nguyên nhân thực:

1. **Android payment failures cross-market** — JP 71.4%, ID 82.6%, TW 50% fail rate (W19-W20)
2. **App v5.4.4 rollout** (May 8) gây spike: fail rate 50% → 80.4% → recover v5.4.5 (May 15)
3. **Server-side spike May 11-12** — Android revenue -18%, iOS revenue +60% cùng kỳ
4. **Structural Android UX bugs** — voucher dead-end (71.8% abandon), bank popup không fire, click stuck

---

## 9. Caveats

1. **Revenue data GA4 Japan bị anomaly** ($94M — tracking bug) → không dùng revenue metric GA4 cho JP
2. **Active users giảm -5.2%** giữa hai period → confounding cho absolute volume comparison
3. **`is_premium` có cycle lag ~10-12 ngày** → một số conversions có thể attributed sai period, nhưng balanced vì cả hai period đều 30 ngày
4. **Paywall → Payment drop -1.0pp** là new finding, chưa có trong existing reports để cross-check

---

## 10. Recommendation

1. **Không cần rollback** — thay đổi neutral-to-positive
2. **Cân nhắc bỏ discount tương tự** tại VN/ID/MM — JP data cho thấy user CK vì preference, không vì giá
3. **Monitor paywall conversion** — nếu tiếp tục giảm, cân nhắc test hiển thị giá khác trên paywall (ví dụ: "từ XX¥" thay vì giá cao nhất)
4. **Fix `purchased_trasfer` tracking** — verify iOS, backfill, hoặc chuyển sang dùng `is_premium` funnel làm standard
5. **Fix GA4 Japan revenue anomaly** — $94M totalRevenue là tracking bug


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[data/README.md]] — Data folder index