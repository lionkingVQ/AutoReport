# PRD — Level System (JLPT/HSK-aware · Adaptive · Dual-axis)

**Status**: Draft · **KHÔNG gated** (không phụ thuộc Blocker F) · **Handoff-ready.**
**Author**: Alex (PM)  ·  **Last Updated**: 2026-08-19  ·  **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), ui-designer, retention-skill-app, code-reviewer (hard gate), deployment-engineer
**Roadmap**: **v2.5c — Level System** (ROADMAP.md, dòng "v2.5c"). PRD này consolidate spec chiến lược đó thành dạng implementable. **Release-gated:** giữ marketing version **2.10.4**, chỉ bump build `+N`.

> **Nguồn chân lý code (file:line THẬT — đã verify):**
> - **DB schema = v11** (`lib/data/database/app_database.dart` l.13/l.31). `deck_cards` ĐÃ CÓ: `level INTEGER` (l.270), `is_jlpt INTEGER` (l.271), `sense_count` (l.272), `reading` (l.269), `fsrs_stability REAL` (l.280). ⇒ **band JLPT/HSK per-card đã được cache** (dictionary cache v11, backfill từ Mazii/Hanzii). **Migration v11→v12 (nhẹ, additive)** chỉ để thêm bảng `word_level_cache` (band API cache trên máy — phương án A); state khác dùng KV.
> - **KV settings (no migration):** `setSetting(key, value)` l.1484 + `getSetting(key)` l.1493 + `getAllSettings()` l.1503 trên `AppDatabase.instance`, bảng `user_settings(key,value,updated_at)` l.322. Pattern atomic-increment tham khảo `bumpTranslateCount` l.1511.
> - **Frequency (Trục A):** `FrequencyService.instance.rankOf(word, lang)` l.34 + `frequencyTierForRank(rank)` l.54 (`assets/data/freq_{ja,zh}.txt`, top ~20k, hermitdave/FrequencyWords MIT). `wordFrequencyProvider` + `FrequencyBadge` đã render tier. ⚠️ **Rank-only — CHƯA tag JLPT/HSK.**
> - **JLPT tĩnh fallback:** `staticJlptLevel(word)` l.5 (`lib/core/constants/jlpt_static.dart`) — **chỉ single-kanji**, trả 5(N5)/4(N4)/null. Không phủ từ đa ký tự.
> - **Badge UI:** `LevelBadge(level, isJlpt)` + `levelColor()` (`lib/features/translate/level_badge.dart`) — tái dùng làm nền cho badge "current/next".
> - **Mastery signal:** `FsrsService` (`lib/data/services/fsrs_service.dart`) — `fsrs_stability` là **số ngày** (interval == stability ở desired_retention 0.9, l.113). Mastery gate ≈ `fsrs_stability ≥ 21`. Accuracy: `daily_stats.tier2_correct/wrong + tier3_correct/wrong` (l.304-307), đã tổng hợp trong `getReviewStudyHistory` l.1266.
> - **Onboarding:** `lib/features/onboarding/onboarding_screen.dart` (3 step: welcome → … → `first_value_screen.dart`). **XÁC NHẬN: hiện KHÔNG có bước chọn level → đây là net-new.**
> - **RemoteConfig:** `lib/core/analytics/remote_config_service.dart` — thêm key vào `_defaults` (l.26) + typed getter (l.109). Đã có `onboarding_variant`, pattern rõ ràng.
> - **Study lang:** cặp ngôn ngữ học resolve qua `srs_study_lang.dart` (`studyPairSql`) — dùng để chọn scale (JA→JLPT, ZH→HSK).

---

## 1. Problem / JTBD

Panji hiện **không biết trình độ user**. Mọi từ tra/lưu đều "phẳng" — không phân biệt N5 với N1, HSK1 với HSK6. Hệ quả:
1. **Không có flow-zone.** User N3 bị dội từ N1 (nản) hoặc lặp từ N5 (chán). Không ai đưa họ vào **i+1** (Krashen: vùng "hơi khó hơn hiện tại một bậc" — nơi học tối ưu).
2. **Vách N3→N2 giết phễu.** JLPT: ngưỡng đậu nhảy **95→120/180** giữa N3 và N2; **N2+N1 chỉ ~12% ứng viên**. Phễu người học chết đúng khúc này — không có cột mốc/phần thưởng nào giúp họ vượt.
3. **"Lên level quá lâu"** (than phiền chung của Bunpro/WaniKani/Duolingo/Renshuu). Trình độ thật (proficiency) tăng chậm và honest; nếu chỉ có 1 trục thì user không thấy tiến bộ hằng ngày → rời bỏ.

