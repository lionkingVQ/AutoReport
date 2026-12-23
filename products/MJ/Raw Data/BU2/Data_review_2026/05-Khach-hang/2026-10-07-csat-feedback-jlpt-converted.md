# CSAT Migii JLPT (tiếng Nhật) – Feedback text theo chủ đề (T1–T10/2026)

- **File gốc**: `Data_review_2026/05-Khach-hang/CSAT.xlsx` – sheet `JLPT`
- **Ngày convert**: 07/10/2026
- **Phạm vi**: feedback có `content` không trống, **loại trừ** `survey_after_purchase`; thời gian 01/01/2026 → 06/10/2026 (T10/2026 dở dang).
- **Số dòng sheet JLPT**: 43.495; dòng CSAT tính năng: 43.495; dòng có feedback text: **5.825** (13,4%).
- **Tổng hợp bằng script** `scripts/data_review_2026_csat_to_md.py`: mọi số đếm/tỷ lệ do script tính. Tỷ lệ % ghi 1 chữ số thập phân (script làm tròn), rating TB 2 chữ số. Định dạng số VN (nghìn '.', thập phân ',').
- **Bảo mật**: không có email trong file. Trong trích dẫn, email / số điện thoại / tên người đã được che (`[email đã ẩn]`, `[SĐT đã ẩn]`, `[tên]`). Số feedback bị che PII: 103.
- Số liệu CSAT tổng hợp (rating, theo tháng/feature/gói): xem [[2026-10-07-csat-tong-quan-converted]].

## Phương pháp & độ tin cậy

- **Phân loại chủ đề do AI xây dựng – có thể sai lệch.** Quy trình: (1) AI (Claude) đọc toàn bộ feedback rating 1–2 và mẫu lớn feedback rating 3–5 (ưu tiên câu ≥ 20 ký tự) của cả 3 sản phẩm để xác định bộ chủ đề; (2) chuyển thành bộ luật keyword/regex đa ngôn ngữ (vi, en, id, zh, ja, ko, th, ru, my, es, fr, de, pt) trong script; (3) script gắn nhãn tự động cho từng feedback; (4) AI đọc lại mẫu từng chủ đề và nhóm "Không phân loại được" để chỉnh luật.
- **Multi-label**: 1 feedback có thể thuộc nhiều chủ đề (vd "app tốt nhưng quảng cáo nhiều" = Khen ngợi + Quảng cáo) → **tổng % các chủ đề > 100%**. % chủ đề = số feedback mang nhãn / tổng feedback text của sản phẩm.
- **Hạn chế đã biết**: keyword không hiểu ngữ cảnh (phủ định, mỉa mai), ngôn ngữ ít mẫu (Myanmar, Thái, Nepali, Khmer) bắt kém hơn; từ đa nghĩa ("khó", "lỗi", "giọng") có thể gắn nhầm. Câu khen ngắn bị phủ định ("không tốt", "chưa hài lòng") đã được loại khỏi nhãn Khen ngợi. Một phần feedback mâu thuẫn với rating (vd 1★ nhưng ghi "rất hài lòng") — giữ nguyên, không chỉnh.
- **Trích dẫn**: nguyên văn (chỉ thay xuống dòng bằng " / ", cắt bớt nếu > 300 ký tự), do script chọn theo tiêu chí đa dạng feature, ưu tiên câu tiếng Việt/Anh (feedback ngôn ngữ khác như Indonesia, Trung, Nhật vẫn được tính đủ trong mọi bảng số và có trong phụ lục nguyên văn, nhưng ít xuất hiện ở trích dẫn vì chưa có bản dịch). Metadata: ngày · country · feature · rating · Premium/Free.

## 1. Tổng quan feedback text

| Rating | Lượt ĐG | Có text | % lượt có text | % trong tổng text |
| --- | ---: | ---: | ---: | ---: |
| 1★ | 1.985 | 320 | 16,1% | 5,5% |
| 2★ | 988 | 201 | 20,3% | 3,5% |
| 3★ | 3.057 | 426 | 13,9% | 7,3% |
| 4★ | 17.880 | 2.354 | 13,2% | 40,4% |
| 5★ | 19.585 | 2.524 | 12,9% | 43,3% |
| **Tổng** | 43.495 | 5.825 | 13,4% | 100,0% |

- User unique gửi text: 4.655 (có email); feedback không có email: 988.
- Nội dung khác nhau (không phân biệt hoa thường): 3.679 / 5.825.
- Độ dài: < 10 ký tự 47,1%; 10–29 ký tự 29,3%; ≥ 30 ký tự 23,7% (1.378 feedback). Feedback chỉ là số: 69.
- Rating TB của feedback có text: 4,13 (so với toàn bộ: 4,20).

15 nội dung lặp nhiều nhất (đa số là câu ngắn tích cực):

"good" (407), "ok" (174), "bagus" (131), "[nội dung là tên người – đã ẩn]" (98), "tốt" (85), "nice" (81), "mantap" (68), "sangat membantu" (68), "very good" (47), "keren" (41), "yes" (37), "rất tốt" (31), "hay" (31), "sangat bagus" (28), "oke" (25)

Theo feature:

| Feature | Feedback text | % tổng text | % lượt ĐG của feature có text | Rating TB | %1★ | %2★ | %3★ | %4★ | %5★ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `practice_word_grammar_read` | 3.645 | 62,6% | 13,0% | 4,23 | 3,5% | 2,4% | 5,3% | 45,3% | 43,5% |
| `exam` | 1.214 | 20,8% | 12,9% | 3,96 | 11,3% | 4,4% | 8,7% | 28,0% | 47,6% |
| `listen_practice` | 294 | 5,0% | 18,4% | 3,70 | 4,4% | 11,2% | 20,1% | 38,8% | 25,5% |
| `theory` | 290 | 5,0% | 19,3% | 4,18 | 5,2% | 2,8% | 8,3% | 36,6% | 47,2% |
| `roadmap` | 200 | 3,4% | 11,7% | 3,85 | 6,5% | 6,5% | 18,0% | 34,0% | 35,0% |
| `takenote` | 118 | 2,0% | 16,1% | 4,00 | 6,8% | 5,1% | 5,9% | 45,8% | 36,4% |
| `pdf` | 61 | 1,0% | 13,1% | 4,30 | 6,6% | 1,6% | 3,3% | 32,8% | 55,7% |
| `document` | 3 | 0,1% | 23,1% | 3,67 | 33,3% | 0,0% | 0,0% | 0,0% | 66,7% |

Theo tháng:

| Tháng | Feedback text | % lượt ĐG có text | Rating TB | % text 1–2★ | % text có ≥1 chủ đề phàn nàn* |
| --- | ---: | ---: | ---: | ---: | ---: |
| T1/2026 | 488 | 14,9% | 4,08 | 8,8% | 15,8% |
| T2/2026 | 585 | 15,3% | 4,14 | 7,5% | 13,0% |
| T3/2026 | 576 | 12,5% | 4,17 | 7,3% | 10,9% |
| T4/2026 | 591 | 13,2% | 4,20 | 7,3% | 15,1% |
| T5/2026 | 557 | 12,5% | 4,03 | 11,3% | 18,0% |
| T6/2026 | 1.027 | 13,1% | 4,00 | 12,0% | 16,8% |
| T7/2026 | 633 | 12,4% | 4,16 | 9,0% | 16,6% |
| T8/2026 | 481 | 11,3% | 4,30 | 5,4% | 13,5% |
| T9/2026 | 750 | 15,4% | 4,16 | 9,3% | 15,2% |
| T10/2026 | 137 | 17,5% | 4,12 | 7,3% | 16,1% |

*Chủ đề phàn nàn = Lỗi kỹ thuật & hiệu năng, Tài khoản, đăng nhập & kích hoạt gói, Chất lượng audio & giọng đọc, Nhận diện phát âm, ghi âm & luyện nói, Đáp án, chấm điểm & lời giải thích, Dịch thuật & ngôn ngữ hiển thị, Độ khó & mức độ phù hợp trình độ, Số lượng, độ đa dạng & độ sát đề thật của nội dung, Giá, Premium & giới hạn bản miễn phí, Quảng cáo, UX/UI, hướng dẫn sử dụng & hiển thị thiết bị.

Theo language giao diện (top 8): en – Tiếng Anh: 1.754 (30,1%); id – Indonesia: 1.417 (24,3%); vi – Tiếng Việt: 935 (16,1%); my – Myanmar (Burmese): 574 (9,9%); in – Indonesia (mã cũ 'in'): 506 (8,7%); zh-Hant – Trung phồn thể: 145 (2,5%); th – Thái: 94 (1,6%); zh-TW – Trung phồn thể (TW): 82 (1,4%)

## 2. Bảng tổng hợp chủ đề

| Chủ đề (AI phân loại) | Số feedback | % tổng text | Rating TB | % 1–2★ | % 4–5★ | Top feature |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 3.140 | 53,9% | 4,42 | 3,3% | 93,8% | practice_word_grammar_read (2.129), exam (579), theory (166) |
| Không phân loại được | 1.848 | 31,7% | 4,01 | 10,4% | 81,4% | practice_word_grammar_read (1.152), exam (401), listen_practice (81) |
| Đáp án, chấm điểm & lời giải thích | 222 | 3,8% | 3,69 | 16,7% | 61,7% | practice_word_grammar_read (113), exam (48), roadmap (25) |
| Chất lượng audio & giọng đọc | 176 | 3,0% | 3,20 | 26,7% | 41,5% | listen_practice (80), exam (65), practice_word_grammar_read (18) |
| Đề xuất tính năng / bổ sung | 170 | 2,9% | 3,86 | 11,8% | 70,0% | practice_word_grammar_read (95), exam (34), roadmap (19) |
| Giá, Premium & giới hạn bản miễn phí | 139 | 2,4% | 4,06 | 11,5% | 78,4% | practice_word_grammar_read (95), exam (21), theory (11) |
| Người mới bắt đầu – thiếu nền tảng | 123 | 2,1% | 3,56 | 18,7% | 65,0% | practice_word_grammar_read (68), exam (33), roadmap (6) |
| Độ khó & mức độ phù hợp trình độ | 119 | 2,0% | 3,54 | 24,4% | 63,9% | practice_word_grammar_read (53), exam (38), takenote (7) |
| Lỗi kỹ thuật & hiệu năng | 116 | 2,0% | 3,35 | 26,7% | 50,9% | practice_word_grammar_read (61), exam (26), roadmap (12) |
| Tự nhận xét năng lực / kết quả của bản thân | 93 | 1,6% | 2,88 | 43,0% | 45,2% | exam (53), practice_word_grammar_read (32), theory (5) |
| Dịch thuật & ngôn ngữ hiển thị | 90 | 1,5% | 3,46 | 16,7% | 54,4% | practice_word_grammar_read (46), exam (15), roadmap (11) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 85 | 1,5% | 3,32 | 29,4% | 51,8% | practice_word_grammar_read (43), exam (17), roadmap (12) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 58 | 1,0% | 3,38 | 31,0% | 50,0% | exam (19), practice_word_grammar_read (16), listen_practice (8) |
| Quảng cáo | 54 | 0,9% | 3,30 | 29,6% | 53,7% | practice_word_grammar_read (44), exam (3), roadmap (3) |
| Tài khoản, đăng nhập & kích hoạt gói | 14 | 0,2% | 3,43 | 28,6% | 57,1% | practice_word_grammar_read (8), theory (3), exam (3) |
| Nhận diện phát âm, ghi âm & luyện nói | 14 | 0,2% | 3,36 | 21,4% | 42,9% | exam (7), listen_practice (4), practice_word_grammar_read (2) |

- Feedback có ≥ 1 chủ đề phàn nàn/góp ý sản phẩm: **884 (15,2%)**.
- Trong 521 feedback 1–2★: 34,7% có chủ đề phàn nàn; 9,0% chỉ là tự nhận xét bản thân/người mới; 16,9% chỉ có nội dung khen (rating mâu thuẫn text, có thể bấm nhầm sao); 36,9% không phân loại được.

### 2.1 Chủ đề × feature (số feedback)

| Chủ đề | `practice_word_grammar_read` | `exam` | `listen_practice` | `theory` | `roadmap` | `takenote` | `pdf` | `document` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 2.129 | 579 | 105 | 166 | 81 | 47 | 31 | 2 |
| Không phân loại được | 1.152 | 401 | 81 | 80 | 60 | 49 | 24 | 1 |
| Đáp án, chấm điểm & lời giải thích | 113 | 48 | 20 | 11 | 25 | 5 | · | · |
| Chất lượng audio & giọng đọc | 18 | 65 | 80 | 4 | 9 | · | · | · |
| Đề xuất tính năng / bổ sung | 95 | 34 | 9 | 9 | 19 | 3 | 1 | · |
| Giá, Premium & giới hạn bản miễn phí | 95 | 21 | 6 | 11 | 1 | 1 | 4 | · |
| Người mới bắt đầu – thiếu nền tảng | 68 | 33 | 5 | 5 | 6 | 5 | 1 | · |
| Độ khó & mức độ phù hợp trình độ | 53 | 38 | 6 | 7 | 4 | 7 | 4 | · |
| Lỗi kỹ thuật & hiệu năng | 61 | 26 | 10 | 4 | 12 | 1 | 2 | · |
| Tự nhận xét năng lực / kết quả của bản thân | 32 | 53 | · | 5 | 2 | 1 | · | · |
| Dịch thuật & ngôn ngữ hiển thị | 46 | 15 | 9 | 7 | 11 | 2 | · | · |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 43 | 17 | 2 | 6 | 12 | 3 | 2 | · |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 16 | 19 | 8 | 7 | 6 | 1 | 1 | · |
| Quảng cáo | 44 | 3 | 1 | 2 | 3 | 1 | · | · |
| Tài khoản, đăng nhập & kích hoạt gói | 8 | 3 | · | 3 | · | · | · | · |
| Nhận diện phát âm, ghi âm & luyện nói | 2 | 7 | 4 | · | 1 | · | · | · |

### 2.2 Chủ đề × quý (% feedback text trong quý mang nhãn chủ đề)

