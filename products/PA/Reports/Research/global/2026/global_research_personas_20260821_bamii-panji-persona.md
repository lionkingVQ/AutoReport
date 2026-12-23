# Bamii / Panji — Chân dung người dùng (đánh giá riêng sản phẩm này)

> **Report Date:** 21/08/2026 · **Period:** tài liệu tới 17/08/2026 · bản đang bán 2.10.4 (21/08/2026)
> **Scope:** Persona / JTBD cho RIÊNG app Bamii-Panji. Không xét chồng lấn với sản phẩm khác cùng nhà (theo yêu cầu). Toàn cầu, đa nền tảng.
> **Nguồn:** (1) 63 file tài liệu dự án — trọng tâm `RESEARCH_User_Personas_JP_TW.md` (7 persona + phụ lục A/B/C) + 18 PRD + 16 dossier tính năng + registry analytics; (2) mô tả + release notes bản đang bán trên App Store; (3) **bằng chứng người thật vét ngoài tài liệu**: diễn đàn VOZ (người Việt tự học), PTT NIHONGO (người Đài học tiếng Nhật), khảo sát Tokyo Tsunagari 2022, ISA 2025, LINE WORKS 2023, luận văn NTNU 2024, và ~1.000 review store tiếng Việt/Trung của các app cùng phân khúc.
> **Sản phẩm:** Panji / Bamii (PA)
> **Phân tích bởi:** Claude
> **Yêu cầu bởi:** Leader MKT - LuongTD

---

## 0. Chốt (TL;DR — đọc 30 giây)

1. **Tài liệu có 12 chân dung (7 persona + 5 biến thể). Lọc bằng bằng chứng người thật thì còn 4 nhóm hành vi, và chỉ 1 nhóm được bản đang bán phục vụ trọn vẹn.**
2. **Nhóm được phục vụ trọn vẹn lại là nhóm tài liệu coi nhẹ nhất:** người Việt **tự học tại Việt Nam**, học qua nội dung thật của chính mình (truyện, anime, lyrics, bài báo). PRD gọi persona này là "thin", không có chân dung chi tiết — nhưng đây là nhóm duy nhất đủ cả ba lớp: tính năng đủ, nghĩa ra đúng tiếng Việt, giao diện tiếng Việt, có mặt trên storefront VN.
3. **Nhóm tài liệu xếp ưu tiên cao nhất theo quy mô lại là nhóm bị bằng chứng bác mạnh nhất về Ý ĐỊNH.** Lao động Việt ở Nhật (~345K) đông nhất, nhưng bằng chứng cho thấy họ chạm ngưỡng "đủ dùng" rất nhanh (ISA 2025: lý do không học nhiều nhất là *"đã biết tiếng Nhật nên không cần học"* — 32,9%; 49,6% từng học nhưng hiện không học), và khi bí thật thì họ dẫn theo người biết tiếng (~44,5%) chứ không mở app.
4. **Đối thủ thật của sản phẩm không phải app dịch, mà là giấy — sổ tay — Excel — và ma sát tạo thẻ Anki.** Ba lời tự kể độc lập trên VOZ: *"viết ra giấy để nhớ mặt chữ"*, *"viết vài từ mới ra tay rồi lâu lâu giơ lên nhẩm"*, *"dí vào excel mỗi ngày nhìn lại"*. Và lý do bỏ Anki là bước **tạo** thẻ, không phải mất niềm tin vào ôn tập: *"dùng anki trên đt để học nma cầu kì quá nên bỏ"*, *"ngồi làm bộ thẻ cũng ngán vcđ"*, một người tính rõ học 1 từ 2 phút nhưng soạn thẻ *"mất 5 phút là ít"*. → Câu bán lõi của app (*"Save any word with one tap — no typing, no setup"*) được chính người dùng phát biểu trước, bằng tiếng Việt của họ.
5. **Với người bản ngữ chữ Hán (Đài/Nhật), job KHÔNG phải NGHĨA mà là ÂM ĐỌC.** Người Đài trên PTT: *"chữ Hán nhận ra hết nhưng đều không biết đọc"*, và *"nhảy ra tra từ điển thì đứt nhịp đọc, mà bỏ qua thì lại không học được gì"*. Toàn bộ framing "dịch" trong tài liệu và trên store là framing của người nói tiếng Việt/Anh — không phải của nhóm này.
6. **Với người Việt ở Nhật, framing "dịch biển hiệu, thực đơn" là framing KHÁCH DU LỊCH, không phải CƯ DÂN.** Người thật đặt trọng tâm ở thư của quận, giấy bảo hiểm, giấy bệnh viện, chỉ dẫn công việc: *"đọc được tờ rơi và hiểu đúng giấy tờ thủ tục là ước mơ lớn nhất"*.
7. **Vấn đề nặng nhất về phương pháp: sản phẩm không đo được persona nào.** Trục phân biệt của cả 12 chân dung là quốc tịch / visa / tuổi / thành phố — trong khi registry analytics 164 dòng **không có một param nào** về nước, thị trường, trình độ, hay loại người dùng. Cách duy nhất suy ra "người này là ai" hiện nay là ngôn ngữ máy + storefront. Onboarding cũng không hỏi (màn chọn ngôn ngữ đã bị bỏ, lấy luôn ngôn ngữ máy). ⇒ Không persona nào có thể được xác nhận, bác bỏ, hay theo dõi.
8. **Chỉ số đang đo sai đúng nhóm đông nhất.** Nhóm "hiểu ngay" bị đo bằng NSM "số từ học được" — chính tài liệu đã phát hiện rồi để đó. Không có param cắt nhóm nên khi chỉ số xấu sẽ không tách được "sản phẩm kém" khỏi "mix người dùng nghiêng utility".

