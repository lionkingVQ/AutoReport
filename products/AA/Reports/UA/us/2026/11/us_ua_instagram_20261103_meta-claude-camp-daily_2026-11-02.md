# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 02/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-03
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-02 so với ngày liền trước (2026-11-01) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_daily_2026-11-02.json` (Meta Ads, account `act_2284374015311688`) · `net_data_daily_2026-11-02.json` (TikTok Ads, AppLovin) · `quality_daily_2026-11-02.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. **Meta:** 6 camp trong tài khoản — **2 camp Claude lên** (M1 `US_AA_ios_claude_2/11` đang ACTIVE, ngày đầu; M2 `US_AA_ios_claude_27/10` đang PAUSED) và **4 camp người khác lên** (M3–M6, đang bật). **TikTok:** 4 camp ENABLE (T1, T3 đang chi; 2 camp `…3/11` tạo ngày 03/11 chưa chi) + 2 camp DISABLE (T2, AU). **AppLovin:** 4 camp (A1–A4). TikTok, AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq`, coi là camp người khác lên. Camp Claude **chưa đủ mẫu** (M1: 2 Install, ngày 1; M2: 2 Install từ lúc bắt đầu).

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 02/11 chi 2.304.124 VND (+2,6%), 59 Install (−4,8%), CPI chung 39.054 — xấu hơn ngày trước 7,8% (36.221). TikTok CPI 35.317 (+23,2%), Meta 37.826 (+9,8%), AppLovin 46.676 (−13,0%).
- **Nguyên nhân chính:** ipm giảm ở T1 (−42,8%), M5 (−32,6%), M3 (−53,1%) trong khi CPM đứng yên hoặc rẻ hơn — yếu tố là CTR/cvr, không phải giá hiển thị. AppLovin CPI giảm nhờ cvr +25,3%.
- **Cần quyết:** +20% ngân sách M6; giảm khoảng 20% AppLovin A2, A3; giữ M5 và test biến thể `Thỏ xem phim`; camp Claude M1: giữ, kiểm lại 03/11.
- **Rủi ro lớn nhất:** n nhỏ ở hầu hết camp (dưới 10 Install/ngày); M5 CPI 151% mốc; camp Claude M1 mới ngày 1 (n=2); GA4 chưa có số 02/11.

Quy ước: Δ% = 02/11 so với 01/11. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. n nhỏ = dưới 10 Install. Mọi số đều VND.

### Meta (5 camp có chi hoặc đang bật + 1 camp Claude PAUSED)

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_2/11` (Claude, ACTIVE) · 120249925806760372 | 105.856 | chưa có kỳ so sánh | 2 | chưa có kỳ so sánh | 52.928 | chưa có kỳ so sánh |
| M2 | `US_AA_ios_claude_27/10` (Claude, PAUSED) · 120249843078000372 | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| M3 | `US_AA_ios_huonglnq_26/10` · 120249827577410372 | 106.009 | −10,2% | 4 | −55,6% (9 → 4, n nhỏ) | 26.502 | +102,0% |
| M4 | `US_AA_ios_huonglnq_26/10_IGreel` · 120249827152230372 | 124.233 | −0,1% | 5 | 0% (n nhỏ) | 24.847 | −0,1% |
| M5 | `Test creative_AA_ios_huonglnq_15/10` · 120249683364420372 | 344.935 | +7,1% | 5 | −16,7% (6 → 5, n nhỏ) | 68.987 | +28,5% |
| M6 | `US_AA_ios_anhdm_22/9` · 120249366205810372 | 415.918 | −4,4% | 13 | +44,4% (9 → 13) | 31.994 | −33,8% |
| | **Tổng Meta** | **1.096.951** | **+9,8%** | **29** | **0% (29 → 29)** | **37.826** | **+9,8% (34.463 → 37.826)** |

Cộng dồn từ lúc bắt đầu (mốc baseline Meta = CPI gộp 14 ngày **45.585**, n = 329 Install, 4 camp không do Claude lên M3–M6, cửa sổ 20/10–02/11):

| Mã | Bắt đầu | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|
| M1 | 2026-11-02 | 105.856 | 2 | 52.928 | 116% (n=2, chưa đủ mẫu) |
| M2 | 2026-10-27 | 338.588 | 2 | 169.294 | 371% (n=2, chưa đủ mẫu) |
| M3 | 2026-10-26 | 749.367 | 23 | 32.581 | 71% (n=23) |
| M4 | 2026-10-26 | 773.335 | 20 | 38.667 | 85% (n=20) |
| M5 | 2026-10-15 | 5.643.461 | 151 | 37.374 | 82% (n=151) |
| M6 | 2026-09-22 | 28.268.328 | 740 | 38.200 | 84% (n=740) |
| | **Tổng Meta** | **35.878.935** | **938** | **38.250** | 84% |

### TikTok (Install là số tổng của network)

| Mã | Camp · ID | Trạng thái | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_26/10` · …0290 | ENABLE | 300.336 | 0,0% | 8 | −42,9% (14 → 8, n nhỏ) | 37.542 | +75,0% | 1.853.042 · 63 · 29.413 |
| T2 | `US_AA_ios_huonglnq_26/10` · …9969 | DISABLE | 0 | 0 → 0 | 1 | chưa có kỳ so sánh (ngày trước 0) | — (chi 0) | — | 813.976 · 23 · 35.390 |
| T3 | `US_AA_ios_huonglnq_21/10` · …9666 | ENABLE | 300.053 | −0,6% | 8 | +14,3% (7 → 8, n nhỏ) | 37.507 | −13,0% | 1.799.993 · 53 · 33.962 |
| T4 | `US_AA_ios_huonglnq_3/11` · …6113 | ENABLE (tạo 03/11) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 0 · 0 · — |
| T5 | `US_AA_ios_huonglnq_3/11` · …6482 | ENABLE (tạo 03/11) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 0 · 0 · — |
| T6 | `AU_AA_ios_huonglnq_22/10` · …8193 | DISABLE | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 234.341 · 1 · 234.341 |
| | **Tổng TikTok** | | **600.389** | **−0,3%** | **17** | **−19,0% (21 → 17)** | **35.317** | **+23,2% (28.673 → 35.317)** | 4.701.352 · 140 · 33.581 |

Install 17 của ngày gồm 1 Install ghi cho T2 (chi 0, số tổng của network).

### AppLovin (chi tiêu là số quy đổi từ USD; 1 USD = 25.744 VND, open-er-api, 2026-11-03)

3 camp trùng tên `US_AA_ios_huonglnq_19/10` (loại IAP_ROAS), 1 camp `…15/10`; phân biệt bằng 4 ký tự đầu của ID.

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` · c652… | 182.009 | −19,6% | 6 | −14,3% (7 → 6, n nhỏ) | 30.378 | −6,3% | 2.137.260 · 40 · 53.547 |
| A2 | `US_AA_ios_huonglnq_19/10` · 5898… | 209.041 | −2,2% | 3 | 0% (n nhỏ) | 69.766 | −2,2% | 2.180.252 · 25 · 87.272 |
| A3 | `US_AA_ios_huonglnq_19/10` · 1dad… | 215.734 | +5,7% | 4 | +100% (2 → 4, n nhỏ) | 54.062 | −47,0% | 2.007.768 · 26 · 77.232 |
| A4 | `US_AA_ios_huonglnq_15/10` · ff87… | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 119.967 · 0 · — |
| | **Tổng AppLovin** | **606.784** | **−5,8%** | **13** | **+8,3% (12 → 13)** | **46.676** | **−13,0% (53.676 → 46.676)** | 6.445.247 · 91 · 70.827 |

