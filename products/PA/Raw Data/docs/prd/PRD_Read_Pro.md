# PRD: Read Pro — Premium Reading Aids on Any Pasted Text

**Status**: Draft
**Author**: Alex (PM)  **Last Updated**: 2026-08-14  **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), ui-designer, retention-skill-app, code-reviewer (gate), deployment-engineer
**Related**: `docs/TRANSLATION_API.md`, `lib/features/content/`, `docs/PRD_*` (Translate / Save-to-Deck / SRS)

> Nguyên tắc: Read Mode **vẫn free để vào**. Read Pro chỉ gate các tính năng đọc nâng cao mới. PRD này cũng **gỡ dead code gate** cũ (`ContentScreen.show()` trigger `'content'`).

---

## 1. Problem / JTBD

**Current state (fact).** Read/Content Mode hôm nay: user paste một đoạn JA/ZH → tokenize line-by-line (Kuromoji JA / iOS `NLTokenizer` / Jieba ZH qua `contentTokenizerFor`) → tap từ CJK để tra (`WordDetailSheet`) và lưu deck; có bulk-save toàn bộ từ mới; passage lưu ở `content_history` (DB v8). Đã có furigana/pinyin aid best-effort (`ReadingAidService` → `/v1/furigana`, `/v1/pinyin`) bật/tắt qua `contentAidEnabledProvider`.

**Dead gate.** `ContentScreen.show()` gate premium bằng trigger `'content'` (fire `logContentPaywallHit` + `PaywallScreen.show(trigger: 'content')`) — nhưng **không có caller nào gọi `.show()`**. Entry duy nhất là tab "Read" ở bottom-nav, dựng `ContentScreen()` trực tiếp → bypass gate. Read Mode thực chất đang FREE. Read Pro **giữ nguyên free-to-enter** và **xoá gate chết này**.

**JTBD (user).**
> "Khi tôi gặp một đoạn tiếng Nhật/Trung bất kỳ — bài báo, lời bài hát, tin nhắn, tài liệu của tôi — tôi muốn đọc hiểu trọn vẹn (âm đọc, nghĩa cả câu, nghe phát âm) ngay trong Panji, và biến từ mới thành thẻ học, để tôi tiến bộ mà không phải nhảy sang 3 app khác."

**Pain hiện tại.** Furigana/pinyin có nhưng lẻ; muốn hiểu cả câu phải copy sang tab Translate (tốn quota 20/ngày, mất ngữ cảnh passage); không nghe được cả đoạn; passage cũ dễ mất (history phẳng, không có tên/tiến độ). Người học trung cấp muốn "đọc sâu" một văn bản chứ không chỉ tra lẻ từ.

---

## 2. Goals & North Star

**Panji NSM = words-learned + sessions/week.** Read Pro kéo cả hai + mở kênh premium conversion mới:

- **Words-learned ↑**: đọc sâu (ruby + dịch cả câu) làm bulk-save & tap-lookup tự nhiên hơn → nhiều thẻ vào SRS hơn / passage. "Mark learned in-context" nối reading → deck mastery.
- **Sessions/week ↑**: reading library (mở lại, đọc lại, tiến độ) tạo lý do quay lại một passage nhiều buổi — reading trở thành thói quen lặp, không phải hành động một lần.
- **Premium conversion ↑**: ruby free là hook kéo dùng thường xuyên; ba tường thành có ý nghĩa (dịch cả đoạn, nghe cả đoạn, thư viện không giới hạn) là các paywall moment đúng lúc user đang có động lực cao.

| Goal | Metric | Baseline | Target | Window |
|------|--------|----------|--------|--------|
| Đọc sâu hơn | Ruby toggle usage / reading session | 0 (mới) | ≥ 45% session bật ruby | 60d |
| Reading → SRS | Bulk-save hoặc tap-save / reading session | đo lúc launch | +25% | 60d |
| Habit | Passages mở lại (library reopen) / WAU | 0 | ≥ 15% WAU reopen ≥1 | 90d |
| Conversion | Paywall→purchase từ 3 trigger read | 0 | ≥ 3% hit→purchase | 90d |
| Guardrail | Crash-free reading sessions | hiện tại | ≥ 99.5% | liên tục |

---

## 3. Positioning (1 para)

