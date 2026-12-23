# Pre-Analysis Checklist — chạy trước MỌI phân tích so sánh kỳ

> **Cập nhật:** —
> Bảy bước bắt buộc trước khi so sánh kỳ này với kỳ trước hoặc với cùng kỳ năm ngoái. Bỏ bước nào thì lỗi của bước đó không lộ ra ngay — nó lộ ra ở kết luận, lúc đã muộn.

---

## Step 0 — Đọc định nghĩa chỉ số

Mở [metric-definitions.md](metric-definitions.md) trước. Đừng đoán ý nghĩa một cột theo tên.

## Step 1 — Kiểm kê dữ liệu

Liệt kê chính xác: nguồn nào, phủ từ ngày nào tới ngày nào, thị trường nào, nền tảng nào. Kỳ bị cụt vài ngày cuối trông y hệt kỳ đủ — chỉ lộ khi đếm ngày.

## Step 2 — Chuẩn hoá độ dài kỳ

Tháng 31 ngày so với tháng 28 ngày là chênh 10% chỉ vì lịch. Dùng **trung bình ngày**, không dùng tổng thô. Ghi rõ cách chuẩn hoá trong phần đầu report.

## Step 3 — Quét bất thường (bắt buộc cho so sánh cùng kỳ năm ngoái)

Chạy `python scripts/anomaly_scan.py` cho từng thị trường × nền tảng × chỉ số. Ngày nào vọt trên 5 lần trung vị thì gần như chắc chắn là nhiễu, không phải tăng trưởng — nếu nó nằm trong kỳ nền thì mọi so sánh sau đó đều sai.

**Sổ bất thường đã biết** — điền khi phát hiện, để lần sau không phải điều tra lại:

| Ngày | Thị trường / nền tảng | Chỉ số | Lượng cần trừ | Nguyên nhân |
|---|---|---|---|---|
| | | | | |

## Step 4 — Đối chiếu chéo nguồn

Khi dùng từ hai nguồn trở lên, đối chiếu một kỳ chồng lấn trước. Lệch dưới ngưỡng chấp nhận thì đi tiếp; lệch trên thì tìm nguyên nhân trước khi phân tích, đừng chọn nguồn nào cho ra kết luận đẹp hơn.

## Step 5 — KHÔNG xử lý lại dữ liệu đã sạch

Một số nguồn đã trừ sẵn phần trùng lặp trước khi giao. Trừ thêm lần nữa là ra số âm giả. Kiểm nguồn đã xử lý tới đâu trước khi tự xử lý.

## Step 6 — Khai giả định

Viết ra giả định nào đang chống đỡ kết luận, và data nào sẽ lật được nó. Giả định không viết ra thì không ai kiểm được — kể cả chính mình sáu tháng sau.
