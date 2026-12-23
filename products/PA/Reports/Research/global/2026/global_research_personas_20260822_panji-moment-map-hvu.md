# Panji — Khoảnh khắc mở app, chân dung khách hàng, và ai là người dùng giá trị cao

> **Report Date:** 22/08/2026 · **Period:** bản đang bán 2.10.4 (21/08/2026)
> **Scope:** Góc nhìn **người dùng**, không góc nhìn sản phẩm. Trả lời 3 câu: (1) trong những trường hợp nào người ta mở Panji — bản đồ khoảnh khắc; (2) khách hàng là ai; (3) Panji có giá trị nhất với ai, và làm sao nhận ra người đó trong dữ liệu.
> **Nguồn:** (1) [Chân dung người dùng 21/08](global_research_personas_20260821_bamii-panji-persona.md) — nền bằng chứng người thật: VOZ, PTT NIHONGO, khảo sát Tokyo Tsunagari 2022, ISA 2025, LINE WORKS 2023, luận văn NTNU 2024, ~1.000 review store của app cùng phân khúc; (2) [Bản đồ sản phẩm & công nghệ 22/08](global_research_all_20260822_panji-product-tech-deepdive.md) — cửa vào thật và bức tường tiền thật; (3) **`knowledge-base/product/feature-gating.md`** — bảng gate của Mazii (cập nhật 24/04/2026), dùng để so bậc miễn phí giữa hai sản phẩm cùng nhà; (4) mô tả + release notes bản đang bán trên hai store, kiểm 22/08.
> **Sản phẩm:** Panji / Bamii (PA)
> **Phân tích bởi:** Claude
> **Đã qua phản biện (The Evil):** 5 góc độc lập, 35 phát hiện, chấm 3/10 ở bản đầu. **Bản này là bản 2, đã sửa** — danh mục sửa ở §11.
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Quan hệ với bản 21/08:** bản đó trả lời *"ai là người dùng"*. Bản này thêm ba thứ bản đó không có: **bản đồ khoảnh khắc** (§2), **so bậc miễn phí với sản phẩm cùng nhà** (§5), **định nghĩa HVU kèm cách nhận ra trong dữ liệu** (§6, §7).

---

## 0. Chốt (đọc 90 giây)

1. **Panji không phải app người ta chủ động mở. Nó là app người ta mở vì đang dở việc khác.** Gần như mọi khoảnh khắc mở app đều bắt đầu bằng *"tôi đang đọc / đang đứng trước / vừa nhận được một thứ tôi không hiểu"*. Chỉ một khoảnh khắc là do app tự tạo ra — lúc nó nhắc ôn.
2. **Phát hiện quan trọng nhất, phải xử trước mọi kế hoạch: bậc miễn phí của Panji đang chặt hơn hẳn Mazii ở đúng phần Panji nói mình giỏi.** Mazii cho **tra không giới hạn · sổ tay 500 từ · 3 lượt chụp ảnh dịch mỗi ngày**; Panji cho **20 lượt dịch/ngày (thực tế ~6-7 câu) · 50 thẻ / 1 bộ · 0 lượt chụp ảnh**. Cùng thị trường, cùng tiếng Việt, cùng gian hàng. ⇒ Người muốn đúng vòng lặp của Panji đụng tường ở thẻ thứ 51, và **được 500 từ miễn phí ở app bên cạnh**. Đây là bài toán **đóng gói giá**, không phải bài toán truyền thông (§5).
3. **Chỗ Panji thật sự hơn Mazii ở bậc miễn phí là phần ÔN, không phải phần TRA.** Mazii khoá ôn flashcard và luyện tập; Panji cho miễn phí cả 4 chế độ ôn + nghe rảnh tay. ⇒ Câu chuyện bán phải đứng ở **"ôn miễn phí"**, không đứng ở "tra tiện".
4. **Khoảnh khắc đông nhất và khoảnh khắc đau nhất là hai khoảnh khắc khác nhau, và đều không phải khoảnh khắc thu nạp.** Đông nhất: *đang đọc dở, gặp chữ lạ*. Đau nhất: *nhận một tờ giấy quan trọng*. Nhưng cả hai xảy ra khi người dùng **đang tránh bị ngắt mạch** hoặc **đang lo** — trạng thái ít bấm quảng cáo nhất. Chúng là khoảnh khắc **giữ người**, không phải khoảnh khắc **mua người** (§2.2).
5. **Bằng chứng mạnh nhất của nhóm ở Nhật chỉ vào PHIÊN ÂM, không vào DỊCH.** Khảo sát Tokyo Tsunagari 2022: thứ giúp dễ đọc nhất là *"có phiên âm trên chữ Hán"* — **84,4% toàn mẫu**. Và Panji **đã cho phiên âm phủ cả bài miễn phí** trong chế độ Đọc. Cái thiếu chỉ là **đường đưa một tờ giấy đã chụp vào chế độ Đọc** (§8.1).
6. **Khoảnh khắc "aha" không cố định ở "hôm sau".** Cỗ máy ôn tập có bước học 1 phút rồi 10 phút, nên thẻ vừa lưu **có thể quay lại ngay trong cùng phiên**. Aha là *"cái từ tôi vừa lưu quay lại và tôi vẫn nhớ"* — có thể trong 10 phút, có thể hôm sau. Đây là **suy luận từ cơ chế, chưa có bằng chứng người dùng** (§3).
7. **Người dùng giá trị cao nhất = người đã tự làm việc mà Panji định làm hộ**: từng nuôi sổ tay, từng dí Excel, từng dựng thẻ Anki **rồi bỏ vì mệt**. Nhưng phải nói rõ giới hạn: bằng chứng cho nhóm này đến từ **diễn đàn người tự học** — nơi người ta vốn hay kể chuyện công cụ. **Không có con số quy mô nào cho nhóm này trong toàn bộ tập bằng chứng** (§6.2).
8. **Phép thử em đề xuất ở bản đầu gần như không thể thất bại** — so người đã lưu thẻ với người không lưu là so hai nhóm tự chọn, cả hai đều là hệ quả của cùng một thứ không đo được (động lực). Bản này thay bằng phép thử can thiệp, và bằng một **phép thử proxy chạy được ngay trên dữ liệu Mazii của chính nhà** (§7.3).
9. **Hai khoảng trống em tìm ra nhưng bản đầu không dùng: M4 (chuẩn bị trước khi phải đối mặt) và M7 (tay bận, tai rảnh).** Bản này dựng đề xuất quanh chúng (§8.2, §8.3) — nhưng nói rõ: câu "không đối thủ nào phục vụ" là **chưa kiểm**.

---

## 1. Nói lại vòng lặp bằng ngôn ngữ người dùng

Bỏ hết tên tính năng, đây là điều người dùng thực sự trải qua:

> Tôi đang đọc một thứ bằng tiếng Nhật. Có một chữ tôi không hiểu.
> Tôi đưa nó vào Panji — gõ, dán, chụp, hoặc nói.
> Tôi hiểu ngay. Xong việc.
> **Nhưng có một nút nhỏ ở đó nói: giữ lại từ này.** Tôi bấm. Mất một giây, không phải gõ gì.
> Rồi nó quay lại — mười phút sau, hoặc hôm sau. Tôi vẫn nhớ.
> Ba ngày sau nó quay lại lần nữa. Vẫn nhớ.
> Rồi tôi gặp lại nó ngoài đời — và lần này tôi không cần tra.