### Tổng 3 network (VND)

Tổng = Meta + `total_vnd_ex_meta` (TikTok + AppLovin). Cả 3 network đều có số ngày 02/11.

| Network | Spend | Tỷ trọng Spend | Δ% Spend | Install | Tỷ trọng Install | Δ% Install | CPI | Δ% CPI |
|---|---|---|---|---|---|---|---|---|
| Meta | 1.096.951 | 47,6% | +9,8% | 29 | 49,2% | 0% | 37.826 | +9,8% |
| TikTok | 600.389 | 26,1% | −0,3% | 17 | 28,8% | −19,0% | 35.317 | +23,2% |
| AppLovin | 606.784 | 26,3% | −5,8% | 13 | 22,0% | +8,3% | 46.676 | −13,0% |
| **Tổng 3 network** | **2.304.124** | 100% | **+2,6% (2.245.683 → 2.304.124)** | **59** | 100% | **−4,8% (62 → 59)** | **39.054** | **+7,8% (36.221 → 39.054)** |
| *Tổng ex-Meta (TikTok + AppLovin)* | 1.207.173 | — | −3,1% | 30 | — | −9,1% (33 → 30) | 40.239 | +6,5% |
| *Tổng ex-Meta, last7* | 11.146.599 | — | — | 231 | — | — | 48.254 | — |

Tỷ trọng Spend ngày trước: Meta 44,5% · TikTok 26,8% · AppLovin 28,7%. Last7 chỉ có cho TikTok/AppLovin (Meta không kèm last7), nên không có last7 cho tổng 3 network.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Cột Δ% = 02/11 so với 01/11. CTR, cvr theo %; cvr = Install/Clicks; ipm = Install/1.000 hiển thị. Tần suất chỉ Meta có (TikTok, AppLovin: nguồn không kèm).

#### Meta

**Cấp camp.** M2 (`US_AA_ios_claude_27/10`) PAUSED: mọi chỉ số ngày 02/11 và 01/11 bằng 0 — camp đã tắt, không phải Meta chưa trả số (cộng dồn 338.588 Spend, 1.464 hiển thị, 15 clicks, 2 Install).

M1 — `US_AA_ios_claude_2/11` (Claude, ngày 1; ngày trước chưa chạy nên chưa có kỳ so sánh)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 105.856 | 0 | chưa có kỳ so sánh |
| Hiển thị | 468 | 0 | chưa có kỳ so sánh |
| CPM | 226.188 | — | chưa có kỳ so sánh |
| CTR | 1,709% | — | chưa có kỳ so sánh |
| Clicks | 8 | 0 | chưa có kỳ so sánh |
| cvr (cài/click) | 25,00% | — | chưa có kỳ so sánh |
| ipm | 4,274 | — | chưa có kỳ so sánh |
| Install | 2 | 0 | chưa có kỳ so sánh (n nhỏ) |
| CPI | 52.928 | — | chưa có kỳ so sánh |
| Tần suất | 1,144 | — | chưa có kỳ so sánh |

M3 — `US_AA_ios_huonglnq_26/10`

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 106.009 | 118.065 | −10,2% |
| Hiển thị | 622 | 657 | −5,3% |
| CPM | 170.432 | 179.703 | −5,2% |
| CTR | 1,768% | 2,283% | −22,5% |
| Clicks | 11 | 15 | −26,7% |
| cvr (cài/click) | 36,36% | 60,00% | −39,4% |
| ipm | 6,431 | 13,699 | −53,1% |
| Install | 4 | 9 | −55,6% (n nhỏ) |
| CPI | 26.502 | 13.118 | +102,0% |
| Tần suất | 1,018 | 1,012 | +0,6% |

M4 — `US_AA_ios_huonglnq_26/10_IGreel`

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 124.233 | 124.313 | −0,1% |
| Hiển thị | 564 | 512 | +10,2% |
| CPM | 220.271 | 242.799 | −9,3% |
| CTR | 3,014% | 1,758% | +71,5% |
| Clicks | 17 | 9 | +88,9% |
| cvr (cài/click) | 29,41% | 55,56% | −47,1% |
| ipm | 8,865 | 9,766 | −9,2% |
| Install | 5 | 5 | 0% (n nhỏ) |
| CPI | 24.847 | 24.863 | −0,1% |
| Tần suất | 1,133 | 1,143 | −0,9% |

M5 — `Test creative_AA_ios_huonglnq_15/10`

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 344.935 | 322.024 | +7,1% |
| Hiển thị | 2.039 | 1.650 | +23,6% |
| CPM | 169.169 | 195.166 | −13,3% |
| CTR | 1,520% | 2,545% | −40,3% |
| Clicks | 31 | 42 | −26,2% |
| cvr (cài/click) | 16,13% | 14,29% | +12,9% |
| ipm | 2,452 | 3,636 | −32,6% |
| Install | 5 | 6 | −16,7% (n nhỏ) |
| CPI | 68.987 | 53.671 | +28,5% |
| Tần suất | 1,090 | 1,086 | +0,4% |

M6 — `US_AA_ios_anhdm_22/9`

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 415.918 | 435.027 | −4,4% |
| Hiển thị | 2.523 | 2.431 | +3,8% |
| CPM | 164.851 | 178.950 | −7,9% |
| CTR | 2,101% | 2,345% | −10,4% |
| Clicks | 53 | 57 | −7,0% |
| cvr (cài/click) | 24,53% | 15,79% | +55,4% |
| ipm | 5,153 | 3,702 | +39,2% |
| Install | 13 | 9 | +44,4% |
| CPI | 31.994 | 48.336 | −33,8% |
| Tần suất | 1,072 | 1,090 | −1,6% |

Tổng Meta (Tần suất không cộng được giữa các camp vì reach trùng nhau)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 1.096.951 | 999.429 | +9,8% |
| Hiển thị | 6.216 | 5.250 | +18,4% |
| CPM | 176.472 | 190.367 | −7,3% |
| CTR | 1,931% | 2,343% | −17,6% |
| Clicks | 120 | 123 | −2,4% |
| cvr (cài/click) | 24,17% | 23,58% | +2,5% |
| ipm | 4,666 | 5,524 | −15,5% |
| Install | 29 | 29 | 0% |
| CPI | 37.826 | 34.463 | +9,8% |

**Cấp ad set.** Chỉ M1 có 2 ad set cùng chi; M3, M4, M5, M6 mỗi camp chỉ có 1 ad set còn chi tiêu và số ad set trùng khớp số camp (đã kiểm Spend, Install, CPI từng cặp).

| Camp | Ad set | Ngân sách ngày | Spend 02/11 | Hiển thị | CPM | CTR | cvr | ipm | Install | CPI | Tần suất | Ngày trước |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | `Day ver` | 150.000 | 51.398 | 225 | 228.436 | 2,222% | 20,00% | 4,444 | 1 | 51.398 | 1,092 | chưa có kỳ so sánh |
| M1 | `Night ver` | 150.000 | 54.458 | 243 | 224.107 | 1,235% | 33,33% | 4,115 | 1 | 54.458 | 1,052 | chưa có kỳ so sánh |
| M2 | `Night ver`, `Day ver` (campaign PAUSED) | — | 0 / 0 | 0 | — | — | — | — | 0 / 0 | — | — | 0 / 0 (cộng dồn Night ver 250.984 · 2 Install · CPI 125.492; Day ver 87.604 · 0 Install) |
| M3 | `Cute animal_ Day ver` | camp 100.000 | 106.009 | 622 | 170.432 | 1,768% | 36,36% | 6,431 | 4 | 26.502 | 1,018 | = số camp |
| M4 | `IG Reel` | camp 100.000 | 124.233 | 564 | 220.271 | 3,014% | 29,41% | 8,865 | 5 | 24.847 | 1,133 | = số camp |
| M5 | `Naomii` | 300.000 | 344.935 | 2.039 | 169.169 | 1,520% | 16,13% | 2,452 | 5 | 68.987 | 1,090 | `US_Color peek`, `US_New`, `ID_New` PAUSED, 0 cả hai ngày |
| M6 | `Naomii` | camp 400.000 | 415.918 | 2.523 | 164.851 | 2,101% | 24,53% | 5,153 | 13 | 31.994 | 1,072 | = số camp |

