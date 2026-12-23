# PRD: v2.4 — Audio Review Mode (Commute)

**Status**: Approved (Tầng A) — founder chốt 3 open question 2026-08-11
**Author**: Alex (PM)  ·  **Last Updated**: 2026-08-11  ·  **Version**: 1.0
**Stakeholders**: flutter-expert (Eng), ui-designer, retention-skill-app, deployment-engineer
**Skill sequence bắt buộc**: Product Manager → retention-skill-app → ui-designer → flutter-expert → code-reviewer (hard gate) → Evidence Collector → deployment-engineer

> Nguồn chân lý code (đã verify khi viết PRD này):
> `lib/data/services/tts_service.dart` · `lib/data/providers/srs_tier_session_provider.dart` ·
> `lib/data/models/deck_card.dart` · `lib/data/database/app_database.dart` (`getTierQueue`/`getTierCounts`) ·
> `lib/core/analytics/analytics_service.dart` · `lib/data/services/premium_service.dart` · `lib/features/paywall/paywall_screen.dart`.

---

## 1. Problem / JTBD

Người học JLPT/HSK muốn ôn từ **khi tay và mắt đang bận** — lái xe, đi bộ, nấu ăn,
tập gym, đi bộ tới ga. Ở những khoảnh khắc đó họ **không nhìn màn hình được**, nên
toàn bộ review hiện tại của Panji (3 tier: Flashcard tap → MCQ chọn → Typed gõ) trở
nên vô dụng — đều đòi hỏi mắt + tay.

**JTBD:** *"Khi tôi đang di chuyển / bận tay, giúp tôi vẫn tiếp xúc lại (re-expose) với
kho từ của mình chỉ bằng cách NGHE, để thời gian chết biến thành một session ôn."*

**Cost of không làm:** Panji đang bỏ trống toàn bộ **occasion "rảnh tay"** — dịp ôn có
tần suất cao nhất trong ngày của người đi làm/đi học. Đối thủ nghe (Translii Commute,
podcast học tiếng) đang ăn khoảng thời gian này.

### Evidence (mức hiện có — nêu rõ độ tin cậy)
- **Hành vi (mạnh):** Panji đã có TTS được dùng rộng (nút loa word row, translate TTS,
  `word_tts_play` fired) → user đã quen nghe phát âm trong app. TTS engine ổn định
  (availability cache, fallback en-US, re-entrancy guard).
- **Cấu trúc sản phẩm (mạnh):** NSM #3 = **Sessions/week**. Thêm một *occasion* ôn mới
  (rảnh tay) là đòn bẩy trực tiếp lên counter này mà không cần user thêm thời gian rảnh mắt.
- **Analog (trung bình):** Translii Commute Mode là wedge được adopt — ta đơn giản hoá
  (bỏ Bluetooth pairing, chỉ dùng TTS sẵn có).
- **⚠️ Chưa có:** interview trực tiếp về audio review cho Panji. Đây là **bet dựa trên
  analog + cấu trúc NSM**, không phải nhu cầu đã validate bằng phỏng vấn. Confidence ~60%.
  → MVP Tầng A cố ý nhỏ để test rẻ.

---

## 2. Goals & Success Metrics / NSM

**North Star tác động:** **Sessions/week ↑↑** (thêm occasion "rảnh tay"), giữ retention.

| Goal | Metric | Baseline | Target | Cửa sổ đo |
|---|---|---|---|---|
| Mở occasion ôn mới | % weekly-active user dùng audio review ≥1 lần/tuần | 0% | ≥ 12% | 30 ngày post-GA |
| Tăng tần suất session | Sessions/week (audio session tính là 1 session) của cohort dùng audio | — | +0.5 session/tuần | 60 ngày |
| Session hoàn thành | `audio_review_complete` / `audio_review_start` | — | ≥ 45% | 30 ngày |
| Không hại retention hiện có | D30 return rate cohort dùng audio vs control | — | ≥ ngang bằng | Q3 cohort |

**Guardrail:** audio review KHÔNG được kéo user rời khỏi tap-review có chấm SRS (audio là
passive exposure — xem Open Question 1). Nếu tap-review sessions/week giảm >10% ở cohort
audio → coi là regression, review lại.

---

## 3. Non-Goals (Tầng A)

- KHÔNG lock-screen "Now Playing" widget / media notification (→ Tầng B, phần native khó nhất).
- KHÔNG điều khiển từ nút tai nghe (headset play/pause) (→ Tầng B).
- KHÔNG Bluetooth pairing / device picker (wedge đã đơn giản hoá — chỉ output audio mặc định).
- KHÔNG chấm SRS state (FSRS/SM-2) trong MVP — passive listening (xem Open Q1).
- KHÔNG background chạy khi app bị kill hoặc chuyển hẳn ra ngoài (chỉ giữ audio khi **màn hình tắt / khoá / cuộc gọi ngắn** với app còn ở foreground-audio session).
  - ⚠️ **Known limitation Tầng A (code-review 2026-08-11):** iOS `AppLifecycleState` **không phân biệt được** "khoá màn" vs "chuyển app" (cả hai đều `inactive`→`paused`). Vì phải giữ audio khi khoá màn (yêu cầu chính), Tầng A **để audio tiếp tục cả khi app bị chuyển ra ngoài** — chấp nhận cho commute (nghe tiếp khi mở Maps). Dừng-đúng khi background thật cần **MediaSession/Now-Playing** (biết trạng thái lock qua `MPNowPlayingInfoCenter`) → **Tầng B**.
- KHÔNG chọn hướng đọc / chỉnh tốc độ trong MVP (→ Tầng B).

---

## 4. User Stories

**Persona chính:** Minh — sinh viên ôn JLPT N3, đi bộ 15 phút ra bến xe buýt mỗi sáng,
tai nghe sẵn, không muốn cầm điện thoại lên nhìn.

- **US-1 (Tầng A):** *Là người đang đi bộ, tôi muốn bấm 1 nút "Nghe ôn" rồi bỏ điện thoại
  vào túi, để app tự đọc lần lượt từ gốc → nghĩa → từ tiếp theo qua tai nghe.*
  - AC: sau khi bấm Start, phát tự động, không cần chạm thêm.
- **US-2 (Tầng A):** *Là người vừa nghe hụt một từ, tôi muốn nghe lại từ hiện tại* (nút
  replay on-screen / double-tap).
- **US-3 (Tầng A):** *Là người muốn bỏ qua từ đã thuộc, tôi muốn skip sang từ kế* (nút skip).
- **US-4 (Tầng A):** *Là người khoá màn hình bỏ túi, tôi muốn audio tiếp tục chạy* (không
  đứt khi tắt màn / có cuộc gọi ngắn xen vào rồi quay lại).
- **US-5 (Tầng A):** *Là người kết thúc quãng đi bộ, tôi muốn thấy "đã nghe N từ" và được
  mời đánh giá app* (summary + rating gate reuse).
- **US-6 (Tầng B):** *Là người đang lái xe, tôi muốn play/pause/skip từ nút tai nghe và
  màn hình khoá mà không mở app.*

---

## 5. Flow chi tiết — Tầng A (bước-bước)

**Entry point:** nút **"Nghe ôn" / "Audio Review"** trong `review_lobby.dart` (cạnh nút
Start session thường), chỉ hiện khi `lobbyTotal > 0` (có thẻ để đọc). Icon: `AppIcons`
Phosphor tai nghe / loa (headphones / speakerHigh).

1. **Tap entry** → fire `audio_review_start` (cards_count = số thẻ trong queue). Nếu gated
   (xem Open Q2) và không premium → `PaywallScreen.show(context, trigger: 'audio_review')`
   thay vì mở màn.
2. **Chuẩn bị queue:** lấy thẻ due qua `AppDatabase.instance.getTierQueue(studyForeignLang:
   _studyLang, states: ['new','learning','relearning','review'], newLimit: srsDailyNewLimit,
   reviewLimit: srsDailyReviewLimit)` → `List<Map>` → `DeckCard.fromMap`. (Reuse đúng API
   pipeline SRS hiện tại; không viết query mới trừ khi cần trộn tier — xem §6.)
3. **Cấu hình audio session** (1 lần khi vào màn): set iOS category `playback` (native/
   `setIosAudioCategory`) để audio giữ khi khoá màn; kích hoạt Android media/foreground
   audio (xem §6 Risk). Set `awaitSpeakCompletion(true)` cho phiên này.
