# Chiến lược — Trợ lý Dự án AI (em-thu-ky 2.0)

> **Cập nhật:** 21/06/2026 | **Nguồn:** Yêu cầu bởi Leader MKT — LuongTD
> Bản thiết kế năng lực: nâng em-thu-ky từ "ghi chép + nhắc lịch" thành Chánh văn phòng AI cho cả team MKT (8 người). Đọc khi quyết định ưu tiên/triển khai năng lực thư ký. Nội dung tổng hợp từ vòng phân tích đa góc (7 lens sinh năng lực + 1 vòng kiến trúc/phản biện).

---

## 1. Định hướng cốt lõi

Chuyển thư ký từ **người ghi chép** → **chánh văn phòng**: làm hộ 6 việc để con người dồn thời gian vào phần chỉ con người làm được — và không để việc nào rơi giữa các khe.

| Chế độ | Nghĩa |
|--------|-------|
| **Chuẩn bị hộ** | Dọn sẵn số liệu, tài liệu, gói pre-read trước khi người làm bắt tay |
| **Tổng hợp hộ** | Gom nhiều nguồn rời (review, comment, báo cáo) thành một bản đọc một chỗ |
| **Theo dõi hộ** | Điểm danh việc tồn, cam kết, deliverable — cái nào quá hạn, cái nào kẹt thầm lặng |
| **Cảnh báo hộ** | Phát hiện chỉ số bất thường & rủi ro sắp vỡ — kèm bằng chứng, không kêu suông |
| **Kết nối hộ** | Bắt việc chờ nhau giữa các bộ phận + route đúng chuyên gia trong 25 skill |
| **Soạn nháp hộ** | Viết sẵn email, brief, báo cáo đúng tông thương hiệu — con người biên tập rồi gửi |

**Quy mô:** 10 trụ cột · 18 năng lực chính + 5 bổ sung · roadmap 5 phase · 8 người được hỗ trợ.

**Thang độ tin cậy:**
- 🟢 **Chạy chắc** — làm được ngay trong phiên / server-side, không phụ thuộc gì chưa kiểm chứng.
- 🟡 **Có điều kiện** — phụ thuộc nề nếp nhập liệu (KB/status được cập nhật đều).
- 🔴 **Cần kiểm chứng** — phụ thuộc trợ lý tự chạy theo giờ (chưa verify được chạm data team theo giờ).

---

## 2. Bản đồ năng lực — 10 trụ cột

### Trụ 01 — Trí nhớ tổ chức
Biến kho tri thức + lịch sử quyết định thành "bộ não" biết tự lên tiếng.
- 🟢 **Hỏi-đáp tri thức nội bộ tức thì** (có dẫn nguồn + gói onboarding) — *Cả team*
- 🟢 **Trí nhớ quyết định** — vì sao chọn A thay B; cảnh báo khi có người định lật lại điều đã chốt — *Leader · PM*

### Trụ 02 — Sức khoẻ hàng đợi công việc
Mỗi sáng quét việc tồn + hồ sơ chờ duyệt của 8 người.
- 🟡 **Radar trách nhiệm** — triage việc & hồ sơ: quá hạn / sắp hạn / kẹt thầm lặng — *PM · Leader*
- 🟢 **Gác cổng proposal** — nhắc người duyệt + tự dọn hồ sơ khi chốt — *Leader · PM*
- 🟡 **Theo dõi follow-through** — đối chiếu việc với bằng chứng triển khai thật (lịch, post, số) — *PM · Leader*

### Trụ 03 — Biến trao đổi thành hành động
Bịt lỗ hổng lớn nhất hiện nay: cam kết phát sinh trong họp/chat hằng ngày đang rơi vì em-thu-ky chỉ ghi việc *sau khi* proposal được duyệt.
- 🟢 **Sổ Cam Kết** — bắt lời hứa từ chat/họp → việc có người + hạn + câu gốc làm bằng chứng — *Cả team*

### Trụ 04 — Bàn số liệu dọn sẵn
Tự chạy chuỗi script sẵn có (filter_data → extract_bm_period → anomaly_scan) trước khi chuyên gia mở phân tích.
- 🟢 **Bàn số liệu UA** — lọc + dựng CPI + so kỳ (PoP/YoY) + cờ ngày bất thường — *UA · Leader*
- 🟢 **Nháp Marketing Report Sheet** — tự điền cột B–F theo công thức Me/Re NoAdmob đã chốt — *Leader, trước họp Thứ 2*

