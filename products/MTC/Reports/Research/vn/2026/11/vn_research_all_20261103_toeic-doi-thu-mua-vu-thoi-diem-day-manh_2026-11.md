# Báo cáo nghiên cứu thị trường ôn thi TOEIC

**Sản phẩm:** Migii TOEIC (MTC)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** researcher (tổng hợp và đối chiếu lại số đã kiểm của 2 báo cáo 24/10/2026 và 3 báo cáo 03/11/2026 của nhánh MTC; không kéo dữ liệu mới)
**Period so sánh:** không có PoP/YoY của MTC; lịch thi IIG 11/2025–10/2026, chỉ số tìm kiếm Google Trends trung bình 2022–2025, quảng cáo đối thủ đang chạy ngày 24/10/2026
**Nguồn dữ liệu:** báo cáo thị trường và báo cáo đối thủ ngày 24/10/2026, báo cáo chân dung ngày 03/11/2026 của nhánh MTC (mã `[season-xx]` là mã trong Sổ nguồn báo cáo thị trường); địa chỉ đầy đủ ở Phụ lục
**Scope:** Việt Nam, mọi sản phẩm người học dùng để ôn TOEIC (app, web, trung tâm, KOL, đơn vị tổ chức thi, app tiếng Anh tổng quát). LÀ: định nghĩa lớp đối thủ, mùa học và mùa thi, thời điểm đề xuất cho UA, in-app, social. KHÔNG PHẢI: số tải hay doanh thu ước tính của đối thủ (không dùng Sensor Tower/AppTweak), số liệu người dùng thật của MTC (`active: false`; GA4, ASC, Play chưa nối: `data_access.py --product MTC`).

> **Nhãn nguồn:** **A** = tổ chức công bố (IIG, trường, Google Trends) · **B** = dữ liệu thu thập trong repo đã đối chiếu · **C** = lời kể người học. **Mức tin:** ✅ khớp nguồn gốc · 🟡 khớp nhưng gián tiếp hoặc mẫu nhỏ · ⚠️ tín hiệu, không suy ra tỷ trọng.

## Tổng quan cho supervisor (đọc phần này trước)

**Kết luận ngắn: đối thủ trực tiếp là app và web chuyên TOEIC, cạnh tranh gián tiếp chi tiền quảng cáo nhiều nhất là trung tâm và đơn vị tổ chức thi. Nhu cầu học cao nhất tháng 6–9, ca thi nhiều nhất tháng 5 và tháng 7, hạn nộp chứng chỉ gom thành 4 cụm trong năm. Thời điểm chính để đẩy mạnh: 15/02–31/05, 01/06–30/09 và 15/10–25/12; dừng chi trả tiền trong tuần Tết.**

**Tóm tắt**

| Mục | Nội dung |
|---|---|
| **Đối thủ** | Trực tiếp: app và web chuyên TOEIC (Study4, Santa, Lingoland, English Mastery, Prep) · Gián tiếp: trung tâm, đơn vị tổ chức thi, KOL (Ms Hoa 288 thẻ quảng cáo, IIG 116) · Thay thế xa: ELSA Speak, 4English, VSTEP, IELTS · Họ nhắm ai: sinh viên cần chuẩn đầu ra là nhóm chính (17/37 video TOEIC), người đi làm là nhóm phụ (4/37) |
| **Mùa vụ** | Học cao nhất T6–T9 (T7: 127, trung bình năm = 100) · ca thi nhiều nhất T5 (284) và T7 (262) · thấp nhất T1 (64) và tuần Tết · 4 cụm hạn nộp: T12–giữa T1, T4–đầu T6, T7–giữa T9, giữa T11 |
| **Thời điểm đẩy mạnh** | A 15/02–31/05 thử hai nhóm tuổi · B 01/06–30/09 tăng tốc · C 15/10–25/12 giữ vừa · D 25/01–14/02 (Tết) dừng chi trả tiền |

| Kênh | Việc chính | Khi nào |
|---|---|---|
| **UA** | Thử cùng nội dung cho 18–24 và 25–34 (≥300 lượt cài mỗi nhóm), rồi tăng tốc theo kết quả | A, B; C vừa; D dừng |
| **In-app** | Màn khai mục tiêu (điểm, hạn); **thanh tiến độ học** để người dùng thấy tiến bộ; nhắc theo lộ trình ngược từ hạn | Sẵn trước cửa sổ A |
| **Social** | "Kịp hạn nộp" T3–T5 và T11–T12; lịch thi T7–T8; tựu trường T8–T9; tân sinh viên T9–T10 | Theo tháng |

Chi tiết ở ba phần bên dưới: nghiên cứu thị trường, nghiên cứu đối thủ, đề xuất.

---

## Phần 1. Nghiên cứu thị trường

- **Mùa vụ:** học và thi lệch nhau. Lượng tìm cao nhất T7–T9; ca thi IIG đông nhất T5 và T7 (2026), T8 (2025); hạn nộp chứng chỉ rơi vào 4 cụm. Dữ liệu IIG là số ca mở, không phải số thí sinh (báo cáo 24/10).

