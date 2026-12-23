# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 11/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-12
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-11 so với ngày liền trước (2026-11-10) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_daily_2026-11-11.json` (Meta Ads, account `act_2284374015311688`) · `net_data_daily_2026-11-11.json` (TikTok Ads, AppLovin) · `quality_daily_2026-11-11.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. **Meta:** 11 camp trong tài khoản — **9 camp Claude lên** (`by_claude` = true: M1 `US_AA_ios_claude_11/11`, M4 `…_10/11_Otherstyles`, M5 `…_9/11` đang ACTIVE; M2 `…_10/11_Cuteanimal`, M3 `…_10/11_Christmas`, M6 `…_5/11`, M7 `…_4/11`, M8 `…_2/11`, M9 `…_27/10` PAUSED) và **2 camp người khác lên** (M10 `US_AA_ios_huonglnq_26/10_IGreel`, M11 `US_AA_ios_anhdm_22/9`, đang bật). **TikTok:** 10 camp ENABLE (T1–T8, T10, T11; T1–T4 tạo ngày 10/11) + 2 camp DISABLE (T9, T12). **AppLovin:** 7 camp (A1–A7), 6 camp có chi. TikTok, AppLovin: nguồn không đánh dấu người lên camp; theo token trong tên, camp TikTok `claude` = Claude lên, `huonglnq` = người khác lên; camp AppLovin không có token `claude` (A5–A7 không ghi người tạo) nên xếp vào nhóm người khác lên. TikTok không thuộc nhóm Meta `_claude_` nên xếp vào nhóm "camp còn lại".

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 11/11 chi 5.754.115 VND (+27,9%), 117 Install (−1,7%), CPI chung 49.181 (+30,1%). Meta CPI 64.319 (+14,3%), TikTok 36.793 (+41,1%), AppLovin 101.696 (−46,2%).
- **Nguyên nhân chính:** TikTok chiếm 52,4% Spend, CPI +41,1% (ipm −26,3%; 4 camp mới 10/11 CPI 76.294); Meta CPI tăng do `anhdm_22/9` cvr 33,33% → 8,82%.
- **Cần quyết:** giảm −20% TikTok T8, T11; tăng +20% TikTok T5, AppLovin A1, A3; giữ ngân sách Meta M10, M11.
- **Rủi ro lớn nhất:** n nhỏ ở hầu hết camp (3 camp Claude đang bật có 1–2 Install; AppLovin 1–5 Install/camp); GA4 chưa có số ngày 11/11.

Quy ước: Δ% = ngày 11/11 so với 10/11, tính tương đối. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. n nhỏ = dưới 10 Install. Mọi số đều VND. Mốc baseline Meta = CPI gộp 14 ngày (29/10–11/11) **48.622**, n = 193 Install (M10: 80 Install, CPI 45.078; M11: 113 Install, CPI 51.132).

### Meta (6 camp có chi cả hai ngày + 2 camp PAUSED có chi một ngày + 3 camp không chi 11/11)

| Mã | Camp | Dòng | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_11/11` (Claude, ACTIVE) | ngày 11/11 | 47.500 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh (n nhỏ) | 47.500 | chưa có kỳ so sánh |
| | | cộng dồn từ 11/11 | 47.500 | | 1 | | 47.500 | |
| M2 | `US_AA_ios_claude_10/11_Cuteanimal` (Claude, PAUSED) | ngày 11/11 | 86.279 | +52,6% | 0 | 0 → 0 | — | — |
| | | cộng dồn từ 10/11 | 142.827 | | 0 | | — | |
| M3 | `US_AA_ios_claude_10/11_Christmas` (Claude, PAUSED) | ngày 11/11 | 97.138 | +81,2% | 0 | 0 → 0 | — | — |
| | | cộng dồn từ 10/11 | 150.749 | | 0 | | — | |
| M4 | `US_AA_ios_claude_10/11_Otherstyles` (Claude, ACTIVE) | ngày 11/11 | 140.310 | +153,7% | 1 | từ 0 (n nhỏ) | 140.310 | chưa có kỳ so sánh |
| | | cộng dồn từ 10/11 | 195.619 | | 1 | | 195.619 | |
| M5 | `US_AA_ios_claude_9/11` (Claude, ACTIVE) | ngày 11/11 | 109.754 | +55,7% | 1 | 0,0% (1 → 1, n nhỏ) | 109.754 | +55,7% |
| | | cộng dồn từ 09/11 | 180.256 | | 2 | | 90.128 | |
| M6 | `US_AA_ios_claude_5/11` (Claude, PAUSED) | ngày 11/11 | 0 | −100% | 0 | −100% (2 → 0, n nhỏ) | — | — |
| | | cộng dồn từ 05/11 | 2.472.495 | | 28 | | 88.303 | |
| M7 | `US_AA_ios_claude_4/11` (Claude, PAUSED) | ngày 11/11 | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| | | cộng dồn từ 04/11 | 517.086 | | 2 | | 258.543 | |
| M8 | `US_AA_ios_claude_2/11` (Claude, PAUSED) | ngày 11/11 | 233.885 | −36,1% | 7 | +40,0% (5 → 7, n nhỏ) | 33.412 | −54,3% |
| | | cộng dồn từ 02/11 | 3.406.355 | | 48 | | 70.966 | |
| M9 | `US_AA_ios_claude_27/10` (Claude, PAUSED) | ngày 11/11 | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| | | cộng dồn từ 27/10 | 338.588 | | 2 | | 169.294 | |
| M10 | `US_AA_ios_huonglnq_26/10_IGreel` (người khác, ACTIVE) | ngày 11/11 | 324.578 | −13,6% | 9 | 0,0% (9 → 9, n nhỏ) | 36.064 | −13,6% |
| | | cộng dồn từ 26/10 | 3.863.759 | | 83 | | 46.551 | |
| M11 | `US_AA_ios_anhdm_22/9` (người khác, ACTIVE) | ngày 11/11 | 375.577 | −9,9% | 3 | −76,9% (13 → 3, n nhỏ) | 125.192 | +290,3% |
| | | cộng dồn từ 22/09 | 31.926.357 | | 810 | | 39.415 | |
| | **Tổng Meta** | ngày 11/11 | **1.415.021** | **−16,1%** | **22** | **−26,7% (30 → 22)** | **64.319** | **+14,3% (56.253 → 64.319)** |

Ghi chú: M2, M3, M8 ở trạng thái PAUSED tại thời điểm kéo dữ liệu nhưng vẫn ghi chi trong ngày 11/11; M6 chi 292.998 ngày 10/11 rồi 0. Tổng Meta gồm cả các camp này. Camp Claude (M1–M9): chi 714.866, 10 Install, CPI 71.487 (ngày 10/11: 894.798, 8 Install, CPI 111.850). Camp người khác (M10, M11): chi 700.155, 12 Install, CPI 58.346 (ngày 10/11: 792.783, 22 Install, CPI 36.036).

### TikTok (10 camp ENABLE + 2 camp DISABLE; Install = số tổng của network)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_claude_10/11_other` | 250.000 | +422,9% | 3 | từ 0 (n nhỏ) | 83.333 | chưa có kỳ so sánh | 297.803 | 3 | 99.268 |
| T2 | `US_AA_ios_claude_10/11_cuteanimal` | 250.000 | +1.059,6% | 0 | 0 → 0 | — | — | 271.560 | 0 | — |
| T3 | `US_AA_ios_claude_10/11_christmas` | 241.828 | +334,2% | 7 | +600,0% (1 → 7, n nhỏ) | 34.547 | −38,0% | 297.521 | 8 | 37.190 |
| T4 | `US_AA_ios_claude_10/11_timelapse` | 250.000 | +398,8% | 3 | từ 0 (n nhỏ) | 83.333 | chưa có kỳ so sánh | 300.117 | 3 | 100.039 |
| T5 | `US_AA_ios_claude_9/11_colorpeek` | 250.000 | 0,0% | 10 | +100,0% (5 → 10, n nhỏ) | 25.000 | −50,0% | 524.180 | 15 | 34.945 |
| T6 | `US_AA_ios_claude_9/11` | 174.619 | −16,9% | 4 | +33,3% (3 → 4, n nhỏ) | 43.655 | −37,7% | 574.649 | 10 | 57.465 |
| T7 | `US_AA_ios_huonglnq_6/11` | 400.000 | 0,0% | 18 | −5,3% | 22.222 | +5,6% | 2.172.687 | 105 | 20.692 |
| T8 | `US_AA_ios_claude_4/11` | 500.642 | +0,1% | 15 | −31,8% | 33.376 | +46,8% | 3.209.758 | 126 | 25.474 |
| T9 | `US_AA_ios_huonglnq_3/11` (id …3886, DISABLE) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 188.020 | 5 | 37.604 |
| T10 | `US_AA_ios_huonglnq_3/11` (id …6482) | 199.393 | −1,3% | 8 | −46,7% | 24.924 | +85,1% | 1.400.950 | 58 | 24.154 |
| T11 | `US_AA_ios_huonglnq_26/10` | 500.566 | −1,0% | 12 | −25,0% | 41.714 | +32,0% | 3.308.183 | 109 | 30.350 |
| T12 | `US_AA_ios_huonglnq_21/10` (DISABLE) | 0 | 0 → 0 | 2 | −60,0% (5 → 2, n nhỏ) | — (chi 0) | — | 1.946.939 | 55 | 35.399 |
| | **Tổng TikTok** | **3.017.048** | **+34,5%** | **82** | **−4,7% (86 → 82)** | **36.793** | **+41,1% (26.082 → 36.793)** | **14.492.367** | **497** | **29.160** |

