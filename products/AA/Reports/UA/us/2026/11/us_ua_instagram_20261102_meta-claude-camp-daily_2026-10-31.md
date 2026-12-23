# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 31/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-02
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-10-31 so với ngày liền trước (2026-10-30) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_2026-10-31.json` (Meta Ads, account `act_2284374015311688`) · `C:\Users\admin\AppData\Local\Temp\meta_daily_report\net_data_2026-10-31.json` (TikTok Ads, AppLovin) · `C:\Users\admin\AppData\Local\Temp\meta_daily_report\quality_2026-10-31.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. Meta: 5 camp trong tài khoản — **1 camp Claude lên** (`US_AA_ios_claude_27/10`, M1, status PAUSED, chi 0 ngày 31/10) và **4 camp người khác lên** (M2–M5, đang bật). TikTok: 3 camp đang bật (T1–T3) + 5 camp có status DISABLE gộp thành T4 (chỉ T4 còn Install trễ ngày 31/10). AppLovin: 4 camp (A1–A4). TikTok/AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq`, coi là camp người khác lên — không có camp Claude lên ở hai network này.

Quy ước: ô dạng `hôm nay / ngày trước (Δ%)`, Δ% = 31/10 so với 30/10. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. Install ít hơn 10/ngày/camp = n nhỏ. Công thức dùng để tách nguyên nhân: CPI = CPM ÷ ipm; ipm = CTR% × cvr% ÷ 10.

---

## 1. Tổng quan

### Meta (tất cả VND)

| Mã | Camp | Spend | Install | CPI | Cộng dồn từ lúc bắt đầu (Spend · Install · CPI) |
|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_27/10` (Claude lên, PAUSED) | 0 / 67.649 (−100%) | 0 / 0 (chưa có kỳ so sánh) | — (0 Install) | 338.588 · 2 · 169.294 (bắt đầu 27/10) |
| M2 | `US_AA_ios_huonglnq_26/10` | 100.838 / 81.300 (+24,0%) | 1 / 2 (−50,0%, n nhỏ) | 100.838 / 40.650 (+148,1%) | 525.293 · 10 · 52.529 (bắt đầu 26/10) |
| M3 | `US_AA_ios_huonglnq_26/10_IGreel` | 63.398 / 81.228 (−22,0%) | 2 / 2 (0,0%, n nhỏ) | 31.699 / 40.614 (−21,9%) | 524.789 · 10 · 52.479 (bắt đầu 26/10) |
| M4 | `Test creative_AA_ios_huonglnq_15/10` | 294.310 / 330.424 (−10,9%) | 8 / 4 (+100,0%, n nhỏ) | 36.789 / 82.606 (−55,5%) | 4.976.502 · 140 · 35.546 (bắt đầu 15/10) |
| M5 | `US_AA_ios_anhdm_22/9` | 443.584 / 342.062 (+29,7%) | 3 / 8 (−62,5%, n nhỏ) | 147.861 / 42.758 (+245,8%) | 27.417.383 · 718 · 38.186 (bắt đầu 22/9) |
| | **Tổng Meta** | **902.130 / 902.663 (−0,1%)** | **14 / 16 (−12,5%)** | **64.438 / 56.416 (+14,2%)** | 33.782.555 · 880 · 38.389 |

Mốc so sánh Meta: CPI gộp 14 ngày (18/10–31/10) = **44.979** (n = 341 Install, 4 camp không do Claude lên). CPI cộng dồn / mốc: M1 376% (n=2, chưa đủ mẫu) · M2 117% (n=10) · M3 117% (n=10) · M4 79% (n=140; số này lẫn ad set `ID_New` thị trường Indonesia, xem Note) · M5 85% (n=718).

### TikTok (tất cả VND; gốc VND)

| Mã | Camp | Spend | Install | CPI | last7 (Spend · Install · CPI) |
|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_26/10` (…0290) | 301.494 / 298.506 (+1,0%) | 9 / 5 (+80,0%) | 33.499 / 59.701 (−43,9%) | 1.403.853 · 41 · 34.240 |
| T2 | `US_AA_ios_huonglnq_26/10` (…9969) | 0 / 167.725 (−100%) | 4 / 2 (+100,0%) — chi 0 | không tính được (chi 0) | 969.213 · 26 · 37.277 |
| T3 | `US_AA_ios_huonglnq_21/10` | 300.095 / 299.905 (+0,1%) | 9 / 5 (+80,0%) | 33.344 / 59.981 (−44,4%) | 1.599.083 · 53 · 30.171 |
| T4 | 5 camp status DISABLE (`US_12/10`, `US_20/10`, `US_22/10`, `AU_22/10`, `CA_23/10`) | 0 / 0 | 1 / 0 (chưa có kỳ so sánh; từ `US_12/10`) | không tính được (chi 0) | 3.325.296 · 140 · 23.752 |
| | **Tổng TikTok** | **601.589 / 766.136 (−21,5%)** | **23 / 12 (+91,7%)** | **26.156 / 63.845 (−59,0%)** | **7.297.445 · 260 · 28.067** |

Install TikTok là số tổng của network. 5 trong 23 Install ngày 31/10 thuộc camp chi 0 trong ngày (T2: 4, T4: 1).

### AppLovin (tất cả VND — chi tiêu là số quy đổi từ USD theo tỷ giá hiện nay 1 USD = 25.786,75 VND, nguồn open-er-api, ngày 2026-11-02)

| Mã | Camp (ID rút gọn) | Spend | Install | CPI | last7 (Spend · Install · CPI) |
|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` (c652f7) | 184.117 / 216.609 (−15,0%) | 5 / 0 (chưa có kỳ so sánh) | 36.875 / — (chưa có kỳ so sánh) | 2.536.384 · 45 · 56.473 |
| A2 | `US_AA_ios_huonglnq_19/10` (58981e) | 168.130 / 227.955 (−26,2%) | 1 / 2 (−50,0%, n nhỏ) | 168.130 / 113.977 (+47,5%) | 2.605.751 · 38 · 68.593 |
| A3 | `US_AA_ios_huonglnq_19/10` (1dad86) | 182.054 / 196.753 (−7,5%) | 3 / 4 (−25,0%, n nhỏ) | 60.599 / 49.253 (+23,0%) | 2.378.827 · 34 · 69.882 |
| A4 | `US_AA_ios_huonglnq_15/10` (ff87a1) | 0 / 258 (−100%) | 0 / 0 | không tính được (chi 0) | 914.914 · 13 · 70.398 |
| | **Tổng AppLovin** | **534.301 / 641.575 (−16,7%)** | **9 / 6 (+50,0%)** | **59.367 / 106.929 (−44,5%)** | **8.435.876 · 130 · 64.891** |