### 1.1. Tóm lược mùa học và mùa thi

| Mùa | Khi nào | Số đo |
|---|---|---|
| **Cao điểm học** | Tháng 6–9 | Lượng tìm "toeic" so với trung bình năm: T7 127, T9 120, T8 118, T6 107 (🟡) |
| **Mùa thấp** | Tháng 11–1 và tuần Tết | T11 94, T12 82, T1 64; tuần Tết thấp nhất 31–36% trung bình năm (⚠️) |
| **Mùa thi đông** | Tháng 5 và tháng 7 | Ca thi IIG 3 thành phố 11/2025–10/2026: T5 284, T7 262; T4, T6, T8, T12 ngang nhau 238–241; T6–T8/2025 cao hơn (335, 340, 379); thấp nhất T2 129 (Tết) |
| **Cụm hạn nộp chứng chỉ** | 4 cụm | Tháng 12–giữa tháng 1 · tháng 4–đầu tháng 6 · tháng 7–giữa tháng 9 · giữa tháng 11 (13 trường) |
| **Mốc khác** | Tuyển dụng, tuyển sinh | Lượng tìm "tuyển dụng" đỉnh ngay sau Tết (T2–T3); tân sinh viên T9–T10; mùa tựu trường T8–T9 |

### 1.2. Bảng 12 tháng

| Tháng | Chỉ số tìm "toeic" (TB năm = 100, TB 2022–2025) | Ca thi IIG 3 thành phố (11/2025–10/2026) | Mốc hạn nộp, sự kiện | Mùa |
|---|---|---|---|---|
| T1 | 64 | 209 | Cụm T12–giữa T1 (IUH 15/12–13/01; HCMUTE đợt 2 19–31/01; ĐH Ngoại ngữ ĐN T12–tuần 2 T1) | Thấp nhất |
| T2 | 99 | 129 (Tết) | Tết Bính Ngọ: IIG nghỉ 13–22/02/2026; tuyển dụng đỉnh T2–T3 | Trung bình, tuần Tết thấp |
| T3 | 103 | 220 | IUH xét TN T3; tuyển dụng đỉnh T3 (2024, 2026) | Trung bình |
| T4 | 87 | 239 | UEH VLVH 06–20/04; mở cụm T4–đầu T6 | Thấp |
| T5 | 97 | 284 (cao nhất) | PTIT 04–17/05; HCMUTE đợt 3 | Trung bình, thi đông |
| T6 | 107 | 241 | HCMUE 30/5–02/6 (xác minh 05–12/6); IUH hạn 23/06 (2025) | Cao |
| T7 | 127 (cao nhất) | 262 | PTIT 13/7–02/8; IUH Khoa Ngoại ngữ xét TN T7 | Cao nhất |
| T8 | 118 | 238 | HCMUTE trước 24/8; IUH CNTT 21/8–21/9; tựu trường | Cao |
| T9 | 120 | 217 | Cụm T7–giữa T9; TMU xét TN T9; tân sinh viên | Cao |
| T10 | 102 | 187 | Tân sinh viên; xét TN T10 (IUH Khoa Ngoại ngữ); đối thủ tăng quảng cáo | Trung bình |
| T11 | 94 | 215 | TMU nhận chứng chỉ 09–22/11/2026; PTIT đợt 11–12/2025 | Thấp |
| T12 | 82 | 238 | IUH Viện TC-KT mở 15/12; TMU xét TN T12 | Thấp |

Cách đọc: chỉ số tìm kiếm là Google Trends VN từ khoá "toeic", trung bình 2022–2025 (🟡, tín hiệu quan tâm, không phải số người học). Ca thi là số chỗ thi IIG mở ở Hà Nội, TP.HCM, Đà Nẵng, không phải số thí sinh; API không còn dữ liệu trước 21/04/2025, và YoY trong báo cáo gốc có sai số do dòng trùng ca (`[season-06]` ⚠️). Tháng đỉnh theo năm: T7 (2022, 2023, 2025), T9 (2024), T6 (2026) (`[season-25]`).

### 1.3. Mùa thi

