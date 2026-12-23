# Insights — Global

> **Cập nhật:** 04/2026 | **Nguồn:** Phỏng vấn chủ sản phẩm, quan sát nội bộ
> Insights chung áp dụng toàn cầu: seasonality, hành vi nghỉ lễ, JLPT cycle. Đọc khi phân tích cross-market.

---

## Mùa vụ / Seasonality

### Kỳ thi JLPT
- **Thời gian:** 2 lần/năm — tháng 7 và tháng 12
- **Tác động:** Mùa cao điểm ôn tập là 2-3 tháng trước kỳ thi
  - Trước JLPT T7: cao điểm T4-T6
  - Trước JLPT T12: cao điểm T9-T11
- **Khi so sánh:** T7 và T11 là cặp tương đương (đều trước JLPT)
- ⚠️ **Phân biệt THÁNG THI và THÁNG CAO ĐIỂM — hai thứ khác nhau:**
  - **Tháng thi = T7, T12.** Dùng để *khử mùa vụ* khi so kỳ (YoY cùng tháng).
  - **Tháng cao điểm nhu cầu = T4–T6 và T9–T11** (2–3 tháng TRƯỚC kỳ thi). Dùng để *quyết định tăng bid / đẩy ngân sách*.
  - Nhầm hai cái này là **tăng giá thầu đúng vào tháng đáy** (T7–T8 là vùng trũng, ngay sau kỳ thi T7).
- **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026

### Nghỉ lễ = AU giảm (ngược ngành khác)
> Type: Observation | Confidence: ✅ | Source: Sếp chia sẻ, 10/04/2026

- Education app có hành vi **nghịch mùa** so với retail/entertainment: khi user được nghỉ lễ, AU GIẢM vì không ai học trong kỳ nghỉ
- Các ngành khác (e-commerce, entertainment) sức mua/engagement TĂNG khi nghỉ lễ → edu ngược lại
- **Holidays thực sự (nghỉ học/nghỉ làm) — AU GIẢM:**
  - VN/TW: Tết Nguyên Đán (T1-T2, di chuyển hàng năm) — nghỉ 7-10 ngày
  - JP: Golden Week (cuối T4-đầu T5), Obon (T8), nghỉ đông (cuối T12-đầu T1)
  - ID: **Eid/Lebaran** (cuối Ramadan, nghỉ ~3-5 ngày) — CHỈ Eid là holiday thực sự
  - Global: Nghỉ hè (T7-T8)
- **Cultural events KHÔNG phải holiday — KHÔNG nhất thiết giảm AU:**
  - ID: **Ramadan** (~30 ngày, nhịn ăn sáng→tối) — KHÔNG nghỉ học/nghỉ làm. Người Indonesia vẫn đi học, đi làm bình thường. Buổi tối có thể ở nhà nhiều hơn (sau iftar). Ramadan ≠ holiday, KHÔNG tự động assume AU giảm
- **Phân biệt quan trọng:** Holiday (nghỉ thật, không học) vs Cultural event (thay đổi hành vi nhưng vẫn hoạt động bình thường). Chỉ holidays mới là seasonal factor cho AU decline. Cultural events cần verify hành vi cụ thể trước khi cite.
- **Khi phân tích:** KHÔNG flag AU giảm trong tháng có holiday thực sự là anomaly
- **Khi thiết kế campaign:** Holidays → focus Awareness/Engagement, đẩy Sale TRƯỚC kỳ nghỉ. Cultural events (Ramadan) → có thể vẫn chạy campaign bình thường, verify trước.
- **YoY caveat:** Kỳ nghỉ di chuyển (Tết, Eid) distort cả 2 tháng liền kề. Ramadan di chuyển ~10 ngày/năm nhưng impact AU KHÔNG rõ ràng như holiday — cần check data per year

### Xu hướng doanh thu theo năm 2025
- Đỉnh: T3 (2.30 tỷ) — mùa ôn thi trước JLPT T7
- Đáy: T12 (1.54 tỷ)
- Xu hướng giảm dần Q1→Q4, ngoại trừ nhịp phục hồi T9

## Hành vi user

### CR tổng tăng 84% trong 2025
> Type: Observation | Confidence: ✅ | Source: BusMetrics Total 2025, phân tích 04/2026

- %CR tổng tăng từ 1.27% lên 2.34% trong năm 2025
- Đồng thời user giảm 42% — ít user nhưng CR cao hơn

