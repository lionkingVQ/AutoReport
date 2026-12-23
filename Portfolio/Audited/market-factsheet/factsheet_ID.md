# Bản dữ kiện thị trường ID

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **94** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 8 | 88% | 0% | Latin 8 |
| tiếng Nhật | 74 | 80% | 14% | Latin 68 · Nhật 5 · Trung 1 |
| tiếng Trung | 12 | 67% | 25% | Latin 12 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `id`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii - Kamus Jepang |
| tiếng Nhật | Migii JLPT | có | Migii JLPT: Japanese JLPT test |
| tiếng Nhật | Hey Japan | có | Belajar Bahasa Jepang HeyJapan |
| tiếng Nhật | Todaii Japanese | có | Todaii: Belajar Bahasa Jepang |
| tiếng Nhật | Mazii Kanji | có | Mazii: Belajar Kanji Jepang |
| tiếng Trung | Migii HSK | **không** | — |
| tiếng Trung | Hanzii | có | Hanzii: Kamus Mandarin AI HSK |
| tiếng Trung | Hey China | **không** | — |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | **không** | — |
| tiếng Đức | Todaii German | có | Todaii: Belajar bahasa Jerman |

> 3/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_ID_all_2026-09-06_2026-09-07.csv` · quét 1480 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | krakatau | 125 | 0.81 | Thiên tai · thời tiết | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 2 | anak | 134 | 0.72 | Thiên tai · thời tiết | Negaranya Krisis Anak, Mantan Politisi Jepang Lahirkan Anak ke-7 demi  |
| 3 | anak krakatau | 118 | 0.81 | Thiên tai · thời tiết | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 4 | gunung | 107 | 0.82 | Thiên tai · thời tiết | Enam Gunung Api Erupsi di Hari yang Sama, Apakah Tanda Bencana Besar? |
| 5 | erupsi | 84 | 1.00 | Thiên tai · thời tiết | Enam Gunung Api Erupsi di Hari yang Sama, Apakah Tanda Bencana Besar? |
| 6 | gunung anak | 89 | 0.85 | Thiên tai · thời tiết | Gunung Anak Krakatau dan Ili Lewotolok Meletus Tadi Malam |
| 7 | vulkanik | 94 | 0.68 | Thiên tai · thời tiết | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 8 | abu vulkanik | 84 | 0.69 | Thiên tai · thời tiết | BMKG Tak Lagi Cantumkan Jakarta Terdampak Abu Vulkanik Anak Krakatau |
| 9 | erupsi gunung | 55 | 1.00 | Thiên tai · thời tiết | Hakim Terjebak Dampak Erupsi Gunung Anak Krakatau, Sidang Praperadilan |
| 10 | untuk | 140 | 0.28 | Thiên tai · thời tiết | Qatar: Negara Teluk Tak Bisa Hanya Andalkan AS untuk Keamanan Regional |
| 11 | akibat | 55 | 0.69 | Thiên tai · thời tiết | Polisi Ungkap Motif Pembunuhan Kakak-Adik yang Ditemukan Tinggal Keran |
| 12 | polisi | 33 | 0.94 | Tội phạm · pháp lý | UU Polri Digugat ke MK, Protes Ribuan Polisi Aktif Duduki Jabatan Sipi |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **1036** bài báo · chưa gọi tên được 31%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Thiên tai · thời tiết | 196 | 18.9% |
| Chính trị · chính quyền | 111 | 10.7% |
| Sức khoẻ · y tế | 74 | 7.1% |
| Tội phạm · pháp lý | 72 | 6.9% |
| Xung đột quốc tế | 44 | 4.2% |
| Thể thao | 43 | 4.2% |
| Khoa học · môi trường | 25 | 2.4% |
| Công nghệ · AI | 24 | 2.3% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **6.6%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Đến rồi rơi | R7 Rate1 · Onboarding CR1 | 186580 | 286681 | 21.9% | 5.1% | 1.588 | đủ dày |
| tiếng Trung | Đến rồi rơi | R7 Rate1 · Onboarding CR1 | 15168 | 40745 | 20.8% | 7.3% | 2.0205 | đủ dày |
| tiếng Hàn | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 4848 | 8514 | 21.7% | 7.2% | 1.3947 | đủ dày |
| tiếng Đức | Chưa đến | New User | 9485 | 14269 | 17.1% | 4.9% | 1.4251 | đủ dày |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 272 ô mốc-tháng, trong đó 64 là mốc ĐIỂM (có ngày xếp được campaign vào) và 208 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 8 | 3 | TKA 2026 — thi thử và tổng duyệt · Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Cửa đăng ký HSK kỳ tháng 11/2026 (giấy 11/10,  |
| 2026-11 | 7 | 2 | TKA 2026 — kỳ thi chính · HSK 1–6 và HSKK kỳ tháng 11/2026 · Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m |
| 2026-12 | 10 | 2 | Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · TKA 2026 — thi bổ sung và công bố kết quả · JLPT kỳ tháng 12/2026 tại Indonesia |
| 2027-01 | 6 | — | Tết Dương lịch 2027 · Isra Mikraj 2027 · Chương trình lao động Hàn Quốc (EPS-TOPIK) kỳ  |
| 2027-02 | 5 | — | Chương trình lao động Hàn Quốc (EPS-TOPIK) kỳ  · Tết Nguyên đán 2578 Kongzili · Mốc bắt đầu tháng chay 1448 H (mốc đổi nhịp si |
| 2027-03 | 8 | — | Mùa về quê và quay lại thành phố 2027 · Chuỗi nghỉ dài nhất năm 2027 quanh Lebaran · Nyepi và năm mới Saka 1949 |
| 2027-04 | 1 | 1 | TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá |
| 2027-05 | 5 | — | Ngày Lao động và Lễ Thăng Thiên 2027 · TOPIK kỳ 112 (dự kiến) — giữa tháng 5/2027 · Idul Adha 1448 H |
| 2027-06 | 3 | — | Ngày Pancasila và năm mới Hồi lịch 1449 H |
| 2027-07 | 4 | 1 | JLPT kỳ năm 2027 tại Indonesia — kỳ tháng 7 · TOPIK kỳ 113 (dự kiến) — cuối tuần thứ hai thá |
| 2027-08 | 2 | — | Maulid Nabi và Quốc khánh Indonesia lần thứ 82 |
| 2027-09 | 1 | — | SEA Games 2027 tại Malaysia (Indonesia dự) |
| 2027-10 | 1 | — | TOPIK kỳ 114 (dự kiến) — Chủ nhật tuần thứ ba  |
| 2027-11 | — | — | — |
| 2027-12 | 3 | 1 | JLPT kỳ năm 2027 tại Indonesia — kỳ tháng 12 · Giáng sinh 2027 |

**21 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Chuỗi sale 9.9 đến 12.12 năm 2027 · Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · EPS-TOPIK các đợt còn lại đã mở tuyển nhưng CHƯA ẤN ĐỊNH NGÀY · Goethe KHÔNG CÓ và sẽ không có lịch thi cấp quốc gia — theo thiết kế,  · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế · Hai bản HSK có lịch riêng: bản giấy và bản máy khác hạn đăng ký, khác  · Hình thức HSK thi tại nhà chưa hoạt động · Học kỳ 1 năm học 2026/2027 (Jakarta) …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

22 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| Marjan (Lasallefood) | Tikus Rakus — Chuột tham lam | Kỳ nghỉ dài đầu tháng 3 — phim nhiều tập chiếu | Tham nhũng và chuột đeo cà vạt đục khoét hệ thống tài chính số — kẻ ăn cắp càng nuốt tài sản càng phình to |
| Marjan (Lasallefood) | JKTerra (Calon Arang 2108) | Kỳ nghỉ dài 2025 | Lo sợ bị công nghệ và AI chiếm quyền kiểm soát đời sống; truyền thuyết dân gian đặt cạnh nỗi bất an rất hiện t |
| BCA (ngân hàng) | Ramadan Pertama Aku dan Ayah — Kỳ đầu tiên của tôi và ch | Kỳ nghỉ dài và mùa về quê 2026 | Người cha làm trụ cột thầm lặng; 18 năm vắng mặt không phải vì đi làm xa mà vì đi tù — khoảng trống cha con kh |
| Toyota Astra Motor | Teruskan Kebersamaan Bersama Kebaikan — Tiếp nối sự gắn  | Kỳ nghỉ dài và mùa về quê 2026 (xe là phương t | Ghế trống của người thân đã mất; gia đình phải giữ gắn bó khi người trụ cột không còn |
| Telkomsel | Telkomsel Siaga — Jalani Sepenuh Hati, Sống trọn lòng | Kỳ nghỉ dài 2026 | Gia đình bị công việc và hoàn cảnh xé lẻ — người đi làm xa chỉ gặp nhau qua màn hình |
| Gojek (GoTo) | Pasti Ada Jalan untuk Silaturahmi — Luôn có cách để giữ  | Kỳ nghỉ dài và mùa về quê 2026; cao điểm đặt đ | Chi phí đi lại và gửi quà tăng vọt đúng lúc túi tiền căng; người ở xa vẫn phải có mặt |
| GoPay (GoTo) | War Trakjil — Cuộc đua Trakjil, chuyển tiền trúng quà | Kỳ nghỉ dài 2026 và mùa tiền chuyển tay nhau ( | Tiền chảy mạnh giữa người thân trước kỳ nghỉ — ai cũng vừa chuyển vừa mong có phần cho mình |
| GoPay (GoTo) | Judi Pasti Rugi — Cờ bạc chắc chắn lỗ | KHÔNG neo lễ — neo vào khủng hoảng cờ bạc trực | Cờ bạc trực tuyến hút sạch tiền của người thu nhập thấp và thanh niên; nợ và mất việc |
| Honda / Astra Honda Motor | Honda Rest Area — Trạm dừng Honda | Mùa về quê bằng xe máy, kỳ nghỉ dài 2025 | Người đi xe máy về quê chạy 7–12 tiếng liên tục, cần nghỉ 15 phút mỗi 2 tiếng nhưng trạm nghỉ dồn hết vào vài  |
| Sprite (Coca-Cola) | SPRITE Fizz | Không neo lễ — neo vào đời sống thường nhật và | Người Indonesia mỗi vùng một cách kêu lên khi sảng khoái, nhưng quảng cáo nước ngọt bao năm ép tất cả vào một  |
| Indomie (Indofood) | #HadapiDenganIndomieJumbo — Đối đầu với đời bằng Indomie | Không neo lễ — neo vào nhịp sống thường nhật | Gánh nặng cỡ jumbo của đời sống đô thị: đòi hỏi vô lý từ người thân và người yêu, và một bữa mì là nghi thức n |
| Shopee | 9.9 Super Shopping Day (jingle Lebih Hemat, Lebih Cepat) | Ngày số đôi 9.9 | Săn giá và ship rẻ là kỹ năng sống; tiết kiệm được nói thẳng thành khẩu hiệu |
| Shopee | 9.9 Super Shopping Day 2026 (jingle Kasih Aba-Aba 2.0) | Ngày số đôi 9.9 | Cùng một nhu cầu tiết kiệm, nhưng lần này nói bằng nhạc bản địa thay vì thần tượng ngoại |
| Shopee | 17.8 Festival Pilih Lokal — Lễ hội 17.8, chọn hàng nội | Quốc khánh 17/8 (kỷ niệm 80 năm) | Tự hào dân tộc được quy đổi thành hành vi mua hàng nội; tiểu thương là nhân vật chính |
| McDonald's Indonesia | Ini Rasa Kita — Đây là vị của chúng ta | Quốc khánh 17/8 (năm thứ 11 của campaign, trùn | Một chuỗi ngoại phải chứng minh mình trọn vẹn Indonesia bằng công thức gia đình các vùng miền |
| SariWangi (Unilever) | Waktunya Ngeteh Indonesia — Đã đến giờ uống trà, Indones | Quốc khánh 17/8 (kỷ niệm 81 năm) | Mỗi vùng mừng lễ một kiểu nhưng cùng một tinh thần; cộng đồng vùng trồng trà thường bị bỏ quên trong bức tranh |
| AQUA (Danone) | Ademin Indonesia / Kaum Adem — Làm mát Indonesia, Phe má | Quốc khánh 17/8 (kỷ niệm 81 năm) | Không gian công cộng đang được giành lại; mát dịu như đối trọng với một đời sống đô thị nóng nảy, chật chội |
| Bank Jago | Berkantong Royong — Chung túi tương trợ | Kỳ nghỉ dài 2026 — thời điểm quán ăn bình dân  | Tiểu thương quán ăn bình dân và hộ kinh doanh nhỏ tự nâng nhau lên bằng nguồn lực gần như bằng không |
| NIVEA × GrabAds | Beauty Commerce Funnel on Wheels (cơ chế Ride-Try-Buy) | Không neo lễ — neo vào giờ kẹt xe hằng ngày | Người Jakarta mất hơn 108 giờ mỗi năm ngồi trong xe — thời gian chết được biến thành quầy thử sản phẩm |
| Gramedia | Rayakan Cerita Barumu — Mừng chương mới của bạn | Năm học mới (tháng 7) | Sắm sửa đầu năm học là một đợt chi lớn với hộ gia đình — giá từng món được nêu thẳng làm điểm bám |
| Mie Sedaap (Wings Food) | BuBaRan — Buka Bareng, cùng nhau mở bữa | Kỳ nghỉ dài và mùa về quê 2025 — nội dung làm  | Đường về quê dài và buồn; tiêu thụ mì ăn liền tăng 8,4% trong kỳ |
| Extra Joss (Bintang Toedjoe) | Laki Berani Extra Laen — Đàn ông dám khác đi | Không neo lễ — neo vào chuyển dịch định nghĩa  | Chữ LAKI (đàn ông đích thực) bị nhốt trong khuôn cơ bắp đã lỗi thời; thanh niên không thấy mình trong đó |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
