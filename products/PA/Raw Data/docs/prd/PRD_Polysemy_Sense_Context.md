# PRD — Polysemy / Sense-in-Context (từ đa nghĩa)

**Status**: Draft · **KHÔNG gated** (không phụ thuộc Blocker F) · **Handoff-ready.**
**Author**: Alex (PM)  ·  **Last Updated**: 2026-08-17  ·  **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), ui-designer, retention-skill-app, code-reviewer (hard gate), deployment-engineer
**Roadmap**: **v2.5b — làm sau v2.5** (đã ship: Read Pro / content_history v9 + `card_examples`). Cùng với Kanji-Delta Tier A là 2 việc near-term làm được ngay, KHÔNG chờ blocker.

> **Nguồn chân lý code (file:line THẬT — đã verify):**
> - **Word Detail:** `lib/features/translate/word_detail_sheet.dart` — nhánh JP `_JpSuccessContent` (class l.588) render meanings tại **l.601** (`result.meanings.take(4)`) → map bullet **l.622**, kanji section **l.651-654**, `_HanVietChip` JP **l.659**; nhánh ZH `_ZhSuccessContent` render `result.meaningsVi`, `_HanVietChip` ZH **l.554**, `_UserExamplesSection` (câu ngữ cảnh v2.5) **l.557 / l.662**. **Điểm chèn khối "sense" = ngay vùng render meanings (JP ~l.619-640, ZH tương ứng).**
> - **Models (data ĐÃ CÓ SẴN — KHÔNG viết lại dataset):** `lib/data/models/mazii_result.dart` — `MaziiResult.meanings` = `List<MaziiMeaning>` (mỗi block: `mean`, `kind` = POS 名詞/動詞…, `examples`). `lib/data/models/hanzii_result.dart:7` — `HanziiResult.meaningsVi` = `List<String>`.
> - **Save:** `lib/features/decks/save_to_deck_sheet.dart` (sheet) → `saveCardToDeck` tại `lib/data/providers/decks_providers.dart:93`. Dedup hiện tại = `db.cardExists(deckId, sourceText, sourceLang)` tại **l.159** (chỉ theo surface) → insert `db.insertCard(...)` **l.171**. **PHẢI mở rộng dedup + insert để tính cả sense.**
> - **DB:** `lib/data/database/app_database.dart` — schema **HIỆN TẠI = v9** (l.13/l.31, v9 = content_history library / Read Pro). ⚠️ Handoff gốc ghi "v8→v9" là **SAI/stale**. Migration cho feature này là **v9→v10** (thêm `deck_cards.sense_note TEXT` nullable), block `if (oldVersion < 10)`, bump `version: 10`.
> - **SRS + câu ngữ cảnh:** `lib/data/providers/srs_tier_session_provider.dart`, `ReviewCardFaces`; `card_examples` table + `CardExample` model + `card_example_provider` (ĐÃ SHIP v2.5, migration v5) — tái dùng để hiện câu ngữ cảnh khi ôn.
> - Model card: `lib/data/models/deck_card.dart` (`DeckCard.fromMap`) — thêm field `senseNote`.

---

## 1. Problem / JTBD

Một từ JA/ZH mang **nhiều nghĩa theo ngữ cảnh** (打, 意思, 生, かける…). Panji hiện chỉ surface 1 nghĩa nổi → user:
1. **không biết từ này đa nghĩa** (tưởng đã "học xong" khi mới nắm 1/N nghĩa),
2. **không biết nghĩa nào áp dụng** ở câu đang gặp,
3. **khi lưu vào deck chỉ lưu 1 nghĩa** → các nghĩa khác mất luôn; ôn SRS củng cố sai/thiếu.

> **JTBD:** "Khi tôi tra một từ Nhật/Trung, tôi muốn biết nó có mấy nghĩa, nghĩa nào hợp câu tôi đang đọc, và lưu **đúng nghĩa đó** thành thẻ — để vốn từ của tôi sâu chứ không chỉ rộng."

**Fact (data đã có, code được ngay):** JA đã trả `List<MaziiMeaning>` (kèm POS + ví dụ mỗi nghĩa); ZH đã trả `List<String>` nhiều nghĩa. App chỉ đang **hiển thị phẳng** và **lưu 1 khối** — feature này là *surfacing + phân biệt lúc lưu*, không cần dataset mới.

**Positioning:** KHÔNG gated. Không phụ thuộc Blocker F. Sibling depth-play cùng Kanji-Delta Tier A.

---

## 2. Goals & North Star

