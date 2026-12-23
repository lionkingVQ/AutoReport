---
date: 2026-04-24
owner: Product Lead (Chris)
purpose: Định nghĩa NSM và yêu cầu dashboard theo dõi NSM cho portfolio Migii (JLPT / TOPIK / HSK)
audience: Tất cả member Migii (Product, BA, Data, Tech, Marketing)
status: Draft — chờ review trước khi gửi BI team
---

# NSM Dashboard Requirements — Migii Portfolio

## 1. Định nghĩa North Star Metric

**NSM của Migii = Số câu đúng / tuần**

> Đây là chỉ số đo trực tiếp giá trị học tập tạo ra cho user mỗi tuần. Tăng NSM = user học được nhiều hơn và đang tiến bộ thực sự.

### Công thức phân rã

```
NSM (Số câu đúng / tuần)
  = Tổng câu hỏi đã làm / tuần
  × Tỷ lệ đúng trung bình

Trong đó:
  Tổng câu hỏi đã làm / tuần
    = WAU
    × (Tổng câu hỏi đã làm / WAU)

  Tổng câu hỏi đã làm / WAU
    = (Lượt hoàn thành Practice / WAU × Số câu TB / Practice)
    + (Lượt hoàn thành Exam / WAU    × Số câu TB / Exam)
```

**Lưu ý định nghĩa:**
- "Câu đã làm" = câu user đã submit đáp án (không tính bỏ giữa bài)
- "Hoàn thành" = user đến màn kết quả (ResultPractice / ResultTest), không tính bỏ dở
- "Tuần" = Mon–Sun (ISO week)
- Practice và Exam tách riêng vì số câu khác nhau rất lớn (Practice ~10–20 câu, Exam ~35–110 câu tùy JLPT level)

---

## 2. Danh sách chỉ số cần đo

### 2.1 NSM (1 chỉ số)

| # | Tên chỉ số | Cách tính | Mục đích / Lý do đo | Nguồn |
|---|---|---|---|---|
| 1 | **Số câu đúng / tuần** | SUM(questions_answered × accuracy_rate) gộp toàn bộ user trong tuần | North Star Metric — đo trực tiếp giá trị học tập tạo ra cho user mỗi tuần | Firebase Analytics / Backend API |

### 2.2 Thành phần trực tiếp NSM (3 chỉ số)

| # | Tên chỉ số | Cách tính | Mục đích / Lý do đo | Nguồn |
|---|---|---|---|---|
| 2 | Tổng câu hỏi đã làm / tuần | SUM(tất cả câu hỏi user đã submit đáp án) trong tuần, bất kể đúng hay sai | Tử số của NSM trước khi nhân accuracy. Nếu NSM giảm, kiểm tra metric này trước để tách nguyên nhân do volume hay do chất lượng | Firebase / Backend API |
| 3 | Tổng câu hỏi đã làm / WAU | Tổng câu hỏi đã làm ÷ WAU | Đo mức độ học tập trung bình mỗi user active. Cho biết engagement depth, không chỉ đếm đầu user | Firebase / Backend API |
| 4 | Tỷ lệ đúng trung bình (%) | Số câu đúng ÷ Tổng câu đã trả lời × 100 | Thành phần thứ hai của NSM. Phản ánh chất lượng học — user đang tiến bộ hay chỉ làm nhiều mà không hiểu bài | Backend API / QuestionDB |

### 2.3 Drill-down — Tại sao Questions/WAU thay đổi (4 chỉ số)

