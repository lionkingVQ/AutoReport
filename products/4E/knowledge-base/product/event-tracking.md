# Product — Event Tracking của 4English (4E)

> **Loại:** Product | **Cập nhật:** 04/11/2026 | **Nguồn:** Google Sheet "4E. Event + User Properties GA4" của đội sản phẩm (13 tab, đọc ngày 04/11/2026, sửa lần cuối 04/11/2026 11:26, phiên bản 1122) đối chiếu với GA4 thật `analytics_542106971` (28/10–03/11/2026).
> Đọc khi: dựng/kiểm phễu GA4 của 4E, cần biết một `event_name` hay tham số nghĩa là gì. **Sheet cập nhật liên tục — mỗi lần làm báo cáo phải đọc lại bằng `python scripts/event_tracking_check.py --product 4E`** (Leader MKT chốt 04/11/2026).

---

## Nguồn và bản lưu

| Thứ | Ở đâu |
|---|---|
| Sheet gốc (đội sản phẩm cập nhật) | https://docs.google.com/spreadsheets/d/10t9B5NAU4peUMSNU0ixtE1WKEpNqwVm8eSEuq_Jczx4 (tab `event` là gid 648635838) |
| Bản chụp mọi tab (mỗi tab một CSV, tạo mỗi khi sheet đổi) | `products/4E/product-info/event-tracking/sheet-snapshot-<ngày>-v<phiên bản>/` |
| Công cụ đọc lại + so thay đổi | `scripts/event_tracking_check.py`, khai báo ở `config/event_tracking_sources.json` |

Sheet là bản **khai**; khi sheet và dữ liệu lệch nhau thì **dữ liệu GA4 là cái app đang thật sự gửi** (vd `home_tour_*`, `home_invite_*` ghi "chưa implement" trong sheet nhưng đã bắn trên GA4 từ 28–29/10).

## Luật đọc số (từ sheet, đã kiểm trên GA4)

- **`purchase` = đơn chuyển khoản, không phải đơn IAP.** Sheet (ghi chú 28/10/2026): trước đó `purchase` do máy chủ gửi qua Measurement Protocol, chỉ cho đơn chuyển khoản ACB, mã thiết bị giả từ userId; sau đó app gửi (Web, Android; iOS máy chủ vẫn gửi) với `payment_type = bank_transfer`. Trên GA4: từ 30/10 mọi `purchase` đều mang `payment_type = bank_transfer`; trước 29/10 không có tham số này. **Định nghĩa đổi nguồn phát trong 28–30/10 nên so sánh qua mốc này có thể lệch.**
- **`in_app_purchase` = đơn IAP App Store/Google Play** do Firebase tự thu. Sheet: IAP **không** bắn `purchase` (bắn thêm là đếm doanh thu hai lần). Hai loại đơn **tách rời**, cộng lại là tổng đơn.
- **`entry_source` (khai 03/11/2026, chưa thấy trên GA4 tới 03/11):** điểm chạm gốc nơi user bấm mở paywall (`home`, `account`, `news_article`, …, `popup:<popup_id>`, `noti:<noti_type>`, `deeplink`, `unknown`), gửi cùng `purchase` và cùng popup mua thành công (`popup_show`/`popup_click` với `popup_id = success_buy`, cả IAP lẫn chuyển khoản). Nhờ đó đo được đơn mua theo điểm chạm khi bản app mới phát hành (iOS KB-21259, Android KB-21262; spec `dev-handover/PAYWALL_ENTRY_SOURCE_PURCHASE_20261103.md` của đội sản phẩm). Báo cáo paywall hằng ngày tự hiện bảng "Đơn mua theo điểm chạm gốc" khi có dữ liệu.
- **Popup:** `popup_show`/`popup_click`/`popup_dismiss` với `popup_type` = `lock` (khoá tính năng đòi Pro/Master) · `sale` (flash sale/event) · `campaign` (popup ảnh + deeplink từ admin) · `purchase` (mua thành công) · `system`; `popup_id` là mã popup hoặc mã chiến dịch.
- **Điểm chạm vào paywall trong báo cáo hằng ngày** = tham số `entry_source` mà sheet khai trên `screen_view` của `paywall_master`/`paywall_pro` (Leader MKT - AnhDH chốt 12/11/2026: điểm chạm lấy theo file event), chỉ app iOS + Android. Đo trên GA4: app bắt đầu gửi 05–06/11/2026; từ 07/11 phủ 95–98% người vào paywall (phần còn lại là bản app cũ). Báo cáo kỳ 7 ngày (`paywall_period.py`) vẫn dùng màn đứng ngay trước paywall (`firebase_previous_screen`). Từ 13/11/2026 bảng chính gom theo màn tính năng (Leader MKT - AnhDH yêu cầu): popup:<mã> quy về màn đang hiện popup qua tham số `source` của `popup_show` (đối chiếu GA4 11/11: gần như mọi lượt vào paywall từ popup đều tìm được màn); nhóm màn khai ở `config/paywall_touchpoints.json` → `entry_source.feature_groups`.
- **Event mới trên Home từ 28–29/10/2026:** `home_tour_*` (tour giới thiệu, chạy một lần mỗi thiết bị) và `home_invite_*` (bubble mời thử mode, phiên 2–6); `live_activity_*` (iOS 16.1+) từ 29–30/10. Chúng đổi hành vi ở Trang chủ nên có thể lẫn vào đỉnh/đáy của điểm chạm Trang chủ.
- **Ngừng bắn 04/11/2026:** màn onboarding `onb_intro` (không còn đường mở); `onb_lfo`/`onb_level`/`onb_goal`/`onb_topic_follow` ngừng trên iOS bản onboarding chat (thay bằng `onb_question_view`/`onb_answer` với `step_index`), Android và luồng iOS cũ vẫn bắn.

## Đối chiếu với Power BI (đã kiểm tháng 10/2026, VN)

Leader MKT xác nhận 03/11/2026 rằng `purchase` là số đơn chuyển khoản (Web, Transfer). `purchase` 551 so với 660 đơn Web trong Power BI (tương quan theo ngày 0,86); `in_app_purchase` 182 so với 264 đơn iOS + Android (0,76 iOS, 0,86 Android). GA4 ghi thấp hơn Power BI nhưng cùng xu hướng, không phải chỉ một phần ba.

- Đối chiếu đơn iOS/Android với Power BI dùng `in_app_purchase`; đối chiếu đơn Web/chuyển khoản dùng `purchase`. Không gộp `purchase` vào phân tích đơn iOS (lần 31/10, đọc `purchase` iOS 29 như đơn iOS làm nghi nhầm Power BI thiếu số; thực ra là đơn chuyển khoản của người dùng iOS).
- Báo cáo paywall hằng ngày dùng "Tổng đơn = chuyển khoản + IAP" cho tỉ lệ phễu theo nền tảng của thiết bị; đó là khẩu độ phễu, không phải đối chiếu Power BI.

## Cách kiểm lại

```bash
python scripts/event_tracking_check.py --product 4E            # đọc, lưu bản chụp nếu sheet đổi, in event liên quan phễu thay đổi
python scripts/event_tracking_check.py --product 4E --no-save  # chỉ đọc và so
```
