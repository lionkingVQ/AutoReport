# CSAT Migii TOPIK (tiếng Hàn) – Feedback text theo chủ đề (T1–T10/2026)

- **File gốc**: `Data_review_2026/05-Khach-hang/CSAT.xlsx` – sheet `TOPIK`
- **Ngày convert**: 07/10/2026
- **Phạm vi**: feedback có `content` không trống, **loại trừ** `survey_after_purchase`; thời gian 01/01/2026 → 06/10/2026 (T10/2026 dở dang).
- **Số dòng sheet TOPIK**: 17.195; dòng CSAT tính năng: 17.195; dòng có feedback text: **3.489** (20,3%).
- **Tổng hợp bằng script** `scripts/data_review_2026_csat_to_md.py`: mọi số đếm/tỷ lệ do script tính. Tỷ lệ % ghi 1 chữ số thập phân (script làm tròn), rating TB 2 chữ số. Định dạng số VN (nghìn '.', thập phân ',').
- **Bảo mật**: không có email trong file. Trong trích dẫn, email / số điện thoại / tên người đã được che (`[email đã ẩn]`, `[SĐT đã ẩn]`, `[tên]`). Số feedback bị che PII: 27.
- Số liệu CSAT tổng hợp (rating, theo tháng/feature/gói): xem [[2026-10-07-csat-tong-quan-converted]].

## Phương pháp & độ tin cậy

- **Phân loại chủ đề do AI xây dựng – có thể sai lệch.** Quy trình: (1) AI (Claude) đọc toàn bộ feedback rating 1–2 và mẫu lớn feedback rating 3–5 (ưu tiên câu ≥ 20 ký tự) của cả 3 sản phẩm để xác định bộ chủ đề; (2) chuyển thành bộ luật keyword/regex đa ngôn ngữ (vi, en, id, zh, ja, ko, th, ru, my, es, fr, de, pt) trong script; (3) script gắn nhãn tự động cho từng feedback; (4) AI đọc lại mẫu từng chủ đề và nhóm "Không phân loại được" để chỉnh luật.
- **Multi-label**: 1 feedback có thể thuộc nhiều chủ đề (vd "app tốt nhưng quảng cáo nhiều" = Khen ngợi + Quảng cáo) → **tổng % các chủ đề > 100%**. % chủ đề = số feedback mang nhãn / tổng feedback text của sản phẩm.
- **Hạn chế đã biết**: keyword không hiểu ngữ cảnh (phủ định, mỉa mai), ngôn ngữ ít mẫu (Myanmar, Thái, Nepali, Khmer) bắt kém hơn; từ đa nghĩa ("khó", "lỗi", "giọng") có thể gắn nhầm. Câu khen ngắn bị phủ định ("không tốt", "chưa hài lòng") đã được loại khỏi nhãn Khen ngợi. Một phần feedback mâu thuẫn với rating (vd 1★ nhưng ghi "rất hài lòng") — giữ nguyên, không chỉnh.
- **Trích dẫn**: nguyên văn (chỉ thay xuống dòng bằng " / ", cắt bớt nếu > 300 ký tự), do script chọn theo tiêu chí đa dạng feature, ưu tiên câu tiếng Việt/Anh (feedback ngôn ngữ khác như Indonesia, Trung, Nhật vẫn được tính đủ trong mọi bảng số và có trong phụ lục nguyên văn, nhưng ít xuất hiện ở trích dẫn vì chưa có bản dịch). Metadata: ngày · country · feature · rating · Premium/Free.

## 1. Tổng quan feedback text

| Rating | Lượt ĐG | Có text | % lượt có text | % trong tổng text |
| --- | ---: | ---: | ---: | ---: |
| 1★ | 1.729 | 355 | 20,5% | 10,2% |
| 2★ | 605 | 122 | 20,2% | 3,5% |
| 3★ | 2.011 | 394 | 19,6% | 11,3% |
| 4★ | 2.909 | 523 | 18,0% | 15,0% |
| 5★ | 9.941 | 2.095 | 21,1% | 60,0% |
| **Tổng** | 17.195 | 3.489 | 20,3% | 100,0% |

- User unique gửi text: 2.682 (có email); feedback không có email: 523.
- Nội dung khác nhau (không phân biệt hoa thường): 1.904 / 3.489.
- Độ dài: < 10 ký tự 62,7%; 10–29 ký tự 21,4%; ≥ 30 ký tự 15,9% (554 feedback). Feedback chỉ là số: 63.
- Rating TB của feedback có text: 4,11 (so với toàn bộ: 4,09).

15 nội dung lặp nhiều nhất (đa số là câu ngắn tích cực):

"ok" (394), "tốt" (276), "good" (106), "hay" (98), "rất tốt" (61), "tuyệt" (30), "rất hài lòng" (27), "." (27), "[nội dung là tên người – đã ẩn]" (25), "tuyệt vời" (23), "oke" (22), "rất hay" (22), "ổn" (21), "nice" (19), "oki" (17)

Theo feature:

| Feature | Feedback text | % tổng text | % lượt ĐG của feature có text | Rating TB | %1★ | %2★ | %3★ | %4★ | %5★ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `home` | 1.497 | 42,9% | 22,9% | 4,14 | 10,4% | 3,3% | 10,3% | 14,4% | 61,7% |
| `theory` | 1.087 | 31,2% | 17,8% | 3,99 | 11,5% | 3,9% | 14,0% | 15,3% | 55,4% |
| `exam` | 319 | 9,1% | 17,0% | 4,20 | 8,5% | 4,4% | 10,0% | 13,2% | 63,9% |
| `pdf` | 201 | 5,8% | 26,0% | 4,36 | 8,5% | 1,5% | 6,0% | 13,4% | 70,6% |
| `listen_practice` | 129 | 3,7% | 19,8% | 4,41 | 3,1% | 2,3% | 10,9% | 17,8% | 65,9% |
| `document` | 93 | 2,7% | 20,1% | 4,11 | 10,8% | 2,2% | 12,9% | 14,0% | 60,2% |
| `roadmap` | 85 | 2,4% | 19,2% | 4,16 | 7,1% | 2,4% | 12,9% | 22,4% | 55,3% |
| `arena` | 51 | 1,5% | 20,4% | 3,69 | 15,7% | 5,9% | 13,7% | 23,5% | 41,2% |
| `dictionary` | 13 | 0,4% | 39,4% | 4,46 | 0,0% | 7,7% | 0,0% | 30,8% | 61,5% |
| `takenote` | 7 | 0,2% | 35,0% | 3,71 | 14,3% | 14,3% | 0,0% | 28,6% | 42,9% |
| `prediction` | 4 | 0,1% | 26,7% | 4,25 | 0,0% | 25,0% | 0,0% | 0,0% | 75,0% |
| `pronunciation` | 3 | 0,1% | 50,0% | 2,67 | 33,3% | 33,3% | 0,0% | 0,0% | 33,3% |

Theo tháng:

| Tháng | Feedback text | % lượt ĐG có text | Rating TB | % text 1–2★ | % text có ≥1 chủ đề phàn nàn* |
| --- | ---: | ---: | ---: | ---: | ---: |
| T1/2026 | 393 | 22,4% | 4,09 | 14,5% | 15,5% |
| T2/2026 | 225 | 21,1% | 4,17 | 12,9% | 16,4% |
| T3/2026 | 467 | 19,7% | 4,22 | 11,8% | 11,3% |
| T4/2026 | 445 | 20,2% | 4,09 | 14,8% | 13,3% |
| T5/2026 | 294 | 19,7% | 4,06 | 14,6% | 12,2% |
| T6/2026 | 422 | 21,3% | 4,04 | 14,9% | 18,0% |
| T7/2026 | 392 | 19,5% | 4,11 | 13,0% | 17,3% |
| T8/2026 | 359 | 19,6% | 4,05 | 14,2% | 16,7% |
| T9/2026 | 435 | 20,7% | 4,18 | 11,3% | 11,0% |
| T10/2026 | 57 | 15,0% | 3,93 | 22,8% | 5,3% |

*Chủ đề phàn nàn = Lỗi kỹ thuật & hiệu năng, Tài khoản, đăng nhập & kích hoạt gói, Chất lượng audio & giọng đọc, Nhận diện phát âm, ghi âm & luyện nói, Đáp án, chấm điểm & lời giải thích, Dịch thuật & ngôn ngữ hiển thị, Độ khó & mức độ phù hợp trình độ, Số lượng, độ đa dạng & độ sát đề thật của nội dung, Giá, Premium & giới hạn bản miễn phí, Quảng cáo, UX/UI, hướng dẫn sử dụng & hiển thị thiết bị.

Theo language giao diện (top 8): vi – Tiếng Việt: 2.840 (81,4%); en – Tiếng Anh: 258 (7,4%); id – Indonesia: 83 (2,4%); tw – ⚠ 'tw' (mã không chuẩn, nhiều khả năng Trung phồn thể): 73 (2,1%); th – Thái: 72 (2,1%); ru – Nga: 41 (1,2%); my – Myanmar (Burmese): 26 (0,7%); cn – ⚠ 'cn' (mã không chuẩn, nhiều khả năng Trung giản thể): 22 (0,6%)

## 2. Bảng tổng hợp chủ đề

| Chủ đề (AI phân loại) | Số feedback | % tổng text | Rating TB | % 1–2★ | % 4–5★ | Top feature |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 1.991 | 57,1% | 4,53 | 6,2% | 88,7% | home (863), theory (606), exam (184) |
| Không phân loại được | 1.007 | 28,9% | 3,81 | 20,5% | 65,8% | home (413), theory (340), exam (88) |
| Đề xuất tính năng / bổ sung | 126 | 3,6% | 3,77 | 10,3% | 65,9% | home (50), theory (32), exam (14) |
| Giá, Premium & giới hạn bản miễn phí | 119 | 3,4% | 3,45 | 24,4% | 53,8% | home (67), theory (30), pdf (9) |
| Lỗi kỹ thuật & hiệu năng | 104 | 3,0% | 2,78 | 33,7% | 22,1% | home (48), theory (22), exam (8) |
| Người mới bắt đầu – thiếu nền tảng | 76 | 2,2% | 3,49 | 26,3% | 57,9% | home (45), theory (22), exam (6) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 69 | 2,0% | 3,32 | 26,1% | 52,2% | home (32), theory (18), roadmap (5) |
| Chất lượng audio & giọng đọc | 50 | 1,4% | 3,36 | 14,0% | 42,0% | theory (14), listen_practice (11), home (9) |
| Đáp án, chấm điểm & lời giải thích | 48 | 1,4% | 3,35 | 18,8% | 54,2% | theory (12), exam (12), home (9) |
| Độ khó & mức độ phù hợp trình độ | 46 | 1,3% | 3,37 | 28,3% | 52,2% | home (18), theory (15), exam (8) |
| Quảng cáo | 36 | 1,0% | 3,28 | 33,3% | 55,6% | home (26), theory (6), pdf (1) |
| Tài khoản, đăng nhập & kích hoạt gói | 34 | 1,0% | 2,50 | 52,9% | 32,4% | home (25), theory (6), pdf (1) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 34 | 1,0% | 3,79 | 5,9% | 55,9% | home (13), theory (9), exam (4) |
| Dịch thuật & ngôn ngữ hiển thị | 31 | 0,9% | 3,19 | 16,1% | 29,0% | home (13), theory (13), exam (4) |
| Nhận diện phát âm, ghi âm & luyện nói | 28 | 0,8% | 3,04 | 21,4% | 32,1% | theory (20), home (4), arena (1) |
| Tự nhận xét năng lực / kết quả của bản thân | 23 | 0,7% | 3,09 | 39,1% | 39,1% | theory (11), exam (6), home (4) |

- Feedback có ≥ 1 chủ đề phàn nàn/góp ý sản phẩm: **501 (14,4%)**.
- Trong 477 feedback 1–2★: 26,8% có chủ đề phàn nàn; 4,6% chỉ là tự nhận xét bản thân/người mới; 23,7% chỉ có nội dung khen (rating mâu thuẫn text, có thể bấm nhầm sao); 43,2% không phân loại được.

