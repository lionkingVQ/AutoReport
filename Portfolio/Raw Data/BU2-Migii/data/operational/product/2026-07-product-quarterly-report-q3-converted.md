# Báo cáo Product Quý — Q3/2026 (Tháng 7 Actual + Kế hoạch T8-T9)

> **Nguồn:** `data/raw/product/Migii - New Product Quarterly Report Format.xlsx`
> **Ngày convert:** 2026-08-05
> **Phạm vi:** Q3/2026 (T7 actual, T8-T9 plan) + LIONS T7 + Applying AI

---

## 1. Applying AI Report

| Đầu mục sử dụng AI | Mô tả |
|---|---|
| PRD | Brainstorm với synthesized research/insight từ AI để làm PRD + diagram |
| SRS | SRS tự động từ PRD + Design |
| Fix bug Firebase | Fix lỗi tự động từ Firebase |
| UI Frontend | Code giao diện tự động từ SRS + Figma |
| Discovery | Market/Competitor/User Research; Synthesizing; Funnel GA4 Discovery |
| Test | Tạo Test case tự động từ SRS |
| Auto Test | Đang làm cùng với staff (hiện chủ yếu là unit test) |
| Daily alert/report | Cảnh báo các bất thường về luồng onboarding và payment/paywall |
| Auto reply | Auto reply store reviews + Thematic report |

---

## 2. Migii JLPT

### 2.1 Metric T7/2026

| Chỉ số | Mục tiêu | Thực đạt | Cùng kỳ tháng trước | Cùng kỳ năm | % vs Mục tiêu | % vs Tháng trước | % vs Năm trước |
|---|---|---|---|---|---|---|---|
| Doanh thu | 1,567,327,429 | 1,533,947,647 | 2,263,101,868 | 1,241,891,838 | 97.9% | -32.2% | +23.5% |
| User Tổng | 124,186 | 119,123 | 155,897 | 106,978 | 95.9% | -23.6% | +11.4% |
| CR | 2.48% | 1.85% | 2.57% | 2.32% | 74.6% | -28.0% | -20.3% |
| ARPU | 488,000 | 696,616 | 564,928 | 500,763 | 142.7% | +23.3% | +39.1% |
| LTV/CAC | — | 4.44 | 4.92 | 5.91 | — | -9.8% | -24.9% |
| D1 | 35% | 19.87% | 22.58% | 20.08% | 56.8% | -12.0% | -1.0% |
| D7 | 10% | 5.07% | 6.75% | 5.56% | 50.7% | -24.9% | -8.8% |
| D30 | 3% | 1.83% | 2.74% | 1.75% | 61.0% | -33.2% | +4.6% |
| TOS (phút) | 18 | 12.98 | 16.96 | 12.17 | 72.1% | -23.5% | +6.7% |
| Rating | 4.7 | 4.63 | 4.63 | 4.67 | 98.5% | 0% | -0.9% |

**Insight (JLPT T7):**
Mức tăng trưởng doanh thu so với cùng kỳ năm ngoái là tương đương nhau giữa ngày thi và ngày không phải ngày thi → tăng trưởng ổn định. CR sụt giảm do việc các ngày thi đầu tháng không còn bán đề dự đoán lẻ. Bằng chứng là tích CR×ARPU vẫn tăng so với cùng kỳ năm.

Các chỉ số engagement và retention đều thể hiện việc sụt giảm sau thi. So với cùng kỳ năm thì các chỉ số quan trọng như D7 sụt giảm nhưng TOS lại tăng thêm → có thể chỉ dấu cho việc các action tăng thời gian học đã có hiệu quả.
→ **Cần focus vào việc tăng D7 trở lại nếu muốn tiếp tục theo đuổi mô hình subscription.**

### 2.2 Metric T8/2026 (Target)

| Chỉ số | Mục tiêu T8 |
|---|---|
| D1 | 35% |
| D7 | 10% |
| D30 | 3% |
| TOS | 18 phút |
| Rating | 4.7 |

### 2.3 Action T7/2026 (Actual)

