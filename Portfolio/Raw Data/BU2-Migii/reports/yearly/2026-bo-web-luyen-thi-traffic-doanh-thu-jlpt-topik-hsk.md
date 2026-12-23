# Người thi tăng, app luyện thi không tăng: ai đang hưởng lợi? Traffic và doanh thu ước tính của web luyện thi JLPT · TOPIK · HSK

**Ngày lập:** 13/10/2026
**Câu hỏi:**
1. Người thi JLPT/TOPIK/HSK tăng 10–20%/năm nhưng download app luyện thi đi ngang hoặc giảm. Nguồn nào đang hưởng lợi: trung tâm hay website luyện thi?
2. Bằng chứng nào chứng minh (hoặc bác bỏ) giả thuyết "người học chuyển sang app học tổng quát"?

**Nhận định gốc cần kiểm tra:** "Người thi tăng 10–20%/năm (JLPT +11,9%, TOPIK +14,9%, HSK +19,6%), nhưng download phân khúc app luyện thi đi ngang hoặc giảm: JLPT +2,7%, TOPIK −47,6%, HSK −19,4%. Người học đang chuyển sang app học tổng quát." Nguồn: [[2026-bo-thi-truong-thi-phan-migii-jlpt-topik-hsk]] §2.1.

**File đính kèm:** `2026-bo-web-luyen-thi-traffic-doanh-thu-jlpt-topik-hsk.xlsx`, sinh bởi `scripts/web_luyen_thi_traffic_2026.py`. Gồm 7 sheet: VN_domain, VN_nhom, QT_nhom, QT_domain, ST_luyenthi_vs_tongquat, ST_app_tang_giam, Semrush.

---

## Tóm tắt trả lời

| Câu hỏi | Trả lời ngắn | Độ chắc |
|---|---|---|
| Ai hưởng lợi từ người thi tăng? | **Chủ yếu là các cơ sở đào tạo nằm trong luồng du học / đi làm**: trường tiếng Nhật tại Nhật, khóa tiếng Hàn của đại học Hàn, trung tâm phái cử/LPK, trung tâm UBT ở Nepal. **Web luyện thi tự học không hưởng lợi.** | Trung bình–cao |
| Web luyện thi có tăng không? | Không. Tại VN, nhóm web luyện thi chuyên CJK mất thị phần lượt duyệt web: JLPT −4%, HSK −28%, TOPIK −58%. Web giáo dục nói chung đi ngang (0%). Ở các nước thí sinh tăng, trang đăng ký thi chính thức tăng mạnh, còn web luyện thi quốc tế (jlptsensei, japanesetest4you) giảm. | Trung bình (CrUX là thứ hạng, không phải lượt truy cập) |
| Trung tâm VN có hưởng lợi không? | **Chưa chứng minh được.** Web trung tâm VN cũng giảm (−22% đến −30%). Riêng HSK có lớp trung tâm mới, kênh social là chính (Học Bá, SHZ, Hanki, 86HSK), tăng từ nền thấp. VN không phải nơi người thi tăng mạnh: JLPT VN chỉ +5,6%. | Thấp |
| Giả thuyết "chuyển sang app học tổng quát"? | **Chỉ đúng với HSK** (rõ nhất ở TH, ID; một phần ở VN). **Sai với JLPT**: app luyện thi tăng thị phần download ở gần như mọi nước. **Không đủ căn cứ với TOPIK**: cả category co lại cùng tốc độ. | Cao (Sensor Tower) |
| Số −47,6% (TOPIK) và −19,4% (HSK) có đúng không? | **Bị phóng đại** do phân loại theo tên app. FunPik và Chinesimple là app học tổng quát có chữ TOPIK/HSK trong tên. Bỏ hai app này: TOPIK **−22,9%** (bằng mức giảm của app tổng quát, −23,8%), HSK **−2,5%**. | Cao |

**Kết luận chính:** khoảng cách "người thi tăng – app không tăng" chủ yếu đến từ **lệch địa lý và lệch kênh**, không phải từ việc người học bỏ app luyện thi sang app khác.
- **Lệch địa lý:** người thi tăng ở Nhật, Hàn, Ấn, Indonesia, Nepal, Myanmar. Ở VN, nơi phần lớn download phân khúc được đo, người thi tăng rất ít.
- **Lệch kênh:** người thi mới phần lớn là người thi bắt buộc để đi học hoặc đi làm. Nhóm này học trong cơ sở đào tạo có sẵn trong lộ trình visa. Họ không tự tìm app luyện thi trên store.
- **Ngoại lệ là HSK.** Ở HSK, tăng trưởng thật sự chảy vào app học tổng quát (SuperChinese, HelloChinese, Speak Chinese, Hanzii) — các app này đã tích hợp sẵn lộ trình HSK.

---

## 1. Phương pháp và nguồn

