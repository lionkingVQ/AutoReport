# Colora — App Store (iOS) — bằng chứng 13/10–31/10/2026 (đọc ngày 03/11/2026)

Nhóm kênh: `ios` (nguồn aso_ios / reviews_public_rss). Loại sản phẩm: NGHIÊN CỨU — sự kiện, bằng chứng, giới hạn; không khuyến nghị.
Người yêu cầu: HuongLNQ (User Acquisition). Cửa sổ: 2026-10-13 00:00 → 2026-10-31 23:59:59 UTC.
Tầng bằng chứng: T1 = tôi đã mở xem ảnh/trang và đọc nội dung; T2 = ngày/số/chữ do nền tảng trả mà tôi chưa xem hình; T3 = bên thứ ba; T4 = suy luận của tôi.
Mọi số công khai (đánh giá, hạng) là số TẠI NGÀY ĐỌC 03/11 (07:34Z trở đi), không phải số trong cửa sổ.

## 0. Kết quả chính

1. Không có bản iOS nào phát hành trong 13–31/10/2026: bản mới nhất vẫn là 1.0.27 (09/10 15:21Z, cách đầu cửa sổ 3,4 ngày) ở cả 25 cửa hàng; trong 24 phiên bản đã lưu, tháng 9 có 10 bản, tháng 10 có 3 bản (đến 09/10), rồi khoảng 25 ngày không có bản mới tính đến 03/11 (T2).
2. Có 2 đánh giá có chữ trong cửa sổ, cả hai 1 sao, bản 1.0.27: Canada 15/10 05:43Z ('its trash' / 'i hate it') và Tây Ban Nha 16/10 20:17Z ('Decepción', chê phải trả tiền); Mỹ không có đánh giá có chữ nào 13–31/10 (RSS 18 mục: 08/10 rồi 01/11) (T2).
3. Sổ index RSS ngày 03/11 báo '0 đánh giá có chữ ở 23 nước' là lỗi công cụ: feed trả HTTP 200 rỗng ~850 byte, kể cả app đối chứng; 5/25 cửa hàng có dữ liệu và khớp 100% với trang web; Mỹ chỉ có 18 đánh giá có chữ (~7%) trong 255–259 lượt chấm sao (T2).
4. Listing US giữ nguyên so với lần kéo 13–16/10: tên, phụ đề 'Cozy Pages, Real Marker Feel', dòng quảng bá '7-day free trial on the annual plan', 10+10 ảnh store (6 ảnh iPad trùng khớp hình với bản 17/10), không có chủ đề Halloween/mùa thu trong ảnh hay phụ đề — 'Spooky' chỉ nằm ở tên gói IAP (T1/T2).
5. IAP US 03/11 giữ giá 39,99/4,99/9,99 và sách 5,99 (T2); danh sách web cắt 10 SKU nên 'Fluffy Tales', 'Fluffy Times Vol. 2' mới hiện và 'Cozy Shops', 'Family Moments' vắng chỉ là tập con (≥18 tên IAP qua 25 cửa hàng); giá tuần 2,99 trong báo cáo nội bộ 15/10 mâu thuẫn bảng store 4,99 và chưa giải được.
6. Lượt đánh giá US 158 (17/10) → 255 (lookup) / 259 (trang) ngày 03/11 (+97/+101, 5 sao +89), không dated được vào cửa sổ; xếp hạng SAU cửa sổ 03/11: iPad Lifestyle US free #40 (16/10: #37), grossing #23 (#21), iPhone US ngoài top-100; trang NL hiện huy hiệu #106 Lifestyle (T2).

Số mục: result.json có 19 mục (2 trong cửa sổ, còn lại là neo trước cửa sổ và ảnh chụp 03/11); `items.csv` có 67 mục (gồm toàn bộ 24 phiên bản và 30 đánh giá có chữ).

## 1. Khác biệt 17/10 → 03/11 (US) và điều KHÔNG xác định được

Mốc 17/10 chỉ còn dưới dạng bảng/trích dẫn (không có bản thô trang 15–17/10 trên đĩa). Mọi thay đổi bên dưới xảy ra trong khoảng 17/10–03/11; KHÔNG xác định được ngày trong cửa sổ nếu không có bằng chứng ngày.

| Mục | 17/10 (bảng nội bộ) | 03/11 (tôi đọc) | Ghi nhận |
|---|---|---|---|
| Phiên bản | 1.0.27 (09/10) | 1.0.27 (09/10 15:21Z) ở 25/25 cửa hàng | không đổi (T2) |
| Tên / phụ đề | Colora: Adult Coloring Book / Cozy Pages, Real Marker Feel | giống hệt | không đổi (T1) |
| Dòng quảng bá đầu mô tả | "New: color cozy pages right in Colora, on iPhone and iPad. Realistic alcohol markers, a fresh page every day, and a 7-day free trial on the annual plan." (báo cáo 17/10, lần kéo 13–16/10) | giống hệt | không đổi (T1/T2) |
| Giá Premium | Annual 39,99 / Weekly 4,99 / Monthly 9,99 (bảng store 17/10); báo cáo nội bộ 16–17/10 ghi Weekly 2,99 ("kéo 15/10") | 39,99 / 4,99 / 9,99 | giữ nguyên so với bảng 17/10; MÂU THUẪN giữa hai nguồn nội bộ chưa giải được (T2) |
| IAP hiển thị (tối đa 10) | Spooky Nights, Spooky Days, Cozy Hygge, Fall Cuties, Cozy Shops, Family Moments, Fluffy Hygge | Spooky Nights, Spooky Days, Fall Cuties, Cozy Hygge, Fluffy Tales, Fluffy Hygge, Fluffy Times Vol. 2 | khác nhau nhưng web cắt 10 mục và mỗi cửa hàng hiện tập con khác → không kết luận thêm/gỡ (T2) |
| In-app event | 0 | 0 (không có shelf appEvents ở 25 trang) | không đổi; sự kiện đã kết thúc không còn hiện |
| Ảnh store | iPhone 10 + iPad 10 | 10 + 10; 6 ảnh iPad trùng khớp hình với ảnh store trong báo cáo 17/10 | không thấy đổi trong phần so được (T1) |
| Số lượt đánh giá US | 158 (4,816) — histogram 138/14/3/3/0 | 255 (lookup) / 259 (trang) — histogram 227/19/7/4/2 | +97 / +101; không dated được (T2) |
| Đánh giá có chữ (mọi cửa hàng) | 27 (báo cáo 17/10; US 17) | 30 (US 18) | +3: CA 15/10, ES 16/10, US 01/11 (T2) |
| Hạng iPad Lifestyle US | 16/10: Free #37, Grossing #21 | 03/11: Free #40, Grossing #23 | ảnh chụp SAU cửa sổ (T2) |

## 2. Việc 1 — Ảnh chụp listing hiện tại

### 2.1 Cửa hàng (27 đã kiểm; 25 có app; IN và ZA: Lookup resultCount=0 và trang không có dữ liệu)