| # | Tên chỉ số | Cách tính | Mục đích / Lý do đo | Nguồn |
|---|---|---|---|---|
| 5 | Lượt hoàn thành bài / WAU — Practice | Số lần user đến màn ResultPractice ÷ WAU | Khi Questions/WAU giảm, metric này xác định nguyên nhân: user làm ít bài hơn hay bỏ giữa chừng nhiều hơn | Firebase event: `result_practice_view` |
| 6 | Lượt hoàn thành bài / WAU — Exam | Số lần user đến màn ResultTest ÷ WAU | Tương tự #5 cho đề thi thử. Tách riêng vì số câu/exam lớn hơn Practice rất nhiều | Firebase event: `result_test_view` |
| 7 | Số câu TB / lượt hoàn thành — Practice | AVG(số câu trong mỗi Practice completion) | Phát hiện thay đổi độ dài bài luyện ảnh hưởng đến NSM | Backend API |
| 8 | Số câu TB / lượt hoàn thành — Exam | AVG(số câu trong mỗi Exam completion) | Tương tự #7 cho đề thi. Phân tách theo level N5–N1 | Backend API |

### 2.4 User base (3 chỉ số)

| # | Tên chỉ số | Cách tính | Mục đích / Lý do đo | Nguồn |
|---|---|---|---|---|
| 9 | WAU (Weekly Active Users) | Distinct user_id có ≥1 câu hỏi đã submit trong tuần | Mẫu số của toàn bộ cây NSM. WAU tăng nhưng NSM không tăng → engagement per user đang giảm | Firebase Analytics |
| 10 | D7 Retention Rate (%) | % user có hành động học tập trong ngày 7 sau ngày đầu | **Leading indicator** mạnh nhất cho WAU tuần tới. D7 tăng → WAU tăng sau 1–2 tuần | Firebase Analytics |
| 11 | Engaged User Rate (%) | % WAU có ≥3 lượt hoàn thành bài/tuần (Practice + Exam) | Tách casual user (1–2 bài/tuần) với engaged user (3+). Engaged user đóng góp không cân xứng vào NSM | Firebase / Backend API |

> **Benchmark Q1/2026 (JLPT):** D7 actual 4,38–5,37% vs target 10% 🔴

### 2.5 Accuracy drill-down (6 chỉ số)

| # | Tên chỉ số | Cách tính | Mục đích / Lý do đo | Nguồn |
|---|---|---|---|---|
| 12 | Tỷ lệ đúng — Vocabulary (%) | Câu Từ vựng đúng ÷ Tổng câu Từ vựng đã làm × 100 | Phát hiện kỹ năng yếu nhất. Accuracy thấp → vấn đề content quality hoặc độ khó không phù hợp | Backend API / QuestionDB |
| 13 | Tỷ lệ đúng — Grammar (%) | Câu Ngữ pháp đúng ÷ Tổng câu Ngữ pháp đã làm × 100 | Như #12. Grammar N3–N1 đang thin content — accuracy thấp có thể phản ánh content gap | Backend API / QuestionDB |
| 14 | Tỷ lệ đúng — Reading (%) | Câu Đọc hiểu đúng ÷ Tổng câu Đọc hiểu đã làm × 100 | Như #12 | Backend API / QuestionDB |
| 15 | Tỷ lệ đúng — Listening (%) | Câu Nghe hiểu đúng ÷ Tổng câu Nghe hiểu đã làm × 100 | Như #12. Lưu ý: 600 câu audio pending re-gen — accuracy giảm có thể do audio quality | Backend API / QuestionDB |
| 16 | Tỷ lệ đúng theo Level | Accuracy rate riêng cho N5 / N4 / N3 / N2 / N1 | Phát hiện mismatch content difficulty vs trình độ user theo từng market | Backend API / QuestionDB |
| 17 | Accuracy WoW Delta — Learning Velocity | (Accuracy tuần này − tuần trước) ÷ Accuracy tuần trước × 100 | Questions/WAU tăng nhưng Accuracy không tăng = user làm nhiều mà không học được | Backend API |

---

## 3. Yêu cầu Dashboard PowerBI

### 3.1 Date Controls

