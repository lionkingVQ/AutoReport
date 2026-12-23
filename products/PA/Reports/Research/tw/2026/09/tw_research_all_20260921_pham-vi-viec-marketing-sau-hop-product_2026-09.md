# Phạm vi việc Marketing sau họp Product — Panji, Đài Loan

**Sản phẩm:** Panji (PA)
**Ngày báo cáo:** 2026-09-21
**Yêu cầu bởi:** Leader MKT - Lương Thân
**Phân tích bởi:** Claude
**Period so sánh:** không áp dụng (bản phân rã đầu việc, không phải báo cáo chỉ số)
**Nguồn dữ liệu:** 6 báo cáo nghiên cứu PA trong `products/PA/Reports/Research/global/2026/` · tài liệu sản phẩm trong `products/PA/Raw Data/docs/` · bộ ASO Đài Loan `products/PA/Reports/ASO/tw/2026/09/` + nhật ký `products/PA/Finalized/aso/_logs/` · `config/projects.json` khối PA · đọc trực tiếp App Store Connect và Google Play ngày 21/09/2026
**Scope:** Chỉ sản phẩm PA. Mọi số là của PA hoặc của thị trường Đài Loan nói chung; không mượn số sản phẩm khác.

---

## 0. Chốt (đọc 30 giây)

- Biên bản giao Marketing 6 việc. **Bốn việc kho đã làm xong ở mức dùng được ngay** — chân dung người dùng, Job To Be Done, bản đồ khoảnh khắc mở app, 55 ý sản phẩm đã chấm. Làm lại là mất khoảng 6 ngày công không đổi lấy gì.
- **Thật sự mới chỉ có ba mảnh:** kệ hàng Đài Loan chưa được quét (không có một con số đối thủ nào), nhóm trình độ cao chưa được định cỡ, và Panji chưa có tiếng nói người dùng nào để confirm pain point.
- **Việc gấp nhất không nằm trong 6 việc đó:** cả ba gói bán trên hai cửa hàng vẫn mang tên **"Bamii Premium"** (đọc trực tiếp 21/09). Ngân sách đẩy cho thương hiệu Panji đang rò ở đúng màn thanh toán.
- **Một chốt trong họp cần trình lại Founder:** "persona B2+ tương đương N1, N2 và H4,5,6" đụng hai văn bản đã có, và một nửa định nghĩa không áp được cho nhóm chiếm 96% cầu đã đo ở Đài Loan.
- Tổng công đề xuất **~13 ngày**, chia 3 mốc: trước thứ Năm 24/09 · 28/09 · 05/10.

---

## 1. Đọc trước khi bắt tay — chặn việc làm lại