### 2.1 Chủ đề × feature (số feedback)

| Chủ đề | `home` | `theory` | `exam` | `pdf` | `listen_practice` | `document` | `roadmap` | `arena` | `dictionary` | `takenote` | `prediction` | `pronunciation` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 863 | 606 | 184 | 138 | 73 | 49 | 43 | 24 | 4 | 3 | 3 | 1 |
| Không phân loại được | 413 | 340 | 88 | 49 | 34 | 29 | 27 | 16 | 6 | 3 | 1 | 1 |
| Đề xuất tính năng / bổ sung | 50 | 32 | 14 | 1 | 11 | 5 | 9 | 3 | 1 | · | · | · |
| Giá, Premium & giới hạn bản miễn phí | 67 | 30 | 6 | 9 | 3 | 3 | · | 1 | · | · | · | · |
| Lỗi kỹ thuật & hiệu năng | 48 | 22 | 8 | 3 | 3 | 7 | 5 | 6 | 1 | · | · | 1 |
| Người mới bắt đầu – thiếu nền tảng | 45 | 22 | 6 | · | 2 | 1 | · | · | · | · | · | · |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 32 | 18 | 5 | 1 | 3 | 3 | 5 | · | · | 2 | · | · |
| Chất lượng audio & giọng đọc | 9 | 14 | 9 | · | 11 | 2 | 3 | 1 | 1 | · | · | · |
| Đáp án, chấm điểm & lời giải thích | 9 | 12 | 12 | 1 | 6 | 1 | 6 | 1 | · | · | · | · |
| Độ khó & mức độ phù hợp trình độ | 18 | 15 | 8 | 1 | 1 | · | 3 | · | · | · | · | · |
| Quảng cáo | 26 | 6 | 1 | 1 | · | · | 1 | 1 | · | · | · | · |
| Tài khoản, đăng nhập & kích hoạt gói | 25 | 6 | 1 | 1 | · | · | 1 | · | · | · | · | · |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 13 | 9 | 4 | 2 | 2 | · | 3 | 1 | · | · | · | · |
| Dịch thuật & ngôn ngữ hiển thị | 13 | 13 | 4 | · | · | 1 | · | · | · | · | · | · |
| Nhận diện phát âm, ghi âm & luyện nói | 4 | 20 | · | · | 1 | · | 1 | 1 | · | · | · | 1 |
| Tự nhận xét năng lực / kết quả của bản thân | 4 | 11 | 6 | · | · | · | · | 1 | · | · | 1 | · |

### 2.2 Chủ đề × quý (% feedback text trong quý mang nhãn chủ đề)

| Chủ đề | Q1/2026 (n=1.085) | Q2/2026 (n=1.161) | Q3/2026 (n=1.186) | Q4/2026 (n=57) |
| --- | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 57,0% (618) | 57,7% (670) | 56,4% (669) | 59,6% (34) |
| Không phân loại được | 29,9% (324) | 27,9% (324) | 28,7% (340) | 33,3% (19) |
| Đề xuất tính năng / bổ sung | 3,4% (37) | 4,0% (47) | 3,5% (42) | 0,0% (0) |
| Giá, Premium & giới hạn bản miễn phí | 4,1% (44) | 3,2% (37) | 3,1% (37) | 1,8% (1) |
| Lỗi kỹ thuật & hiệu năng | 3,3% (36) | 3,2% (37) | 2,6% (31) | 0,0% (0) |
| Người mới bắt đầu – thiếu nền tảng | 1,4% (15) | 2,6% (30) | 2,5% (30) | 1,8% (1) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 1,5% (16) | 2,2% (26) | 2,3% (27) | 0,0% (0) |
| Chất lượng audio & giọng đọc | 1,7% (18) | 1,6% (18) | 1,2% (14) | 0,0% (0) |
| Đáp án, chấm điểm & lời giải thích | 0,9% (10) | 1,6% (18) | 1,7% (20) | 0,0% (0) |
| Độ khó & mức độ phù hợp trình độ | 0,7% (8) | 1,6% (18) | 1,7% (20) | 0,0% (0) |
| Quảng cáo | 0,6% (7) | 0,9% (10) | 1,6% (19) | 0,0% (0) |
| Tài khoản, đăng nhập & kích hoạt gói | 0,9% (10) | 1,4% (16) | 0,7% (8) | 0,0% (0) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,6% (7) | 0,7% (8) | 1,6% (19) | 0,0% (0) |
| Dịch thuật & ngôn ngữ hiển thị | 0,6% (6) | 1,2% (14) | 0,8% (10) | 1,8% (1) |
| Nhận diện phát âm, ghi âm & luyện nói | 0,9% (10) | 0,5% (6) | 0,9% (11) | 1,8% (1) |
| Tự nhận xét năng lực / kết quả của bản thân | 0,5% (5) | 0,6% (7) | 0,8% (10) | 1,8% (1) |

Q4/2026 chỉ gồm 01–06/10/2026 → mẫu nhỏ.

### 2.3 Chủ đề × Premium/Free (% feedback text của nhóm)

| Chủ đề | Free (n=2.631) | Premium (n=858) |
| --- | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 58,9% | 51,5% |
| Không phân loại được | 29,4% | 27,2% |
| Đề xuất tính năng / bổ sung | 2,7% | 6,3% |
| Giá, Premium & giới hạn bản miễn phí | 3,7% | 2,4% |
| Lỗi kỹ thuật & hiệu năng | 1,6% | 7,1% |
| Người mới bắt đầu – thiếu nền tảng | 2,5% | 1,0% |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 1,3% | 4,1% |
| Chất lượng audio & giọng đọc | 0,8% | 3,5% |
| Đáp án, chấm điểm & lời giải thích | 0,8% | 3,3% |
| Độ khó & mức độ phù hợp trình độ | 1,3% | 1,5% |
| Quảng cáo | 1,2% | 0,6% |
| Tài khoản, đăng nhập & kích hoạt gói | 1,1% | 0,7% |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,7% | 1,7% |
| Dịch thuật & ngôn ngữ hiển thị | 0,6% | 1,6% |
| Nhận diện phát âm, ghi âm & luyện nói | 0,6% | 1,5% |
| Tự nhận xét năng lực / kết quả của bản thân | 0,6% | 0,8% |

## 3. Chi tiết từng chủ đề + trích dẫn tiêu biểu

### 3.1 Khen ngợi / đánh giá tích cực — 1.991 feedback (57,1%)

*Phạm vi:* Khen chung (tốt, hay, hữu ích, dễ hiểu, giúp ôn thi), kể cả câu ngắn kiểu "ok", "good", "bagus", "很好".

- Phân bố rating: 1★ 4,8%, 2★ 1,4%, 3★ 5,0%, 4★ 13,8%, 5★ 75,0%; rating TB 4,53.
- Theo feature: `home` 863, `theory` 606, `exam` 184, `pdf` 138, `listen_practice` 73, `document` 49, `roadmap` 43, `arena` 24, `dictionary` 4, `takenote` 3, `prediction` 3, `pronunciation` 1.
- Premium: 442 (22,2%); Free: 1.549.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (43), Giá, Premium & giới hạn bản miễn phí (29), Người mới bắt đầu – thiếu nền tảng (22).

Trích dẫn tiêu biểu:

- "tốt thêm được nhiều kiến thức bổ ích cho việc tôi đang cần sử dụng thứ tiếng này và giúp tôi giao tiếp ngoại ngữ một cách hãnh diện" — 03/03/2026 · vn · `home` · 5★ · Free
- "rất thích phần mềm này, làm xong có thể xem lại kết quả, tổng hợp đúng sai đều xem được lại trên máy, có thể xem sửa lại lỗi mà không cần mở sách tốt thời gian và công kềnh" — 02/04/2026 · kr · `home` · 5★ · Premium
- "It’s a really good app. It gives me timely notifications for studying and motivates me to study regularly. The reminders help me stay consistent and focused on my studies." — 24/08/2026 · – · `home` · 5★ · Free
- "phần luyện nói cần được cải thiện lại chút vì nói đúng rất nhiều nhưng đưa ra kết quả là 0/40 thực sự hơi hụt hẫng, nhưng rất vui và học cũng hiệu quả" — 26/07/2026 · vn · `theory` · 4★ · Free
- "tất cả tình năng đều rất tốt. cách trình bày wed thuận tiện và dễ nhìn. mình mong chờ tính năng tạo flashcard và phụ đề video của app" — 27/04/2026 · vn · `theory` · 5★ · Premium
- "học rất hay nhưng phải nạp thêm tiền để có thể học tiếp chủ đế mới , app này dành cho những bn có tài chính riêng hoặc nhờ ba mẹ còn tôi thì phải dừng lại thôi 🇰🇷🇰🇷🇻🇳🇻🇳" — 29/04/2026 · vn · `pdf` · 4★ · Free
- "phương pháp cũng lộ trình học cùng migi toppik rất hiệu quả đa dạng từ . có phần luyện viết nói nghe giúp việc học cải thiện hơn ngoài ra còn có phần kiểm tra với học lại phần làm sai giúp ghi nhớ..." — 10/07/2026 · vn · `home` · 5★ · Free
- "mình có nghe nói mọi người nói rằng đây là ứng dụng giúp họ hc giỏi tiếng hàn , vừa vào tôi đã rất vui đc hc ở đây bn nhớ cho mình biết các bảng chữ cái hàn nhé i love you bn / bye bye" — 15/08/2026 · vn · `theory` · 5★ · Free
- "nội dung các khoá học ok nhưng phần mềm thấy hơi lag, mình học bằng doulingo thì thấy mượt hơn" — 24/09/2026 · vn · `home` · 5★ · Premium
- "dùng để học và ôn topik cũng ổn, luyện tập được cả 4 kỹ năng nên sẽ không lo là học không đều 4 kỹ năng" — 03/04/2026 · kr · `home` · 4★ · Premium
- "it's an amazing app for learners who wants to learn language at their own and interest." — 14/08/2026 · in · `theory` · 4★ · Free
- "không có gì, mình muốn trải nghiệm trên máy tính tốt hơn, nếu có tự động chuyển dạng bài ôn tập thì tốt" — 19/06/2026 · vn · `listen_practice` · 5★ · Premium

### 3.2 Không phân loại được — 1.007 feedback (28,9%)

*Phạm vi:* Ký tự ngẫu nhiên, chỉ có số (vd điểm mục tiêu "200"), chào hỏi, câu không liên quan, hoặc ngôn ngữ/cách diễn đạt mà bộ luật không bắt được.

- Phân bố rating: 1★ 15,5%, 2★ 5,0%, 3★ 13,7%, 4★ 14,9%, 5★ 50,9%; rating TB 3,81.
- Theo feature: `home` 413, `theory` 340, `exam` 88, `pdf` 49, `listen_practice` 34, `document` 29, `roadmap` 27, `arena` 16, `dictionary` 6, `takenote` 3, `pronunciation` 1, `prediction` 1.
- Premium: 233 (23,1%); Free: 774.
- Trong đó: chỉ là số 63; ≤ 2 ký tự 223.

Trích dẫn tiêu biểu:

- "i want to review recently studied vocab and grammar in context. i want topik-style questions that specifically contain grammar and vocab that I’ve recently studied." — 22/04/2026 · kr · `theory` · 4★ · Premium
- "Some of the questions didn't have instructions on what kind of question it was. One was a "which was NOT correct", but it wasn't labeled as such...but I figured it out anyway." — 04/10/2026 · jp · `exam` · 4★ · Free
- "Mình mong đấu trường topik sẽ fix lại chỗ này: Khi làm người thi cũng có thể hoàn thành xong trước đó để qua phần khác chứ làm xong phần này mà chờ rất lâu và tốn thời gian để làm phần khác." — 22/03/2026 · vn · `arena` · 2★ · Premium
- "Though I answered all the questions correctly but it shows the result is 97%.Before it was 88%.But I'm not getting why!!?" — 19/08/2026 · bd · `theory` · 4★ · Premium
- "Tôi nhất định đi du hc hàn năm19 tuổi và Migii Topik sẽ là ng bn đồng hành quan trọng ko thể thiếu của tôi!" — 05/08/2026 · vn · `home` · 5★ · Free
- "bình thường nhiều từ quá lạ không thể sử dụng cho hằng ngày,bắt học quá nhiều lần" — 19/07/2026 · vn · `theory` · 3★ · Free

