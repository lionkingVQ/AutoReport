# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 29/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-30
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-10-29 so với ngày liền trước (2026-10-28) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_2026-10-29.json` (Meta Ads, account `act_2284374015311688`) · `C:\Users\admin\AppData\Local\Temp\meta_daily_report\net_data_2026-10-29.json` (TikTok Ads, AppLovin) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US (riêng ad set `ID_New` của camp Test creative đang tắt). Tiền VND. Meta: 7 camp đang bật — **1 camp Claude lên** (`US_AA_ios_claude_27/10`, M1) và **6 camp người khác lên** (M2–M7). TikTok, AppLovin: toàn bộ camp do người khác lên (nguồn không đánh dấu người lên camp; tên camp mang `huonglnq`). Camp Claude mới chạy ngày thứ 3 → **mẫu rất nhỏ (2 Install), chưa đủ để kết luận mạnh**.

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 29/10 chi 3.725.718 VND (+9,1%) nhưng chỉ 81 Install (−12,9%) → CPI chung 45.997 VND, **xấu hơn 25,3%** so với 36.721 hôm trước. Meta giữ nhịp (CPI 44.123, −1,2%); TikTok (Install 38 → 24, CPI +50,3%) và AppLovin (CPI +26,7%) kéo xấu.
- **Nguyên nhân chính:** TikTok ipm −48,2% (riêng camp `US_21/10` mất 9 Install); AppLovin cvr −26,0%, chiếm 38,8% Spend nhưng chỉ 23,5% Install; trong Meta, camp M6 (CPI +243,8%) kéo CPI Meta về đi ngang — loại M6 thì CPI Meta −25,0%.
- **Cần quyết:** tắt ad Christmas_New (M6), giảm 20% ngân sách camp A3 (AppLovin), không tăng ngân sách M6; xác nhận ngân sách ad set Christmas (M4) để xét +20%.
- **Rủi ro lớn nhất:** Install TikTok báo trễ (SKAN) nên số hôm nay chưa chốt; CPI cộng dồn M6 (81% mốc) bị ad set `ID_New` đã tắt làm đẹp, riêng US là 117% mốc; camp Claude M1 mới 2 Install, chưa đủ mẫu.

Quy ước: Δ% = 29/10 so với 28/10. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. Mọi số đều VND.

### Meta (7 camp đang bật)

| Mã | Camp (ad set) · ID | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_27/10` (Claude) · 120249843078000372 | 129.303 | +21,3% | 2 | chưa có kỳ so sánh | 64.652 | chưa có kỳ so sánh |
| M2 | `US_AA_ios_huonglnq_26/10` (Cute animal_ Night ver) · 120249827685010372 | 141.937 | −19,7% | 3 | +200% (1 → 3, n nhỏ) | 47.312 | −73,2% |
| M3 | `US_AA_ios_huonglnq_26/10` (Cute animal_ Day ver) · 120249827577410372 | 83.428 | −11,8% | 3 | +50% (2 → 3, n nhỏ) | 27.809 | −41,2% |
| M4 | `US_AA_ios_huonglnq_26/10` (Christmas) · 120249827315380372 | 373.773 | +45,0% | 14 | +100% | 26.698 | −27,5% |
| M5 | `US_AA_ios_huonglnq_26/10` (IG Reel) · 120249827152230372 | 121.180 | +17,2% | 3 | +50% (2 → 3, n nhỏ) | 40.393 | −21,8% |
| M6 | `Test creative_AA_ios_huonglnq_15/10` · 120249683364420372 | 343.778 | −14,1% | 3 | −75,0% | 114.593 | +243,8% |
| M7 | `US_AA_ios_anhdm_22/9` · 120249366205810372 | 483.258 | +27,6% | 10 | 0% | 48.326 | +27,6% |
| | **Tổng Meta** | **1.676.657** | **+10,5%** | **38** | **+11,8%** | **44.123** | **−1,2%** |

Cộng dồn từ lúc bắt đầu (mốc baseline Meta = CPI gộp 14 ngày 41.834, n = 411 Install, 6 camp không do Claude lên):

| Mã | Bắt đầu | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|
| M1 | 2026-10-27 | 270.939 | 2 | 135.470 | 324% (n=2, chưa đủ mẫu) |
| M2 | 2026-10-26 | 644.957 | 8 | 80.620 | 193% (n=8) |
| M3 | 2026-10-26 | 343.155 | 7 | 49.022 | 117% (n=7) |
| M4 | 2026-10-26 | 916.224 | 27 | 33.934 | 81% (n=27) |
| M5 | 2026-10-26 | 378.699 | 6 | 63.116 | 151% (n=6) |
| M6 | 2026-10-15 | 4.351.768 | 128 | 33.998 | 81% — **riêng US: 4.067.153 / 83 = 49.002 → 117%** (xem 2.2) |
| M7 | 2026-09-22 | 26.631.737 | 707 | 37.669 | 90,0% (n=707) |
| | **Tổng 7 camp** | **33.537.479** | **885** | **37.895** | 91% |

### TikTok (3 camp đang bật + 5 camp đã tắt còn Install báo trễ)

| Camp · ID | Trạng thái | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| `US_AA_ios_huonglnq_26/10` · 1880100756000290 (T1) | Bật | 203.482 | +1,7% | 8 | 0% | 25.435 | +1,7% | 803.853 | 25 | 32.154 |
| `US_AA_ios_huonglnq_26/10` · 1880100546919969 (T2) | Bật | 200.490 | +0,1% | 5 | −37,5% | 40.098 | +60,1% | 801.488 | 18 | 44.527 |
| `US_AA_ios_huonglnq_21/10` · 1879646556529666 (T3) | Bật | 198.395 | −0,6% | 4 | −69,2% | 49.599 | +223,2% | 1.407.069 | 53 | 26.548 |
| `US_AA_ios_huonglnq_22/10` · 1879720036536530 | Tắt | 0 | 0 → 0 | 1 | −66,7% | chi 0 | — | 817.721 | 34 | 24.051 |
| `US_AA_ios_huonglnq_20/10` · 1879554740811170 | Tắt | 0 | 0 → 0 | 2 | −33,3% | chi 0 | — | 1.162.580 | 41 | 28.356 |
| `US_AA_ios_huonglnq_12/10` · 1878839211223169 | Tắt | 0 | 0 → 0 | 4 | +33,3% | chi 0 | — | 3.054.556 | 127 | 24.052 |
| `AU_AA_ios_huonglnq_22/10` · 1879733498628193 | Tắt | 0 | −100% (34.845 → 0) | 0 | 0 → 0 | — | — | 1.037.410 | 11 | 94.310 |
| `CA_AA_ios_huonglnq_23/10` · 1879826525684050 | Tắt | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 616.433 | 8 | 77.054 |
| **Tổng TikTok** | | **602.367** | **−5,1%** | **24** | **−36,8%** | **25.099** | **+50,3%** | **9.701.110** | **317** | **30.603** |

