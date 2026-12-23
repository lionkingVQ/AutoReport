# [BÁO CÁO PAID ADS] — AppLovin, Artasy iOS, 14–21/10/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-10-22
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period so sánh:** PoP: không có — dòng AppLovin đầu tiên trong lịch sử Singular của AA (từ 12/04/2026) là ngày 14/10/2026, trước đó chưa chạy | YoY: không có
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/AppLovin/applovin_{campaign,creative,device_placement,playable,campaign_goal}_daily_usd_AA.csv` · `products/AA/Raw Data/UA/Attribution/Singular/singular_campaign_daily_AA.csv` · `Raw Data/FX/usdvnd_daily.csv`
**Scope:** Kênh AppLovin (phía nhà quảng cáo), app Artasy iOS, mọi nước có chi: US 80,2% · GB 11,9% · AU 3,4% · CA 2,8% · IE 1,7% (theo chi). Tiền gốc USD, không quy đổi. 5 campaign, loại tối ưu `IAP_ROAS` ×4 và `CPP` ×1; không có campaign mục tiêu tương tác hay branding. Ngày theo UTC của AppLovin, kéo lúc 06:35 UTC 22/10 (sau mốc ổn định 06:00 UTC).

---

## 0. Chốt

- **Tình hình:** 8 ngày chi 226,19 USD → 78 install (AppLovin = Singular), CPI 2,90 USD; Singular ghi 220,37 USD doanh thu, ROAS 97,4% từ khoảng 5 giao dịch.
- **Nguyên nhân chính:** Campaign 15/10 chiếm 47,1% chi (CPI 1,84 USD, 42,1% chi của nó ra ngoài Mỹ); 3 campaign đặt tên 19/10 chiếm 49,3% chi, mới 1–3 ngày, CPI Mỹ 4,78–8,80 USD.
- **Cần quyết:** (1) Gật mốc đánh giá 26/10: campaign nào còn CPI Mỹ >4,0 USD hoặc ROAS D7 dưới mục tiêu thì giảm chi; (2) Campaign 15/10 giữ đa nước hay tách riêng Mỹ.
- **Rủi ro lớn nhất:** ROAS dựa trên khoảng 5 giao dịch và 78 install; hiển thị (CPM, IPM, CTR 88,9%) chỉ có số AppLovin tự báo, không có nguồn đối chứng.

---

## 1. Executive Summary

### AppLovin iOS

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 3 campaign 19/10 chi 111,41 USD (49,3%), CPI Mỹ 4,78 / 8,80 / 7,82 USD so với 2,68 USD của campaign 15/10 (Mỹ) | Mới 1–3 ngày, còn trong pha học 3–7 ngày; ROAS Singular đến nay 106% (1 giao dịch), 0%, 0% so với mục tiêu 130–135% | Giữ nguyên đến 26/10 (đủ 7 ngày), sau đó giảm chi campaign còn CPI Mỹ >4,0 USD hoặc ROAS dưới mục tiêu. Trần tiết kiệm 65,9 USD (36,7 + 18,9 + 10,3) | CPI Mỹ ≤4,0 USD; ROAS D7 ≥ mục tiêu campaign |
| P1 | Campaign 15/10 tên "US" nhưng 44,83 USD (42,1%) chi ở GB/AU/CA/IE; CPI gộp 2,90 USD không phải số Mỹ (Mỹ: 181,36 USD, 43 install, CPI 4,22 USD) | Campaign nhắm nhiều nước; GB (1,12 USD) và IE (0,75 USD) kéo CPI gộp xuống | Nếu mục tiêu là Mỹ: tách campaign Mỹ riêng với ROAS mục tiêu riêng. Nếu giữ đa nước: báo cáo luôn tách theo nước | CPI Mỹ báo riêng, không dùng CPI gộp |
| P2 | Playable Analytics trả 0 sự kiện (`html_displayed`, `cta_clicked`, `endcard_shown`) ở cả 7 playable: 2.216 hiển thị, 137,38 USD (60,7% chi) | File nguồn của `cute-1940440001` và `magic-2820160001` đã có hook từ commit 20/10 20:03 (+07) nhưng sự kiện = 0 → bản đang chạy nhiều khả năng là bản upload trước đó. Trường còn thiếu: ngày upload từng asset lên AppLovin | Upload lại bản đã gắn Playable Analytics cho các playable đang chạy | `html_displayed` >0; tính được tỷ lệ endcard → store |
| P3 | Phone / REWARDED_INTER: CPI 4,07 USD, CPM 94,8 USD; 3 ô còn lại CPI 2,40–2,70 USD | 17 install trong ô, dưới ngưỡng 50 install để kết luận | Chưa đổi gì; theo dõi tới khi mỗi ô đạt 50 install | CPI ô cao nhất ≤1,5× ô thấp nhất |
| P3 | `black_view_error` 46 lần (2,1% hiển thị playable), cao nhất `autumn-mug` 2,8% và `bunny-campfire` 2,6% | Lỗi hiển thị phía playable; `rendering_error` 4 và `runtime_error` 7 | Đưa lỗi vào brief cho Creative khi upload lại bản mới | `black_view_error` <1% hiển thị |

---

## 2. Bảng số tổng

| Metric | 14–21/10 | Ghi chú |
|---|---:|---|
| Spend (USD) | 226,19 | 28,27 USD/ngày; chi/ngày từ 8,14 (14/10) lên 58,37 (21/10) |
| Impression | 3.589 | Số AppLovin tự báo |
| Click | 3.189 | Singular 3.198 (ghép ngày Singular 14–22/10) |
| Install (`conversions`) | 78 | Singular 78 |
| CPI (USD) | 2,90 | Mỹ riêng: 4,22 |
| CVR (Install/Click) | 2,45% | |
| IPM | 21,7 | Install/1.000 hiển thị |
| CPM (USD) | 63,0 | |
| CTR | 88,9% | Không dùng để đánh giá: tỷ lệ bất thường, mẫu số là hiển thị AppLovin tự báo |
| Doanh thu Singular (`revenue_actual`) | 220,37 USD | ROAS 97,4%; mọi dòng có `revenue_1d` = `revenue_7d` = `revenue_actual` |
| Số đơn AppLovin (`sales`) | 3 | Singular cộng ra khoảng 5 giao dịch (3 × 55,99 + 25,98 + 26,42), suy từ tổng vì file không có số đơn |

Không có KPI CPI hoặc ROAS riêng cho AppLovin trong KB của AA. Mục tiêu đang đặt trên campaign: ROAS D7 125–140% (`campaign_roas_goal`, `optimization_day_target` = 7).

---

## 3. Detail Report — AppLovin iOS

### 1. Bảng số liệu

**Theo campaign** (mã = 6 ký tự đầu `campaign_id_external`; 3 campaign trùng tên `US_AA_ios_huonglnq_19/10`):

| Campaign | Loại / mục tiêu | Ngày có chi | Chi (USD) | % chi | Install | CPI | IPM | CPM | Doanh thu Singular | ROAS |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ff87a1` (15/10) | IAP_ROAS 125–140% | 15–21/10 (7) | 106,51 | 47,1% | 58 | 1,84 | 22,6 | 41,5 | 108,39 | 101,8% |
| `58981e` (19/10, set Winter) | IAP_ROAS 135% | 19–21/10 (3) | 52,78 | 23,3% | 6 | 8,80 | 22,1 | 194,7 | 55,99 | 106,1% |
| `c652f7` (19/10, set Animal) | IAP_ROAS 130% | 19–21/10 (3) | 43,00 | 19,0% | 9 | 4,78 | 19,9 | 94,9 | 0,00 | 0% |
| `1dad86` (19/10, set Thỏ gấu) | IAP_ROAS 130% | 21/10 (1) | 15,63 | 6,9% | 2 | 7,82 | 10,3 | 80,2 | 0,00 | 0% |
| `10b8fb` (14/10) [immaterial] | CPP, bid goal 10 USD (14/10) | 14–15/10 (2) | 8,28 | 3,7% | 3 | 2,76 | 28,8 | 79,6 | 55,99 | 676,6% |

