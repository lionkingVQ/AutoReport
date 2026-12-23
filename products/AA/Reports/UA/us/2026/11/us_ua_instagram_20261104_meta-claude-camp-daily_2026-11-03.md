# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 03/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-04
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-03 so với ngày liền trước (2026-11-02) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_daily_2026-11-03.json` (Meta Ads, account `act_2284374015311688`) · `net_data_daily_2026-11-03.json` (TikTok Ads, AppLovin) · `quality_daily_2026-11-03.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. **Meta:** 6 camp trong tài khoản — **2 camp Claude lên** (M1 `US_AA_ios_claude_2/11` đang ACTIVE, ngày 2; M2 `US_AA_ios_claude_27/10` đang PAUSED) và **4 camp người khác lên** (M3 `huonglnq_26/10`, M4 `huonglnq_26/10_IGreel`, M5 `Test creative…huonglnq_15/10`, M6 `anhdm_22/9`, đang bật). **TikTok:** 4 camp ENABLE đang chi (T1, T3 và 2 camp mới T4, T5 tạo 03/11) + 2 camp DISABLE (T2, T6 AU). **AppLovin:** 4 camp (A1–A4). TikTok, AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq`, coi là camp người khác lên. Camp Claude **chưa đủ mẫu** (M1: 4 Install sau 2 ngày; M2: 2 Install từ lúc bắt đầu).

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 03/11 chi 2.832.596 VND (+22,9%), 54 Install (−11,5%), CPI chung 52.456 — xấu hơn ngày trước 38,8% (37.782). Meta CPI 55.289 (+46,2%), TikTok 52.406 (+65,8%), AppLovin 47.732 (+2,2%).
- **Nguyên nhân chính:** TikTok chi thêm 395.318 chủ yếu vào 2 camp mới T4, T5 (3 Install, CPI 131.862); Meta mất 7 Install (M6 13 → 7) do cvr 24,17% → 16,30% trong khi CPM rẻ hơn 4,0%.
- **Cần quyết:** +20% ngân sách M3; +20% AppLovin A2, A3 (n nhỏ); đổi hook TikTok T4; giữ M5, M6 và camp Claude M1 (kiểm lại dữ liệu 04/11).
- **Rủi ro lớn nhất:** n nhỏ ở mọi camp (dưới 10 Install/ngày); camp Claude M1 CPI cộng dồn 208% mốc với n=4; phân phối dồn vào 1 ad mỗi camp Meta (89–100% Spend).

Quy ước: Δ% = 03/11 so với 02/11. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. n nhỏ = dưới 10 Install. Mọi số đều VND.

### Meta (5 camp đang chạy + 1 camp Claude PAUSED)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_2/11` (Claude, ACTIVE) | 271.076 | +156,1% | 2 | 0% (2 → 2, n nhỏ) | 135.538 | +156,1% |
| M2 | `US_AA_ios_claude_27/10` (Claude, PAUSED) | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| M3 | `US_AA_ios_huonglnq_26/10` | 100.009 | −5,7% | 3 | −25,0% (4 → 3, n nhỏ) | 33.336 | +25,8% |
| M4 | `US_AA_ios_huonglnq_26/10_IGreel` | 96.110 | −22,6% | 2 | −60,0% (5 → 2, n nhỏ) | 48.055 | +93,4% |
| M5 | `Test creative_AA_ios_huonglnq_15/10` | 319.487 | −7,4% | 8 | +60,0% (5 → 8, n nhỏ) | 39.936 | −42,1% |
| M6 | `US_AA_ios_anhdm_22/9` | 429.689 | +3,3% | 7 | −46,2% (13 → 7, n nhỏ) | 61.384 | +91,9% |
| | **Tổng Meta** | **1.216.371** | **+10,9%** | **22** | **−24,1% (29 → 22)** | **55.289** | **+46,2% (37.826 → 55.289)** |

Cộng dồn từ lúc bắt đầu (mốc baseline Meta = CPI gộp 14 ngày **45.379**, n = 329 Install, 4 camp không do Claude lên M3–M6, cửa sổ 21/10–03/11):

| Mã | Bắt đầu | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|
| M1 | 2026-11-02 | 376.932 | 4 | 94.233 | 208% (n=4, chưa đủ mẫu) |
| M2 | 2026-10-27 | 338.588 | 2 | 169.294 | 373% (n=2, chưa đủ mẫu) |
| M3 | 2026-10-26 | 849.376 | 26 | 32.668 | 72% (n=26) |
| M4 | 2026-10-26 | 869.445 | 22 | 39.520 | 87% (n=22) |
| M5 | 2026-10-15 | 5.962.948 | 159 | 37.503 | 83% (n=159) |
| M6 | 2026-09-22 | 28.698.017 | 747 | 38.418 | 85% (n=747) |
| | **Tổng Meta** | **37.095.306** | **960** | **38.641** | 85% |

### TikTok (Install là số tổng của network)

| Mã | Camp · ID | Trạng thái | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_26/10` · …0290 | ENABLE | 300.798 | +0,2% | 9 | 0% (9 → 9, n nhỏ) | 33.422 | +0,2% | 1.905.076 · 65 · 29.309 |
| T2 | `US_AA_ios_huonglnq_26/10` · …9969 | DISABLE | 0 | 0 → 0 | 0 | ngày trước 1 | — (chi 0) | — | 568.524 · 21 · 27.073 |
| T3 | `US_AA_ios_huonglnq_21/10` · …9666 | ENABLE | 299.322 | −0,2% | 7 | −22,2% (9 → 7, n nhỏ) | 42.760 | +28,3% | 1.899.057 · 56 · 33.912 |
| T4 | `US_AA_ios_huonglnq_3/11` · …6113 | ENABLE (tạo 03/11) | 193.258 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh | 193.258 (n=1) | chưa có kỳ so sánh | 193.258 · 1 · 193.258 |
| T5 | `US_AA_ios_huonglnq_3/11` · …6482 | ENABLE (tạo 03/11) | 202.329 | chưa có kỳ so sánh | 2 | chưa có kỳ so sánh | 101.165 (n=2) | chưa có kỳ so sánh | 202.329 · 2 · 101.165 |
| T6 | `AU_AA_ios_huonglnq_22/10` · …8193 | DISABLE | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 34.845 · 0 · — |
| | **Tổng TikTok** | | **995.707** | **+65,8%** | **19** | **0% (19 → 19)** | **52.406** | **+65,8% (31.599 → 52.406)** | 4.803.089 · 145 · 33.125 |

Install ngày trước 19 gồm 1 Install ghi cho T2 (chi 0, số tổng của network).

### AppLovin (chi tiêu là số quy đổi từ USD; 1 USD = 25.769,07 VND, open-er-api, 2026-11-04)

3 camp trùng tên `US_AA_ios_huonglnq_19/10` (loại IAP_ROAS), 1 camp `…15/10`; phân biệt bằng 4 ký tự đầu của ID.

| Mã | Camp · ID | Spend | Δ% | Install | Δ% | CPI | Δ% | last7: Spend · Install · CPI |
|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` · c652… | 212.852 | +16,8% | 3 | −50,0% (6 → 3, n nhỏ) | 70.865 | +133,1% | 1.959.480 · 36 · 54.373 |
| A2 | `US_AA_ios_huonglnq_19/10` · 5898… | 197.133 | −5,8% | 6 | +100% (3 → 6, n nhỏ) | 32.727 | −53,1% | 1.972.622 · 28 · 70.350 |
| A3 | `US_AA_ios_huonglnq_19/10` · 1dad… | 210.533 | −2,5% | 4 | 0% (4 → 4, n nhỏ) | 52.569 | −2,9% | 1.822.131 · 29 · 62.877 |
| A4 | `US_AA_ios_huonglnq_15/10` · ff87… | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 258 · 0 · — |
| | **Tổng AppLovin** | **620.518** | **+2,2%** | **13** | **0% (13 → 13)** | **47.732** | **+2,2% (46.721 → 47.732)** | 5.754.491 · 93 · 61.876 |

### Tổng 3 network (VND)

Tổng = Meta + `total_vnd_ex_meta` (TikTok + AppLovin). Cả 3 network đều có số ngày 03/11.

| Network | Spend | Tỷ trọng Spend | Δ% Spend | Install | Tỷ trọng Install | Δ% Install | CPI | Δ% CPI |
|---|---|---|---|---|---|---|---|---|
| Meta | 1.216.371 | 42,9% | +10,9% | 22 | 40,7% | −24,1% | 55.289 | +46,2% |
| TikTok | 995.707 | 35,2% | +65,8% | 19 | 35,2% | 0% | 52.406 | +65,8% |
| AppLovin | 620.518 | 21,9% | +2,2% | 13 | 24,1% | 0% | 47.732 | +2,2% |
| **Tổng 3 network** | **2.832.596** | 100% | **+22,9% (2.304.717 → 2.832.596)** | **54** | 100% | **−11,5% (61 → 54)** | **52.456** | **+38,8% (37.782 → 52.456)** |
| *Tổng ex-Meta (TikTok + AppLovin)* | 1.616.225 | — | +33,8% | 32 | — | 0% (32 → 32) | 50.507 | +33,8% |
| *Tổng ex-Meta, last7* | 10.557.580 | — | — | 238 | — | — | 44.360 | — |

