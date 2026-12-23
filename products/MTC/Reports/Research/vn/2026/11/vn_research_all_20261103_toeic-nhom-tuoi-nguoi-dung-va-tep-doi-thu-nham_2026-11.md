# Research — Nhóm tuổi đang dùng app/web luyện thi TOEIC và tệp mà đối thủ đang nhắm tới (Việt Nam)

**Sản phẩm:** Migii TOEIC (MTC)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** researcher (kết hợp báo cáo thị trường và đối thủ ngày 24/10/2026 trong nhánh MTC, đối chiếu lại sổ 78 quảng cáo, bổ sung số Similarweb tháng 09/2026 mở ngày 03/11/2026, kiểm các nguồn sự kiện trong app MTC)
**Period so sánh:** không có PoP/YoY; quảng cáo đang chạy ngày 24/10/2026; Similarweb tháng 09/2026; NapoleonCat 09/2026; DataReportal cuối 2025
**Nguồn dữ liệu:** `products/MTC/Reports/Competitors/vn/2026/10/vn_competitors_all_20261024_toeic-competitor-landscape_2026-10.md` (mục 1, 3, A1–A12) · `products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md` · `products/MTC/Raw Data/UA/Competitor Ads/toeic-vn_20261024/manifest.csv` (78 dòng) · `products/MTC/product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md` §11 · `config/projects.json` · trang Similarweb của 4 website (Phụ lục)
**Scope:** Việt Nam, TOEIC. LÀ: (1) nhóm tuổi của người dùng app/web luyện thi TOEIC theo bằng chứng có thật; (2) tệp mỗi đối thủ nhắm tới trong quảng cáo và định vị; (3) tình trạng dữ liệu sự kiện trong app MTC. KHÔNG PHẢI: số liệu người dùng của MTC; không dùng Sensor Tower hay AppTweak (cấm theo luật repo), nên không có tuổi người dùng app trên điện thoại.

> **Mức tin:** ✅ khớp nguồn gốc · 🟡 khớp nhưng gián tiếp hoặc mẫu nhỏ · ⚠️ tín hiệu, không suy ra tỷ trọng.

## 0. Chốt

- **Nhóm tuổi người dùng:** không có số phần trăm theo tuổi cho người dùng app TOEIC nào. Bằng chứng duy nhất đo được là Similarweb tháng 09/2026: nhóm khách truy cập đông nhất của cả 4 website kiểm được (Study4, Prep, IIG, Ms Hoa) là **25–34 tuổi**. Mức tin ⚠️: đây là nhóm lớn nhất, không phải tỷ trọng; nhóm 25–34 vốn lớn hơn nhóm 18–24 khoảng 1,6 lần trong dân số.
- **Tệp đối thủ nhắm:** trong 37 video TOEIC, nhãn **sinh viên/tân sinh viên** có nhiều video nhất (17/37, 45,9%), sát nhãn người mất gốc (15/37); người đi làm chỉ 4/37 (10,8%). Đây là đếm video, chưa đo số nhà quảng cáo hay chi tiêu (xem mục 3.5). Cùng lúc, định vị trên trang web/store của nhiều đối thủ lại nêu cả người đi làm. Hai nguồn cho hình ảnh hơi khác nhau: quảng cáo nghiêng sinh viên, lưu lượng web nghiêng 25–34.
- **Sự kiện in-app MTC:** chưa có số nào (đã kiểm `config/projects.json`: MTC `active: false`, chưa khai `ga4_dataset`; trường thiếu: tuổi theo người dùng, nguồn lấy: GA4 của MTC sau phát hành). MTC chưa phát hành; PRD mới đặc tả 6 event của chẩn đoán/lộ trình, không event nào có trường tuổi.
- **Cần quyết:** không cần quyết gì từ báo cáo này; ý nghĩa với giả thuyết "sinh viên là nhóm mục tiêu" ở mục 3.4.
- **Rủi ro lớn nhất:** số tuổi của Similarweb chỉ là ước lượng lưu lượng web (chủ yếu máy tính), cả 4 website còn phục vụ nhiều kỳ thi khác ngoài TOEIC, và bảng tuổi của Similarweb bắt đầu từ 18 nên không thấy người dưới 18.