| Nhóm Mục tiêu | Phân loại | Task | Mô tả | Giai đoạn | Tình trạng | Đánh giá kết quả | Next step |
|---|---|---|---|---|---|---|---|
| Tăng Retention | Theo kế hoạch | Event sinh nhật | Triển khai wrapped up theo hướng tích hợp vòng quay may mắn ngày sale | Đo lường | Đã hoàn thiện | Event triển khai không hiệu quả, tỉ lệ tương tác lẫn quay lại cực thấp. Rút ra bài học: các event không liên quan tới việc học không có nhiều tác dụng với JLPT | Nên bớt thời gian và effort dành cho các event không liên quan học |
| Tối ưu vận hành | Theo kế hoạch | Đề dự đoán | Chuẩn bị trước cho đề dự đoán tháng 12 | Vận hành Content, Vận hành Tech | Đang triển khai | — | — |
| Tối ưu vận hành | Phát sinh | Xử lý vấn đề bản quyền | Xử lý toàn bộ vấn đề bản quyền các đề thi: gen lại toàn bộ các câu nghe JLPT & JFT; xử lý trao đổi câu đề JFT; xóa bỏ ngữ pháp | Phát hành | Đã hoàn thiện | — | — |
| Tối ưu vận hành | Theo kế hoạch | Cải thiện UI/UX tính năng theo feedback | Cải thiện UI/UX các dạng có nhiều câu con; cải thiện UI/UX chuyển phần trong thi thử | Phát hành | Đã hoàn thiện | — | — |

### 2.4 Kế hoạch T8/2026

| Nhóm Mục tiêu | Task | Mô tả | Giai đoạn | PIC |
|---|---|---|---|---|
| Tăng Engagement | Cải thiện tính năng hồ sơ học tập | Tăng tỉ lệ làm luyện tập; bổ sung thêm các lỗi và nhận xét liên quan các câu được gán nhãn, để user được luyện tập cụ thể hơn. Báo cáo và hướng dẫn học tập 3 tầng: tổng quan, kỹ năng, chi tiết từng dạng | Vận hành Design, Vận hành Tech | PM |
| Tăng CR | Flexzone | Thêm dữ liệu kết quả thi thật để cải thiện AI dự đoán điểm. Tăng doanh thu cho thời điểm biết điểm cuối tháng 8 | Vận hành Design, Vận hành Tech | PM |
| Tăng Retention | Cải thiện tính năng thi thử | Nâng cấp tính năng Đấu trường: bổ sung chế độ phòng thi ảo | Research | PM |
| Tăng TOS | Cải thiện UI/UX tính năng theo feedback | — | — | PM |

### 2.5 Kế hoạch T9/2026

| Nhóm Mục tiêu | Task | Mô tả | PIC |
|---|---|---|---|
| Tăng Retention | Bổ sung zone tăng điểm | Thêm kho các lỗi hay sai khi user đã trải qua X bài học để cải thiện điểm dự đoán | PM |
| Tăng Engagement | Tích hợp AI Tutor vào app | AI giải thích chi tiết; hỏi đáp khi làm luyện tập. Nghiên cứu trước AI gia sư cho từ vựng | PM |
| Tăng Retention | Cá nhân hóa lộ trình học/thi | Thúc đẩy tỉ lệ luyện tập & làm test dựa trên việc cá nhân hóa lộ trình dài ngày theo AI gán nhãn. Review lại về độ ưu tiên và độ quan trọng | PM |

---

## 3. Migii TOPIK

### 3.1 Metric T7/2026