Tỷ trọng Spend ngày trước: Meta 47,6% · TikTok 26,0% · AppLovin 26,4%. Last7 chỉ có cho TikTok/AppLovin (Meta không kèm last7), nên không có last7 cho tổng 3 network.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Cột Δ% = 03/11 so với 02/11. CTR, cvr theo %; cvr = Install/Clicks; ipm = Install/1.000 hiển thị. Tần suất chỉ Meta có (TikTok, AppLovin: nguồn không kèm).

#### Meta

**Cấp camp.** M2 (`US_AA_ios_claude_27/10`) PAUSED: mọi chỉ số ngày 03/11 và 02/11 bằng 0 — camp đã tắt, không phải Meta chưa trả số (cộng dồn 338.588 Spend, 1.464 hiển thị, 15 clicks, 2 Install).

M1 — `US_AA_ios_claude_2/11` (Claude, ngày 2)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 271.076 | 105.856 | +156,1% |
| Hiển thị | 1.419 | 468 | +203,2% |
| CPM | 191.033 | 226.188 | −15,5% |
| CTR | 0,564% | 1,709% | −67,0% |
| Clicks | 8 | 8 | 0% |
| cvr (cài/click) | 25,00% | 25,00% | 0% |
| ipm | 1,409 | 4,274 | −67,0% |
| Install | 2 | 2 | 0% (n nhỏ) |
| CPI | 135.538 | 52.928 | +156,1% |
| Tần suất | 1,167 | 1,144 | +2,0% |

M3 — `US_AA_ios_huonglnq_26/10`

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 100.009 | 106.009 | −5,7% |
| Hiển thị | 625 | 622 | +0,5% |
| CPM | 160.014 | 170.432 | −6,1% |
| CTR | 2,400% | 1,768% | +35,7% |
| Clicks | 15 | 11 | +36,4% |
| cvr (cài/click) | 20,00% | 36,36% | −45,0% |
| ipm | 4,800 | 6,431 | −25,4% |
| Install | 3 | 4 | −25,0% (n nhỏ) |
| CPI | 33.336 | 26.502 | +25,8% |
| Tần suất | 1,033 | 1,018 | +1,5% |

M4 — `US_AA_ios_huonglnq_26/10_IGreel`

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 96.110 | 124.233 | −22,6% |
| Hiển thị | 456 | 564 | −19,1% |
| CPM | 210.768 | 220.271 | −4,3% |
| CTR | 1,096% | 3,014% | −63,6% |
| Clicks | 5 | 17 | −70,6% |
| cvr (cài/click) | 40,00% | 29,41% | +36,0% |
| ipm | 4,386 | 8,865 | −50,5% |
| Install | 2 | 5 | −60,0% (n nhỏ) |
| CPI | 48.055 | 24.847 | +93,4% |
| Tần suất | 1,101 | 1,133 | −2,8% |

M5 — `Test creative_AA_ios_huonglnq_15/10`

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 319.487 | 344.935 | −7,4% |
| Hiển thị | 1.994 | 2.039 | −2,2% |
| CPM | 160.224 | 169.169 | −5,3% |
| CTR | 2,157% | 1,520% | +41,9% |
| Clicks | 43 | 31 | +38,7% |
| cvr (cài/click) | 18,60% | 16,13% | +15,3% |
| ipm | 4,012 | 2,452 | +63,6% |
| Install | 8 | 5 | +60,0% (n nhỏ) |
| CPI | 39.936 | 68.987 | −42,1% |
| Tần suất | 1,113 | 1,090 | +2,1% |

M6 — `US_AA_ios_anhdm_22/9`

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 429.689 | 415.918 | +3,3% |
| Hiển thị | 2.688 | 2.523 | +6,5% |
| CPM | 159.855 | 164.851 | −3,0% |
| CTR | 2,381% | 2,101% | +13,3% |
| Clicks | 64 | 53 | +20,8% |
| cvr (cài/click) | 10,94% | 24,53% | −55,4% |
| ipm | 2,604 | 5,153 | −49,5% |
| Install | 7 | 13 | −46,2% (n nhỏ) |
| CPI | 61.384 | 31.994 | +91,9% |
| Tần suất | 1,032 | 1,072 | −3,7% |

Tổng Meta (Tần suất không cộng được giữa các camp vì reach trùng nhau)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 1.216.371 | 1.096.951 | +10,9% |
| Hiển thị | 7.182 | 6.216 | +15,5% |
| CPM | 169.357 | 176.473 | −4,0% |
| CTR | 1,880% | 1,931% | −2,6% |
| Clicks | 135 | 120 | +12,5% |
| cvr (cài/click) | 16,30% | 24,17% | −32,6% |
| ipm | 3,063 | 4,665 | −34,3% |
| Install | 22 | 29 | −24,1% |
| CPI | 55.289 | 37.826 | +46,2% |

**Cấp ad set.** M1 có 2 ad set cùng chi (bảng dưới); M3, M4, M5, M6 mỗi camp chỉ có 1 ad set còn chi tiêu và số ad set trùng khớp số camp (đã kiểm Spend, Install, CPI từng cặp). M5 còn 3 ad set PAUSED (`US_Color peek`, `US_New`, `ID_New`) chi 0 cả hai ngày; M2 camp PAUSED.

M1 — ad set `Day ver` (ngân sách 150.000)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 132.676 | 51.398 | +158,1% |
| Hiển thị | 643 | 225 | +185,8% |
| CPM | 206.339 | 228.436 | −9,7% |
| CTR | 0,311% | 2,222% | −86,0% |
| Clicks | 2 | 5 | −60,0% |
| cvr (cài/click) | 50,00% | 20,00% | +150,0% |
| ipm | 1,555 | 4,444 | −65,0% |
| Install | 1 | 1 | 0% (n nhỏ) |
| CPI | 132.676 | 51.398 | +158,1% |
| Tần suất | 1,124 | 1,092 | +2,9% |

M1 — ad set `Night ver` (ngân sách 150.000)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 138.400 | 54.458 | +154,1% |
| Hiển thị | 776 | 243 | +219,3% |
| CPM | 178.351 | 224.107 | −20,4% |
| CTR | 0,773% | 1,235% | −37,4% |
| Clicks | 6 | 3 | +100% |
| cvr (cài/click) | 16,67% | 33,33% | −50,0% |
| ipm | 1,289 | 4,115 | −68,7% |
| Install | 1 | 1 | 0% (n nhỏ) |
| CPI | 138.400 | 54.458 | +154,1% |
| Tần suất | 1,102 | 1,052 | +4,8% |

Ad set của M3 (`Cute animal_ Day ver`), M4 (`IG Reel`), M5 (`Naomii`, ngân sách 300.000), M6 (`Naomii`): số bằng số camp ở bảng trên.

**Cấp ad (chỉ ad có Spend ngày hoặc ngày trước > 0; ad Spend dưới 1.000 gộp một dòng).** CTR theo %.

M1 — ad của `US_AA_ios_claude_2/11`

| Ad set | Ad | Spend 03/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|---|
| Day ver | `0211_red-hood-wolf` | 69.002 (+152,7%) | 1 (1) | 69.002 (27.310) | 0,621 (1,980) | 9 (4) |
| Day ver | `1910_bunny-bear-sofa` | 26.755 (+134,8%) | 0 (0) | — | 0 (3,509) | 3 (3) |
| Day ver | `2910_bear-beanbag-laptop-3` | 26.348 (+204,3%) | 0 (0) | — | 0 (2,128) | 4 (1) |
| Day ver | `1910_bunny-bear-sofa-2` | 7.303 (+375,2%) | 0 (0) | — | 0 (0) | 0 (1) |
| Day ver | `1410_cat-sardine-can` | 2.254 (−9,8%) | 0 (0) | — | 0 (0) | 0 (1) |
| Day ver | `1510_cat-sardine-can` · `1510_cat-sardine-can-2` | 302 · 712 (ngày trước 0 · 0) | 0 (0) | — | 0 (2 · 6 hiển thị) | 0 (0) |
| Night ver | `2910_bear-beanbag-laptop-2` | 113.212 (+352,9%) | 1 (0) | 113.212 (—) | 0,772 (0,909) | 26 (8) |
| Night ver | `2910_christmas-living-room` | 10.899 (+137,4%) | 0 (0) | — | 0 (0) | 0 (0) |
| Night ver | `2910_santa-christmas-fireplace` | 8.402 (−63,8%) | 0 (1) | — (23.190) | 0 (1,770) | 2 (5) |
| Night ver | `2910_bear-beanbag-laptop` · `2910_santa-christmas-fireplace-2` | 3.986 · 1.901 (ngày trước 1.163 · 516) | 0 (0) | — | 5,556 · 0 (0 · 0) | 0 (0) |
| Night ver | `2910_cat-bunny-tea` | 0 (0 hiển thị cả 2 ngày) | 0 | — | — | 0 |

