# Panji — Bản đồ sản phẩm & công nghệ

> **Report Date:** 22/08/2026 · **Period:** tài liệu tới 20/08/2026 · trạng thái store kiểm trực tiếp 22/08/2026
> **Scope:** Sản phẩm mới thuộc hệ eUp. Trọng tâm: vòng lặp lõi từng bước, **công nghệ đứng sau từng tính năng**, cấu trúc deck/SRS + các chế độ luyện tập, bản đồ gate free/premium, hạ tầng đo lường, và mọi đường tiêu tiền đã biết. Đa nền tảng, đa thị trường.
> **Nguồn:** (1) Google Drive `docs/` của dự án — **73 file .md** + **3 design canvas** (đọc dạng chữ, không dựng hình) + **1 file video ~16MB chưa mở**; đọc qua 14 luồng song song + 1 lượt soi độ phủ. (2) Google Sheet "Bamii | Weekly Report" — tab Weekly Plan (W10→W13), Test 1908 (17 lỗi QA), Test 2108. (3) **Đối chiếu ngoài tài liệu, kiểm trực tiếp 22/08/2026:** App Store 8 storefront (VN · US · JP · TW · KR · CN · HK · SG), Google Play (VN), danh mục App Store Connect của eUp, tra tên "Translii" trên cả hai store, và so nội dung 2 file API của nhà cung cấp.
> **Sản phẩm:** Panji / Bamii (PA)
> **Phân tích bởi:** Claude · **Đã qua phản biện (The Evil):** 6 luồng độc lập, 73 phát hiện — bản này là bản đã sửa. Danh mục sửa ở §16.
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Đọc cùng:** [briefing sản phẩm 21/08](global_research_all_20260821_bamii-product-briefing.md) · [chân dung người dùng 21/08](global_research_personas_20260821_bamii-panji-persona.md). File này **không lặp lại** hai bản đó, và có **rút lại 1 kết luận** của bản 21/08 (xem §12.1).

---

## 0. Chốt (TL;DR — đọc 60 giây)

1. **Vòng lặp lõi đúng như trải nghiệm, nhưng "gợi ý từ liên quan" không phải cái tên nó gợi.** Khối "Suggested vocabulary" là **bộ tách từ chạy trên chính câu vừa dịch**, lọc ra từ nội dung rồi tra nghĩa — không có động cơ gợi ý từ đồng nghĩa/cùng chủ đề. Tính năng collocations bị **DROP 18/08** vì API Mazii/Hanzii không trả dữ liệu collocation có cấu trúc. ⇒ **Không dùng "gợi ý từ liên quan" làm claim.**
2. **Bốn chế độ luyện tập không phải bốn lựa chọn ngang hàng.** Trong phiên ôn chuẩn, chế độ do **trạng thái thẻ** quyết định: thẻ mới → Flashcard, thẻ đang học → trắc nghiệm, thẻ đã thuộc → gõ lại nghĩa. Luyện nói là **tier 4** chạy sau cùng trên 10 thẻ đầu; Nghe có hai dạng. Chỗ được **tự chọn** chế độ là màn "cram" của từng deck.
3. **Mọi tính năng "học sâu" đều chạy trên máy — nhưng bản đồ chi phí CHƯA đóng.** Sáu đường tiêu tiền đã biết (§8), trong đó **hai ẩn số**: model AI dùng cho trích từ hàng loạt ở chế độ Đọc (không file nào nêu tên/giá), và **số lần gọi API từ điển trên mỗi lượt tra**. ⇒ **Chưa được phát biểu "học sâu miễn phí về hạ tầng"** — xem §8.
4. **Đơn giá token vẫn là ô trống, và đây là quyết định nội bộ chứ không phải con số phải đi hỏi bên thứ ba.** Đã mở lại đúng 2 file API của nhà cung cấp: **không file nào có bảng giá** (hai file khác nhau đúng 4 dòng địa chỉ máy chủ). API là hạ tầng của chính eUp ⇒ câu hỏi thật là *"eUp định giá nội bộ bao nhiêu"*.
5. **Bản đồ gate free/premium: một bảng duy nhất ở §9**, kèm 2 ô tài liệu tự mâu thuẫn (camera trực tiếp, chế độ Đọc). Đây là phần Marketing dùng trực tiếp để viết paywall copy và ảnh store — **dùng bảng, không dùng câu văn kể**.
6. **Trần free danh nghĩa 20 lượt/ngày thực tế chỉ còn ~6-7 câu/ngày** — vì bộ đếm quota tăng theo mỗi nhịp gõ. Bản vá tuần 24-30/08 sẽ **nới sức chứa free lên khoảng 3 lần**, nên **tỷ lệ chạm paywall và tỷ lệ mua sẽ giảm cùng lúc với chỉ số dịch**. ⇒ **Phải chốt baseline tỷ lệ mua TRƯỚC ngày phát hành bản vá**, nếu không lần giảm sau đó sẽ bị quy sai nguyên nhân.
7. **Đổi giá KHÔNG cần phát hành app** (giá SKU đổi trên App Store Connect / Play Console). Thứ **không** đổi từ xa được là **ngưỡng quota 20 lượt** — nó khoá cứng trong code, Remote Config có bản sao nhưng cổng chặn không đọc.
8. **Đo lường đã thông đường nhưng mốc vào của phễu tổng đang hỏng.** BigQuery export live 18/08 (dataset `analytics_546420544`), mẻ đầu là bảng ngày 17/08. Event `app_opened` **không bao giờ vào GA4** nên phải đổi mốc vào sang event tự động của GA4 — **con số rơi "~77%" là số tài liệu tự ghi, không nêu cửa sổ và mẫu, chưa dùng được để đặt ưu tiên**.
9. **Cổng định vị Panji vs Mazii/Hanzii (Blocker F) được founder mở 18/08 bằng lệnh làm tính năng** (ja↔zh + phồn/giản). Trong kho **không có văn bản quyết định định vị**, và cùng file ROADMAP vẫn còn 2 chỗ ghi 🔒 chờ Blocker F. Hai cách đọc đều còn mở — xem §15.2.
10. **Đã tra 2 store: KHÔNG có app nào tên "Translii".** Thư mục vendor chứa design canvas Translii (trục Anh→Việt, business English) **cùng chỗ với bản ghi màn hình DeepL** — tức thư mục đó là nơi để tư liệu tham khảo. ⇒ Khả năng cao Translii là **concept/tư liệu của bên thiết kế**, không phải sản phẩm thứ hai. Việc còn lại là **lỗi tài liệu** (một PRD của Panji gọi nó là "đối thủ nghe") và **rủi ro adopt UX từ một thiết kế làm cho trục người dùng khác**.

---

## 1. Vòng lặp lõi — bản đồ từng bước

```
Gặp chữ Nhật/Trung
   │
   ├── 4 cửa vào phần DỊCH: gõ/dán · ảnh (OCR) · giọng nói · camera trực tiếp
   │      + cửa thứ 5 tự động: app phát hiện clipboard có chữ Nhật/Trung → nổi banner "dịch ngay?"
   │
   ▼
BẢN DỊCH (tự dịch sau 600ms ngừng gõ, hoặc bấm nút)
   │  hàng nút: Copy · Lưu · Đọc · "Hay" (lưu câu này làm ví dụ cho từ đã có trong deck)
   │
   ▼
"SUGGESTED VOCABULARY" = tokenizer tách chính câu vừa dịch   ← KHÔNG phải từ điển gợi ý
   │  mỗi dòng: từ · phiên âm · nghĩa ngắn · [đọc] [ⓘ] [lưu]
   │
   ▼
BOTTOM SHEET CHI TIẾT TỪ  (§3)
   │
   ▼
LƯU VÀO DECK (1 chạm; free: 1 deck / 50 thẻ)
   │
   ▼
ÔN TẬP — chế độ do TRẠNG THÁI THẺ quyết định  (§4)
   │
   ▼
Nhắc lịch (100% cục bộ) → quay lại dịch tiếp
```

**Ba chỗ khác với cảm nhận khi dùng app:**