### Tổng 3 network (VND) — Meta + `total_vnd_ex_meta` (TikTok + AppLovin)

| Network | Spend 31/10 | Tỷ trọng Spend | Install 31/10 | Tỷ trọng Install | CPI 31/10 | Δ Spend | Δ Install | Δ CPI |
|---|---|---|---|---|---|---|---|---|
| Meta | 902.130 | 44,3% (ngày trước 39,1%) | 14 | 30,4% | 64.438 | −0,1% | −12,5% | +14,2% |
| TikTok | 601.589 | 29,5% (ngày trước 33,2%) | 23 | 50,0% | 26.156 | −21,5% | +91,7% | −59,0% |
| AppLovin | 534.301 | 26,2% (ngày trước 27,8%) | 9 | 19,6% | 59.367 | −16,7% | +50,0% | −44,5% |
| **Tổng** | **2.038.020** (ngày trước 2.310.374) | 100% | **46** (ngày trước 34) | 100% | **44.305** (ngày trước 67.952) | **−11,8%** | **+35,3%** | **−34,8%** |

Cả 3 network đều lấy được số hôm nay (không network nào báo lỗi).

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

#### Meta

Cấp camp (Tần suất tổng không cộng được giữa các camp nên để trống ở dòng tổng):

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % (cài/click) | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 Claude (PAUSED) | 0 / 67.649 (−100%) | 0 / 296 (−100%) | — / 228.544 | — / 2,03 | 0 / 6 (−100%) | — / 0,00 | — / 0,00 | 0 / 0 | — / — | — / 1,07 |
| M2 huonglnq_26/10 | 100.838 / 81.300 (+24,0%) | 533 / 418 (+27,5%) | 189.189 / 194.498 (−2,7%) | 0,94 / 1,44 (−34,6%) | 5 / 6 (−16,7%) | 20,00 / 33,33 (−40,0%) | 1,88 / 4,79 (−60,8%) | 1 / 2 (−50,0%) | 100.838 / 40.650 (+148,1%) | 1,05 / 1,03 (+1,8%) |
| M3 IGreel | 63.398 / 81.228 (−22,0%) | 231 / 330 (−30,0%) | 274.450 / 246.145 (+11,5%) | 2,60 / 1,82 (+42,9%) | 6 / 6 (0,0%) | 33,33 / 33,33 (0,0%) | 8,66 / 6,06 (+42,9%) | 2 / 2 (0,0%) | 31.699 / 40.614 (−21,9%) | 1,10 / 1,13 (−2,7%) |
| M4 Test creative | 294.310 / 330.424 (−10,9%) | 1.516 / 1.634 (−7,2%) | 194.136 / 202.218 (−4,0%) | 1,85 / 2,26 (−18,4%) | 28 / 37 (−24,3%) | 28,57 / 10,81 (+164,3%) | 5,28 / 2,45 (+115,6%) | 8 / 4 (+100,0%) | 36.789 / 82.606 (−55,5%) | 1,06 / 1,06 (+0,5%) |
| M5 anhdm_22/9 | 443.584 / 342.062 (+29,7%) | 2.356 / 1.934 (+21,8%) | 188.278 / 176.868 (+6,5%) | 1,70 / 1,65 (+2,6%) | 40 / 32 (+25,0%) | 7,50 / 25,00 (−70,0%) | 1,27 / 4,14 (−69,2%) | 3 / 8 (−62,5%) | 147.861 / 42.758 (+245,8%) | 1,05 / 1,06 (−0,6%) |
| **Tổng Meta** | **902.130 / 902.663 (−0,1%)** | **4.636 / 4.612 (+0,5%)** | **194.592 / 195.720 (−0,6%)** | **1,70 / 1,89 (−9,7%)** | **79 / 87 (−9,2%)** | **17,72 / 18,39 (−3,6%)** | **3,02 / 3,47 (−12,9%)** | **14 / 16 (−12,5%)** | **64.438 / 56.416 (+14,2%)** | — |

Cấp ad set (M2, M3, M5 mỗi camp chỉ có 1 ad set nên số trùng dòng camp: `Cute animal_ Day ver` = M2, `IG Reel` = M3, `Naomii` của M5 = M5):

