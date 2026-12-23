# Migii HSK — Lịch sử vận hành (đến hết T9/2026)

> **Loại tài liệu:** Knowledge base lịch sử vận hành có kiểm chứng, không phải báo cáo phân tích mới. Dùng làm nền cho mentor (CEO/CFO/CMO/CPO/Brand).
> **Phạm vi:** từ mốc dữ liệu tin cậy sớm nhất (T1/2025 với số PowerBI theo tháng) đến **hết T9/2026**. Số đầu T10/2026 chỉ ghi chú là "đầu T10, chưa đủ tháng".
> **Lập:** 2026-10-07. Bản đồ nguồn: `DATA_INVENTORY.md` (kiểm kê 2026-10-07). Số liệu lấy từ việc mở file thật.
> **Đơn vị:** VND; M = triệu VND. "Re" = doanh thu PowerBI (IAP + Admob + chuyển khoản trong app + Web). Re là gross hay net phí store: **chưa xác nhận**.

**Nhãn độ tin cậy**
- `[Fact]`: số đọc trực tiếp từ data đã qua gate, kèm nguồn và kỳ.
- `[Suy luận]`: diễn giải hoặc tính thêm từ Fact; có nói dựa trên gì.
- `[Cần xác nhận]`: số hoặc định nghĩa còn mơ hồ. Chỉ ghi lại, **không dùng làm căn cứ kết luận**.

**Viết tắt nguồn** (đường dẫn tính từ gốc repo)

| Mã | File | Nội dung |
|---|---|---|
| 9T | `reports/quarterly/marketing/chung/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md` | Tổng kết 9T/2026 dòng Migii (PowerBI, chốt 06/10/2026) |
| TGT | `data/2026-Marketing-target-2026.md` | Actual 2025 theo tháng + target 2026 (bản BOD 09/08/2026) |
| PBI05 | `data/operational/marketing/2026/2026-06-01-migii-hsk-business-report-05.26-converted.md` | PowerBI 05/2025–05/2026, chỉ Android + iOS (không có Web) |
| PBI09 | `data/operational/marketing/2026/2026-09-migii-hsk-powerbi-tong-converted.md` | PowerBI T8–T9/2026, T9/2025 |
| PBI10 | `data/operational/marketing/2026/2026-10-migii-hsk-powerbi-cung-ky-2025-converted.md` | PowerBI T9–T11/2025 + 01/10/2026 |
| MR-Tx | `reports/monthly/marketing/migii-hsk/2026-0x-marketing-migii-hsk.md` | Báo cáo marketing tháng (T8 dùng bản `-final`) |
| QM1/QM2/QR3 | `data/operational/product/q-metrics/2026-Q{1,2}-hsk-metric-converted.md`; `data/operational/product/2026-07-product-quarterly-report-q3-converted.md` | Product metrics nhập tay (D1/D7/D30, User…) |
| FE | `reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md` (+ `.xlsx`) | Hiệu quả tính năng T1–T9/2026 (GA4 + BigQuery từ 07/08/2026) |
| UR | `reports/analysis/2026-10-06-hsk-upsell-renewal.md` (+ `.xlsx`: `DS_renewal`, `DS_upsell`) | Renewal/upsell từ purchase-history backend |
| BP25 / PP25 | `data/operational/marketing/2025/2025-FY-marketing-biz-*-by-product.md`; `data/operational/product/2025/2025-FY-product-powerbi-*-by-product.md` | PowerBI FY2025 theo SP × platform |
| PERF25 | `data/operational/marketing/2025/2025-FY-marketing-performance-all.md` | Renew/refund theo SKU FY2025 |
| SURV | `data/operational/product/MIGII_HSK_InApp_Survey_2026.md` | Survey in-app 01/01–10/04/2026 |
| CSAT | `Data_review_2026/05-Khach-hang/CSAT.xlsx` (sheet HSK) | CSAT in-app 2026 (đã dedup 66 dòng trùng) |
| ORD | `order_data.zip` → `purchase-history-2024-06_2026-10.xlsx`, `raw/hsk-history/*.json` (local, gitignored) | Order backend |
| 4M | `strategy/STRATEGY_4M_2026-2028.md` (v2.4) | Chiến lược dòng Migii |
| STR | `strategy/migii-hsk-strategy-2026.md` | Chiến lược sản phẩm HSK 2026 |

---

## 1. TL;DR vận hành

