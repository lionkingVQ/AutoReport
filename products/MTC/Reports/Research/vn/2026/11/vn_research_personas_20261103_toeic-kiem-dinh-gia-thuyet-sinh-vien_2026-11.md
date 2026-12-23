# Research — Kiểm định giả thuyết "sinh viên là nhóm khách hàng mục tiêu giai đoạn đầu của Migii TOEIC"

**Sản phẩm:** Migii TOEIC (MTC)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** researcher (kiểm định giả thuyết bằng dữ liệu đã có trong repo, đối chiếu lại review store ngày 03/11/2026, tìm thêm nguồn ngoài về thời gian dùng điện thoại và tự học của sinh viên)
**Period so sánh:** không có PoP/YoY; Google Trends 2022–2025 (trung bình theo tháng), review store 01/2024–23/10/2026, báo cáo thị trường 24/10/2026
**Nguồn dữ liệu:** `products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md` (mã `[learner-xx]` `[channel-xx]` `[season-xx]` `[price-xx]`) · `…/2026/11/vn_research_personas_20261103_toeic-chan-dung-sv-vs-nguoi-di-lam_2026-11.md` · `Raw Data/Market Metrics/en/2026/Reviews/*.csv` (33 file, 1.352 review, đọc lại 03/11/2026) · `config/projects.json` (MTC `active: false`) · nguồn ngoài ở Phụ lục
**Scope:** Việt Nam, TOEIC. LÀ: kiểm từng vế của giả thuyết bằng số, kết luận theo quy tắc bạn đặt. KHÔNG PHẢI: số người dùng thật của MTC (chưa có), không dùng số Migii JLPT/HSK/TOPIK, không dùng Sensor Tower/AppTweak.

> **Mức tin:** ✅ khớp nguồn gốc · 🟡 khớp nhưng mẫu nhỏ hoặc gián tiếp · ⚠️ tín hiệu, không suy ra tỷ trọng.

## 0. Chốt

- **Kết luận theo quy tắc bạn đặt: KHÔNG đủ bằng chứng để kết luận sinh viên là nhóm mục tiêu trên cơ sở giả thuyết này.** Đây là "chưa chứng minh được", không phải "đã bị bác bỏ".
- **Vế được ủng hộ:** sinh viên là nhóm dễ lấy số lượng người dùng nhất (313.572 người tốt nghiệp/năm, tài sản TikTok cũ 11,8 triệu lượt). Mức tin 🟡, thiếu chi phí mỗi lượt cài thật.
- **Vế chưa có số:** "nhiều thời gian dùng app" (đã kiểm `Reports/` và review store, không có trường phút dùng app theo nhóm; lấy từ khảo sát hoặc sự kiện trong app MTC) và "cho feedback giúp cải thiện app" (đã kiểm 1.352 review, không tách được nhóm; lấy từ tỷ lệ phản hồi trong app MTC). Bằng chứng gián tiếp còn nghiêng ngược: nhu cầu dồn theo đợt nộp, tự học miễn phí, hết nhu cầu khi đạt điểm.
- **Cần quyết:** giữ giả thuyết như một giả thuyết cần kiểm, không ghi vào chiến lược như kết luận; mục 4 liệt kê ba loại số cần để đóng được kết luận.
- **Rủi ro lớn nhất:** thời điểm. Chỉ số tìm kiếm 'toeic' tháng 12 là 82 và tháng 1 là 64 (trung bình năm = 100), tuần Tết thấp nhất năm; đỉnh rơi vào tháng 6–9.

## 1. Executive Summary — kiểm từng vế

Quy tắc kết luận đặt trước khi xem số (theo yêu cầu của bạn): một vế chỉ tính là **đúng** khi có số đo trực tiếp, đủ mẫu và cùng tiêu chí giữa hai nhóm. Thiếu một trong ba là **không đủ**.