| Chủ đề | Q1/2026 (n=1.649) | Q2/2026 (n=2.175) | Q3/2026 (n=1.864) | Q4/2026 (n=137) |
| --- | ---: | ---: | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 54,6% (900) | 53,1% (1.154) | 54,1% (1.008) | 56,9% (78) |
| Không phân loại được | 32,4% (534) | 31,7% (689) | 31,5% (587) | 27,7% (38) |
| Đáp án, chấm điểm & lời giải thích | 3,1% (51) | 4,1% (90) | 4,0% (74) | 5,1% (7) |
| Chất lượng audio & giọng đọc | 2,4% (40) | 3,4% (73) | 3,3% (62) | 0,7% (1) |
| Đề xuất tính năng / bổ sung | 3,2% (52) | 2,7% (58) | 3,0% (55) | 3,6% (5) |
| Giá, Premium & giới hạn bản miễn phí | 1,9% (32) | 2,4% (52) | 2,8% (52) | 2,2% (3) |
| Người mới bắt đầu – thiếu nền tảng | 2,4% (39) | 1,9% (42) | 2,0% (38) | 2,9% (4) |
| Độ khó & mức độ phù hợp trình độ | 1,9% (32) | 2,3% (51) | 1,7% (32) | 2,9% (4) |
| Lỗi kỹ thuật & hiệu năng | 1,7% (28) | 2,5% (55) | 1,7% (31) | 1,5% (2) |
| Tự nhận xét năng lực / kết quả của bản thân | 1,8% (30) | 1,6% (34) | 1,5% (28) | 0,7% (1) |
| Dịch thuật & ngôn ngữ hiển thị | 1,5% (25) | 1,5% (32) | 1,6% (30) | 2,2% (3) |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 1,5% (25) | 1,4% (30) | 1,4% (27) | 2,2% (3) |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,9% (15) | 1,3% (28) | 0,7% (13) | 1,5% (2) |
| Quảng cáo | 0,9% (15) | 1,0% (22) | 0,9% (17) | 0,0% (0) |
| Tài khoản, đăng nhập & kích hoạt gói | 0,2% (3) | 0,4% (8) | 0,2% (3) | 0,0% (0) |
| Nhận diện phát âm, ghi âm & luyện nói | 0,4% (6) | 0,1% (3) | 0,3% (5) | 0,0% (0) |

Q4/2026 chỉ gồm 01–06/10/2026 → mẫu nhỏ.

### 2.3 Chủ đề × Premium/Free (% feedback text của nhóm)

| Chủ đề | Free (n=4.830) | Premium (n=995) |
| --- | ---: | ---: |
| Khen ngợi / đánh giá tích cực | 56,7% | 40,2% |
| Không phân loại được | 32,4% | 28,4% |
| Đáp án, chấm điểm & lời giải thích | 2,5% | 10,4% |
| Chất lượng audio & giọng đọc | 1,2% | 11,8% |
| Đề xuất tính năng / bổ sung | 2,2% | 6,6% |
| Giá, Premium & giới hạn bản miễn phí | 2,5% | 1,8% |
| Người mới bắt đầu – thiếu nền tảng | 2,0% | 2,7% |
| Độ khó & mức độ phù hợp trình độ | 1,9% | 2,7% |
| Lỗi kỹ thuật & hiệu năng | 1,2% | 5,6% |
| Tự nhận xét năng lực / kết quả của bản thân | 1,9% | 0,3% |
| Dịch thuật & ngôn ngữ hiển thị | 0,9% | 4,7% |
| UX/UI, hướng dẫn sử dụng & hiển thị thiết bị | 0,8% | 4,6% |
| Số lượng, độ đa dạng & độ sát đề thật của nội dung | 0,6% | 3,0% |
| Quảng cáo | 1,0% | 0,5% |
| Tài khoản, đăng nhập & kích hoạt gói | 0,2% | 0,6% |
| Nhận diện phát âm, ghi âm & luyện nói | 0,1% | 0,8% |

## 3. Chi tiết từng chủ đề + trích dẫn tiêu biểu

### 3.1 Khen ngợi / đánh giá tích cực — 3.140 feedback (53,9%)

*Phạm vi:* Khen chung (tốt, hay, hữu ích, dễ hiểu, giúp ôn thi), kể cả câu ngắn kiểu "ok", "good", "bagus", "很好".

- Phân bố rating: 1★ 2,3%, 2★ 1,0%, 3★ 3,0%, 4★ 40,4%, 5★ 53,4%; rating TB 4,42.
- Theo feature: `practice_word_grammar_read` 2.129, `exam` 579, `theory` 166, `listen_practice` 105, `roadmap` 81, `takenote` 47, `pdf` 31, `document` 2.
- Premium: 400 (12,7%); Free: 2.740.
- Hay đi kèm chủ đề: Đáp án, chấm điểm & lời giải thích (71), Đề xuất tính năng / bổ sung (51), Giá, Premium & giới hạn bản miễn phí (44).

Trích dẫn tiêu biểu:

- "It’s a good app for studying japanese language. Very entertaining and you’re really going to be motivated to study. Thank you to this app😊" — 27/09/2026 · ph · `practice_word_grammar_read` · 5★ · Free
- "I think this application really good to practice my japanesse languange. so, my japanaese languange can increase day by day🤍" — 08/04/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "I improved now my learning language skills because of yours(MIGII). I would like to say you about I love this application. I will keep trying my best. Help me more, to achieve for my JLPT & NAT test." — 15/09/2026 · mm · `practice_word_grammar_read` · 5★ · Free
- "I keep saying I want to study japanese but I always ended up off sleeping right after work now just practice and I love it" — 04/01/2026 · jp · `practice_word_grammar_read` · 5★ · Free
- "houve uma melhoria super significativa para falantes de português, primeiro dia do meu retorno ao App e estou muito satisfeito" — 30/07/2026 · jp · `roadmap` · 5★ · Premium
- "I like the review section after finishing the test. I know where I got it wrong, the reason, and the correction. It is good for improvement." — 05/08/2026 · id · `exam` · 5★ · Free
- "Thank you for making this app. It helps me a lot for my JLPT test.I like the detailed explanation on each question and answer." — 28/06/2026 · jp · `exam` · 5★ · Free
- "it is good overall and i can know where i went wrong afterword's. it also pushes me to think and helps solidify new information." — 13/06/2026 · ug · `exam` · 5★ · Free
- "rất tốt rất mượt mà, làm ng dùng dễ suy sụp vì học hoài vẫn có từ không biết trong đề của Migii. Được cái nếu làm đúng nhiều thì sẽ rất vui vì cảm giác mình có thể đậu đc JLPT r kaka" — 05/04/2026 · jp · `practice_word_grammar_read` · 5★ · Premium
- "i love it. i just need time to understand. / / It is better than todai regarding for JLPT focused related. but Todaii still used for Articles and studies." — 09/09/2026 · my · `practice_word_grammar_read` · 5★ · Premium
- "Amazing app - helped me pass my N3; would be even greater if there was a grammar section in ‘theory’ just like that is for kanji" — 02/10/2026 · gb · `theory` · 4★ · Premium
- "I feel that is good. I rather to have a more transparent and systematic way to review things, using spaced repetition as a base." — 21/02/2026 · br · `roadmap` · 4★ · Premium

### 3.2 Không phân loại được — 1.848 feedback (31,7%)

*Phạm vi:* Ký tự ngẫu nhiên, chỉ có số (vd điểm mục tiêu "200"), chào hỏi, câu không liên quan, hoặc ngôn ngữ/cách diễn đạt mà bộ luật không bắt được.

- Phân bố rating: 1★ 7,2%, 2★ 3,2%, 3★ 8,2%, 4★ 44,0%, 5★ 37,4%; rating TB 4,01.
- Theo feature: `practice_word_grammar_read` 1.152, `exam` 401, `listen_practice` 81, `theory` 80, `roadmap` 60, `takenote` 49, `pdf` 24, `document` 1.
- Premium: 283 (15,3%); Free: 1.565.
- Trong đó: chỉ là số 69; ≤ 2 ký tự 198.

Trích dẫn tiêu biểu:

- "if possible, can you put the percetage of most likely that each question appeared on each test. Like this question appeared twice already on previous exam etc. includingthe year etc" — 12/04/2026 · jp · `listen_practice` · 4★ · Premium
- "It's smooth, quick and well done. I just wish there is an automatic reading function for whole sentence not bits and parts" — 28/01/2026 · tr · `practice_word_grammar_read` · 5★ · Premium
- "more effective than Duolingo. Duolingo keeps you engaged but doesn't help much with really learning. / there some major improvements needed to be more effective." — 06/01/2026 · ca · `roadmap` · 4★ · Premium
- "1 câu luyện tập lại có khá nhiều từ mới cùng lúc làm khó tập trung nhớ từ vựng cần học." — 18/02/2026 · jp · `practice_word_grammar_read` · 2★ · Premium
- "Merci beaucoup ça m’a beaucoup aidé et ça m’a donné encore envie de faire de mon mieux" — 01/10/2026 · jp · `exam` · 5★ · Free
- "i really feel like i took an original jlpt exam even though i didn't experience it yet. it was fun though" — 17/01/2026 · ph · `exam` · 5★ · Free

### 3.3 Đáp án, chấm điểm & lời giải thích — 222 feedback (3,8%)

*Phạm vi:* Đáp án sai/không khớp, chọn đúng mà báo sai, chấm điểm (viết/nói) khó hiểu, thiếu hoặc giải thích chưa rõ, AI giải thích lan man.

- Phân bố rating: 1★ 9,0%, 2★ 7,7%, 3★ 21,6%, 4★ 28,4%, 5★ 33,3%; rating TB 3,69.
- Theo feature: `practice_word_grammar_read` 113, `exam` 48, `roadmap` 25, `listen_practice` 20, `theory` 11, `takenote` 5.
- Premium: 103 (46,4%); Free: 119.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (71), Đề xuất tính năng / bổ sung (31), Dịch thuật & ngôn ngữ hiển thị (26).

Trích dẫn tiêu biểu:

- "the explanation at times not correct and too brief to be understood in comparison to chatgpt. Correctness and Comprehensionable explanation needs some work in my humble opinion." — 16/05/2026 · ca · `practice_word_grammar_read` · 2★ · Premium
- "Migii JLPT is very useful. Using iPad, it needs to be very careful not to touch the screen accidentally before choosing the answer. Reminder myself. Thanks" — 04/05/2026 · jp · `exam` · 4★ · Free
- "The listening tests do not seem accurate, and are difficult to hear. The speakers don’t speak clear.y, and have poor sound quality. Plus, there are unusual pauses between answer choices." — 25/03/2026 · jp · `exam` · 4★ · Premium
- "Some of them don’t have actual translations and explanations, just a vocal list so it’s hard to compare and work out why you got it wrong" — 20/09/2026 · au · `listen_practice` · 3★ · Premium
- "khá là bất tiện để biết được âm hán việt của từ kanji đó, và phần giải thích chưa chi tiết lắm( ví dụ như từ mà em sai thì ko biết âm on và âm kun nó là gì)" — 05/06/2026 · vn · `practice_word_grammar_read` · 4★ · Free
- "With listening,some tasks didn’t give time for reading the answers like the actual JLPT exam does and also AI voice sometimes was bad at expressing emotions needed for understanding the context" — 27/06/2026 · kz · `exam` · 4★ · Free
- "I wish there was extra practice on what I got wrong it would especially help to have audio recordings on how things were pronounced" — 14/03/2026 · us · `roadmap` · 4★ · Free
- "If it’s your first time taking the practice test it would be helpful to explain the sections in English at least one time ." — 04/03/2026 · us · `exam` · 3★ · Premium
- "it's just a details, but it's in english, it would be easier for me if explaination was in french. But, it's an occasion to improuve my english. Thanks for this website ! It helps a lot I think." — 26/06/2026 · fr · `practice_word_grammar_read` · 4★ · Premium
- "it will be better if I could confirm my answer instead of just click it, because sometimes I miss click and got wrong answer" — 26/01/2026 · mx · `practice_word_grammar_read` · 4★ · Free
- "So many bug. The road map page reset my entire forth day progress, skiping to day 8-12. I just did like 70%ish and when I come back, it resets. The answer text did not match the option." — 29/05/2026 · id · `practice_word_grammar_read` · 1★ · Premium
- "Word explanation window during excercise too little. Japanese writing barely visible from under english text (english text covers the japanese text)" — 21/08/2026 · – · `practice_word_grammar_read` · 3★ · Premium

### 3.4 Chất lượng audio & giọng đọc — 176 feedback (3,0%)

*Phạm vi:* Audio rè/nhỏ/to nhỏ thất thường, giọng AI/robot, tốc độ đọc, audio không phát, audio không khớp script/đáp án.

- Phân bố rating: 1★ 5,7%, 2★ 21,0%, 3★ 31,8%, 4★ 30,7%, 5★ 10,8%; rating TB 3,20.
- Theo feature: `listen_practice` 80, `exam` 65, `practice_word_grammar_read` 18, `roadmap` 9, `theory` 4.
- Premium: 117 (66,5%); Free: 59.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (22), Đề xuất tính năng / bổ sung (15), Đáp án, chấm điểm & lời giải thích (14).

Trích dẫn tiêu biểu:

- "some still have typo and the translation not accurate, please check it manually rather than throw it to robot translation, also hiragana and kanji choosing inconsistancy make it confusing sometimes" — 24/04/2026 · id · `practice_word_grammar_read` · 3★ · Premium
- "Nice exam but I'm pretty sure that some of the questions in the listening section (only a few) are voiced by AI? I'm not sure. Please look into this." — 30/06/2026 · fr · `exam` · 3★ · Premium
- "There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either 2x speed or normal speed. / AI voices are just ridiculous" — 20/06/2026 · pt · `exam` · 2★ · Premium
- "The listening tests do not seem accurate, and are difficult to hear. The speakers don’t speak clear.y, and have poor sound quality. Plus, there are unusual pauses between answer choices." — 25/03/2026 · jp · `exam` · 4★ · Premium
- "với số tiền bỏ ra để mua bản quyền mà được ít đề quá / (hơi thất vọng) / mong được thêm full đề thi các năm (để không thấy phí với số tiền bỏ ra ạ)" — 17/05/2026 · jp · `exam` · 3★ · Premium
- "I wish there was extra practice on what I got wrong it would especially help to have audio recordings on how things were pronounced" — 14/03/2026 · us · `roadmap` · 4★ · Free
- "voice recordings vary too much in quality. reading on the phone registers an accidental answer too often when I scroll, denying me access to the question. Would like to be able to confirm submission" — 31/07/2026 · il · `practice_word_grammar_read` · 3★ · Premium
- "With listening,some tasks didn’t give time for reading the answers like the actual JLPT exam does and also AI voice sometimes was bad at expressing emotions needed for understanding the context" — 27/06/2026 · kz · `exam` · 4★ · Free
- "Reused questions. Sometimes N3 level for N4 test. Recordings have long dead air sometimes. Recordings missing chime sometimes" — 29/09/2026 · us · `exam` · 2★ · Premium
- "I'm surprised at the speed of the listening exercises. It feels more like N4 or N3. I'm fine with it since I've lived in Japan for a very long time but I wonder how beginners can manage.." — 23/04/2026 · jp · `listen_practice` · 4★ · Premium
- "The official ones have bad audio quality. / The ones you provide are N2-level at best, not N1." — 21/01/2026 · jp · `listen_practice` · 2★ · Premium
- "Some of the recordings are a little bit quiet or lower quality and it's hard to hear clearly." — 20/04/2026 · bg · `listen_practice` · 4★ · Premium

