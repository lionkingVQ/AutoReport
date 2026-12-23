# PRD — Feature A: Translate Text (ja↔vi, zh↔vi)

**Owner:** Product Manager
**Target version:** v0.5.0 (closed beta) — Feature A đầy đủ. Save/SRS disabled với tooltip "Sắp ra mắt".
**Status:** draft v1 (2026-06-16)
**Related:** Translation API contract [TRANSLATION_API.md](../engineering/TRANSLATION_API.md)

---

## 1. Trigger logic

- Tab default khi user mở Panji (sau onboarding ngôn ngữ).
- Translate auto-trigger sau **600ms idle** kể từ ký tự cuối user gõ (debounce). User cũng có thể tap nút "Translate" thủ công.
- Không trigger khi `source_text.trim().isEmpty`.
- Skip trigger nếu offline; thay thế bằng banner "Bạn đang offline — cần kết nối để dịch" với CTA retry.
- Retry button trên error state: re-fire translate request với cùng input.

## 2. User flow

1. User mở app → land Translate tab.
2. Top: language pill `JA → VI` (default theo onboarding). Tap pill mở bottom sheet chọn cặp (4 cặp: ja→vi, vi→ja, zh→vi, vi→zh). Tap icon swap giữa pill: hoán đổi source ↔ target.
3. Source TextField (multiline, autofocus) — user gõ/paste/dictate (dictate là v1.1).
4. Auto-translate sau 600ms idle hoặc tap "Translate" button.
5. Result card hiện kết quả + 3 nút: **Copy** / **Save to Deck** (disabled v0.5, enabled v1.0) / **Speak** (v1.1).
6. Bên dưới result: history scroll list 20 lượt gần nhất; tap entry để load lại vào source.
7. Error: inline banner đỏ + Retry CTA. Loading: shimmer trên result card.

## 3. UI spec

Layout 2 pane vertical, source trên — translation dưới. Phải dùng đúng design system token, không hardcode.

- **Background:** `AppColors.background` (`#F5F5F5`)
- **Source TextField:** `AppColors.surface` (white), `AppRadius.borderRadiusMd` (16pt), padding `AppSpacing.md`, không `boxShadow`, không `Border.all()`.
- **Language pill:** `AppColors.primarySurface` background, text `AppColors.primary`, height 36, `AppRadius.borderRadiusFull`.
- **Swap icon:** giữa 2 pill (source / target), kích thước 40×40, tap target ≥ 44.
- **Translate button** (manual fallback): `AppColors.primary` filled, `AppTypography.button`, `AppRadius.borderRadiusMd`.
- **Result card:** `AppColors.surface`, `AppRadius.borderRadiusMd`, padding `AppSpacing.md`, không shadow.
- **Action row** (Copy/Save/Speak): 3 icon-text buttons cách nhau `AppSpacing.sm`. Disabled state opacity 0.4.
- **History list:** divider giữa entry = `AppColors.background` block 1px, không underline. Mỗi entry: source text (`AppTypography.body`), translated text (`AppTypography.bodySecondary` màu `AppColors.textSecondary`).
- **Loading state:** shimmer rectangle 3-line trong result card.
- **Error banner:** background `AppColors.error.withOpacity(0.12)`, text `AppColors.error`, icon ⓘ.

Empty state khi source empty: hiện 3 câu mẫu (theo cặp ngôn ngữ chọn). Vd ja→vi: "こんにちは", "ありがとうございます", "お元気ですか?". Tap để fill source.

## 4. Data schema

### Local (`bamii.db` v1)

Table `translation_history` (đã có trong app_database.dart):

```sql
CREATE TABLE translation_history (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  source_lang TEXT NOT NULL,        -- 'ja' | 'zh' | 'vi'
  target_lang TEXT NOT NULL,
  source_text TEXT NOT NULL,
  translated_text TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE INDEX idx_translation_history_created ON translation_history(created_at DESC);
```

Cap 100 entries (FIFO — xoá oldest khi insert vượt cap). KHÔNG sync Firestore (privacy + cost).

### Remote (Panji API)

Xem [TRANSLATION_API.md](../engineering/TRANSLATION_API.md) cho contract đầy đủ.

### Provider state (Riverpod)

- `translateLangPairProvider` → `LangPair` (source/target) — persist qua `user_settings`.
- `translateSourceTextProvider` → `String` (current input, không persist).
- `translateResultProvider` → `AsyncValue<TranslationResult>` — debounced future.
- `translationHistoryProvider` → `AsyncValue<List<TranslationEntry>>` — query DB top 20.

## 5. Analytics events

Đặt tên `snake_case`. Method `AnalyticsService.instance.logXxx(...)`.

| Event | Params | Khi nào |
|---|---|---|
| `translate_request` | `source_lang`, `target_lang`, `char_count`, `trigger` (`auto`/`manual`) | Bắt đầu request |
| `translate_success` | `latency_ms`, `char_count_in`, `char_count_out` | Response 200 |
| `translate_error` | `error_code`, `latency_ms` | Response 4xx/5xx hoặc timeout |
| `translate_swap_langs` | `from_pair`, `to_pair` | User tap swap |
| `translate_copy_result` | `char_count` | User tap Copy |
| `translate_history_open` | `entry_age_seconds` | User tap entry trong history |
| `translate_sample_tap` | `sample_index` (0/1/2) | User tap câu mẫu trong empty state |
| `translate_retry_tap` | `error_code` | User tap Retry trên error banner |

User properties to update:
- `last_translate_pair` (vd `ja-vi`) — mỗi lần translate success.
- `total_translations` cumulative count.

## 6. Known constraints (v0.5.0)

- Chỉ text input — không OCR, không voice input (v1.1).
- Không streaming response — chờ full response.
- History local-only, không cross-device sync (v1.2).
- Không offline cache (online required).
- Max 1000 chars/request — UI hiện counter "X / 1000" khi gần limit, disable Translate button nếu vượt.
- Save to Deck button disabled với tooltip "Sắp ra mắt" (enabled v1.0 khi Feature B ship).
- Speak button hidden (chỉ enabled v1.1).
- Không alternative translations (response field `alternatives` được parse nhưng không render v0.5).
- Không context toggle (general / formal / casual) — defer v1.5.
- Không auto-detect source lang — user phải chọn pill (defer v1.2 với "auto" option).
- Không paginated history — chỉ hiện 20 entry gần nhất.

## Out-of-scope (tracking sang version sau)

- Camera OCR scan → v1.1
- Voice input + TTS → v1.1
- Edit/delete history entry → v1.2
- Share translation qua native share sheet → v1.1
- Streaming token-by-token render → v1.3 (đánh giá lại theo feedback)
