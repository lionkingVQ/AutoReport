# Migii JLPT — Báo cáo Daily Funnel — 2026-05-05

**Ngày tạo:** 2026-05-06 08:03 | **Data ngày:** 2026-05-05 | **Nguồn:** GA4 BigQuery (intraday) | **Platforms:** iOS + Android

> **Lưu ý:** Daily export table chưa available cho 2026-05-05 (BQ lag — daily tables stop tại 2026-04-27). Báo cáo dùng `events_intraday_*` cho cả ngày hôm qua và baseline 7 ngày (2026-04-28 → 2026-05-04). Số liệu intraday có thể nhỏ hơn daily ~5-10% do streaming buffer.

---

## 1. Paywall & Payment Funnel

| Thị trường | DAU | Paywall View | Paywall Rate | Paywall CTR | Payment View | Payment CTR | Payment Rate | Payment Fail | Fail Rate |
|------------|-----|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-----------|
| **Tổng** | 11,217 | 3,639 | 32.4% 🔴 | 13.1% 🟡 | 541 | 24.0% 🟢 | 4.8% 🟢 | 372 | 286.2% 🟢 |
| JP | 5,304 | 1,757 | 33.1% 🔴 | 12.4% 🔴 | 262 | 26.7% 🟢 | 4.9% 🟢 | 189 | 270.0% 🟡 |
| KR | 358 | 127 | 35.5% 🔴 | 14.2% 🟡 | 21 | 38.1% 🔴 | 5.9% 🔴 | 15 | 187.5% 🟢 |
| VN | 1,024 | 352 | 34.4% 🔴 | 14.2% 🟢 | 53 | 28.3% 🟡 | 5.2% 🔴 | 31 | 206.7% 🟡 |
| TW | 1,145 | 406 | 35.5% 🔴 | 11.1% 🟢 | 52 | 23.1% 🟢 | 4.5% 🟡 | 30 | 250.0% 🟢 |
| ID | 3,393 | 997 | 29.4% 🔴 | 14.6% 🟡 | 153 | 16.3% 🟡 | 4.5% 🟢 | 107 | 428.0% 🟢 |

_Payment Rate = Payment View / DAU. Fail Rate = Payment Fail / Payment Click._

---

## 2. Luyện tập — Adoption & Completion

| Thị trường | Tính năng | View | Start | Submit | Adoption | Completion |
|------------|-----------|------|-------|--------|----------|------------|
| **Tổng** | Từ vựng | 2,435 | 1,799 | 1,150 | 73.9% 🟢 | 63.9% 🟢 |
|  | Ngữ pháp | 1,202 | 822 | 456 | 68.4% 🟢 | 55.5% 🟢 |
|  | Nghe | 609 | 198 | 114 | 32.5% 🟡 | 57.6% 🟢 |
|  | Đọc | 648 | 210 | 81 | 32.4% 🟢 | 38.6% 🟢 |
| JP | Từ vựng | 1,192 | 961 | 671 | 80.6% 🟢 | 69.8% 🟢 |
|  | Ngữ pháp | 597 | 431 | 236 | 72.2% 🟢 | 54.8% 🟢 |
|  | Nghe | 302 | 73 | 49 | 24.2% 🟡 | 67.1% 🟢 |
|  | Đọc | 324 | 82 | 47 | 25.3% 🟡 | 57.3% 🟢 |
| KR | Từ vựng | 99 | 78 | 40 | 78.8% 🟢 | 51.3% 🟢 |
|  | Ngữ pháp | 42 | 32 | 21 | 76.2% 🟡 | 65.6% 🔴 |
|  | Nghe | 21 | 4 | 2 | 19.0% 🔴 | 50.0% 🟢 |
|  | Đọc | 22 | 4 | 2 | 18.2% 🔴 | 50.0% 🔴 |
| VN | Từ vựng | 211 | 139 | 76 | 65.9% 🟢 | 54.7% 🟢 |
|  | Ngữ pháp | 96 | 54 | 26 | 56.2% 🟢 | 48.1% 🟢 |
|  | Nghe | 62 | 14 | 8 | 22.6% 🟢 | 57.1% 🟢 |
|  | Đọc | 33 | 10 | 6 | 30.3% 🟡 | 60.0% 🟢 |
| TW | Từ vựng | 300 | 234 | 185 | 78.0% 🟢 | 79.1% 🟢 |
|  | Ngữ pháp | 196 | 157 | 114 | 80.1% 🟢 | 72.6% 🟢 |
|  | Nghe | 67 | 28 | 20 | 41.8% 🟡 | 71.4% 🟢 |
|  | Đọc | 49 | 12 | 10 | 24.5% 🟡 | 83.3% 🟡 |
| ID | Từ vựng | 633 | 387 | 178 | 61.1% 🟢 | 46.0% 🟢 |
|  | Ngữ pháp | 271 | 148 | 59 | 54.6% 🟢 | 39.9% 🟢 |
|  | Nghe | 157 | 79 | 35 | 50.3% 🟢 | 44.3% 🟢 |
|  | Đọc | 220 | 102 | 16 | 46.4% 🟢 | 15.7% 🟢 |

