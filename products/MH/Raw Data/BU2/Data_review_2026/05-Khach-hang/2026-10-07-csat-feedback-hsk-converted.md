# CSAT Migii HSK (tiếng Trung) – Feedback text theo chủ đề (T1–T10/2026)

- **File gốc**: `Data_review_2026/05-Khach-hang/CSAT.xlsx` – sheet `HSK`
- **Ngày convert**: 07/10/2026
- **Phạm vi**: feedback có `content` không trống, **loại trừ** `survey_after_purchase`; thời gian 01/01/2026 → 06/10/2026 (T10/2026 dở dang).
- **Số dòng sheet HSK**: 38.956; dòng CSAT tính năng: 34.904; dòng có feedback text: **8.437** (24,2%).
- **Tổng hợp bằng script** `scripts/data_review_2026_csat_to_md.py`: mọi số đếm/tỷ lệ do script tính. Tỷ lệ % ghi 1 chữ số thập phân (script làm tròn), rating TB 2 chữ số. Định dạng số VN (nghìn '.', thập phân ',').
- **Bảo mật**: không có email trong file. Trong trích dẫn, email / số điện thoại / tên người đã được che (`[email đã ẩn]`, `[SĐT đã ẩn]`, `[tên]`). Số feedback bị che PII: 30.
- Số liệu CSAT tổng hợp (rating, theo tháng/feature/gói): xem [[2026-10-07-csat-tong-quan-converted]].

## Phương pháp & độ tin cậy

- **Phân loại chủ đề do AI xây dựng – có thể sai lệch.** Quy trình: (1) AI (Claude) đọc toàn bộ feedback rating 1–2 và mẫu lớn feedback rating 3–5 (ưu tiên câu ≥ 20 ký tự) của cả 3 sản phẩm để xác định bộ chủ đề; (2) chuyển thành bộ luật keyword/regex đa ngôn ngữ (vi, en, id, zh, ja, ko, th, ru, my, es, fr, de, pt) trong script; (3) script gắn nhãn tự động cho từng feedback; (4) AI đọc lại mẫu từng chủ đề và nhóm "Không phân loại được" để chỉnh luật.
- **Multi-label**: 1 feedback có thể thuộc nhiều chủ đề (vd "app tốt nhưng quảng cáo nhiều" = Khen ngợi + Quảng cáo) → **tổng % các chủ đề > 100%**. % chủ đề = số feedback mang nhãn / tổng feedback text của sản phẩm.
- **Hạn chế đã biết**: keyword không hiểu ngữ cảnh (phủ định, mỉa mai), ngôn ngữ ít mẫu (Myanmar, Thái, Nepali, Khmer) bắt kém hơn; từ đa nghĩa ("khó", "lỗi", "giọng") có thể gắn nhầm. Câu khen ngắn bị phủ định ("không tốt", "chưa hài lòng") đã được loại khỏi nhãn Khen ngợi. Một phần feedback mâu thuẫn với rating (vd 1★ nhưng ghi "rất hài lòng") — giữ nguyên, không chỉnh.
- **Trích dẫn**: nguyên văn (chỉ thay xuống dòng bằng " / ", cắt bớt nếu > 300 ký tự), do script chọn theo tiêu chí đa dạng feature, ưu tiên câu tiếng Việt/Anh (feedback ngôn ngữ khác như Indonesia, Trung, Nhật vẫn được tính đủ trong mọi bảng số và có trong phụ lục nguyên văn, nhưng ít xuất hiện ở trích dẫn vì chưa có bản dịch). Metadata: ngày · country · feature · rating · Premium/Free.

## 1. Tổng quan feedback text

| Rating | Lượt ĐG | Có text | % lượt có text | % trong tổng text |
| --- | ---: | ---: | ---: | ---: |
| 1★ | 1.947 | 504 | 25,9% | 6,0% |
| 2★ | 975 | 257 | 26,4% | 3,0% |
| 3★ | 3.092 | 659 | 21,3% | 7,8% |
| 4★ | 5.681 | 1.234 | 21,7% | 14,6% |
| 5★ | 23.209 | 5.783 | 24,9% | 68,5% |
| **Tổng** | 34.904 | 8.437 | 24,2% | 100,0% |

- User unique gửi text: 7.364 (có email); feedback không có email: 0.
- Nội dung khác nhau (không phân biệt hoa thường): 2.927 / 8.437.
- Độ dài: < 10 ký tự 73,8%; 10–29 ký tự 16,8%; ≥ 30 ký tự 9,4% (790 feedback). Feedback chỉ là số: 510.
- Rating TB của feedback có text: 4,37 (so với toàn bộ: 4,35).

15 nội dung lặp nhiều nhất (đa số là câu ngắn tích cực):

"ok" (1.162), "tốt" (940), "rất tốt" (288), "很好" (227), "hài lòng" (213), "好" (204), "hay" (168), "rất hài lòng" (148), "good" (146), "200" (134), "ổn" (89), "tuyệt vời" (66), "tuyệt" (64), "100" (61), "oki" (58)

Theo feature:

| Feature | Feedback text | % tổng text | % lượt ĐG của feature có text | Rating TB | %1★ | %2★ | %3★ | %4★ | %5★ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `exam` | 4.190 | 49,7% | 24,5% | 4,41 | 5,0% | 2,7% | 7,8% | 14,9% | 69,5% |
| `listen_practice` | 1.386 | 16,4% | 24,1% | 4,30 | 5,8% | 4,1% | 9,5% | 15,4% | 65,2% |
| `hskArena` | 1.098 | 13,0% | 27,4% | 4,47 | 6,1% | 2,2% | 4,9% | 12,2% | 74,6% |
| `practice` | 675 | 8,0% | 22,9% | 4,39 | 5,8% | 3,6% | 7,0% | 13,8% | 69,9% |
| `theory` | 548 | 6,5% | 19,1% | 4,32 | 5,7% | 2,7% | 10,4% | 16,6% | 64,6% |
| `dictionary` | 282 | 3,3% | 21,0% | 4,34 | 9,6% | 1,8% | 6,0% | 10,3% | 72,3% |
| `pronunciation` | 113 | 1,3% | 30,5% | 3,69 | 17,7% | 5,3% | 12,4% | 19,5% | 45,1% |
| `hskk` | 58 | 0,7% | 27,6% | 3,17 | 27,6% | 10,3% | 10,3% | 20,7% | 31,0% |
| `pdf` | 47 | 0,6% | 26,1% | 4,64 | 2,1% | 4,3% | 0,0% | 14,9% | 78,7% |
| `ai_chatbot` | 38 | 0,5% | 41,3% | 3,13 | 31,6% | 7,9% | 10,5% | 15,8% | 34,2% |
| `ai_writing` | 2 | 0,0% | 9,5% | 2,00 | 50,0% | 0,0% | 50,0% | 0,0% | 0,0% |

Theo tháng:

| Tháng | Feedback text | % lượt ĐG có text | Rating TB | % text 1–2★ | % text có ≥1 chủ đề phàn nàn* |
| --- | ---: | ---: | ---: | ---: | ---: |
| T1/2026 | 944 | 23,5% | 4,30 | 10,1% | 7,4% |
| T2/2026 | 586 | 22,8% | 4,34 | 8,9% | 6,7% |
| T3/2026 | 939 | 24,0% | 4,37 | 8,6% | 9,6% |
| T4/2026 | 960 | 24,4% | 4,34 | 10,1% | 7,3% |
| T5/2026 | 953 | 25,1% | 4,36 | 9,7% | 8,5% |
| T6/2026 | 1.007 | 23,6% | 4,34 | 9,3% | 8,7% |
| T7/2026 | 1.085 | 25,0% | 4,43 | 7,8% | 7,9% |
| T8/2026 | 1.026 | 24,7% | 4,39 | 8,8% | 8,0% |
| T9/2026 | 832 | 23,8% | 4,42 | 8,1% | 7,3% |
| T10/2026 | 105 | 25,0% | 4,47 | 7,6% | 10,5% |

*Chủ đề phàn nàn = Lỗi kỹ thuật & hiệu năng, Tài khoản, đăng nhập & kích hoạt gói, Chất lượng audio & giọng đọc, Nhận diện phát âm, ghi âm & luyện nói, Đáp án, chấm điểm & lời giải thích, Dịch thuật & ngôn ngữ hiển thị, Độ khó & mức độ phù hợp trình độ, Số lượng, độ đa dạng & độ sát đề thật của nội dung, Giá, Premium & giới hạn bản miễn phí, Quảng cáo, UX/UI, hướng dẫn sử dụng & hiển thị thiết bị.

Theo language giao diện (top 8): vi – Tiếng Việt: 7.869 (93,3%); en – Tiếng Anh: 264 (3,1%); th – Thái: 100 (1,2%); id – Indonesia: 82 (1,0%); ru – Nga: 36 (0,4%); fr – Pháp: 27 (0,3%); km – Khmer: 17 (0,2%); ja – Nhật: 17 (0,2%)

## 2. Bảng tổng hợp chủ đề

| Chủ đề (AI phân loại) | Số feedback | % tổng text | Rating TB | % 1–2★ | % 4–5★ | Top feature |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 5.523 | 65,5% | 4,64 | 3,9% | 91,7% | exam (2.808), listen_practice (844), hskArena (774) |
| Không phân loại được | 2.244 | 26,6% | 4,06 | 14,7% | 73,6% | exam (1.181), listen_practice (356), hskArena (239) |
| Chất lượng audio & giọng đọc | 184 | 2,2% | 3,24 | 23,4% | 45,1% | listen_practice (110), hskArena (22), exam (18) |
| Đề xuất tính năng / bổ sung | 169 | 2,0% | 4,02 | 8,3% | 71,6% | exam (43), theory (35), listen_practice (34) |
| Lỗi kỹ thuật & hiệu năng | 135 | 1,6% | 2,85 | 40,0% | 39,3% | listen_practice (34), hskArena (27), exam (25) |
| Độ khó & mức độ phù hợp trình độ | 131 | 1,6% | 3,54 | 22,9% | 57,3% | exam (78), listen_practice (25), hskArena (16) |
| Người mới bắt đầu – thiếu nền tảng | 126 | 1,5% | 3,56 | 23,0% | 57,9% | exam (47), listen_practice (29), theory (18) |
| Đáp án, chấm điểm & lời giải thích | 78 | 0,9% | 2,91 | 43,6% | 43,6% | exam (18), listen_practice (14), practice (10) |
| Giá, Premium & giới hạn bản miễn phí | 63 | 0,7% | 3,95 | 20,6% | 73,0% | exam (25), practice (8), listen_practice (7) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 60 | 0,7% | 3,97 | 16,7% | 66,7% | exam (25), listen_practice (9), hskArena (8) |
| Nhận diện phát âm, ghi âm & luyện nói | 59 | 0,7% | 2,73 | 44,1% | 32,2% | theory (20), pronunciation (18), hskk (8) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 48 | 0,6% | 3,33 | 27,1% | 47,9% | exam (13), listen_practice (8), theory (8) |
| Tự nhận xét năng lực / kết quả của bản thân | 32 | 0,4% | 2,97 | 46,9% | 40,6% | exam (18), hskArena (8), listen_practice (4) |
| Dịch thuật & ngôn ngữ hiển thị | 26 | 0,3% | 3,50 | 30,8% | 50,0% | practice (6), listen_practice (5), exam (4) |
| Quảng cáo | 15 | 0,2% | 3,53 | 33,3% | 60,0% | practice (6), exam (4), listen_practice (3) |
| Tài khoản, đăng nhập & kích hoạt gói | 13 | 0,2% | 2,62 | 46,2% | 38,5% | hskk (4), exam (3), theory (2) |

- Feedback có ≥ 1 chủ đề phàn nàn/góp ý sản phẩm: **678 (8,0%)**.
- Trong 761 feedback 1–2★: 25,1% có chủ đề phàn nàn; 3,3% chỉ là tự nhận xét bản thân/người mới; 26,7% chỉ có nội dung khen (rating mâu thuẫn text, có thể bấm nhầm sao); 43,4% không phân loại được.

### 2.1 Chủ đề × feature (số feedback)

| Chủ đề | `exam` | `listen_practice` | `hskArena` | `practice` | `theory` | `dictionary` | `pronunciation` | `hskk` | `pdf` | `ai_chatbot` | `ai_writing` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 2.808 | 844 | 774 | 447 | 348 | 188 | 46 | 22 | 31 | 15 | · |
| Không phân loại được | 1.181 | 356 | 239 | 181 | 133 | 71 | 37 | 14 | 14 | 16 | 2 |
| Chất lượng audio & giọng đọc | 18 | 110 | 22 | 2 | 13 | 5 | 13 | 1 | · | · | · |
| Đề xuất tính năng / bổ sung | 43 | 34 | 19 | 20 | 35 | 6 | 8 | 2 | 1 | 1 | · |
| Lỗi kỹ thuật & hiệu năng | 25 | 34 | 27 | 13 | 13 | 7 | 9 | 5 | 1 | 1 | · |
| Độ khó & mức độ phù hợp trình độ | 78 | 25 | 16 | 3 | 2 | 7 | · | · | · | · | · |
| Người mới bắt đầu – thiếu nền tảng | 47 | 29 | 16 | 10 | 18 | 4 | 2 | · | · | · | · |
| Đáp án, chấm điểm & lời giải thích | 18 | 14 | 3 | 10 | 7 | 5 | 4 | 7 | 1 | 9 | · |
| Giá, Premium & giới hạn bản miễn phí | 25 | 7 | 6 | 8 | 6 | 2 | 1 | 6 | 1 | 1 | · |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 25 | 9 | 8 | 6 | 8 | 3 | · | 1 | · | · | · |
| Nhận diện phát âm, ghi âm & luyện nói | 5 | 4 | 2 | 1 | 20 | 1 | 18 | 8 | · | · | · |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 13 | 8 | 2 | 5 | 8 | 5 | 2 | 5 | · | · | · |
| Tự nhận xét năng lực / kết quả của bản thân | 18 | 4 | 8 | 1 | · | 1 | · | · | · | · | · |
| Dịch thuật & ngôn ngữ hiển thị | 4 | 5 | 4 | 6 | 2 | 3 | 1 | · | · | 1 | · |
| Quảng cáo | 4 | 3 | · | 6 | 1 | 1 | · | · | · | · | · |
| Tài khoản, đăng nhập & kích hoạt gói | 3 | 1 | 1 | 1 | 2 | · | 1 | 4 | · | · | · |

### 2.2 Chủ đề × quý (% feedback text trong quý mang nhãn chủ đề)

