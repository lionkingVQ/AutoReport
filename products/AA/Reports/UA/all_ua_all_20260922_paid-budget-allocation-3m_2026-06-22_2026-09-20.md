# [BÁO CÁO PAID ADS] — Phân bổ ngân sách quảng cáo 3 tháng và hiệu quả từng kênh, 22/06–20/09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-22
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period so sánh:** ba khối liền kề trong kỳ — M1 22/06–21/07 (30 ngày) · M2 22/07–21/08 (31 ngày) · M3 22/08–20/09 (30 ngày). YoY: không có — ba trong bốn kênh mở sau 01/2026, cùng kỳ 2025 chỉ có Google Ads.
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_all_cleaned.csv` · `.../Cleaned/asa_campaign_daily_usd_AA_2025-01-01_2026-09-21.csv` · `.../Google Ads/google_ads_{campaign_daily,geo_daily,change_history}_7046230935_AA_*.csv` · `.../TikTok/tiktok_{geo,placement}_daily_AA_2026-04-01_2026-09-21.csv` · `.../Meta/meta_placement_daily_AA_2026-04-01_2026-09-21.csv` · sổ độ phủ `.../_pull_coverage.json` · `products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_*_*_Q*_2026.csv` + `AA_busMetrics_Overhead_2026.csv` · `products/AA/knowledge-base/data-notes/revenue-scope.md`
**Scope:** bốn ad network (Google Ads · Meta · TikTok · Apple Search Ads) + khoản `ME Ads Install`/`ME Ads Non-Install` trong sổ chỉ số kinh doanh. Tỉ trọng chi tính trên campaign mục tiêu cài đặt; campaign mục tiêu tiếp cận tách khối riêng. Mọi con số VND (cả bốn kênh và sổ đều tính tiền bằng VND, không có bước quy đổi). Re theo `revenue_scope=all`; `Me/Re` mặc định là `Me/Re_NoAdmob`. Ngày 21/09 để ngoài kỳ để ba khối bằng nhau và khớp trọn dữ kiện sổ.
**Biểu đồ:** `products/AA/Reports/Visual/all_visual_ua_202609_paid-budget-allocation_2026-06_2026-09.html` — biểu đồ xếp chồng 100% (tỉ trọng theo tuần) + biểu đồ đường (chi tuyệt đối theo ngày).

---

## 0. Chốt

- **Tình hình:** Sổ ghi 251.055.761 VND chi quảng cáo trong 91 ngày; chỉ 108.276.820 VND (43,1%) truy được về bốn tài khoản đã nối. Trong phần truy được, tỉ trọng chi US dịch từ Google Ads 55,8% → 15,8% sang TikTok 8,4% → 62,4%.
- **Nguyên nhân chính:** Giá mỗi lượt cài gộp của US đi từ 17.225 lên 57.953 VND (+236,4%). Phân rã tỉ trọng–năng suất: đổi tỉ trọng sang kênh đắt giải thích 55–74% mức tăng (biên phụ thuộc thứ tự tính, mục 3.1), phần còn lại là năng suất từng kênh giảm.
- **Cần quyết:** (1) trần chi mỗi ngày + ngưỡng CPI dừng cho TikTok US (đang 6,25 tr/ngày, CPI gấp 8,6 lần Google US); (2) mở đường truy 142.778.941 VND chi trong sổ chưa gắn được kênh nào; (3) giữ hay dừng 8.947.060 VND campaign mục tiêu tiếp cận — chưa có chỉ số nghiệm thu nào.
- **Đọc mọi bảng CPI với một dè dặt:** lượt cài của cả ba kênh là số kênh TỰ KHAI. Nguồn độc lập duy nhất trên đĩa (GA4 của chính sản phẩm) đếm 534 lượt cài gắn nguồn google/cpc trong khi Google Ads khai 2.253 cho cùng cửa sổ — lệch 4,22 lần (mục 3.8). Thứ tự đắt–rẻ giữa kênh chỉ đọc được về HƯỚNG.
- **Rủi ro lớn nhất:** 56,9% chi trong sổ chưa gắn được kênh — đã quét hết tài khoản quảng cáo và không có kênh nào chưa nối (mục 3.3), nên mọi bảng tỉ trọng dưới đây chỉ mô tả phần đã nối, không phải toàn bộ ngân sách.

---

## 1. Executive Summary

### US — iOS (và phần Meta không tách được nền tảng)

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | TikTok nhận 62,4% chi US ở khối M3 và mang về 25,1% lượt cài; CPI 144.065 VND so với Google US 16.712 VND | CPM 281.887 VND với IPM 1,96 — giá hiển thị cao nhất ba kênh, năng suất thấp nhất. Nhưng CPI này đọc trên đúng 5 ngày chạy (16–20/09) và 3 trong 5 ngày nằm trong cửa sổ trễ quy kết, nên còn giảm khi đọc lại; đường CPI theo ngày đang đi xuống 261.569 → 113.857 VND | Đặt trần chi mỗi ngày NGAY; chốt ngưỡng CPI dừng lúc campaign đủ 7 ngày và cửa sổ quy kết đã đóng, không chốt trên 5 ngày đầu. Phương án thay thế nếu không muốn chờ: cắt thẳng về mức chi của khối M2 (82 nghìn VND/ngày) rồi mở lại theo bậc | Chi mỗi ngày có trần; CPI TikTok đọc lại ngày 24/09 |
| P1 | Chi US tăng 100,0% qua ba khối (25,06 tr → 50,13 tr) nhưng lượt cài US giảm 40,5% (1.455 → 865); CPI gộp US +236,4% | Tỉ trọng là phần lớn: phân rã cho 55–74% do dịch chi sang kênh đắt (mục 3.1) | Chốt lại khung phân bổ theo CPI thực đo mỗi 14 ngày, thay vì mở kênh mới bằng ngân sách lớn ngay đợt đầu | CPI gộp US, tỉ trọng chi |
| P2 | Meta giữ 21,9–41,6% chi US suốt ba khối ở CPI 28.759 → 72.352 → 62.645 VND. CPI khối M3 gộp hai lát khác nhau: lát xác nhận iOS (9 lượt cài) có CPI 132.555 VND, lát không tách được nền tảng (166 lượt cài) có 58.855 VND | Năng suất rơi: IPM 7,80 → 3,34 → 2,92 trong khi giá hiển thị đi ngang quanh 182–242 nghìn VND. Trong kênh, `facebook / facebook_reels` lấy 10,8% chi ở CPI 145.810 VND — gấp 3,9 lần vị trí rẻ nhất (mục 3.4) | Loại `facebook_reels` khỏi nhóm vị trí hiển thị, dồn về `instagram / instagram_reels`; tách nhóm quảng cáo theo vị trí thay vì để phân bổ tự động | Tiền treo trong kênh 6.346.917 VND |
| P2 | 8.947.060 VND vào campaign mục tiêu tiếp cận, không có lượt cài nào và không có chỉ số nghiệm thu chốt trước. Toàn bộ khoản này bản xuất ghi nền tảng **Android**, trong khi mọi nỗ lực cài đặt của kỳ là US iOS | Campaign đặt mục tiêu REACH nên nền tảng không trả lượt cài — đúng thiết kế. Hai chỗ chưa khớp: nền tảng của campaign tiếp cận khác nền tảng của campaign cài đặt, và chi phí 1000 hiển thị ở US là 60.315 VND so với 5.788 VND ở nhóm thị trường khác | Chốt hai thứ với bộ phận đặt yêu cầu: nền tảng nhắm là chủ đích hay sai cài đặt, và chỉ số nghiệm thu. Chưa chốt xong thì dừng. KHÔNG dồn chi sang thị trường giá hiển thị thấp chỉ vì rẻ — khác mặt bằng thì so trực tiếp là sai | Có ngưỡng nghiệm thu ghi trước; nền tảng nhắm khớp mục tiêu |
| P2 | Google US đắt lên vì ĐỔI CAMPAIGN, không vì campaign cũ xấu đi: `US_AA_ios_anhdm_19/5` chạy ở CPI 12.523–13.744 VND rồi ngừng chi 04/08 · `US_AA_ios_anhdm_5/8` 12.889 VND (06–17/08) · `US_AA_ios_anhdm_17/8` 16.423 VND rồi 16.712 VND cả khối M3 | Hai campaign rẻ nhất đều đã ngừng chi; campaign đang chạy đắt hơn 29,7% so với campaign vừa tắt. Tỉ lệ bấm rơi 4,09% → 2,42% còn tỉ lệ bấm-thành-cài đi ngang (61,7% → 60,9%) — chỗ đổi là giá mỗi lượt bấm: 7.728 → 10.173 VND (+31,6%) | Đối chiếu cài đặt của `_17/8` với `_5/8` và `_19/5` (tệp đối tượng, asset, giá thầu mục tiêu) rồi dựng lại cấu hình rẻ hơn; giữ mức chi, không tăng trước khi CPI về vùng 13 nghìn | CPI Google US về ≤13.000 VND |

| P1 | Mốc định giá của cả báo cáo là lượt cài kênh tự khai, và nguồn độc lập duy nhất trên đĩa phủ định mức đó | GA4 của chính sản phẩm đếm 534 lượt cài iOS gắn nguồn google/cpc trong 22/06–09/09; Google Ads khai 2.253 cho cùng cửa sổ — lệch 4,22 lần. Theo GA4 thì CPI Google US là 56.857 VND chứ không phải 13.476 VND. Cả hai nguồn đều có giới hạn đã biết (Google mô hình hoá theo SKAN; GA4 trên iOS mất phần lớn quy kết vì ATT) nên không nguồn nào đứng một mình làm chuẩn | Chốt MỘT nguồn đếm lượt cài iOS trước khi dùng CPI để phân bổ ngân sách: lượt tải theo nguồn của App Store (bản xuất đã đặt yêu cầu, Apple đang tạo dữ liệu) hoặc một MMP. Trong lúc chờ, so sánh CPI giữa kênh chỉ dùng để xếp HƯỚNG | Có một mốc đếm lượt cài iOS được chốt |

### ID — Android

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Thị trường mở 17/09, 826.161 VND mang về 737 lượt cài kênh khai (CPI 1.121 VND) — nhưng chính sổ chỉ số không đỡ con số này | Bốn ngày 17–20/09 trong sổ có `User tổng` TRỐNG và `User Organic` bằng đúng số âm của `User Ads` (−109 · −183 · −223 · −217), tức sổ nhận `User Ads` từ kênh rồi trừ vào một tổng chưa có. Doanh thu bốn ngày đó là 105–173 VND mỗi ngày. Bản xuất Google Play mới phủ tới 09/09 nên cũng chưa đối chiếu được | Giữ nguyên mức chi, KHÔNG tăng; đợi bản xuất Google Play phủ tới 20/09 và sổ có `User tổng` rồi mới chấm. Hai nguồn vẫn không đỡ được 737 thì coi CPI 1.121 VND là chưa đo được, không phải là mức rẻ | Có hai nguồn cùng đỡ số lượt cài ID |
| P3 | 0,8% ngân sách đã nối của cả kỳ nằm ở thị trường mới mở 4 ngày | Chưa có nền so sánh của chính nó, lớp doanh thu chưa có gì để đọc | Chạy tiếp một khối 14 ngày ở mức chi hiện thời để dựng nền, chưa nhân ngân sách. Phương án thay thế nếu bản xuất cửa hàng không đỡ được lượt cài: dừng ID, dồn khoản đó vào việc dựng lại cấu hình Google US rẻ hơn | Nền CPI của ID, hoặc CPI Google US |

### Toàn sản phẩm — sổ chi

| Priority | Vấn đề | Root cause | Giải pháp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 142.778.941 VND (56,9% chi quảng cáo trong sổ) không khớp bất kỳ tài khoản đã nối | Không có tài khoản quảng cáo nào của Artasy còn chưa nối — đã quét cả bốn nền tảng (mục 3.3). Sổ ghi bằng chi bốn kênh CỘNG một khoản gần cố định mỗi ngày (kỳ này 1,71 tr/ngày, hệ số nhân 0,87, r = 0,831), và tương quan đạt đỉnh ở độ lệch 0 ngày nên không phải bản ghi theo ngày hoá đơn. Còn hai cách đọc chưa phân định được: một nguồn trả tiền ngoài tầm đọc, hay một khoản chi định kỳ không phải phân phối quảng cáo | Đọc bản xuất lượt tải theo nguồn của App Store lúc Apple tạo xong — dòng `App Store Search Ads` khác 0 hay bằng 0 sẽ chốt. Song song: hỏi nhà ARTASY có org Apple Ads riêng, và hỏi đội sở hữu sổ cột `ME Ads Install` đổ từ đâu | Chênh lệch chi sổ so kênh ≤5% |

### Hành động hợp nhất (xếp theo tiền liên quan)

| # | Priority | Market × Platform | Action | Metric + Target | Tiền liên quan | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | toàn sản phẩm | Chốt định nghĩa cột `ME Ads Install` với đội sở hữu sổ; hỏi nhà ARTASY có org Apple Ads riêng không | chênh chi sổ ↔ kênh ≤5% | 142.778.941 | UA + BI/Kế toán |
| 2 | P1 | US × iOS | Trần chi mỗi ngày cho TikTok ngay; chốt ngưỡng dừng lúc cửa sổ quy kết đã đóng | chi mỗi ngày có trần; CPI đọc lại 24/09 | 35.911.419 | UA |
| 3 | P1 | US × iOS | Chốt một mốc đếm lượt cài iOS (lượt tải theo nguồn của App Store, hoặc MMP) | có mốc chốt; mọi bảng CPI dựng lại trên mốc đó | 98.503.599 | UA + BI |
| 4 | P2 | US × iOS | Đối chiếu cài đặt campaign Google `_17/8` với `_5/8` và `_19/5`, dựng lại cấu hình rẻ hơn | CPI Google US ≤13.000 VND | 32.961.226 | UA |
| 5 | P2 | US × iOS | Loại `facebook_reels` khỏi nhóm vị trí hiển thị của Meta, dồn về `instagram_reels` | CPI Meta ↓ về dưới 40.000 VND | 29.630.954 | UA |
| 6 | P2 | US + nhóm thị trường khác | Chốt nền tảng nhắm và chỉ số nghiệm thu cho campaign mục tiêu tiếp cận, hoặc dừng | có ngưỡng nghiệm thu ghi trước khi chạy | 8.947.060 | UA |
| 7 | P1 | ID × Android | Giữ mức chi; đối chiếu lượt cài với bản xuất Google Play và với `User tổng` của sổ | hai nguồn cùng đỡ số lượt cài | 826.161 | UA |

---

## 2. Bảng số tổng

### 2.1 Sổ chi so với kênh đã nối — 91 ngày

| Khoản | Cả kỳ | M1 22/06–21/07 | M2 22/07–21/08 | M3 22/08–20/09 |
|---|---:|---:|---:|---:|
| `ME Ads Install` (sổ) | 242.108.701 | 96.948.413 | 63.944.335 | 81.215.953 |
| `ME Ads Non-Install` (sổ) | 8.947.060 | 0 | 2.105.435 | 6.841.625 |
| **Tổng chi quảng cáo trong sổ** | **251.055.761** | **96.948.413** | **66.049.770** | **88.057.578** |
| Chi truy được về kênh đã nối | 108.276.820 | 25.062.324 | 25.416.985 | 57.797.511 |
| **Chênh không khớp kênh nào** | **142.778.941** | **71.886.088** | **40.632.785** | **30.260.067** |
| % chi trong sổ không khớp kênh | 56,9% | 74,1% | 61,5% | 34,4% |
| `Thuế` (đi theo chi quảng cáo) | 21.726.836 | 8.296.009 | 5.498.149 | 7.932.677 |

`ME Ads Non-Install` khớp từng đồng với chi campaign mục tiêu tiếp cận của TikTok ở cả ba khối (8.947.060 VND) — phép đối chiếu này chạy được, nên phần chênh chỉ nằm ở `ME Ads Install`.

**Thuế nằm ngoài dòng tổng ở trên nhưng nằm TRONG `ME tổng` dùng để tính Me/Re.** Dòng "Tổng chi quảng cáo trong sổ" chỉ cộng hai khoản Ads, vì phần đối chiếu với tài khoản quảng cáo chỉ có nghĩa trên hai khoản đó. Còn mục 2.6 tính Me/Re và lãi trên `ME tổng` = Ads Install + Ads Non-Install + Thuế, tức có thêm 21.726.836 VND thuế của cả kỳ. Đọc hai bảng cạnh nhau phải nhớ chỗ lệch này.

### 2.2 Tỉ trọng chi theo kênh — phần đã nối, campaign mục tiêu cài đặt

| Kênh | M1 chi | M1 % | M2 chi | M2 % | M3 chi | M3 % | Cả kỳ % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Google Ads | 13.988.320 | 55,8% | 11.068.280 | 47,5% | 8.730.787 | 17,1% | 34,0% |
| Meta Ads | 8.972.785 | 35,8% | 9.695.230 | 41,6% | 10.962.939 | 21,5% | 29,8% |
| TikTok Ads | 2.101.219 | 8,4% | 2.548.040 | 10,9% | 31.262.160 | 61,4% | 36,2% |
| Apple Search Ads | 0 | 0% | 0 | 0% | 0 | 0% | 0% |
| **Tổng** | **25.062.324** | 100% | **23.311.550** | 100% | **50.955.886** | 100% | 100% |

Apple Search Ads không chi đồng nào trong kỳ, và cũng không chi đồng nào trong 629 ngày trước đó — số đã kiểm qua báo cáo campaign không lọc, gạn theo mã app phía mình, không phải thiếu dữ kiện.

Bảng này gộp mọi thị trường, nên cột M3 và cột cả kỳ có 826.161 VND của Indonesia nằm trong dòng Google Ads. Cắt riêng thị trường US thì tỉ trọng cả kỳ là Google Ads 33,5% · Meta Ads 30,1% · TikTok Ads 36,5% (mục 2.3 dùng đúng lát US này).

### 2.3 Hiệu quả theo kênh — chỉ thị trường US, campaign mục tiêu cài đặt

| Kênh | Khối | Chi | % chi | Lượt cài | % lượt cài | CPI | CPM | IPM | CTR |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Google Ads | M1 | 13.988.320 | 55,8% | 1.117 | 76,8% | 12.523 | 316.099 | 25,24 | 4,09% |
| Google Ads | M2 | 11.068.280 | 47,5% | 804 | 83,3% | 13.767 | 321.369 | 23,34 | 3,43% |
| Google Ads | M3 | 7.904.626 | 15,8% | 473 | 54,7% | 16.712 | 246.135 | 14,73 | 2,42% |
| Meta Ads | M1 | 8.972.785 | 35,8% | 312 | 21,4% | 28.759 | 224.269 | 7,80 | 1,75% |
| Meta Ads | M2 | 9.695.230 | 41,6% | 134 | 13,9% | 72.352 | 241.782 | 3,34 | 3,20% |
| Meta Ads | M3 | 10.962.939 | 21,9% | 175 | 20,2% | 62.645 | 182.618 | 2,92 | 2,11% |
| TikTok Ads | M1 | 2.101.219 | 8,4% | 26 | 1,8% | 80.816 | 88.268 | 1,09 | 1,10% |
| TikTok Ads | M2 | 2.548.040 | 10,9% | 27 | 2,8% | 94.372 | 124.047 | 1,31 | 1,09% |
| TikTok Ads | M3 | 31.262.160 | 62,4% | 217 | 25,1% | 144.065 | 281.887 | 1,96 | 1,22% |
| **Gộp US** | **M1** | **25.062.324** | 100% | **1.455** | 100% | **17.225** | — | — | — |
| **Gộp US** | **M2** | **23.311.550** | 100% | **965** | 100% | **24.157** | — | — | — |
| **Gộp US** | **M3** | **50.129.725** | 100% | **865** | 100% | **57.953** | — | — | — |

**Ba chỗ phải đọc kèm bảng 2.3.** (1) Lượt cài của cả ba kênh là số kênh TỰ KHAI theo ba phương pháp khác nhau; nguồn độc lập duy nhất trên đĩa lệch 4,22 lần với Google (mục 3.8), nên bảng này xếp được HƯỚNG chứ không chốt được mức. (2) Hàng Meta khối M3 gộp hai lát khác nhau: 1.192.993 VND / 9 lượt cài có nền tảng xác nhận iOS (CPI 132.555 VND) và 9.769.946 VND / 166 lượt cài không tách được nền tảng (CPI 58.855 VND) — cả hai lát đều nhỏ. (3) TikTok chỉ có 21 ngày chạy trong 91 ngày (15–30/07 và 16–20/09) nên ba khối không phải ba đơn vị cùng mức phơi nhiễm; hàng TikTok M1/M2 đọc trên mức chi 70–82 nghìn VND mỗi ngày, hàng M3 đọc trên 6,25 triệu VND mỗi ngày.

### 2.4 ID × Android — so với chính nó, không đặt cạnh US

| Khối | Chi | Hiển thị | Lượt cài kênh khai | CPI | CTR | Ngày chạy |
|---|---:|---:|---:|---:|---:|---|
| M3 (17–20/09) | 826.161 | 68.350 | 737 | 1.121 | 5,93% | 4 |

**Lớp sổ của bốn ngày đó chưa đỡ được con số trên:**

| Ngày | `User Ads` sổ | `User tổng` sổ | `User Organic` sổ | Re (VND) | `ME Ads Install` sổ |
|---|---:|---:|---:|---:|---:|
| 17/09 | 109 | trống | −109 | 105 | 200.654 |
| 18/09 | 183 | trống | −183 | 174 | 210.000 |
| 19/09 | 223 | trống | −223 | 154 | 210.054 |
| 20/09 | 217 | trống | −217 | 123 | 205.453 |
| **Tổng** | **732** | **trống** | **−732** | **555** | **826.161** |

Chi trong sổ khớp đúng chi kênh (826.161 VND). Nhưng `User tổng` trống ở cả bốn ngày và `User Organic` bằng đúng số âm của `User Ads`, nghĩa là sổ nhận `User Ads` từ kênh rồi trừ vào một tổng chưa về. Nên 732–737 lượt cài hiện chỉ có MỘT nguồn đếm, và doanh thu bốn ngày cộng lại là 555 VND.

### 2.5 Campaign mục tiêu tiếp cận — bộ chỉ số riêng, không gộp vào CPI

| Nhóm | Chi | Hiển thị | Chi phí 1000 hiển thị |
|---|---:|---:|---:|
| US | 7.173.474 | 118.933 | 60.315 |
| Nhóm thị trường khác (IE, CA, AU, GB, SG, NZ) | 1.773.586 | 306.401 | 5.788 |
| **Tổng** | **8.947.060** | **425.334** | **21.036** |

### 2.6 Khung ba chiều cho chi phí — US × iOS

| Khối | Me/Re_NoAdmob | Lãi sau chi phí marketing (Net Profit) | Re/`Số đơn` (LTV proxy) | `User Ads` | `User Organic` |
|---|---:|---:|---:|---:|---:|
| M1 22/06–21/07 | 115,6% | −14.240.937 | 261.504 | 2.876 | 2.886 |
| M2 22/07–21/08 | 96,2% | +2.728.335 | 243.933 | 1.747 | 3.042 |
| M3 22/08–19/09 | 79,7% | +17.402.818 | 279.796 | 1.077 | 3.312 |
| M3 nếu tính đủ 30 ngày chi (tới 20/09) | 89,8% | +8.726.282 | 279.796 | 1.144 | 3.312 |

Hai dòng M3 là cùng một lát, khác nhau ở chỗ cắt: dòng trên cắt cả tử và mẫu ở 19/09 để tỉ lệ so ngang được, dòng dưới cộng thêm chi của ngày 20/09 (8.676.536 VND) mà doanh thu ngày đó chưa về. Lãi M3 vì vậy nằm trong khoảng **+8,7 đến +17,4 triệu VND**, không phải một con số.

Pattern: Me/Re ↓ · lãi sau chi phí ↑ · giá trị mỗi đơn ↑. Theo bảng chấm ba chiều đây là nhóm "hiệu quả tăng", nhưng kèm một dữ kiện phải đọc cùng: `User Ads` rơi 62,6% còn `User Organic` tăng 14,8% — mức cải thiện đến từ giảm chi và từ phần không phải quảng cáo, không phải từ quảng cáo chạy tốt hơn. AA chưa có ngưỡng Me/Re nào được chốt (`knowledge-base/data-notes/revenue-scope.md`), nên ba cột trên là số đo kèm hướng, không kèm chấm điểm.

---

## 3. Detail Report

### 3.1 Phân rã mức xấu đi của giá mỗi lượt cài — tỉ trọng hay năng suất

Đo trên chi US, đơn vị "lượt cài trên mỗi triệu VND" để cộng được theo tỉ trọng:

| Bước | Lượt cài/triệu VND | CPI tương đương | Ý nghĩa |
|---|---:|---:|---|
| M1 thực đo | 58,06 | 17.225 | điểm xuất phát |
| Giữ nguyên năng suất M1, thay tỉ trọng chi bằng của M3 | 27,91 | 35.827 | chỉ do đổi tỉ trọng |
| M3 thực đo | 17,26 | 57.953 | cộng thêm năng suất từng kênh |

| Yếu tố | Δ lượt cài/triệu (đổi tỉ trọng trước) | Trọng số | Δ (đổi năng suất trước) | Trọng số |
|---|---:|---:|---:|---:|
| Đổi tỉ trọng chi giữa các kênh | −30,14 | 74% | −22,44 | 55% |
| Năng suất từng kênh giảm | −10,66 | 26% | −18,36 | 45% |
| **Tổng** | **−40,80** | 100% | **−40,80** | 100% |

Phép phân rã tuần tự phụ thuộc thứ tự tính, nên trọng số của tỉ trọng là một **khoảng 55–74%**, không phải con số 74%. Cả hai thứ tự đều cho cùng kết luận về hướng: tỉ trọng là phần lớn hơn. Một chỗ phép này không bắt được: CPI của TikTok tăng đơn điệu theo chính mức ngân sách của nó (80.816 → 94.372 → 144.065 VND khi chi đi từ 70 nghìn lên 1,04 triệu VND mỗi ngày), nên "tỉ trọng" và "năng suất" ở đây không hoàn toàn độc lập với nhau.

### 3.2 Tiền treo — trần tiết kiệm lý thuyết, mốc là CPI Google US cùng khối

| Khối | Mốc CPI | Meta treo | TikTok treo | Tổng treo | % chi US khối đó |
|---|---:|---:|---:|---:|---:|
| M1 | 12.523 | 5.065.573 | 1.775.618 | 6.841.191 | 27,3% |
| M2 | 13.767 | 7.850.517 | 2.176.344 | 10.026.861 | 43,0% |
| M3 | 16.712 | 8.038.394 | 27.635.725 | 35.674.119 | 71,2% |

"Tiền treo" là chênh giữa số đã chi và số cần chi nếu kênh đó đạt CPI của Google US cùng khối để mua đúng số lượt cài đã mua. Dùng để **xếp thứ tự việc theo tiền**, và chỉ dùng cho việc đó — nó KHÔNG xuất hiện ở cột chỉ tiêu của bất kỳ hành động nào trong mục 1 và 3.7. Hai lý do: kênh tìm kiếm không nhận thêm ngân sách mà giữ nguyên CPI (chính bảng 3.5 cho thấy Google US đắt thêm 29,7% chỉ vì đổi campaign), và mốc dùng làm chuẩn là CPI Google tự khai — thứ mục 3.8 cho thấy còn đang tranh chấp 4,22 lần.

### 3.3 Khối chi chưa khớp kênh — đã quét hết tài khoản quảng cáo

| Dữ kiện | Số đo |
|---|---|
| Có mặt liên tục | mọi tháng từ 05/2025 tới 09/2026; tỉ lệ không khớp 18,1%–84,0% mỗi tháng |
| Vị trí trong sổ | nằm trọn ở US × iOS cả ba khối |
| Meta — có tài khoản nào chưa nối? | không. Lượt hỏi trực tiếp nền tảng 22/09/2026 trả về ba tài khoản, chỉ một của Artasy (`act_2284374015311688`) và đã nối |
| TikTok — có tài khoản nào chưa nối? | có một advertiser thứ hai `eUp_Art` (7491620138741612545, cùng ngành, mô tả trỏ eupgroup.net) nhưng **chi 0 đồng toàn bộ lịch sử** — đã hỏi cả kỳ này và cả lifetime |
| Google Ads — có tài khoản nào chưa nối? | không. MCC `Eup Marketing` có 13 tài khoản, duy nhất `eUp_Art` (704-623-0935) là của Artasy và đã nối; các tài khoản đang bật còn lại thuộc sản phẩm khác |
| Apple Search Ads | org 173550 của eUp chi 0 USD trong 629 ngày. Lượt hỏi ACL 22/09/2026 chỉ thấy đúng org này |
| Khối chênh có đi cùng người dùng không? | không. Tương quan chi-chưa-khớp với số `User Ads` dôi ra chỉ r = 0,231; trong khi `User Ads` của sổ khớp chặt lượt cài bốn kênh khai: r = 0,926 (503 ngày) |
| Phép trừ người dùng có hợp lệ không? | KHÔNG, và đây là lý do bản trước của mục này bị bỏ. Lấy `User Ads` của sổ trừ lượt cài kênh khai cho ra số ÂM ở nhiều ngày (US iOS: 10/09 −54 · 11/09 −28 · 16/09 −8 · 17/09 −26 · 18/09 −15). Hai hệ đếm không khớp theo ngày nên không trừ được cho nhau; con số "2.646 lượt cài dôi ra" của bản trước đã bị gỡ khỏi báo cáo |
| Giá mỗi lượt cài suy ra có đứng yên không? | không. Theo tháng chạy từ 6.679 (02/2026) tới 84.749 VND (09/2026) — biên độ 12,7 lần |
| Có nhịp tuần như một kênh đang chạy không? | không. Chi bình quân theo thứ nằm trong 1,01–1,11 triệu VND cho cả bảy ngày (chênh 5%) |
| Có ngày sổ ghi ÍT hơn bốn kênh không? | có. 01/2026 có ngày âm 123.756 VND — một kênh chưa nối thì không thể âm |
| Có phải một tỉ lệ cố định trên chi đã nối? | không. Tỉ lệ sổ/kênh theo tháng chạy 1,22–6,24 lần |
| Có phải phân bổ theo danh mục? | không. Tỉ lệ chi-chưa-khớp trên tổng chi 14 sản phẩm khác chạy 0,006–0,039 |
| Có khớp chi của một sản phẩm nào khác? | không đủ để kết luận. Tương quan cao nhất là MJ r = 0,557, phần còn lại dưới 0,55 |

**Quan hệ giữa hai con số, đo bằng hồi quy theo ngày:**

| Cửa sổ | Hệ số nhân với chi bốn kênh | Khoản cộng thêm mỗi ngày | r |
|---|---:|---:|---:|
| 22/06–20/09/2026 (kỳ này) | 0,87 | 1.710.687 | 0,831 |
| 01/01–21/06/2026 | 1,83 | 606.113 | 0,684 |
| Cả năm 2025 | 1,49 | 545.185 | 0,875 |
| Toàn bộ 503 ngày | 1,19 | 908.157 | 0,801 |

Hệ số nhân quanh 1 và một khoản cộng thêm gần như cố định mỗi ngày — tức sổ ghi **chi bốn kênh CỘNG một khoản chạy song song**, chứ không phải chi bốn kênh nhân lên. Tương quan đạt đỉnh ở **độ lệch 0 ngày** (r = 0,801) và giảm đều về hai phía (−1 ngày 0,708 · +1 ngày 0,722 · +7 ngày 0,561), nên sổ KHÔNG phải là bản ghi theo ngày hoá đơn của cùng số chi đó.

**Dữ kiện làm hai cách đọc vẫn còn mở.** Có **68 ngày** trong lịch sử mà không tài khoản quảng cáo nào chi một đồng, nhưng sổ vẫn ghi chi quảng cáo — tổng 46.436.285 VND, trung bình 682.887 VND mỗi ngày — và trên đúng những ngày đó sổ cũng ghi trung bình 17,2 `User Ads`, tức giá mỗi lượt cài suy ra 39.703 VND. Phân bổ: 23 ngày trong 07/2025 · 13 ngày 08/2025 · 23 ngày 12/2025 · 3 ngày 05/2025 · 6 ngày 04–05/2026.

| Cách đọc | Dữ kiện đỡ | Dữ kiện chống |
|---|---|---|
| **A — có một nguồn trả tiền ngoài tầm đọc** | 68 ngày có cả chi lẫn người dùng trong khi bốn tài khoản bằng 0; giá suy ra trên đúng những ngày đó (39.703 VND) là mức giá thật của thị trường; nhà ARTASY có chìa App Store riêng nên có thể có org Apple Ads riêng | không có nhịp tuần (1,01–1,11 tr cho cả bảy thứ); có ngày sổ ghi ÍT hơn bốn kênh; giá suy ra theo tháng chạy 6.679–84.749 VND |
| **B — sổ mang một khoản chi định kỳ không phải phân phối quảng cáo** | hệ số nhân ≈ 1 cộng một khoản gần cố định mỗi ngày; không nhịp tuần; có ngày âm | 68 ngày đó đi kèm `User Ads` khác 0, mà một khoản chi cố định thì không sinh ra người dùng |

**Chưa chốt được cách nào, và một dữ kiện duy nhất sẽ chốt:** bản xuất lượt tải theo nguồn của App Store cho app này (mục 3.8). Nếu bản đó có dòng `App Store Search Ads` với lượt tải khác 0 thì cách đọc A đúng và tên kênh là Apple Ads; nếu bằng 0 suốt kỳ thì cách đọc B đúng. Yêu cầu đã đặt, Apple còn đang tạo dữ liệu. Song song: hỏi nhà ARTASY có org Apple Ads riêng không, và hỏi đội sở hữu sổ cột `ME Ads Install` được đổ từ đâu.

**Một phần chênh của giai đoạn 2025 thì đã có tên, và nằm ngoài kỳ này:** tài khoản Meta của Artasy chi 202.914.498 VND tính tới 11/09/2026 (`config/paid_ads_engines.json`), trong khi bộ đã nạp chỉ phủ từ 01/2026 và cộng được 87.197.782 VND — 115,7 tr chênh đó là chi Meta trước 2026. Kỳ báo cáo này KHÔNG bị ảnh hưởng: sổ độ phủ báo Meta 04–09/2026 khớp 0,00%.

**Hai chỗ chưa soi được từ đây.** (1) Cách Power BI tính cột `ME Ads Install` cho AA — theo ngày phân phối, theo ngày hoá đơn, hay có cộng phí; trường dữ liệu còn thiếu là định nghĩa cột từ đội sở hữu sổ, và `products/AA/knowledge-base/data-notes/metric-definitions.md` của AA hiện là khung trống. (2) Apple Ads dưới org riêng của nhà ARTASY COMPANY LIMITED — nhà này có chìa App Store Connect riêng (`apple-4`, issuerId riêng) nên có thể có org Apple Ads riêng ngoài tầm đọc của chìa danh mục; nguồn lấy là chính nhà ARTASY.

### 3.4 Meta × US — vị trí hiển thị trong đúng kỳ này

| Vị trí hiển thị | Chi | % chi kênh | Hiển thị | Lượt cài | IPM | CPI | Tiền treo |
|---|---:|---:|---:|---:|---:|---:|---:|
| `instagram / instagram_reels` | 14.573.774 | 49,2% | 78.398 | 389 | 4,96 | 37.465 | — (rẻ nhất nhóm) |
| `instagram / feed` | 4.733.476 | 16,0% | 21.483 | 77 | 3,58 | 61.474 | 1.848.693 |
| `facebook / feed` | 3.489.099 | 11,8% | 14.005 | 62 | 4,43 | 56.276 | 1.166.287 |
| `facebook / facebook_reels` | 3.207.817 | 10,8% | 10.467 | 22 | 2,10 | 145.810 | 2.383.593 |
| `instagram / instagram_stories` | 2.409.468 | 8,1% | 11.135 | 39 | 3,50 | 61.781 | 948.344 |

Mốc tiền treo là CPI của `instagram / instagram_reels` trong chính kỳ này. Bốn vị trí dưới 2% chi kênh không xếp hạng. Tổng tiền treo trong kênh 6.346.917 VND.

**Một kết luận cũ bị lật ở kỳ dài hơn:** báo cáo 21/09 đọc trên lát 14 ngày 07–20/09 xếp `facebook / feed` là vị trí rẻ nhất (CPI 19.921 VND, 26 lượt cài). Trên cả 91 ngày, `facebook / feed` là 56.276 VND và vị trí rẻ nhất là `instagram / instagram_reels` (37.465 VND, 389 lượt cài). Con số 14 ngày dựng trên 26 lượt cài — dưới ngưỡng đọc được. Hành động ở mục 3.6 lấy theo lát 91 ngày.

### 3.5 Thao tác đã triển khai trong kỳ — chỉ nhận bản ghi cài đặt

| Thời điểm | Campaign | Thay đổi | Cũ → Mới | Nguồn bản ghi |
|---|---|---|---|---|
| 16/09 11:38–11:48 | `ID_AA_ios_anhdm_16/9` | tạo campaign (đổi tên từ `US_AA_ios_anhdm_19/5 #2`), đặt giá thầu, bật | — → tCPA 20.000 → 1.000 VND; PAUSED → ENABLED | `google_ads_change_history_7046230935_AA_2026-08-23_2026-09-21.csv` |
| 17/09 10:31 | `ID_AA_ios_anhdm_16/9` | trạng thái | ENABLED → PAUSED | cùng trên |
| 17/09 10:32–10:41 | `ID_AA_and_anhdm_17/9`, `... #2` | tạo hai campaign Android, đặt giá thầu, bật | — → tCPA 1.000/3.999 → 1.000 VND; PAUSED → ENABLED | cùng trên |
| 17/09 15:33 | `ID_AA_and_anhdm_17/9 #2` | giá thầu | 1.000 → 2.125 VND | cùng trên |

