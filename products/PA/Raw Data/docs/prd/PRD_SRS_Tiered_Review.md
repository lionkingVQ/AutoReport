# PRD: SRS Tiered Review — 3 Question Types by State

**Status:** v1.2 Approved · **v1.3 Approved (PO Q6–Q9 locked)** | **Version:** 1.6 | **Date:** 2026-06-18  
**Depends on:** SRS Review v2 (FSRS-4.5, shipped v1.1.0) + v1.2 Tiered Review  
**Target version:** v1.2.0 (shipped scope) → **v1.3.0** (session history + resume)

---

## 1. Problem Statement

SRS v2 dùng **Flashcard + self-grade** cho mọi `srs_state`. User có thể chọn Easy/Good dù chưa nhớ → FSRS schedule interval dài → retention ảo, NSM `total_cards_reviewed` không phản ánh nhớ thật.

**Cost of not solving:** User “ôn xong” nhưng không nhớ → churn sau D7. Đây là gap cốt lõi của retention loop.

**Giải pháp:** Gắn **question type** theo 3 cấp SRS. Cấp cao hơn yêu cầu recall có verify; fail → demote về cấp dưới (theo rule FSRS hiện có); pass → promote (theo rule FSRS hiện có). Session đi **tuần tự** qua 3 cấp với break giữa mỗi cấp.

**Gap v1.2 (→ v1.3):** Lobby empty chỉ có **thống kê gộp** (`daily_stats`). User không xem lại **từng phiên ôn**, không **tiếp tục** phiên dở (mới xong 1/3 tier), và không có rule khi **thêm từ mới** vào deck lúc đang ôn.

---

## 2. Tier Model

### 2.1 Mapping: SRS state ↔ Tier ↔ Question type

| Tier | Tên UI | `srs_state` gồm | Question type | Verify? |
|------|--------|-----------------|---------------|---------|
| **1** | New | `new` | **Flashcard** (flip + self-grade) | Không — giới thiệu từ mới |
| **2** | Learning | `learning`, `relearning` | **MCQ** (4 options, 1 đúng) | Có — chọn đáp án |
| **3** | Review | `review` | **Typed Recall** (gõ đáp án) | Có — so khớp chuỗi |

> `relearning` dùng Tier 2 (MCQ), không tách tier riêng.

### 2.2 Pass / Fail → SRS rating (giữ rule v2)

FSRS state machine **không đổi**. Chỉ thay nguồn rating:

| Tier | Pass (auto) | Fail (auto) | Ghi chú |
|------|-------------|-------------|---------|
| **1 Flashcard** | User tap **Good** hoặc **Easy** | User tap **Again** hoặc **Hard** | Giữ 4 nút + interval preview như v2 |
| **2 MCQ** | Chọn đúng → **Good** | Chọn sai → **Again** | Không hiện 4 nút; feedback đúng/sai (§4.5) |
| **3 Typed** | Gõ đúng (normalized loose) → **Good** | Gõ sai / submit rỗng → **Again** | Binary only; feedback đúng/sai (§4.5) |

**Demote / promote giữa tier** = side effect của rating hiện có:

```
Tier 3 Review — Typed fail (Again)
  → srs_state = relearning  → lần sau Tier 2 MCQ

Tier 2 Learning — MCQ fail (Again)
  → restart learning step 1m  → vẫn Tier 2

Tier 2 Learning — MCQ pass (Good) × đủ step
  → graduate → srs_state = review  → lần sau Tier 3

Tier 1 New — Flashcard Easy
  → skip learning → srs_state = review  → lần sau Tier 3

Tier 1 New — Flashcard Good/Hard
  → srs_state = learning  → lần sau Tier 2
```

Không thêm state mới. Không demote `learning` → `new` (khác v2 hiện tại — giữ nguyên).

### 2.3 Session flow (tuần tự 3 cấp)

```mermaid
flowchart TD
    A[Review Tab — Lobby] --> B{CTA Bắt đầu}
    B --> C{Tier 1: new > 0?}
    C -->|Có| D[Flashcard session]
    C -->|Không| E{Tier 2: learning+relearning > 0?}
    D --> F[Tier 1 Break — stats + Tiếp tục]
    F --> E
    E -->|Có| G[MCQ session]
    E -->|Không| H{Tier 3: review > 0?}
    G --> I[Tier 2 Break — stats + Tiếp tục]
    I --> H
    H -->|Có| J[Typed Recall session]
    H -->|Không| K[Session Complete]
    J --> L[Tier 3 Break / Final summary]
    L --> K
```

