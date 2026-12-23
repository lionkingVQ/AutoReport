# Sản phẩm — Hệ thống thông báo & nhắc học

> **Trạng thái:** 🟡 ĐIỀN MỘT PHẦN — loại thông báo, hiệu quả đo được và khả năng của kênh push; chưa có tài liệu cấu hình bên app (trần số lần mỗi ngày, khung giờ im lặng, điều kiện kích hoạt)
> **Cập nhật:** 28/10/2026  | **Nguồn:** GA4 BigQuery `artasy-68fd4.analytics_479360879` (file trích `products/AA/Raw Data/GA4/adhoc/ga4_notification_daily_*` và `ga4_community_sources_daily_*`, đã đọc lại ngày 28/10/2026), `scripts/fcm_send.py`, `config/credentials-registry.md`, ghi chú phiên 02/10 và 27/10/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> Loại thông báo đang chạy, hiệu quả đo được, điều chưa đo được và khả năng của kênh push. Đọc trước khi hứa điều gì với người dùng qua thông báo. Cụm "theo ghi chú phiên dd/mm/yyyy" nghĩa là số lấy từ ghi chú của phiên phân tích ngày đó, chưa kiểm lại bằng file trong repo.

---

## Các loại thông báo

| Loại | Kích hoạt khi | Tần suất trần | Ghi chú |
|---|---|---|---|
| Nhắc tự động (push, không có tên tin) | Suy từ thời điểm nhận: ≈35% lượt nhận đến khoảng 24 giờ và ≈23% khoảng 72 giờ kể từ lần mở app gần nhất (ghi chú phiên 02/10/2026; chưa thấy cấu hình bên gửi) | Chưa có tài liệu | Chỉ Android đo được lượt nhận: ≈32 lượt/ngày (05/2026), ≈307 (06), ≈279 (07), ≈308 (08), ≈345 (09/2026). Toàn bộ 10.358 lượt nhận Android của 09/2026 thuộc nhóm này. Không có tên tin nên không tách được theo từng tin |
| Tin quảng bá gửi từ Firebase | Theo lịch; mỗi đợt 13 phân khúc nước (`WW`, `US`, `GB`, `DE`, `FR`, `ES`, `IT`, `MX`, `PL`, `RU`, `SA`, `ID`, `VN`); tên tin `<mã nước> <chủ đề> <ngày.tháng>` | Chưa có tài liệu | Chủ đề: Update_Challenge, Update_Feature, Update_BST, Sale, Featured_Artist(s), Daily_Motivation, Emotional_check_in. Số đợt lớn mỗi tháng: 05/2026 7 · 06 6 · 07 2 · 08 1 · 09 0. Nội dung chữ của tin không có trên đĩa, chỉ có tên chủ đề |
| Thông báo trong app (feed cộng đồng) | Có tương tác trên bài của user: thích, bình luận, trả lời (ghi chú phiên 02/10/2026) | Chưa có tài liệu | Màn danh sách: `community_noti_scr_view`, `community_noti_click`. Bảng `notification` của DB admin có 52.578 dòng (02/10/2026, xem [admin-db.md](../data-notes/admin-db.md)) |

## Quy tắc chống làm phiền

- Trần số thông báo mỗi ngày: chưa có tài liệu. Đề xuất chưa chốt: khoảng 1 push mỗi ngày mỗi user, gộp cả nhắc theo hành vi (Triggered) và tin theo lịch (Broadcast) — báo cáo định hướng noti 22/09/2026 (`products/AA/Reports/Social/all/2026/all_social_inapp_20260922_noti-direction-2logic_2026-09.md`, mục 0).
- Khung giờ im lặng: chưa có tài liệu. Đề xuất chưa chốt: 22:00–08:00 giờ máy (cùng báo cáo). Đo được (ghi chú phiên 02/10/2026, chưa kiểm lại): 34,2% lượt nhận tin quảng bá rơi vào khung này, 13,2% ở 03:00–04:00; nhắc tự động 24,8% và 2,3%.
- Ưu tiên khi trùng giờ: chưa có tài liệu. Đề xuất chưa chốt: nhắc theo hành vi thắng tin theo lịch (cùng báo cáo).

## Banner / popup trong app