> **JTBD:** "Tôi đang ở tầm N3 (hoặc HSK3). Tôi muốn Panji biết điều đó, ưu tiên đúng những từ **vừa tầm + hơi khó hơn một bậc** cho tôi, cho tôi thấy mình đang tiến gần level tiếp theo, và **ăn mừng đúng lúc tôi sẵn sàng bước lên** — để tôi không nản giữa chừng và không giậm chân tại chỗ."

**Positioning:** RETENTION lever (không chỉ tính năng học). **KHÔNG gated** — data band đã có sẵn trong `deck_cards.level`/`is_jlpt` (v11) + frequency 20k + FSRS. Lợi cho **cả** core Việt (học JA/ZH) **và** segment Đài (nền cho Kanji-Delta level-aware khi ja↔zh unlock).

---

## 2. Goals & North Star

Feature này là **đòn bẩy retention** — đóng khung theo 3 nguyên lý:
- **Flow-zone i+1 (Krashen):** filter/highlight đưa user vào vùng "current + next band", không quá dễ/quá khó.
- **Variable-reward (Hooked):** khoảnh khắc **mở khoá level tiếp** (đặc biệt N3→N2) là phần thưởng biến thiên — không cày là ra, mà đến khi 3 tín hiệu data hội tụ.
- **Vách N3→N2:** hệ thống nhìn thấy vách này và chủ động đẩy user qua bằng gợi ý + XP momentum.

**NSM:** *số-từ-học* ↑ **(trong đúng band)** + *sessions/week* ↑. **Counter (guardrail): retention** — XP không được thổi phồng giả tạo (xem §6 anti-grind) và không được hiển thị như trình độ.

| Goal | Metric | Baseline | Target | Window |
|------|--------|----------|--------|--------|
| User khai báo level | % new user hoàn tất bước chọn level onboarding | 0 (mới) | ≥ 70% | 60d |
| Học đúng band (i+1) | % card mới lưu nằm trong current∪next band | đo lúc launch | ≥ 60% | 90d |
| Momentum lên level | % user đủ 3 tín hiệu nhận `level_suggestion_shown` → accepted | 0 | ≥ 40% accept | 90d |
| Vượt vách N3→N2 | # user `level_changed` N3→N2 / cohort N3 | 0 | tăng dần | 120d |
| **Guardrail — retention** | D7 return của user có level vs không | hiện tại | **≥ ngang, không tệ hơn** | liên tục |
| **Guardrail — anti-grind** | Tương quan Level XP ↔ mastery thật (fsrs_stability) | — | **dương, không phân kỳ** | liên tục |

---

## 3. Scope

**IN (v2.5c — founder chốt FULL scope 2026-08-19):**
- **Lớp 1 — Self-report onboarding (net-new):** 1 step chọn scale (JLPT N5–N1 / HSK 1–6) → lưu KV. **Skippable → tự đánh giá level trong app** (không ép first-run; entry Settings/Profile).
- **Lớp 2 — Filter/Highlight i+1:** badge "current band" + "next band" (i+1) trên word row / word detail / deck vocab-list. Band từ `deck_cards.level`/API level; **làm mịn frequency** ở band nhiễu (N3).
- **Lớp 3 — Adaptive suggestion:** 3 tín hiệu → gợi ý mở next band (KHÔNG tự đổi/hạ; hysteresis + cooldown; gate `level_adaptive_enabled` — bật khi đủ FSRS data).
- **Lớp 4 — Dual axis + Danh hiệu Khoa Cử:** Trục A frequency sub-tier; **Trục B = Level XP + thang 15 bậc danh hiệu** (童生→狀元, anti-grind, tách khỏi proficiency). Thiết kế CHỐT (§5.4).
- **Lớp 5 — Profile "Danh hiệu & Trình độ" (net-new):** vào từ nút cá nhân → hiển thị đầy đủ trình độ + danh hiệu + **thang 15 bậc có giải thích chi tiết từng bậc cho user đọc** (§5.5).

**OUT:** xem §11.

---

## 4. Data model — band, scale, difficulty score

### 4.1 Scale & working level (KV)
| KV key (`user_settings`) | Giá trị | Ý nghĩa |
|---|---|---|
| `working_level_jlpt` | `"5".."1"` (N5..N1) | Level JA. **N5 = dễ nhất** (số lớn hơn = dễ hơn). |
| `working_level_hsk` | `"1".."6"` | Level ZH. **HSK1 = dễ nhất** (số nhỏ hơn = dễ hơn). |
| `level_onboarding_done` | `"1"` | Đã qua bước onboarding (không reshow). |
| `level_xp` | int (chuỗi) | Level XP tích luỹ (Trục B). Atomic-increment kiểu `bumpTranslateCount`. |
| `level_suggestion_streak` | int | Số phiên đủ tín hiệu (hysteresis). |
| `level_last_suggestion_at` | ISO date | Cooldown 14d. |