| Chủ đề | Q1/2026 (n=2.469) | Q2/2026 (n=2.920) | Q3/2026 (n=2.943) | Q4/2026 (n=105) |
| --- | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 64,0% (1.580) | 66,5% (1.943) | 65,6% (1.930) | 66,7% (70) |
| Không phân loại được | 28,0% (691) | 25,3% (739) | 26,8% (789) | 23,8% (25) |
| Chất lượng audio & giọng đọc | 2,7% (67) | 2,0% (58) | 1,9% (57) | 1,9% (2) |
| Đề xuất tính năng / bổ sung | 1,8% (44) | 2,2% (65) | 2,0% (58) | 1,9% (2) |
| Lỗi kỹ thuật & hiệu năng | 1,5% (37) | 2,0% (57) | 1,4% (40) | 1,0% (1) |
| Độ khó & mức độ phù hợp trình độ | 1,5% (36) | 1,6% (47) | 1,5% (45) | 2,9% (3) |
| Người mới bắt đầu – thiếu nền tảng | 1,7% (41) | 1,4% (40) | 1,5% (44) | 1,0% (1) |
| Đáp án, chấm điểm & lời giải thích | 0,9% (22) | 0,9% (25) | 1,0% (28) | 2,9% (3) |
| Giá, Premium & giới hạn bản miễn phí | 0,4% (10) | 0,8% (22) | 1,0% (30) | 1,0% (1) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,6% (15) | 0,9% (26) | 0,6% (19) | 0,0% (0) |
| Nhận diện phát âm, ghi âm & luyện nói | 0,8% (19) | 0,7% (20) | 0,6% (18) | 1,9% (2) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 0,3% (8) | 0,7% (20) | 0,6% (18) | 1,9% (2) |
| Tự nhận xét năng lực / kết quả của bản thân | 0,4% (11) | 0,4% (13) | 0,3% (8) | 0,0% (0) |
| Dịch thuật & ngôn ngữ hiển thị | 0,3% (8) | 0,3% (9) | 0,3% (9) | 0,0% (0) |
| Quảng cáo | 0,2% (5) | 0,2% (5) | 0,2% (5) | 0,0% (0) |
| Tài khoản, đăng nhập & kích hoạt gói | 0,1% (3) | 0,2% (5) | 0,2% (5) | 0,0% (0) |

Q4/2026 chỉ gồm 01–06/10/2026 → mẫu nhỏ.

### 2.3 Chủ đề × Premium/Free (% feedback text của nhóm)

| Chủ đề | Free (n=7.539) | Premium (n=898) |
| --- | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 66,9% | 53,7% |
| Không phân loại được | 26,5% | 27,5% |
| Chất lượng audio & giọng đọc | 1,8% | 5,5% |
| Đề xuất tính năng / bổ sung | 1,6% | 5,5% |
| Lỗi kỹ thuật & hiệu năng | 1,2% | 5,3% |
| Độ khó & mức độ phù hợp trình độ | 1,6% | 1,0% |
| Người mới bắt đầu – thiếu nền tảng | 1,4% | 2,0% |
| Đáp án, chấm điểm & lời giải thích | 0,5% | 4,8% |
| Giá, Premium & giới hạn bản miễn phí | 0,7% | 1,1% |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,6% | 1,9% |
| Nhận diện phát âm, ghi âm & luyện nói | 0,4% | 3,5% |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 0,3% | 2,6% |
| Tự nhận xét năng lực / kết quả của bản thân | 0,4% | 0,2% |
| Dịch thuật & ngôn ngữ hiển thị | 0,2% | 1,1% |
| Quảng cáo | 0,2% | 0,2% |
| Tài khoản, đăng nhập & kích hoạt gói | 0,1% | 0,8% |

## 3. Chi tiết từng chủ đề + trích dẫn tiêu biểu

### 3.1 Khen ngợi / đánh giá tích cực — 5.523 feedback (65,5%)

*Phạm vi:* Khen chung (tốt, hay, hữu ích, dễ hiểu, giúp ôn thi), kể cả câu ngắn kiểu "ok", "good", "bagus", "很好".

- Phân bố rating: 1★ 2,6%, 2★ 1,3%, 3★ 4,3%, 4★ 12,9%, 5★ 78,8%; rating TB 4,64.
- Theo feature: `exam` 2.808, `listen_practice` 844, `hskArena` 774, `practice` 447, `theory` 348, `dictionary` 188, `pronunciation` 46, `pdf` 31, `hskk` 22, `ai_chatbot` 15.
- Premium: 482 (8,7%); Free: 5.041.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (63), Người mới bắt đầu – thiếu nền tảng (36), Đáp án, chấm điểm & lời giải thích (33).

Trích dẫn tiêu biểu:

- "good just as like real HSK test but the Writing Hanzi part could be improved by writing strokes with our hands instead of typing" — 03/04/2026 · en · `exam` · 4★ · Free
- "mình thấy thêm phần nghe vào mỗi lần học từ để tăng độ nghe và ghi nhớ từ sẽ hay hơn. kiểu bấm vô từ đó là nghe máy đọc 1 lần vậyyy. sẽ khiến nhớ lâu hơn và bít cách phát âm luôn" — 06/03/2026 · vi · `pronunciation` · 4★ · Premium
- "hay, hợp lý ,hơi khó một chút với tôi vì tôi ko biết lắm về tiếng trung hãy cho thêm những từ hay dùng ngoài đời và đi du học , tôi có ý định đi du học đó" — 16/09/2026 · vi · `theory` · 5★ · Free
- "Giúp nhớ mặt chữ tốt, nếu có phần luyện viết tay nhanh thì tuyệt vời hơn nữa. Mình muốn luyện, nhận biết chữ thông qua viết tay." — 28/07/2026 · vi · `theory` · 4★ · Premium
- "mình thấy giai đoạn đầu học rất tuyệt vời, mới trải nghiệm nên về sau không biết sẽ như nào, nhưng hiện tại thì trộm vía là ok lắm" — 17/09/2026 · vi · `theory` · 5★ · Free
- "Tôi cảm thấy rất hài lòng với HSK nó đã giúp tôi học được rất nhiều từ tiếng Trung và cả ước mơ đỗ đại học Trùng Khánh của tôi" — 09/01/2026 · vi · `hskArena` · 5★ · Free
- "cá nhân mình thấy học rất tốt vì với flashcard đọc qua chúng ta sẽ đến với phần khác giúp biến trí nhớ ngắn hạn thành trí nhớ dai như đỉa ấy." — 19/02/2026 · vi · `theory` · 5★ · Free
- "This is a very good app for learning it helps a lot with practicing my Chinese well and I even heard words I haven’t studied or heard before" — 01/06/2026 · en · `exam` · 4★ · Free
- "áp ok đề ra câu hỏi hay với áp dụng cao vào việc học của mình có chấm và thi HSK tiện lợi ngay trên máy chỉ cần ở nhà học mình rất ương ý" — 15/06/2026 · vi · `practice` · 4★ · Free
- "App này rất hiệu quả để tôi có thể nhớ được mặt chữ, pinyin, và cách đọc đủ tất cả kĩ năng nghe nói đọc viết. Có thể thi thử như khi đi thi thật. Tóm lại app này rất tốt và hiệu quả" — 11/03/2026 · vi · `practice` · 5★ · Free
- "tôi cảm thấy vẫn chưa khám phá ra hết dc khả năng học của nó .nhưng làm thử bài ktra thì khá hài lòng về dạng đề cx như í nghia của đề" — 06/09/2026 · vi · `exam` · 4★ · Free
- "rất tốt rất đáng học để cải tiện tiếng trung của bản thân mình rất hài lòng về chất lượng bài nghe này rất hài lòng về migii HSK" — 09/03/2026 · vi · `listen_practice` · 5★ · Free

### 3.2 Không phân loại được — 2.244 feedback (26,6%)

*Phạm vi:* Ký tự ngẫu nhiên, chỉ có số (vd điểm mục tiêu "200"), chào hỏi, câu không liên quan, hoặc ngôn ngữ/cách diễn đạt mà bộ luật không bắt được.

- Phân bố rating: 1★ 10,1%, 2★ 4,6%, 3★ 11,7%, 4★ 16,6%, 5★ 57,0%; rating TB 4,06.
- Theo feature: `exam` 1.181, `listen_practice` 356, `hskArena` 239, `practice` 181, `theory` 133, `dictionary` 71, `pronunciation` 37, `ai_chatbot` 16, `pdf` 14, `hskk` 14, `ai_writing` 2.
- Premium: 247 (11,0%); Free: 1.997.
- Trong đó: chỉ là số 510; ≤ 2 ký tự 389.

Trích dẫn tiêu biểu:

- "Đấu trường sẽ giúp các bạn có thêm cơ hội để tạo cho mình cái kiến thức và cái cơ hội để học tập và tìm hiểu thêm những cơ hội mới" — 15/09/2026 · vi · `hskArena` · 5★ · Free
- "I could not understand how to anser some of the questions. with the listening. i did not understand why the pictures where there." — 05/04/2026 · nb · `exam` · 2★ · Free
- "sometimes it shows vietnam letter instead of English I can not understand. You should fix this issue." — 09/07/2026 · ja · `listen_practice` · 3★ · Premium
- "t thấy ứng dụng này giúp chúng tớ rèn luyện đk tinh thần thi chứng chỉ cũng như kinh nghiệm" — 14/09/2026 · vi · `hskArena` · 4★ · Free
- "chuyển sang câu hỏi tiếp theo thì chỉ tự đọc vài còn lại thì phải tự ấn nó mới đọc" — 09/08/2026 · vi · `exam` · 4★ · Free
- "cách nào, khi học nói có thể hiện ra những chữ mà họ nói. Giống như phần luyện phát âm trong từ mới không shop ơi." — 17/06/2026 · vi · `hskk` · 4★ · Premium

### 3.3 Chất lượng audio & giọng đọc — 184 feedback (2,2%)

*Phạm vi:* Audio rè/nhỏ/to nhỏ thất thường, giọng AI/robot, tốc độ đọc, audio không phát, audio không khớp script/đáp án.

- Phân bố rating: 1★ 13,6%, 2★ 9,8%, 3★ 31,5%, 4★ 28,8%, 5★ 16,3%; rating TB 3,24.
- Theo feature: `listen_practice` 110, `hskArena` 22, `exam` 18, `pronunciation` 13, `theory` 13, `dictionary` 5, `practice` 2, `hskk` 1.
- Premium: 49 (26,6%); Free: 135.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (22), Lỗi kỹ thuật & hiệu năng (17), Nhận diện phát âm, ghi âm & luyện nói (15).

Trích dẫn tiêu biểu:

- "thêm trong flashcash ôn từ vựng thêm phần ôn tất cả các từ vựng trong cấp độ đó cho tiện, và với cả lúc mà giải thích các câu mình muốn dễ dàng sao chép cả câu lại cho tiện, không có hiệu ứng âm thanh" — 22/04/2026 · vi · `dictionary` · 3★ · Premium
- "nếu có âm thanh thể hiện phát âm đúng hay sai hoặc chấm điểm AI mức độ phát âm đúng thì sẽ phù hợp hơn, và nếu phát âm sai thì cần hiện được cả giải thích pinyin tại sao sai" — 04/06/2026 · vi · `pronunciation` · 4★ · Premium
- "it's good although when i type in a word or letter answer to change it by other when i select another answer it usually select the word to listen pronunciation , better to add a button for that" — 11/05/2026 · es · `exam` · 4★ · Free
- "load lâu quá ạ, mic thu âm hơi kém, bản thân mình thử app khác thì hoàn toàn đúng nhưng bên mình đọc mỏi mồm luôn vẫn không load được từ ấy ạ" — 06/06/2026 · vi · `pronunciation` · 3★ · Premium
- "chữ thì bé tí, phần nói đọc rõ là đúng nhất là từ xin chào và tạm biệt mà vẫn ko chấp nhận, ko cho qua điểm. ko hiểu. Chữ quá nhỏ" — 11/01/2026 · vi · `pronunciation` · 1★ · Premium
- "some audios are starting with silence or a space between two voice actors are too long" — 18/08/2026 · ja · `listen_practice` · 4★ · Free
- "chỉnh lại phần tốc độ nghe (mặc dù đã chỉnh tốc độ rồi nhưng vẫn có lúc nhanh lúc chậm)" — 10/01/2026 · en · `hskArena` · 4★ · Free
- "không tốt lắm, giọng nói của 1 số chỗ rất tệ và không chuẩn, hình ảnh bóng rổ nhưng khi dịch lại nói bóng đá" — 06/06/2026 · vi · `listen_practice` · 2★ · Free
- "Âm thanh quá nhỏ, không đều, lúc lớn lúc nhỏ. Phần câu hỏi bị thiếu làm không biết chủ đề đang hỏi là gì để chọn đáp án." — 07/04/2026 · vi · `listen_practice` · 3★ · Premium
- "âm thanh lúc to lúc nhỏ, lúc đọc chậm đọc nhanh, các câu lặp lại giữa các bài khảo sát nhiều, hình ảnh load chậm" — 16/04/2026 · vi · `listen_practice` · 3★ · Premium
- "Nhìn chung ổn nhưng có một vài câu lỗi không phát ra âm thanh, cũng như ấn nút “play” cũng không bật được" — 14/01/2026 · en · `listen_practice` · 4★ · Free
- "hy vọng ap có thể giảm độ khó xuống, do mình là người mới vào hoàn toàn chưa biết tiếng Trung" — 05/08/2026 · vi · `listen_practice` · 4★ · Free

### 3.4 Đề xuất tính năng / bổ sung — 169 feedback (2,0%)

*Phạm vi:* Mong muốn cụ thể: flashcard, gõ/viết tay, bút cảm ứng, video chữa đề, đọc tự động, lưu từ, xem lại bài, chia section, offline...

- Phân bố rating: 1★ 5,3%, 2★ 3,0%, 3★ 20,1%, 4★ 27,8%, 5★ 43,8%; rating TB 4,02.
- Theo feature: `exam` 43, `theory` 35, `listen_practice` 34, `practice` 20, `hskArena` 19, `pronunciation` 8, `dictionary` 6, `hskk` 2, `ai_chatbot` 1, `pdf` 1.
- Premium: 49 (29,0%); Free: 120.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (63), Người mới bắt đầu – thiếu nền tảng (39), Đáp án, chấm điểm & lời giải thích (18).

Trích dẫn tiêu biểu:

- "thêm trong flashcash ôn từ vựng thêm phần ôn tất cả các từ vựng trong cấp độ đó cho tiện, và với cả lúc mà giải thích các câu mình muốn dễ dàng sao chép cả câu lại cho tiện, không có hiệu ứng âm thanh" — 22/04/2026 · vi · `dictionary` · 3★ · Premium
- "mình thấy thêm phần nghe vào mỗi lần học từ để tăng độ nghe và ghi nhớ từ sẽ hay hơn. kiểu bấm vô từ đó là nghe máy đọc 1 lần vậyyy. sẽ khiến nhớ lâu hơn và bít cách phát âm luôn" — 06/03/2026 · vi · `pronunciation` · 4★ · Premium
- "good just as like real HSK test but the Writing Hanzi part could be improved by writing strokes with our hands instead of typing" — 03/04/2026 · en · `exam` · 4★ · Free
- "nên có thể chế độ nhân vào thì hiện ra nghĩ của từ đó, với nên lồng phát âm tự nhiên, phát âm trong máy đang nghe như gg k được tự nhiên lắm" — 31/07/2026 · vi · `theory` · 3★ · Premium
- "vì mình là người mới học nên khi nghe cũng không hiểu gì, với cả mình chưa biết cách sử dụng app, mong bn giúp đỡ và hướng dẫn" — 29/05/2026 · vi · `listen_practice` · 4★ · Free
- "Nên có app trên Macbook, ipad để dễ học ở bất cứ thiết bị nào. Hiện chỉ có điện thoại, đăng nhập bằng Macbook nhưng giao diện điện thoại, chữ rất nhỏ." — 01/05/2026 · vi · `theory` · 3★ · Premium
- "I got a perfect score, but the app says, “Your results are not very good.” This is confusing. If I got everything correct, I don’t know what I’m supposed to improve. Please fix this message." — 06/08/2026 · ja · `practice` · 1★ · Premium
- "từ vựng hiện ở ngoài màn hình gọi là tiện ích màn hình, hiện tại không chọn được bộ từ vựng cấp độ mong muốn để hiển thị" — 29/07/2026 · vi · `dictionary` · 4★ · Premium
- "Mình thấy khá ưng nha. Rất là tốt lunn á. Bài có sửa lại đáp án nên dễ hiểu. Rất nên tải!!!!!!" — 25/07/2026 · vi · `exam` · 4★ · Free
- "Trong phần từ vựng nên bổ sung thêm phát âm để biết từ đó đọc ntn, đồng thời thêm nghĩa hán việt ở dưới thì sẽ tốt hơn" — 13/02/2026 · vi · `practice` · 4★ · Premium
- "vì có nhiều chữ có cách đọc giống nhau nên khi đọc đúng nhưng hiện ra chữ khác nên vẫn bị sai" — 13/06/2026 · vi · `pronunciation` · 4★ · Free
- "những từ có phát âm giống nhau thì AI sẽ không biết là nói đến từ nào nên không thể trả lời đúng như vậy" — 07/09/2026 · vi · `pronunciation` · 4★ · Premium

### 3.5 Lỗi kỹ thuật & hiệu năng — 135 feedback (1,6%)

*Phạm vi:* Bug, lag, crash, đơ, không tải/không hiển thị câu hỏi–hình–audio, mất/không lưu tiến độ, lỗi trên web/PC.

- Phân bố rating: 1★ 25,9%, 2★ 14,1%, 3★ 20,7%, 4★ 27,4%, 5★ 11,9%; rating TB 2,85.
- Theo feature: `listen_practice` 34, `hskArena` 27, `exam` 25, `theory` 13, `practice` 13, `pronunciation` 9, `dictionary` 7, `hskk` 5, `pdf` 1, `ai_chatbot` 1.
- Premium: 48 (35,6%); Free: 87.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (19), Chất lượng audio & giọng đọc (17), UX/UI, hướng dẫn sử dụng & hiển thị thiết bị (9).

Trích dẫn tiêu biểu:

- "app có nhiều chỗ hình như bị bugs. ví dụ khi làm sai, muốn làm lại những câu sai thì hệ thống không cho làm, và cứ báo là số câu bị lỗi không đủ. vui lòng coi lại ạ." — 26/04/2026 · en · `practice` · 3★ · Premium
- "load lâu quá ạ, mic thu âm hơi kém, bản thân mình thử app khác thì hoàn toàn đúng nhưng bên mình đọc mỏi mồm luôn vẫn không load được từ ấy ạ" — 06/06/2026 · vi · `pronunciation` · 3★ · Premium
- "lưu từ mới chưa thuận tiện còn quá nhiều thao tác thừa và đôi khi app lỗi không chọn tiêu đề được mà mỗi lần lưu mỗi lần chọn mà bị lỗi hoài. bài kiểm tra làm sai mà chấm đúng hoài hihi" — 01/02/2026 · vi · `practice` · 2★ · Free
- "âm thanh lúc to lúc nhỏ, lúc đọc chậm đọc nhanh, các câu lặp lại giữa các bài khảo sát nhiều, hình ảnh load chậm" — 16/04/2026 · vi · `listen_practice` · 3★ · Premium
- "phần kiểm tra nói toàn bị lỗi, nhưng từ đồng âm thì toàn nhận sai mặt chữ hán rồi báo đỏ là sao" — 12/04/2026 · vi · `theory` · 3★ · Premium
- "áaaaa, sao nó không hiện vâu hỏi mà thời gian cứ trôi đi vậy, ko có cái gì làm luôn á!😭" — 10/04/2026 · zh · `hskArena` · 1★ · Free
- "Nhìn chung ổn nhưng có một vài câu lỗi không phát ra âm thanh, cũng như ấn nút “play” cũng không bật được" — 14/01/2026 · en · `listen_practice` · 4★ · Free
- "từ vựng hiện ở ngoài màn hình gọi là tiện ích màn hình, hiện tại không chọn được bộ từ vựng cấp độ mong muốn để hiển thị" — 29/07/2026 · vi · `dictionary` · 4★ · Premium
- "có 1 số từ không biết mình nhấp vào để xem nghĩa của từ đó có nghĩa là gò mà toàn ra null không à" — 31/08/2026 · vi · `listen_practice` · 2★ · Premium
- "phát âm xong có hiện phần trăm đúng sai thì tốt. đây phát âm sai không hiện gì cả còn tưởng là app không nghe được" — 15/08/2026 · vi · `pronunciation` · 3★ · Premium
- "phần luyện tập ngữ pháp tôi thấy có bài tập luyện tập nhưng tôi không vào được" — 16/01/2026 · vi · `pronunciation` · 1★ · Premium
- "ko nói đc nó cứ hiện bị lỗi mà bắt nạo tiền để nâng cấp" — 09/08/2026 · vi · `theory` · 1★ · Free

### 3.6 Độ khó & mức độ phù hợp trình độ — 131 feedback (1,6%)

*Phạm vi:* Đề quá khó/quá dễ, không đúng level (vd kanji vượt N5/N4), độ khó không đồng đều.

- Phân bố rating: 1★ 16,8%, 2★ 6,1%, 3★ 19,8%, 4★ 20,6%, 5★ 36,6%; rating TB 3,54.
- Theo feature: `exam` 78, `listen_practice` 25, `hskArena` 16, `dictionary` 7, `practice` 3, `theory` 2.
- Premium: 9 (6,9%); Free: 122.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (20), Chất lượng audio & giọng đọc (11), Người mới bắt đầu – thiếu nền tảng (8).

Trích dẫn tiêu biểu:

- "I like to study Chinese every day,the Chinese is important for students,make a good idea ,important for future.I think it’s difficult but we are good experienced for students .my family and k love it." — 13/06/2026 · en · `hskArena` · 1★ · Free
- "thêm trong flashcash ôn từ vựng thêm phần ôn tất cả các từ vựng trong cấp độ đó cho tiện, và với cả lúc mà giải thích các câu mình muốn dễ dàng sao chép cả câu lại cho tiện, không có hiệu ứng âm thanh" — 22/04/2026 · vi · `dictionary` · 3★ · Premium
- "từ vựng hiện ở ngoài màn hình gọi là tiện ích màn hình, hiện tại không chọn được bộ từ vựng cấp độ mong muốn để hiển thị" — 29/07/2026 · vi · `dictionary` · 4★ · Premium
- "tôi rất hài đề thi rất sát và tôi cảm nhận được rất khó tôi cần luyện tập nhiều hơn mỗi ngày để có" — 13/09/2026 · vi · `exam` · 3★ · Free
- "câu hỏi khó quá,tôi là người mới bắt đầu nên toàn phải nhờ AI làm.Đó là ý kiến của tôi." — 30/07/2026 · vi · `listen_practice` · 4★ · Free
- "rất tốt nhưng có thể học từ cơ bản ko chứ rất khó với mình 10 tuổi chưa biết tiếng trung ạ cảm ơn ạ" — 11/06/2026 · vi · `exam` · 1★ · Free
- "nghe hơi khó vì giọng hơi luyến điệu quá giọng thẳng chút thì dễ nghe. hơn" — 25/08/2026 · vi · `listen_practice` · 3★ · Free
- "I face some difficulties with speakers' pronunciation" — 07/01/2026 · en · `listen_practice` · 3★ · Free
- "Câu hỏi khó nghe, đoạn nghe bị ngắn, không đủ ý." — 07/04/2026 · vi · `exam` · 3★ · Premium
- "có mấy câu giống nhau khó nghe ra đúng hay sai" — 03/04/2026 · vi · `listen_practice` · 4★ · Free
- "bài nghe tương đối ổn hơi khó lướt và bấm đáp án một chút" — 09/09/2026 · vi · `listen_practice` · 4★ · Free
- "một số giọng đọc như giọng google, nghe rất khó" — 14/04/2026 · vi · `listen_practice` · 3★ · Free

### 3.7 Người mới bắt đầu – thiếu nền tảng — 126 feedback (1,5%)

*Phạm vi:* User mới học, chưa biết chữ (bảng chữ cái, hiragana/kanji, pinyin), muốn học từ cơ bản/có phiên âm trước khi làm đề.

- Phân bố rating: 1★ 14,3%, 2★ 8,7%, 3★ 19,0%, 4★ 23,0%, 5★ 34,9%; rating TB 3,56.
- Theo feature: `exam` 47, `listen_practice` 29, `theory` 18, `hskArena` 16, `practice` 10, `dictionary` 4, `pronunciation` 2.
- Premium: 18 (14,3%); Free: 108.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (39), Khen ngợi / đánh giá tích cực (36), Đáp án, chấm điểm & lời giải thích (9).

Trích dẫn tiêu biểu:

- "cx đc nhưng các bn pk làm thế nào để mọi người cùng hiểu và cùng nhớ,tui thấy các bn làm thế này thì người mới ko thể học được tốt hơn mà làm cho họ nản chí đó, vậy nên các bạn làm cho nó chi tiết hơn" — 14/03/2026 · vi · `hskArena` · 5★ · Free
- "vì mình là người mới học nên khi nghe cũng không hiểu gì, với cả mình chưa biết cách sử dụng app, mong bn giúp đỡ và hướng dẫn" — 29/05/2026 · vi · `listen_practice` · 4★ · Free
- "nếu có âm thanh thể hiện phát âm đúng hay sai hoặc chấm điểm AI mức độ phát âm đúng thì sẽ phù hợp hơn, và nếu phát âm sai thì cần hiện được cả giải thích pinyin tại sao sai" — 04/06/2026 · vi · `pronunciation` · 4★ · Premium
- "App này rất hiệu quả để tôi có thể nhớ được mặt chữ, pinyin, và cách đọc đủ tất cả kĩ năng nghe nói đọc viết. Có thể thi thử như khi đi thi thật. Tóm lại app này rất tốt và hiệu quả" — 11/03/2026 · vi · `practice` · 5★ · Free
- "nghe rõ ràng,đề thi khá kho so với tôi nhưng đây cũng là một trải nghiệm rất thú vị,kiến thức khá đầy đủ,giúp tôi hình thành và làm quen với nhiều kĩ năng mới" — 14/01/2026 · zh · `exam` · 5★ · Free
- "cũng có chữ tôi mới học nhưng cũng có chữ tôi chưa học tôi cũng có thể dựa theo nội dung của câu mà dịch ra và hiểu nó cũng không quá khó so với mức độ mà tôi đang đạt được ở hsk1" — 07/01/2026 · vi · `exam` · 5★ · Free
- "đề quá với khả năng mới vào còn chưa hiểu nhiều phải có các cách đọc và nếu thêm lời giải tiếng Việt" — 21/03/2026 · vi · `exam` · 2★ · Free
- "bài khảo sát rất hay nhưng tôi k làm tốt lắm tôi chỉ biết đọc pinyin chứ k nhớ mặt chữ Hán" — 18/09/2026 · vi · `hskArena` · 2★ · Free
- "cảm nhận của tôi thấy rất tốt nha …mặc dù có một số chỗ mình chx hiểu lắm nhưng app đã làm rất tốt rồi" — 27/02/2026 · vi · `hskArena` · 5★ · Free
- "là ng mới bắt đầu học mình vẫn không hiểu và chx bt phát âm nhưng rất hay toi rất thích" — 11/05/2026 · vi · `exam` · 1★ · Free
- "phần nghe tốt, nhưng mình muốn thêm giải thích từ vựng mới thì học thêm nhiều nữa" — 11/08/2026 · vi · `listen_practice` · 5★ · Premium
- "tôi chỉ mới học thôi nên chưa biết lắm nhưng tôi thấy trải nghiệm này rất thú vị!" — 25/05/2026 · vi · `exam` · 1★ · Free

### 3.8 Đáp án, chấm điểm & lời giải thích — 78 feedback (0,9%)

*Phạm vi:* Đáp án sai/không khớp, chọn đúng mà báo sai, chấm điểm (viết/nói) khó hiểu, thiếu hoặc giải thích chưa rõ, AI giải thích lan man.

- Phân bố rating: 1★ 29,5%, 2★ 14,1%, 3★ 12,8%, 4★ 23,1%, 5★ 20,5%; rating TB 2,91.
- Theo feature: `exam` 18, `listen_practice` 14, `practice` 10, `ai_chatbot` 9, `theory` 7, `hskk` 7, `dictionary` 5, `pronunciation` 4, `hskArena` 3, `pdf` 1.
- Premium: 43 (55,1%); Free: 35.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (33), Đề xuất tính năng / bổ sung (18), Người mới bắt đầu – thiếu nền tảng (9).

Trích dẫn tiêu biểu:

- "it's good although when i type in a word or letter answer to change it by other when i select another answer it usually select the word to listen pronunciation , better to add a button for that" — 11/05/2026 · es · `exam` · 4★ · Free
- "nếu có âm thanh thể hiện phát âm đúng hay sai hoặc chấm điểm AI mức độ phát âm đúng thì sẽ phù hợp hơn, và nếu phát âm sai thì cần hiện được cả giải thích pinyin tại sao sai" — 04/06/2026 · vi · `pronunciation` · 4★ · Premium
- "thêm trong flashcash ôn từ vựng thêm phần ôn tất cả các từ vựng trong cấp độ đó cho tiện, và với cả lúc mà giải thích các câu mình muốn dễ dàng sao chép cả câu lại cho tiện, không có hiệu ứng âm thanh" — 22/04/2026 · vi · `dictionary` · 3★ · Premium
- "tại sao bài thi của tôi k được chấm điểm phần thi viết? mặc dù đã có vip nhưng tôi đã mua thêm 100k cho bài thi nhưng k được chấm điểm đàng hoàng sao?" — 01/09/2026 · vi · `exam` · 1★ · Premium
- "lm sai thì phải tự tìm lời giải,ko bt mình sai ở đâu.mở phần giải thích thì hiển thị phần giải thích AI mà ko phải lời giải thích cần bt.Phần giải thích AI còn phải đặt câu hỏi,ko phải ‘GIẢI THÍCH’" — 30/03/2026 · vi · `practice` · 1★ · Free
- "I got a perfect score, but the app says, “Your results are not very good.” This is confusing. If I got everything correct, I don’t know what I’m supposed to improve. Please fix this message." — 06/08/2026 · ja · `practice` · 1★ · Premium
- "bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how to explain my disappointment in the ai. Everything I answer" — 25/09/2026 · en · `hskk` · 1★ · Premium
- "mình muốn có pinyin (có thể lựa chọn bật/ tắt pinyin) và đọc từ mỗi lần ấn vào từ để chọn đáp án" — 09/07/2026 · en · `theory` · 4★ · Premium
- "tiêu mục nghe và nhắc lại nhưng không có tiếng để nghe, không thấy chấm điểm phát âm" — 25/09/2026 · vi · `pronunciation` · 1★ · Premium
- "chatbox phí tiền vãi. phần giải thích ai con chatbox không tự động hiểu mà phải giải thích lại ngữ cảnh câu hỏi cho nó" — 13/07/2026 · vi · `ai_chatbot` · 1★ · Premium
- "Âm thanh quá nhỏ, không đều, lúc lớn lúc nhỏ. Phần câu hỏi bị thiếu làm không biết chủ đề đang hỏi là gì để chọn đáp án." — 07/04/2026 · vi · `listen_practice` · 3★ · Premium
- "cần cải thiện khi ng dùng chưa nộp bài thấy có tích sai đỏ ng dùng cũng nhìn thấy đáp án" — 24/07/2026 · vi · `practice` · 1★ · Free

### 3.9 Giá, Premium & giới hạn bản miễn phí — 63 feedback (0,7%)

*Phạm vi:* Phải trả phí/nhiều nội dung bị khóa, bản free quá ít, giá cao (đặc biệt với học sinh), muốn miễn phí/xem quảng cáo để mở.

- Phân bố rating: 1★ 17,5%, 2★ 3,2%, 3★ 6,3%, 4★ 12,7%, 5★ 60,3%; rating TB 3,95.
- Theo feature: `exam` 25, `practice` 8, `listen_practice` 7, `theory` 6, `hskArena` 6, `hskk` 6, `dictionary` 2, `ai_chatbot` 1, `pdf` 1, `pronunciation` 1.
- Premium: 10 (15,9%); Free: 53.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (26), Đề xuất tính năng / bổ sung (9), Lỗi kỹ thuật & hiệu năng (4).

Trích dẫn tiêu biểu:

- "tại sao bài thi của tôi k được chấm điểm phần thi viết? mặc dù đã có vip nhưng tôi đã mua thêm 100k cho bài thi nhưng k được chấm điểm đàng hoàng sao?" — 01/09/2026 · vi · `exam` · 1★ · Premium
- "bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how to explain my disappointment in the ai. Everything I answer" — 25/09/2026 · en · `hskk` · 1★ · Premium
- "chatbox phí tiền vãi. phần giải thích ai con chatbox không tự động hiểu mà phải giải thích lại ngữ cảnh câu hỏi cho nó" — 13/07/2026 · vi · `ai_chatbot` · 1★ · Premium
- "cho học trải nghiệm miễn phí nhiều hơn, tạo điều kiện cho những người k có nhiều tài chính" — 30/07/2026 · vi · `exam` · 4★ · Free
- "3 lượt nhận xét cho tài khoản premium là hơi ít" — 03/05/2026 · en · `hskk` · 3★ · Premium
- "ko nói đc nó cứ hiện bị lỗi mà bắt nạo tiền để nâng cấp" — 09/08/2026 · vi · `theory` · 1★ · Free
- "lần đầu tiên trải nghiệm nhưng có nhiều mục mất tiền mới vào được." — 11/02/2026 · vi · `exam` · 4★ · Free
- "Lỗi âm thanh nghiêm trọng, tôi mua bản premium vĩnh viễn thấy thật lãng phí" — 18/05/2026 · vi · `listen_practice` · 1★ · Premium
- "cũng được nhưng cho miễn phí nhiều hơn" — 20/09/2026 · vi · `pronunciation` · 4★ · Free
- "nên mở khoá miễn phí nhiều bài hơn" — 28/07/2026 · vi · `listen_practice` · 3★ · Free
- "hy vọng bạn cho miễn phí thi bảm 3.0" — 22/06/2026 · vi · `exam` · 3★ · Free
- "không xứng đáng với giá tiền, tệ" — 19/03/2026 · vi · `exam` · 1★ · Premium

### 3.10 Số lượng, độ đa dạng & độ sát đề thật của nội dung — 60 feedback (0,7%)

*Phạm vi:* Câu hỏi lặp lại, ít đề/ít bài, nội dung sơ sài, không giống đề thi thật/official, muốn thêm đề & dạng bài.

- Phân bố rating: 1★ 10,0%, 2★ 6,7%, 3★ 16,7%, 4★ 10,0%, 5★ 56,7%; rating TB 3,97.
- Theo feature: `exam` 25, `listen_practice` 9, `hskArena` 8, `theory` 8, `practice` 6, `dictionary` 3, `hskk` 1.
- Premium: 17 (28,3%); Free: 43.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (13), Khen ngợi / đánh giá tích cực (12), Chất lượng audio & giọng đọc (4).

Trích dẫn tiêu biểu:

- "app có nhiều chỗ hình như bị bugs. ví dụ khi làm sai, muốn làm lại những câu sai thì hệ thống không cho làm, và cứ báo là số câu bị lỗi không đủ. vui lòng coi lại ạ." — 26/04/2026 · en · `practice` · 3★ · Premium
- "Các bạn có thể cho tôi làm những bài test để ôn thi chứng chỉ HSK bằng cách làm ra các bài test giồng theo form đề thi chứng chỉ HSK." — 28/06/2026 · vi · `hskArena` · 2★ · Free
- "âm thanh lúc to lúc nhỏ, lúc đọc chậm đọc nhanh, các câu lặp lại giữa các bài khảo sát nhiều, hình ảnh load chậm" — 16/04/2026 · vi · `listen_practice` · 3★ · Premium
- "không sao chép được từ vựng để ghi chú, không có mục lưu nhanh từ vựng để ôn lại" — 08/08/2026 · vi · `dictionary` · 1★ · Free
- "Câu hỏi khó nghe, đoạn nghe bị ngắn, không đủ ý." — 07/04/2026 · vi · `exam` · 3★ · Premium
- "Sà quá, i Sơ pháp ngữ không có phần tập luyện" — 12/07/2026 · vi · `theory` · 1★ · Premium
- "tôi muốn từ điển sát hơn với đề thi vs thực tế và sát giáo trình" — 09/04/2026 · vi · `dictionary` · 3★ · Free
- "không sát đề thi + âm thanh không chuẩn, giọng không thật" — 06/09/2026 · vi · `listen_practice` · 1★ · Free
- "cũng khá ok. nếu mà âm thanh phát âm có âm điệu giống thực tế hơn thì tốt" — 06/03/2026 · vi · `exam` · 4★ · Free
- "phần thi lộn xộn, lặp lại nhiều lần" — 08/07/2026 · vi · `exam` · 1★ · Premium
- "câu hỏi lặp đi lặp lại quad nhiều" — 16/01/2026 · zh · `theory` · 3★ · Premium
- "Đề thi hay, bám sát đề thi thật" — 19/06/2026 · vi · `exam` · 4★ · Free

### 3.11 Nhận diện phát âm, ghi âm & luyện nói — 59 feedback (0,7%)

*Phạm vi:* Micro/ghi âm không hoạt động, AI không nhận đúng phát âm, chấm phần nói chưa chuẩn, thiếu phần luyện nói.

- Phân bố rating: 1★ 30,5%, 2★ 13,6%, 3★ 23,7%, 4★ 16,9%, 5★ 15,3%; rating TB 2,73.
- Theo feature: `theory` 20, `pronunciation` 18, `hskk` 8, `exam` 5, `listen_practice` 4, `hskArena` 2, `practice` 1, `dictionary` 1.
- Premium: 31 (52,5%); Free: 28.
- Hay đi kèm chủ đề: Chất lượng audio & giọng đọc (15), Lỗi kỹ thuật & hiệu năng (9), UX/UI, hướng dẫn sử dụng & hiển thị thiết bị (8).

Trích dẫn tiêu biểu:

- "chữ thì bé tí, phần nói đọc rõ là đúng nhất là từ xin chào và tạm biệt mà vẫn ko chấp nhận, ko cho qua điểm. ko hiểu. Chữ quá nhỏ" — 11/01/2026 · vi · `pronunciation` · 1★ · Premium
- "Mấy cái từ có 1 âm tiết nói toàn không bắt được để kiểm tra thôi ạ, dù em nói chậm thì nó vẫn không nhận, chả hiểu sao, hét to thế rồi mà k đc, cứ nói 2 từ trở lên mới nhận đc chũ" — 17/02/2026 · vi · `theory` · 1★ · Premium
- "bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how to explain my disappointment in the ai. Everything I answer" — 25/09/2026 · en · `hskk` · 1★ · Premium
- "it's good although when i type in a word or letter answer to change it by other when i select another answer it usually select the word to listen pronunciation , better to add a button for that" — 11/05/2026 · es · `exam` · 4★ · Free
- "load lâu quá ạ, mic thu âm hơi kém, bản thân mình thử app khác thì hoàn toàn đúng nhưng bên mình đọc mỏi mồm luôn vẫn không load được từ ấy ạ" — 06/06/2026 · vi · `pronunciation` · 3★ · Premium
- "phần kiểm tra nói toàn bị lỗi, nhưng từ đồng âm thì toàn nhận sai mặt chữ hán rồi báo đỏ là sao" — 12/04/2026 · vi · `theory` · 3★ · Premium
- "vì có nhiều chữ có cách đọc giống nhau nên khi đọc đúng nhưng hiện ra chữ khác nên vẫn bị sai" — 13/06/2026 · vi · `pronunciation` · 4★ · Free
- "có một câu nghe trong bài giống như được thu âm từ bên ngoài vào, hơi cẩu thả trong quá trình đưa vào app." — 10/07/2026 · vi · `hskArena` · 3★ · Free

### 3.12 UX/UI, hướng dẫn sử dụng & hiển thị thiết bị — 48 feedback (0,6%)

*Phạm vi:* Khó dùng, không biết bắt đầu/dùng thế nào, giao diện chưa trực quan, chữ nhỏ/khó đọc, lỗi hiển thị iPad/PC/web, thao tác bút, nhắc nhở gây khó chịu.

- Phân bố rating: 1★ 18,8%, 2★ 8,3%, 3★ 25,0%, 4★ 16,7%, 5★ 31,2%; rating TB 3,33.
- Theo feature: `exam` 13, `listen_practice` 8, `theory` 8, `hskk` 5, `dictionary` 5, `practice` 5, `pronunciation` 2, `hskArena` 2.
- Premium: 23 (47,9%); Free: 25.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (18), Khen ngợi / đánh giá tích cực (15), Lỗi kỹ thuật & hiệu năng (9).

Trích dẫn tiêu biểu:

- "vì mình là người mới học nên khi nghe cũng không hiểu gì, với cả mình chưa biết cách sử dụng app, mong bn giúp đỡ và hướng dẫn" — 29/05/2026 · vi · `listen_practice` · 4★ · Free
- "On iPad, the Back button in the top-left overlaps with iOS 26 window controls, so I can’t tap it to return. I must restart the app each time, which is very frustrating." — 28/07/2026 · ja · `hskk` · 1★ · Premium
- "bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how to explain my disappointment in the ai. Everything I answer" — 25/09/2026 · en · `hskk` · 1★ · Premium
- "I got a perfect score, but the app says, “Your results are not very good.” This is confusing. If I got everything correct, I don’t know what I’m supposed to improve. Please fix this message." — 06/08/2026 · ja · `practice` · 1★ · Premium
- "chữ thì bé tí, phần nói đọc rõ là đúng nhất là từ xin chào và tạm biệt mà vẫn ko chấp nhận, ko cho qua điểm. ko hiểu. Chữ quá nhỏ" — 11/01/2026 · vi · `pronunciation` · 1★ · Premium
- "thêm trong flashcash ôn từ vựng thêm phần ôn tất cả các từ vựng trong cấp độ đó cho tiện, và với cả lúc mà giải thích các câu mình muốn dễ dàng sao chép cả câu lại cho tiện, không có hiệu ứng âm thanh" — 22/04/2026 · vi · `dictionary` · 3★ · Premium
- "it's good although when i type in a word or letter answer to change it by other when i select another answer it usually select the word to listen pronunciation , better to add a button for that" — 11/05/2026 · es · `exam` · 4★ · Free
- "Nên có app trên Macbook, ipad để dễ học ở bất cứ thiết bị nào. Hiện chỉ có điện thoại, đăng nhập bằng Macbook nhưng giao diện điện thoại, chữ rất nhỏ." — 01/05/2026 · vi · `theory` · 3★ · Premium

### 3.13 Tự nhận xét năng lực / kết quả của bản thân — 32 feedback (0,4%)

*Phạm vi:* Không phải đánh giá app: "mình còn kém", "cần cố gắng", "chưa thuộc từ", điểm chưa như mong muốn (popup hiện sau khi làm bài).

- Phân bố rating: 1★ 25,0%, 2★ 21,9%, 3★ 12,5%, 4★ 12,5%, 5★ 28,1%; rating TB 2,97.
- Theo feature: `exam` 18, `hskArena` 8, `listen_practice` 4, `practice` 1, `dictionary` 1.
- Premium: 2 (6,2%); Free: 30.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (6), Độ khó & mức độ phù hợp trình độ (5), Đề xuất tính năng / bổ sung (3).