Ghi chú: T12 chi 0 trong ngày 11/11 nhưng còn 2 Install (số tổng của network); số này nằm trong 82 Install của tổng TikTok, không tính lại CPI.

### AppLovin (6 camp có chi, quy đổi VND; 1 USD = 25.655,85 VND, nguồn open-er-api ngày 12/11/2026)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` (id c652…) | 199.346 | +5,1% | 5 | +400,0% (1 → 5, n nhỏ) | 39.767 | −79,0% | 1.400.040 | 25 | 55.930 |
| A2 | `US_AA_ios_huonglnq_19/10` (id 5898…) | 198.833 | +3,2% | 3 | +200,0% (1 → 3, n nhỏ) | 66.192 | −65,6% | 1.439.550 | 29 | 49.516 |
| A3 | `US_AA_ios_huonglnq_19/10` (id 1dad…) | 211.917 | +14,4% | 3 | +200,0% (1 → 3, n nhỏ) | 70.554 | −61,9% | 1.399.783 | 17 | 82.355 |
| A4 | `US_AA_ios_huonglnq_15/10` | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 0 | 0 | — |
| A5 | `US_AA_ios_11/11_Winter` | 328.395 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh (n nhỏ) | 328.395 | chưa có kỳ so sánh | 328.395 | 1 | 328.395 |
| A6 | `US_AA_ios_11/11_Christmas_2` | 204.221 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — | 204.221 | 0 | — |
| A7 | `US_AA_ios_11/11_Christmas` | 179.334 | chưa có kỳ so sánh | 1 | chưa có kỳ so sánh (n nhỏ) | 179.334 | chưa có kỳ so sánh | 179.334 | 1 | 179.334 |
| | **Tổng AppLovin** | **1.322.046** | **+133,0% (567.507 → 1.322.046)** | **13** | **+333,3% (3 → 13)** | **101.696** | **−46,2% (189.169 → 101.696)** | **4.951.323** | **73** | **67.826** |

Ghi chú: Spend AppLovin là số quy đổi từ USD theo tỷ giá hiện nay (một tỷ giá cho cả ngày báo cáo, ngày trước và 7 ngày). Ngày AppLovin theo UTC.

### Tổng 3 network (VND)

| Network | Spend | Δ% | Tỷ trọng Spend | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| Meta | 1.415.021 | −16,1% | 24,6% (ngày trước 37,5%) | 22 | −26,7% | 64.319 | +14,3% |
| TikTok | 3.017.048 | +34,5% | 52,4% (ngày trước 49,9%) | 82 | −4,7% | 36.793 | +41,1% |
| AppLovin | 1.322.046 | +133,0% | 23,0% (ngày trước 12,6%) | 13 | +333,3% | 101.696 | −46,2% |
| **Tổng 3 network** | **5.754.115** | **+27,9% (4.498.205 → 5.754.115)** | 100% | **117** | **−1,7% (119 → 117)** | **49.181** | **+30,1% (37.800 → 49.181)** |

Tổng 3 network = Meta + `total_vnd_ex_meta` (TikTok + AppLovin: 4.339.094 Spend, 95 Install, CPI 45.675; ngày trước 2.810.624, 89 Install, CPI 31.580; last7 19.443.690, 570 Install, CPI 34.112). Tỷ trọng Install ngày 11/11: Meta 18,8%, TikTok 70,1%, AppLovin 11,1%. Cả 3 network đều có dữ liệu, không thiếu network nào.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Cách đọc: mỗi ô = giá trị ngày 11/11 (Δ% so với 10/11). CPI = CPM ÷ ipm và ipm ≈ CTR × cvr × 10. Meta có Tần suất; TikTok, AppLovin không có Tần suất trong nguồn.

#### Meta

**Cấp camp** (camp có chi ngày 11/11; M6 chi 0 ngày 11/11, M7 và M9 chi 0 cả hai ngày):

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % (cài/click) | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 `claude_11/11` | 47.500 (chưa có kỳ so sánh) | 155 | 306.452 | 0,645 | 1 | 100,00 | 6,452 | 1 | 47.500 | 1,157 |
| M2 `claude_10/11_Cuteanimal` (PAUSED) | 86.279 (+52,6%) | 363 (+70,4%) | 237.683 (−10,5%) | 1,377 (+46,7%) | 5 (+150,0%) | 0,00 (0 → 0) | 0,000 | 0 | — | 1,127 (0,0%) |
| M3 `claude_10/11_Christmas` (PAUSED) | 97.138 (+81,2%) | 444 (+96,5%) | 218.779 (−7,8%) | 1,126 (−49,1%) | 5 (0,0%) | 0,00 (0 → 0) | 0,000 | 0 | — | 1,030 (−1,5%) |
| M4 `claude_10/11_Otherstyles` | 140.310 (+153,7%) | 569 (+150,7%) | 246.591 (+1,2%) | 0,879 (−33,5%) | 5 (+66,7%) | 20,00 (từ 0) | 1,757 (từ 0) | 1 (từ 0) | 140.310 | 1,072 (+2,3%) |
| M5 `claude_9/11` | 109.754 (+55,7%) | 521 (+68,6%) | 210.660 (−7,7%) | 0,576 (−55,5%) | 3 (−25,0%) | 33,33 (+33,3%) | 1,919 (−40,7%) | 1 (0,0%) | 109.754 (+55,7%) | 1,072 (−3,1%) |
| M8 `claude_2/11` (PAUSED) | 233.885 (−36,1%) | 1.267 (−30,2%) | 184.597 (−8,4%) | 1,184 (+43,3%) | 15 (0,0%) | 46,67 (+40,0%) | 5,525 (+100,7%) | 7 (+40,0%) | 33.412 (−54,3%) | 1,084 (−6,2%) |
| M10 `huonglnq_26/10_IGreel` | 324.578 (−13,6%) | 1.171 (−23,2%) | 277.180 (+12,5%) | 2,904 (+16,5%) | 34 (−10,5%) | 26,47 (+11,8%) | 7,686 (+30,2%) | 9 (0,0%) | 36.064 (−13,6%) | 1,063 (−0,4%) |
| M11 `anhdm_22/9` | 375.577 (−9,9%) | 2.037 (−13,6%) | 184.378 (+4,2%) | 1,669 (+0,9%) | 34 (−12,8%) | 8,82 (−73,5%) | 1,473 (−73,3%) | 3 (−76,9%) | 125.192 (+290,3%) | 1,088 (+3,1%) |
| **Tổng Meta** | **1.415.021 (−16,1%)** | **6.527 (−19,1%)** | **216.798 (+3,6%)** | **1,563 (+0,1%)** | **102 (−19,0%)** | **21,57 (−9,4%)** | **3,371 (−9,3%)** | **22 (−26,7%)** | **64.319 (+14,3%)** | không cộng được (reach trùng giữa camp) |

M6 ngày trước: Spend 292.998, 1.395 hiển thị, 20 clicks, 2 Install, CPI 146.499; ngày 11/11 chi 0.