| Ad set (camp) | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| `Night ver` (M1, CAMPAIGN_PAUSED) | 0 / 52.148 (−100%) | 0 / 241 | — / 216.382 | — / 2,07 | 0 / 5 | — / 0,00 | — / 0,00 | 0 / 0 | — / — | — / 1,04 |
| `Day ver` (M1, CAMPAIGN_PAUSED) | 0 / 15.501 (−100%) | 0 / 55 | — / 281.836 | — / 1,82 | 0 / 1 | — / 0,00 | — / 0,00 | 0 / 0 | — / — | — / 1,06 |
| `Naomii` (M4, đang bật) | 294.310 / 160.098 (+83,8%) | 1.516 / 798 (+90,0%) | 194.136 / 200.624 (−3,2%) | 1,85 / 2,76 (−33,0%) | 28 / 22 (+27,3%) | 28,57 / 13,64 (+109,5%) | 5,28 / 3,76 (+40,4%) | 8 / 3 (+166,7%) | 36.789 / 53.366 (−31,1%) | 1,06 / 1,04 (+2,6%) |
| `US_New` (M4, status PAUSED) | 0 / 146.352 (−100%) | 0 / 748 | — / 195.658 | — / 1,60 | 0 / 12 | — / 0,00 | — / 0,00 | 0 / 0 | — / — | — / 1,06 |
| `US_Color peek` (M4, status PAUSED) | 0 / 23.974 (−100%) | 0 / 88 | — / 272.432 | — / 3,41 | 0 / 3 | — / 33,33 | — / 11,36 | 0 / 1 | — / 23.974 | — / 1,05 |
| `ID_New` (M4, status PAUSED) | 0 / 0 | 0 / 0 | — | — | 0 / 0 | — | — | 0 / 0 | — | — |

Ad (Spend · Install · CPI · CTR · thruplay; `hôm nay / ngày trước`). Chỉ liệt kê ad có chi ở ít nhất 1 trong 2 ngày:

| Camp · Ad | Spend | Install | CPI | CTR % | Thruplay |
|---|---|---|---|---|---|
| M1 · `1510_bear-beanbag-laptop` | 0 / 50.743 | 0 / 0 | — | — / 2,14 | 0 / 10 |
| M1 · `1410_cat-sardine-can` | 0 / 9.454 | 0 / 0 | — | — / 2,94 | 0 / 0 |
| M1 · `1910_bunny-bear-sofa` | 0 / 4.704 | 0 / 0 | — | — / 0,00 | 0 / 2 |
| M1 · `1910_christmas-living-room` | 0 / 1.279 | 0 / 0 | — | — / 0,00 | 0 / 0 |
| M1 · `1910_bunny-bear-sofa-2` | 0 / 1.072 | 0 / 0 | — | — / 0,00 | 0 / 0 |
| M1 · `1510_cat-sardine-can-2` | 0 / 271 | 0 / 0 | — | — / 0,00 | 0 / 0 |
| M1 · `1510_cat-bunny-tea` | 0 / 126 | 0 / 0 | — | — / 0,00 | 0 / 0 |
| M2 · `Thỏ gấu_Brush` | 92.677 / 60.901 (+52,2%) | 1 / 1 (0,0%) | 92.677 / 60.901 (+52,2%) | 1,01 / 1,27 (−20,4%) | 15 / 12 |
| M2 · `Cá mèo` | 8.001 / 16.874 (−52,6%) | 0 / 0 | — | 0,00 / 0,00 | 0 / 2 |
| M2 · `Cá mèo_Before After` | 160 / 3.525 (−95,5%) | 0 / 1 | — / 3.525 | 0,00 / 12,50 | 0 / 0 |
| M3 · `Dots pattern` | 55.998 / 67.756 (−17,4%) | 2 / 2 (0,0%) | 27.999 / 33.878 (−17,4%) | 2,56 / 2,09 (+22,7%) | 8 / 13 |
| M3 · `Forest escape ASMR` | 6.372 / 4.447 (+43,3%) | 0 / 0 | — | 3,33 / 0,00 | 2 / 0 |
| M3 · `New brush & Palette` | 0 / 8.842 (−100%) | 0 / 0 | — | — / 0,00 | 0 / 1 |
| M3 · `Winter Camping` | 763 / 0 (chưa có kỳ so sánh) | 0 / 0 | — | 0,00 / — | 0 / 0 |
| M3 · `5 brushes` | 265 / 183 (+44,8%) | 0 / 0 | — | 0,00 / 0,00 | 0 / 0 |
| M4 · `Thỏ xem phim` | 187.625 / 114.634 (+63,7%) | 6 / 3 (+100,0%) | 31.271 / 38.211 (−18,2%) | 2,06 / 2,63 (−21,8%) | 73 / 52 |
| M4 · `Chó 2` | 64.628 / 24.026 (+169,0%) | 0 / 0 | — | 0,97 / 0,89 (+8,4%) | 13 / 6 |
| M4 · `Mèo đêm` | 22.468 / 15.103 (+48,8%) | 1 / 0 | 22.468 / — | 0,98 / 8,33 | 0 / 0 |
| M4 · `Chó sofa` | 13.183 / 3.775 (+249,2%) | 1 / 0 | 13.183 / — | 1,61 / 0,00 | 7 / 3 |
| M4 · `Naomi's Collection` | 5.516 / 2.560 (+115,5%) | 0 / 0 | — | 10,53 / 11,11 | 0 / 0 |
| M4 · `Cối xay gió` | 890 / 0 (chưa có kỳ so sánh) | 0 / 0 | — | 0,00 / — | 0 / 0 |
| M4 · `Christmas_New` (ad set `US_New`, status PAUSED) | 0 / 146.237 | 0 / 0 | — | — / 1,61 | 0 / 17 |
| M4 · `Color peek` (ad set `US_Color peek`, status PAUSED) | 0 / 23.974 | 0 / 1 | — / 23.974 | — / 3,41 | 0 / 2 |
| M5 · `Thỏ xem phim` | 426.559 / 334.560 (+27,5%) | 3 / 8 (−62,5%) | 142.186 / 41.820 (+240,0%) | 1,72 / 1,58 (+8,9%) | 149 / 110 |
| M5 · `Chó sofa` | 11.244 / 4.565 (+146,3%) | 0 / 0 | — | 1,79 / 5,26 | 9 / 0 |
| M5 · `Mèo đêm` | 3.049 / 2.684 (+13,6%) | 0 / 0 | — | 0,00 / 7,69 | 0 / 0 |
| M5 · `Naomi's Collection` | 2.111 / 253 (+734,4%) | 0 / 0 | — | 0,00 / 0,00 | 0 / 0 |
| M5 · `Chó 2` | 621 / 0 (chưa có kỳ so sánh) | 0 / 0 | — | 0,00 / — | 0 / 0 |

