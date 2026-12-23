# Voice-of-user TOPIK II từ dữ liệu nội bộ (CSAT, review, phỏng vấn, đối thủ, roadmap)

**Ngày tổng hợp**: 22/10/2026 · Nguồn: các file nội bộ trong repo (đường dẫn ghi theo từng ý). Không chứa PII.
**Dùng cho**: [[reports/analysis/2026-10-22-topik-ii-market-vs-app-gap.md]]


**Ngày:** 22/10/2026 · **Phạm vi:** chỉ đọc dữ liệu có sẵn trong repo `/Users/Atom/BU2_Data`, không sửa file nào · **Không chép PII** (tên người phỏng vấn, tên reviewer, email đều bỏ).

## 0. Lưu ý về độ tin cậy

- **CSAT không có cột level.** File CSAT chỉ ghi feature, sao, ngôn ngữ, Premium. Comment được gán cho TOPIK II khi: (a) nói rõ cấp 3–6 hoặc TOPIK II; (b) nói về Viết hay Nói (hai tab này chỉ hiện với TOPIK II, xem `reports/analysis/2026-10-05-topik-writing-flow.md`); (c) chê "quá dễ" hoặc xin "nâng cao". Comment về bài thi, giải thích, audio thì áp cho cả TOPIK I và II.
- Đã loại `survey_after_purchase`. File converted vốn không có feature này, chỉ có home, theory, exam, pdf, listen_practice…
- Khoảng 27–30% comment ≤2★ thực ra là tích cực. Phần đếm dưới đây dùng mã polarity (`-`, `~`, `+`) đã code sẵn trong file, không dùng số sao.
- **Review store của Migii** (`data/operational/product/appstore-reviews/2025-appstore-topik-eps-topik-app-*`) bị lỗi encoding UTF-16, mất dấu tiếng Việt, tiếng Hàn và tiếng Trung. Chỉ đọc được review tiếng Anh/Nga và một phần tiếng Việt. Bản tóm tắt sạch nằm ở `data/converted/appstore-reviews-topik-apps.md`. Không có file FunPik nào parse được.
- Phỏng vấn chỉ có n=4 (3 người có nội dung), đều là sinh viên Hanu hoặc du học sinh. Mẫu bị lệch về nhóm học thuật.

---

## 1. Pain point và feature request của user TOPIK II

### 1.1 Bối cảnh định lượng: tệp TOPIK II là ai

Nguồn: `reports/analysis/2026-10-22-topik-ii-user-behavior.md`, `reports/analysis/2026-10-09-hsk-topik-growth-drivers-2027.md` (mục 2A)

- 13.377 user hoạt động, bằng 25,5% MAU, nhưng chiếm khoảng 50% người mua. CR 1,96% so với 0,74% của TOPIK I. 22,9% user đang là Premium.
- **56% ở Hàn Quốc, và 78% trong số đó dùng máy tiếng Việt**, tức là người Việt ở Hàn. KR đóng góp 61% người mua TOPIK II. VN 15%, TW 25% (CR 3,3%, mẫu nhỏ).
- Chỉ 2,8% user TOPIK I chuyển lên TOPIK II. 42% user TOPIK II vẫn vào bài từ vựng cấp 1.
- CR theo tính năng dùng trước khi mua: Lộ trình 7,28%, Lý thuyết nâng cao 7,21%, Đề dự đoán/đề khó 7,02%. Viết 3,1%, Viết AI 3,6%, Nói 1,3%, Đọc 2,9%.
- Phễu Viết: 2.396 user vào → 300 user nộp (12,5%); 65% user vào màn làm bài nhưng không nộp. Viết AI: 727 user vào màn → 394 user bấm chấm (54%).
- Phễu Nói: 1.235 user vào → 104 user nộp (8,4%); 69% dừng trước khi bắt đầu (micro, paywall `practice_speaking`).
- Google Trends VN: lượt tìm "TOPIK 4" +122%, "TOPIK 5" gấp khoảng 8 lần. Theo kỹ năng, Viết chiếm 38% lượt tìm, Nghe 37%, Nói 1% (growth-drivers 2A.B).