Toàn bộ do `marketing2@eupgroup.net` thực hiện. Google Ads US không có thay đổi cài đặt nào trong kỳ. Lịch sử thay đổi chỉ lấy được từ 23/08/2026 (giới hạn 30 ngày của bản xuất), nên hai khối M1 và M2 không có nguồn bản ghi cài đặt nào để đối chiếu.

**Quan sát từ số liệu — KHÔNG phải hành động:** TikTok có chi campaign cài đặt từ 15/07 tới 30/07 rồi trống tới 15/09, chi trở lại 16/09 ở mức 6,25 tr/ngày; Meta có chi đều ~300 nghìn VND/ngày từ 22/06 tới 25/08, trống tới 07/09, chi 9,77 tr trong bốn ngày 08–11/09 rồi trống tiếp. Bản xuất của hai kênh này không mang lịch sử đổi trạng thái nên chưa nâng lên mức bản ghi cài đặt được.

**Quan sát từ số liệu — KHÔNG phải hành động ghi nhận:** Google US đổi campaign ba lần trong kỳ, đọc từ chuỗi chi theo ngày (lịch sử thay đổi cài đặt chỉ lấy được từ 23/08 nên hai khối M1 và M2 không có nguồn bản ghi để đối chiếu).

| Campaign | Cửa sổ có chi | Chi | Lượt cài kênh khai | CPI |
|---|---|---:|---:|---:|
| `US_AA_ios_anhdm_19/5` | 22/06–04/08 (44 ngày) | 19.994.282 | 1.554 | 12.866 |
| `US_AA_ios_anhdm_5/8` | 06/08–17/08 (12 ngày) | 3.518.599 | 273 | 12.889 |
| `US_AA_ios_anhdm_17/8` | 17/08–20/09 (35 ngày) | 9.448.345 | 567 | 16.663 |

