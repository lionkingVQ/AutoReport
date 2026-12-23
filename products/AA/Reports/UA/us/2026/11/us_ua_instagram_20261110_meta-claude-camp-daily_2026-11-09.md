# [BÁO CÁO PAID ADS] — UA hằng ngày 3 network (Meta, TikTok, AppLovin), ngày 09/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** Claude (báo cáo UA hằng ngày tự động)
**Period so sánh:** 2026-11-09 so với ngày liền trước (2026-11-08) | YoY: không có
**Nguồn dữ liệu:** `C:\Users\admin\AppData\Local\Temp\meta_daily_report\camp_data_daily_2026-11-09.json` (Meta Ads, account `act_2284374015311688`) · `net_data_daily_2026-11-09.json` (TikTok Ads, AppLovin) · `quality_daily_2026-11-09.json` (GA4 chất lượng người dùng) — kéo sẵn, không gọi lại API
**Scope:** Mọi camp đang chạy của AA trên Meta, TikTok, AppLovin; iOS, thị trường US; tiền VND. **Meta:** 9 camp trong tài khoản — **5 camp Claude lên** (M1 `US_AA_ios_claude_9/11` ACTIVE, ngày 1; M2 `US_AA_ios_claude_5/11` ACTIVE, ngày 5; M3 `US_AA_ios_claude_4/11` PAUSED; M4 `US_AA_ios_claude_2/11` ACTIVE, ngày 8; M5 `US_AA_ios_claude_27/10` PAUSED) và **4 camp người khác lên** (M6 `huonglnq_26/10`, M7 `huonglnq_26/10_IGreel`, M8 `Test creative…huonglnq_15/10`, M9 `anhdm_22/9`, đang bật). **TikTok:** 6 camp ENABLE (T1–T6) + 2 camp DISABLE (T7, T8). **AppLovin:** 4 camp (A1–A4), 3 camp có chi. TikTok, AppLovin: nguồn không đánh dấu người lên camp; tên camp mang `huonglnq` hoặc `claude`, TikTok không thuộc nhóm Meta `_claude_` nên xếp vào nhóm "camp còn lại".

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** ngày 09/11 chi 5.693.692 VND (+7,2%), 141 Install (+6,0%), CPI chung 40.382 (+1,1%, gần như đi ngang). Meta CPI 72.768 (+3,6%), TikTok 23.925 (+2,2%), AppLovin 55.701 (−20,5%).
- **Nguyên nhân chính:** Meta chiếm 52,4% Spend nhưng 29,1% Install; camp Claude M2 (CTR −30,2%) và M4 (cvr −54,3%) kéo CPI Meta lên; TikTok CPM −24,8% bù ipm −26,4%.
- **Cần quyết:** tăng +20% TikTok T1, T2, T3 và AppLovin A2; tắt ad set `Top 3 CTR link`, `Top creative` (M2), `Day ver` và ad `2910_bear-beanbag-laptop-2` (M4); giữ M8, M9.
- **Rủi ro lớn nhất:** n nhỏ ở hầu hết camp (dưới 10 Install/ngày); GA4 chưa có số ngày 09/11; camp Meta M1 ngày 1 chưa có hiển thị.

Quy ước: Δ% = 09/11 so với 08/11. "chưa có kỳ so sánh" = ngày trước bằng 0 nên không tính được Δ%. n nhỏ = dưới 10 Install. Mọi số đều VND.

### Meta (7 camp có chi + 2 camp PAUSED)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% |
|---|---|---|---|---|---|---|---|
| M1 | `US_AA_ios_claude_9/11` (Claude, ACTIVE) | 0 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — |
| M2 | `US_AA_ios_claude_5/11` (Claude, ACTIVE) | 571.445 | +21,8% | 5 | −28,6% (7 → 5, n nhỏ) | 114.289 | +70,6% |
| M3 | `US_AA_ios_claude_4/11` (Claude, PAUSED) | 58.454 | −52,0% | 1 | 0% (1 → 1, n nhỏ) | 58.454 | −52,0% |
| M4 | `US_AA_ios_claude_2/11` (Claude, ACTIVE) | 556.302 | +26,4% | 6 | −14,3% (7 → 6, n nhỏ) | 92.717 | +47,4% |
| M5 | `US_AA_ios_claude_27/10` (Claude, PAUSED) | 0 | 0 → 0 | 0 | 0 → 0 | — | — |
| M6 | `US_AA_ios_huonglnq_26/10` | 452.962 | +9,1% | 4 | −20,0% (5 → 4, n nhỏ) | 113.240 | +36,4% |
| M7 | `US_AA_ios_huonglnq_26/10_IGreel` | 514.968 | +7,8% | 12 | +140,0% (5 → 12, n nhỏ) | 42.914 | −55,1% |
| M8 | `Test creative_AA_ios_huonglnq_15/10` | 325.421 | +1,1% | 2 | −60,0% (5 → 2, n nhỏ) | 162.710 | +152,7% |
| M9 | `US_AA_ios_anhdm_22/9` | 503.931 | +19,3% | 11 | +37,5% (8 → 11) | 45.812 | −13,2% |
| | **Tổng Meta** | **2.983.483** | **+11,8%** | **41** | **+7,9% (38 → 41)** | **72.768** | **+3,6% (70.223 → 72.768)** |

Ghi chú: M3 có chi 58.454 trong ngày dù trạng thái hiện tại là PAUSED. Tổng Meta gồm cả M3.

Cộng dồn từ lúc bắt đầu (mốc baseline Meta = CPI gộp 14 ngày **51.779**, n = 321 Install, 4 camp không do Claude lên M6–M9, cửa sổ 27/10–09/11):

| Mã | Bắt đầu | Spend cộng dồn | Install cộng dồn | CPI cộng dồn | CPI / mốc |
|---|---|---|---|---|---|
| M1 | 2026-11-09 | 0 | 0 | — | chưa có số (ngày 1) |
| M2 | 2026-11-05 | 2.179.497 | 26 | 83.827 | 162% (n=26) |
| M3 | 2026-11-04 | 517.086 | 2 | 258.543 | 499% (n=2, chưa đủ mẫu) |
| M4 | 2026-11-02 | 2.806.640 | 36 | 77.962 | 151% (n=36) |
| M5 | 2026-10-27 | 338.588 | 2 | 169.294 | 327% (n=2, chưa đủ mẫu) |
| M6 | 2026-10-26 | 3.149.832 | 60 | 52.497 | 101% (n=60) |
| M7 | 2026-10-26 | 3.163.184 | 65 | 48.664 | 94% (n=65) |
| M8 | 2026-10-15 | 7.716.103 | 188 | 41.043 | 79% (n=188) |
| M9 | 2026-09-22 | 31.133.801 | 794 | 39.211 | 76% (n=794) |

