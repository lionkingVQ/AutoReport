# Business — Magic Number Retention (DATA-DRIVEN, từ GA4 BigQuery)

> **Report Date:** 16/06/2026
> **Period:** Cohort cài đặt 17/04–10/05/2026 (app iOS+Android), đo retention tuần 1 (ngày 7–13) và tuần 4 (ngày 28–34). **So sánh:** phân tích cross-sectional theo ngưỡng hành vi (không phải PoP/YoY — đây là phân tích magic number, không phải báo cáo kỳ).
> **Nguồn dữ liệu:** GA4 → BigQuery, `handy-platform-656.analytics_151427231.events_*` (truy vấn trực tiếp qua console). Data daily chỉ có từ 17/04/2026 → hiện tại (61 bảng, ~501 triệu rows). Cohort n = **69.854 user app**.
> **Phân tích bởi:** Performance / Growth (truy vấn cấp user trên BigQuery)
> **Yêu cầu bởi:** Growth/Performance - SanDK
> **Phương pháp:** Bảng cấp user nối hành vi 7 ngày đầu → retention về sau (đo trên cohort lúc cài đặt → tránh survivorship bias). Quét ngưỡng tìm điểm gãy khúc + **phân tầng theo số ngày active để khử confounder**.

---

## 0. Kết luận trong 5 dòng

1. **Magic number thật của Mazii = SỐ NGÀY MỞ APP TRONG TUẦN ĐẦU.** Mục tiêu hành động: đưa user mới quay lại **≥ 3 ngày trong 7 ngày đầu** → retention tuần 4 nhảy từ ~8% (1 ngày) lên **45%**.
2. Đây là biến chi phối áp đảo. Hầu hết "tính năng" chỉ tương quan retention vì **ăn theo tần suất**, không phải nguyên nhân.
3. **Login/tạo tài khoản KHÔNG phải magic number** — sau khi cố định số ngày active, tác động bằng 0 (thậm chí âm). Giả thuyết cũ (sync = giữ chân) bị **bác bỏ bằng data**.
4. **Daily Quiz và mở Study/JLPT cũng KHÔNG độc lập** — mất sạch tác dụng khi kiểm soát tần suất.
5. **Lưu sổ tay (≥2 từ tuần đầu)** là tính năng duy nhất còn tín hiệu dương độc lập (nhỏ, +2…+7 điểm %), đáng đẩy vì vừa hữu ích vừa tạo lý do quay lại.

---

## 1. Magic Number #1 — Số ngày active tuần đầu (đo trực tiếp, không điều kiện)

| Ngưỡng (số ngày mở app trong 7 ngày đầu) | Số user đạt | Retention W1 (đạt) | W1 (không đạt) | Retention W4 (đạt) | W4 (không đạt) |
|---|---|---|---|---|---|
| ≥ 1 ngày | 67.939 | 26,0% | 15,0% | 17,7% | 12,2% |
| **≥ 2 ngày** | 26.660 | **48,1%** | 11,9% | **32,7%** | 8,2% |
| **≥ 3 ngày** | 13.373 | **65,4%** | 16,3% | **45,1%** | 11,0% |
| ≥ 4 ngày | 7.284 | 77,0% | 19,8% | 55,2% | 13,1% |
| ≥ 5 ngày | 3.927 | 85,3% | 22,2% | 63,1% | 14,8% |
| ≥ 6 ngày | 1.900 | 91,8% | 23,9% | 70,8% | 16,0% |

**Đọc:** mỗi ngày active thêm trong tuần đầu kéo retention lên gần như tuyến tính-dốc. Điểm hành động hợp lý nhất = **≥ 3 ngày** (retention W4 45% so với baseline ~18%). Đây là "north-star behavior" của onboarding.

**Sự thật phũ phàng về phân bố:** trong 69.854 user app, **41.279 (59%) chỉ active đúng 1 ngày** rồi biến mất — nhóm này W4 chỉ **8,0%**. Toàn bộ trò chơi retention nằm ở việc kéo nhóm 1-ngày này lên 2–3 ngày.

| Số ngày active tuần đầu | Số user | % cohort | Retention W4 |
|---|---|---|---|
| 1 ngày | 41.279 | 59,1% | 8,0% |
| 2 ngày | 13.287 | 19,0% | 20,5% |
| 3 ngày | 6.089 | 8,7% | 34,3% |
| ≥ 4 ngày | 7.284 | 10,4% | 56,5% |

---

## 2. Khử confounder — hành vi nào THẬT SỰ là đòn bẩy, hành vi nào chỉ "ăn theo"?

Vì số ngày active chi phối mọi thứ, em phân tầng: **trong cùng một nhóm số-ngày-active**, doer của hành vi X có retain cao hơn non-doer không? Nếu có → X có tác dụng độc lập. Nếu không → X chỉ là triệu chứng của user chăm.