| Tài liệu đã có | Trả lời sẵn việc nào của biên bản | Còn dùng được không |
|---|---|---|
| `Reports/Research/global/2026/global_research_personas_20260821_bamii-panji-persona.md` | Confirm pain point — 4 nhóm hành vi, lời nguyên văn người thật, có ngày, có nguồn | Dùng được. Mạnh ở cấp phân khúc, chưa phủ nhóm B2+ vừa chốt |
| `Reports/Research/global/2026/global_research_personas_20260822_panji-moment-map-hvu.md` | Mindset tiếp cận + Job To Be Done — 10 khoảnh khắc kèm cột "ai đang chiếm chỗ", định nghĩa người dùng giá trị cao | Dùng được. **Không dựng lại**, chỉ thêm cột "với nhóm B2+ còn đúng không" |
| `Reports/Research/global/2026/global_research_all_20260824_product-ideas-casual-user.md` | Ghi nhận nhu cầu chưa được phục vụ — 55 ý trong 9 cụm, 13 ý ưu tiên cao, 7 mục nên bỏ | Dùng lại nội dung, **chấm lại** bằng khung mới. Không sinh ý mới |
| `Reports/Research/global/2026/global_research_all_20260821_bamii-product-briefing.md` | Đối thủ ngoài ChatGPT — đủ 4 tầng: app dịch, trợ lý AI, dịch dựng sẵn trong máy, và đối thủ phi-app (giấy, sổ tay, hỏi người bên cạnh) | Đủ về **loại** đối thủ, thiếu sạch về **số** |
| `Raw Data/docs/product/research/RESEARCH_User_Personas_JP_TW.md` | Định cỡ Đài Loan: du học sinh Việt 39.695 (+44%, nước gửi số 1, MOE Đài Loan 2024) · lao động Việt 262.957 · người Đài dự thi JLPT 68.470 (Japan Foundation 2023) | Dùng được, mỗi số có nguồn và năm |
| `Reports/ASO/tw/2026/09/tw_aso_all_20260904_production-brief-zh-hant_2026-09.md` | Market Đài Loan — trục nhắm đã chốt **bằng số**: nhóm truy vấn tiếng Nhật 5.125 lượt tải / 3.915,77 USD, nhóm tiếng Trung 191 / 150,71 USD (kỳ 07/2026) | Còn hiệu lực, đang sống trên kệ |
| `Reports/ASO/tw/2026/09/tw_aso_all_20260905_metadata-zh-hant_2026-09.md` | Bộ từ khoá + mô tả Đài Loan, đã đẩy lên kệ 09/09 | Đang bán. Không làm lại, chỉ soi lại dưới persona mới |
| `Raw Data/docs/prd/PRD_Level_System.md` | **Tài liệu quan trọng nhất và dễ bị bỏ sót nhất.** Persona theo trình độ đã có đặc tả đầy đủ, **Founder chốt toàn bộ phạm vi ngày 19/08/2026**; có bước tự khai trình độ ở onboarding, có tín hiệu đo trình độ | Đọc trước mọi thứ. Nó làm chốt 21/09 không còn là ý mới |
| `Raw Data/docs/prd/PRD_Grammar_Lens.md` | Pain point học thuật của người Đài học tiếng Nhật; ghi nhận hành vi thật: người dùng dán câu vào ChatGPT nhưng **ChatGPT bịa phần giải thích**, có người bản ngữ xác nhận | Còn nguyên. Đây là bằng chứng **đi ngược** câu "GPT dịch chính xác hơn" |
| `Reports/Research/tw/2026/09/tw_research_all_20260915_chan-dung-thi-truong_2026-Q4_2027.md` (kho dùng chung) | Cấu trúc thị trường Đài Loan: người Đài trả tiền cho chất lượng chứ không mặc cả giá; **Đài Loan có 0 điểm thi HSK trong 1.805 điểm thi toàn cầu** | Dùng cho cấu trúc thị trường. Các số hiệu suất trong file là của sản phẩm khác — **không trích như số của Panji** |
| `products/PA/knowledge-base/brand/brand-voice-panji.md` | Giọng thương hiệu + 14 câu cấm | Còn hiệu lực. Câu cấm số 10 chặn thẳng mọi copy kiểu "dịch chính xác hơn app X" |

---

## 2. Bảng đầu việc — theo thứ tự làm, không theo thứ tự biên bản