### 1.2 Theo kỹ năng

Nguồn CSAT: `data/operational/product/csat/migii-topik-csat-2026-t01-t10-converted.md` (mục 6–7). Lượt đếm dưới đây do tôi đếm tay trên danh sách comment đã code.

**Viết (51–54)**: khoảng 8 comment CSAT, ít về số lượng nhưng có data hành vi hỗ trợ.
- Thiếu hoặc yếu: "không có chỗ cho mục kĩ năng nói – viết" (T1); "phần viết vẫn còn hạn chế" (T5, Premium); "nâng cấp đọc viết" (T4); "phần viết khó hiểu" (T5, Thi thử, 1★, Premium).
- Muốn được chỉ lỗi: "giúp mình… thi đỗ topik 4 vào lần thi tháng 4… chỉ lỗi sai và rèn luyện" (T3, Premium).
- Chấm AI chưa tin cậy: "điểm chấm không đúng nhưng hài lòng" (T3, Thi thử); AI1 "kém" ×2 (T4, T7). Mã AI1 có 5 lượt nhắc, 4 lượt chê.
- Viết tay/bút: "muốn sử dụng bút iPad để viết và phân tích đáp án như thi trên giấy" (T7, Thi thử, Premium). Có thêm 3 comment xin dùng bút hoặc Apple Pencil ở Ghi chú/Tài liệu.
- Từ data hành vi: user "không biết bắt đầu từ đâu", rơi 48% sau màn hướng dẫn và 67% lúc đang làm bài. Hướng dẫn đọc nhiều nhưng chỉ 4,4% đi tiếp sang Luyện đề (`reports/analysis/2026-10-13-topik-writing-flow-reconstruction.html`).
- Phỏng vấn: SV Hanu TOPIK 5 xếp Viết 7/10. Đề xuất bài tập dịch, định ngữ, viết lại (`data/converted/user-research-migii-topik-phong-van-khach-hang.md`).
- Đối thủ: user TOPIK Note xin chấm bài viết (3 review TW/JP) (`reports/market-research/2026-10-21-topik-note-review-sentiment.md`). Review "TOPIK EXAM": phần Viết chỉ có ô trả lời, không có đề; "không vào được TOPIK II, nhất là phần Viết". Topik Test: "kỹ năng viết bị lỗi".

**Nói / phát âm**: mã A3 (ghi âm & chấm phát âm) có 39 lượt nhắc, 37 lượt chê, avg 2,95★, 51% từ Premium. Thêm khoảng 6 request luyện nói.
- Chấm sai: "đọc đúng hết mà khi đánh giá điểm là 0/30"; "nói đúng rất nhiều nhưng kết quả 0/40"; "phát âm chuẩn mà không nhận diện đúng".
- Mic không thu: "không ghi âm được", "mic phải nói lại nhiều lần mới bắt", "trên laptop đọc đúng mà không được". Phần lớn rơi vào feature `theory` (game speaking trong từ vựng), không phải tab Nói TOPIK II.
- Xin luyện nói/giao tiếp: "Bạn không cho tôi luyện nói" (1★), "tui hông có thấy phần luyện nói", "giao tiếp nghe nói kém", "nên có thêm phần học giao tiếp", "phần học qua video luyện nói cần cải thiện".
- Store (Android, 13/11/2025): "nên thêm chức năng trò chuyện tiếng Hàn với AI bằng giọng nói". Một review 3★: "lộ trình bài bản khá ổn nhưng mic vẫn còn hay lỗi".
- Phỏng vấn: Nói là kỹ năng khó nhất (tự chấm 5/10) vì thiếu môi trường. "Chưa có app nào giúp luyện nói tốt". Có đề xuất phòng luyện nói/phỏng vấn visa cho nhóm trung và cao cấp.
- Lưu ý ngược chiều: báo cáo growth-drivers khuyên **không ưu tiên luyện thi Nói 2027**, vì Nói chỉ chiếm 1% lượt tìm, kỳ thi Nói chỉ tổ chức ở Hàn và chưa dùng cho visa. Chỉ nên sửa lỗi mic.