_Adoption = Start / View. Completion = Submit / Start._

---

## 3. Phòng thi — Adoption & Completion

| Thị trường | Loại | Start | Submit | Adoption (vs DAU) | Completion |
|------------|------|-------|--------|-------------------|------------|
| **Tổng** | Full Test | 1,465 | 632 | 13.1% 🟢 | 43.1% 🟢 |
|  | Mini Test | 140 | 66 | 1.2% 🟢 | 47.1% 🟢 |
|  | Skill Test | 194 | 135 | 1.7% 🟢 | 69.6% 🟢 |
| JP | Full Test | 711 | 344 | 13.4% 🟢 | 48.4% 🟢 |
|  | Mini Test | 68 | 37 | 1.3% 🟢 | 54.4% 🟢 |
|  | Skill Test | 93 | 66 | 1.8% 🟢 | 71.0% 🟢 |
| KR | Full Test | 41 | 19 | 11.5% 🟢 | 46.3% 🟢 |
|  | Mini Test | 8 | 2 | 2.2% 🔴 | 25.0% 🔴 |
|  | Skill Test | 12 | 7 | 3.4% 🟡 | 58.3% 🟢 |
| VN | Full Test | 82 | 32 | 8.0% 🟢 | 39.0% 🟢 |
|  | Mini Test | 3 | 2 | 0.3% 🔴 | 66.7% 🔴 |
|  | Skill Test | 11 | 9 | 1.1% 🟡 | 81.8% 🟡 |
| TW | Full Test | 106 | 42 | 9.3% 🟢 | 39.6% 🟢 |
|  | Mini Test | 9 | 3 | 0.8% 🟡 | 33.3% 🟢 |
|  | Skill Test | 17 | 11 | 1.5% 🟡 | 64.7% 🟢 |
| ID | Full Test | 526 | 196 | 15.5% 🟢 | 37.3% 🟢 |
|  | Mini Test | 52 | 22 | 1.5% 🟢 | 42.3% 🟢 |
|  | Skill Test | 61 | 42 | 1.8% 🟢 | 68.9% 🟢 |

_Adoption = Start / DAU._

---

## 4. Lộ trình & Hồ sơ học tập

| Thị trường | Roadmap Basic | Roadmap Express | Roadmap Complete | LP View | LP Rate | Placement Start | Placement Complete | Finish Rate |
|------------|--------------|----------------|-----------------|---------|---------|----------------|-------------------|-------------|
| **Tổng** | 709 | 313 | 248 | 707 | 6.3% 🟢 | 182 | 66 | 36.3% 🟢 |
| JP | 279 | 90 | 93 | 344 | 6.5% 🟢 | 76 | 24 | 31.6% 🟢 |
| KR | 30 | 15 | 20 | 31 | 8.7% 🟢 | 17 | 8 | 47.1% 🔴 |
| VN | 88 | 45 | 38 | 82 | 8.0% 🟡 | 12 | 2 | 16.7% 🔴 |
| TW | 161 | 36 | 64 | 124 | 10.8% 🟢 | 36 | 22 | 61.1% 🔴 |
| ID | 151 | 127 | 33 | 126 | 3.7% 🟢 | 41 | 10 | 24.4% 🟡 |

_LP Rate = LP View / DAU. Finish Rate = Placement Complete / Placement Start._
_LP View = learningprofilevc (iOS) + profile_set_goal_view (Android) — khác funnel depth giữa 2 platform._

---

## 5. Cảnh báo bất thường (vs avg 7 ngày)