**Cấp ad set** (camp ACTIVE; M5 chỉ có ad set `new hook test`, M10 chỉ có `IG Reel`, M11 chỉ có `Naomii` — số trùng với dòng camp ở trên; ad set của camp PAUSED không đưa vào):

| Camp › Ad set | Ngân sách ngày | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 › Video | 100.000 | 21.320 (chưa có kỳ so sánh) | 79 | 269.873 | 0,000 | 0 | — | 0,000 | 0 | — | 1,026 |
| M1 › Timelapse | 100.000 | 26.180 (chưa có kỳ so sánh) | 76 | 344.474 | 1,316 | 1 | 100,00 | 13,158 | 1 | 26.180 | 1,169 |
| M4 › Video | camp 100.000 (CBO) | 129.841 (+144,4%) | 516 (+143,4%) | 251.630 (+0,4%) | 0,969 (−31,5%) | 5 (+66,7%) | 20,00 (từ 0) | 1,938 (từ 0) | 1 (từ 0) | 129.841 | 1,073 (+2,2%) |
| M4 › Timelapse | camp 100.000 (CBO) | 10.469 (+378,0%) | 53 (+253,3%) | 197.528 (+35,3%) | 0,000 (0 → 0) | 0 | — | 0,000 | 0 | — | 1,060 (+6,0%) |

**Cấp ad** (chỉ ad có Spend trong ngày 11/11; ngoài bảng là ad 0 hiển thị trong ngày: M1 Video `0611_bunny-dog-stockings`, `0411_cat-love-yourself`; M1 Timelapse 9 ad `0211_bear-giant-pumpkin`, `2110_bear-beanbag-laptop`, `1410_cat-sardine-can`, `2810_purple-cat-flower`, `0411_bunny-dog-stockings`, `2810_santa-christmas-fireplace`, `2110_cat-bunny-tea`, `2810_starry-cat-headphones`, `2810_bunny-marshmallow-roast`; M10 `Tutorial so easy`, `New brush & Palette`, `Cat 2`, `Winter Camping`; M11 `Thỏ ngủ`, `Pink house 2`, `Gấu xanh`). Spend và Install ngày trước trong ngoặc.

| Camp › Ad set › Ad | Spend (ngày trước) | Install (ngày trước) | CPI | CTR % | Thruplay |
|---|---|---|---|---|---|
| M1 › Video › `2910_christmas-bear-fireplace` | 14.330 (—) | 0 (—) | — | 0,000 | 1 |
| M1 › Video › `0411_santa-christmas-fireplace` | 5.687 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Video › `0611_pig-tucking-bed` | 1.197 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Video › `0611_penguin-building-snowman` | 106 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2110_christmas-bear-fireplace` | 6.626 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `0211_reindeer-sleigh-ride` | 4.207 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2810_poodle-beach-nap` | 3.682 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2110_bear-bunny-laptop` | 2.659 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2110_bunny-bear-beanbag` | 2.391 (—) | 1 (—) | 2.391 (n nhỏ: 6 hiển thị, 1 click) | 16,667 | 0 |
| M1 › Timelapse › `1410_christmas-living-room` | 1.616 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2810_capybara-bento-box` | 1.203 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `0411_penguin-building-snowman` | 1.165 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `0411_pig-tucking-bed` | 975 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `0211_cat-love-yourself` | 647 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `1410_bunny-bear-sofa` | 644 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2810_cat-sardine-can` | 130 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `2110_capybara-bento-box` | 120 (—) | 0 (—) | — | 0,000 | 0 |
| M1 › Timelapse › `0211_cat-shark-plush` | 115 (—) | 0 (—) | — | 0,000 | 0 |
| M4 › Video › `0411_fire-flame-tutorial` | 112.568 (28.617) | 1 (0) | 112.568 | 1,116 | 22 |
| M4 › Video › `2810_girl-coloring-cat` | 8.671 (16.901) | 0 (0) | — | 0,000 | 2 |
| M4 › Video › `0411_girl-basket-plants` | 8.602 (7.601) | 0 (0) | — | 0,000 | 2 |
| M4 › Timelapse › `2110_pink-flower-creature` | 4.437 (1.096) | 0 (0) | — | 0,000 | 0 |
| M4 › Timelapse › `2110_mushroom-dream` | 3.153 (295) | 0 (0) | — | 0,000 | 0 |
| M4 › Timelapse › `0211_girl-basket-plants` | 2.879 (799) | 0 (0) | — | 0,000 | 1 |
| M5 › new hook test › `0911_reindeer-sleigh-ride` | 69.098 (27.959) | 1 (0) | 69.098 | 0,283 | 10 |
| M5 › new hook test › `0911_bunny-dog-stockings` | 20.942 (8.691) | 0 (0) | — | 2,198 | 5 |
| M5 › new hook test › `0911_christmas-bear-fireplace` | 19.714 (33.852) | 0 (1) | — | 0,000 | 4 |
| M10 › IG Reel › `Brush` | 298.452 (362.011) | 8 (9) | 37.306 | 2,639 | 87 |
| M10 › IG Reel › `Dots pattern` | 6.713 (696) | 1 (0) | 6.713 (n nhỏ: 20 hiển thị) | 20,000 | 1 |
| M10 › IG Reel › `Fav palette` | 6.319 (0) | 0 (0) | — | 6,250 | 1 |
| M10 › IG Reel › `Forest escape ASMR` | 6.152 (1.018) | 0 (0) | — | 0,000 | 0 |
| M10 › IG Reel › `Custom palette cat` | 2.868 (0) | 0 (0) | — | 0,000 | 0 |
| M10 › IG Reel › `Christmas inspiration` | 1.528 (0) | 0 (0) | — | 0,000 | 0 |
| M10 › IG Reel › `Turn off setting` | 1.323 (0) | 0 (0) | — | 0,000 | 0 |
| M10 › IG Reel › `Color peek` | 838 (7.284) | 0 (0) | — | 0,000 | 0 |
| M10 › IG Reel › `5 brushes` | 385 (0) | 0 (0) | — | 0,000 | 0 |
| M11 › Naomii › `Thỏ xem phim` | 363.433 (404.985) | 3 (12) | 121.144 | 1,722 | 113 |
| M11 › Naomii › `Chó sofa` (ad PAUSED) | 5.850 (8.054) | 0 (1) | — | 0,000 | 3 |
| M11 › Naomii › `Naomi's Collection` | 2.883 (84) | 0 (0) | — | 0,000 | 0 |
| M11 › Naomii › `Mèo đêm` | 2.799 (1.248) | 0 (0) | — | 0,000 | 0 |
| M11 › Naomii › `Chó 2` | 612 (2.608) | 0 (0) | — | 0,000 | 0 |

#### TikTok