Trích dẫn tiêu biểu:

- "để có một đấu trường HSK tuyệt vời như thế này rất nhiều công sức và sự quyết tâm và cố gắng để làm nên mình rất hài lòng" — 12/07/2026 · vi · `hskArena` · 5★ · Free
- "tôi rất hài đề thi rất sát và tôi cảm nhận được rất khó tôi cần luyện tập nhiều hơn mỗi ngày để có" — 13/09/2026 · vi · `exam` · 3★ · Free
- "tôi cảm thấy rất tốt nma tôi cần phải luyện tập nhiều tgêm một chút nữa" — 14/06/2026 · vi · `hskArena` · 5★ · Free
- "cũng không quá hài lòng về đáp án của bản thân" — 07/05/2026 · vi · `exam` · 2★ · Free
- "bt đc yếu ở đâu cần học thêm chỗ nào khá hữu íc" — 14/08/2026 · vi · `hskArena` · 5★ · Free
- "mình chx nhớ từ mới cho lắm nên có nhiều câu mình làm bừa" — 13/01/2026 · vi · `exam` · 1★ · Free
- "đề thi rất khó nhưng mà em sẽ cố gắng nỗ lực tiếng trung lẫn tiếng anh" — 14/01/2026 · vi · `exam` · 3★ · Free
- "khá oke, nma hơi nhanh 1 chút, chắc do trình mk gà nên thấy vậy 🥹🥹🥹" — 09/04/2026 · vi · `listen_practice` · 4★ · Free

### 3.14 Dịch thuật & ngôn ngữ hiển thị — 26 feedback (0,3%)

*Phạm vi:* Bản dịch sai/thiếu (Thái, Indonesia, Trung, Nga, Anh...), app hiện sai ngôn ngữ đã chọn, muốn có giải thích bằng tiếng mẹ đẻ.

- Phân bố rating: 1★ 7,7%, 2★ 23,1%, 3★ 19,2%, 4★ 11,5%, 5★ 38,5%; rating TB 3,50.
- Theo feature: `practice` 6, `listen_practice` 5, `exam` 4, `hskArena` 4, `dictionary` 3, `theory` 2, `pronunciation` 1, `ai_chatbot` 1.
- Premium: 10 (38,5%); Free: 16.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (6), Người mới bắt đầu – thiếu nền tảng (4), Đề xuất tính năng / bổ sung (3).

Trích dẫn tiêu biểu:

- "Even though I set the language to Japanese, everything appeared in Vietnamese, so I had no idea what the instructions were saying." — 26/07/2026 · ja · `hskArena` · 2★ · Premium
- "chất lượng ko đồng đều, Có từ dịch rất kỹ nhưng có từ dịch rất qua loa, có từ có nghĩa tiếng Anh nhưng cũng có từ có cả tiếng Anh và tiếng Việt, 1 số từ còn chưa được chuẩn xác" — 11/09/2026 · en · `dictionary` · 3★ · Premium
- "I am liking some of the app, but there are a lot of parts that I can't read because it's not in my selected language (English) nor is it in Chinese." — 13/03/2026 · en · `hskArena` · 2★ · Free
- "không tốt lắm, giọng nói của 1 số chỗ rất tệ và không chuẩn, hình ảnh bóng rổ nhưng khi dịch lại nói bóng đá" — 06/06/2026 · vi · `listen_practice` · 2★ · Free
- "đề quá với khả năng mới vào còn chưa hiểu nhiều phải có các cách đọc và nếu thêm lời giải tiếng Việt" — 21/03/2026 · vi · `exam` · 2★ · Free
- "there are some words not translated, defined and some errros here and there but overall app is really helpful" — 11/05/2026 · en · `listen_practice` · 3★ · Premium
- "Cần có thêm phần dịch nghĩa cho người mới học" — 31/01/2026 · vi · `practice` · 4★ · Free
- "does not give insight in what words mean what in english" — 02/01/2026 · en · `practice` · 2★ · Free

### 3.15 Quảng cáo — 15 feedback (0,2%)

*Phạm vi:* Quảng cáo nhiều/gây gián đoạn, khó tắt, vẫn thấy quảng cáo dù đã trả phí.

- Phân bố rating: 1★ 6,7%, 2★ 26,7%, 3★ 6,7%, 4★ 26,7%, 5★ 33,3%; rating TB 3,53.
- Theo feature: `practice` 6, `exam` 4, `listen_practice` 3, `theory` 1, `dictionary` 1.
- Premium: 2 (13,3%); Free: 13.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (3), Đề xuất tính năng / bổ sung (2), Giá, Premium & giới hạn bản miễn phí (2).

Trích dẫn tiêu biểu:

- "quảng cáo nhiều 😭😭; không có pháp âm" — 05/07/2026 · vi · `practice` · 2★ · Free
- "there very more publicity 🙄" — 22/01/2026 · fr · `theory` · 2★ · Free
- "quảng cáo nhiều lỗi nhiều" — 06/06/2026 · vi · `dictionary` · 1★ · Premium

### 3.16 Tài khoản, đăng nhập & kích hoạt gói — 13 feedback (0,2%)

*Phạm vi:* Không đăng nhập/đăng ký được, mất tài khoản khi đổi máy, đã thanh toán nhưng chưa mở khóa, lỗi thanh toán, quyền lợi gói không như kỳ vọng.

- Phân bố rating: 1★ 46,2%, 2★ 0,0%, 3★ 15,4%, 4★ 23,1%, 5★ 15,4%; rating TB 2,62.
- Theo feature: `hskk` 4, `exam` 3, `theory` 2, `hskArena` 1, `practice` 1, `pronunciation` 1, `listen_practice` 1.
- Premium: 7 (53,8%); Free: 6.
- Hay đi kèm chủ đề: Đáp án, chấm điểm & lời giải thích (4), Giá, Premium & giới hạn bản miễn phí (4), Nhận diện phát âm, ghi âm & luyện nói (3).

Trích dẫn tiêu biểu:

- "Nên có app trên Macbook, ipad để dễ học ở bất cứ thiết bị nào. Hiện chỉ có điện thoại, đăng nhập bằng Macbook nhưng giao diện điện thoại, chữ rất nhỏ." — 01/05/2026 · vi · `theory` · 3★ · Premium
- "Mấy cái từ có 1 âm tiết nói toàn không bắt được để kiểm tra thôi ạ, dù em nói chậm thì nó vẫn không nhận, chả hiểu sao, hét to thế rồi mà k đc, cứ nói 2 từ trở lên mới nhận đc chũ" — 17/02/2026 · vi · `theory` · 1★ · Premium
- "tại sao bài thi của tôi k được chấm điểm phần thi viết? mặc dù đã có vip nhưng tôi đã mua thêm 100k cho bài thi nhưng k được chấm điểm đàng hoàng sao?" — 01/09/2026 · vi · `exam` · 1★ · Premium
- "bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how to explain my disappointment in the ai. Everything I answer" — 25/09/2026 · en · `hskk` · 1★ · Premium
- "chỉnh lại phần tốc độ nghe (mặc dù đã chỉnh tốc độ rồi nhưng vẫn có lúc nhanh lúc chậm)" — 10/01/2026 · en · `hskArena` · 4★ · Free

## Phụ lục – Toàn bộ feedback text rating 1–2★ (488 / 761 dòng)

Rút gọn: bỏ 273 dòng ≤ 3 ký tự hoặc chỉ có số; mỗi nội dung cắt tối đa 140 ký tự; PII đã che; **không dịch** (xem bản dịch ở các trích dẫn mục 3). Sắp theo feature rồi ngày. Định dạng: `DD/MM/YYYY · country · rating · P(remium)/F(ree) · [mã chủ đề] · nội dung`.

Mã chủ đề: BUG = Lỗi kỹ thuật & hiệu năng, TK = Tài khoản, đăng nhập & kích hoạt gói, AU = Chất lượng audio & giọng đọc, NOI = Nhận diện phát âm, ghi âm & luyện nói, DA = Đáp án, chấm điểm & lời giải thích, DICH = Dịch thuật & ngôn ngữ hiển thị, KHO = Độ khó & mức độ phù hợp trình độ, ND = Số lượng, độ đa dạng & độ sát đề thật của nội dung, GIA = Giá, Premium & giới hạn bản miễn phí, QC = Quảng cáo, UX = UX/UI, hướng dẫn sử dụng & hiển thị thiết bị, MOI = Người mới bắt đầu – thiếu nền tảng, DX = Đề xuất tính năng / bổ sung, BT = Tự nhận xét năng lực / kết quả của bản thân, KHEN = Khen ngợi / đánh giá tích cực, ? = Không phân loại được.

**`exam`** (174)

