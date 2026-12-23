# Panji — Ý tưởng cải tiến sản phẩm cho người học kiểu casual

> **Sản phẩm:** Panji / Bamii (PA)
> **Ngày báo cáo:** 24/08/2026 · **Bản sản phẩm tham chiếu:** 2.10.4 (đang bán, cập nhật 21/08/2026)
> **Phạm vi:** Ý tưởng cải tiến sản phẩm và tính năng mới, soi qua một khung người dùng mới do Leader MKT chốt ngày 24/08/2026 — người học casual, không đặt nặng học thuật, đã có trình độ nhất định, gặp từ lạ rải rác trong lúc làm việc, cần tra nhanh và lưu lại để học gián tiếp. Không xét kế hoạch truyền thông, không xét giá bán cụ thể, không xét chồng lấn danh mục eUp ngoài phần ghi rủi ro.
> **Nguồn dữ liệu:** (1) Bản "Panji User" 22/08/2026 (Google Doc) — bản đồ mười khoảnh khắc, tám điều chốt, ba đề xuất của Leader MKT; (2) `products/PA/Reports/Research/global/2026/global_research_all_20260821_bamii-product-briefing.md`; (3) `products/PA/Reports/Research/global/2026/global_research_personas_20260821_bamii-panji-persona.md`; (4) sổ kiểm chất lượng 19/08 và trạng thái bản đang bán trên hai gian hàng, theo hai báo cáo trên.
> **Phân tích bởi:** Claude
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Bản:** 3 — bản 2 sửa theo một vòng soi độc lập chạy trên bản 1; bản 3 sửa bảy chỗ mà chính bản 2 còn sai, phát hiện khi soi lại ngày 24/08. Toàn bộ thay đổi liệt ở mục 12 (bản 2) và mục 12.1 (bản 3).
> **Cách dựng:** 7 lăng kính sinh ý tưởng độc lập (89 ý **thô**) → **gộp trùng cơ chế** còn 55 ý trong 9 cụm (34 ý bị gộp vào ý khác, không phải bị loại) → 4 vòng soi độc lập với bốn góc khác nhau (độ khớp khung · khả thi và chi phí · khác biệt với trình dịch · tầng bằng chứng và hậu quả vòng hai) → 1 vòng soi thiếu sót bù thêm 10 ý và chỉ ra 16 góc bỏ trống → tổng hợp → 1 vòng soi độc lập trên bản 1 (3 phase, 7 đơn vị song song) → bản 2. Mỗi ý nhận 4 verdict độc lập; ý bị từ ba verdict "bỏ" trở lên bị **loại** và được ghi ở mục 7.
> **Quét trùng report:** `products/PA/Reports/` hiện có đúng hai file (bản nhận diện sản phẩm 21/08 và bản chân dung người dùng 21/08), không có report nào cùng chủ đề ý tưởng sản phẩm.

---

## 0. Chốt

- **Khung mới không chỉ thêm ý tưởng, nó lật một phần sản phẩm hiện tại.** "Học gián tiếp" nghĩa là ôn không được là hoạt động phải mở app ra làm — mà toàn bộ trục giữ người hiện nay (streak, mục tiêu mỗi ngày, danh hiệu khoa bảng, số thẻ tới hạn, hệ Level làm trục trang chủ) đều giả định người dùng chủ động mở app ra học.
- **Ba đề xuất Leader MKT đã nêu đều đứng, và cả ba nằm trong nhóm P1** — nhưng chỉ đứng nếu ship kèm cơ chế đỡ: đổi nhãn nút Save mà thẻ chưa quay lại thật là tự tạo một lần thất hứa ở đúng lần đầu tiên.
- **Việc rẻ nhất và có tác dụng nhất là I24:** dải "Ôn ngay" hiện chỉ chuyển tab, đổi thành chính cái thẻ nằm tại màn dịch với hai nút trả lời. Bản Panji User đã gọi đây là khoảng cách rẻ nhất giữa "đã lưu" và "đã cảm được giá trị"; công sức S.
- **Việc chặn nhiều ý nhất là chi phí và hạn mức:** nhịp một-từ-nhiều-lần chạy trên đường tính tiền theo token, còn bậc miễn phí đếm theo lượt gửi và một câu bảy chữ bị trừ ba lượt. I44 (tra từ lẻ đi đường từ điển trong nhà, miễn phí vĩnh viễn) và I55 (bộ đếm bốn tham số) là hai cửa phải mở trước.
- **Cần quyết:** (a) chấp nhận **13 mã P1 đảo ngược được** — thay đổi trong app, tắt lại bằng một lần ship, không đụng bảng giá; (b) chấp nhận nhóm "nên bỏ" ở mục 6, trong đó có việc tắt mục tiêu mỗi ngày và danh hiệu khoa bảng; (c) **KHÔNG chốt bây giờ** hai cam kết ra ngoài, không đảo ngược được — I23 (luật "không bao giờ đặt sau paywall") và phần công bố "miễn phí vĩnh viễn" của I44 — cả hai chuyển sang sau bước 9 và viết thành đề xuất gửi chủ sở hữu tài khoản nhà phát hành, cùng trần gói vĩnh viễn (I52).
- **Rủi ro lớn nhất — hai cái, không phải một:** (1) app có 0 đánh giá và 10+ lượt tải, nên phép thử dạng "so hai nhánh" không chạy được; đổi sang chuỗi trước-sau chỉ giải được việc tách nhánh, **không giải được cỡ mẫu** — phân vị 90, phân bố chữ/người/ngày và tỷ lệ mua theo từng cửa paywall đều chưa đọc được ở cỡ này. (2) Nếu khung đúng và triển khai thành công thì **người dùng lý tưởng không có lý do trả tiền**: vòng lõi của họ (tra một từ, giữ lại, ôn qua thông báo) nằm trọn trong bậc miễn phí, còn phần bán còn lại là đúng những thứ báo cáo này lập luận rằng họ không cần. Đường thu tiền cho nhóm casual chưa được viết — xem mục 1.5.
- **Một tiền đề của cả hai bản trước đã bị lật, ngày 24/08:** iOS của app **nằm trong nhà Apple thứ hai của eUp** (cùng nhà HeyWrite — chính codebase Panji dựng lại từ đó), không phải "nhà phát hành ngoài eUp" như báo cáo nhận diện 21/08 ghi và bản 1–2 chép lại. Thông tin app + listing + đánh giá iOS đọc được (đã đọc: 0 đánh giá có nội dung); lượt tải/analytics iOS bị chặn ở mức **quyền của chìa khoá**, không phải quyền sở hữu; số Android thì đúng là chưa có đường vào. Nghĩa là hai trong ba "việc ngoài tầm Marketing" ở mục 13 co lại thành việc xin trong nhà — nhưng **cỡ mẫu vẫn không đổi**, nên không kết luận nào trong báo cáo này được nâng tầng bằng chứng nhờ việc đó.
- **Bản này là bản 3.** Bản 2 sửa theo một vòng soi độc lập trên bản 1 (mục 12); bản 3 sửa bảy chỗ chính bản 2 còn sai, gồm ba chỗ bản 2 khai "đã sửa" mà chỗ cần sửa vẫn nguyên văn bản 1 (mục 12.1).

---

## 1. Khung mới nói gì — sáu điều kiện, và điều nó lật lại

Nguyên văn Leader MKT: *"user là người học kiểu casual, không đặt nặng vấn đề học thuật, học để thực tế nhiều hơn… đã có trình độ nhất định nhưng vẫn có nhiều từ không biết trong quá trình làm việc hàng ngày, thì có 1 app có thể tra nhanh và lưu lại để học gián tiếp."*

| # | Điều kiện | Điều nó lật lại trong bản 2.10.4 |
|:--:|---|---|
| 1 | **Casual** — không tự nhận mình là học viên | Streak · mục tiêu mỗi ngày · huy hiệu · danh hiệu khoa bảng · hệ Level làm trục trang chủ · bốn nút tự chấm điểm |
| 2 | **Thực tế hơn học thuật** — từ đến từ công việc, không từ giáo trình | Hệ bậc JLPT N5–N1 / HSK 1–6 làm trục chính; nhãn cấp không phủ từ hiện trường và từ hành chính |
| 3 | **Đã có trình độ nhất định** | Phiên âm phủ cả bài là giá trị cho người sơ-trung; nhóm này cần đúng vài từ họ hụt, ở đúng ngữ cảnh |
| 4 | **Tra nhanh là hook** — số bước tới lúc hiểu là chỉ tiêu số một | Đăng nhập và onboarding đứng trước lượt dịch đầu; một câu bảy chữ bị trừ ba lượt trong hạn mức 20 lượt/ngày; chụp ảnh dịch khoá hoàn toàn |
| 5 | **Lưu lại để học GIÁN TIẾP** — ôn không được là hoạt động phải mở ra làm | Toàn bộ việc ôn hiện nằm trong tab Ôn tập; dải "Ôn ngay" chỉ chuyển tab; widget và Share Extension chưa nối |
| 6 | **Bối cảnh làm việc hàng ngày** — một hai từ, nhiều lần trong ngày | Trần 50 thẻ / 1 bộ thẻ chạm vào khoảng tháng đầu; hạn mức đếm theo lượt gửi phạt đúng nhịp này |

**Một dữ kiện khung mới mở ra mà chưa ai đọc lại:** báo cáo persona 21/08 xếp nhóm người Việt ở Đài Loan vào diện **loại tạm**, với bốn hạng mục phải vá trước (khoá phồn thể, chú âm, hệ bậc TOCFL, giọng đọc zh-TW). Khung casual bỏ trục kỳ thi nên hạng mục "hệ bậc TOCFL" và luồng luyện thi hết hiệu lực — **ba hạng mục còn lại vẫn còn nguyên**. Xem X07 ở mục 5, và lưu ý bản 1 của báo cáo này đã nói quá: nó viết như thể cả lý do hoãn đã hết hiệu lực.

---

## 1.5 Điều kiện của chính khung này — phần phải đọc trước khi duyệt bất cứ mã nào

Ba điều dưới đây không phải caveat cuối trang. Chúng quyết định báo cáo này được đọc như bằng chứng hay như một giả thuyết cần kiểm.

**(a) Khung là TIỀN ĐỀ, không phải quan sát.** Sáu điều kiện ở mục 1 được rút từ **đúng một phát ngôn** ngày 24/08 của chính người sẽ duyệt báo cáo, dựa trên trải nghiệm cá nhân học tiếng Anh — không từ số liệu của Panji, không từ phỏng vấn người dùng Panji. Sau đó chúng được dùng làm **trục chấm điểm** cả 55 ý ở mục 2 và làm **lý do loại** ý ở mục 7. Nghĩa là tiêu chí đỗ và thí sinh cùng một tác giả: bảy lăng kính và bốn vòng soi đều chạy **trong** khung, nên không vòng nào có việc kiểm khung. Hệ quả cụ thể: việc "ba đề xuất Leader MKT đều đứng và cả ba vào P1" **không phải một phép kiểm chéo** — đừng đọc nó như hội tụ độc lập. Và câu "việc rẻ nhất và có tác dụng nhất là I24" lấy thẩm quyền từ chính bản Panji User, tức từ tài liệu đầu vào.

**(b) Khung này đụng thẳng hai kết luận đã có trên đĩa, và bản 1 im lặng về cả hai.** Báo cáo persona 21/08 — nguồn số 3 của chính báo cáo này — ghi hai điều:

| Nguồn ghi gì | Đụng ở đâu |
|---|---|
| Mục "Hai chân dung nên bỏ khỏi danh sách persona" có: *"Người dịch nhanh ngoài đời rồi dần chuyển thành người học"* — lý do nguyên văn: dùng để hợp thức hoá việc bán quota dịch cho nhóm không có ý định học; giả định "dần chuyển thành người học" **chưa từng được kiểm**; bằng chứng đi ngược (32,9% không học nữa vì "đã biết tiếng Nhật nên không cần") | Khung 24/08 = "tra nhanh" + "lưu lại để **học gián tiếp**". Mệnh đề "việc tra dần biến thành việc học" là **cùng một giả định** ở tên khác. Khác biệt duy nhất: khung mới có thêm một phát biểu ý định ("muốn lưu lại để học") — nhưng đó chính là phần chưa được kiểm |
| Bảng anti-persona, dòng số 1: *"Người đã chạm ngưỡng đủ dùng"* — 32,9% không học vì đã đủ, 36,0% tự khai nói đủ cho đời sống; nguồn yêu cầu **không tính nhóm này vào mẫu số retention** của job học | Điều kiện 3 của khung mới là "**đã có trình độ nhất định**". Không đồng nhất với "đủ dùng, thôi học" — người trong khung vẫn muốn giữ từ — nhưng hai nhóm chồng nhau đủ nhiều để mọi chỉ số học của họ bị pha loãng nếu không tách được |

