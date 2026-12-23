# Tìm kiếm JLPT trên Google so với số thí sinh: tương quan theo quốc gia và hành vi theo quốc tịch tại Nhật Bản

> Ngày lập: 2026-10-07 · Role: product / marketing (Migii JLPT)
> Bản trực quan: https://claude.ai/artifact/XShJ7i7nGzKor3wPY3PN4s
> Đầu vào: (1) [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]] (Google Trends 9 nước, 10/2021–9/2026); (2) báo cáo "JLPT toàn cầu 2016–2025: quy mô, Top 10 địa bàn và chân dung thí sinh" (https://claude.ai/artifact/9xAFWZzwkZXGEYkdo5t5y5); (3) báo cáo "Thống kê thí sinh JLPT 2020–2025 & hồ sơ thí sinh nước ngoài tại Nhật Bản" (https://claude.ai/artifact/VPav7VALjfcBZhgQRdRFfT); (4) dữ liệu Google Trends mới kéo ngày 2026-10-07, chỉ trong Nhật Bản, theo ngôn ngữ truy vấn: `Data_review_2026/03-Thi-truong/google-trends/2026-10-gt-japan-jlpt-by-language-stage.json`; (5) lịch thi tại Nhật của JEES; (6) bổ sung cho mục 4–5: Google Trends theo tháng 1/2021–9/2026 tại VN, TW, JP, ID, kéo ngày 2026-10-07 (`Data_review_2026/03-Thi-truong/google-trends/2026-10-gt-jlpt-diaspora-moat-vn-tw-jp-id.json`), cùng số liệu chính thức của ISA, DOLAB, Japan Foundation (JFT-Basic, khảo sát người học 2024) và JLPT theo nước.

## Kết luận chính

1. **Người dùng tìm kiếm nhiều nhất khi có kết quả thi, không phải vào tháng thi.** Ở cả 9 nước, tháng 8 (có kết quả kỳ tháng 7) là tháng cao điểm, chỉ số mùa vụ từ 1,3 (Hàn Quốc) đến 2,8 (Myanmar). Tháng 1 (có kết quả kỳ tháng 12) đứng thứ hai. Tháng 7 và tháng 12, tức tháng diễn ra kỳ thi, chỉ ở mức trung bình hoặc thấp.
2. **Tìm kiếm tăng cùng chiều với số thí sinh.** Tốc độ tăng 2022→2025 của tìm kiếm và của lượt dự thi tương quan r = 0,81 trên 8 địa bàn. Tuy nhiên tìm kiếm chỉ dự báo được hướng đi, không dự báo được quy mô. Việt Nam và Đài Loan lệch nhiều nhất: tìm kiếm tăng 81% và 30%, trong khi lượt dự thi chỉ tăng 16% và giảm 4%.
3. **Mức dao động theo mùa phản ánh mục đích thi.** Ở các thị trường thi N4–N5 để đi làm, tìm kiếm dồn vào vài tháng: tháng cao nhất gấp khoảng 10 lần tháng thấp nhất ở Myanmar và Nepal. Ở Hàn Quốc, nơi phần lớn thi N3–N1 để làm đẹp hồ sơ, tìm kiếm trải khá đều quanh năm (chênh 2,2 lần) và có tới 30% người đăng ký không đi thi.
4. **Tại Nhật, mỗi nhóm quốc tịch tìm kiếm mạnh ở một giai đoạn khác nhau.** Người Việt tìm đề thi nhiều nhất (50% lượng tìm kiếm của nhóm). Nhóm dùng tiếng Anh (Nepal, Myanmar, Sri Lanka, Philippines, Bangladesh) tìm cách đăng ký và kết quả (81%). Người Indonesia luyện đề dồn dập 1–2 tuần trước ngày thi. Người Trung Quốc gần như chỉ tra đáp án và điểm trên Google (94%).
5. **Tháng 8/2026, việc đăng ký thi tại Nhật đã thành cuộc đua giành chỗ.** Tuần 23–29/8/2026, lượng tìm kiếm "JLPT" tại Nhật cao nhất 5 năm, gấp 2,1 lần cùng kỳ 2025. Riêng "jlpt registration" tăng 4,3 lần. JEES mở đăng ký ngày 24/8, công bố kết quả kỳ tháng 7 ngày 27/8, rồi đóng N1–N2 lúc 12:00 ngày 31/8 và phải mở lại đợt bổ sung cho N3 tại Tokyo và Osaka. Người trượt kỳ tháng 7 chỉ có khoảng 4 ngày để đăng ký lại.
6. **Nghịch lý Việt Nam/Đài Loan chủ yếu là lỗi đo, không phải người học bỏ JLPT (mục 4).** Mỗi thí sinh tìm kiếm nhiều hơn: tại VN, "kết quả jlpt" tăng 75% trong khi lượt dự thi chỉ +16%; tại TW, từ khóa tra điểm đi ngang. Không có kỳ thi nào thay JLPT trong 2022–2025 (JFT-Basic mới có ở VN từ 6/2025). Nhu cầu JLPT của người Việt vẫn tăng mạnh, nhưng phần tăng nằm ở **người Việt đã sống tại Nhật** (~165 nghìn lượt/năm, gần gấp 3 lượng thi tại VN). Vì vậy tệp diaspora nên đầu tư qua thị trường JP, không qua UA tại VN.
7. **Moat của Migii tại Nhật đã hình thành năm 2025, nhưng năm 2026 đang mòn tương đối (mục 5).** Brand Migii trên Google tăng 15 lần năm 2025. Sang 9T/2026, brand chỉ còn +16–21%, chậm hơn category (+19–29%), trong khi Bunpro +70% và Todaii +143%. Bunpro chiếm 78% tìm kiếm brand (Migii + Bunpro), sát ngưỡng cảnh báo 80%. Tại Indonesia, Bunpro đã vượt Migii từ Q2/2026.

---

## 1. Tìm kiếm và thời điểm thi theo quốc gia

### 1.1 Lịch tìm kiếm bám theo ngày có kết quả và mùa đăng ký

Chỉ số mùa vụ cho từng tháng: trung bình của tháng đó chia cho trung bình cả năm, tính trên 5 năm 10/2021–9/2026, dữ liệu topic JLPT. 1,0 là mức trung bình.

| Nước | Th1 | Th2 | Th3 | Th4 | Th5 | Th6 | **Th7 (thi)** | **Th8** | Th9 | Th10 | Th11 | **Th12 (thi)** | Đỉnh/đáy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Myanmar | 1,06 | 1,53 | **2,07** | 0,28 | 0,71 | 0,95 | 0,63 | **2,84** | 0,39 | 0,53 | 0,74 | 0,28 | 10,1 |
| Nepal | 0,97 | 0,55 | **2,24** | 0,50 | 0,52 | 0,92 | 0,88 | **2,34** | 1,65 | 0,22 | 0,68 | 0,53 | 10,6 |
| Thái Lan | 1,14 | 0,64 | 1,44 | 0,56 | 0,60 | 1,45 | 1,13 | **2,29** | 0,54 | 0,43 | 1,17 | 0,63 | 5,3 |
| Indonesia | 1,00 | 0,76 | 1,40 | 0,88 | 0,63 | 1,13 | 0,95 | **2,22** | 0,97 | 0,54 | 0,88 | 0,64 | 4,1 |
| Nhật Bản | **1,51** | 0,66 | 1,10 | 0,89 | 0,57 | 1,10 | 0,85 | **2,15** | 1,07 | 0,52 | 0,95 | 0,62 | 4,1 |
| Đài Loan | **1,53** | 0,69 | 1,23 | 0,84 | 0,56 | 1,17 | 0,89 | **1,87** | 0,93 | 0,52 | 1,05 | 0,73 | 3,6 |
| Việt Nam | 1,16 | 0,66 | 0,96 | 0,62 | 0,72 | 1,44 | 1,18 | **1,95** | 0,70 | 0,65 | 1,22 | 0,73 | 3,1 |
| Philippines | 1,19 | 0,92 | 1,04 | 0,81 | 0,74 | 1,19 | 1,13 | **1,63** | 1,10 | 0,69 | 0,87 | 0,69 | 2,4 |
| Hàn Quốc | 1,09 | 0,71 | 0,97 | 1,05 | 0,69 | 1,21 | 1,10 | **1,30** | 1,17 | 0,59 | 1,12 | 1,00 | 2,2 |

Đọc bảng:
- **Có ba đỉnh lặp lại mỗi năm**, theo thứ tự: tháng 8 (kết quả kỳ tháng 7), tháng 1 (kết quả kỳ tháng 12), tháng 3 (mùa đăng ký kỳ tháng 7). Hai đỉnh phụ rơi vào tháng 6 và tháng 11, tức các tuần ngay trước ngày thi. Kỳ thi diễn ra vào Chủ nhật đầu tháng 7 và tháng 12, nên lượng tìm kiếm lúc ôn thi nằm ở tháng trước đó.
- **Myanmar và Nepal tìm kiếm mạnh nhất vào mùa đăng ký** (tháng 2–3 và tháng 9), rồi gần như ngừng hẳn sau khi đóng đăng ký (Myanmar tháng 4 và tháng 12 chỉ 0,28). Điều này khớp với dữ liệu thí sinh: Myanmar đạt đỉnh 176.406 lượt năm 2023, thi N4–N5 để sang Nhật, và suất thi luôn thiếu. Ở những thị trường này, đăng ký được mới là mối lo lớn nhất.
- **Nhật Bản và Đài Loan có đỉnh tháng 1 cao bất thường** (khoảng 1,5). Tại Nhật, kỳ tháng 12 lớn hơn kỳ tháng 7: 447.285 so với khoảng 351.770 lượt đăng ký năm 2025, nên kết quả tháng 1 ảnh hưởng tới nhiều người hơn.
- **Hàn Quốc có mùa vụ yếu nhất.** Điều này khớp với chân dung thí sinh: học sinh, sinh viên ở Seoul, thi N3–N1 với tỷ trọng gần ngang nhau, chỉ 69,8% người đăng ký thực sự đi thi. Đây là nhu cầu học thường xuyên, không gắn với một mốc cụ thể.

### 1.2 Tìm kiếm tăng cùng chiều số thí sinh nhưng không cùng tốc độ

Bảng dưới lấy năm 2022 làm mốc (= 1,00). Tìm kiếm là trung bình chỉ số Google Trends theo năm dương lịch; thí sinh là lượt dự thi JLPT tại địa bàn đó.

| Địa bàn | Tìm kiếm 2023 | 2024 | 2025 | Thí sinh 2023 | 2024 | 2025 | Nhận xét |
|---|---|---|---|---|---|---|---|
| Myanmar | 3,95 | 3,97 | **2,77** | 3,05 | 2,68 | 2,53 | Tìm kiếm giảm 30% năm 2025, sớm hơn mức giảm của thí sinh (−5,8% năm 2025, −4,6% hồ sơ kỳ 7/2026) |
| Indonesia | 1,16 | 1,64 | 2,25 | 1,45 | 2,07 | 2,40 | Cùng chiều |
| Hàn Quốc | 1,06 | 1,43 | 2,04 | 1,27 | 1,76 | 2,07 | Cùng chiều, gần như trùng nhau |
| Nhật Bản | 1,18 | 1,59 | 1,85 | 1,31 | 1,81 | 2,19 | Cùng chiều; thí sinh tăng nhanh hơn tìm kiếm |
| Philippines | 1,50 | 1,39 | 1,46 | 2,08 | 2,21 | 1,77 | Cùng chiều, biến động nhiều |
| Thái Lan | 1,17 | 1,33 | 1,54 | 1,26 | 1,27 | 1,34 | Tìm kiếm tăng nhanh hơn |
| Việt Nam | 1,26 | 1,50 | **1,81** | 1,05 | 1,10 | **1,16** | Lệch nhiều: tìm kiếm tăng mạnh, thí sinh gần như đứng yên |
| Đài Loan | 0,98 | 1,05 | **1,30** | 1,03 | 1,00 | **0,96** | Lệch: tìm kiếm tăng, thí sinh giảm |

- Hệ số tương quan giữa mức tăng tìm kiếm và mức tăng thí sinh 2022→2025 là **r = 0,81** (8 địa bàn, mẫu nhỏ). Tìm kiếm cho biết đúng hướng của thị trường ở 6/8 địa bàn.
- **Myanmar:** tìm kiếm giảm trước số thí sinh khoảng 1 năm, nên có thể dùng làm tín hiệu cảnh báo sớm khi một thị trường bắt đầu chững lại.
- **Việt Nam và Đài Loan:** nhu cầu tìm hiểu tiếng Nhật tăng nhưng không chuyển thành lượt thi JLPT tại chỗ. Có ba cách giải thích (đã kiểm chứng ở mục 4: chủ yếu là lỗi đo, kèm theo việc nhu cầu của người Việt dịch chuyển sang Nhật): (a) người học chuyển sang JFT-Basic, NAT-TEST hoặc đi Nhật rồi mới thi; (b) chỉ số Google Trends là tỷ trọng trong tổng tìm kiếm, nên khi tổng tìm kiếm thay đổi thì chỉ số cũng dịch chuyển; (c) báo cáo thí sinh ghi Việt Nam thấp hơn năm 2019 là 23,1% do đồng yên yếu và xu hướng chuyển sang Đức, Đài Loan, Hàn Quốc. Tức là có nhiều người tìm hiểu hơn nhưng ít người quyết định thi hơn.
- **Không so sánh được quy mô tuyệt đối giữa các nước.** Mỗi 10.000 thí sinh, Myanmar có chỉ số 0,84 còn Nhật Bản chỉ 0,016. Lý do là Google Trends đo tỷ trọng trong tổng tìm kiếm của từng nước, và tổng tìm kiếm ở Nhật lớn hơn rất nhiều.

### 1.3 Người tìm kiếm thường thấp hơn người đi thi khoảng một cấp

| Địa bàn | Cấp được tìm nhiều nhất (Google Trends, 12 tháng gần nhất) | Cấp có nhiều thí sinh nhất (2025) |
|---|---|---|
| Philippines | N5 58% | N4 44,5% |
| Thái Lan | N5 39% | N4 28,9% |
| Indonesia | N4 = N5 34% | N4 40,2% |
| Việt Nam | N3 26% | N3 30,1% |
| Đài Loan | N3 25% | N3 23,7% |
| Hàn Quốc | N2 = N3 27% | N3 30,0% |
| Nhật Bản | N2 28% | N3 34,8% |

Ở các thị trường sơ cấp, nhiều người tìm N5 nhưng nhiều người thi N4. Google ghi nhận người học từ khi mới bắt đầu, sớm hơn thời điểm họ đăng ký thi. Vì vậy dữ liệu tìm kiếm phù hợp để đo phễu người học, còn dữ liệu thí sinh phù hợp để đo phễu người đi thi.

---

## 2. Nhật Bản: hành vi tìm kiếm của từng nhóm quốc tịch qua các giai đoạn kỳ thi

### 2.1 Cách đo

JLPT không công bố quốc tịch của thí sinh thi tại Nhật. Vì vậy báo cáo lấy **ngôn ngữ của truy vấn trên Google trong Nhật Bản** làm đại diện cho quốc tịch. Dữ liệu theo tuần từ 1/2023 đến 10/2026, theo ngày quanh từng mốc của kỳ thi; tỷ trọng thí sinh lấy từ ước tính của báo cáo thứ ba.

| Ngôn ngữ truy vấn | Nhóm quốc tịch đại diện | Tỷ trọng thí sinh tại Nhật (ước tính, 2025) | Độ tin cậy của cách đo |
|---|---|---|---|
| Tiếng Việt | Việt Nam | ~22,7% (~181.000 lượt) | Cao, vì chữ có dấu chỉ người Việt dùng |
| Tiếng Anh | Nepal 14,4%, Myanmar 8,5%, Philippines 4,8%, Sri Lanka 2,7%, Bangladesh 1,4% và người phương Tây | ~32% | Trung bình, vì đây là nhiều quốc tịch gộp lại. Truy vấn bằng chữ Miến Điện hay Nepal gần như bằng 0, nên các nhóm này tìm bằng tiếng Anh |
| Tiếng Indonesia | Indonesia | ~9,1% | Cao |
| Tiếng Trung giản thể | Trung Quốc | ~20,8% | Thấp, vì người Trung Quốc chủ yếu dùng Baidu, Xiaohongshu, WeChat và đọc được chữ Hán tiếng Nhật |
| Tiếng Nhật | Không dùng được | — | Lẫn người Nhật bản xứ: "日本語能力試験 解答" và "過去問" đạt đỉnh cuối tháng 10, trùng kỳ thi năng lực giáo viên tiếng Nhật (日本語教育能力検定試験), không phải JLPT |

Ngoài ra, ở Nhật, truy vấn "JLPT" bằng chữ Latin cao gấp 6 lần "日本語能力試験". Như vậy phần lớn tìm kiếm về kỳ thi đến từ người nước ngoài. "jft basic" và "nat test" gần như bằng 0 khi đặt cạnh "jlpt": trong Nhật, JLPT gần như là kỳ thi duy nhất người nước ngoài quan tâm.

### 2.2 Mỗi nhóm tập trung vào giai đoạn nào

Tỷ trọng lượng tìm kiếm của mỗi nhóm ở từng giai đoạn, cộng dồn 1/2023–10/2026 và so sánh trong cùng một ngôn ngữ.

| Nhóm | Đăng ký | Ôn tập, tìm đề | Đáp án ngày thi | Kết quả | Chứng chỉ | Đặc trưng |
|---|---|---|---|---|---|---|
| Việt Nam | 22% | **50%** | 9% | 19% | 0% | Tìm đề nhiều nhất |
| Nhóm tiếng Anh (Nam Á, Myanmar, Philippines) | **37%** | 12% | 6% | **44%** | 1% | Lo thủ tục và kết quả |
| Indonesia | 17% | **52%** | 1% | 26% | **4%** | Luyện đề dồn trước kỳ thi, cần giấy chứng nhận |
| Trung Quốc | 2% | 4% | 16% | **78%** | 1% | Trên Google chỉ tra đáp án và điểm |

Từ khóa đại diện: đăng ký = "đăng ký thi jlpt" / "jlpt registration" / "pendaftaran jlpt" / "日语能力考试 报名"; ôn tập = "đề thi jlpt" / "jlpt practice test" / "soal jlpt" / "jlpt 真题"; đáp án = "đáp án jlpt" / "jlpt answer" / "kunci jawaban jlpt" / "jlpt 答案"; kết quả = "kết quả jlpt" / "jlpt result" / "hasil jlpt" / "jlpt 成绩"; chứng chỉ = "chứng chỉ" / "certificate" / "sertifikat" / "证书".

Mức tìm kiếm trên mỗi 1% thí sinh, so sánh giữa các ngôn ngữ trong cùng một giai đoạn (chỉ để tham khảo, vì mỗi ngôn ngữ dùng cụm từ khác nhau):

| Giai đoạn | Việt Nam | Nhóm tiếng Anh | Indonesia | Trung Quốc |
|---|---|---|---|---|
| Đăng ký | 13 | **24** | 4 | 0,1 |
| Ôn tập, tìm đề | **195** | 50 | 96 | 2 |
| Đáp án | **33** | 25 | 1 | 7 |
| Kết quả | 9 | **24** | 6 | 5 |

Mỗi người Việt thi tại Nhật tìm đề nhiều gấp khoảng 4 lần người thuộc nhóm tiếng Anh. Ngược lại, nhóm tiếng Anh tìm cách đăng ký nhiều gấp khoảng 2 lần người Việt.

### 2.3 Cấp độ mỗi nhóm hướng tới

Tỷ trọng tìm kiếm ngữ pháp hoặc đề theo cấp, trong Nhật, 1/2023–10/2026:

| Nhóm (truy vấn) | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|
| Việt Nam ("ngữ pháp nX") | 1% | 26% | **62%** | 10% | 1% |
| Nhóm tiếng Anh ("nX grammar") | 4% | **41%** | **46%** | 6% | 2% |
| Indonesia ("soal jlpt nX") | 8% | 1% | **53%** | **38%** | 0% |
| Chữ Nhật, gồm người đọc được chữ Hán ("NX 文法") | 21% | **45%** | 33% | 1% | 1% |
| *Thí sinh tại Nhật 2025 (để đối chiếu)* | *14,4%* | *28,7%* | *34,1%* | *~21,5%* | *1,3%* |

- **Người Việt tập trung vào N3.** Tìm kiếm "ngữ pháp n3" trải đều quanh năm (chỉ số tháng chỉ dao động 0,8–1,3), cho thấy họ học liên tục chứ không chỉ học dồn trước kỳ thi. Điều này khớp với việc nhóm lao động kỹ năng đặc định (Tokutei Ginou 1) và thực tập sinh cần N3 để chuyển lên kỹ năng đặc định số 2 (Tokutei Ginou 2) từ 4/2027.
- **Nhóm tiếng Anh phân đều giữa N2 và N3**, đúng với nhóm du học sinh trường tiếng và đại học hoặc senmon người Nepal, Myanmar, Sri Lanka đang chuẩn bị đi làm. Riêng "n4 grammar" chỉ được tìm dồn vào tháng 6 và tháng 11 (chỉ số khoảng 4), nghĩa là người thi N4 nhóm này học dồn ngay trước kỳ thi.
- **Người Indonesia thi N3–N4.** Tìm kiếm gần như bằng 0 ngoài tháng 6 và tháng 11 (chỉ số tới 5,3), tức họ chỉ luyện đề khi kỳ thi đến gần.
- **Truy vấn bằng chữ Nhật nghiêng về N2–N1**, phù hợp với người Trung Quốc, Đài Loan, Hàn Quốc đọc được chữ Hán (thuộc nhóm du học sinh và người đi làm chuyên môn).
- **N4 có ít tìm kiếm trên Google so với số thí sinh** (21,5% thí sinh nhưng chỉ 1–10% tìm kiếm). Nhóm thi N4 (thực tập sinh, lao động mới sang) có thể học qua YouTube, Facebook, TikTok hoặc qua trường và công ty. Đây là điểm cần kiểm chứng trước khi quyết định kênh tiếp cận.

### 2.4 Hành vi theo từng giai đoạn của một kỳ thi (lịch kỳ thi 2026 tại Nhật)

| Giai đoạn | Mốc (JEES) | Việt Nam | Nhóm tiếng Anh | Indonesia | Trung Quốc |
|---|---|---|---|---|---|
| **1. Trước đăng ký** | 2 tuần trước khi mở đăng ký | Ít tìm | **Tìm từ sớm**: "jlpt registration" xuất hiện từ ngày 3/3 và 12/3, tăng mạnh ngày 16/3, trước ngày mở | Ít tìm | Không có |
| **2. Đăng ký** | 17/3–7/4 (kỳ 7) · 24/8–3/9 (kỳ 12, N1–N2 hết chỗ ngày 31/8) | Tìm dồn **đúng ngày mở** (17/3) và giữa đợt (27/3) | Tìm đều suốt đợt, tăng vọt **trước hạn chót** (6/4), có ý định đăng ký sát hạn | Tìm vào tháng 3 và tháng 8, tăng từ năm 2025 | Chỉ tìm vào ngày mở |
| **3. Ôn thi** | Tháng 5–6 · tháng 10–11 | "ngữ pháp n3" đều quanh năm; "đề thi jlpt" tăng dần tới ngày thi | "practice test" và "n4 grammar" tăng mạnh trong 2–3 tuần cuối | **Luyện đề dồn dập** 1–2 tuần trước thi ("soal jlpt" đạt đỉnh các tuần 22–29/6 và 9–30/11) | Hầu như không tìm trên Google |
| **4. Phiếu dự thi** | Gửi trước 19/6 · đầu tháng 11 | — | — | **"sertifikat jlpt" có đỉnh đầu tháng 6** (cần giấy chứng nhận cũ để nộp hồ sơ hoặc gia hạn visa) | — |
| **5. Ngày thi** | 5/7 · 6/12 | **"đề thi" và "đáp án" đạt đỉnh trong ngày**, để tự chấm điểm | "jlpt answer" đạt đỉnh trong ngày, kéo sang 1–2 ngày sau | Hầu như không tra đáp án | "jlpt 答案" kéo **sang ngày hôm sau**, theo nhịp các trang Trung Quốc đăng đáp án |
| **6. Chờ kết quả** | Tháng 7–8 · tháng 12–1 | Gần như không tìm | Tìm "jlpt result date" | — | — |
| **7. Ngày có kết quả** | Cuối tháng 8 · cuối tháng 1 (2025–2026: đỉnh tìm kiếm ngày 24–25/8 và 29–30/1) | Tìm dồn trong 2 ngày; **tháng 1 mạnh hơn tháng 8** (chỉ số 5,6 so với 3,2) | Tìm dồn trong 2 ngày, hai kỳ ngang nhau (5,1 và 4,7) | Tháng 1 mạnh hơn (5,5 so với 3,1) | Tìm dồn trong 2 ngày, tháng 1 mạnh hơn (6,0 so với 5,0) |
| **8. Đăng ký lại ngay sau kết quả** | Kết quả kỳ 7 (27/8) ra sau khi đăng ký kỳ 12 đã mở (24/8) | "đăng ký thi jlpt" tuần 23/8/2026 cao gấp 1,8 lần năm 2025 | "jlpt registration" **cao gấp 4,3 lần** | "pendaftaran jlpt" cao gấp 1,6 lần | — |

Hai điểm có tác động trực tiếp tới thời điểm can thiệp:
- **Tại Nhật, kết quả kỳ tháng 7 ra sau khi đăng ký kỳ tháng 12 đã mở.** Ai muốn thi lại ngay phải đăng ký trong khoảng 4 ngày. Năm 2026, N1–N2 đóng sau 7 ngày, còn N3 tại Tokyo và Osaka phải mở thêm đợt bổ sung. Giai đoạn kết quả và giai đoạn đăng ký vì thế trùng nhau thành một khoảnh khắc ngắn.
- **Tháng 1 ít cạnh tranh nhưng lượng tìm kiếm cao** với cả người Việt, người Indonesia và người Trung Quốc (kỳ tháng 12 tại Nhật lớn hơn kỳ tháng 7). Người trượt kỳ tháng 12 còn khoảng 7 tuần trước khi đăng ký kỳ tháng 7 mở vào giữa tháng 3, đủ thời gian để đưa họ vào một lộ trình học mới.

### 2.5 Tóm tắt từng nhóm

- **Việt Nam (~22,7%), lấy N3 để đi làm và học liên tục:** học quanh năm, săn đề trước và trong ngày thi, chấm điểm ngay sau khi thi, đăng ký đúng ngày mở. Nhóm này phù hợp với một lộ trình N3 dài hạn kèm đề thi và đáp án ngay trong ngày thi.
- **Nhóm tiếng Anh (~32%, chủ yếu Nepal và Myanmar), lo thủ tục và kết quả:** tìm cách đăng ký từ trước khi mở, tìm tiếp tới sát hạn chót; tra ngày có kết quả; với N4 thì học dồn 2–3 tuần cuối. Họ cần thông tin rõ ràng về lịch, thủ tục và chỗ thi trống, bằng tiếng Anh.
- **Indonesia (~9,1%), thi N3–N4 và học dồn sát ngày thi:** tìm kiếm gần như chỉ xuất hiện trước ngày thi; quan tâm đến giấy chứng nhận vì cần cho hồ sơ visa kỹ năng đặc định. Nhóm này phù hợp với gói luyện đề cấp tốc 2–4 tuần.
- **Trung Quốc (~20,8%), thi N2–N1 và ít dấu vết trên Google:** chỉ tra đáp án và điểm; ôn tập qua kênh của Trung Quốc và tài liệu tiếng Nhật. Google Trends không đại diện được cho nhóm này.

---

## 3. Hàm ý cho Migii JLPT

Các hàm ý dưới đây khớp với [[STRATEGY_4M_2026-2028]]: JLPT là Cash Cow cần bảo vệ (Protect); thị trường Nhật nhận 23% ngân sách marketing theo hướng giữ nhóm người nước ngoài (Protect Foreign); Onboarding Fix đặt mục tiêu ngày thi; module Thi có đếm ngược. Không có điểm nào xung đột với chiến lược.

1. **Chạy chiến dịch theo lịch kỳ thi tại Nhật thay vì theo tháng.** Có 4 thời điểm nên đặt ngân sách: giữa tháng 3 (mở đăng ký), 2–3 tuần trước ngày thi, ngày thi (đáp án), và tuần có kết quả cuối tháng 8 hoặc cuối tháng 1. Ngoài các thời điểm này, nên giữ nhu cầu học N3 thường xuyên của người Việt.
2. **Nhắc đăng ký trong app cho thị trường Nhật.** Cuộc đua giành chỗ năm 2026 (N1–N2 hết chỗ sau 7 ngày) là lý do cụ thể để làm tính năng nhắc mở đăng ký, kèm đếm ngược trong module Thi, gắn với mục tiêu ngày thi đã có trong Onboarding Fix.
3. **Biến ngày có kết quả thành lúc giữ chân người dùng.** Ai trượt kỳ tháng 7 cần đăng ký lại trong 4 ngày; ai trượt kỳ tháng 12 có 7 tuần trước khi đăng ký mở. Nên gửi thông báo vào ngày có kết quả, gợi ý lộ trình mới và ưu đãi gia hạn.
4. **Nội dung theo nhóm:** người Việt cần đề và đáp án ngay trong ngày thi; nhóm tiếng Anh cần hướng dẫn đăng ký và lịch thi bằng tiếng Anh; người Indonesia cần gói luyện đề cấp tốc N3–N4. Đây là các kết luận rút ra từ dữ liệu, chưa phải kế hoạch đã chốt. Nên đối chiếu với ngôn ngữ giao diện và cơ cấu quốc tịch thực tế của người dùng Migii tại Nhật trước khi làm.
5. **Theo dõi "migii jlpt"** trong danh sách truy vấn đang tăng tại Nhật (+300% vào tháng 10–11/2025, +450% trong 5 năm) để đo mức độ được biết đến của thương hiệu. Mục 5 thay con số này bằng chỉ số có mẫu số.

---

## 4. Bài toán #2 — Nghịch lý Việt Nam/Đài Loan: leak hay substitution?

> Nhãn: **[F]** = số liệu có nguồn · **[I]** = suy luận · **[G]** = thiếu dữ liệu.
> Câu hỏi: 2022→2025, tìm kiếm JLPT tăng 81% (VN) và 30% (TW), trong khi lượt dự thi tại chỗ chỉ +16% (VN) và −4% (TW) (mục 1.2). Nếu phần chênh là **leak** (người học đi nước ngoài rồi thi), Migii bịt được bằng cách đổi điểm chạm. Nếu là **substitution** (bỏ JLPT sang kỳ thi khác), thị trường JLPT tại chỗ đã chạm trần. Nếu là **artifact** (lỗi đo), không nên dùng tìm kiếm VN/TW làm tín hiệu nhu cầu.
> Giới hạn chung: Google Trends đo tỷ trọng trong tổng tìm kiếm và làm tròn. Người Trung Quốc gần như không xuất hiện trên Google, nên mọi kết luận về "tìm kiếm tại Nhật" chỉ áp cho ~79% thí sinh tại Nhật không phải người Trung Quốc.

### 4.1 Kết quả tóm tắt

| Giả thuyết | Việt Nam | Đài Loan |
|---|---|---|
| **H1 – Leak** (học ở nhà, thi ở Nhật) | **Có, nhưng không giải thích được tìm kiếm tại VN.** Tổng lượt thi của người Việt (tại VN + tại Nhật) tăng mạnh. Phần tăng nằm ở người Việt *đã sống ở Nhật*, không phải người học ở VN đang chuẩn bị sang | **Rất nhỏ.** Người Đài Loan chỉ chiếm ~1,2% thí sinh tại Nhật |
| **H2 – Substitution sang kỳ thi khác** | **Bác bỏ cho 2022–2025.** JFT-Basic mới có ở VN từ 6/2025; tìm kiếm NAT-TEST và JFT rất nhỏ. Thay thế *nước đến* thì có thật, nhưng nó làm giảm cả tìm kiếm lẫn lượt thi | **Bác bỏ.** Không có JFT ở Đài Loan; NAT-TEST và J-TEST ≈ 0; "韓檢" đi ngang |
| **H3 – Artifact đo lường** | **Nguyên nhân chính.** Tìm kiếm *trên mỗi thí sinh* tăng khoảng 1,5 lần. Từ khóa học chung giảm trong khi từ khóa thi tăng | **Nguyên nhân chính.** Từ khóa địa phương "日檢" chỉ +13%, "日檢 成績" (tra điểm) +0%; phần tăng nằm ở topic và chữ Latin |
| **Verdict** | **H3 là chính (tin cậy trung bình–cao) + H1 dưới dạng dịch chuyển địa lý (trung bình)** | **H3 là chính (cao) + cầu thi suy giảm mang tính cấu trúc** |

### 4.2 H1 – Leak: tổng lượt thi của người Việt vẫn tăng, nhưng tăng ở Nhật

Lượt dự thi JLPT [F, trừ cột ước tính]:

| | 2019 | 2022 | 2025 | 2022→2025 |
|---|---|---|---|---|
| Tại Việt Nam | 78.318 | 51.980 | 60.215 | **+16%** (vẫn −23% so với 2019) |
| Tại Nhật (mọi quốc tịch) | 439.085 | 331.303 | 726.994 | **+119%** |
| Người Việt thi tại Nhật [I, ước tính] | — | ~75–93 nghìn (giả định người Việt chiếm 23–28%) | ~165 nghìn (khoảng 138–189 nghìn; 22,7%) | **+72 đến +90 nghìn** |
| **Tổng người Việt (VN + Nhật)** [I] | — | ~127–145 nghìn | ~225 nghìn (198–249 nghìn) | **+40% đến +95%** (trung tâm +55% đến +77%) |

Cách ước tính: tỷ trọng 2025 lấy từ mô hình quốc tịch của báo cáo thứ ba. Tỷ trọng 2022 lấy cao hơn hoặc bằng 2025, vì năm 2022 người Việt chiếm ~59% lao động kỹ năng đặc định (SSW) tại Nhật (77.137/131 nghìn), trong khi năm 2025 chỉ còn ~43% (164.352/382.341) [F: ISA].

Theo đúng phép thử đề ra (tổng tăng nghĩa là leak, không phải mất), **H1 đạt**: phần tăng ở Nhật (+72 đến +90 nghìn) lớn gấp khoảng 10 lần phần tăng tại Việt Nam (+8 nghìn). Tuy nhiên có ba điểm cho thấy leak **không phải** là lời giải thích cho việc tìm kiếm tại VN tăng:

- **Động lực tăng nằm ở người Việt đã sống tại Nhật [F].**
  - Số người Việt cư trú tại Nhật tăng từ 489.312 (cuối 2022) lên 681.100 (cuối 2025), +39%.
  - Số SSW người Việt đỗ qua thi (không phải chuyển thẳng từ thực tập sinh) tăng từ 24.583 (6/2023) lên 46.337 (6/2026).
  - Diện kỹ sư/nhân văn (技人国) tăng từ 77.997 lên 121.079.
  - Họ tìm kiếm từ địa chỉ IP Nhật, nên không nằm trong Google Trends VN.
- **Dòng người mới từ VN sang Nhật đang co lại [F].**
  - Lao động đi Nhật: 67.295 (2022), 71.518 (2024), >64.600 (2025); 6 tháng đầu 2026 chỉ 28.488 (−19% YoY).
  - Thực tập sinh người Việt tại Nhật giảm từ 212.141 (cuối 2024) xuống 189.756 (cuối 2025).
  - Tìm kiếm "xuất khẩu lao động nhật bản" tại VN giảm 53% (2022→2025).
  - Nếu leak từ VN đang tăng, các chỉ số này phải tăng theo.
- **Cấp độ khớp với hướng dịch chuyển [F].**
  - Tại VN, N4 và N5 năm 2025 vẫn thấp hơn 2019 lần lượt 32% và 45%; chỉ N1 tăng (+40%).
  - Tại Nhật, N4 tăng 3,1 lần so với 2019.
  - Nhóm thi N4–N5 để đi làm đã chuyển phần lớn sang thi tại Nhật.

### 4.3 H2 – Substitution: không có kỳ thi nào thay JLPT trong giai đoạn 2022–2025

| Kiểm tra | Việt Nam | Đài Loan |
|---|---|---|
| Tìm kiếm kỳ thi khác so với JLPT (Google Trends, TB năm 2025) [F] | Topic JLPT 55,3; "nat test" 4,1 (+32%, nhưng tỷ lệ so với JLPT giảm từ 10% xuống 7%); "jft basic" 0,4 (bắt đầu xuất hiện 2025–2026) | Topic JLPT 36,2; "日檢" 51,4; "nat-test", "jft", "j-test" ≈ 0 |
| Số thí sinh kỳ thi khác [F] | JFT-Basic tại VN chỉ có từ **6/2025**; năm tài chính 2025: **5.337 lượt** (~9% lượt thi JLPT). NAT-TEST, J-TEST: không có số theo nước [G] | Không tổ chức JFT-Basic |
| Thay thế nước đến hoặc ngôn ngữ [F] | Lao động đi Đài Loan ổn định 57–62 nghìn/năm, 6 tháng đầu 2026 đã ngang Nhật. EPS-TOPIK đăng ký tăng gấp đôi năm 2023. Tìm kiếm: "du học đức" +22%, "học tiếng trung" +9%, "học tiếng hàn" −37%, "học tiếng nhật" −20% | "韓檢" +13% và "學韓文" +8%, cả hai ở mức rất thấp; "多益" (TOEIC) −7% |

- **H2 dạng "đổi kỳ thi" bị bác bỏ cho giai đoạn 2022–2025 [F/I].** Kỳ thi thay thế lớn nhất là JFT-Basic, nhưng chưa có ở VN trong phần lớn giai đoạn đó, và quy mô vẫn nhỏ.
- **H2 dạng "đổi nước đến" có thật [F/I].** Japan Foundation xác nhận người lao động chuyển sang Hàn Quốc, Đài Loan, Đức vì đồng yên yếu. Nhưng xu hướng này làm giảm cả lượt thi *lẫn* tìm kiếm tiếng Nhật chung, nên nó giải thích cái **trần** của thị trường VN (−23% so với 2019), không giải thích được việc tìm kiếm JLPT tăng.
- **Rủi ro substitution sẽ xuất hiện từ 2026–2027 [F/I].**
  - Từ 8/2026, JFT-Basic chấm thêm mức A1 và A2.1, dùng được cho chế độ 育成就労 (thay thực tập sinh từ 4/2027) và cho visa du học trường tiếng.
  - JFT thi trên máy, tổ chức hằng tháng, toàn cầu đạt 216.802 lượt năm tài chính 2025 (Indonesia 102.494, Nepal 47.572).
  - Nhu cầu N5–N4 của nhóm sắp sang Nhật là phần dễ bị JFT hút nhất.

### 4.4 H3 – Artifact: tìm kiếm trên mỗi thí sinh tăng, không phải số người tăng

Google Trends, so sánh trung bình năm 2022→2025 [F]:

| Việt Nam | 2022→2025 | | Đài Loan | 2022→2025 |
|---|---|---|---|---|
| Topic JLPT | **+81%** | | Topic JLPT | **+33%** |
| "kết quả jlpt" (chỉ người đã thi mới tra) | **+75%** so với lượt dự thi +16% | | "日檢 成績" (tra điểm) | **+0%** so với lượt dự thi −4% |
| "đăng ký thi jlpt" | **+46%** so với lượt đăng ký +4% (67.873 → 70.333) | | "日檢 報名" | +31% |
| "đề thi jlpt" | +61% | | "日檢" (tên gọi địa phương) | **+13%** |
| "ngữ pháp n3" | **−14%** | | "日檢 n2" | −3% |
| "học tiếng nhật" / "tiếng nhật" | **−20% / −13%** | | "學日文" / "日文" | +6% / +10% |
| Mốc "thời tiết" | +15% | | Mốc "天氣" | +5% |
| Người học tại cơ sở đào tạo (Japan Foundation, 2021→2024) | **−3%** (169.582 → 164.495) | | Người học tại cơ sở đào tạo | **−13,6%** (143.632 → 124.149) |

- **Việt Nam [I].**
  - Từ khóa chỉ người đã thi mới tìm ("kết quả jlpt") tăng gần 5 lần nhanh hơn số thí sinh. Tức mỗi thí sinh tìm nhiều hơn khoảng 1,5 lần (1,75 ÷ 1,16); với từ khóa đăng ký là khoảng 1,4 lần.
  - Cùng lúc đó, quan tâm tới tiếng Nhật nói chung và số người học tại cơ sở đều giảm.
  - Nghĩa là **phễu hẹp lại nhưng phần còn lại hướng về kỳ thi nhiều hơn và làm mọi bước trên Google.** Tìm kiếm tăng là do mỗi người tìm nhiều hơn, không phải do có thêm người.
  - Ngay cả khi lấy "thời tiết" làm mốc, JLPT vẫn tăng +57%. Vậy không phải toàn bộ là do Google đổi cơ cấu tìm kiếm, mà do hành vi tìm kiếm thay đổi.
- **Đài Loan [I].**
  - Từ khóa người Đài Loan thật sự dùng ("日檢") chỉ +13%. Tra điểm đi ngang, khớp với số thí sinh −4%.
  - Phần +30% của topic đến từ cách gõ "JLPT" bằng chữ Latin và từ quan tâm du lịch/sống ở Nhật: "日本旅遊" ×2,4; "打工度假" +75%; khách Đài Loan sang Nhật đạt kỷ lục 6,76 triệu năm 2025.
  - "日檢 報名" +31% trong khi điểm thi đi ngang cho thấy thủ tục đăng ký nhiều trở ngại hơn, không phải có thêm người thi.
  - Nhu cầu thi giảm mang tính cấu trúc: Japan Foundation nêu chính sách ưu tiên tiếng Anh ở bậc trung học và xu hướng chọn khối kỹ thuật.
- **Tín hiệu 2026 cần theo dõi [F].**
  - Việt Nam: 9T/2026 topic JLPT −4% và "kết quả jlpt" −37% YoY, tức tìm kiếm VN đã qua đỉnh năm 2025.
  - Đài Loan: 9T/2026 topic +30%, "日檢 成績" +20%. Đây là lần đầu từ khóa tra điểm tăng, cần đối chiếu với số thí sinh kỳ 7/2026 khi JLPT công bố.

### 4.5 Hệ quả cho Migii theo từng kịch bản

| Kịch bản | Mức xác nhận | Hệ quả quyết định |
|---|---|---|
| **Leak / dịch chuyển địa lý (VN)** | Trung bình: phần tăng thật sự nằm ở người Việt tại Nhật | **Tệp người Việt diaspora vẫn đáng đầu tư, nhưng đầu tư qua thị trường JP chứ không qua VN.** ~23% thí sinh tại Nhật là người Việt, tức ~165 nghìn lượt/năm, gần gấp 3 lượng thi tại VN. Ưu tiên giao diện tiếng Việt, lộ trình N4→N3 cho SSW/育成就労, và lịch kỳ thi tại Nhật (mục 2). Với tệp ở VN, chỉ nhắm nhóm sắp đi Nhật (trung tâm phái cử, trường tiếng) vào ~2–3 tháng trước khi xuất cảnh |
| **Substitution (đổi kỳ thi)** | Chưa xảy ra 2022–2025; rủi ro từ 8/2026 đến 4/2027 | **Chưa cần làm sản phẩm JFT-Basic cho VN.** Nếu làm, Indonesia và Nepal là nơi nên đi trước (102 nghìn và 48 nghìn lượt). Điều kiện kích hoạt: JFT tại VN vượt ~15–20% lượt thi JLPT N4–N5 tại VN, hoặc lượt N4–N5 kỳ 12/2026 tại VN giảm tiếp |
| **Artifact (VN và TW)** | Cao | **Không dùng tăng trưởng tìm kiếm VN/TW làm căn cứ tăng ngân sách UA.** Đo nhu cầu bằng số thí sinh và từ khóa tra điểm. Với VN: chấp nhận trần thị trường tại chỗ và tập trung vào chuyển đổi, khớp với [[2026-10-jlpt-resource-allocation-map-BU2]]. Với TW: nhu cầu thi phẳng hoặc giảm, nên tăng trưởng phải đến từ người học không đi thi (du lịch, sở thích), cũng là nhóm tạo ra doanh thu/thí sinh cao ở TW |

**Đối chiếu chiến lược [[STRATEGY_4M_2026-2028]]:**
- ⚠️ **KR4 "Dominance TW, doanh thu TW ×2":** cầu thi JLPT tại Đài Loan đi ngang hoặc giảm mang tính cấu trúc (người học −13,6%, tra điểm +0%). Mục tiêu ×2 không thể dựa vào tăng trưởng thị trường thi. Nó phải đến từ giành thị phần hoặc từ nhóm học không thi. Cần BO xác nhận giả định này.
- ⚠️ **"JLPT tìm mở rộng niche (NAT-TEST, J-TEST)":** dữ liệu cho thấy NAT-TEST và J-TEST gần như không có tìm kiếm. Kỳ thi thay thế đang lớn thật là **JFT-Basic** (217 nghìn lượt/năm, có A1/A2.1 từ 8/2026). Đề xuất đổi niche ưu tiên sang JFT-Basic. Ma trận cơ hội trong chiến lược vốn đã liệt kê JFT-Basic.
- ✅ Khớp hướng "Japan Track" và "Protect Foreign" tại Nhật: nhu cầu người Việt đã chuyển sang Nhật.

### 4.6 Dữ liệu còn thiếu để chốt

1. **Quốc tịch thí sinh JLPT tại Nhật [G].** Đây là biến số quyết định H1. Cách lấy: xin JEES, hoặc khảo sát quốc tịch × visa × cấp độ trên tệp user Migii JP (GA4 language/country).
2. Số thí sinh kỳ 7/2026 tại VN và TW theo cấp độ (JLPT chưa công bố), để xác nhận tìm kiếm VN đã qua đỉnh và TW đang hồi.
3. Số JFT-Basic tại VN theo cấp A1/A2 sau 8/2026, và số NAT-TEST tại VN (không có nguồn công khai).
4. Tỷ trọng user Migii JP dùng giao diện tiếng Việt, và tỷ lệ user VN có ý định sang Nhật (khảo sát in-app), để định lượng phần "leak" Migii có thể giữ lại.

---

## 5. Bài toán #3 — Share-of-search cạnh tranh: Migii đang xây moat hay đang thuê demand?

> Nhãn: **[F]** = số liệu có nguồn · **[I]** = suy luận · **[G]** = thiếu dữ liệu.
> Mục tiêu: biến "migii jlpt +300%" từ con số tăng trưởng đơn lẻ thành chỉ số có mẫu số: brand Migii so với đối thủ và so với nhu cầu chung của category.

### 5.1 Cách đo

- **Dữ liệu [F]:** Google Trends theo tháng, 1/2021–9/2026, kéo ngày 2026-10-07, 3 thị trường Nhật Bản, Việt Nam, Indonesia. File gốc: `Data_review_2026/03-Thi-truong/google-trends/2026-10-gt-jlpt-diaspora-moat-vn-tw-jp-id.json` (các bộ `JP_*`, `VN_brand/ratio/cat/sub`, `ID_*`).
- **Brand Migii:** "migii". Tại Nhật, "migii jlpt" gần bằng "migii", còn "migii hsk/topik" bằng 0, nên brand Migii ở Nhật gần như toàn bộ là JLPT. Tại Việt Nam thì ngược lại: "migii" chủ yếu đi kèm HSK/TOPIK, còn "migii jlpt" gần như biến mất năm 2026 (5,2 → 0,1).
- **Đối thủ:** Nhật = Bunpro, Todaii, Renshuu (thêm WaniKani làm mốc). Việt Nam = Dũng Mori, Todaii. Indonesia = Bunpo, Renshuu, Bunpro. Mazii là sản phẩm cùng hệ eUp nên chỉ dùng để tham chiếu, không tính là đối thủ.
- **Category (non-branded):** Nhật = rổ "jlpt n3" + "jlpt n4" + "jlpt practice test" + "jlpt app". Rổ này đặt cùng một phép so với Migii và cùng một phép so với Bunpro; hai phép so có cùng giá trị category nên so được trực tiếp với nhau. Việt Nam = "đề thi jlpt" + "ngữ pháp n3" + "app học tiếng nhật". Indonesia = "soal jlpt" + "jlpt n4".
- **Ba chỉ số:** (1) *Brand capture* = brand ÷ rổ non-branded. Tăng nghĩa là nhu cầu tự tìm đến ta. (2) *Share-of-search (SOS)* = Migii ÷ (Migii + đối thủ). (3) *Tốc độ brand so với tốc độ category*, so 9 tháng đầu năm (9T) để loại mùa vụ.
- **Sai lệch cần biết [I]:** Bunpro là sản phẩm web-first, nhiều người tìm "bunpro" chỉ để vào trang đăng nhập. Migii là app-first, người dùng mở app chứ không tìm trên Google. Vì vậy **tỷ lệ tuyệt đối Migii/Bunpro đánh giá thấp Migii**. Kết luận dưới đây dựa vào **xu hướng và tốc độ**, không dựa vào mức tuyệt đối. Không có dữ liệu tìm kiếm trên App Store: Appfigures không có tài khoản Apple Ads liên kết, và keyword JP không được mở cho tài khoản này [G].

### 5.2 Nhật Bản: Migii đã chiếm share năm 2025, sang 2026 chỉ còn đi theo sóng category

Tốc độ 9T/2026 so với 9T/2025 [F]:

| Chỉ số (Nhật Bản) | 9T/2024 → 9T/2025 | 9T/2025 → 9T/2026 |
|---|---|---|
| Brand "migii" | **×15** (0,2 → 3,6) | **+16% đến +21%** |
| Brand "bunpro" | +52% | **+67% đến +70%** |
| Brand "todaii" | ×4,6 | **+143%** |
| Category non-branded (rổ 4 từ khóa) | +9% | +19% |
| Topic "jlpt" | +21% | +29% |
| Riêng "jlpt app" | +23% | **×3,9** |

Theo quý [F]:

| Quý | Migii / non-branded | Bunpro / non-branded | Migii ÷ Bunpro | SOS Migii trong {Migii, Bunpro, Todaii, Renshuu} |
|---|---|---|---|---|
| Q4/2023 | 0,0% | 4,3% | 0 | 0% |
| Q2/2024 | 0,7% | 6,5% | 0,09 | 5% |
| Q4/2024 | 1,7% | 6,4% | 0,25 | 13% |
| Q1/2025 | 1,8% | 12,4% | 0,12 | 7% |
| **Q2/2025** | **4,5%** | 8,1% | **0,52** | **25%** (đỉnh) |
| Q3/2025 | 3,6% | 6,9% | 0,51 | 22% |
| Q4/2025 | 3,1% | 8,9% | 0,34 | 19% |
| Q1/2026 | 3,2% | 10,7% | 0,27 | 14% |
| Q2/2026 | 4,0% | **15,4%** | 0,28 | 16% |
| Q3/2026 | **2,9%** | 10,8% | 0,28 | 16% |

```mermaid
xychart-beta
    title "Nhật Bản: brand capture (% so với rổ non-branded JLPT)"
    x-axis ["Q1/23","Q2/23","Q3/23","Q4/23","Q1/24","Q2/24","Q3/24","Q4/24","Q1/25","Q2/25","Q3/25","Q4/25","Q1/26","Q2/26","Q3/26"]
    y-axis "% brand / non-branded" 0 --> 16
    line [1.4,0,0,0,0,0.7,0,1.7,1.8,4.5,3.6,3.1,3.2,4.0,2.9]
    line [3.6,3.3,4.2,4.3,7.8,6.5,4.8,6.4,12.4,8.1,6.9,8.9,10.7,15.4,10.8]
```
*Đường thấp = Migii, đường cao = Bunpro. Điểm Q1/2023 của Migii là một tháng nhiễu (3/2023).*

Đọc kết quả:
- **2025 là năm Migii thật sự chiếm share [F].** Brand tăng 15 lần trong khi category chỉ tăng 9%, và SOS trong nhóm app luyện JLPT tăng từ ~5% lên 25% (Q2/2025). "+300%" của "migii jlpt" là có thật, nhưng chủ yếu vì xuất phát từ gần 0.
- **2026 thì dừng lại [F].** Brand Migii tăng 16–21%, ngang hoặc thấp hơn category (+19% đến +29%). Brand capture đi ngang quanh 3–4% rồi xuống 2,9% ở Q3/2026, thấp nhất kể từ Q1/2025. SOS giảm từ 25% về 14–16%.
- **Bunpro và Todaii đang lấy phần tăng của category [F].** Bunpro tăng 70%, Todaii tăng 143%. Bunpro capture lên đỉnh 15,4% ở Q2/2026. Tỷ lệ Migii ÷ Bunpro giảm từ 0,52 xuống 0,28: một năm trước Bunpro gấp 2 lần Migii, nay gấp 3,6 lần.
- **Nhu cầu tìm app đang bùng nổ [F/I].** "jlpt app" tăng gần 4 lần trong 9T/2026, nhưng phần tăng thêm này không chảy về brand Migii. Đây là ô category đang mở mà đối thủ đang chiếm.
- **Đối chiếu với số nội bộ [I]:** user organic JP của Migii tăng 16,9% YoY tháng 9/2026 ([[2026-10-jlpt-resource-allocation-map-BU2]]), khớp với mức tăng brand trên Google (+16–21%). Organic JP đang tăng, nhưng chỉ tăng bằng tốc độ của category.

### 5.3 Việt Nam và Indonesia

| Thị trường | Brand Migii 9T/2026 so với 9T/2025 | Category cùng kỳ | Đối thủ | SOS / brand capture |
|---|---|---|---|---|
| **Việt Nam** | **−24%** | "jlpt" −5%; rổ non-branded −13% đến −23% | Todaii +5% (nay ngang Migii: 9,0 so với 9,8); Dũng Mori −17%; Mazii (cùng hệ) −40% | SOS Migii trong {Migii, Dũng Mori, Todaii, Bunpro} đi ngang ~38–44% từ Q1/2025. Brand capture ~45–55%, đi ngang |
| **Indonesia** | **−7%** | "jlpt" +25%; "soal jlpt" +16% đến +22% | **Bunpro từ 0 lên 15** (Q3/2026: 28,7, gấp 2,3 lần Migii 12,7); Bunpo +23% | SOS Migii ~6–7%, đi ngang. Brand capture ~5%, đi ngang |

- **Việt Nam [F/I]:** brand "migii" ở Việt Nam chủ yếu đến từ HSK và TOPIK. Brand JLPT gần như không có ("migii jlpt" 0,1). Brand giảm 24%, gần đúng bằng mức giảm user organic VN nội bộ (−23,4% YoY tháng 9). Cả nhóm app tiếng Nhật đều giảm tìm kiếm trên Google năm 2026 (Mazii −40%, Dũng Mori −17%); chỉ Todaii đi ngang. Migii không mất share so với nhóm, nhưng đang co lại cùng nhóm.
- **Indonesia [F/I]:** category tăng mạnh (+16% đến +25%) trong khi brand Migii giảm 7%. Đây đúng là dạng "thuê demand": báo cáo phân bổ nguồn lực ghi ngân sách Ads ID +56% YoY nhưng organic −39,6%. **Bunpro đã vượt Migii trên Google tại Indonesia từ Q2/2026.**

### 5.4 Verdict moat

| Thị trường | Verdict | Mức tin cậy |
|---|---|---|
| **Nhật Bản** | **Đã xây moat năm 2025, sang 2026 bắt đầu mòn tương đối.** Brand vẫn tăng tuyệt đối nhưng chậm hơn category, trong khi Bunpro và Todaii tăng nhanh gấp 3–7 lần | Trung bình (Google lệch về sản phẩm web; không có số App Store) |
| **Việt Nam** | **Không có moat JLPT riêng.** Brand Migii ở Việt Nam là tài sản của HSK/TOPIK. Riêng JLPT, Migii đang đi theo category đang co lại | Trung bình–cao |
| **Indonesia** | **Đang thuê demand, moat yếu và đang bị Bunpro vượt.** Category tăng, brand đứng yên | Trung bình |

### 5.5 Cảnh báo sớm: ngưỡng Bunpro

- **Chỉ số theo dõi:** tỷ trọng Bunpro trong tổng tìm kiếm brand (Migii + Bunpro) tại Nhật, tính theo quý.
  - Q2–Q3/2025: 66%.
  - Q1–Q3/2026: **78%**.
- **Ngưỡng phản ứng: 80%**, tức Bunpro gấp 4 lần Migii, giữ trong 2 quý liên tiếp. Điều kiện kèm theo: brand capture của Migii dưới 3% so với rổ non-branded (Q3/2026 là 2,9%, đã chạm).
  - Hiện chỉ số còn cách ngưỡng 2 điểm phần trăm, và điều kiện kèm đã thỏa.
  - Nếu Q4/2026 vượt 80% thì nên phản ứng. Xem lại kế hoạch kênh cho nhóm thí sinh dùng tiếng Anh tại Nhật (~32% thí sinh tại Nhật, xem mục 2), vì đây là tệp gốc của Bunpro: Bunpro chỉ có giao diện tiếng Anh.
- **Indonesia đã vượt ngưỡng tương đương:** Bunpro lớn hơn Migii từ Q2/2026. Đây là tín hiệu nên đưa vào đánh giá incrementality UAC ID đang treo (D9).
- **Cách cập nhật:** chạy lại bộ `JP_brand2`, `JP_ratio`, `JP_bp` mỗi quý. Lần kế tiếp sau khi có kết quả kỳ 12/2026, tức đầu tháng 2/2027.

## Giới hạn

- Google Trends đo tỷ trọng tìm kiếm và làm tròn về số nguyên. Từ khóa có ít lượt tìm sẽ hiện bằng 0, nên tỷ trọng giữa các giai đoạn phụ thuộc vào cách chọn từ khóa. Các số trong mục 2.2 chỉ là chỉ báo, không phải số đo chính xác.
- Ngôn ngữ truy vấn không trùng hoàn toàn với quốc tịch. Nhóm tiếng Anh gộp nhiều quốc tịch; người Trung Quốc và người Hàn Quốc phần lớn tìm ở nền tảng khác Google.
- Tỷ trọng quốc tịch của thí sinh tại Nhật là số ước tính bằng mô hình (từ báo cáo thứ ba), không phải số chính thức của JLPT.
- Dữ liệu theo quốc gia (mục 1) chỉ có 5 năm và 8 địa bàn trùng giữa hai nguồn, nên hệ số tương quan chỉ mang tính tham khảo.
- Kết quả kỳ thi được nhận diện qua đỉnh tìm kiếm theo ngày. Chỉ các mốc 2026 đã được đối chiếu với trang của JEES.
- Mục 4: số người Việt thi tại Nhật là ước tính từ mô hình quốc tịch, có khoảng dao động rộng (138–189 nghìn năm 2025). Tỷ trọng năm 2022 là giả định có căn cứ (23–28%). Kết luận H1 chỉ đúng về hướng, không đúng về con số chính xác.
- Mục 5: tìm kiếm brand trên Google lệch về sản phẩm web-first (Bunpro), nên tỷ lệ tuyệt đối Migii/Bunpro đánh giá thấp Migii. Chỉ nên đọc xu hướng và tốc độ. Không có dữ liệu tìm kiếm trên App Store (Appfigures không có Apple Ads liên kết và không mở keyword JP). Brand "migii" tại VN gộp cả HSK và TOPIK. Các giá trị brand nhỏ (dưới 5) dao động mạnh vì Google Trends làm tròn; chỉ đọc theo quý hoặc 9 tháng.
- Mỗi lần kéo Google Trends là một mẫu, nên kéo lại có thể lệch vài điểm. Số trong mục 4–5 lấy từ file raw đã lưu.

## Nguồn

- Google Trends, truy vấn ngày 2026-10-07, trong Nhật Bản: `Data_review_2026/03-Thi-truong/google-trends/2026-10-gt-japan-jlpt-by-language-stage.json`; dữ liệu 9 nước: [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]]
- JEES: [Trang chủ đăng ký tại Nhật](https://info.jees-jlpt.jp/) · [Hướng dẫn kỳ 1/2026: đăng ký 17/3–7/4, phiếu dự thi trước 19/6](https://info.jees-jlpt.jp/info/2026-1jisshiannai.html) · [Đóng N1–N2 kỳ 2/2026 lúc 12:00 ngày 31/8](https://info.jees-jlpt.jp/other/n1n2close.html)
- JLPT: [Past Test Data](https://www.jlpt.jp/e/statistics/archive.html) · [Thông cáo đăng ký kỳ 12/2025](https://www.jlpt.jp/about/pdf/2025decemberpr.pdf) · [Thông cáo đăng ký kỳ 7/2026](https://www.jlpt.jp/about/pdf/2026julypr.pdf)
- Google Trends cho mục 4–5 (theo tháng 1/2021–9/2026, VN/TW/JP/ID, kéo ngày 2026-10-07): `Data_review_2026/03-Thi-truong/google-trends/2026-10-gt-jlpt-diaspora-moat-vn-tw-jp-id.json`
- JLPT theo nước, thành phố và cấp độ: [2025_2_3](https://www.jlpt.jp/statistics/pdf/2025_2_3.pdf) và các file `{năm}_{kỳ}_3.pdf` cùng thư mục
- ISA, cư dân nước ngoài theo quốc tịch × tư cách lưu trú: [cuối 2022](https://www.moj.go.jp/isa/content/001393065.xlsx) · [cuối 2024](https://www.moj.go.jp/isa/content/001434756.xlsx) · [cuối 2025](https://www.moj.go.jp/isa/content/001459095.xlsx). ISA, SSW theo con đường (thi hoặc chuyển từ TITP): [trang tổng hợp](https://www.moj.go.jp/isa/applications/ssw/nyuukokukanri07_00215.html)
- DOLAB, lao động Việt Nam đi làm việc ở nước ngoài (qua báo chí): [2022](https://nhandan.vn/hon-142-nghin-lao-dong-di-lam-viec-o-nuoc-ngoai-theo-hop-dong-trong-nam-2022-post733639.html) · [2024](https://baolaocai.vn/nam-2024-hon-158-nghin-lao-dong-di-lam-viec-o-nuoc-ngoai-post396504.html) · [2025](https://en.baochinhphu.vn/print/manpower-export-in-2025-exceed-11-of-year-plan-111260108101305493.htm) · [6 tháng đầu 2026](https://vov.vn/xa-hoi/6-thang-dau-nam-ca-nuoc-dua-hon-66300-lao-dong-di-lam-viec-o-nuoc-ngoai-post1308061.vov)
- Japan Foundation: [JFT-Basic theo nước, năm tài chính 2019–2025](https://www.jpf.go.jp/jft-basic/report/pdf/country-2019-2025.pdf) · [JFT-Basic A1/A2.1 từ 8/2026](https://www.jpf.go.jp/j/about/press/2026/dl/2026-016.pdf) · [Khảo sát giáo dục tiếng Nhật ở nước ngoài 2024](https://www.jpf.go.jp/j/about/press/2025/dl/2025-031.pdf) · [Báo cáo quốc gia Việt Nam 2025](https://www.jpf.go.jp/j/project/japanese/survey/area/country/2025/vietnam_2.pdf)
- ISA, chế độ 育成就労 (A1 khi vào Nhật, A2 để sang SSW): [tài liệu](https://www.moj.go.jp/isa/content/001404945.pdf)
- Khách Đài Loan sang Nhật 2025 (JNTO, qua honichi): [nguồn](https://honichi.com/news/2026/02/18/inbound-taiwan-2025/)
- Báo cáo nội bộ: [JLPT toàn cầu 2016–2025](https://claude.ai/artifact/9xAFWZzwkZXGEYkdo5t5y5) · [Thống kê thí sinh JLPT & hồ sơ thí sinh tại Nhật](https://claude.ai/artifact/VPav7VALjfcBZhgQRdRFfT)

## Liên kết

- [[STRATEGY_4M_2026-2028]]
- [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]]
- [[2026-10-voc-app-review-analysis-jlpt-BU2]]
- [[2026-10-jlpt-resource-allocation-map-BU2]]