| Control | Kiểu | Giá trị / Options | Bắt buộc? | Ghi chú |
|---|---|---|---|---|
| Date Range — Start | Date picker | Ngày bắt đầu | Bắt buộc | Default: đầu tuần hiện tại (Monday) |
| Date Range — End | Date picker | Ngày kết thúc | Bắt buộc | Default: ngày hôm nay |
| Compare Date — Start | Date picker | Ngày bắt đầu kỳ so sánh | Tùy chọn | User tự set thủ công (WoW, MoM, YoY đều dùng cách này) |
| Compare Date — End | Date picker | Ngày kết thúc kỳ so sánh | Tùy chọn | Nên cùng số ngày với Date Range |
| Week definition | Config cố định | Mon–Sun (ISO week) | Bắt buộc | Áp dụng nhất quán toàn dashboard |
| Warning range lẻ tuần | Label tự động | Cảnh báo khi Date Range không tròn tuần | Bắt buộc | NSM là weekly metric — range lẻ gây số lệch |
| Data freshness label | Label tự động | "Dữ liệu cập nhật lúc: [timestamp]" | Bắt buộc | D7 Retention chỉ hiển thị đến tuần T-2 |

> **Về WoW comparison:** Không cần toggle cứng. User tự set Date Range (tuần này) và Compare Date (tuần trước) — linh hoạt hơn và có thể compare bất kỳ kỳ nào.

### 3.2 Filter Controls (Slicers)

| # | Filter | Kiểu | Options | Cascading? | Ghi chú |
|---|---|---|---|---|---|
| 1 | **Project** | Dropdown / Single-select | JLPT / TOPIK / HSK | Có — Level phụ thuộc Project | Filter cấp cao nhất, chọn trước |
| 2 | **Level** | Dropdown / Multi-select | JLPT: N5, N4, N3, N2, N1 · TOPIK: Level 1–6 · HSK: HSK 1–6 | Có — cascading từ Project | Dropdown thay đổi options theo Project |
| 3 | Platform | Dropdown / Multi-select | iOS / Android / Web | Không | ⚠️ iOS Analytics đang disabled — data iOS thiếu cho đến khi fix |
| 4 | Country | Dropdown / Multi-select | VN / JP / KR / TW / ID / Other | Không | Tên "Country" theo cấu trúc BI hiện tại |
| 5 | User Type | Dropdown / Multi-select | Free / Premium | Không | Tách để tránh mix signal khi phân tích NSM |

---

## 4. Lưu ý kỹ thuật cho BI team

1. **D7 Retention:** Chỉ hiển thị đến tuần **T-2** (tuần hiện tại và T-1 chưa đủ 7 ngày để tính). Dev cần xử lý logic này, không để show số 0 hoặc số chưa đầy đủ.

2. **iOS Analytics disabled:** `IS_ANALYTICS_ENABLED = false` trong `GoogleService-Info.plist`. Data iOS từ Firebase sẽ không có cho đến khi fix. Segment Platform = iOS sẽ báo thiếu data — cần có label cảnh báo trên dashboard.

3. **Định nghĩa "active user":** WAU = distinct user có ≥1 câu hỏi submit, **không phải** chỉ mở app. Cần thống nhất với data team trước khi build.

4. **Nguồn data Practice vs Exam:** Firebase events cần phân biệt `result_practice_view` vs `result_test_view`. Cần confirm với Tech team event naming hiện tại đang dùng đúng tên này chưa.

5. **Calendar table:** PowerBI cần bảng Calendar với trường `week_start_date` (Monday) để DAX time intelligence hoạt động đúng.

---

## 5. File đính kèm

- **Excel chi tiết:** `Chris-private-zone/generated-report/product/2026-04-24-nsm-dashboard-requirements.xlsx` (2 sheets: Metrics + Date & Filter Requirements) — liên hệ Chris để lấy file

---

## Related Documents

- [[jlpt-overview]] — Migii JLPT feature map và metrics snapshot Q1/2026
- [[topik-overview]] — Migii TOPIK feature map
- [[hsk-overview]] — Migii HSK feature map
- [[migii-overview]] — Portfolio overview
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028
