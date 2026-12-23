# PRD — Onomatopoeia Decoder (giải mã オノマトペ theo luật âm-tượng)

**Status**: Draft — **KHÔNG gated** (chạy trên ja→vi/en + dict sẵn có). **Handoff-ready.**
**Author**: PM (draft) · **Last Updated**: 2026-08-17 · **Version**: 0.1
**Stakeholders**: flutter-expert (Eng), AI/Data (dataset + root decomposition), ui-designer, retention-skill-app
**Roadmap**: nhánh Dictionary Depth / Deep Review. Nguồn: skill `jtbd-roadmap` segment Đài — job 擬態語 = **khác biệt cao nhất** (Hán tự 0 trợ giúp + tiếng Trung không có phạm trù 擬態語).

## 0. Tính năng hoạt động thế nào (ĐỌC TRƯỚC — viết đơn giản)

**Vấn đề:** người học giỏi chữ Hán nhưng gặp mấy từ **kana** như きらきら/ごろごろ/どきどき thì chịu (không phải chữ Hán, tiếng Trung không có loại từ này) → học vẹt rồi quên.

**Ý tưởng:** mấy từ đó nhìn vô nghĩa nhưng có **quy luật âm**: âm **đục** (ご/ど/ば, có dấu ゛) = **to/nặng**; âm **trong** (こ/と/は) = **nhỏ/nhẹ**.

**Chạy thế nào — 3 bước (ví dụ từ ごろごろ):**
1. **Nhận ra:** đang dịch, app tự phát hiện ごろごろ là từ tượng thanh → gắn cờ.
2. **Giải mã:** hiện 1 khung so sánh cặp + nút nghe:
   - ころころ 🔈 = vật **nhỏ** lăn (viên bi)
   - ごろごろ 🔈 = vật **to/nặng** lăn (tảng đá)
   - 👉 chỉ khác dấu đục ゛ → "nặng hơn". User nghe 2 nút → hiểu quy luật, nhớ cả cặp.
3. **Ôn (SRS):** câu hỏi *"Tảng đá lăn ầm ầm → chọn từ"* → 2 đáp án ころころ/ごろごろ (đáp án sai = từ anh em) → riết thành phản xạ.

**Hết. Toàn bộ feature = (1) nhận ra từ tượng thanh → (2) khung giải mã cặp + nghe + quy luật → (3) ôn bằng cặp đối lập.** Phần dưới là chi tiết kỹ thuật/data.

---

> **Nguồn chân lý code:**
> - Dict JP POS: `lib/data/models/mazii_result.dart:41` (`MaziiMeaning.kind` = 名詞/動詞… — KHÔNG đảm bảo flag オノマトペ → cần list riêng).
> - Asset pattern ĐÃ CÓ (tiền lệ): `assets/data/freq_ja.txt`, **`assets/data/ja_zh_false_friends.txt`** (Kanji-Delta dev đã bundle list curated) → bundle `onomatopoeia_ja.*` cùng cách.
> - Word detail render nghĩa/sense: `lib/features/translate/word_detail_sheet.dart` (`_SensesSection` l.539) → **điểm chèn chip Decoder**.
> - SRS + distractor: `lib/data/providers/srs_tier_session_provider.dart`, `lib/data/services/mcq_distractor_service.dart` (reuse cho **rule-tagged distractor** = minimal pair). card_examples cho neo ngữ cảnh. Save→SRS: `save_to_deck_sheet.dart`.
> - Tokenizer JP (kuromoji/NLTokenizer) — dùng cho detect trong câu.

---

## 1. Problem / JTBD

