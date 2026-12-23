# PRD — v2.4.2 Activation Nudge + Translate-count triggers

*Author: Claude. 2026-08-06.*

## 1. Problem / JTBD

1. **Survey khó test/tới:** survey đang trigger ở review-complete — user mới (chưa lưu từ, chưa có due card) không bao giờ tới đó. Cần trigger **theo số lần dịch** (hành động phổ quát nhất, = NSM).
2. **Rớt activation "translate → save":** user mới dịch nhiều lần nhưng chưa lưu từ nào → không vào được flywheel Save→Review→Recall. Cần **nudge gợi ý lưu từ sau 3 lần dịch đầu** mà chưa lưu gì.

## 2. Goals & NSM

- **Nudge → NSM "số từ học" ↑** (convert translator → saver, first-save activation).
- **Survey trigger → reachable** cho mọi user (đo lường qualitative).

## 3. Cơ chế đếm

Thêm counter lifetime `translate_lifetime_count` — bump trong `translateResultProvider` success path (ngay sau `insertTranslation`, cùng chỗ `bumpDailyStat`). 1 lần dịch thành công distinct = +1.

`getDeckAndCardTotals().totalCards` (đã có) → `== 0` nghĩa là chưa lưu từ nào.

## 4. Flow (hook: sau mỗi translation success, ở TranslateScreen)

`ref.listen(translateResultProvider)` → khi có **result success mới** → `_maybePostTranslatePrompt()` — kiểm tra theo thứ tự ưu tiên (tối đa 1 prompt/lần):

```
count = translate_lifetime_count ; saved = totalCards
[1] SAVE-NUDGE: count >= 3 && saved == 0 && !save_nudge_shown
    → mark save_nudge_shown=true ; SaveNudgeSheet.show(source/translated/pair hiện tại)
        ├─ "Lưu từ này" → SaveToDeckSheet.show(...) (reuse) → save
        └─ "Để sau" → dismiss
[2] SURVEY: count >= 5 && SurveyService.shouldShow()
    → SurveyService.markShown() ; SurveySheet.show()   (reuse v2.4.1)
```

- Nudge chỉ 1 lần đời (flag). Nếu user đã lưu từ (saved>0) → không bao giờ hiện.
- Survey vẫn giữ trigger review-complete (fallback); thêm path translate-count. Gate SurveyService (cooldown 14d + cap 3 + 1/session) dùng chung → không spam, không trùng review path trong cùng session.
- Rating gate **giữ nguyên** ở review-complete (happy moment).

## 5. Files — reuse vs new

| File | Thay đổi |
|---|---|
| `app_database.dart` | `bumpTranslateCount()` → increment `translate_lifetime_count`, return new count |
| `translate_providers.dart` | success path: `await bumpTranslateCount()` sau insertTranslation |
| **NEW** `lib/features/translate/save_nudge_sheet.dart` | `SaveNudgeSheet.show(...)` — card khích lệ + CTA → `SaveToDeckSheet.show` |
| `translate_screen.dart` (`_TranslateScreenState`) | `ref.listen(translateResultProvider)` → `_maybePostTranslatePrompt()` |
| `analytics_service.dart` | +`save_nudge_shown/tap/dismiss` (impression+action+exit) |
| i18n ×18 | `save_nudge_title/body/cta/later` (4 keys) |
| (reuse) `SurveyService`, `SurveySheet`, `SaveToDeckSheet` | không đổi |

## 6. Acceptance Criteria

1. Dịch lần thứ 3 mà **chưa lưu từ nào** → SaveNudgeSheet hiện (1 lần đời). "Lưu từ này" → SaveToDeckSheet với đúng từ đang dịch.
2. Nếu đã lưu ≥1 từ trước đó → nudge KHÔNG hiện.
3. Dịch đủ ngưỡng (≥5) → survey hiện (nếu gate cho phép). Không hiện cùng lúc với nudge.
4. `translate_lifetime_count` tăng đúng 1/lần dịch distinct.
5. Analytics đủ: `save_nudge_shown/tap/dismiss` + survey events.
6. Dark mode OK; i18n 18 locale parity; `flutter analyze` sạch; sim test.

## 7. Analytics

`save_nudge_shown`, `save_nudge_tap` (→ mở save), `save_nudge_dismiss`. Survey events (v2.4.1) tái dùng.

## 8. Out of scope

- Rating trigger theo translate count (giữ review-complete).
- A/B threshold (hardcode const `_kNudgeAfter=3`, `_kSurveyAfter=5`, tune sau qua RemoteConfig).
- Nudge lặp lại nhiều lần (chỉ 1 lần đời).

## 9. Build sequence

DB counter → provider bump → SaveNudgeSheet → analytics → screen trigger (listen) → i18n ×18 → test sim → code-reviewer.