### AppLovin (4 camp, gốc USD đã quy đổi VND)

| Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|
| `US_AA_ios_huonglnq_19/10` · c652f754… (A1) | 537.255 | +33,9% | 7 | −12,5% | 76.861 | +53,6% | 2.924.599 | 53 | 55.196 |
| `US_AA_ios_huonglnq_19/10` · 58981e8c… (A2) | 486.702 | +3,4% | 7 | +16,7% | 69.639 | −11,2% | 3.004.297 | 40 | 75.056 |
| `US_AA_ios_huonglnq_19/10` · 1dad864c… (A3) | 422.737 | +8,3% | 5 | −28,6% | 84.599 | +51,8% | 2.826.330 | 32 | 88.210 |
| `US_AA_ios_huonglnq_15/10` · ff87a1b2… (A4) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 1.687.596 | 22 | 76.603 |
| **Tổng AppLovin** | **1.446.694** | **+14,6%** | **19** | **−9,5%** | **76.142** | **+26,7%** | **10.442.822** | **147** | **71.040** |

### Tổng 3 network (VND)

Tổng = Meta + (TikTok + AppLovin, `total_vnd_ex_meta`: Spend 2.049.061 · Install 43 · CPI 47.653, đã khớp từng camp ở trên).

| Network | Spend 29/10 | Tỷ trọng Spend (28/10) | Δ% Spend | Install | Δ% Install | CPI | Δ% CPI |
|---|---|---|---|---|---|---|---|
| Meta | 1.676.657 | 45,0% (44,4%) | +10,5% | 38 | +11,8% | 44.123 | −1,2% |
| TikTok | 602.367 | 16,2% (18,6%) | −5,1% | 24 | −36,8% | 25.099 | +50,3% |
| AppLovin | 1.446.694 | 38,8% (37,0%) | +14,6% | 19 | −9,5% | 76.142 | +26,7% |
| **Tổng 3 network** | **3.725.718** | 100% | **+9,1%** | **81** | **−12,9%** | **45.997** | **+25,3%** |

Ngày 28/10 để đối chiếu: Spend 3.415.054 · Install 93 · CPI 36.721. Tỷ trọng Install 29/10: Meta 46,9% · TikTok 29,6% · AppLovin 23,5%.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Mỗi camp 3 dòng: 29/10, 28/10, Δ%. Tần suất = hiển thị ÷ người tiếp cận (Meta); TikTok, AppLovin không trả Tần suất nên bỏ cột đó. cvr = Install ÷ Clicks, ipm = Install ÷ 1000 hiển thị, CPM tính theo VND/1000 hiển thị.

#### Meta

**Cấp camp** (camp M2, M3, M4, M5, M7 chỉ có 1 ad set → số ad set trùng số camp; chỉ M1 và M6 có nhiều ad set, xem bảng ad set bên dưới)

| Camp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 29/10 | 129.303 | 562 | 230.077 | 1,07% | 6 | 33,33% | 3,56 | 2 | 64.652 | 1,10 |
| | 28/10 | 106.574 | 448 | 237.888 | 0,45% | 2 | 0,00% | 0,00 | 0 | — | 1,12 |
| | Δ% | +21,3% | +25,4% | −3,3% | +139,1% | +200% | chưa có kỳ so sánh | chưa có kỳ so sánh | chưa có kỳ so sánh | chưa có kỳ so sánh | −1,8% |
| M2 | 29/10 | 141.937 | 677 | 209.656 | 1,77% | 12 | 25,00% | 4,43 | 3 | 47.312 | 1,02 |
| | 28/10 | 176.779 | 902 | 195.986 | 1,66% | 15 | 6,67% | 1,11 | 1 | 176.779 | 1,07 |
| | Δ% | −19,7% | −24,9% | +7,0% | +6,6% | −20,0% | +274,8% | +299,6% | +200% | −73,2% | −4,6% |
| M3 | 29/10 | 83.428 | 424 | 196.764 | 1,65% | 7 | 42,86% | 7,08 | 3 | 27.809 | 1,05 |
| | 28/10 | 94.544 | 545 | 173.475 | 1,28% | 7 | 28,57% | 3,67 | 2 | 47.272 | 1,03 |
| | Δ% | −11,8% | −22,2% | +13,4% | +28,5% | 0% | +50,0% | +92,8% | +50% | −41,2% | +2,2% |
| M4 | 29/10 | 373.773 | 1.839 | 203.248 | 2,07% | 38 | 36,84% | 7,61 | 14 | 26.698 | 1,11 |
| | 28/10 | 257.683 | 1.266 | 203.541 | 1,50% | 19 | 36,84% | 5,53 | 7 | 36.812 | 1,14 |
| | Δ% | +45,0% | +45,3% | −0,1% | +37,7% | +100% | 0% | +37,7% | +100% | −27,5% | −2,3% |
| M5 | 29/10 | 121.180 | 413 | 293.414 | 2,66% | 11 | 27,27% | 7,26 | 3 | 40.393 | 1,11 |
| | 28/10 | 103.353 | 404 | 255.824 | 1,98% | 8 | 25,00% | 4,95 | 2 | 51.676 | 1,09 |
| | Δ% | +17,2% | +2,2% | +14,7% | +34,5% | +37,5% | +9,1% | +46,7% | +50% | −21,8% | +1,7% |
| M6 | 29/10 | 343.778 | 1.592 | 215.941 | 1,44% | 23 | 13,04% | 1,88 | 3 | 114.593 | 1,08 |
| | 28/10 | 399.974 | 1.863 | 214.694 | 1,34% | 25 | 48,00% | 6,44 | 12 | 33.331 | 1,11 |
| | Δ% | −14,1% | −14,5% | +0,6% | +7,7% | −8,0% | −72,8% | −70,7% | −75,0% | +243,8% | −2,8% |
| M7 | 29/10 | 483.258 | 2.616 | 184.732 | 1,95% | 51 | 19,61% | 3,82 | 10 | 48.326 | 1,10 |
| | 28/10 | 378.850 | 2.106 | 179.891 | 2,85% | 60 | 16,67% | 4,75 | 10 | 37.885 | 1,08 |
| | Δ% | +27,6% | +24,2% | +2,7% | −31,6% | −15,0% | +17,6% | −19,5% | 0% | +27,6% | +1,9% |
| **Tổng Meta** | 29/10 | 1.676.657 | 8.123 | 206.409 | 1,82% | 148 | 25,68% | 4,68 | 38 | 44.123 | không cộng được |
| | 28/10 | 1.517.757 | 7.534 | 201.454 | 1,81% | 136 | 25,00% | 4,51 | 34 | 44.641 | không cộng được |
| | Δ% | +10,5% | +7,8% | +2,5% | +0,9% | +8,8% | +2,7% | +3,7% | +11,8% | −1,2% | — |

