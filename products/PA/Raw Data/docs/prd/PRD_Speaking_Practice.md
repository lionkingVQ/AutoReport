# PRD: Speaking Practice — Tier 4 (Luyện nói) trong phiên SRS

**Status**: Approved — founder chốt open questions 2026-08-12 (cap 10 thẻ · thẻ mới nói SAU đáp án · Levenshtein 0.25 ship-then-tune · v1 no-confidence)
**Author**: Alex (Product) · **Last Updated**: 2026-08-06 · **Version**: 0.1
**Stakeholders**: flutter-expert, ui-designer, retention-skill-app, code-reviewer, Evidence Collector
**Product**: Panji — dịch Nhật/Trung → Việt/Anh + học từ vựng SRS (FSRS-4.5), Vietnam-first, iOS + Android, 18 locale

---

## 0. TL;DR

Thêm **Tier 4 "Luyện nói"** vào cuối phiên ôn SRS: sau khi ôn xong các tier hiện tại, người học **nói to** từ đang học; app dùng **STT** (`VoiceInputService`) để nghe và **tự chấm** (khớp → Good, sai → Again). Miễn phí.

Ràng buộc lớn nhất: session hiện tại **mutate SRS ngay khi thẻ qua mỗi tier**. Nếu Tier 4 chấm lại → **double-mutate** (1 thẻ bị chấm 2 lần/phiên, phá lịch FSRS). PRD chọn phương án **"Tier 4 là bước chấm SRS duy nhất cho các thẻ đi vào nó; các tier trước chỉ thu tín hiệu, hoãn commit"** ở mức tối thiểu — chi tiết ở §5.

Rủi ro số 2: **STT nhận sai giọng người học / CJK**. Nguyên tắc cứng: **STT lỗi/empty/timeout/permission-denied KHÔNG bao giờ auto-Again**; luôn có nút **"Tôi nói đúng"** override; match **nới lỏng** (normalize + surface + reading nếu có + Levenshtein/contains).

---

## 1. Problem Statement

**Vấn đề người dùng:** Panji dạy từ vựng qua đọc/nhận mặt chữ (SRS lật thẻ, typed recall). Nhưng người học Nhật/Trung **không luyện phát âm chủ động** trong app. Đặc biệt:

- **Thẻ MỚI (new)** hiện chỉ có bước **lật thẻ** (xem mặt trước → mặt sau → self-rate) — không có bước sản sinh (production). Người học nhận ra mặt chữ nhưng **không nói được**.
- Không có vòng lặp "nói → nghe phản hồi" nào trong phiên ôn. Phát âm là kỹ năng bị bỏ trống hoàn toàn.

**Ai gặp, tần suất, chi phí nếu không giải:** Mọi người học đang ôn SRS (core loop hằng ngày). Bỏ trống speaking = app dừng ở "nhận diện thụ động", không đưa người học tới "dùng được từ". Đây là khoảng hở retention: người học nghiêm túc sẽ rời sang app có speaking (vd shadowing apps).

**Evidence (cần bổ sung — xem Open Questions):**
- Behavioral: chưa có event speaking (feature mới). Baseline = 0.
- Founder signal: đã chốt form + business model → tín hiệu định tính mạnh, tín hiệu định lượng còn thiếu (giả thuyết, không phải dữ liệu đã validate).
- Kỹ thuật: hạ tầng STT/TTS/SRS **đã có sẵn** → chi phí build thấp, đòn bẩy tốt để test giả thuyết.

---

## 2. Goals & Success Metrics

**North Star (feature-level):** % phiên ôn có ít nhất 1 lần nói ở Tier 4 (Speaking attach rate).

| Goal | Metric | Baseline | Target | Cửa sổ đo |
|---|---|---|---|---|
| Người học chịu nói | % phiên chạm Tier 4 có ≥1 `speaking_card_attempt` | 0 | ≥ 40% | 30 ngày sau launch |
| Không phá lịch SRS | Chênh lệch phân bố `interval` thẻ trước/sau launch (regression check) | — | Không lệch bất thường (double-mutate = 0) | 14 ngày |
| Auto-grade đáng tin | % attempt kết bằng `self_confirmed` hoặc `stt_failed` (tỉ lệ STT bó tay) | — | < 35% (nếu cao hơn → match/STT quá tệ) | 30 ngày |
| Retention proxy | D7 return của cohort dùng speaking vs control | — | +3pp | Q4 cohort |

**Non-metric guardrail:** 0 crash mới do STT/permission; 0 thẻ bị double-mutate (đo bằng invariant assert, §7).

---

## 3. Non-Goals (v1)

