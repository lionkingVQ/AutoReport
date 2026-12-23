# Migii TOPIK (gồm module EPS-TOPIK) — Lịch sử vận hành (đến hết T9/2026)

> **Loại tài liệu:** Knowledge base lịch sử vận hành có kiểm chứng, không phải báo cáo phân tích mới. Dùng làm nền cho mentor (CEO/CFO/CMO/CPO/Brand).
> **Phạm vi:** từ T1/2025 (mốc sớm nhất có số kinh doanh theo tháng tin cậy) đến **hết T9/2026**. Số đầu T10/2026 chỉ ghi chú là "đầu T10, chưa đủ tháng".
> **Lập:** 2026-10-07. Bản đồ nguồn là `DATA_INVENTORY.md` (kiểm kê 2026-10-07); số liệu lấy bằng cách mở file thật.
> **Đơn vị:** VND; M = triệu VND. "Re" = doanh thu PowerBI (IAP + Admob + Purchase Mobile + Purchase Web). Re là gross hay net phí store: **chưa xác nhận**.

**Nhãn:**
- `[Fact]` = đọc trực tiếp từ data đã qua gate, kèm nguồn · kỳ.
- `[Suy luận]` = diễn giải/tính thêm từ Fact.
- `[Cần xác nhận]` = mơ hồ, chỉ ghi nhận, không dùng làm căn cứ.

**Viết tắt nguồn**

| Mã | File |
|---|---|
| 9T | `reports/quarterly/marketing/chung/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md` (PowerBI chốt 06/10/2026) |
| TGT | `data/2026-Marketing-target-2026.md` (actual 2025 + target 2026) |
| MB05 | `data/operational/marketing/2026/2026-05-migii-topik-monthly-business-data-converted.md` (PowerBI 05/2025 → 05/2026) |
| PBI09 | `data/operational/marketing/2026/2026-09-migii-topik-powerbi-tong-converted.md` |
| CCG | `data/operational/marketing/2026/2026-08-migii-topik-co-cau-goi-{2025,2026}-converted.md` |
| RPT-Tx | `reports/monthly/marketing/migii-topik/2026-0x-marketing-migii-topik.md` |
| Q1M | `reports/quarterly/marketing/migii-topik/2026-Q1-TOPIK-marketing.md` |
| QM / Q3P | `data/operational/product/q-metrics/2026-Q{1,2}-topik-metric-converted.md`; `data/operational/product/2026-07-product-quarterly-report-q3-converted.md` |
| FE | `reports/analysis/2026-10-06-topik-feature-effectiveness-t1-t9.md` (+ `.xlsx`) |
| UR | `reports/analysis/2026-10-06-topik-upsell-renewal.md` (+ `.xlsx`) |
| BP25 / PERF25 / PP25 | `data/operational/marketing/2025/2025-FY-marketing-biz-*-by-product.md`; `…/2025-FY-marketing-performance-all.md`; `data/operational/product/2025/2025-FY-product-powerbi-*-by-product.md` |
| CSAT | `Data_review_2026/05-Khach-hang/CSAT.xlsx` (sheet TOPIK, đã dedup 23 dòng) |
| ORD | `order_data.zip` → purchase-history + `raw/topik-history/*.json` (local, gitignored) |
| ST | `Data_review_2026/03-Thi-truong/Sensor Tower/download_rev.csv`, `update_history (2).csv` |
| 4M | `strategy/STRATEGY_4M_2026-2028.md` (v2.4) |

---

## 1. TL;DR vận hành

- **App lớn thứ 2 của BU2 và đang tăng.**
  - FY2025: Re 4.540,8M, 19,7% BU2 (nguồn: BP25 · FY2025) `[Fact]`.
  - 9T/2026: Re 3.919M, **+10,5% YoY**, đạt 92,5% target 9T, chiếm 21% dòng Migii (nguồn: 9T §2.1) `[Fact]`.
  - 4M xếp TOPIK vào ô **STAR** ("scale aggressively"); EPS không tách app (nguồn: 4M §2.2, §2.5, changelog v2.4) `[Fact]`.
- **Tăng nhờ CR, không nhờ người dùng.** CR 1,55% → 2,04%, đơn +17,0%. Ngược lại User −10,8%, New User −10,3%, ARPPU −5,6% (818K → 772K) (nguồn: 9T §2.4) `[Fact]`.
- **VN vẫn là gốc (~65%) nhưng đang co.** Tăng trưởng đến từ ngoài VN:
  - KR gần gấp đôi (+96%) nhờ T1–T5, nhưng giảm dần sau đợt giảm giá từ T6.
  - TW tăng ×7 nhờ viral Threads T6, rồi giảm dần.
  - VN −8,5% (nguồn: 9T §4.2) `[Fact]`.