## 1. Executive Summary

| # | Câu hỏi | Trả lời | Mức tin |
|---|---|---|---|
| Q1 | Nhóm tuổi nào đang dùng web/app luyện thi TOEIC? | Study4, Prep, IIG, Ms Hoa: nhóm khách truy cập đông nhất là 25–34 (Similarweb 09/2026). Không có số phần trăm; không có số cho app điện thoại | ⚠️ |
| Q2 | Có bằng chứng nào cho thấy sinh viên 18–24 dùng nhiều hơn? | Không có số đo trực tiếp. Gián tiếp: ETS toàn cầu 65,6% thí sinh ≤25 tuổi; Facebook 18–24 = 19,8% so với 25–34 = 31,8% | 🟡 |
| Q3 | Đối thủ nhắm tệp nào trong quảng cáo? | Sinh viên năm 3–4 và tân sinh viên là tệp trung tâm (Study4, Prep, Ms Hoa, Anh Lê, Practice for TOEIC Test Pro); người đi làm chỉ 4/37 video | 🟡 |
| Q4 | Đối thủ nhắm tệp nào trong định vị (store, web)? | Rộng hơn quảng cáo: Santa nêu cả người đi làm bận, FDI, tiếp viên; Prep nêu cả sinh viên và người đi làm bận; English Mastery nêu sinh viên tìm việc và người đi làm | 🟡 |
| Q5 | Có sự kiện in-app MTC để biết tuổi người dùng không? | Không. Xem mục 3.3 | ✅ (đã kiểm) |

## 2. Bảng số chứng minh

### 2.1. Nhóm tuổi — các nguồn có thật

| # | Số liệu | Giá trị | Nhãn · mức tin | Nguồn |
|---|---|---|---|---|
| 1 | Similarweb 09/2026: nhóm tuổi khách truy cập đông nhất | study4.com, prepedu.com, iigvietnam.com, anhngumshoa.com: **25–34** (cả 4) | B · ⚠️ | Phụ lục |
| 2 | Similarweb 09/2026: tỷ lệ nữ/nam | Study4 58,55/41,45 · Prep 56,87/43,13 · IIG 48,16/51,84 · Ms Hoa 47,76/52,24 | B · ⚠️ | Phụ lục |
| 3 | Similarweb 09/2026: nước đứng đầu | Việt Nam: Study4 97,38% · Prep 84,71% · IIG 95,18% · Ms Hoa 95,14% | B · ⚠️ | Phụ lục |
| 4 | Dân số theo tuổi, cuối 2025 | 18–24 = 9,2%; 25–34 = 14,4% (nhóm 25–34 gấp 1,57 lần; tự tính) | A · 🟡 | DataReportal (qua báo cáo 24/10) |
| 5 | Người dùng Facebook VN theo tuổi, 09/2026 | 18–24 = 19,8%; 25–34 = 31,8% (gấp 1,61 lần; tự tính) | A · ⚠️ | [channel-03] |
| 6 | Cơ cấu tuổi thí sinh TOEIC L&R toàn cầu 2025 (không phải VN) | ≤20: 22,6% · 21–25: 43,0% · 26–30: 14,6% · 31–35: 7,1% | A · ✅ | ETS Table 2 |
| 7 | Tuổi người dùng các app TOEIC trên điện thoại | Không có số (công cụ cấm: Sensor Tower, AppTweak; ASC/Play chưa nối cho MTC) | — | — |

### 2.2. Tệp đối thủ nhắm — quảng cáo (78 video đang chạy, sổ `manifest.csv`)