| Thị trường | Metric              | Hôm qua | Avg 7d | Δ%      | Status |
| ---------- | ------------------- | ------- | ------ | ------- | ------ |
| VN         | Payment Click       | 15      | 6      | +150.0% | 🔴     |
| VN         | Paywall View        | 352     | 159    | +121.4% | 🔴     |
| VN         | Paywall Click       | 50      | 23     | +117.4% | 🔴     |
| TW         | Paywall View        | 406     | 191    | +112.6% | 🔴     |
| KR         | Payment Click       | 8       | 4      | +100.0% | 🔴     |
| KR         | Read Submit         | 2       | 1      | +100.0% | 🔴     |
| TW         | Placement Complete  | 22      | 11     | +100.0% | 🔴     |
| VN         | Payment View        | 53      | 27     | +96.3%  | 🔴     |
| VN         | Payment Fail        | 31      | 16     | +93.8%  | 🔴     |
| Tổng       | Paywall View        | 3,639   | 1,879  | +93.7%  | 🔴     |
| ID         | Paywall View        | 997     | 515    | +93.6%  | 🔴     |
| KR         | Paywall View        | 127     | 66     | +92.4%  | 🔴     |
| JP         | Paywall View        | 1,757   | 949    | +85.1%  | 🔴     |
| VN         | Skill Test Submit   | 9       | 5      | +80.0%  | 🔴     |
| TW         | Paywall Click       | 45      | 26     | +73.1%  | 🔴     |
| VN         | Placement Complete  | 2       | 7      | -71.4%  | 🔴     |
| TW         | Payment Click       | 12      | 7      | +71.4%  | 🔴     |
| TW         | Roadmap Complete    | 64      | 38     | +68.4%  | 🔴     |
| KR         | Payment Fail        | 15      | 9      | +66.7%  | 🔴     |
| VN         | Roadmap Complete    | 38      | 23     | +65.2%  | 🔴     |
| KR         | Placement Complete  | 8       | 5      | +60.0%  | 🔴     |
| TW         | Payment Fail        | 30      | 19     | +57.9%  | 🔴     |
| VN         | Mini Test Start     | 3       | 6      | -50.0%  | 🔴     |
| TW         | Mini Test Start     | 9       | 6      | +50.0%  | 🔴     |
| TW         | Mini Test Submit    | 3       | 2      | +50.0%  | 🔴     |
| TW         | Payment View        | 52      | 35     | +48.6%  | 🔴     |
| ID         | Payment Click       | 25      | 17     | +47.1%  | 🔴     |
| JP         | Placement Complete  | 24      | 44     | -45.5%  | 🔴     |
| ID         | Read Submit         | 16      | 11     | +45.5%  | 🔴     |
| KR         | Listen View         | 21      | 38     | -44.7%  | 🔴     |
| ID         | Payment Fail        | 107     | 75     | +42.7%  | 🔴     |
| TW         | Skill Test Start    | 17      | 12     | +41.7%  | 🔴     |
| Tổng       | Payment Fail        | 372     | 267    | +39.3%  | 🟡     |
| KR         | Paywall Click       | 18      | 13     | +38.5%  | 🟡     |
| VN         | Skill Test Start    | 11      | 8      | +37.5%  | 🟡     |
| TW         | Grammar Submit      | 114     | 84     | +35.7%  | 🟡     |
| JP         | Placement Start     | 76      | 117    | -35.0%  | 🟡     |
| TW         | Vocab Submit        | 185     | 137    | +35.0%  | 🟡     |
| KR         | Grammar View        | 42      | 64     | -34.4%  | 🟡     |
| JP         | Read Submit         | 47      | 35     | +34.3%  | 🟡     |
| KR         | Listen Submit       | 2       | 3      | -33.3%  | 🟡     |
| KR         | Read Start          | 4       | 3      | +33.3%  | 🟡     |
| KR         | Mini Test Start     | 8       | 6      | +33.3%  | 🟡     |
| KR         | Mini Test Submit    | 2       | 3      | -33.3%  | 🟡     |
| Tổng       | Read Submit         | 81      | 61     | +32.8%  | 🟡     |
| VN         | LP View             | 82      | 62     | +32.3%  | 🟡     |
| TW         | LP View             | 124     | 94     | +31.9%  | 🟡     |
| KR         | Payment View        | 21      | 16     | +31.2%  | 🟡     |
| JP         | Roadmap Complete    | 93      | 134    | -30.6%  | 🟡     |
| TW         | Grammar Start       | 157     | 122    | +28.7%  | 🟡     |
| TW         | Vocab Start         | 234     | 182    | +28.6%  | 🟡     |
| TW         | Placement Start     | 36      | 28     | +28.6%  | 🟡     |
| JP         | Payment Fail        | 189     | 148    | +27.7%  | 🟡     |
| ID         | Read Start          | 102     | 80     | +27.5%  | 🟡     |
| KR         | Vocab Submit        | 40      | 55     | -27.3%  | 🟡     |
| TW         | Listen Start        | 28      | 22     | +27.3%  | 🟡     |
| TW         | Roadmap Basic Start | 161     | 127    | +26.8%  | 🟡     |
| TW         | Vocab View          | 300     | 237    | +26.6%  | 🟡     |
| ID         | LP View             | 126     | 100    | +26.0%  | 🟡     |
| Tổng       | Paywall Click       | 477     | 379    | +25.9%  | 🟡     |
| KR         | Roadmap Complete    | 20      | 16     | +25.0%  | 🟡     |
| TW         | Listen Submit       | 20      | 16     | +25.0%  | 🟡     |
| TW         | Read Start          | 12      | 16     | -25.0%  | 🟡     |
| KR         | Read View           | 22      | 29     | -24.1%  | 🟡     |
| KR         | Vocab View          | 99      | 128    | -22.7%  | 🟡     |
| ID         | Payment View        | 153     | 125    | +22.4%  | 🟡     |
| TW         | Skill Test Submit   | 11      | 9      | +22.2%  | 🟡     |
| ID         | Paywall Click       | 146     | 120    | +21.7%  | 🟡     |
| ID         | Placement Start     | 41      | 34     | +20.6%  | 🟡     |
| KR         | Vocab Start         | 78      | 98     | -20.4%  | 🟡     |
| Tổng       | Payment Click       | 130     | 108    | +20.4%  | 🟡     |
| JP         | Listen View         | 302     | 379    | -20.3%  | 🟡     |

---

_Báo cáo tự động. Event definitions: xem `reports/daily/README.md`._



---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc