# PRD — Listening Suite (nâng cấp audio + feature Nghe)

**Status**: Draft — **KHÔNG gated** (chạy trên TTS/STT + review tier sẵn có). **Handoff-ready.**
**Author**: PM (draft) · **Last Updated**: 2026-08-17 · **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), ui-designer, retention-skill-app
**Roadmap**: nhánh Engagement/Deep Review · benefit core Việt học JA/ZH, mở rộng segment Đài (jtbd-roadmap: Job "Nghe" = pain lớn nhất, "聽力渣").

> **Nguồn chân lý code (đọc trước khi code):**
> - **TTS:** `lib/data/services/tts_service.dart` — `speak` (rate 0.45), **`speakSlow` (rate 0.25, l.92)**, `speakWord(text,lang)` (l.173, rate 0.5), `setSpeechRate`/`setPitch`, `enableBackgroundAudio`/`endAudioSession`. → **speed control ĐÃ CÓ ở service, thiếu ở UI.**
> - **Nút loa hiện tại:** `lib/features/translate/word_row.dart:59` gọi `speakWord` — tap target là **icon nhỏ** (đúng pain "khó bấm").
> - **Audio Review (nghe rảnh tay):** `lib/features/review/audio_review_screen.dart` + `audio_review_controller.dart` (state machine, background audio).
> - **Speaking tier (STT + feedback — CƠ CHẾ SHADOWING đã có):** `lib/features/review/review_tier_speaking.dart` (`_SpeakPhase{idle,listening,matched,mismatch}`, `_MicButton` l.253) + `lib/features/review/speaking_matcher.dart` (`SpeakingMatcher.matches` + `_normalize`, lenient STT match) + STT `lib/data/services/voice_input_service.dart` (`listen(onResult: partial+final)`). PRD: `docs/prd/PRD_Speaking_Practice.md`.
> - **Review tiers + queue:** `lib/data/providers/srs_tier_session_provider.dart`; `review_tier_flashcard/mcq/typed.dart`. (Roadmap v1.9 đã ghi "Listening MCQ tier — chưa làm".)
> - **Câu ngữ cảnh:** `card_examples` (schema v5) + `card_example_provider` → dùng cho dictation/shadowing (app **đã có sẵn câu → không phải săn transcript**).
> - **Save→SRS:** `save_to_deck_sheet.dart` → `saveCardToDeck` (`decks_providers.dart`). DB hiện v11 (deck_cards +level/is_jlpt). Settings KV `getSetting/setSetting`.

---

## 1. Problem / JTBD

**Nghe là pain lớn & nhất quán nhất** của người học tiếng Nhật (segment Đài: PTT "給聽力渣的你"; cả core Việt). Hán tự cho 0 trợ giúp ở đây. Giải pháp hiện tại (shadowing/dictation/podcast/app) **đứt gãy 3 chỗ** (jtbd-roadmap research):
1. **"Nội dung nghe" ↔ "bắt từ vào SRS" rời nhau** — từ nghe được không chảy vào ôn (complaint lặp 4 nguồn).
2. **Không feedback** — shadowing/dictation cần transcript + tự so tay, app không chấm ("無法做評估").
3. **Vách "gist-only"** — tools tăng exposure nhưng không tăng retention/độ chính xác.

**JTBD:** "Khi nghe (thẻ / audio / nội dung), giúp tôi **bắt từ chưa rõ → ôn lại**, và **luyện nghe có chấm** — không phải ghép 3-4 app." **Emotion:** thoát tự ti "聽力渣" → *nghe hiểu tự tin* + *tiến bộ đo được*.

## 2. Feasibility — nhiều mảnh ghép ĐÃ CÓ (reuse cao)
TTS (speed sẵn) + Speaking tier/STT/matcher (cơ chế shadowing) + Audio Review + review tiers + card_examples (câu) → phần lớn là **nâng cấp UX + ghép lại**, KHÔNG build từ 0. Non-gated.