| # | Đầu việc | Bàn giao cái gì | Nghiệm thu bằng gì | Vai trò | Công | Phụ thuộc |
|---|---|---|---|---|---|---|
| 0 | **Trình Founder chốt lại khung người dùng** (xem §4.1) | Một dòng có ngày + người chốt, lưu vào kho tri thức PA | Có dòng đó; mọi đầu việc sau trích về nó | Leader MKT trình, Founder quyết | 0,5 ngày | — |
| 1 | **Sửa những thứ đang sai trên kệ**: đổi tên 3 gói bán khỏi chữ "Bamii" · thống nhất tên app hai cửa hàng · đổi điều khoản sử dụng khỏi tên miền sản phẩm khác | Kệ hàng sạch, cả hai cửa hàng, 5 ngôn ngữ | Mở trang bán: không còn chữ "Bamii"; tên app hai nền tảng giống nhau; điều khoản trỏ đúng | UA-ASO | 1 ngày | — |
| 2 | **Gửi Product khung 3 câu hỏi bản quyền** trước khi họ nộp danh sách idioms thứ Năm | Một trang: mỗi danh mục hỏi nguồn là gì, giấy phép có cho dùng thương mại không, có phải ghi công tác giả không | Product nộp thứ Năm với đủ 3 cột | Leader MKT | 0,5 ngày | — |
| 3 | **Mở đường số**: xin quyền đọc số hành vi trong app · khoá mốc đo trước–sau cho lượt đẩy 09/09 · kiểm bảng giá Play theo vùng | Yêu cầu cấp quyền đã gửi + mốc đo iOS đã chốt (04–08/09 làm kỳ trước) | Có số đọc được, hoặc có văn bản từ chối kèm lý do | Leader MKT + UA-ASO | 1 ngày | — |
| 4 | **Mở lại công cụ đo thị trường + dựng hồ sơ đối thủ dùng chung** cho ngành đa ngôn ngữ (hiện chưa tồn tại — kho chỉ có nhánh `art` và `ja`, đã kiểm 21/09) | Danh sách đối thủ có định danh hai cửa hàng, đặt ở tầng dùng chung | Lượt nghiên cứu sau đọc được danh sách thay vì bắt đầu từ số không | UA-ASO | 0,5 ngày | Một lượt đăng nhập công cụ (2 phút) |
| 5 | **Quét kệ hàng Đài Loan — một lượt duy nhất cho 3 việc của biên bản** (đối thủ + khoảng trống thị trường + "ai đang chiếm chỗ") | Bảng ≥12 đối thủ: thứ hạng trên 4 cụm từ khoá lõi (`翻譯`, `日文翻譯`, `單字庫`, `日語`), gói giá, điểm và số đánh giá tại Đài Loan, tính năng tra sâu, điểm yếu do người dùng tự nói | Mỗi dòng có nguồn + ngày; ô nào không lấy được thì ghi rõ chặn vì đâu — không để trống, không điền theo trí nhớ | UA-ASO chủ trì, Researcher phối hợp | 2 ngày | #4 |
| 6 | **Định cỡ nhóm trình độ cao ở Đài Loan** — làm phép chặn trên bằng số đã có (10 phút) **trước** khi mở nghiên cứu ngoài | Bảng số dự thi và đỗ JLPT N1–N2 tại Đài theo bậc + số TOCFL Band B–C, mỗi số có cơ quan phát hành + năm | ≥3 số sơ cấp có nguồn; số nào tra không ra thì ghi rõ đã tra ở đâu | Researcher | 1 ngày | — |
| 7 | **Thu tiếng nói nhóm trình độ cao ở Đài Loan** từ nguồn ngoài: diễn đàn bản địa, cộng đồng, đánh giá của app đối thủ | Bảng trích dẫn: nguyên văn + ngày + đường dẫn + tín hiệu trình độ, nộp kèm file dữ liệu | ≥15 trích dẫn của người có tín hiệu trình độ cao tự khai | Researcher | 2 ngày | #4 |
| 8 | **Đo mù chất lượng dịch, giai đoạn 1** — Panji so với ChatGPT, chiều Nhật→Việt, tập trung nhóm câu ngữ pháp và thuật ngữ | Bảng điểm **theo từng nhóm câu**, ≥2 người chấm độc lập, giấu tên nguồn dịch | Không gộp một điểm tổng; Panji thua thì nói thẳng thua ở nhóm nào | Researcher | 1,5 ngày | — |
| 9 | **Đã có — chỉ chấm lại**: soi 55 ý sản phẩm + 4 chân dung + 10 khoảnh khắc dưới khung đã chốt ở #0 | Bảng phán quyết GIỮ / SỬA / BỎ, kèm khối riêng liệt kê đúng những ý **đảo chiều** | Phủ đủ số ý, mỗi dòng có lý do trỏ về điều kiện của khung mới | Product Marketing | 1,5 ngày | #0 |
| 10 | **Đã có — chỉ đóng gói lại**: soi toàn bộ tài sản đang bán (5 ngôn ngữ iOS + 5 ngôn ngữ Play) dưới persona đã chốt | Danh sách từng chỗ lệch + việc phải sửa + mức công | Phủ đủ 10 ô ngôn ngữ, không chỉ tiếng Trung phồn thể | UA-ASO | 1 ngày | #0 |
| 11 | **Viết báo cáo tổng hợp + phản biện** — một báo cáo, đề xuất nằm trong báo cáo, không tách file riêng | Báo cáo trong `products/PA/Reports/`, có mục "phần đã có, không làm lại" ngay sau phần đầu | Qua cổng hình thức + qua phản biện The Evil | Researcher | 1,5 ngày | #5, #6, #7, #8, #9 |

