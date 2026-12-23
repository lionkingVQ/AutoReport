# Migii JLPT — Lịch sử vận hành (đến hết T9/2026)

> **Loại tài liệu:** Knowledge base lịch sử vận hành có kiểm chứng, không phải báo cáo phân tích mới. Dùng làm nền cho mentor (CEO/CFO/CMO/CPO/Brand).
> **Phạm vi:** từ T1/2025 (mốc sớm nhất có số kinh doanh theo tháng tin cậy) đến **hết T9/2026**. Số đầu T10/2026 chỉ ghi chú là "đầu T10, chưa đủ tháng".
> **Lập:** 2026-10-07. Bản đồ nguồn: `DATA_INVENTORY.md` (kiểm kê 2026-10-07). Số liệu lấy từ việc mở file thật.
> **Đơn vị:** VND; M = triệu VND. "Re" = doanh thu PowerBI (IAP + Admob + Purchase Mobile + Purchase Web). Re là gross hay net phí store: **chưa xác nhận**.

**Nhãn:** `[Fact]` = đọc trực tiếp từ data đã qua gate, kèm nguồn · kỳ. `[Suy luận]` = diễn giải từ Fact. `[Cần xác nhận]` = mơ hồ, không dùng làm căn cứ.

**Viết tắt nguồn**

| Mã | File |
|---|---|
| 9T | `reports/quarterly/marketing/chung/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md` (PowerBI chốt 06/10/2026) |
| TGT | `data/2026-Marketing-target-2026.md` |
| MBD | `data/operational/marketing/2026/2026-05-migii-jlpt-monthly-business-data-converted.md` (PowerBI 05/2025 → 05/2026, theo platform) |
| PBI9 | `data/operational/marketing/2026/2026-09-migii-jlpt-powerbi-tong-converted.md` |
| RPT-Tx / H1R / Q1M | `reports/monthly/marketing/migii-jlpt/2026-0x-marketing-migii-jlpt.md`; `…/2026-H1-retro-marketing-migii-jlpt.md`; `reports/quarterly/marketing/migii-jlpt/2026-Q1-JLPT-marketing.md` |
| QM / Q3P / LIONS | `data/operational/product/q-metrics/2026-Q{1,2}-jlpt-metric-converted.md`; `data/operational/product/2026-07-product-quarterly-report-q3-converted.md`; `data/operational/product/2026-Q1-JLPT-lions-converted.md` |
| PRD9 | `Data_review_2026/01-Product/JLPT/2026-10-07-jlpt-t1-t9-bao-cao.md` + CSV cùng thư mục (báo cáo product 9T, **trạng thái draft**) |
| TP9 | `Data_review_2026/03-Thi-truong/2026-10-07-migii-jlpt-thi-phan-9T-2026.md` (thị phần, Sensor Tower pull riêng) |
| P25 | `data/operational/{marketing,product}/2025/2025-FY-*-by-product.md` (PowerBI FY2025) |
| PERF25 | `data/operational/marketing/2025/2025-FY-marketing-performance-all.md` |
| DF | `reports/daily/2026-MM-DD-daily-funnel.xlsx` (40 file, GA4 BigQuery) |
| CSAT | `Data_review_2026/05-Khach-hang/CSAT.xlsx` (sheet JLPT); `data/operational/product/migii-jlpt-csat-2026-t1-t7-converted.md`; `data/operational/product/csat/migii-jlpt-csat-2026-t0{8,9}-converted.md` |
| ORD | `order_data.zip` → purchase-history + `raw/jlpt-history/*.json` + survey CSV (local, gitignored) |
| SENSEI | `reports/product/2026-09-24-migii-sensei-v1-ai-pricing-research.xlsx` (sheet GA4 Data Source) |

---

## 1. TL;DR vận hành

- **Đầu tàu của BU2.**
  - FY2025: Re 15.094,4M, **65,5%** doanh thu BU2 (nguồn: P25 · FY2025) `[Fact]`.
  - 9T/2026: Re **12.701M, +17,5% YoY**, chiếm 68% dòng Migii và 84% phần tăng thêm; đạt 90,4% target 9T (nguồn: 9T §2.1) `[Fact]`.
  - 4M định vị JLPT là **Cash Cow — Protect**, vòng đời "Late Growth → Early Maturity" (nguồn: `strategy/STRATEGY_4M_2026-2028.md` §2.2, §2.4) `[Fact]`.
- **Tăng nhờ chuyển đổi, không nhờ người dùng.** Năm 2026 CR tăng 1,64% → 1,95% và đơn +18,3%, trong khi User −0,7%, New User −3,0%, ARPPU gần như đứng yên (694K → 690K) (nguồn: 9T §2.4) `[Fact]`.
- **Doanh thu bám mùa thi.** Kỳ thi JLPT diễn ra đầu T7 và đầu T12.
  - T6/2026 là tháng kỷ lục: 2.263M (+42,9%), chiếm 27,8% Re H1 (nguồn: 9T §2.3; H1R) `[Fact]`.
  - Động lực của T6: sale 70%, đề dự đoán, Combo, affiliate và viral TW.
- **Tăng ở nước ngoài, giảm ở VN.**
  - Tăng: JP +36%, TW +61%, ID +48%.
  - Giảm: VN −17%, US −18%, KR −9% (nguồn: 9T §4.1) `[Fact]`.
  - `[Suy luận]` Phần lớn người dùng tại JP là người nước ngoài sống ở Nhật (có số đỡ, xem §5).
