# Business — TỔNG HỢP Magic Number Retention + Action (Mazii App)

> **Report Date:** 16/06/2026
> **Period:** Cohort cài đặt 17/04–10/05/2026 (app iOS+Android), n = **69.854 user**. Outcome: retention tuần 1 (W1 = active ngày 7–13) và tuần 4 (W4 = active ngày 28–34).
> **Nguồn dữ liệu:** GA4 → BigQuery `handy-platform-656.analytics_151427231.events_*` (truy vấn cấp user trực tiếp). Data daily chỉ từ 17/04/2026.
> **Phân tích bởi:** Performance / Growth · **Yêu cầu bởi:** Growth/Performance - SanDK
> **Phương pháp:** Đo trên cohort lúc cài đặt (tránh survivorship bias). Mọi tín hiệu tính năng đều **khử confounder bằng phân tầng theo số ngày active tuần đầu** — vì số ngày active là biến chi phối.
> **Liên kết:** chi tiết tại `...magic-number-findings_2026-04_05.md` và `...magic-number-deepdive-search-translate-notebook_2026-04_05.md`.

---

## 0. Bối cảnh — đọc trước

- **Baseline:** cohort app W1 ~26%, W4 ~18%. **59% user chỉ active đúng 1 ngày rồi rời đi (W4 chỉ 8%)** — đây là điểm rò rỉ lớn nhất.
- **Web tách riêng:** Web ~94,6% volume nhưng D1 ~1,1% (intent thấp). Mọi magic number dưới đây chỉ áp dụng cho **app**; KPI retention phải tách App vs Web.
- **"Magic number" thật** = ngưỡng hành vi sớm còn dự báo retention **sau khi khử confounder**. Cảnh báo xuyên suốt: đây là **tương quan**; muốn chốt nhân quả phải A/B test can thiệp.

---

## 1. Bảng tổng hợp tất cả Magic Number

| # | Magic Number | Ngưỡng | Tác động (W4, đã khử confounder) | Độ tin | Hạng |
|---|---|---|---|---|---|
| **MN-1** | **Số ngày active tuần đầu** | **≥ 3 ngày** | 8% (1 ngày) → 34% (3) → 56% (≥4) | 🟢 Verified | **Lõi** |
| **MN-2** | **Số lượt tra cứu tuần đầu** | **≥ 5 lượt** | +6 đến +27đ% mọi nhóm tần suất | 🟢 Verified | Cao |
| **MN-3** | **Dùng cách nhập viết tay / camera / giọng nói khi tra** | ≥ 1 lần | viết tay +18,9đ%, camera +15,0đ%, voice +7,2đ% | 🟢 Verified (camera/voice n nhỏ) | Cao |
| **MN-4** | **Tra kanji / bộ thủ (học mặt chữ)** | ≥ 1 lần | kanji +6,6đ%, bộ thủ +4,4đ% | 🟢 Verified | Vừa |
| **MN-5** | **Lưu sổ tay** | ≥ 2 từ | +2 đến +7đ% (nhiễu, không nhất quán) | 🟡 Likely | Thấp |
| — | Dịch (translate) | — | ≈0 sau khử confounder | 🟢 Verified | ❌ Không phải lever |
| — | Login / tạo tài khoản | — | ≈0 / âm | 🟢 Verified | ❌ Bác bỏ |
| — | Daily Quiz / streak | — | ≈0 / âm | 🟢 Verified | ❌ Bác bỏ |
| — | Mở Study / JLPT path | — | phẳng / âm | 🟢 Verified | ❌ Bác bỏ |
| — | Ôn sổ tay / Flashcard | — | âm (−7…−13đ%) | 🟡 Likely | ❌ Cần điều tra UX |
| — | News (lướt báo nhẹ) | — | âm | 🟢 Verified | ❌ Điều tra |

---

## 2. Chi tiết từng Magic Number + Action

### MN-1 — Số ngày mở app trong tuần đầu (≥3 ngày) · 🟢 Lõi

**Số liệu (không điều kiện):**

| Số ngày active tuần đầu | % cohort | Retention W4 |
|---|---|---|
| 1 ngày | 59,1% | 8,0% |
| 2 ngày | 19,0% | 20,5% |
| 3 ngày | 8,7% | 34,3% |
| ≥4 ngày | 10,4% | 56,5% |