| # | Vế của giả thuyết | Số ủng hộ | Số chống hoặc làm yếu | Kết luận vế | Mức tin |
|---|---|---|---|---|---|
| V1 | Sinh viên có nhiều thời gian dùng app hơn nhóm khác | 38% sinh viên trong một khảo sát nhỏ dùng điện thoại trên 5 giờ/ngày (giải trí) | Không có số giờ dùng app học theo nhóm; số người đi làm (2,5 giờ/tối) là 1 lời kể; hai số không cùng thước đo | **Không đủ dữ liệu** | ⚠️ |
| V2 | Thời gian rảnh đó chuyển thành thời gian dùng app TOEIC | Nhu cầu ôn 3 tuần–3 tháng, tần suất học 4/5 trong khung nộp | Tự học miễn phí (YouTube, Study4); 2,8% bình luận nói về tiền, đa số tìm đồ miễn phí; "ôn 1 tháng bằng video miễn phí… pass" | **Không đủ dữ liệu, bằng chứng gián tiếp nghiêng ngược** | 🟡 |
| V3 | Sinh viên là nguồn số lượng người dùng lớn và rẻ nhất | Quy mô 313.572 tốt nghiệp/năm; TikTok 76,1 triệu người dùng 18+; TikTok Migii cũ 11,8 triệu lượt | Chưa có chi phí mỗi lượt cài, tỷ lệ cài của MTC; nhu cầu theo đợt nên lượng không đều | **Ủng hộ về quy mô và tiếp cận; thiếu số đo chi phí** | 🟡 |
| V4 | Sinh viên cho feedback giúp cải thiện app | Không có | Review store không tách được: 18/1.352 review có từ khoá sinh viên, 14/1.352 có từ khoá đi làm; trong 70 review nhắc TOEIC chỉ 2 và 1 | **Không đủ dữ liệu** | ⚠️ |
| V5 | Giai đoạn đầu (ngay bây giờ) là lúc sinh viên có nhu cầu | Khung nộp chuẩn đầu ra: TMU 09–22/11/2026; nhiều trường nhận hồ sơ tháng 12–giữa tháng 1 | Chỉ số tìm kiếm 'toeic' tháng 11: 94, 12: 82, 1: 64; Tết thấp nhất; đỉnh tháng 7 (127), 9 (120), 8 (118) | **Trộn: có hạn nộp nhưng lượng tìm thấp** | 🟡 |

## 2. Bảng số chứng minh

| # | Số liệu | Giá trị | Nhãn · mức tin | Nguồn |
|---|---|---|---|---|
| 1 | Sinh viên dùng điện thoại trên 5 giờ/ngày, một khảo sát sinh viên (đo giải trí, cỡ mẫu và trường không rõ) | 38% | B · ⚠️ | kết quả tìm kiếm 03/11/2026 (Phụ lục) |
| 2 | Thời gian tự học mỗi ngày: 254 sinh viên giáo dục mầm non, ĐH Thủ đô Hà Nội, mốc phổ biến nhất | 2 giờ đến dưới 3 giờ/ngày | B · ⚠️ (một trường, một ngành) | Phụ lục |
| 3 | Người đi làm học buổi tối | ~2,5 giờ/tối, 1 lời kể trên Voz 10/03/2026 | C · ⚠️ | [learner-10] |
| 4 | Thời gian ôn trước thi của người học TOEIC | 3 tuần–3 tháng | B · ⚠️ | [season-28] |
| 5 | Bình luận nói về tiền (chủ yếu tìm đồ miễn phí) | ~2,8% | B · ⚠️ | [learner-18] |
| 6 | Quy mô nguồn: sinh viên đại học; tốt nghiệp/năm | 2.355.711; 313.572 | A · 🟡 | [demand-18] [demand-19] |
| 7 | TikTok người dùng 18+ ở VN (tầm với quảng cáo); video TOEIC tự học/review | 76,1 triệu; 100.000–585.600 lượt | A/B · 🟡 | [channel-05] [channel-11] [channel-12] |
| 8 | Tài khoản TikTok @migiitoeic cũ | 28 video, 11,8 triệu lượt, trung vị 69.000 | B · ✅ | [channel-14] |
| 9 | Facebook VN: 18–24 tuổi; 25–34 tuổi | 19,8%; 31,8% | A · ⚠️ | [channel-03] |
| 10 | Chỉ số mùa vụ 'toeic' (trung bình 2022–2025, mỗi tháng so với trung bình năm = 100) | T1 64 · T2 99 · T3 103 · T4 87 · T5 97 · T6 107 · T7 127 · T8 118 · T9 120 · T10 102 · T11 94 · T12 82 | B · 🟡 | [season-23] |
| 11 | Tuần có lượng tìm thấp nhất mỗi năm | Tuần Tết, bằng 31–36% trung bình năm | B · ⚠️ | [season-24] |
| 12 | Khung nộp chuẩn đầu ra gần nhất | TMU nhận chứng chỉ 09/11–22/11/2026; khung tháng 12–giữa tháng 1 (ĐH Ngoại ngữ Đà Nẵng, IUH); PTIT đợt tháng 11–12 | B · ✅ | [season-10] [season-11] [season-15] [season-16] |
| 13 | Review store có từ khoá sinh viên / đi làm (đếm regex ngày 03/11/2026, chưa kiểm tay) | 18/1.352 (1,3%) / 14/1.352 (1,0%) | B · ⚠️ | CSV review |
| 14 | Trong 70 review có chữ "toeic": có từ khoá sinh viên / đi làm | 2 / 1 | B · ⚠️ | CSV review |
| 15 | Giữ chân phân nhóm sinh viên chuẩn đầu ra (điểm báo cáo 24/10) | 2/5, hết nhu cầu khi đạt điểm, điểm giá trị 2 năm | B · ⚠️ (giả thuyết) | [exam-18] [channel-27] |