- **Ca thi nhiều nhất:** T5/2026 (284 ca), T7/2026 (262 ca); năm trước T8/2025 (379 ca). Ít nhất T2/2026 (129 ca, 18 ngày thi) và T10/2026 (187 ca) [season-02] (✅).
- **Nghỉ lễ:** không có ca TOEIC nào từ 14/02 đến 23/02/2026 (10 ngày); 30/4–03/5 và 30/8–02/9/2026 trống 4 ngày [season-03, season-04] (🟡).
- **Ca tối mùa hè:** 2025 mở thêm ca từ 17:00: 71 (T5), 60 (T7), 83 (T8); từ T12/2025 đến T4/2026 không có ca tối [season-05] (🟡). Tín hiệu người đi làm thi vào mùa hè.
- **Đơn vị khác:** ĐH Hàng hải có 19 ngày thi trong 2026, tháng nào cũng 1–2 ngày; đăng ký đóng 10–11 ngày trước ngày thi [season-07]. Trung tâm CLC Bách Khoa Hà Nội thi 08 và 22/11/2026, hạn đăng ký 9 ngày trước ngày thi [season-08].
- **4 cụm hạn nộp** (13 trường): T12–giữa T1; T4–đầu T6; T7–giữa T9; giữa T11. Một số trường hậu kiểm hằng tháng (Bách Khoa Hà Nội chốt ngày 20 hằng tháng; VNU-SIS hằng tháng) [season-09, season-19]. Chứng chỉ phải còn hạn 2 năm tại ngày nộp ở ĐH Ngoại ngữ ĐN [season-10].
- **Kết quả Nói–Viết** trả sau 16 ngày ở Hà Nội, 3 tuần ở TP.HCM `[exam-16]`: người cần 4 kỹ năng phải thi sớm hơn hạn nộp ít nhất 3 tuần.

### 1.4. Mùa học

- **Lượng tìm kiếm:** cao nhất T7 (127), T9 (120), T8 (118), T6 (107); thấp nhất T1 (64) và tuần Tết (18–23 điểm, bằng 31–36% trung bình năm) [season-23, season-24].
- **Thời gian ôn trước thi:** từ 3 tuần (hơn 2 tiếng mỗi ngày) đến 3 tháng, theo review Lingoland trên Google Play năm 2022 [season-28] (⚠️, 2 lời kể, một app). Cần đo lại bằng số liệu MTC.
- **Hệ quả cho thời điểm UA:** người học cần được chạm trước hạn 3 tuần–3 tháng. Từ hạn cuối của từng cụm, cửa sổ chạm là: hạn 22/11 (TMU): 22/08–01/11; hạn ≈15/01: 15/10–25/12; hạn ≈05/06: 05/03–15/05; hạn ≈15/09: 15/06–25/08. Hạn là ngày cuối khung nộp theo bảng 13 trường; đây là suy luận, mức tin ⚠️.
- **Điểm cần biết:** tháng 4 (87) và tháng 11 (94) thấp hơn trung bình năm nhưng nằm trước hoặc ngay trong các cụm hạn, nên chỉ số tìm kiếm đo mức quan tâm chung, không đo người đang chạy hạn. Chỉ số theo tháng chưa tách sinh viên và người đi làm (Google Trends tổng).

## Phần 2. Nghiên cứu đối thủ

- **Đối thủ:** danh sách 58 mục trong bảng so sánh chéo của báo cáo 24/10 (tiêu đề báo cáo ghi 59): 25 mục tầng A (app và web chuyên TOEIC), 23 mục tầng B (trung tâm, đơn vị tổ chức thi, KOL, kênh miễn phí), 10 mục tầng C (app tiếng Anh tổng quát, chứng chỉ thay thế). Báo cáo này đặt tên lại: A = trực tiếp, B = gián tiếp, C = thay thế xa.

### 2.1. Ba lớp đối thủ và đối tượng họ nhắm