**Đọc**
- "bài văn hơi dài mình đọc nản" (T3, Thi thử).
- Xin giải thích ngữ pháp và từ vựng theo cụm trong bài đọc/nghe (T4).
- "dịch thêm nhiều từ vựng chi tiết hơn ở các bài văn" (T6).
- "từ mới… không sát nghĩa theo đoạn và bị phân tách từ" (T6, Premium).
- Store: "phần dịch thuật khi bấm vào… không phải nghĩa của từ trong đoạn".
- Không highlight được bài (T9). "ko có phần đọc" (T7).
- Từ data: Đọc là tính năng luyện dùng nhiều nhất (20,3%) và là paywall chặn nhiều user TOPIK II nhất (637 user/tháng), nhưng CR chỉ 2,9%.
- Đối thủ: Easy6 có "Luyện đọc thông minh" với câu hỏi thích ứng theo trình độ và bản dịch bản địa.

**Nghe**: A1 (chất lượng audio) có 41 lượt nhắc, 33 lượt chê; A2 (audio không phát/thiếu) có 23 lượt nhắc, 19 lượt chê.
- Giọng AI/TTS: "Please invest in a better AI reading voice"; "giọng bằng AI… nhấn nhá giữa đuôi câu hỏi và câu nói chưa rõ"; "ngữ điệu audio nghe ngang"; rè; lúc nhanh lúc chậm.
- Lệch nội dung: "nhiều audio bị thiếu so với script"; "đáp án khác file nghe"; "thoại nam nữ lộn xộn"; "đoạn hội thoại và đáp án không liên quan".
- Format thi: "instructions written above each question like the TOPIK exam"; "để khoảng nghỉ 10–15s trước mỗi câu để đọc đề"; "Phần thi cần có cả script"; "Nên thêm phần nghe x1.2".
- Phỏng vấn: SV ~TOPIK 3 thấy Nghe khó nhất. Đề xuất "AI tối ưu lại audio như giọng đề thi thật".

**Từ vựng / Ngữ pháp và độ khó (đặc trưng TOPIK II)**: khoảng 10 comment chê "quá dễ" hoặc xin nâng cao.
- Độ khó: "lộ trình topik2 thì nên cho những bài khó hơn, ôn dễ như này bao giờ mới giỏi" (T4, 1★); "Tôi đã ở Hàn 8 năm cho bài khó hơn"; "bài kiểm tra chưa đủ đánh đố, còn dễ loại trừ"; "dễ đoán quá"; "chế độ kiểm tra bị dễ quá, chưa đánh giá đúng"; "nâng cao hơn"; "hãy giúp tôi có topik6"; "đa dạng kiểu kiểm tra và nâng độ khó".
- Ngữ pháp: "Ngữ pháp giải thích hơi ít và không bám thực tế"; "k có video giảng ngữ pháp". Phỏng vấn: "Phân tích ngữ pháp thiên về phân tích từ, chưa thấy giúp ích"; người dùng lên cao chuyển sang Naver/krdict vì có nhiều ví dụ và biết từ đi với tiểu từ nào.
- Nhóm cao cấp: phỏng vấn (TOPIK 5) cho biết khi lên cao "app không đáp ứng được"; cần từ chuyên ngành, giáo trình Sogang/Yonsei và tài liệu chuyên sâu.
- Đối thủ (review TOPIK Note): ví dụ vượt cấp, từ hiếm nhiều; xin phân biệt từ đồng nghĩa (review app "TOPIK - 한국어능력시험").