| Trải nghiệm | Cơ chế thật (nguồn: tài liệu) |
|---|---|
| "gợi ý thêm các từ liên quan" | Từ **trích từ chính câu vừa dịch**. Sổ QA 21/08 ghi thêm: với tiếng Nhật app **chỉ đề xuất từ có gốc Hán, từ thuần kana bị bỏ qua** |
| "bấm vào từ ra bottom sheet" | Đúng ở bản hiện tại. Sổ QA 19/08 ghi lúc đó **phải bấm nút "ⓘ" nhỏ cạnh nút nghe** mới ra nghĩa — đã sửa. **Ảnh screenshot đang bán trên App Store vẫn còn nút ⓘ đó** |
| "các chế độ luyện tập (Flashcard, Speak, Type, Listening)" | 4 tên đúng, cách vào khác nhau — xem §4.3 |

**Lưu ý về tầng bằng chứng:** mô tả luồng màn hình trong §1-§7 đọc từ tài liệu + design canvas dạng chữ, **chưa đối chiếu với app đang bán** (trừ những chỗ ghi rõ "kiểm store").

---

## 2. Phần "Dịch" — công nghệ

| Thành phần | Công nghệ | Chạy ở đâu | Ghi chú |
|---|---|---|---|
| Dịch câu | **API nội bộ eUp** `POST /v1/translate`, engine là **LLM dịch tổng quát** | Server | Chỉ gửi `text` + `target_lang`; **server tự nhận diện ngôn ngữ nguồn**. `target_lang` là chuỗi tiếng Anh tự do ("Vietnamese", "Traditional Chinese (Taiwan)") — dấu hiệu prompt LLM. Trả kèm số token |
| Phiên âm tiếng Nhật | API eUp `POST /v1/furigana` | Server | Điền hiragana trong ngoặc ngay sau kanji |
| Phiên âm tiếng Trung | API eUp `POST /v1/pinyin` | Server | Chuẩn GB/T 16159-2012; **trả cả câu cách nhau bằng khoảng trắng, không gióng theo từng chữ** |
| Nhập bằng giọng nói | `speech_to_text` → SFSpeechRecognizer (iOS) / SpeechRecognizer (Android) | Trên máy | Tài liệu ghi không lên server, không lưu audio (**là lời tài liệu, chưa kiểm binary**) |
| OCR ảnh | **Google MLKit** text recognition | Trên máy | Tài liệu ghi ảnh không rời máy, chỉ chữ đã nhận dạng mới gửi đi (**lời tài liệu**) |
| Camera trực tiếp | Flutter `camera` + chụp đóng băng khung rồi OCR | Trên máy | **Cố ý không** stream + dịch từng khung, để giữ token, pin, nhiệt |
| Tách từ tiếng Nhật | **kuromoji** (Android) · **NLTokenizer** của Apple (iOS) | Trên máy | kuromoji từng lỗi hết bộ nhớ với câu dài → cắt khúc ≤20 ký tự |
| Tách từ tiếng Trung | Jieba (nêu trong tài liệu) · thực tế còn **stub bigram** | Trên máy | **Không phân biệt phồn/giản**. Chờ giấy phép một bộ dữ liệu |
| Đọc tiếng (TTS) | `flutter_tts` trên giọng hệ điều hành | Trên máy | 3 mức tốc độ. **Khoá cứng `zh-CN`** — chưa có giọng Đài |
| Phát hiện clipboard | So dải Unicode (kana `0x3040–0x30FF`, CJK `0x4E00–0x9FFF` + Ext-A) | Trên máy | Kana thắng khi lẫn |
| Lịch sử dịch | SQLite cục bộ | Trên máy | **Không đồng bộ lên cloud** — lý do khai là quyền riêng tư + chi phí |

**Ba việc về đường truyền:**

- **Hai địa chỉ máy chủ trong hai file gần trùng nhau.** Đã so trực tiếp: hai file **khác nhau đúng 4 dòng** — một file ghi `http://` trên IP trần, file kia ghi `https://trans.euplabs.net`. **Cả hai đều dán nguyên văn khoá API** — trái chuẩn tài liệu của chính dự án. Việc phải làm là **xoay khoá**, không chỉ xoá file.
- **Hợp đồng API do phía client tự đề xuất, nhà cung cấp chưa chốt.** File contract tự ghi "giả định v1, chờ anh chốt shape thật", đặc tả cả `source_lang`, `context`, trần 1000 ký tự, 6 mã lỗi — trong khi API thật chỉ nhận 2 trường. Mục "Chi phí & rate limit" để nguyên **TBD**.
- **Phồn/giản xử lý thuần ở client** bằng cách đổi chuỗi `target_lang`. Đã kiểm thật 4 trường hợp.

---

## 3. Bottom sheet chi tiết từ

Cột trạng thái dưới đây là **"tài liệu ghi là đã code"**, không phải kết quả kiểm code.

| Khối | Nguồn dữ liệu | Tài liệu ghi |
|---|---|---|
| Nhãn **JLPT / HSK** | Payload API **Mazii** (`jlptLevel`) / **Hanzii** (`hskLevel`) — v1.8 ghi lấy mỗi lần tra, **không lưu máy** | ✅ đã code |
| Nhãn **độ phổ biến** | **File tĩnh kèm app**: 20.000 dòng mỗi thứ tiếng (~312KB), nguồn `hermitdave/FrequencyWords` (MIT). Ngưỡng rank ≤1500 và ≤5000; ngoài top-list thì **ẩn nhãn**; **cố ý không hiện số rank** | ✅ · 100% offline |
| Khối **nghĩa** | Mazii `meanings` (mỗi nghĩa có từ loại + ví dụ riêng) / Hanzii `meaningsVi` (danh sách chuỗi, **không có từ loại theo từng nghĩa**) | ✅ nhưng **render phẳng, chỉ lấy 4 nghĩa đầu** |
| **Câu ví dụ** | `examples` từ API từ điển | ✅ |
| **"Ví dụ của bạn"** (tối đa 3 câu) | Bảng SQLite cục bộ, sinh khi người học bấm nút **"Hay"**: app tách từ câu đó, khớp **chính xác** với câu nguồn của thẻ | ✅. **Không fuzzy, không khử trùng lặp** — bấm nhiều lần sinh nhiều dòng |
| **Character breakdown** | **Mazii kanji endpoint**: nghĩa + **mnemonic tiếng Việt** + âm on/kun | ✅ nhưng **chỉ cho từ tiếng Nhật một chữ kanji**. Nhánh tiếng Trung có breakdown theo từng chữ — **release notes bản đang bán xác nhận đã có** |
| **Hán-Việt bạn đã biết** (学生 → "học sinh") | Tiếng Trung: field `cn_vi` của Hanzii · Tiếng Nhật: Mazii kanji endpoint theo từng chữ | ✅ ship 16/08. **0 chi phí bản quyền, 0 dataset tải về** |
| **Phồn / giản thể** | Field `traditional` / `simplified` của Hanzii | ✅ hiện khi hai dạng khác nhau |
| Nút **Lưu vào deck** | Khử trùng theo `(deck, câu nguồn, ngôn ngữ nguồn)` | ✅ |
| ❌ **Từ liên quan / collocations** | **KHÔNG CÓ, DROP 18/08** — API từ điển không trả dữ liệu collocation có cấu trúc | ❌ |
| ❌ **Nét viết (stroke order)** | Tách sang version riêng. Cần dữ liệu KanjiVG (CC BY-SA 3.0) + tự viết renderer | ❌ |

**Bốn khối đề xuất, chưa ship — cả bốn đều rule-based, chạy trên máy, không gọi LLM:** đa nghĩa theo ngữ cảnh (kèm bước chọn nghĩa lúc lưu thẻ, và khử trùng **phải tính cả nghĩa** nếu không sẽ mất nghĩa thứ hai) · Kanji-Delta (4 file tĩnh: bảng Hán-Việt, ~200-500 cặp bẫy giả-bằng-hữu, ~150 ký tự 国字, bảng đối chiếu tân/phồn thể) · giải mã từ tượng thanh (dataset 20/08: **1.393 entry, 2 tầng** — 134 curated có đủ luật, 1.259 phủ rộng còn cần kiểm; chỉ tầng curated được "claim luật") · Grammar Lens (bảng ghi chú tĩnh tự viết CC0: ~15 trợ từ, ~20 dạng chia, ~10 mẫu kính ngữ — **cố ý không gọi LLM theo từng câu để không bịa như ChatGPT**).

