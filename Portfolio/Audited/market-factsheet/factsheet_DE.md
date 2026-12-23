# Bản dữ kiện thị trường DE

## 1. Người học ở đây là ai — đọc từ đánh giá App Store

Nguồn: `reviews_category_market_2025-09-01_2026-09-13.csv` · tổng **68** đánh giá có chữ.

| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |
|---|---:|---:|---:|---|
| tiếng Đức | 45 | 89% | 4% | Latin 32 · Việt 9 · Nga 3 |
| tiếng Nhật | 14 | 50% | 21% | Latin 12 · Trung 1 · Nhật 1 |
| tiếng Hàn | 5 | 20% | 40% | Latin 5 |
| tiếng Trung | 4 | 75% | 0% | Việt 3 · Latin 1 |

> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.
> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.

## 2. App đang nói gì với họ — Store Listing bản `de-DE`

| nhóm | app | có bản địa hoá | tiêu đề trên store |
|---|---|:---:|---|
| tiếng Nhật | Mazii | có | Mazii: Japanisch Wörterbuch |
| tiếng Nhật | Migii JLPT | có | Migii JLPT: JLPT test N5-N1 |
| tiếng Nhật | Hey Japan | có | Japanisch lernen: HeyJapan |
| tiếng Nhật | Todaii Japanese | có | Todaii: Japanisch lernen 日本語 |
| tiếng Nhật | Mazii Kanji | có | Mazii Kanji: Japanisch lernen |
| tiếng Trung | Migii HSK | **không** | — |
| tiếng Trung | Hanzii | **không** | — |
| tiếng Trung | Hey China | **không** | — |
| tiếng Hàn | Migii Topik | có | Migii TOPIK 1-6 & EPS TOPIK |
| tiếng Hàn | Hey Korea | có | Koreanisch lernen - HeyKorea |
| tiếng Đức | Todaii German | có | Todaii: Deutsch Lernen A1-C1 |

> 3/11 app **không** có bản địa hoá cho thị trường này — người dùng ở đây đọc bản tiếng Anh mặc định.

## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành

Nguồn: `keywords_DE_all_2026-09-06_2026-09-07.csv` · quét 1524 mục.

| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |
|---:|---|---:|---:|---|---|
| 1 | sachsen | 107 | 0.92 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 2 | sachsen anhalt | 107 | 0.92 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 3 | anhalt | 107 | 0.92 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 4 | in sachsen | 75 | 0.91 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 5 | wahl | 56 | 0.91 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 6 | nach | 108 | 0.32 | Chính trị · chính quyền | Von Moskau direkt nach Kiew: Trumps Gesandte wollen Putins Krieg beend |
| 7 | landtagswahl | 32 | 0.97 | Chính trị · chính quyền | "Signal an Berlin" - SPD-Führung will nach Landtagswahl Korrekturen am |
| 8 | sich | 91 | 0.34 | Chính trị · chính quyền | Donald Trump schockt mit neuem Look: US-Präsident legt sich braune Mäh |
| 9 | wahl in | 31 | 0.87 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 10 | merz | 31 | 0.90 | Chính trị · chính quyền | Wahl in Sachsen-Anhalt 2026: Merz spricht von „schwerster Niederlage s |
| 11 | der afd | 29 | 0.79 | Chính trị · chính quyền | "Vorbote rechtsextremer Siege": US-Medien sehen Erfolg der AfD als Sig |
| 12 | die afd | 25 | 0.92 | Chính trị · chính quyền | Liveticker zur Sachsen-Anhalt-Wahl: ++ Tausende bei Anti-AfD-Demo in B |

> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.

## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ

Nguồn: `signals_classified_20260615_20260913__JP-VN-TW-ID-US-KR-TH-DE-CN.csv` · mẫu số **685** bài báo · chưa gọi tên được 38%.

| chủ đề | số bài | tỷ trọng |
|---|---:|---:|
| Chính trị · chính quyền | 94 | 13.7% |
| Sức khoẻ · y tế | 54 | 7.9% |
| Xung đột quốc tế | 48 | 7.0% |
| Thể thao | 37 | 5.4% |
| Công nghệ · AI | 32 | 4.7% |
| Tội phạm · pháp lý | 27 | 3.9% |
| Khoa học · môi trường | 21 | 3.1% |
| Giải trí | 20 | 2.9% |

**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): **3.9%** của lát báo.

> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.

## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi

| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |
|---|---|---|---:|---:|---:|---:|---:|---|
| tiếng Nhật | Chưa đến | New User | 8534 | 7500 | 27.0% | 15.2% | 1.4457 | đủ dày |
| tiếng Trung | Chưa đến | New User | 2661 | 840 | 47.3% | 40.5% | 1.7369 | mỏng — tỉ lệ đọc dè chừng |
| tiếng Hàn | Chưa đến | New User | 2868 | 3524 | 29.2% | 9.9% | 1.3379 | đủ dày |
| tiếng Đức | Đang khoẻ | MAU1 · R30 Rate1 (giữ) | 29165 | 25417 | 16.3% | 5.5% | 1.4468 | đủ dày |

> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, đọc dè chừng và không dùng để so.

## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào

Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · 346 ô mốc-tháng, trong đó 59 là mốc ĐIỂM (có ngày xếp được campaign vào) và 287 là nền.

| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |
|---|---:|---:|---|
| 2026-10 | 7 | 2 | Lịch TOPIK 2027 dự kiến công bố trong tháng 10 · Cửa đăng ký HSK kỳ tháng 11/2026 (giấy 11/10,  · TestDaF bản giấy kỳ T133 |
| 2026-11 | 8 | 2 | HSK 1–6 và HSKK kỳ tháng 11/2026 · TestDaF bản số · Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m |
| 2026-12 | 6 | 2 | Cửa đăng ký HSK 3.0 kỳ đầu tiên (giấy 16/11, m · Hai buổi HSK riêng của Đức (ngoài lịch toàn cầ · TestDaF bản số |
| 2027-01 | 6 | — | Năm mới và Heilige Drei Könige 2027 (3 bang) · TestDaF bản số |
| 2027-02 | 3 | — | TestDaF bản giấy kỳ T134 |
| 2027-03 | 3 | — | TestDaF bản số · Ostern 2027 (Karfreitag đến Ostermontag) |
| 2027-04 | 3 | 1 | TOPIK kỳ 111 (dự kiến) — cuối tuần thứ hai thá · TestDaF bản số |
| 2027-05 | 5 | — | Ngày Lao động, Christi Himmelfahrt và Pfingstm · TestDaF bản giấy kỳ T135 · Fronleichnam 2027 (6 bang) |
| 2027-06 | 2 | — | TestDaF bản số |
| 2027-07 | 1 | — | World Cup nữ 2027 (Đức đã giành vé) |
| 2027-08 | 2 | 1 | TestDaF bản số và bản giấy kỳ T136 |
| 2027-09 | 3 | — | TestDaF bản số và bản giấy kỳ T137 |
| 2027-10 | 4 | — | TestDaF bản số và bản giấy kỳ T138 · TOPIK kỳ 114 (dự kiến) — thứ Bảy 16/10/2027 |
| 2027-11 | 4 | — | TestDaF bản số và bản giấy kỳ T139 |
| 2027-12 | 2 | — | Mùa mua sắm Giáng sinh — chợ Nürnberg 2027 · Nghỉ Giáng sinh 2027/2028 (dải toàn quốc) |

**24 mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, chúng mô tả bối cảnh: Allerheiligen 2026 và 2027 (chỉ 5 bang) · Buß- und Bettag (chỉ bang Sachsen) · Bốn kỳ bầu cử bang năm 2027 · Chỉ có MỘT ngày lễ liên bang, còn lại do từng bang · Cửa đăng ký TOPIK KHÔNG phải một mốc — tám nước tám cửa, chênh nhau tớ · Giáng sinh 2026 và 2027 (toàn quốc) · Goethe KHÔNG CÓ và sẽ không có lịch thi cấp quốc gia — theo thiết kế,  · HSK KHÔNG phải hệ hai đỉnh — chạy 11 đợt một năm, chỉ nghỉ tháng có Tế …

> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm vào tháng thi.

## 7. Brand phủ mass đang nói gì với họ

15 campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** (nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).

| brand | campaign | dịp neo | tension |
|---|---|---|---|
| Vodafone × BVB | Go Real Life — Phim Giáng sinh với buổi hát tập thể của  | Giáng sinh 2025 và cao điểm mùa bóng Bundeslig | Người Đức sống quá nhiều trên màn hình; kỳ nghỉ dài cuối năm là lúc nhu cầu gặp mặt ngoài đời bật lên mạnh nhấ |
| Volkswagen | Schneller als erwartet — Nhanh hơn mong đợi | Giáng sinh 2025, tối mở quà 24/12; đồng thời m | Kinh tế bất định và ngành ô tô Đức đang co cụm — thương hiệu quốc dân chọn giọng hài hước, nhẹ nhõm thay vì ho |
| Otto | Schenkt euch Freude, die bleibt — Hãy tặng nhau niềm vui | Giáng sinh 2025 và mùa sale cuối năm, đi trước | Sức mua yếu và giá cả leo thang khiến người Đức soi kỹ món này dùng được bao lâu thay vì mua nhiều |
| dm-drogerie markt | Bescherung in der Badehose — Mở quà trong quần bơi | Giáng sinh 2025 | Áp lực phải có một kỳ nghỉ đúng khuôn mẫu (khăn quàng, rượu nóng, ngỗng quay); brand lật ngược bằng bối cảnh h |
| Kleinanzeigen | Green Sunday / grünstig — Chủ nhật Xanh, xanh mà rẻ | Black Friday 2025 — dựng làm đối trọng trực di | Chi phí sinh hoạt căng khiến mua rẻ và mua ít lại chập vào nhau; cơn say giảm giá cuối năm bị chính người tiêu |
| Deutsche Telekom | Not A Passenger — Không phải kẻ ngồi ké | Không neo dịp lễ — nhánh Gen Z quốc tế | Quá tải số và áp lực phải là ai đó theo chuẩn người lạ trên mạng: 21% Gen Z thấy quá tải vì social, 47% người  |
| Deutsche Telekom | Unlimited Pitches — Những màn pitch không giới hạn | Không neo dịp lễ — đẩy gói cước gia đình | Giá cước và chi phí sinh hoạt: hộ nhiều thành viên phải tính toán gộp gói để kéo giá mỗi hợp đồng xuống |
| Deutsche Telekom / MagentaTV | Eigentlich wollten wir dich behalten — Thật ra chúng tôi | World Cup 2026 (hậu giải) — chuyên gia bình lu | Bóng đá là chỗ hiếm hoi nước Đức còn chung một cảm xúc; việc tuyển quốc gia thay HLV được cả nước theo dõi như |
| Rewe | Dein Rewe Match — Cú match Rewe của bạn | Mùa tuyển sinh học nghề — đúng nhịp học sinh v | Thiếu nhân lực gặp đúng áp lực chọn nghề của thanh thiếu niên vừa xong phổ thông: bán lẻ phải đi tìm người tha |
| Edeka | Survival of the Frischest — Kẻ tươi nhất mới sống sót | Không neo dịp lễ — đẩy ngành hàng đông lạnh | Ngân sách eo hẹp đẩy người Đức về phía hàng đông lạnh (rẻ hơn, ít bỏ phí hơn), nhưng định kiến đồ đông lạnh là |
| Haribo × Ritter Sport | Der süßeste Brand-Swap Deutschlands — Màn hoán đổi thươn | 25 năm một dòng sản phẩm — dịp thương hiệu, kh | Hai biểu tượng bánh kẹo nội địa bắt tay — chạm đúng niềm tự hào hàng Đức trong giai đoạn người tiêu dùng đang  |
| Haribo | Cắm sâu vào làng nhạc Schlager | 25 năm một dòng sản phẩm, mùa hè và mùa lễ hội | Bản sắc bình dân: dòng nhạc Schlager là văn hoá đại chúng Đức vốn bị giới sành điệu cười, nhưng lại là chỗ ngư |
| Kaufland | Ice, Ice, Baby | Cao điểm mùa hè | Chi phí sinh hoạt: mùa hè là dịp chi tiêu vặt tăng, thương hiệu đẩy nhãn riêng làm lối thoát vẫn vui mà rẻ |
| Burger King Deutschland | Burger King Most Wanted | Mùa hè 2026, ngay trước và trong giai đoạn Wor | Giải trí đại chúng làm chỗ xả: người Đức mùa hè tìm những khoảnh khắc nhẹ, ồn ào, có nhạc — thương hiệu gắn mì |
| IKEA × Deutsche Bahn | Pop-up-Store im Nürnberger Hauptbahnhof — Cửa hàng pop-u | Không neo dịp lễ — thử nghiệm format bán lẻ tạ | Hạ tầng đường sắt và quỹ thời gian bị bào mòn: người Đức đứng chờ tàu rất nhiều, nên thương hiệu đi tìm họ nga |

> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải chuyện riêng của một ngành.