**Cấp ad set** (chỉ ad set của camp có hơn 1 ad set; ad set `ID_New` của M6 đang tắt, 0 chi cả hai ngày)

| Ad set | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 · Night ver | 29/10 | 105.305 | 471 | 223.577 | 1,06% | 5 | 40,00% | 4,25 | 2 | 52.652 | 1,08 |
| | 28/10 | 71.794 | 309 | 232.343 | 0,65% | 2 | 0,00% | 0,00 | 0 | — | 1,07 |
| | Δ% | +46,7% | +52,4% | −3,8% | +64,0% | +150% | chưa có kỳ so sánh | chưa có kỳ so sánh | chưa có kỳ so sánh | chưa có kỳ so sánh | +0,7% |
| M1 · Day ver | 29/10 | 23.998 | 91 | 263.714 | 1,10% | 1 | 0,00% | 0,00 | 0 | — | 1,11 |
| | 28/10 | 34.780 | 139 | 250.216 | 0,00% | 0 | chưa có (0 click) | 0,00 | 0 | — | 1,15 |
| | Δ% | −31,0% | −34,5% | +5,4% | chưa có kỳ so sánh | chưa có kỳ so sánh | chưa có kỳ so sánh | — | 0 → 0 | — | −3,4% |
| M6 · US_Color peek | 29/10 | 65.088 | 262 | 248.427 | 0,00% | 0 | chưa có (0 click) | 0,00 | 0 | — | 1,08 |
| | 28/10 | 50.645 | 233 | 217.361 | 0,86% | 2 | 0,00% | 0,00 | 0 | — | 1,08 |
| | Δ% | +28,5% | +12,4% | +14,3% | −100% | −100% | — | — | 0 → 0 | — | −0,1% |
| M6 · US_New | 29/10 | 162.743 | 766 | 212.458 | 1,44% | 11 | 9,09% | 1,31 | 1 | 162.743 | 1,07 |
| | 28/10 | 261.912 | 1.179 | 222.148 | 1,27% | 15 | 60,00% | 7,63 | 9 | 29.101 | 1,08 |
| | Δ% | −37,9% | −35,0% | −4,4% | +12,9% | −26,7% | −84,8% | −82,9% | −88,9% | +459,3% | −0,8% |
| M6 · Naomii | 29/10 | 115.947 | 564 | 205.580 | 2,13% | 12 | 16,67% | 3,55 | 2 | 57.974 | 1,05 |
| | 28/10 | 87.417 | 451 | 193.829 | 1,77% | 8 | 37,50% | 6,65 | 3 | 29.139 | 1,02 |
| | Δ% | +32,6% | +25,1% | +6,1% | +20,0% | +50,0% | −55,6% | −46,7% | −33,3% | +99,0% | +3,1% |

**Cấp ad** (cặp số = 29/10 · 28/10; chỉ liệt kê ad có chi ≥ 1.000 VND ở ít nhất một ngày; ad chi dưới 1.000 hoặc 0 hiển thị cả hai ngày nằm trong mục 2.2 / 2.3; "—" = không tính được vì 0 Install hoặc 0 hiển thị)

| Ad | Spend | Install | CPI | CTR | Thruplay |
|---|---|---|---|---|---|
| **M1 · Night ver** | | | | | |
| 1510_bear-beanbag-laptop | 95.672 · 47.841 | 2 · 0 | 47.836 · — | 1,16% · 0,46% | 13 · 7 |
| 1910_christmas-living-room | 7.637 · 22.313 | 0 · 0 | — · — | 0,00% · 1,19% | 0 · 1 |
| 1510_cat-bunny-tea | 1.996 · 1.640 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 0 |
| **M1 · Day ver** | | | | | |
| 1410_cat-sardine-can | 17.425 · 26.978 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 0 |
| 1910_bunny-bear-sofa | 2.885 · 6.903 | 0 · 0 | — · — | 0,00% · 0,00% | 1 · 1 |
| 1510_cat-sardine-can-2 | 3.169 · 0 | 0 · 0 | — · — | 6,25% (1 click) · — | 1 · 0 |
| **M2 · Cute animal_ Night ver** | | | | | |
| Gấu đắp chăn (hiện PAUSED) | 96.756 · 173.601 | 2 · 1 | 48.378 · 173.601 | 1,94% · 1,70% | 25 · 65 |
| Gấu | 45.035 · 3.178 | 1 · 0 | 45.035 · — | 1,41% · 0,00% | 6 · 0 |
| **M3 · Cute animal_ Day ver** | | | | | |
| Thỏ gấu_Brush | 83.038 · 93.418 | 3 · 2 | 27.679 · 46.709 | 1,66% · 1,30% | 18 · 27 |
| **M4 · Christmas** | | | | | |
| Gấu thỏ | 350.486 · 228.019 | 13 · 7 | 26.960 · 32.574 | 2,02% · 1,36% | 59 · 39 |
| Christmas_New | 21.146 · 28.339 | 1 · 0 | 21.146 · — | 2,88% · 2,52% | 3 · 4 |
| Gấu mèo | 2.141 · 1.325 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 0 |
| **M5 · IG Reel** | | | | | |
| Dots pattern | 99.619 · 4.787 | 1 · 0 | 99.619 · — | 2,90% · 0,00% | 20 · 0 |
| Forest escape ASMR | 16.233 · 6.624 | 0 · 0 | — · — | 1,89% · 0,00% | 0 · 0 |
| 5 brushes | 5.030 · 1.996 | 0 · 0 | — · — | 0,00% · 0,00% | 1 · 0 |
| Cat 2 | 298 · 83.813 | 2 · 2 | 149 · 41.906 | 0,00% · 2,30% | 0 · 30 |
| **M6 · US_Color peek** | | | | | |
| Color peek | 65.088 · 50.645 | 0 · 0 | — · — | 0,00% · 0,86% | 7 · 10 |
| **M6 · US_New** | | | | | |
| Christmas_New | 162.301 · 149.368 | 1 · 1 | 162.301 · 149.368 | 1,44% · 1,03% | 16 · 17 |
| Cat 2 | 0 · 24.902 | 0 · 6 | — · 4.150 | — · 2,61% | 0 · 11 |
| Cat | 120 · 77.639 | 0 · 2 | — · 38.820 | 0,00% · 1,44% | 0 · 2 |
| Brush | 322 · 9.552 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 2 |
| **M6 · Naomii** | | | | | |
| Thỏ xem phim | 82.075 · 53.359 | 2 · 2 | 41.038 · 26.680 | 2,00% · 1,78% | 24 · 17 |
| Chó 2 | 28.251 · 24.339 | 0 · 0 | — · — | 2,24% · 0,81% | 5 · 10 |
| Mèo đêm | 3.030 · 2.002 | 0 · 0 | — · — | 7,14% · 0,00% | 0 · 1 |
| Chó sofa | 1.426 · 289 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 0 |
| Naomi's Collection | 1.037 · 1.212 | 0 · 0 | — · — | 0,00% · 20,00% | 0 · 0 |
| **M7 · Naomii** | | | | | |
| Thỏ xem phim | 472.211 · 364.416 | 10 · 10 | 47.221 · 36.442 | 1,90% · 2,67% | 168 · 148 |
| Chó sofa | 8.661 · 10.735 | 0 · 0 | — · — | 6,25% · 10,81% | 3 · 4 |
| Mèo đêm | 1.540 · 947 | 0 · 0 | — · — | 0,00% · 0,00% | 0 · 0 |
| Naomi's Collection | 828 · 2.594 | 0 · 0 | — · — | 0,00% · 20,00% | 0 · 0 |