### TikTok (6 camp ENABLE + 2 camp DISABLE)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | `US_AA_ios_huonglnq_6/11` | 400.000 | 0% | 26 | +18,2% | 15.385 | −15,4% | 1.372.687 | 64 | 21.448 |
| T2 | `US_AA_ios_claude_4/11` | 500.986 | +0,0% | 26 | +8,3% | 19.269 | −7,7% | 2.402.095 | 94 | 25.554 |
| T3 | `US_AA_ios_huonglnq_3/11` (…6482) | 200.300 | −0,5% | 10 | 0% | 20.030 | −0,4% | 1.401.506 | 36 | 38.931 |
| T4 | `US_AA_ios_huonglnq_26/10` | 500.390 | −0,1% | 18 | +12,5% | 27.799 | −11,2% | 2.903.610 | 98 | 29.629 |
| T5 | `US_AA_ios_claude_9/11` | 189.917 | chưa có kỳ so sánh | 3 | chưa có kỳ so sánh | 63.306 | chưa có kỳ so sánh | 189.917 | 3 | 63.306 |
| T6 | `US_AA_ios_claude_9/11_colorpeek` | 24.180 | chưa có kỳ so sánh | 0 | chưa có kỳ so sánh | — | — | 24.180 | 0 | — |
| T7 | `US_AA_ios_huonglnq_21/10` (DISABLE) | 337.422 | −17,8% | 7 | −50,0% | 48.203 | +64,4% | 2.647.743 | 62 | 42.706 |
| T8 | `US_AA_ios_huonglnq_3/11` (…6113, DISABLE) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 588.225 | 7 | 84.032 |
| | **Tổng TikTok** | **2.153.195** | **+6,9%** | **90** | **+4,7% (86 → 90)** | **23.925** | **+2,2% (23.415 → 23.925)** | **11.529.963** | **364** | **31.676** |

### AppLovin (3 camp có chi, quy đổi VND)

| Mã | Camp | Spend | Δ% | Install | Δ% | CPI | Δ% | last7 Spend | last7 Install | last7 CPI |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | `US_AA_ios_huonglnq_19/10` (id c652…) | 177.928 | −24,6% | 3 | −25,0% (n nhỏ) | 59.224 | +0,4% | 1.416.532 | 26 | 54.374 |
| A2 | `US_AA_ios_huonglnq_19/10` (id 5898…) | 201.669 | +2,6% | 5 | +25,0% (n nhỏ) | 40.334 | −18,1% | 1.585.525 | 35 | 45.184 |
| A3 | `US_AA_ios_huonglnq_19/10` (id 1dad…) | 177.417 | −10,3% | 2 | +100,0% (1 → 2, n nhỏ) | 88.581 | −55,2% | 1.407.852 | 23 | 61.266 |
| A4 | `US_AA_ios_huonglnq_15/10` (id ff87…) | 0 | 0 → 0 | 0 | 0 → 0 | — | — | 0 | 0 | — |
| | **Tổng AppLovin** | **557.014** | **−11,6%** | **10** | **+11,1% (9 → 10)** | **55.701** | **−20,5% (70.031 → 55.701)** | **4.409.909** | **84** | **52.499** |

### Tổng 3 network (VND)

| Network | Spend | % Spend | Δ% Spend | Install | Δ% Install | CPI | Δ% CPI |
|---|---|---|---|---|---|---|---|
| Meta | 2.983.483 | 52,4% | +11,8% | 41 | +7,9% | 72.768 | +3,6% |
| TikTok | 2.153.195 | 37,8% | +6,9% | 90 | +4,7% | 23.925 | +2,2% |
| AppLovin | 557.014 | 9,8% | −11,6% | 10 | +11,1% | 55.701 | −20,5% |
| **Tổng 3 network** | **5.693.692** | **100%** | **+7,2% (5.312.457 → 5.693.692)** | **141** | **+6,0% (133 → 141)** | **40.382** | **+1,1% (39.942 → 40.382)** |

Tỷ trọng Install: Meta 29,1% (41/141), TikTok 63,8% (90/141), AppLovin 7,1% (10/141). Tổng TikTok + AppLovin (`total_vnd_ex_meta`): Spend 2.710.209, Install 100, CPI 27.102 (ngày trước 27.831, −2,6%); last7: 15.939.872, 448 Install, CPI 35.580.

---

## 2. Chi tiết

### 2.1 So sánh chỉ số với ngày liền trước

Ô dạng `ngày 09/11 (ngày 08/11; Δ%)`. cvr = cài/click (%), ipm = cài/1.000 hiển thị.

#### Meta

**Cấp camp**

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| M2 claude_5/11 | 571.445 (469.058; +21,8%) | 2.673 (2.289; +16,8%) | 213.784 (204.918; +4,3%) | 0,823 (1,180; −30,2%) | 22 (27; −18,5%) | 22,73 (25,93; −12,3%) | 1,871 (3,058; −38,8%) | 5 (7; −28,6%) | 114.289 (67.008; +70,6%) | 1,165 (1,134; +2,7%) |
| M3 claude_4/11 (PAUSED) | 58.454 (121.869; −52,0%) | 195 (387; −49,6%) | 299.764 (314.907; −4,8%) | 1,538 (1,034; +48,8%) | 3 (4; −25,0%) | 33,33 (25,00; +33,3%) | 5,128 (2,584; +98,5%) | 1 (1; 0%) | 58.454 (121.869; −52,0%) | 1,147 (1,145; +0,2%) |
| M4 claude_2/11 | 556.302 (440.196; +26,4%) | 2.749 (2.058; +33,6%) | 202.365 (213.895; −5,4%) | 1,091 (0,777; +40,4%) | 30 (16; +87,5%) | 20,00 (43,75; −54,3%) | 2,183 (3,401; −35,8%) | 6 (7; −14,3%) | 92.717 (62.885; +47,4%) | 1,154 (1,167; −1,1%) |
| M6 huonglnq_26/10 | 452.962 (415.248; +9,1%) | 2.573 (2.342; +9,9%) | 176.044 (177.305; −0,7%) | 0,777 (1,409; −44,8%) | 20 (33; −39,4%) | 20,00 (15,15; +32,0%) | 1,555 (2,135; −27,2%) | 4 (5; −20,0%) | 113.240 (83.050; +36,4%) | 1,088 (1,085; +0,3%) |
| M7 …_IGreel | 514.968 (477.712; +7,8%) | 2.241 (2.065; +8,5%) | 229.794 (231.338; −0,7%) | 1,874 (1,259; +48,9%) | 42 (26; +61,5%) | 28,57 (19,23; +48,6%) | 5,355 (2,421; +121,2%) | 12 (5; +140,0%) | 42.914 (95.542; −55,1%) | 1,128 (1,101; +2,4%) |
| M8 Test creative 15/10 | 325.421 (321.980; +1,1%) | 1.722 (1.791; −3,9%) | 188.979 (179.777; +5,1%) | 1,858 (1,731; +7,4%) | 32 (31; +3,2%) | 6,25 (16,13; −61,3%) | 1,161 (2,792; −58,4%) | 2 (5; −60,0%) | 162.710 (64.396; +152,7%) | 1,032 (1,072; −3,7%) |
| M9 anhdm_22/9 | 503.931 (422.408; +19,3%) | 3.089 (2.512; +23,0%) | 163.137 (168.156; −3,0%) | 1,586 (1,712; −7,3%) | 49 (43; +14,0%) | 22,45 (18,60; +20,7%) | 3,561 (3,185; +11,8%) | 11 (8; +37,5%) | 45.812 (52.801; −13,2%) | 1,073 (1,052; +2,0%) |
| **Tổng Meta** | 2.983.483 (2.668.471; +11,8%) | 15.242 (13.444; +13,4%) | 195.745 (198.495; −1,4%) | 1,299 (1,339; −3,0%) | 198 (180; +10,0%) | 20,71 (21,11; −1,9%) | 2,690 (2,827; −4,8%) | 41 (38; +7,9%) | 72.768 (70.223; +3,6%) | — |

M1 `claude_9/11`: Spend 0, 0 hiển thị (ngày 1, chưa có kỳ so sánh). M5 `claude_27/10` (PAUSED): 0 ở cả hai ngày.

