# Panji — Product Roadmap

**Cập nhật:** 2026-08-19 — **Chu kỳ 2.10.4 (TestFlight, CHƯA public): builds +38→+43.** Trọng tâm **JA↔ZH**: cặp Nhật↔Trung 2 chiều + **Phồn/Giản là chiều hạng nhất** (`ZhScript` → dịch/giọng/tokenizer/picker) + **nghĩa từ vựng RA TIẾNG TRUNG** (Mazii `jacn`/`jatw`, verify curl — không cần OpenCC). Kèm: **Review Stats page + mastery curve 30 ngày**, **Listening MCQ** (deck practice), **ZH hanzi breakdown**, **tap card → word detail**, dọn **468 dòng i18n chết**, ẩn Hán-Việt khi nghĩa≠vi. **v1.8 Dictionary Depth = DONE** (stroke-order tách [v1.8b], collocations DROPPED). **TestFlight hiện tại: 2.10.4+43.** **App Store:** **2.9.1** đã submit (chờ duyệt).
>
> ⚠️ **Versioning (ĐỔI 2026-08-18): release-gated** — marketing version (`x.y.z`) = **1 lần phát hành công khai**, chỉ bump **sau khi** version hiện tại lên App Store xong. Trong lúc pre-release (còn TestFlight) → **giữ nguyên `x.y.z`, chỉ tăng build `+N`** (dồn mọi feature vào cùng version). Đang giữ **2.10.4**, kế = 2.10.4+44. Rule ở `CLAUDE.md` §Versioning. *(Thay quy tắc "patch bump mỗi feature" cũ — làm marketing version phồng vô nghĩa khi chưa public lần nào.)* **Axis:** nhãn `v2.x`/`v3.x` trong roadmap ≠ build number thật.
>
> *Nền JP/TW (Phase 6, chưa confirm chính thức): fold JTBD thiếu từ `RESEARCH_User_Personas_JP_TW.md` — F1 Trợ lý Giấy tờ → F4 Offline + F3 Ôn nhẹ → F6 Non-VN bridge → 🔒 F2/F5 gated sau Blocker F. Counter **Chất lượng học** + tag `intent=utility`.* **Firestore rules deployed** + DB tạo lần đầu (Blocker A gần xong: còn BigQuery link + APNs key).

---

## NSMs & Counter Metric

| Metric | Loại | Định nghĩa |
|---|---|---|
| Số lần dịch | NSM | Tổng số lần user dịch trong app (translate_request fired) |
| Số từ học được | NSM | Tổng số card đã save vào deck + đã ôn qua SRS ≥1 lần |
| Sessions/week | Counter | Số session ≥1 translate hoặc ≥1 review / tuần / user |
| **Chất lượng học** (v-Phase 6) | **Counter** | **Tỷ lệ dịch→học (số từ mới lưu / số lần dịch, rolling 7d) + review accuracy 7d. Chống "dịch nhiều nhưng không học".** |

> **Rule tag intent (bắt buộc khi ship Phase 6):** event dịch từ **F1 Trợ lý Giấy tờ** và **F4 Offline** gắn `intent=utility` → **loại khỏi mẫu số "số lần dịch học tập"** khi tính counter Chất-lượng-học. Không tag → 2 feature này thổi phồng NSM "số lần dịch" mà không lift "số từ học" (gameable). Xem `docs/RESEARCH_User_Personas_JP_TW.md` Phụ lục B (J4/J10).

**Flywheel:** Translate → Save → Review → Recall trigger → Translate more

---

## ⭐ ƯU TIÊN #1 (🚧 code-side DONE) — Rebrand **Panji → Panji** *(display-only, Scope 1)*

**Ưu tiên cao nhất** (founder chốt 2026-08-17). Checklist đầy đủ: [../release/REBRAND_Panji.md](../release/REBRAND_Panji.md).

> **🚧 Trạng thái 2026-08-20 (branch `chore/rebrand-panji`, commit `27ed670`):** ✅ **Code + metadata xong** — i18n 127 dòng ×18 locale, display name iOS/Android, splash/settings/app-title/license/share-message, pubspec desc, fastlane metadata (name/description/android/review notes). Định danh GIỮ NGUYÊN (com.eup.bamii · bamii-d8ed4 · bamii.db · BAMII_* · X-Bamii headers · class BamiiApp). analyze sạch · i18n 1059 parity. ⏳ **Còn (design/manual):** icon mới (bánh mì + 記), render lại screenshots, đổi App Name trên ASC/Play Console, docs prose (§4). **Store go-live = Option B (chốt 2026-08-20):** 2.10.4 (Panji) ship như hiện tại; rebrand Panji (name+screenshots+icon) go-live ở **version App Store kế** khi design xong — build 45 (Panji) đã ở TF để test. Plan chi tiết: REBRAND §8.

- **Brand story CHỐT:** Panji = パン (bánh mì) + 記 (ghi nhớ) = **"bánh mì ghi nhớ"** — ẩn dụ Doraemon **アンキパン** (Đài 記憶麵包 / VN "bánh mì trí nhớ"), khớp lõi SRS. Giữ motif bánh mì (icon chỉ đổi 文A→記).
- **Scope 1 (đổi hiển thị, GIỮ định danh):** đổi tên hiển thị iOS/Android + i18n **~126 dòng ×18 locale** + splash/settings + fastlane metadata + render lại screenshots + docs prose. **GIỮ NGUYÊN** `com.eup.bamii` · Firebase `bamii-d8ed4` · package `bamii` · `bamii.db` → 0 mất user/analytics/data.
- **Block trước khi chạy:** (1) icon/splash mới (design: bánh mì + 記); (2) điều phối session dev (đụng i18n/splash — conflict).
- **Không bump marketing version** (chỉ đổi hiển thị) — tăng build number khi ship.

---

## ⭐ ĐANG LÀM — v2.5e Kanji-Delta cho người Đài *(vocab-list highlight, non-gated)*

**Founder chốt 2026-08-20.** Highlight trong **vocab list** (word list + deck) từ mà người đọc Hán tự (Đài/Trung) học tiếng Nhật **thực sự cần học** — thay vì hiện đều nhau. Nền: [PRD_Kanji_Delta.md](../prd/PRD_Kanji_Delta.md) (persona P4, enum `DeltaClass` 5 nhóm) — trước ở Tier B 🔒 Blocker F, nay tách **MVP vocab-list KHÔNG gated** (rào kỹ thuật ja↔zh + Phồn/Giản đã thông).

- **Insight:** người đọc Phồn/Giản nhận ra ~80% kanji → chỉ cần nhấn nhóm "delta": **falseFriend** (⚠ 同形異義 — 手紙/勉強/汽車) + **kanaOnly** (từ thuần kana, không kanji). *(variantForm 新字体≠Phồn để Tier 2 — cần data + phân biệt Phồn/Giản.)*
- **MVP scope:** `KanjiDeltaService.classify(surface)` → badge trong `word_row` + `deck_detail`. Data: kanaOnly = thuật toán (không kanji); falseFriend = list curated bundle `assets/data/ja_zh_false_friends.txt` (0 copyright). Gate: `studyForeign==ja && localeUI==zh` (người đọc tiếng Trung học Nhật — cả TW+CN; falseFriend/kanaOnly đúng cho cả hai). RemoteConfig `kanji_delta_enabled` kill-switch.
- **Đo:** engagement segment Đài/Trung (P4) — bàn đạp cho Tier B (Delta Deck + 5 nhóm + Word Detail).

---

## Đã ship

| Version | Tên | Nội dung chính |
|---|---|---|
| v1.0.0 | Panji launch | Onboarding 3-step, 18-locale i18n, rebrand |
| v1.1.0 | SRS Review v2 | FSRS-4.5 + Anki lifecycle (new/learning/review/relearning) |
| v1.2.0 | OCR + TTS + Paywall | Camera OCR, pronunciation TTS, Premium paywall, quota gate |
| v1.3.0 | Tiered Review + History | 3-tier (Flashcard/MCQ/Typed), session history, resume |
| v2.0–2.1 | Content Mode + AR Camera | Reading mode + AI bulk extract; AR live camera Tier A (shipped 2.1.0+13) |
| v2.2.x | English target + Submission prep | JP→EN & ZH→EN pairs (Mazii jaen / Hanzii en); ASO listing; PrivacyInfo/ITMS fixes; HTTPS eUp |
| v2.3.0 | **Dark Mode** | AppColors facade + `primaryText`; ThemeMode toggle; paywall/splash/native dark (shipped 2.3.0+17) |
| v2.4.0 | **Feedback & Ratings Loop** | Sentiment gate → in_app_review / feedback capture → Firestore; Settings entry (shipped 2.4.0+18) |
| v2.4.1 | Micro-Survey flow | `SurveyService` gate (14d/cap3/1-session) + `SurveySheet` 2 câu → `feedback` (source=survey); readable doc-id (shipped 2.4.1+19) |
| v2.4.2 | Activation nudge + fixes | Save-nudge sau 3 lần dịch chưa lưu; **survey trigger → translate-count ≥5**; fix word-analysis OOM (NLTokenizer iOS); source TTS (shipped 2.4.2+20) |
| v2.4.3 | Survey reword + polish | 2 câu hỏi survey mới ×18 locale; saved-word filled icon; **readable user doc** (profile fields non-PII); keyboard fix (shipped 2.4.3+21) |
| 2.5.0+28 | **Audio Review Mode** (Tầng A) | TTS auto-play due cards rảnh tay, PASSIVE (0 SRS mutation), bg-audio; = "v2.4 Audio Review" |
| 2.6.0+29 | **Goals, Badges & Retention Noti** | Daily goal + 8 badge count-based (DB v8) + noti local D1/D7; = "v2.3 Goals" |
| 2.7.0+30 | **Speaking Practice (Tier 4)** + fixes | Tier nói STT-match sau tier3 (free, cap 10), deferred-commit 1 lần/thẻ; + 5 crash/device fix |
| 2.8.0+31 | **Reading toggle + Dark + Deck cram** | Show-reading toggle (furigana/pinyin) cho review; dark palette chữ-trắng; Deck Practice cram (passive) |
| 2.9.0+32 | **In-App Chat + Deck 3-mode** | Chat user↔founder (Firestore + web admin) + auto greeting; deck practice 3 mode (flashcard/nói/điền) |
| 2.9.1+33 | **Review banner rework** | Micro-session banner dismiss 12h + auto-hide; auto proactive greeting; fixes |
| 2.10.0+34 | **Read Pro** (premium reading aids) | Full-passage ruby 3-state (FREE) + dịch/nghe cả đoạn + thư viện đọc (Premium) |
| 2.10.1+35 | **Review fixes + Contextual Learning P0/P1/P2** | Fix card tràn màn + MCQ lẫn ngôn ngữ; capture ví dụ bền (OOM/dedup) + mở sang Content Mode + AR (patch bump kiểu HeyWrite) |
| 2.10.2+36 | **Fix onboarding đơ (Allow-Paste iOS)** | Bỏ đọc clipboard lúc mở app (iOS pop 'Allow Paste' → treo first-run); analytics bool→num; onboarding hardening |
| 2.10.3+37 | **v2.5b Polysemy** (từ đa nghĩa) | Word Detail surfacing (badge ✦N + active sense + N nghĩa khác) + sense picker lúc lưu; DB v9→v10 sense_note, dedup theo (surface,sense) |
| 2.10.4+38→43 | **Chu kỳ 2.10.4** (release-gated, dồn nhiều feature) | +38 v2.5b Lớp 3 (badge ✦N vocab-list + deck full card, DB v10→v11 dict cache) · tap→word-detail · **Review Stats + mastery curve** · dọn i18n chết · **JA↔ZH + Phồn/Giản** (ZhScript) · **Listening MCQ** · **ZH hanzi breakdown** · +40/41/42 **JA→ZH nghĩa ra tiếng Trung** (Mazii jacn/jatw) · +43 ẩn Hán-Việt khi nghĩa≠vi |