### 3.3 Đề xuất tính năng / bổ sung — 126 feedback (3,6%)

*Phạm vi:* Mong muốn cụ thể: flashcard, gõ/viết tay, bút cảm ứng, video chữa đề, đọc tự động, lưu từ, xem lại bài, chia section, offline...

- Phân bố rating: 1★ 5,6%, 2★ 4,8%, 3★ 23,8%, 4★ 38,9%, 5★ 27,0%; rating TB 3,77.
- Theo feature: `home` 50, `theory` 32, `exam` 14, `listen_practice` 11, `roadmap` 9, `document` 5, `arena` 3, `dictionary` 1, `pdf` 1.
- Premium: 54 (42,9%); Free: 72.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (43), Giá, Premium & giới hạn bản miễn phí (12), Độ khó & mức độ phù hợp trình độ (10).

Trích dẫn tiêu biểu:

- "mấy phần đọc hoặc nghe ấy, muốn giải thích ngữ pháp và từ vựng rõ ràng hơn. có những cái theo cụm nên giải thích theo cụm" — 01/04/2026 · vn · `document` · 4★ · Premium
- "phần hình ảnh hay bị lag, không hiện hình thì sao mà làm được??? kết nối mạng đảm bảo 100% ổn nên chắc chắn là do lỗi của app" — 15/06/2026 · vn · `exam` · 2★ · Premium
- "could you please check the details of Translation in Thai because it’s not correct in the description I think all the tests exam." — 22/06/2026 · th · `exam` · 3★ · Premium
- "lúc nộp bài xong quảng cáo hiện lên nhưng không có dấu xoá quảng cáo sau khi coi xong, nên phải xoá tác vụ app và vào lại mỗi lần chấm bài, làm như vậy hơi mất công" — 13/07/2026 · kr · `home` · 4★ · Free
- "tôi nghĩ ứng dụng cần thêm phần giới thiệu cách sử dụng app sẽ tốt hơn cho người chưa biết đến ứng dụng cũng như giuap người học mới dễ dàng tiếp cận đến ứng dụng hơn" — 20/08/2026 · vn · `home` · 3★ · Free
- "Please invest in a better AI reading voice. And I wish the instructions were written above each question like how it appears on the TOPIK exam" — 30/03/2026 · kr · `listen_practice` · 2★ · Premium
- "rất tốt, không bị gò bó thời gian, rảnh giờ nào có thể học giờ đó rất tiện, nhưng mà bàn phím mình không có tiếng hàn nên rất khó bấm chữ trên laptop, còn trên điện thoại thì rất thoải mái" — 05/02/2026 · vn · `theory` · 4★ · Premium
- "mình nghĩ các bạn giúp mình học dễ hơn cũng như tiếp xúc với tiếng Hàn nhanh,nhưng mình nghĩ bạn nên cho thêm tính năng phỏng vấn hoặc làm bài kiểm tra trình độ tiếng Hàn 1 cách tốt nhất nhá,cảm ơnnnn" — 27/06/2026 · – · `home` · 4★ · Free
- "mới vào không biết ấn đâu luôn=)) nên có thêm hướng dẫn đi từ học bảng chữ cái đến ghép âm, nối âm,…dành cho người mới học!" — 10/05/2026 · vn · `theory` · 4★ · Free
- "Mới thử chưa kịp xem bao quát có gì hay thì làm 1 bài là QC ngay. Mong app cho học/ xem thử vài bài xem hay k mới biết mà mua gói học hay k. mà QC k biết tắt thế nào luôn, phải thoát luôn app" — 14/07/2026 · – · `home` · 3★ · Free
- "có một số câu hỏi mình muốn xem giải thích để hiểu nhưng giải thích không chi tiết, từ mới mình xem cũng không sát nghĩa theo đoạn và bị phân tách từ nên khá khó hiểu." — 30/06/2026 · vn · `exam` · 4★ · Premium
- "nhiều audio bị thiếu so với script, mong Migii mau sửa lỗi ạ / với cả ngữ điệu audio nghe ngang, không giống lúc nói giao tiếp chút nào" — 14/09/2026 · vn · `listen_practice` · 3★ · Premium

### 3.4 Giá, Premium & giới hạn bản miễn phí — 119 feedback (3,4%)

*Phạm vi:* Phải trả phí/nhiều nội dung bị khóa, bản free quá ít, giá cao (đặc biệt với học sinh), muốn miễn phí/xem quảng cáo để mở.

- Phân bố rating: 1★ 19,3%, 2★ 5,0%, 3★ 21,8%, 4★ 19,3%, 5★ 34,5%; rating TB 3,45.
- Theo feature: `home` 67, `theory` 30, `pdf` 9, `exam` 6, `listen_practice` 3, `document` 3, `arena` 1.
- Premium: 21 (17,6%); Free: 98.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (29), Đề xuất tính năng / bổ sung (12), Tài khoản, đăng nhập & kích hoạt gói (8).

Trích dẫn tiêu biểu:

- "học rất hay nhưng phải nạp thêm tiền để có thể học tiếp chủ đế mới , app này dành cho những bn có tài chính riêng hoặc nhờ ba mẹ còn tôi thì phải dừng lại thôi 🇰🇷🇰🇷🇻🇳🇻🇳" — 29/04/2026 · vn · `pdf` · 4★ · Free
- "tui vẫn chưa biết cách sử dụng app ạ😭. >10 bài từ vựng mà mình chỉ được học 1 bài thui ạ, mấy bài kia phải nâng lên prenium cơ😭" — 04/09/2026 · vn · `theory` · 2★ · Free
- "Can only be used when you upgrade to premium. Cant be used by people who love the language." — 06/09/2026 · ph · `theory` · 3★ · Free
- "I'd like it if i could experience a few more things as free before making the decision to buy" — 09/02/2026 · in · `theory` · 4★ · Free
- "Too expensive. doesn't have detail explain why the certain answer is the real answer." — 13/04/2026 · sg · `pdf` · 3★ · Premium
- "sao k mở khoá mà phải mất tiền vậy vậy thì tải app để làm gì app mở hết phần khoá thì tốt cảm ơn" — 08/01/2026 · – · `home` · 3★ · Free
- "các từ vựng bài học bị khóa phải đóng tiền mới cho học" — 24/04/2026 · vn · `home` · 3★ · Free
- "phần học qua video luyện nói cần cải thiện hơn, phần viêtd vẫn còn hạn chế" — 07/05/2026 · kr · `arena` · 3★ · Premium
- "ko có tiền nạp là không có bao nhiêu từ vững với ngữ pháp cả" — 25/02/2026 · – · `home` · 1★ · Free
- "cho dùng thử 3 ngày mấy cái đóng phí đc ko?" — 17/01/2026 · vn · `home` · 1★ · Free
- "why all in money 🥲as a student it’s hard for me to pay 🙁" — 11/06/2026 · – · `home` · 3★ · Free
- "nó phải nộp tiền để nâng cấp nên ko thích cho lm" — 28/02/2026 · – · `home` · 4★ · Free

### 3.5 Lỗi kỹ thuật & hiệu năng — 104 feedback (3,0%)

*Phạm vi:* Bug, lag, crash, đơ, không tải/không hiển thị câu hỏi–hình–audio, mất/không lưu tiến độ, lỗi trên web/PC.

- Phân bố rating: 1★ 21,2%, 2★ 12,5%, 3★ 44,2%, 4★ 11,5%, 5★ 10,6%; rating TB 2,78.
- Theo feature: `home` 48, `theory` 22, `exam` 8, `document` 7, `arena` 6, `roadmap` 5, `pdf` 3, `listen_practice` 3, `dictionary` 1, `pronunciation` 1.
- Premium: 61 (58,7%); Free: 43.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (14), Chất lượng audio & giọng đọc (12), UX/UI, hướng dẫn sử dụng & hiển thị thiết bị (10).

Trích dẫn tiêu biểu:

- "Phát âm hoài mà vẫn lỗi ko nghe thấy nói gì, sử dụng máy tính và tai nghe, cũng đã tháo tai nghe để nói trực tiếp cùng máy nhưng vẫn ko được." — 17/06/2026 · vn · `theory` · 1★ · Free
- "nhiều audio bị thiếu so với script, mong Migii mau sửa lỗi ạ / với cả ngữ điệu audio nghe ngang, không giống lúc nói giao tiếp chút nào" — 14/09/2026 · vn · `listen_practice` · 3★ · Premium
- "Tài khoản của mình dùng trên 2 thiết bị laptop và điện thoại nhưng mình thực hành và làm bài trên laptop lại không được cập nhật lên điện thoại" — 12/04/2026 · vn · `roadmap` · 2★ · Premium
- "phần hình ảnh hay bị lag, không hiện hình thì sao mà làm được??? kết nối mạng đảm bảo 100% ổn nên chắc chắn là do lỗi của app" — 15/06/2026 · vn · `exam` · 2★ · Premium
- "When it works correctly it is a fantastic app, but there are often bugs in it. like being atuck on one question and can't Move forward." — 30/07/2026 · au · `home` · 3★ · Free
- "when the test is nearly done, it reloads suddenly and I have to do it ince again from the beginning" — 19/08/2026 · jp · `exam` · 2★ · Premium
- "mình muốn cậu giúp mh ôn tập để có thể thi đỗ topik 4 vào lần thi tháng 4 tới hãy giúp tớ chỉ lỗi sai và rèn luyện nhé" — 13/03/2026 · kr · `home` · 3★ · Premium
- "sao k mở khoá mà phải mất tiền vậy vậy thì tải app để làm gì app mở hết phần khoá thì tốt cảm ơn" — 08/01/2026 · – · `home` · 3★ · Free
- "the app could use some work. marking wrong answers with green is not helping. it also gets stuck every so often." — 29/07/2026 · ca · `theory` · 3★ · Premium
- "thoát ra k tiếp tục làm kiểm tra đc phải làm lại từ đầu" — 28/01/2026 · vn · `theory` · 3★ · Premium
- "trouble signing in profile (Google and icloud) - stuck on loading" — 27/05/2026 · – · `home` · 3★ · Free
- "phần mềm chưa đồng bộ tốt trên tất cả thiết bị. còn lại thì mình hài lòng" — 18/06/2026 · vn · `theory` · 4★ · Premium

### 3.6 Người mới bắt đầu – thiếu nền tảng — 76 feedback (2,2%)

*Phạm vi:* User mới học, chưa biết chữ (bảng chữ cái, hiragana/kanji, pinyin), muốn học từ cơ bản/có phiên âm trước khi làm đề.

- Phân bố rating: 1★ 19,7%, 2★ 6,6%, 3★ 15,8%, 4★ 21,1%, 5★ 36,8%; rating TB 3,49.
- Theo feature: `home` 45, `theory` 22, `exam` 6, `listen_practice` 2, `document` 1.
- Premium: 9 (11,8%); Free: 67.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (22), Đề xuất tính năng / bổ sung (10), Lỗi kỹ thuật & hiệu năng (3).

Trích dẫn tiêu biểu:

- "mình có nghe nói mọi người nói rằng đây là ứng dụng giúp họ hc giỏi tiếng hàn , vừa vào tôi đã rất vui đc hc ở đây bn nhớ cho mình biết các bảng chữ cái hàn nhé i love you bn / bye bye" — 15/08/2026 · vn · `theory` · 5★ · Free
- "The designed roadmap assessment was not appropriate because th beginner cannot answer logicaly where is the answer it in just fluke and fortunately it gives most of the answers as correct in form" — 15/07/2026 · in · `home` · 3★ · Free
- "mới vào không biết ấn đâu luôn=)) nên có thêm hướng dẫn đi từ học bảng chữ cái đến ghép âm, nối âm,…dành cho người mới học!" — 10/05/2026 · vn · `theory` · 4★ · Free
- "Mới thử chưa kịp xem bao quát có gì hay thì làm 1 bài là QC ngay. Mong app cho học/ xem thử vài bài xem hay k mới biết mà mua gói học hay k. mà QC k biết tắt thế nào luôn, phải thoát luôn app" — 14/07/2026 · – · `home` · 3★ · Free
- "nhiều từ vựng mới, có một vài chỗ ở khung tiếng Việt bị lỗi (có xen vào chữ tiếng Hàn)" — 03/05/2026 · vn · `theory` · 5★ · Premium
- "tôi mới dùng app và cảm thấy dễ dùng hơn lm cho ng dùng có hứng thú học hơn và dễ hiểu" — 07/04/2026 · vn · `theory` · 5★ · Premium
- "áp rất ok . mình mới bắt đầu học tiếng từ con số 0 vô áp này thì có rất nhiều từ vựng để học lun" — 21/06/2026 · vn · `home` · 5★ · Free
- "when the test is nearly done, it reloads suddenly and I have to do it ince again from the beginning" — 19/08/2026 · jp · `exam` · 2★ · Premium
- "app rất chi tiết, bài học phù hợp với người mới, chia từng trình độ rõ ràng, có thể luyện thi Topik qua app" — 04/08/2026 · vn · `home` · 5★ · Free
- "nếu cải thiện hơn thì hãy lập thêm học tiếng hàn cơ bản cho ng mới bắt đầu trên này nha tại mih mới học tiếng hàn á" — 10/08/2026 · vn · `home` · 5★ · Free
- "vì tôi vừa mới học tiếng và một sô từ vựng thôi nên chưa làm được tôi đang thử thôi" — 08/03/2026 · vn · `exam` · 4★ · Free
- "áp rất tốt có rất nhiều từ hay và giải chi tiết nhưng có một mức chưa hài lòng là cho ng mới bắt đầu thì sẽ ko hiểu" — 25/07/2026 · vn · `home` · 5★ · Free

### 3.7 UX/UI, hướng dẫn sử dụng & hiển thị thiết bị — 69 feedback (2,0%)

*Phạm vi:* Khó dùng, không biết bắt đầu/dùng thế nào, giao diện chưa trực quan, chữ nhỏ/khó đọc, lỗi hiển thị iPad/PC/web, thao tác bút, nhắc nhở gây khó chịu.

- Phân bố rating: 1★ 18,8%, 2★ 7,2%, 3★ 21,7%, 4★ 27,5%, 5★ 24,6%; rating TB 3,32.
- Theo feature: `home` 32, `theory` 18, `roadmap` 5, `exam` 5, `listen_practice` 3, `document` 3, `takenote` 2, `pdf` 1.
- Premium: 35 (50,7%); Free: 34.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (14), Lỗi kỹ thuật & hiệu năng (10), Đề xuất tính năng / bổ sung (8).

Trích dẫn tiêu biểu:

- "rất tốt, không bị gò bó thời gian, rảnh giờ nào có thể học giờ đó rất tiện, nhưng mà bàn phím mình không có tiếng hàn nên rất khó bấm chữ trên laptop, còn trên điện thoại thì rất thoải mái" — 05/02/2026 · vn · `theory` · 4★ · Premium
- "The interface is fine, but when I submit test results, I’m taken to a game page that I can’t get out of. Advertising sucks." — 16/08/2026 · – · `home` · 3★ · Free
- "Tài khoản của mình dùng trên 2 thiết bị laptop và điện thoại nhưng mình thực hành và làm bài trên laptop lại không được cập nhật lên điện thoại" — 12/04/2026 · vn · `roadmap` · 2★ · Premium
- "Phát âm hoài mà vẫn lỗi ko nghe thấy nói gì, sử dụng máy tính và tai nghe, cũng đã tháo tai nghe để nói trực tiếp cùng máy nhưng vẫn ko được." — 17/06/2026 · vn · `theory` · 1★ · Free
- "The designed roadmap assessment was not appropriate because th beginner cannot answer logicaly where is the answer it in just fluke and fortunately it gives most of the answers as correct in form" — 15/07/2026 · in · `home` · 3★ · Free
- "mới vào không biết ấn đâu luôn=)) nên có thêm hướng dẫn đi từ học bảng chữ cái đến ghép âm, nối âm,…dành cho người mới học!" — 10/05/2026 · vn · `theory` · 4★ · Free
- "I’m very satisfied with this app - I think it’s better than a textbook. / my only issue is the tablet version, specifically on iPad. it is not possible to open grammar points, but everything else works" — 17/01/2026 · jp · `home` · 4★ · Premium
- "tôi nghĩ ứng dụng cần thêm phần giới thiệu cách sử dụng app sẽ tốt hơn cho người chưa biết đến ứng dụng cũng như giuap người học mới dễ dàng tiếp cận đến ứng dụng hơn" — 20/08/2026 · vn · `home` · 3★ · Free
- "tui vẫn chưa biết cách sử dụng app ạ😭. >10 bài từ vựng mà mình chỉ được học 1 bài thui ạ, mấy bài kia phải nâng lên prenium cơ😭" — 04/09/2026 · vn · `theory` · 2★ · Free
- "phần câu hỏi đọc hiểu không sao chép được , khó khăn khi không biết từ sẽ không paste trên app dịch được" — 21/04/2026 · kr · `home` · 3★ · Free
- "the interface on the ipad is too big. everything is way too big. i shouldnt have to scroll down so much." — 14/08/2026 · ca · `home` · 3★ · Premium
- "tôi thấy rất phù hợp cho những bạn bận rộn không có thời gian. Học dễ hiểu và có hướng dẫn chi tiết" — 22/02/2026 · sg · `theory` · 4★ · Premium

### 3.8 Chất lượng audio & giọng đọc — 50 feedback (1,4%)

*Phạm vi:* Audio rè/nhỏ/to nhỏ thất thường, giọng AI/robot, tốc độ đọc, audio không phát, audio không khớp script/đáp án.

- Phân bố rating: 1★ 4,0%, 2★ 10,0%, 3★ 44,0%, 4★ 30,0%, 5★ 12,0%; rating TB 3,36.
- Theo feature: `theory` 14, `listen_practice` 11, `home` 9, `exam` 9, `roadmap` 3, `document` 2, `dictionary` 1, `arena` 1.
- Premium: 30 (60,0%); Free: 20.
- Hay đi kèm chủ đề: Lỗi kỹ thuật & hiệu năng (12), Đề xuất tính năng / bổ sung (9), Khen ngợi / đánh giá tích cực (4).

Trích dẫn tiêu biểu:

- "Please invest in a better AI reading voice. And I wish the instructions were written above each question like how it appears on the TOPIK exam" — 30/03/2026 · kr · `listen_practice` · 2★ · Premium
- "nhiều audio bị thiếu so với script, mong Migii mau sửa lỗi ạ / với cả ngữ điệu audio nghe ngang, không giống lúc nói giao tiếp chút nào" — 14/09/2026 · vn · `listen_practice` · 3★ · Premium
- "Tông giọng ở những đuôi câu hỏi đi xuống nên đôi khi không nhận ra được. Cần fix thêm ạ" — 24/09/2026 · vn · `listen_practice` · 3★ · Premium
- "âm thanh của các đoạn nghe không đồng đều. Lúc nhanh lúc chậm, lúc bị rè, lúc giọng đọc không rõ" — 06/06/2026 · kr · `listen_practice` · 1★ · Premium
- "some audios do not have the right intonation, it seems like AI is reading it" — 21/02/2026 · vn · `dictionary` · 4★ · Premium
- "đáp án khác file nghe khác bank tiền lại đây" — 05/04/2026 · vn · `exam` · 1★ · Premium
- "I could not record my voice for speaking task" — 09/03/2026 · vn · `theory` · 3★ · Premium
- "Có nhiều câu sử dụng audio AI, nghe rất là khó nghe" — 12/03/2026 · kr · `roadmap` · 4★ · Premium

### 3.9 Đáp án, chấm điểm & lời giải thích — 48 feedback (1,4%)

*Phạm vi:* Đáp án sai/không khớp, chọn đúng mà báo sai, chấm điểm (viết/nói) khó hiểu, thiếu hoặc giải thích chưa rõ, AI giải thích lan man.

- Phân bố rating: 1★ 16,7%, 2★ 2,1%, 3★ 27,1%, 4★ 37,5%, 5★ 16,7%; rating TB 3,35.
- Theo feature: `theory` 12, `exam` 12, `home` 9, `listen_practice` 6, `roadmap` 6, `document` 1, `arena` 1, `pdf` 1.
- Premium: 28 (58,3%); Free: 20.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (21), Đề xuất tính năng / bổ sung (10), Giá, Premium & giới hạn bản miễn phí (3).

Trích dẫn tiêu biểu:

- "có một số câu hỏi mình muốn xem giải thích để hiểu nhưng giải thích không chi tiết, từ mới mình xem cũng không sát nghĩa theo đoạn và bị phân tách từ nên khá khó hiểu." — 30/06/2026 · vn · `exam` · 4★ · Premium
- "lúc nộp bài xong quảng cáo hiện lên nhưng không có dấu xoá quảng cáo sau khi coi xong, nên phải xoá tác vụ app và vào lại mỗi lần chấm bài, làm như vậy hơi mất công" — 13/07/2026 · kr · `home` · 4★ · Free
- "The designed roadmap assessment was not appropriate because th beginner cannot answer logicaly where is the answer it in just fluke and fortunately it gives most of the answers as correct in form" — 15/07/2026 · in · `home` · 3★ · Free
- "mấy phần đọc hoặc nghe ấy, muốn giải thích ngữ pháp và từ vựng rõ ràng hơn. có những cái theo cụm nên giải thích theo cụm" — 01/04/2026 · vn · `document` · 4★ · Premium
- "Too expensive. doesn't have detail explain why the certain answer is the real answer." — 13/04/2026 · sg · `pdf` · 3★ · Premium
- "the app could use some work. marking wrong answers with green is not helping. it also gets stuck every so often." — 29/07/2026 · ca · `theory` · 3★ · Premium
- "chọn đáp án xong bấm kiểm tra rồi bấm tiếp theo mới nhảy câu thì hơi mất thời gian" — 10/09/2026 · kr · `theory` · 4★ · Premium
- "từng câu có giải thích chi tiết và thuận tiện cho việc học tập ." — 29/06/2026 · kr · `listen_practice` · 4★ · Premium

### 3.10 Độ khó & mức độ phù hợp trình độ — 46 feedback (1,3%)

*Phạm vi:* Đề quá khó/quá dễ, không đúng level (vd kanji vượt N5/N4), độ khó không đồng đều.

- Phân bố rating: 1★ 23,9%, 2★ 4,3%, 3★ 19,6%, 4★ 15,2%, 5★ 37,0%; rating TB 3,37.
- Theo feature: `home` 18, `theory` 15, `exam` 8, `roadmap` 3, `listen_practice` 1, `pdf` 1.
- Premium: 13 (28,3%); Free: 33.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (13), Đề xuất tính năng / bổ sung (10), UX/UI, hướng dẫn sử dụng & hiển thị thiết bị (2).

Trích dẫn tiêu biểu:

- "có một số câu hỏi mình muốn xem giải thích để hiểu nhưng giải thích không chi tiết, từ mới mình xem cũng không sát nghĩa theo đoạn và bị phân tách từ nên khá khó hiểu." — 30/06/2026 · vn · `exam` · 4★ · Premium
- "mình nghĩ các bạn giúp mình học dễ hơn cũng như tiếp xúc với tiếng Hàn nhanh,nhưng mình nghĩ bạn nên cho thêm tính năng phỏng vấn hoặc làm bài kiểm tra trình độ tiếng Hàn 1 cách tốt nhất nhá,cảm ơnnnn" — 27/06/2026 · – · `home` · 4★ · Free
- "rất tốt, không bị gò bó thời gian, rảnh giờ nào có thể học giờ đó rất tiện, nhưng mà bàn phím mình không có tiếng hàn nên rất khó bấm chữ trên laptop, còn trên điện thoại thì rất thoải mái" — 05/02/2026 · vn · `theory` · 4★ · Premium
- "không có phần tra từ trên các câu hỏi mình không biết và thêm từ vào sổ tay hơi khó" — 05/06/2026 · vn · `home` · 3★ · Premium
- "giọng đọc bài nghe bị khó nghe, hơi nhanh" — 13/05/2026 · vn · `exam` · 3★ · Free
- "giải thích không phù hợp với đáp án nếu có tiếp thu thực sự hãy để đánh giá" — 12/05/2026 · kr · `exam` · 1★ · Premium
- "hơi bất tiện khi thoát rồi vào lại rất khó" — 02/06/2026 · kr · `home` · 3★ · Free
- "lộ trình topik2 thì nên cho những bài khó hơn để ôn dễ như này bao giờ mới giỏi" — 28/04/2026 · kr · `roadmap` · 1★ · Free

