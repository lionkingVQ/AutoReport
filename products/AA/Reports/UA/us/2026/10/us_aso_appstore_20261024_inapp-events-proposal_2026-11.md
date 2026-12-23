# ĐỀ XUẤT IN-APP EVENT THÁNG 11/2026 — App Store US

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-24
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Workflow nghiên cứu 39 agent (9 agent bằng chứng · 3 góc sinh ý tưởng · 3 góc phản biện cho mỗi ứng viên · 1 critic độc lập); các số then chốt do Claude tái kiểm trực tiếp trên file (xem Note). Chưa qua The Evil.
**Period so sánh:** Không so kỳ. Số nền thẻ event: ASC Analytics 01/09/2026–22/10/2026. Lịch đối thủ: 25/10/2025–05/12/2025.
**Nguồn dữ liệu:** `product-info/asc-inapp-events/events.json` · `product-info/asc-inapp-events/analytics/event_engagement_AA_2026-09-01_2026-10-22.csv` · `Audited/research/gtm_us_coloring_20261017/seasonal/events_all_app_store.csv` · `Raw Data/AdminDB/AA_picture_catalog_20261002.csv` · `Raw Data/Business Metrics/2025/AA_busMetrics_US_iOS_Q4_2025.csv` · `Reports/UA/all/2026/09/all_aso_all_20260926_keyword-brandterm-competitor_2026-08_2026-09.md` · `Reports/Business/all/2026/09/all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md` · tài liệu Apple (đọc 24/10/2026, danh sách ở Phụ lục B)
**Scope:** Thẻ In-App Event trên App Store (iOS). Đích chính US (65,2% doanh thu 12 tháng 09/2025–08/2026), chữ en-US. Không gồm Google Play, giá/khuyến mãi, quảng cáo trả phí.

---

## 0. Chốt

- **Tình hình:** 5 event đề xuất: 3 event lõi (C4 Thanksgiving, C1, C2) và 2 dự phòng (C5, C3). Mỗi thẻ hiện nay chỉ có 110–237 Impression/ngày, nên đây là phép thử chi phí thấp, không phải đòn bẩy doanh thu.
- **Cần quyết (P1):** thẻ event có nằm trong luật "không đổi chữ/ảnh US nhìn thấy 19/10–15/11" của báo cáo ASO không? Mặc định tôi lấy **CÓ**, nên dùng Lịch B (US thấy thẻ từ 16/11). Lịch A (từ 05/11) chỉ dùng khi bạn xác nhận KHÔNG.
- **Cần quyết (P1):** Product xác nhận 1 dòng quyền dùng tranh làm ảnh quảng bá store và chỉ định người vẽ ≥4 tranh mới; thiếu thì cả 5 event dừng.
- **Rủi ro lớn nhất:** US iOS 27–28/11/2025 chỉ 48 và 55 User tổng, 0 đơn; AA không có đột biến lễ để dựa vào. Kết luận hợp lý nhất sau tháng 11 có thể là "không đo được".

---

## 1. Executive Summary