Hai campaign rẻ hơn đều đã ngừng chi. Campaign đang chạy đắt hơn 29,3% so với mức của hai campaign trước. Đây là quan sát từ chuỗi chi, không phải bản ghi tắt campaign — bản xuất không mang lịch sử trạng thái cho hai khối đầu.

**Một quy ước cần bổ sung:** ba campaign của Indonesia đều được tạo bằng cách ĐỔI TÊN campaign đang có (`US_AA_ios_anhdm_19/5 #2` → `ID_AA_ios_anhdm_16/9`; `ID_AA_ios_anhdm_16/9 #2` → `ID_AA_and_anhdm_17/9`; `US_AA_and_anhdm_3/3 #2` → `ID_AA_and_anhdm_17/9 #2`). Đây đúng là lớp lỗi đã làm số Meta tháng 9 bị đếm gấp đôi trong lượt trước.

### 3.6 Yếu tố chính đẩy chi và đẩy CPI

| Yếu tố | Δ | Trọng số ước tính | Note |
|---|---|---:|---|
| TikTok mở lại ở mức 6,25 tr/ngày từ 16/09 | chi US M3 +115,0% so M2 | 100% mức tăng chi | 5 ngày chạy đã bằng 62,4% chi US cả khối 30 ngày |
| Dịch tỉ trọng sang kênh CPI cao | CPI gộp US +236,4% | 55–74% | mục 3.1, khoảng phụ thuộc thứ tự tính |
| Năng suất từng kênh giảm (Google IPM 25,24 → 14,73; Meta 7,80 → 2,92) | CPI gộp US | 26–45% | mục 3.1 |
| Khối chi chưa khớp kênh co lại — đây là chỗ Me/Re cải thiện | Me/Re US iOS 115,6% → 79,7% | gần như toàn bộ | Tính trên mỗi ngày của US iOS: `ME tổng` giảm 26,9% còn Re đi ngang (−2,7%), nên mức cải thiện đến từ CHI chứ không từ doanh thu. Phần chi giảm nằm trọn ở khối chưa khớp kênh (−71,5% mỗi ngày) trong khi chi bốn kênh đã nối TĂNG 100,0% mỗi ngày — tức Me/Re đẹp hơn không phải vì quảng cáo chạy tốt hơn |
| Khối chi chưa khớp kênh co lại | chi sổ M1 96,9 tr → M3 81,2 tr | — | tỉ lệ không khớp 74,1% → 34,4% |