- **Cuối kỳ có tín hiệu ngược với vai trò STAR.** T9/2026: New User −24,9% YoY, Organic −13,2% YoY. Chi phí mỗi user Ads 9T +42% (4.111đ → 5.845đ) (nguồn: RPT-T9 §A; 9T §2.4) `[Fact]`.
- **Retention thấp, giữ chân premium yếu.**
  - D30 theo tháng 1,5–2,3% (QM/Q3P · T1–T7/2026) `[Fact]`.
  - DAU/MAU T9/2026 7,75% (BQ, đã loại event tự động) hoặc 6,86% (GA4) (FE) `[Fact]`.
  - Renewal kỳ premium bắt đầu từ 2026: 5,9% (UR) `[Fact]`.

---

## 2. Dòng thời gian vận hành

**Mốc dữ liệu:** backend TOPIK có giao dịch từ 2022-06 (DATA_INVENTORY 1.1) `[Fact]`. Số kinh doanh theo tháng tin cậy chỉ có **từ T1/2025** (TGT). Trước 2025: không có data vận hành tin cậy.

### 2025

| Kỳ | Sự kiện / biến động | Số | Nguồn · nhãn |
|---|---|---|---|
| T1–T3/2025 | Mùa thi; T2 cao bất thường nhờ seeding Threads | Re 328,1 → 464,4 → **521,8M** (đỉnh 2025) | TGT; Q1M · `[Fact]` |
| T5/2025 | Đỉnh chi Ads 2025 | ME Ads 105,8M; Me/Re 47,3% | TGT · `[Fact]` |
| T6/2025 | Cắt quảng cáo hướng tập EPS | — | weekly 2025 W22–W23 · `[Fact]` |
| T7/2025 | Kỳ TOPIK 101; sale sau thi không hiệu quả | Re 364,7M | weekly 2025 · `[Fact]` |
| 22/08/2025 | Sale gói vĩnh viễn: "đột phá" doanh thu ngày sale | — | weekly 2025 W33 · `[Fact]` |
| T10–T11/2025 | Kỳ 102–103; VN "nhờn sale"; từ khoá "TOPIK" ở KR bị app khác đấu thầu | Re 294,1M (T10, đáy 2025) · 286,4M (T11) | MB05; weekly · `[Fact]` |
| T12/2025 | Chủ động tăng user KR, tối ưu ASA | Re 412,0M | MB05 · `[Fact]` |

### 2026

| Tháng | Sản phẩm | Marketing / thị trường / giá | Re (YoY) · nguồn · nhãn |
|---|---|---|---|
| T1 | Giảm câu luyện free 30 → 10 (v1.9.99); AI chấm Viết; cập nhật UI module EPS | **AFF kỷ lục** (113M theo 9T; 103M theo Q1M); kỳ TOPIK 104 → CR KR tăng mạnh | 405,1M (+23,5%) · MB05; 9T · `[Fact]` |
| T2 | Video v2 (bán rất ít, dừng) | Tết; seeding yếu so với nền cao T2/2025 | 363,0M (**−21,8%**) · `[Fact]` |
| T3 | **Đề dự đoán kỳ 105**; Đấu trường P1 (0 chuyển đổi) | Kỳ TOPIK 105, tháng cao điểm năm | **644,0M (đỉnh 2026)** · MB05 · `[Fact]`; Q1M/FE ghi 618,3M → `[Cần xác nhận]` |
| T4 | **Tách gói EPS riêng** (đơn EPS đầu tiên 16/04); EPS UI update (mốc 4M); iOS 2.0.1 (21/04) | **Tái cấu trúc ASA 19/4**; KR +206% YoY, phần lớn nhờ phục hồi kênh chuyển khoản KR (3 → 111 đơn) | 503,9M (+27,2%) · MB05; RPT-T4; ST · `[Fact]` |
| T5 | **UI v2 (25/5):** completion Đề Full giảm ~1/3, traffic paywall từ `full_test` −85%; Premium+ (Premium + AI) | **Cắt Ads** (User Ads −38% MoM); bug đăng nhập 23/5 | 337,0M (−5,3%); profit +22,4% YoY · RPT-T5; FE · `[Fact]` |
| T6 | Đấu trường Từ vựng; đề dự đoán 107 | **Viral Threads TW**; HK theo đà; **vào TH 22/6** (booking + Ads); **giảm giá KR** | 409,7M (+5,6%); User +78,8% MoM, CR 1,54% · RPT-T6; 9T · `[Fact]` |
| T7 | Gộp gói AI; cập nhật lại giá KR | Kỳ 107; Booking tăng (xây mạng AFF/KOC TH, TW); TH Me/Re 103% | 376,9M (+3,4%); **Me/Re 41,4%** · RPT-T7 · `[Fact]` |
| T8 | Module Từ vựng P1 | UAC iOS KR (4/8); dừng UAC iOS VN; ngày biết điểm 13/8; TH dừng từ W33; BigQuery bắt đầu 06/08 | **468,3M (+28,1%)** · PBI09; 9T · `[Fact]` |
| T9 | Module Từ vựng P2 (widget); sự kiện Thỏ Ngọc 21–27/9; đề dự đoán kỳ 108 mở bán muộn (29–30/9) | Flashsale 12h 9/9 và 15/9 (+85–107% doanh thu ngày); lỗi mất ô nhập mã AFF; Ads vượt trần 26% | 413,4M (+13,7%) · PBI09; RPT-T9 · `[Fact]` |
| Đầu T10 | FSRS (Từ vựng P3) rollout 01–02/10 | — | **Đầu T10, chưa đủ tháng** |