**Cấp camp** (nguồn không kèm ad set/ad). T1–T4 là camp tạo 10/11: ngày liền trước chỉ có 73–103 hiển thị nên Δ chỉ để tham khảo; Δ của T1–T4 đưa cho Spend và Install, các chỉ số tỷ lệ ghi giá trị ngày 11/11 kèm ngày trước trong ngoặc.

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| T1 `claude_10/11_other` | 250.000 (+422,9%) | 2.625 (ngày trước 103) | 95.238 (ngày trước 464.107) | 0,724 (2,913) | 19 (3) | 15,79 (0) | 1,143 (0) | 3 (0) | 83.333 (—) |
| T2 `claude_10/11_cuteanimal` | 250.000 (+1.059,6%) | 3.950 (80) | 63.291 (269.500) | 0,658 (2,500) | 26 (2) | 0,00 (0) | 0,000 (0) | 0 (0) | — |
| T3 `claude_10/11_christmas` | 241.828 (+334,2%) | 1.009 (88) | 239.671 (632.875) | 1,487 (4,545) | 15 (4) | 46,67 (25,00) | 6,938 (11,364) | 7 (1) | 34.547 (55.693; −38,0%) |
| T4 `claude_10/11_timelapse` | 250.000 (+398,8%) | 1.685 (73) | 148.368 (686.534) | 1,187 (2,740) | 20 (2) | 15,00 (0) | 1,780 (0) | 3 (0) | 83.333 (—) |
| T5 `claude_9/11_colorpeek` | 250.000 (0,0%) | 3.181 (−53,3%) | 78.592 (+114,1%) | 1,132 (+67,7%) | 36 (−21,7%) | 27,78 (+155,6%) | 3,144 (+328,3%) | 10 (+100,0%) | 25.000 (−50,0%) |
| T6 `claude_9/11` | 174.619 (−16,9%) | 2.099 (−4,1%) | 83.192 (−13,3%) | 0,619 (−9,6%) | 13 (−13,3%) | 30,77 (+53,9%) | 1,906 (+39,1%) | 4 (+33,3%) | 43.655 (−37,7%) |
| T7 `huonglnq_6/11` | 400.000 (0,0%) | 3.228 (+4,6%) | 123.916 (−4,4%) | 1,239 (−15,1%) | 40 (−11,1%) | 45,00 (+6,6%) | 5,576 (−9,5%) | 18 (−5,3%) | 22.222 (+5,6%) |
| T8 `claude_4/11` | 500.642 (+0,1%) | 2.443 (+14,7%) | 204.929 (−12,7%) | 1,351 (−34,6%) | 33 (−25,0%) | 45,45 (−9,1%) | 6,140 (−40,6%) | 15 (−31,8%) | 33.376 (+46,8%) |
| T10 `huonglnq_3/11` (…6482) | 199.393 (−1,3%) | 331 (+2,8%) | 602.396 (−4,0%) | 3,927 (−29,7%) | 13 (−27,8%) | 61,54 (−26,2%) | 24,169 (−48,1%) | 8 (−46,7%) | 24.924 (+85,1%) |
| T11 `huonglnq_26/10` | 500.566 (−1,0%) | 2.363 (−16,6%) | 211.835 (+18,7%) | 1,397 (−3,5%) | 33 (−19,5%) | 36,36 (−6,8%) | 5,078 (−10,1%) | 12 (−25,0%) | 41.714 (+32,0%) |
| **Tổng TikTok** | **3.017.048 (+34,5%)** | **22.914 (+29,4%)** | **131.666 (+4,0%)** | **1,082 (−12,9%)** | **248 (+12,7%)** | **33,06 (−15,4%)** | **3,579 (−26,3%)** | **82 (−4,7%)** | **36.793 (+41,1%)** |

T9, T12 (DISABLE): chi 0 cả hai ngày; T12 còn 2 Install ngày 11/11 (5 ngày 10/11) — số tổng của network.

#### AppLovin

**Cấp camp** (nguồn không kèm ad set/ad). Mỗi camp chỉ có 72–172 hiển thị/ngày nên mọi Δ là n nhỏ.

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| A1 `huonglnq_19/10` (c652…) | 199.346 (+5,1%) | 158 (+64,6%) | 1.261.755 (−36,1%) | 91,139 (−1,7%) | 144 (+61,8%) | 3,47 (+209,8%) | 31,646 (+203,8%) | 5 (+400,0%) | 39.767 (−79,0%) |
| A2 `huonglnq_19/10` (5898…) | 198.833 (+3,2%) | 108 (−2,7%) | 1.841.064 (+6,1%) | 91,667 (+6,0%) | 99 (+3,1%) | 3,03 (+191,3%) | 27,778 (+208,3%) | 3 (+200,0%) | 66.192 (−65,6%) |
| A3 `huonglnq_19/10` (1dad…) | 211.917 (+14,4%) | 172 (+3,0%) | 1.231.994 (+11,1%) | 91,860 (−3,5%) | 158 (−0,6%) | 1,90 (+201,6%) | 17,442 (+191,3%) | 3 (+200,0%) | 70.554 (−61,9%) |
| A5 `11/11_Winter` | 328.395 | 105 | 3.128.217 | 85,714 | 90 | 1,11 | 9,524 | 1 | 328.395 |
| A6 `11/11_Christmas_2` | 204.221 | 77 | 2.650.762 | 83,117 | 64 | 0,00 | 0,000 | 0 | — |
| A7 `11/11_Christmas` | 179.334 | 72 | 2.492.466 | 88,889 | 64 | 1,56 | 13,889 | 1 | 179.334 |
| **Tổng AppLovin** | **1.322.046 (+133,0%)** | **692 (+85,0%)** | **1.910.413 (+25,9%)** | **89,451 (−2,7%)** | **619 (+79,9%)** | **2,10 (+140,8%)** | **18,786 (+134,2%)** | **13 (+333,3%)** | **101.696 (−46,2%)** |

A4 chi 0 cả hai ngày và 7 ngày. CTR AppLovin ~89% (clicks gần bằng hiển thị) là đặc trưng của nguồn này, chỉ so sánh trong chính AppLovin, không so với Meta hoặc TikTok. `sales_vnd_7d` (tham khảo): A1 51.312, A2 128.279, A3 25.656.

#### Chất lượng người dùng (GA4)

GA4 chưa có số ngày 11/11 (`ga4_note`: các chỉ số chất lượng bỏ trống; giá trị 0 của D1/D3 ngày 11/11 là chỗ trống, không phải số đo). Bảng dùng ngày GA4 mới nhất có số: **10/11 so với 09/11**. D1 của ngày t = người cài ngày t−1 còn mở app ở t; D3 = cohort t−3. Δ tính tương đối.

| Chỉ số | US · iOS 10/11 | US · iOS 09/11 | Δ% | Toàn app 10/11 | Toàn app 09/11 | Δ% |
|---|---|---|---|---|---|---|
| Retention D1 | 15,77% (n=222) | 23,87% (n=222) | −34,0% | 15,25% (n=459) | 20,85% (n=542) | −26,9% |
| Retention D3 | 6,31% (n=206) | 5,59% (n=143) | +12,8% (≈13 và ≈8 người còn lại, đọc thận trọng) | 6,63% (n=573) | 5,01% (n=459) | +32,3% |
| Event/user | 369,06 | 427,63 | −13,7% | 287,80 | 333,01 | −13,6% |
| Session/user | 1,234 | 1,267 | −2,6% | 0,968 | 1,008 | −3,9% |
| Phút/user | 13,32 | 16,08 | −17,2% | 10,04 | 11,32 | −11,3% |
| Phút/session | 10,80 | 12,69 | −14,9% | 10,37 | 11,23 | −7,6% |
| Active users | 488 | 528 | −7,6% | 1.598 | 1.688 | −5,3% |

Mọi cohort đều n ≥ 100 nên không có ô nào "n nhỏ, chưa kết luận" ở cấp cohort; riêng D3 US · iOS chỉ còn khoảng 13 và 8 người, biến động của D3 dễ do số người nhỏ. D1 US · iOS 15,77% nằm trong nửa thấp của dải 6 ngày (15,64%–23,87%).

### 2.2 Vấn đề

**Tổng 3 network (P1).** CPI tổng 49.181, +30,1% (37.800 → 49.181): Spend +27,9% (+1.255.910) nhưng Install −1,7% (119 → 117). Phần Spend tăng đến từ TikTok +773.931 (Install −4) và AppLovin +754.539 (Install +10); Meta giảm −272.560 (Install −8). Install tổng gần như giữ nguyên trong khi Spend tăng gần 28%, đó là lý do CPI chung tăng.

**TikTok kéo CPI chung lên (P1).** CPI 36.793 (+41,1%) = CPM +4,0% ÷ ipm −26,3% (CTR −12,9% × cvr −15,4%): giá hiển thị gần đi ngang, phần lớn do chuyển đổi giảm. Đã kiểm theo nhóm camp: 4 camp tạo 10/11 (T1–T4) chi 991.828 (32,9% Spend TikTok) chỉ ra 13 Install, CPI 76.294; 8 camp còn lại (cả T9, T12 và các camp cũ) chi 2.025.220, 69 Install, CPI 29.351 so với 24.329 ngày trước (+20,6%; Spend −2,1%, Install 85 → 69). Cờ vượt ngưỡng so `last7` của chính camp: T8 `claude_4/11` CPI ngày 33.376 = 131,0% `last7` 25.474 (n last7 = 126), do ipm −40,6% (CTR −34,6%, cvr −9,1%) còn CPM −12,7%; T11 `huonglnq_26/10` CPI 41.714 = 137,4% `last7` 30.350 (n last7 = 109), do CPM +18,7% và ipm −10,1%. T10 CPI +85,1% (24.924 so 13.466) nhưng = 103,2% `last7` 24.154 (n = 58) nên về mặt `last7` vẫn bình thường; ipm −48,1% do CTR −29,7% và cvr −26,2%. Camp tốt hơn `last7`: T5 CPI 25.000 = 71,5% `last7` 34.945 (n = 15), T6 CPI 43.655 = 76,0% `last7` 57.465 (n = 10).