### 3.8 Mốc đếm lượt cài — nguồn độc lập duy nhất đang phủ định mức CPI

| Nguồn đếm | Lượt cài iOS gắn nguồn Google, 22/06–09/09 | CPI Google US suy ra |
|---|---:|---:|
| Google Ads tự khai (bộ đã nạp) | 2.253 | 13.476 VND |
| GA4 của chính sản phẩm (`first_open`, nguồn google/cpc) | 534 | 56.857 VND |

Cửa sổ dừng ở 09/09 vì bộ dữ liệu GA4 của sản phẩm phủ 14/05–09/09/2026. Chi trong cửa sổ đó là 30.361.877 VND.

**Giới hạn đã biết của cả hai bên.** Google Ads đếm chuyển đổi của mục tiêu campaign; trên iOS phần lớn là mô hình hoá từ SKAN nên có xu hướng cao hơn thực tế. GA4/Firebase trên iOS mất phần lớn quy kết vì ATT nên có xu hướng thấp hơn — cùng cửa sổ đó GA4 ghi 23.295 lượt `first_open` iOS mang nguồn `(direct)`, tức chính cái bẫy này. Không nguồn nào một mình làm chuẩn.

**Hệ quả cho báo cáo.** Mọi bảng CPI ở mục 2.3 và 3.2 xếp được THỨ TỰ giữa các kênh, nhưng không chốt được mức. Thứ tự Google rẻ hơn Meta rẻ hơn TikTok chỉ giữ nguyên nếu ba kênh cùng bị một hệ số phồng như nhau — thứ chưa ai kiểm. Biên độ "gấp 8,6 lần" giữa TikTok và Google là con số mong manh nhất trong cả báo cáo.

