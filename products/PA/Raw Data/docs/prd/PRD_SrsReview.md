# PRD — Feature C: SRS Review (SM-2 simplified)

**Owner:** Product Manager
**Target version:** v1.0.0 (public launch).
**Status:** draft v1 (2026-06-16)
**Related:** [PRD_SaveToDeck.md](PRD_SaveToDeck.md), ADR-004 trong memory `decisions.md`.

---

## 1. Trigger logic

- **Home badge** trên Review tab: hiện `N` khi `SELECT COUNT(*) FROM deck_cards WHERE srs_due_at <= now() AND srs_state != 'new'` + new cards quota chưa hết hôm nay (20). Khi `N == 0`, badge ẩn (không hiện "0").
- **Push notification** 09:00 local time mỗi ngày nếu N > 0. Channel id `srs_daily_review`. Body: "Bạn có <N> thẻ đến lượt ôn — luyện 5 phút thôi!" (localized 18 locale).
- Notification chỉ schedule khi user đã có ≥ 1 card review trong deck. KHÔNG schedule cho user "new" (0 card saved) — tránh harass.
- Tap notification → mở Review tab → auto start session.

## 2. User flow

### Start session

1. User vào Review tab hoặc tap notification.
2. Hiện summary screen: "Bạn có <N> thẻ đến lượt ôn (Y new + Z review). Bắt đầu?" + nút "Bắt đầu" full-width.
   - Nếu N == 0: hiện empty state "Bạn đã ôn hết hôm nay! Quay lại sau." + thời gian tới card tiếp theo due (calc `MIN(srs_due_at) WHERE srs_due_at > now()`).
3. Tap "Bắt đầu" → SessionScreen full-page, progress bar trên top.

### During session

4. Card front: source_text large (`AppTypography.headline1`), language label nhỏ phía trên. Tap "Show answer" (full-width button bottom).
5. Card back reveal: translated_text + note (nếu có) below. 4 buttons fixed bottom:
   - **Again** (đỏ — `srsAgain`) → q=0
   - **Hard** (vàng — `srsHard`) → q=3
   - **Good** (indigo primary — `srsGood`) → q=4
   - **Easy** (xanh — `srsEasy`) → q=5
6. Tap → apply SM-2 algorithm cập nhật `srs_*` fields, fade-transition sang card tiếp theo (300ms).
7. Hết cards → SummaryScreen: "Đã ôn <X> thẻ trong <T> phút. Y new, Z review. <K> due tiếp tại <date>." + nút "Xong".
8. User có thể "End session" giữa chừng qua AppBar X icon → confirm dialog.

### SM-2 simplified algorithm

Input: current card state `(interval, ease, reps, state)`, user rating `q ∈ {0, 3, 4, 5}`.

```
Again (q=0):
  reps = 0
  interval = 1 day
  ease = max(1.3, ease - 0.20)
  state = 'lapsed'

Hard (q=3):
  interval = interval * 1.2
  ease = ease - 0.15
  state remains review/learning

Good (q=4):
  if reps == 0: interval = 1
  elif reps == 1: interval = 6
  else: interval = round(interval * ease)
  state = (state == 'new' || 'lapsed') ? 'learning' : 'review'

Easy (q=5):
  interval = round(interval * ease * 1.3)
  ease = ease + 0.15
  state = 'review'

# Common for q ≥ 3:
  reps += 1
  due_at = now() + interval days
  last_reviewed_at = now()
```

Constraints:
- `ease` floor 1.3, ceiling 3.0
- `interval` cap 365 days (avoid runaway intervals)
- New cards counter: daily cap 20 (configurable Phase 2; v1.0 hardcode).

## 3. UI spec

### SessionScreen

- Full-page, không bottom nav, status bar opaque background `AppColors.background`.
- AppBar: title `<current> / <total>`, leading X icon (close → confirm dialog), trailing ⓘ icon ("How SRS works" sheet — defer v1.1).
- Progress bar 4px height, `AppColors.primary` fill trên `AppColors.border` track.
- Card body: white surface, `AppRadius.borderRadiusLg` (24pt), padding `AppSpacing.xl` (32pt), không shadow, không border. Margin `AppSpacing.md` quanh card.
- Source text: `AppTypography.headline1`, color `AppColors.textPrimary`, centerAlign, max 3 lines. Language label trên: `AppTypography.captionEmphasis`, `AppColors.primary`.
- "Show answer" button (front): full-width bottom, height 56, `AppColors.primary` filled, `AppTypography.button`.
- 4 rating buttons (back): bottom 4-column row, height 56, gap `AppSpacing.xs`. Mỗi button: tap target ≥ 80×56. Label trên text rating ("Again" / "Khó" / "Tốt" / "Dễ"); subtitle interval prediction nhỏ (vd "<1m", "10m", "1d", "4d") — tạo cảm giác "informed choice" giống Anki.
- Card transition: forward slide + opacity, 300ms ease-out.

