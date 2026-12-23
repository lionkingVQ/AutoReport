# PRD — Feature B: Save to Deck

**Owner:** Product Manager
**Target version:** v1.0.0 (public launch).
**Status:** draft v1 (2026-06-16)
**Related:** [PRD_TranslateText.md](PRD_TranslateText.md), [PRD_SrsReview.md](PRD_SrsReview.md)

---

## 1. Trigger logic

- "Save to Deck" button trên action row của Translate result card được **enable** khi:
  - User đã có result translation thành công, và
  - Có ≥ 1 deck cùng cặp ngôn ngữ HOẶC user có thể tạo deck mới.
- Tap → bottom sheet `SaveToDeckSheet.show(context, translation: result)`.
- Save tự động bump `daily_stats.cards_saved` và fire analytics.

## 2. User flow

1. User vừa translate xong → tap "Save to Deck" trên result card.
2. Bottom sheet trượt lên hiện:
   - Phần trên: source + translated text preview (read-only, 2-line truncate).
   - Phần giữa: list decks hiện có (filter cặp ngôn ngữ matching). Mỗi row: deck name + card count + chevron.
   - Phần dưới: nút "+ Tạo deck mới" (full-width, outlined).
3. **Tap deck cũ** → confirm save → snackbar "Đã lưu vào <deck>" + sheet đóng.
4. **Tap "Tạo deck mới"** → sheet expand thêm 1 row TextField nhập tên deck (autofocus); chọn cặp ngôn ngữ auto-fill từ translation; nút "Tạo & lưu" → tạo deck + lưu card → snackbar + sheet đóng.
5. **Duplicate check:** nếu source_text + source_lang + deck_id đã tồn tại → dialog confirm "Câu này đã có trong <deck>. Lưu thêm?" với "Lưu vẫn" / "Hủy". Nếu user huỷ → sheet không đóng.
6. Vào tab Decks: list deck với count card; tap deck → DeckDetailScreen với list card; tap card → CardDetailSheet (xem note, edit là v1.1).

## 3. UI spec

### SaveToDeckSheet

- BorderRadius top: `AppRadius.borderRadiusSheetTop` (24pt top corners only).
- Background: `AppColors.surface`.
- Padding: `AppSpacing.lg` chiều dọc, `AppSpacing.md` chiều ngang.
- Drag handle trên top: 36×4 với `AppColors.border`.
- Preview card: `AppColors.background` nền (contrast với surface), `AppRadius.borderRadiusSm`, max 2 lines mỗi text + ellipsis.
- Deck row: height 56, leading icon `Icons.style` (24×24) màu `AppColors.primary`, title `AppTypography.bodyEmphasis`, subtitle `<count> thẻ` `AppTypography.caption`, trailing chevron.
- "+ Tạo deck mới" row: outlined style, `AppColors.primary` text + `AppColors.primary` 1px outline (semantic state — exception cho rule no-border).
- TextField (khi đang tạo deck): filled `AppColors.background`, không `OutlineInputBorder`, hint "Tên deck (vd JLPT N3 phim Spirited Away)".
- "Tạo & lưu" button: full-width, height 48, `AppColors.primary` filled, `AppTypography.button`, `AppRadius.borderRadiusMd`.

### DecksScreen (tab)

- AppBar: title "Bộ thẻ" `AppTypography.title`, không trailing action v1.0.
- Body: list (1 cột) decks sorted by `updated_at DESC`.
- Mỗi deck card: `AppColors.surface`, `AppRadius.borderRadiusMd`, padding `AppSpacing.md`, không shadow. Header: lang pair badge + deck name. Footer: card count + due count.
- Empty state: minh hoạ + text "Chưa có deck nào — translate xong và lưu vào deck đầu tiên!"
- Pull-to-refresh: re-pull từ Firestore (v1.2 — v1.0 chỉ local).

### DeckDetailScreen

- AppBar: deck name, trailing menu (rename, delete).
- Body: list card sorted by `created_at DESC`. Mỗi row: source_text (1-line), translated_text (1-line, secondary color).
- FAB: "+ Thêm thẻ thủ công" (v1.1, hidden v1.0 — chỉ thêm qua Save to Deck flow).

## 4. Data schema