Ba câu đầu là **giá trị của một trình dịch**. Câu thứ tư là **lời mời**. Từ câu thứ năm mới là Panji.

> **Điều đó có nghĩa:** mọi thứ Panji khác biệt đều nằm **sau** một hành động mà người dùng chưa có lý do gì để làm ở lần đầu. Bài toán gói trong một câu: **làm sao để người ta bấm cái nút "giữ lại" ở lần dịch đầu tiên, rồi ở lại đủ lâu để thấy nó quay về.**

---

## 2. Bản đồ khoảnh khắc

> ⚠️ **Đọc hai cột "Tần suất" và "Cường độ" như ước lượng của người viết, không phải số đo.** Chúng dựng từ cửa vào thật của app × lời người thật của phân khúc × bối cảnh sống từng nhóm. **App này chưa có dữ liệu hành vi**, và trường "nguồn nhập" chưa được ghi lại nên chưa biết khoảnh khắc nào đang thực sự xảy ra. Cột "Panji có sẵn" thì lấy theo bản đang bán — đó là phần có căn cứ.

| # | Khoảnh khắc | Trong đầu người dùng nghe như | Tần suất *(ước lượng)* | Cường độ *(ước lượng)* | Panji có sẵn | Ai đang chiếm chỗ |
|---|---|---|---|---|---|---|
| **M1** | **Đang đọc dở, gặp chữ lạ** — manga, truyện, webtoon, lyrics, bài báo, tin nhắn | *"Chữ này quen quen mà không nhớ nghĩa. Tra thì đứt mạch đọc, không tra thì đọc không hiểu."* | Rất cao | Trung | ✅ Trọn vẹn ở phần cơ chế · ⚠️ bậc miễn phí chặt hơn Mazii (§5) | **Mazii / Hanzii (cùng nhà)** · sổ tay · Excel · Anki · và **việc bỏ qua luôn** |
| **M2** | **Muốn giữ lại cái vừa hiểu** | *"Từ này hay đấy. Nhưng mở Anki lên soạn thẻ thì thôi khỏi."* | Đi kèm M1 | Cao — chỗ quyết định | ✅ Đúng lõi · ⚠️ trần 50 thẻ | Sổ tay Mazii (500 từ miễn phí) · ma sát Anki |
| **M3** | **Nhận một tờ giấy quan trọng** — thư của quận, giấy bảo hiểm, hợp đồng, bảng phân ca | *"Cái này liên quan đến tiền/visa/sức khoẻ của tôi. Tôi không được đoán."* | Thấp, **theo đợt** | Cao nhất | ⚠️ **Bị chặn** — chụp ảnh khoá 100%, mà giấy thì không gõ lại được | Nhờ người biết tiếng · tổng đài tiếng Việt · **và đoán** |
| **M4** | **Chuẩn bị trước khi phải đối mặt** — đọc trước thư trước khi đến quận, đọc trước tài liệu trước khi họp | *"Mai đi làm thủ tục. Tối nay đọc trước cho khỏi đứng đó ngơ ngác."* | Thấp | Cao | ✅ Dán cả bài · **phiên âm phủ cả bài (miễn phí)** · nghe cả đoạn | **Chưa kiểm** — chưa quét đối thủ cho nhóm hỗ trợ giấy tờ |
| **M5** | **Đứng trước một tấm biển / thực đơn / nhãn hàng** | *"Cái này là món gì? Có thịt lợn không?"* | Cao khi mới sang / du lịch · rất thấp khi ở VN | Trung | ⚠️ Chụp ảnh khoá Premium; camera trực tiếp tài liệu tự mâu thuẫn về gate | **Google Dịch/Lens + dịch dựng sẵn trong máy** |
| **M6** | **5 phút chết** — xếp hàng, trên tàu, chờ cơm, trước khi ngủ | *"Rảnh. Có gì học nhanh không?"* | Hàng ngày **nếu** thói quen đã hình thành | Thấp | ✅ Nhắc lịch + dải "N thẻ tới hạn" | Mạng xã hội |
| **M7** | **Tay bận, tai rảnh** — lái xe, đi bộ, gym, rửa bát | *"Không rảnh tay, nhưng đầu vẫn rảnh."* | Tuỳ lối sống — cao với người đi làm | Thấp | ✅ Nghe rảnh tay (miễn phí) · **và Mazii khoá phần ôn** | **Chưa kiểm** ngoài nhóm từ điển |
| **M8** | **Sát kỳ thi** — JLPT, HSK, TOCFL | *"Còn 3 tuần. Phải cày."* | Theo mùa, dồn cục | Cao | ⚠️ Không có bộ thẻ theo cấp làm điểm vào; Mazii có 15 đề miễn phí | App luyện đề, gồm app cùng nhà |
| **M9** | **Nghe được một câu, không thấy chữ** | *"Nó vừa nói gì?"* | Trung | Trung | 🟡 Nói để dịch, nhưng nghe không rõ thì nói lại không nổi | **Chưa kiểm** |
| **M10** | **Người mới sang, tuần đầu** | *"Tôi vừa hạ cánh và tôi không đọc được gì cả."* | Một lần, cường độ rất cao | Cao nhất | 🟡 Đúng nhu cầu nhưng **app cần mạng**, và giấy tờ thì gặp M3 | Người đi trước, hội nhóm đồng hương |

### 2.1 Ba điều rút ra

- **M1 + M2 là xương sống về mặt sản phẩm.** Đây là cặp khoảnh khắc lặp lại hàng ngày và cơ chế của Panji khớp trọn. Nhưng đúng ở cặp này, **bậc miễn phí của Panji chặt hơn app cùng nhà** — nên nó chưa phải nơi để đứng bán (§5).
- **M3 + M4 là nơi có lòng tin.** Cường độ cảm xúc cao nhất. Nhưng **M3 đang bị chặn ở cửa vào**, còn **M4 thì Panji đã có sẵn thứ cần và đang miễn phí** — đó là chênh lệch đáng khai thác nhất trong cả bản đồ.
- **M5 và M8 là hai cái bẫy.** M5 trông giống nhu cầu lớn (và đúng là thứ mô tả store đang bán) nhưng là khoảnh khắc *hiểu rồi đi*, đang bị hai thứ miễn phí sẵn trong máy chiếm. M8 nguy hiểm hơn: app có nhãn cấp độ + hệ Level + danh hiệu khoa bảng nên người sát kỳ thi sẽ **tưởng** đây là app luyện thi, tải về, không thấy bộ đề, rời đi kèm một đánh giá thấp.

### 2.2 Khoảnh khắc giữ người ≠ khoảnh khắc mua người

Đây là chỗ bản đầu của báo cáo này sai, cần nói rõ:

**M1 là khoảnh khắc người dùng đang cố không bị ngắt mạch.** M3 là khoảnh khắc người ta đang lo. Cả hai là trạng thái **ít bấm quảng cáo nhất trong ngày**. Không có cơ chế nào nối *"đặt nội dung ở M1"* với *"thu được người dùng"*.