### 3.5 Đề xuất tính năng / bổ sung — 170 feedback (2,9%)

*Phạm vi:* Mong muốn cụ thể: flashcard, gõ/viết tay, bút cảm ứng, video chữa đề, đọc tự động, lưu từ, xem lại bài, chia section, offline...

- Phân bố rating: 1★ 4,1%, 2★ 7,6%, 3★ 18,2%, 4★ 37,6%, 5★ 32,4%; rating TB 3,86.
- Theo feature: `practice_word_grammar_read` 95, `exam` 34, `roadmap` 19, `listen_practice` 9, `theory` 9, `takenote` 3, `pdf` 1.
- Premium: 66 (38,8%); Free: 104.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (51), Đáp án, chấm điểm & lời giải thích (31), Giá, Premium & giới hạn bản miễn phí (24).

Trích dẫn tiêu biểu:

- "If it’s your first time taking the practice test it would be helpful to explain the sections in English at least one time ." — 04/03/2026 · us · `exam` · 3★ · Premium
- "it's just a details, but it's in english, it would be easier for me if explaination was in french. But, it's an occasion to improuve my english. Thanks for this website ! It helps a lot I think." — 26/06/2026 · fr · `practice_word_grammar_read` · 4★ · Premium
- "voice recordings vary too much in quality. reading on the phone registers an accidental answer too often when I scroll, denying me access to the question. Would like to be able to confirm submission" — 31/07/2026 · il · `practice_word_grammar_read` · 3★ · Premium
- "It would like to be able to copy practice text so I can translate faster while I study it. Without that I have to OCR that with ChatGPT and it's just extra step." — 06/05/2026 · pl · `practice_word_grammar_read` · 4★ · Free
- "Using AI to read scripts is a good way to make a lot of content, but sometimes it misreads them completely, so more quality control would be good." — 07/09/2026 · jp · `listen_practice` · 3★ · Premium
- "I wish there was extra practice on what I got wrong it would especially help to have audio recordings on how things were pronounced" — 14/03/2026 · us · `roadmap` · 4★ · Free
- "Amazing app - helped me pass my N3; would be even greater if there was a grammar section in ‘theory’ just like that is for kanji" — 02/10/2026 · gb · `theory` · 4★ · Premium
- "Mình ngỡ trắc nghiệm sẽ kiểm tra nghĩa, cách đọc âm on âm kun. Nhưng hóa ra nó chỉ kiểm tra y hệt lý thuyết đã học, nên mình chưa được ôn luyện hoàn toàn kanji trong câu thực tế" — 26/09/2026 · jp · `theory` · 3★ · Premium
- "với số tiền bỏ ra để mua bản quyền mà được ít đề quá / (hơi thất vọng) / mong được thêm full đề thi các năm (để không thấy phí với số tiền bỏ ra ạ)" — 17/05/2026 · jp · `exam` · 3★ · Premium
- "some still have typo and the translation not accurate, please check it manually rather than throw it to robot translation, also hiragana and kanji choosing inconsistancy make it confusing sometimes" — 24/04/2026 · id · `practice_word_grammar_read` · 3★ · Premium
- "I wish I had access to more resources but overall it's really good and replicates the actual JLPT exam well so thank you for that" — 01/07/2026 · id · `practice_word_grammar_read` · 4★ · Free
- "It'd be nice if I could adjust the size of the UI so that everything fits on the screen and I don't have to scroll. Zooming out or adjusting font only adjusts text, not UI elements. (On Web Browser)" — 09/01/2026 · jp · `practice_word_grammar_read` · 3★ · Premium

### 3.6 Giá, Premium & giới hạn bản miễn phí — 139 feedback (2,4%)

*Phạm vi:* Phải trả phí/nhiều nội dung bị khóa, bản free quá ít, giá cao (đặc biệt với học sinh), muốn miễn phí/xem quảng cáo để mở.

- Phân bố rating: 1★ 10,1%, 2★ 1,4%, 3★ 10,1%, 4★ 28,8%, 5★ 49,6%; rating TB 4,06.
- Theo feature: `practice_word_grammar_read` 95, `exam` 21, `theory` 11, `listen_practice` 6, `pdf` 4, `takenote` 1, `roadmap` 1.
- Premium: 18 (12,9%); Free: 121.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (44), Đề xuất tính năng / bổ sung (24), Quảng cáo (8).

Trích dẫn tiêu biểu:

- "too much glitch, making me hesitate to buy the premium version. / / (eg, translation error, translation not available, romaji not displayed)" — 14/03/2026 · jp · `practice_word_grammar_read` · 3★ · Premium
- "This app is very useful for all the students who want to learn the Japanese language. If there are more exam options that are free then it will be very beneficial for Japanese learners students." — 09/06/2026 · bd · `pdf` · 4★ · Free
- "abit confused to navigate the interface. unknow Premium n pro difference. the ads too long, time wasted or have to reset everything and unable to really see my test results." — 11/01/2026 · jp · `exam` · 4★ · Free
- "Stop flooding my screen with ads. It makes your app very confusing to use and makes me want to uninstall rather than pay for premium features." — 19/07/2026 · jp · `practice_word_grammar_read` · 1★ · Free
- "với số tiền bỏ ra để mua bản quyền mà được ít đề quá / (hơi thất vọng) / mong được thêm full đề thi các năm (để không thấy phí với số tiền bỏ ra ạ)" — 17/05/2026 · jp · `exam` · 3★ · Premium
- "there are no grammar lessons, which is the most important aspect. pre subscription it claimed to provide grammar lesson but after subscribing for months, grammar lessons arent there." — 05/05/2026 · in · `theory` · 1★ · Premium
- "I can open only one for every skill but the next lessons can be opened by paid only.Its so unfair cuz some users who can’t afford money also use this app and it can be strong support for this app ." — 08/06/2026 · mm · `theory` · 3★ · Free
- "no reviews wrong answer, at least review 10 wrong answers max for free before charging" — 15/09/2026 · vn · `practice_word_grammar_read` · 3★ · Free
- "very good app is this you also can download this app in free .wow it's also lot of fun I like this app better than all" — 28/03/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "Pls process my account , i updated to 1 year premium" — 14/06/2026 · jp · `practice_word_grammar_read` · 4★ · Premium
- "terlalu pelit, terlalu ngangdalin premium app" — 07/08/2026 · id · `practice_word_grammar_read` · 4★ · Free
- "maile listening nai sunna payenw kasari sunne" — 06/07/2026 · np · `exam` · 4★ · Free

### 3.7 Người mới bắt đầu – thiếu nền tảng — 123 feedback (2,1%)

*Phạm vi:* User mới học, chưa biết chữ (bảng chữ cái, hiragana/kanji, pinyin), muốn học từ cơ bản/có phiên âm trước khi làm đề.

- Phân bố rating: 1★ 15,4%, 2★ 3,3%, 3★ 16,3%, 4★ 39,8%, 5★ 25,2%; rating TB 3,56.
- Theo feature: `practice_word_grammar_read` 68, `exam` 33, `roadmap` 6, `theory` 5, `takenote` 5, `listen_practice` 5, `pdf` 1.
- Premium: 27 (22,0%); Free: 96.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (34), Độ khó & mức độ phù hợp trình độ (14), Đề xuất tính năng / bổ sung (14).

Trích dẫn tiêu biểu:

- "too much glitch, making me hesitate to buy the premium version. / / (eg, translation error, translation not available, romaji not displayed)" — 14/03/2026 · jp · `practice_word_grammar_read` · 3★ · Premium
- "i like that u can click on the kanji to read it, only that the advertisement kn the bottom hides the furigana, which is pretty bothersome" — 29/08/2026 · de · `practice_word_grammar_read` · 5★ · Free
- "hello migii i'm the beginner to study Japanese so i only memories hiragana not kanji so could u help me to enhance that thing,cause i only stuck with hiragana" — 09/06/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either 2x speed or normal speed. / AI voices are just ridiculous" — 20/06/2026 · pt · `exam` · 2★ · Premium
- "tôi mới học 1 ngày nên chưa biết hết tính năng, Nhưng nếu được sau mỗi bài , những phần chưa làm đúng có thể tổng hợp thành flat cad thì tuyệt" — 23/02/2026 · jp · `practice_word_grammar_read` · 4★ · Premium
- "some still have typo and the translation not accurate, please check it manually rather than throw it to robot translation, also hiragana and kanji choosing inconsistancy make it confusing sometimes" — 24/04/2026 · id · `practice_word_grammar_read` · 3★ · Premium
- "I'm surprised at the speed of the listening exercises. It feels more like N4 or N3. I'm fine with it since I've lived in Japan for a very long time but I wonder how beginners can manage.." — 23/04/2026 · jp · `listen_practice` · 4★ · Premium
- "If it’s your first time taking the practice test it would be helpful to explain the sections in English at least one time ." — 04/03/2026 · us · `exam` · 3★ · Premium
- "It’s my first time trying the exam. I get some sense of how the exam would look like and how much I should improve myself for the real exam." — 29/07/2026 · jp · `exam` · 5★ · Free
- "một số từ các bạn đánh máy sai, ví dụ bài chọn campus: midori ga ooi các bạn viết là engaoii (nhầm từ en: duyên), rồi sanzannohi 1 ngày tồi tệ thì chữ hi (ngày) viết là me (mắt), sai cả kanji phiên âm" — 16/03/2026 · vn · `practice_word_grammar_read` · 4★ · Premium
- "It was my first time, so I don’t have much of an opinion about it. I’ll let you know after a few more." — 22/03/2026 · jp · `exam` · 3★ · Premium
- "Englistvexplaination is a bit off, full sentence in hiragana would help like in the begining level" — 13/09/2026 · ca · `roadmap` · 3★ · Premium

### 3.8 Độ khó & mức độ phù hợp trình độ — 119 feedback (2,0%)

*Phạm vi:* Đề quá khó/quá dễ, không đúng level (vd kanji vượt N5/N4), độ khó không đồng đều.

- Phân bố rating: 1★ 12,6%, 2★ 11,8%, 3★ 11,8%, 4★ 37,0%, 5★ 26,9%; rating TB 3,54.
- Theo feature: `practice_word_grammar_read` 53, `exam` 38, `takenote` 7, `theory` 7, `listen_practice` 6, `pdf` 4, `roadmap` 4.
- Premium: 27 (22,7%); Free: 92.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (32), Người mới bắt đầu – thiếu nền tảng (14), Chất lượng audio & giọng đọc (9).

Trích dẫn tiêu biểu:

- "A little glitchy at times, makes it difficult to use. But the information is good. The Japanese font is difficult to read sometimes." — 06/06/2026 · gb · `roadmap` · 3★ · Premium
- "there are questions that's written in Hiragana only; it's unreadable. Make the kanjis that's not on the same level to be written in furigana." — 20/03/2026 · eg · `practice_word_grammar_read` · 3★ · Premium
- "The listening tests do not seem accurate, and are difficult to hear. The speakers don’t speak clear.y, and have poor sound quality. Plus, there are unusual pauses between answer choices." — 25/03/2026 · jp · `exam` · 4★ · Premium
- "Reused questions. Sometimes N3 level for N4 test. Recordings have long dead air sometimes. Recordings missing chime sometimes" — 29/09/2026 · us · `exam` · 2★ · Premium
- "Would it be possible to add the difficulty level next to the question so that it's easy to comprehend the level of each of the questions." — 22/02/2026 · in · `theory` · 4★ · Free
- "There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either 2x speed or normal speed. / AI voices are just ridiculous" — 20/06/2026 · pt · `exam` · 2★ · Premium
- "ACCORDING TO ME LISTENING SECTION WAS QUITE FASTER AND DIFFICULT THAN Q5 LEVEL(SOME QUETIONS)" — 25/09/2026 · in · `exam` · 4★ · Free
- "add appropriate level kanjis in questions/ answers bc lengthy hiragana is hard to read" — 03/09/2026 · ro · `exam` · 4★ · Premium
- "rất tốt , nên cải tiến thêm phần học từ vựng theo cấp độ , n5 , n4 .. chia theo chủ đề , có ôn tập và kiểm tra ," — 16/01/2026 · vn · `practice_word_grammar_read` · 4★ · Free
- "this so hard language so please all the Japanese language learners be working hard .." — 20/02/2026 · np · `theory` · 4★ · Free
- "Rất tuyệt vời cho việc tự bản thân luyện tập và cải thiện trình độ tiếng Nhật mỗi ngày!" — 19/05/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "Englistvexplaination is a bit off, full sentence in hiragana would help like in the begining level" — 13/09/2026 · ca · `roadmap` · 3★ · Premium

### 3.9 Lỗi kỹ thuật & hiệu năng — 116 feedback (2,0%)

*Phạm vi:* Bug, lag, crash, đơ, không tải/không hiển thị câu hỏi–hình–audio, mất/không lưu tiến độ, lỗi trên web/PC.

- Phân bố rating: 1★ 10,3%, 2★ 16,4%, 3★ 22,4%, 4★ 29,3%, 5★ 21,6%; rating TB 3,35.
- Theo feature: `practice_word_grammar_read` 61, `exam` 26, `roadmap` 12, `listen_practice` 10, `theory` 4, `pdf` 2, `takenote` 1.
- Premium: 56 (48,3%); Free: 60.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (27), Đáp án, chấm điểm & lời giải thích (20), Chất lượng audio & giọng đọc (12).