M3 — ad của `US_AA_ios_huonglnq_26/10`

| Ad | Spend 03/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ gấu_Brush | 99.762 (−5,3%) | 3 (4) | 33.254 (26.340) | 2,408 (1,777) | 25 (28) |
| Cá mèo_Before After | 247 (ngày trước 153) | 0 (0) | — | 0 (0) | 0 (0) |
| Cá mèo · Thỏ gấu_ASMR | 0 · 0 (ngày trước 385 · 112) | 0 (0) | — | — | 0 (0) |

M4 — ad của `US_AA_ios_huonglnq_26/10_IGreel`

| Ad | Spend 03/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Brush | 88.484 (−14,5%) | 2 (4) | 44.242 (25.868) | 1,152 (3,383) | 36 (40) |
| Color peek | 7.626 (−63,3%) | 0 (1) | — (20.759) | 0 (1,099) | 0 (2) |
| New brush & Palette · Dots pattern · 5 brushes · Forest escape ASMR · Cat 2 · Winter Camping | 0 (ngày trước 0) | 0 | — | — | 0 |

M5 — ad của `Test creative_AA_ios_huonglnq_15/10` (ad set `Naomii`)

| Ad | Spend 03/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 284.587 (−3,0%) | 8 (4) | 35.573 (73.322) | 2,180 (1,656) | 116 (126) |
| Chó 2 | 14.503 (−51,1%) | 0 (1) | — (29.660) | 0 (1,227) | 5 (13) |
| Thỏ ngủ | 8.682 (+109,9%) | 0 (0) | — | 1,852 (0) | 1 (0) |
| Chó sofa | 6.641 (−39,5%) | 0 (0) | — | 3,922 (0) | 4 (6) |
| Mèo đêm | 3.985 (−21,5%) | 0 (0) | — | 0 (0) | 0 (0) |
| Naomi's Collection · Cối xay gió | 882 · 207 (ngày trước 931 · 0) | 0 | — | 0 · 100 (0 · —; Cối xay gió 1 hiển thị) | 0 |
| Gấu xanh · Pink house 2 | 0 · 0 (ngày trước 869 · 0) | 0 | — | — | 0 |

M6 — ad của `US_AA_ios_anhdm_22/9` (ad set `Naomii`)

| Ad | Spend 03/11 (Δ%) | Install (ngày trước) | CPI (ngày trước) | CTR (ngày trước) | thruplay (ngày trước) |
|---|---|---|---|---|---|
| Thỏ xem phim | 407.078 (+2,5%) | 7 (13) | 58.154 (30.549) | 2,307 (2,100) | 156 (151) |
| Chó sofa | 20.585 (+81,1%) | 0 (0) | — | 4,237 (3,571) | 15 (4) |
| Mèo đêm | 1.683 (−48,8%) | 0 (0) | — | 0 (0) | 0 (0) |
| Naomi's Collection | 343 (−88,1%) | 0 (0) | — | 0 (0) | 0 (0) |
| Thỏ ngủ · Pink house 2 · Gấu xanh · Chó 2 | 0 · 0 · 0 · 0 (ngày trước 21 · 0 · 681 · 545) | 0 | — | 0 | 0 |

#### TikTok

T2 (`…9969`, DISABLE) và T6 (AU, `…8193`, DISABLE): chi 0, 0 hiển thị ngày 03/11 (T2 ghi 1 Install ở ngày trước, số tổng của network). Cấp ad set/ad: nguồn không kèm.

T1 — `US_AA_ios_huonglnq_26/10` (…0290)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 300.798 | 300.336 | +0,2% |
| Hiển thị | 2.988 | 2.400 | +24,5% |
| CPM | 100.669 | 125.140 | −19,6% |
| CTR | 1,104% | 1,042% | +5,9% |
| Clicks | 33 | 25 | +32,0% |
| cvr (cài/click) | 27,27% | 36,00% | −24,2% |
| ipm | 3,012 | 3,750 | −19,7% |
| Install | 9 | 9 | 0% (n nhỏ) |
| CPI | 33.422 | 33.371 | +0,2% |

T3 — `US_AA_ios_huonglnq_21/10` (…9666)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 299.322 | 300.053 | −0,2% |
| Hiển thị | 3.123 | 2.872 | +8,7% |
| CPM | 95.844 | 104.475 | −8,3% |
| CTR | 0,801% | 0,940% | −14,8% |
| Clicks | 25 | 27 | −7,4% |
| cvr (cài/click) | 28,00% | 33,33% | −16,0% |
| ipm | 2,241 | 3,134 | −28,5% |
| Install | 7 | 9 | −22,2% (n nhỏ) |
| CPI | 42.760 | 33.339 | +28,3% |

T4, T5 — 2 camp `US_AA_ios_huonglnq_3/11` tạo 03/11 (cùng tên, khác ID; ngày trước chưa chạy nên chưa có kỳ so sánh)

| Chỉ số | T4 (…6113) 03/11 (02/11: chưa chạy) | T5 (…6482) 03/11 (02/11: chưa chạy) |
|---|---|---|
| Spend | 193.258 | 202.329 |
| Hiển thị | 4.610 | 1.844 |
| CPM | 41.921 | 109.723 |
| CTR | 0,152% | 1,356% |
| Clicks | 7 | 25 |
| cvr (cài/click) | 14,29% | 8,00% |
| ipm | 0,217 | 1,085 |
| Install | 1 | 2 |
| CPI | 193.258 (n=1) | 101.165 (n=2) |

Tổng TikTok (Install 19 ngày trước gồm 1 Install của T2 chi 0; cvr = Install / Clicks của các camp có chi)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 995.707 | 600.389 | +65,8% |
| Hiển thị | 12.565 | 5.272 | +138,3% |
| CPM | 79.244 | 113.883 | −30,4% |
| CTR | 0,716% | 0,986% | −27,4% |
| Clicks | 90 | 52 | +73,1% |
| cvr (cài/click) | 21,11% | 36,54% | −42,2% |
| ipm | 1,512 | 3,604 | −58,0% |
| Install | 19 | 19 | 0% |
| CPI | 52.406 | 31.599 | +65,8% |

#### AppLovin

A4 (`…15/10`, ff87…): chi 0, 0 hiển thị, 0 Install cả hai ngày; last7 chi 258 · 0 Install. Nguồn không kèm trạng thái bật/tắt camp và cấp ad set/ad.

A1 — `US_AA_ios_huonglnq_19/10` (c652…)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 212.852 | 182.187 | +16,8% |
| Hiển thị | 157 | 159 | −1,3% |
| CPM | 1.356.226 | 1.145.177 | +18,4% |
| CTR | 88,535% | 89,937% | −1,6% |
| Clicks | 139 | 143 | −2,8% |
| cvr (cài/click) | 2,16% | 4,20% | −48,6% |
| ipm | 19,108 | 37,736 | −49,4% |
| Install | 3 | 6 | −50,0% (n nhỏ) |
| CPI | 70.865 | 30.407 | +133,1% |

A2 — `US_AA_ios_huonglnq_19/10` (5898…)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 197.133 | 209.245 | −5,8% |
| Hiển thị | 144 | 188 | −23,4% |
| CPM | 1.368.595 | 1.112.451 | +23,0% |
| CTR | 90,972% | 86,170% | +5,6% |
| Clicks | 131 | 162 | −19,1% |
| cvr (cài/click) | 4,58% | 1,85% | +147,6% |
| ipm | 41,667 | 15,957 | +161,1% |
| Install | 6 | 3 | +100% (n nhỏ) |
| CPI | 32.727 | 69.834 | −53,1% |

A3 — `US_AA_ios_huonglnq_19/10` (1dad…)

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 210.533 | 215.945 | −2,5% |
| Hiển thị | 223 | 195 | +14,4% |
| CPM | 944.179 | 1.107.554 | −14,8% |
| CTR | 90,583% | 92,308% | −1,9% |
| Clicks | 202 | 180 | +12,2% |
| cvr (cài/click) | 1,98% | 2,22% | −10,8% |
| ipm | 17,937 | 20,513 | −12,6% |
| Install | 4 | 4 | 0% (n nhỏ) |
| CPI | 52.569 | 54.115 | −2,9% |

Tổng AppLovin

| Chỉ số | 03/11 | 02/11 | Δ% |
|---|---|---|---|
| Spend | 620.518 | 607.377 | +2,2% |
| Hiển thị | 524 | 542 | −3,3% |
| CPM | 1.184.157 | 1.120.624 | +5,7% |
| CTR | 90,08% | 89,48% | +0,7% |
| Clicks | 472 | 485 | −2,7% |
| cvr (cài/click) | 2,75% | 2,68% | +2,8% |
| ipm | 24,809 | 23,985 | +3,4% |
| Install | 13 | 13 | 0% |
| CPI | 47.732 | 46.721 | +2,2% |

#### Chất lượng người dùng (GA4)

GA4 có số ngày 03/11 (`ga4_note` trống). D1 của ngày t = người cài ngày t−1 còn mở app ở t; D3 = cohort t−3. Δ% của tỷ lệ viết theo % tương đối. Bảng so 03/11 với 02/11.