- **Cuối kỳ có cảnh báo acquisition, retention đi ngang.**
  - T9/2026: User −19,4% YoY, Organic −24,1% (RPT-T9, user Android 24–30/09 là số điền bù) `[Fact]`.
  - DAU/MAU 9T là 6,61%, so với 6,70% năm 2025; không tháng nào đạt mục tiêu 9% (nguồn: PRD9) `[Fact]`.
  - D30 2026 dao động 1,33–2,74% (nguồn: QM; Q3P) `[Fact]`.

---

## 2. Dòng thời gian vận hành

**Mốc dữ liệu:**
- Đơn backend có từ 2019-06; mốc đăng ký app sớm nhất là 2019-03 (DATA_INVENTORY 1.1) `[Fact]`.
- Số kinh doanh theo tháng tin cậy chỉ có **từ T1/2025**. Trước đó không có data vận hành tin cậy.

**Lịch thi JLPT:** Chủ nhật đầu T7 và đầu T12. Kết quả kỳ T7 công bố cuối T8 (năm 2026 là 27/08) (RPT-T9) `[Fact]`.

### 2025

| Kỳ | Re | Sự kiện / biến động | Nguồn · nhãn |
|---|---|---|---|
| T1–T4 | 917 → 1.090 | Chi phí marketing thấp (Me/Re 15,9–18,8%) | TGT · `[Fact]` |
| T6 | 1.584 | Mùa thi T7: 2.714 đơn; ME 584M (Booking 184M), Me/Re 36,9% (cao nhất năm) | MBD; TGT · `[Fact]` |
| T7 | 1.242 | Đề dự đoán bán lẻ cho mọi user: 993 đơn (40% đơn tháng) → ARPU còn 501K | RPT-T7 · `[Fact]` |
| T8–T9 | 1.294 / 1.449 | Biết điểm cuối T8: doanh thu tuần 25/8 +99% | RPT-T8, RPT-T9 · `[Fact]` |
| Q4 | 1.250 / 1.795 / 1.243 | Mùa thi T12: T11 đạt 3.864 đơn (cao nhất 2025, ARPU 464K); đề dự đoán T12 ≈ 270M. Ship: paywall redesign, Lộ trình 7 ngày, push noti, Sinh nhật + Wrap-up | MBD; QM2; `data/product-wiki/jlpt-overview.md` · `[Fact]` |

### 2026

| Tháng | Re (YoY) | Sự kiện sản phẩm / marketing / bất thường | Nguồn · nhãn |
|---|---|---|---|
| T1 | 968 (+5,5%) | A/B **tăng giá 10% JP/KR** (AOV gói test 902K → 1.049K); sale 90% ngày 20/1 thất bại; sự kiện biết điểm 31/1 phản tác dụng (CR 1,11% → 0,81%); US gần như không chạy Ads | H1R; LIONS · `[Fact]` |
| T2 | 1.009 (+3,8%) | Tết; AI dự đoán điểm + Hồ sơ học tập xong nhưng thiếu event đo; JLCT: 1 đơn / 302 lượt truy cập | LIONS; QM1 · `[Fact]` |
| T3 | 1.318 (+21,4%) | Mở đăng ký kỳ T7; **Hồ sơ học tập Phase 1–2**; Meta iOS JP dùng creative tiếng Anh (CPI 21K → 15K); sale 70% 2 ngày (TW +73% WoW); vấn đề bản quyền ngữ pháp | H1R; `2026-migii-report-tuan-2026-converted` · `[Fact]` |
| T4 | 1.311 (+20,2%) | TW mất keyword "大家の日本語" vào app Speak → TW iOS −42% WoW; **iOS KR DAU ~0 trong 14–18/04**; Android v5.4.2 lỗi thanh toán (payment fail KR 50,9% → 67,2%) | RPT-T4; `reports/monthly/chung/2026-05-kr-jlpt-funnel-apr-comparison.md` · `[Fact]`; nguyên nhân gián đoạn iOS `[Cần xác nhận]` |
| T5 | 1.265 (+7,9%) | "Dead zone" giữa mùa (78,8% target); sale 90% và sale vĩnh viễn thất bại; dừng TikTok; UAC TH ×3; Đấu trường 1.954 lượt so với target 16.500+ | H1R; RPT-T5 · `[Fact]` |
| T6 | **2.263 (+42,9%)** — kỷ lục | Viral Threads TW; **sale 70% 9–10/6**; đề dự đoán (~226M); **Combo Premium + đề dự đoán ra mắt (W25)**; AFF ~256M; ASA outage 22–23/6; KR/TH over-scale (Me/Re 42–44%) | RPT-T6; H1R; 9T · `[Fact]` |
| T7 | 1.525 (+22,8%) | Thi 05/07; sinh nhật app 15/07 (tương tác <5%); Combo 332 đơn / 228,6M (15,5% Re) → ARPU 697K (+39% YoY); đề lẻ −68,7% đơn; **gen lại toàn bộ câu nghe JLPT/JFT, xoá ngữ pháp vì bản quyền**; outage export GA4 10–11/07 | RPT-T7; Q3P · `[Fact]` |
| T8 | 1.515 (+17,0%) | Giai đoạn chờ điểm 1–14/8 chỉ đạt 66,9% target; kết quả 27/8 (DAU GA4 đỉnh 27.975); mở free N4/N5 cho KR; **bỏ sale 50% gói tự gia hạn** → tỷ lệ đơn auto-renew 16,0% → 9,0%; Combo gần như 0 (6 đơn) | RPT-T8; SENSEI; 9T · `[Fact]` |
| T9 | 1.527 (+5,4%) | 87,4% target; Đấu trường chặng 1 đạt 35,9% KPI, 7/18 KOL huỷ; Booking giải ngân 36%; Branding = 0; **KR tắt Ads hoàn toàn** vẫn đạt 113,7% target KR; Organic −24,1% YoY; tool ranking keyword hết hạn từ W38 | RPT-T9 · `[Fact]` |
| Đầu T10 | — | Migii Sensei (AI) launch 05/10 | PRD9 · ghi nhận, **đầu T10, chưa đủ tháng** |