**Đề thi**: khoảng 12 comment xin thêm đề hoặc đề mới, khoảng 10 comment về format/chấm điểm.
- Thiếu đề, đề cũ: "cho ít đề quá"; "ít đề quá" (PDF, 1★, Premium); "Không đủ đề topik cho đến hiện tại"; "Muốn có đề TOPIK mới nhất" (TH); "Thêm đề cũ kèm đáp án" (EN); "Xin thêm nhiều câu mới" (KM); "update lại… nay đã 2026" (ID); "cập nhật chậm" ×2; "đề giống ná ná nhau"; "pengen ada UBT free" (ID).
- Store: "số lượng đề chính thức hơi ít" (đã mua gói). Review đối thủ "TOPIK - 한국어능력시험": "increase the number of past question papers on the reading and listening part".
- Điểm số và tiêu chí khó hiểu: "điểm tối đa 100 tôi đạt 95 vậy vẫn trượt là sao"; "7/29 là gì? Đỗ 80 thì mình 70 à?" (MY); "採点基準の詳細が知りたい" (JA, muốn biết tiêu chí chấm). Review đối thủ cũng chê không hiện điểm hoặc đỗ/trượt.
- Chế độ làm bài: "閱讀卷同聆聽卷點解唔可以分開做？" (tw, muốn tách đề Đọc và Nghe để làm riêng); "làm bài không giới hạn thời gian" (tw); "không gộp kết quả"; "không xem lại bài kiểm tra được"; "muốn có video chữa đề" (Premium). Phỏng vấn: TOPIK 5 chủ yếu "làm đề + chữa đề".

### 1.3 Theo trải nghiệm chung