**Đường ra đã mở sẵn.** Bản xuất lượt tải theo nguồn của App Store cho app này đã có yêu cầu ONGOING (mã `eed1261c`), Apple còn đang tạo dữ liệu nên chưa kỳ nào đọc được. Đây là mốc đếm độc lập cho iOS và là thứ chốt được câu này — không cần xin thêm quyền gì.

### 3.9 Next Steps

| Priority | Action | Lý do | Metric cải thiện | Target + Timeline | Dept route |
|:---:|---|---|---|---|---|
| P1 | Đặt trần chi mỗi ngày và ngưỡng CPI dừng cho TikTok US trước khi campaign chạy tới ngày thứ 7 | 5 ngày đầu đã tiêu 31,26 tr ở CPI gấp 8,6 lần Google US cùng thị trường | CPI TikTok | dưới 60.000 VND hoặc dừng — 24/09 | UA |
| P1 | Chốt định nghĩa cột `ME Ads Install` cho AA với đội sở hữu sổ, ghi vào `knowledge-base/data-notes/metric-definitions.md`; hỏi nhà ARTASY có org Apple Ads riêng không | 142,78 tr (56,9% ngân sách trong sổ) không khớp kênh, mà đã quét hết tài khoản quảng cáo và không tìm ra kênh nào chưa nối | chênh chi sổ ↔ kênh | ≤5% — 30/09 | UA + BI/Kế toán |
| P2 | Loại `facebook_reels` khỏi nhóm vị trí hiển thị của Meta, dồn chi về `instagram_reels` | `facebook_reels` lấy 10,8% chi kênh ở CPI 145.810 VND, gấp 3,9 lần `instagram_reels` | CPI Meta | dưới 40.000 VND — 07/10 | UA |
| P2 | Chốt chỉ số nghiệm thu cho campaign mục tiêu tiếp cận, hoặc dừng | 8,95 tr đã chi, chỉ số nghiệm thu chưa chốt trước khi chạy | chi phí 1000 hiển thị | có ngưỡng nghiệm thu — 24/09 | UA |
| P2 | Đối chiếu 737 lượt cài ID với bản xuất Google Play rồi chốt mức chi tiếp | hiện chỉ có một nguồn đếm là Google Ads tự báo | độ tin lượt cài | lúc Google Play phủ tới 20/09 | UA |
| P1 | Chốt một mốc đếm lượt cài iOS: đọc bản xuất lượt tải theo nguồn của App Store lúc Apple tạo xong, hoặc nối một MMP | hai nguồn hiện có lệch 4,22 lần nên mọi bảng CPI chưa chốt được mức (mục 3.8) | độ tin của CPI | có mốc chốt — 07/10 | UA + BI |
| P2 | Đối chiếu cài đặt campaign Google `_17/8` với `_5/8` và `_19/5`, dựng lại cấu hình rẻ hơn | hai campaign ở CPI 12.866–12.889 VND đã ngừng chi, campaign đang chạy 16.663 VND | CPI Google US | ≤13.000 VND — 07/10 | UA |
| P3 | Dựng khung phân bổ theo CPI thực đo, rà lại mỗi 14 ngày | ba khối liền nhau cho thấy tỉ trọng dịch trước, số đo theo sau | CPI gộp US | khung áp dụng từ kỳ 21/09 — 07/10 | UA |

