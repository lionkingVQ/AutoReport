# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 10/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-11
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-10 so với ngày liền trước (2026-11-09) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_daily_2026-11-10.json` (Meta Ads, account `act_2284374015311688`) · `net_data_daily_2026-11-10.json` (TikTok Ads, AppLovin) · `quality_daily_2026-11-10.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. **Meta:** 10 camp trong tài khoản — **8 camp Claude lên** (M1 `US_AA_ios_claude_10/11_Cuteanimal`, M2 `…_10/11_Christmas`, M3 `…_10/11_Otherstyles`, M4 `…_9/11`, M7 `…_2/11` đang ACTIVE; M5 `…_5/11`, M6 `…_4/11`, M8 `…_27/10` PAUSED) và **2 camp người khác lên** (M9 `US_AA_ios_huonglnq_26/10_IGreel`, M10 `US_AA_ios_anhdm_22/9`, đang bật). **TikTok:** 10 camp ENABLE (T1–T10, gồm 4 camp tạo ngày 10/11) + 2 camp DISABLE (T11, T12). **AppLovin:** 4 camp (A1–A4), 3 camp có chi. TikTok, AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq` hoặc `claude`, TikTok không thuộc nhóm Meta `_claude_` nên xếp vào nhóm "camp còn lại".

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 10/11 chi 4.497.679 VND (−8,5%), 118 Install (−13,9%), CPI chung 38.115 (+6,2%). Meta CPI 56.253 (−10,7%), TikTok 26.390 (+12,8%), AppLovin 188.994 (+237,9%).
- **Nguyên nhân chính:** AppLovin cvr (cài/click) −71,7% trong khi CPM đi ngang (+0,6%) kéo CPI chung lên; bỏ AppLovin thì CPI Meta + TikTok đi ngang (−0,4%). Meta camp Claude CPI cộng dồn 148%–544% mốc.
- **Cần quyết:** tắt ad set `Night ver` (M7); tăng +20% M10 và TikTok T3; tắt ad `Color peek` (M9), `Mèo đêm` (M10); thêm creative AppLovin và TikTok T5, T6.
- **Rủi ro lớn nhất:** n nhỏ ở hầu hết camp (AppLovin 1 Install/camp; camp mới 10/11 chưa có Install); D1 US · iOS 15,77% (−34,0% từ đỉnh 7 ngày).

Quy ước: Δ% = ngày 10/11 so với 09/11. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. n nhỏ = dưới 10 Install. Mọi số đều VND.

### Meta (8 camp có chi trong ngày + 1 camp PAUSED không chi)

Mốc baseline Meta = CPI gộp 14 ngày (28/10–10/11) **47.493**, n = 193 Install, 2 camp không do Claude lên (M9: 73 Install, CPI 46.370; M10: 120 Install, CPI 48.176).

| Mã | Camp | Dòng | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_10/11_Cuteanimal` (Claude, ACTIVE) | ngày 10/11 | 56.548 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — |
| | | cộng dồn từ 10/11 | 56.548 | | 0 | | — | |
| M2 | `US_AA_ios_claude_10/11_Christmas` (Claude, ACTIVE) | ngày 10/11 | 53.611 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — |
| | | cộng dồn từ 10/11 | 53.611 | | 0 | | — | |
| M3 | `US_AA_ios_claude_10/11_Otherstyles` (Claude, ACTIVE) | ngày 10/11 | 55.309 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — |
| | | cộng dồn từ 10/11 | 55.309 | | 0 | | — | |
| M4 | `US_AA_ios_claude_9/11` (Claude, ACTIVE) | ngày 10/11 | 70.502 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh | 70.502 | chưa có kỳ so sánh |
| | | cộng dồn từ 09/11 | 70.502 | | 1 | | 70.502 | |
| M5 | `US_AA_ios_claude_5/11` (Claude, PAUSED) | ngày 10/11 | 292.998 | −48,7% | 2 | −60,0% (5 → 2, n nhỏ) | 146.499 | +28,2% |
| | | cộng dồn từ 05/11 | 2.472.495 | | 28 | | 88.303 | |
| M6 | `US_AA_ios_claude_4/11` (Claude, PAUSED) | ngày 10/11 | 0 | −100% | 0 | −100% (1 → 0, n nhỏ) | — | — |
| | | cộng dồn từ 04/11 | 517.086 | | 2 | | 258.543 | |
| M7 | `US_AA_ios_claude_2/11` (Claude, ACTIVE) | ngày 10/11 | 365.830 | −34,2% | 5 | −16,7% (6 → 5, n nhỏ) | 73.166 | −21,1% |
| | | cộng dồn từ 02/11 | 3.172.470 | | 41 | | 77.377 | |
| M8 | `US_AA_ios_claude_27/10` (Claude, PAUSED) | ngày 10/11 | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| | | cộng dồn từ 27/10 | 338.588 | | 2 | | 169.294 | |
| M9 | `US_AA_ios_huonglnq_26/10_IGreel` (người khác, ACTIVE) | ngày 10/11 | 375.804 | −27,1% | 9 | −25,0% (12 → 9, n nhỏ) | 41.756 | −2,7% |
| | | cộng dồn từ 26/10 | 3.539.181 | | 74 | | 47.827 | |
| M10 | `US_AA_ios_anhdm_22/9` (người khác, ACTIVE) | ngày 10/11 | 416.979 | −17,3% | 13 | +18,2% (11 → 13) | 32.075 | −30,0% |
| | | cộng dồn từ 22/09 | 31.550.780 | | 807 | | 39.096 | |
| | **Tổng Meta** | ngày 10/11 | **1.687.581** | **−23,5%** | **30** | **−14,3% (35 → 30)** | **56.253** | **−10,7% (63.008 → 56.253)** |

Ghi chú: M5 và M6 vẫn ghi nhận chi trong ngày 10/11 / 09/11 dù trạng thái hiện tại là PAUSED; tổng Meta gồm cả hai camp. M8 không chi cả hai ngày.

### TikTok (10 camp ENABLE + 2 camp DISABLE)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_6/11` | 400.000 | 0,0% | 19 | −32,1% | 21.053 | +47,4% | 1.772.687 | 86 | 20.613 |
| T2 | `US_AA_ios_claude_4/11` | 500.226 | −0,2% | 21 | −19,2% | 23.820 | +23,6% | 2.902.321 | 115 | 25.238 |
| T3 | `US_AA_ios_huonglnq_3/11` (…6482) | 201.986 | +0,8% | 15 | +50,0% | 13.466 | −32,8% | 1.401.163 | 50 | 28.023 |
| T4 | `US_AA_ios_huonglnq_26/10` | 505.619 | +1,0% | 16 | −11,1% | 31.601 | +13,7% | 3.108.139 | 105 | 29.601 |
| T5 | `US_AA_ios_claude_9/11` | 210.113 | +10,6% | 3 | 0,0% (3 → 3, n nhỏ) | 70.038 | +10,6% | 400.030 | 6 | 66.672 |
| T6 | `US_AA_ios_claude_9/11_colorpeek` | 250.000 | +934,0% | 5 | từ 0 (0 → 5, n nhỏ) | 50.000 | chưa có kỳ so sánh | 274.180 | 5 | 54.836 |
| T7 | `US_AA_ios_claude_10/11_other` | 47.803 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — | 47.803 | 0 | — |
| T8 | `US_AA_ios_claude_10/11_cuteanimal` | 21.560 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — | 21.560 | 0 | — |
| T9 | `US_AA_ios_claude_10/11_christmas` | 55.693 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh | 55.693 | chưa có kỳ so sánh | 55.693 | 1 | 55.693 |
| T10 | `US_AA_ios_claude_10/11_timelapse` | 50.117 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — | 50.117 | 0 | — |
| T11 | `US_AA_ios_huonglnq_21/10` (DISABLE) | 0 | −100% | 5 | −28,6% (7 → 5) | — (chi 0) | — | 2.348.006 | 59 | 39.797 |
| T12 | `US_AA_ios_huonglnq_3/11` (…6113, DISABLE) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 394.967 | 6 | 65.828 |
| | **Tổng TikTok** | **2.243.117** | **+4,2%** | **85** | **−7,6% (92 → 85)** | **26.390** | **+12,8% (23.404 → 26.390)** | **12.776.666** | **433** | **29.507** |