#### TikTok

Nguồn chỉ có cấp camp (không có ad set/ad). Install = conversion + skan_app_install (iOS đo SKAdNetwork, báo trễ, có thể được điều chỉnh tăng sau vài ngày). Chỉ liệt kê 3 camp đang bật; 5 camp đã tắt xem bảng ở mục 1 (chi 0 ngày 29/10, nhưng còn 7 Install báo trễ).

| Camp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 `…26/10` (…0290) | 29/10 | 203.482 | 3.999 | 50.883 | 0,55% | 22 | 36,36% | 2,00 | 8 | 25.435 |
| | 28/10 | 200.104 | 3.971 | 50.391 | 0,63% | 25 | 32,00% | 2,02 | 8 | 25.013 |
| | Δ% | +1,7% | +0,7% | +1,0% | −12,7% | −12,0% | +13,6% | −0,7% | 0% | +1,7% |
| T2 `…26/10` (…9969) | 29/10 | 200.490 | 2.155 | 93.035 | 0,97% | 21 | 23,81% | 2,32 | 5 | 40.098 |
| | 28/10 | 200.309 | 1.808 | 110.790 | 1,22% | 22 | 36,36% | 4,43 | 8 | 25.039 |
| | Δ% | +0,1% | +19,2% | −16,0% | −20,0% | −4,5% | −34,5% | −47,6% | −37,5% | +60,1% |
| T3 `…21/10` (…6529666) | 29/10 | 198.395 | 4.667 | 42.510 | 0,43% | 20 | 20,00% | 0,86 | 4 | 49.599 |
| | 28/10 | 199.501 | 3.073 | 64.921 | 0,59% | 18 | 72,22% | 4,23 | 13 | 15.346 |
| | Δ% | −0,6% | +51,9% | −34,5% | −26,8% | +11,1% | −72,3% | −79,7% | −69,2% | +223,2% |
| **Tổng TikTok (cả 8 camp)** | 29/10 | 602.367 | 10.821 | 55.666 | 0,58% | 63 | 38,10% | 2,22 | 24 | 25.099 |
| | 28/10 | 634.759 | 8.880 | 71.479 | 0,87% | 77 | 49,35% | 4,28 | 38 | 16.704 |
| | Δ% | −5,1% | +21,9% | −22,1% | −32,9% | −18,2% | −22,8% | −48,2% | −36,8% | +50,3% |
| Tổng TikTok · last7 (TB 7 ngày) | last7 | 9.701.110 (TB 1.385.873/ngày) | 99.375 | 97.619 | 1,65% | 1.639 | 19,34% | 3,19 | 317 | 30.603 |

#### AppLovin

Nguồn chỉ có cấp camp. Chi tiêu gốc USD, **đã quy đổi VND** theo tỷ giá 1 USD = 25.792,39 VND (2026-10-30 · open-er-api), một tỷ giá cho cả ngày báo cáo, ngày trước và 7 ngày → Δ% không bị tỷ giá làm lệch. Ngày tính theo UTC. A4 chi 0 cả hai ngày (chỉ 1 hiển thị ngày 28/10) nên không có dòng.

| Camp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 (c652f754…) | 29/10 | 537.255 | 348 | 1.543.674 | 89,37% | 311 | 2,25% | 20,12 | 7 | 76.861 |
| | 28/10 | 401.330 | 349 | 1.149.825 | 90,26% | 315 | 2,54% | 22,92 | 8 | 50.037 |
| | Δ% | +33,9% | −0,3% | +34,3% | −1,0% | −1,3% | −11,4% | −12,2% | −12,5% | +53,6% |
| A2 (58981e8c…) | 29/10 | 486.702 | 453 | 1.074.769 | 89,18% | 404 | 1,73% | 15,45 | 7 | 69.639 |
| | 28/10 | 470.711 | 295 | 1.596.033 | 90,85% | 268 | 2,24% | 20,34 | 6 | 78.409 |
| | Δ% | +3,4% | +53,6% | −32,7% | −1,8% | +50,7% | −22,8% | −24,0% | +16,7% | −11,2% |
| A3 (1dad864c…) | 29/10 | 422.737 | 389 | 1.086.633 | 91,77% | 357 | 1,40% | 12,85 | 5 | 84.599 |
| | 28/10 | 390.497 | 325 | 1.201.667 | 90,46% | 294 | 2,38% | 21,54 | 7 | 55.712 |
| | Δ% | +8,3% | +19,7% | −9,6% | +1,4% | +21,4% | −41,2% | −40,3% | −28,6% | +51,8% |
| **Tổng AppLovin** | 29/10 | 1.446.694 | 1.190 | 1.215.709 | 90,08% | 1.072 | 1,77% | 15,97 | 19 | 76.142 |
| | 28/10 | 1.262.538 | 970 | 1.301.586 | 90,41% | 877 | 2,39% | 21,65 | 21 | 60.121 |
| | Δ% | +14,6% | +22,7% | −6,6% | −0,4% | +22,2% | −26,0% | −26,2% | −9,5% | +26,7% |
| Tổng AppLovin · last7 | last7 | 10.442.822 (TB 1.491.832/ngày) | 7.852 | 1.329.957 | 89,96% | 7.064 | 2,08% | 18,72 | 147 | 71.040 |