**Cấp ad (chỉ ad có Spend ngày hoặc ngày trước > 0; ad Spend dưới 1.000 gộp một dòng).** CTR theo %.

M1 — ad của `US_AA_ios_claude_2/11` (ngày 1, ngày trước chưa chạy)

| Ad set | Ad | Spend | Install | CPI | CTR | thruplay |
|---|---|---|---|---|---|---|
| Day ver | `0211_red-hood-wolf` | 27.310 | 1 | 27.310 (n=1) | 1,980 | 4 |
| Day ver | `1910_bunny-bear-sofa` | 11.393 | 0 | — | 3,509 | 3 |
| Day ver | `2910_bear-beanbag-laptop-3` | 8.660 | 0 | — | 2,128 | 1 |
| Day ver | `1410_cat-sardine-can` | 2.498 | 0 | — | 0 | 1 |
| Day ver | `1910_bunny-bear-sofa-2` | 1.537 | 0 | — | 0 | 1 |
| Day ver | `1510_cat-sardine-can` · `1510_cat-sardine-can-2` | 0 · 0 (0 hiển thị) | 0 | — | — | 0 |
| Night ver | `2910_bear-beanbag-laptop-2` | 24.999 | 0 | — | 0,909 | 8 |
| Night ver | `2910_santa-christmas-fireplace` | 23.190 | 1 | 23.190 (n=1) | 1,770 | 5 |
| Night ver | `2910_christmas-living-room` | 4.590 | 0 | — | 0 | 0 |
| Night ver | `2910_bear-beanbag-laptop` · `2910_santa-christmas-fireplace-2` | 1.163 · 516 | 0 | — | 0 | 0 |
| Night ver | `2910_cat-bunny-tea` | 0 (0 hiển thị) | 0 | — | — | 0 |

M3 — ad của `US_AA_ios_huonglnq_26/10`

| Ad | Spend 02/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ gấu_Brush | 105.359 (−10,7%) | 4 (9) | 26.340 (13.102) | 1,777 (2,287) | 28 (27) |
| Cá mèo · Cá mèo_Before After · Thỏ gấu_ASMR | 385 · 153 · 112 (ngày trước 0 · 0 · 146) | 0 (0) | — | 0 | 0 (0) |

M4 — ad của `US_AA_ios_huonglnq_26/10_IGreel`

| Ad | Spend 02/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Brush | 103.474 (−1,1%) | 4 (3) | 25.868 (34.871) | 3,383 (2,041) | 40 (39) |
| Color peek | 20.759 (+268,9%) | 1 (0) | 20.759 (n=1) | 1,099 (0) | 2 (0) |
| Dots pattern | 0 (ngày trước 8.307) | 0 (2) | — (4.154) | — (0) | 0 (2) |
| Cat 2 | 0 (ngày trước 4.988) | 0 (0) | — | — (0) | 0 (4) |
| Forest escape ASMR | 0 (ngày trước 776) | 0 (0) | — | — | 0 (0) |
| New brush & Palette · 5 brushes · Winter Camping | 0 (ngày trước 0) | 0 | — | — | 0 |

M5 — ad của `Test creative_AA_ios_huonglnq_15/10` (ad set `Naomii`)

| Ad | Spend 02/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 293.286 (+70,2%) | 4 (4) | 73.322 (43.093) | 1,656 (2,134) | 126 (82) |
| Chó 2 | 29.660 (−46,9%) | 1 (1) | 29.660 (55.839) | 1,227 (2,214) | 13 (16) |
| Chó sofa | 10.978 (−21,9%) | 0 (0) | — | 0 (0) | 6 (10) |
| Mèo đêm | 5.074 (−77,9%) | 0 (0) | — | 0 (3,774) | 0 (0) |
| Thỏ ngủ | 4.137 (−92,0%) | 0 (0) | — | 0 (4,762) | 0 (25) |
| Naomi's Collection · Gấu xanh | 931 · 869 (ngày trước 2.858 · 407) | 0 (1 · 0) | — | 0 | 1 (0) |
| Cối xay gió · Pink house 2 | 0 · 0 (ngày trước 1.818 · 0) | 0 | — | — | 0 |

M6 — ad của `US_AA_ios_anhdm_22/9` (ad set `Naomii`)

| Ad | Spend 02/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 397.136 (−4,8%) | 13 (9) | 30.549 (46.338) | 2,100 (2,235) | 151 (145) |
| Chó sofa | 11.366 (+6,3%) | 0 (0) | — | 3,571 (1,515) | 4 (2) |
| Mèo đêm | 3.285 (−25,7%) | 0 (0) | — | 0 (9,524) | 0 (0) |
| Naomi's Collection | 2.884 (+5,0%) | 0 (0) | — | 0 (15,385) | 0 (0) |
| Gấu xanh · Chó 2 · Thỏ ngủ | 681 · 545 · 21 (ngày trước 0 · 91 · 40) | 0 | — | 0 | 0 |
| Pink house 2 | 0 (ngày trước 0) | 0 | — | — | 0 |

#### TikTok

T2 (`…9969`, DISABLE): chi 0, 0 hiển thị, 1 Install ngày 02/11 (số tổng của network; ngày trước 0). T4, T5 (`…6113`, `…6482`, ENABLE, tạo 03/11) và T6 (AU, DISABLE): 0 cả hai ngày. Cấp ad set/ad: nguồn không kèm.

T1 — `US_AA_ios_huonglnq_26/10` (…0290)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 300.336 | 300.356 | 0,0% |
| Hiển thị | 2.400 | 2.401 | 0,0% |
| CPM | 125.140 | 125.096 | 0,0% |
| CTR | 1,042% | 1,374% | −24,2% |
| Clicks | 25 | 33 | −24,2% |
| cvr (cài/click) | 32,00% | 42,42% | −24,6% |
| ipm | 3,333 | 5,831 | −42,8% |
| Install | 8 | 14 | −42,9% (n nhỏ) |
| CPI | 37.542 | 21.454 | +75,0% |

T3 — `US_AA_ios_huonglnq_21/10` (…9666)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 300.053 | 301.786 | −0,6% |
| Hiển thị | 2.872 | 2.829 | +1,5% |
| CPM | 104.475 | 106.676 | −2,1% |
| CTR | 0,940% | 0,954% | −1,5% |
| Clicks | 27 | 27 | 0% |
| cvr (cài/click) | 29,63% | 25,93% | +14,3% |
| ipm | 2,786 | 2,474 | +12,6% |
| Install | 8 | 7 | +14,3% (n nhỏ) |
| CPI | 37.507 | 43.112 | −13,0% |