- **Skip tự động:** Tier count = 0 → không hiện break, nhảy tier tiếp.
- **Intra-tier re-queue:** Card `learning`/`relearning` fail/success vẫn re-queue cuối tier queue như v2 (trong cùng tier session).
- **Daily limits:** Giữ 20 new / 200 review — áp dụng khi build queue mỗi tier (reuse `getSessionQueue` logic, filter theo state).
- **Study language isolation (PO Q4):** Session chỉ gồm card thuộc **cặp ngôn ngữ đang học** (`translateLangPairProvider` — `ja↔vi` hoặc `zh↔vi`). Không trộn JA và ZH trong cùng session; queue query, distractor pool, default data đều filter theo foreign lang (`ja` hoặc `zh`).

---

## 3. User Stories

**Story 1 — Lobby:** Mở Review tab, thấy 3 số liệu tier (New / Learning / Review) + tổng due + CTA **Bắt đầu**.

**Story 2 — Tier 1:** User ôn từ mới bằng flashcard, tự grade 4 nút, quen mặt từ trước khi vào MCQ.

**Story 3 — Tier 2:** User chọn đáp án đúng trong 4 options; sai thì thấy đáp án đúng + card quay lại queue tier.

**Story 4 — Tier 3:** User gõ nghĩa tiếng Việt (hoặc từ nước ngoài tùy hướng card); app chấm đúng/sai khách quan.

**Story 5 — Break:** Sau mỗi tier (có card), màn break: thống kê kết quả + **message động viên** theo performance, nút **Tiếp tục** / **Thoát**.

**Story 6 — Skip:** User chỉ có review due → bỏ qua Tier 1 & 2, vào thẳng Typed.

**Story 7 — Fail demote:** User fail typed ở Tier 3 → card về relearning → lần session sau gặp ở Tier 2 MCQ.

**Story 8 — Lịch sử phiên (v1.3):** Khi không còn due, user xem danh sách **Ôn tập {ngày}** — mỗi lần bấm Bắt đầu/Tiếp tục tạo hoặc cập nhật một mục. Tap mục → xem thống kê từng tier + danh sách từng từ đã ôn trong phiên đó.

**Story 9 — Tiếp tục phiên dở (v1.3):** User chỉ xong Tier 1 rồi Thoát ở Break → lần sau lobby hiện **Tiếp tục phiên** (không mất Tier 1 đã ôn). Resume vào tier kế (Tier 2 hoặc skip nếu count = 0).

**Story 10 — Từ mới khi đang ôn (v1.3):** User save thêm card vào deck khi phiên `in_progress` → từ mới **không chen** giữa tier đang chạy; được tính vào queue khi **resume / tier boundary / phiên mới**.

---

## 4. UI Spec

### 4.1 Lobby (thay empty/active trực tiếp khi chưa start)

| Element | Mô tả |
|---------|--------|
| 3 stat chips | **New: N** / **Learning: L** / **Review: R** — số card due trong tier hôm nay (respect daily limit) |
| Tổng | `N + L + R` (hoặc label “X thẻ hôm nay”) |
| CTA primary | **Bắt đầu** — disabled khi tổng = 0 |
| Empty | Tổng = 0 → giữ empty state v2 (“Nothing due today”) |

Design: `AppColors.surface` chips trên `AppColors.background`, typography tokens, không shadow.

### 4.2 Tier session header

- Tier label: `srs_tier_new` / `srs_tier_learning` / `srs_tier_review`
- Progress: `done / tierTotal` + linear indicator
- Live counts trong tier (optional, reuse v2 header pattern)

### 4.3 Tier 1 — Flashcard

Reuse `FlashCard` + 4 rating buttons + interval preview từ `review_screen.dart` v2. Không đổi UX.

### 4.4 Tier 2 — MCQ

| Element | Mô tả |
|---------|--------|
| Prompt | Foreign word (+ reading từ `note` nếu có) — hỏi nghĩa VI |
| 4 options | `QuizOptionCard` — 1 correct + 3 distractors |
| On correct | Green flash → auto Good → next card |
| On wrong | Red flash + highlight correct → auto Again → re-queue |
| Distractors | (1) Pool deck cùng **study foreign lang** (`ja` hoặc `zh`, không lẫn); (2) thiếu → fill từ **default distractor data** (§5.2); shuffle 3 sai + 1 đúng |

Hướng card `vi→ja/zh`: prompt = VI, options = foreign words (4 kanji/hanzi). Distractor default data **tách file JA / ZH**.

### 4.5 Tier 3 — Typed Recall

| Element | Mô tả |
|---------|--------|
| Prompt | Foreign word (+ reading) |
| Input | `TextField` — autofocus, submit button + keyboard action |
| Hint | Optional “Nhập nghĩa tiếng Việt” (i18n) |
| On correct | Success state → auto Good |
| On wrong | **Answer feedback panel** (§4.5) → auto Again → re-queue |
| Normalize | **Loose VI** (PO Q1): trim, NFKC, lowercase, **bỏ dấu** cả expected & actual → mọi biến thể không dấu đều pass; **không** log raw input analytics |

### 4.5 Answer feedback (Tier 2 & 3 — PO Q2)