4. **Vòng lặp auto-play cho card i/N:**
   a. Đọc **mặt trước** = `sourceText` bằng ngôn ngữ `sourceLang` (JA/ZH).
   b. **Pause N giây** (mặc định 2.5s — hằng số, chưa cho chỉnh ở Tầng A) để user tự nhớ nghĩa.
   c. Đọc **mặt sau** = `translatedText` bằng ngôn ngữ `targetLang` (VI/EN).
   d. Pause ngắn (0.8s) → `i++` → card kế. Cập nhật progress "card i / N" on-screen.
5. **Controls on-screen** (khi user có nhìn): Play/Pause (toggle), Skip (→ card kế, fire
   `audio_review_skip`), Replay (đọc lại card hiện tại từ đầu, fire `audio_review_replay`).
   Pause fire `audio_review_pause`.
6. **Kết thúc** (hết queue): fire `audio_review_complete` (cards_count, duration_s). Hiện
   **summary** "Bạn đã nghe N từ" → CTA "Ôn có chấm điểm" (mở review thường) + mời rate qua
   `RatingService.instance.shouldShow()` (reuse pattern `_CompleteView` của review_screen).
7. **Thoát giữa chừng** (back / rời màn): `_ttsController.stop()`, giải phóng audio session,
   fire `audio_review_exit` (cards_done).

**Màn hình (ui-designer chốt chi tiết):** nền `AppColors.background`, card lớn `AppColors.surface`
hiển thị từ hiện tại (chữ CJK dùng `AppTypography.kanjiLarge`, nghĩa `AppTypography.body`),
progress bar mảnh `AppColors.primary` (fill), 3 nút tròn control dùng `AppColors.primary` /
`primaryText`. KHÔNG shadow, KHÔNG hardcode màu/spacing. Tôn trọng dark mode (facade tự resolve).

---

## 6. Kiến trúc kỹ thuật

### 6.1 Bảng REUSE vs NEW

| Thành phần | REUSE / NEW | Chi tiết (API thật đã verify) |
|---|---|---|
| TTS engine | **REUSE** | `TtsService.instance` (flutter_tts): `speak(text, {isKorean,isChinese,fallbackText})`, `speakWord(text, langCode)`, `_isAvailable` cache, fallback en-US. |
| TTS completion chaining | **NEW (nhỏ, trong TtsService)** | Hiện `init()` set `awaitSpeakCompletion(false)` + `speakWord` có re-entrancy guard **return sớm** → KHÔNG chain tuần tự được. Cần thêm API `speakAndWait(text, bcp47)` dùng `setCompletionHandler`/`awaitSpeakCompletion(true)` trả `Future` hoàn thành khi đọc xong. Đây là mảnh code mới bắt buộc cho auto-play. |
| Lấy thẻ due | **REUSE** | `AppDatabase.instance.getTierQueue(studyForeignLang:, states:, newLimit:, reviewLimit:)` + `getTierCounts(...)`; `studyForeignLangFromPair(ref.read(translateLangPairProvider))`; `srsDailyNewLimit`/`srsDailyReviewLimit`. |
| Card model | **REUSE** | `DeckCard`: `sourceText`, `translatedText`, `sourceLang`, `targetLang`. Không đổi schema. |
| Map lang → TTS | **REUSE** | `TtsService.langCodeToBcp47`: zh→zh-CN, ja→ja-JP, vi→vi-VN, *→en-US. Front dùng `sourceLang`, back dùng `targetLang`. ⚠️ `speak()._resolveLang` chỉ xử lý ja/zh/ko — **KHÔNG có vi**; đọc tiếng Việt phải đi qua `speakWord`/bcp47 vi-VN, không dùng `speak()`. |
| Analytics | **REUSE** pattern | Thêm 6 method `logAudioReview*` vào `AnalyticsService` (snake_case). Mỗi event PHẢI có call-site (qua `scripts/check_analytics.sh`). KHÔNG log `sourceText`/`translatedText`. |
| Premium gate | **REUSE** | `PremiumService.instance.isPremium` + `PaywallScreen.show(context, trigger: 'audio_review')` (Open Q2 quyết có gate không). |
| Rating gate | **REUSE** | `RatingService.instance.shouldShow()` ở summary (như `_CompleteView`). |
| Entry point | **NEW** | Nút trong `review_lobby.dart`. |
| Màn Audio Review | **NEW** | `lib/features/review/audio_review_screen.dart` (`AudioReviewScreen.show(context)`). |
| Audio controller | **NEW** | `lib/features/review/audio_review_controller.dart` — state machine + provider (StateNotifier). |
| iOS AVAudioSession | **NEW (native/config)** | category `playback` + `UIBackgroundModes: audio` (Info.plist). |
| Android background audio | **NEW (native/config)** | foreground/media audio để không bị ngắt khi tắt màn. |