| Đối tượng (một video có thể có nhiều nhãn) | n/78 | % của 78 | n/37 video TOEIC | % của 37 |
|---|---|---|---|---|
| Sinh viên / tân sinh viên (chuẩn đầu ra, tốt nghiệp) | 20 | 25,6% | 17 | 45,9% |
| Mất gốc / người mới | 21 | 26,9% | 15 | 40,5% |
| Chung / không nêu | 11 | 14,1% | 9 | 24,3% |
| Người đi làm | 15 | 19,2% | 4 | 10,8% |
| Học sinh (gộp với sinh viên) | 8 | 10,3% | 3 | 8,1% |
| Phụ huynh có con nhỏ | 8 | 10,3% | 0 | 0% |
| Giáo viên (TESOL, đại học từ xa) | 8 | 10,3% | 0 | 0% |
| Học sinh THPT luyện IELTS | 5 | 6,4% | 0 | 0% |

Mức tin: ⚠️ (đếm tay, một video có nhiều nhãn nên cột phần trăm không cộng thành 100%; mẫu 78 là thẻ tải được ngày 24/10/2026, không phải tổng số quảng cáo).

### 2.3. Tệp từng đối thủ — định vị và quảng cáo

| Đối thủ | Tệp nhắm trong quảng cáo | Tệp nêu trong định vị (store, web) | Số thẻ Meta TOEIC | Mức tin |
|---|---|---|---|---|
| Study4 | Sinh viên năm 3–4 cần chuẩn đầu ra, mốc 650+; tân sinh viên 2k9–2k10 (tệp phụ) | Người tự học nhiều kỳ thi | 42 (11 Page; 28/42 từ 7 Page persona) | 🟡 |
| Prep | Sinh viên cần 600–650 để ra trường; tân sinh viên 2K8 (học bổng) | Sinh viên cần chuẩn đầu ra, người đi làm bận, tân sinh viên | 27 | 🟡 |
| Ms Hoa | Sinh viên năm 3–4 cần chứng chỉ ra trường; nêu cả "890 ở tuổi 39" | Sinh viên, người mất gốc, người đi làm; form tư vấn có cả phụ huynh và học sinh | 288 | 🟡 |
| IIG | Mất gốc, mục tiêu 450–800+, người cần S&W | Có kênh B2B cho trường và doanh nghiệp | 116 | 🟡 |
| Edmicro | Người mất gốc cần chứng chỉ đầu ra ("mất gốc → 600+ trong 45 ngày") | Cùng nhóm | 74 (49/74 từ Page nhân vật hoặc hồ sơ cá nhân) | 🟡 |
| Anh Lê | Sinh viên năm 3–4 (khoá 2K4, 2K5, theo trường) | Sinh viên, người đi làm bận | — | 🟡 |
| Santa | 0 thẻ TOEIC | Thi lần đầu, mất gốc, kẹt 600–800, chuẩn đầu ra gấp, người đi làm bận; mốc điểm cho FDI, tiếp viên | 0 | 🟡 |
| Lingoland, English Mastery, Labian | 0 thẻ TOEIC | Lingoland: người tự ôn trên điện thoại mọi trình độ; English Mastery: sinh viên tìm việc, người đi làm cần thăng tiến; Labian: người tự học cần bằng trong 1–3 tháng | 0 mỗi app | 🟡 |
| Practice for TOEIC Test Pro | Sinh viên nợ chứng chỉ để tốt nghiệp ("từ 2k/ngày") | Người tự ôn mọi trình độ | 2 | 🟡 |
| ELSA Speak | Không nhắm TOEIC | Người đi làm, sinh viên muốn nói tiếng Anh | — | 🟡 |

## 3. Chi tiết

### 3.1. Nhóm tuổi đang dùng — những gì đọc được và không đọc được