Tổng TikTok (Install 17 gồm 1 Install của T2 chi 0; cvr tính trên Clicks 52 của T1 + T3)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 600.389 | 602.142 | −0,3% |
| Hiển thị | 5.272 | 5.230 | +0,8% |
| CPM | 113.882 | 115.132 | −1,1% |
| CTR | 0,986% | 1,147% | −14,0% |
| Clicks | 52 | 60 | −13,3% |
| cvr (cài/click) | 32,69% | 35,00% | −6,6% |
| ipm | 3,225 | 4,015 | −19,7% |
| Install | 17 | 21 | −19,0% |
| CPI | 35.317 | 28.673 | +23,2% |

#### AppLovin

A4 (`…15/10`, ff87…): chi 0, 0 hiển thị, 0 Install cả hai ngày; last7 chi 119.967 · 0 Install. Nguồn không kèm trạng thái bật/tắt camp và cấp ad set/ad.

A1 — `US_AA_ios_huonglnq_19/10` (c652…)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 182.009 | 226.289 | −19,6% |
| Hiển thị | 159 | 253 | −37,2% |
| CPM | 1.144.059 | 894.343 | +27,9% |
| CTR | 89,937% | 87,352% | +3,0% |
| Clicks | 143 | 221 | −35,3% |
| cvr (cài/click) | 4,20% | 3,17% | +32,5% |
| ipm | 37,736 | 27,668 | +36,4% |
| Install | 6 | 7 | −14,3% (n nhỏ) |
| CPI | 30.378 | 32.437 | −6,3% |

A2 — `US_AA_ios_huonglnq_19/10` (5898…)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 209.041 | 213.674 | −2,2% |
| Hiển thị | 188 | 206 | −8,7% |
| CPM | 1.111.365 | 1.036.707 | +7,2% |
| CTR | 86,170% | 90,291% | −4,6% |
| Clicks | 162 | 186 | −12,9% |
| cvr (cài/click) | 1,85% | 1,61% | +14,9% |
| ipm | 15,957 | 14,563 | +9,6% |
| Install | 3 | 3 | 0% (n nhỏ) |
| CPI | 69.766 | 71.311 | −2,2% |

A3 — `US_AA_ios_huonglnq_19/10` (1dad…)

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 215.734 | 204.149 | +5,7% |
| Hiển thị | 195 | 173 | +12,7% |
| CPM | 1.106.473 | 1.179.329 | −6,2% |
| CTR | 92,308% | 89,017% | +3,7% |
| Clicks | 180 | 154 | +16,9% |
| cvr (cài/click) | 2,22% | 1,30% | +70,8% |
| ipm | 20,513 | 11,561 | +77,4% |
| Install | 4 | 2 | +100% (n nhỏ) |
| CPI | 54.062 | 101.946 | −47,0% |

Tổng AppLovin

| Chỉ số | 02/11 | 01/11 | Δ% |
|---|---|---|---|
| Spend | 606.784 | 644.112 | −5,8% |
| Hiển thị | 542 | 632 | −14,2% |
| CPM | 1.119.527 | 1.019.164 | +9,8% |
| CTR | 89,48% | 88,77% | +0,8% |
| Clicks | 485 | 561 | −13,5% |
| cvr (cài/click) | 2,68% | 2,14% | +25,3% |
| ipm | 23,985 | 18,987 | +26,3% |
| Install | 13 | 12 | +8,3% |
| CPI | 46.676 | 53.676 | −13,0% |

#### Chất lượng người dùng (GA4)

GA4 chưa có số ngày 02/11 (trường `ga4_note` trong `quality_daily_2026-11-02.json`; retention 0,0 ở ngày đó là ô trống, không phải 0%). Bảng dùng **ngày GA4 gần nhất có số: 01/11 so với 31/10**. Cỡ cohort ngày 02/11 đã biết: D1 n=161, D3 n=132 (US · iOS); D1 n=448, D3 n=464 (Toàn app). D1 của ngày t = người cài ngày t−1 còn mở app ở t; D3 = cohort t−3. Δ% của tỷ lệ viết theo % tương đối.

| Chỉ số | US · iOS 01/11 | US · iOS 31/10 | Δ% | Toàn app 01/11 | Toàn app 31/10 | Δ% |
|---|---|---|---|---|---|---|
| Retention D1 | 18,99% (n=158) | 18,18% (n=132) | +4,4% | 20,99% (n=424) | 21,55% (n=464) | −2,6% |
| Retention D3 | 3,24% (n=185) | 6,32% (n=174) | −48,7% | 5,40% (n=463) | 6,71% (n=447) | −19,5% |
| Event/user | 539,9 | 613,7 | −12,0% | 385,3 | 401,0 | −3,9% |
| Session/user | 1,296 | 1,263 | +2,6% | 0,965 | 0,959 | +0,6% |
| Phút/user | 15,90 | 17,14 | −7,2% | 11,01 | 11,28 | −2,4% |
| Phút/session | 12,28 | 13,57 | −9,6% | 11,41 | 11,76 | −3,0% |
| Người dùng hoạt động | 389 | 415 | −6,3% | 1.713 | 1.775 | −3,5% |

Cohort đều ≥ 100 nên không gắn "n nhỏ", nhưng D3 US · iOS 3,24% × 185 = 6 người còn lại so với 6,32% × 174 = 11 người: chênh 5 người, chưa kết luận mạnh. D1 US · iOS 18,99% so với trung bình 6 ngày 27/10–01/11 là 17,0%.

### 2.2 Vấn đề

Cách đọc: CPI = CPM ÷ ipm; ipm ≈ CTR × cvr × 10. Đã kiểm lại phép tách trên từng camp (khớp số nguồn).

**Verdict:** ngày 02/11 CPI chung 39.054, xấu hơn ngày trước 7,8% (36.221): chi +2,6% nhưng Install 62 → 59 (−4,8%). TikTok kéo CPI lên (Install 21 → 17, CPI +23,2%), Meta giữ Install nhưng tốn thêm Spend (+9,8%, CPI +9,8%), AppLovin kéo CPI xuống (−13,0%) nhưng vẫn là network đắt nhất (46.676). Vấn đề lớn nhất: ipm giảm ở T1 (−42,8%), M5 (−32,6%) và M3 (−53,1%) — CPM không phải nguyên nhân ở cả ba.

