---
name: Mazii Community in-app voice rules
description: Rule-set chỉnh sửa content cho Mazii Community in-app post — rút từ 28 review của Leader MKT trên sheet Content distribution (T5/2026)
type: feedback
---

# Mazii Community Voice — Content Rules

> **Cập nhật:** 06/05/2026 | **Nguồn:** Leader MKT - LuongTD review 28 row trên Content distribution sheet (concept_full_dump.json), Copywriter consolidate
> Khác `brand-voice-mazii.md` (voice trên Social Media kênh Mazii owned) — đây là rule riêng cho **post seeding trong app Mazii Community** (peer voice giả lập user thật post trong cộng đồng).

---

## Why riêng

Mazii Community là chỗ user thật post hỏi/share. Content seeding ở đây mặc định **Peer Voice 100%** (zone 🔴 Peer-Only) — mọi dấu vết "brand" hoặc "marketing" đều phá tin cậy. Reviewer Leader MKT đã catch 28 vi phạm trong wave đầu — đây là playbook để Copywriter (và skill khác gọi tới) tự apply trước khi push lên sheet.

---

## A. Tiêu đề (post_title)

| ID | Rule | Why | How to apply |
|---|---|---|---|
| A1 | KHÔNG dùng dấu gạch ngang dài `—` (em-dash) trong tiêu đề | User thật ko gõ em-dash. Hiện rõ là content marketer viết. | Replace `—` → dấu phẩy / dấu `-` ngắn / viết lại tự nhiên |
| A2 | Viết tiêu đề như đang nói thật, không structure marketing | "6 tháng N3→N2, ace nào cmt 'em' xuống" = giả. Reviewer rewrite: "13 tháng từ N3 lên N2 có kịp ko ạ, ace cho e xin ít động lực vs =((((" | Hook bằng vulnerability thực + xin help cụ thể. Cho phép emoji/teencode (`vs`, `ạ`, `=((((`, `:v`, `huhu`, `hic`, `ét o ét`) |
| A3 | Thay mũi tên `→` bằng `=>` hoặc viết chữ | `→` là ký tự copywriter type. User thường gõ `=>` | Replace `→` → `=>` |
| A4 | Tiêu đề KHÔNG dùng làm CTA | Không kiểu "ace nào cùng đợt cmt 'em' xuống nha" | Tiêu đề là câu hỏi/than/share, CTA chỉ trong body |

**Mẫu tiêu đề chuẩn (do reviewer rewrite):**
- `13 tháng từ N3 lên N2 có kịp ko ạ, ace cho e xin ít động lực vs =((((`
- `Còn mỗi 6 tháng để nộp MEXT mà chưa chắc đậu N2 em áp lực quá hic`
- `Cho em hỏi cách phân biệt ~とともに vs ~につれて ace khai sáng giúp em vs`
- `Hỏi em ôn như vậy có ổn chưa ạ, mng cho em xin góp ý`
- `ét o ét em mãi ko phân biệt được 人 入 大 太 犬`
- `3 mẫu email keigo báo trễ deadline cho các bác tham khảo :v`
- `Góc xin kinh nghiệm...`

## B. Brand voice — Mazii ecosystem

| ID | Rule | Why | How to apply |
|---|---|---|---|
| B1 | KHÔNG nhắc "buddy Mazii" trong tiêu đề và caption | "Buddy Mazii" là internal/brand term, user thật ko dùng | Remove mọi instance |
| B2 | Khi mention sách → ghi "sách gì cũng được" hoặc bỏ qua | Câu "(sách app gì cũng được)" mở cửa cho user reply tag app khác → cannibalization | Loại "app" khỏi cụm "sách app gì cũng được". Giữ "sách gì cũng được" |
| B3 | KHÔNG suggest user DM nhau | Mazii Community CHƯA có tính năng DM giữa users | Replace mọi "ib em nha", "cmt 'em' để mình add", "DM"... bằng "comment xuống đây" hoặc "share lên cộng đồng" |
| B4 | Verify feature trước khi Trojan Horse | Reviewer flag feature claim sai (vd "nhắc lặp lại ngắt quãng") | Check feature thật trong app trước khi promote — feature nào confirmed mới đưa vào |

## C. Từ ngữ Mazii-standard