**Chưa xác định ngày** `[Cần xác nhận]`:
- Ngày tài khoản ASA VN bị khoá/on hold (9T §3.2).
- Ngày bắt đầu và mức giảm giá KR: 9T ghi "từ T6", Q3P ghi hành động "update lại giá KR" ở T7.

**Biến động bất thường và giải thích theo nguồn** (giả thuyết của team, chưa kiểm định):
- **T2/2026 −21,8%.** Tết kéo dài và seeding yếu, trong khi T2/2025 có nền cao nhờ Threads (Q1M) `[Fact]`.
- **T6/2026 User +78,8% nhưng CR chỉ 1,54%.** Người dùng mới chủ yếu từ TW/TH/HK (viral, GTM) nên CR thấp; UI v2 làm mất traffic paywall (RPT-T6; FE) `[Fact]`.
- **T9/2026 User −26,9% MoM.**
  - Mất ranking keyword "topik" ở VN và hết hiệu ứng viral TW/TH (RPT-T9) `[Fact]`.
  - Một phần là artifact: user Android 24–30/9 là số điền bù.
- **Artifact đã loại:**
  - DAU/MAU 8,8% (bị thổi bởi event tự động `EPS`).
  - Tỷ lệ bấm nâng cấp Luyện tập "34% → 8%" (đổi tên event từ v1.9.99).
  - Đơn backend nhảy 51 → 531 ở T1/2026 (do cách chọn mẫu).

---

## 3. Quy mô & tăng trưởng người dùng

**Định nghĩa:**
- **User Tổng (PowerBI)** = New User + Returning User, chỉ Android + iOS. Đây là tổng user-ngày, **không phải MAU**. Là NU, FO hay AU thì `[Cần xác nhận]`.
- **User Organic** = Tổng − Ads.
- **FO PowerBI** ≈ GA4 `first_open`: số T1–T4/2026 trùng đúng (27.375 / 18.998 / 34.446 / 32.117) `[Suy luận]`.

| Kỳ | 2025 | 2026 | YoY | Nguồn · nhãn |
|---|---|---|---|---|
| 9T User | 280K | **250K** | **−10,8%** | 9T §2.4 · `[Fact]` (cộng tháng ra 244.732; lệch nhỏ) |
| 9T New User | 201K | 181K | −10,3% | 9T · `[Fact]` |
| T1 / T2 / T3 | 23.219 / 28.471 / 34.680 | 24.437 / 17.493 / 30.791 | +5% / −39% / −11% | TGT; MB05 · `[Fact]` |
| T4 / T5 | 33.865 / 35.506 | 28.492 / 20.078 | −16% / −43% | MB05 · `[Fact]` |
| T6 / T7 | 30.936 / 35.905 | 37.255 / 35.971 (đã sửa gap) | +20% / 0% | RPT-T6/T7 · `[Fact]` |
| T8 / T9 | 29.417 / 27.802 | 29.013 / 21.202 (điền bù; gốc 18.913) | −1% / −24% | PBI09 · `[Fact]` / T9 `[Cần xác nhận]` |

- **User Ads giảm mạnh.** Android Ads T5/2026 3.128, so với 13.092 T5/2025 (−76%) (MB05) `[Fact]`.
- **Share Organic tăng.** 50,7% (T9/25) → 57,7% (T9/26) (RPT-T9) `[Fact]`. `[Suy luận]` Tăng chủ yếu vì Ads bị cắt, không phải vì organic tăng: Organic T9 vẫn −13,2% YoY.
- **GA4 app (user chủ động)** (FE · T1–T9/2026) `[Fact]`:
  - MAU 46,5K (T2) – 68,1K (T6, đỉnh viral) – 53,5K (T9, −8,1% YoY).
  - DAU/MAU GA4 6,5–7,2% cả 9 tháng. T9: 7,75% (BQ sạch) / 6,86% (GA4), so với T9/2025 7,18%. Mục tiêu 4M ≥ 9% cuối Q3.
  - 57,2% MAU T9 chỉ mở app 1 ngày/tháng.

---

## 4. Doanh thu & monetization

### 4.1 Re theo tháng (PowerBI)

