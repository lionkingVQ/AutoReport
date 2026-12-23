# PRD — Grammar Lens (soi cấu trúc câu tại chỗ, đối chiếu tiếng Trung)

**Status**: Draft — **KHÔNG gated** (chạy trên tokenizer + dịch câu sẵn có). **Handoff-ready.**
**Author**: PM (draft) · **Last Updated**: 2026-08-20 · **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), AI/Data (bảng note ngữ pháp), ui-designer, retention-skill-app
**Roadmap**: nhánh Contextual Learning / Read family. Nguồn: skill `jtbd-roadmap` segment Đài — job **ngữ pháp = "mặt trái Hán tự" sâu nhất** (Hán tự cho nghĩa từ vựng nhưng phần keo dính — hạt + chia động từ — thì vô hình).
**Scope chốt (founder 2026-08-20):** **Reading-aid trên câu** — soi cấu trúc câu user đang dịch/dán, KHÔNG làm khóa/thư viện ngữ pháp kiểu Bunpro.

## 0. Tính năng hoạt động thế nào (ĐỌC TRƯỚC — viết đơn giản)

**Vấn đề:** người Đài đọc chữ Hán thấy "hiểu hiểu" (田中・寿司・食 = "Tanaka/sushi/ăn") nên **tưởng đã nắm câu** — nhưng phần **keo dính của tiếng Nhật là hạt (は/が/を/に) và đuôi chia động từ**, mà tiếng Trung **không có** → họ rớt/nhầm hạt, không chia được động từ, đọc sai *ai làm gì cho ai*. Hiện họ toàn **dán câu vào ChatGPT hỏi** — nhưng ChatGPT hay **bịa** giải thích ngữ pháp, hỏi xong lại quên.

**Ý tưởng:** ngay trên **câu người dùng vừa dịch trong app**, bật một lớp "soi" — tô màu **từng hạt** và **đuôi chia động từ**, giải thích mỗi cái bằng **1 dòng đối chiếu với tiếng Trung**, rồi cho **lưu điểm ngữ pháp đó vào SRS** để ôn. Giải thích là **soạn sẵn, cố định** (không phải AI đoán) → **không bịa**.

**Chạy thế nào — 3 bước (ví dụ câu 田中さんは寿司を食べました):**
1. **Dịch như bình thường** → app hiện bản dịch "Anh Tanaka đã ăn sushi" + nút **「Soi ngữ pháp」**.
2. **Bấm soi** → câu được chú thích ngay tại chỗ:
   - 田中さん **は** → 🟦 *đánh dấu chủ đề* "nói về Tanaka" · **tiếng Trung không có hạt này — dựa trật tự từ**
   - 寿司 **を** → 🟩 *tân ngữ* "cái bị ăn = sushi"
   - 食べ **ました** → 🟨 gốc **食べる** (ăn) + **thể lịch sự** + **quá khứ** → "đã ăn (lịch sự)"
   - 👉 dòng cấu trúc: **[Tanaka] は · ăn · [sushi] を** — chỉ rõ ai làm gì.
3. **Lưu SRS** → bấm 1 nút lưu điểm 「〜ました (quá khứ lịch sự)」 hoặc hạt 「を」 vào deck → lần ôn sau hỏi lại kèm chính câu này.

**Hết. Toàn bộ feature = (1) soi hạt + đuôi chia động từ trên câu của chính user → (2) mỗi cái 1 dòng giải thích đối chiếu tiếng Trung → (3) lưu SRS.** Không có bài học rời, không có khóa ngữ pháp. Phần dưới là chi tiết kỹ thuật/data.

---

