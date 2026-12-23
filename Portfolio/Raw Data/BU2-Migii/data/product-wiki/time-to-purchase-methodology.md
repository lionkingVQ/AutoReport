---
date: 2026-04-22
owner: Product Lead (Chris)
purpose: Phương pháp đo lường Time-to-Purchase (T2C) cho Migii JLPT
sources:
  - workspace/bq_t2c_queries.sql
  - workspace/bq_t2c_kr.py
  - workspace/bq_t2c_kr_results.json
  - Chris-private-zone/03-Knowledge/Product/jlpt-funnel-metrics-definition.md
audience: Product, Data, Marketing — Migii JLPT
---

# Time-to-Purchase (T2C) — Phương pháp đo lường cho Migii JLPT

## 1. Định nghĩa

**Time-to-Purchase (T2C)** = số ngày từ sự kiện `first_open` đến lần thanh toán thành công đầu tiên của user.

- **Mốc bắt đầu**: `first_open` — lần đầu user mở app (event được Firebase tự động ghi nhận).
- **Mốc kết thúc**: Thời điểm user property `is_premium` được set = `true` lần đầu tiên (= thanh toán thành công).
- **Đơn vị**: Ngày (days). Có thể drill down đến giờ (hours) cho phân tích chi tiết.

> T2C đo lường tốc độ chuyển đổi từ new user sang paying user — metric quan trọng để đánh giá hiệu quả onboarding, paywall placement, và promotional campaigns.

---

## 2. Phương pháp BigQuery (chính xác)

Đây là phương pháp chính, cho phép trace từng user cụ thể.

### 2.1 Dataset & bảng

- **Dataset**: `mytest-1cbde.analytics_217236032`
- **Bảng**: `events_*` với `_TABLE_SUFFIX` filter theo date range (format `YYYYMMDD`)

### 2.2 Logic truy vấn

**Bước 1 — Lấy `first_open` timestamp cho mỗi user:**

```sql
-- CTE: first_opens
SELECT
  user_pseudo_id,
  MIN(event_timestamp) AS first_open_ts
FROM `mytest-1cbde.analytics_217236032.events_*`
WHERE _TABLE_SUFFIX BETWEEN '20260101' AND '20260430'
  AND event_name = 'first_open'
GROUP BY user_pseudo_id
```

**Bước 2 — Lấy thời điểm `is_premium` được set = true lần đầu:**

```sql
-- CTE: premium_set
SELECT
  user_pseudo_id,
  MIN(up.value.set_timestamp_micros) AS premium_ts
FROM `mytest-1cbde.analytics_217236032.events_*`,
  UNNEST(user_properties) AS up
WHERE _TABLE_SUFFIX BETWEEN '20260101' AND '20260430'
  AND up.key = 'is_premium'
  AND up.value.string_value = 'true'
GROUP BY user_pseudo_id
```

**Bước 3 — Tính T2C:**

```sql
SELECT
  user_pseudo_id,
  (premium_ts - first_open_ts) / 1e6 / 86400 AS t2c_days
FROM first_opens
JOIN premium_set USING (user_pseudo_id)
```

Công thức: `(premium_ts - first_open_ts) / 1e6 / 86400`
- Chia `1e6` vì timestamp ở dạng microseconds
- Chia `86400` (= 60 x 60 x 24) để chuyển từ giây sang ngày

### 2.3 Dimensions phân tích

Split kết quả theo:

| Dimension | Field | Mục đích |
|---|---|---|
| Quốc gia | `geo.country` | So sánh T2C giữa các market (VN, KR, JP, TW...) |
| Hệ điều hành | `device.operating_system` | Phát hiện khác biệt iOS vs Android funnel |

### 2.4 Distribution buckets

Phân bổ T2C vào các bucket để hiểu conversion pattern:

| Bucket | Điều kiện | Ý nghĩa |
|---|---|---|
| < 1h | `t2c_days < 1/24` | Impulse buyers — convert ngay session đầu |
| Same-day | `t2c_days < 1` | Convert trong ngày đầu tiên |
| 1–3 ngày | `1 <= t2c_days < 3` | Cần thời gian explore app |
| 3–7 ngày | `3 <= t2c_days < 7` | Evaluate trong tuần đầu |
| 7–14 ngày | `7 <= t2c_days < 14` | Decision cycle dài hơn |
| 14–30 ngày | `14 <= t2c_days < 30` | Có thể cần promotional trigger |
| > 30 ngày | `t2c_days >= 30` | Late converters / re-engagement |

### 2.5 Script & Authentication