### 6.2 Audio controller — state machine

State: `idle → preparing → playingFront → pauseGap → playingBack → advancing → (loop) → complete`
plus `paused` (từ bất kỳ playing state), `stopped` (exit).

```
enum AudioPhase { idle, preparing, playingFront, gap, playingBack, advancing, paused, complete }

class AudioReviewState {
  final List<DeckCard> queue;
  final int index;          // card hiện tại
  final AudioPhase phase;
  final bool isPaused;
  final DateTime startedAt;
}
```

- Controller giữ `List<DeckCard>`, con trỏ `index`, phase hiện tại.
- Dùng `speakAndWait(front)` → `Future.delayed(gap)` (huỷ được khi pause/skip) →
  `speakAndWait(back)` → `index++`.
- **Pause:** `TtsService.stop()` + huỷ delayed timer + set `isPaused`. Resume: đọc lại
  **từ đầu card hiện tại** (đơn giản, không resume giữa câu).
- **Skip:** stop + `index++` + phát card kế.
- **Replay:** stop + phát lại card hiện tại từ front.
- **Re-entrancy:** mọi transition phải `await TtsService.stop()` trước khi `speak` kế để
  tránh chồng audio (bài học `_speakInFlight` guard đã ghi trong TtsService).
- **Lifecycle:** lắng `WidgetsBindingObserver`. Màn tắt/khoá → giữ chạy (nhờ AVAudioSession
  playback). App bị **background hẳn / kill** ở Tầng A → `stop()` + fire `audio_review_exit`
  (không cố chạy nền thật — đó là Tầng B).

---

## 7. Acceptance Criteria — Tầng A (testable)

- [ ] Từ `review_lobby`, nút "Nghe ôn" chỉ hiện khi có ≥1 thẻ due; tap mở `AudioReviewScreen`.
- [ ] Auto-play: với queue N thẻ, app đọc front (đúng `sourceLang`) → chờ ~2.5s → đọc back
  (đúng `targetLang`, tiếng Việt phát qua vi-VN, KHÔNG rớt về en-US khi máy có giọng vi) →
  sang thẻ kế, KHÔNG cần chạm thêm.
- [ ] Progress "card i / N" cập nhật đúng theo thẻ đang đọc.
- [ ] Play/Pause dừng và tiếp tục đúng; Skip sang thẻ kế; Replay đọc lại thẻ hiện tại từ front.
- [ ] Khoá màn hình / tắt màn: audio tiếp tục phát tới hết queue (iOS `playback` category + Android media audio).
- [ ] Có cuộc gọi ngắn xen vào rồi kết thúc: audio không crash; hoặc tự tiếp tục hoặc ở trạng thái paused rõ ràng (không kẹt im lặng vô hạn).
- [ ] Nếu máy **thiếu voice** cho ngôn ngữ front (vd ja chưa cài): dùng fallback en-US của
  `TtsService` (nếu có fallbackText) hoặc skip thẻ có log, KHÔNG crash, KHÔNG kẹt.
- [ ] Hết queue → summary "đã nghe N từ" + có thể mở rating gate (reuse `RatingService`).
- [ ] Back giữa chừng → TTS stop trong <300ms, audio session giải phóng, quay lại lobby sạch.
- [ ] KHÔNG có `sourceText`/`translatedText` trong bất kỳ analytics param nào.
- [ ] `./scripts/check_analytics.sh` pass (6 event mới đều có call-site).
- [ ] `./scripts/check_i18n.sh` pass (key mới đủ 18 locale).
- [ ] Dark mode: mọi màu resolve qua facade, không hardcode; test toggle sáng/tối.