**Tổng ~13 ngày công.** Cộng thô từng yêu cầu của biên bản ra 17,5–22,5 ngày, vì ba yêu cầu cùng cần một lượt quét kệ hàng, hai yêu cầu cùng cần một bộ đo chất lượng dịch, và bốn yêu cầu cùng hỏi lại một câu hỏi khung. Đã gộp.

---

## 3. Bốn câu hỏi biên bản chưa trả lời được, và cách Marketing trả lời

**3.1. Nhóm B2+ ở Đài Loan có bao nhiêu người, đủ nuôi một app không?**
Chưa được tính, dù số để tính đã nằm sẵn. Phép chặn trên từ hai con số của chính kho: Đài Loan có 68.470 người dự thi JLPT năm 2023 (Japan Foundation), bậc N2+N1 chiếm khoảng 12% ứng viên (`PRD_Level_System.md`) — ra khoảng **8.200 người/năm**. Đây là suy luận, không phải số đo: tỷ lệ 12% là con số chung, chưa chẻ riêng cho Đài Loan. Lấy số chuẩn từ chính cơ quan tổ chức thi (JEES / Japan Foundation cho JLPT, SC-TOP cho TOCFL). **Có trong 1 ngày.** Đặt ngưỡng trước khi tra: dưới 15.000 người/năm thì mệnh đề "xây tệp trình độ cao làm nền hút nhóm thấp hơn" phải bỏ hoặc đổi thị trường.

**3.2. Ở kệ hàng Đài Loan, nhóm này đang được ai phục vụ, trống chỗ nào?**
Phần này chưa được nhìn tới. Toàn bộ dữ liệu thị trường của Panji ở nhánh này đều là số của chính Panji. Lấy bằng cách để chính cửa hàng trả về danh sách ứng dụng đang đứng ở 4 cụm từ khoá lõi, thay vì liệt kê theo trí nhớ. **Có trong 2 ngày tính từ lúc mở được công cụ.** Giới hạn phải nói trước: công cụ đang có trả **thứ hạng tương đối**, không trả lượt tải tuyệt đối.

**3.3. "GPT dịch chính xác hơn" đúng ở loại nội dung nào, và đổi nguồn dịch tốn thêm bao nhiêu?**
Hiện không có phép đo nào, và có bằng chứng đi ngược: đội sản phẩm **cố ý** không dùng AI cho phần giải thích ngữ pháp vì AI hay bịa, có trường hợp người bản ngữ xác nhận (`PRD_Grammar_Lens.md`). Lấy bằng bộ đo mù ≥60 câu — **có trong 1,5 ngày**. Phần chi phí không đi tìm bên ngoài được: nguồn dịch là hạ tầng nội bộ của eUp, nên đây là câu hỏi gửi Founder — mỗi 1.000 chữ tính nội bộ bao nhiêu, và có tính hay không.

**3.4. Pain point thật của nhóm ở Đài Loan là sắc thái ngữ nghĩa, hay là hệ chữ và âm đọc?**
Biên bản giả định vế đầu. Lời người thật trong kho nói vế sau: người Việt ở Đài phàn nàn *"tra từ phồn thể mà cứ ra giản thể"* và đòi chú âm **để gõ bàn phím**; người Đài học tiếng Nhật nói *"chữ Hán nhận ra hết nhưng đều không biết đọc"*. Lấy bằng bảng đếm trích dẫn tách rõ hai loại nỗi đau, cộng kết quả đo mù ở 3.3. **Có trong 2 tuần.** Nếu nghiêng về hệ chữ và âm đọc thì cả persona lẫn hướng sản phẩm vừa chốt đang nhắm vào nỗi đau phụ.