### 3.11 Quảng cáo — 36 feedback (1,0%)

*Phạm vi:* Quảng cáo nhiều/gây gián đoạn, khó tắt, vẫn thấy quảng cáo dù đã trả phí.

- Phân bố rating: 1★ 22,2%, 2★ 11,1%, 3★ 11,1%, 4★ 27,8%, 5★ 27,8%; rating TB 3,28.
- Theo feature: `home` 26, `theory` 6, `pdf` 1, `roadmap` 1, `arena` 1, `exam` 1.
- Premium: 5 (13,9%); Free: 31.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (6), Đề xuất tính năng / bổ sung (6), Giá, Premium & giới hạn bản miễn phí (4).

Trích dẫn tiêu biểu:

- "lúc nộp bài xong quảng cáo hiện lên nhưng không có dấu xoá quảng cáo sau khi coi xong, nên phải xoá tác vụ app và vào lại mỗi lần chấm bài, làm như vậy hơi mất công" — 13/07/2026 · kr · `home` · 4★ · Free
- "The interface is fine, but when I submit test results, I’m taken to a game page that I can’t get out of. Advertising sucks." — 16/08/2026 · – · `home` · 3★ · Free
- "Mới thử chưa kịp xem bao quát có gì hay thì làm 1 bài là QC ngay. Mong app cho học/ xem thử vài bài xem hay k mới biết mà mua gói học hay k. mà QC k biết tắt thế nào luôn, phải thoát luôn app" — 14/07/2026 · – · `home` · 3★ · Free
- "mua gói ai luôn nhưng cảm giác khóa học không nhiều như quảng cáo" — 29/07/2026 · kr · `theory` · 3★ · Premium
- "qc free mà vô phải đk vip nên trừ một sao" — 08/07/2026 · vn · `home` · 4★ · Free
- ". Quảng cáo quá nhiều, gián đoạn học tập" — 05/04/2026 · kr · `theory` · 2★ · Free

### 3.12 Tài khoản, đăng nhập & kích hoạt gói — 34 feedback (1,0%)

*Phạm vi:* Không đăng nhập/đăng ký được, mất tài khoản khi đổi máy, đã thanh toán nhưng chưa mở khóa, lỗi thanh toán, quyền lợi gói không như kỳ vọng.

- Phân bố rating: 1★ 47,1%, 2★ 5,9%, 3★ 14,7%, 4★ 14,7%, 5★ 17,6%; rating TB 2,50.
- Theo feature: `home` 25, `theory` 6, `pdf` 1, `roadmap` 1, `exam` 1.
- Premium: 6 (17,6%); Free: 28.
- Hay đi kèm chủ đề: Giá, Premium & giới hạn bản miễn phí (8), Lỗi kỹ thuật & hiệu năng (7), Khen ngợi / đánh giá tích cực (7).

Trích dẫn tiêu biểu:

- "Mới thử chưa kịp xem bao quát có gì hay thì làm 1 bài là QC ngay. Mong app cho học/ xem thử vài bài xem hay k mới biết mà mua gói học hay k. mà QC k biết tắt thế nào luôn, phải thoát luôn app" — 14/07/2026 · – · `home` · 3★ · Free
- "Tài khoản của mình dùng trên 2 thiết bị laptop và điện thoại nhưng mình thực hành và làm bài trên laptop lại không được cập nhật lên điện thoại" — 12/04/2026 · vn · `roadmap` · 2★ · Premium
- "Tại sao tôi đã kiểm tra bài nhiêu lần mà vẫn ko đăng mập mới vậy rốt cuộc nó chỉ cho học ổn bài thôi à" — 09/06/2026 · vn · `theory` · 1★ · Free
- "mua gói ai luôn nhưng cảm giác khóa học không nhiều như quảng cáo" — 29/07/2026 · kr · `theory` · 3★ · Premium
- "Gỡ mục xoá tài khoản,và fix lỗi từ vựng chưa thuộc" — 03/05/2026 · kr · `home` · 2★ · Premium
- "có nhiều cái ko đc mở pk đăng nhập hay nộp tiền." — 26/04/2026 · – · `home` · 4★ · Free
- "Bạn toàn cho là đăng nhập mà lại có ít bài học" — 31/08/2026 · – · `home` · 4★ · Free
- "tôi đã lưu để lúc làm nhưng ko dc tính điểm" — 02/06/2026 · kr · `exam` · 4★ · Free

### 3.13 Số lượng, độ đa dạng & độ sát đề thật của nội dung — 34 feedback (1,0%)

*Phạm vi:* Câu hỏi lặp lại, ít đề/ít bài, nội dung sơ sài, không giống đề thi thật/official, muốn thêm đề & dạng bài.

- Phân bố rating: 1★ 2,9%, 2★ 2,9%, 3★ 38,2%, 4★ 23,5%, 5★ 32,4%; rating TB 3,79.
- Theo feature: `home` 13, `theory` 9, `exam` 4, `roadmap` 3, `listen_practice` 2, `pdf` 2, `arena` 1.
- Premium: 15 (44,1%); Free: 19.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (11), Đề xuất tính năng / bổ sung (9), Độ khó & mức độ phù hợp trình độ (2).

Trích dẫn tiêu biểu:

- "không có phần tra từ trên các câu hỏi mình không biết và thêm từ vào sổ tay hơi khó" — 05/06/2026 · vn · `home` · 3★ · Premium
- "nhiều câu hỏi bị lặp lại. vài câu hình ảnh nhìn không rõ số liệu" — 21/07/2026 · kr · `roadmap` · 3★ · Premium
- "Bạn toàn cho là đăng nhập mà lại có ít bài học" — 31/08/2026 · – · `home` · 4★ · Free
- "ôk lém nhưng mình muốn bài học đa dạng hơn về các kĩ năng â🥰" — 04/01/2026 · vn · `theory` · 4★ · Free
- "nên tạo thêm nhiều dạng bài và hãy đảo thứ tự để học từ vựng hiệu quả hơn" — 14/07/2026 · vn · `theory` · 4★ · Premium
- "Ngữ pháp giải thích hơi ít và không bám thực tế" — 10/09/2026 · vn · `theory` · 4★ · Premium
- "i had to repeat many times for speaking questions" — 06/08/2026 · kr · `theory` · 3★ · Free
- "mình muốn dịch thêm nhiều tự vựng chi tiết hơn ở các bài văn" — 09/06/2026 · vn · `exam` · 3★ · Free

### 3.14 Dịch thuật & ngôn ngữ hiển thị — 31 feedback (0,9%)

*Phạm vi:* Bản dịch sai/thiếu (Thái, Indonesia, Trung, Nga, Anh...), app hiện sai ngôn ngữ đã chọn, muốn có giải thích bằng tiếng mẹ đẻ.

- Phân bố rating: 1★ 9,7%, 2★ 6,5%, 3★ 54,8%, 4★ 12,9%, 5★ 16,1%; rating TB 3,19.
- Theo feature: `home` 13, `theory` 13, `exam` 4, `document` 1.
- Premium: 14 (45,2%); Free: 17.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (6), Lỗi kỹ thuật & hiệu năng (4), Khen ngợi / đánh giá tích cực (4).

Trích dẫn tiêu biểu:

- "could you please check the details of Translation in Thai because it’s not correct in the description I think all the tests exam." — 22/06/2026 · th · `exam` · 3★ · Premium
- "Eğitim dilini türkçe seçmeme tağmen yazılar tamamen türkçe değil, bazı harfler çıkmıyor" — 13/05/2026 · tr · `home` · 3★ · Premium
- "phần câu hỏi đọc hiểu không sao chép được , khó khăn khi không biết từ sẽ không paste trên app dịch được" — 21/04/2026 · kr · `home` · 3★ · Free
- "mình muốn dịch thêm nhiều tự vựng chi tiết hơn ở các bài văn" — 09/06/2026 · vn · `exam` · 3★ · Free
- "I would like to have more english --> korean translation just by text (keyboard)" — 05/02/2026 · es · `theory` · 4★ · Premium
- "thêm phần hiện nghĩa tiếng Việt rồi gõ tiếng Hàn vào" — 30/01/2026 · vn · `theory` · 4★ · Premium
- "Không viết ra tiếng việt để người việt phát âm rõ hơn" — 22/01/2026 · vn · `theory` · 3★ · Premium
- "dịch từ trong đoạn còn chưa 9 xác" — 11/04/2026 · kr · `home` · 3★ · Free

### 3.15 Nhận diện phát âm, ghi âm & luyện nói — 28 feedback (0,8%)

*Phạm vi:* Micro/ghi âm không hoạt động, AI không nhận đúng phát âm, chấm phần nói chưa chuẩn, thiếu phần luyện nói.

- Phân bố rating: 1★ 14,3%, 2★ 7,1%, 3★ 46,4%, 4★ 25,0%, 5★ 7,1%; rating TB 3,04.
- Theo feature: `theory` 20, `home` 4, `arena` 1, `roadmap` 1, `pronunciation` 1, `listen_practice` 1.
- Premium: 13 (46,4%); Free: 15.
- Hay đi kèm chủ đề: Chất lượng audio & giọng đọc (4), Lỗi kỹ thuật & hiệu năng (3), Đề xuất tính năng / bổ sung (3).

Trích dẫn tiêu biểu:

- "phần luyện nói cần được cải thiện lại chút vì nói đúng rất nhiều nhưng đưa ra kết quả là 0/40 thực sự hơi hụt hẫng, nhưng rất vui và học cũng hiệu quả" — 26/07/2026 · vn · `theory` · 4★ · Free
- "cần trả lời ở live nhanh / cute hơn / phần xem vide ở chỗ luyện nói cho chuẩn khi xem xong hoặc trong lúc xem xong 1 câu phải dừng lại để nói" — 10/05/2026 · vn · `home` · 3★ · Free
- "cái phần nói ấy mình có nói to mà hệ thống nghe cứ bảo không nghe được ạ, cần khắc phục phần đó" — 04/04/2026 · vn · `theory` · 4★ · Free
- "Tông giọng ở những đuôi câu hỏi đi xuống nên đôi khi không nhận ra được. Cần fix thêm ạ" — 24/09/2026 · vn · `listen_practice` · 3★ · Premium
- "cải thiện chức năng nghe của phần luyện nói nhé" — 17/07/2026 · vn · `theory` · 4★ · Free
- "I could not record my voice for speaking task" — 09/03/2026 · vn · `theory` · 3★ · Premium
- "phần học qua video luyện nói cần cải thiện hơn, phần viêtd vẫn còn hạn chế" — 07/05/2026 · kr · `arena` · 3★ · Premium
- "phát âm đúng mà s lỗi sai v" — 16/03/2026 · vn · `home` · 1★ · Free

### 3.16 Tự nhận xét năng lực / kết quả của bản thân — 23 feedback (0,7%)

*Phạm vi:* Không phải đánh giá app: "mình còn kém", "cần cố gắng", "chưa thuộc từ", điểm chưa như mong muốn (popup hiện sau khi làm bài).

- Phân bố rating: 1★ 21,7%, 2★ 17,4%, 3★ 21,7%, 4★ 8,7%, 5★ 30,4%; rating TB 3,09.
- Theo feature: `theory` 11, `exam` 6, `home` 4, `arena` 1, `prediction` 1.
- Premium: 7 (30,4%); Free: 16.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (6), Lỗi kỹ thuật & hiệu năng (2), Độ khó & mức độ phù hợp trình độ (2).