> **Ordinal chuẩn hoá:** JLPT và HSK ngược chiều số. `LevelService` map sang **difficulty ordinal 0..N** (0 = dễ nhất) để so "current / next / beyond" thống nhất. Native label (N3 / HSK3) chỉ dùng để hiển thị.

### 4.2 Band của 1 từ — **PHƯƠNG ÁN A + CACHE (founder chốt 2026-08-19)**
Band lấy từ **API rồi cache persistent trên máy** (0 asset, 0 license). Thứ tự ưu tiên:
1. `deck_cards.level` + `is_jlpt` (đã cache v11) — cho từ đã trong deck.
2. **`word_level_cache`** (NEW, §6) — band của mọi từ **đã từng tra**, persist qua session (offline sau lần đầu). Ghi khi lookup Mazii/Hanzii trả level.
3. API level (Mazii `level:["N5"]` / Hanzii `hskLevel`) — lần đầu tra → hiển thị + **ghi vào cache #2**.
4. `staticJlptLevel(word)` — fallback single-kanji JA.
5. **Frequency smoothing** (`frequencyTierForRank`) — khi band tag thiếu/nhiễu (N3).

> **Vì sao cache riêng (không chỉ deck_cards):** từ **đã tra nhưng chưa lưu deck** (vocab list, dict) vẫn cần band offline lần sau → `word_level_cache` phủ khoảng này + giảm API call + dần dựng corpus band-local (nền cho self-report + ví-dụ-theo-band). Placement quiz thật (cần band nhiều từ chưa gặp) = **out-of-scope MVP** (cần asset B — phase sau).

### 4.3 `difficultyScore(band, rank)` + zone
- **Zone** = enum `{below, current, next, beyond}` so band-của-từ với working level (theo ordinal).
- **⚠️ N3 caveat (bắt buộc):** JLPT band nhiễu nhất (không list chính thức sau 2010). **KHÔNG hard-cut theo JLPT tag.** Nếu band == N3 **hoặc** band tag thiếu → **dựa frequency (1–20k, đáng tin)** để quyết zone: rank thấp (phổ biến) → kéo về "current/next"; rank cao → "beyond".
- **Override flag:** function-word + kanji đọc bất quy tắc cần cờ ghi đè (không để frequency/band đẩy sai). MVP: danh sách override nhỏ hard-code trong `level_service.dart` (mở rộng sau).

---

## 5. Flows

### 5.1 Lớp 1 — Onboarding self-report (net-new)
1. Chèn 1 step vào `onboarding_screen.dart` (sau welcome, trước/sau `FirstValueScreen` — ui-designer chốt vị trí). Fire `level_onboarding_shown`.
2. UI: chọn scale (JLPT/HSK theo ngôn ngữ đang học) → picker band (N5–N1 / HSK1–6) + mô tả ngắn mỗi band. Có nút **"Bỏ qua"** (Open Q về mandatory).
3. Chọn → `setSetting('working_level_<scale>', level)` + `setSetting('level_onboarding_done','1')`. Fire `level_selected {level, scale}`.
4. Skip → không set working level (resolve default runtime, Open Q). `level_onboarding_done='1'` vẫn set để không lặp.
5. Entry đổi level về sau: Settings → "Trình độ của tôi" (đọc/ghi cùng KV).

### 5.2 Lớp 2 — Filter/Highlight i+1
1. `levelZoneProvider(word/card)` resolve zone (§4.3).
2. Render badge theo zone:
   - **current** → `LevelBadge` bình thường + nhãn phụ "trình độ của bạn".
   - **next (i+1)** → `LevelBadge` **highlight** (accent) + nhãn "level tiếp" — đây là hook flow-zone (N3 user thấy từ N2 badge "level tiếp").
   - **below** → nhạt / nhãn "đã quen" (không spam).
   - **beyond** → nhạt / ẩn highlight.
3. Áp ở: word row (dict), `word_detail_sheet`, deck vocab-list card. Fire `level_onboarding_shown` **không** ở đây — chỉ badge, không impression riêng (tránh nhiễu event).
4. Không đổi hành vi nếu chưa set working level (badge fallback về `LevelBadge` cũ).

