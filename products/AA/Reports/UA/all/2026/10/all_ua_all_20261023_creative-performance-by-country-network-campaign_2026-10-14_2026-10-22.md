# [BÁO CÁO PAID ADS] — Hiệu suất creative đang chạy theo nước → network → campaign → creative, Artasy, 14–22/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-23
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** ua-paid-ads-specialist (Claude)
**Kiểm đối kháng:** The Evil lượt 1 chạy bằng Claude vì Codex lỗi 401 (nên KHÔNG độc lập model với tác giả), kết luận Flawed 3/10 với 12 Critical về bản trước. Bản dựng lại này giữ các sửa theo phát hiện (mục 5); chưa chạy lượt 2.
**Period so sánh:** PoP 05–13/10/2026 (9 ngày liền kề) ở mức network × nước, kèm nền dài 22/09–04/10 cho Meta US. Mức creative không có PoP vì bộ creative đổi gần hết giữa hai kỳ (ngoại lệ: `Thỏ xem phim` Meta US so với chính nó). YoY: không có — tài khoản quảng cáo của sản phẩm mới mở 05/2025
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Meta/meta_creative_daily_AA_2026-10-14_2026-10-22.csv` (công cụ mới `scripts/meta_creative_daily_pull.py`: creative × nước × ngày, kèm video) · `.../Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` · `.../Paid Ads/Meta/meta_placement_daily_AA_2026-09-01_2026-10-20.csv` và `..._2026-10-05_2026-10-22.csv` · nhật ký thay đổi Meta (Graph API `activities`, 28/09–23/10) · `.../Paid Ads/TikTok/tiktok_{ad,geo,placement,platform}_daily_AA_2026-10-14_2026-10-22.csv` · `.../Paid Ads/TikTok/tiktok_geo_daily_AA_2026-04-01_2026-10-19.csv` · trạng thái campaign Meta và TikTok qua API ngày 23/10 · `.../Paid Ads/AppLovin/applovin_{campaign,creative,asset,playable}_daily_usd_AA.csv` · `.../Attribution/Singular/singular_campaign_daily_AA.csv` · `.../Paid Ads/Google Ads/google_ads_{campaign_daily,ad_performance}_7046230935_AA_2026-10-*.csv` · `.../ASO/App Store Connect/{ProductPageView,Install}/*_iOS_{AppReferrer,StoreSearch}_*.csv` · sổ độ phủ `.../Paid Ads/_pull_coverage.json` · bảng đầy đủ `products/AA/Audited/ua/creative_full_metrics_by_country_network_campaign_2026-10-14_2026-10-22.csv`
**Scope:** Mọi creative có chi trong 14–22/10/2026 trên 4 network (Meta · TikTok · AppLovin · Google Ads), chỉ campaign mục tiêu cài đặt. Cấu trúc: Nước → Network → Campaign → Creative; mỗi creative có số ngày chạy, thời gian chạy, chi, CPI, CPM, Impression, Click, CTR, Install; Meta thêm thời gian xem video, tỉ lệ xem 3 giây đầu, churn theo mốc video; TikTok thêm bộ chỉ số video. Đơn vị tiền gốc từng kênh, không cộng gộp: Meta và TikTok bằng ₫ (VND), AppLovin và Google Ads cũng giữ đơn vị nguồn (AppLovin USD; Google Ads ₫); quy đổi chỉ dùng để đặt cổng chi tiêu (25.870,01 ₫/USD, trung bình 9 ngày, nguồn `scripts/fx_rate.py`). Báo cáo theo yêu cầu cho cửa sổ 9 ngày, không phải báo cáo tuần chuẩn. Apple Search Ads không có creative nên không nằm trong phạm vi. Số install Meta và TikTok là số kênh tự báo; ngày 20–22/10 chưa chín (mục 5).

---

## 0. Chốt

- **Phạm vi:** 192 dòng creative × campaign có chi (39 Meta, 118 TikTok, 31 AppLovin, 4 Google Ads) ở 7 nước: US, ID, VN (Google), GB, AU, CA, IE (AppLovin). Mọi số theo từng nước × network; không xếp hạng kênh theo CPI.
- **US iOS:** Meta 8.685.591 ₫ → 180 install (CPI 48.253 ₫, CPM 203.672 ₫); TikTok 5.273.536 ₫ → 144 install (CPI 36.622 ₫, CPM 95.435 ₫); AppLovin 243,22 USD → 58 install. **ID:** Meta 797.901 ₫ → 183 install (CPI 4.360 ₫), dừng thủ công từ 19/10 theo nhật ký Meta.
- **`Thỏ xem phim` (Meta US, 70,3% chi Meta):** CPI 50.473 ₫ (14–22/10), 45.001 ₫ (14–19/10, đã chín) so với 32.707 ₫ (05–13/10). 05–13/10 là đoạn cao nhất của chuỗi; 01–03/10 (ngân sách campaign 400.000 → 1.000.000 ₫) campaign cũng rơi xuống mức tương đương. Nguyên nhân chưa xác định → giữ, không scale, mở adset thử (mục 4.2). Hook rate (≥3s/Impression) 26,7%, TG xem TB 4,0s, churn <3s 72%.
- **TikTok US:** chi cả tài khoản 300.079 → 943.286 ₫/ngày (×3,1) khi 4 campaign nhân bản mở trong 19–22/10; CPI 25.430 → 44.390 ₫; chi phí biên ≈ 68.064 ₫/install (khoảng 43.229–159.964). Khuyến nghị gom 4 campaign về một, trần 500.000 ₫/ngày.
- **Rủi ro lớn nhất:** install Meta/TikTok là số kênh tự báo và ngày 20–22/10 chưa chín (Meta ngày 20/10 tăng từ 9 lên 20 install giữa hai lần kéo cách nhau ~22 giờ) nên Δ ở cửa sổ 14–22/10 nghiêng về xấu hơn thực tế; mẫu install theo creative nhỏ; lượt kiểm đối kháng chạy bằng Claude.

---

## 1. Định nghĩa chỉ số

| Chỉ số | Công thức | Ghi chú |
|---|---|---|
| Ngày chạy | số ngày có chi hoặc có impression trong 14–22/10 | Tuổi campaign = số ngày từ ngày chi đầu tiên đến 22/10 |
| CPM | Chi ÷ Impression × 1.000 | Đơn vị tiền gốc của kênh |
| CTR | Click ÷ Impression | Click = tổng click kênh báo. Meta thêm Link click và CTR link (link click ÷ Impression) |
| CPI | Chi ÷ Install | Install do kênh tự báo (Meta, TikTok); AppLovin trùng Singular |
| CVR | Install ÷ Click | Click gồm mọi loại click kênh báo; với Meta install gồm cả view-through/ước lượng nên CVR có thể >100% ở mẫu nhỏ |
| Hook rate (Meta) | Lượt xem ≥3 giây ÷ Impression | Số thật của Meta (`actions[video_view]`), không phải proxy 2s |
| TG xem TB (Meta, TikTok) | trung bình giây xem trên mỗi lượt phát | Meta: `video_avg_time_watched`; TikTok: `average_video_play` |
| ThruPlay, Hold (Meta) | ThruPlay ÷ Impression; ThruPlay ÷ lượt xem ≥3s | ThruPlay = xem tới cuối hoặc ≥15 giây |
| Hook 2s, Xem 6s (TikTok) | Lượt xem 2s (6s) ÷ Video plays | TikTok trả hook 2s thật |
| Churn <mốc | 1 − (lượt xem tới mốc ÷ Video plays) | Tỉ lệ lượt phát rời trước mốc; mốc Meta: 3s, 25%, 50%, 75%, 100% độ dài video; mốc TikTok: 2s, 6s, 25%, 50%, 75%, 100% |
| Engaged view (TikTok) | Engaged views ÷ Video plays | Theo định nghĩa của TikTok |
| Đánh giá | nhãn theo số | `TẮT` · `GIỮ / SCALE` · `QUAN SÁT` · `CHỜ` · `THEO DÕI` · `[immaterial]` — luật ở mục 5 (Methodology) |

Dòng dưới 500 impression: các tỉ lệ video chỉ mang tính tham khảo. Churn gần 100% ở mẫu rất nhỏ là nhiễu, không phải tín hiệu.

---

## 2. Số tổng theo nước × network

| Nước | Network | Số campaign | Số creative | Ngày chạy (có chi) | Chi | Impression | CPM | Click | CTR | Install | CPI | CVR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| US | Meta (₫) | 3 | 23 | 9 | 8.685.591 | 42.645 | 203.672 | 935 | 2,19% | 180 | 48.253 | 19,3% |
| US | TikTok (₫) | 5 | 118 | 9 | 5.273.536 | 55.258 | 95.435 | 448 | 0,81% | 144 | 36.622 | 32,1% |
| US | AppLovin (USD) | 3 | 15 | 9 | 243,22 | 2.799 | 86,89 | 2.507 | 89,57% | 58 | 4,19 | 2,3% |
| GB | AppLovin (USD) | 1 | 4 | 8 | 26,82 | 1.014 | 26,45 | 897 | 88,46% | 24 | 1,12 | 2,7% |
| AU | AppLovin (USD) | 1 | 4 | 6 | 7,80 | 303 | 25,73 | 267 | 88,12% | 3 | 2,60 | 1,1% |
| CA | AppLovin (USD) | 1 | 4 | 8 | 6,49 | 189 | 34,36 | 174 | 92,06% | 3 | 2,16 | 1,7% |
| IE | AppLovin (USD) | 1 | 4 | 7 | 3,77 | 296 | 12,75 | 247 | 83,45% | 5 | 0,75 | 2,0% |
| ID | Meta (₫) | 2 | 16 | 6 | 797.901 | 85.266 | 9.358 | 695 | 0,82% | 183 | 4.360 | 26,3% |
| ID | Google Ads (₫) | 1 | 2 | 2 | 7.293 | 1.304 | 5.593 | 52 | 3,99% | 5 | 1.459 | 9,6% |
| VN | Google Ads (₫) | 1 | 2 | 2 | 2.585 | 271 | 9.540 | 12 | 4,43% | 1 | 2.585 | 8,3% |

Ghi chú: US × Meta gồm 3 campaign; ID × Meta gồm 2 campaign; Google Ads (Android) tính bằng ₫ theo bản xuất của kênh và dữ liệu chỉ tới 20/10. PoP (05–13/10 → 14–22/10): Meta US CPI 35.371 → 48.253 ₫ (+36,4%; 14–19/10 đã chín: 42.162 ₫), IPM 5,64 → 4,22; TikTok US CPI 31.424 → 36.622 ₫ nhưng kỳ 05–13/10 là cấu trúc campaign cũ (xem 4.2). AppLovin chạy từ 14/10 nên không có PoP; ngày 22/10 UTC của AppLovin còn có thể đổi (mốc ổn định 06:00 UTC ngày 23/10).

---

## 3. Chi tiết: Nước → Network → Campaign → Creative

Cột "Đánh giá" là nhãn theo số cho từng creative; quyết định cuối và hướng cải thiện ở mục 4. Mọi bảng sắp theo chi giảm dần.

### 3.1 US (iOS)

#### 3.1.1 Meta — US

Campaign đang ACTIVE tại 23/10 (API Meta): `US_AA_ios_anhdm_22/9`, `Test creative_AA_ios_huonglnq_15/10`, `US_AA_ios_huonglnq_22/10`; `AU_AA_ios_huonglnq_22/10` cũng ACTIVE (100.000 ₫/ngày) nhưng chưa có chi trong kỳ.

| Campaign | Trạng thái (23/10) | Ngân sách | Bắt đầu | Tuổi (ngày) | Ngày chạy trong kỳ | Chạy từ–đến | Chi | Impression | CPM | Click | CTR | Install | CPI | CVR | Số creative |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Test creative_AA_ios_huonglnq_15/10` | ACTIVE | adset: Naomii 100.000 · US_New 200.000 · US_Color peek 50.000 · ID_New 50.000 (PAUSED) | 15/10 | 8 | 8 | 15/10–22/10 | 1.602.430 | 6.876 | 233.047 | 156 | 2,27% | 38 | 42.169 | 24,4% | 16 |
| `US_AA_ios_anhdm_22/9` | ACTIVE | 800.000 ₫/ngày (API; log ghi 1.000.000 từ 02/10) | 22/09 | 31 | 9 | 14/10–22/10 | 7.073.237 | 35.727 | 197.980 | 777 | 2,17% | 142 | 49.812 | 18,3% | 5 |
| `US_AA_ios_huonglnq_22/10` | ACTIVE | 100.000 ₫/ngày | 22/10 | 1 | 1 | 22/10 | 9.924 | 42 | 236.286 | 2 | 4,76% | 0 | — | 0,0% | 2 |

##### Campaign `US_AA_ios_anhdm_22/9` — 5 creative

**Hiệu suất**

| Creative | AdSet | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Link click | CTR link | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 6.662.439 | 33.829 | 196.945 | 741 | 2,19% | 527 | 1,56% | 132 | 50.473 | 17,8% | TẮT |
| `Chó sofa` | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 316.916 | 1.446 | 219.167 | 28 | 1,94% | 18 | 1,24% | 8 | 39.614 | 28,6% | [immaterial] |
| `Mèo đêm` | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 66.248 | 305 | 217.207 | 7 | 2,30% | 6 | 1,97% | 1 | 66.248 | 14,3% | [immaterial] |
| `Chó 2` | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 25.720 | 138 | 186.377 | 1 | 0,72% | 1 | 0,72% | 1 | 25.720 | 100,0% | [immaterial] |
| `Gấu xanh` | Naomii | 3 | 14/10–21/10 | dừng sau 21/10 | 1.914 | 9 | 212.667 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |

**Video** (đếm trên lượt phát)

| Creative | Ngày chạy | Video plays | Plays/Impr | Xem ≥3s | Hook rate (≥3s/Impr) | TG xem TB (s) | ThruPlay | ThruPlay/Impr | Hold (ThruPlay/≥3s) | Churn <3s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 9 | 32.598 | 96% | 9.025 | 26,7% | 4,0 | 2.274 | 6,7% | 25,2% | 72% | 85% | 92% | 94% | 96% |
| `Chó sofa` | 9 | 1.375 | 95% | 573 | 39,6% | 5,2 | 130 | 9,0% | 22,7% | 58% | 80% | 89% | 92% | 96% |
| `Mèo đêm` | 9 | 80 | 26% | 19 | 6,2% | 3,1 | 4 | 1,3% | 21,1% | 76% | 85% | 94% | 96% | 98% |
| `Chó 2` | 9 | 119 | 86% | 33 | 23,9% | 3,5 | 7 | 5,1% | 21,2% | 72% | 83% | 93% | 96% | 99% |
| `Gấu xanh` | 3 | 9 | 100% | 3 | 33,3% | 2,2 | 0 | 0,0% | 0,0% | 67% | 100% | 100% | 100% | 100% |

##### Campaign `Test creative_AA_ios_huonglnq_15/10` — 16 creative

**Hiệu suất**

| Creative | AdSet | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Link click | CTR link | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Cat 2` | US_New | 6 | 16/10–21/10 | dừng sau 21/10 | 393.797 | 1.706 | 230.831 | 41 | 2,40% | 38 | 2,23% | 18 | 21.878 | 43,9% | QUAN SÁT (chờ lặp lại) |
| `Thỏ xem phim` | Naomii | 8 | 15/10–22/10 | chạy 22/10 | 283.337 | 1.271 | 222.924 | 28 | 2,20% | 24 | 1,89% | 8 | 35.417 | 28,6% | [immaterial] |
| `Brush 2` | US_New | 4 | 19/10–22/10 | chạy 22/10 | 264.234 | 1.039 | 254.316 | 24 | 2,31% | 15 | 1,44% | 0 | — | 0,0% | [immaterial] |
| `Gấu đọc sách` | US_New | 5 | 16/10–22/10 | chạy 22/10 | 225.547 | 1.027 | 219.617 | 14 | 1,36% | 8 | 0,78% | 2 | 112.774 | 14,3% | [immaterial] |
| `Chó 2` | Naomii | 8 | 15/10–22/10 | chạy 22/10 | 169.927 | 735 | 231.193 | 18 | 2,45% | 12 | 1,63% | 4 | 42.482 | 22,2% | [immaterial] |
| `Mèo đêm` | Naomii | 7 | 16/10–22/10 | chạy 22/10 | 59.295 | 210 | 282.357 | 8 | 3,81% | 9 | 4,29% | 5 | 11.859 | 62,5% | [immaterial] |
| `Color peek` | US_Color peek | 1 | 22/10 | chạy 22/10 | 58.916 | 249 | 236.610 | 7 | 2,81% | 3 | 1,20% | 1 | 58.916 | 14,3% | [immaterial] |
| `Brush` | US_New | 4 | 19/10–22/10 | chạy 22/10 | 56.306 | 260 | 216.562 | 7 | 2,69% | 6 | 2,31% | 0 | — | 0,0% | [immaterial] |
| `Naomi's Collection` | Naomii | 8 | 15/10–22/10 | chạy 22/10 | 29.790 | 85 | 350.471 | 6 | 7,06% | 5 | 5,88% | 0 | — | 0,0% | [immaterial] |
| `Thỏ ngủ` | Naomii | 6 | 17/10–22/10 | chạy 22/10 | 23.625 | 108 | 218.750 | 1 | 0,93% | 1 | 0,93% | 0 | — | 0,0% | [immaterial] |
| `Chó sofa` | Naomii | 7 | 15/10–22/10 | chạy 22/10 | 9.036 | 45 | 200.800 | 2 | 4,44% | 1 | 2,22% | 0 | — | 0,0% | [immaterial] |
| `Cối xay gió` | Naomii | 6 | 15/10–22/10 | chạy 22/10 | 8.968 | 46 | 194.957 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Christmas_New` | US_New | 4 | 19/10–22/10 | chạy 22/10 | 8.611 | 43 | 200.256 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Cat` | US_New | 4 | 19/10–22/10 | chạy 22/10 | 7.438 | 32 | 232.438 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Timelapse` | US_New | 4 | 18/10–22/10 | chạy 22/10 | 3.500 | 19 | 184.211 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Pink house 2` | Naomii | 1 | 20/10 | dừng sau 20/10 | 103 | 1 | 103.000 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |

**Video** (đếm trên lượt phát)

| Creative | Ngày chạy | Video plays | Plays/Impr | Xem ≥3s | Hook rate (≥3s/Impr) | TG xem TB (s) | ThruPlay | ThruPlay/Impr | Hold (ThruPlay/≥3s) | Churn <3s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Cat 2` | 6 | 1.642 | 96% | 616 | 36,1% | 5,6 | 175 | 10,3% | 28,4% | 62% | 79% | 88% | 91% | 94% |
| `Thỏ xem phim` | 8 | 1.221 | 96% | 423 | 33,3% | 6,6 | 111 | 8,7% | 26,2% | 65% | 81% | 89% | 92% | 94% |
| `Brush 2` | 4 | 985 | 95% | 252 | 24,3% | 3,4 | 42 | 4,0% | 16,7% | 74% | 81% | 91% | 96% | 97% |
| `Gấu đọc sách` | 5 | 848 | 83% | 329 | 32,0% | 4,0 | 38 | 3,7% | 11,6% | 61% | 86% | 96% | 97% | 98% |
| `Chó 2` | 8 | 698 | 95% | 232 | 31,6% | 5,8 | 65 | 8,8% | 28,0% | 67% | 82% | 90% | 92% | 95% |
| `Mèo đêm` | 7 | 14 | 7% | 4 | 1,9% | 3,6 | 0 | 0,0% | 0,0% | 71% | 79% | 86% | 100% | 100% |
| `Color peek` | 1 | 235 | 94% | 65 | 26,1% | 11,0 | 8 | 3,2% | 12,3% | 72% | 86% | 93% | 97% | 99% |
| `Brush` | 4 | 132 | 51% | 44 | 16,9% | 3,1 | 2 | 0,8% | 4,5% | 67% | 90% | 98% | 98% | 100% |
| `Naomi's Collection` | 8 | 28 | 33% | 8 | 9,4% | 5,1 | 3 | 3,5% | 37,5% | 71% | 82% | 86% | 96% | 96% |
| `Thỏ ngủ` | 6 | 106 | 98% | 33 | 30,6% | 4,1 | 9 | 8,3% | 27,3% | 69% | 82% | 91% | 92% | 96% |
| `Chó sofa` | 7 | 42 | 93% | 11 | 24,4% | 3,0 | 2 | 4,4% | 18,2% | 74% | 88% | 93% | 98% | 100% |
| `Cối xay gió` | 6 | 44 | 96% | 14 | 30,4% | 3,1 | 1 | 2,2% | 7,1% | 68% | 89% | 98% | 98% | 98% |
| `Christmas_New` | 4 | 41 | 95% | 7 | 16,3% | 2,6 | 1 | 2,3% | 14,3% | 83% | 93% | 98% | 98% | 98% |
| `Cat` | 4 | 16 | 50% | 4 | 12,5% | 1,9 | 0 | 0,0% | 0,0% | 75% | 100% | 100% | 100% | 100% |
| `Timelapse` | 4 | 6 | 32% | 1 | 5,3% | 5,7 | 1 | 5,3% | 100,0% | 83% | 83% | 83% | 83% | 83% |
| `Pink house 2` | 1 | 1 | 100% | 0 | 0,0% | 2,0 | 0 | 0,0% | — | 100% | 100% | 100% | 100% | 100% |

##### Campaign `US_AA_ios_huonglnq_22/10` — 2 creative

**Hiệu suất**

| Creative | AdSet | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Link click | CTR link | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | Naomii | 1 | 22/10 | chạy 22/10 | 9.693 | 40 | 242.325 | 2 | 5,00% | 1 | 2,50% | 0 | — | 0,0% | [immaterial] |
| `Mèo đêm` | Naomii | 1 | 22/10 | chạy 22/10 | 231 | 2 | 115.500 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |

**Video** (đếm trên lượt phát)

| Creative | Ngày chạy | Video plays | Plays/Impr | Xem ≥3s | Hook rate (≥3s/Impr) | TG xem TB (s) | ThruPlay | ThruPlay/Impr | Hold (ThruPlay/≥3s) | Churn <3s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 1 | 36 | 90% | 14 | 35,0% | 5,0 | 3 | 7,5% | 21,4% | 61% | 83% | 89% | 92% | 92% |
| `Mèo đêm` | 1 | 0 | 0% | 0 | 0,0% | — | 0 | 0,0% | — | — | — | — | — | — |

#### 3.1.2 TikTok — US

Toàn bộ chi TikTok trong kỳ nằm ở US, iPhone (28 ₫ trên 5.273.536 ₫ là UNKNOWN), 100% placement TikTok (không có Pangle/TopBuzz có chi) — nên hook và retention so sánh được giữa các ad. Phân loại ad theo identity: tên ad có hashtag = Spark Ads (bài đăng được ủy quyền: `AUTH_CODE` hoặc `BC_AUTH_TT`), tên ad là tên file = video tải lên (`TT_USER`); kiểm chéo 12 ad_id: khớp 12/12. Campaign `US_AA_ios_anhdm_28/9` ở DISABLE từ 12/10 10:36:47 (không có chi trong kỳ).

| Campaign | Trạng thái (23/10) | Ngân sách | Bắt đầu | Tuổi (ngày) | Ngày chạy trong kỳ | Chạy từ–đến | Chi | Impression | CPM | Click | CTR | Install | CPI | CVR | Số creative |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `US_AA_ios_huonglnq_12/10` | ENABLE | không đặt ở campaign | 12/10 | 11 | 9 | 14/10–22/10 | 3.503.381 | 38.814 | 90.261 | 335 | 0,86% | 108 | 32.439 | 32,2% | 88 |
| `US_AA_ios_huonglnq_19/10` | DISABLE (modify_time 20/10 07:58:11) | — | 19/10 | 4 | 2 | 19/10–20/10 | 634.523 | 6.160 | 103.007 | 33 | 0,54% | 9 | 70.503 | 27,3% | 9 |
| `US_AA_ios_huonglnq_20/10` | ENABLE | 200.000 ₫/ngày (dynamic) | 20/10 | 3 | 3 | 20/10–22/10 | 600.635 | 6.770 | 88.720 | 52 | 0,77% | 17 | 35.331 | 32,7% | 7 |
| `US_AA_ios_huonglnq_21/10` | ENABLE | 200.000 ₫/ngày (dynamic) | 21/10 | 2 | 2 | 21/10–22/10 | 392.014 | 2.355 | 166.460 | 19 | 0,81% | 6 | 65.336 | 31,6% | 3 |
| `US_AA_ios_huonglnq_22/10` | ENABLE | 200.000 ₫/ngày (dynamic) | 22/10 | 1 | 1 | 22/10 | 142.983 | 1.159 | 123.368 | 9 | 0,78% | 4 | 35.746 | 44,4% | 11 |

##### Campaign `US_AA_ios_huonglnq_12/10` — 88 creative

**Hiệu suất**

| Creative (ad name · 4 số cuối ad_id) | Loại | AdGroup | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `create more than consume: day 1 checked…` ·5793 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 614.317 | 4.318 | 142.269 | 64 | 1,48% | 22 | 27.924 | 34,4% | THEO DÕI (chưa phân biệt) |
| `Nail Design but on my ipad 😆 #naomiicol…` ·2978 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 526.351 | 4.555 | 115.555 | 41 | 0,90% | 14 | 37.596 | 34,1% | THEO DÕI (chưa phân biệt) |
| `Give me your feedback—does it look too …` ·1698 | Spark | Naomii | 5 | 18/10–22/10 | chạy 22/10 | 310.553 | 2.188 | 141.935 | 32 | 1,46% | 7 | 44.365 | 21,9% | THEO DÕI (chưa đủ chi) |
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·8193 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 309.715 | 4.425 | 69.992 | 32 | 0,72% | 10 | 30.972 | 31,2% | THEO DÕI (chưa đủ chi) |
| `artasy_video (1)_GiLIJnxX.mp4_Timelapse` ·0529 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 257.607 | 3.240 | 79.508 | 15 | 0,46% | 4 | 64.402 | 26,7% | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·3538 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 157.356 | 986 | 159.590 | 12 | 1,22% | 4 | 39.339 | 33,3% | [immaterial] |
| `Save it for later coloring page 🥰✨ #art…` ·9169 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 136.458 | 803 | 169.935 | 13 | 1,62% | 5 | 27.292 | 38,5% | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·3138 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 136.128 | 910 | 149.591 | 13 | 1,43% | 9 | 15.125 | 69,2% | QUAN SÁT (chờ lặp lại) |
| `create more than consume: day 1 checked…` ·5650 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 74.996 | 528 | 142.038 | 7 | 1,33% | 1 | 74.996 | 14,3% | [immaterial] |
| `artasy_video_BLeVTSaR.mp4_All` ·2146 | Upload | Naomii | 4 | 19/10–22/10 | chạy 22/10 | 67.149 | 2.300 | 29.195 | 13 | 0,57% | 5 | 13.430 | 38,5% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·2353 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 65.317 | 1.176 | 55.542 | 10 | 0,85% | 3 | 21.772 | 30,0% | [immaterial] |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·9329 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 64.518 | 981 | 65.768 | 4 | 0,41% | 0 | — | 0,0% | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·4050 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 62.023 | 372 | 166.728 | 5 | 1,34% | 3 | 20.674 | 60,0% | [immaterial] |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·1154 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 61.475 | 837 | 73.447 | 5 | 0,60% | 1 | 61.475 | 20,0% | [immaterial] |
| `Full pic in cmt @naomii.coloring #color…` ·7746 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 53.235 | 796 | 66.878 | 6 | 0,75% | 3 | 17.745 | 50,0% | [immaterial] |
| `Nail Design but on my ipad 😆 #naomiicol…` ·3169 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 52.300 | 577 | 90.641 | 5 | 0,87% | 3 | 17.433 | 60,0% | [immaterial] |
| `App name: Artasy #coloring #coloringboo…` ·2146 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 44.857 | 691 | 64.916 | 10 | 1,45% | 4 | 11.214 | 40,0% | [immaterial] |
| `artasy_video (1)_GiLIJnxX.mp4_All` ·0850 | Upload | Naomii | 4 | 19/10–22/10 | chạy 22/10 | 42.945 | 1.177 | 36.487 | 7 | 0,59% | 1 | 42.945 | 14,3% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·3521 | Upload | Creative test 16/10 | 4 | 19/10–22/10 | chạy 22/10 | 42.591 | 738 | 57.711 | 6 | 0,81% | 0 | — | 0,0% | [immaterial] |
| `19_10_hzF9PvO5.mov_All` ·8114 | Upload | Naomii | 3 | 20/10–22/10 | chạy 22/10 | 37.086 | 521 | 71.182 | 5 | 0,96% | 0 | — | 0,0% | [immaterial] |
| `19_10 (1)_URvrXGHw.mov_All` ·7506 | Upload | Naomii | 3 | 20/10–22/10 | chạy 22/10 | 33.781 | 422 | 80.050 | 2 | 0,47% | 0 | — | 0,0% | [immaterial] |
| `Late night coloring with me 🌙 * My Ipad…` ·3314 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 32.362 | 222 | 145.775 | 2 | 0,90% | 0 | — | 0,0% | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·0002 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 32.056 | 179 | 179.084 | 1 | 0,56% | 1 | 32.056 | 100,0% | [immaterial] |
| `late night page again ✨ #coloring #colo…` ·3170 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 30.255 | 260 | 116.365 | 3 | 1,15% | 0 | — | 0,0% | [immaterial] |
| `This feels like doing nothing… in a goo…` ·6994 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 27.217 | 591 | 46.052 | 5 | 0,85% | 2 | 13.608 | 40,0% | [immaterial] |
| `this is your sign to start creating mor…` ·7713 | Spark | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 26.179 | 530 | 49.394 | 5 | 0,94% | 1 | 26.179 | 20,0% | [immaterial] |
| `Didn’t think coloring can be so much fu…` ·3010 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 20.738 | 153 | 135.542 | 1 | 0,65% | 0 | — | 0,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·9890 | Upload | Naomii | 4 | 19/10–22/10 | chạy 22/10 | 20.252 | 983 | 20.602 | 2 | 0,20% | 0 | — | 0,0% | [immaterial] |
| `artasy_video (2)_LSK8aq2b.mp4_All` ·0882 | Upload | Naomii | 4 | 19/10–22/10 | chạy 22/10 | 18.511 | 536 | 34.535 | 3 | 0,56% | 1 | 18.511 | 33,3% | [immaterial] |
| `#artasy #ipadapps #coloringapp _All` ·4081 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 11.653 | 136 | 85.684 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·9922 | Upload | Naomii | 4 | 19/10–22/10 | chạy 22/10 | 10.824 | 443 | 24.433 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `like omg…so obsessed #coloringbook #art…` ·4802 | Spark | Naomii | 9 | 14/10–22/10 | chạy 22/10 | 10.436 | 110 | 94.873 | 1 | 0,91% | 0 | — | 0,0% | [immaterial] |
| `Save it for later coloring page 🥰✨ #art…` ·8289 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 9.318 | 56 | 166.393 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·3473 | Upload | Naomii | 7 | 14/10–22/10 | chạy 22/10 | 8.641 | 198 | 43.641 | 1 | 0,51% | 1 | 8.641 | 100,0% | [immaterial] |
| `If you’re trying to heal yourself… try …` ·1730 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 8.505 | 49 | 173.571 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·2945 | Upload | Naomii | 6 | 14/10–22/10 | chạy 22/10 | 7.242 | 252 | 28.738 | 1 | 0,40% | 1 | 7.242 | 100,0% | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·2497 | Upload | Naomii | 2 | 14/10–15/10 | dừng sau 15/10 | 6.978 | 281 | 24.833 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·9457 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 6.699 | 245 | 27.343 | 1 | 0,41% | 1 | 6.699 | 100,0% | [immaterial] |
| `quit doomscrolling & start being creati…` ·4834 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 6.580 | 33 | 199.394 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Just slowly building a hobby that makes…` ·0977 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 6.225 | 46 | 135.326 | 1 | 2,17% | 0 | — | 0,0% | [immaterial] |
| `Trust meee, I can’t stop coloring this …` ·5682 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 5.703 | 45 | 126.733 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Auto-generated-Add_Text_Sticker_Retriev…` ·0481 | Upload | Naomii | 2 | 14/10–15/10 | dừng sau 15/10 | 5.187 | 199 | 26.065 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `late night page again ✨ #coloring #colo…` ·1010 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 5.163 | 35 | 147.514 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book App-Music_R…` ·6370 | Upload | Naomii | 2 | 14/10–15/10 | dừng sau 15/10 | 3.932 | 252 | 15.603 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·1489 | Upload | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 3.751 | 156 | 24.045 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `If you’re trying to heal yourself… try …` ·6097 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 3.187 | 21 | 151.762 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `HLF2 (2)_cXTsVGbo.mp4_All` ·2993 | Upload | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 3.070 | 30 | 102.333 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `What do you wanna learn next with ARTAS…` ·2562 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 2.384 | 17 | 140.235 | 1 | 5,88% | 0 | — | 0,0% | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·4721 | Upload | Naomii | 2 | 14/10–15/10 | dừng sau 15/10 | 2.292 | 24 | 95.500 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Late night coloring with me 🌙 * My Ipad…` ·7745 | Spark | Naomii | 7 | 14/10–22/10 | chạy 22/10 | 1.649 | 18 | 91.611 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Trust meee, I can’t stop coloring this …` ·0049 | Spark | Naomii | 2 | 15/10–16/10 | dừng sau 16/10 | 1.548 | 14 | 110.571 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `pov begin your childhood hobby in your …` ·8257 | Spark | Naomii | 3 | 15/10–22/10 | chạy 22/10 | 1.528 | 8 | 191.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `If you’re trying to heal yourself… try …` ·3138 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 1.472 | 11 | 133.818 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy (Mobile Coloring Book)-New_Hook-…` ·4562 | Upload | Naomii | 4 | 14/10–17/10 | dừng sau 17/10 | 1.320 | 26 | 50.769 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `like omg…so obsessed #coloringbook #art…` ·4290 | Spark | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 1.079 | 12 | 89.917 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `like omg…so obsessed #coloringbook #art…` ·3106 | Spark | Naomii | 2 | 15/10–16/10 | dừng sau 16/10 | 963 | 8 | 120.375 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `pov you finally stick with one healthy …` ·3201 | Spark | Naomii | 2 | 15/10–16/10 | dừng sau 16/10 | 717 | 5 | 143.400 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `brainrot_vid3.mp4_All` ·9905 | Upload | Naomii | 3 | 14/10–16/10 | dừng sau 16/10 | 688 | 9 | 76.444 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `To all my girls out there #coloring #co…` ·2961 | Spark | Naomii | 2 | 14/10–17/10 | dừng sau 17/10 | 643 | 6 | 107.167 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Digital Coloring Book App…` ·1009 | Upload | Naomii | 4 | 14/10–22/10 | chạy 22/10 | 605 | 12 | 50.417 | 0 | 0,00% | 1 | 605 | — | [immaterial] |
| `Learn how to color through COLOR PEAK i…` ·2530 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 586 | 7 | 83.714 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `pov begin your childhood hobby in your …` ·5825 | Spark | Naomii | 1 | 15/10 | dừng sau 15/10 | 559 | 4 | 139.750 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Late night cozy coloring on my ipad 🐱⛈️…` ·2226 | Spark | Naomii | 3 | 15/10–22/10 | chạy 22/10 | 415 | 3 | 138.333 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Just slowly building a hobby that makes…` ·7714 | Spark | Naomii | 2 | 14/10–16/10 | dừng sau 16/10 | 340 | 2 | 170.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `HLF1 (2)_aZQBHFMo.mp4_All` ·0978 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 287 | 2 | 143.500 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Late night cozy coloring on my ipad 🐱⛈️…` ·3586 | Spark | Naomii | 2 | 16/10–22/10 | chạy 22/10 | 287 | 4 | 71.750 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `HLF4 (2)_q46Rgxj9.mp4_All` ·9457 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 230 | 3 | 76.667 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `CT_VW_01_tVvP2Qc0.mp4_All` ·4146 | Upload | Naomii | 3 | 20/10–22/10 | chạy 22/10 | 225 | 8 | 28.125 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `SER_2_ycsDMeTw.mp4_All` ·3761 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 223 | 2 | 111.500 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `POVR_1_KdTkfeVn.mp4_All` ·4594 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 205 | 4 | 51.250 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·4049 | Upload | Naomii | 1 | 15/10 | dừng sau 15/10 | 195 | 1 | 195.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `For those days you don’t want to talk t…` ·1905 | Spark | Naomii | 3 | 16/10–19/10 | dừng sau 19/10 | 177 | 3 | 59.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·7442 | Upload | Naomii | 2 | 14/10–16/10 | dừng sau 16/10 | 165 | 2 | 82.500 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `VWR_1_aGLJ9o4m.mp4_All` ·3458 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 151 | 1 | 151.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·5330 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 135 | 2 | 67.500 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `#artasy #ipadapps #coloringapp _All` ·9137 | Spark | Naomii | 1 | 20/10 | dừng sau 20/10 | 125 | 1 | 125.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `VWF_2 (1)_DaRcVbJk.mp4_All` ·4530 | Upload | Naomii | 2 | 14/10–17/10 | dừng sau 17/10 | 110 | 2 | 55.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·3458 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 105 | 1 | 105.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `POVR_2 (1)_ePizxWvn.mp4_All` ·0561 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 91 | 1 | 91.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `vid 3.mp4_All` ·8961 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 89 | 1 | 89.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·6209 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 82 | 1 | 82.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `HLC1_2zwoZyH9.mp4_All` ·8241 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 74 | 1 | 74.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·8321 | Upload | Naomii | 1 | 19/10 | dừng sau 19/10 | 63 | 1 | 63.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·2514 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 60 | 1 | 60.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Vid 2.2 (1)_1wVLT9zq.mp4_All` ·4178 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 40 | 1 | 40.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `HLF3 (2)_gJ1C7oXs.mp4_All` ·9489 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 31 | 1 | 31.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·6177 | Upload | Naomii | 1 | 22/10 | chạy 22/10 | 19 | 1 | 19.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Artasy - Cozy Coloring Book (App)-Music…` ·5298 | Upload | Naomii | 1 | 14/10 | dừng sau 14/10 | 2 | 1 | 2.000 | 0 | 0,00% | 0 | — | — | [immaterial] |

**Bộ chỉ số video**

| Creative (ad name · 4 số cuối ad_id) | Loại | Ngày chạy | Video plays | Hook 2s (2s/plays) | Xem 6s (6s/plays) | TG xem TB (s) | Engaged view/plays | Churn <2s | Churn <6s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `create more than consume: day 1 checked…` ·5793 | Spark | 9 | 4.246 | 18,8% | 7,2% | 2,4 | 7,5% | 81% | 93% | 88% | 94% | 95% | 96% |
| `Nail Design but on my ipad 😆 #naomiicol…` ·2978 | Spark | 9 | 4.522 | 25,5% | 10,9% | 2,7 | 11,4% | 74% | 89% | 93% | 97% | 98% | 100% |
| `Give me your feedback—does it look too …` ·1698 | Spark | 5 | 2.166 | 26,4% | 9,5% | 2,7 | 10,2% | 74% | 90% | 91% | 95% | 97% | 98% |
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·8193 | Upload | 4 | 4.380 | 16,3% | 4,3% | 1,6 | 4,7% | 84% | 96% | 95% | 97% | 99% | 99% |
| `artasy_video (1)_GiLIJnxX.mp4_Timelapse` ·0529 | Upload | 4 | 3.199 | 16,8% | 3,8% | 1,8 | 4,4% | 83% | 96% | 95% | 98% | 99% | 99% |
| `Late night coloring with me * My Ipad: …` ·3538 | Spark | 9 | 967 | 33,6% | 15,1% | 3,9 | 15,4% | 66% | 85% | 89% | 95% | 98% | 99% |
| `Save it for later coloring page 🥰✨ #art…` ·9169 | Spark | 9 | 789 | 34,9% | 14,6% | 3,6 | 15,1% | 65% | 85% | 88% | 94% | 96% | 98% |
| `Late night coloring with me * My Ipad: …` ·3138 | Spark | 9 | 886 | 32,1% | 14,8% | 3,5 | 15,7% | 68% | 85% | 90% | 95% | 98% | 99% |
| `create more than consume: day 1 checked…` ·5650 | Spark | 3 | 522 | 17,6% | 5,2% | 1,8 | 5,7% | 82% | 95% | 89% | 96% | 97% | 98% |
| `artasy_video_BLeVTSaR.mp4_All` ·2146 | Upload | 4 | 2.285 | 14,0% | 3,3% | 1,4 | 3,5% | 86% | 97% | 96% | 98% | 99% | 100% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·2353 | Upload | 4 | 1.159 | 13,4% | 3,4% | 1,7 | 3,8% | 87% | 97% | 99% | 99% | 99% | 100% |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·9329 | Upload | 4 | 959 | 20,8% | 5,0% | 2,0 | 5,2% | 79% | 95% | 96% | 98% | 99% | 99% |
| `Late night coloring with me * My Ipad: …` ·4050 | Spark | 9 | 365 | 27,7% | 11,2% | 2,5 | 11,2% | 72% | 89% | 91% | 96% | 98% | 100% |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·1154 | Upload | 4 | 821 | 14,0% | 2,4% | 1,8 | 2,8% | 86% | 98% | 97% | 98% | 99% | 99% |
| `Full pic in cmt @naomii.coloring #color…` ·7746 | Spark | 9 | 789 | 22,8% | 7,7% | 2,5 | 8,2% | 77% | 92% | 93% | 97% | 98% | 99% |
| `Nail Design but on my ipad 😆 #naomiicol…` ·3169 | Spark | 9 | 565 | 26,2% | 10,8% | 2,7 | 11,0% | 74% | 89% | 93% | 97% | 98% | 99% |
| `App name: Artasy #coloring #coloringboo…` ·2146 | Spark | 9 | 682 | 26,0% | 7,5% | 2,2 | 7,9% | 74% | 93% | 95% | 98% | 99% | 100% |
| `artasy_video (1)_GiLIJnxX.mp4_All` ·0850 | Upload | 4 | 1.161 | 13,4% | 3,1% | 1,4 | 3,4% | 87% | 97% | 96% | 99% | 99% | 99% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·3521 | Upload | 4 | 720 | 11,1% | 3,3% | 2,0 | 3,8% | 89% | 97% | 98% | 99% | 99% | 99% |
| `19_10_hzF9PvO5.mov_All` ·8114 | Upload | 3 | 515 | 19,6% | 8,0% | 2,2 | 8,5% | 80% | 92% | 91% | 96% | 98% | 99% |
| `19_10 (1)_URvrXGHw.mov_All` ·7506 | Upload | 3 | 419 | 22,9% | 5,5% | 1,9 | 5,7% | 77% | 95% | 96% | 99% | 99% | 100% |
| `Late night coloring with me 🌙 * My Ipad…` ·3314 | Spark | 3 | 218 | 32,6% | 11,0% | 3,6 | 11,5% | 67% | 89% | 90% | 95% | 95% | 99% |
| `Late night coloring with me * My Ipad: …` ·0002 | Spark | 3 | 177 | 31,6% | 15,8% | 3,1 | 15,3% | 68% | 84% | 92% | 95% | 98% | 99% |
| `late night page again ✨ #coloring #colo…` ·3170 | Spark | 9 | 258 | 31,0% | 8,9% | 2,7 | 9,7% | 69% | 91% | 91% | 94% | 95% | 98% |
| `This feels like doing nothing… in a goo…` ·6994 | Spark | 9 | 586 | 26,8% | 5,6% | 2,1 | 6,8% | 73% | 94% | 93% | 97% | 98% | 99% |
| `this is your sign to start creating mor…` ·7713 | Spark | 6 | 526 | 16,3% | 4,0% | 1,7 | 4,2% | 84% | 96% | 91% | 96% | 98% | 99% |
| `Didn’t think coloring can be so much fu…` ·3010 | Spark | 3 | 149 | 26,2% | 8,7% | 2,9 | 8,7% | 74% | 91% | 92% | 95% | 97% | 99% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·9890 | Upload | 4 | 976 | 9,0% | 1,8% | 1,3 | 2,0% | 91% | 98% | 99% | 100% | 100% | 100% |
| `artasy_video (2)_LSK8aq2b.mp4_All` ·0882 | Upload | 4 | 529 | 13,6% | 2,3% | 1,7 | 2,6% | 86% | 98% | 97% | 99% | 99% | 100% |
| `#artasy #ipadapps #coloringapp _All` ·4081 | Spark | 9 | 135 | 22,2% | 7,4% | 2,1 | 6,7% | 78% | 93% | 95% | 97% | 99% | 100% |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·9922 | Upload | 4 | 435 | 14,7% | 3,2% | 1,5 | 3,2% | 85% | 97% | 98% | 99% | 100% | 100% |
| `like omg…so obsessed #coloringbook #art…` ·4802 | Spark | 9 | 111 | 27,9% | 7,2% | 2,5 | 7,2% | 72% | 93% | 94% | 97% | 97% | 98% |
| `Save it for later coloring page 🥰✨ #art…` ·8289 | Spark | 3 | 56 | 37,5% | 14,3% | 3,7 | 17,9% | 62% | 86% | 86% | 91% | 93% | 98% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·3473 | Upload | 7 | 195 | 29,7% | 6,7% | 2,0 | 6,2% | 70% | 93% | 90% | 97% | 99% | 99% |
| `If you’re trying to heal yourself… try …` ·1730 | Spark | 3 | 48 | 43,8% | 4,2% | 2,5 | 4,2% | 56% | 96% | 98% | 98% | 98% | 98% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·2945 | Upload | 6 | 245 | 5,3% | 1,2% | 1,2 | 1,2% | 95% | 99% | 99% | 99% | 99% | 100% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·2497 | Upload | 2 | 277 | 10,8% | 1,4% | 1,4 | 1,8% | 89% | 99% | 97% | 99% | 100% | 99% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·9457 | Upload | 1 | 242 | 7,4% | 2,1% | 1,2 | 2,1% | 93% | 98% | 98% | 99% | 100% | 100% |
| `quit doomscrolling & start being creati…` ·4834 | Spark | 3 | 32 | 40,6% | 12,5% | 4,1 | 12,5% | 59% | 88% | 84% | 88% | 88% | 88% |
| `Just slowly building a hobby that makes…` ·0977 | Spark | 3 | 43 | 27,9% | 11,6% | 3,3 | 11,6% | 72% | 88% | 88% | 93% | 95% | 95% |
| `Trust meee, I can’t stop coloring this …` ·5682 | Spark | 3 | 45 | 17,8% | 6,7% | 2,1 | 4,4% | 82% | 93% | 93% | 96% | 96% | 98% |
| `Auto-generated-Add_Text_Sticker_Retriev…` ·0481 | Upload | 2 | 197 | 6,6% | 2,5% | 1,1 | 2,5% | 93% | 97% | 98% | 99% | 99% | 100% |
| `late night page again ✨ #coloring #colo…` ·1010 | Spark | 3 | 35 | 28,6% | 11,4% | 3,1 | 11,4% | 71% | 89% | 89% | 94% | 94% | 100% |
| `Artasy - Cozy Coloring Book App-Music_R…` ·6370 | Upload | 2 | 251 | 26,3% | 4,8% | 2,0 | 4,8% | 74% | 95% | 94% | 97% | 98% | 99% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·1489 | Upload | 3 | 154 | 32,5% | 7,1% | 2,2 | 6,5% | 68% | 93% | 92% | 95% | 97% | 99% |
| `If you’re trying to heal yourself… try …` ·6097 | Spark | 3 | 20 | 50,0% | 25,0% | 4,6 | 30,0% | 50% | 75% | 80% | 90% | 95% | 95% |
| `HLF2 (2)_cXTsVGbo.mp4_All` ·2993 | Upload | 3 | 30 | 33,3% | 3,3% | 1,7 | 3,3% | 67% | 97% | 97% | 100% | 100% | 100% |
| `What do you wanna learn next with ARTAS…` ·2562 | Spark | 1 | 17 | 23,5% | 0,0% | 1,6 | 5,9% | 76% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·4721 | Upload | 2 | 23 | 30,4% | 13,0% | 3,0 | 17,4% | 70% | 87% | 78% | 91% | 91% | 100% |
| `Late night coloring with me 🌙 * My Ipad…` ·7745 | Spark | 7 | 17 | 23,5% | 0,0% | 1,6 | 5,9% | 76% | 100% | 100% | 100% | 100% | 100% |
| `Trust meee, I can’t stop coloring this …` ·0049 | Spark | 2 | 14 | 21,4% | 0,0% | 1,3 | 0,0% | 79% | 100% | 100% | 100% | 100% | 100% |
| `pov begin your childhood hobby in your …` ·8257 | Spark | 3 | 8 | 12,5% | 0,0% | 1,4 | 0,0% | 88% | 100% | 100% | 100% | 100% | 100% |
| `If you’re trying to heal yourself… try …` ·3138 | Spark | 3 | 11 | 9,1% | 9,1% | 1,7 | 9,1% | 91% | 91% | 91% | 100% | 100% | 100% |
| `Artasy (Mobile Coloring Book)-New_Hook-…` ·4562 | Upload | 4 | 26 | 11,5% | 0,0% | 1,1 | 0,0% | 88% | 100% | 96% | 100% | 100% | 100% |
| `like omg…so obsessed #coloringbook #art…` ·4290 | Spark | 3 | 12 | 50,0% | 25,0% | 5,8 | 25,0% | 50% | 75% | 75% | 75% | 92% | 100% |
| `like omg…so obsessed #coloringbook #art…` ·3106 | Spark | 2 | 8 | 50,0% | 12,5% | 4,6 | 12,5% | 50% | 88% | 88% | 88% | 88% | 100% |
| `pov you finally stick with one healthy …` ·3201 | Spark | 2 | 4 | 0,0% | 0,0% | 0,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `brainrot_vid3.mp4_All` ·9905 | Upload | 3 | 9 | 0,0% | 0,0% | 1,0 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `To all my girls out there #coloring #co…` ·2961 | Spark | 2 | 6 | 0,0% | 0,0% | 1,2 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Digital Coloring Book App…` ·1009 | Upload | 4 | 12 | 8,3% | 0,0% | 0,9 | 0,0% | 92% | 100% | 100% | 100% | 100% | 100% |
| `Learn how to color through COLOR PEAK i…` ·2530 | Spark | 1 | 7 | 0,0% | 0,0% | 0,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `pov begin your childhood hobby in your …` ·5825 | Spark | 1 | 4 | 75,0% | 25,0% | 3,1 | 25,0% | 25% | 75% | 75% | 100% | 100% | 100% |
| `Late night cozy coloring on my ipad 🐱⛈️…` ·2226 | Spark | 3 | 2 | 0,0% | 0,0% | 1,2 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Just slowly building a hobby that makes…` ·7714 | Spark | 2 | 2 | 0,0% | 0,0% | 1,4 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `HLF1 (2)_aZQBHFMo.mp4_All` ·0978 | Upload | 1 | 2 | 50,0% | 0,0% | 2,7 | 0,0% | 50% | 100% | 100% | 100% | 100% | 100% |
| `Late night cozy coloring on my ipad 🐱⛈️…` ·3586 | Spark | 2 | 2 | 50,0% | 50,0% | 4,0 | 50,0% | 50% | 50% | 100% | 100% | 100% | 100% |
| `HLF4 (2)_q46Rgxj9.mp4_All` ·9457 | Upload | 1 | 3 | 0,0% | 0,0% | 1,1 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `CT_VW_01_tVvP2Qc0.mp4_All` ·4146 | Upload | 3 | 8 | 25,0% | 12,5% | 2,5 | 12,5% | 75% | 88% | 88% | 100% | 100% | 100% |
| `SER_2_ycsDMeTw.mp4_All` ·3761 | Upload | 1 | 2 | 0,0% | 0,0% | 0,3 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `POVR_1_KdTkfeVn.mp4_All` ·4594 | Upload | 1 | 4 | 25,0% | 0,0% | 0,8 | 0,0% | 75% | 100% | 100% | 100% | 100% | 100% |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·4049 | Upload | 1 | 1 | 0,0% | 0,0% | 1,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `For those days you don’t want to talk t…` ·1905 | Spark | 3 | 3 | 0,0% | 0,0% | 1,3 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·7442 | Upload | 2 | 2 | 0,0% | 0,0% | 0,7 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `VWR_1_aGLJ9o4m.mp4_All` ·3458 | Upload | 1 | 1 | 0,0% | 0,0% | 0,7 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·5330 | Upload | 1 | 2 | 0,0% | 0,0% | 1,4 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `#artasy #ipadapps #coloringapp _All` ·9137 | Spark | 1 | 1 | 0,0% | 0,0% | 0,7 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `VWF_2 (1)_DaRcVbJk.mp4_All` ·4530 | Upload | 2 | 2 | 0,0% | 0,0% | 1,5 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·3458 | Upload | 1 | 1 | 0,0% | 0,0% | 0,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `POVR_2 (1)_ePizxWvn.mp4_All` ·0561 | Upload | 1 | 1 | 0,0% | 0,0% | 1,4 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `vid 3.mp4_All` ·8961 | Upload | 1 | 1 | 100,0% | 0,0% | 3,9 | 0,0% | 0% | 100% | 0% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·6209 | Upload | 1 | 1 | 100,0% | 0,0% | 3,5 | 0,0% | 0% | 100% | 100% | 100% | 100% | 100% |
| `HLC1_2zwoZyH9.mp4_All` ·8241 | Upload | 1 | 1 | 0,0% | 0,0% | 1,1 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy (Mobile Coloring Book)-Music_Ref…` ·8321 | Upload | 1 | 1 | 0,0% | 0,0% | 0,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-New_H…` ·2514 | Upload | 1 | 1 | 0,0% | 0,0% | 1,0 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Vid 2.2 (1)_1wVLT9zq.mp4_All` ·4178 | Upload | 1 | 1 | 100,0% | 100,0% | 9,1 | 100,0% | 0% | 0% | 100% | 100% | 100% | 100% |
| `HLF3 (2)_gJ1C7oXs.mp4_All` ·9489 | Upload | 1 | 1 | 0,0% | 0,0% | 1,1 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·6177 | Upload | 1 | 1 | 0,0% | 0,0% | 0,9 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Artasy - Cozy Coloring Book (App)-Music…` ·5298 | Upload | 1 | 1 | 100,0% | 0,0% | 3,4 | 0,0% | 0% | 100% | 100% | 100% | 100% | 100% |

##### Campaign `US_AA_ios_huonglnq_19/10` — 9 creative

**Hiệu suất**

| Creative (ad name · 4 số cuối ad_id) | Loại | AdGroup | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `19_10_hzF9PvO5.mov_Brush_GIới thiệu` ·1201 | Upload | Creative test 19/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 143.937 | 1.230 | 117.022 | 3 | 0,24% | 1 | 143.937 | 33,3% | [immaterial] |
| `artasy_video (1)_GiLIJnxX.mp4_Timelapse` ·4610 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 126.573 | 948 | 133.516 | 10 | 1,05% | 4 | 31.643 | 40,0% | [immaterial] |
| `19_10 (1)_URvrXGHw.mov_Brush_ASMR` ·0625 | Upload | Creative test 19/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 101.885 | 896 | 113.711 | 3 | 0,33% | 2 | 50.942 | 66,7% | [immaterial] |
| `19_10 (2)_F3UWqKAY.mov_Christmas` ·0402 | Upload | Creative test 19/10 | 1 | 20/10 | dừng sau 20/10 | 68.334 | 1.272 | 53.722 | 9 | 0,71% | 2 | 34.167 | 22,2% | [immaterial] |
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·5553 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 53.266 | 624 | 85.362 | 2 | 0,32% | 0 | — | 0,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·4178 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 39.689 | 319 | 124.417 | 2 | 0,63% | 0 | — | 0,0% | [immaterial] |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·4146 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 38.238 | 332 | 115.175 | 1 | 0,30% | 0 | — | 0,0% | [immaterial] |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·9297 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 37.474 | 330 | 113.558 | 2 | 0,61% | 0 | — | 0,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·5889 | Upload | Creative test 16/10 | 2 | 19/10–20/10 | dừng sau 20/10 | 25.127 | 209 | 120.225 | 1 | 0,48% | 0 | — | 0,0% | [immaterial] |

**Bộ chỉ số video**

| Creative (ad name · 4 số cuối ad_id) | Loại | Ngày chạy | Video plays | Hook 2s (2s/plays) | Xem 6s (6s/plays) | TG xem TB (s) | Engaged view/plays | Churn <2s | Churn <6s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `19_10_hzF9PvO5.mov_Brush_GIới thiệu` ·1201 | Upload | 2 | 1.212 | 18,4% | 6,2% | 2,0 | 6,4% | 82% | 94% | 93% | 97% | 98% | 99% |
| `artasy_video (1)_GiLIJnxX.mp4_Timelapse` ·4610 | Upload | 2 | 940 | 16,0% | 4,0% | 1,7 | 5,5% | 84% | 96% | 95% | 97% | 98% | 99% |
| `19_10 (1)_URvrXGHw.mov_Brush_ASMR` ·0625 | Upload | 2 | 887 | 19,2% | 4,3% | 1,9 | 4,4% | 81% | 96% | 96% | 98% | 99% | 99% |
| `19_10 (2)_F3UWqKAY.mov_Christmas` ·0402 | Upload | 1 | 1.254 | 10,0% | 3,9% | 1,6 | 3,8% | 90% | 96% | 97% | 98% | 99% | 100% |
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·5553 | Upload | 2 | 617 | 14,7% | 2,4% | 1,5 | 3,1% | 85% | 98% | 97% | 98% | 99% | 100% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·4178 | Upload | 2 | 318 | 13,5% | 2,8% | 1,5 | 2,8% | 86% | 97% | 98% | 100% | 100% | 100% |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·4146 | Upload | 2 | 326 | 21,5% | 7,4% | 2,7 | 7,1% | 79% | 93% | 94% | 97% | 98% | 98% |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·9297 | Upload | 2 | 327 | 12,2% | 2,1% | 1,4 | 3,1% | 88% | 98% | 98% | 98% | 99% | 100% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·5889 | Upload | 2 | 207 | 12,6% | 4,8% | 1,8 | 4,8% | 87% | 95% | 98% | 100% | 100% | 100% |

##### Campaign `US_AA_ios_huonglnq_20/10` — 7 creative

**Hiệu suất**

| Creative (ad name · 4 số cuối ad_id) | Loại | AdGroup | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·0417 | Upload | Creative test 16/10 | 3 | 20/10–22/10 | chạy 22/10 | 214.901 | 2.166 | 99.216 | 23 | 1,06% | 10 | 21.490 | 43,5% | [immaterial] |
| `19_10 (2)_F3UWqKAY.mov_Christmas` ·7058 | Upload | Creative test 19/10 | 3 | 20/10–22/10 | chạy 22/10 | 206.671 | 2.507 | 82.438 | 19 | 0,76% | 6 | 34.445 | 31,6% | [immaterial] |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·7378 | Upload | Creative test 16/10 | 3 | 20/10–22/10 | chạy 22/10 | 53.164 | 494 | 107.619 | 3 | 0,61% | 0 | — | 0,0% | [immaterial] |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·3857 | Upload | Creative test 16/10 | 3 | 20/10–22/10 | chạy 22/10 | 41.537 | 409 | 101.557 | 2 | 0,49% | 1 | 41.537 | 50,0% | [immaterial] |
| `19_10_hzF9PvO5.mov_Brush_GIới thiệu` ·1266 | Upload | Creative test 19/10 | 3 | 20/10–22/10 | chạy 22/10 | 39.886 | 741 | 53.827 | 2 | 0,27% | 0 | — | 0,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·8961 | Upload | Creative test 16/10 | 3 | 20/10–22/10 | chạy 22/10 | 24.377 | 266 | 91.643 | 3 | 1,13% | 0 | — | 0,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·6817 | Upload | Creative test 16/10 | 3 | 20/10–22/10 | chạy 22/10 | 20.099 | 187 | 107.481 | 0 | 0,00% | 0 | — | — | [immaterial] |

**Bộ chỉ số video**

| Creative (ad name · 4 số cuối ad_id) | Loại | Ngày chạy | Video plays | Hook 2s (2s/plays) | Xem 6s (6s/plays) | TG xem TB (s) | Engaged view/plays | Churn <2s | Churn <6s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `artasy_video_BLeVTSaR.mp4_Timelapse 2` ·0417 | Upload | 3 | 2.138 | 15,9% | 4,3% | 2,2 | 5,0% | 84% | 96% | 95% | 97% | 99% | 99% |
| `19_10 (2)_F3UWqKAY.mov_Christmas` ·7058 | Upload | 3 | 2.496 | 11,9% | 3,5% | 1,8 | 3,8% | 88% | 96% | 97% | 98% | 99% | 100% |
| `artasy_video (2)_LSK8aq2b.mp4_Timelapse…` ·7378 | Upload | 3 | 490 | 11,2% | 2,7% | 1,4 | 3,5% | 89% | 97% | 96% | 98% | 100% | 99% |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC…` ·3857 | Upload | 3 | 406 | 18,7% | 5,4% | 2,1 | 5,4% | 81% | 95% | 96% | 98% | 99% | 99% |
| `19_10_hzF9PvO5.mov_Brush_GIới thiệu` ·1266 | Upload | 3 | 732 | 14,3% | 4,6% | 1,7 | 4,5% | 86% | 95% | 94% | 98% | 99% | 99% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·8961 | Upload | 3 | 262 | 15,3% | 4,6% | 1,7 | 5,0% | 85% | 95% | 97% | 100% | 100% | 100% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·6817 | Upload | 3 | 185 | 13,5% | 5,4% | 1,8 | 4,9% | 86% | 95% | 97% | 99% | 99% | 100% |

##### Campaign `US_AA_ios_huonglnq_21/10` — 3 creative

**Hiệu suất**

| Creative (ad name · 4 số cuối ad_id) | Loại | AdGroup | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `artasy_video_BLeVTSaR.mp4_Christmas` ·7281 | Upload | Timelapse | 2 | 21/10–22/10 | chạy 22/10 | 306.500 | 1.954 | 156.858 | 15 | 0,77% | 4 | 76.625 | 26,7% | CHỜ (đang học) |
| `artasy_video (1)_GiLIJnxX.mp4_Gấu Thỏ` ·9697 | Upload | Timelapse | 2 | 21/10–22/10 | chạy 22/10 | 74.529 | 328 | 227.223 | 3 | 0,91% | 2 | 37.264 | 66,7% | [immaterial] |
| `artasy_video (2)_LSK8aq2b.mp4_Mèo cá` ·3953 | Upload | Timelapse | 2 | 21/10–22/10 | chạy 22/10 | 10.985 | 73 | 150.479 | 1 | 1,37% | 0 | — | 0,0% | [immaterial] |

**Bộ chỉ số video**

| Creative (ad name · 4 số cuối ad_id) | Loại | Ngày chạy | Video plays | Hook 2s (2s/plays) | Xem 6s (6s/plays) | TG xem TB (s) | Engaged view/plays | Churn <2s | Churn <6s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `artasy_video_BLeVTSaR.mp4_Christmas` ·7281 | Upload | 2 | 1.937 | 16,0% | 4,4% | 3,1 | 5,2% | 84% | 96% | 95% | 97% | 99% | 99% |
| `artasy_video (1)_GiLIJnxX.mp4_Gấu Thỏ` ·9697 | Upload | 2 | 323 | 17,0% | 5,6% | 2,3 | 8,0% | 83% | 94% | 93% | 96% | 97% | 97% |
| `artasy_video (2)_LSK8aq2b.mp4_Mèo cá` ·3953 | Upload | 2 | 73 | 24,7% | 6,8% | 1,9 | 8,2% | 75% | 93% | 90% | 96% | 97% | 100% |

##### Campaign `US_AA_ios_huonglnq_22/10` — 11 creative

**Hiệu suất**

| Creative (ad name · 4 số cuối ad_id) | Loại | AdGroup | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Give me your feedback—does it look too …` ·5345 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 76.698 | 460 | 166.735 | 4 | 0,87% | 1 | 76.698 | 25,0% | [immaterial] |
| `Learn how to color through COLOR PEAK i…` ·5089 | Spark | Artasy | 1 | 22/10 | chạy 22/10 | 24.977 | 297 | 84.098 | 3 | 1,01% | 1 | 24.977 | 33,3% | [immaterial] |
| `What do you wanna learn next with ARTAS…` ·8097 | Spark | Artasy | 1 | 22/10 | chạy 22/10 | 21.583 | 292 | 73.914 | 1 | 0,34% | 0 | — | 0,0% | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·0226 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 12.486 | 72 | 173.417 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Save it for later coloring page 🥰✨ #art…` ·1378 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 4.672 | 20 | 233.600 | 1 | 5,00% | 2 | 2.336 | 200,0% | [immaterial] |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·7041 | Upload | Creative 16/10 | 1 | 22/10 | chạy 22/10 | 790 | 2 | 395.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Nail Design but on my ipad 😆 #naomiicol…` ·4530 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 671 | 8 | 83.875 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Full pic in cmt @naomii.coloring #color…` ·2690 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 549 | 5 | 109.800 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `this is your sign to start creating mor…` ·8082 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 470 | 1 | 470.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `App name: Artasy #coloring #coloringboo…` ·3297 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 55 | 1 | 55.000 | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Late night coloring with me * My Ipad: …` ·3137 | Spark | Naomii | 1 | 22/10 | chạy 22/10 | 32 | 1 | 32.000 | 0 | 0,00% | 0 | — | — | [immaterial] |

**Bộ chỉ số video**

| Creative (ad name · 4 số cuối ad_id) | Loại | Ngày chạy | Video plays | Hook 2s (2s/plays) | Xem 6s (6s/plays) | TG xem TB (s) | Engaged view/plays | Churn <2s | Churn <6s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Give me your feedback—does it look too …` ·5345 | Spark | 1 | 457 | 27,8% | 9,0% | 2,8 | 9,4% | 72% | 91% | 91% | 94% | 96% | 97% |
| `Learn how to color through COLOR PEAK i…` ·5089 | Spark | 1 | 295 | 12,5% | 5,4% | 1,9 | 5,8% | 87% | 95% | 96% | 98% | 99% | 99% |
| `What do you wanna learn next with ARTAS…` ·8097 | Spark | 1 | 286 | 11,9% | 4,5% | 1,4 | 4,5% | 88% | 95% | 99% | 100% | 100% | 100% |
| `Late night coloring with me * My Ipad: …` ·0226 | Spark | 1 | 72 | 33,3% | 13,9% | 4,4 | 13,9% | 67% | 86% | 89% | 93% | 96% | 97% |
| `Save it for later coloring page 🥰✨ #art…` ·1378 | Spark | 1 | 20 | 35,0% | 20,0% | 3,4 | 25,0% | 65% | 80% | 85% | 95% | 95% | 100% |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB…` ·7041 | Upload | 1 | 2 | 0,0% | 0,0% | 0,4 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Nail Design but on my ipad 😆 #naomiicol…` ·4530 | Spark | 1 | 8 | 25,0% | 0,0% | 1,1 | 0,0% | 75% | 100% | 100% | 100% | 100% | 100% |
| `Full pic in cmt @naomii.coloring #color…` ·2690 | Spark | 1 | 5 | 0,0% | 0,0% | 0,8 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `this is your sign to start creating mor…` ·8082 | Spark | 1 | 1 | 0,0% | 0,0% | 1,3 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `App name: Artasy #coloring #coloringboo…` ·3297 | Spark | 1 | 1 | 0,0% | 0,0% | 0,6 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |
| `Late night coloring with me * My Ipad: …` ·3137 | Spark | 1 | 1 | 0,0% | 0,0% | 0,8 | 0,0% | 100% | 100% | 100% | 100% | 100% | 100% |

#### 3.1.3 AppLovin — US

Ngày theo UTC; 22/10 UTC chưa qua mốc ổn định. `US_AA_ios_huonglnq_19/10` là **3 campaign cùng tên** (mã `1dad86` = set `19/10_Thỏ gấu`, `58981e` = `19/10_Winter`, `c652f7` = `19/10_Animal`). `Format` giữ nguyên nhãn nguồn: `VIDEO_GRAPHIC`, `VIDEO_PLAY` (video có playable ở màn cuối — suy từ đối chiếu hai tổng: chi playable HTML US 147,86 USD ≈ chi `VIDEO_PLAY`+`PLAY` US 148,08 USD, nên là suy luận chưa có nhãn nguồn), `PLAY` (playable thuần). \* CTR của AppLovin do chính AppLovin báo, 80–97% ở các dòng có ≥10 impression — không dùng để đánh giá. AppLovin không trả chỉ số video theo creative; cấp asset có impression/click/chi nhưng không có install.

| Campaign (mã) | Loại tối ưu | Trạng thái | Bắt đầu | Tuổi (ngày) | Ngày chạy (từ–đến) | Chạy từ–đến | Chi (USD) | Impression | CPM (USD) | Install AppLovin | CPI (USD) | Install Singular | Doanh thu Singular (USD) | ROAS | Số creative |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `US_AA_ios_huonglnq_15/10` (`ff87a1`) | IAP_ROAS | không có API trạng thái; còn chi 22/10 | 15/10 | 8 | 8 | 15/10–22/10 | 77,97 | 1.077 | 72,40 | 28 | 2,78 | 28 | 81,97 | 105% | 4 |
| `US_AA_ios_huonglnq_19/10` (`58981e`) | IAP_ROAS | không có API trạng thái; còn chi 22/10 | 19/10 | 4 | 4 | 19/10–22/10 | 67,54 | 539 | 125,31 | 8 | 8,44 | 8 | 55,99 | 83% | 3 |
| `US_AA_ios_huonglnq_19/10` (`c652f7`) | IAP_ROAS | không có API trạng thái; còn chi 22/10 | 19/10 | 4 | 4 | 19/10–22/10 | 59,21 | 728 | 81,34 | 16 | 3,70 | 12 | 0,00 | 0% | 3 |
| `US_AA_ios_huonglnq_19/10` (`1dad86`) | IAP_ROAS | không có API trạng thái; còn chi 22/10 | 21/10 | 2 | 2 | 21/10–22/10 | 30,21 | 351 | 86,07 | 3 | 10,07 | 2 | 0,00 | 0% | 3 |
| `US_AA_ios_huonglnq_14/10` (`10b8fb`) | CPP | dừng sau 15/10 | 14/10 | 9 | 2 | 14/10–15/10 | 8,28 | 104 | 79,57 | 3 | 2,76 | 3 | 55,99 | 677% | 2 |

ROAS dựa trên 1–2 giao dịch mỗi campaign: không dùng để xếp hạng creative; trong US thứ hạng CPI và ROAS còn đảo nhau (`c652f7` CPI 3,70 USD ROAS 0%; `58981e` CPI 8,44 USD ROAS 83%).


##### Campaign `US_AA_ios_huonglnq_14/10` (`10b8fb`) — 2 dòng creative set × format

**Hiệu suất**

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `10b8fb` | VIDEO_GRAPHIC | 2 | 14/10–15/10 | dừng sau 15/10 | 7,74 | 84 | 92,12 | 75 | 89,3% | 3 | 2,58 | 4,0% | [immaterial] |
| `Creative_set_2026_10_14_12:00:36` | `10b8fb` | VIDEO_GRAPHIC | 2 | 14/10–15/10 | dừng sau 15/10 | 0,54 | 20 | 26,84 | 16 | 80,0% | 0 | — | 0,0% | [immaterial] |

**Asset trong các set** (không có nước, không có install; chi theo asset KHÔNG cộng được vì một set có nhiều asset)

| Asset | Creative set | Ngày chạy | Chạy từ–đến | Impression | Click | CTR* | Chi theo asset (USD) | CPM (USD) |
|---|---|---|---|---|---|---|---|---|
| `1080x1920bb.png` | `Creative_set_2026_10_14_11:24:38` | 2 | 14/10–15/10 | 84 | 19 | 22,6% | 7,74 | 92,12 |
| `Windmill.mp4` | `Creative_set_2026_10_14_11:24:38` | 2 | 14/10–15/10 | 58 | 2 | 3,4% | 3,38 | 58,29 |
| `Croissant.mp4` | `Creative_set_2026_10_14_11:24:38` | 1 | 14/10 | 9 | 3 | 33,3% | 1,99 | 220,70 |
| `Brown bear.mp4` | `Creative_set_2026_10_14_11:24:38` | 1 | 14/10 | 5 | 1 | 20,0% | 1,29 | 257,25 |
| `Polar bear.mp4` | `Creative_set_2026_10_14_11:24:38` | 1 | 14/10 | 12 | 1 | 8,3% | 1,08 | 90,41 |
| `Brown bear.mp4` | `Creative_set_2026_10_14_12:00:36` | 2 | 14/10–15/10 | 20 | 0 | 0,0% | 0,54 | 26,84 |
| `1242x2688bb (3).png` | `Creative_set_2026_10_14_12:00:36` | 1 | 14/10 | 14 | 2 | 14,3% | 0,40 | 28,91 |
| `1242x2688bb (2).png` | `Creative_set_2026_10_14_12:00:36` | 2 | 14/10–15/10 | 6 | 0 | 0,0% | 0,13 | 22,02 |

##### Campaign `US_AA_ios_huonglnq_15/10` (`ff87a1`) — 4 dòng creative set × format

**Hiệu suất**

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_PLAY | 7 | 16/10–22/10 | chạy 22/10 | 45,49 | 665 | 68,41 | 614 | 92,3% | 18 | 2,53 | 2,9% | THEO DÕI (chưa phân biệt) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_GRAPHIC | 8 | 15/10–22/10 | chạy 22/10 | 22,85 | 365 | 62,61 | 335 | 91,8% | 10 | 2,29 | 3,0% | THEO DÕI (chưa đủ chi) |
| `Creative_test_1510` | `ff87a1` | VIDEO_GRAPHIC | 6 | 15/10–22/10 | chạy 22/10 | 7,45 | 28 | 266,02 | 25 | 89,3% | 0 | — | 0,0% | [immaterial] |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | PLAY | 6 | 16/10–22/10 | chạy 22/10 | 2,18 | 19 | 114,66 | 7 | 36,8% | 0 | — | 0,0% | [immaterial] |

**Asset trong các set** (không có nước, không có install; chi theo asset KHÔNG cộng được vì một set có nhiều asset)

| Asset | Creative set | Ngày chạy | Chạy từ–đến | Impression | Click | CTR* | Chi theo asset (USD) | CPM (USD) |
|---|---|---|---|---|---|---|---|---|
| `Windmill.mp4` | `Creative_set_2026_10_14_11:24:38` | 8 | 15/10–22/10 | 1.260 | 15 | 1,2% | 51,60 | 40,95 |
| `1080x1920bb.png` | `Creative_set_2026_10_14_11:24:38` | 8 | 15/10–22/10 | 917 | 173 | 18,9% | 38,22 | 41,68 |
| `Croissant.mp4` | `Creative_set_2026_10_14_11:24:38` | 8 | 15/10–22/10 | 858 | 22 | 2,6% | 35,87 | 41,80 |
| `aa_applovin_coloring-bunny-campfire_v1-brand-9x16.html` | `Creative_set_2026_10_14_11:24:38` | 7 | 16/10–22/10 | 613 | 3 | 0,5% | 20,52 | 33,48 |
| `aa_applovin_coloring-scarecrow-friends_v1-brand-9x16.…` | `Creative_set_2026_10_14_11:24:38` | 7 | 16/10–22/10 | 468 | 2 | 0,4% | 20,26 | 43,30 |
| `aa_applovin_coloring-autumn-mug_v1-brand-9x16.html` | `Creative_set_2026_10_14_11:24:38` | 7 | 16/10–22/10 | 379 | 6 | 1,6% | 17,06 | 45,01 |
| `Brown bear.mp4` | `Creative_set_2026_10_14_11:24:38` | 8 | 15/10–22/10 | 303 | 12 | 4,0% | 11,10 | 36,63 |
| `aa_applovin_coloring-bear-big-pumpkin_v1-brand-9x16.h…` | `Creative_set_2026_10_14_11:24:38` | 7 | 16/10–22/10 | 316 | 5 | 1,6% | 10,84 | 34,29 |
| `Polar bear.mp4` | `Creative_set_2026_10_14_11:24:38` | 8 | 15/10–22/10 | 222 | 11 | 5,0% | 8,89 | 40,04 |
| `IMG_0577.PNG` | `Creative_test_1510` | 7 | 15/10–22/10 | 76 | 5 | 6,6% | 8,45 | 111,14 |
| `aa_applovin_coloring-ghost_v0.html` | `Creative_set_2026_10_14_11:24:38` | 7 | 16/10–22/10 | 110 | 2 | 1,8% | 7,50 | 68,23 |
| `copy_E91C0161-991B-42D8-B3FC-7B9B3907AB70.mov` | `Creative_test_1510` | 5 | 15/10–22/10 | 32 | 0 | 0,0% | 6,76 | 211,38 |
| `Cô bé bán diêm.mp4` | `Creative_set_2026_10_14_11:24:38` | 7 | 15/10–21/10 | 71 | 3 | 4,2% | 3,52 | 49,62 |
| `copy_824326B6-15B1-4E51-8177-EBD345673A51.mov` | `Creative_test_1510` | 5 | 15/10–19/10 | 44 | 1 | 2,3% | 1,68 | 38,23 |

##### Campaign `US_AA_ios_huonglnq_19/10` (`1dad86`) — 3 dòng creative set × format

**Hiệu suất**

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `19/10_Thỏ gấu` | `1dad86` | VIDEO_PLAY | 2 | 21/10–22/10 | chạy 22/10 | 19,06 | 175 | 108,93 | 154 | 88,0% | 2 | 9,53 | 1,3% | CHỜ (đang học) |
| `19/10_Thỏ gấu` | `1dad86` | VIDEO_GRAPHIC | 2 | 21/10–22/10 | chạy 22/10 | 10,47 | 155 | 67,54 | 137 | 88,4% | 1 | 10,47 | 0,7% | [immaterial] |
| `19/10_Thỏ gấu` | `1dad86` | PLAY | 2 | 21/10–22/10 | chạy 22/10 | 0,68 | 21 | 32,35 | 15 | 71,4% | 0 | — | 0,0% | [immaterial] |

**Asset trong các set** (không có nước, không có install; chi theo asset KHÔNG cộng được vì một set có nhiều asset)

| Asset | Creative set | Ngày chạy | Chạy từ–đến | Impression | Click | CTR* | Chi theo asset (USD) | CPM (USD) |
|---|---|---|---|---|---|---|---|---|
| `19_10 (1).mov` | `19/10_Thỏ gấu` | 2 | 21/10–22/10 | 311 | 3 | 1,0% | 27,54 | 88,57 |
| `aa_applovin_coloring-magic-2820160001_v1-brand-9x16.h…` | `19/10_Thỏ gấu` | 2 | 21/10–22/10 | 172 | 2 | 1,2% | 15,83 | 92,02 |
| `19_10_thumb.jpg` | `19/10_Thỏ gấu` | 2 | 21/10–22/10 | 125 | 21 | 16,8% | 7,57 | 60,58 |
| `aa_applovin_coloring-cute-3190010001_v1-brand-9x16.ht…` | `19/10_Thỏ gấu` | 1 | 22/10 | 24 | 0 | 0,0% | 3,91 | 163,12 |
| `19_10.mov` | `19/10_Thỏ gấu` | 1 | 22/10 | 19 | 0 | 0,0% | 1,99 | 104,61 |
| `19_10_(2)_thumb.jpg` | `19/10_Thỏ gấu` | 1 | 22/10 | 16 | 3 | 18,8% | 1,61 | 100,69 |
| `1242x2688bb (3).png` | `19/10_Thỏ gấu` | 1 | 22/10 | 14 | 0 | 0,0% | 1,29 | 91,81 |

##### Campaign `US_AA_ios_huonglnq_19/10` (`58981e`) — 3 dòng creative set × format

**Hiệu suất**

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `19/10_Winter` | `58981e` | VIDEO_GRAPHIC | 4 | 19/10–22/10 | chạy 22/10 | 27,23 | 228 | 119,45 | 205 | 89,9% | 3 | 9,08 | 1,5% | THEO DÕI (chưa đủ chi) |
| `19/10_Winter` | `58981e` | VIDEO_PLAY | 4 | 19/10–22/10 | chạy 22/10 | 25,64 | 287 | 89,33 | 265 | 92,3% | 5 | 5,13 | 1,9% | THEO DÕI (chưa đủ chi) |
| `19/10_Winter` | `58981e` | PLAY | 4 | 19/10–22/10 | chạy 22/10 | 14,67 | 24 | 611,32 | 14 | 58,3% | 0 | — | 0,0% | THEO DÕI (chưa đủ chi) |

**Asset trong các set** (không có nước, không có install; chi theo asset KHÔNG cộng được vì một set có nhiều asset)

| Asset | Creative set | Ngày chạy | Chạy từ–đến | Impression | Click | CTR* | Chi theo asset (USD) | CPM (USD) |
|---|---|---|---|---|---|---|---|---|
| `19_10 (2).mov` | `19/10_Winter` | 4 | 19/10–22/10 | 515 | 13 | 2,5% | 52,87 | 102,67 |
| `aa_applovin_coloring-bunny-campfire_v1-brand-9x16.html` | `19/10_Winter` | 4 | 19/10–22/10 | 283 | 4 | 1,4% | 38,24 | 135,12 |
| `19_10_(2)_thumb.jpg` | `19/10_Winter` | 4 | 19/10–22/10 | 228 | 44 | 19,3% | 27,23 | 119,45 |
| `aa_applovin_coloring-autumn-mug_v1-brand-9x16.html` | `19/10_Winter` | 1 | 22/10 | 28 | 1 | 3,6% | 2,07 | 73,94 |

##### Campaign `US_AA_ios_huonglnq_19/10` (`c652f7`) — 3 dòng creative set × format

**Hiệu suất**

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `19/10_Animal` | `c652f7` | VIDEO_PLAY | 4 | 19/10–22/10 | chạy 22/10 | 38,68 | 418 | 92,53 | 370 | 88,5% | 9 | 4,30 | 2,4% | THEO DÕI (chưa đủ chi) |
| `19/10_Animal` | `c652f7` | VIDEO_GRAPHIC | 4 | 19/10–22/10 | chạy 22/10 | 18,86 | 303 | 62,24 | 273 | 90,1% | 7 | 2,69 | 2,6% | THEO DÕI (chưa đủ chi) |
| `19/10_Animal` | `c652f7` | PLAY | 4 | 19/10–22/10 | chạy 22/10 | 1,68 | 7 | 239,86 | 2 | 28,6% | 0 | — | 0,0% | [immaterial] |

**Asset trong các set** (không có nước, không có install; chi theo asset KHÔNG cộng được vì một set có nhiều asset)

| Asset | Creative set | Ngày chạy | Chạy từ–đến | Impression | Click | CTR* | Chi theo asset (USD) | CPM (USD) |
|---|---|---|---|---|---|---|---|---|
| `19_10 (1).mov` | `19/10_Animal` | 4 | 19/10–22/10 | 694 | 18 | 2,6% | 56,86 | 81,92 |
| `aa_applovin_coloring-cute-1940440001_v1-brand-9x16.ht…` | `19/10_Animal` | 4 | 19/10–22/10 | 366 | 1 | 0,3% | 33,93 | 92,71 |
| `19_10_(1)_thumb.jpg` | `19/10_Animal` | 4 | 19/10–22/10 | 303 | 79 | 26,1% | 18,86 | 62,24 |
| `aa_applovin_coloring-creatures-3210010001_v1-brand-9x…` | `19/10_Animal` | 1 | 22/10 | 59 | 1 | 1,7% | 6,42 | 108,88 |
| `Polar bear.mp4` | `19/10_Animal` | 1 | 22/10 | 15 | 0 | 0,0% | 0,36 | 23,84 |
| `copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC8F.mov` | `19/10_Animal` | 1 | 22/10 | 12 | 0 | 0,0% | 0,32 | 26,90 |

**Playable HTML** (end card của `VIDEO_PLAY`; mọi nhóm nước AppLovin gộp, US chiếm 147,86 trên 176,38 USD)

| Playable | Ngày chạy | Chạy từ–đến | Impression | Chi (USD) | CPM (USD) | Tương tác duy nhất | Tỉ lệ tương tác | Redirect duy nhất (chuyển store) | Redirect/1.000 impr. | black_view_error | rendering+runtime error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `bunny-campfire` | 7 | 16/10–22/10 | 896 | 58,76 | 65,58 | 474 | 52,9% | 7 | 7,8 | 3,0% | 6 |
| `cute-1940440001` | 4 | 19/10–22/10 | 366 | 33,93 | 92,71 | 215 | 58,7% | 1 | 2,7 | 1,4% | 0 |
| `scarecrow-friends` | 7 | 16/10–22/10 | 468 | 20,26 | 43,30 | 210 | 44,9% | 2 | 4,3 | 2,4% | 0 |
| `autumn-mug` | 7 | 16/10–22/10 | 407 | 19,13 | 47,00 | 227 | 55,8% | 7 | 17,2 | 2,7% | 3 |
| `magic-2820160001` | 2 | 21/10–22/10 | 172 | 15,83 | 92,02 | 99 | 57,6% | 2 | 11,6 | 1,7% | 2 |
| `bear-big-pumpkin` | 7 | 16/10–22/10 | 316 | 10,84 | 34,29 | 194 | 61,4% | 5 | 15,8 | 1,9% | 2 |
| `ghost_v0` | 7 | 16/10–22/10 | 110 | 7,50 | 68,23 | 59 | 53,6% | 2 | 18,2 | 1,8% | 2 |
| `creatures-3210010001` | 1 | 22/10 | 52 | 6,21 | 119,37 | 26 | 50,0% | 1 | 19,2 | 1,9% | 0 |
| `cute-3190010001` | 1 | 22/10 | 24 | 3,91 | 163,12 | 15 | 62,5% | 0 | 0,0 | 8,3% | 1 |

Sự kiện Playable Analytics (`html_displayed`, `cta_clicked`, `endcard_shown`) vẫn bằng 0 ở cả 9 playable: bản đang chạy chưa gắn hook nên chưa đo được tỉ lệ endcard → store.


### 3.2 ID

#### 3.2.1 Meta — ID (iOS)

Campaign `ID_AA_ios_huonglnq_14/10` và adset `ID_New` của campaign `Test creative_AA_ios_huonglnq_15/10` được chuyển sang không hoạt động thủ công ngày 19/10 14:48 (giờ +07) theo nhật ký Meta; chi cuối 19/10 và 20/10. Số dưới đây để tham khảo, không kèm đề xuất mở lại.

| Campaign | Trạng thái (23/10) | Ngân sách | Bắt đầu | Tuổi (ngày) | Ngày chạy trong kỳ | Chạy từ–đến | Chi | Impression | CPM | Click | CTR | Install | CPI | CVR | Số creative |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ID_AA_ios_huonglnq_14/10` | không còn ACTIVE (tắt thủ công 19/10 14:48 theo log) | — | 14/10 | 9 | 6 | 14/10–19/10 | 513.286 | 56.899 | 9.021 | 489 | 0,86% | 138 | 3.719 | 28,2% | 12 |
| `Test creative_AA_ios_huonglnq_15/10` | ACTIVE | adset: Naomii 100.000 · US_New 200.000 · US_Color peek 50.000 · ID_New 50.000 (PAUSED) | 15/10 | 8 | 5 | 15/10–19/10 | 284.615 | 28.367 | 10.033 | 206 | 0,73% | 45 | 6.325 | 21,8% | 4 |

##### Campaign `ID_AA_ios_huonglnq_14/10` (nước ID) — 12 creative

**Hiệu suất**

| Creative | AdSet | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Link click | CTR link | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 163.774 | 18.998 | 8.621 | 156 | 0,82% | 89 | 0,47% | 50 | 3.275 | 32,1% | THEO DÕI (chưa phân biệt) |
| `Chó 2` | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 152.395 | 16.788 | 9.078 | 150 | 0,89% | 96 | 0,57% | 45 | 3.387 | 30,0% | THEO DÕI (chưa phân biệt) |
| `Bubblegum Christmas` | Christmas | 6 | 14/10–19/10 | dừng sau 19/10 | 103.697 | 11.121 | 9.324 | 104 | 0,94% | 57 | 0,51% | 19 | 5.458 | 18,3% | THEO DÕI (chưa phân biệt) |
| `Chó sofa` | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 55.470 | 6.169 | 8.992 | 51 | 0,83% | 33 | 0,53% | 16 | 3.467 | 31,4% | THEO DÕI (chưa phân biệt) |
| `Naomi's Collection` | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 14.566 | 1.587 | 9.178 | 8 | 0,50% | 8 | 0,50% | 3 | 4.855 | 37,5% | [immaterial] |
| `Cối xay gió` | Naomii | 5 | 14/10–19/10 | dừng sau 19/10 | 9.662 | 1.022 | 9.454 | 13 | 1,27% | 7 | 0,68% | 4 | 2.416 | 30,8% | [immaterial] |
| `Mèo đêm` | Naomii | 6 | 14/10–19/10 | dừng sau 19/10 | 8.479 | 715 | 11.859 | 5 | 0,70% | 4 | 0,56% | 1 | 8.479 | 20,0% | [immaterial] |
| `Thỏ ngủ` | Naomii | 5 | 14/10–19/10 | dừng sau 19/10 | 1.568 | 147 | 10.667 | 1 | 0,68% | 1 | 0,68% | 0 | — | 0,0% | [immaterial] |
| `Pink house 2` | Naomii | 4 | 14/10–18/10 | dừng sau 18/10 | 1.389 | 124 | 11.202 | 1 | 0,81% | 0 | 0,00% | 0 | — | 0,0% | [immaterial] |
| `Christmas` | Christmas | 3 | 14/10–19/10 | dừng sau 19/10 | 1.307 | 119 | 10.983 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Christmas tree` | Christmas | 4 | 14/10–18/10 | dừng sau 18/10 | 667 | 72 | 9.264 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |
| `Gấu xanh` | Naomii | 2 | 15/10–19/10 | dừng sau 19/10 | 312 | 37 | 8.432 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |

**Video** (đếm trên lượt phát)

| Creative | Ngày chạy | Video plays | Plays/Impr | Xem ≥3s | Hook rate (≥3s/Impr) | TG xem TB (s) | ThruPlay | ThruPlay/Impr | Hold (ThruPlay/≥3s) | Churn <3s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Thỏ xem phim` | 6 | 18.105 | 95% | 4.946 | 26,0% | 3,7 | 1.384 | 7,3% | 28,0% | 73% | 85% | 91% | 93% | 95% |
| `Chó 2` | 6 | 15.848 | 94% | 4.373 | 26,0% | 4,5 | 1.208 | 7,2% | 27,6% | 72% | 86% | 91% | 93% | 95% |
| `Bubblegum Christmas` | 6 | 10.515 | 95% | 2.954 | 26,6% | 4,1 | 868 | 7,8% | 29,4% | 72% | 84% | 91% | 93% | 94% |
| `Chó sofa` | 6 | 5.927 | 96% | 1.833 | 29,7% | 3,9 | 479 | 7,8% | 26,1% | 69% | 84% | 91% | 93% | 98% |
| `Naomi's Collection` | 6 | 1.478 | 93% | 384 | 24,2% | 3,3 | 69 | 4,3% | 18,0% | 74% | 89% | 95% | 98% | 99% |
| `Cối xay gió` | 5 | 983 | 96% | 282 | 27,6% | 3,9 | 96 | 9,4% | 34,0% | 71% | 82% | 89% | 91% | 94% |
| `Mèo đêm` | 6 | 501 | 70% | 106 | 14,8% | 2,7 | 22 | 3,1% | 20,8% | 79% | 91% | 94% | 96% | 97% |
| `Thỏ ngủ` | 5 | 141 | 96% | 46 | 31,3% | 4,2 | 10 | 6,8% | 21,7% | 67% | 85% | 91% | 94% | 94% |
| `Pink house 2` | 4 | 110 | 89% | 34 | 27,4% | 2,9 | 5 | 4,0% | 14,7% | 69% | 88% | 95% | 95% | 97% |
| `Christmas` | 3 | 111 | 93% | 28 | 23,5% | 3,0 | 5 | 4,2% | 17,9% | 75% | 86% | 94% | 95% | 98% |
| `Christmas tree` | 4 | 67 | 93% | 10 | 13,9% | 1,9 | 3 | 4,2% | 30,0% | 85% | 94% | 96% | 96% | 99% |
| `Gấu xanh` | 2 | 36 | 97% | 8 | 21,6% | 3,8 | 3 | 8,1% | 37,5% | 78% | 89% | 92% | 92% | 97% |

##### Campaign `Test creative_AA_ios_huonglnq_15/10` (nước ID) — 4 creative

**Hiệu suất**

| Creative | AdSet | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (₫) | Impression | CPM (₫) | Click | CTR | Link click | CTR link | Install | CPI (₫) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Cat 2` | ID_New | 5 | 15/10–19/10 | dừng sau 19/10 | 234.466 | 23.729 | 9.881 | 169 | 0,71% | 112 | 0,47% | 31 | 7.563 | 18,3% | TẮT |
| `Gấu đọc sách` | ID_New | 5 | 15/10–19/10 | dừng sau 19/10 | 36.353 | 3.563 | 10.203 | 28 | 0,79% | 21 | 0,59% | 14 | 2.597 | 50,0% | QUAN SÁT (chờ lặp lại) |
| `Cat` | ID_New | 5 | 15/10–19/10 | dừng sau 19/10 | 13.559 | 1.050 | 12.913 | 9 | 0,86% | 7 | 0,67% | 0 | — | 0,0% | [immaterial] |
| `Timelapse` | ID_New | 2 | 15/10–16/10 | dừng sau 16/10 | 237 | 25 | 9.480 | 0 | 0,00% | 0 | 0,00% | 0 | — | — | [immaterial] |

**Video** (đếm trên lượt phát)

| Creative | Ngày chạy | Video plays | Plays/Impr | Xem ≥3s | Hook rate (≥3s/Impr) | TG xem TB (s) | ThruPlay | ThruPlay/Impr | Hold (ThruPlay/≥3s) | Churn <3s | Churn <25% | Churn <50% | Churn <75% | Churn <100% |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Cat 2` | 5 | 22.295 | 94% | 6.186 | 26,1% | 4,3 | 1.669 | 7,0% | 27,0% | 72% | 85% | 91% | 94% | 97% |
| `Gấu đọc sách` | 5 | 3.134 | 88% | 1.190 | 33,4% | 4,5 | 172 | 4,8% | 14,5% | 62% | 89% | 94% | 96% | 98% |
| `Cat` | 5 | 530 | 50% | 96 | 9,1% | 3,2 | 26 | 2,5% | 27,1% | 82% | 93% | 97% | 98% | 98% |
| `Timelapse` | 2 | 23 | 92% | 4 | 16,0% | 1,0 | 0 | 0,0% | 0,0% | 83% | 96% | 100% | 100% | 100% |

#### 3.2.2 Google Ads — ID (Android)

| Campaign | Ad group | Ad (4 số cuối) | Ngày chạy | Chạy từ–đến | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ID_AA_and_huonglnq_19/10` | New creative | `…1685` | 1 | 20/10 | 3.787 | 598 | 6.334 | 25 | 4,18% | 2 | 1.894 | 8,0% |
| `ID_AA_and_huonglnq_19/10` | Naomi | `…6217` | 2 | 19/10–20/10 | 3.506 | 706 | 4.965 | 27 | 3,82% | 3 | 1.169 | 11,1% |

Google Ads UAC không trả chỉ số video theo ad trong bản xuất này; dữ liệu chỉ tới 20/10 (thiếu `config/google-ads-credentials.json` trên máy này nên không kéo thêm 21–22/10). Dưới cổng vật chất.


### 3.3 VN

#### 3.3.1 Google Ads — VN (Android)

| Campaign | Ad group | Ad (4 số cuối) | Ngày chạy | Chạy từ–đến | Chi (₫) | Impression | CPM (₫) | Click | CTR | Install | CPI (₫) | CVR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `VN_AA_and_huonglnq_19/10` | Naomi | `…1648` | 2 | 19/10–20/10 | 1.516 | 126 | 12.030 | 6 | 4,76% | 1 | 1.516 | 16,7% |
| `VN_AA_and_huonglnq_19/10` | New creative | `…8009` | 1 | 20/10 | 1.070 | 145 | 7.376 | 6 | 4,14% | 0 | — | 0,0% |

Dưới cổng vật chất; dữ liệu chỉ tới 20/10.


### 3.4 GB (Vương quốc Anh) — AppLovin

Campaign `US_AA_ios_huonglnq_15/10` (`ff87a1`; tên "US" nhưng nhắm nhiều nước), creative set `Creative_set_2026_10_14_11:24:38` chạy đa nước; chi 26,82 USD, 1.014 impression, 24 install. Dưới cổng vật chất theo nước.

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_PLAY | 7 | 16/10–22/10 | chạy 22/10 | 16,62 | 638 | 26,04 | 567 | 88,9% | 18 | 0,92 | 3,2% | THEO DÕI (thiếu đối chiếu) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_GRAPHIC | 7 | 15/10–21/10 | dừng sau 21/10 | 8,93 | 308 | 28,99 | 278 | 90,3% | 5 | 1,79 | 1,8% | THEO DÕI (chưa đủ chi) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | PLAY | 6 | 16/10–21/10 | dừng sau 21/10 | 0,69 | 42 | 16,41 | 30 | 71,4% | 1 | 0,69 | 3,3% | [immaterial] |
| `Creative_test_1510` | `ff87a1` | VIDEO_GRAPHIC | 5 | 15/10–20/10 | dừng sau 20/10 | 0,59 | 26 | 22,53 | 22 | 84,6% | 0 | — | 0,0% | [immaterial] |

### 3.5 AU (Úc) — AppLovin

Campaign `US_AA_ios_huonglnq_15/10` (`ff87a1`; tên "US" nhưng nhắm nhiều nước), creative set `Creative_set_2026_10_14_11:24:38` chạy đa nước; chi 7,80 USD, 303 impression, 3 install. Dưới cổng vật chất theo nước.

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_PLAY | 6 | 16/10–21/10 | dừng sau 21/10 | 4,78 | 204 | 23,41 | 182 | 89,2% | 2 | 2,39 | 1,1% | THEO DÕI (chưa đủ chi) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_GRAPHIC | 6 | 16/10–21/10 | dừng sau 21/10 | 2,56 | 79 | 32,43 | 67 | 84,8% | 1 | 2,56 | 1,5% | THEO DÕI (chưa đủ chi) |
| `Creative_test_1510` | `ff87a1` | VIDEO_GRAPHIC | 3 | 16/10–18/10 | dừng sau 18/10 | 0,24 | 11 | 22,24 | 11 | 100,0% | 0 | — | 0,0% | [immaterial] |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | PLAY | 3 | 17/10–21/10 | dừng sau 21/10 | 0,22 | 9 | 23,99 | 7 | 77,8% | 0 | — | 0,0% | [immaterial] |

### 3.6 CA (Canada) — AppLovin

Campaign `US_AA_ios_huonglnq_15/10` (`ff87a1`; tên "US" nhưng nhắm nhiều nước), creative set `Creative_set_2026_10_14_11:24:38` chạy đa nước; chi 6,49 USD, 189 impression, 3 install. Dưới cổng vật chất theo nước.

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_PLAY | 7 | 16/10–22/10 | chạy 22/10 | 3,76 | 117 | 32,11 | 109 | 93,2% | 3 | 1,25 | 2,8% | THEO DÕI (chưa đủ chi) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_GRAPHIC | 7 | 15/10–21/10 | dừng sau 21/10 | 2,69 | 66 | 40,79 | 62 | 93,9% | 0 | — | 0,0% | THEO DÕI (chưa đủ chi) |
| `Creative_test_1510` | `ff87a1` | VIDEO_GRAPHIC | 3 | 15/10–17/10 | dừng sau 17/10 | 0,03 | 3 | 9,45 | 2 | 66,7% | 0 | — | 0,0% | [immaterial] |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | PLAY | 2 | 16/10–21/10 | dừng sau 21/10 | 0,02 | 3 | 5,56 | 1 | 33,3% | 0 | — | 0,0% | [immaterial] |

### 3.7 IE (Ireland) — AppLovin

Campaign `US_AA_ios_huonglnq_15/10` (`ff87a1`; tên "US" nhưng nhắm nhiều nước), creative set `Creative_set_2026_10_14_11:24:38` chạy đa nước; chi 3,77 USD, 296 impression, 5 install. Dưới cổng vật chất theo nước.

| Creative set | Campaign (mã) | Format | Ngày chạy | Chạy từ–đến | Trạng thái | Chi (USD) | Impression | CPM (USD) | Click | CTR* | Install | CPI (USD) | CVR (install/click) | Đánh giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_PLAY | 6 | 16/10–21/10 | dừng sau 21/10 | 2,12 | 173 | 12,23 | 148 | 85,5% | 1 | 2,12 | 0,7% | THEO DÕI (chưa đủ chi) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | VIDEO_GRAPHIC | 7 | 15/10–21/10 | dừng sau 21/10 | 1,19 | 99 | 11,99 | 84 | 84,8% | 3 | 0,40 | 3,6% | THEO DÕI (chưa đủ chi) |
| `Creative_set_2026_10_14_11:24:38` | `ff87a1` | PLAY | 5 | 16/10–21/10 | dừng sau 21/10 | 0,33 | 16 | 20,81 | 10 | 62,5% | 1 | 0,33 | 10,0% | THEO DÕI (chưa đủ chi) |
| `Creative_test_1510` | `ff87a1` | VIDEO_GRAPHIC | 3 | 15/10–20/10 | dừng sau 20/10 | 0,14 | 8 | 17,36 | 5 | 62,5% | 0 | — | 0,0% | [immaterial] |

---

## 4. Đánh giá và đề xuất

### 4.1 Quyết định theo creative

Chỉ liệt kê creative có nhãn khác `[immaterial]` hoặc chiếm phần lớn chi. Một chuẩn hiệu chỉnh cho mọi nhãn; nhãn "thắng" chọn khi thấy số nên chịu thiên lệch người thắng.

| Creative | Nước × Network | Chỉ số chính | Nhãn theo số | Quyết định | Lý do / điều kiện |
|---|---|---|---|---|---|
| `Thỏ xem phim` (campaign `anhdm_22/9`) | US × Meta | Chi 6.662.439 ₫ · CPI 50.473 ₫ · hook rate 26,7% · TG xem 4,0s | TẮT | **GIỮ, không scale** | Nguyên nhân giảm so với 05–13/10 chưa xác định (4.2). Chạy adset thử trước khi đổi chi |
| `Cat 2` (adset `US_New`) | US × Meta | 18 install / 1.706 impression · CPI 21.878 ₫ · hook rate 36,1% · TG xem 5,6s | QUAN SÁT | Đưa vào adset thử, chưa nâng chi riêng | So với hai creative thật còn lại cùng campaign không phân biệt được (p = 0,37); adset mới, nhiều thay đổi cấu hình 19–20/10; không có chi từ 22/10 |
| `Cat 2` (adset `ID_New`) | ID × Meta | CPI 7.563 ₫ · 31 install | TẮT | Giữ nguyên trạng thái tắt | Adset đang PAUSED (thủ công 19/10) |
| `Gấu đọc sách` (adset `ID_New`) | ID × Meta | CPI 2.597 ₫ · 14 install | QUAN SÁT | Không đề xuất | Adset đang PAUSED |
| `Late night coloring with me…` | US × TikTok | CPI 22.576 ₫ (2 ad_id gộp) · hook 2s 32,9% | QUAN SÁT | Cấp thêm chi trong cùng campaign, đọc lại ở ≥50 install | Mẫu nhỏ, chọn khi thấy số |
| `create more than consume…` | US × TikTok | CPI 29.970 ₫ · p50 retention cao nhất | THEO DÕI | Giữ, theo dõi | Không qua chuẩn hiệu chỉnh |
| 4 video tải lên: `Mèo cá 2`, `Gấu sofa`, `Brush_GIới thiệu`, `Timelapse 3` | US × TikTok | 0–1 install trên 1.325–1.971 impression mỗi video | — | Hạ ưu tiên, không tắt ở kỳ này | Chọn theo kết quả yếu nên không dùng để kiểm định; ngày 20–22/10 chưa chín |
| Các set AppLovin | US × AppLovin | Chưa set nào đạt cổng phán quyết | THEO DÕI / CHỜ | Giữ nguyên tới mốc 26/10 | Mẫu nhỏ (set lớn nhất 28 install); mốc 26/10 lấy từ báo cáo AppLovin 22/10, chưa được duyệt |
| Đuôi dài Meta US (13 dòng ad) và TikTok (81 ad ở `_12/10`) | US × Meta, TikTok | Meta: 866.001 ₫, 7 install; TikTok: 1.402.710 ₫, 36 install | [immaterial] | Chưa tắt | Nhiều ad mới (<3 ngày) và ngày chưa chín; quy tắc tắt ở 4.3 bước 5 |

### 4.2 Phát hiện cấp campaign

**Meta US — campaign `US_AA_ios_anhdm_22/9` (`Thỏ xem phim` chiếm 94% chi 14–22/10 và 82% chi 05–13/10).** Số cấp campaign vì chỉ bản breakdown placement có link click.


| Giai đoạn | Chi (₫) | Install | CPI (₫) | IPM | CTR link | Install / link click* |
|---|---|---|---|---|---|---|
| 22-30/9 (khởi động) | 3.028.127 | 115 | 26.332 | 7,01 | 1,52% | 46,0% |
| 01-03/10 (tăng ngân sách 400k→1M) | 2.582.824 | 41 | 62.996 | 3,08 | 1,28% | 24,1% |
| 04-12/10 | 8.407.045 | 260 | 32.335 | 6,22 | 1,33% | 46,8% |
| 05-13/10 (kỳ đối chiếu cũ) | 7.872.675 | 239 | 32.940 | 6,01 | 1,29% | 46,7% |
| 22/9-4/10 (nền dài) | 6.798.480 | 193 | 35.225 | 5,43 | 1,44% | 37,6% |
| 14-22/10 | 7.073.237 | 142 | 49.812 | 3,97 | 1,55% | 25,7% |
| 14-19/10 (đã chín) | 4.854.577 | 110 | 44.133 | 4,54 | 1,64% | 27,6% |

\* Install / link click là tỉ số hỗn hợp (install gồm view-through, SKAN, ước lượng) trên link click; không đo hành vi sau click thuần.

- **Kết luận:** 14–22/10 thấp hơn 05–13/10 (kiểm định hoán vị theo ngày: IPM p = 0,0017; install/link click p = 0,0002), nhưng 14–19/10 (đã chín) so với nền dài 23/09–04/10 chưa phân biệt được (IPM p = 0,20; install/link click p = 0,10) và 01–03/10 đã thấp ngang mức hiện tại khi chưa có bản app nào mới.
- **Đã loại / còn mở:** chuẩn hoá mix placement không giải thích mức giảm IPM (3,89 ở mix cũ so với 3,97 thực) và giải thích khoảng ¼ mức giảm install/link click; Apple AppReferrer US 21,3% (22/09–04/10) → 28,8% (05–13/10) → 19,5% (14–18/10) nhưng 30,0% ở 16–18/10, StoreSearch cài/PPV 1,68 → 2,38 → 2,14, TikTok không gãy ở 13–14/10 nên giả thuyết trang store/bản app không được dữ liệu ủng hộ. Còn mở: đối tượng adset `Naomii` sửa 05/10 17:57 (thêm Nữ, loại iPhone ≤12, iOS ≥26) ngay trước đoạn cao; hồi quy về nền; hao mòn creative (ad chạy từ 22/09, tần suất 9 ngày 1,37); đo lường và độ chín.
- **Nhật ký thay đổi (Meta activity log, giờ +07):** 01/10 17:36, 02/10 00:32, 02/10 12:53 ngân sách campaign 400.000 → 600.000 → 800.000 → 1.000.000 ₫ (API 23/10 trả 800.000 ₫, log không có sự kiện giảm: hai nguồn lệch); 05/10 17:57 sửa đối tượng adset `Naomii`; 15/10 16:53 tạo campaign Test creative (3 adset) và nhân bản `Thỏ`, `Chó sofa`, `Mèo đêm`, `Chó 2`; 19/10 14:48 tắt `ID_AA_ios_huonglnq_14/10` và `ID_New`; 19/10 16:44 và 22:13 ngân sách `Naomii` (Test) 50.000 → 100.000 và `US_New` 100.000 → 200.000 ₫, thêm 4 ad vào `US_New`; 20/10 09:30–09:31 vị trí `US_New`, `Naomii` (Test) thu hẹp về Instagram; 21/10 15:59 tạo `US_Color peek`.


**TikTok US — cấp tài khoản theo giai đoạn** (cấu trúc campaign khác nhau, đọc kèm cột ghi chú):


| Giai đoạn | Cấu trúc campaign | Chi/ngày (₫) | Install/ngày | CPI (₫) | Install/click | IPM |
|---|---|---|---|---|---|---|
| 05–12/10 | `US_AA_ios_anhdm_28/9` (+ campaign nhỏ khác) | 1.143.240 | 36,4 | 31.429 | 33,6% | 4,10 |
| 14–18/10 | `US_AA_ios_huonglnq_12/10` (một campaign) | 300.079 | 11,8 | 25.430 | 39,1% | 4,31 |
| 19–22/10 | `_12/10` + 4 bản nhân bản (`_19/10` … `_22/10`) | 943.286 | 21,25 | 44.390 | 28,6% | 2,04 |

Chi phí biên cấp tài khoản từ 14–18/10 sang 19–22/10: +643.207 ₫/ngày đi kèm +9,45 install/ngày (sai số chuẩn 2,77), tức ≈68.064 ₫ mỗi install thêm, khoảng ±1,96 sai số chuẩn 43.229–159.964 ₫; đây là so hai giai đoạn liền kề, không phải thử nghiệm có kiểm soát. 4 campaign nhân bản cộng 1.770.155 ₫ cho 36 install (CPI 49.171 ₫), 33,6% chi TikTok cả kỳ. 14–18/10 là đáy chi khi tắt `US_AA_ios_anhdm_28/9`, trong khi cấu trúc cũ đó chi ~1.143.240 ₫/ngày ở CPI 31.429 ₫, nên CPI 25.430 ₫ không phải mức duy trì được ở quy mô lớn.

**Phương án cần quyết:**

| Quyết định | Phương án | Khuyến nghị và giả định |
|---|---|---|
| Meta US — `Thỏ xem phim` | A. Giữ nguyên mức chi · B. Giữ + mở adset thử cùng đối tượng, 3 ad (bản sao `Thỏ`, `Cat 2`, `Mèo đêm`), 200.000 ₫/ngày × 7 ngày (1,4 triệu ₫) · C. Chuyển ngay phần lớn chi sang ad thử | **B.** Giả định: CPI nền trước suy giảm ≈33.000–35.000 ₫ (05–13/10 và 22/09–04/10); KB không có KPI paid nên ngưỡng 40.000/50.000 ₫ là mức nền +15% và mức hiện tại, không phải ngưỡng lãi-lỗ |
| TikTok US — cấu trúc campaign | A. Giữ 4 campaign ở ~943.000 ₫/ngày · B. Gom về 1 campaign, trần 500.000 ₫/ngày · C. Quay về 300.000 ₫/ngày | **B.** Giả định: CPI mục tiêu ≈33.000 ₫ (nền 14–18/10 +30%); chi phí biên 68.064 ₫ vượt xa mức này. Nếu sau 4 ngày chín CPI tài khoản >40.000 ₫ thì chuyển sang C |


### 4.3 Next Steps

Ngưỡng là mức so với nền nội bộ (không có KPI paid trong KB): nền Meta US trước suy giảm ≈33.000–35.000 ₫, nền TikTok 14–18/10 ≈25.000 ₫ (đáy) và 31.400 ₫ (cấu trúc cũ). Mọi ngưỡng đọc trên ngày đã chín (≥3 ngày tuổi).

| # | Hành động | Loại | Target / điều kiện đọc kết quả | Thời hạn | Owner |
|---|---|---|---|---|---|
| 1 | Meta US: mở adset thử cùng đối tượng với `Naomii` (Nữ 18–45, iPhone/iPad iOS ≥26, vị trí Instagram), 3 ad: bản sao `Thỏ xem phim`, `Cat 2`, `Mèo đêm`; 200.000 ₫/ngày × 7 ngày; giữ nguyên chi của `anhdm_22/9` | Test | Cuối ngày 7, trên install chín: bản sao `Thỏ` CPI ≤40.000 ₫ → nguyên nhân thuộc adset cũ, chuyển chi sang adset mới. Bản sao `Thỏ` ≥50.000 ₫ và `Cat 2` hoặc `Mèo đêm` ≤40.000 ₫ → creative mòn, chuyển chi sang ad thắng. Cả ba ≥50.000 ₫ → nguyên nhân môi trường, không sửa bằng creative; hạ trần Meta US về 600.000 ₫/ngày. 40.000–50.000 ₫: giữ nguyên, gia hạn 7 ngày | 7 ngày (đến 30/10) | UA |
| 2 | TikTok US: gom `_19/10`…`_22/10` về một campaign; đặt trần tài khoản 500.000 ₫/ngày | Giữ / Giảm | Sau 4 ngày chín: CPI tài khoản ≤33.000 ₫ → giữ; 33.000–40.000 ₫ → đọc lại sau 4 ngày; >40.000 ₫ → về 300.000 ₫/ngày | 4 ngày chín (đến 27/10 cho dữ liệu 23–26/10) | UA |
| 3 | `Late night coloring with me…`: cấp thêm chi trong cùng campaign, không nâng trần tài khoản | Test | Đạt ≥50 install thì đọc lại bằng cùng chuẩn hiệu chỉnh | 7 ngày | UA |
| 4 | AppLovin: giữ nguyên các set tới 26/10; set còn CPI Mỹ >4,0 USD sau mốc thì giảm chi; upload lại playable đã gắn Playable Analytics | Giữ + sửa | CPI Mỹ ≤4,0 USD; `html_displayed` >0 | 26/10 | UA |
| 5 | Dọn đuôi dài: chưa làm ở kỳ này. Quy tắc cho lần kéo lại: chỉ tắt ad đã ≥3 ngày chi, ≥600 impression, 0 install trên install chín, thuộc campaign đang ENABLE, và gộp theo tên creative trước | Quy tắc | Không áp cho ad đã nằm trong adset thử của bước 1 | Kéo lại ngày 26–27/10 | UA |
| 6 | Khai KPI paid cho AA (CPI mục tiêu hoặc doanh thu kỳ vọng mỗi lượt cài theo nước) và đưa giá trị sau cài vào quyết định thay cho CPI một mình | Dữ liệu | Có KPI thì ngưỡng 40.000/50.000 ₫ ở trên được thay bằng ngưỡng lãi-lỗ | Trước báo cáo kế tiếp | Leader MKT / UA |
| 7 | Kéo lại Meta và TikTok sau 3–5 ngày (`python scripts/meta_creative_daily_pull.py` và `python scripts/tiktok_ads_pull.py --extras ad,geo`); nhờ người giữ khoá Google Ads kéo 21–22/10 | Dữ liệu | Δ CPI Meta US 14–22/10 khi chín | 26–27/10 | UA |

### 4.4 Hướng cải thiện theo chỉ số video

Chỉ số video là chẩn đoán (Tier 3); phân tích nội dung từng giây (frame, OCR, lời thoại) chưa chạy nên các hướng dưới đây suy từ số và từ tên/caption ad, không từ nội dung video. Tương quan hạng (Spearman) giữa chỉ số và IPM ở các ad ≥1.000 impression, trong cùng một nước (n nhỏ, p theo hoán vị):

| Network × nước | CTR ↔ IPM | Hook ↔ IPM | TG xem TB ↔ IPM | Đọc |
|---|---|---|---|---|
| Meta US | ρ = 0,37 (n = 6, p = 0,490) | hook 3s: ρ = 0,77 (n = 6, p = 0,104) | ρ = 0,94 (n = 6, p = 0,015) | n = 6: chỉ đủ để xếp thứ tự quan sát, không kết luận |
| Meta ID | ρ = 0,17 (n = 9, p = 0,682) | hook 3s: ρ = 0,58 (n = 9, p = 0,106) | ρ = 0,48 (n = 9, p = 0,205) | n = 9: cùng cảnh báo |
| TikTok US | ρ = 0,92 (n = 13, p < 0,001) | hook 2s: ρ = 0,34 (n = 13, p = 0,261) | ρ = 0,48 (n = 13, p = 0,097) | CTR đi cùng IPM chặt hơn hook; install đến từ click nên khoảng cách giữa các ad nằm ở bước bấm |

- **Meta:** phần lớn lượt phát rời trước 3 giây (churn <3s 71% ở trung vị các creative US) và gần như không ai xem hết (churn <100% 98%). `Thỏ xem phim` có hook rate 26,7% và TG xem 4,0s, thấp hơn `Chó sofa` (39,6%, 5,2s) và `Cat 2` (36,1%, 5,6s). Hướng thử: biến thể của `Thỏ xem phim` đổi 3 giây đầu (giữ nguyên thân video), chạy trong adset thử ở 4.3 bước 1 và đọc bằng CPI, không chỉ bằng hook rate. `Mèo đêm` ở campaign `anhdm_22/9` chỉ có 80 lượt phát trên 305 impression (hook rate 6,2%): phần lớn hiển thị không phát video, nên chỉ số video của dòng này không đọc được.
- **TikTok:** Spark Ads có hook 2s 24,8% so với 15,2% của video tải lên, nhưng CPI hai nhóm ngang nhau ở cùng 4 ngày 19–22/10 (42.136 so với 39.764 ₫) vì CPM Spark cao gấp ~2,3 lần; hai nhóm nằm ở hai adgroup khác nhau nên chênh CPM có thể đến từ tệp đối tượng. Hướng thử: A/B trong cùng adgroup cho 2 giây đầu của video tải lên, tiêu chí thắng là CPI hoặc install/impression chứ không phải hook; ưu tiên xem bước bấm (CTR, lời kêu gọi) vì CTR đi cùng IPM chặt nhất ở bảng trên — một phần do cấu tạo (IPM = CTR × CVR), nên đây là chỉ báo chỗ nên nhìn trước chứ không phải bằng chứng nhân quả.
- **AppLovin:** không có chỉ số video theo creative; việc cần làm là gắn Playable Analytics cho 9 playable để đo endcard → store, và tách ngân sách theo nước vì campaign `_15/10` đang chi ngoài US.

---

## 5. Ghi chú

### Methodology

- **Đơn vị creative:** Meta = ad theo (campaign, adset, ad) và nước từ breakdown của Meta (số lấy từ bản kéo creative × nước × ngày, khớp bản spine: 363 install, 127.911 impression, 1.630 click, 9.483.492 ₫); TikTok = `ad_id` (nước từ bản breakdown geo: mọi dòng có chi đều là US; khớp bản geo: 5.273.536 ₫, 144 install); AppLovin = creative set × `ad_creative_type` × nước (cấp asset và playable không có install).
- **Nhãn "Đánh giá":** mỗi creative so với phần còn lại của campaign (hoặc chính nó 05–13/10 khi chiếm ≥50% chi campaign, hoặc cả nước × network) bằng xác suất Poisson trên install, MỘT chuẩn hiệu chỉnh Bonferroni cho mọi nhãn (0,05 ÷ số creative ≥200 impression ở nước × network). `TẮT` = vượt cổng vật chất, chi ≥10× CPI nền campaign, xác suất thấp hơn đối chứng dưới ngưỡng. `GIỮ / SCALE` = cùng điều kiện, xác suất cao hơn dưới ngưỡng. `QUAN SÁT` = ≥8 install, xác suất cao hơn dưới ngưỡng nhưng chưa đủ chi. `CHỜ` = chi bắt đầu từ 20/10. `[immaterial]` = chi <1.000.000 ₫ (hoặc <38,65 USD) và <5% chi nước × network. Meta phân bổ chi theo kết quả sớm nên IPM từng ad trong cùng adset không độc lập; creative "thắng" chọn khi thấy số nên chịu thiên lệch người thắng.
- **Chuỗi theo ngày:** kiểm định hoán vị trên giá trị ngày. **Chuẩn hoá placement:** tỉ trọng impression của 05–13/10 áp lên tỉ lệ within từng placement (Reels, Feed, Stories).
- **Trạng thái:** cột "Trạng thái" trong bảng là quan sát từ chi theo ngày; ENABLE/DISABLE/ACTIVE/PAUSED từ API TikTok và Meta tại 23/10; thao tác cài đặt từ nhật ký thay đổi Meta; TikTok chỉ có `modify_time` của campaign.

### Caveats

- **Độ chín install:** install Meta ổn định sau ~2–3 ngày (14–19/10 không đổi giữa lần kéo 22/10 11:46 và 23/10; ngày 20/10 đi từ 9 lên 20 giữa hai lần kéo đó); TikTok cộng thêm ~1 install mỗi ngày trong 4 ngày đầu. Ngày 20–22/10 của cả hai kênh đang bị đếm thiếu; sổ độ phủ 0,00% chỉ đối chiếu chi tiêu, không đối chiếu install.
- Install Meta và TikTok không có dòng nào trong Singular (nguồn chỉ có Organic và AppLovin; kết nối Facebook báo lỗi đăng nhập ngày 22/10); AppLovin 93 so với Singular 88, chênh do Singular chưa chốt 22/10 UTC.
- Meta: `Video plays` khác `Impression` (một phần hiển thị không phát video, ví dụ `Mèo đêm`); mẫu dưới 500 impression cho tỉ lệ video nhiễu. `CTR` Meta ở cột "CTR" là mọi click, CTR link là link click.
- Meta spine có hai bản ghi trùng (campaign `US_AA_anhdm_22/9` và `US_AA_ios_anhdm_22/9`) trong 28/09–06/10; đã khử trùng ở PoP và chuỗi theo ngày, không ảnh hưởng 14–22/10.
- Nhật ký Meta và API lệch nhau về ngân sách campaign `anhdm_22/9` (log 1.000.000 ₫ từ 02/10, API 800.000 ₫ ngày 23/10). Nhật ký chỉ ghi cài đặt, không chứng minh nguyên nhân; không có sự kiện nào cho adset `Naomii` chính từ 05/10 17:57 đến 20/10.
- Apple App Store Connect: ngày 15/10 `AppReferrer` ghi 0/71 (nghi lỗi hoặc trễ), nguồn gộp mọi app giới thiệu; dữ liệu chỉ tới 18/10.
- AppLovin: CTR do AppLovin tự báo (80–97%), không dùng; ngày 22/10 UTC chưa ổn định. Google Ads chỉ tới 20/10; bản xuất cấp ad lệch bản cấp campaign khoảng 5% về chi (ID 7.293 so với 6.940 ₫; VN 2.585 so với 2.542 ₫), chưa giải thích được — bảng dùng cấp ad.

### Bản đồ năng lực

| Việc | Trạng thái | Lý do |
|---|---|---|
| Kéo Meta creative × nước × ngày kèm video (công cụ mới `scripts/meta_creative_daily_pull.py`); TikTok ad-level (`--extras ad` trong `scripts/tiktok_ads_pull.py`); AppLovin 4 cấp; Singular | Chạy được | Đã kéo tới 22/10, độ phủ chi OK |
| Nhật ký thay đổi Meta (`activities`) và trạng thái campaign/adset Meta, TikTok | Chạy được | Graph API và MCP; chưa gắn vào công cụ kéo có sẵn nên kết quả nằm trong báo cáo này |
| Google Ads kéo 21–22/10 | Chặn | Thiếu `config/google-ads-credentials.json` trên máy này (FileNotFoundError) |
| Product Page Optimization / Custom Product Page / lịch sử đổi trang store | Chặn | App Store Connect API trả 401 NOT_AUTHORIZED; ảnh chụp Store Listing mới nhất trong repo là 14/09 |
| Chỉ số video AppLovin theo creative; Google Ads video theo ad | Không có | Nguồn không trả |
| Phân tích nội dung từng giây (frames, OCR, lời thoại, retention curve) | Chưa thử | Quy trình `meta-ads-creative-review` chỉ chạy Meta và cần chốt số creative trước |
| Doanh thu / giá trị sau cài theo creative | Không có | Meta/TikTok không vào Singular; AppLovin chỉ có doanh thu cấp campaign × nước; KPI paid chưa khai |
| Kiểm đối kháng bằng model khác | Chặn | Codex trả 401 (`api.openai.com/v1/responses`, thiếu thông tin đăng nhập); lượt 1 chạy bằng Claude |

### Điều chỉnh sau lượt kiểm độc lập (bản trước)

| Phát hiện (mức) | Xử lý |
|---|---|
| Chẩn đoán "rơi sau click do store/bản app" dựng trên baseline cao; `install/link click` không phải sau-click; Stories ngược chiều (Critical) | Chấp nhận. Chuỗi 22/09–22/10, nền dài, chuẩn hoá placement, kiểm định theo ngày; đổi nhãn tỉ số; bỏ khẳng định nguyên nhân (mục 4.2) |
| Hạ TẮT xuống GIỮ bằng CTR link (Simpson) và lập luận rủi ro tập trung (Critical) | Chấp nhận phần CTR link. Giữ quyết định GIỮ không scale nhưng đổi lý do và thay "giữ 5 ngày rồi hỏi" bằng adset thử |
| TikTok sai đơn vị, chi phí biên không có khoảng, mâu thuẫn Root cause–Giải pháp (Critical) | Chấp nhận. Dựng lại cấp tài khoản, chi phí biên kèm khoảng, không dồn về Spark, thêm giả thuyết nhân bản |
| Hai nguồn đối chứng không độc lập; "TikTok chỉ có dữ liệu từ 14/10" sai (Critical) | Chấp nhận. Bỏ khẳng định; thêm ASC theo cửa sổ, StoreSearch, TikTok từ 05/10 |
| Bỏ qua nhật ký thay đổi Meta (Critical) | Chấp nhận. Kéo `activities`, thêm nhật ký; bỏ câu hỏi "mở lại ID" vì log ghi đã tắt thủ công |
| Độ chín install chưa kiểm (Critical) | Chấp nhận. So các lần kéo, thêm cửa sổ 14–19/10 và caveat |
| Nhãn ỨNG VIÊN / nâng chi `Cat 2`, "phụ thuộc thị trường" (Critical) | Chấp nhận. Nhãn QUAN SÁT, p so với hai creative thật còn lại, bỏ kết luận theo thị trường |
| Quyết định chỉ dựa trên CPI, không có giá trị sau cài (Critical) | Chấp nhận một phần: ghi thành khoảng trống dữ liệu và bước 6; bỏ đề xuất mở lại ID |
| Chuẩn thống kê bất đối xứng, khái quát Christmas (Critical) | Chấp nhận. Một chuẩn hiệu chỉnh; hạ nhãn `create more than consume…` và `Bubblegum Christmas`; bỏ kết luận Christmas |
| Điều kiện dừng đã thoả sẵn hoặc đặt bằng mức xấu (Critical) | Chấp nhận. Ngưỡng theo nền trước suy giảm, quy tắc đọc kết quả có nhánh |
| Tắt đuôi dài theo nhãn nhóm (Critical) | Chấp nhận. Không tắt ở kỳ này; quy tắc chỉ áp cho ad ≥3 ngày đã chín, gộp theo tên |
| Brief hook không dịch ra CPI, mẫu thắng chọn khi thấy kết quả (Critical) | Chấp nhận. Hạ mức tin, tiêu chí thắng theo CPI, ghi rõ chưa phân tích nội dung |
| Chốt trộn CPI gộp nhiều nước (Major); đơn vị lẫn lộn trong bảng Thỏ (Major) | Chấp nhận. Tách theo nước; ghi rõ cấp campaign và cấp ad |
| Playable 37% so với 64% (Minor); quyết định lưỡng phân (Minor) | Chấp nhận. Sửa số; mỗi quyết định có 3 phương án và khuyến nghị |