**Điều phải đúng để khung này đứng:** tỷ lệ tra lặp cùng một từ phải đủ cao (điều kiện bác bỏ số 3 ở mục 11), **và** người dùng phải thật sự trả lời khi từ quay lại chứ không chỉ gạt thông báo. Cả hai đo được bằng hai tín hiệu số 1 và số 11 ở mục 9. Chừng nào chưa có hai số đó, khung này ở mức giả thuyết ưu tiên đi kiểm — không phải căn cứ để dựng lại sản phẩm.

**(c) Không có đường thu tiền cho nhóm casual.** Vòng lõi của họ nằm trọn trong bậc miễn phí, và mục 6 cộng bước 8–9 còn tháo hoặc nới bốn chỗ chặn đang có. Báo cáo nhận diện 21/08 §8.2 ghi app không có mục tiêu doanh thu, ARPU, LTV hay tỷ lệ free→trả phí; con số kinh doanh duy nhất trong cả bộ tài liệu là "paywall→mua ≥3%" cho riêng Read Pro. **Trước lúc tháo bất cứ chỗ chặn nào, phải viết được một trang đường thu tiền cho chính nhóm casual.** Viết không ra thì đó là bằng chứng khung cần xét lại, không phải lý do nới thêm bậc miễn phí.

---

## 2. Bảng hành động hợp nhất — xếp theo thứ tự làm

Cột **Công sức**: S = trong một lần ship nhỏ · M = một khối việc · L = nhiều khối hoặc phụ thuộc hạ tầng chưa có.
Cột **Bằng chứng**: T1 = dữ kiện sản phẩm kiểm được · T2 = câu nguyên văn của người thật cùng phân khúc · T3 = suy luận từ cơ chế sản phẩm · T4 = loại suy từ sản phẩm ngành khác.

### Tầng 0 — Cửa phải mở trước (không phải ý tưởng, là điều kiện)

| # | Việc | Vì sao đứng trước | Chặn ý nào |
|---|---|---|---|
| 0.1 | Sửa lỗi "Điền từ" chấm sai đáp án đúng (河内 → "hà nội" bị đánh sai) | Câu hỏi đầu tiên người dùng gặp không được là một lần bị chấm sai | I24, I29 |
| 0.2 | Sửa hai lỗi từ điển: 勉強する mất dạng động từ; chữ Trung hai cách đọc trả một nghĩa | I44 biến từ điển thành mặt tiền; nghĩa hụt ở mặt tiền là hỏng ở chỗ dễ thấy nhất | I44, I02, I11 |
| 0.3 | Sửa lỗi ôn xong phiên đầu không nhận huy hiệu | Phần thưởng lần-đầu-tiên đang hỏng đúng lúc cần nó | I24, I35 |
| 0.4 | Gộp mọi lần tự dịch trong cùng một ô thành MỘT lượt | Một câu bảy chữ đang bị trừ ba lượt; chỉ số "số lần dịch" đang phồng | I06, I43 |
| 0.5 | Ghi **mã mục từ điển** trên mỗi lượt tra (số, không phải chữ) | Trường số 1 trong bốn thứ tối thiểu của báo cáo persona §7; hiện chưa ghi | I02, I11, I12, I30 |
| 0.6 | Sửa lỗi "dịch toàn ảnh" treo không có trạng thái lỗi | Mở dịch ảnh trước lúc sửa thì mỗi lượt thử thành một lần màn đứng yên | I46, X08 |

Mục 0.1–0.4 và 0.6 đã nằm trong phạm vi đội sản phẩm. Mục 0.5 chưa có ai nhận.

### P1 — Vòng lõi: làm nút "giữ lại" được bấm, rồi làm nó quay về

| Mã | Ý tưởng | Điều kiện khớp | Công sức | Bằng chứng | Đo bằng gì |
|---|---|:--:|:--:|:--:|---|
| I24 | Thẻ ôn thật nằm ngay dưới ô dịch | 1, 4, 5 | S | T1 | Tỷ lệ phiên có ≥1 câu trả lời trên dải |
| I13 | Nút giữ lại nói ra lời hứa của nó | 1, 4 | S | T2 | Tỷ lệ dịch thành công → giữ lại |
| I40 | Sổ tay của tôi đứng ở mặt tiền | 1, 2, 5 | S | T2 | Tỷ lệ chạm hàng chip; tỷ lệ phiên đầu có giữ ≥1 từ |
| I44a | Tra từ lẻ đi đường từ điển trong nhà + bộ nhớ đệm (chỉ phần kỹ thuật) | 3, 4, 6 | M | T1 nền + T3 | Tỷ lệ lượt tra đi đường từ điển; số token/người/ngày |
| I55 | Đồng hồ hạn mức nói bằng lần tra | 1, 4, 6 | M | T1 | Phân bố chữ/người/ngày, đọc ở bốn tuần |
| I29 | Hai nút thay bốn nút chấm điểm | 1, 5, 6 | S | T1 lỗi + T3 cơ chế | Tỷ lệ trả đúng ở lần ôn kế tiếp |
| I28 | Một-từ-một-lượt làm đơn vị chung mọi bề mặt | 1, 5, 6 | S | T3 | Số lượt trả lời/người/ngày |
| I16 | Trả lời ngay trên thông báo, không mở app | 1, 5, 6 | M | T4 | Số lượt trả lời ngoài app CÓ vào lịch FSRS (số đếm tuyệt đối) |
| I31 | Bỏ đếm thẻ tới hạn khỏi mọi mặt của app | 1, 5, 6 | M | T2 | Số phiên ôn/người/tuần; **độ phủ ôn** (tín hiệu 11) |
| I35 | Chế độ nhẹ: tắt trục học thuật | 1, 2, 3 | S | T2 | Tỷ lệ quay lại D7/D14, chuỗi trước-sau |
| I09 | Mở lên là thấy chỗ dở (chỉ khay "vừa gặp") | 4, 5, 6 | S | T4 | Tỷ lệ phiên xoá màn để gõ mới |
| I07 | Mở app đã thấy thứ vừa copy, hỏi sau | 1, 4, 6 | S | T1 | Tỷ lệ phiên đầu có lượt dịch thành công |
| X05 | Ba số đếm tuyệt đối cho khung casual | 3, 4, 5 | S | T1 | Chính nó là thước đo |

**Hai mã ĐÃ RÚT khỏi P1 ở bản 2** — chúng là cam kết ra ngoài, không đảo ngược được, và chốt trước lúc tồn tại một con số chi phí nào:

| Mã | Nội dung | Chuyển sang | Diễn đạt lại thế nào |
|---|---|---|---|
| I44b | Công bố đường từ điển là **"không giới hạn, vĩnh viễn, không trừ hạn mức"** | Sau bước 9 | "Đường tra từ lẻ không trừ hạn mức **trong giai đoạn thử nghiệm đến [ngày chốt]**" — không dùng chữ vĩnh viễn trước lúc có bảng giá token và số token/lượt |
| I23 | Luật đóng gói: kênh ôn tự tới **"không bao giờ"** đặt sau paywall | Sau bước 9, gửi chủ sở hữu tài khoản nhà phát hành | "Kênh nhắc mang chính cái từ **chưa đặt sau paywall ở bản này**" — lý do cơ chế vẫn đứng, nhưng nó là lập luận, không phải giấy phép chốt vĩnh viễn |

### P2 — Mở cửa vào và dựng bề mặt ngoài app

| Mã | Ý tưởng | Điều kiện khớp | Công sức | Bằng chứng | Phụ thuộc |
|---|---|:--:|:--:|:--:|---|
| I06 | Tra và giữ ngay trên app đang đọc (khay chia sẻ) | 4, 5, 6 | M đã cắt phạm vi | T2 ×3 | 0.4, I44 |
| X08 | Ảnh vừa chụp màn hình được đọc luôn | 4, 5, 6 | M | T3 | 0.6, I44 |
| I17 | Ô một từ trên màn hình chính (iOS trước) | 1, 5, 6 | M | T3 | I29, I28 |
| I21 | Ôn bằng tai, điều khiển ngoài app | 1, 5 | M | T3 | I28, I29 |
| I46 | Mở dịch ảnh chụp màn hình ở bậc miễn phí | 4, 6 | S | T1 | 0.6, I43 |
| I43 | Đổi đơn vị hạn mức sang số TỪ MỚI mỗi ngày | 1, 4, 6 | M | T1 | I55 |
| I45 | 50 thẻ = số thẻ đang trong vòng ôn, không phải trần kho | 1, 4, 5, 6 | M | T1 | — |
| I10 | Khay giữ mặc định, chạm là để bỏ *(thêm bảng ở bản 3)* | 1, 4, 5, 6 | M | T3 | **I45 phải chốt trước** · I40 |
| I48 | Trang bán kể bằng tài sản của người dùng | 1, 2, 5 | S | T2 nền | I40 |
| X03 | Đường tra đi ngược dạng đã biến đổi | 2, 3, 4 | M | T1 | 0.2 |
| I03 | "Nghĩa này không đúng với chỗ tôi gặp" → tự ghi nghĩa | 2, 4 | S | T1 | 0.2 |
| I02 | Dấu "bạn từng gặp nghĩa này" (không đổi thứ tự nghĩa) | 2, 4 | S | T3 | 0.5 |
| I12 | Dòng "bạn từng tra từ này" + đổi nhãn nút giữ lại | 1, 4, 5 | S | T3 | 0.5 |
| I11 | Lần tra thứ ba thì làm nổi nút giữ lại (không tự lưu) | 4, 6 | S | T3 | 0.2, 0.5 |
| X04 | Kho từ sống sót lúc đổi máy, không bắt đăng nhập trước | 1, 5, 6 | M | T1 | chiều kéo về của đồng bộ |
| I52 | Gói vĩnh viễn có trần chữ mỗi ngày (nguyên tắc trước, số sau) | 1, 6 | S | T1 | I55 |
| I15 | Một đường xuất bảng tính một chạm | 1, 2 | S | T2 | — |

### P3 — Cược dài, hoặc cần số trước

| Mã | Ý tưởng | Điều kiện khớp | Công sức | Bằng chứng | Vì sao chưa làm ngay |
|---|---|:--:|:--:|:--:|---|
| I30 | Lần gặp thật thay cho lịch theo ngày | 1, 2, 5 | L | T3 | Xương sống đo lường của cả khung, nhưng cần 0.5 chạy đủ và đã mất một chân tín hiệu |
| I34 | Tách "nhận ra" khỏi "phải nhớ" | 1, 2, 3 | S đã cắt phạm vi | T3 | Phải xếp làn bằng hành vi của chính người dùng, không bằng độ phổ biến chung |
| I37+I38 | Nhóm chủ đề tự mọc từ chính lượt tra | 1, 2, 6 | M | T3 | Cần khối lượng thẻ mà trần 50 thẻ chưa cho phép |
| X02 | Cầu Hán-Việt: đổi chiều thẻ cho từ Hán tự | 2, 3, 5 | M | T3 | Cần đo tỷ lệ từ có đủ âm Hán-Việt trong 30 thẻ đầu |
| X09 | Một dòng nói câu này đang ở mức lịch sự nào | 2, 3, 4 | M | T2 | Gán sai mức lịch sự cho tin nhắn quản lý là loại lỗi người dùng hành động theo |
| X01 | Tra bằng mảnh âm nghe được | 3, 4, 6 | M | T3 | M9 là khoảnh khắc duy nhất còn trống hoàn toàn, nhưng chưa có câu nguyên văn nào đòi |
| X07 | Chốt phồn thể theo nơi đang sống, không theo kỳ thi | 1, 2, 6 | M | T2 | Mở lane Đài Loan — quyết định phạm vi thị trường, không phải quyết định tính năng |
| I47 | Cửa trả tiền mở sau lần nhớ đúng — như MỘT cửa cộng thêm | 1, 4, 5 | M | T3 | Phần lớn người dùng không tới mốc đó; không thay các cửa còn lại |
| I04 | Đệm mục từ đã tra để dùng lúc mất mạng | 4, 6 | M | T3 | Là bắt kịp, không phải điểm bán; chồng lấn điểm mạnh của Mazii |
| X10 | Từ gặp trên máy tính, ôn trên điện thoại | 4, 5, 6 | L | T3 | Cần chiều kéo về của đồng bộ; thêm một bề mặt phải bảo trì |
| I53 | Lớp từ điển theo miền nghề (không phải bộ thẻ bán ra) | 2 | L | T2 | Hạng mục nội dung, chưa có ai nhận việc soạn |

---

## 3. P1 chi tiết — cơ chế, điều kiện chặn, cách nghiệm thu

### I24 — Thẻ ôn thật nằm ngay dưới ô dịch · S · bốn vòng soi đều giữ