> **TestFlight ≠ App Store.** Tất cả bản trên đã lên **TestFlight**. App Store: version **2.9.1** đã submit (chờ duyệt); "1.0" reject EULA đã fix — khi 2.9.1 duyệt xong, toàn bộ feature Phase 1–5 (code-done) mới thực sự ra công chúng.

---

## Phase 1 — Acquisition & Habit Seed (v1.4–1.6)

**Trạng thái: ✅ Code xong — chưa release**

### v1.4 — Contextual Dịch

**NSM: Số lần dịch ↑↑**

| Feature | File | Ghi chú |
|---|---|---|
| Clipboard detection | `lib/core/services/clipboard_detector.dart` | Detect JA/ZH khi app lên foreground, show banner |
| Clipboard banner | `translate_screen.dart` — `_ClipboardBanner` | `bottomSheet`, "Translate/Dismiss" |
| App shortcuts (scaffold) | `quick_actions: ^1.0.8` added | Cần wire init trong `main.dart` |
| `RootTabNotifier` tách riêng | `lib/core/widgets/root_tab_notifier.dart` | Dùng được từ bất kỳ screen nào |

**Analytics:** `clipboard_detected`, `clipboard_translate_tap`, `clipboard_dismiss`

**Không implement (cần Xcode native target):** Share Extension, WidgetKit

---

### v1.4b — Voice Input — ✅ done (code-side)

**NSM: Số lần dịch ↑↑**

*Adopt từ Translii — xóa friction input lớn nhất cho mobile users. `speech_to_text` on-device, không backend. Mic button trên `_SourceTextField` → live partial transcript vào field → final result auto-dịch (bump nonce). `VoiceInputService` map source lang → STT locale (ja-JP/zh-CN/vi-VN). Permission fallback graceful (snackbar). NSSpeechRecognitionUsageDescription thêm vào Info.plist. Analytics: `voice_input_tap/success/cancel`. Verified: build+analyze clean; STT thật cần device.*

| Feature | Ghi chú |
|---|---|
| Mic button trên TranslateScreen | Tap → STT recording → fill vào text field → auto-dịch |
| `speech_to_text` Flutter package | iOS SFSpeechRecognizer / Android SpeechRecognizer — không cần backend |
| Language auto-detect | Default theo source lang đang chọn (JA/ZH) |
| Permission flow | Micro permission prompt lần đầu + fallback graceful khi từ chối |

**Use case:** dịch khi nghe hội thoại, xem video, hoặc tay đang bận.

**Analytics:** `voice_input_tap`, `voice_input_success`, `voice_input_cancel`

---

### v1.5 — Save Conversion

**NSM: Số từ học được ↑↑**

| Feature | File | Ghi chú |
|---|---|---|
| Post-save "Review now" | `translate_screen.dart` — `_ResultCard` | SnackBar sau `SaveToDeckSheet.show()` returns non-null |
| Onboarding first-value step | `first_value_screen.dart` | Step 3: translate→save→remember icon flow |
| Onboarding extended 2→3 steps | `onboarding_screen.dart` | Step 3 = `FirstValueScreen` |

**Analytics:** `first_value_screen_view`, `first_value_cta_tap`, `save_review_now_tap`

---

### v1.6 — Session Habit

**Counter metric: Sessions/week ↑↑**

| Feature | File | Ghi chú |
|---|---|---|
| Micro-session banner | `home_shell.dart` — `_MicroSessionBanner` | Indigo pill khi `dueBadgeProvider > 0`, tap → Review tab |
| iOS app icon badge | `local_notification_service.dart` — `setBadgeCount()` | Silent notification với `badgeNumber` |
| Badge auto-update | `home_shell.dart` — `listenManual(dueBadgeProvider)` | Cập nhật badge mỗi khi due count thay đổi |

**Analytics:** `micro_session_banner_tap`

---

## Phase 2 — Engagement Depth (v1.7–1.9)

### v1.7 — Translate History & Auto-Save ✅ 100% (done 2026-08-07)

**NSM: Số từ học + Số lần dịch (loop)**

- ✅ History feed chronological (`_HistorySection` — translate_screen)
- ✅ Search theo từ (`translationSearchQueryProvider` + search field)
- ✅ Quick save 1 entry (`_handleHistorySave` + `logHistoryQuickSaveTap`)
- ✅ Auto-suggest "dịch N lần → học?" — wired (`_RepeatSuggestionBanner`)
- ✅ **Batch save (multi-select)** từ history → `BatchSaveToDeckSheet` (loop `saveCardToDeck`, tạo deck 1 lần, skip dup, khóa 1 cặp ngôn ngữ/lần)
- ✅ **Filter theo cặp ngôn ngữ + khoảng ngày** (chips Tất cả/Hôm nay/7d/30d + pair chips; DB `getFilteredTranslations` + `historyDateRangeProvider`/`historyPairFilterProvider`)
- Analytics: `history_filter_applied`, `history_batch_select_start`, `history_batch_save`. code-reviewer hard-gate: 2 fix (selection reset khi đổi date/search; `historyPairsProvider` decouple khỏi history để chip không blank mỗi keystroke).

---

### v1.8 — Dictionary Depth ✅ DONE (scope đóng 2026-08-18: stroke-order tách version riêng · collocations DROPPED)

**NSM: Số từ học được ↑**