- 02/01/2026 · vi · 1★ · F · [MOI/DX] · tôi mới học nên chưa biết nhiều lắm, thông cảm
- 03/01/2026 · vi · 1★ · F · [?] · k hài lòng
- 05/01/2026 · vi · 1★ · F · [KHEN] · tốt.
- 06/01/2026 · vi · 2★ · F · [?] · ko ổn
- 06/01/2026 · vi · 1★ · F · [?] · 你好我你
- 07/01/2026 · vi · 2★ · F · [KHO] · hơi khó
- 09/01/2026 · vi · 1★ · F · [?] · như lồ
- 11/01/2026 · vi · 1★ · F · [KHO] · cx hơi khó
- 11/01/2026 · vi · 2★ · F · [?] · để bth do mình kbt làm
- 13/01/2026 · en · 1★ · F · [DA/BT] · I'm not satisfied to my answers
- 13/01/2026 · vi · 1★ · F · [DX/BT] · mình chx nhớ từ mới cho lắm nên có nhiều câu mình làm bừa
- 14/01/2026 · vi · 1★ · F · [?] · rất thú vị
- 15/01/2026 · vi · 1★ · F · [BT] · mình học không tốt tuếng trung lắm
- 17/01/2026 · vi · 1★ · F · [?] · không biết
- 18/01/2026 · vi · 1★ · F · [?] · cũng cũng
- 19/01/2026 · vi · 2★ · F · [MOI] · mình mới học đến bài 2
- 19/01/2026 · en · 1★ · F · [?] · a sleep
- 22/01/2026 · vi · 2★ · F · [KHEN] · Hài lòng
- 30/01/2026 · vi · 2★ · F · [BUG] · quá lag
- 30/01/2026 · ko · 2★ · P · [KHEN] · It's good
- 01/02/2026 · vi · 1★ · F · [?] · tuỳ thôi
- 01/02/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 01/02/2026 · vi · 2★ · F · [KHO] · không hợp hsk 1 lắm tại nhiều từ khó
- 05/02/2026 · vi · 2★ · F · [KHEN] · rất hài lòng
- 21/02/2026 · vi · 1★ · F · [KHEN] · dất hài lòng
- 24/02/2026 · vi · 2★ · F · [?] · bản thân tôi, thì tôi thấy ch hài lòng lắm
- 25/02/2026 · vi · 1★ · F · [KHO/BT] · hơi khó Á t học dốt nx :)
- 25/02/2026 · vi · 1★ · F · [KHEN] · rất hài lòng
- 27/02/2026 · en · 2★ · F · [KHEN] · good
- 27/02/2026 · vi · 2★ · F · [?] · đề rất lỏ
- 28/02/2026 · en · 2★ · F · [DA] · wrong number question
- 01/03/2026 · vi · 1★ · F · [BT] · tôi cần nâng cao yi hệt như những bài thi thực trên phòng thi
- 02/03/2026 · vi · 1★ · F · [?] · ngulon
- 03/03/2026 · vi · 1★ · F · [BT] · vẫn hơi hổng kiến thức
- 04/03/2026 · vi · 1★ · F · [?] · ko bt
- 07/03/2026 · vi · 1★ · F · [?] · chưa biết
- 09/03/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 09/03/2026 · vi · 1★ · F · [?] · hơi khê
- 10/03/2026 · vi · 1★ · F · [?] · chưa tốt
- 12/03/2026 · vi · 1★ · F · [KHO] · đề cũng dễ
- 14/03/2026 · vi · 1★ · F · [?] · phù hợp
- 18/03/2026 · vi · 2★ · F · [KHO] · hơi khó
- 18/03/2026 · th · 2★ · F · [KHEN] · good I like it
- 19/03/2026 · vi · 1★ · P · [GIA] · không xứng đáng với giá tiền, tệ
- 21/03/2026 · vi · 2★ · F · [DA/DICH/MOI] · đề quá với khả năng mới vào còn chưa hiểu nhiều phải có các cách đọc và nếu thêm lời giải tiếng Việt
- 22/03/2026 · fr · 2★ · F · [?] · oisive
- 22/03/2026 · vi · 2★ · F · [?] · ô vãi
- 24/03/2026 · vi · 1★ · F · [?] · hhhh
- 29/03/2026 · vi · 2★ · P · [BUG/DA] · rất nhiều câu không hiện đáp án để chọn
- 31/03/2026 · vi · 2★ · F · [KHEN] · trải nghiệm ứng dụng k dễ dùng
- 04/04/2026 · vi · 2★ · F · [KHO] · hơi khó
- 05/04/2026 · nb · 2★ · F · [?] · I could not understand how to anser some of the questions. with the listening. i did not understand why the pictures where there.
- 10/04/2026 · vi · 1★ · F · [DA] · chấm điểm quá thấp
- 15/04/2026 · vi · 1★ · F · [KHO] · tôi cảm thấy đề thi hơi khó với tôi
- 16/04/2026 · vi · 2★ · F · [BT] · vẫn còn yếu
- 16/04/2026 · vi · 2★ · F · [?] · vângg
- 19/04/2026 · vi · 2★ · F · [KHO] · khó quá tr
- 23/04/2026 · vi · 2★ · F · [?] · tôi không biết nhiều
- 25/04/2026 · vi · 1★ · F · [KHEN] · rất ok ạ
- 26/04/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 27/04/2026 · vi · 1★ · F · [?] · tôi không biết
- 27/04/2026 · vi · 1★ · F · [?] · tự tin
- 27/04/2026 · vi · 1★ · F · [KHEN] · OK ạ
- 28/04/2026 · vi · 1★ · F · [?] · hơi yếu
- 01/05/2026 · vi · 1★ · F · [KHEN] · vui và hay
- 01/05/2026 · vi · 2★ · F · [KHEN] · khá ok
- 03/05/2026 · vi · 1★ · F · [?] · nguvl
- 03/05/2026 · vi · 1★ · F · [DA] · mình thấy tải đáp án chậm
- 04/05/2026 · vi · 2★ · F · [KHEN] · rất tốt
- 05/05/2026 · vi · 2★ · F · [UX] · khó dùng
- 06/05/2026 · vi · 2★ · F · [BT] · Tôi còn quá kém
- 07/05/2026 · vi · 1★ · F · [KHEN] · tôi rất hài lòng
- 07/05/2026 · vi · 2★ · F · [DA/BT] · cũng không quá hài lòng về đáp án của bản thân
- 08/05/2026 · en · 1★ · F · [KHEN] · good
- 10/05/2026 · vi · 2★ · F · [?] · bình thường
- 10/05/2026 · vi · 2★ · F · [ND] · vẫn như cũ không đa dạng nhiều đề
- 10/05/2026 · vi · 2★ · P · [?] · Đề nghe đọc không đúng câu hỏi
- 11/05/2026 · vi · 1★ · F · [MOI/KHEN] · là ng mới bắt đầu học mình vẫn không hiểu và chx bt phát âm nhưng rất hay toi rất thích
- 13/05/2026 · vi · 1★ · P · [ND] · Không có đề thì làm kiểu gì được nhỉ
- 14/05/2026 · vi · 1★ · F · [KHEN] · rất tốt
- 16/05/2026 · vi · 1★ · F · [KHEN] · rất hày lòng
- 16/05/2026 · vi · 1★ · F · [?] · vâng
- 21/05/2026 · vi · 1★ · F · [KHO] · nó hơi khó một chút
- 22/05/2026 · vi · 1★ · F · [?] · mk khá bùn về kết quả khỏa sát
- 23/05/2026 · vi · 1★ · F · [?] · k vui
- 23/05/2026 · vi · 1★ · F · [?] · ni hảo mà
- 25/05/2026 · vi · 1★ · F · [MOI/DX] · tôi chỉ mới học thôi nên chưa biết lắm nhưng tôi thấy trải nghiệm này rất thú vị!
- 26/05/2026 · vi · 2★ · F · [KHEN] · rất tốt
- 31/05/2026 · vi · 2★ · F · [?] · tôi muốn thi thử hsk 2
- 31/05/2026 · km · 1★ · F · [KHO/KHEN] · 今天有考试不太难 谢谢
- 03/06/2026 · vi · 1★ · F · [?] · phần đọc đau
- 04/06/2026 · vi · 1★ · F · [?] · em cũng không hiểu lắm ạ
- 04/06/2026 · vi · 2★ · F · [KHO] · Tôi thấy hơi khó
- 04/06/2026 · en · 1★ · F · [?] · hsk3
- 05/06/2026 · en · 1★ · F · [KHEN] · I’m like to test hsk because I like to study china and English. study chines is importance and good information .in my future I want to go c…
- 05/06/2026 · zh · 2★ · P · [DA] · chấm điểm phần thi viết không đúng hoặc không rõ ràng
- 06/06/2026 · vi · 1★ · F · [?] · chưa hiểu rõ lắm
- 07/06/2026 · vi · 1★ · F · [?] · không tốt
- 09/06/2026 · vi · 1★ · F · [?] · như l
- 09/06/2026 · vi · 2★ · F · [?] · chưa vứng chắc
- 11/06/2026 · vi · 1★ · F · [?] · tôi chưa hiểu về tự vựng
- 11/06/2026 · vi · 1★ · F · [KHO/MOI/KHEN] · rất tốt nhưng có thể học từ cơ bản ko chứ rất khó với mình 10 tuổi chưa biết tiếng trung ạ cảm ơn ạ
- 11/06/2026 · vi · 2★ · F · [NOI/ND] · không có phần nói
- 14/06/2026 · vi · 2★ · F · [?] · tôi không biết làm 😥
- 17/06/2026 · vi · 1★ · F · [KHO] · có câu dễ có câu khó
- 17/06/2026 · vi · 1★ · F · [?] · ko hiểu gì
- 18/06/2026 · vi · 1★ · F · [KHEN] · Hài lòng
- 18/06/2026 · vi · 2★ · F · [?] · mình không biết tại mình học tiếng anh
- 19/06/2026 · ru · 1★ · F · [?] · Yes of course this soo help me
- 19/06/2026 · vi · 1★ · F · [?] · giúp tôi tiếp thu nhiều hơn
- 21/06/2026 · en · 2★ · F · [?] · абду
- 22/06/2026 · ko · 1★ · F · [KHEN] · ☆☆☆☆
- 22/06/2026 · vi · 2★ · F · [?] · hình ảnh hơi khó hiểu
- 28/06/2026 · vi · 1★ · F · [KHEN] · cũng ok
- 01/07/2026 · vi · 2★ · F · [KHEN] · Ổn là được
- 02/07/2026 · vi · 1★ · F · [KHEN] · rất hay
- 03/07/2026 · vi · 2★ · F · [?] · vuiiii
- 03/07/2026 · vi · 1★ · F · [?] · 100 sao
- 03/07/2026 · vi · 2★ · F · [?] · 2.0 mà có mấy từ hơi lạ
- 03/07/2026 · vi · 2★ · F · [?] · chưa hài lòng
- 04/07/2026 · vi · 1★ · F · [?] · khó 🥹
- 05/07/2026 · vi · 2★ · F · [KHEN] · tuyệt vời
- 06/07/2026 · vi · 1★ · F · [?] · ko tốt quá tệ
- 08/07/2026 · vi · 2★ · F · [?] · huhu
- 08/07/2026 · vi · 1★ · P · [ND] · phần thi lộn xộn, lặp lại nhiều lần
- 08/07/2026 · vi · 2★ · F · [KHEN] · ah rất hài lòng
- 13/07/2026 · vi · 1★ · F · [?] · , jhbjhb, , hgvkhfvmhgvmhgv, nhgh
- 14/07/2026 · vi · 1★ · F · [KHEN] · rất tốt
- 15/07/2026 · vi · 1★ · F · [?] · ko ổn
- 16/07/2026 · vi · 2★ · F · [?] · tôi ko hiểu lắm
- 18/07/2026 · vi · 1★ · F · [?] · hsk1
- 18/07/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 20/07/2026 · vi · 1★ · F · [?] · cũng bình thường
- 20/07/2026 · vi · 1★ · F · [KHO] · hơi khó
- 22/07/2026 · vi · 1★ · F · [?] · cug đc
- 22/07/2026 · vi · 1★ · F · [MOI] · chưa học mà bắt làm
- 23/07/2026 · vi · 2★ · F · [?] · 200⁰[SĐT đã ẩn]ppp0ppppppppp[SĐT đã ẩn]
- 24/07/2026 · vi · 2★ · F · [KHEN] · hài lòng
- 24/07/2026 · vi · 1★ · F · [KHEN] · rất ổn
- 25/07/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 25/07/2026 · vi · 1★ · F · [KHO] · khó quá
- 25/07/2026 · vi · 1★ · F · [KHO] · hơi khó
- 25/07/2026 · id · 1★ · F · [?] · goog
- 27/07/2026 · vi · 1★ · F · [KHO] · làm khó hơn 1 tí hơi dễ
- 04/08/2026 · vi · 2★ · F · [KHEN] · hài lòng
- 06/08/2026 · vi · 1★ · F · [KHO] · tôi thấy đề khá khó
- 07/08/2026 · vi · 1★ · F · [?] · cx tạm đc
- 08/08/2026 · vi · 1★ · F · [?] · không
- 11/08/2026 · vi · 1★ · F · [KHEN] · rất hài lòng
- 13/08/2026 · vi · 2★ · F · [KHEN] · rất ok
- 13/08/2026 · vi · 1★ · F · [?] · khoong hieu de bai
- 14/08/2026 · vi · 2★ · F · [BT] · còn quá kém
- 15/08/2026 · vi · 1★ · F · [KHEN] · rất hữu ích
- 18/08/2026 · vi · 2★ · F · [?] · chưa hiểu cách làm lắm
- 18/08/2026 · vi · 2★ · F · [KHEN] · khá ổn
- 19/08/2026 · vi · 1★ · P · [DA] · đáp án sai
- 19/08/2026 · ja · 1★ · P · [BUG] · テストしたのにデータが飛んで評価なしに。2回やりましたが2回ともデータが飛びました。納得できない。
- 20/08/2026 · vi · 2★ · F · [?] · kaks
- 21/08/2026 · vi · 1★ · P · [?] · óc quá
- 21/08/2026 · th · 1★ · F · [KHEN] · good
- 22/08/2026 · vi · 2★ · F · [?] · toàn sử dụng những từ của HSK cao hơn thôi
- 23/08/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 24/08/2026 · vi · 2★ · F · [?] · bình thường
- 25/08/2026 · vi · 1★ · F · [GIA] · ko free
- 26/08/2026 · vi · 2★ · F · [AU] · hơi khó nghe
- 26/08/2026 · vi · 2★ · F · [?] · cảm mơn
- 01/09/2026 · vi · 1★ · P · [TK/DA/GIA] · tại sao bài thi của tôi k được chấm điểm phần thi viết? mặc dù đã có vip nhưng tôi đã mua thêm 100k cho bài thi nhưng k được chấm điểm đàng…
- 10/09/2026 · en · 2★ · F · [?] · HSK2
- 10/09/2026 · vi · 1★ · F · [GIA] · bắt đóng tiền 😡
- 17/09/2026 · vi · 1★ · F · [?] · không có
- 17/09/2026 · th · 1★ · F · [?] · เรียน
- 23/09/2026 · vi · 2★ · F · [?] · không tốt lắm
- 24/09/2026 · vi · 2★ · F · [KHEN] · hay , nâng cao từ vựng, tốt, hợp để rèn luyện kỹ năng làm bài
- 02/10/2026 · vi · 1★ · F · [?] · như l

**`listen_practice`** (98)

- 04/01/2026 · vi · 1★ · F · [KHEN] · rất tốt
- 08/01/2026 · en · 2★ · F · [BUG] · too slow
- 10/01/2026 · vi · 1★ · F · [?] · tôi muốn học từ vựng
- 14/01/2026 · vi · 1★ · F · [?] · ko biết
- 18/01/2026 · vi · 2★ · F · [?] · guv FYIi
- 28/01/2026 · fr · 2★ · F · [?] · not clear
- 30/01/2026 · vi · 1★ · F · [?] · tôi chưa biết
- 05/02/2026 · vi · 1★ · F · [?] · bình thường
- 05/02/2026 · vi · 1★ · F · [MOI] · ko hiểu chưa học bao giờ bây giờ mới đang tìm hiểu
- 07/02/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 07/02/2026 · vi · 1★ · F · [?] · tôi thấy bản thân chưa hiểu một số từ
- 07/02/2026 · vi · 2★ · F · [BUG/AU] · nó bị chậm quá và giọng đọc hơi khàn,không thể nghe rõ được
- 08/02/2026 · vi · 1★ · F · [?] · chưa hiểu cách học
- 09/02/2026 · km · 2★ · F · [KHEN] · good
- 12/02/2026 · vi · 1★ · F · [MOI] · tôi hoàn toàn không hiểu gì
- 14/02/2026 · vi · 1★ · F · [?] · nghe rất rõ
- 24/02/2026 · vi · 2★ · F · [AU] · hơi rè
- 25/02/2026 · vi · 2★ · F · [?] · khá khó học
- 26/02/2026 · vi · 1★ · P · [?] · dung
- 27/02/2026 · es · 2★ · P · [?] · no se siento que debo ver los caracteres
- 06/03/2026 · vi · 2★ · F · [MOI] · tôi chưa nghe tiếng Trung được tôi chưa hề biết gì về tiếng, chữ
- 11/03/2026 · vi · 1★ · F · [MOI/BT] · chưa thuộc tiếng trung
- 11/03/2026 · vi · 2★ · F · [AU] · Nghe không rõ
- 12/03/2026 · vi · 1★ · F · [KHEN] · 💯💯❤❤ tôi thích acc Migii này
- 13/03/2026 · vi · 2★ · F · [AU] · chất lượng âm thanh hơi khó nghe, bị ồm ồm không nghe được rõ
- 16/03/2026 · ko · 1★ · P · [AU/DA] · wrong number, wrong recording
- 17/03/2026 · vi · 2★ · F · [KHEN] · rất dễ hiểu và dễ học.
- 21/03/2026 · vi · 2★ · F · [AU] · bị rè
- 23/03/2026 · vi · 1★ · F · [AU] · nghe giọng không rõ
- 28/03/2026 · vi · 1★ · F · [AU] · khó nghe
- 31/03/2026 · vi · 2★ · F · [?] · có vẻ cũng được thôi
- 01/04/2026 · vi · 2★ · F · [MOI] · chưa học qua
- 05/04/2026 · vi · 2★ · F · [AU] · âm thanh bị ồ nghe không rõ
- 09/04/2026 · vi · 1★ · F · [?] · hơn chậm
- 19/04/2026 · vi · 1★ · P · [?] · bình thường
- 20/04/2026 · vi · 2★ · P · [KHEN] · hài lòng
- 24/04/2026 · vi · 2★ · F · [BUG/AU] · hơi chậm quá
- 24/04/2026 · vi · 1★ · F · [BUG] · App bị đơ
- 27/04/2026 · vi · 2★ · F · [MOI] · tôi k hiểu tôi mới bắt đầu
- 27/04/2026 · vi · 1★ · F · [AU] · nghe hơi rè
- 28/04/2026 · vi · 2★ · F · [DX] · nên hiện chữ trung và chữ việt để dễ ghi nhớ mặt chữ và cách phát âm
- 30/04/2026 · vi · 1★ · F · [?] · quá chậm
- 30/04/2026 · vi · 2★ · F · [?] · kh rõ
- 02/05/2026 · vi · 1★ · F · [MOI/DX] · mới tập học nên chưa hiểu
- 03/05/2026 · vi · 1★ · F · [BUG] · mạng tui mạnh mà lag quá vậy
- 11/05/2026 · vi · 2★ · F · [?] · k vấn đề
- 13/05/2026 · vi · 1★ · F · [AU] · nói hơi dính chữ khó nge
- 14/05/2026 · vi · 1★ · F · [?] · quá tệ
- 15/05/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 17/05/2026 · vi · 2★ · F · [?] · có từ phát âm không rõ
- 18/05/2026 · vi · 1★ · P · [BUG/AU/GIA] · Lỗi âm thanh nghiêm trọng, tôi mua bản premium vĩnh viễn thấy thật lãng phí
- 21/05/2026 · vi · 2★ · F · [BUG] · hơi lag và bị chậm một chút
- 27/05/2026 · vi · 1★ · F · [?] · nổi ảnh chậm mất thời gian chờ
- 28/05/2026 · vi · 2★ · P · [?] · nghe vẫn chưa tốt
- 02/06/2026 · en · 1★ · F · [BUG] · it is too slow
- 03/06/2026 · vi · 1★ · F · [AU] · giọng khó nghe
- 04/06/2026 · vi · 1★ · F · [AU] · đọc rõ ràng
- 04/06/2026 · vi · 1★ · F · [AU] · giọng đọng khá chậm
- 05/06/2026 · en · 2★ · F · [KHEN] · good
- 06/06/2026 · vi · 2★ · F · [AU/DICH] · không tốt lắm, giọng nói của 1 số chỗ rất tệ và không chuẩn, hình ảnh bóng rổ nhưng khi dịch lại nói bóng đá
- 09/06/2026 · vi · 1★ · F · [KHO] · bài nghe vừa phải ko quá khó với mình
- 11/06/2026 · vi · 1★ · F · [?] · Toi ko hiểu bn đang nói gì
- 14/06/2026 · vi · 1★ · F · [AU] · nghe không rõ từ
- 20/06/2026 · vi · 1★ · F · [KHO] · quá dễ
- 23/06/2026 · vi · 2★ · F · [AU] · nói quá chậm
- 28/06/2026 · vi · 2★ · F · [KHEN] · rất hài lòng
- 29/06/2026 · vi · 2★ · F · [BUG/AU] · Đọc chậm quá, âm thanh bị òm khó nghe lắm ạ.
- 29/06/2026 · vi · 1★ · F · [MOI] · khó hiểu vì chx biết j
- 03/07/2026 · vi · 2★ · F · [AU] · hơi khó nghe
- 07/07/2026 · vi · 1★ · F · [BUG/AU] · file nghe lag nhiều file k load đc
- 09/07/2026 · vi · 1★ · P · [?] · hơi bé
- 18/07/2026 · vi · 1★ · F · [?] · giúp mk hc tiếng trung
- 23/07/2026 · vi · 2★ · P · [?] · Hỏi nhiều quá
- 23/07/2026 · en · 2★ · P · [AU] · âm thanh khá tệ, giọng google?? hay bị vọng, tốc độ k đồng đều
- 25/07/2026 · vi · 2★ · F · [?] · chưa rõ ràng=))
- 01/08/2026 · vi · 1★ · F · [AU] · nghe hơi rè
- 07/08/2026 · vi · 2★ · F · [BUG] · bị lag
- 09/08/2026 · vi · 1★ · F · [?] · k nhiều
- 10/08/2026 · vi · 1★ · F · [AU] · nghe không rõ lắm
- 10/08/2026 · vi · 2★ · F · [BUG] · ảnh tải về chậm
- 12/08/2026 · vi · 1★ · F · [?] · không nghe rõ lời thoại
- 21/08/2026 · vi · 1★ · F · [?] · muốn hsk4
- 22/08/2026 · vi · 1★ · F · [TK] · thật rồi trên khi tôi không làm đúng
- 26/08/2026 · en · 2★ · F · [MOI/DX] · I need also pinyin
- 27/08/2026 · vi · 2★ · F · [AU] · 8/10. giọng còn đọc hơi không rõ từ
- 29/08/2026 · vi · 1★ · F · [?] · dxfxfxtxtc
- 31/08/2026 · vi · 1★ · F · [?] · Hahha
- 31/08/2026 · vi · 2★ · P · [BUG] · có 1 số từ không biết mình nhấp vào để xem nghĩa của từ đó có nghĩa là gò mà toàn ra null không à
- 01/09/2026 · vi · 2★ · F · [KHEN] · tạm ổn
- 01/09/2026 · vi · 1★ · F · [?] · bình
- 06/09/2026 · vi · 1★ · F · [AU/ND] · không sát đề thi + âm thanh không chuẩn, giọng không thật
- 10/09/2026 · vi · 2★ · F · [AU] · nhiều câu nghe không rõ
- 19/09/2026 · en · 2★ · F · [KHEN] · nice
- 26/09/2026 · vi · 2★ · F · [?] · nghe
- 01/10/2026 · th · 1★ · F · [KHO] · 汉语很难
- 02/10/2026 · vi · 2★ · P · [AU] · bài nghe hơi chậm
- 02/10/2026 · vi · 2★ · F · [BUG/DA] · bài nghe ko đúng với đáp án, bài nghe bị giựt lag
- 06/10/2026 · vi · 1★ · F · [AU/MOI] · cũng được nhưng mình mới học thấy nghe hơi không hiểu lắm