Bản 2.10.4 có dải "N thẻ tới hạn" dưới màn dịch và dải "Ôn ngay để nhớ lâu hơn" sau lượt lưu, nhưng cả hai chỉ chuyển sang tab Ôn tập. Đổi thành: **dải CHÍNH LÀ cái thẻ**, nằm nguyên tại màn dịch, mặt sau ẩn, hai nút trả lời ngay trên dải. Trả lời xong dải đổi sang từ kế tiếp, tối đa ba từ mỗi lần mở app rồi tự thu thành một dòng mảnh. Dải luôn nằm **dưới** bản dịch, im lặng lúc không có thẻ tới hạn, thu lại vĩnh viễn được bằng một chạm; bỏ qua hai lần liền thì tự thôi hiện bảy ngày. Người dùng không thấy con số quá hạn nào.

- **Vì sao đứng đầu:** FSRS có bước học một phút rồi mười phút, nên thẻ vừa lưu quay lại được trong cùng phiên. Đây là đường nhanh tới khoảnh khắc "à, ra thế" mà bản Panji User gọi là khoảng cách rẻ nhất giữa "đã lưu" và "đã cảm được giá trị" — và đường nhanh đó hiện chưa được sản phẩm dẫn dắt.
- **Điều kiện chặn:** dùng thẻ lật và chọn đáp án; tắt hình thức "Điền từ" cho tới lúc hết lỗi chấm sai đáp án đúng (0.1).
- **Đo bằng:** tỷ lệ phiên có ≥1 câu trả lời trên dải, so với tỷ lệ phiên có mở tab Ôn tập ở chuỗi bốn tuần trước đó.
- **Bác bỏ nếu:** tỷ lệ trả lời trên dải thấp bằng tỷ lệ chạm một dải quảng bá thường.

### I13 — Nút giữ lại nói ra lời hứa của nó · S · ship CÙNG lần với I24

Giữ nguyên cơ chế lưu thẻ một chạm, đổi hai chỗ chữ: nhãn nút chuyển từ động từ hệ thống ("Lưu") sang lời hứa ("giữ lại, mười phút nữa hỏi lại bạn"), và dòng xác nhận sau lượt bấm chuyển từ "đã lưu vào bộ thẻ" sang đúng câu người dùng sắp trải nghiệm. Hai chuỗi chữ, nhân 17 ngôn ngữ giao diện.

- **Đây là đề xuất thứ ba của Leader MKT** ("làm rõ button Save"). Bảng khoảng cách ngôn ngữ ở báo cáo persona §6 cho thấy chữ hiện tại nói bằng giọng tài liệu ("FSRS spaced repetition") trong khi người thật nói "học trước quên sau".
- **Điều kiện chặn cứng, hai lớp:** (1) không đổi nhãn trước lúc I24 chạy — lời hứa "mười phút nữa hỏi lại bạn" mà cơ chế hỏi lại chưa có là tự tạo một lần thất hứa ở đúng lần đầu tiên; (2) **con số "mười phút" phải được đọc từ cấu hình FSRS thật của bản đang bán trước lúc in ra nhãn.** Bản 1 lấy bước học một phút rồi mười phút từ bản Panji User, mà bản đó là suy luận từ cơ chế sản phẩm chứ không phải bản ghi cấu hình. Cấu hình khác con số đó thì nhãn phải đổi theo, hoặc viết không có số ("nó sẽ hỏi lại bạn trong hôm nay") — đội sản phẩm đọc được cấu hình này trong một lần kiểm.

### I40 — Sổ tay của tôi đứng ở mặt tiền · S · bốn vòng soi đều giữ

**Thay hoặc gộp** dải "N thẻ tới hạn" bằng một hàng chip cuộn ngang: sáu từ gần nhất đã giữ, mỗi chip ghi từ và tên nhóm nó rơi vào; trên đó một dòng mảnh "12 từ bạn đang giữ · 1 từ đang quay lại hôm nay". Chạm một chip mở lại đúng câu gốc họ đã gặp từ đó, kèm ngày. Người chưa giữ từ nào thì dòng đó viết "chưa giữ từ nào — chạm một từ trong bản dịch để giữ". Giữ nguyên ô dịch to ở giữa với con trỏ sẵn; không thêm tab, không biểu đồ, không đưa chuỗi ngày hay tiến độ cấp lên màn đầu.

- **Đây là đề xuất thứ nhất của Leader MKT** (màn home trông giống Google Dịch). Trả lời rẻ nhất không phải vẽ lại màn, mà là **đổi thứ trưng ra**: kho từ của chính người dùng là thứ một trình dịch không có để trưng.
- **Ràng buộc cứng:** THAY hoặc GỘP một dải cũ, không cộng thêm một hàng. Sổ kiểm 19/08 đã ghi lỗi người dùng không phân biệt được khối "Dịch" và tính năng "Đọc & Học"; thêm hàng vào màn đó làm nặng thêm đúng chỗ đang lỗi.
- **Ghép vào việc đang có:** kế hoạch tuần của đội sản phẩm đến 06/09 đã có việc viết lại kiến trúc trang chủ. Đưa I40 vào cùng lần đó, không sinh lần sửa thứ hai.

### I44 — Tra từ lẻ đi đường từ điển, miễn phí vĩnh viễn · M · bốn vòng soi đều giữ

App phân loại đầu vào **ngay trên máy** trước mọi lượt gọi: một từ hoặc cụm ngắn không có cấu trúc câu đi thẳng vào từ điển Mazii/Hanzii (hạ tầng trong nhà) cộng bộ nhớ đệm dùng chung; câu ngắn đi máy dịch bậc thường; văn bản dài mới đi máy dịch bậc cao. Đường từ điển được khai thẳng trong app là **không giới hạn, vĩnh viễn, không trừ hạn mức**. Bộ nhớ đệm chỉ giữ đầu vào ngắn dạng mục từ, không giữ câu riêng của người dùng.

- **Vì sao đây là cửa phải mở trước:** điều kiện 6 là nhịp một-từ-nhiều-lần. Nhịp đó chạy trên đường tính tiền theo token thì mọi ý tưởng làm việc tra dễ hơn (I06, X08, I43) đều đẩy chi phí lên cùng lúc. Đây là ý duy nhất trong cả danh sách hạ chi phí thay vì đẩy nó lên.
- **Đồng thời là lợi thế cấu trúc:** từ điển là hạ tầng trong nhà của eUp, không tính theo token. Google Dịch cũng miễn phí nhưng không giữ lại gì; trợ lý AI đa năng không giữ lịch sử tra theo từng từ.
- **Điều kiện chặn:** 0.2 phải xong trước — đường này biến từ điển thành mặt tiền.
- **Phân loại sai thì không trừ hạn mức:** một từ ghép bị coi là câu phải rơi về phía có lợi cho người dùng.
- **Bác bỏ nếu:** tỷ lệ đầu vào một từ dưới một phần ba tổng lượt tra.

### I55 — Đồng hồ hạn mức nói bằng lần tra · M · bốn vòng soi đều giữ

Mỗi lần gửi đầu vào, app ghi bốn thứ ở dạng số hoặc mã, không ghi chữ của người dùng: **nhóm độ dài đầu vào · mã đường xử lý** (từ điển / máy dịch thường / máy dịch dài) **· cờ trúng bộ nhớ đệm · mã ngôn ngữ đích**. Chính bộ đếm đó dựng thanh hạn mức người dùng nhìn thấy, hiển thị bằng "còn đủ cho khoảng N lần tra" — nên số người dùng thấy và số dùng để định giá không thể lệch nhau.

- **Bốn tuần sau đó** có phân bố chữ/người/ngày, đủ để dựng chi phí mỗi người mỗi tháng cho từng bậc, chốt trần gói vĩnh viễn (I52), và biết bậc miễn phí nên rộng tới đâu (I43, I45).
- **Bốn tham số đều là số hoặc mã** nên qua được guard riêng tư của dự án. Giữ nhóm độ dài ở mức thô để không suy ra được nội dung.
- **Trường còn thiếu để hoàn tất:** bảng giá theo token của nhà cung cấp (nằm trong hai file nhà cung cấp của dự án, phần Cost & rate limit đang để nguyên TBD) và số token trung bình mỗi lượt — đội sản phẩm lấy được từ log gọi API.

### I29 + I28 — Hai nút, và một-từ-một-lượt làm đơn vị chung · S mỗi ý

**I29:** ở chế độ nhẹ chỉ còn hai nút "Nhớ rồi" và "Chưa nhớ", nối vào hai mức của FSRS ở phía trong. Hình thức mặc định là thẻ lật và chọn đáp án; "Điền từ" tắt cho tới lúc hết lỗi chấm sai. Bốn nút và cả bốn hình thức vẫn còn trong cài đặt. Hai nút là **điều kiện kỹ thuật** để trả lời được từ ngoài app — không có nó thì I16, I17, I21 không chạy.

**I28:** bỏ khái niệm phiên ôn có độ dài mặc định. Chốt **một-từ-một-lượt làm đơn vị chung cho MỌI bề mặt**: thông báo (I16), ô màn hình chính (I17), dải dưới ô dịch (I24), chuỗi nghe (I21). Không màn hình "hoàn thành phiên", không thanh tiến độ, không lời mời "làm tiếp chín thẻ nữa". Tab Ôn tập ở lại như một chỗ có sẵn nhưng không được mời.

- FSRS chấm theo từng thẻ chứ không theo phiên, nên tách phiên xuống một thẻ không làm sai thuật toán.
- **Lưu ý về I29:** FSRS nhận hai mức xếp lịch kém chính xác hơn lúc bể thẻ lớn dần. Hai nút làm mặc định cho bể thẻ nhỏ và cho mọi bề mặt ngoài app; giữ bốn nút cho người có bể thẻ lớn hoặc tự chọn.

### I16 — Trả lời ngay trên thông báo, không mở app · M · kênh gián tiếp số 1

Nhắc lịch hiện có dạng "bạn có N thẻ tới hạn", bấm vào là mở app. Đổi thành: thông báo mang **chính một từ đã giữ** cùng câu người dùng đã dịch, từ cần nhớ bị che, kèm **hai nút** trả lời ngay trên thông báo. Bấm nút thì thông báo tự đóng; chạm phần chữ mới mở app, và mở đúng từ đó. Bỏ qua thì thông báo tự mất — **không tính là bỏ lỡ, không nhắc bù**.

- **Đây là cơ chế duy nhất trong cả danh sách thoả điều kiện 5 ở dạng cứng:** lượt ôn xong mà app chưa mở.
- **Hai chỗ đã sửa ở bản 1, và một chỗ sửa lại ở bản 2:** (a) hạ xuống **một** thông báo mỗi ngày — hai đến ba thông báo mỗi ngày với người không tự nhận là học viên vẫn là cơ chế nhắc-mỗi-ngày mà báo cáo persona ghi là nơi phân khúc đã rơi ở công cụ cũ; (b) **BỎ điều khoản "chỉ gửi vào ngày người dùng không có lượt lưu hay lượt trả lời nào"** — điều khoản đó loại trừ đúng ngày người dùng đang hoạt động, tức nó tự tắt kênh ở đúng nhóm khớp khung nhất; thay bằng trần một thông báo mỗi ngày, không điều kiện; (c) câu trả lời trên thông báo ghi vào lịch FSRS ở **trọng số thấp nhưng KHÁC KHÔNG** — bản 1 để nó ngoài lịch để chống phản xạ gạt thông báo, nhưng như thế từ vừa trả lời "Nhớ rồi" vẫn giữ xác suất quên cao nhất nên hôm sau lại bị đẩy ra: chính kênh được gọi là trục của khung lại thành kênh hỏi lại từ đã trả lời. Trọng số thấp giữ được cả hai: từ rời khỏi đầu hàng đợi, mà một cú bấm phản xạ không kéo lịch đi xa.
- **Phạm vi v1:** hai nút, không mở rộng nội dung thông báo (phần mở rộng trên iOS là khối việc thứ hai). Hai chuỗi chữ mới × 17 ngôn ngữ.
- **Thông báo là tài nguyên dùng một lần.** Vừa dùng để ôn vừa dùng để bán Premium thì người dùng tắt hết và mất luôn cả kênh nhắc cũ. Không đặt lời mời nâng cấp vào kênh này.
- **Đo bằng:** số thông báo gửi · số lượt bấm từng nút · số lượt mở app từ thông báo · tỷ lệ người tắt quyền thông báo, đọc theo chuỗi trước và sau lúc bật.

### Cân bằng NẠP và TRẢ — lỗ hổng thiết kế phải chặn trước bước 4

Đây là chỗ bản 1 sai, và sai theo đúng hướng nó đang cảnh báo người khác.

Bản 1 gỡ **toàn bộ** cơ chế kéo — I31 bỏ số thẻ tới hạn ở mọi mặt kể cả dấu đỏ trên biểu tượng, I35 tắt mục tiêu mỗi ngày và danh hiệu, I28 bỏ phiên cùng thanh tiến độ cùng lời mời làm tiếp, tab Ôn tập "ở lại nhưng không được mời" — rồi chỉ để lại **hai cơ chế đẩy bị chặn rất chặt**: I24 tối đa ba từ mỗi lần mở và tự thôi hiện bảy ngày nếu bỏ qua hai lần, I16 một thông báo mỗi ngày. Cộng điều kiện 6 (một hai từ nhiều lần mỗi ngày) và I10 ở bước 8 (khay giữ mặc định, mọi từ chạm xem nghĩa đều vào khay), **tốc độ nạp từ vào kho lớn hơn nhiều lần tốc độ trả từ ra ôn**.

