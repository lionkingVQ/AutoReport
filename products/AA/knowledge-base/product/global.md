# Product — Toàn cục

> **Cập nhật:** 28/10/2026 (bổ sung mục "12/10/2026 — Bản 2.1.6 thử quảng cáo trong app"; các mục còn lại giữ bản 20/10/2026) | **Nguồn:** Leader MKT - LuongTD (13/10 và 20/10/2026); báo cáo bán hàng App Store Connect (ASC Sales, kéo bổ sung 04–18/10/2026); Power BI BusMetrics (cơ cấu gói theo ngày); GA4 BigQuery (`ga4_ad_events_by_country_AA_2026-09-01_2026-10-13.csv`, mục quảng cáo trong app) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Thông tin nền về sản phẩm: nó là gì, bán thế nào, đã đổi gì. Skill đọc file này để không hỏi lại user những thứ vốn đã biết.

---

## Điền gì vào đây

## Thông tin sản phẩm

| Mục | Giá trị |
|---|---|
| Sản phẩm giải quyết việc gì cho người dùng | |
| Nền tảng đang phát hành | |
| Thị trường đang hoạt động | *(nguồn sự thật: `config/markets.json`)* |
| Quy mô người dùng | *(ghi kèm ngày đo và nguồn)* |

## Cơ chế bán

- **Loại doanh thu:** *(thuê bao / mua đứt / quảng cáo trong app / kết hợp)*
- **Kênh thanh toán từng thị trường:** *(qua store hay ngoài store — ảnh hưởng trực tiếp tới cách đọc số doanh thu)*
- **Bảng giá chi tiết:** [packages-pricing.md](packages-pricing.md)

## Thay đổi sản phẩm

Ghi theo thứ tự thời gian ngược. Mỗi dòng: **ngày · đổi gì · vì sao · ảnh hưởng đo được**. Đây là thứ giải thích phần lớn các cú gãy trên biểu đồ — thiếu nó thì mọi phân tích đều đoán mò.

| Ngày | Thay đổi | Vì sao | Ảnh hưởng đo được |
|---|---|---|---|
| 12/10/2026 | Phát hành bản 2.1.6 có thay đổi giao diện paywall: gói năm ưu đãi hiển thị khoảng $2,3 mỗi tháng thay vì giá đầy đủ $27,99 (theo Leader) | Leader MKT - LuongTD cho biết | US iOS: đơn mới trên 100 lượt tải mới 3,70 → 5,23 (12–18/10), cách chọn gói trong đơn mới không đổi; chưa đủ ý nghĩa thống kê (p ≈ 0,06–0,13). Chi tiết bên dưới |
| 12/10/2026 | Bản 2.1.6 thêm quảng cáo trong app, thử mô hình IAA ở thị trường tầng 2 và 3 (theo Leader) | Leader MKT - LuongTD xác nhận ngày 13/10/2026 | GA4 12–13/10: `ad_show` chỉ thấy ở một số nước (iOS: Indonesia và Vietnam; Android: 26 nước), 0 lượt ở US, Canada, UK trên iOS; chưa có số đo tác động lên chuyển đổi hay doanh thu. Chi tiết bên dưới |
| 09/10/2026 | Apple hạ mức chia của AA trên iOS từ 30% xuống 15% | Leader MKT - LuongTD cho biết AA đã thoả thuận được với Apple | Tiền Apple trả cho mỗi đơn × 1,214 (0,70 → 0,85 giá khách trả) trên cùng giá và cơ cấu gói; chiếm 77% (US iOS) đến 92% (mọi thị trường) mức tăng ARPPU từ 09/10. Chi tiết bên dưới |

---

## 09/10/2026 — Apple hạ mức chia từ 30% xuống 15%

**Loại:** Observation | **Độ tin:** ✅ Verified (ngày hiệu lực và độ lớn của bậc proceeds) · ⚠️ Assumption (điều khoản và tên chương trình: chỉ có lời Leader, Apple không ghi lý do)