### 5.3 Lớp 3 — Adaptive suggestion (3 tín hiệu)
Đánh giá ở **review-complete** (variable-reward moment). Tất cả 3 phải TRUE:
- **S1 — Mastery:** ≥ `level_mastery_ratio` (default 0.80) card của band-L có `fsrs_stability ≥ level_mastery_stability_days` (default 21).
- **S2 — Accuracy:** review accuracy rolling (tính từ `daily_stats` tier2+tier3) ≥ `level_accuracy_threshold` (default 0.85).
- **S3 — Frontier:** user đang chạm L+1 (≥ `level_frontier_min_cards`, default 5, card band L+1 đã lưu/tra).

**Logic:**
1. Đủ 3 → tăng `level_suggestion_streak`. Nếu streak ≥ `level_hysteresis_sessions` (default 2, trong 7d) **và** quá `level_cooldown_days` (14) kể từ `level_last_suggestion_at` → show `LevelUpSuggestionSheet`. Fire `level_suggestion_shown`.
2. **Mastery reached (S1 đạt lần đầu cho band-L):** fire `level_mastery_reached {level}` + toast nhẹ (không phải suggestion).
3. Accept → `setSetting('working_level_<scale>', L+1)`; fire `level_suggestion_accepted` + `level_changed {from, to}`. **N3→N2 = animation ăn mừng đậm hơn** (vượt vách).
4. Dismiss → `level_suggestion_dismissed`; reset streak; set cooldown.
5. **KHÔNG BAO GIỜ tự đổi level. KHÔNG BAO GIỜ hạ level.** Chỉ đề xuất lên.

### 5.4 Lớp 4 — Dual axis
- **Trục A (honest, chậm):** sub-tier tần suất trong band = `frequencyTierForRank` (veryCommon/common/uncommon) — dùng cho framing "trong band N3, từ này phổ biến/ít gặp", KHÔNG phải điểm level.
- **Trục B (fast, engagement) — Level XP + Thang danh hiệu Khoa Cử** *(CHỐT 2026-08-19, ref LoL tier/division):*

**Kiếm XP** (hành động học, fire `level_xp_earned {amount, source}` — metadata only):

| Nguồn | Mức | Ghi chú |
|---|---|---|
| Card "tốt nghiệp" (new→review, vững lần đầu) | +lớn | **1 lần/từ** |
| Ôn đúng | +vừa | diminishing theo #card/ngày |
| Lưu từ trong band (i+1) | +nhỏ | khuyến khích học đúng vùng |
| Streak ngày | +bonus | nương `getCurrentStreak()` sẵn có |

**⚠️ Anti-grind (counter-metric bắt buộc):** (a) **mastery-gate** — card chỉ cho XP-lớn **lần đầu** vượt `fsrs_stability` gate, ôn lại KHÔNG farm; (b) **diminishing returns** theo action/ngày. Công thức chính xác tune RemoteConfig.

**Thang danh hiệu — 15 bậc (`kTitleLadder` trong `level_constants.dart`):**

| Bậc (學位) | Hạng | Mốc XP tích luỹ | Chất liệu badge |
|---|---|---|---|
| 童生 **Đồng Sinh** | III · II · I | 100 · 300 · 500 | giấy/mực (kem) |
| 秀才 **Tú Tài** | III · II · I | 800 · 1.200 · 1.700 | đồng (bronze) |
| 舉人 **Cử Nhân** | III · II · I | 2.400 · 3.300 · 4.400 | bạc (silver) |
| 進士 **Tiến Sĩ** | III · II · I | 5.800 · 7.500 · 9.500 | vàng (gold, `AppColors.accent`) |
| **Tam Khôi** (đỉnh — hiếm, như Master/GM/Challenger) | 探花 Thám Hoa · 榜眼 Bảng Nhãn · 狀元 **Trạng Nguyên** | 12.500 · 16.500 · 22.000 | ngọc + son đỏ + apex glow |

- Badge = con dấu triện (seal) CSS/vẽ-in-app: vòng ngoài đổi chất liệu theo bậc, Hán tự học vị (童/秀/舉/進/探/榜/狀) ở giữa, hạng III/II/I = pip nhỏ. **Không cần asset ảnh** (vẽ bằng widget/CustomPaint + token màu).
- **⚠️ KHÔNG hiển thị XP/danh hiệu như proficiency.** Nhãn tách biệt hoàn toàn ("Danh hiệu · nhịp học"), KHÔNG đứng cạnh/thay badge JLPT/HSK. Trạng Nguyên = mốc mùa/bảng-xếp-hạng (out-of-scope xã hội ở v1).