Khi user **sai** (MCQ chọn wrong / Typed mismatch), hiện panel trước khi sang card tiếp:

| Row | Nội dung |
|-----|----------|
| **Bạn trả lời** | Option đã chọn (MCQ) hoặc text user gõ (Typed) — style `AppColors.error` |
| **Đáp án đúng** | Correct option / expected string **có dấu đầy đủ** (VI) — style `AppColors.success` |
| CTA | **Tiếp tục** (primary) — dismiss panel, apply Again, next card |

- Không fuzzy / Hard — binary pass/fail only.
- MCQ: highlight option user chọn (wrong) vs option correct.
- Typed: 2 dòng rõ ràng; không diff từng ký tự v1.2 (defer character-level diff).

### 4.6 Tier Break screen

Layout (scrollable, `AppColors.surface` cards trên `AppColors.background`):

1. **Title** — `Hoàn thành {tier}` (New / Learning / Review)
2. **Motivation card** — emoji + message tùy kết quả (§4.6.1)
3. **Stats card** — số đã ôn + breakdown theo tier (§4.6.2) + thời gian
4. **Per-word card** (Tier 2 only) — kết quả từng từ + phân loại (§4.6.3)
5. **CTA primary** — **Tiếp tục** → tier kế hoặc session complete
5. **CTA secondary** — **Thoát** → lobby (PO Q5)

| Field | Tier 1 (New) | Tier 2 (Learning) | Tier 3 (Review) |
|-------|--------------|-------------------|-----------------|
| Cards done | ✓ | ✓ | ✓ |
| Motivation message | ✓ (theo self-grade) | ✓ (theo accuracy) | ✓ (theo accuracy) |
| Again / Hard / Good / Easy grid | ✓ 2×2, màu nút rating | — | — |
| Accuracy % | — | ✓ `{correct/done}%` | ✓ |
| Correct / Wrong pills | — | ✓ | ✓ |
| Per-word breakdown | — | ✓ §4.6.3 | ✓ §4.6.4 |
| Time | ✓ | ✓ | ✓ |

#### 4.6.1 Motivational messages (retention)

Mục tiêu: phản hồi **cụ thể theo kết quả** — khen khi nhớ tốt, normalize khi Again nhiều, không shame.

**Tier 1 — chọn message theo self-grade counts** (`again`, `hard`, `good`, `easy`; priority top → bottom):

| Điều kiện | Emoji | Message key (i18n) |
|-----------|-------|-------------------|
| `again == done` (100% Again) | 🌱 | `srs_tier_break_msg_t1_all_again` |
| `easy == done` (100% Easy) | 🌟 | `srs_tier_break_msg_t1_all_easy` |
| `again >= 50% done` | 💪 | `srs_tier_break_msg_t1_needs_work` |
| `easy >= 50% done` && `again == 0` | 🎯 | `srs_tier_break_msg_t1_excellent` |
| `good + easy == done` && `again == 0` | ✨ | `srs_tier_break_msg_t1_great` |
| `again > 0` hoặc `hard >= 30% done` | 📚 | `srs_tier_break_msg_t1_mixed` |
| default | 👍 | `srs_tier_break_msg_t1_good` |

**Tier 2 & 3 — chọn message theo accuracy** (`correct / done`):

| Điều kiện | Emoji | Message key |
|-----------|-------|-------------|
| `correct == done` (100%) | 🏆 | `srs_tier_break_msg_t2_perfect` |
| `accuracy >= 80%` | ⭐ | `srs_tier_break_msg_t2_great` |
| `accuracy >= 50%` | 👍 | `srs_tier_break_msg_t2_good` |
| `< 50%` | 💪 | `srs_tier_break_msg_t2_keep_going` |

Implementation: `lib/features/review/review_tier_break_message.dart` — pure function từ `TierBreakSnapshot`.

#### 4.6.2 Tier 1 rating breakdown UI

- Section title: `srs_tier_break_rating_title`
- Grid 2×2, reuse label + màu từ flashcard rating buttons:
  - **Again** — `AppColors.error`
  - **Hard** — `AppColors.warning`
  - **Good** — `AppColors.success`
  - **Easy** — `AppColors.accent`
- Mỗi cell: số lượng (bold) + label; background tint 10% opacity, border 35%.

#### 4.6.3 Tier 2 per-word breakdown (Learning break)

Mục tiêu: user biết **từng từ** performance — không chỉ tổng đúng/sai.

**Tracking** (trong `ActiveTierState.wordStats`, accumulate mỗi MCQ attempt):

| Field | Mô tả |
|-------|--------|
| `word` | Prompt surface (JA/ZH/VI từ `ReviewCardFaces`) |
| `reading` | `note` nếu có (furigana/pinyin) |
| `attempts` / `correct` / `wrong` | Số lần hỏi trong tier session (re-queue tính thêm attempt) |
| `hadRestart` | `true` nếu có ≥1 lần **Again** (reset learning step 0) |
| `graduated` | `true` khi card promote `srs_state = review` trong session |