---

## 8. Analytics (snake_case — ≥1 impression + 1 action + 1 exit; KHÔNG log text)

Thêm vào `AnalyticsService` (mỗi method cần call-site để qua `check_analytics.sh`):

| Event | Loại | Params | Call-site |
|---|---|---|---|
| `audio_review_start` | impression | `cards_count` | mở màn AudioReview |
| `audio_review_complete` | action (success) | `cards_count`, `duration_s` | hết queue |
| `audio_review_skip` | action | `card_index` | nút/gesture skip |
| `audio_review_pause` | action | `card_index` | nút pause |
| `audio_review_replay` | action | `card_index` | nút/gesture replay |
| `audio_review_exit` | exit | `cards_done` | back / rời màn giữa chừng |

```dart
Future<void> logAudioReviewStart({required int cardsCount}) =>
    _log('audio_review_start', {'cards_count': cardsCount});
Future<void> logAudioReviewComplete({required int cardsCount, required int durationS}) =>
    _log('audio_review_complete', {'cards_count': cardsCount, 'duration_s': durationS});
Future<void> logAudioReviewSkip({required int cardIndex}) =>
    _log('audio_review_skip', {'card_index': cardIndex});
Future<void> logAudioReviewPause({required int cardIndex}) =>
    _log('audio_review_pause', {'card_index': cardIndex});
Future<void> logAudioReviewReplay({required int cardIndex}) =>
    _log('audio_review_replay', {'card_index': cardIndex});
Future<void> logAudioReviewExit({required int cardsDone}) =>
    _log('audio_review_exit', {'cards_done': cardsDone});
```

---

## 9. i18n keys (× 18 locale — qua `AppStrings`, KHÔNG hardcode)

| Key | Nghĩa VI gợi ý |
|---|---|
| `audio_review_entry` | "Nghe ôn" (nút ở lobby) |
| `audio_review_title` | "Ôn bằng tai nghe" / "Audio Review" |
| `audio_review_subtitle` | "Rảnh tay — nghe để ôn lại từ" |
| `audio_review_progress` | "Từ {current}/{total}" |
| `audio_review_play` | "Phát" |
| `audio_review_pause` | "Tạm dừng" |
| `audio_review_skip` | "Bỏ qua" |
| `audio_review_replay` | "Nghe lại" |
| `audio_review_empty` | "Chưa có từ nào tới hạn để nghe ôn" |
| `audio_review_summary_title` | "Xong buổi nghe!" |
| `audio_review_summary_count` | "Bạn đã nghe {count} từ" |
| `audio_review_summary_cta_tap` | "Ôn có chấm điểm" |
| `audio_review_tts_unavailable` | "Thiết bị chưa cài giọng đọc cho ngôn ngữ này" |
| `audio_review_headphones_hint` | "Cắm tai nghe để nghe rõ hơn" |

> Reuse nếu đã có: `word_tts_unavailable` (đã tồn tại) có thể dùng thay `audio_review_tts_unavailable` để giảm key — ui/flutter chốt.

---

## 10. Out of Scope (Tầng B — stretch, sau)

- Lock-screen **Now Playing** controls + media notification: iOS `MPNowPlayingInfoCenter` +
  `MPRemoteCommandCenter`; Android `MediaSession` notification. (Phần native phức tạp nhất.)
- Điều khiển từ **nút tai nghe** (headset play/pause/next).
- **Chỉnh tốc độ** đọc (0.25–0.5–…); **chỉnh độ dài pause gap**.
- **Chọn hướng**: chỉ nghe nghĩa / nghe cả 2 chiều / chỉ nghe từ gốc.
- **Chấm SRS** optional bằng giọng/self-rate sau khi nghe (nếu Open Q1 chuyển sang active).
- Chạy nền thật khi app bị background hẳn (audio_service package).

---

## 11. Blockers / Dependencies