**Cấp ad set** (chỉ ad set đang có chi trong ngày)

| Ad set (camp) | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI | Tần suất |
|---|---|---|---|---|---|---|---|---|---|---|
| Top 3 CTR link 7 ngày (M2) | 358.338 (293.210; +22,2%) | 1.781 (1.414; +26,0%) | 201.200 (207.362; −3,0%) | 0,955 (1,202; −20,6%) | 17 (17; 0%) | 17,65 (29,41; −40,0%) | 1,684 (3,536; −52,4%) | 3 (5; −40,0%) | 119.446 (58.642; +103,7%) | 1,115 (1,076; +3,6%) |
| Top creative (M2) | 213.107 (175.848; +21,2%) | 892 (875; +1,9%) | 238.909 (200.969; +18,9%) | 0,561 (1,143; −51,0%) | 5 (10; −50,0%) | 40,00 (20,00; +100,0%) | 2,242 (2,286; −1,9%) | 2 (2; 0%) | 106.554 (87.924; +21,2%) | 1,093 (1,068; +2,3%) |
| Color peek (M3, PAUSED) | 58.454 (121.869; −52,0%) | 195 (387; −49,6%) | 299.764 (314.907; −4,8%) | 1,538 (1,034; +48,8%) | 3 (4; −25,0%) | 33,33 (25,00; +33,3%) | 5,128 (2,584; +98,5%) | 1 (1; 0%) | 58.454 (121.869; −52,0%) | 1,147 (1,145; +0,2%) |
| Day ver (M4) | 158.480 (156.104; +1,5%) | 617 (637; −3,1%) | 256.856 (245.061; +4,8%) | 0,324 (0,471; −31,2%) | 2 (3; −33,3%) | 0 (0) | 0 (0) | 0 (0) | — | 1,134 (1,127; +0,6%) |
| Night ver (M4) | 397.822 (284.092; +40,0%) | 2.132 (1.421; +50,0%) | 186.596 (199.924; −6,7%) | 1,313 (0,915; +43,5%) | 28 (13; +115,4%) | 21,43 (53,85; −60,2%) | 2,814 (4,926; −42,9%) | 6 (7; −14,3%) | 66.304 (40.585; +63,4%) | 1,126 (1,118; +0,7%) |

M6 (`Cute animal_ Day ver`), M7 (`IG Reel`), M8 (`Naomii`, đang chạy; 4 ad set còn lại PAUSED, 0 chi), M9 (`Naomii`) mỗi camp chỉ có 1 ad set đang chi, số trùng cấp camp ở bảng trên.

**Cấp ad** (ad có Spend ≥ 20.000 ở ngày 09/11 hoặc 08/11; ad chi nhỏ hơn ở cả hai ngày lược)

| Camp · Ad | Spend | Install | CPI | CTR % | thruplay |
|---|---|---|---|---|---|
| M2 · Brush | 333.754 (270.059; +23,6%) | 3 (4) | 111.251 (67.515; +64,8%) | 0,778 (1,116) | 49 (53) |
| M2 · Chó sofa | 137.023 (168.557; −18,7%) | 1 (2) | 137.023 (84.278; +62,6%) | 0,329 (1,190) | 42 (63) |
| M2 · Croissant | 43.008 (3.682; +1.068%) | 0 (0) | — | 0 (0) | 3 (1) |
| M2 · Thỏ xem phim | 33.076 (3.609; +816%) | 1 (0) | 33.076 (—) | 2,158 (0) | 9 (0) |
| M2 · Mèo đêm | 24.317 (23.151; +5,0%) | 0 (1) | — (23.151) | 3,704 (2,857) | 0 (0) |
| M3 · 0411_reindeer-sleigh-ride | 46.720 (111.125; −58,0%) | 1 (0) | 46.720 (—) | 1,840 (0,836) | 5 (13) |
| M4 · 2910_bear-beanbag-laptop-2 | 232.640 (215.691; +7,9%) | 3 (4) | 77.547 (53.923; +43,8%) | 1,172 (0,807) | 51 (57) |
| M4 · 2910_santa-christmas-fireplace-2 | 143.959 (48.085; +199,4%) | 2 (3) | 71.980 (16.028; +349,1%) | 1,465 (1,990) | 21 (7) |
| M4 · 0211_red-hood-wolf | 104.778 (97.095; +7,9%) | 0 (0) | — | 0,243 (0,549) | 11 (8) |
| M4 · 1510_cat-sardine-can-2 | 23.223 (28.400; −18,2%) | 0 (0) | — | 0 (0) | 0 (3) |
| M6 · Thỏ gấu_Brush | 450.186 (412.186; +9,2%) | 4 (5) | 112.546 (82.437; +36,5%) | 0,779 (1,414) | 82 (75) |
| M7 · Brush | 497.001 (388.387; +28,0%) | 12 (5) | 41.417 (77.677; −46,7%) | 1,889 (1,134) | 203 (179) |
| M7 · Dots pattern | 10.211 (58.686; −82,6%) | 0 (0) | — | 0 (1,493) | 5 (2) |
| M8 · Thỏ xem phim | 222.235 (225.741; −1,6%) | 2 (3) | 111.118 (75.247; +47,7%) | 1,895 (1,552) | 85 (87) |
| M8 · Chó 2 | 85.783 (88.610; −3,2%) | 0 (2) | — (44.305) | 1,843 (2,402) | 31 (29) |
| M9 · Thỏ xem phim | 490.102 (411.791; +19,0%) | 11 (8) | 44.555 (51.474; −13,4%) | 1,492 (1,743) | 205 (173) |

#### TikTok

Nguồn TikTok không kèm ad set/ad nên chỉ có cấp camp. Tần suất không có trong nguồn.

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| T1 huonglnq_6/11 | 400.000 (400.000; 0%) | 3.153 (3.120; +1,1%) | 126.863 (128.205; −1,0%) | 1,395 (1,667; −16,3%) | 44 (52; −15,4%) | 59,09 (42,31; +39,7%) | 8,246 (7,051; +16,9%) | 26 (22; +18,2%) | 15.385 (18.182; −15,4%) |
| T2 claude_4/11 | 500.986 (500.858; +0,0%) | 1.560 (956; +63,2%) | 321.145 (523.910; −38,7%) | 3,205 (3,975; −19,4%) | 50 (38; +31,6%) | 52,00 (63,16; −17,7%) | 16,667 (25,105; −33,6%) | 26 (24; +8,3%) | 19.269 (20.869; −7,7%) |
| T3 huonglnq_3/11 (…6482) | 200.300 (201.206; −0,5%) | 423 (527; −19,7%) | 473.522 (381.795; +24,0%) | 4,019 (3,226; +24,6%) | 17 (17; 0%) | 58,82 (58,82; 0%) | 23,641 (18,975; +24,6%) | 10 (10; 0%) | 20.030 (20.121; −0,4%) |
| T4 huonglnq_26/10 | 500.390 (501.059; −0,1%) | 3.409 (2.375; +43,5%) | 146.785 (210.972; −30,4%) | 1,232 (1,432; −14,0%) | 42 (34; +23,5%) | 42,86 (47,06; −8,9%) | 5,280 (6,737; −21,6%) | 18 (16; +12,5%) | 27.799 (31.316; −11,2%) |
| T5 claude_9/11 | 189.917 (chưa có kỳ so sánh) | 1.527 | 124.373 | 0,786 | 12 | 25,00 | 1,965 | 3 | 63.306 |
| T6 claude_9/11_colorpeek | 24.180 (chưa có kỳ so sánh) | 144 | 167.917 | 2,083 | 3 | 0 | 0 | 0 | — |
| T7 huonglnq_21/10 (DISABLE) | 337.422 (410.584; −17,8%) | 1.173 (1.031; +13,8%) | 287.657 (398.239; −27,8%) | 1,364 (2,328; −41,4%) | 16 (24; −33,3%) | 43,75 (58,33; −25,0%) | 5,968 (13,579; −56,1%) | 7 (14; −50,0%) | 48.203 (29.327; +64,4%) |
| **Tổng TikTok** | 2.153.195 (2.013.707; +6,9%) | 11.389 (8.009; +42,2%) | 189.057 (251.430; −24,8%) | 1,616 (2,060; −21,6%) | 184 (165; +11,5%) | 48,91 (52,12; −6,2%) | 7,902 (10,738; −26,4%) | 90 (86; +4,7%) | 23.925 (23.415; +2,2%) |