Ad đang bật nhưng 0 hiển thị cả hai ngày (không có dòng riêng): M2 `Thỏ gấu_ASMR`; M3 `Brush`, `Color peek`, `Cat 2`; M4 `Pink house 2`, `Gấu xanh`, `Thỏ ngủ`; M5 `Thỏ ngủ`, `Pink house 2`, `Gấu xanh`; M1 `1510_cat-sardine-can`; ad `Brush` (115 VND ngày trước) và `Timelapse`/`Cat`/`Cat 2`/`Gấu đọc sách` thuộc ad set status PAUSED của M4.

#### TikTok

Chỉ có số theo từng chiến dịch (nguồn không kèm nhóm quảng cáo, quảng cáo hay Tần suất):

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| T1 `…0290` | 301.494 / 298.506 (+1,0%) | 2.211 / 2.041 (+8,3%) | 136.361 / 146.255 (−6,8%) | 0,86 / 0,78 (+9,6%) | 19 / 16 (+18,8%) | 47,37 / 31,25 (+51,6%) | 4,07 / 2,45 (+66,2%) | 9 / 5 (+80,0%) | 33.499 / 59.701 (−43,9%) |
| T2 `…9969` | 0 / 167.725 (−100%) | 0 / 2.245 (−100%) | — / 74.710 | — / 0,58 | 0 / 13 (−100%) | — / 15,38 | — / 0,89 | 4 / 2 (+100,0%) | — / 83.863 |
| T3 `US_21/10` | 300.095 / 299.905 (+0,1%) | 1.979 / 4.309 (−54,1%) | 151.640 / 69.600 (+117,9%) | 1,16 / 0,53 (+117,6%) | 23 / 23 (0,0%) | 39,13 / 21,74 (+80,0%) | 4,55 / 1,16 (+292,1%) | 9 / 5 (+80,0%) | 33.344 / 59.981 (−44,4%) |
| T4 (5 camp DISABLE) | 0 / 0 | 0 / 0 | — | — | 0 / 0 | — | — | 1 / 0 | — |
| **Tổng TikTok** | **601.589 / 766.136 (−21,5%)** | **4.190 / 8.595 (−51,3%)** | **143.577 / 89.137 (+61,1%)** | **1,00 / 0,61 (+65,6%)** | **42 / 52 (−19,2%)** | 54,76 / 23,08 (+137,3%) — cvr tổng cao vì 5 Install thuộc camp không có click trong ngày | 5,49 / 1,40 (+293,2%) — cùng lý do | **23 / 12 (+91,7%)** | **26.156 / 63.845 (−59,0%)** |

#### AppLovin

Nguồn chỉ có số theo từng chiến dịch, không kèm nhóm quảng cáo, quảng cáo hay Tần suất. Cách đo hiển thị và lượt nhấp của nền tảng này lệch so với các nền tảng còn lại: tỷ lệ nhấp khoảng 90% ở cả 4 chiến dịch suốt 7 ngày.

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| A1 `c652f7` | 184.117 / 216.609 (−15,0%) | 123 / 178 (−30,9%) | 1.496.921 / 1.216.103 (+23,1%) | 90,24 / 93,26 (−3,2%) | 111 / 166 (−33,1%) | 4,50 / 0,00 (chưa có kỳ so sánh) | 40,65 / 0,00 (chưa có kỳ so sánh) | 5 / 0 (chưa có kỳ so sánh) | 36.875 / — |
| A2 `58981e` | 168.130 / 227.955 (−26,2%) | 99 / 60 (+65,0%) | 1.698.831 / 3.800.709 (−55,3%) | 89,90 / 90,00 (−0,1%) | 89 / 54 (+64,8%) | 1,12 / 3,70 (−69,7%) | 10,10 / 33,33 (−69,7%) | 1 / 2 (−50,0%) | 168.130 / 113.977 (+47,5%) |
| A3 `1dad86` | 182.054 / 196.753 (−7,5%) | 181 / 198 (−8,6%) | 1.006.457 / 994.079 (+1,2%) | 91,16 / 93,94 (−3,0%) | 165 / 186 (−11,3%) | 1,82 / 2,15 (−15,3%) | 16,58 / 20,20 (−18,0%) | 3 / 4 (−25,0%) | 60.599 / 49.253 (+23,0%) |
| A4 `ff87a1` | 0 / 258 (−100%) | 0 / 2 | — / 78.650 | — / 0,00 | 0 / 0 | — | — | 0 / 0 | — |
| **Tổng AppLovin** | **534.301 / 641.575 (−16,7%)** | **403 / 438 (−8,0%)** | **1.325.809 / 1.464.783 (−9,5%)** | **90,57 / 92,69 (−2,3%)** | **365 / 406 (−10,1%)** | **2,47 / 1,48 (+67,0%)** | **22,33 / 13,70 (+63,0%)** | **9 / 6 (+50,0%)** | **59.367 / 106.929 (−44,5%)** |

#### Chất lượng người dùng (GA4)

GA4 không tách theo network nên cột dưới là toàn bộ người dùng US · iOS (nơi camp đang chạy) và Toàn app (Android + iOS mọi thị trường). D1 của ngày t = người cài ngày t−1 còn mở app ở t; D3 = cohort t−3. `ga4_note` trống (không có cảnh báo từ nguồn).