Leader MKT - LuongTD cho biết ngày 09/10/2026 AA thoả thuận được với Apple mức chia chỉ còn 15%. Báo cáo bán hàng App Store Connect khớp với ngày này: tỷ lệ tiền Apple trả (`Developer Proceeds`) trên giá khách trả (`Customer Price`) của gói thuê bao US là 70% đến hết 08/10, đổi giữa ngày 09/10 và là 85% từ 10/10.

- **Bằng chứng (US, báo cáo Sales ASC, thuê bao `IAY`):** 19/09–08/10 có 205 đơn ở mức 70% và 2 đơn ở mức 85% (hai đơn gia hạn `artasy_sub_weekly`, ngày 19/09 và 26/09). Ngày 09/10 có 4 đơn ở 70% và 3 đơn ở 85%. Từ 10/10 đến 18/10 có 115 đơn, tất cả ở 85%. Ví dụ gói tuần `artasy_sub_weekly` US giá $4,99: Apple trả $3,50 mỗi đơn đến 08/10, $4,24 từ 09/10.
- **Cùng bậc ở thị trường khác:** tỷ lệ proceeds trên giá khách trả (trọng số theo đơn) tăng cùng hệ số khoảng 1,2: Anh 0,580 → 0,706, Việt Nam 0,716 → 0,857, Canada 0,700 → 0,850, Pháp 0,605 → 0,708. Android chưa kiểm.
- **Hệ quả cho số liệu:** cột `IAP Revenue` và `ARPPU` của Power BI là tiền Apple trả (đã trừ phần chia), nên mọi số iOS từ 09/10 cao hơn khoảng 21,4% trên cùng số đơn, cùng giá, cùng cơ cấu gói. Ngày 09/10 chỉ một phần số đơn ở mức mới. Số trước và sau 09/10 không so thẳng được nếu chưa tách bậc này. Ví dụ gói tuần US trong Power BI: 90.949 đ mỗi đơn (04/10) → 109.814 đ (11/10).
- **Phần ARPPU tăng do mức chia lại so với do cơ cấu gói** (không tính gói tuần 1W; nền 19–28/09; 12–18/10): US iOS ARPPU 353.217 → 459.001 đ (+105.784): mức chia lại +81.000 (77%), cơ cấu gói +24.041 (23%), còn lại +743 (1%). Mọi thị trường iOS và Android: 318.263 → 390.550 đ (+72.287): mức chia lại +66.552 (92%), cơ cấu gói +1.111 (2%), còn lại +4.624 (6%). Khoảng tin cậy 90% (lấy mẫu lại theo ngày) của phần mức chia lại ở US iOS: 77–85 nghìn đồng.
- **Yếu tố gây nhiễu đã loại:** giá giới thiệu `yearly_offer` của US là $27,99 ở cả nền và khoảng sau (đợt $36,99 nằm ngoài nền này); số đơn của Power BI khớp báo cáo ASC từng ngày (327 trên 327 đơn US iOS, 19/09–18/10).
- **Giới hạn:** khoảng sau chỉ 7–10 ngày; chia tách giữa mức chia lại, cơ cấu gói và phần còn lại phụ thuộc nền và cách gộp; tên chương trình Apple và hiệu lực lâu dài chưa có văn bản trong repo.

---

## 12/10/2026 — Bản 2.1.6 có thay đổi paywall

**Loại:** Observation | **Độ tin:** 🟡 Likely (ngày bản chạy: đo từ ASC, Leader xác nhận paywall mới nằm ở 2.1.6; nội dung paywall: chỉ có lời Leader; tác động lên đơn: chưa kiểm chứng)

Leader MKT - LuongTD cho biết bản 2.1.6, phát hành ngày 12/10/2026, có thay đổi giao diện paywall: gói năm ưu đãi hiển thị khoảng $2,3 mỗi tháng thay vì giá đầy đủ $27,99. Trước đó Leader nêu ngày 14/10 rồi đính chính về 12/10. Nội dung paywall chỉ có lời Leader, dữ liệu bán hàng không thấy được giao diện.