Ghi chú: T11 chi 0 trong ngày 10/11 nhưng còn 5 Install (số tổng của network); số này nằm trong 85 Install của tổng TikTok, không tính lại CPI.

### AppLovin (3 camp có chi, quy đổi VND)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` (c652…) | 189.421 | +6,0% | 1 | −66,7% (3 → 1, n nhỏ) | 189.421 | +218,1% | 1.399.767 | 24 | 58.324 |
| A2 | `US_AA_ios_huonglnq_19/10` (5898…) | 192.497 | −4,9% | 1 | −80,0% (5 → 1, n nhỏ) | 192.497 | +375,3% | 1.588.418 | 30 | 52.947 |
| A3 | `US_AA_ios_huonglnq_19/10` (1dad…) | 185.063 | +3,9% | 1 | −50,0% (2 → 1, n nhỏ) | 185.063 | +107,8% | 1.389.001 | 20 | 69.450 |
| A4 | `US_AA_ios_huonglnq_15/10` (ff87…) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 0 | 0 | — |
| | **Tổng AppLovin** | **566.981** | **+1,4%** | **3** | **−70,0% (10 → 3)** | **188.994** | **+237,9% (55.929 → 188.994)** | **4.377.186** | **74** | **59.151** |

Chi tiêu AppLovin là số quy đổi từ USD theo tỷ giá hiện nay (xem Note).

### Tổng 3 network (VND)

| Network | Spend | Δ% | Tỷ trọng Spend (ngày trước) | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| Meta | 1.687.581 | −23,5% | 37,5% (44,8%) | 30 | −14,3% | 56.253 | −10,7% |
| TikTok | 2.243.117 | +4,2% | 49,9% (43,8%) | 85 | −7,6% | 26.390 | +12,8% |
| AppLovin | 566.981 | +1,4% | 12,6% (11,4%) | 3 | −70,0% | 188.994 | +237,9% |
| **Tổng 3 network** | **4.497.679** | **−8,5% (4.917.779 → 4.497.679)** | 100% | **118** | **−13,9% (137 → 118)** | **38.115** | **+6,2% (35.897 → 38.115)** |

Tổng = Meta + `total_vnd_ex_meta` (TikTok + AppLovin: Spend 2.810.098, Install 88).

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Mỗi khối 3 hàng: ngày trước (09/11) / ngày 10/11 / Δ%. CTR, cvr tính theo %; ipm = Install/1.000 hiển thị; CPM, CPI theo VND. Tần suất chỉ có ở Meta.

#### Meta

**Camp và ad set có kỳ so sánh**

| Cấp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M10 `anhdm_22/9` (= ad set `Naomii`) | 09/11 | 503.931 | 3.089 | 163.137 | 1,59% | 49 | 22,45% | 3,56 | 11 | 45.812 | 1,07 |
| | 10/11 | 416.979 | 2.357 | 176.911 | 1,65% | 39 | 33,33% | 5,52 | 13 | 32.075 | 1,05 |
| | Δ% | −17,3% | −23,7% | +8,4% | +4,3% | −20,4% | +48,5% | +54,9% | +18,2% | −30,0% | −1,7% |
| M9 `huonglnq_26/10_IGreel` (= ad set `IG Reel`) | 09/11 | 515.161 | 2.242 | 229.777 | 1,87% | 42 | 28,57% | 5,35 | 12 | 42.930 | 1,13 |
| | 10/11 | 375.804 | 1.525 | 246.429 | 2,49% | 38 | 23,68% | 5,90 | 9 | 41.756 | 1,07 |
| | Δ% | −27,1% | −32,0% | +7,2% | +33,0% | −9,5% | −17,1% | +10,3% | −25,0% | −2,7% | −5,5% |
| M7 `claude_2/11` | 09/11 | 556.302 | 2.749 | 202.365 | 1,09% | 30 | 20,00% | 2,18 | 6 | 92.717 | 1,15 |
| | 10/11 | 365.830 | 1.816 | 201.448 | 0,83% | 15 | 33,33% | 2,75 | 5 | 73.166 | 1,16 |
| | Δ% | −34,2% | −33,9% | −0,5% | −24,3% | −50,0% | +66,7% | +26,1% | −16,7% | −21,1% | +0,2% |
| M7 ad set `Night ver` (ACTIVE) | 09/11 | 397.822 | 2.132 | 186.596 | 1,31% | 28 | 21,43% | 2,81 | 6 | 66.304 | 1,13 |
| | 10/11 | 253.977 | 1.394 | 182.193 | 1,00% | 14 | 35,71% | 3,59 | 5 | 50.795 | 1,14 |
| | Δ% | −36,2% | −34,6% | −2,4% | −23,5% | −50,0% | +66,7% | +27,5% | −16,7% | −23,4% | +1,2% |
| M7 ad set `Day ver` (PAUSED) | 09/11 | 158.480 | 617 | 256.856 | 0,32% | 2 | 0,00% | 0,00 | 0 | — | 1,13 |
| | 10/11 | 111.853 | 422 | 265.055 | 0,24% | 1 | 0,00% | 0,00 | 0 | — | 1,05 |
| | Δ% | −29,4% | −31,6% | +3,2% | −26,9% | −50,0% | — | — | — | — | −7,7% |
| M5 `claude_5/11` (PAUSED) | 09/11 | 571.445 | 2.673 | 213.784 | 0,82% | 22 | 22,73% | 1,87 | 5 | 114.289 | 1,17 |
| | 10/11 | 292.998 | 1.395 | 210.034 | 1,43% | 20 | 10,00% | 1,43 | 2 | 146.499 | 1,12 |
| | Δ% | −48,7% | −47,8% | −1,8% | +74,2% | −9,1% | −56,0% | −23,4% | −60,0% | +28,2% | −4,3% |
| M5 ad set `Top 3 CTR link 7 ngày` (PAUSED) | 09/11 | 358.338 | 1.781 | 201.200 | 0,95% | 17 | 17,65% | 1,68 | 3 | 119.446 | 1,12 |
| | 10/11 | 177.343 | 845 | 209.873 | 1,30% | 11 | 0,00% | 0,00 | 0 | — | 1,07 |
| | Δ% | −50,5% | −52,6% | +4,3% | +36,4% | −35,3% | −100% | −100% | −100% | — | −4,0% |
| M5 ad set `Top creative` (PAUSED) | 09/11 | 213.107 | 892 | 238.909 | 0,56% | 5 | 40,00% | 2,24 | 2 | 106.554 | 1,09 |
| | 10/11 | 115.655 | 550 | 210.282 | 1,64% | 9 | 22,22% | 3,64 | 2 | 57.828 | 1,03 |
| | Δ% | −45,7% | −38,3% | −12,0% | +191,9% | +80,0% | −44,4% | +62,2% | 0,0% | −45,7% | −5,6% |
| M6 `claude_4/11` (= ad set `Color peek`, PAUSED) | 09/11 | 58.454 | 195 | 299.764 | 1,54% | 3 | 33,33% | 5,13 | 1 | 58.454 | 1,15 |
| | 10/11 | 0 | 0 | — | — | 0 | — | — | 0 | — | — |
| | Δ% | −100% | −100% | — | — | −100% | — | — | −100% | — | — |

M8 `claude_27/10` (PAUSED): 0 cả hai ngày.

**Camp và ad set mới (chưa có kỳ so sánh)** — số ngày 10/11:

| Cấp | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 `claude_10/11_Cuteanimal` | 56.548 | 213 | 265.484 | 0,94% | 2 | 0,00% | 0,00 | 0 | — | 1,13 |
| M1 ad set `Video seeding` | 25.180 | 97 | 259.588 | 0,00% | 0 | — | 0,00 | 0 | — | 1,10 |
| M1 ad set `Timelapse` | 31.368 | 116 | 270.414 | 1,72% | 2 | 0,00% | 0,00 | 0 | — | 1,07 |
| M2 `claude_10/11_Christmas` | 53.611 | 226 | 237.217 | 2,21% | 5 | 0,00% | 0,00 | 0 | — | 1,05 |
| M2 ad set `Video seeding` | 43.711 | 196 | 223.015 | 2,04% | 4 | 0,00% | 0,00 | 0 | — | 1,03 |
| M2 ad set `Timelapse` | 9.900 | 30 | 330.000 | 3,33% | 1 | 0,00% | 0,00 | 0 | — | 1,15 |
| M3 `claude_10/11_Otherstyles` | 55.309 | 227 | 243.652 | 1,32% | 3 | 0,00% | 0,00 | 0 | — | 1,05 |
| M3 ad set `Video` | 53.119 | 212 | 250.561 | 1,42% | 3 | 0,00% | 0,00 | 0 | — | 1,05 |
| M3 ad set `Timelapse` | 2.190 | 15 | 146.000 | 0,00% | 0 | — | 0,00 | 0 | — | 1,00 |
| M4 `claude_9/11` (= ad set `new hook test`) | 70.502 | 309 | 228.162 | 1,29% | 4 | 25,00% | 3,24 | 1 | 70.502 | 1,11 |

**Từng ad** (Spend, Install, CPI, CTR, thruplay; ngày 10/11 / ngày 09/11). Ad 0 hiển thị ghi gộp.

| Camp · ad set | Ad | Spend | Install | CPI | CTR | thruplay |
|---|---|---|---|---|---|---|
| M10 `Naomii` | `Thỏ xem phim` | 404.985 / 490.102 | 12 / 11 | 33.749 / 44.555 | 1,52% / 1,49% | 127 / 205 |
| | `Chó sofa` | 8.054 / 10.386 | 1 / 0 | 8.054 / — | 2,70% / 3,57% | 4 / 4 |
| | `Chó 2` | 2.608 / 391 | 0 / 0 | — | 33,33% / 0,00% (3 hiển thị) | 0 / 0 |
| | `Mèo đêm` | 1.248 / 1.728 | 0 / 0 | — | 22,22% / 20,00% (9 hiển thị) | 0 / 0 |
| | `Naomi's Collection`, `Pink house 2` | 84 / 1.324 | 0 / 0 | — | 0,00% | 0 / 0 |
| | `Thỏ ngủ`, `Gấu xanh` (0 hiển thị) | 0 / 0 | 0 / 0 | — | — | 0 / 0 |
| M9 `IG Reel` | `Brush` | 362.011 / 497.194 | 9 / 12 | 40.223 / 41.433 | 2,55% / 1,89% | 138 / 203 |
| | `Color peek` | 7.284 / 3.256 | 0 / 0 | — | 0,00% / 0,00% | 1 / 2 |
| | `New brush & Palette` | 4.627 / 155 | 0 / 0 | — | 0,00% / 0,00% | 0 / 0 |
| | `Forest escape ASMR` | 1.018 / 3.285 | 0 / 0 | — | 0,00% / 10,00% | 0 / 0 |
| | `Dots pattern` | 696 / 10.211 | 0 / 0 | — | 0,00% / 0,00% | 0 / 5 |
| | `Cat 2` | 168 / 651 | 0 / 0 | — | 0,00% / 0,00% | 0 / 0 |
| | `5 brushes`, `Winter Camping` (0 hiển thị) | 0 / 409 | 0 / 0 | — | — | 0 / 0 |
| M7 `Night ver` | `2910_santa-christmas-fireplace-2` | 140.608 / 143.959 | 4 / 2 | 35.152 / 71.980 | 1,11% / 1,46% | 21 / 21 |
| | `2910_bear-beanbag-laptop-2` (ad PAUSED) | 99.612 / 232.640 | 1 / 3 | 99.612 / 77.547 | 0,58% / 1,17% | 24 / 51 |
| | `2910_christmas-living-room` | 8.983 / 13.567 | 0 / 1 | — / 13.567 | 4,76% / 2,99% | 2 / 3 |
| | `2910_bear-beanbag-laptop` | 2.405 / 3.236 | 0 / 0 | — | 0,00% / 0,00% | 0 / 0 |
| | `2910_santa-christmas-fireplace` | 2.369 / 4.134 | 0 / 0 | — | 0,00% / 0,00% | 0 / 0 |
| | `2910_cat-bunny-tea` (0 hiển thị) | 0 / 286 | 0 / 0 | — | — | 0 / 0 |
| M7 `Day ver` (ad set PAUSED) | `1910_bunny-bear-sofa` | 61.118 / 6.922 | 0 / 0 | — | 0,40% / 2,38% | 4 / 3 |
| | `1510_cat-sardine-can-2` | 22.631 / 23.223 | 0 / 0 | — | 0,00% / 0,00% | 1 / 0 |
| | `2910_bear-beanbag-laptop-3` | 14.184 / 5.844 | 0 / 0 | — | 0,00% / 0,00% | 2 / 1 |
| | `1910_bunny-bear-sofa-2` | 8.543 / 14.476 | 0 / 0 | — | 0,00% / 0,00% | 0 / 1 |
| | `0211_red-hood-wolf` | 1.460 / 104.778 | 0 / 0 | — | 0,00% / 0,24% | 0 / 11 |
| | `1510_cat-sardine-can`, `1410_cat-sardine-can` | 3.917 / 3.237 | 0 / 0 | — | 0,00% | 0 / 1 |
| M5 `Top 3 CTR link` (PAUSED) | `Brush` | 145.729 / 333.754 | 0 / 3 | — / 111.251 | 1,24% / 0,78% | 20 / 49 |
| | `Mèo đêm` | 31.457 / 24.317 | 0 / 0 | — | 1,68% / 3,70% | 1 / 0 |
| | `Thỏ ngủ` | 157 / 267 | 0 / 0 | — | 0,00% | 0 / 0 |
| M5 `Top creative` (PAUSED) | `Chó sofa` | 111.754 / 137.023 | 2 / 1 | 55.877 / 137.023 | 1,71% / 0,33% | 44 / 42 |
| | `Thỏ xem phim` | 2.511 / 33.076 | 0 / 1 | — / 33.076 | 0,00% / 2,16% | 0 / 9 |
| | `Croissant` | 1.390 / 43.008 | 0 / 0 | — | 0,00% | 0 / 3 |
| M6 `Color peek` (PAUSED) | `0411_reindeer-sleigh-ride` | 0 / 46.720 | 0 / 1 | — / 46.720 | — / 1,84% | 0 / 5 |
| | `Color peek` | 0 / 11.734 | 0 / 0 | — | — / 0,00% | 0 / 2 |
| M4 `new hook test` | `0911_christmas-bear-fireplace` | 33.852 / chưa có | 1 / chưa có | 33.852 | 0,74% | 6 |
| | `0911_reindeer-sleigh-ride` | 27.959 / chưa có | 0 | — | 2,34% | 4 |
| | `0911_bunny-dog-stockings` | 8.691 / chưa có | 0 | — | 0,00% | 0 |
| M1 `Video seeding` | `0411_cat-love-yourself` | 17.421 / chưa có | 0 | — | 0,00% | 1 |
| | `0611_pig-tucking-bed` | 7.759 / chưa có | 0 | — | 0,00% | 0 |
| M1 `Timelapse` | `0411_pig-tucking-bed` | 8.775 / chưa có | 0 | — | 3,33% | 0 |
| | `0211_cat-love-yourself` | 7.012 / chưa có | 0 | — | 0,00% | 0 |
| | `2110_capybara-bento-box` | 4.967 / chưa có | 0 | — | 0,00% | 0 |
| | 8 ad còn lại có chi (tổng) | 10.614 / chưa có | 0 | — | 1 click | 0 |
| | 6 ad 0 hiển thị | 0 | 0 | — | — | 0 |
| M2 `Video seeding` | `2910_christmas-bear-fireplace` | 35.268 / chưa có | 0 | — | 2,44% | 12 |
| | `0411_santa-christmas-fireplace` | 6.324 / chưa có | 0 | — | 0,00% | 0 |
| | `0611_penguin-building-snowman`, `0611_bunny-dog-stockings` | 2.119 / chưa có | 0 | — | 0,00% | 0 |
| M2 `Timelapse` | `0411_bunny-dog-stockings` | 5.912 / chưa có | 0 | — | 0,00% | 1 |
| | `0211_reindeer-sleigh-ride` | 2.108 / chưa có | 0 | — | 12,50% (8 hiển thị) | 0 |
| | `1410_christmas-living-room` | 1.880 / chưa có | 0 | — | 0,00% | 0 |
| | 3 ad 0 hiển thị | 0 | 0 | — | — | 0 |
| M3 `Video` | `0411_fire-flame-tutorial` | 28.617 / chưa có | 0 | — | 2,52% | 6 |
| | `2810_girl-coloring-cat` | 16.901 / chưa có | 0 | — | 0,00% | 1 |
| | `0411_girl-basket-plants` | 7.601 / chưa có | 0 | — | 0,00% | 0 |
| M3 `Timelapse` | 3 ad (`2110_mushroom-dream`, `0211_girl-basket-plants`, `2110_pink-flower-creature`) | 2.190 / chưa có | 0 | — | 0,00% | 0 |