> Nguyên tắc chung: "thà thiếu còn hơn sai" — độ tin cậy thấp thì **ẩn chip**, không đoán.

**Điểm cần Product xác nhận (ảnh hưởng trực tiếp chi phí):** v1.8 ghi nhãn JLPT/HSK lấy từ API **mỗi lần tra, không lưu máy**; founder chốt 19/08 cho hệ Level là **lấy từ API rồi cache vĩnh viễn trên máy** (DB đã có cột level cho từng thẻ). Hai cơ chế cho hai mục đích khác nhau, nhưng câu hỏi tiền là chung: **một lượt tra từ = mấy lần gọi API từ điển?**

---

## 4. Deck & ôn tập

### 4.1 Deck

- **Nhiều deck**: tạo ngay trong sheet lúc lưu; cặp ngôn ngữ **tự điền** từ bản dịch; sheet chỉ liệt kê deck **trùng cặp ngôn ngữ**.
- Giới hạn **kỹ thuật**: 50 deck/người (cảnh báo ở 45), 500 thẻ/deck (cảnh báo ở 450).
- Giới hạn **thương mại** (chặt hơn nhiều): free = **1 deck · 50 thẻ/deck**.
- SQLite trên máy; trạng thái ôn tập nằm **ngay trên thẻ**. Firestore chỉ là bản **đẩy lên một chiều**; kéo về đa thiết bị hoãn sang sau, xung đột xử theo "ghi sau thắng".

### 4.2 Thuật toán ôn tập

**FSRS-4.5**: mô hình Độ khó / Độ bền / Khả năng nhớ lại, 17 trọng số cố định theo mặc định Anki, mục tiêu giữ lại 90%, 4 nút Again/Hard/Good/Easy, bước học 1 phút → 10 phút, trần khoảng cách 365 ngày. Trạng thái thẻ: mới → đang học → đã thuộc → học lại.

> **Về việc SM-2 hay FSRS:** kho có **hai đời tài liệu cách nhau 2 ngày** (16/06 đặc tả SM-2 và xếp FSRS vào "làm sau nếu cần"; 18/06 chuyển hẳn sang FSRS-4.5), và **bản mô tả store đời cũ vẫn còn trong repo** ghi "SM-2 spaced repetition (the Anki classic)". Chính file kế hoạch submit có **hai dòng nói ngược nhau**. Căn cứ để chốt FSRS: tài liệu 18/06 + **release notes bản 2.10.4 đang bán ghi "Review with FSRS flashcards"**. Đây là bằng chứng tầng tài liệu + tầng store, **chưa đối chiếu code**.

### 4.3 Các chế độ luyện tập

| Tier | Chế độ | Áp cho thẻ | Cách chấm |
|---|---|---|---|
| 1 | **Flashcard** (lật thẻ, tự chấm) | Thẻ **mới** | Tự bấm 1 trong 4 nút, có xem trước khoảng cách lần sau |
| 2 | **Trắc nghiệm 4 đáp án** | Thẻ **đang học / học lại** | Đúng → tự chấm Good; sai → hiện đáp án + tự chấm Again, thẻ xếp lại cuối hàng. **Đáp án nhiễu sinh bằng luật, không dùng AI**: ưu tiên lấy từ chính deck cùng thứ tiếng, thiếu thì lấy từ bộ mặc định ~30-50 nghĩa kèm app |
| 3 | **Gõ lại nghĩa** | Thẻ **đã thuộc** | So chuỗi "loose VI": chuẩn hoá + bỏ dấu cả hai phía nên "hà nội" = "Hà Nội". **Nhị phân, không fuzzy.** Lỗi P0 đang mở: đáp án nhiều biến thể hoặc kèm giải thích trong ngoặc bị chấm sai |
| 4 | **Luyện nói** | 10 thẻ đầu của phiên | **Không phải phoneme scoring.** Hàm thuần: chuẩn hoá (bỏ dấu câu, katakana→hiragana, bỏ thanh điệu pinyin) rồi so 4 lớp — trùng mặt chữ · trùng cách đọc (lớp chính) · chứa nhau hai chiều · **Levenshtein chuẩn hoá ≤ 0,25** |
| — | **Nghe** (tier riêng) | thẻ trong hàng đợi | Mặt trước **chỉ phát audio, không hiện chữ** → trả lời bằng trắc nghiệm hoặc gõ. **Release notes 2.10.4 xác nhận đã có** |
| — | **Nghe rảnh tay** | cả hàng đợi | **Không chấm điểm** (tái phơi bày thụ động): đọc mặt trước → nghỉ 2,5s → đọc mặt sau → nghỉ 0,8s → thẻ kế |

**Bốn điều về cụm này:**

- **Lên/xuống tier là hệ quả của điểm FSRS**, không phải cơ chế riêng: gõ sai ở tier 3 → thẻ về "học lại" → lần sau gặp ở tier 2; trắc nghiệm đúng đủ bước → "đã thuộc" → lần sau gặp ở tier 3.
- **Sau mỗi tier có màn Break** ghi thống kê + phân nhóm từ, và **đó là điểm lưu checkpoint duy nhất** — tắt app giữa tier thì mất tiến độ trong tier.
- **Nguyên tắc cứng của Luyện nói:** nhận giọng lỗi **tuyệt đối không tự chấm Again**, luôn có nút **"Tôi nói đúng"**.
- **Ràng buộc nặng nhất không ở giọng nói mà ở SRS:** phiên hiện cập nhật điểm ngay khi thẻ qua từng tier, nên tier 4 phải **hoãn ghi điểm** cho nhóm thẻ đó, giữ bất biến **mỗi thẻ chỉ ghi điểm đúng 1 lần/phiên**.

### 4.4 Thống kê ôn tập

Heatmap 30 ngày + "từ khó nhất" (top 5 sai nhiều) đã ship, nhưng nằm trong màn "hết thẻ" ⇒ **chỉ thấy khi không còn thẻ tới hạn**. PRD 18/08 tách thành trang riêng + đường cong thành thạo 30 ngày; **release notes 2.10.4 ghi "Review Stats" đã có**.

---

## 5. Đọc & Học — Read Pro, OCR, camera

- **Chế độ Đọc**: dán bài → tách từ theo dòng → từ CJK bôi màu chạm được → bottom sheet. **Trích hàng loạt** thì tách toàn bài, ưu tiên dạng gốc, khử trùng với deck rồi tick chọn → lưu N thẻ một lượt.
- **Read Pro** (ship 15/08): **vào Đọc là free**, trợ đọc furigana/pinyin phủ cả bài + toggle ẩn để tự kiểm tra **cũng free** (đây là mồi); chỉ khoá **3 điểm hành động**: dịch cả đoạn · nghe cả đoạn · thư viện bài đọc vượt hạn mức (đề xuất 3 bài).
- ⚠️ **Dịch cả đoạn trong Read Pro đi đường gọi riêng và KHÔNG tính vào trần 20 lượt/ngày.** Đây là **đường tiêu token duy nhất không có trần** — phải đo riêng khi tính chi phí.
- **Camera trực tiếp**: founder chốt 30/07 là **free-with-limit** (N lần OCR thành công mỗi ngày, đề xuất 3), nhưng phần Flow và tiêu chí nghiệm thu **trong cùng file** lại viết khoá ngay ở cửa vào. **Tài liệu tự mâu thuẫn, chưa kiểm trên bản đang bán.**
- **Tách câu** để đọc/nghe là hàm tự viết trên máy (dấu kết `。！？!?…` + xuống dòng).

---

## 6. Tầng giữ người

Founder chốt: mục tiêu ngày, chuỗi ngày, huy hiệu, nhắc lịch **không gate Premium**.