| Chỉ số | US · iOS 31/10 | US · iOS 30/10 | Δ US · iOS | Toàn app 31/10 | Toàn app 30/10 | Δ Toàn app |
|---|---|---|---|---|---|---|
| Retention D1 (n cohort) | 18,18% (n=132) | 11,89% (n=185) | +6,29pp (+52,9%) | 21,55% (n=464) | 18,14% (n=463) | +3,41pp (+18,8%) |
| Retention D3 (n cohort) | 6,32% (n=174) | 5,47% (n=201) | +0,85pp (+15,5%) | 6,71% (n=447) | 7,58% (n=541) | −0,87pp (−11,4%) |
| Event/user | 613,7 | 421,9 | +45,5% | 401,0 | 369,0 | +8,7% |
| Session/user | 1,263 | 1,195 | +5,7% | 0,959 | 0,964 | −0,4% |
| Phút/user (thời lượng tương tác) | 17,14 | 12,13 | +41,3% | 11,28 | 10,40 | +8,5% |
| Phút/session | 13,57 | 10,15 | +33,7% | 11,76 | 10,79 | +9,0% |

- Cohort US · iOS nhỏ: D1 n=132 (24 người còn mở app), D3 n=174 (11 người). Không cohort nào dưới 100 nhưng cỡ vẫn nhỏ; chênh D1 +6,29pp có z ≈ 1,5 (sai số chuẩn ≈ 4,1pp) nên nằm trong khoảng nhiễu — **chưa kết luận** D1 US · iOS cải thiện thật. Chênh D3 +0,85pp có z ≈ 0,35, cũng nằm trong nhiễu.
- Mức "tăng" hôm nay chủ yếu là hồi phục sau ngày đáy: D1 US · iOS 30/10 (11,89%) là thấp nhất 7 ngày; trung bình gia quyền D1 của 5 cohort 26–30/10 = 17,95% (186 ÷ 1.036 người), 31/10 = 18,18% (+0,23pp). Event/user 613,7 nằm trong dải 7 ngày (419,9–619,3, cao nhất 619,3 ngày 25/10).
- Toàn app: D3 giảm −0,87pp (n=447, cohort 28/10) trong khi D1 tăng +3,41pp (n=464); hai chiều ngược nhau, mỗi chiều dưới ngưỡng nhiễu nên không kết luận xu hướng.

### 2.2 Vấn đề

**Chung cuộc hôm nay: TikTok kéo xuống, Meta kéo lên, AppLovin cải thiện nhưng n nhỏ.** CPI tổng 44.305 (−34,8% so 67.952). Tách theo network: Install +12 (34 → 46), trong đó TikTok +11, AppLovin +3, Meta −2; Spend −272.354 (TikTok −164.547, AppLovin −107.274, Meta −533). Meta là network duy nhất xấu đi (CPI +14,2%) và chiếm 44,3% Spend nhưng chỉ 30,4% Install. Camp M5 một mình chi 443.584 (21,8% Spend tổng) cho 3 Install (6,5%): bỏ M5, CPI tổng 3 network = (2.038.020 − 443.584) ÷ (46 − 3) = 37.080 thay vì 44.305.

**P1 — M5 `US_AA_ios_anhdm_22/9`: CPI 147.861 (+245,8%) do chuyển đổi, không do giá hiển thị.**
- Tách: CPM 188.278 (+6,5%) và CTR 1,70% (+2,6%) gần như đứng yên; cvr 7,50% (−70,0%) → ipm 1,27 (−69,2%) → CPI ×3,46. Phần kéo CPI lên gần như hoàn toàn nằm ở cvr (40 click → 3 Install; ngày trước 32 click → 8 Install).
- Yếu tố kéo: ad `Thỏ xem phim` chiếm 96,2% Spend camp (426.559 ÷ 443.584) và cả 3 Install, CPI 142.186 (ngày trước 41.820, 8 Install). Các ad còn lại chi 17.025 và 0 Install.
- Đối chiếu cùng ad ở M4 ngày 31/10: `Thỏ xem phim` CPI 31.271 (6 Install/21 click, cvr 28,57%) — cùng ad, cùng ngày, cùng US iOS nhưng CPI chênh 4,5 lần. Gộp hai camp: 614.184 Spend, 9 Install, CPI 68.243 (ngày trước 449.194, 11 Install, 40.836; +67,1%); cvr gộp 15,0% (9 ÷ 60 click) so 23,9% ngày trước (11 ÷ 46). Vậy cvr giảm có thật ở mức gộp nhưng nhỏ hơn nhiều so với −70% của riêng M5; phần còn lại là chênh giữa hai ad set với n = 3 và n = 6, **chưa đủ mẫu** để quy cho creative.
- Cộng dồn: CPI 38.186 = 85% mốc (n=718), tốt hơn mốc; hai ngày gộp (342.062 + 443.584) ÷ (8 + 3) = 71.422 = 159% mốc. Cờ P3 "đủ điều kiện xét tăng ngân sách" đúng về số cộng dồn nhưng hai ngày gần nhất không ủng hộ (xem 2.3).
- Tương quan, chưa phải nhân quả: Tần suất cộng dồn M5 = 1,86 (cao hơn M4 1,41 và M2/M3 1,12–1,29) và CTR hôm nay 1,70% thấp hơn CTR cộng dồn 2,06% (−17,5%); dữ liệu chưa tách được mỏi creative khỏi nhiễu mẫu nhỏ.