#### TikTok

Nguồn TikTok không kèm ad set/ad và không có Tần suất.

| Camp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 `huonglnq_6/11` | 09/11 | 400.000 | 3.153 | 126.863 | 1,40% | 44 | 63,64% | 8,88 | 28 | 14.286 |
| | 10/11 | 400.000 | 3.085 | 129.660 | 1,46% | 45 | 42,22% | 6,16 | 19 | 21.053 |
| | Δ% | 0,0% | −2,2% | +2,2% | +4,6% | +2,3% | −33,7% | −30,6% | −32,1% | +47,4% |
| T2 `claude_4/11` | 09/11 | 500.986 | 1.560 | 321.145 | 3,21% | 50 | 52,00% | 16,67 | 26 | 19.269 |
| | 10/11 | 500.226 | 2.130 | 234.848 | 2,07% | 44 | 47,73% | 9,86 | 21 | 23.820 |
| | Δ% | −0,2% | +36,5% | −26,9% | −35,5% | −12,0% | −8,2% | −40,8% | −19,2% | +23,6% |
| T3 `huonglnq_3/11` (…6482) | 09/11 | 200.300 | 423 | 473.522 | 4,02% | 17 | 58,82% | 23,64 | 10 | 20.030 |
| | 10/11 | 201.986 | 322 | 627.286 | 5,59% | 18 | 83,33% | 46,58 | 15 | 13.466 |
| | Δ% | +0,8% | −23,9% | +32,5% | +39,1% | +5,9% | +41,7% | +97,0% | +50,0% | −32,8% |
| T4 `huonglnq_26/10` | 09/11 | 500.390 | 3.409 | 146.785 | 1,23% | 42 | 42,86% | 5,28 | 18 | 27.799 |
| | 10/11 | 505.619 | 2.834 | 178.412 | 1,45% | 41 | 39,02% | 5,65 | 16 | 31.601 |
| | Δ% | +1,0% | −16,9% | +21,5% | +17,5% | −2,4% | −9,0% | +6,9% | −11,1% | +13,7% |
| T5 `claude_9/11` | 09/11 | 189.917 | 1.527 | 124.373 | 0,79% | 12 | 25,00% | 1,97 | 3 | 63.306 |
| | 10/11 | 210.113 | 2.189 | 95.986 | 0,69% | 15 | 20,00% | 1,37 | 3 | 70.038 |
| | Δ% | +10,6% | +43,4% | −22,8% | −12,8% | +25,0% | −20,0% | −30,3% | 0,0% | +10,6% |
| T6 `claude_9/11_colorpeek` | 09/11 | 24.180 | 144 | 167.917 | 2,08% | 3 | 0,00% | 0,00 | 0 | — |
| | 10/11 | 250.000 | 6.810 | 36.711 | 0,68% | 46 | 10,87% | 0,73 | 5 | 50.000 |
| | Δ% | +934,0% | +4.629,2% | −78,1% | −67,6% | +1.433,3% | từ 0 | từ 0 | từ 0 | chưa có kỳ so sánh |
| T11 `huonglnq_21/10` (DISABLE) | 09/11 | 337.422 | 1.173 | 287.657 | 1,36% | 16 | 43,75% | 5,97 | 7 | 48.203 |
| | 10/11 | 0 | 0 | — | — | 0 | — | — | 5 (số tổng của network) | — |
| | Δ% | −100% | −100% | — | — | −100% | — | — | −28,6% | — |
| T7 `claude_10/11_other` | 10/11 | 47.803 | 103 | 464.107 | 2,91% | 3 | 0,00% | 0,00 | 0 | — |
| T8 `claude_10/11_cuteanimal` | 10/11 | 21.560 | 80 | 269.500 | 2,50% | 2 | 0,00% | 0,00 | 0 | — |
| T9 `claude_10/11_christmas` | 10/11 | 55.693 | 88 | 632.875 | 4,55% | 4 | 25,00% | 11,36 | 1 | 55.693 |
| T10 `claude_10/11_timelapse` | 10/11 | 50.117 | 73 | 686.534 | 2,74% | 2 | 0,00% | 0,00 | 0 | — |

T7–T10 tạo ngày 10/11 nên chưa có kỳ so sánh. T12 (DISABLE, …6113): 0 cả hai ngày.

#### AppLovin

Nguồn AppLovin không kèm ad set/ad và không có Tần suất.

| Camp | Dòng | Spend | Hiển thị | CPM | CTR | Clicks | cvr | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 (c652…) | 09/11 | 178.655 | 97 | 1.842.945 | 86,60% | 84 | 3,57% | 30,93 | 3 | 59.552 |
| | 10/11 | 189.421 | 96 | 1.972.130 | 92,71% | 89 | 1,12% | 10,42 | 1 | 189.421 |
| | Δ% | +6,0% | −1,0% | +7,0% | +7,1% | +6,0% | −68,6% | −66,3% | −66,7% | +218,1% |
| A2 (5898…) | 09/11 | 202.493 | 152 | 1.331.842 | 88,16% | 134 | 3,73% | 32,90 | 5 | 40.499 |
| | 10/11 | 192.497 | 111 | 1.733.752 | 86,49% | 96 | 1,04% | 9,01 | 1 | 192.497 |
| | Δ% | −4,9% | −27,0% | +30,2% | −1,9% | −28,4% | −72,1% | −72,6% | −80,0% | +375,3% |
| A3 (1dad…) | 09/11 | 178.143 | 122 | 1.459.233 | 87,70% | 107 | 1,87% | 16,39 | 2 | 89.072 |
| | 10/11 | 185.063 | 167 | 1.108.074 | 95,21% | 159 | 0,63% | 5,99 | 1 | 185.063 |
| | Δ% | +3,9% | +36,9% | −24,1% | +8,6% | +48,6% | −66,3% | −63,5% | −50,0% | +107,8% |
| **Tổng AppLovin** | 09/11 | 559.291 | 371 | ≈1.507.520 | 87,60% | 325 | 3,08% | 26,95 | 10 | 55.929 |
| | 10/11 | 566.981 | 374 | ≈1.515.990 | 91,98% | 344 | 0,87% | 8,02 | 3 | 188.994 |
| | Δ% | +1,4% | +0,8% | +0,6% | +5,0% | +5,8% | −71,7% | −70,2% | −70,0% | +237,9% |

A4: 0 cả hai ngày và 0 trong last7.

#### Chất lượng người dùng (GA4)

