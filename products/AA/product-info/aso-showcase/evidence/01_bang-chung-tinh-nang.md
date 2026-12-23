# Artasy (AA) — bằng chứng từng lời hứa trên 8 khung

> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Ngày:** 22/10/2026
> **Nguồn:** (1) GA4 BigQuery `artasy-68fd4.analytics_479360879`, bản app 2.1.7 (bản đang lên store, phát hành 14/10/2026), 14–20/10/2026, iOS + Android, đã kiểm `debug_event = 1` (số dòng bị loại = 0); (2) ảnh store iPad đang chạy, đọc chữ bằng OCR; (3) Figma Liquid Glass 3.0; (4) bảng event của đội sản phẩm (snapshot 02/10/2026); (5) catalog tranh AdminDB 02/10/2026. Số "% mẫu" lấy mẫu số 4.035 người có `color_fm_session_start` cùng tuần, bản 2.1.7, **iOS + Android gộp, mọi thiết bị (không riêng iPad)**; người dùng chế độ tô theo số (81 người) chưa chứng minh thuộc cùng nhóm 4.035 nên tỉ lệ 2% chỉ là cỡ độ lớn.
> **Giới hạn:** số GA4 là lượt sự kiện và số người có phát sự kiện, không phải bằng chứng "kết quả nhìn thế nào". Không có sự kiện nào đo hình ảnh đầu ra của cọ hay của bảng màu. Số GA4 không thay báo cáo bán hàng của Apple/Google.

## A. iPad có thật là nơi kiếm tiền chính không

GA4 `in_app_purchase`, 22/09–20/10/2026 (29 ngày), mọi bản app, đã loại `debug_event = 1`, giá trị theo USD của sự kiện:

| Nền tảng | Thiết bị | Lượt mua | Người mua | Giá trị (USD) | Tỉ trọng giá trị |
|---|---|---:|---:|---:|---:|
| iOS | tablet (iPad) | 270 | 269 | 5.702,05 | 84,0% |
| iOS | mobile | 25 | 25 | 529,99 | 7,8% |
| Android | tablet | 25 | 25 | 383,36 | 5,6% |
| Android | mobile | 7 | 7 | 175,40 | 2,6% |
| | **Tổng** | 327 | 326 | 6.790,80 | 100% |

iPad chiếm 82,6% lượt mua và 84,0% giá trị mua trong GA4. Cùng kỳ ASC cho iPad 75,6% lượt tải mới (14/09–05/10, 4 kỳ tuần, đọc trực tiếp, chưa reconcile). Lưu ý: bảng event của app ghi sự kiện mua của GA4 lệch với báo cáo bán hàng (09/2026: 341 so với 298 lượt), nên đây là ước lượng tỉ trọng, không phải doanh thu kế toán.

## B. Từng lời hứa trên ảnh

| Khung | Lời hứa trên ảnh | Bằng chứng | Mức |
|---|---|---|---|
| 1 | Tô tự do ("There are no wrong colors"); bánh xe màu 9 mảnh, công cụ, xô sơn | UI thật từ Figma; `color_fm_tool_use` 7 ngày: 3,46 triệu lượt (mọi bản) | UI thật; câu "không có màu sai" là thông điệp, không đo được |
| 2 | Có nhiều bảng màu, tự tạo được | Ảnh store iPad ghi "Explore our palettes or create your own shades", "Switch Up Your Vibes", "My Palette"; `color_fm_palette_scr_view` 13.962 lượt / 3.117 người (77% mẫu), `palette_tab_view` 4.560, `palette_color_save` 1.244 / 803 người. Tên Forest Bloom / Phoenix Dawn / Moonlit: Forest Bloom và Moonlit nhìn thấy trong ảnh store iPad live (`product-info/aso-screenshots-live-ios/us-ipad/04.png`, bảng "Switch Up Your Vibes", cùng Velvet Dermis, Skin, Green Leaf, Macaroon); Phoenix Dawn có trong bảng event. Từ 22/10 tối ảnh 2 dùng Forest Bloom thay Velvet Dermis (Velvet Dermis hồng-cam quá giống Phoenix Dawn). `color_fm_palette_pick` không phát lượt nào trong tuần, nên **không đếm được lượt chọn bảng màu** | Có. Ba bản tô trong ảnh là **mô phỏng** (tranh được tô lại theo bảng màu), không phải đầu ra app |
| 3 | Chọn bất kỳ màu; thẻ tham chiếu nổi; ống hút | `color_fm_color_pick` 468.289 lượt / 3.989 người; Color Peek: `scr_view` 1.932 / 529 người, `floating_view` 887 / 286, `floating_eyedrop` 8.027 / 216. Bảng event ghi eyedropper "tap hoặc tap giữ một điểm để pick màu từ khung Color Peek" | Có. Từ 22/10 chiều thẻ tham chiếu là **bản tô sẵn của chính trang đang nằm trên canvas** (do bộ dựng tô từ kho tranh, không phải ảnh chụp app); chữ phụ "Peek at the finished page" dựa trên mô tả của Leader về Color Peek, **chưa có bằng chứng trong GA4 hay bảng event** rằng app cho xem bản tô sẵn của chính trang (bảng event chỉ ghi "khung Color Peek" và eyedropper). Color Peek có người dùng thật nhưng ít (529 người, 13% mẫu) |
| 4 | Nhiều loại cọ: mềm, hạt, bút... | `brush_type` trong 2.1.7: brush, ball_pen, soft_brush, water_color, airbrush, grain, pencil, pastel, spray, autograph, splatter, starlight, light_pen và nhiều cọ họa tiết (flowers, polka_dot...); ảnh store ghi "Diverse Brushes: Soft Brush, Grain brush, Airbrush, Splatter" | Có. Các nét mẫu trong ảnh là **minh hoạ dựng bằng SVG**, không phải đầu ra thật của cọ |
| 5 | Có bộ sưu tập artist thật, hồ sơ artist | Ảnh store ghi "Artists Collection: Color unique artist-made collections"; catalog có các bộ như Boomie Cat, Polala's Day, She in Bloom, Three Lands One Spirit, Love Piece by Piece (8–14 tranh/bộ); `artist_collection_touchpoint_click` 746 / 537 người, `artist_collection_pic_click` 409 / 215; **`artist_profile_view` chỉ 20 lượt / 13 người** | Có, dùng rất ít. **Quyền dùng ảnh/tên/bìa chưa xác nhận** (file 03) |
| 6 | Có mục "5-minute coloring" | Catalog 02/10/2026 có **87 tranh còn hiệu lực gắn thẻ "5-minute Colorings"**; ảnh store ghi chip "5-minute Coloring"; Figma ghi "5-minutes Colorings". Không có sự kiện riêng cho chip | Nhãn và nội dung có thật. Ảnh **không** hứa hoàn thành trong 5 phút |
| 7 | Hoàn tác; phóng to | `color_fm_action_undo_click` 128.841 / 2.549 người (63% mẫu), `redo` 4.466; `color_fm_zoom` 468.631 lượt / 3.197 người (79% mẫu), gồm zoom_in 215.662 + zoom_out 252.969 (bản 2.1.7); có nút reset zoom (`color_fm_zoom_reset_click`) | Có. Bong bóng phóng to trên ảnh là hiệu ứng minh hoạ |
| 8 | Kêu gọi nhẹ (từ 22/10 chiều bỏ icon app) | Listing đang chạy đã dùng các cụm "calmer state of mind", "pick a page", "without pressure, rules, or expectations" | Thông điệp, không phải tính năng |

