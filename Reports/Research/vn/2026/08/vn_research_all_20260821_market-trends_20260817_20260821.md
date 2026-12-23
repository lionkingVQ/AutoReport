# Xu hướng thị trường VN — 2026-08-17 → 2026-08-21

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-08-21  
**Kỳ dữ liệu:** 2026-08-17 → 2026-08-21  
**Nguồn:** gdelt, google_news, google_trends, news_outlet, reddit, tiktok, wikipedia, x_trends, youtube  
**Số tín hiệu quan sát được:** 1379 (trong đó 11 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 836/1368 (61.1%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u5  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Đã loại 895 dòng truy vấn từ khoá** khỏi mọi bảng (mẫu do người chạy tự gõ, không phải bảng do thị trường tạo ra); muốn xem thì chạy lại với --include-probe  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Thể thao** · **Tội phạm · pháp lý · điều tra** · **Giải trí · người nổi tiếng · phim · nhạc · truyền hình**
- Hội tụ đa nguồn cao nhất: **Tội phạm · pháp lý · điều tra** — 6 nguồn độc lập, tổng 77 dòng (gdelt (5 dòng), google_news (13 dòng), google_trends (3 dòng), news_outlet (48 dòng), reddit (4 dòng), wikipedia (4 dòng))
- ⚠ **55 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **836/1368 tín hiệu (61%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | gdelt | google_news | google_trends | news_outlet | reddit | tiktok | wikipedia | x_trends | youtube |
|---|---|---|---|---|---|---|---|---|---|
| Khác / chưa phân loại | 0/68 (0.0%) | 147/259 (56.8%) | 4/10 | 183/369 (49.6%) | 22/49 (44.9%) | 19/19 | 112/222 (50.5%) | 171/182 (94.0%) | 178/190 (93.7%) |
| Thể thao | 5/68 (7.4%) | 28/259 (10.8%) | 0/10 | 28/369 (7.6%) | 0/49 (0.0%) | 0/19 | 60/222 (27.0%) | 1/182 (0.5%) | 0/190 (0.0%) |
| Tội phạm · pháp lý · điều tra | 5/68 (7.4%) | 13/259 (5.0%) | 3/10 | 48/369 (13.0%) | 4/49 (8.2%) | 0/19 | 7/222 (3.2%) | 2/182 (1.1%) | 1/190 (0.5%) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 5/68 (7.4%) | 2/259 (0.8%) | 0/10 | 7/369 (1.9%) | 3/49 (6.1%) | 0/19 | 22/222 (9.9%) | 5/182 (2.7%) | 5/190 (2.6%) |
| Chính trị · chính quyền · bầu cử | 5/68 (7.4%) | 6/259 (2.3%) | 0/10 | 19/369 (5.1%) | 1/49 (2.0%) | 0/19 | 14/222 (6.3%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Công nghệ · AI · sản phẩm số | 0/68 (0.0%) | 20/259 (7.7%) | 1/10 | 6/369 (1.6%) | 1/49 (2.0%) | 0/19 | 2/222 (0.9%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 4/68 (5.9%) | 7/259 (2.7%) | 0/10 | 11/369 (3.0%) | 4/49 (8.2%) | 0/19 | 2/222 (0.9%) | 1/182 (0.5%) | 0/190 (0.0%) |
| Thiên tai · thời tiết · tai nạn diện rộng | 5/68 (7.4%) | 3/259 (1.2%) | 0/10 | 17/369 (4.6%) | 0/49 (0.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 0/68 (0.0%) | 4/259 (1.5%) | 0/10 | 12/369 (3.3%) | 5/49 (10.2%) | 0/19 | 1/222 (0.5%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Kinh tế · tài chính · giá cả · việc làm | 5/68 (7.4%) | 8/259 (3.1%) | 2/10 | 5/369 (1.4%) | 0/49 (0.0%) | 0/19 | 0/222 (0.0%) | 2/182 (1.1%) | 0/190 (0.0%) |
| Chiến tranh · xung đột · an ninh quốc tế | 5/68 (7.4%) | 7/259 (2.7%) | 0/10 | 8/369 (2.2%) | 0/49 (0.0%) | 0/19 | 1/222 (0.5%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 9/68 (13.2%) | 6/259 (2.3%) | 0/10 | 3/369 (0.8%) | 2/49 (4.1%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Sức khoẻ · dịch bệnh · y tế | 5/68 (7.4%) | 0/259 (0.0%) | 0/10 | 6/369 (1.6%) | 1/49 (2.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 5/68 (7.4%) | 2/259 (0.8%) | 0/10 | 4/369 (1.1%) | 0/49 (0.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Giáo dục · thi cử · tuyển sinh | 5/68 (7.4%) | 2/259 (0.8%) | 0/10 | 2/369 (0.5%) | 2/49 (4.1%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Khoa học · môi trường · vũ trụ | 5/68 (7.4%) | 2/259 (0.8%) | 0/10 | 1/369 (0.3%) | 0/49 (0.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 1/190 (0.5%) |
| Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | 0/68 (0.0%) | 1/259 (0.4%) | 0/10 | 6/369 (1.6%) | 1/49 (2.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 0/68 (0.0%) | 0/259 (0.0%) | 0/10 | 1/369 (0.3%) | 3/49 (6.1%) | 0/19 | 1/222 (0.5%) | 0/182 (0.0%) | 0/190 (0.0%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 0/68 (0.0%) | 1/259 (0.4%) | 0/10 | 2/369 (0.5%) | 0/49 (0.0%) | 0/19 | 0/222 (0.0%) | 0/182 (0.0%) | 0/190 (0.0%) |
| **Tổng mục quan sát** | 68 | 259 | 10 | 369 | 49 | 19 | 222 | 182 | 190 |

> ⚠ Nguồn `wikipedia` cắt theo **NGÔN NGỮ, không theo NƯỚC** — số của nó là số của một cộng đồng ngôn ngữ, có thể trải nhiều quốc gia. Đừng đọc như số của thị trường này.

## 2. Mục nổi nhất theo từng nguồn

### gdelt

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | HEALTH | Sức khoẻ · dịch bệnh · y tế | 0.3397 share_pct | (outbreak OR epidemic OR pandemic OR vaccine OR virus OR infection OR hospital OR "health  |
| 2 | POLITICS_GOV | Chính trị · chính quyền · bầu cử | 0.3194 share_pct | (election OR "vote count" OR ballot OR parliament OR congress OR senate OR "prime minister |
| 3 | CRIME_LEGAL | Tội phạm · pháp lý · điều tra | 0.3132 share_pct | (arrest OR indict OR prosecut OR verdict OR sentenced OR lawsuit OR "court rules" OR "poli |
| 4 | POLITICS_GOV | Chính trị · chính quyền · bầu cử | 0.2929 share_pct | (election OR "vote count" OR ballot OR parliament OR congress OR senate OR "prime minister |
| 5 | POLITICS_GOV | Chính trị · chính quyền · bầu cử | 0.2799 share_pct | (election OR "vote count" OR ballot OR parliament OR congress OR senate OR "prime minister |
| 6 | CRIME_LEGAL | Tội phạm · pháp lý · điều tra | 0.2755 share_pct | (arrest OR indict OR prosecut OR verdict OR sentenced OR lawsuit OR "court rules" OR "poli |
| 7 | CRIME_LEGAL | Tội phạm · pháp lý · điều tra | 0.2751 share_pct | (arrest OR indict OR prosecut OR verdict OR sentenced OR lawsuit OR "court rules" OR "poli |
| 8 | HEALTH | Sức khoẻ · dịch bệnh · y tế | 0.2654 share_pct | (outbreak OR epidemic OR pandemic OR vaccine OR virus OR infection OR hospital OR "health  |
| 9 | HEALTH | Sức khoẻ · dịch bệnh · y tế | 0.2653 share_pct | (outbreak OR epidemic OR pandemic OR vaccine OR virus OR infection OR hospital OR "health  |
| 10 | POLITICS_GOV | Chính trị · chính quyền · bầu cử | 0.2651 share_pct | (election OR "vote count" OR ballot OR parliament OR congress OR senate OR "prime minister |

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Hai kịch bản áp thấp nhiệt đới đều gây mưa lớn ở miền Bắc | Thiên tai · thời tiết · tai nạn diện rộng | — | Hai kịch bản áp thấp nhiệt đới đều gây mưa lớn ở miền Bắc |
| 2 | Giá vàng ngày mới 21/8/2026: Giá vàng SJC, nhẫn 9999 và giá  | Khác / chưa phân loại | — | Giá vàng ngày mới 21/8/2026: Giá vàng SJC, nhẫn 9999 và giá vàng thế giới thứ Sáu |
| 3 | Tỷ lệ chiến thắng của đội tuyển Việt Nam và Thái Lan ở chung | Thể thao | — | Tỷ lệ chiến thắng của đội tuyển Việt Nam và Thái Lan ở chung kết ASEAN Cup |
| 4 | 'Cựu vương' điện thoại BlackBerry hồi sinh trong thân phận m | Công nghệ · AI · sản phẩm số | — | 'Cựu vương' điện thoại BlackBerry hồi sinh trong thân phận mới |
| 5 | Áp thấp nhiệt đới vẫn di chuyển rất chậm, điểm tên loạt nơi  | Thiên tai · thời tiết · tai nạn diện rộng | — | Áp thấp nhiệt đới vẫn di chuyển rất chậm, điểm tên loạt nơi mưa lớn ở miền Bắc |
| 6 | Vụ tai nạn giao thông khiến nữ sinh 14 tuổi ở Vĩnh Long tử v | Tội phạm · pháp lý · điều tra | — | Vụ tai nạn giao thông khiến nữ sinh 14 tuổi ở Vĩnh Long tử vong: Đề nghị truy tố 6 bị can  |
| 7 | Cục Đường bộ nói rõ lý do đề nghị VETC, ePass dừng thu phí v | Thanh toán · ví điện tử · tài chính tiêu dùng · ngân hàng số | — | Cục Đường bộ nói rõ lý do đề nghị VETC, ePass dừng thu phí ví điện tử |
| 8 | Dự đoán tỷ số Arsenal – Coventry: Mở màn chiến dịch bảo vệ n | Khác / chưa phân loại | — | Dự đoán tỷ số Arsenal – Coventry: Mở màn chiến dịch bảo vệ ngôi vương (Ngoại hạng Anh) |
| 9 | Robot hình người Unitree ngã 'tóe lửa' khi tập chạy | Công nghệ · AI · sản phẩm số | — | Robot hình người Unitree ngã 'tóe lửa' khi tập chạy |
| 10 | Tổng thống Trump nói không biết ai đang lãnh đạo Iran | Khác / chưa phân loại | — | Tổng thống Trump nói không biết ai đang lãnh đạo Iran |

### google_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | đánh bạc | Tội phạm · pháp lý · điều tra | 100+ bucket | 40 người bị bắt trong đường dây đánh bạc gần 600 tỷ đồng ở TP HCM |
| 2 | hứa gia ấn | Khác / chưa phân loại | 200+ bucket | Nhà sáng lập tập đoàn Evergrande lĩnh án tù chung thân |
| 3 | ngân hàng | Công nghệ · AI · sản phẩm số | 2000+ bucket | LPBank mang giải pháp AI-First đến ngày chuyển đổi số ngành ngân hàng |
| 4 | giá xăng dầu | Kinh tế · tài chính · giá cả · việc làm | 200+ bucket | Giá xăng dầu biến động từ 15h chiều nay 20.8 |
| 5 | uss john f kennedy | Tội phạm · pháp lý · điều tra | 500+ bucket | Sailor Charged with Murder in Death of Carrier John F. Kennedy Boatswain’s Mate |
| 6 | bamboo airways | Khác / chưa phân loại | 100+ bucket | Bamboo Airways bị hủy chuyến: Ủy ban Cạnh tranh Quốc gia khuyến cáo hành khách |
| 7 | hyundai tucson | Khác / chưa phân loại | 100+ bucket | Hyundai Just Revealed the New Tucson with a Radical New Design |
| 8 | thúy diễm | Khác / chưa phân loại | 200+ bucket |  |
| 9 | giá xăng dầu petrolimex hôm nay | Kinh tế · tài chính · giá cả · việc làm | 100+ bucket | Giá xăng dầu bán lẻ hôm nay 20.8 |
| 10 | tài khoản ngân hàng | Tội phạm · pháp lý · điều tra | 2000+ bucket | Công an sẽ điều tra nếu phát hiện tài khoản ngân hàng có giao dịch như sau |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Việt Nam sẽ đầu tư hạ tầng nghiên cứu chung 10.000 tỷ đồng | Khác / chưa phân loại | — | Việt Nam sẽ đầu tư hạ tầng nghiên cứu chung 10.000 tỷ đồng · Việt Nam dự kiến đầu tư khoản |
| 2 | Dự đoán tỉ số Ngoại hạng Anh: Arsenal 'vùi dập' tân binh ngà | Thể thao | — | Dự đoán tỉ số Ngoại hạng Anh: Arsenal 'vùi dập' tân binh ngày mở màn · Đương kim vô địch A |
| 3 | Nước ngập nửa bánh xe, người dân bì bõm trên đường sau mưa l | Khác / chưa phân loại | — | Nước ngập nửa bánh xe, người dân bì bõm trên đường sau mưa lớn · (Dân trí) - Mưa lớn kéo d |
| 4 | Người phụ nữ lừa tiền 50 phụ huynh bằng chiêu &amp;apos;chạy | Tội phạm · pháp lý · điều tra | — | Người phụ nữ lừa tiền 50 phụ huynh bằng chiêu &amp;apos;chạy trường&amp;apos; bị khởi tố · |
| 5 | Tin tức thế giới 21-8: Mỹ muốn các nước cùng gây sức ép lên  | Khác / chưa phân loại | — | Tin tức thế giới 21-8: Mỹ muốn các nước cùng gây sức ép lên Iran, Washington trục xuất 2.0 |
| 6 | Phong trào 'Tôi yêu Tổ quốc tôi': Khơi dậy mạnh mẽ lòng yêu  | Khác / chưa phân loại | — | Phong trào 'Tôi yêu Tổ quốc tôi': Khơi dậy mạnh mẽ lòng yêu nước trong mỗi người trẻ · Khô |
| 7 | Ba việc nên làm buổi sáng để ổn định đường huyết, tăng tập t | Khác / chưa phân loại | — | Ba việc nên làm buổi sáng để ổn định đường huyết, tăng tập trung · Bổ sung đạm chất lượng  |
| 8 | Tuyển Thái Lan bị CĐV 'trừng phạt' trước thềm chung kết với  | Thể thao | — | Tuyển Thái Lan bị CĐV 'trừng phạt' trước thềm chung kết với Việt Nam · Báo Thairath tỏ thá |
| 9 | Đêm trắng vận hành "trái tim" của hệ thống lưới điện truyền  | Khác / chưa phân loại | — | Đêm trắng vận hành "trái tim" của hệ thống lưới điện truyền tải Phú Quốc · (Dân trí) - Khu |
| 10 | Cháy tại một nhà thờ ở Ninh Bình | Khác / chưa phân loại | — | Cháy tại một nhà thờ ở Ninh Bình · Tối 20/8, tại Nhà thờ Giáo xứ Áng Sơn (tỉnh Ninh Bình)  |

### reddit

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | NYT's Report on the Car Accident and the Media Response | Ô tô · xe máy · xe điện · giao thông cá nhân | 308 score | NYT's Report on the Car Accident and the Media Response NYT provides a much fuller context |
| 2 | Vietnam awareness post about the tragedy of do ngoc phuong t | Khác / chưa phân loại | 308 score | Vietnam awareness post about the tragedy of do ngoc phuong thuy i am currently in the us a |
| 3 | Post your questions & inquiries here! - r/Vietnam monthly ra | Khác / chưa phân loại | 5 score | Post your questions & inquiries here! - r/Vietnam monthly random discussion thread - F.A.Q |
| 4 | Vietnamese-coded character in the upcoming Duskbloods video  | Xã hội · dân sinh · hạ tầng · giao thông | — | Vietnamese-coded character in the upcoming Duskbloods video game In the recently posted de |
| 5 | Hướng dẫn sử dụng r/Vietnam - How to r/Vietnam | Khác / chưa phân loại | — | Hướng dẫn sử dụng r/Vietnam - How to r/Vietnam (please find English below) Chào mừng bạn đ |
| 6 | American student says she was raped in Vietnam, pressured to | Khác / chưa phân loại | — | American student says she was raped in Vietnam, pressured to drop case against wealthy sus |
| 7 | Ao dai & non la in Duskbloods game | Khác / chưa phân loại | — | Ao dai & non la in Duskbloods game &#32; submitted by &#32; /u/marknvy [link] &#32; [comme |
| 8 | Vietnam and Philippines | Khác / chưa phân loại | — | Vietnam and Philippines &#32; submitted by &#32; /u/Top-Session2833 [link] &#32; [comments |
| 9 | Is Vietnam trying to speedrun crashing its reputation into t | Tội phạm · pháp lý · điều tra | — | Is Vietnam trying to speedrun crashing its reputation into the ground? Drug raids and targ |
| 10 | As a Filipino, I can say that we freaking envy Vietnam | Khác / chưa phân loại | — | As a Filipino, I can say that we freaking envy Vietnam We are envious of you guys, for wha |

### tiktok

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | phuongmychi | Khác / chưa phân loại | 293798896 views | 32034 bài đăng; industry IDs: 23000000000 |
| 2 | thienduongvoinguoithuong | Khác / chưa phân loại | 211030832 views | 27258 bài đăng |
| 3 | TikTok video 7664439688869973268 | Khác / chưa phân loại | 33643692 views | TikTok Vietnam · @tiktokvn · Technology & Finance |
| 4 | TikTok video 7664439901353528596 | Khác / chưa phân loại | 33472168 views | TikTok Vietnam · @tiktokvn · Technology & Finance |
| 5 | livewithlowfollowers | Khác / chưa phân loại | 32318881 views | 25651 bài đăng; industry IDs: 23000000000 |
| 6 | 🔥 TIKTOK BEAUTYFEST 2026 ĐÃ SẴN SÀNG, MỞ CỬA TỰ DO MỜI BẠN N | Khác / chưa phân loại | 31746008 views | TikTok Vietnam · @tiktokvn · Beauty & Care |
| 7 | Có thưởng thì vui, mà được thưởng TH true YOGURT TOPKID thì  | Khác / chưa phân loại | 24776128 views | Tạ Hà Phương · @itscentfamily |
| 8 | âm thanh gốc - TikTok Vietnam - TikTok Vietnam | Khác / chưa phân loại | — | video hạng 1 của @tiktokvn, video hạng 2 của @tiktokvn |
| 9 | @tiktokvn | Khác / chưa phân loại | — | TikTok Vietnam · video hạng 1, video hạng 2, video hạng 3 |
| 10 | original sound - TikTok Vietnam - TikTok Vietnam | Khác / chưa phân loại | — | video hạng 3 của @tiktokvn |

### wikipedia

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Nguyễn Sỹ Cương | Khác / chưa phân loại | 22491 pageviews | chính khách Việt Nam |
| 2 | Đặc biệt:Tìm kiếm | Khác / chưa phân loại | 10508 pageviews |  |
| 3 | Đặc biệt:Tìm kiếm | Khác / chưa phân loại | 10079 pageviews |  |
| 4 | Nguyễn Sỹ Cương | Khác / chưa phân loại | 9507 pageviews | chính khách Việt Nam |
| 5 | Đài Truyền hình Kỹ thuật số VTC | Khác / chưa phân loại | 9048 pageviews | đài truyền hình quốc gia của Việt Nam |
| 6 | Thất Tịch | Khác / chưa phân loại | 8889 pageviews | ngày lễ trong văn hóa phương Đông |
| 7 | Lâm Thị Phương Thanh | Khác / chưa phân loại | 8689 pageviews | chính khách Việt Nam |
| 8 | Vụ tông xe ở Hà Nội 2025 | Ô tô · xe máy · xe điện · giao thông cá nhân | 8202 pageviews | vụ tai nạn giao thông ở Hà Nội 2025 |
| 9 | Đài Truyền hình Kỹ thuật số VTC | Khác / chưa phân loại | 8061 pageviews | đài truyền hình quốc gia của Việt Nam |
| 10 | Giải vô địch bóng đá ASEAN 2026 | Thể thao | 7383 pageviews | Giải vô địch bóng đá ASEAN lần thứ 16 |

### x_trends

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | Thứ 5 | Khác / chưa phân loại | 12 hours_on_board |  |
| 2 | Aura | Khác / chưa phân loại | 12 hours_on_board |  |
| 3 | #LinglingEucerinOnceUponAGlow | Khác / chưa phân loại | 12 hours_on_board |  |
| 4 | #MoonshadowSeriesEP2 | Khác / chưa phân loại | 12 hours_on_board |  |
| 5 | Kaito | Khác / chưa phân loại | 12 hours_on_board |  |
| 6 | Thứ Năm | Khác / chưa phân loại | 12 hours_on_board |  |
| 7 | DONT TOUCH DONT KISS | Khác / chưa phân loại | 12 hours_on_board |  |
| 8 | Xanh | Khác / chưa phân loại | 12 hours_on_board |  |
| 9 | Trump | Khác / chưa phân loại | 12 hours_on_board |  |
| 10 | Thất Tịch | Khác / chưa phân loại | 12 hours_on_board |  |

### youtube

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFI | Khác / chưa phân loại | 1039177 views | PHƯƠNG MỸ CHI x DTAP / 'THIÊN ĐƯỜNG VỚI NGƯỜI THƯƠNG' / OFFICIAL MUSIC VIDEO · Phương Mỹ C |
| 2 | Tìm Em | Khác / chưa phân loại | 609043 views | Tìm Em · HNGLE / hưng lê · Hngle |
| 3 | SECRET | Khác / chưa phân loại | 425761 views | SECRET · Vie Channel - MUSIC · Wren Evans, CODY NAM VÕ, Quang Hùng MasterD, ANH TRAI "SAY  |
| 4 | xương rồng (intro) | Khác / chưa phân loại | 313079 views | xương rồng (intro) · Dangrangto · Dangrangto, DONAL |
| 5 | Không Buông | Khác / chưa phân loại | 220985 views | Không Buông · HNGLE / hưng lê · Hngle, Ari |
| 6 | dự báo thời tiết hôm nay mưa | Khác / chưa phân loại | 208029 views | dự báo thời tiết hôm nay mưa · ST.319 Entertainment · ST.319 Entertainment |
| 7 | gái tây gốc Việt / Nicole Nguyễn ft Tommy Tèo, Billy100 / OF | Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 178798 views | gái tây gốc Việt / Nicole Nguyễn ft Tommy Tèo, Billy100 / OFFICIAL MV · Grammy Music Vietn |
| 8 | Gián Đáng iu Hông x Anh Rất Nhớ Em Remix ♫ Gián Đáng Iu Hong | Khác / chưa phân loại | 163965 views | Gián Đáng iu Hông x Anh Rất Nhớ Em Remix ♫ Gián Đáng Iu Hong Gián Có Đáng Iu Thiệt Hong Re |
| 9 | Gián Đáng Iu Hongg? | Khác / chưa phân loại | 163634 views | Gián Đáng Iu Hongg? · The New Gene · Lâm Thằn Lằn, The New Gene |
| 10 | THẾ GIỚI CỦA ANH | Khác / chưa phân loại | 152542 views | THẾ GIỚI CỦA ANH · Vie Channel - MUSIC · Dương Domic, buitruonglinh, CONGB, WEAN, Vận Toàn |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Tội phạm · pháp lý · điều tra | 6 | 77 | gdelt (5 dòng), google_news (13 dòng), google_trends (3 dòng), news_outlet (48 dòng), reddit (4 dòng), wikipedia (4 dòng) |
| Giải trí · người nổi tiếng · phim · nhạc · truyền hình | 6 | 46 | gdelt (5 dòng), news_outlet (7 dòng), reddit (3 dòng), wikipedia (21 dòng), x_trends (5 dòng), youtube (5 dòng) |
| Chính trị · chính quyền · bầu cử | 5 | 42 | gdelt (5 dòng), google_news (6 dòng), news_outlet (19 dòng), reddit (1 dòng), wikipedia (11 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 5 | 22 | gdelt (5 dòng), google_news (8 dòng), google_trends (2 dòng), news_outlet (5 dòng), x_trends (2 dòng) |
| Thể thao | 4 | 119 | gdelt (5 dòng), google_news (28 dòng), news_outlet (28 dòng), wikipedia (58 dòng) |
| Công nghệ · AI · sản phẩm số | 4 | 28 | google_news (20 dòng), google_trends (1 dòng), news_outlet (6 dòng), reddit (1 dòng) |
| Ô tô · xe máy · xe điện · giao thông cá nhân | 4 | 26 | gdelt (4 dòng), google_news (7 dòng), news_outlet (11 dòng), reddit (4 dòng) |
| Nhà đất · giá nhà · thuê nhà · dự án bất động sản | 4 | 20 | gdelt (9 dòng), google_news (6 dòng), news_outlet (3 dòng), reddit (2 dòng) |
| Thiên tai · thời tiết · tai nạn diện rộng | 3 | 25 | gdelt (5 dòng), google_news (3 dòng), news_outlet (17 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 3 | 21 | google_news (4 dòng), news_outlet (12 dòng), reddit (5 dòng) |
| Chiến tranh · xung đột · an ninh quốc tế | 3 | 20 | gdelt (5 dòng), google_news (7 dòng), news_outlet (8 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 3 | 12 | gdelt (5 dòng), news_outlet (6 dòng), reddit (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| gdelt | DISASTER_WEATHER | (earthquake OR tsunami OR typhoon OR hurricane OR cyclone OR flood OR landslide OR wildfire OR erupt |
| gdelt | DISASTER_WEATHER | (earthquake OR tsunami OR typhoon OR hurricane OR cyclone OR flood OR landslide OR wildfire OR erupt |
| gdelt | DISASTER_WEATHER | (earthquake OR tsunami OR typhoon OR hurricane OR cyclone OR flood OR landslide OR wildfire OR erupt |
| gdelt | DISASTER_WEATHER | (earthquake OR tsunami OR typhoon OR hurricane OR cyclone OR flood OR landslide OR wildfire OR erupt |
| gdelt | DISASTER_WEATHER | (earthquake OR tsunami OR typhoon OR hurricane OR cyclone OR flood OR landslide OR wildfire OR erupt |
| gdelt | WAR_CONFLICT | (warfare OR airstrike OR "air strike" OR missile OR "drone strike" OR ceasefire OR invasion OR troop |
| gdelt | WAR_CONFLICT | (warfare OR airstrike OR "air strike" OR missile OR "drone strike" OR ceasefire OR invasion OR troop |
| gdelt | WAR_CONFLICT | (warfare OR airstrike OR "air strike" OR missile OR "drone strike" OR ceasefire OR invasion OR troop |
| gdelt | WAR_CONFLICT | (warfare OR airstrike OR "air strike" OR missile OR "drone strike" OR ceasefire OR invasion OR troop |
| gdelt | WAR_CONFLICT | (warfare OR airstrike OR "air strike" OR missile OR "drone strike" OR ceasefire OR invasion OR troop |
| google_news | Hai kịch bản áp thấp nhiệt đới đều gây mưa lớn ở m | Hai kịch bản áp thấp nhiệt đới đều gây mưa lớn ở miền Bắc |
| google_news | Tên lửa Nga gây loạt vụ nổ sáng rực bầu trời Kiev | Tên lửa Nga gây loạt vụ nổ sáng rực bầu trời Kiev |
| google_news | Iran bác 'chiến tranh kinh tế' của ông Trump, cảnh | Iran bác 'chiến tranh kinh tế' của ông Trump, cảnh báo Mỹ sẽ lại thất bại |
| google_news | Trung Quốc lần đầu tiên đạt được điều mà công nghệ | Trung Quốc lần đầu tiên đạt được điều mà công nghệ tên lửa Mỹ chưa làm được |
| news_outlet | Mỹ tuyên bố chiến tranh kinh tế sẽ khiến Iran 'sụp | Mỹ tuyên bố chiến tranh kinh tế sẽ khiến Iran 'sụp đổ' · Washington kêu gọi đồng minh và Bắc Kinh cù |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