| Priority | Event (tên hiển thị) | Badge | Lịch B (mặc định) — UTC | Lịch A (nếu thẻ không bị khoá) — UTC | Điều kiện đi/dừng |
|:---:|---|---|---|---|---|
| P1 | **A Table of Small Things** (C4) | PREMIERE | publish T2 16/11 14:00 · start T5 19/11 14:00 · end T6 27/11 10:00 | publish T2 09/11 · start/end như B | ≥3 tranh MỚI; US only; thiếu thì bỏ, không đổi badge |
| P1 | **Everyday Gestures** (C2) | PREMIERE | publish T6 20/11 10:00 · start T2 23/11 10:00 · end CN 29/11 16:30 | publish T3 10/11 · start T5 12/11 10:00 · end T4 18/11 16:30 | ≥4 tranh vẽ MỚI trước cổng; thiếu thì dừng, không dùng tranh cũ |
| P2 | **Window Light Evenings** (C1) | SPECIAL_EVENT | publish = start T2 16/11 14:00 · end T2 23/11 10:00 | publish T5 05/11 14:00 · start T2 09/11 14:00 · end T4 18/11 14:00 | Rủi ro review: nội dung không mới. Chỉ chạy khi có ≥3 tranh mới (khi đó đổi sang PREMIERE) hoặc bạn chấp nhận rủi ro |
| P2 | **One New Scene for the Weekend** (C5) | PREMIERE | publish T2 23/11 14:00 · start T6 27/11 14:00 · end T3 01/12 05:00 | publish T2 16/11 · start/end như B | Đúng 1 trang MỚI thật + quyền; không có thì bỏ. Cắt đầu tiên khi thiếu công suất |
| P3 | **Three Ways to Color** (C3) | SPECIAL_EVENT | Thay C2 nếu C2 rớt cổng: 23/11 14:00 → 29/11 | publish = start T2 16/11 14:00 · end CN 22/11 14:00 | Product trả lời 3 câu về Color Peek trước T6 30/10; không trả lời thì rút |

Quy tắc lịch: tối đa 2 thẻ cùng ĐANG CHẠY; Lịch B có tối đa 3 thẻ cùng HIỆN (đã publish). Ở Lịch A, nếu C1, C2 và C3 cùng qua cổng thì có 3 thẻ chạy chung 16–18/11: khi đó rút end của C1 về T2 16/11 hoặc bỏ C3. Mọi giờ là UTC: 14:00Z = 09:00 ET (từ 01/11) = 21:00 Việt Nam.

---

## 2. Chi tiết từng event

### C4 — A Table of Small Things (hạng 1)

| Trường | Nội dung |
|---|---|
| Chữ en-US (ký tự) | Name `A Table of Small Things` (23/30) · Short `Quiet still lifes for the week of Thanksgiving` (46/50) · Long `A fresh set of still-life pages for Thanksgiving week.` (54/120) |
| Thị trường | Chỉ territory US (US chiếm 74–90% Impression event, 65,2% doanh thu). Apple chọn chữ theo ngôn ngữ thiết bị, không theo storefront |
| Cơ chế | Bộ tranh tĩnh vật bàn ăn ra cùng lúc: 3 tranh food có sẵn (1710040001 free làm trang đầu, 1710060001, 1710080001) + **≥3 tranh MỚI** (nên 5–6). Loại 8190040001 (có người) và 1920170001 (chữ biết ơn) |
| Ảnh | Event Card 1920x1080 + Details 1080x1920, không chữ/logo/viền; hero tông mận/đỏ gạch/vàng nghệ vivid; không người, trang phục hành hương/bản địa, gà tây hoạt hình; nến tối đa 1–2, không ly rượu. 3 phương án cho Leader chọn |
| Deep link | `https://artasy.net/co/<id collection do Product cấp>`; thử trên iPhone/iPad thật |
| Nộp review | Lịch B: an toàn T4 11/11, tối thiểu T7 14/11; Go/No-Go tranh mới T2 09/11. Lịch A: an toàn T4 04/11 |
| Cơ sở (T2) | 0/31 thẻ đối thủ bắt đầu 25/10–05/12/2025 có chữ autumn/fall/harvest/leaf/maple/woodland; chỉ 3 thẻ Thanksgiving, đều chung chung. Đây là dấu hiệu "ít xung đột", **không** chứng minh có cầu (T4) |

### C2 — Everyday Gestures (hạng 3 theo workflow, P1 vì nội dung mới thật)