Sibling app **Todaii: Easy Chinese/Japanese** (mobi.eup.cnnews / id1107177166, cùng eUp) là **curated graded news reader**: tap-lookup, dịch cả bài, grammar tips, audio 6 giọng/tốc độ, furigana toggle; VIP $8.99/3mo · $14.99/yr · $21.99 lifetime. **Wedge của Panji Read Pro: đưa các reading aid cỡ Todaii lên BẤT KỲ text nào user tự paste** (bài báo, lời nhạc, chat, tài liệu của họ) và **nối thẳng vào SRS của Panji** — không phải một news feed dựng sẵn. Todaii cho bạn nội dung; Panji cho bạn công cụ đọc bất cứ gì bạn có, rồi biến nó thành vốn từ. **Không làm news feed** trong phạm vi này (đó là Tier 2, out of scope).

---

## 4. FIXED Scope — Free vs Premium (không mở lại)

**FREE (mọi người):**
- Vào Read Mode, tap-lookup 1 từ, bulk-save từ.
- **Full-passage ruby** — furigana (JA) / pinyin (ZH) phủ trên toàn passage, kèm toggle **"ẩn để tự kiểm tra" (hide to self-test)**. Đây là **hook free**. Reuse `ReadingAidService`; regex tách reading `漢字(かな)` đã có ở `_FuriganaView`.

**PREMIUM (gate `PremiumService.instance.isPremium` + `PaywallScreen.show(trigger: ...)`):**
- **Full-passage translation** — 1 tap dịch cả đoạn, hiển thị **sentence-aligned / bilingual** (câu nguồn ↔ bản dịch). Reuse `TranslationService` (`/v1/translate`). **Tách khỏi** quota 20/ngày của tab Translate — Read Pro translation là feature premium, **không tính** vào quota đó.
- **Listen to whole passage** — TTS phát cả đoạn, **karaoke highlight theo câu**, chỉnh tốc độ + giọng. Reuse `TtsService` (`speakAndWait`, background-audio, lang resolve như Audio Review).
- **Reading library + progress** — lưu passage vào thư viện cá nhân (trên `content_history`), mở lại/đọc lại, và **đánh dấu từ đã học in-context**. Free giữ cap nhỏ (**đề xuất: 3 passage gần nhất**); Premium = **không giới hạn passage + progress**.

---

## 5. User Stories

**Free reader (Mai — sinh viên N4, học tự học, chưa trả tiền):**
- S1: Là free reader, tôi paste một đoạn JA và thấy **furigana trên mọi kanji cả đoạn**, để đọc trôi mà không phải tap từng từ. AC: ruby hiện mặc định khi bật; tap chữ vẫn mở `WordDetailSheet`.
- S2: Là free reader, tôi **ẩn ruby để tự kiểm tra** trí nhớ âm đọc, rồi bật lại để đối chiếu. AC: toggle không mất trạng thái passage; không gọi lại API khi bật lại (cache trong session).
- S3: Là free reader, khi tôi tap **"Dịch cả đoạn"**, tôi thấy paywall giải thích rõ giá trị (không phải lỗi cụt). AC: `read_translate_paywall_hit` fire; nội dung passage giữ nguyên sau khi đóng paywall.

**Premium reader (Huy — đi làm, học JLPT N2, đã Premium):**
- S4: Là premium reader, tôi tap **"Dịch cả đoạn"** và thấy **từng câu nguồn kèm bản dịch bên dưới** để soi nghĩa theo ngữ cảnh. AC: mapping câu↔dịch đúng thứ tự; câu tap-lookup vẫn hoạt động.
- S5: Là premium reader, tôi **nghe cả đoạn** với câu đang đọc được **highlight**, chỉnh tốc độ để luyện nghe. AC: highlight bám câu đang phát; pause/resume; không kẹt im lặng vô hạn (watchdog `speakAndWait`).
- S6: Là premium reader, tôi **lưu passage vào thư viện**, đặt tên, mở lại tuần sau và thấy **từ đã học được đánh dấu**. AC: unlimited passage; progress & learned-markers bền qua restart.

---

## 6. Flows (từng feature)

### 6.1 Full-passage Ruby (FREE)
1. User commit passage → tokenize (đã có) → reading view.
2. Ruby toggle (mở rộng `_AidToggle`/`contentAidEnabledProvider`) có **3 trạng thái hiển thị**: `show` (ruby trên mọi từ) / `hide` (ẩn — self-test) / (JA) tap-per-word vẫn luôn có.
3. Bật `show` → gọi `ReadingAidService.furigana/pinyin` (best-effort, null → fallback plain). JA render true ruby trên kanji (reuse `_FuriganaView` regex). ZH: pinyin **không per-char aligned** từ API → render **caption pinyin trên mỗi dòng/câu** (giữ cách hiện tại, không bịa alignment).
4. Kết quả cache theo passage trong session; toggle hide/show không refetch. Fire `read_ruby_toggle` (state=show|hide).
5. Không paywall. Đây là hook.