### 5.5 Lớp 5 — Profile "Danh hiệu & Trình độ" *(net-new màn)*
Vào từ **nút cá nhân** (account icon ở AppBar Translate → `ProfileScreen`). Phải hiển thị **đầy đủ**:
1. **Header trình độ:** working level hiện tại (JLPT N_/HSK_) + nhãn "trình độ của bạn" + tiến trình mastery band-L (S1 %, dùng lại `LevelSignals`). Nút "Đổi trình độ".
2. **Thẻ danh hiệu hiện tại:** badge triện bậc đang đứng + tên học vị (漢 + Việt) + **thanh tiến độ XP** tới bậc kế (XP hiện / mốc kế) + tổng Level XP.
3. **Thang danh hiệu đầy đủ (readable):** list 15 bậc — bậc đã đạt (badge màu), đang đứng (highlight accent), chưa đạt (nhạt + số XP cần). Tap 1 bậc → **chi tiết bậc** (sheet/expand): tên 漢+Việt, ý nghĩa lịch sử khoa cử ngắn, mốc XP, mô tả "độ chăm chỉ" — **text giải thích cho user đọc** (i18n, mỗi bậc 1 dòng ý nghĩa + 1 dòng điều kiện).
4. **Giải thích 2 trục** (mục nhỏ): "Danh hiệu = nhịp chăm chỉ, khác trình độ JLPT/HSK" — chống hiểu nhầm.
- Fire `level_profile_view` (impression) khi mở; `title_detail_view {rank}` khi tap 1 bậc.
- Reuse `ProfileScreen` (đã có tile Badges/Study-stats) — thêm section/entry "Danh hiệu & Trình độ" hoặc màn `TitleLadderScreen.show()`.

---

## 6. Technical Architecture — reuse vs new

| Layer | REUSE (có sẵn) | NEW (phải build) |
|---|---|---|
| Band data | `deck_cards.level`/`is_jlpt` (v11), API level (Mazii `level`/Hanzii `hskLevel`), `staticJlptLevel` | **`word_level_cache` table (migration v11→v12)** — `word TEXT, scale TEXT, level INTEGER, cached_at TEXT` (PK `word+scale`); `getCachedBand`/`upsertBand`; ghi ở `wordRowLookupProvider` khi có level. `level_service.dart`: ordinal chuẩn hoá + `zoneOf(band, working)` + `difficultyScore(band, rank)` + N3 freq-smoothing + override list |
| Frequency (Trục A) | `FrequencyService.rankOf`, `frequencyTierForRank`, `wordFrequencyProvider` | (dùng lại — không sửa) |
| Settings | `getSetting`/`setSetting`/`getAllSettings`, atomic pattern `bumpTranslateCount` | KV keys §4.1; `bumpLevelXp()` (atomic) |
| Mastery/accuracy | `FsrsService`, `fsrs_stability`, `daily_stats` tier2/3, `getReviewStudyHistory` | `LevelSignals` (S1/S2/S3 compute) + hysteresis/cooldown state |
| Badge UI | `LevelBadge`, `levelColor` | biến thể "current/next/below/beyond" (accent highlight cho next) |
| Onboarding | `onboarding_screen.dart` (3-step scaffold) | 1 step chọn level (`level_step_*`) |
| Suggestion UI | pattern sheet `XxxSheet.show()` | `LevelUpSuggestionSheet` (+ N3→N2 celebrate) |
| **Danh hiệu (§5.4)** | `AppColors` token, `CustomPaint`/widget | `kTitleLadder` (15 bậc const trong `level_constants.dart`), `TitleSealBadge` widget (vẽ triện theo chất liệu bậc), `titleForXp(xp)` resolver |
| **Profile (§5.5)** | `ProfileScreen` (đã có tile Badges/Study-stats), `Navigator` push pattern | section/`TitleLadderScreen`: header trình độ + thẻ danh hiệu + thang 15 bậc + sheet chi tiết bậc |
| RemoteConfig | `_defaults` + typed getter pattern | 7 key ngưỡng (§7) |
| Providers | Riverpod pattern hiện có | `workingLevelProvider`, `levelZoneProvider`, `levelSuggestionProvider`, `levelXpProvider`, `currentTitleProvider` |
| Infra | design tokens (`AppColors`/`AppTypography`/`AppSpacing`/`AppRadius`/`AppIcons`), `AppStrings` ×18, `AnalyticsService._log` | new i18n keys + 8 analytics methods |

> **Migration v11→v12 (nhẹ, additive):** chỉ thêm 1 bảng `word_level_cache` (band API cache trên máy). State khác đi qua `user_settings` KV (không đụng schema). Additive ALTER/CREATE — rủi ro thấp như v11.

---