- **Phiên bản trong báo cáo ASC (US, lượt tải mới):** 2.1.5 đến hết 11/10; 12/10 có 89 trên 131 lượt tải là bản 2.1.6, 13/10 là 126 trên 126; từ 14/10 bản 2.1.7 thay 2.1.6 (122 trên 149 lượt tải ngày 14/10, tất cả từ 15/10). Từ 12/10 đến 18/10, 47 trên 52 đơn mới của US iOS mua trên bản 2.1.6 hoặc 2.1.7. Paywall mới nằm ở 2.1.6 (Leader xác nhận 20/10/2026), khớp ngày 12/10 trong ASC. Bản 2.1.7 thay 2.1.6 từ 14/10; nội dung 2.1.7 chưa ghi vào KB.
- **Đơn mới trên 100 lượt tải mới (US iOS, không tính gói tuần vì gói tuần không có đơn mới):**

| | 19–28/09 | 09–11/10 | 12–18/10 |
|---|--:|--:|--:|
| Đơn mới | 3,74 (53 trên 1.416 lượt tải) | 3,58 (17 trên 475) | 5,23 (52 trên 995) |
| Đơn mới `yearly_offer` | 2,47 | 2,32 | 3,42 |
| Đơn mới `monthly` | 1,27 | 1,26 | 1,71 |
| Tỷ trọng `yearly_offer` trong đơn mới | 66,0% | 64,7% | 65,4% |

  Lượt tải mới mỗi ngày gần như không đổi (142, 158, 142). So 12–18/10 với mức trước 12/10 gộp lại (3,70): đơn mới p ≈ 0,06, đơn mới `yearly_offer` p ≈ 0,13.
- **Tác động lên ARPPU (US iOS, không tính gói tuần):** ARPPU 353.217 → 415.687 (09–11/10) → 459.001 đ (12–18/10). Phần tăng thêm từ 12/10 (+43.314 đ) chia: mức chia lại +17.711, cơ cấu gói +16.843 (khoảng tin cậy 90% từ −31 nghìn đến +71 nghìn đồng, chưa phân biệt được với 0), còn lại +8.760. Nếu toàn bộ mức tăng số đơn mới là do paywall, ARPPU 12–18/10 sẽ khoảng 445.546 đ thay vì 459.001 đ (+13,5 nghìn đồng), thêm khoảng 2,2 đơn mới và 1,1 triệu đồng doanh thu mỗi ngày.
- **Yếu tố gây nhiễu chưa loại:** bản 2.1.6 còn chứa thử nghiệm quảng cáo trong app ở nhóm thị trường tầng 2/3 (Leader xác nhận 13/10/2026); GA4 ghi nhận không có quảng cáo hiển thị ở US, nên US ít bị ảnh hưởng hơn bản gộp. Mức chia 15% bắt đầu ba ngày trước (09/10) nên khoảng 09–11/10 chỉ làm nền mới cho phần tách. Chưa tách được paywall khỏi quảng cáo và biến động lượt tải theo ngày.
- **Giới hạn:** chỉ 7 ngày sau (52 đơn mới) và 3 ngày làm nền mới (17 đơn mới); chưa biết paywall mới áp riêng cho US hay mọi thị trường iOS.

---

## 12/10/2026 — Bản 2.1.6 thử quảng cáo trong app (IAA)

**Loại:** Observation | **Độ tin:** 🟡 Likely (danh sách nước và event: đọc từ GA4 hai ngày 12–13/10/2026, ngày 13/10 chỉ có bảng intraday, số nhỏ) · ⚠️ Assumption (mục đích thử mô hình IAA và phạm vi "tầng 2 và 3": chỉ có lời Leader, chưa thấy tài liệu cấu hình)