### 2.2 Vấn đề

**Chỉ số có vấn đề: CPI tổng 3 network +25,3% (36.721 → 45.997).** Đã kiểm: Spend +310.664 VND (Meta +158.900, AppLovin +184.156, TikTok −32.392) trong khi Install giảm 12 (Meta +4, TikTok −14, AppLovin −2). Tức tiền chi nhiều hơn nhưng phần tăng nằm ở AppLovin — network có CPI cao nhất — còn Install mất đi nằm ở TikTok. Đây là mô tả số, chưa chứng minh nhân quả giữa hai việc.

**Network kéo / giữ chung cuộc hôm nay:**
- **Giữ:** Meta — CPI −1,2%, Install +4. Nhưng đã trộn hai chiều ngược nhau (xem dưới).
- **Kéo xấu nhất:** TikTok — 14 Install mất đi, CPI +50,3%.
- **Kéo xấu thứ hai:** AppLovin — CPI +26,7%, chiếm 38,8% Spend nhưng chỉ 23,5% Install (Meta: 45,0% Spend / 46,9% Install; TikTok: 16,2% / 29,6%). AppLovin có CPI cao gấp 1,73 lần Meta (76.142 vs 44.123) và 3,03 lần TikTok (25.099) trong ngày. Đây là so sánh số thô giữa các network, **không phải so với mốc baseline** (mốc chỉ có cho Meta); cách đo Install mỗi nguồn khác nhau (TikTok: SKAdNetwork, báo trễ).

**Meta — tách CPI = CPM ÷ ipm, ipm ≈ CTR × cvr × 10** (tổng Meta: CPM +2,5%, ipm +3,7% = CTR +0,9% × cvr +2,7% → CPI −1,2%; thay đổi nhỏ). Bên dưới là 2 chiều ngược nhau:
- **Camp cải thiện:** M4 (14 Install, CPI −27,5%): CPM −0,1%, cvr 36,84% giữ nguyên, **toàn bộ do CTR +37,7%** (1,50% → 2,07%). M3 (CPI −41,2%): cvr +50,0% và CTR +28,5% bù CPM +13,4% (n=3, n nhỏ). M2 (CPI −73,2%): cvr 6,67% → 25,00% (1 → 3 Install, n nhỏ). M5 (CPI −21,8%): CTR +34,5% bù CPM +14,7%; 2 trong 3 Install ghi cho ad Cat 2 chỉ có 2 hiển thị và chi 298 VND hôm nay (hôm trước chi 83.813) → Install ghi theo lượt tiếp cận của ngày trước, không phải của hôm nay.
- **Camp xấu đi:** M6 (CPI +243,8%): CPM +0,6%, CTR +7,7%, **cvr 48,00% → 13,04% (−72,8%)** → ipm −70,7%. Lưu ý ngày 28/10 của M6 có 12 Install, trong đó ad Cat 2 ghi 6 Install trên 3 click (cvr 200%): Install nhiều hơn click cùng ngày tức được ghi từ lượt tiếp cận/click của ngày trước. Loại 6 Install này thì CPI 28/10 = 399.974 ÷ 6 = 66.662 và CPI hôm nay xấu hơn +71,9% (không còn +243,8%) — vẫn xấu hơn nhưng đỡ nặng. M7 (CPI +27,6%): CTR −31,6%, cvr +17,6% bù một phần, CPM +2,7%. So với trung bình cộng dồn của chính camp (không phải hôm trước): CPM −4,9%, CTR −5,8%, cvr −21,3%, ipm −25,8%, CPI +28,3% (48.326 vs 37.669) → hôm trước (CTR 2,85%) là ngày cao bất thường; hôm nay yếu chủ yếu ở cvr, CPM không phải nguyên nhân.
- **Loại M6 thì Meta tốt hơn nhiều:** CPI Meta 29/10 ngoài M6 = 1.332.879 ÷ 35 = 38.082 so với 1.117.783 ÷ 22 = 50.808 hôm trước (−25,0%). M6 là camp duy nhất kéo Meta về mức đi ngang (chi 343.778, chỉ 3 Install). Trong M6: ad set US_New (162.743 VND, 1 Install, CPI +459,3%) là chỗ tệ nhất — ad Christmas_New chiếm 99,7% chi ad set (hôm trước 57,0%), trong khi ad Cat 2 (cộng dồn 31 Install, CPI 31.085) tụt từ 24.902 xuống 0 hiển thị và ad Cat từ 77.639 xuống 120 VND. Phân phối chuyển từ ad hiệu quả sang ad kém hiệu quả (Christmas_New: cộng dồn 2 Install / 338.913 VND = CPI 169.456, ipm 1,27).
- **Mốc baseline Meta (CPI 41.834, n=411):** CPI cộng dồn M4 = 81% (33.934, n=27), M6 = 81% (33.998, n=128), M7 = 90,0% (37.669, n=707, vượt ngưỡng 90% 0,04 điểm). **Lưu ý M6: CPI 33.998 gồm ad set `ID_New` đã tắt (thị trường Indonesia, cộng dồn 45 Install, CPI 6.325, chỉ chiếm 6,5% chi nhưng 35% Install).** Riêng US: 4.067.153 ÷ 83 = **49.002 = 117% mốc**. Mốc 41.834 cũng chứa camp M6 (36.332, n=119) nên nhiều khả năng bị kéo thấp bởi ID_New; file không tách Install của ID_New trong cửa sổ 14 ngày → không tính được mốc "chỉ US". M1 = 324% (n=2), M2 = 193% (n=8), M3 = 117% (n=7), M5 = 151% (n=6).
- **M1 (camp Claude, ngày thứ 3, n=2 Install) — chưa đủ mẫu, không kết luận mạnh.** CPI ngày 64.652 (n=2) so với CPI trung bình Meta cùng ngày 44.123: +46,5% = CPM cao hơn 11,5% (230.077 vs 206.409) × ipm thấp hơn 23,9% (3,56 vs 4,68). CTR 0,45% → 1,07% và có Install đầu tiên (hôm trước 0). Ad set Night ver chiếm 81,4% chi camp, riêng ad 1510_bear-beanbag-laptop chiếm 74,0% (2 Install, CPI ngày 47.836). Ad set Day ver (cộng dồn 72.103 VND, 287 hiển thị, 1 click, 0 Install) chưa có tín hiệu; 3 ad cat-sardine-can cộng dồn 204 hiển thị, 1 click.

**Kiểm lại từng cờ trong `flags`** (17 cờ: 3 P1, 14 P2):