- **Không** chấm điểm phát âm chi tiết (phoneme scoring, ngữ điệu). Chỉ match từ, không đánh giá độ chuẩn âm.
- **Không** luyện nói câu / hội thoại. Chỉ nói **từ đơn** (nội dung thẻ hiện có).
- **Không** thu/lưu audio người dùng. STT chạy on-device, không upload, không log text.
- **Không** thêm reading column vào `DeckCard` schema trong v1 (xem §5 GAP — dùng API on-demand thay vì migrate).
- **Không** làm Tier 4 bắt buộc — người dùng **skip được** cả tier lẫn từng thẻ.
- **Không** mở STT cho locale ngoài ja/zh/vi ở v1 (surface language của thẻ).

---

## 4. User Personas & Stories

**Primary Persona**: "Linh" — người Việt học tiếng Nhật N4, ôn SRS mỗi tối 10–15 phút trên iPhone. Muốn nói được, không chỉ đọc được.

**Story 1** — Nói thẻ vừa ôn
Là người học, tôi muốn **nói to từ vừa ôn** và được app xác nhận đúng/sai, để biết mình phát âm được hay không.
**Acceptance:**
- [ ] Given thẻ vào Tier 4, when tôi bấm mic và nói đúng, then app đánh dấu match và thẻ được chấm **Good** (1 lần duy nhất).
- [ ] Given tôi nói sai/không rõ, when STT trả text lệch, then app đánh dấu mismatch và **KHÔNG** tự chấm Again ngay — hiện nút "Tôi nói đúng" + option nghe lại + self-rate.
- [ ] Performance: từ lúc bấm mic tới khi có kết quả partial ≤ 1.5s (device thật).

**Story 2** — STT bó tay, không bị phạt oan
Là người học giọng chưa chuẩn, tôi muốn **không bị chấm Again oan** khi máy nghe không ra, để lịch ôn không bị phá.
**Acceptance:**
- [ ] Given STT empty/timeout/permission-denied, when kết thúc attempt, then app **không auto-Again**; rơi về self-rate (Again/Good) hoặc skip; log `result: stt_failed`.
- [ ] Given tôi biết mình nói đúng, when bấm "Tôi nói đúng", then thẻ chấm Good, log `result: self_confirmed`.

**Story 3** — Nghe mẫu trước khi nói
Là người học, tôi muốn **nghe phát âm mẫu** trước/sau khi nói, để tự sửa.
**Acceptance:**
- [ ] Given thẻ ở Tier 4, when tôi bấm loa, then `TtsService.speakWord` phát mẫu; log `speaking_replay`.

**Story 4** — Thẻ mới cũng được nói
Là người học, tôi muốn thẻ **MỚI** cũng có bước nói (không chỉ lật thẻ), để chủ động sản sinh từ đầu.
**Acceptance:**
- [ ] Given thẻ new đã qua các bước học, when tới Tier 4, then thẻ new cũng xuất hiện để nói, và lần chấm ở Tier 4 là lần commit SRS.

---

## 5. Flow Tier 4 — từng bước

Phase mới trong session:
```
... tier3 → break3 → tier4_speaking → complete
```

**Vào Tier 4:** sau `break3`, hiện màn intro Tier 4 ("Luyện nói — nói to các từ vừa học"). Người dùng có thể **Skip cả tier** (→ complete, các thẻ commit theo tín hiệu tier trước — xem §6).

**Với mỗi thẻ trong hàng đợi Tier 4:**
1. Hiện mặt trước (từ Nhật/Trung) + reading nếu lấy được (§6 GAP) + nút loa (nghe mẫu, tuỳ chọn).
2. Người dùng bấm **mic** → `VoiceInputService.start(locale)` (ja-JP / zh-CN theo surface language thẻ).
3. Partial hiển thị dạng "đang nghe…". Final → chạy **match algorithm** (§6).
4. **Kết quả:**
   - **Match** → badge "Chuẩn!" (teal) → thẻ chấm **Good** → auto next sau ~800ms.
   - **Mismatch** → badge "Chưa khớp" (gold, không đỏ gắt) → hiện: [Nghe mẫu] · [Nói lại] · [Tôi nói đúng] · [Chấm tay: Again/Good]. **Không** tự next, **không** tự Again.
   - **STT failed** (empty/timeout/permission) → banner nhẹ "Không nghe rõ" → chỉ hiện [Nói lại] · [Chấm tay] · [Skip]. Không auto-Again.
5. Người dùng giải quyết → thẻ commit đúng 1 lần → next.

**Kết thúc:** tất cả thẻ Tier 4 xử lý xong → `speaking_tier_complete(cards_count)` → màn complete session.