**Biến động bất thường đã được giải thích** (theo báo cáo nguồn; quan hệ nhân quả là giả thuyết của team):
- **T6/2026: 4.006 đơn (PowerBI) / 4.217 đơn (backend), CSAT 7.866 lượt.** Đã kiểm trên order backend (ORD) `[Fact]`:
  - Đề dự đoán lẻ đạt 1.373 đơn, gấp 8,7 lần TB T5 và T7; Combo tăng 4,2 lần.
  - Đơn dồn vào 08–10/06 (sale 70%) và 16–17/06; đơn affiliate gấp 2 lần.
  - `order_id` không trùng.
  - CSAT T6 tăng đều ở practice (×1,6) và exam (×1,8), tỷ lệ premium không đổi.
  - → `[Suy luận]` Đây là đỉnh mùa thi thật, không phải lỗi ghi trùng. Việc trigger CSAT có thay đổi trong T6 hay không vẫn `[Cần xác nhận]`.
- **T7/2026: CR giảm nhưng ARPU tăng.** Combo thay thế đề lẻ (RPT-T7) `[Fact]`.
- **JP DAU giảm rồi bật lại 14/08 → 28/08.** Trùng với mở đăng ký JLPT JP (24/08) và công bố kết quả (27/08) (DF; `reports/monthly/2026-10-jlpt-search-vs-examinee-japan-nationality-BU2.md`) `[Suy luận]`.

---

## 3. Quy mô & tăng trưởng người dùng

**Định nghĩa (chốt trước khi dùng):**
- **User Tổng (PowerBI)** = tổng user-ngày Android + iOS, **có trùng lặp, không phải MAU** (TP9 §10; PBI9) `[Fact]`. Ví dụ: q-metrics ghi JLPT T1 = 91.671, trong khi GA4 Active Users ~237K → `[Cần xác nhận]` với BI.
- **New User / User Ads / User Organic** theo PowerBI. Organic = Tổng − Ads.
- **MAU app (PRD9)** = GA4 activeUsers, chỉ Android + iOS. **MAU SENSEI** = GA4, gồm cả Web.
- **Ba thước đo trên không trộn với nhau.**

| Kỳ | 2025 | 2026 | YoY | Nguồn · nhãn |
|---|---|---|---|---|
| 9T User Tổng | 950K | **943K** | −0,7% | 9T §2.4 · `[Fact]` |
| 9T New User | 693K | 672K | −3,0% | 9T · `[Fact]`; user organic 9T −9% |
| FY2025 User / NU | 1.271.804 / 922.447 | — | — | P25 · `[Fact]` (TGT ghi 1.331.994 → snapshot cũ) |
| T1 / T3 / T4 | 91.414 / 86.077 / 87.708 | 91.899 / 91.037 / 93.770 | +0,5% / +5,8% / +6,9% | TGT; MBD · `[Fact]` |
| T6 | 153.936 | **133.847** (QM2) / **155.897** (Q3P) | — | `[Cần xác nhận]` (QM2 có lỗi chất lượng data ở các ngày cuối tháng) |
| T7 | 106.978 | 123.824 (RPT-T7) / 119.123 (Q3P) | +11–16% | `[Cần xác nhận]` |
| T9 | 122.422 | 98.665 (điền bù; gốc 81.750) | **−19,4%** | RPT-T9 · `[Fact]` + gate điền bù |

- **MAU app (GA4, Android + iOS)** (PRD9 · 2026) `[Fact]`:
  - Khoảng 171K (T1) → 253,5K (T6, đỉnh) → 204,6K (T9, −6,6% YoY); TB 9T ~198K (+1,2%).
  - DAU/MAU 5,9–7,3%, TB 9T **6,61%** (2025: 6,70%). iOS cao hơn Android (T9: 7,43% vs 6,42%).
- **DAU GA4 T8/2026** (SENSEI) `[Fact]`: TB 17.187/ngày; đỉnh 27.975 vào ngày công bố kết quả (27/08).
- **first_open theo thị trường 9T** (PRD9) `[Fact]`: ID 249,7K (9T/25 253,1K) · JP 185,3K (153,9K) · VN 61,6K (87,7K) · TW 49,0K (40,0K) · KR 23,9K (32,2K). `[Suy luận]` Lượng cài mới ở JP và TW tăng; ở VN và KR giảm mạnh.
- **Mục đích học khi onboarding:** tỷ lệ chọn "luyện thi" 35,7% (T1) → 45,9% (T6) → 42,6% (T9) (PRD9) `[Fact]`.

---