**Phân loại hiển thị:**

| Nhóm | Điều kiện | Badge |
|------|-----------|-------|
| **Đã thuộc** | `graduated && wrong == 0` | `Lên cấp` |
| **Cần học lại** | `hadRestart \|\| wrong > 0` | `Học lại từ đầu` nếu `hadRestart`; else `Lên cấp sau khi ôn` |

Mỗi row: word + reading + `{correct}/{attempts} đúng ({pct}%)` + badge màu.

Sort: nhóm Cần học lại trước (accuracy thấp → cao); Đã thuộc theo alphabet.

Implementation: `TierWordStat` trong `srs_tier_session_provider.dart`; UI `_WordBreakdown` trong `review_tier_break.dart`.

#### 4.6.4 Tier 3 per-word breakdown (Review break)

Cùng model `TierWordStat`, accumulate mỗi Typed Recall attempt (tier 3 không re-queue — 1 attempt/card).

**Phân loại:**

| Nhóm | Điều kiện | Badge |
|------|-----------|-------|
| **Nhớ chính xác** | `wrong == 0 && !hadRestart` | `Nhớ đúng` |
| **Chưa nhớ** | `hadRestart` (Again → `relearning`) | `Xuống cấp Đang học` |

Section headers dùng keys riêng: `srs_tier_break_words_mastered_t3` / `srs_tier_break_words_relearn_t3`.

Card fail Tier 3 → demote `review` → `relearning` → lần session sau gặp ở Tier 2 MCQ (PRD §2.2).

**Break persist (PO Q5):** Khi user vào Break (dù Tiếp tục hay Thoát):
1. **Lưu** tier stats vào `daily_stats` (columns mới — §5.4)
2. **Cập nhật** lobby 3-tier counts (invalidate providers / re-query)
3. Card SRS đã rate trong tier → đã persist DB từng card (an toàn khi Thoát)

Final session complete: tổng hợp 3 tier + tổng thời gian + CTA **Xong** (về lobby).

### 4.7 Lobby — thống kê gộp + lịch sử phiên (v1.3)

**Trạng thái A — Còn due:** Giữ lobby hiện tại (3 tier counts + **Bắt đầu**). Nếu có phiên `in_progress` → thêm banner + CTA **Tiếp tục phiên** (§4.9).

**Trạng thái B — Không còn due (`lobbyTotal = 0`):**

| Vùng | Nội dung |
|------|----------|
| Header | 🎉 Nothing due + subtitle (giữ v1.2) |
| Thống kê gộp | Hôm nay / 7 ngày / tiến độ từ vựng (đã ship v1.2) |
| **Lịch sử phiên** | List scroll: mỗi row = 1 `review_sessions` record |

**Row lịch sử — label:**

- Format: `Ôn tập · {dd/MM/yyyy} · {HH:mm}` (local time `started_at`)
- Subtitle: `{status}` + tiers done — ví dụ `Hoàn thành · 3 tier` hoặc `Đang dở · xong Mới`
- Chevron → Session Detail (§4.8)

**Sort:** `started_at DESC`. Filter: `study_foreign_lang` = pair hiện tại (Q4).

**Empty history:** Copy `srs_session_history_empty` — chưa có phiên nào.

### 4.8 Session Detail — drill-down từng phần (v1.3)

Màn full-screen hoặc push route `ReviewSessionDetailScreen.show(sessionId)`.

```
┌─────────────────────────────────────┐
│ Ôn tập 18/06/2026 · 14:32           │
│ Hoàn thành · 12 phút · 24 thẻ       │
├─────────────────────────────────────┤
│ ▼ Mới (Tier 1)          8 thẻ       │  ← expandable
│   Again 1 · Hard 2 · Good 4 · Easy 1│
│   [danh sách từ + rating]           │
├─────────────────────────────────────┤
│ ▼ Đang học (Tier 2)     10 thẻ      │
│   MCQ 80% · [per-word list]         │
├─────────────────────────────────────┤
│ ▶ Ôn tập (Tier 3)       —           │  ← skipped / chưa tới
└─────────────────────────────────────┘
```

| Tier section | Hiển thị khi | Nội dung (reuse break UI components) |
|--------------|--------------|--------------------------------------|
| Tier 1 | `tier1_snapshot` != null | Rating grid §4.6.2 + optional per-card list (rating từng từ) |
| Tier 2 | `tier2_snapshot` != null | Accuracy + per-word §4.6.3 |
| Tier 3 | `tier3_snapshot` != null | Accuracy + per-word §4.6.4 |
| Skipped | snapshot null, tier chưa chạy | `—` hoặc ẩn section |