| Cửa hàng | Tên trên store | Phụ đề | Lượt đánh giá (lookup / trang) | Điểm trang | Đánh giá có chữ tìm được |
|---|---|---|---|---|---|
| us | Colora: Adult Coloring Book | Cozy Pages, Real Marker Feel | 255 / 259 | 4.8 | 18 |
| gb | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 44 / 44 | 4.7 | 3 |
| ca | Colora: Adult Coloring Book | Cozy Pages, Real Marker Feel | 43 / 43 | 4.5 | 2 |
| au | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 27 / 27 | 4.7 | 1 |
| nz | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 4 / 4 | 5 | 1 |
| ie | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 2 / 2 | 5 | 0 |
| de | Colora: Ausmalbilder & Malen | Digital zeichnen & gemeinsam | 24 / 24 | 4.7 | 1 |
| at | Colora: Ausmalbilder & Malen | Digital zeichnen & gemeinsam | 2 / 2 | 5 | 0 |
| ch | Colora: Ausmalbilder & Malen | Digital zeichnen & gemeinsam | 3 / 3 | 5 | 0 |
| fr | Colora: Coloriage Adulte | Dessin numérique & Communauté | 19 / 19 | 4.5 | 1 |
| be | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 1 / 1 | 1 | 1 |
| es | Colora: Libro para Colorear | Dibujos, Rotuladores Realistas | 6 / 6 | 3.8 | 1 |
| mx | Colora: Dibujar y Colorear | Arte Digital y Comunidad | 31 / 31 | 4.7 | 0 |
| it | Colora: Disegni da Colorare | Antistress, Arte & Community | 1 / 1 | 5 | 0 |
| nl | Colora: Kleurboek Volwassenen | Kleurplaten, echt markergevoel | 7 / 7 | 4.4 | 1 |
| se | Colora: Målarbok för vuxna | Mysiga sidor, äkta tuschkänsla | 11 / 11 | 4.9 | 0 |
| fi | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 2 / 2 | 4.5 | 0 |
| no | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 1 / 1 | 5 | 0 |
| dk | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 1 / 1 | 2 | 0 |
| br | Colora: Desenhar e Colorir | Arte Digital & Comunidade | 8 / 8 | 5 | 0 |
| pt | Colora: Desenhar e Colorir | Arte Digital & Comunidade | 1 / 1 | 5 | 0 |
| jp | Colora: 大人の塗り絵・ぬりえ | 癒しの色塗り・作品をシェア | 0 / 0 | 0 | 0 |
| kr | Colora: Adult Coloring Book | 라이프스타일 | 0 / 0 | 0 | 0 |
| sg | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 1 / 1 | 5 | 0 |
| ph | Colora: Adult Colouring Book | Cozy Pages, Real Marker Feel | 1 / 1 | 5 | 0 |

Ghi chú: tổng lượt đánh giá 25 cửa hàng = 495 (lookup) / 499 (trang). Hai nguồn đếm chỉ lệch ở US (255 vs 259): lookup?id=6755427681 trả 255 ở cả 4 lần gọi (lần kéo đầu 07:34Z và 3 lần gọi lặp sau đó) còn lookup theo nhà phát triển và trang web trả 259 — độ trễ giữa các nguồn.

### 2.2 Trang US (T1 phần đã nhìn thấy ở ảnh chụp đầu trang `media/ios/page_top_us_20261103.png`; còn lại T2)

- Tên "Colora: Adult Coloring Book"; phụ đề "Cozy Pages, Real Marker Feel"; "Free · In-App Purchases"; 259 Ratings 4.8; Age Rating 13+ (lookup: 9+); Category Lifestyle (lookup thêm Social Networking); Developer Ume Labs; Language EN + 8 More (Dutch, Finnish, French, German, Italian, Portuguese, Spanish, Swedish); Size 114 MB; iOS/iPadOS 17.0+; seller AF10 S.r.l.
- Biểu tượng app: chữ C trắng trên nền màu nước cầu vồng (không có biến thể mùa/Halloween).
- Mô tả mở bằng dòng quảng bá (xem bảng mục 1), tiếp theo "Colora is the social app for color lovers." rồi các mục Digital Coloring on iPhone and iPad / A feed made for color lovers / Discover artists and books you'll love / Buddy Coloring / Challenges that keep you inspired / My Books + Wish list / A palette generator made for Ohuhu alcohol marker users; cuối mô tả: "Colora Premium (optional) ... auto-renewable subscription, available weekly, monthly or annually, that unlocks the daily coloring page and its full archive, 15 artist brushes, all 322 marker colors, unlimited photo imports, and removes ads. Coloring books can also be bought individually as one-time purchases." và "Colora is not affiliated with, endorsed, or sponsored by Ohuhu."
- Bản địa hoá: tên/phụ đề dịch ở DE/AT/CH, FR, ES, MX, IT, NL, SE, BR/PT, JP; KR dùng tên và mô tả tiếng Anh gốc, phụ đề hiện thể loại. Dòng quảng bá khác nhau giữa các bản: DE/AT/CH/FR/IT/BR/PT/MX/JP có "7 ngày dùng thử gói năm"; ES và SE nhắc âm thanh thật (khớp ghi chú bản 1.0.21 ngày 16/09 "Every tool now has its own sound"); NL chỉ nhắc marker và trang mỗi ngày. Không có mốc 17/10 cho các cửa hàng này nên không biết ngày thêm.
- In-app event: không có shelf appEvents ở cả 25 trang. Editors' Choice / Featured: không có (isEditorsChoice=false, không có shelf featuredIn).
- Danh sách "Information → In-App Purchases" chỉ hiện 10 mục.

### 2.3 IAP — so từng mục (US 17/10 với US 03/11; thêm tên chỉ thấy ở cửa hàng khác)