Chưa có tài liệu cấu hình (vị trí, điều kiện hiển thị, cách tắt). Event đo: `home_banner_view` (`position` 1–4, `route`), `home_banner_click`, `popup_view`, `popup_interaction` — xem [event-tracking.md](event-tracking.md). Không thấy bảng cấu hình banner Home trong DB admin (ghi chú phiên 27/10/2026, chưa kiểm lại).

---

## Hiệu quả đo được

**Loại:** Observation | **Độ tin:** ✅ Verified (số đếm GA4: tính lại từ CSV ngày 28/10/2026) · 🟡 Likely (phép đo theo user, theo nước và từ DB admin: theo ghi chú phiên 02/10/2026, chưa kiểm lại) · ⚠️ Assumption (nguyên nhân của từng khác biệt)

Leader MKT - LuongTD hỏi ngày 02/10/2026 thông báo của AA có hiệu quả không trong hai tháng gần nhất. Câu trả lời lúc đó: hiệu quả đo được thấp và thiếu dữ liệu để đo kỹ hơn.

- **Tỉ lệ chạm (Android):** lượt mở thông báo ÷ lượt nhận = 1,14% (149/13.077, 03–31/08/2026) và 1,10% (114/10.358, 09/2026); 30,4% và 31,5% lượt nhận bị vuốt bỏ (`notification_dismiss`). iOS không có event nhận (`notification_receive` chỉ có trên Android) nên không tính được tỉ lệ chạm iOS; số lượt `notification_open` iOS là 184 (08) và 188 (09).
- **Theo loại tin quảng bá (Android, chạm ÷ nhận):** Update 0,41% (73/17.824, 6 đợt 05/2026) · Sale 31.5 0,24% (31/12.927) · Featured_Artist tháng 06 0,32% (66/20.850) · Featured_Artists 19.8 0,63% (26/4.145).
- **Cơ cấu tin quảng bá 05–08/2026** (68.816 lượt nhận Android; đã gộp các ngày lấy từ bảng intraday): Featured_Artist(s) 54,8% · Update 25,9% · Sale 18,8% · chủ đề thư giãn/cảm xúc (Daily_Motivation, Emotional_check_in: hai thử nghiệm, 149 và 142 lượt nhận) 0,4%. Chưa có mẫu để nói nội dung mang lợi ích cho user hiệu quả hơn các tin thông báo (Update, Sale).
- **Quay lại sau thông báo** (theo ghi chú phiên 02/10/2026): sau tin Featured_Artists 19.8 (gửi 19–20/08), 5,2% người nhận quay lại trong 24 giờ so với 4,9% và 5,3% của chính nhóm đó vào 7 và 14 ngày trước: không thấy lift; 44% người nhận không có phiên nào từ 01/08. Nhắc 24 giờ/72 giờ, so nhóm cho phép thông báo với nhóm không cho phép: lift quay lại không phát hiện được (Android +0,3 điểm, khoảng tin cậy −1,0…+1,4 ở 24 giờ và +0,7 điểm, −0,0…+1,3 ở 72 giờ; iOS −0,1 và +0,2). Lift quay lại trong 30 phút sau tin quảng bá nhỏ (+0,24 đến +0,72 điểm, 05–08/2026); lift 24 giờ không ổn định vì nhóm đối chứng yếu.
- **Cho phép nhận thông báo, user mới** (theo ghi chú phiên 02/10/2026): Android 48% → 57% số người trả lời từ 08 sang 09/2026 nhưng phẳng quanh 49% khi chuẩn hoá cơ cấu nước; phần tăng là đợt Indonesia (72% cho phép; 44% số người trả lời của 09). iOS ≈29–31% phẳng (Germany 14%, UK 25%, US 30%); máy tính bảng thấp hơn điện thoại; 86% user iOS mới là iPad. User mới cho phép thông báo có D1 cao hơn 4 điểm và quay lại bất kỳ ngày D1–D7 cao hơn 4–5 điểm so với nhóm không cho phép (đã chuẩn hoá nước × thiết bị); D7 chính xác không nhất quán, nên có thể là tự chọn, nhân quả chưa chứng minh. Đối chiếu theo lượt `noti_permission` (mọi user, kiểm 28/10): Android allow 55,8% (08) → 59,5% (09), iOS 33,5% → 33,6%.
- **Nhắc tự động so với tin quảng bá** (theo ghi chú phiên 02/10/2026): tỉ lệ chạm trong 24 giờ sau lúc nhận trên Android là 1,52% (nhắc tự động) so với 0,39% (tin quảng bá); ở nhóm user hoạt động ≤1 ngày 2,87% so với 0,96%; ở nhóm vắng trên 7 ngày 0,28% so với 0,32% (70% người nhận tin quảng bá là người vắng hoặc chưa thấy). Nhắc tự động đến vào giờ quen của từng user; tin quảng bá đặt 34,2% lượt nhận vào 22:00–08:00 giờ máy (13,2% ở 03:00–04:00) so với 24,8% (2,3%).
- **Lượt nhận Android tháng 09:** từ ≈290/ngày (01–19/09) lên 517–637/ngày (28–30/09) (kiểm 28/10). Theo ghi chú phiên 02/10: do đổi cơ cấu nước (Indonesia 42% lượt nhận, nền 8,5%; Hungary 10%), cùng kiểu nhắc 24 giờ/72 giờ, không phải chiến dịch thông báo mới; trùng thời điểm chiến dịch Google UAC Android Indonesia (xem [retention-and-activity.md](../insights/retention-and-activity.md)).
- **Feed trong app** (theo ghi chú phiên 02/10/2026, DB admin): 14,5 nghìn thông báo trong 08–09/2026 tới khoảng 750–1.080 người nhận mỗi tháng; khoảng 30% được đọc (thích 30%, bình luận/trả lời 49–64%). Từ 22/06/2026 câu chữ đổi từ ẩn danh ("Someone liked…") sang có tên người tương tác: tỉ lệ đọc 20,1% → 28,1% (01–21/06 so với 23/06–13/07; trước/sau, không ngẫu nhiên). GA4 (kiểm 28/10): lượt mở bài từ nguồn `notification` mỗi ngày 37,8 (05/2026) → 47,1 (09/2026), tỉ trọng 37% → 44% (`community_post_detail_view`). Thông báo push dẫn thẳng vào màn Community gần như không có: `community_scr_view` với nguồn `noti_open` chỉ 3 lượt từ 14/05 đến 01/10/2026, trên 73.936 lượt `community_scr_view`.
- **Trần tác động:** gấp đôi tỉ lệ chạm của nhóm nhắc tự động Android (1,1% → 2,2%) chỉ thêm ≈4 lượt mở mỗi ngày (≈345 lượt nhận/ngày ở 09/2026).
- **Bằng chứng:** `products/AA/Raw Data/GA4/adhoc/ga4_notification_daily_AA_2026-08-01_2026-10-01.csv` và `ga4_notification_daily_AA_2026-05-14_2026-10-01.csv` (SQL `scripts/sql/aa_notification_daily.sql`), `ga4_community_sources_daily_AA_2026-05-14_2026-10-01.csv` (SQL `aa_notification_feed_sources.sql`); phép đo theo user dùng `aa_notification_userlevel.sql` (đầu ra cấp user không lưu trong repo).

