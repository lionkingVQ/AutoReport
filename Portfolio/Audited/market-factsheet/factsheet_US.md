# Bản dữ kiện thị trường US

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **127** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 11 | 73% | 18% | Latin 9 · Nga 1 · Việt 1 |
| tiếng Nhật | 84 | 55% | 24% | Latin 71 · Việt 7 · Trung 3 |
| tiếng Hàn | 10 | 70% | 10% | Việt 5 · Latin 4 · Hàn 1 |
| tiếng Trung | 22 | 73% | 23% | Việt 12 · Latin 10 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `en-US`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii - Japanese Dictionary |
| tiếng Nhật | Migii JLPT | có | Migii JLPT: JLPT test N5-N1 |
| tiếng Nhật | Hey Japan | có | Learn Japanese: HeyJapan |
| tiếng Nhật | Todaii Japanese | có | Todaii: Learn Japanese N5-N1 |
| tiếng Nhật | Mazii Kanji | có | Mazii: Japanese Kanji Study |
| tiếng Trung | Migii HSK | có | Chinese HSK Learn&Test: Migii |
| tiếng Trung | Hanzii | có | Hanzii - Learn Chinese & HSK |
| tiếng Trung | Hey China | có | HeyChina: Learn Chinese |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | có | Learn Korean, Hangul: HeyKorea |
| tiếng Đức | Todaii German | có | Todaii: Learn German A1-C1 |

