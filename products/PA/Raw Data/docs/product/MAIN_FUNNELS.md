# Panji — Main Funnels (chốt) + Drop-Point Report

**Cập nhật:** 2026-08-17 · Nguồn event: [`analytics_service.dart`](../lib/core/analytics/analytics_service.dart) · Registry: [`ANALYTICS_EVENTS.md`](../engineering/ANALYTICS_EVENTS.md)

Đây là danh sách **main funnel đã chốt** để theo dõi + tìm điểm drop. Mỗi step
dưới đây map tới **event thật sự được fire trong code** (đã verify call-site — KHÔNG
dùng event dormant/HeyWrite-inherited).

> ⚠️ **Điều kiện chạy report:** cần **BigQuery Analytics export** (`analytics_<propertyId>`
> dataset). Hiện `bamii-d8ed4` mới chỉ có `firebase_crashlytics` → **chưa link**.
> Bước link: [`BIGQUERY_LINK_CHECKLIST.md`](../engineering/setup/BIGQUERY_LINK_CHECKLIST.md). Sau khi link,
> data về sau ~24h → chạy `scripts/funnel_report.sh`.

---

## Flywheel & NSM

```
app_opened → translate → SAVE word → REVIEW (SRS) → recall → translate more
```

| NSM | Event lõi |
|---|---|
| Số lần dịch | `translate_request` |
| Số từ học được | `card_save` + `srs_tier_session_complete` |
| Sessions/week | `app_opened` + review/translate/tuần |

Một user **activated** = đi hết `app_opened → translate_success → card_save →
srs_tier_session_complete` (Funnel 0 Master).

---

## Funnel 0 — MASTER Activation (North Star)

Đo tỷ lệ user mới đi hết vòng flywheel lần đầu. Ordered (step N sau step N-1 theo
first-occurrence timestamp/user).

| # | Step | Event (fired) | Call-site |
|---|---|---|---|
| 1 | Mở app | `app_opened` | `splash_screen.dart:71` |
| 2 | Dịch thành công | `translate_success` | `translate_providers.dart:246` |
| 3 | Lưu từ | `card_save` | `decks_providers.dart:199` |
| 4 | Hoàn thành 1 phiên ôn | `srs_tier_session_complete` | `srs_tier_session_provider.dart:1033` |

**Drop cần soi:**
- `app_opened → translate_success`: **hiểu core value?** (drop lớn ở đây = onboarding/UX dịch chưa dẫn dắt)
- `translate_success → card_save`: **intent lưu từ** (drop = user coi app như translator dùng-1-lần, không phải học)
- `card_save → srs_tier_session_complete`: **habit ôn tập** (drop = lưu nhưng không quay lại ôn — retention risk lớn nhất)

SQL: [`sql/funnels/00_master_activation.sql`](../sql/funnels/00_master_activation.sql)

---

## Funnel 1 — Translate (NSM: Số lần dịch)

Đo độ tin cậy pipeline dịch. Reach + reliability.

| # | Step | Event | Ghi chú |
|---|---|---|---|
| 1 | Gửi request | `translate_request` | `trigger` = auto\|manual |
| 2 | Thành công | `translate_success` | — |
| — | Lỗi (nhánh) | `translate_error` | `error_code`, `latency_ms` |
| — | Retry | `translate_retry_tap` | phục hồi sau lỗi |

**Drop cần soi:**
- `translate_request → translate_success` < 100% = **tỷ lệ lỗi API** (soi `translate_error.error_code`: timeout / quota / 5xx)
- Quota: `translate_quota_hit` → chuyển sang paywall funnel

SQL: [`sql/funnels/01_translate.sql`](../sql/funnels/01_translate.sql)

---

## Funnel 2 — Save to Deck (NSM: Số từ học được — phần 1)

Từ lúc có bản dịch → lưu vào deck. Đây là bước **quyết định user là "học viên" hay "người dùng translator"**.