Kết cục là kho phình lên và phần lớn từ đã giữ không bao giờ được hỏi lại — đúng trải nghiệm "nợ ôn dồn 1.200 thẻ" được dẫn làm lý do phân khúc này đã rơi ở công cụ cũ, chỉ khác là con số không hiện ra. **Bỏ đồng hồ nợ gỡ được cảm giác nợ, không gỡ được món nợ.** Và trong mười tín hiệu của bản 1 không có tín hiệu nào nhìn thấy điều đó.

Ba việc phải làm, tất cả trước lúc ship bước 4:

1. **Thêm hai tín hiệu độ phủ ôn** (tín hiệu 11 và 12 ở mục 9): tỷ lệ từ đã giữ từng được hỏi lại ít nhất một lần · số lượt trả lời trên mỗi từ đã giữ. Đặt ngưỡng dừng-lỗ cho cả hai.
2. **Cân lại nạp và trả:** giữ trần ba từ mỗi lần mở thì phải có một trong hai thứ — trần nạp tương ứng, hoặc một đường ôn theo lô mà người dùng tự mở được (tab Ôn tập vẫn ở đó, chỉ là không được mời — nó phải **tìm thấy được**, không bị ẩn).
3. **Tháo từng cơ chế một**, mỗi lần cách nhau đủ một cửa sổ đo. Bản 1 tháo bảy cơ chế trong ba bước rồi đọc một đường trước-sau — như thế thì hỏng cái nào cũng không truy được.

### I23 — Luật sàn miễn phí (đã rút khỏi P1, xem mục 2) · S

Chốt một luật đóng gói: **lời nhắc mang chính cái từ (không mang con số) là SÀN miễn phí, không bao giờ được đặt sau paywall.** Lý do là cơ chế, không cần số để đứng: nếu bề mặt ôn gián tiếp nằm sau tường trả phí thì người dùng miễn phí không bao giờ đi qua khoảnh khắc "à, ra thế", tức app tự chặn đường chứng minh mình khác một trình dịch. Chi phí của luật này gần bằng không vì toàn bộ nội dung đã nằm trên máy.

- **Phần chốt ngay:** kênh thông báo (I16). **Phần để mở:** ô màn hình chính (I17) — chốt lúc đã có bốn tuần số của I55.
- **Việc phải gửi lên chủ sở hữu tài khoản:** quyết định đóng gói thuộc chủ sở hữu tài khoản nhà phát hành, chưa rõ thuộc Marketing. *(sửa ở bản 3: tài khoản iOS nằm trong nhà eUp — đây là việc xin trong nhà, không phải gửi ra ngoài công ty.)* Viết thành đề xuất, kèm lý do cơ chế ở trên.
- **Phần bán chuyển sang chỗ khác:** tải tệp âm nghe lúc mất mạng · nhận vào theo lô · đồng bộ nhiều máy · xử lý tài liệu dài.

### I31 + I35 — Bỏ nợ, tắt trục học thuật · M và S

**I31:** không tính và không hiện số thẻ tới hạn ở bất cứ mặt nào của app, kể cả dấu đỏ trên biểu tượng. FSRS vẫn chạy nền và vẫn xếp thứ tự theo xác suất quên, nhưng đầu ra đưa lên mặt app luôn là **tối đa ba từ** có xác suất quên cao nhất tại thời điểm mở — luôn đúng ba từ, dù bể có 40 hay 400 thẻ. Chuỗi ngày vẫn tính cho người muốn xem, nhưng lúc đứt thì app **không nói câu nào**. Con số tới hạn giữ ở phía trong cho đội sản phẩm.

**I35 phạm vi v1 (đã cắt theo vòng soi khả thi):** tắt **mục tiêu mỗi ngày** và **danh hiệu khoa bảng**; giữ streak nhưng im lặng lúc đứt; giữ hệ Level trong trang từ điển của từng từ, gỡ nó khỏi trục trang chủ. Chỗ trống dành cho một thẻ tổng kết tuần riêng tư trong app: *"tuần 34 — 23 từ mới, 9 từ thuộc nhóm Ca làm, 4 từ bạn tự ghi nghĩa, 3 từ quay lại và bạn nhớ."*

- **Vì sao:** báo cáo persona 21/08 ghi thẳng rằng trụ giữ người hiện là streak cộng nhắc mỗi ngày — **đúng cơ chế phân khúc này đã rơi ở công cụ cũ** ("cầu kì quá nên bỏ", "ngồi làm bộ thẻ cũng ngán", một người kể nợ ôn dồn 1.200 thẻ sau một tháng nghỉ). Ở chiều ngược lại, con số "streak 7+ ngày giữ chân gấp 2,4 lần" trong tài liệu dự án có nguồn là blog marketing thứ cấp viết về Duolingo, không phải về sản phẩm này — tức lý do giữ streak đang đứng ở tầng T4.
- **I32 gộp vào I31:** một khi đã bỏ mọi con số nợ thì lần mở lại sau một quãng nghỉ dài tự khắc không còn màn dội nợ. Phần giữ riêng: lần mở lại sau 14 ngày **mở thẳng vào ô dịch**, không màn chào nào, không chuỗi ngày nào bị đặt lại; năm từ ở mức nhớ giữa đi qua kênh thông báo trong ngày hôm đó, mỗi lần một từ.
- **Đọc kết quả bằng chuỗi trước-sau**, không bằng hai nhánh song song: với 10+ lượt tải thì không có lưu lượng để tách nhánh.

### I09 + I07 — Cửa vào không bắt người dùng bắt đầu lại · S mỗi ý

**I09:** mở app lại thấy **khay "vừa gặp"** (chữ và phiên âm) của lượt tra trước, không khôi phục khối văn bản gốc, bản dịch hay ảnh. Ô nhập vẫn trống, chạm một cái là tới. Lý do cắt phần khôi phục văn bản: lượt tra trước có thể là thư của quận, tin nhắn quản lý, giấy bệnh viện — mở lại nguyên khối là phơi nội dung riêng tư cho người cầm máy sau đó.

**I07:** màn đầu là ô dịch, dùng **ô dán do hệ điều hành cấp** (chỉ đọc lúc người dùng chạm — không gọi máy dịch mỗi lần mở app). Đăng nhập và mọi câu hỏi onboarding đẩy xuống **sau** lượt dịch đầu tiên. Việc học tiếng Nhật hay tiếng Trung suy từ chính lượt dịch đầu, và **ghi lại lựa chọn đó** (hiện không ghi). Lời xin quyền thông báo gắn vào **lượt LƯU ĐẦU TIÊN** — chỗ người dùng vừa tự nói họ muốn từ đó quay lại.

- Sổ kiểm 19/08 ghi lỗi P0 onboarding không cho chọn ngôn ngữ, lấy luôn ngôn ngữ máy; báo cáo persona §1 ghi việc chọn ngôn ngữ học còn không được ghi lại. Onboarding hiện chiếm chỗ mà không đổi lại được gì.
- **Chỗ dời lời xin quyền là điểm phải giữ đúng:** dời tới lượt lưu thứ ba thì phần lớn người dùng không tới đó, và toàn bộ nhóm ôn-tự-tới mất kênh — ý này âm thầm vô hiệu hoá trục chính của khung nếu đặt sai mốc.

### X05 — Ba số đếm tuyệt đối cho khung casual · S · **đã sửa ở bản 2**

Chỉ số Bắc Đẩu sản phẩm đang tự đặt là "số lần dịch" và "số từ học được".

**Bản 1 đề một chỉ tiêu dạng TỶ LỆ — "tỷ lệ lượt ôn xảy ra ngoài app" — và đó là một cái bẫy.** Ba lỗi chồng lên nó: tử số gồm cả cú bấm phản xạ gạt thông báo (đúng lỗi mục 4 đã bắt ở I26 và I33, rồi mắc lại ở tầng chỉ tiêu cao nhất); mẫu số bị bước 4, 5, 6 cắt **trước** lúc bước 7 bật tử số, nên tỷ lệ tăng được bằng đường mẫu số sụp; và I24 lại thêm tới ba lượt trả lời trong app mỗi lần mở, phồng mẫu số theo chiều ngược. Cộng thêm: cả bộ chỉ số của bản 1 chỉ gồm tỷ lệ và độ trễ, mọi tín hiệu khối lượng bị chủ động gỡ — nên **sản phẩm co lại mà bảng số vẫn đẹp**.

Bản 2 thay bằng **ba số đếm tuyệt đối, báo cùng nhau, không được báo lẻ một cái**:

1. **Số lượt trả lời ngoài app CÓ ghi vào lịch FSRS** — trên thông báo, ô màn hình chính, qua tai nghe. Đây là số đo điều kiện 5.
2. **Tổng số lượt trả lời** (trong app cộng ngoài app) — số dừng-lỗ: nó đi xuống thì sản phẩm đang teo, bất kể số 1 đi lên.
3. **Số từ đã giữ từng được hỏi lại ít nhất một lần** — cùng với tín hiệu 11 ở mục 9, đây là số duy nhất phân biệt "khung đúng" với "kho phình lên trong im lặng".

Cộng hai số nền: **thời gian tới hiểu** (từ lúc đầu vào được nhận đến lúc nghĩa hiện trên màn, kèm mã cửa vào và mã đường xử lý — đọc bằng phân vị 50 và 90, không đọc bằng trung bình, không dùng để so hai thị trường vì nó gộp cả phần mạng của người dùng), và **số từ được chạm trên mỗi trăm chữ đầu vào** (proxy số cho "đã có trình độ", thay cho trình tự khai).

- **Luật khoá định nghĩa:** một khi cửa sổ đo đã mở, **cấm ship bất kỳ mã nào đổi tử số hoặc mẫu số trong cửa sổ đó**. Bản 1 vi phạm chính luật này: I24 ở bước 3 đổi mẫu số của chỉ tiêu mà bước 7 mới đo.
- **Lưu ý lúc bật:** thêm số mới mà chưa gỡ số cũ thì đội đọc hai bảng ngược nhau, vì "số lần dịch" đang phồng do lỗi đếm lượt (0.4). Đội sản phẩm đặt mục tiêu cho giai đoạn hậu sửa lỗi là số lượt dịch/người/ngày giảm 50-60%.
- **Điều bản 2 vẫn không giải được:** ở 10+ lượt tải, phân vị 90 và mọi phân bố đều không đọc được. Ba số đếm tuyệt đối đọc được ở cỡ nhỏ; phân vị thì phải chờ tệp lớn hơn. Đừng dùng phân vị làm cổng quyết định trước lúc đó.

---

## 4. Vì sao vài ý trông hay nhưng bị hạ hạng — sáu kết luận từ các vòng soi