- **Nhắc lịch chạy 100% cục bộ, không cần push server.** Cỗ máy 7 ngày đầu: cửa sổ **lăn 48 giờ**, 3 khung/ngày, **neo theo giờ người dùng chọn** chứ không cố định 9:00, cách nhau ~5-6h, **không bắn nếu app vừa mở trong 3h qua**, **tự giảm về 1 lần/ngày sau 2 ngày liên tiếp không mở**. Sau D7 rơi về 1 nhắc/ngày + 1 tổng kết tuần Chủ nhật 10:00. Có giáo án riêng cho từng ngày D0→D7 và bộ chọn nội dung 5 bậc ưu tiên (chuỗi sắp đứt > thẻ tới hạn > mục tiêu chưa đạt > giáo án tuần đầu > chung).
- **Mục tiêu ngày**: mặc định 10 thẻ, chọn 5/10/15/20.
- **Huy hiệu** theo mốc số tuyệt đối: **kho 100 từ**, 7 ngày liền, chạm N3 đầu tiên, 50 phiên ôn. Hai vấn đề: lỗi P0 **ôn xong phiên đầu tiên không nhận được huy hiệu**; và **mốc 100 từ bất khả thi ở bậc free** vì free trần 50 thẻ (§9).
- **Hệ Level — ĐÃ SHIP** (release notes 2.10.4: *"set your JLPT/HSK level, see which words sit right at your level, and earn classical ranks"*). Cơ chế theo PRD: tự khai trình JLPT N5-N1 / HSK 1-6 → app làm nổi những từ ở bậc **kế tiếp** theo nguyên lý i+1; gợi ý nâng bậc khi đủ 3 tín hiệu (80% thẻ có độ bền ≥21 ngày · độ chính xác ≥0,85 · ≥5 thẻ ở bậc trên) qua cơ chế chống rung 2 phiên/7 ngày + kỳ nghỉ 14 ngày.
- **Hệ danh hiệu Khoa Cử 15 bậc** — từ Đồng Sinh (100 XP) tới Trạng Nguyên (22.000 XP), **vẽ lúc chạy, không cần file ảnh**. Tài liệu ghi rõ **điểm XP không được dùng thay trình độ thật**, có chỉ số đối trọng chống cày điểm.
- **Nudge kích hoạt** (đã ship): **lần dịch thứ 3 mà chưa lưu từ nào** thì nổi sheet mời lưu (một lần đời); **lần thứ 5** thì hiện micro-survey. ⚠️ Vì bộ đếm dịch tăng theo nhịp gõ, mốc "lần thứ 3" **có thể nổ ngay ở câu đầu tiên** (§9.2).

---

## 7. Nghe người dùng & cộng đồng

- **Cổng cảm xúc trước lúc xin đánh giá** (đã có trên bản đang bán): kết thúc một phiên ôn, ứng dụng kiểm kỳ nghỉ 30 ngày + trần 3 lượt mỗi đời + 1 lượt mỗi phiên, rồi mới hiện 2 lựa chọn.
- **👍 mới mở hộp thoại đánh giá của hệ điều hành; 👎 chuyển sang ô góp ý giữ nội bộ.** ⚠️ **Sàng người đánh giá theo cảm xúc là vùng xám trong quy định của hai nền tảng** — chưa ai tra quy định; xem rủi ro §13.8.
- **Micro-survey** xếp sau, nghỉ riêng 14 ngày. Hai câu: *"Điều gì còn khiến bạn chưa hài lòng?"* và *"Bạn muốn góp ý thêm tính năng mới nào?"* — **cả hai hỏi về sản phẩm, không câu nào hỏi về người dùng** ⇒ không dùng để phân nhóm persona.
- **Chat trong app**: chốt **người thật trả lời** (đã loại bot AI), Firestore realtime, vai người gửi được **ghim bởi security rules**. Push khi app đóng chưa có. ⚠️ Đây là **chi phí nhân sự tăng theo số user** — khi scale sẽ lớn hơn mọi khoản token (§8).
- **Cộng đồng dịch** (chốt 20/08, **đang tắt** sau kill-switch tới khi điều khoản bản quyền nội dung người dùng được duyệt): góp bản dịch hay hơn (có nhãn giọng) + góp câu ví dụ. Nguyên tắc rút từ tiền lệ: không bán data · quyền theo từng câu + thời gian chờ tự chấp nhận · bản dịch máy luôn hiện làm nền (chống cold-start) · chống spam ngay ngày đầu bằng bắt buộc liên kết tài khoản + giới hạn tần suất. **Lưu ý về sức nặng của ba tiền lệ này: cả ba dự án được dẫn (Duolingo Immersion, Tatoeba, Lang-8) đều đã đóng hoặc không lớn được** — bài học về cơ chế thì dùng được, nhưng không phải bằng chứng rằng mô hình cộng đồng dịch sẽ chạy.

---

## 8. Bản đồ chi phí — sáu đường tiêu tiền đã biết, hai còn là ẩn số

| Đường tiêu tiền | Đơn vị tính tiền | Trạng thái |
|---|---|---|
| API eUp `/v1/translate` · `/v1/furigana` · `/v1/pinyin` | **Token** (response trả `prompt_tokens` / `completion_tokens`) | **Chưa biết đơn giá** |
| API từ điển **Mazii** (Nhật) | Theo lượt tra (suy từ cách gọi) | **Chưa biết đơn giá, và chưa biết số lần gọi/lượt tra** |
| API từ điển **Hanzii** (Trung) | Theo lượt tra | Như trên |
| **AI trích từ hàng loạt** ở chế độ Đọc | Không rõ | **ẨN SỐ HOÀN TOÀN** — không file nào nêu tên model, nhà cung cấp, hay giá |
| Firebase (Analytics, Crashlytics, Firestore, Remote Config) + **BigQuery** | Firestore theo lượt đọc/ghi; **BigQuery theo byte quét** | Có chi phí; cần đặt cảnh báo ngân sách |
| **Nhân sự trả lời chat trong app** | Theo số user | Có chi phí, tăng theo tệp người dùng |

**Chạy trên máy (0 chi phí biến đổi):** OCR · nhận giọng nói · đọc tiếng · tách từ · thuật toán ôn tập FSRS · chấm phát âm · chấm gõ · sinh đáp án nhiễu trắc nghiệm · bảng tần suất từ (file tĩnh MIT) · bảng ngữ pháp / từ tượng thanh / Kanji-Delta (file tĩnh, chưa ship).

**Kết luận có điều kiện — không được rút gọn:**
- Chiều sâu học dạng **bảng tĩnh trên máy** (tần suất từ, ngữ pháp, từ tượng thanh, Kanji-Delta, các bậc danh hiệu) **không làm tăng chi phí biên**.
- Chiều sâu học dạng **gọi API** (nhãn JLPT/HSK, tách chữ Hán, Hán-Việt, câu ví dụ từ điển) **thì có** — và mọi tính năng học sâu đều **sinh thêm lượt tra**, nên phải có hai số trước khi kết luận: **đơn giá mỗi lượt tra** và **số lần gọi API trên mỗi lượt tra**.
- **Đường Read Pro dịch cả đoạn hiện không có trần** — đây là chỗ rủi ro chi phí lớn nhất chưa được chặn.

⚠️ **Cấu hình gate hiện tại đang khuếch đại đúng phần tốn tiền**: khoá tiền ở các thứ liên quan tới dịch, mở miễn phí toàn bộ tầng học/giữ người — tức khuyến khích hành vi sinh nhiều lượt tra từ điển. Nếu lượt tra có phí thì cấu hình này cần xem lại.

---

## 9. Tiền — bảng gate, SKU, và hệ quả bậc hai của bộ đếm

### 9.1 Bảng gate duy nhất

