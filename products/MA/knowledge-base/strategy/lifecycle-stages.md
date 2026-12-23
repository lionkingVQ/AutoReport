# Strategy — Lifecycle Stages & Aha Moment (single source of truth)

> **Cập nhật:** 28/06/2026 | **Nguồn:** per-growth (Growth) — seed lần đầu, Leader MKT - LuongTD
> Định nghĩa lifecycle stage + aha moment dùng CHUNG cho cả team. **per-growth GHI file này; per-monet (target offer) + per-iam (gửi message) ĐỌC, không tự define.** Đọc trước khi target/gửi theo segment.
> **Lưu ý:** đây là bản SEED — criteria threshold đánh dấu `[validate]` cần xác nhận qua cohort analysis khi đủ data GA4 (data funnel từ 27/04/2026).

---

## 1. Aha moment

| | |
|---|---|
| **Aha hiện tại** | **Submit ≥ 3** — user tra ≥ 3 từ (event `DictScr_Query_Submit`, North Star) |
| **Nguồn** | `knowledge-base/product/event-tracking.md` (DictScr = lõi, 41,5M event/30d) |
| **Trạng thái** | `[validate]` — cần cohort analysis xác nhận: user hit Submit≥3 trong D1-D3 có D7 retention cao hơn bao nhiêu so với không hit |
| **Cách validate** | per-growth Mode 4: 2-3 candidate event (tra ≥3 từ / tạo flashcard / dùng OCR) → cohort lift D7 → chọn event lift cao nhất |

---

## 2. Lifecycle stages (6 stage)

| Stage | Định nghĩa hành vi | Criteria đo được | Nguồn data |
|-------|-------------------|------------------|-----------|
| **1. New** | Install → chưa hit aha (D0-D2) | `session_count < 3 AND NOT aha (Submit<3)` | GA4 events |
| **2. Activated** | Đã hit aha moment | `Submit ≥ 3` (aha event fired) | GA4 `DictScr_Query_Submit` |
| **3. Engaged** | Hoạt động đều | `session_freq_4w ≥ 4` session/tuần `[validate threshold]` | GA4 `session_start`/`daily_active` |
| **4. Lapsed** | Từng Engaged, ngừng mở | `last_session_days ≥ 7` `[validate]` | GA4 session recency |
| **5. Subscriber** | Subscription active | `subscription active` (started, chưa cancelled) | GA4 `subscription_*` (Adr) / ASC (iOS) |
| **6. Churned Subscriber** | Từng subscribe, đã huỷ/hết hạn | `subscription_cancelled` hoặc expired ≥ 30 ngày `[validate]` | GA4 (Adr) / ASC (iOS) |

> Mọi stage đo **tách market × platform**. Cho tới khi threshold `[validate]` được xác nhận qua cohort → các skill ghi rõ "segment = cohort/market proxy" trong report.

---

## 3. Segment → channel/offer (advisory — KHÔNG override downstream)

per-growth đưa **gợi ý** map; **per-monet quyết offer**, **per-iam quyết channel/timing**:

| Segment | Gợi ý channel (per-iam quyết) | Gợi ý offer (per-monet quyết) |
|---------|-------------------------------|-------------------------------|
| New | Onboarding nudge, feature discovery | — (chưa đủ intent) |
| Activated / Engaged | Feature deepening, habit loop | Trial / gói đầu tiên (warm, CR cao) |
| Lapsed | Re-engagement push/email | Win-back nhẹ |
| Churned Subscriber | Win-back push/email | Win-back offer (price-sensitive) |

---

## 4. Ranh giới sở hữu (chống chồng lấn)

- **per-growth:** GHI file này (define stage + aha) + đo size từng stage + churn analysis.
- **per-monet:** ĐỌC để CHỌN segment target offer; nếu cần stage chưa define → request per-growth, KHÔNG tự đặt criteria.
- **per-iam:** ĐỌC để CHỌN segment gửi message; không tự define.
- Chi tiết kiến trúc: `docs/performance-3skill-architecture.md`.