**擬態語/擬音語 (オノマトペ) là job khác biệt cao nhất của segment Đài** (jtbd-roadmap):
- **Hán tự cho 0 trợ giúp** (kana thuần) → siêu năng lực người Đài không áp được.
- **Khoảng trống loại hình:** tiếng Trung có 擬声詞 (âm thanh) nhưng **gần như không có phạm trù 擬態語** (trạng thái) → L1 không có "ngăn" để neo → cảm giác **"毫無邏輯"** → học vẹt → bỏ (Dcard).
- **Validate academic (Cao):** người Trung *chưa* học tiếng Nhật đoán voiced/unvoiced size-symbolism ở mức **ngẫu nhiên**; người Trung *đã* học thì làm được → **không transfer, nhưng học được** (PubMed 2007; Hamano 1998; Feng & Tamaoka).
- Trớ trêu: high-frequency đúng ở anime/manga (nội dung persona A1) + bị thi JLPT.

**JTBD:** "Đừng bắt tôi học vẹt 4500 từ ngẫu nhiên — **giải mã luật âm** để tôi *đoán* được nghĩa từ thành phần âm." **Emotion:** biến **"毫無邏輯 bực bội" → "à, có luật!"** (nhẹ nhõm + mastery).

## 2. Thesis + Feasibility
オノマトペ *cảm giác* tùy tiện nhưng **có hệ thống âm-tượng (音象徴) học được** (Hamano). Không app/đối thủ nào biến thành **vòng "decode + SRS"** (Tofugu chỉ intro rồi liệt kê ABC; Onomappu = video). → **Gap thật + differentiation cao.** Data: JMdict `on-mim` (~1,298, license EDRDG/CC) làm nền + list curated. Non-gated.

## 3. Content model — BẢNG LUẬT ÂM-TƯỢNG (lõi decoder, có tier tin cậy)

| Luật | Nghĩa | Tin cậy | Minimal pair |
|---|---|---|---|
| **① Voicing 清音/濁音** (flagship) | thanh (k/s/t/h) = nhỏ/nhẹ/mịn/sạch · đục (g/z/d/b) = to/nặng/thô/bẩn | **Cao (categorical)** | ころころ↔**ご**ろごろ · きらきら↔**ぎ**らぎら · とんとん↔**ど**んどん |
| **② Lặp ABAB** | lặp/liên tục (vs dạng đơn) | **Cao** (~42% lexicon, Kadooka) | にこにこ (cười liên tục) vs にこり (một cái) |
| **③ っ (促音)** | đột ngột/sắc/cắt gọn + nhấn | **Cao** | ぴたり vs ぴったり · はっと (chợt nhận ra) |
| **④ り cuối** | một hành động dứt khoát, nhẹ nhàng | TB-Cao | ふわり (một cái phất) vs ふわふわ |
| **⑤ ん cuối** | ngân/dư âm | TB | どすん (thịch có dư âm) |
| **⑥ Nguyên âm dài ー** | kéo dài/chậm | TB-Cao | すー (thở dài) vs す |
| **⑦ Nguyên âm a/i** | a=to/rộng · i=nhỏ/sắc | TB (nhãn "thường, không luôn") | ぱたぱた vs ぽたぽた |
| **⑧ Họ phụ âm** (p=cute/nảy — ngoại lệ; s=mượt; k=cứng) | — | TB | ぴかぴか vs かちかち · さらさら |

**Taxonomy:** 擬音語 (âm) / 擬態語 (trạng thái) / 擬情語 (cảm xúc).
**⚠️ Decode ở cấp MORPHEME/ROOT** (root + lặp/hậu tố), **KHÔNG per-ký-tự** (Hamano: cùng âm khác nghĩa theo vị trí). Hiện **tier tin cậy** (①②③ chắc; ⑤⑥⑦⑧ "xu hướng") — **không over-claim** kẻo mất uy tín.