**Số duy nhất đo được: Similarweb 09/2026.** Cả 4 website đều ghi nhóm khách đông nhất là 25–34 tuổi. Có bốn điều làm yếu số này: (1) chỉ là nhóm lớn nhất, trang công khai không in phần trăm từng nhóm tuổi; (2) nhóm 25–34 là bảng 10 năm tuổi còn 18–24 là bảng 7 năm tuổi, và trong dân số nhóm 25–34 lớn hơn nhóm 18–24 khoảng 1,6 lần (9,2% so với 14,4%), nên nhóm 25–34 đứng đầu cũng là kết quả mong đợi nếu cả hai nhóm dùng theo đúng tỷ lệ dân số, chưa cho thấy nhóm này dùng nhiều hơn bình quân; (3) Study4 phục vụ nhiều kỳ thi (TOEIC, IELTS, HSK, TOPIK, JLPT, THPT, SAT), Prep và IIG cũng đa kỳ thi, nên không tách được lưu lượng TOEIC; (4) bảng tuổi của Similarweb chỉ từ 18 tuổi trở lên, người dưới 18 không có mặt, và dữ liệu thiên về máy tính. Giới tính cũng lệch giữa các site: Study4 và Prep nghiêng nữ (58,55% và 56,87%), IIG và Ms Hoa nghiêng nam (51,84% và 52,24%), nghĩa là bốn site không có cùng tệp.

**Không có số cho app điện thoại.** Nhu cầu luyện TOEIC trên app (Santa, Lingoland, English Mastery, Labian) không nằm trong số Similarweb ở trên, và công cụ có số tuổi cho app (Sensor Tower, AppTweak) bị cấm theo luật repo. Review store công khai không đo tuổi: đọc lại 1.352 review ngày 03/11/2026, chỉ 18 review nhắc từ khoá sinh viên và 14 nhắc từ khoá đi làm (đếm regex, chưa kiểm tay).

**Bằng chứng gián tiếp về sinh viên.** ETS toàn cầu: 65,6% thí sinh TOEIC L&R từ 25 tuổi trở xuống và 58% là sinh viên toàn thời gian; nhưng đây là số toàn cầu, mẫu gồm nhiều nước (Trung Quốc có 71% làm toàn thời gian, Panama 92% sinh viên), không suy ra Việt Nam. Báo cáo thị trường 24/10 đã ghi lỗ hổng này: không tìm được tỷ lệ người dùng theo tuổi 18–24 và 25–34 cho nền tảng ở Việt Nam, chỉ có cơ cấu dân số.

**Điều đọc được.** Có hai hình ảnh khác nhau và chưa ghép lại được: lưu lượng web các nền tảng luyện thi ghi nhóm đông nhất là 25–34; quảng cáo và hạn nộp chuẩn đầu ra lại nói về sinh viên. Hai nguồn đo hai thứ khác nhau (ai vào website so với ai bị nhắm quảng cáo), nên không mâu thuẫn, nhưng cũng không xác nhận nhau.

### 3.2. Đối thủ nhắm tệp nào

**Quảng cáo.** Nhóm sinh viên và tân sinh viên là tệp trung tâm của quảng cáo trả phí: 17/37 video TOEIC, và hai đối thủ có lịch chạy bám đúng mùa sinh viên (Prep: "Back to School 09/2026", "tân sinh viên 2K8 10/2026", 13/19 thẻ mới tăng tốc tháng 10; Study4: "Lộ trình 650+ cấp tốc 10 tuần", đợt "tài trợ 41%" nhắm sinh viên năm 3–4, 12–24/10/2026). Anh Lê gọi theo khoá và trường (2K4, 2K5, ĐH Giao thông Vận tải). Người đi làm chỉ 4/37 video; đối thủ đã nhắm họ ít, nên báo cáo 24/10 ghi đây là khoảng trống.

**Định vị trên store và web.** Rộng hơn quảng cáo. Santa (không chạy quảng cáo TOEIC) nêu người đi làm bận, FDI, tiếp viên và mốc điểm cho từng nhóm; Prep nêu cả sinh viên chuẩn đầu ra và người đi làm bận; English Mastery nêu sinh viên tìm việc và người đi làm cần thăng tiến. Tức là nhóm người đi làm đang được nêu trong mô tả sản phẩm nhưng chưa được mua quảng cáo.

**Hai tệp phụ cần lưu ý.** (1) Học sinh 2k8–2k10 (sinh 2008–2010, tuổi 16–18 năm 2026): Prep nhắm 2K8 bằng học bổng, Study4 nhắm 2k9 và 2k10 bằng combo hoàn học phí theo xổ số. Người dưới 18 không phải người trả tiền chính theo luật brand safety của repo; báo cáo 24/10 xếp tệp này là tệp phụ. (2) Phụ huynh có con nhỏ (8/78), giáo viên (8/78) và học sinh THPT luyện IELTS (5/78) không thuộc TOEIC (0/37 mỗi nhóm).

