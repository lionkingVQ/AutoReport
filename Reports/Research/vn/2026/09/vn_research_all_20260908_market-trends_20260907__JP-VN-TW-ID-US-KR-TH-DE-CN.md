# Xu hướng thị trường VN — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, google_trends, news_outlet, tiktok, x_trends, youtube  
**Số tín hiệu quan sát được:** 676 (trong đó 1 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 448/675 (66.4%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Tội phạm · pháp lý · điều tra** · **Chính trị · chính quyền · bầu cử** · **Thể thao**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 5 nguồn độc lập, tổng 20 dòng (google_news (7 dòng), google_trends (1 dòng), news_outlet (7 dòng), x_trends (4 dòng), youtube (1 dòng))
- ⚠ **27 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **448/675 tín hiệu (66%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | google_trends | news_outlet | tiktok | x_trends | youtube |
|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 108/160 (67.5%) | 4/10 | 146/303 (48.2%) | 21/21 | 145/151 (96.0%) | 24/30 (80.0%) |
| Tội phạm · pháp lý · điều tra | 4/160 (2.5%) | 0/10 | 39/303 (12.9%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Chính trị · chính quyền · bầu cử | 6/160 (3.8%) | 0/10 | 25/303 (8.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Thể thao | 8/160 (5.0%) | 2/10 | 18/303 (5.9%) | 0/21 | 1/151 (0.7%) | 0/30 (0.0%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 5/160 (3.1%) | 1/10 | 19/303 (6.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Công nghệ · AI · sản phẩm số | 7/160 (4.4%) | 1/10 | 7/303 (2.3%) | 0/21 | 4/151 (2.6%) | 1/30 (3.3%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 6/160 (3.8%) | 0/10 | 8/303 (2.6%) | 0/21 | 1/151 (0.7%) | 5/30 (16.7%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1/160 (0.6%) | 0/10 | 11/303 (3.6%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 4/160 (2.5%) | 0/10 | 7/303 (2.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Giáo dục · thi cử · tuyển sinh | 2/160 (1.2%) | 0/10 | 6/303 (2.0%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 1/160 (0.6%) | 2/10 | 4/303 (1.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1/160 (0.6%) | 0/10 | 5/303 (1.7%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 2/160 (1.2%) | 0/10 | 3/303 (1.0%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Kinh tế · tài chính · giá cả · việc làm | 3/160 (1.9%) | 0/10 | 1/303 (0.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 2/160 (1.2%) | 0/10 | 1/303 (0.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/160 (0.0%) | 0/10 | 2/303 (0.7%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 0/160 (0.0%) | 0/10 | 1/303 (0.3%) | 0/21 | 0/151 (0.0%) | 0/30 (0.0%) |
| **Tổng mục quan sát** | 160 | 10 | 303 | 21 | 151 | 30 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Israel lại tấn công dữ dội vào Lebanon | Khác / chưa phân loại | — | Israel lại tấn công dữ dội vào Lebanon |
| 2 | Nga diễu binh đón Tổng Bí thư, Chủ tịch nước Tô Lâm tại sân  | Chính trị · chính quyền · bầu cử | — | Nga diễu binh đón Tổng Bí thư, Chủ tịch nước Tô Lâm tại sân bay |
| 3 | Tổng Bí thư, Chủ tịch nước và Phu nhân bắt đầu thăm cấp Nhà  | Chính trị · chính quyền · bầu cử | — | Tổng Bí thư, Chủ tịch nước và Phu nhân bắt đầu thăm cấp Nhà nước Liên bang Nga |
| 4 | Iran bắn hạ hàng loạt UAV Reaper, Mỹ ra quyết định đáng chú  | Khác / chưa phân loại | — | Iran bắn hạ hàng loạt UAV Reaper, Mỹ ra quyết định đáng chú ý |
| 5 | Xác định nguyên nhân vụ 254 người ngộ độc sau ăn bánh mì ở G | Sức khoẻ · dịch bệnh · y tế | — | Xác định nguyên nhân vụ 254 người ngộ độc sau ăn bánh mì ở Gia Lai |
| 6 | Cầu đường bộ đầu tiên bắc qua biên giới Nga - Triều Tiên khá | Khác / chưa phân loại | — | Cầu đường bộ đầu tiên bắc qua biên giới Nga - Triều Tiên khánh thành |
| 7 | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong  | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong vụ cháy khách sạn ở TPHCM |
| 8 | Phó thủ tướng: Trung tâm tài chính quốc tế phải có thương vụ | Chính trị · chính quyền · bầu cử | — | Phó thủ tướng: Trung tâm tài chính quốc tế phải có thương vụ cụ thể từ tháng 11 |
| 9 | Hoàng Dũng thăng hoa ở concert lớn nhất sự nghiệp | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Hoàng Dũng thăng hoa ở concert lớn nhất sự nghiệp |
| 10 | Trợ lý cũ của HLV Park Hang-seo hé lộ sự thật về Trọng Đại - | Khác / chưa phân loại | — | Trợ lý cũ của HLV Park Hang-seo hé lộ sự thật về Trọng Đại - lứa U23 Thường Châu |
| 11 | Chuyến bay đầu tiên chưa kịp cất cánh, đường bay mới Trung Q | Khác / chưa phân loại | — | Chuyến bay đầu tiên chưa kịp cất cánh, đường bay mới Trung Quốc - Thái Lan đã bị tạm dừng: |
| 12 | Mang 1,2 tỉ đồng đi 'chạy' nhằm lấy lại hơn 1 tấn ma túy | Khác / chưa phân loại | — | Mang 1,2 tỉ đồng đi 'chạy' nhằm lấy lại hơn 1 tấn ma túy |
| 13 | Loạt cổ phiếu lớn lao dốc, VN-Index giảm mạnh nhất 13 phiên | Khác / chưa phân loại | — | Loạt cổ phiếu lớn lao dốc, VN-Index giảm mạnh nhất 13 phiên |
| 14 | Xuất hiện mỹ nhân chia rẽ cặp đôi Đầu Xuân Tươi Sáng: Đẹp kị | Khác / chưa phân loại | — | Xuất hiện mỹ nhân chia rẽ cặp đôi Đầu Xuân Tươi Sáng: Đẹp kịch trần sang tới nóc, cành vàn |
| 15 | Lịch thi đấu U.23 Việt Nam mới nhất ở ASIAD 20: Có trận giờ  | Thể thao | — | Lịch thi đấu U.23 Việt Nam mới nhất ở ASIAD 20: Có trận giờ cực đẹp, trận khác đúng giữa t |
| 16 | "Huyết mạch dầu mỏ" bị tập kích 550 lần, Iran quyết không lu | Khác / chưa phân loại | — | "Huyết mạch dầu mỏ" bị tập kích 550 lần, Iran quyết không lung lay |
| 17 | TP.HCM nghiên cứu bảo tồn hố chôn tập thể liệt sĩ tại công v | Khác / chưa phân loại | — | TP.HCM nghiên cứu bảo tồn hố chôn tập thể liệt sĩ tại công viên Lê Thị Riêng như một di tí |
| 18 | ‘Giang hồ mạng’ Cao Ngọc Sáng bị bắt trong chuyên án ma túy  | Khác / chưa phân loại | — | ‘Giang hồ mạng’ Cao Ngọc Sáng bị bắt trong chuyên án ma túy 740 đối tượng |
| 19 | AI mạnh nhất của OpenAI gây phản ứng trái chiều | Công nghệ · AI · sản phẩm số | — | AI mạnh nhất của OpenAI gây phản ứng trái chiều |
| 20 | Diễn viên Minh Tiệp nhập viện | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Diễn viên Minh Tiệp nhập viện |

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
| 9 | chết | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 1000+ bucket | Gần 10 tấn cá lồng chết sau sự cố ở nhà máy thủy điện |
| 10 | ai | Công nghệ · AI · sản phẩm số | 5000+ bucket | AI Is Already Changing What It Means to Be Human |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Chi phí giáo dục, y tế được giảm trừ thuế thu nhập cá nhân t | Khác / chưa phân loại | — | Chi phí giáo dục, y tế được giảm trừ thuế thu nhập cá nhân thế nào? · Người nộp thuế được  |
| 2 | Lật tẩy thủ đoạn khiến bệnh nhân đau đớn rồi ép trả thêm tiề | Khác / chưa phân loại | — | Lật tẩy thủ đoạn khiến bệnh nhân đau đớn rồi ép trả thêm tiền ở phòng khám Phượng Đỏ, Hải  |
| 3 | Gan nhiễm mỡ có thể dẫn đến ung thư gan không? | Khác / chưa phân loại | — | Gan nhiễm mỡ có thể dẫn đến ung thư gan không? · Phần lớn người bị gan nhiễm mỡ không tiến |
| 4 | Miền Bắc đón mưa dông khi không khí lạnh áp sát | Khác / chưa phân loại | — | Miền Bắc đón mưa dông khi không khí lạnh áp sát · (Dân trí) - Dự báo ngày 8/9, miền Bắc du |
| 5 | Khởi tố 19 đối tượng tại phòng khám Phượng Đỏ ở Hải Phòng | Tội phạm · pháp lý · điều tra | — | Khởi tố 19 đối tượng tại phòng khám Phượng Đỏ ở Hải Phòng · Liên quan những sai phạm tại p |
| 6 | Những hiểu lầm về ung thư dễ bỏ qua dấu hiệu cảnh báo | Khác / chưa phân loại | — | Những hiểu lầm về ung thư dễ bỏ qua dấu hiệu cảnh báo · Quan niệm ung thư luôn có triệu ch |
| 7 | Thu hồi toàn quốc loạt dung dịch vệ sinh phụ nữ, sữa tắm, dầ | Khác / chưa phân loại | — | Thu hồi toàn quốc loạt dung dịch vệ sinh phụ nữ, sữa tắm, dầu gội vi phạm · Cục Quản lý dư |
| 8 | Khi U.23 Việt Nam vắng bóng thầy Kim | Thể thao | — | Khi U.23 Việt Nam vắng bóng thầy Kim · Không có ông Kim Sang-sik trên băng ghế chỉ đạo, qu |
| 9 | Iran cảnh báo tung đòn giáng mạnh, tấn công loạt cơ sở dầu k | Khác / chưa phân loại | — | Iran cảnh báo tung đòn giáng mạnh, tấn công loạt cơ sở dầu khí Mỹ · (Dân trí) - Iran tuyên |
| 10 | &amp;apos;Cò&amp;apos; làm sổ đỏ nhanh hơn người dân, Bộ NN& | Nhà đất · giá nhà · thuê nhà · dự án bất động sản | — | &amp;apos;Cò&amp;apos; làm sổ đỏ nhanh hơn người dân, Bộ NN&amp;amp;MT yêu cầu không tạo đ |
| 11 | Ba con giáp tài lộc khởi sắc trong 3 ngày tới | Khác / chưa phân loại | — | Ba con giáp tài lộc khởi sắc trong 3 ngày tới · 3 ngày tới, 3 con giáp này được dự báo đón |
| 12 | Cầu đường bộ đầu tiên kết nối trực tiếp Nga - Triều Tiên đi  | Khác / chưa phân loại | — | Cầu đường bộ đầu tiên kết nối trực tiếp Nga - Triều Tiên đi vào hoạt động · Ngày 7-9, Nga  |
| 13 | Xác định kênh phát trực tiếp đội tuyển nữ Việt Nam tại ASIAD | Thể thao | — | Xác định kênh phát trực tiếp đội tuyển nữ Việt Nam tại ASIAD 20, lịch thi đấu cực mới · Độ |
| 14 | Vĩnh Long đẩy nhanh lấy mẫu ADN để tìm danh tính các liệt sĩ | Khác / chưa phân loại | — | Vĩnh Long đẩy nhanh lấy mẫu ADN để tìm danh tính các liệt sĩ · (Dân trí) - Vĩnh Long đã qu |
| 15 | Va chạm với ô tô, xe máy bốc cháy, người đàn ông tử vong | Ô tô · xe máy · xe điện · giao thông cá nhân | — | Va chạm với ô tô, xe máy bốc cháy, người đàn ông tử vong · Sau va chạm với ô tô trên đường |
| 16 | Căn hộ 60 m2 có nên làm bàn đảo bếp? | Nhà đất · giá nhà · thuê nhà · dự án bất động sản | — | Căn hộ 60 m2 có nên làm bàn đảo bếp? · Cặp vợ chồng muốn làm bàn đảo để tăng diện tích sơ  |
| 17 | Đâm chết nữ chủ quán lẩu dê, rồi uống thuốc trừ sâu tự tử | Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | — | Đâm chết nữ chủ quán lẩu dê, rồi uống thuốc trừ sâu tự tử · Nghi phạm đâm chết nữ chủ quán |
| 18 | Nhận định, dự đoán tỷ số CLB Thể Công Viettel - CLB CAHN: ‘H | Tội phạm · pháp lý · điều tra | — | Nhận định, dự đoán tỷ số CLB Thể Công Viettel - CLB CAHN: ‘Hùm xám’ Polking đấu trí ‘Sói t |
| 19 | Bé trai được ghép gan của mẹ đã xuất viện, gia đình xin ngừn | Khác / chưa phân loại | — | Bé trai được ghép gan của mẹ đã xuất viện, gia đình xin ngừng nhận hỗ trợ · (Dân trí) - Sa |
| 20 | Mỗi xã, phường ở TPHCM dự kiến có 3 tài khoản truyền thông d | Khác / chưa phân loại | — | Mỗi xã, phường ở TPHCM dự kiến có 3 tài khoản truyền thông do KOL vận hành · TPHCM dự kiến |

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
| 11 | @tiktokshop_viet | Khác / chưa phân loại | — | tiktokshop_viet · #tiktokshop99 |
| 12 | original sound - Wake-up 247 - Wake-up 247 | Khác / chưa phân loại | — | video hạng 4 của @wakeup247_vn |
| 13 | @ngoctrinh89 | Khác / chưa phân loại | — | Ngoc Trinh · #tiktokshop99 |
| 14 | @aiimyy_0707 | Khác / chưa phân loại | — | Tô Ái My · #tiktokshop99 |
| 15 | @iloveyou80609 | Khác / chưa phân loại | — | H&D · #lovestory |
| 16 | @ho.sin6789 | Khác / chưa phân loại | — | Tâm Nguyễn6789 · #lovestory |
| 17 | @kokomi.vietnam | Khác / chưa phân loại | — | KOKOMI Vietnam · video hạng 3 |
| 18 | @phuongmychiofficial | Khác / chưa phân loại | — | Phương Mỹ Chi · #thienduongvoinguoithuong |
| 19 | @bez.hank | Khác / chưa phân loại | — | ⋆𝐁𝐄𝐙𝐀𝐑𝐃 · #thienduongvoinguoithuong |
| 20 | @maivuluanofficial | Khác / chưa phân loại | — | Mai Vũ Luân · #thienduongvoinguoithuong |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | tuấn | Khác / chưa phân loại | 18 hours_on_board |  |
| 2 | #LingxDirovoAppreciationEvent | Khác / chưa phân loại | 18 hours_on_board |  |
| 3 | Thứ 2 | Khác / chưa phân loại | 18 hours_on_board |  |
| 4 | LINGORM ILF FINAL EP | Khác / chưa phân loại | 18 hours_on_board |  |
| 5 | Thứ Hai | Khác / chưa phân loại | 18 hours_on_board |  |
| 6 | THE CROWD CALLS FOR JJU | Khác / chưa phân loại | 18 hours_on_board |  |
| 7 | JJJ KPCZ SO HOT IN TAIPEI | Khác / chưa phân loại | 18 hours_on_board |  |
| 8 | ITSSKIN POPUP WITH DUNK | Khác / chưa phân loại | 18 hours_on_board |  |
| 9 | Chủ Nhật | Khác / chưa phân loại | 18 hours_on_board |  |
| 10 | 8 YEARS OF LINGLING | Khác / chưa phân loại | 16 hours_on_board |  |
| 11 | JAMES SOARS HIGH IN GLORY | Khác / chưa phân loại | 16 hours_on_board |  |
| 12 | MR FANBOY CHAPTER 2 | Khác / chưa phân loại | 16 hours_on_board |  |
| 13 | IKEONIC | Khác / chưa phân loại | 16 hours_on_board |  |
| 14 | HOGAN EFFECT | Khác / chưa phân loại | 16 hours_on_board |  |
| 15 | SNARKs | Khác / chưa phân loại | 15 hours_on_board |  |
| 16 | KEONHO MARKS A NEW BEGINNING | Khác / chưa phân loại | 15 hours_on_board |  |
| 17 | Liquid Network | Khác / chưa phân loại | 15 hours_on_board |  |
| 18 | KNP IN CAT CM | Khác / chưa phân loại | 15 hours_on_board |  |
| 19 | Maknae | Khác / chưa phân loại | 15 hours_on_board |  |
| 20 | LENAMIU PLS LOVE OST | Khác / chưa phân loại | 14 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | JACK - J97 / LƯU NIÊN / Album TAM THÁI TỬ - Track No.4 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | JACK - J97 / LƯU NIÊN / Album TAM THÁI TỬ - Track No.4 · J97 · J97 |
| 2 | JACK - J97 / NGƯỜI DƯNG / Album TAM THÁI TỬ - Track No.2 | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | JACK - J97 / NGƯỜI DƯNG / Album TAM THÁI TỬ - Track No.2 · J97 · Jack - J97 |
| 3 | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFI | Khác / chưa phân loại | — | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFICIAL MUSIC VIDEO · Phương Mỹ C |
| 4 | JACK - J97 / ANH YÊU EM (我爱你) / Album TAM THÁI TỬ - Track N | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | JACK - J97 / ANH YÊU EM (我爱你) / Album TAM THÁI TỬ - Track No.3 · J97 · Jack - J97 |
| 5 | JACK - J97 / MỖI LẦN NHỚ EM LÀ MỘT NGÀY MƯA / Album TAM THÁI | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | JACK - J97 / MỖI LẦN NHỚ EM LÀ MỘT NGÀY MƯA / Album TAM THÁI TỬ - Track No.6 · J97 · Jack  |
| 6 | SECRET | Khác / chưa phân loại | — | SECRET · Vie Channel - MUSIC · TINH HÀ "SAY HI", Quang Hùng MasterD, CODYNAMVO, CONGB, Wre |
| 7 | Đến Khi Nào | Khác / chưa phân loại | — | Đến Khi Nào · Yanbi · Yanbi |
| 8 | SaWaDiKa (Official Music Video) | Khác / chưa phân loại | — | SaWaDiKa (Official Music Video) · LISAOfficialVEVO · LISA |
| 9 | GIẬN HỜN ĐỂ ĐƯỢC YÊU - ANH BA TRỨNG - BOLERO - SÁNG TÁC MỚI  | Khác / chưa phân loại | — | GIẬN HỜN ĐỂ ĐƯỢC YÊU - ANH BA TRỨNG - BOLERO - SÁNG TÁC MỚI NGHE CỰC ÊM TAI · ANH BA TRỨNG |
| 10 | MRT | Khác / chưa phân loại | — | MRT · Vie Channel - MUSIC · TINH HÀ "SAY HI", XUÂN ĐỊNH KY, buitruonglinh, CAPTAIN BOY, HY |
| 11 | KHẮP CHỐN THIÊN HÀ - ĐẠI NGHĨA, THUẬN NGUYỄN, ĐÔNG HÙNG, OSA | Khác / chưa phân loại | — | KHẮP CHỐN THIÊN HÀ - ĐẠI NGHĨA, THUẬN NGUYỄN, ĐÔNG HÙNG, OSAD, HÀ AN HUY / ATVNCG 2026 · Y |
| 12 | HÀNH TRANG GIÃ TỪ - CÔNG TUẤN Giọng Ca Độc Lạ NGHE LÀ NGHIỆN | Khác / chưa phân loại | — | HÀNH TRANG GIÃ TỪ - CÔNG TUẤN Giọng Ca Độc Lạ NGHE LÀ NGHIỆN · NHẠC VÀNG HẢI NGOẠI · Công  |
| 13 | BUỒN THÌ CỨ KHÓC ĐI - WILL, IT'S CHARLES., K.O / Anh Trai Vư | Khác / chưa phân loại | — | BUỒN THÌ CỨ KHÓC ĐI - WILL, IT'S CHARLES., K.O / Anh Trai Vượt Ngàn Chông Gai 2026 · YEAH1 |
| 14 | CLICK | Khác / chưa phân loại | — | CLICK · JISOO · JISOO |
| 15 | Ác Mộng Đẹp - Đạt G / Chapter 3: Đẹp / Album "Ác Mộng Đẹp" | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | — | Ác Mộng Đẹp - Đạt G / Chapter 3: Đẹp / Album "Ác Mộng Đẹp" · DatG Music · Dat G |
| 16 | XUÂN THÌ - TÙNG MINT, HOÀNG TÔN, ĐÔNG HÙNG / Anh Trai Vượt N | Khác / chưa phân loại | — | XUÂN THÌ - TÙNG MINT, HOÀNG TÔN, ĐÔNG HÙNG / Anh Trai Vượt Ngàn Chông Gai 2026 · YEAH1 MUS |
| 17 | PHƯƠNG MỸ CHI x DTAP / THỬ LÒNG QUÂN TỬ (ft. RHYDER) / OFFIC | Khác / chưa phân loại | — | PHƯƠNG MỸ CHI x DTAP / THỬ LÒNG QUÂN TỬ (ft. RHYDER) / OFFICIAL VISUALIZER · Phương Mỹ Chi |
| 18 | NHỎ XÍU NHỎ XIU - THƠM (Da LAB), JUN PHẠM, HUỲNH LẬP, IT'S C | Khác / chưa phân loại | — | NHỎ XÍU NHỎ XIU - THƠM (Da LAB), JUN PHẠM, HUỲNH LẬP, IT'S CHARLES., HỒ ĐÔNG QUAN / ATVNCG |
| 19 | PHƯƠNG MỸ CHI x DTAP / CHỌN MẶT GỬI VÀNG (ft. DOUBLE2T) / OF | Khác / chưa phân loại | — | PHƯƠNG MỸ CHI x DTAP / CHỌN MẶT GỬI VÀNG (ft. DOUBLE2T) / OFFICIAL VISUALIZER · Phương Mỹ  |
| 20 | ĐẾN KHI NÀO (Chill Out Version) - YANBI COVER x KHẮC VIỆT /  | Khác / chưa phân loại | — | ĐẾN KHI NÀO (Chill Out Version) - YANBI COVER x KHẮC VIỆT / Đến Khi Nào Mặt Trời Ngừng Chi |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 5 | 20 | google_news (7 dòng), google_trends (1 dòng), news_outlet (7 dòng), x_trends (4 dòng), youtube (1 dòng) |
| Thể thao | 3 | 28 | google_news (8 dòng), google_trends (2 dòng), news_outlet (18 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 3 | 19 | google_news (6 dòng), news_outlet (8 dòng), youtube (5 dòng) |
| Tội phạm · pháp lý · điều tra | 2 | 43 | google_news (4 dòng), news_outlet (39 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 31 | google_news (6 dòng), news_outlet (25 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 24 | google_news (5 dòng), news_outlet (19 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 11 | google_news (4 dòng), news_outlet (7 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 8 | google_news (2 dòng), news_outlet (6 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 2 | 6 | google_trends (2 dòng), news_outlet (4 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 2 | 5 | google_news (2 dòng), news_outlet (3 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 1 | 11 | news_outlet (11 dòng) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 1 | 5 | news_outlet (5 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn n | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn nhân lũ quét |
| google_news | Iran cảnh báo Hàn Quốc về việc hiện diện quân sự t | Iran cảnh báo Hàn Quốc về việc hiện diện quân sự tại eo biển Hormuz |
| google_news | Trường đại học dạy tân sinh viên đi xe điện trong  | Trường đại học dạy tân sinh viên đi xe điện trong khóa tập quân sự |
| google_news | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng  | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong vụ cháy khách sạn ở TPHCM |
| google_news | Đồng nghiệp thương tiếc MC Ngọc Tuấn qua đời ở tuổ | Đồng nghiệp thương tiếc MC Ngọc Tuấn qua đời ở tuổi 34 |
| news_outlet | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn n | Nepal tổ chức quốc tang tưởng niệm hơn 1.300 nạn nhân lũ quét · Nepal tổ chức quốc tang cho nạn nhân |
| news_outlet | Nghiên cứu bảo tồn hố chôn gần 600 liệt sĩ ở công  | Nghiên cứu bảo tồn hố chôn gần 600 liệt sĩ ở công viên Lê Thị Riêng · Nơi phát hiện gần 600 hài cốt  |
| news_outlet | Giây phút sinh tử của nạn nhân kẹt trong khách sạn | Giây phút sinh tử của nạn nhân kẹt trong khách sạn cháy · Đang ngủ bà Thanh ngạt thở vì khói đen ùa  |
| news_outlet | Trường đại học dạy tân sinh viên đi xe điện trong  | Trường đại học dạy tân sinh viên đi xe điện trong khóa tập quân sự · Đại học Nông nghiệp Hoa Nam gây |
| news_outlet | Quảng Trị tìm thấy mộ liệt sĩ tập thể khi thi công | Quảng Trị tìm thấy mộ liệt sĩ tập thể khi thi công ngân hàng · Bộ Chỉ huy quân sự tỉnh Quảng Trị đã  |
| news_outlet | Biển Đông khả năng có bão hoặc áp thấp, miền Trung | Biển Đông khả năng có bão hoặc áp thấp, miền Trung mưa lớn diện rộng một tuần · Dự báo áp thấp nhiệt |
| news_outlet | Lao vào đám cháy cứu mẹ, thiếu nữ ở TPHCM bị bỏng  | Lao vào đám cháy cứu mẹ, thiếu nữ ở TPHCM bị bỏng nặng phải ghép da · (Dân trí) - Lao vào đám cháy c |
| news_outlet | Sức khỏe 3 nạn nhân vụ ô tô chở máy múc lật ở Nghệ | Sức khỏe 3 nạn nhân vụ ô tô chở máy múc lật ở Nghệ An · (Dân trí) - Sau vụ ô tô chở máy múc lật khiế |
| news_outlet | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng  | Cảnh sát kể phút cõng nạn nhân, nhường bình dưỡng khí trong vụ cháy khách sạn ở TPHCM · (Dân trí) -  |
| news_outlet | Lãnh đạo địa phương thăm hỏi, hỗ trợ nạn nhân vụ c | Lãnh đạo địa phương thăm hỏi, hỗ trợ nạn nhân vụ cháy khách sạn ở TPHCM · (Dân trí) - Sau vụ cháy kh |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