| Chỉ số | US · iOS 03/11 | US · iOS 02/11 | Δ% | Toàn app 03/11 | Toàn app 02/11 | Δ% |
|---|---|---|---|---|---|---|
| Retention D1 | 20,32% (n=187) | 26,54% (n=162) | −23,4% | 20,59% (n=437) | 20,18% (n=451) | +2,1% |
| Retention D3 | 8,86% (n=158) | 9,09% (n=132) | −2,5% | 8,47% (n=425) | 8,19% (n=464) | +3,4% |
| Event/user | 502,2 | 547,5 | −8,3% | 376,1 | 398,6 | −5,6% |
| Session/user | 1,294 | 1,272 | +1,8% | 0,983 | 0,965 | +1,9% |
| Phút/user | 14,20 | 16,63 | −14,6% | 10,95 | 11,35 | −3,5% |
| Phút/session | 10,97 | 13,07 | −16,1% | 11,14 | 11,77 | −5,3% |
| Người dùng hoạt động | 469 | 456 | +2,9% | 1.666 | 1.691 | −1,5% |

Cohort đều ≥ 100 nên không gắn "n nhỏ". D1 US · iOS 20,32% × 187 = 38 người còn lại so với 26,54% × 162 = 43 người; 26,54% của 02/11 là ngày cao nhất 7 ngày (28/10–03/11), còn 20,32% vẫn cao hơn trung bình 6 ngày 28/10–02/11 (18,4%). D3 US · iOS 8,86% × 158 = 14 người so với 9,09% × 132 = 12 người.

### 2.2 Vấn đề

Cách đọc: CPI = CPM ÷ ipm; ipm ≈ CTR × cvr × 10. Đã kiểm lại phép tách trên từng camp (khớp số nguồn).

**Verdict:** ngày 03/11 CPI chung 52.456, xấu hơn ngày trước 38,8% (37.782): chi +22,9% (2.304.717 → 2.832.596) nhưng Install 61 → 54 (−11,5%). TikTok kéo chi lên (+395.318 = 74,9% mức tăng chi, CPI +65,8%), Meta kéo Install xuống (−7 trong tổng −7; TikTok và AppLovin giữ nguyên Install), AppLovin giữ ổn (Install 13 → 13, CPI +2,2%) và hôm nay là network rẻ nhất (47.732 so với 52.406 và 55.289). Vấn đề lớn nhất: ipm giảm ở cả Meta (−34,3%) và TikTok (−58,0%) trong khi CPM rẻ hơn (−4,0%, −30,4%) — yếu tố là chuyển đổi, không phải giá hiển thị; cvr Meta giảm 32,6% (24,17% → 16,30%).

**Meta — CPI 55.289 (+46,2%): CPM −4,0% giúp, ipm −34,3% kéo lên (CTR −2,6% × cvr −32,6%).**
- Tách: 0,960 (CPM) ÷ 0,657 (ipm) = 1,462 → CPI +46,2%. Giá hiển thị rẻ hơn; toàn bộ phần xấu đi nằm ở cvr (Install/click 24,17% → 16,30%).
- Install −7 (29 → 22) gồm M6 −6 (13 → 7), M4 −3 (5 → 2), M3 −1 (4 → 3), M1 0, M5 +3 (5 → 8). Spend +119.420 gồm M1 +165.220 (camp Claude ngày 2), M3 −6.000, M4 −28.123, M5 −25.448, M6 +13.771.
- M1 chiếm 22,3% Spend Meta (271.076) cho 9,1% Install (2/22), CPI 135.538; 4 camp người khác lên (M3–M6): 945.295 Spend (−4,6%), 20 Install (27 → 20, −25,9%), CPI 47.265 (+28,8% so 36.707).
- **M6 (xấu đi, ảnh hưởng lớn nhất):** CPI 61.384 (+91,9%) = 135% mốc 45.379; CPM −3,0%, ipm −49,5% = CTR +13,3% × cvr −55,4%. Clicks +11 (53 → 64) nhưng Install −6 (13 → 7): yếu tố là cvr. `Thỏ xem phim` chiếm 94,7% Spend, 7/7 Install, CPI 58.154 (ngày trước 30.549). Hai ngày gộp 845.607 ÷ 20 = 42.280 = 93% mốc; cộng dồn 38.418 = 85% mốc (n=747). n=7, n nhỏ.
- **M4 (xấu đi):** CPI 48.055 (+93,4%) = 106% mốc; ipm −50,5% = CTR −63,6% × cvr +36,0%, CPM −4,3%. Yếu tố là CTR (1,096% so 3,014%). `Brush` chiếm 92,1% Spend: CTR 1,152% (3,383%), CPI 44.242 (25.868). Hai ngày gộp 220.343 ÷ 7 = 31.478 = 69% mốc. n=2, n nhỏ.
- **M3 (xấu đi nhẹ):** CPI 33.336 (+25,8%) = 73% mốc; CPM −6,1%, ipm −25,4% = CTR +35,7% × cvr −45,0%. 99,8% Spend ở `Thỏ gấu_Brush` (CPI 33.254). Hai ngày gộp 29.431 = 65% mốc; cộng dồn 32.668 = 72% mốc (n=26). n=3, n nhỏ.
- **M5 (tốt lên):** CPI 39.936 (−42,1%) = 88% mốc; CPM −5,3%, ipm +63,6% = CTR +41,9% × cvr +15,3%. `Thỏ xem phim` chiếm 89,1% Spend, 8/8 Install, CPI 35.573 (ngày trước 73.322: CTR 1,656% → 2,180%, cvr 13,79% → 20,51%). Hai ngày gộp 664.422 ÷ 13 = 51.109 = 113% mốc nên hôm nay mới chỉ kéo CPI 2 ngày về gần mốc. n=8, n nhỏ.
- **M1 (Claude, ngày 2):** CPI 135.538 (+156,1%); CPM −15,5% nhưng ipm −67,0%: clicks đứng yên 8 trong khi hiển thị 468 → 1.419 (+203,2%), nên yếu tố là CTR (0,564% so 1,709%); cvr giữ 25,00% (2/8). CTR ngày 1 tính trên 468 hiển thị, ngày 2 trên 1.419; cộng dồn 16/1.887 = 0,848%. CPI cộng dồn 94.233 = 208% mốc (n=4, chưa đủ mẫu). Chi 271.076 = 90,4% ngân sách 300.000 (ngày 1 chỉ 35,3%), nên bước tăng chi từ ngày 1 sang ngày 2 là do chi đầy đủ ngày, không phải CPM. Chi tiết ở mục 4.
- Cùng concept `Thỏ xem phim` ở M5 + M6: 691.665 Spend = 56,9% Spend Meta và 15/22 Install (68,2%) — hai camp còn lại M3, M4 dựa vào `Thỏ gấu_Brush`/`Brush` (99,8% và 92,1% Spend camp). Phân phối dồn vào 1 ad mỗi camp.
- Tần suất: các camp 1,03–1,17 trong ngày (cộng dồn M6 1,88, M5 1,43, M4 1,36, M1 1,22, M3 1,13) → chưa có dấu hiệu bão hoà (ngưỡng đổi creative 2,5).

**Đối chiếu cờ `flags` (kiểm lại từng cờ):**
- **P1 — ad set `Day ver` (M1) CPI cộng dồn 92.037 vs mốc 45.379 (203%), 2 Install: đúng** (184.074 ÷ 2). Ngày 2, n=2 → chưa đủ mẫu.
- **P1 — ad set `Night ver` (M1) 96.429 (213%), 2 Install: đúng** (192.858 ÷ 2). Ngày 2, n=2. Spend ngày dồn vào `2910_bear-beanbag-laptop-2` (113.212 = 81,8% ad set), ad này 1 Install.
- **P1 — M1 CPI cộng dồn 94.233 vs mốc 45.379 (208%): đúng** (376.932 ÷ 4). n=4, chưa đủ mẫu.
- **P1 — ad set `Night ver` (M2) 125.492 (277%) và P1 — M2 169.294 (373%): đúng** (250.984 ÷ 2; 338.588 ÷ 2). Camp M2 PAUSED, ngoài đối tượng hành động.
- **P2 — "đang bật nhưng 0 hiển thị trong ngày": đúng, đã kiểm cho cả 15 ad trong cờ.** M1: `2910_cat-bunny-tea` (0 chi, 0 hiển thị cả hai ngày; `issues` rỗng, trạng thái ACTIVE). M3: `Thỏ gấu_ASMR` (cộng dồn 38.809 · 1 Install), `Cá mèo` (45.473 · 0 Install). M4: `New brush & Palette` (8.842 · 0), `Dots pattern` (236.467 · 7 Install, CPI 33.781), `5 brushes` (8.938 · 0), `Forest escape ASMR` (34.452 · 0), `Cat 2` (138.617 · 4 Install, CPI 34.654), `Winter Camping` (4.446 · 0). M5: `Pink house 2` (103 · 0), `Gấu xanh` (1.276 · 0). M6: `Thỏ ngủ` (212.358 · 1 Install), `Pink house 2` (26.320 · 1), `Gấu xanh` (59.851 · 0), `Chó 2` (80.010 · 1). Cơ chế đã đo: Spend dồn vào ad dẫn đầu (M3 99,8%, M4 92,1%, M5 89,1%, M6 94,7% vào 1 ad).
- **P3 — M3 (72%), M4 (87%), M5 (83%), M6 (85%) "đủ điều kiện xét tăng ngân sách": đúng theo luật cố định** (≤ 90% mốc = 40.841; chi ≥ 80% ngân sách: M3 100,0%, M4 96,0%, M5 106,5%, M6 107,4%). Kiểm thêm: mốc 45.379 (n=329) gồm cả M3–M6, riêng M6 chiếm 197 Install = 60% nên M6 so với một mốc có chính nó; CPI ngày hôm nay của M6 135% mốc (n=7) và hai ngày gộp 93% mốc; M4 CPI ngày 106% mốc (n=2).