- **Quy mô nhỏ nhất trong 3 app có order backend, và đứng yên.** Re FY2025 là 2.884,8M, bằng 12,5% BU2 (nguồn: BP25 · FY2025) `[Fact]`. Re 9T/2026 là 2.064,3M, **−0,4% YoY**, đạt **72,5% target 9T**, thấp nhất trong 3 dự án (nguồn: 9T · T1–T9/2026) `[Fact]`. Trong lúc đó JLPT +17,5% và TOPIK +10,5%.
- **Gần như là app một thị trường.** VN chiếm 87,6% Re 9T/2026 (86,4% cùng kỳ 2025) (nguồn: 9T Phụ lục B) `[Fact]`. Khoảng 70–75% Re đến từ chuyển khoản/affiliate trong app, IAP store chỉ là phần nhỏ (nguồn: MR-T5..T7 · 2026; BP25 · FY2025) `[Fact]`.
- **Tăng CR không bù được việc co user và giảm giá trị đơn.** CR 9T tăng 0,90% → 1,05%, nhưng User −9,5% và ARPPU −5,6% (687K → 647K). Doanh thu phụ thuộc ngày sale: CR theo ngày có trung vị 0,94%, còn 10% ngày cao nhất đạt từ 1,88% trở lên (nguồn: 9T §2.4, §3.3) `[Fact]`.
- **Retention chưa chạm ngưỡng chiến lược.** 4M đặt HSK làm **Depth Pilot**, với Gate 1 (Q4/2026) yêu cầu D30 ≥ 2,5% (nguồn: 4M §2.5, §7) `[Fact]`. Gần nhất mới có D30 1,25% (T7/2026, q-metrics) và cohort T8 1,54% (BigQuery). Không tháng nào có số đạt 2,5% (nguồn: QR3; FE) `[Fact]`. DAU/MAU app đứng ở 5,8–6,1% suốt T1–T9/2026 (nguồn: FE §0) `[Fact]`.
- **Q3/2026 xấu đi.** ME Ads Q3 +47% YoY trong khi Re −2,9%. T9/2026 Re −16,7% YoY, toàn bộ mức giảm nằm ở Android (bỏ sale 70% gói vĩnh viễn) (nguồn: 9T §3.3; MR-T9) `[Fact]`. `[Suy luận]` Bài toán "Depth Pilot" chưa có tín hiệu đạt Gate 1 tính đến T9/2026.

---

## 2. Dòng thời gian vận hành

**Mốc dữ liệu:** backend HSK có giao dịch từ 09/2021 (nguồn: DATA_INVENTORY 1.1) `[Fact]`. Số kinh doanh theo tháng tin cậy chỉ có từ **T1/2025** (TGT) `[Fact]`. Trước 2025: không có data vận hành tin cậy.

| Kỳ | Sự kiện / thay đổi | Số đi kèm | Nguồn · nhãn |
|---|---|---|---|
| T2/2025 | Tết, kỳ thi, booking UGC TikTok số lượng lớn | Re 261,7M, cao bất thường trong H1/2025 | Q1 marketing report; TGT · `[Fact]` |
| T8–T10/2025 | Đỉnh 2025: Re 252,8 → 327,8 → 329,1M. Purchase Mobile Android tăng từ 36,3M (T7) lên 160,3M (T9) | Affiliate (gộp 3 SP) 73M → 169M | TGT; PBI05; affiliate 2025 · `[Fact]`; nguyên nhân Android tăng `[Cần xác nhận]` |
| T10/2025 | Booking JP 27,9M; Me/Re 45,2% | ME 148,7M | PBI10 · `[Fact]` |
| T1/2026 | Đấu trường HSK 3.0: CR 1,00% → 2,01% (target 3%) | Re 165,2M | `q-actions/2026-Q1-hsk-action`; QM1 · `[Fact]` |
| T2/2026 | AI chấm nói HSKK, đề HSK 3.0; livestream Tết | Re 218,7M (−16,4% YoY) | Q1 actions; FE · `[Fact]` |
| Q1/2026 | Cắt mạnh chi phí: ME Ads Q1 −58% | Re Q1 629M (+0,9%) | 9T §5 · `[Fact]` |
| 04/2026 | 4M v2.2/v2.4: HSK chuyển từ "Marketing-only" sang **Depth Pilot** (Học + Luyện) | — | 4M changelog · `[Fact]` |
| W14 (đầu T4/2026) | **Đổi giá Android**; đẩy AFF/live/event cho Android | Android T4 +5% so với T3, iOS −15% | 9T §3.3 · `[Fact]`; mức giá cụ thể không có trong repo `[Cần xác nhận]` |
| T4/2026 | UAC thất bại; LMS B2B (1 trường nghề); 16/04 một user mua bulk tài khoản (19M/ngày) | Re 224,2M | 9T; MR-T4 · `[Fact]` |
| W16 (13–19/04) | **Dừng livestream**; AFF +86% WoW sau khi tăng hoa hồng | — | `reports/weekly/2026/migii-hsk/2026-W17-migii-hsk.md` · `[Fact]` |
| T5/2026 | Kỳ thi HSK T5 không tạo surge; flashsale sai khung giờ | Re 194,5M (−7,4% YoY) | MR-T5 · `[Fact]` |
| T6/2026 | Gói MiA; Beginner hub + onboarding mới; W25 "HSK Starter Pack" 74,5M/tuần (kỷ lục tuần); lỗi luồng thanh toán web W24 | Re 230,1M (+9,5%) | 9T §5; FE; MR-T6 · `[Fact]` |
| 01/07/2026 | Chuyển kênh TikTok → Meta | — | 9T §5 · `[Fact]` |
| T7/2026 | Module Hangen (1.500 user); màn Premium MiA + paywall mới | Re 241,9M; user 30–31/07 lỗi export | QR3; FE; MR-T7 · `[Fact]` |
| 06/08 → 14/09/2026 | **Đề dự đoán (Prediction)**, giá ~100K | PowerBI: T8 92 đơn / 9,4M; T9 16 đơn / 1,6M → dừng | PBI09 · `[Fact]` |
| T8/2026 | FOMO HSK 3.0 (CR W32–W33 1,28–1,42%); Ads vượt kế hoạch 58,5%; pilot ID (Ads) và TH (Ads + booking) | Re 272,2M (+7,7%) | MR-T8; 9T · `[Fact]` |
| 09–10/09/2026 | Meta LAL → UAC luyện thi; dừng Ads TH và UA ID. **v2.3.45 (Home mới):** adoption Từ vựng/Ngữ pháp tăng mạnh, adoption Thi thử/Nghe/Đọc giảm | — | MR-T9; `reports/analysis/2026-09-15-hsk-version-comparison-v2344-v2345.md` · `[Fact]` |
| T9/2026 | **Bỏ sale 70% gói vĩnh viễn**; 6 mốc sale không tạo đỉnh | Re 273,0M (−16,7% YoY); Android −47% YoY | 9T §3.3; MR-T9 · `[Fact]` |
| 22–27/09/2026 | Vòng quay Trung thu: 7.599 user thấy popup → 2.410 tham gia → ~57 đơn (proxy) | — | `reports/analysis/2026-09-30-hsk-vong-quay-trung-thu-evaluation.md` · `[Fact]` |
| 01/10/2026 | Re 9,6M, 16 đơn | **Đầu T10, chưa đủ tháng** | PBI10 · `[Fact]` |

