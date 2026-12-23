# PRD — v2.4.0 Feedback & Ratings Loop

*Author: Claude. 2026-08-04. Grounded on the feedback-feature review (4 orphaned components, 0 call sites).*

## 1. Problem / JTBD

Panji vừa lên TestFlight nhưng **không có kênh nghe user nào hoạt động**:
- 4 component feedback tồn tại (sentiment gate, micro-survey, report modal, in_app_review) nhưng **0 nơi gọi** → user bực chỉ có thể 1-sao thẳng App Store; user thích thì app **không bao giờ xin rating** → mất review store (hại ASO/ranking đúng lúc pre-launch).
- Không có bảng feedback / kênh để anh **đọc lại** ý kiến user.

JTBD: (1) User thích → app xin rating đúng "happy moment" để đẩy review store. (2) User chưa hài lòng → chặn khỏi store + thu ý kiến text để anh đọc & cải thiện. (3) User bất kỳ lúc nào → vào Settings gửi góp ý.

## 2. Goals & NSM

- **NSM phụ:** App Store rating count ↑ (review volume) + số feedback thu được (kênh cải thiện sản phẩm).
- **Guardrail:** KHÔNG spam prompt (cooldown 30d + cap 3 lifetime + 1/session — tái dùng `RatingService`).

## 3. Tài sản TÁI DÙNG (KHÔNG viết lại)

| Asset | Dùng cho |
|---|---|
| `lib/data/services/rating_service.dart` — `RatingService` (shouldShow/markShown/requestReview) | Gate + gọi in_app_review. Giữ nguyên logic gate |
| `lib/widgets/rating/sentiment_review_sheet.dart` — `showSentimentReviewSheet(onPositive, onNegative)` | Pre-screen cảm xúc |
| `lib/widgets/feedback/report_modal.dart` — `ReportModal.show(...)` ô text | Ô nhập feedback (bump maxLength 30→280) |
| `in_app_review ^2.0.9` (đã trong pubspec) | Dialog rate OS |
| `FirestoreSyncService` (`_uid`, project bamii-d8ed4) | Ghi feedback lên Firestore để anh đọc |
| i18n `rating_sentiment_*`, `survey_*` (đã có ×18) | Text sentiment sheet |

## 4. Flow

```
[A] Sau khi hoàn tất 1 review session (SrsTierPhase.complete — "happy moment")
    → RatingService.shouldShow()? (gate)
        → showSentimentReviewSheet:
            ├─ 👍 "Yes, loving it" → RatingService.requestReview() (dialog OS) + logRatingSentimentPositive
            └─ 👎 "Not quite yet"  → FeedbackSheet (ô text) → save → toast cảm ơn + logRatingSentimentNegative
    markShown() ngay trước khi hiện (chống spam)

[B] Settings → "Gửi góp ý" (luôn có, không gate)
    → FeedbackSheet (ô text) → save → toast cảm ơn

[C] save(feedback):
    ├─ INSERT feedback (DB v7) — offline-safe, luôn thành công
    └─ FirestoreSyncService.submitFeedback() — best-effort, đánh dấu synced=1 nếu OK
```

## 5. Data model — Schema v7

**Bảng mới `feedback`:**
```sql
CREATE TABLE feedback (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  message     TEXT NOT NULL,
  sentiment   TEXT,              -- 'negative' (từ gate) | null (từ Settings)
  source      TEXT NOT NULL,     -- 'review_gate' | 'settings'
  app_version TEXT,
  locale      TEXT,
  created_at  TEXT NOT NULL,
  synced      INTEGER NOT NULL DEFAULT 0
)
```

**Firestore:** collection top-level `feedback/{autoId}` = `{uid, message, sentiment, source, appVersion, locale, platform, createdAt: serverTimestamp}` (để anh query mọi user 1 chỗ; uid có thể null nếu chưa sync auth).

## 6. Files — reuse vs new

| File | Thay đổi |
|---|---|
| `app_database.dart` | Schema v7 + migration + DAO `insertFeedback`, `unsyncedFeedback`, `markFeedbackSynced` |
| **NEW** `lib/data/models/feedback_entry.dart` | Model |
| **NEW** `lib/data/services/feedback_service.dart` | `submit(message, sentiment, source)` → DB + Firestore best-effort |
| `firestore_sync_service.dart` | `submitFeedback(FeedbackEntry)` → collection `feedback` |
| **NEW** `lib/widgets/feedback/feedback_sheet.dart` | Wrap `ReportModal` với title/hint/submit i18n + gọi FeedbackService + toast |
| `report_modal.dart` | maxLength mặc định 30→280; giữ API |
| `review_screen.dart` (`_CompleteView`) | Hook gate sau khi vào `complete` (post-frame, 1 lần/session) |
| `settings_screen.dart` | Mục "Gửi góp ý" (section Appearance/About) |
| `analytics_service.dart` | Wire events có sẵn + thêm `logFeedbackSubmitted(source, sentiment)` |
| i18n ×18 | `feedback_title/hint/submit/thanks/settings_entry` (+ tái dùng rating_sentiment_*) |

## 7. Acceptance Criteria

1. Hoàn tất review session lần đầu/session → sentiment sheet hiện (nếu gate cho phép); 👍 → dialog rate OS; 👎 → feedback sheet.
2. Gate chặn: không hiện lần 2 trong session; không hiện nếu <30 ngày từ lần trước; không quá 3 lần đời.
3. Settings có "Gửi góp ý" → nhập text → submit → toast cảm ơn; sheet đóng.
4. Feedback lưu DB `feedback` (offline vẫn lưu). Có mạng + signed-in → xuất hiện ở Firestore `feedback` với uid.
5. Analytics fire: sentiment shown/positive/negative, native_dialog_shown, feedback_submitted.
6. Dark mode OK (dùng token). i18n 18 locale, `check_i18n` pass.
7. `flutter analyze` sạch; sim test pass.

## 8. Analytics

`rating_sentiment_shown`, `rating_sentiment_positive`, `rating_sentiment_negative`, `rating_native_dialog_shown` (đã định nghĩa — chỉ wire), `feedback_submitted {source, sentiment}` (mới).

## 9. Out of scope

- Micro-survey `lesson_survey_sheet.dart` (giữ mồ côi — chưa cần 2-câu-hỏi ngay).
- Đọc feedback trong app (admin) — anh đọc trên Firestore console.
- Reply/ticketing, email support.

## 10. Blockers

- Firestore write cần Blocker A (Firebase) — ĐÃ resolve (bamii-d8ed4 live). Offline vẫn lưu DB (best-effort sync sau).
- Firestore rules cho collection `feedback` (create-only cho authed user) — anh set trên console; app không phụ thuộc để chạy (fail thì chỉ synced=0).

## 11. Build sequence

data (v7 + model + DAO) → feedback_service + firestore submitFeedback → feedback_sheet (+ report_modal maxLength) → wire review_screen gate → settings entry → analytics → i18n ×18 → test sim (dark) → code-reviewer → build.