---

## 4. Ba chỗ cần cãi lại biên bản

### 4.1. Phép quy đổi "B2+ tương đương N1, N2 và H4,5,6" không có nguồn, và một nửa không áp được ở Đài Loan

- Quét toàn bộ tài liệu sản phẩm, tri thức và cấu hình ngày 21/09: **không có bảng quy đổi CEFR nào trong kho**. Ba hệ này neo vào ba chuẩn khác nhau, không tự quy về một dải.
- **Đài Loan không có điểm thi HSK nào** trong 1.805 điểm thi toàn cầu. Hệ duy nhất ở đây là TOCFL. Chính brief ASO của Panji đã gỡ HSK khỏi trường từ khoá từ 05/09 vì lý do này.
- Nặng hơn: trục đã chốt ở gian hàng Đài Loan là **người Đài học tiếng Nhật** — 5.125 lượt tải so với 191 của nhóm tiếng Trung, kỳ 07/2026. Họ là người bản ngữ chữ Hán, theo định nghĩa không nằm ở bậc HSK hay TOCFL nào. Với đúng nhóm chiếm 96% cầu đã đo, một nửa định nghĩa persona không dùng được.

**Cách kiểm rẻ nhất:** tra bảng quy đổi chính thức từ cơ quan tổ chức thi, 30 phút. Nếu ba hệ không quy về một dải chung thì bỏ nhãn "B2+" và định nghĩa nhóm bằng **hành vi** — đọc gì, tra gì, ở đâu — đúng như 4 nhóm kho đã dựng.

**Và phải nói rõ ai có thẩm quyền chốt.** Hiện có ba văn bản cùng sống: đặc tả hệ trình độ ngày 19/08 mà **Founder đã chốt toàn bộ phạm vi**; khung "người học phổ thông, không đặt nặng học thuật" do Leader MKT chốt 24/08, lật thẳng trục kỳ thi; và chốt 21/09 neo lại vào bậc kỳ thi. Chốt 21/09 không phải kẻ đến sau — nó trùng với một quyết định cũ hơn và có thẩm quyền cao hơn. Người gỡ mâu thuẫn này là Founder.

### 4.2. "Du học sinh Việt ở Đài Loan cần bản dịch chính xác về sắc thái" — chính nhóm đó nói khác

Lời nguyên văn của đúng nhóm này trong `global_research_personas_20260821_bamii-panji-persona.md` nói về **hệ chữ và công cụ nhập**, không nói về sắc thái: *"Tra từ phồn thể mà cứ ra giản thể, đóng tiền mà trải nhiệm chán thực sự"* (10/03/2025); *"cho thêm phần chú âm vào khi tra cứu từ đi ak, để học cách viết tiếng trung bằng bàn phím lun"*.

Thêm hai điều biên bản chưa tính: nhóm này đang bị kho xếp vào diện **hoãn** cho tới khi vá xong phồn thể chiều Trung→Việt, chú âm và giọng đọc Đài — chưa có lệnh gỡ hoãn; và bộ từ khoá, mô tả, ảnh cửa hàng Đài Loan vừa lên kệ **ngày 09/09** nhắm trục ngược lại. Xoay trục bây giờ là xoay ngược một thứ vừa lên kệ 12 ngày trước.

**Cách kiểm rẻ nhất:** lọc lại bộ từ khoá ngành đã kéo ngày 05/09, tách nhóm tiếng Nhật và nhóm tiếng Trung, so tổng lượt tìm. 20 phút, không cần công cụ mới.

### 4.3. "Nghiên cứu dùng API chat GPT" — app đã dịch bằng AI rồi, và việc không dùng AI cho phần giải thích là quyết định có lý do