| Tháng | Re 2025 | Re 2026 | YoY | Đơn 2026 | ARPPU 2026 (Re ÷ đơn) | CR 2026 |
|---|---|---|---|---|---|---|
| T1 | 328,1 | 405,1 | +23,5% | 493 | 822K | 2,02% |
| T2 | 464,4 | 363,0 | −21,8% | 429 | 846K | 2,45% |
| T3 | 521,8 | 644,0 | +23,4% | 869 | 741K | 2,82% |
| T4 | 396,2 | 503,9 | +27,2% | 671 | 751K | 2,36% |
| T5 | 355,9 | 337,0 | −5,3% | 466 | 723K | 2,32% |
| T6 | 388,1 | 409,7 | +5,6% | ~574 `[Suy luận]` | ~714K | 1,54% |
| T7 | 364,7 | 376,9 | +3,4% | 497 | 758K | 1,38% |
| T8 | 365,4 | 468,3 | +28,1% | 565 | 829K | 1,95% |
| T9 | 363,7 | 413,4 | +13,7% | 514 | 804K | 2,42% (trên user điền bù) |
| T10–T12/2025 | 294,1 / 286,4 / 412,0 | — | — | — | — | — |
| **9T** | **3.548** | **3.919** | **+10,5%** | **5.078** | **772K** (9T/25 818K) | **2,04%** (1,55%) |
| **FY2025** | **4.540,8** (BP25) | — | — | 5.505 | ARPU 825K | — |

Nguồn: TGT, MB05 (2025); MB05, RPT-T6..T9, PBI09, 9T (2026) `[Fact]`.
- **Theo quý (9T §2.2):** Q1 1.412M (+7,4%), Q2 1.250M (+9,7%), Q3 1.257M (+14,9%) `[Fact]`.
- **Doanh thu mang tính mùa thi.** Đỉnh rơi vào T3 (kỳ TOPIK quý 1 + đề dự đoán) và T8 (ngày biết điểm, gói vĩnh viễn) `[Suy luận]`.
- **Baseline 2025 không thống nhất** `[Cần xác nhận]`. Các số đang có:
  - FY2025: 4.533,4M (TGT) / 4.540,8M (BP25) / "~4,5 tỷ" (wiki).
  - 9T/2025: 3.548M (9T) / 3.779,6M (FE).
  - Hệ quả: YoY 9T có thể là +10,5% hoặc **chỉ +3,0%**.
- TGT T10–T12/2025 nhiều khả năng là số dự báo, không phải actual → dùng MB05 cho Q4/2025 `[Suy luận]`.

### 4.2 Cấu phần & platform

- **Cấu phần FY2025** (TGT) `[Fact]`:
  - Purchase Mobile (chuyển khoản trong app) 2.770,6M (~61%).
  - IAP 846,5M · Web 799,9M · Admob 116,3M.
  - Theo by-product: **78,5% Re ngoài store** (Mobile + Web) (BP25).
- **IAP tăng mạnh từ T6/2026** (165,7M, +100% YoY), cùng thời điểm giảm giá KR và viral TW (RPT-T6) `[Fact]`. `[Suy luận]` Mảng ngoài VN mua nhiều qua store.
- **Platform FY2025** (BP25) `[Fact]`:
  - iOS 2.697,9M (59,4%), CR 1,80%.
  - Android 1.040,3M (22,9%), CR 0,80%.
  - Web 802,5M (17,7%).
  - Lưu ý: Web 2025 lẫn một phần Android (gate).
- **Platform T6–T9/2026: không có trong repo** `[Fact]`. GA4 Android revenue: loại (gate).

### 4.3 Cơ cấu gói (PowerBI T8/2025 vs T8/2026; CCG)

| Nhóm gói | T8/2025 Re (share) | T8/2026 Re (share) |
|---|---|---|
| Vĩnh viễn | 189,5M (53,0%) | 182,5M (39,7%) |
| 12 tháng | 88,1M (24,6%) | 140,6M (30,6%) |
| 6 tháng | 77,9M (21,8%) | 70,4M (15,3%) |
| AI kèm premium | 0 | 59,5M (12,9%) |
| EPS | 0 | 5,2M (1,1%) |

`[Fact]` (nhóm gói gộp theo tên SKU = `[Suy luận]`). Kỳ dữ liệu của 2 file có bộ lọc kép: `[Cần xác nhận]` file 2025 = T8/2025. `[Suy luận]` Cơ cấu dịch từ gói vĩnh viễn sang gói 12 tháng và gói kèm AI.
- **Order backend T1–T9/2026** (ORD) `[Fact]`: 6.028 đơn; bỏ admin/event còn 5.413; bỏ thêm add-on AI còn 5.153, lệch PowerBI (5.078) **+1,5%**. Nhóm 12 tháng 32,8%, vĩnh viễn 23,4%, 6 tháng 21,3%, đề dự đoán 5,8%, EPS ~3%.
- **EPS** (UR) `[Fact]`: 157 user / 179 giao dịch, toàn bộ phát sinh từ 2026 (T4 18 · T5 39 · T6 26 · T7 40 · T8 21 · T9 33). 42/157 user EPS đồng thời có premium TOPIK. Doanh thu EPS chỉ tách được ở T8 (5,2M).

### 4.4 Renewal, upsell, refund

⚠ Thiên lệch chọn mẫu → chỉ dùng số "từ 2026". "Premium hợp lệ" TOPIK = gói ≥6 tháng (HSK ≥3 tháng → không so trực tiếp).