| Tính năng | Bậc free | Premium | Nguồn / ai chốt |
|---|---|---|---|
| Dịch văn bản | **Trần 20 lượt/ngày** (thực tế ~6-7 câu, xem 9.2) | Không giới hạn | Hằng số trong code; bảng so sánh trên paywall |
| Số deck | **1 deck** | Không giới hạn | Hằng số trong code |
| Số thẻ mỗi deck | **50 thẻ** | Không giới hạn | Hằng số trong code |
| OCR ảnh | **Khoá tuyệt đối, 0 lượt free** | ✓ | Dossier tính năng OCR/TTS/Paywall |
| **Camera trực tiếp** | ⚠️ **Tài liệu tự mâu thuẫn**: founder 30/07 chốt free-with-limit (đề xuất 3 lần/ngày); phần Flow + tiêu chí nghiệm thu cùng file lại viết khoá ở cửa vào | ✓ | **Chưa kiểm trên bản đang bán** |
| **Chế độ Đọc — vào đọc** | ⚠️ Read Pro (15/08) ghi **free**, và cổng cũ không có nơi gọi; bản kế hoạch submit lại xếp cả chế độ Đọc vào Premium | — | **Chưa kiểm trên bản đang bán** |
| Đọc — chạm tra từ, lưu hàng loạt, furigana/pinyin phủ cả bài | **Free** (là mồi) | — | Read Pro 15/08 |
| Đọc — dịch cả đoạn · nghe cả đoạn · thư viện >3 bài | Khoá | ✓ | Read Pro 15/08 |
| Mục tiêu · chuỗi ngày · huy hiệu · nhắc lịch | **Free** | — | Founder chốt |
| Luyện nói (tier 4) | **Free** | — | Tài liệu ghi "Miễn phí" |
| Nghe rảnh tay | **Free** ở bản đầu, giữ sẵn cờ để A/B gate sau | — | Founder chốt 11/08 |
| Hệ Level + danh hiệu | Tài liệu **không nêu** gate | — | Không suy diễn |

**Ba SKU** (`...premium.monthly / .annual / .lifetime`), giá **đề xuất** 4,99 / 29,99 / 59,99 USD — tài liệu tự nhận là **giá mock trong code, chưa chốt**. Gợi ý cho VN: tháng 49k–79k₫, năm 299k–399k₫ (**chưa quyết**). Tháng + Năm chung một nhóm subscription; Vĩnh viễn đứng ngoài. **Dùng thử miễn phí chưa quyết.** Không dùng RevenueCat.

### 9.2 Hệ quả bậc hai của bộ đếm dịch — phần quan trọng nhất mục này

Bộ đếm quota tăng theo **mỗi nhịp dịch tự động**, nên một câu 7 chữ trừ 3 lượt. Ba hệ quả chưa ai truy:

1. **Trần free danh nghĩa 20 ≈ 6-7 câu thật/ngày.** Nghĩa là bậc free chặt hơn nhiều so với thứ đang bán trên paywall.
2. **Nudge "lần dịch thứ 3 chưa lưu từ" có thể nổ ngay ở câu đầu tiên** — mất đúng chức năng của nudge.
3. **Bản vá tuần 24-30/08 sẽ nới sức chứa free lên khoảng 3 lần.** Khi đó **tỷ lệ chạm paywall và tỷ lệ mua sẽ giảm cùng lúc** với chỉ số dịch. ⇒ **Phải chốt baseline tỷ lệ mua TRƯỚC ngày phát hành bản vá.** Nếu không, lần giảm sau đó sẽ bị quy cho creative hoặc giá, và có thể kéo theo một đợt tăng chi quảng cáo vô ích.

> Con số **−50-60%** là **mục tiêu do đội sản phẩm ước lượng** trong kế hoạch tuần, **chưa đo**, và lệch với hệ số 3x mà chính tài liệu dẫn (nếu 3x thì mức giảm phải quanh 67%). Đừng cam kết một biên độ — thông báo trước rằng **định nghĩa chỉ số đổi** nên chuỗi số trước/sau không so được, và đo song song một chỉ số không phụ thuộc cách đếm (số phiên có ≥1 lượt dịch thành công · số thẻ lưu) để tách giảm-do-đếm khỏi giảm-do-hành-vi.

### 9.3 Bốn việc tiền cần chốt

1. **Đơn giá token** — API là hạ tầng nội bộ eUp ⇒ đây là **quyết định định giá nội bộ**, không phải con số phải đi hỏi bên thứ ba. Cách hỏi đúng: *"eUp tính nội bộ bao nhiêu cho 1000 token, và có tính hay không?"*
2. **Gói vĩnh viễn** — không đủ dữ liệu để tính chặn trên (thiếu đơn giá; "mức dùng thực tế" chưa tồn tại vì mẫu hiện tại là tester và bộ đếm đang sai; đường Read Pro không qua quota nên không nằm trong số đo). **Hai hành động không cần đơn giá, làm được ngay:** (a) tạm ẩn SKU vĩnh viễn, hoặc (b) gắn trần lượt cho gói vĩnh viễn để biến chi phí không xác định thành chi phí có chặn trên. Nếu vẫn muốn tính: horizon (24/36/60 tháng) là **tham số founder chốt**, và phải trình bảng nhạy cảm chứ không một con số.
3. **Đòn bẩy bán chưa dựng SKU** — Remote Config đã khai đủ 7 khoá cấu hình cho Flash Sale + nudge, chỉ thiếu SKU giá sale trên hai store.
4. **Paywall hiện không cưỡng chế được ở mức hạ tầng** — trạng thái Premium **lưu cục bộ**, **không xác thực hoá đơn phía server**. Trước khi chạy khuyến mãi hoặc đổ traffic có ngân sách, cần Product xác nhận rủi ro này.

**Về việc đổi giá:** giá SKU đổi trên App Store Connect / Play Console, **không cần phát hành app**. Thứ **không** đổi từ xa được là **ngưỡng quota 20 lượt** (khoá cứng trong code, cổng chặn không đọc Remote Config) ⇒ mỗi lần thử ngưỡng free là một lần phát hành.

---

## 10. Đo lường

**Ba chỉ số Bắc Đẩu:** Số lần dịch · Số từ học được (lưu thẻ + hoàn thành phiên ôn) · đếm phụ Sessions/tuần. Từ giai đoạn mở thị trường thêm **"Chất lượng học"** = tỷ lệ dịch→học (rolling 7 ngày) + độ chính xác ôn 7 ngày.

> Về cơ chế chống thổi phồng: luật gắn thẻ `intent=utility` cho các lượt dịch thuần công cụ để loại khỏi mẫu số. **Đây đồng thời là cần điều khiển mẫu số** — ai quyết lượt nào là "utility" thì quyết luôn tỷ lệ. Cần khai công thức + ai gán cờ trước khi dùng chỉ số này để đánh giá.

**Sáu phễu, mỗi bước neo vào một event có call-site ghi trong tài liệu**, mỗi phễu một file SQL, cửa sổ mặc định 28 ngày, quy tắc: **rơi >40% giữa hai bước liền kề thì điều tra**.

| Phễu | Chuỗi |
|---|---|
| F0 Kích hoạt (Bắc Đẩu) | mở app → dịch thành công → lưu thẻ → hoàn thành 1 phiên ôn |
| F1 Dịch | gửi request → thành công (+ nhánh lỗi, retry, chạm trần quota) |
| F2 Lưu thẻ | có bản dịch → mở sheet lưu → lưu thẻ (+ nhánh huỷ, có ghi **bước** huỷ) |
| F3 Ôn tập | vào sảnh → bắt đầu phiên → trả lời ≥1 thẻ → hoàn thành (+ nhánh bỏ giữa, có ghi **lý do**) |
| F4 Onboarding | mở lần đầu → xem màn giá trị lõi → bấm CTA → cài nhắc → hoàn tất |
| Micro-phễu | mở app → **còn ở app ≥5s** → **chạm ô dịch** → **gõ ký tự đầu** → gửi request → thành công |

**Trạng thái, kèm giới hạn phải đọc cùng:**
- **BigQuery export đã live** từ 18/08, dataset `analytics_546420544`; mẻ đầu là **bảng ngày 17/08** (export nhận bảng của ngày liền trước): 323 event · 11 user · 54 loại event, toàn bộ event lõi có mặt ⇒ **đường ống thông suốt**.
- **Mốc vào của phễu tổng đang hỏng:** event `app_opened` **không bao giờ vào GA4** (nghi bắn trước khi Analytics khởi tạo) → phải đổi mốc vào của F0/F4 sang event tự động của GA4. ⇒ **Con số rơi "~77%" là số tài liệu tự ghi, không nêu cửa sổ và mẫu — chưa dùng được để đặt ưu tiên.**
- **Số 2 ngày (17-18/08), khai rõ đơn vị:** người dùng riêng biệt qua từng bậc — mở app 13 → dịch 3 → lưu thẻ 2 → ôn xong 1. Riêng F1 đếm theo **event**: 24 request → 24 thành công (0 lỗi). **Hai đơn vị này không so trực tiếp được.**
- **Tài liệu khai "100% là tester TestFlight"** — nhưng **cơ chế nhận diện tester đang TẮT** (bật lên thì phễu rỗng) nên **không kiểm được**, trong khi Play đã công khai và có 10+ lượt tải. Coi đây là **lời khai, chưa xác nhận**.
- **Không hồi tố, không backfill** — event mới chỉ đóng dấu từ bản có code đó trở đi.
- Hai tầng kiểm offline: script quét tĩnh 5 tiêu chí (đặt tên · một đường gửi duy nhất · **danh sách đen PII** · event mồ côi) + test hợp đồng chuỗi phễu. **Cấm log chữ của người dùng** — chỉ số, cờ, enum.