Panji **đang** dịch câu bằng mô hình ngôn ngữ lớn qua dịch vụ nội bộ của eUp. Song song, đội sản phẩm **cố ý** giữ phần giải thích ngữ pháp bằng luật tĩnh tự viết, lý do ghi thẳng là để không bịa như ChatGPT.

Nên câu hỏi đúng không phải "có nên dùng AI không", mà là hai câu: **đổi nguồn AI thì tốt hơn ở loại nội dung nào, và biên lợi nhuận đi đâu.** Câu thứ hai hiện chưa tính được vì chưa có đơn giá mỗi 1.000 chữ và chưa rõ một lượt tra gọi dịch vụ mấy lần. Cộng một khoản chi mới vào một tổng chưa biết là quyết định không đảo ngược được bằng một lần cập nhật app.

---

## 5. Việc biên bản không giao nhưng phải làm

| Việc | Tại sao bỏ qua thì hỏng |
|---|---|
| **Đổi tên 3 gói bán khỏi chữ "Bamii".** Đọc trực tiếp 21/09: iOS có nhóm gói "Bamii Premium" với "Bamii Premium Monthly", "Bamii Premium Annual", "Bamii Premium Lifetime" — cả ba trạng thái đã duyệt; Play cũng để tiêu đề "Bamii Premium Monthly/Annual" | Đây là dòng chữ người dùng nhìn thấy ở đúng khoảnh khắc trả tiền. Mọi ngân sách đẩy cho thương hiệu Panji rò hết ở màn thanh toán. Sửa được trong ngày bằng công cụ đã nối |
| **Thống nhất tên app giữa hai cửa hàng.** Ngôn ngữ mặc định: iOS "Panji - Japanese & Chinese" so với Play "Panji — Translate & Learn". Đài Loan: Play đang bán "Panji 日文翻譯與日文單字庫", iOS mới ghi "Panji 日文翻譯・日文單字庫" vào bản nháp 2.10.8 **chưa phát hành** — hai tên khác nhau tới cả ký tự nối | Biên bản bàn định vị, mà định vị bắt đầu từ cái tên. Hai tên khác nhau ở cùng một thị trường thì không đo được hiệu quả ASO chéo nền tảng, và so sánh trước–sau của lượt đẩy 09/09 mất nghĩa |
| **Đổi điều khoản sử dụng trên listing** — mô tả Đài Loan vừa đẩy 09/09 vẫn in `heywrite.euplabs.net/terms`, và hồ sơ iOS 5 ngôn ngữ vẫn để chính sách riêng tư trỏ cùng tên miền đó | Đó là tên miền của một sản phẩm khác. Người Đài Loan nhạy với chi tiết; và với gói tự động gia hạn thì đây là điểm dễ bị bắt lỗi khi duyệt, không chỉ là chuyện hình ảnh |
| **Kiểm bảng giá Play theo vùng.** Đọc trực tiếp 21/09: bảng giá cả gói tháng và gói năm trả về **giá trống cho Đài Loan, Việt Nam, Nhật, Hàn**, trong khi Mỹ và châu Âu có giá đủ | Nếu đúng là chưa đặt giá cho Đài Loan thì mọi ngân sách Android đổ vào thị trường này không thu được đồng nào. Mở Play Console xác nhận mất 5 phút — làm trước khi bàn tiếp chuyện gì khác |
| **Xem lại đóng gói giá.** Giá đang bán: Play 4,99 USD/tháng và 19,99 USD/năm; iOS Đài Loan NT$150/tháng và NT$690/năm — **gói năm chỉ bằng 4,0–4,6 tháng**, trên một nền dịch tính tiền theo lượt gọi và chưa biết đơn giá | Đây là bài toán của Marketing, không phải của Product, và hiện không ai nhận. Gói năm rẻ như vậy cộng một gói trọn đời trả một lần là rủi ro biên lợi nhuận âm nếu đổi sang nguồn AI đắt hơn |
| **Khoá mốc đo trước–sau cho lượt đẩy 09/09** — mốc đọc lại đã hẹn 07/10 | Lượt đẩy đổi 5 thứ cùng lúc (tên, hai đoạn mô tả, 6 ảnh). Tới 07/10 không có số của kỳ trước thì không đọc được gì, và mọi lượt ASO Đài Loan sau này phải đoán. Việc phải làm **tuần này** |
| **Chuẩn bị kênh phân phối Đài Loan song song với nghiên cứu** — PA hiện chưa khai tài khoản quảng cáo nào | Nếu nghiên cứu kết luận "đẩy Đài Loan" vào đầu tháng 10 mà lúc đó chưa có tài khoản và chưa duyệt ngân sách thì mất thêm 2–3 tuần. Mở tài khoản làm được song song, không cần chờ kết luận |