| Chỉ số | Giá trị | Nguồn · nhãn |
|---|---|---|
| Renewal sau hết hạn (kỳ bắt đầu từ 2026) | **5,9%** (28/473 kỳ; toàn bộ là gói 6 tháng mua T1–T4) · trong 30 ngày 5,6% | UR · `[Fact]` (renewal 91% của kỳ trước 2026 = artifact, loại) |
| Kỳ hết hạn trong Q3/2026 | 47/488 = 9,6% | UR · `[Fact]` |
| Upsell khi đang premium | **6,1%** (260/4.260 user; Q1 7,6% · Q2 7,0% · Q3 3,9%), chủ yếu nhờ đề dự đoán | UR (`DS_upsell` dedup 10 dòng) · `[Fact]` |
| Renewal EPS | **Không đo được.** Chưa kỳ nào hết hạn (sớm nhất 16/10/2026); cột mua lại rỗng 100% | UR · `[Fact]` |
| Renew/Total FY2025 | 11,6% (638 đơn) | PERF25 · `[Fact]`; định nghĩa Renew PowerBI `[Cần xác nhận]` |
| Refund FY2025 | 52 đơn, **0,94%**. SKU cao: 12months_70_auto 7,5%, 6months_50_1 6,8%. iOS 1,48% vs Android 0,31% | PERF25 · `[Fact]` |
| Refund T8 | 1,03% (T8/25) → 1,95% (T8/26) | CCG · `[Fact]` |
| Refund theo cohort; refund 2026 đầy đủ | **MISSING** (export chỉ `active=1`) | — |

---

## 5. Thị trường

| Thị trường | Re 9T/25 | Re 9T/26 | YoY | Share 9T/26 | Diễn biến (nguồn: 9T §3.2, §4.2; RPT-Tx) |
|---|---|---|---|---|---|
| 🇻🇳 VN | 2.780,0 | 2.543,7 | −8,5% | **64,9%** (2025: 78,3%) | New User −25%; creative mòn; mất ranking "topik"; ASA bị khoá. Giảm tập trung ở T2 và T5–T7; **T8–T9 đã vượt cùng kỳ** (+7%, +14%). CR 1,70% → 2,15% `[Fact]` |
| 🇰🇷 KR | 375,5 | 736,0 | +96,0% | 18,8% | CR 1,61% → 3,59%. 91% mức tăng nằm ở T1–T5; theo quý 331 → 251 → 154M sau giảm giá T6 `[Fact]` |
| 🇹🇼 TW | 27,5 | 192,2 | ×7 | 4,9% | Viral Threads từ T6: 67,6M (T6) → 51 → 34 → 27M (T9); chi phí/user Ads 6,5K → 17,7K `[Fact]` |
| 🇭🇰 HK | 14,0 | 51,0 | ×3,6 | 1,3% | Hoàn toàn organic, đi theo TW `[Fact]` |
| 🇹🇭 TH | 10,4 | 41,2 | ×4 | 1,1% | Vào 22/6, T7 Me/Re 103%, dừng từ W33 `[Fact]` |
| ID/JP/US | 167,1 | 150,9 | −9,7% | 3,9% | Không đầu tư `[Fact]` |

- **Thị trường dẫn dắt:** VN về quy mô; KR về tăng trưởng 2026 (H1). `[Suy luận]` TW/HK là cú hích viral, chưa thành nền ổn định.
- **Diaspora:** không có trường quốc tịch → `[Cần xác nhận]`. Bằng chứng định tính duy nhất là phỏng vấn người dùng tại Hàn: du học sinh/người nước ngoài thi TOPIK vì học bổng, và khó thanh toán ra nước ngoài (`data/converted/user-research-migii-topik-phong-van-khach-hang.md`) `[Fact định tính]`.
- **CSAT theo `country`** (CSAT · T1–T9/2026) `[Fact]`: vn 45%, kr 28,3%, tw 4%.

---

## 6. Kênh & CAC

**Định nghĩa:**
- CAC PowerBI = ME tổng ÷ đơn (tính trên đơn, không trên payer mới).
- "LTV/CAC" = ARPU ÷ CAC, **không phải LTV**.
- Chi phí chung lặp qua 3 platform → không cộng 3 lần (gate).

| Kỳ | Chỉ số | Giá trị | Nguồn · nhãn |
|---|---|---|---|
| FY2025 | ME tổng / Me/Re / CAC | 1.633,5M / 36,0% / **296,4K** (cao nhất 3 SP) | TGT · `[Fact]` |
| FY2025 | ME Ads / CPI | 907,2M / 4.382đ; User Ads 56% user (cao nhất 3 SP) | TGT · `[Fact]` |
| FY2025 (khử trùng chi phí chung) | CAC | 269,2K | BP25 · `[Suy luận]` |
| 9T/2026 | ME Ads; Re/ME Ads; chi phí/user Ads | 640 → 680M (+6,3%); 5,54 → 5,76; **4.111 → 5.845đ (+42%)** | 9T §2.4 · `[Fact]` |
| T5–T9/2026 | Re − chi phí Ads | 1.608M, +10,8% YoY | 9T · `[Fact]` |
| T7/2026 | Me/Re | 41,35% (Booking tăng vọt) | RPT-T7 · `[Fact]` |
| T9/2026 | CPI Ads | 6.919đ, ≈ 2× mức CPI giả định trong kế hoạch (3.185đ); Ads vượt trần 26% | 9T §7.2; PBI09 · `[Fact]` |