| Cờ | Kết quả kiểm | Nguyên nhân (kèm số) |
|---|---|---|
| P1 — M1 CPI cộng dồn 324% mốc | Đúng (135.470 ÷ 41.834 = 3,24) nhưng n=2 | 270.939 VND chi cho 2 Install; mẫu quá nhỏ, chưa phải kết luận về chất lượng camp |
| P1 — M2 CPI cộng dồn 193% | Đúng (80.620, n=8) | Ad Gấu đắp chăn (hiện PAUSED) chiếm 80,2% chi cộng dồn (517.281) với CPI 73.897 (n=7); ad Cá mèo chi 37.870 chưa ra Install |
| P1 — M5 CPI cộng dồn 151% | Đúng (63.116, n=6) | Ad Brush (57.661, 0 Install), Cat 2 chỉ 4 Install CPI 33.407; hôm nay 82,2% chi dồn vào ad Dots pattern mới (1 Install, CPI 99.619) |
| P2 — M1 chi vượt ngân sách (129.303 / 100.000) | Đúng: 129,3%; hôm trước cũng vượt (106.574 = 106,6%) | Vượt 2 ngày liền. Tính lại: M5 chi 121,2% ngân sách (121.180 / 100.000) và M7 120,8% (483.258 / 400.000) cũng vượt nhưng cờ chỉ gắn cho camp Claude |
| P2 — ad 0 hiển thị (13 cờ) | Đúng: ad vẫn bật nhưng 0 hiển thị ngày 29/10 | Tách nhóm: **(a) ad đã chi mà cộng dồn 0 Install** — Brush (M5, 57.661), Cối xay gió (M6 Naomii, 45.953), Cá mèo_Before After (M3, 23.549), Gấu xanh (M7, 59.170), Winter Camping (M5, 3.683), Timelapse (M6 US_New, 3.951), Pink house 2 (M6, 103), 1510_cat-sardine-can (M1, 173 VND, 1 hiển thị cả đời), Gấu xanh (M6 Naomii, 0 chi cả đời). **(b) ad từng hiệu quả bị Meta bỏ đói** — Cat 2 (M6 US_New, 31 Install, CPI 31.085). **(c) ad mới 1 Install, chưa đủ mẫu** — Color peek (M5, 49.437), Pink house 2 (M7, 26.320), Thỏ ngủ (M7, 212.297). Cơ chế: trong mỗi ad set, 1 ad nhận ≥ 82% chi (M1 Night 90,9%, M3 99,5%, M4 93,8%, M5 82,2%, M6 US_New 99,7%, M7 97,7%) |

**So với last7 của chính camp (TikTok, AppLovin):**
- **TikTok — CPI = CPM ÷ ipm:** tổng TikTok CPM −22,1% (giúp giảm CPI) nhưng **ipm −48,2%** (4,28 → 2,22) kéo tăng; ipm = CTR (−32,9%) × cvr (−22,8%) → CPI +50,3%. Install mất 14: T3 −9 (CPI 15.346 → 49.599; cvr 72,22% → 20,00%), T2 −3 (cvr 36,36% → 23,81%), 3 camp đã tắt −2 ròng. So với last7: T3 CPI 49.599 vs 26.548 (+86,8%, ipm 0,86 vs 2,68, CPM 42.510 vs 71.197) → hôm nay T3 mua hiển thị rẻ hơn 40,3% nhưng chuyển đổi kém hơn hẳn; T2 40.098 vs 44.527 (−9,9%, trong biên last7); T1 25.435 vs 32.154 (−20,9%, ổn định cả so ngày trước +1,7%). **Camp ngày 29/10 chi 0 nhưng còn Install (SKAN báo trễ):** `US_22/10` (1), `US_20/10` (2), `US_12/10` (4) = 7 Install gắn với camp đã tắt; chỉ tính 3 camp đang bật thì 17 Install, CPI = 602.367 ÷ 17 = 35.433 (cao hơn CPI last7 của 3 camp đang bật, 31.379, là 12,9%). Install TikTok có thể được điều chỉnh tăng sau vài ngày nên Δ% hôm nay có khả năng đang bị thổi phồng theo chiều xấu — ngày 28/10 đã qua thêm 1 ngày điều chỉnh, ngày 29/10 thì chưa. Chi ngày 29/10 = 43% mức TB/ngày của 7 ngày (602.367 vs 1.385.873): TikTok đã giảm quy mô mạnh (5 camp đã tắt). Camp AU và CA đã tắt có CPI last7 94.310 và 77.054, gấp 3,9 và 3,2 lần camp US 12/10 (24.052) cùng kỳ; CTR last7 29,4% và 14,4% — bất thường so với 0,4–1,3% của các camp US.
- **AppLovin — CPI = CPM ÷ ipm:** tổng CPM −6,6% nhưng ipm −26,2% (21,65 → 15,97); CTR ≈ 90% ở cả 4 camp mọi ngày (−0,4%) nên không phản ánh chất lượng creative, **cvr 2,39% → 1,77% (−26,0%) mới là yếu tố kéo CPI +26,7%**. Tách theo camp: A1 CPI +53,6% — hiển thị phẳng (348 vs 349) mà Spend +33,9% → **CPM +34,3% (1.149.825 → 1.543.674)**, cvr −11,4%; so last7 của chính A1 (55.196) = +39,3%. A3 CPI +51,8% do **cvr 2,38% → 1,40% (−41,2%)**, CPM −9,6%; nhưng so last7 của chính A3 (88.210) hôm nay −4,1%, tức ngày 28/10 (55.712) là ngày tốt bất thường chứ không phải hôm nay xấu bất thường. A2 CPI −11,2% do CPM −32,7% bù cvr −22,8%; so last7 (75.056) −7,2%. Tổng AppLovin hôm nay 76.142 vs last7 71.040 (+7,2%). Doanh thu AppLovin ghi nhận 7 ngày (`sales_vnd_7d`) 309.509 VND vs chi 10.442.822 VND = 3,0% (chỉ tham khảo, số của AppLovin, chưa đối chiếu với doanh thu App Store Connect). A4 chi 0 cả hai ngày (last7 chi 1.687.596, 22 Install, CPI 76.603, doanh thu ghi nhận 0): camp đã ngừng phân phối trước ngày 28/10. Nguyên nhân CPM A1 tăng không tách được từ file: thiếu trường giá thầu và ngân sách theo camp từ AppLovin.

### 2.3 Đề xuất hướng tối ưu tiếp theo