**HSK 3.0:** ngày áp dụng chính thức khác nhau giữa các nguồn: "T7/2026" (STR), "13/12/2026" (FE), "kỳ thi T12 chỉ tổ chức bản mới" (MR-T8) → `[Cần xác nhận]`.

**Biến động bất thường đã được giải thích** (theo nguồn; là giả thuyết của team, chưa kiểm định):
- **T8/2026: Re +12,2% MoM nhưng ARPU −17,6%.** 92 đơn Prediction giá thấp làm loãng giá trị đơn (MR-T8) `[Fact]`.
- **T9/2026: −16,7% YoY.** CR VN giảm từ 1,447% xuống 1,150%, bỏ sale 70% lifetime, v2.3.45 làm giảm điểm chạm mua (Android 20–26/9: số user xem màn unlock −51%) (MR-T9) `[Fact]`.
- **Q1/2026: Android +74,5%, iOS −42,9% YoY.** Nhiều khả năng do cách phân bổ doanh thu chuyển khoản giữa các platform, không phải do hành vi user thay đổi `[Cần xác nhận]`. Xem §4.3.

---

## 3. Quy mô & tăng trưởng người dùng

**Định nghĩa cột (chốt trước khi dùng)**
- **User Tổng (PowerBI)** = New User + Returning User, cộng theo ngày × quốc gia × platform. Không phải MAU unique `[Fact]` (PBI05, 9T quy ước). User Tổng là NU, FO hay AU vẫn `[Cần xác nhận]` (DATA_INVENTORY 3.6).
- **NU** = New User PowerBI.
- **FO** = First Open PowerBI. FO trùng GA4 "new users" ở T1–T3/2026 (20.456 / 17.813 / 30.153) → `[Suy luận]` FO ≈ GA4 first_open.
- **User Organic** = User Tổng − User Ads (tính ngược). Vì vậy số này âm khi User Tổng bị thiếu (gate).
- **AU (GA4)** = activeUsers unique theo kỳ, lớn hơn nhiều User Tổng PowerBI. **Không trộn 2 loại.**

**PowerBI (User Tổng, CR = đơn ÷ User Tổng)**

| Kỳ | 2025 | 2026 | YoY | Nguồn · nhãn |
|---|---|---|---|---|
| FY | 423.032 User · Ads 45,6% / Organic 54,4% | — | — | TGT · `[Fact]`; % `[Suy luận]` |
| 9T User | 337K | **305K** | **−9,5%** | 9T §2.4 · `[Fact]` |
| 9T New User | 246K | **229K** | −7,0% | 9T §2.4 · `[Fact]` |
| 9T CR | 0,90% | **1,05%** | +0,15pp | 9T §2.4 · `[Fact]` |
| Q1 User / NU | 111.683 / 83.656 | 80.163 / 58.457 | −28,2% / −30,1% | Q1 marketing report · `[Fact]` |
| T7 User | 34.991 | 40.050 (đã sửa) / 38.220 (gốc) | — | TGT; MR-T7; QR3 · `[Cần xác nhận]` (lỗi export 30–31/07) |
| T8 User | 36.992 | 44.784 | +21% | TGT; PBI09 · `[Fact]`; % `[Suy luận]` |
| T9 User | 36.802 | 37.496 (điền bù) / 33.061 (gốc) | — | PBI09 · `[Cần xác nhận]` (Android 24–30/09 điền bù) |

**GA4 app (iOS + Android, user chủ động)** (nguồn: FE §0 · T1–T9/2026) `[Fact]`
- MAU chủ động: 60,5K (T1) → 46,0K (T2, Tết) → 61–69K (T3–T7) → 70,8K (T8) → 66,9K (T9). T9/2026 MAU −2,3% YoY.
- DAU TB 2,8–4,2K/ngày; **DAU/MAU 5,8–6,1% mọi tháng** (T9/2025: 6,25%). Mục tiêu 4M: DAU/MAU ≥ 9% cuối Q3, leading NSM ≥ 10%.
- T9/2026: 61,3% MAU chỉ active 1 ngày/tháng; 1,1% active ≥ 10 ngày.
- AU Q1/2026 (GA4 property HSK): 143.785, **−14,1% YoY**; VN 86,6% AU (nguồn: `data/operational/product/2026-Q1-ga4-executive-report.md`) `[Fact]`.
- Web (30 ngày đến 13/08/2026): 10.318 AU, +51,8% so với 30 ngày trước đó; iOS 36.686, Android 29.488 (không loại trùng) (nguồn: `data/operational/product/2026-08-13-hsk-web-dau-verification-converted.md`) `[Fact]`.
- Repo chỉ có web AU theo tuần/30 ngày, **không có web DAU theo ngày** `[Fact]`.