### Giảm ads trong app có thể là nguyên nhân CR tăng
> Type: Hypothesis | Confidence: 🟡 | Source: Suy diễn từ timing giảm ads trùng CR tăng, 04/2026

- Timing giảm tần suất ads trùng với CR tăng (correlation)
- Chuỗi nhân quả giả thuyết: giảm ads → UX tốt hơn → user sẵn sàng trả tiền
- Confounders chưa loại trừ: thay đổi pricing/packaging, product updates, seasonal, user base quality thay đổi (user giảm 42% — có thể chỉ heavy users còn lại)

### ARPPU không nên so sánh giữa các thị trường
- Sức mua khác nhau giữa các nước (JP > TW > VN > ID)
- Giá gói sản phẩm khác nhau (ID có giá riêng, thấp hơn)
- ARPPU chỉ nên so sánh cùng thị trường qua các kỳ (MoM, YoY)
- **Nguồn:** Phỏng vấn chủ sản phẩm, 04/2026

### Tết Nguyên Đán 2026 rơi T2, 2025 rơi T1 — ảnh hưởng YoY
> Type: Observation | Confidence: ✅ | Source: Báo cáo kinh doanh T2/2026, 09/04/2026

- Tết 2026: 17/02/2026 (rơi TRONG tháng 2). Tết 2025: 29/01/2025 (rơi tháng 1)
- T2/2025 = tháng post-Tết bình thường (inflated baseline), T2/2026 = tháng có Tết (depressed)
- So sánh YoY T2/2026 vs T2/2025 bị distort cho VN, TW (Tết) và ID (Ramadan)
- Ramadan 2026 bắt đầu ~18/02/2026 (~10 ngày trong T2), Ramadan 2025 = 01/03/2025 (0 ngày T2) → ID bị Ramadan impact
- **ID KHÔNG ăn Tết Nguyên Đán** — Imlek chỉ nghỉ 1 ngày, cộng đồng gốc Hoa 1.2%. 90% user Mazii ID = học sinh SMA/SMK, không bị Tết ảnh hưởng.
- **Khi phân tích T2 YoY: luôn ghi caveat.** Cross-check: VN/TW dùng T3 (clean). ID cần T4 (T3 vẫn Ramadan).

### Trade-off giảm ads: chỉ VN có net positive (T2/2026)
> Type: Observation | Confidence: ✅ | Source: Báo cáo kinh doanh T2/2026, 09/04/2026

- Chính sách giảm tần suất ads (T8-9/2025): Admob giảm 54% YoY tổng (-361M)
- Nhưng Transfer tổng CŨNG giảm -21.6% (-225M) do User decline
- **Chỉ VN có trade-off positive:** ΔAdmob -31M + ΔTransfer +63M = net +32M
- Tất cả markets khác: Admob giảm VÀ Transfer giảm → net negative
- Kết luận: Admob decline expected, nhưng Transfer decline (do User giảm) là vấn đề thực cần giải quyết

## eCPM theo mùa
- Q4 (tháng 10-12): eCPM thường cao hơn do advertisers đẩy mạnh chi tiêu cuối năm
- Giải thích tại sao Admob tăng 11% T7→T11 dù giảm tần suất ads

## Target Audience — 3 nhóm High Value User

### Core 1: Sinh viên Việt Nam học tiếng Nhật
- Đặc biệt từ khoa tiếng Nhật đại học (partnership ĐH Hà Nội)
- Nhu cầu: luyện JLPT, du học, đi làm Nhật
- Thanh toán chủ yếu qua Transfer (~60% revenue VN)

### Core 2: Người Việt + người nước ngoài đang sống tại Nhật
- **High value user** — dùng Mazii như công cụ hỗ trợ cuộc sống hàng ngày
- Tra từ nhanh, dịch văn bản, đọc hiểu kanji trên biển báo/tài liệu
- Nhu cầu thực dụng, sử dụng thường xuyên, retention cao
- 40% reach page FB VN đến nhóm này

### Core 3: Học viên tiếng Nhật trên toàn thế giới
- Bất kỳ ai học tiếng Nhật ở bất kỳ quốc gia nào
- Mazii phục vụ nhu cầu phổ quát: tra từ, học kanji, luyện JLPT
- **Nguồn:** Sếp chia sẻ trực tiếp, phiên 04/2026