| # | Step | Event | Call-site |
|---|---|---|---|
| 1 | Có bản dịch | `translate_success` | translate_providers.dart:246 |
| 2 | Mở sheet lưu | `save_sheet_open` | save_to_deck_sheet.dart:242 |
| 3 | Lưu thẻ | `card_save` | decks_providers.dart:199 |
| — | Hủy giữa chừng | `card_save_cancel` | save_to_deck_sheet.dart:89 (`step`) |

**Drop cần soi:**
- `translate_success → save_sheet_open`: **intent gap** — user không thấy lý do lưu (nút lưu bị chìm? chưa có nudge?)
- `save_sheet_open → card_save`: **friction khi lưu** (chọn deck rối? soi `card_save_cancel.step`)

SQL: [`sql/funnels/02_save.sql`](../sql/funnels/02_save.sql)

---

## Funnel 3 — Review / SRS (NSM: Số từ học được — phần 2)

Từ lúc vào sảnh ôn → hoàn thành phiên. Đo **habit ôn tập**.

| # | Step | Event | Call-site |
|---|---|---|---|
| 1 | Vào sảnh ôn | `srs_tier_lobby_view` | srs_tier_session_provider.dart:321 |
| 2 | Bắt đầu phiên | `srs_tier_session_start` | srs_tier_session_provider.dart:495 |
| 3 | Trả lời ≥1 thẻ | `srs_tier_card_answered` | srs_tier_session_provider.dart:736 |
| 4 | Hoàn thành phiên | `srs_tier_session_complete` | srs_tier_session_provider.dart:1033 |
| — | Bỏ giữa chừng | `srs_session_abandon` | (`reason`) |

**Entry phụ:** `micro_session_banner_tap` (home nudge, home_shell.dart:282) → nhảy vào step 2.

**Drop cần soi:**
- `srs_tier_lobby_view → srs_tier_session_start`: **ngại bắt đầu** (queue quá dài? UI nản?)
- `srs_tier_session_start → srs_tier_session_complete`: **bỏ giữa phiên** (phiên quá dài / khó — soi `srs_session_abandon.reason`)

SQL: [`sql/funnels/03_review.sql`](../sql/funnels/03_review.sql)

---

## Funnel 4 — Onboarding (first-run)

Từ mở app lần đầu → hoàn tất onboarding. (Event `onboarding_language/course/level_selected`
là **dormant** — Panji không fire; đừng đưa vào.)

| # | Step | Event | Call-site |
|---|---|---|---|
| 1 | Mở app | `app_opened` | splash_screen.dart:71 |
| 2 | Xem màn giá trị lõi | `first_value_screen_view` | first_value_screen.dart:25 |
| 3 | Bấm CTA tiếp tục | `first_value_cta_tap` | first_value_screen.dart:98 |
| 4 | (tùy) Cài nhắc nhở | `reminder_setup_shown` | reminder_setup_screen.dart:42 |
| 5 | Hoàn tất onboarding | `onboarding_completed` | app.dart:161 |

**Drop cần soi:**
- `first_value_screen_view → first_value_cta_tap`: value prop có thuyết phục?
- `reminder_setup_shown → onboarding_completed` + `notification_permission_granted/denied`: tỷ lệ đồng ý nhận noti (đòn bẩy retention D1+)

SQL: [`sql/funnels/04_onboarding.sql`](../sql/funnels/04_onboarding.sql)

---

## Cách đọc report drop-point

`scripts/funnel_report.sh` xuất mỗi funnel 1 bảng:

| step | users | % of top | step conv % | **drop %** |
|---|---|---|---|---|

- **step conv %** = users(step N) / users(step N-1). Càng thấp = drop càng nặng.
- **drop %** = 100 − step conv. Sắp theo drop giảm dần → step nào drop nhất soi trước.
- Quy tắc hành động: drop **> 40%** giữa 2 step liền kề = **ưu tiên điều tra** (đọc code screen đó bằng skill `product-review`).

Cửa sổ mặc định: 28 ngày gần nhất. Đổi qua `START_DATE`/`END_DATE` env.