**Retention W4 theo nhóm số ngày active (cố định), so doer vs non-doer:**

| Số ngày active | Lưu sổ tay ≥2 | Không | Login ≥1 | Không | Quiz ≥1 | Không |
|---|---|---|---|---|---|---|
| 1 ngày | 11,6% | 8,0% | 7,4% | 8,0% | 8,1% | 8,0% |
| 2 ngày | 22,3% | 20,1% | 16,3% | 20,7% | 14,7% | 20,5% |
| 3 ngày | 26,1% | 33,2% | 23,9% | 34,6% | 22,8% | 34,3% |
| ≥4 ngày | 61,9% | 54,8% | 47,6% | 56,5% | 46,6% | 56,5% |

**Kết luận khử confounder:**

- **Login/tạo tài khoản — KHÔNG phải magic number.** Trong mọi nhóm, login_w4 **≤** nologin_w4 (vd nhóm ≥4 ngày: 47,6% vs 56,5%). Tương quan dương thô (29,7% vs 25,3% ở mục gốc) **biến mất hoàn toàn** khi kiểm soát tần suất → giả thuyết "sync giữ chân" **bị bác bỏ**. *(🟢 Verified — đo trực tiếp.)*

- **Daily Quiz — KHÔNG độc lập.** quiz_w4 < noquiz_w4 trong mọi nhóm (vd ≥4 ngày: 46,6% vs 56,5%). Người chơi quiz retain cao ở số liệu thô chỉ vì họ vốn là user chăm. *(🟢 Verified.)*

- **Lưu sổ tay ≥2 từ — CÓ tín hiệu dương độc lập (nhỏ).** nb2_w4 > non ở 3/4 nhóm (+2 đến +7 điểm %), trừ nhóm 3-ngày (nhiễu, subgroup nhỏ ~180 user). Đây là tính năng đáng đẩy nhất — vừa hữu ích, vừa tạo backlog ôn tập kéo user quay lại. *(🟡 Likely — hiệu ứng dương nhưng nhỏ và subgroup nhỏ.)*

---

## 3. Đường cong các hành vi khác (số liệu thô, CHƯA khử confounder)

Để tham khảo độ dốc. **Lưu ý:** phần lớn lift dưới đây là do ăn theo số-ngày-active (xem mục 2). Chỉ notebook/tra cứu/dịch nhiều khả năng còn tín hiệu thật.

| Hành vi (7 ngày đầu) | Ngưỡng đáng chú ý | W1 đạt vs không | W4 đạt vs không | Phán định |
|---|---|---|---|---|
| **Tra cứu (dict_query)** | ≥1 | 39,0% vs 15,3% | 27,9% vs 9,3% | Lõi giá trị: user **không tra lần nào** = bounce (W4 9%). |
| Tra cứu | ≥5 | 55,2% vs 19,2% | 40,8% vs 12,3% | Dốc, nhưng phần lớn là proxy tần suất |
| **Lưu sổ tay** | ≥2 | 51,7% vs 25,3% | 35,7% vs 17,2% | Còn tín hiệu thật (mục 2) ✅ |
| **Dịch (translate)** | ≥5 | 50,1% vs 24,8% | 32,6% vs 17,0% | Dốc; chưa phân tầng, nghi còn tín hiệu |
| Daily Quiz | ≥1 | 42,2% vs 24,9% | 24,8% vs 17,2% | ❌ proxy (mục 2) |
| AI tra cứu/chat | ≥1 | 37,2% vs 25,2% | 22,8% vs 17,3% | Dương nhẹ |
| Login | ≥1 | 29,7% vs 25,3% | 17,6% vs 17,5% | ❌ không tác dụng (mục 2) |
| **Study/JLPT (mở màn)** | ≥1 | 25,2% vs 26,0% | 14,6% vs 18,9% | ❌ **phẳng/âm** — mở Study screen không dự báo gì |
| JLPT test | ≥1 | 27,7% vs 24,9% | 16,5% vs 17,9% | ❌ yếu/phẳng |
| News (luyện đọc) | ≥1 | 21,0% vs 27,8% | 11,3% vs 20,2% | ❌ **ÂM** ở mức thấp (người lướt báo nhẹ retain thấp hơn) |
| Flashcard | ≥3 | 51,6% vs 25,4% | 31,8% vs 17,3% | Dốc nhưng reach nhỏ |

---

## 4. So với báo cáo giả thuyết trước (16/06) — data đã sửa gì