| Chỉ số | Mục tiêu | Thực đạt | Cùng kỳ tháng trước | Cùng kỳ năm | % vs Mục tiêu | % vs Tháng trước | % vs Năm trước |
|---|---|---|---|---|---|---|---|
| Doanh thu | 521,699,487 | 376,914,686 | 409,674,252 | 364,673,408 | 72.2% | -8.0% | +3.4% |
| Total User | 33,242 | 34,985 | 37,255 | 35,905 | 105.2% | -6.1% | -2.6% |
| CR | 1.95% | 1.42% | 1.54% | 1.24% | 72.8% | -7.8% | +14.5% |
| ARPPU | 790,697 | 758,380 | 713,718 | 815,824 | 95.9% | +6.3% | -7.0% |
| LTV/CAC | 5.0 | 2.42 | 2.99 | 2.41 | 48.4% | -19.1% | +0.4% |
| D1 | 20% | 18.75% | 18.16% | 14.69% | 93.8% | +3.2% | +27.6% |
| D7 | 5% | 4.57% | 4.44% | 3.83% | 91.4% | +2.9% | +19.3% |
| D30 | 2% | 1.54% | 1.74% | 1.63% | 77.0% | -11.5% | -5.5% |
| TOS (phút) | 18 | 10.8 | 10.94 | 11.62 | 60.0% | -1.3% | -7.1% |
| Rating | 4.6 | 4.49 | 4.5 | 4.55 | 97.6% | -0.2% | -1.3% |

### 3.2 Metric T8/2026 (Target)

| Chỉ số | Mục tiêu T8 |
|---|---|
| Doanh thu | 500,154,032 |
| Total User | 31,333 |
| CR | 1.95% |
| ARPPU | 800,678 |
| LTV/CAC | 5.0 |
| D1 | 20% |
| D7 | 5% |
| D30 | 2% |
| TOS | 18 phút |
| Rating | 4.6 |

### 3.3 Action T7/2026 (Actual)

| Nhóm Mục tiêu | Phân loại | Task | Mô tả | Giai đoạn | PIC | Tình trạng | Đánh giá kết quả | Next step |
|---|---|---|---|---|---|---|---|---|
| Tăng Retention | Theo kế hoạch | Module lộ trình | Chia lại lộ trình theo kỹ năng | Vận hành Content | PM | Chưa triển khai | — | Tạm dừng update |
| Tăng Engagement | Theo kế hoạch | Module đấu trường từ vựng | Thêm lượt nhiệm vụ; phần thưởng; đáp án bài làm | Vận hành Design | PM | Đã hoàn thiện | — | — |
| Tăng CR | Theo kế hoạch | Cập nhật gói bán trên web | — | — | DevLead | Đã hoàn thiện | Không thể đo lường | — |
| Tăng CR | Phát sinh | Update lại giá tại thị trường KR | — | — | PO | Đã hoàn thiện | Sau khi update lại giá, doanh thu vẫn chưa back lại so với giai đoạn trước | Đánh giá lại cùng MKT |
| Tăng Engagement | Phát sinh | Cải thiện một số điểm chạm UI/UX trong app | — | — | PO | Đã hoàn thiện | Không thể đo lường | — |

### 3.4 Kế hoạch T8/2026

| Nhóm Mục tiêu | Task | Mô tả | PIC |
|---|---|---|---|
| Tăng Engagement | Module từ vựng | Ẩn dạng luyện nói; lộ trình từ vựng chia theo lộ trình thay vì theo list → guide user học; bổ sung dạng bài tập cho từ vựng (theo SBT); bổ sung hình ảnh cho từ vựng (đánh giá lại với AI) | PM |
| Tăng Engagement | Thêm module dự đoán điểm số | Bổ sung AI dự đoán điểm | PM |
| Tăng TOS | Cải thiện UI/UX bài làm trên web | — | PM |

### 3.5 Kế hoạch T9/2026

| Nhóm Mục tiêu | Task | Mô tả | PIC |
|---|---|---|---|
| Tăng TOS | Cải thiện module luyện tập | Cải tiến phần luyện viết: chỉnh sửa lại UX làm bài. Theo kỹ năng: cho luyện tập toàn bộ các dạng của kỹ năng (hiện tại chỉ được luyện theo từng dạng). Luyện tập câu sai: Error Breakdown → thuật toán giúp break các câu sai thành các đơn vị từ vựng, ngữ pháp → add vào sổ tay | PM |
| Tăng Retention | Cải thiện các tính năng thi | Set mục tiêu và đếm ngược thời gian thi | PM |
| Tăng CR | Thêm đề dự đoán trên web | Bổ sung luồng làm và bán đề trên web | PM |

