# Insights — Chứng cứ mùa lễ Giáng sinh (US)

> **Cập nhật:** 28/10/2026 | **Nguồn:** nguồn công khai đọc trực tiếp ngày 03/10/2026 (APA, Hiệp hội Tâm thần Hoa Kỳ, Marist, Gallup, blog Google); Google Trends US kéo ngày 03/10/2026 và file tuần `Raw Data/Social Data/google_trends/gt_interest_over_time.csv` (ở gốc repo, kéo 25/09/2026); BusMetrics AA 2025 (`Raw Data/Business Metrics/2025/`) | **Yêu cầu bởi:** Leader MKT - LuongTD
> Bộ chứng cứ cho IMC Plan mùa lễ Q4/2026 của AA (campaign "Color Your Calm · Holiday Edition", thị trường US; workbook `plan_q4_2026` trong `config/campaign-workbook-registry.json`): cảm xúc mùa lễ ở Mỹ, hai đường cầu tìm kiếm theo mùa, số đơn tháng 12/2025 của AA. Chỉ giữ phần đã đọc trực tiếp ở nguồn gốc hoặc đã đối chiếu với dữ liệu trong repo. Đọc trước khi trích số mùa lễ cho Leader.

---

## Cách đọc độ tin ở file này

- Chưa mục nào đạt ✅ Verified (đòi đủ điểm dữ liệu, kiểm chiều ngược và loại nhiễu): mọi mục ở đây là 🟡 Likely.
- Hai loại 🟡: (a) số lấy từ nguồn ngoài repo (bài khảo sát công khai, lượt kéo Google Trends ghi ngoài repo), đọc trực tiếp ngày 03/10/2026 và chưa mở lại; (b) số nằm trong repo, đã kiểm lại ngày 28/10/2026 nhưng còn yếu tố gây nhiễu chưa loại (phần file tuần ở mục 2 và mục 3).
- Các khảo sát nói về dân số chung của Mỹ, không phải người dùng AA.

## 1. Cảm xúc mùa lễ ở Mỹ — khảo sát công khai

### APA/Harris Poll: căng thẳng mùa lễ (thực địa 14–16/11/2023)

**Loại:** Observation | **Độ tin:** 🟡 Likely

n = 2.061 người trả lời (bản PDF trên `apa.org`). 89% có ít nhất một nguồn căng thẳng: 58% lo tiền, 40% lo tìm quà, 38% nhớ người thân vắng mặt, 32% có quá nhiều việc phải làm, 30% chịu áp lực làm cho mùa lễ thật đặc biệt. Từ mô tả mùa lễ (% người chọn): Fun 50 · Joyous 49 · Exciting 45 · Fulfilling 28 · Relaxing 23; Stressful 40 · Overwhelming 34 · Exhausting 34. Đồng ý với câu: mùa lễ là dịp bên nhau 84%, vừa ngọt vừa đắng 72%, căng thẳng cản trở việc tận hưởng 43%, mùa lễ "như một cuộc thi" 36%.

### Hiệp hội Tâm thần Hoa Kỳ (American Psychiatric Association) / Morning Consult: công bố 18/11/2025

**Loại:** Observation | **Độ tin:** 🟡 Likely

n = 2.203, thực địa 4–5/11/2025. 41% dự kiến mùa lễ này căng thẳng hơn năm trước (khảo sát 2024: 28%); 48% lo nhớ người vắng mặt hoặc nỗi buồn mất mát; 46% lo quà; 31% thấy cô đơn; 44% nói mùa lễ giúp ích cho sức khoẻ tâm thần (2024 và 2023: 38%), 21% nói có hại.

### Marist: công bố 18/12/2025

**Loại:** Observation | **Độ tin:** 🟡 Likely

n = 1.440, thực địa 8–11/12/2025. 50% cho là mùa lễ giờ căng thẳng hơn, 50% cho là vui hơn (2022: 37% so với 61%); 82% thà ở nhà.

### Gallup: đăng 22/12/2025

**Loại:** Observation | **Độ tin:** 🟡 Likely

n = 1.016. Ngày khảo sát in trên trang là 1–15/12/2024 dù trang đăng 22/12/2025. 88% đón Giáng sinh; trong nhóm đó 96% tặng quà, 95% quây quần, 90% dựng cây thông, 86% xem phim mùa lễ.

### Blog Google, 15/12/2022

**Loại:** Observation | **Độ tin:** 🟡 Likely

Lượt tìm kiếm "cozy" ở Mỹ tăng mỗi mùa đông từ 2004 và đạt đỉnh vào tháng 12.

## 2. Hai đường cầu tìm kiếm theo mùa — Google Trends, US

### Từ khoá mang chủ đề Giáng sinh: đỉnh giữa tháng 12, giảm sâu sau 25/12

**Loại:** Observation | **Độ tin:** 🟡 Likely

Lượt kéo ngày 03/10/2026 bằng `scripts/google_trends_pull.py`; kết quả được ghi ngoài repo nên không có file gốc để mở lại. Chỉ số 0–100 của Google Trends:

- "christmas coloring pages": trung bình tháng 10 là 3,0, tháng 11 là 23,5, tháng 12 là 45,3, tháng 1–8 không quá 1,3. Tuần đỉnh 10–15/12 ở mọi năm 2021–2025. Giai đoạn 25–27/12 thấp hơn 1–24/12 từ 77% đến 81%, giai đoạn 28–31/12 thấp hơn từ 92% đến 94% (năm 2023–2025).
- "cozy christmas": các tuần đỉnh rơi vào 30/11–15/12 (năm 2023–2025).

### Từ khoá tô màu chung: còn tăng tới cuối tháng 12

**Loại:** Observation | **Độ tin:** 🟡 Likely