**Panji NSM = words-learned (chiều sâu) + sessions/week.** Feature này kéo **chiều sâu**: đếm "nghĩa học được" chứ không chỉ "surface học được".

| Goal | Metric | Baseline | Target | Window |
|------|--------|----------|--------|--------|
| User nhận biết đa nghĩa | % lookup từ đa nghĩa có expand "nghĩa khác" | 0 (mới) | ≥ 30% | 60d |
| Lưu đúng nghĩa | % save từ đa nghĩa đi qua sense picker (không mặc định mù) | 0 | ≥ 60% | 60d |
| Chiều sâu vốn từ | # surface có ≥2 sense đã học / WAU | 0 | tăng dần | 90d |
| Guardrail | Crash-free save flow | hiện tại | ≥ 99.5% | liên tục |

---

## 3. Scope

**IN (v2.5b):**
- **Lớp 1 — Word Detail surfacing:** khối "Nghĩa trong câu này" + list "N nghĩa khác" (kèm POS + 1 ví dụ) + badge "✦ N nghĩa". Chỉ hiện khi số nghĩa ≥ `kPolysemyThreshold`.
- **Lớp 2 — Save sense picker:** chọn nghĩa lúc lưu → `deck_cards.sense_note`. Dedup theo `(surface, sense_note)`.
- **Lớp 3 — Vocab list:** badge "✦ N nghĩa"; highlight chỉ khi 1 surface đã học ≥2 sense.
- **Lớp 4 — SRS:** card theo `(surface + sense)`; ôn hiện câu ngữ cảnh từ `card_examples`.

**OUT:** xem §11.

---

## 4. Content model — định nghĩa "sense"

**"Sense"** = 1 nghĩa distinct của 1 surface (từ). Định nghĩa vận hành theo nguồn dict:

| Nguồn | 1 sense = | Có POS? | Có ví dụ? |
|---|---|---|---|
| **JA (Mazii)** | 1 phần tử `MaziiMeaning` trong `result.meanings` | ✅ `kind` (名詞/動詞…) | ✅ `examples` per meaning |
| **ZH (Hanzii)** | 1 string trong `result.meaningsVi` | ⚠️ chỉ `partOfSpeech` cấp từ (không per-sense) | dùng `result.examples` cấp từ |

- **`sense_note` (persist)** = **CHUỖI text nghĩa** đã chọn (vd `"đánh, đấm"`), **KHÔNG lưu index** — thứ tự dict có thể đổi giữa các lần gọi API, index sẽ trỏ sai nghĩa.
- **Active sense (MVP)** = nghĩa index 0 (nghĩa 1). **KHÔNG auto-đoán nghĩa theo câu** — WSD để phase sau (§12). Đây là mặc định của sense picker, user tự đổi.
- **`kPolysemyThreshold`** = const tunable, **đề xuất ≥ 3**. `senseCount < threshold` → coi như từ đơn nghĩa (không badge, không picker, hành xử như hiện tại).

---

## 5. Flows (4 lớp)

### 5.1 Lớp 1 — Word Detail surface sense
1. Mở Word Detail từ JA/ZH. Tính `senses` (JA: map `meanings` → `(mean, kind, firstExample)`; ZH: map `meaningsVi` → `(mean, null, null)`).
2. Nếu `senses.length ≥ kPolysemyThreshold`:
   - Badge **"✦ {n} nghĩa"** cạnh từ (dùng pattern `level_badge.dart`, màu `AppColors.accent`).
   - Khối **"Nghĩa trong câu này"** = active sense (nghĩa 1) in đậm/nổi.
   - Khối gập **"{n} nghĩa khác"** (mặc định collapsed) → expand hiện list nghĩa còn lại, mỗi dòng: `mean  (kind)` + 1 ví dụ nếu có.
   - Fire `polysemy_senses_shown {senses_count}` (khi khối render), `polysemy_other_senses_expand` (khi user mở).
3. Nếu `< threshold` → render y như hiện tại (§ nguồn chân lý l.619-640), KHÔNG badge/khối.

### 5.2 Lớp 2 — Save sense picker
1. User bấm lưu từ đa nghĩa (`senses.length ≥ threshold`) → **trước** khi vào deck-list, hiện **bước chọn nghĩa** (mặc định active sense).
2. Fire `sense_picker_shown`. User chọn 1 sense → tiếp `SaveToDeckSheet` như cũ.
3. Lưu: truyền `senseNote = senses[chosen].mean` xuống `saveCardToDeck` → `insertCard(..., senseNote)`. Fire `sense_saved {sense_index}` (chỉ index vị trí, **KHÔNG log text**).
4. Từ đơn nghĩa (`< threshold`) → **bỏ qua picker hoàn toàn**, flow cũ nguyên vẹn (`senseNote = null`).