## 3. Chi tiết từng vế

### V1. "Sinh viên có nhiều thời gian dùng app" — không đủ dữ liệu

Cần để kết luận đúng: số giờ dùng app học theo tuần của sinh viên và của người đi làm, đo cùng cách, mẫu đủ lớn. Đã tìm: (a) repo không có số nào về giờ dùng app theo nhóm; (b) tìm ngoài ngày 03/11/2026 không thấy khảo sát Việt Nam tách thời gian dùng điện thoại hoặc app theo nhóm 18–24 và 25–34. Gần nhất là khảo sát sinh viên có 38% dùng điện thoại trên 5 giờ/ngày và khảo sát 254 sinh viên một ngành cho thấy mốc tự học 2 giờ đến dưới 3 giờ/ngày. Cả hai đều là một trường, đo giải trí hoặc tự học chung, không đo app luyện thi, và không có nhóm người đi làm để so. Nhóm người đi làm có 1 lời kể ~2,5 giờ/tối. Hai con số không cùng thước đo nên không so được. Đánh giá: giả thuyết hợp lý về trực giác (sinh viên có lịch linh hoạt hơn) nhưng chưa có số.

### V2. "Thời gian rảnh thành thời gian dùng app TOEIC" — không đủ dữ liệu, gián tiếp nghiêng ngược

Thời gian có thể có nhưng bằng chứng về cách dùng thời gian đó lại hướng sang nguồn miễn phí và theo đợt: ôn 3 tuần–3 tháng trước khung nộp [season-28]; tự học bằng YouTube và Study4 (một đề 562.185 lượt làm); ~2,8% bình luận nói về tiền và đa số tìm đồ miễn phí; "chỉ ôn các video trên ytb của cô Thắm… trong 1 tháng… pass" [channel-27] [learner-18]. Giữ chân phân nhóm này chấm 2/5 trong báo cáo 24/10 (giả thuyết, chưa có số giữ chân). Nghĩa là nếu sinh viên dùng app, nhiều khả năng dùng dồn trong vài tuần rồi dừng, không phải dùng đều hằng tuần.

### V3. "Sinh viên là nguồn số lượng người dùng" — được ủng hộ, thiếu số đo chi phí

Đây là vế duy nhất có bằng chứng định lượng: quy mô nguồn 313.572 người tốt nghiệp/năm [demand-19]; TikTok 76,1 triệu người dùng 18+ với video TOEIC tự học/review đạt 100.000–585.600 lượt [channel-05] [channel-11] [channel-12]; tài khoản TikTok cũ của Migii TOEIC tích 11,8 triệu lượt [channel-14]; đối thủ nói thẳng với sinh viên (~13/40 video quảng cáo, đếm tay ⚠️). Phần thiếu: chi phí mỗi lượt cài và tỷ lệ cài của MTC (Meta và TikTok Ads sẵn sàng kéo nhưng MTC chưa có chiến dịch nào, nên chưa có file), và Facebook 25–34 tuổi (31,8%) lớn hơn 18–24 tuổi (19,8%) ở kênh quảng cáo trả phí phổ biến nhất, nên "dễ lấy số lượng" đúng với TikTok và nội dung tự nhiên hơn là với Facebook Ads. Đánh giá: xếp hạng tiếp cận đúng ở mức thứ tự, chưa đủ để nói "rẻ nhất".

### V4. "Sinh viên cho feedback giúp cải thiện app" — không đủ dữ liệu

Không có số nào về tỷ lệ để lại đánh giá, trả lời khảo sát hay phản hồi theo nhóm. Review store công khai không tách được nhóm: chỉ 18/1.352 review có từ khoá sinh viên và 14/1.352 có từ khoá đi làm (regex, chưa kiểm tay; một phần là review IELTS/HSK của Prep); trong 70 review nhắc TOEIC chỉ có 2 và 1. Một điểm cần để ý về chất lượng feedback: phản hồi của sinh viên chạy chuẩn đầu ra sẽ phản ánh kỳ vọng "miễn phí, đủ điểm là xong" và cửa sổ phản hồi ngắn vì nhu cầu hết khi đạt điểm; phản hồi về Nói–Viết (nếu chọn phân nhóm 4 kỹ năng) có ích vì người dùng đó bị bắt buộc. Cả hai ý là suy luận, chưa có số.

