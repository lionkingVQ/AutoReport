# Hành động — Chung, mọi thị trường

> **Cập nhật:** 28/10/2026 | **Nguồn:** chỉ đạo của Leader MKT - LuongTD ngày 26/10, 27/10 và 28/10/2026; số liệu gửi lấy từ sổ gửi của chiến dịch, đọc bằng `run_campaign.py --status` ngày 28/10/2026 (sổ nằm ngoài repo) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Sổ các quyết định và thao tác của AA không gắn với một thị trường hay một kênh trả phí cụ thể. Đọc trước khi trả lời "đã mời ai thử bản TestFlight, còn bao nhiêu người chưa gửi". Sổ theo thị trường: `actions/us/` và `actions/all/`.

---

## Chiến dịch email mời người dùng iOS thử bản TestFlight 2.2.0, dừng ngày 28/10/2026

**Loại:** Decision | **Độ tin:** 🟡 Likely

Ngày 26/10/2026 Leader MKT - LuongTD yêu cầu mời người dùng AA thử bản TestFlight mới (iOS 2.2.0, build 410, nhóm tester "Apple", link tham gia công khai), kèm lời mời tài khoản premium để thử: người nhận trả lời thư để xin, người của team cấp tay (công cụ DB chỉ đọc nên chưa có đường cấp tự động). Ngày 28/10/2026 Leader yêu cầu dừng: đã gửi 840 trên 1.609 người, 769 người chưa gửi; file STOP đã tạo và cả năm tác vụ hẹn giờ đã tắt (Disabled, chưa xoá).

- **Danh sách:** 1.609 người dùng iPhone/iPad, lấy mẫu ngẫu nhiên từ những người có email gửi được. Loại tài khoản đã xoá, email Apple "Hide My Email", địa chỉ trùng và người dùng tự khai dưới 18 tuổi (brand safety cấm nhắm người dưới 18).
- **Cách gửi:** từng người một bằng script `send_campaign` (chưa nằm trong kho GitHub tới lúc ghi trang này) từ hộp thư dùng chung của AA: sổ gửi chống gửi trùng, tối đa 420 thư mỗi ngày, khung 06:45–10:30 giờ New York, file STOP và danh sách từ chối (`suppress.txt`). Hẹn giờ bằng Windows Task Scheduler, tác vụ `Artasy-TestFlight-Invite-Batch1` đến `Batch5`, chạy 18:00 giờ Việt Nam (07:00 sáng New York) các ngày 26–29/10; đợt 5 ngày 30/10 là dự phòng. Thư HTML, hero dựng từ thành phần Figma (quy tắc ở `product-info/aso-showcase/leader-feedback.md`, dòng hero mail).
- **Kết quả gửi:** đợt 1 ngày 26/10 và đợt 2 ngày 27/10, mỗi đợt 420 thư, không lỗi, không gửi trùng. 840 trên 1.609 người đã nhận; 769 chưa nhận.
- **Bằng chứng:** sổ gửi của chiến dịch (đọc bằng `run_campaign.py --status` ngày 28/10/2026). Sổ, nhật ký, bản thư đang dùng và lệnh chạy nằm trong một thư mục chạy chiến dịch riêng ngoài repo trên máy đã dựng chiến dịch, vì thư mục đó có token và danh sách người nhận nên không commit. Chưa mở lại sau 28/10.
- **Giới hạn:** hộp thư Gmail cá nhân gửi tối đa khoảng 500 thư mỗi 24 giờ nên không gửi nhanh hơn được; đó là lý do chia đợt. Trả lời của người nhận (xin premium, xin ngừng nhận) về hộp thư dùng chung và cần người đọc.
- **Hệ quả hành động:** muốn gửi tiếp 769 người còn lại: xoá file STOP, bật lại các tác vụ hẹn giờ (đợt 3–5 phải đặt lại giờ vì giờ cũ đã qua) hoặc chạy tay `python run_campaign.py` trong thư mục chạy riêng (xem tiến độ bằng `python run_campaign.py --status`). Sửa nội dung thư thì sửa bản trong thư mục chạy riêng, không phải bản nháp trong `products/AA/scratchpad/`. Token OAuth của hộp thư dùng chung có hạn ngắn (chế độ Testing, xem `config/credentials-registry.md`, mục Gmail); token của chiến dịch này nối ngày 26/10/2026 nên có thể đã hết hạn khi gửi tiếp.
- **Cần theo dõi:** số người nhận thư đã tham gia TestFlight (App Store Connect, TestFlight, nhóm "Apple") — chưa có trong ghi nhận ngày 28/10.

---

## Không gửi push mời TestFlight (27/10/2026)

**Loại:** Decision | **Độ tin:** 🟡 Likely

Ngày 27/10/2026 Leader chốt không gửi thông báo đẩy (push) cho lời mời TestFlight, chỉ tiếp tục email, vì chạm vào thông báo chưa chắc mở được link TestFlight trên bản 2.1.x.

- **Bằng chứng:** chỉ đạo của Leader ngày 27/10/2026 (theo ghi chú phiên, chưa kiểm lại). Căn cứ kỹ thuật, tức việc chạm thông báo có mở được link TestFlight trên bản 2.1.x hay không, chưa được kiểm chứng.
- **Hệ quả hành động:** lời mời TestFlight của đợt này chỉ đi bằng email (mục trên).