Ghép Singular theo mã campaign: install và click khớp từng campaign (58/6/9/2/3 install; 2.291 / 240 / 402 / 174 / 91 click so với AppLovin 2.285 / 238 / 402 / 173 / 91). `10b8fb` dưới cổng trọng yếu (3,7% chi, 8,28 USD) nên không xếp hạng; ROAS 676,6% là 1 giao dịch.

**Theo nước** (không xếp hạng chéo thị trường; chỉ nêu tỷ trọng):

| Nước | Chi (USD) | % chi | Install | CPI | Campaign có chi |
|---|---:|---:|---:|---:|---|
| US | 181,36 | 80,2% | 43 | 4,22 | cả 5 |
| GB | 26,81 | 11,9% | 24 | 1,12 | chỉ `ff87a1` |
| AU | 7,80 | 3,4% | 3 | 2,60 | chỉ `ff87a1` |
| CA | 6,45 | 2,8% | 3 | 2,15 | chỉ `ff87a1` |
| IE | 3,77 | 1,7% | 5 | 0,75 | chỉ `ff87a1` |

Ngoài Mỹ chiếm 19,8% chi nhưng 44,9% install (35/78). Riêng Mỹ, `ff87a1` có CPI 2,68 USD (23 install), sau ngày học đầu (16–21/10) là 2,27 USD (21 install); gộp mọi nước sau ngày học là 1,58 USD.