**Partial session:** Chỉ sections đã hoàn thành có data; header status = `Đang dở · đã xong {tier names}`.

**Read-only:** Không rate lại; chỉ xem lịch sử.

### 4.9 Resume phiên dở + CTA lobby (v1.3)

```mermaid
flowchart TD
    L[Lobby load] --> P{Có in_progress\n cùng study_lang?}
    P -->|Không| N[CTA: Bắt đầu]
    P -->|Có| R[Banner phiên dở\nCTA primary: Tiếp tục phiên]
    R --> C{User chọn}
    C -->|Tiếp tục| RES[Restore session_id\nphase = next after last break]
    C -->|Bắt đầu mới| AB[Abandon cũ → status abandoned\nTạo session mới]
    RES --> T{Tier kế có due?}
    T -->|Có| RUN[Chạy tier với queue fresh từ DB]
    T -->|Không| SKIP[Auto-skip tier\nnhư flow hiện tại]
```

**Định nghĩa `in_progress`:**

| Sự kiện | `review_sessions.status` | `phase_at_pause` |
|---------|--------------------------|------------------|
| Tap **Bắt đầu** | `in_progress` | `tier1` (đang chạy) |
| Đạt Break tier N, user **Thoát** | `in_progress` | `breakN` |
| User **Tiếp tục** từ break | `in_progress` | tier kế |
| Session **Complete** | `completed` | `complete` |
| **Bắt đầu mới** khi còn dở | cũ → `abandoned`; mới → `in_progress` | — |

**Chỉ ôn 1/3 tier:** Ví dụ xong Tier 1, Thoát ở `break1` → resume bỏ qua Tier 1 (đã persist `tier1_snapshot`), vào `_skipToNextTier(1)` logic → Tier 2 nếu có learning due.

**Thoát giữa tier (không phải break) — Q8:**

- Cards đã rate: đã ghi `deck_cards` + `review_session_events` (incremental).
- Không persist queue giữa chừng v1.3 → coi như **checkpoint tại break only**.
- Kill app giữa Tier 2: resume từ `break1` nếu đã qua break1; nếu chưa từng đến break → mất in-tier progress, cards rated vẫn giữ.

### 4.10 Từ mới thêm vào deck khi phiên đang ôn (v1.3)

**Nguyên tắc: không chen queue giữa tier** (tránh đổi `initialTotal` / progress bar giữa chừng).

| Thời điểm | Hành vi |
|-----------|---------|
| **Đang trong tier** (tier1/2/3 active) | Từ mới save vào deck → **không** vào queue hiện tại. Ghi `pending_new_cards` counter trên session (optional banner không hiện để tránh distraction). |
| **Ở Break** hoặc **Resume** | Re-query `getTierQueue` từ DB cho tier kế → từ mới due xuất hiện nếu đủ điều kiện (`new` + daily limit còn). |
| **Lobby có in_progress** | Hiện chip `+{n} từ mới kể từ khi bắt đầu phiên` (so sánh `deck_cards.created_at > session.started_at`). |
| **Bắt đầu mới** | Queue build fresh; mọi từ due hiện tại được tính. |

**Daily limit new:** Từ mới thêm giữa phiên vẫn chịu `20 new/day` — `getTodayNewShownCount()` đã tăng khi Tier 1 rate → từ mới có thể không vào Tier 1 cùng ngày nếu hết quota.

**Đổi study pair khi in_progress:** Phiên gắn `study_foreign_lang`. Đổi JA↔ZH trên Translate tab → lobby pair mới **không** hiện resume phiên cũ (session cũ vẫn `in_progress` cho lang kia, resume khi đổi lại pair).

---

## 5. Technical Notes

### 5.1 State management refactor

```
lib/data/providers/srs_tier_session_provider.dart   ← NEW
  SrsTierSession { phase: lobby|tier1|break1|tier2|...|complete, tierQueues, tierStats }
  Reuse rating logic từ srs_queue_provider.dart — extract _applyRating shared
```

```
lib/features/review/
  review_lobby.dart          ← lobby + stats
  review_tier_flashcard.dart ← Tier 1
  review_tier_mcq.dart       ← Tier 2
  review_tier_typed.dart     ← Tier 3
  review_tier_break.dart     ← break between tiers
  review_screen.dart         ← orchestrator (phase router)
```

### 5.2 MCQ distractor service (PO Q3)

```dart
// lib/data/services/mcq_distractor_service.dart
Future<List<String>> getDistractors({
  required DeckCard card,
  required String studyForeignLang, // 'ja' | 'zh' — never mixed
  required int count, // 3
});
```

**Pool priority (không lẫn JA/ZH):**
1. **Deck pool:** cards cùng `studyForeignLang` (foreign = `ja` hoặc `zh` trên card) AND cùng study pair direction; exclude current card
2. **Default pool (PO Q3-E):** bundled data khi deck thiếu