**`hskArena`** (64)

- 09/01/2026 · vi · 1★ · P · [BUG/AU/KHEN] · Không hiện câu hỏi, hay file nghe
- 10/01/2026 · vi · 1★ · F · [BUG] · sao ko làm đc bài v
- 12/01/2026 · vi · 2★ · F · [KHEN] · hài lòng
- 12/01/2026 · vi · 2★ · F · [?] · ko nghe đc phần 1 nghe
- 13/02/2026 · vi · 1★ · F · [?] · bình thường
- 14/02/2026 · vi · 2★ · F · [KHEN] · good
- 15/02/2026 · vi · 2★ · F · [MOI] · tôi vẫn có vài từ chưa học và những từ vựng mà tôi chưa học
- 15/02/2026 · vi · 1★ · P · [KHO] · hm.. khó quá
- 15/02/2026 · en · 1★ · F · [KHEN] · good
- 27/02/2026 · vi · 1★ · F · [?] · không
- 13/03/2026 · en · 2★ · F · [DICH] · I am liking some of the app, but there are a lot of parts that I can't read because it's not in my selected language (English) nor is it in…
- 14/03/2026 · vi · 1★ · F · [KHO] · hơi khó
- 14/03/2026 · vi · 2★ · F · [?] · bình thường
- 15/03/2026 · vi · 1★ · F · [BUG/AU] · không thấy âm thanh
- 15/03/2026 · vi · 1★ · F · [?] · ko dạy cách đọc
- 15/03/2026 · vi · 2★ · F · [KHO/MOI] · cũng khá khó, còn nhiều từ mình chưa học qua.
- 26/03/2026 · en · 1★ · F · [MOI] · tôi chưa học đến
- 27/03/2026 · vi · 1★ · F · [KHEN] · cực hiệu quả
- 28/03/2026 · vi · 1★ · F · [KHEN] · học rất tốt
- 29/03/2026 · vi · 1★ · F · [?] · hằng Nga
- 29/03/2026 · vi · 1★ · F · [?] · chậm
- 10/04/2026 · vi · 1★ · P · [BUG] · không thi được ko hiện câu hỏi gì hết
- 10/04/2026 · vi · 1★ · F · [BUG] · vô chẳng thấy gì toàn đứng đơ à
- 10/04/2026 · zh · 1★ · F · [BUG] · áaaaa, sao nó không hiện vâu hỏi mà thời gian cứ trôi đi vậy, ko có cái gì làm luôn á!😭
- 10/04/2026 · vi · 1★ · F · [BUG] · không hiển thị bài thi
- 10/04/2026 · vi · 1★ · F · [KHEN] · rất hài lòng
- 10/04/2026 · vi · 1★ · F · [BUG] · quá tệ, không hiển thị nội dung thi, lần trc bản cũ còn hiện ,
- 11/04/2026 · vi · 1★ · P · [MOI] · tôi mới bắt đầu học
- 12/04/2026 · zh · 1★ · P · [BUG] · thời gian chạy mà câu hỏi không phát, tốn thời gian
- 12/04/2026 · vi · 1★ · F · [?] · kh thấy bài để làm
- 12/04/2026 · vi · 1★ · F · [KHO] · quá dễ
- 25/04/2026 · vi · 1★ · F · [KHEN] · học dễ hiểu
- 26/04/2026 · vi · 2★ · F · [BT] · tôi ko hài lòng điểm của mình tôi còn quá kém
- 26/04/2026 · vi · 1★ · F · [MOI] · mới học
- 26/04/2026 · zh · 1★ · P · [BUG] · Bài tập không hiển thị. còn không nhìn thấy đề nữa. không làm được
- 26/04/2026 · vi · 1★ · F · [KHEN] · cái này t thấy oke
- 26/04/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 16/05/2026 · vi · 1★ · P · [BUG] · lỗi ko làm được
- 16/05/2026 · vi · 1★ · F · [BUG] · Không hiện nội dung bài thi
- 16/05/2026 · zh · 2★ · F · [BT] · cần cố gắng rất nhiều
- 29/05/2026 · vi · 2★ · F · [MOI/DX/KHEN] · hiện tại tôi mới bắt đầu nên thấy khá là ổn
- 29/05/2026 · vi · 1★ · F · [?] · nó chống
- 12/06/2026 · vi · 1★ · F · [BUG] · chx thi đã bị out
- 13/06/2026 · en · 1★ · F · [KHO/KHEN] · I like to study Chinese every day,the Chinese is important for students,make a good idea ,important for future.I think it’s difficult but we…
- 14/06/2026 · vi · 1★ · F · [?] · đọc kì quá
- 14/06/2026 · vi · 1★ · F · [?] · bắt đầu
- 27/06/2026 · vi · 1★ · P · [BUG] · bị lỗi tôi không vô được đã thoát ra ngoài
- 28/06/2026 · vi · 2★ · F · [ND] · Các bạn có thể cho tôi làm những bài test để ôn thi chứng chỉ HSK bằng cách làm ra các bài test giồng theo form đề thi chứng chỉ HSK.
- 28/06/2026 · vi · 1★ · F · [KHEN] · rất hài lòng
- 26/07/2026 · ja · 2★ · P · [DICH] · Even though I set the language to Japanese, everything appeared in Vietnamese, so I had no idea what the instructions were saying.
- 26/07/2026 · vi · 1★ · F · [KHEN] · tốt nâng cao hơn
- 14/08/2026 · vi · 1★ · F · [?] · không biết
- 16/08/2026 · vi · 2★ · F · [?] · cx tạm đc
- 16/08/2026 · en · 1★ · F · [?] · kết nối không thực hiện được
- 29/08/2026 · vi · 1★ · F · [KHEN] · tôi thấy hài lòng
- 30/08/2026 · en · 1★ · F · [?] · kurang bisa di mengerti
- 31/08/2026 · vi · 1★ · F · [?] · cũng được
- 31/08/2026 · vi · 2★ · F · [?] · không hiểu đề hỏi gi
- 12/09/2026 · vi · 1★ · P · [BUG] · lag, không lưu tiến độ, lỗi
- 12/09/2026 · vi · 2★ · F · [KHO/BT] · cũng hơi hơi khó nhưng tui đã cố gắng
- 15/09/2026 · vi · 1★ · F · [MOI] · mình chỉ mới học thoii chưa làm được đề;(
- 17/09/2026 · vi · 2★ · F · [?] · không hiểu luật chơi
- 18/09/2026 · vi · 2★ · F · [MOI/KHEN] · bài khảo sát rất hay nhưng tôi k làm tốt lắm tôi chỉ biết đọc pinyin chứ k nhớ mặt chữ Hán
- 18/09/2026 · vi · 1★ · F · [KHEN] · Tôi rất hài lòng

**`practice`** (42)

- 02/01/2026 · vi · 1★ · F · [KHEN] · hài lòng
- 02/01/2026 · en · 2★ · F · [DICH] · does not give insight in what words mean what in english
- 06/01/2026 · vi · 1★ · F · [?] · hài long
- 10/01/2026 · vi · 1★ · F · [?] · [SĐT đã ẩn]:00:00
- 17/01/2026 · vi · 1★ · F · [?] · ko hiểu chữ
- 23/01/2026 · vi · 1★ · F · [AU] · nghe không rõ
- 29/01/2026 · vi · 1★ · F · [?] · hạidbficifod
- 01/02/2026 · vi · 2★ · F · [BUG] · lưu từ mới chưa thuận tiện còn quá nhiều thao tác thừa và đôi khi app lỗi không chọn tiêu đề được mà mỗi lần lưu mỗi lần chọn mà bị lỗi hoài…
- 09/02/2026 · km · 2★ · F · [KHEN] · good
- 13/02/2026 · vi · 2★ · F · [QC] · quá nhiều quảng cáo
- 26/02/2026 · vi · 1★ · F · [KHEN] · rất tốt
- 01/03/2026 · en · 1★ · F · [BUG] · Не грузят многие картинки, не могу решить вопросы, отвечаю наугад
- 01/03/2026 · vi · 2★ · F · [KHEN] · rất tốt
- 05/03/2026 · vi · 1★ · F · [MOI] · mình vẫn chưa học được
- 06/03/2026 · vi · 1★ · F · [KHEN] · rất hay
- 30/03/2026 · vi · 1★ · F · [DA/KHEN] · lm sai thì phải tự tìm lời giải,ko bt mình sai ở đâu.mở phần giải thích thì hiển thị phần giải thích AI mà ko phải lời giải thích cần bt.Phầ…
- 02/04/2026 · fr · 2★ · F · [?] · cggurtttttrttts
- 03/04/2026 · vi · 1★ · F · [?] · được
- 04/04/2026 · vi · 1★ · F · [BUG/DX] · đề thi còn ko làm được app tệ ko nên tải
- 19/04/2026 · vi · 1★ · F · [TK] · hảo hảo tâm Chào bạn cần kích hoạt lại được không biết [tên] ơi cho em hỏi lại xem thế nào đây k Chào bạn cần kích hoạt lại được không biết…
- 28/04/2026 · vi · 1★ · F · [?] · chư hiểu những từ được ghép
- 02/05/2026 · vi · 1★ · F · [KHEN] · k đọc đc oki
- 02/05/2026 · vi · 1★ · F · [KHEN] · học dễ hiểu hơn đi
- 31/05/2026 · vi · 1★ · F · [KHEN] · khá ổn
- 08/06/2026 · en · 2★ · F · [KHEN] · good
- 11/06/2026 · vi · 2★ · F · [KHEN] · rất hài lòng
- 13/06/2026 · vi · 2★ · F · [?] · haxzzz
- 20/06/2026 · vi · 2★ · F · [?] · chưa hiểu nghĩa
- 03/07/2026 · vi · 2★ · F · [?] · mơ hồ
- 05/07/2026 · vi · 2★ · F · [KHEN] · rất tot
- 05/07/2026 · vi · 2★ · F · [QC] · quảng cáo nhiều 😭😭; không có pháp âm
- 19/07/2026 · en · 2★ · P · [DA/ND/KHEN] · không có giải thích từng đáp án
- 24/07/2026 · vi · 1★ · F · [DA/DX] · cần cải thiện khi ng dùng chưa nộp bài thấy có tích sai đỏ ng dùng cũng nhìn thấy đáp án
- 01/08/2026 · vi · 1★ · F · [KHEN] · okffdbjjjfbjkkhgfghjiijgg
- 01/08/2026 · vi · 1★ · F · [MOI] · em mới học cần học hỏi nhiều hơn
- 05/08/2026 · vi · 1★ · F · [KHEN] · rất hài lòng
- 06/08/2026 · ja · 1★ · P · [DA/UX/DX/KHEN] · I got a perfect score, but the app says, “Your results are not very good.” This is confusing. If I got everything correct, I don’t know what…
- 16/08/2026 · vi · 1★ · P · [?] · không xem được câu hỏi
- 19/08/2026 · vi · 1★ · F · [DX] · mong có nhiều dạng để công xưởng
- 02/09/2026 · vi · 2★ · F · [GIA/QC] · mất phí còn quảng cáo
- 03/09/2026 · vi · 2★ · P · [DA] · rất nhiều lần bấm chọn đáp án nhưng không được
- 30/09/2026 · vi · 1★ · P · [?] · [nội dung là tên người – đã ẩn]

**`theory`** (31)

- 04/01/2026 · vi · 2★ · F · [?] · được
- 14/01/2026 · vi · 1★ · F · [?] · hiểu
- 17/01/2026 · vi · 2★ · P · [?] · lộn xộn
- 22/01/2026 · fr · 2★ · F · [QC] · there very more publicity 🙄
- 26/01/2026 · zh · 1★ · P · [DA/DICH/KHEN] · có những từ cùng nghĩa như 老婆 hay 太太 khi cho nghĩa tiếng việt mà chọn 1 trong 2 từ lại vẫn sai vì đáp án chưa linh hoạt
- 17/02/2026 · vi · 1★ · P · [TK/NOI] · Mấy cái từ có 1 âm tiết nói toàn không bắt được để kiểm tra thôi ạ, dù em nói chậm thì nó vẫn không nhận, chả hiểu sao, hét to thế rồi mà k…
- 23/02/2026 · vi · 2★ · F · [NOI] · ghi âm kém
- 28/02/2026 · en · 1★ · P · [?] · Viết thêm
- 03/03/2026 · vi · 2★ · P · [?] · Che cần pin lú phnyin c yi họ để nhớ c n Cần flash card còn khi kh trả lời sai
- 03/03/2026 · vi · 2★ · P · [UX/DX] · cần thêm phần hướng dẫn viết từ vựng và phân tích bộ thủ
- 16/03/2026 · vi · 1★ · P · [NOI] · :) từ đồng âm phát âm giống nhau rồi sao nói phân biệt. ví dụ như từ 九 và 久 đều đọc là jiǔ thì AI chỉ nhận dạng 九
- 19/03/2026 · vi · 2★ · P · [AU] · ko có âm thanh đọc từ. mỗi lần nhấn vào từ đọc to âm thanh sẽ giúp nhớ hơn
- 21/03/2026 · vi · 1★ · F · [KHEN] · siêu Hay
- 14/04/2026 · vi · 1★ · F · [KHEN] · muốn học tốt và phát âm rõ nhớ duoc mặt chữ hán
- 14/04/2026 · vi · 2★ · F · [KHEN] · không hiệu quả
- 03/05/2026 · vi · 2★ · F · [BUG] · chậm lag
- 09/07/2026 · vi · 1★ · P · [AU/NOI/UX] · Khả năng nhận diện giọng nói kém, giao diện khó xử sử dụng
- 11/07/2026 · vi · 2★ · F · [KHEN] · học rất tốt và hay
- 12/07/2026 · vi · 1★ · P · [ND] · Sà quá, i Sơ pháp ngữ không có phần tập luyện
- 17/07/2026 · vi · 1★ · F · [?] · bạn tôi hơi gay🫵🏻💩💩
- 22/07/2026 · en · 1★ · P · [?] · phần luyện phát âm ví dụ từ 男 và 南 đọc giống nhau mình cần từ 南 nó cứ ra 男 rât khó chịu, các từ khác cũng bị như vậy
- 24/07/2026 · vi · 1★ · P · [NOI] · ghi âm như cứt
- 06/08/2026 · vi · 2★ · P · [BUG/UX] · app trên máy tính dùng không ổn định dẫn đến kết quả không chính xác
- 09/08/2026 · vi · 1★ · F · [BUG/GIA] · ko nói đc nó cứ hiện bị lỗi mà bắt nạo tiền để nâng cấp
- 20/08/2026 · vi · 2★ · P · [NOI] · không ghi âm được
- 10/09/2026 · fr · 1★ · F · [MOI/DX] · Je veux aussi le piyin dans les résultats
- 11/09/2026 · vi · 1★ · P · [ND] · bị lặp quá nhiều
- 11/09/2026 · vi · 1★ · F · [?] · [SĐT đã ẩn]:00:00
- 11/09/2026 · th · 1★ · F · [KHEN] · ดีมากก
- 14/09/2026 · vi · 1★ · F · [KHEN] · khá tốt
- 29/09/2026 · en · 1★ · F · [?] · suck vietnam ching chong