**Theo creative** (hàng ≥11,31 USD tức ≥5% chi; hàng còn lại gộp, [immaterial]):

| `ad_creative_type` | Creative set | Chi (USD) | % chi | Install | CPI | IPM | Ghi chú |
|---|---|---:|---:|---:|---:|---:|---|
| VIDEO_PLAY | `Creative_set_2026_10_14_11:24:38` | 61,99 | 27,4% | 40 | 1,55 | 25,0 | set của `ff87a1`, đã qua pha học |
| VIDEO_GRAPHIC | `Creative_set_2026_10_14_11:24:38` | 40,51 | 17,9% | 19 | 2,13 | 21,2 | cùng set |
| VIDEO_PLAY | `19/10_Animal` | 27,08 | 12,0% | 5 | 5,42 | 17,5 | pha học |
| VIDEO_GRAPHIC | `19/10_Winter` | 21,80 | 9,6% | 3 | 7,27 | 21,0 | pha học |
| VIDEO_PLAY | `19/10_Winter` | 16,58 | 7,3% | 3 | 5,53 | 25,6 | pha học |
| PLAY | `19/10_Winter` | 14,39 | 6,4% | 0 | — | 0 | 11 hiển thị, CPM 1.308 USD; pha học |
| VIDEO_GRAPHIC | `19/10_Animal` | 14,26 | 6,3% | 4 | 3,56 | 24,5 | pha học |
| VIDEO_PLAY | `19/10_Thỏ gấu` | 11,72 | 5,2% | 1 | 11,72 | 10,3 | pha học |
| 6 nhóm khác | — | 17,87 | 7,9% | 3 | — | — | [immaterial] |

**Theo thiết bị × loại vị trí** (`device_type` × `placement_type`):

| Thiết bị / vị trí | Chi (USD) | % chi | Install | CPI | IPM | CPM |
|---|---:|---:|---:|---:|---:|---:|
| phone / INTER | 81,07 | 35,8% | 30 | 2,70 | 19,1 | 51,6 |
| phone / REWARDED_INTER | 69,12 | 30,6% | 17 | 4,07 | 23,3 | 94,8 |
| tablet / INTER | 47,20 | 20,9% | 19 | 2,48 | 21,2 | 52,7 |
| tablet / REWARDED_INTER | 28,79 | 12,7% | 12 | 2,40 | 30,5 | 73,1 |

Không ô nào đạt 50 install. AppLovin không trả tên app chứa quảng cáo cho tài khoản nhà quảng cáo (cột `application` bị từ chối), nên không có bảng theo app hiển thị.

### 2. Actions đã triển khai trong kỳ

| Action | Triển khai | Period | Nguồn bản ghi | Kết quả đo được | Ghi chú |
|---|---|---|---|---|---|
| — | — | — | Không có bản ghi cài đặt: khóa AppLovin chỉ đọc không kéo được lịch sử thay đổi, và `knowledge-base/actions/` của AA không có mục AppLovin | — | — |

**Quan sát từ số liệu — KHÔNG phải hành động** (suy từ chi theo ngày và tên campaign):

| Ngày | Quan sát | Số liệu |
|---|---|---|
| 14/10 | `10b8fb` bắt đầu chi; còn 0,14 USD ngày 15/10, không chi từ 16/10 | 8,14 → 0,14 → 0 USD; bid goal 9,99996 → 0 |
| 15/10 | `ff87a1` bắt đầu chi, chi đều đến 21/10 | 13,5–17,9 USD/ngày; ROAS mục tiêu dao động 125,4–140,0% theo ngày |
| 19/10 | `58981e` và `c652f7` bắt đầu chi | 16,1 và 14,9 USD ngày đầu |
| 21/10 | `1dad86` bắt đầu chi dù tên ghi 19/10 | 15,6 USD |
| 18 → 19/10 | Chi/ngày tăng gấp 3 | 15,61 → 46,90 USD; 21/10: 58,37 USD |