**P1 (theo luật cờ; chi tiêu hiện tại bằng 0) — M1 `US_AA_ios_claude_27/10` (camp Claude lên): CPI cộng dồn 169.294 = 376% mốc 44.979 (n mốc = 341).**
- Cờ đúng: 338.588 Spend, 2 Install. Camp status PAUSED, ngày 31/10 chi 0 (ngày 30/10 chi 67.649, 0 Install). Tách (cộng dồn): CPM 231.276 (+19,3% so M5 193.854) và ipm 1,37 (so M5 5,08: −73,1%) → ipm kéo CPI; ipm thấp do CTR 1,02% (M5 2,06%) và cvr 13,33% (M5 24,68%), nhưng mới 15 click và 2 Install nên **chưa đủ mẫu** để kết luận về từng creative.
- Ad duy nhất có Install: `1510_bear-beanbag-laptop` (212.059 Spend, 2 Install, CPI 106.030; 62,6% Spend camp). Các ad còn lại (126.529 Spend) 0 Install.

**P2 — M2 `US_AA_ios_huonglnq_26/10`: CPI 100.838 (+148,1%), n=1 Install.**
- Tách: CPM 189.189 (−2,7%) — không phải giá; CTR 0,94% (−34,6%), cvr 20,00% (−40,0%) → ipm 1,88 (−60,8%). Ad `Thỏ gấu_Brush` chiếm 91,9% Spend (92.677, 1 Install, CTR 1,01% vs 1,27%). Một Install đổi nên CPI từ 40.650 lên 100.838; hai ngày gộp 182.138 ÷ 3 = 60.713 (135% mốc). **n nhỏ, chưa kết luận mạnh.** Cộng dồn 52.529 = 117% mốc (n=10).

**P2 — TikTok T2 (`…9969`) status ENABLE nhưng chi 0 và 0 hiển thị ngày 31/10** (ngày 30/10 chi 167.725, 2.245 hiển thị, CPI 83.863). Nguồn chỉ có `status` = ENABLE; không có ngân sách/lịch/trạng thái phân phối nên chưa xác định được nguyên nhân dừng chi. 4 Install của T2 ngày 31/10 ghi cho camp chi 0. T1 và T3 vẫn chi sát 300.000/ngày ở cả hai ngày (nguồn không kèm ngân sách TikTok).

**P2 — AppLovin A2 (`58981e`): CPI 168.130 (+47,5%), 1 Install.** Tách: CPM 1.698.831 (−55,3%) giảm nhưng ipm 10,10 (−69,7%; cvr 1,12% so 3,70%) → chuyển đổi kéo CPI. So last7 của chính camp: 68.593 → hôm nay +145% (n=1, **chưa kết luận**; last7 n=38). A3 (`1dad86`): CPI 60.599 (+23,0% so ngày trước, nhưng −13,3% so last7 69.882), CPM +1,2%, ipm −18,0% → cũng do chuyển đổi, mức nhỏ. A1: 36.875 (5 Install từ 0), CPM +23,1%, thấp hơn last7 56.473 (−34,7%).
- So sánh dài hơn: CPI last7 của cả 4 camp AppLovin 56.473–70.398 (tổng 64.891), cao hơn CPI last7 TikTok 28.067 và mốc Meta 44.979 (chỉ tham chiếu, mốc là của Meta). Doanh thu AppLovin ghi nhận 7 ngày = 232.080 VND, bằng 2,8% Spend 7 ngày (8.435.876); số tham khảo, chưa tách theo cohort.

**Vì sao TikTok "tốt hơn ngày trước" −59,0% cần đọc cùng last7.** Ngày 30/10 là ngày xấu bất thường (CPI 63.845 so last7 28.067: +127%); ngày 31/10 về 26.156 = −6,8% so last7. T1: CPM 136.361 (−6,8%), CTR +9,6%, cvr 47,37% (+51,6%) → CPI 33.499 (so last7 34.240: −2,2%). T3: CPM 151.640 (+117,9%) vì hiển thị giảm còn 1.979 (−54,1%) với Spend cố định 300.095, nhưng ipm 4,55 (+292,1%) bù hơn → CPI 33.344 (so last7 30.171: +10,5%). Chi tiêu TikTok giảm 164.547 (−21,5%): T2 −167.725 (chi 0), T1 +2.988 và T3 +190 gần như không đổi — đã kiểm cộng từng camp.

**P2 — 11 cờ "đang bật nhưng 0 hiển thị trong ngày" đã kiểm từng ad (số cộng dồn):**

| Cờ (camp) | Cộng dồn | Kết quả kiểm |
|---|---|---|
| `Thỏ gấu_ASMR` (M2) | 38.551 Spend, 1 Install | 0 hiển thị cả hai ngày; phân phối dồn sang `Thỏ gấu_Brush` (91,9% Spend ngày) |
| `New brush & Palette` (M3) | 8.842 Spend, 0 Install | chỉ chạy ngày 30/10 (26 hiển thị), 31/10 = 0 |
| `Brush` (M3) | 57.661 Spend, 0 Install | 0 Install trên 256 hiển thị; 0 hiển thị cả hai ngày |
| `Color peek` (M3) | 49.437 Spend, 1 Install | 0 hiển thị cả hai ngày |
| `Cat 2` (M3) | 133.629 Spend, 4 Install, CPI 33.407, cvr 44,4% (9 click) | **ad tốt nhất cộng dồn của M3 nhưng 0 hiển thị cả hai ngày**; n nhỏ |
| `Pink house 2` (M4) | 103 Spend, 1 hiển thị | gần như chưa từng có hiển thị |
| `Gấu xanh` (M4) | 0 | chưa từng có hiển thị |
| `Thỏ ngủ` (M4) | 64.139 Spend, 1 Install | 0 hiển thị cả hai ngày |
| `Thỏ ngủ` (M5) | 212.297 Spend, 1 Install | CPI cộng dồn 212.297; 0 hiển thị cả hai ngày |
| `Pink house 2` (M5) | 26.320 Spend, 1 Install (135 hiển thị) | n nhỏ |
| `Gấu xanh` (M5) | 59.170 Spend, 0 Install | 0 Install trên 280 hiển thị |