---

## 1. Điều phải nói trước: persona hiện không đo được

| Nơi lẽ ra phân nhóm được | Thực tế |
|---|---|
| Onboarding | Chỉ hỏi **học tiếng Nhật hay tiếng Trung** rồi bật nhắc học. Màn chọn ngôn ngữ đã bị bỏ (lấy ngôn ngữ máy). Không hỏi đang ở nước nào, đi học hay đi làm, học để thi hay để sống. Việc chọn ngôn ngữ học **còn không được ghi lại** |
| Micro-survey trong app | 2 câu: *"Điều gì còn khiến bạn chưa hài lòng?"* + *"Bạn muốn góp ý thêm tính năng mới nào?"* — cả hai hỏi về **sản phẩm**, không hỏi về **người dùng** |
| Level System (bản 2.10.4) | Đây là **mảnh phân nhóm duy nhất do người dùng tự khai** (JLPT N5-N1 / HSK 1-6) — và nó không có PRD, không có lý do chọn persona trong bất kỳ file nào |
| Analytics | 164 dòng registry, **không có** param market/country, không có param level, không có user_property phân nhóm |

**Hệ quả cho Marketing:** mọi persona dưới đây, kể cả nhóm có bằng chứng mạnh, hiện chỉ kiểm được bằng nghiên cứu ngoài sản phẩm. Bốn thứ tối thiểu phải thêm để persona trở thành thứ đo được — xem §7.

---

## 2. Bốn nhóm hành vi thật (lọc từ 12 chân dung trong tài liệu)

Viết theo **hành vi + khoảnh khắc**, không theo nhân khẩu. Lý do: nhân khẩu (tuổi, nghề, thành phố) là thứ sản phẩm không đo được, còn hành vi thì đo được.

### A. "Biến thứ tôi đang đọc thành vốn từ" — người Việt tự học tại Việt Nam ✅ bằng chứng mạnh nhất