Ngày 10/11 so với 09/11. Retention D1 của ngày t = người cài ngày t−1 còn mở app ở t (ngày 10/11 = cohort cài 09/11); D3 = cohort t−3 (ngày 10/11 = cohort 07/11). Δ% là thay đổi tương đối.

| Chỉ số | US · iOS 10/11 | US · iOS 09/11 | Δ% | Toàn app 10/11 | Toàn app 09/11 | Δ% |
|---|---|---|---|---|---|---|
| Retention D1 | 15,77% | 23,87% | −34,0% | 15,25% | 20,85% | −26,9% |
| n cohort D1 | 222 | 222 | | 459 | 542 | |
| Retention D3 | 6,31% | 5,59% | +12,8% | 6,63% | 5,01% | +32,3% |
| n cohort D3 | 206 | 143 | | 573 | 459 | |
| Event/user | 369,06 | 427,63 | −13,7% | 287,80 | 333,01 | −13,6% |
| Session/user | 1,234 | 1,267 | −2,6% | 0,968 | 1,008 | −3,9% |
| Phút/user | 13,32 | 16,08 | −17,2% | 10,04 | 11,32 | −11,3% |
| Phút/session | 10,80 | 12,69 | −14,9% | 10,37 | 11,23 | −7,6% |
| Active users | 488 | 528 | −7,6% | 1.598 | 1.688 | −5,3% |

Mọi cohort ≥ 100 nên đọc được, không có ô "n nhỏ, chưa kết luận". `ga4_note` rỗng.

### 2.2 Vấn đề

**P1 — AppLovin: CPI 188.994, +237,9% (55.929 → 188.994), Install 10 → 3.** Tách CPI = CPM ÷ ipm: CPM đi ngang (+0,6%: ≈1.507.520 → ≈1.515.990), CTR +5,0% (87,60% → 91,98%), còn cvr (cài/click) 3,08% → 0,87% (−71,7%) nên ipm 26,95 → 8,02 (−70,2%). Yếu tố kéo là chuyển đổi sau click, không phải giá hiển thị. So `last7` của chính camp (CPI chung 59.151, n = 74 Install): A1 189.421 vs 58.324 (+224,8%), A2 192.497 vs 52.947 (+263,6%), A3 185.063 vs 69.450 (+166,5%); cvr tổng last7 74 Install / 2.622 click = 2,82% so 0,87% hôm nay. n nhỏ: mỗi camp chỉ 1 Install trong ngày, nhưng cả 3/3 camp cùng chiều nên không phải một camp lẻ. `sales_vnd_7d` tham khảo: A1 25.632, A2 128.160, A3 25.632 VND trên chi 7 ngày 1.399.767 / 1.588.418 / 1.389.001. Chi/ngày mỗi camp 185.063–192.497 = $7,2–7,5 (< $10).

**P1 — Meta, camp Claude: CPI cộng dồn vượt mốc 47.493 (kiểm lại từng cờ, đều đúng số).** M7 77.377 = 163% (n = 41); M5 88.303 = 186% (n = 28); M4 70.502 = 148% (n = 1, chưa đủ mẫu); M6 258.543 = 544% (n = 2, chưa đủ mẫu); M8 169.294 = 356% (n = 2, chưa đủ mẫu). Ad set `Night ver` (M7) 62.871 = 132% (n = 31) — vượt ngưỡng 130%. Nhóm Claude chi 894.798 = 53,0% Spend Meta nhưng chỉ 8/30 Install (26,7%): CPI nhóm 111.850 = 235,5% mốc, so nhóm người khác lên (M9 + M10) 792.783 / 22 Install = 36.036 = 75,9% mốc. Đây là tương quan — hai nhóm khác ngày chạy, đối tượng, creative — chưa tách được nguyên nhân.
- M7 CPI ngày −21,1% (92.717 → 73.166): CPM −0,5%, ipm +26,1% (CTR −24,3%, cvr +66,7% với 5–6 Install nên cvr dao động lớn). Ad `2910_santa-christmas-fireplace-2` kéo xuống: chi 140.608 = 55,4% ad set `Night ver`, 4/5 Install, CPI 35.152 (hôm trước 71.980). Ad `2910_bear-beanbag-laptop-2` (trạng thái PAUSED) kéo lên: chi 99.612 = 39,2% ad set, 1 Install, CPI 99.612.
- Ad set `Day ver` (PAUSED) vẫn ghi nhận chi 111.853 trong ngày, 0 Install; ad `1910_bunny-bear-sofa` chiếm 61.118 (54,6%), 0 Install.
- M5 (PAUSED) CPI +28,2% (114.289 → 146.499): CPM −1,8%, ipm −23,4% — CTR +74,2% nhưng cvr −56,0% (22,73% → 10,00%); Install 5 → 2. Ad `Brush` (ad set `Top 3 CTR link`) chi 145.729, 0 Install (hôm trước 333.754, 3 Install).

**P2 — Meta tổng: Spend −23,5%, CPI −10,7% (63.008 → 56.253).** Spend giảm chủ yếu ở M5 (−278.447), M7 (−190.472), M9 (−139.357), M10 (−86.952), M6 (−58.454); bù một phần bằng camp mới M1–M4 (+235.970). Kéo CPI xuống: M10 CPI −30,0% (CPM +8,4% nhưng ipm +54,9%: cvr +48,5%, CTR +4,3%; Install 11 → 13, n nhỏ); M9 CPI −2,7% (CPM +7,2% gần bằng ipm +10,3%; CTR +33,0% bù cvr −17,1%). Chi tập trung 1 ad: M9 `Brush` 96,3% Spend camp (9/9 Install), M10 `Thỏ xem phim` 97,1% (12/13 Install, CPI 33.749).

**P2 — TikTok: CPI +12,8% (23.404 → 26.390), Install 92 → 85; so `last7` (29.507) vẫn tốt hơn: ngày = 89,4% last7.** Camp kéo lên: T1 CPI +47,4% (cvr −33,7%, ipm −30,6%; CPM +2,2%; so last7 20.613 chỉ +2,1%, nghĩa là ngày 09/11 là ngày CPI thấp bất thường); T2 +23,6% (CTR −35,5%, ipm −40,8%, CPM −26,9% bù một phần; so last7 94,4%); T4 +13,7% (CPM +21,5% là yếu tố chính, ipm +6,9%; so last7 106,8%). Kéo xuống: T3 CPI −32,8% (ipm +97,0%, nhưng cvr 83,33% = 15 Install/18 click so last7 45,45%, n = 15 — cần theo dõi). T6 `colorpeek`: Spend +934,0% (24.180 → 250.000), hiển thị ×47, CPM 36.711 (−78,1%) nhưng CTR 0,68%, 5 Install, CPI 50.000 (last7 54.836, n = 5, chưa đủ mẫu). T5 `claude_9/11`: CTR 0,69% (−12,8%), ipm −30,3%, CPI 70.038 (+10,6%), n = 3 Install. 4 camp mới 10/11 (T7–T10): chi 175.173, 1 Install, chỉ 73–103 hiển thị/camp nên CPM 269.500–686.534 chưa đọc được.

**P2 — 15 ad đang bật nhưng 0 hiển thị trong ngày (cờ P2, đã kiểm).** 9 ad ở camp Claude 10/11 (M1 6 ad, M2 3 ad), 1 ad ở M7 (`2910_cat-bunny-tea`), 5 ad người khác lên (M9 `5 brushes`, `Winter Camping`; M10 `Thỏ ngủ`, `Pink house 2`, `Gấu xanh`). Chi dồn vào ít ad: M2 `2910_christmas-bear-fireplace` 35.268 = 65,8% Spend camp.

