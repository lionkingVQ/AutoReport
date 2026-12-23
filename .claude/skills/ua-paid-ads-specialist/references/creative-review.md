# Đánh giá toàn diện creative ads — hai quy tắc từ lượt AA 10/11/2026

Áp dụng khi user yêu cầu đánh giá creative nhiều network (Meta, TikTok, Google, AppLovin…). Phân tích WHY thắng/thua: `creative-psychology.md`.

## 1. Gộp theo cảnh quay trước khi đếm mẫu hay gọi "creative thắng"

Cùng một cảnh quay thường chạy dưới nhiều tên ad và nhiều network, nên **tên ad không phải đơn vị nội dung**. Trước khi đếm mẫu hoặc kết luận creative nào thắng:

- So khung hình giữa các video (tương quan điểm ảnh 24×24, rồi xem lại bằng mắt) để gộp video trùng cảnh quay.
- Trong bước chọn video và hồ sơ nội dung, thêm cột **nhóm cảnh quay** ngay từ đầu; đếm theo cảnh quay riêng.
- Ghi cặp trùng như bằng chứng "cùng cảnh quay, kết quả đổi theo tên ad / campaign / thời điểm".

Số đo (AA, 10/11/2026): 26 video chỉ là **21 cảnh quay riêng**; `CZ2` = `Thỏ xem phim` = Spark `tt1`, cho chỉ số so với nền 1,63 và 1,07 trên cùng Meta US. Lượt kiểm bằng khung hình bắt được lỗi này sau khi báo cáo đã dựng: mọi số đếm "14/26", "10/26" và việc coi hai tên ad là hai mẫu độc lập đều sai.

## 2. Giao hai thứ: báo cáo `.md` + dashboard Artifact

Leader MKT (LuongTD) yêu cầu 10/11/2026, sau khi xem plan: đánh giá toàn diện creative phải đi kèm, ngoài báo cáo `.md` qua `report_lint`:

- **Dashboard Artifact** loại Data, riêng tư, số đóng băng theo ngày, có **khung hình thật** của creative thắng/thua mỗi network, đủ tab theo network.
- Đưa dashboard vào plan ngay từ đầu (bước dựng riêng, nguồn là bảng Audited, mỗi số có địa chỉ nguồn). Plan phải được duyệt trước khi triển khai.
- Sửa bảng số thì đồng bộ lại dashboard. Trang chỉ tự kiểm khi có người mở — báo người dùng mở link một lần.
- Không chia sẻ dashboard nếu chưa được yêu cầu. Leader đã cho phép mọi quyền cần thiết cho việc dựng này, không muốn bị hỏi lại.