### Trụ 05 — Gói chuẩn bị họp
Gom 4 nguồn rời (lịch + số thật + việc tồn + cam kết kỳ trước) thành một pre-read; biến họp từ "báo cáo lần lượt" thành "bàn đúng cái cần bàn".
- 🔴 **Gói chuẩn bị họp tự dựng** (bản theo yêu cầu chạy ngay; bản tự chạy theo lịch cần kiểm chứng) — *Leader · PM · cả team*

### Trụ 06 — Chuẩn bị social tuần
Chấm sẵn Pillar/Topic/Angle, xếp top–bottom theo hiệu suất, đặt sẵn câu hỏi "vì sao".
- 🟡 **Gói pre-analysis cho Social Manager** — *Social (CuongDQ · TamVTM)*

### Trụ 07 — Radar bất thường
Chỉ số lệch >20% thì tự sinh 2–3 giả thuyết *có địa chỉ data* (P0 Rule 6) rồi route chuyên gia — biến cảnh báo thành đầu việc điều tra làm sẵn 60%.
- 🔴 **Bản tin sáng** — chỉ số lạ + giả thuyết có bằng chứng + route — *Leader · UA*
- 🔴 **Voice-of-User Digest** — gom review/comment đa nguồn → chủ đề + cờ sóng tăng — *Social · Product Mkt · Product*

### Trụ 08 — Điều phối liên-bộ-phận
Đọc ngang 5 bộ phận để bắt việc chờ nhau và việc rơi giữa khe.
- 🟡 **Bản đồ việc chờ nhau** — blocker & việc vô chủ — *PM · Leader*
- 🔴 **Bắt phụ thuộc chéo đã biết** → dựng brief bàn giao (vd asa-cannibalization) — *PM · Leader · liên bộ phận*

### Trụ 09 — Theo dõi deliverable campaign
Đọc ngược masterplan + lịch campaign thành bảng điểm danh sống.
- 🔴 **Bảng điểm danh deliverable & cộng tác viên** (KHÔNG tự nhắc cộng tác viên ngoài) — *Campaign (AnhBTN) · PM*

### Trụ 10 — Soạn nháp & hỗ trợ quyết định
Phân loại nhu cầu → route đúng chuyên gia hoặc soạn nháp; khi đứng trước ngã ba thì bày evidence không thiên vị.
- 🟢 **Soạn nháp & route đúng chuyên gia** (tổng đài 25 skill) — *Cả team*
- 🟢 **Decision Brief** — so phương án, no-bias, qua the-evil — *Leader*
- 🟡 **Nháp Launch Brief** — feature/pricing mới, từ positioning + số đối thủ — *Product Mkt (TrangTTQ)*

---

## 3. Năm năng lực bổ sung (phát hiện khi phản biện)

1. **Đóng vòng sau họp** — tóm tắt kết quả họp → ghi quyết định + tạo đầu việc + cập nhật hồ sơ một lượt (nếu thiếu, pre-read tạo nhiều đầu vào mà output họp lại rơi).
2. **Theo dõi A/B test đang chạy** — test nào chạy, đủ mẫu chưa, tới hạn đọc kết quả chưa (chống bỏ chạy quá lâu / đọc non).
3. **Gác cổng brand-safety trên nháp** — tự soi mọi nháp copy/brief theo brand-safety + voice-zones trước khi trình người.
4. **Canh độ tươi của nguồn data** — cảnh báo "số tháng này chưa đổ vào" / "social kênh TW 3 tuần chưa export".
5. **Bản tóm tắt riêng từng người** — 2 phút trước khi vào việc: việc của tôi đang treo gì, ai chờ tôi, tôi chờ ai, số nào trong mảng tôi vừa động.

---

## 4. Lộ trình 5 phase (chắc trước, tham vọng sau)