## 7. RemoteConfig keys (ngưỡng adaptive — KHÔNG hardcode)

Thêm vào `_defaults` + typed getter (`remote_config_service.dart`):

| Key | Default | Ý nghĩa |
|---|---|---|
| `level_mastery_ratio` | `0.80` | % card band-L phải "stable" |
| `level_mastery_stability_days` | `21` | ngưỡng `fsrs_stability` coi là mastered |
| `level_accuracy_threshold` | `0.85` | accuracy tối thiểu (S2) |
| `level_frontier_min_cards` | `5` | # card L+1 để coi là "đang chạm frontier" (S3) |
| `level_hysteresis_sessions` | `2` | # phiên đủ tín hiệu trong 7d trước khi gợi ý |
| `level_cooldown_days` | `14` | khoảng cách tối thiểu giữa 2 lần gợi ý |
| `level_adaptive_enabled` | `true` | kill-switch adaptive (ship Lớp 1–2 trước, bật Lớp 3 khi đủ data) |

---

## 8. Acceptance Criteria (testable)

**Onboarding**
- [ ] New user thấy step chọn level; chọn N3 → `getSetting('working_level_jlpt') == '3'`; `level_selected {level:3, scale:'jlpt'}` fire.
- [ ] Bỏ qua → không set working level; `level_onboarding_done=='1'`; không reshow lần mở sau.
- [ ] Settings → đổi level ghi đúng KV, phản ánh ngay ở badge.

**Filter/Highlight i+1**
- [ ] User N3: từ N3 badge "trình độ của bạn"; từ **N2 highlight "level tiếp"** (accent); N1 nhạt "beyond"; N5/N4 nhạt "đã quen".
- [ ] Band == N3 hoặc thiếu tag → zone quyết theo frequency (không hard-cut); từ N3-nghi-ngờ nhưng rank thấp vẫn vào current/next.
- [ ] Chưa set working level → badge fallback `LevelBadge` cũ, KHÔNG highlight.

**Adaptive**
- [ ] Đủ S1+S2+S3 nhưng chưa đủ hysteresis (mới 1 phiên) → KHÔNG gợi ý.
- [ ] Đủ 3 tín hiệu + ≥2 phiên/7d + ngoài cooldown → `LevelUpSuggestionSheet` hiện; `level_suggestion_shown` fire.
- [ ] Accept → working level +1 (KHÔNG quá N1/HSK6); `level_changed {from:'N3',to:'N2'}`; N3→N2 chạy celebrate.
- [ ] Dismiss → không đổi level; cooldown 14d áp; streak reset.
- [ ] **Không kịch bản nào tự đổi hoặc HẠ level.**
- [ ] `level_adaptive_enabled=false` (RemoteConfig) → Lớp 3 im hoàn toàn, Lớp 1–2 vẫn chạy.

**Dual axis / XP**
- [ ] Ôn lại 1 card đã mastered KHÔNG farm được XP-lớn (mastery-gated + diminishing).
- [ ] XP hiển thị với nhãn "nhịp học", **tách biệt** khỏi badge band — không đứng thay proficiency (code-reviewer verify vị trí render).
- [ ] `level_xp_earned` chỉ metadata (amount + source enum), **KHÔNG** log text/từ.

**Chung**
- [ ] `flutter analyze` sạch; `./scripts/check_i18n.sh` pass 18 locale; **không migration** (DB vẫn v11).

---

## 9. Analytics (`docs/engineering/ANALYTICS_EVENTS.md`; snake_case; impression+action+exit; **KHÔNG log text/từ/nghĩa** — chỉ count/flag/enum)

| Event | Khi nào | Params |
|---|---|---|
| `level_onboarding_shown` | step onboarding hiện (impression) | — |
| `level_selected` | user chọn level (action) | `level` (int), `scale` (`jlpt`\|`hsk`) |
| `level_suggestion_shown` | sheet gợi ý hiện (impression) | `level` (band hiện) |
| `level_suggestion_accepted` | user đồng ý lên level (action) | `from`, `to` |
| `level_suggestion_dismissed` | user bỏ qua gợi ý (exit) | `level` |
| `level_changed` | working level đổi (action) | `from`, `to` |
| `level_mastery_reached` | band-L đạt mastery lần đầu | `level` |
| `level_xp_earned` | kiếm XP (metadata only) | `amount` (int), `source` (enum) |
| `level_profile_view` | mở Profile "Danh hiệu & Trình độ" (impression) | — |
| `title_rank_up` | lên bậc danh hiệu mới (action) | `rank` (enum bậc) |
| `title_detail_view` | tap xem chi tiết 1 bậc | `rank` (enum bậc) |