**P3 — Chất lượng người dùng (GA4).** US · iOS: D1 15,77% (n = 222) vs 23,87% hôm trước (−34,0%), nhưng ngày 09/11 là cao nhất trong 7 ngày (04–10/11: 15,64%–23,87%) nên 15,77% gần đáy dải chứ không thấp bất thường; D3 6,31% (n = 206) +12,8%. Event/user 369,06 (−13,7%), Session/user 1,234 (−2,6%), Phút/user 13,32 (−17,2%), Phút/session 10,80 (−14,9%) đều thấp nhất 7 ngày ở US · iOS; active users 488 (−7,6%). Toàn app cùng chiều (D1 −26,9%, Phút/user −11,3%). Cohort D1 (cài ngày 09/11) có 137 Install paid: TikTok 92 (67,2%), Meta 35 (25,5%), AppLovin 10 (7,3%); GA4 không kèm nguồn nên chưa quy retention về network, chưa suy nhân quả.

**Network kéo/giữ chung cuộc ngày 10/11:** CPI tổng +6,2% (35.897 → 38.115) do AppLovin: bỏ AppLovin thì CPI Meta + TikTok 34.180 vs 34.319 hôm trước (−0,4%, đi ngang). TikTok giữ 72,0% Install (85/118) với 49,9% Spend; Meta giảm Spend nhưng CPI cải thiện; AppLovin chiếm 12,6% Spend và 2,5% Install (3/118).

### 2.3 Đề xuất hướng tối ưu tiếp theo

**Trạng thái camp (theo trường `status` và chi trong dữ liệu; chưa gọi lại MCP):** *Đang chạy* — Meta M1, M2, M3, M4, M7 (ad set `Night ver` ACTIVE; `Day ver` PAUSED), M9, M10; TikTok 10 camp ENABLE có chi (T1–T10); AppLovin A1–A3 (có chi ngày 10/11 và 09/11). *Đã tắt* — Meta M5, M6, M8 (PAUSED; M5, M6 vẫn ghi nhận chi ngày 10/11 và 09/11); TikTok T11 (`21/10`), T12 (`3/11` …6113) DISABLE; AppLovin A4 (không chi 7 ngày).

#### (a) Campaign

| P | Network · camp | Đề xuất (chờ duyệt, chưa thực thi) | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | Meta (Claude) · M7 ad set `Night ver` | TẮT ad set (camp M7 chỉ còn ad set này đang chạy) | CPI cộng dồn 62.871 = 132% mốc 47.493 (ngưỡng 130%, n = 31); camp 163% (n = 41); CPI ngày 10/11 50.795 = 107% mốc nhưng n = 5 | Dừng chi ≈254.000/ngày ở mức CPI > mốc; CPI Meta tổng ≤ 47.493 |
| P2 | Meta · M10 `anhdm_22/9` | TĂNG ngân sách 400.000 → 480.000 (+20%, ≤ trần 1.000.000) | CPI cộng dồn 39.096 = 82% mốc (n = 807), chi 416.979 = 104% ngân sách; lưu ý CPI 14 ngày của camp 48.176 = 101% mốc (n = 120), kiểm lại 12/11 | CPI giữ ≤ 47.493, Install/ngày tăng ≈ +20% |
| P3 | Meta · M9 `huonglnq_26/10_IGreel` | GIỮ 400.000 | CPI cộng dồn 47.827 = 100,7% mốc (n = 74): không ≤ 90% để tăng, không > 130% để giảm | CPI ≈ 47.493 |
| P2 | TikTok · T3 `huonglnq_3/11` (…6482) | TĂNG +20% so mức chi/ngày gần nhất 201.986 (≈242.000/ngày) | CPI ngày 13.466 = 48% `last7` 28.023 (≤ 90%, n `last7` = 50); cvr 83,33% cao bất thường nên kiểm lại 12/11 | CPI ≤ 28.023; Install ≈ +20% |
| P3 | TikTok · T1, T2, T4 | GIỮ | CPI ngày = 102,1% / 94,4% / 106,8% `last7` (không ≤ 90%, không > 130%) | CPI ≈ `last7` (20.613 / 25.238 / 29.601) |
| P3 | TikTok · T5, T6, T7–T10 | GIỮ, kiểm lại 12/11 | `last7` n = 6 / 5 / 0–1 Install: chưa đủ mẫu (< 10); chưa có ngân sách đặt trong dữ liệu | Đủ ≥ 10 Install để xét |
| P2 | AppLovin · A1–A3 | GIỮ ngân sách, không giảm, không tăng | Chi/ngày $7,2–7,5 ≤ $10 nên không giảm; CPI ngày > 90% `last7` nên không tăng (A1 325%, A2 364%, A3 266% so `last7`) | CPI về ≈ 59.151 khi cvr hồi |
| — | Meta · M5, M6, M8 (PAUSED) | Chỉ nêu điều kiện bật lại: CPI cộng dồn ≤ 61.741 (130% mốc) với n ≥ 10 Install | Hiện 88.303 (n = 28) / 258.543 (n = 2) / 169.294 (n = 2) | — |
| — | TikTok · T11, T12 (DISABLE) | Chỉ nêu điều kiện bật lại: CPI ≤ `last7` của chính camp với n ≥ 10 | `last7` 39.797 (n = 59) / 65.828 (n = 6) | — |

Chẩn đoán AppLovin theo CPI = CPM ÷ ipm: CPM không phải nguyên nhân (+0,6%), ipm giảm vì cvr nên hướng xử lý là creative (mục b), không phải bid/đối tượng.

#### (b) Creative asset

| P | Network · camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | Meta (Claude) · M2 `Video seeding` | THÊM 1 biến thể (đổi hook 3 giây đầu) của concept `santa-christmas-fireplace` | Ad `2910_santa-christmas-fireplace-2` (M7) CPI cộng dồn 35.486 = 75% mốc (n = 11), ngày 10/11 4 Install | CPI ≤ 47.493 sau ≥ 10 Install |
| P3 | Meta (Claude) · M1, M2, M3, M4 | GIỮ toàn bộ creative, kiểm lại 12/11 | Ngày 1, 0–1 Install, Tần suất 1,05–1,13 (< 2,5); chưa đủ mẫu để tắt/đổi | Có Install đầu tiên để xét ngưỡng |
| P2 | Meta · M9 `IGreel` (nhóm còn lại) | TẮT ad `Color peek` và ad `5 brushes`, `Winter Camping`; THÊM 2 biến thể của `Brush` | `Color peek` CPI cộng dồn 72.817 = 153% mốc (n = 3); 2 ad kia 0 hiển thị; `Brush` chiếm 96,3% Spend, CPI 40.223 | Phân phối bớt tập trung; CPI ≤ 47.493 |
| P2 | Meta · M10 `anhdm` (chỉ bật/tắt) | TẮT ad `Mèo đêm`; xem xét TẮT `Thỏ ngủ`, `Gấu xanh` | `Mèo đêm` CPI cộng dồn 76.759 = 162% mốc (n = 6); `Thỏ ngủ` 212.358 với 1 Install, `Gấu xanh` 60.784 với 0 Install, cả hai 0 hiển thị (mẫu nhỏ) | Chi dồn vào `Thỏ xem phim` (CPI 33.749) |
| P2 | TikTok · T5, T6 | ĐỔI hoặc THÊM creative: hook đầu video để nâng CTR | CTR 0,69% / 0,68% so T1 1,46%, T2 2,07%, T4 1,45%; T5 CPI 70.038 (n = 3) | CTR ≥ 1,4%, ipm tăng, CPI ≤ `last7` |
| P2 | AppLovin · A1–A3 | THÊM 1 biến thể playable/định dạng song song (vd. playable winter đã dựng, commit `b17d1139`), giữ 3 camp hiện tại | cvr 0,63–1,12% so `last7` 2,27–3,75% (−56% đến −72%); CPM không là nguyên nhân; chưa có số theo creative AppLovin | cvr về ≥ 2,5%, CPI ≤ 59.151 |

---

## 3. Tổng kết