Trích dẫn tiêu biểu:

- "So many bug. The road map page reset my entire forth day progress, skiping to day 8-12. I just did like 70%ish and when I come back, it resets. The answer text did not match the option." — 29/05/2026 · id · `practice_word_grammar_read` · 1★ · Premium
- "abit confused to navigate the interface. unknow Premium n pro difference. the ads too long, time wasted or have to reset everything and unable to really see my test results." — 11/01/2026 · jp · `exam` · 4★ · Free
- "too much glitch, making me hesitate to buy the premium version. / / (eg, translation error, translation not available, romaji not displayed)" — 14/03/2026 · jp · `practice_word_grammar_read` · 3★ · Premium
- "hello migii i'm the beginner to study Japanese so i only memories hiragana not kanji so could u help me to enhance that thing,cause i only stuck with hiragana" — 09/06/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "Có 1 số từ bấm vào ko hiện ra từ gốc! Ví dụ như 1 số động từ chia thể rồi mình không biết là từ gì muốn bấm vào để học từ dạng từ điển của từ đó nhưng ko thể xem được" — 13/05/2026 · jp · `practice_word_grammar_read` · 4★ · Premium
- "1. phần tra từ vựng còn gặp khá nhiều lỗi: / VD: lúc trước tra từ A, sau đó tra từ B thì vẫn hiện kết quả từ A. / 2. Không tra được từ vựng với cụm câu / 3. Nếu có AI đi kèm trong app thì tiện hơn ạ" — 30/05/2026 · vn · `roadmap` · 3★ · Premium
- "The loading times are terrible. I can't even practise. Questions sometimes just doesn't load. Finishing a section won't complete because it loads forever." — 07/06/2026 · nl · `practice_word_grammar_read` · 1★ · Premium
- "Some of the vocabulary has blank explanations or errors in them. Some answer explanations don't work." — 26/06/2026 · us · `practice_word_grammar_read` · 3★ · Premium
- "The roadmap is not working. Plus my two devices did not match up on the roadmap before it started the error message" — 08/03/2026 · us · `theory` · 4★ · Premium
- "I'm unclear how to easily review questions I got wrong. / / There are grammatical errors in the english explanations" — 12/02/2026 · us · `roadmap` · 3★ · Premium
- "đề thi bị gặp lỗi phần đọc hiểu, đáp án thì bị nhảy loạn dẫn đến kết quả không đúng, mong admin sửa lỗi." — 16/06/2026 · jp · `exam` · 1★ · Premium
- "I am satisfied with learning from migii but there are a lot of errors when taking a placement test." — 28/04/2026 · jp · `listen_practice` · 4★ · Premium

### 3.10 Tự nhận xét năng lực / kết quả của bản thân — 93 feedback (1,6%)

*Phạm vi:* Không phải đánh giá app: "mình còn kém", "cần cố gắng", "chưa thuộc từ", điểm chưa như mong muốn (popup hiện sau khi làm bài).

- Phân bố rating: 1★ 31,2%, 2★ 11,8%, 3★ 11,8%, 4★ 28,0%, 5★ 17,2%; rating TB 2,88.
- Theo feature: `exam` 53, `practice_word_grammar_read` 32, `theory` 5, `roadmap` 2, `takenote` 1.
- Premium: 3 (3,2%); Free: 90.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (16), Người mới bắt đầu – thiếu nền tảng (7), Lỗi kỹ thuật & hiệu năng (4).

Trích dẫn tiêu biểu:

- "I'm beginner learners so / I'm not talent in Japanese language i will my best for the next exam thank you" — 06/02/2026 · np · `exam` · 1★ · Free
- "Nice site it can help me to review again the kanji and anything that i need to learn" — 30/08/2026 · jp · `practice_word_grammar_read` · 5★ · Free
- "very helpful! i love this app im using ot for my level test review" — 06/04/2026 · – · `practice_word_grammar_read` · 5★ · Free
- "nice, but i need to learn more about kanji's" — 11/01/2026 · id · `exam` · 4★ · Free
- "the test was so good but my level is not still satisfiying" — 13/09/2026 · jp · `exam` · 2★ · Free
- "just a little bit confuse..but I will keep studying..." — 12/02/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "even though i trying my level best score is not increasing" — 18/09/2026 · in · `exam` · 1★ · Free
- "I need to learn some vocabulary" — 26/09/2026 · – · `practice_word_grammar_read` · 3★ · Free
- "i would study more and more" — 19/01/2026 · – · `practice_word_grammar_read` · 4★ · Free
- "I forgot to do the listening" — 14/04/2026 · – · `exam` · 2★ · Free
- "tôi cần bài học từ vựng miễn phí" — 06/03/2026 · jp · `theory` · 5★ · Free
- "I feel I need to practice more" — 24/06/2026 · jp · `practice_word_grammar_read` · 5★ · Free

### 3.11 Dịch thuật & ngôn ngữ hiển thị — 90 feedback (1,5%)

*Phạm vi:* Bản dịch sai/thiếu (Thái, Indonesia, Trung, Nga, Anh...), app hiện sai ngôn ngữ đã chọn, muốn có giải thích bằng tiếng mẹ đẻ.

- Phân bố rating: 1★ 7,8%, 2★ 8,9%, 3★ 28,9%, 4★ 38,9%, 5★ 15,6%; rating TB 3,46.
- Theo feature: `practice_word_grammar_read` 46, `exam` 15, `roadmap` 11, `listen_practice` 9, `theory` 7, `takenote` 2.
- Premium: 47 (52,2%); Free: 43.
- Hay đi kèm chủ đề: Đáp án, chấm điểm & lời giải thích (26), Khen ngợi / đánh giá tích cực (20), Đề xuất tính năng / bổ sung (16).

Trích dẫn tiêu biểu:

- "some still have typo and the translation not accurate, please check it manually rather than throw it to robot translation, also hiragana and kanji choosing inconsistancy make it confusing sometimes" — 24/04/2026 · id · `practice_word_grammar_read` · 3★ · Premium
- "If it’s your first time taking the practice test it would be helpful to explain the sections in English at least one time ." — 04/03/2026 · us · `exam` · 3★ · Premium
- "it's just a details, but it's in english, it would be easier for me if explaination was in french. But, it's an occasion to improuve my english. Thanks for this website ! It helps a lot I think." — 26/06/2026 · fr · `practice_word_grammar_read` · 4★ · Premium
- "Some of them don’t have actual translations and explanations, just a vocal list so it’s hard to compare and work out why you got it wrong" — 20/09/2026 · au · `listen_practice` · 3★ · Premium
- "It would like to be able to copy practice text so I can translate faster while I study it. Without that I have to OCR that with ChatGPT and it's just extra step." — 06/05/2026 · pl · `practice_word_grammar_read` · 4★ · Free
- "too much glitch, making me hesitate to buy the premium version. / / (eg, translation error, translation not available, romaji not displayed)" — 14/03/2026 · jp · `practice_word_grammar_read` · 3★ · Premium
- "some explanation didn't work or just have the translation and not the text in japanese" — 10/06/2026 · ve · `exam` · 3★ · Premium
- "Translation / correct reading of the kanji is hard to read. Everything else is great" — 02/03/2026 · de · `practice_word_grammar_read` · 4★ · Premium
- "không hiểu cho lắm, mình mới là người bắt đầu thôi, chưa hiểu, phải có tiếng việt mới hiểu" — 13/01/2026 · – · `practice_word_grammar_read` · 2★ · Free
- "Sometimes the English is unnatural in the app. Sometimes there are duplicate questions in the quizzes." — 03/01/2026 · us · `roadmap` · 4★ · Free
- "I chose language setting as Traditional Chinese but all analysis are written in English." — 10/06/2026 · hk · `exam` · 4★ · Premium
- "Sometimes there are grammatical errors with the English." — 12/02/2026 · jp · `roadmap` · 4★ · Premium

### 3.12 UX/UI, hướng dẫn sử dụng & hiển thị thiết bị — 85 feedback (1,5%)

*Phạm vi:* Khó dùng, không biết bắt đầu/dùng thế nào, giao diện chưa trực quan, chữ nhỏ/khó đọc, lỗi hiển thị iPad/PC/web, thao tác bút, nhắc nhở gây khó chịu.

- Phân bố rating: 1★ 9,4%, 2★ 20,0%, 3★ 18,8%, 4★ 32,9%, 5★ 18,8%; rating TB 3,32.
- Theo feature: `practice_word_grammar_read` 43, `exam` 17, `roadmap` 12, `theory` 6, `takenote` 3, `listen_practice` 2, `pdf` 2.
- Premium: 46 (54,1%); Free: 39.
- Hay đi kèm chủ đề: Khen ngợi / đánh giá tích cực (24), Đề xuất tính năng / bổ sung (16), Đáp án, chấm điểm & lời giải thích (11).

Trích dẫn tiêu biểu:

- "It would like to be able to copy practice text so I can translate faster while I study it. Without that I have to OCR that with ChatGPT and it's just extra step." — 06/05/2026 · pl · `practice_word_grammar_read` · 4★ · Free
- "abit confused to navigate the interface. unknow Premium n pro difference. the ads too long, time wasted or have to reset everything and unable to really see my test results." — 11/01/2026 · jp · `exam` · 4★ · Free
- "voice recordings vary too much in quality. reading on the phone registers an accidental answer too often when I scroll, denying me access to the question. Would like to be able to confirm submission" — 31/07/2026 · il · `practice_word_grammar_read` · 3★ · Premium
- "khá là bất tiện để biết được âm hán việt của từ kanji đó, và phần giải thích chưa chi tiết lắm( ví dụ như từ mà em sai thì ko biết âm on và âm kun nó là gì)" — 05/06/2026 · vn · `practice_word_grammar_read` · 4★ · Free
- "the kanji is insanely hard to read. why are some things bold and others not? also, throwing in fake kanji isn't helpful. I have a hard time believing they do that in the actual test." — 20/03/2026 · us · `practice_word_grammar_read` · 2★ · Premium
- "I feel that is good. I rather to have a more transparent and systematic way to review things, using spaced repetition as a base." — 21/02/2026 · br · `roadmap` · 4★ · Premium
- "A little glitchy at times, makes it difficult to use. But the information is good. The Japanese font is difficult to read sometimes." — 06/06/2026 · gb · `roadmap` · 3★ · Premium
- "Migii JLPT is very useful. Using iPad, it needs to be very careful not to touch the screen accidentally before choosing the answer. Reminder myself. Thanks" — 04/05/2026 · jp · `exam` · 4★ · Free
- "It'd be nice if I could adjust the size of the UI so that everything fits on the screen and I don't have to scroll. Zooming out or adjusting font only adjusts text, not UI elements. (On Web Browser)" — 09/01/2026 · jp · `practice_word_grammar_read` · 3★ · Premium
- "some still have typo and the translation not accurate, please check it manually rather than throw it to robot translation, also hiragana and kanji choosing inconsistancy make it confusing sometimes" — 24/04/2026 · id · `practice_word_grammar_read` · 3★ · Premium
- "I decided to try on PC. The font for basic ally everything is WAY too small. Near impossible to read the kanji" — 01/09/2026 · jp · `theory` · 3★ · Premium
- "Should have option to listen when look at flash card to learn instead of keep pressing the sound button" — 02/09/2026 · gb · `theory` · 4★ · Premium

### 3.13 Số lượng, độ đa dạng & độ sát đề thật của nội dung — 58 feedback (1,0%)

*Phạm vi:* Câu hỏi lặp lại, ít đề/ít bài, nội dung sơ sài, không giống đề thi thật/official, muốn thêm đề & dạng bài.

- Phân bố rating: 1★ 10,3%, 2★ 20,7%, 3★ 19,0%, 4★ 20,7%, 5★ 29,3%; rating TB 3,38.
- Theo feature: `exam` 19, `practice_word_grammar_read` 16, `listen_practice` 8, `theory` 7, `roadmap` 6, `pdf` 1, `takenote` 1.
- Premium: 30 (51,7%); Free: 28.
- Hay đi kèm chủ đề: Đề xuất tính năng / bổ sung (20), Chất lượng audio & giọng đọc (9), Khen ngợi / đánh giá tích cực (8).

Trích dẫn tiêu biểu:

- "với số tiền bỏ ra để mua bản quyền mà được ít đề quá / (hơi thất vọng) / mong được thêm full đề thi các năm (để không thấy phí với số tiền bỏ ra ạ)" — 17/05/2026 · jp · `exam` · 3★ · Premium
- "Mình ngỡ trắc nghiệm sẽ kiểm tra nghĩa, cách đọc âm on âm kun. Nhưng hóa ra nó chỉ kiểm tra y hệt lý thuyết đã học, nên mình chưa được ôn luyện hoàn toàn kanji trong câu thực tế" — 26/09/2026 · jp · `theory` · 3★ · Premium
- "There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either 2x speed or normal speed. / AI voices are just ridiculous" — 20/06/2026 · pt · `exam` · 2★ · Premium
- "This app is very useful for all the students who want to learn the Japanese language. If there are more exam options that are free then it will be very beneficial for Japanese learners students." — 09/06/2026 · bd · `pdf` · 4★ · Free
- "Reused questions. Sometimes N3 level for N4 test. Recordings have long dead air sometimes. Recordings missing chime sometimes" — 29/09/2026 · us · `exam` · 2★ · Premium
- "The official ones have bad audio quality. / The ones you provide are N2-level at best, not N1." — 21/01/2026 · jp · `listen_practice` · 2★ · Premium
- "Mình chọn trình đôn N1 nhưng có vẻ đề nghe không giống với đề thực tế. Âm thanh thì khá tệ" — 23/09/2026 · jp · `listen_practice` · 1★ · Premium
- "nhìn thì rất nhiều bài tập để ôn tập nhưng mà thực tế không có nhiều như thế, mình đã gặp rất nhiều câu lặp đi lặp lại" — 03/09/2026 · jp · `roadmap` · 1★ · Premium

### 3.14 Quảng cáo — 54 feedback (0,9%)

*Phạm vi:* Quảng cáo nhiều/gây gián đoạn, khó tắt, vẫn thấy quảng cáo dù đã trả phí.