- **Lượt kéo 03/10/2026 (ngoài repo, chưa mở lại):** "coloring book" giai đoạn 28–31/12 cao hơn giai đoạn 1–24/12 là 35% (năm 2024) và 53% (năm 2025); riêng năm 2023 thấp hơn 17%. "coloring app" giai đoạn 25–27/12 cao hơn 40% (năm 2024) và 60% (năm 2025) nhưng giá trị chỉ từ 1 đến 6 nên nhiễu.
- **Đã đối chiếu 28/10/2026 với file tuần trong repo** (`gt_interest_over_time.csv`, US, 5 năm, tuần bắt đầu Chủ nhật, thang 0–100 tính trong cùng một lượt gọi): "coloring book" có tuần đỉnh quanh Giáng sinh dịch dần về cuối tháng 12: tuần 11/12/2022 là 62, tuần 17/12/2023 là 75, tuần 29/12/2024 là 100 (cao nhất cả chuỗi), tuần 21/12/2025 là 98 và tuần 28/12/2025 là 97. Cùng các tuần đó "color by number" giảm: năm 2025 từ 47 (tuần 14/12) xuống 29 (21/12) và 28 (28/12); năm 2024 từ 52 (tuần 15/12) xuống 21 (22/12) và 24 (29/12).
- **Yếu tố gây nhiễu chưa loại:** kỳ nghỉ cuối năm của trẻ em và gia đình có thể làm tăng tìm kiếm chung về tô màu; chưa tách khỏi nhu cầu của người lớn.

## 3. Số đơn và người dùng mới của AA vào tháng 12/2025

### BusMetrics tháng 12/2025: đơn và người dùng mới tăng từ 20/12

**Loại:** Observation | **Độ tin:** 🟡 Likely

Đã kiểm lại 28/10/2026 từ `Raw Data/Business Metrics/2025/AA_busMetrics_*_Q4_2025.csv` (cộng mọi thị trường và nền tảng cho `Số đơn`; riêng người dùng mới lấy `AA_busMetrics_US_iOS_Q4_2025.csv`).

- **`Số đơn`:** tháng 12/2025 có 59 đơn (iOS 53, Android 6). 42 đơn (71,2%) rơi vào 20–31/12 và 24 đơn (40,7%) vào 26–31/12. Đơn mỗi ngày: 0,89 (01–19/12), 3,0 (20–25/12), 4,0 (26–31/12). Black Friday 28/11/2025: 0 đơn. Tuần 25–31/10/2025: 3 đơn.
- **US iOS:** `New User Tổng` mỗi ngày là 14,9 (01–19/12), 24,8 (20–25/12), 47,3 (26–31/12), tức gấp 3,2 lần mức 01–19/12 (gấp 3,7 lần nếu lấy nền 03–19/12 là 12,7). Chi `ME Ads Install` mỗi ngày giai đoạn 26–31/12 cao hơn mức nền từ 4,8% (nền 01–19/12) đến 13,9% (nền 03–19/12). So với nền 01–19/12, giai đoạn 26–31/12 có `User Organic` mỗi ngày đi từ 4,95 lên 19,83 (gấp 4,0 lần) và `User Ads` từ 12,84 lên 31,50 (gấp 2,5 lần).
- **Yếu tố gây nhiễu chưa loại:** (1) mẫu nhỏ, cả tháng chỉ 59 đơn; (2) thử thách Christmas Challenge chạy từ 10/12/2025 (iOS 1.2.2; theo ghi chú phiên 03/10/2026, chưa kiểm lại; bảng `event` của DB admin có sự kiện Christmas 2025, xem `data-notes/admin-db.md`); (3) giá lúc đó thấp hơn nay: gói tháng US iOS 4,99 USD tới 06/01/2026, hiện 12,99 USD (`product/packages-pricing.md`).
- **Giới hạn nguồn:** báo cáo bán hàng ASC theo ngày chỉ có từ 05/04/2026 (`Raw Data/Business Metrics/ASC Sales/_pull_coverage.json`), nên BusMetrics là nguồn duy nhất cho số đơn tháng 12/2025.

## 4. Đã tìm nhưng chưa thấy (lượt tìm 03/10/2026)

Nghiên cứu về hoài niệm riêng cho Giáng sinh; Pinterest Predicts cho "cozy"; Mintel và WGSN; khảo sát Pew từ 2023; số liệu gần đây về đột biến lượt cài ngày 25–27/12; tỉ lệ iPad hoặc Apple Pencil được mua làm quà ở Mỹ; hiệu quả quảng cáo của Lake và Pigment; kết quả sự kiện Halloween "Dark Academy" và Christmas Challenge 2025 của chính AA. Chưa thấy không có nghĩa là không tồn tại.

## 5. Cách dùng

- Khi trích cho Leader: ghi nguồn và ngày đọc; số khảo sát là dân số chung của Mỹ, không dùng làm bằng chứng về người dùng AA.
- Theo chỉ đạo của Leader MKT - LuongTD ngày 04/10/2026, thông điệp campaign dựa trên ba cảm giác Cozy · Dreamy · Nostalgia và một thông điệp xuyên suốt từ ngoài app vào trong app; không dựng khung "vui nhưng căng thẳng". Số liệu căng thẳng ở mục 1 chỉ là nguồn tham chiếu.
- Ý "iPad làm quà tặng" vẫn là giả thuyết (⚠️ Assumption): file này không có số liệu hỗ trợ.
- Các số liệu ngoài khác từng được agent báo lại trong lượt tìm 03/10/2026 (khảo sát chi tiêu mùa lễ, nghiên cứu hoài niệm, nghiên cứu tô màu và tâm trạng, giá creator) chưa được mở lại ở nguồn gốc nên không đưa vào file này; muốn dùng phải mở nguồn gốc trước.