```
lib/core/constants/mcq_distractors_ja.dart   // ~30–50 VI meanings / JA surfaces
lib/core/constants/mcq_distractors_zh.dart   // ~30–50 VI meanings / ZH surfaces
```

- File tách biệt JA / ZH; **không shared array**
- Khi deck pool + default vẫn < 3 unique → lấy hết default có thể; log `mcq_distractor_pool_low` analytics
- **Không** fallback Flashcard — luôn MCQ với default fill

### 5.3 Typed answer matcher

```dart
// lib/data/services/typed_recall_matcher.dart
bool isCorrect({
  required String expected,
  required String actual,
  required String studyForeignLang, // 'ja' | 'zh'
});
```

**Q1 — Loose VI:** normalize bỏ dấu → `xin chao` == `xin chào` pass.

**Q4 — Study lang isolation:** Matcher chỉ chạy trong session của **một** foreign lang. Card pool đã filter — không có card lang kia trong queue.

| Study pair | Prompt | Expected input |
|------------|--------|----------------|
| `ja↔vi` (foreign=ja) | JA word (+ reading hint) | VI meaning (loose) |
| `ja↔vi` (vi→ja) | VI word | JA surface (NFKC normalize) |
| `zh↔vi` (foreign=zh) | ZH word (+ pinyin hint) | VI meaning (loose) |
| `zh↔vi` (vi→zh) | VI word | ZH surface (NFKC normalize) |

JA và ZH **không dùng chung** matcher config hay default data.

### 5.4 DB / schema

**Migration v3** — thêm columns `daily_stats` (PO Q5 — persist break):

```sql
ALTER TABLE daily_stats ADD COLUMN tier1_done INTEGER NOT NULL DEFAULT 0;
ALTER TABLE daily_stats ADD COLUMN tier2_correct INTEGER NOT NULL DEFAULT 0;
ALTER TABLE daily_stats ADD COLUMN tier2_wrong INTEGER NOT NULL DEFAULT 0;
ALTER TABLE daily_stats ADD COLUMN tier3_correct INTEGER NOT NULL DEFAULT 0;
ALTER TABLE daily_stats ADD COLUMN tier3_wrong INTEGER NOT NULL DEFAULT 0;
```

- Bump khi user **đạt Break** (hoặc Thoát từ Break) — không chờ full session complete
- Lobby có thể hiển thị “hôm nay đã ôn” từ các columns này (optional v1.2)

`getSessionQueue` / `getDueBadgeCount`: thêm param `studyForeignLang: 'ja' | 'zh'` — filter `WHERE (source_lang = ? OR target_lang = ?)` theo pair đang học.

### 5.4.1 Migration v4 — `review_sessions` (v1.3)

```sql
CREATE TABLE review_sessions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  study_foreign_lang TEXT NOT NULL,       -- 'ja' | 'zh'
  started_at TEXT NOT NULL,
  completed_at TEXT,
  status TEXT NOT NULL,                   -- in_progress | completed | abandoned
  phase_at_pause TEXT,                    -- tier1|break1|tier2|break2|tier3|break3|complete
  next_tier INTEGER,                      -- 1|2|3 — tier resume; NULL nếu complete
  lobby_new_at_start INTEGER NOT NULL DEFAULT 0,
  lobby_learning_at_start INTEGER NOT NULL DEFAULT 0,
  lobby_review_at_start INTEGER NOT NULL DEFAULT 0,
  total_reviewed INTEGER NOT NULL DEFAULT 0,
  duration_seconds INTEGER NOT NULL DEFAULT 0,
  tier1_snapshot TEXT,                    -- JSON TierBreakSnapshot + wordStats
  tier2_snapshot TEXT,
  tier3_snapshot TEXT
);

CREATE INDEX idx_review_sessions_lang_started
  ON review_sessions(study_foreign_lang, started_at DESC);

CREATE TABLE review_session_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_id INTEGER NOT NULL,
  tier INTEGER NOT NULL,
  card_id INTEGER NOT NULL,
  word TEXT NOT NULL,
  reading TEXT,
  result TEXT NOT NULL,                   -- again|hard|good|easy|correct|wrong
  user_answer TEXT,                       -- tier 2/3 wrong only; KHÔNG analytics
  correct_answer TEXT,
  event_at TEXT NOT NULL,
  FOREIGN KEY (session_id) REFERENCES review_sessions(id) ON DELETE CASCADE
);

CREATE INDEX idx_review_session_events_session
  ON review_session_events(session_id, tier);
```

**Persist timing:**

| Hook | Ghi DB |
|------|--------|
| `startSession()` / `resumeSession()` | INSERT/UPDATE `review_sessions` |
| Mỗi `_applyAndAdvance` | INSERT `review_session_events` |
| `_finishTier()` | UPDATE `tierN_snapshot` JSON + `phase_at_pause` |
| `_goComplete()` | `status=completed`, `completed_at`, `duration_seconds` |
| `exitToLobby()` từ break | `status=in_progress`, `next_tier` |
| Abandon | `status=abandoned` |