T8 (…6113, DISABLE): 0 ở cả hai ngày.

#### AppLovin

Nguồn AppLovin không kèm ad set/ad nên chỉ có cấp camp. Chi tiêu là số quy đổi từ USD.

| Camp | Spend | Hiển thị | CPM | CTR % | Clicks | cvr % | ipm | Install | CPI |
|---|---|---|---|---|---|---|---|---|---|
| A1 (c652…) | 177.928 (235.876; −24,6%) | 97 (107; −9,3%) | 1.835.441 (2.204.827; −16,8%) | 86,60 (84,11; +3,0%) | 84 (90; −6,7%) | 3,57 (4,44; −19,6%) | 30,93 (37,38; −17,3%) | 3 (4; −25,0%) | 59.224 (58.969; +0,4%) |
| A2 (5898…) | 201.669 (196.563; +2,6%) | 152 (117; +29,9%) | 1.326.419 (1.680.998; −21,1%) | 88,16 (84,62; +4,2%) | 134 (99; +35,4%) | 3,73 (4,04; −7,7%) | 32,90 (34,19; −3,8%) | 5 (4; +25,0%) | 40.334 (49.268; −18,1%) |
| A3 (1dad…) | 177.417 (197.840; −10,3%) | 122 (130; −6,2%) | 1.453.291 (1.522.471; −4,5%) | 87,71 (89,23; −1,7%) | 107 (116; −7,8%) | 1,87 (0,86; +117,4%) | 16,39 (7,69; +113,1%) | 2 (1; +100,0%) | 88.581 (197.840; −55,2%) |
| **Tổng AppLovin** | 557.014 (630.279; −11,6%) | 371 (354; +4,8%) | 1.501.380 (1.780.449; −15,7%) | 87,60 (86,16; +1,7%) | 325 (305; +6,6%) | 3,08 (2,95; +4,3%) | 26,95 (25,42; +6,0%) | 10 (9; +11,1%) | 55.701 (70.031; −20,5%) |

A4 (ff87…): 0 ở cả hai ngày và 0 trong 7 ngày (`last7`).

#### Chất lượng người dùng (GA4)

GA4 chưa có số ngày 2026-11-09 (`active_users` = 0, các chỉ số bỏ trống; D1 và D3 hiện 0 là giá trị trống, không phải 0 thật). Bảng dùng ngày mới nhất có số: **08/11 so với 07/11**. Δ% là thay đổi tương đối.

| Chỉ số | US · iOS 09/11 | US · iOS 08/11 | US · iOS 07/11 | Δ% 08/11 vs 07/11 | Toàn app 09/11 | Toàn app 08/11 | Toàn app 07/11 | Δ% 08/11 vs 07/11 |
|---|---|---|---|---|---|---|---|---|
| Retention D1 (%) | chưa có số | 16,10 (n=205) | 20,28 (n=143) | −20,6% | chưa có số | 16,29 (n=571) | 16,99 (n=459) | −4,2% |
| Retention D3 (%) | chưa có số | 5,03 (n=179) | 7,04 (n=142) | −28,6% | chưa có số | 6,02 (n=399) | 8,35 (n=395) | −28,0% |
| Event/user | chưa có số | 427,75 | 393,79 | +8,6% | chưa có số | 309,68 | 294,35 | +5,2% |
| Session/user | chưa có số | 1,270 | 1,279 | −0,8% | chưa có số | 1,002 | 1,006 | −0,4% |
| Phút/user | chưa có số | 16,61 | 15,40 | +7,9% | chưa có số | 10,76 | 10,46 | +2,9% |
| Phút/session | chưa có số | 13,08 | 12,04 | +8,7% | chưa có số | 10,74 | 10,40 | +3,2% |

Cỡ cohort D1 và D3 đều ≥ 100 ở cả hai ngày nên đọc được xu hướng, nhưng chỉ ở mức xu hướng vì cohort US · iOS còn nhỏ (n=142–205). Cohort ngày 09/11 (D1 n=222 US · iOS, D3 n=143) chưa có tỷ lệ.

### 2.2 Vấn đề

**Chung cuộc:** CPI 3 network 40.382 (+1,1% so 39.942), Spend +7,2%, Install +6,0%. **TikTok giữ chung cuộc** (90/141 Install = 63,8%, CPI 23.925 thấp hơn CPI tổng 40.382 là 40,8%). **Meta kéo CPI chung lên**: 52,4% Spend nhưng 29,1% Install, CPI 72.768 (+3,6%). **AppLovin kéo xuống nhẹ**: CPI 55.701 (−20,5%), Spend chỉ 9,8%.

**P1 — Meta: CPI 72.768, bằng 140,5% mốc baseline 51.779 (n=321 Install; CPI +3,6% so ngày trước).** Tách CPI = CPM ÷ ipm: CPM 195.745 (−1,4%), ipm 2,690 (−4,8%); ipm giảm do CTR 1,299% (−3,0%) và cvr 20,71% (−1,9%). Biến động nằm ở chuyển đổi, không phải giá hiển thị. Theo camp:
- M2 `claude_5/11`: CPI 114.289 (+70,6%) — CPM +4,3%, ipm −38,8% (CTR −30,2%, cvr −12,3%). Kéo bởi CTR. Ad set Top 3 CTR link CPI 119.446 (+103,7%, 3 Install, cvr 17,65%); ad `Brush` 333.754 Spend (58,4% Spend camp) ra 3 Install, CPI 111.251; ad `Chó sofa` CPI 137.023, CTR 0,329% (1,190% ngày trước).
- M4 `claude_2/11`: CPI 92.717 (+47,4%) — CPM −5,4% (có lợi), ipm −35,8% (CTR +40,4%, cvr −54,3%). Kéo bởi cvr. Ad set `Day ver` 158.480 Spend, 0 Install hai ngày liền; `Night ver` CPI 66.304 (+63,4%), Spend 132,6% ngân sách ngày (397.822/300.000).
- M8 `Test creative 15/10`: CPI 162.710 (+152,7%, 2 Install, n nhỏ) — CPM +5,1%, ipm −58,4% (CTR +7,4%, cvr −61,3%). Kéo bởi cvr; ad `Thỏ xem phim` 222.235 Spend, 2 Install, cvr 8,70%; ad `Chó 2` 85.783 Spend, 0 Install (ngày trước 2).
- M6 `huonglnq_26/10`: CPI 113.240 (+36,4%) — CPM −0,7%, ipm −27,2% (CTR −44,8%, cvr +32,0%). Kéo bởi CTR; ad `Thỏ gấu_Brush` chiếm 99,4% Spend camp (450.186/452.962).
- Phần giữ CPI: M7 `IGreel` CPI 42.914 (−55,1%, ipm +121,2%, ad `Brush` 12 Install, CPI 41.417) và M9 `anhdm_22/9` CPI 45.812 (−13,2%, ad `Thỏ xem phim` 11 Install, CPI 44.555) — hai camp này tạo 23/41 Install (56,1%).
- Camp Claude ngày 09/11 (M2, M3, M4): Spend 1.186.201, 12 Install, CPI 98.850 (190,9% mốc); 4 camp người khác lên: Spend 1.797.282, 29 Install, CPI 61.975 (119,7% mốc). Hai nhóm không cùng tuổi camp (Claude ngày 1–8, nhóm kia từ 22/9–26/10) nên chênh lệch chỉ để tham chiếu, chưa kết luận nguyên nhân.