| | |
|---|---|
| **Khoảnh khắc kích hoạt** | Đang đọc manga/truyện/bài báo/lyrics/chat trên điện thoại, gặp từ lạ, không muốn rời khỏi thứ đang đọc |
| **Việc cần làm** | Hiểu từ đó ngay, **giữ lại** nó, và không phải gõ hay soạn thẻ |
| **Nỗi đau, bằng ngôn ngữ của họ** | *"nhìn mặt chữ toàn thấy mấy chữ quen quen nhưng không thể nhớ nghĩa của nó là gì"* (VOZ 20/09/2025) · *"viết hết 10 tờ A4 rồi mà đọc 1 đoạn hội thoại..."* (cùng người) · *"học trước quên sau"* · ma sát tạo thẻ: *"cầu kì quá nên bỏ"*, *"ngồi làm bộ thẻ cũng ngán vcđ"*, soạn 1 thẻ *"mất 5 phút là ít"* |
| **Câu đòi đúng chức năng lõi** | *"Các bác có cách nào tra từ điển và add nhanh một từ vào anki khi đang đọc báo ko ạ? ... phải đọc, tra từ, chọn nghĩa rồi copy từng tí một vô anki"* (VOZ 10/05/2020, lặp lại 2024) |
| **Đối thủ thật** | Giấy, mu bàn tay, Excel, và ma sát Anki — **không** phải app dịch |
| **Bản đang bán phục vụ** | **Trọn vẹn cả ba lớp.** Tính năng đủ (ja→vi, chạm từ ra nghĩa + furigana + nhãn JLPT, Read Pro dán bài/lyrics/chat, lưu hàng loạt, lưu 1 chạm không gõ, FSRS 4 dạng ôn, Level + danh hiệu), nghĩa ra tiếng Việt, giao diện tiếng Việt, có mặt storefront VN |
| **Thiếu — mở rộng, không phải lõi** | (1) **Nhận vào** danh sách từ có sẵn (Excel / ảnh sổ tay) — người ta đang giữ tài sản từ vựng ở đó; (2) **xuất ra / đồng bộ Anki** — nhóm power user học qua anime/manga đã có bộ công cụ riêng và chỉ đổi app nếu không bị giam từ đã lưu; (3) không có **bộ thẻ theo cấp** làm điểm vào, trong khi dòng chảy đại chúng ở VN là tải bộ sẵn theo cấp rồi mới tự thêm |
| **Nhánh thứ hai có khoảng trống rõ** | **Tiếng Trung → Việt.** VOZ 19/06/2024: *"mỗi tội chưa tìm được từ điển Trung - Việt nào cả"* và *"chưa có người Việt nào làm bộ từ điển cho Yomitan"*. Nhánh Nhật→Việt đã kín; nhánh Trung→Việt chạm-để-tra còn trống |

### B. "Đọc cho hiểu thứ quan trọng" — người Việt đang sống ở Nhật 🟡 phục vụ gần trọn, hở về tình huống

Tài liệu tách nhóm này thành **ba** persona (du học sinh trường tiếng/senmon · thực tập sinh và kỹ năng đặc định · kỹ sư văn phòng). Bằng chứng cho thấy đây là **một người ở ba chặng visa** — cùng cặp ngôn ngữ, cùng việc cần làm, cùng nước. Khác biệt thật chỉ là hai biến của **khoảnh khắc**: (a) loại văn bản gặp phải (giáo trình / bảng phân ca và giấy tờ / email dài), (b) có mạng hay không tại nơi dùng. Hai biến đó phải mô hình hoá thành thuộc tính tình huống, không phải tách thành ba persona rồi **cộng dồn quy mô** — cộng lại là phồng thị trường ba lần.

| | |
|---|---|
| **Khoảnh khắc kích hoạt** | Nhận thư của quận / giấy bảo hiểm / hợp đồng · mở bảng hướng dẫn an toàn ở xưởng · nhận tin nhắn kính ngữ của quản lý · đọc email-tài liệu dài của khách · đứng ở bệnh viện |
| **Việc cần làm** | Đọc **đúng** thứ quan trọng, không phải dịch cho vui |
| **Nỗi đau có bằng chứng** | Pain số 1 khi đọc là **"từ có chữ Hán khó" 77,6%**, rồi kính ngữ 61,0%; thứ giúp dễ đọc nhất là **"có furigana trên chữ Hán" 84,4%** — cao nhất trong 8 lựa chọn (khảo sát Tokyo Tsunagari 2022). Lời một người học: *"đọc được tờ rơi và hiểu đúng giấy tờ thủ tục là ước mơ lớn nhất"* |
| **Từ vựng họ đòi mà app không có** | *"Nếu có thêm từ vựng về chủ đề giao thông hoặc chủ đề thi bằng lái xe ở Nhật thì tốt biết mấy. Người việt học thì bằng lái cũng nhiều ấy"* — và từ hiện trường theo nghề (LINE WORKS 2023: chế tạo/vận tải/xây dựng đứng đầu về "không đọc được chữ Hán"; ăn uống/điều dưỡng đứng đầu về "thuật ngữ chuyên ngành"). **Nhãn JLPT N5-N1 không phủ được hai miền từ vựng này** |
| **Bản đang bán phục vụ** | Ngôn ngữ đủ cả ba lớp; phần đọc-hiểu khớp tốt (Read Pro là tính năng khớp bằng chứng nhất) |
| **Thiếu 4 thứ, đều thuộc tình huống chứ không thuộc ngôn ngữ** | (1) **Offline** — app online-only, mà người thật đòi thẳng: *"Mình muốn khi nâng cấp lên thì lúc k có wifi có thể dịch văn bản miễn phí"*; (2) **quota 20 lượt dịch/ngày + OCR nằm sau Premium** chặn đúng hành vi lõi của nhóm nhạy giá nhất; (3) không có **glossary hành chính** (在留 / 年金 / 健康保険) và không tóm tắt "việc cần làm — hạn chót"; (4) **framing store sai** — "sign, menu" là ngôn ngữ khách du lịch, nhóm này cần "thư — thông báo — giấy tờ" |
| **Điều chỉnh quan trọng về ý định** | Tài liệu xếp **lao động** là lõi vì đông nhất. Bằng chứng đẩy trọng tâm về **du học sinh trường tiếng/senmon và nhân viên văn phòng**: một nghiên cứu phỏng vấn 20 thực tập sinh Việt thấy *"hầu hết trả lời gần như không gặp bất tiện/khó khăn nào do tiếng Nhật"* — các ca khó đều do phiên dịch nghiệp đoàn hoặc người Nhật của công ty xử lý. (Nghiên cứu 2015, n nhỏ — đủ để buộc kiểm lại, chưa đủ để kết luận) |
| **Vị trí còn trống thật sự** | Job giấy tờ nên đặt ở **TRƯỚC** và **SAU** khoảnh khắc bí, không phải TẠI khoảnh khắc bí. Khoảnh khắc khủng hoảng đã có người chiếm (dẫn theo người biết tiếng ~44,5%, tổng đài tiếng Việt 24/7). Chỗ trống là **chuẩn bị** (đọc trước thư trước khi đến quận/bệnh viện) và **tiêu hoá** (giữ lại từ đã gặp để lần sau tự đọc) |