## 4. Doanh thu & monetization

### 4.1 Re theo tháng (PowerBI)

| Tháng | Re 2025 | Re 2026 | YoY | Đơn 2025 | Đơn 2026 | ARPU 2026 (Re ÷ đơn) |
|---|---|---|---|---|---|---|
| T1 | 917,3 | 968,1 | +5,5% | 1.126 | 1.300 | 745K |
| T2 | 972,8 | 1.009,4 | +3,8% | 1.181 | 1.345 | 750K |
| T3 | 1.085,5 | 1.317,7 | +21,4% | 1.372 | 1.742 | 756K |
| T4 | 1.090,3 | 1.310,8 | +20,2% | 1.480 | 1.809 | 725K |
| T5 | 1.172,3 | 1.265,4 | +7,9% | 1.520 | 1.710 | ~740K |
| T6 | 1.583,6 | **2.263,1** | +42,9% | 2.714 | **4.006** | 565K |
| T7 | 1.241,9 | 1.524,8 | +22,8% | 2.479 | 2.202 | ~695K |
| T8 | 1.294,3 | 1.514,6 | +17,0% | 1.715 | 2.120 | 714K |
| T9 | 1.449,2 | 1.527,3 (9T) / 1.537,6 (PBI9) | +5,4% | 1.979 | 2.181 | ~700K |
| T10–T12/2025 | 1.249,5 / 1.794,7 / 1.243,1 | — | — | 1.773 / 3.864 / 2.488 | — | — |
| **9T** | **10.807,1** | **12.701,1** | **+17,5%** | 15.567 | **18.415** | ARPPU 690K (2025: 694K) |
| **FY2025** | **15.094,4** | — | — | 23.691 | — | 637K |

Nguồn: 9T Phụ lục A + §2.4; MBD (Q4/2025); TGT/MBD (đơn) `[Fact]`. ARPU = Re ÷ đơn, **không phải LTV**.
- **Theo quý (9T §2.2)** `[Fact]`: Q1 3.295M (+10,7%) · Q2 **4.839M (+25,8%, quý cao nhất lịch sử)** · Q3 4.567M (+14,6%).
- **FY2025 lệch giữa 2 nguồn:** 15.094,4M (P25 = cộng tháng PowerBI) vs 14.835,5M (TGT). Chênh lệch chủ yếu ở T12/2025: 1.243,1M (MBD) vs 1.052,1M (TGT) `[Fact lệch]`.
- **Đơn backend T1–T9/2026** (ORD) `[Fact]`: 19.396 đơn, bỏ admin/event/sandbox còn 18.570. Lệch PowerBI (18.415) **+0,8%** → hai nguồn khớp tốt ở mức đếm đơn.

### 4.2 Platform & cấu phần doanh thu

- **FY2025** (P25) `[Fact]`:
  - iOS 7.436,7M (49,3%), CR 3,50%.
  - Android 5.851,1M (38,8%), CR 1,02%.
  - Web 1.806,5M (12,0%; lẫn một phần Android, gate).
- **2026 theo platform** (MBD, RPT-T9) `[Fact]`:
  - T5/2026: Android 499,0M (+16,0% YoY), iOS 702,2M (+21,6%).
  - T9/2026: Android 557,3M (+6,8%), iOS 895,3M (+25,3%).
  - Web YoY không có nghĩa vì Web 2025 lẫn Android.
  - **T6–T8/2026: không có bảng platform trong repo.**
- **Cấu phần** `[Fact]`:
  - FY2025: IAP 10.236M (67,8%) · chuyển khoản trong app 2.482M · Web 1.807M · Admob 569M (P25).
  - T9/2026: IAP 61,5% · chuyển khoản 29,5% (+89% YoY) · Web 5,5% (RPT-T9).
  - `[Suy luận]` Khác với TOPIK và HSK, JLPT phụ thuộc chủ yếu vào IAP store.
- **GA4 revenue: loại** (gate). Bao gồm cả JP Android $94M ảo và Android ≈ $27/purchaser so với iOS $73.

### 4.3 Cơ cấu gói (PowerBI "IAP & Transfer"; RPT-T7..T9)

| Nhóm gói (Re share) | T7/25 → T7/26 | T8/25 → T8/26 | T9/25 → T9/26 |
|---|---|---|---|
| Premium 1 năm | 56,3% → 44,7% | 61,0% → 66,1% | 55,2% → 63,2% |
| Premium vĩnh viễn | 28,0% → 30,8% | 26,1% → 22,7% | 22,9% → 20,3% |
| Premium 3 tháng | 9,6% → 6,3% | 11,0% → 9,1% | 19,2% → 14,4% |
| Combo Premium + đề dự đoán | 0 → **15,5%** | ~0 → 0,3% | ~0 → 0,2% |

`[Fact]`.
- **Đề dự đoán bán lẻ:** 993 đơn (T7/25) → 311 (T7/26). Toàn mùa T6–T7/2026 ≈ 1.927 giao dịch, ≈ 3,6% doanh thu năm (PRD9) `[Fact]`.
- **JFT-Basic** (tệp lao động sang Nhật): 74 → 105 đơn (T9, +41,9%) (RPT-T9) `[Fact]`.
- **Order backend T1–T9/2026** (ORD) `[Fact]`: theo số đơn, nhóm 12 tháng 56%, 3 tháng 16%, đề dự đoán lẻ 8,7%, vĩnh viễn 7,8%, JFT ~4,5%.
- **Tỷ trọng doanh thu từ sale 70% + 90%:** 24,7% (T9/25) → 33,4% (T9/26) (RPT-T9) `[Fact]`. `[Suy luận]` Phụ thuộc sale tăng.

