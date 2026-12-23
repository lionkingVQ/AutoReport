# Product — Toàn cục

> **Cập nhật:** 28/10/2026 | **Nguồn:** [`product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md`](../../product-info/product-specs/PRD-CHAN-DOAN-LO-TRINH.md) (PRD v1.0, 26/10/2026) · [`product-info/design-system/DESIGN_SYSTEM.md`](../../product-info/design-system/DESIGN_SYSTEM.md) (16/10/2026) · [`product-info/design-system/TIEU-CHUAN-KICH-THUOC.md`](../../product-info/design-system/TIEU-CHUAN-KICH-THUOC.md) (v2.0, 19/10/2026) · `config/projects.json`
> Thông tin nền về sản phẩm: nó là gì, bán thế nào, đã đổi gì. Skill đọc file này để không hỏi lại user những thứ vốn đã biết.

---

## Thông tin sản phẩm

| Mục | Giá trị |
|---|---|
| Sản phẩm giải quyết việc gì cho người dùng | Luyện thi **TOEIC Listening & Reading** cho người Việt tự học trên điện thoại, **20–25 phút mỗi ngày**, không có giáo viên. Ba vấn đề PRD nêu: không biết mình đang ở mức nào, không biết học gì trước, không biết bao lâu thì tới đích (PRD §3) |
| Đối tượng | Phần đông là sinh viên cần chuẩn đầu ra tốt nghiệp (**450–500** ở phần lớn trường) và người đi làm cần **600–750** (PRD §3) |
| Trạng thái | **Bản dựng lại** (PRD ghi "Migii TOEIC (bản dựng lại)"); `config/projects.json`: `active: false`, `tier: incubating` (đọc 28/10/2026) |
| Nền tảng đang phát hành | iOS + Android, app native (PRD phân vai dev iOS và dev Android riêng; thiết kế sinh token cho Android XML và iOS Swift). **Chưa có dữ liệu phát hành trong 5 tài liệu đã nạp** — chưa rõ bản dựng lại đã lên store chưa |
| Thị trường đang hoạt động | Việt Nam (PRD §3: "Người Việt học TOEIC"; nguồn sự thật: `config/markets.json`) |
| Quy mô người dùng | **Chưa có người dùng thật trên bản dựng lại** — PRD §7.4 ghi hai hằng số tốc độ tiến bộ "chưa ai đo được trên sản phẩm này — chưa có người dùng thật" (PRD 26/10/2026) |
| Phạm vi đo/dạy của bản này | Chỉ **Part 1 · Part 2 · Part 5**; chỉ Nghe và Đọc; không có Nói, Viết (PRD §1). Part 3·4·6·7 hiển thị "chưa đo" |

## Cơ chế bán

- **Loại doanh thu / kênh thanh toán / bảng giá:** **chưa có trong tài liệu nào đã nạp** (PRD, hai tài liệu thiết kế, tuyên bố phương pháp đều không nói tới giá hay gói). Chưa có thì không ghi — điền khi nhận được tài liệu giá. Bảng giá chi tiết sẽ ở [packages-pricing.md](packages-pricing.md).
- Dấu vết duy nhất liên quan tới thanh toán trong tài liệu: PRD ghi màn **Cài đặt** và **Chi tiết điểm**; không có màn trả phí nào được mô tả.

## Cấu trúc học (từ khoá cần biết khi đọc số liệu app)

Một **unit** = một buổi học 20–25 phút, gồm 3 chặng (P1 học từ → P2 luyện có gợi ý → P3 làm thật); có **24 dạng** câu hỏi và **7 mốc** điểm (300–900). Chi tiết và thuật ngữ: [diagnostic-roadmap.md](diagnostic-roadmap.md) và [learning-method.md](learning-method.md).

> ⚠️ **P1·P2·P3 có hai nghĩa:** *Part 1…7* là phần của đề thi TOEIC thật; *chặng P1·P2·P3* là ba chặng bên trong một unit. Khi viết report luôn nói rõ "Part" hay "chặng".

## Thay đổi sản phẩm

Ghi theo thứ tự thời gian ngược. Ngày lấy từ phần lịch sử chép trong chính các tài liệu thiết kế/PRD; **chưa có dòng nào có số đo hậu quả** vì bản dựng lại chưa có dữ liệu người dùng.

| Ngày | Thay đổi | Vì sao | Ảnh hưởng đo được |
|---|---|---|---|
| 26/10/2026 | PRD v1.0 *Chẩn đoán điểm và đề xuất lộ trình theo unit*: sửa cách tính + hiển thị thời gian tới đích (khoảng tháng, đầu bi quan), gỡ cảnh hai lộ trình song song | Bản đang chạy (`POINTS_PER_WEEK = 2`) dùng một hằng số duy nhất, đường thẳng, hiển thị số tuần (ra 50–100 tuần); còn tồn tại hai lộ trình song song | Chưa phát hành — chưa đo |
| 19/10/2026 | Tiêu chuẩn kích thước v2.0: thanh đầu màn chung cho ba màn làm bài | Mỗi màn tự đặt kích thước nên lệch nhau | Chưa đo |
| 16/10/2026 | **Redesign v2**: nền toả sáng, thang chữ v2 (8 cấp), chữ có chân Migii Serif cho `title`, dải 5 mức thạo, chuyển động vào màn so le | — (tài liệu không ghi lý do riêng) | Chưa đo |
| 14/10/2026 | Duyệt công thức cập nhật năng lực (θ) khi học: cửa sổ 60 câu chặng P3, trọng số 0,5, sàn dải ±25 điểm | Không giới hạn cửa sổ thì θ bị dữ liệu cũ ghim chặt; không có sàn thì dải báo ±18 — hẹp hơn một đề thật | Chưa đo |
| 13/10/2026 | Tiêu chuẩn kích thước v1.5–v1.9: tab con có cặp màu riêng, hộp thoại Android, ảnh bitmap có bản tối, màn thương hiệu (Splash) giữ một bộ màu cố định | Lỗi P2-05 (13/10): ô tab đang chọn tối hơn ray ở giao diện tối | Chưa đo |
| 05/10/2026 | Chốt hướng thiết kế **AI Coach** (khung Panji + bộ màu riêng) và tiêu chuẩn bài chẩn đoán v1.2 | Đã duyệt qua demo | Chưa đo |
| trước 26/10/2026 | Bản cũ từng hiển thị *"500 → 700 ≈ 8 tuần"* (`POINTS_PER_WEEK = 25`) cho người dùng thật | Hằng số sai theo hướng lạc quan — mức đó cần > 6 giờ học mỗi ngày không nghỉ (PRD §1, §7.3) | Chưa có số về hành vi người dùng sau khi thấy dòng này |