### 3. Yếu tố chính gây thay đổi + trọng số

| Yếu tố | Δ metric | Trọng số ước tính | Note ngắn |
|---|---|---:|---|
| 3 campaign mở từ 19/10 | Chi/ngày +42,76 USD so với 18/10 (campaign 15/10 phẳng) | ~100% mức tăng chi | CPI Mỹ 4,78–8,80 USD, chưa đánh giá được |
| Campaign 15/10 | 58/78 install | 74,4% install, 47,1% chi | CPI 1,84 USD gộp; 2,27 USD Mỹ sau ngày học |
| Phân phối ngoài Mỹ của `ff87a1` | 35/78 install | 44,9% install, 19,8% chi | Kéo CPI gộp từ 4,22 (Mỹ) xuống 2,90 |
| Doanh thu | 220,37 USD từ khoảng 5 giao dịch | — | 1 giao dịch 55,99 USD = 25% doanh thu; ROAS dao động theo từng giao dịch |

### 4. Next Steps

| Priority | Action | Lý do | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Giữ 3 campaign 19/10 đến 26/10; sau đó giảm chi campaign còn CPI Mỹ >4,0 USD hoặc ROAS D7 dưới mục tiêu | Còn trong pha học; so với CPI Mỹ 2,68 USD của `ff87a1` | CPI Mỹ, ROAS D7 | CPI Mỹ ≤4,0 USD; ROAS ≥130–135% — 26/10 | UA |
| P1 | Chốt phạm vi nước của `ff87a1`: tách campaign Mỹ hoặc giữ đa nước | CPI gộp 2,90 USD che CPI Mỹ 4,22 USD | CPI Mỹ báo riêng | Quyết trước 26/10 | UA |
| P2 | Upload lại playable đã gắn Playable Analytics (25 playable, commit 20/10) cho 7 asset đang chạy | 0 sự kiện trong 16–21/10 | `html_displayed`, `endcard_shown` | >0 sau 2 ngày chạy bản mới — 24/10 | Creative |
| P3 | Theo dõi phone / REWARDED_INTER tới 50 install/ô | 17 install, dưới ngưỡng kết luận | CPI theo ô | CPI ô cao nhất ≤1,5× ô thấp nhất — 02/11 | UA |
| P3 | Kéo thêm cột sau cài (`ret_1d`, `total_rev_7d`, `unique_purchasers_7d`) vào bộ kéo AppLovin | Hiện chỉ có `sales`; ROAS đang lấy từ Singular | ROAS theo AppLovin để đối chiếu mục tiêu | Có trong lượt kéo 26/10 | UA |

---

## Phụ lục A — Theo ngày (UTC)

| Ngày | Chi (USD) | Impression | Click | Install | CPI | IPM | Campaign có chi |
|---|---:|---:|---:|---:|---:|---:|---:|
| 14/10 | 8,14 | 101 | 89 | 3 | 2,71 | 29,7 | 1 |
| 15/10 | 18,09 | 257 | 239 | 2 | 9,04 | 7,8 | 2 |
| 16/10 | 14,09 | 350 | 290 | 5 | 2,82 | 14,3 | 1 |
| 17/10 | 15,36 | 511 | 460 | 12 | 1,28 | 23,5 | 1 |
| 18/10 | 15,61 | 276 | 240 | 6 | 2,60 | 21,7 | 1 |
| 19/10 | 46,90 | 608 | 540 | 16 | 2,93 | 26,3 | 3 |
| 20/10 | 49,63 | 657 | 598 | 20 | 2,48 | 30,4 | 3 |
| 21/10 | 58,37 | 829 | 733 | 14 | 4,17 | 16,9 | 4 |

## Phụ lục B — Playable (HTML Metrics, 16–21/10)