### 4.4 Renewal, refund, trial

- **Auto-renew (% đơn):** 16,0% → 9,0% (T8) và 15,5% → 8,1% (T9), sau khi bỏ sale 50% gói tự gia hạn (RPT-T8/T9; 9T §5) `[Fact]`.
- **Renew/Total FY2025:** 23,2% (5.503 đơn) (PERF25) `[Fact]`. Lưu ý một số SKU auto-renew có Renew/Total > 100% → định nghĩa "Renew" PowerBI `[Cần xác nhận]`.
- **Gia hạn ước lượng từ backend** (ORD, đơn mua 2026 đã hết hạn trước 05/09) `[Suy luận]`:
  - Gói 3 tháng: **~30,5%** có đơn mới trong vòng 30 ngày sau hết hạn.
  - Chỉ là chỉ báo thô: auto-renew của store có thể không tạo dòng mới; chỉ gồm `active=1`; đơn mới có thể là upsell.
- **Refund** `[Fact]`:
  - FY2025: 277 đơn, **1,17%** (PERF25).
  - T8: 1,31% → 0,57%. T9: 1,06% → 1,33% (RPT-T8/T9).
  - Refund 2026 theo cohort: **MISSING** (export 2026 không có `active=0`).
- **Trial:** backend chỉ có 7/28.015 đơn `is_trial` (ORD) → trial **gần như không được ghi nhận** `[Fact]`.

---

## 5. Thị trường

| Thị trường | Re 9T/25 | Re 9T/26 | YoY | Share 9T/26 | CR 25 → 26 | Re/ME Ads | Ghi chú (9T §4.1) |
|---|---|---|---|---|---|---|---|
| 🇯🇵 JP | 2.511,5 | 3.409,8 | +35,8% | 26,8% | 1,93 → 2,25% | 4,6 → 4,6 | Mùa thi, Combo, Ads +34% `[Fact]` |
| 🇹🇼 TW | 1.238,7 | 1.993,5 | +60,9% | 15,7% | 3,38 → 4,90% | 5,9 → 5,6 | AFF + viral; AFF TW = 60–70% doanh thu AFF `[Fact]` |
| 🇮🇩 ID | 1.176,2 | 1.736,4 | +47,6% | 13,7% | 0,92 → 1,24% | 7,5 → 7,5 | ARPPU thấp nhất (430K); nguồn cài mới lớn nhất `[Fact]` |
| 🇻🇳 VN | 1.236,1 | 1.022,4 | −17,3% | 8,0% | 1,92 → 1,66% | 6,8 → 7,1 | Cắt booking, ME Ads −21%, organic −21% `[Fact]` |
| 🇺🇸 US | 1.086,3 | 892,0 | −17,9% | 7,0% | 3,67 → 4,62% | 6,0 → 8,2 | Ngân sách Ads −40,5% `[Fact]` |
| 🇭🇰 HK | 583,9 | 631,1 | +8,1% | 5,0% | 4,34 → 6,99% | 8,6 → 9,9 | CR cao nhất `[Fact]` |
| 🇹🇭 TH | 166,5 | 342,9 | +106% | 2,7% | 1,59 → 1,61% | **20,7 → 5,9** | Ads ×7 `[Fact]` |
| 🇰🇷 KR | 370,8 | 338,9 | −8,6% | 2,7% | 1,61 → 1,71% | 6,9 → 4,5 | App bản địa giữ ~75% doanh thu KR; over-scale T6–T7; tắt Ads T9 `[Fact]` |
| UK + FR + DE | 686 | 561 | −18,2% | 4,4% | — | — | Gần như không chạy Ads `[Fact]` |

- Myanmar xuất hiện từ T6/2026 (37,2M), 96% qua chuyển khoản (RPT-T6; TP9) `[Fact]`.
- **Diaspora (người nước ngoài sống tại Nhật):** chưa có số đo trực tiếp vì không có dữ liệu quốc tịch → tỷ trọng chính xác là `[Cần xác nhận]`. Số đỡ gián tiếp:
  - CSAT T1–T3/2026: 3.719 lượt có country = JP. Ngôn ngữ UI: **vi 32%, en 32%, id 21%**, tiếng Nhật không nằm trong nhóm đầu (đếm tổng hợp, không trích dòng) `[Fact]`.
  - MAU GA4 30 ngày (~T8–T9): tiếng Nhật chỉ 7.710/~364K (~2%), tiếng Anh ~46% (SENSEI) `[Fact]`.
  - Creative tiếng Anh cho JP giảm CPI 21K → 15K (H1R) `[Fact]`.
  - Thống kê ngoài: người Việt chiếm ~23% thí sinh JLPT tại Nhật (`Data_review_2026/03-Thi-truong/Test_Takers/`) — ước tính mô hình, `[Suy luận]`.
  - → `[Suy luận]` Khách JP của Migii chủ yếu là người Việt, Indonesia và người dùng tiếng Anh (Nepal, Myanmar, PH…) sống tại Nhật.

---

## 6. Kênh & CAC