### V5. Thời điểm giai đoạn đầu — trộn

Có hạn nộp ngay trước mắt: TMU nhận chứng chỉ 09–22/11/2026, một số trường nhận hồ sơ tháng 12–giữa tháng 1. Nhưng lượng tìm kiếm 'toeic' theo mùa thấp ở đúng giai đoạn này (tháng 12: 82, tháng 1: 64), tuần Tết thấp nhất năm, và đỉnh rơi vào tháng 7, 9, 8. Ý nghĩa cho "cần số lượng user sớm": nếu thu người dùng từ nay đến Tết, nhu cầu có nhưng nằm ở mùa thấp; thu theo mùa cao (tháng 6–9) lớn hơn nhưng cách xa. Chỉ số mùa vụ là trung bình 2022–2025 từ Google Trends (🟡), không phải số lượt cài.

## 4. Note

| Mục | Nội dung |
|---|---|
| Đã kiểm | Dữ liệu nội bộ MTC: `active: false`, `data_access.py --product MTC` báo Meta Ads và TikTok Ads sẵn sàng nhưng chưa có file chi phí, các nguồn còn lại chưa nối → không có số cài đặt, thời gian dùng, giữ chân của MTC. Review: đọc lại 33 file / 1.352 review ngày 03/11/2026 bằng regex từ khoá, chưa kiểm tay. Nguồn ngoài: tìm 2 lượt ngày 03/11/2026, không thấy số tách theo nhóm tuổi 18–24 và 25–34 cho Việt Nam. |
| Vì sao kết luận "chưa chứng minh" thay vì "sai" | Quy tắc bạn đặt có hai nhánh (đúng và đủ số → nhóm mục tiêu; sai hoặc thiếu số → không phải). Ở đây không vế nào bị số bác bỏ trực tiếp, hai vế (V1, V4) không có số, V2 có bằng chứng gián tiếp nghiêng ngược, V3 có số ủng hộ nhưng thiếu chi phí. Nên áp nhánh thứ hai, và ghi rõ là do thiếu số. |
| Liên hệ báo cáo trước | Báo cáo 03/11 (so sánh hai nhóm) nghiêng về sinh viên ở quy mô và tiếp cận, tức vế V3 của báo cáo này; nó không kiểm "thời gian dùng app" hay "feedback", nên hai báo cáo không mâu thuẫn. |
| Số cần có để đóng kết luận | (1) Thời gian dùng app theo nhóm tuổi của MTC hoặc khảo sát 300–500 người (số buổi và phút mỗi tuần, tách 18–24 và 25–34). (2) Chi phí mỗi lượt cài và giữ chân ngày 1/7 của MTC theo hai nhóm, từ một lượt thử cùng nội dung chạy cho cả hai nhóm. (3) Tỷ lệ phản hồi (đánh giá, khảo sát trong app) theo nhóm. Kết quả đủ để kết luận khi mỗi nhóm có mẫu đủ lớn và tiêu chí đo giống nhau. |
| Giới hạn | Số thời gian của sinh viên lấy từ khảo sát nhỏ một trường, đo giải trí hoặc tự học chung; không đại diện sinh viên cả nước, không đo app luyện thi. Chỉ số mùa vụ không phải lượt cài. Review store nghiêng về người chịu viết. |
| Brand safety | Không dùng góc tôn giáo, LGBTQ+, hôn nhân; không coi người dưới 18 là người trả tiền chính. |

## Phụ lục — Địa chỉ nguồn đầy đủ

```
Khảo sát sinh viên, 38% dùng điện thoại trên 5 giờ/ngày (cỡ mẫu và trường không rõ trong đoạn trích):
https://csdlkhoahoc.hueuni.edu.vn/data/2025/7/1185_fulltext_4__ctxh_-_pham_tien_sy.pdf

254 sinh viên giáo dục mầm non, ĐH Thủ đô Hà Nội, thời gian tự học 2 đến dưới 3 giờ/ngày (đoạn trích kết quả tìm kiếm, chưa mở bài gốc):
https://vjol.info.vn/tctbgd/article/download/97047/82013

Tìm không thấy số tách theo 18–24 và 25–34: VnExpress (4 giờ/ngày dùng điện thoại, toàn dân):
https://e.vnexpress.net/news/business/data-speaks/vietnamese-spend-four-hours-a-day-on-smartphones-survey-finds-3974277.html

Các nguồn còn lại: Sổ nguồn của báo cáo vn_research_all_20261024_toeic-market-learner_2026-10.md
```