| Từ Anh / sai | Thay bằng | Ghi chú |
|---|---|---|
| `flashcard`, `bộ thẻ`, `deck`, `card` | **`sổ tay`** | UI Mazii là "Sổ tay từ vựng" |
| `desk` (Mazii) | **`thư mục`** | Mazii UI |
| `mock`, `mock test` | **`thi thử`** / **`luyện đề`** | |
| `grammar` | **`ngữ pháp`** | |
| `panic` | **`hoảng`** / **`cuống`** | |
| `template` | **`mẫu`** | |
| `tag` | **`gắn`** / **`gắn thẻ`** | |
| `share` | **`chia sẻ`** | |
| `add` (vào sổ tay) | giữ nguyên `add` được nếu peer-language | Case-by-case |

**Rule chung C1:** KHÔNG chêm tiếng Anh trong tiếng Việt. Cho phép thuật ngữ tên riêng (JLPT, MEXT, N1-N5, kanji 漢字, app name) và teencode (`oki`, `oke`, `vs` = với, `mng`, `ace`).

## D. Tone Peer Voice

| ID | Rule | Why |
|---|---|---|
| D1 | Hook bằng vulnerability thật, không drama-hoá | "huhu em chọn nguyện vọng đầu sai là khổ 2 năm" → quá kịch. Thay bằng "em đang lo quá ace ơi" hoặc "cảm ơn ace trong cộng đồng nhìu" |
| D2 | KHÔNG hứa hẹn future ("em hứa sau khi đậu sẽ share lại") | Nghe ko tự nhiên, fake | Bỏ câu hứa, để mở thoải mái |
| D3 | Đang lo thật → xin lời khuyên thật | "phải xin lời khuyên chứ, đang lo lắng mà" — show panic mode |
| D4 | Greeting tự nhiên: "Chào ace trong cộng đồng" | Không "Hi ace", không "Hi mn". "Hi" là Anglicism |
| D5 | CTA trong body tự nhiên, không list 3 câu hỏi | Một post một vấn đề. CTA chuẩn: "ace nào biết giải thích giúp em vs", "mng cho em xin góp ý" |

## E. Content vocab/grammar post

| ID | Rule |
|---|---|
| E1 | Khi share từ vựng → kèm **nghĩa + phiên âm** (hiragana/romaji) |
| E2 | Ví dụ phải nằm trong caption chính, KHÔNG đẩy xuống reply |

## F. Format

| ID | Rule |
|---|---|
| F1 | Cách dòng từng ý — KHÔNG viết một cục |
| F2 | Mỗi ý 1-2 dòng, blank line giữa ý |

## G. Persona consistency

| ID | Rule |
|---|---|
| G1 | Giữ chi tiết match persona role. Vd: persona giáo viên không nói "cô" trong cụm sai role |
| G2 | Tránh trùng ý tưởng giữa các personas (check pillar+topic_id+hook_angle trước khi finalize) |

## H. Timing context (T5/2026)

- Kỳ thi JLPT T7/2026 đang tới — content nên lái qua "trượt T12/2025 chuẩn bị thi lại T7", "ôn nước rút", "lo trượt lại". Avoid content giả định kỳ thi xa (T12).

---

## I. Product feature constraints (Mazii Community in-app)

| ID | Rule | Why |
|---|---|---|
| I1 | KHÔNG `@user` mention / "tag tên xuống" | Mazii Community CHƯA có @mention. Chỉ có comment + reply. Pattern "@[#8 Minh Tú]" hoặc "tag bạn cùng đợt xuống" KHÔNG thực hiện được trong product → user thấy là biết content "công nghiệp". Peer-pull qua comment list, không qua @mention. |
| I2 | KHÔNG save/bookmark CTA | Mazii Community chỉ có like + comment, KHÔNG có save. `engagement_target` chỉ dùng 2 giá trị: `comment` (mời thảo luận) hoặc `like` (post info nhanh). Utility/list post (30 từ vựng…) → `comment` (mời bổ sung), không phải save. |
| I3 | KHÔNG DM giữa users | (đã list ở B3) — Reinforce: Mazii Community không có DM. Replace mọi "ib em", "DM em", "inbox riêng" bằng "comment xuống đây". |

## J. CTA theo persona role

Tránh default 1 template "X cmt xuống nha" cho mọi persona. Pick ending fit persona role:

| Persona role | Voice signal | Ending pattern |
|---|---|---|
| **Lurker** (TTS Tuấn Kiên IT, Đức Thắng office) | Ngại engagement, raw practical | KHÔNG ask CTA mạnh. "Em chia sẻ thông tin để ai cần dùng", "mỗi cty một văn hóa, em chỉ kể của em" |
| **Helper teacher/senior** (Cô Mai giáo viên, Minh Tú/Hoàng Nam N1 senior) | Authoritative | Observation/reflection cá nhân, hoặc soft pro invitation. "Đó là quan sát của mình từ N năm…" |
| **Asker** (Thị Hương TTS, Thu Hằng đoàn tụ) | Vulnerability natural | Kết bằng nỗi lo + cảm xúc. KHÔNG cần "comment xuống nha". "Em chỉ cần biết em không một mình ạ", "Em cảm ơn ace nhiều ạ huhu" |
| **Sharer** (Minh Anh, Lan Phương) | Peer-pull tự nhiên | Câu chuyện cá nhân + chỗ trống cho ai cùng cảnh. "Em viết xuống đây cho em là chính, ai cùng cảnh đọc đến đây em đoán cũng đang cảm giác như em" |
| **Creator otaku** (Ngọc Anh) | Playful Gen Z | Otaku slang, không CTA template. "Cùng khóc Asuka 卒コン thì hú nhau qua reply nha ʕ•ᴥ•ʔ" |

**Audit rule:** Đọc 10 ending liền nhau trong wave content. Nếu ≥3 cùng pattern "X cmt xuống nha" hoặc "…mn nha" → rewrite vary.

## K. Logic post — 1 vấn đề per post

Trộn 2 pain points trong 1 post tạo mâu thuẫn nội tại — solution của 2 vấn đề khác nhau không cùng giải. Vd lỗi đã xảy ra: mở đầu hỏi "TTS cùng đợt T11/2026 lập group online" (lo trước bay) nhưng body kể "tối lớp giải tán em ngồi 1 mình ăn cơm hộp" (cô đơn TẠI trung tâm HN) → group online không giải quyết cô đơn tại trung tâm.

**How to apply:** Trước khi viết, định nghĩa rõ 1 pain point + 1 solution ask. Body story phải support đúng pain point đó. Nếu draft bị trộn 2 vấn đề → tách thành 2 post riêng.

## L. Anglicism — extended list

Bổ sung Section C/C1: ngoài vocab swap đã list, KHÔNG dùng các từ internal/marketing trong content user-facing:

| Cấm | Thay bằng |
|---|---|
| `peer voice` | `kinh nghiệm thật` / `câu chuyện thật` / `lời từ chị đi trước` |
| `shadow` | `nói lặp lại theo` / `nghe rồi nói theo` |
| `skim` / `scan` (đọc) | `đọc lướt` / `đọc tìm từ khóa` |
| `buzzword` | `từ thời sự` / `từ đang được dùng nhiều` |
| `anchor`, `ramp`, `burst` | KHÔNG dùng (internal lingo) |
| `cohort` | (bỏ) hoặc `đợt`, `nhóm` |
| `pre-departure` | `trước khi bay` |
| `give-take` | `chia sẻ qua lại` |
| `trojan horse` | (bỏ — internal concept) |
| `framework` | `khung` / `cách làm` |

**Cho phép giữ tiếng Anh:**
- (a) Quá quen tai user VN: `app`, `group`, `comment`, `online`, `fb`, `story`, `IG`, `oki`, `vibe`
- (b) Thuật ngữ chuyên ngành không có từ Việt: `JLPT`, `N2/N3/N5`, `MEXT`, `EPA`, `TTS`, `Tokutei Ginou`, `IT`, `dev`, `PM`, `SaaS`, `AI`, `keigo`
- `cmt` (chấp nhận viết tắt)
- `nemawashi` giữ JP nếu cần thiết, kèm giải thích Việt

---

## Workflow apply rule

1. **Mechanical pass** (regex-replaceable): vocab swap (C), em-dash & arrow (A1, A3), buddy mazii (B1), DM suggestion (B3), Anglicism (C1).
2. **Manual rewrite pass** (cần judgment): tiêu đề tự nhiên (A2), hook vulnerability (D1), bỏ hứa (D2), CTA (D5), cách dòng (F1), kèm nghĩa+phiên âm (E1), examples in-caption (E2).
3. **Persona+timing pass**: G1, G2, H — flag để leader review.

## When to invoke

- Mọi lúc Copywriter draft / edit content cho Mazii Community in-app post (concepts trong sheet `Content distribution`, hoặc bất kỳ context "post seeding cộng đồng" nào).
- Brand-auditor compliance gate khi review draft trước khi push lên sheet.
- Skill `the-evil` dùng làm checklist khi challenge content draft.