**Định nghĩa:** CAC PowerBI = ME tổng ÷ đơn (tính trên đơn, không trên payer mới). "LTV/CAC" = ARPU ÷ CAC, **không phải LTV**. Chi phí chung lặp qua 3 platform → không cộng 3 lần.

| Kỳ | Chỉ số | Giá trị | Nguồn · nhãn |
|---|---|---|---|
| FY2025 | ME tổng / Me/Re / **CAC** | 3.459,3M / 23,3% / **155,5K** (thấp nhất 3 SP) | TGT · `[Fact]` |
| FY2025 (khử trùng chi phí chung) | CAC | 138,8K | P25 · `[Suy luận]` |
| FY2025 | ME Ads / CPI TB | 2.306,5M / 4.299đ; User Ads 40,3% | TGT · `[Fact]` |
| 9T/2026 | ME Ads | 1.430 → **1.800M (+25,8%)**, tăng chủ yếu JP (+187M) và TW (+145M) | 9T · `[Fact]` |
| 9T/2026 | Re/ME Ads; chi phí/user Ads | 7,56 → 7,06; 3.979 → 4.420đ (+11%) | 9T · `[Fact]` |
| 2026 theo tháng | Me/Re | 18,8% (T1) → 24,7% (T3) → 20,3% (T6) → 18,0% (T9) | MBD; RPT · `[Fact]` |
| T9/2026 | CPI Ads theo thị trường | JP 8.433đ (+57% YoY) · TW 13.351đ (+40%) · ID 1.430đ · VN 3.597đ | RPT-T9 · `[Fact]` |

- **Ads / Organic:** FY2025 User Ads 40,3% (TGT) `[Fact]`. `[Suy luận]` Năm 2026 ngân sách Ads tăng bù cho organic giảm, nên tổng user đi ngang (9T §3.1).
- **CAC theo kênh × quốc gia: KHÔNG có cho JLPT.** UA report 2025 (kênh × quốc gia) không chẻ theo sản phẩm; 2026 không có chiều kênh `[Fact]`.
- **Định tính về kênh** `[Fact]` (H1R; 9T §5; RPT-T9):
  - JP: chuyển Meta iOS sang creative tiếng Anh.
  - Dừng Ads web và TikTok.
  - Tăng UAC TH (T5); KR tắt Ads (T9).
  - ASA mất ngân sách 20–21/9.
- **Affiliate:**
  - Theo báo cáo: ~60M/tháng (T1–T2) → ~115M (T3–T4) → **~256M (T6, ROI ~3,1x)** (H1R; 9T) `[Fact]`, là ước tính trong báo cáo. **T7–T9: không có số AFF theo partner** `[Fact]`.
  - Backend T1–T9/2026 (ORD) `[Fact]`: 112 mã; 1.201 đơn có mã (6,2% đơn); đơn có mã T6 = 300, gấp ~2 lần tháng lân cận.
  - **80% đơn affiliate là IAP giá 0 → không đo được doanh thu theo mã.** Không có commission.
- **Booking / Branding** `[Fact]`:
  - Booking FY2025 430,7M.
  - Booking 2026: T6 82,3M · T7 0 · T8 ~76M · T9 25,5M (36% kế hoạch).
  - Branding T8–T9 = 0 (MBD; RPT).

---

## 7. Retention & funnel

**Có gì**

| Nguồn | Giá trị | Nhãn |
|---|---|---|
| q-metrics D1 / D7 / D30 2026 (gộp mọi platform, nhập tay) | T1 18,1 / 4,4 / 1,33% · T4 22,0 / 6,2 / 2,20% · T6 22,2–22,6 / 6,5–6,8 / 2,45–2,74% · T7 19,9 / 5,1 / 1,83% · T8 19,5 / 5,3 / 1,77% | `[Fact]` (QM; Q3P; PRD9). T6 có 2 bản số → `[Cần xác nhận]` |
| q-metrics D1 / D7 / D30 2025 cùng kỳ | D1 19–22,5% · D7 5,2–6,3% · D30 1,75–2,56% | `[Fact]` |
| PowerBI FY2025 theo platform | iOS 23,7 / 7,1 / 2,52% · Android 18,7 / 4,9 / 1,76% · Web 3,5 / 1,0 / 0,34% | `[Fact]` (P25) |
| Target D1 2026 | 35% (q-metrics/LIONS) · 15% (Product-target) · ≥22% (PRD9) | `[Cần xác nhận]` bản hiệu lực |

**Funnel có gì** (rời rạc, không nối theo user)
- **Daily funnel JLPT (DF, GA4 BigQuery, 18/05 → 08/09/2026):**
  - Phạm vi: chỉ JLPT, iOS + Android gộp, 5 thị trường; **thiếu 74/114 ngày**.
  - Các bước: DAU → paywall view → paywall click → payment view → payment click.
  - Paywall view/DAU 17–23%/tháng; nhảy lên 28–32% vào ngày sale.
  - Payment click/DAU ~1,1–1,5% `[Fact]`.
  - **Không có install, trial hay purchase success.**