### 5.3 Lớp 3 — Vocab list
1. Trong list thẻ: badge **"✦ {n} nghĩa"** trên card có sense (khi dict còn cho biết từ đó đa nghĩa).
2. **Highlight** (nhấn mạnh visual) **chỉ khi 1 surface đã học ≥2 sense** trong deck — chống loãng (không highlight mọi từ đa nghĩa).
3. Nhãn phụ "nghĩa ít gặp" cho sense hiếm (nếu dict xếp cuối / có flag — best-effort, optional).
4. Fire `polysemy_multi_sense_learned {surface_len}` khi 1 surface đạt ≥2 sense học.

### 5.4 Lớp 4 — SRS
1. Card key hiệu dụng = `(surface + sense_note)` → 2 sense của cùng surface = 2 card độc lập, due riêng.
2. Khi ôn (`ReviewCardFaces`): mặt sau hiện `sense_note` + **câu ngữ cảnh từ `card_examples`** (tái dùng `card_example_provider`, đã ship v2.5).
3. Card cũ `sense_note = null` → ôn như hiện tại (không có dòng sense).

---

## 6. Implementation guide (cho session code)

### 6.1 Migration v9→v10 (`app_database.dart`)
```dart
// _initDb: version: 10  (v10: deck_cards.sense_note — polysemy sense-in-context)
if (oldVersion < 10) {
  await db.execute(
    'ALTER TABLE deck_cards ADD COLUMN sense_note TEXT', // nullable, no default
  );
}
```
- Backward-compat: card cũ → `sense_note = NULL` → hành xử "đơn nghĩa" (không hiện sense). Không backfill.
- Cập nhật doc-comment header (l.12) sang v10.

### 6.2 Insert + dedup theo sense (`decks_providers.dart` + `app_database.dart`)
```dart
// saveCardToDeck: thêm optional param
Future<DeckCard?> saveCardToDeck({
  ...,
  String? senseNote,          // null = từ đơn nghĩa, giữ hành vi cũ
  bool forceInsertDuplicate = false,
}) async {
  ...
  // Dedup PHẢI tính cả sense — nếu không nghĩa thứ 2 bị coi là trùng → mất.
  final isDuplicate = await db.cardExists(
    deckId: resolvedDeckId,
    sourceText: sourceText,
    sourceLang: sourceLang,
    senseNote: senseNote,     // ← MỚI: null so null, chuỗi so chuỗi
  );
  ...
  final cardId = await db.insertCard(
    deckId: resolvedDeckId,
    sourceText: sourceText,
    translatedText: translatedText,
    sourceLang: sourceLang,
    targetLang: targetLang,
    senseNote: senseNote,     // ← MỚI
  );
}
```
```sql
-- cardExists: mở rộng WHERE. NULL cần IS so sánh riêng (SQL NULL != NULL).
SELECT 1 FROM deck_cards
WHERE deck_id = ? AND source_text = ? AND source_lang = ?
  AND ( (sense_note IS NULL AND ? IS NULL) OR sense_note = ? )
LIMIT 1;
```
> ⚠️ **Load-bearing:** dedup cũ chỉ `(surface, lang)`. Không thêm `sense_note` vào cả `cardExists` **và** `insertCard` → lưu sense thứ 2 sẽ trả `null` (duplicate) → **mất nghĩa**. Đây là bug chính feature phải né.

### 6.3 `_SensesSection` widget (`word_detail_sheet.dart`)
- Chèn trong `_JpSuccessContent` (thay/bọc vùng meanings l.619-640) và nhánh ZH tương ứng.
- Input: `List<SenseVM>` (`mean`, `kind?`, `example?`). Compute từ `result.meanings` (JA) / `result.meaningsVi` (ZH).
- Render:
  - `if (senses.length >= kPolysemyThreshold)`: badge "✦ N nghĩa" + active sense nổi + `ExpansionTile`/toggle "N nghĩa khác".
  - `else`: fallback list phẳng như hiện tại.
- Màu/chữ **`AppColors` token** (`AppColors.accent` cho badge, `AppColors.primaryText` cho nhấn). **Bỏ `const`** ở widget dùng token (rule dark-mode facade).