**Hình thức tiếp cận.** Edmicro chạy 49/74 thẻ từ Page nhân vật hoặc hồ sơ cá nhân; Study4 chạy 28/42 thẻ từ 7 Page persona; creative UGC dạng bài Threads gắn "2k8" của Prep nhắm Gen Z. Đây là tệp trẻ, chạy bằng ngôn ngữ native.

### 3.3. Sự kiện in-app MTC — bản đồ năng lực

| Nguồn | Trạng thái | Đã kiểm | Vì sao không dùng được |
|---|---|---|---|
| Sự kiện trong app (GA4/BigQuery) | Chặn | `data_access.py --product MTC`: "chưa khai ga4_dataset, ga4_billing_project" | MTC `active: false`, chưa phát hành (tra store 24/10/2026) |
| Sổ event của PRD §11 | Có đặc tả, chưa phát hành nên chưa ghi lượt nào | PRD v1.0 (26/10/2026): 6 event `diagnostic_started`, `diagnostic_question_answered`, `diagnostic_completed`, `diagnostic_abandoned`, `plan_viewed`, `plan_goal_set` | Không event nào có trường tuổi hay nghề; `plan_goal_set` có `target` và `exam_date` (có thể suy ra người đang chạy hạn nộp) nhưng chưa ghi số nào |
| Banner thông báo bản 2.0.0 (hiển thị 20/11/2026, thay toàn bộ dữ liệu hiện tại) | Là creative, không phải dữ liệu | `Finalized/creative/…_brief.md`, `banner-nang-cap-spec.md` | Chỉ nói app có người dùng bản cũ sẽ nhận thông báo; không có số người dùng hay tuổi |
| Báo cáo kinh doanh nội bộ (report-dailies) | Chặn | Gọi `list_products`: "Bạn không có quyền xem báo cáo kinh doanh" | Cần admin gán quyền "Xem menu báo cáo kinh doanh" |
| App Store Connect, Play Console, Power BI, Singular | Chưa nối cho MTC | `data_access.py --product MTC` | Chưa khai app id/package; thiếu phiên Power BI trên máy này |

Nếu app bản cũ có người dùng thật, nguồn nhanh nhất để biết tuổi là: (a) quyền xem báo cáo kinh doanh trong report-dailies (xem doanh thu theo sản phẩm, không có tuổi), (b) khai `ga4_dataset` cho MTC khi phát hành, rồi thêm trường tuổi hoặc nghề vào `plan_goal_set` hoặc màn onboarding. Báo cáo này không làm các việc đó.

### 3.4. Ý nghĩa với giả thuyết "sinh viên là nhóm mục tiêu"

- Báo cáo kiểm định ngày 03/11 kết luận chưa đủ bằng chứng; số mới ở đây không đổi kết luận đó. Số Similarweb (25–34 đông nhất) không bác bỏ giả thuyết vì không phải tỷ trọng và không tách TOEIC; nó cũng không ủng hộ giả thuyết.
- Điểm có ích mới, sau khi kiểm lại ở mục 3.5: sinh viên là tệp được nhiều nhà quảng cáo nêu tên nhất trong các đối thủ đã đào sâu (6/9 nhà có quảng cáo TOEIC), nhưng chưa chứng minh được là tệp "có nhiều đối thủ mua quảng cáo nhất" theo chi tiêu hay số thẻ, vì thẻ Meta không gắn nhãn tệp nhắm. Người đi làm có 4/37 video và 0 thẻ TOEIC từ ba app chuyên TOEIC lớn (Santa, Lingoland, English Mastery). Giá thầu cao hơn ở tệp đông đối thủ là suy luận, chưa có số CPI.
- Phép kiểm trực tiếp vẫn là thử cùng nội dung cho hai tệp 18–24 và 25–34 và đo chi phí mỗi lượt cài.