> **Nguồn chân lý code:**
> - **Tokenizer JP đã có SẴN đồ nghề:** `lib/core/tokenizer/kuromoji_tokenizer.dart` — kuromoji raw trả `pos` (品詞, l.97), `basic_form` (lemma), `reading`, `word_position`. Hiện `tokenize()` **lọc bỏ hạt**; `tokenizeAll()` (Content Mode) **giữ đủ hạt** → dùng `tokenizeAll` để soi. **Cần bổ sung field `pos` (+ conjugation) vào `Token`** (`tokenizer.dart:22` — hiện chỉ surface/reading/baseForm).
> - **Điểm gắn UI:** `lib/features/translate/translate_screen.dart` — sau khối dịch câu (nơi hiện bản dịch) → thêm nút/section "Soi ngữ pháp".
> - **SRS + câu ngữ cảnh:** `card_examples` (`app_database.dart:466` — `source_sentence`/`translated_sentence`, idempotent theo (card_id, source_sentence)) neo câu vào card. `mcq_distractor_service.dart` cho distractor. Save→SRS: `save_to_deck_sheet.dart`.
> - **Kanji đồng hình dị nghĩa (同形異義語):** ĐÃ có `Kanji-Delta` (`ja_zh_false_friends.txt` + `KanjiDeltaService`) → **link lại, KHÔNG dựng trùng** (Grammar Lens chỉ trỏ "từ này là bẫy kanji → xem Kanji-Delta").

---

## 1. Problem / JTBD

**Ngữ pháp là job "mặt trái Hán tự" sâu nhất của segment Đài** (jtbd-roadmap):
- **Đối lập loại hình học:** Trung = isolating (không biến tố, SVO, dựa trật tự từ) · Nhật = agglutinative (hạt đánh dấu vai trò, động/tính từ chia, SOV). Hán tự cho **kênh nghĩa từ vựng** miễn phí → người Đài giải mã nghĩa mà **bỏ qua bộ máy ngữ pháp bao quanh** → "đọc hiểu nhưng cấu trúc sai". *(Confidence: Cao — loại hình học nền tảng; Wu & Juffs 2022 đo morphological awareness L1-isolating thấp hơn — TB, bắc cầu.)*
- **N3→N2 = đỉnh lỗi, KHÔNG tự giảm:** lỗi 格助詞 (を/に/で) **tăng & phức tạp hóa từ năm 2→4** học tiếng Nhật (J-STAGE *kotoba* 46 — Cao). は/が sai **cao ngay cả thượng cấp** (焦宗艶, TMU — TB). → đúng target app, cần can thiệp chủ đích.
- **Chia động từ có thứ tự khó đo được:** ます/て-form xử lý tốt hơn ない/よう-form (behavioral study PMC 2023, n=27 — Cao) → gợi ý thứ tự SRS.
- **敬語 = khác PHẠM TRÙ:** tiếng Trung lịch sự bằng từ vựng/đại từ (您/请); tiếng Nhật 敬語 **biến hình động từ** (尊敬/謙譲) → "category gap", dạy như **bảng biến đổi** giống chia động từ, không phải "từ vựng lịch sự". *(TB.)*
- **Hành vi thật đã có:** user **dán câu vào ChatGPT hỏi ngữ pháp** — nhưng ChatGPT **hallucinate** (case native xác nhận sai — Cao) + không nhớ/không SRS/không đối chiếu Trung hệ thống.

**JTBD:** "Khi tôi gặp một câu tiếng Nhật, đừng bắt tôi đoán mò hay tin ChatGPT — **chỉ cho tôi thấy hạt và đuôi chia động từ đang làm gì**, bằng cách đối chiếu với tiếng Trung của tôi, rồi cho tôi **giữ lại điểm đó để nhớ**." **Emotion:** "à, cái は đó là vậy!" (sáng tỏ + tin cậy, thay vì mơ hồ/nghi ngờ).

## 2. Thesis + Feasibility

Ngữ pháp *cảm giác* mênh mông, nhưng **phần người Đài đau nhất là một tập HỮU HẠN, có luật, soạn sẵn được**: ~15 hạt + ~20 dạng chia động từ + vài mẫu 敬語. → **Không cần LLM per-câu** (tránh đúng lỗi hallucinate của ChatGPT).

**Feasibility rất cao — 3 mảnh đã có:**
1. **Detect = MIỄN PHÍ, tại máy:** kuromoji đã trả `pos` (助詞 = hạt) + `conjugated_form`/`conjugated_type` (dạng chia) + `basic_form` (gốc). Chỉ cần expose vào `Token`.
2. **Giải thích = TĨNH, tự viết in-house (CC0):** bảng note keyed theo hạt / dạng-chia / mẫu-敬語 — hữu hạn, deterministic, offline, **không bịa, không bản quyền**.
3. **Dịch câu + SRS + câu ngữ cảnh** = đã có (`translate_screen`, `card_examples`, save-to-deck).

