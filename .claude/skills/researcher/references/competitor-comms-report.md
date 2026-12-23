# Báo cáo truyền thông đối thủ — chia theo từng hãng, mỗi IMC là một thẻ đủ ý

> Reference cho `researcher` (nhánh đối thủ). Đọc khi dựng báo cáo `.md` hoặc bản HTML (artifact) về **truyền thông và IMC của các đối thủ**: kênh, nội dung, video, store, đối tượng, thông điệp, IMC, quảng cáo.

---

## 1. Cấu trúc: theo từng hãng, không theo hạng mục

- **Mỗi đối thủ một tab** (bản HTML) **hoặc một mục** (bản `.md`), cộng **một tab/mục Tổng quan so sánh chéo**.
- **Không** chia theo hạng mục rồi lặp cả các hãng trong từng hạng mục (Kênh → hãng A, B, C, D; Thông điệp → hãng A, B, C, D…): người đọc phải nhảy qua lại mới dựng lại được hồ sơ của một hãng.
- Với loại báo cáo này, **hãng** là đơn vị tổ chức; chữ "tổ chức theo theme" ở `SKILL.md` (Output format — Mode B) chỉ còn dùng trong tab/mục Tổng quan. (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026)
- **Trong mỗi hãng**, gói đủ: kênh chính thức và nhịp đăng · nội dung (các trụ) · video · store (ảnh và listing) · đối tượng nhắm tới · thông điệp (chính và phụ) · IMC (chiến dịch, series) · quảng cáo trả phí.
- **Tab/mục Tổng quan** chỉ giữ phần so sánh chéo giữa các hãng (ví dụ: bảng so sánh nhanh, bản đồ đối tượng, mẫu hình IMC lặp lại giữa các hãng, dòng thời gian); không chép lại chi tiết của từng hãng. (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 với bản HTML 5 tab ngày 18/10/2026)

## 2. Thẻ IMC — mỗi IMC phải nói rõ làm gì, chạy thế nào, nhắn gì

Chỉ ghi tên IMC là chưa đủ. Mỗi IMC (chiến dịch, series, đợt quảng cáo) là **một thẻ** gồm (Leader MKT yêu cầu 16/10/2026):

1. **Làm gì** — 1-2 câu: đối thủ làm việc gì, cho ai.
2. **Cách chạy** — các bước đánh số, chỉ ghi điều **thấy được trong bằng chứng** (nhịp đăng, định dạng, chữ trên hình/video, đường dẫn sang app hoặc store…), mỗi bước gắn nhãn tầng bằng chứng.
3. **Thông điệp chính** — trích **nguyên văn** (giữ ngôn ngữ gốc, kèm ngày/nguồn) + một câu **diễn giải** bằng tiếng Việt.
4. **Kênh / định dạng.**
5. **Ưu đãi / CTA.**
6. **Kết quả quan sát** — so với **trung vị của chính tài khoản đó**, không so thẳng số giữa các hãng.
7. **Điều đáng học.**
8. **Bằng chứng có ảnh** — ảnh chụp hoặc khung hình đặt cạnh thẻ + danh sách nguồn.

Quy ước thêm của báo cáo mẫu (báo cáo IMC đối thủ ngày 17/10/2026, 66 thẻ; chưa phải yêu cầu riêng của Leader):
- Ưu đãi/CTA ghi "không có" khi không thấy, không bỏ trống.
- Kết quả quan sát ghi cỡ mẫu và nói rõ số nào không có (lượt xem, chi tiêu, chuyển đổi).
- Thẻ không có ảnh thì ghi lý do (vd nguồn chặn truy cập).
- Điều suy luận (mục tiêu, lý do đối thủ làm) tách khỏi "Cách chạy" và gắn nhãn suy luận; thông điệp phụ liệt kê dưới thông điệp chính.
- Đầu mỗi hãng có bảng mục lục IMC (mã thẻ, tên, loại, trạng thái, thời gian, mức quan trọng) trước các thẻ.
- Nhãn tầng bằng chứng khai nghĩa ở header báo cáo (báo cáo mẫu: T1 tự xem hình/video · T2 số liệu/caption từ nền tảng · T3 bên thứ ba · T4 suy luận). Đây KHÁC T1-T4 ở `analysis-integrity.md` cổng 2, vốn dành cho "hành động đã triển khai".
- Thẻ mẫu: tìm báo cáo có `imc` trong tên file ở `products/<MÃ>/Reports/Competitors/` (ngày 17/10/2026).
(nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 với báo cáo 17/10/2026 và báo cáo 24/10/2026)

## 3. Trình bày: dài được, nhưng không nhồi chữ

- Báo cáo loại này **được phép dài** (mỗi hãng hàng chục thẻ). Trần dòng ở `report-structure-v2.md` (nguyên tắc 4) không áp cho `researcher` vì danh sách "Apply cho" ở đầu file không có skill này; phần Chốt vẫn theo v2 (≤5 dòng).
- **Tách đoạn ngắn**, không khối chữ liền: "cách chạy" là danh sách bước đánh số; thông điệp chính là một trích dẫn riêng; mỗi trường một dòng.
- Bản HTML: **gập phần bằng chứng và phần phụ vào `<details>`** (vd "Bằng chứng: N nguồn" ở mỗi thẻ, mục lục chương); thẻ chia hai cột — cột chính (làm gì, cách chạy, thông điệp, kết quả, điều đáng học) và cột phụ (ảnh bằng chứng, bảng chi tiết kênh/định dạng/ưu đãi).
(nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 với bản HTML ngày 18/10/2026: 106 khối `<details>`, trong đó 66 khối bằng chứng)

## 4. Nguồn gốc

- Leader MKT - LuongTD, 16/10/2026, nhận xét bản artifact đầu: "các phần IMC mới chỉ có tên IMC, chưa rõ IMC đó làm gì, thông điệp chính là gì"; bản chia theo hạng mục khó đọc.
- Bản báo cáo kênh/nội dung ngày 15/10/2026 liệt kê IMC dưới dạng tên kèm vài chữ về thời gian; bản ngày 17/10/2026 bóc từng IMC thành thẻ đủ ý (66 thẻ cho 4 hãng); khuôn này được dùng lại cho một sản phẩm khác ngày 24/10/2026.
(nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 — lời nhận xét của Leader là theo memory, chưa kiểm lại từ nguồn gốc)
