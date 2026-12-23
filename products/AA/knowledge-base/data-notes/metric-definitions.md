# Metric Definitions — Ý nghĩa từng cột trong sổ chỉ số kinh doanh

> **Cập nhật:** 28/10/2026 | **Nguồn:** Leader MKT - LuongTD (định nghĩa chốt 05/10/2026); báo cáo App Store Connect Subscriber, Subscription Event và Play Sales GCS của AA
> Định nghĩa CHÍNH XÁC từng cột. Đọc file này TRƯỚC mọi phân tích liên quan tới người dùng và lượt cài — hiểu sai một cột là sai toàn bộ kết luận phía sau.

---

## Điền gì vào đây

Với mỗi cột trong sổ chỉ số, ghi bốn thứ: **tên cột · đo cái gì · KHÔNG phải cái gì · kiểm chéo bằng nguồn nào**. Cột thứ ba quan trọng nhất — phần lớn lỗi phân tích đến từ việc đoán ý nghĩa một cột theo tên của nó.

| Cột | Đo cái gì | KHÔNG phải | Kiểm chéo bằng |
|---|---|---|---|
| `Tỉ lệ renew` (cách gọi của Leader MKT, chốt 05/10/2026; không phải cột của sổ chỉ số nào) | Trong số người mua gói lần đầu (một lứa theo tháng), tỉ lệ người trả lần thứ hai cho cùng gói. Mẫu số: người có lần trả đầu trong tháng của lứa, đủ thời gian để lần hai xảy ra, lứa bắt đầu cách ngày đầu của dữ liệu ít nhất một tháng, bỏ dòng hoàn tiền. Tử số: người trong mẫu số có lần trả thứ hai cùng gói. | Không phải đơn gia hạn chia tổng đơn trong kỳ (measure `Renewal Rate` của Power BI: 13% đến 70% trong 01–09/2026, tăng theo số người tích luỹ chứ không theo giữ chân; Leader MKT bác bảng này ngày 05/10/2026; theo ghi chú phiên 05/10, chưa kiểm lại). Không phải tỉ lệ theo đơn (đơn gói tháng có đơn kế tiếp trong 20–45 ngày: iOS 55,6%, cao hơn vì người trả nhiều lần giữ chân tốt hơn người mới). | iOS: ASC `subscriber` (`Subscriber ID`, `Event Date`). Android: Play Sales GCS (`Order Number` có hậu tố `..0` là lần gia hạn đầu). Chéo: ASC `subscription_event` (52% người mua gói tháng tắt tự gia hạn trong tháng đầu). Không lấy DB admin `purchase` làm số chính vì ghi gia hạn iOS thiếu khoảng một nửa. Số hiện hành: gói tháng iOS 43% (n = 251), xem `insights/subscription-renewal-cancel.md`. |

## Bốn câu hỏi phải trả lời được trước khi dùng bất kỳ cột nào

1. **Đây là sự kiện hay là trạng thái?** Lượt cài trong kỳ (sự kiện) khác hoàn toàn số người đang hoạt động (trạng thái). Hai thứ này hay dùng chung một cái tên.
2. **Cộng được không?** Cột dạng sự kiện thì cộng theo ngày ra tổng kỳ. Cột dạng trạng thái thì không — cộng vào là ra số vô nghĩa.
3. **Có chồng lấn với cột khác không?** Hai cột có thể cùng đếm một giao dịch dưới hai cách phân loại; cộng chúng lại là đếm hai lần.
4. **Nguồn nào là chuẩn khi lệch?** Sổ nội bộ, số của store, và số của công cụ đo hiếm khi khớp. Chốt trước cái nào thắng, đừng chốt lúc đang tranh luận về một kết luận cụ thể.

## Lỗi đã xảy ra và cách tránh

Ghi lại mỗi lần hiểu sai một cột, kèm hệ quả. Mục này có giá trị hơn phần định nghĩa: định nghĩa thì đọc là hiểu, còn lỗi thì phải vấp mới biết.

| Hiểu sai thế nào | Dẫn tới kết luận sai gì | Cách tránh |
|---|---|---|
| Trả lời "tỉ lệ renew" bằng đơn gia hạn chia tổng đơn (measure `Renewal Rate` của Power BI) | Số chạy từ 13% đến 70% trong 01–09/2026, trông như giữ chân tăng gấp 5 lần, trong khi chỉ có số người đủ điều kiện gia hạn tăng dần; Leader MKT bác bảng này ngày 05/10/2026 (theo ghi chú phiên 05/10, chưa kiểm lại) | Đo theo lứa người mua lần đầu, ghi n và nguồn; không đưa lại bảng đơn gia hạn chia tổng đơn như câu trả lời |
| Bắt đầu lứa từ ngày đầu của dữ liệu ASC (06/04/2026) | Người đã gia hạn từ trước khi dữ liệu bắt đầu bị tính là người mới nên tỉ lệ phồng: lứa bắt đầu 13/04 cho gói tháng 51% và gói tuần 61%, so với 43% và 54% khi lứa bắt đầu 08/05 | Bắt đầu lứa cách ngày đầu của dữ liệu ít nhất một tháng (08/05/2026 với ASC của AA); bỏ dòng hoàn tiền; chỉ lấy lứa đủ chín |
| Đọc tỉ lệ gia hạn iOS từ bảng `purchase` của DB admin | DB chỉ ghi gia hạn khi người dùng mở app và đồng bộ, nên cùng lứa đọc khoảng 25% so với 43% của ASC (theo ghi chú phiên 05/10, chưa kiểm lại) | Dùng DB làm cận dưới; số chính lấy từ ASC (iOS) hoặc Play Sales GCS (Android) |