| Kết luận | Chi tiết |
|---|---|
| **Bốn ý tự nhận "gián tiếp" nhưng vẫn là hoạt động phải mở ra làm** | I27 (đọc lại tờ giấy cũ), I32 (màn chào có câu hỏi chắn cửa), I49 (chạy theo mốc 3/10 từ), I28 ở dạng gốc. Điều kiện 5 nói thẳng dạng này đã chệch khung — nên I28 được đổi vai từ "một chế độ" thành "đơn vị chung cho mọi bề mặt". |
| **Ba cửa hẹp giống nhau chặn phần lớn danh sách** | (a) Bề mặt ngoài app không phải màn Flutter — mỗi cái là mã riêng cho iOS và Android, và ba bề mặt vướng giới hạn cứng của nền tảng: từ Android 10 app không đọc được nội dung vừa sao chép lúc không có focus · iOS không có cách cho app tự đặt ảnh màn khoá · không nền tảng nào cho thêm một hàng vào bàn phím hệ thống. (b) Chi phí theo token: mọi ý làm việc tra dễ hơn đều nhân số lượt gọi — nên I44 phải đi trước I06, X08, I43. (c) Quyền: mọi ý đòi tạo mã hàng hoặc đổi bảng giá không phải việc Marketing tự chạy. |
| **Hai tài sản khó sao nhất — nhưng KHÔNG phải không sao được** *(sửa ở bản 2)* | Lịch sử tra của chính người dùng (mã mục từ điển — hiện chưa ghi) và kho thẻ của chính họ. Bản 1 gọi hai thứ này là "không sao chép được" và đó là **nói quá**: lịch sử tra cùng mục lưu-gắn-dấu-sao là tính năng có sẵn nhiều năm ở trình dịch phổ thông, còn "lưu từ cộng ôn" đã tồn tại ngay trong danh mục nhà (Migii, Todaii Super có bộ theo cấp và chủ đề; Mazii có app học gốc chữ Hán riêng). Cái thật sự khó sao là **hạ tầng từ điển trong nhà** và **nội dung từ vựng theo miền nghề** — mà bản 1 lại đối xử với thứ nhất như một đòn hạ chi phí (I44) và đẩy thứ hai xuống P3 (I53) vì chưa có ai nhận việc soạn. |
| **Bảng đối thủ của bản 1 thiếu vật thay thế phi-app** | Bản 1 chỉ tính Google Dịch, Google Lens, dịch ở tầng hệ điều hành, trợ lý AI, Pleco, Anki, MOJi辞書. Thiếu cái thắng về tốc độ ở đúng bối cảnh làm việc: **hỏi người bên cạnh, hỏi trong nhóm chat** — cách không sinh lịch sử tra nào. Báo cáo persona đã có số cho việc này: khi bí thật, khoảng 44,5% dẫn theo người biết tiếng. |
| **Sau mục 6, mặt app còn thể hiện khác biệt gì** *(câu hỏi bản 1 không đặt)* | Gỡ hệ Level khỏi trục trang chủ, tắt mục tiêu, tắt danh hiệu, gỡ số thẻ tới hạn, gỡ bốn nút, tắt Điền từ, gỡ luyện nói — thứ **còn nhìn thấy** là một ô dịch to cộng một hàng chip từ gần đây, tức gần đúng hình dáng một trình dịch có mục lưu. Điểm khác biệt thật (xếp lịch ôn theo xác suất quên) bị đẩy vào kênh một thông báo mỗi ngày, gần như vô hình. Đây là lý do I40 phải trưng **câu gốc và ngày** khi chạm chip, không chỉ trưng từ: câu gốc là thứ trình dịch không giữ. |
| **Tài nguyên khan nhất không phải công sức, mà là một suất thông báo và một mặt màn chủ** | Bốn ý cùng tranh suất thông báo (I16, I42, I41 nửa định kỳ, I27) và ba ý cùng tranh mặt màn chủ (I40, I36 khối tỷ lệ, I35 thẻ tổng kết). Ý yếu bằng chứng nhất phải rời chỗ — nên I42 và I41-nửa-định-kỳ bị cắt, nội dung của chúng dồn vào thẻ tổng kết tuần trong app của I35. |

**Ba chỗ tính sai VỀ người dùng đã được gỡ:**

- **I36** dùng kho thẻ như mô hình vốn từ: người ĐÃ CÓ TRÌNH ĐỘ mới lưu 12 thẻ sẽ bị app nói họ "không biết 30 từ" họ thừa biết. Đã bỏ mệnh đề "bạn đã biết N/42"; giữ đúng nửa chiều ngược — *"lần trước bạn phải tra từ này, lần này thì không"* — vì nửa đó tính từ sự kiện thật và chính là khoảnh khắc "à, ra thế". Từ chưa gặp thì nói **"chưa từng tra"**, không nói "chưa biết".
- **I26 và I33** tính một cú chạm nhẹ thành một lần ôn, làm chỉ số ôn đẹp lên mà việc nhớ không tăng. Đã tách: mọi tín hiệu nhẹ vào một bộ đếm gặp-lại riêng, không vào lịch FSRS.
- **I54** tự đổi mặt app dựa trên suy đoán, không hỏi — cho người dùng thấy app đã quan sát cách gõ và giờ mở. Đã đổi: chế độ nhẹ thành **mặc định cho mọi người**, trục học thuật chỉ bật lúc người dùng tự chọn. Năm tín hiệu ở lại thuần đo lường.

---

## 5. Ba ý tưởng lấp góc mà bảy lăng kính đầu bỏ trống

### X03 — Đường tra đi ngược dạng đã biến đổi · M · T1

Câu thật không bao giờ chứa dạng gốc. Trước lúc trả về màn không có kết quả hoặc một nghĩa hụt, đường tra lần ngược dạng đã gặp về dạng gốc (động từ và tính từ chia, thể bị động, thể sai khiến, dạng lịch sự, dạng phủ định) rồi trả hai dòng: **dạng gặp trong câu của bạn → dạng gốc kèm nghĩa**, cộng một cụm nói đây là dạng gì bằng lời thường ("đang bị người khác yêu cầu", "dạng lịch sự"). Với tiếng Trung, chữ có nhiều cách đọc trả về **tất cả** cách đọc kèm dấu chỉ cách đọc dùng trong chính câu vừa dán. Thẻ lưu ra giữ cả hai: mặt trước là dạng đã gặp (vì đó là dạng họ sẽ gặp lại trong tài liệu công việc), mặt sau có dạng gốc.

Đây là cách biến bản sửa hai lỗi P0 (0.2) thành thứ người dùng nhìn thấy được, thay vì một bản vá im lặng. **Chỉ trả dạng gốc lúc luật biến đổi khớp trọn** — lần ngược sai thì người đã có trình phát hiện ngay, và sai loại đó mất lòng tin nhanh hơn việc không trả kết quả.

### X08 — Ảnh vừa chụp màn hình được đọc luôn · M · T3

Cửa vào bằng nội dung vừa sao chép đã có từ v1.4, nhưng nó chỉ chạy lúc chữ **sao chép được**. Phần lớn nội dung công việc trên điện thoại đến dưới dạng ảnh: bong bóng tin nhắn, bảng phân ca gửi dạng ảnh, trang tài liệu chụp lại — không dán được, mà chụp ảnh dịch lại khoá hoàn toàn ở bậc miễn phí. Đó là ngõ cụt kép.

Thêm một cửa: lúc máy vừa tạo một ảnh chụp màn hình và trong ảnh có chữ Nhật hoặc Trung, app hiện **một thông báo im lặng** mang sẵn tối đa hai từ vượt trình cùng nghĩa, đọc hết được ngay trên thông báo, kèm một nút giữ lại. Không mở app, không dịch cả ảnh, không hiện lời mời nâng cấp — đây là đường **tra**, không phải đường bán phần nhận chữ. Việc dò chữ chạy trên máy, chỉ gọi mạng lúc người dùng chạm. Tắt bằng một chạm ngay trên thông báo đầu tiên.

**Điều kiện bắt buộc:** đọc chữ trong mọi ảnh chụp màn hình là quyền nhạy cảm chỉ sau bàn phím. Phải dò trên máy, khai đúng ở cả hai gian hàng theo taxonomy riêng của từng store, và cho tắt ngay lần đầu. Nếu mỗi lần dò bị đếm là một lượt dịch thì hạn mức hết trong buổi sáng — nên I44 và 0.4 phải xong trước.

### X07 — Chốt phồn thể theo nơi đang sống, không theo kỳ thi · M · T2

Bản 2.10.4 chỉ có nghĩa phồn thể ở chiều Nhật→Trung; chiều Trung→Việt mà người Việt ở Đài Loan thật sự dùng vẫn mặc định giản thể. Đổi thành **một công tắc duy nhất** — "chữ tôi gặp hàng ngày là phồn thể" — áp xuyên suốt chiều Trung→Việt: mặt chữ trong kết quả tra, câu ví dụ, mặt thẻ ôn, và kết quả nhận chữ từ ảnh. Gợi ý bật một lần dựa trên storefront (một mã, không phải chữ), **không hỏi trình độ, không hỏi kỳ thi**. Kèm bàn phím chú âm chỉ để **gõ**. Không dựng hệ bậc TOCFL, không dựng luồng luyện thi.

Câu nguyên văn của phân khúc (review app cùng phân khúc, không phải app này — app này có 0 đánh giá): *"Tra từ phồn thể mà cứ ra giản thể, đóng tiền mà trải nhiệm chán thực sự"* (10/03/2025) · *"mình học phồn mà nó cứ dịch sang tiếng giản, khó chịu thật"* (25/02/2025) · *"cho thêm phần chú âm vào khi tra cứu từ đi ak, để học cách viết tiếng trung bằng bàn phím lun"*.

**Vì sao xếp ở P3 dù bằng chứng mạnh:** đây là quyết định phạm vi thị trường, không phải quyết định tính năng — và nhắm nhóm này trước lúc khoá xong phồn thể là tự sản xuất đánh giá một sao, đã có tiền lệ nguyên văn ở app cùng phân khúc. Tách từ tiếng Trung trên Android còn là bản tạm nên hai nền tảng sẽ không giống nhau ở đúng tính năng chạm-để-tra.

---

## 6. Cái nên BỎ khỏi sản phẩm — không phải thêm vào

| Bỏ gì | Vì sao | Cách bỏ |
|---|---|---|
| **Mục tiêu mỗi ngày** và **danh hiệu khoa bảng** trên mặt app | Hai thứ mang mùi lớp học rõ nhất; lý do giữ chúng hiện đứng ở tầng T4 (blog thứ cấp viết về sản phẩm khác) | Tắt mặc định, còn trong cài đặt, app không mời bật |
| **Hệ Level JLPT/HSK làm trục trang chủ** | Điều kiện 3: người đã có trình độ không tự đo mình bằng cấp N; nhãn cấp không phủ từ hiện trường và từ hành chính | Nhãn cấp ở lại trong trang từ điển của từng từ như một dữ kiện tra cứu |
| **Số thẻ tới hạn** ở mọi mặt app, kể cả dấu đỏ trên biểu tượng | Đây là cơ chế sinh ra cảm giác nợ — chỗ phân khúc đã rơi ở công cụ cũ | I31; con số giữ ở phía trong cho đội sản phẩm |
| **Bốn nút tự chấm điểm** làm mặc định | Động tác tự cho mình điểm là động tác của lớp học; hai nút còn là điều kiện để trả lời được ngoài app | I29; bốn nút giữ cho bể thẻ lớn và cho người tự chọn |
| **Hình thức "Điền từ"** | Đang chấm sai đáp án đúng (河内 → "hà nội") | Tắt tới lúc hết lỗi |
| **Luyện nói chấm bằng nhận diện giọng** khỏi mặt app | Thứ mang mùi biểu diễn nhất trong app; không phục vụ điều kiện nào trong sáu điều kiện của khung — nhóm này cần ĐỌC hiểu, không cần nói lại | Gỡ khỏi luồng ôn mặc định, để trong cài đặt |
| **Rút 17 ngôn ngữ giao diện** xuống các ngôn ngữ CÓ đường ra nghĩa (X06) | App hứa 17 ngôn ngữ giao diện trong khi nghĩa chỉ ra tiếng Việt hoặc tiếng Anh; sáu ý tưởng trong danh sách đã tự ghi chi phí dịch × 17 làm rủi ro của chính chúng, và mọi bề mặt mới đều là hộp chữ nhỏ phải vừa khung *(sửa ở bản 3 — dòng này còn nguyên văn bản 1 dù mục 12 dòng 15 đã khai là đã sửa)* Đọc số lượt tải theo storefront và theo ngôn ngữ máy **TRƯỚC**, để biết mình đang bỏ gì; rồi rút **cùng một lần cả trong app và trên listing** cho các ngôn ngữ không có đường ra nghĩa. Giữ listing thêm một tháng là chủ động mua người dùng vào một app không nói tiếng của họ, trên gian hàng đang 0 đánh giá. Ai đang dùng ngôn ngữ bị rút thì app nói một dòng, không đổi ngầm |

---

## 7. Ý đã xét và loại — để không đề xuất lại

Mười ý bị từ ba vòng soi độc lập trở lên đánh "bỏ". Ghi lại kèm lý do, vì cả mười đều là ý nghe hợp lý.