⇒ **Tách hai loại khoảnh khắc:**
- **Khoảnh khắc giữ người** (M1, M2, M3, M6): thiết kế **trong sản phẩm** — nút, nudge, nhắc lịch, gỡ tường.
- **Khoảnh khắc mua người**: là lúc người ta **đang tìm giải pháp**, không phải lúc đang gặp vấn đề — tức lúc họ hỏi trong hội nhóm, lúc họ tìm trên store, lúc họ xem một video ai đó kể cách học. Bằng chứng đã có: người nước ngoài ở Nhật lấy thông tin qua mạng xã hội **78,7%** (Facebook 33,3%, YouTube 16,1%, TikTok 13,5%) — **không phải qua tìm kiếm trên store**.

### 2.3 Những lúc người ta sẽ **không** mở Panji

| Khoảnh khắc | Vì sao Panji không có chỗ |
|---|---|
| Cần dịch cả tài liệu công việc để làm việc | Việc đó làm trên máy tính, bằng công cụ khác |
| *"Câu này ngữ pháp gì?"* | Trợ lý AI trả lời tốt hơn, dài hơn, miễn phí. Đã có tiền lệ người dùng trong hệ eUp nói thẳng là chuyển sang dùng trợ lý AI thay app từ điển |
| **Mất mạng** | Phần **dịch và tra nghĩa** cần mạng. Phần **ôn thẻ đã lưu vẫn chạy** — nên mất mạng là mất *cửa vào*, không mất *vòng ôn* |
| Đã "đủ dùng" | ISA 2025: lý do không học nhiều nhất là *"đã biết tiếng Nhật nên không cần học"* — 32,9% (mẫu: người nước ngoài ở Nhật) |
| Cần người thật giải quyết giúp | Khi bí thật, ~44,5% dẫn theo người biết tiếng đi cùng |

---

## 3. Khoảnh khắc "aha"

**Aha của Panji không phải "app dịch đúng"** — dịch đúng là kỳ vọng tối thiểu, và có ba thứ miễn phí làm được rồi.

**Aha là:** *cái từ tôi vừa lưu quay lại, và tôi nhận ra tôi vẫn nhớ nó.*

Cỗ máy ôn tập có **bước học 1 phút rồi 10 phút**, nên thẻ vừa lưu **có thể quay lại ngay trong cùng phiên** — không nhất thiết chờ hôm sau. Nghĩa là có **hai đường tới aha**:

```
Đường nhanh:  lưu thẻ → ôn ngay trong phiên → thẻ quay lại sau ~10 phút → "à, ra thế"
Đường chậm:   lưu thẻ → hết phiên → nhắc lịch hôm sau → ôn → "à, ra thế"
```

**Đường nhanh chưa được sản phẩm dẫn dắt.** Lưu thẻ xong, ứng dụng hiện dải *"Ôn ngay để nhớ lâu hơn"* dẫn qua thẻ Ôn tập — nhưng tài liệu ghi rõ nó **chỉ chuyển thẻ, chưa tự mở phiên ôn với đúng từ vừa lưu**. Đây là khoảng cách rẻ nhất giữa "đã lưu" và "đã cảm được giá trị".

> **Đây là suy luận từ cơ chế, chưa có bằng chứng người dùng.** Không có dữ liệu nào của app này nói aha xảy ra ở đâu. Nó là **giả thuyết ưu tiên để đi kiểm**, không phải căn cứ để chốt chỉ số Bắc Đẩu.

**Hai hệ quả cho nội dung:** kể aha đừng kể tính năng — thay *"nhắc lại ngắt quãng"* bằng *"cái từ bạn vừa tra, mười phút sau nó hỏi lại bạn"*. Và lưu ý một lỗi đang chặn đúng chỗ này: theo sổ kiểm 19/08, **ôn xong phiên đầu tiên không nhận được huy hiệu** — phần thưởng lần-đầu bị hỏng. (Nguồn là sổ kiểm, **chưa xác nhận còn lỗi trên bản 2.10.4 đang bán**.)

---

## 4. Khách hàng là ai — bốn chân dung

> **Về độ tin cậy:** tên riêng và chi tiết đời sống là **minh hoạ**, do người viết đặt. **Lời trong ngoặc kép là lời người thật**, nguồn ở bản 21/08 — và đó là người dùng **app cùng phân khúc**, không phải app này (app này 0 đánh giá). Con số đều kèm nguồn và mẫu. Đừng dùng tên/tuổi để định cỡ thị trường, và **đừng cộng dồn quy mô các nhóm** (ba chân dung ở Nhật là một người ở ba chặng visa).

### 4.1 "Người nuôi sổ tay" — tự học ở Việt Nam, học bằng nội dung của chính mình

*(minh hoạ)* Đọc manga raw trước khi ngủ. Xem anime không sub. Có quyển sổ chép từ viết ba chục trang rồi bỏ. Tải Anki, dựng hai chục thẻ rồi bỏ. Đang tự ôn JLPT.

- **Khoảnh khắc:** M1 (mỗi tối) · M2 · M6 · M8 (theo mùa)
- **Điều họ nói:** *"nhìn mặt chữ toàn thấy mấy chữ quen quen nhưng không thể nhớ nghĩa của nó là gì"* · *"học trước quên sau"*
- **Vì sao họ bỏ công cụ cũ:** theo lời tự thuật, họ bỏ ở **bước tạo thẻ** chứ không mất niềm tin vào việc ôn — *"dùng anki trên đt để học nma cầu kì quá nên bỏ"* · *"ngồi làm bộ thẻ cũng ngán vcđ"* · một người tính học một từ mất 2 phút nhưng soạn thẻ *"mất 5 phút là ít"*. **Đây là lý do tự khai, không phải nguyên nhân đã kiểm** — và §10 có một phản chứng cần đọc kèm: cùng phân khúc còn kể chuyện **nợ ôn dồn** (một người tồn 1.200 thẻ sau một tháng nghỉ), tức có ít nhất hai chỗ rơi, và Panji chỉ cắt một.
- **Câu họ tự viết ra, từ 2020, lặp lại 2024:** *"Các bác có cách nào tra từ điển và add nhanh một từ vào anki khi đang đọc báo ko ạ? ... phải đọc, tra từ, chọn nghĩa rồi copy từng tí một vô anki"*
- **Panji phục vụ họ:** ✅ cơ chế trọn vẹn — nhưng ⚠️ **bậc miễn phí kém hơn Mazii ở đúng phần tra và lưu** (§5)
- **Đối thủ thật:** quyển sổ · Excel · ma sát Anki · **và Mazii**
- **Cảnh báo về "lưu hàng loạt cả bài":** tính năng này tự sản xuất đúng cơ chế đã giết công cụ cũ — lưu 30 từ một lượt thì mai có 30 thẻ tới hạn. Cắt ma sát *tạo* thẻ rồi dựng lại ma sát *nợ* ôn.

### 4.2 "Người phải đọc thứ quan trọng" — người Việt đang sống ở Nhật