> Đăng ký cả 11 event vào `ANALYTICS_EVENTS.md` + `logXxx()` trong `AnalyticsService`. Impression = `*_shown`; action = `selected/accepted/changed`; exit = `dismissed`.

---

## 10. i18n (×18 locales — `strings_*.dart` qua `AppStrings`; `check_i18n.sh` pass)

| Key | EN gợi ý |
|---|---|
| `level_onboarding_title` | What's your current level? |
| `level_onboarding_subtitle` | We'll surface words that are just right for you. |
| `level_onboarding_skip` | Skip for now |
| `level_scale_jlpt` | JLPT (Japanese) |
| `level_scale_hsk` | HSK (Chinese) |
| `level_picker_hint` | Pick the level you're studying now |
| `level_badge_current` | Your level |
| `level_badge_next` | Next level |
| `level_badge_known` | Already comfortable |
| `level_badge_beyond` | Beyond your level |
| `level_suggestion_title` | Ready to level up? |
| `level_suggestion_body` | You've mastered {from} — {to} is within reach. |
| `level_suggestion_accept` | Open {to} |
| `level_suggestion_dismiss` | Not yet |
| `level_mastery_toast` | You've mastered {level}! |
| `level_wall_celebrate` | You broke through the {level} wall! |
| `level_xp_label` | Level XP |
| `level_xp_hint` | Your learning momentum — not your proficiency |
| `level_settings_entry` | My level |
| `level_current_label` | Currently studying: {level} |
| `title_ladder_title` | Titles · Imperial Path |
| `title_current_label` | Your title |
| `title_progress_label` | {xp} / {next} XP to {rank} |
| `title_axis_note` | Titles show your effort — separate from your JLPT/HSK level. |
| `title_detail_condition` | Reach {xp} Level XP |
| `profile_level_section` | Level & Titles |

> **⚠️ Khối title ladder (15 bậc):** thêm ~**45 key** — mỗi bậc: `title_rank_<key>_name` (tên Việt, vd "Đồng Sinh"), `title_rank_<key>_meaning` (1 dòng ý nghĩa khoa cử để user đọc), `title_rank_<key>_effort` (1 dòng mô tả độ chăm chỉ). Han glyph (童生…) là **const KHÔNG localize** (dùng chung). Đây là phần i18n nặng nhất của v2.5c — cân nhắc en/vi chuẩn trước, 16 locale còn lại English tạm (giữ parity) rồi dịch sau.

---

## 11. Out of Scope
- **Standalone JLPT/HSK-tagged frequency asset** đầy đủ (nếu MVP dùng API level + freq smoothing — xem Open Q). Data-prep asset lớn = phase sau.
- **Per-language auto-detect level** (đoán trình độ mà không hỏi) — MVP là self-report.
- **Level-aware Kanji-Delta** (feature khác; PRD này chỉ đặt nền band-aware).
- **Voice/anime register** (v2.5d riêng).
- **Hạ level tự động / demote**, streak-freeze cho level.
- **Xã hội hoá danh hiệu:** leaderboard XP, so-với-bạn, mùa/reset Trạng Nguyên cạnh tranh, chia sẻ badge. v1 chỉ hiển thị cá nhân trong Profile.
- **Badge dạng ảnh/asset** — v1 vẽ triện bằng `CustomPaint`/widget + token (không bundle ảnh).
- **Grammar/kanji-level tracking** riêng (chỉ vocab band ở v1).

---

## 12. Blockers / Dependencies
- ✅ **Không cần migration** (band cache v11 + KV settings đã có).
- ⚠️ **Adaptive cần đủ FSRS data.** S1/S2 vô nghĩa nếu user chưa ôn đủ. → Lớp 3 gate sau `level_adaptive_enabled` (default true nhưng có thể tắt tới khi cohort đủ dữ liệu). Xem Open Q.
- ⚠️ **Data-prep band coverage.** `deck_cards.level` chỉ phủ từ đã tra/lưu; từ mới chưa tra không có band → phụ thuộc frequency smoothing. Nếu muốn filter dictionary rộng cần asset tagged (Open Q license/source).
- ⚠️ **RemoteConfig thật chưa land (Blocker A).** Getter có in-code default → chạy đúng trước khi `bamii-d8ed4` publish; tune server-side sau.
- Không phụ thuộc Blocker F (non-gated).

---

## 13. Founder decisions (chốt 2026-08-19) + Open Questions còn lại