**P1 — Cờ Meta (kiểm lại từng cờ):**

| Cờ | Kiểm | Kết quả |
|---|---|---|
| CPI cộng dồn > mốc: M2 83.827 (162%), M4 77.962 (151%), M5 169.294 (327%), M3 258.543 (499%) | tính lại từ `lifetime` | Đúng. M2 n=26, M4 n=36 đủ để áp ngưỡng; M3 n=2, M5 n=2 chưa đủ mẫu |
| CPI cộng dồn ad set: Top 3 CTR 76.370 (147%, n=17), Top creative 97.911 (189%, n=9), Day ver 111.163 (215%, n=10) | đối chiếu `lifetime` ad set | Đúng; cả ba vượt ngưỡng 130% (67.313) |
| CPI cộng dồn ad set Night ver 125.492 (242%, n=2) | đối chiếu `lifetime` | Cờ thuộc ad set Night ver của camp M5 (trạng thái PAUSED). Ad set Night ver của M4 là 65.193 (126%, n=26), trong ngưỡng 130% |
| Chi < ngân sách M1 (0/100.000) | ngày 1, 3 ad 0 hiển thị | Đúng; ngày 1 chưa đủ mẫu, Meta chưa ghi hiển thị cho camp này (xem P2 bên dưới) |
| Chi vượt ngân sách: M7 514.968/400.000 (128,7%), M9 503.931/400.000 (126,0%) | tính lại | Đúng. Ở M7 ad `Brush` +108.614 Spend trong khi `Dots pattern` −48.475 và `5 brushes` −10.065: Spend dồn sang 1 ad |
| 0 hiển thị trong ngày: 3 ad M1; `Cá mèo_Before After`, `Cá mèo`, `Winter Camping` (M6, M7); `Pink house 2`, `Gấu xanh` (M8, M9); `Thỏ ngủ` (M9) | đối chiếu `day.impressions` | Đúng. Ở các camp cũ, ad còn lại chiếm gần hết Spend (vd M6 ad `Thỏ gấu_Brush` 99,4%); lifetime của các ad 0 hiển thị ≤ 38.841 Spend |
| Ad chi ≥ 2× phần ngân sách chia đều mà 0 Install: `1510_cat-sardine-can-2` (193.835), `1910_bunny-bear-sofa-2` (62.287) ở M4 `Day ver` | tính lại: ngân sách 150.000 chia 7 ad = 21.429/ad, ngưỡng 42.857 | Đúng cả hai |
| CPI tốt hơn mốc, đủ điều kiện xét tăng: M8 41.043 (79%), M9 39.211 (76%) | đối chiếu thêm CPI 14 ngày trong baseline | Đúng theo `lifetime`; CPI 14 ngày (27/10–09/11) của M8 là 53.425 (103%) và M9 52.644 (102%), tức xu hướng gần đây không còn ≤ 90% mốc |

**P2 — M1 `claude_9/11` (Meta): 0 hiển thị, 0 Spend ở ngày 1** dù camp ACTIVE, 3 ad ACTIVE, `issues` không có lỗi, ngân sách 100.000/ngày. Cùng ngày, camp cùng tên trên TikTok (T5) chi 189.917 và có 3 Install. Dữ liệu Meta chưa ghi nhận phân phối; chưa đủ căn cứ kết luận chất lượng creative.

**P2 — TikTok: CPI 23.925 (+2,2%).** CPI = CPM ÷ ipm: CPM 189.057 (−24,8%), ipm 7,902 (−26,4%); ipm giảm do CTR 1,616% (−21,6%) và cvr 48,91% (−6,2%). Hai yếu tố gần triệt tiêu nhau nên CPI đi ngang. So với `last7` của chính camp: T1 CPI 15.385 = 71,7% last7 (21.448, n=64), T2 19.269 = 75,4% (25.554, n=94), T3 20.030 = 51,5% (38.931, n=36), T4 27.799 = 93,8% (29.629, n=98). Camp xấu nhất là T7 `huonglnq_21/10`: CPI 48.203 (+64,4%), 112,9% last7 (42.706, n=62), cvr 43,75% (−25,0%), ipm −56,1%; camp có trạng thái DISABLE tại thời điểm kéo dữ liệu, chi 337.422 trong ngày. T5, T6 ngày 1 (3 và 0 Install) chưa đủ mẫu.

**P2 — AppLovin: CPI 55.701 (−20,5%).** CPI = CPM ÷ ipm: CPM 1.501.380 (−15,7%), ipm 26,95 (+6,0%) — CPI giảm chủ yếu nhờ giá hiển thị. A3 (1dad…) CPI 88.581 = 144,6% last7 (61.266, n=23): ipm 16,39 so với last7 22,07 (−25,7%), cvr 1,87% so với 2,49%, CPM 1.453.291 so với 1.350.925 (+7,6%) nên yếu tố kéo là chuyển đổi (cvr). A1 (c652…) CPI 59.224 = 108,9% last7 (54.374, n=26): CPM 1.835.441 so với 1.260.302 (+45,6%) nên yếu tố kéo là giá hiển thị; ipm 30,93 tốt hơn last7 23,13 (+33,7%). A2 (5898…) CPI 40.334 = 89,3% last7 (45.184, n=35). Doanh thu AppLovin ghi nhận 7 ngày (`sales_vnd_7d`): 25.528 (A1), 153.166 (A2), 25.528 (A3), 0 (A4) — chỉ để tham khảo.

**P3 — Chi vượt ngân sách ngày** ở M7 (+28,7%) và M9 (+26,0%), vượt ngưỡng 125% nhẹ; Spend dồn vào 1 ad mỗi camp (M7 `Brush`; M9 `Thỏ xem phim` chiếm 97,3% Spend camp = 490.102/503.931).

### 2.3 Đề xuất hướng tối ưu tiếp theo

**Trạng thái camp (theo trường `status` và chi 3 ngày gần nhất; chỉ chạy camp US, mọi camp ngoài US đã dừng):**

| Network | Đang chạy (ENABLE/ACTIVE, có chi) | Đã tắt / PAUSED |
|---|---|---|
| Meta | M2 `claude_5/11`, M4 `claude_2/11`, M6, M7, M8, M9 (có chi); M1 `claude_9/11` ACTIVE ngày 1, 0 chi | M3 `claude_4/11` PAUSED (có chi 58.454 trong ngày), M5 `claude_27/10` PAUSED |
| TikTok | T1, T2, T3, T4, T5, T6 (ENABLE) | T7 `huonglnq_21/10` DISABLE (chi 337.422 ngày 09/11), T8 `huonglnq_3/11` (…6113) DISABLE |
| AppLovin | A1, A2, A3 (chi trong 3 ngày; nguồn không có trạng thái) | A4 (ff87…) không chi trong 7 ngày; nguồn không có trạng thái |