- **Thay đổi kênh 2026** (9T §5; RPT-T5, RPT-T9) `[Fact]`:
  - Tái cấu trúc ASA 19/4: VN chuyển sang Exact và tách campaign đối thủ; ASA KR "topik" lên top 5.
  - Cắt Ads T5.
  - UAC iOS KR (4/8); dừng UAC iOS VN (T8).
  - Đối thủ đấu ASA trên từ khoá "migii topik" tại VN.
- **CAC kênh × quốc gia:** chỉ năm 2025 có chiều kênh, nhưng UA report không tách theo SP → **không có CAC kênh × quốc gia riêng TOPIK** `[Fact]`. 2026 chỉ có Ads/Organic.
- **Affiliate:**
  - 2026 (ORD · T1–T9) `[Fact]`: 103 mã; 1.102 đơn có mã (18,3% đơn backend); top 10 mã chiếm 65,8% đơn affiliate, **2 mã lớn nhất chiếm ~33%**; gói chính vĩnh viễn; giảm giá AFF phổ biến 70% hoặc 90%. Doanh thu quy đổi các đơn có giá ≈ 855 triệu `[Suy luận]` (đơn vị tiền chưa xác nhận). **Không có commission theo mã.**
  - Theo báo cáo `[Fact]`: Q1 "80%+ doanh thu AFF từ 2 đối tác lớn"; W25 AFF = 50,5% doanh thu tuần (Q1M; RPT-T6).
  - T9: AFF giảm 37% trong tuần lỗi mất ô nhập mã; AFF Revenue T9 **chưa đo được** (RPT-T9) `[Fact]`.

---

## 7. Retention & funnel

**Có gì**

| Nguồn | Giá trị | Nhãn |
|---|---|---|
| q-metrics D1/D7/D30 2026 (gộp mọi platform; nhập tay) | T1 17,4 / 4,4 / 1,93% · T3 18,8 / 5,7 / 2,33% · T5 17,1 / 4,5 / 1,62% · T7 18,8 / 4,6 / 1,54%. Target từ Q2: 20 / 5 / 2% | `[Fact]` (QM, Q3P) |
| q-metrics 2025 cùng kỳ | D30 1,14–2,59% | `[Fact]` |
| PowerBI FY2025 theo platform | iOS 20,9 / 6,0 / 2,37% · Android 15,6 / 4,1 / 1,44% | `[Fact]` (PP25) |
| BigQuery cohort T8/2026 (first_open 06–31/08) | D1 / D7 / D30 = **21,0 / 5,4 / 2,15%**. D30 theo level: TOPIK II 3,41% · TOPIK I 2,12% · EPS 1,79% · không chọn level 0,93%. iOS 2,36% vs Android 1,82% | `[Fact]` (FE). Cùng báo cáo có chỗ ghi 2,06% → `[Cần xác nhận]` |
| Người mua | 51,5% còn active tuần 4 sau mua | `[Fact]` (FE) |
| Activation (cohort T8) | first_open → Home 83,9%; 15,3% user mới không chọn level (D1 4,3%) | `[Fact]` (FE) |

**Funnel / tính năng (rời rạc, không nối user)**
- **UI v2 (25/5):** completion Đề Full TOPIK I 40% → 26%, TOPIK II 23% → 14% (FE) `[Fact]`.
- **Từ vựng:** reach 40–44% MAU; là nguồn #1 dẫn vào màn thanh toán (58% lượt có `source`) (FE) `[Fact]`.
- **Widget từ vựng** (03–27/09): 9,5% premium mở Home có thêm widget (`reports/analysis/2026-09-28-topik-widget-flow-funnel.md`) `[Fact]`.
- **Sự kiện Thỏ Ngọc:** DAU −3,7% so với KPI +10%; 0 đơn dùng mã sự kiện (`reports/analysis/2026-09-30-topik-su-kien-tho-ngoc-evaluation.md`) `[Fact]`.
- **Tệp EPS:** 65,1% chỉ dùng EPS, gần như "app trong app"; reach EPS đỉnh 6,5% MAU (T4), còn 3,1% (T9) (FE) `[Fact]`.

**Không tin / MISSING**
- Funnel purchase dựa `purchase_completed`: **loại** (event bị spam ở TW).
- Paywall `source` là `(not set)` ở T1–T7; Premium V2 không gắn `source` → không gán được trigger cho đơn.
- **MISSING:**
  - **D90**.
  - **Retention cohort × thị trường × platform**.
  - q-metrics T8–T9.
  - Cohort trước 06/08/2026 trên BigQuery.
