# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 01/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-02
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-01 so với ngày liền trước (2026-10-31) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_2026-11-01.json` (Meta Ads, account `act_2284374015311688`) · `C:\Users\admin\AppData\Local\Temp\meta_daily_report\net_data_2026-11-01.json` (TikTok Ads, AppLovin) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US. Tiền VND. Meta: 5 camp trong tài khoản — **1 camp Claude lên** (`US_AA_ios_claude_27/10`, M1, đang PAUSED, chi 0 cả hai ngày) và **4 camp người khác lên** (M2–M5, đang bật). TikTok: 3 camp đang bật (T1–T3; 5 camp đã tắt chỉ có trong cột last7 của dòng tổng). AppLovin: 4 camp (A1–A4). TikTok, AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq`, coi là camp người khác lên. Camp Claude M1 **chưa đủ mẫu** (2 Install từ lúc bắt đầu).

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 01/11 chi 2.246.654 VND (+10,2%), 61 Install (+32,6%), CPI chung 36.831 — tốt hơn ngày trước 16,9% (44.305). Meta kéo xuống (CPI 34.460, −46,5%); AppLovin vẫn đắt nhất (53.765); TikTok 30.107 (+15,1%).
- **Nguyên nhân chính:** Meta cải thiện do CTR +37,5% và cvr +33,0% (CPM chỉ −2,2%), nhưng ngày trước là ngày xấu: hai ngày Meta gộp CPI 44.220 = 99,7% mốc 44.336 → chưa phải xu hướng. M4 xấu đi (CPI +45,9%, cvr −50,0%).
- **Cần quyết:** tắt ad `Thỏ ngủ` (M4); +20% ngân sách M2 hoặc giữ (n=19); kiểm tra vì sao T2 (TikTok) và A4 (AppLovin) không chi; giữ M1 PAUSED.
- **Rủi ro lớn nhất:** n nhỏ ở hầu hết camp/ad (dưới 10 Install/ngày); số Install hôm nay chưa chốt; M5 hai ngày gần nhất CPI 73.209 = 165% mốc; M1 cộng dồn 382% mốc (n=2).

Quy ước: Δ% = 01/11 so với 31/10. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. Mọi số đều VND. n nhỏ = dưới 10 Install.

### Meta (4 camp đang bật + 1 camp Claude đang PAUSED)

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_27/10` (Claude, PAUSED) · 120249843078000372 | 0 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | chưa có kỳ so sánh |
| M2 | `US_AA_ios_huonglnq_26/10` · 120249827577410372 | 118.065 | +17,1% | 9 | +800% (1 → 9, n nhỏ) | 13.118 | −87,0% |
| M3 | `US_AA_ios_huonglnq_26/10_IGreel` · 120249827152230372 | 124.313 | +96,1% | 5 | +150% (2 → 5, n nhỏ) | 24.863 | −21,6% |
| M4 | `Test creative_AA_ios_huonglnq_15/10` · 120249683364420372 | 322.024 | +9,4% | 6 | −25,0% (n nhỏ) | 53.671 | +45,9% |
| M5 | `US_AA_ios_anhdm_22/9` · 120249366205810372 | 434.926 | −2,0% | 9 | +200% (3 → 9, n nhỏ) | 48.325 | −67,3% |
| | **Tổng Meta** | **999.328** | **+10,8%** | **29** | **+107,1% (14 → 29)** | **34.460** | **−46,5%** |

Cộng dồn từ lúc bắt đầu (mốc baseline Meta = CPI gộp 14 ngày 44.336, n = 343 Install, 4 camp không do Claude lên, cửa sổ 19/10–01/11):

| Mã | Bắt đầu | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|
| M1 | 2026-10-27 | 338.588 | 2 | 169.294 | 382% (n=2, chưa đủ mẫu) |
| M2 | 2026-10-26 | 643.358 | 19 | 33.861 | 76% (n=19) |
| M3 | 2026-10-26 | 649.102 | 15 | 43.273 | 98% (n=15) |
| M4 | 2026-10-15 | 5.298.526 | 146 | 36.291 | 82% (n=146) |
| M5 | 2026-09-22 | 27.852.309 | 727 | 38.311 | 86% (n=727) |

### TikTok (3 camp đang bật)

Install là số tổng của network; số hôm nay chưa chốt.

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_26/10` · …0290 | 300.356 | −0,4% | 13 | +44,4% (9 → 13, n nhỏ) | 23.104 | −31,0% | 1.704.209 · 54 · 31.559 |
| T2 | `US_AA_ios_huonglnq_26/10` · …9969 | 0 | chưa có kỳ so sánh (ngày trước cũng 0) | 0 | −100% (4 → 0) | — | không tính được (chi 0, 0 Install) | 969.213 · 26 · 37.277 |
| T3 | `US_AA_ios_huonglnq_21/10` · …9666 | 301.786 | +0,6% | 7 | −22,2% (9 → 7, n nhỏ) | 43.112 | +29,3% | 1.700.007 · 54 · 31.482 |
| | **Tổng TikTok** (*) | **602.142** | **+0,1%** | **20** | **−13,0% (23 → 20)** | **30.107** | **+15,1%** | 5.994.492 · 218 · 27.498 |

(*) Ngày trước: 23 Install gồm 22 từ 3 camp đang bật + 1 từ camp `…12/10` đã tắt. Dòng tổng last7 = toàn bộ 8 camp TikTok của tài khoản, kể cả 5 camp đã tắt.