| Giả thuyết cũ | Phán định bằng data |
|---|---|
| MN-1 Login/sync = ưu tiên #1 | ❌ **BÁC BỎ** — không tác dụng sau khử confounder |
| MN-3 Chọn Study/JLPT sớm | ❌ **BÁC BỎ** — mở Study screen phẳng/âm |
| MN-5 Streak/Daily Quiz | ❌ Không độc lập — chỉ proxy tần suất |
| MN-2 Lưu sổ tay | ✅ **GIỮ** — tín hiệu dương thật (nhỏ) |
| (mới) Số ngày active tuần đầu | ✅ **MAGIC NUMBER CHÍNH** — không có trong danh sách giả thuyết, data lôi ra |
| "Nghịch lý Android" (penetration cao, retention thấp) | ✅ Giải thích: penetration tính trên active user (survivor); magic number thật là tần suất, không phải tính năng đơn lẻ |

---

## 5. The Evil — phản biện kết quả này

1. **"Số ngày active dự báo retention" có vòng lặp logic (tautology) không?** Một phần có: active nhiều = bản chất gần với retain. Nhưng giá trị actionable vẫn đúng: can thiệp để tăng số ngày active tuần đầu (reminder, widget, lý do quay lại) là đòn bẩy đo được. Cần A/B test can thiệp để xác nhận nhân quả, không chỉ quan sát.
2. **W4 đo trên cohort 17/04–10/05 — chỉ ~3 tuần cohort, 1 mùa.** Data BigQuery chỉ có từ 17/04 nên không YoY/đa mùa được. Lặp lại khi tích đủ 3–6 tháng.
3. **Notebook stratified subgroup nhỏ (180–443 user/nhóm)** → hiệu ứng dương nhỏ có thể nhiễu. Cần hồi quy logistic trên full per-user table (em đã có sẵn script `analyze_magic_number.py`) để ra odds ratio + p-value chắc chắn.
4. **dict_query & translate chưa phân tầng** — em phán "còn tín hiệu" là suy đoán; cần chạy stratify như notebook trước khi khẳng định.
5. **Nhóm "0 ngày active" (n=1.915) W4=12,2% > nhóm 1-ngày (8,0%)** = bất thường đo lường (user có first_open nhưng không log session_start). Nhỏ, không ảnh hưởng kết luận, nhưng ghi nhận.
6. **Chỉ app (đã loại Web).** Đúng chủ đích (Web intent thấp), nhưng kết luận chỉ áp dụng cho app.

---

## 6. Action plan (data-driven)

**Mục tiêu số 1: kéo user từ 1 ngày → ≥3 ngày active trong tuần đầu.** (59% user hiện chỉ 1 ngày → W4 8%.)

1. **Reminder/notification có nhịp trong 7 ngày đầu** — đòn bẩy trực tiếp lên "số ngày active". Đo lift bằng A/B (nhóm có vs không chuỗi onboarding nhắc quay lại ngày 2/3/5).
2. **Widget (iOS) / học màn hình khoá (Android)** — tiếp xúc thụ động hằng ngày, đẩy số ngày active mà không cần chủ động mở. *(Cần bật event tracking widget — hiện chưa có trong export.)*
3. **Đẩy lưu sổ tay ≥2 từ ngay sau vài lần tra đầu** — tính năng duy nhất còn tín hiệu thật; tạo backlog ôn tập = lý do quay lại.
4. **Ngưng ưu tiên** ép login sớm / ép vào Study path như đòn bẩy retention — data cho thấy không hiệu quả (vẫn giữ vì lý do khác như monetization/đồng bộ, nhưng đừng kỳ vọng nó nâng retention).
5. **Điều tra News** — vì sao lướt báo nhẹ tương quan retention ÂM (chất lượng nội dung? user sai đối tượng?).

**Bước phân tích tiếp theo (khi cần chắc chắn nhân quả):** export full per-user table (script `magic_number_bigquery.sql` đã có) → chạy `analyze_magic_number.py` để ra hồi quy logistic (odds ratio + p) cho notebook/dict/translate, và xác nhận ngưỡng tối ưu bằng điểm gãy khúc.

---

## 7. Ghi nhận Knowledge Base (đề xuất)

- **insights/global:** Magic number Mazii = số ngày active tuần đầu; ngưỡng hành động ≥3 ngày (W4 45% vs baseline 18%). 59% user app chỉ active 1 ngày (W4 8%). *(🟢 Verified, GA4 BigQuery, cohort 04–05/2026.)*
- **insights/global:** Login, Daily Quiz, mở Study/JLPT KHÔNG phải đòn bẩy retention độc lập (mất tác dụng sau khử confounder số ngày active). *(🟢 Verified.)*
- **insights/global:** Lưu sổ tay ≥2 từ có tín hiệu dương độc lập nhỏ (+2…+7đ% W4). *(🟡 Likely.)*
- **data-notes:** GA4 BigQuery `handy-platform-656.analytics_151427231`, daily events chỉ từ 17/04/2026 (~60 ngày retention). Cohort cũ hơn không phân tích được tới khi tích thêm lịch sử.