- Sensor Tower retention không có app Migii.

---

## 8. Khách hàng

**CSAT in-app 2026** (CSAT · T1–T9, 16.794 lượt sau dedup) `[Fact]`
- **Thấp nhất trong 3 app.** Rating TB **4,09**; 4–5★ 72–78%/tháng; **1–2★ 10,8–14,8%** (JLPT ~6–8%, HSK ~7–8%).
- Theo feature: home 38,4% lượt (4,10), theory 35,1% (**3,98**), exam 11% (4,16).
- Premium 4,23 vs free 4,04.
- Theme comment (đếm keyword thô, 3.276 comment) `[Suy luận]`: khen 34,9%, khó/dễ 4,3%, đề thi 3,9%, giá/paywall 2,5%, lỗi/bug 2,2%.
- **Survey lần đầu vào app (ORD CSV, T1–T9/2026)** `[Fact]`: TB 4,25; 79,3% 4–5★. Feature được chấm nhiều nhất là theory (41%).

**Review store** (`data/converted/appstore-reviews-topik-apps.md` · 03/2025 → 03/2026) `[Fact]`
- Android 152 review, 4,00★ (1★ 18%). iOS 139 review, 4,71★.
- Tag nhiều nhất: Service, Content, **Performance & Bugs (Android 24)**.
- Phàn nàn (diễn giải): bị yêu cầu mua trước khi thử đề, phần free ít, lỗi đổi mật khẩu, lỗi mic.
- Brand audit (`reports/brand/2026-05-brand-health-audit-migii-topik.md`): rating gộp 4,33★; review rate 0,45% MAU; app bản địa "TOPIK 한국어능력시험" có ~1.400 review so với 131 của Migii tại KR `[Fact]`.
- Rating store q-metrics T4–T7/2026: 4,49–4,51 (mục tiêu 4,6) `[Fact]`.

---

## 9. Cạnh tranh (Sensor Tower — ước tính bên ngoài, USD)

TOPIK là **app duy nhất của Migii có trong `download_rev.csv`**.
- **Tập so sánh:** category "Learn Korean", 12 quốc gia, 2025-01 → 2026-07 (2026 = 7 tháng), đã loại 7 app không phải tiếng Hàn bị gắn nhầm category `[Suy luận]`.
- **Giới hạn:**
  - "Topik Test", đối thủ chính tại VN (~66% share VN theo 9T §6.2), **không có trong file**.
  - 35% dòng có downloads = 0 nhưng revenue > 0 ("dưới ngưỡng").
  - Sensor Tower chỉ ước tính IAP store. Migii TOPIK 2025 chỉ ~$38,6K, trong khi Re nội bộ là 4.540,8M VND → **không dùng Sensor Tower để đo doanh thu Migii**, chỉ để so share tương đối.

| Quốc gia | Share revenue Migii 2025 → 2026 T1–7 | Hạng | Đối thủ lớn |
|---|---|---|---|
| VN | 28% → 34% | #1 | HeyKorea (có thể cùng hệ eUp `[Cần xác nhận]`), Learn Korean & Study Hangul, Edmicro TOPIK |
| KR | 25% → 29% | #1 | TTMIK Stories, FunPik |
| TW | 8% → 23% | #3 → #2 | Learn Korean & Study Hangul, HeyKorea |
| TH | 2% → 7% | #9 → #4 | **EPS Korea Study (39–47%)** |
| Tổng 12 nước | 8,0% → 11,1% | — | — |

- **Trong tập con app luyện thi TOPIK/EPS:** Migii chiếm **~59% revenue** cả 2025 và 2026 (`[Suy luận]`, tính từ ST).
- **Theo tháng, ST xác nhận các sự kiện nội bộ:**
  - DL TW tăng 19 → 6.938 và DL TH 0 → 3.609 ở T6/2026.
  - Revenue tổng thấp nhất T5/2026 (cắt Ads).
  - Revenue KR T7/2026 thấp nhất 19 tháng (sau giảm giá) `[Fact, ST ước tính]`.
- **Các con số share khác nhau giữa nguồn:** 4M "niche share 39% (#1)"; 9T "Migii 73% share KR" (Market Dashboard); ST tính lại như trên. Mỗi nguồn dùng tập app và kỳ khác nhau → **không đối chiếu trực tiếp** `[Cần xác nhận]`.
- **Đối thủ định tính** (9T §6.2, thứ cấp):
  - Topik Test: không cập nhật, không chạy Ads, giá $9,99 trọn đời, vẫn giữ ~66% VN.
  - Eggbun: lần đầu chạy paid UA.
  - FunPik: dừng UA sau T5.

---

## 10. Khoảng trống & cảnh báo data