---

## 6. Cái Marketing đang không đo được

**Đọc được:** trang bán và nội dung cửa hàng cả hai nền tảng, 5 ngôn ngữ (đọc và sửa được) · giá gói đang bán theo vùng · lượt xem trang cửa hàng iOS (kỳ 04–19/09: 2.846 lượt, Đài Loan 108 tức 3,8%, Việt Nam 2.255 tức 79,2%) · thứ hạng từ khoá tại Đài Loan (Panji hiện chỉ xếp hạng đúng 2 từ khoá).

**Không đọc được:**

- **Số hành vi trong app** — bao nhiêu người mở, bao nhiêu người dịch, bao nhiêu người quay lại ôn, ở nước nào. Dữ liệu có thật và đã chạy từ 17/08, nằm trong hệ đo của đội sản phẩm; Marketing chưa được cấp quyền. Đây là ô đáng mở nhất và rẻ nhất.
- **Toàn bộ số Android** — lượt cài, đánh giá theo ngày, lưu lượng cửa hàng. Bản Android đứng tên một nhà phát hành chưa nối kho báo cáo. Quyền xuất bản đã thông, quyền đọc số thì chưa; đây là hai quyền khác nhau.
- **Doanh thu, tỷ lệ chuyển đổi, doanh thu trên mỗi người trả tiền** — bằng không. PA là mã duy nhất trong danh mục còn chưa nối nguồn doanh thu.
- **Tiếng nói của chính người dùng Panji** — 0 đánh giá có nội dung trên cả hai cửa hàng (kiểm 24/08). Đây không phải lỗi quyền: đường đọc thông, số thật là 0.
- **Số của đối thủ tại Đài Loan** — chưa có một dòng nào.

**Hệ quả phải nói thẳng với leadership:** chữ "confirm" trong "confirm pain point" chỉ đạt tới mức **xác nhận nỗi đau của thị trường**, không đạt mức **xác nhận người dùng Panji** — vì Panji chưa có người dùng nào lên tiếng. Câu này nằm ở đầu báo cáo, không giấu xuống cuối.

**Một điểm sáng bị bỏ sót:** sổ chỉ số của app đã có nhóm tín hiệu về trình độ, và bậc JLPT/HSK của từng thẻ người dùng lưu đã sẵn trong máy. Thứ thiếu là bước tự khai trình độ ở onboarding — thứ đã được đặc tả đầy đủ và Founder chốt từ 19/08. Nên việc đúng không phải viết một yêu cầu đo lường mới, mà hỏi Product đúng một câu: hệ trình độ đang ở đâu trong hàng đợi và vì sao chưa lên.

---

## 7. Mốc đề xuất

### Trước thứ Năm 24/09 — toàn việc không cần nghiên cứu thêm

| Đầu việc | Kết quả phải có sáng thứ Năm |
|---|---|
| #1 Sửa kệ hàng | Tên 3 gói bán đã rời khỏi chữ "Bamii" trên cả hai cửa hàng; tên app hai nền tảng đã thống nhất; điều khoản đã trỏ đúng |
| #2 Khung 3 câu hỏi bản quyền | Đã gửi Product trước khi họ nộp danh sách idioms |
| #0 Khung người dùng | Hai văn bản (đặc tả trình độ 19/08 và khung phổ thông 24/08) đặt cạnh nhau, đã trình Founder kèm đúng một câu hỏi |
| #6 phần chặn trên | Phép tính 10 phút về cỡ nhóm N2+ tại Đài Loan đã có trên bàn — nó quyết định có đáng đổ 13 ngày công vào thị trường này không |
| #3 phần mở đường | Yêu cầu cấp quyền đọc số hành vi đã gửi; bảng giá Play theo vùng đã kiểm xong |