- **Script**: `workspace/bq_t2c_kr.py` — Python script template, sẵn sàng chạy cho bất kỳ market nào
- **SQL templates**: `workspace/bq_t2c_queries.sql`
- **Auth**: OAuth2 qua `mcp-servers/mcp-ga4/credentials.json`
  - Scope: `cloud-platform`
  - Token cached tại: `token_bq.json`

---

## 3. Phương pháp GA4 Approximation (ước lượng)

Dùng khi **không có BigQuery access** — chỉ có GA4 standard reports/API.

### 3.1 Phương pháp Lag Correlation

1. Lấy daily count `first_open` cho mỗi ngày D
2. Lấy daily count `premium_payment_scr_view` cho mỗi ngày D+N (N = 0, 1, 2, ... 30)
3. Tính Pearson correlation `r` giữa hai series cho mỗi giá trị N
4. **N nào cho `r` cao nhất = ước lượng T2C trung bình**

### 3.2 Hạn chế

| Hạn chế | Giải thích |
|---|---|
| Aggregate data | Không trace được individual user journey |
| Không phân biệt new vs returning | Conversion event có thể từ user cũ |
| Chỉ ước lượng | Kết quả là central tendency, mất distribution info |
| Seasonal noise | Promotions, exam dates có thể skew correlation |

> Kết luận: GA4 Approximation chỉ nên dùng để **validation nhanh** hoặc khi chưa setup BigQuery. Mọi quyết định product quan trọng nên dựa trên BigQuery method.

---

## 4. Lưu ý quan trọng cho JLPT

### 4.1 iOS — Hidden Checkout Path

**68% buyers trên iOS KHÔNG fire `premium_package_click` trước khi mua.**

Nguyên nhân: popup sale (promotional overlay) là conversion path chính trên iOS — user tap mua trực tiếp từ popup mà không đi qua premium screen flow tiêu chuẩn.

Hệ quả:
- **KHÔNG dùng `premium_package_click`** làm conversion metric cho iOS
- **Dùng `premium_payment_scr_view`** — event này fire ở cả hai path (standard flow + popup sale)
- Funnel analysis trên iOS phải tính đến dual-path này, nếu không sẽ undercount conversion rate

### 4.2 Android — Linear Flow

Android funnel tuyến tính, tỉ lệ 1:1 giữa các bước:

```
premium_scr_view → premium_package_click → premium_payment_scr_view
```

Trên Android, `premium_package_click` có thể dùng làm conversion metric vì flow nhất quán.

### 4.3 Cross-Market Findings (March–April 2026)

Kết quả phân tích T2C cho JP/KR/TW — tham khảo `workspace/bq_t2c_all_markets.json`:

| Market | OS | n | Median | <1h% | Same-day% | >14d% |
|--------|-----|--:|-------:|-----:|----------:|------:|
| JP | iOS | 337 | 0.0d | 54.6% | 17.2% | 3.0% |
| JP | Android | 119 | 0.0d | 55.5% | 14.3% | 5.9% |
| KR | iOS | 25 | 0.5d | 48.0% | 12.0% | 12.0% |
| KR | Android | 24 | 0.3d | 29.2% | 33.3% | 4.2% |
| TW | iOS | 162 | 0.0d | 51.9% | 9.9% | 9.3% |
| TW | Android | 68 | 0.1d | 42.6% | 23.5% | 1.5% |

**Key insights:**
- JP convert nhanh nhất — 55% <1 giờ cả 2 platform. JP user quyết định nhanh.
- KR iOS = bimodal: 48% impulse (<1h) + 12% window shoppers (14-30d). Rất ít ở giữa.
- TW iOS có long-tail dài nhất — avg 3.8d, 9.3% >14d. Cần nurture campaign.
- Android consistently convert same-day ở mọi market.

---

## 5. Files tham khảo

| File | Mô tả |
|---|---|
| `workspace/bq_t2c_queries.sql` | BigQuery SQL templates cho T2C analysis |
| `workspace/bq_t2c_kr.py` | Python script chạy T2C queries (KR template) |
| `workspace/bq_t2c_all_markets.py` | Python script T2C queries cho JP/KR/TW × iOS/Android |
| `workspace/bq_t2c_kr_results.json` | Kết quả T2C phân tích cho thị trường KR |
| `workspace/bq_t2c_all_markets.json` | Kết quả T2C phân tích cho JP/KR/TW |
| [[jlpt-funnel-metrics-definition]] | Định nghĩa đầy đủ các funnel metrics (private vault) |
| [[jlpt-overview]] | Product overview Migii JLPT |

---

## Related Documents

- [[jlpt-overview]]
- [[migii-overview]]