**✅ Đã chốt:**
- **Scope = FULL** — gồm cả Trục B Level XP + thang danh hiệu Khoa Cử (15 bậc, §5.4) + Profile hiển thị đầy đủ (§5.5).
- **Onboarding = skippable → tự đánh giá level trong app** (không ép first-run). *(Default khi bỏ qua = "unset, không highlight" cho tới khi user tự đánh giá — chốt tạm, ui-designer xác nhận.)*
- **Danh hiệu hiển thị đầy đủ ở Profile** (nút cá nhân) + **giải thích chi tiết từng bậc cho user đọc**.

**⚠️ Còn treo (cần chốt trước/trong code):**
1. **Data-prep band (A/B/C):** **A** = API level + freq smoothing (0 license, ngay); **B** = bundle JLPT-community + HSK-2.0 tagged asset (offline, cần cho *tự-đánh-giá placement* nhiều từ); **C** = hybrid. → **Tự-đánh-giá cần biết band nhiều từ offline → nghiêng B/C.** Founder cân chọn "A ship trước, thêm B sau" hay "B/C từ đầu". Owner: PM + flutter-expert.
2. **XP anti-grind:** công thức diminishing + mastery-gate cụ thể (đã chốt LÀM; chỉ còn tinh chỉnh số qua RemoteConfig). Owner: retention-skill-app.
3. **Adaptive (Lớp 3) bật ngay hay sau đủ FSRS data** (gate `level_adaptive_enabled`)? Đề xuất: ship code, để `true` nhưng theo dõi cohort. Owner: PM.
4. **"Tự đánh giá level" là gì:** self-report picker đơn giản, hay **placement quiz** (cần band-data nhiều từ → phụ thuộc Q1)? Owner: PM + ui-designer.

---

## 14. Build Sequence (CLAUDE.md)
1. **Data/service:** `lib/core/constants/level_constants.dart` (KV keys + enum scale/zone) + `lib/data/services/level_service.dart` (ordinal, `zoneOf`, `difficultyScore` + N3 freq-smoothing + override list); RemoteConfig 7 key + getters; `bumpLevelXp()` atomic.
2. **Providers:** `workingLevelProvider`, `levelZoneProvider`, `levelSignalsProvider` (S1/S2/S3), `levelSuggestionProvider` (hysteresis/cooldown), `levelXpProvider`.
3. **Danh hiệu (§5.4):** `kTitleLadder` (15 bậc const) + `titleForXp()` + `TitleSealBadge` widget (CustomPaint triện theo chất liệu bậc) + `bumpLevelXp()` + XP-earn hooks (anti-grind: mastery-gate + diminishing).
4. **Screen/UI:** onboarding level step (`onboarding_screen.dart` + `level_step_*`, skippable); `LevelUpSuggestionSheet` (+ N3→N2 celebrate); **Profile "Danh hiệu & Trình độ" (§5.5)** — vào từ nút cá nhân: header trình độ + thẻ danh hiệu + thang 15 bậc + sheet chi tiết bậc; Settings/Profile entry "Trình độ của tôi" + "tự đánh giá level".
5. **Wire:** badge current/next/below/beyond vào word row + `word_detail_sheet` + deck vocab-list; XP hooks + suggestion check ở review-complete (gate `level_adaptive_enabled`); `title_rank_up` khi vượt mốc.
6. **i18n:** ~65 key ×18 (20 core + ~45 title ladder), `check_i18n.sh` pass.
7. **Analytics:** 11 `logXxx()` + `ANALYTICS_EVENTS.md`.
8. **code-reviewer (hard gate)** → Evidence Collector → **test sim** (JA + ZH; onboarding chọn + skip; highlight i+1; adaptive on/off; XP không farm được; Profile hiển thị đầy đủ + chi tiết bậc) → build (bump `+N`, giữ 2.10.4).

---

## 15. ⚠️ Gotchas
- **Migration v11→v12 chỉ để thêm `word_level_cache`** (band API cache); state khác dùng KV `user_settings` (không đụng schema). Guard migration additive an toàn.
- **JLPT/HSK ngược chiều số** — luôn qua ordinal chuẩn hoá, đừng so số thô.
- **N3: đừng hard-cut theo tag** — để frequency làm mịn; override function-word + kanji đọc bất quy tắc.
- **XP không được đứng thay proficiency** — nhãn tách biệt, mastery-gated, diminishing. Đây là counter-metric bắt buộc.
- **Adaptive chỉ GỢI Ý** — không tự đổi, không hạ; hysteresis + cooldown chống spam.
- **Analytics:** chỉ count/flag/enum, KHÔNG log từ/nghĩa.
- **Design token:** `AppColors.*`, bỏ `const` ở widget dùng token (facade dark-mode); next-band highlight dùng `AppColors.accent`.