Trích dẫn tiêu biểu:

- "I still have a lot to learn buh it’s cool" — 22/08/2026 · ng · `exam` · 3★ · Free
- "cũng ổn đó chỉ là tôi hay quên từ vựng quá thôi ^^" — 21/08/2026 · kr · `theory` · 2★ · Premium
- "Mới tải thui nhưng ủng hộ nhaaa. Cố gắng tốt hơn nữa hen🏃" — 13/06/2026 · vn · `home` · 5★ · Free
- "I cant remember all of the vocabulariesT.T" — 02/08/2026 · vn · `theory` · 3★ · Free
- "tôi cảm thấy tôi chx thuộc 1 số từ vựng và khả năng viết của tôi còn khá yếu" — 24/01/2026 · vn · `theory` · 3★ · Free
- "Gỡ mục xoá tài khoản,và fix lỗi từ vựng chưa thuộc" — 03/05/2026 · kr · `home` · 2★ · Premium
- "đang học từ vựng chưa hiểu mấy" — 30/09/2026 · vn · `theory` · 1★ · Free
- "tôi còn phải học nhiều lắm mới thi được" — 05/03/2026 · vn · `exam` · 2★ · Free

## Phụ lục – Toàn bộ feedback text rating 1–2★ (324 / 477 dòng)

Rút gọn: bỏ 153 dòng ≤ 3 ký tự hoặc chỉ có số; mỗi nội dung cắt tối đa 160 ký tự; PII đã che; **không dịch** (xem bản dịch ở các trích dẫn mục 3). Sắp theo feature rồi ngày. Định dạng: `DD/MM/YYYY · country · rating · P(remium)/F(ree) · [mã chủ đề] · nội dung`.

Mã chủ đề: BUG = Lỗi kỹ thuật & hiệu năng, TK = Tài khoản, đăng nhập & kích hoạt gói, AU = Chất lượng audio & giọng đọc, NOI = Nhận diện phát âm, ghi âm & luyện nói, DA = Đáp án, chấm điểm & lời giải thích, DICH = Dịch thuật & ngôn ngữ hiển thị, KHO = Độ khó & mức độ phù hợp trình độ, ND = Số lượng, độ đa dạng & độ sát đề thật của nội dung, GIA = Giá, Premium & giới hạn bản miễn phí, QC = Quảng cáo, UX = UX/UI, hướng dẫn sử dụng & hiển thị thiết bị, MOI = Người mới bắt đầu – thiếu nền tảng, DX = Đề xuất tính năng / bổ sung, BT = Tự nhận xét năng lực / kết quả của bản thân, KHEN = Khen ngợi / đánh giá tích cực, ? = Không phân loại được.

**`home`** (146)