- ✅ JLPT/HSK level badge per word (`level_badge.dart` — word_row + word_detail_sheet)
- ✅ Example sentences (word_detail_sheet render `result.examples` Mazii/Hanzii + `_UserExamplesSection`)
- ✅ **Kanji breakdown** (`MaziiKanjiData`: nghĩa + mnemonic tiếng Việt + âm on/kun `arrDetail` + ví dụ, render `_JpKanjiSection`)
- ✅ **Word frequency rank** (badge "Rất phổ biến/Phổ biến/Ít gặp" cạnh JLPT/HSK) — `FrequencyService` load asset `assets/data/freq_{ja,zh}.txt` (top 20k, derived hermitdave/FrequencyWords MIT), `wordFrequencyProvider` + `FrequencyBadge`; analytics `word_frequency_shown`; attribution vào LicenseRegistry
- ✅ **ZH hanzi character breakdown** — `_ZhCharSection` + `zhCharBreakdownProvider` (per-char Hanzii lookup: chữ + pinyin + nghĩa), parity với JP `_JpKanjiSection` — 2026-08-18
- ✅ **Đã dọn ~468 dòng i18n chết** kế thừa HeyWrite (26 key × 18 locale: `stroke_*`/`pdf_export_*`/`replay_*`, 0 caller) — 2026-08-18
- ➡️ **Stroke-order animation → tách thành version riêng [v1.8b — Stroke Order](#v18b--stroke-order-animation-viết-tay-kanjihán-tự)** (feature lớn: data + renderer, xem block bên dưới) — anh chốt 2026-08-18
- ❌ **"Từ liên quan" / collocations — DROPPED** (anh chốt 2026-08-18): data không sẵn từ API, không đủ giá trị/effort → không làm.
- ➕ Đa nghĩa/sense-in-context → **tách thành version riêng v2.5b** (ngay sau v2.5 Contextual Learning). Xem block v2.5b + [PRD_Polysemy_Sense_Context.md](../prd/PRD_Polysemy_Sense_Context.md).

---

### v1.8b — Stroke Order Animation (viết tay Kanji/Hán tự)

**Trạng thái: 📋 Planned — feature lớn, standalone (anh chốt tách riêng 2026-08-18)**
**NSM: Số từ học được ↑ (chiều sâu ghi nhớ mặt chữ) + Sessions/week ↑ (luyện viết lặp)**

**Vấn đề/JTBD:** học viên JA/ZH cần biết **thứ tự nét** để viết tay đúng — dict hiện chỉ hiện chữ tĩnh. Đây là chiều sâu "Dictionary Depth" còn thiếu (HeyWrite từng có → còn i18n chết đã dọn).

**Data (open-source — KHÔNG phải rào, chỉ cần bundle):**
| Dataset | Phủ | License | Cần lưu ý |
|---|---|---|---|
| **KanjiVG** | Kanji JA (~11k) | CC BY-SA 3.0 | SVG path từng nét + thứ tự; ⚠️ **share-alike** — xác nhận tương thích app thương mại (attribution + không hạn chế lại data) |
| **Make Me a Hanzi / Hanzi Writer** | Hanzi giản+phồn | Arphic Public License + LGPL | `graphics.txt` (median + outline path mỗi nét) |

**Scope (Tầng A):**
- Nút "Viết" trong Word Detail, gắn per-char vào `_JpKanjiSection` (JA) + `_ZhCharSection` (ZH — đã có sẵn ✓).
- Renderer `CustomPainter` animate từng nét bằng `PathMetrics.extractPath` (vẽ dần) + tốc độ chỉnh + nút replay.
- Bundle **subset theo JLPT/HSK** để nhẹ (full ~vài MB); hoặc full nếu chấp nhận size.
- Phồn/giản: dùng `zhScriptProvider` (đã có) chọn variant hanzi phù hợp.

**Kỹ thuật (reuse vs new):**
- REUSE: `_ZhCharSection`/`_JpKanjiSection` (per-char đã có), `zhScriptProvider`, `LicenseRegistry` pattern (như freq data), `AppColors`/token.
- NEW: asset stroke data + parser + `StrokeOrderPainter` (animate) + `StrokeOrderSheet`/inline widget + i18n (re-add nhóm `stroke_*` đã dọn) + analytics `stroke_order_view/replay`.
- ⚠️ **Không có package Flutter chín** (Hanzi Writer là JS — tránh WebView) → renderer tự viết là phần khó nhất.

**Out of scope (Tầng B/sau):** chấm nét user tự viết (trace input), PDF luyện viết (genkouyoushi — HeyWrite cũ, đã dọn i18n), replay history.

**Ship criteria:** (1) animate đúng thứ tự nét cho kanji + hanzi (giản+phồn); (2) tốc độ + replay hoạt động; (3) size tăng ≤ ngưỡng chấp nhận; (4) attribution + license verify trong LicenseRegistry.

**Dependency:** không (data open). **Effort: LỚN (~1 version).** **Agent lead:** PM (license check) → Code Architect (renderer) → flutter-expert → code-reviewer → Evidence Collector.

**PRD:** cần viết `docs/prd/PRD_Stroke_Order.md` trước khi code (chọn dataset + license + renderer plan).

---

### v1.9 — Review Enrichment 🟢 ~95% (audit lại 2026-08-18: accuracy% + stats page + mastery curve ĐÃ SHIP)

**Counter metric: Sessions/week ↑↑ + NSM words ↑**

- ✅ **Review calendar heatmap 30 ngày** (`_CalendarHeatmap` — review_lobby_empty; `review_study_history` model/provider) — commit `2ab32d2`
- ✅ **Hardest words section** (`_HardestWordsSection` + `getHardestCards` DB) — commit `2ab32d2`
- ✅ Sentence context trong review (một phần qua v2.5 `card_examples` → review_tier_flashcard back face)
- ❌ Listening MCQ tier (nghe TTS → chọn nghĩa) — chưa làm
- ✅ **Accuracy %** (today + week, MCQ + recall) — đã ship từ trước (roadmap cũ ghi ❌ là SAI)
- ✅ **Review Stats page riêng** (`ReviewStatsScreen`, entry Profile) + **Mastery curve 30 ngày** (`MasteryCurve` CustomPainter, accuracy/ngày từ `daily_stats`) — 2026-08-18
- ✅ **Listening MCQ** (nghe TTS → chọn nghĩa) — `_CramListening` mode trong Deck Practice (isolated, không đụng SRS engine), tái dùng McqDistractorService + TtsService — 2026-08-18

> ⚠️ Trước đây roadmap ghi "Planned" — SAI. Heatmap + hardest words đã ship từ `2ab32d2`. Xem [FEATURES_INDEX.md](FEATURES_INDEX.md).

---

## Phase 2.5 — Measurement Foundation (⚡ Build next)

> **Thứ tự build: NGAY — trước mọi feature Phase 3.** Không có version này thì không đo được NSM, không chạy được product-review funnel skill, và v2.2 Cross-device Sync không có nền để build. Lưu ý: số version chỉ là nhãn — roadmap này không coupling ordinal với thứ tự build (v2.5 đã xong trước v2.0).

### v2.6 — Firebase & Analytics Foundation *(Infra)*

**NSM: Enablement — điều kiện để ĐO cả 3 NSM, không lift trực tiếp**

**Vấn đề:** Analytics events (`logXxx`) đang fire trong code nhưng chưa đổ về Firebase project thật (`bamii-d8ed4` chưa setup — Blocker A). Không có dashboard → không biết funnel Translate→Save→Review rớt ở đâu → không ra quyết định data-driven được.

**Scope:**

| Hạng mục | Nội dung | Resolve |
|---|---|---|
| Firebase `bamii-d8ed4` thật | `flutterfire configure --project=bamii-d8ed4` → `firebase_options.dart` thật; verify assert `projectId == 'bamii-d8ed4'` trong `main.dart` pass; `GoogleService-Info.plist` (iOS) + `google-services.json` (Android) | **Blocker A** |
| Analytics pipeline validation | Firebase DebugView — verify TỪNG event thật sự land; audit mỗi screen fire đủ impression + action + exit (rule CLAUDE.md) | — |
| Event taxonomy registry | `docs/ANALYTICS_EVENTS.md` — liệt kê tất cả events, map mỗi event → NSM nó phục vụ (dịch / học / session) | — |
| BigQuery export | Link Firebase → BigQuery cho funnel queries + retention cohort | — |
| Crashlytics | Crash-free rate tracking, symbolication iOS/Android | — |
| RemoteConfig | Feature flags cho A/B (paywall variants, onboarding steps) | — |
| Firebase Auth (anonymous) | `user_id` ổn định → user-level funnel + tiền đề uid cho v2.2 sync | — |
| Consent / privacy | iOS ATT prompt, analytics opt-out trong Settings, tuân thủ store policy | — |

**Analytics (chính infra này định nghĩa):** `analytics_consent_granted`, `analytics_consent_denied`, `remote_config_fetched`, `auth_anonymous_created`

**Unblocks:** v2.2 Cross-device Sync (cần Auth uid + Firestore), product-review funnel skill (Phase 2 review), paywall A/B via RemoteConfig, retention cohort analysis.

**Verify:**
1. Build sim → thao tác Translate→Save→Review → DebugView hiển thị đủ chuỗi event
2. `main.dart` boot không fire assert (config đúng `bamii-d8ed4`)
3. BigQuery nhận được ít nhất 1 batch export
4. Crashlytics nhận 1 test crash (`FirebaseCrashlytics.instance.crash()`)

---

### v2.6b — Store Review Pipeline & Ops Re-point *(Infra/Ops)* — ✅ code-side done

**NSM: Enablement — mặt "lắng nghe user" của đo lường (feed skill product-review)**

*Panji clone từ HeyWrite → đã kế thừa nguyên bộ ops script nhưng còn trỏ HeyWrite. Chỉ cần re-point, không viết mới.*

**✅ Đã re-point (verified — pipeline chạy end-to-end, skip gracefully khi thiếu Blocker B/C):**
- `fetch_reviews.py`, `daily_review_report.py` — package→com.eup.bamii, gcloud→bamii-d8ed4, output→/tmp/bamii_*, AI prompt mô tả đúng Panji; ASC/GCS parameterized qua env (`BAMII_ASC_APP_ID`, `BAMII_PLAY_GCS_BUCKET`, `ASC_KEY_ID`...)
- `fetch_country_breakdown.py`, `fetch_firebase_report.py`, `whats_new_push.py` — retitle Panji + parameterize ASC/GA4
- `run_daily_report.sh` — repoint repo Panji + chạy review pipeline
- `heywrite_daily_report.py` — GIỮ làm template (funnel logic HeyWrite lesson/stroke) + cảnh báo NOT-WIRED; cần rewrite `bamii_daily_report.py` với funnel Translate→Save→Review (task riêng)
- `docs/review_reports/` → gitignored

**Còn lại (anh set khi có Blocker B/C):** env vars `BAMII_ASC_APP_ID` (ASC app), `BAMII_PLAY_GCS_BUCKET` (Play export bucket), `GA4_PROPERTY_ID` + Panji service-account trong `scripts/.env`.

**Vấn đề:** `scripts/fetch_reviews.py`, `daily_review_report.py`, `fetch_firebase_report.py`, `fetch_country_breakdown.py`, `platform_split_report.py` vẫn cấu hình theo HeyWrite (ASC app `6762717628`, package `com.eup.heywrite`, GCS bucket HeyWrite, Firebase `heywrite-80925`). Chạy sẽ kéo review/metrics của HeyWrite, không phải Panji.

**Scope (re-point sang Panji):**

| Hạng mục | Đổi gì |
|---|---|
| `fetch_reviews.py` | ASC app id → Panji (Blocker B); package `com.eup.heywrite` → `com.eup.bamii`; GCS bucket Play của Panji (Blocker C) |
| `fetch_firebase_report.py` + country/platform breakdown | Firebase project `heywrite-80925` → `bamii-d8ed4`; service-account credentials Panji |
| Cleanup | Xóa `heywrite_daily_report.py` leftover; đổi output path `/tmp/heywrite_*` → `/tmp/bamii_*` |
| `run_daily_report.sh` + cron | Trỏ repo Panji, lịch 8:03 sáng |

**Unblocks:** skill `product-review` funnel-first có nguồn review + metrics thật; CPO diagnosis; weekly/monthly health eval.

**Phụ thuộc:** Blocker B (ASC app) + C (Play app) cho review fetch; BigQuery/Firebase report cần v2.6 done (đã xong).

**Verify:** `python3 scripts/fetch_reviews.py --days 7` trả về review của `com.eup.bamii` (không phải heywrite); report markdown sinh ra ở `docs/review_reports/`.

---

### v2.4.0 — Feedback & Ratings Loop ✅ SHIPPED (2.4.0+18, 2026-08-05)

**NSM: Enablement — mặt "THU tiếng nói user" (bổ sung cho v2.6b chỉ ĐỌC review store) + ASO rating volume ↑**

*Phát hiện: 4 component feedback kế thừa từ HeyWrite (sentiment gate, micro-survey, report modal, in_app_review) tồn tại nhưng **0 call site** — app chưa từng xin rating cũng chưa thu được feedback. v2.4.0 wire lại thành loop hoạt động.*

- Sau review session (happy moment) → gate (cooldown 30d / cap 3 / 1-session) → 👍 mở dialog rate App Store (`in_app_review`) / 👎 mở ô feedback.
- Settings → "Gửi góp ý" (luôn có).
- `FeedbackService.submit` lưu local (offline-safe) → best-effort Firestore collection `feedback` (create-only rule deployed) để team đọc; `flushUnsynced` retry.
- DB v7 `feedback` table + `FeedbackEntry`. `app_version` bake qua `--dart-define=APP_VERSION`. KHÔNG log text user.
- Analytics đủ impression+action+exit: `feedback_submitted/sheet_shown/sheet_dismissed`, `rating_sentiment_shown/positive/negative/dismissed`.

**✅ Firestore setup done (2026-08-06):** rules `feedback` create-only (size-guarded) deployed; DB `(default)` tạo lần đầu. Kênh đã thông — chỉ chờ device thật gửi (sim không sync). Query hiện tại: **0 doc** (bản mới vừa lên TF, tester chưa dùng).

**✅ v2.4.1 Survey flow (như HeyWrite) — DONE (2026-08-06):** wire micro-survey mồ côi. `SurveyService` gate (mirror RatingService: cooldown 14d + cap 3 + 1/session); `SurveySheet.show` wrap `LessonSurveySheet` (2 câu mở). Trigger ở review-complete **sau** rating gate (rating XOR survey — 1 prompt/session). Submit → `FeedbackService.submit(source='survey')` (DB + Firestore) + toast. Analytics `micro_survey_shown/response/dismissed` (metadata-only, **KHÔNG log text** — code-reviewer Critical fixed). PRD `docs/PRD_Survey.md`.

**✅ v2.4.2 Activation nudge + trigger đổi + fixes — DONE/SHIPPED (2.4.2+20, 2026-08-06):** (a) **Save-nudge** `SaveNudgeSheet` sau ≥3 lần dịch mà chưa lưu từ nào (CTA mở `SaveToDeckSheet`); counter `translate_lifetime_count` (atomic SQL). (b) **Survey trigger thứ 2** ở tab Translate khi translate-count ≥5 (dễ test hơn review-complete); gate qua `RootTabNotifier.currentIndex` (IndexedStack). (c) **Fix word-analysis OOM**: `contentTokenizerFor` (NLTokenizer iOS) thay `tokenizerFor` (kuromoji throw "Out of Memory"). (d) **Source TTS**: nút loa ô nhập source. PRD `docs/PRD_Activation_Nudge.md`.

**✅ v2.4.3 Survey reword + polish — SHIPPED (2.4.3+21, 2026-08-07):** 2 câu hỏi survey mới ×18 locale (Q1 "chưa hài lòng?" · Q2 "gợi ý tính năng mới?"); saved-word **filled icon** (`wordSavedProvider`); **readable user doc** — `upsertUserProfile()` ghi non-PII vào `users/{uid}` (`created_at`/`last_active_at`/`platform`/`locale`/`app_version`; UID giữ làm doc id vì rule `auth.uid==userId`); keyboard fix ô feedback.

**✅ Tách survey khỏi feedback — DONE (2026-08-07):** `submitFeedback` route theo `source` → `'survey'` vào collection **`surveys`** riêng, còn lại `feedback` (cùng contract write-only + readable doc-id + offline queue). `firestore.rules` +`match /surveys` deployed + verified. Xoá dead `saveSurveyResponse`. ⚠️ Hiệu lực in-app từ **build 2.4.4** (2.4.3 và cũ vẫn ghi survey→feedback).

**Out of scope (v2.4.0):** đọc feedback in-app (đọc trên Firestore console), email/ticketing. **PRD:** `docs/PRD_Feedback.md`.

---

## Phase 3 — Platform Expansion (v2.0–2.7)

### v2.0 — Content Mode *(Premium)* ✅ MVP DONE (2026-07-24)

**NSM: Số lần dịch ↑↑ + Số từ học được ↑↑↑**

*AI Bulk Extraction adopt từ Translii — tăng NSM "từ học" mạnh nhất trong Phase 3.*

- ✅ Paste bài báo / đoạn văn dài → Reading mode (tokenize line-by-line, giữ paragraph)
- ✅ Tap từ CJK bất kỳ inline → mở `WordDetailSheet` tra nghĩa (Mazii/Hanzii)
- ✅ **[Translii-inspired]** AI Bulk Extraction: tokenize toàn bài (Kuromoji/Jieba) → dedupe vs deck (`findExistingCardSurfaces`) → checklist "Từ mới trong bài (N)" → tick → Save All vào deck (source→VI)
- ✅ Premium gate ở entry (AppBar Translate → paywall trigger `content`)
- ✅ Analytics: `content_open/read/word_tap/bulk_open/bulk_save/paywall_hit/clear`; i18n 18 keys ×18 locale
- ✅ **Blocker D RESOLVED (eUp API, 2026-07-28):** realtime sentence translation (debounce, "Translating…") + Content Mode reading-aid toggle (furigana JA / pinyin ZH). Còn deferred nhẹ: progress "% từ trong bài đã vào deck" (nice-to-have).

---

### Read Pro — Premium reading aids trên Content Mode ✅ SHIPPED (2.10.0+34, 2026-08-15)

**NSM: Số lần dịch ↑ + Sessions/week ↑↑ (reading library tạo lý do quay lại)** · *PRD `docs/PRD_Read_Pro.md`. Nâng Content Mode thành công cụ đọc phân tầng free/premium (research todaiichinese).*

**🆓 FREE:**
- **Full-passage ruby 3-state** (`contentAidModeProvider`): off → shown (furigana/pinyin phủ cả đoạn) → hidden (ẩn để tự kiểm tra, giữ layout) → off
- Tap-lookup + bulk-save (giữ nguyên)

**🔒 PREMIUM (3 trigger tách — đo funnel riêng):**
- **Dịch cả đoạn** (`read_translate`): `segmentSentences()` + dịch từng câu qua eUp, panel song ngữ, **KHÔNG tốn quota 20/ngày** của Translate tab
- **Nghe cả đoạn** (`read_listen`): `ReadPlaybackController` karaoke highlight tuần tự + chỉnh tốc độ, bg-audio
- **Thư viện đọc** (`read_library`): bookmark passage, free cap 3 (`kFreeMaxSavedPassages`), DB **v8→v9** (`content_history` +saved/title/updated_at, atomic-txn cap)

**✅ Gỡ dead gate `ContentScreen.show()` + event `content_paywall_hit`** (Read tab vốn free-to-enter). Analytics: `read_ruby_toggle`, `read_translate_all_tap/paywall_hit`, `read_listen_start/complete/stop/paywall_hit`, `read_library_save/open/paywall_hit`. i18n +7 key ×18. code-reviewer hard-gate 2 vòng (Phase 2–5: 1 Critical migration + 3 Important; 2 bug fix: card tràn màn + MCQ lẫn ngôn ngữ) → PASS.

> **Chốt gating (founder):** ruby toàn văn + ẩn-tự-kiểm-tra = FREE (nuôi habit đọc); dịch/nghe/thư viện = PREMIUM (monetize). Đây là hiện thực hóa phần "dịch cả câu" từng deferred ở v2.0.

---

### v2.1 — AR Camera Live *(Premium — Big Bet)* ✅ Tier A DONE (shipped 2.1.0+13, 2026-07-30)

**NSM: Số lần dịch ↑↑↑**

*Wedge khác Google Lens: chạm từ trong khung → LƯU thẳng vào SRS deck. PRD: `docs/PRD_AR_Camera_Live.md`.*

**✅ Tier A (MVP — shipped):** `lib/features/ar_camera/ar_camera_screen.dart` — live camera preview (package `camera`) → freeze/capture → OCR frame (MLKit) → token CJK tappable (reuse Content Mode renderer + `contentTokenizerFor`) → chạm từ tra/lưu (`WordDetailSheet` + `SaveToDeckSheet`); nút "Dịch cả khung" gọi eUp (không dịch mọi frame — tiết kiệm token). Entry cạnh nút OCR trong Translate. 9 `ar_*` analytics. code-reviewer hard-gate: 4 fix. Premium gate (debug bypass để test).
- **Tech ĐỔI so với plan gốc:** dùng **MLKit (cross-platform iOS+Android)** thay Vision/CoreML iOS-only → không còn khóa iOS-only.

**⏳ Tier B (stretch — chưa làm):** overlay bản dịch real-time in-frame theo bounding box, throttled OCR 2-4fps, tracking chống rung, cache dịch theo block. Rủi ro cao (perf/jitter/token/nhiệt) → để sau.

---

### v2.2 — Cross-device Sync *(Premium — cần Blocker A)*

**Counter: Retention ↑ (giảm churn khi đổi device)**

- Sync decks/cards/SRS state qua Firestore
- Multi-device: iPhone + iPad
- Conflict resolution: last-write-wins
- **Blocker A cần resolve trước:** Firebase `bamii-d8ed4` thật

---

### v2.3 — Personalization, Goals & Retention Notifications 🟡 code-side DONE (2026-08-12)

**Counter metric: D1/D7 return ↑↑ + Sessions/week ↑↑**

*PRD: `docs/PRD_Goals_Retention.md`. Q6 chốt: badge theo mốc SỐ (không % JLPT/HSK → không cần cột level).*

**✅ Đã làm (code-side):**
- **Daily goal** (card reviewed/ngày, 5/10/15/20) — `goals_providers` (goalTarget/goalProgress/streak), GoalCard ở review lobby, GoalSettingsSheet. `daily_stats` + `user_settings`, không bảng mới cho goal.
- **Badges count-based** (migration **v8** `badges_unlocked`): 8 badge (first_save/first_review/streak_7/vault_100/reviewer_100/marathon_50/streak_30/vault_500), `BadgeService.evaluate()` idempotent, BadgesScreen (Profile). Unlock ở review-complete + badges-open.
- **Streak** reuse `getCurrentStreak()` (đã có, activity-based).
- **Hệ notification D1/D7 local** (`RetentionScheduler` §5.6): rolling-48h replan (bootstrap + foreground), 3 slot/ngày neo theo giờ Primary user chọn (bucket sáng/chiều/tối), miss-recovery cancel-on-open, giáo án D0–D7, back-off tự nhiên. Wire `SmartNotificationEngine` bỏ (dùng compose nội bộ). Init noti ở bootstrap (trước đây KHÔNG chạy), lifecycle observer ở home_shell, deep-link `notification_opened`.
- Analytics: `goal_set/goal_completed/badge_unlocked/badge_screen_view/goal_settings_view/notification_scheduled/notification_opened/notification_suppressed` (đều có call-site, check_analytics pass). i18n +56 key ×18 (960).

**i18n:** 56 key mới đã **localize đủ 18 ngôn ngữ** (không còn fallback EN). Celebration badge unlock: snackbar qua `pendingBadgeCelebrationProvider` (home_shell). **Còn lại:** themed vocab paths + weekly digest riêng + cert-share → để sau.

**Out-of-scope (Tầng sau):** streak freeze/repair, push server (APNs), milestone % JLPT/HSK.

---

### v2.4 — Audio Review Mode *(Commute)* ✅ Tầng A DONE (code-side, 2.5.0+28, 2026-08-11)

**Counter metric: Sessions/week ↑↑**

*Adopt từ Translii Commute Mode — đơn giản hóa: không cần Bluetooth, chỉ cần TTS đã có. PASSIVE (không chấm SRS) · FREE · nguồn→nghỉ→đích. PRD `docs/PRD_Audio_Review.md`.*

**✅ Tầng A (MVP — shipped code-side):**
- Màn `audio_review_screen.dart` + `AudioReviewController` (state machine, gen-guard chống chồng audio). Entry "Nghe ôn" trong review lobby.
- Auto-play due cards (reuse `getTierQueue`): TTS front (source JA/ZH) → pause 2.5s → TTS back (target VI/EN, vi qua bcp47 vi-VN) → next. Controls play/pause/skip/replay + progress + summary + rating gate reuse.
- `TtsService.speakAndWait` (completion chaining + watchdog timeout) + `enableBackgroundAudio` (iOS AVAudioSession playback + `UIBackgroundModes: audio`) + `endAudioSession` (khôi phục category ambient — chống rò).
- PASSIVE: 0 SRS mutation (verify grep). 6 analytics `audio_review_*` (start/complete/skip/pause/replay/exit, không log text) qua `check_analytics.sh`. i18n +13 key ×18 (904). code-reviewer hard-gate: **5 fix** (iOS category leak, orphan-exit gate, hang watchdog, skip visibility, lifecycle scope) → PASS.

**⏳ Tầng B (stretch — chưa làm):** lock-screen Now Playing + MediaSession (phân biệt lock vs app-switch — known-limitation Tầng A), nút tai nghe, chỉnh tốc độ/hướng đọc, opt-in self-rate.

**Analytics:** `audio_review_start/complete/skip/pause/replay/exit`

---

### v2.5 — Contextual Learning *(Sentence Bank)* ✅ SHIPPED core (commit `e3fe90a`)

**NSM: Số từ học được ↑↑ (chiều sâu) + Sessions/week ↑**

> ✅ **SHIPPED TRỌN VẸN** (verify 2026-08-16): capture (nút "ví dụ" trên result card → tokenize → khớp thẻ → ghi `card_examples`) + hiển thị (`_UserExamplesSection` ở word_detail + back face `review_tier_flashcard`) + schema v5 + analytics `translation_rated` + i18n. **KHÔNG còn dở dang** (trước đây roadmap ghi "capture-flow còn lại" là SAI — plan Explore cũ lỗi thời). **Fix robustness 2026-08-16 (code-reviewer):** P0 capture chết âm thầm trên câu dài (kuromoji OOM) → `contentTokenizerFor` + **chunk ≤20 ký** (né OOM cả Android) + try/catch per-chunk; P1 nhân đôi ví dụ → dedup `(card_id, source_sentence)` trong **transaction** (race-safe double-tap) + khớp cả baseForm lẫn surface. **P2 — mở capture sang Content Mode + AR (2026-08-16):** tách helper dùng chung `CardExampleCapture.attach()` + `showCardExampleToast()`; Translate refactor về helper; **Content Mode** panel song ngữ có nút gắn **cả đoạn** làm ví dụ; **AR Camera** sau "Dịch cả khung" có nút gắn câu. Analytics `translation_rated` +param `source` (translate/content/ar) để tách funnel. Còn lại (P3): cột provenance "Gặp trong Content/AR/Translate", dọn dead `rateTranslation`/`user_rating`, UI xóa ví dụ.

**Ý tưởng cốt lõi:** Mỗi lần user dịch và đánh giá "tốt", câu đó được lưu làm ví dụ ngữ cảnh cho các từ trong deck xuất hiện trong câu. Kho ví dụ cá nhân hóa ngày càng dày — user học nhiều cách dùng của từ từ chính những ngữ cảnh mình đã gặp.

**Luồng:**
- Thumbs-up button trên `_ResultCard` sau khi dịch
- Tap 👍 → tokenize câu nguồn (Kuromoji / Jieba — đã có) → tìm deck cards khớp token → lưu câu vào `card_examples` table (schema v5)
- Nếu 0 card khớp: toast "Lưu từ vào deck trước để gắn ví dụ"
- Nếu N card khớp: toast "Đã lưu ví dụ cho N từ ✓"

**Hiển thị:**
- Word Detail Sheet: section "Ví dụ từ bản dịch của bạn" bên dưới API examples
- Review card back face: 1 ví dụ context ngẫu nhiên ("Gặp trong câu: ...")

**Data model mới (schema v5):**
```sql
CREATE TABLE card_examples (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  card_id INTEGER NOT NULL REFERENCES deck_cards(id) ON DELETE CASCADE,
  source_sentence TEXT NOT NULL,
  translated_sentence TEXT NOT NULL,
  source_lang TEXT NOT NULL,
  target_lang TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE INDEX idx_card_examples_card_id ON card_examples(card_id);
-- Migration: ALTER TABLE translation_history ADD COLUMN user_rating TEXT;
```

**Analytics:** `translation_rated` (rating, matched_cards_count)

**i18n:** 4 keys × 18 locales

---

### v2.5b — Polysemy / Sense-in-Context *(Từ đa nghĩa)* — **KHÔNG gated**

**NSM: Số từ học được ↑↑ (chiều sâu) + retention**

*Mở rộng trực tiếp của v2.5 Contextual Learning: một từ JA/ZH có nhiều nghĩa theo ngữ cảnh (打, 意思, 生, かける). App hiện chỉ hiện 1 nghĩa ngữ cảnh → user không biết từ đa nghĩa / nghĩa nào áp dụng ở đây. PRD: [PRD_Polysemy_Sense_Context.md](../prd/PRD_Polysemy_Sense_Context.md).*

- **Word Detail:** khối "Nghĩa trong câu này" (active sense) nổi bật + "N nghĩa khác" (POS + ví dụ) + tag "✦ N nghĩa".
- **Save:** sense picker khi lưu từ đa nghĩa → card lưu `sense_note` (migration **v9→v10** — schema hiện tại đã là v9 do Read Pro); dedup save tính cả sense.
- **Vocab list:** tag "✦ N nghĩa" + highlight khi 1 surface đã học ≥2 nghĩa; nhãn "nghĩa ít gặp".
- **SRS:** card theo (surface + sense), ôn hiện **câu ngữ cảnh** (tận dụng `card_examples` v2.5).
- **WSD** (xác định nghĩa-ở-đây): MVP để user chọn lúc lưu (không đoán bừa); nâng cấp = heuristic/eUp cache.

**Vì sao không gated:** data đã có sẵn (`MaziiResult.meanings` / `HanziiResult.meaningsVi`) → chỉ UI surfacing + lưu sense. Shippable ngay, độc lập Blocker F. Analytics `polysemy_*`/`sense_*`. Nối tiền đề Context Recall (v2.8 M1).

---

### v2.5c — Level System *(Filter + Adaptive + 2 trục)* — **KHÔNG gated**

**Counter: Retention (flow zone i+1) + NSM số-từ-học (đúng trọng tâm)**

*Nền research: skill `jtbd-roadmap`, segment "người Đài dùng tiếng Nhật" (persona A1) + insight **vách N3→N2** (ngưỡng đậu nhảy 95→120/180; N2+N1 chỉ ~12% ứng viên → phễu chết dốc đúng khúc này). Data ĐÃ CÓ: `deck_cards.level`/`is_jlpt` (v11) + freq 20k (`assets/data/freq_{ja,zh}.txt`) + FSRS mastery. Benefit cả core Việt học JA/ZH, mở rộng segment Đài khi ja↔zh unlock.*

- **Self-report level** ở onboarding → `user_settings` (KV, không migration). Filter/highlight vocab theo `working_level`; **highlight current + next level** (i+1 Krashen — N3 user thấy từ N2 badge "level tiếp").
- **Adaptive adjust:** 3 tín hiệu từ data (mastery ≥80% card level-L stable `fsrs_stability≥~21d` + accuracy ≥85% + frontier L+1) → **gợi ý mở level tiếp** (KHÔNG tự đổi, KHÔNG hạ; hysteresis ≥2 phiên/7d + cooldown 14d). Khoảnh khắc N3→N2 = phần thưởng mở khoá.
- **2 trục:** Trục A = sub-tier tần suất trong band (honest, chậm); **Trục B = Level XP + thang danh hiệu Khoa Cử 15 bậc** (童生 Đồng Sinh → 狀元 Trạng Nguyên, cấu trúc bậc/hạng như LoL — CHỐT 2026-08-19). ⚠️ Counter-metric: chống grind (mastery-gate + diminishing) + KHÔNG hiển thị như trình độ. **Hiển thị đầy đủ ở Profile (nút cá nhân) + giải thích chi tiết từng bậc.** Founder chốt **FULL scope**. PRD: [PRD_Level_System.md](../prd/PRD_Level_System.md).
- ⚠️ **Cảnh báo N3:** là band JLPT nhiễu nhất (cắt ra 2010, không list chính thức) → **đừng hard-cut theo JLPT tag; để frequency (1–20k, đáng tin) làm mịn**. Frequency caveat: function-word + kanji đọc bất quy tắc cần cờ override.
- Data prep: 1 asset JLPT-tagged frequency list (hoặc điểm khó f(band,rank)). Ngưỡng = RemoteConfig tune. Analytics `level_suggestion_*`/`level_changed`/`level_mastery_reached`.
- **Ưu tiên: CAO — non-gated, retention lever, nền cho Kanji-Delta level-aware.**

---

### v2.5d — Anime-tone / Register-bridge *(Text)* — **KHÔNG gated**

**NSM: engagement + số-từ-học (persona A1 mê anime/du lịch)**

*Nền: skill `jtbd-roadmap` segment TW; insight **register-mismatch** (cộng đồng Dcard TỰ đòi cầu nối casual↔lịch sự: "anime あなた 真的很沒禮貌"). eUp ĐÃ VERIFY (curl thật) dịch role-language chuẩn: shounen `～ぞ` / ojou `～ですわ` / genki `もん`.*

- **Dịch theo giọng (text)** qua eUp: menu **8 archetype 役割語** (Kinsui 2003) — Shounen hero (俺・～だぜ) · Ojou-sama (わたくし・～ですわ) · Bác học/lão (わし・～じゃ) · Bé gái cutesy (あたし・～もん) · Yankee/gyaru · Kansai-ben · Samurai (拙者・～でござる) · Tsundere. Chỉ thêm **style param** vào lệnh dịch, KHÔNG backend mới.
- **Reframe = Register-bridge:** hiển thị **song song chuẩn/lịch sự ↔ anime-tone** → vừa vui vừa trung thực sư phạm (không dạy nhầm anime = "đúng"). Giải đúng JTBD register cộng đồng Đài tự nêu.
- ⚠️ **IP guardrail:** chỉ tên archetype, **KHÔNG** tên nhân vật cụ thể ("nói như Goku" = cấm). Prompt generic theo category, không model theo show cụ thể.
- **Voice giọng anime = HOÃN v2/premium:** flutter_tts chỉ nudge pitch/rate ("tone accent"); giọng nhân vật thật cần VOICEVOX (self-host GPU + attribution/giọng) hoặc Nijivoice/CoeFont (trả phí) → bake-off chất lượng + license checklist trước khi ship.
- **Ưu tiên: TB–cao — differentiator + fun, non-gated.**

---

### v2.5e — Listening Suite *(nâng cấp audio + feature Nghe)* — **KHÔNG gated**

**NSM: engagement nghe + số-từ-học (Listening Capture) · Counter: retention**

*Nền: jtbd-roadmap segment TW — Job "Nghe" là pain lớn & nhất quán nhất ("聽力渣"); Hán tự cho 0 trợ giúp. Giải pháp hiện tại đứt gãy 3 chỗ: (1) nội dung nghe ↔ SRS rời nhau, (2) không feedback shadowing/dictation, (3) vách "gist-only". Reuse cao (TTS speed sẵn, Speaking tier/STT/matcher, Audio Review, card_examples). PRD: [PRD_Listening_Suite.md](../prd/PRD_Listening_Suite.md).*

- **A. Nâng cấp audio UX (quick win):** tap CẢ từ/chip = phát (≥44pt, sửa pain icon nhỏ `word_row.dart:59`) · long-press = phát chậm (`speakSlow` đã có) · toggle tốc độ 1x/0.75x/0.5x (`setSpeechRate` đã có, lưu KV) · loop câu · affordance loa nhất quán.
- **B. Feature Nghe:** ⭐ **Listening Capture** (nghe → chạm lưu → SRS kèm audio — nửa "capture→review" mọi tool nghe đang thiếu) · **Shadowing** (mở Speaking tier word→câu, reuse STT+matcher) · **Dictation 聽寫** (gõ lại → diff, dùng câu app sẵn có, không săn transcript) · **Listening SRS tier** (phát audio→nhớ nghĩa; hiện thực "Listening MCQ tier" v1.9).
- ⚠️ **Positioning vs Todaii (eUp):** Todaii = thư viện news graded; Panji Nghe = capture-to-SRS + luyện có-chấm trên nội dung của user → khác trục (cần founder chốt ranh giới eUp).
- **Ưu tiên: CAO — Nghe là pain #1; phần A là quick-win effort thấp; non-gated, reuse nhiều.**

---

### v2.5f — Onomatopoeia Decoder *(giải mã オノマトペ theo luật âm)* — **KHÔNG gated**

**NSM: số-từ-học (chiều sâu) + engagement · differentiation cao nhất cho segment Đài**

*Nền: jtbd-roadmap segment Đài — job 擬態語 khác biệt cao nhất (Hán tự 0 trợ giúp + tiếng Trung không có phạm trù 擬態語 → "毫無邏輯" → bỏ). Validate academic (Cao): người Trung chưa học đoán voiced/unvoiced ở mức ngẫu nhiên, học rồi thì được → không transfer nhưng học được (Hamano 1998 · PubMed 2007 · Feng&Tamaoka). PRD: [PRD_Onomatopoeia_Decoder.md](../prd/PRD_Onomatopoeia_Decoder.md).*

- **Thesis:** オノマトペ *cảm giác* tùy tiện nhưng **có hệ thống âm-tượng học được** — dạy luật thay vì học vẹt 4500 từ. Chưa app/đối thủ nào làm thành vòng "decode + SRS".
- **Decoder chip** (Word Detail): root + luật (voicing 濁音/清音 = nặng/nhẹ · lặp ABAB = liên tục · っ = đột ngột · り = một cái…) + **minimal pair** (ころころ↔ごろごろ) + audio 2 vế + **tier tin cậy** (không over-claim).
- **Detect hybrid:** JMdict `on-mim` (~1,298) + list curated + heuristic (ABAB/っ/り) bắt từ nonce. **Deck theo họ âm** + SRS **rule-tagged distractor** (distractor = anh em minimal-pair).
- ⚠️ Decode ở **root** không per-ký-tự; **rủi ro data** (phải tự dựng dataset có sound-symbolism decomposition — không nguồn mở nào có sẵn). Reuse asset pattern Kanji-Delta + mcq_distractor + TTS.
- **Ưu tiên: CAO — differentiation cao nhất cho segment Đài (đúng "mặt trái Hán tự"), non-gated.**
- **[2026-08-20] Dataset DONE:** `assets/data/onomatopoeia_ja.json` 1.393 entry (134 curated có decode + 1.259 JMdict coverage `needs_qa`). Chờ code `onomatopoeia_service` + chip. Insight cũng đã handoff sang HeyWrite (khóa học Onomatopoeia cho Đài).

---

### v2.5g — Grammar Lens *(soi cấu trúc câu tại chỗ, đối chiếu tiếng Trung)* — **KHÔNG gated**

**NSM: số-từ-học (chiều sâu ngữ pháp) + engagement · Counter: retention · differentiation (không ai ráp đủ 3 mảnh)**

*Nền: jtbd-roadmap segment Đài — job **ngữ pháp = "mặt trái Hán tự" sâu nhất** (Hán tự cho nghĩa từ vựng nhưng hạt + đuôi chia động từ thì vô hình). Grounded: 格助詞 lỗi tăng năm 2→4 KHÔNG tự giảm (J-STAGE kotoba 46), user tự dán câu vào ChatGPT nhưng ChatGPT **bịa** ngữ pháp (case native). PRD: [PRD_Grammar_Lens.md](../prd/PRD_Grammar_Lens.md). Scope founder chốt 2026-08-20 = **reading-aid trên câu, KHÔNG làm khóa kiểu Bunpro**.*

- **Wedge:** không ai ráp đủ 3 mảnh — *dán câu tự do + đối chiếu tiếng Trung + 1-tap SRS* (Wakatta! thiếu Trung/SRS; Bunpro/Todaii/Migii = curriculum dựng sẵn; ⚠️ **MOJi辞書** có cả 3 nguyên liệu nhưng chưa ráp — cần soi tay).
- **Grammar Lens** (dưới bản dịch `translate_screen`): tô **hạt** (は/が/を/に/で…) + **đuôi chia động từ** (〜た/て/ない/られる/敬語) + dòng "ai làm gì cho ai", mỗi cái **1 dòng đối chiếu tiếng Trung**. Lưu điểm ngữ pháp → SRS (neo `card_examples`, distractor = anh em は↔が/に↔で).
- **Feasibility CAO:** kuromoji đã trả `pos`+`conjugated_form`+`basic_form` → detect **miễn phí tại máy**; giải thích **TĨNH tự viết in-house (CC0)** cho tập hữu hạn (~15 hạt + ~20 dạng chia + 敬語) → **không hallucinate như ChatGPT, không bản quyền**. Reuse translate + card_examples + mcq_distractor + Kanji-Delta (bẫy 同形異義語).
- **Ưu tiên: CAO — non-gated, differentiation, đúng "mặt trái Hán tự"; wedge tin cậy vs ChatGPT.**

---

### v2.5h — Cộng đồng dịch *(bản dịch + câu ví dụ do cộng đồng đóng góp)* — **non-gated kỹ thuật · cần ToS**

**NSM: engagement + số-từ-học (câu ví dụ) · Counter: retention · moat = corpus người-sửa**

*Founder chốt 2026-08-20 (gộp A+B). 1 lớp UGC, 2 kiểu đóng góp: (A) bản dịch hay hơn cho câu (tag tông chuẩn/lịch sự/anime), (B) câu ví dụ cho từ → feed card_examples. PRD: [PRD_Community_Translation.md](../prd/PRD_Community_Translation.md).*

- **Bài học tiền lệ baked-in:** Duolingo Immersion **chết** (đừng monetize bán data) · Tatoeba **bền** (ownership + grace-period + license mở) · Lang-8 **chết vì spam** (chống bot ngày 1) · cold-start giải bằng **nền MT eUp luôn có** (không màn hình trống).
- **Reuse hạ tầng sẵn:** auth anonymous+link · Firestore + `FeedbackEntry`/`firestore_sync_service` pattern · `card_example_feedback` · RemoteConfig kill-switch. **Consume = anonymous; Góp/Vote = link tài khoản** (chống spam).
- ⚠️ **Dependency phi kỹ thuật:** cập nhật **ToS/license UGC** + quy trình **moderation** (ai review report) trước khi bật public. Kill-switch `community_enabled` off tới lúc đó.
- **Ưu tiên: TB-CAO — differentiation + moat, nhưng chi phí vận hành (moderation) + ToS là điều kiện cần.**

---

### v2.7 — Monetization Levers *(Premium — cần Blocker E)*

**Counter: Premium conversion ↑↑ (không lift NSM trực tiếp, nuôi runway)**

*Adopt lại từ HeyWrite support kit — lever đã bị strip khi rebrand. Event đã có sẵn trong AnalyticsService, RemoteConfig keys từng có (gỡ ở v2.6 cleanup).*

**Flash Sale 24h:**
- Sau lần đầu user xem paywall → hẹn giờ → kích hoạt giảm giá 24h (lặp mỗi 30 ngày)
- Cần dựng lại `SaleService` + sale SKUs (monthly/annual sale variant) trên ASC + Play
- RemoteConfig keys: `sale_enabled`, `sale_trigger_delay_hours`, `sale_window_hours`, `sale_cooldown_days`, `sale_discount_pct`, `sale_monthly_sku`, `sale_annual_sku`
- UI: sale badge + banner + intro popup + countdown; noti khi sắp hết hạn
- Analytics (đã có): `sale_eligibility_triggered`, `sale_activated`, `sale_banner_shown/tapped`, `sale_purchased`, `sale_expired`

**Premium Intro nudge:**
- Card mời nâng cấp theo ngữ cảnh (sau N lần dịch / chạm quota / streak milestone)
- Tần suất qua RemoteConfig; không spam
- Analytics (đã có): `premium_intro_shown/cta_tapped/dismissed`

**Blocker E cần trước:** RevenueCat + IAP SKUs (gồm sale variant SKUs).

---

## Phase 4 — Deep Learning Engine (v2.8–v3.0)

> Mượn **learning science của Duolingo** (HLR, Birdbrain adaptive, retrieval > recognition, interleaving, Explain-My-Answer) áp lên **kho từ cá nhân** của user. Wedge: ôn từ trong **đúng câu/ảnh user gặp thật** (context-anchored memory) — Duo không làm được. Chi tiết + nguồn: `docs/RESEARCH_Deep_Learning_Modules.md`.

### v2.8 — Deep Review *(Context Recall + Explain-My-Mistake + Adaptive Composer)*

**NSM: Số từ học được ↑↑ (chiều sâu) + Sessions/week ↑** · *Unblocked — tái dùng `card_examples` (v2.5) + eUp API.*

- **M1 Context Recall** — review tier mới: hiện **câu thật user đã lưu** (`card_examples`) với từ đích khoét trống → nhớ-lại từ *trong ngữ cảnh mình gặp*. Kèm "Gặp trong: Content/AR/Translate" + furigana/pinyin (eUp). Nuôi SM-2 hiện có (4 nút Again/Hard/Good/Easy). Nhiều câu/từ → xoay vòng đa ngữ cảnh.
- **M3 Explain-My-Mistake** — ôn sai / rate dịch "chưa đúng" → nút **"Vì sao?"** → eUp giải thích ≤3 dòng, nhắm lỗi đặc thù: đồng âm kanji JA (はし: 箸/橋/端), thanh điệu + giản/phồn ZH (买 mǎi vs 卖 mài). Chỉ gọi khi user chủ động bấm → rẻ; cache theo (từ, lỗi).
- **M2 Adaptive Composer** — soạn phiên ôn: (a) interleave chéo deck/JLPT-HSK level; (b) chọn tier theo phong độ gần nhất (lướt ngọt → đẩy Typed/M1; vấp → hạ Flashcard/MCQ). Heuristic ngưỡng, không cần ML.

**Analytics:** `deep_review_start`, `context_recall_shown/recalled`, `explain_mistake_tap`, `adaptive_tier_bumped/dropped`, `deep_review_complete`.

---

### v2.9 — Adaptive Memory & Weak-Spot Practice *(M4 + M6)*

**NSM: Số từ học được ↑ (ôn đúng thời điểm) + Sessions/week ↑↑** · *Unblocked.*

- **M4 Expose FSRS Retrievability** — app **đã dùng FSRS-4.5** (`fsrs_service.dart`) tính sẵn retrievability R(t) = xác suất nhớ ngay lúc này. Chỉ cần **lộ ra UI**: tô màu deck (xanh vững → đỏ sắp quên) + feed danh sách "đỏ nhất" cho M6. Effort thấp (không build model mới).
- **M6 Weak-Spot Practice Hub** — nút "Luyện điểm yếu 2 phút": gom ~10 từ **đỏ nhất** (xác suất nhớ thấp / hay sai), refresh mỗi ngày (kiểu Duolingo Practice Hub daily refresh).

**Analytics:** `memory_signal_computed`, `weakspot_hub_open`, `weakspot_session_complete` (words_count).

---

### v3.0 — Generative Mastery *(M5)*

**NSM: Số từ học được ↑↑↑ (chiều sâu nhất)** · *Unblocked — dùng eUp verify.*

- **M5 Generative Use** — từ đã vững recognition → thử thách **sản sinh**: "Đặt 1 câu với 締め切り" → user gõ → eUp chấm đúng/tự nhiên + gợi ý sửa. Productive recall = mã hóa sâu nhất (bản nhẹ của Duolingo Max Roleplay, không cần voice AI đắt).

**Analytics:** `generative_challenge_shown`, `generative_submit`, `generative_feedback_view`.

---

## Phase 5 — UX Polish

### v3.1 — Dark Mode *(UX / Accessibility)* ✅ SHIPPED (app 2.3.0+17, 2026-08-04)

**NSM: gián tiếp — Sessions/week ↑ (dùng ban đêm thoải mái) + Retention ↑ (comfort/accessibility)**

*Đã làm: `AppColors` refactor thành facade (`AppPalette` light/dark + `setBrightness`) + token mới `primaryText` (teal-400 cho chữ/icon foreground trên nền tối); `AppTheme.dark`; ThemeMode toggle (System/Light/Dark) trong Settings lưu DB, eager-load chống flash; `MaterialApp.builder` set brightness + `KeyedSubtree` remount khi flip; paywall hero teal trầm + fix góc giao block; splash (Flutter + native iOS/Android) dark; level_badge nâng sáng. code-reviewer 2 fix. Sweep 99 site/39 file.*

**Vấn đề (đã giải):** App trước chỉ có light theme (`AppColors.*` static const màu sáng). Người học buổi tối bị chói — lý do rời app phổ biến với app đọc/ôn lâu.

**Scope:**
- **Dark palette** cho toàn bộ token `AppColors` (background kem ấm → nền tối ấm; surface trắng → surface tối; text/hint/border đảo; teal + gold tinh chỉnh cho nền tối vẫn đủ tương phản WCAG). Giữ nhận diện brand (teal/gold) ở cả 2 chế độ.
- **Theme-aware tokens:** refactor `AppColors` từ `static const Color` → resolve theo `Brightness` (qua `Theme.of(context).extension` hoặc `ColorScheme`). Đây là phần công chính — hầu hết screen đã dùng token nên tự thích ứng sau refactor.
- **ThemeMode:** mặc định **System** (theo iOS/Android), + toggle thủ công (System / Light / Dark) trong Settings, lưu `user_settings`.
- Kiểm tra các chỗ hardcode màu sót (SVG painter, splash, gradient paywall) render đúng ở dark.

**Tech notes:**
- `app_theme.dart`: thêm `darkTheme` + `ColorScheme.dark`; `MaterialApp.themeMode`.
- CJK render + Impeller: kiểm tra furigana/ruby + icon Phosphor ở nền tối không bị blob (đã có lưu ý `StrokeJoin.miter`).
- Ảnh onboarding/first-value + card surface: đảm bảo contrast.

**Effort:** TB (chủ yếu là refactor design-system token → theme-aware, không phải logic). Rủi ro thấp, không đụng data/blocker.

**Analytics:** `theme_changed` (mode: system/light/dark), `theme_dark_active` (impression khi mở app ở dark).

**Verify:** toggle 3 mode + đổi system appearance → mọi screen (Translate/Decks/Review/Read/Paywall/Onboarding) đúng màu, không còn mảng sáng chói; contrast text đạt; sim `resize_window colorScheme:dark`.

---

## Phase 6 — Market Expansion: Nhật & Đài Loan (JP/TW)

> **Trạng thái: 🔬 Research done, CHƯA confirm là hướng chính thức.** Nền: `docs/RESEARCH_User_Personas_JP_TW.md` (personas P1–P7, JTBD map J1–J10, feasibility offline C). **Thứ tự: SAU Phase 4 Deep Learning (v2.8–3.0)** — đào sâu retention user hiện có trước, rồi mở thị trường (quyết định 2026-08-12).
> **Nguyên tắc fold:** chỉ đưa vào các function/emotion **CÒN THIẾU** (J4 giấy tờ, J5 OCR-free, J7 Zhuyin/phồn thể, J8 ngôn ngữ đích bản ngữ, J9 TOCFL, J10 offline). Phần đã phục vụ tốt (J1, J2 vi/en, J3, J6) KHÔNG lặp.
> **Gate định vị (Blocker F):** F2/F5 (Đài + Nhóm B) BLOCKED tới khi chốt ranh giới Panji vs Hanzii/Mazii (cùng eUp). F1/F3/F4/F6 (nhóm khớp product ngay) KHÔNG bị gate.
> **Counter bắt buộc:** mọi version Phase 6 báo cáo kèm counter **Chất lượng học** (xem §NSMs) + tag `intent=utility` cho F1/F4.

### v3.2 — Trợ lý Giấy tờ *(Document & Admin Assist)* — **flagship expansion**

**JTBD: J4 giấy tờ hành chính + J5 OCR (mở free-tier)** · **Emotion: lo âu/bất lực → kiểm soát, an tâm** · **Persona: P2 (đông nhất), P1, gijinkoku**

*Cảm xúc mạnh nhất & khác biệt nhất — Google/DeepL dịch được chữ nhưng không "giải thích thủ tục". Chưa đối thủ nào phục vụ tốt.*

| Feature | Hint | Ghi chú |
|---|---|---|
| OCR đa trang giấy tờ | `ocr_service` + `ar_camera` renderer | Chụp visa/thuế/bảo hiểm/hợp đồng/thông báo → OCR → dịch đoạn |
| Glossary hành chính | asset tĩnh (在留/年金/確定申告/健康保険…) | Giải nghĩa thuật ngữ + "việc cần làm / hạn chót" |
| Dịch đoạn dài | reuse Content Mode + eUp `/v1/translate` | Không giới hạn tra-từ-đơn |
| **Free hook** | mở khoá OCR ở **mức giới hạn** (vd 5 giấy tờ/tháng free) | Quyết định: **free hook** để chạm P2 (đông + nhạy giá); Premium = unlimited |

**Dev scope:** free-tier quota cho OCR/document (tách khỏi Premium gate hiện `translate_screen.dart:594`); glossary data + lookup; summary layer "cần làm gì".
**Ship criteria (đo được):** (1) ≥30% user segment `ja→vi`/`zh→vi` thử F1 trong 14d; (2) free→Premium conversion từ trigger `document` ≥ baseline OCR paywall; (3) D7 retention nhóm dùng F1 > nhóm không (cohort); (4) counter Chất-lượng-học KHÔNG giảm (nhờ tag `intent=utility`).
**Dependency:** v2.6 Analytics (đo conversion để tune free quota). **Agent lead:** PM + UX Researcher (Discovery) → UI Designer → flutter-expert + Backend (glossary) → code-reviewer → Evidence Collector.

### v3.3 — Offline Backup + Ôn nhẹ từ lịch sử *(Lao động retention)*

**JTBD: J10 offline + J3 (nhóm reactive)** · **Emotion: an tâm (không mất công cụ) + tiến bộ không tốn công** · **Persona: P2**

| Feature | Hint | Ghi chú |
|---|---|---|
| Offline fallback (F4) | `google_mlkit_translation` (iOS+Android) | Kích hoạt **chỉ khi** `translation_service` trả `OFFLINE`; nhãn "offline · chất lượng cơ bản" + nút "dịch lại HQ khi có mạng" |
| (Tùy chọn iOS) Apple Translation | Swift MethodChannel (pattern NLTokenizer sẵn), `@available(iOS 17.4)` | NMT tốt hơn ML Kit; máy cũ/Android rơi về ML Kit |
| Ôn nhẹ từ lịch sử (F3) | `translation_history` + Audio Review | Noti "3 từ bạn tra hôm nay — ôn 30 giây?"; 1 chạm nạp Audio Review |

**Go/no-go gate (F4):** **test 50 câu thật** từ deck SRS — ML Kit vs Apple Translation vs eUp cho `ja→vi`/`zh→vi`, chấm register/particle/lượng từ (xem Phụ lục C §C5). Không đạt ngưỡng → chỉ ship F3, hoãn F4.
**Ship criteria:** (1) offline fire khi airplane-mode, 0 crash, app-size tăng ≤ ngưỡng chấp nhận; (2) F3 noti CTR ≥ X% + % translate→save nhóm reactive ↑; (3) tag `intent=utility` verify cho offline.
**Dependency:** v3.2 (cùng nhóm P2) + gate quality test. **Agent lead:** flutter-expert (plugin) → Evidence Collector (quality test) → code-reviewer.

### v3.4 — Non-VN Bridge *(English target quality)*

**JTBD: J8 (cầu nối EN cho non-Việt)** · **Emotion: "app dành cho mình"** · **Persona: P6 (cụm Nepal/Myanmar ~101K), P7, Hàn/khác**

| Feature | Hint | Ghi chú |
|---|---|---|
| Chất lượng nghĩa EN | Mazii `jaen` + Hanzii `en` (route sẵn) | Đảm bảo `ja→en`/`zh→en` đủ tốt bán cho người học bản ngữ tiếng Anh (nhất **zh→en** qua Hanzii AES) |
| ASO/onboarding non-VN | store listing | Hiện "for Vietnamese speakers" — mở copy cho English-bridge markets |
| *(Go/no-go riêng)* locale Nam Á | i18n Nepali/Burmese/Sinhala/Bengali | Cụm Nhật lớn nhất KHÔNG có locale → English-only. Thêm 4 locale = parity 18→22 (chi phí i18n thật) — **quyết riêng** |

**Ship criteria:** (1) QA 50 câu `ja→en`/`zh→en` đạt ngưỡng; (2) retention D7 nhóm non-VN (locale EN) ≥ baseline; (3) *(nếu thêm locale)* check_i18n pass 22 locale.
**Dependency:** English target đã có (v2.2.x). Near-free phần EN-quality; locale là track tách. **Agent lead:** PM + Content (ASO) → flutter-expert (nếu locale).

### v3.5 — Gói Đài Loan *(Traditional + Zhuyin + TOCFL)* — 🟡 **Traditional infra SHIPPED code-side (2026-08-18); Zhuyin/TOCFL còn lại**

**JTBD: J7 Zhuyin/phồn thể + J8 (đích bản ngữ Đài) + J9 TOCFL** · **Emotion: tự tin đúng kiểu Đài** · **Persona: P3, P7, nền cho P4**

🔒 **BLOCKED tới khi chốt định vị vs Hanzii** (Hanzii đã có ZH↔VI + Traditional + TOCFL — tránh build trùng "anh em eUp").

| Feature | Hint | Ghi chú |
|---|---|---|
| Traditional Chinese chuẩn | tokenizer nhận phồn thể (`stub_zh_tokenizer.dart:22` hiện không phân biệt); Hanzii `traditional` field sẵn | Không chỉ hiển thị — cả tách từ/xử lý |
| Zhuyin (Bopomofo) ruby | bảng chuyển tự | Song song Pinyin; môi trường Đài dùng Zhuyin |
| TTS giọng Đài | `tts_service.dart:31` hiện hardcode `zh-CN` → thêm `zh-TW` | — |
| TOCFL badge/track | cạnh HSK badge | Kỳ thi Đài (không chỉ HSK) |

**Ship criteria (khi unblock):** (1) định vị vs Hanzii đã trả lời (Blocker F); (2) QA 50 câu phồn thể đọc/tách đúng; (3) Zhuyin render đúng; (4) adoption nhóm `zh→vi` ở Đài.
**Dependency:** Blocker F resolved. **Prerequisite cho v3.6.** **Agent lead:** Code Architect (tokenizer) → flutter-expert → Evidence Collector.
**PRD:** phần biến thể phồn/giản (繁/简) tách trong [PRD_JA_ZH_Translation.md](../prd/PRD_JA_ZH_Translation.md) §4.2 (ZhScript hans/hant; TTS zh-TW; fix tokenizer `stub_zh_tokenizer.dart:22`).

### v3.6 — Nhóm B: dịch câu ja↔zh + nghĩa bản ngữ — 🟢 **SHIPPED code-side (2026-08-18) — founder mở Blocker F**

**JTBD: J2 (dịch câu translate-first) + J8 (đích bản ngữ)** · **Emotion: học từ đời thật, giải thích bằng tiếng mẹ đẻ** · **Persona: P4 (Đài học Nhật, ưu tiên), P5 (Nhật học Trung, thấp)**

✅ **Founder mở Blocker F (2026-08-18) → SHIPPED code-side 2.10.4+42/43.**

| Feature | Trạng thái |
|---|---|
| Hướng đích `ja→zh` (Phồn + Giản) | ✅ `enum LangPair` +`jaToZh`; `ZhScript{hans,hant}` dịch đúng script qua eUp |
| Hướng đích `zh→ja` | ✅ `+zhToJa` (dịch câu OK); ⚠️ **nghĩa từ vựng còn ra vi** (Hanzii không có từ điển zh→ja) |
| **Nghĩa từ vựng ra zh-Hant/zh-Hans** | ✅ **Mazii `jacn`/`jatw`** (Nhật→Trung 2 script) — vocab JA→ZH tách từ Nhật + nghĩa Trung đúng script; word detail ẩn Hán-Việt khi nghĩa≠vi |
| Picker phân biệt Phồn/Giản | ✅ 2 mục đích riêng Trung(Phồn)/Trung(Giản), pill hiện script |
| Kanji-Delta Tier B (đối chiếu Hán tự P4) | 🔒 vẫn chờ (DeltaClass + giả-bằng-hữu + Delta Deck) |

**Ship criteria (khi unblock):** (1) cặp `ja↔zh` dịch câu đạt QA; (2) nghĩa ra đúng ngôn ngữ đích; (3) UI zh-Hant/ja localize. **Dependency:** v3.5 + Blocker F. **Agent lead:** Backend/AI Engineer (MT direction) → flutter-expert.
**PRD:** [PRD_JA_ZH_Translation.md](../prd/PRD_JA_ZH_Translation.md) (cặp ja↔zh + phồn/giản — prerequisite) + [PRD_Kanji_Delta.md](../prd/PRD_Kanji_Delta.md) Tier B (đối chiếu Hán tự, cảnh báo giả-bằng-hữu, Delta Deck cho P4 Đài học Nhật).
> ✅ **Rủi ro kỹ thuật ja↔zh ĐÃ GỠ (verify 2026-08-13):** eUp `/v1/translate` dịch được ja→zh, zh→ja, và phân biệt phồn/giản (còn localize từ vựng Đài 日文 vs đại lục 日语). Gap là **thuần client-side** (enum `LangPair` + `_targetLangName`). → **Chỉ còn Blocker F (chiến lược) chặn v3.6, không còn rào kỹ thuật.**

> **➕ Kanji-Delta Tier A (Hán-Việt) — ✅ SHIPPED code-side (2026-08-16, KHÔNG gated):** chip "Hán-Việt bạn đã biết" trong Word Detail cho **P1/P3 core Việt** (学生 → "học sinh"). **Data source giải quyết bằng API sẵn có, 0 tải/dataset/copyright:** ZH = field `cn_vi` từ Hanzii (word-level, phủ giản thể); JA = Mazii kanji endpoint per-kanji `mean` (hiển thị biến thể "生 sanh/sinh"). `MaziiService.fetchHanVietByChar` (cache, evict-on-error) + `hanVietByCharProvider` + `HanziiResult.hanViet`. analytics `cognate_hint_shown`, i18n +2 ×18. code-reviewer: 1 Critical (cache poison lỗi mạng) → fixed. ⏳ **Tier B** (DeltaClass 5-nhóm + cảnh báo giả-bằng-hữu + Delta Deck) vẫn 🔒 chờ Blocker F. Chi tiết: [PRD_Kanji_Delta.md](../prd/PRD_Kanji_Delta.md).

---

## NSM Impact Map

| Version | Tên | Số lần dịch | Số từ học | Sessions/week | Nguồn |
|---|---|---|---|---|---|
| v1.4 | Contextual Dịch | ↑↑ | — | — | — |
| **v1.4b** | **Voice Input** | **↑↑** | **—** | **↑** | **Translii** |
| v1.5 | Save Conversion | — | ↑↑ | — | — |
| v1.6 | Session Habit | — | — | ↑↑ | — |
| v1.7 | History & Auto-Save | ↑ | ↑ | — | — |
| v1.8 | Dictionary Depth | — | ↑ | ↑ | — |
| v1.9 | Review Enrichment | — | ↑ | ↑↑ | — |
| **v2.6** | **Firebase & Analytics Foundation** ⚡ | *đo* | *đo* | *đo* | Infra — enablement |
| **v2.6b** | **Store Review Pipeline & Ops Re-point** | *đo* | *đo* | *đo* | HeyWrite kit (re-point) |
| **v2.4.0** | **Feedback & Ratings Loop** ✅ | — | — | 💬 rating volume ↑ / listen | wire orphaned HeyWrite comps |
| v2.0 | Content Mode | ↑↑ | ↑↑↑ | — | +AI Bulk Extract (Translii) |
| **Read Pro** ✅ 2.10.0 | **Reading aids (ruby free / dịch·nghe·thư viện Premium)** | ↑ | ↑ | ↑↑ (library reopen) | 💰 conversion ↑ · todaiichinese |
| v2.1 | AR Camera Live | ↑↑↑ | ↑ | — | — |
| v2.2 | Cross-device Sync | — | — | ↑ (retention) | — |
| v2.3 | Goals & Gamification | — | ↑↑ | ↑↑ | +Badges, JLPT Tracker (Translii) |
| **v2.4** | **Audio Review Mode** | **—** | **↑** | **↑↑** | **Translii** |
| v2.5 | Contextual Learning | — | ↑↑ | ↑ | — |
| **v2.5b** | **Polysemy / Sense-in-Context** (không gated) | — | ↑↑ (depth) | ↑ | data dict có sẵn |
| **v2.5c** | **Level System** (filter+adaptive+2-trục, không gated) | — | ↑↑ (đúng trọng tâm) | ↑↑ (i+1 retention) | jtbd-roadmap TW (vách N3→N2) |
| **v2.5d** | **Anime-tone / Register-bridge** (text, không gated) | ↑ | ↑ | ↑ (engagement) | jtbd-roadmap TW (register + eUp verified) |
| **v2.5e** | **Listening Suite** (audio UX + nghe/capture/shadowing/dictation, không gated) | — | ↑ (capture) | ↑↑ (nghe = pain #1) | jtbd-roadmap TW (reuse TTS/STT/Speaking tier) |
| **v2.5f** | **Onomatopoeia Decoder** (giải mã オノマトペ, không gated) | — | ↑↑ (depth) | ↑ | jtbd-roadmap TW (differentiation cao nhất) |
| **v2.5g** | **Grammar Lens** (soi hạt/chia động từ trên câu + đối chiếu Trung + SRS, không gated) | — | ↑↑ (depth ngữ pháp) | ↑↑ (wedge tin cậy vs ChatGPT) | jtbd-roadmap TW (mặt trái Hán tự sâu nhất) |
| **v2.5h** | **Cộng đồng dịch** (UGC bản dịch + câu ví dụ, non-gated kỹ thuật · cần ToS) | ↑ (engagement) | ↑ (câu ví dụ) | ↑↑ (community moat) | reuse auth+Firestore; bài học Duolingo/Tatoeba/Lang-8 |
| **v2.7** | **Monetization Levers** (Flash Sale + Premium nudge) | — | — | 💰 conversion ↑↑ | HeyWrite kit (adopt) |
| **v2.8** | **Deep Review** (Context Recall + Explain + Adaptive) | — | ↑↑ | ↑ | Duolingo science |
| **v2.9** | **Adaptive Memory & Weak-Spot** | — | ↑ | ↑↑ | Duo HLR + Practice Hub |
| **v3.0** | **Generative Mastery** | — | ↑↑↑ | — | Duo Max (light) |
| **v3.1** | **Dark Mode** ✅ shipped 2.3.0 | — | — | ↑ (comfort/retention) | — |
| **v3.2** | **Trợ lý Giấy tờ** (F1, free hook) | ⚙️ utility (tag) | — | ↑ (retention P2) | JTBD J4/J5 |
| **v3.3** | **Offline + Ôn nhẹ lịch sử** (F4+F3) | ⚙️ utility (tag) | ↑ (F3) | ↑↑ (retention P2) | JTBD J10/J3 |
| **v3.4** | **Non-VN Bridge** (F6, EN quality) | ↑ (non-VN) | ↑ | ↑ | JTBD J8 |
| **v3.5** | **Gói Đài Loan** 🔒 (F2) | ↑ (Đài) | ↑↑ | ↑ | JTBD J7/J8/J9 |
| **v3.6** | **Nhóm B ja↔zh** 🔒 (F5) | ↑↑ (bản xứ) | ↑↑ | — | JTBD J2/J8 |

> ⚙️ = "số lần dịch" của F1/F4 là **utility** (tag `intent=utility`, loại khỏi counter Chất-lượng-học). Phase 6 đánh giá chính bằng counter **Chất lượng học** + retention **theo segment persona**, không chỉ NSM tổng.

---

## Blockers Cần Resolve Trước Phase 3

| Blocker | Trạng thái | Cần cho |
|---|---|---|
| A — Firebase `bamii-d8ed4` | 🟢 Gần xong — `flutterfire configure` done; **Firestore DB tạo + rules deployed** (2026-08-06). ⚠️ DB vừa tạo lần đầu → v2.2 user-data sync **chưa từng chạy thật**, phải verify khi build. Còn: BigQuery link + APNs key | v2.2 Cross-device sync + đo NSM full |
| B — ASC app + API key | ✅ RESOLVED — app id `6793432787`, key `RCPATKJQCY`; đã ship tới 2.4.0+18 | Release build upload |
| C — Google Play app + keystore | ⬜ Chưa verify — cần khi release Android | Release build upload (Android) |
| D — Translation API URL thật | ✅ RESOLVED — eUp API HTTPS wired, dịch thật verified | Translate/Content/AR end-to-end |
| E — IAP SKUs | 🟢 IAP **live qua `in_app_purchase`** (auto-renewable SKUs đã có trên ASC — Apple xác nhận qua rejection EULA). **RevenueCat KHÔNG dùng.** Còn: sale/nudge levers (v2.7) chưa dựng | Premium gate thật (done) + v2.7 Monetization |
| **F — Định vị Panji vs Hanzii/Mazii** (cùng eUp) | 🟢 **Founder mở gate (2026-08-18)** — yêu cầu build ja↔zh + Phồn/Giản trực tiếp. Trước: — câu hỏi #1 của hướng JP/TW: Panji là bản hợp nhất thế hệ mới, hay sản phẩm song song phân khúc khác? Nguồn: `RESEARCH_User_Personas_JP_TW.md` §3 | **Phase 6 v3.5 (Gói Đài) + v3.6 (Nhóm B ja↔zh)** — GATED tới khi resolve |