---

## 4. Migii HSK

### 4.1 Metric T7/2026

| Chỉ số | Mục tiêu | Thực đạt | Cùng kỳ tháng trước | Cùng kỳ năm | % vs Mục tiêu | % vs Tháng trước | % vs Năm trước |
|---|---|---|---|---|---|---|---|
| Doanh thu | 418,626,765 | 241,929,577 | 230,086,960 | 229,188,390 | 57.8% | +5.1% | +5.6% |
| Total User | 35,612 | 38,220 | 36,416 | 34,992 | 107.3% | +4.9% | +9.2% |
| CR | 1.82% | 0.95% | 0.97% | 0.97% | 52.2% | -2.1% | -2.1% |
| ARPPU | 638,137 | 668,314 | 653,656 | 676,072 | 104.7% | +2.2% | -1.1% |
| LTV/CAC | 5.0 | 3.75 | 3.93 | 5.05 | 75.0% | -4.6% | -25.7% |
| D1 | 25% | 18.12% | 18.41% | 19.44% | 72.5% | -1.6% | -6.8% |
| D7 | 7% | 4.11% | 4.29% | 4.82% | 58.7% | -4.2% | -14.7% |
| D30 | 3% | 1.25% | 1.32% | 1.73% | 41.7% | -5.3% | -27.7% |
| TOS (phút) | 15 | 9.02 | 9.27 | 10.27 | 60.1% | -2.7% | -12.2% |
| Rating | 4.6 | 4.63 | 4.63 | 4.72 | 100.7% | 0% | -1.9% |

### 4.2 Metric T8/2026 (Target)

| Chỉ số | Mục tiêu T8 |
|---|---|
| Doanh thu | 488,070,046 |
| Total User | 38,124 |
| CR | 1.97% |
| ARPPU | 638,797 |
| LTV/CAC | 5.0 |
| D1 | 25% |
| D7 | 7% |
| D30 | 3% |
| TOS | 15 phút |
| Rating | 4.6 |

### 4.3 Action T7/2026 (Actual)

| Nhóm Mục tiêu | Phân loại | Task | Mô tả | Giai đoạn | PIC | Tình trạng | Đánh giá kết quả | Next step |
|---|---|---|---|---|---|---|---|---|
| Không xác định | Theo kế hoạch | Release module mới HSK | Hangen | Phát hành | PO | Done | Số người trải nghiệm: 1,500. Completion rate: 55%. RR D1: 8.6% | Tiếp tục cải thiện chất lượng |

### 4.4 Kế hoạch T8/2026

| Nhóm Mục tiêu | Task | Key Metric | PIC | Tình trạng |
|---|---|---|---|---|
| Không xác định | Update module mới HSK | — | — | — |
| Tăng CR | Đề dự đoán HSK T8 | 300 đơn | PO | In Progress |

### 4.5 Kế hoạch T9/2026

| Task |
|---|
| Update module mới HSK |

---

## 5. Báo cáo LIONS — Tháng 7/2026

### Đã làm tốt

**TOPIK:**
- Sau khi gộp gói AI → user có xu hướng mua nhiều hơn gói token lẻ → kích cầu tăng ARPPU
- Chỉ số: ARPPU tăng 6% so với tháng trước

**JLPT:**
- Đã quy chuẩn hóa được việc gen câu hỏi/đề thi: đã có bộ logic gen theo từng nhãn lẫn tiêu chí QC kiểm tra chất lượng đầu ra cho các câu hỏi JLPT; chỉ còn vấn đề liên quan giải thích vẫn cần manual input → Tạo tiền đề quan trọng trong năng lực gen đề thi sau này
- Chỉ số: Đã có thể độc lập tạo câu hỏi/đề & giảm sự phụ thuộc vào BTV & CTV

### Chưa làm tốt

**TOPIK:**
- Rev của thị trường KR vẫn chưa back lại được về giai đoạn trước khi thay đổi giá
- Chỉ số: Sau khi giảm giá, doanh thu giảm 50% tại thị trường KR (~40tr)