| Mã | Ý | Lý do loại |
|---|---|---|
| I18 | Ba từ ghim trên màn hình khoá | Trần "ba từ mỗi ngày" chính là một mục tiêu mỗi ngày — thứ I35 đang tắt; bề mặt trùng I17 mà công sức L; dải hoạt động iOS chỉ sống vài giờ theo thiết kế nên hai nền tảng không cho cùng trải nghiệm |
| I19 | Ảnh màn khoá tự dựng lại mỗi tối | iOS không có cách nào cho app tự đặt ảnh màn khoá; đường duy nhất là người dùng tự dựng một lối tự động — đúng loại bước thủ công nhóm casual không làm. Chính ý thừa nhận không có cách biết họ có nhìn ảnh hay không, tức bề mặt không sinh tín hiệu nào |
| I20 | Đồng hồ: một từ mỗi lần nhấc tay | Flutter không dựng được app đồng hồ — phải viết watchOS và Wear OS riêng, cộng đồng bộ mà chiều kéo về chưa kiểm chứng. Tệp người có đồng hồ chưa ai biết cỡ. Cùng việc đó I21 làm qua tai nghe với công sức M |
| I22 | Hàng từ của tôi trên bàn phím | Không nền tảng nào cho thêm một hàng vào bàn phím hệ thống — muốn có thì phải tự dựng cả cách nhập kana sang chữ Hán, đó là một sản phẩm riêng. Nó còn phục vụ việc TỰ VIẾT tiếng Nhật, nằm ngoài khung (khung nói người dùng ĐỌC và gặp từ lạ) |
| I08 | Một chạm từ màn khoá mở khung ngắm | Phục vụ M5 (biển hiệu, thực đơn) — khoảnh khắc bản đồ gọi là "hiểu rồi đi, gần như không sinh ra việc học nào". Dịch bằng camera một chạm là thứ hệ điều hành đã dựng sẵn và cho không |
| I49 | Dùng thử đo bằng hành vi, không đếm ngày | Thanh "3/10 từ đã nhớ" là dựng lại đúng con số I31 và I35 đang gỡ. Không dùng gói dùng thử của gian hàng nên mất cơ chế nhắc hết hạn, và mở toàn bộ tính năng lúc chưa ai dựng được chi phí/người/tháng |
| I51 | Vé bảy ngày, không tự gia hạn | Tiền đề "nhu cầu đọc đến theo đợt" ngược thẳng điều kiện 6 (từ đến rải rác, không thành đợt). Là bậc giá thứ tư dựng trên một bảng giá chưa tồn tại |
| I25 | Từ đã giữ thì che nghĩa lúc gặp lại | Che nghĩa là thêm một bước trước lúc hiểu — vi phạm thẳng điều kiện 4; ở M3 (giấy tờ) và tin nhắn quản lý thì không được che một chữ nào. **Tín hiệu vẫn giữ:** hiện nghĩa như thường, chỉ gắn dấu "từ bạn đã giữ lại", rồi lấy việc người dùng KHÔNG chạm mở nghĩa làm tín hiệu gặp-lại, dùng một chiều trong I30 |
| I42 | Bản tổng kết định kỳ dựng bằng câu của bạn | Bằng chứng yếu nhất nhóm (T4, loại suy Spotify Wrapped — mà nhạc chia sẻ được còn vốn từ thì riêng tư) nhưng lại tranh đúng suất thông báo mà toàn bộ trục ôn-tự-tới dựa vào. **Nội dung giữ lại** trong thẻ tổng kết tuần của I35, không tốn thông báo |
| I50 | Vé đọc một tờ giấy | Gói bán ra là phiên âm phủ mọi chữ Hán cộng dịch toàn văn cộng rút gọn "việc cần làm — hạn chót" — dựng cho người KHÔNG đọc được tài liệu, trong khi điều kiện 3 nói người này đã có trình độ. Khối rút hạn chót bằng máy trên giấy tờ hành chính, bảo hiểm, y tế rồi bán lấy tiền là hậu quả không đảo ngược được nếu rút sai. **Ghi lại là ý phục vụ M3, ngoài khung casual** — không chiếm chỗ lộ trình, cũng không mất đi |

**Bốn ý được giữ nhưng chỉ giữ phần lõi:** I01 (bỏ đầu vào Level tự khai, lọc bằng "từ chưa có trong kho thẻ + độ phổ biến dưới ngưỡng"), I05 (chỉ là một tham số của việc viết lại trang chủ đang có chủ, không dựng luồng riêng), I14 (chỉ giữ đường **dán một khối nhiều dòng**, bỏ đường chọn tệp bảng tính và đường chụp ảnh sổ tay), I39 (chỉ giữ hai câu hỏi một chạm đặt SAU lượt dịch đầu, **bỏ hẳn nhóm mồi 40–60 từ** — đó là giáo trình dựng sẵn cho người đã có trình độ, và nó ăn hết trần 50 thẻ ngay phút đầu).

---

## 8. Bốn góc còn trống chưa có ai nhận

Vòng soi thiếu sót chỉ ra 16 góc bỏ trống. Mười hai góc đã được lấp bằng các ý ở mục 2 và 5. Bốn góc còn lại chưa có đường đi và ghi lại ở đây để không bị mất:

1. **Chiều Trung→Nhật và nhóm bản ngữ chữ Hán học ngôn ngữ kia** — trống hoàn toàn, cả về khoảnh khắc lẫn cơ chế. Người Nhật gặp câu tiếng Trung hiện nhận bản dịch tiếng Việt hoặc Anh. Báo cáo nhận diện đã ghi việc này khả thi về kỹ thuật, tức chặn ở quyết định ưu tiên.
2. **Nhiều người dùng chung một miền từ** — cả 55 ý đều là một người dùng một mình, trong khi từ hiện trường, tên máy, viết tắt của công ty là thứ cả xưởng cùng gặp. Nghĩa do một người tự ghi (I03) hiện không đỡ được người kế tiếp cùng nghề. Mở ra thì phải giải bài toán ai chịu trách nhiệm nội dung.
3. **M8 (sát kỳ thi)** — không ý nào phục vụ, và cũng không ý nào xử lý rủi ro ngược: người sát kỳ thi bị nhãn cấp độ và danh hiệu dẫn vào, không thấy bộ đề, rồi rời đi kèm đánh giá thấp trên gian hàng đang có 0 đánh giá. Mục 6 (gỡ hệ Level khỏi trục trang chủ) làm giảm cái bẫy này nhưng không xoá nó.
4. **Kho từ cũ hơn công việc hiện tại** — người quay lại sau khi đổi nghề, đổi xưởng, đổi thị trường vẫn có nhóm chủ đề cũ chiếm lịch ôn. I30 và I34 chạm vào phần rìa của việc này, chưa ai giải trực diện.

---

## 9. Đo lường — tối thiểu phải thêm để biết khung này đúng hay sai

Tất cả tín hiệu dưới đây là **số hoặc mã**, không phải chữ của người dùng — guard riêng tư của dự án chặn ghi nội dung chữ vào analytics. Tiền đề chặn cả bảng: Firebase `bamii-d8ed4` chưa nối BigQuery; việc nối đã nằm trong kế hoạch tuần của đội sản phẩm đến 06/09.

| # | Tín hiệu | Trả lời câu gì | Dạng |
|---|---|---|---|
| 1 | **Mã mục từ điển** trên mỗi lượt tra | Tra lặp cùng một từ — tín hiệu chuyển từ *dùng* sang *học*. Trường số 1 trong bốn thứ tối thiểu của báo cáo persona §7 | Mã |
| 2 | **Nguồn nhập** (gõ/dán/ảnh/camera/giọng nói) + **nhóm độ dài đầu vào** | Tách người xử lý văn bản dài khỏi người tra từ lẻ, không cần hỏi họ. Trường số 2 của persona §7 | Mã + số |
| 3 | **Thời gian tới hiểu** theo phân vị 50 và 90 | Chỉ tiêu duy nhất đo được điều kiện 4 (tra nhanh) | Số |
| 4 | **Ba số đếm tuyệt đối của việc ôn ngoài app, báo cùng nhau:** số lượt trả lời ngoài app CÓ vào lịch FSRS · tổng số lượt trả lời · số người có ≥1 lượt trả lời ngoài app | Đo điều kiện 5 (học gián tiếp). *(sửa ở bản 3 — dòng này còn nguyên chỉ tiêu dạng TỶ LỆ của bản 1, đúng cái mục 12 dòng 6 đã khai là bỏ vì tăng được bằng đường mẫu số sụp.)* Đọc ba số cùng nhau: số một lên mà số hai đi xuống thì không phải khung đúng, mà là sản phẩm co lại | Số |
| 5 | **Số từ được chạm trên mỗi trăm chữ đầu vào** | Proxy số cho "đã có trình độ", thay cho trình tự khai; đồng thời là ngưỡng tự hiệu chỉnh cho việc lọc từ lạ | Số |
| 6 | **Bốn tham số hạn mức** (nhóm độ dài · mã đường xử lý · cờ trúng bộ nhớ đệm · mã ngôn ngữ đích) | Chi phí mỗi người mỗi tháng theo từng bậc; trần gói vĩnh viễn; bậc miễn phí nên rộng tới đâu | Số + mã |
| 7 | **Số lượt tra thất bại vì mất mạng** | Biến "offline" từ giả định persona thành số đo trước lúc bỏ tiền làm. Trường số 3 của persona §7 | Số |
| 8 | **Việc chọn ngôn ngữ học lúc onboarding** (hiện không ghi) | Tỷ lệ chọn tiếng Nhật so với tiếng Trung ở đầu phễu. Trường số 4 của persona §7 | Mã |
| 9 | **Cờ lượt tra không có kết quả** + khoảng cách giữa hai lượt tra liền nhau | Ngõ cụt ở bước tra có thật hay hiếm — nghiệm thu cho X03 và I03 | Cờ + số |
| 10 | **Số lượt hiện paywall theo từng cửa** + tỷ lệ mua theo cửa | Trước lúc tháo bất cứ cửa bán nào (I45, I46, I47). **Đây là cổng chặn bước 8, không phải một mục tham khảo** | Số |
| 11 | **Độ phủ ôn:** tỷ lệ từ đã giữ từng được hỏi lại ít nhất một lần | Kho có đang phình lên trong im lặng không. Tín hiệu duy nhất bắt được lỗi nạp-nhiều-trả-ít ở mục 3 | Số |
| 12 | **Số lượt trả lời trên mỗi từ đã giữ** | Cùng tín hiệu 11: phân biệt "khung đúng" với "người dùng chỉ nạp từ rồi thôi" | Số |
| 13 | **Tổng số lượt trả lời và tổng số lượt tra** (khối lượng tuyệt đối) | Số dừng-lỗ. Bộ chỉ số của bản 1 chỉ có tỷ lệ và độ trễ, nên sản phẩm co lại mà bảng số vẫn đẹp | Số |

**Hai nhóm trường không nằm trong app, phải lấy từ nơi khác:** bảng giá theo token của nhà cung cấp và số token trung bình mỗi lượt — đội sản phẩm lấy từ log gọi API. Lượt tải và số phiên theo storefront và theo ngôn ngữ máy — *(sửa ở bản 3)* iOS nằm trong nhà Apple thứ hai của eUp, chặn hiện tại là chìa khoá chưa được cấp quyền analytics, tức xin trong nhà là đọc được; bản Android cần nối kho báo cáo Play của nhà đang đứng tên nó. Đánh giá iOS thì đã đọc được ngày 24/08 — kết quả 0 đánh giá có nội dung, khớp con số hai báo cáo 21/08 dẫn từ store.

---

## 10. Thứ tự triển khai — mỗi bước nói rõ vì sao đứng trước bước sau

| Bước | Làm gì | Vì sao đứng trước bước sau |
|:--:|---|---|
| 1 | Tầng 0: sáu cửa ở mục 2, đặc biệt 0.5 (mã mục từ điển) | Dựng bề mặt mới trên một đường tra còn lỗi nghĩa là nhân lỗi lên; và bốn ý ở P2 không có tín hiệu để chạy nếu thiếu 0.5 |
| 2 | I44a (chỉ phần kỹ thuật) + I55 + X05 | I44a tách đường tra trước lúc ba ý khác đẩy lượt tra lên; I55 và X05 là bộ đếm — không có chúng thì không ý nào ở dưới nghiệm thu được. **Phần công bố "miễn phí vĩnh viễn" (I44b) KHÔNG chốt ở bước này**, vì bảng giá token còn TBD nên chưa có một con số chi phí nào đỡ cho câu công bố đó |
| 3 | I24 + I13 (**cùng một lần ship**) | Đổi nhãn nút mà thẻ chưa quay lại thật là tự tạo một lần thất hứa. Hai ý này phải đi cùng nhau, không tách. Đọc cấu hình bước học FSRS trước lúc in số vào nhãn |
| 3.5 | **Cổng nạp-trả** (mục 3): bật tín hiệu 11, 12, 13 và chốt ngưỡng dừng-lỗ | Bước 4 và 6 tháo cơ chế kéo. Tháo trước lúc có tín hiệu độ phủ ôn thì kho phình lên mà không ai thấy — chính lỗi bản 1 mắc |
| 4 | I29 + I28 | Hai nút và đơn vị một-từ-một-lượt phục vụ mọi bề mặt ngoài app; làm sau I16 thì phải sửa I16 lần hai. **Lưu ý:** câu "hai nút là điều kiện kỹ thuật" ở bản 1 là khẳng định chưa dẫn chứng — thông báo trên cả hai nền tảng nhận hơn hai hành động, nên hai nút là lựa chọn thiết kế (bớt mùi lớp học), không phải ràng buộc nền tảng |
| 5 | I40 + I09 + I07 | Ba ý cùng đụng màn chủ và cửa vào; ghép vào lần viết lại kiến trúc trang chủ đã có trong kế hoạch tuần đến 06/09 để không sửa cùng một màn hai lần |
| 6 | I31 + I35 (**không còn I23**) | Tắt trục nợ và trục học thuật **trước** lúc mở kênh thông báo — bật I16 trên nền còn đếm nợ là gửi con số nợ ra ngoài app. Tháo từng cơ chế một, mỗi lần cách nhau một cửa sổ đo, không tháo cả cụm một lượt |
| 7 | I16 | Kênh gián tiếp đầu tiên; nó cũng là thứ làm ba số đếm ở tín hiệu số 4 (mục 9) khác không — đọc cả ba, không đọc riêng số thứ nhất |
| 8 | I45 → I10 | Đảo mặc định nút Save (I10) gỡ mất chỗ chặn của bậc miễn phí, nên phải chốt chỗ chặn thay thế trước |
| 9 | I43 + I52 + I46 + I48 | Bốn việc về hạn mức và cửa bán, chốt một khi đã có bốn tuần số của I55 — trước lúc mở bán, không phải sau |
| 10 | I06 + X08 + I17 + I21 | Bốn bề mặt mở rộng; xếp sau vì mỗi cái là mã riêng cho từng nền tảng, và vì cả bốn đứng trên đơn vị của bước 4 |
| 11 | Đọc lại toàn bộ P3 với số của bốn tuần đầu | I30 là xương sống đo lường nhưng công sức L và đã mất một chân tín hiệu; X07 là quyết định phạm vi thị trường, không phải quyết định tính năng |