| Phase | Chủ đề | Năng lực | Lý do thứ tự |
|-------|--------|----------|--------------|
| **01 — Quick win** | Trí nhớ + dọn số + bịt lỗ hổng cam kết | Hỏi-đáp tri thức · Bàn số liệu UA · **Sổ Cam Kết** · Gác cổng proposal | Công sức thấp, độ tin cậy cao, không cần trợ lý tự chạy theo giờ. Chứng minh giá trị ngay. |
| **02 — Theo dõi** | Phơi bày sức khoẻ hàng đợi + nháp tự mọc | Radar trách nhiệm · Trí nhớ quyết định · Report Sheet tự điền · Decision Brief | Sau Phase 1, KB đã đủ giàu để triage có nghĩa. |
| **03 — Chuẩn bị** | Gói chuẩn bị họp + chuẩn bị social tuần | Gói chuẩn bị họp · Pre-analysis social · Soạn nháp & route · Follow-through | Cần "viên gạch" Phase 1–2 làm đầu vào. Tiết kiệm 30–60 phút/người. |
| **04 — Chủ động** | Cảnh báo chủ động (cần kiểm chứng trước) | Bản tin sáng anomaly · Voice-of-User · Launch Brief | Lõi giá trị cần trợ lý tự chạy theo giờ chạm data — verify rẻ trước khi cam kết; phần kéo số tách riêng để luôn chạy chắc. |
| **05 — Tầm nhìn** | Chánh văn phòng thật sự — điều phối liên-bộ-phận | Bản đồ việc chờ nhau · Kết nối liên bộ phận · Campaign Tracker | Công sức + độ phụ thuộc cao nhất. Cần KB giàu + verify Phase 4. Có thể làm 1 bản thử nghiệm nhỏ sớm. |

**Top 3 nên làm trước (đều 🟢, in-session, reversible):**
1. **Sổ Cam Kết** — bịt lỗ hổng lớn nhất; mọi năng lực theo dõi phía sau đều cần nguồn cam kết này.
2. **Hỏi-đáp tri thức nội bộ** — độ tin cậy cao nhất, giá trị cho cả 8 người ngay, nuôi nề nếp ghi KB.
3. **Gác cổng proposal** — quick win chắc nhất, phần "bẻ hồ sơ duyệt thành đầu việc" đã có sẵn.

---

## 5. Tám nguyên tắc thiết kế (lan can)

1. **Chắc trước, tự chủ sau** — việc chạy chắc 100% ship trước; việc cần suy luận tự động dán nhãn "cần kiểm chứng" + luôn có bản chạy tay dự phòng.
2. **Trợ lý đề xuất — người duyệt** — không tự trả lời review, gửi mail, bấm duyệt, publish. Việc ra ngoài luôn qua một người chốt.
3. **Một nguồn sự thật** — tận dụng status/hồ sơ đã có, không dựng tracking song song. Bảng/dashboard chỉ là bản chiếu.
4. **Chống nhiễu thông báo** — cảnh báo kèm bằng chứng + việc-cần-làm, có ngưỡng rõ ràng, không dội danh sách phẳng.
5. **Mọi câu trả lời dẫn nguồn** — kèm địa chỉ file + ngày + mức tin cậy; không có thì nói "chưa có", không bịa.
6. **Không thiên vị, không quyết thay** — Decision Brief bày evidence không kèm khuyến nghị thắng-thua; phần số dùng từ trung tính.
7. **Ranh giới khi đọc data nhạy cảm** — tổng hợp nội bộ, không đẩy danh tính/lời hứa ra ngoài; gán người lấy từ team-roster, không đoán tên.
8. **25 chuyên gia làm tổng đài** — không ai cần nhớ skill nào tồn tại; nói nhu cầu, trợ lý route đúng người.

---

## 6. Chặn quyết định Phase 4–5 — verify cần làm trước

Trước khi cam kết tính năng "cảnh báo chủ động mỗi sáng": cần 1 spike rẻ xác nhận **trợ lý tự chạy theo giờ (scheduled cloud agent) có chạm được data team không** (gọi MCP Calendar/Workspace + đọc Raw Data/KB). Tin tốt: credentials + KB đã commit theo mã nguồn nên khả năng cao là được — nhưng phải thử 1 lần rồi mới hứa. Backbone luôn-chạy chắc chắn vẫn là Apps Script (server Google).