### C. "Đi lộ trình phồn thể" — người Việt ở Đài Loan 🟡 hở thuần kỹ thuật

Tài liệu nhét **hai người khác hẳn** vào một chân dung: du học sinh (52.974 năm 2025, tăng từ 39.610 năm 2024, ~45% tổng sinh viên quốc tế) và lao động di trú (~294.000, số Bộ Lao động Đài cuối 3/2026). Phải tách, vì động cơ khác loại:

- **Du học sinh** — học để học và làm. Bằng chứng đầy đủ, kể cả nguyên văn nỗi đau và nhu cầu Zhuyin: *"Tra từ phồn thể mà cứ ra giản thể, đóng tiền mà trải nhiệm chán thực sự"* (10/03/2025) · *"mình học phồn mà nó cứ dịch sang tiếng giản, khó chịu thật"* (25/02/2025) · *"thêm cài đặt cho việc muốn hiển thị zhuyin hay pinyin"* · *"cho thêm phần chú âm vào khi tra cứu từ đi ak, **để học cách viết tiếng trung bằng bàn phím** lun"*. → Câu hỏi mở mà tài liệu tự đặt ("người Việt ở Đài cần Zhuyin hay chỉ cần phồn thể hiển thị đúng?") **nay đóng được: họ cần Zhuyin, và lý do là để GÕ**, không chỉ để đọc âm.
- **Lao động di trú** — động lực **bắt buộc**: chương trình 移工留才久用方案 buộc nhóm phúc lợi xã hội / khán hộ công phải có chứng nhận Hoa ngữ từ 基礎級 (TOCFL Band A) trở lên, hoặc học ≥36 giờ. Đây là **loại động lực mạnh nhất trong toàn bộ tập bằng chứng** — gắn với quyền được ở lại. Nhưng nhóm này hiện **0 câu tự thuật** tìm được trên nguồn mở ⇒ chưa được xây persona chi tiết trước khi phỏng vấn.

**Bản đang bán:** ngôn ngữ đủ (zh→vi, giao diện tiếng Việt, có storefront TW) nhưng hở đúng phần làm nên "chuẩn Đài": (1) **không có chế độ khoá phồn thể toàn hệ** — phồn thể ở bản 2.10.4 chỉ có ở chiều Nhật→Trung, không phải chiều Trung→Việt mà nhóm này dùng; (2) **không có Zhuyin**; (3) **thang sai** — HSK 1-6 thay vì TOCFL Band A/B/C, và người dùng trừng phạt nhãn sai (*"Ghi tocfl mà toàn giản thể"*); (4) giọng đọc cố định giọng đại lục; (5) không có từ vựng kiểu Đài.

> Một lưu ý về cách "hiện cả hai": release notes 2.10.4 xử lý phồn thể như lớp phụ ("hiện nghĩa cả giản thể và phồn thể"). Voice cho thấy **hiện song song là không đủ** — đau thật là app **mặc định** giản thể. Nhóm này cần một chế độ khoá phồn thể xuyên suốt: nghĩa, ví dụ, thẻ ôn, OCR.