**Khoảng trống định vị (competitive):** không tool nào ráp đủ 3 mảnh — *dán câu tự do + đối chiếu tiếng Trung + 1-tap SRS*. Wakatta! (không Trung, không SRS); ichi.moe/jisho (chỉ tách từ, không giải thích); Bunpro/Todaii/Migii (curriculum dựng sẵn, không nhận câu tự do). **⚠️ Đối thủ cần soi tay: MOJi辞書** (có Chinese + 句子结构分析 + SRS Ebbinghaus nhưng CHƯA ráp thành 1 loop tập trung) — test tay trước khi chốt.

## 3. Content model — cái gì hiện trên câu (finite, có tier)

### 3.1 Hạt (助詞) — lõi, detect qua pos=助詞
| Hạt | Vai trò (1 dòng) | Đối chiếu tiếng Trung | Tier |
|---|---|---|---|
| は | đánh dấu **chủ đề** ("nói về…") | Trung không có — dựa trật tự từ/ngữ cảnh | Cao |
| が | đánh dấu **chủ ngữ** (cái mới/nhấn) | は vs が = phân biệt đề/chủ, Trung không có phạm trù này | Cao |
| を | **tân ngữ** (vật bị tác động) | ≈ tân ngữ SVO nhưng đứng TRƯỚC động từ (SOV) | Cao |
| に | đích/thời điểm/người nhận | gộp nhiều nghĩa (给/在/到…) | Cao |
| で | nơi chốn hành động / phương tiện | tách khỏi に — dễ lẫn | Cao |
| へ / と / から / まで / も / の / より | hướng / cùng / từ / đến / cũng / sở hữu-định ngữ / so sánh | mỗi cái 1 dòng | Cao |

### 3.2 Chia động/tính từ (活用) — detect qua conjugated_form + basic_form
| Dạng | Nghĩa | Đối chiếu Trung | Tier |
|---|---|---|---|
| 〜ます / です | thể lịch sự (丁寧) | Trung không chia — lịch sự bằng từ | Cao |
| 〜た / 〜ました | quá khứ | ≈ 了 nhưng là **chia động từ**, không phải trợ từ | Cao |
| 〜ない / 〜ません | phủ định | ≈ 不/没 (từ riêng) vs chia đuôi | Cao |
| 〜て form | nối/đang/yêu cầu | không có tương đương trực tiếp | Cao |
| 〜ている | đang/trạng thái | ≈ 在/着 nhưng khác phạm vi | Cao |
| 〜られる (bị động/khả năng) | bị / có thể | Trung tách 被 (bị) vs 能 (có thể); Nhật gộp hình thái | TB-Cao |
| 〜させる (sai khiến) | bắt/để ai làm | ≈ 让/使 (từ riêng) vs chia đuôi | TB-Cao |
| 〜たい / 〜よう / 〜ば・たら (điều kiện) | muốn / định / nếu | よう/ない xử lý kém hơn (PMC 2023) → nhấn | TB |

### 3.3 敬語 (dạy như bảng biến đổi, KHÔNG "từ vựng lịch sự")
- Nhận mức: 丁寧 (です/ます) · 尊敬 (お〜になる/尊敬動từ 召し上がる…) · 謙譲 (お〜する/謙譲動từ 伺う…).
- Note nhấn **HƯỚNG kính trọng** (cho ai / từ ai) — chỗ người Trung dễ lẫn 尊敬⇄謙譲 + cảnh báo 二重敬語. Tier TB (heuristic từ list động từ 敬語 + mẫu).

### 3.4 Cấu trúc câu (dòng "ai làm gì cho ai") — rule-based từ hạt
Suy từ vai trò hạt: chủ đề(は)/chủ ngữ(が) → hành động(động từ cuối) → tân ngữ(を) → người nhận(に). Cảnh báo **mệnh đề bổ nghĩa đứng TRƯỚC danh từ** (連体修飾, không có 的) khi phát hiện động từ thường thể ngay trước danh từ.