**Ba lỗ đo lường — kèm phần làm được ngay:**
1. **Registry event tự định nghĩa không có tham số thị trường/trình độ/phân nhóm.** **Nhưng** schema export mặc định của GA4 có sẵn `geo.country`, `traffic_source`, `device`, `app_info` ⇒ **cắt theo quốc gia và nguồn install làm được mà không cần thêm code** — cần kiểm trên dataset thật (chưa thử, vì query BigQuery phải qua cổng chi phí của repo và chưa có quyền đọc dự án Firebase đó).
2. **Việc chọn tiếng Nhật hay tiếng Trung lúc onboarding không được ghi lại** ⇒ không biết tỷ lệ hai nhánh ở đầu phễu. Đây là lỗ **thật**, cần thêm 1 event.
3. Không có bảng số acquisition nào trong kho — nhưng xem lại điểm 1: nguồn install có thể lấy từ chính export.

---

## 11. Tài liệu vs thực tế — kiểm 22/08

| Hạng mục | Tài liệu nói | Kiểm trực tiếp 22/08 |
|---|---|---|
| Đã phát hành công khai? | Sổ tuần W13: "2.10.4 chưa public lần nào", "Android chưa từng release" | **Đã bán trên cả hai store.** iOS lần đầu 12/08, bản 2.10.4 phát hành 21/08 |
| Android | Blocker C (app + keystore) "chưa verify" | Play đang bán bản 2.10.4, **cập nhật 21/08**; trang Play còn một mốc 09/08 (nhãn ra-mắt/cập-nhật chưa phân định chắc). Bản 21/08 của báo cáo trước ghi Android cập nhật 14/08 ⇒ Android đã live **trước** 14/08 |
| Tên sản phẩm | 73 file .md vẫn viết "Bamii"; rebrand sang Panji chốt 17/08, **chỉ đổi phần hiển thị** | **Đã đồng bộ cả hai store: "Panji"** (Android đổi sau 21/08 — bản 21/08 còn ghi lệch tên, nay đã hết). Định danh kỹ thuật giữ nguyên `com.eup.bamii` |
| Tên bản địa hoá | Không nêu | TW/HK `Panji - 日語和中文` · CN `日语和中文` · KR `일본어 & 중국어` · còn lại tiếng Anh |
| Số build | ROADMAP 20/08: "giữ 2.10.4, kế +44, build 45 đã ở TestFlight". Sổ tuần: kế là +40 rồi +41 | Lệch 4-5 build giữa hai nguồn nội bộ ⇒ mọi phụ thuộc kiểu "chờ ≥3 ngày log từ build +40" **mất neo** |
| BigQuery | Sổ tuần W12 (24-30/08) vẫn xếp việc link BigQuery là To Do | **Đã link 18/08**, đã có 2 ngày số |
| Hệ Level · chế độ Nghe · breakdown chữ Hán · Review Stats | ROADMAP xếp phần lớn vào "chưa làm / đang làm" | **Release notes bản 2.10.4 đang bán ghi rõ cả bốn đã có** ⇒ áp quy tắc: **store là sự thật, ROADMAP lạc hậu** |
| Đánh giá / lượt tải | — | **0 đánh giá ở cả 8 storefront đã kiểm** (VN·US·JP·TW·KR·CN·HK·SG); Play 10+ lượt tải |
| Ảnh screenshot store | Đã render bộ mới cho Panji | **Ảnh trên App Store vẫn in chữ "Bamii"** ("Here's how Bamii works") |
| Trang pháp lý | Cần dựng trang riêng trước submit | **Link Điều khoản/Quyền riêng tư trên cả hai store vẫn trỏ `heywrite.euplabs.net`**; ngoài ra **hai file pháp lý trong kho còn ghi email `support@bamii.app`** — tên miền đã thuộc công ty khác. **Hai việc khác nhau, phải sửa cả hai chỗ** |
| Dung lượng | "~45–55MB download" (tài liệu cũ) | **148,7 MB (≈142 MiB)** trên App Store. Con số "142MB" ở bản 21/08 và "149MB" ở đây là **cùng một giá trị, khác đơn vị** |
| "Translii là sản phẩm gì" | Một PRD của Panji gọi là "đối thủ nghe"; chuẩn tài liệu xếp thư mục vendor là "Translii export" | **Tra cả hai store: không có app nào tên Translii.** Cùng thư mục vendor còn chứa **bản ghi màn hình DeepL** (tư liệu đối thủ của bên thiết kế) ⇒ khả năng cao là **concept/tư liệu**, không phải sản phẩm đang bán |

**Bản đồ quyền truy cập số liệu — thay cho kết luận một chiều:**

| Đường | Trạng thái |
|---|---|
| App Store Connect — tài khoản eUp mà Marketing đang dùng | **Đã kiểm: không có `com.eup.bamii`** trong 22 app (Mazii/Todaii/Migii…). Nhà phát hành trên listing: Linh Nguyen |
| App Store Connect — các team/khoá khác của eUp | **Chưa thử.** Repo ghi nhận eUp có ≥2 khoá ASC quyền khác nhau |
| Play Console — nhà phát hành "Language Skills Studio" | **Chưa thử** |
| Firebase / BigQuery dataset `analytics_546420544` | **Chưa thử.** Đây là **đường đọc số thật, không phụ thuộc quyền trên store** |
| Registry của repo (`config/projects.json`) | Panji đã được khai với mã **`PA`** từ 21/08/2026 (định danh iOS + Android đã kiểm, `active: false` vì chưa có quyền đọc số) ⇒ công cụ trỏ được tới sản phẩm, nhưng vẫn cần quyền mới kéo được số |

---

## 12. Mười ba câu hỏi tài liệu không trả lời được

### 12.1 Đính chính bản 21/08 trước khi vào danh sách

Bản 21/08 §10.3 ghi: *"Cần trước: chi phí mỗi lượt dịch (lấy từ **bảng giá nhà cung cấp trong 2 file đã có**)"*. Đã mở lại đúng 2 file đó: chúng **giống nhau hoàn toàn trừ 4 dòng địa chỉ máy chủ**, và **không file nào có bảng giá, quota, rate limit hay SLA**. ⇒ **Rút lại câu đó.** Đơn giá token không nằm trong kho tài liệu.

### 12.2 Danh sách

**Product / Backend:**
1. **Đơn giá token của API eUp** + số lần gọi API từ điển trên mỗi lượt tra — chặn mọi tính toán biên lợi nhuận, trần free, và rủi ro gói vĩnh viễn.
2. **Model AI dùng cho trích từ hàng loạt** ở chế độ Đọc — không file nào nêu tên/nhà cung cấp/giá.
3. **Đơn giá API Mazii + Hanzii** — hai phụ thuộc lõi.
4. **Phiên QA 19/08 chạy trên bản nào, và bản 2.10.4 đang bán còn bao nhiêu lỗi P0** ở ba bước phễu + lỗi huy hiệu phiên đầu.
5. **Khoá API bị dán nguyên văn trong 2 file** — cần xoay khoá. Và app đang gọi địa chỉ HTTPS hay IP trần HTTP?
6. **Trạng thái Premium lưu cục bộ, không xác thực hoá đơn server-side** — rủi ro đến mức nào?
7. **Camera trực tiếp và chế độ Đọc: gate thật trên bản 2.10.4 là gì?** (tài liệu tự mâu thuẫn)