Leader MKT - LuongTD xác nhận ngày 13/10/2026: bản 2.1.6 thêm quảng cáo trong app, là phép thử mô hình IAA ở thị trường tầng 2 và 3. Theo App Store Connect (ghi chú của phiên phân tích ngày 13/10/2026, chưa kiểm lại bằng file trong repo), bản iOS 2.1.6 lên cửa hàng lúc 18:47 UTC ngày 12/10/2026 (01:47 ngày 13/10 giờ Việt Nam), phát hành ngay lúc được duyệt và không theo đợt; ghi chú phát hành công khai là câu đùa giống bản 2.1.5 nên không nói gì về thay đổi thật.

- **Event quảng cáo của bản 2.1.6:** `ad_show`, `ad_reward`, `ad_reward_earned`, `ad_countdown_remove_ads_click`, `ad_mid_picture_skipped` (bảng event ở [event-tracking.md](event-tracking.md)). Trước 2.1.6 chỉ có `ad_reward` (từ 14/05/2026) và 7 lượt `ad_show` thử trên iOS 2.1.4 ngày 24/09. Bản 2.2.0 trên TestFlight bắn `ad_show`, `ad_reward_earned` và `ad_countdown_remove_ads_click` sớm nhất ngày 06/10.
- **iOS 2.1.6:** `ad_show` chỉ ở Indonesia (31 lượt, 2 user) và Vietnam (14 lượt, 1 user), cả hai ngày 13/10. Cùng ngày: US có 102 user dùng bản 2.1.6, Canada 11, UK 6 và các nước khác (Italy 7, France 5, Germany 4, Mexico 4…) đều 0 lượt `ad_show`; Canada và UK mẫu nhỏ. Ngày 12/10 iOS 2.1.6 mới có 6 user (3 US, 3 Vietnam).
- **Android 2.1.6:** `ad_show` ở 26 nước trong 12–13/10 (223 lượt): Indonesia 120, Vietnam 32, Germany 8, Austria 7, US 7 (ngày 12/10, 2 user), Brazil 6, Hungary 5, Réunion 5, Tunisia 5; mỗi nước còn lại 1–3 lượt (Argentina, Egypt, India, Romania, Brunei, Italy, Jamaica, Moldova, Colombia, Philippines, UK, Liberia, Malaysia, Mexico, Poland, Senegal, Sri Lanka). Ngày 13/10 US Android có 16 user bản 2.1.6 và 0 lượt `ad_show`. Danh sách rộng hơn "tầng 2 và 3" và gồm cả Germany, Austria; GA4 không cho biết app chọn nước nào hiện quảng cáo.
- **Doanh thu quảng cáo:** GA4 không có event `ad_impression` hay event doanh thu quảng cáo (kiểm kê event tới 01/10 và danh sách `ad_*` tới 13/10), nên doanh thu quảng cáo phải lấy từ phía mạng quảng cáo.
- **Mô tả trên store:** mô tả en-GB, en-AU, en-CA đẩy ngày 25/09/2026 vào bản 2.1.6 có câu bản miễn phí "shows ads" (`products/AA/Finalized/aso/_briefs/ios-metadata_en-GB_2026-09-25.md` và hai file cùng tên cho en-AU, en-CA; log `products/AA/Finalized/aso/_logs/ios-version-2.1.6_en-GB_20260925.json`). Ở iOS ngày 13/10, GA4 chưa thấy `ad_show` ở UK và Canada (6 và 11 user).
- **Hệ quả hành động:** đo tác động IAA bằng cách so nước có quảng cáo với thị trường tier 1, chỉ từ 13/10/2026; GA4 đã trích tới 13/10 (intraday), chưa có cohort bản 2.1.6 đủ 7 ngày. Câu "GA4 ghi nhận không có quảng cáo hiển thị ở US" ở mục trên đúng với US iOS; US Android ngày 12/10 có 7 lượt từ 2 user.
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/ga4_ad_events_by_country_AA_2026-09-01_2026-10-13.csv` (registry `aa_ga4_ad_events_by_country`, SQL `scripts/sql/aa_ad_events_by_country.sql`), `ga4_ios_version_daily_AA_2026-08-14_2026-10-12.csv` (registry `aa_ga4_ios_version_daily`) và `ga4_event_inventory_AA_2025-01-01_2026-10-01.csv`.