- 02/01/2026 · vn · 2★ · F · [QC] · quá nhiều quảng cáo
- 02/01/2026 · np · 1★ · F · [?] · huss
- 04/01/2026 · – · 1★ · F · [TK] · đăng nhập không được
- 04/01/2026 · – · 1★ · F · [KHEN] · áp rất hữu ích mọi người nhé
- 04/01/2026 · – · 1★ · F · [?] · k thể đki
- 07/01/2026 · vn · 1★ · F · [GIA] · mức độ miễn phí quá ít
- 07/01/2026 · vn · 1★ · F · [BUG] · không vào xem được
- 07/01/2026 · vn · 1★ · P · [?] · Không xem được ngữ pháp
- 08/01/2026 · kr · 1★ · P · [TK/GIA] · đóng tiền rồi nhưng chả thấy gì 🙂
- 08/01/2026 · uz · 2★ · F · [?] · Korea
- 08/01/2026 · – · 2★ · F · [KHEN] · good
- 10/01/2026 · vn · 1★ · P · [BUG/UX] · khó dùng hơn mình không vào xem và học ngữ pháp dc
- 10/01/2026 · jp · 1★ · P · [?] · 弹窗优惠信息不对
- 10/01/2026 · – · 1★ · F · [KHEN] · good
- 13/01/2026 · – · 1★ · F · [?] · sao vào phần ngữ pháp không được ạ
- 17/01/2026 · vn · 1★ · F · [GIA] · cho dùng thử 3 ngày mấy cái đóng phí đc ko?
- 18/01/2026 · – · 1★ · F · [?] · Hi i am susma.
- 27/01/2026 · kr · 1★ · F · [UX] · khó sử dụng
- 28/01/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 31/01/2026 · kr · 2★ · F · [?] · lười kệ mẹ t
- 01/02/2026 · kr · 1★ · P · [TK] · tôi đã mua gói học 6 tháng nhưng k thấy phản hồi để tôi có thể học
- 02/02/2026 · – · 1★ · F · [?] · Hello
- 02/02/2026 · vn · 2★ · F · [?] · k quen dùng
- 03/02/2026 · – · 1★ · F · [TK/GIA/DX] · tôi thanh toán gói premium nhưng chưa thấy mở khoá tính năng
- 05/02/2026 · mm · 2★ · F · [?] · မပြောတတ်ဘူး
- 06/02/2026 · ru · 1★ · F · [KHEN] · шикарное приложение!!
- 07/02/2026 · pk · 2★ · F · [GIA] · this is not free app
- 08/02/2026 · kr · 2★ · P · [?] · nghe phát âm và phát âm có vấn đề
- 11/02/2026 · – · 1★ · F · [MOI] · vừa mới hc k biết một chứ nào😭😔
- 13/02/2026 · ph · 1★ · F · [GIA] · TO PRICEY
- 14/02/2026 · – · 1★ · F · [BUG/TK] · 換手機後無法登入帳號
- 15/02/2026 · – · 1★ · F · [TK] · không thể đăng ký
- 17/02/2026 · – · 1★ · F · [?] · Elif
- 20/02/2026 · kr · 1★ · P · [?] · app lừa đảo
- 25/02/2026 · – · 1★ · F · [GIA] · ko có tiền nạp là không có bao nhiêu từ vững với ngữ pháp cả
- 01/03/2026 · kr · 1★ · F · [GIA] · ko cho học bắt đóng tiền
- 02/03/2026 · kr · 1★ · P · [GIA] · giá cao
- 05/03/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 05/03/2026 · th · 1★ · F · [?] · เปลี่ยนภาษา
- 07/03/2026 · – · 1★ · F · [KHEN] · tuyệt vời
- 10/03/2026 · – · 1★ · F · [KHEN] · 안녕하세요 좋은 아침
- 11/03/2026 · la · 1★ · F · [KHO] · อยากรู้ภาษาเกาหลีให้มาก
- 12/03/2026 · kr · 1★ · P · [?] · chán
- 14/03/2026 · – · 1★ · F · [GIA] · k hài lòng khi phải mua giá quá cao
- 15/03/2026 · kr · 2★ · P · [DX/KHEN] · cần làm cho thú vị bắt mắt hơn và thêm những tính năng khác hay chương trình học khác nữa thì tốt kiểu như thêm game để dễ ghi nhớ từ vựng
- 16/03/2026 · vn · 1★ · F · [DX] · ước có tính năng share khoá học
- 16/03/2026 · vn · 1★ · F · [BUG/NOI] · phát âm đúng mà s lỗi sai v
- 16/03/2026 · vn · 1★ · F · [KHEN] · rất ổn
- 17/03/2026 · tw · 1★ · F · [TK/KHEN] · 我訂閱一年的高級功能 因為我不小心登出帳號而不見了 請幫忙處理謝謝
- 19/03/2026 · kr · 1★ · F · [GIA] · trả phí
- 21/03/2026 · – · 1★ · F · [?] · dcbb
- 22/03/2026 · vn · 1★ · P · [NOI] · mic không ổn
- 24/03/2026 · mm · 2★ · F · [KHEN] · good
- 25/03/2026 · – · 1★ · F · [TK] · đăng nhập ko được
- 27/03/2026 · vn · 1★ · F · [GIA] · giá quá đắt để học sinh cấp 3 tiếp cận
- 27/03/2026 · – · 1★ · F · [?] · khoa một chút
- 30/03/2026 · vn · 1★ · F · [QC] · quảng cáo nhiều
- 02/04/2026 · – · 1★ · F · [?] · sorry for late
- 03/04/2026 · kr · 1★ · P · [?] · mdmdn
- 04/04/2026 · vn · 2★ · F · [GIA] · Có vẻ hơi giới hạn
- 05/04/2026 · vn · 2★ · F · [?] · không muốn mất tiên đâu T.T muón học bình thường.
- 06/04/2026 · – · 1★ · F · [?] · rat lam phi
- 07/04/2026 · kr · 1★ · F · [QC] · quảng cáo nhiều
- 08/04/2026 · vn · 1★ · F · [KHEN] · đỉnh tốt
- 09/04/2026 · vn · 1★ · F · [?] · k như trc
- 10/04/2026 · – · 1★ · F · [TK] · quét mã mãi kh dc
- 17/04/2026 · – · 1★ · F · [TK] · kh đăng ký dc
- 20/04/2026 · vn · 1★ · F · [QC] · nhiều quảng cáo
- 22/04/2026 · vn · 1★ · P · [BUG/UX] · sử dụng bằng iPad bị mất chữ
- 26/04/2026 · kr · 2★ · F · [?] · gfff
- 26/04/2026 · – · 1★ · F · [DICH] · çeviriyi yetersiz buldum
- 26/04/2026 · kr · 1★ · P · [BUG/GIA] · mua đề tốn tiền trong khi sắp thi thì không làm được =))))
- 27/04/2026 · np · 1★ · F · [?] · sita sharma
- 01/05/2026 · pk · 2★ · F · [?] · I'm new here !! rn I'm satisfied
- 03/05/2026 · – · 1★ · F · [?] · bình thường
- 03/05/2026 · kr · 2★ · P · [BUG/TK/BT] · Gỡ mục xoá tài khoản,và fix lỗi từ vựng chưa thuộc
- 05/05/2026 · vn · 2★ · F · [UX] · ko chỉ cách sứ dụng
- 11/05/2026 · vn · 2★ · F · [MOI] · từ vựng cơ bản
- 12/05/2026 · – · 2★ · F · [BUG] · การตอบสนองค่อนข้างช้า
- 13/05/2026 · – · 1★ · F · [?] · 影片根本沒辦法使用！！
- 13/05/2026 · – · 2★ · F · [?] · kh quan sát kĩ ddax vội đánh giá
- 13/05/2026 · mm · 2★ · F · [?] · အရမ်းစိတ်တိုင်းမကျဘူး။
- 21/05/2026 · – · 1★ · F · [?] · fydyhfyghjy
- 23/05/2026 · – · 2★ · F · [KHEN] · good
- 27/05/2026 · vn · 1★ · F · [MOI] · ko có mức độ sơ cấp
- 03/06/2026 · – · 1★ · F · [TK] · đăng nhập k dc
- 03/06/2026 · – · 1★ · F · [TK] · đăng nhập ko vô được
- 03/06/2026 · – · 1★ · F · [TK] · impossible de s inscrire :(
- 04/06/2026 · – · 1★ · F · [TK/GIA] · tôi đã thanh toán nhưng tài khoảng vẫn không được nâng cấp.
- 05/06/2026 · – · 1★ · F · [GIA/KHEN] · nếu miễn phí thì tốt
- 06/06/2026 · vn · 2★ · F · [KHEN] · rất tốt
- 10/06/2026 · tw · 1★ · F · [UX] · 介面很複雜
- 15/06/2026 · th · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 15/06/2026 · vn · 1★ · F · [QC] · quảng cáo quá nhìu
- 16/06/2026 · vn · 2★ · F · [MOI/DX] · chưa học nên chưa biết
- 16/06/2026 · tw · 2★ · P · [AU] · 聽力音頻一直沒修改好
- 17/06/2026 · – · 1★ · F · [?] · fhxhrxrhxthse5hr6j5eu44yr5u5u5rtru5du5udy4e5ur
- 17/06/2026 · vn · 1★ · F · [KHEN] · hay tốt
- 18/06/2026 · vn · 1★ · F · [KHEN] · rất oke
- 18/06/2026 · – · 1★ · F · [KHEN] · good
- 19/06/2026 · vn · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 19/06/2026 · kr · 1★ · F · [?] · ยังไม่เข้าใจ
- 24/06/2026 · id · 2★ · F · [QC] · i dont like the commercial part on it
- 24/06/2026 · – · 1★ · F · [KHEN] · good
- 24/06/2026 · – · 1★ · F · [KHEN] · rất tốt lun á
- 30/06/2026 · vn · 1★ · F · [?] · ko hiểu
- 30/06/2026 · – · 1★ · F · [?] · vivoTest
- 02/07/2026 · vn · 1★ · F · [MOI] · mình mới chỉ biết bảng chữa cái thui
- 04/07/2026 · kr · 1★ · F · [KHEN] · bagus
- 06/07/2026 · kr · 1★ · F · [QC] · quảng cáo quá nhiều
- 06/07/2026 · – · 1★ · F · [?] · nothing
- 12/07/2026 · – · 2★ · F · [QC] · 広告多い
- 15/07/2026 · – · 1★ · F · [KHEN] · toi rat Hai long ve trang nay
- 20/07/2026 · – · 2★ · F · [MOI] · phải học mấy cái từ cơ bản rồi mới học nhiều từ
- 21/07/2026 · vn · 1★ · F · [?] · không xịn
- 26/07/2026 · – · 1★ · F · [UX] · the reminders are so harsh and rude some times . it’s really unpleasant / / it once called the user “lazy”
- 26/07/2026 · vn · 1★ · F · [?] · tôi chưa hiểu lắm
- 26/07/2026 · id · 1★ · F · [KHO/GIA] · app bangsat apa apa harus bayar belum aja dicoba bikin susah masyarakat miskin seeprti saya
- 28/07/2026 · – · 2★ · F · [UX] · ko bt học từ đâu
- 28/07/2026 · vn · 2★ · P · [ND] · ko có phần đọc
- 28/07/2026 · vn · 1★ · F · [QC] · quảng cáo
- 28/07/2026 · – · 1★ · F · [MOI] · nothing just started
- 30/07/2026 · kr · 1★ · P · [BUG] · lỗi rất nhiều
- 30/07/2026 · – · 1★ · F · [?] · ko bt
- 31/07/2026 · vn · 1★ · F · [MOI] · mới học
- 02/08/2026 · tw · 1★ · F · [MOI] · 還沒開始我隨意留
- 02/08/2026 · th · 1★ · F · [?] · ยังไม่เคยชินกับแบบ
- 04/08/2026 · kr · 1★ · P · [?] · Mất nhiều tài liệu
- 05/08/2026 · – · 2★ · F · [BUG] · không ấn kiểm tra từ vựng được
- 08/08/2026 · tw · 1★ · F · [TK/GIA/QC] · 買了會員還是有廣告啊，爛死了
- 11/08/2026 · kr · 1★ · P · [KHEN] · rất hài lòng
- 11/08/2026 · – · 2★ · F · [KHEN] · nice
- 14/08/2026 · tw · 1★ · P · [BUG/GIA] · 常常做到一個段落就出現反灰畫面 都已經付錢買一年了
- 16/08/2026 · vn · 1★ · F · [KHO/DX] · cấp độ topik 1 nên cho thử full.
- 26/08/2026 · – · 2★ · F · [?] · grammar and vocabulary
- 27/08/2026 · jp · 1★ · P · [BUG/UX] · 反応がおそい。入力方法がわからないときがある。ボタンの位置が離れすぎ
- 27/08/2026 · – · 2★ · F · [DX] · tôi thấy vẫn chưa rõ ràng về quá trình học lắm, tôi mong app sẽ cho rõ lộ trình học cho mỗi người hơn
- 27/08/2026 · vn · 1★ · F · [KHO/MOI/DX/KHEN] · ứng dụng siêu tốt ,học dễ tiếp thu thêm từ vựng mới ,dễ học
- 27/08/2026 · vn · 2★ · F · [?] · phiền
- 28/08/2026 · in · 2★ · F · [GIA] · too expensive for some people
- 22/09/2026 · vn · 1★ · F · [GIA] · premium đầu buồi lắm tiền đéo fdaau mua
- 26/09/2026 · tw · 1★ · P · [BUG/UX] · 不太直覺，要找一下，有介面常常掛掉沒反應
- 27/09/2026 · vn · 2★ · P · [?] · hỏi AI migi từ đêm mà đến sáng cũng vừa hỏi mà không trả lời
- 04/10/2026 · au · 1★ · P · [DICH] · 中文翻譯不好，而且有時會出現越南文
- 04/10/2026 · – · 1★ · F · [KHEN] · good
- 06/10/2026 · vn · 1★ · F · [GIA] · need free

**`theory`** (100)

- 05/01/2026 · vn · 1★ · F · [KHEN] · tuyệt lắm
- 07/01/2026 · kr · 1★ · F · [KHEN] · Rất tốt nhưng cần trải nghiệm thêm
- 12/01/2026 · kr · 1★ · P · [DA] · làm xong sai không có đáp án
- 12/01/2026 · us · 1★ · F · [DA/DX/KHEN] · I don’t like that it shakes when the answer is right. I also think that it should speak the right answer even if you get it wrong so you can hear the right one.…
- 18/01/2026 · jp · 2★ · P · [DICH] · 中文翻译错误
- 18/01/2026 · vn · 2★ · P · [DX] · cần thêm ví dụ
- 18/01/2026 · kr · 2★ · F · [?] · dc ạ
- 20/01/2026 · vn · 2★ · P · [?] · đọc đúng hết mà khi đánh giá điểm là 0/30
- 21/01/2026 · vn · 1★ · F · [BT] · tôi cần cố gắng hơn
- 21/01/2026 · vn · 2★ · F · [NOI] · micro cua minh van su dung duoc nhung trang hoc khong nhan duoc du lieu
- 25/01/2026 · kr · 1★ · F · [GIA] · nhiều mục bị khóa
- 26/01/2026 · th · 1★ · P · [?] · [nội dung là tên người – đã ẩn]
- 26/01/2026 · de · 2★ · P · [MOI] · Hangeul fehlt zum Einstieg
- 27/01/2026 · id · 2★ · P · [GIA] · too many premium features.
- 28/01/2026 · vn · 1★ · F · [MOI] · ko có dành cho người mới bắt đầu, kh có lộ trình ko có giới thiệu bảng chữ cái
- 28/01/2026 · vn · 1★ · P · [?] · hơi thấp
- 28/01/2026 · kr · 2★ · P · [BUG] · phần phát âm bị lỗi rất nhiều đọc một đằng thu lại một nẻo
- 30/01/2026 · vn · 1★ · F · [?] · khoing có danh gia gì
- 11/02/2026 · vn · 1★ · F · [NOI] · Bạn không cho tôi luyện nói
- 11/02/2026 · vn · 1★ · F · [?] · s nói k dc
- 11/02/2026 · vn · 1★ · F · [?] · không
- 24/02/2026 · kr · 2★ · P · [KHEN] · nice
- 02/03/2026 · vn · 1★ · F · [KHEN] · rất tốt ạ
- 04/03/2026 · vn · 2★ · F · [NOI] · phát âm không nhận
- 13/03/2026 · vn · 1★ · F · [?] · rất là nhiệt tình luôn shop
- 15/03/2026 · vn · 1★ · F · [?] · cute
- 05/04/2026 · kr · 2★ · F · [QC] · . Quảng cáo quá nhiều, gián đoạn học tập
- 14/04/2026 · kr · 1★ · F · [KHO] · dễ vãi khó hơn đi
- 20/04/2026 · kr · 1★ · P · [UX] · chữ khó đọc
- 20/04/2026 · vn · 1★ · F · [KHEN] · học okii dễ hiểu
- 21/04/2026 · vn · 1★ · F · [?] · gkhiuuh
- 27/04/2026 · vn · 1★ · F · [?] · k bt h hết
- 27/04/2026 · in · 1★ · F · [MOI/DX] · Need from basics ( Alphabets)
- 28/04/2026 · vn · 1★ · F · [?] · tôi. hứa hc
- 01/05/2026 · ph · 1★ · F · [KHEN] · l think that so good apps
- 05/05/2026 · kr · 1★ · P · [?] · THIEU TAI LIEU QUA NHIEU KHONG DUOC NHU APP TREN DIEN THOAI
- 10/05/2026 · vn · 1★ · F · [GIA] · ko cần premium vẫn học dc
- 22/05/2026 · kr · 1★ · F · [?] · bthg
- 23/05/2026 · kr · 2★ · P · [?] · color too similar for selections
- 23/05/2026 · id · 1★ · F · [KHEN] · Good
- 23/05/2026 · vn · 1★ · F · [MOI] · chưa học được chữ cái nữa mà để v s biet đường mà lm
- 24/05/2026 · us · 1★ · F · [?] · the animation when you tap a word is too long and miss leading in the match game
- 30/05/2026 · vn · 1★ · F · [MOI] · mình chưa biết gì cả đưa toàn mấy từ này mình không hiểu ạ
- 07/06/2026 · vn · 1★ · F · [?] · đã học gì đâu chời
- 07/06/2026 · vn · 1★ · F · [?] · à thật ra thì tôi k bt j thì lm j bt nghĩa
- 09/06/2026 · vn · 1★ · F · [TK/KHEN] · Tại sao tôi đã kiểm tra bài nhiêu lần mà vẫn ko đăng mập mới vậy rốt cuộc nó chỉ cho học ổn bài thôi à
- 09/06/2026 · vn · 1★ · P · [BUG] · app chậm, nhiều bug
- 10/06/2026 · vn · 1★ · F · [?] · ko hiểu
- 11/06/2026 · tw · 1★ · F · [BUG] · 宕宕的、卡卡的
- 12/06/2026 · tw · 1★ · F · [DA/DICH] · 單字解釋錯誤，一天翻譯是어떻게?
- 14/06/2026 · kr · 1★ · P · [?] · KHOONG THU AM DC
- 15/06/2026 · tw · 2★ · P · [AU] · 聽力常常念出不是句子裡的發音，或是漏字
- 16/06/2026 · vn · 2★ · F · [?] · unujuj
- 17/06/2026 · vn · 1★ · F · [BUG/UX] · Phát âm hoài mà vẫn lỗi ko nghe thấy nói gì, sử dụng máy tính và tai nghe, cũng đã tháo tai nghe để nói trực tiếp cùng máy nhưng vẫn ko được.
- 18/06/2026 · vn · 1★ · F · [KHO] · khó quá tôi chưa được học
- 23/06/2026 · tw · 1★ · F · [?] · 學習漢語
- 24/06/2026 · vn · 1★ · F · [?] · tui chưa bt 1 từ nào
- 25/06/2026 · tj · 2★ · F · [KHEN] · самая лучшая предложения.
- 26/06/2026 · id · 1★ · P · [?] · nothing
- 01/07/2026 · bd · 1★ · F · [?] · I am so excited
- 14/07/2026 · vn · 1★ · F · [?] · bshshxh
- 22/07/2026 · vn · 2★ · F · [KHO] · hơi khó:)
- 25/07/2026 · th · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 26/07/2026 · la · 1★ · F · [?] · ข้อมูลไม่เพียงพอ
- 29/07/2026 · vn · 1★ · P · [KHO] · không phù hợp trình độ của topi
- 29/07/2026 · vn · 1★ · F · [?] · mình chưa biết
- 02/08/2026 · vn · 1★ · F · [?] · cũng dc
- 02/08/2026 · th · 2★ · P · [?] · คำศัพหาย
- 05/08/2026 · vn · 1★ · F · [?] · cần nghe phát âm mỗi tiếng hàn
- 06/08/2026 · th · 2★ · F · [DICH] · แปลไม่ถูกต้อง
- 11/08/2026 · kr · 1★ · P · [KHEN] · hai long
- 12/08/2026 · vn · 1★ · F · [?] · cũng đc
- 12/08/2026 · vn · 1★ · F · [?] · ko hay
- 15/08/2026 · vn · 1★ · F · [MOI] · tôi ko biết j cả
- 18/08/2026 · vn · 1★ · F · [?] · ko có
- 21/08/2026 · kr · 2★ · P · [BT/KHEN] · cũng ổn đó chỉ là tôi hay quên từ vựng quá thôi ^^
- 24/08/2026 · kr · 2★ · P · [?] · Không cũng học th làm bài ể có được vì không có sự mưu mẹo của đề
- 30/08/2026 · vn · 1★ · F · [?] · lộ trình rõ ràng
- 30/08/2026 · vn · 1★ · F · [?] · k co j
- 31/08/2026 · my · 1★ · P · [DA] · The question have problem that ask “family” and the answer is 가족 Ｉ choose it but the system say I wrong and the answer is 가구？？
- 31/08/2026 · kr · 2★ · F · [?] · tôi muốn ôn luyện để thi topik 2
- 04/09/2026 · vn · 2★ · F · [GIA/UX] · tui vẫn chưa biết cách sử dụng app ạ😭. >10 bài từ vựng mà mình chỉ được học 1 bài thui ạ, mấy bài kia phải nâng lên prenium cơ😭
- 09/09/2026 · id · 1★ · F · [KHEN] · baik
- 11/09/2026 · vn · 2★ · F · [?] · bình thường
- 12/09/2026 · in · 1★ · F · [KHEN] · nice
- 12/09/2026 · kr · 1★ · F · [?] · thú vị
- 13/09/2026 · kr · 2★ · F · [?] · hơi it
- 15/09/2026 · vn · 2★ · F · [KHO] · quá dễ với [tên]
- 16/09/2026 · vn · 1★ · F · [MOI] · mới hc sơ cấp 1 bài 3
- 16/09/2026 · kr · 2★ · P · [?] · include more
- 19/09/2026 · vn · 1★ · F · [?] · tháng sau thi
- 21/09/2026 · vn · 1★ · F · [KHEN] · cx ok
- 27/09/2026 · vn · 1★ · F · [BT] · chưa thuộc
- 27/09/2026 · vn · 1★ · F · [MOI] · Tui còn chưa biết bảng chữ cái
- 29/09/2026 · kr · 2★ · P · [KHEN] · good
- 29/09/2026 · vn · 1★ · F · [?] · k cho coi
- 30/09/2026 · vn · 1★ · F · [BT] · đang học từ vựng chưa hiểu mấy
- 01/10/2026 · vn · 1★ · F · [?] · 5 sao
- 01/10/2026 · pk · 1★ · F · [?] · all writing in korean
- 04/10/2026 · vn · 1★ · F · [MOI] · Mới học đc có 5 ngày