**Ghi chú về I10 (Khay giữ mặc định, chạm là để bỏ):** đây là ý có tác dụng lớn nhất lên tỷ lệ giữ lại, nhưng nó đảo mặc định nút Save nên mỗi từ người dùng chạm để xem nghĩa tự vào khay "Vừa gặp" — khay KHÔNG phải bộ thẻ, không tính vào hạn mức 1 bộ thẻ / 50 thẻ, không sinh lịch ôn. Một từ chỉ thành thẻ lúc người dùng chạm lại nó vào ngày khác hoặc trả lời đúng nó ở dải dưới ô dịch. **Chỉ số báo ra cho đội sản phẩm là tỷ lệ khay→thẻ, không phải kích cỡ khay** — khay tự đầy làm số "đã lưu" phồng lên mà tỷ lệ ôn không đổi. Vì nó gỡ mất chỗ chặn của bậc miễn phí, I45 phải chốt trước.

**Hai việc chạy song song, không chờ:** (a) viết đề xuất gửi chủ sở hữu tài khoản nhà phát hành cho ba quyết định đóng gói (I23, I44b, I52) — đề xuất thì chi phí gần bằng không, nhưng **chốt** thì phải chờ bước 9; (b) rút danh sách ngôn ngữ giao diện ở màn chọn trong app (mục 6, X06). **Sửa ở bản 2:** bản 1 nói giữ listing một tháng rồi đọc số — như thế là chủ động mua người dùng vào một app không nói tiếng của họ, trên gian hàng đang 0 đánh giá. Rút cả trong app và trên listing cùng một lần cho các ngôn ngữ không có đường ra nghĩa, và đọc số lượt tải theo storefront **trước** lúc rút để biết mình đang bỏ gì.

**Ba lưu ý về khối lượng và thứ tự, bản 1 không tính:**

1. **Tổng khối lượng engineering của cả ba tầng vượt xa một chu kỳ.** Cộng Tầng 0 (6 cửa), P1 (13 mã), P2 (17 mã) và mục 6 (7 hạng mục tắt) là **43 hạng mục** *(sửa ở bản 3: bản 2 ghi "gần năm mươi" và đếm P1 thiếu một mã)*, giao cho một đội **chưa nhận việc nào trong danh sách này** và đã có lịch riêng tới 06/09. Báo cáo persona 21/08 còn đặt kế hoạch 90 ngày là "chạy được bằng marketing, không phải chờ engineering" — danh sách này lật đúng tiền đề đó. Trước lúc trình, chốt với đội sản phẩm **bao nhiêu hạng mục vào được chu kỳ này**, rồi cắt danh sách xuống đúng con số đó theo thứ tự ở trên.
2. **Đừng gộp mục 6 vào cùng một lần xin duyệt với Tầng 0.** Tầng 0 là sáu cửa sửa lỗi rẻ, ai cũng đồng ý. Mục 6 là tắt bảy tính năng đội sản phẩm vừa làm xong. Gộp hai thứ vào một gói làm tăng xác suất bị từ chối cả gói, và Tầng 0 mất theo — trong khi Tầng 0 là phần duy nhất không cần tranh luận gì.
3. **Chi phí dịch chuỗi chữ ×17 của P1 va thẳng vào việc rút danh sách ngôn ngữ.** Sáu mã P1 và P2 đều có chuỗi chữ mới. Rút danh sách ngôn ngữ **trước** thì tiết kiệm được phần lớn khoản đó; làm ngược thì dịch xong rồi bỏ. Đặt X06 lên trước bước 3.

---

## 11. Điều kiện bác bỏ — quan sát nào chứng minh cả khung này sai

| # | Quan sát | Nếu đúng thì phải làm gì |
|---|---|---|
| 1 | **Phân vị 90 của thời gian tới hiểu lệch dưới 20%** giữa nhóm quay lại tuần thứ hai và nhóm rời sau một phiên | Tốc độ không phải hook như khung giả định; trục ưu tiên chuyển từ "tra nhanh" sang "giữ từ" |
| 2 | **Số lượt trả lời ngoài app có vào lịch FSRS đứng dưới một phần mười tổng lượt trả lời** một khi I16 và I17 đã chạy đủ bốn tuần, **và** tổng lượt trả lời không giảm (loại trừ trường hợp tỷ lệ đẹp vì mẫu số sụp) | "Học gián tiếp" không xảy ra bằng cách đưa việc ôn ra ngoài app; phải tìm cơ chế gián tiếp khác, hoặc chấp nhận rằng nhóm này chỉ dùng app như một trình dịch |
| 3 | **Phần lớn từ chỉ được tra đúng một lần trong 60 ngày** (tỷ lệ tra lặp thấp) | Không có "lần sau" để lịch ôn bấu vào; I02, I11, I12, I30, I34 đều mất nền, và mệnh đề "lưu lại để học gián tiếp" mất cơ sở |
| 4 | **Tỷ lệ dịch thành công → giữ lại không nhích** một khi đã đổi nhãn nút (I13), đảo mặc định (I10) và đặt sổ tay ra mặt tiền (I40) | Rào cản không phải người dùng không hiểu nút, mà là họ không muốn giữ. Lúc đó bài toán không phải ma sát mà là ý định — phải đổi wedge |
| 5 | **Phần lớn phiên xuất phát từ camera hoặc ảnh** chứ không từ dán và gõ | Điểm khác biệt thật là công cụ dịch tại chỗ, không phải người tra-và-giữ trong lúc làm việc; khung casual đang mô tả sai người dùng thật |
| 6 | **Phân bố chữ/người/ngày lệch nhau dưới hai lần** giữa nhóm nhẹ nhất và nhóm nặng nhất | Không cần trần theo chữ, một mức giá phẳng là đủ; I43, I52 và phần lớn cụm hạn mức mất lý do tồn tại |
| 7 | **Tỷ lệ mua từ cửa chạm trần 50 thẻ cao hơn các cửa paywall khác** | Bức tường đó đang là nguồn doanh thu chính; I45 và I10 phải hoãn cho tới lúc có cửa bán thay thế đã chạy |
| 8 | **Độ phủ ôn (tín hiệu 11) đi xuống** trong lúc số từ đã giữ đi lên | Kho đang phình lên trong im lặng — đúng cơ chế "nợ ôn dồn" mà báo cáo này lấy làm lý do gỡ streak, chỉ khác là không hiện con số. Dừng bước 8, cân lại nạp-trả theo mục 3 |

### Điều kiện XÁC NHẬN — phần bản 1 thiếu hoàn toàn

Bản 1 có bảy điều kiện bác bỏ và **không một điều kiện xác nhận nào**: không chỗ nào nói con số nào thì coi như khung casual đã đứng, ai quyết, quyết vào ngày nào. Một kế hoạch chỉ có điều kiện bác bỏ là kế hoạch không bao giờ kết thúc — không đạt thì không rõ, đạt cũng không rõ. Ba điều kiện dưới đây là bộ tối thiểu; con số cụ thể do Product Owner và Leader MKT chốt cùng nhau **trước** lúc ship bước 3, không phải sau.

| # | Đạt là gì | Đo bằng | Ai quyết | Đọc số vào lúc nào |
|---|---|---|---|---|
| 1 | Tỷ lệ dịch thành công → giữ lại **vượt ngưỡng chốt trước** | Tín hiệu nền + chuỗi trước-sau quanh bước 3 | Product Owner + Leader MKT | Bốn tuần sau bước 3 |
| 2 | Độ phủ ôn (tín hiệu 11) **vượt ngưỡng chốt trước** và số từ đã giữ từng được hỏi lại **đi lên cùng** số từ đã giữ | Tín hiệu 11 + 12 + 13 báo cùng nhau | Product Owner | Bốn tuần sau bước 7 |
| 3 | Đường thu tiền cho nhóm casual **viết ra được một trang** và có ít nhất một cửa bán đã chạy với tỷ lệ mua đọc được | Tín hiệu 10, lấy từ nhà Apple thứ hai của eUp (iOS) và từ nhà phát hành đang đứng tên bản Android *(sửa ở bản 3)* | Product Owner + Leader MKT, phần bảng giá thì chủ sở hữu tài khoản quyết | Trước bước 8 |

**Chỗ còn thiếu, nói thẳng:** 13/13 mã P1 có cột "Đo bằng gì" nhưng **không mã nào có dải kết quả kỳ vọng**, và mười ba tín hiệu ở mục 9 đều chưa có ngưỡng. Điền dải kỳ vọng cho từng mã là việc của người thi công cộng người duyệt, làm trong một buổi, và phải làm trước bước 3 — không có dải thì mọi số đọc ra về sau đều giải thích được theo cả hai hướng.

---

## 12. Bản 2 đã đổi gì, và vì sao

Bản 1 (24/08) được đưa qua một vòng soi độc lập chạy trên chính nó, ba phase, bảy đơn vị phân tích song song, cường độ cao nhất. Kết quả: **16 lỗ hổng mức Critical, 14 mức Major, đánh giá tổng thể Flawed (3/10)**, và ba trong bảy nguyên tắc chống-suy-luận-ngược bị đánh trượt ở mức chặn trần kết luận. Bản 2 nhận phần lớn và sửa. Ghi lại đầy đủ để lần sau không mắc lại.

| # | Bản 1 sai gì | Bản 2 làm gì |
|:--:|---|---|
| 1 | Khung là tiền đề rút từ một phát ngôn của người sẽ duyệt, rồi dùng làm trục chấm điểm và lý do loại ý; việc "ba đề xuất Leader MKT đều vào P1" được trình như hội tụ độc lập | Thêm mục 1.5 (a): khai thẳng khung là tiền đề, chưa kiểm bằng số của Panji; nói rõ sự trùng khớp đó **không phải** phép kiểm chéo |
| 2 | Im lặng về việc khung casual đụng chân dung mà nguồn 21/08 đề nghị **bỏ**, và điều kiện 3 chồng với anti-persona số 1 | Thêm mục 1.5 (b): dẫn nguyên văn cả hai, nói rõ chỗ chồng và chỗ khác, kèm "điều phải đúng để khung này đứng" |
| 3 | Không có đường thu tiền cho nhóm casual; nếu khung đúng thì người dùng lý tưởng không có lý do trả tiền | Thêm mục 1.5 (c) + điều kiện xác nhận số 3: viết một trang đường thu tiền **trước** lúc tháo chỗ chặn nào |
| 4 | §0 xin duyệt bằng câu "14 mã P1 đều đảo ngược được, không đụng bảng giá" — sai với I23 và I44 | Rút I23 và I44b khỏi P1 (còn **13** mã — bản 2 ghi 12, sửa ở bản 3: I44 bị **tách**, phần I44a vẫn ở P1, nên chỉ có một mã rời đi thật), tách bảng "cam kết ra ngoài", diễn đạt lại bằng ngôn ngữ có đường lùi |
| 5 | Gỡ hết cơ chế kéo rồi chặn cứng cơ chế đẩy ⇒ kho phình lên, phần lớn từ đã giữ không bao giờ được hỏi lại — đúng cơ chế "nợ ôn dồn" mà báo cáo lấy làm lý do gỡ streak | Thêm khối "Cân bằng NẠP và TRẢ" ở mục 3, ba tín hiệu độ phủ ôn (11, 12, 13), cổng nạp-trả thành bước 3.5, và luật tháo từng cơ chế một |
| 6 | Chỉ tiêu dạng tỷ lệ "lượt ôn ngoài app" gần như chỉ đi lên được: tử số là cú bấm ngoài lịch FSRS, mẫu số bị bước 4–6 cắt trước lúc bước 7 bật tử số | X05 đổi sang **ba số đếm tuyệt đối báo cùng nhau**, cộng luật khoá định nghĩa tử-mẫu trong cửa sổ đo |
| 7 | I16 chỉ gửi vào ngày người dùng không hoạt động, và câu trả lời không vào lịch FSRS ⇒ tự tắt kênh ở đúng nhóm khớp khung, và hỏi lại từ vừa trả lời | Bỏ điều khoản ngày-im-lặng; câu trả lời vào lịch FSRS ở trọng số thấp **khác không** |
| 8 | "Chỉ hai tài sản không sao chép được" — chưa kiểm, và đã bị sao ngay trong danh mục nhà | Sửa mục 4: hạ về "hai tài sản khó sao nhất", nêu phản ví dụ, chỉ ra hai thứ thật sự khó sao (hạ tầng từ điển, nội dung theo miền nghề) đang bị xếp thấp |
| 9 | Bảng đối thủ thiếu vật thay thế phi-app; và không ai hỏi "sau mục 6 thì mặt app còn thể hiện khác biệt gì" | Thêm hai dòng vào mục 4, kèm hệ quả cho I40 |
| 10 | Bảy điều kiện bác bỏ, **không** điều kiện xác nhận; 14/14 mã P1 không có dải kết quả kỳ vọng | Thêm khối "Điều kiện XÁC NHẬN" ở mục 11 với ngưỡng, người quyết, ngày đọc số; khai thẳng chỗ còn thiếu dải kỳ vọng |
| 11 | Lời hứa "mười phút" của I13 dựa trên suy luận về cấu hình FSRS, không phải bản ghi | Thêm điều kiện chặn lớp hai: đọc cấu hình thật trước lúc in số vào nhãn |
| 12 | Chuẩn tầng bằng chứng áp bất đối xứng: I16 (T4) lên P1 làm trục chính, I42 (T4) bị cắt vì "bằng chứng yếu nhất nhóm" | Ghi thẳng ở đây: lý do giữ I16 **không phải** tầng bằng chứng mà là nó là cơ chế duy nhất thoả điều kiện 5 ở dạng cứng. I42 bị cắt vì tranh cùng suất thông báo, không vì T4. Hai lý do đó phải nói bằng cùng một chuẩn |
| 13 | X07 dẫn sai lý do hoãn nhóm Đài Loan rồi tuyên "hết hiệu lực" | Sửa cuối mục 1: nguồn xếp **loại tạm** với bốn hạng mục vá; khung casual chỉ làm bay một hạng mục, ba hạng mục còn nguyên |
| 14 | Không tính tổng khối lượng engineering, không tính opportunity cost, gộp mục 6 vào cùng gói duyệt với Tầng 0 | Thêm ba lưu ý về khối lượng và thứ tự ở cuối mục 10 |
| 15 | X06 rút ngôn ngữ trong app nhưng giữ listing một tháng | Sửa: rút cả hai cùng lúc, đọc số lượt tải theo storefront trước lúc rút |