| Nguồn | Đo gì | Kỳ | Giới hạn |
|---|---|---|---|
| **CrUX top lists** theo quốc gia (Chrome UX Report, [github.com/zakird/crux-top-lists](https://github.com/zakird/crux-top-lists)) | Bucket thứ hạng (1k, 5k, 10k, 50k, 100k, 500k) của mỗi website trong lượt duyệt Chrome của từng nước, theo tháng | VN: T1–T8/2025 vs T1–T8/2026. 8 nước khác: T3, T6, T8 mỗi năm | Chỉ có bucket, không có số visit. Bucket thô: lên/xuống 1 bucket ≈ gấp/giảm 3–5 lần. Chỉ đo web, không đo app. Dữ liệu theo nước bắt đầu từ 01/2025 |
| **Semrush** trang public | Visits 3 tháng gần nhất, quốc gia, organic search | 06–09/2026 | Chỉ 14/~70 domain có trang public. Phân bổ quốc gia lệch về desktop |
| **SimilarWeb** trang public | Visits, quốc gia, kênh | 07–09/2026 | Bị chặn sau 3 lượt tra (giới hạn bản free). Chỉ lấy được dungmori.com |
| **Sensor Tower** (3 file category, 01/2025–09/2026) | Download, doanh thu store theo app × nước | 9T/2025 vs 9T/2026 | Chỉ IAP; không có Android Trung Quốc |
| Số liệu chính thức: JLPT, JASSO, Bộ Giáo dục Hàn, CTI/语合中心, Cục QLLĐNN | Người thi, du học sinh, lao động | 2024–2025 | Xem Nguồn |
| Danh sách 100 trung tâm tiếng Trung VN | Website trung tâm HSK | 10/2026 | Từ [[2026-10-13-hsk3-su-kien-100-trung-tam-tieng-trung-vn]] |

**Chỉ số traffic từ CrUX.** Mỗi website được quy đổi bucket thành chỉ số `1.000.000 ÷ thứ hạng giữa bucket`, rồi cộng theo nhóm. Tổng chỉ số của toàn bộ web một nước gần như cố định qua các tháng (VN: 8,08 triệu → 7,98 triệu). Vì vậy **% thay đổi của một nhóm = thay đổi thị phần lượt duyệt web của nhóm đó**, đã trừ biến động chung của internet.

**Phân loại domain** (161 domain VN, 74 domain quốc tế; file TSV trong `data/operational/research/overall/competitors/`):
- **online:** web luyện thi / học online. Tách thành (a) nền tảng khóa học có giáo viên (Dũng Mori, Riki, iChinese, Zhong Ruan…) và (b) web tự học, đề thi, tài liệu.
- **center:** trung tâm có cơ sở offline (kể cả hybrid).
- **official:** trang đăng ký/thông tin kỳ thi.
- **dict:** từ điển.
- **general:** web học tổng quát.
- **ai:** chatbot AI.

**Nhóm đối chứng VN** (cùng phương pháp, T1–T8): toàn bộ `.edu.vn` **0%**, web IELTS/TOEIC **+1%**, YouTube +1%, Facebook +1%, TikTok −4%. Mức giảm của nhóm luyện thi CJK ở mục 3 là riêng của ngành, không phải do web giáo dục nói chung.

---

## 2. Người thi tăng ở đâu? (lệch địa lý)

### 2.1 JLPT — tăng trưởng nằm ở Nhật, Hàn, Ấn, Indonesia; VN gần như đứng yên

| Địa bàn thi | Lượt dự thi 2025 | 2025 vs 2024 | Phân khúc app luyện thi JLPT (DL, store nước đó, 9T26 vs 9T25) | Nhận xét |
|---|---|---|---|---|
| Nhật Bản | 726.994 | **+21,2%** | **+18,5%** | Tương ứng: người nước ngoài tại Nhật |
| Hàn Quốc | 118.242 | +17,4% | **+46,5%** | App bản địa mới (이로이로) |
| Ấn Độ | 34.595 | +21,7% | rất nhỏ (902 DL) | Không đi qua app store |
| Indonesia | 49.135 | +15,8% | +5,6% | Đi qua LPK (mục 4.2) |
| Trung Quốc | 291.350 | +5,7% | −47,9% | Sensor Tower không có Android TQ |
| Việt Nam | 60.215 | **+5,6%** | **−22,9%** | Thị trường app co lại |
| Myanmar | 146.206 | −5,8% | −3,2% | |
| Đài Loan | 63.710 | −4,1% | +14,7% | |
| **Toàn cầu** | **1.645.713** | **+11,9%** | **+2,7%** | |

Nguồn: [[2026-10-06-jlpt-toan-cau-2016-2025-top10-chan-dung-thi-sinh]]; sheet `ST_luyenthi_vs_tongquat`.

→ **Ở những nước người thi tăng mạnh (Nhật, Hàn), phân khúc app luyện thi cũng tăng theo hoặc tăng nhanh hơn.** Mức +2,7% toàn cầu bị kéo xuống bởi Trung Quốc (−59K DL), VN (−21K) và Mỹ (−16K). Đây là các nước người thi tăng ít hoặc Sensor Tower đo thiếu.

### 2.2 TOPIK và HSK — tăng theo luồng du học / lao động

- **TOPIK:** 2022: 36 vạn → 2023: 42 vạn → 2024: 49 vạn → 2025 (đến T9): ~55 vạn ([Ajunews](https://www.ajunews.com/view/20251009123408602)). Cùng năm, **du học sinh tại Hàn đạt 253.434 người, +21,3%**. Việt Nam có 75.144 người, đứng thứ 2 sau Trung Quốc. Hệ không cấp bằng (gồm học tiếng) ước tính +18% ([Etoday](https://www.etoday.co.kr/news/view/2500983)). Người thi TOPIK tăng ~15%/năm, gần bằng tốc độ tăng du học sinh.
- **HSK:** H1/2025 có 414.000 thí sinh, +19,6%; cả năm 2025 dự kiến ~750.000 ([China Daily](https://www.chinadaily.com.cn/a/202511/12/WS6913cfcda310fc20369a486b.html)). Thái Lan đứng thứ 2 thế giới về số thí sinh. Động cơ học chuyển từ văn hóa sang việc làm ([[2026-10-pestel-news-chinese-hsk-converted]]).

### 2.3 Đặc điểm chung của người thi mới: học để đáp ứng yêu cầu visa

| Chỉ số luồng học/làm | Tăng trưởng | So với người thi |
|---|---|---|
| Du học sinh tại **trường tiếng Nhật ở Nhật** (日本語教育機関), 05/2025 | **140.174 người, +23,5%** ([JASSO / nippon.com](https://www.nippon.com/ja/japan-data/h02803/)) | ≈ JLPT tại Nhật +21,2% |
| Du học sinh tại Hàn 2025 | 253.434, **+21,3%** | ≈ TOPIK +15–16%/năm |
| Lao động VN đi nước ngoài 10T/2025 | 121.190 người (Nhật 55.049, Đài 47.135, Hàn 9.996) ([Vneconomy](https://vneconomy.vn/gan-75-000-nguoi-di-lao-dong-nuoc-ngoai-trong-nua-dau-nam-2025.htm)) | Người đi Nhật học tập trung 4–6 tháng tại trung tâm phái cử |
| Người học tiếng Nhật ở nước ngoài (JF 2024) | ~4 triệu, cao kỷ lục. Myanmar từ hạng 16 lên hạng 9 ([JF survey](https://www.jpf.go.jp/e/project/japanese/survey/result/)) | Myanmar: 99,4% học ngoài nhà trường, tức ở trung tâm tư |

→ Phần tăng của người thi chủ yếu đến từ người **bắt buộc phải có chứng chỉ** để đi học hoặc đi làm. Nhóm này **đã trả tiền cho một cơ sở đào tạo** nằm trong lộ trình visa. Chứng chỉ là đầu ra của khóa học, không phải lý do để họ tự tải app luyện thi. Mức tăng học viên trường tiếng Nhật (+23,5%) gần bằng mức tăng người thi JLPT tại Nhật (+21,2%). Đây là bằng chứng định lượng mạnh nhất cho thấy **cơ sở đào tạo là bên hưởng lợi chính**.

---

## 3. Traffic web luyện thi vs web trung tâm tại VN (CrUX, T1–T8/2026 vs T1–T8/2025)

### 3.1 Theo nhóm

| Kỳ thi | Nhóm | Số domain có data | Δ thị phần lượt duyệt | Tăng / giảm (>15%) |
|---|---|---|---|---|
| JLPT | Web luyện thi/học online (bỏ ngoaingu24h đa kỳ thi) | 16 | **−4%** | 4 / 8 |
| JLPT | → trong đó khóa học có giáo viên (Dũng Mori, Riki) | 2 | +4% | |
| JLPT | → trong đó web tự học / đề / tài liệu | 14 | −13% | |
| JLPT | Trung tâm | 13 | **−22%** | 0 / 5 |
| JLPT | Trang thi chính thức | 3 | −17% (jlpt.jp −48%, jlpt-overseas.jp +48%) | |
| TOPIK | Web luyện thi/học online | 13 | **−58%** | 1 / 10 |
| TOPIK | Trung tâm | 8 | **−28%** | 1 / 3 |
| TOPIK | Trang thi chính thức (IIG, topik.go.kr, EPS) | 4 | −26% | 0 / 3 |
| HSK | Web luyện thi/học online (bỏ STUDY4, PREP đa kỳ thi) | 13 | **−28%** | 3 / 7 |
| HSK | → khóa học có giáo viên | 4 | −60% | |
| HSK | → web tự học / đề | 9 | −13% | |
| HSK | Trung tâm (58/76 trung tâm có data) | 58 | **−30%** | **12 / 31** |
| Đối chứng | Web học tổng quát (Duolingo, Little Fox Chinese) | 3 | **+18%** | 2 / 0 |
| Đối chứng | AI (ChatGPT, Gemini, DeepSeek; cả 3 đã nằm trong top 1k–5k) | 3 | +4% | |
| Đối chứng | Toàn bộ .edu.vn | ~5.000 | 0% | |

### 3.2 Domain đáng chú ý

**Tăng:**
- **hihsk.com:** bucket 50k → 10k, +70%.
- **tiengtrungtainha.com:** 50k → 10k, +162%.
- **iChinese** (trungtamhoavan.com): 500k → 50k, ×7.
- **mikanihongo.com:** +188%.
- **nhaikanji.com:** mới xuất hiện.
- **dungmori.com:** giữ top 5k, +8%.
- **migii.net:** +10%.
- **Trung tâm HSK mới, kênh social là chính:** Học Bá (×12), SHZ (×11), 86HSK (×8), Hanki (×3), Hoài Ngô (×8). Đều tăng từ bucket 500k lên 50k–100k.
- Web học tổng quát: Little Fox Chinese +134%, vi.duolingo +54%.

**Giảm:**
- **ngoaingu24h.vn:** top 1k → 5k, −73%.
- **epstopikvn.com:** 5k → 50k, −76%.
- **tiengtrungonline.com:** −79%.
- **tuhoctiengtrung.vn:** −68%.
- **nguphaphsk.com:** −62%.
- **3 trung tâm HSK lớn:** Thượng Hải −38%, THANHMAIHSK −46%, trungtamtiengtrung.edu.vn (SOFL) −74%.
- **seoulacademy.edu.vn:** −66%.
- **Trung tâm Nhật:** Ohashi −73%, Yoko −68%.
- **mazii.net:** −31% (eUp, từ điển).

**Tín hiệu phụ:** subdomain CRM nội bộ tăng hạng: `crm3.sofl.edu.vn` từ 50k lên 10k, `crm.riki.edu.vn` mới xuất hiện ở 10k năm 2026. Nhân viên tư vấn của trung tâm truy cập CRM nhiều hơn, gợi ý lượng lead đổ về trung tâm tăng. Đây chỉ là tín hiệu gián tiếp.

### 3.3 Đọc kết quả VN

1. **Web luyện thi không hưởng lợi.** Web tự học, đề thi, tài liệu giảm ở cả 3 kỳ thi. Web còn đứng được là các thương hiệu có sản phẩm thật: khóa học có giáo viên (Dũng Mori, Riki) hoặc nền tảng đề có tài khoản (Migii, HiHSK).
2. **Web trung tâm cũng giảm**, nhưng đây là proxy yếu. Trung tâm VN tuyển sinh qua Facebook, TikTok và Zalo. Ví dụ: dungmori.com có 52% traffic direct, kênh social chủ yếu là YouTube (theo SimilarWeb). Ở HSK có dịch chuyển nội bộ ngành: trung tâm lâu năm, mạnh SEO giảm; trung tâm mới mạnh TikTok tăng. Điều này khớp với nghiên cứu 100 trung tâm: Học Bá có 32/79 video TikTok về HSK 3.0.
3. **VN là thị trường co lại ở mọi kênh đo được.** Category app học tiếng Nhật tại VN −34%, web JLPT −4% đến −46%, người thi JLPT VN +5,6%. Câu hỏi "ai hưởng lợi từ người thi tăng" gần như không áp dụng cho VN với JLPT. Với HSK tại VN, nhu cầu tăng rõ (Google Trends +27%, doanh thu category +41%). **Tiền HSK ở VN đang đi vào app học tổng quát** (SuperChinese +$254K doanh thu tại VN) và một lớp trung tâm mới làm social, không đi vào web luyện thi.

---

## 4. Traffic ở các nước người thi tăng (CrUX, T3+T6+T8/2026 vs cùng kỳ 2025)

| Nước | Trang thi chính thức JLPT | Web luyện thi JLPT (quốc tế + bản địa) | TOPIK chính thức | Web/trung tâm TOPIK | Web HSK | Ghi chú |
|---|---|---|---|---|---|---|
| 🇯🇵 JP | **+111%** (jees-jlpt.jp lên top 1k) | +6% | −53% | — | +17% | Đăng ký thi tăng mạnh, web luyện thi gần như đứng yên |
| 🇹🇼 TW | **+109%** | **−68%** (mazii.net 5k → 50k) | +30% | −25% | +15% | |
| 🇰🇷 KR | −25% | +4% (Siwon, Hackers giữ hạng) | −8% | −21% | +24% | Hàn học tiếng Nhật qua 인강 (khóa video): siwonschool.com ~477K visits/tháng, hackers.com 1,65M (đa môn) |
| 🇲🇲 MM | +14% | **−42%** (jlptsensei 5k → 50k) | −17% | −3% | **+128%** | Web HSK bản địa mới: myanmarhsk.com, hskuniversity.com, wisechinese.online lên top 5k. topik-myanmar.com mới vào top 1k |
| 🇳🇵 NP | +18% | +20% | +10% | **Cổng UBT của trung tâm −52%** | +9% | examkorean, ubtkorean, dreamkorean là cổng thi thử EPS do viện tiếng Hàn vận hành (lên xuống theo lịch thi EPS) |
| 🇮🇩 ID | +16% | +10% | −5% | −79% | −5% | **Cổng JFT-Basic của LPK Minori (jftbasic.minori.co.id): 50k → top 5k** |
| 🇹🇭 TH | +25% | −13% | −22% | −8% | −5% | |
| 🇮🇳 IN | +10% | −4% | −20% | +42% | 0% | |

→ **Nhu cầu thi (đo bằng trang đăng ký) tăng ở 7/8 nước, nhưng web luyện thi quốc tế giảm hoặc đi ngang.** Nơi web tăng là web gắn với một tổ chức đào tạo: cổng JFT của LPK Minori (ID), cổng UBT của viện tiếng Hàn (NP), web HSK bản địa mới (MM), 인강 (KR). Đây cũng là "trung tâm", chỉ là trung tâm có cổng thi thử online.

**Hạn chế:** trang đăng ký thi có thể tăng vì đổi hệ thống. Ví dụ JEES chuyển sang cổng my.jees-jlpt.jp, nên +111% ở JP không bằng +111% người thi. Kỳ so sánh 3 tháng/năm dễ bị lệch theo lịch thi.

---

## 5. Doanh thu ước tính của web luyện thi (thị trường VN)

Không web nào công bố doanh thu. PREP chỉ công bố gọi vốn: Series A $7M năm 2024, >600.000 học viên. Dũng Mori công bố 350.000 học viên trải nghiệm. THANHMAIHSK công bố 35.000 học viên lũy kế, 18 cơ sở. Bảng dưới là **ước tính theo mô hình**: `visits/tháng × doanh thu trên mỗi visit (RPV)`. Mọi con số là **khoảng, độ tin cậy thấp**, dùng để so quy mô, không dùng làm số kế hoạch.

**Giả định RPV:**
- **Web tự học có gói trả phí:** hiệu chỉnh bằng migii.net. Doanh thu kênh web của Migii FY2025 ≈ 12% × $920K ≈ 240M VND/tháng, chia cho ~200–280K visits/tháng ⇒ **~850–1.200 VND/visit**. Số này đánh giá cao, vì gồm cả người dùng app thanh toán qua web. Web nhỏ hơn, paywall yếu hơn lấy 200–1.000 VND.
- **Khóa học có giáo viên:** lead 1–3% × chốt 10–20% × ARPPU 2–5M VND ⇒ ~2.000–30.000 VND/visit. Chọn khoảng giữa **3.000–10.000**.
- **Web nội dung sống bằng quảng cáo:** RPM AdSense VN ~$0,3–1 / 1.000 pageview × 3–5 trang/visit ⇒ **25–200 VND/visit**.

| Domain | Mô hình | Visits/tháng (nguồn) | Xu hướng traffic (CrUX VN) | RPV (VND) | DT ước tính/tháng |
|---|---|---|---|---|---|
| riki.edu.vn | Khóa học online có GV | 255–452K (Semrush 06–08/26). Semrush ghi ~50% từ Nhật: có thể là người Việt tại Nhật, cần kiểm chứng | Đi ngang (−5%) | 3.000–10.000 | **0,5–4,5 tỷ** |
| dungmori.com | Khóa học online có GV | 92K (SimilarWeb 09/26) – 272K (Semrush 08/26) | Đi ngang (+8%) | 3.000–10.000 | **0,3–2,7 tỷ** |
| trungtamhoavan.com (iChinese) | Khóa HSK online + offline | ~20–60K (quy đổi từ bucket) | **Tăng ×7** | 3.000–10.000 | 60–600 tr |
| tiengtrungonline.com | Khóa tiếng Trung online | 35–64K (Semrush) | **Giảm −79%** | 2.000–8.000 | 70–510 tr |
| migii.net | Đề / tự học, gói premium (eUp) | 196–282K (Semrush 07–09/26); chỉ ~7% từ VN, chủ yếu BD, JP, ID, IN | Tăng +10% | 850–1.200 | 170–340 tr |
| hihsk.com | Luyện đề HSK | ~40–150K (quy đổi) | **Tăng +70%** | 200–1.000 | 8–150 tr |
| dethitiengnhat.com | Đề JLPT | 53–123K (Semrush) | Giảm −35% | 50–500 | 3–60 tr |
| tiengnhatdongian.com | Nội dung / tài liệu | 67–134K (Semrush) | Giảm −57% | 25–200 | 2–27 tr |
| epstopikvn.com | Luyện EPS | ~20–80K (quy đổi) | **Giảm −76%** | 50–500 | 1–40 tr |
| ~20 web nhỏ còn lại (jlpt247, onthitopik, tuhoctiengtrung, nguphaphsk…) | Đề / tài liệu | mỗi web ~10–50K | Phần lớn giảm | 25–300 | tổng ~10–150 tr |

**Tổng ước tính:**
- Nhóm **khóa học online có giáo viên:** ~0,9–8,3 tỷ VND/tháng. Đây thực chất là **"trung tâm online"**, cùng mô hình tư vấn, chốt và lớp học với trung tâm.
- Nhóm **web tự học / đề / tài liệu:** ~0,2–0,8 tỷ VND/tháng. Riêng migii.net chiếm khoảng một nửa.
- Để so sánh: toàn dòng Migii (app + web + chuyển khoản) 9T/2026 đạt 18.685M VND, ~2,1 tỷ/tháng.

→ **Web luyện thi tự học là mảng nhỏ và đang co lại.** Ở mảng web, tiền nằm ở mô hình có giáo viên, tức là trung tâm. Kết luận này giống phần quốc tế: bên kiếm tiền từ người thi mới là bên bán **khóa học có người dạy**, không phải bên bán đề.

*Quy đổi bucket CrUX → visits (VN), hiệu chỉnh bằng các domain có Semrush/SimilarWeb:* bucket 5k ≈ 0,1–1,5M visits, 10k ≈ 60–450K, 50k ≈ 30–130K, 100k ≈ 10–50K.

---

## 6. Câu hỏi 2: bằng chứng cho giả thuyết "chuyển sang app học tổng quát"

### 6.1 Kiểm định trực tiếp: thị phần download của app luyện thi trong category (Sensor Tower, 9T/2026 vs 9T/2025)

Nếu người học chuyển từ app luyện thi sang app tổng quát, **thị phần download của app luyện thi phải giảm**. Ngược lại, nếu cả category cùng co lại thì đó là thị trường co, không phải dịch chuyển.

| Kỳ thi | Nước | DL app luyện thi | DL app tổng quát | Share DL luyện thi 25 → 26 | Kết luận |
|---|---|---|---|---|---|
| **JLPT** | Toàn cầu | +2,7% | −3,8% | 14,1% → **14,9%** | **Không có dịch chuyển**; app luyện thi tăng thị phần |
| | VN | −22,9% | **−34,1%** | 20,9% → 23,6% | Cả thị trường co, app tổng quát co mạnh hơn |
| | JP | +18,5% | +0,3% | 27,5% → 31,0% | Luyện thi thắng |
| | KR | +46,5% | −21,6% | 25,7% → 39,3% | Luyện thi thắng (이로이로 mới ra) |
| | TW, ID, TH, MM | +15% / +6% / −11% / −3% | −17% / −5% / −22% / −32% | đều tăng | Luyện thi thắng |
| **TOPIK** (bỏ FunPik) | Toàn cầu | −22,9% | −23,8% | 5,4% → **5,5%** | **Không có dịch chuyển**; cả thị trường app học tiếng Hàn co ~24% |
| | VN | −38,6% | −13,5% | 26,4% → **20,3%** | Có giảm thị phần. Nhưng 41K/60K DL mất là của Migii TOPIK (mất ranking keyword "topik", ASA bị khóa), tức nguyên nhân nội bộ |
| | TW, TH, KR | +125% / +56% / +3% | −21% / −22% / −15% | đều tăng | Luyện thi thắng (EPS-TOPIK TH, Migii viral TW) |
| | ID, MM | −64% / −53% | −41% / −46% | giảm nhẹ | Cả hai co |
| **HSK** (bỏ Chinesimple) | Toàn cầu | −2,5% | **+10,0%** | 7,2% → **6,5%** | **Có dịch chuyển nhẹ** |
| | TH | −31,0% | **+34,1%** | 13,4% → **7,4%** | **Dịch chuyển rõ** |
| | ID | −32,2% | +7,5% | 4,8% → 3,1% | Dịch chuyển rõ |
| | VN | −11,6% | −3,4% (doanh thu **+41%**) | 11,4% → 10,5% | Dịch chuyển nhẹ về download, **mạnh về tiền** |
| | KR, JP, MM | +12,5% / −1,8% / +7,6% | −2,4% / −12,2% / +20,1% | gần như giữ | Không rõ |

**App tổng quát hưởng lợi ở HSK** (9T, toàn cầu):
- SuperChinese: 1,46M → 2,25M DL, +789K.
- HelloChinese: +297K.
- Speak Chinese: ×2,8. Đã tái định vị AI + HSK.
- Hanzii: +78K. Là app eUp; tại TH tăng 80K → 190K.

**App luyện thi HSK giảm:** SuperTest −44K, Learn Chinese-HSK −75K. Các app luyện thi tăng: Migii HSK +17K, Laoshi +83K.

**App tổng quát tăng ở tiếng Nhật:** Bunpo ×4,2 (+1,42M), Shinobi ×2,7, renshuu +25%, Japanese Tube (mới). **Nhưng app tổng quát của eUp giảm mạnh hơn:** HeyJapan −467K, Mazii −284K. Vì vậy toàn nhóm tổng quát vẫn −3,8%.

### 6.2 Vì sao số trong nhận định gốc bị phóng đại

Phân khúc luyện thi trong báo cáo gốc lọc theo **tên app có chứa HSK/TOPIK/JLPT**. Hai app học tổng quát lớn bị xếp nhầm vào phân khúc:
- **FunPik – Learn Korean & TOPIK:** 277K → 40K DL. Riêng app này chiếm 71% mức giảm của "phân khúc TOPIK".
- **Learn Chinese HSK5/HSK6 Chinesimple:** 619K → 402K DL. Chiếm 94% mức giảm của "phân khúc HSK".

Bỏ hai app này, phân khúc luyện thi **TOPIK còn −22,9%** (không phải −47,6%) và **HSK còn −2,5%** (không phải −19,4%). Đề xuất sửa `scripts/data_review_2026_market_share_by_product.py`: thêm danh sách loại trừ app tổng quát có tên chứa kỳ thi.

### 6.3 Bảng bằng chứng

| Bằng chứng | Ủng hộ giả thuyết? | Độ mạnh |
|---|---|---|
| HSK: app tổng quát +10% DL, +22,5% doanh thu; app luyện thi −2,5%; thị phần luyện thi giảm ở TH, ID, VN | ✅ Ủng hộ (HSK) | Mạnh |
| HSK VN: doanh thu category +41%, chủ yếu vào SuperChinese; web học tổng quát (Little Fox Chinese +134%) tăng trong khi web luyện thi HSK −28% | ✅ Ủng hộ (HSK VN) | Trung bình |
| SuperChinese, HelloChinese, Speak Chinese đều có lộ trình HSK trong app: "app tổng quát" đã nuốt chức năng luyện thi | ✅ Giải thích cơ chế | Trung bình (cần teardown) |
| JLPT: thị phần download app luyện thi **tăng** ở 8 nước chính (VN, JP, KR, TW, ID, TH, MM, HK); chỉ giảm ở PH, US, CN | ❌ Bác bỏ (JLPT) | Mạnh |
| TOPIK: app luyện thi và app tổng quát cùng giảm ~23% | ❌ Không ủng hộ (TOPIK) | Mạnh |
| Người thi tăng ở Nhật/Hàn ≈ học viên trường tiếng/du học sinh tăng (+21–24%) | ↔ Giải thích khác: kênh trung tâm | Mạnh |
| AI chatbot đã ở top 1k–5k web VN, thị phần lượt duyệt +4% | ↔ Có thể thay thế cả hai loại app; chưa đo được | Yếu |
| Chưa có dữ liệu **cùng một người dùng** chuyển từ app luyện thi sang app tổng quát | ⚠️ Thiếu bằng chứng trực tiếp | — |

### 6.4 Cần gì để chứng minh dứt điểm (đề xuất)

1. **Dữ liệu chồng lấn người dùng** (Sensor Tower Audience Overlap hoặc Appfigures cross-usage; tài khoản Appfigures hiện tại bị chặn, cần gói Partner API). Đo tỷ lệ người dùng Migii HSK, SuperTest đồng thời dùng SuperChinese, HelloChinese, và xu hướng theo quý.
2. **Khảo sát người học mới trong Migii HSK** (in-app, 1 câu): "Trước Migii bạn đã dùng app nào?" và "Ngoài Migii bạn đang học ở đâu: trung tâm / app nào / YouTube–TikTok / AI?". Tách theo nước VN, TH, ID.
3. **Từ khóa store:** so lượng tìm "HSK" với "learn Chinese" trên App Store/Google Play VN, TH, ID theo quý. Nếu "HSK" đứng yên mà người thi tăng, nghĩa là người học không tìm app luyện thi.
4. **Teardown SuperChinese / HelloChinese:** mức độ có lộ trình HSK 3.0, đề thi thử, giá. Đối chiếu với lịch update trong [[2026-10-08-sensortower-top10-update-timeline-converted]].
5. **Với giả thuyết trung tâm:** đếm học viên/lớp khai giảng của 10–20 trung tâm mẫu theo quý (dữ liệu B2B2C từ đối tác như Học Bá), và lượng lead từ chương trình Đấu trường HSK 3.0.

---

## 7. Hàm ý cho Migii và đối chiếu chiến lược

> ⚠️ **Cảnh báo xung đột với chiến lược** [[STRATEGY_4M_2026-2028]]:
> 1. **"Mô hình kinh doanh 100% B2C"**: phần tăng trưởng người thi lớn nhất đi qua cơ sở đào tạo (trường tiếng, trung tâm phái cử, LPK, viện tiếng Hàn). Chỉ làm B2C thì Migii đứng ngoài phần thị trường đang tăng. Mô hình Học Bá × Migii HSK (B2B2C) là tín hiệu nên đánh giá lại, không phải ngoại lệ.
> 2. **TAM §3.2 dùng số thí sinh làm thị trường**: số thí sinh tăng không đồng nghĩa với thị trường app tăng. Cần TAM theo kênh (tự học app / trung tâm / online có GV).
> 3. **TOPIK được xếp "Star – thị trường tăng cao"** (BCG §2.5), nhưng app học tiếng Hàn co 24% và web TOPIK VN −58%. Thị trường thí sinh TOPIK tăng, thị trường app TOPIK không tăng.

**Phù hợp với chiến lược:**
- **Trục 1 (Học + Luyện) cho HSK là đúng hướng.** Đối thủ thắng ở HSK là app tổng quát có tích hợp HSK. Migii HSK cần thêm phần "Học" để cạnh tranh, khớp với Depth Pilot trong [[migii-hsk-strategy-2026]].
- **JLPT: không cần lo bị app tổng quát lấy mất.** Phân khúc luyện thi đang tăng thị phần. Rủi ro thật là VN co lại và app bản địa mới (KR).

**Đề xuất hành động (cần BO xem xét):**
1. **Pilot kênh trung tâm:** mở rộng mô hình Học Bá × Migii sang 3–5 trung tâm HSK social-first đang tăng (SHZ, Hanki, 86HSK) và 1–2 trung tâm phái cử Nhật. Đo bằng mã đối tác.
2. **Kiểm chứng tệp người Việt tại Nhật** (Riki, Dũng Mori, Migii JLPT JP +35,8% doanh thu). Nếu đúng, đây là tệp lớn nhất đang tăng của JLPT.
3. **Sửa định nghĩa phân khúc** trong script thị phần (mục 6.2), trước khi dùng số −47,6% / −19,4% trong tài liệu chiến lược.

---

## Giới hạn

- CrUX chỉ đo thứ hạng web trên Chrome (cả mobile và desktop), không đo app, Facebook/TikTok/Zalo, hay học offline. Trung tâm VN tuyển sinh chủ yếu qua social nên web trung tâm là proxy yếu cho doanh số trung tâm.
- Bucket CrUX rất thô. Một web nhảy bucket là thay đổi lớn, còn thay đổi trong cùng bucket không thấy được. Kết luận nhóm đáng tin hơn kết luận từng web.
- Google Trends cho từ khóa thương hiệu bị giới hạn truy vấn (HTTP 429) trong phiên này nên chưa lấy được. Xu hướng Google Trends theo kỳ thi lấy từ [[2026-10-google-trends-jlpt-topik-hsk-ielts-9-countries-converted]].
- SimilarWeb bản free bị giới hạn sau 3 lượt tra. Semrush chỉ có 14 domain. Visits của Semrush và SimilarWeb lệch nhau tới 3 lần (dungmori.com: 92K vs 272K).
- Doanh thu web (mục 5) là ước tính mô hình, độ tin cậy thấp.
- Số người thi theo nước của TOPIK và HSK chưa có bản chính thức chi tiết. Phần 2.2 dùng số tổng và số du học sinh làm proxy.

## Nguồn

- CrUX top lists theo quốc gia: [github.com/zakird/crux-top-lists](https://github.com/zakird/crux-top-lists) (tải 13/10/2026; VN T1/2025–T8/2026; JP, KR, TW, ID, TH, MM, NP, IN: T3, T6, T8 2025–2026)
- Semrush public website pages: `data/raw/semrush/2026-10-13-semrush-public-overview-web-luyen-thi.json`
- SimilarWeb: [similarweb.com/website/dungmori.com](https://www.similarweb.com/website/dungmori.com/) (09/2026)
- Sensor Tower: 3 file category Learn Japanese/Korean/Chinese, 01/2025–09/2026 (ngoài repo: `Migii_ops/2027/Thị trường/Sensor Tower/`)
- JASSO / nippon.com, du học sinh tại trường tiếng Nhật 2025: [nippon.com](https://www.nippon.com/ja/japan-data/h02803/), [studyinjapan.go.jp](https://www.studyinjapan.go.jp/ja/statistics/enrollment/data/2605291000.html)
- TOPIK 2025: [Ajunews](https://www.ajunews.com/view/20251009123408602), [Korea JoongAng Daily](https://www.koreajoongangdaily.com/korea/topik-cheating-scandals-fuel-push-for-independent-testing-authority/12786924)
- Du học sinh tại Hàn 2025: [Etoday](https://www.etoday.co.kr/news/view/2500983)
- HSK 2025: [China Daily](https://www.chinadaily.com.cn/a/202511/12/WS6913cfcda310fc20369a486b.html)
- Lao động VN đi nước ngoài 2025: [Vneconomy](https://vneconomy.vn/gan-75-000-nguoi-di-lao-dong-nuoc-ngoai-trong-nua-dau-nam-2025.htm), [VietnamPlus](https://www.vietnamplus.vn/gan-75000-lao-dong-di-lam-viec-o-nuoc-ngoai-trong-6-thang-dau-nam-post1047252.vnp)
- Japan Foundation Survey 2024: [jpf.go.jp](https://www.jpf.go.jp/e/project/japanese/survey/result/)
- PREP: [Vietcetera](https://vietcetera.com/en/prep-secures-7m-in-series-a-funding-to-expand-language-learning-platform), [DealStreetAsia](https://media.dealstreetasia.com/stories/prep-funding-round-367699)
- Dũng Mori: [Tạp chí Công Thương](https://tapchicongthuong.vn/hoc-tieng-nhat--tu-xa---cap-bang-cao-dang-84296.htm)
- THANHMAIHSK: [Joboko](https://vn.joboko.com/cong-ty-tnhh-phat-trien-giao-duc-va-hop-tac-quoc-te-thanhmaihsk-xci193218)

## Related Documents

- [[2026-bo-thi-truong-thi-phan-migii-jlpt-topik-hsk]] — báo cáo gốc chứa nhận định được kiểm tra
- [[2026-10-13-hsk3-su-kien-100-trung-tam-tieng-trung-vn]] — danh sách 100 trung tâm HSK dùng cho phần CrUX
- [[2026-10-06-jlpt-toan-cau-2016-2025-top10-chan-dung-thi-sinh]] — người thi JLPT theo địa bàn
- [[2026-10-08-sensortower-top10-update-timeline-converted]] — top 10 app và timeline update
- [[2026-10-pestel-news-chinese-hsk-converted]] · [[2026-10-pestel-news-cross-cutting-converted]]
- [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]]
