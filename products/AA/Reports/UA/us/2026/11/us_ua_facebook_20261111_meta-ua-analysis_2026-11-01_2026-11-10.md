# [BÁO CÁO PAID ADS] — Meta UA 01/11–10/11/2026: chi tăng 88%, CPI tăng 29,5% khi camp Claude mới kéo CTR xuống

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-11
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** Claude
**Period so sánh:** 2026-11-06→10 so với 2026-11-01→05 (nửa kỳ sau so nửa kỳ đầu) | không có kỳ liền trước đủ số, không YoY
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Meta/meta_creative_daily_AA_2026-11-01_2026-11-03.csv` · `meta_creative_daily_AA_2026-11-04_2026-11-10.csv` (Meta Ads cấp ad, account `act_2284374015311688`, kéo 11/11/2026) · đối chiếu `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` và sổ độ phủ `_pull_coverage.json`
**Scope:** Meta Ads, iOS, thị trường US, 10 ngày 01/11–10/11/2026, tiền VND. Camp "Claude" = camp có `claude` trong tên (Claude lên); 5 camp còn lại do người khác lên (`anhdm`, `huonglnq`, `Test creative`).

---

## 1. Tổng quan (TL;DR — đọc 30 giây)

- **Tình hình:** 10 ngày chi 19.655.586 VND, 334 Install, CPI 58.849. Nửa sau (06–10/11) so nửa đầu (01–05/11): chi 12.843.129 vs 6.812.457 (+88,5%), Install 198 vs 136 (+45,6%), CPI 64.864 vs 50.092 (+29,5%).
- **Cơ chế:** CPI = CPC ÷ tỉ lệ cài/click. Tỉ lệ cài/click đi ngang (28,3% → 29,5%), CPC tăng 14.192 → 19.141 (+34,9%) vì CTR link giảm 1,28% → 1,03% và CPM tăng 181.313 → 197.247 (+8,8%). Chi tăng nhưng số lượt bấm vào trên mỗi đồng chi ít hơn; trang cài không kém đi.
- **Nguyên nhân chính (có bằng chứng):** camp Claude (2/11, 4/11, 5/11, 9/11, 3 camp 10/11) chiếm 17,5% chi nửa đầu và 40,5% chi nửa sau, CPI nửa sau 91.336 so 54.163 của 5 camp còn lại. Nếu giữ tỉ trọng chi 17,5%, CPI nửa sau khoảng 58.300 thay vì 64.864: mix giải thích khoảng 44% mức tăng. Phần còn lại do camp cũ cũng xấu đi (CPI 46.451 → 54.163, +16,6%).
- **Trạng thái camp lúc đọc Meta (11/11):** `claude_4/11`, `claude_5/11`, `huonglnq_26/10` (2 camp trùng tên) và `Test creative_15/10` ở trạng thái PAUSED; ACTIVE gồm `anhdm_22/9`, `huonglnq_26/10_IGreel`, `claude_2/11`, `claude_9/11` và 3 camp `claude_10/11_*`.
- **Cần quyết (chỉ camp ACTIVE):** (1) tắt ad set `Day ver` của `claude_2/11`; (2) giữ `anhdm_22/9` và `IG Reel`, không tăng đột ngột; (3) dồn thêm biến thể của `Thỏ xem phim`, `Brush`, `Thỏ gấu_Brush`, thay 2 creative CPI cao ở mục 4; (4) chờ thêm số cho 4 camp mới 9–10/11. Camp PAUSED chỉ có điều kiện bật lại ở mục 6.
- **Rủi ro lớn nhất:** n nhỏ. 69 creative, chỉ 7 creative ≥10 Install nhưng giữ 81% chi; 3 camp tạo 10/11 chạy 1 ngày, 0 Install. Chưa có retention theo camp, chưa suy ra chất lượng user.

Quy ước: nửa đầu = 01–05/11, nửa sau = 06–10/11 (5 ngày mỗi nửa). CPI = Spend ÷ Install. CTR = link_clicks ÷ impression. CPC = Spend ÷ link_clicks. Cài/click = Install ÷ link_clicks. "n nhỏ" = dưới 10 Install.

Đã kiểm độ phủ: Meta khớp 100% chi tiêu nền tảng (19.655.586 VND, 0 ngày thiếu, 0 ngày hụt) và tổng Install file cấp ad 334 = tổng file spine 334.

---

## 2. Diễn biến theo ngày

| Ngày | Số camp có chi | Chi | Impression | CTR | Install | CPI | CPM |
|---|---|---|---|---|---|---|---|
| 01/11 | 4 | 1.320.471 | 6.881 | 1,50% | 31 | 42.596 | 191.901 |
| 02/11 | 5 | 1.096.951 | 6.216 | 1,40% | 29 | 37.826 | 176.472 |
| 03/11 | 5 | 1.217.613 | 7.183 | 1,23% | 22 | 55.346 | 169.513 |
| 04/11 | 6 | 1.303.481 | 7.189 | 1,29% | 23 | 56.673 | 181.316 |
| 05/11 | 7 | 1.873.941 | 10.104 | 1,08% | 31 | 60.450 | 185.465 |
| 06/11 | 7 | 2.473.421 | 12.700 | 1,12% | 29 | 85.290 | 194.758 |
| 07/11 | 7 | 2.605.386 | 13.228 | 0,99% | 51 | 51.086 | 196.960 |
| 08/11 | 7 | 2.668.471 | 13.444 | 0,97% | 38 | 70.223 | 198.488 |
| 09/11 | 7 | 2.983.676 | 15.243 | 0,93% | 41 | 72.773 | 195.741 |
| 10/11 | 10 | 2.112.175 | 10.497 | 1,20% | 39 | 54.158 | 201.217 |

- Chi ngày tăng từ 1,1–1,3 triệu (01–04/11) lên 2,5–3,0 triệu (06–09/11) khi camp Claude `2/11` và `5/11` có chi; CTR đi xuống từ 1,50% (01/11) tới 0,93% (09/11).
- 06/11 là ngày CPI cao nhất (85.290); 07/11 có 51 Install, cao nhất kỳ.

**Quan sát ngày 10/11 (chưa có bản ghi cài đặt nên không gọi là hành động):** chi giảm 29,2% so 09/11 (2,98M → 2,11M) dù có thêm 3 camp mới (tổng 0,17M); các camp cũ cùng chi ít hơn (`huonglnq_26/10` 453K → 232K, `Test creative` 325K → 192K, `claude_5/11` 571K → 293K). Chưa rõ lý do vì file không có bản ghi cài đặt.

---

## 3. Theo camp

| Camp | Người lên | Chi | % chi | Install | CPI | CTR | Cài/click | Ngày chạy |
|---|---|---|---|---|---|---|---|---|
| `US_AA_ios_anhdm_22/9` | khác | 4.133.397 | 21,0% | 89 | 46.443 | 1,20% | 29,6% | 10 |
| `US_AA_ios_huonglnq_26/10` | khác | 3.177.975 | 16,2% | 58 | 54.793 | 0,90% | 35,8% | 10 |
| `US_AA_ios_claude_2/11` | Claude | 3.172.470 | 16,1% | 41 | 77.377 | 0,69% | 39,0% | 9 |
| `US_AA_ios_huonglnq_26/10_IGreel` | khác | 3.014.392 | 15,3% | 64 | 47.100 | 1,93% | 25,5% | 10 |
| `Test creative_AA_ios_huonglnq_15/10` | khác | 2.931.801 | 14,9% | 51 | 57.486 | 1,31% | 23,1% | 10 |
| `US_AA_ios_claude_5/11` | Claude | 2.472.495 | 12,6% | 28 | 88.303 | 0,76% | 31,5% | 6 |
| `US_AA_ios_claude_4/11` | Claude | 517.086 | 2,6% | 2 | 258.543 | 0,58% | 18,2% | 6 |
| `US_AA_ios_claude_9/11` | Claude | 70.502 | 0,4% | 1 | 70.502 | 1,29% | 25,0% | 1 |
| 3 camp `US_AA_ios_claude_10/11_*` (Cuteanimal, Otherstyles, Christmas) | Claude | 165.468 | 0,8% | 0 | — | 0,9–1,3% | 0% | 1 |

**Nhóm so sánh:**

| Nhóm | Chi | Install | CPI | Chi nửa đầu → nửa sau | CPI nửa đầu → nửa sau |
|---|---|---|---|---|---|
| 5 camp không phải Claude | 13.257.565 | 262 | 50.601 | 5.620.602 → 7.636.963 | 46.451 → 54.163 (+16,6%) |
| Camp Claude | 6.398.021 | 72 | 88.861 | 1.191.855 → 5.206.166 | 79.457 (n=15) → 91.336 (n=57) |

**Điểm đáng chú ý:**

- **`anhdm_22/9` (Naomii)** ổn định nhất: CPI 44.899 → 47.952, 44 → 45 Install mỗi nửa kỳ, chi mỗi ngày 0,35–0,50M. Chiếm 26,6% Install của cả Meta.
- **`huonglnq_26/10_IGreel`**: chi tăng 2,6 lần (836.837 → 2.177.555), Install tăng gấp đôi (21 → 43), CPI 39.849 → 50.641 (+27,1%). CTR 1,93% cao nhất camp nhưng cài/click thấp (25,5%): bấm nhiều, cài ít.
- **`claude_2/11`**: CPI 77.377 nhưng cài/click 39,0% là cao nhất. Vấn đề nằm ở CTR 0,69% (thấp nhất trong camp lớn) và CPM 208.866. Ad set `Night ver` CPI 62.870 (31 Install) tốt hơn hẳn `Day ver` CPI 122.348 (10 Install, n=10).
- **`claude_5/11`**: nửa sau chi 2,36M, 26 Install, CPI 90.833. Hai ad set `Top 3 CTR link 7 ngày (29/10-04/11)` (CPI 86.802, 17 Install) và `Top creative` (CPI 90.623, 11 Install) đều cao; chọn creative theo CTR link chưa đổi thành CPI tốt hơn.
- **`claude_4/11` (Color peek)**: 517.086 chi, 2 Install, CPI 258.543, ngày đầu chi 133.861 chưa có Install nào; không có chi ngày 10/11.
- **3 camp 10/11 và `claude_9/11`**: n quá nhỏ (≤1 Install trên 1 ngày chạy). Chưa kết luận.

---

## 3A. CTR giảm 1,28% → 1,03%: do camp nào, creative nào

CTR = link_clicks ÷ impression, nửa đầu 01–05/11 (37.573 impression) so nửa sau 06–10/11 (65.112 impression). Mức giảm tương đối −19,3%. "% mức giảm" = phần đóng góp của dòng đó vào tổng mức giảm CTR chung (cộng các dòng ≈ 100%; dấu − nghĩa là dòng đó kéo CTR chung lên). Mỗi đóng góp = phần CTR của chính dòng đó tụt + phần do tỉ trọng impression dịch chuyển.

**Kết luận:** 3 camp chiếm 95% mức giảm: `anhdm_22/9` 37,2%, `claude_5/11` 35,6%, `claude_2/11` 21,9%. Tách theo cơ chế: 85% là CTR của chính từng camp tụt, 15% do impression dồn sang camp CTR thấp (`claude_5/11` từ 1,3% lên 17,3% tỉ trọng impression, CTR 0,75%).

### Theo camp

| Camp | Impression (10 ngày) | CTR cả kỳ | CTR 01–05/11 | CTR 06–10/11 | Tỉ trọng impression | % mức giảm |
|---|---|---|---|---|---|---|
| `US_AA_ios_anhdm_22/9` | 24.959 | 1,21% | 1,40% | 1,02% | 32,2% → 19,7% | 37,2% |
| `US_AA_ios_claude_5/11` | 11.777 | 0,76% | 0,99% (n=506 impression) | 0,75% | 1,3% → 17,3% | 35,6% |
| `US_AA_ios_claude_2/11` | 15.189 | 0,69% | 0,85% | 0,62% | 12,5% → 16,1% | 21,9% |
| `Test creative_AA_ios_huonglnq_15/10` | 16.835 | 1,31% | 1,34% | 1,29% | 23,9% → 12,1% | 5,3% |
| `US_AA_ios_huonglnq_26/10` | 18.055 | 0,90% | 0,95% | 0,86% | 19,3% → 16,6% | 2,4% |
| `US_AA_ios_claude_10/11_Otherstyles` | 227 | 0,88% | — | 0,88% | 0,0% → 0,3% | 0,4% |
| `US_AA_ios_claude_10/11_Cuteanimal` | 213 | 0,94% | — | 0,94% | 0,0% → 0,3% | 0,4% |
| `US_AA_ios_claude_9/11` | 309 | 1,29% | — | 1,29% | 0,0% → 0,5% | 0,0% |
| `US_AA_ios_claude_10/11_Christmas` | 226 | 1,33% | — | 1,33% | 0,0% → 0,3% | 0,0% |
| `US_AA_ios_huonglnq_26/10_IGreel` | 12.994 | 1,93% | 2,15% | 1,85% | 9,3% → 14,6% | −1,2% |
| `US_AA_ios_claude_4/11` | 1.901 | 0,58% | 0,18% (n=562 impression) | 0,75% | 1,5% → 2,1% | −2,4% |

- **`anhdm_22/9`**: CTR tụt 1,40% → 1,02% (−27,4% tương đối) trong khi vẫn là camp lớn nhất. Camp này còn mất tỉ trọng impression (32,2% → 19,7%) vì các camp khác tăng chi, và chính nó là camp có CTR cao nên mất tỉ trọng cũng kéo CTR chung xuống.
- **`claude_5/11` và `claude_2/11`**: CTR thấp ngay từ đầu (0,99% và 0,85%) rồi còn giảm thêm (0,75% và 0,62%), đồng thời chiếm thêm impression.
- **`IGreel`**: CTR cao nhất (1,85–2,15%) và tăng tỉ trọng impression nên kéo CTR chung lên, bù một phần; CTR riêng của camp vẫn giảm 14,0%.
- 4 camp mới ngày 9–10/11 và `claude_4/11` n quá nhỏ (≤2.000 impression); các số CTR của chúng chưa dùng để kết luận.

### Theo creative (gộp theo tên ad, chỉ liệt kê creative ≥1.000 impression)

| Creative | Impression (10 ngày) | CTR cả kỳ | CTR 01–05/11 | CTR 06–10/11 | Tỉ trọng impression | % mức giảm |
|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 37.308 | 1,17% | 1,32% | 1,03% | 50,8% → 28,0% | 36,4% |
| `Brush` | 16.723 | 1,50% | 2,50% | 1,37% | 5,1% → 22,7% | 16,6% |
| `Chó sofa` | 4.911 | 0,86% | 1,40% | 0,74% | 2,3% → 6,2% | 14,6% |
| `2910_bear-beanbag-laptop-2` | 7.290 | 0,64% | 0,82% | 0,57% | 5,8% → 7,8% | 11,7% |
| `2910_santa-christmas-fireplace-2` | 1.962 | 1,02% | 4,17% (n=72 impression) | 0,90% | 0,2% → 2,9% | 6,9% |
| `Dots pattern` | 1.244 | 1,69% | 1,90% | 1,24% | 2,2% → 0,6% | 5,7% |
| `Thỏ gấu_Brush` | 16.227 | 0,86% | 0,89% | 0,85% | 14,7% → 16,4% | 5,3% |
| `0211_red-hood-wolf` | 2.181 | 0,73% | 0,96% | 0,56% | 2,5% → 1,9% | 2,4% |
| `Gấu thỏ` | 1.253 | 1,28% | 1,28% | — | 3,3% → 0,0% | 0,0% |
| `0411_reindeer-sleigh-ride` | 1.610 | 0,56% | 0,22% | 0,69% | 1,2% → 1,8% | −0,8% |
| `Chó 2` | 2.920 | 1,44% | 1,27% | 1,50% | 2,1% → 3,3% | −2,8% |
| 58 creative còn lại (<1.000 impression mỗi creative) | 9.056 | 1,20% | 1,28% | 1,15% | — | 4,5% |

- **`Thỏ xem phim`** (nhiều Install nhất) là nguồn giảm lớn nhất ở tầng creative: CTR 1,32% → 1,03% (−22,1%) và tỉ trọng impression rơi 50,8% → 28,0%. Creative này chạy ở 3 camp nên mức giảm gộp từ nhiều camp, chưa tách riêng từng camp.
- **`Brush`**: CTR 2,50% → 1,37% (−45,0%) nhưng tỉ trọng impression tăng 5,1% → 22,7%, nên mức đóng góp ròng chỉ 16,6% (phần CTR tụt bị bù một phần bởi phần impression tăng của creative CTR cao).
- **`Chó sofa`** (1,40% → 0,74%) và **`2910_bear-beanbag-laptop-2`** (0,82% → 0,57%) vừa CTR thấp vừa tăng tỉ trọng impression: hai creative này cũng là hai creative CPI cao ở mục 4.
- **`2910_santa-christmas-fireplace-2`**: 4,17% nửa đầu tính trên 72 impression (3 click) nên không so được; nửa sau 0,90% trên 1.890 impression mới là số đáng tin.
- Tổng ở tầng creative: CTR nội tại của từng creative tụt đóng góp −0,500 điểm, tỉ trọng impression dịch sang creative CTR cao (`Brush`) bù +0,253 điểm, còn lại ròng −0,247 điểm; vì thế tầng creative nên đọc kèm cột tỉ trọng, không đọc riêng cột CTR.
- Nguồn: `meta_creative_daily_AA_2026-11-01_2026-11-03.csv` và `…_2026-11-04_2026-11-10.csv`; click là `link_clicks`, impression là `impressions`; creative gộp theo `ad_name`, nên cùng tên ad ở nhiều camp được cộng chung.

---

## 3B. CPM theo camp

CPM = Spend ÷ impression × 1.000, VND. CPM chung 191.416: nửa đầu 181.313, nửa sau 197.247 (+8,8%).

| Camp | Chi | CPM cả kỳ | CPM 01–05/11 | CPM 06–10/11 | Thay đổi giữa hai nửa |
|---|---|---|---|---|---|
| `US_AA_ios_anhdm_22/9` | 4.133.397 | 165.607 | 163.109 | 167.963 | +3,0% |
| `US_AA_ios_huonglnq_26/10` | 3.177.975 | 176.016 | 177.964 | 174.710 | −1,8% |
| `US_AA_ios_claude_2/11` | 3.172.470 | 208.866 | 202.256 | 211.813 | +4,7% |
| `US_AA_ios_huonglnq_26/10_IGreel` | 3.014.392 | 231.983 | 240.125 | 228.999 | −4,6% |
| `Test creative_AA_ios_huonglnq_15/10` | 2.931.801 | 174.149 | 169.133 | 179.880 | +6,4% |
| `US_AA_ios_claude_5/11` | 2.472.495 | 209.943 | 219.034 | 209.535 | −4,3% |
| `US_AA_ios_claude_4/11` | 517.086 | 272.007 | 238.187 | 286.202 | +20,2% (n=562 impression nửa đầu) |
| `US_AA_ios_claude_9/11` | 70.502 | 228.162 | — | 228.162 | chưa có kỳ so sánh |
| `US_AA_ios_claude_10/11_Cuteanimal` | 56.548 | 265.484 | — | 265.484 | chưa có kỳ so sánh |
| `US_AA_ios_claude_10/11_Otherstyles` | 55.309 | 243.652 | — | 243.652 | chưa có kỳ so sánh |
| `US_AA_ios_claude_10/11_Christmas` | 53.611 | 237.217 | — | 237.217 | chưa có kỳ so sánh |

- **CPM rẻ nhất:** `anhdm_22/9` 165.607, `Test creative` 174.149, `huonglnq_26/10` 176.016. **Đắt nhất trong camp lớn:** `IGreel` 231.983, `claude_5/11` 209.943, `claude_2/11` 208.866.
- **Mức +8,8% chủ yếu là mix:** CPM trong từng camp lớn chỉ đổi từ −4,6% đến +6,4%. Phần tăng đến từ việc chi dồn sang camp CPM cao: `claude_5/11` từ 1,3% lên 17,3% tỉ trọng impression, `IGreel` từ 9,3% lên 14,6% (CPM 231.983), còn `anhdm_22/9` (CPM thấp nhất) giảm từ 32,2% xuống 19,7%.
- **Theo vị trí hiển thị (kéo 11/11, 01–10/11):** Instagram Reels CPM 170.567 (chiếm 53,4% chi), Feed 220.164, Instagram Stories 221.515, Facebook Reels 240.372. Camp có tỉ lệ chi vào Reels cao có CPM thấp: `anhdm_22/9` và `Test creative` 65%, `huonglnq_26/10` 62%; `IGreel` chỉ 7% Instagram Reels (47% Facebook Reels) nên CPM cao nhất.
- **Ad set:** `claude_2/11` `Day ver` CPM 243.527 so `Night ver` 191.735; `claude_5/11` `Top creative` 219.379 so `Top 3 CTR link` 204.015.

---

## 4. Theo creative (cả kỳ, gộp theo tên ad)

| Creative | Chi | Install | CPI | Số camp | Nhận xét |
|---|---|---|---|---|---|
| Thỏ xem phim | 6.223.001 | 126 | 49.389 | 3 | 37,7% Install của Meta, CPI thấp hơn CPI chung 58.849 |
| Brush | 3.558.403 | 65 | 54.745 | 2 | thấp hơn CPI chung |
| Thỏ gấu_Brush | 2.804.652 | 56 | 50.083 | 1 | thấp hơn CPI chung |
| 2910_bear-beanbag-laptop-2 | 1.372.156 | 16 | 85.760 | 1 | cao hơn CPI chung 45,7% |
| Chó sofa | 1.015.769 | 11 | 92.343 | 3 | cao hơn 56,9% |
| 0211_red-hood-wolf | 560.723 | 6 | 93.454 | 1 | n nhỏ, CPI cao |
| Chó 2 | 546.296 | 12 | 45.525 | 2 | rẻ, chi còn thấp |
| 0411_reindeer-sleigh-ride | 431.499 | 1 | 431.499 | 1 | n nhỏ, đã chi 0,43M |
| 2910_santa-christmas-fireplace-2 | 390.348 | 11 | 35.486 | 1 | rẻ nhất trong nhóm ≥10 Install |
| Dots pattern | 336.641 | 7 | 48.092 | 1 | n nhỏ |

- Ba creative `Thỏ xem phim`, `Brush`, `Thỏ gấu_Brush` cộng lại: 12.586.056 chi (64,0%), 247 Install (74,0%), CPI 50.955. Phần Meta còn lại (66 creative): 7.069.530 chi, 87 Install, CPI 81.259.
- Chỉ 7 trên 69 creative đạt ≥10 Install, giữ 80,9% tổng chi. 62 creative còn lại cùng chi 3,75 triệu VND và chưa đủ số để chấm.

---

## 5. Giả thuyết nguyên nhân CPI nửa sau cao hơn (xếp theo độ tin)

1. **Chi dồn vào camp Claude mới có CTR thấp** — mạnh nhất. Bằng chứng: Claude chiếm 17,5% → 40,5% chi; CTR của `claude_2/11` 0,69%, `claude_5/11` 0,76%, `claude_4/11` 0,58% so 0,9–1,9% ở các camp cũ; CPI nhóm Claude 91.336 so 54.163. Kiểm chéo: nếu nửa sau giữ tỉ trọng chi 17,5% cho Claude, CPI chung khoảng 58.300 thay vì 64.864, tức mix giải thích khoảng 6.500 trên mức chênh 14.772.
2. **Camp cũ xấu đi độc lập với mix** — trung bình. Bằng chứng: CPI `huonglnq_26/10` +27,5% (chi +46%), `IGreel` +27,1% (chi gấp 2,6 lần), `Test creative` +22,7% khi chi nửa sau giảm 7%, `anhdm_22/9` +6,8% (chi +9%). Camp chi không tăng vẫn xấu đi nên không chỉ do chi tăng quá nhanh; chưa tách được tệp bão hoà, đối thủ hay biến động đấu giá vì file không có `frequency` hay bid.
3. **CPM nhích lên** — yếu: +8,8% giữa hai nửa, không đủ giải thích mức +29,5% CPI.

Đã loại: cài/click (28,3% → 29,5%) không đổi; thiếu độ phủ dữ liệu (khớp 100%).
Chưa kiểm được: mùa vụ/đối thủ trong tuần (cần nguồn xu hướng thị trường), thay đổi bid/optimization (cần bản ghi cài đặt Meta; chưa kéo trong phiên này).

---

## 6. Đề xuất (n nhỏ, cần theo dõi tiếp)

**Trạng thái camp (Meta MCP, 11/11/2026):**

| Đang chạy (ACTIVE) | Đã tắt (PAUSED) |
|---|---|
| `US_AA_ios_anhdm_22/9` (ngân sách ngày 400.000) · `US_AA_ios_huonglnq_26/10_IGreel` (400.000) · `US_AA_ios_claude_2/11` · `claude_9/11` · `claude_10/11_Cuteanimal` · `_Christmas` · `_Otherstyles` (mỗi camp 100.000) | `claude_5/11` · `claude_4/11` · `huonglnq_26/10` (2 camp trùng tên) · `Test creative_15/10` |

**Đề xuất cho camp đang chạy:**

| Việc | Đối tượng | Căn cứ | Mức tin |
|---|---|---|---|
| Tắt ad set `Day ver`, giữ `Night ver` | `claude_2/11` | CPI 122.348 (n=10) vs 62.870 (n=31) | trung bình |
| Giữ mức chi hiện tại, không tăng đột ngột | `anhdm_22/9`, `IG Reel` | CPI 46–47K ổn định; IG Reel gấp 2,6 lần chi thì CPI +27% | trung bình |
| Thay `2910_bear-beanbag-laptop-2`, `Chó sofa` bằng biến thể mới | các ad đang chạy | CPI 85.760 và 92.343, đã chi 1,37M và 1,02M | trung bình |
| Thêm biến thể cho `Thỏ xem phim`, `Brush`, `Thỏ gấu_Brush`; test `santa-christmas-fireplace-2`, `Chó 2` | camp đang chạy | 74% Install trên 3 creative đầu; hai creative sau CPI 35–46K nhưng n=11–12 | thấp với hai creative sau |
| Chờ ≥3 ngày rồi mới chấm | `claude_9/11` và 3 camp `claude_10/11_*` | 0–1 Install trên 1 ngày chạy | — |

**Camp đã tắt — điều kiện bật lại (không phải đề xuất dừng):**

- `claude_4/11` (Color peek): chỉ bật lại với creative mới có CTR ≥1,0%; CPI trước khi tắt 258.543 (2 Install).
- `claude_5/11`: bật lại khi bộ creative đổi và CPI 7 ngày gần nhất dự kiến dưới 65.000; trước khi tắt CPI 88.303, CTR 0,76%.
- `Test creative_15/10`, `huonglnq_26/10`: số lịch sử CPI 57.486 và 54.793, trong dải của camp đang chạy; bật lại tuỳ kế hoạch chi, chưa có căn cứ đặc biệt.

Chưa làm gì trên tài khoản quảng cáo; các mục trên chỉ là đề xuất để bạn duyệt.

### 6B. Ngân sách ngày đang đặt trên camp ACTIVE (Meta MCP, TikTok MCP và số bạn cung cấp, 11/11/2026, VND)

| Network | Camp | Ngân sách ngày |
|---|---|---|
| Meta | `US_AA_ios_anhdm_22/9` | 400.000 |
| Meta | `US_AA_ios_huonglnq_26/10_IGreel` | 400.000 |
| Meta | `US_AA_ios_claude_9/11` | 100.000 |
| Meta | 3 camp `US_AA_ios_claude_10/11_*` (Cuteanimal, Christmas, Otherstyles) | 3 × 100.000 = 300.000 |
| **Meta** | 6 camp | **1.200.000** |
| TikTok | 6 camp Claude: `claude_9/11`, `claude_9/11_colorpeek`, `claude_10/11_other`, `_cuteanimal`, `_christmas`, `_timelapse` | 6 × 200.000 = 1.200.000 |
| TikTok | `US_AA_ios_claude_4/11` | 500.000 |
| TikTok | `US_AA_ios_huonglnq_26/10` | 500.000 |
| TikTok | `US_AA_ios_huonglnq_3/11` | 200.000 |
| TikTok | `US_AA_ios_huonglnq_6/11` | 400.000 (theo bạn cho biết; camp này không có trần ở cấp camp trên TikTok MCP nên số lấy từ bạn) |
| **TikTok** | 10 camp ENABLE | **2.800.000** |
| **AppLovin** | tổng các camp | **60 USD ≈ 1.537.923** (theo bạn cho biết; quy đổi tỉ giá 11/11/2026: 25.632,05 VND/USD, từ `Raw Data/FX/usdvnd_daily.csv`) |
| **Tổng 3 network** | | **5.537.923** (Meta 21,7% · TikTok 50,6% · AppLovin 27,8%) |

- Meta: `claude_2/11` ở trạng thái PAUSED nên không tính; ngân sách camp này đặt ở cấp ad set, không ở cấp camp.
- Đây là mức ngân sách đặt, không phải chi thực tế: chi Meta ngày 10/11 là 2.112.175, cao hơn tổng ngân sách camp ACTIVE hiện tại (1.200.000) vì ngày đó còn `claude_2/11`, `claude_5/11`, `huonglnq_26/10` và `Test creative` có chi.

### 6A. Đề xuất tăng CTR và tăng cr (cài/click)

Mốc 10 ngày: CTR 1,12% (1.151 click trên 102.685 impression), cr 29,0% (334 Install trên 1.151 click). CPI = CPM ÷ (CTR × cr × 1.000), nên tăng cr 10% hoặc tăng CTR 10% đều làm CPI giảm khoảng 9% khi CPM không đổi.

**Dữ liệu theo vị trí hiển thị (placement), 01–10/11:**

| Vị trí | % chi | CPM | CTR | cr | CPI |
|---|---|---|---|---|---|
| Instagram Reels | 53,4% | 170.567 | 0,80% | 43,0% | 49.751 |
| Feed | 26,0% | 220.164 | 1,21% | 21,1% | 86.625 |
| Instagram Stories | 12,7% | 221.515 | 2,25% | 12,2% | 80.725 |
| Facebook Reels | 7,3% | 240.372 | 1,98% | 28,0% | 43.354 |

CTR cao không đi cùng cr cao: Stories CTR 2,25% nhưng cr 12,2%; Reels CTR 0,80% nhưng cr 43,0%. Vì vậy mục tiêu nên đặt vào CPI, và việc tăng CTR chỉ có ích khi cr không tụt theo.

**Đề xuất cho camp đang chạy (ACTIVE):**

| # | Đối tượng | Hành động | Căn cứ | Kiểm lại khi | Mức tin |
|---|---|---|---|---|---|
| 1 | `anhdm_22/9` | Giới hạn vị trí về Instagram Reels (loại Stories và Feed). Việc đổi vị trí vượt quyền bật/tắt và ngân sách của nhóm camp `_anhdm_` nên cần bạn duyệt | Reels: 65% chi, cr 48,7%, CPI 36.053. Stories + Feed: 34% chi (1.416.853), 14 Install, CPI 77.502 và 188.111. Nếu số chi này chạy ở CPI Reels thì được khoảng 39 Install thay vì 14 (ước tính, giả định CPI Reels giữ khi tăng chi) | sau 3 ngày: CPI camp ≤ 42.000, CPM không tăng quá 15% | trung bình |
| 2 | `IGreel` | Loại Threads feed, Facebook Stories, Instagram Stories, Instagram Reels khỏi camp; giữ Facebook Reels và Feed | 4 vị trí này chiếm 320.080 chi (10,6%) và 1 Install; Facebook Reels CPI 43.354 và Feed CPI 41.382 | sau 3 ngày: CPI camp ≤ 45.000 | trung bình |
| 3 | `IGreel`, creative `Brush` | Thử 2 bản cắt mới: đưa cảnh vẽ/tô màu cuối video lên 3 giây đầu và thêm end card nêu rõ lợi ích cài app | `Brush` CTR 2,01% nhưng cr 24,9% (201 click, 50 Install) so cr chung 29,0%; `Dots pattern` cr 33,3% và `Cat 2` cr 31,3% cùng camp (n=21 và 16 click, tham khảo) | ≥300 click mỗi bản: cr ≥ 29% mà CTR không giảm quá 10% | thấp (n click nhỏ) |
| 4 | `IGreel`, creative `Color peek` | Thay bằng biến thể mới, không chạy tiếp bản hiện tại | CTR 1,30%, cr 25,0%, Hook 3s 14,9%, giữ đến 50% video 14,1%, CPI 84.507 (2 Install), chi 169.013 | sau 1.500 impression | trung bình |
| 5 | 3 camp `claude_10/11_*` | Chờ thêm số; nếu Hook 3s còn dưới 20% sau 1.500 impression mỗi camp thì thay 3 giây đầu | Hook 3s hiện 13,2% đến 17,6% so 26,5% chung (213–227 impression mỗi camp, n nhỏ) | sau 1.500 impression mỗi camp | thấp |
| 6 | Camp mới (Claude lên), nội dung `Thỏ xem phim` | Tạo camp mới với 2–3 biến thể hook của `Thỏ xem phim`, ngân sách ban đầu 100.000/ngày như các camp 10/11, ưu tiên Instagram Reels | `Thỏ xem phim` là creative duy nhất đang chạy trong `anhdm_22/9`; CTR 1,32% → 1,03% (−22,1%) trong khi cr 31,1% và CPI 45.380 vẫn tốt. Không thêm creative vào camp `_anhdm_` vì nhóm này chỉ được chỉnh bật/tắt và ngân sách | sau 1.500 impression mỗi biến thể: CTR ≥ 1,2% | trung bình |

**Đề xuất khi bật lại camp đã tắt hoặc tạo camp mới:**

- Dùng cấu trúc ad set `Night ver` của `claude_2/11` (cr 41,3%, CPM 191.735, CTR 0,74%) thay `Day ver` (cr 33,3%, CPM 243.527, CTR 0,60%, CPI 122.348).
- `Thỏ gấu_Brush` có cr cao nhất trong nhóm creative lớn (40,0%, 140 click, 56 Install) nhưng CTR chỉ 0,86%. Đề xuất ghép 3 giây đầu theo kiểu `Brush` (Hook 3s 29,2%, CTR 1,50%) rồi chạy ở camp mới; chỉ số cần đạt: CTR ≥ 1,2% mà cr ≥ 35%.
- `2910_bear-beanbag-laptop-2` (Hook 3s 32,2%) và `Chó sofa` (Hook 3s 34,5%) giữ người xem tốt trong 3 giây đầu nhưng CTR 0,64% và 0,86%, giữ đến 50% video chỉ 13,5% và 25,8%: video mất người xem ở giữa, thiếu lời kêu gọi cài. Nếu dùng lại, thêm lời kêu gọi ở giây 3–6 trước khi bật.

**Về cr (trang cài):** trong 14 Custom Product Page của AA trên App Store (`apps.apple.com/us/app/artasy-cozy-coloring-book/id6744361460`), 2 trang đang APPROVED có tên theo chủ đề tô màu là `Cozy Cottage` và `Cozy Home`; nhiều trang còn lại mang tên app khác (`Mazii`, `Hanzii`, `Migii JLPT`...). Chưa kiểm được ad Meta hiện dùng trang mặc định hay trang CPP nào, và nội dung ảnh của từng CPP. Việc cần làm: xác nhận `IGreel` và `anhdm_22/9` đang trỏ trang nào; nếu là trang mặc định thì thử gắn CPP cùng chủ đề với creative (vẽ/brush cho `IGreel`) rồi so cr 3 ngày.

Chưa làm gì trên tài khoản quảng cáo; các mục trên chỉ là đề xuất để bạn duyệt.

---

## 7. Giới hạn dữ liệu

- Chưa có chất lượng user theo camp/creative (D1, retention): GA4 không kèm nguồn quảng cáo, nên không kết luận được camp nào kéo user tốt hay xấu. Báo cáo UA hằng ngày 10/11 ghi D1 US · iOS 15,77% (n=222), nhưng không quy về Meta.
- Không có kỳ liền trước đủ 10 ngày trong cùng nguồn creative; so sánh chỉ giữa hai nửa của kỳ, 5 ngày mỗi nửa.
- Các camp Claude mới có ngày bắt đầu khác nhau (2/11, 4/11, 5/11, 9–10/11); CPI của chúng gồm cả giai đoạn học nên không so ngang với camp chạy đã lâu.
- Không có `frequency` và reach theo camp trong file đã dùng, nên chưa kiểm được giả thuyết tệp bão hoà.
- Cùng creative chạy ở nhiều camp được gộp theo tên ad; tên ad trùng ở camp khác nhau có thể là biến thể khác nhau.