| Trường | Nội dung |
|---|---|
| Chữ en-US | Name `Everyday Gestures` (17/30) · Short `New pages of warm, ordinary moments to color` (44/50) · Long `A new set of pages drawn from everyday gestures, ready to color at your own pace.` (81/120) |
| Cơ chế | Bộ tranh MỚI chỉ vẽ đồ vật, không người, không chữ đọc được: cốc nóng trên hàng rào (hero), ô treo cạnh cửa, mẩu ghi chú dán cửa sổ, khăn móc vắt ghế; mỗi tranh có file nguồn + 1 dòng nguồn gốc, không dùng AI. ≥1 tranh mở được không cần Premium. Không thưởng, không đăng bài, không xếp hạng |
| Ảnh | Hero 1 cảnh kín khung; nền tím đậm bão hoà + hồng nhấn theo bộ màu thương hiệu (art-director đo lại trên pixel) |
| Thị trường | Đề xuất bỏ DE khỏi territory (ngày tưởng niệm 15/11, 18/11, 22/11 — T4) |
| Nộp review | Lịch B: an toàn CN 15/11, tối thiểu T4 18/11; cổng "≥4 tranh mới" T2 09/11. Lịch A: an toàn T5 05/11, cổng T2 02/11 |
| Ghi chú | Mốc World Kindness Day 13/11 chỉ để nội bộ; chữ hướng ra ngoài không dùng kindness/be kind (dạy đời). Bản Community bị bỏ: 25,0% user trả lời tuổi chọn dưới 13 (10.666/42.730, `knowledge-base/data-notes/admin-db.md` dòng 32) |

### C1 — Window Light Evenings (P2, có rủi ro review)

| Trường | Nội dung |
|---|---|
| Chữ en-US | Name `Window Light Evenings` (21/30) · Short `Window light, warm corners, quiet rooms` (39/50) · Long `A collection of pages for November evenings: window light, warm corners and quiet rooms.` (88/120) |
| Cơ chế | Collection mới gom 9 tranh phòng/góc ấm đã có (catalog 02/10: 1810350001, 1810410001, 1810420001, 1810470001, 1810510001, 1710140001…, trang free đầu bộ 1990040001). Không cần tính năng mới |
| Rủi ro review (critic, T1 Apple) | Apple định nghĩa Special Event là "new content, features, or goods"; Premiere là "first-time availability". 9 tranh đã có trong app (4 tranh còn tag `new` đến 02/10) nên thẻ có thể bị coi là quảng bá chung. Cách xử lý: có ≥3 tranh MỚI giữ ẩn đến giờ start, khi đó đổi sang PREMIERE và dùng câu "New pages for November evenings: window light, warm corners and quiet rooms." (76 ký tự) |
| Ảnh | Hero 1 tranh tô gần đủ (≥55 vùng tô), kéo SVG từ Drive và tô bằng quy trình `aso-showcase/builders`; chỉ crop, không outpaint AI; Leader chọn 1 trong 3 hero (1810350001, 1810420001, 1810470001) khi đã xem hình thật |
| Nộp review | Lịch B: an toàn T4 11/11. Lịch A: an toàn T6 30/10 |

### C5 — One New Scene for the Weekend (P2, dự phòng)

Name `One New Scene for the Weekend` (29/30) · Short `A new scene to color, a little at a time` (40/50) · Long `One new scene to color a little at a time. Open it and stop whenever you like.` (78/120). Một trang MỚI lớn, nhiều lớp chiều sâu, không nhắc Black Friday/giảm giá. Điều kiện cứng: đúng 1 trang mới thật + 1 dòng quyền; không có thì bỏ. Kỳ vọng 400–800 Impression (T4), thường không đọc được kết quả. Nộp: Lịch B an toàn T4 18/11, tối thiểu T7 21/11.

### C3 — Three Ways to Color (P3, dự phòng)

Name `Three Ways to Color` (19/30) · Short `One page, three color versions to borrow from` (45/50) · Long `A new set of pages, each with three color versions to look at and borrow shades from.` (85/120). Dùng Color Peek (10,9% phiên tô bật Color Peek; 14,5% người tô iOS bấm icon, T2 GA4). Chủ đề chưa có trong 38 event cũ nhưng là event tính năng thứ 5 trong 12 tháng và chưa có bằng chứng nhu cầu. Product trả lời trước T6 30/10: tranh nào đủ 3 version + nguồn + quyền; Color Peek/ống hút có dùng được với người free không; 2.2.0 có đổi Color Peek không.