| Nhóm | Số đếm (CSAT) | Ví dụ / ghi chú | Nguồn |
|---|---|---|---|
| **Giá & paywall (M1)** | 146 lượt nhắc, **105 chê** (impact #1); 17% chê từ Premium | "tưởng free ai ngờ premium", "cho dùng thử 3 ngày", "chỉ học được 1 bài từ vựng", "nhiều gói quá, đắt". Store: "very expensive pay wall… as a student I used to be able to afford it" (EN); "очень дорого" (RU); mua gói vĩnh viễn 1,4 triệu nhưng 2 tháng sau bị khoá, bắt mua tiếp (VN); giá hiển thị 18€ nhưng lúc thanh toán 533€ (FR). Paywall tăng ×2,3 từ H1 sang Q3 (đo theo HSK); TOPIK vẫn cao nhất | CSAT; `data/converted/appstore-reviews-topik-apps.md`; `reports/analysis/2026-10-07-hsk-topik-csat-thematic.md` |
| **Lỗi chức năng (T2)** | 67 chê, 72% từ Premium | Đấu trường 13,7/100 comment; không vào được ngữ pháp (T1, nhiều lượt); iPad không mở được điểm ngữ pháp. Store KR: không xem được lịch sử luyện tập, đề không hiện, ghi chú lỗi | CSAT; appstore summary |
| **Tài khoản / đồng bộ / mở khoá (T3)** | 34 chê, avg 2,09★ (thấp nhất) | "đóng tiền rồi nhưng chả thấy gì"; Premium không đồng bộ giữa các thiết bị; quên mật khẩu không đổi được | CSAT; appstore |
| **Lag / crash (T1)** | 42 chê | TW: Migii iOS 2,3★ (14 rating), review T8–T10 toàn 1–3★: crash, màn xám, mất tiến độ, trả phí vẫn có quảng cáo | `reports/market-research/2026-10-20-migii-topik-doi-thu-moi-tw.md` |
| **Nội dung / dịch sai (C1)** | 37 chê, 54% Premium | Bản tiếng Thái 15,3/100; Nga, Trung, Nhật đều lỗi; "Family" hiện 가구; giải thích 繁中 bị lẫn tiếng Việt. TW: "有中文詳解會更好" | CSAT |
| **Giải thích đáp án (C2)** | 42 lượt nhắc: 12 chê, 17 khen | Khen "siêu chi tiết", "giải thích dễ hiểu". Chê "Nhiều câu ngữ pháp chưa có giải thích", "giải thích không phù hợp với đáp án", "không thuyết phục"; xin "chữa ở mỗi câu… cấu trúc ngữ pháp", "mẹo làm bài", video chữa đề | CSAT |
| **Thiếu nội dung (C5)** | 88 lượt nhắc, 28 chê | Phần lớn là người mới xin bảng chữ cái (TOPIK I). Phần của TOPIK II: Nói/Viết, đề, video ngữ pháp | CSAT |
| **Quảng cáo (M2)** | 30 chê | Free bị quảng cáo xen màn ngay trong luồng Viết (236 user ở màn hướng dẫn) | CSAT; writing-flow-reconstruction |
| **Thiết bị (iPad, bút, laptop, web)** | ~7 | Bút iPad/Apple Pencil, học trên máy tính, in khi dùng web. Phỏng vấn: "thích hợp học iPad hơn điện thoại"; tablet có phiên dài nhất (51 phút) | CSAT; bible |
| **Điểm khen** | G2 268, C3+ 44, U2+ 35 | "đề sát", "giống thi thật", "luyện tập được cả 4 kỹ năng". iOS: "thi thử online đúng chuẩn… cho ai muốn đạt topik cao"; "đề thi dư dật, giải thích dễ hiểu mọi cấp độ" | CSAT; appstore |

**Theo quốc gia/ngôn ngữ (CSAT):** vi 76,9%; en **59,4%** (≤2★ 25,2%); tw 68,6%; th 71,3%; cn 65,1%; ja 51,8%; kr (quốc gia) 76,3% với 47% Premium. Tệp KR là nơi có nhiều TOPIK II nhất, và CSAT ở đây tương đương VN.

---

## 2. Ma trận tính năng TOPIK II: Migii và đối thủ

Nguồn đối thủ:
- `data/operational/research/korean/competitors/2026-topik-competitors-analysis-converted.md`
- `migii-topik-240424-_competitors-in-kr-vn-converted.md`
- `migii-topik-báo-cáo-đối-thủ-cạnh-tranh-converted.md`
- `2026-10-topik-note-reviews-converted.md`
- `reports/market-research/2026-10-20-…tw.md`, `…2026-10-21-…sentiment.md`
- growth-drivers 2A.C

Nguồn Migii: `data/product-wiki/topik-product-bible.md`, `data/product-wiki/topik-overview.md` (§11), các báo cáo hành vi.

| Năng lực | Migii TOPIK hiện có | Đối thủ có gì | Đánh giá Migii |
|---|---|---|---|
| **Chữa Viết AI 51–54** | AI chấm câu 53, 54 (live Q1/2026), có điểm, nhận xét và bài viết lại; câu 51, 52 lên kế hoạch Q2, nhưng brief 22/09 vẫn ghi "nên là priority Q4" nên **chưa xác nhận đã live**. Có hướng dẫn 3 dạng bài và test mode. Gói AI tách riêng (`isPremiumAi`) | **My TOPIK**: AI chấm, $9,99/tháng, đánh ASA từ khoá "migii topik". **TopikLab**: AI chấm Viết. **Examory**: $19/tháng. **FunPik**: giáo viên chấm câu 52–54 qua IAP ($1,99 / $9,90 / $10,90, mất khoảng 1 ngày). **TOPIK Note**: chưa có (user đang xin) | **Có lợi thế nhưng yếu ở trải nghiệm.** Chỉ 1,9–2,4% user TOPIK II hoàn thành; không có màn nhập bài và không lưu nháp; event `part_No` sai; CSAT AI mẫu nhỏ. "AI chấm là điều kiện để không thua, không phải lợi thế khác biệt" (growth-drivers) |
| **Giao diện thi Viết thật (원고지 PBT / gõ IBT)** | Không thấy giấy kẻ ô 원고지 hay chế độ gõ IBT. Có thư viện nhận dạng chữ viết tay (`google_mlkit_digital_ink_recognition`) nhưng không thấy dùng cho Viết | **Easy6**: lưới 원고지 20×25 với quy tắc khoảng cách tự động; **chế độ IBT** cho 3 câu mới (51 điền chỗ trống, 52 biểu đồ, 53 bài luận ngắn), đếm chữ, chủ đề IBT; bổ sung kho biểu đạt mẫu cho Viết | **Thiếu** |
| **Luyện Nói và chấm phát âm** | Tab Speaking TOPIK II (8,4% user vào, 8,4% nộp); 13 loại bài phát âm; game speaking trong từ vựng; Deepgram. Không có hội thoại AI. *Bible ghi "Nói: Chưa có", tức là tài liệu đã cũ* | FunPik (luyện nói qua video, "Speaking practice" 250–500 view/video); Eggbun (chatbot Lanny, 550 bài); Teuida (phản hồi phát âm tức thì, video góc nhìn thứ nhất); HeyKorea. Chưa thấy app nào chấm riêng bài thi Nói TOPIK (말하기) | **Yếu:** nhận diện giọng nói là pain point (37 chê, có "0/30"). Đã được ghi là điểm yếu trong SWOT từ 2024 |
| **Đề IBT** | Không có chế độ IBT riêng | Easy6 (IBT mode); topik.go.kr (chế độ thi như thật, miễn phí, không có giải thích) | Thiếu, nhưng IBT chỉ khoảng 1,1% thí sinh nên growth-drivers không ưu tiên |
| **Đề theo kỳ / đề thật** | Full / Mini / Hard test; **Đề dự đoán theo kỳ** (105→108, gói upsell bán chạy nhất); PDF + QR; quét phiếu trả lời; tự tạo đề | **TOPIK Note**: 24 đề / 2.014 câu đề thật, thi thử tính giờ, chấm 200 điểm, giải thích 繁中 (cả phương án sai), thẻ từ hiện "xuất hiện N lần trong đề". **TOPIK - Thi Năng lực**: cập nhật sau mỗi kỳ, thi theo chủ đề. **Topik Test**: khoảng 30 đề, rẻ, ~66% share VN dù không update | Mạnh ở đề dự đoán. **Yếu về độ mới và số lượng đề** theo cảm nhận user (khoảng 12 comment) |
| **Giải thích** | Giải thích đáp án chi tiết; AI phân tích ngữ pháp (parser heykorea); lý thuyết từng dạng bài (adoption 25%) | TOPIK Note: giải thích bản địa cả phương án sai, chú thích Hán tự. Topik Test: dịch câu hỏi. FunPik: video giáo viên. Đề xuất chung: video chữa đề | Được khen nhiều hơn bị chê. **Thiếu**: giải thích ngữ pháp theo câu/cụm trong Đọc, video chữa đề, bản dịch 繁中/Thái/Nhật chuẩn |
| **Lộ trình theo mục tiêu điểm** | Lộ trình 30/60/90/180 ngày (CR 7,28% ở TOPIK II); D-day kỳ thi chưa rõ. **Không có thuộc tính cấp mục tiêu hay ngày thi** | "TOPIK - Thi Năng lực": VIP lộ trình cá nhân hoá theo mục tiêu và trình độ. TOPIK Note: D-day kỳ thi, lịch 2027. FunPik dẫn đầu feature mapping ở Lộ trình. Kế hoạch H2 ghi "Learning Path: Migii thua" | **Yếu**: user chê lộ trình TOPIK II "quá dễ"; chưa cá nhân hoá theo cấp 3/4/5/6 |
| **Từ vựng theo cấp** | Level 1–6 + từ vựng nâng cao (chuyên ngành, chủ đề) + FSRS + widget; nhiều giáo trình (Sejong, Kyunghee, Yonsei, Seoul, Sogang, KIIP) | TOPIK Note: 9.000+ từ, SRS SM-2, 242 ngữ pháp, gắn tần suất xuất hiện trong đề. TOPIK Plus: liên kết từ với câu đề thật. "TOPIK - 한국어능력시험": quiz 6k từ | Đủ nội dung, nhưng 42% user TOPIK II vẫn vào cấp 1. **Chưa gắn từ với đề thật** như TOPIK Note/Plus |
| **Dự đoán điểm / level** | Chấm điểm thi thử + chứng chỉ; Dashboard "The Coach" ở dạng kế hoạch | FunPik: dự đoán level TOPIK từ tỷ lệ đúng Đọc/Nghe/Viết. TOPIK Note: chấm thang 200 | **Yếu ở phần giải thích điểm**: user không hiểu cách tính đỗ/trượt và tiêu chí chấm |
| **Đọc thích ứng** | Luyện đọc theo dạng bài | Easy6: câu hỏi thích ứng theo trình độ | Thiếu cơ chế thích ứng (đã có "Gen đề theo lỗi sai" trong kế hoạch) |
| **Nội dung cao cấp (5–6), biên phiên dịch** | AI biên phiên dịch: kế hoạch launch T8, chưa thấy báo cáo đã ship | Chưa thấy đối thủ nào làm | Cơ hội cho nhóm 5–6, nhưng trạng thái chưa rõ |
| **AI chatbot hỏi đáp** | Bible ghi "Active (Deepgram)", trong khi kế hoạch H2 ghi launch T12, nên tài liệu đang lệch nhau. CSAT: "hỏi AI migii từ đêm đến sáng không trả lời" | Hanja Hero (AI chatbot 19/06); Eggbun | Chưa ổn định |
| **Giá** | Nhiều gói: Premium, AI, EPS, Premium+AI (TW: NT$490–2.490) | TOPIK Note: mua đứt "買一次就夠", được khen ở mọi thị trường; FunPik: IAP lẻ; Topik Test: lifetime 299k | Bài so sánh của TOPIK Note chê Migii "nhiều gói, phải xem kỹ"; M1 là pain point #1 |

---

## 3. Roadmap hiện tại cho TOPIK II (để tránh đề xuất trùng)

### 3.1 Đã làm

Nguồn: `operations/product-roadmap-topik.md`, bible, các báo cáo

- AI chấm Viết câu 53, 54 (Q1/2026).
- Lý thuyết từng dạng bài.
- Đề dự đoán kỳ 105, 106, 107, 108 (mỗi kỳ).
- Đấu trường TOPIK (phase 2 bỏ chặn thời gian).
- Chuẩn hoá format đề.
- Học qua video v2 (dictation).
- Tab Luyện Nói TOPIK II.
- FSRS từ vựng và widget (đang đánh giá).

### 3.2 Đã lên kế hoạch năm 2026

Nguồn: `operations/product-roadmap-topik.md`, `operations/2026-product-plan-topik-may-dec.md`, `data/product-wiki/topik-overview.md`

| Hạng mục | Mốc | Trạng thái theo tài liệu |
|---|---|---|
| AI chấm Viết câu 51, 52 | Q2 (T4 + 2 tháng) | Planned; brief 22/09 vẫn đề xuất làm, nên **chưa xác nhận đã live** |
| Gộp Premium + AI (Premium+) | Q2 | Planned; TW đã có gói Premium+AI |
| Module/AI biên phiên dịch (nhóm TOPIK 5–6) | Research T5 → launch T8 | Không thấy báo cáo launch |
| Practice UX redesign (adoption luyện thi 30% → 55%) | T7–T9 | — |
| Dashboard cá nhân hoá "The Coach" (đánh giá trình độ + lộ trình) | Launch T10 | **Không có trong kế hoạch Q4 thực tế** |
| Gen đề theo lỗi sai + trình độ | Launch T11 | **Không có trong kế hoạch Q4 thực tế** |
| AI Chatbot (hỏi đáp, giải thích ngữ pháp, hội thoại) | Launch T12 | **Không có trong kế hoạch Q4 thực tế** |
| Tự tạo đề / up câu hỏi | Q3 | — |

### 3.3 Kế hoạch Q4/2026 thực tế

Nguồn: `operations/quarterly/2026-Q4-TOPIK-plan.md`. Chiến lược quý: maintain, chỉ cải thiện nhỏ.

- **T10: Cải thiện UX phần Writing.** Mục tiêu completion 20% → 50%, tăng gấp 2,5 lần lượt xem paywall cuối luồng, số đơn tăng gấp 2.
- T10: Thay đổi luồng bán đề dự đoán. T11: Đề dự đoán kỳ tiếp theo.
- T10–T11: Widget từ vựng.
- T12: không triển khai.

### 3.4 Parking lot

Nguồn: roadmap

- Luyện nói với AI (chờ công nghệ speech đủ tốt).
- Tối ưu cho iPad/tablet.
- Học+Luyện TOPIK (chờ Gate 1a Q1/2027).
- Cẩm nang thanh toán KR.
- Nội dung Weverse/idol.

### 3.5 Đề xuất đã có trong báo cáo, chưa được chốt

Nguồn: `reports/analysis/2026-10-09-hsk-topik-growth-drivers-2027.md` §2A.D; `reports/analysis/2026-10-22-topik-ii-user-behavior.md` §8; báo cáo TW 20/10

- Thêm **cấp mục tiêu và ngày thi** vào onboarding; mặc định từ vựng cấp 3; tăng độ khó Lộ trình TOPIK II; luồng nâng cấp TOPIK I → II (user đi luồng này có tỷ lệ mua 9,6%).
- Gói "TOPIK 3/4 đúng hạn" cho du học sinh và người đổi visa: lộ trình đếm ngược tới kỳ thi và tới mốc chính sách 2027–2028; kênh KR × iOS.
- Viết dẫn từng câu 51 → 54 với 1 lượt AI chấm miễn phí; gói cao cấp thêm lượt chấm của giáo viên; luyện gõ kiểu IBT (Q2/2027); sửa event `part_No`.
- Cho chấm Viết AI làm bước chính và **lưu nháp/nộp bài dang dở**; kiểm tra luồng micro và paywall của Nói.
- Đề Full chia phần, lưu tiến độ, luyện chiến lược thời gian; đề dự đoán kèm **video chữa đề**.
- Paywall Đọc: cho làm free 1 bài đầy đủ kèm giải thích trước khi chặn.
- TW: dùng thử 1 lần chấm Viết; đưa "AI chấm 51–54 + thi thử + dự đoán điểm" lên store và ads.
- **Không ưu tiên 2027**: luyện thi Nói (chỉ sửa mic), IBT đầy đủ, UA đại trà VN cho TOPIK II.

### 3.6 Khoảng trống: user có nhắc nhưng chưa thấy trong roadmap hay đề xuất nào

1. **Giải thích cách tính điểm, đỗ/trượt và tiêu chí chấm Viết** cho user (CSAT VI/MY/JA). Báo cáo TW chỉ nói "dự đoán điểm" như một thông điệp marketing.
2. **Chất lượng audio TTS và khớp script** trong Nghe TOPIK II. Phỏng vấn đề xuất audio giống giọng đề thật. HSK có đề xuất P0 về audit audio, TOPIK chưa có.
3. **Giải thích ngữ pháp theo câu/cụm trong bài Đọc** và nghĩa từ theo ngữ cảnh đoạn văn (đang bị tách từ).
4. **Chế độ luyện linh hoạt**: tách đề Đọc và Nghe làm riêng, không giới hạn thời gian, khoảng nghỉ đọc đề, chỉnh tốc độ nghe.
5. **Viết tay/bút trên iPad** cho Viết và đánh dấu đề; giấy 원고지. Hạng mục tablet đang nằm ở parking lot.
6. **Độ tin cậy của chấm AI**: chưa có metric CSAT cho AI writing của TOPIK (n=5). Báo cáo growth-drivers đặt điều kiện CSAT AI ≥ 70% trước khi lấy AI làm thông điệp.
7. **Nội dung chuyên ngành cho TOPIK 5–6** (từ học thuật, giáo trình Sogang). Chỉ có module biên phiên dịch là gần nhất.

### 3.7 Lệch giữa các tài liệu (cần PO xác nhận)

- Bible ghi "Nói: chưa có", nhưng app đã có tab Speaking TOPIK II (event `speak_topikII_*`).
- Bible ghi AI Chatbot "Active", nhưng kế hoạch H2 ghi launch T12.
- Kế hoạch H2 có Dashboard/Gen đề/Chatbot cho T10–T12, nhưng kế hoạch Q4 chỉ maintain. Ngoài ra Q4 maintain lệch với vai trò STAR "scale aggressively" (kế hoạch Q4 đã tự ghi chú điểm này).