**Giữ `daily_stats`:** Vẫn bump tại break (Q5) — aggregate nhanh cho lobby. `review_sessions` = source of truth cho lịch sử từng phiên.

**Provider refactor:**

```
lib/data/providers/srs_tier_session_provider.dart
  + sessionId: int?
  + loadInProgressSession(studyLang)
  + resumeSession(sessionId)
  + abandonSession(sessionId)

lib/data/services/review_session_persistence.dart   ← NEW
lib/features/review/review_session_history.dart     ← list trong lobby empty
lib/features/review/review_session_detail.dart      ← drill-down
```

### 5.5 Badge

`getDueBadgeCount` unchanged — vẫn review+relearning due + new quota.

### 5.6 Analytics (bắt buộc)

| Event | Params |
|-------|--------|
| `srs_tier_lobby_view` | `new_count`, `learning_count`, `review_count` |
| `srs_tier_session_start` | `tier` (1/2/3), `card_count` |
| `srs_tier_card_answered` | `tier`, `result` (correct/wrong/again/good/easy/...), `auto_rated` (bool) |
| `srs_tier_break_view` | `tier`, `done`, `correct`, `wrong`, `duration_s` |
| `srs_tier_session_complete` | `tier1_done`, `tier2_done`, `tier3_done`, `total_duration_s` |
| `srs_session_history_view` (v1.3) | `session_count`, `has_in_progress` |
| `srs_session_detail_view` (v1.3) | `session_id`, `status`, `tiers_done` |
| `srs_session_resume` (v1.3) | `session_id`, `from_tier` |
| `srs_session_abandon` (v1.3) | `session_id`, `reason` (new_session / user) |
| Giữ v2 | `srs_card_rated`, `srs_session_complete` (fire ở cuối full session) |

---

## 6. Acceptance Criteria

### Lobby
- [ ] Hiển thị 3 tier counts đúng với queue filtered by state + daily limits
- [ ] CTA **Bắt đầu** disabled khi tổng = 0
- [ ] `logSrsTierLobbyView` fired on impression

### Tier sequencing
- [ ] Session đi Tier 1 → Break → Tier 2 → Break → Tier 3 → Complete
- [ ] Tier count = 0 → auto-skip (no break screen for that tier)
- [ ] Intra-tier learning re-queue hoạt động như v2

### Tier 1 Flashcard
- [ ] 4 rating buttons + interval preview unchanged
- [ ] FSRS transitions identical to v2

### Study language isolation
- [ ] Queue chỉ card thuộc `translateLangPairProvider` hiện tại (ja↔vi XOR zh↔vi)
- [ ] MCQ distractor pool + default data không cross-contaminate JA/ZH

### Tier 2 MCQ
- [ ] 4 options, exactly 1 correct; tap wrong → Again + answer feedback panel (§4.5)
- [ ] Tap correct → Good + advance FSRS per v2 learning/relearning rules
- [ ] Distractors: deck pool → default `mcq_distractors_ja/zh.dart` fill

### Tier 3 Typed
- [ ] Submit empty → Again + feedback panel
- [ ] Loose VI match (no diacritics pass) → Good
- [ ] Mismatch → Again + feedback panel (user answer vs correct); review card → relearning
- [ ] Binary only — no fuzzy Hard
- [ ] Không log user-typed text trong analytics/crashlytics

### Break screens (PO Q5)
- [ ] Stats chính xác per tier; persist `daily_stats` tier columns on break
- [ ] Tier 1 break: hiển thị grid Again/Hard/Good/Easy + motivation message đúng rule §4.6.1
- [ ] Tier 2 break: per-word stats §4.6.3 + accuracy % + motivation message §4.6.1
- [ ] Tier 3 break: per-word stats §4.6.4 + accuracy % + motivation message §4.6.1
- [ ] **Tiếp tục** advances phase; **Thoát** returns lobby with updated 3-tier stats
- [ ] Final summary aggregates all tiers

### i18n
- [ ] All new strings × 18 locales; `./scripts/check_i18n.sh` passes

### Design system
- [ ] No hardcoded colors/strings; use `AppColors`, `AppTypography`, `AppStrings`
- [ ] Reuse `QuizOptionCard` for MCQ

### Session history (v1.3)
- [ ] Mỗi phiên ôn persist `review_sessions` + events; list **Ôn tập · date · time** trong lobby empty
- [ ] Session detail: expandable 3 tier sections + snapshot đúng §4.8
- [ ] Partial session (1/3 tier): status `in_progress`, detail chỉ hiện tier đã xong