### 6.2 Full-passage Translation (PREMIUM)
1. Reading view có nút **"Dịch cả đoạn"**.
2. Tap → check `PremiumService.instance.isPremium`.
   - **Non-premium**: fire `read_translate_paywall_hit` → `PaywallScreen.show(trigger: 'read_translate')`. Passage giữ nguyên.
   - **Premium**: fire `read_translate_all_tap` → segment passage thành câu (§7) → gọi `/v1/translate` (whole-passage hoặc per-sentence, xem Open Q) → render **bilingual sentence-aligned**: mỗi câu nguồn (vẫn tap-lookup được) + bản dịch VI/EN bên dưới.
3. Loading state per-section; lỗi 1 câu → hiện câu nguồn + inline retry, không sập cả view.
4. **Không tính quota 20/ngày** của Translate tab (đường gọi riêng, không đụng `kFreeTranslationsPerDay` counter).

### 6.3 Listen to Whole Passage (PREMIUM)
1. Reading view có nút **"Nghe cả đoạn"** + control (play/pause, speed, voice).
2. Tap → gate premium.
   - **Non-premium**: `read_listen_paywall_hit` → `PaywallScreen.show(trigger: 'read_listen')`.
   - **Premium**: `read_listen_start` → controller đọc **tuần tự từng câu** bằng `TtsService.speakAndWait(sentence, lang)`; sau mỗi câu → `read_listen_start`(chỉ 1 lần)/tiến câu kế; highlight câu đang phát.
3. Background audio bật (`enableBackgroundAudio`), kết thúc gọi `endAudioSession` để không rò `.playback` sang word-tap TTS. Speed = `setSpeechRate`; voice chọn từ `getVoices` lọc theo lang (nếu >1). Nếu lang pack thiếu → thông báo nhẹ (`read_listen_unavailable` UX), không crash.
4. Fire `read_listen_complete` khi hết passage; `read_listen_stop` khi user dừng.

### 6.4 Reading Library + Progress (PREMIUM cap)
1. Editor state đã list `content_history` (recent passages). Read Pro nâng thành **Library**: mỗi item có title (auto từ N ký tự đầu, sửa được), saved-flag, learned-word markers, progress.
2. **Save**: nút "Lưu vào thư viện" trên reading view.
   - Free: được lưu nhưng **cap 3 passage** (`kFreeMaxSavedPassages`). Vượt cap → `read_library_paywall_hit` → `PaywallScreen.show(trigger: 'read_library')` (giữ 3 gần nhất, không tự xoá dữ liệu user).
   - Premium: unlimited. Fire `read_library_save`.
3. **Open/re-read**: tap item → `read_library_open` → nạp lại passage + progress + learned-markers (từ đã học hiện dấu ✓ in-context).
4. **Mark learned in-context**: khi save 1 từ ra deck từ reading (tap-save/bulk-save), surface đó ghi vào learned-markers của passage → lần mở sau hiện đã học. Reuse `findExistingCardSurfaces` để đồng bộ trạng thái.

---

## 7. Technical Architecture

### 7.1 Reuse vs New

| Layer | REUSE (có sẵn) | NEW (phải build) |
|---|---|---|
| Reading aid | `ReadingAidService.furigana/pinyin` | Full-passage ruby render widget (JA ruby-trên-kanji; ZH pinyin caption/dòng) + 3-state toggle |
| Translate | `TranslationService.translate()` (`/v1/translate`) | Sentence segmentation + bilingual sentence-aligned render; đường gọi **không** đụng quota |
| TTS | `TtsService.speakAndWait/enableBackgroundAudio/endAudioSession`, `getVoices` | Per-passage playback controller (sequential, karaoke sentence highlight, speed/voice UI) |
| Tokenizer | `contentTokenizerFor`, `chunkForTokenizer`, `isContentToken` | (dùng lại; segmentation câu tách riêng khỏi token chunking) |
| Data | `content_history` + DAO (`insertContentRead/getContentHistory/deleteContentRead/clearContentHistory`), `findExistingCardSurfaces` | Schema extension (title, saved, learned_markers, progress, updated_at) + DAO mới + DB v8→v9 migration |
| Premium | `PremiumService.isPremium`, `PaywallScreen.show(trigger:)`, `PaywallQuotaBanner` | 3 trigger mới + free library cap const |
| Lookup | `WordDetailSheet`, `ContentBulkExtractSheet` | (không đổi) |
| Infra | design tokens, `AppStrings` ×18, `AnalyticsService` | new i18n keys + new analytics methods |

