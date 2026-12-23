# Panji — Link BigQuery (v2.6, món cuối)

Checklist thao tác **Console** để đổ Firebase Analytics → BigQuery, mở khoá funnel
query (Translate→Save→Review) + retention cohort. Đây là bước duy nhất còn lại của
v2.6 (code-side đã 100% — xem [ANALYTICS_EVENTS.md](../ANALYTICS_EVENTS.md)).

**Project:** `bamii-d8ed4` · **GA4 property:** app-linked (tự tạo khi bật Analytics).

---

## 0. Điều kiện tiên quyết

- [ ] Đăng nhập Console bằng account **Owner/Editor** của `bamii-d8ed4`
      (minhnt0706@gmail.com).
- [ ] **Nâng project lên gói Blaze (pay-as-you-go).** BigQuery export **bắt buộc**
      Blaze — gói Spark (free) không có nút link.
      → Firebase Console → ⚙️ **Usage and billing** → **Modify plan** → Blaze →
      gắn thẻ. *An tâm:* export dữ liệu **free**; query BigQuery free 1 TB/tháng
      đầu. Với traffic hiện tại (đang soft-launch) gần như $0. Nên **đặt budget
      alert** ở bước 5.

---

## 1. Bật link BigQuery

- [ ] Firebase Console → ⚙️ (Project Settings) → tab **Integrations**.
- [ ] Ô **BigQuery** → **Link** (nếu đã link cũ từ HeyWrite thì KHÔNG dùng — đây
      là project bamii-d8ed4 riêng).
- [ ] **Chọn location cho dataset** — ⚠️ **KHÔNG đổi được sau này**:
      - Khuyến nghị **`asia-southeast1` (Singapore)** cho Vietnam-first (gần user,
        đồng bộ tinh thần với quyết định region Firestore).
      - Hoặc `US` (multi-region) nếu muốn rẻ/nhanh nhất và không cần data residency.
      - *Chọn 1 lần cho cả đời project — cân nhắc kỹ.*
- [ ] Trong danh sách nguồn export, **bật `Google Analytics`**.
      (Optional cùng lúc: Crashlytics, Performance — bật nếu muốn query crash/perf,
      không bắt buộc cho funnel.)

## 2. Chọn kiểu export

- [ ] **Daily** (batch, free) — đủ cho funnel/retention. **Chọn cái này trước.**
- [ ] *(Optional)* **Streaming** — realtime, tính phí theo GB. **Bỏ qua** giai đoạn
      này; chỉ bật khi cần dashboard realtime.
- [ ] *(Optional)* Bật **"Include advertising identifiers (IDFA/AAID)"**: **TẮT** —
      Panji theo consent opt-out + ATT chỉ gate IDFA; để tắt cho sạch privacy.
- [ ] Bấm **Save / Link**.

## 3. Chờ batch đầu tiên

- [ ] Export **không backfill lịch sử** — chỉ dữ liệu **từ hôm nay trở đi**.
- [ ] Batch `events_YYYYMMDD` đầu tiên xuất hiện **~24h sau** (thường sáng hôm sau
      theo timezone property). Trong ngày sẽ có bảng tạm `events_intraday_*`.
- [ ] Dataset tạo tự động tên **`analytics_<GA4_PROPERTY_ID>`** trong
      [BigQuery Console](https://console.cloud.google.com/bigquery?project=bamii-d8ed4).

## 4. Verify (sau ~24h)

- [ ] BigQuery Console → project `bamii-d8ed4` → dataset `analytics_*` → thấy bảng
      `events_YYYYMMDD` (hoặc `events_intraday_YYYYMMDD` trong ngày).
- [ ] Chạy sanity query — có event lõi land chưa:

```sql
-- Đếm event lõi funnel trong bảng gần nhất
SELECT event_name, COUNT(*) AS n
FROM `bamii-d8ed4.analytics_XXXXXXXXX.events_*`
WHERE event_name IN
  ('translate_request','card_save','srs_tier_session_complete')
GROUP BY event_name
ORDER BY n DESC;
```

- [ ] Chạy funnel Translate → Save → Review (theo user):

```sql
WITH ev AS (
  SELECT user_pseudo_id, event_name, event_timestamp
  FROM `bamii-d8ed4.analytics_XXXXXXXXX.events_*`
)
SELECT
  COUNTIF(event_name='translate_request')            AS translated,
  COUNT(DISTINCT IF(event_name='card_save',            user_pseudo_id,NULL)) AS saved_users,
  COUNT(DISTINCT IF(event_name='srs_tier_session_complete', user_pseudo_id,NULL)) AS reviewed_users
FROM ev;
```

> Thay `analytics_XXXXXXXXX` bằng dataset thật (lấy GA4 property id ở
> Console → Analytics → Property settings, hoặc nhìn tên dataset).

## 5. An toàn chi phí

- [ ] [Cloud Console → Billing → Budgets & alerts](https://console.cloud.google.com/billing)
      → tạo budget (vd $5–10/tháng) + email alert 50/90/100%.
- [ ] *(Optional)* Đặt **table expiration** cho dataset nếu không cần giữ raw lâu
      (vd 90 ngày) để khỏi phình storage.

## 6. Wire scripts đọc report (code-side, khi có dataset)

Sau khi có GA4 property id + dataset:

- [ ] Điền vào `scripts/.env` (gitignored):
  ```bash
  GA4_PROPERTY_ID=<property numeric id>
  # + service-account Panji có quyền BigQuery Data Viewer (nếu report script query BQ)
  ```
- [ ] `scripts/fetch_firebase_report.py` đã re-point sang `bamii-d8ed4` (v2.6b) →
      chạy thử khi có data. Xem [ROADMAP.md](../../product/ROADMAP.md) §v2.6b.

---

## Xong khi

✅ Dataset `analytics_*` tồn tại · ✅ query sanity trả ≥1 event lõi ·
✅ budget alert đã đặt. → v2.6 **đóng hoàn toàn** (Blocker A: BigQuery ✓).
Còn lại của Blocker A: **APNs key** (cho push) — độc lập, không chặn funnel.