**Meta — CPI 37.826 (+9,8%): CPM −7,3% giúp, ipm −15,5% kéo lên (CTR −17,6% × cvr +2,5%).**
- Tách: 0,927 (CPM) ÷ 0,845 (ipm) = 1,097 → CPI +9,8%. Giá hiển thị rẻ hơn; toàn bộ phần xấu đi nằm ở CTR.
- Spend +97.522 đến từ camp Claude mới M1 (105.856, CPI 52.928, n=2). 4 camp người khác lên (M3–M6): 991.095 Spend (−0,8%), 27 Install (29 → 27), CPI 36.707 (+6,5%).
- **M5 (xấu đi):** CPI 68.987 (+28,5%) = 151% mốc 45.585; CPM −13,3% nhưng ipm −32,6% = CTR −40,3% × cvr +12,9%. Yếu tố là CTR (1,520% so 2,545%). Tần suất 1,090 (ngày trước 1,086) nên không phải mỏi creative. Spend dồn vào `Thỏ xem phim`: 293.286 = 85,0% camp (ngày trước 53,5%), CPI 73.322 (+70,2%; ipm 2,284 so 4,269: CTR −22,4%, cvr −31,1%, CPM −9,0%), cộng dồn của ad này 39.188 (n=35) nên ngày hôm nay bằng 187% mức cộng dồn của chính nó. Hai ngày gộp M5: 666.959 ÷ 11 Install = 60.633 = 133% mốc. n=5 Install, n nhỏ.
- **M3 (xấu đi):** CPI 26.502 (+102,0%) nhưng ngày trước là ngày cực tốt (13.118 với 9 Install/15 clicks, cvr 60%). Tách: CPM −5,2%, ipm −53,1% = CTR −22,5% × cvr −39,4%. 99,4% Spend chạy qua `Thỏ gấu_Brush` (CPI 26.340). Hai ngày gộp 224.074 ÷ 13 = 17.237 = 38% mốc; cộng dồn 32.581 = 71% mốc (n=23). n=4, n nhỏ.
- **M6 (tốt lên):** CPI 31.994 (−33,8%); ipm +39,2% = CTR −10,4% × cvr +55,4%, CPM −7,9%. `Thỏ xem phim` chiếm 95,5% Spend, 13/13 Install, CPI 30.549 (ngày trước 46.338). Hai ngày gộp 850.945 ÷ 22 = 38.680 = 85% mốc.
- **M4:** CPI 24.847 đi ngang (−0,1%); CPM −9,3% bù ipm −9,2% (CTR +71,5%, cvr −47,1%). `Brush` chiếm 83,3% Spend: CTR 3,383% (ngày trước 2,041%), CPI 25.868 (34.871). `Dots pattern` mất phân phối (ngày trước 8.307 · 2 Install; hôm nay 0 hiển thị); cộng dồn 236.467 · 7 Install · CPI 33.781.
- **M1 (Claude, ngày 1):** CPI 52.928 = 116% mốc, n=2 → chưa đủ mẫu. Chi 105.856 = 35,3% ngân sách 300.000. ipm 4,274 nằm trong khoảng M3–M6 (2,452–8,865). Chi tiết ở mục 4.
- Tần suất: các camp 1,02–1,14 trong ngày (cộng dồn M6 1,87, M5 1,42) → chưa có dấu hiệu bão hoà ở mức camp trong ngày.

**Đối chiếu cờ `flags` (kiểm lại từng cờ):**
- **P1 — ad set `Night ver` của M2 CPI cộng dồn 125.492 vs mốc 45.585 (275%), 2 Install: đúng.** Camp PAUSED, đã nằm ngoài đối tượng hành động.
- **P1 — M2 CPI cộng dồn 169.294 vs mốc 45.585 (371%): đúng.** 2 Install / 338.588 Spend (n=2); cả 2 Install đến từ ad `1510_bear-beanbag-laptop` (212.059 · CPI 106.030); `Day ver` 87.604 · 0 Install. Camp PAUSED.
- **P2 — M1 "chi thấp hơn ngân sách" (105.856 / 300.000 = 35%): đúng.** Ngày đầu, dữ liệu không kèm giờ bật camp nên chưa phân biệt được chi thấp do bật giữa ngày hay do phân phối; ngày 03/11 là ngày đầy đủ đầu tiên.
- **P2 — ad "đang bật nhưng 0 hiển thị": đúng, đã kiểm cho cả 12 ad trong cờ.** M1: `1510_cat-sardine-can`, `1510_cat-sardine-can-2`, `2910_cat-bunny-tea` (ngày đầu, 0 chi, `issues` rỗng, trạng thái ACTIVE). M4: `New brush & Palette` (cộng dồn 8.842 · 0 Install), `5 brushes` (8.938 · 0), `Forest escape ASMR` (34.452 · 0), `Cat 2` (138.617 · 4 Install, CPI 34.654), `Winter Camping` (4.446 · 0), `Dots pattern` (236.467 · 7 Install). M5: `Pink house 2` (103 · 0), `Cối xay gió` (48.661 · 0 Install). M6: `Pink house 2` (26.320 · 1 Install). Cơ chế đã đo: Spend dồn vào ad dẫn đầu (M4 83,3% vào `Brush`; M3 99,4% vào `Thỏ gấu_Brush`; M6 95,5% vào `Thỏ xem phim`; M5 85,0% vào `Thỏ xem phim`).
- **P3 — M3 (71%), M4 (85%), M5 (82%), M6 (84%) "đủ điều kiện xét tăng ngân sách": đúng theo luật cố định** (≤ 90% mốc = 41.027; chi ≥ 80% ngân sách: M3 106%, M4 124%, M5 115%, M6 104%). Kiểm thêm: mốc 45.585 (n=329) gồm cả M3–M6, riêng M6 chiếm 198 Install = 60% nên M6 đang so với một mốc có chính nó; M5 hôm nay CPI 151% mốc và hai ngày gộp 133% mốc; M3, M4 mới chạy từ 26/10 (n=23, n=20).

**TikTok — CPI 35.317 (+23,2%): ipm −19,7% (CTR −14,0% × cvr −6,6%), CPM −1,1%.**
- Tách: 0,989 (CPM) ÷ 0,803 (ipm) = 1,232 → CPI +23,2%. Giá hiển thị không đổi; yếu tố là chuyển đổi, trong đó CTR nặng hơn cvr.
- Install 21 → 17 với Spend đứng yên (−0,3%): phần giảm nằm ở T1 (14 → 8); T3 tăng 7 → 8.
- **T1 (xấu đi):** CPI 37.542 (+75,0% so ngày trước; +27,6% so last7 29.413). Ngày trước 01/11: CPM 125.096, nay 125.140 (không đổi); ipm −42,8% = CTR −24,2% × cvr −24,6%. So last7: CPM 125.140 vs 81.203 (+54,1%) nhưng ipm 3,333 vs 2,761 (+20,7%) → so với last7, giá hiển thị cao hơn là yếu tố kéo CPI lên. n=8, n nhỏ.
- **T3:** CPI 37.507 (−13,0% so ngày trước; +10,4% so last7 33.962). ipm +12,6% (CTR −1,5% × cvr +14,3%), CPM −2,1%. So last7: CPM 104.475 vs 81.558 (+28,1%), ipm 2,786 vs 2,401 (+16,0%). n=8, n nhỏ.
- T2 (…9969): DISABLE, chi 0, ghi 1 Install (số tổng của network). T4, T5 (`…3/11`): ENABLE, tạo 03/11, 0 chi ngày 02/11 → chưa chạy; hai camp cùng tên `US_AA_ios_huonglnq_3/11`, khác ID.
- So với last7 của chính network: CPI hôm nay 35.317 vs 33.581 (+5,2%). Spend ngày 600.389 vs TB last7 671.622/ngày (−10,6%): T2 (813.976 trong last7) đã dừng.

**AppLovin — CPI 46.676 (−13,0%) nhưng vẫn là network đắt nhất.**
- Tách: 1,098 (CPM) ÷ 1,263 (ipm) = 0,870 → CPI −13,0%. CPM +9,8% (giá hiển thị đắt hơn) bị bù bởi ipm +26,3% = CTR +0,8% × cvr +25,3%.
- A3: CPI 54.062 (−47,0%), 4 Install (ngày trước 2); cvr 1,30% → 2,22%; so last7 77.232: −30,0%. A1: CPI 30.378 (−6,3%), thấp nhất 3 camp, so last7 53.547: −43,3%. A2: CPI 69.766 (−2,2%), so last7 87.272: −20,1%; chi 209.041 = 34,5% Spend AppLovin cho 3/13 = 23,1% Install. n nhỏ ở cả 3 camp.
- A4: chi 0 hai ngày, last7 119.967 · 0 Install.
- So với last7 của chính network: CPI hôm nay 46.676 vs 70.827 (−34,1%); last7 AppLovin gấp 2,1 lần TikTok (33.581).
- Lưu ý đo lường: CTR AppLovin 86–92% và CPM 1,1 triệu — Clicks gần bằng hiển thị, khác chuẩn đo Meta/TikTok (CTR 1–3%); không so trực tiếp CTR/CPM/ipm AppLovin với network khác, chỉ so CPI. Chi tiêu AppLovin là số quy đổi USD → VND.