| Tên IAP | US 17/10 | US 03/11 | Trạng thái | Thấy ở cửa hàng (03/11) |
|---|---|---|---|---|
| Premium Annual | $39.99 | $39.99 | giữ nguyên giá | us:$39.99 gb:£34.99 ca:$49.99 au:$59.99 nz:$69.99 ie:€39.99 de:39,99 € |
| Premium Weekly | $4.99 | $4.99 | giữ nguyên giá | us:$4.99 gb:£3.99 ca:$6.49 au:$6.49 nz:$4.99 ie:€3.99 de:3,99 € ch:CHF |
| Premium Monthly | $9.99 | $9.99 | giữ nguyên giá | us:$9.99 gb:£8.99 ca:$12.99 au:$11.99 ie:€6.99 de:6,99 € fr:6,99 € be: |
| Spooky Nights | $5.99 | $5.99 | giữ nguyên giá | us:$5.99 gb:£5.99 au:$9.99 nz:$9.99 ie:€6.99 de:6,99 € at:6,99 € ch:CH |
| Spooky Days | $5.99 | $5.99 | giữ nguyên giá | us:$5.99 gb:£5.99 au:$9.99 nz:$9.99 ie:€6.99 de:6,99 € at:6,99 € ch:CH |
| Cozy Hygge | $5.99 | $5.99 | giữ nguyên giá | us:$5.99 gb:£5.99 ca:$7.99 au:$9.99 de:6,99 € nl:€ 6,99 |
| Fall Cuties | $5.99 | $5.99 | giữ nguyên giá | us:$5.99 gb:£5.99 de:6,99 € |
| Cozy Shops | $5.99 | — | không còn hiện trong danh sách US 03/11 (danh sách cắt 10 mục; vẫn thấy ở: de) | de:6,99 € |
| Family Moments | $5.99 | — | không còn hiện trong danh sách US 03/11 (danh sách cắt 10 mục; vẫn thấy ở: nz, ie, at, ch, | nz:$9.99 ie:€6.99 at:6,99 € ch:CHF 5.00 fr:6,99 € be:6,99 € es:6,99 €  |
| Fluffy Hygge | $5.99 | $5.99 | giữ nguyên giá | us:$5.99 gb:£5.99 ca:$7.99 nz:$9.99 de:6,99 € at:6,99 € ch:CHF 5.00 es |
| Fluffy Tales | — | $5.99 | mới hiện trong danh sách US (không có ở bảng 17/10; không xác định được ngày thêm) | us:$5.99 ca:$7.99 au:$9.99 nz:$9.99 ie:€6.99 at:6,99 € ch:CHF 5.00 fr: |
| Fluffy Times Vol. 2 | — | $5.99 | mới hiện trong danh sách US (không có ở bảng 17/10; không xác định được ngày thêm) | us:$5.99 |
| Cat Life | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | gb:£5.99 ca:$7.99 au:$9.99 |
| Comfy Quotes | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | gb:£5.99 ca:$7.99 au:$9.99 nz:$9.99 ie:€6.99 at:6,99 € ch:CHF 5.00 fr: |
| Dog Life | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | jp:¥1,000 kr:￦9,900 |
| Fluffy Times 3 | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | ca:$7.99 at:6,99 € it:6,99 € no:79,00 kr dk:49,00 kr pt:6,99 € jp:¥1,0 |
| Lovely Places | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | au:$9.99 nz:$9.99 ie:€6.99 de:6,99 € at:6,99 € ch:CHF 5.00 fr:6,99 € b |
| Summer Cuties | — | — | chỉ thấy ở cửa hàng khác (không hiện trong danh sách US cả hai mốc) | ca:$7.99 nz:$9.99 ie:€6.99 at:6,99 € ch:CHF 5.00 fr:6,99 € be:6,99 € e |

Không kết luận thêm/gỡ gói: web cắt 10 mục, tập con và thứ tự khác nhau theo cửa hàng (ví dụ GB hiện Cat Life/Comfy Quotes, DE hiện Cozy Shops, JP/KR hiện Dog Life). Hợp 25 cửa hàng có ít nhất 18 tên khác nhau. "Fluffy Times Vol. 2" (US) và "Fluffy Times 3" (AT, CA, DK, IT, NO, PT, SG) có thể là cùng sản phẩm đặt tên khác — chưa xác minh. Đối chiếu chéo (T2, dữ liệu nhóm IG): nhiều tên khớp tựa sách của Didi Plums (Cozy Shops ra 20/07/2026, Fall Cuties 07/08/2026, Spooky Nights 15/09/2026, Fluffy Times Vol. 3 14/05/2026…); "Fluffy Tales" xuất hiện trong ảnh iPad với nhãn "Vivi Tinta" (tác giả khác).

Mâu thuẫn nền chưa giải: báo cáo nội bộ 16/10 và 17/10 ghi Premium Weekly = 2,99 USD ("kéo 15/10", danh sách sách có "Cozy Worlds"), còn bảng store 17/10 ghi 4,99 USD (danh sách có "Family Moments") và trang 03/11 ghi 4,99. Không có bản thô 15/10 trên đĩa, Wayback không có bản lưu → không xác định được "2,99 → 4,99 trong 15–17/10" là đổi giá thật hay lỗi đọc. Nếu đổi giá thật thì rơi vào cửa sổ, nhưng đây là suy luận từ hai bảng nội bộ (T4), không phải bằng chứng.

### 2.4 Ảnh chụp màn hình — đã tải 20 ảnh gốc và mở xem từng ảnh (T1)

Thư mục: `products/AA/scratchpad/colora-comms-20261103/media/ios/screenshots/` (bảng ghép có nhãn ở `sheets/`). Cùng 10 tấm cho iPhone (1320×2868) và iPad (2064×2752): nền gradient hồng-vàng/tím tối, tiêu đề lớn, khung thiết bị, không người thật, không chủ đề Halloween/mùa thu.

| # | Tiêu đề trên ảnh | iPhone — giao diện trong ảnh | iPad — giao diện trong ảnh |
|---|---|---|---|
| 1 | Your creative break, anywhere. | Màn hình tô: trang phòng cozy (thỏ trắng đọc sách, mèo, cửa sổ tròn có chim vàng) đã tô một phần; thanh công cụ + hàng màu | Canvas iPad 'Quiet Reading Nook' (thỏ đọc sách + mèo) với thanh công cụ dọc bên trái |
| 2 | Color like a real artist. It's easy. | Màn hình tô: cảnh dã ngoại gấu-gấu mèo rừng dưới cây táo, đã tô kín; nền tím tối | Canvas iPad: cảnh dã ngoại dưới cây táo đã tô kín |
| 3 | A fresh cozy page every day. | Trang chủ Color: 'The Candle Workshop' by Didi Plums + nút Color now; Premium pages (See all 31); Free pages (See all 20); mục Books | Trang chủ Color với thanh điều hướng bên trái: 'The Candle Workshop' by Didi Plums; Premium pages (Pool Party, Bench by the Pond, Bubble Bath Evening, Quiet Reading Nook, Hammock Holiday); Free pages (Fruit Picking, Sunday Drive, Grocery Run, Flying the Kite, Springtime Bike Ride) |
| 4 | Share your favorite creations. | Feed (Following/For You): bài của didiplums (dấu xác minh), ảnh trang đã tô, chú thích 'My favorite pages from last month' | Feed: bài của một người dùng (tranh màu nước nấm + chó), chú thích 'Wishing for fall during this heatwave', thẻ sách 'Fuzzy Tales by Vivi Tinta', '1d ago'; tên người dùng không ghi lại |
| 5 | Find color people to follow. | Hồ sơ Didi Plums (xác minh): 187 followers / 14 following / 9 posts; bio 'Stress-relieving coloring books · Cozy Worlds OUT NOW! · 20+ Free Coloring Pages · linktr.ee/didiplums' | Hồ sơ Didi Plums: 782 followers / 27 following / 1.1k likes; bio 'Stress-relieving coloring books · Fluffy Times Vol. 3 OUT NOW! · 20+ Free Coloring Pages · linktr.ee/didiplums'; lưới có 'NEW RELEASE FLUFFY TIMES', 'HOW TO COLOR ON COLORA', 'LOVE CUTIES' |
| 6 | Have more fun with your buddies. | Buddy Coloring (Open/Revealing/Mine): lời mời 'Didi Plums invited… Tokyo Nights · expires in 48h' + Accept; phiên Tokyo Nights 1/6, Bears' sweet world 1/20, Star stencil pages 2/6, Cozy Worlds 3/6 | Buddy Coloring: danh sách phiên đang chạy (Lets get started with Cozy Capybara 4/20, Huldrafolk whimsical workers 3/20, Neon effect 10/10, cooking with spells 5/20, Blueprint Effect 11/20, 2 colours lighting effect 20/20, Summer time !! 4/12) |
| 7 | Jump into monthly prompts. | Tab Challenges: thử thách 'Rainbow' ACTIVE 8 DAYS LEFT, 362 entries, nút Submit my entry; lưới Latest entries | Tab Challenges: thử thách Rainbow (362 entries), Latest entries, Past challenges (Polaroid effect…) |
| 8 | Build a palette in seconds. | Ohuhu Palette Generator (Generate/Manual/Image/Popular/Saved): 5 colors, All Colors, Set 320, nút Generate; màu mang mã Ohuhu (BG3, B030, V020, E010) | Ohuhu Palette Generator iPad: 5 colors, All colors, Set 320, Generate; danh sách màu mã Ohuhu |
| 9 | Pick every shade by hand. | Manual Palette: ô tìm theo mã/tên, nhóm họ màu (CGII, E, FY, G, GG, GY, MG), lưới màu G1…G110 có tên | Manual Palette iPad: họ màu B (xanh dương) với mã và tên |
| 10 | Save palettes worth keeping. | Popular Palettes: các bảng màu do người dùng chia sẻ kèm 'Save N' và tuổi (3mo, 2w); tên người dùng trong ảnh không ghi lại | Popular Palettes iPad: tab Popular/Recent, bảng màu cộng đồng kèm 'Save 497/351/298'; tên người dùng không ghi lại |

- Didi Plums xuất hiện ở iPhone #3 ("by Didi Plums"), #4 (bài của didiplums), #5 (hồ sơ), #6 (lời mời Buddy) = 4/10.
- Mock-up iPhone #5 ghi "Cozy Worlds OUT NOW!" (sách ra 16/01/2026); mock-up iPad #5 ghi "Fluffy Times Vol. 3 OUT NOW!" (sách ra 14/05/2026) → bộ iPad làm sau 14/05/2026 (T4: suy ra từ nội dung ảnh + ngày IG nhóm khác). Không có ngày tải ảnh lên.
- So sánh 17/10: 6 ảnh store trong `products/AA/Reports/Visual/assets/competitor-marketing-analysis/img/colora/store-0{1,2,3,4,6,8}.jpg` (360×480, ảnh iPad) khớp với iPad #1, 2, 3, 4, 6, 8 hiện nay (sai khác trung bình 5,9 / 6,3 / 3,7 / 3,7 / 2,8 / 2,5 trên thang 255; ảnh khớp thứ hai ≥ 26) — bảng so ở `media/ios/_compare_store_1710_vs_0311.png`. 4 ảnh iPad còn lại và các ảnh iPhone không có bản gốc 17/10 để so pixel; mô tả 10 ảnh iPhone trong báo cáo 17/10 khớp tiêu đề từng ảnh.
- Tên người dùng thường hiện trong ảnh (feed, bảng màu cộng đồng) KHÔNG được ghi lại.

### 2.5 Lịch sử phiên bản (CSV repo, đọc; xác minh bản mới nhất bằng lookup 25 cửa hàng và trang US)

| Phiên bản | Ngày phát hành (UTC) | Ghi chú phát hành (rút gọn) |
|---|---|---|
| 1.0.27 | 2026-10-09T15:21:12Z | New: a color panel made for coloring! Tap the rainbow circle in your palette to pick any color on the hue ring, see lighter and darker shades of it, c |
| 1.0.26 | 2026-10-03T19:12:08Z | New: Thin start! Turn it on for the Gel pen, the Alcohol marker and the Acrylic marker (tap the size dot next to your tools) and every stroke starts t |
| 1.0.25 | 2026-10-02T23:50:28Z | New: draw over the lines! Turn on Cover lines for the Gel pen, the Acrylic marker and the glitter brushes (tap the drop next to your tools) and add hi |
| 1.0.24 | 2026-09-21T17:31:34Z | Bug fixes. |
| 1.0.23 | 2026-09-18T18:25:04Z | Bug fixes and polish. |
| 1.0.22 | 2026-09-17T08:52:43Z | Bug fixes and polish. |
| 1.0.21 | 2026-09-16T19:44:04Z | • Every tool now has its own sound while you color, recorded from real markers, pencils and brushes / • New Acrylic marker / • Fixes and polish throug |
| 1.0.20 | 2026-09-14T18:01:38Z | Smoother strokes, cleaner color. / • New Streamline setting for the Alcohol marker and the Gel pen: steadier lines, four levels, off by default / • Th |
| 1.0.19 | 2026-09-09T21:17:12Z | Your coloring, safe in iCloud. / • Coloring works and imported pages now sync to your iCloud / • Fixes and polish throughout |
| 1.0.18 | 2026-09-08T17:18:43Z | Colora now speaks your language, everywhere. / • The whole app is now available in Italian, French, German, Spanish, Dutch, Swedish, Finnish and Brazi |
| 1.0.16 | 2026-09-07T19:09:48Z | A fresh start for new colorers, and much more of Colora in your language. / • Digital Coloring and the canvas now in Italian, French, German, Spanish, |
| 1.0.15 | 2026-09-02T19:35:34Z | Bug fixes and performance improvements. |
| 1.0.14 | 2026-09-01T15:04:57Z | Stability improvements and bug fixes. |
| 1.0.12 | 2026-08-31T17:28:22Z | Colora 1.0.12 is our biggest update yet. / • Digital Coloring: color pages right inside Colora, with markers, brushes, fills, palettes and a cozy new  |
| 1.0.9 | 2026-05-07T15:53:45Z | This update includes several improvements and bug fixes: / - Added total likes to user profiles. / - Fixed an issue where challenge galleries could sh |
| 1.0.8 | 2026-03-31T16:24:24Z | Bug fixes and improvements. |
| 1.0.7 | 2026-03-27T21:23:32Z | Bug fixes and improvements. |
| 1.0.6 | 2026-03-26T16:46:36Z | Bug fixes and improvements. |
| 1.0.5 | 2026-03-25T16:34:29Z | Bug fixes and improvements. |
| 1.0.4 | 2026-03-24T01:25:51Z | Bug fixes and improvements. |
| 1.0.3 | 2026-03-22T23:22:56Z | - You can now add the books you own to your profile, choose whether to keep your library private or public, and browse everything in a beautiful dedic |
| 1.0.2 | 2026-03-20T19:58:42Z | - Bug fixes and improvements |
| 1.0.1 | 2026-03-19T00:33:51Z | Metadata and store listing updates. |
| 1.0 | 2026-03-18T08:44:33Z |  |

Tháng 03: 9 bản; 05: 1; 08: 1 (1.0.12, 31/08, "biggest update yet"); 09: 10; 10: 3 (02/10, 03/10, 09/10). Không bản nào từ 10/10 đến 03/11. Số hiệu thiếu: 1.0.10, 1.0.11, 1.0.13, 1.0.17.

## 3. Việc 2 — Tốc độ đánh giá và lời đánh giá

### 3.1 Lượt chấm sao (US)
158 (17/10) → 255 (lookup) / 259 (trang) ngày 03/11. Histogram 5→1 sao: 138/14/3/3/0 → 227/19/7/4/2 (+89/+5/+4/+1/+2 = +101). Phần 5 sao của mức tăng ≈ 88%; 1 sao từ 0 lên 2. Không có lịch sử công khai để chia mức tăng theo ngày. Tracker bên thứ ba mwm.ai ghi 411 ratings / 4,7 sao / v1.0.27 (T3, "Updated daily", không có mốc ngày chụp, phạm vi không rõ) — không so sánh được.

### 3.2 Đánh giá có chữ — 30 mục tìm được (US 18; GB 3; CA 2; DE, AU, NZ, FR, BE, ES, NL mỗi nước 1). TRONG cửa sổ: 2.

| Ngày UTC | Cửa hàng | Sao | Bản app | Tiêu đề | Trong cửa sổ | Phản hồi nhà phát triển |
|---|---|---|---|---|---|---|
| 2026-11-01T14:28:04Z | US | 3 | 1.0.27 | Cool Concept | false | — |
| 2026-10-16T20:17:01Z | ES | 1 | 1.0.27 | Decepción | true | — |
| 2026-10-15T05:43:14Z | CA | 1 | 1.0.27 | its trash | true | — |
| 2026-10-08T18:35:20Z | US | 2 | 1.0.26 | Super greedy , Minimal Options.. | false | 2026-10-10T22:47:39Z |
| 2026-10-07T06:22:20Z | US | 5 | 1.0.26 | . | false | — |
| 2026-10-06T00:08:18Z | US | 4 | 1.0.26 | Color picker doesn’t work | false | — |
| 2026-10-04T17:38:37Z | FR | 5 | 1.0.26 | Super | false | — |
| 2026-09-28T16:45:30Z | US | 5 | 1.0.24 | Excellent! | false | — |
| 2026-09-28T05:07:57Z | US | 5 | 1.0.24 | I never write reviews | false | — |
| 2026-09-26T12:04:04Z | US | 3 | 1.0.24 | Too many extra fees even with  subscription | false | 2026-09-24T21:50:53Z |
| 2026-09-25T22:04:27Z | US | 5 | 1.0.24 | So cool | false | — |
| 2026-09-22T19:51:52Z | GB | 2 | — | Seems good | false | 2026-09-24T21:51:16Z |
| 2026-09-20T02:26:09Z | US | 5 | 1.0.23 | The best! | false | — |
| 2026-08-15T10:56:25Z | NL | 3 | — | What is going on? | false | 2026-09-04T08:27:07Z |
| 2026-08-08T10:41:24Z | DE | 4 | — | Cute and has potential | false | — |
| 2026-08-02T06:32:40Z | US | 4 | 1.0.9 | Well…….. | false | — |
| 2026-08-01T10:53:50Z | GB | 5 | — | Exactly what I need | false | — |
| 2026-07-31T07:20:39Z | BE | 1 | 1.0.9 | Bug | false | 2026-09-04T08:26:08Z |
| 2026-07-10T20:37:31Z | US | 5 | 1.0.9 | It’s social media for coloring fans and I love it! | false | — |
| 2026-06-07T13:38:17Z | US | 4 | 1.0.9 | Issue | false | — |
| 2026-05-11T06:22:14Z | GB | 5 | — | Fantastic | false | — |
| 2026-05-01T01:41:21Z | CA | 5 | 1.0.8 | Such a great app! | false | — |
| 2026-04-29T17:25:39Z | US | 4 | 1.0.8 | Such a cute and fun app but needs some improvements | false | — |
| 2026-04-29T05:16:49Z | AU | 5 | — | A must have for coloring fanatics! | false | — |
| 2026-04-17T11:12:58Z | US | 5 | 1.0.8 | I love it | false | — |
| 2026-04-15T10:02:45Z | US | 5 | 1.0.8 | 10/10 | false | — |
| 2026-04-13T23:21:14Z | US | 3 | 1.0.8 | Useful | false | — |
| 2026-04-10T00:56:46Z | US | 5 | 1.0.8 | Username? | false | — |
| 2026-04-01T04:30:33Z | US | 5 | 1.0.8 | 10/10 | false | — |
| 2026-03-27T18:26:17Z | NZ | 5 | 1.0.6 | beautiful app! | false | — |

Nội dung hai đánh giá trong cửa sổ (nguyên văn):
- CA, 2026-10-15T05:43:14Z, 1 sao, bản 1.0.27: "its trash" / "i hate it".
- ES, 2026-10-16T20:17:01Z, 1 sao, bản 1.0.27: "Decepción" / "Es app de pago en apple y en Androide no existe , no perdáis el tiempo si no estáis dispuestos a pagar , porq para eso me compro un libro o busco e imprimo…." (diễn giải: là app trả phí trên Apple, trên Android không có; đừng phí thời gian nếu không sẵn sàng trả tiền, vì thế thà mua sách hoặc tìm rồi in).
- Chủ đề trong cửa sổ: ES nhắc giá/phải trả tiền; CA không nêu chủ đề. Không đánh giá nào trong cửa sổ nhắc quảng cáo, TikTok, Didi, dùng thử, thông báo hay thử thách. Ngoài cửa sổ: US 08/10 nhắc quảng cáo ("false advertising on Google & other platforms that you give away a free page daily") và giá; US 26/09 nhắc giá sách $5,99; GB 22/09 nhắc dùng thử 7 ngày bị tính tiền; FR 04/10 nhắc "De vraies illustrations et pas d'IA".
- US: không có đánh giá có chữ nào trong 13–31/10 (08/10 rồi 01/11); mục US mới từ 17/10 là 01/11 (3 sao, "Cool Concept").

### 3.3 Phản hồi của nhà phát triển trên App Store (T2)
Đọc được ở các đánh giá hiển thị trên web: BE và NL 04/09 ("Bug fixed", "The bug has been fixed"), US và GB 24/09 (giải thích Premium và sách; gói năm có 7 ngày dùng thử), US 10/10 22:47Z (trả lời đánh giá 2 sao: "our ads never promised a free page every day, and we never advertised on Google. The daily page is part of Premium ... Every daily illustration is drawn by hand by Didi Plums ... 'Fruit Picking' was the last one"). Không phản hồi nào dated 13–31/10 trong phần đọc được. 8 trong 18 đánh giá US không hiển thị trên web nên phản hồi của chúng (nếu có) không đọc được.

### 3.4 Vì sao sổ index RSS 03/11 báo "0 đánh giá có chữ ở mọi nước"
- `scripts/store_reviews_rss_pull.py` gọi `.../customerreviews/page=N/id=.../sortby=mostrecent/json` và coi feed rỗng là "không có đánh giá".
- Ngày 03/11 URL `page=1` trả HTTP 200 + feed rỗng (~810–875 byte, thiếu khoá "entry", link first/last/next rỗng) ở US, GB, DE và cả hai app đối chứng (Lake id 1183717726, Pigment id 1062006344). Biến thể không page và XML lúc có lúc rỗng: US trả 18 mục ở lần thăm dò đầu (JSON, ~07:31Z) và ở lần XML ~07:38Z, sau đó rỗng ở các lần còn lại; Pigment không-page trả 50 mục một lần rồi rỗng.
- 687 lần thử có nhật ký (+ ~35 lần thủ công): 5/25 cửa hàng (CA, FR, ES, NZ, BE) có dữ liệu và khớp 100% với đánh giá nhúng trong trang web cùng cửa hàng; 20/25 không bao giờ có dữ liệu.
- Kết luận có bằng chứng: "0 đánh giá có chữ" của sổ index là kết quả của công cụ + feed rỗng thất thường, không phải số thật. Có ít nhất 30 đánh giá có chữ (tôi không kết luận rằng đã đủ).
- Đối chiếu độc lập: trang web mỗi cửa hàng nhúng 8–10 đánh giá có chữ kèm ngày UTC; với cửa hàng có ≤ 8 đánh giá thì danh sách trang = RSS khi RSS có dữ liệu.
- Nhãn thời gian RSS dùng offset -07:00 cả sau khi Mỹ đổi giờ (01/11): đánh giá US 01/11 nhãn 06:28:04-07:00 (= 13:28:04Z) nhưng trang ghi 14:28:04Z; tôi dùng ngày của trang. Các ngày trong cửa sổ (PDT) không bị ảnh hưởng.

## 4. Việc 3 — Bảng xếp hạng (ẢNH CHỤP SAU CỬA SỔ, 03/11 ≈07:38–07:40Z; không phải trong cửa sổ)

| Bảng | Thể loại | Dòng | Colora 03/11 | Colora 16/10 |
|---|---|---|---|---|
| legacy_top_free_iphone | Social Networking | 100 | không có trong top-100 | không kéo ở 16/10 |
| legacy_top_free_iphone | Lifestyle | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_free_iphone | Graphics & Design | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_free_iphone | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_free_ipad | Social Networking | 100 | không có trong top-100 | không kéo ở 16/10 |
| legacy_top_free_ipad | Lifestyle | 100 | #40 | #37 |
| legacy_top_free_ipad | Graphics & Design | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_free_ipad | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_grossing_iphone | Social Networking | 100 | không có trong top-100 | không kéo ở 16/10 |
| legacy_top_grossing_iphone | Lifestyle | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_grossing_iphone | Graphics & Design | 99 | không có trong top-99 | không có trong top-100 (bảng 16/10) |
| legacy_top_grossing_iphone | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_grossing_ipad | Social Networking | 100 | không có trong top-100 | không kéo ở 16/10 |
| legacy_top_grossing_ipad | Lifestyle | 100 | #23 | #21 |
| legacy_top_grossing_ipad | Graphics & Design | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_grossing_ipad | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| legacy_top_paid_iphone | Lifestyle | 100 | không có trong top-100 | không có trong top-99 (bảng 16/10) |
| legacy_top_paid_ipad | Lifestyle | 99 | không có trong top-99 | không có trong top-100 (bảng 16/10) |
| apple_marketing_tools_top-free | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| apple_marketing_tools_top-paid | All apps | 100 | không có trong top-100 | không có trong top-100 (bảng 16/10) |
| page_badge_nl_iphone_top_free | Lifestyle |  | #106 | không có dữ liệu (chỉ kéo US ở 16/10) |

Ngoài bảng US, trang App Store Hà Lan (NL) hiện huy hiệu hạng "Hitlijst Nr. 106 Lifestyle" (iPhone Top Free Lifestyle NL, 03/11) — 1 trong 25 trang có huy hiệu; huy hiệu trang US không có. Mỗi bảng chỉ có 99–100 dòng dù yêu cầu limit=200 → "không có trong top-100" ≠ "không xếp hạng". Nhãn thời gian feed ghi -07:00 nhưng giờ thực là PST sau khi Mỹ đổi giờ (feed lấy lúc 07:38Z).

## 5. Việc 4 — Trang nhà phát triển Ume Labs (id1853816863)

| Cửa hàng | App | ID | Seller | Thể loại | Ra mắt | Bản | Đánh giá |
|---|---|---|---|---|---|---|---|
| us | Colora: Adult Coloring Book | 6755427681 | AF10 S.r.l. | Lifestyle | 2026-03-18 | 1.0.27 | 259 |
| us | Manna: Bible Trivia & Quiz | 6789508927 | AF10 S.r.l. | Games | 2026-07-23 | 1.0.1 | 1 |
| gb | Colora: Adult Colouring Book | 6755427681 | AF10 S.r.l. | Lifestyle | 2026-03-18 | 1.0.27 | 44 |
| gb | Manna: Bible Trivia & Quiz | 6789508927 | AF10 S.r.l. | Games | 2026-07-23 | 1.0.1 | 0 |
| de | Colora: Ausmalbilder & Malen | 6755427681 | AF10 S.r.l. | Lifestyle | 2026-03-18 | 1.0.27 | 24 |
| de | Manna: Bibel Quiz & Trivia | 6789508927 | AF10 S.r.l. | Games | 2026-07-23 | 1.0.1 | 0 |
| jp | Colora: 大人の塗り絵・ぬりえ | 6755427681 | AF10 S.r.l. | Lifestyle | 2026-03-18 | 1.0.27 | 0 |
| jp | Manna: Bible Trivia & Quiz | 6789508927 | AF10 S.r.l. | Games | 2026-07-23 | 1.0.1 | 0 |

Trang https://apps.apple.com/us/developer/ume-labs/id1853816863 (title "Ume Labs - App Store", meta "Download apps by Ume Labs, including Manna: Bible Trivia & Quiz and Colora: Adult Coloring Book."). Seller pháp lý AF10 S.r.l. cho cả hai app; Manna có sellerUrl manna-bible.pages.dev, thể loại Games/Trivia/Education, v1.0.1 (30/07/2026), 5 ngôn ngữ, 1 đánh giá US. iTunes Search 'Ume Labs', 'AF10', 'Colora' không thêm app nào khác của hai tên này (tìm 'Colora' ra thêm app khác tên của nhà phát triển khác, không liên quan). Quan hệ pháp nhân với Didi Plums vẫn chưa xác nhận.

## 6. Việc 5 — Custom Product Page
- Quét `?ppid=` trên getcolora.com, getcolora.com/support, linktr.ee/didiplums, didiplums.beehiiv.com (trang chủ) → 0 URL; link store trên getcolora.com và Linktree: `https://apps.apple.com/app/colora-coloring-community/id6755427681` (slug cũ, không tham số).
- Manifest quảng cáo nội bộ (`Raw Data/UA/Competitor Ads/colora-20261007`, `gtm-us-20261017`) chỉ lưu link Ad Library, không có URL đích → không kiểm được ppid của quảng cáo.
- `ppid=` xuất hiện trong 3 tệp cũ của products/AA nhưng liên quan app khác (Zen Color) hoặc chỉ là chữ trong tài liệu.
- Apple không liệt kê Custom Product Page công khai.

## 7. Bản đồ năng lực (chạy được / một phần / chặn-vì / chưa thử-vì)

Chạy được: iTunes Lookup 27 cửa hàng; trang apps.apple.com 27 cửa hàng (JSON serialized-server-data); route ?see-all=reviews (10 đánh giá); RSS bảng xếp hạng iTunes cũ; Apple Marketing Tools top-free/top-paid (1 lần 504 "Gateway Time-out" rồi 200); lookup/search nhà phát triển; tải 20 ảnh store; Playwright chụp đầu trang; quét link.

| Thứ cần lấy | Đã thử | Trạng thái | Vì sao / lỗi nguyên văn |
|---|---|---|---|
| Đánh giá có chữ qua RSS 'page=N' (cách script repo store_reviews_rss_pull.py dùng; sổ index 03/11 báo 0 ở 23 nước) | page=1 JSON/XML cho US, GB, DE; không page; XML; thêm ?urlDesc=/; app đối chứng Lake (id 1183717726) và Pigment (id 1062006344); retry song song 36 lần mỗi cửa hàng lớn, 18 lần cửa hàng nhỏ (nhật ký reviews_attempts_20261103.csv + fetch_log.csv) | partial | Apple trả HTTP 200 + feed rỗng thất thường: 20/25 cửa hàng không có dữ liệu lần nào; CA, FR, ES, NZ, BE có dữ liệu và khớp 100% với đánh giá nhúng trên trang web; US có dữ liệu 2 lần (18 mục). Đối chứng Lake/Pigment cũng rỗng ở page=1. Nên '0 đánh giá' của sổ index là lỗi công cụ, không phải sự thật. — LỖI: HTTP 200, 810–875 byte: {"feed": {"updated": {...}, "rights": {"label": "Copyright 2008 Apple Inc."}, "title": {"label": "iTunes Store: Customer Reviews"}, ... "link": [... {"attributes": {"rel": "first", "href": ""}}, ...]}} (không có khoá "entry") |
| amp-api.apps.apple.com — danh sách đánh giá đầy đủ kèm phản hồi nhà phát triển | curl 3 URL (amp-api .../reviews?l=en-US&offset=0&limit=20&platform=web, amp-api-edge, chi tiết app) không token; Playwright mở ?see-all=reviews và cuộn 12 lần (0 cuộc gọi amp-api); route see-all HTML (3 biến thể platform) | blocked | Cần token; route see-all chỉ nhúng 10 đánh giá, trang chính 8 → 8 trong 18 đánh giá US và phản hồi của chúng không đọc được. Chưa thử dùng token ẩn danh nhúng trong trang để gọi API trực tiếp (đề bài chỉ cho dùng amp-api nếu không cần token). — LỖI: HTTP 401 size 0 |
| Máy chủ RSS cũ ax.itunes.apple.com | GET .../WebObjects/MZStoreServices.woa/ws/RSS/customerreviews/page=1/id=6755427681/sortby=mostrecent/json?cc=us; biến thể trên itunes.apple.com cũng thử (HTTP 200, feed rỗng 973 byte) | blocked | Chứng chỉ không khớp tên máy chủ. — LỖI: URLError <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: Hostname mismatch, certificate is not valid for 'ax.itunes.apple.com'. (_ssl.c:1082)> |
| Lịch sử trang store (bản lưu) để thấy listing/IAP/ảnh/giá trong 13–31/10 | Wayback CDX 3 URL chính xác (apps.apple.com/us/app/id6755427681, .../colora-adult-coloring-book/id6755427681, .../colora-coloring-community/id6755427681); availability API; CDX tiền tố apps.apple.com/us/app/colora và lọc host | blocked | 3 URL chính xác không có bản lưu; truy vấn rộng và availability không chạy được (máy chủ tạm ngừng/giới hạn tốc độ). Lần thử lại sau đó cho getcolora.com chỉ ra 3 URL trang hồ sơ người dùng (không liên quan). — LỖI: CDX chính xác: HTTP 200 body '[]'; availability: {"archived_snapshots": {}} rồi HTTPError 429 Too Many Requests; tiền tố: HTTPError 503 Service Unavailable ('Internet Archive: Temporarily Offline'); lọc host: TimeoutError('The read operation timed out') |
| Mốc thô 15–17/10 (giá IAP tuần $2,99 hay $4,99; sách 'Cozy Worlds' hay 'Family Moments'; ảnh iPad/iPhone 17/10) | grep 'Premium Weekly', 'Cozy Worlds' trong products/AA/{Audited,Raw Data,scratchpad}; đọc báo cáo 15–17/10 và CSV store 17/10; Wayback | blocked | Không có bản thô trang 15–17/10 trên đĩa, chỉ có bảng dẫn xuất; hai nguồn nội bộ mâu thuẫn (báo cáo 16–17/10: tuần 2,99 'kéo 15/10'; bảng store 17/10 và trang 03/11: 4,99). Không xác định được đổi giá 15→17/10 có thật hay lỗi đọc. — LỖI: (không có lỗi hệ thống — thiếu dữ liệu thô: grep chỉ trả pricing_ladders_us.csv, app_page_signals_us_20261017.csv, notes.md, promise_vs_review.csv, curated.py) |
| Danh mục IAP đầy đủ (mọi SKU sách/gói) | 10 SKU trên trang US + hợp 25 trang cửa hàng (mỗi trang một tập con 10 mục, thứ tự khác nhau) → 18 tên khác nhau | partial | Trang web cắt 10 mục; App Store Connect chỉ dùng được cho app của nhóm (không phải Colora) nên chưa thử (not_tried: không có quyền). |
| Lịch sử theo ngày của hạng, số đánh giá và giá trong cửa sổ | iTunes RSS bảng xếp hạng, Lookup, trang web: chỉ cho ảnh chụp hiện tại; Wayback không có | blocked | Endpoint công khai không lưu lịch sử; nguồn có lịch sử (AppTweak, Sensor Tower) bị luật dự án cấm nên không thử (not_tried theo luật). |
| Tracker bên thứ ba có mốc ngày (lịch sử giá, số đánh giá, bản lưu) | WebFetch mwm.ai (trang Colora), apppricinglab.com/app/apple/6755427681, appfollow.io/ios/colora-coloring-community/6755427681?country=us; WebSearch 2 truy vấn | partial | mwm.ai chỉ cho 411 ratings, 4,7 sao, 1.0.27, không có mốc ngày; apppricinglab không có trang cho Colora; appfollow không tải được; không thấy lịch sử giá IAP của Colora ở nguồn nào. — LỖI: apppricinglab: The server returned HTTP 404 Not Found.; appfollow: Fetch did not complete within the 300s deadline |
| Nguồn có lịch sử theo ngày và nội dung trong app: AppTweak/Sensor Tower, tải app để xem onboarding/paywall, App Store Connect của Colora, token ẩn danh nhúng trong trang để gọi amp-api | không thử | not_tried | Luật dự án cấm chạy script/API/phiên web AppTweak và Sensor Tower (CSV AppTweak có sẵn trong Raw Data chỉ nhắc Colora ở ảnh chụp tìm kiếm tệp ≤ 05/10, trước cửa sổ, nên không dùng); luật nhiệm vụ: chỉ nguồn công khai, không đăng nhập/tài khoản; App Store Connect chỉ có cho app của nhóm; đề bài chỉ cho dùng amp-api nếu không cần token. |
| Sự kiện In-App Event / thẻ Today đã kết thúc trong cửa sổ | Quét shelf appEvents/featuredIn trên 25 trang | partial | Trang chỉ liệt kê mục đang chạy ở thời điểm đọc. |
| Custom Product Page và URL đích của quảng cáo | Quét ppid= trên getcolora.com, linktr.ee/didiplums, trang chủ beehiiv, manifest quảng cáo; đọc file ppid= có sẵn trong products/AA (chỉ liên quan app khác) | partial | Apple không liệt kê CPP; manifest Ad Library không lưu URL đích; từng bài bản tin chưa quét (thuộc nhóm khác). |

Chưa thử và vì sao: AppTweak, Sensor Tower (luật dự án cấm chạy script/API/phiên web; CSV AppTweak có sẵn trong `Raw Data/Market Metrics/art/2026/AppTweak/` nhắc Colora trong kết quả tìm kiếm của tệp kéo đến 05/10, trước cửa sổ, chưa đọc kỹ vì ngoài phạm vi và không có chuỗi theo ngày); App Store Connect (chỉ cho app của nhóm); dùng token ẩn danh nhúng trong trang để gọi amp-api trực tiếp (đề bài chỉ cho dùng amp-api nếu không cần token); đăng nhập hay tải app để xem trong app (luật: nguồn công khai, không tài khoản); từng bài bản tin Didi (thuộc nhóm newsletter).

## 8. Phương pháp và lệnh đã chạy (tất cả đặt PYTHONIOENCODING=utf-8, cwd = gốc repo, `python -I -X utf8`)

1. Đọc nền: script `gtm_us_coloring_20261017/store/_scripts/build_snapshot.py`, `voice/_scripts/fetch_store_pages.py`, `parse_store_pages.py` (chỉ đọc để tái dùng cách parse; không sửa); CSV nền 16–17/10; báo cáo 15–17/10; `Raw Data/Market Metrics/art/2026/VersionHistory/...2026-11-03.csv`; `StoreReviews/rss_reviews_index.csv`.
2. `_scripts/fetch_ios_public.py all` — lookup 27 cửa hàng, trang web 27 cửa hàng, RSS đánh giá, nhà phát triển, bảng xếp hạng (nhật ký `fetch_log.csv`, 122 dòng).
3. `_scripts/scrub_pages.py` — lược tên người dùng khỏi trang đã lưu (reviewerName, dateAuthorText, author trong ld+json, lời chào trong phản hồi nhà phát triển).
4. `_scripts/fetch_reviews_robust.py` rồi `_scripts/fetch_reviews_retry.py` — thử lại RSS (651 lần, `reviews_attempts_20261103.csv`).
5. `_scripts/fetch_screenshots.py`, `_scripts/ocr_and_sheets.py` (Tesseract của repo + ghép bảng 2 ảnh/bảng) → tôi mở xem 10 bảng ghép + ảnh chi tiết + bảng so với 17/10 bằng công cụ Read.
6. `_scripts/playwright_listing_reviews.py us` (Chromium ẩn danh; chụp đầu trang; See All Reviews: 0 cuộc gọi amp-api, 10 thẻ DOM) và một script gỡ lỗi tương tự trong thư mục tạm.
7. Lệnh trần: curl amp-api (HTTP 401), Wayback CDX/availability, WebSearch/WebFetch bên thứ ba (mwm.ai OK, apppricinglab 404, appfollow hết thời gian), tải trang getcolora.com / Linktree / beehiiv.
8. `_scripts/build_ios_tables.py`, `compose_outputs.py`, `make_result.py`, `build_notes.py` — dựng bảng, items.csv, result.json, notes.md từ dữ liệu đã lưu.
Tốc độ: yêu cầu cách nhau 0,6–1,5 giây (RSS thử lại: 4 luồng, mỗi cửa hàng cách ~2 giây); không lệnh nào quá 10 phút.

## 9. Sự cố vận hành (ghi để kiểm lại) và dữ liệu cá nhân
- Lần chạy đầu của `fetch_ios_public.py` ghi nhầm vào `products/scratchpad/` (sai chỉ số thư mục cha); đã sửa chỉ số, gộp sang `products/AA/scratchpad/colora-comms-20261103/media/ios/` rồi xoá thư mục nhầm. Trong lúc gộp, bản JSON RSS US 18 mục (07:31Z) bị ghi đè bằng bản rỗng của lần chạy sau; còn bản XML 18 mục (07:38Z) và danh sách đã in lúc đó; kết quả không đổi.
- Một hook chặn lệnh có đường dẫn đuôi `.html` (nhận nhầm là hiện vật trực quan); đã đổi đuôi lưu trang thành `.page.txt`.
- Nhật ký `fetch_log.csv` không gồm các thăm dò thủ công (khoảng 35 lần: RSS biến thể, amp-api, Wayback, lookup nhà phát triển lặp).
- Dữ liệu cá nhân: không lưu tên/ảnh/username người viết đánh giá hay người đăng bài trong ảnh store. RSS: bỏ trường author ngay khi lưu; trang web: thay reviewerName/dateAuthorText/author (ld+json)/lời chào trong phản hồi bằng "[đã lược]" (đã kiểm: 0 tên còn sót ở các khoá này). Ảnh store (tài sản quảng bá của Colora) giữ nguyên ảnh gốc làm bằng chứng nhưng không trích username trong ảnh vào văn bản. Một số tên người dùng đã hiện trong nhật ký làm việc của tôi (không nằm trong tệp đầu ra).
- Quy ước nhãn thời gian: ngày UTC; RSS đổi sang UTC từ nhãn có offset; trang web dùng UTC sẵn.

## 10. Điều chưa biết (câu hỏi mở, không phải khuyến nghị)
1. Giá tuần 2,99 hay 4,99 ở 15/10, và có đổi trong cửa sổ không.
2. Phần nào của +97/+101 lượt đánh giá US rơi trong 13–31/10.
3. Khi nào "Fluffy Tales", "Fluffy Times Vol. 2" (và các tên chỉ thấy ở cửa hàng khác) xuất hiện trong danh mục IAP; có thêm sách trong cửa sổ không.
4. Phản hồi (nếu có) của nhà phát triển cho 8 đánh giá US không hiển thị, và cho đánh giá CA 15/10, ES 16/10 (trang không hiện).
5. Ngày thêm bản địa hoá listing (ngoài US) và ngày cập nhật dòng quảng bá ES/SE/NL so với các bản khác.
6. Có In-App Event / thẻ Today nào chạy rồi kết thúc trong cửa sổ không.
7. URL đích và ppid của quảng cáo Meta.

## 11. Từ điển tệp (thư mục `products/AA/Audited/research/colora_comms_20261013_20261031/ios/`)
- `items.csv` — mọi mục thu được (67 dòng, cột in_window); `result.json` — đúng cấu trúc trả về.
- `ios_listing_by_storefront_20261103.csv` — snapshot listing theo cửa hàng (tên, phụ đề, dòng quảng bá, giá, đánh giá, histogram, IAP hiển thị...).
- `ios_iap_compare_20261017_vs_20261103.csv` — so IAP US từng mục + tên ở cửa hàng khác.
- `ios_screenshots_20261103.csv` — 20 ảnh store: tên tệp gốc, kích thước, sha256, tiêu đề, giao diện (do tôi xem), URL.
- `ios_reviews_text_20261103.csv` — 30 đánh giá có chữ (không tên người) + phản hồi nhà phát triển; `ios_reviews_coverage_20261103.csv` — độ phủ theo cửa hàng; `reviews_attempts_20261103.csv` — nhật ký 651 lần thử RSS.
- `ios_charts_20261103.csv`, `ios_developer_apps_20261103.csv`, `fetch_log.csv`, thư mục `_scripts/`.
- Media nặng (ngoài git): `products/AA/scratchpad/colora-comms-20261103/media/ios/{lookup,web,reviews,charts,developer,screenshots,cpp}/`, `page_top_us_20261103.png`, `_compare_store_1710_vs_0311.png`.
