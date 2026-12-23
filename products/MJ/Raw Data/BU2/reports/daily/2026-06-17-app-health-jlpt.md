# 📊 App Health Daily Report — Migii JLPT

**Ngày:** 2026-06-17 | **Data freshness:** Android = 06-14, iOS = by version (latest: 6.0.6)
**Ngưỡng Google:** Crash < 1.2% | ANR < 0.47%

---

## 1. Android Vitals — Tổng quan

### Crash Rate (aggregate)

| Ngày | Crash Rate | User-Perceived | Users | Trend |
|---|---|---|---|---|
| 06-14 (mới nhất) | 0.11% | 0.08% | 7,000 | — |
| 06-13 | 0.12% | 0.09% | 7,000 | |
| 06-12 | 0.14% | 0.09% | 7,000 | |
| 06-11 | 0.08% | 0.08% | 7,000 | |
| 06-10 | 0.12% | 0.10% | 7,000 | |
| 06-09 | 0.16% | 0.13% | 7,000 | |
| 06-08 | 0.20% | 0.14% | 7,000 | |

**So sánh:**
- **Hôm nay (06-14) vs hôm qua (06-13):** 0.11% vs 0.12% → ↓ giảm 8% ✅
- **Hôm nay vs 7-day avg (06-08→06-14):** 0.11% vs 0.13% → ↓ dưới trung bình 15% ✅
- **Status:** 🟢 Crash rate ổn định, dưới ngưỡng Google (1.2%) rất xa

### ANR Rate (aggregate)

| Ngày | ANR Rate | User-Perceived | Users | Trend |
|---|---|---|---|---|
| 06-14 (mới nhất) | 0.59% | 0.33% | 7,000 | — |
| 06-13 | 0.77% | 0.55% | 7,000 | |
| 06-12 | 0.90% | 0.53% | 7,000 | |
| 06-11 | 0.73% | 0.35% | 7,000 | |
| 06-10 | 0.91% | 0.36% | 7,000 | |
| 06-09 | 1.06% | 0.46% | 7,000 | |
| 06-08 | 0.72% | 0.34% | 7,000 | |

**So sánh:**
- **Hôm nay (06-14) vs hôm qua (06-13):** 0.59% vs 0.77% → ↓ giảm 23% ✅
- **Hôm nay vs 7-day avg (06-08→06-14):** 0.59% vs 0.81% → ↓ dưới trung bình 27% ✅
- **Status:** 🔴 **ANR vẫn vượt ngưỡng Google** (0.59% > 0.47%) nhưng xu hướng giảm rõ rệt
- **Peak:** 06-09 đạt 1.06% — gấp 2.3x ngưỡng
- **Nhận định:** ANR đang cải thiện, từ peak 1.06% (06-09) xuống 0.59% (06-14). Nếu trend giữ, có thể về dưới ngưỡng trong 3-5 ngày

---

## 2. Android — Crash Rate theo Version

| Version | Giai đoạn | Crash Rate trung bình | Users/ngày | Nhận xét |
|---|---|---|---|---|
| **342** (mới nhất) | 06-13→06-14 | 0.17% | 500→2,000 | Đang rollout, cần theo dõi |
| **341** (chính) | 06-08→06-14 | 0.12% | 4,000→6,000 | ✅ Ổn định |
| **340** | 06-08→06-14 | 0.15% | 2,000→200 | Users giảm (migration sang 341/342) |
| **338** | 06-08→06-14 | 0.18% | 100→200 | Spike 0.85% ngày 06-14 ⚠️ |
| **337** | 06-08→06-14 | 0.28% | 100→200 | Spike 0.90% ngày 06-13 ⚠️ |
| **336** | scattered | 0.27% | 50→70 | Spike 1.59% ngày 06-10 ⚠️ nhưng rất ít users |
| **335** | 06-08→06-14 | 0.00% | 50→70 | ✅ Không crash |

**Nhận xét:** Version 342 (build mới) đang rollout tốt. Các spikes trên versions cũ (336-338) ảnh hưởng ít users (<200), không đáng lo.

---

## 3. iOS — Crash/Termination Metrics