## 3. Goals & NSM
| Metric | Baseline | Target | Cửa sổ |
|---|---|---|---|
| Dùng audio/nghe (tap loa, listening session) | — | ↑ | 30d |
| Từ **bắt từ audio** → lưu SRS (Listening Capture) | 0 | >0 | 30d |
| Counter: retention nhóm dùng feature Nghe | — | ≥ baseline | 60d |

## 4. Non-Goals
- KHÔNG xây thư viện nội dung graded (đó là Todaii — xem §12 positioning).
- KHÔNG chấm phoneme/pitch chi tiết ở v1 (matcher lenient như Speaking tier v1).
- KHÔNG auto-ASR nội dung ngoài app ở v1 (dùng câu app đã có).

## 5. Scope

### PHẦN A — Nâng cấp audio UX (nền, quick win)
- **A1. Tap CẢ từ/chip = phát audio** (không chỉ icon) — vùng chạm ≥44pt (HIG). `word_row.dart:59`: chuyển `onTap speakWord` từ icon → cả chip/row; icon giữ làm affordance.
- **A2. Long-press = phát CHẬM** → gọi `speakSlow` (rate 0.25, **đã có**).
- **A3. Toggle tốc độ** 1x/0.75x/0.5x ở ngữ cảnh nghe → `setSpeechRate` (đã có) + lưu `user_settings` key `playback_speed` (KV, không migration).
- **A4. Nút lặp/loop câu** + (tùy chọn) auto-play khi lật thẻ review.
- **A5. Affordance loa lớn, NHẤT QUÁN** ở translate / word_detail / deck / review.

### PHẦN B — Feature Nghe mới
- **B1. Listening SRS tier (聽)** — review "phát audio → nhớ nghĩa" (MCQ nghe / typed), thay vì thấy chữ. (Hiện thực hóa "Listening MCQ tier" v1.9.)
- **B2. 聽寫 Dictation** — phát câu (`card_examples`) → user **gõ lại** → **auto-diff** (tô đúng/sai) → lưu từ nghe hụt vào SRS.
- **B3. 影子跟讀 Shadowing** — phát câu → user nhại → STT → feedback. **Mở rộng Speaking tier từ word → câu.**
- **B4. Listening Capture ⭐** — trong Audio Review: nút **"lưu từ vừa nghe"** to/dễ bấm → SRS kèm audio. (Nửa "capture→review" mọi tool nghe đang thiếu.)

## 6. Implementation guide (cho session code)
- **A (UX):** chủ yếu UI + wire vào TTS API sẵn có. `word_row` đổi tap area; thêm `PlaybackSpeedController` (đọc/ghi `playback_speed`); long-press→`speakSlow`; loop = gọi lại `speakWord`/`speak`.
- **B1 Listening tier:** thêm 1 tier vào `srs_tier_session_provider` (hoặc mode) — mặt trước = TTS phát (không hiện chữ) → MCQ (reuse `mcq_distractor_service`) / typed (reuse `typed_recall_matcher`).
- **B2 Dictation:** UI gõ + diff. Reuse/extend `speaking_matcher._normalize` cho **text diff** (tô token đúng/sai). Nguồn câu = `card_examples`.
- **B3 Shadowing:** reuse `review_tier_speaking` + `voice_input_service` + `speaking_matcher`; đổi target từ `surface/reading` (word) → **câu** (card_examples). Thêm hiển thị pace nhẹ.
- **B4 Capture:** trong `audio_review_controller` thêm action "save current" → `saveCardToDeck` (kèm audio flag/lang). Nút to trong `audio_review_screen`.

## 7. Files — reuse vs new
| File | reuse/new | Việc |
|---|---|---|
| `tts_service.dart` | reuse | speed/slow/word đã có; có thể +helper loop |
| `word_row.dart` / `word_detail_sheet.dart` / deck / review widgets | edit | A1-A5 tap target + speed + loop affordance |
| `playback_speed_provider.dart` | **new** | KV `playback_speed` |
| `srs_tier_session_provider.dart` + review tier | edit | B1 listening tier |
| `listening_dictation_*.dart` | **new** | B2 UI + diff (reuse matcher) |
| `review_tier_speaking.dart` + `speaking_matcher.dart` | edit | B3 word→câu |
| `audio_review_screen/controller.dart` | edit | B4 capture button → save |