Đề xuất KHÔNG tự thực thi, chờ người duyệt.

#### (a) Campaign

| Ưu tiên | Network · Camp | Đề xuất | Lý do (1 câu) | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | TikTok · T1 `huonglnq_6/11` | Tăng ngân sách +20% so với mức chi/ngày gần nhất (400.000 → 480.000) | CPI ngày 15.385 = 71,7% last7 (21.448, n=64) và chi đủ mức 400.000/ngày | CPI giữ ≤ 21.448 (last7), Install tăng khoảng +20% (26 → ~31) |
| P2 | TikTok · T2 `claude_4/11` | Tăng +20% so với mức chi/ngày gần nhất (500.986 → khoảng 601.000) | CPI ngày 19.269 = 75,4% last7 (25.554, n=94) | CPI ≤ 25.554, Install ~31/ngày |
| P2 | TikTok · T3 `huonglnq_3/11` (…6482) | Tăng +20% so với mức chi/ngày gần nhất (200.300 → khoảng 240.000) | CPI ngày 20.030 = 51,5% last7 (38.931, n=36); CPM 473.522 cao nên kiểm lại sau 2 ngày | CPI ≤ 38.931 |
| P3 | TikTok · T4 `huonglnq_26/10` | Giữ ngân sách | CPI ngày 27.799 = 93,8% last7 (29.629, n=98), chưa ≤ 90% để tăng | CPI ≤ 29.629 |
| P3 | TikTok · T5, T6 `claude_9/11`, `claude_9/11_colorpeek` | Giữ, kiểm lại 11/11 | Ngày 1, last7 chỉ 3 và 0 Install (chưa đủ mẫu, ngưỡng ≥ 10) | Đủ ≥ 10 Install để áp ngưỡng |
| P3 | TikTok · T7 `huonglnq_21/10` (DISABLE) | Điều kiện bật lại: có creative mới và CPI ngày ≤ 90% last7 (≤ 38.435) | CPI ngày 48.203 = 112,9% last7 (42.706, n=62) | CPI ≤ 38.435 |
| P2 | Meta · M9 `anhdm_22/9` (nhóm `_anhdm_`: chỉ ngân sách, bật/tắt) | Giữ ngân sách 400.000; kiểm lại 12/11 | CPI cộng dồn 39.211 (76% mốc) đủ điều kiện xét tăng +20% (→ 480.000, trần 1.000.000), nhưng CPI 14 ngày 52.644 = 102% mốc (n=113) | CPI ngày ≤ 51.779 |
| P3 | Meta · M8 `Test creative 15/10` | Giữ ngân sách 300.000, chưa tăng; kiểm lại 12/11 | CPI cộng dồn 41.043 (79% mốc, n=188) đủ điều kiện, nhưng 2 ngày gần nhất 647.401 Spend / 7 Install = CPI 92.486 (179% mốc, n nhỏ) và CPI 14 ngày 53.425 | CPI ngày ≤ 67.313 (130% mốc) |
| P3 | Meta · M7 `IGreel` | Giữ ngân sách 400.000 | CPI cộng dồn 48.664 = 94% mốc, chưa ≤ 90% để tăng; Spend ngày 128,7% ngân sách | CPI ≤ 51.779 |
| P2 | Meta · M6 `huonglnq_26/10` | Giữ ngân sách 400.000; theo dõi | CPI cộng dồn 52.497 = 101% mốc (n=60), CPI ngày 113.240 (+36,4%) do CTR −44,8% | CPI ngày ≤ 67.313 |
| P2 | AppLovin · A2 (5898…) | Tăng ngân sách +20% | CPI ngày 40.334 = 89,3% last7 (45.184, n=35 ≥ 10); `sales_vnd_7d` 153.166 chỉ để tham khảo | CPI ≤ 45.184 |
| P3 | AppLovin · A1 (c652…) | Giữ ngân sách; thử đổi định dạng/placement/đối tượng/bid | CPI ngày 59.224 = 108,9% last7; yếu tố kéo là CPM 1.835.441 (+45,6% so last7) | CPM ≤ 1.500.000, CPI ≤ 54.374 |
| P2 | AppLovin · A3 (1dad…) | Giữ ngân sách (chi/ngày 177.417 ≈ $6,95, dưới $10 = 255.277, không đề xuất giảm); xử lý ở creative | CPI ngày 88.581 = 144,6% last7 (n=23) | CPI ≤ 61.266 |
| — | AppLovin · A4 (ff87…) | Không đề xuất (không chi 7 ngày, nguồn không có trạng thái) | — | — |

Meta M2, M4 (camp Claude): xem mục 4.

#### (b) Creative asset

| Ưu tiên | Network · Camp | Đề xuất | Lý do | Metric kỳ vọng |
|---|---|---|---|---|
| P1 | AppLovin · A3 (1dad…) | Đổi hook/endcard để tăng cvr, thêm concept từ camp A2 | cvr 1,87% so last7 2,49% (−24,9%), ipm 16,39 so last7 22,07 | cvr ≥ 2,5%, ipm ≥ 22 |
| P2 | AppLovin · A1 (c652…) | Thử định dạng/placement khác để hạ CPM | CPM ngày 1.835.441 so last7 1.260.302 (+45,6%) trong khi ipm tốt (30,93) | CPM −20% |
| P2 | Meta · M6 `huonglnq_26/10` | Thêm 1–2 concept mới cho ad set `Cute animal_ Day ver`, đổi hook `Thỏ gấu_Brush` | Ad này chiếm 99,4% Spend, CTR 0,779% (−44,8%), CPI 112.546 (+36,5%) | CTR ≥ 1,2%, CPI ≤ 67.313 |
| P2 | Meta · M8 `Test creative 15/10` | Thay hoặc thêm concept cho `Thỏ xem phim` và `Chó 2` | `Thỏ xem phim` cvr 8,70% (2 Install/222.235 Spend); `Chó 2` 0 Install/85.783 | cvr ≥ 16% |
| P3 | Meta · M7 `IGreel` | Giữ `Brush` (CPI 41.417, 12 Install); thêm biến thể từ concept này | CTR 1,889% (+66,6% so 1,134%), cvr 29,27% | Giữ CPI ≤ 51.779 |
| P3 | TikTok · T4 `huonglnq_26/10` | Thêm biến thể creative | CTR 1,232% (−14,0%), ipm 5,28 thấp hơn T1 (8,25) và T2 (16,67) | ipm ≥ 8 |
| — | Meta · M9 `anhdm_22/9` | Không đề xuất creative (nhóm `_anhdm_`: chỉ ngân sách, bật/tắt) | — | — |

TikTok: nguồn không kèm ad nên đề xuất creative theo camp.

---

## 3. Tổng kết