> 0/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_US_all_2026-09-06_2026-09-07.csv` · quét 1505 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | germany | 19 | 0.63 | Chính trị · chính quyền | Germany's AfD calls for parties to work with it after Saxony-Anhalt wi |
| 2 | after | 101 | 0.15 | Chính trị · chính quyền | Germany's AfD calls for parties to work with it after Saxony-Anhalt wi |
| 3 | far right | 11 | 0.73 | Chính trị · chính quyền | France’s Far-Right Chief Bardella Wants Ukraine to Pay for Europe’s He |
| 4 | right | 17 | 0.47 | Chính trị · chính quyền | France’s Far-Right Chief Bardella Wants Ukraine to Pay for Europe’s He |
| 5 | election | 9 | 0.78 | Chính trị · chính quyền | 5 dead after crash at Miami Airport. And, Germany's far-right wins sta |
| 6 | state election | 7 | 1.00 | Chính trị · chính quyền | 5 dead after crash at Miami Airport. And, Germany's far-right wins sta |
| 7 | over | 54 | 0.15 | Tội phạm · pháp lý | As Nepal identifies those killed in the floods, questions grow over Ch |
| 8 | rodwave | 14 | 0.50 | Giải trí | Rod Wave - I Am (Official Audio) |
| 9 | rod wave | 14 | 0.50 | Giải trí | Rod Wave - I Am (Official Audio) |
| 10 | state | 19 | 0.42 | Chính trị · chính quyền | Police in eastern German state defuse 21 explosive devices found near  |
| 11 | cancer | 9 | 0.78 | Sức khoẻ · y tế | Personalized mRNA cancer vaccines offer new hope. We explain |
| 12 | party | 15 | 0.67 | Chính trị · chính quyền | Party's over for crypto scammers who went on a spending spree after a  |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **889** bài báo · chưa gọi tên được 45%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Công nghệ · AI | 62 | 7.0% |
| Chính trị · chính quyền | 58 | 6.5% |
| Sức khoẻ · y tế | 56 | 6.3% |
| Xung đột quốc tế | 50 | 5.6% |
| Thể thao | 42 | 4.7% |
| Khoa học · môi trường | 39 | 4.4% |
| Tội phạm · pháp lý | 37 | 4.2% |
| Giải trí | 30 | 3.4% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **4.8%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Chưa đến | New User | 29166 | 32925 | 17.1% | 5.7% | 1.3881 | đủ dày |
| tiếng Trung | Chưa đến | New User | 8574 | 3182 | 27.7% | 19.3% | 1.8057 | đủ dày |
| tiếng Hàn | Đến rồi rơi | R7 Rate1 · Onboarding CR1 | 6756 | 11758 | 21.6% | 5.5% | 1.2481 | đủ dày |
| tiếng Đức | Chưa đến | New User | 1439 | 1115 | 23.5% | 19.9% | 1.1534 | mỏng — tỉ lệ đọc dè chừng |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 214 ô mốc-tháng, trong đó 37 là mốc ĐIỂM (có ngày xếp được campaign vào) và 177 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 5 | 2 | Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Cửa đăng ký HSK kỳ tháng 11/2026 (giấy 11/10,  · Columbus Day 2026 |
| 2026-11 | 7 | 2 | HSK 1–6 và HSKK kỳ tháng 11/2026 · TOCFL tại Mỹ — buổi duy nhất · Veterans Day 2026 |
| 2026-12 | 4 | 2 | Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · HSK ĐỔI SANG PHIÊN BẢN 3.0 — khai thi toàn cầu · Giáng sinh 2026 |
| 2027-01 | 2 | — | Năm mới và ngày Martin Luther King 2027 |
| 2027-02 | 3 | — | Presidents Day 2027 |
| 2027-03 | 3 | — | Nghỉ xuân 2027 (khung chung) · Giải Oscar lần 99 · March Madness 2027 (bóng rổ NCAA nam) |
| 2027-04 | 3 | 1 | TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá |
| 2027-05 | 2 | — | Kỳ thi AP tháng 5/2027 · Memorial Day 2027 |
| 2027-06 | 1 | — | Juneteenth 2027 (nghỉ bù) |
| 2027-07 | 1 | — | Quốc khánh Mỹ 2027 (nghỉ bù) |
| 2027-08 | — | — | — |
| 2027-09 | 1 | — | Labor Day và Columbus Day 2027 |
| 2027-10 | 2 | — | Labor Day và Columbus Day 2027 · TOPIK kỳ 114 (dự kiến) — thứ Bảy 16/10/2027 |
| 2027-11 | 2 | — | Veterans Day và Lễ Tạ ơn 2027 |
| 2027-12 | 1 | — | Giáng sinh 2027 (nghỉ bù) |

**15 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế · Hai bản HSK có lịch riêng: bản giấy và bản máy khác hạn đăng ký, khác  · Hình thức HSK thi tại nhà chưa hoạt động · Lịch HSK năm 2027 chưa ban hành · Lịch TOPIK bản máy năm 2027 chưa có và chưa suy được · Mùa tựu trường 2027 · Mỹ KHÔNG có lịch năm học chung — do từng bang và học khu …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

20 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| Coca-Cola | Drink In America — phim I'd Like to Buy America a Coke | Quốc khánh Mỹ 4/7 — kỷ niệm 250 năm lập quốc | Nỗi lo chia rẽ xã hội và tâm lý ngày càng tiêu cực về sự đoàn kết quốc gia, đúng vào mốc 250 năm |
| Coca-Cola | The World Will Wait — Thế giới sẽ đợi thôi | Không neo dịp | Nhịp công việc và màn hình nuốt mất bữa ăn chung; kết nối thật luôn bị đẩy xuống sau việc khẩn cấp |
| Mountain Dew (PepsiCo) | An American Original — Tasting Great Since '48 | Quốc khánh Mỹ 4/7 — kỷ niệm 250 năm, cộng mùa  | Tự hào gốc gác Mỹ và hoài niệm di sản thương hiệu, đi kèm tâm lý săn giá hời giữa lúc chi tiêu bị siết |
| Pepsi Zero Sugar | TVC Super Bowl LX nhại quảng cáo gấu Bắc Cực của đối thủ | Super Bowl LX (08/02/2026) | Cuộc so kè cola trăm năm là một ký ức chung; người Mỹ thích thương hiệu tự giễu và giễu đối thủ hơn là rao sản |
| Lay's (PepsiCo) | Last Harvest và The Lay's Challenge | Super Bowl LX | Nông trại gia đình và nguồn gốc thật của thực phẩm — nhu cầu biết đồ mình ăn đến từ đâu |
| Budweiser | American Icons, thuộc nền tảng Made of America | Super Bowl LX nối sang kỷ niệm 250 năm lập quố | Hoài niệm và tự hào di sản Mỹ: thương hiệu 150 tuổi soi mình vào sinh nhật 250 năm của đất nước |
| Bud Light | Keg | Super Bowl LX | Văn hoá tụ tập xem bóng bầu dục, hài hước bạn bè |
| Hellmann's (Unilever) | Sweet Sandwich Time, thuộc nền tảng Make Taste Not Waste | Super Bowl LX | Tiếc của và lãng phí đồ ăn thừa trong tủ lạnh giữa lúc giá thực phẩm leo thang |
| Dove (Unilever) | The Game is Ours — Cuộc chơi này là của chúng tôi | Super Bowl LX | Áp lực ngoại hình tuổi dậy thì khiến các bé gái tự ti rồi bỏ luôn thể thao |
| State Farm | Stop Livin' on a Prayer — Đừng sống bằng cầu may nữa | Super Bowl LX — trở lại sau khi rút quảng cáo  | Tâm lý phó mặc may rủi: mua bảo hiểm rẻ cho xong giữa lúc chi phí sinh hoạt tăng, đến lúc cần mới biết chỉ đượ |
| DoorDash | The Big Beef | Super Bowl LX | Chán quảng cáo Super Bowl bóng bẩy; khán giả trẻ tin nội dung mạng xã hội hơn TVC 8 triệu USD |
| Liberty Mutual | Liberty Biberty | Không neo dịp | Người Mỹ nhớ meme lâu hơn nhớ quảng cáo — thương hiệu biến một câu nói hớ lan truyền năm 2019 thành tài sản |
| Target | All of the Above — chơi chữ kiểu câu trắc nghiệm | Back-to-school bậc phổ thông | Phụ huynh bị ép chọn giữa ngân sách và kiểu dáng khi sắm đồ cho con — chi phí học hành là điểm đau số một họ n |
| Target | Hey Mom, I'm at Target — Mẹ ơi, con đang ở Target | Back-to-college | Sinh viên rời nhà lần đầu: vừa muốn tự lập vừa vẫn phụ thuộc ví của mẹ |
| Walmart | Back to School Is Back | Back-to-school 2026 | Lạm phát và nỗi lo chi phí học hành: chi tiêu mỗi trẻ giảm 6% sau điều chỉnh lạm phát; gần 60% người tiêu dùng |
| Amazon | Bộ spot tựu trường 2026 (Kids Are Expensive, Dinosaurs a | Back-to-school 2026 | Chi phí nuôi con đi học đè lên vai bố mẹ, cộng sự hỗn loạn và kiệt sức của phụ huynh mùa chuẩn bị năm học |
| Verizon | 3-Year Price Lock Guarantee và Free Phone Guarantee | Không neo dịp | Lạm phát và nỗi sợ hoá đơn tự tăng — người Mỹ muốn sự dễ đoán về giá |
| Duolingo | Bad Bunny 101 | Super Bowl LX — chương trình giữa giờ của một  | Tiếng Tây Ban Nha là ngôn ngữ phổ biến thứ hai ở Mỹ; sợ đứng ngoài khoảnh khắc văn hoá lớn nhất năm vì không h |
| Duolingo | Duo Is Dead — Duo đã chết | Không neo dịp | Mệt mỏi với quảng cáo chỉn chu: thế hệ Z tương tác với thương hiệu như với một nhân vật có drama; đồng thời tự |
| Duolingo | The Phonetic Collection — Bộ sưu tập phiên âm | Tuần lễ thời trang New York 09/2026 | Khoảng cách giữa sự tự tin và độ chính xác: 62% người Mỹ tin mình đọc đúng tên một nhà mốt nhưng chỉ 15% đọc đ |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