**`exam`** (28)

- 17/01/2026 · de · 1★ · F · [?] · я специально делаю извините
- 11/02/2026 · id · 1★ · F · [KHO] · terlalu susah
- 05/03/2026 · vn · 2★ · F · [BT] · tôi còn phải học nhiều lắm mới thi được
- 27/03/2026 · vn · 1★ · F · [?] · đề thi vớ vẩn
- 29/03/2026 · vn · 1★ · F · [GIA] · giá quá cao
- 01/04/2026 · np · 1★ · F · [KHEN] · nots good
- 03/04/2026 · uz · 2★ · F · [?] · erreew
- 05/04/2026 · vn · 1★ · P · [AU/DA/GIA] · đáp án khác file nghe khác bank tiền lại đây
- 18/04/2026 · kr · 1★ · P · [UX] · mình chưa tìm ra cách dùng hợp lý
- 23/04/2026 · uz · 1★ · F · [?] · l lake
- 08/05/2026 · mm · 1★ · F · [?] · စုစုပေါင်းအမှတ်ကဘယ်လောက်လဲ။ပြီးတော့7/29ဆိုတာကဘာလဲ။ကျွန်တော်သေသေချာချာမသိဘူး။အောင်မှတ်က80ဆိုရင်ကျွန်တော့်အမှတ်ကရော70လား။ဖြေပေးပါ။
- 11/05/2026 · kr · 1★ · P · [?] · phần viết khó hiểu
- 12/05/2026 · kr · 1★ · P · [DA/KHO/KHEN] · giải thích không phù hợp với đáp án nếu có tiếp thu thực sự hãy để đánh giá
- 04/06/2026 · kr · 1★ · F · [KHEN] · thank you
- 08/06/2026 · vn · 1★ · P · [?] · phần nghe các câu bấm k nghe được
- 10/06/2026 · kr · 2★ · F · [AU] · phần nghe giọng đọc chưa ok , và có 1 câu k bị k có trong bfi thi
- 15/06/2026 · vn · 2★ · P · [BUG/DX/KHEN] · phần hình ảnh hay bị lag, không hiện hình thì sao mà làm được??? kết nối mạng đảm bảo 100% ổn nên chắc chắn là do lỗi của app
- 19/06/2026 · – · 1★ · F · [?] · 실제 한국어 발음을 Gen AI한테 읽혀서라도 수정하십쇼... 현지에서 이렇게 말하면 한세월 걸립니다
- 27/06/2026 · kr · 2★ · F · [?] · huhu
- 08/07/2026 · vn · 1★ · P · [DA/KHEN] · Nhiều câu ngữ pháp chưa có giải thích
- 12/07/2026 · se · 1★ · F · [?] · abduljawadsadiq
- 26/07/2026 · th · 1★ · F · [KHEN] · ดีมากค่ะ
- 19/08/2026 · jp · 2★ · P · [BUG/MOI] · when the test is nearly done, it reloads suddenly and I have to do it ince again from the beginning
- 25/08/2026 · kr · 2★ · F · [GIA] · มีเรียกค่าไช้จ่าย
- 03/09/2026 · kr · 1★ · P · [BT] · tôi học quá kém
- 09/09/2026 · ng · 1★ · F · [BT] · am very poor in Korean
- 22/09/2026 · ng · 1★ · F · [KHEN] · I love the teaching experience
- 23/09/2026 · vn · 2★ · F · [?] · phải cho mục tiêu rõ ràng chứ ôn mấy từ mà thi thì có từ mới là sao ko hiểu luôn á??????:((((

**`pdf`** (13)

- 07/01/2026 · vn · 1★ · P · [?] · không xem được ngữ pháp
- 18/02/2026 · kr · 1★ · F · [KHEN] · bagus dan bermanfaat
- 25/02/2026 · id · 1★ · F · [?] · makan
- 12/03/2026 · vn · 1★ · F · [KHEN] · Rất tốt cực luôn nè💫
- 12/03/2026 · vn · 1★ · F · [?] · mik ko ngại đâu ạ
- 18/03/2026 · mm · 2★ · F · [?] · ျကာင်းသည်
- 26/03/2026 · np · 2★ · F · [BUG] · rmro lagyoo
- 14/04/2026 · np · 1★ · F · [?] · topik
- 24/04/2026 · vn · 1★ · F · [?] · ko đúng yêu cầu
- 22/05/2026 · np · 1★ · F · [?] · xfggvjifffdghkobo hjbv
- 27/06/2026 · kr · 1★ · F · [KHEN] · love it
- 20/08/2026 · vn · 1★ · P · [ND] · ít đề quá
- 12/09/2026 · ph · 1★ · F · [BUG] · file cannot open my device

**`arena`** (10)

- 19/03/2026 · kr · 1★ · P · [BUG] · lỗi server 2 lần rồi, lần nữa thì dẹp luôn nhe sốp
- 22/03/2026 · vn · 2★ · P · [?] · Mình mong đấu trường topik sẽ fix lại chỗ này: Khi làm người thi cũng có thể hoàn thành xong trước đó để qua phần khác chứ làm xong phần này mà chờ rất lâu và t…
- 22/03/2026 · kr · 1★ · P · [?] · tott
- 08/04/2026 · kr · 2★ · P · [BUG/DA] · lag chấm điểm ko được
- 08/04/2026 · vn · 1★ · F · [?] · chưa kịp thi đã kết thúc
- 09/04/2026 · vn · 1★ · F · [?] · tôi chưa thi nm đã báo là thi rồi
- 09/04/2026 · vn · 2★ · F · [?] · như lồn
- 09/04/2026 · kr · 1★ · F · [?] · không chỉ ra sai và đúng
- 09/04/2026 · kr · 1★ · P · [QC] · quảng cáo khó chịu
- 11/04/2026 · kr · 1★ · P · [?] · 제 대답 기럭이 없어쓰니까 0 을 바닸어요.😒

**`roadmap`** (8)

- 11/01/2026 · kr · 1★ · P · [?] · quan cao nhieu
- 10/04/2026 · hk · 1★ · P · [?] · cffg
- 12/04/2026 · vn · 2★ · P · [BUG/TK/UX] · Tài khoản của mình dùng trên 2 thiết bị laptop và điện thoại nhưng mình thực hành và làm bài trên laptop lại không được cập nhật lên điện thoại
- 23/04/2026 · vn · 2★ · P · [?] · chưa giỏi
- 28/04/2026 · kr · 1★ · F · [KHO/DX] · lộ trình topik2 thì nên cho những bài khó hơn để ôn dễ như này bao giờ mới giỏi
- 16/07/2026 · vn · 1★ · P · [?] · lang quá
- 22/08/2026 · vn · 1★ · P · [BUG/UX] · Ko làm đc trên app phải vô web làm
- 05/09/2026 · kr · 1★ · P · [DA] · lúc làm đề thì bài khác mà lúc chấm điểm lại bài khác. App bị sao vậy ạ

**`listen_practice`** (7)

- 03/01/2026 · ao · 2★ · F · [KHEN] · super bomm
- 30/03/2026 · kr · 2★ · P · [AU/DX] · Please invest in a better AI reading voice. And I wish the instructions were written above each question like how it appears on the TOPIK exam
- 17/04/2026 · us · 1★ · F · [?] · It was kind of boring
- 06/06/2026 · kr · 1★ · P · [AU] · âm thanh của các đoạn nghe không đồng đều. Lúc nhanh lúc chậm, lúc bị rè, lúc giọng đọc không rõ
- 16/07/2026 · vn · 1★ · F · [?] · kém QUÁ
- 29/09/2026 · vn · 1★ · F · [?] · ko hài lòng
- 30/09/2026 · vn · 2★ · P · [AU] · rè quá, tiếng còn nghe ai quá đi à

**`document`** (7)

- 23/02/2026 · kr · 1★ · P · [UX] · không full màn hình
- 04/03/2026 · vn · 2★ · P · [?] · up date chậm
- 21/03/2026 · kr · 1★ · F · [BUG] · kh hiện lên?
- 20/05/2026 · vn · 2★ · F · [KHEN] · rất tốt và phù hợp
- 30/05/2026 · vn · 1★ · P · [UX] · không có màu rất khó nhìn
- 09/06/2026 · vn · 1★ · F · [BUG] · bị lỗi
- 10/06/2026 · vn · 1★ · P · [BUG] · em k tải file về máy đc, nó hiện xảy ra lỗi

**`takenote`** (2)

- 18/03/2026 · kr · 1★ · F · [?] · 한국어를 도 열심히 공부하고싶습니다
- 29/04/2026 · kr · 2★ · P · [UX] · Cải thiện hơn vì sd apple pen ko dc

**`dictionary`** (1)

- 19/03/2026 · it · 2★ · F · [BUG] · il test si è bloccato e non ho potuto continuare

**`pronunciation`** (1)

- 26/08/2026 · br · 1★ · P · [BUG/NOI] · Muitos bugs, mesmo falando certo não entende

**`prediction`** (1)

- 02/10/2026 · kr · 2★ · F · [BT/KHEN] · я собой недовольна . проложение хорошее


---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-tong-quan-converted.md]] — CSAT tổng quan theo sản phẩm
- [[reports/yearly/2026-product-csat-vs-store-review-migii-jlpt-topik-hsk.md]] — So sánh CSAT in-app và review store 2026
- [[Data_review_2026/01-Product/2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh.md]] — Chỉ số tính năng TOPIK T1–T9/2026
- [[data/05-customer-feedback.md]] — Phản hồi khách hàng