`[Suy luận]` Theo cả PowerBI lẫn GA4, quy mô người dùng HSK đi ngang hoặc giảm nhẹ trong 2026. Mức độ tham gia (DAU/MAU) không cải thiện dù đã ra nhiều tính năng retention.

---

## 4. Doanh thu & monetization

### 4.1 Re theo tháng (PowerBI, mọi platform)

| Tháng | Re 2025 | Re 2026 | YoY | Đơn 2026 | ARPU 2026 (Re ÷ đơn) |
|---|---|---|---|---|---|
| T1 | 162,6 | 165,2 | +1,6% | ~254 | 653K |
| T2 | 261,7 | 218,7 | −16,4% | ~316 | 692K |
| T3 | 199,8 | 245,5 | +22,9% | ~367 | 669K |
| T4 | 219,5 | 224,2 | +2,1% | 344 | 652K |
| T5 | 210,0 | 194,5 | −7,4% | 284 | 685K |
| T6 | 210,0 | 230,1 | +9,5% | 352 | 654K |
| T7 | 229,2 | 241,9 | +5,6% | 362 | 668K |
| T8 | 252,8 | 272,2 | +7,7% | 494 | 551K |
| T9 | 327,8 | 273,0 (PBI09) / 272,2 (9T) | −16,7% | 421 | 648K |
| T10–T12 | 329,1 / 249,4 / 233,0 | — | — | — | — |
| **FY / 9T** | **FY 2.884,8** · 9T 2.073,3 | **9T 2.064,3** | **−0,4%** | **9T 3.192** | 9T 647K (9T/25: 687K) |

Nguồn: TGT (2025, khớp BP25 FY 2.884,8M); 9T, MR-T4..T9, PBI09 (2026) `[Fact]`. Đơn T1–T3 = Re ÷ ARPU QM1 `[Suy luận]`.
- **9T/2026 lấy nhầm số T8 cho T9:** PBI09 ghi T9 = 273,0M, 9T ghi 272,2M (= số T8) `[Fact lệch]`.
- **Theo quý (nguồn: 9T §2.2) `[Fact]`:** Q1 629M (+0,9%), Q2 649M (+1,4%), Q3 786M (**−2,9%**).
- **Target:** target 9T là 2.848M, target năm 3.805,5M (TGT, bản BOD) `[Fact]`. STR đặt mục tiêu 700M/tháng; T9/2026 mới đạt 39% mức này `[Suy luận]`.
- **Target T7 và T8 lệch giữa các bản:** T7 là 270,5M (TGT/BOD) hay 418,6M (MR-T7)? T8 là 298,3M hay 488,1M? → `[Cần xác nhận]` bản target đang hiệu lực, nên không dùng % đạt target theo tháng.

### 4.2 Cấu phần doanh thu

| Cấu phần | FY2025 | 2026 | Nguồn · nhãn |
|---|---|---|---|
| Purchase Mobile (chuyển khoản/affiliate trong app) | 2.039,1M (**70,7%**) | 70–75% Re (T5 71,5%, T6 70,7%, T7 75,3%) | TGT; MR-T5..T7 · `[Fact]` |
| IAP store | 638,7M (22,1%) | Giảm YoY ở hầu hết tháng T4–T9 (T4 −33%, T7 −33%, T9 −19%) | TGT; MR · `[Fact]` |
| Web | 106,7M (3,7%) | Tăng mạnh từ T8; T9 chiếm 24% Re (65,6M), gấp 3 cùng kỳ | TGT; PBI09 · `[Fact]` |
| Admob | 96,9M (3,4%) | T8 3,2M (−55% MoM), T9 8,0M | TGT; PBI09 · `[Fact]`; biến động Admob `[Cần xác nhận]` |

### 4.3 Theo platform

- **FY2025** (BP25) `[Fact]`: iOS 1.678,8M (58,2%), 2.488 đơn, CR 1,19%. Android 1.096,0M (38,0%), 1.621 đơn, CR 0,76%. Web 110,1M (3,8%), 157 đơn.
- **2026: chỉ đọc xu hướng, không kết luận** `[Cần xác nhận]`.
  - Lý do: PowerBI và dashboard team gán Purchase Mobile (chuyển khoản) cho Android/iOS khác nhau. Ví dụ Android T9/2026 có 2 số: **66,9M** (PBI09) và **93,8M** (9T).
  - Doanh thu Web trước 01/2026 lẫn một phần vào Android (gate), nên YoY theo platform bị gãy.
- **GA4 Android revenue: loại** (gate).

### 4.4 ARPU, CR, cơ cấu gói

- **ARPU / ARPPU** trong mọi báo cáo HSK = **Re ÷ số đơn** (gồm Admob). Đây **không phải LTV**. ARPU 9T: 687K → 647K (−5,8%) (nguồn: 9T §2.4) `[Fact]`.
- **"LTV/CAC" trong PowerBI/q-metrics** = ARPU ÷ CAC, không phải LTV. Q-metrics 2026 dao động 2,2–4,4 (QM1, QM2, QR3) `[Fact]`; chỉ là tỷ số đơn giản.
- **Cơ cấu gói (PowerBI, Re không gồm Admob)** `[Fact]` (nguồn: MR-T4 §B2; PBI09; MR-T9 §B1.5):