### D. "Chữ tôi đọc được, âm thì không" — người bản ngữ chữ Hán học ngôn ngữ kia ⚠️ job có bằng chứng, đường đi thì chưa

Đây là nhóm mà tài liệu mô tả **sai job**. Cả hai nửa đều tự nói ngược lại framing "dịch":

- Người Đài học tiếng Nhật (PTT NIHONGO): *"nhảy ra tra từ điển thì **đứt nhịp đọc**, mà bỏ qua thì lại không học được gì"* (12/11/2021) · *"đặc biệt phù hợp người mới — khi chữ Hán thì **nhận ra hết nhưng đều không biết đọc**"* · *"chỉ khi ghi cách đọc **trên** đúng chữ Hán tương ứng, lúc đọc ta mới biết rõ: 日→に, 本→ほん, 語→ご"* · và một câu đòi đúng cơ chế của app: *"khi đang xem web, đưa thẳng từ lạ tự chọn cùng phần giải nghĩa từ điển vào Anki tạo thành thẻ bằng một nốt bấm"* (24/11/2023).
- Người Nhật học tiếng Trung: nghĩa đoán được nhờ chữ Hán, thiếu là **pinyin/âm đọc**.

**Hai điều chỉnh cần ghi:**
- **Furigana chỉ là lý do tải app ở trình sơ-trung.** Người Đài đã đỗ N1 nói đọc kanji + hiragana trôi (chỉ chậm ~20% so với tiếng Trung), nghẽn nằm ở **katakana / từ ngoại lai** — *"tốc độ thành học sinh tiểu học"*. Nếu nhắm nhóm trình cao thì furigana không phải mũi nhọn.
- **Chiều Trung → Nhật không tồn tại trong bản đang bán.** Người Nhật gặp câu tiếng Trung sẽ nhận bản dịch tiếng Việt hoặc Anh. Đây là persona **chưa có đường đi trong app** — và tài liệu đã tự xác nhận là khả thi kỹ thuật, tức chặn ở quyết định ưu tiên, không ở công nghệ.

**Cảnh báo về chiều Nhật → Trung vừa mở:** chiều dịch đã có (kèm giản + phồn), nhưng nghĩa từ và ví dụ vẫn đi qua từ điển tiếng Việt/Anh, và toàn bộ mô tả store viết cho người nói Việt/Anh — người Đài mở gian hàng TW không thấy mình trong đó. Đây là ô **tính năng đi trước bằng chứng**: chưa có một người dùng nào của app lên tiếng, storefront TW có 0 đánh giá.

### Hai chân dung nên bỏ khỏi danh sách persona

- **Nhóm Nam Á đi đường cầu nối tiếng Anh** (Nepal / Myanmar / Sri Lanka / Bangladesh ~101K ở Nhật): tài liệu tách thành 2 persona. Thực chất đây là **một dòng ràng buộc sản phẩm**, không phải hai chân dung: 17 ngôn ngữ giao diện không có Nepali/Burmese/Sinhala/Bengali, và nghĩa chỉ ra tiếng Việt hoặc Anh. Sản phẩm đang phục vụ nhóm này **tình cờ**, không phải chủ đích.
- **"Người dịch nhanh ngoài đời rồi dần chuyển thành người học"** (persona tertiary trong PRD): dùng để hợp thức hoá việc bán quota dịch cho nhóm không có ý định học. Giả định "dần chuyển thành người học" **chưa từng được kiểm**, và bằng chứng đi ngược: 32,9% không học nữa vì *"đã biết tiếng Nhật nên không cần"*, một vozer nói thẳng *"đủ dùng ok trong công việc với cuộc sống r nên e k gấp lắm"*.

---

## 3. Bảy nhu cầu bằng chứng lộ ra mà tài liệu không có persona nào đòi