- **Khoảnh khắc:** M3 (đau nhất) · M4 · M10 · M7
- **Bằng chứng, kèm mẫu:** khảo sát Tokyo Tsunagari 2022 — thứ giúp dễ đọc nhất là **"có phiên âm trên chữ Hán" 84,4% toàn mẫu**, cao nhất trong tám lựa chọn; nỗi khó số 1 khi đọc là "từ có chữ Hán khó" 77,6%. Riêng **nhóm trả lời bằng tiếng Việt (n=25)** có nhu cầu tiếng-Nhật-dễ 96,0% — **mẫu nhỏ, đừng dùng con số này như đại diện cho nhóm**; con số dùng được là 84,4% toàn mẫu.
- **Điều họ nói:** *"đọc được tờ rơi và hiểu đúng giấy tờ thủ tục là ước mơ lớn nhất"*
- **Panji phục vụ họ:** 🟡 ngôn ngữ đủ, hở ba chỗ thuộc **hoàn cảnh**: không chạy khi mất mạng (phần cửa vào) · **chụp ảnh khoá tuyệt đối** trong khi giấy tờ không gõ lại được · không có bộ từ hành chính và không tóm tắt "việc cần làm — hạn chót"
- **Điều chỉnh về ý định:** tài liệu nội bộ xếp nhóm lao động là lõi vì đông nhất. Bằng chứng đẩy trọng tâm về **du học sinh trường tiếng/senmon và nhân viên văn phòng** — một nghiên cứu phỏng vấn 20 thực tập sinh Việt thấy *"hầu hết trả lời gần như không gặp bất tiện/khó khăn nào do tiếng Nhật"*, các ca khó do phiên dịch nghiệp đoàn xử lý. (Nghiên cứu 2015, mẫu nhỏ — buộc kiểm lại, chưa đủ kết luận.)
- **Chỗ trống thật:** không phải cứu hộ tại chỗ (đã có người chiếm), mà là **chuẩn bị** (M4) và **tiêu hoá**

### 4.3 "Người đi lộ trình phồn thể" — người Việt ở Đài Loan

- **Khoảnh khắc:** M1 · M8 (TOCFL) · M3
- **Điều họ nói:** *"Tra từ phồn thể mà cứ ra giản thể, đóng tiền mà trải nhiệm chán thực sự"* · *"cho thêm phần chú âm vào khi tra cứu từ đi ak, **để học cách viết tiếng trung bằng bàn phím** lun"* ⇒ họ cần **chú âm để GÕ**, không chỉ để đọc âm
- **Panji phục vụ họ:** 🟡 hở đúng phần "chuẩn Đài": chưa khoá phồn thể xuyên suốt · chưa có chú âm · gắn nhãn cấp độ theo HSK thay vì TOCFL (người dùng trừng phạt nhãn lệch: *"Ghi tocfl mà toàn giản thể"*) · giọng đọc cố định theo giọng đại lục
- **Kết luận vận hành:** **hoãn tới 30/11/2026** — tới mốc đó chưa vá xong bốn thứ trên thì đưa lại ra quyết định, không để trạng thái "loại tạm" tự gia hạn vô hạn

### 4.4 "Chữ tôi đọc được, âm thì không" — người Đài học tiếng Nhật

- **Khoảnh khắc:** M1 · M9
- **Điều họ nói:** *"nhảy ra tra từ điển thì đứt nhịp đọc, mà bỏ qua thì lại không học được gì"* · *"khi chữ Hán thì nhận ra hết nhưng đều không biết đọc"*
- **Panji mô tả sai việc của họ:** với người đọc được chữ Hán, việc cần làm **không phải nghĩa mà là âm đọc**. Toàn bộ cách đóng khung "dịch" trên store là cách nói của người dùng tiếng Việt/Anh.

### 4.5 Ai chưa nên nhắm

| Nhóm | Dấu hiệu | Vì sao |
|---|---|---|
| **Người dịch một lần rồi đi** | Một phiên, một lượt dịch, không quay lại 30 ngày | M5 đã có chủ; nhóm này luôn thất vọng vì app cần mạng |
| **Người sát kỳ thi cần bộ đề sẵn** | Tải trong mùa thi, tìm mục "đề thi" rồi rời đi | Panji không có bộ thẻ theo cấp làm điểm vào — **nhưng xem §8.4, kỳ thi vẫn là cái neo, chỉ không được hứa là app luyện đề** |
| **Người cần dịch tài liệu để làm việc** | Dán đoạn rất dài, không lưu từ nào | Việc của máy tính |
| **Người đi lộ trình phồn thể** *(hoãn có ngày)* | Gian hàng Đài/Hồng Kông | Hoãn tới 30/11/2026, xem §4.3 |

> **Một nhãn em đã rút khỏi bản đầu:** *"người đã đủ dùng"*. Bản đầu gán nhãn này rồi suy ra một luật đo (*"không tính vào mẫu số giữ chân"*). Sai hai lần: dấu hiệu nhận nhãn (*lượt dịch giảm 3 tuần trong khi số phiên không giảm*) **mô tả đúng cả người đang bị tường tiền chặn**, nên loại họ khỏi mẫu số là **xoá đúng dấu vết của bức tường**; và con số 32,9% đến từ mẫu người nước ngoài ở Nhật, không áp cho toàn app được.

---

## 5. Việc phải xử trước mọi kế hoạch — bậc miễn phí so với sản phẩm cùng nhà

Cùng một người dùng (người Việt tự học, tra từ → lưu → ôn), cùng gian hàng Việt Nam, cùng tiếng Việt:

| | **Mazii — bậc miễn phí** | **Panji — bậc miễn phí** |
|---|---|---|
| Tra cứu văn bản | **không giới hạn** | **20 lượt/ngày** (thực tế ~6-7 câu vì bộ đếm tăng theo nhịp gõ) |
| Chụp ảnh dịch | **3 lần/ngày** | **0 — khoá tuyệt đối** |
| Số từ trong sổ tay | **500 từ** | **50 thẻ, 1 bộ** |
| Luyện đọc bài | 3 lượt/ngày | Vào đọc miễn phí; dịch cả đoạn / nghe cả đoạn khoá |
| **Ôn flashcard** | **khoá** | **miễn phí** |
| **Luyện tập (quiz/test/nói)** | **khoá** | **miễn phí — 4 chế độ + nghe rảnh tay** |
| Bộ đề JLPT | 15 đề | không có |

*(Nguồn Mazii: `knowledge-base/product/feature-gating.md`, cập nhật 24/04/2026 — cần xác nhận còn hiệu lực. Hanzii **chưa kiểm**.)*

**Ba kết luận:**

1. **Bậc miễn phí của Panji đang đặt ngược so với luận điểm của chính nó.** Luận điểm là *"cắt ma sát giữa tra và ôn"*. Nhưng bậc miễn phí **thắt đúng phần tra-và-lưu** (nơi Mazii rộng gấp 10 lần về số từ) và **cho không phần ôn** (nơi Mazii thu tiền). Người muốn đúng vòng lặp của Panji đụng tường ở thẻ thứ 51 — và có 500 từ miễn phí ở app bên cạnh.
2. **Chỗ Panji thật sự hơn ở bậc miễn phí là phần ÔN.** Đây mới là câu chuyện bán: *"ôn tập đầy đủ, miễn phí"* — không phải *"tra tiện"*.
3. **Đây là câu hỏi định vị Panji vs Mazii/Hanzii ở dạng cụ thể, đo được.** Không phải câu hỏi trừu tượng "hợp nhất hay song song" — mà là: **hai app cùng nhà đang bán cho cùng một người, với hai bậc miễn phí lệch nhau, ai được thắt và ai được nới?** Cần founder trả lời trước khi tiêu đồng đầu tiên.