| Nhóm gói | T9/2025 đơn (Re) | T8/2026 đơn (Re) | T9/2026 đơn (Re) |
|---|---|---|---|
| Vĩnh viễn (gồm MiA lifetime) | 403 (260,3M) | 313 (221,4M) | 293 (213,5M) |
| 12 tháng | 54 (30,7M) | 31 (17,4M) | 29 (17,7M) |
| 3 tháng | 69 (26,1M) | 47 (18,6M) | 77 (31,1M) |
| Đề dự đoán | 0 | 92 (9,4M) | 16 (1,6M) |
| Token | 9 (3,5M) | 11 (2,4M) | 6 (1,2M) |
| **Tổng** | **536 (320,6M)** | **494 (269,1M)** | **421 (265,0M)** |

- Gói vĩnh viễn chiếm khoảng **80% Re gói** (T9/2026: 80,6%) `[Fact]`. `[Suy luận]` Doanh thu HSK chủ yếu là mua một lần, rất nhạy với mức giảm giá gói vĩnh viễn (xem T9/2026).
- **Order backend (ORD, T1–T9/2026)** `[Fact]`: 4.254 đơn; 41,5% là add-on AI/MiA (`mia_lifetime`, `mia_custom`, `mia_3months`…). Bản thân `mia_custom` là quà/cấp tay, không phải đơn bán (UR).
  - Backend **lệch +33% so với PowerBI** (3.192 đơn). Nếu loại add-on, backend lại **thấp hơn** PowerBI 25,5%.
  - → Cách PowerBI đếm đơn HSK `[Cần xác nhận]`. Không dùng số đơn backend thay PowerBI.

### 4.5 Renewal & upsell (backend, `DS_renewal` / `DS_upsell`)

⚠ **Thiên lệch chọn mẫu:** export chỉ gồm user có ≥1 giao dịch active từ 01/01/2026 → mọi kỳ bắt đầu trước 2026 bị thổi phồng (renewal 2024–2025 = 88%, **đã loại**). Chỉ dùng số "từ 2026". "Premium hợp lệ" của HSK là gói ≥3 tháng, của TOPIK là ≥6 tháng → **không so trực tiếp hai app**.

| Chỉ số (kỳ bắt đầu từ 01/2026) | Giá trị | Nguồn · nhãn |
|---|---|---|
| Renewal sau hết hạn | **8,6%** (30/350 kỳ); kỳ bắt đầu Q1 5,8% · Q2 11,4% (cửa sổ quan sát ngắn → cận dưới) | UR, kiểm lại bằng Python · `[Fact]` |
| Theo gói mở kỳ | MiA 3 tháng 11,0% (15/137) · premium 3 tháng 7,1% (15/212) | UR · `[Fact]` |
| Upsell khi đang premium | **2,4%** (73/3.079 user); đỉnh T8–T9 nhờ Prediction | UR (`DS_upsell` dedup 5 dòng → 261) · `[Fact]` |
| Renew rate PowerBI (Renew User ÷ đơn) | Gói core T7/26 8,3% · T8 7,2% · T9 7,7% (T8/25 13,1%, T9/25 9,7%) | MR-T8, MR-T9 · `[Fact]`; định nghĩa Renew PowerBI `[Cần xác nhận]` |
| JLPT-style renewal theo `time_expired` | Không làm cho HSK | — |

### 4.6 Refund

- **FY2025 theo SKU** (PERF25) `[Fact]`: 32 đơn refund, −17,5M, **refund rate 0,75%** (thấp nhất trong 4 app). Refund iOS (1,21%) cao hơn Android (0,12%).
- **2026:** không có refund theo SKU hoặc cohort. Export backend chỉ có `active=1` `[Fact]`. Refund theo cohort: **MISSING**.

---

## 5. Thị trường

> PowerBI "thị trường" = **quốc gia** (store/thiết bị). Backend và CSAT HSK cột `country` = **mã ngôn ngữ** (~87% trùng `users.language`). Không trộn hai loại.

| Thị trường | Re 9T/2025 | Re 9T/2026 | YoY | Share 9T/26 | Vai trò & diễn biến (nguồn: 9T §4.3; MR-T7..T9) |
|---|---|---|---|---|---|
| 🇻🇳 VN | 1.790,5 | 1.807,9 | +1,0% | **87,6%** | Thị trường quyết định. CR 0,94% → 1,04%; Re/ME Ads 4,7 → 6,0. T9/2026 CR 1,150% (T9/25 1,447%), User Organic −20,6% YoY `[Fact]` |
| 🇯🇵 JP | 61,1 | 62,7 | +2,7% | 3,0% | Organic, CR 3,54% `[Fact]` |
| 🇰🇷 KR | 17,9 | 24,3 | +36,0% | 1,2% | Organic; T7 5,1M rồi giảm `[Fact]` |
| 🇺🇸 US | 31,2 | 20,9 | −32,9% | 1,0% | Organic `[Fact]` |
| 🇮🇩 ID | 18,0 | 20,0 | +11,2% | 1,0% | Pilot: T8 chi 5,0M Ads, thu 6,1M; T9 không chạy Ads vẫn thu 5,6M `[Fact]` |
| 🇹🇭 TH | 16,6 | 18,9 | +14,2% | 0,9% | Pilot lỗ (Ads 11,3M T8–T9 → thu 6,0M), dừng 09/09 `[Fact]` |

- Theo GA4, VN chiếm 86,6% AU Q1/2026 `[Fact]`. Theo CSAT HSK, ngôn ngữ `vi` chiếm 86,8% lượt (CSAT) `[Fact]`.
- **Diaspora:** không có trường dữ liệu nào đo quốc tịch người mua HSK → `[Cần xác nhận]`. `[Suy luận]` Với ~87% doanh thu ở VN, HSK chủ yếu phục vụ người Việt học tiếng Trung tại VN, khác với JLPT là app có tệp ngoài VN.