---

## 4. Note

**Phương pháp.** Kỳ 22/06–20/09/2026 (91 ngày), cắt thành ba khối 30/31/30 ngày liền nhau để so ngang không cần chuẩn hoá theo độ dài. Ngày 21/09 để ngoài kỳ vì sổ chỉ số chỉ phủ tới 20/09 — ghi thêm để không đọc nhầm: ngày 21/09 TikTok vẫn chi 6.262.160 VND. Thị trường và nền tảng đọc từ bản xuất breakdown thật của từng kênh, không suy từ tên campaign. Phân rã tỉ trọng–năng suất tính trên "lượt cài mỗi triệu VND" theo công thức cộng tỉ trọng, đặt mốc năng suất ở khối M1. Tiền treo đặt mốc ở CPI Google US của CHÍNH khối đó, không lấy mốc chung cả kỳ và không lấy CPI Google gộp cả ID (CPI ID là 1.121 VND, dùng làm mốc cho US là trộn hai mặt bằng giá đấu).

**Độ phủ.** Sổ độ phủ `_pull_coverage.json` (lượt kiểm 21/09/2026) báo cả bốn kênh đạt, độ hụt 0,00%: Google Ads đối chiếu tổng cấp campaign, Meta đối chiếu chỉ số cấp campaign đi đường khác với đường đã nạp, TikTok đối chiếu báo cáo cấp nhà quảng cáo, Apple Search Ads đối chiếu báo cáo campaign không lọc. Nghĩa là phần không khớp ở mục 2.1 KHÔNG phải do thiếu một lượt kéo trong bốn kênh này.

