# Product — Phương pháp học (khung unit)

> **Cập nhật:** 28/10/2026 | **Nguồn:** [`product-info/learning-method/METHOD 1.md`](../../product-info/learning-method/METHOD%201.md) — *Tuyên bố phương pháp học*, bản 3.9 chốt 28/09/2026 · đối chiếu với PRD v1.0 26/10/2026
> Khung dạy học của Migii: unit 3 chặng, bài TEST vòng ngoài, cửa 4/5. Đọc khi cần hiểu vì sao app chọn bài/lên cấp theo cách này, hoặc khi viết thông điệp về phương pháp học.

---

## ⚠️ Phạm vi của tài liệu gốc

`METHOD 1.md` viết cho **IELTS** (4 kỹ năng, Speaking/Writing/Listening/Reading) — không có chữ "TOEIC" nào trong file (đếm 28/10/2026: 0 dòng nhắc "TOEIC", 14 dòng nhắc "IELTS"), và nó chỉ dẫn tới thư mục `research/` chưa có trong repo. **Không dùng số hay ngưỡng của file này làm spec TOEIC.** Giá trị với MTC là *khung*: PRD TOEIC dùng lại đúng các khái niệm dưới đây (unit 3 chặng, cửa pass 80%, cửa 4/5, Rasch, hoãn sau 3 lần trượt), nên đây là tài liệu gốc để hiểu lý do thiết kế. Phần **khác nhau** giữa bản IELTS và bản TOEIC chưa có tài liệu nào so sánh — khi cần, hỏi đội sản phẩm.

## Năm khẳng định gốc (tuyên bố §1)

1. Không có "trình độ" chung — chấm theo từng kỹ năng/tiêu chí, không một con số tổng duy nhất.
2. **Đo trước, dạy sau** — mỗi vòng học bắt đầu bằng bài đánh giá cả kỹ năng.
3. **Lên cấp là phần thưởng**, không mặc định — giữ cấp tới khi vượt ngưỡng.
4. Mỗi kỹ năng một lộ trình riêng, tiến độ tính riêng.
5. **Không chặn người học bằng một bài kiểm tra đơn lẻ** — quyết định dựa bằng chứng tích luỹ.

## Kiến trúc hai vòng (§4)

| Vòng | Khung | Cấp | Vai trò |
|---|---|---|---|
| Ngoài | TTT (Test–Teach–Test) | Kỹ năng | Bài **TEST** xác định cần dạy gì; đồng thời là mốc so sánh cho mọi unit trong vòng |
| Trong | PPP (Present–Practice–Produce) | Unit | **P1** học kiến thức → **P2** luyện có gợi ý → **P3** thi thật |

Lý do ghép: PPP hay dạy đúng cái người học đã biết (bù bằng TEST vòng ngoài); TTT làm người yếu choáng (nên chỉ chạy một lần mỗi vòng, ở cấp kỹ năng).

## Luật của một unit (§6.1, §6.5)

- **P1 chỉ dạy mục có xuất hiện ở P2 và P3** — chọn mục mục tiêu trước, rồi mới chọn/sinh đề.
- **P2 và P3 cùng một dạng bài**, chỉ khác gợi ý (P2 được tra từ + có hint, không bấm giờ; P3 không gợi ý, có bấm giờ theo thông số đề thật).
- **Chỉ P3 tính vào pass unit.** Họ tiếp nhận (nghe/đọc): pass khi **≥ 80%** số câu thuộc dạng đang học, tối thiểu **10 câu**; riêng bài đọc thêm điều kiện **không quá giờ**.
- Pass unit **không dựa vào điểm band** mà dựa vào tỉ lệ dùng đúng mục đang học (một con số đếm được).

## Cửa và điều kiện dừng (§8, §9)

- **Cửa được thi TEST: 4 trong 5 unit gần nhất** đạt pass.
- Năm tầng dừng: trượt 1 mục **3 lần** → hoãn mục ≥ 3 ngày · trượt 1 unit 3 lần → đổi unit cùng tiêu chí · **3 unit trượt liên tiếp** trong phiên → dừng đề xuất mới · quá **25 unit** cùng tiêu chí mà chưa qua TEST → đổi tiêu chí (dấu hiệu hệ thống chọn sai, không phải người học kém) · TEST chưa đạt → nghỉ ≥ 5 unit trước khi thi lại. Ngưỡng 3 lần là **giá trị khởi điểm** chưa hiệu chỉnh bằng tỉ lệ bỏ học thật (tài liệu gốc tự ghi 🔴).
- **Ôn tập giãn cách là bắt buộc**: mỗi unit phải chứa mục ôn từ unit trước; cửa 4/5 chỉ tính trên unit có phần truy xuất giãn cách.

## Đo lường (§12)

Câu hỏi nghe/đọc có đáp án đúng nên dùng **Rasch/IRT**; bài nói/viết dùng rubric. Tài liệu gốc cảnh báo hiệu chỉnh Rasch tối thiểu cần **> 1 triệu lượt trả lời**, nên pha đầu chạy bằng luật, IRT mở ra ở pha sau — khớp với PRD TOEIC (Rasch 1 tham số, dải ±25 điểm làm sàn khi dữ liệu còn mỏng).

## Nhãn tin cậy trong tài liệu gốc

🟢 đọc từ nguồn chính thức hoặc đếm trực tiếp · 🟡 suy luận có nguồn · 🔴 chưa kiểm chứng. Khi trích lại một khẳng định, mang nhãn đi cùng.