Mọi đề xuất **không tự thực thi, chờ người duyệt**. Tăng ngân sách chỉ khi CPI cộng dồn ≤ 90% mốc (≤ 37.651) **và** chi đủ ngân sách; mỗi bước +20%, không vượt trần 1.000.000 VND/ngày. Mốc và trần chỉ có cho Meta; TikTok, AppLovin không đề xuất tăng ngân sách vì chưa có mốc CPI kiểm chứng.

**(a) Campaign (ngân sách, ad set, phân phối)**

| # | Network / camp | Đề xuất | Priority | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|---|
| 1 | Meta · M6 | Không tăng ngân sách; đánh giá camp theo CPI riêng US (49.002, n=83) thay vì 33.998 | P1 | CPI cộng dồn 81% mốc đang bị ad set ID_New (đã tắt) làm đẹp, riêng US là 117% mốc | CPI US cộng dồn ≤ 41.834 trong 7 ngày tới |
| 2 | Meta · M4 (Christmas) | Tăng 20% ngân sách ad set Christmas — **chỉ khi xác nhận ngân sách ad set đang bị chi hết** | P2 | CPI cộng dồn 81% mốc (33.934, n=27) và ngày 29/10 là 26.698 (n=14); nhưng ngân sách cấp ad set không có trong file (thiếu trường `daily_budget` cấp ad set từ Meta Ads) nên chưa kiểm được điều kiện "chi đủ" | Install/ngày ≥ 14 giữ CPI ≤ 37.651; mức mới = ngân sách hiện tại × 1,2, không vượt 1.000.000 |
| 3 | Meta · M7 (anhdm 22/9) | Giữ ngân sách hiện tại, không tăng | P2 | CPI cộng dồn 90,04% mốc (vượt ngưỡng 90% 0,04 điểm), chi 121% ngân sách ngày, ipm hôm nay thấp hơn cộng dồn 25,8% | CPI cộng dồn ≤ 37.651 mới xét tăng |
| 4 | Meta · M1 (Claude) | Giữ camp; tắt ad set Day ver nếu chi cộng dồn vượt 125.000 VND (≈ 3 × mốc) mà vẫn 0 Install | P2 | Day ver cộng dồn 72.103 VND, 0 Install, 1 click/287 hiển thị nhưng n còn nhỏ | Dồn chi về Night ver; CPI camp ngày ≤ 52.000 |
| 5 | Meta · M5 (IG Reel) | Không tăng ngân sách; xét lại khi có ≥ 10 Install cộng dồn | P2 | CPI cộng dồn 151% mốc (n=6) và chi 121% ngân sách | CPI cộng dồn về ≤ 41.834 |
| 6 | Meta · M2, M3 | Giữ ngân sách hiện tại | P3 | M3 CPI cộng dồn 117% mốc (n=7), chi chỉ 83,4% ngân sách; M2 193% (n=8) — cả hai chưa đủ mẫu | Theo dõi tới ≥ 15 Install mỗi camp |
| 7 | Meta · ID_New (trong M6) | Chuyển cho Leader quyết định có bật lại thử ngân sách nhỏ hay không | P3 | Ad set đang tắt nhưng CPI cộng dồn 6.325 (n=45) — ngoài phạm vi thị trường US của báo cáo này nên không tự đề xuất bật | Cần mốc CPI riêng thị trường ID trước khi quyết |
| 8 | AppLovin · A3 | Giảm 20% ngân sách camp A3 | P1 | CPI last7 88.210 (n=32), cao nhất trong 3 camp đang chạy và cvr hôm nay chỉ 1,40% | CPI AppLovin tổng ≤ 71.040 (last7) |
| 9 | AppLovin · A1 | Giữ, kiểm lại 31/10 | P2 | CPM +34,3% với hiển thị phẳng nên giá hiển thị tăng, nhưng 1 ngày chưa đủ để kết luận xu hướng | CPM A1 ≤ 1.300.000 (≈ last7 1.291.167) |
| 10 | AppLovin · A4 | Giữ tắt | P3 | Last7 CPI 76.603 và doanh thu ghi nhận 0 | — |
| 11 | TikTok · T3 (21/10) | Giữ, kiểm lại sau 48 giờ khi SKAN điều chỉnh; giảm 20% ngân sách nếu CPI 29–30/10 gộp > 39.800 (1,5 × last7 26.548) | P2 | CPI ngày 49.599 (n=4) gấp 1,87 lần last7 nhưng Install SKAN báo trễ nên con số hôm nay chưa chốt | CPI camp ≤ 39.800 |
| 12 | TikTok · T1, T2 | Giữ nguyên | P3 | T1 CPI 25.435 (−20,9% vs last7); T2 40.098 (−9,9% vs last7), cả hai trong biên last7 | Giữ CPI ≤ last7 |
| 13 | TikTok · AU, CA (đã tắt) | Giữ tắt | P3 | CPI last7 gấp 3,2–3,9 lần camp US 12/10 | — |
| 14 | Liên network | Chưa đề xuất chuyển ngân sách sang TikTok dù CPI 25.099 thấp nhất | P3 | Chưa có mốc CPI kiểm chứng cho TikTok; Install TikTok báo trễ, có thể điều chỉnh tăng | Leader chốt mốc TikTok trước khi xét |

**(b) Creative asset (giữ / tắt / đổi / thêm concept, hook, chữ)** — chỉ Meta có dữ liệu cấp ad. **TikTok và AppLovin: nguồn không kèm ad/creative nên chưa có cơ sở đề xuất creative** (thiếu trường báo cáo cấp ad từ TikTok Ads và AppLovin).