**Meta: camp `anhdm_22/9` (M11) kéo CPI Meta lên (P1).** CPI M11 125.192 so 32.075 (+290,3%) = CPM +4,2% ÷ ipm −73,3%; CTR gần như không đổi (+0,9%), cvr 33,33% → 8,82% (−73,5%): 34 clicks cho 3 Install so với 39 clicks cho 13 Install. Ad `Thỏ xem phim` chiếm 96,8% Spend ngày (363.433), 3 Install (12 ngày trước), cvr 8,82% so 34,29%. Đã kiểm ngược: M10 (cvr +11,8%) và M8 (cvr +40,0%) không giảm cvr, nên đây là biến động riêng của M11, không phải toàn tài khoản. Bỏ M11 ra, Meta còn lại CPI 54.708 (1.039.444 / 19 Install) so với 74.741 ngày trước (−26,8%). n Install ngày của M11 = 3, nên đây là một ngày đáng theo dõi, chưa đủ kết luận xu hướng. CPI cộng dồn M11 39.415 = 81,1% mốc 48.622 (n = 810), nhưng CPI 14 ngày của chính camp 51.132 = 105,2% mốc (n = 113).

**Meta: tổng.** CPI 64.319 (+14,3%) = CPM +3,6% ÷ ipm −9,3% (CTR +0,1% × cvr −9,4%): chuyển đổi (cvr) là yếu tố chính, giá hiển thị đóng góp nhỏ. Spend −16,1%, Hiển thị −19,1%. M10 `IGreel` cải thiện: CPI 36.064 (−13,6%) = CPM +12,5% ÷ ipm +30,2% (CTR +16,5% × cvr +11,8%); ad `Brush` chiếm 92,0% Spend ngày (298.452), 8/9 Install, CPI 37.306. M8 `claude_2/11` (PAUSED) CPI 33.412 (−54,3%) nhờ ipm +100,7% (CTR +43,3%, cvr +40,0%), n = 7.

**Meta: camp Claude đang bật so với mốc (P2, n nhỏ).** M1 CPI cộng dồn 47.500 = 97,7% mốc 48.622 (n = 1 Install, ngày đầu); M4 195.619 = 402,3% mốc (n = 1; ad set `Video` 182.960 = 376,3%); M5 90.128 = 185,4% mốc (n = 2; ad set `new hook test` cùng số). Cả ba dưới 3 Install nên chưa đủ mẫu; các cờ P1 "CPI cộng dồn cao hơn mốc" của M4, M5 và ad set `Video`, `new hook test` đều đúng số nhưng ở n = 1–2. Camp PAUSED vẫn mang cờ: M6 88.303 (181,6%, n = 28), M7 258.543 (531,8%, n = 2), M8 70.966 (145,9%, n = 48), M9 169.294 (348,2%, n = 2); ad set `Color peek` (M7) 258.543, `Night ver` (M8) 125.492 (258,1%, n = 2). M2 và M3 (PAUSED) chi dồn 142.827 và 150.749 (2,9× và 3,1× mốc CPI) mà 0 Install, CTR 1,377% và 1,126%. M4 chi 140.310 = 140,3% ngân sách ngày 100.000 (ngày đầu 10/11 chi 55.309 vì camp mới bắt đầu); M1 chi 47.500 = 23,8% ngân sách ngày 200.000 (ngày đầu, 155 hiển thị).

**Meta: cờ "đang bật nhưng 0 hiển thị trong ngày" (18 ad, P2).** 11 ad thuộc M1 (ngày đầu của camp, 29 ad chia 200.000 ngân sách nên phân phối chưa tới hết); 4 ad của M10 (`Tutorial so easy` chưa từng chi; `New brush & Palette` cộng dồn 35.855, 0 Install; `Cat 2` cộng dồn 343.584, 9 Install, CPI 38.176; `Winter Camping` 4.982, 0 Install) và 3 ad của M11 (`Thỏ ngủ` 212.358, 1 Install; `Pink house 2` 26.444, 1 Install; `Gấu xanh` 60.784, 0 Install). Với M10 và M11, chi dồn vào 1 ad (`Brush` 92,0%, `Thỏ xem phim` 96,8%) nên các ad còn lại không được phân phối.

**Meta: cờ P3 "CPI tốt hơn mốc — đủ điều kiện xét tăng ngân sách" của M11.** Cờ dựa vào CPI cộng dồn 39.415 (81,1% mốc); kiểm lại bằng CPI 14 ngày của camp 51.132 (105,2% mốc, n = 113) và CPI ngày 125.192 (257,5% mốc, n = 3) thì điều kiện ≤ 90% mốc không đạt. Cờ này không dùng để tăng ngân sách hôm nay.

**AppLovin (P2).** CPI 101.696 (−46,2%) = CPM +25,9% ÷ ipm +134,2% (CTR −2,7% × cvr +140,8%): CPI giảm nhờ cvr, trong khi giá hiển thị tăng. Install 3 → 13 nhưng n nhỏ: A1–A3 mỗi camp 1 → 3–5 Install. A2 CPI 66.192 = 133,7% `last7` 49.516 (n last7 = 29), CPM +17,3% (1.841.064 so 1.569.881) và ipm −12,2% (27,778 so 31,625); chi/ngày 198.833 = $7,75 nên chưa vượt sàn $10 (256.559). 3 camp mới 11/11 (A5–A7) chi 711.950 (53,9% Spend AppLovin) chỉ 2 Install, CPI gộp 355.975; CPM 2.492.466–3.128.217 so 1.392.904 của 3 camp 19/10 gộp (1,8–2,2×); mỗi camp 72–105 hiển thị, ngày đầu nên `last7` trùng với ngày, chưa có mốc. `sales_vnd_7d` 3 camp 19/10 tổng 205.247 (tham khảo) so với Spend 7 ngày 4.239.373.

**Network kéo / giữ chung cuộc hôm nay.** TikTok kéo CPI chung lên (52,4% Spend, 70,1% Install, CPI +41,1%); AppLovin giữ lại một phần (CPI −46,2%, +10 Install, 23,0% Spend); Meta giảm Spend nhưng Install −8, CPI +14,3% do M11. GA4 không tách theo network nên chưa gắn CPI với retention: D1 US · iOS 15,77% (−34,0%) của ngày 10/11 là tương quan theo thời gian với đợt tăng chi camp mới 10/11, chưa có bằng chứng nhân quả.

### 2.3 Đề xuất hướng tối ưu tiếp theo

**Trạng thái camp (kiểm theo `status` và chi trong dữ liệu):**

| Network | Đang chạy (ENABLE/ACTIVE, có chi 11/11) | Đã tắt / PAUSED |
|---|---|---|
| Meta | M1, M4, M5 (Claude); M10, M11 (người khác) | M2, M3 (chi 11/11 trước khi dừng), M6, M7, M8 (chi 11/11), M9 |
| TikTok | T1–T8, T10, T11 (ENABLE) | T9, T12 (DISABLE) |
| AppLovin | A1, A2, A3, A5, A6, A7 (có chi 11/11) | A4 (chi 0 trong 7 ngày) |

Camp đang dừng chỉ nêu điều kiện bật lại ở dưới; không đề xuất "dừng" camp đã dừng. Mọi đề xuất chưa thực thi, chờ người duyệt.

#### (a) Campaign

**Meta**

| P | Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | M11 `anhdm_22/9` (nhóm `_anhdm_`: chỉ ngân sách + bật/tắt) | GIỮ ngân sách 400.000 (không tăng). Nếu số ngày 12/11 CPI vẫn > 63.209 (130% mốc) thì GIẢM −20% còn 320.000 | CPI ngày 125.192 = 257,5% mốc 48.622, n = 3; CPI 14 ngày 105,2% mốc (n = 113) nên chưa đủ điều kiện tăng | CPI ngày ≤ 48.622; cvr ≥ 25% |
| P2 | M10 `huonglnq_26/10_IGreel` (camp còn lại) | GIỮ ngân sách 400.000; chưa tăng | CPI cộng dồn 46.551 = 95,7% mốc (> 90%); CPI ngày 36.064 = 74,2% mốc nhưng n = 9; chi 81,1% ngân sách | CPI cộng dồn ≤ 43.760 (90% mốc) để xét tăng +20% = 480.000 |
| — | M1, M4, M5 (Claude, `_claude_`) | Xem mục 4 | Ngưỡng cố định, đề xuất ở mục 4 | — |