## C. Chế độ tô theo số có đang bật không

GA4 bản 2.1.7, 14–20/10/2026: `color_number_cell_click` 11.757 lượt iOS (62 người) + 3.705 Android (19 người); `color_number_complete` 2.308 iOS (55) + 535 Android (20); `color_number_click` 860 iOS (47) + 168 Android (17). Tức chế độ tô theo số **có thật và đang được dùng nhưng rất ít** (khoảng 81 người, 2% mẫu). Trạng thái cờ cấu hình (mở cho mọi người hay chỉ một nhóm) chưa kiểm.

## D. Việc cần Product làm trên bản 2.1.7 (chụp thật, vì GA4 không đo được)

1. Đổi bảng màu rồi tô cùng một trang; chụp màn hình kết quả. Đối chiếu với ba bản tô ở khung 2 (đổi bảng màu có tự tô lại các vùng đã tô không).
2. Chụp nét thật của mỗi loại cọ có tên trên ảnh (cọ mềm, cọ hạt, bút, màu nước, con lăn họa tiết); so với nét mẫu ở khung 4; nếu khác nhiều thì đổi sang nét chụp từ app.
3. Mở Color Peek trên một trang đang tô, kiểm tra app có cho xem **bản tô sẵn của chính trang đó** không, rồi dùng ống hút; chụp để thay thẻ mẫu dựng sẵn ở khung 3 (và xác nhận chữ phụ "Peek at the finished page").
4. Nhãn chip trên ảnh 6 (từ 22/10 tối) là **"5-minute Colorings"** (số ít, khớp tên bộ trong catalog AdminDB và tiêu đề mục trên màn Home); Figma ghi "5-minutes Colorings" (có s) — Product xác nhận nhãn nào đang chạy ở bản 2.1.7.
5. Xác nhận chạm hai ngón phóng to/thu nhỏ và nút reset zoom hoạt động như ảnh khung 7.

## E. Theo dõi sau cài (không phải thử ngẫu nhiên)

PPO không gắn nhánh với hành vi trong app. Để canh khoảng cách giữa lời hứa và trải nghiệm, so tuần trước/trong/sau thử nghiệm cho người dùng iPad mới: tỉ lệ `color_fm_session_end` có `is_completed`, số phiên tô trong 3 ngày đầu, tỉ lệ người dùng chạm bảng màu và Color Peek. Đây là so sánh theo thời gian, không phải theo nhánh, nên chỉ để cảnh báo sớm, không để kết luận nguyên nhân.

- **Khi nào xem:** sau khi bộ thắng được áp dụng, đợi nhóm cài mới đủ 3 ngày sau cài, rồi so với 2 tuần ngay trước đó (cùng nền tảng iPad, cùng quốc gia chính).
- **Ngưỡng điều tra (đề xuất):** một trong hai chỉ số giảm quá 10% tương đối: số phiên tô trong 3 ngày đầu mỗi người cài mới; tỉ lệ phiên có `is_completed`.
- **Người xem:** User Acquisition phụ trách AA, báo Leader MKT. **Điều kiện quay về bộ cũ:** chỉ do Leader quyết, sau khi loại trừ các thay đổi khác cùng kỳ (giá, banner, quảng cáo, bản app mới); dao động đơn lẻ dưới ngưỡng thì không đủ lý do.

**Điều chưa đo được bằng dữ liệu hiện có**
- Hình ảnh app thật cho kết quả bảng màu và nét cọ (cần mục D).
- Lượt chọn bảng màu (`color_fm_palette_pick` im lặng).
- Hiệu quả chuyển đổi của bộ ảnh mới so với bộ cũ (kế hoạch ở file 02).
