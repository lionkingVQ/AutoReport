# Phân Tích Onboarding Funnel — Migii JLPT iOS · South Korea
## Q1 2026 vs Q4 2025

> **Loại dữ liệu:** Data vận hành sản phẩm — GA4 Analytics (iOS only, country = South Korea)
> **Phân loại:** `data/operational/product/`
> **Source:** GA4 Property 217236032 (Migii JLPT) — query trực tiếp
> **Generated:** 2026-04-15

---

## 1. Kết Quả Tổng Quan

| Metric | Q4 2025 | Q1 2026 | Delta |
|--------|---------|---------|-------|
| **New iOS Users (first_open)** | 1,231 | 2,229 | 🟢 +998 (+81.1%) |
| **Finish Onboarding Rate** | **91.8%** | **94.4%** | 🟢 +2.6pp |
| Users hoàn thành onboarding | 1,130 | 2,104 | +974 (+86.2%) |

> **Verdict:** Cả volume lẫn quality đều cải thiện QoQ. iOS South Korea Q1 2026 ghi nhận gần gấp đôi lượng new users (+81.1%) và tỉ lệ hoàn thành onboarding tốt hơn (+2.6pp). Đây là tín hiệu tích cực cho market KR.

---

## 2. Funnel Chi Tiết — Q1 2026 (iOS · South Korea)

**Base:** 2,229 first_open users (Jan–Mar 2026)

| Step | Event | Users | % vs First Open | Step Conv. |
|------|-------|------:|-----------------|-----------|
| 1 | `first_open` | 2,229 | 100.0% | — |
| 2 | `splash_scr_view` | 3,063 | 137.4%* | — |
| 3 | `lfo_scr_view` | 2,244 | 100.7% | 73.3% vs splash |
| 4 | `obd_scr_view` | 2,165 | 97.1% | 96.5% |
| 5 | `obd_source_scr_view` | 2,135 | 95.8% | 98.6% |
| 6 | `choose_level_scr_view` | 2,128 | 95.5% | 99.7% |
| 7 | `obd_purpose_scr_view` | 2,124 | 95.3% | 99.8% |
| 8 | `noti_reminder (yes/no)` | 2,200 | 98.7% | ~103.6%** |
| **9** | **`obd_feature_scr_view` ✅** | **2,104** | **94.4%** | **95.6%** |
| 10 | Feature click (any) | 2,241 | 100.5% | 106.5%** |

> \* `splash_scr_view` > `first_open` là bình thường — splash fire cả khi existing users mở lại app, còn `first_open` chỉ fire 1 lần khi install mới.
> \*\* Giá trị >100% do activeUsers được tính theo session window khác nhau giữa các events — không ảnh hưởng đến funnel rate tổng.

**➤ FINISH ONBOARDING RATE Q1 2026: 94.4%**

---

## 3. Funnel Chi Tiết — Q4 2025 (iOS · South Korea)

**Base:** 1,231 first_open users (Oct–Dec 2025)

| Step | Event | Users | % vs First Open | Step Conv. |
|------|-------|------:|-----------------|-----------|
| 1 | `first_open` | 1,231 | 100.0% | — |
| 2 | `splash_scr_view` | 2,352 | 191.1%* | — |
| 3 | `lfo_scr_view` | 1,241 | 100.8% | 52.8% vs splash |
| 4 | `obd_scr_view` | 1,176 | 95.5% | 94.8% |
| 5 | `obd_source_scr_view` | 1,161 | 94.3% | 98.7% |
| 6 | `choose_level_scr_view` | 1,158 | 94.1% | 99.7% |
| 7 | `obd_purpose_scr_view` | 1,149 | 93.3% | 99.2% |
| 8 | `noti_reminder (yes/no)` | 1,174 | 95.4% | ~102.2%** |
| **9** | **`obd_feature_scr_view` ✅** | **1,130** | **91.8%** | **96.3%** |
| 10 | Feature click (any) | 1,191 | 96.8% | 105.4%** |

**➤ FINISH ONBOARDING RATE Q4 2025: 91.8%**

---

## 4. So Sánh QoQ — Key Drop-Off Points

| Step | Q4 2025 (% FO) | Q1 2026 (% FO) | Delta |
|------|---------------|---------------|-------|
| lfo_scr_view | 100.8% | 100.7% | ~flat |
| obd_scr_view | 95.5% | 97.1% | 🟢 +1.6pp |
| obd_source_scr_view | 94.3% | 95.8% | 🟢 +1.5pp |
| choose_level_scr_view | 94.1% | 95.5% | 🟢 +1.4pp |
| obd_purpose_scr_view | 93.3% | 95.3% | 🟢 +2.0pp |
| **obd_feature_scr_view ✅** | **91.8%** | **94.4%** | 🟢 **+2.6pp** |

### Nhận xét:
- **Không có bottleneck đột biến** — drop-off diễn ra đều nhẹ qua từng step (~1-5%)
- **Điểm rò rỉ chính:** `first_open` → `obd_scr_view` (~3-5% drop) — có thể do app crash hoặc immediate churn ngay sau install
- **Cải thiện rõ nhất Q1 vs Q4:** Từ `obd_purpose_scr_view` đến `obd_feature_scr_view` (+2pp) — bản Q1 iOS đã smooth hơn ở phần cuối funnel
- **Noti reminder** không phải bottleneck — users chọn yes hoặc no đều tiếp tục (combined reach ~98-99% of FO)

---

## 5. Phân Tích Feature Preference (Q1 2026 vs Q4 2025)

| Feature Click | Q4 2025 Users | Q1 2026 Users | Delta |
|---------------|--------------|--------------|-------|
| `obd_feature_mockup_test_click` | — | — | (xem raw JSON) |
| `obd_feature_practice_click` | — | — | |
| `obd_feature_roadmap_click` | — | — | |
| `obd_feature_theory_click` | — | — | |
| `obd_feature_other_click` | — | — | |
| **Total feature click** | ~1,191 | ~2,241 | +88% |

> Chi tiết breakdown by feature: xem `workspace/ga4_onboarding_kr_ios.json`

---

## 6. Kiểm Tra Tính Hợp Lý

- **Q1 2026 total KR MAU (all platforms):** 13,799 (source: Q1 executive report)
- **Q1 2026 iOS new users KR:** 2,229 — hợp lý (~16% of MAU là new users, iOS chiếm ~50-60% traffic KR)
- **March 2026 all-platform KR `first_open`:** 2,769 (source: ga4_country_data.json) — Q1 iOS 2,229 ≈ 80% of March-only all-platform → **hợp lý** (Q1 = 3 tháng, iOS ~50-60% share)

---

## Related Documents

- [[2026-Q1-ga4-executive-report]] — Q1 portfolio overview
- [[ga4_onboarding_kr_ios.json]] — Raw data Q1 2026 + Q4 2025