## 4. Scope
- **A. Detect + flag:** phát hiện オノマトペ trong dịch/Content → chip "🔵 擬態語 — Hán tự không cứu, đây là luật âm".
- **B. Decoder chip (Word Detail):** breakdown root + luật áp dụng (きらきら = lặp của きら "ánh" → lấp lánh liên tục) + **minimal pair** (thanh↔đục) + tier tin cậy.
- **C. Minimal-pair deck/drill:** học theo **cặp/họ âm** (ころ/ごろ; パタ/バタ/ピタ/ビタ) + **bộ 4 hậu tố per root** (X / Xっ / Xり / XX) thay vì bảng ABC.
- **D. SRS rule-tagged distractor:** khi ôn, distractor = **anh em minimal-pair** (cặp voiced/unvoiced hoặc っ/り/XX) → ép luật âm vào mỗi lần ôn.

## 5. Implementation guide (cho session code)
### 5.1 Data (asset bundle — tiền lệ `ja_zh_false_friends.txt`)
- `assets/data/onomatopoeia_ja.json`: mỗi entry `{ surface, reading, category(擬音/擬態/擬情), root, voiced_pair, reduplicated:bool, gloss_vi, gloss_en, rules:[voicing/redup/tsu/ri...], confidence }`.
- **Dựng:** base = JMdict `on-mim` (gloss + coverage ~1,300) → **augment**: (a) derive voiced pair programmatically (だ↔た, が↔か…), (b) regex ABAB + っ/り/ん từ kana, (c) LLM-assisted phân loại 擬音/擬態/擬情 + root, QA tay theo Hamano. (Open supplement: `sph-mn/nihongo` ideophones.csv CC-BY-SA-4.0.)
- Attribution license vào `LicenseRegistry` (mẫu freq v1.8).
### 5.2 Detect
- **Hybrid:** (a) lookup `onomatopoeia_ja` + JMdict on-mim (từ đã biết) → primary; (b) **heuristic** (ABAB kana + đuôi っ/り + theo sau bởi と) → fallback bắt **từ mới/nonce** khi scan câu/Content.
### 5.3 UI
- Chip Decoder trong `word_detail_sheet` (cạnh `_SensesSection` l.539): root + luật + minimal pair (nút phát audio 2 vế — reuse TTS `speakWord`). Tier tin cậy = badge "chắc/xu hướng" (AppColors token).
### 5.4 Deck/SRS
- Deck "オノマトペ theo họ âm"; distractor MCQ từ minimal-pair sibling (extend `mcq_distractor_service`). Card lưu qua `saveCardToDeck`.

## 6. Files — reuse vs new
| File | reuse/new |
|---|---|
| `assets/data/onomatopoeia_ja.json` + pubspec | **new** (data) |
| `onomatopoeia_service.dart` | **new** (detect + decode ở root) |
| `word_detail_sheet.dart` | edit (chip Decoder) |
| `mcq_distractor_service.dart` | edit (rule-tagged distractor) |
| `srs_tier_session_provider.dart` / deck | edit (deck họ âm) |
| tokenizer (kuromoji/NLTokenizer) | reuse (detect trong câu) |

## 7. Data model
- **KHÔNG migration bắt buộc** — dùng asset + `saveCardToDeck` sẵn có. (Tùy chọn cột `deck_cards.onomatopoeia_root` nếu cần group deck nhanh → migration nhỏ, cân sau.)

## 8. Acceptance Criteria
1. Tra きらきら/ごろごろ/どきどき → chip Decoder hiện root + luật đúng + minimal pair + audio 2 vế.
2. Detect: ≥ list on-mim nhận đúng; heuristic bắt được ≥1 nonce ABAB không có trong list (không false-positive quá mức trên từ thường).
3. SRS distractor = minimal-pair sibling (không random).
4. Tier tin cậy hiển thị đúng (①②③ "chắc", ⑤⑥⑦⑧ "xu hướng") — **không claim 100%**.
5. `flutter analyze` sạch; `check_i18n` PASS 18 locale.

## 9. Analytics (snake_case; impression+action+exit; KHÔNG log text)
`onomatopoeia_flag_shown {category}`, `decoder_expand`, `minimal_pair_play`, `onomatopoeia_deck_start/complete {words}`, `onomatopoeia_distractor_used`.