**JLPT:**
- Các sự kiện không liên quan thi đang không có tính hook đối với user JLPT → Với JLPT chỉ nên làm các sự kiện gắn với hành trình học/ôn/thi của user
- Chỉ số: Event sinh nhật cho kết quả tương tác (<5%) và tỉ lệ quay lại thấp (sticky rate ≥ 3 days ~ 1.75%)

### Vấn đề/Rào cản

- JLPT vẫn gặp các rắc rối liên quan bản quyền, phần ngữ pháp mới làm lại hiện tại vẫn bị gỡ

### Giải pháp

- Xử lý triệt để lại toàn bộ các vấn đề bản quyền nội dung
- Ngữ pháp → gen lại toàn bộ ví dụ và format mới lại để độc lập về mặt sản xuất

---

## 6. Review Quý 2/2026 (Tham khảo)

### Migii JLPT 🟢

Doanh thu Q2: ~4.84 tỷ VNĐ — quý tốt nhất lịch sử, tăng trưởng YoY đều cả 3 tháng (+20.3% → +7.9% → +42.8%). Tháng 6 đạt 2.26 tỷ — vượt target 4.5%, cao nhất mọi thời đại.

- **Driver chính:** Đề dự đoán JLPT kỳ T7 + exam season kéo CR lên 2.98% (+69% YoY) và số đơn tăng +131% MoM trong tháng 6. JP và TW là hai engine tăng trưởng xuyên suốt quý (JP +60% YoY T4, TW +77% YoY T6).
- **Hiệu quả chi phí:** Me/Re cải thiện liên tục từ 24.5% (T4) → 23.1% (T5) → 20.3% (T6) — mức tốt nhất lịch sử, vượt target.
- **Rủi ro:** ARPU giảm -22.8% MoM tháng 6 do đề dự đoán giá rẻ kéo mix xuống; VN sụt giảm liên tục (-21% YoY T4, -20.6% YoY T6); các A/B test khóa tính năng tại KR/TH/MM chưa cho significant improvement.

### Migii TOPIK 🟡

Doanh thu Q2: ~1.25 tỷ VNĐ — quý phân cực rõ rệt: T4 tốt (+27.5% YoY) nhờ dư âm kỳ thi TOPIK 105, T5 sụt sâu (-33% MoM) do off-season + budget cut chủ động, T6 phục hồi (+21.8% MoM) nhưng vẫn miss target 16%.

- **Driver chính:** CR cải thiện mạnh YoY xuyên suốt quý (+76% T4, +88.6% T5, +4.1% T6) — cho thấy product monetization đang tốt lên thực chất. T6 có thêm động lực từ seeding viral TW/HK (TW +60tr, HK +10tr MoM).
- **Hiệu quả chi phí:** Budget cut T5 là quyết định đúng — profit tăng +22.4% YoY dù revenue giảm. User Organic T6 đạt +87% YoY — mạnh nhất lịch sử, xác nhận brand awareness cải thiện không phụ thuộc ads.
- **Rủi ro:** VN — thị trường lõi 66% revenue — sụt -32.3% YoY tháng 6; KR chỉ đạt 36% target T6; đề dự đoán kỳ 106 impact kém hơn kỳ 105 (seasonal + cách bán).

---

## Ghi chú convert

- File gốc có 20 sheets, bao gồm Q1-Q2-Q3 cho cả action và metric của JLPT, TOPIK, HSK. File converted này chỉ lấy **Q3/2026** (mới nhất) + LIONS T7 + Review Q2 làm tham khảo.
- Các sheet Q1 và Q2 action/metric không được convert vì đã cũ, có thể tra lại từ file gốc nếu cần.
- Metric T8-T9 chỉ có cột Mục tiêu (target), chưa có actual.
- Cột `Product Expense` tất cả sản phẩm đều trống (chưa có data).
- Các ô `#DIV/0!` trong file gốc (do chưa có actual data) đã được loại bỏ.
- Sheet `Hướng dẫn` là template hướng dẫn điền form, không convert.