**TikTok — CPI 52.406 (+65,8%): ipm −58,0% (CTR −27,4% × cvr −42,2%), CPM −30,4%.**
- Tách: 0,696 (CPM) ÷ 0,420 (ipm) = 1,658 → CPI +65,8%. Giá hiển thị rẻ hơn; yếu tố là chuyển đổi, cả CTR lẫn cvr.
- Spend +395.318 gần như hoàn toàn đến từ 2 camp mới T4, T5 (tổng chi 395.587, 6.454 hiển thị, 3 Install, CPI 131.862, n nhỏ); T1 +0,2% và T3 −0,2%. Hai camp mới chiếm 39,7% Spend TikTok nhưng 15,8% Install (3/19). Install 19 → 19: T1 9 → 9, T3 9 → 7, T2 1 → 0, T4+T5 +3.
- **T1:** CPI 33.422 (+0,2% so ngày trước; 114,0% so last7 29.309, n=65). So ngày trước: CPM −19,6%, ipm −19,7% = CTR +5,9% × cvr −24,2%. So last7: CPM 100.669 vs 95.197 (+5,7%), ipm 3,012 vs 3,248 (−7,3%) = CTR +27,8% × cvr −27,4% → yếu tố kéo CPI lên so với last7 là cvr (27,27% vs 37,57%) cộng CPM đắt hơn. n=9, n nhỏ.
- **T3:** CPI 42.760 (+28,3% so ngày trước; 126,1% so last7 33.912, n=56). So ngày trước: CPM −8,3%, ipm −28,5% = CTR −14,8% × cvr −16,0%. So last7: CPM 95.844 vs 83.102 (+15,3%), ipm 2,241 vs 2,451 (−8,6%) → so với last7, giá hiển thị đắt hơn là yếu tố chính. n=7, n nhỏ.
- **T4:** CPM 41.921 thấp nhất 4 camp đang chạy nhưng CTR 0,152% (7 clicks/4.610 hiển thị) cũng thấp nhất (T1 1,104%, T3 0,801%, T5 1,356%); 1 Install, CPI 193.258, n=1 → chưa đủ mẫu. **T5:** CPM 109.723 cao nhất, cvr 8,00% (2/25) thấp nhất (T4 14,29%, T1 27,27%, T3 28,00%); CPI 101.165, n=2 → chưa đủ mẫu. T2 (…9969), T6 AU (…8193): DISABLE, chi 0.
- So với last7 của chính network: CPI hôm nay 52.406 vs 33.125 (+58,2%); Spend ngày 995.707 vs trung bình last7 686.156/ngày (+45,1%).

**AppLovin — CPI 47.732 (+2,2%): CPM +5,7% ÷ ipm +3,4% = 1,022; network rẻ nhất hôm nay.**
- Tách: 1,057 (CPM) ÷ 1,034 (ipm) = 1,022 → CPI +2,2%; ipm +3,4% = CTR +0,7% × cvr +2,8%. Network ổn định (Install 13 → 13), nhưng bên trong 3 camp đảo chiều.
- **A1:** CPI 70.865 (+133,1% so ngày trước; 130,3% so last7 54.373, n=36). So ngày trước: CPM +18,4%, ipm −49,4% = CTR −1,6% × cvr −48,6% → yếu tố chính là cvr (4,20% → 2,16%), CPM kéo thêm. So last7: CPM +8,5% (1.356.226 vs 1.250.315), ipm −16,8% (19,108 vs 22,974; cvr 2,16% vs 2,56%). Chi 212.852 = $8,26/ngày (dưới sàn ngân sách $10 = 257.691). n=3, n nhỏ.
- **A2:** CPI 32.727 (−53,1%; 46,5% last7 70.350, n=28); CPM +23,0% nhưng ipm +161,1% (cvr 1,85% → 4,58%, CTR +5,6%). Chi 197.133 = $7,65/ngày. n=6, n nhỏ.
- **A3:** CPI 52.569 (−2,9%; 83,6% last7 62.877, n=29); CPM −14,8% bù ipm −12,6%. Chi 210.533 = $8,17/ngày. n=4, n nhỏ.
- A4: chi 0 hai ngày, last7 258 · 0 Install.
- So với last7 của chính network: CPI hôm nay 47.732 vs 61.876 (77,1%); last7 AppLovin gấp 1,9 lần TikTok (33.125).
- Lưu ý đo lường: CTR AppLovin 86–92% (last7 89,7%) và CPM 0,9–1,4 triệu — Clicks gần bằng hiển thị, khác chuẩn đo Meta/TikTok (CTR 0,7–2,4%); không so trực tiếp CTR/CPM/ipm AppLovin với network khác, chỉ so CPI. Chi tiêu AppLovin là số quy đổi USD → VND. `sales_vnd_7d` (tham khảo): A1 51.538, A2 51.538, A3 25.769 so với chi last7 1.959.480 · 1.972.622 · 1.822.131 (2,6% · 2,6% · 1,4%).

**Chất lượng người dùng (GA4, 03/11 so 02/11):** US · iOS D1 20,32% (−23,4%, 38 so 43 người; vẫn cao hơn trung bình 6 ngày 18,4%), D3 8,86% (−2,5%, 14 so 12 người); event/user −8,3%, phút/user −14,6%, phút/session −16,1%, session/user +1,8%. Toàn app D1 +2,1%, D3 +3,4%, phút/user −3,5%. Chất lượng US · iOS yếu hơn ngày trước ở D1 và thời lượng, nhưng D3 đi ngang. GA4 không tách theo network nên chưa gắn được với CPI của network nào; Install paid ngày 02/11 (61, CPI 37.782) chỉ là một phần cohort 187 người US · iOS.

**Network nào kéo/giữ chung cuộc hôm nay:**
- **TikTok kéo chi và CPI lên:** Spend +395.318 (74,9% mức tăng chi 3 network), CPI +65,8%; riêng 2 camp mới T4, T5 chi 395.587 cho 3 Install (CPI 131.862).
- **Meta kéo Install xuống:** Install 29 → 22 (−7, toàn bộ mức giảm Install của 3 network); CPI +46,2%, Spend +10,9%; M6 (−6 Install) và M4 (−3) là camp kéo mạnh nhất, M5 (+3) bù một phần.
- **AppLovin giữ ổn và rẻ nhất:** Install 13 → 13, CPI 47.732 (+2,2%); 21,9% Spend / 24,1% Install.
- Tổng Install −7 = Meta −7, TikTok 0, AppLovin 0; tổng Spend +527.879 = Meta +119.420, TikTok +395.318, AppLovin +13.141.

### 2.3 Đề xuất hướng tối ưu tiếp theo

**Trạng thái camp tại 04/11/2026 (đọc từ trường `status`/`effective_status` + Spend 02–03/11 trong file nguồn; file chỉ có 2 ngày gần nhất, không có ngày thứ 3):**

| Network | Đang chạy (ENABLE/ACTIVE, có chi) | Đã tắt / chưa chạy |
|---|---|---|
| Meta | M1 `claude_2/11` (ngày 2) · M3 `huonglnq_26/10` · M4 `huonglnq_26/10_IGreel` · M5 `Test creative…15/10` (chỉ ad set `Naomii`) · M6 `anhdm_22/9` | M2 `claude_27/10` PAUSED (chi 0 cả hai ngày) · ad set `US_Color peek`, `US_New`, `ID_New` của M5 PAUSED (chi 0) |
| TikTok | T1 (…0290) · T3 (…9666) · T4 (…6113) · T5 (…6482), 4 camp ENABLE có chi | T2 (…9969) DISABLE · T6 AU (…8193) DISABLE |
| AppLovin (nguồn không kèm trạng thái, suy ra từ chi tiêu 02–03/11) | A1, A2, A3 (chi cả hai ngày) | A4 (ff87…) chi 0 cả hai ngày → coi là ngừng; dữ liệu có 2 ngày, chưa đủ 3 ngày |