**Chất lượng người dùng (GA4, 01/11 so 31/10):** US · iOS D1 18,99% (+4,4%), D3 3,24% (−48,7%, 6 so 11 người); event/user −12,0%, phút/user −7,2%, phút/session −9,6%, session/user +2,6%. Toàn app D1 −2,6%, D3 −19,5%. GA4 không tách theo network nên chưa gắn được với CPI của network nào.

**Network nào kéo/giữ chung cuộc hôm nay:**
- **TikTok kéo CPI chung lên:** Install −4 (21 → 17) với Spend đứng yên; CPI +23,2%. Toàn bộ phần giảm Install nằm ở T1.
- **Meta giữ Install, tăng chi:** Install 29 → 29, Spend +97.522 (camp Claude mới M1 chi 105.856); CPI +9,8%.
- **AppLovin kéo CPI chung xuống nhưng vẫn đắt nhất:** 26,3% Spend / 22,0% Install; bỏ AppLovin thì CPI 2 network còn lại = 36.899 (so 39.054 của 3 network).
- Tổng Install −3 = Meta 0, TikTok −4, AppLovin +1.

### 2.3 Đề xuất hướng tối ưu tiếp theo

**Trạng thái camp tại 03/11/2026 (đọc từ trường `status` + Spend 01–02/11 trong file nguồn; file chỉ có 2 ngày gần nhất):**

| Network | Đang chạy (ENABLE/ACTIVE, có chi) | Đã tắt / chưa chạy |
|---|---|---|
| Meta | M1 `claude_2/11` (ngày 1) · M3 `huonglnq_26/10` · M4 `huonglnq_26/10_IGreel` · M5 `Test creative…15/10` (chỉ ad set `Naomii`) · M6 `anhdm_22/9` | M2 `claude_27/10` PAUSED (chi 0 cả hai ngày) · ad set `US_Color peek`, `US_New`, `ID_New` của M5 PAUSED |
| TikTok | T1 (…0290) · T3 (…9666) | T2 (…9969) DISABLE · T6 AU (…8193) DISABLE · T4, T5 (`…3/11`) ENABLE nhưng tạo 03/11, chưa chi (chưa chạy) |
| AppLovin (nguồn không kèm trạng thái, suy ra từ chi tiêu 01–02/11) | A1, A2, A3 (chi cả hai ngày) | A4 (ff87…) chi 0 cả hai ngày → coi là ngừng; dữ liệu có 2 ngày, chưa đủ 3 ngày |

Tất cả đề xuất **chờ người duyệt, không tự thực thi.** TikTok/AppLovin: không đề xuất tăng ngân sách (chưa có mốc CPI kiểm chứng). Camp đã tắt chỉ ghi điều kiện bật lại. Đề xuất cho camp Claude (M1, M2) nằm ở mục 4.

**(a) Campaign (ngân sách, ad set, phân phối)**

| Priority | Network · Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | Meta · M6 (`…anhdm_22/9`) | Tăng ngân sách +20%: 400.000 → 480.000 (dưới trần 1.000.000) | CPI cộng dồn 38.200 = 84% mốc (≤ 90%), chi 104% ngân sách, n=740; ngày 02/11 CPI 31.994 (−33,8%), hai ngày gộp 38.680 = 85% mốc | CPI cộng dồn giữ ≤ 41.027; Install/ngày ~ +20% |
| P3 | Meta · M3 (`…huonglnq_26/10`) | Tăng +20%: 100.000 → 120.000 — chỉ duyệt nếu chấp nhận mẫu nhỏ (n=23) | CPI cộng dồn 32.581 = 71% mốc, chi 106% ngân sách; hai ngày gộp 17.237; ngày 02/11 CPI +102,0% (n=4) | CPI cộng dồn ≤ 41.027 |
| P3 | Meta · M4 (IGreel) | Giữ 100.000, chưa tăng | Đủ điều kiện theo luật (85% mốc, chi 124%) nhưng n=20 và 83,3% Spend dồn vào 1 ad (`Brush`); xét lại ngày 05/11 | CPI cộng dồn ≤ 41.027 với n ≥ 30 |
| P2 | Meta · M5 (Test creative) | Giữ 300.000, **không tăng** dù cộng dồn 82% mốc | CPI ngày 68.987 = 151% mốc, hai ngày gộp 60.633 = 133% mốc; ipm −32,6% do CTR −40,3% | CPI ngày ≤ 45.585 trong 2 ngày liền trước khi xét tăng; kiểm lại 04/11 |
| P3 | Meta · M5, ad set PAUSED (`US_New`, `US_Color peek`, `ID_New`) | Chỉ bật lại khi có creative mới và CPI cộng dồn ≤ 59.261 (130% mốc) | `US_New` cộng dồn 59.806 (131%), `US_Color peek` 66.963 (147%); `ID_New` ngoài US (đã dừng theo chủ trương chỉ chạy US) | CPI ≤ 59.261 sau ≥ 10 Install |
| P2 | TikTok · T1 (…0290) | Giữ ngân sách; theo dõi 2 ngày, kiểm lại 04/11 | CPI 37.542 (+75,0% so ngày trước, +27,6% so last7); ipm −42,8% (CTR −24,2%, cvr −24,6%), CPM không đổi; n=8 | CPI ≤ 29.413 (last7); CTR ≥ 1,374% |
| P3 | TikTok · T3 (…9666) | Giữ ngân sách | CPI 37.507 (−13,0%), +10,4% so last7; ipm +12,6%; n=8 | CPI ≤ 33.962 (last7) |
| P3 | TikTok · T4, T5 (`US_AA_ios_huonglnq_3/11`, 2 camp cùng tên) | Kiểm số ngày đầu ngày 04/11; xác nhận việc tạo 2 camp cùng tên là chủ ý | Tạo 03/11, 0 chi ngày 02/11; 2 ID khác nhau cùng tên | Mỗi camp chi gần ngân sách ngày đầu; CPI ngày đầu ghi nhận (n nhỏ) |
| P2 | AppLovin · A2 (5898…) và A3 (1dad…) | Giảm khoảng 20% mức chi hiện tại (A2 209.041 → khoảng 167.000/ngày; A3 215.734 → khoảng 172.000/ngày) | CPI last7 87.272 (n=25) và 77.232 (n=26), cao hơn CPI last7 gộp AppLovin 70.827 và gấp 2,3 lần TikTok 33.581; ngày 02/11 n=3, n=4 | CPI A2, A3 ≤ 70.827; Install AppLovin giữ ≥ 13/ngày |
| P3 | AppLovin · A1 (c652…) | Giữ | CPI 30.378 (−6,3%), thấp nhất 3 camp; last7 53.547 (n=40) | CPI ≤ 53.547 (last7) |
| P3 | AppLovin · A4 (ff87…) | Chỉ bật lại khi có creative mới | Chi 0 hai ngày, last7 119.967 · 0 Install | CPI ≤ 70.827 (last7 gộp AppLovin) sau ≥ 10 Install |

**(b) Creative asset (Meta — chỉ Meta có dữ liệu cấp ad)**