| Hạng mục | Loại | Rủi ro | Ghi chú |
|---|---|---|---|
| `TtsService.speakAndWait` (completion chaining) | NEW code | **Thấp** | Bắt buộc trước khi build controller. `setCompletionHandler` + `awaitSpeakCompletion(true)` cho phiên audio review. |
| iOS AVAudioSession `playback` + `UIBackgroundModes: audio` | Native config | **Trung** | Cần chỉnh Info.plist + AppDelegate/`setIosAudioCategory`. Test trên máy thật (simulator không phản ánh đúng lock-screen audio). |
| Android background/media audio | Native config | **Trung** | flutter_tts hỗ trợ một phần; cần verify audio giữ khi tắt màn. Nếu không đủ → cân nhắc foreground service (đội eng chốt). |
| Voice pack thiếu trên máy user | UX | **Trung** | ja/zh/vi voice có thể chưa cài → fallback en-US hoặc skip; cần thông điệp `audio_review_tts_unavailable`. |
| Giọng vi-VN chất lượng | UX | Thấp-Trung | Đọc nghĩa tiếng Việt — verify chất lượng TTS vi trên iOS/Android. |

**Không đụng CRITICAL rules:** không `flutter clean`, không đổi schema DB, không log text user,
không hardcode token/màu/spacing. Commit + push sau khi hoàn thành version (CLAUDE.md git hygiene).

---

## 12. Open Questions — ✅ ĐÃ CHỐT (founder, 2026-08-11)

1. **SRS state → ✅ PASSIVE.** MVP KHÔNG đụng FSRS/SM-2. Audio = re-exposure thuần, đếm vào
   Sessions/week nhưng không ghi lịch ôn. KHÔNG auto-rate (tránh thổi phồng interval giả →
   phá scheduler). Opt-in self-rate để Tầng B (mặc định passive, không input = không đổi lịch).

2. **Monetization → ✅ FREE.** Không gate ở MVP — mục tiêu là nuôi habit/Sessions/week, gate
   sẽ giết chính metric đó. Giữ sẵn `trigger: 'audio_review'` + RemoteConfig flag
   `audio_review_gated` để A/B gate sau nếu cần; hoặc gate riêng phần Tầng B (lock-screen/tốc độ).

3. **Nội dung đọc → ✅ NGUỒN → NGHỈ → ĐÍCH.** front = `sourceText` (JA/ZH, giọng `sourceLang`)
   → pause 2.5s → back = `translatedText` (VI/EN, giọng `targetLang`). **KHÔNG** đọc reading
   (furigana/pinyin) ở MVP — `DeckCard` chưa có field reading riêng; nếu cần → Tầng B.

---

## 13. Build sequence (đúng thứ tự CLAUDE.md: data/service → controller → screen → entry → i18n → analytics → test sim)

1. **Service:** thêm `TtsService.speakAndWait(text, bcp47)` (completion chaining) + đảm bảo
   không vướng re-entrancy guard cho phát tuần tự.
2. **Controller:** `audio_review_controller.dart` — state machine + StateNotifier provider;
   nạp queue qua `getTierQueue`; logic front→gap→back→advance, pause/skip/replay/stop.
3. **Native config:** iOS Info.plist (`UIBackgroundModes: audio`) + `setIosAudioCategory`
   playback; Android background/media audio. Test lock-screen trên máy thật.
4. **Screen:** `audio_review_screen.dart` (`AudioReviewScreen.show`) — UI theo token (ui-designer),
   controls, progress, summary + rating gate reuse.
5. **Entry point:** nút trong `review_lobby.dart` (hiện khi `lobbyTotal > 0`).
6. **i18n:** thêm ~14 key × 18 locale; `./scripts/check_i18n.sh` pass.
7. **Analytics:** 6 method `logAudioReview*` + call-site; `./scripts/check_analytics.sh` pass.
8. **Test sim + máy thật:** dev loop `./scripts/build_sim.sh`; verify lock-screen audio trên
   thiết bị thật (iOS + Android). Sau đó `./scripts/build_release.sh all`.
9. **Agent gate:** code-reviewer (hard gate) → Evidence Collector (edge case: no-voice, call
   interrupt, empty queue, mid-session background) → deployment-engineer.
10. **Cập nhật `AGENTS.md`** (Section 8 "Đã hoàn thành") + version bump `pubspec.yaml`;
    commit + push.
```