**TikTok** (ngân sách đặt chưa có trong dữ liệu; mức đề xuất ghi "so với mức chi/ngày gần nhất"; mốc = `last7` của chính camp)

| P | Camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | T8 `claude_4/11` | GIẢM −20% so với mức chi gần nhất (500.642 → khoảng 400.000/ngày) | CPI ngày 33.376 = 131,0% `last7` 25.474, vượt ngưỡng 130% (n last7 = 126; ngày 15 Install); ipm −40,6% | CPI ≤ 26.000; Install/ngày giữ ≥ 12 |
| P1 | T11 `huonglnq_26/10` | GIẢM −20% so với mức chi gần nhất (500.566 → khoảng 400.000/ngày) | CPI ngày 41.714 = 137,4% `last7` 30.350, vượt ngưỡng 130% (n last7 = 109); CPM +18,7% | CPI ≤ 31.000 |
| P2 | T5 `claude_9/11_colorpeek` | TĂNG +20% (250.000 → khoảng 300.000/ngày) | CPI ngày 25.000 = 71,5% `last7` 34.945 (n last7 = 15 ≥ 10), chi đúng 250.000 hai ngày liền (coi là chạm ngân sách, suy ra từ chi) | CPI ≤ 34.945; Install/ngày +20% |
| P2 | T2 `claude_10/11_cuteanimal` | GIỮ, kiểm số ngày 12/11; nếu vẫn 0 Install thì TẮT | Chi dồn 271.560 (9,3× CPI `last7` TikTok 29.160) mà 0 Install, 28 clicks; ngày 2 nên chưa đủ mẫu | Có ≥ 1 Install, hoặc dừng chi ≈ 250.000/ngày |
| P3 | T6 `claude_9/11` | GIỮ, chưa tăng | CPI ngày 43.655 = 76,0% `last7` (n = 10, đúng ngưỡng mẫu) nhưng chi 174.619 thấp hơn ngày trước 210.113 (chưa chạm ngân sách) | Kiểm lại số ngày 12/11 |
| P3 | T1, T3, T4 (camp 10/11) | GIỮ, kiểm số ngày 12/11 | Chưa đủ mẫu (n last7 lần lượt 3, 8, 3 < 10); T3 CPI 34.547 = 92,9% `last7` 37.190 | Đủ ≥ 10 Install/camp để so với `last7` |
| P3 | T7, T10 | GIỮ | T7 CPI = 107,4% `last7` (n = 105); T10 = 103,2% `last7` (n = 58); trong ngưỡng | CPI quanh 20.692 và 24.154 |

**AppLovin** (ngân sách đặt không có trong dữ liệu; sàn nền tảng $10/ngày = 256.559 VND; chi/ngày > $10 nghĩa là ngân sách > $10)

| P | Camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | A1 `19/10` (c652…) | TĂNG +20% ngân sách hiện tại | CPI ngày 39.767 = 71,1% `last7` 55.930 (n last7 = 25 ≥ 10); `sales_vnd_7d` 51.312 (tham khảo, bằng 3,7% Spend 7 ngày) | CPI ≤ 55.930; Install +20% |
| P2 | A3 `19/10` (1dad…) | TĂNG +20% ngân sách hiện tại | CPI ngày 70.554 = 85,7% `last7` 82.355 (n last7 = 17 ≥ 10); `sales_vnd_7d` 25.656 (tham khảo, 1,8% Spend 7 ngày); CPI tuyệt đối vẫn cao nhất nhóm nên kiểm lại số ngày 12/11 | CPI ≤ 82.355 |
| P2 | A2 `19/10` (5898…) | GIỮ ngân sách, KHÔNG giảm | CPI ngày 66.192 = 133,7% `last7` 49.516 (n = 29) vượt 130%, nhưng chi/ngày $7,75 ≤ $10 nên không giảm | Xử lý bằng creative (mục b) |
| P2 | A5, A6, A7 (`11/11`) | GIỮ, kiểm số ngày 12/11; thử đổi định dạng/placement/đối tượng hoặc bid để hạ CPM | CPM 2.492.466–3.128.217 = 1,8–2,2× CPM gộp 3 camp 19/10 (1.392.904); `last7` trùng ngày nên chưa có mốc, A5 chi $12,80 (> $10) nhưng chưa có cơ sở giảm | CPM ≤ 1.600.000; CPI ≤ 100.000 |

**Camp đang PAUSED / DISABLE: điều kiện bật lại.** M8 `claude_2/11` (CPI ngày 33.412 = 68,7% mốc, n = 7; cộng dồn 70.966 = 145,9% mốc, n = 48): chỉ cân nhắc bật lại khi CPI ngày ≤ 43.760 (90% mốc) liên tục ≥ 2 ngày kèm ≥ 10 Install. M2, M3 (0 Install sau 142.827 và 150.749): chỉ bật lại khi có creative mới cho concept `Cuteanimal`, `Christmas`. M6, M7, M9: CPI cộng dồn 181,6%, 531,8%, 348,2% mốc, chỉ bật lại khi có creative mới. T9, T12 (TikTok DISABLE): chỉ bật lại khi có lý do mới, hiện không có đề xuất.

#### (b) Creative asset

**Meta**

| P | Phạm vi | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | M10 `IGreel` (camp còn lại) | THÊM 2–3 biến thể hook/chữ cho concept `Brush` | `Brush` chiếm 92,0% Spend ngày, 8/9 Install, CTR 2,639%, ipm 7,279; cộng dồn 58 Install, CPI 44.381 = 91,3% mốc | CPI ngày ≤ 36.000; chi không dồn > 85% vào 1 ad |
| P3 | M10 `IGreel` | TẮT `Forest escape ASMR` và `New brush & Palette` | Cộng dồn 76.073 và 35.855 chi (1,6× và 0,7× mốc CPI) mà 0 Install | Giảm chi vô ích ≈ 112.000 cộng dồn |
| P3 | M11 `anhdm_22/9` (nhóm `_anhdm_`: chỉ bật/tắt creative, không đề xuất đổi/thêm) | TẮT `Gấu xanh` (cộng dồn 60.784, 0 Install = 125,0% mốc CPI) | 0 hiển thị ngày 11/11, 0 Install cộng dồn | Chi dồn sang ad còn lại |
| P3 | M11 | Ad `Chó sofa` đang PAUSED (cộng dồn 81 Install, CPI 32.303 = 66,4% mốc): điều kiện bật lại | Nếu cần thêm Install khi CPI ngày > 63.209, bật lại ad này trước | CPI ≤ 48.622 |

**TikTok** (camp còn lại: cải thiện creative cùng ngân sách, bật/tắt)

| P | Camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | T8 `claude_4/11` | ĐỔI hook/chữ creative | CTR 1,351% (−34,6%), ipm −40,6%; cvr chỉ −9,1% nên lỗi nằm ở bước click | CTR ≥ 2,0% (mức ngày trước 2,066%) |
| P2 | T3 `claude_10/11_christmas` | THÊM 1–2 biến thể concept christmas | ipm 6,938, cvr 46,67%, CPI 34.547 là tốt nhất trong 4 camp 10/11 (n = 7); CPM 239.671 cao nên cần CTR để giảm CPI | CPI ≤ 37.190; n ≥ 10 |
| P2 | T2 `cuteanimal`, T1 `other`, T4 `timelapse` | ĐỔI creative nếu số ngày 12/11 chưa cải thiện | cvr 0,00% / 15,79% / 15,00% và ipm 0,000 / 1,143 / 1,780, thấp hơn T3 (6,938) | ipm ≥ 3,5 |
| P3 | T11 `huonglnq_26/10` | LÀM MỚI creative | CPM +18,7% và ipm −10,1% | CPM ≤ 180.000 |

**AppLovin** (chẩn đoán CPI = CPM ÷ ipm trước)

