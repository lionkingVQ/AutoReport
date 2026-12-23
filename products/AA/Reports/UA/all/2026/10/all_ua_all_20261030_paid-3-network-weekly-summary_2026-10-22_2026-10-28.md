# [BÁO CÁO PAID ADS] — Tổng hợp Meta · TikTok · AppLovin kèm Re và User, 22/10–28/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-30
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (dựng theo khung báo cáo Paid Ads hằng ngày: Tổng quan → Chi tiết → Tổng kết; chưa qua The Evil)
**Period so sánh:** PoP — 22/10–28/10 (Thứ 5–Thứ 4) so với 15/10–21/10 (Thứ 5–Thứ 4), mỗi kỳ 7 ngày đủ | YoY: không có
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` và `paid_ads_AA_tiktok_cleaned.csv` (kéo lại 15–28/10 ngày 30/10, độ phủ OK, lệch chi tiêu 0%) · `.../AppLovin/applovin_campaign_daily_usd_AA.csv` (15–28/10, USD quy VND theo tỷ giá ngày) · `Business Metrics/ASC Sales/sales/AA_asc_sales_2026-10.csv` (App Store Connect, đến 28/10) · `Business Metrics/Play Sales/PlayGCS_Sales_2026-10.csv` (Google Play) · GA4 BigQuery `first_open` theo ngày, truy vấn 30/10: `products/AA/scratchpad/weekly-2228/ga4_fo_country.csv`, `ga4_fo_source.csv` · `Raw Data/FX/usdvnd_daily.csv` + tỷ giá ngày currency-api
**Scope:** Chỉ campaign mục tiêu cài đặt (`type = install`), toàn bộ campaign của Artasy trên 3 network (không giới hạn người tạo, không giới hạn thị trường). Tiền VND. Install của Meta, TikTok, AppLovin là số kênh tự báo (TikTok iOS = conversion + SKAN). Business Metrics (Power BI) chưa có số cho hai kỳ này nên Re và User **dựng lại từ nguồn gốc** theo công thức cột Business Metrics. Cả hai kỳ đủ 7 ngày ở mọi nguồn.

## 0. Chốt (TL;DR — đọc 30 giây)

- **Tình hình:** chi tiêu 3 network +87,2%, Install +37,2%, CPI gộp +36,4% (31.587 → 43.083 VND); Re +1,6%; User tổng +1,2%.
- **Nguyên nhân chính:** Meta ID về 0 (162 Install, CPI 4.562 VND kỳ trước) kéo Install Meta −15,2% dù chi +47,6%; TikTok AU/CA mới chạy kém (CPI 87.044 VND); riêng US CPI chỉ −4,0%.
- **Cần quyết:** giảm/dừng TikTok AU + CA (16,2% chi TikTok, 19 Install); xác nhận lý do chi TikTok sụt từ 27/10 (1,9 → 0,6–0,9 triệu/ngày).
- **Rủi ro lớn nhất:** chi tăng 87,2% nhưng Re iOS giảm 2,7%, doanh thu mỗi đơn iOS giảm 8,8%; Meta Test creative US CPI +43,4%.

## Giới hạn dữ liệu cần đọc trước

1. **Google Ads (UAC) không có chi tiêu trong báo cáo này**: máy này thiếu chìa Google Ads (`config/google-ads-credentials.json`). UAC chỉ xuất hiện ở **User Ads** qua user mới GA4 nguồn `google / cpc`. Mục 2.2 kiểm riêng UAC.
2. **Re là số dựng lại**, chưa đối chiếu Business Metrics cho kỳ này (kỳ đối chiếu gần nhất, tháng 09/2026, lệch khoảng 0,3%). Re = tiền nhận của nhà phát triển: App Store `Developer Proceeds` (IAY/IA1) + Google Play `Item Price` × 0,85, quy VND theo tỷ giá ngày.
3. **Google Play không có đơn các ngày 18/10, 19/10 và 27/10** (có thể là 0 đơn hoặc bản ghi chưa về, chưa kiểm được trong file này); Android chỉ 8 và 19 đơn nên Δ% Android chỉ để theo dõi.
4. **User Ads** = Install tự báo của Meta + TikTok + AppLovin + user mới GA4 `google / cpc`; **User Organic** = User tổng − User Ads (phần dư, không đo trực tiếp). Install TikTok iOS đo bằng SKAdNetwork báo trễ, các ngày gần nhất có thể còn được điều chỉnh tăng.

---

## 1. Tổng quan

**Chi tiêu 3 network tăng 87,2% (17,06 → 31,92 triệu VND), Install tăng 37,2% (540 → 741), CPI gộp tăng 36,4% (31.587 → 43.083 VND).** Phần lớn CPI tăng do cơ cấu thị trường: riêng **US, CPI cả 3 network chỉ giảm 4,0%** (44.193 → 42.435 VND, 343 → 683 Install). Chi ngoài US chiếm 9,2% tổng chi nhưng chỉ mang 58 Install (CPI 50.716 VND), so với 197 Install (CPI 9.637 VND) kỳ trước khi còn Meta ID và AppLovin GB/IE/AU/CA.

### Tổng 3 network (VND)

| Network | Spend 15–21/10 | Spend 22–28/10 | Δ% Spend | Tỷ trọng Spend (22–28) | Install 15–21 | Install 22–28 | Δ% Install | CPI 15–21 | CPI 22–28 | Δ% CPI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tổng 3 network** | 17.056.866 | 31.924.844 | +87,2% | 100% | 540 | 741 | +37,2% | 31.587 | 43.083 | +36,4% |
| Meta | 7.539.869 | 11.132.505 | +47,6% | 34,9% | 309 | 262 | −15,2% | 24.401 | 42.490 | +74,1% |
| TikTok | 3.873.970 | 10.195.790 | +163,2% | 31,9% | 156 | 336 | +115,4% | 24.833 | 30.345 | +22,2% |
| AppLovin | 5.643.027 | 10.596.549 | +87,8% | 33,2% | 75 | 143 | +90,7% | 75.240 | 74.102 | −1,5% |

Tỷ trọng Spend kỳ trước: Meta 44,2%, TikTok 22,7%, AppLovin 33,1%.

### Doanh thu và User

| Chỉ số | 15–21/10 | 22–28/10 | Thay đổi |
|---|---:|---:|---:|
| Revenue (Re, VND) | 54.082.001 | 54.966.747 | +1,6% |
| — Re iOS (VND) | 51.985.060 | 50.567.760 | −2,7% |
| — Re Android (VND) | 2.096.942 | 4.398.987 | +109,8% |
| Số đơn iOS | 151 | 161 | +6,6% |
| Số đơn Android | 8 | 19 | +137,5% |
| Doanh thu mỗi đơn iOS (VND) | 344.272 | 314.085 | −8,8% |
| Tổng user (cài mới, GA4) | 4.354 | 4.408 | +1,2% |
| — iOS | 2.697 | 2.904 | +7,7% |
| — Android | 1.657 | 1.504 | −9,2% |
| — User Ads | 1.229 | 1.265 | +2,9% |
| — — Meta + TikTok + AppLovin | 540 | 741 | +37,2% |
| — — UAC (GA4 `google / cpc`) | 689 | 524 | −23,9% |
| — User Organic | 3.125 | 3.143 | +0,6% |

- **Re gần như đi ngang (+1,6%) trong khi chi tăng 87,2%.** iOS giảm 2,7% dù số đơn tăng 6,6%, do doanh thu mỗi đơn giảm 8,8%; Android tăng 109,8% nhưng chỉ 19 đơn so với 8 đơn (n nhỏ).
- **User tổng gần như phẳng (+1,2%)**: Install của 3 network tăng +201, UAC giảm −165, Organic chỉ +18 (+0,6%).

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với kỳ liền trước

CPI = CPM ÷ ipm; ipm = Install/1.000 hiển thị = CTR × cvr × 10. "—" = không tính được vì mẫu số bằng 0. Campaign hoặc thị trường chỉ có ở một kỳ thì không có Δ.

#### Meta

| Network | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng Meta | 15–21/10 | 7.539.869 | 112.004 | 67.318 | 1,20% | 1.341 | 23,04% | 2,76 | 309 | 24.401 |
|  | 22–28/10 | 11.132.505 | 59.438 | 187.296 | 1,94% | 1.156 | 22,66% | 4,41 | 262 | 42.490 |
| | Δ | +47,6% | −46,9% | +178,2% | +0,75 điểm | −13,8% | −0,38 điểm | +59,8% | −15,2% | +74,1% |

| Thị trường | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | 15–21/10 | 6.800.878 | 33.166 | 205.056 | 2,15% | 714 | 20,59% | 4,43 | 147 | 46.264 |
|  | 22–28/10 | 9.847.623 | 49.322 | 199.660 | 1,97% | 974 | 22,90% | 4,52 | 223 | 44.160 |
| | Δ | +44,8% | +48,7% | −2,6% | −0,18 điểm | +36,4% | +2,31 điểm | +2,0% | +51,7% | −4,5% |
| CA | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 660.251 | 5.740 | 115.026 | 1,86% | 107 | 21,50% | 4,01 | 23 | 28.707 |
| | Δ | — | — | — | — | — | — | — | — | — |
| AU | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 624.631 | 4.376 | 142.740 | 1,71% | 75 | 21,33% | 3,66 | 16 | 39.039 |
| | Δ | — | — | — | — | — | — | — | — | — |
| ID | 15–21/10 | 738.991 | 78.838 | 9.374 | 0,80% | 627 | 25,84% | 2,05 | 162 | 4.562 |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | −100,0% | — |

**Meta theo campaign**

| Campaign | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US_AA_ios_anhdm_22/9 | 15–21/10 | 5.619.133 | 28.186 | 199.359 | 2,16% | 608 | 18,91% | 4,08 | 115 | 48.862 |
|  | 22–28/10 | 5.194.323 | 27.623 | 188.043 | 2,11% | 583 | 23,50% | 4,96 | 137 | 37.915 |
| | Δ | −7,6% | −2,0% | −5,7% | −0,05 điểm | −4,1% | +4,58 điểm | +21,6% | +19,1% | −22,4% |
| Test creative_AA_ios_huonglnq_15/10 | 15–21/10 | 1.466.360 | 33.347 | 43.973 | 0,94% | 312 | 24,68% | 2,31 | 77 | 19.044 |
|  | 22–28/10 | 2.541.630 | 11.827 | 214.901 | 1,83% | 217 | 22,12% | 4,06 | 48 | 52.951 |
| | Δ | +73,3% | −64,5% | +388,7% | +0,90 điểm | −30,4% | −2,56 điểm | +75,8% | −37,7% | +178,0% |
| US_AA_ios_huonglnq_26/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 1.562.717 | 7.457 | 209.564 | 1,62% | 121 | 20,66% | 3,35 | 25 | 62.509 |
| | Δ | — | — | — | — | — | — | — | — | — |
| CA_AA_ios_huonglnq_23/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 660.251 | 5.740 | 115.026 | 1,86% | 107 | 21,50% | 4,01 | 23 | 28.707 |
| | Δ | — | — | — | — | — | — | — | — | — |
| AU_AA_ios_huonglnq_22/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 624.631 | 4.376 | 142.740 | 1,71% | 75 | 21,33% | 3,66 | 16 | 39.039 |
| | Δ | — | — | — | — | — | — | — | — | — |
| US_AA_ios_huonglnq_22/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 407.317 | 1.809 | 225.161 | 2,76% | 50 | 26,00% | 7,19 | 13 | 31.332 |
| | Δ | — | — | — | — | — | — | — | — | — |
| US_AA_ios_claude_27/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 141.636 | 606 | 233.723 | 0,50% | 3 | 0,00% | 0,00 | 0 | — |
| | Δ | — | — | — | — | — | — | — | — | — |
| ID_AA_ios_huonglnq_14/10 | 15–21/10 | 454.376 | 50.471 | 9.003 | 0,83% | 421 | 27,79% | 2,32 | 117 | 3.884 |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | −100,0% | — |

#### TikTok

| Network | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng TikTok | 15–21/10 | 3.873.970 | 41.021 | 94.439 | 0,82% | 337 | 46,29% | 3,80 | 156 | 24.833 |
|  | 22–28/10 | 10.195.790 | 98.839 | 103.156 | 1,68% | 1.663 | 20,20% | 3,40 | 336 | 30.345 |
| | Δ | +163,2% | +140,9% | +9,2% | +0,86 điểm | +393,5% | −26,09 điểm | −10,6% | +115,4% | +22,2% |

| Thị trường | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | 15–21/10 | 3.873.970 | 41.021 | 94.439 | 0,82% | 337 | 46,29% | 3,80 | 156 | 24.833 |
|  | 22–28/10 | 8.541.947 | 95.128 | 89.794 | 0,85% | 804 | 39,43% | 3,33 | 317 | 26.946 |
| | Δ | +120,5% | +131,9% | −4,9% | +0,02 điểm | +138,6% | −6,86 điểm | −12,4% | +103,2% | +8,5% |
| AU | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 1.037.410 | 2.166 | 478.952 | 29,41% | 637 | 1,73% | 5,08 | 11 | 94.310 |
| | Δ | — | — | — | — | — | — | — | — | — |
| CA | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 616.433 | 1.545 | 398.986 | 14,37% | 222 | 3,60% | 5,18 | 8 | 77.054 |
| | Δ | — | — | — | — | — | — | — | — | — |

**TikTok theo campaign**

| Campaign | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US_AA_ios_huonglnq_12/10 | 15–21/10 | 2.698.974 | 29.288 | 92.153 | 0,90% | 263 | 50,57% | 4,54 | 133 | 20.293 |
|  | 22–28/10 | 3.556.444 | 44.397 | 80.106 | 0,78% | 348 | 42,24% | 3,31 | 147 | 24.193 |
| | Δ | +31,8% | +51,6% | −13,1% | −0,11 điểm | +32,3% | −8,33 điểm | −27,1% | +10,5% | +19,2% |
| US_AA_ios_huonglnq_21/10 | 15–21/10 | 142.014 | 753 | 188.598 | 1,06% | 8 | 37,50% | 3,98 | 3 | 47.338 |
|  | 22–28/10 | 1.458.674 | 16.698 | 87.356 | 0,69% | 115 | 45,22% | 3,11 | 52 | 28.051 |
| | Δ | +927,1% | +2117,5% | −53,7% | −0,37 điểm | +1337,5% | +7,72 điểm | −21,8% | +1633,3% | −40,7% |
| US_AA_ios_huonglnq_20/10 | 15–21/10 | 398.459 | 4.820 | 82.668 | 0,68% | 33 | 33,33% | 2,28 | 11 | 36.224 |
|  | 22–28/10 | 1.364.756 | 10.120 | 134.857 | 1,03% | 104 | 46,15% | 4,74 | 48 | 28.432 |
| | Δ | +242,5% | +110,0% | +63,1% | +0,34 điểm | +215,2% | +12,82 điểm | +107,8% | +336,4% | −21,5% |
| US_AA_ios_huonglnq_26/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 1.201.369 | 16.003 | 75.071 | 0,89% | 143 | 20,98% | 1,87 | 30 | 40.046 |
| | Δ | — | — | — | — | — | — | — | — | — |
| AU_AA_ios_huonglnq_22/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 1.037.410 | 2.166 | 478.952 | 29,41% | 637 | 1,73% | 5,08 | 11 | 94.310 |
| | Δ | — | — | — | — | — | — | — | — | — |
| US_AA_ios_huonglnq_22/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 960.704 | 7.910 | 121.454 | 1,19% | 94 | 39,36% | 4,68 | 37 | 25.965 |
| | Δ | — | — | — | — | — | — | — | — | — |
| CA_AA_ios_huonglnq_23/10 | 15–21/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
|  | 22–28/10 | 616.433 | 1.545 | 398.986 | 14,37% | 222 | 3,60% | 5,18 | 8 | 77.054 |
| | Δ | — | — | — | — | — | — | — | — | — |
| US_AA_ios_huonglnq_19/10 | 15–21/10 | 634.523 | 6.160 | 103.007 | 0,54% | 33 | 27,27% | 1,46 | 9 | 70.503 |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | −100,0% | — |

#### AppLovin

| Network | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng AppLovin | 15–21/10 | 5.643.027 | 3.488 | 1.617.840 | 88,88% | 3.100 | 2,42% | 21,50 | 75 | 75.240 |
|  | 22–28/10 | 10.596.549 | 7.674 | 1.380.838 | 89,85% | 6.895 | 2,07% | 18,63 | 143 | 74.102 |
| | Δ | +87,8% | +120,0% | −14,6% | +0,97 điểm | +122,4% | −0,35 điểm | −13,3% | +90,7% | −1,5% |

| Thị trường | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | 15–21/10 | 4.483.465 | 1.691 | 2.651.369 | 89,77% | 1.518 | 2,64% | 23,65 | 40 | 112.087 |
|  | 22–28/10 | 10.593.802 | 7.665 | 1.382.101 | 89,92% | 6.892 | 2,07% | 18,66 | 143 | 74.083 |
| | Δ | +136,3% | +353,3% | −47,9% | +0,15 điểm | +354,0% | −0,56 điểm | −21,1% | +257,5% | −33,9% |
| GB | 15–21/10 | 693.642 | 1.012 | 685.417 | 88,54% | 896 | 2,68% | 23,72 | 24 | 28.902 |
|  | 22–28/10 | 1.520 | 6 | 253.306 | 16,67% | 1 | 0,00% | 0,00 | 0 | — |
| | Δ | −99,8% | −99,4% | −63,0% | −71,87 điểm | −99,9% | −2,68 điểm | −100,0% | −100,0% | — |
| CA | 15–21/10 | 166.748 | 186 | 896.495 | 92,47% | 172 | 1,74% | 16,13 | 3 | 55.583 |
|  | 22–28/10 | 1.228 | 3 | 409.241 | 66,67% | 2 | 0,00% | 0,00 | 0 | — |
| | Δ | −99,3% | −98,4% | −54,4% | −25,81 điểm | −98,8% | −1,74 điểm | −100,0% | −100,0% | — |
| IE | 15–21/10 | 97.587 | 296 | 329.685 | 83,45% | 247 | 2,02% | 16,89 | 5 | 19.517 |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | −100,0% | — |
| AU | 15–21/10 | 201.586 | 303 | 665.300 | 88,12% | 267 | 1,12% | 9,90 | 3 | 67.195 |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | −100,0% | — |

**AppLovin theo campaign**

| Campaign | Kỳ | Spend (VND) | Hiển thị | CPM (VND) | CTR | Clicks | cvr (cài/click) | ipm | Install | CPI (VND) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US_AA_ios_huonglnq_19/10 | 15–21/10 | 2.884.008 | 919 | 3.138.202 | 88,47% | 813 | 2,09% | 18,50 | 17 | 169.648 |
|  | 22–28/10 | 8.486.645 | 6.041 | 1.404.841 | 90,13% | 5.445 | 2,13% | 19,20 | 116 | 73.161 |
| | Δ | +194,3% | +557,3% | −55,2% | +1,67 điểm | +569,7% | +0,04 điểm | +3,8% | +582,4% | −56,9% |
| US_AA_ios_huonglnq_15/10 | 15–21/10 | 2.755.395 | 2.566 | 1.073.809 | 89,05% | 2.285 | 2,54% | 22,60 | 58 | 47.507 |
|  | 22–28/10 | 2.109.904 | 1.633 | 1.292.042 | 88,79% | 1.450 | 1,86% | 16,53 | 27 | 78.145 |
| | Δ | −23,4% | −36,4% | +20,3% | −0,26 điểm | −36,5% | −0,68 điểm | −26,9% | −53,4% | +64,5% |
| US_AA_ios_huonglnq_14/10 | 15–21/10 | 3.624 | 3 | 1.207.963 | 66,67% | 2 | 0,00% | 0,00 | 0 | — |
|  | 22–28/10 | 0 | 0 | — | —% | 0 | —% | — | 0 | — |
| | Δ | −100,0% | −100,0% | — | — | −100,0% | — | — | — | — |

#### Diễn biến theo ngày (Spend triệu VND · Install)

| Ngày | Meta Spend | Meta Install | TikTok Spend | TikTok Install | AppLovin Spend | AppLovin Install |
|---|---:|---:|---:|---:|---:|---:|
| 15/10 | 0,87 | 65 | 0,30 | 23 | 0,47 | 2 |
| 16/10 | 1,01 | 44 | 0,30 | 18 | 0,36 | 5 |
| 17/10 | 1,18 | 57 | 0,30 | 18 | 0,40 | 12 |
| 18/10 | 1,27 | 61 | 0,30 | 18 | 0,40 | 6 |
| 19/10 | 1,23 | 50 | 0,72 | 15 | 1,21 | 16 |
| 20/10 | 1,01 | 20 | 1,07 | 30 | 1,28 | 20 |
| 21/10 | 0,97 | 12 | 0,89 | 34 | 1,51 | 14 |
| 22/10 | 1,22 | 20 | 1,10 | 41 | 1,60 | 15 |
| 23/10 | 1,62 | 31 | 1,82 | 42 | 1,57 | 17 |
| 24/10 | 1,32 | 50 | 1,95 | 54 | 1,61 | 15 |
| 25/10 | 1,91 | 54 | 1,91 | 62 | 1,63 | 34 |
| 26/10 | 1,73 | 44 | 1,89 | 59 | 1,61 | 30 |
| 27/10 | 1,77 | 29 | 0,89 | 39 | 1,32 | 11 |
| 28/10 | 1,57 | 34 | 0,63 | 39 | 1,26 | 21 |

### 2.2 Vấn đề

**Vấn đề 1 — CPI gộp +36,4% chủ yếu do cơ cấu thị trường; US chỉ −4,0% (đã kiểm).**
- Tách CPI = CPM ÷ ipm cho 3 network gộp: CPM +76,5% (108.981 → 192.375 VND), ipm +29,4% (3,45 → 4,47) → CPI +36,4%. CPM gộp tăng vì **Meta ID (CPM 9.374 VND, 78.838 hiển thị kỳ trước) về 0** và cơ cấu chuyển sang US có CPM cao. So US với US: CPM Meta −2,6% (205.056 → 199.660), TikTok −4,9%, AppLovin −47,9%.
- **US (cả 3 network): CPI 44.193 → 42.435 VND (−4,0%)**, 343 → 683 Install. Theo network: Meta US −4,5% (46.264 → 44.160), TikTok US +8,5% (24.833 → 26.946), AppLovin US −33,9% (112.087 → 74.083).
- Meta ID kỳ trước chỉ chi 738.991 VND (9,8% chi Meta) nhưng cho 162 Install (52,4% Install Meta) với CPI 4.562 VND; ID về 0 nên Install Meta −15,2% dù chi +47,6%. Meta CPI +74,1% là kết quả của việc mất ID, không phải của US.

**Vấn đề 2 — TikTok AU + CA (mới) chi 1.653.843 VND (16,2% chi TikTok) cho 19 Install, CPI 87.044 VND.**
- AU: CPI 94.310 VND, cvr 1,73% (637 click → 11 Install); CA: CPI 77.054 VND, cvr 3,60% (222 click → 8 Install). So với TikTok US: CPI 26.946 VND, cvr 39,43%.
- CTR AU 29,41% và CA 14,37% trên chỉ 2.166 và 1.545 hiển thị, cao bất thường so với CTR US 0,85%, kèm cvr rất thấp; CPM AU 478.952, CA 398.986 VND (gấp 4,4–5,3 lần US). Dữ liệu chưa chứng minh nguyên nhân (click không chủ đích hay placement), cần kiểm cấp ad nếu muốn kết luận.
- Hệ quả vào TikTok gộp: cvr tụt 46,29% → 20,20% (−26,09 điểm) **gần như hoàn toàn do AU/CA**; riêng US cvr −6,86 điểm (46,29% → 39,43%), ipm −12,4%, được CPM −4,9% bù một phần nên CPI US +8,5%.
- Meta cùng 2 thị trường (CA, AU) mới chạy cho CPI 28.707 và 39.039 VND (23 và 16 Install): tốt hơn TikTok AU/CA, nhưng n nhỏ.

**Vấn đề 3 — Chi tiêu TikTok sụt từ 27/10: 1,89 triệu (26/10) → 0,89 (27/10) → 0,63 triệu VND (28/10).**
- Đã kiểm theo ngày: camp US `12/10`, `20/10`, `22/10` và CA `23/10` chi **0 từ 27/10**; AU `22/10` chi 35.000 VND ngày 28/10 (≈200.000 VND/ngày trước đó). Camp `26/10` (mới, ≈0,4 triệu/ngày) và `21/10` (≈0,2 triệu/ngày) vẫn chạy. Đây là **quan sát từ chi tiêu về 0**, dữ liệu không có bản ghi cài đặt nên chưa biết là chủ động tắt hay hết ngân sách.
- Install TikTok còn 39/ngày ở 27–28/10 (so với 59–62 ngày 25–26/10); Install các ngày gần nhất có thể còn được SKAN điều chỉnh tăng. Số cả kỳ (22–28/10) che mất xu hướng giảm đang diễn ra.

**Vấn đề 4 — AppLovin CPI vẫn gấp 1,7–2,8 lần network khác dù US đã giảm 33,9%.**
- CPI AppLovin 74.102 VND so với Meta US 44.160 và TikTok US 26.946 VND. CPI AppLovin US giảm nhờ camp `19/10`: CPI 169.648 → 73.161 VND (−56,9%), CPM −55,2%, cvr 2,09% → 2,13%; camp này chiếm 80,1% chi AppLovin (8.486.645/10.596.549).
- Camp `15/10`: CPI 47.507 → 78.145 VND (+64,5%), cvr 2,54% → 1,86%, Install 58 → 27; chi về 0 từ 28/10.
- AppLovin GB/IE/CA/AU kỳ trước chi 1.159.563 VND cho 35 Install (CPI 33.130 VND); kỳ này chỉ còn 2.748 VND, 0 Install.
- CTR AppLovin ≈ 90% ở cả hai kỳ (88,88% → 89,85%): đây là cách nguồn này ghi click, không so với CTR Meta/TikTok.

**Vấn đề 5 — Meta `Test creative_..._15/10`: CPI US +43,4% (36.930 → 52.951 VND), cả CTR lẫn cvr đều giảm.**
- Phần US của camp (đã tách khỏi phần ID kỳ trước): CPM 237.298 → 214.901 (−9,4%), CTR 2,13% → 1,83%, cvr 30,19% → 22,12% (−8,07 điểm; 106 click → 32 Install, 217 click → 48 Install), ipm 6,43 → 4,06 (−36,8%). Số tổng camp +178,0% CPI bị trộn với ID kỳ trước nên **không dùng**.
- Camp `US_AA_ios_anhdm_22/9` (74,5% → 46,7% chi Meta) CPI 48.862 → 37.915 VND (−22,4%), cvr 18,91% → 23,50%: camp này kéo CPI Meta US xuống. Camp mới `US_..._26/10` chi 1.562.717 VND, 25 Install, CPI 62.509 VND (cao nhất trong Meta US); `US_..._22/10` 407.317 VND, 13 Install, CPI 31.332 VND.
- Camp Claude `US_AA_ios_claude_27/10`: 141.636 VND, 0 Install, 3 click trên 606 hiển thị: mẫu quá nhỏ, chưa kết luận.

**Vấn đề 6 — Re iOS giảm trong khi chi tăng mạnh; doanh thu mỗi đơn iOS −8,8%.**
- Re iOS 51.985.060 → 50.567.760 VND (−2,7%); số đơn 151 → 161 (+6,6%); doanh thu mỗi đơn 344.272 → 314.085 VND (−8,8%). Dữ liệu chưa tách được nguyên nhân (cơ cấu gói hay tỷ giá/thị trường); cần xem cấp gói trong `ASC Sales` nếu muốn kết luận.
- Tương quan, chưa nhân quả: chi 3 network tăng 87,2%, Install tăng 37,2%, nhưng Re không tăng theo. Chưa có Re theo network nên chưa gán được doanh thu cho kênh nào.

**Vấn đề 7 — UAC (Google) giảm 23,9% (689 → 524 user) vì đợt chạy ID/VN Android 20–23/10 đã dừng; Organic không đổi (đã kiểm).**
- GA4 `google / cpc` theo ngày: 364 / 312 ngày 20–21/10 (kỳ trước), 360 / 124 ngày 22–23/10 (kỳ này), rồi 20 / 4 / 7 / 5 / 4. Đối chiếu dữ liệu Google Ads đã lưu: 2 camp Android `ID_AA_and_huonglnq_19/10` và `VN_AA_and_huonglnq_19/10` (trạng thái **PAUSED**) có click chỉ từ 19/10 đến 23/10 (2.670 / 1.669 / 1.268 / 284 click ngày 20–23/10). Nguyên nhân kiểm được: đợt UAC ID/VN Android đã dừng sau 23/10, nên kỳ này chỉ còn 2 ngày đầu có UAC.
- Chi tiêu UAC không có trong máy này (xem Giới hạn 1); chi phí ghi nhận trong file Google Ads đã lưu quá nhỏ so với số user nên không dùng để tính CPI UAC.
- Android GA4 1.657 → 1.504 (−9,2%), iOS 2.697 → 2.904 (+7,7%). Ước tính (phần dư): Android Organic ≈ 968 → 980 (+1,2%); iOS Organic ≈ 2.157 → 2.163 (+0,3%, iOS tổng − Install 3 network). Phần tăng của iOS tổng đến từ Install quảng cáo. Install tự báo có thể lệch với GA4 `first_open` nên đây là suy ra, không đo trực tiếp.

**Network nào đang kéo / giữ chung cuộc:** TikTok kéo Install (+115,4%, US CPI 26.946 VND thấp nhất); AppLovin tăng Install (+90,7%) nhờ camp `19/10` nhưng CPI vẫn cao nhất; Meta kéo Install xuống (−15,2%) do mất ID; TikTok AU/CA kéo CPI gộp lên.

### 2.3 Đề xuất hướng tối ưu tiếp theo

Tất cả đề xuất dưới đây **chưa thực thi, chờ người duyệt**. CPI đo theo Install tự báo; chưa có doanh thu hay giữ chân theo network nên chưa so được chất lượng user. TikTok/AppLovin không đề xuất tăng ngân sách vì chưa có mốc CPI kiểm chứng.

**(a) Campaign (ngân sách, phân phối — theo từng network)**

| Priority | Network | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | TikTok | **Giảm hoặc dừng AU `22/10` và CA `23/10`**, kiểm cấp ad của 2 camp này (CTR 14–29% bất thường) trước khi cấp lại ngân sách. | CPI 94.310 và 77.054 VND so với US 26.946 VND; cvr 1,73% / 3,60% so với 39,43%; 16,2% chi TikTok cho 19 Install. | CPI TikTok gộp về ≈ CPI US (≈27 nghìn VND); cvr gộp > 35%. |
| P1 | TikTok | **Xác nhận lý do chi sụt từ 27/10** (camp `12/10`, `20/10`, `22/10`, CA `23/10` về 0) rồi quyết có bật lại không. | Camp `20/10` CPI 28.432 VND (n = 48), `22/10` 25.965 VND (n = 37), `12/10` 24.193 VND (n = 147), cùng mức CPI US của TikTok; chi TikTok từ 1,9 triệu xuống 0,6–0,9 triệu/ngày kéo Install ngày xuống 39. | Install TikTok ≥ 50/ngày với CPI US ≤ 27 nghìn VND. |
| P2 | Meta | **Giữ `US_AA_ios_anhdm_22/9`** (CPI 37.915 VND, −22,4%, n = 137), chưa tăng; xem lại camp `26/10` nếu CPI vẫn > 50.000 VND. | Camp `26/10` CPI 62.509 VND (n = 25), cao hơn anhdm_22/9 1,6 lần; mới chạy 3 ngày. | Meta US CPI ≤ 44.160 VND. |
| P2 | Meta | **Giữ CA/AU Meta ở mức hiện tại**, chưa nâng ngân sách. | CA CPI 28.707 (n = 23), AU 39.039 (n = 16): tốt hơn TikTok CA/AU nhưng n nhỏ. | CA ≥ 40 Install để đọc CPI ổn định. |
| P2 | AppLovin | **Giữ camp `19/10`, không tăng ngân sách**; theo dõi 30/10–02/11. Camp `15/10` (CPI +64,5%, chi 0 từ 28/10) không bật lại. | CPI 73.161 VND gấp 1,7× Meta US và 2,7× TikTok US; AppLovin chiếm 33,2% chi nhưng chỉ 19,3% Install (143/741). | CPI AppLovin ≤ 60.000 VND trước khi xét tăng. |
| P3 | Tất cả | Khi chia lại ngân sách, ưu tiên theo CPI US: TikTok (26.946) < Meta (44.160) < AppLovin (74.083); chưa dùng làm căn cứ chất lượng user. | 3 mức CPI lấy từ bảng 2.1; cần Re theo network (chưa có) để xác nhận. | CPI US gộp ≤ 42.435 VND. |

**(b) Creative asset (giữ / tắt / đổi / thêm concept, hook, chữ)**

| Priority | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|
| P2 | Meta `Test creative_..._15/10`: **đổi hook/hình đầu video** hoặc giảm ngân sách. | Phần US: CTR 2,13% → 1,83%, cvr 30,19% → 22,12%, ipm −36,8%, CPI +43,4% (36.930 → 52.951 VND) trong khi CPM −9,4%: người xem ít bấm hơn và cài ít hơn sau khi bấm. | CTR ≥ 2,0%; CPI US của camp ≤ 45.000 VND. |
| P3 | Meta `US_AA_ios_huonglnq_22/10`: **giữ**, theo dõi thêm. | CTR 2,76%, cvr 26,00%, CPI 31.332 VND nhưng chỉ 13 Install. | ≥ 30 Install để đọc CPI. |
| P3 | **Chưa kết luận creative theo từng ad**; báo cáo này dừng ở cấp campaign. Cần số cấp ad 22–28/10 của 3 network (Meta snapshot đã lưu chỉ đến 23/10) trước khi đề xuất tắt/đổi từng ad. | Camp Claude `27/10` mới 0 Install, 3 click; chưa có số cấp ad cho cả kỳ. | Kéo thêm snapshot cấp ad 22–28/10 rồi mới chọn giữ/tắt. |

---

## 3. Tổng kết

- 22–28/10 so với 15–21/10: **chi tiêu 3 network +87,2%, Install +37,2%, CPI gộp +36,4%** (31.587 → 43.083 VND). Meta CPI +74,1% (Install −15,2%), TikTok +22,2%, AppLovin −1,5%.
- **US gần như đi ngang**: CPI cả 3 network −4,0% (44.193 → 42.435 VND). CPI gộp xấu đi vì Meta ID về 0 (CPI 4.562 VND, 162 Install kỳ trước) và TikTok AU/CA mới chạy kém (CPI 87.044 VND).
- **Re +1,6%** (iOS −2,7%, Android +109,8% với 19 đơn); doanh thu mỗi đơn iOS −8,8%. **User tổng +1,2%**: 3 network +201 Install, UAC Google −165, Organic +0,6%.
- Rủi ro đang diễn ra: **TikTok chi sụt từ 27/10** (1,89 → 0,63 triệu/ngày); chi tăng 87,2% mà Re phẳng.
- Cần duyệt hôm nay: giảm/dừng TikTok AU + CA (P1), xác nhận lý do chi TikTok về 0 từ 27/10 (P1), giữ Meta camp anhdm_22/9 và AppLovin camp 19/10 chưa tăng (P2), đổi hook camp Meta Test creative 15/10 (P2).

---

**Note**
- Nguồn: số Meta, TikTok, AppLovin kéo trực tiếp từ API ngày 30/10 (độ phủ ngày OK cả ba, chi tiêu đối chiếu lệch 0%); AppLovin gốc USD quy VND theo tỷ giá ngày, ngày theo UTC. Re dựng lại từ App Store Connect + Google Play đến 28/10; User từ GA4 BigQuery đến 28/10.
- Caveat: (1) Google Play GCS không có đơn các ngày 18/10, 19/10 và 27/10 (0 đơn hoặc chưa về, chưa kiểm được); Android chỉ 8 và 19 đơn nên Δ% Android chỉ để theo dõi; (2) UAC không có chi tiêu, nên không có ME tổng/CPI tổng/CPI Ads gồm UAC; (3) User Organic là phần dư của User tổng trừ Install tự báo + UAC GA4; (4) chi tiêu về 0 của camp là quan sát, chưa có bản ghi cài đặt xác nhận tắt hay hết ngân sách; (5) Install TikTok (SKAN) các ngày gần nhất có thể tăng thêm; (6) nguyên nhân doanh thu mỗi đơn iOS giảm chưa được tách.