**Số đã loại vì gate**
1. **Doanh thu/ARPPU theo user từ backend.** `price_sale = 0` với 100% đơn IAP TOPIK.
2. **Xu hướng đơn backend 2024–2025 và cú nhảy 51 → 531 ở T1/2026** (artifact chọn mẫu).
3. **Renewal 91% và cột "toàn bộ dữ liệu"** (renewal 48,1%, upsell 8,9%) của upsell-renewal.
4. **Renewal EPS** (chưa có dữ liệu).
5. **Funnel `purchase_completed`** (spam ở TW).
6. **GA4 Android revenue.**
7. **User T9 gốc 18.913 / CR 2,72%** (thiếu user Android 24–30/9). User T8 bản không `-fixed`; user T7 raw.
8. **DAU/MAU 8,8%** (event tự động `EPS`) và **tỷ lệ nâng cấp Luyện tập 8%** (lỗi đo).
9. **Sensor Tower revenue dùng làm doanh thu Migii.**
10. **Affiliate 2025**: file gộp 3 SP, không tách được TOPIK.
11. **ME cộng 3 platform** (2025).

**Lệch số giữa nguồn (ghi cả hai)**

| Chỉ số | Nguồn A | Nguồn B |
|---|---|---|
| Re FY2025 | 4.533,4M (TGT) | 4.540,8M (BP25); "~4,5 tỷ" (wiki) |
| Re 9T/2025 → YoY 9T | 3.548M → +10,5% (9T) | 3.779,6M → +3,0% (FE) |
| Re T3/2026 | 644,0M (MB05, 9T) | 618,3M (Q1M, FE) |
| Re T10–T12/2025 | 294,6 / 353,5 / 335,8M (TGT, nghi forecast) | 294,1 / 286,4 / 412,0M (MB05) |
| Re/đơn T4/2026 | 503,9M / 671 (MB05) | 505,3M / 713 (RPT-T4) |
| ME T8/2026 | 128,6M (PBI09) | 133,3M (RPT-T8) |
| AFF đỉnh T1/2026 | 113M (9T) | 103M (Q1M) |
| D30 cohort T8 | 2,15% (FE scorecard) | 2,06% (FE mục B) |
| DAU/MAU T9 | 7,75% (BQ sạch) | 6,86% (GA4) |
| Đơn 9T/2026 | 5.078 (PowerBI) | 6.028 / 5.413 / 5.153 (backend: tổng / bỏ admin-event / bỏ add-on) |
| Vị thế thị trường | 4M: niche share 39%, "$56K (19,7%)" — $56K mâu thuẫn với 19,7% | 9T: 73% share KR · ST: 25–34% "Learn Korean" ở VN/KR |
| Target T7/T8 2026 | 461,4 / 462,3M (TGT sau BOD) | 521,7 / 500,2M (RPT-T7/T8) |

**Câu hỏi `[Cần xác nhận]`**
1. Baseline Re 2025 chính thức (FY và 9T) để chốt YoY 9T là +10,5% hay +3,0%?
2. TGT T10–T12/2025 là actual hay forecast?
3. Re T3/2026 là 644,0M hay 618,3M?
4. "User Tổng" PowerBI có đếm unique không? Vì sao khác "Total User" q-metrics?
5. IAP và Purchase Mobile trong PowerBI khác nhau thế nào? Re là gross hay net?
6. Ngày tài khoản ASA VN bị khoá và ngày mở lại?
7. Ngày bắt đầu và mức giảm giá KR?
8. 151–177 đơn `migii_topik_mia_25uses` ở T9 là đơn trả phí hay quà/sự kiện?
9. "HeyKorea" có phải app eUp không? Market Dashboard dùng tập app nào?
10. Payment Fail VN 54,3% (T5–T6/2026): định nghĩa là gì, đã sửa chưa?

**Data còn thiếu cho TOPIK**
- Doanh thu theo platform T6–T9/2026.
- Doanh thu IAP theo transaction, nên không có LTV, payback hay ARPPU theo cohort.
- Refund 2026 / theo cohort.
- Commission AFF theo mã và mapping mã → publisher.
- CSAT/NPS định kỳ dạng tổng hợp chính thức.
- File PowerBI gốc (`data/raw/migii-topik/`, `data/raw/MK_05.26/`) không có trong repo.

---

*Liên quan:* [[BU2-operational-history-overview]] · [[migii-jlpt-operational-history]] · [[migii-hsk-operational-history]] · [[migii-toeic-operational-history]] · [[topik-overview]] · [[topik-product-bible]] · [[STRATEGY_4M_2026-2028]] · [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-10-06-topik-feature-effectiveness-t1-t9]] · [[2026-10-06-topik-upsell-renewal]]

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/INDEX.md]] — Bản đồ file Data Review 2026
- [[Data_review_2026/01-Product/2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh.md]] — Chỉ số tính năng TOPIK T1–T9/2026
- [[reports/analysis/2026-10-06-topik-feature-effectiveness-t1-t9.md]] — Đánh giá tính năng TOPIK T1–T9
- [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh.md]] — Tổng kết kinh doanh 9T/2026 dòng Migii
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-feedback-topik-converted.md]] — CSAT feedback TOPIK theo chủ đề
- [[reports/yearly/2026-product.md]] — Review Product 2026 — Migii & Thị trường