| Lớp | Là ai | Vì sao xếp lớp này | Đối thủ tiêu biểu (số công khai, 24/10/2026) |
|---|---|---|---|
| **Trực tiếp** | App và web chuyên TOEIC tự học | Cùng việc cần làm, cùng thiết bị, cùng cách học | **Study4** (web 562.791 lượt cho một đề; app Android ra 09/10/2026), **Santa** (Play 1.000.000+ lượt tải, số toàn cầu), **Lingoland** (hạng #1 "luyện thi toeic" trên Play), **English Mastery** (iOS VN 18.088 đánh giá), **Prep** (nhóm 4 kỹ năng, giá cao) |
| **Gián tiếp** | Trung tâm, đơn vị tổ chức thi, KOL, kênh miễn phí | Cùng việc cần làm, khác cách (có giáo viên hoặc miễn phí) | **Ms Hoa** 288 thẻ quảng cáo TOEIC, **IIG** 116, **Edmicro**, **Thầy Long** 51; Anh Lê (YouTube 194.000 sub), nhóm Facebook Toeic Practice Club |
| **Thay thế xa** | App tiếng Anh tổng quát và chứng chỉ khác | Tranh thời gian, ngân sách hoặc thay mục đích dùng TOEIC | ELSA Speak, 4English, Duolingo, Quizlet; VSTEP (lượng tìm tăng 25,1%), IELTS (gấp khoảng 3,7 lần lượng tìm TOEIC) |

- **Đe doạ cao nhất:** Study4, Santa, Lingoland, English Mastery; Prep ở nhóm 4 kỹ năng. Nói–Viết có AI chấm không còn là khoảng trống: Prep, Study4, Lingoland, Test Pro, Edmicro đã có.
- **Ai chi quảng cáo:** trung tâm và đơn vị tổ chức thi; app chuyên TOEIC gần như không chạy (Santa, Lingoland, English Mastery, Labian: 0 thẻ).

**Đối tượng đối thủ nhắm** (37 video TOEIC đang chạy ngày 24/10/2026, mẫu 78 video; một video có thể có nhiều nhãn; n=37)

| Đối tượng | Số video |
|---|---|
| Sinh viên, tân sinh viên (chuẩn đầu ra) | 17 |
| Mất gốc, người mới | 15 |
| Chung, không nêu | 9 |
| Người đi làm | 4 |
| Học sinh | 3 |

| Đối thủ | Đối tượng chính họ nhắm | Nhóm phụ và bằng chứng |
|---|---|---|
| Ms Hoa | **Sinh viên năm 3–4 cần chứng chỉ ra trường, xin việc** | Mất gốc; người đi làm muốn thăng tiến. Form tư vấn chia 6 nhóm (phụ huynh, học sinh cấp 2, cấp 3, sinh viên năm 1–2, năm 3–4, người đi làm); lợi ích nêu: đáp ứng đầu ra đại học, miễn học phần |
| Prep | **Sinh viên cần chuẩn đầu ra 600–650** | Người đi làm bận, người cần Nói–Viết; kênh phụ tân sinh viên qua học bổng PrepUp |
| Study4 | Người tự học thi chứng chỉ, nhiều kỳ thi | Người viết review tự nhận là sinh viên, người đi làm bận, người mới ra trường xin việc; khoá Nghe–Đọc 450 → 650 → 800+, Nói–Viết 240–300+ |
| Edmicro | **Người mất gốc cần chứng chỉ đầu ra (phần lớn là sinh viên)** | Người đi làm; video viral nhất về phỏng vấn, đàm phán lương; bản Nói–Viết cho người đã có Nghe–Đọc từ 400 |
| Anh Lê TOEIC | **Sinh viên cần điểm để ra trường** | Người đi làm; khoá "dưới 300 → 500+", "mất căn bản → 600+"; sinh viên trường yêu cầu TOEIC 4 kỹ năng |
| IIG | Mất gốc, mọi trình độ | Học sinh, sinh viên, người đi làm; B2B doanh nghiệp và nhà trường; mục tiêu 450+ đến 800+ |
| English Mastery | Sinh viên (tìm việc) và người đi làm (thăng tiến) | Mô tả Play ghi nguyên văn hai nhóm này |
| Santa | Người tự học mọi mục đích, không nhắm riêng một nhóm | 4 mục đích: chuẩn đầu ra (450–700), xin việc văn phòng (550–750), tiếp viên hàng không (500–680), FDI (từ 750); người dùng tự khai: lần đầu thi, mất gốc, kẹt 600–800, đi làm bận |
| Lingoland, Labian, Test Pro | Người tự ôn mọi trình độ | Lingoland không nhắm riêng chuẩn đầu ra hay nhóm ngành (review: học sinh, sinh viên nhạy giá); Labian: mục tiêu 450–750+ trong 1–3 tháng; Test Pro: giao diện tiếng Anh, nhiều quốc tịch |

Nguồn: báo cáo đối thủ 24/10/2026, bảng "Đối tượng nhắm" và dòng "Người dùng mục tiêu" của từng hồ sơ. Nhãn đối tượng do researcher gắn thủ công, không phải số đo của nền tảng. MTC chọn sinh viên là đi vào đúng nhóm đối thủ đang nhắm nhiều nhất; không video nào (0/37) dùng góc "điểm còn hạn để kịp nộp".

### 2.2. Tiêu chí phân lớp

| Lớp | Câu hỏi phân loại | Ví dụ không thuộc lớp |
|---|---|---|
| Trực tiếp | Người học dùng nó để luyện đề và học TOEIC trên điện thoại hoặc web, không cần giáo viên? | Trung tâm có lớp (lớp gián tiếp) |
| Gián tiếp | Người học dùng nó cho đúng việc ôn TOEIC nhưng bằng giáo viên, lớp, video miễn phí hoặc đơn vị ra đề? | App tiếng Anh tổng quát (lớp thay thế xa) |
| Thay thế xa | Người học dùng nó cho việc khác (giao tiếp, từ vựng chung, chứng chỉ khác) nhưng tranh thời gian và ngân sách? | Trung tâm TOEIC chuyên |

IIG vừa là đơn vị tổ chức thi vừa có app luyện thi (Play 10.000+ lượt tải, 3,07★ trên Play, 3,85★ trên iOS), xếp gián tiếp vì uy tín và quảng cáo đến từ vai trò đơn vị ra đề.

### 2.3. Lớp trực tiếp: app và web chuyên TOEIC

| Đối thủ | Loại | Quy mô công khai (24/10/2026) | Giá | Vị thế |
|---|---|---|---|---|
| Santa | App chuyên TOEIC, Hàn Quốc | Play VN 1.000.000+ lượt tải (số toàn cầu); 4,54★/30.515 đánh giá; hạng #7 "toeic" | Gói năm iOS 899.000đ; 90 ngày 499.000đ | App chuyên TOEIC lớn nhất tại VN; chỉ hỗ trợ Nghe–Đọc |
| Study4 | Web luyện đề + khoá online, mới ra app | Web 562.791 lượt cho một đề; TikTok 529.900 follower; app Android phát hành 09/10/2026 (mốc 100+) | Complete TOEIC 1.050.000đ; Combo 4 kỹ năng 1.650.000đ | Dẫn thói quen luyện đề; chạy quảng cáo qua trang dạng nhân vật |
| Prep | App/web đa kỳ thi, mảng TOEIC 4 kỹ năng | Play 100.000+ (386.018 lượt tải thật); 4,74★/4.706 đánh giá; iOS 6.549 đánh giá | 4 kỹ năng nền tảng 1.000.000đ; PRO 365 ngày 3.600.000đ | Dẫn nhóm 4 kỹ năng, có cam kết đầu ra, AI chấm Speaking, Writing |
| Lingoland | App chuyên TOEIC, Việt Nam | Play 100.000+ (210.345); hạng #1 "luyện thi toeic" trên Play | iOS 1 năm 299.000–469.000đ; trọn đời 539.000–599.000đ | Cùng mô hình gần nhất với một app Migii; AI chấm S&W từ 20/11/2025 |
| Cụm English Mastery | 4–6 app chuyên TOEIC | iOS VN 18.088 đánh giá (nhiều nhất nhóm); Play 100.000+ | iOS 399.000đ/năm; trọn đời 599.000đ | Phủ nhiều vị trí tìm kiếm trên cả hai store |
| Cụm Labian Labs, Test Pro, TvTroid, 990 TOEIC, nopnog | App chuyên TOEIC quy mô nhỏ hơn | Mốc Play 5.000+ đến 100.000+ | 79.000–1.149.000đ/năm | Giữ từ khoá lõi; nopnog định vị lộ trình theo điểm mục tiêu 450/600/750/900+ |

Tầng A còn nhóm app nhỏ 2025–2026: App Store VN có khoảng 25 app TOEIC 0 đánh giá ra mắt trong 2025–2026; 28/51 app có "TOEIC" trong tên trên Play VN ra đời từ 2025. Rào cản gia nhập thấp, cạnh tranh ASO tăng.

### 2.4. Lớp gián tiếp: trung tâm, đơn vị tổ chức thi, KOL, kênh miễn phí

| Nhóm | Đại diện | Số đo công khai | Họ cạnh tranh về gì |
|---|---|---|---|
| Trung tâm chạy quảng cáo | Ms Hoa (IMAP), Thầy Long, The TOEIC Lab, Zenlish | Ms Hoa 288 thẻ quảng cáo TOEIC, chạy liên tục từ 08/04/2025; Thầy Long 51 thẻ; Zenlish nhắm theo từng trường (PTIT, Bách Khoa) | Chuẩn đầu ra sinh viên, cam kết đầu ra bằng hợp đồng; giá 2,8–25 triệu đồng mỗi lộ trình |
| Đơn vị tổ chức thi | IIG Việt Nam | 116 thẻ quảng cáo TOEIC, chạy từ 22/08/2025; thông điệp "chính thống" | Uy tín đơn vị ra đề; chương trình hỗ trợ sinh viên từ 03/2026 |
| Nền tảng khoá online | Edmicro, Study4 (khoá), Prep (khoá) | Edmicro 799.000đ trọn đời có AI chấm; quảng cáo từ 07/08/2026 | Giá khoá 0,5–1,75 triệu đồng |
| KOL, giáo viên | Anh Lê TOEIC (YouTube 194.000 sub), Ms Thắm (86.000 sub), nhóm bán lớp qua livestream | Anh Lê: 55 video trong top 50 của 8 truy vấn YouTube chính | Thời gian học và nguồn tự học miễn phí; cũng là ứng viên hợp tác |
| Kênh miễn phí | Toeic Practice Club (Facebook, ⚠️ 466,8K–480.000 thành viên), TOEIC mỗi ngày (Facebook 255.594), YouTube miễn phí | Ngày không ghi ở nguồn cho nhóm Facebook | Thay thế miễn phí cho luyện nghe, Part 5, từ vựng 600 |

Ai chi tiền quảng cáo: Ms Hoa 288, IIG 116, Edmicro 74, Thầy Long 51, Study4 42, Prep 27 (số thẻ tải được khi cuộn thư viện quảng cáo Meta ngày 24/10/2026; Chốt báo cáo 24/10). Báo cáo gốc ghi Edmicro 74 thẻ (16 trang) ở Chốt và 47 thẻ (5 trang) ở Phụ lục B; số khác nhau do cách gộp trang, chưa thống nhất trong báo cáo gốc.

### 2.5. Lớp thay thế xa

| Nhóm | Đại diện | Số đo | Tác động lên MTC |
|---|---|---|---|
| App tiếng Anh tổng quát | ELSA Speak (Play 10.000.000+ tải), 4English (1.000.000+), Duolingo (iOS VN 773.598 đánh giá), Quizlet | ELSA có mặt 16/17 từ khoá TOEIC trên iOS | Tranh thời gian học hằng ngày và ngân sách; ELSA thay phần luyện nói |
| Chứng chỉ thay thế | VSTEP, IELTS, EnglishScore | Lượng tìm "vstep" tăng 25,1% trong 12 tháng; "ielts" gấp khoảng 3,7 lần "toeic" | Thu hẹp nhu cầu TOEIC ở chuẩn đầu ra; khu vực công bỏ yêu cầu chứng chỉ từ 01/8/2021 |

### 2.6. Lịch đối thủ đang chạy (quan sát, 24/10/2026)

| Đối thủ | Quan sát | Mốc | Dùng cho MTC thế nào |
|---|---|---|---|
| Ms Hoa | 288 thẻ quảng cáo TOEIC chạy liên tục từ 08/04/2025; góc chuẩn đầu ra sinh viên, cấp tốc | 04/2025 → 10/2026 | Dữ liệu đã tải không có tháng nghỉ; không đối đầu bằng ngân sách |
| IIG | 116 thẻ từ 22/08/2025; nội dung TikTok "lịch thi tháng 8" 4.792 lượt (7,1 lần trung vị kênh), "tập đoàn yêu cầu bao nhiêu điểm TOEIC" 26.600 lượt (39,3 lần trung vị) | 07–10/2026 | Nội dung theo mốc lịch thi và yêu cầu tuyển dụng được xem nhiều hơn trung vị kênh của chính IIG (tín hiệu một kênh) |
| Prep | Chuỗi tựu trường 09/2026, tân sinh viên 10/2026; 13/19 thẻ mới trong T10/2026; hoàn học phí chặng 600+/800+ áp dụng 01/08–31/12/2026 | 08–12/2026 | Cửa sổ C đã có đối thủ chạy; tránh khan hiếm mơ hồ ("50 slots", không ngày cụ thể) |
| Thầy Long | 51 thẻ 21/07 → 22/10/2026, chủ yếu lịch khai giảng theo cơ sở | 07–10/2026 | Trung tâm chạy theo lịch khai giảng |
| The TOEIC Lab | 43 thẻ 25/09 → 23/10/2026, tăng trong T10/2026; thông điệp "bận vẫn chinh phục 700+" | 09–10/2026 | Nhắm cả người đi làm và sinh viên |
| Edmicro | Thẻ từ 07/08/2026; trang dạng nhân vật review | 08–10/2026 | Không dùng trang giả danh người học |
| Study4 | App Android 09/10/2026; TikTok chỉ 1 video trong 90 ngày, 0 video T8–T9/2026 | 10/2026 | Study4 chuyển sang mobile đúng cửa sổ C |

Góc chưa ai dùng: 0/37 video quảng cáo TOEIC đối thủ dùng góc "điểm còn hạn để kịp nộp hồ sơ" (báo cáo 24/10, mục 3).

## Phần 3. Đề xuất

- **Thời điểm đẩy mạnh:** 3 cửa sổ (15/02–31/05, 01/06–30/09, 15/10–25/12) và 1 cửa sổ dừng (Tết). Đây là đề xuất suy từ số liệu, chưa có số của MTC để kiểm.
- **Rủi ro lớn nhất:** quảng cáo ngành đang dồn ở cửa sổ C; Prep có 13/19 thẻ mới trong T10/2026 và The TOEIC Lab tăng quảng cáo từ 25/09/2026. Giá thầu có thể cao hơn ở cửa sổ này; chi phí mỗi lượt cài của MTC chưa có số.

### 3.1. Bốn cửa sổ đẩy mạnh (đề xuất của researcher)

| Cửa sổ | Thời gian | Lý do | UA | In-app | Social |
|---|---|---|---|---|---|
| **A · Nhóm hạn T4–T6 và tuyển dụng sau Tết** | 15/02–31/05/2027 | Ôn 3 tuần–3 tháng trước cụm hạn T4–đầu T6; tuyển dụng đỉnh T2–T3 | Thử so sánh hai nhóm tuổi, ≥300 lượt cài mỗi nhóm | Khai ngày thi và hạn ở onboarding; thanh tiến độ học; nhắc theo lộ trình ngược từ hạn; đo thời gian từ cài đặt đến ngày thi | Góc "kịp hạn nộp" T3–T5; góc hồ sơ cho người đi làm T2–T3 |
| **B · Cao điểm** | 01/06–30/09/2027 | Lượng tìm cao nhất năm; cụm hạn T7–giữa T9; tựu trường; tân sinh viên | Tăng tốc ngân sách khi cửa sổ A đã cho chi phí mỗi lượt cài và giữ chân ngày 7 | Gói theo chu kỳ 90 ngày; thu phiếu điểm thật hậu các đợt thi | Lịch thi tháng 8–9, tựu trường T8–T9, tân sinh viên T9 |
| **C · Nhóm hạn T11–T1** | 15/10–25/12/2026 và 15/10–25/12/2027 | Ôn 3 tuần–3 tháng trước hạn giữa T11 và T12–giữa T1; đối thủ tăng quảng cáo T10 | Giữ ngân sách vừa; mùa thấp nên chi phí mỗi lượt cài không đại diện cho cao điểm | Ôn lặp, đề full 1 đề/tháng để giữ chân | "Kịp hạn nộp", tân sinh viên miễn học phần tiếng Anh |
| **D · Tết** | 25/01–14/02/2027 | Tuần Tết thấp nhất; IIG nghỉ 10 ngày liền ở 2026 | Dừng chi trả tiền (báo cáo 24/10) | Giữ nội dung nhẹ | Giảm, chuẩn bị nội dung hậu Tết |

Điều kiện đi kèm: lead time 3 tuần–3 tháng chỉ có 2 lời kể trên Google Play (⚠️), cần đo lại bằng ngày thi người dùng khai trong app. Ngày mở cho người dùng mới của bản MTC 4 kỹ năng chưa có trong tài liệu repo (banner nâng cấp ghi bản 2.0.0 ngày 20/11/2026), nên cửa sổ C của 2026 chỉ dùng được nếu app mở trước 25/12/2026.

Nguyên tắc: bám 3 điều đã có số (4 cụm hạn nộp, chỉ số tìm kiếm theo tháng, lead time ôn 3 tuần–3 tháng) và 2 điều kiện của MTC (ngân sách thử, số nền chưa có). Mọi mục dưới đây là đề xuất của researcher, chưa vào kế hoạch.

### 3.2. UA

| Cửa sổ | Việc | Điều kiện kiểm | Mức tin |
|---|---|---|---|
| 15/02–31/05/2027 | Thử cùng nội dung cho 18–24 và 25–34, ≥300 lượt cài mỗi nhóm (Meta Ads, TikTok Ads đã sẵn sàng) | Chi phí mỗi lượt cài và giữ chân ngày 1, ngày 7 theo nhóm; quy tắc ở mục 5 của báo cáo chân dung | ⚠️ |
| 01/06–30/09/2027 | Tăng tốc ngân sách theo kết quả cửa sổ trước | Chỉ tăng khi giữ chân ngày 7 và tỷ lệ trả phí đạt ngưỡng đặt từ kết quả cửa sổ A; ngưỡng đặt khi MTC có số nền | ⚠️ |
| 15/10–25/12 | Ngân sách vừa; tập trung người ôn dồn trước cụm T12–giữa T1 | Đối thủ tăng quảng cáo T10; không so chi phí mỗi lượt cài với cao điểm | ⚠️ |
| 25/01–14/02/2027 | Dừng chi trả tiền | Tuần Tết thấp nhất 31–36% trung bình năm | 🟡 |

### 3.3. In-app

- **Thanh tiến độ học:** hiển thị điểm chẩn đoán ban đầu, dải điểm hiện tại, điểm mục tiêu khai ở onboarding và số tuần còn lại đến hạn; cập nhật sau mỗi buổi học (PRD v1.0 đã tính lại điểm sau mỗi buổi). Quy tắc: dải điểm thay cho một số (sàn ±25 điểm của PRD); Part chưa đo ghi "chưa đo" (PRD v1.0 mới đo Part 1·2·5); không hứa thời gian (app từng hiện "500 → 700 ≈ 8 tuần", mức cần hơn 6 giờ học mỗi ngày). Vì sao: nản, hoang mang 4,5% bình luận; Prep dùng mục tiêu ngày, chuỗi ngày học, bảng vàng để giữ chân; sinh viên hết nhu cầu khi đạt điểm nên chạm mục tiêu là lúc gợi ý Nói–Viết hoặc mốc cao hơn. Đo: tỷ lệ mở màn, giữ chân ngày 7 giữa nhóm thấy thanh và nhóm không thấy; số nền chưa có (GA4 chưa nối cho MTC), chưa đặt ngưỡng.
- **Trước mỗi cửa sổ:** màn khai mục tiêu có ngày thi hoặc hạn nộp (PRD v1.0 đã có ô ngày thi tuỳ chọn; mở rộng ở mục 6.2 báo cáo chân dung). Dữ liệu này đồng thời cho biết lead time thật.
- **Nhắc theo lộ trình ngược:** 8 tuần và 3 tuần trước hạn (3 tuần là ngưỡng ôn dồn ngắn nhất ở `[season-28]`).
- **Mùa thấp T11–T1:** ôn lặp, đề full 1 đề mỗi tháng để giữ chân.
- **Hậu mỗi đợt thi lớn (T5, T7–T8) và hậu cụm hạn:** xin phiếu điểm thật để đạt mẫu 300 cặp; báo cáo 24/10 ghi mẫu này khó đạt trước 06/2027.
- **Giữ chân khi đã đạt điểm:** sinh viên hết nhu cầu khi đạt điểm (báo cáo chân dung, mục 2.2); chuyển hướng sang Nói–Viết hoặc mốc cao hơn là giả thuyết cần thử.

### 3.4. Social

| Tháng | Nội dung đề xuất | Bằng chứng |
|---|---|---|
| T2–T3 | Hồ sơ xin việc, phụ cấp theo điểm cho người đi làm | Tuyển dụng đỉnh T2–T3 [season-26] (⚠️) |
| T3–T5 | "Kịp hạn nộp" trước cụm T4–đầu T6 | 0/37 video đối thủ dùng góc này; cụm hạn T4–T6 |
| T7–T8 | Lịch thi và yêu cầu điểm theo tập đoàn | IIG TikTok: 7,1 lần và 39,3 lần trung vị kênh (một kênh) |
| T8–T9 | Tựu trường cho sinh viên năm 3–4 | Prep chạy chuỗi này 09/2026 |
| T9–T10 | Tân sinh viên, lý do cụ thể (miễn học phần tiếng Anh) | Prep, IIG chạy tệp này T10/2026 |
| T11–T12 | "Kịp hạn nộp" trước cụm giữa T11 và T12–giữa T1 | Cụm hạn của 13 trường |

Không làm: trang giả danh người học (Study4 chạy 28/42 thẻ từ 7 trang nhân vật, Edmicro 49/74), khan hiếm mơ hồ, lời hứa "trị mất gốc", "bao đỗ" (báo cáo 24/10).

## Note

| Mục | Nội dung |
|---|---|
| Đã kiểm | Đối chiếu bảng ca thi IIG 11/2025–10/2026 (19 dòng tháng), chỉ số Google Trends 12 tháng (`[season-23]`), bảng hạn nộp 13 trường và Phụ lục B danh sách đối thủ trong 2 báo cáo 24/10/2026. Quét `Reports/` MTC: 5 báo cáo liên quan (24/10 ×2, 03/11 ×3); báo cáo này tổng hợp lại, không thu thập dữ liệu mới. |
| Gap 1 — dữ liệu thô | Bảng ca thi IIG và chuỗi Google Trends theo tuần nằm ở thư mục làm việc `products/MTC/scratchpad/mr-20261024/` chỉ có trên máy LuongTD; repo không có CSV. Số trong báo cáo này lấy từ bảng đã in trong báo cáo 24/10, tự đếm lại chưa làm. Cần: copy hai bảng vào `Raw Data/Market Metrics/` hoặc kéo lại qua Extractor khi cập nhật tháng 11/2026 (T11 công bố mới 144 ca). |
| Gap 2 — số của MTC | GA4, ASC, Play chưa nối cho MTC (`data_access.py --product MTC`): số cài đặt, giữ chân, thời gian từ cài đến ngày thi đều thiếu. Thời điểm đề xuất chưa kiểm bằng số của MTC. |
| Gap 3 — lead time | 3 tuần–3 tháng lấy từ 2 review Lingoland 2022 (`[season-28]`). Cần khảo sát 300–500 người hoặc ngày thi khai trong app. |
| Gap 4 — mùa theo nhóm tuổi | Chỉ số tìm kiếm là Google Trends tổng, sinh viên và người đi làm chưa tách. Cần: số theo nhóm tuổi từ khảo sát hoặc GA4 hậu ra mắt. |
| Gap 5 — chi tiêu quảng cáo | Số thẻ là số tải được khi cuộn thư viện quảng cáo Meta, không phải ngân sách; số chi tiêu của đối thủ không lấy (không dùng Sensor Tower, AppTweak). |
| Sai lệch cần biết | Edmicro 47 hoặc 74 thẻ tuỳ cách gộp trang trong báo cáo 24/10; IIG 112 hoặc 116 thẻ; báo cáo này dùng số ở Chốt của báo cáo gốc. Số lượt tải Play là số toàn cầu, đánh giá App Store theo storefront VN. Lịch ra mắt MTC (01/04/2027 trong báo cáo 24/10) chưa cập nhật theo xác nhận 4 kỹ năng ngày 03/11/2026. |
| Brand safety | Không dùng góc tôn giáo, LGBTQ+, hôn nhân; không coi người dưới 18 là người trả tiền chính. |

## Phụ lục — Địa chỉ nguồn đầy đủ

```
Báo cáo thị trường 24/10/2026 (mục A6 Mùa vụ và lịch thi: season-01..29, bảng ca thi IIG theo tháng, bảng hạn nộp 13 trường):
  products/MTC/Reports/Research/vn/2026/10/vn_research_all_20261024_toeic-market-learner_2026-10.md
Báo cáo đối thủ 24/10/2026 (Chốt, C1–C5, mục 2 so sánh chéo, mục 3 quảng cáo ngành, Phụ lục B danh sách đối thủ):
  products/MTC/Reports/Competitors/vn/2026/10/vn_competitors_all_20261024_toeic-competitor-landscape_2026-10.md
Báo cáo chân dung 03/11/2026 (mục 5 quy tắc điều chỉnh nhóm, mục 6 nỗi đau và tính năng onboarding):
  products/MTC/Reports/Research/vn/2026/11/vn_research_personas_20261103_toeic-chan-dung-sv-vs-nguoi-di-lam_2026-11.md
Google Trends VN, q=toeic (truy cập 2026-10-24); IIG Việt Nam, API lịch thi (truy cập 2026-10-24)
```