---

## 6. Người dùng giá trị cao — định nghĩa và giới hạn

### 6.1 Định nghĩa

**HVU của Panji = dòng chảy chữ Nhật/Trung đi qua đời sống hàng ngày × đã từng tự bỏ công lưu từ bằng tay × có một mốc bên ngoài buộc phải nhớ.** Cả ba phải cùng đúng.

| Điều kiện | Vì sao bắt buộc | Thiếu nó thành ai |
|---|---|---|
| **1. Dòng chảy đều đặn** | Panji sống bằng lặp lại. Không có dòng chảy thì không có gì để lưu | Người du lịch — mở 4 ngày rồi xoá |
| **2. Đã tự làm việc lưu-và-ôn bằng tay** | Bằng chứng ý định quan sát được, vì Panji cắt đúng ma sát đó | Người chỉ cần hiểu — chỉ số "số từ học được" luôn thấp |
| **3. Có mốc bên ngoài** — thi, việc, giấy tờ, người phải nói chuyện | Không mốc thì việc học rơi ở tuần thứ hai bất kể app tốt tới đâu | Người học theo cảm hứng |

### 6.2 Giới hạn của định nghĩa này — phải đọc kèm

- **Điều kiện 2 có thể là artefact của nơi lấy mẫu.** Bằng chứng đến từ diễn đàn người tự học — nơi người ta vốn hay kể chuyện công cụ. Người không bao giờ dựng thẻ cũng không bao giờ lên đó kể. **Không suy ra được tỷ trọng.**
- **Không có một con số quy mô nào** cho nhóm này trong toàn bộ tập bằng chứng. Nói "giá trị cao" là nói về **cường độ mỗi người**, không nói về **tổng thị trường**.
- **Định nghĩa này chưa mô hình hoá người trả tiền và người canh cổng.** Với người học trẻ ở Việt Nam, người quyết chi có thể là phụ huynh; và người dẫn đường thường là **giáo viên, trung tâm, admin hội nhóm, người làm nội dung học tiếng** — nhóm không dùng app cho mình nhưng quyết định hàng trăm người khác có tải hay không. Đây là khoảng trống của báo cáo, chưa xử.

### 6.3 Xếp hạng — và nói rõ đang trộn hai thứ gì

Bảng dưới trộn **giá trị người dùng** với **khả năng triển khai của đội** một cách có chủ ý, vì đó là thứ cần cho quyết định 90 ngày. Cột "khả năng trả tiền" là **suy luận** từ nơi cư trú và loại nhu cầu, **không có số**.

| Bậc | Nhóm | Panji phục vụ | Khả năng trả tiền *(suy luận)* | Tường tiền họ đụng | Chạy được ngay? |
|---|---|---|---|---|---|
| **1** | Người nuôi sổ tay (VN) | ✅ cơ chế trọn · ⚠️ bậc miễn phí kém app cùng nhà | Trung — nhạy giá | **50 thẻ / 1 bộ** | ⚠️ Chờ quyết định đóng gói giá (§5) |
| **2** | Người phải đọc thứ quan trọng (Nhật) | 🟡 hở 3 chỗ thuộc hoàn cảnh | Cao nhất — trả bằng yên | **Chụp ảnh** (khoá 100%) | ⚠️ Cần mở cửa vào (§8.1) |
| **3** | Người đi lộ trình phồn thể (Đài) | 🟡 hở phần "chuẩn Đài" | Trung-cao; có nhóm **bị bắt buộc học** để được ở lại | Trần lượt dịch | ❌ Hoãn tới 30/11/2026 |
| **4** | Người bản ngữ chữ Hán (Đài học Nhật) | ⚠️ mô tả sai việc cần làm | Cao | — | ❌ Cần nghĩa + giao diện tiếng Trung |

**Bằng chứng ngược với việc chọn bậc 1 làm trung tâm** (bản đầu thiếu phần này): bậc 1 là nhóm **nhạy giá nhất**, đụng **bức tường rẻ nhất**, và đang bị **một sản phẩm cùng nhà phục vụ với bậc miễn phí rộng hơn**. Ba điều đó cộng lại nói rằng bậc 1 có thể là nhóm **khó thu tiền nhất**, không phải dễ nhất.

---

## 7. Nhận ra HVU trong dữ liệu

### 7.1 Bốn tín hiệu — và chúng chỉ phủ điều kiện 1

| # | Tín hiệu | Phủ điều kiện nào | Đo được chưa |
|---|---|---|---|
| 1 | Lưu ≥1 thẻ trong ngày đầu | ĐK 1 (một phần) | ✅ |
| 2 | Quay lại ôn phiên thứ hai trong 7 ngày | ĐK 1 (một phần) | ✅ |
| 3 | **Tra lặp cùng một từ** | ĐK 1 — tín hiệu mạnh nhất | ❌ cần mã mục từ điển. ⚠️ **Phải là mã hoặc bản băm, không phải chữ** — hệ đo của dự án cấm ghi chữ người dùng |
| 4 | **Nhập bằng cách nào** + nhóm độ dài | Tách bậc 1 khỏi bậc 2 | ❌ cần trường nguồn nhập |

**Điều kiện 2 và 3 của định nghĩa HVU thì bốn tín hiệu này KHÔNG đo được.** Cách duy nhất tiếp cận:
- **ĐK 2** (đã tự lưu từ bằng tay) → chỉ hỏi được, **một câu trong micro-survey**: *"Trước khi dùng Panji, bạn giữ từ mới ở đâu?"* (sổ tay / Excel / Anki / app khác / không giữ). Hai câu survey hiện tại đều hỏi về sản phẩm, không câu nào hỏi về người dùng.
- **ĐK 3** (mốc bên ngoài) → suy gián tiếp từ **việc tự khai trình JLPT/HSK trong hệ Level** — mảnh phân nhóm duy nhất do người dùng tự khai. Cần ghi lại lựa chọn đó.

**Thêm hai thứ nữa, rẻ:** đếm lượt dịch thất bại vì mất mạng (biến "cần offline" thành số đo trước khi bỏ tiền làm) · ghi lại việc chọn tiếng Nhật hay tiếng Trung lúc onboarding (**hiện không ghi**). Cắt theo quốc gia thì làm được ngay — bảng dữ liệu xuất ra có sẵn trường quốc gia và nguồn cài đặt.

### 7.2 Phép thử em đề xuất ở bản đầu đã sai — và sai thế nào

Bản đầu đề xuất: *so người đã lưu ≥1 thẻ với người không lưu, xem ai quay lại ngày 7 cao hơn*. **Phép thử đó gần như không thể thất bại**: hành động lưu thẻ tự nó đã là dấu hiệu động lực, nên cả hai biến đều là hệ quả xuôi của cùng một thứ không đo được. Kết quả dương gần như chắc chắn, **bất kể việc cắt ma sát tạo thẻ có tạo ra giữ chân tăng thêm hay không**. Dùng nó làm cổng duy nhất của kế hoạch 90 ngày là dựng một nghi thức xác nhận.