### 6.4 Sense picker (trước `SaveToDeckSheet`)
- Widget `SensePickerSheet.show(context, senses, defaultIndex: 0)` → trả `SenseVM?`.
- Chỉ show khi `senses.length >= kPolysemyThreshold`; ngược lại return active sense luôn (skip UI).
- Kết quả → `senseNote` truyền vào `saveCardToDeck`. Radio list, mặc định index 0.

### 6.5 SRS wire
- `DeckCard` + `.fromMap`: thêm `final String? senseNote;` (đọc key `sense_note`).
- `ReviewCardFaces`: nếu `card.senseNote != null` → hiện dòng sense trên mặt sau + câu từ `card_example_provider(cardId)`.

---

## 7. Files — reuse vs new

| File | reuse/new | Việc |
|---|---|---|
| `app_database.dart` | edit | migration v9→v10 (`sense_note`), `cardExists`/`insertCard` +senseNote |
| `decks_providers.dart` | edit | `saveCardToDeck(... senseNote)` + dedup theo sense |
| `deck_card.dart` | edit | field `senseNote` + `fromMap` |
| `word_detail_sheet.dart` | edit | `_SensesSection` (JA l.619-640 + ZH) + badge "✦ N nghĩa" |
| `sense_picker_sheet.dart` | **new** | chọn nghĩa trước khi lưu |
| `save_to_deck_sheet.dart` | edit | nhận `senseNote`, gọi picker khi đa nghĩa |
| `srs_tier_session_provider.dart` / `ReviewCardFaces` | edit | hiện `sense_note` + câu ngữ cảnh khi ôn |
| `card_example_provider` / `card_examples` | **reuse** | câu ngữ cảnh (đã ship v2.5) |
| `mazii_result.dart` / `hanzii_result.dart` | **reuse** | `meanings` / `meaningsVi` (không sửa) |
| `level_badge.dart` | pattern | style badge "✦ N nghĩa" |
| const `kPolysemyThreshold` | **new** | ngưỡng đa nghĩa (đề xuất 3) |

---

## 8. Acceptance Criteria

- [ ] Từ JA đa nghĩa (vd 生 / かける) mở Word Detail → hiện đủ **N nghĩa** (active + "N nghĩa khác" expand), mỗi nghĩa kèm POS `kind` + ví dụ nếu có; badge "✦ N nghĩa" hiện.
- [ ] Từ ZH đa nghĩa (vd 打 / 意思) → hiện đủ nghĩa từ `meaningsVi`; badge hiện.
- [ ] Từ có `senseCount < kPolysemyThreshold` → **KHÔNG** badge/picker; render y hệt hiện tại.
- [ ] Lưu **2 sense khác nhau của cùng 1 surface** vào cùng deck → tạo **2 card riêng** (dedup không nuốt sense thứ 2).
- [ ] Lưu lại đúng `(surface, sense_note)` đã có → vẫn nhận diện duplicate (dialog "lưu vẫn lưu").
- [ ] Card cũ (`sense_note = null`) sau migrate v9→v10 → mở/ôn bình thường, không crash, không hiện dòng sense trống.
- [ ] Ôn SRS card có sense → mặt sau hiện `sense_note` + câu ngữ cảnh từ `card_examples`.
- [ ] Vocab list: highlight **chỉ** khi 1 surface đã học ≥2 sense.
- [ ] `flutter analyze` sạch; `./scripts/check_i18n.sh` pass 18 locale.

---

## 9. Analytics (`docs/ANALYTICS_EVENTS.md`; snake_case; impression+action+exit; **KHÔNG log text/nghĩa/từ user** — chỉ count/flag/enum)

| Event | Khi nào | Params |
|---|---|---|
| `polysemy_senses_shown` | khối sense render (impression) | `senses_count` (int) |
| `polysemy_other_senses_expand` | user mở "N nghĩa khác" (action) | — |
| `sense_picker_shown` | picker hiện lúc lưu (impression) | `senses_count` (int) |
| `sense_saved` | lưu 1 sense (action) | `sense_index` (int — **vị trí, KHÔNG text**) |
| `polysemy_multi_sense_learned` | 1 surface đạt ≥2 sense học | `surface_len` (int) |

> Cấm log nội dung nghĩa/câu. Chỉ metadata số/enum. Đăng ký cả 5 event vào `ANALYTICS_EVENTS.md` + thêm `logXxx()` trong `AnalyticsService`.

---

## 10. i18n (×18 locales — `strings_*.dart` qua `AppStrings`)