**Founder / cấp danh mục:**
8. **Panji là bản hợp nhất thế hệ mới thay Mazii+Hanzii, hay sản phẩm song song?** Xem hai nhánh đã dựng ở §15.2.
9. **Quyền truy cập + quyền quyết** cho Marketing — theo bản đồ ở §11, phần chưa thử còn 3 đường.
10. **Giá bán thật ở từng thị trường** — app đã bán mà giá vẫn là mock trong code.
11. **Chốt kiến trúc trang chủ**: hai hướng đối lập nằm trong design canvas (4 tab cố định vs một dòng lệnh dính đáy), không file nào chốt, trong khi W13 lại xếp việc viết PRD kiến trúc từ đầu.

**Marketing (không ai nhận):**
12. **Kinh tế thu nạp**: trong phạm vi 76 file, **0 kết quả** cho LTV, CAC, ROAS, ngân sách, kế hoạch UA, KOL/affiliate. Bộ keyword iOS hiện có tự ghi là bản nháp đầu.
13. **Chuẩn kết luận A/B**: nhiều PRD đề xuất A/B nhưng **0 kết quả** cho cỡ mẫu, thiết kế thí nghiệm, ngưỡng kết luận.

---

## 13. Chín rủi ro — kèm điều kiện đóng và điều kiện mở lại

| # | Rủi ro | Coi là đã xử khi | Điều kiện mở lại |
|---|---|---|---|
| 1 | **Claim "gợi ý từ liên quan"** — tính năng đã DROP | Không còn xuất hiện trong mô tả store, ảnh store, và mọi bài đăng | Chỉ mở lại nếu Product ship một cơ chế gợi ý thật (không phải tokenizer trên câu) |
| 2 | **Claim "đa nghĩa theo ngữ cảnh"** — differentiator đã tuyên bố nhưng chưa có UI | Không dùng trong copy hiện tại | **Mở lại khi**: UI có mặt trên bản đang bán ở store **và** bước chọn nghĩa lúc lưu thẻ khử trùng đúng theo nghĩa |
| 3 | **Claim "đồng bộ đa thiết bị"** — bản truyền thông xếp vào "Đã có", nội bộ ghi mới ở mức cơ bản, chưa chạy thật | Gỡ khỏi mọi copy | **Mở lại khi**: chiều kéo về đã chạy thật trên 2 thiết bị và có bằng chứng kiểm |
| 4 | **Ẩn dụ thương hiệu dựa trên IP bên thứ ba** ("bánh mì ghi nhớ", アンキパン của Doraemon) | Rà theo **danh sách đỏ**: không dùng tên/hình nhân vật · không đặt tên tính năng theo IP · không dùng tạo hình bánh mì ghi nhớ đặc trưng của tác phẩm. Rà xong ⇒ đạt/không đạt | Không mở lại phần cấm; chỉ mở nếu có tư vấn pháp lý bằng văn bản |
| 5 | **Ảnh store còn in tên cũ** + link pháp lý trỏ thương hiệu khác | Ảnh mới không còn chữ "Bamii"; link Điều khoản/Quyền riêng tư trỏ trang mang thương hiệu Panji; email liên hệ trong 2 file pháp lý đổi khỏi tên miền của công ty khác. **Cơ chế thật của rủi ro này là duyệt store + pháp lý/nhận diện, không phải chuyển đổi** (chưa có mẫu để đo chuyển đổi) | — |
| 6 | **Thuật toán ôn tập bị mô tả hai kiểu** (SM-2 vs FSRS) | Đồng bộ ở **đúng 3 nơi**: mô tả store đang bán · bộ keyword · tài liệu trong repo (xoá/đánh dấu bản listing đời cũ) | Đổi cách gọi nếu Product xác nhận thuật toán đổi |
| 7 | **Chỉ số Bắc Đẩu bị đếm vượt + bản vá sẽ nới trần free ~3x** | Có baseline tỷ lệ mua **trước** ngày phát hành bản vá, và có ≥1 chỉ số không phụ thuộc cách đếm để đối chiếu | — |
| 8 | **Cổng cảm xúc trước khi xin đánh giá** — sàng người đánh giá là vùng xám chính sách store | Có người tra quy định của cả hai store và ghi kết luận | Nếu quy định cho phép thì dùng bình thường |
| 9 | **Khai báo lệch giữa hai store** (quảng cáo, thu email, độ tuổi) | Product xác nhận hành vi thật của app, rồi khai lại theo taxonomy **riêng của từng store** (không copy cho giống nhau) | — |

**Một rủi ro copy nữa cần Product làm rõ trước khi hứa:** tài liệu ghi toàn bộ huy hiệu miễn phí, nhưng **mốc huy hiệu đầu là "kho 100 từ" trong khi bậc free trần 50 thẻ** ⇒ người dùng free về mặt số học không đạt được. Cần biết đây là chủ ý (huy hiệu làm mồi bán) hay lỗi thiết kế gate — vì cỗ máy giữ người 7 ngày đầu đang chạy cho một người không thể về đích.

---

## 14. Caveat

- **Đã đối chiếu ngoài tài liệu:** trạng thái phát hành · tên · phiên bản · giá niêm yết · số đánh giá · nhà phát hành · dung lượng · danh sách tính năng theo release notes · sự tồn tại của "Translii" · nội dung 2 file API của nhà cung cấp · danh mục App Store Connect của eUp · registry của repo.
- **Chưa đối chiếu code.** Toàn bộ §1-§8 (công nghệ, luồng màn hình, thuật toán, ngưỡng) đọc từ tài liệu; nhiều chỗ tài liệu trích tới từng dòng code — điều đó chứng minh **tài liệu viết gì**, không chứng minh code hiện tại còn như vậy. Các claim quyền riêng tư ("không lên server", "ảnh không rời máy") là **lời tài liệu**, chưa kiểm binary.
- **Trạng thái tính năng lấy theo release notes bản đang bán + ROADMAP 20/08, KHÔNG theo trường Status trong từng PRD** — nhiều PRD không cập nhật sau khi ship.
- Mọi phát biểu **"không có / không tồn tại"** có phạm vi là **73 file .md + 3 canvas tại thời điểm 20/08 + sổ tuần**, không phải toàn bộ dự án. Kho thiếu `CHANGELOG.md`, `AGENTS.md`, `decisions.md`, `TASKS.md` (README có trỏ tới) nên **kho không tự giải được** các mâu thuẫn về trạng thái build/phát hành. Số file tăng từ 63 (đếm ngày 21/08) lên 76 (22/08) — chênh lệch chưa được đối soát từng file.
- **Số phễu là mẫu 13 người dùng, 2 ngày, mốc vào đang hỏng** — chỉ dùng để xác nhận đường ống.
- Một file chưa mở: video ~16MB trong thư mục vendor. Hai file frame đã xem là **bản ghi màn hình DeepL**.
- Mô tả luồng màn hình có phần đọc từ **design canvas dạng chữ**, không tương đương xem UI thật.

---

## 15. Đề xuất

### 15.1 Khuyến nghị chính — chưa đổ ngân sách thu nạp, và đây là ngưỡng để đổi ý

**Đề xuất: giữ chi phí thu nạp ở mức 0 cho tới khi đủ 4 điều kiện.** Không phải vì sản phẩm yếu — mà vì cả bốn thứ dưới đây đều làm tiền quảng cáo mất tác dụng hoặc không đo được kết quả.

| Điều kiện | Cách kiểm |
|---|---|
| 1. Hết lỗi P0 ở ba bước phễu + lỗi huy hiệu phiên đầu, trên **bản đang bán** | Product xác nhận số lỗi P0 còn lại theo bản; QA lại 3 bước trên máy thật |
| 2. Có **≥1 đường đọc số** cho sản phẩm này | Theo bản đồ §11: thử Play Console của nhà phát hành hiện tại, thử team ASC khác, hoặc xin quyền đọc dataset BigQuery |
| 3. **Giá thật đã chốt và đã đặt trên cả hai store** | Kiểm giá hiển thị trên paywall ở 2 thiết bị, 2 thị trường |
| 4. Bản vá quota đã lên store **và** đã có baseline tỷ lệ mua trước-vá | Đối chiếu 2 mốc thời gian, kèm ≥1 chỉ số không phụ thuộc cách đếm |