## Điều chưa đo được

**Loại:** Observation | **Độ tin:** ✅ Verified (kiểm 28/10/2026 trên file GA4 và danh mục bảng DB admin) · 🟡 Likely (phần BigQuery: theo ghi chú phiên 02/10/2026)

- **Số lượt gửi, số thiết bị nhận và số lượt mở theo từng tin:** báo cáo gửi/nhận của Firebase Cloud Messaging nằm trong console Firebase; BigQuery của AA chưa có bảng xuất FCM (ghi chú phiên 02/10/2026: chỉ có `analytics_479360879` và `data_analyst`); DB admin không có bảng log gửi push (danh mục bảng ở [admin-db.md](../data-notes/admin-db.md)).
- **Mã tin:** nhắc tự động không mang `message_name`/`message_id` ở lượt nhận, mở và bỏ qua, nên không tách được theo từng tin. Tin quảng bá gửi từ Firebase có `message_name` đến hết 08/2026 (lượt mở Android có tên: 28 trên 149 trong 08); 09/2026 không có đợt quảng bá nào.
- **Lượt nhận iOS:** không có event nhận; `notification_foreground` (thông báo đến khi app đang mở) có trên cả hai nền tảng.
- **Khoảng trống trong file trích:** không có các ngày 13/07–02/08/2026 (không có bảng GA4); 13–16/06 và 27–30/06 lấy từ `events_intraday_*`; 17–19/06 và 01–03/07 chỉ có một phần ngày (ghi chú phiên 02/10/2026). Update_Feature 21.7 và 30.7 gửi trong khoảng thiếu bảng nên không có số.