- **Phễu premium (GA4, PRD9):** checkout T1 11.948 → T6 34.336 → T9 15.926; tỷ lệ bỏ ngang 66–71% (2025: 52–68%) `[Fact]`.
- **Onboarding iOS KR:** first_open Q4/2025 → Q1/2026 +81% (`data/operational/product/2026-Q1-jlpt-kr-ios-onboarding-funnel.md`) `[Fact]`.
- **Lý do mua 9T (survey sau nâng cấp, PRD9):** mở đề thi 35,0% · luyện tập 24,1% · bỏ quảng cáo 12,6% · lộ trình 9,6% `[Fact]`.
- **Scorecard 53 action product T1–T9 (PRD9):** 17% đạt, 21% không đo được. Trục 0 (Retention Bundle: Daily Mission, Streak, Error Notebook) **chưa ship** `[Fact]` (báo cáo draft).

**Không tin / MISSING**
- **Purchase event GA4 hỏng.** `in_app_purchase` T4 chỉ ghi 967 so với 1.810 đơn business → **không dùng làm số đơn** (gate).
- **Funnel 2025 PowerBI (Payment/Success CR):** đổi định nghĩa giữa năm → không so theo thời gian.
- **Artifact trong DF:** outage 10–11/07; Placement Finish 137–255%; Onboarding >100%; "Tổng" chỉ là 5 thị trường. Ví dụ: DAU 14/08 ghi 9.838 (5 thị trường) trong khi GA4 toàn app ghi 16.072.
- **MISSING:**
  - **D90**.
  - **Retention cohort × thị trường × platform**.
  - D1/D7/D30 T9/2026.
  - Retention Android riêng năm 2026 (4M đặt target D30 Android ≥ 2,5%).
- Sensor Tower retention không có Migii. Chỉ có benchmark ngoài Todaii (JLPT) D1/D7/D30 trung vị 21,7 / 6,3 / 2,0%, platform không rõ.

---

## 8. Khách hàng

**CSAT in-app 2026** (CSAT · T1–T9, 42.710 lượt sau dedup) `[Fact]`
- Rating TB **4,20**; 4–5★ 83,9–88,2%/tháng. Tháng thấp nhất là T6 (mùa thi, nhiều user mới).
- Theo feature: luyện tập 64,5% lượt (4,22) · exam 21,6% (4,16) · listen_practice 4,06 · takenote 3,97.
- Theo quốc gia: JP 26,8% lượt (4,19). JP có CSAT ≥4★ thấp nhất trong các nhóm lớn (81,3%, T1–T7). Thấp hơn nữa: Myanmar (3,87); ngôn ngữ UI tiếng Miến Điện 76,1%.
- Premium 4,24 vs free 4,19.
- Theme 1–2★ có nội dung: audio/nghe, đáp án sai/khó, lỗi/bug, giải thích/dịch, quảng cáo. T9: audio_quality nổi bật (CSAT t09) `[Fact]` (đếm thô, độ phủ thấp).
- Localization có tác dụng đo được: CSAT TW 4,33 → 4,48 sau fine-tune giải thích; tỷ lệ <4★ Luyện nghe KR 27,2% → 18,4% sau kiểm duyệt audio (LIONS; PRD9) `[Fact]`.

**Review store (VOC)** (`reports/monthly/2026-10-voc-app-review-analysis-jlpt-BU2.md` · ~600 review, 10/2025 → 10/2026) `[Fact, định tính]`
1. Kích hoạt Premium thủ công sau chuyển khoản (chờ duyệt, bị gọi "scam"), nhiều nhất ở ID.
2. Lỗi nội dung: đáp án sai, sai cấp độ.
3. Mất mục Ngữ pháp sau update. Khớp việc xoá ngữ pháp vì bản quyền (T7/2026).
4. "Everything is premium" / giá.
5. Quảng cáo kể cả sau khi mua premium.
6. Dịch / thiếu ngôn ngữ.
7. Audio.

Rating store 4,62–4,67 (2026), thấp hơn nhẹ so với 2025 (4,67–4,70) (QM) `[Fact]`. Review của Migii JLPT **không có** trong bộ `appstore-reviews/` Sensor Tower `[Fact]`.

---

## 9. Cạnh tranh

⚠ **Migii JLPT không có trong `Sensor Tower/download_rev.csv`** → không tự tính được thị phần từ data thô trong repo `[Fact]`. Mọi số dưới đây là **thứ cấp**: lấy từ báo cáo dùng Sensor Tower pull riêng (TP9: group 104 app, kéo 07/10/2026; 9T: Market Dashboard đến 10/07/2026), chưa kiểm được từ data thô.