| # | Đề xuất | Priority | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| 1 | **Tắt** ad Christmas_New trong ad set US_New (M6) | P1 | Chiếm 99,7% chi ad set, cộng dồn 2 Install / 338.913 VND (CPI 169.456, ipm 1,27); cùng tên ở M4 cộng dồn 2 Install / 134.897 (CPI 67.448) → gộp 4 Install / 473.810 = 118.453 (giả định hai ad cùng concept vì trùng tên) | CPI ad set US_New ≤ 56.322 (cộng dồn hiện tại) rồi về mốc 41.834 |
| 2 | **Giữ** Gấu thỏ (M4); **thêm** 2–3 biến thể hook/chữ cùng concept gấu–thỏ | P2 | Cộng dồn 25 Install, CPI 30.980 (74% mốc), hôm nay 13 Install CPI 26.960 | Giữ CPI ≤ 37.651 khi có thêm biến thể |
| 3 | **Giữ** Thỏ xem phim (M6 Naomii và M7); soi đường cong giữ chân để thử hook mới | P2 | Gộp 635 Install (M7 617 + M6 18), CPI 37.455 và 33.538; hôm nay M7 ipm thấp hơn cộng dồn 25,8%; file không có nội dung hook/chữ nên chưa nêu được lý do cụ thể | ipm M7 về ≥ 5,0 (cộng dồn 5,15) |
| 4 | **Tách ad Cat 2 (M6 US_New) sang ad set riêng** hoặc nhân bản để buộc phân phối | P2 | Cộng dồn 31 Install, CPI 31.085 nhưng 0 hiển thị hôm nay vì Meta dồn chi cho Christmas_New | Cat 2 nhận ≥ 20% chi ad set, CPI ≤ 41.834 |
| 5 | **Đổi** hook 3 ad cat-sardine-can (M1 Day ver) | P2 | Cộng dồn 204 hiển thị, 1 click, 0 Install (n nhỏ — chưa đủ mẫu, nhưng CTR 0,49% thấp hơn Night ver 0,91%) | CTR Day ver ≥ 0,9% |
| 6 | **Thêm** concept mới theo hướng 1510_bear-beanbag-laptop (M1) | P3 | Ad duy nhất của M1 có Install (2, cvr 40%, n nhỏ) | ≥ 3 Install cộng dồn ở M1 không phụ thuộc 1 ad |
| 7 | **Theo dõi** Dots pattern (M5), quyết khi có ≥ 3 Install hoặc chi cộng dồn vượt ~250.000 VND (6 × mốc) mà không thêm Install | P2 | Nhận 82,2% chi hôm nay với 1 Install; Cat 2 trước đó đạt 4 Install, CPI 33.407 | CPI M5 về ≤ 41.834 |
| 8 | **Dọn** nhóm ad 0 hiển thị đã chi mà cộng dồn 0 Install (nhóm (a) ở bảng cờ): Brush (M5), Cối xay gió, Cá mèo_Before After, Gấu xanh (M7), Timelapse, Pink house 2 (M6), Winter Camping | P3 | Cộng dồn 0 Install dù đã chi (tổng ~194.000 VND cho 7 ad kể trên); Cat 2 (M6 US_New) xem đề xuất 4, nhóm (c) chờ thêm mẫu | Ít ad nhiễu; chi cộng dồn không đổi |

Lưu ý khi đọc thruplay: Thruplay/hiển thị của 6 ad chính là Gấu thỏ 3,4%, bear-beanbag 3,0%, Thỏ gấu_Brush 4,3%, Dots pattern 5,8%, Thỏ xem phim M6 6,0%, M7 6,5% — ad CPI tốt nhất (Gấu thỏ) lại có Thruplay thấp nhất nhóm; n=6 ad, tương quan chưa rõ → chưa dùng Thruplay làm tiêu chí giữ/tắt.

---

## 3. Tổng kết

- **Hôm nay xấu hơn hôm trước:** CPI chung 45.997 (+25,3%), Install 81 (−12,9%) dù Spend +9,1% — **Meta** giữ nhịp (CPI 44.123, −1,2%; Install +4); **TikTok** xấu (CPI +50,3%, Install 38 → 24); **AppLovin** xấu (CPI +26,7%, 19 Install).
- **Vấn đề lớn nhất:** TikTok mất 14 Install do ipm −48,2% (T3 một mình −9; Install SKAN báo trễ nên số hôm nay có thể tăng sau điều chỉnh) và AppLovin chi 38,8% Spend chỉ ra 23,5% Install (cvr −26,0%).
- **Meta:** M4 tốt nhất (14 Install, CPI 26.698, toàn bộ nhờ CTR +37,7%); M6 kéo xấu — CPI +243,8% và CPI US thật 117% mốc (CPI 81% bị ad set ID_New làm đẹp); camp Claude M1 chưa đủ mẫu (n=2).
- **Việc cần duyệt hôm nay:** P1 — tắt ad Christmas_New (M6), giảm 20% ngân sách A3 (AppLovin), không tăng ngân sách M6; P2 — xác nhận ngân sách ad set M4 để xét +20%, theo dõi T3 (TikTok).

---

**Note**
- **Nguồn:** `camp_data_2026-10-29.json` (Meta, account `act_2284374015311688`, camp → ad set → ad, các khối day/prev/lifetime, baseline 2026-10-16..2026-10-29, `flags`, `scale_ceiling_vnd` = 1.000.000) và `net_data_2026-10-29.json` (TikTok advertiser 7491946626748170248, AppLovin; day/prev/last7 từ 2026-10-23). Không gọi lại API, không chạy script kéo dữ liệu. Cả hai network đều lấy được số hôm nay, không network nào có lỗi → tổng 3 network đủ, không thiếu network nào.
- **AppLovin:** chi tiêu gốc USD, là **số quy đổi** theo tỷ giá hiện nay 1 USD = 25.792,39 VND (nguồn open-er-api, ngày 2026-10-30), không phải tỷ giá từng ngày; mọi kỳ dùng chung một tỷ giá nên Δ% không bị tỷ giá làm lệch nhưng giá trị VND tuyệt đối có thể khác số kế toán. Ngày theo UTC; Meta và TikTok theo múi giờ tài khoản (file không ghi) → ranh giới ngày giữa network có thể lệch vài giờ.
- **TikTok:** Install iOS đo SKAdNetwork (conversion + skan_app_install), báo trễ và có thể được điều chỉnh tăng sau vài ngày; Install của ngày 28–29/10 chưa chốt. Install của camp đã tắt vẫn tính vào tổng TikTok (đã khớp `total_vnd_ex_meta`).
- **Meta:** Install ghi theo ngày xảy ra sự kiện, không phải ngày hiển thị → ad có Install trong ngày mà chi ≈ 0 (Cat 2 ở M5 và M6) là Install từ lượt tiếp cận trước đó; CPI cấp ad theo ngày nhiễu, ưu tiên đọc CPI cộng dồn. Mốc baseline 41.834 chứa camp M6 (có ad set ID_New) và camp M4 chính nó; không tách được. Camp M2, M4, M6 có `daily_budget` = 0 trong file (ngân sách đặt ở cấp ad set, số này không có) nên không kiểm được "chi đủ ngân sách" cho 3 camp này.
- **Lượt cài ít:** nhiều Δ% Meta cấp camp/ad set dựa trên 1–3 Install (M1, M2, M3, M5, M6) — đọc là hướng, chưa phải xu hướng. Camp Claude M1 ngày thứ 3, 2 Install.
- **Hạn chế khác:** TikTok và AppLovin không có Tần suất, ad set, ad; nguyên nhân CPM A1 tăng không tách được (thiếu giá thầu / ngân sách theo camp từ AppLovin). Không chạy The Evil, không phản biện ngoài.
