# Đấu trường HSK 3.0 · kỳ HSK30-2610: thí sinh hay sai ở đơn vị kiến thức nào

**Ngày phân tích:** 14/10/2026
**Nguồn:**
- Đề thi Học Bá x Migii, thư mục "HSK1-6 - Bản chỉnh sửa 30.09.2026" (6 file xlsx: lời thoại, câu hỏi, phương án, đáp án, giải thích tiếng Việt).
- Dữ liệu chấm thật: file raw backend `migii-17137-raw.json` (1.663 phiên, xuất prod 13/10) và file phân tích `migii-17137-data-analysis.xlsx` (mã câu, đáp án prod).
- Tag từng ý: do AI gắn theo bộ danh mục cố định (37 điểm ngữ pháp, 11 kỹ năng con, 15 chủ đề, từ vựng then chốt, lý do hay chọn nhầm). **Chưa qua giáo viên duyệt.**

**File đi kèm:** [[2026-10-14-hsk-arena-knowledge-units.xlsx]]. Sheet "Tag từng ý" gồm 371 ý, có cột "GV duyệt" và "GV ghi chú" để Học Bá chấm lại. Các sheet "HSKn ngữ pháp" là bảng tổng hợp theo cấp.
**Script:** `scripts/hsk-arena-knowledge-units.py` (ghép đề, dữ liệu chấm và tag, xuất JSON và xlsx), `scripts/hsk-arena-recap-from-raw.py` (số tổng quan).
**Dashboard:** story mobile "Tổng kết kỳ thi" https://claude.ai/artifact/Noc31EC3XmW2Vp3ih3k2XL. Trang có story "Kiến thức nhiều bạn sai", "Vì sao hay nhầm" và "Kiến thức bạn nên ôn".
**Liên quan:** [[migii-hsk-strategy-2026]] (Smart Weakness Engine), [[2026-10-13-hsk-arena-result-dashboard-data-inventory]]

---

## 1. TL;DR

1. **Đã gắn được đơn vị kiến thức cho cả 371/371 ý trắc nghiệm** của 6 đề và ghép với đúng/sai thật của 796 bài nghiêm túc. Đã loại tài khoản test/đối tác và bài làm chơi (làm < 50% số ý hoặc < 10 giây/ý). % sai tính trên người đã trả lời.
2. **Điểm khó chung từ HSK 3 trở lên là liên kết câu và mạch đoạn văn:** 39% sai ở HSK 3, 43% ở HSK 4, 58% ở HSK 5. Dạng sắp xếp thứ tự ở HSK 4–5 là dạng sai nhiều nhất.
3. **HSK 1–2 sai chủ yếu ở bắt chi tiết số và giờ** (32% ở HSK 1). Nguyên nhân là bị nhiễu bởi con số khác cũng có trong bài, ví dụ nghe "两个" hai lần nhưng tổng số là "四个".
4. **Bẫy phổ biến nhất ở bài nghe:** phương án sai lặp lại đúng từ khóa trong bài nhưng sai chủ thể hoặc sai thời điểm. Ví dụ "năm tầng" thang máy lên được so với số tầng còn phải leo; giờ phim bắt đầu so với giờ về nhà.
5. **Đánh giá từng người chỉ nên là gợi ý ôn.** Mỗi điểm ngữ pháp chỉ có 1–6 ý trong một đề. Muốn kết luận "điểm yếu" cần cộng dồn nhiều kỳ hoặc lịch sử luyện đề.

## 2. Điểm ngữ pháp, từ vựng và kỹ năng sai nhiều nhất theo cấp

Ngữ pháp: chỉ tính tag có từ 2 ý và 30 lượt trả lời trở lên. Từ vựng: tính cả tag chỉ có 1 ý.

| Cấp | 3 điểm ngữ pháp sai nhiều nhất (% sai, số ý) | Từ vựng hay vấp | Kỹ năng con yếu nhất |
|---|---|---|---|
| HSK 1 | Phó từ 再/又/还 25% (2 ý) · Giới từ (在/从/给/跟/对/向/离/往) 24% (3 ý) · Số đếm, giờ, ngày tháng, giá tiền 23% (4 ý) | 四个 42%, 包子 42%, 学校 37%, 工作 37% | Bắt chi tiết: số, giờ, ngày, giá 32% |
| HSK 2 | Quan hệ chuyển ngoặt (虽然……但是/可是/不过/却) 15% (3 ý) · Phó từ 再/又/还 14% (3 ý) · So sánh (比 / 跟……一样 / 没有……那么) 14% (2 ý) | 七点 26%, 到家 26%, 太早 24%, 开始工作 24% | Bắt chi tiết: số, giờ, ngày, giá 15% |
| HSK 3 | Liên kết câu, mạch đoạn văn 39% (2 ý) · Phó từ phạm vi 都/也/只 36% (2 ý) · Lượng từ 28% (4 ý) | 还得 57%, 爬 57%, 楼梯 57%, 忘记 52% | Chọn từ theo ngữ cảnh 30% |
| HSK 4 | Liên kết câu, mạch đoạn văn 43% (3 ý) · Cấu trúc 一……就 / 越来越 / 越……越 37% (3 ý) · Quan hệ nhân quả (因为……所以/由于/因此) 36% (5 ý) | 后来 55%, 试着 55%, 所以 53%, 关掉 53% | Sắp xếp, liên kết câu 43% |
| HSK 5 | Liên kết câu, mạch đoạn văn 58% (3 ý) · Phó từ 再/又/还 50% (4 ý) · Quan hệ chuyển ngoặt (虽然……但是/可是/不过/却) 49% (11 ý) | 结论 67%, 附录 67%, 先看到 67%, 公园东门 63% | Sắp xếp, liên kết câu 62% |
| HSK 6 | Phủ định 不/没 64% (5 ý) · Quan hệ chuyển ngoặt (虽然……但是/可是/不过/却) 39% (22 ý) · Quan hệ nhân quả (因为……所以/由于/因此) 36% (7 ý) | — | Hiểu hành động, kế hoạch 53% |