Tất cả đề xuất **chờ người duyệt, không tự thực thi.** Quyền đề xuất theo nhóm: AppLovin (mọi camp) creative + cách giảm CPI/CPM + ngân sách theo luật; M6 (`_anhdm_`) chỉ tăng/giảm ngân sách và bật/tắt; M3, M4, M5, TikTok thêm cải thiện creative; M1, M2 (`_claude_`) ở mục 4. Camp đã tắt chỉ ghi điều kiện bật lại. Ngân sách đặt của TikTok, AppLovin không có trong dữ liệu.

**(a) Campaign (ngân sách, ad set, phân phối)**

| Priority | Network · Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | Meta · M3 (`…huonglnq_26/10`) | Tăng ngân sách +20%: 100.000 → 120.000 (dưới trần 1.000.000) | CPI cộng dồn 32.668 = 72% mốc (≤ 90% = 40.841), chi 100,0% ngân sách, n=26; hai ngày gộp 29.431 = 65% mốc; ngày 03/11 CPI 33.336 (n=3) | CPI cộng dồn giữ ≤ 40.841; Install/ngày ~ +20% |
| P2 | Meta · M5 (Test creative) | Giữ 300.000, chưa tăng; tăng +20% (→ 360.000) khi CPI ngày 04/11 ≤ 45.379 (2 ngày liền) | Đủ luật (CPI cộng dồn 83% mốc, chi 106,5%) và CPI ngày 39.936 = 88% mốc, nhưng hai ngày gộp 51.109 = 113% mốc (n=13) và ngày 02/11 CPI 68.987 | CPI ngày ≤ 45.379 hai ngày liền; kiểm lại dữ liệu 04/11 |
| P2 | Meta · M6 (`…anhdm_22/9`) | Giữ 400.000, chưa tăng; **giảm** nếu CPI ngày 04/11 tiếp tục > 58.993 (130% mốc) | CPI cộng dồn 84,7% mốc và chi 107,4% đủ luật tăng, nhưng CPI ngày 61.384 = 135% mốc (n=7) và hai ngày gộp 42.280 = 93% mốc (> 90%) | CPI ngày ≤ 45.379; Install/ngày ≥ 13 |
| P3 | Meta · M4 (IGreel) | Giữ 100.000, chưa tăng | Đủ luật (CPI cộng dồn 87% mốc, chi 96,0%) nhưng CPI ngày 48.055 = 106% mốc (n=2) và 92,1% Spend dồn vào 1 ad (`Brush`); xét lại dữ liệu 05/11 với n ≥ 30 | CPI cộng dồn ≤ 40.841 với n ≥ 30 |
| P3 | Meta · M5, ad set PAUSED (`US_New`, `US_Color peek`, `ID_New`) | Chỉ bật lại khi có creative mới và CPI cộng dồn ≤ 58.993 (130% mốc) sau ≥ 10 Install | `US_New` cộng dồn 59.807 (132%), `US_Color peek` 66.963 (148%); `ID_New` ngoài US (đã dừng theo chủ trương chỉ chạy US) | CPI ≤ 58.993 sau ≥ 10 Install |
| P2 | TikTok · T1 (…0290) | Giữ ngân sách (không tăng, không giảm) | CPI 33.422 = 114,0% last7 (29.309, n=65), nằm giữa ngưỡng 90% và 130%; so last7 cvr −27,4% | CPI ≤ 29.309 (last7); cvr ≥ 37,57% |
| P3 | TikTok · T3 (…9666) | Giữ ngân sách | CPI 42.760 = 126,1% last7 (33.912, n=56); CPM +15,3% so last7 | CPI ≤ 33.912; CPM ≤ 83.102 |
| P2 | TikTok · T4 (…6113), T5 (…6482) | Giữ, chưa đủ mẫu (T4 1 Install, T5 2 Install); kiểm lại khi mỗi camp đạt ≥ 10 Install | Camp tạo 03/11, last7 = ngày 1; 2 camp chi 395.587 (39,7% Spend TikTok) cho 3 Install | Mỗi camp CPI ≤ 1,3 × 29.309; xác nhận việc tạo 2 camp cùng tên là chủ ý |
| P3 | TikTok · T2 (…9969), T6 AU (…8193) | Đã DISABLE — chỉ bật lại khi có creative mới và CPI sau ≥ 10 Install ≤ last7 của T1 (29.309) | T2 last7 568.524 · 21 Install (CPI 27.073); T6 ngoài US | CPI ≤ 29.309 sau ≥ 10 Install |
| P3 | AppLovin · A2 (5898…) | **Tăng +20%** so mức hiện tại (dữ liệu không kèm ngân sách đặt; ví dụ $10 → $12) | CPI ngày 32.727 = 46,5% last7 (70.350, n=28), đạt ≤ 90% và n ≥ 10; chi $7,65/ngày; `sales_vnd_7d` 51.538 chỉ tham khảo; ngày n=6 | CPI ≤ 70.350 (last7) khi tăng |
| P3 | AppLovin · A3 (1dad…) | **Tăng +20%** so mức hiện tại | CPI ngày 52.569 = 83,6% last7 (62.877, n=29), đạt ≤ 90% và n ≥ 10; chi $8,17/ngày; `sales_vnd_7d` 25.769 chỉ tham khảo; ngày n=4 | CPI ≤ 62.877 (last7) |
| P2 | AppLovin · A1 (c652…) | **Không giảm** ngân sách; chỉ xử lý creative/bid (xem (b)) | CPI 70.865 = 130,3% last7 (54.373, n=36) vượt 130% nhưng chi $8,26/ngày ≤ $10 (sàn nền tảng) nên không đề xuất giảm | CPI ≤ 54.373 |
| P3 | AppLovin · A4 (ff87…) | Đã ngừng — chỉ bật lại khi có creative mới và CPI ≤ 61.876 (last7 gộp AppLovin) sau ≥ 10 Install | Chi 0 hai ngày, last7 258 · 0 Install | CPI ≤ 61.876 sau ≥ 10 Install |

**(b) Creative asset**

| Priority | Network · Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | Meta · M5 | Giữ `Thỏ xem phim`, thêm 2 biến thể (mỗi biến thể đổi 1 yếu tố: hook 3 giây đầu hoặc dòng chữ CTA) | Ad này nhận 89,1% Spend M5 và 8/8 Install; cùng concept ở M5 + M6 chiếm 56,9% Spend Meta (15/22 Install) — rủi ro phụ thuộc 1 concept; hôm nay CTR 2,180% (+31,6%), cvr 20,51% (+48,7%) | Biến thể đạt CTR ≥ 2,0% và cvr ≥ 18%; CPI M5 ≤ 40.841 |
| P3 | Meta · M4 | Thêm 1 biến thể hook cho `Brush`; test lại `Dots pattern` ở ad set/ngân sách riêng | `Brush` CTR 1,152% so 3,383% (−66,0%), CPI 44.242 (n=2); `Dots pattern` cộng dồn 7 Install, CPI 33.781 = 74% mốc nhưng 0 hiển thị hôm nay | `Brush` CTR ≥ 2,0%; `Dots pattern` đủ ≥ 10 Install, CPI ≤ 40.841 |
| P3 | Meta · M3, M4, M5 | Tắt các ad ACTIVE có 0 Install cộng dồn: `Cá mèo` (45.473) ở M3; `New brush & Palette` (8.842), `5 brushes` (8.938), `Forest escape ASMR` (34.452), `Winter Camping` (4.446) ở M4; `Cối xay gió` (48.868), `Pink house 2` (103), `Gấu xanh` (1.276) ở M5 | Cờ P2 đã xác nhận; Spend dồn vào ad dẫn đầu nên các ad này không còn phân phối và chưa ra Install | Gọn ad set; Spend tập trung vào ad đang có Install |
| P3 | Meta · M6 (`_anhdm_`, chỉ bật/tắt creative) | Tắt ad `Mèo đêm` | Cộng dồn 455.190 · 6 Install · CPI 75.865 = 167% mốc (> 130%, n=6 ≥ 3); hôm nay chi 1.683 (0,4% Spend camp) nên tác động nhỏ | CPI camp không tăng; Spend dồn về `Thỏ xem phim`/`Chó sofa` |
| P2 | TikTok · T4 (…6113) | Đổi hook 3 giây đầu của creative | CTR 0,152% (7 clicks/4.610 hiển thị) thấp nhất 4 camp TikTok hôm nay dù CPM 41.921 rẻ nhất; CPI 193.258, n=1 (giả thuyết cần test) | CTR ≥ 0,801% (mức thấp nhất của T1, T3, T5); CPI ≤ 101.165 |
| P3 | TikTok · T5 (…6482) | Test creative/đối tượng khác để tăng cvr | cvr 8,00% (2/25) thấp nhất 4 camp và CPM 109.723 cao nhất; n=2, chưa đủ mẫu | cvr ≥ 27,27% (mức T1 hôm nay) |
| P3 | TikTok · T1 | Thêm 1–2 creative mới theo cấu trúc đang thắng trên Meta (`Thỏ xem phim`, `Brush`) để test | cvr 27,27% so last7 37,57% (−27,4%); nguồn TikTok không kèm cấp ad nên chưa chỉ ra creative nào kéo xuống (giả thuyết cần test) | cvr ≥ 37,57%; CPI ≤ 29.309 |
| P2 | AppLovin · A1 (c652…) | Thêm 1–2 creative mới (concept thắng trên Meta: `Thỏ xem phim`, `Brush`) và thử định dạng/endcard khác nhằm tăng cvr | CPI +133,1% do cvr 4,20% → 2,16% (−48,6%, ipm −49,4%), CTR giữ 88,5% (−1,6%) nên đòn bẩy nằm sau click; so last7 cvr −15,6% | cvr ≥ 2,56% (last7) → CPI ≤ 54.373 |
| P3 | AppLovin · A1 (c652…) | Thử hạ bid mục tiêu hoặc thu hẹp đối tượng để giảm CPM (giả thuyết cần test, dữ liệu không kèm bid/đối tượng) | CPM 1.356.226 (+18,4% so ngày trước, +8,5% so last7) | CPM ≤ 1.250.315 (last7) mà Install không giảm |
| P3 | AppLovin · A2, A3 | Giữ creative hiện tại | CPI ngày thấp hơn last7 (46,5%, 83,6%); không có căn cứ đổi | CPI ≤ last7 (70.350; 62.877) |