### SummaryScreen

- Hero metric: "Đã ôn <X> thẻ" large.
- Stats row: time spent, again count, easy count.
- Next session info: due cards + thời gian.
- CTA: "Xong" → about Decks tab; secondary "Ôn tiếp" (nếu còn due — vd user dismiss early).

### Home badge

- Trên icon Review trong bottom nav: red dot với số (max display "99+").
- `AppColors.error` background, white text, font `AppTypography.caption`.

## 4. Data schema

Reuse cột SRS trong `deck_cards` (xem [PRD_SaveToDeck.md](PRD_SaveToDeck.md) section 4).

Bổ sung `daily_stats` (đã có trong `bamii.db`):

```sql
-- columns relevant
date TEXT PRIMARY KEY,
cards_reviewed INTEGER NOT NULL DEFAULT 0,
cards_again INTEGER NOT NULL DEFAULT 0,
cards_easy INTEGER NOT NULL DEFAULT 0,
active_seconds INTEGER NOT NULL DEFAULT 0
```

DAO usage (đã expose trong `app_database.dart`):
- `getDueCards({DateTime? now, int? limit})` → List<DeckCard> sorted by due_at ASC.
- `updateSrsState(cardId, interval, ease, reps, dueAt, state)`.
- `bumpDailyStat(date, 'cards_reviewed', delta: 1)`.

## 5. Analytics events

| Event | Params | Khi nào |
|---|---|---|
| `srs_session_start` | `due_count`, `scope` (`all` / `deck:<id>`), `is_from_notification` | User tap "Bắt đầu" |
| `srs_card_review` | `card_id`, `rating` (`again`/`hard`/`good`/`easy`), `prev_interval`, `new_interval`, `state` | User tap rating button |
| `srs_card_skip` | `card_id` | User skip card (v1.1, không có v1.0) |
| `srs_session_complete` | `cards_reviewed`, `duration_sec`, `again_count`, `easy_count` | Hết cards |
| `srs_session_abandon` | `cards_reviewed`, `cards_remaining`, `reason` (`close`/`backgrounded`) | User end giữa chừng |
| `srs_notification_open` | `lag_sec` (từ scheduled time) | User tap noti |
| `srs_notification_schedule` | `scheduled_hour` | Khi schedule daily noti |
| `srs_summary_view` | `cards_reviewed`, `duration_sec` | Land summary screen |

User properties (cập nhật mỗi session complete):
- `total_cards_reviewed` cumulative (Panji NSM).
- `srs_streak_days` (số ngày liên tiếp ≥ 1 review session).
- `last_review_at` ISO timestamp.

## 6. Known constraints (v1.0.0)

- 4-button rating only — không 6-button Anki style.
- Không undo last rating (defer v1.1).
- Không custom intervals/preferences — SM-2 default applied.
- Không skip card mid-session (v1.1).
- Daily new card cap = 20 hardcode (configurable v1.3+).
- Không streak freeze cho SRS (HeyWrite có; Panji v1.0 không) — defer v1.2 nếu metrics cho thấy churn cao.
- Không pronunciation/audio on card (defer v1.1 TTS).
- Không reorder card trong session (sorted by due_at ASC).
- Notification scheduling local-only (không Firebase Messaging server push) — không cần Firebase Functions cho v1.0.
- Notification time 09:00 hardcode (configurable v1.1 — user chọn trong Settings).
- New cards luôn ưu tiên sau review cards trong session (intersperse pattern — Anki default).

## Out-of-scope (sang version sau)

- Undo + skip (v1.1)
- Pronunciation TTS trên card (v1.1)
- Custom notification time + frequency (v1.1)
- FSRS algorithm migration (v1.3+, nếu SM-2 data không tốt)
- Streak freeze cho SRS (v1.2)
- Adaptive new-card quota theo retention metrics (v1.5+)
- Smart deck (review-only-due-from-deck-X) (v1.3+)