### Local (`bamii.db` v1)

```sql
CREATE TABLE decks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  remote_id TEXT,                   -- Firestore doc id (Panji uid scope)
  name TEXT NOT NULL,
  source_lang TEXT NOT NULL,
  target_lang TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE deck_cards (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  remote_id TEXT,
  deck_id INTEGER NOT NULL REFERENCES decks(id) ON DELETE CASCADE,
  source_text TEXT NOT NULL,
  translated_text TEXT NOT NULL,
  source_lang TEXT NOT NULL,
  target_lang TEXT NOT NULL,
  note TEXT,
  created_at TEXT NOT NULL,
  -- SRS state inline (xem PRD_SrsReview.md)
  srs_interval_days INTEGER NOT NULL DEFAULT 0,
  srs_ease REAL NOT NULL DEFAULT 2.5,
  srs_repetitions INTEGER NOT NULL DEFAULT 0,
  srs_due_at TEXT NOT NULL,            -- default = created_at (due ngay)
  srs_last_reviewed_at TEXT,
  srs_state TEXT NOT NULL DEFAULT 'new'  -- 'new' | 'learning' | 'review' | 'lapsed'
);
CREATE INDEX idx_deck_cards_deck ON deck_cards(deck_id);
CREATE INDEX idx_deck_cards_due ON deck_cards(srs_due_at);
```

Soft limits v1.0:
- 50 decks/user (warning ở 45)
- 500 cards/deck (warning ở 450)

### Remote (Firestore mirror, push-only v1.0)

Path:
- `users/{uid}/decks/{deckId}` → name, source_lang, target_lang, created_at, updated_at, card_count_denorm.
- `users/{uid}/decks/{deckId}/cards/{cardId}` → source_text, translated_text, source_lang, target_lang, note, created_at, srs_* fields.

Sync strategy:
- Insert/update local → enqueue write Firestore (best-effort, retry với backoff).
- Pull cross-device → DEFER v1.2.
- Conflict policy v1.2: last-write-wins by `updated_at`.

Firestore security rules cần verify: chỉ owner (`request.auth.uid == userId`) đọc/ghi.

### Provider state

- `decksProvider` → `AsyncValue<List<Deck>>` query DB.
- `deckCardsProvider(deckId)` → `AsyncValue<List<DeckCard>>`.

## 5. Analytics events

| Event | Params | Khi nào |
|---|---|---|
| `save_sheet_open` | `from_screen` (`translate`), `available_decks_count` | User tap Save to Deck |
| `deck_create` | `source_lang`, `target_lang`, `first_card` (bool) | User tạo deck mới |
| `card_save` | `deck_id`, `is_new_deck`, `is_duplicate`, `from_screen` | Card insert thành công |
| `card_save_cancel` | `step` (`sheet`/`duplicate_dialog`) | User huỷ |
| `card_save_duplicate_keep` | `deck_id` | User chọn "Lưu vẫn" trong duplicate dialog |
| `deck_open` | `deck_id`, `card_count`, `due_count` | User tap deck từ Decks tab |
| `deck_delete` | `deck_id`, `card_count` | User xác nhận delete |
| `card_delete` | `deck_id`, `card_id`, `had_been_reviewed` (bool) | User delete card từ DeckDetail |
| `decks_tab_view` | `total_decks`, `total_cards` | User vào Decks tab |

User properties:
- `total_decks` cumulative
- `total_cards_saved` cumulative

## 6. Known constraints (v1.0.0)

- Không edit card sau save — chỉ delete (edit v1.1).
- Không bulk import từ history (translate tab có thể bulk save 1 lúc → v1.1).
- Không share deck — share link defer v1.4.
- Không cross-device sync pull — chỉ push (pull v1.2).
- Tag/category cho deck → v1.3+.
- AI suggested deck name dựa trên source_text → v1.5+.
- Reorder card thủ công trong deck → không có (sort by created_at DESC fix).
- Notes field hidden trong sheet (chỉ DB column ready) — UI input v1.1.

## Out-of-scope (sang version sau)

- Edit card (v1.1)
- Bulk save from history (v1.1)
- Cross-device pull (v1.2)
- Share/export deck (v1.4)
- Smart deck (auto-tag, AI category) (v1.5+)