---

## 3. Lịch triển khai

| Tuần | Lịch B (mặc định) | Việc gắn kèm |
|---|---|---|
| 26/10–01/11 | Không thẻ nào chạy từ 29/10 16:30Z (event "Just me, mostly" hết) | T2 26/10: UA + Leader trả lời câu R7; Product cấp collection id, quyền, người vẽ |
| 02–08/11 | Chưa có thẻ mới (khoá US đến 15/11) | Nộp đề cử featuring cho C1 (hạn 02/11) và C4 (hạn 05/11); Design làm 3 phương án hero |
| 09–15/11 | Chưa có thẻ mới. T2 09/11 cổng Go/No-Go tranh mới (C2, C4, C1) | T4 11/11 **nộp C1 + C4**; T4 11/11 Veterans/Remembrance Day: không banner hay thông báo gắn event |
| 16–22/11 | T2 16/11 14:00Z **C1 start + publish; C4 publish** (thẻ hiện "bắt đầu 19/11"); T5 19/11 **C4 start**; T6 20/11 **C2 publish** | Nộp C2 trước CN 15/11; PPO ảnh iPad 16/11–07/12 chạy song song (chia ngẫu nhiên nên thẻ hiện cho cả hai nhánh); GB/DE không đẩy thông báo 15–18/11 |
| 23–29/11 | T2 23/11 10:00Z C1 hết và **C2 start** cùng giờ; **C5 publish**. T5 26/11 Thanksgiving. T6 27/11 10:00Z C4 hết, 14:00Z **C5 start** | T4 18/11 nộp C5; 27–30/11 không ra thẻ nào khác |
| 30/11–01/12 | T2 30/11 C5 chạy; C2 hết CN 29/11 16:30Z; T3 01/12 05:00Z C5 hết | Đọc kết quả khi đã qua ≥3 ngày vì số Apple chốt chậm |

Lịch A giữ nguyên mốc ở bảng mục 1 (C1 hiện từ 05/11, C2 từ 10/11, C4 từ 09/11, C3 và C5 từ 16/11). Lịch B do tôi dời từ Lịch A (T4), chưa qua vòng phản biện riêng; kiểm lại thứ trong tuần và số thẻ chạy cùng lúc trước khi nộp.

---

## 4. Đo lường

| Event (tên hiển thị / Page Title) | Ngày chạy | Impression | Impression/ngày | Page view | Nguồn |
|---|---|---:|---:|---:|---|
| Color Gen Z's Core Vol.2 / Gen Z pt.2 | 04–11/09 | 1.725 | 233 | 9 | MONTHLY 09/2026 |
| Color Cute Cat Moments / Meh-ow | 10–17/09 | 1.711 | 237 | không có dòng | MONTHLY 09/2026 |
| Cozy Pals & Petals / Petal Paws | 17–24/09 | 1.618 | 213 | 13 | MONTHLY 09/2026 |
| Cozy Me-Time Era / Just me, mostly | 29/09–29/10 (30,3 ngày) | 2.527 (30/09–22/10) | 110 | 16 | DAILY, đã loại trùng |

