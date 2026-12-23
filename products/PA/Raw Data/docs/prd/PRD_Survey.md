# PRD — v2.4.1 Micro-Survey Flow (clone HeyWrite)

*Author: Claude. 2026-08-06. Follow-up của v2.4.0 Feedback.*

## 1. Problem / JTBD

Micro-survey kế thừa từ HeyWrite chỉ được clone **phần UI + analytics** (`lesson_survey_sheet.dart`, `logMicroSurveyResponse`, i18n `survey_*` ×18) — **gate/trigger KHÔNG có** → 0 call site, chưa bao giờ hiện. Cần thu **feedback định hướng** (2 câu mở) đúng thời điểm để hiểu "chỗ nào khó / cải thiện gì", bổ sung cho sentiment gate (chỉ nhị phân 👍/👎).

JTBD: sau khi user hoàn tất một session học, thỉnh thoảng (gated) hỏi 2 câu mở → lưu về Firestore để anh đọc + phân tích.

## 2. Goals & NSM

- **NSM: Enablement** — thu qualitative feedback (không lift NSM trực tiếp).
- **Guardrail:** KHÔNG spam — mirror `RatingService`: cooldown + lifetime cap + 1/session; **ưu tiên sau rating gate** (một prompt tối đa / session).

## 3. Tài sản TÁI DÙNG (đã có — KHÔNG viết lại)

| Asset | Dùng cho |
|---|---|
| `lib/features/survey/lesson_survey_sheet.dart` — `LessonSurveySheet(onSubmit(q1,q2), onSkip)` | UI 2 câu mở + skip |
| i18n `survey_title/subtitle/q1/q2/hint/skip/submit` ×18 | Text |
| `AnalyticsService.logMicroSurveyResponse(q1,q2)` | Event action (đã có) |
| `FeedbackService.submit(message, source, sentiment)` (v2.4.0) | Persist DB + Firestore `feedback` |
| `RatingService` pattern (shouldShow/markShown, DB keys) | Mẫu để mirror sang `SurveyService` |

## 4. Flow (clone HeyWrite — gate sau session)

```
Review session complete (_CompleteView, post-frame) — MỘT prompt/session:
  1. RatingService.shouldShow()?  → hiện sentiment gate (ưu tiên). return.
  2. else SurveyService.shouldShow()? → hiện SurveySheet:
       ├─ Submit(q1,q2) → FeedbackService.submit(
       │     message="[Khó] {q1}\n[Cải thiện] {q2}", source='survey')
       │   + logMicroSurveyResponse(q1,q2) + toast cảm ơn
       └─ Skip → logMicroSurveyDismissed
     markShown() ngay trước khi hiện.
```

Ưu tiên rating trước → survey chỉ hiện khi rating đang cooldown → tự giới hạn tần suất.

## 5. Gate (SurveyService — mirror RatingService)

- DB keys: `survey_last_shown_date`, `survey_show_count`.
- Gates: **cooldown 14 ngày** + **lifetime cap 3** + **1/session** (in-memory flag).
- `shouldShow()` / `markShown()` giống `RatingService`.

## 6. Files — reuse vs new

| File | Thay đổi |
|---|---|
| **NEW** `lib/data/services/survey_service.dart` | Gate (mirror rating_service.dart) |
| **NEW** `lib/widgets/feedback/survey_sheet.dart` | `.show()` wrap `LessonSurveySheet` trong `showModalBottomSheet` + gọi FeedbackService + toast |
| `lib/features/review/review_screen.dart` `_CompleteView` | Sau rating gate: else → survey gate |
| `analytics_service.dart` | +`logMicroSurveyShown`, `logMicroSurveyDismissed` (đã có `logMicroSurveyResponse`) |
| `feedback_service.dart` | Không đổi — `source='survey'` là param có sẵn |
| i18n | Tái dùng `survey_*` + `feedback_thanks` (không thêm key) |

## 7. Acceptance Criteria

1. Sau review session, nếu rating gate KHÔNG hiện (cooldown/cap) và survey eligible → SurveySheet hiện.
2. Không bao giờ hiện cả rating + survey cùng session (rating ưu tiên).
3. Gate chặn: không hiện lần 2/session; <14 ngày từ lần trước → skip; >3 lần đời → skip.
4. Submit → lưu DB `feedback` (source='survey') + Firestore (device thật) + toast cảm ơn; sheet đóng.
5. Skip → `micro_survey_dismissed` fire, sheet đóng, không lưu.
6. Analytics đủ: `micro_survey_shown` (impression), `micro_survey_response` (action), `micro_survey_dismissed` (exit).
7. Dark mode OK; `flutter analyze` sạch; sim test.

## 8. Analytics

`micro_survey_shown` (mới), `micro_survey_response {q1,q2}` (đã có), `micro_survey_dismissed` (mới).

## 9. Out of scope

- Survey trên các trigger khác (content/onboarding) — chỉ review-complete.
- Rating-scale / NPS numeric — chỉ 2 câu mở như HeyWrite.
- Đọc/analyze survey in-app — đọc trên Firestore console.

## 10. Build sequence

survey_service (gate) → survey_sheet (.show + persist) → analytics 2 event → wire _CompleteView (rating XOR survey) → test sim (dark) → analyze → code-reviewer.