### 7.3 Ba phép thử thay thế, xếp theo thứ tự chạy được

| # | Phép thử | Chạy được khi nào | Kết quả nào bác bỏ giả thuyết |
|---|---|---|---|
| **P1 — proxy trên dữ liệu nhà mình** | Trên tệp **Mazii/Hanzii**: trong 90 ngày, bao nhiêu % người tra từ có lưu vào sổ tay, và bao nhiêu % trong số đó quay lại ôn phiên thứ hai | **Gần như ngay** — dữ liệu ở hệ đo của chính nhà. Cần thêm một khai báo phễu tra-từ → lưu → ôn (hiện chỉ có phễu onboarding và thanh toán) | Tỷ lệ lưu-và-ôn thấp ⇒ vấn đề **không phải ma sát giữa 2 app** mà là **ít người muốn làm bước lưu-và-ôn** ⇒ đổi wedge, đừng đổi copy |
| **P2 — so trong nội bộ người đã lưu** | Trong nhóm đã lưu ≥1 thẻ: người lưu bằng đường **một chạm** vs người lưu bằng đường **nhiều bước** (lưu hàng loạt, lưu từ lịch sử) — so giữ chân D7 | Khi có trường nguồn nhập | Không chênh ⇒ "một chạm" không phải yếu tố quyết định |
| **P3 — can thiệp thật** | Chia ngẫu nhiên hai nhánh cùng thời điểm, chỉ đổi ma sát tạo thẻ, so D7 **giữa hai nhánh** | Khi dựng được A/B — và cần chuẩn kết luận (cỡ mẫu, ngưỡng) mà tài liệu hiện **không có** | Không chênh giữa hai nhánh ⇒ giả thuyết sai, dứt khoát |

> **P1 là việc phải làm đầu tiên trong toàn bộ báo cáo này.** Nó không cần Panji có người dùng, không cần chờ quyền truy cập, và trả lời trực tiếp câu hỏi nền: *có bao nhiêu người thực sự muốn làm bước lưu-và-ôn?*

---

## 8. Đề xuất

> **Tất cả đề xuất dưới đây đụng vào bậc miễn phí. Phải xếp theo thứ tự, không làm cùng lúc** — vì bản vá bộ đếm quota tuần 24-30/08 **đã nới sức chứa miễn phí lên khoảng 3 lần**. Cộng thêm một thay đổi nữa trong cùng cửa sổ thì không tách được nguyên nhân, và tỷ lệ mua sẽ tụt vì hai lý do trộn nhau.

### 8.0 Thứ tự

| Đợt | Việc | Điều kiện vào |
|---|---|---|
| **Đợt 0 — ngay** | Chạy **P1** trên dữ liệu Mazii/Hanzii · trả lời câu hỏi đóng gói giá ở §5 · thêm 2 trường đo ở §7.1 · gỡ các claim sai ở §10 | Không phụ thuộc ai |
| **Đợt 1 — sau khi bản vá quota lên store và có 2 tuần số sạch** | **§8.1** mở cửa vào cho giấy tờ | Có baseline tỷ lệ mua trước-vá |
| **Đợt 2** | **§8.2** (M4) và **§8.3** (M7) — hai việc nội dung, không đụng tường tiền | Sau khi đọc được kết quả đợt 1 |

### 8.1 Mở cửa vào cho khoảnh khắc đau nhất — bằng PHIÊN ÂM, không bằng DỊCH

**Bằng chứng chỉ vào đâu:** thứ giúp người ta đọc được là **phiên âm trên chữ Hán (84,4% toàn mẫu, cao nhất 8 lựa chọn)** — không phải bản dịch. Và Panji **đã cho phiên âm phủ cả bài miễn phí** trong chế độ Đọc, kèm toggle ẩn để tự kiểm tra.

**Cái thiếu chỉ là một đường nối:** hiện chưa có cách đưa **một tờ giấy đã chụp** vào chế độ Đọc. Người dùng phải gõ lại — mà không đọc được chữ Hán thì không gõ được chữ Hán.

**Đề xuất:** cho **ảnh → chế độ Đọc với phiên âm phủ cả bài, miễn phí**; giữ thu tiền ở **dịch cả đoạn** và **nghe cả đoạn** như hiện tại.

**Bốn lý do:**
- Nó cho đúng thứ bằng chứng nói là hiệu quả nhất, thay vì thứ đắt nhất.
- Nó **giữ nguyên đường thu tiền** — khác đề xuất ở bản đầu (mở miễn phí chụp-ảnh-dịch) vốn cho không đúng phần đang bán.
- Về chi phí: nhận chữ từ ảnh chạy trên máy (0 chi phí biến đổi); phiên âm gọi máy chủ và **tính theo token** — nên đây **không** phải đề xuất miễn phí về chi phí, và phải có hạn mức.
- **Mazii đã cho 3 lượt chụp ảnh miễn phí mỗi ngày.** Panji cho 0. Đây là **về mức ngang bằng**, không phải hào phóng.

**Về hạn mức — không dùng hạn mức theo ngày:** nhu cầu M3 bùng **theo đợt** (một lá thư đến thì cần chụp 5-10 trang liền), nên trần 3/ngày sẽ **cắt ngang giữa một tờ giấy quan trọng** — đúng lúc không được cắt. Đề xuất: **hạn mức theo tháng hoặc theo số trang trọn đời**, để một đợt dùng nhiều không bị chặn.

**Đo:** % người mới có ≥1 lần ảnh-vào-Đọc thành công trong ngày đầu · % trong số đó lưu ≥1 thẻ · % chạm hạn mức rồi mua.
**Điều kiện bác bỏ:** so **trong nội bộ nhóm dùng ảnh**, tách theo độ dài đầu vào (giấy tờ = dài, biển hiệu = ngắn) và **loại người đã mua Premium khỏi mẫu** — nếu nhóm ảnh-dài không có tỷ lệ lưu thẻ cao hơn nhóm gõ tay thì ảnh chỉ là tiện lợi, không phải cửa vào của việc học.

> ⚠️ **Lớp phòng vệ bắt buộc trước khi truyền thông cho M3.** Không được định vị Panji là công cụ đọc giấy tờ pháp lý/hành chính khi chưa có: (a) cảnh báo trong app rằng bản dịch máy không dùng cho quyết định pháp lý/y tế; (b) bằng chứng độ chính xác trên đúng loại văn bản đó. Sổ kiểm 19/08 còn ghi lỗi tra sai từ loại ở từ thông dụng. **Bán khoảnh khắc "tôi không được đoán" mà đo thành công bằng "chụp được" là rủi ro gây hại thật**, không chỉ rủi ro thương hiệu.

### 8.2 Khai thác M4 — khoảnh khắc "chuẩn bị", không phải "cứu hộ"

Đây là khoảng trống bản đầu tìm ra nhưng không dùng. Bằng chứng: khi bí thật, ~44,5% dẫn theo người biết tiếng — **khoảnh khắc khủng hoảng đã có chủ**. Chỗ trống là **trước** và **sau** khoảnh khắc đó.