| P | Camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P2 | A2 | THÊM 1 biến thể playable/end-card | CPI 133,7% `last7`: CPM +17,3% và ipm −12,2% (cvr 3,03% so 3,60% `last7`, −15,8%) | cvr ≥ 3,6%; CPI ≤ 49.516 |
| P2 | A5, A6, A7 | THỬ định dạng/placement khác trước khi đổi creative | CPM cao (1,8–2,2×), ipm 9,524 / 0,000 / 13,889 chưa đọc được (72–105 hiển thị) | CPM ≤ 1.600.000 |
| P3 | A1, A3 | GIỮ creative | cvr 3,47% và 1,90% cao hơn ngày trước; ipm 31,646 và 17,442 | cvr ≥ 2,5% |

---

## 3. Tổng kết

1. **Ngày 11/11 xấu hơn ngày 10/11 về CPI chung:** chi 5.754.115 (+27,9%), 117 Install (−1,7%), CPI 49.181 (+30,1%).
2. **Theo network:** Meta CPI 64.319 (+14,3%), Install −26,7%; TikTok CPI 36.793 (+41,1%), 82 Install (−4,7%); AppLovin CPI 101.696 (−46,2%), 13 Install (+333,3%, n nhỏ).
3. **Vấn đề lớn nhất:** TikTok kéo CPI chung lên (4 camp mới 10/11 CPI 76.294; T8 131,0% và T11 137,4% `last7`) và Meta `anhdm_22/9` CPI +290,3% do cvr −73,5% (n = 3).
4. **Việc cần duyệt hôm nay:** giảm −20% TikTok T8, T11; tăng +20% TikTok T5, AppLovin A1, A3; giữ M11, M10 (không tăng ngân sách).
5. **Camp Claude (Meta):** 3 camp đang chạy đều dưới 3 Install, giữ và kiểm lại số ngày 12/11 (chi tiết mục 4).

---

## 4. Camp do Claude lên

Mốc baseline Meta 48.622 (n = 193); ngưỡng cố định: TẮT khi chi cộng dồn ≥ 2× ngân sách ngày mà 0 Install hoặc CPI cộng dồn > 63.209 (130% mốc; ad cần ≥ 3 Install); ĐỔI creative khi Tần suất > 2,5; XEM LẠI ngân sách/đối tượng khi chi < 50% hoặc > 125% ngân sách ngày; TĂNG +20% (làm tròn 10.000, tối đa 1.000.000) khi CPI cộng dồn ≤ 43.760 (90% mốc) VÀ chi ≥ 80% ngân sách ngày.

### (a) Bảng camp → ad set → ad

**Camp đang chạy (ACTIVE).** Ngân sách ngày của ad set 0 = camp chạy ngân sách cấp camp (CBO); ngân sách ngày từng ad ≈ ngân sách chia đều theo số ad trong ad set.

| Cấp | Tên | Trạng thái | Bắt đầu | Ngân sách ngày | Spend 11/11 | Install 11/11 | CPI 11/11 | Spend cộng dồn | Install cộng dồn | CPI cộng dồn (so mốc, n) |
|---|---|---|---|---|---|---|---|---|---|---|
| Camp | M1 `US_AA_ios_claude_11/11` | ACTIVE | 11/11 | 200.000 | 47.500 | 1 | 47.500 | 47.500 | 1 | 47.500 = 97,7% mốc (n = 1, chưa đủ mẫu) |
| Ad set | `Video` | ACTIVE | 11/11 | 100.000 | 21.320 | 0 | — | 21.320 | 0 | — (0 Install) |
| Ad | `2910_christmas-bear-fireplace` | ACTIVE | 11/11 | ≈16.667 | 14.330 | 0 | — | 14.330 | 0 | — |
| Ad | `0411_santa-christmas-fireplace` | ACTIVE | 11/11 | ≈16.667 | 5.687 | 0 | — | 5.687 | 0 | — |
| Ad | `0611_pig-tucking-bed` | ACTIVE | 11/11 | ≈16.667 | 1.197 | 0 | — | 1.197 | 0 | — |
| Ad | `0611_penguin-building-snowman` | ACTIVE | 11/11 | ≈16.667 | 106 | 0 | — | 106 | 0 | — |
| Ad | `0611_bunny-dog-stockings`, `0411_cat-love-yourself` | ACTIVE | 11/11 | ≈16.667 | 0 (0 hiển thị) | 0 | — | 0 | 0 | — |
| Ad set | `Timelapse` | ACTIVE | 11/11 | 100.000 | 26.180 | 1 | 26.180 | 26.180 | 1 | 26.180 = 53,8% mốc (n = 1) |
| Ad | `2110_bunny-bear-beanbag` | ACTIVE | 11/11 | ≈4.348 | 2.391 | 1 | 2.391 | 2.391 | 1 | 2.391 (n = 1, 6 hiển thị) |
| Ad | 13 ad còn lại có chi (`2110_christmas-bear-fireplace` 6.626, `0211_reindeer-sleigh-ride` 4.207, `2810_poodle-beach-nap` 3.682, `2110_bear-bunny-laptop` 2.659, `1410_christmas-living-room` 1.616, `2810_capybara-bento-box` 1.203, `0411_penguin-building-snowman` 1.165, `0411_pig-tucking-bed` 975, `0211_cat-love-yourself` 647, `1410_bunny-bear-sofa` 644, `2810_cat-sardine-can` 130, `2110_capybara-bento-box` 120, `0211_cat-shark-plush` 115) | ACTIVE | 11/11 | ≈4.348 | 23.789 (tổng 13 ad) | 0 | — | 23.789 | 0 | — |
| Ad | 9 ad 0 hiển thị (danh sách ở 2.1) | ACTIVE | 11/11 | ≈4.348 | 0 | 0 | — | 0 | 0 | — |
| Camp | M4 `US_AA_ios_claude_10/11_Otherstyles` | ACTIVE | 10/11 | 100.000 (CBO) | 140.310 | 1 | 140.310 | 195.619 | 1 | 195.619 = 402,3% mốc (n = 1, chưa đủ mẫu) |
| Ad set | `Video` | ACTIVE | 10/11 | 0 (CBO; ≈50.000 phần chia đều) | 129.841 | 1 | 129.841 | 182.960 | 1 | 182.960 = 376,3% mốc (n = 1) |
| Ad | `0411_fire-flame-tutorial` | ACTIVE | 10/11 | ≈16.667 | 112.568 | 1 | 112.568 | 141.185 | 1 | 141.185 = 290,4% mốc (n = 1; ad cần ≥ 3 Install) |
| Ad | `2810_girl-coloring-cat` | ACTIVE | 10/11 | ≈16.667 | 8.671 | 0 | — | 25.572 | 0 | — (1,5× ngân sách ad, chưa tới 2×) |
| Ad | `0411_girl-basket-plants` | ACTIVE | 10/11 | ≈16.667 | 8.602 | 0 | — | 16.203 | 0 | — |
| Ad set | `Timelapse` | ACTIVE | 10/11 | 0 (CBO; ≈50.000 phần chia đều) | 10.469 | 0 | — | 12.659 | 0 | — (0 Install) |
| Ad | `2110_pink-flower-creature` | ACTIVE | 10/11 | ≈16.667 | 4.437 | 0 | — | 5.533 | 0 | — |
| Ad | `2110_mushroom-dream` | ACTIVE | 10/11 | ≈16.667 | 3.153 | 0 | — | 3.448 | 0 | — |
| Ad | `0211_girl-basket-plants` | ACTIVE | 10/11 | ≈16.667 | 2.879 | 0 | — | 3.678 | 0 | — |
| Camp | M5 `US_AA_ios_claude_9/11` | ACTIVE | 09/11 | 100.000 (CBO) | 109.754 | 1 | 109.754 | 180.256 | 2 | 90.128 = 185,4% mốc (n = 2) |
| Ad set | `new hook test` | ACTIVE | 09/11 | 0 (CBO) | 109.754 | 1 | 109.754 | 180.256 | 2 | 90.128 = 185,4% mốc (n = 2) |
| Ad | `0911_reindeer-sleigh-ride` | ACTIVE | 09/11 | ≈33.333 | 69.098 | 1 | 69.098 | 97.057 | 1 | 97.057 = 199,6% mốc (n = 1) |
| Ad | `0911_bunny-dog-stockings` | ACTIVE | 09/11 | ≈33.333 | 20.942 | 0 | — | 29.633 | 0 | — |
| Ad | `0911_christmas-bear-fireplace` | ACTIVE | 09/11 | ≈33.333 | 19.714 | 0 | — | 53.566 | 1 | 53.566 = 110,2% mốc (n = 1) |