| # | Nhu cầu | Bằng chứng | Hàm ý |
|---|---|---|---|
| 1 | **"Làm cho tiếng Nhật DỄ ĐỌC"** — không phải dịch sang tiếng Việt | Nhóm trả lời **bằng tiếng Việt** có nhu cầu tiếng-Nhật-dễ **cao nhất trong mọi nhóm ngôn ngữ: 96,0%** (toàn mẫu 84,4%); 84,0% thấy dễ hiểu hơn khi tài liệu ghi rõ "dành cho người nước ngoài" (Tokyo Tsunagari 2022, n=25 cho nhóm Việt) | Một mặt sản phẩm khác hẳn cặp dịch: giản hoá câu Nhật + furigana + chú thích kanji khó, **giữ nguyên văn bản Nhật** thay vì thay nó bằng tiếng Việt |
| 2 | **Job giấy tờ đặt ở TRƯỚC và SAU khoảnh khắc bí** | Khi bí thật: dẫn theo người biết tiếng ~44,5% (ISA 2025) | Định vị mới, không có trong PRD nào: chuẩn bị + tiêu hoá, không phải cứu hộ tại chỗ |
| 3 | **Từ vựng thi bằng lái xe ở Nhật + từ hiện trường theo nghề** | Review xin thẳng; LINE WORKS 2023 theo ngành | Nội dung cạnh tranh được, có **mốc ngoài rõ** (đậu bằng lái) — cùng loại động lực với "cầm cái bằng N" |
| 4 | **Lưu từ khi đang ở app KHÁC** | Đòi từ 2020, lặp lại 2024 (VOZ) và 2023 (PTT) | Share-sheet / overlay / OCR ảnh chụp màn hình. Tính năng tự nhận clipboard **đã ship từ v1.4 mà store copy không hề kể** |
| 5 | **Nhận vào bộ từ có sẵn** (Excel, ảnh sổ tay) | *"dí vào excel mỗi ngày nhìn lại"* | Onboarding không có đường nhận tài sản từ vựng cũ |
| 6 | **Xuất ra / đồng bộ Anki** | Nhóm power user anime/manga đã có bộ công cụ riêng | Đây là **điều kiện đổi app** của nhóm đó. Không có thì họ không chuyển |
| 7 | **Zhuyin để GÕ bàn phím**, không chỉ để đọc âm | *"để học cách viết tiếng trung bằng bàn phím lun"* | Đóng được câu hỏi mở của tài liệu về phạm vi gói Đài Loan |

---

## 4. Ai KHÔNG nên nhắm (phần tài liệu đang trống)

Danh sách loại trừ duy nhất trong tài liệu loại theo **quốc tịch** và bằng **phán đoán** (lý do: "app nội địa đã mạnh") — trong khi chính tài liệu ghi "usage app theo quốc tịch: không có số liệu đáng tin". Năm nhóm nên loại, theo hành vi:

| Anti-persona | Nhận biết | Vì sao loại |
|---|---|---|
| **Người đã chạm ngưỡng "đủ dùng"** | Vẫn mở app nhưng lượt dịch/tuần giảm liên tục 3 tuần trong khi số phiên không giảm | 32,9% không học vì đã đủ; 36,0% tự khai nói đủ cho đời sống. Không tính vào mẫu số retention của job học |
| **Người coi app là cứu hộ một lần** | Phiên đơn lẻ đúng 1 lượt dịch rồi không quay lại trong 30 ngày | Khoảnh khắc khủng hoảng đã có người chiếm; nhóm này luôn thất vọng vì app cần mạng |
| **Thực tập sinh có phiên dịch nghiệp đoàn** | Chưa có tín hiệu trong data | Nghiên cứu 20 thực tập sinh nói ngược giả định. Phải hạ khỏi vị trí lõi cho tới khi phỏng vấn 8-10 người |
| **Người đi lộ trình phồn thể / thi TOCFL** | Storefront TW/HK + học tiếng Trung | **Loại tạm** cho tới khi vá xong khoá-phồn-thể, Zhuyin, thang TOCFL, giọng zh-TW. Nhắm trước khi vá = tự sản xuất review 1 sao, đã có tiền lệ nguyên văn |
| **Người học chương trình dạy bằng tiếng Anh** | Chưa có cách nhận ra trong data | Ý chí học bản ngữ thấp. Nêu để loại, chưa dùng được vì không đo được |

**Không persona nào trong tài liệu có điều kiện bị bác bỏ.** Đề xuất khuôn chung: nếu sau 8 tuần, nhóm mang tín hiệu của hành vi đó dưới 3% người hoạt động tuần, hoặc chỉ số job của nó không nhích so với nền → gỡ khỏi danh sách nhắm và ghi ngày gỡ.

---

## 5. Trung tâm 90 ngày — đề xuất, kèm điều kiện bác bỏ

**Chọn: người Việt tự học tại Việt Nam, học qua nội dung thật của chính mình.** Nhánh tiếng Nhật là lõi, nhánh tiếng Trung → Việt là lane thứ hai.

Bốn lý do, mỗi lý do có bằng chứng:

1. Đây là nhóm có việc-cần-làm được **người thật phát biểu gần như nguyên văn** bằng chức năng lõi của app, và lý do họ bỏ công cụ cũ đúng là thứ app này cắt (ma sát **tạo** thẻ).
2. Đây là ô **duy nhất** bản đang bán phục vụ trọn vẹn cả ba lớp ⇒ 90 ngày chạy được bằng marketing, **không phải chờ engineering**. Ngược lại: nhóm Đài cần Zhuyin + khoá phồn thể + thang TOCFL; nhóm bản ngữ cần nghĩa/giao diện tiếng Trung; nhóm ở Nhật cần offline + trợ lý giấy tờ.
3. Đối thủ thật là **sổ tay / Excel / ma sát Anki** — nên câu chuyện bán rõ và không cần so với ai.
4. Toàn bộ **tài sản copy đã có sẵn bằng tiếng Việt của người thật** (xem §6), và nhánh Trung → Việt có khoảng trống đã được chứng minh.

**Vì sao không chọn hai ứng viên còn lại:**
- **Người Việt ở Nhật** — là ví tiền lớn nhất (gian hàng Nhật của app cùng phân khúc có ~320/472 review mang dấu tiếng Việt, tức nhóm trả bằng yên), nhưng điểm vào của họ đòi **offline**, mà app hiện online-only. 90 ngày sẽ là cuộc đối đầu ở đúng chiều mình yếu.
- **Người Việt ở Đài** — gap rẻ nhất và thị trường tăng nhanh nhất, nhưng mọi việc cần làm đều là engineering, không kịp trong 90 ngày.

**Thấy gì thì lựa chọn này SAI:**
1. Đo được phễu translate → lưu thẻ mà tỷ lệ lưu ở nhóm VN thấp, hoặc D7 của người đã lưu ≥1 thẻ không cao hơn rõ người không lưu → giả thuyết "cắt ma sát tạo thẻ là điểm khác biệt" sai. **Đây là phép thử số 1, và hiện chưa chạy được** ⇒ việc đầu tiên của 90 ngày là **nối đo lường, không phải chạy ads**.
2. Phần lớn phiên xuất phát từ camera/OCR chứ không từ dán-đoạn hay gõ → điểm khác biệt thật là công cụ dịch tại chỗ (nhóm ở Nhật/Đài), không phải người tự học ở VN.
3. Quota 20 lượt dịch/ngày + Read Pro sau paywall chặn ngay ở hành vi lõi, không có đường free đủ dài để hình thành thói quen → nhóm này (nhạy giá nhất) không tự nuôi được, phải chuyển trung tâm sang nhóm trả bằng yên.
4. Nhóm power user anime/manga trả lời rằng điều kiện đổi app là xuất được sang Anki, và ta không làm → hạ mục tiêu 90 ngày từ "chiếm nhóm học qua nội dung" xuống **"thay cuốn sổ tay"** (khối lượng lớn hơn, ý định thấp hơn).

---

## 6. Tài sản copy — ngôn ngữ bản ngữ của nỗi đau

Đang có khoảng cách giữa cách người dùng nói và cách store nói.

| Người thật nói | Store / tài liệu đang nói |
|---|---|
| *"nhìn mặt chữ toàn thấy mấy chữ quen quen nhưng không thể nhớ nghĩa của nó là gì"* | "closes the loop" |
| *"học trước quên sau"*, *"chẳng dùng giờ quên sạch"* | "remember them for life" |
| *"Dịch đoạn văn xong rồi từ nào không biết có thể nhấn vô là biết nghĩa"* | "biến khoảnh khắc tra từ thành ôn tập lâu dài" |
| *"Đọc lại sổ tay từ vựng, vở mà mình tự viết"* | "FSRS spaced repetition" |

**Đề xuất cụ thể:** đưa cụm *"quen quen mà không nhớ nghĩa"* và *"dịch xong, từ nào không biết chạm vào là ra nghĩa"* vào headline và caption screenshot. Nói **"sổ tay từ vựng của bạn tự đầy lên"**, không nói "FSRS / spaced repetition".

**Hai lưu ý ngược, đã có bằng chứng:**
- Store lấy *"Most apps make you follow a fixed course"* làm điểm yếu của người khác. Ở Việt Nam người mới **chủ động đi xin lộ trình/giáo trình**, và người có kinh nghiệm khuyên *"Không nên tự học. Cố gắng đến trung tâm học 1 khoá cơ bản"*. "Không theo giáo trình" là khẩu vị của nhóm immersion, không phải mặc định của thị trường.
- Trụ giữ người đang là streak + nhắc mỗi ngày. Nhưng đúng cơ chế này là nơi phân khúc **đã rơi** ở công cụ cũ: bỏ vì *"cầu kì quá"*, *"ngán"*, nợ ôn dồn (một người kể backlog 1.200 thẻ sau 1 tháng nghỉ). FSRS/streak là điều kiện đủ, không phải điểm bán — và nếu thiết kế theo lối phạt-vì-nghỉ thì app cắt được ma sát tạo thẻ rồi lại rơi ở ma sát nợ ôn.