### Mốc 1 tuần — 28/09

- #4 + #5 xong: bảng ≥12 đối thủ tại Đài Loan, mỗi dòng có nguồn và ngày; hồ sơ đối thủ đã dựng ở tầng dùng chung.
- #6 xong: bảng định cỡ nhóm trình độ cao, ≥3 số sơ cấp có cơ quan phát hành và năm.
- #8 xong: kết quả đo mù giai đoạn 1, báo điểm theo từng nhóm câu.
- #3 đóng: mốc đo iOS trước–sau đã khoá, kịp hạn đọc lại 07/10.
- **Điểm dừng để quyết:** nếu #6 ra dưới 15.000 người/năm ở bậc N2+ tại Đài Loan **và** #5 cho thấy 4 cụm từ khoá lõi đã có đối thủ mạnh chiếm chỗ, thì dừng, báo Founder, đặt lại câu hỏi thị trường thay vì chạy tiếp 2 tuần.

### Mốc 2 tuần — 05/10

- #7 xong: ≥15 trích dẫn của người có tín hiệu trình độ cao tại Đài Loan, có nguyên văn, ngày, đường dẫn.
- #9 xong: bảng chấm lại 55 ý sản phẩm + 4 chân dung + 10 khoảnh khắc dưới khung đã chốt, kèm khối riêng liệt kê những ý đảo chiều.
- #10 xong: danh sách từng chỗ lệch giữa persona đã chốt và tài sản đang bán, đủ 10 ô ngôn ngữ.
- #11 xong: một báo cáo duy nhất, đã qua phản biện, đề xuất nằm trong báo cáo.

---

## 8. Hai điều kiện dừng, viết sẵn để khỏi tranh cãi sau

1. Nếu bảng quy đổi chính thức cho thấy ba hệ trình độ không quy về một dải chung, **bỏ nhãn "B2+"** và định nghĩa nhóm bằng hành vi.
2. Nếu bộ đo mù cho thấy Panji và ChatGPT ngang nhau ở nhóm câu ngữ pháp và thuật ngữ, thì **định vị "tra sâu – hiểu đúng context" không bán được bằng độ chính xác** — và mọi copy theo hướng đó đều rơi vào câu cấm số 10 của giọng thương hiệu.

---

## 9. Note

- Bản này là phân rã đầu việc, không phải báo cáo chỉ số; không có kỳ so sánh.
- Ba loại số trong bản này: (a) đọc trực tiếp từ App Store Connect và Google Play ngày 21/09/2026 — tên gói, giá, tên app, bảng giá theo vùng; (b) trích từ báo cáo PA đã có, kèm đường dẫn và ngày gốc; (c) số thị trường từ nguồn sơ cấp bên ngoài, đã ghi nguồn và năm trong báo cáo gốc.
- Số 8.200 người/năm ở §3.1 là **phép chặn trên suy ra**, không phải số đo: nó nhân tỷ lệ chung 12% với số dự thi của Đài Loan. Đầu việc #6 thay nó bằng số công bố của cơ quan tổ chức thi.
- Các nhận định về hoạt động đã chạy (lượt đẩy 09/09, bộ từ khoá, ảnh cửa hàng) lấy từ nhật ký thao tác trong `products/PA/Finalized/aso/_logs/`, có dấu đọc lại xác nhận.
- Con số "0 đánh giá có nội dung" ghi theo lần kiểm 24/08/2026 trong `config/projects.json`; đầu việc #3 kiểm lại cùng lượt mở đường số.
- Đã quét `products/PA/Reports/` trước khi tạo: không có báo cáo nào trùng chủ đề, thị trường và kỳ.