---

## 3. Tổng kết

- **Ngày 03/11 xấu hơn ngày trước:** tổng Spend 2.832.596 (+22,9%), Install 54 (−11,5%), CPI 52.456 (+38,8%); AppLovin giữ ổn (Install 13 → 13, CPI 47.732, rẻ nhất), Meta CPI 55.289 (+46,2%, Install 29 → 22), TikTok CPI 52.406 (+65,8%, Spend +65,8%, Install 19 → 19).
- **Vấn đề lớn nhất:** TikTok chi thêm 395.318 chủ yếu vào 2 camp mới T4, T5 (3 Install, CPI 131.862) và Meta mất 7 Install (M6 13 → 7, cvr −55,4%); ipm giảm ở cả Meta (−34,3%) và TikTok (−58,0%) khi CPM rẻ hơn.
- **Tốt hơn:** M5 CPI 39.936 (−42,1%) nhờ `Thỏ xem phim` (8/8 Install); AppLovin A2 CPI −53,1%.
- **Chất lượng (GA4):** US · iOS D1 20,32% (−23,4% so ngày cao 26,54%, vẫn cao hơn trung bình 6 ngày 18,4%), D3 8,86% (−2,5%); phút/user −14,6%.
- **Cần duyệt hôm nay:** (1) +20% ngân sách M3 (100.000 → 120.000); (2) +20% AppLovin A2, A3 (P3, n nhỏ); (3) đổi hook TikTok T4; (4) giữ M5, M6, camp Claude M1 (kiểm lại dữ liệu 04/11) và các việc ở mục 4.

---

## 4. Camp do Claude lên

Có 2 camp Claude lên: **M1 `US_AA_ios_claude_2/11` đang ACTIVE (ngày 2)** và M2 `US_AA_ios_claude_27/10` đang PAUSED. Mốc baseline = CPI gộp 14 ngày 45.379 (n=329 Install, 4 camp người khác lên); ngưỡng tắt = 130% mốc = 58.993; ngưỡng tăng ngân sách = 90% mốc = 40.841.

### (a) Camp → ad set → ad

Ngày 2 của M1. Ngân sách ngày của ad = ngân sách ad set chia đều theo số ad (Day ver 7 ad → 21.429, ngưỡng 2× = 42.857; Night ver 6 ad → 25.000, ngưỡng 2× = 50.000). Ngày bắt đầu của ad lấy theo camp (nguồn không kèm ngày tạo ad). Install ghi n; CPI/mốc ghi % của 45.379. Ad `issues` đều rỗng, không có ad DISAPPROVED/WITH_ISSUES.

| Cấp | Tên | Trạng thái | Bắt đầu | Ngân sách ngày | Spend 03/11 | Install 03/11 | CPI 03/11 | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Camp | `US_AA_ios_claude_2/11` (M1) | ACTIVE | 2026-11-02 | 300.000 | 271.076 | 2 | 135.538 | 376.932 | 4 | 94.233 | 208% (n=4) |
| Ad set | `Day ver` | ACTIVE | 2026-11-02 | 150.000 | 132.676 | 1 | 132.676 | 184.074 | 2 | 92.037 | 203% (n=2) |
| Ad | `0211_red-hood-wolf` | ACTIVE | 2026-11-02 | 21.429 | 69.002 | 1 | 69.002 | 96.312 | 2 | 48.156 | 106% (n=2) |
| Ad | `1910_bunny-bear-sofa` | ACTIVE | 2026-11-02 | 21.429 | 26.755 | 0 | — | 38.148 | 0 | — | — (89% ngưỡng chi 42.857) |
| Ad | `2910_bear-beanbag-laptop-3` | ACTIVE | 2026-11-02 | 21.429 | 26.348 | 0 | — | 35.008 | 0 | — | — (82% ngưỡng chi 42.857) |
| Ad | `1910_bunny-bear-sofa-2` | ACTIVE | 2026-11-02 | 21.429 | 7.303 | 0 | — | 8.840 | 0 | — | — |
| Ad | `1410_cat-sardine-can` | ACTIVE | 2026-11-02 | 21.429 | 2.254 | 0 | — | 4.752 | 0 | — | — |
| Ad | `1510_cat-sardine-can-2` | ACTIVE | 2026-11-02 | 21.429 | 712 | 0 | — | 712 | 0 | — | — (6 hiển thị) |
| Ad | `1510_cat-sardine-can` | ACTIVE | 2026-11-02 | 21.429 | 302 | 0 | — | 302 | 0 | — | — (2 hiển thị) |
| Ad set | `Night ver` | ACTIVE | 2026-11-02 | 150.000 | 138.400 | 1 | 138.400 | 192.858 | 2 | 96.429 | 213% (n=2) |
| Ad | `2910_bear-beanbag-laptop-2` | ACTIVE | 2026-11-02 | 25.000 | 113.212 | 1 | 113.212 | 138.211 | 1 | 138.211 | 305% (n=1) |
| Ad | `2910_santa-christmas-fireplace` | ACTIVE | 2026-11-02 | 25.000 | 8.402 | 0 | — | 31.592 | 1 | 31.592 | 70% (n=1) |
| Ad | `2910_christmas-living-room` | ACTIVE | 2026-11-02 | 25.000 | 10.899 | 0 | — | 15.489 | 0 | — | — |
| Ad | `2910_bear-beanbag-laptop` | ACTIVE | 2026-11-02 | 25.000 | 3.986 | 0 | — | 5.149 | 0 | — | — |
| Ad | `2910_santa-christmas-fireplace-2` | ACTIVE | 2026-11-02 | 25.000 | 1.901 | 0 | — | 2.417 | 0 | — | — |
| Ad | `2910_cat-bunny-tea` | ACTIVE | 2026-11-02 | 25.000 | 0 | 0 | — | 0 | 0 | — | — (0 hiển thị cả 2 ngày) |
| Camp | `US_AA_ios_claude_27/10` (M2) | PAUSED | 2026-10-27 | 100.000 | 0 | 0 | — | 338.588 | 2 | 169.294 | 373% (n=2) |
| Ad set | `Night ver` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | camp | 0 | 0 | — | 250.984 | 2 | 125.492 | 277% (n=2) |
| Ad | `1510_bear-beanbag-laptop` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 212.059 | 2 | 106.030 | 234% (n=2) |
| Ad | `1910_christmas-living-room` · `1510_cat-bunny-tea` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 35.163 · 3.762 | 0 | — | — |
| Ad set | `Day ver` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | camp | 0 | 0 | — | 87.604 | 0 | — | — |
| Ad | `1410_cat-sardine-can` · `1910_bunny-bear-sofa` · `1910_bunny-bear-sofa-2` · `1510_cat-sardine-can` · `1510_cat-sardine-can-2` (M2) | CAMPAIGN_PAUSED | 2026-10-27 | — | 0 | 0 | — | 58.644 · 22.386 · 2.490 · 173 · 3.911 | 0 | — | — |

Tần suất M1 trong ngày 1,167 (ad set 1,124 và 1,102) ≤ 2,5 nên chưa có căn cứ đổi creative theo Tần suất. Chi ngày: camp 90,4% ngân sách, `Day ver` 88,5%, `Night ver` 92,3% — nằm trong khoảng 50–125% nên không cần xem lại ngân sách/đối tượng. Camp M1 chưa đủ điều kiện tăng ngân sách (CPI cộng dồn 208% mốc, trên ngưỡng 90%).

### (b) Action tiếp theo (chờ duyệt, không tự thực thi)

Ngày 2, n Install nhỏ: các ngưỡng chưa đủ mẫu nên hành động là "giữ, kiểm lại dữ liệu ngày X"; ngưỡng cố định ghi kèm để kiểm lại. Dữ liệu 04/11 là ngày 3, dữ liệu 05/11 là ngày 4.