---

## 6. Kênh & CAC

**Định nghĩa:** "CAC" PowerBI = ME tổng ÷ số đơn (tính trên đơn, không trên payer mới). Chi phí chung (Booking/Branding/Lương) lặp nguyên trên 3 file platform 2025, nên **không cộng 3 platform** (gate).

| Kỳ | ME tổng | ME Ads | Me/Re | CAC (ME ÷ đơn) | Nguồn · nhãn |
|---|---|---|---|---|---|
| FY2025 | 1.170,8M | 617,2M (CPI 3.203đ) | **40,6%**, cao nhất 3 SP | **274,3K** (JLPT 155,5K; TOPIK 296,4K) | TGT · `[Fact]` |
| FY2025 (khử trùng chi phí chung) | 1.125,4M | — | — | 263,8K | BP25 · `[Suy luận]` |
| 9T/2026 | — | 316M (9T/25: 418M, **−24,4%**) | — | — | 9T §2.4 · `[Fact]` |
| Q3/2026 | — | 157M (Q3/25: 107M, **+47%**) | — | — | 9T §3.3 · `[Fact]` |
| T9/2026 | 94,9M | 57,7M (trần 50M) | 34,75% (trần 33%) | — | PBI09; MR-T9 · `[Fact]` |

- **Hiệu quả Ads:** Re/ME Ads 9T tăng 4,96 → 6,54, nhờ H1 cắt chi. Q3 đảo chiều còn 5,0 (cùng kỳ 7,6). Chi phí mỗi user Ads 2.592đ → 2.428đ (nguồn: 9T) `[Fact]`.
- **Ads / Organic:** FY2025 organic 54,4% user (TGT) `[Suy luận]`. T9/2026 56,6%, nhưng tính trên số user đã điền bù → `[Cần xác nhận]`.
- **Lịch sử kênh UA (thay đổi liên tục):**
  - Q1/2026: cắt Ads −58%.
  - T4: UAC thất bại, tạm dừng booking micro-KOC.
  - W16: dừng livestream.
  - T5: tắt ASA "luyện thi" và TikTok, mở Meta Android và TikTok iOS.
  - 01/07: TikTok → Meta.
  - T8: Ads vượt kế hoạch 58,5%.
  - 09/09: Meta LAL → UAC luyện thi.
  - Nguồn: 9T §5; MR-T5..T9; weekly W14, W16 `[Fact]`. `[Suy luận]` Kênh UA không ổn định là một nguyên nhân khiến CPI và Re/ME biến động.
- **CAC kênh × quốc gia:** 2025 UA report không tách riêng HSK; 2026 chỉ có Ads/Organic → **không có CAC theo kênh × quốc gia cho HSK** `[Fact]`.
- **Affiliate (ORD, T1–T9/2026)** `[Fact]`:
  - 128 mã có đơn; 1.062 đơn có mã (25,0% đơn backend), 98% có giá (web/chuyển khoản).
  - Top 10 mã chiếm 54,4% đơn affiliate, hầu như toàn VN, gói chính `preforevermonths`. Mức giảm giá AFF phổ biến 50%.
  - Doanh thu quy đổi các đơn có mã ≈ 645 triệu `[Suy luận]` (Σ price × exchange; đơn vị tiền chưa xác nhận).
  - **Không có commission theo mã** trong data.
- **Affiliate theo báo cáo** `[Fact]`: Q1/2026 5–16M/tuần, phụ thuộc 2–3 đối tác; T6 ~51,5M (88% target); T9 VN 8,9–15,3M/tuần (KPI ≥ 70M/tháng) (Q1 report; MR-T6; MR-T9).

---

## 7. Retention & funnel

**Có gì**

| Nguồn | Chỉ số | Giá trị | Nhãn |
|---|---|---|---|
| q-metrics (gộp mọi platform, nhập tay; định nghĩa cohort chưa rõ) | D1 / D7 / D30 2026 | T1 15,8 / 3,7 / 1,50% · T3 17,8 / 4,3 / 1,54% · T5 18,1 / 4,3 / 1,46% · **T7 18,1 / 4,1 / 1,25%** | `[Fact]` (QM1, QM2, QR3) |
| q-metrics | D30 2025 cùng kỳ | 1,15–2,29% (T5/2025 cao nhất) | `[Fact]`. D30 2026 thấp hơn cùng kỳ ở mọi tháng T2–T7 |
| q-metrics | Target 2026 | D1 25% · D7 7% · D30 3% | `[Fact]` |
| PowerBI FY2025 | D1/D7/D30 theo platform | Android 17,8 / 4,3 / 1,51% · iOS 21,8 / 5,5 / 2,01% · Web 5,5 / 1,5 / 1,00% | `[Fact]` (PP25) |
| BigQuery (từ 07/08/2026) | D30 cohort first_open 07–31/08 | **1,54%** (Android 1,40%, iOS 1,70%). Theo level onboarding: HSK1–3 ~2,1%, HSK5 3,1%, HSK6 3,5%; **Beginner 1,08% (45% cohort)** | `[Fact]` (FE) |
| BigQuery | W1 toàn app | 36,1% (cohort 07/08–23/09) | `[Fact]` (FE) |
| BigQuery | Người mua 30 ngày sau mua (T8) | trung vị 4 ngày active; 37,4% còn active tuần 4 | `[Fact]` (FE) |