**`pronunciation`** (24)

- 11/01/2026 · vi · 1★ · P · [AU/NOI/UX] · chữ thì bé tí, phần nói đọc rõ là đúng nhất là từ xin chào và tạm biệt mà vẫn ko chấp nhận, ko cho qua điểm. ko hiểu. Chữ quá nhỏ
- 15/01/2026 · vi · 1★ · F · [AU/NOI] · ko nhận dc giọng
- 16/01/2026 · vi · 1★ · P · [BUG] · phần luyện tập ngữ pháp tôi thấy có bài tập luyện tập nhưng tôi không vào được
- 22/02/2026 · vi · 1★ · P · [AU/NOI] · nhận âm thanh quá kém
- 20/03/2026 · en · 2★ · P · [NOI] · Đọc đúng nhưng không nghe ra từ, đến mức dùng cả từ điển để đọc cho nghe vẫn nghe không ra đúng từ
- 07/04/2026 · en · 1★ · P · [AU/NOI] · Không bắt âm thanh, đọc lại quá nhiều mặc duc mình đọc đúng như audio
- 09/04/2026 · vi · 2★ · P · [MOI/DX] · nên thêm phần phiên âm và phần ngay từ vựng cho mỗi phần test
- 16/04/2026 · vi · 1★ · P · [BUG] · máy phát bị lỗi
- 20/05/2026 · vi · 2★ · P · [?] · khoonh có phản hồi rõ ràng
- 10/06/2026 · vi · 1★ · F · [KHEN] · rất tốt tui thấy học trên app này rất tiện lợi
- 17/06/2026 · vi · 1★ · P · [AU/NOI] · k nhận được giọng nói
- 10/07/2026 · vi · 1★ · P · [?] · ai đánh giá ngu
- 13/08/2026 · id · 1★ · P · [?] · bad, i don't know which installation package should i install to do
- 20/08/2026 · vi · 1★ · P · [NOI] · không ghi âm được
- 15/09/2026 · vi · 1★ · F · [KHEN] · rất tốt
- 16/09/2026 · vi · 1★ · P · [?] · chưa nghe đc
- 18/09/2026 · vi · 2★ · P · [BUG/NOI/DA/UX] · phần nói ghi âm còn nhiều bất cập, khó sử dụng, phần chấm điểm cũng ko hiện lên
- 18/09/2026 · en · 1★ · F · [NOI] · thu âm k chính xác
- 18/09/2026 · en · 1★ · P · [AU/NOI] · voice recording is very disturbing.
- 25/09/2026 · vi · 1★ · P · [DA] · tiêu mục nghe và nhắc lại nhưng không có tiếng để nghe, không thấy chấm điểm phát âm
- 25/09/2026 · vi · 2★ · F · [AU] · nghe giả,cần giọng chân thực hơn
- 28/09/2026 · en · 2★ · F · [?] · ko nghe rõ ng đọc àaaaa
- 01/10/2026 · vi · 1★ · F · [NOI] · Mở mic nói mà ko nghe
- 04/10/2026 · vi · 1★ · F · [KHEN] · rất hay và tuyệt vời

**`dictionary`** (21)

- 20/04/2026 · vi · 1★ · F · [BT] · còn kém lắm
- 03/05/2026 · vi · 1★ · F · [BUG] · chậm lag
- 04/05/2026 · vi · 2★ · F · [DICH] · dịch sai
- 05/05/2026 · vi · 1★ · F · [BUG/UX] · lag khó dùng từ điển
- 23/05/2026 · vi · 1★ · F · [?] · xem câu
- 29/05/2026 · vi · 1★ · F · [?] · kiểu nó không tự đọc, không cho nghĩa gì rồi mới vô sao hiểu má
- 29/05/2026 · vi · 1★ · F · [?] · ko nghe được tiếng
- 06/06/2026 · vi · 1★ · P · [BUG/QC] · quảng cáo nhiều lỗi nhiều
- 27/06/2026 · vi · 1★ · F · [?] · bình thường
- 07/07/2026 · vi · 1★ · F · [KHEN] · rất hay và phong phú
- 09/07/2026 · vi · 1★ · P · [DA/KHEN] · Giải thích quá tệ
- 13/07/2026 · vi · 1★ · F · [?] · mbjvjgfcjv, jcutcjhgb. mhvlgcfcuyggbkh
- 15/07/2026 · vi · 1★ · F · [BUG] · lỗi quài à
- 03/08/2026 · vi · 1★ · F · [KHO] · quá khó
- 08/08/2026 · vi · 1★ · F · [ND/UX] · không sao chép được từ vựng để ghi chú, không có mục lưu nhanh từ vựng để ôn lại
- 15/08/2026 · vi · 1★ · F · [KHEN] · tuyệt
- 20/08/2026 · vi · 1★ · F · [?] · không hài lòng
- 20/08/2026 · th · 1★ · P · [?] · 去去去 แปบผิด
- 06/09/2026 · vi · 1★ · P · [?] · f'd'f'd
- 10/09/2026 · en · 2★ · P · [NOI] · nhận diện theo cụm từ vẫn chưa chuẩn
- 16/09/2026 · vi · 1★ · F · [KHO] · mk thấy khó mk mới chỉ bt cơ bantthôi

**`hskk`** (18)

- 10/03/2026 · vi · 2★ · P · [BUG] · không load được
- 13/03/2026 · vi · 1★ · P · [NOI/UX] · nhấn nút ghi âm không được ạ
- 17/03/2026 · vi · 1★ · F · [BUG/NOI/UX] · bị đứng nút micro
- 24/03/2026 · en · 1★ · P · [TK/NOI/DA] · tôi cứ nghĩ mua gói vĩnh viễn thì sẽ được dùng AI để chấm bài nói vĩnh viễn
- 29/03/2026 · vi · 2★ · P · [NOI] · sao cứ bấm ghi âm lúc đc k lúc k
- 01/04/2026 · vi · 1★ · P · [?] · cho mỗi 3l
- 04/04/2026 · en · 2★ · P · [BUG] · App chậm
- 19/04/2026 · en · 1★ · F · [DA] · I said the answer correctly it said it’s wrong
- 02/06/2026 · vi · 1★ · F · [GIA] · mua nâng cấp
- 04/06/2026 · vi · 1★ · F · [DA] · ấn vào xem đáp án nó cứ next ra
- 03/07/2026 · vi · 2★ · F · [GIA] · mất phí k có tiền
- 28/07/2026 · ja · 1★ · P · [UX] · On iPad, the Back button in the top-left overlaps with iOS 26 window controls, so I can’t tap it to return. I must restart the app each time…
- 05/08/2026 · en · 1★ · F · [GIA] · quá hút máu
- 19/08/2026 · en · 1★ · P · [?] · chế độ ai không hoạt động
- 28/08/2026 · en · 1★ · P · [NOI] · ga otomatis kedetect. sekalinya kedetect pun salah walaupun udah benar nada, pronunc, dll
- 25/09/2026 · en · 1★ · P · [TK/NOI/DA/GIA/UX] · bro the ai sucks I paid for premium life time package, but what I it is all wrong at my hskk practice. this is ridiculous, I do not know how…
- 28/09/2026 · vi · 1★ · F · [GIA] · chán cái gì cũng mất phí
- 02/10/2026 · vi · 2★ · P · [NOI/DA] · thu âm không tốt.câu trả lời dập khuôn,trả lời không sai nhưng chấm sai hết

**`ai_chatbot`** (13)

- 16/03/2026 · vi · 1★ · P · [DA] · ko trl rõ ràng
- 01/04/2026 · vi · 2★ · P · [?] · k trọng tâm
- 15/04/2026 · th · 1★ · P · [DICH] · แปลคำศัพท์ให้หน่อย
- 09/05/2026 · en · 2★ · F · [DA/KHEN] · its very good 。 would have been better if it had access to the questions so that when i ask why is the answer for example a it could exalain
- 24/06/2026 · vi · 1★ · P · [?] · cực ngu
- 13/07/2026 · vi · 1★ · P · [DA/GIA/KHEN] · chatbox phí tiền vãi. phần giải thích ai con chatbox không tự động hiểu mà phải giải thích lại ngữ cảnh câu hỏi cho nó
- 20/07/2026 · vi · 1★ · P · [DA] · trả lời lan man, chung chung
- 30/07/2026 · vi · 1★ · P · [BUG/DA/KHEN] · lịch sử làm ko lưu lại câu trả lời, chấm điểm giải thích ko kĩ
- 17/08/2026 · vi · 1★ · P · [DA] · hỏi 1 đằng trả lời 1 nẻo
- 19/08/2026 · vi · 2★ · F · [?] · skibidi
- 25/08/2026 · en · 1★ · P · [DA] · runs out of ai credits quickly and doesn't explain why the language is incorrect clearly
- 10/09/2026 · vi · 1★ · F · [KHEN] · khá ổn
- 22/09/2026 · vi · 1★ · P · [DA] · Nó không hiểu Câu hỏi

**`pdf`** (2)

- 08/05/2026 · vi · 1★ · P · [BUG] · k tải về đc
- 07/09/2026 · vi · 2★ · P · [?] · tôi k xem đc bản tải xuống

**`ai_writing`** (1)

- 12/03/2026 · zh · 1★ · P · [?] · 他好想有一点感冒了


---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược Migii HSK 2026
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-tong-quan-converted.md]] — CSAT tổng quan theo sản phẩm
- [[reports/yearly/2026-product-csat-vs-store-review-migii-jlpt-topik-hsk.md]] — So sánh CSAT in-app và review store 2026
- [[Data_review_2026/01-Product/2026-10-07-migii-hsk-feature-data-t1-t9-converted.md]] — Chỉ số tính năng HSK T1–T9/2026
- [[data/05-customer-feedback.md]] — Phản hồi khách hàng