- **Tốt hơn:** CPI 3 network 40.382 (+1,1%, gần như đi ngang), 141 Install (+6,0%); AppLovin CPI −20,5% nhờ CPM −15,7%; TikTok giữ 63,8% Install với CPI 23.925.
- **Xấu hơn:** Meta CPI 72.768 (+3,6%, 140,5% mốc 51.779): camp Claude M2 +70,6% (CTR −30,2%), M4 +47,4% (cvr −54,3%), Test creative M8 +152,7% (cvr −61,3%).
- **TikTok:** CPM −24,8% bù ipm −26,4%; T1, T2, T3 CPI ≤ 90% last7; T7 (DISABLE) CPI +64,4%.
- **Vấn đề lớn nhất:** Meta chiếm 52,4% Spend nhưng 29,1% Install; M2, M4 vượt ngưỡng CPI cộng dồn 130% mốc (162%, 151%); M1 ngày 1 chưa có hiển thị.
- **Cần duyệt hôm nay:** tăng +20% TikTok T1, T2, T3 và AppLovin A2; tắt ad set và ad vượt ngưỡng ở M2, M4 (mục 4); giữ M8, M9 (không tăng).

---

## 4. Camp do Claude lên

### (a) Bảng camp → ad set → ad

| Cấp | Tên | Trạng thái | Bắt đầu | Ngân sách ngày | Spend ngày 09/11 | Install ngày | CPI ngày | Spend cộng dồn | Install cộng dồn | CPI cộng dồn (% mốc 51.779, n) |
|---|---|---|---|---|---|---|---|---|---|---|
| Camp | `US_AA_ios_claude_9/11` (M1) | ACTIVE | 2026-11-09 | 100.000 | 0 | 0 | — | 0 | 0 | chưa có số (ngày 1) |
| Ad set | new hook test | ACTIVE | 2026-11-09 | (CBO camp) | 0 | 0 | — | 0 | 0 | chưa có số |
| Ad | 0911_christmas-bear-fireplace | ACTIVE | 2026-11-09 | — | 0 | 0 | — | 0 | 0 | chưa có số |
| Ad | 0911_bunny-dog-stockings | ACTIVE | 2026-11-09 | — | 0 | 0 | — | 0 | 0 | chưa có số |
| Ad | 0911_reindeer-sleigh-ride | ACTIVE | 2026-11-09 | — | 0 | 0 | — | 0 | 0 | chưa có số |
| Camp | `US_AA_ios_claude_5/11` (M2) | ACTIVE | 2026-11-05 | 500.000 | 571.445 | 5 | 114.289 | 2.179.497 | 26 | 83.827 (162%, n=26) |
| Ad set | Top 3 CTR link 7 ngày (29/10-04/11) | ACTIVE | 2026-11-05 | 300.000 | 358.338 | 3 | 119.446 | 1.298.295 | 17 | 76.370 (147%, n=17) |
| Ad | Thỏ ngủ | ACTIVE | 2026-11-05 | — | 267 | 0 | — | 1.692 | 0 | — |
| Ad | Mèo đêm | ACTIVE | 2026-11-05 | — | 24.317 | 0 | — | 101.928 | 2 | 50.964 (98%, n=2) |
| Ad | Brush | ACTIVE | 2026-11-05 | — | 333.754 | 3 | 111.251 | 1.194.675 | 15 | 79.645 (154%, n=15) |
| Ad set | Top creative | ACTIVE | 2026-11-05 | 200.000 | 213.107 | 2 | 106.554 | 881.202 | 9 | 97.911 (189%, n=9) |
| Ad | Croissant | ACTIVE | 2026-11-05 | — | 43.008 | 0 | — | 73.933 | 0 | — |
| Ad | Chó sofa | ACTIVE | 2026-11-05 | — | 137.023 | 1 | 137.023 | 730.376 | 8 | 91.297 (176%, n=8) |
| Ad | Thỏ xem phim | ACTIVE | 2026-11-05 | — | 33.076 | 1 | 33.076 | 76.893 | 1 | 76.893 (148%, n=1) |
| Camp | `US_AA_ios_claude_4/11` (M3) | PAUSED | 2026-11-04 | 100.000 | 58.454 | 1 | 58.454 | 517.086 | 2 | 258.543 (499%, n=2) |
| Ad set | Color peek | PAUSED (CAMPAIGN_PAUSED) | 2026-11-04 | (CBO camp) | 58.454 | 1 | 58.454 | 517.086 | 2 | 258.543 (499%, n=2) |
| Ad | 0411_reindeer-sleigh-ride | PAUSED | 2026-11-04 | — | 46.720 | 1 | 46.720 | 431.499 | 1 | 431.499 (833%, n=1) |
| Ad | Color peek | PAUSED | 2026-11-04 | — | 11.734 | 0 | — | 85.587 | 1 | 85.587 (165%, n=1) |
| Camp | `US_AA_ios_claude_2/11` (M4) | ACTIVE | 2026-11-02 | 450.000 | 556.302 | 6 | 92.717 | 2.806.640 | 36 | 77.962 (151%, n=36) |
| Ad set | Day ver | ACTIVE | 2026-11-02 | 150.000 | 158.480 | 0 | — | 1.111.629 | 10 | 111.163 (215%, n=10) |
| Ad | 1510_cat-sardine-can-2 | ACTIVE | 2026-11-02 | — | 23.223 | 0 | — | 193.835 | 0 | — |
| Ad | 0211_red-hood-wolf | ACTIVE | 2026-11-02 | — | 104.778 | 0 | — | 559.263 | 6 | 93.210 (180%, n=6) |
| Ad | 1510_cat-sardine-can | ACTIVE | 2026-11-02 | — | 856 | 0 | — | 4.888 | 0 | — |
| Ad | 2910_bear-beanbag-laptop-3 | ACTIVE | 2026-11-02 | — | 5.844 | 0 | — | 122.003 | 3 | 40.668 (79%, n=3) |
| Ad | 1910_bunny-bear-sofa-2 | ACTIVE | 2026-11-02 | — | 14.476 | 0 | — | 62.287 | 0 | — |
| Ad | 1910_bunny-bear-sofa | ACTIVE | 2026-11-02 | — | 6.922 | 0 | — | 149.448 | 1 | 149.448 (289%, n=1) |
| Ad | 1410_cat-sardine-can | ACTIVE | 2026-11-02 | — | 2.381 | 0 | — | 19.905 | 0 | — |
| Ad set | Night ver | ACTIVE | 2026-11-02 | 300.000 | 397.822 | 6 | 66.304 | 1.695.011 | 26 | 65.193 (126%, n=26) |
| Ad | 2910_santa-christmas-fireplace | ACTIVE | 2026-11-02 | — | 4.134 | 0 | — | 48.509 | 1 | 48.509 (94%, n=1) |
| Ad | 2910_bear-beanbag-laptop-2 | ACTIVE | 2026-11-02 | — | 232.640 | 3 | 77.547 | 1.272.544 | 15 | 84.836 (164%, n=15) |
| Ad | 2910_cat-bunny-tea | ACTIVE | 2026-11-02 | — | 286 | 0 | — | 286 | 0 | — |
| Ad | 2910_christmas-living-room | ACTIVE | 2026-11-02 | — | 13.567 | 1 | 13.567 | 84.422 | 2 | 42.211 (82%, n=2) |
| Ad | 2910_bear-beanbag-laptop | ACTIVE | 2026-11-02 | — | 3.236 | 0 | — | 39.510 | 1 | 39.510 (76%, n=1) |
| Ad | 2910_santa-christmas-fireplace-2 | ACTIVE | 2026-11-02 | — | 143.959 | 2 | 71.980 | 249.740 | 7 | 35.677 (69%, n=7) |
| Camp | `US_AA_ios_claude_27/10` (M5) | PAUSED | 2026-10-27 | 100.000 | 0 | 0 | — | 338.588 | 2 | 169.294 (327%, n=2) |