⚠️ **HSK 6 chỉ có 4–9 lượt trả lời mỗi câu** nên chỉ để tham khảo. Ở HSK 6, "Quan hệ chuyển ngoặt" bị dồn nhiều ý vì danh mục chưa có nhóm riêng cho các cấu trúc 不是…而是 và 为了 (xem mục 4).

## 3. Câu khó nhất và vì sao hay nhầm (ví dụ)

| Cấp | Câu | % sai | Hay chọn nhầm | Vì sao (AI phân tích từ đề) |
|---|---|---|---|---|
| HSK 1 | 19 · Nghe | 42% | A (34%) | "两个" được nghe hai lần (ăn hai, cho bạn hai) nhưng tổng số mua là 四个. |
| HSK 2 | 23 · Nghe | 26% | B (14%) | B là giờ phim bắt đầu (电影八点开始), không phải giờ người nam về nhà. |
| HSK 3 | 12 · Nghe | 57% | B (32%) | B nhắc lại "năm tầng" thang máy lên được, nhưng câu hỏi là số tầng còn phải leo: 一层. |
| HSK 4 | 59 · Đọc | 55% | B (39%) | B có 所以 nối kết quả nhưng chỗ trống cần câu 留出时间 nối tiếp. |
| HSK 5 | 34 · Nghe | 79% | B (59%) | Nhầm "tài liệu phải sửa nhiều lần giảm" thành "số tài liệu nộp giảm". |

Số câu được suy từ thứ tự mã câu, cần Tech đối chiếu với số câu trên đề.

## 4. Chất lượng dữ liệu cần Học Bá / Tech xử lý

1. **2 ý có ghi chú "đáp án đang chờ Học Bá xác nhận"** (mã câu 100000041, ý 4–5, HSK 2 nghe chọn tranh). Đã loại khỏi thống kê.
2. **2 đề điền từ có bảng từ trong file đề lệch với đáp án đang chạy:** mã 100000105 (HSK 3) và 100000153 (HSK 4). Phần bảng từ có vẻ là bản sao của đề kề bên. Đáp án prod đã được server chấm khớp 100%, nên % sai vẫn đúng. Riêng tag và lý do nhầm của 2 đề này có độ chắc trung bình.
3. **Dạng chọn tranh không có mô tả tranh** trong file đề, nên không phân tích được vì sao chọn nhầm tranh (khoảng 40 ý ở HSK 1–3).
4. **Danh mục ngữ pháp chưa đủ cho HSK 5–6.** Nên bổ sung: "Cấu trúc 不是……而是 / phủ định–khẳng định", "Mục đích 为了", "除了……还/都", "Kết hợp từ (collocation)". Bản tiếp theo nên lấy danh sách điểm ngữ pháp chính thức của syllabus HSK 3.0 (11/2025) làm danh mục.
5. **2 câu điền từ HSK 6 có đáp án gần nghĩa mơ hồ:** giáo viên tự ghi phương án khác cũng dùng được (接受/采纳, 单一/唯一). Nên xem lại.

## 5. Giới hạn và bước tiếp theo

- **Tag do AI gắn:** độ chắc cao 276 ý, trung bình 93 ý, thấp 2 ý. Cần Học Bá duyệt mẫu (cột "GV duyệt" trong file xlsx) trước khi dùng cho học viên thật.
- **Mỗi điểm ngữ pháp có ít ý trong một đề:** số tổng quan toàn kỳ đáng tin vì có hàng trăm lượt trả lời mỗi ý. Số từng người chỉ nên hiện dạng gợi ý ôn, và trên dashboard đã ghi rõ.
- **Phần Viết AI:** cần xuất thêm danh sách lỗi (`errors[]` của AI chấm) thì mới tách được lỗi Viết theo điểm ngữ pháp.
- **Muốn thành "Smart Weakness Engine" thật:** gắn cùng danh mục cho ngân hàng câu luyện tập, để điểm yếu của từng người được cộng dồn qua mọi bài đã làm, không chỉ một đề thi.