| Priority | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|
| P2 | M5: thêm 2 biến thể cho `Thỏ xem phim`, mỗi biến thể chỉ đổi 1 yếu tố (hook 3 giây đầu hoặc dòng chữ CTA); giữ ad gốc | Ad này nhận 85,0% Spend, CTR 1,656% (−22,4%) và cvr 13,79% (−31,1%); Tần suất 1,090 nên vấn đề nằm ở hook/CTA, không phải mỏi creative (giả thuyết cần test) | CTR ≥ 2,1% và cvr ≥ 20%; CPI M5 ≤ 59.261 |
| P3 | M4: giữ `Brush` làm chủ lực; test lại `Dots pattern` ở ad set riêng hoặc ngân sách riêng | `Brush` CTR 3,383%, CPI 25.868; `Dots pattern` cộng dồn 7 Install CPI 33.781 nhưng 0 hiển thị hôm nay | `Dots pattern` đủ ≥ 10 Install; CPI ≤ 41.027 |
| P3 | Tắt các ad ACTIVE 0 hiển thị đã chi mà 0 Install cộng dồn: `New brush & Palette` (8.842), `5 brushes` (8.938), `Forest escape ASMR` (34.452), `Winter Camping` (4.446) ở M4; `Cối xay gió` (48.661) ở M5 | Cờ P2 đã xác nhận; Spend dồn vào ad dẫn đầu nên các ad này không còn phân phối | Gọn ad set; Spend tập trung vào ad đang có Install |
| P3 | TikTok T1: thêm 1–2 creative mới theo cấu trúc đang thắng trên Meta (`Thỏ xem phim`, `Brush`) để test | T1 CTR −24,2%, cvr −24,6%; nguồn TikTok không kèm cấp ad nên chưa chỉ ra được creative nào kéo xuống (giả thuyết cần test) | CTR T1 ≥ 1,374%; CPI ≤ 29.413 |

---

## 3. Tổng kết

- **Ngày 02/11 xấu hơn ngày trước:** tổng Spend 2.304.124 (+2,6%), Install 59 (−4,8%), CPI 39.054 (+7,8%).
- **Theo network:** Meta CPI 37.826 (+9,8%, Install giữ 29, Spend +9,8% do camp Claude mới M1); TikTok CPI 35.317 (+23,2%, Install 21 → 17); AppLovin CPI 46.676 (−13,0%) nhưng vẫn cao nhất.
- **Vấn đề lớn nhất:** ipm giảm ở T1 (−42,8%), M5 (−32,6%), M3 (−53,1%) trong khi CPM đứng yên hoặc rẻ hơn; M5 CPI 68.987 = 151% mốc, `Thỏ xem phim` chiếm 85,0% Spend.
- **Chất lượng (GA4, 01/11):** US · iOS D1 18,99% (+4,4%), D3 3,24% (−48,7%, 6 người); GA4 chưa có số 02/11.
- **Cần duyệt hôm nay:** (1) +20% ngân sách M6 (400.000 → 480.000); (2) giảm khoảng 20% AppLovin A2, A3; (3) giữ M5 và test biến thể `Thỏ xem phim`; (4) camp Claude M1: giữ, kiểm lại 03/11.

---

## 4. Camp do Claude lên

Có 2 camp Claude lên: **M1 `US_AA_ios_claude_2/11` đang ACTIVE (ngày 1)** và M2 `US_AA_ios_claude_27/10` đang PAUSED. Mốc baseline = CPI gộp 14 ngày 45.585 (n=329 Install, 4 camp người khác lên); ngưỡng tắt = 130% mốc = 59.261; ngưỡng tăng ngân sách = 90% mốc = 41.027.

### (a) Camp → ad set → ad

Ngày 1 của M1: Spend/Install/CPI ngày 02/11 = cộng dồn. Ngân sách ngày của ad = ngân sách ad set chia đều theo số ad (Day ver 7 ad → 21.429; Night ver 6 ad → 25.000). Install ghi n; CPI/mốc ghi % của 45.585. Ad `issues` đều rỗng, không có ad DISAPPROVED/WITH_ISSUES.

| Cấp | Tên | Trạng thái | Bắt đầu | Ngân sách ngày | Spend 02/11 | Install 02/11 | CPI 02/11 | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Camp | `US_AA_ios_claude_2/11` (M1) | ACTIVE | 2026-11-02 | 300.000 | 105.856 | 2 | 52.928 | 105.856 | 2 | 52.928 | 116% (n=2) |
| Ad set | `Day ver` | ACTIVE | 2026-11-02 | 150.000 | 51.398 | 1 | 51.398 | 51.398 | 1 | 51.398 | 113% (n=1) |
| Ad | `0211_red-hood-wolf` | ACTIVE | 2026-11-02 | 21.429 | 27.310 | 1 | 27.310 | 27.310 | 1 | 27.310 | 60% (n=1) |
| Ad | `1910_bunny-bear-sofa` | ACTIVE | 2026-11-02 | 21.429 | 11.393 | 0 | — | 11.393 | 0 | — | — |
| Ad | `2910_bear-beanbag-laptop-3` | ACTIVE | 2026-11-02 | 21.429 | 8.660 | 0 | — | 8.660 | 0 | — | — |
| Ad | `1410_cat-sardine-can` | ACTIVE | 2026-11-02 | 21.429 | 2.498 | 0 | — | 2.498 | 0 | — | — |
| Ad | `1910_bunny-bear-sofa-2` | ACTIVE | 2026-11-02 | 21.429 | 1.537 | 0 | — | 1.537 | 0 | — | — |
| Ad | `1510_cat-sardine-can` | ACTIVE | 2026-11-02 | 21.429 | 0 | 0 | — | 0 | 0 | — | — (0 hiển thị) |
| Ad | `1510_cat-sardine-can-2` | ACTIVE | 2026-11-02 | 21.429 | 0 | 0 | — | 0 | 0 | — | — (0 hiển thị) |
| Ad set | `Night ver` | ACTIVE | 2026-11-02 | 150.000 | 54.458 | 1 | 54.458 | 54.458 | 1 | 54.458 | 119% (n=1) |
| Ad | `2910_bear-beanbag-laptop-2` | ACTIVE | 2026-11-02 | 25.000 | 24.999 | 0 | — | 24.999 | 0 | — | — |
| Ad | `2910_santa-christmas-fireplace` | ACTIVE | 2026-11-02 | 25.000 | 23.190 | 1 | 23.190 | 23.190 | 1 | 23.190 | 51% (n=1) |
| Ad | `2910_christmas-living-room` | ACTIVE | 2026-11-02 | 25.000 | 4.590 | 0 | — | 4.590 | 0 | — | — |
| Ad | `2910_bear-beanbag-laptop` | ACTIVE | 2026-11-02 | 25.000 | 1.163 | 0 | — | 1.163 | 0 | — | — |
| Ad | `2910_santa-christmas-fireplace-2` | ACTIVE | 2026-11-02 | 25.000 | 516 | 0 | — | 516 | 0 | — | — |
| Ad | `2910_cat-bunny-tea` | ACTIVE | 2026-11-02 | 25.000 | 0 | 0 | — | 0 | 0 | — | — (0 hiển thị) |
| Camp | `US_AA_ios_claude_27/10` (M2) | PAUSED | 2026-10-27 | 100.000 | 0 | 0 | — | 338.588 | 2 | 169.294 | 371% (n=2) |
| Ad set | `Night ver` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | camp | 0 | 0 | — | 250.984 | 2 | 125.492 | 275% (n=2) |
| Ad | `1510_bear-beanbag-laptop` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 212.059 | 2 | 106.030 | 233% (n=2) |
| Ad | `1910_christmas-living-room` · `1510_cat-bunny-tea` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 35.163 · 3.762 | 0 | — | — |
| Ad set | `Day ver` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | camp | 0 | 0 | — | 87.604 | 0 | — | — |
| Ad | `1410_cat-sardine-can` · `1910_bunny-bear-sofa` · `1910_bunny-bear-sofa-2` · `1510_cat-sardine-can` · `1510_cat-sardine-can-2` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 58.644 · 22.386 · 2.490 · 173 · 3.911 | 0 | — | — |