- Dòng DAILY của ASC lặp qua 2–3 instance (cửa sổ cuốn 3 ngày): cộng thô cho "Just me, mostly" ra 7.331 Impression (319/ngày), đây là số bị nhân đôi; số đúng khi lấy instance mới nhất của từng ngày là 2.527 (110/ngày).
- Impression US: 74,3% (MONTHLY) đến 90,2% (DAILY đã loại trùng); App Store search chiếm 4.546/5.130 Impression tháng 09. Không có dòng Get/Open/Tap; Page view chỉ 12 dòng giá trị 5–9 vì Apple ẩn ô dưới 5.
- Kỳ vọng thực tế (T4, ngoại suy): event 9 ngày 1.000–2.100 Impression; 6–7 ngày 700–1.700; 3,6 ngày 400–800. Chênh dưới 10–15% giữa hai event không đọc được.
- **Quy tắc kết luận đặt trước:** chỉ coi event có tác dụng khi ASC hiện ≥5 First-time Download từ event; dưới mức đó ghi "không đo được". Cần Extractor lập báo cáo App Store Downloads (Page Type = In-App event) và Impression tìm kiếm cấp app tháng 11 (file ASC cấp app hiện chỉ có tới 05/10).
- Trong app (GA4, `ga4_event_param_values_AA_2026-09-01_2026-09-30.csv`): đo `collection_scr_view` theo `collection_id` của bộ mới. Mốc 09/2026: 15.440 lượt cho 33 bộ; 5 bộ đầu 3.048/2.683/2.027/1.167/1.069 lượt. Banner Home vị trí 1–2 chiếm 95,0% của 339.699 lượt xem banner; nguồn vào collection chỉ có 4 giá trị, không có "event", nên không tách được thẻ khỏi banner. Ghi nhật ký ngày đặt banner.
- Không đặt chỉ tiêu tải hay doanh thu. Khi hai thẻ chạy chồng ngày (Lịch A: C1 và C2, 12–18/11) nên so cùng ngày, nhưng thứ tự hiển thị và banner làm nhiễu.

---

## 5. Rủi ro và điều kiện

| Priority | Điều kiện / rủi ro | Xử lý |
|:---:|---|---|
| P1 | Luật R7 của báo cáo ASO (§3.6): "không đổi chữ hoặc ảnh mà người dùng US nhìn thấy trong 19/10–15/11", vì người bấm quảng cáo Comp vào trang mặc định. Báo cáo thị trường (dòng 180) chỉ khoá Comp, paywall, giá. Thẻ event nằm trên trang sản phẩm mặc định | Dùng Lịch B cho đến khi có xác nhận; nếu muốn có số sớm, có thể chạy C1 ở GB/CA/AU từ 09/11 (Impression ngoài US chỉ 10–26%) |
| P1 | Quyền dùng tranh làm ảnh quảng bá store (Tầng 1) chưa có xác nhận trong repo (`product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md`) | Product ghi 1 dòng xác nhận; thiếu thì 5 event dừng |
| P1 | Công suất: roster không ghi Design và người vẽ AA; C2 + C4 cần ≥7 tranh mới | Ưu tiên C4, bỏ C2 nếu chỉ kịp một lô |
| P2 | Paywall: 1.396/1.426 tranh live trong catalog 02/10 là Premium (97,9%), trong khi cả 38 event cũ khai NO_COST_ASSOCIATED | Mỗi event có ≥1 tranh mở được; không ghi "free" trong chữ |
| P2 | Chữ và ảnh bị khoá khi đã duyệt (chỉ sửa được ngày giờ); sai chữ là phải tạo event mới | Brand-auditor Mode C cho chữ, art-director cho ảnh, xem hình thật trước khi nộp |
| P2 | Ba event cùng giọng ấm ("warm" ở C1 và C2, "quiet" ở C1 và C4) | Đổi một trong các chữ trước khi nộp; không dùng cozy, me-time, calm, free |
| P2 | Nhạy cảm theo ngày: Native American Heritage Month; 08/11 và 11/11 ở GB/CA/US/DE | C4 chỉ tĩnh vật; không banner/thông báo gắn event vào 08/11, 11/11; GB/DE không đẩy 15–18/11 |
| P3 | Chưa dùng đề cử featuring (Apple yêu cầu báo trước tối thiểu 2 tuần) | Nộp qua App Store Connect: C1 trước 02/11, C4 trước 05/11, C2 trước 09/11 (Lịch B) |
| P3 | Android: thẻ event chỉ có trên App Store; Android chiếm 5,8% doanh thu US iOS+Android 06–08/2026 | Không làm Google Play Promotional content trong đề xuất này; chưa kiểm AA có quyền dùng |