### 7.2 Sentence segmentation (JA/ZH)
- Client-side, tách riêng khỏi `chunkForTokenizer` (cái đó cap 20 ký tự cho Viterbi, không phải ranh giới câu ngữ nghĩa).
- Enders: `。！？!?…` + newline; giữ ender ở cuối câu. Xử lý dấu đóng ngoặc/quote `」』）"` bám theo ender. Câu quá dài không có ender → fallback tách theo `、,` hoặc hard-cap để TTS/translate không nghẽn.
- Cùng một segmentation dùng cho **cả** translation (mapping câu↔dịch) và **listen** (đơn vị karaoke) → highlight và bản dịch align nhất quán.

### 7.3 Ruby rendering
- **JA**: reuse regex `([㐀-鿿々〆ヶ]+)\(([぀-ヿー]+)\)` của `_FuriganaView`; render `Wrap` các cụm ruby (reading nhỏ trên base), base vẫn tap → `WordDetailSheet`. "Hide" = ẩn dòng reading, giữ base + spacer để layout không giật.
- **ZH**: `/v1/pinyin` trả pinyin cả đoạn space-separated, **không align per-char** → v1 render pinyin dạng **caption phía trên mỗi câu/dòng** (như hiện tại), không cố map pinyin lên từng hanzi (tránh sai lệch). Ghi rõ đây là hạn chế đã biết; true per-char ZH ruby là follow-up nếu API bổ sung alignment.

### 7.4 TTS karaoke controller
- `ReadPlaybackController` (ChangeNotifier/StateNotifier): giữ list câu, `currentIndex`, `isPlaying`, `rate`, `voiceId`.
- Loop: `for each sentence → speakAndWait(sentence, lang)`; completion → `currentIndex++` → notify (UI scroll+highlight). `pause` = `TtsService.stop()` + giữ index; `resume` = phát lại từ index. Watchdog timeout của `speakAndWait` đã chống kẹt.
- `enableBackgroundAudio()` khi start; `endAudioSession()` khi dừng/dispose. NEVER log nội dung câu (chỉ lang + len), theo rule.

### 7.5 `content_history` schema extension (DB v8 → v9)
```sql
ALTER TABLE content_history ADD COLUMN title TEXT;                 -- null → auto từ source_text
ALTER TABLE content_history ADD COLUMN saved INTEGER NOT NULL DEFAULT 0;  -- 0 recent / 1 saved-to-library
ALTER TABLE content_history ADD COLUMN learned_markers TEXT;       -- JSON array surfaces đã lưu deck
ALTER TABLE content_history ADD COLUMN progress INTEGER NOT NULL DEFAULT 0; -- % hoặc câu đã đọc
ALTER TABLE content_history ADD COLUMN updated_at TEXT;            -- cho sort library
```
- Migration nằm trong `_onUpgrade` block `if (oldVersion < 9)`; bump `version: 9` + doc-comment header (v9: read library).
- DAO mới: `saveToLibrary(id, {title})`, `getLibrary({onlySaved})`, `updateLearnedMarkers(id, surfaces)`, `updateProgress(id, value)`, `countSavedPassages()`.
- Recent (saved=0) vẫn dùng cap dọn dẹp cũ; saved=1 mới đếm vào `kFreeMaxSavedPassages`.

### 7.6 Nơi đặt premium gate
- Gate **chỉ** ở 3 điểm hành động: nút Dịch-cả-đoạn, nút Nghe-cả-đoạn, hành động Save-vượt-cap. Pattern: `if (!PremiumService.instance.isPremium) { logXxxPaywallHit(); PaywallScreen.show(trigger: 'read_xxx'); return; }` (debug bypass tuỳ chọn như `.show()` cũ).
- **Không** gate entry, tap-lookup, bulk-save, ruby, hay 3 passage đầu của library.

### 7.7 Gỡ dead gate
- Xoá `ContentScreen.show()` (paywall trigger `'content'`) — không caller. Giữ `const ContentScreen()` cho bottom-nav. Nếu `logContentPaywallHit`/`logContentOpen(fromScreen:)` chỉ còn dùng ở đây → dọn hoặc chuyển sang event mới; đừng để orphan. code-reviewer verify không còn ref tới `.show()`.