- Phân bố rating: 1★ 18,5%, 2★ 11,1%, 3★ 16,7%, 4★ 29,6%, 5★ 24,1%; rating TB 3,30.
- Theo feature: `practice_word_grammar_read` 44, `exam` 3, `roadmap` 3, `theory` 2, `takenote` 1, `listen_practice` 1.
- Premium: 5 (9,3%); Free: 49.
- Hay đi kèm chủ đề: Giá, Premium & giới hạn bản miễn phí (8), Khen ngợi / đánh giá tích cực (7), Đề xuất tính năng / bổ sung (4).

Trích dẫn tiêu biểu:

- "Stop flooding my screen with ads. It makes your app very confusing to use and makes me want to uninstall rather than pay for premium features." — 19/07/2026 · jp · `practice_word_grammar_read` · 1★ · Free
- "abit confused to navigate the interface. unknow Premium n pro difference. the ads too long, time wasted or have to reset everything and unable to really see my test results." — 11/01/2026 · jp · `exam` · 4★ · Free
- "Mong ad sớm cập nhật chức năng xem kết quả thi và thi lại trên web. / Thank kiu <3." — 04/05/2026 · vn · `practice_word_grammar_read` · 4★ · Premium
- "I can't get past some of the ads to review my answers so the test questions were a complete waste of time." — 09/04/2026 · us · `roadmap` · 1★ · Free
- "too much commercials appearing but app itself is good" — 14/06/2026 · jp · `practice_word_grammar_read` · 3★ · Free
- "còn nhiều quảng cáo và phần nghe thì có những đoạn quá dài" — 03/07/2026 · vn · `exam` · 1★ · Free
- "Nhấn giữ để tra từ vựng gì mà ra lung tung hoài vậy ad?" — 22/03/2026 · jp · `takenote` · 2★ · Premium
- "Chế độ miễn phí tệ, QC quá nhiều" — 15/04/2026 · vn · `practice_word_grammar_read` · 1★ · Free

### 3.15 Tài khoản, đăng nhập & kích hoạt gói — 14 feedback (0,2%)

*Phạm vi:* Không đăng nhập/đăng ký được, mất tài khoản khi đổi máy, đã thanh toán nhưng chưa mở khóa, lỗi thanh toán, quyền lợi gói không như kỳ vọng.

- Phân bố rating: 1★ 21,4%, 2★ 7,1%, 3★ 14,3%, 4★ 21,4%, 5★ 35,7%; rating TB 3,43.
- Theo feature: `practice_word_grammar_read` 8, `theory` 3, `exam` 3.
- Premium: 6 (42,9%); Free: 8.
- Hay đi kèm chủ đề: Giá, Premium & giới hạn bản miễn phí (7), Đề xuất tính năng / bổ sung (3), Lỗi kỹ thuật & hiệu năng (2).

Trích dẫn tiêu biểu:

- "Mình ngỡ trắc nghiệm sẽ kiểm tra nghĩa, cách đọc âm on âm kun. Nhưng hóa ra nó chỉ kiểm tra y hệt lý thuyết đã học, nên mình chưa được ôn luyện hoàn toàn kanji trong câu thực tế" — 26/09/2026 · jp · `theory` · 3★ · Premium
- "Có 1 số từ bấm vào ko hiện ra từ gốc! Ví dụ như 1 số động từ chia thể rồi mình không biết là từ gì muốn bấm vào để học từ dạng từ điển của từ đó nhưng ko thể xem được" — 13/05/2026 · jp · `practice_word_grammar_read` · 4★ · Premium
- "The roadmap is not working. Plus my two devices did not match up on the roadmap before it started the error message" — 08/03/2026 · us · `theory` · 4★ · Premium
- "Pls process my account , i updated to 1 year premium" — 14/06/2026 · jp · `practice_word_grammar_read` · 4★ · Premium
- "i buy jft package but it very limited, and doesnt exist on web version" — 15/05/2026 · id · `theory` · 1★ · Premium

### 3.16 Nhận diện phát âm, ghi âm & luyện nói — 14 feedback (0,2%)

*Phạm vi:* Micro/ghi âm không hoạt động, AI không nhận đúng phát âm, chấm phần nói chưa chuẩn, thiếu phần luyện nói.

- Phân bố rating: 1★ 0,0%, 2★ 21,4%, 3★ 35,7%, 4★ 28,6%, 5★ 14,3%; rating TB 3,36.
- Theo feature: `exam` 7, `listen_practice` 4, `practice_word_grammar_read` 2, `roadmap` 1.
- Premium: 8 (57,1%); Free: 6.
- Hay đi kèm chủ đề: Chất lượng audio & giọng đọc (9), Khen ngợi / đánh giá tích cực (4), Đề xuất tính năng / bổ sung (2).

Trích dẫn tiêu biểu:

- "There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either 2x speed or normal speed. / AI voices are just ridiculous" — 20/06/2026 · pt · `exam` · 2★ · Premium
- "voice recordings vary too much in quality. reading on the phone registers an accidental answer too often when I scroll, denying me access to the question. Would like to be able to confirm submission" — 31/07/2026 · il · `practice_word_grammar_read` · 3★ · Premium
- "its all in all good but when looking at the pronunciation when tapping on the word, i cant see it clearly" — 28/08/2026 · ng · `roadmap` · 3★ · Free
- "Some recordings are weird (poor quality, artificial voice with weird pronunciations)." — 20/09/2026 · fr · `exam` · 2★ · Premium
- "Not using N5 kanji, but using advanced kanji. bruh. a lot of the voice recordings aren't clear enough." — 23/01/2026 · eg · `exam` · 3★ · Free

## Phụ lục – Toàn bộ feedback text rating 1–2★ (473 / 521 dòng)

Rút gọn: bỏ 48 dòng ≤ 3 ký tự hoặc chỉ có số; mỗi nội dung cắt tối đa 140 ký tự; PII đã che; **không dịch** (xem bản dịch ở các trích dẫn mục 3). Sắp theo feature rồi ngày. Định dạng: `DD/MM/YYYY · country · rating · P(remium)/F(ree) · [mã chủ đề] · nội dung`.

Mã chủ đề: BUG = Lỗi kỹ thuật & hiệu năng, TK = Tài khoản, đăng nhập & kích hoạt gói, AU = Chất lượng audio & giọng đọc, NOI = Nhận diện phát âm, ghi âm & luyện nói, DA = Đáp án, chấm điểm & lời giải thích, DICH = Dịch thuật & ngôn ngữ hiển thị, KHO = Độ khó & mức độ phù hợp trình độ, ND = Số lượng, độ đa dạng & độ sát đề thật của nội dung, GIA = Giá, Premium & giới hạn bản miễn phí, QC = Quảng cáo, UX = UX/UI, hướng dẫn sử dụng & hiển thị thiết bị, MOI = Người mới bắt đầu – thiếu nền tảng, DX = Đề xuất tính năng / bổ sung, BT = Tự nhận xét năng lực / kết quả của bản thân, KHEN = Khen ngợi / đánh giá tích cực, ? = Không phân loại được.

**`practice_word_grammar_read`** (192)