`[Suy luận]` Phân khúc người học trình độ cao (HSK4–6) giữ chân tốt hơn hẳn nhóm Beginner. Nhóm Beginner lại chiếm gần một nửa cohort mới. Đây là tương quan, chưa phải nhân quả.

**Funnel có gì**
- **Funnel PowerBI 2025** (Onboarding → Payment → Success): định nghĩa event đổi giữa năm `[Cần xác nhận]`.
- **Paywall `source`:** chỉ có từ cuối T8/2026. Màn thanh toán vẫn `(not set)` đến hết T9 (FE) `[Fact]`.
- **Lý do mua (survey sau thanh toán T1–T9):** Đề thi 29,6% · Luyện tập 23,6% · Ebook/offline 13,4% · AI 9,0% (FE) `[Fact]`.

**Không tin / MISSING**
- **Funnel purchase-success GA4/BQ: không tin.** `purchase_success_click` ngừng bắn từ v2.3.45; `purchase_completed` = 0 trên iOS (gate).
- **Mẫu số Android trên BigQuery phải dùng user chủ động:** 52,9–53,3% user Android là "thụ động" (gate).
- **MISSING:**
  - **D90**.
  - **Retention theo cohort cài đặt × thị trường × platform**.
  - D1/D7/D30 T8–T9/2026 trong q-metrics.
  - Funnel nối theo user (install → trial → first-pay → renew). Trial gần như không được ghi nhận ở backend.
  - Sensor Tower retention không có app Migii.

---

## 8. Khách hàng

**CSAT in-app 2026** (nguồn: CSAT · T1–T9/2026, 38.414 lượt sau dedup) `[Fact]`
- Rating TB **4,42**; 4–5★ ổn định 83,5–85,8%/tháng. Bỏ feature `survey_after_purchase` (luôn ≈5★) thì TB là **4,35**.
- Theo feature: exam 44% lượt (4,36) · listen_practice 14,7% (4,29) · hskArena 10,4% (4,43). Thấp nhất: **hskk 3,79** và pronunciation 4,03.
- Premium 4,68 vs free 4,35.
- Theo ngôn ngữ: `vi` 86,8% lượt (4,44); `th` và `ja` thấp hơn rõ (3,97).
- Theme comment (đếm keyword thô, 10.635 comment) `[Suy luận]`: khen/hài lòng 28%, khó/dễ 25,6%, đề thi 19,2%, AI 5,0%, quảng cáo 3,5%, giá 3,2%.

**Survey in-app 01/01–10/04/2026** (nguồn: SURV) `[Fact]`
- 13.184 phản hồi; CSAT (4–5★) 84,3%, xuống ~82% nếu bỏ loại `survey_after_purchase`.
- ⚠ 84% phản hồi từ iOS trong khi iOS chỉ ~54% AU → **lệch mẫu, không đại diện toàn user** (gate).

**Theme định tính** (SURV; brand audit thứ cấp `reports/brand/2026-05-brand-health-audit-migii-hsk.md`)
- Tích cực: đề sát kỳ thi, dễ dùng, lý thuyết tốt, Đấu trường.
- Tiêu cực:
  - HSKK không ghi âm được / nhận giọng chập chờn.
  - Mất Premium sau update.
  - Quảng cáo toàn màn hình.
  - Audio nghe không rõ.
  - Thiếu pinyin.
  - AI chatbot/chấm viết chưa chính xác.
  - Thiếu nội dung HSK 3.0.
- Rating store q-metrics T5–T7/2026: 4,63–4,65 (cùng kỳ 4,69–4,72) `[Fact]`.

Review store 2025 (Sensor Tower export) **lỗi encoding UTF-16** → không trích được `[Fact]`.

---

## 9. Cạnh tranh

⚠ **Migii HSK không có trong `Sensor Tower/download_rev.csv`.** Category "Learn Chinese" trong file này thực chất là app tiếng Anh, nên **file không có đối thủ HSK nào** `[Fact]` (ORD/E-check). Mọi nhận định dưới đây là **nguồn thứ cấp**.