## Khả năng của kênh push (gửi và chạm thông báo)

**Loại:** Observation | **Độ tin:** ✅ Verified (script và quyền gửi: đọc `scripts/fcm_send.py` và `config/credentials-registry.md`) · 🟡 Likely (hành vi khi chạm thông báo và cấu hình bên app: theo ghi chú phiên 27/10/2026, chưa kiểm lại) · ⚠️ Assumption (mọi điều phụ thuộc code app chưa đọc)

- **Gửi được:** `python scripts/fcm_send.py --product AA ...`, project Firebase `artasy-68fd4`, dùng chung chìa GA4/BigQuery của AA. Quyền gửi đã cấp 05/10/2026: `--validate-only` trả HTTP 200 (ghi ở `config/credentials-registry.md`); chạy lại 27/10/2026 vẫn 200 theo ghi chú phiên. Script gửi tiêu đề, nội dung và cặp `--data key=value` tới một topic hoặc một thiết bị; chưa có ảnh hay cấu hình riêng cho iOS/Android, chưa gửi hàng loạt theo danh sách. Đội đã gửi push bằng Firebase Console (các tin có `message_name` ở mục trên).
- **Chạm thông báo mở gì:** app dùng cặp key-value trong payload để mở MÀN TRONG APP: Community (`community_source = noti_open`; kiểm 28/10: 3 lượt `community_scr_view` mang nguồn `noti_open` từ 14/05 đến 01/10/2026) và thử thách Halloween (`hlw25_challenge_source = noti_open`, theo ghi chú phiên 27/10).
- **Mở link ngoài app: chưa thấy dấu hiệu.** Theo ghi chú phiên 27/10/2026 (chưa kiểm lại): cột `notification.deep_link` của DB trống toàn bộ; Remote Config của `artasy-68fd4` có 0 tham số; banner Home không có bảng cấu hình trong DB. iOS không tự mở link từ thông báo, app phải có code xử lý; code mới ở bản 2.2.0 không giúp người dùng đang ở bản 2.1.x. Trước khi hứa "chạm thông báo để mở TestFlight" (hay mở bất kỳ link ngoài app), phải có xác nhận của đội dev app rằng app xử lý được link trong thông báo ở bản người dùng đang chạy.
- **Số mã thiết bị iOS có thể gửi** (DB admin tới 05/10/2026; theo ghi chú phiên 27/10, chưa kiểm lại): 99.751 mã `active`; theo tuổi mã ≤30 ngày 14.644 · 31–90 ngày 24.029 · 91–180 ngày 31.726 · 181–270 ngày 22.850 · trên 270 ngày 6.502. Mã `active` không phải số thiết bị còn dùng app: WAU iOS trong Power BI là ≈5.200 (`WAU1`, dòng `Total` × `iOS`, 17–18/10/2026).

## Ràng buộc khi viết nội dung thông báo

**Loại:** Observation | **Độ tin:** ✅ Verified (đọc lại các file trong repo ngày 28/10/2026)

- Giọng thương hiệu v1 ([brand-voice.md](../brand/brand-voice.md), 02/10/2026, giả thuyết làm việc) cấm câu nhấn thành tích/hoàn thành, câu dạy đời hoặc thúc giục, và cấm nhắm hay nhắc tới người dưới 18 tuổi (anti-persona AP2).
- Các mẫu EN trong báo cáo định hướng noti 22/09/2026 ("Your first page is done", "Look how far you've come", "Keep your cozy streak going?", "Finish it tonight?") đi ngược các điều trên. Chưa có quyết định hoà giải hai văn bản; ghi chú phiên 02/10/2026 mặc định theo giọng v1 cho tới khi Leader quyết.