Đây là biến chi phối áp đảo — mọi tính năng khác chỉ là cách để đẩy con số này lên. Mục tiêu: kéo user từ 1 ngày → ≥3 ngày trong tuần đầu.

**Action:**
1. **Chuỗi reminder/notification onboarding theo nhịp ngày 2–3–5** (không chỉ ngày 1). Đây là đòn bẩy trực tiếp nhất lên "số ngày active". A/B: nhóm có vs không chuỗi nhắc → đo lift số-ngày-active & W4.
2. **Widget (iOS) + học màn hình khoá (Android)** — tiếp xúc thụ động hằng ngày, đẩy số ngày active mà user không cần chủ động mở. *(Cần bật event tracking widget — hiện chưa có trong export để đo.)*
3. **Mục tiêu vận hành:** đặt KPI onboarding = "% user mới đạt ≥3 ngày active trong tuần đầu" thay vì các KPI tính năng rời rạc.

---

### MN-2 — Số lượt tra cứu tuần đầu (≥5 lượt) · 🟢 Cao

**Số liệu (tra ≥5 vs <5, W4, theo nhóm số ngày active):** +5,9đ% (1 ngày) · +9,7đ% (2) · +11,7đ% (3) · +26,8đ% (≥4). Giữ tín hiệu dương ở **mọi** nhóm → đòn bẩy độc lập thật, không phải proxy. User **không tra lần nào** = bounce (W4 ~9%).

**Action:**
1. **Bảo vệ trải nghiệm tra cứu cốt lõi:** kết quả nhanh, gợi ý từ liên quan, **không chặn paywall sớm** ở luồng tra cứu (paywall nên đặt sau khi đã tạo giá trị).
2. **Dẫn dắt đạt ≥5 lượt tra có giá trị trong tuần đầu:** gợi ý "từ liên quan / từ đồng nghĩa / ví dụ" sau mỗi lần tra để tạo chuỗi tra cứu tự nhiên.
3. **Đo lường:** thêm "đạt ≥5 lượt tra tuần đầu" làm milestone activation phụ.

---

### MN-3 — Cách nhập: viết tay / camera / giọng nói (≥1 lần khi tra) · 🟢 Cao

**Số liệu (nhóm active 2–3 ngày, baseline W4 ~24,8%):** viết tay 41,2% vs 22,3% (**+18,9đ%**) · camera 38,9% vs 23,9% (**+15,0đ%**) · giọng nói 31,2% vs 24,0% (+7,2đ%). Đây là tín hiệu **"người học có nhu cầu thực tế"** — gặp chữ ngoài đời → viết tay/chụp/nói để tra, khác hẳn gõ text.

**Action:**
1. **Đưa 3 cách nhập này lên sớm trong onboarding tra cứu** — tooltip/gợi ý "thử viết tay chữ kanji bạn thấy" hoặc "chụp ảnh để tra" trong vài lần tra đầu.
2. **A/B test có kiểm soát:** nhóm được giới thiệu viết tay/camera vs không → đo lift số-ngày-active & W4 (xác nhận nhân quả, vì hiện là tương quan + subgroup camera/voice nhỏ).
3. **Tăng độ hiện diện nút camera/viết tay** ngay ở thanh nhập tra cứu chính (giảm ma sát khám phá).

---

### MN-4 — Tra kanji / bộ thủ (học mặt chữ) (≥1 lần) · 🟢 Vừa

**Số liệu (nhóm active 2–3 ngày):** kanji +6,6đ%, bộ thủ (radical) +4,4đ%. Người đào sâu mặt chữ Hán = học nghiêm túc, giữ chân tốt hơn. (Ngữ pháp ≈0, audio/JaJa âm — không phải lever.)

**Action:**
1. **Khuyến khích khám phá chi tiết kanji** sau khi tra từ: nổi bật nút "xem chi tiết hán tự / thứ tự nét / bộ thủ".
2. **Gắn kanji vào chuỗi tra cứu** (MN-2): từ → kanji trong từ → bộ thủ, tạo mạch học sâu.
3. Không đầu tư đẩy ngữ pháp/audio/JaJa như đòn bẩy retention (data trung tính/âm).

---

### MN-5 — Lưu sổ tay (≥2 từ tuần đầu) · 🟡 Thấp / có điều kiện