### AppLovin (4 camp; chi tiêu là số quy đổi từ USD)

Chi tiêu AppLovin gốc USD, quy đổi VND theo tỷ giá hiện nay 1 USD = 25.787 VND (nguồn open-er-api, ngày 2026-11-02); một tỷ giá cho cả ngày báo cáo, ngày trước và last7. 3 camp trùng tên `US_AA_ios_huonglnq_19/10` (loại IAP_ROAS), 1 camp `…15/10`; phân biệt bằng 4 ký tự đầu của ID.

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` · c652… | 226.665 | +23,1% | 7 | +40,0% (5 → 7, n nhỏ) | 32.491 | −11,9% | 2.362.582 · 42 · 56.215 |
| A2 | `US_AA_ios_huonglnq_19/10` · 5898… | 214.030 | +27,3% | 3 | +200% (1 → 3, n nhỏ) | 71.429 | −57,5% | 2.397.394 · 27 · 88.706 |
| A3 | `US_AA_ios_huonglnq_19/10` · 1dad… | 204.489 | +12,3% | 2 | −33,3% (3 → 2, n nhỏ) | 102.116 | +68,5% | 2.182.848 · 33 · 66.272 |
| A4 | `US_AA_ios_huonglnq_15/10` · ff87… | 0 | chưa có kỳ so sánh (ngày trước cũng 0) | 0 | chưa có kỳ so sánh | — | không tính được | 515.219 · 6 · 85.870 |
| | **Tổng AppLovin** | **645.184** | **+20,8%** | **12** | **+33,3% (9 → 12)** | **53.765** | **−9,4%** | 7.458.043 · 108 · 69.056 |

### Tổng 3 network (VND)

Tổng = Meta + `total_vnd_ex_meta` (TikTok + AppLovin). Cả 3 network đều lấy được số hôm nay.

| Network | Spend | Tỷ trọng Spend | Δ% Spend | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| Meta | 999.328 | 44,5% | +10,8% | 29 | +107,1% | 34.460 | −46,5% |
| TikTok | 602.142 | 26,8% | +0,1% | 20 | −13,0% | 30.107 | +15,1% |
| AppLovin | 645.184 | 28,7% | +20,8% | 12 | +33,3% | 53.765 | −9,4% |
| **Tổng 3 network** | **2.246.654** | 100% | **+10,2%** | **61** | **+32,6% (46 → 61)** | **36.831** | **−16,9% (44.305 → 36.831)** |
| *Tổng ex-Meta (TikTok + AppLovin)* | 1.247.326 | — | +9,8% | 32 | 0% (32 → 32) | 38.979 | +9,8% |
| *Tổng ex-Meta, last7* | 13.452.535 | — | — | 326 | — | 41.265 | — |

Tỷ trọng ngày trước: Meta 44,3% · TikTok 29,5% · AppLovin 26,2%. Tỷ trọng Install hôm nay: Meta 47,5% · TikTok 32,8% · AppLovin 19,7%. Last7 chỉ có cho TikTok/AppLovin (Meta không kèm last7), nên không có last7 cho tổng 3 network.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Cột Δ% = 01/11 so với 31/10. CTR, cvr tính theo %; ipm = Install/1.000 hiển thị. Tần suất chỉ Meta có (TikTok, AppLovin: nguồn không kèm).

#### Meta

**Cấp camp.** M1 (`US_AA_ios_claude_27/10`) PAUSED: mọi chỉ số ngày và ngày trước đều bằng 0 — đây là camp đã tắt, không phải Meta chưa trả dữ liệu (cộng dồn 338.588 Spend, 1.464 hiển thị, 15 clicks, 2 Install).

M2 — `US_AA_ios_huonglnq_26/10`

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 118.065 | 100.838 | +17,1% |
| Hiển thị | 657 | 533 | +23,3% |
| CPM | 179.703 | 189.189 | −5,0% |
| CTR | 2,283% | 0,938% | +143,4% |
| Clicks | 15 | 5 | +200% |
| cvr (cài/click) | 60,00% | 20,00% | +200% |
| ipm | 13,699 | 1,876 | +630,2% |
| Install | 9 | 1 | +800% (n nhỏ) |
| CPI | 13.118 | 100.838 | −87,0% |
| Tần suất | 1,012 | 1,053 | −3,9% |

M3 — `US_AA_ios_huonglnq_26/10_IGreel`

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 124.313 | 63.398 | +96,1% |
| Hiển thị | 512 | 231 | +121,6% |
| CPM | 242.799 | 274.450 | −11,5% |
| CTR | 1,758% | 2,597% | −32,3% |
| Clicks | 9 | 6 | +50,0% |
| cvr (cài/click) | 55,56% | 33,33% | +66,7% |
| ipm | 9,766 | 8,658 | +12,8% |
| Install | 5 | 2 | +150% (n nhỏ) |
| CPI | 24.863 | 31.699 | −21,6% |
| Tần suất | 1,143 | 1,100 | +3,9% |

M4 — `Test creative_AA_ios_huonglnq_15/10`

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 322.024 | 294.310 | +9,4% |
| Hiển thị | 1.650 | 1.516 | +8,8% |
| CPM | 195.166 | 194.136 | +0,5% |
| CTR | 2,545% | 1,847% | +37,8% |
| Clicks | 42 | 28 | +50,0% |
| cvr (cài/click) | 14,29% | 28,57% | −50,0% |
| ipm | 3,636 | 5,277 | −31,1% |
| Install | 6 | 8 | −25,0% (n nhỏ) |
| CPI | 53.671 | 36.789 | +45,9% |
| Tần suất | 1,086 | 1,063 | +2,1% |

M5 — `US_AA_ios_anhdm_22/9`

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 434.926 | 443.584 | −2,0% |
| Hiển thị | 2.430 | 2.356 | +3,1% |
| CPM | 178.982 | 188.278 | −4,9% |
| CTR | 2,346% | 1,698% | +38,2% |
| Clicks | 57 | 40 | +42,5% |
| cvr (cài/click) | 15,79% | 7,50% | +110,5% |
| ipm | 3,704 | 1,273 | +190,9% |
| Install | 9 | 3 | +200% (n nhỏ) |
| CPI | 48.325 | 147.861 | −67,3% |
| Tần suất | 1,089 | 1,053 | +3,4% |

Tổng Meta (4 camp đang bật; Tần suất không cộng được giữa các camp vì reach trùng nhau)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 999.328 | 902.130 | +10,8% |
| Hiển thị | 5.249 | 4.636 | +13,2% |
| CPM | 190.385 | 194.583 | −2,2% |
| CTR | 2,343% | 1,704% | +37,5% |
| Clicks | 123 | 79 | +55,7% |
| cvr (cài/click) | 23,58% | 17,72% | +33,0% |
| ipm | 5,525 | 3,020 | +82,9% |
| Install | 29 | 14 | +107,1% |
| CPI | 34.460 | 64.438 | −46,5% |

**Cấp ad set.** Mỗi camp đang bật chỉ có đúng 1 ad set còn chi tiêu, và số của ad set trùng khớp số camp (đã kiểm Spend, Install, CPI từng cặp) — bảng chỉ số ad set = bảng camp ở trên:

| Camp | Ad set đang chi | Spend 01/11 | Install | CPI | Ad set khác |
|---|---|---|---|---|---|
| M1 | `Night ver`, `Day ver` (campaign PAUSED) | 0 / 0 | 0 / 0 | — | cộng dồn Night ver 250.984 Spend · 2 Install · CPI 125.492; Day ver 87.604 Spend · 0 Install |
| M2 | `Cute animal_ Day ver` | 118.065 | 9 | 13.118 | — |
| M3 | `IG Reel` | 124.313 | 5 | 24.863 | — |
| M4 | `Naomii` | 322.024 | 6 | 53.671 | `US_Color peek`, `US_New`, `ID_New` đang PAUSED, 0 cả hai ngày |
| M5 | `Naomii` | 434.926 | 9 | 48.325 | — |

**Cấp ad (chỉ liệt kê ad có Spend ngày hoặc ngày trước > 0).** CTR theo %.

M2 — ad của `US_AA_ios_huonglnq_26/10`

| Ad | Spend 01/11 (Δ%) | Install (ngày trước) | CPI | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ gấu_Brush | 117.919 (+27,2%) | 9 (1) | 13.102 | 2,287 (1,008) | 27 (15) |
| Thỏ gấu_ASMR | 146 (chưa có kỳ so sánh) | 0 (0) | — | 0 | 0 (0) |
| Cá mèo_Before After | 0 (ngày trước 160) | 0 (0) | — | — | 0 (0) |
| Cá mèo | 0 (ngày trước 8.001) | 0 (0) | — | — | 0 (0) |

M3 — ad của `…26/10_IGreel`

| Ad | Spend 01/11 (Δ%) | Install (ngày trước) | CPI | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Brush | 104.614 (chưa có kỳ so sánh) | 3 (0) | 34.871 | 2,041 (—) | 39 (0) |
| Dots pattern | 8.307 (−85,2%) | 2 (2) | 4.154 (n=2, 0 click) | 0 (2,564) | 2 (8) |
| Color peek | 5.628 (chưa có kỳ so sánh) | 0 (0) | — | 0 | 0 (0) |
| Cat 2 | 4.988 (chưa có kỳ so sánh) | 0 (0) | — | 0 | 4 (0) |
| Forest escape ASMR | 776 (−87,8%) | 0 (0) | — | 0 (3,333) | 0 (2) |
| New brush & Palette · 5 brushes · Winter Camping | 0 (ngày trước 0 · 265 · 763) | 0 | — | — | 0 |

M4 — ad của `Test creative_AA_ios_huonglnq_15/10` (ad set `Naomii`)

| Ad | Spend 01/11 (Δ%) | Install (ngày trước) | CPI | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 172.373 (−8,1%) | 4 (6) | 43.093 | 2,134 (2,059) | 82 (73) |
| Chó 2 | 55.839 (−13,6%) | 1 (0) | 55.839 | 2,214 (0,968) | 16 (13) |
| Thỏ ngủ | 51.724 (chưa có kỳ so sánh) | 0 (0) | — | 4,762 (—) | 25 (0) |
| Mèo đêm | 22.954 (+2,2%) | 0 (1) | — | 3,774 (0,980) | 0 (0) |
| Chó sofa | 14.051 (+6,6%) | 0 (1) | — | 0 (1,613) | 10 (7) |
| Naomi's Collection | 2.858 (−48,2%) | 1 (0) | 2.858 (n=1) | 0 (10,526) | 0 (0) |
| Cối xay gió | 1.818 (+104,3%) | 0 (0) | — | 16,667 (0; 1 click/6 hiển thị) | 0 (0) |
| Gấu xanh | 407 (chưa có kỳ so sánh) | 0 (0) | — | 0 | 0 (0) |
| Pink house 2 | 0 (ngày trước 0) | 0 (0) | — | — | 0 (0) |

M5 — ad của `US_AA_ios_anhdm_22/9` (ad set `Naomii`)

| Ad | Spend 01/11 (Δ%) | Install (ngày trước) | CPI | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 416.937 (−2,3%) | 9 (3) | 46.326 | 2,236 (1,719) | 145 (149) |
| Chó sofa | 10.691 (−4,9%) | 0 (0) | — | 1,515 (1,786) | 2 (9) |
| Mèo đêm | 4.420 (+45,0%) | 0 (0) | — | 9,524 (0) | 0 (0) |
| Naomi's Collection | 2.747 (+30,1%) | 0 (0) | — | 15,385 (0) | 0 (0) |
| Chó 2 | 91 (−85,3%) | 0 (0) | — | 0 | 0 (0) |
| Thỏ ngủ | 40 (chưa có kỳ so sánh) | 0 (0) | — | 0 | 0 (0) |
| Gấu xanh · Pink house 2 | 0 · 0 (hiển thị: 0 · 1) | 0 | — | — | 0 |

#### TikTok

T2 (`…9969`, đang ENABLE): chi 0, 0 hiển thị, 0 Install cả ngày 01/11 và 31/10; Install ngày 31/10 = 4 dù chi 0 (ghi cho camp chi 0). Cấp ad set/ad: nguồn không kèm.

T1 — `US_AA_ios_huonglnq_26/10` (…0290)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 300.356 | 301.494 | −0,4% |
| Hiển thị | 2.401 | 2.211 | +8,6% |
| CPM | 125.096 | 136.361 | −8,3% |
| CTR | 1,374% | 0,859% | +60,0% |
| Clicks | 33 | 19 | +73,7% |
| cvr (cài/click) | 39,39% | 47,37% | −16,8% |
| ipm | 5,414 | 4,071 | +33,0% |
| Install | 13 | 9 | +44,4% (n nhỏ) |
| CPI | 23.104 | 33.499 | −31,0% |

T3 — `US_AA_ios_huonglnq_21/10` (…9666)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 301.786 | 300.095 | +0,6% |
| Hiển thị | 2.829 | 1.979 | +43,0% |
| CPM | 106.676 | 151.640 | −29,7% |
| CTR | 0,954% | 1,162% | −17,9% |
| Clicks | 27 | 23 | +17,4% |
| cvr (cài/click) | 25,93% | 39,13% | −33,7% |
| ipm | 2,474 | 4,548 | −45,6% |
| Install | 7 | 9 | −22,2% (n nhỏ) |
| CPI | 43.112 | 33.344 | +29,3% |

Tổng TikTok (ngày trước gồm 5 Install của camp chi 0: 4 từ T2, 1 từ camp `…12/10` đã tắt)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 602.142 | 601.589 | +0,1% |
| Hiển thị | 5.230 | 4.190 | +24,8% |
| CPM | 115.133 | 143.577 | −19,8% |
| CTR | 1,147% | 1,002% | +14,4% |
| Clicks | 60 | 42 | +42,9% |
| cvr (cài/click) | 33,33% | 54,76% | −39,1% |
| ipm | 3,824 | 5,489 | −30,3% |
| Install | 20 | 23 | −13,0% |
| CPI | 30.107 | 26.156 | +15,1% |

#### AppLovin

A4 (`…15/10`, ff87…): chi 0, 0 hiển thị, 0 Install cả hai ngày; last7 chi 515.219 · 6 Install → đã ngừng chi trong 2 ngày gần nhất. Nguồn không kèm trạng thái bật/tắt camp. Cấp ad set/ad: nguồn không kèm.

A1 — `US_AA_ios_huonglnq_19/10` (c652…)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 226.665 | 184.117 | +23,1% |
| Hiển thị | 253 | 123 | +105,7% |
| CPM | 895.832 | 1.496.921 | −40,2% |
| CTR | 87,352% | 90,244% | −3,2% |
| Clicks | 221 | 111 | +99,1% |
| cvr (cài/click) | 3,17% | 4,50% | −29,6% |
| ipm | 27,668 | 40,650 | −31,9% |
| Install | 7 | 5 | +40,0% (n nhỏ) |
| CPI | 32.491 | 36.875 | −11,9% |

A2 — `US_AA_ios_huonglnq_19/10` (5898…)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 214.030 | 168.130 | +27,3% |
| Hiển thị | 206 | 99 | +108,1% |
| CPM | 1.038.432 | 1.698.831 | −38,9% |
| CTR | 90,291% | 89,899% | +0,4% |
| Clicks | 186 | 89 | +109,0% |
| cvr (cài/click) | 1,61% | 1,12% | +43,8% |
| ipm | 14,563 | 10,101 | +44,2% |
| Install | 3 | 1 | +200% (n nhỏ) |
| CPI | 71.429 | 168.130 | −57,5% |

A3 — `US_AA_ios_huonglnq_19/10` (1dad…)

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 204.489 | 182.054 | +12,3% |
| Hiển thị | 173 | 181 | −4,4% |
| CPM | 1.181.291 | 1.006.457 | +17,4% |
| CTR | 89,017% | 91,160% | −2,4% |
| Clicks | 154 | 165 | −6,7% |
| cvr (cài/click) | 1,30% | 1,82% | −28,6% |
| ipm | 11,561 | 16,575 | −30,3% |
| Install | 2 | 3 | −33,3% (n nhỏ) |
| CPI | 102.116 | 60.599 | +68,5% |

Tổng AppLovin

| Chỉ số | 01/11 | 31/10 | Δ% |
|---|---|---|---|
| Spend | 645.184 | 534.301 | +20,8% |
| Hiển thị | 632 | 403 | +56,8% |
| CPM | 1.020.861 | 1.325.809 | −23,0% |
| CTR | 88,77% | 90,57% | −2,0% |
| Clicks | 561 | 365 | +53,7% |
| cvr (cài/click) | 2,14% | 2,47% | −13,2% |
| ipm | 18,987 | 22,333 | −15,0% |
| Install | 12 | 9 | +33,3% |
| CPI | 53.765 | 59.367 | −9,4% |

### 2.2 Vấn đề

Cách đọc: CPI = CPM ÷ ipm; ipm ≈ CTR × cvr × 10. Đã kiểm lại phép tách trên từng camp (khớp số nguồn).

**Verdict:** ngày 01/11 CPI chung 36.831 tốt hơn ngày trước 16,9% (44.305), nhưng phần lớn là Meta hồi từ một ngày xấu bất thường, không phải cải thiện bền. Hai ngày Meta gộp lại: 1.901.458 Spend ÷ 43 Install = **44.220 — bằng 99,7% mốc 44.336**. Vấn đề cần xử lý: M4 xấu đi (CPI +45,9%), A3 xấu đi (+68,5%, n=2), hai camp không chi (T2, A4), và camp Claude M1 cộng dồn 382% mốc.

**Meta — CPI 34.460, −46,5% do chuyển đổi, không phải do giá.**
- Tách: CPM −2,2% (giá hiển thị gần như đứng), ipm +82,9% = CTR +37,5% × cvr +33,0%. Toàn bộ cải thiện nằm ở CTR và cvr.
- Camp kéo lên: M5 (Install 3 → 9, CPI 147.861 → 48.325; ipm +190,9%, trong đó cvr 7,50% → 15,79%) và M2 (Install 1 → 9, CPI 100.838 → 13.118; CTR 0,938% → 2,283%, cvr 20% → 60%). Đóng góp Install: M2 +8, M5 +6, M3 +3, M4 −2 (tổng +15).
- Ngày trước là ngày xấu: CPI Meta 64.438 = 145% mốc (M5 147.861, M2 100.838). Hôm nay 34.460 = 78% mốc. Cả hai nằm hai phía của mốc, trung bình hai ngày ≈ mốc → chưa đủ cơ sở gọi là xu hướng cải thiện.
- M2: 9 Install / 15 clicks, **n nhỏ** (ngày trước 1 Install). 99,9% Spend ngày (117.919/118.065) chạy qua ad `Thỏ gấu_Brush` (CPI 13.102); cộng dồn ad này 17 Install, CPI 31.314 — CPI ngày hôm nay thấp hơn hẳn mức cộng dồn, không nên ngoại suy.
- M5: ad `Thỏ xem phim` chiếm 95,9% Spend (416.937/434.926), 9/9 Install của camp. CPI ngày 48.325 vẫn cao hơn cộng dồn 38.311 (+26,1%): CPM ngày 178.982 thấp hơn cộng dồn 193.603, CTR ngày 2,346% cao hơn cộng dồn 2,062%; chỉ cvr thấp hơn (15,79% vs 24,51% cộng dồn) → ipm 3,704 vs 5,053 cộng dồn (−26,7%). Hai ngày liên tiếp (31/10 + 01/11): 878.510 Spend ÷ 12 Install = 73.209 (165% mốc) — cvr là yếu tố kéo CPI M5 lên so với mức cộng dồn.
- M4 (xấu đi): CPM +0,5% (không đổi), CTR +37,8% nhưng cvr −50,0% (28,57% → 14,29%) → ipm −31,1%, CPI +45,9% (53.671 = 121% mốc). Click nhiều hơn nhưng click→cài giảm một nửa. Theo ad: `Thỏ xem phim` Install 6 → 4 (CPI 31.271 → 43.093); `Thỏ ngủ` mới chi 51.724 (16,1% camp, 11 clicks, CTR 4,762%) nhưng 0 Install — vừa kéo CTR lên vừa kéo cvr xuống; cộng dồn ad này 115.863 Spend · 1 Install. M4 cộng dồn vẫn 82% mốc (n=146) nên chưa đáng lo, nhưng chênh giữa hôm nay và cộng dồn là tín hiệu cần theo dõi 2–3 ngày.
- M3: CPI −21,6% nhờ cvr 33,33% → 55,56% (CTR −32,3%, CPM −11,5%). Spend chuyển từ `Dots pattern` (ngày trước 55.998, 88% camp) sang `Brush` (104.614, 84% camp, 3 Install CPI 34.871, cộng dồn 3 Install CPI 54.092). `Dots pattern` 2 Install với 0 click trong ngày (33 hiển thị) → CPI 4.154 không đủ cơ sở tin; cộng dồn ad này 7 Install, CPI 33.781. M3 cộng dồn 98% mốc (n=15).
- Tần suất: cả 4 camp 1,01–1,14 trong ngày (cộng dồn M5 1,87, M4 1,42, M3 1,32, M2 1,12) → chưa có dấu hiệu bão hoà ở mức camp trong ngày.

**Đối chiếu cờ `flags` (kiểm lại từng cờ):**
- **P1 — M1 CPI cộng dồn 169.294 vs mốc 44.336 (382%): đúng, đã kiểm.** n=2 Install / 338.588 Spend (chưa đủ mẫu). CPM cộng dồn 231.276 nằm trong khoảng của các camp khác (188.613–256.359) → không phải do giá. Nguyên nhân là chuyển đổi: ipm 1,366 (các camp M2–M5 cộng dồn 2,83–5,92), CTR 1,025% (thấp hơn 1,28–2,13%), cvr 13,33% (2/15 click; các camp khác 22–37%). Camp đang PAUSED; Install đến từ ad `1510_bear-beanbag-laptop` (212.059 Spend · 2 Install · CPI 106.030); `Day ver` 87.604 Spend · 0 Install.
- **P2 — 6 ad "đang bật nhưng 0 hiển thị trong ngày": đúng, đã kiểm.** `Cá mèo_Before After` (cộng dồn 27.234 · 1 Install) và `Cá mèo` (45.088 · 0 Install) trong M2; `New brush & Palette` (8.842 · 0), `5 brushes` (8.938 · 0), `Winter Camping` (4.446 · 0) trong M3; `Pink house 2` trong M4 (103 · 0); `Gấu xanh` trong M5 (59.170 · 0). Cơ chế: Spend dồn vào ad dẫn đầu (M2 99,9% vào `Thỏ gấu_Brush`; M5 95,9% vào `Thỏ xem phim`; M3 84,2% vào `Brush`) — các ad còn lại hầu như không được phân phối. Số cộng dồn trên cho thấy chúng đã chi nhưng chưa tạo Install.
- **P3 — M2 (33.861, 76% mốc) và M5 (38.311, 86% mốc) "đủ điều kiện xét tăng ngân sách": đúng theo luật cố định (≤ 90% mốc = 39.902; chi đủ ngân sách: M2 118% của 100.000, M5 109% của 400.000).** Kiểm thêm: M2 n=19 Install, mới chạy 7 ngày; M5 hai ngày gần nhất CPI 73.209 (xem trên). Mốc 44.336 gồm cả M2–M5 (n=343, riêng M5 chiếm 212 Install = 62%) nên M5 đang so với một mốc có chính nó.
- M3 (98% mốc) và M4 (82% mốc nhưng CPI ngày 121%) không thuộc diện tăng ngân sách.

**TikTok — CPI 30.107 (+15,1%): ngày trước có 5 Install ghi cho camp chi 0 nên CPI ngày trước thấp (26.156).**
- Install ngày trước 23 gồm 5 Install ghi cho camp chi 0 (T2: 4; camp `…12/10` đã tắt: 1).
- Tách tổng: CPM −19,8% (giá tốt hơn), ipm −30,3% (CTR +14,4% nhưng cvr −39,1%) → CPI +15,1%.
- T1: CPI 23.104 (−31,0%); ipm +33,0% (CTR +60,0%, cvr −16,8%), CPM −8,3%. So last7 31.559: CPI −26,8%, ipm 5,414 vs 2,507 (+116%), CPM 125.096 vs 79.122 (+58,1%). n=13.
- T3 (xấu đi): CPI 43.112 (+29,3% so ngày trước; +36,9% so last7 31.482). CPM −29,7% nhưng ipm −45,6% (CTR −17,9%, cvr −33,7%). So last7: ipm 2,474 vs 2,501 (đứng), CPM 106.676 vs 78.748 (+35,5%) → so với last7 là giá hiển thị cao hơn, so với ngày trước là chuyển đổi kém hơn. n=7, **n nhỏ**.
- T2: ENABLE nhưng chi 0 hai ngày liền (last7 chi 969.213 · 26 Install → đã chi trong 26–30/10 rồi dừng). Install 31/10 = 4 với chi 0; 01/11 = 0. Lý do dừng giao: dữ liệu hiện có (trạng thái camp, last7) chưa đủ — cần trường **trạng thái giao ad group** và **ngân sách ad group** của camp 1880100546919969 từ TikTok Ads Manager.

**AppLovin — CPI 53.765 (−9,4%), vẫn là network đắt nhất.**
- Tách tổng: CPM −23,0%, ipm −15,0% (CTR −2,0%, cvr −13,2%) → CPI −9,4%. Cải thiện đến từ giá hiển thị rẻ hơn, chuyển đổi kém đi.
- A1 (n=7): CPI 32.491 (−11,9%; so last7 56.215: −42,2%); CPM −40,2% bù ipm −31,9%. A2 (n=3): CPI 71.429 (−57,5%; so last7 88.706: −19,5%) nhờ ipm +44,2%, CPM −38,9%.
- A3 (xấu đi, **n=2**): CPI 102.116 (+68,5%; +54,1% so last7 66.272): CPM +17,4%, ipm −30,3% (cvr −28,6%). Chưa đủ mẫu để kết luận.
- A4: chi 0 hai ngày (last7 515.219 · 6 Install); nguồn không có trạng thái camp nên chưa phân biệt được "đã tắt" với "ngừng giao".
- Lưu ý đo lường: CTR AppLovin 87–91% và CPM 0,9–1,2 triệu — clicks gần bằng hiển thị, khác hẳn chuẩn đo Meta/TikTok (CTR 1–2%); không so trực tiếp CTR/CPM/ipm AppLovin với network khác, chỉ so CPI. Doanh thu AppLovin ghi nhận 7 ngày (`sales_vnd_7d`) tổng 154.720 so với Spend last7 7.458.043 (2,1%) — chỉ tham khảo.
- So với last7 của chính network: CPI hôm nay 53.765 vs 69.056 (−22,1%).

**Network nào kéo/giữ chung cuộc hôm nay:**
- **Meta kéo xuống:** +15 Install, bằng toàn bộ mức tăng +15 của tổng (TikTok −3, AppLovin +3); CPI ex-Meta = 38.979 (+9,8% so ngày trước).
- **TikTok giữ:** CPI thấp nhất 3 network (30.107) với 26,8% Spend; số Install giảm so với ngày trước (ngày trước có 5 Install của camp chi 0).
- **AppLovin kéo lên:** 28,7% Spend nhưng 19,7% Install; CPI 53.765 cao hơn CPI chung 46%. Bỏ AppLovin, CPI 2 network còn lại = 32.683.

### 2.3 Đề xuất hướng tối ưu tiếp theo

Tất cả đề xuất **chờ người duyệt, không tự thực thi.** TikTok/AppLovin: không đề xuất tăng ngân sách (chưa có mốc CPI kiểm chứng); nguồn không kèm ad set/ad nên không có đề xuất creative cho 2 network này.

**(a) Campaign (ngân sách, ad set, phân phối)**

| Priority | Network · Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | Meta · M1 (Claude, PAUSED) | Giữ PAUSED; không bật lại với creative hiện có (`1510_*`, `1910_*`, `1410_*`) | CPI cộng dồn 169.294 = 382% mốc, ipm 1,366 và cvr 13,33% thấp hơn mọi camp khác (n=2, chưa đủ mẫu) | Không tiêu thêm; chỉ bật lại khi có creative mới và CPI ≤ 44.336 sau 3 ngày |
| P2 | Meta · M2 (`…huonglnq_26/10`) | Tăng ngân sách +20%: 100.000 → 120.000 (dưới trần 1.000.000) — chỉ duyệt nếu chấp nhận mẫu nhỏ (n=19) | CPI cộng dồn 33.861 = 76% mốc (≤ 90%) và chi 118% ngân sách | CPI cộng dồn giữ ≤ 39.902; Install/ngày ~ +20% |
| P2 | Meta · M5 (`…anhdm_22/9`) | Giữ 400.000, **chưa** tăng; xét lại sau 3 ngày | Đủ điều kiện theo luật (86% mốc, chi 109%) nhưng 2 ngày gần nhất CPI 73.209 (165% mốc), cvr kém | CPI 2 ngày liền ≤ 44.336 trước khi xét +20% (480.000) |
| P2 | Meta · M4 (Test creative) | Giữ nguyên, không tăng; theo dõi 2–3 ngày; kiểm tra ngân sách ở cấp ad set `Naomii` (camp daily_budget = 0, dữ liệu không kèm ngân sách ad set) | CPI ngày 53.671 (121% mốc), cvr −50,0%; cộng dồn vẫn 82% mốc | CPI ngày về ≤ 44.336; cvr ≥ 20% |
| P3 | Meta · M3 (IGreel) | Giữ 100.000, không tăng | CPI cộng dồn 43.273 = 98% mốc, không đủ điều kiện tăng; chi 124% ngân sách | CPI cộng dồn ≤ 39.902 trước khi xét tăng |
| P2 | TikTok · T2 (`…9969`) | Kiểm tra lý do dừng giao (trạng thái giao + ngân sách ad group); nếu không còn dùng thì chuyển DISABLE | ENABLE nhưng chi 0 hai ngày liền, last7 còn 969.213 | Camp có chi trở lại hoặc gọn danh sách camp bật |
| P3 | TikTok · T3 (`…9666`) | Giữ ngân sách, theo dõi 2 ngày; không đổi phân phối | CPI 43.112 so last7 31.482 (+36,9%); CPM +35,5% so last7, ipm đi ngang (n=7) | CPI ≤ 31.482 (last7) |
| P3 | TikTok · T1 (`…0290`) | Giữ nguyên | CPI 23.104, thấp nhất 3 camp bật của TikTok (n=13) | CPI ≤ 31.559 (last7) |
| P3 | AppLovin · A3 (`1dad…`) | Giữ, theo dõi 2 ngày; nếu CPI vẫn > last7 (66.272) thì xét giảm ngân sách | CPI 102.116 (+54,1% so last7) nhưng n=2 | CPI ≤ 66.272 |
| P3 | AppLovin · A4 (`ff87…`) | Xác nhận trạng thái trong AppLovin (đang tắt hay ngừng giao) | Chi 0 hai ngày, last7 515.219 · 6 Install | Làm rõ trạng thái |

**(b) Creative asset (Meta — chỉ Meta có dữ liệu cấp ad)**

| Priority | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|
| P2 | Tắt ad `Thỏ ngủ` trong M4 (và `Thỏ ngủ` trong M5 chi 40, cộng dồn 212.337 · 1 Install) | M4: chi 51.724 ngày, 11 clicks, 0 Install; cộng dồn 115.863 · 1 Install | Spend dồn về `Thỏ xem phim`/`Chó 2`; CPI M4 ngày ≤ 44.336 |
| P2 | Giữ `Thỏ gấu_Brush` (M2) và `Thỏ xem phim` (M4, M5) làm ad chủ lực; thêm 2 biến thể cho `Thỏ gấu_Brush`, mỗi biến thể chỉ đổi 1 yếu tố (hook 3 giây đầu hoặc dòng chữ CTA) | Cộng dồn `Thỏ gấu_Brush` cvr 38,64% nhưng CTR 1,53% và thruplay/hiển thị 4,0%, thấp hơn `Thỏ xem phim` M5 (CTR 2,07%, thruplay 7,6%); đây là giả thuyết cần test, chưa phải kết luận | CTR ≥ 2% giữ cvr ≥ 30%; CPI ≤ 39.902 |
| P3 | Tắt các ad 0 hiển thị đã tiêu mà chưa có Install: `Cá mèo` (45.088), `Gấu xanh` M5 (59.170), `New brush & Palette` (8.842), `5 brushes` (8.938), `Winter Camping` (4.446), `Forest escape ASMR` (34.452) | Spend dồn vào ad dẫn đầu nên các ad này không còn được phân phối (cờ P2 đã xác nhận) | Gọn ad set; spend tập trung ad đang có Install |
| P3 | Giữ theo dõi `Dots pattern` (M3), không đổi | 2 Install ngày với 0 click nên CPI 4.154 không đáng tin; cộng dồn 33.781 (n=7) | Đủ ≥ 10 Install để đánh giá |
| P3 | Làm bộ creative mới thay cho bộ cũ của M1, dựng theo cấu trúc ad đang thắng (`Thỏ gấu_Brush`, `Thỏ xem phim`) thay vì tiếp tục 3 series `1510_/1910_/1410_` | M1 cộng dồn 2 Install / 15 clicks, ipm 1,366 thấp hơn các camp còn lại | M1 mới: cvr ≥ 20%, CPI ≤ 44.336 sau ≥ 10 Install |

---

## 3. Tổng kết

- **Meta tốt hơn ngày trước:** Install 14 → 29, CPI 64.438 → 34.460 (−46,5%) nhờ CTR và cvr, không phải giá; nhưng hai ngày gộp CPI = 44.220, bằng mốc → chưa phải xu hướng.
- **TikTok:** Spend đi ngang (+0,1%), CPI 30.107 (+15,1%) do ngày trước có 5 Install của camp chi 0 làm CPI thấp. **AppLovin:** CPI 53.765 (−9,4%) nhưng vẫn đắt nhất, 28,7% Spend / 19,7% Install.
- **Tổng 3 network:** Spend 2.246.654 (+10,2%), Install 61 (+32,6%), CPI 36.831 (−16,9%).
- **Vấn đề lớn nhất:** M4 xấu đi (CPI +45,9%, cvr −50,0%, ad `Thỏ ngủ` 51.724 chi / 0 Install); M5 hai ngày gần nhất CPI 165% mốc; T2 và A4 không chi; M1 cộng dồn 382% mốc (n=2).
- **Cần duyệt hôm nay:** (1) tắt ad `Thỏ ngủ`; (2) +20% ngân sách M2 (n=19) hoặc giữ; (3) kiểm tra T2/A4 vì sao không chi; (4) giữ M1 PAUSED.

**Note**

- Nguồn: Meta `camp_data_2026-11-01.json` (account `act_2284374015311688`, cửa sổ baseline 2026-10-19..2026-11-01); TikTok + AppLovin `net_data_2026-11-01.json`. Không gọi lại API; không chạy script kéo dữ liệu.
- AppLovin: chi tiêu gốc USD, **là số quy đổi** theo tỷ giá hiện nay 1 USD = 25.787 VND (2026-11-02 · open-er-api), một tỷ giá cho cả ngày báo cáo, ngày trước và last7; ngày AppLovin tính theo UTC.
- TikTok: Install là số tổng của network; số 01/11 chưa chốt. Chỉ 3 camp đang bật được liệt kê; 5 camp đã tắt (`CA_…23/10`, `AU_…22/10`, `US_…22/10`, `US_…20/10`, `US_…12/10`) chi 0 hai ngày, chỉ nằm trong cột last7 của dòng tổng TikTok. Camp `…12/10` đã tắt nhưng còn 1 Install ghi cho ngày 31/10.
- Cả 3 network đều lấy được số hôm nay; không có network thiếu dữ liệu. Meta: M1 = 0 vì camp PAUSED, không phải Meta chưa trả số.
- Mốc Meta (CPI gộp 14 ngày 44.336, n=343 Install) tính từ 4 camp không do Claude lên (M2, M3, M4, M5) nên các camp này tự so với chính mình; `median_cpi_vnd` 43.514 chỉ tham khảo. Mốc và trần ngân sách (`scale_ceiling_vnd` 1.000.000) chỉ có cho Meta.
- n nhỏ (< 10 Install): M2, M3, M4, M5 ở cấp ngày; mọi camp TikTok T1/T3 và AppLovin A1–A3 ở cấp ngày; mọi ad ngoại trừ `Thỏ xem phim` M5 (9 Install). Kết luận ở cấp ngày dùng làm tín hiệu theo dõi, không dùng để quyết định mạnh.
- Frequency không có cho TikTok/AppLovin; creative cấp ad chỉ có ở Meta. Đề xuất ở 2.3 chưa thực thi, chờ người duyệt.