### 3.5 Bẫy kanji (同形異義語) — LINK, không dựng trùng
Nếu token trùng list `ja_zh_false_friends.txt` → chip nhỏ "⚠️ bẫy kanji → Kanji-Delta". (Reuse, không lặp data.)

**⚠️ KHÔNG over-claim:** hạt cơ bản + chia thường = "chắc"; suy luận cấu trúc phức/敬語 = "gợi ý". Giải thích **tĩnh** nên không bịa; chỗ mơ hồ thì ẩn chip thay vì đoán.

## 4. Scope
- **A. Detect + tag:** tokenizeAll câu → gắn nhãn hạt (pos=助詞) + dạng chia (conjugated_form) + gốc (basic_form).
- **B. Grammar Lens panel:** tô màu hạt/đuôi trên câu + mỗi cái 1 dòng note đối chiếu Trung (tĩnh) + dòng "ai làm gì cho ai".
- **C. Lưu SRS điểm ngữ pháp:** 1-tap lưu (hạt X / dạng-chia Y) vào deck, neo `card_examples` = chính câu đó.
- **D. SRS review điểm ngữ pháp:** ôn hiện câu ngữ cảnh + hỏi "hạt/dạng này làm gì"; distractor = hạt/dạng anh em dễ lẫn (は↔が, に↔で, られる bị-động↔khả-năng) qua `mcq_distractor`.

## 5. Implementation guide (cho session code)
### 5.1 Tokenizer — expose POS/conjugation
- `Token` (+`pos`, +`conjugation`{form,type}) — kuromoji đã có `raw['pos']`, `conjugated_form`, `conjugated_type`, `basic_form`. Chỉ plumb qua; iOS NLTagger fallback: lexicalClass (thô hơn — hạt/động từ đủ dùng).
### 5.2 Data (asset tĩnh — tiền lệ `onomatopoeia_ja.json`)
- `assets/data/grammar_notes_ja.json`: 3 map — `particles`, `conjugations` (key = conjugated_form của kuromoji), `keigo_patterns`. Mỗi entry `{ id, label_ja, role_vi, role_en, zh_contrast, sibling_ids[], tier }`. **Tự viết in-house (CC0)** — hữu hạn (~15 + ~20 + ~10). Không nguồn thương mại.
### 5.3 Detect
- `GrammarLensService.analyze(sentence)` → `tokenizeAll` → map mỗi token: nếu pos=助詞 → tra `particles`; nếu động/tính từ có conjugated_form → tra `conjugations` + lấy basic_form; heuristic 敬語 từ list. Trả list span có {surface, offset, note}.
### 5.4 UI
- Section "Soi ngữ pháp" dưới bản dịch (`translate_screen`): render câu với hạt/đuôi tô màu token (AppColors semantic), tap → popover note; dòng cấu trúc; nút "Lưu điểm ngữ pháp". Tier badge "chắc/gợi ý".
### 5.5 Deck/SRS
- Card loại `grammar_point` (hoặc tag) + `card_examples` neo câu. Distractor = `sibling_ids`.

## 6. Files — reuse vs new
| File | reuse/new |
|---|---|
| `assets/data/grammar_notes_ja.json` + pubspec(glob) | **new** (data, tự viết) |
| `grammar_lens_service.dart` | **new** (analyze) |
| `tokenizer.dart` / `kuromoji_tokenizer.dart` | edit (expose pos + conjugation) |
| `translate_screen.dart` | edit (section Soi ngữ pháp) |
| `mcq_distractor_service.dart` | edit (distractor hạt/dạng anh em) |
| `card_examples` / save_to_deck | reuse (neo câu + lưu) |
| `KanjiDeltaService` | reuse (link bẫy kanji) |

## 7. Data model
- **KHÔNG migration bắt buộc** — dùng asset + `card_examples` sẵn có. Tùy chọn: loại card `grammar_point` (dùng tag trên deck_cards, không cần cột mới).

