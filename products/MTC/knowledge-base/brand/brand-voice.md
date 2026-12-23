# Thương hiệu — Giọng nói

> **Trạng thái:** 🟡 ĐIỀN MỘT PHẦN — chỉ những luật có trong tài liệu sản phẩm; xưng hô, tính từ giọng và ví dụ viết lại chưa có nguồn
> **Cập nhật:** 28/10/2026  | **Nguồn:** [`PRD-CHAN-DOAN-LO-TRINH.md`](../../product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md) (§1, §7.3, §10, §17) · [`DESIGN_SYSTEM.md`](../../product-info/design-system/DESIGN_SYSTEM.md) (Triết lý)
> Cách sản phẩm nói chuyện: xưng hô, nhịp câu, thứ được nói và thứ tuyệt đối tránh.

---

## Xưng hô

| Ngữ cảnh | Sản phẩm gọi mình | Gọi người dùng |
|---|---|---|
| Trong app | **Chưa có tài liệu** — chữ trong app lấy từ bảng `thuat-ngu.csv` (kho mã app, chưa có trong repo) | Chưa có tài liệu |
| Mạng xã hội | Chưa có tài liệu | Chưa có tài liệu |
| Thông báo | Chưa có tài liệu | Chưa có tài liệu |

## Giọng — những gì đã có căn cứ

Chưa có "ba tính từ" do đội chốt. Hai tuyên bố có nguồn:

- **Giao diện:** "công nghệ, dịu mắt khi học lâu" (DESIGN_SYSTEM, Triết lý).
- **Lời hứa về kết quả:** thà bi quan còn hơn nói dối — *"Hiện '3–6 tháng' rồi người học xong trong 3 tháng → vượt kỳ vọng. Hiện '3 tháng' rồi họ mất 6 tháng → app đã nói dối."* (PRD §7.3). Lý do gốc: các app TOEIC khác "đưa ra con số đẹp hơn sự thật" (PRD §3).

## Cấm

- **Không hứa một con số thời gian đơn lẻ** tới điểm đích; luôn là khoảng, headline lấy đầu bi quan (PRD §7.3).
- **Không đoán phần chưa đo** — Part 3·4·6·7 ghi rõ "chưa đo" (PRD §10).
- **Không tự đặt từ mới** cho chữ người học nhìn thấy; lấy từ `thuat-ngu.csv` (PRD §10).
- **Không phản hồi đúng/sai trong lúc làm bài chẩn đoán** và không đếm giờ — người học không được biết bài đang rẽ nhánh (PRD §6.1). Áp cho chữ trong màn làm bài.
- Brand safety toàn cục (CLAUDE.md): không đưa tôn giáo, LGBTQ+, hôn nhân vào persona, pain point, góc nội dung.

## Trước / sau

| Viết sai giọng | Viết đúng giọng |
|---|---|
| *"500 → 700 ≈ 8 tuần"* — chuỗi thật từng hiển thị trong app, hằng số sai (PRD §1, §7.3) | Một **khoảng tháng** (PRD dùng ví dụ *"khoảng 3–6 tháng"* để minh hoạ định dạng — đây **không phải số đã chốt**, `LOW/HIGH` còn chờ CPO duyệt) |