Ngày 11/11 Tần suất của cả ba camp từ 1,03 đến 1,17 (< 2,5).

**Camp đang PAUSED** (chỉ nêu điều kiện bật lại, không đề xuất tắt):

| Camp | Bắt đầu | Spend 11/11 | Install 11/11 | Spend cộng dồn | Install cộng dồn | CPI cộng dồn (so mốc, n) | Điều kiện bật lại |
|---|---|---|---|---|---|---|---|
| M2 `claude_10/11_Cuteanimal` | 10/11 | 86.279 | 0 | 142.827 | 0 | — (2,9× mốc CPI, 0 Install) | Có creative mới cho concept; chi dồn chưa đạt 2× ngân sách ngày 100.000 |
| M3 `claude_10/11_Christmas` | 10/11 | 97.138 | 0 | 150.749 | 0 | — (3,1× mốc CPI, 0 Install) | Có creative mới cho concept |
| M6 `claude_5/11` | 05/11 | 0 | 0 | 2.472.495 | 28 | 88.303 = 181,6% mốc (n = 28) | Có creative mới |
| M7 `claude_4/11` | 04/11 | 0 | 0 | 517.086 | 2 | 258.543 = 531,8% mốc (n = 2) | Có creative mới |
| M8 `claude_2/11` | 02/11 | 233.885 | 7 | 3.406.355 | 48 | 70.966 = 145,9% mốc (n = 48) | CPI ngày ≤ 43.760 liên tục ≥ 2 ngày kèm ≥ 10 Install |
| M9 `claude_27/10` | 27/10 | 0 | 0 | 338.588 | 2 | 169.294 = 348,2% mốc (n = 2) | Có creative mới |

### (b) Action tiếp theo (đề xuất chờ duyệt, chưa thực thi)

| # | Đối tượng | Hành động | Lý do (chỉ số + số đo + ngưỡng) | Kỳ vọng + điều kiện kiểm tra lại |
|---|---|---|---|---|
| 1 | M1 `US_AA_ios_claude_11/11` (camp, 2 ad set) | GIỮ ngân sách 200.000 (ad set 100.000 + 100.000), chưa tắt/tăng gì | Ngày 1: CPI cộng dồn 47.500 = 97,7% mốc 48.622 nhưng n = 1 Install, chưa đủ mẫu; chi 47.500 = 23,8% ngân sách ngày (< 50%) và 155 hiển thị | Kiểm lại số ngày 12/11: nếu chi vẫn < 50% ngân sách (< 100.000) thì XEM LẠI đối tượng/ngân sách; mục tiêu ≥ 3 Install cộng dồn |
| 2 | M1 › ad `2910_christmas-bear-fireplace` (14.330) và 4 ad lớn nhất của `Timelapse` | GIỮ | Cộng dồn ≤ 14.330, dưới ngưỡng TẮT (ad Video ≥ 33.333, ad Timelapse ≥ 8.696 mà 0 Install) | Kiểm lại số ngày 12/11 |
| 3 | M1 › 11 ad 0 hiển thị | GIỮ, theo dõi | 11 ad ngày đầu chưa phân phối (cờ P2); cộng dồn 0 chi, chưa phạm ngưỡng nào | Kiểm lại số ngày 12/11: ad vẫn 0 hiển thị thì TẮT bớt để chi dồn vào ad có hiển thị |
| 4 | M4 `US_AA_ios_claude_10/11_Otherstyles` (camp) | GIỮ ngân sách 100.000; XEM LẠI ngân sách/đối tượng | Chi 140.310 = 140,3% ngân sách ngày (> ngưỡng 125%); CPI cộng dồn 195.619 = 402,3% mốc nhưng n = 1 (chưa đủ mẫu) | Kiểm lại số ngày 12/11: nếu chi vẫn > 125.000 thì đặt lại ngân sách ngày; cần ≥ 3 Install mới xét TẮT theo CPI |
| 5 | M4 › ad `0411_fire-flame-tutorial` | GIỮ | Cộng dồn 141.185, 1 Install (CPI 290,4% mốc) nhưng ad cần ≥ 3 Install mới áp ngưỡng 130% | Kiểm lại số ngày 12/11: nếu cộng dồn 3 Install mà CPI > 63.209 thì TẮT |
| 6 | M4 › ad `2810_girl-coloring-cat` | GIỮ, kiểm lại số ngày 12/11 | Cộng dồn 25.572, 0 Install, bằng 1,5× ngân sách ad (≈16.667); ngưỡng TẮT 33.333 | Nếu cộng dồn ≥ 33.333 mà 0 Install thì TẮT |
| 7 | M5 `US_AA_ios_claude_9/11` (camp, ad set `new hook test`) | GIỮ ngân sách 100.000 | Ngày 3: CPI cộng dồn 90.128 = 185,4% mốc, n = 2 Install (chưa đủ mẫu); chi 109,8% ngân sách (trong 125%) | Kiểm lại số ngày 12/11: ≥ 3 Install cộng dồn và CPI > 63.209 thì TẮT ad set |
| 8 | M5 › ad `0911_bunny-dog-stockings` | GIỮ | Cộng dồn 29.633, 0 Install, dưới ngưỡng TẮT 66.667 (2× ≈33.333) | Nếu cộng dồn ≥ 66.667 mà 0 Install thì TẮT |
| 9 | M5 › ad `0911_reindeer-sleigh-ride` | GIỮ | Cộng dồn 97.057, 1 Install (199,6% mốc); n = 1, ad cần ≥ 3 Install | Kiểm lại số ngày 12/11 |
| 10 | M8 `claude_2/11`, M2, M3, M6, M7, M9 (PAUSED) | KHÔNG đề xuất hành động; chỉ điều kiện bật lại ở bảng trên | Đang PAUSED; số 11/11 của M8 (CPI 33.412 = 68,7% mốc, n = 7) làm bằng chứng cho điều kiện bật lại | Người duyệt quyết định bật lại M8 khi đạt điều kiện |

---

## Note

- **Nguồn:** Meta, TikTok, AppLovin, GA4 ngày 11/11/2026 đọc từ ba file kéo sẵn trong `…\Temp\meta_daily_report\` (không gọi lại API). Mốc baseline Meta = CPI gộp 14 ngày 29/10–11/11 của 2 camp không do Claude lên (M10, M11): 48.622, n = 193 Install; `median_cpi_vnd` 48.105 chỉ để tham khảo.
- **Tỷ giá AppLovin:** gốc USD, đã quy đổi 1 USD = 25.655,85 VND (nguồn open-er-api, ngày 12/11/2026), cùng một tỷ giá cho ngày báo cáo, ngày trước và 7 ngày; chi tiêu AppLovin trong báo cáo là số quy đổi. Ngày AppLovin theo UTC. TikTok gốc VND; Install TikTok = số tổng của network.
- **GA4:** chưa có số ngày 11/11, bảng chất lượng người dùng dùng 10/11 so 09/11. Cỡ cohort `d1_n` lặp lại giữa nhiều ngày (US · iOS 222 ở 09/11 và 10/11; 206 ở 08/11 và 11/11), cần đối chiếu lại với GA4 trước khi dùng làm kết luận. GA4 không tách theo network nên không gắn retention với CPI của từng network.
- **n nhỏ:** hầu hết camp dưới 10 Install/ngày; camp mới 10/11 và 11/11 chưa đủ mẫu; AppLovin 72–172 hiển thị/camp/ngày. Camp Meta PAUSED (M2, M3, M8) vẫn có chi trong ngày 11/11 và được tính vào tổng Meta.
- **Ngân sách:** dữ liệu TikTok và AppLovin không có ngân sách đặt; mức "chạm ngân sách" suy ra từ chi (TikTok 250.000 và 400.000 lặp lại), sàn AppLovin $10/ngày = 256.559 VND.
- Đề xuất chưa thực thi, chờ người duyệt. Báo cáo không chạy The Evil.