| # | ĐỐI TƯỢNG | HÀNH ĐỘNG | LÝ DO (chỉ số + số đo + ngưỡng) | KỲ VỌNG + kiểm tra lại |
|---|---|---|---|---|
| 1 | Camp `US_AA_ios_claude_2/11` (ngân sách 300.000) | Giữ nguyên 300.000, không tăng, không giảm | Ngày 2, n=4 Install. Chi 271.076 = 90,4% ngân sách (trong 50–125%). CPI cộng dồn 94.233 = 208% mốc 45.379 vượt ngưỡng tắt 130% (58.993) nhưng mới 4 Install; CPI ngày 135.538, CTR 0,564% (ngày 1: 1,709%), cvr 25,00% giữ nguyên | Kiểm lại **dữ liệu 04/11** (ngày 3): để CPI cộng dồn ≤ 58.993 sau ngày 3 (chi thêm ~300.000) cần ≥ 12 Install cộng dồn, tức ≥ 8 Install trong ngày. **Dữ liệu 05/11 (ngày 4): ad set nào CPI cộng dồn > 58.993 → TẮT ad set đó** |
| 2 | Ad set `Day ver` (150.000/ngày) | Giữ nguyên 150.000 | Chi 132.676 = 88,5% ngân sách (trong 50–125%); CPI cộng dồn 92.037 = 203% mốc, n=2 → chưa đủ mẫu; CTR ngày 0,311% (2 clicks/643 hiển thị) | Kiểm lại dữ liệu 04/11: CPI cộng dồn ≤ 58.993 (nếu chi thêm ~130.000 thì cần ≥ 6 Install cộng dồn, tức ≥ 4 Install trong ngày); sau đó áp ngưỡng tắt ở dữ liệu 05/11 |
| 3 | Ad set `Night ver` (150.000/ngày) | Giữ nguyên 150.000 | Chi 138.400 = 92,3% ngân sách; CPI cộng dồn 96.429 = 213% mốc, n=2 → chưa đủ mẫu; 81,8% Spend ngày dồn vào 1 ad (`2910_bear-beanbag-laptop-2`) | Kiểm lại dữ liệu 04/11: CPI cộng dồn ≤ 58.993; sau đó áp ngưỡng tắt ở dữ liệu 05/11 |
| 4 | Ad `2910_bear-beanbag-laptop-2` (Night ver) | Giữ; **TẮT nếu đạt ≥ 3 Install mà CPI cộng dồn > 58.993** | Cộng dồn 138.211 · 1 Install · CPI 138.211 = 305% mốc; chi ngày 113.212 = 4,5× phần chia đều (25.000); ad cần ≥ 3 Install mới áp ngưỡng 130% (với 3 Install, chi cộng dồn phải ≤ ~176.979 để đạt ≤ 58.993) | Kiểm lại dữ liệu 04/11: Install cộng dồn của ad ≥ 2 |
| 5 | Ad `1910_bunny-bear-sofa` (Day ver) | Giữ; **TẮT ngay khi chi cộng dồn ≥ 42.857 mà vẫn 0 Install** | 0 Install; cộng dồn 38.148 = 89% ngưỡng 2× phần chia đều (42.857), còn 4.709; chi ngày 26.755, 0 clicks hôm nay | Kiểm lại dữ liệu 04/11 (dự kiến chạm ngưỡng): chạm 42.857 và 0 Install → tắt |
| 6 | Ad `2910_bear-beanbag-laptop-3` (Day ver) | Giữ; **TẮT khi chi cộng dồn ≥ 42.857 mà vẫn 0 Install** | 0 Install; cộng dồn 35.008 = 82% ngưỡng 42.857, còn 7.849; chi ngày 26.348, 0 clicks hôm nay | Kiểm lại dữ liệu 04/11: có Install thì giữ; chạm 42.857 và 0 Install → tắt |
| 7 | Ad `0211_red-hood-wolf` (Day ver) và `2910_santa-christmas-fireplace` (Night ver) | Giữ nguyên | CPI cộng dồn 48.156 (106% mốc, n=2) và 31.592 (70% mốc, n=1); ad cần ≥ 3 Install mới đánh giá; `0211_red-hood-wolf` chiếm 52,0% Spend `Day ver` | Kiểm lại khi mỗi ad đạt ≥ 3 Install: CPI ≤ 58.993 giữ; > 58.993 tắt |
| 8 | Ad 0 Install dưới ngưỡng chi: `1910_bunny-bear-sofa-2` (8.840), `1410_cat-sardine-can` (4.752), `1510_cat-sardine-can` (302), `1510_cat-sardine-can-2` (712) ở Day ver; `2910_christmas-living-room` (15.489), `2910_bear-beanbag-laptop` (5.149), `2910_santa-christmas-fireplace-2` (2.417) ở Night ver | Giữ | Cộng dồn dưới ngưỡng tắt 2× phần chia đều (42.857 ở Day ver, 50.000 ở Night ver); 2 ad `1510_*` chỉ nhận 2 và 6 hiển thị | Kiểm lại dữ liệu 04/11: chạm ngưỡng chi mà 0 Install → tắt |
| 9 | Ad `2910_cat-bunny-tea` (Night ver) | **Thay bằng creative mới** (tắt ad này) | 0 chi, 0 hiển thị cả 02/11 lẫn 03/11, trạng thái ACTIVE, `issues` rỗng (không DISAPPROVED/WITH_ISSUES); điều kiện đã đặt ở báo cáo ngày 02/11 | Creative mới có ≥ 1 hiển thị ở dữ liệu 04/11 |
| 10 | Camp `US_AA_ios_claude_27/10` (PAUSED) | **Giữ PAUSED**; không bật lại với bộ ad hiện tại. Điều kiện bật lại: có creative mới (không dùng bộ `1510_*`, `1910_*`, `1410_*`) và camp 2/11 đạt CPI cộng dồn ≤ 58.993 sau ≥ 10 Install | CPI cộng dồn 169.294 = 373% mốc, ngưỡng 130%; chi 338.588 = 3,4× ngân sách ngày 100.000; n=2 Install; 7/8 ad có chi đều 0 Install | Camp 2/11 đủ 10 Install rồi xét lại |

---

**Note**

- Nguồn: Meta `camp_data_daily_2026-11-03.json` (account `act_2284374015311688`, cửa sổ baseline 2026-10-21..2026-11-03); TikTok + AppLovin `net_data_daily_2026-11-03.json`; GA4 `quality_daily_2026-11-03.json` (`ga4_note` trống, có số ngày 03/11). Không gọi lại API, không chạy script kéo dữ liệu. Trạng thái camp đọc từ trường `status`/`effective_status` và Spend 02–03/11 trong file nguồn, chưa đối chiếu lại qua MCP trong lượt này.
- AppLovin: chi tiêu gốc USD, **là số quy đổi** theo tỷ giá hiện nay 1 USD = 25.769,07 VND (nguồn open-er-api, ngày 2026-11-04), một tỷ giá cho cả ngày báo cáo, ngày trước và last7; ngày AppLovin tính theo UTC. CPI từng camp AppLovin lấy theo nguồn, lệch dưới 0,5% so với Spend ÷ Install do làm tròn quy đổi. CTR AppLovin 86–92% (Clicks gần bằng hiển thị) nên chỉ so CPI với network khác.
- Số ngày trước đã được network cập nhật so với báo cáo hôm qua: TikTok Install 02/11 là 19 (hôm qua ghi 17; CPI 31.599 thay vì 35.317); AppLovin Spend 02/11 là 607.377 (hôm qua 606.784, do tỷ giá hôm nay 25.769,07 thay vì 25.743,91). Tổng 3 network ngày 02/11 theo file hôm nay: 2.304.717 · 61 Install · CPI 37.782. Meta ngày 02/11 không đổi (1.096.951 · 29 Install).
- TikTok: Install là số tổng của network; 19 Install ngày 02/11 gồm 1 Install ghi cho T2 (chi 0). Dòng last7 của tổng TikTok gồm cả T2, T6 (DISABLE). T4, T5 cùng tên `US_AA_ios_huonglnq_3/11`, khác ID; last7 của hai camp này chính là ngày 03/11 (n=1, n=2).
- GA4 không tách theo network nên không gắn được với CPI từng network; cohort đều ≥ 100.
- Mốc Meta (CPI gộp 14 ngày 45.379, n=329 Install) tính từ M3–M6 (người khác lên), nên các camp này tự so với chính mình; `median_cpi_vnd` 41.121 chỉ tham khảo. CPI cộng dồn từ lúc bắt đầu của từng camp (M5 từ 15/10, M6 từ 22/9) và mốc 14 ngày dùng hai cửa sổ khác nhau. Mốc và trần ngân sách (`scale_ceiling_vnd` 1.000.000) chỉ có cho Meta.
- n nhỏ (< 10 Install): mọi camp Meta ở cấp ngày (M6 7, M5 8, M3 3, M4 2, M1 2); M1 ngày 2 (4 Install cộng dồn); mọi camp TikTok và AppLovin ở cấp ngày; mọi ad. Kết luận cấp ngày chỉ dùng làm tín hiệu theo dõi.
- Camp ngoài US đã dừng theo chủ trương chỉ chạy US (HuongLNQ 02/11/2026). Đề xuất ở 2.3 và mục 4 chưa thực thi, chờ người duyệt.
