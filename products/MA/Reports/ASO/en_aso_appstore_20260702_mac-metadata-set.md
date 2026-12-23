# Mazii macOS — Bộ Metadata App Store (EN primary)

> **Report Date:** 02/07/2026
> **Period:** N/A (asset production — không gắn kỳ)
> **Nguồn:** App Store Connect (app id 933081417, analytics device split — verify 2 lần), App Store listing hiện hành (verbatim), review data (ASC), knowledge-base (product/global, feature-gating, packages-pricing, positioning-global/jp), khảo sát đối thủ Mac App Store (web, 07/2026)
> **Sản phẩm:** Mazii (MA)
> **Phân tích bởi:** UA & ASO Producer (AI-assisted) — quy trình multi-agent (research đối thủ → 3 phương án → chấm → phản biện keyword/policy/over-claim) → **The Evil (Sharp, 5C/4M/3m)** → revise theo bằng chứng cứng
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Xác minh phiên bản macOS (đã kiểm)

- Bản Mac của Mazii **đã live**: App Store liệt kê **Mac (macOS 11.0+)** trong danh sách thiết bị hỗ trợ (cùng iPhone/iPad/Apple Vision). Mac App Store dùng **metadata riêng, tách khỏi iOS** (Name, Subtitle, Keywords, Description, What's New, Promotional Text set per-platform).
- **Lượt tải Mac nhỏ và biến động theo kỳ** (First-time download, ASC):
  - Tháng 5/2026 (tháng đủ dữ liệu gần nhất): **Desktop 40 lượt = 0.3%** (iPhone 11.729 = 94.2%, iPad 682 = 5.5%).
  - Cộng dồn theo ngày 16/04–30/06 (có ngày thiếu dữ liệu): Desktop ≈ 204.
  - → Con số phụ thuộc cửa sổ đo; **thực chất Mac chiếm ~0.3–1.5% installs**, tuyệt đối rất nhỏ (~vài chục/tháng).

**Hệ quả về cách dùng bộ metadata này (quan trọng):** vì volume Mac nhỏ **và Mac App Store KHÔNG hỗ trợ A/B test (Product Page Optimization / Custom Product Pages chỉ có trên iOS/iPadOS)**, đây là bộ **"làm một lần cho chuẩn" (set-and-forget)**, KHÔNG phải kênh để tối ưu lặp. Không nên dồn nguồn lực lớn; chọn 1 phương án mỗi field, publish, để đó. Ưu tiên nguồn lực ASO vẫn nằm ở surface iOS (~94%).

---

## 1. Tóm tắt

- **Chiến lược:** reframe Mazii từ *"từ điển bỏ túi"* → **"bàn học tiếng Nhật trên Mac"** (đọc PDF/tài liệu/ảnh ngay trên màn hình, học đề/flashcard trên màn hình lớn, tra cạnh cửa sổ làm việc). Khác biệt bền: **kho từ lớn (1,000,000+ mục — theo listing iOS hiện hành)** + **gói đủ dictionary/grammar/JLPT/flashcards/news/community trong 1 app**.
- **Deliverable:** đủ 6 field cho listing macOS EN, mọi số ký tự đã verify bằng script.
- **Đã siết sau phản biện:** bỏ số "500 đề JLPT" (mâu thuẫn KB — xem §5), bỏ superlative "the largest/most comprehensive" (giữ số 1,000,000+ như fact từ listing iOS), bỏ claim tuyệt đối "đối thủ chỉ là từ điển" (đổi sang execution-based), làm mềm sync (gắn Premium), bỏ khung A/B (Mac không hỗ trợ).

**Lưu ý áp dụng:** ASC không có API ghi metadata → các block dưới ở dạng **copy-paste sẵn dùng**; dán vào tab **macOS App → English → App Store Information** trong ASC.

---

## 2. Keyword Strategy (Mac) — 3 field indexed, không trùng token

**Nguyên tắc:** Apple index **Name + Subtitle + Keywords** (Description KHÔNG index). Không trùng token giữa 3 field.

| Keyword | Đặt ở | Cơ sở |
|---------|-------|-------|
| japanese dictionary | Name | Head term category — mọi đối thủ Mac target. Field index nặng nhất. |
| words / grammar / jlpt | Subtitle | `1M+ Words` = số mục (fact từ listing iOS); `grammar` + `jlpt` = intent cao, ít cạnh tranh trên Mac. |
| kanji, furigana | Keywords | Intent giải mã kanji + đọc chữ có ruby trên màn hình. |
| ocr, mac | Keywords | ⚠️ **Giả định intent (chưa có volume tool cho Mac App Store).** `ocr` khớp feature tra ảnh/PDF; `mac` bắt truy vấn "...mac". Cheap, ít cạnh tranh — nhưng là **giả thuyết**, không phải data-driven. |
| translate, handwriting, flashcards, srs | Keywords | Parity feature có thật (SRS riêng — KHÔNG nhắc Anki). |
| vocab, stroke, hiragana, katakana, nihongo | Keywords | Mở rộng tệp beginner + self-reference (listing EN catch-all). |

**Đánh đổi đã ghi rõ:** bỏ `reader` (mơ hồ) + `romaji` (lệch tệp JLPT) để nhường chỗ `ocr`/`mac`/`srs`. Vì Mac không A/B được, coi đây là lựa chọn 1 lần; nếu sau ~8–12 tuần ranking không lên với `mac`/`ocr` thì đổi về `reader`/`radical` (đo thô, không tách được nguyên nhân).

---

## 3. Bộ Metadata đề xuất (macOS · English)

### 3.1 App Name — 26/30

> **Hiện tại (kế thừa iOS):** `Mazii Japanese Dictionary JLPT` (30/30)
> **Đề xuất (Mac):** `Mazii: Japanese Dictionary`

- Giữ head term `japanese dictionary` (index nặng nhất). `JLPT` chuyển xuống Subtitle (vẫn index) → tránh trùng token, giải phóng Name.
- **Variant B:** `Mazii Japanese Dictionary JLPT` — đồng bộ 100% tên iOS nếu ưu tiên nhận diện xuyên nền tảng (đánh đổi: `JLPT` trùng Subtitle).

### 3.2 Subtitle — 25/30

> **Hiện tại (kế thừa iOS):** `Grammar & Flashcard, Vocab`
> **Đề xuất (Mac):** `1M+ Words, Grammar & JLPT`

- 3 root index mới, không trùng Name. `1M+` là proof CTR (số mục theo listing iOS). `grammar`/`jlpt` = differentiator + intent.
- **Variant B (kéo `kanji` lên field index):** `Kanji, Grammar & JLPT Practice` (30/30) — nếu dùng B thì bỏ `kanji` khỏi Keywords, thêm 1 term khác.

### 3.3 Keywords — 98/100 (13 term, không trùng token, không space thừa)

```
kanji,furigana,translate,handwriting,vocab,flashcards,stroke,hiragana,nihongo,katakana,ocr,mac,srs
```
Không chứa: brand đối thủ, `app/apps/free`, `camera`, `anki`, token đã có ở Name/Subtitle. (`ocr`/`mac` là giả định intent — xem §2.)

### 3.4 Promotional Text — 162/170 (đổi được không cần review)

```
Not just a dictionary — the complete Japanese study desk. Look up from any text, PDF, or screenshot. Grammar, JLPT mock tests, flashcards & community, all on Mac.
```

### 3.5 Description — 2507/4000 (KHÔNG index → viết cho người đọc)

```
You're reading a Japanese PDF and the kanji won't come. You're deep in a work doc when a word slips by. You're prepping for JLPT with five apps open across your screen. There's a better way — and now it lives on your Mac.

Mazii turns your desktop into a Japanese study desk: the dictionary, grammar, mock tests, flashcards, news, and community you need, all in one window beside whatever you're reading.

OVER 1,000,000 DICTIONARY ENTRIES
More than 1,000,000 entries, each with native audio, clear example sentences, and deep kanji breakdowns (ON/KUN readings, radicals, stroke order) — finally with room to breathe on a big screen.

LOOK UP ANYTHING ON YOUR SCREEN
No more retyping what you're reading. Pull words straight out of images, screenshots, and PDFs with image lookup. Or search by handwriting (draw the kanji with your trackpad), by voice, or by typing — fast, keyboard-driven lookup while your textbook, browser, or video call stays open right next to it.

GRAMMAR SEARCH
Stuck on a grammar point? Search structures and patterns from N5 to N1 with clear explanations and example sentences — so you understand the whole sentence, not just the words.

FLASHCARDS WITH SPACED REPETITION
Build personalized flashcards with spaced repetition (SRS) that resurface words right before you'd forget them. With Premium, your vocab notebook syncs across iPhone, iPad, and Mac.

JLPT MOCK TESTS
Practice with full mock tests for every level, N5 through N1 — on a full screen with a real keyboard. Sit down, focus, and work through a complete test the way the exam actually feels.

READ REAL JAPANESE
Read Japanese news graded to your level, right in the app — long-form reading is simply more comfortable on a wide screen.

LEARN FROM SENPAI
A built-in community where learners ahead of you share notes and answers on tricky words and grammar. Comment threads read far better on a desktop than a phone.

AI HELPER
An AI assistant to help translate, review your grammar, and practice your pronunciation (AI plan) — handy alongside your homework or work in the next window.

EVERYTHING IN ONE WINDOW
Mazii brings your dictionary, grammar search, JLPT mock tests, flashcards, graded news, and senpai community together in one desktop app — your whole Japanese study workflow, on your Mac.

Made for foreigners living and working in Japan, JLPT candidates, self-learners, and anyone reading Japanese on their Mac every day.

Download Mazii for Mac and keep everything you need to learn Japanese in one window.
```

### 3.6 What's New (release note ra mắt Mac) — 664/4000

```
Mazii is now on Mac.

The Mazii Japanese study app now runs natively on your desktop — the same 1,000,000+ dictionary, grammar search, flashcards, JLPT mock tests, graded news, and community, now on a big screen with a full keyboard.

What Mac makes better:
- Look up Japanese straight from images, screenshots, and PDFs on your screen — no retyping.
- Read the news and sit full JLPT mock tests in comfort on a wide screen.
- Keep Mazii open beside your textbook, browser, or work — look up without leaving what you're doing.
- With Premium, your vocab notebook syncs across iPhone, iPad, and Mac.

Thanks for studying with us. Ganbatte — glad to be on your desk.
```

---

## 4. Guardrails đã tuân thủ

| # | Guardrail | Xử lý |
|---|-----------|-------|
| 1 | Mac không có camera | OCR reframe thành "images, screenshots, and PDFs on your screen". Không "point camera at signs". |
| 2 | Sync đôi khi fail + free chỉ 1 thiết bị | Sync gắn rõ **"With Premium"** (free = 1 device concurrent → multi-device là quyền Premium). Không dùng flawless/instant/seamless. |
| 3 | Tốc độ chỉ parity Jisho | Chỉ "fast, keyboard-driven lookup". Không superlative so sánh. |
| 4 | Không Anki integration | Flashcards = SRS riêng của Mazii. |
| 5 | Không tên đối thủ | Không xuất hiện brand nào. |
| 6 | AI chưa mạnh (review) | AI xếp block thấp, dùng "help/review/practice", không superlative. |
| 7 | Free có ads | Không claim "ad-free". |
| 8 | **Bỏ superlative "largest/most comprehensive"** | Chỉ giữ **số fact "1,000,000+ entries"** (theo listing iOS đang live), KHÔNG claim "the largest you can put on a Mac" (so sánh entry-count đối thủ không đồng chuẩn, không verify được). |
| 9 | **Bỏ claim tuyệt đối về đối thủ (KB Rule 8)** | Đổi block "MORE THAN A DICTIONARY / most dictionaries stop at lookup" → **"EVERYTHING IN ONE WINDOW"** (assert scope của Mazii, KHÔNG khẳng định đối thủ thiếu gì). Lý do: Nihongo/Yomiwa (native Mac) cũng có OCR/flashcards/community-lite → không được giả định feature-gap. |
| 10 | Trademark bên thứ ba | "Zoom call" → "video call". |

---

## 5. Rủi ro & việc cần xác nhận TRƯỚC khi publish

- **[BLOCKER] Screenshot Mac chưa có.** Apple bắt buộc ≥1 screenshot đúng size Mac (**1280×800 / 1440×900 / 2560×1600 / 2880×1800**, 16:10) mới submit được — screenshot iOS KHÔNG dùng được. **Metadata một mình KHÔNG publish được listing.** Chủ sở hữu: `designer-aso` / `ua-aso-producer`. Cần chốt số frame + ngày (chưa ước lượng trong report này).
- **[XÁC NHẬN VỚI PRODUCT] Số đề JLPT.** KB (`feature-gating.md` L20) ghi **Free 15 đề (3/level) / Premium 100 đề** — theo cách đếm này "100 đề" là **tổng**, mâu thuẫn với listing iOS đang live ("100 per level = 500 total"). Report này **cố tình bỏ số cụ thể** ("full mock tests for every level, N5–N1"). → Product xác nhận con số thật cho bản Mac trước khi ghi "500" hay "100/level".
- **[XÁC NHẬN VỚI PRODUCT] Feature parity iOS→Mac.** Bản Catalyst/Mac đôi khi cắt feature. Cần checklist xác nhận trên bản Mac build thực sự có: image OCR, handwriting (trackpad), community, graded news, AI, đề JLPT, sync. Quảng bá feature không chạy trên Mac = rủi ro reject metadata-accuracy + review 1 sao.
- **Keyword `mac`/`ocr`/`srs`:** giả định intent, chưa có volume data cho Mac App Store. Chấp nhận được vì low-stakes (không A/B được), nhưng là **giả thuyết cần theo dõi ranking**, không phải data-driven.
- **Positioning source hết hạn:** `positioning-global.md`/`positioning-jp.md` ghi *Valid until 30/06/2026* (report viết 02/07 = sau hạn); `positioning-us.md` còn TBD trong khi listing EN chủ yếu phục vụ US. Nên trigger review positioning trước khi dùng làm nền GTM Mac.
- **ROI:** Mac ~0.3–1.5% installs (~vài chục/tháng). Bộ metadata này là "set-and-forget", không đáng đầu tư screenshot/creative Mac quy mô lớn; ưu tiên nguồn lực ASO giữ ở iOS.

---

## 6. Lựa chọn phương án (KHÔNG phải A/B — Mac không hỗ trợ)

Mac App Store không có PPO/CPP → **chọn 1 phương án mỗi field, không test song song.** Các variant dưới là để **cân nhắc chọn**, không phải để chạy A/B:

| Field | Phương án chính (khuyến nghị) | Variant thay thế | Khi nào chọn variant |
|-------|-------------------------------|------------------|----------------------|
| App Name | `Mazii: Japanese Dictionary` | `Mazii Japanese Dictionary JLPT` | Nếu ưu tiên đồng bộ tên với iOS |
| Subtitle | `1M+ Words, Grammar & JLPT` | `Kanji, Grammar & JLPT Practice` | Nếu muốn kéo `kanji` lên field index (bỏ khỏi Keywords) |
| Keyword tail | `…ocr,mac,srs` | `…japanese reader,radical` | Nếu sau ~8–12 tuần `mac`/`ocr` không lên ranking |

Nếu muốn đo hiệu quả: chỉ so sánh **before/after thô sau ≥8–12 tuần**, và nêu rõ **không tách được nguyên nhân** (volume Mac quá nhỏ + không có công cụ split).

---

## 7. Bảng tổng ký tự (verify bằng script)

| Field | Ký tự | Limit | Trạng thái |
|-------|-------|-------|-----------|
| App Name | 26 | 30 | OK |
| Subtitle (A) | 25 | 30 | OK |
| Subtitle (B) | 30 | 30 | OK (sát) |
| Keywords | 98 | 100 | OK (dư 2) |
| Promotional Text | 162 | 170 | OK |
| Description | 2507 | 4000 | OK |
| What's New | 664 | 4000 | OK |

---

## Phụ lục — The Evil (Sharp) đã xử lý thế nào

| Finding The Evil | Verify của em | Hành động |
|------------------|---------------|-----------|
| C1 — "204/1.5%" không tái lập | ĐÚNG. Re-pull ASC: T5 Desktop = 40 (0.3%); "204" là cộng dồn ngày cửa sổ thiếu data | Sửa §0: nêu 0.3–1.5%, ghi rõ cửa sổ + volume nhỏ |
| C2 — A/B/PPO không chạy Mac + volume nhỏ | ĐÚNG. PPO/CPP chỉ iOS/iPadOS; ~40 install/tháng | Bỏ khung A/B → §6 "chọn phương án + set-and-forget" |
| C3 — "500 đề JLPT" mâu thuẫn KB | ĐÚNG một phần (số 500 có trên listing iOS live, nhưng KB ghi 100 tổng → mâu thuẫn thật) | Bỏ số cụ thể; flag Product xác nhận (§5) |
| C4 — "duy nhất all-in-one" bị Nihongo/Yomiwa bác (Rule 8) | ĐÚNG | Đổi sang execution-based, bỏ claim đối thủ (§4 #9) |
| C5 — "largest/1M entries" không nguồn | ĐÚNG một phần (số 1,000,000+ có trên listing iOS live; nhưng "the largest" superlative không verify được) | Giữ số fact, bỏ superlative "largest/most comprehensive" (§4 #8) |
| M1 — feature parity iOS→Mac chưa verify | Hợp lý | Flag xác nhận Product (§5) |
| M2 — thiếu screenshot Mac | ĐÚNG | Nâng thành [BLOCKER] (§5) |
| M3 — keyword mac/ocr/srs là giả định | ĐÚNG | Flag "giả thuyết intent" (§2, §5) |
| m1 — split trôi theo kỳ | ĐÚNG | Ghi kèm cửa sổ + biến động (§0) |
| m2 — sync vs free 1-device | ĐÚNG | Gắn "With Premium" (§4 #2) |
| m3 — positioning hết hạn / US TBD | ĐÚNG | Flag review (§5) |
