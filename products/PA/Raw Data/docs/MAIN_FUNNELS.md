# Panji — Main Funnels (chốt) + Drop-Point Report

**Cập nhật:** 2026-08-18 · Nguồn event: [`analytics_service.dart`](../lib/core/analytics/analytics_service.dart) · Registry: [`ANALYTICS_EVENTS.md`](ANALYTICS_EVENTS.md)

Danh sách **main funnel đã chốt** để theo dõi + tìm điểm drop. Mỗi step map tới
**event thật sự fire** (verify call-site). BigQuery export đã live (dataset
`analytics_546420544`) — chạy `scripts/funnel_report.sh` để điền số.

> **Fix entry-event (2026-08-18):** `app_opened` **không populate trong GA4** →
> Funnel 0 dùng `session_start`, Funnel 4 dùng `first_open` (GA4 auto-events).
> Xem [Kết quả chạy đầu](#kết-quả-chạy-đầu--2026-08-18) cuối file.

---

## Flywheel & NSM

```
session_start → translate → SAVE word → REVIEW (SRS) → recall → translate more
```

| NSM | Event lõi |
|---|---|
| Số lần dịch | `translate_request` |
| Số từ học được | `card_save` + `srs_tier_session_complete` |
| Sessions/week | `session_start` + review/translate/tuần |

Một user **activated** = đi hết `session_start → translate_success → card_save →
srs_tier_session_complete` (Funnel 0 Master).

---

## Funnel 0 — MASTER Activation (North Star)

Tỷ lệ user mới đi hết vòng flywheel lần đầu. Ordered (step N sau step N-1 theo
first-occurrence timestamp/user).

| # | Step | Event (fired) | Call-site |
|---|---|---|---|
| 1 | Mở app (session) | `session_start` *(GA4 auto — `app_opened` không populate)* | — |
| 2 | Dịch thành công | `translate_success` | `translate_providers.dart:246` |
| 3 | Lưu từ | `card_save` | `decks_providers.dart:199` |
| 4 | Hoàn thành 1 phiên ôn | `srs_tier_session_complete` | `srs_tier_session_provider.dart:1033` |

**Drop cần soi:**
- `session_start → translate_success`: **hiểu core value?** (drop lớn = onboarding/UX dịch chưa dẫn dắt)
- `translate_success → card_save`: **intent lưu từ** (drop = user coi app như translator dùng-1-lần)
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

Từ lúc có bản dịch → lưu vào deck. Bước **quyết định user là "học viên" hay "người dùng translator"**.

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

Từ cài + mở lần đầu → hoàn tất onboarding. Event `onboarding_language/course/level_selected`
là **dormant** — Panji không fire; đừng đưa vào.

| # | Step | Event | Call-site |
|---|---|---|---|
| 1 | Cài + mở lần đầu | `first_open` *(GA4 auto)* | — |
| 2 | Xem màn giá trị lõi | `first_value_screen_view` | first_value_screen.dart:25 |
| 3 | Bấm CTA tiếp tục | `first_value_cta_tap` | first_value_screen.dart:98 |
| 4 | (tùy) Cài nhắc nhở | `reminder_setup_shown` | reminder_setup_screen.dart:42 |
| 5 | Hoàn tất onboarding | `onboarding_completed` | app.dart:161 |

**Drop cần soi:**
- `first_value_screen_view → first_value_cta_tap`: value prop có thuyết phục?
- `reminder_setup_shown → onboarding_completed` + `notification_permission_granted/denied`: tỷ lệ đồng ý nhận noti (đòn bẩy retention D1+)

SQL: [`sql/funnels/04_onboarding.sql`](../sql/funnels/04_onboarding.sql)

---

## Micro-funnel: session → translate (v2.7 Funnel Mining)

Funnel 0's biggest drop is `session_start → translate_success` (~77%). Giữa 2
mốc này là vùng mù: không biết user có gõ không, bấm nút gì ở Home, hay thoát
trong 5s đầu. 4 event mới lấp vùng mù này — xem
[docs/prd/REQ_Funnel_Mining_Tracking.md](prd/REQ_Funnel_Mining_Tracking.md).
Event chỉ đóng dấu **từ bản có code này trở đi** (không hồi tố).

| # | Step | Event (fired) | Call-site |
|---|---|---|---|
| 1 | Mở app (session) | `session_start` *(GA4 auto)* | — |
| 2 | Còn ở app ≥5s | `home_engaged_5s` | `home_shell.dart` `_armEngaged5sTimer` |
| 3 | Tap thật vào ô dịch | `translate_input_focus` | `translate_screen.dart` `_SourceTextField` `onTap` |
| 4 | Gõ ký tự đầu | `translate_first_char` | `translate_screen.dart` `_onTextChanged` |
| 5 | Gửi request dịch | `translate_request` | `translate_providers.dart` |
| 6 | Dịch thành công | `translate_success` | `translate_providers.dart:246` |

**Mapping câu hỏi:**
- Q1 (user có gõ không?) → step 3 (`translate_input_focus`) vs step 4
  (`translate_first_char`): focus không gõ = tap rồi bỏ đi; không focus = chưa
  chạm vào ô dịch.
- Q2 (lần đầu vào Home bấm nút nào khác?) → `home_first_action` (`action` enum:
  `translate_focus`\|`tab_decks`\|`tab_review`\|`tab_premium`\|`tab_content`\|
  `ocr`\|`ar`\|`voice`\|`sample`\|`clipboard`\|`history`\|`lang_pick`,
  `secs_since_start`) — 1 lần/session, guard trong `AnalyticsService`. Không
  phải 1 step ordered (fire song song, không thuộc chuỗi tuyến tính trên) —
  đọc riêng, phân phối theo `action`.
- Q3 (tỷ lệ churn trong 5s đầu?) → absence của `home_engaged_5s` dưới
  `session_start` = churn <5s (positive-signal event, đo bằng phần bù).

**Drop cần soi:**
- `session_start → home_engaged_5s`: churn ngay lập tức (crash/slow cold start?)
- `home_engaged_5s → translate_input_focus`: user ở lại nhưng không chạm ô dịch
  (chưa hiểu core value là gì, hay bận đọc UI khác trước)
- `translate_input_focus → translate_first_char`: tap rồi không gõ (ngại gõ
  tiếng nước ngoài? hint chưa rõ?)
- `translate_first_char → translate_request`: gõ nhưng debounce/manual submit
  chưa trigger (hiếm — soi nếu bất thường)

SQL: [`sql/funnels/05_session_to_translate.sql`](../sql/funnels/05_session_to_translate.sql)

---

## Cách đọc report drop-point

`scripts/funnel_report.sh` xuất mỗi funnel 1 bảng:

| step | users | step conv % | **drop %** |
|---|---|---|---|

- **step conv %** = users(step N) / users(step N-1). Càng thấp = drop càng nặng.
- **drop %** = 100 − step conv. Sắp theo drop giảm dần → step nào drop nhất soi trước.
- Quy tắc hành động: drop **> 40%** giữa 2 step liền kề = **ưu tiên điều tra** (đọc code screen đó bằng skill `product-review`).

Cửa sổ mặc định: 28 ngày gần nhất. Đổi qua `START_DATE`/`END_DATE` env.

---

## Kết quả chạy đầu — 2026-08-18

BigQuery export live (dataset `analytics_546420544`). Mẻ đầu: **`events_20260817` —
323 event · 11 user · 54 loại event**. TOÀN BỘ event funnel lõi có mặt →
**pipeline thông suốt end-to-end**.

> ⚠️ **Mẫu = 11 user TestFlight, 1 ngày.** Con số % dưới đây là **noise** — chỉ để
> validate pipeline + phát hiện lỗi đo lường, **CHƯA phải drop sản phẩm**. Đợi vài
> tuần data post-launch mới đọc drop nghiêm túc.

**Fix phát sinh:** entry event `app_opened` **không populate trong GA4** (0 lần) →
đổi Funnel 0 dùng `session_start`, Funnel 4 dùng `first_open`. ⇒ nên xem lại
`logAppOpened()` (splash_screen.dart:71) — có thể no-op do fire trước `Analytics.init`.

| Funnel | Số (ordered, distinct user) | Ghi chú |
|---|---|---|
| 0 Master | session_start 11 → translate 2 → save 2 → review 0 | drop session→translate (chỉ 2/11 dịch); review 0 |
| 4 Onboarding | first_open 8 → value_view 4 → cta 4 → done 3 | window 1 ngày làm lệch first_open |
| 1 Translate | request 7 → success 7 (**100%, 0 error**) | pipeline dịch ổn định |
| 2 Save | translate 2 → sheet 2 → save 2 (**100%**) | 2 user dịch đều lưu hết |
| 3 Review | lobby 4 → start **0** → answered 0 → complete 0 | **⚠️ watch**: `srs_tier_session_start/card_answered/complete` = 0 dù 12 lobby view. Mẫu nhỏ hay wiring gap? Theo dõi thêm ngày; nếu duy trì 0 khi lobby>0 → sanity-check `srs_tier_session_provider`. |

---

## Loại trừ tester (internal traffic)

Để funnel phản ánh **user thật**, không lẫn máy test của team.

**Cơ chế (app-side):** user property `is_tester` set `true` khi email đăng nhập ∈
allowlist tester — `kTesterEmails` (build-baked, `lib/data/providers/tester_provider.dart`)
∪ `kAdminEmails` ∪ RemoteConfig `tester_emails`/`admin_emails` (thêm QA không cần
build lại). Wire ở `home_shell.didChangeDependencies` (`isTesterProvider`,
fireImmediately). Không log PII — chỉ 'true'/'false'.

**Cách dùng khi đọc funnel:**
```bash
EXCLUDE_TESTERS=1 ./scripts/funnel_report.sh   # loại user có is_tester=true
```
Mặc định **OFF** — vì hiện 100% user là tester (TestFlight, chưa launch) → bật
lên giờ sẽ ra funnel rỗng. Bật `EXCLUDE_TESTERS=1` **sau khi launch public** khi
đã có user thật lẫn tester.

**Giới hạn cần biết:**
- Chỉ bắt tester **đăng nhập bằng email allowlist**. Tester dùng tài khoản ẩn danh
  (không sign-in) **không** bị gắn cờ. Nếu cần phủ luôn TestFlight ẩn danh →
  follow-up: detect App Store receipt = sandbox (cần native iOS receipt-check).
- `is_tester` chỉ đóng dấu **event tương lai** (sau khi cờ set). Data quá khứ
  không hồi tố. GA4 UI: có thể tạo Data Filter loại `is_tester=true` cho báo cáo Console.

---

## Cập nhật 2026-08-19 (2 ngày data)

Có thêm `events_20260818` → cửa sổ gồm 8/17 + 8/18. **Watch item SRS đã CLEAR:**
Funnel 3 nay `srs_tier_session_start/card_answered/complete` = **1** (không còn 0)
→ event SRS tier fire bình thường, số 0 hôm trước chỉ do mẫu 1 ngày. Không phải wiring gap.

Số 2 ngày (vẫn 100% tester, mẫu nhỏ = **noise**):

| Funnel | Luồng |
|---|---|
| 0 Master | session 13 → dịch 3 → lưu 2 → ôn 1 |
| 4 Onboarding | first_open 10 → value 6 → CTA 6 → done 5 |
| 1 Translate | request 24 → success 24 (**100%, 0 lỗi**) |
| 2 Save | dịch 3 → sheet 2 → lưu 2 |
| 3 Review | lobby 6 → start 1 → answered 1 → complete 1 |