**Điều kiện bác bỏ chính khuyến nghị này:** nếu founder cần số thị trường gấp và chấp nhận đốt một khoản nhỏ để lấy tín hiệu, thì đổi thành **một đợt thử có trần** ở đúng một thị trường + một kênh, với điều kiện tối thiểu là (2) đã có — vì không có đường đọc số thì đợt thử không cho lại tri thức nào.

### 15.2 Câu hỏi định vị — hai nhánh, để founder chọn

Thay cho một câu hỏi trừu tượng, đây là hệ quả cụ thể của từng nhánh, dựng từ dữ kiện đã có trong file này:

| | **Nhánh A — bản hợp nhất thế hệ mới** | **Nhánh B — sản phẩm song song, phân khúc khác** |
|---|---|---|
| Ủng hộ | Lệnh của founder 18/08 (làm ja↔zh + phồn/giản) chính là hướng này; bản live đã có Nhật→Trung + nghĩa phồn thể | Panji hiện **không có offline** và còn P0 ở vòng lặp lõi, trong khi offline là điểm mạnh của app cùng nhà |
| Phải xử | Va chạm định vị + **chồng lấn từ khoá** với Mazii/Hanzii (các app cùng nhà tự đẩy giá thầu của nhau); rủi ro ăn vào tệp đang trả tiền | Phải trả lời **vì sao dùng chung đúng hai API từ điển đó**; phải chốt cơ chế chuyển tiếp giữa 2 app; và **ai giữ quyền publisher** |
| Số cần trước khi quyết | Mức chồng lấn từ khoá giữa Panji và các app cùng nhà trên cụm "dịch tiếng Nhật" | Tỷ lệ tra-từ → lưu → ôn phiên thứ hai trên tệp Mazii/Hanzii |

> **Điều kiện bác bỏ cả hai nhánh:** nếu tỷ lệ lưu-và-ôn trên tệp Mazii/Hanzii thấp, thì vấn đề không phải ma sát giữa 2 app mà là **ít người muốn làm bước lưu-và-ôn** — lúc đó cả hai nhánh đều sai đề và phải đổi wedge.

### 15.3 Làm được ngay, không chờ ai

1. Gỡ claim **"gợi ý từ liên quan"** khỏi mọi bản nháp copy.
2. Chốt **một cách gọi thuật toán** (FSRS) và đồng bộ ở 3 nơi (§13.6).
3. Dựng **danh sách đỏ IP** cho ẩn dụ thương hiệu (§13.4) rồi rà bộ creative hiện có.
4. Đề nghị Product **tách bộ đếm quota khỏi bộ đếm phân tích** để hai thứ không cùng vá một lượt (nếu không thì mãi không có chuỗi số so được).
5. **Panji đã có trong registry của repo** (mã `PA`, `active: false`) nên công cụ trỏ được tới sản phẩm này ngay khi có quyền đọc số.
6. Sửa **ảnh store còn chữ "Bamii"** — cần quyền publisher, nên xếp vào việc phải xin quyền, không phải việc tự làm.

### 15.4 Gán tên cho 13 câu hỏi

Câu 1-7 → **Product/Backend** (câu 1 và 2 chặn nhiều nhất, đề nghị trả lời trong tuần). Câu 8-11 → **Founder**. Câu 12-13 → **Marketing tự làm** sau khi có điều kiện (2) ở §15.1.

---

## 16. Danh mục sửa sau phản biện

Bản này đã sửa theo 6 luồng phản biện độc lập (73 phát hiện). Những chỗ đổi kết luận so với bản đầu:

| # | Bản đầu | Bản này |
|---|---|---|
| 1 | "Không có AI đắt tiền nào trong app"; "chi phí biến đổi **chỉ** nằm ở 3 endpoint + 2 API"; "đầu tư vào depth không tăng chi phí biên" | Bảng **6 đường tiêu tiền** kèm 2 ẩn số; kết luận đổi thành **có điều kiện** (§8) |
| 2 | Con số rơi "~77%" ở phần Chốt như phát hiện chính | Gỡ khỏi phần Chốt; khai rõ mốc vào phễu đang hỏng + đơn vị từng bậc (§0.8, §10) |
| 3 | "Free bị khoá **đúng bốn thứ**" (nói 2 lần, nội dung khác nhau) | **Một bảng gate duy nhất**, kèm 2 ô tài liệu tự mâu thuẫn (§9.1) |
| 4 | "Đã kiểm code: FSRS-4.5 là bản thật" | Hạ về đúng tầng bằng chứng: tài liệu + release notes store, **chưa kiểm code** (§4.2) |
| 5 | "Marketing không có quyền đọc số" | **Bản đồ quyền truy cập 5 dòng** — 1 đã kiểm, 4 chưa thử (§11) |
| 6 | "Trên đĩa có một sản phẩm thứ hai" (Translii), đẩy thành câu hỏi founder | **Đã tra 2 store: không tồn tại app nào tên Translii** ⇒ hạ về tư liệu/concept; giữ lại 2 việc thật (§0.10, §11) |
| 7 | "Không có đơn giá token ở bất kỳ file nào" | Giữ kết luận **và** đính chính bản 21/08 (đã mở lại 2 file, không có bảng giá) + đổi khung: đây là **quyết định định giá nội bộ** (§12.1, §9.3) |
| 8 | Hệ Level, chế độ Nghe, Review Stats ghi là "chưa ship" theo ROADMAP | **Release notes bản đang bán ghi đã có** ⇒ sửa theo quy tắc "store là sự thật" (§6, §4.3, §11) |
| 9 | "Mọi thử nghiệm giá/ngưỡng phải chờ phát hành bản mới" | **Giá đổi được từ store console**; chỉ ngưỡng quota mới cần phát hành (§0.7, §9.3) |
| 10 | Không truy hệ quả của bộ đếm phồng | Thêm **§9.2**: trần free thật ~6-7 câu/ngày · nudge nổ sai chỗ · bản vá nới free ~3x nên tỷ lệ mua sẽ giảm cùng lúc |
| 11 | "−50-60%" viết như kết quả kỳ vọng | Ghi rõ là **mục tiêu ước lượng của đội sản phẩm, chưa đo**, và lệch với hệ số 3x (§9.2) |
| 12 | 7 rủi ro dạng mệnh lệnh một chiều | **9 rủi ro, mỗi cái có điều kiện đóng + điều kiện mở lại** (§13) |
| 13 | Không có phần đề xuất | Thêm **§15**: khuyến nghị go/no-go có ngưỡng + 2 nhánh định vị + việc làm ngay + gán tên câu hỏi |
| 14 | "không có tham số quốc gia / không có nguồn install" | Sửa: registry event không có, **nhưng schema export GA4 có sẵn** `geo.country` + `traffic_source` (§10) |
| 15 | Thiếu 3 rủi ro | Thêm: cổng cảm xúc (chính sách store) · paywall không cưỡng chế được · mốc huy hiệu 100 từ vs trần free 50 thẻ |
| 16 | "142MB" vs "149MB" giữa hai báo cáo | Cùng một giá trị, khác đơn vị: **148,7 MB ≈ 142 MiB** (§11) |
| 17 | Tiêu đề "đọc kỹ toàn bộ tài liệu"; nguồn gộp 76 file | Bỏ chữ "toàn bộ"; tách **73 .md + 3 canvas + 1 file chưa mở** |

**Ghi chú định danh:** sản phẩm nằm trong `config/projects.json` dưới mã **`PA`** (định danh iOS `6793432787` + Android `com.eup.bamii`, đều kiểm từ trang store công khai 22/08; `active: false` kèm ghi chú lý do). Bản gốc của báo cáo này viết mã `PJ` vì được soạn trên nhánh cũ chưa có khai báo `PA`; mã đúng dùng trong danh mục là `PA`.

**Phát hiện của phản biện chưa xử trong bản này** (ghi để không mất): chưa dựng manifest đối soát từng file cho chênh lệch 63→76 file; chưa tra quy định hai store về cổng cảm xúc (đã đưa thành việc ở §13.8); chưa mở file video trong thư mục vendor.