**Yếu tố nhiễu nằm trong kỳ, không thuộc quảng cáo.** Năm bản phát hành iOS rơi vào đúng 91 ngày này: 2.1.1 (26/06) · 2.1.2 (15/07) · 2.1.3 (30/07) · 2.1.4 (11/08) · 2.1.5 (03/09) — nguồn `AA_iosVersionHistory_2026-09-14.csv`. Bản 2.1.2 và 2.1.4 đều thêm tính năng ở trang chính. Mọi thay đổi tỉ lệ cửa hàng và giữ chân trong kỳ có thể đến từ chính app, và báo cáo này không tách được phần đó ra khỏi phần quảng cáo.

**Lớp sản phẩm đang co lại, đọc cùng để không lạc quan sai.** Người dùng toàn sản phẩm rơi 27,0% qua ba khối (21.253 → 18.139 → 15.504) và FO rơi 24,6% (19.717 → 16.197 → 14.857), trong khi doanh thu đi ngang rồi nhích lên. Con số "`User Organic` US iOS +14,8%" ở mục 2.6 là lát một thị trường một nền tảng, KHÔNG phải hướng của cả sản phẩm.

**Caveat.**
- Ba kênh đếm lượt cài theo ba cách khác nhau (Google: chuyển đổi của mục tiêu campaign; Meta và TikTok: nền tảng tự quy kết cộng SKAN). Chênh phương pháp không giải thích được mức chênh 8,6 lần giữa TikTok và Google, nhưng làm mọi so sánh CPI giữa kênh chỉ đúng về hướng, không đúng về con số tuyệt đối.
- Cuối kỳ nằm trong vùng trễ quy kết của Meta và TikTok (1–3 ngày): lượt cài 18–20/09 có thể cộng thêm về sau, tức CPI hai kênh này có xu hướng giảm nhẹ lúc đọc lại.
- 48,6% khoản `ME Ads Install` của khối M3 dồn vào tuần 14–20/09, phần lớn trong 5 ngày. Doanh thu từ lượt cài của 5 ngày đó chưa nằm trong cột Re của khối M3, nên bảng 2.6 chưa đo được kết quả của đợt chi này.
- `Re` trong sổ chỉ phủ tới 19/09, nên khối M3 ở bảng 2.6 tính trên 29 ngày (cả tử và mẫu cùng cửa sổ, tỉ lệ so ngang được).
- Meta không trả được chiều thiết bị cùng lúc với chiều quốc gia, nên 9.769.946 VND chi Meta tháng 09 không tách được nền tảng; sổ chỉ số ghi khoản này ở US × Adr. Bảng 2.3 xếp nó vào US, không xếp vào nền tảng nào.
- Chưa có dữ kiện giữ chân hay doanh thu theo kênh, nên báo cáo không kết luận kênh nào mang người dùng tốt hơn — chỉ nói về chi phí mỗi lượt cài và về lớp kinh doanh ở mức thị trường × nền tảng.
- Không so sánh hiệu quả giữa US và ID: sức mua và mặt bằng giá đấu khác nhau, mỗi thị trường chỉ so với chính nó.
- TikTok chỉ có 21 ngày có chi trong 91 ngày (15–30/07 và 16–20/09), nên ba khối không phải ba đơn vị cùng mức phơi nhiễm. Ngân sách mỗi ngày của TikTok nhân 12,7 lần giữa khối M2 và M3.
- Trường nền tảng của sổ chưa đáng tin ở mức từng dòng: 9.769.946 VND chi Meta tháng 9 là chi US iOS theo tài khoản quảng cáo nhưng sổ xếp sang US × Adr. Câu "khối chênh nằm trọn ở US × iOS" vì vậy đúng ở mức thị trường, chưa chắc ở mức nền tảng.
- Báo cáo không có dòng nào về đối thủ, ngành hay mùa vụ. Đây là lát chi phí của một sản phẩm, không phải bản giải thích thị trường; nếu cần đặt CPI của AA cạnh mặt bằng ngành thì phải chạy một lượt phân tích riêng.
- Chưa đo được giữ chân hay doanh thu theo TỪNG kênh: bộ GA4 của sản phẩm chỉ phủ tới 09/09 và trên iOS không trả nguồn, nên không cắt được cohort theo kênh. Đây là giới hạn của nguồn, không phải việc chưa làm.