Tần suất M1 trong ngày 1,144 (ad set 1,092 và 1,052) ≤ 2,5. Camp M1 chưa đủ điều kiện tăng ngân sách (CPI 116% mốc, trên ngưỡng 90%).

### (b) Action tiếp theo (chờ duyệt, không tự thực thi)

Ngày 1–3 và n Install nhỏ: các ngưỡng chưa đủ mẫu nên hành động là "giữ, kiểm lại ngày X"; ngưỡng cố định ghi kèm để kiểm lại.

| # | ĐỐI TƯỢNG | HÀNH ĐỘNG | LÝ DO (chỉ số + số đo + ngưỡng) | KỲ VỌNG + kiểm tra lại |
|---|---|---|---|---|
| 1 | Camp `US_AA_ios_claude_2/11` (ngân sách 300.000) | Giữ nguyên 300.000, không tăng, không giảm | Ngày 1, n=2 Install. Chi 105.856 = 35,3% ngân sách ngày, dưới ngưỡng xem lại 50% (150.000), nhưng chưa biết giờ bật camp nên chưa phân biệt được do bật giữa ngày hay do phân phối. CPI cộng dồn 52.928 = 116% mốc 45.585, dưới ngưỡng tắt 130% (59.261) | Kiểm lại **03/11** (ngày đầy đủ đầu tiên): chi ≥ 150.000; nếu chi < 150.000 → xem lại đối tượng/ngân sách ad set. CPI cộng dồn ≤ 59.261 |
| 2 | Ad set `Day ver` (150.000/ngày) | Giữ nguyên 150.000 | Chi 51.398 = 34,3% ngân sách; CPI cộng dồn 51.398 = 113% mốc, n=1 → chưa đủ mẫu | Kiểm lại 03/11: chi ≥ 75.000 (50%); CPI cộng dồn ≤ 59.261 |
| 3 | Ad set `Night ver` (150.000/ngày) | Giữ nguyên 150.000 | Chi 54.458 = 36,3% ngân sách; CPI cộng dồn 54.458 = 119% mốc, n=1 → chưa đủ mẫu | Kiểm lại 03/11: chi ≥ 75.000 (50%); CPI cộng dồn ≤ 59.261 |
| 4 | Ad `2910_bear-beanbag-laptop-2` (Night ver) | Giữ; **TẮT nếu chi cộng dồn ≥ 50.000 mà vẫn 0 Install** | Chi 24.999 = 1,0× phần ngân sách chia đều (25.000), 0 Install, 110 hiển thị, 1 click; ngưỡng tắt = 2× = 50.000 chưa chạm | Kiểm lại 03/11: nếu cộng dồn ≥ 50.000 và 0 Install → tắt; nếu có Install thì giữ |
| 5 | Ad `1910_bunny-bear-sofa` (11.393) và `2910_bear-beanbag-laptop-3` (8.660) (Day ver) | Giữ; **TẮT nếu chi cộng dồn ≥ 42.857 mà vẫn 0 Install** | 0 Install; chi = 0,5× và 0,4× phần chia đều 21.429; ngưỡng tắt = 2× = 42.857 chưa chạm | Kiểm lại 03/11–04/11 theo ngưỡng 42.857 |
| 6 | Ad `0211_red-hood-wolf` (CPI 27.310) và `2910_santa-christmas-fireplace` (CPI 23.190) | Giữ nguyên | CPI = 60% và 51% mốc nhưng n=1 Install mỗi ad; ad cần ≥ 3 Install mới đánh giá | Kiểm lại khi mỗi ad đạt ≥ 3 Install: CPI ≤ 59.261 giữ; > 59.261 tắt |
| 7 | Ad `1510_cat-sardine-can`, `1510_cat-sardine-can-2` (Day ver), `2910_cat-bunny-tea` (Night ver) | Giữ; nếu ngày 03/11 vẫn 0 hiển thị → thay bằng creative mới | 0 hiển thị, 0 chi ngày đầu; trạng thái ACTIVE, `issues` rỗng (không DISAPPROVED/WITH_ISSUES) | Kiểm lại 03/11: ≥ 1 hiển thị mỗi ad |
| 8 | Camp `US_AA_ios_claude_27/10` (PAUSED) | **Giữ PAUSED**; không bật lại với bộ ad hiện tại. Điều kiện bật lại: có creative mới (không dùng bộ `1510_*`, `1910_*`, `1410_*`) và camp 2/11 đạt CPI cộng dồn ≤ 59.261 sau ≥ 10 Install | CPI cộng dồn 169.294 = 371% mốc, ngưỡng 130%; chi 338.588 = 3,4× ngân sách ngày 100.000; n=2 Install; 7/8 ad có chi đều 0 Install | Camp 2/11 đủ 10 Install rồi xét lại; kiểm theo ngày có đủ 10 Install |

---

**Note**

- Nguồn: Meta `camp_data_daily_2026-11-02.json` (account `act_2284374015311688`, cửa sổ baseline 2026-10-20..2026-11-02); TikTok + AppLovin `net_data_daily_2026-11-02.json`; GA4 `quality_daily_2026-11-02.json`. Không gọi lại API, không chạy script kéo dữ liệu. Trạng thái camp đọc từ trường `status`/`effective_status` và Spend 01–02/11 trong file nguồn, chưa đối chiếu lại qua MCP trong lượt này.
- AppLovin: chi tiêu gốc USD, **là số quy đổi** theo tỷ giá hiện nay 1 USD = 25.743,91 VND (nguồn open-er-api, ngày 2026-11-03), một tỷ giá cho cả ngày báo cáo, ngày trước và last7; ngày AppLovin tính theo UTC. CTR AppLovin 86–92% (Clicks gần bằng hiển thị) nên chỉ so CPI với network khác.
- TikTok: Install là số tổng của network, 17 Install ngày 02/11 gồm 1 Install ghi cho T2 (chi 0). Dòng last7 của tổng TikTok gồm cả T2, T6 (DISABLE).
- GA4: chưa có số ngày 02/11 (`ga4_note`), bảng chất lượng dùng 01/11 so 31/10; GA4 không tách theo network nên không gắn được với CPI từng network.
- Mốc Meta (CPI gộp 14 ngày 45.585, n=329 Install) tính từ M3–M6 (người khác lên), nên các camp này tự so với chính mình; `median_cpi_vnd` 41.411 chỉ tham khảo. Mốc và trần ngân sách (`scale_ceiling_vnd` 1.000.000) chỉ có cho Meta.
- n nhỏ (< 10 Install): mọi camp Meta trừ M6 ở cấp ngày; M1 ngày 1 (2 Install); T1, T3, A1–A3 ở cấp ngày; mọi ad ngoại trừ `Thỏ xem phim` M6 (13 Install). Kết luận cấp ngày chỉ dùng làm tín hiệu theo dõi.
- Camp ngoài US đã dừng theo chủ trương chỉ chạy US (HuongLNQ 02/11/2026). Đề xuất ở 2.3 và mục 4 chưa thực thi, chờ người duyệt.