Tần suất mọi ad set camp Claude ≤ 1,15 trong ngày (cộng dồn cao nhất 1,614 ở camp M4), dưới ngưỡng 2,5 nên không có đề xuất đổi creative theo Tần suất. Chi so với ngân sách ngày: ad set M2 Top 3 CTR link 119,4%, Top creative 106,6%; M4 Day ver 105,7%, Night ver **132,6%**. Camp: M2 114,3%, M4 123,6%.

### (b) Action tiếp theo (đề xuất, chờ duyệt, không tự thực thi)

| # | Ưu tiên | Đối tượng | Hành động | Lý do (chỉ số + số đo + ngưỡng) | Kỳ vọng + kiểm lại |
|---|---|---|---|---|---|
| 1 | P1 | M2 `claude_5/11` · ad set `Top 3 CTR link 7 ngày` | TẮT ad set | CPI cộng dồn 76.370 = 147% mốc 51.779, ngưỡng 130% (67.313), n=17 Install; CPI ngày 119.446 (+103,7%) | Dừng chi ~358.000/ngày vào ad set vượt ngưỡng; kiểm lại 11/11: CPI camp M2 cộng dồn |
| 2 | P1 | M2 `claude_5/11` · ad set `Top creative` | TẮT ad set (n=9, n nhỏ nhưng vượt xa ngưỡng) | CPI cộng dồn 97.911 = 189% mốc, ngưỡng 130%, n=9 Install; Spend cộng dồn 881.202 = 4,4× ngân sách ngày 200.000; CPI ngày 106.554 (+21,2%) | Cùng với #1 tương đương dừng camp M2 (CPI cộng dồn camp 83.827 = 162%, n=26); kiểm lại 11/11 |
| 3 | P1 | M4 `claude_2/11` · ad set `Day ver` | TẮT ad set | CPI cộng dồn 111.163 = 215% mốc, ngưỡng 130%, n=10 Install; 0 Install hai ngày liền (08/11, 09/11) trên Spend 314.584 | Dừng chi ~158.000/ngày; kiểm lại 11/11 |
| 4 | P1 | M4 `claude_2/11` · ad `2910_bear-beanbag-laptop-2` (ad set `Night ver`) | TẮT ad | CPI cộng dồn 84.836 = 164% mốc, ngưỡng 130%, n=15 Install (≥ 3); ad chiếm 58,5% Spend ad set trong ngày (232.640/397.822) | Chi dồn sang `2910_santa-christmas-fireplace-2` (CPI cộng dồn 35.677 = 69%, n=7); kiểm lại 11/11: CPI ngày ad set Night ver ≤ 67.313 |
| 5 | P2 | M4 `claude_2/11` · ad `0211_red-hood-wolf` (ad set `Day ver`) | TẮT ad (nếu ad set Day ver chưa tắt ở #3) | CPI cộng dồn 93.210 = 180% mốc, ngưỡng 130%, n=6 Install (≥ 3); 0 Install ngày 08/11 và 09/11 | Dừng chi ~105.000/ngày; kiểm lại 11/11 |
| 6 | P2 | M4 `claude_2/11` · ads `1510_cat-sardine-can-2` và `1910_bunny-bear-sofa-2` (ad set `Day ver`) | TẮT ad (nếu ad set Day ver chưa tắt ở #3) | Chi cộng dồn 193.835 và 62.287 ≥ 2× phần ngân sách chia đều (150.000/7 = 21.429/ad; 2× = 42.857) mà 0 Install | Dừng chi ~37.700/ngày; kiểm lại 11/11 |
| 7 | P2 | M4 `claude_2/11` · ad set `Night ver` | XEM LẠI ngân sách/đối tượng (chưa đổi con số) | Chi ngày 397.822 = 132,6% ngân sách ngày 300.000, vượt ngưỡng 125%; CPI cộng dồn 65.193 = 126% mốc (trong 130%), CPI ngày 66.304 (+63,4%) | Chi ngày về 80–125% ngân sách (240.000–375.000); kiểm lại 11/11 |
| 8 | P2 | M4 `claude_2/11` · ad `2910_santa-christmas-fireplace-2` | GIỮ, theo dõi | CPI cộng dồn 35.677 = 69% mốc, n=7 Install (≥ 3) nhưng CPI ngày 71.980 (+349,1%, n=2) | Kiểm lại 11/11: ad set Night ver cần CPI cộng dồn ≤ 46.601 (90% mốc) mới xét tăng ngân sách; hiện 65.193 |
| 9 | P2 | M1 `claude_9/11` (camp, ad set `new hook test`, 3 ad `0911_…`) | GIỮ, kiểm lại 11/11 | Ngày 1: 0 hiển thị, 0 Spend (0% ngân sách 100.000, ngưỡng xem lại < 50%); chưa đủ mẫu | Kiểm lại 11/11: nếu vẫn 0 hiển thị, xem lại trạng thái duyệt và ngân sách ad set; mục tiêu ≥ 50.000 Spend và có hiển thị |
| 10 | P3 | M3 `claude_4/11` (PAUSED) | Không có hành động; điều kiện bật lại: có creative mới và CPI của creative mới ≤ 67.313 (130% mốc) sau ≥ 3 Install | CPI cộng dồn 258.543 = 499% mốc, n=2 (chưa đủ mẫu) | — |
| 11 | P3 | M5 `claude_27/10` (PAUSED) | Không có hành động; điều kiện bật lại như #10 | CPI cộng dồn 169.294 = 327% mốc, n=2 (chưa đủ mẫu) | — |

Không có camp, ad set hay ad nào đạt điều kiện TĂNG ngân sách (CPI cộng dồn ≤ 90% mốc = 46.601 và chi ≥ 80% ngân sách ngày): ad set tốt nhất là Night ver 65.193 (126%). Không có ad set nào có Tần suất > 2,5 nên không có hành động ĐỔI creative theo ngưỡng này. Không có ad bị DISAPPROVED/WITH_ISSUES (`issues` rỗng ở mọi ad).

---

## Note

- **Nguồn:** `camp_data_daily_2026-11-09.json` (Meta, account `act_2284374015311688`), `net_data_daily_2026-11-09.json` (TikTok, AppLovin), `quality_daily_2026-11-09.json` (GA4). Không gọi lại API.
- **Tỷ giá AppLovin:** gốc USD, đã quy đổi VND theo 1 USD = 25.527,69 VND (nguồn open-er-api, ngày 2026-11-10), một tỷ giá cho cả ngày báo cáo, ngày trước và 7 ngày; chi tiêu AppLovin là số quy đổi, không phải số VND thực chi. Doanh thu AppLovin (`sales_vnd_7d`) chỉ để tham khảo.
- **Install** của TikTok và AppLovin là số tổng của network.
- **GA4:** chưa có số ngày 2026-11-09 — các chỉ số chất lượng bỏ trống; bảng dùng 08/11 và 07/11.
- **n nhỏ:** hầu hết camp dưới 10 Install/ngày nên Δ% theo ngày dao động mạnh; mốc baseline Meta 51.779 là CPI gộp 14 ngày (27/10–09/11) của M6–M9, n=321 Install (CPI trung vị 52.274 chỉ để tham khảo).
- **Camp Meta M1:** ngày 1, 0 hiển thị trong dữ liệu Meta.
- **TikTok:** nguồn chưa có ngân sách đặt và không kèm ad set/ad; AppLovin chưa có ngân sách đặt nên mức chi/ngày dùng làm tham chiếu.
- **Không suy nhân quả** giữa chất lượng người dùng GA4 và network/CPI vì ngày 09/11 chưa có số GA4.