- 03/01/2026 · jp · 1★ · F · [QC] · nhiều quảng cáo
- 04/01/2026 · – · 1★ · F · [?] · 816 amba
- 09/01/2026 · np · 1★ · F · [KHEN] · good
- 12/01/2026 · jp · 2★ · F · [?] · Không phần đọc tiếng không thú vị.
- 12/01/2026 · – · 1★ · F · [KHO] · susah
- 13/01/2026 · – · 2★ · F · [DICH] · không hiểu cho lắm, mình mới là người bắt đầu thôi, chưa hiểu, phải có tiếng việt mới hiểu
- 16/01/2026 · mm · 2★ · F · [?] · ခက်ခဲတာပေးတာ n3 leve လောက်
- 17/01/2026 · jp · 2★ · P · [AU/UX] · there is no audio option and the characters of words are often badly spaced
- 20/01/2026 · th · 1★ · F · [KHEN] · Good
- 23/01/2026 · – · 1★ · F · [?] · Aku ingin taau bahasa Yang Aku Pelajari
- 25/01/2026 · id · 1★ · F · [?] · ooh maksutnya gitu
- 29/01/2026 · jp · 2★ · F · [?] · I can’t read all kanji
- 30/01/2026 · th · 2★ · F · [QC] · โฆษณาเยอะ
- 31/01/2026 · id · 1★ · F · [TK/GIA] · harus premium, padahal sudah pakai akun pelajar
- 01/02/2026 · tw · 2★ · F · [QC] · 廣告要跳到google play才能關掉
- 02/02/2026 · id · 1★ · F · [MOI] · aku tidak paham
- 03/02/2026 · jp · 1★ · P · [DICH/UX/DX] · Rất khó sử dụng. Tra từ cần phải có 2,3 chữ mới ra nghĩa. Nhưng khi ấn vào từ mới chỉ đc 1 tù và nghĩa hoàn toàn khác
- 04/02/2026 · jp · 2★ · F · [QC] · terlalu banyak iklan
- 06/02/2026 · id · 1★ · F · [KHEN] · sangat membantu persiapan ujian jlpt
- 06/02/2026 · – · 1★ · F · [KHO] · karena susah
- 07/02/2026 · – · 1★ · F · [DICH] · bisa tidak kasih terjemahan di soalnya supaya aku bisa menjawab dengan benar
- 11/02/2026 · jp · 2★ · F · [KHEN] · mudah untuk mengulas materi terimakasihh
- 12/02/2026 · – · 2★ · F · [?] · tôi không biết tiếng trung
- 15/02/2026 · nl · 2★ · F · [BUG/DA] · the "explain answer" feature doesnt work anymore
- 15/02/2026 · – · 2★ · F · [KHEN] · Die Übungen sind gut aber in der zweiten und dritten Übung, haben sich meine Antworten nachträglich verschoben
- 16/02/2026 · mm · 2★ · F · [?] · အမှားများနေလို
- 17/02/2026 · – · 1★ · F · [?] · bahasa Mandarin nya 1
- 18/02/2026 · jp · 2★ · P · [?] · 1 câu luyện tập lại có khá nhiều từ mới cùng lúc làm khó tập trung nhớ từ vựng cần học.
- 20/02/2026 · cl · 2★ · F · [?] · thjnv
- 24/02/2026 · jp · 1★ · F · [KHEN] · so detailed, its helpful, arigatai desu
- 25/02/2026 · ar · 2★ · P · [UX] · Buttons are not responsive or they respond to previous questions
- 25/02/2026 · id · 1★ · F · [?] · si mizu
- 26/02/2026 · jp · 1★ · F · [KHEN] · Rất tốt
- 26/02/2026 · – · 2★ · F · [BT] · စာမရသေး
- 28/02/2026 · – · 1★ · F · [?] · Kanjiတေမေ့ကုနါလို့
- 01/03/2026 · – · 1★ · F · [?] · 일본어를 배우고 싶어요
- 02/03/2026 · id · 1★ · P · [BT] · masih lupa lupa
- 07/03/2026 · – · 1★ · F · [KHEN] · Good
- 09/03/2026 · mm · 2★ · F · [KHO] · Levelအလိုက်မေးစေချင်တယ်
- 14/03/2026 · jp · 2★ · F · [KHEN] · Rất tốt
- 14/03/2026 · vn · 2★ · F · [BUG/DA] · Không thể xem ngay đáp án mình sau mà phải click vào cụ thể từng cái
- 15/03/2026 · – · 1★ · F · [KHEN] · Sugoi
- 17/03/2026 · jp · 2★ · F · [KHEN] · ကောင်းပါတယ်
- 17/03/2026 · – · 1★ · F · [?] · အဖြေမှတာကိုဘယ်လိုပြန်ကြည့်ရမလဲမသိလျု့
- 18/03/2026 · – · 1★ · F · [BT] · kurang belajar
- 20/03/2026 · us · 2★ · P · [UX] · the kanji is insanely hard to read. why are some things bold and others not? also, throwing in fake kanji isn't helpful. I have a hard time…
- 20/03/2026 · – · 2★ · F · [KHEN] · good
- 23/03/2026 · – · 2★ · F · [KHO] · sangat susah
- 23/03/2026 · jp · 1★ · P · [?] · où sont les leçons de grammaire ?
- 24/03/2026 · jp · 1★ · F · [QC] · 广告太多了
- 28/03/2026 · jp · 1★ · F · [?] · Grammer
- 29/03/2026 · np · 1★ · F · [KHEN] · good
- 31/03/2026 · – · 2★ · F · [?] · kanji တေနားမလည်လို့ပါ
- 02/04/2026 · jp · 2★ · F · [?] · အနည်းငယ်တိုးတက်ချင်
- 02/04/2026 · mm · 1★ · F · [BT] · ဒိထက်ပိုရအောင်လေ့ကျငိ့ပေးပါတောိတောိအားနည်းနေလို့ပါ
- 03/04/2026 · – · 1★ · F · [KHEN] · good
- 03/04/2026 · jp · 1★ · F · [BT] · အားနည်းနေပါတယ်
- 05/04/2026 · jp · 2★ · F · [QC] · 広告が多く過ぎます。
- 05/04/2026 · jp · 1★ · F · [?] · この問題って過去問ですか、全部できたら点数どのくらい行ける？
- 06/04/2026 · – · 2★ · F · [BT] · ပိုကြိုးစားဖို့လိုတယ်
- 06/04/2026 · – · 1★ · F · [KHEN] · GOOD
- 08/04/2026 · jp · 1★ · P · [KHEN] · 体验感觉非常好，有效能练习日语知识
- 09/04/2026 · jp · 1★ · P · [DA] · I said all answer correct but still didn’t get 100
- 09/04/2026 · – · 2★ · F · [KHO/MOI/KHEN] · very good for beginner
- 15/04/2026 · vn · 1★ · F · [GIA/QC] · Chế độ miễn phí tệ, QC quá nhiều
- 15/04/2026 · vn · 2★ · P · [BUG] · Ápp lỗi cấu hình quá nhiều
- 19/04/2026 · jp · 2★ · F · [?] · Bormi
- 20/04/2026 · – · 1★ · F · [KHEN] · Bagus
- 22/04/2026 · jp · 1★ · F · [KHEN] · good
- 23/04/2026 · – · 2★ · F · [KHEN] · sangat puas
- 24/04/2026 · – · 1★ · F · [?] · it will help me for jlpt N4 exam
- 25/04/2026 · – · 1★ · F · [QC] · Nhiều quảng cáo
- 28/04/2026 · jp · 1★ · F · [KHEN] · Good
- 28/04/2026 · tw · 1★ · P · [UX/DX] · 希望電腦版可以複製文章文字
- 01/05/2026 · – · 1★ · F · [KHEN] · おもしろい
- 01/05/2026 · mm · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 03/05/2026 · jp · 1★ · F · [?] · ข่เเบบรีละงะนะ
- 03/05/2026 · – · 2★ · F · [KHEN] · အဆင်ပြေပါတယ်
- 07/05/2026 · vn · 2★ · P · [UX] · UI is bad
- 07/05/2026 · vn · 1★ · F · [KHEN] · Good
- 09/05/2026 · – · 2★ · F · [KHEN] · ကျေးဇူးတင်ပါသည်
- 10/05/2026 · jp · 1★ · P · [BT] · saya kurang teliti
- 11/05/2026 · jp · 1★ · F · [?] · N5 အလုံး၃၀ဖြေတာ၅လုံးမှားတယ်
- 12/05/2026 · – · 1★ · F · [KHEN] · 良かったです
- 13/05/2026 · id · 2★ · P · [DA/DICH] · Terjemahan soal banyak yang tidak jelas. Rumus di bagian penjelasan kurang detail.
- 14/05/2026 · jp · 2★ · F · [KHEN] · thank you
- 14/05/2026 · – · 1★ · F · [KHEN] · Very useful thankyou so much
- 15/05/2026 · hk · 1★ · F · [?] · ကိုယ်ကိုယ်ကိုယ်မလုပ်နိင်ဘူးလိုထင်မိတယ်
- 16/05/2026 · ca · 2★ · P · [DA] · the explanation at times not correct and too brief to be understood in comparison to chatgpt. Correctness and Comprehensionable explanation…
- 19/05/2026 · fr · 2★ · P · [BUG] · J'ai beau soumettre des bugs/erreurs, aucune correction n'est apportée.
- 22/05/2026 · jp · 1★ · F · [?] · Chưa ổn lắm với trình đồ hiện tại của tôi
- 24/05/2026 · jp · 2★ · P · [BUG/DICH/DX] · tolong perbaiki lagi padanan arti dalam bahasa indonesia
- 25/05/2026 · jp · 1★ · F · [KHEN] · rat ok
- 27/05/2026 · – · 1★ · F · [DICH] · k có dịch hộ.
- 28/05/2026 · jp · 1★ · F · [?] · Rất thú vụ
- 29/05/2026 · – · 1★ · F · [MOI] · belum bisa
- 29/05/2026 · id · 1★ · P · [BUG/DA] · So many bug. The road map page reset my entire forth day progress, skiping to day 8-12. I just did like 70%ish and when I come back, it rese…
- 01/06/2026 · jp · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 02/06/2026 · – · 1★ · F · [?] · you are not allowing me to do some stuff in the question
- 03/06/2026 · jp · 1★ · F · [KHEN] · I love this app
- 05/06/2026 · – · 1★ · F · [?] · ထပ်ဖြေမယ်
- 07/06/2026 · – · 1★ · F · [?] · ဒီထက်ပိုပီးကျွမ်းကျင်ချင်ပါတယ်
- 07/06/2026 · nl · 1★ · P · [BUG] · The loading times are terrible. I can't even practise. Questions sometimes just doesn't load. Finishing a section won't complete because it…
- 08/06/2026 · – · 1★ · F · [KHEN] · good
- 09/06/2026 · – · 2★ · F · [?] · お疲れ様です
- 10/06/2026 · – · 1★ · F · [MOI/DX] · masi pemula, untuk membacanya waktunya kurg panjang, tambahin durasinya
- 10/06/2026 · gb · 2★ · P · [BUG] · Lots of bugs.
- 10/06/2026 · – · 1★ · F · [?] · Migi JLPT က JLPT စာမေးပွဲကြီးလိုဘယ်လိုဖြေရတာလဲ မဖြေတက်ဘူး ဖြေတိုင်းမေးခွန်းလေး 4ခု5ခုပဲတွေ့တယ် Reading လည်းမတွေ့ Listing လည်းမတွေ့ဘူး
- 11/06/2026 · – · 1★ · F · [KHEN] · very good questions
- 12/06/2026 · – · 2★ · F · [KHEN] · good
- 12/06/2026 · jp · 1★ · F · [ND/DX] · More example please
- 12/06/2026 · – · 2★ · F · [KHEN] · very good question
- 13/06/2026 · jp · 1★ · P · [?] · [nội dung là tên người – đã ẩn]
- 14/06/2026 · jp · 1★ · F · [KHEN] · Ok uh
- 15/06/2026 · jp · 2★ · F · [GIA] · ขอฟรีเยอะๆ
- 17/06/2026 · jp · 2★ · F · [KHEN] · good service
- 17/06/2026 · – · 1★ · F · [UX] · gak tau cara pakai aplikasi nya
- 17/06/2026 · kr · 1★ · P · [GIA] · 뭐야 무료하고 다른게 없잖어
- 17/06/2026 · jp · 2★ · P · [KHEN] · ကြိုက်ပါတယ်
- 18/06/2026 · th · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 19/06/2026 · – · 2★ · F · [?] · စားမေးပွဲချင်လို့ trainingပေးပါ
- 19/06/2026 · id · 1★ · F · [GIA] · harus premium padahal watashi gakusei desu
- 19/06/2026 · – · 1★ · F · [KHEN] · thanks
- 21/06/2026 · – · 1★ · F · [BUG] · ~Saya ingin ujian lagi~
- 22/06/2026 · – · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 23/06/2026 · – · 2★ · F · [UX] · Mala la interfaz
- 24/06/2026 · – · 2★ · F · [?] · aku [tên]
- 24/06/2026 · – · 1★ · F · [?] · ဒီထက်ပိုအမှတ်များချင်တယ်
- 24/06/2026 · tw · 1★ · F · [DA] · 預測程度的練習題 明明答案寫對但提交答案後 卻把我寫對的選項變成錯的 讓AI預測分數不準確
- 25/06/2026 · jp · 1★ · P · [?] · Yess
- 25/06/2026 · mm · 1★ · F · [KHEN] · I LIKE IT
- 26/06/2026 · – · 1★ · F · [KHEN] · good
- 27/06/2026 · bd · 1★ · F · [GIA/KHEN] · this good websit for free lernig student
- 29/06/2026 · mm · 1★ · F · [KHEN] · is reallyb cool
- 29/06/2026 · – · 2★ · P · [TK/GIA] · j'ai payé un programme intensif pour rien, vraiment pas pratique pour apprendre.
- 30/06/2026 · jp · 1★ · F · [KHEN] · Good
- 30/06/2026 · jp · 2★ · F · [?] · သိပ်အားမရဘူး
- 30/06/2026 · ph · 1★ · P · [BUG] · cant access exams
- 01/07/2026 · – · 1★ · F · [DA/KHEN] · migi khá là tốt, trả lời đúng hay sai thì đều đưa ra đáp án dễ hiểu nhất để học
- 03/07/2026 · ph · 2★ · F · [?] · none
- 04/07/2026 · – · 1★ · F · [KHEN] · I don't think its good better if you just use nihondex or nihongo navigator both are better than migi..The only think which I hated the most…
- 05/07/2026 · jp · 1★ · F · [BUG] · App tao lao, có nhưng câu tôi ko chọn lại báo là tôi đã chọn
- 07/07/2026 · – · 1★ · F · [?] · စိတ်ရှုပ်တယ်တကယ်စာတွေမရဘူး
- 16/07/2026 · mm · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 18/07/2026 · – · 2★ · F · [BT] · N2はまだ勉強してちゅうなのであまりできません。またこんどがんばります。
- 19/07/2026 · jp · 1★ · F · [KHO] · susah
- 19/07/2026 · jp · 1★ · F · [GIA/QC/UX] · Stop flooding my screen with ads. It makes your app very confusing to use and makes me want to uninstall rather than pay for premium feature…
- 28/07/2026 · – · 2★ · F · [UX] · nada intuitivo
- 30/07/2026 · – · 2★ · F · [?] · Kanji voco
- 31/07/2026 · – · 1★ · F · [GIA] · ngak enak harus premium
- 31/07/2026 · mm · 1★ · F · [?] · ခန်းဂျိးတေနဲ့မရဘူး
- 10/08/2026 · tw · 1★ · P · [AU/DA] · 聽力音檔音質很爛，聲音忽大忽小，甚至還有背景聲！ / 有些題目標示不清，解釋也很隨便
- 20/08/2026 · – · 2★ · F · [BT] · aku ingin bisa bahasa jepang
- 22/08/2026 · – · 2★ · F · [DA/UX] · the vocabulary explanation window isn't scrollable, therefore I can't read most of the explanation
- 25/08/2026 · – · 1★ · F · [?] · google
- 25/08/2026 · jp · 1★ · F · [?] · ကူညီပါ
- 26/08/2026 · – · 1★ · F · [KHEN] · good
- 27/08/2026 · np · 1★ · F · [?] · goood
- 28/08/2026 · tw · 2★ · F · [DA] · 解答寫的很少
- 29/08/2026 · jp · 2★ · F · [?] · မရေမရာတွေဖြစ်ပြီးရွေးရင်မှားမှားသွားတာ
- 03/09/2026 · – · 1★ · F · [KHEN] · sangat bagus
- 04/09/2026 · id · 2★ · P · [DX] · tolong kelompokkan kosakata berdasarkan kategorinya (benda dapur, kegiatan):)
- 04/09/2026 · ph · 1★ · F · [ND/DX] · its fun i need more practice
- 04/09/2026 · jp · 2★ · P · [?] · kurang puas
- 04/09/2026 · id · 2★ · F · [BUG] · banyak bug
- 05/09/2026 · tw · 2★ · P · [DA] · 解析中漢字無標註平假名
- 08/09/2026 · vn · 1★ · P · [?] · Chưa đcD
- 09/09/2026 · – · 2★ · F · [KHEN] · good
- 12/09/2026 · in · 1★ · F · [KHEN] · Good
- 13/09/2026 · tw · 1★ · P · [?] · 還有很多地方需要改善
- 16/09/2026 · – · 1★ · F · [QC] · banyak iklan lapet
- 16/09/2026 · – · 2★ · F · [KHEN] · good
- 17/09/2026 · en · 1★ · F · [?] · ခက်လွန်းတယ်ဟ
- 18/09/2026 · id · 1★ · F · [GIA] · sangat tidak puas karena bayar
- 20/09/2026 · hk · 1★ · F · [QC] · 广告太多
- 21/09/2026 · mm · 2★ · F · [?] · တစ်ချို့ kanjiတွေမရပါ
- 22/09/2026 · – · 1★ · F · [BUG/DA] · 解說的不清楚，講解的地方無法直接辨認對還是錯
- 22/09/2026 · jp · 1★ · P · [KHEN] · Rất ok
- 24/09/2026 · vn · 2★ · F · [?] · မရှိပါ
- 24/09/2026 · jp · 2★ · F · [?] · ကူညီမှာပါ
- 24/09/2026 · my · 2★ · P · [DA/DICH] · some translation and answer are wrong
- 24/09/2026 · jp · 1★ · F · [KHEN] · sangat bagusss untuk belajar
- 25/09/2026 · jp · 2★ · F · [KHEN] · Good
- 27/09/2026 · bd · 1★ · F · [MOI/KHEN] · Migi Jlpt is a very good site. this is very usefull and helpful for beginer who practicing japanease language.
- 28/09/2026 · jp · 2★ · P · [DX] · Phần luyện tập không xem lại câu đúng được, phải tự lưu nên rất phiền phức.
- 30/09/2026 · – · 2★ · F · [KHEN] · Very good
- 01/10/2026 · kr · 1★ · F · [DICH] · 번역 오류
- 02/10/2026 · tw · 2★ · F · [ND] · 題目太少
- 02/10/2026 · – · 2★ · F · [KHEN] · ありがとう
- 02/10/2026 · jp · 1★ · F · [KHEN] · Good
- 03/10/2026 · id · 1★ · F · [MOI] · saya sama sekali tidak mengerti
- 05/10/2026 · bd · 1★ · F · [GIA] · free all

**`exam`** (171)