- **Ngày 10/11 so với 09/11:** tổng 4.497.679 chi (−8,5%), 118 Install (−13,9%), CPI 38.115 (+6,2%). Meta tốt hơn (CPI −10,7%, 56.253), TikTok xấu hơn nhẹ (CPI +12,8%, 26.390, vẫn = 89,4% `last7`), AppLovin xấu nhất (CPI +237,9%, 3 Install).
- **Vấn đề lớn nhất:** AppLovin cvr −71,7% (CPM đi ngang) kéo CPI tổng; bỏ AppLovin thì CPI Meta + TikTok đi ngang (−0,4%). Meta camp Claude CPI cộng dồn 148%–544% mốc, nhóm Claude 53,0% Spend nhưng 26,7% Install.
- **Chất lượng người dùng:** D1 US · iOS 15,77% (−34,0%, từ mức đỉnh 7 ngày), Phút/user −17,2%; D3 +12,8%.
- **Cần duyệt hôm nay:** tắt ad set `Night ver` (M7); tăng M10 +20% (480.000) và TikTok T3 +20%; tắt ad `Color peek` (M9), `Mèo đêm` (M10); thêm creative AppLovin và TikTok T5, T6.

---

## 4. Camp do Claude lên

Có 8 camp Meta do Claude lên (M1–M8); 5 camp đang ACTIVE (M1, M2, M3, M4, M7), 3 camp PAUSED (M5, M6, M8). Mốc baseline = 47.493 (n = 193 Install). Ngân sách ngày ở cấp camp (ad set M1–M4 dùng ngân sách camp).

### (a) Bảng camp → ad set → ad

| Cấp | Tên | Trạng thái | Bắt đầu | Ngân sách ngày | Spend 10/11 | Install 10/11 | CPI 10/11 | Spend cộng dồn | Install cộng dồn | CPI cộng dồn (so mốc, n) |
|---|---|---|---|---|---|---|---|---|---|---|
| Camp M1 | `claude_10/11_Cuteanimal` | ACTIVE | 10/11 | 100.000 (camp) | 56.548 | 0 | — | 56.548 | 0 | chưa có (n = 0) |
| Ad set | `Video seeding` | ACTIVE | 10/11 | dùng ngân sách camp | 25.180 | 0 | — | 25.180 | 0 | chưa có (n = 0) |
| Ad | `0411_cat-love-yourself` | ACTIVE | 10/11 | — | 17.421 | 0 | — | 17.421 | 0 | chưa có (n = 0) |
| Ad | `0611_pig-tucking-bed` | ACTIVE | 10/11 | — | 7.759 | 0 | — | 7.759 | 0 | chưa có (n = 0) |
| Ad set | `Timelapse` | ACTIVE | 10/11 | dùng ngân sách camp | 31.368 | 0 | — | 31.368 | 0 | chưa có (n = 0) |
| Ad | `0411_pig-tucking-bed` | ACTIVE | 10/11 | — | 8.775 | 0 | — | 8.775 | 0 | chưa có (n = 0) |
| Ad | `0211_cat-love-yourself` | ACTIVE | 10/11 | — | 7.012 | 0 | — | 7.012 | 0 | chưa có (n = 0) |
| Ad | 15 ad còn lại (6 ad 0 hiển thị) | ACTIVE | 10/11 | — | 15.581 | 0 | — | 15.581 | 0 | chưa có (n = 0) |
| Camp M2 | `claude_10/11_Christmas` | ACTIVE | 10/11 | 100.000 (camp) | 53.611 | 0 | — | 53.611 | 0 | chưa có (n = 0) |
| Ad set | `Video seeding` | ACTIVE | 10/11 | dùng ngân sách camp | 43.711 | 0 | — | 43.711 | 0 | chưa có (n = 0) |
| Ad | `2910_christmas-bear-fireplace` | ACTIVE | 10/11 | — | 35.268 | 0 | — | 35.268 | 0 | chưa có (n = 0) |
| Ad | `0411_santa-christmas-fireplace` | ACTIVE | 10/11 | — | 6.324 | 0 | — | 6.324 | 0 | chưa có (n = 0) |
| Ad set | `Timelapse` | ACTIVE | 10/11 | dùng ngân sách camp | 9.900 | 0 | — | 9.900 | 0 | chưa có (n = 0) |
| Camp M3 | `claude_10/11_Otherstyles` | ACTIVE | 10/11 | 100.000 (camp) | 55.309 | 0 | — | 55.309 | 0 | chưa có (n = 0) |
| Ad set | `Video` | ACTIVE | 10/11 | dùng ngân sách camp | 53.119 | 0 | — | 53.119 | 0 | chưa có (n = 0) |
| Ad | `0411_fire-flame-tutorial` | ACTIVE | 10/11 | — | 28.617 | 0 | — | 28.617 | 0 | chưa có (n = 0) |
| Ad | `2810_girl-coloring-cat` | ACTIVE | 10/11 | — | 16.901 | 0 | — | 16.901 | 0 | chưa có (n = 0) |
| Ad | `0411_girl-basket-plants` | ACTIVE | 10/11 | — | 7.601 | 0 | — | 7.601 | 0 | chưa có (n = 0) |
| Ad set | `Timelapse` | ACTIVE | 10/11 | dùng ngân sách camp | 2.190 | 0 | — | 2.190 | 0 | chưa có (n = 0) |
| Camp M4 | `claude_9/11` | ACTIVE | 09/11 (chi từ 10/11) | 100.000 (camp) | 70.502 | 1 | 70.502 | 70.502 | 1 | 148% (n = 1, chưa đủ mẫu) |
| Ad set | `new hook test` | ACTIVE | 09/11 | dùng ngân sách camp | 70.502 | 1 | 70.502 | 70.502 | 1 | 148% (n = 1) |
| Ad | `0911_christmas-bear-fireplace` | ACTIVE | 09/11 | — | 33.852 | 1 | 33.852 | 33.852 | 1 | 71% (n = 1) |
| Ad | `0911_reindeer-sleigh-ride` | ACTIVE | 09/11 | — | 27.959 | 0 | — | 27.959 | 0 | chưa có (n = 0) |
| Ad | `0911_bunny-dog-stockings` | ACTIVE | 09/11 | — | 8.691 | 0 | — | 8.691 | 0 | chưa có (n = 0) |
| Camp M7 | `claude_2/11` | ACTIVE | 02/11 | 300.000 | 365.830 | 5 | 73.166 | 3.172.470 | 41 | 163% (n = 41) |
| Ad set | `Night ver` | ACTIVE | 02/11 | 300.000 | 253.977 | 5 | 50.795 | 1.948.988 | 31 | 132% (n = 31) |
| Ad | `2910_santa-christmas-fireplace-2` | ACTIVE | 02/11 | — | 140.608 | 4 | 35.152 | 390.348 | 11 | 75% (n = 11) |
| Ad | `2910_bear-beanbag-laptop-2` | PAUSED | 02/11 | — | 99.612 | 1 | 99.612 | 1.372.156 | 16 | 181% (n = 16) |
| Ad | `2910_christmas-living-room` | ACTIVE | 02/11 | — | 8.983 | 0 | — | 93.405 | 2 | 98% (n = 2, chưa đủ mẫu) |
| Ad | `2910_bear-beanbag-laptop` | ACTIVE | 02/11 | — | 2.405 | 0 | — | 41.915 | 1 | 88% (n = 1) |
| Ad | `2910_santa-christmas-fireplace` | ACTIVE | 02/11 | — | 2.369 | 0 | — | 50.878 | 1 | 107% (n = 1) |
| Ad | `2910_cat-bunny-tea` | ACTIVE | 02/11 | — | 0 | 0 | — | 286 | 0 | chưa có (n = 0) |
| Ad set | `Day ver` | PAUSED | 02/11 | 150.000 | 111.853 | 0 | — | 1.223.482 | 10 | 258% (n = 10) |
| Camp M5 | `claude_5/11` | PAUSED | 05/11 | 0 (camp); ad set 300.000 + 200.000 | 292.998 | 2 | 146.499 | 2.472.495 | 28 | 186% (n = 28) |
| Ad set | `Top 3 CTR link 7 ngày` | PAUSED | 05/11 | 300.000 | 177.343 | 0 | — | 1.475.638 | 17 | 183% (n = 17) |
| Ad set | `Top creative` | PAUSED | 05/11 | 200.000 | 115.655 | 2 | 57.828 | 996.857 | 11 | 191% (n = 11) |
| Camp M6 | `claude_4/11` (= ad set `Color peek`) | PAUSED | 04/11 | 100.000 | 0 | 0 | — | 517.086 | 2 | 544% (n = 2, chưa đủ mẫu) |
| Camp M8 | `claude_27/10` | PAUSED | 27/10 | 100.000 | 0 | 0 | — | 338.588 | 2 | 356% (n = 2, chưa đủ mẫu) |