### On-Screen Terminations (crash khi đang dùng app)

| Version | P50 (count/day) | P90 (count/day) | Status |
|---|---|---|---|
| 6.0.6 (latest) | 0.0 | 0.0 | 🟢 |
| 6.0.5 | 0.0 | 0.0 | 🟢 |
| 6.0.3 | 0.0 | 0.0 | 🟢 |
| 6.0.2 | 0.0 | 0.0 | 🟢 |
| 6.0.1 | 0.0 | 0.0 | 🟢 |
| 6.0.0 | 0.0 | 0.0 | 🟢 |

**Status:** 🟢 **Không có crash foreground trên iOS** — tất cả versions đều 0.0

### Background Terminations

| Version | P50 | P90 | Nguyên nhân chính |
|---|---|---|---|
| 6.0.6 | 0.0 | 2.6/day | System Pressure 99% |
| 6.0.5 | 0.0 | 2.6/day | System Pressure 99% |
| 6.0.3 | 0.0 | 2.5/day | System Pressure 99% |
| 6.0.2 | 0.0 | 2.4/day | System Pressure 98%, Task Timeout 1% |

**Nhận xét:** Background terminations ổn định ~2.5/day ở P90, 99% do iOS System Pressure (hệ điều hành tự kill app khi thiếu RAM). Đây là hành vi bình thường, không phải bug.

### Hang Rate

| Version | P50 (s/hr) | P90 (s/hr) | Trend |
|---|---|---|---|
| 6.0.6 (latest) | 0.0 | 19.6 | ↓ tốt nhất |
| 6.0.3 | 0.0 | 22.2 | |
| 6.0.2 | 0.0 | 23.0 | |
| 6.0.0 | 0.0 | 25.1 | cao nhất |

**Nhận xét:** Hang rate P90 đang giảm dần qua các version (25.1 → 19.6 s/hr) — cải thiện ~22% từ 6.0.0 → 6.0.6.

### Top Hang Signatures (Build 322)

| # | Weight | Signature |
|---|---|---|
| 1 | 0.2% | `MyTestData.getData(key:)` |
| 2 | 0.2% | `MyTestData.checkEntityExists(key:)` |

**Nhận xét:** Chỉ 2 signatures, weight rất thấp (0.2%). Cả hai liên quan đến data access layer (`MyTestData`). Không nghiêm trọng nhưng nên optimize nếu refactor.

---

## 4. Tóm tắt & Đề xuất hành động

| Chỉ số | Giá trị | Ngưỡng | Status | Trend 7 ngày |
|---|---|---|---|---|
| Android Crash Rate | 0.11% | < 1.2% | 🟢 | ↓ giảm |
| Android ANR Rate | 0.59% | < 0.47% | 🔴 | ↓ đang cải thiện |
| iOS On-Screen Crash | 0.0/day | — | 🟢 | → ổn định |
| iOS Background Term | 2.5/day P90 | — | 🟡 | → ổn định (System Pressure) |
| iOS Hang Rate P90 | 19.6 s/hr | — | 🟢 | ↓ cải thiện |

### ⚠️ Action Items

1. **[Dev — P1] ANR Rate vượt ngưỡng Google:** 0.59% > 0.47%. Xu hướng giảm nhưng chưa về safe zone. Cần investigate top ANR causes trong Play Console → Android Vitals → ANR details. Focus version 341 (chiếm ~70% users).

2. **[Dev — P2] iOS Data access hang:** `MyTestData.getData(key:)` và `checkEntityExists(key:)` gây hang nhẹ. Weight thấp nhưng nên review khi có sprint capacity.

3. **[Product — Monitor] Version 342 rollout:** Đang từ 500 → 2,000 users. Crash rate 0.17% — chấp nhận được nhưng cần theo dõi khi scale lên.

---

*Report tự động bởi Claude MCP Pipeline. Data sources: Google Play Developer Reporting API (Android Vitals) + App Store Connect API (iOS Perf Metrics).*
*Android data delay: ~2 ngày. iOS data: theo version (không theo ngày).*

---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[docs/migii-app-health/SETUP.md]] — Hướng dẫn setup pipeline app health