---

## 8. Acceptance Criteria

**Ruby (FREE)**
- [ ] JA: bật ruby → furigana hiện trên mọi cụm kanji có reading; tap base mở `WordDetailSheet`.
- [ ] ZH: bật ruby → pinyin caption trên mỗi câu/dòng; API fail → fallback plain, không crash.
- [ ] Hide-to-self-test: toggle hide ẩn reading, giữ layout; show lại **không** gọi API lần nữa trong cùng session.
- [ ] Không có paywall nào chạm ruby.

**Translate-all (PREMIUM)**
- [ ] Non-premium tap → paywall `trigger='read_translate'`, `read_translate_paywall_hit` fire, passage không mất.
- [ ] Premium tap → mỗi câu nguồn có bản dịch bên dưới, đúng thứ tự; câu nguồn vẫn tap-lookup.
- [ ] Lỗi 1 câu → chỉ câu đó hiện retry; **không** trừ vào `kFreeTranslationsPerDay`.

**Listen-all (PREMIUM)**
- [ ] Non-premium tap → paywall `trigger='read_listen'`, `read_listen_paywall_hit` fire.
- [ ] Premium: câu đang phát được highlight; pause/resume đúng câu; hết đoạn fire `read_listen_complete`.
- [ ] Lang pack thiếu → báo nhẹ, không crash, không kẹt im lặng vô hạn.
- [ ] Rời màn/dispose → `endAudioSession` gọi; word-tap TTS sau đó không bị duck.

**Library (PREMIUM cap)**
- [ ] Free lưu passage thứ 4 → paywall `trigger='read_library'`, `read_library_paywall_hit` fire, 3 passage cũ còn nguyên.
- [ ] Premium lưu không giới hạn; open passage nạp lại progress + learned-markers.
- [ ] Save từ ra deck từ reading → surface ghi learned-marker; mở lại passage hiện ✓ in-context.
- [ ] DB migrate v8→v9 không mất `content_history` cũ.

**Gate cleanup**
- [ ] `ContentScreen.show()` bị xoá; không còn caller/ref; entry tab Read vẫn free.

---

## 9. Analytics (snake_case — KHÔNG log text user, chỉ lang/len/flag)

| Event | Khi nào | Params |
|---|---|---|
| `read_ruby_toggle` | bật/tắt ruby | `lang`, `state` (show\|hide) |
| `read_translate_all_tap` | premium bấm dịch cả đoạn | `lang`, `sentence_count` |
| `read_translate_paywall_hit` | non-premium bấm dịch cả đoạn | `lang` |
| `read_listen_start` | premium bắt đầu nghe | `lang`, `sentence_count`, `rate` |
| `read_listen_complete` | nghe hết passage | `lang` |
| `read_listen_stop` | user dừng giữa chừng | `lang`, `at_index` |
| `read_listen_paywall_hit` | non-premium bấm nghe | `lang` |
| `read_library_save` | premium lưu passage | `lang` |
| `read_library_open` | mở passage từ library | `lang`, `has_progress` |
| `read_library_paywall_hit` | free vượt cap save | `lang`, `cap` |

- Mỗi feature giữ đủ bộ view/action/exit theo CLAUDE.md analytics rule (ruby toggle = action; paywall_hit = exit path; open/start = view/action).

---

## 10. i18n Keys (mới, ×18 locales — `strings_*.dart`, qua `AppStrings`)

| Key | EN gợi ý |
|---|---|
| `read_ruby_show` | Show readings |
| `read_ruby_hide` | Hide (self-test) |
| `read_translate_all_cta` | Translate passage |
| `read_translate_all_loading` | Translating… |
| `read_translate_all_error` | Couldn't translate this sentence |
| `read_listen_cta` | Listen |
| `read_listen_speed` | Speed |
| `read_listen_voice` | Voice |
| `read_listen_unavailable` | Voice not installed for this language |
| `read_library_title` | Reading library |
| `read_library_save_cta` | Save to library |
| `read_library_saved_toast` | Saved to your library |
| `read_library_rename` | Rename |
| `read_library_cap_reached` | Free plan keeps your last {n} passages |
| `read_learned_badge` | Learned |
| `read_paywall_translate_sub` | Translate any passage, sentence by sentence |
| `read_paywall_listen_sub` | Listen to the whole passage with highlight |
| `read_paywall_library_sub` | Save unlimited passages + track progress |