- 02/01/2026 · id · 2★ · F · [?] · 𝐚𝐠𝐚𝐤 𝐬𝐮𝐥𝐢𝐭
- 02/01/2026 · id · 1★ · F · [?] · halo guys aku [tên] semoga kita
- 03/01/2026 · jp · 1★ · F · [KHO] · ちょっと難しかったです
- 04/01/2026 · uz · 2★ · F · [?] · ferqtaw
- 06/01/2026 · jp · 1★ · F · [GIA] · cannot access the sample test if not subscribed to premium
- 10/01/2026 · id · 1★ · F · [?] · 먀ㅣㅣㅁ
- 10/01/2026 · ph · 1★ · F · [?] · japanese
- 13/01/2026 · jp · 1★ · F · [?] · I dont understand you guys dont do lessons to complete these tests and exams
- 16/01/2026 · bd · 1★ · F · [KHEN] · Nice
- 17/01/2026 · id · 2★ · F · [?] · oh gitu caranya main
- 21/01/2026 · id · 1★ · F · [?] · Ganbattene
- 22/01/2026 · tw · 1★ · F · [DA/DICH] · 解析請給中文版，不然看不懂，麻煩了
- 25/01/2026 · mm · 1★ · F · [?] · chee
- 26/01/2026 · id · 2★ · F · [?] · GAK KE BACA KOCAKKK
- 27/01/2026 · jp · 1★ · P · [KHO] · u have determined which level exam is taken by
- 28/01/2026 · id · 1★ · F · [MOI] · karena saya tidak mengerti bahasa Jepang
- 29/01/2026 · id · 1★ · F · [?] · adalah pokoknya
- 30/01/2026 · ph · 2★ · F · [UX] · The writings are so close I can't read it easy
- 31/01/2026 · vn · 1★ · F · [?] · :)))
- 06/02/2026 · mm · 1★ · F · [?] · weak 🥺
- 06/02/2026 · – · 2★ · F · [AU] · 、choukai Nya Janet tide zero mend
- 06/02/2026 · np · 1★ · F · [MOI/BT/KHEN] · I'm beginner learners so / I'm not talent in Japanese language i will my best for the next exam thank you
- 10/02/2026 · id · 1★ · F · [?] · kecil nialinya
- 11/02/2026 · pl · 2★ · F · [?] · Nie wiedziałam że jest dalsza część egzaminu, trochę nieskładnie zrobione
- 14/02/2026 · id · 1★ · F · [KHO] · susah
- 19/02/2026 · id · 1★ · F · [?] · salah pencet woi 🗿
- 22/02/2026 · id · 1★ · F · [MOI/BT] · belum mengerti semua bahasa,saya masih pemula.
- 23/02/2026 · mm · 2★ · F · [BT] · ကြိုးစားအုံးမယ်
- 27/02/2026 · jp · 1★ · F · [KHEN] · app tốt hố chợ tốt
- 09/03/2026 · mm · 1★ · F · [?] · လိုအပ်ပါတေးသည်
- 13/03/2026 · jp · 2★ · F · [BT] · 150လောက်ရချင်တာ ဘလိုလုပ်ရမလဲ readingအားနည်းတယ် listening ရော
- 14/03/2026 · us · 1★ · F · [KHO/MOI] · too hard for a beginner
- 15/03/2026 · – · 1★ · F · [MOI/DX/BT] · tolong saya masih tidak mengerti membaca bahasa Jepang
- 16/03/2026 · – · 1★ · F · [MOI] · saya orang Indonesia gk tau apa apa
- 18/03/2026 · – · 1★ · F · [?] · halo semua aku [tên]
- 19/03/2026 · ph · 2★ · F · [?] · OMSIM
- 19/03/2026 · jp · 1★ · F · [?] · Đề như lồn mà bảo trung bình mng đc 120 điểm
- 26/03/2026 · – · 1★ · F · [BT] · ကြိုးစားရအုံးမည်
- 02/04/2026 · – · 1★ · F · [KHO] · むずかしい
- 07/04/2026 · jp · 2★ · F · [DICH/DX] · Chức năng dịch hơi chán
- 10/04/2026 · – · 1★ · F · [MOI] · saya pemula tapi langsung diberikan pertanyaan yang saya tidak paha
- 13/04/2026 · jp · 1★ · F · [KHEN] · good
- 14/04/2026 · – · 2★ · F · [BT] · I forgot to do the listening
- 17/04/2026 · bd · 2★ · F · [ND] · its not like jlpt standard
- 18/04/2026 · – · 1★ · F · [BT] · စာမရသေး
- 23/04/2026 · – · 1★ · F · [KHO] · agak susahh
- 27/04/2026 · jp · 1★ · F · [BT] · အများကြီးကြိုးစားရအုံုးမယ်
- 30/04/2026 · – · 1★ · F · [?] · ဘယ်လိုတုန်း
- 01/05/2026 · – · 1★ · F · [BT] · ဝောာ်မရသေးတာပဲ
- 01/05/2026 · – · 1★ · F · [?] · n5ကိုအခန်း12ထိkanjiမလေ့လာရသေးပါ
- 03/05/2026 · jp · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 05/05/2026 · mm · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 06/05/2026 · jp · 1★ · F · [?] · ထပ်ဖြေမယ်
- 08/05/2026 · jp · 1★ · F · [BT] · အားနည်းစာကြည့်ဖို့လို
- 09/05/2026 · – · 1★ · F · [?] · aku senang berada di sini
- 12/05/2026 · mm · 1★ · F · [BT] · စာမရဘူး
- 13/05/2026 · es · 2★ · P · [BUG/AU] · Los audios no funcionaban y la selección de respuesta no coincidia.
- 23/05/2026 · – · 1★ · F · [?] · accidentally submitted the whole exam after one section
- 24/05/2026 · jp · 2★ · F · [UX] · bai docj hieu chu nhor
- 24/05/2026 · – · 1★ · F · [KHEN] · သုံးရတာအဆင်ပြေသည်
- 25/05/2026 · – · 1★ · F · [?] · ခက်လို့
- 25/05/2026 · – · 1★ · F · [MOI] · baru pemula
- 25/05/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 26/05/2026 · mm · 2★ · F · [?] · [nội dung là tên người – đã ẩn]
- 27/05/2026 · – · 1★ · F · [?] · review again
- 30/05/2026 · vn · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 30/05/2026 · jp · 2★ · P · [BUG] · バグってるところあった。
- 01/06/2026 · jp · 1★ · F · [?] · Mean
- 02/06/2026 · sg · 2★ · P · [BUG] · In listening, first 6 questions, pictures are not visible
- 03/06/2026 · – · 1★ · F · [MOI] · saya baru mulai belajar bahasa jepang dan sayah ingin mohon bantuan migii JLPT
- 05/06/2026 · – · 1★ · F · [KHEN] · Nice
- 07/06/2026 · – · 1★ · F · [BT] · မကျေနပ်သေးပါ
- 07/06/2026 · jp · 2★ · F · [?] · ramro cha
- 08/06/2026 · cn · 2★ · F · [BUG/AU] · 许多音频无法播放
- 08/06/2026 · jp · 1★ · F · [?] · kasari sikne
- 11/06/2026 · jp · 1★ · F · [KHEN] · ကျေးဇူးပါ
- 11/06/2026 · jp · 2★ · P · [DA/UX] · mobile didnt have submission button, i had to redo my answers on pc
- 12/06/2026 · vn · 1★ · P · [?] · lap lai qua nhieu cau
- 13/06/2026 · – · 1★ · F · [BT] · ကြိုးစားရပါအုန်းမည်
- 13/06/2026 · – · 1★ · F · [KHEN] · အဆင်ပြေမနေဘူး
- 13/06/2026 · – · 1★ · F · [?] · bahudnxjz
- 13/06/2026 · – · 1★ · F · [BT] · ထပ်ကြိုးစားပါမည်
- 13/06/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 14/06/2026 · mm · 1★ · F · [?] · သေချာလေ့ကျင့်ချင်ပါသေးတယ်
- 14/06/2026 · jp · 1★ · F · [KHEN] · ကြိုက်တယ်
- 14/06/2026 · – · 1★ · F · [?] · ga ngerti
- 15/06/2026 · jp · 2★ · P · [AU] · 聽解品質很差，雜音很多
- 15/06/2026 · – · 1★ · F · [?] · သိပ်မရခက်ခဲ
- 15/06/2026 · tw · 2★ · P · [DX] · 希望可以開啟分割頁面功能筆記補充可以用筆寫
- 16/06/2026 · bd · 1★ · F · [KHEN] · is good
- 16/06/2026 · jp · 1★ · P · [BUG/DA] · đề thi bị gặp lỗi phần đọc hiểu, đáp án thì bị nhảy loạn dẫn đến kết quả không đúng, mong admin sửa lỗi.
- 17/06/2026 · – · 1★ · F · [?] · ဆက်လက်လေ့လာမည်
- 17/06/2026 · jp · 2★ · F · [BUG] · Too many errors
- 17/06/2026 · mm · 1★ · F · [BT] · စာမရသေးပါ
- 17/06/2026 · jp · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 17/06/2026 · – · 2★ · F · [AU] · some listening question contained blank noise seemed like a pause
- 17/06/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 17/06/2026 · de · 1★ · F · [BT] · အားနည်းတယ်
- 18/06/2026 · jp · 1★ · F · [?] · အကုန်လုံးအားနဲနေပါတယ်
- 18/06/2026 · jp · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 19/06/2026 · – · 1★ · F · [?] · jangan langsung mengasih ujian b.jepang
- 19/06/2026 · id · 2★ · F · [AU/DA] · Gerak sendiri layar chokainya jd ganggu ,saya pilih apa setelah submit malah beda jawaban nya
- 19/06/2026 · – · 1★ · F · [BT/KHEN] · ပိုမိုကောင်းမွန်လာအောင်ကြိုးစားမည်
- 19/06/2026 · – · 1★ · F · [KHEN] · thanks
- 20/06/2026 · jp · 1★ · F · [?] · ဘယ်လိုလုပ်ရင်အောင်နိုင်မလဲ
- 20/06/2026 · pt · 2★ · P · [AU/NOI/KHO/ND/MOI] · There are a lot of kanjis out of n4 level. / The same kanji either has furigana or doesn't. / Speaking is an absolute nightmare, it's either…
- 20/06/2026 · jp · 2★ · F · [BT] · ကျနော်အရမ်းညံ့နေတယ်
- 21/06/2026 · – · 1★ · F · [DA] · 다맞았는데 왜 틀림?
- 22/06/2026 · jp · 1★ · F · [?] · 読解နဲ့文字語彙ပါဖြေချင်တာကိုနှိပ်မရဘူး
- 23/06/2026 · jp · 1★ · P · [?] · No review
- 24/06/2026 · jp · 1★ · F · [KHO] · Đề quá khó
- 25/06/2026 · jp · 1★ · F · [BT] · ပိုကြိုးစားပါမည်
- 26/06/2026 · tw · 1★ · F · [TK/DA] · 換裝置不能紀錄 也沒有詳細解答 還有錯誤答案
- 28/06/2026 · jp · 2★ · P · [KHO] · 好像太簡單
- 28/06/2026 · – · 1★ · F · [?] · มาฝึกเล่นๆก่อนฮะ
- 29/06/2026 · – · 2★ · F · [?] · လမ်းညွန်ချက်
- 01/07/2026 · hk · 1★ · P · [?] · 問題又唔完整, 文章又錯的
- 01/07/2026 · – · 1★ · F · [KHEN] · Very helpful. I realy like this app.
- 01/07/2026 · – · 1★ · F · [?] · tolol
- 01/07/2026 · id · 1★ · F · [BUG/AU] · Audio Lag on listening test while timer stays on
- 03/07/2026 · nz · 2★ · F · [AU] · Issues with robot-generated(?) listening section
- 03/07/2026 · vn · 1★ · F · [QC] · còn nhiều quảng cáo và phần nghe thì có những đoạn quá dài
- 04/07/2026 · jp · 2★ · F · [AU] · The listening exercises quality is not consistent
- 04/07/2026 · jp · 1★ · P · [BUG] · so buggy..
- 04/07/2026 · – · 1★ · F · [KHEN] · ဒီappကကောင်းတာ်
- 04/07/2026 · id · 1★ · F · [AU] · jelek audionya
- 05/07/2026 · – · 2★ · F · [KHEN] · sangat bagus
- 06/07/2026 · – · 1★ · F · [KHEN] · Thank's
- 07/07/2026 · tw · 2★ · P · [AU] · 有些聽力實在音質太復古
- 07/07/2026 · – · 1★ · F · [MOI] · aku belum pernah belajar kanji sama sekali jadi gk bisa bacanya, terus juga aku cuman bisa baca hiragana sama katakana tapii tau artinya sed…
- 09/07/2026 · – · 1★ · F · [?] · apakah kamu bisa
- 10/07/2026 · bd · 2★ · F · [AU] · The audio quality of the listening is very bad
- 11/07/2026 · jp · 1★ · F · [?] · muốn đúng 100%
- 13/07/2026 · jp · 1★ · F · [BT] · ခန်းဂျီးအရမ်းအားနည်းတယ်
- 14/07/2026 · th · 2★ · F · [KHEN] · Good
- 21/07/2026 · – · 1★ · F · [KHO] · so hardd
- 21/07/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 22/07/2026 · – · 1★ · F · [?] · ငါဘလိုလေ့လာရမလဲ
- 22/07/2026 · mm · 2★ · F · [?] · kanji တွေလိုနေသေးတယ်လို့ထင်တယ်
- 24/07/2026 · – · 1★ · F · [?] · ညံတာ
- 04/08/2026 · mm · 1★ · F · [?] · အလုပ်လုပ်ပုံကိုနားမလည်
- 04/08/2026 · – · 2★ · F · [MOI] · where is the romaji
- 08/08/2026 · id · 1★ · F · [MOI] · Masih blom ngerti
- 11/08/2026 · – · 1★ · F · [UX/MOI] · I don't know how to read kanji
- 21/08/2026 · – · 1★ · F · [BT] · saya ga ngertii harusnya belajar dulu
- 23/08/2026 · id · 2★ · F · [MOI] · belum bisa bahasa Jepang
- 08/09/2026 · jp · 1★ · F · [BT] · saya ingin ingin meningkatkan nilai saya
- 10/09/2026 · – · 2★ · F · [KHO] · its too hard
- 11/09/2026 · mm · 2★ · F · [BT] · まだまだ
- 12/09/2026 · vn · 2★ · F · [?] · bài tôi làm tìm không ra, uổn công nãy h làm
- 13/09/2026 · es · 2★ · P · [KHO] · 题目难度不一致
- 13/09/2026 · jp · 2★ · F · [KHO/BT/KHEN] · the test was so good but my level is not still satisfiying
- 16/09/2026 · jp · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 16/09/2026 · – · 1★ · F · [?] · ဟုကဲ့
- 17/09/2026 · jp · 1★ · P · [KHEN] · 本当にこのアプリ役に立ちました
- 18/09/2026 · – · 1★ · F · [?] · သုံးရတာခက်တယ်ဘယ်လိုသုံးရမလဲမသိဘူး
- 18/09/2026 · jp · 2★ · F · [BT] · ထပ်ပြီးကြိုးစားရန်လိုအပ်
- 18/09/2026 · in · 1★ · F · [DA/KHO/BT/KHEN] · even though i trying my level best score is not increasing
- 19/09/2026 · – · 1★ · F · [?] · Satisfied
- 20/09/2026 · id · 2★ · F · [?] · Saya kurang puas
- 20/09/2026 · fr · 2★ · P · [AU/NOI] · Some recordings are weird (poor quality, artificial voice with weird pronunciations).
- 20/09/2026 · – · 1★ · F · [BT] · ဆက်လက်ကြိုးစားပါအုံးမည်
- 21/09/2026 · tw · 2★ · P · [AU] · 聽解聲音忽大忽小，而且發音不清楚
- 23/09/2026 · jp · 1★ · F · [BT] · အားနည်းနေပါတယ်
- 24/09/2026 · – · 1★ · F · [?] · wkwkkwkwkwkw
- 26/09/2026 · jp · 1★ · F · [?] · ခန်းဂျီးမရ
- 27/09/2026 · – · 1★ · F · [?] · လေ့လာနေတာမပြီးသေးတဲ့အတွက် ဒီအမှတ်လောက်ကိုကျေနပ်ပါတယ် ခန်းဂျီးကလည်း60ဘဲသင်ရသေးတာမို့ ပါ
- 28/09/2026 · pk · 1★ · F · [KHEN] · good
- 29/09/2026 · us · 2★ · P · [AU/KHO/ND] · Reused questions. Sometimes N3 level for N4 test. Recordings have long dead air sometimes. Recordings missing chime sometimes
- 30/09/2026 · id · 2★ · F · [BUG/AU/UX] · cokai ga bisa diputar audionya saya pake pc
- 04/10/2026 · tw · 2★ · F · [DICH/KHO] · 比較難的題目，還要去手機找翻譯很麻煩