### Resume (v1.3)
- [ ] Lobby có `in_progress` → CTA **Tiếp tục phiên** + optional **Bắt đầu mới** (abandon)
- [ ] Resume sau `break1` → skip Tier 1, vào Tier 2 với queue fresh
- [ ] Đổi study pair → không resume phiên lang khác

### New cards mid-session (v1.3)
- [ ] Từ save giữa tier → không chen queue; xuất hiện ở tier kế / resume
- [ ] Lobby in_progress hiện chip `+N từ mới` nếu có

---

## 7. Out of Scope

### v1.2 (đã ship / đang ship)

- Per-deck tier session / filtered decks
- User chọn tier riêng lẻ (chỉ full sequential flow)
- TTS audio prompt
- Image/audio cards
- Undo rating
- Fuzzy typed match → Hard
- Character-level diff highlight on typed wrong answer
- Firestore sync SRS after review
- Cloze / sentence production

### v1.3 (defer sau session history core)
- Export/share session report PDF
- Sync `review_sessions` lên Firestore
- Resume giữa chừng **trong** tier (restore queue + card index) — chỉ checkpoint tại Break
- Edit/xóa lịch sử phiên thủ công

---

## 8. Resolved Decisions (PO 2026-06-18)

| # | Decision | PO answer | Implementation |
|---|----------|-----------|----------------|
| **Q1** | Typed VI có dấu? | **B — Loose, pass hết** | Normalize bỏ dấu; mọi biến thể không dấu đều pass; feedback hiện đáp án **có dấu** |
| **Q2** | Gõ gần đúng? | **A — Binary Again** + **feedback rõ đúng/sai** | Không fuzzy/Hard; panel §4.5: “Bạn trả lời” vs “Đáp án đúng” |
| **Q3** | MCQ thiếu distractors? | **E — Default data pool** | `mcq_distractors_ja.dart` + `mcq_distractors_zh.dart`; thiếu thì fill; không fallback Flashcard |
| **Q4** | JA/ZH mixing? | **E — Tách biệt hoàn toàn** | Session theo `translateLangPairProvider`; queue, distractor, default data, matcher config — **không lẫn JA/ZH** |
| **Q5** | Dừng giữa session? | **B — Dừng ở Break** | Break: lưu `daily_stats` tier columns + cập nhật lobby stats; CTA **Thoát** hoặc **Tiếp tục** |

### Resolved — v1.3 (PO 2026-06-18)

| # | Câu hỏi | PO answer | Implementation |
|---|---------|-----------|----------------|
| **Q6** | Một ngày nhiều phiên — list thế nào? | **A — Mỗi phiên = 1 row** | Label `Ôn tập · dd/MM/yyyy · HH:mm`; sort `started_at DESC`; tap → Session Detail trực tiếp |
| **Q7** | Resume phiên dở (vd. xong T1, thoát Break)? | **A — Banner + Tiếp tục / Bắt đầu mới** | 1 `in_progress` / `study_foreign_lang`; primary **Tiếp tục phiên**; secondary abandon → **Bắt đầu mới** |
| **Q8** | Kill app giữa tier (chưa Break)? | **A — Checkpoint tại Break only** | Cards đã rate giữ SRS; in-tier queue/index mất; resume từ last `breakN` nếu có, else không resume |
| **Q9** | Từ mới save khi đang ôn dở? | **A — Freeze mid-tier** | Không chen queue tier đang chạy; merge ở tier kế / resume / phiên mới; chip `+N từ mới` trên lobby in_progress |

---

## 9. Success Metrics

| Metric | Target (4 tuần post-ship) |
|--------|----------------------------|
| Tier 3 completion rate | ≥ 60% sessions có review due |
| Tier 2 wrong rate | 20–40% (quá thấp = distractors quá dễ) |
| D7 retention cohort có ≥1 typed session | +5% vs baseline |
| `cards_again` / `cards_reviewed` ratio | Tăng nhẹ (honest grading) — chấp nhận được |

### v1.3 bổ sung

| Metric | Target |
|--------|--------|
| Session resume rate | ≥ 40% `in_progress` sessions được Tiếp tục trong 24h |
| Session history open rate | ≥ 25% DAU không due mở ≥1 session detail/tuần |
| Partial session completion | ≥ 70% phiên chỉ xong T1 eventually complete T2–T3 trong 48h |

---

## 10. Implementation Sequence (v1.3)

1. **DB v4** — `review_sessions` + `review_session_events` + DAO
2. **Persist hooks** — wire `startSession`, `_applyAndAdvance`, `_finishTier`, `exitToLobby`, `_goComplete`
3. **Resume** — `loadInProgressSession`, lobby CTA Tiếp tục / Bắt đầu mới
4. **History list** — lobby empty §4.7
5. **Session detail** — §4.8 reuse break widgets read-only
6. **New cards chip** — §4.10
7. i18n + analytics + sim QA

---

*Author: Grok · v1.6 — PO Q6–Q9 locked A/A/A/A 2026-06-18*