| Key | EN gợi ý |
|---|---|
| `polysemy_badge` | ✦ {n} senses |
| `polysemy_active_sense_label` | Meaning in this context |
| `polysemy_other_senses` | {n} other senses |
| `sense_picker_title` | Which meaning are you saving? |
| `sense_picker_default_hint` | Meaning 1 selected by default |
| `sense_rare_label` | Less common |
| `srs_sense_label` | Sense |

- `check_i18n.sh` phải pass (key parity 18 locale) trước commit — thiếu 1 locale = crash locale đó.

---

## 11. Out of Scope

- **Auto-WSD** (tự đoán nghĩa active theo câu). MVP: user chọn lúc lưu. Heuristic / eUp-cache = phase sau (§12).
- **Cross-ref ZH↔JA sense** (map nghĩa giữa 2 ngôn ngữ).
- Sinh giải thích AI per-sense; gộp/merge sense trùng nghĩa; edit `sense_note` thủ công sau khi lưu.
- Per-char ZH sense alignment.

---

## 12. Open Questions

1. `kPolysemyThreshold` = **3**? (đề xuất 3 — đủ để "đa nghĩa" có ý nghĩa, không spam từ 2-nghĩa nhẹ). Owner: PM + retention-skill-app.
2. Phase sau: heuristic đoán active sense theo câu nguồn (context passage) hay eUp-cache sense phổ biến? Owner: flutter-expert spike.
3. ZH thiếu POS per-sense (chỉ `partOfSpeech` cấp từ) — hiện "nghĩa khác" không có nhãn loại từ; chấp nhận cho v1? Owner: PM.
4. Sense picker là **bước riêng trước** `SaveToDeckSheet` hay **inline** trong sheet? (đề xuất bước riêng — tách funnel `sense_picker_shown`). Owner: ui-designer.

---

## 13. ⚠️ Gotchas / lưu ý cho session code

- **WSD "thà thiếu còn hơn sai":** MVP **KHÔNG** auto-đoán nghĩa active bừa. User chọn lúc lưu. Đoán sai nghĩa → củng cố sai trong SRS, tệ hơn không có.
- **`sense_note` là CHUỖI nghĩa, KHÔNG lưu index** — thứ tự dict đổi giữa các call → index trỏ sai. Persist text.
- **Dedup PHẢI tính sense** — sửa cả `cardExists` **và** `insertCard`. NULL so sánh bằng `IS NULL` (SQL `NULL != NULL`). Bỏ sót → mất nghĩa thứ 2 (bug chính).
- **Backward-compat:** card cũ `sense_note = null` = hành xử như hiện tại. Không backfill, không hiện dòng sense trống.
- **Threshold gate:** dưới ngưỡng → tuyệt đối không đổi UI/flow hiện tại (không badge, không picker).
- **Design token:** `AppColors.*`, bỏ `const` ở widget dùng token (facade dark-mode). Badge dùng `AppColors.accent`.
- **Analytics:** snake_case, chỉ count/flag/enum, **KHÔNG log nghĩa/từ/câu**; đăng ký `ANALYTICS_EVENTS.md`.
- **DB version:** đúng **v9→v10** (handoff gốc "v8→v9" là stale). Bump `version: 10` + `if (oldVersion < 10)` + doc header.
- **code-reviewer hard gate** trước build (CLAUDE.md); test sim JA + ZH + migrate từ v9.

---

## 14. Build sequence (CLAUDE.md)

1. **Data model / migration**: `app_database.dart` v9→v10 (`sense_note`); `DeckCard.senseNote` + `fromMap`; `insertCard`/`cardExists` +senseNote (dedup theo sense).
2. **Word Detail surfacing**: `_SensesSection` (JA l.619-640 + ZH) + badge "✦ N nghĩa" + `kPolysemyThreshold`.
3. **Sense picker + save wire**: `sense_picker_sheet.dart` → `save_to_deck_sheet.dart` → `saveCardToDeck(... senseNote)`.
4. **Vocab list badge**: badge + highlight khi surface có ≥2 sense học.
5. **SRS wire**: `ReviewCardFaces` hiện `sense_note` + câu ngữ cảnh từ `card_example_provider`.
6. **i18n**: thêm 7 key ×18, `check_i18n.sh` pass.
7. **Analytics**: 5 `logXxx()` trong `AnalyticsService` + `ANALYTICS_EVENTS.md`.
8. **code-reviewer (hard gate)** → Evidence Collector → **test sim** (JA + ZH, save 2 sense cùng surface, migrate từ v9, card cũ null-safe) → build.