**`listen_practice`** (45)

- 04/01/2026 · – · 2★ · F · [?] · sambung belajar ujian bahasa jepang
- 05/01/2026 · vn · 2★ · P · [NOI/DX] · Bài tự thu âm nên không rõ và không giống đi thi
- 20/01/2026 · id · 1★ · F · [?] · untuk belajar lebih detail
- 21/01/2026 · jp · 2★ · P · [AU/KHO/ND/KHEN] · The official ones have bad audio quality. / The ones you provide are N2-level at best, not N1.
- 25/01/2026 · id · 2★ · P · [AU] · suara kurang jelas
- 02/02/2026 · vn · 2★ · P · [DA/ND] · thoại với đáp án không trùng nhau
- 03/02/2026 · jp · 1★ · P · [AU] · Nghe không được
- 06/02/2026 · id · 1★ · F · [AU] · kurang jernih , ada suara yang mengganggu
- 08/02/2026 · id · 1★ · P · [?] · there are many of trouble... idk
- 09/02/2026 · jp · 1★ · P · [?] · Ko tự động chuyển file đc để nghe thụ động
- 10/02/2026 · jp · 2★ · P · [AU] · Bastantes audios donde el sonido no es bueno o las voces están robotizadas.
- 11/03/2026 · jp · 2★ · P · [?] · nhiều câu dè quá
- 16/03/2026 · jp · 2★ · P · [AU] · Âm thanh hơi vọng
- 28/03/2026 · jp · 2★ · P · [AU] · tôi muốn giọng nói trong audio chuẩn như jlpt
- 10/04/2026 · jp · 1★ · P · [BUG] · download errors
- 12/04/2026 · jp · 2★ · P · [AU] · 有些听力声音太小了，听不清
- 19/04/2026 · se · 2★ · P · [DA/DICH] · inconsistent and lacking translations/explanations
- 26/04/2026 · gb · 2★ · P · [AU/ND] · One was quite muffled and they dont all sound like the official recordings
- 13/05/2026 · jp · 2★ · P · [ND/DX] · Please give more jlpt questions
- 13/05/2026 · jp · 2★ · P · [AU] · Phần nghe âm thanh lúc to lúc nhỏ, phải điều chỉnh âm liên tục
- 17/05/2026 · vn · 1★ · P · [AU] · your audio quality sucks
- 21/05/2026 · id · 2★ · F · [AU] · kurang jelas suaranya
- 24/05/2026 · us · 2★ · P · [?] · [nội dung là tên người – đã ẩn]
- 24/05/2026 · cn · 2★ · P · [AU] · 音频质量不好
- 05/06/2026 · vn · 2★ · P · [AU] · âm thanh chất lượng không tốt. dè, khó nghe.
- 27/06/2026 · jp · 2★ · P · [AU/KHO] · 太多雜音，很難得清楚而且還有錯誤出
- 27/06/2026 · cn · 2★ · P · [ND] · 与考题模式略有出入
- 29/06/2026 · gb · 1★ · P · [DA] · there are no answer ecplanations
- 04/07/2026 · kr · 2★ · P · [AU] · 음질이 나쁘고 발음도 부정확한데다 소리가 작은 여성분목소리가 좀 거슬리네요 발음이 부정확한것은 둘째치고 전체적으로 음량 좀 고르게 맞춰주세요
- 14/07/2026 · es · 2★ · P · [?] · Algunos se escuchaba falta y otro estaba mal leído.
- 21/07/2026 · jp · 1★ · P · [DA/GIA] · 答案解析有跟沒有一樣 可以解析詳細一點嗎 花了錢買永久方案品質還這麼差
- 04/08/2026 · jp · 2★ · P · [BUG/AU] · audio banyak yang tidak bisa diputar
- 11/08/2026 · jp · 2★ · P · [AU] · 语速不稳定）有的快ˋ有的龦慢
- 17/08/2026 · my · 2★ · P · [AU] · hard to listen to
- 18/08/2026 · jp · 1★ · P · [ND] · Đề như AI gen vậy. không có cảm giác thật
- 06/09/2026 · tw · 2★ · P · [AU/DA] · 有一題沒有唸完，而且完全沒有任何的說明和詳解。
- 08/09/2026 · id · 2★ · P · [?] · Terlalu cepat bicaranya
- 11/09/2026 · tw · 2★ · P · [AU/KHEN] · 有些聽力的題目雜音很 聲音很小 影響聽力的測驗 謝謝
- 11/09/2026 · tw · 2★ · P · [AU/DA] · 很多答案的文字檔是錯的，有些音檔有很長一段空白
- 11/09/2026 · – · 1★ · F · [AU] · 음질 안 좋음
- 16/09/2026 · tw · 2★ · P · [AU] · 聽不清楚
- 21/09/2026 · id · 2★ · P · [DICH] · terjemahannya kurang
- 23/09/2026 · jp · 1★ · P · [AU/ND] · Mình chọn trình đôn N1 nhưng có vẻ đề nghe không giống với đề thực tế. Âm thanh thì khá tệ
- 23/09/2026 · tw · 1★ · P · [BUG/AU/DA] · 答案显示不出来，还有就是音讯会卡
- 27/09/2026 · jp · 2★ · P · [DX] · Let me choose

**`roadmap`** (26)

- 27/01/2026 · id · 1★ · P · [?] · yyyyyyyyy
- 11/02/2026 · jp · 1★ · P · [DA/DICH/KHEN] · Nghĩa khi ấn trực tiếp vào từ và ở phần giải thích ko khớp nhau nhiều
- 11/02/2026 · tw · 1★ · P · [?] · 不能跳級
- 20/02/2026 · tw · 1★ · F · [QC] · 廣告太多了
- 09/04/2026 · us · 1★ · F · [BUG/DA/QC] · I can't get past some of the ads to review my answers so the test questions were a complete waste of time.
- 09/04/2026 · jp · 2★ · P · [?] · Chỉ ngữ pháp chưa rõ ràn
- 23/04/2026 · jp · 2★ · P · [?] · [nội dung là tên người – đã ẩn]
- 26/04/2026 · kr · 2★ · P · [AU/KHO/ND] · 같은문제가 많이 반복되고 / 레벨이 너무 쉬운거같아요 / 청해테스트 음질이 너무 안좋아요
- 28/05/2026 · id · 2★ · P · [BUG] · sometimes error and didnt detect the progress
- 31/05/2026 · id · 1★ · P · [AU] · the listening test audio sounds dim, i cant clearly listen to it.
- 14/06/2026 · tw · 2★ · P · [?] · UX很奇怪
- 15/06/2026 · hk · 2★ · P · [?] · 路線圖不能看錯了那題
- 16/06/2026 · tw · 2★ · P · [ND] · 重複有點多
- 20/06/2026 · jp · 1★ · F · [?] · N3ကိုအောင်ချင်ပါတယ်၁၂လပိုင်းဖြေမှာပါဘလိုစာလုပ်ရမလဲလုပါရမဲ့ပံုစံပြောပြပေးလို့ရလား
- 22/06/2026 · jp · 2★ · P · [?] · ဘယ်လိုလုပ်ပေးနေတယ်ဆိုတာမမြင်ဘူးနားလည်မလွယ်ဘူး
- 26/06/2026 · – · 1★ · F · [MOI/DX/KHEN] · Von Anfang an wäre cool. Wenn ich gar nichts kann bringt es nichts nur Sätze zu sehen.
- 04/07/2026 · mx · 2★ · P · [DA] · doesn't understand a shot about score and tests.
- 14/07/2026 · tw · 2★ · P · [BUG/DA/UX/DX] · 手機app的介面非常不直觀！而且路線學習無法回顧之前的練習詳解，很困擾！手機版和電腦板的計時方式也不一樣，希望手機版可以改進
- 16/07/2026 · jp · 2★ · P · [BUG] · app lỗi nhiều quá
- 17/07/2026 · jp · 1★ · P · [UX] · phanb web chua hoan thien lo trinh bi nguoc
- 20/07/2026 · jp · 1★ · P · [DA] · I have no clue what I am doing, since no clear explanation is given. Also no adequate explanation on mistakes and how it all contributes to…
- 30/07/2026 · id · 1★ · P · [?] · sampah lu migii jelasin nya yang lebhi dalam guguk
- 20/08/2026 · my · 2★ · P · [UX] · UI design can do better
- 01/09/2026 · – · 1★ · F · [?] · 我的文法呢
- 03/09/2026 · jp · 1★ · P · [ND] · nhìn thì rất nhiều bài tập để ôn tập nhưng mà thực tế không có nhiều như thế, mình đã gặp rất nhiều câu lặp đi lặp lại
- 29/09/2026 · jp · 2★ · P · [DX/KHEN] · Nên viết từ vựng có kèm cả chữ hán để dễ học thuộc hơn

**`theory`** (22)

- 22/02/2026 · id · 1★ · F · [DA] · why we can't see our result answer per question?
- 27/02/2026 · np · 2★ · F · [DX] · add hiraganw on sentence to read sentence easily
- 27/02/2026 · id · 1★ · F · [KHEN] · sangat membantu
- 11/03/2026 · my · 2★ · F · [DX] · noted can't be edited? please make it better
- 13/04/2026 · bd · 1★ · F · [KHEN] · GOOD
- 04/05/2026 · vn · 2★ · F · [KHEN] · good
- 05/05/2026 · in · 1★ · P · [GIA] · there are no grammar lessons, which is the most important aspect. pre subscription it claimed to provide grammar lesson but after subscribin…
- 10/05/2026 · id · 1★ · F · [BT] · belajar dulu
- 15/05/2026 · id · 1★ · P · [TK/GIA/UX] · i buy jft package but it very limited, and doesnt exist on web version
- 29/05/2026 · jp · 1★ · F · [?] · woww
- 15/06/2026 · jp · 2★ · P · [ND] · Còn sơ sài
- 25/06/2026 · tw · 1★ · F · [ND/GIA] · 免費版本內容太少了
- 03/07/2026 · id · 1★ · F · [BT] · kurang menguasai kanji dan kotoba
- 23/07/2026 · vn · 2★ · P · [DA/KHEN] · bài kiểm tra kanji rất là vô tri. Ví dụ bài 1 N5, 学　là rút gọn của từ ... [kanji gì đó], các câu sau thì bưng nguyên đoạn giải thích hán tự…
- 07/08/2026 · vn · 1★ · F · [?] · định nghĩa viết lung tung
- 26/08/2026 · ph · 1★ · P · [?] · Vocabulary quiz but they're all in Kanji???
- 29/08/2026 · id · 2★ · F · [KHEN] · SERU BERMANFAAT UNTUK NGISI LUANG KOSONG
- 31/08/2026 · – · 1★ · F · [DA/DICH] · penjelasan berbahasa Inggris
- 31/08/2026 · jp · 1★ · P · [?] · phần lý thuyết có vấn đề
- 07/09/2026 · jp · 1★ · P · [KHEN] · cảm giác không hiệu quả lắm
- 13/09/2026 · us · 2★ · P · [UX] · App is hard to use and always requires updates
- 06/10/2026 · vn · 2★ · P · [?] · khong hieu cach su dung trang

**`takenote`** (12)

- 11/01/2026 · – · 1★ · F · [?] · mau belajar bahasa jepang
- 20/01/2026 · – · 1★ · F · [KHO/MOI] · susah bgt soalnya baru pertama ksli
- 10/03/2026 · – · 1★ · F · [?] · apakabar kamu
- 22/03/2026 · jp · 2★ · P · [QC] · Nhấn giữ để tra từ vựng gì mà ra lung tung hoài vậy ad?
- 25/03/2026 · kr · 2★ · F · [?] · 너무 쓰기아려움머탙
- 30/03/2026 · jp · 1★ · P · [UX] · ko dùng dc bút cảm ứng để ghi chú nhanh hơn
- 02/05/2026 · – · 1★ · F · [KHEN] · aplikasinya sngat membatu skli / pokoknya Kren deh
- 11/05/2026 · jp · 2★ · P · [UX] · didn't know it exists and don't know how to use.
- 24/05/2026 · th · 1★ · F · [KHO] · ใช้ยากบันทึกไม่ได้
- 03/06/2026 · jp · 2★ · P · [BUG] · 一直跳來跳去 當機
- 28/09/2026 · jp · 2★ · P · [?] · 没有语音和联想功能
- 04/10/2026 · tw · 2★ · P · [UX/DX] · 希望可以用觸控筆寫字+可以即時查看題目說明

**`pdf`** (5)

- 19/05/2026 · – · 1★ · F · [?] · [nội dung là tên người – đã ẩn]
- 27/06/2026 · – · 1★ · F · [?] · အောင်မှတ်ရနိုင်လဲလုပ်ပေးပါ
- 27/06/2026 · id · 2★ · P · [BUG/KHO/UX/KHEN] · Soal PDF maupun Unduhan soal Ujian JLPT sulit dibuka. Saya kebingungan mencari bagaimana jalan keluarnya. Butuh waktu lama untuk di b. Mohon…
- 29/06/2026 · – · 1★ · F · [?] · fhxrudryss53r45
- 08/07/2026 · jp · 1★ · F · [?] · Bljt


---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-tong-quan-converted.md]] — CSAT tổng quan theo sản phẩm
- [[reports/yearly/2026-product-csat-vs-store-review-migii-jlpt-topik-hsk.md]] — So sánh CSAT in-app và review store 2026
- [[Data_review_2026/01-Product/JLPT/2026-10-07-jlpt-t1-t9-bao-cao.md]] — Báo cáo tổng kết Migii JLPT T1–T9/2026
- [[data/05-customer-feedback.md]] — Phản hồi khách hàng