**Hai điểm bản 2 không nhận:**

- Vòng soi cho rằng rào cản gốc là **phân phối** (app 12 ngày tuổi, không kênh, không ngân sách, hai tên sản phẩm, không quyền tài khoản) chứ không phải nhãn nút, và coi việc báo cáo tự gạch marketing ra khỏi phạm vi là một lỗ hổng. Phạm vi này do yêu cầu đặt ra: câu hỏi là ý tưởng sản phẩm. Nó đứng lại đây như **một dữ kiện phải đọc cùng**, không phải một lỗi của báo cáo: mọi mã trong đây chỉ đổi được tỷ lệ trên tệp người dùng đang có, và tệp đó hiện gần bằng không.
- Vòng soi ghi "34 ý bốc hơi giữa 89 và 55 mà sổ loại chỉ ghi 14". Con số 89 là ý **thô** từ bảy lăng kính chạy độc lập, phần lớn trùng cơ chế và được gộp lại chứ không bị loại — sổ loại ở mục 7 chỉ ghi ý bị **giết sau phản biện**. Cách viết ở bản 1 chưa phân biệt hai việc đó; bản 2 ghi rõ ở dòng "Cách dựng" đầu file.

---

## 12.1 Bản 3 đã đổi gì — bảy chỗ chính bản 2 còn sai

Bản 2 được soi lại ngày 24/08 trên chính nó, đối chiếu ra ngoài file (gọi thẳng App Store Connect, quét ba kho báo cáo Play, đếm lại các bảng). Bảy chỗ dưới đây là lỗi của **bản 2**, không phải lỗi bản 1 còn sót.

Ba chỗ đầu là một loại lỗi: **mục 12 khai "đã sửa" nhưng chỗ cần sửa vẫn nguyên văn bản 1** — người đọc bảng thay đổi sẽ tin là xong.

| # | Bản 2 sai gì | Bản 3 làm gì |
|:--:|---|---|
| 1 | Mục 12 dòng 15 khai X06 đã đổi thành "rút cả trong app và listing cùng lúc", nhưng **bảng mục 6 vẫn ghi "giữ listing một tháng"** — sửa chỉ nằm ở mục 10 | Viết lại dòng X06 ở mục 6 cho khớp: đọc số theo storefront trước, rồi rút cả hai cùng một lần |
| 2 | Mục 12 dòng 6 khai X05 đã bỏ chỉ tiêu dạng tỷ lệ "lượt ôn ngoài app" vì nó tăng được bằng đường mẫu số sụp, nhưng **mục 9 tín hiệu số 4 vẫn đúng chỉ tiêu đó**, và mục 10 bước 7 còn trỏ về nó | Tín hiệu 4 đổi thành ba số đếm tuyệt đối báo cùng nhau; sửa cả câu trỏ ở bước 7 |
| 3 | **Đếm sai số mã P1: ghi 12, bảng có 13.** Bản 2 trừ hai lần cho một lần rút thật — I23 rời hẳn, còn I44 chỉ bị **tách**, phần I44a vẫn ở P1. Con số 12 xuất hiện ở câu xin duyệt (§0), ở câu tự kiểm "12/12 mã P1" (§11), ở lưu ý khối lượng (§10) và ở mục 12 | Sửa cả bốn chỗ thành 13, và ghi rõ nguyên nhân đếm sai để không lặp |
| 4 | **I10 không có dòng nào trong cả ba bảng ưu tiên**, dù mục 13 nói nó thay đề xuất "deck sẵn" của Leader MKT, mục 10 xếp nó ở bước 8, và ghi chú cuối mục 10 gọi nó là ý có tác dụng lớn nhất lên tỷ lệ giữ lại | Thêm I10 vào P2 ngay sau I45 (bước 8, phụ thuộc I45 chốt trước) — P2 thành 17 mã |
| 5 | Tiêu đề mục 4 vẫn ghi "**bốn** kết luận" sau khi bản 2 thêm hai dòng vào bảng | Đổi thành sáu kết luận |
| 6 | Bảng điều kiện bác bỏ ở mục 11 đánh số **1, 2, 8, 3, 4, 5, 6, 7** — điều kiện mới của bản 2 chèn vào giữa mà giữ số 8 | Chuyển dòng 8 xuống cuối bảng. Giữ nguyên số của mọi dòng để các câu trỏ chéo (§1.5 trỏ "điều kiện bác bỏ số 3") không lệch |
| 7 | Lưu ý khối lượng ghi "gần năm mươi hạng mục" cho một phép cộng ra 42 | Ghi con số thật: 43 hạng mục (6 + 13 + 17 + 7) |

**Và một tiền đề bị lật, không phải lỗi đếm.** Cả bản 1 và bản 2 chép từ báo cáo nhận diện 21/08 rằng app đứng tên nhà phát hành ngoài eUp nên Marketing không có quyền đọc số. Kiểm lại trực tiếp: **iOS nằm trong nhà Apple thứ hai của eUp**, cùng nhà với HeyWrite — chính codebase Panji được dựng lại từ đó. Báo cáo 21/08 tra danh mục khi repo mới nối **một** nhà Apple; hai nhà còn lại được nối ngày 22/08, một ngày sau. Đã sửa ở §0, mục 3 (I23), mục 9, mục 11 và mục 13. Ba điều cần nói cho đúng mức:

1. **Không kết luận nào của báo cáo này được nâng tầng bằng chứng nhờ việc đó.** Cỡ mẫu không đổi: 0 đánh giá, 10+ lượt tải. Phần duy nhất đọc được ngay (đánh giá iOS) bằng 0.
2. **Chặn thật đã đổi tên, không mất đi:** iOS thiếu quyền analytics **trên chìa khoá**, bản Android chưa nối kho báo cáo. Cả hai là việc trong nhà, khác hẳn "đàm phán với chủ sở hữu ngoài công ty".
3. **Bài học về dạng phát biểu:** cả ba báo cáo đều đứng trên một câu phủ định — "app không có trong danh mục eUp" — rút từ một danh mục chưa đầy đủ. Câu dạng "không có trong tài khoản/danh mục X" phải kèm **X gồm những gì và đã đủ chưa**, nếu không nó là một phủ định chưa chứng minh.

---

## 13. Note

- **Toàn bộ báo cáo này là ý tưởng và ưu tiên, không phải kết quả đo.** App có 0 đánh giá, 10+ lượt tải, Firebase chưa nối BigQuery, registry analytics 164 dòng không có param nước/thị trường/trình độ/loại người dùng. Không một ý tưởng nào trong đây được nghiệm thu bằng số của Panji; mọi ý đều kèm điều kiện bác bỏ và trường dữ liệu cần để đọc nó.
- **Tầng bằng chứng đã được hạ lại ở 11 ý** qua các vòng soi. Bốn kiểu gán nhãn sai đã sửa: dùng painpoint ở §5.2 báo cáo nhận diện làm T2 dù chính mục đó mở đầu bằng cảnh báo toàn bộ ở mức giả định; gán câu đòi dịch lúc không có wifi cho một bộ đệm chỉ giữ từ ĐÃ tra; gán câu "tra thì đứt nhịp đọc" cho cơ chế che nghĩa, tức ngược hẳn việc người ta đòi; phủ nhãn T1 lên mệnh đề thiết kế trong khi T1 chỉ đỡ được trạng thái sản phẩm và danh sách lỗi.
- **Mọi câu nguyên văn của người thật trong báo cáo này là của app CÙNG PHÂN KHÚC, không phải của Panji.** Chúng hợp lệ để xác nhận nhu cầu của phân khúc, không hợp lệ để xác nhận sản phẩm này có khớp hay không.
- **Bản "Panji User" 22/08 đọc được nhảy từ mục 6 sang mục 9** — mục 7 và 8 (chi tiết "bốn rào cản" và phần đo lường) không có trong tab đọc được, và báo cáo này không suy đoán nội dung hai mục đó. Bốn rào cản đầu vòng lặp được nhận diện lại từ đầu qua bảy lăng kính; kết quả trùng cả ba đề xuất Leader MKT đã nêu (màn home · nút Save · deck sẵn) cộng một rào cản thứ tư mà cả bảy lăng kính đều chỉ ra: hạn mức và trần thẻ chặn đúng nhịp một-từ-nhiều-lần.
- **Đề xuất "Your First Deck" của Leader MKT được xử lý theo hướng khác chứ không bỏ:** vòng soi độ khớp khung chỉ ra rằng một deck soạn sẵn cho người đã có trình độ phần lớn là từ họ biết, và nó ăn hết trần 50 thẻ với một bộ thẻ duy nhất ngay phút đầu — biến món quà đầu tiên thành cái khoá. Thay bằng I10 (khay giữ mặc định — kho từ tự đầy lên từ chính lượt tra) cộng I40 (khay đó đứng ở mặt tiền, có sẵn một dòng cho người chưa giữ từ nào). Cùng mục tiêu giảm step, không đưa từ của người khác vào kho của họ.
- **Việc nằm ngoài tầm quyết của Marketing — đã đo lại ngày 24/08, danh sách co lại.** Bản 1–2 chép từ báo cáo nhận diện §8.2 rằng app đứng tên nhà phát hành ngoài eUp nên cả ba việc (quyền truy cập số liệu · quyền quyết listing/giá · tạo mã hàng) đều ngoài tầm. Đo lại: **iOS nằm trong nhà Apple thứ hai của eUp**, nên phần *quyền truy cập* là việc trong nhà — thông tin app + listing + đánh giá đã đọc được, chỉ còn xin cấp quyền analytics cho chìa khoá; bản Android thì cần nối kho báo cáo của nhà phát hành đang đứng tên nó. Hai việc **vẫn ngoài tầm quyết**: bảng giá và việc tạo mã hàng trong hai gian hàng, cộng câu chưa có chủ là *ai quyết listing/giá*. Mọi ý tưởng đụng hai việc còn lại vẫn giữ dạng đề xuất gửi chủ sở hữu, hoặc cắt xuống phần chỉ thay đổi trong app.
- **Rủi ro chồng lấn danh mục eUp đã ghi ở ba chỗ:** offline là điểm mạnh sẵn của Mazii (I04) · học gốc chữ Hán đã có app riêng Mazii: Japanese Kanji Study (I41) · bộ từ theo cấp và theo chủ đề đã có ở Migii và Todaii Super (I53, I39 nhóm mồi). Ba ý này đã bị cắt hoặc đổi hình để không lấy người dùng của app trong nhà.