| Playable | Hiển thị | Chi (USD) | % chi kênh | Tương tác duy nhất / hiển thị | Chuyển store | `black_view_error` |
|---|---:|---:|---:|---:|---:|---:|
| `coloring-bunny-campfire_v1` | 718 | 50,72 | 22,4% | 50,7% | 4 | 19 (2,6%) |
| `coloring-cute-1940440001_v1` | 290 | 28,74 | 12,7% | 56,9% | 0 | 3 (1,0%) |
| `coloring-autumn-mug_v1` | 351 | 16,04 | 7,1% | 54,7% | 5 | 10 (2,8%) |
| `coloring-scarecrow-friends_v1` | 340 | 12,77 | 5,6% | 47,4% | 1 | 6 (1,8%) |
| `coloring-magic-2820160001_v1` | 115 | 12,34 | 5,5% | 61,7% | 2 | 1 (0,9%) |
| `coloring-bear-big-pumpkin_v1` [immaterial] | 295 | 9,46 | 4,2% | 61,7% | 5 | 5 (1,7%) |
| `coloring-ghost_v0` [immaterial] | 107 | 7,31 | 3,2% | 52,3% | 2 | 2 (1,9%) |
| **Tổng** | **2.216** | **137,38** | **60,7%** | **53,7%** | **19** | **46 (2,1%)** |

Tương tác duy nhất 1.191; chuyển store 19 (0,86% hiển thị, 1,6% số người tương tác). File nguồn trong `products/AA/product-info/playable-ads/applovin/`: `cute-1940440001` và `magic-2820160001` có hook Playable Analytics; `scarecrow-friends` và `bear-big-pumpkin` chưa có; `bunny-campfire`, `autumn-mug`, `ghost` không thấy file trong thư mục.

---

## Note

### Phương pháp phân tích (đã thực hiện)
- Gộp theo `campaign_id_external` (mã bất biến), không theo tên.
- Lọc theo mã app `campaign_store_id` 6744361460 và `com.eup.artasy`; 0 dòng app khác bị loại.
- Cổng độ phủ: chi từng ngày khớp tổng AppLovin tự cộng, sai lệch 0,00% ở 4 cấp đã ghi.
- Ngày Singular lệch ngày UTC của AppLovin: `1dad86` có 3 click ngày 21/10 và 171 click ngày 22/10 trên Singular.
- Ghép Singular 14–22/10 với AppLovin 14–21/10: install 78 = 78, click 3.198 so với 3.189.
- Cổng trọng yếu: <5% chi (11,31 USD) và <1.000.000₫ (≈38,7 USD, tỷ giá 25.827,68 ngày 17/10, `Raw Data/FX`) thì [immaterial].
- Pha học 3–7 ngày: campaign mở 19/10 và 21/10 không xếp hạng, chỉ nêu số.
- Tham chiếu CPI Mỹ 2,68 USD (`ff87a1`, Mỹ) để tính trần tiết kiệm: chi × (1 − 2,68 ÷ CPI campaign).
- Không so chéo kênh khác, không đối chiếu sổ nội bộ (báo cáo tối ưu kênh).

### Caveats
- Mẫu ít: 78 install, khoảng 5 giao dịch; chưa cắt nào (campaign, creative, thiết bị, vị trí) đạt 50 install.
- Hiển thị (CPM, IPM, CTR) chỉ có số AppLovin; Singular không có impression. Click và install khớp Singular nên nghi vấn nằm ở hiển thị.
- Doanh thu Singular không có cột `currency`; lấy theo tiền tệ báo cáo của tài khoản Singular (cùng đơn vị `adn_cost` của ASA là USD). Cột số đơn cũng không có trong file.
- Cohort sau 15/10 chưa đủ 7 ngày; ROAS D7 mới đủ dữ liệu cho cohort 14–15/10 (1 giao dịch).
- Mục tiêu ROAS (`campaign_roas_goal`) là giá trị AppLovin trả theo ngày, không phải lịch sử thay đổi có người thực hiện.
- Chưa qua phản biện The Evil.

### Nguồn dữ liệu
- `products/AA/Raw Data/UA/Paid Ads/AppLovin/applovin_{campaign,creative,device_placement,playable,campaign_goal}_daily_usd_AA.csv` (kéo 22/10 06:33–06:35 UTC)
- `products/AA/Raw Data/UA/Attribution/Singular/singular_campaign_daily_AA.csv` (nguồn AppLovin, ngày 14–22/10)
- `products/AA/Raw Data/UA/Paid Ads/_pull_coverage.json` · `Raw Data/FX/usdvnd_daily.csv`