Ghi chú bảng: ad `2910_bear-beanbag-laptop-2` (M7) đang ở trạng thái PAUSED nhưng dữ liệu vẫn ghi nhận chi 99.612 trong ngày 10/11 (chưa có bản ghi thời điểm đổi trạng thái). M4 có ngày bắt đầu 09/11 nhưng chi ngày 09/11 = 0 nên cộng dồn = ngày 10/11.

### (b) Action tiếp theo (đề xuất chờ duyệt, chưa thực thi)

1. **ĐỐI TƯỢNG:** M7 `US_AA_ios_claude_2/11` · ad set `Night ver` · **HÀNH ĐỘNG:** TẮT ad set (camp M7 không còn ad set nào chạy) · **LÝ DO:** CPI cộng dồn 62.871 = 132% mốc 47.493, ngưỡng 130%, n = 31 Install; camp 163% (n = 41). CPI ngày 10/11 là 50.795 = 107% mốc nhưng n = 5 (nhỏ) · **KỲ VỌNG + KIỂM LẠI:** dừng chi ≈254.000/ngày ở mức CPI cao hơn mốc; nếu người duyệt chọn giữ, kiểm lại 12/11 và tắt nếu CPI cộng dồn vẫn > 130% mốc.
2. **ĐỐI TƯỢNG:** M7 · ad `2910_santa-christmas-fireplace-2` · **HÀNH ĐỘNG:** GIỮ ad, đưa concept sang M2 `Video seeding` dưới dạng biến thể (xem mục 2.3 b) · **LÝ DO:** CPI cộng dồn 35.486 = 75% mốc, n = 11 Install (≥ 3), chi ngày 140.608 = 55,4% ad set · **KỲ VỌNG + KIỂM LẠI:** CPI biến thể ≤ 47.493, kiểm lại sau ≥ 10 Install.
3. **ĐỐI TƯỢNG:** M1, M2, M3 (`claude_10/11_*`, 3 camp ngày 1) · **HÀNH ĐỘNG:** GIỮ ngân sách 100.000/ngày mỗi camp · **LÝ DO:** chưa đủ mẫu — 0 Install, chi 56.548 / 53.611 / 55.309 = 56,5% / 53,6% / 55,3% ngân sách (trong dải 50%–125%), Tần suất 1,05–1,13 (< 2,5); ngưỡng "chi ≥ 2× ngân sách mà 0 Install" = 200.000 chưa chạm; ad set không đặt ngân sách riêng nên ngưỡng ad chia đều chưa áp được · **KỲ VỌNG + KIỂM LẠI:** 12/11 xem có Install đầu tiên; camp nào chi cộng dồn ≥ 200.000 mà 0 Install thì TẮT.
4. **ĐỐI TƯỢNG:** M1 (6 ad), M2 (3 ad), M7 ad `2910_cat-bunny-tea` — 10 ad đang bật 0 hiển thị (cờ P2) · **HÀNH ĐỘNG:** GIỮ; kiểm lại 12/11, ad nào vẫn 0 hiển thị 2 ngày liền thì TẮT hoặc thay creative · **LÝ DO:** M1, M2 ngày 1 nên chưa đủ căn cứ; chi dồn vào ad khác (M2 `2910_christmas-bear-fireplace` 35.268 = 65,8% Spend camp); M7 `2910_cat-bunny-tea` cộng dồn chỉ 286 chi · **KỲ VỌNG + KIỂM LẠI:** ngân sách không dồn vào ad không phân phối.
5. **ĐỐI TƯỢNG:** M4 `US_AA_ios_claude_9/11` · **HÀNH ĐỘNG:** GIỮ ngân sách 100.000, kiểm lại 12/11 · **LÝ DO:** CPI cộng dồn 70.502 = 148% mốc nhưng n = 1 Install, chưa đủ mẫu; chi 70,5% ngân sách; ad `0911_reindeer-sleigh-ride` chi 27.959, 0 Install, chưa chạm ngưỡng 2× phần chia đều (66.667) · **KỲ VỌNG + KIỂM LẠI:** 12/11 có ≥ 3 Install để xét CPI so mốc 47.493.
6. **ĐỐI TƯỢNG:** M5 `claude_5/11`, M6 `claude_4/11`, M8 `claude_27/10` (PAUSED) · **HÀNH ĐỘNG:** không đề xuất tắt/bật; điều kiện bật lại: CPI cộng dồn ≤ 61.741 (130% mốc) với n ≥ 10 Install, hoặc ad có ≥ 3 Install và CPI ≤ 47.493 · **LÝ DO:** hiện CPI cộng dồn 88.303 (n = 28) / 258.543 (n = 2) / 169.294 (n = 2) · **KỲ VỌNG + KIỂM LẠI:** không bật lại cho đến khi đạt điều kiện.
7. **Ngưỡng không chạm:** ĐỔI creative khi Tần suất > 2,5 — không camp Claude nào chạm (cao nhất 1,16); TĂNG ngân sách +20% (CPI ≤ 90% mốc và chi ≥ 80% ngân sách) — không camp/ad set Claude nào đủ (M7 `Night ver` chi 84,7% ngân sách nhưng CPI 132% mốc); ad bị DISAPPROVED/WITH_ISSUES — không có (trường `issues` rỗng).

---

## Note

- **Nguồn:** `camp_data_daily_2026-11-10.json` (Meta), `net_data_daily_2026-11-10.json` (TikTok, AppLovin), `quality_daily_2026-11-10.json` (GA4); đọc trực tiếp, không gọi mạng, không chạy script kéo số. Trạng thái camp lấy từ trường `status` trong dữ liệu, chưa kiểm lại qua MCP.
- **Tỷ giá AppLovin:** gốc USD, quy đổi 1 USD = 25.632 VND (nguồn `currency-api-jsdelivr`, ngày 2026-11-11), một tỷ giá cho cả ngày báo cáo, ngày trước và 7 ngày; chi tiêu AppLovin trong báo cáo là số quy đổi. Ngày AppLovin theo UTC. CTR AppLovin 86%–95% là số nguồn trả (Clicks gần bằng Hiển thị), chỉ so trong cùng network. CPI AppLovin tính lại = Spend ÷ Install trong báo cáo (lệch ≤ 0,2% so cột `cpi` của nguồn).
- **TikTok:** Install = số tổng của network; camp T11 chi 0 nhưng còn 5 Install, giữ nguyên trong tổng. Dữ liệu TikTok và AppLovin chưa có ngân sách đặt nên mọi đề xuất tăng TikTok ghi "+20% so mức chi/ngày gần nhất".
- **Mốc Meta:** CPI gộp 14 ngày 47.493 (n = 193, M9 + M10); CPI trung vị 47.273 chỉ để tham khảo. Mốc gồm chính M9 và M10 nên so CPI của hai camp này với mốc có phần tự tham chiếu.
- **Cỡ mẫu:** phần lớn camp dưới 10 Install/ngày; camp tạo 09/11–10/11 (M1–M4, T5–T10) ngày 1–2, chưa đủ mẫu để kết luận mạnh. Meta M4 có ngày bắt đầu 09/11 nhưng chi ngày 09/11 bằng 0.
- **GA4:** `ga4_note` rỗng; D1 ngày 10/11 là cohort cài 09/11, D3 là cohort 07/11; GA4 không kèm nguồn nên không quy được retention về network. Chưa có số theo creative cho TikTok và AppLovin.