- `check_i18n.sh` phải pass (key parity 18 locale) trước commit — ship thiếu 1 locale = crash locale đó.

---

## 11. Out of Scope (Tier 2 — tương lai, KHÔNG làm ở đây)
- Grammar analysis / grammar tips per sentence.
- **Curated news feed** (đây mới là Todaii-clone; wedge của ta là "any pasted text").
- Offline reading (cache aid/translation/TTS để dùng không mạng).
- Auto-deck-by-topic + example-sentence generation.
- ZH per-character-aligned pinyin ruby (chờ API hỗ trợ alignment).

---

## 12. Blockers / Dependencies
- ✅ eUp `/v1/translate`, `/v1/furigana`, `/v1/pinyin` đã live (dùng ở prod). TTS on-device đã dùng cho Audio Review.
- ⚠️ **Xác nhận chất lượng dịch câu-lẻ** cho passage: câu ngắn/thiếu ngữ cảnh có thể dịch kém hơn cả đoạn → quyết định whole-passage vs per-sentence (Open Q).
- ⚠️ **TTS voice/speed per lang**: `getVoices` số lượng/chất lượng khác nhau theo device & OS; iOS silent-switch; JA/ZH pack có thể chưa cài. Cần graceful UX khi thiếu.
- ⚠️ API hiện `http://` plaintext (đã ghi nhận ở TranslationService) — token+text đi trần; revisit trước wider launch.

---

## 13. Open Questions
- [ ] **Free library cap = 3?** hay 5? (đề xuất 3 — đủ để thấy giá trị, đủ chật để convert). Owner: PM + retention-skill-app.
- [ ] Full-passage translation gọi **/v1/translate per-sentence** (align dễ, nhiều request) hay **whole-passage** rồi tách theo enders map lại (1 request, rẻ hơn, rủi ro lệch số câu)? Owner: flutter-expert spike Week 1.
- [ ] Tên trigger premium chốt: `read_translate` / `read_listen` / `read_library` — hay gộp 1 `read_pro`? (đề xuất 3 tách để đo funnel từng feature). Owner: PM.
- [ ] Learned-marker: đánh dấu khi **save ra deck** hay khi **card đạt mastery** trong SRS? (v1 đề xuất: khi save ra deck — đơn giản, đã có `findExistingCardSurfaces`).

---

## 14. Build Sequence
1. **Data/schema**: DB v8→v9 migration + DAO mới (`saveToLibrary`, `getLibrary`, `updateLearnedMarkers`, `updateProgress`, `countSavedPassages`); const `kFreeMaxSavedPassages`.
2. **Ruby (FREE)**: 3-state toggle + full-passage ruby render (JA ruby / ZH caption), session cache, hide-to-self-test.
3. **Translate-all (PREMIUM)**: sentence segmentation util → bilingual render → gate + `read_translate` trigger; đảm bảo không đụng quota.
4. **Listen-all (PREMIUM)**: `ReadPlaybackController` + karaoke highlight + speed/voice UI → gate + `read_listen` trigger.
5. **Library (PREMIUM cap)**: library UI trên `content_history` mở rộng, save/open/rename/progress/learned-markers → cap + `read_library` trigger.
6. **Gates cleanup**: xoá dead `ContentScreen.show()`; verify entry vẫn free.
7. **i18n**: thêm keys ×18, `check_i18n.sh` pass.
8. **Analytics**: thêm `logXxx()` cho 10 event trong `AnalyticsService`.
9. **Test sim** (JA + ZH, free + premium, migrate từ v8), sau đó code-reviewer (hard gate) → Evidence Collector → build.

---

## 15. Appendix — Anchor code
- Reading UI + dead gate: `lib/features/content/content_screen.dart` (`ContentScreen.show()`, `_FuriganaView`, `_AidToggle`).
- Providers: `lib/data/providers/content_providers.dart` (`contentAidProvider`, `contentAidEnabledProvider`, `ContentHistoryController`, `chunkForTokenizer`, `isContentToken`).
- Services: `reading_aid_service.dart`, `translation_service.dart`, `tts_service.dart`, `premium_service.dart`.
- Data: `lib/data/database/app_database.dart` (`_createContentHistoryTable`, `_onUpgrade`, `findExistingCardSurfaces`).
- Paywall: `lib/features/paywall/paywall_screen.dart` (`PaywallScreen.show(trigger:)`, `PaywallQuotaBanner`).
