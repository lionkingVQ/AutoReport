# Xu hướng thị trường VN — 2026-09-06 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-13  
**Kỳ dữ liệu:** 2026-09-06 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 1094 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 405/1093 (37.1%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u8  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Giải trí · người nổi tiếng · phim · nhạc · truyền hình** · **Tội phạm · pháp lý · điều tra** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 5 nguồn độc lập, tổng 49 dòng (google_news (25 dòng), google_trends (1 dòng), news_outlet (13 dòng), x_trends (7 dòng), youtube (3 dòng))
- ⚠ **80 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 183/406 (45.1%) | 4/10 | 62/328 (18.9%) | 21/21 | 135/151 (89.4%) | 0/177 (0.0%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 18/406 (4.4%) | 0/10 | 7/328 (2.1%) | 0/21 | 4/151 (2.6%) | 170/177 (96.0%) |
| Tội phạm · pháp lý · điều tra | 15/406 (3.7%) | 0/10 | 56/328 (17.1%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Chính trị · chính quyền · bầu cử | 16/406 (3.9%) | 0/10 | 39/328 (11.9%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Thể thao | 25/406 (6.2%) | 2/10 | 23/328 (7.0%) | 0/21 | 2/151 (1.3%) | 0/177 (0.0%) |
| Công nghệ · AI · sản phẩm số | 25/406 (6.2%) | 1/10 | 13/328 (4.0%) | 0/21 | 7/151 (4.6%) | 3/177 (1.7%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 13/406 (3.2%) | 2/10 | 26/328 (7.9%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 19/406 (4.7%) | 0/10 | 15/328 (4.6%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 14/406 (3.4%) | 0/10 | 13/328 (4.0%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 15/406 (3.7%) | 0/10 | 9/328 (2.7%) | 0/21 | 0/151 (0.0%) | 2/177 (1.1%) |
| Kinh tế · tài chính · giá cả · việc làm | 14/406 (3.4%) | 0/10 | 9/328 (2.7%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 10/406 (2.5%) | 0/10 | 12/328 (3.7%) | 0/21 | 1/151 (0.7%) | 0/177 (0.0%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 12/406 (3.0%) | 0/10 | 10/328 (3.0%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Khoa học · môi trường · vũ trụ | 12/406 (3.0%) | 0/10 | 8/328 (2.4%) | 0/21 | 0/151 (0.0%) | 2/177 (1.1%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 6/406 (1.5%) | 0/10 | 10/328 (3.0%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 5/406 (1.2%) | 1/10 | 7/328 (2.1%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 3/406 (0.7%) | 0/10 | 3/328 (0.9%) | 0/21 | 2/151 (1.3%) | 0/177 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/406 (0.2%) | 0/10 | 5/328 (1.5%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 0/406 (0.0%) | 0/10 | 1/328 (0.3%) | 0/21 | 0/151 (0.0%) | 0/177 (0.0%) |
| **Tổng mục quan sát** | 406 | 10 | 328 | 21 | 151 | 177 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Israel lại tấn công dữ dội vào Lebanon | Khác / chưa phân loại | — | Israel lại tấn công dữ dội vào Lebanon |
| 2 | Nga diễu binh đón Tổng Bí thư, Chủ tịch nước Tô Lâm tại sân  | Chính trị · chính quyền · bầu cử | — | Nga diễu binh đón Tổng Bí thư, Chủ tịch nước Tô Lâm tại sân bay |
| 3 | Tổng Bí thư, Chủ tịch nước và Phu nhân bắt đầu thăm cấp Nhà  | Chính trị · chính quyền · bầu cử | — | Tổng Bí thư, Chủ tịch nước và Phu nhân bắt đầu thăm cấp Nhà nước Liên bang Nga |
| 4 | Iran bắn hạ hàng loạt UAV Reaper, Mỹ ra quyết định đáng chú  | Khác / chưa phân loại | — | Iran bắn hạ hàng loạt UAV Reaper, Mỹ ra quyết định đáng chú ý |
| 5 | Đảo nổi phủ cây xanh 'thoắt ẩn thoắt hiện' | Khác / chưa phân loại | — | Đảo nổi phủ cây xanh 'thoắt ẩn thoắt hiện' |
| 6 | "Búp bê" Tây Ban Nha giành Á hậu 1 Miss World: Sắc vóc, gia  | Khác / chưa phân loại | — | "Búp bê" Tây Ban Nha giành Á hậu 1 Miss World: Sắc vóc, gia thế ấn tượng |
| 7 | Ông Đoàn Minh Xương: 'Thất bại là bài học quý giá cho U20 Vi | Khác / chưa phân loại | — | Ông Đoàn Minh Xương: 'Thất bại là bài học quý giá cho U20 Việt Nam' |
| 8 | Xác định nguyên nhân vụ 254 người ngộ độc sau ăn bánh mì ở G | Sức khoẻ · dịch bệnh · y tế | — | Xác định nguyên nhân vụ 254 người ngộ độc sau ăn bánh mì ở Gia Lai |
| 9 | Cầu đường bộ đầu tiên bắc qua biên giới Nga - Triều Tiên khá | Khác / chưa phân loại | — | Cầu đường bộ đầu tiên bắc qua biên giới Nga - Triều Tiên khánh thành |
| 10 | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong  | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong vụ cháy khách sạn ở TPHCM |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | sạt lở đất | Thiên tai · thời tiết · tai nạn diện rộng | 200+ bucket | Lào Cai rà soát điểm nguy cơ, không để sạt lở chia cắt đường độc đạo |
| 2 | getafe đấu với celta | Thể thao | 200+ bucket | Nhận định bóng đá Getafe vs Celta Vigo, 00h00 ngày 8/9: Giằng co ở Coliseum |
| 3 | my bias my boss | Khác / chưa phân loại | 500+ bucket | My Bias, My Boss sparks love triangle as Kang Ha‑gi vies with E‑Chan in Korea - CHOSUNBIZ |
| 4 | cagliari đấu với lecce | Thể thao | 500+ bucket | Nhận định bóng đá Cagliari vs Lecce, 23h30 ngày 7/9: Cagliari phải thắng |
| 5 | al khaleej đấu với al-riyadh | Khác / chưa phân loại | 500+ bucket | Nhận định Al Khaleej vs Al Riyadh: Chủ nhà khó tìm chiến thắng, 22h30 ngày 7/9/2026 |
| 6 | mùa hè năm ấy tập 13 | Khác / chưa phân loại | 500+ bucket | Mùa hè năm ấy |
| 7 | mỡ lợn | Khác / chưa phân loại | 2000+ bucket | Ăn mỡ lợn mỗi ngày, người đàn ông 75 tuổi &apos;chết lặng&apos; khi nhận kết quả |
| 8 | lũ quét | Thiên tai · thời tiết · tai nạn diện rộng | 2000+ bucket | Cửa khẩu Trung Quốc thành &apos;vùng đất chết&apos; sau lũ quét |
| 9 | chết | Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1000+ bucket | Gần 10 tấn cá lồng chết sau sự cố ở nhà máy thủy điện |
| 10 | ai | Công nghệ · AI · sản phẩm số | 5000+ bucket | AI Is Already Changing What It Means to Be Human |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Chi phí giáo dục, y tế được giảm trừ thuế thu nhập cá nhân t | Kinh tế · tài chính · giá cả · việc làm | — | Chi phí giáo dục, y tế được giảm trừ thuế thu nhập cá nhân thế nào? · Người nộp thuế được  |
| 2 | Lật tẩy thủ đoạn khiến bệnh nhân đau đớn rồi ép trả thêm tiề | Tội phạm · pháp lý · điều tra | — | Lật tẩy thủ đoạn khiến bệnh nhân đau đớn rồi ép trả thêm tiền ở phòng khám Phượng Đỏ, Hải  |
| 3 | Gan nhiễm mỡ có thể dẫn đến ung thư gan không? | Sức khoẻ · dịch bệnh · y tế | — | Gan nhiễm mỡ có thể dẫn đến ung thư gan không? · Phần lớn người bị gan nhiễm mỡ không tiến |
| 4 | Miền Bắc đón mưa dông khi không khí lạnh áp sát | Khác / chưa phân loại | — | Miền Bắc đón mưa dông khi không khí lạnh áp sát · (Dân trí) - Dự báo ngày 8/9, miền Bắc du |
| 5 | Khởi tố 19 đối tượng tại phòng khám Phượng Đỏ ở Hải Phòng | Tội phạm · pháp lý · điều tra | — | Khởi tố 19 đối tượng tại phòng khám Phượng Đỏ ở Hải Phòng · Liên quan những sai phạm tại p |
| 6 | Những hiểu lầm về ung thư dễ bỏ qua dấu hiệu cảnh báo | Sức khoẻ · dịch bệnh · y tế | — | Những hiểu lầm về ung thư dễ bỏ qua dấu hiệu cảnh báo · Quan niệm ung thư luôn có triệu ch |
| 7 | Thu hồi toàn quốc loạt dung dịch vệ sinh phụ nữ, sữa tắm, dầ | Khác / chưa phân loại | — | Thu hồi toàn quốc loạt dung dịch vệ sinh phụ nữ, sữa tắm, dầu gội vi phạm · Cục Quản lý dư |
| 8 | Khi U.23 Việt Nam vắng bóng thầy Kim | Thể thao | — | Khi U.23 Việt Nam vắng bóng thầy Kim · Không có ông Kim Sang-sik trên băng ghế chỉ đạo, qu |
| 9 | Iran cảnh báo tung đòn giáng mạnh, tấn công loạt cơ sở dầu k | Khác / chưa phân loại | — | Iran cảnh báo tung đòn giáng mạnh, tấn công loạt cơ sở dầu khí Mỹ · (Dân trí) - Iran tuyên |
| 10 | &amp;apos;Cò&amp;apos; làm sổ đỏ nhanh hơn người dân, Bộ NN& | Chính trị · chính quyền · bầu cử | — | &amp;apos;Cò&amp;apos; làm sổ đỏ nhanh hơn người dân, Bộ NN&amp;amp;MT yêu cầu không tạo đ |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | tiktokshop99 | Khác / chưa phân loại | 1600861966 views | 1284657 bài đăng; industry IDs: 22000000000 |
| 2 | lovestory | Khác / chưa phân loại | 1535906196 views | 875561 bài đăng; industry IDs: 23000000000 |
| 3 | thienduongvoinguoithuong | Khác / chưa phân loại | 484365475 views | 43746 bài đăng |
| 4 | TikTok video 7664439688869973268 | Khác / chưa phân loại | 154621110 views | TikTok Vietnam · @tiktokvn · Technology & Finance |
| 5 | TikTok video 7664439901353528596 | Khác / chưa phân loại | 143545092 views | TikTok Vietnam · @tiktokvn · Technology & Finance |
| 6 | 🍜 KOKOMI 90 – ĐƯỢC NHIỀU HƠN, GIÁ VẪN VẬY! 30 gói Kokomi 90  | Khác / chưa phân loại | 121098545 views | KOKOMI Vietnam · @kokomi.vietnam · Food & Beverage |
| 7 | WAKE-UP 247 - ĐẬP TAN LỜ ĐỜ UỂ OẢI BUỔI SÁNG, DŨNG MÃNH VƯỢT | Khác / chưa phân loại | 109931560 views | Wake-up 247 · @wakeup247_vn |
| 8 | âm thanh gốc - TikTok Vietnam - TikTok Vietnam | Khác / chưa phân loại | — | video hạng 1 của @tiktokvn, video hạng 2 của @tiktokvn |
| 9 | @tiktokvn | Khác / chưa phân loại | — | TikTok Vietnam · #lovestory, video hạng 1, video hạng 2 |
| 10 | âm thanh gốc - KOKOMI Vietnam - KOKOMI Vietnam | Khác / chưa phân loại | — | video hạng 3 của @kokomi.vietnam |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | tuấn | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 18 hours_on_board |  |
| 2 | #LingxDirovoAppreciationEvent | Khác / chưa phân loại | 18 hours_on_board |  |
| 3 | Thứ 2 | Khác / chưa phân loại | 18 hours_on_board |  |
| 4 | LINGORM ILF FINAL EP | Khác / chưa phân loại | 18 hours_on_board |  |
| 5 | Thứ Hai | Khác / chưa phân loại | 18 hours_on_board |  |
| 6 | THE CROWD CALLS FOR JJU | Khác / chưa phân loại | 18 hours_on_board |  |
| 7 | JJJ KPCZ SO HOT IN TAIPEI | Khác / chưa phân loại | 18 hours_on_board |  |
| 8 | ITSSKIN POPUP WITH DUNK | Khác / chưa phân loại | 18 hours_on_board |  |
| 9 | Chủ Nhật | Khác / chưa phân loại | 18 hours_on_board |  |
| 10 | 8 YEARS OF LINGLING | Khác / chưa phân loại | 16 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | JACK - J97 / TAM THÁI TỬ / Album TAM THÁI TỬ - Track No.11 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 937575 views | JACK - J97 / TAM THÁI TỬ / Album TAM THÁI TỬ - Track No.11 · J97 · Jack - J97 |
| 2 | JACK - J97 / LƯU NIÊN / Album TAM THÁI TỬ - Track No.4 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 899537 views | JACK - J97 / LƯU NIÊN / Album TAM THÁI TỬ - Track No.4 · J97 · J97 |
| 3 | JACK - J97 / NGƯỜI DƯNG / Album TAM THÁI TỬ - Track No.2 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 768106 views | JACK - J97 / NGƯỜI DƯNG / Album TAM THÁI TỬ - Track No.2 · J97 · Jack - J97 |
| 4 | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFI | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 755171 views | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFICIAL MUSIC VIDEO · Phương Mỹ C |
| 5 | LAVIEM - Quang Hùng MasterD, Pháp Kiều, CoolKid, CAPTAIN BOY | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 626644 views | LAVIEM - Quang Hùng MasterD, Pháp Kiều, CoolKid, CAPTAIN BOY, DANNY CHUNG / TINH HÀ SAY HI |
| 6 | SECRET | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 532690 views | SECRET · Vie Channel - MUSIC · TINH HÀ "SAY HI", Quang Hùng MasterD, CODYNAMVO, CONGB, Wre |
| 7 | xương rồng (intro) | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 521071 views | xương rồng (intro) · Dangrangto · Dangrangto, DONAL |
| 8 | JACK - J97 / HÀO HOA / Official Music Video - Album TAM THÁI | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 518590 views | JACK - J97 / HÀO HOA / Official Music Video - Album TAM THÁI TỬ - Track No.8 · J97 · Jack  |
| 9 | JACK - J97 / HƯỚNG DƯƠNG BẤT TỨC / Album TAM THÁI TỬ - Track | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 507604 views | JACK - J97 / HƯỚNG DƯƠNG BẤT TỨC / Album TAM THÁI TỬ - Track No.10 · J97 · Jack - J97 |
| 10 | JACK - J97 / THÌ RA MÌNH ĐÃ YÊU NHAU XONG RỒI / Album TAM TH | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 487326 views | JACK - J97 / THÌ RA MÌNH ĐÃ YÊU NHAU XONG RỒI / Album TAM THÁI TỬ - Track No.9 · J97 · Jac |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 5 | 49 | google_news (25 dòng), google_trends (1 dòng), news_outlet (13 dòng), x_trends (7 dòng), youtube (3 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 4 | 198 | google_news (18 dòng), news_outlet (7 dòng), x_trends (3 dòng), youtube (170 dòng) |
| Thể thao | 3 | 50 | google_news (25 dòng), google_trends (2 dòng), news_outlet (23 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 41 | google_news (13 dòng), google_trends (2 dòng), news_outlet (26 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 26 | google_news (15 dòng), news_outlet (9 dòng), youtube (2 dòng) |
| Khoa học · môi trường · vũ trụ | 3 | 22 | google_news (12 dòng), news_outlet (8 dòng), youtube (2 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 3 | 13 | google_news (5 dòng), google_trends (1 dòng), news_outlet (7 dòng) |
| Tôn giáo · lễ hội · ngày lễ | 3 | 8 | google_news (3 dòng), news_outlet (3 dòng), x_trends (2 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 71 | google_news (15 dòng), news_outlet (56 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 55 | google_news (16 dòng), news_outlet (39 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 34 | google_news (19 dòng), news_outlet (15 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 27 | google_news (14 dòng), news_outlet (13 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn n | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn nhân lũ quét |
| google_news | Ukraine và Mỹ tìm “con đường mới” nhằm chấm dứt xu | Ukraine và Mỹ tìm “con đường mới” nhằm chấm dứt xung đột Nga-Ukraine |
| google_news | Nga dùng vũ khí ánh sáng thiêu rụi drone Ukraine | Nga dùng vũ khí ánh sáng thiêu rụi drone Ukraine |
| google_news | Bộ trưởng Mỹ: Washington có thể không đạt được thỏ | Bộ trưởng Mỹ: Washington có thể không đạt được thỏa thuận hạt nhân với Iran |
| google_news | Israel hoàn thành phần lớn chiến dịch ở Iran, tiếp | Israel hoàn thành phần lớn chiến dịch ở Iran, tiếp tục không kích Lebanon |
| google_news | Ngoại trưởng Nga tố Đức lại muốn gây chiến tranh | Ngoại trưởng Nga tố Đức lại muốn gây chiến tranh |
| google_news | Tàu sân bay Mỹ rời Thái Lan sau 5 ngày nghỉ xả hơi | Tàu sân bay Mỹ rời Thái Lan sau 5 ngày nghỉ xả hơi |
| google_news | 'Cửa ải' ông Hùng Cao phải vượt qua để làm Bộ trưở | 'Cửa ải' ông Hùng Cao phải vượt qua để làm Bộ trưởng Hải quân Mỹ |
| google_news | Iran cảnh báo Hàn Quốc về việc hiện diện quân sự t | Iran cảnh báo Hàn Quốc về việc hiện diện quân sự tại eo biển Hormuz |
| google_news | 25 năm sau vụ 11/9, lính cứu hộ sống sót chọn nhìn | 25 năm sau vụ 11/9, lính cứu hộ sống sót chọn nhìn về phía trước |
| google_news | Du khách Anh tử vong sau thủ thuật thẩm mỹ tại Thá | Du khách Anh tử vong sau thủ thuật thẩm mỹ tại Thái Lan |
| google_news | Trường đại học dạy tân sinh viên đi xe điện trong  | Trường đại học dạy tân sinh viên đi xe điện trong khóa tập quân sự |
| google_news | Cháy địa điểm tổ chức đám cưới, 22 khách mời tử vo | Cháy địa điểm tổ chức đám cưới, 22 khách mời tử vong, nhiều người bị thương |
| google_news | Cụ bà ăn xin 40 năm qua đời, người thân mở căn phò | Cụ bà ăn xin 40 năm qua đời, người thân mở căn phòng luôn khoá kín: Số lượng bên trong lên tới hơn 3 |
| google_news | Điều gì xảy ra khi tàu sân bay Mỹ 82.000 tấn đâm t | Điều gì xảy ra khi tàu sân bay Mỹ 82.000 tấn đâm tuần dương hạm? |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