Đã loại: C6 "First Frost, Soft Wool" (cần 12 tranh mới trong 2 tuần, cùng hình cửa sổ với C1); bản Community của C2; mọi mốc tôn giáo/tưởng niệm/trẻ em (Día de Muertos, Diwali, Advent 29/11, Hanukkah, Martinstag, Children's Day, Guy Fawkes); thẻ gắn Black Friday/Cyber Monday; mở rộng ảnh bằng AI.

---

## 6. Việc 48 giờ tới và câu hỏi mở

| Ai | Việc | Hạn |
|---|---|---|
| Leader + UA (HuongLNQ) | Trả lời: thẻ event có nằm trong luật R7 không (chọn Lịch A hoặc B) | T3 27/10 |
| Product | Cấp collection + id; 1 dòng quyền Tầng 1; chỉ định người vẽ ≥4 tranh mới; trang free đầu mỗi bộ; banner Home có trỏ được vào collection không | T6 30/10 (C3: 3 câu về Color Peek) |
| Design | 3 phương án Event Card + Details Page cho C4 và C1 (Lịch B: nộp 11/11) | trước 09/11 |
| Leader | Chọn hero C1, C2, C4; chấp nhận territory US only cho C4 và bỏ DE khỏi C2 | khi có 3 phương án |
| Extractor | Báo cáo App Store Downloads (Page Type = In-App event) + Impression tìm kiếm cấp app tháng 11 | trước 16/11 |

Câu hỏi mở: (1) Apple có hiện thẻ đã publish nhưng chưa start cho người dùng không (các giả định lịch dựa vào nút nhắc); (2) event phải được duyệt trước khi đề cử featuring không; (3) thời gian duyệt thực tế quanh tháng 11.

---

## 7. Note

- **Quy trình:** 9 agent đọc song song (lịch sử event AA, hiệu suất event, đối thủ, lịch T11 có nguồn web, luật Apple, thương hiệu, nghiên cứu người dùng, mùa vụ AA, năng lực triển khai) → 3 góc sinh 15 ứng viên → gộp còn 6 → mỗi ứng viên qua 3 góc phản biện (brand/bản quyền, Apple/ngày tháng, hoài nghi tác động) và bản sửa → chọn top 5 → critic độc lập. Không ứng viên nào bị loại ở vòng sửa; C6 bị loại ở vòng chọn.
- **Claude tự kiểm lại trên file (24/10/2026):** 38 event, 30 PREMIERE (events.json); trùng dòng DAILY và số Impression/Page view đã loại trùng (event_engagement…csv); 31 thẻ đối thủ, 0 chữ mùa thu, 3 thẻ Thanksgiving (events_all_app_store.csv); US iOS 27–28/11/2025 User tổng 48 và 55, không có đơn (AA_busMetrics_US_iOS_Q4_2025.csv); catalog 1.396/1.426 Premium và các mã tranh nêu ở C1, C4 (AA_picture_catalog_20261002.csv); câu R7 (§3.6 báo cáo ASO) và dòng 180 báo cáo thị trường; dòng 32 admin-db.md.
- **Chưa kiểm:** hình thật của các tranh (chưa ai xem 9 tranh C1 và 3 tranh lõi C4); nguyên văn Apple (trang đọc qua WebFetch tóm tắt); AA có quyền Promotional content trên Play không; ngày BBC Children in Need và trang gốc Anti-Bullying Alliance (GB); điều kiện đề cử featuring; Lịch B chưa qua vòng phản biện riêng.
- **Nguồn đối thủ:** bản chụp Wayback đọc 17/10/2026 cho 12 app, là cận dưới; không dùng AppTweak/Sensor Tower. Nguồn Apple và lịch: Phụ lục B, C.

---

## Phụ lục A — Event AA đã chạy trong mùa Q4/2025 (để tránh lặp)

| Event | Badge | Ngày (UTC) | Số ngày |
|---|---|---|---:|
| Scorpio Art Drop | PREMIERE | 06–22/11/2025 | 16,5 |
| Meet new Brushes | MAJOR_UPDATE | 17–30/11/2025 | 13,4 |
| Meet the City Duo (judynick) | PREMIERE | 08–21/12/2025 | 13,3 |
| Merry Little Pals | PREMIERE | 14–31/12/2025 | 17,3 |
| Christmas Color Challenge | SPECIAL_EVENT | 17–31/12/2025 | 14,2 |
| Pro Stylus Update | MAJOR_UPDATE | 23/12/2025–06/01/2026 | 14,2 |
| Art Step Collection | PREMIERE | 30/12/2025–12/01/2026 | 13,6 |

Từ 27/02/2026, thời lượng trung vị còn 6,4 ngày (13 event đầu: 14,2 ngày); 24/38 event chỉ có chữ en-US; 37/38 publish đúng giờ start (chỉ The Dark Academy báo trước 3,5 ngày).

## Phụ lục B — Luật Apple đã xác minh (tóm tắt)

| Chủ đề | Nội dung | Nguồn |
|---|---|---|
| Ký tự | Name ≤30 (Title Case), Short ≤50, Long ≤120; Reference Name ≤64 | developer.apple.com/help/app-store-connect/offer-in-app-events |
| Thời lượng và báo trước | 15 phút đến 31 ngày; publish tối đa 14 ngày trước start; có nút nhắc khi publish trước start | cùng nguồn |
| Số event | Tối đa 15 approved/app, 10 published cùng lúc, 50 draft (tài liệu cũ ghi 10 approved + 5 published: mâu thuẫn, dùng bản hiện hành) | cùng nguồn |
| Ảnh | Card 16:9 từ 1920x1080; Details 9:16 từ 1080x1920; tối đa 500 MB/file | in-app-event reference |
| Đã duyệt | Chỉ sửa được ngày giờ; chữ, ảnh, deep link bị khoá | cùng nguồn |
| Nội dung | Không giá, không CTA, không ALL CAPS, không claim không kiểm chứng; event phải có thật trong app (2.3.13); không phù hợp: khuyến mãi giá không kèm nội dung mới, quảng bá app chung chung | app-store/in-app-events; App Review Guidelines |
| Review | Thường trong 24 giờ; 90% dưới 48 giờ (số chung App Review, không riêng event) | Tech Talk 110347; App Review |
| Featuring | Báo trước tối thiểu 2 tuần | developer.apple.com/app-store/getting-featured |

## Phụ lục C — Lịch tháng 11/2026 đã lọc theo brand safety

| Ngày | Mốc | Cờ |
|---|---|---|
| 01/11 (CN) | Lùi giờ US/CA | ok |
| 03/11 (T3) | Election Day US | tránh |
| 11/11 (T4) | Veterans Day (US) · Remembrance Day (CA) · Singles' Day (VN/PH) | cẩn thận |
| 13/11 (T6) | World Kindness Day | ok (chỉ nội bộ) |
| 15/11 (CN) | America Recycles Day | ok |
| 17–18/11 | Mưa sao băng Leonids | ok |
| 22/11 (CN) | Mặt Trời vào cung Sagittarius | cẩn thận |
| 24/11 (T3) | Trăng tròn (Beaver Moon) | ok |
| 26/11 (T5) | Thanksgiving US | cẩn thận (Native American Heritage Month) |
| 27/11 (T6) · 30/11 (T2) | Black Friday · Cyber Monday | ok (không làm event giá) |
| 29/11 (CN) | Advent bắt đầu | tránh |
