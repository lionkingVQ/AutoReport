---
title: QC bộ tag đơn vị kiến thức Đấu trường HSK 3.0 kỳ HSK30-2610
date: 2026-10-16
role: product
product: migii-hsk
---

# QC bộ tag đơn vị kiến thức · Đấu trường HSK 3.0 kỳ HSK30-2610

**Đối chiếu với:** file đề Học Bá "HSK1-6 - Bản chỉnh sửa 30.09.2026" (lời thoại, câu hỏi, phương án, đáp án, giải thích tiếng Việt từng ý).
**Phạm vi:** chỉ QC việc gắn tag; không sửa dữ liệu đề.
**Bản tag được QC:** bản AI gắn ngày 14/10 ([[2026-10-14-hsk-arena-knowledge-units]]).
**File sau QC:** `reports/analysis/2026-10-16-hsk-arena-knowledge-units-qc.xlsx`, gồm:
- sheet "QC tổng hợp";
- sheet "Tag từng ý" có thêm 3 cột: QC 16/10, Tag trước QC, Lý do.

Bản này **vẫn cần giáo viên duyệt** (cột "GV duyệt"), vì QC là soát lại có căn cứ chứ không thay giáo viên.

## Kết quả

| | Số ý |
|---|---|
| Tổng ý | 371 |
| Ổn, giữ nguyên | 316 |
| Đã sửa tag | 55 (58 chỗ sửa) |

Số chỗ sửa theo trường và mức độ:

| Trường | Cao | Trung bình | Thấp |
|---|---|---|---|
| Ngữ pháp | 12 | 16 | 8 |
| Từ vựng | 0 | 8 | 12 |
| Kỹ năng con | 0 | 0 | 2 |

Không có lỗi ở Chủ đề và Lý do hay chọn nhầm. Không trap nào nói nhầm đáp án đúng là sai.

Theo cấp:

| Cấp | Số ý | Ý đã sửa |
|---|---|---|
| HSK 1 | 40 | 1 |
| HSK 2 | 60 | 2 |
| HSK 3 | 65 | 10 |
| HSK 4 | 64 | 11 |
| HSK 5 | 62 | 11 |
| HSK 6 | 80 | 20 |

## Các lỗi hay gặp

1. **为了 (chỉ mục đích) bị gắn "Quan hệ nhân quả"** (4 ý: 100000093_1, 100000198_1, 100000200_2, 100000217_1). Danh mục cũ không có mục cho "mục đích".
2. **不是……而是 / 不在于……而在于 / 并非……而是 bị gắn "Quan hệ chuyển ngoặt"** (9 ý ở HSK 5–6). Đây là cấu trúc phủ định – khẳng định, không phải chuyển ngoặt. Sau khi tách ra, đây là điểm bị sai nhiều nhất HSK 5 (59%) và thứ hai HSK 6 (56%).
3. **Gắn cấu trúc chỉ có trong bối cảnh, không cần để trả lời** (ví dụ 越来越, 由于, 先…再, 不是…就是). Đã đổi về "Không có điểm ngữ pháp trọng tâm" hoặc điểm thật sự quyết định đáp án.
4. **Gắn sai nghĩa hư từ**, ví dụ:
   - 还是 nghĩa "vẫn / nên… thôi" bị gắn "quan hệ lựa chọn";
   - 才 nghĩa "điều kiện rồi mới" bị gắn "phó từ thời gian";
   - 既然…就 bị gắn "điều kiện", trong khi đây là nhân quả suy luận;
   - câu chỉ có 更 bị gắn "so sánh";
   - 吧 dùng để đề nghị bị gắn "câu hỏi";
   - 100000140_1 bị gắn "câu phản vấn" dù đề không có câu phản vấn.
5. **Cấu trúc ngữ pháp hoặc hư từ bị đặt vào ô Từ vựng:** 只有……才, 先……再, 不仅……也, 越……越, 在…呢, 不是……而是, 虽然, 可是, 让, 比, 却, 便, 若, 与. Cũng có cụm bị diễn đạt lại, không có nguyên văn trong đề (增加班次, 增添乐趣). Đã thay bằng từ có nguyên văn trong đề hoặc từ Học Bá liệt kê.

## Danh mục ngữ pháp v2 (37 → 40 điểm)

Thêm 3 điểm để không phải gắn "gần đúng":
- **Quan hệ mục đích (为了/以便/好让)**
- **Cấu trúc 不是……而是 / 不在于……而在于**
- **Quan hệ song song (既……又/又……又/一边……一边)**

Chưa thêm, ghi nhận cho kỳ sau:
- 别 (phủ định cầu khiến): hiện gộp vào "Phủ định 不/没".
- 既然……就: hiện gộp vào "Quan hệ nhân quả".
- 还是 (phó từ "vẫn / nên… thôi").
- 除了……还/都.

## Cách QC

1. **Kiểm tra máy cả 371 ý:**
   - từ vựng có nguyên văn trong đề (gồm script câu Nghe);
   - dấu hiệu chữ Hán của điểm ngữ pháp có trong đề;
   - tag thuộc danh mục, số lượng tag;
   - lý do hay chọn nhầm nói đúng phương án sai bị chọn nhiều nhất.
2. **Soát nội dung từng ý** theo 5 nhóm (HSK 1–2, 3, 4, 5, 6), so với đề và giải thích Học Bá. Chỉ sửa khi có căn cứ trong đề hoặc giải thích.
3. **Tự kiểm lại** các lỗi mức cao trực tiếp trên đề trước khi sửa. Ví dụ đã kiểm: 100000093_1, 100000189_3, 100000140_1, 100000225_1, 100000107_1.
4. **Chạy lại kiểm tra máy sau khi sửa:** 0 từ vựng ngoài đề, 0 tag ngoài danh mục, 0 ngữ pháp không có dấu hiệu.
5. **Tính lại số liệu và prototype** bằng `scripts/hsk-arena-knowledge-units.py` với bộ tag sau QC; prototype Tổng kết đã cập nhật.

## Việc tiếp theo

- Gửi file QC cho giáo viên (Học Bá/Migii) duyệt cột "GV duyệt"; ưu tiên 55 ý đã sửa.
- Cập nhật danh mục ngữ pháp v2 vào bảng `question_knowledge_tag` (US-09 trong PRD).

Số liệu tổng hợp theo điểm ngữ pháp ở báo cáo 14/10 đã thay đổi sau QC; dùng sheet "HSK1–6 ngữ pháp" trong file QC.