**Hai quyết định go-to-market không có trong tài liệu nào:** (a) gian hàng Nhật của phân khúc này gần như toàn người Việt (~320/472 review có dấu tiếng Việt, chỉ 26 có kana) → đủ dày để làm listing/CPP riêng cho Nhật với ví dụ đời sống ở Nhật; (b) kênh vào **không phải tìm kiếm trên store**: người nước ngoài ở Nhật lấy thông tin qua mạng xã hội 78,7% (Facebook 33,3%, YouTube 16,1%, TikTok 13,5%). Với Đài, tín hiệu duy nhất họ dò là "phồn thể / Đài Loan / TOCFL" — họ liên tục phải hỏi *"app này dạy phồn thể hay giản thể vậy"*. Một app để "Japanese & Chinese" chung chung bị loại ngay ở vòng hiển thị.

---

## 7. Bốn thứ tối thiểu để persona trở thành thứ đo được

Kèm ràng buộc bắt buộc: guard riêng tư của dự án chặn ghi nội dung chữ người dùng vào analytics ⇒ mọi tín hiệu dưới đây phải là **số hoặc mã**, không phải chữ.

| # | Cần thêm | Trả lời được câu gì |
|---|---|---|
| 1 | **Mã mục từ điển** (hoặc bản băm) trên mỗi lượt tra | "Tra lặp cùng một từ" — tín hiệu chuyển từ *dùng* sang *học*, và là trigger gợi ý lưu thẻ tốt hơn ngưỡng cứng "sau 3 lần dịch chưa lưu" |
| 2 | **Nguồn nhập** (gõ / dán / ảnh / camera / giọng nói) + **nhóm độ dài** đầu vào | Tách người xử lý văn bản dài khỏi người tra từ lẻ — tức tách nhóm B khỏi nhóm A mà không cần hỏi họ |
| 3 | **Đếm lượt dịch thất bại vì mất mạng** | Biến "offline" từ giả định persona thành số đo, **trước khi** bỏ tiền làm |
| 4 | **Ghi lại việc chọn ngôn ngữ học lúc onboarding** (hiện không ghi) | Tỷ lệ chọn tiếng Nhật vs tiếng Trung ở đầu phễu — hiện hoàn toàn không biết |

Tiền đề chặn cả bốn: **Firebase chưa nối BigQuery**. Cộng thêm: không có param thị trường nên storefront + ngôn ngữ máy là proxy duy nhất cho "người này ở đâu".

---

## 8. Caveat

- **Toàn bộ review dùng làm bằng chứng KHÔNG phải review của app này** — app này có 0 đánh giá. Nguồn là review của các app cùng phân khúc (từ điển Nhật-Việt, từ điển Trung-Việt, app luyện TOCFL). Nghĩa là: bằng chứng **hợp lệ để xác nhận NHU CẦU của phân khúc**, **không hợp lệ để xác nhận sản phẩm này có khớp hay không**. Mọi câu dạng "bản đang bán đã kéo persona này lại gần" vẫn là suy luận từ mô tả store.
- Vì đây là đánh giá riêng sản phẩm (theo yêu cầu), báo cáo **không** xét chồng lấn với sản phẩm khác cùng nhà. Cần ghi lại một dữ kiện để không bị bất ngờ về sau: hai nhánh có bằng chứng mạnh nhất (người Việt ở Nhật, người Việt ở Đài) cũng là hai nhánh mà nguồn bằng chứng đến từ review sản phẩm cùng nhà — sẽ phải xử lý ở vòng quyết định ranh giới, không phải ở vòng persona.
- Nhân khẩu trong tài liệu gốc (tên, tuổi, thành phố, nghề) là **chi tiết minh hoạ do người viết đặt** — chính tài liệu ghi vậy. Không dùng để sizing.
- Quy mô các nhóm trong tài liệu **không được cộng dồn**: ba persona ở Nhật là một người ở ba chặng visa, cộng lại là phồng ba lần.
- Nhóm lao động di trú ở Đài và người Nhật học tiếng Trung hiện **0 câu tự thuật** → chưa đủ để xây persona chi tiết, phải phỏng vấn trước.