### 3.5. Kiểm lại: "sinh viên là tệp có nhiều đối thủ mua quảng cáo nhất"

Kết luận kiểm lại: **đúng về hướng, chưa đủ để nói "nhất" theo chi tiêu hay số nhà quảng cáo.** Câu viết trước đó ("đông đối thủ nhất về chi phí truyền thông") vượt quá bằng chứng và đã được sửa ở mục 0 và 3.4.

| # | Phép kiểm | Kết quả | Kết luận |
|---|---|---|---|
| 1 | Đơn vị đếm của số 17/37 | Là số **video** trong mẫu 78 video tải được, mỗi video có thể có nhiều nhãn; không phải số nhà quảng cáo, số thẻ hay chi tiêu | 17/37 chưa trả lời "bao nhiêu đối thủ" |
| 2 | Sinh viên so với mất gốc | 17/37 và 15/37, chênh 2 video trên mẫu 37, hai nhãn chồng nhau (Edmicro: "người mất gốc cần chứng chỉ đầu ra", phần lớn là sinh viên theo review) | Gần như ngang, không đủ để nói sinh viên nhiều nhất |
| 3 | Đếm lại độc lập trên `manifest.csv` bằng từ khoá trong lời quảng cáo (không dùng lời thoại và khung hình): video TOEIC có từ khoá sinh viên / mất gốc / đi làm | 15 / 11 / 7 video; số nhà quảng cáo có tên: 11 / 7 / 4 | Cùng hướng với báo cáo 24/10 (sinh viên > mất gốc > đi làm) nhưng khác số (17/15/4); phép đếm của tôi chỉ đọc chữ trong lời quảng cáo nên thấp hơn ở nhãn mất gốc ⚠️ |
| 4 | Mẫu 78 video có đại diện cho người chi nhiều nhất không | Không. Nhiều nhà quảng cáo lớn **không có video nào** trong mẫu: Edmicro 74 thẻ, The TOEIC Lab 43, Study4 41, Zenlish 29, ZIM 17 | Nhãn tệp của họ phải lấy từ định vị và nhóm quảng cáo của hồ sơ đào sâu, không từ video |
| 5 | Thẻ Meta (số thẻ đang chạy) có gắn tệp nhắm không | Không. Meta Ad Library công khai không có tuổi hay tệp nhắm của quảng cáo ở Việt Nam; 288 thẻ Ms Hoa gồm cả "Ms Hoa Giao tiếp" 27 thẻ | Không thể cộng số thẻ theo tệp; "mua nhiều nhất" theo số thẻ hay tiền chưa đo được |
| 6 | Theo hồ sơ đào sâu, nhà quảng cáo TOEIC nào nêu sinh viên làm tệp chính trong quảng cáo | Study4 (10/10 thẻ của Page toeic.study4 có nhóm từ "ra trường/chuẩn đầu ra"), Prep, Ms Hoa, IIG, Anh Lê, Practice for TOEIC Test Pro: **6 trong 9** nhà có quảng cáo TOEIC (9 nhà: Ms Hoa, IIG, Study4, Prep, Edmicro, Anh Lê, Thầy Long, Zenlish, Test Pro; Edmicro nhắm mất gốc và chủ đề phỏng vấn/lương; Thầy Long chủ yếu lịch khai giảng; Zenlish không rõ tệp) | **Đây là bằng chứng ủng hộ rõ nhất:** phần lớn nhà quảng cáo TOEIC nêu sinh viên, mức tin 🟡 |
| 7 | Mua quảng cáo = có ngân sách | Không có số chi tiêu của bất kỳ nhà nào (Meta Ad Library VN không công bố chi tiêu; Google Ads Transparency chỉ cho số quảng cáo) | Chưa kết luận được "mua nhiều nhất" theo tiền |

**Câu phát biểu nên dùng:** "Trong các đối thủ có quảng cáo TOEIC, sinh viên là tệp được nêu tên nhiều nhất (6/9 nhà; 17/37 video, sát nhãn mất gốc 15/37); chi tiêu và số thẻ theo tệp chưa đo được."