| Nhận định | Nguồn |
|---|---|
| Migii #1 nhóm app JLPT: share download 47,0% → 53,9%; share doanh thu IAP 33,5% → 36,6% (9T/25 → 9T/26). Doanh thu store toàn nhóm giảm 18% | TP9 · thứ cấp |
| Share doanh thu IAP 9T/26 theo thị trường: JP 65,6% · TW 64,2% · HK 66,2% · ID 64,7% · VN 37,0% · **KR 5,1% (#3)** · CN 2,7% | TP9 · thứ cấp |
| JP: mất share download người mới (63,9% → 58,7%) khi app miễn phí/giá rẻ vào | TP9 · thứ cấp |
| MOJiTest #2 toàn cầu, #1 CN; đe doạ ở TW/CN/HK. KR do app bản địa chiếm (회독JLPT, JLPT Plus) | TP9; 9T §6.1 · thứ cấp |
| Bunpo ~51,7% doanh thu "nhóm" (định nghĩa nhóm khác TP9). Đối thủ chiếm keyword: Speak (TW), Todaii (JP) | 9T §6.1; H1R · thứ cấp |

`[Suy luận]` Các số share khác nhau giữa TP9, PRD9 và 9T vì khác kỳ và khác tập app. Không dùng một con số share như sự thật vĩnh viễn. Hệ eUp (Migii + Mazii + Todaii) cùng có mặt trong nhóm, nên một phần "đối thủ" là app cùng công ty `[Cần xác nhận]`.

---

## 10. Khoảng trống & cảnh báo data

**Số đã loại vì gate**
1. **GA4 revenue:** JP Android $94.072.332 (ảo); Android ≈ $27/purchaser so với iOS $73.
2. **GA4 `in_app_purchase` / purchasers dùng làm số đơn.**
3. **Doanh thu/ARPPU theo user từ backend.** `price_sale = 0` cho 100% đơn IAP JLPT.
4. **Cú nhảy đơn backend 509 → 1.331 (12/2025 → 01/2026)** (artifact chọn mẫu).
5. **User/Organic T9 gốc (81.750 / 38.656) và CR 2,67%** (thiếu user Android 24–30/09).
6. **Artifact daily funnel:** outage 10–11/07, Placement Finish >100%, Onboarding >100%, "Tổng" 5 thị trường.
7. **PowerBI 2025 Payment/Success CR theo thời gian.**
8. **"DAU" 185–192K trong file birthday-event** (định nghĩa không rõ).
9. **YoY Web vs Android trước 2026.**

**Lệch số giữa nguồn (ghi cả hai)**

| Chỉ số | Nguồn A | Nguồn B |
|---|---|---|
| User T6/2026 | 133.847 (QM2) | 155.897 (Q3P, PRD9) |
| D1 / D7 / D30 T6/2026 | 22,22 / 6,49 / 2,45% (QM2) | 22,58 / 6,75 / 2,74% (Q3P) |
| Đơn T6/2026 | 3.995 (RPT-T6) · 4.006 (9T) | 4.217 (backend tổng) · 4.130 (backend thương mại) |
| User T5/2026 | 88.802 (MBD) | 94.127 (QM2, PRD9) |
| User T7/2026 | 123.824 (RPT-T7) | 119.123 (Q3P) |
| Re T9/2026 | 1.537,6M (PBI9, 02/10) | 1.527,3M (9T, 06/10) |
| Re T5/2026 | 1.252,7M (MBD) | 1.265,4M (9T) · 1.269,4M (RPT-T5) |
| Re FY2025 | 15.094,4M (P25) | 14.835,5M (TGT) |
| Re Q1/2026 | 3.177M (Q1M, chốt sớm) | 3.295M (9T) |
| DAU 14/08/2026 | 9.838 (DF, 5 thị trường) | 16.072 (GA4 toàn app) |
| "User" T1/2026 | 91.671 (q-metrics) | GA4 AU 237K · MAU app 171K |
| Target D1 2026 | 35% | 15% · ≥22% |
| Share thị trường | 4M/wiki: niche share 36% | TP9: 36,6% doanh thu IAP; PRD9 khác kỳ |

**Câu hỏi `[Cần xác nhận]`**
1. "User Tổng" PowerBI là tổng user-ngày? Vì sao q-metrics, MBD và RPT cho T5–T7 khác nhau?
2. Re PowerBI là gross hay net phí store; có trừ refund không?
3. Target hiệu lực: D1 (15 / 22 / 35%) và doanh thu H2 theo tháng sau điều chỉnh BOD.
4. iOS `IS_ANALYTICS_ENABLED=false` (audit 11/04, wiki) đã sửa từ khi nào; số GA4 iOS trước đó có bị thiếu không?
5. Combo T8–T9 gần 0 đơn: bị tắt chủ đích hay vẫn bán mà không có người mua?
6. User Android thật 24–30/09/2026 (chạy lại CR và Organic T9).
7. Tỷ trọng người nước ngoài sống tại Nhật trong user và doanh thu JP (cần country × ngôn ngữ × quốc tịch).
8. Nhãn các lựa chọn của câu hỏi "lý do nâng cấp" trong survey order (export chỉ có mã option 1–9).

**Data còn thiếu cho JLPT**
- Doanh thu theo platform T6–T8/2026.
- Doanh thu JLPT theo quốc gia cả năm 2025.
- CAC kênh × quốc gia; AFF theo partner T7–T9/2026; commission.
- Doanh thu IAP theo transaction, nên không có LTV, payback hay ARPPU cohort.
- Ranking/SOV keyword từ W38/2026 (tool hết hạn), nên chưa chẩn đoán được Organic −24%.
- Bảng renewal JLPT chính thức (có thể dựng từ `time_expired` trong JSON).

---

*Liên quan:* [[BU2-operational-history-overview]] · [[migii-hsk-operational-history]] · [[migii-topik-operational-history]] · [[migii-toeic-operational-history]] · [[jlpt-overview]] · [[STRATEGY_4M_2026-2028]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-H1-retro-marketing-migii-jlpt]] · [[2026-10-jlpt-search-vs-examinee-japan-nationality-BU2]] · [[2026-10-voc-app-review-analysis-jlpt-BU2]]

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/01-Product/JLPT/2026-10-07-jlpt-t1-t9-bao-cao.md]] — Báo cáo tổng kết Migii JLPT T1–T9/2026
- [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md]] — Tổng kết kinh doanh 9T/2026 dòng Migii
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-feedback-jlpt-converted.md]] — CSAT feedback JLPT theo chủ đề
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