| Nhận định | Nguồn · nhãn |
|---|---|
| Migii HSK ~$36,3K (3,6%, #5) trong nhóm app HSK, theo 5 snapshot quý 2025-01 → 2026-01. SuperTest 50,4%, Chinesimple HSK5 28,5% | `data/operational/research/chinese/market-research/hsk-report-converted.md` · thứ cấp |
| Migii HSK có lượt tải VN cao nhất (278,7K) nhưng doanh thu store VN thấp hơn SuperTest và Trùm Chinese | như trên · thứ cấp |
| Share doanh thu kỳ T5–T6/2026 ~1,9%; lượt tải VN gấp ~5 lần SuperTest | 9T §6.3 (Sensor Tower dashboard đến 10/07/2026) · thứ cấp |
| SuperTest: nội dung + ASO "HSK 3.0", định vị "bao đỗ", không chạy Ads, chiếm 54,3% doanh thu nhóm. Speak Chinese: tái định vị AI + HSK, chuyển trọng tâm sang TH | 9T §6.3 · thứ cấp |

`[Suy luận]` Sensor Tower chỉ ước tính IAP store, trong khi ~70%+ Re HSK là chuyển khoản/web → share theo Sensor Tower **đánh giá thấp Migii HSK**. Không dùng các con số share này làm sự thật. Ngoài ra 3,6% và 1,9% là khác kỳ.

---

## 10. Khoảng trống & cảnh báo data

**Số đã loại vì gate (không lan truyền)**
1. **GA4 Android revenue.**
2. **Doanh thu/ARPPU theo user từ backend.** `price_sale = 0` với ~80% đơn Android; tiền tệ hỗn hợp; 597 đơn iOS có giá nhưng `exchange = 0`.
3. **Đơn backend 2024–2025 và cú nhảy 44 → 391 đơn ở T1/2026.** Đây là artifact chọn mẫu, không phải tăng trưởng.
4. **Renewal/upsell của các kỳ trước 2026** (88%; 9–31%).
5. **Funnel purchase-success** (event hỏng).
6. **Mẫu số BigQuery Android thô** (53% thụ động).
7. **Survey HSK dùng như đại diện toàn user** (84% iOS).
8. **User/Organic ngày 30–31/07 và 24–30/09.** Số bị thiếu rồi điền bù, Organic âm; CR gốc T7 và T9 không dùng.
9. **DAU 14/01/2026 = 13,8K** (bất thường).
10. **Chỉ số BigQuery cho T1–T7/2026**, vì BigQuery chỉ có từ 07/08/2026.
11. **Cột `country` backend/CSAT dùng như quốc gia** (thực chất là ngôn ngữ).
12. **YoY AU T2/2026 = −33%.** Lệch với số Q1 −14,1%.
13. **ME Q1/2025 = 532M / Me/Re 85,3% trong Q1 report.** Nghi cộng trùng chi phí chung qua 3 platform; TGT ghi 248,7M.
14. **"HSK PE/RE 62%" trong 4M.** Đây là chi phí sản phẩm chia cho **riêng doanh thu iOS**, do chi phí bị lặp ở 3 file platform. Tính một lần trên toàn bộ Re HSK thì khoảng **35,9%** `[Suy luận]` (nguồn: PP25 · FY2025).

**Lệch số giữa nguồn (ghi cả hai)**

| Chỉ số | Nguồn A | Nguồn B |
|---|---|---|
| Re T9/2026 | 273,0M (PBI09) | 272,2M (9T, trùng số T8) |
| Re T8/2026 | 272,2M (PBI09) | 271,6M (MR-T8) |
| ME T8/2026 | 92,0M · Me/Re 33,8% (PBI09) | 82,5M · 30,4% (MR-T8) |
| Android Re T9/2026 | 66,9M (PBI09) | 93,8M (9T) |
| Đơn 9T/2026 | 3.192 (PowerBI) | 4.254 (backend; 4.020 sau khi bỏ admin/event) |
| User T5/2026 | 28.428 (PBI05) | 29.458 (QM2) |
| User T7/2026 | 40.050 (MR-T7, đã sửa) | 38.220 (QR3, gốc) |
| ME T9/T10/2025 | 107,9M / 170,3M (TGT) | 99,5M / 148,7M (PBI09/PBI10) |
| Target T7/T8 2026 | 270,5M / 298,3M (TGT, BOD) | 418,6M / 488,1M (MR-T7/T8, QR3) |
| Niche share | 3,6% (#5) (4M; 2025) | ~1,9% (9T; T5–T6/2026) |
| CR FY2025 | 1,30% (TGT ô tổng) | 1,01% (4.268 ÷ 423.032) |
| PE/RE | 62% (4M) | ~35,9% (khử trùng) |

**Câu hỏi `[Cần xác nhận]`**
1. Gate 1 chấm D30 theo nguồn nào: q-metrics (T7 1,25%) hay BigQuery cohort (T8 1,54%)? Có chấm theo phân khúc level không?
2. Bản target nào đang hiệu lực cho T7–T8/2026: BOD hay báo cáo tháng?
3. Re PowerBI là gross hay net phí store? Có trừ refund không?
4. Quy tắc gán Purchase Mobile (chuyển khoản/affiliate) cho Android/iOS là gì? Cần chốt để đọc được YoY theo platform.
5. Đổi giá Android W14: mức giá, SKU và phạm vi thị trường?
6. Ngày áp dụng HSK 3.0 chính thức?
7. PowerBI đếm đơn HSK thế nào: có gồm add-on MiA/AI, quà `mia_custom` không?
8. Số user Android 24–30/09 và iOS 30/09/2026 thật trên PowerBI (để chốt CR T9)?
9. Nguyên nhân Purchase Mobile Android tăng ×4,4 từ T7 → T9/2025?

**Data còn thiếu cho HSK**
- Doanh thu IAP theo transaction (store/RevenueCat), nên không có LTV, payback hay ARPPU theo cohort.
- Refund 2026.
- CAC kênh × quốc gia.
- Commission affiliate theo mã.
- Web DAU theo ngày.
- P&L/margin HSK: nằm ở private zone, không có trong repo → **không chấm được điều kiện Margin của Gate 1**.

---

*Liên quan:* [[BU2-operational-history-overview]] · [[migii-jlpt-operational-history]] · [[migii-topik-operational-history]] · [[migii-toeic-operational-history]] · [[hsk-overview]] · [[migii-hsk-strategy-2026]] · [[STRATEGY_4M_2026-2028]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-10-06-hsk-feature-effectiveness-t1-t9]] · [[2026-10-06-hsk-upsell-renewal]]

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược Migii HSK 2026
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/01-Product/2026-10-07-migii-hsk-feature-data-t1-t9-converted.md]] — Chỉ số tính năng HSK T1–T9/2026
- [[reports/analysis/2026-10-06-hsk-feature-effectiveness-t1-t9.md]] — Đánh giá tính năng HSK T1–T9
- [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md]] — Tổng kết kinh doanh 9T/2026 dòng Migii
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-feedback-hsk-converted.md]] — CSAT feedback HSK theo chủ đề
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