### 3.6. Vì sao người đi làm ít được nhắm trong quảng cáo TOEIC — bằng chứng theo từng lý do

Không đối thủ nào công bố lý do chọn tệp, nên đây là các giả thuyết xếp theo mức tin, mỗi giả thuyết kèm số. "Ít" chỉ đúng khi đếm quảng cáo TOEIC: 4/37 video (10,8%) so với 17/37 của sinh viên, gấp 4,25 lần. Đếm toàn mẫu 78 video thì 15 video nhắm người đi làm so với 20 của sinh viên, chênh chỉ 1,33 lần.

| # | Lý do (giả thuyết) | Số liệu | Nhãn · mức tin |
|---|---|---|---|
| 1 | Người đi làm đang bị nhắm nhiều, nhưng bởi sản phẩm lân cận (tiếng Anh giao tiếp), không phải TOEIC | 11/15 video nhắm người đi làm không phải TOEIC (15 − 4); với sinh viên là 3/20 (20 − 17). Tỷ lệ video nhắm tệp đó mà là TOEIC: sinh viên 85%, người đi làm 26,7%. Đếm lại bằng từ khoá lời quảng cáo cho 8/15 video người đi làm là không TOEIC (Ms Hoa Giao tiếp 3, Liam English 2, Kyna 2, Hireme 1) | B · 🟡 (đếm tay) |
| 2 | Nhu cầu của sinh viên dồn theo hạn nộp chung, gọi tên được bằng trường và khoá; hạn của người đi làm rời rạc theo từng người | Khung nộp của trường theo đợt chung: tháng 12–giữa tháng 1, 4–đầu tháng 6, 7–giữa tháng 9, giữa tháng 11 (TMU 09–22/11/2026) [season-10..16]. Đối thủ gọi tên theo khoá/trường: Anh Lê (2K4, 2K5, ĐH GTVT), Prep (tân sinh viên 2K8; 13/19 thẻ mới tăng tốc tháng 10), Study4 (10/10 thẻ Page toeic.study4 có từ "ra trường/chuẩn đầu ra"). Không có mốc tương đương cho người đi làm: 0/37 video dùng góc "điểm còn hạn kịp nộp hồ sơ" | B · 🟡 |
| 3 | Số người cần theo lệnh bắt buộc của sinh viên lớn hơn, người đi làm cần theo ngưỡng thấp | 313.572 người tốt nghiệp/năm [demand-19]; IIG nêu 130 trường dùng TOEIC đầu ra (tự công bố ⚠️). Phía người đi làm: trung vị ngưỡng tuyển dụng 550 với 48,3% tin đặt 450–595 [demand-21..22]; điểm TB thí sinh VN 2025 là 576 (ETS), cao hơn trung vị 550. Toàn cầu 58% thí sinh là sinh viên, 30–31% làm toàn thời gian (ETS, không phải số VN) | A/B · ⚠️ (điểm TB là mẫu tự chọn, không suy ra người đi làm đã đủ điểm) |
| 4 | Người đi làm được tiếp cận qua kênh bán hàng trực tiếp, không nằm trong mẫu video | B2B: Prep Business từ 100.000đ/tháng; IIG Academy bán khoá cho doanh nghiệp và nhà trường; New Ocean vinh danh "Đại sứ TOEIC" nhân viên 975/990 (17/09/2026) [channel-25] [channel-26]. Trong 78 video chỉ có 3 video "Hợp tác B2B/đặt hàng" và 0/37 là TOEIC | B · 🟡 |
| 5 | Những đối thủ nêu người đi làm trong định vị lại là những nhà không mua quảng cáo | Santa (nêu người đi làm bận, FDI, tiếp viên), Lingoland, English Mastery (nêu sinh viên tìm việc và người đi làm), Labian: 0 thẻ TOEIC mỗi app; Practice for TOEIC Test Pro 2 thẻ | B · 🟡 |
| 6 | Mô hình bán của trung tâm (gọi tư vấn, lớp giờ cố định) kém hợp người đi làm bận | 9/37 video TOEIC dẫn về form, inbox hoặc nhắn tin, 0/37 cho làm bài ngay không cần số điện thoại; review chê CSKH gọi dồn dập ("Không khác gì đi đòi nợ"); người đi làm có ~2,5 giờ/tối (1 lời kể). Giá lớp Ms Hoa từ 5,7 triệu = 62% thu nhập bình quân tháng quý III/2026 (9,2 triệu; tự tính), IIG TOEIC LIVE 550+ 7.690.000đ = 84% | B/C · ⚠️ (suy luận, một lời kể) |