**Số liệu:** dương nhỏ (+2…+7đ%) nhưng **không nhất quán** (âm ở nhóm 3-ngày, subgroup 180–443 nhiễu). Là tính năng duy nhất trong nhóm sổ tay còn tín hiệu dương — nhưng yếu.

**Action:**
1. **Gợi ý lưu từ sau vài lần tra đầu** (nhẹ nhàng, không ép) — chi phí thấp, upside nhỏ.
2. **KHÔNG đặt cược lớn** vào sổ tay như đòn bẩy retention chính cho tới khi xác nhận bằng hồi quy logistic.

---

## 3. Những thứ KHÔNG phải Magic Number (đừng dùng làm KPI retention)

Tất cả đều tương quan dương ở số liệu thô nhưng **mất tác dụng / âm sau khi khử confounder** (cố định số ngày active):

- **Login / tạo tài khoản:** ≈0 / âm. Giả thuyết "sync giữ chân" **bị bác bỏ**. (Vẫn giữ vì monetization/đồng bộ, nhưng đừng kỳ vọng nâng retention.)
- **Daily Quiz / streak:** ≈0 / âm. Người chơi quiz retain cao chỉ vì vốn chăm.
- **Mở Study / JLPT path:** phẳng/âm. Mở màn Study không dự báo gì.
- **Dịch (translate):** ≈0. Tiện ích tra nhanh, dùng xong rời đi.
- **Ôn sổ tay / Flashcard:** **âm** (−7…−13đ%). ⚠️ Action: **điều tra UX vòng ôn** — vì sao mở ôn lại gắn retention thấp (event chỉ đo "mở màn", không đo chất lượng ôn; đừng kết luận "ôn có hại").
- **News (lướt báo nhẹ):** âm. ⚠️ Action: điều tra chất lượng nội dung / đối tượng.

---

## 4. The Evil — giới hạn chung (áp dụng cho mọi kết luận trên)

1. **Tương quan ≠ nhân quả.** Mọi magic number là tín hiệu quan sát. Đặc biệt MN-3 (viết tay/camera) có thể chỉ *đánh dấu* người học sẵn nghiêm túc. **Phải A/B test can thiệp** mới chốt được lever.
2. **1 cohort, 1 mùa (4–5/2026), app-only.** Data BigQuery chỉ từ 17/04/2026 → chưa kiểm tra được tính ổn định qua mùa (vd kỳ thi JLPT 7/12). Lặp khi tích thêm lịch sử.
3. **Khử confounder bằng phân tầng chưa hoàn hảo** (mỗi nhóm active vẫn còn dải). Bước chốt: **hồi quy logistic full per-user** (script `scripts/analyze_magic_number.py` đã sẵn) ra odds ratio + p-value.
4. **Subgroup nhỏ** cho hành vi hiếm (camera n=316, voice n=500) → khoảng tin cậy rộng.

---

## 5. Lộ trình action ưu tiên

**Ngay (không cần thêm data):**
- Tách KPI retention App vs Web. Đặt KPI onboarding = "% user đạt ≥3 ngày active tuần đầu".
- Đưa viết tay/camera/giọng nói + chi tiết kanji lên sớm trong luồng tra cứu. Không chặn paywall sớm ở tra cứu.

**Tuần 1–2 (chốt nhân quả):**
- Export full per-user (`scripts/magic_number_bigquery.sql`) → chạy `analyze_magic_number.py` ra odds ratio + p cho MN-2/3/4/5.
- Bật event tracking widget / màn hình khoá (hiện chưa đo được MN liên quan).

**Sau đó (A/B test):**
- Test chuỗi reminder onboarding ngày 2–3–5 (đẩy MN-1).
- Test giới thiệu viết tay/camera trong onboarding (đẩy MN-3).
- Đo lift retention thực, không chỉ tương quan.

---

## 6. Ghi nhận Knowledge Base (đề xuất)

- Đã ghi: magic number chính = số ngày active tuần đầu; tra cứu sâu + cách nhập viết tay/camera = lever; login/quiz/study/dịch không phải lever; ôn sổ tay/flashcard âm. (Xem memory `mazii-magic-number-retention`.)
- **frameworks/global:** Quy trình tìm magic number cho app subscription = cohort lúc cài đặt → quét ngưỡng → khử confounder theo tần suất → A/B test. Tái sử dụng cho sản phẩm khác cùng mô hình.