## 8. Acceptance Criteria
1. Dịch 田中さんは寿司を食べました → Lens tô は/を + nhận 食べる+ました(quá khứ lịch sự) + dòng cấu trúc đúng.
2. Note đối chiếu tiếng Trung hiển thị đúng cho は/が/を/に/で + ~8 dạng chia lõi.
3. Lưu điểm ngữ pháp → SRS, neo đúng câu (`card_examples`), ôn lại hiện câu + distractor = anh em (は↔が…).
4. Giải thích **tĩnh** (không gọi LLM per-câu) → không hallucinate; chỗ mơ hồ ẩn chip.
5. `flutter analyze` sạch; `check_i18n` PASS (18 + **phồn thể zh-TW**).

## 9. Analytics (snake_case; impression+action+exit; KHÔNG log text câu)
`grammar_lens_open {token_count}`, `grammar_note_tap {kind: particle/conjugation/keigo}`, `grammar_point_saved {id}`, `grammar_srs_answer {correct}`, `grammar_lens_dismiss`.

## 10. i18n (×18 + zh-TW ưu tiên) — nhãn hạt/dạng chia/敬語 + dòng cấu trúc + tier + nút. Note đối chiếu tiếng Trung là **nội dung data** (grammar_notes_ja.json), UI chrome qua AppStrings. `check_i18n` bắt buộc.

## 11. Blockers / Dependencies
- **Non-gated kỹ thuật.** Phụ thuộc: (a) expose pos/conjugation trong Token (nhỏ); (b) viết `grammar_notes_ja.json` (hữu hạn, in-house). Reuse cao: translate, card_examples, mcq_distractor, Kanji-Delta.
- **Định vị:** dựa trên eUp/Panji family — không đụng Blocker F (không cần ja↔zh; chạy trên ja→vi/en/zh sẵn có).

## 12. Open Questions
1. **Soi tay MOJi辞書「句子结构分析」** trước khi chốt — độ sâu thật + khoảng cách UX (đối thủ duy nhất có cả 3 nguyên liệu).
2. Mức 敬語/連体修飾: heuristic tĩnh tới đâu là "đủ tin"? (nhánh phức tạp có thể ẩn ở v0.1, mở dần.)
3. Có cho phép **1 nút "giải thích thêm bằng eUp"** (opt-in, LLM) cho câu phức — hay giữ 100% tĩnh để bảo toàn "không bịa"? (đề xuất: v0.1 100% tĩnh.)
4. zh-TW: note đối chiếu viết bằng tiếng Việt (core) + có cần bản tiếng Trung phồn thể cho user Đài bản xứ (khi ja→zh unlock)?

## 13. ⚠️ Gotchas / lưu ý
- **Giữ 100% giải thích TĨNH ở v0.1** — đây là wedge tin cậy vs ChatGPT hay bịa. Không LLM per-câu.
- **KHÔNG thành Bunpro:** chỉ soi câu của user, không bài học rời/khóa dựng sẵn.
- **Reuse Kanji-Delta** cho bẫy kanji — không dựng trùng list.
- **Không over-claim:** hạt/chia thường "chắc"; 敬語/cấu trúc phức "gợi ý"; mơ hồ → ẩn.
- **KHÔNG log nội dung câu** (PII) — chỉ log kind/count.
- iOS tokenizer (NLTagger) pos thô hơn kuromoji → degrade gracefully (bắt được hạt + động từ là đủ MVP).
- i18n 18 + **zh-TW** · AppColors token · **code-reviewer hard gate**.

## 14. Build sequence (CLAUDE.md)
1. Expose `pos` + `conjugation` trong `Token` (kuromoji plumb-through + iOS fallback).
2. Viết `assets/data/grammar_notes_ja.json` (~15 hạt + ~20 dạng chia + ~10 mẫu 敬語, tự viết CC0, có sibling_ids + tier).
3. `grammar_lens_service.dart` (analyze câu → spans + notes tĩnh + dòng cấu trúc rule-based).
4. Section "Soi ngữ pháp" trong `translate_screen` (tô màu + popover + nút lưu + tier badge).
5. SRS grammar_point + distractor anh em (extend mcq_distractor) + neo `card_examples`.
6. i18n ×18 (+zh-TW) → analytics → code-reviewer → sim (田中さんは寿司を食べました + câu có られる/敬語).