**Đề xuất (việc nội dung, không đụng tường tiền):** dựng một tuyến nội dung quanh câu *"đọc trước khi đi"* — đọc trước thư của quận trước khi đến làm thủ tục, đọc trước tài liệu trước khi họp. Kèm bộ từ hành chính hay gặp. **Chưa kiểm** liệu có ai đang phục vụ tuyến này — phải quét trước khi tuyên bố kệ hàng trống.

### 8.3 Khai thác M7 — "tay bận, tai rảnh"

Panji cho **nghe rảnh tay miễn phí**; Mazii **khoá phần ôn**. Đây là chênh lệch rõ nhất và nhắm đúng người đi làm.

**Cảnh báo bậc hai:** nghe rảnh tay **không chấm điểm** — nên nếu đẩy mạnh nó, chỉ số *"số từ học được"* sẽ **không tăng** dù người dùng đang học thật, còn số phiên thì tăng. Phải tách chỉ số cho chế độ này trước khi đẩy, nếu không sẽ tự làm hỏng đúng chỉ số Bắc Đẩu.

### 8.4 Giải một mâu thuẫn trong chính báo cáo này

Bản đầu nói: điều kiện 3 của HVU là **phải có mốc bên ngoài** — rồi lại dặn **không mua khoảnh khắc kỳ thi (M8)**. Với người tự học ở Việt Nam, **kỳ thi chính là mốc bên ngoài duy nhất**.

**Giải:** kỳ thi là **cái neo giữ người**, không phải **lời hứa để bán**. Nhắm đúng người đang ôn thi, nhưng hứa **"vốn từ bạn gặp thật, nhớ được tới ngày thi"** — không hứa bộ đề, không hứa lộ trình. Nếu tuyến nội dung dùng ảnh chụp bộ đề hoặc chữ "luyện thi" thì sẽ hút đúng nhóm rời đi kèm đánh giá thấp.

### 8.5 Trung tâm 90 ngày

**Chưa chốt được trung tâm trước khi §5 có câu trả lời.** Đây là thay đổi so với bản đầu: bản đầu chốt bậc 1 dựa trên "phục vụ trọn vẹn + chạy được bằng marketing" — nhưng cả hai lý do đó đã bị chính báo cáo này phủ định (bậc miễn phí kém app cùng nhà; và §8.0 cho thấy mọi việc đều phụ thuộc Product).

**Hai phương án, để founder chọn:**

| | **A — trung tâm ở bậc 1 (VN)** | **B — trung tâm ở bậc 2 (Nhật)** |
|---|---|---|
| Điều kiện tiên quyết | Trả lời §5: nới bậc miễn phí Panji, **hoặc** chấp nhận Panji thắt hơn Mazii và nói rõ vì sao | Làm §8.1 (ảnh → Đọc + phiên âm) |
| Thuận | Cơ chế khớp trọn; vốn từ nội dung đã có sẵn bằng tiếng Việt của người thật (§10); không cần thị trường mới | Ví tiền lớn nhất; cường độ cảm xúc cao nhất; **không va chạm trực diện Mazii** vì nhu cầu là giấy tờ, không phải tra từ |
| Nghịch | Nhạy giá nhất; đụng tường rẻ nhất; **va chạm trực diện app cùng nhà đang rộng hơn** | Cần offline mới trọn; cần lớp phòng vệ độ chính xác; xa hơn về vận hành |
| Số cần trước khi quyết | Kết quả **P1** (§7.3) | % người dùng ở gian hàng Nhật + % lượt dịch thất bại vì mất mạng |

---

## 9. Rủi ro của chính bản báo cáo này

| Rủi ro | Vì sao |
|---|---|
| **Bản đồ khoảnh khắc bị đọc như số đo** | Hai cột Tần suất/Cường độ là ước lượng của người viết. Xếp ngân sách theo hai cột đó là xếp theo phán đoán, không theo dữ liệu |
| **Ba ô "chưa kiểm" bị đọc thành "kệ hàng trống"** | M4, M7, M9 chưa quét đối thủ. Tuyên bố khoảng trống khi chưa xem kệ hàng là lỗi đã có tiền lệ trong chính tài liệu của dự án |
| **Nội dung đóng khung anime/manga sẽ khoá thuật toán phân phối vào nhóm nhạy giá nhất** | Và làm đắt chính cú chuyển sang bậc 2 về sau |
| **Hai đòn bẩy đều nới tường tiền, trong khi chưa có sàn doanh thu** | Và paywall hiện **chưa cưỡng chế được ở mức hạ tầng** (trạng thái Premium lưu cục bộ, không xác thực hoá đơn phía server) |
| **Chưa biết app có đủ mẫu để kết luận trong 90 ngày hay không** | Play 10+ lượt tải, 0 đánh giá ở cả 8 gian hàng đã kiểm. Chưa có chuẩn cỡ mẫu ở bất kỳ tài liệu nào |

---

## 10. Vốn từ để viết nội dung

| Người thật nói | Store / tài liệu đang nói |
|---|---|
| *"nhìn mặt chữ toàn thấy mấy chữ quen quen nhưng không thể nhớ nghĩa của nó là gì"* | "khép vòng" |
| *"học trước quên sau"*, *"chẳng dùng giờ quên sạch"* | "nhớ trọn đời" |
| *"Dịch đoạn văn xong rồi từ nào không biết có thể nhấn vô là biết nghĩa"* | "biến khoảnh khắc tra từ thành ôn tập lâu dài" |
| *"Đọc lại sổ tay từ vựng, vở mà mình tự viết"* | "ôn với thẻ FSRS" |
| *"ngồi làm bộ thẻ cũng ngán vcđ"* | "không gõ, không cài đặt" |

**Đề xuất:** đưa cụm *"quen quen mà không nhớ nghĩa"* và *"dịch xong, từ nào không biết chạm vào là ra nghĩa"* vào headline và chú thích ảnh store. Nói **"sổ tay từ vựng của bạn dày lên mỗi lần bạn tra"** — không nói "tự đầy lên" (cơ chế vẫn cần một chạm, hứa tự động là hứa quá).

**Hai lưu ý ngược:**
- Store lấy *"nhiều app bắt bạn theo lộ trình cứng"* làm điểm yếu của người khác. Nhưng ở Việt Nam người mới **chủ động đi xin lộ trình**, và người có kinh nghiệm khuyên *"Không nên tự học. Cố gắng đến trung tâm học 1 khoá cơ bản"*. "Không theo giáo trình" là khẩu vị của nhóm học bằng nội dung thật, **không phải mặc định của thị trường**.
- Trụ giữ người đang là chuỗi ngày + nhắc mỗi ngày — nhưng đúng cơ chế này là nơi phân khúc **đã từng rơi**: bỏ vì *"cầu kì"*, vì *"ngán"*, vì **nợ ôn dồn** (một người tồn 1.200 thẻ sau một tháng nghỉ). Chuỗi ngày là điều kiện đủ, không phải điểm bán.

---

## 11. Danh mục sửa sau phản biện

Bản đầu bị chấm **3/10 (Flawed)**, 19 phát hiện CRITICAL, cả 7 nguyên tắc chống hợp-lý-hoá đều fail. Những chỗ đổi kết luận:

| # | Bản đầu | Bản này |
|---|---|---|
| 1 | Không so bậc miễn phí với sản phẩm cùng nhà | **§5 mới** — Mazii cho 500 từ + tra không giới hạn + 3 lượt ảnh/ngày; Panji cho 50 thẻ + 20 lượt + 0 ảnh. Đổi cả khung vấn đề: đây là bài toán **đóng gói giá**, không phải truyền thông |
| 2 | "Đòn bẩy số 1 = mở miễn phí chụp ảnh **dịch**" | **§8.1** — bằng chứng chỉ vào **phiên âm** (84,4%), và app đã cho phiên âm miễn phí. Đổi thành **ảnh → chế độ Đọc + phiên âm**, giữ nguyên đường thu tiền |
| 3 | "Không tốn thêm chi phí vì nhận chữ chạy trên máy" | Sửa: chỉ đúng cho lớp nhận chữ; phiên âm/dịch/tra từ đều đi qua máy chủ tính theo token ⇒ **phải có hạn mức** |
| 4 | Hạn mức theo ngày | **Theo tháng hoặc trọn đời** — nhu cầu M3 bùng theo đợt, trần theo ngày cắt giữa một tờ giấy |
| 5 | Phép thử số 1: so người lưu thẻ vs không lưu | **§7.2-7.3** — phép thử đó gần như không thể thất bại. Thay bằng 3 phép thử, trong đó **P1 chạy được ngay trên dữ liệu Mazii của chính nhà** |
| 6 | Aha "cần 2 phiên cách nhau qua một đêm" | **§3** — bước học 1 phút/10 phút cho phép aha xảy ra **trong cùng phiên**. Có hai đường tới aha, và đường nhanh chưa được sản phẩm dẫn dắt |
| 7 | "Chín trên mười khoảnh khắc" | Bỏ — mẫu số là bảng của chính người viết |
| 8 | Hai cột Tần suất/Cường độ dùng như dữ liệu quan sát | Ghi rõ là **ước lượng của người viết**, và §9 nêu rủi ro bị đọc thành số đo |
| 9 | M1+M2 là nơi đặt nội dung truyền thông | **§2.2** — M1 là lúc người ta tránh bị ngắt mạch, tức trạng thái ít bấm quảng cáo nhất. Tách **khoảnh khắc giữ người** khỏi **khoảnh khắc mua người** (mạng xã hội 78,7%) |
| 10 | Nhãn "người đã đủ dùng" → luật loại khỏi mẫu số giữ chân | **Rút nhãn** — dấu hiệu đó mô tả đúng cả người đang bị tường tiền chặn, nên loại họ là xoá dấu vết của bức tường |
| 11 | Chốt trung tâm 90 ngày = bậc 1 | **§8.5** — chưa chốt được trước khi §5 có câu trả lời. Dựng 2 phương án kèm bằng chứng thuận/nghịch và số cần trước khi quyết |
| 12 | M4 và M7 phát hiện nhưng không có đề xuất nào | **§8.2, §8.3** — dựng đề xuất, kèm cảnh báo bậc hai của M7 (làm phồng số phiên mà không tăng "số từ học được") |
| 13 | "Không đối thủ nào phục vụ" (M4, M7, M9) | Đổi thành **"chưa kiểm"** |
| 14 | Cấm mua M8 trong khi HVU đòi mốc bên ngoài | **§8.4** — kỳ thi là **cái neo giữ người**, không phải lời hứa để bán |
| 15 | 96,0% gọi là "bằng chứng mạnh nhất" | Ghi rõ **n=25** cho nhóm tiếng Việt; con số dùng được là **84,4% toàn mẫu** |
| 16 | 4 tín hiệu HVU trình như đủ | **§7.1** — chỉ phủ điều kiện 1; ĐK 2 phải hỏi qua survey, ĐK 3 suy từ việc tự khai trình độ |
| 17 | "App im lặng khi mất mạng" | Sửa: mất mạng làm mất **cửa vào**, không mất **vòng ôn** (thẻ đã lưu vẫn ôn được) |
| 18 | Bốn thay đổi cùng cửa sổ, không nhắc bản vá quota | **§8.0** — xếp 3 đợt; bản vá quota đã nới bậc miễn phí ~3x nên không cộng thêm thay đổi trong cùng cửa sổ |
| 19 | "hơn hai mươi lần" (lượng tự bịa) · "sổ tay tự đầy lên" | Bỏ cả hai |
| 20 | §7.2 mang tên "dịch chuyển bức tường bộ thẻ" nhưng chỉ hỏi về huy hiệu | Gộp vào §5 — bức tường bộ thẻ là một phần của bài toán đóng gói giá |
| 21 | "Loại tạm" bậc 3 không có ngày | **Hoãn tới 30/11/2026**, tới mốc thì đưa lại ra quyết định |
| 22 | Chỉ nêu lý do thuận cho bậc 1 | **§6.3** — thêm bằng chứng ngược: nhạy giá nhất + tường rẻ nhất + va chạm app cùng nhà |
| 23 | Chỉ mô hình hoá người học như người mua | **§6.2** — nêu khoảng trống: người trả tiền và người canh cổng, chưa xử |
| 24 | Nguyên nhân bỏ công cụ cũ chốt bằng lời tự thuật | **§4.1** — ghi rõ là lý do tự khai; nêu phản chứng nợ-ôn-dồn; cảnh báo "lưu hàng loạt cả bài" tự sản xuất lại đúng cơ chế đó |
| 25 | Không có lớp phòng vệ khi bán khoảnh khắc giấy tờ | **§8.1** — thêm điều kiện bắt buộc trước khi truyền thông cho M3 |

**Phát hiện của phản biện chưa xử:** chưa quét đối thủ cho M4/M7/M9 · chưa kiểm bảng gate của Hanzii · chưa xác nhận bảng gate Mazii (24/04/2026) còn hiệu lực · chưa có chuẩn cỡ mẫu để kết luận A/B · chưa mô hình hoá người canh cổng và người trả tiền · chưa xác nhận lỗi huy hiệu phiên đầu còn tồn tại trên bản 2.10.4.

---

## 12. Caveat

- **Bản đồ khoảnh khắc (§2) là giả thuyết có cấu trúc để đi kiểm, không phải kết quả đo.** App chưa có dữ liệu hành vi; trường "nguồn nhập" chưa được ghi.
- **Toàn bộ lời người dùng KHÔNG phải của app này** — app này 0 đánh giá ở cả 8 gian hàng đã kiểm. Nguồn là người dùng app cùng phân khúc và diễn đàn người học ⇒ hợp lệ để xác nhận **nhu cầu của phân khúc**, không hợp lệ để xác nhận **sản phẩm này có khớp**.
- **Tên riêng và chi tiết đời sống ở §4 là minh hoạ.** Không dùng để định cỡ thị trường. **Không cộng dồn quy mô các nhóm.**
- **Bảng gate Mazii ở §5** lấy từ KB nội bộ cập nhật 24/04/2026 — **cần xác nhận còn hiệu lực** trước khi dùng để quyết định giá. Hanzii chưa kiểm.
- **Mốc kỳ thi:** JLPT hai kỳ mỗi năm (tháng 7 và tháng 12) — ngày cụ thể phải tra trang chính thức tại thời điểm dùng.
- Nhóm lao động di trú ở Đài hiện **0 câu tự thuật** tìm được trên nguồn mở ⇒ chưa đủ xây chân dung, phải phỏng vấn trước.