**Thẻ nào vào Tier 4:** tất cả thẻ đã đi qua các tier ôn trong phiên (cả **new** lẫn review), TRỪ thẻ mà surface language không hỗ trợ STT (vd thẻ tiếng khác) → bỏ qua Tier 4, chấm theo tín hiệu tier trước.

---

## 6. Kiến trúc

### 6.1 REUSE (không viết mới)
| Thành phần | Dùng cho |
|---|---|
| `VoiceInputService` | STT ja-JP/zh-CN/vi-VN, permission, partial/final, cancel |
| `TtsService.speakWord` / `speakAndWait` | Phát âm mẫu |
| `srs_rating_engine` / `updateSrsState` | Chấm SRS (Good/Again) |
| `getTierQueue` | Nguồn thẻ để dựng hàng đợi Tier 4 |
| `review_tier_typed.dart` (pattern) | Khung widget tier gần nhất để clone layout/flow |
| `AppColors/AppTypography/AppSpacing/AppRadius` | Design tokens (bắt buộc) |
| `AnalyticsService` + `ConsentService` | Event (chỉ fire nếu consent) |

### 6.2 NEW
- `lib/features/review/review_tier_speaking.dart` — widget Tier 4 (clone pattern typed).
- `SpeakingMatcher` (util, `lib/features/review/speaking_matcher.dart`) — normalize + match, pure function, unit-testable.
- Mở rộng `VoiceInputService`: **KHÔNG bắt buộc** expose confidence ở v1 (dữ kiện #2 — chưa có). Match dựa trên **text final** + reading. Nếu về sau expose confidence → dùng như tie-breaker (Open Q).
- (Tuỳ chọn, §6.4) `ReadingResolver` — lấy furigana/pinyin qua eUp API khi thẻ thiếu reading.

### 6.3 CHỖ GẮN — KHÔNG double-mutate (ràng buộc chính, dữ kiện #3)

**Vấn đề:** session hiện **mutate SRS per-card ngay khi thẻ qua mỗi tier**. Nếu Tier 4 gọi `updateSrsState` lần nữa → thẻ bị chấm 2 lần/phiên → phá lịch FSRS.

**Phương án đã chọn — "Deferred commit cho thẻ đi vào Tier 4" (ít phá session nhất):**

Nguyên tắc: **mỗi thẻ chỉ được `updateSrsState` đúng 1 lần trong cả phiên.** Tier 4 không thêm lần chấm thứ 2 — nó **thay** lần chấm cuối bằng cách hoãn commit của những thẻ sẽ vào Tier 4.

Cơ chế tối thiểu (ít đụng code ổn định):
1. Thêm cờ session `speakingEnabled` + tập `speakingQueue` = thẻ dự kiến vào Tier 4 (biết được ngay khi dựng session từ `getTierQueue`).
2. Với thẻ **thuộc `speakingQueue`**: ở các tier trước, **thu tín hiệu rating vào memory (`pendingRating[cardId]`) nhưng KHÔNG gọi `updateSrsState`** (defer). Với thẻ **không** vào Tier 4: giữ nguyên hành vi hiện tại (commit tại tier như cũ — zero regression).
3. Ở **Tier 4**, kết quả nói **ghi đè/kết hợp** `pendingRating`:
   - match / self_confirmed → **Good**.
   - mismatch + self-rate Again → **Again**.
   - stt_failed + skip → dùng `pendingRating` đã thu (fallback về rating tier trước) — **không** downgrade oan.
4. Khi thẻ rời Tier 4 → gọi `updateSrsState` **đúng 1 lần** với rating cuối. Skip cả tier → flush toàn bộ `pendingRating` (commit theo tín hiệu tier trước, đúng 1 lần).

**Vì sao chọn phương án này:**
- Chỉ đổi hành vi commit cho **subset thẻ vào Tier 4**; thẻ ngoài Tier 4 chạy y hệt cũ → giảm blast radius.
- Không cần refactor toàn bộ engine sang "expose-only mọi tier" (phương án đổi lớn, rủi ro regression cao — loại).
- Đảm bảo invariant "1 thẻ = 1 commit/phiên" — testable bằng assert (§7).

**Invariant bắt buộc (assert dev-build):** trong 1 phiên, mỗi `cardId` gọi `updateSrsState` **≤ 1 lần**. Vi phạm → assert fail (fail-fast như convention Panji).

### 6.4 Match algorithm (nới lỏng) — `SpeakingMatcher`

Input: `spoken` (STT final), `target.surface`, `target.reading?` (nếu có).

Bước:
1. **Normalize** cả 2 phía: bỏ khoảng trắng, dấu câu, lowercase (latin); với JA — chuẩn hoá **katakana→hiragana**; với ZH — bỏ thanh điệu latin nếu STT trả pinyin.
2. **So nhiều lớp, match nếu bất kỳ lớp nào đạt:**
   - `spoken == surface` (exact surface — hiếm với JA Kanji vì STT trả kana).
   - `spoken == reading` (kana/pinyin) — **lớp chính cho JA/ZH**.
   - `contains`: surface/reading chứa spoken hoặc ngược lại (bắt trường hợp STT thêm/thiếu okurigana).
   - **Levenshtein** normalized ≤ ngưỡng: `dist / maxLen ≤ 0.25` (từ ≤4 âm tiết → cho lệch 1 ký tự).
3. Không lớp nào đạt → **mismatch** (KHÔNG auto-Again; xuống nhánh self-rate).

**GAP reading (dữ kiện #1) — `DeckCard` không có reading:**
- `ReviewCardFaces.fromCard` chế `reading` từ `card.note` → **không tin được** để làm khoá match.
- **Đề xuất v1:** với thẻ JA/ZH thiếu reading đáng tin → gọi **eUp furigana/pinyin API (đã có)** on-demand (chỉ cho thẻ đang ở Tier 4, cache trong session) để lấy reading làm khoá match. Nếu API fail/thiếu → **fallback: match lỏng bằng surface + Levenshtein, và nghiêng về self-rate** (không auto-Again cho JA-Kanji khi không có reading). Không migrate schema ở v1.

### 6.5 Safeguard auto-grade (rủi ro #1)
| Tình huống | Xử lý |
|---|---|
| STT empty / timeout / permission-denied | **KHÔNG auto-Again.** self-rate hoặc skip. `result: stt_failed` |
| Mismatch | Không tự next, không tự Again. Hiện [Nghe mẫu][Nói lại][Tôi nói đúng][Chấm tay] |
| "Tôi nói đúng" (override) | Chấm Good, `result: self_confirmed` |
| Match | Chấm Good, `result: match` |
| JA-Kanji không có reading tin cậy | Match lỏng + nghiêng self-rate, không phạt oan |

---

## 7. Acceptance Criteria (testable)

- [ ] **AC1 (double-mutate):** Chạy phiên có Tier 4; assert mỗi cardId gọi `updateSrsState` ≤ 1 lần. Unit/integration test đếm số lần commit per card = 1.
- [ ] **AC2 (no auto-Again on fail):** Mock STT trả empty → thẻ KHÔNG chuyển sang Again tự động; UI hiện self-rate; event `stt_failed` fire.
- [ ] **AC3 (match → Good):** Mock STT trả reading đúng → badge match, thẻ commit Good đúng 1 lần.
- [ ] **AC4 (override):** Mismatch → bấm "Tôi nói đúng" → commit Good, event `self_confirmed`.
- [ ] **AC5 (skip tier):** Skip Tier 4 → mọi thẻ speakingQueue commit đúng 1 lần theo pendingRating; không thẻ nào bị bỏ chưa chấm.
- [ ] **AC6 (thẻ new):** Thẻ new đi qua học → xuất hiện ở Tier 4 → commit lần đầu tại Tier 4.
- [ ] **AC7 (matcher unit):** `SpeakingMatcher` test bảng: katakana↔hiragana, contains okurigana, Levenshtein ≤0.25, pinyin no-tone. Pass toàn bộ.
- [ ] **AC8 (no text log):** Grep source — không có analytics/log nào chứa STT text hay target text.
- [ ] **AC9 (i18n):** `./scripts/check_i18n.sh` pass; đủ key ×18 locale.
- [ ] **AC10 (tokens):** Không hardcode Color/TextStyle/EdgeInsets trong widget mới (design token check).
- [ ] **AC11 (consent):** Không consent → không fire event; feature vẫn chạy.

---

## 8. Analytics (snake_case, có call-site, KHÔNG log text user)

| Event | Params | Call-site |
|---|---|---|
| `speaking_tier_start` | — | Vào Tier 4 (sau break3) |
| `speaking_card_attempt` | `result: match \| mismatch \| self_confirmed \| stt_failed` | Mỗi thẻ khi có kết quả cuối |
| `speaking_replay` | — | Bấm nghe mẫu (TTS) |
| `speaking_self_rate` | `rating: again \| good` | Người dùng chấm tay |
| `speaking_tier_complete` | `cards_count: int` | Rời Tier 4 → complete |

**Cấm:** không đưa STT string, target string, reading vào bất kỳ param nào. Chỉ enum + count. Fire qua `AnalyticsService.logXxx()` và gated bởi `ConsentService`.

---

## 9. i18n — key mới ×18 locale (gợi ý VI)

| Key | VI |
|---|---|
| `speakingTierTitle` | "Luyện nói" |
| `speakingTierIntro` | "Nói to các từ vừa học" |
| `speakingTapToSpeak` | "Chạm để nói" |
| `speakingListening` | "Đang nghe…" |
| `speakingMatch` | "Chuẩn!" |
| `speakingMismatch` | "Chưa khớp" |
| `speakingNotHeard` | "Không nghe rõ" |
| `speakingPlaySample` | "Nghe mẫu" |
| `speakingRetry` | "Nói lại" |
| `speakingISaidItRight` | "Tôi nói đúng" |
| `speakingRateManually` | "Tự chấm" |
| `speakingSkipCard` | "Bỏ qua từ này" |
| `speakingSkipTier` | "Bỏ qua luyện nói" |
| `speakingPermissionNeeded` | "Cần quyền micro để luyện nói" |
| `speakingTierComplete` | "Xong luyện nói" |

Tất cả qua `AppStrings`, thêm vào `strings_*.dart` cho `en, vi, ja, ko, zh, id, th, pt, es, ms, fil, ru, de, fr, hi, ar, tr, mn`.

---

## 10. Out of Scope (v1)

- Phoneme/ngữ điệu scoring.
- Nói câu/hội thoại.
- Lưu/upload audio.
- Reading column migration cho `DeckCard`.
- STT cho locale ngoài ja/zh/vi.
- Confidence-based grading (chờ `VoiceInputService` expose).

---

## 11. Blockers / Dependencies

| Dep | Loại | Rủi ro | Ghi chú |
|---|---|---|---|
| STT ja-JP / zh-CN trên **device thật** | Hard | Med | Simulator STT không tin cậy — bắt buộc test iOS + Android device thật (Evidence Collector) |
| **Reading gap** (`DeckCard` thiếu reading) | Hard | High | Quyết dùng eUp furigana/pinyin API on-demand; nếu API không sẵn cho batch → nghiêng self-rate JA-Kanji |
| `VoiceInputService` không có confidence/alternates | Soft | Low | v1 không cần; match bằng text + reading |
| Permission micro (iOS `NSMicrophoneUsageDescription` + speech) | Hard | Med | Kiểm Info.plist / AndroidManifest có mô tả đúng |

---

## 12. Open Questions — ✅ ĐÃ CHỐT (founder, 2026-08-12)

1. **Tier 4 áp bao nhiêu thẻ?** → ✅ **Cap 10 thẻ đầu** (`speakingQueue` lấy 10 thẻ đầu của phiên); còn lại commit-tại-tier như cũ. Giữ phiên ≤~15 phút.
2. **eUp furigana/pinyin rate-limit/cost?** → ⏳ Em (eng) **verify khi build**; mặc định cache reading trong phiên, chỉ gọi cho thẻ JA-Kanji thiếu reading.
3. **Ngưỡng Levenshtein?** → ✅ **Ship 0.25, tinh chỉnh qua analytics** (`speaking_card_attempt.result`). Không hardcode sâu.
4. **Thẻ new nói trước/sau đáp án?** → ✅ **SAU** (xem từ + reading + nghe mẫu trước, rồi nhắc lại) — bước sản sinh có support, tránh nản.
5. **Confidence từ STT?** → ✅ v1 bỏ qua; nếu false-match cao (đo analytics) → mở rộng `VoiceInputService` ở v2.

---

## 13. Build sequence

Theo `/new-version` (data → screen → entry → i18n → analytics → test):
1. **Session engine:** thêm `speakingQueue` + `pendingRating` defer-commit; assert invariant 1-commit/card. Unit test double-mutate (AC1, AC5).
2. **`SpeakingMatcher`** pure util + unit test bảng (AC7).
3. **`ReadingResolver`** (eUp API on-demand + cache) — sau khi xác nhận Open Q2.
4. **`review_tier_speaking.dart`** widget (clone typed pattern), design tokens.
5. **Wire STT/TTS** vào widget; safeguard fail/permission (AC2).
6. **i18n** 15 key ×18 locale → `check_i18n.sh` pass (AC9).
7. **Analytics** 5 event + ConsentService gate (AC8, AC11).
8. **Test sim** flow → **test device thật** ja/zh (Evidence Collector).
9. code-reviewer (hard gate) → build all → cập nhật AGENTS.md.

Agent sequence: Product Manager → retention-skill-app → ui-designer → flutter-expert → code-reviewer → Evidence Collector → deployment-engineer.