**Phần còn thiếu để xếp hạng các lý do:** chi phí mỗi lượt cài hoặc mỗi lượt đăng ký theo tệp của bất kỳ đối thủ nào (không công khai). Báo cáo 24/10 đã đặt điều kiện: người đi làm chỉ đáng thử nếu CPI không cao hơn 1,5 lần tệp sinh viên mà tỷ lệ trả phí cao hơn.

## 4. Note

| Mục | Nội dung |
|---|---|
| Đã kiểm | Mở trang Similarweb ngày 03/11/2026 cho 5 website: study4.com, prepedu.com, iigvietnam.com, anhngumshoa.com có số; anhletoeic.vn trả trang chung của Similarweb, không có số nên không dùng. Sổ 78 quảng cáo: 78 dòng khớp bảng đối tượng của báo cáo 24/10. Dữ liệu nội bộ MTC: bảng 3.3. |
| Sai lệch cần biết | Similarweb là ước lượng từ mẫu lưu lượng, không có số tuyệt đối trên trang công khai; không in phần trăm từng nhóm tuổi; bảng tuổi bắt đầu từ 18; hai cột phần trăm của bảng nước trên trang không có nhãn nên chỉ lấy cột đầu (Việt Nam là nước đứng đầu). Số quảng cáo là đếm tay trên thẻ tải được. Số ETS là toàn cầu. |
| Gap 1 — tuổi theo từng website/app | Không có số phần trăm theo tuổi cho bất kỳ app TOEIC nào. Trường cần: tuổi người dùng theo nền tảng; nguồn có thể có: Similarweb có trả phí (MCP Similarweb đang chờ cấp quyền, chưa dùng), khảo sát Migii. Sensor Tower/AppTweak bị cấm theo luật repo, không tính là cách chưa thử. |
| Gap 2 — tuổi người dùng MTC | Không có; MTC chưa phát hành, GA4 chưa nối. Xem bảng 3.3. |
| Gap 3 — tuổi thật mà Meta nhắm | Thư viện quảng cáo Meta không công bố tuổi nhắm của quảng cáo ở Việt Nam, nên tuổi nhắm của đối thủ chỉ suy từ nội dung quảng cáo, không phải từ cài đặt tệp. |
| Brand safety | Không dùng góc tôn giáo, LGBTQ+, hôn nhân; không coi người dưới 18 là người trả tiền chính (tệp 2k9–2k10 chỉ ghi nhận như hành vi của đối thủ). |

## Phụ lục — Địa chỉ nguồn đầy đủ

```
Similarweb — study4.com (tháng 09/2026, mở 03/11/2026): https://www.similarweb.com/website/study4.com/
Similarweb — prepedu.com: https://www.similarweb.com/website/prepedu.com/
Similarweb — iigvietnam.com: https://www.similarweb.com/website/iigvietnam.com/
Similarweb — anhngumshoa.com: https://www.similarweb.com/website/anhngumshoa.com/
Không dùng (trang trả nội dung chung, không có số): https://www.similarweb.com/website/anhletoeic.vn/
ETS — 2025 Report on Test Takers Worldwide, TOEIC L&R: https://ets.org/pdfs/toeic/toeic-listening-reading-report-test-takers-worldwide.pdf
Các nguồn còn lại: Sổ nguồn của báo cáo vn_research_all_20261024_toeic-market-learner_2026-10.md và báo cáo đối thủ cùng ngày
```