## 8. Data model
- **KHÔNG migration bắt buộc.** `user_settings` +`playback_speed` (KV). Card lưu qua `saveCardToDeck` sẵn có (đã có level/reading cache v11).
- (tùy chọn) đánh dấu card "captured from audio" = 1 field nhỏ nếu cần phân tích — cân nhắc sau.

## 9. Acceptance Criteria
1. **A1:** chạm bất kỳ đâu trên từ/chip → phát audio (target ≥44pt); long-press → phát chậm.
2. **A3:** toggle tốc độ đổi thật + persist qua restart.
3. **B2 Dictation:** gõ sai → diff tô đúng chỗ; từ hụt lưu được vào deck.
4. **B3 Shadowing:** nhại câu → STT so khớp lenient → feedback matched/mismatch (như Speaking tier).
5. **B4:** trong Audio Review, 1 chạm lưu từ đang nghe → có trong deck kèm audio.
6. `flutter analyze` sạch; `scripts/check_i18n.sh` PASS 18 locale.

## 10. Analytics (`ANALYTICS_EVENTS.md`; snake_case; impression+action+exit; KHÔNG log text/từ user)
`audio_tap_word`, `audio_speed_changed {speed}`, `audio_slow_used`, `listen_tier_start/complete`, `dictation_start/submit {accuracy_bucket}`, `shadowing_start/result {matched}`, `listening_capture_save`. Chỉ metadata/bucket.

## 11. i18n (×18) — nhãn tốc độ, nút Dictation/Shadowing/Listening tier, "lưu từ vừa nghe", hint. `check_i18n` bắt buộc.

## 12. Blockers / Dependencies / Positioning
- **Non-gated kỹ thuật.** ⚠️ **Positioning vs Todaii (eUp in-house):** Todaii = thư viện nội dung nghe graded; **Panji Nghe = capture-to-SRS + dictation/shadowing có chấm trên câu CỦA BẠN** — khác trục. Cần founder xác nhận ranh giới eUp (giống Blocker F) trước khi push mạnh; nhưng phần A + B1-B4 dùng nội dung của user nên không đụng thư viện Todaii.
- Reuse: Speaking tier (`PRD_Speaking_Practice.md`), Audio Review (`PRD_Audio_Review.md`), card_examples (v2.5).

## 13. Open Questions
1. Listening tier là tier riêng trong session hay 1 review-mode tách? (đề xuất: mode tách "Luyện nghe" ở review lobby)
2. Dictation chấm ở mức token hay ký tự? (đề xuất: token + lenient như matcher)
3. B4 capture: lưu cả câu hay chỉ từ? (đề xuất: từ + câu làm example)

## 14. ⚠️ Gotchas / lưu ý
- **Reuse tối đa:** speed/slow (TTS), STT+matcher (Speaking tier), Audio Review, card_examples — đừng viết lại.
- Tap target ≥44pt (HIG) — pain gốc là icon quá nhỏ.
- iOS AVAudioSession: dùng `enableBackgroundAudio`/`endAudioSession` đúng cách (Audio Review đã xử lý category leak — theo pattern đó).
- i18n 18 locale · AppColors token (bỏ `const`) · KHÔNG log text user · **code-reviewer hard gate**.
- KV `playback_speed` → không bump DB.

## 15. Build sequence (CLAUDE.md)
1. **A (UX)** trước — quick win: tap target `word_row` + long-press slow + `playback_speed` toggle + loop + affordance nhất quán → i18n → analytics → sim.
2. **B4 Listening Capture** (wedge, gap #1) → **B3 Shadowing** (reuse Speaking tier, effort thấp) → **B2 Dictation** → **B1 Listening tier**.
3. code-reviewer hard gate mỗi phần → test sim (tap/speed/dictation/shadowing/capture).
