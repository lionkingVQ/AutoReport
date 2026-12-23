# Bản dữ kiện thị trường CN

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **41** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 3 | 100% | 0% | Trung 3 |
| tiếng Nhật | 9 | 44% | 56% | Trung 7 · Latin 2 |
| tiếng Hàn | 12 | 0% | 33% | Trung 12 |
| tiếng Trung | 17 | 59% | 35% | Việt 6 · Trung 6 · Thái 4 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `zh-CN`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii 辞书: 日语学习词典 |
| tiếng Nhật | Migii JLPT | có | Migii JLPT：JLPT 考试 N5-N1 |
| tiếng Nhật | Hey Japan | có | 高效学日语 - HeyJapan |
| tiếng Nhật | Todaii Japanese | có | Todaii: Japanese - 学日文 N5-N1 |
| tiếng Nhật | Mazii Kanji | **không** | — |
| tiếng Trung | Migii HSK | **không** | — |
| tiếng Trung | Hanzii | **không** | — |
| tiếng Trung | Hey China | **không** | — |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | có | HeyKorea - 韩语学习和单字 |
| tiếng Đức | Todaii German | có | Todaii: 学习德语 A1-C1 |

> 4/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_CN_all_2026-09-06_2026-09-07.csv` · quét 816 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | 手机 | 40 | 0.65 | Công nghệ · AI | 小米 18 Fold 中折叠手机发布：首发玄戒 O3 芯片，10999 元起 |
| 2 | 支持 | 52 | 0.44 | Công nghệ · AI | 六部门发文支持丝绸、茶叶、瓷器、酿造等传统产业 2028年培育50家百亿企业 |
| 3 | 发布 | 66 | 0.27 | Công nghệ · AI | 日本关东地区暴雨致多地学校停课 东京都北区一度发布四级避难指示 |
| 4 | 实现 | 30 | 0.57 | Công nghệ · AI | 2026 荣耀全球开发者大会日程公布，MagicOS 11 定档 9 月 15 日晚 |
| 5 | 发布会 | 43 | 0.40 | Doanh nghiệp · thương hiệu | 今晚小米澎程新车上市 发布会还没开五十多家企业祝福先到了：雷军发声 |
| 6 | 智能 | 45 | 0.36 | Công nghệ · AI | 小企业干出大智能——第二十一届中国国际中小企业博览会见闻 |
| 7 | 新品 | 42 | 0.45 | Doanh nghiệp · thương hiệu | 华为、小米密集推出折叠屏手机新品 |
| 8 | song | 21 | 0.95 | Giải trí | Parvati - Full Song | Hanuman Ansh | Sadhu Tiwari | Shobhinaw Satyaa | |
| 9 | 小米 | 67 | 0.22 | Công nghệ · AI | 小米 18 Fold 中折叠手机发布：首发玄戒 O3 芯片，10999 元起 |
| 10 | 芯片 | 31 | 0.45 | Công nghệ · AI | 小米 18 Fold 中折叠手机发布：首发玄戒 O3 芯片，10999 元起 |
| 11 | 公布 | 39 | 0.41 | Công nghệ · AI | 美监管机构调查特斯拉“赛博出租车”安全认证；雷军公布澎程“武士黑套装”丨汽车早参 |
| 12 | 技术 | 31 | 0.45 | Công nghệ · AI | ［央视新闻］订单排到年底！ 千亿级“冷”市场技术热起来了 |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **497** bài báo · chưa gọi tên được 35%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Công nghệ · AI | 72 | 14.5% |
| Sức khoẻ · y tế | 49 | 9.9% |
| Kinh tế · giá cả · việc làm | 31 | 6.2% |
| Giải trí | 29 | 5.8% |
| Khoa học · môi trường | 26 | 5.2% |
| Thể thao | 23 | 4.6% |
| Xe cộ · đi lại | 20 | 4.0% |
| Chính trị · chính quyền | 16 | 3.2% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **10.1%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Chưa đến | New User | 10064 | 11668 | 15.8% | 8.2% | 1.6388 | đủ dày |
| tiếng Trung | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 24927 | 6471 | 29.6% | 16.6% | 2.2196 | đủ dày |
| tiếng Hàn | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 4043 | 9246 | 25.1% | 7.4% | 1.3044 | đủ dày |
| tiếng Đức | Chưa đến | New User | 616 | 1041 | 30.9% | 28.0% | 1.3974 | mỏng — tỉ lệ đọc dè chừng |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 191 ô mốc-tháng, trong đó 65 là mốc ĐIỂM (có ngày xếp được campaign vào) và 126 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 8 | 2 | Quốc khánh 2026 (tuần vàng) · Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Ngày đi làm bù sau Quốc khánh 2026 |
| 2026-11 | 7 | 3 | HSK 1–6 và HSKK kỳ tháng 11/2026 · TOPIK kỳ 109 · Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m |
| 2026-12 | 6 | 2 | Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · JLPT kỳ tháng 12/2026 tại Trung Quốc · CET-4 và CET-6 thi viết kỳ tháng 12/2026 |
| 2027-01 | 7 | — | Tết Dương lịch 2027 |
| 2027-02 | 12 | — | Giao thừa 2027 · Lịch nghỉ Tết 2027 (nghỉ bù và ngày làm bù) · Mùng 1 Tết Nguyên đán 2027 |
| 2027-03 | 2 | — | Xuân vận 2027 · Kỳ họp lưỡng hội 2027 |
| 2027-04 | 2 | 1 | Thanh minh 2027 · TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá |
| 2027-05 | 2 | — | Ngày Lao động 2027 · TOPIK kỳ 112 (dự kiến) — giữa tháng 5/2027 |
| 2027-06 | 4 | 1 | Gaokao 2027 · Tết Đoan Ngọ 2027 · CET-4 và CET-6 kỳ tháng 6/2027 |
| 2027-07 | 3 | — | JLPT kỳ năm 2027 tại Trung Quốc — kỳ tháng 7 · TOPIK kỳ 113 (dự kiến) — cuối tuần thứ hai thá |
| 2027-08 | 2 | — | Sale mùa khai giảng 2027 · Kỷ niệm 100 năm thành lập Quân Giải phóng |
| 2027-09 | 4 | — | Trung thu 2027 |
| 2027-10 | 2 | — | Quốc khánh 2027 (tuần vàng) · TOPIK kỳ 114 (dự kiến) — Chủ nhật tuần thứ ba  |
| 2027-11 | 1 | — | TOPIK kỳ 115 (dự kiến) — Chủ nhật tuần thứ hai |
| 2027-12 | 3 | 1 | JLPT kỳ năm 2027 tại Trung Quốc — kỳ tháng 12 · CET-4 và CET-6 kỳ tháng 12/2027 · Thi cao học kỳ 2028 — vòng sơ khảo |

**14 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Bắc Kinh — nghỉ hè 2027 · Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế · Hai bản HSK có lịch riêng: bản giấy và bản máy khác hạn đăng ký, khác  · Hình thức HSK thi tại nhà chưa hoạt động · Lịch HSK năm 2027 chưa ban hành · Lịch TOPIK bản máy năm 2027 chưa có và chưa suy được · Sale 618 giữa năm 2027 …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

14 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| 安踏 Anta | 「好事发生」新春系列 — Chuyện tốt sẽ đến, bộ Tân Xuân | Tết Nguyên đán 2025 | Sau một năm kinh tế bất định, người trẻ bám vào ngôn ngữ vận may và muốn giữ gốc quê nhà mà vẫn hợp mốt thành  |
| 饿了么 Ele.me | 开工给你刷火箭 — Ngày đi làm lại, tặng bạn một quả tên lửa | Ngày trở lại công sở sau Tết | Cú sốc quay lại bàn làm việc sau Tết là thời điểm tinh thần xuống thấp nhất năm, ai cũng cần một cú đẩy để khở |
| 华为浏览器 Huawei Browser | 不负每一份努力 — Không phụ một phần nỗ lực nào | Kỳ thi đại học Gaokao 2025 | Áp lực thi cử dồn lên cả gia đình, và nỗi sợ chọn sai nguyện vọng là phí 12 năm — từng điểm số phải quy đổi đư |
| 美团闪购 Meituan | 美在泉州 — Cái đẹp ở Tuyền Châu | Trung thu và Quốc khánh — kỳ nghỉ dài mùa thu | Kỳ nghỉ dài là lối thoát hiếm hoi khỏi nhịp làm việc nén; người trẻ đổi đi xa tốn kém lấy trải nghiệm văn hoá  |
| 京东 JD | 把双 11 价格撕一半 — Xé đôi giá 11.11 | Sale 11.11 năm 2025 | Mệt mỏi vì bị dội bom thông tin khuyến mãi, luật chơi rối và giá ảo; người mua chỉ muốn một con số hiểu ngay |
| 美团 Meituan | 骑手委屈关怀计划 — Kế hoạch chăm sóc nỗi ấm ức của shipper | Không neo lịch — neo vào chủ đề lao động nền t | Lao động nền tảng bị đóng khung bằng nhãn đáng thương hoặc bị trách khi trễ đơn, không có kênh hợp lệ nào để n |
| 网易云音乐 NetEase Cloud Music | 马年春节马屁大会 — Đại hội nịnh ngựa Tết năm Ngọ | Tết Nguyên đán 2026 | Tết là lúc buộc phải nói lời chúc mà ai cũng ngại sáo rỗng; người trẻ chuyển sang đùa để né áp lực ứng xử họ h |
| 美团团购 Meituan Groupon | 一聚，胜万句 — Một lần tụ họp, hơn vạn câu | Tết Nguyên đán 2026 | Cô đơn đô thị và quan hệ bị gấp phẳng vào màn hình — cả năm nhắn tin cho nhau nhưng không ngồi chung một bàn ă |
| 泡泡玛特 Pop Mart | THE MONSTERS × FIFA World Cup 2026 联名系列 | World Cup 2026 | Người trẻ mua giá trị cảm xúc qua IP sưu tầm thay vì hàng hiệu; giải đấu là cái cớ hiếm để được thuộc về một đ |
| 京东 JD | 618 惊喜大使 — Đại sứ bất ngờ 618 vào khu làm việc | Sale 618 năm 2026 | Người mua chán KOL diễn; họ thích người nói thẳng, xem hậu trường vận hành như một dạng giải trí, và coi mùa s |
| 美团 (小团 AI) | 世界上最好的球迷 — Cổ động viên tốt nhất thế giới | World Cup 2026 | Nỗi thất vọng kéo dài về đội tuyển nhà: cổ vũ một đội gần như không bao giờ có mặt ở giải là một dạng kiên nhẫ |
| 天猫 Tmall | 看星识爱 — Xem sao biết tình, Thất Tịch quỹ đạo sao | Thất Tịch 2026 | Người trẻ ngại phô trương tình cảm kiểu cũ, chuyển sang tìm giá trị cảm xúc tinh tế và mở rộng dịp tặng quà sa |
| 支付宝 Alipay | 开题了 — Mở đề rồi | Mùa khai giảng 2026 (dùng ngôn ngữ phòng thi) | Ký ức phòng thi là ám ảnh chung của cả một thế hệ; biến đề thi thành trò chơi đường phố cho phép người lớn cườ |
| 小红书 Xiaohongshu | 有余地的生活 — Cuộc sống có khoảng chừa | Không neo lịch — neo vào ra mắt số tạp chí và  | Nhịp sống bị tối ưu hoá đến nghẹt thở khiến người trẻ đô thị coi chừa ra một khoảng trống là xa xỉ phẩm, và mu |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