Mẫu chung: mỗi ad set đang dồn phần lớn Spend ngày vào 1 ad — M2 `Thỏ gấu_Brush` 91,9% · M3 `Dots pattern` 88,3% · M4 `Thỏ xem phim` 63,7% · M5 `Thỏ xem phim` 96,2%.

**P3 — M4 (`Test creative…15/10`) tốt lên nhưng đọc cộng dồn cần tách thị trường.** CPI 36.789 (−55,5%) do cvr 28,57% (+164,3%; ngày trước 10,81%) → ipm 5,28 (+115,6%); CPM 194.136 (−4,0%) và CTR 1,85% (−18,4%) không phải yếu tố kéo. Ad set `US_New` (146.352 Spend, 0 Install ngày 30/10) có Spend 0 ngày 31/10 (status PAUSED trong nguồn; nguồn không có bản ghi thời điểm đổi) nên Spend camp còn 294.310, toàn bộ ở ad set `Naomii` (CPI 36.789, −31,1%). Cộng dồn M4 35.546 có lẫn ad set `ID_New` (Indonesia, 284.615 Spend, 45 Install, CPI 6.325); tách riêng, 3 ad set US = 4.691.887 ÷ 95 = **49.388** = 110% mốc.

**P3 — M3 `…_IGreel`: CPI 31.699 (−21,9%).** Tách: CPM 274.450 (+11,5%) tăng nhưng ipm 8,66 (+42,9%) bù (CTR +42,9%, cvr giữ 33,33%). Ad `Dots pattern` 55.998 Spend, 2 Install, CPI 27.999. Chi 63.398 = 63% ngân sách 100.000 (ngày trước 81%). n=2 Install, **chưa đủ mẫu**.

**P3 — cờ tăng ngân sách M5 (đã kiểm):** CPI cộng dồn 38.186 ≤ 90% mốc (40.481) và chi 443.584 ≥ ngân sách 400.000 (110,9%), nhưng CPI hai ngày gộp 71.422 = 159% mốc và CPI ngày 31/10 = 329% mốc. Không coi là đủ điều kiện hôm nay.

### 2.3 Đề xuất hướng tối ưu tiếp theo

Mọi đề xuất chờ người duyệt, không tự thực thi. Không có đề xuất tăng ngân sách Meta nào hôm nay (xem dòng M5, M3, M4); TikTok/AppLovin không đề xuất tăng ngân sách vì chưa có mốc CPI kiểm chứng.

#### (a) Campaign

| P | Network · đối tượng | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | Meta · M5 `US_AA_ios_anhdm_22/9` | Giữ ngân sách 400.000, **không +20%**; xét lại sau 2 ngày dữ liệu nữa | CPI hai ngày gộp 71.422 = 159% mốc dù cộng dồn 85% mốc; chỉ tăng bước +20% (tối đa trần 1.000.000) khi CPI ngày ≤ 40.481 (90% mốc) 2 ngày liền và chi đủ ngân sách | CPI M5 ≤ 40.481/ngày, cvr ≥ 20% |
| P1 | Meta · M1 `US_AA_ios_claude_27/10` | Giữ PAUSED, không bật lại với bộ ad hiện tại | CPI cộng dồn 169.294 = 376% mốc; 6 trong 7 ad có chi đều 0 Install (n=2 nên chưa kết luận về từng creative) | Spend M1 = 0 cho tới khi có concept mới; concept mới đạt CPI ≤ 59.000 sau khoảng 10 Install |
| P2 | TikTok · T2 `…9969` | Mở Ads Manager kiểm trạng thái phân phối/ngân sách/lịch của T2 vì ENABLE mà chi 0; sau đó bật lại hoặc ghi nhận dừng có chủ ý | Ngày 30/10 chi 167.725, ngày 31/10 chi 0; nguồn không có trường ngân sách/lịch | Spend T2 trở lại khoảng 300.000/ngày (nếu bật) hoặc xác nhận dừng có chủ ý |
| P2 | AppLovin · A2 `58981e`, A3 `1dad86` | Giảm ngân sách khoảng 20% mỗi camp | CPI last7 68.593 (n=38) và 69.882 (n=34), cao hơn TikTok 28.067 (n=260) và mốc Meta 44.979 | CPI AppLovin tổng ≤ 55.000; Spend AppLovin giảm khoảng 20% mà Install giữ nguyên |
| P2 | Meta · M3 `…_IGreel` | Giữ ngân sách 100.000; kiểm vì sao chỉ chi 63% ngân sách | CPI hai ngày gộp 36.157 (80% mốc) nhưng chi chưa đủ ngân sách và cộng dồn 117% mốc nên chưa đủ điều kiện tăng | Chi ≥ 90% ngân sách, CPI ≤ 40.481 |
| P3 | Meta · M2, M4 | Giữ nguyên | M2 n=1; M4 hai ngày gộp 52.061 = 116% mốc dù ngày 31/10 = 82% mốc | M2 CPI ≤ 52.000; M4 CPI ≤ 40.481 2 ngày liền |
| P3 | AppLovin · A4 `ff87a1` | Tắt hẳn (chi 0 ngày 31/10, 258 VND ngày 30/10) | CPI last7 70.398, n=13, hai ngày gần nhất gần như không chi | Gọn danh sách camp, Install không đổi |
| P3 | TikTok · T1, T3 | Giữ nguyên, theo dõi Install 2–3 ngày | Install ngày gần nhất có thể được điều chỉnh; CPI ngày 31/10 gần last7 | CPI T1/T3 giữ ≤ 35.000 sau khi điều chỉnh |

#### (b) Creative asset