## 10. i18n (×18) — nhãn 8 luật + taxonomy + tier tin cậy + "Hán tự không cứu — đây là luật âm" + nút minimal pair. `check_i18n` bắt buộc.

## 11. Blockers / Dependencies
- **Non-gated kỹ thuật.** Phụ thuộc **dataset** (§5.1) — là rủi ro chính (build gap: không nguồn mở nào có sẵn sound-symbolism decomposition → phải tự dựng). Reuse: Kanji-Delta asset pattern, mcq_distractor, TTS.

## 12. Open Questions
1. Dùng 小野正弘 4500辞典 (thương mại, phủ rộng nhất) hay tự dựng từ JMdict on-mim + open CSV + LLM? (đề xuất: tự dựng ~500-800 phổ biến trước, license sạch.)
2. Dual-sense (phonomime vs phenomime của cùng từ — Feng & Tamaoka: học độc lập) → **quiz 2 nghĩa tách riêng**, không giả định transfer.
3. Ngưỡng heuristic detect (chống false-positive trên từ lặp thường).

## 13. ⚠️ Gotchas / lưu ý
- **Decode ở ROOT, không per-ký-tự** (cùng âm khác nghĩa theo vị trí — Hamano).
- **Tier tin cậy bắt buộc:** ①voicing ②lặp ③っ = "chắc"; ⑤⑥⑦⑧ = "xu hướng, không luôn" — over-claim = mất uy tín (nguồn academic cũng hedge).
- **Dual-sense tách quiz** (phonomime/phenomime độc lập).
- License data: JMdict EDRDG + sph-mn CC-BY-SA → attribution `LicenseRegistry`; tránh copy 辞典 thương mại.
- i18n 18 locale · AppColors token · KHÔNG log text · **code-reviewer hard gate**.

## 14. Build sequence (CLAUDE.md)
1. ✅ **[DONE 2026-08-20] `assets/data/onomatopoeia_ja.json` — 1,393 entry, 2 TẦNG:**
   - **Tầng "đã duyệt" (`source: curated`, 134):** decode đầy đủ (root + cặp + gloss_vi/en + luật + tier `high`/`med`). 111 cặp `voiced_pair` resolve nội bộ → minimal-pair UI chạy ngay.
   - **Tầng "coverage" (`source: jmdict`, 1,259, `confidence: low`, `needs_qa: true`):** kéo full JMdict `on-mim` (1,334 unique) → có `gloss_en` + tự suy `rules`/`root`/`reduplicated`/`voiced_pair` bằng máy. **CHƯA có `gloss_vi`.**
   - **Quy tắc dùng 2 tầng (cho session code):** **detect/flag** dùng CẢ 2 tầng (phủ rộng); **chip Decoder "chắc"** chỉ hiện khi `confidence != low` (từ đã duyệt) — từ coverage chỉ hiện nghĩa EN cơ bản + nhãn "chưa kiểm định", **không claim luật**.
   - License sạch: gloss_vi + decode tự viết (CC0); word list + gloss_en từ **JMdict/EDRDG (CC BY-SA)** → đăng ký attribution `LicenseRegistry`. Không chép từ điển thương mại.
   - **Nợ còn lại:** (a) nâng dần coverage → curated (dịch gloss_vi + QA + gán 擬音/擬態/擬情); (b) câu ví dụ Tatoeba (CC BY). File tự bundle qua glob `assets/data/` (không sửa pubspec).
2. `onomatopoeia_service` (lookup + decode-at-root + heuristic fallback).
3. Chip Decoder trong Word Detail (root + luật + minimal pair + audio + tier).
4. Deck họ âm + SRS rule-tagged distractor (extend mcq_distractor).
5. i18n ×18 → analytics → code-reviewer → sim (きらきら/ごろごろ/nonce).