| P | Network · ad | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | Meta · M5 `Chó sofa` | Giữ; tách vào ad set riêng để có phân phối | Cộng dồn 2.509.530 Spend, 80 Install, CPI 31.369 (thấp hơn `Thỏ xem phim` 38.011) nhưng hôm nay chỉ nhận 2,5% Spend M5 | CPI ≤ 36.000 với ≥ 10 Install |
| P2 | Meta · M3 `Cat 2` | Đưa vào ad set test riêng để cấp phân phối lại | Cộng dồn CPI 33.407 (4 Install, n nhỏ) nhưng 0 hiển thị hai ngày | CPI ≤ 40.481 sau ≥ 5 Install |
| P2 | Meta · M4 `Chó 2` | Tắt | Hôm nay 64.628 Spend, 0 Install, 3 click; cộng dồn CPI 54.949 = 122% mốc (9 Install) | Dồn Spend sang ad còn Install; CPI M4 ≤ 40.481 |
| P2 | Meta · `Thỏ xem phim` (M4, M5) | Giữ; thêm 1–2 biến thể hook mở đầu | Chiếm 87,1% Spend cộng dồn M5 (23.870.993) và 63,7% Spend ngày M4; CTR hôm nay 1,72% so cộng dồn M5 2,07% (−17,0%) | CTR ≥ 2,0%, cvr ≥ 20% |
| P3 | Meta · M5 `Thỏ ngủ`, `Gấu xanh`; M4 `Pink house 2`, `Gấu xanh`, `Thỏ ngủ` | Tắt | 0 hiển thị hai ngày; cộng dồn `Thỏ ngủ` M5 CPI 212.297, `Gấu xanh` M5 59.170 Spend 0 Install | Gọn danh sách ad; phân phối dồn sang ad có Install |
| P3 | Meta · M1 concept `sardine-can`, `bunny-bear-sofa`, `christmas-living-room` | Không dùng lại; chỉ giữ `1510_bear-beanbag-laptop` khi thử camp Claude mới | Cộng dồn 0 Install ở 6/7 ad có chi; CTR cộng dồn 0,45–1,2% (thấp hơn M5 2,06%) — tương quan, n nhỏ | Concept mới: CTR ≥ 1,5%, cvr ≥ 15% |
| P3 | Meta · M4 `Mèo đêm` | Giữ, theo dõi | Cộng dồn CPI 15.775, 8 Install, 483 hiển thị (n nhỏ); cùng concept ở M5 CPI 74.300 (6 Install) nên chưa đủ mẫu để kết luận | CPI ≤ 40.481 sau ≥ 10 Install |

---

## 3. Tổng kết

- **Tốt hơn hôm trước:** TikTok (CPI 26.156, −59,0%, 23 Install, +91,7%) và AppLovin (CPI 59.367, −44,5%, n=9); CPI chung 44.305 (−34,8%), Install 46 (+35,3%) với Spend −11,8%. TikTok tốt một phần do ngày 30/10 xấu bất thường (so last7 chỉ −6,8%).
- **Xấu hơn:** Meta CPI 64.438 (+14,2%), Install 14 (−12,5%); M5 CPI 147.861 (+245,8%) — do cvr −70,0%, không do CPM (+6,5%).
- **Vấn đề lớn nhất:** M5 chi 21,8% Spend tổng cho 6,5% Install; hai ngày gộp 71.422 = 159% mốc. M1 (Claude) CPI cộng dồn 376% mốc, status PAUSED, n=2.
- **GA4:** D1 US · iOS 18,18% (n=132) và event/user 613,7 hồi phục sau ngày đáy 30/10 nhưng nằm trong nhiễu; chưa kết luận chất lượng cải thiện.
- **Cần duyệt hôm nay:** không +20% M5; kiểm T2 TikTok ENABLE nhưng chi 0; giảm khoảng 20% ngân sách AppLovin A2, A3; tắt `Chó 2` (M4).

---

**Note**

- **Nguồn:** `camp_data_2026-10-31.json` (Meta, `act_2284374015311688`, ngày 2026-10-31 so 2026-10-30, kéo 2026-11-02), `net_data_2026-10-31.json` (TikTok advertiser 7491946626748170248; AppLovin), `quality_2026-10-31.json` (GA4, `ga4_note` trống). Cả 3 network trả đủ số, không network nào báo lỗi; tổng 3 network đầy đủ.
- **Tỷ giá:** chi tiêu AppLovin là số quy đổi từ USD theo 1 USD = 25.786,75 VND (open-er-api, 2026-11-02), một tỷ giá áp cho ngày báo cáo, ngày trước và last7; ngày AppLovin theo UTC. TikTok gốc VND.
- **Install TikTok:** số tổng của network; 5/23 Install ngày 31/10 thuộc camp chi 0. File Meta không kèm ghi chú về độ trễ Install; số kéo 2 ngày sau ngày báo cáo.
- **n nhỏ:** hầu hết camp/ad dưới 10 Install/ngày (M2 1, M3 2, M5 3, A2 1, A3 3) — Δ% chỉ mô tả, chưa kết luận. GA4 US · iOS: D1 n=132, D3 n=174.
- **Mốc Meta:** CPI gộp 14 ngày 44.979 từ 4 camp không do Claude lên (n=341 Install); mốc và trần ngân sách 1.000.000 chỉ có cho Meta. Cộng dồn M4 lẫn ad set `ID_New` (Indonesia); tách US: 49.388.
- **AppLovin:** hiển thị/click có thang đo khác Meta/TikTok (CTR khoảng 90%), không so CTR/CPM chéo network; `sales_vnd_7d` chỉ tham khảo.
- **Không có trong nguồn:** ngân sách và lịch TikTok, ngân sách cấp ad set Meta của M4 (camp để 0), Tần suất TikTok/AppLovin, tách GA4 theo network. Không chạy The Evil.
