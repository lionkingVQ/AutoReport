# [BÁO CÁO PAID ADS] — Đánh giá toàn diện hiệu quả creative ads trên Meta · TikTok · Google UAC · AppLovin, Artasy, 01/01–10/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-10
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist (Claude)
**Kiểm đối kháng:** Chưa chạy — The Evil chỉ chạy khi Leader gọi trực tiếp. Bản nháp đầu đã qua bốn lượt kiểm độc lập (tính lại số, soát luật, xem lại khung hình, kiểm thương hiệu); kết quả và phần đã sửa ở mục 4.
**Period so sánh:** PoP không dùng (đánh giá cả kỳ theo từng creative; mốc liền kỳ nằm trong từng bảng) | YoY: chỉ Meta US, cửa sổ 01/10–07/11/2026 so cùng cửa sổ 2025 (TikTok Q4/2025 ghi 0 conversion, AppLovin chỉ có từ 14/10/2026, Google đã đổi toàn bộ bộ creative)
**Nguồn dữ liệu:** bảng số do máy dựng ở `products/AA/Audited/ua/creative_eval_AA_*_2026-01-01_2026-11-10.csv` (54 file) từ `products/AA/Raw Data/UA/Paid Ads/` (Meta: file chi tiêu đã loại dòng trùng, `Meta/meta_creative_daily_AA_*`, `meta_creative_snapshot_AA_*`, `Meta/meta_placement_daily_AA_*`; TikTok: `TikTok/tiktok_ad_daily_AA_*`, báo cáo campaign đọc trực tiếp 10/11; Google: `Google Ads/google_ads_{ad,asset}_performance_*_2025-01-01_2026-11-01`, `asset_content`, `conversion_action`, `campaign_conv_action_daily`; AppLovin: `AppLovin/applovin_*_daily_usd_AA.csv`) · Singular `Attribution/Singular/singular_campaign_daily_AA.csv` · nhật ký thay đổi đọc trực tiếp từ Meta, TikTok, Google · khung hình và hồ sơ nội dung của 26 video ở `products/AA/Audited/ua/creative_frames_AA_2026-01-01_2026-11-10/` · tỷ giá `scripts/fx_rate.py` (25.769,77 ₫/USD, trung bình 14/10–10/11, 28 ngày)
**Scope:** creative ads của campaign mục tiêu cài đặt (install) trên 4 network, chỉ đo tới lượt cài (Google: tới `first_open`), 14 ô thị trường × nền tảng hợp lệ của AA (chi ngoài danh sách khai ra khối riêng). Verdict tính tới 07/11 (bỏ 3 ngày cuối vì install ghi nhận trễ). Loại Apple Search Ads: search brand, không có creative; chiếm ≈ 45% tổng chi paid 2026 (12.183 USD tới 25/10 = 314 triệu ₫ ở tỷ giá 14/10–10/11 hoặc 319 triệu ₫ ở tỷ giá trung bình cùng kỳ 26.188 ₫/USD; mẫu số = ASA cộng 377,4 triệu ₫ của bốn network, gồm 30,2 triệu ₫ TikTok REACH/VIDEO_VIEWS)

---

## 0. Chốt

- **Tình hình:** campaign install chi 347,1 triệu ₫ (Meta 162,2, TikTok 104,9, Google 55,3, AppLovin 24,7); đang chạy Meta 8, TikTok 6, AppLovin 1.
- **Creative:** Meta US 4/17 tên ad cao hơn nền cùng tuần, 13 ngang nền, 0 thấp hơn; TikTok 3/78 đơn vị cao hơn campaign (Chắc).
- **Vì sao:** nội dung chưa giải thích được; 26 video chỉ có tối đa 21 cảnh quay, cùng cảnh quay cho kết quả khác nhau.
- **Cần quyết:** AppLovin: tăng +20% (07/11 đạt ngưỡng 1 ngày) hay chờ 2 ngày liền. Không có P1; 6 P2 khác giữ và đo lại.
- **Rủi ro:** file chi tiêu Meta trùng 101 dòng (đã loại); install cấp ad TikTok chỉ thấy 56,5%; Google chỉ đo `first_open`; mẫu nhỏ.

---

## Giới hạn dữ liệu cần đọc trước

| # | Giới hạn | Số đo | Cách báo cáo này xử lý |
|---|---|---|---|
| 1 | File chi tiêu Meta trùng dòng | 101 dòng = 9.351.443 ₫ (5,5% chi thô) và 251 install; thô 171,52 triệu ₫ / 4.950 install → đã loại dòng trùng: **162,17 triệu ₫ / 4.699 install** (khoá trùng: ngày × nhóm quảng cáo × quảng cáo × quốc gia; 72 dòng của campaign tên cũ `US_AA_anhdm_22/9` và 29 dòng của `US_AA_ios_huonglnq_26/10` trùng hai campaign đổi tên) | Loại dòng trùng trước khi tính; số Meta trong `paid_ads_AA_fb_cleaned.csv` và `paid_ads_AA_all_cleaned.csv` đang cao hơn thật, chưa sửa (việc riêng) |
| 2 | Install cấp ad của TikTok chỉ là một phần install của campaign | Cấp ad thấy 1.514 / 2.681 install của campaign install (56,5%) tới 07/11; phần còn lại chỉ có ở cấp campaign | Xếp hạng TikTok **chỉ trong cùng campaign**; CPI tháng lấy từ install tổng cấp campaign |
| 3 | "Conversion" của Google = sự kiện Firebase `first_open`, không phải lượt cài ở store; cả 28 campaign đang PAUSED, chi cuối 23/10 | `first_open`/1.000 impression của US iOS và ID Android khác nhau theo thị trường; `asset_performance` thiếu 6,83% ngày; chi asset lệch 0,31–1,00 lần so với campaign | Google chỉ so trong cùng campaign; không tính CPI asset; không có đề xuất cho camp đang chạy |
| 4 | AppLovin chỉ có từ 14/10 (API giữ 45 ngày) và asset không có cột install | 959,9 USD (24,7 triệu ₫) / 364 install; ngày theo UTC | Chỉ IPM/CPI ở mức creative set; asset chỉ có chi/CTR |
| 5 | Chất lượng user theo creative chưa đo được | Singular chỉ có AA từ 13/10, chiều creative bị chặn quyền, nguồn Facebook báo lỗi đăng nhập | Mục 3.7 chỉ ghi proxy cấp campaign |
| 6 | Install ghi nhận trễ | 08–10/11 chưa chốt (file Meta ngày 10/11 lệch +15,7% so file chi tiêu) | Verdict tới 07/11 |
| 7 | Mẫu nhỏ | Meta US: 109 tên ad, 26 vật chất, 17 có ≥ 30 install có nền so sánh; trong 17 tên đó, 13 có khoảng tin cậy của chỉ số vs nền chứa 1,0 | Phần lớn kết luận là "chưa tách khỏi nền"; Winner/Loser chỉ khi khoảng tin cậy không chứa 1,0 |
| 8 | Phạm vi | Loại Apple Search Ads (≈ 45% chi paid 2026); chi ngoài danh sách thị trường đã khai: Meta 3,41 triệu ₫ (2,1%); Google ID Android chiếm 7,3% chi nhưng 40,0% `first_open` (nên không so `first_open` giữa thị trường) | ASA không có creative concept; phần ngoài danh sách ra khối riêng, không đưa vào xếp hạng |
| 9 | Nội dung video chỉ xem qua khung hình lưu | 208 khung (7–10 khung mỗi video, chọn theo thời điểm; nhãn giây lệch tới +0,5 s); 7/26 video có đủ 4 khung 0–3 giây; nhãn âm thanh suy từ transcript và phổ âm, chưa nghe trực tiếp | Nhận định cảnh 0–3 giây dựa thêm vào video gốc đã xem; số đếm nội dung tính theo cảnh quay riêng (mục 3.6) |

Quy ước đọc: **[immaterial]** = dưới cổng vật chất (chi < 1 triệu ₫ và < 5% chi thị trường), không kết luận. Nguồn: `creative_eval_AA_data_quality_flags_*.csv` (16 cờ, đủ ở Phụ lục F), `creative_eval_AA_reconcile_tieouts_*.csv`.

---

## 1. Executive Summary

Mọi campaign đang chạy đều ở US iOS (Meta 8, TikTok 6, AppLovin 1); Google UAC không còn campaign nào chạy. Không có P1. AppLovin chạm điều kiện tăng ngân sách đúng một ngày (07/11) nên xếp P2 chờ quyết. Có 7 đề xuất P2 (4 Meta, 2 TikTok, 1 AppLovin), gộp thành 5 dòng dưới đây; danh sách đủ (18 đề xuất cho camp đang chạy và 2 điều kiện bật lại) ở Phụ lục G.

### US iOS

| Priority | Vấn đề | Root cause (đã kiểm) | Giải pháp đề xuất (đúng quyền nhóm camp) | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Meta `US_AA_ios_anhdm_22/9` (nhóm `_anhdm_`: chỉ ngân sách và bật/tắt): `Thỏ xem phim` chiếm 96% chi của camp 01–07/11 (2,69 / 2,79 triệu ₫; 57 install = toàn bộ install của camp), chỉ số vs nền (tên ad, US) 1,07 [0,999–1,154]; CPI last7 48.949 ₫ = 102% mốc 47.949 ₫ (n = 57). `Chó sofa` trong camp chi 76.549 ₫ (2,7%), 0 install; tên ad này hai tuần gần nhất dưới nền (0,40 với 1 install; 0,58 với 5 install) | Ngang nền, chưa chạm ngưỡng nào; IPM tuần giảm cùng chiều nền (3,19 so 3,32 của phần còn lại); `Chó sofa` chưa đủ install để kết luận (phần lớn chi 7 ngày của tên ad nằm ở `claude_5/11`, ad set đã tắt 10/11) | Giữ ngân sách 400.000 ₫/ngày, không bật/tắt quảng cáo nào | CPI last7 trong 43.155–62.334 ₫ (n ≥ 10); đọc lại 17/11 |
| P2 | Meta `US_AA_ios_huonglnq_26/10_IGreel` (nhóm khác): CPI last7 43.308 ₫ = 90,3% mốc (n = 38), ngưỡng tăng ≤ 43.155 ₫ chênh 153 ₫; `Cat 2` chỉ số vs nền 1,59 [1,13–2,16] (40 install; khoảng tin cậy chưa hiệu chỉnh nhiều phép so) | Ngân sách vừa đổi 100.000 → 300.000 → 400.000 ₫ (04/11, 06/11; bản ghi T1) nên last7 trộn trước/sau | Giữ ngân sách 400.000 ₫; làm thêm biến thể từ `Cat 2` trong ad set IG Reel: đổi hook câu hỏi thành lời mời, bỏ khung "From this → To this" (trái giọng `brand-voice.md`), cảnh mở chỉ có Artasy, theo bốn ràng buộc cứng của AA | Mỗi biến thể mới ≥ 30 install và cận dưới chỉ số ≥ 1,0; đọc lại 17/11 và 24/11 |
| P2 | TikTok `US_AA_ios_huonglnq_26/10` (nhóm khác): last7 CPI 27.504 ₫ (n = 91; mốc = last7 của chính camp); Spark `polka dots` tách khỏi campaign mức Chắc (×1,37) và chiếm 58,0% chi | Mốc là chính camp nên chưa có mốc độc lập; last7 chứa các lần chỉnh mức ngân sách 04/11 và 06/11 (T1); đơn vị còn lại đều [immaterial] | Giữ ngân sách 500.000 ₫/ngày; **tắt 2 Spark có caption trái checklist thương hiệu** (`study reset your brain…`: hướng học sinh và hứa tác dụng tinh thần; `heal yourself…`: ngôn ngữ trị liệu); giữ `polka dots` vì kết quả nhưng không dùng caption làm mẫu; thêm 2–3 Spark mới qua checklist (caption không "therapy/heal"; 5 giây đầu không icon hoặc nhãn bên thứ ba, thuốc lá/rượu; không nhân vật trẻ em) | CPI last7 08–14/11 ≤ 24.754 ₫ (+20%) hoặc > 35.755 ₫ (giảm/tắt), n ≥ 10; đọc lại 14/11 |
| P2 | AppLovin `US_AA_ios_huonglnq_19/10`: last7 CPI 1,94 USD (n = 90). Theo ngày (UTC): 07/11 là 1,45 USD với 17 install (≤ ngưỡng tăng 1,75); 06/11 (2,80) và 08/11 (2,74) chỉ 9 install; 09/11 là 2,18 | Chi TB 24,97 USD/ngày (> 10 USD). Mốc = last7 của chính camp; chỉ một ngày chạm ngưỡng tăng, hai ngày liền kề không giữ được | Giữ ngân sách; chờ 2 ngày liền CPI ngày ≤ 1,75 USD (≥ 10 install) mới tăng +20% (≈ 29,96 USD/ngày). Nếu Leader áp đúng chữ quy tắc (một ngày) thì tăng ngay | CPI last7 trong 1,75–2,52 USD (n ≥ 10); đọc lại 17/11 |
| P2 | Meta `US_AA_ios_claude_2/11` (nhóm `_claude_`): CPI last7 78.702 ₫ = 164% mốc (n = 23) | Campaign tạo lại 02/11, mới 6 ngày dữ liệu (< 7 ngày = đang học) | Giữ, chưa tắt; tắt nếu CPI last7 08–14/11 > 62.334 ₫ với n ≥ 10 | CPI last7 ≤ 62.334 ₫; đọc lại 17/11 |

### Các ô còn lại

| Ô | Tình hình |
|---|---|
| US Android | Chỉ Google (0,84 triệu ₫ / 223 `first_open`, chạy 03–10/03), PAUSED — không có đề xuất |
| VN, ID Android | Google PAUSED ngày 23/10 (VN 0,84 triệu ₫ / 474 `first_open`; ID 4,01 triệu ₫ / 4.501 `first_open`, ngoài danh sách ô đã khai); Meta VN 0,78 triệu ₫ / 66 install |
| GB, CA, AU (iOS) | Meta chi nhỏ (GB 5,41 triệu ₫ / 165 install, CA 5,95 / 246, AU 1,64 / 35), không có campaign đang chạy; ở CA `Thỏ xem phim` cao hơn nền (1,27) và `Chó sofa` thấp hơn nền (0,69), mức Gợi ý |
| DE, FR | Meta chi 0,38 và 0,48 triệu ₫ (14 và 21 install), không đủ mẫu, không có campaign đang chạy |

Hành động hợp nhất: chỉ ô US iOS có P2 nên bảng hợp nhất trùng bảng US iOS ở trên và không lặp lại. **Việc ngoài báo cáo:** giao dựng lại file chi tiêu Meta (loại 101 dòng trùng); khai thêm thị trường ngoài danh sách (ID, SG, PH, IE) nếu muốn phân tích phần chi này.

---

## 2. Bảng số tổng

**2.1 Chi và số đo theo network, 01/01–10/11/2026.** Mỗi network đọc theo định nghĩa của chính nó; báo cáo không cộng install giữa network và không xếp CPI giữa các network. Tổng chi campaign install = 347,1 triệu ₫ (TikTok REACH/VIDEO_VIEWS 30,2 triệu ₫ ghi riêng, ngoài tổng).

| Network | Chi 01/01–10/11 (triệu ₫) | Install (network tự báo) | Đo bằng | Creative / đơn vị | Camp đang chạy / tổng | Ghi chú |
|---|---:|---:|---|---|---:|---|
| Meta | 162,2 | 4.699 | install (Meta tự báo) | 118 tên ad (30 tên ≥ 1 triệu ₫ ≈ 86% chi) | 8/77 | đã loại 101 dòng trùng trong file chi tiêu |
| TikTok — campaign install | 104,9 | 2.905 | install tổng cấp campaign | 78 đơn vị vật chất (video/Spark) | 6/45 | cấp ad chỉ thấy 56,5% install nên chỉ xếp hạng trong cùng campaign |
| TikTok — mục tiêu khác (REACH/VIDEO_VIEWS) | 30,2 | — | — | không chấm IPM/CPI |  | khối riêng, ngoài bảng install |
| Google UAC | 55,3 | — | 11.264 `first_open` (Firebase): không phải install | 18 nhóm quảng cáo (chủ đề), 160 asset (30 video) | 0/28 | cả 28 campaign PAUSED, chi cuối 23/10 |
| AppLovin (từ 14/10) | 24,7 | 364 | install (AppLovin tự báo) | 6 creative set trong 3 campaign | 1/3 | 959,9 USD × 25.769,77 ₫/USD |

Nguồn: `creative_eval_AA_portfolio_monthly_*.csv`, `creative_eval_AA_status_campaigns_*.csv`. Cột "Camp đang chạy" đọc trực tiếp trạng thái trên network ngày 10/11 (Meta: campaign ACTIVE; TikTok: ENABLE; AppLovin: có chi 08–10/11 theo UTC vì API không trả trạng thái; Google: cả 28 campaign ở trạng thái PAUSED, chi cuối 23/10).

**2.2 Meta US so cùng kỳ năm trước (01/10–07/11).** IPM giảm 39,9% trong khi CPM giảm 6,7%, nên toàn bộ mức tăng 55,2% của CPI nằm ở IPM (khả năng ra install trên mỗi 1.000 lượt hiển thị), không nằm ở giá hiển thị (CPI = CPM ÷ IPM). Trước phép so cùng kỳ đã quét dị thường `User Ads` năm 2025 (`scripts/anomaly_scan.py`, 22/33 ô có dữ liệu, 01/04–31/12/2025): 0 ngày bất thường; 11 ô Web thiếu file nên không kết luận cho ô Web.

| Meta US | 01/10–07/11/2026 | 01/10–07/11/2025 | Δ so cùng kỳ |
|---|---:|---:|---:|
| Chi (₫) | 51.263.245 | 33.584.282 | +52,6% |
| Impression | 259.074 | 158.278 | +63,7% |
| Install | 1.116 | 1.135 | −1,7% |
| CPM (₫) | 197.871 | 212.185 | −6,7% |
| IPM | 4,31 | 7,17 | −39,9% |
| CPI (₫) | 45.935 | 29.590 | +55,2% |
| Số creative có chi | 60 | 15 | +300,0% |

Quan sát từ số liệu — **không phải hành động, không phải nguyên nhân** (T2): tên creative hai năm không trùng nhau nên không so được từng creative; IPM giảm ở mọi dải chi chứ không chỉ do tản chi ra nhiều creative hơn — top 5 theo chi 7,31 → 4,57, phần còn lại 5,11 → 3,60 (`creative_eval_AA_meta_yoy_bands`); 44 creative ra mắt từ 01/10/2026 có IPM 3,73 (15,7 triệu ₫), 16 creative cũ hơn có IPM 4,54 (35,5 triệu ₫). Nhật ký thay đổi Meta (toàn tài khoản, mọi thị trường; Phụ lục A.5) cho thấy nhiều thứ đổi cùng lúc: tổng sự kiện 151 → 1.169, tạo quảng cáo 10 → 109, cập nhật nhắm mục tiêu 6 → 32 (thêm 0 → 11 ở loại `targets_spec`), mục tiêu tối ưu 6 → 24, chiến lược giá thầu 6 → 24, nên chưa tách được nguyên nhân. **Nên làm gì:** không dùng IPM 2025 làm mốc cho creative 2026; mốc dùng trong báo cáo là nền cùng tuần cùng thị trường (mục 3.1).

---

## 3. Chi tiết

### 3.1 Meta

**Tiền đi đâu.** Meta chi 162,17 triệu ₫ / 4.699 install (đã loại dòng trùng); US chiếm 88,9% chi (tới 10/11). 118 tên ad, trong đó 30 tên chi ≥ 1 triệu ₫ chiếm ≈ 86% chi tới 10/11; riêng `Thỏ xem phim` chiếm 23,5% chi Meta tới 07/11 (36,41 / 155,24 triệu ₫, mọi thị trường; 29,38 triệu ₫ ở US). IPM theo tháng của cả Meta dao động từ 2,8 (T5) đến 8,0 (T3) (Phụ lục A.3), nên so IPM toàn kỳ giữa các creative chạy ở tháng khác nhau là so lẫn thời điểm.

**Creative nào cao hơn nền (US).** Thước đo chính là chỉ số vs nền cùng tuần: install thực ÷ install kỳ vọng nếu creative làm như phần còn lại của US trong cùng tuần (1,0 = ngang nền), khoảng tin cậy 95%. Trong 17 tên ad vật chất có ≥ 30 install có nền so sánh: **4 tên cao hơn nền, 13 ngang nền (khoảng chứa 1,0), 0 tên thấp hơn nền.** Khoảng tin cậy chưa hiệu chỉnh cho 17 phép so (kỳ vọng ≈ 0,85 kết quả dương giả); `CMM2` có cận dưới 1,02 và `Cat 2` chỉ 40 install; trong 4 tên chỉ `Chó sofa` và `Cat 2` đang chạy.

| Creative (tên ad, US) | Chi (₫) | Install | Install có nền so sánh | IPM | CPI (₫) | Chỉ số vs nền cùng tuần [95%] | Đọc | Nhãn IPM toàn kỳ (so cả nhóm US) | Chạy | Đang chạy |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|
| CZ2 (3 video) | 12.154.045 | 592 | 365 | 8,50 | 20.530 | 1,63 [1,47–1,80] | cao hơn nền | Chắc: cao hơn nhóm | 09/02–03/04 |  |
| Chó sofa (7 video) | 23.133.356 | 731 | 276 | 6,81 | 31.646 | 1,61 [1,43–1,82] | cao hơn nền | Chắc: cao hơn nhóm | 19/05–07/11 | có |
| Cat 2 (2 video) | 1.349.017 | 40 | 40 | 6,47 | 33.725 | 1,59 [1,13–2,16] | cao hơn nền | ≈ Chưa tách khỏi nhóm | 16/10–07/11 | có |
| CMM2 (2 video) | 1.564.996 | 76 | 76 | 8,20 | 20.592 | 1,30 [1,02–1,63] | cao hơn nền | Chắc: cao hơn nhóm | 01/01–08/01 |  |
| Multi test (4 video) | 5.360.906 | 132 | 28 | 5,77 | 40.613 | 1,77 [1,18–2,56] | chưa đủ mẫu (< 30 install có nền) | ≈ Chưa tách khỏi nhóm | 06/05–19/05 |  |
| Thỏ xem phim (5 video) | 29.380.379 | 752 | 752 | 4,80 | 39.070 | 1,07 [0,999–1,154] | ngang nền (khoảng chứa 1,0) | Chắc: thấp hơn nhóm | 22/09–07/11 | có |

`Chó sofa` chỉ có 276 trong 731 install nằm ở tuần mà phần còn lại của US đủ 1.000 impression (từ 15/06 đến 27/07, phần còn lại của US chỉ có 40–85 impression mỗi tuần); hai tuần gần nhất thấp hơn nền: tuần 26/10 chỉ số 0,40 (1 install), tuần 02/11 chỉ số 0,58 (5 install), n nhỏ nên chưa kết luận tắt. Chi 7 ngày (01–07/11) của tên ad là 558.317 ₫: 424.796 ₫ ở `claude_5/11`, 76.549 ₫ ở `anhdm_22/9`, 56.972 ₫ ở campaign test. `Multi test` chỉ 28 install có nền nên chưa gọi là cao hơn nền. `Thỏ xem phim` có nhãn IPM toàn kỳ "Chắc: thấp hơn nhóm" nhưng chỉ số vs nền là 1,07 [0,999–1,154]: IPM toàn kỳ thấp vì nó chạy ở các tuần IPM chung của US thấp, không phải vì nó kéo IPM xuống.

**Tên ad không phải đơn vị nội dung.** `CZ2` và `Thỏ xem phim` là cùng một cảnh quay (so khung hình, mục 3.6) nhưng cho chỉ số vs nền 1,63 và 1,07 trên cùng thị trường US; hai tên chạy ở hai giai đoạn khác nhau (`CZ2` 09/02–03/04, `Thỏ xem phim` 22/09–07/11). Chênh lệch có thể đến từ thời điểm chạy, nhóm quảng cáo hoặc phân phối, chưa tách được (T2); không đọc nó như khác biệt về nội dung. Thiếu để tách hẳn: breakdown placement và đối tượng cấp quảng cáo (file creative daily chỉ có cấp quảng cáo × ngày).

**Tier theo IPM không được chỉ số xác nhận.** Quy tắc top/bottom 20% IPM cho 6 Winner và 2 Loser ở US; 4 tier không được xác nhận vì khoảng tin cậy của chỉ số chứa 1,0: `Ipad` (Winner, 0,99 [0,82–1,19]), `Pink house` (Winner, 1,16 [0,99–1,35]), `Slay girl` (Loser, 1,04 [0,71–1,46]), `Artist Sound` (Loser, 0,78 [0,41–1,33]; 13 install). Cả 8 nhãn "thấp hơn nhóm" của US (vật chất) đều có khoảng chứa 1,0 — **không có Loser theo luật cứng ở Meta US**. Trong các tên vật chất ở thị trường khác (n ≥ 30, khoảng không chứa 1,0): `Thỏ xem phim` ở CA cao hơn nền (1,27 [1,04–1,55]; 117 install) và `Chó sofa` ở CA thấp hơn nền (0,69 [0,48–0,96]; 34 install), mức Gợi ý; `GT2` ở CA cũng cao hơn nền (3,27 [2,20–4,66]; 30 install có nền) nhưng chi 262.276 ₫ nên dưới cổng vật chất.

**Giữ chân đầu video không xếp hạng được creative.** Đường cong giữ chân live của 12 video đại diện (Phụ lục A.2; số live chưa land vào Raw Data): sau 3 giây còn 25–36% lượt phát ở 11/12 video (tức 64–75% rời trước giây 3), riêng `Artist Sound` còn 54% nhưng có install thấp nhất và là video duy nhất có cảnh mở khác hẳn (montage lối sống, không có tay hay iPad trong ~3,8 giây đầu). Hệ số tương quan hạng (Spearman) giữa phần trăm lượt phát còn lại và chỉ số vs nền cùng tuần, n = 12 video (mẫu chọn phân tầng, không ngẫu nhiên): giây 3 ρ = -0,41 (p hoán vị ≈ 0,19), giây 6 ρ = -0,54 (p hoán vị ≈ 0,08); bỏ `Artist Sound` (giữ chân cao nhất, install thấp nhất; cảnh mở khác hẳn 11 video còn lại): giây 3 ρ = -0,23 (p hoán vị ≈ 0,50, n = 11). Hai trong 12 video (`CZ2`, `Thỏ xem phim`) là cùng một cảnh quay nên số đoạn quay riêng là 11. Chẩn đoán đúng vai trò: hook nói video giữ người xem tới đâu, không nói người xem có cài app hay không.

**Bản ghi thay đổi (T1) và quan sát (T2/T4)** — số 3 ngày trước ↔ sau là số đo, không kết luận nhân quả; 6 thay đổi đại diện ở Phụ lục A.5. Sau cửa sổ kết luận (10/11): hai ad set của `claude_5/11`, ad set Day ver và một quảng cáo của `claude_2/11` được đặt Không hoạt động (T1).
- Chi/ngày của `US_AA_ios_anhdm_22/9` tuần 02/11 khớp mức 400.000 ₫ (398.583 ₫/ngày); bản ghi T1 cuối cùng của campaign là 800.000 → 600.000 ₫ ngày 26/10, trạng thái đọc ngày 10/11 là 400.000 ₫ và **không có bản ghi chuyển 600.000 → 400.000** — không viết "đã giảm ngân sách".
- Nền US giảm theo tuần khi số creative tăng: IPM 5,76 (05/10; 11 creative) → 3,27 (02/11; 35 creative; 3,32 nếu bỏ `Thỏ xem phim`). 44 creative ra mắt từ 01/10 có IPM 3,73 (278 install), 16 creative ra mắt trước 01/10 có IPM 4,54 (838 install) trong cùng cửa sổ 01/10–07/11 — mô tả, chưa tách được ảnh hưởng của mùa vụ và của việc chia chi ra nhiều creative.
- `US_AA_ios_huonglnq_26/10` có hai campaign cùng tên (một bản đổi tên thành `_IGreel` ngày 30/10): mọi số last7/last14 và số trước ↔ sau gắn tên này là tổng gộp hai campaign.

### 3.2 TikTok

**Tiền đi đâu.** TikTok chi 135,15 triệu ₫ (01/01–10/11): campaign install 104,92 triệu ₫ và 2.905 install (install tổng cấp campaign); campaign REACH/VIDEO_VIEWS 30,24 triệu ₫ nằm ngoài bảng IPM/CPI. Tháng 09 chi 46,61 triệu ₫ / 603 install (CPI cấp campaign 77.299 ₫), tháng 10 chi 29,74 triệu ₫ / 1.247 install (23.849 ₫; file chi tiêu cũ ghi 977, số mà báo cáo tháng 10 đã dùng: cột conversion của file đó chỉ gồm phần install iOS ghi nhận muộn từ 15/10 và chưa đủ, trước 15/10 không có; số tổng đọc trực tiếp cấp campaign là 1.247 và là số báo cáo này dùng; nếu chia cho 977, CPI là 30.440 ₫), tháng 11 tới 10/11 chi 14,07 triệu ₫ / 462 install (30.454 ₫; 08–10/11 chưa chốt) (Phụ lục B.2). `US_AA_ios_anhdm_16/9` chiếm 36,5% chi campaign install tới 07/11 (36,25 / 99,41 triệu ₫; 548 install; CPI cấp campaign 66.142 ₫) và được tắt ngày 21/09 (T1).

**Cấp ad chỉ thấy 56,5% install, nên chỉ so trong cùng campaign.** Install cấp ad khớp 1.514 / 1.519 conversion cấp campaign (−0,33%) nhưng chỉ bằng 56,5% tổng install của campaign install; từng campaign ở Phụ lục B.3. Trong 78 đơn vị vật chất (53 Spark, 25 video tải lên): 3 "Chắc: cao hơn", 9 "Gợi ý: cao hơn", 1 "Gợi ý: thấp hơn", 1 "Chắc: thấp hơn", 7 "≈ Chưa tách khỏi nhóm", 55 "Chưa đủ mẫu", 2 "Mẫu quá nhỏ" (14 đơn vị có nhãn ở Phụ lục B.4). Ba đơn vị Chắc cao hơn: Spark "Give me your feedback—does it look too red?" (`anhdm_28/9`, ×1,33; 179 install), video "Blanket" timelapse (`huonglnq_21/10`, ×1,40; 65 install), Spark "polka dots" (`huonglnq_26/10`, ×1,37; 73 install, đang chạy); Chắc thấp hơn: Spark "pov begin your childhood hobby…" (`anhdm_16/9`, ×0,68; 39 install; chi 7,52 triệu ₫). Hai trong ba đơn vị cao hơn dùng cảnh quay cũng chạy trên Meta (cảnh "Give me your feedback" = `CZ2` và `Thỏ xem phim`; "polka dots" = `Brush`), nơi chúng cho kết quả cao hơn nền (`CZ2`) hoặc ngang nền (`Thỏ xem phim`, `Brush`); nhãn mang nghĩa theo từng network nên không so trực tiếp.

**Cùng một video, IPM khác nhau theo campaign.** Bài đăng `7636818178252950804` ("Late night coloring with me" / "Bé bán diêm") có IPM cấp ad 4,16 (`anhdm_28/9`, 94 install), 5,10 (`huonglnq_12/10`, 19 install), 1,57 (`hienbt_19/5`, 39 install) và 1,27 (`anhdm_15/7`, 20 install). IPM tuyệt đối khác nhau tới 4 lần giữa campaign, trong khi tỉ số so với IPM của chính campaign chỉ 0,93–1,13 ở hai campaign lớn nhất: gọi "creative thắng" chỉ trong campaign, không dùng IPM tuyệt đối xuyên campaign.

**Spark và video tải lên.** Trong cùng campaign, bài đăng gốc (Spark) có IPM cao hơn video tải lên: `anhdm_28/9` 4,08 (19 đơn vị, 420 install) so với 1,19 (66 đơn vị, 20 install); `huonglnq_12/10` 3,92 (26 đơn vị, 137 install) so với 1,25 (111 đơn vị, 60 install). Phần video tải lên có 16.853 và 48.096 impression và Smart+ dồn 94% chi `anhdm_28/9` vào Spark — mô tả, chưa tách được ảnh hưởng của phân phối.

**Hook, giữ chân và IPM tương đối.** Trên 85 đơn vị ≥ 1.000 impression, tương quan hạng với IPM tương đối trong campaign: hook 2 giây ρ = 0,33 (p = 0,002), xem hết ρ = 0,39 (p < 0,001); cùng chiều, ρ từ 0,33 đến 0,39, các đơn vị cùng campaign không độc lập — không phải nhân quả. Bản ghi thay đổi (T1, tài khoản dùng chung nên không phân biệt được từng người) ở Phụ lục B.5; log không phủ 01–20/01 và 22–31/03.

### 3.3 Google UAC

**Tiền đi đâu.** Google chi 55,32 triệu ₫ và ghi 11.264 `first_open` (sự kiện Firebase, hai action primary: Android 7135493426, iOS 7135493732 — không phải lượt cài ở store, không so với install của network khác). Cả 28 campaign đang PAUSED, chi cuối 23/10. Chi theo thị trường × nền tảng (mỗi dòng đọc riêng, không so `first_open` giữa các dòng):

| Thị trường · nền tảng | Chi (triệu ₫) | % chi | first_open |
|---|---:|---:|---:|
| US iOS | 47,02 | 85,0% | 3.646 |
| ID Android | 4,01 | 7,3% | 4.501 |
| Global Android | 2,61 | 4,7% | 2.420 |
| US Android | 0,84 | 1,5% | 223 |
| VN Android | 0,84 | 1,5% | 474 |

**US iOS theo tháng** (chi cuối 24/09): `first_open`/1.000 impression giảm từ 38,0 (T5) xuống 14,7 (T9), CTR từ 6,4% xuống 2,4%, CPM từ 490.958 ₫ xuống 257.380 ₫, ₫/`first_open` từ 12.919 lên 17.488 (Phụ lục C.4). Quan sát T2: chưa tách được mỏi creative khỏi đổi campaign và đổi cơ cấu.

**Nhóm quảng cáo (chủ đề) và asset — so trong cùng campaign.** `ID_AA_and_huonglnq_19/10`: nhóm "Naomi" 10,40 `first_open`/1.000 impression (484 `first_open`) cao hơn nhóm "New creative" 8,05 (238 `first_open`), cả hai mức Chắc; ở `VN_AA_and_huonglnq_19/10` hai nhóm không tách (8,54 so với 10,11). `US_AA_ios_anhdm_5/8`: "Artist" 29,15 (213) cao hơn "BGM ASMR" 21,91 (60), mức Gợi ý. Video: trong `ID_AA_and_anhdm_17/9 #2`, `u5ZvDWAnlqg` 20,6 cao hơn campaign 16,6 (146 `first_open`) và `QY8lW6vt1AU` 6,1 thấp hơn (43 `first_open`), cả hai mức Chắc.

**Chữ trị liệu và lời hứa giấc ngủ/stress (an toàn thương hiệu).** Ngôn ngữ y khoa/trị liệu là ràng buộc cứng của AA (`brand-guideline.md`, `brand-voice.md`; Leader MKT, 16/10/2026). Trong 116 asset chữ (74.638 impression): 7 asset gắn cờ `therapy_medical` ("Color therapy…", "Sleep Therapy", "to heal", "Fix Your Sleep"; 1.559 impression, 52 `first_open`); 12 asset hứa tác dụng lên giấc ngủ hoặc stress mà bộ gắn cờ không bắt (có chữ "sleep" hoặc "stress"; 15.656 impression, 826 `first_open`), gồm `Color yourself to sleep` (7.607 impression) và `Stress Less with Coloring` (6.325); và 8 asset hứa tác dụng lên tinh thần (`This app will calm you`, `Your mind finally quieting down...`, `Reset Your Mood with Color`…; 3.459 impression, 111 `first_open`). Cả ba nhóm trái ràng buộc cứng khi đọc theo chữ ("tuyên bố cải thiện sức khoẻ", `brand-voice.md`): nhóm 7 và nhóm 12 gỡ trước khi bật lại, nhóm 8 xem lại; ngoại lệ nào chỉ được giữ khi người phụ trách thương hiệu ghi quyết định. Cả 28 campaign đang PAUSED nên chưa có rủi ro đang chạy (Phụ lục H).

### 3.4 AppLovin

AppLovin (từ 14/10, ngày theo UTC) chi 959,90 USD (24,74 triệu ₫ ở 25.769,77 ₫/USD), 364 install, 17.582 impression, CPI 2,64 USD, IPM 20,70. `US_AA_ios_huonglnq_19/10` chiếm 79,5% chi (763,34 USD; 276 install; CPI 2,77 USD; IPM 20,79) và là campaign duy nhất còn chi 08–10/11 (suy từ chi theo ngày vì API không trả trạng thái).

- **CPI theo ngày của `19/10` (UTC):** 01/11 2,08 · 02/11 1,81 · 03/11 1,85 · 04/11 2,09 · 05/11 1,91 · 06/11 2,80 (9 install) · 07/11 1,45 (17 install) · 08/11 2,74 (9 install) · 09/11 2,18 (10 install). Ngưỡng tăng ≤ 1,75 USD (90% × last7 1,94), ngưỡng giảm > 2,52 USD (130%). Chỉ 07/11 chạm ngưỡng tăng; không ngày nào chạm ngưỡng giảm với ≥ 10 install (06/11 và 08/11 chưa đủ mẫu). Bảng ngày ở `creative_eval_AA_applovin_daily_campaign_*.csv`.
- **Loại creative:** trong `19/10`, VIDEO_GRAPHIC IPM 21,31 (133 install / 6.241 impression) và VIDEO_PLAY IPM 21,24 (131 / 6.169) không tách nhau (p = 1,0). Không creative set nào tách khỏi nhóm: Animal 23,40 · Winter 20,71 · Thỏ gấu 17,73 (p = 0,114 / 1,0 / 0,112).
- **Một ô duy nhất mang nhãn Gợi ý thấp hơn:** `Thỏ gấu` × VIDEO_GRAPHIC, IPM 13,76 (25 install / 1.817 impression, CPI 3,87 USD) so với 21,90 ở phần còn lại của campaign (p = 0,021; 1 trong 12 phép so, chưa hiệu chỉnh; theo hiệu chỉnh Bonferroni cần p < 0,004 nên không đạt) nên xếp P3.
- **Playable (6 file):** 63,2% unique interact trên impression nhưng chỉ 1,65% chuyển store trên unique interact (70 / 4.235; khoảng 95% 1,31–2,08%); lỗi hiển thị hoặc chạy 2,57% (172 / 6.705: black view 151, runtime 21, lỗi render 0). Không file nào tách khỏi nhóm.
- **T1:** chưa có bản ghi thay đổi cài đặt cho AppLovin (API không trả nhật ký thay đổi) — ghi ở bản đồ năng lực.

---

### 3.5 Vòng đời và nhịp ra creative (Meta; TikTok chỉ có nhịp)

Bảng nhịp ra creative và độ tập trung theo tháng ở Phụ lục A.3 (đếm theo tên ad × thị trường; tháng 11 tính tới 07/11).

- **Nhịp không đều:** tháng 01 có 39 creative mới (20 tên ad khác nhau), tháng 02–08 chỉ 0–10 creative mới mỗi tháng, tháng 09 có 30 và tháng 10 có 66. Tháng 07 chỉ còn 3 creative có chi, riêng `Chó sofa` chiếm 99,1% chi tháng (tổng chi tháng 9,25 triệu ₫); tháng 06 là 79,4%.
- **Chi vào creative chưa từng chạy:** 100% (tháng 01 và 05), 58,7–94,7% (các tháng 02, 04, 08, 09), 0–21,9% (các tháng 03, 06, 07, 10, 11). Tháng 10 có 66 creative mới nhưng chỉ 21,9% chi đi vào chúng: 78,1% vẫn nằm ở creative đã chạy từ trước (chủ yếu `Thỏ xem phim`, 50,4% chi tháng).
- **Đọc vòng đời bằng IPM theo tuần so với phần còn lại cùng tuần** (chỉ khi tuần đó có nền ≥ 1.000 impression; có cột cờ cho biết campaign chính của tuần có đổi cơ cấu placement ≥ 15 điểm so với tuần trước không — có cờ thì chưa được gọi là "mỏi"). Bảng của `Thỏ xem phim` (7 tuần, 29,4 triệu ₫), `CZ2` (8 tuần, 12,2 triệu ₫) và `Chó sofa` (từ 18/05) ở Phụ lục A.4.

**Đọc:** (1) `CZ2` giữ IPM 6,4–9,4 suốt 8 tuần, chỉ số tuần 0,78–3,16 (dao động theo tuần chứ không xuống dần): chưa thấy dấu hiệu mỏi trong cửa sổ chạy. (2) `Thỏ xem phim`: IPM từ 7,58 (tuần đầu, 51 install) xuống 3,19 (tuần 02/11, 73 install); phần còn lại cùng tuần cũng xuống từ 5,35 xuống 3,32, nên chỉ số tuần đi từ 1,42 về 0,96 — không tuần nào có cờ đổi cơ cấu placement. Mỗi chỉ số tuần có 51–157 install nên khoảng tin cậy rộng (khoảng ±16–28%); xu hướng giảm phù hợp với giả thuyết mỏi nhưng chưa đủ mẫu để khẳng định. (3) `Chó sofa`: IPM tuần ở 7,0–9,0 trong các tuần 29/06–13/07 rồi 4,4–5,6 trong các tuần 20/07–03/08 khi creative này chiếm gần hết chi và không có nền để so; hai tuần gần nhất (26/10, 02/11) chỉ số 0,40 và 0,58 với 1 và 5 install. Phù hợp với mỏi hoặc với mùa vụ, **chưa tách được** hai khả năng vì không có nền cùng tuần ở giai đoạn giữa. **Nên làm gì:** chỉ nói "mỏi" khi đồng thời (a) chỉ số tuần giảm, (b) không có cờ placement, (c) nền cùng tuần không giảm cùng chiều; với `Thỏ xem phim`, theo dõi chỉ số tuần của 2 tuần tới ở mức n ≥ 100 install trước khi đổi quyết định.

### 3.6 Mẫu nội dung (mô tả, n nhỏ — không gọi là quy luật)

Đã xem 26 video (12 Meta, 8 TikTok, 6 Google), mỗi video gắn nhãn cố định và lưu 7–10 khung hình (Phụ lục E; mã `mt` = Meta, `tt` = TikTok, `gg` = Google). Chọn phân tầng nên mẫu không ngẫu nhiên. **26 video chỉ có tối đa 21 cảnh quay riêng** (so khung hình bằng tương quan điểm ảnh rồi xem lại bằng mắt): `CZ2` = `Thỏ xem phim` = `tt1`; `Chó sofa` = `gg1`; `Brush` = `tt3` ("polka dots"); `gg5` = `tt7` ("Bé bán diêm"). Còn các đoạn dùng chung ngắn nên 21 là cận trên: menu Focus "Me time" ở `mt3`, `mt12`, `gg5`, `tt7`; end card "Install Now" ở `CMM2` và `CMS1`; cảnh "8:00" ở `gg2` và `Artist Sound`. Nhóm kết quả là nhóm của chính network (Meta: chỉ số vs nền cùng tuần; TikTok, Google: nhãn trong cùng campaign); ba định nghĩa khác nhau nên không gộp để so.

- **Cùng cảnh quay, kết quả khác nhau.** Ba trong bốn bộ cảnh quay dùng nhiều nơi mang nhãn khác nhau giữa các nơi chạy: `CZ2` cao hơn nền (1,63 [1,47–1,80]), `Thỏ xem phim` ngang nền (1,07 [0,999–1,154]) và `tt1` cao hơn campaign (×1,33, Chắc); `Chó sofa` cao hơn nền (1,61 [1,43–1,82]) còn `gg1` ngang nhóm; `Brush` ngang nền (1,21 [0,83–1,70]; 32 install) còn `tt3` cao hơn campaign (×1,37, Chắc); `gg5` và `tt7` cùng ngang nhóm. Nhãn mang nghĩa theo từng network nên chỉ cặp `CZ2` và `Thỏ xem phim` (cùng Meta US) so được trực tiếp. Kết quả đổi theo tên ad, campaign và thời điểm chạy, không chỉ theo cảnh quay.
- **Định dạng ít đổi nhưng không phải một dạng.** Nhãn máy gắn ban đầu: 25/26 "tay cầm bút trên iPad". Xem lại khung hình: 20/26 là cảnh tay + iPad; còn lại là hướng dẫn từng bước kiểu trước/sau (`Cat 2`, 46 giây, mở bằng câu hỏi, **cao hơn nền**), vấn đề → giải pháp có thoại (`Brush` = `tt3`), montage lối sống (`Artist Sound`, `gg2`), timelapse hoạt hình không tay (`tt2`). 14/26 video (khoảng 10 cảnh quay) cùng họ cảnh mở bàn làm việc ánh hồng (ba biến thể: túi hoặc hộp bút chạm icon Artasy, menu Focus "Me time"); họ cảnh mở này có cả ở video cao hơn nhóm lẫn ngang hoặc thấp hơn nên không phân biệt kết quả. Cấu trúc "trang trống → tô xong" có ở khoảng 18–23/26 video (tuỳ đếm theo nhãn hay theo khung hình), cả nhóm cao hơn lẫn ngang hoặc thấp hơn nên cũng không phân biệt.
- **Người, lời thoại, âm thanh.** Gần như không có mặt người: `Cat 2` và `Brush` có người quay lưng thấy thân; mặt một người thật chỉ ở đoạn cuối `tt5` (khoảng 1 giây). Lời thoại: 3/26 video (`gg4`; `Brush` và `tt3` là một cảnh quay); 15/26 chỉ nhạc. Nhãn âm thanh suy từ transcript và phổ âm, chưa nghe trực tiếp.
- **Cái khác nhau nằm ở hình và chủ đề, mỗi trường hợp một mẫu:** cao hơn nhóm gồm cảnh đời thường tô từ trống đến phát sáng (`Chó sofa`, `CZ2`), cảnh Giáng sinh (`CMM2`), demo tính năng mở bằng câu hỏi (`Cat 2`), rạp phim tô một tông đỏ (`tt1`), timelapse hoạt hình (`tt2`) và demo một chạm "polka dots" (`tt3`). Không mẫu hình nào lặp đủ nhiều để gọi là quy luật.
- **Giữ chân đầu video không phân biệt được nhóm (mục 3.1).** Video giữ chân cao nhất ở Meta (`Artist Sound`, 54% ở giây 3) có install thấp nhất và có cảnh mở khác hẳn các video còn lại; 4 video cao hơn nền còn 30–36% ở giây 3.
- **Dấu hiệu thương hiệu và an toàn (theo 7–10 khung đã lưu mỗi video):**
  - Icon app vẽ bên thứ ba (nhận diện giống Procreate) trong 5 giây đầu: 8 video xác nhận bằng khung hình (4 cảnh quay), `CMM2` một phần (nhãn bị cắt), `gg6` chưa kiểm được; ở 19/26 video khung 0–3 giây không đủ nên chưa loại trừ hẳn icon ở các video còn lại. KB của AA xếp Procreate là app thay thế gián tiếp nên gần tinh thần luật "không nêu tên đối thủ" (`brand-voice.md`); không có điều khoản AA cấm logo bên thứ ba. **Khuyến nghị:** bỏ icon khỏi 5 giây đầu (che hoặc dọn màn hình chính chỉ còn Artasy).
  - Bao thuốc lá "Marlboro" trong hình nền iPad ở 0–2,2 giây: 2 video (`Romanticize resting`, `tt5`). Chưa có điều khoản AA về thuốc lá và KB chưa ghi chính sách quảng cáo nền tảng về thuốc lá; vì là logo thương hiệu thuốc lá nằm trong hook trả tiền nên **khuyến nghị loại hẳn**, không bật lại hai clip này.
  - Nhân vật bé gái minh hoạ trong tranh tô (không phải người thật): 3 video (`gg5` và `tt7` là một cảnh quay bé bán diêm; `gg6`), vùng "nhắm hoặc nhắc người dưới 18" của AA; `tt4` có nhân vật hoạt hình dạng tiên (chưa rõ tuổi nhân vật); mặt người thật ở `tt5` không xác định được tuổi.
  - Nhãn thương mại khác: mã giảm giá mang tên người đại diện (`NAOMII30Y`: `Slay girl`, `Croissant`), logo túi COACH (`gg2`), minh hoạ nhân vật người lớn kiểu glam (`Slay girl`), end card "Install Now" (`CMM2`, `CMS1`), hình tô giống nhân vật có bản quyền của bên thứ ba (mèo trắng nơ hồng kiểu Hello Kitty ở `gg4`).
  - Tôn giáo, LGBTQ+, hôn nhân: 0/26; Giáng sinh (`CMM2`, `CMS1`) chỉ thấy biểu tượng thế tục (cây thông, bông tuyết, quà), việc Giáng sinh có tính là tôn giáo hay không do người phụ trách thương hiệu quyết. Chưa kiểm luật dải cầu vồng 7 màu (22/10/2026) trên 26 video; campaign `_Christmas` mới tạo ngày 10/11.
  - Lời hứa trị liệu trong video: 0/26 (chữ phủ chỉ ở mức thư giãn, như "totally relaxed now"); lời hứa trị liệu và giấc ngủ/stress nằm ở asset chữ của Google (mục 3.3).

**Nên làm gì (đề xuất thử, không kết luận; chỉ trong campaign của nhóm được đổi creative — Phụ lục H):** vì kết quả đổi theo nơi chạy chứ không chỉ theo cảnh quay, đánh giá từng cảnh quay trong từng campaign và không gộp các tên ad dùng chung cảnh quay; thêm định dạng ít có trong mẫu (người lớn có giấy phép xuất hiện, lời thoại ngắn giọng ngang hàng) và chữ phủ kể cảm giác cho cấu trúc "trang trống → tô xong" đã có; bỏ icon app thứ ba, bao thuốc lá và mã giảm giá tên người khỏi cảnh mở của video mới.

### 3.7 Chất lượng user — chỉ phần có nguồn

Chưa đo được chất lượng user theo creative: Singular chỉ có AA từ 13/10, chiều creative bị chặn quyền, nguồn Facebook báo lỗi đăng nhập ngày 15–16/10 (`source-registry.md` §Singular; `creative_eval_AA_singular_quality_proxy_*.csv`). Phần có nguồn là proxy cấp campaign, đơn vị USD, tính trên install đủ chín 7 ngày (≤ 02/11), chỉ gồm dòng có ≥ 30 install đủ chín (khoảng dữ liệu khác nhau theo dòng; bảng ở Phụ lục F.3). Đọc: doanh thu 7 ngày ÷ install chỉ khác 0 ở ba dòng (AppLovin 2,84 và 1,29 USD; Facebook `anhdm_22/9` 1,13 USD, n = 61 install đủ chín; hai dòng Facebook còn lại làm tròn về 0,00). Giá trị 0 ở dòng Facebook là doanh thu không được gán cho install (suy diễn T4: nguồn Facebook/TikTok iOS không kèm doanh thu theo user), chưa phải bằng chứng user không chi tiền. Hai nguồn đo bằng hai cách nên **không so giữa nguồn và không dùng làm căn cứ chọn/loại creative**. **Nên làm gì:** muốn chất lượng theo creative thì gắn mã creative vào link/UTM từng ad hoặc xin quyền chiều creative ở Singular và nối lại Facebook — việc riêng, ngoài phạm vi báo cáo này.

## 4. Note

**Phương pháp (mỗi dòng một quy ước, áp cho cả báo cáo và dashboard):**

| # | Quy ước | Chi tiết |
|---|---|---|
| 1 | Đơn vị creative | Meta = tên ad × thị trường (một tên có thể gồm nhiều video — cột `n_videos`; nhiều tên có thể dùng chung một cảnh quay, mục 3.6); TikTok = video hoặc Spark post (bài đăng gốc được đẩy quảng cáo) trong MỘT campaign; Google = nhóm quảng cáo (chủ đề) và asset trong cùng campaign; AppLovin = creative set trong cùng campaign |
| 2 | Chỉ số | IPM = install ÷ impression × 1.000 (chỉ số dẫn cho creative install); CPI = CPM ÷ IPM; CTR chỉ để chẩn đoán. Hook: Meta = lượt xem ≥ 3 giây ÷ lượt phát (Meta không có mốc 2 giây), TikTok = hook 2 giây thật. Google chỉ có `first_open` nên dùng `first_open`/1.000 impression và ₫/`first_open`, không gọi là IPM, CPI |
| 3 | Nhãn độ tin | So từng creative với phần còn lại của nhóm bằng khoảng tin cậy Wilson 95% và kiểm định Fisher hai phía. *Chắc*: đủ cỡ mẫu (đủ 80% khả năng phát hiện chênh gấp đôi), p < 0,01 và hai khoảng không chồng. *Gợi ý*: p < 0,05. *≈ Chưa tách khỏi nhóm*: đủ mẫu nhưng p ≥ 0,05. *Chưa đủ mẫu*; *Mẫu quá nhỏ* (< 100 impression). Chưa hiệu chỉnh cho nhiều phép so sánh nên kết quả sát ngưỡng chỉ là gợi ý |
| 4 | Chỉ số vs nền cùng tuần (Meta) | Install thực ÷ install kỳ vọng nếu creative làm như phần còn lại của cùng thị trường trong cùng tuần ("nền"); khoảng tin cậy Poisson (Byar) 95%; chỉ tính tuần mà phần còn lại có ≥ 1.000 impression. Khoảng tin cậy chưa hiệu chỉnh nhiều phép so (17 phép ở Meta US). Lượt kiểm V1 tính lại độc lập cho toàn bộ 109 tên ad US: khớp tới 1e-16 |
| 5 | Winner / Loser, vật chất | Winner = top 20% IPM trong nhóm vật chất; Loser = bottom 20% IPM, chi ≥ 1.000.000 ₫ và chạy > 7 ngày; vật chất = chi ≥ 1.000.000 ₫ hoặc ≥ 5% chi thị trường; dưới cổng ghi **[immaterial]** và không kết luận. Tier này lẫn biến động theo mùa nên chỉ được coi là xác nhận khi chỉ số vs nền cũng tách khỏi 1,0 |
| 6 | Cửa sổ và múi giờ | Verdict tới 07/11 (bỏ 08–10/11 vì install ghi nhận trễ); AppLovin và Singular theo UTC; AppLovin quy ₫ bằng 25.769,77 ₫/USD (trung bình 28 ngày 14/10–10/11, nguồn `scripts/fx_rate.py`) |
| 7 | Nội dung | 26 video xem thật (12 Meta, 8 TikTok, 6 Google; 21 cảnh quay riêng), chọn phân tầng: creative cao hơn nền, thấp hơn/không tách khỏi nền và chi lớn nhất; mỗi hồ sơ gắn bộ nhãn cố định và 7–10 khung hình lưu ở `creative_frames_AA_2026-01-01_2026-11-10/`. "Giây thấy app" = giây đầu thấy giao diện tô hoặc thư viện (bỏ khung chớp < 0,2 giây, không tính icon hay màn khởi động) |

**Bản đồ năng lực (chạy được / chặn vì / chưa thử vì):**

| Hạng mục | Trạng thái | Lý do / địa chỉ |
|---|---|---|
| IPM, CPI, nhãn độ tin cấp creative Meta, TikTok (trong campaign), Google (chủ đề, asset trong campaign), AppLovin (creative set) | Chạy được | 54 bảng `creative_eval_AA_*` |
| Chỉ số vs nền cùng tuần, nhịp ra creative, độ tập trung (Meta) | Chạy được | `meta_creative_lifetime`, `meta_concentration_monthly` |
| Mỏi creative tách khỏi đổi cơ cấu placement | Chạy một phần | placement chỉ có ở cấp campaign (`meta_placement_mix_campaign_week`); cấp creative không có chiều placement |
| Nội dung video (khung hình, chữ, lời thoại) | Chạy được | 26 video tải được (21 cảnh quay riêng); nhãn âm thanh suy từ transcript và phổ âm, chưa nghe trực tiếp |
| Chất lượng user theo creative | Chặn | Singular chỉ có AA từ 13/10, Facebook báo lỗi đăng nhập, chiều creative bị chặn quyền (`singular_quality_proxy` chỉ ở cấp campaign) |
| Install cấp ad TikTok đầy đủ | Chặn | phần install còn lại chỉ có ở cấp campaign (`tiktok_reconcile_campaign`) |
| Install theo asset Google, AppLovin | Chặn | file asset không có cột install; chi asset là số phân bổ |
| So cùng kỳ năm trước TikTok, Google, AppLovin | Chặn | TikTok Q4/2025 ghi 0 conversion; Google đổi toàn bộ creative; AppLovin chỉ từ 14/10/2026 |
| Chạy thử A/B để tách nguyên nhân | Chưa thử | ngoài phạm vi báo cáo (chỉ đề xuất) |

**Kết quả bốn lượt kiểm độc lập trên bản nháp đầu và phần đã sửa** (mỗi lượt do một agent riêng, không dùng The Evil):

| Lượt kiểm | Phạm vi | Kết quả | Đã sửa trong bản này |
|---|---|---|---|
| V1 — tính lại số | ≈ 2.100 số từ CSV và Raw Data: chỉ số vs nền 109 tên ad US, Phụ lục A–D, T1, YoY, Spearman, ngưỡng 90%/130% | Không sai số nào làm đổi kết luận; 17/4/13/0 khớp từng tên. 4 lệch thật: cờ F15 ghi 7,8% / 42% (đúng 7,3% / 40,0%); 3 dòng T1 cấp nhóm quảng cáo hiện số cấp campaign; đếm "số creative có chi" theo hai đơn vị; "30 đơn vị" ở R9 (đúng 32) | Sửa cả 4; thêm ghi cửa sổ cho từng tỉ lệ (23,5%, 36,5%), p hoán vị giây 6 = 0,08, "lỗi render" → lỗi hiển thị hoặc chạy, CPI "—" khi chi = 0, cột khoảng dữ liệu của Singular, 56,5% thay cho ≈ 57% |
| V2 — luật và 8 cổng | 62 nhận định, `report_lint` | Lint 0 FAIL, 0 WARN. Lỗi cao: header khai trước kết quả kiểm; AppLovin có chuỗi CPI ngày nhưng báo cáo ghi chưa tính được (07/11 đạt ngưỡng tăng); phần install chỉ có ở cấp campaign bị đặt thành cột và dòng riêng, trái luật Install = số tổng. Lỗi vừa: `Chó sofa` bị gọi [immaterial]; tổng 377,4 gồm TikTok không phải install; thân báo cáo 340 dòng; thiếu quét dị thường 2025 | Đã sửa: chuỗi CPI ngày và điều kiện tăng ở mục 1, 3.4, R15; bỏ cột và dòng riêng cho phần install ngoài số tổng; tổng install 347,1; Chốt ≤ 25 từ/dòng; chuyển bảng T1, TikTok, giữ chân xuống phụ lục; chạy `anomaly_scan` 2025 (mục 2.2) |
| V3 — khung hình | 22 nhận định nội dung, xem ảnh và tính lại từ CSV | Đúng 5; sai 3 (đếm 26 video như độc lập; "1/26 có lời thoại"; "2/26 bé gái, không người dưới 18"); đúng một phần 10; 1 gói không kiểm được bằng ảnh (âm thanh, icon quá nhỏ) | Đã sửa: 26 video = 21 cảnh quay (tái lập bằng so khung hình); lời thoại 3/26; bé gái 3/26; Procreate 8 + 1 + 1; đã viết lại H1, H2 và mục 3.6 |
| BA — thương hiệu (compliance gate) | 22 nhận định ở Phụ lục H, mục 3.6, mục 1 và Phụ lục G | Không có mục chặn cứng; điểm tuân thủ ước lượng 70/100 trên bản nháp. Cần sửa: H4 coi chữ trị liệu là quyết định thay vì ràng buộc cứng và bỏ sót lời hứa giấc ngủ/stress; H1(b) thiếu rào dưới 18; H1(c) và biến thể `Cat 2` trái giọng không thành tích/before-after; Spark mới thiếu cổng duyệt | Đã sửa H1–H4, mục 3.6, R4, R9, R16 |

Phần số đã đổi sau các lượt kiểm được tính lại độc lập bằng script ở bước ghi: 252 phép kiểm (tổng chi, đếm Meta và TikTok, chuỗi CPI AppLovin, đếm Google và nội dung, các ô còn lại, tỷ giá, chuỗi số trong báo cáo): 252 khớp, 0 lệch. Bản sửa chưa chạy lại đủ bốn lượt kiểm.

**Ghi chú khác:**
- Sổ Business Metrics: `weekly-metric-replication.md` định nghĩa `User Ads` ≈ tổng install kênh tự báo (lệch ≈ 5%). T10/2026, US iOS: `User Ads` = 1.247 (kiểm lại đúng) trong khi install tự báo là Meta US iOS 900, TikTok 1.247, AppLovin 255 (TikTok và AppLovin chưa tách riêng US iOS). Báo cáo này không dùng sổ đó để đối chiếu và không cộng install giữa network; số `User Ads` trùng số install TikTok T10 chưa rõ do ngẫu nhiên hay do cách gán nguồn. Thiếu để giải thích: định nghĩa nguồn của trường `User Ads` ở file Business Metrics theo tháng (nguồn Business Metrics đã đổi sang xuất theo tháng từ T6/2026).
- Mốc Meta ở mục 1: CPI gộp 14 ngày (25/10–07/11) của camp thị trường US không do Claude lên = 47.949 ₫ (n = 393); nếu chỉ tính camp có token `US_AA` trong tên thì 47.223 ₫ (n = 303), không đổi quyết định nào.
- Chi ASA quy đổi: 12.183 USD (tới 25/10) = 314 triệu ₫ ở 25.769,77 ₫/USD (14/10–10/11) hoặc 319 triệu ₫ ở 26.188 ₫/USD (trung bình 01/01–25/10); tỷ trọng ≈ 45% trong cả hai cách.
- Dashboard (Artifact riêng tư, số đóng băng theo ngày 10/11, chưa chia sẻ): https://claude.ai/artifact/3TsnwDBdTBEtLRXXzqvWsX

**Quan hệ với 5 báo cáo creative trước (13/09, 14/09, 23/10, 26/10, 06/11) và hai báo cáo bối cảnh (12/10, 02/11):** bản này đổi thước đo từ CTR sang IPM/CPI, đo cả kỳ 01/01–10/11, thêm Google UAC và loại dòng trùng trong file chi tiêu Meta. Hệ quả khi đọc số Meta từ file chi tiêu thô: chi Meta tháng 09 cao hơn thật 14,7% (23,59 so 20,57 triệu ₫) và tháng 10 cao hơn 13,9% (51,68 so 45,35 triệu ₫; 1.389 so 1.253 install); cửa sổ 17–23/10 của báo cáo 26/10 không bị ảnh hưởng (0 dòng trùng). Chưa đối chiếu được báo cáo cũ nào đã dùng phần trùng: báo cáo 02/11 ghi Meta 40,40 triệu ₫ cho 04–31/10, một cửa sổ khác tháng dương lịch. Bản này không sửa báo cáo cũ; dựng lại file chi tiêu là việc riêng (Phụ lục F, F01).

---

## Phụ lục

### A. Meta

**A.1 Creative US vật chất hoặc đang chạy** (đủ cột; nhóm [immaterial] không kết luận):

| Creative (tên ad) | Chi (₫) | Install | IPM [95%] | CPI (₫) | Chỉ số vs nền cùng tuần [95%] | Nhãn (so cả nhóm US) | Tier | Chạy | Đang chạy |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| `Thỏ xem phim` (5 video) | 29.380.379 | 752 | 4,80 [4,47–5,15] | 39.070 | 1,07 [0,999–1,154] | Chắc: thấp hơn nhóm | Learner/Trung bình | 22/09–07/11 | có |
| `Chó sofa` (7 video) | 23.133.356 | 731 | 6,81 [6,34–7,32] | 31.646 | 1,61 [1,43–1,82] | Chắc: cao hơn nhóm | Winner | 19/05–07/11 | có |
| `CZ2` (3 video) | 12.154.045 | 592 | 8,50 [7,85–9,21] | 20.530 | 1,63 [1,47–1,80] | Chắc: cao hơn nhóm | Winner | 09/02–03/04 |  |
| `Romanticize resting` | 6.342.458 | 117 | 3,11 [2,59–3,72] | 54.209 | 1,08 [0,90–1,30] | Chắc: thấp hơn nhóm | Learner/Trung bình | 08/09–12/09 |  |
| `Multi test` (4 video) | 5.360.906 | 132 | 5,77 [4,87–6,84] | 40.613 | 1,77 [1,18–2,56] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 06/05–19/05 |  |
| `Pink house` (4 video) | 3.926.211 | 166 | 7,00 [6,02–8,15] | 23.652 | 1,16 [0,99–1,35] | Chắc: cao hơn nhóm | Winner † | 16/01–09/02 |  |
| `Gấu đỏ` (2 video) | 3.571.631 | 87 | 4,96 [4,02–6,11] | 41.053 | 1,43 [0,76–2,45] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 10/04–29/04 |  |
| `Slay girl` (3 video) | 3.030.694 | 34 | 2,76 [1,97–3,85] | 89.138 | 1,04 [0,71–1,46] | Chắc: thấp hơn nhóm | Loser † | 10/08–02/10 |  |
| `Cối xay gió + ếch` | 2.982.771 | 77 | 5,22 [4,18–6,52] | 38.737 | 1,06 [0,84–1,33] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 28/09–07/10 |  |
| `Ipad` (2 video) | 2.501.132 | 113 | 7,34 [6,11–8,81] | 22.134 | 0,99 [0,82–1,19] | Chắc: cao hơn nhóm | Winner † | 03/01–16/01 |  |
| `CMS1` (2 video) | 2.410.459 | 107 | 6,20 [5,14–7,49] | 22.528 | 0,90 [0,74–1,08] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 01/01–08/01 |  |
| `Create more than consume` | 2.207.497 | 37 | 3,28 [2,38–4,51] | 59.662 | 1,10 [0,78–1,52] | Chắc: thấp hơn nhóm | Learner/Trung bình | 08/09–11/09 |  |
| `Thỏ gấu_Brush` | 2.125.481 | 49 | 4,02 [3,04–5,31] | 43.377 | 1,20 [0,89–1,58] | Gợi ý: thấp hơn nhóm | Learner/Trung bình | 26/10–07/11 |  |
| `Artist Sound` (2 video) | 1.863.530 | 13 | 2,06 [1,20–3,52] | 143.348 | 0,78 [0,41–1,33] | Chắc: thấp hơn nhóm | Loser † | 10/08–25/08 |  |
| `Brush` (2 video) | 1.685.582 | 32 | 3,95 [2,80–5,57] | 52.674 | 1,21 [0,83–1,70] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 19/10–07/11 | có |
| `Gấu thỏ` | 1.590.314 | 34 | 4,43 [3,18–6,19] | 46.774 | 1,18 [0,81–1,64] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 26/10–01/11 |  |
| `CMM2` (2 video) | 1.564.996 | 76 | 8,20 [6,55–10,25] | 20.592 | 1,30 [1,02–1,63] | Chắc: cao hơn nhóm | Winner | 01/01–08/01 |  |
| `Christmas tree` (5 video) | 1.407.366 | 42 | 5,62 [4,16–7,59] | 33.509 | 0,86 [0,62–1,16] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 16/01–05/02 |  |
| `Cat 2` (2 video) | 1.349.017 | 40 | 6,47 [4,75–8,79] | 33.725 | 1,59 [1,13–2,16] | ≈ Chưa tách khỏi nhóm | Winner | 16/10–07/11 | có |
| `Healthy hobby` | 1.219.991 | 15 | 2,19 [1,33–3,61] | 81.333 | 0,70 [0,39–1,15] | Chắc: thấp hơn nhóm | Learner/Trung bình | 08/09–11/09 |  |
| `Nấm 2` (2 video) | 1.195.013 | 27 | 5,07 [3,48–7,36] | 44.260 | 0,92 [0,61–1,34] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 04/06–05/08 |  |
| `Croissant` (2 video) | 1.169.220 | 34 | 6,03 [4,32–8,41] | 34.389 | 1,27 [0,88–1,77] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 28/09–07/11 |  |
| `Gấu tím` (2 video) | 1.129.259 | 19 | 3,76 [2,41–5,87] | 59.435 | 0,76 [0,45–1,18] | ≈ Chưa tách khỏi nhóm | Learner/Trung bình | 03/04–12/04 |  |
| `CZ3` (3 video) | 1.043.995 | 25 | 5,78 [3,92–8,53] | 41.760 | 0,86 [0,56–1,27] | Chưa đủ mẫu | Learner/Trung bình | 09/02–01/04 |  |
| `Sound` (4 video) | 1.018.720 | 10 | 2,95 [1,60–5,42] | 101.872 | 0,84 [0,40–1,54] | Chưa đủ mẫu | Learner/Trung bình | 05/08–10/08 |  |
| `Voice` (2 video) | 1.002.379 | 10 | 2,80 [1,52–5,15] | 100.238 | 0,77 [0,37–1,42] | Gợi ý: thấp hơn nhóm | Learner/Trung bình | 05/08–10/08 |  |
| `Chó 2` (3 video) | 904.903 | 21 | 4,70 [3,08–7,18] | 43.091 | 1,17 [0,73–1,79] | ≈ Chưa tách khỏi nhóm | [immaterial] | 02/10–07/11 | có |
| `Color peek` (4 video) | 726.108 | 10 | 3,37 [1,83–6,19] | 72.611 | 0,84 [0,40–1,54] | Chưa đủ mẫu | [immaterial] | 22/10–07/11 | có |
| `Mèo đêm` (2 video) | 710.949 | 16 | 5,43 [3,35–8,81] | 44.434 | 1,14 [0,65–1,85] | Chưa đủ mẫu | [immaterial] | 02/10–07/11 | có |
| `Dots pattern` | 495.208 | 12 | 6,50 [3,72–11,33] | 41.267 | 1,86 [0,96–3,24] | Chưa đủ mẫu | [immaterial] | 28/10–07/11 | có |
| `Thỏ ngủ` (5 video) | 343.372 | 2 | 1,25 [0,34–4,54] | 171.686 | 0,22 [0,02–0,79] | Gợi ý: thấp hơn nhóm | [immaterial] | 22/09–07/11 | có |
| `Naomi's Collection` (2 video) | 286.828 | 2 | 1,68 [0,46–6,09] | 143.414 | 0,32 [0,04–1,15] | Chưa đủ mẫu | [immaterial] | 02/10–07/11 | có |
| `2910_christmas-living-room` | 64.866 | 1 | 3,32 [0,59–18,58] | 64.866 | 1,02 [0,01–5,66] | Chưa đủ mẫu | [immaterial] | 02/11–07/11 | có |
| `Gấu xanh` (2 video) | 61.943 | 0 | 0,00 [0,00–12,90] | — | 0,00 [0,00–2,27] | Chưa đủ mẫu | [immaterial] | 24/09–07/11 | có |
| `Forest escape ASMR` | 60.927 | 0 | 0,00 [0,00–18,94] | — | 0,00 [0,00–5,11] | Chưa đủ mẫu | [immaterial] | 28/10–07/11 | có |
| `2910_santa-christmas-fireplac…` | 57.696 | 2 | 10,05 [2,76–35,90] | 28.848 | 3,10 [0,35–11,19] | Chưa đủ mẫu | [immaterial] | 02/11–07/11 | có |
| `2910_santa-christmas-fireplace` | 40.072 | 1 | 4,88 [0,86–27,11] | 40.072 | 1,50 [0,02–8,32] | Chưa đủ mẫu | [immaterial] | 02/11–07/11 | có |
| `2910_bear-beanbag-laptop` (2 video) | 31.747 | 1 | 6,25 [1,10–34,55] | 31.747 | 1,86 [0,02–10,36] | Chưa đủ mẫu | [immaterial] | 30/10–07/11 | có |
| `New brush & Palette` | 29.352 | 0 | 0,00 [0,00–35,96] | — | 0,00 [0,00–10,47] | Chưa đủ mẫu | [immaterial] | 30/10–07/11 | có |
| `Pink house 2` (2 video) | 26.743 | 1 | 7,25 [1,28–39,90] | 26.743 | 1,37 [0,02–7,62] | Chưa đủ mẫu | [immaterial] | 24/09–05/11 | có |
| `5 brushes` | 15.045 | 0 | 0,00 [0,00–87,62] | — | 0,00 [0,00–25,95] | Mẫu quá nhỏ | [immaterial] | 28/10–07/11 | có |
| `Winter Camping` | 4.982 | 0 | 0,00 [0,00–137,98] | — | 0,00 [0,00–40,24] | Mẫu quá nhỏ | [immaterial] | 26/10–05/11 | có |

† Tier theo IPM toàn kỳ nhưng khoảng tin cậy của chỉ số theo-tuần chứa 1,0 → chưa được xác nhận khi khử biến động theo mùa. Cột "Chỉ số vs nền cùng tuần" = install thực ÷ install kỳ vọng nếu creative làm như phần còn lại cùng tuần cùng thị trường (1,0 = ngang nền).

**A.2 Giữ chân 12 video đại diện** (đường cong live; chọn phân tầng, không ngẫu nhiên; `CZ2` và `Thỏ xem phim` là cùng một cảnh quay):

| Creative (video đại diện) | Vai trò chọn | Chỉ số vs nền cùng tuần [95%] | IPM | Còn ở giây 1 | giây 2 | giây 3 | giây 6 | giây 15 | Chi ad đại diện (triệu ₫, mọi thị trường) | Chi tên ad ở US (triệu ₫) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Multi test | chọn vì khoảng > 1,0 nhưng chưa đủ mẫu (28 install có nền) | 1,77 [1,18–2,56] | 5,77 | 66% | 37% | 27% | 14% | 5% | 5,35 | 5,36 |
| CZ2 | cao hơn nền | 1,63 [1,47–1,80] | 8,50 | 77% | 39% | 30% | 18% | 8% | 10,86 | 12,15 |
| Chó sofa | cao hơn nền | 1,61 [1,43–1,82] | 6,81 | 72% | 42% | 34% | 19% | 8% | 20,02 | 23,13 |
| Cat 2 | cao hơn nền | 1,59 [1,13–2,16] | 6,47 | 75% | 44% | 35% | 21% | 10% | 0,34 | 1,35 |
| CMM2 | cao hơn nền | 1,30 [1,02–1,63] | 8,20 | 70% | 45% | 36% | 19% | 6% | 1,56 | 1,56 |
| Croissant | đang chạy | 1,27 [0,88–1,77] | 6,03 | 78% | 44% | 34% | 20% | 10% | 1,14 | 1,17 |
| Brush | đang chạy | 1,21 [0,83–1,70] | 3,95 | 79% | 45% | 35% | 21% | 10% | 2,12 | 1,69 |
| Romanticize resting | chi lớn nhất | 1,08 [0,90–1,30] | 3,11 | 77% | 36% | 25% | 10% | 0% | 6,34 | 6,34 |
| Thỏ xem phim | chi lớn nhất | 1,07 [0,999–1,154] | 4,80 | 70% | 36% | 28% | 16% | 8% | 27,71 | 29,38 |
| Slay girl | thấp/ngang nền | 1,04 [0,71–1,46] | 2,76 | 74% | 46% | 34% | 23% | 12% | 2,39 | 3,03 |
| CMS1 | thấp/ngang nền | 0,90 [0,74–1,08] | 6,20 | 76% | 44% | 36% | 21% | 7% | 2,41 | 2,41 |
| Artist Sound | thấp/ngang nền | 0,78 [0,41–1,33] | 2,06 | 88% | 68% | 54% | 39% | 19% | 1,86 | 1,86 |

**A.3 Chi theo tháng và độ tập trung (tất cả thị trường)**

| Tháng | Nhóm | Chi (triệu ₫) | Impression | Install | CPM (₫) | IPM | CPI (₫) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2026-01 | install | 15,5 | 105.830 | 662 | 146.593 | 6,3 | 23.435 |
| 2026-02 | install | 6,6 | 36.267 | 248 | 183.076 | 6,8 | 26.773 |
| 2026-03 | install | 10,8 | 58.499 | 468 | 183.773 | 8,0 | 22.971 |
| 2026-04 | install | 6,6 | 32.112 | 148 | 205.538 | 4,6 | 44.596 |
| 2026-05 | install | 11,8 | 152.963 | 428 | 77.297 | 2,8 | 27.625 |
| 2026-06 | install | 8,9 | 40.147 | 270 | 222.010 | 6,7 | 33.011 |
| 2026-07 | install | 9,3 | 43.372 | 281 | 213.300 | 6,5 | 32.923 |
| 2026-08 | install | 7,9 | 30.021 | 94 | 264.338 | 3,1 | 84.422 |
| 2026-09 | install | 20,6 | 133.807 | 539 | 153.697 | 4,0 | 38.155 |
| 2026-10 | install | 45,4 | 324.522 | 1.253 | 139.756 | 3,9 | 36.196 |
| 2026-11 | install | 18,8 | 98.709 | 308 | 190.645 | 3,1 | 61.099 |

| Tháng | Số creative có chi (tên ad × thị trường) | Creative mới (tên ad × thị trường) | Chi vào creative mới | Top 1 chiếm | Top 1 | Top 3 chiếm |
|---|---:|---:|---:|---:|---|---:|
| 2026-01 | 39 | 39 | 100% | 17% | Pink house | 49% |
| 2026-02 | 13 | 3 | 59% | 55% | CZ2 | 79% |
| 2026-03 | 8 | 5 | 17% | 74% | CZ2 | 91% |
| 2026-04 | 12 | 7 | 85% | 54% | Gấu đỏ | 79% |
| 2026-05 | 10 | 10 | 100% | 45% | Multi test | 77% |
| 2026-06 | 7 | 2 | 18% | 79% | Chó sofa | 98% |
| 2026-07 | 3 | 0 | 0% | 99% | Chó sofa | 100% |
| 2026-08 | 10 | 7 | 85% | 30% | Slay girl | 68% |
| 2026-09 | 33 | 30 | 95% | 31% | Romanticize resting | 52% |
| 2026-10 | 91 | 66 | 22% | 50% | Thỏ xem phim | 61% |
| 2026-11 | 39 | 7 | 14% | 36% | Thỏ xem phim | 64% |

**A.4 IPM theo tuần của ba creative chi lớn (US) so với phần còn lại cùng tuần**

`Thỏ xem phim`:

| Tuần bắt đầu | Chi (triệu ₫) | Install | IPM | IPM phần còn lại cùng tuần | Chỉ số tuần | Cờ đổi cơ cấu placement của campaign | Campaign chính |
|---|---:|---:|---:|---:|---:|---|---|
| 21/09 (tuần) | 1,19 | 51 | 7,58 | 5,35 | 1,42 | không | US_AA_ios_anhdm_22/9 |
| 28/09 (tuần) | 4,18 | 110 | 5,03 | 4,26 | 1,18 | không | US_AA_ios_anhdm_22/9 |
| 05/10 (tuần) | 5,04 | 157 | 6,19 | 5,06 | 1,22 | không | US_AA_ios_anhdm_22/9 |
| 12/10 (tuần) | 5,12 | 116 | 4,39 | 5,89 | 0,75 | không | US_AA_ios_anhdm_22/9 |
| 19/10 (tuần) | 5,95 | 153 | 5,02 | 4,07 | 1,23 | không | US_AA_ios_anhdm_22/9 |
| 26/10 (tuần) | 4,18 | 92 | 3,99 | 3,77 | 1,06 | không | US_AA_ios_anhdm_22/9 |
| 02/11 (tuần) | 3,72 | 73 | 3,19 | 3,32 | 0,96 | không | US_AA_ios_anhdm_22/9 |

`CZ2`:

| Tuần bắt đầu | Chi (triệu ₫) | Install | IPM | IPM phần còn lại cùng tuần | Chỉ số tuần | Cờ đổi cơ cấu placement của campaign | Campaign chính |
|---|---:|---:|---:|---:|---:|---|---|
| 09/02 (tuần) | 1,09 | 38 | 6,42 | 8,18 | 0,78 | không | US_AA_ios_hienbt_9/2 |
| 16/02 (tuần) | 1,38 | 73 | 8,88 | — (không có nền) | — | không | US_AA_ios_hienbt_9/2 |
| 23/02 (tuần) | 1,40 | 63 | 7,87 | — (không có nền) | — | không | US_AA_ios_hienbt_9/2 |
| 02/03 (tuần) | 1,59 | 91 | 9,41 | — (không có nền) | — | không | US_AA_ios_hienbt_9/2 |
| 09/03 (tuần) | 3,63 | 192 | 9,42 | 4,45 | 2,12 | không | US_AA_ios_hienbt_9/2 |
| 16/03 (tuần) | 0,96 | 53 | 9,32 | 3,93 | 2,37 | không | US_AA_ios_hienbt_9/2 |
| 23/03 (tuần) | 1,17 | 42 | 6,41 | 7,64 | 0,84 | không | US_AA_ios_hienbt_9/2 |
| 30/03 (tuần) | 0,94 | 40 | 7,67 | 2,43 | 3,16 | không | US_AA_ios_hienbt_9/2 |

`Chó sofa`:

| Tuần bắt đầu | Chi (triệu ₫) | Install | IPM | IPM phần còn lại cùng tuần | Chỉ số tuần | Cờ đổi cơ cấu placement của campaign | Campaign chính |
|---|---:|---:|---:|---:|---:|---|---|
| 18/05 (tuần) | 0,94 | 25 | 6,34 | 7,08 | 0,90 | không | US_AA_ios_hienbt_19/5 |
| 25/05 (tuần) | 1,70 | 78 | 9,60 | 1,23 | 7,83 | có | US_AA_ios_hienbt_19/5 |
| 01/06 (tuần) | 1,03 | 31 | 5,84 | 4,54 | 1,29 | không | US_AA_ios_hienbt_19/5 |
| 08/06 (tuần) | 1,31 | 44 | 7,25 | 4,28 | 1,69 | không | US_AA_ios_hienbt_19/5 |
| 15/06 (tuần) | 2,08 | 78 | 8,09 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 22/06 (tuần) | 2,10 | 60 | 7,05 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 29/06 (tuần) | 2,07 | 63 | 7,00 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 06/07 (tuần) | 2,06 | 65 | 7,05 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 13/07 (tuần) | 2,09 | 90 | 9,03 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 20/07 (tuần) | 2,06 | 57 | 5,56 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 27/07 (tuần) | 2,05 | 42 | 4,38 | — (không có nền) | — | không | US_AA_ios_hienbt_19/5 |
| 03/08 (tuần) | 0,55 | 12 | 4,48 | 3,27 | 1,37 | không | US_AA_ios_hienbt_19/5 |
| 21/09 (tuần) | 0,54 | 19 | 6,77 | 6,79 | 1,00 | không | US_AA_ios_anhdm_22/9 |
| 28/09 (tuần) | 0,52 | 9 | 3,61 | 4,62 | 0,78 | không | US_AA_ios_anhdm_22/9 |
| 05/10 (tuần) | 0,77 | 35 | 9,63 | 5,38 | 1,79 | không | US_AA_ios_anhdm_22/9 |
| 12/10 (tuần) | 0,35 | 10 | 6,16 | 4,47 | 1,38 | không | US_AA_ios_anhdm_22/9 |
| 19/10 (tuần) | 0,27 | 7 | 5,71 | 4,75 | 1,20 | không | US_AA_ios_anhdm_22/9 |
| 26/10 (tuần) | 0,13 | 1 | 1,57 | 3,90 | 0,40 | không | US_AA_ios_anhdm_22/9 |
| 02/11 (tuần) | 0,53 | 5 | 1,94 | 3,33 | 0,58 | không | US_AA_ios_claude_5/11 |

**A.5 Bản ghi thay đổi cài đặt (T1) — Meta.** Số 3 ngày trước ↔ sau là số đo, không kết luận nhân quả; dòng cấp nhóm quảng cáo hiện số của chính nhóm quảng cáo đó. Dòng dính cờ "chồng thay đổi" hoặc "n < 10 install" không tách được tác động. Nguồn bản ghi: Graph API `/act_2284374015311688/activities`, đọc 10/11 (1.528 dòng thay đổi gộp ba network ở `t1_changes_unified`); mỗi dòng đại diện cho một cụm thay đổi cùng lúc.

| Ngày (VN) | Thay đổi cài đặt (T1) | Loại tài khoản thực hiện | Nguồn bản ghi | Mức số đo | Chi/ngày 3 ngày trước → sau (₫) | Install trước → sau | CPI trước → sau (₫) | Cờ đọc số |
|---|---|---|---|---|---:|---:|---:|---|
| 11/09 | Campaign · US_AA_anhdm_8/9: Hoạt động → Không hoạt động | người dùng Meta | t1_meta_activities_raw.jsonl dòng 1316 | campaign | 2.651k → 0k | 127 → 3 | 62.621 → 0 | n < 10 install, chồng 10 thay đổi ±3 ngày |
| 24/09 | Ngân sách · US_AA_ios_anhdm_22/9: 200000 VND → 400000 VND | người dùng Meta | t1_meta_activities_raw.jsonl dòng 1334 | campaign | 84k → 457k | 6 → 61 | 42.052 → 22.474 | n < 10 install, chồng 9 thay đổi ±3 ngày |
| 30/09 | Ngân sách · Landscape: 200000 VND → 300000 VND | người dùng Meta | t1_meta_activities_raw.jsonl dòng 1471 | nhóm quảng cáo (Meta) | 70k → 402k | 9 → 26 | 23.273 → 46.339 | chồng 49 thay đổi ±3 ngày |
| 02/10 | Ngân sách · US_AA_ios_anhdm_22/9: 600000 VND → 800000 VND | tài khoản API (hệ thống) | t1_meta_activities_raw.jsonl dòng 1632 | campaign | 444k → 1.140k | 37 → 82 | 35.991 → 41.701 | chồng 16 thay đổi ±3 ngày |
| 05/10 | Nhóm quảng cáo · Fairy: Hoạt động → Không hoạt động | người dùng Meta | t1_meta_activities_raw.jsonl dòng 1781+1780 | nhóm quảng cáo (Meta) | 251k → 0k | 13 → 0 | 57.966 → — | chồng 24 thay đổi ±3 ngày |
| 08/10 | Campaign · US_AA_ios_anhdm_28/9: Hoạt động → Không hoạt động | người dùng Meta | t1_meta_activities_raw.jsonl dòng 1788 | campaign | 676k → 0k | 40 → 0 | 50.668 → — | n < 10 install, chồng 10 thay đổi ±3 ngày |

Số sự kiện nhật ký Meta theo loại, hai cửa sổ cùng kỳ (toàn tài khoản, mọi thị trường):

| Nhật ký thay đổi Meta (T1, bản ghi cài đặt; toàn tài khoản, mọi thị trường) | 01/10–07/11/2025 | 01/10–07/11/2026 |
|---|---:|---:|
| Tổng số sự kiện trong nhật ký | 151 | 1.169 |
| Tạo quảng cáo mới | 10 | 109 |
| Cập nhật creative của quảng cáo | 2 | 22 |
| Cập nhật nhắm mục tiêu nhóm quảng cáo (target_spec) | 6 | 32 |
| Cập nhật nhắm mục tiêu (targets_spec) | 0 | 11 |
| Cập nhật mục tiêu tối ưu nhóm quảng cáo | 6 | 24 |
| Cập nhật chiến lược giá thầu nhóm quảng cáo | 6 | 24 |
| Cập nhật ngân sách nhóm quảng cáo | 5 | 12 |
| Cập nhật ngân sách campaign | 2 | 13 |

### B. TikTok

**B.1 Đơn vật chất trong campaign install** (cấp ad chỉ là một phần install của campaign):

| Campaign | Đơn vị | Chi (₫) | Install cấp ad | IPM cấp ad | IPM ÷ IPM campaign | Nhãn (so cùng campaign) | Hook 2s | Giữ p50 | Trạng thái |
|---|---|---:|---:|---:|---:|---|---:|---:|---|
| US_AA_ios_anhdm_16/9 | quit doomscrolling & start being creati… (Spark) | 15.635.258 | 136 | 2,25 | 1,04 | ≈ Chưa tách khỏi nhóm | 29% | 11,3% | đã tắt |
| US_AA_ios_anhdm_16/9 | create more than consume: day 1 checked… (Spark) | 13.091.509 | 121 | 2,42 | 1,12 | ≈ Chưa tách khỏi nhóm | 19% | 8,2% | đã tắt |
| US_AA_ios_anhdm_16/9 | pov begin your childhood hobby in your … (Spark) | 7.518.998 | 39 | 1,46 | 0,68 | Chắc: thấp hơn nhóm | 25% | 10,0% | đã tắt |
| US_AA_ios_anhdm_28/9 | Give me your feedback—does it look too … (Spark) | 5.084.310 | 179 | 4,87 | 1,33 | Chắc: cao hơn nhóm | 26% | 5,6% | đã tắt |
| US_AA_ios_anhdm_28/9 | Late night coloring with me * My Ipad: … (Spark) | 3.122.300 | 94 | 4,16 | 1,13 | ≈ Chưa tách khỏi nhóm | 28% | 4,5% | đã tắt |
| US_AA_ios_anhdm_28/9 | late night page again ✨ #coloring #colo… (Spark) | 1.196.727 | 34 | 3,67 | 1,00 | ≈ Chưa tách khỏi nhóm | 33% | 4,0% | đã tắt |
| US_AA_ios_anhdm_28/9 | If you’re trying to heal yourself… try … (Spark) | 979.994 | 27 | 4,31 | 1,18 | Chưa đủ mẫu | 33% | 4,9% | đã tắt |
| US_AA_ios_anhdm_28/9 | like omg…so obsessed #coloringbook #art… (Spark) | 894.215 | 17 | 2,74 | 0,75 | Chưa đủ mẫu | 30% | 3,1% | đã tắt |
| US_AA_ios_hienbt_19/5 | Gấu ngủ (Spark) | 3.441.155 | 61 | 1,94 | 1,15 | ≈ Chưa tách khỏi nhóm | 30% | 5,5% | đã tắt |
| US_AA_ios_hienbt_19/5 | Bé bán diêm (Spark) | 2.809.294 | 39 | 1,57 | 0,93 | ≈ Chưa tách khỏi nhóm | 29% | 3,9% | đã tắt |
| US_AA_ios_hienbt_19/5 | Feature artist (Spark) | 597.148 | 18 | 2,47 | 1,46 | Chưa đủ mẫu | 28% | 3,2% | đã tắt |
| US_AA_ios_huonglnq_12/10 | create more than consume: day 1 checked… (Spark) | 1.123.831 | 34 | 4,02 | 1,70 | Gợi ý: cao hơn nhóm | 18% | 5,9% | đã tắt |
| US_AA_ios_huonglnq_12/10 | artasy_video_BLeVTSaR.mp4_Timelapse 2 | 1.090.046 | 25 | 1,83 | 0,77 | ≈ Chưa tách khỏi nhóm | 15% | 2,3% | đã tắt |
| US_AA_ios_huonglnq_12/10 | Give me your feedback—does it look too … (Spark) | 996.062 | 33 | 4,32 | 1,82 | Gợi ý: cao hơn nhóm | 26% | 5,5% | đã tắt |
| US_AA_ios_huonglnq_12/10 | Nail Design but on my ipad        😆 #na… (Spark) | 814.628 | 26 | 3,56 | 1,50 | Gợi ý: cao hơn nhóm | 27% | 3,5% | đã tắt |
| US_AA_ios_huonglnq_12/10 | artasy_video (1)_GiLIJnxX.mp4_Timelapse | 695.359 | 18 | 2,48 | 1,04 | Chưa đủ mẫu | 18% | 3,6% | đã tắt |
| US_AA_ios_huonglnq_12/10 | Late night coloring with me * My Ipad: … (Spark) | 528.785 | 19 | 5,10 | 2,15 | Gợi ý: cao hơn nhóm | 32% | 4,6% | đã tắt |
| US_AA_ios_huonglnq_21/10 | artasy-video-1980110001_aZsp6iqN.mp4_Bl… | 3.232.939 | 65 | 2,85 | 1,40 | Chắc: cao hơn nhóm | 24% | 6,1% | đã tắt |
| US_AA_ios_huonglnq_21/10 | artasy-video-1820150001_Gw25LHiF.mp4_Gấ… | 417.675 | 10 | 1,95 | 0,96 | Chưa đủ mẫu | 13% | 2,1% | đã tắt |
| US_AA_ios_huonglnq_21/10 | artasy_video_BLeVTSaR.mp4_Christmas | 357.418 | 6 | 2,55 | 1,25 | Chưa đủ mẫu | 16% | 2,9% | đã tắt |
| US_AA_ios_huonglnq_21/10 | artasy_video (1)_GiLIJnxX.mp4_Gấu Thỏ | 291.876 | 5 | 2,31 | 1,14 | Chưa đủ mẫu | 16% | 4,2% | đã tắt |
| US_AA_ios_anhdm_15/7 | Bé bán diêm (Spark) | 1.714.764 | 20 | 1,27 | 1,06 | Chưa đủ mẫu | 26% | 3,5% | đã tắt |
| US_AA_ios_anhdm_15/7 | Gấu ngủ (Spark) | 1.541.000 | 13 | 0,98 | 0,82 | Chưa đủ mẫu | 31% | 4,8% | đã tắt |
| US_AA_ios_anhdm_15/7 | Artist SweetKiki (Spark) | 617.257 | 10 | 1,36 | 1,14 | Chưa đủ mẫu | 30% | 2,3% | đã tắt |
| US_AA_ios_anhdm_15/7 | Artist Nấm (Spark) | 426.681 | 9 | 2,28 | 1,91 | Gợi ý: cao hơn nhóm | 30% | 3,1% | đã tắt |
| US_AA_ios_huonglnq_26/10 | Manually tapping 500 polka dots? Stop d… (Spark) | 2.827.245 | 73 | 3,16 | 1,37 | Chắc: cao hơn nhóm | 23% | 6,5% | đang chạy (tên trùng 2 campaign) |
| US_AA_ios_huonglnq_26/10 | Give me your feedback—does it look too … (Spark) | 550.028 | 11 | 2,52 | 1,09 | Chưa đủ mẫu | 27% | 6,3% | đang chạy (tên trùng 2 campaign) |
| US_AA_ios_huonglnq_26/10 | What do you wanna learn next with ARTAS… (Spark) | 260.802 | 2 | 1,30 | 0,56 | Chưa đủ mẫu | 21% | 2,5% | đang chạy (tên trùng 2 campaign) |
| US_AA_anhdm_22/9 | If you’re trying to heal yourself… try … (Spark) | 1.434.173 | 4 | 0,51 | 2,16 | Chưa đủ mẫu | 21% | 6,2% | đã tắt |
| US_AA_anhdm_22/9 | Late night coloring with me * My Ipad: … (Spark) | 1.159.902 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 25% | 5,3% | đã tắt |
| US_AA_anhdm_22/9 | Trust meee, I can’t stop coloring this … (Spark) | 559.060 | 1 | 0,26 | 1,10 | Chưa đủ mẫu | 22% | 7,2% | đã tắt |
| US_AA_anhdm_22/9 | Late night coloring with me 🌙 * My Ipad… (Spark) | 184.008 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 24% | 5,0% | đã tắt |
| CA_AA_anhdm_22/9 | If you’re trying to heal yourself… try … (Spark) | 1.033.436 | 1 | 0,12 | 0,49 | Chưa đủ mẫu | 16% | 4,2% | đã tắt |
| CA_AA_anhdm_22/9 | Late night coloring with me * My Ipad: … (Spark) | 822.667 | 3 | 0,49 | 2,01 | Chưa đủ mẫu | 20% | 7,2% | đã tắt |
| CA_AA_anhdm_22/9 | Trust meee, I can’t stop coloring this … (Spark) | 202.441 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 15% | 6,5% | đã tắt |
| UK_AA_anhdm_22/9 | If you’re trying to heal yourself… try … (Spark) | 1.178.223 | 1 | 0,07 | 1,44 | Chưa đủ mẫu | 9% | 1,4% | đã tắt |
| UK_AA_anhdm_22/9 | Late night coloring with me * My Ipad: … (Spark) | 622.610 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 9% | 1,3% | đã tắt |
| US_AA_ios_huonglnq_20/10 | 19_10 (2)_F3UWqKAY.mov_Christmas | 1.093.359 | 24 | 3,50 | 1,38 | Gợi ý: cao hơn nhóm | 25% | 8,0% | đã tắt |
| US_AA_ios_huonglnq_20/10 | artasy_video_BLeVTSaR.mp4_Timelapse 2 | 280.661 | 10 | 3,79 | 1,49 | Chưa đủ mẫu | 16% | 3,1% | đã tắt |
| US_AA_ios_huonglnq_20/10 | 19_10_hzF9PvO5.mov_Brush_GIới thiệu | 96.170 | 1 | 0,88 | 0,35 | Chưa đủ mẫu | 18% | 5,4% | đã tắt |
| US_AA_ios_claude_4/11 | Learn how to color through COLOR PEAK i… (Spark) | 1.400.251 | 36 | 4,13 | 1,00 | Chưa đủ mẫu | 17% | 5,8% | đang chạy |
| US_AA_ios_huonglnq_3/11 | Which one is your most used?🤭 #artasy #… (Spark) | 711.591 | 12 | 2,55 | 2,43 | Gợi ý: cao hơn nhóm | 17% | 4,0% | đã tắt (tên trùng 2 campaign) |
| US_AA_ios_huonglnq_3/11 | Need a cozy night? Artasy got you💜 Try … (Spark) | 288.409 | 1 | 0,39 | 0,37 | Chưa đủ mẫu | — | — | đã tắt (tên trùng 2 campaign) |
| US_AA_ios_huonglnq_3/11 | AA_Timelapse_2810_bunny-marshmallow-roa… | 188.576 | 2 | 0,58 | 0,55 | Chưa đủ mẫu | 9% | 1,8% | đã tắt (tên trùng 2 campaign) |
| US_AA_ios_huonglnq_3/11 | AA_Timelapse_2810_cat-sardine-can_AA_Ti… | 143.346 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 10% | 1,5% | đã tắt (tên trùng 2 campaign) |
| US_AA_ios_anhdm_12/6 | Gấu ngủ (Spark) | 580.931 | 1 | 0,25 | 0,21 | Gợi ý: thấp hơn nhóm | 30% | 4,7% | đã tắt |
| US_AA_ios_anhdm_12/6 | Bé bán diêm (Spark) | 453.592 | 8 | 3,50 | 2,90 | Gợi ý: cao hơn nhóm | 31% | 4,0% | đã tắt |
| US_AA_ios_anhdm_12/6 | Feature artist (Spark) | 142.868 | 3 | 1,15 | 0,95 | Chưa đủ mẫu | 22% | 2,5% | đã tắt |
| US_AA_ios_anhdm_12/3 | Video Naomii 29/1 (Spark) | 775.017 | 13 | 2,27 | 1,18 | Chưa đủ mẫu | 32% | 7,4% | đã tắt |
| US_AA_ios_anhdm_12/3 | Video Naomii 28/2 (Spark) | 292.581 | 3 | 1,98 | 1,03 | Chưa đủ mẫu | 38% | 5,3% | đã tắt |
| US_AA_ios_anhdm_12/3 | Video Naomii 11/3 (Spark) | 85.651 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 22% | 2,6% | đã tắt |
| AU_AA_anhdm_22/9 | If you’re trying to heal yourself… try … (Spark) | 479.448 | 1 | 0,23 | 0,42 | Chưa đủ mẫu | 17% | 3,4% | đã tắt |
| AU_AA_anhdm_22/9 | Late night coloring with me * My Ipad: … (Spark) | 435.077 | 3 | 1,03 | 1,87 | Chưa đủ mẫu | 20% | 4,3% | đã tắt |
| US_AA_ios_huonglnq_22/10 | Give me your feedback—does it look too … (Spark) | 721.401 | 18 | 3,50 | 1,11 | Chưa đủ mẫu | 26% | 5,2% | đã tắt |
| US_AA_ios_huonglnq_22/10 | Late night coloring with me * My Ipad: … (Spark) | 69.969 | 3 | 5,93 | 1,88 | Chưa đủ mẫu | 31% | 5,2% | đã tắt |
| US_AA_ios_huonglnq_22/10 | Learn how to color through COLOR PEAK i… (Spark) | 65.946 | 2 | 1,78 | 0,56 | Chưa đủ mẫu | 11% | 1,3% | đã tắt |
| US_AA_ios_huonglnq_22/10 | Save it for later coloring page 🥰✨ #art… (Spark) | 48.512 | 2 | 6,71 | 2,12 | Chưa đủ mẫu | 33% | 7,2% | đã tắt |
| US_AA_ios_huonglnq_19/10 | 19_10_hzF9PvO5.mov_Brush_GIới thiệu | 143.937 | 1 | 0,81 | 0,56 | Chưa đủ mẫu | 18% | 3,0% | đã tắt |
| US_AA_ios_huonglnq_19/10 | artasy_video (1)_GiLIJnxX.mp4_Timelapse | 126.573 | 4 | 4,22 | 2,89 | Gợi ý: cao hơn nhóm | 16% | 2,7% | đã tắt |
| US_AA_ios_huonglnq_19/10 | 19_10 (1)_URvrXGHw.mov_Brush_ASMR | 101.885 | 2 | 2,23 | 1,53 | Chưa đủ mẫu | 19% | 2,4% | đã tắt |
| US_AA_ios_huonglnq_19/10 | 19_10 (2)_F3UWqKAY.mov_Christmas | 68.334 | 2 | 1,57 | 1,08 | Chưa đủ mẫu | 10% | 1,6% | đã tắt |
| US_AA_ios_huonglnq_19/10 | copy_E91C0161-991B-42D8-B3FC-7B9B3907AB… | 64.816 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 13% | 0,4% | đã tắt |
| US_AA_ios_huonglnq_19/10 | artasy_video_BLeVTSaR.mp4_Timelapse 2 | 53.266 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 15% | 1,6% | đã tắt |
| US_AA_ios_huonglnq_19/10 | copy_462AA1B2-3290-4E9D-8C44-FC2713ACFC… | 38.238 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 21% | 3,1% | đã tắt |
| US_AA_ios_huonglnq_19/10 | artasy_video (2)_LSK8aq2b.mp4_Timelapse… | 37.474 | 0 | 0,00 | 0,00 | Chưa đủ mẫu | 12% | 2,1% | đã tắt |
| AU_AA_ios_huonglnq_22/10 | Artasy - Cozy Coloring Book-Music_Refre… | 232.546 | 3 | 6,10 | 1,20 | Chưa đủ mẫu | 76% | 62,8% | đã tắt |
| AU_AA_ios_huonglnq_22/10 | Artasy - Cozy Coloring Book App-Music_R… | 224.786 | 3 | 6,83 | 1,35 | Chưa đủ mẫu | 71% | 49,8% | đã tắt |
| AU_AA_ios_huonglnq_22/10 | Artasy - Cozy Coloring Book (App)-New_H… | 175.083 | 2 | 7,69 | 1,51 | Chưa đủ mẫu | 69% | 39,4% | đã tắt |
| US_AA_ios_huonglnq_6/11 | CPI1_too_red_7600793003250175252 (Spark) | 528.441 | 16 | 4,22 | 1,21 | Chưa đủ mẫu | 31% | 7,7% | đang chạy |
| CA_AA_ios_huonglnq_23/10 | artasy-video-1940300001_Gv6IOal1.mp4_Br… | 218.655 | 4 | 12,20 | 2,36 | Chưa đủ mẫu | 80% | 61,7% | đã tắt |
| CA_AA_ios_huonglnq_23/10 | artasy-video-1820150001_Gw25LHiF.mp4_Gấ… | 89.731 | 0 | 0,00 | 0,00 | Mẫu quá nhỏ | 96% | 88,5% | đã tắt |
| CA_AA_ios_huonglnq_23/10 | If today feels heavy… try this for 1 mi… (Spark) | 59.426 | 1 | 2,39 | 0,46 | Chưa đủ mẫu | 73% | 56,7% | đã tắt |
| CA_AA_ios_huonglnq_23/10 | artasy-video-1980110001_aZsp6iqN.mp4_Mè… | 50.659 | 1 | 6,21 | 1,20 | Chưa đủ mẫu | 39% | 37,8% | đã tắt |
| CA_AA_ios_huonglnq_23/10 | like omg…so obsessed #coloringbook #art… (Spark) | 32.126 | 1 | 166,67 | 32,19 | Mẫu quá nhỏ | 75% | 50,0% | đã tắt |
| SG_AA_anhdm_22/9 | If you’re trying to heal yourself… try … (Spark) | 124.327 | 0 | 0,00 | — | Chưa đủ mẫu | 16% | 5,6% | đã tắt |
| SG_AA_anhdm_22/9 | Trust meee, I can’t stop coloring this … (Spark) | 56.830 | 0 | 0,00 | — | Chưa đủ mẫu | 15% | 4,3% | đã tắt |
| SG_AA_anhdm_22/9 | Late night coloring with me * My Ipad: … (Spark) | 40.144 | 0 | 0,00 | — | Chưa đủ mẫu | 23% | 5,1% | đã tắt |
| SG_AA_anhdm_22/9 | like omg…so obsessed #coloringbook #art… (Spark) | 13.303 | 0 | 0,00 | — | Chưa đủ mẫu | 20% | 5,1% | đã tắt |

Install cấp ad chỉ là một phần install của campaign (tỉ lệ ở Phụ lục F, F05); chỉ so trong cùng campaign. Campaign trùng tên: số và trạng thái đọc theo tên nên có thể gộp hai campaign.

**B.2 Chi theo tháng (cấp campaign, install tổng)**

| Tháng | Nhóm | Chi (triệu ₫) | Impression | Install | CPM (₫) | IPM | CPI (₫) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2026-01 | non-install | 0,4 | 8.094 | — | 48.830 | — | — |
| 2026-02 | install | 0,0 | 0 | 0 | — | — | — |
| 2026-03 | install | 1,2 | 8.316 | 64 | 138.678 | 7,7 | 18.020 |
| 2026-03 | non-install | 3,4 | 78.054 | — | 44.018 | — | — |
| 2026-04 | install | 0,0 | 0 | 1 | — | — | — |
| 2026-04 | non-install | 8,4 | 248.463 | — | 33.724 | — | — |
| 2026-05 | install | 3,9 | 40.151 | 147 | 97.214 | 3,7 | 26.553 |
| 2026-05 | non-install | 8,3 | 251.009 | — | 33.042 | — | — |
| 2026-06 | install | 4,8 | 43.324 | 232 | 110.600 | 5,4 | 20.654 |
| 2026-07 | install | 4,6 | 44.346 | 141 | 104.841 | 3,2 | 32.973 |
| 2026-07 | non-install | 0,2 | 4.483 | — | 44.700 | — | — |
| 2026-08 | install | 0,0 | 0 | 8 | — | — | — |
| 2026-08 | non-install | 1,9 | 233.334 | — | 8.164 | — | — |
| 2026-09 | install | 46,6 | 214.819 | 603 | 216.978 | 2,8 | 77.299 |
| 2026-09 | non-install | 7,6 | 261.753 | — | 29.135 | — | — |
| 2026-10 | install | 29,7 | 285.817 | 1.247 | 104.050 | 4,4 | 23.849 |
| 2026-11 | install | 14,1 | 95.815 | 462 | 146.841 | 4,8 | 30.454 |

**B.3 Từng campaign install: install cấp campaign và phần cấp ad thấy được**

| Campaign install (chi ≥ 1 triệu ₫) | Nhóm quyền | Trạng thái 10/11 | Chi 01/01–07/11 (triệu ₫) | Install cấp campaign | CPI cấp campaign (₫) | Install thấy ở cấp ad | Cấp ad / cấp campaign |
|---|---|---|---:|---:|---:|---:|---:|
| US_AA_ios_anhdm_16/9 | anhdm | tắt | 36,25 | 548 | 66.142 | 296 | 54% |
| US_AA_ios_anhdm_28/9 | anhdm | tắt | 14,39 | 696 | 20.670 | 440 | 63% |
| US_AA_ios_hienbt_19/5 | khac | tắt | 7,44 | 338 | 22.000 | 123 | 36% |
| US_AA_ios_huonglnq_12/10 | khac | tắt | 6,96 | 311 | 22.366 | 197 | 63% |
| US_AA_ios_huonglnq_21/10 | khac | tắt | 4,90 | 133 | 36.847 | 93 | 70% |
| US_AA_ios_huonglnq_26/10 | khac | đang chạy | 4,88 | 161 | 30.285 | 110 | 68% |
| US_AA_ios_anhdm_15/7 | anhdm | tắt | 4,65 | 149 | 31.203 | 53 | 36% |
| US_AA_anhdm_22/9 | anhdm | tắt | 3,49 | 7 | 497.963 | 5 | 71% |
| CA_AA_anhdm_22/9 | anhdm | tắt | 2,06 | 6 | 343.798 | 4 | 67% |
| UK_AA_anhdm_22/9 | anhdm | tắt | 2,01 | 2 | 1.004.674 | 1 | 50% |
| US_AA_ios_huonglnq_20/10 | khac | tắt | 1,76 | 63 | 27.988 | 38 | 60% |
| US_AA_ios_huonglnq_3/11 | khac | đang chạy | 1,59 | 23 | 69.053 | 16 | 70% |
| US_AA_ios_claude_4/11 | claude | đang chạy | 1,40 | 44 | 31.824 | 36 | 82% |
| US_AA_ios_anhdm_12/6 | anhdm | tắt | 1,26 | 41 | 30.704 | 13 | 32% |
| AU_AA_anhdm_22/9 | anhdm | tắt | 1,19 | 6 | 197.571 | 4 | 67% |
| US_AA_ios_anhdm_12/3 | anhdm | tắt | 1,15 | 65 | 17.742 | 16 | 25% |
| AU_AA_ios_huonglnq_22/10 | khac | tắt | 1,04 | 11 | 94.310 | 11 | 100% |

**B.4 Đơn vị có nhãn Chắc hoặc Gợi ý (so trong cùng campaign)**

| Nhãn | Campaign | Đơn vị | Chi (₫) | Install cấp ad | IPM cấp ad | IPM ÷ IPM campaign | Hook 2s | Trạng thái |
|---|---|---|---:|---:|---:|---:|---:|---|
| Chắc: cao hơn nhóm | US_AA_ios_anhdm_28/9 | Give me your feedback—does it look … (Spark) | 5.084.310 | 179 | 4,87 | 1,33 | 26% | tắt |
| Chắc: cao hơn nhóm | US_AA_ios_huonglnq_21/10 | artasy-video-1980110001_aZsp6iqN.mp… | 3.232.939 | 65 | 2,85 | 1,40 | 24% | tắt |
| Chắc: cao hơn nhóm | US_AA_ios_huonglnq_26/10 | Manually tapping 500 polka dots? St… (Spark) | 2.827.245 | 73 | 3,16 | 1,37 | 23% | đang chạy |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_12/10 | create more than consume: day 1 che… (Spark) | 1.123.831 | 34 | 4,02 | 1,70 | 18% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_20/10 | 19_10 (2)_F3UWqKAY.mov_Christmas | 1.093.359 | 24 | 3,50 | 1,38 | 25% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_12/10 | Give me your feedback—does it look … (Spark) | 996.062 | 33 | 4,32 | 1,82 | 26% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_12/10 | Nail Design but on my ipad        😆… (Spark) | 814.628 | 26 | 3,56 | 1,50 | 27% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_3/11 | Which one is your most used?🤭 #arta… (Spark) | 711.591 | 12 | 2,55 | 2,43 | 17% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_12/10 | Late night coloring with me * My Ip… (Spark) | 528.785 | 19 | 5,10 | 2,15 | 32% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_anhdm_12/6 | Bé bán diêm (Spark) | 453.592 | 8 | 3,50 | 2,90 | 31% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_anhdm_15/7 | Artist Nấm (Spark) | 426.681 | 9 | 2,28 | 1,91 | 30% | tắt |
| Gợi ý: cao hơn nhóm | US_AA_ios_huonglnq_19/10 | artasy_video (1)_GiLIJnxX.mp4_Timel… | 126.573 | 4 | 4,22 | 2,89 | 16% | tắt |
| Gợi ý: thấp hơn nhóm | US_AA_ios_anhdm_12/6 | Gấu ngủ (Spark) | 580.931 | 1 | 0,25 | 0,21 | 30% | tắt |
| Chắc: thấp hơn nhóm | US_AA_ios_anhdm_16/9 | pov begin your childhood hobby in y… (Spark) | 7.518.998 | 39 | 1,46 | 0,68 | 25% | tắt |

**B.5 Bản ghi thay đổi cài đặt (T1) — TikTok** (Change Log API đọc 10/11; tài khoản dùng chung nên không phân biệt được từng người; log không phủ 01–20/01 và 22–31/03; quảng cáo Smart+ có tới 313 quảng cáo con dưới một mã nên dòng "quảng cáo" ở cấp log là mã Smart+):

| Ngày (VN) | Thay đổi cài đặt (T1) | Loại tài khoản thực hiện | Nguồn bản ghi | Mức số đo | Chi/ngày 3 ngày trước → sau (₫) | Install trước → sau | CPI trước → sau (₫) | Cờ đọc số |
|---|---|---|---|---|---:|---:|---:|---|
| 21/09 | Campaign · US_AA_ios_anhdm_16/9: Enabled → Paused | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 312 | campaign | 6.242k → 0k | 153 → 2 | 122.384 → 0 | n < 10 install |
| 29/09 | Ngân sách · Naomii: 200,000 VND → 600,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 921 | nhóm quảng cáo (TikTok, chỉ install cấp ad) | 62k → 898k | 3 → 71 | 61.685 → 37.940 | n < 10 install, chồng 14 thay đổi ±3 ngày |
| 01/10 | Ngân sách · Naomii: 600,000 VND → 1,000,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 911 | nhóm quảng cáo (TikTok, chỉ install cấp ad) | 462k → 997k | 34 → 87 | 40.806 → 34.393 | chồng 14 thay đổi ±3 ngày |
| 07/10 | Ngân sách · Naomii: 1,000,000 VND → 1,200,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 885 | nhóm quảng cáo (TikTok, chỉ install cấp ad) | 1.000k → 1.202k | 105 → 88 | 28.579 → 40.976 | chồng 2 thay đổi ±3 ngày |
| 14/10 | Ngân sách · Naomii: 200,000 VND → 300,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 840 | nhóm quảng cáo (TikTok, chỉ install cấp ad) | 133k → 299k | 10 → 39 | 39.793 → 23.012 | chồng 48 thay đổi ±3 ngày, tên camp trùng |
| 26/10 | Campaign · US_AA_ios_huonglnq_12/10: Enabled → Paused | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 417 | campaign | 800k → 0k | 82 → 21 | 29.277 → 0 | chồng 2 thay đổi ±3 ngày, tên camp trùng |
| 26/10 | Campaign · US_AA_ios_huonglnq_22/10: Enabled → Paused | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 407 | campaign | 1.019k → 0k | 103 → 27 | 29.691 → 0 | tên camp trùng |
| 26/10 | Campaign · US_AA_ios_huonglnq_20/10: Enabled → Paused | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 403 | campaign | 301k → 0k | 20 → 11 | 45.153 → 0 | chồng 6 thay đổi ±3 ngày |
| 30/10 | Ngân sách · US_AA_ios_huonglnq_21/10: 200,000 VND → 300,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 1181 | campaign | 199k → 301k | 22 → 25 | 27.189 → 36.077 | chồng 38 thay đổi ±3 ngày |
| 30/10 | Ngân sách · US_AA_ios_huonglnq_26/10: 200,000 VND → 300,000 VND | tài khoản chung TikTok (không phân biệt từng người) | t1_tiktok_changelog_parsed.csv dòng 1182 | campaign | 433k → 301k | 39 → 38 | 33.297 → 23.742 | chồng 17 thay đổi ±3 ngày, tên camp trùng |

**B.6 Caption Spark bị gắn cờ theo checklist thương hiệu** (quét từ khoá trên 50 đơn vị của 6 campaign TikTok đang chạy; không thay cho duyệt của người phụ trách thương hiệu):

| Campaign (đang chạy) | Caption (đã cắt) | Chi (₫) | Install cấp ad | Chạy | Trạng thái | Nhãn so cùng campaign | Lý do gắn cờ |
|---|---|---:|---:|---|---|---|---|
| US_AA_ios_huonglnq_26/10 | `Manually tapping 500 polka dots? Stop doing that🥱🙌 If manually placing polka dots triggers your perfectionism, this is your sign to try this feature instead. Instant seamless patterns with …` | 2.827.245 | 73 | 26/10–07/11 | bật | Chắc: cao hơn nhóm | nhấn thành tích hoặc làm đúng; hứa tác dụng lên tinh thần hoặc sức khoẻ |
| US_AA_ios_huonglnq_26/10 | `The best 5-minute study reset your brain actually needs 🌿🎧✨ No picking colors or overthinking-just follow the guided palettes and relax to soothing brush sounds. Pure creative calm on Artas…` | 169.781 | 2 | 26/10–07/11 | bật | Gợi ý: thấp hơn nhóm | hướng học sinh hoặc sinh viên (vùng dưới 18); hứa tác dụng lên tinh thần hoặc sức khoẻ |
| US_AA_ios_huonglnq_26/10 | `If you’re trying to heal yourself… try this app          🌸 vs🍵 color #coloring #artasy #ipad _All` | 40.461 | 1 | 26/10–30/10 | bật | Chưa đủ mẫu | ngôn ngữ trị liệu (ràng buộc cứng) |
| US_AA_ios_huonglnq_26/10 | `pov you finally stick with one healthy hobby #ipad #hobby #girly #coloring #creative _All` | 217 | 0 | 27/10–30/10 | bật | Mẫu quá nhỏ | hứa tác dụng lên tinh thần hoặc sức khoẻ |

### C. Google UAC

**C.1 Nhóm quảng cáo (chủ đề) — cộng được**

| Thị trường · nền tảng | Campaign | Nhóm quảng cáo (chủ đề) | Chi (₫) | Impression | first_open | first_open/1.000 impr | ₫/first_open | Nhãn (so cùng campaign) | Chạy |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| Global Android | Global_AA_and_hienbt_12/2 | Relaxation | 340.952 | 29.814 | 759 | 25,5 | 449 | ≈ Chưa tách khỏi nhóm | 12/02–15/02 |
| Global Android | Global_AA_and_hienbt_12/2 | Cozy | 324.432 | 28.065 | 761 | 27,1 | 426 | ≈ Chưa tách khỏi nhóm | 12/02–15/02 |
| Global Android | Global_AA_and_hienbt_12/2 | Creative | 36.093 | 3.785 | 116 | 30,6 | 311 | ≈ Chưa tách khỏi nhóm | 12/02–15/02 |
| Global Android | Global_AA_and_tier1_huyentt… | Global_Tier1 | 1.393.324 | 21.150 | 345 | 16,3 | 4.039 | — | 08/01–12/01 |
| Global Android | Global_AA_and_tier2_huyentt… | Global_Tier1 | 510.721 | 40.222 | 439 | 10,9 | 1.163 | — | 08/01–12/01 |
| ID Android | ID_AA_and_anhdm_17/9 #2 | Relax | 3.124.005 | 248.338 | 3.779 | 15,2 | 827 | — | 17/09–02/10 |
| ID Android | ID_AA_and_huonglnq_19/10 | Naomi | 544.832 | 46.543 | 484 | 10,4 | 1.126 | Chắc: cao hơn nhóm | 19/10–23/10 |
| ID Android | ID_AA_and_huonglnq_19/10 | New creative | 342.191 | 29.577 | 238 | 8,0 | 1.438 | Chắc: thấp hơn nhóm | 20/10–23/10 |
| US Android | US_AA_and_anhdm_3/3 | Relax | 407.737 | 3.575 | 102 | 28,5 | 3.997 | ≈ Chưa tách khỏi nhóm | 03/03–10/03 |
| US Android | US_AA_and_anhdm_3/3 | Artistic | 360.054 | 3.521 | 100 | 28,4 | 3.601 | ≈ Chưa tách khỏi nhóm | 04/03–10/03 |
| US Android | US_AA_and_anhdm_3/3 | No-scrolling | 75.759 | 592 | 21 | 35,5 | 3.608 | Chưa đủ mẫu | 04/03–10/03 |
| US iOS | US_AA_ios_anhdm_17/8 | BGM ASMR | 8.861.854 | 33.786 | 534 | 15,8 | 16.595 | ≈ Chưa tách khỏi nhóm | 17/08–24/09 |
| US iOS | US_AA_ios_anhdm_17/8 | Artist | 1.240.785 | 4.457 | 77 | 17,3 | 16.114 | ≈ Chưa tách khỏi nhóm | 17/08–24/09 |
| US iOS | US_AA_ios_anhdm_19/5 | Late night | 33.395.281 | 98.955 | 2.762 | 27,9 | 12.091 | — | 19/05–04/08 |
| US iOS | US_AA_ios_anhdm_5/8 | Artist | 2.649.749 | 7.306 | 213 | 29,2 | 12.440 | Gợi ý: cao hơn nhóm | 06/08–17/08 |
| US iOS | US_AA_ios_anhdm_5/8 | BGM ASMR | 868.850 | 2.739 | 60 | 21,9 | 14.481 | Gợi ý: thấp hơn nhóm | 06/08–17/08 |
| VN Android | VN_AA_and_huonglnq_19/10 | Naomi | 520.318 | 33.724 | 288 | 8,5 | 1.807 | ≈ Chưa tách khỏi nhóm | 19/10–23/10 |
| VN Android | VN_AA_and_huonglnq_19/10 | New creative | 319.793 | 18.399 | 186 | 10,1 | 1.719 | ≈ Chưa tách khỏi nhóm | 20/10–23/10 |

**C.2 Video asset (so trong cùng campaign; chi asset là số phân bổ nên không có CPI)**

| Campaign | YouTube ID | Tiêu đề video | Impression | first_open | first_open/1.000 impr | Cả campaign | Nhãn (so cùng campaign, cùng loại trường) |
|---|---|---|---:|---:|---:|---:|---|
| ID_AA_and_anhdm_17/9 #2 | jZstV58DBrg | lets color with me girls #coloring #colorin… | 109.785 | 1.860 | 16,9 | 16,6 | ≈ Chưa tách khỏi nhóm |
| US_AA_ios_anhdm_19/5 | jZstV58DBrg | lets color with me girls #coloring #colorin… | 97.130 | 2.715 | 28,0 | 27,9 | ≈ Chưa tách khỏi nhóm |
| US_AA_ios_anhdm_17/8 | aC1HczQHKO4 | My dreamy night 💗✨ #night #dream #routinevl… | 32.462 | 513 | 15,8 | 16,0 | ≈ Chưa tách khỏi nhóm |
| ID_AA_and_huonglnq_19/10 | jZstV58DBrg | lets color with me girls #coloring #colorin… | 13.969 | 202 | 14,5 | 13,0 | Gợi ý: cao hơn nhóm |
| VN_AA_and_huonglnq_19/10 | jZstV58DBrg | lets color with me girls #coloring #colorin… | 8.322 | 66 | 7,9 | 8,2 | ≈ Chưa tách khỏi nhóm |
| ID_AA_and_anhdm_17/9 #2 | u5ZvDWAnlqg | My fav time of the day #coloring #viral #sh… | 7.104 | 146 | 20,6 | 16,6 | Chắc: cao hơn nhóm |
| ID_AA_and_anhdm_17/9 #2 | QY8lW6vt1AU | Lets color with me at late night #ipadcolor… | 7.049 | 43 | 6,1 | 16,6 | Chắc: thấp hơn nhóm |
| US_AA_ios_anhdm_5/8 | 4MybnrTEXEA | Nurture your creativity, one color at a tim… | 6.383 | 184 | 28,8 | 27,2 | ≈ Chưa tách khỏi nhóm |
| ID_AA_and_anhdm_17/9 #2 | U5xk0AAX-cg | My cozy night 💗 #ipadcoloring #coloring #di… | 5.710 | 105 | 18,4 | 16,6 | ≈ Chưa tách khỏi nhóm |
| VN_AA_and_huonglnq_19/10 | u5ZvDWAnlqg | My fav time of the day #coloring #viral #sh… | 5.235 | 44 | 8,4 | 8,2 | ≈ Chưa tách khỏi nhóm |
| US_AA_ios_anhdm_17/8 | 4MybnrTEXEA | Nurture your creativity, one color at a tim… | 4.189 | 75 | 17,9 | 16,0 | ≈ Chưa tách khỏi nhóm |
| Global_AA_and_tier2_huyentt… | vDLTPnvzRPw | Pillow pattern tutorial App name: Artasy #c… | 3.419 | 32 | 9,4 | 8,5 | ≈ Chưa tách khỏi nhóm |
| ID_AA_and_anhdm_17/9 #2 | fpBMGgbUtPg | POV: turn your ME TIME mode on #viral #tabl… | 3.417 | 61 | 17,9 | 16,6 | ≈ Chưa tách khỏi nhóm |

**C.3 Chủ đề text (impression ≥ 5.000 trong campaign)**

| Campaign | Loại trường | Chủ đề text | Số asset | Impression | first_open | first_open/1.000 impr | Cả campaign | Nhãn |
|---|---|---|---:|---:|---:|---:|---:|---|
| Global_AA_and_hienbt_12/2 | DESCRIPTION | RELAX | 10 | 8.010 | 383 | 47,8 | 49,9 | Chắc: thấp hơn nhóm |
| Global_AA_and_hienbt_12/2 | HEADLINE | RELAX | 10 | 13.605 | 682 | 50,1 | 49,5 | ≈ Chưa tách khỏi nhóm |
| Global_AA_and_tier2_huyentt… | HEADLINE | CHALLENGE | 2 | 7.366 | 234 | 31,8 | 23,0 | Chắc: cao hơn nhóm |
| ID_AA_and_anhdm_17/9 #2 | HEADLINE | RELAX | 3 | 10.804 | 464 | 42,9 | 41,3 | ≈ Chưa tách khỏi nhóm |

**C.4 US iOS theo tháng**

| Tháng | Chi (triệu ₫) | Impression | first_open | first_open/1.000 impr | CPM (₫) | CTR | ₫/first_open |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-05 | 3,90 | 7.947 | 302 | 38,0 | 490.958 | 6,4% | 12.919 |
| 2026-06 | 13,99 | 42.491 | 1.284 | 30,2 | 329.130 | 5,2% | 10.892 |
| 2026-07 | 13,68 | 41.839 | 1.018 | 24,3 | 327.030 | 4,1% | 13.441 |
| 2026-08 | 9,52 | 31.932 | 703 | 22,0 | 298.093 | 2,8% | 13.540 |
| 2026-09 | 5,93 | 23.034 | 339 | 14,7 | 257.380 | 2,4% | 17.488 |

**C.5 Chi theo tháng, toàn Google**

| Tháng | Nhóm | Chi (triệu ₫) | Impression | first_open | CPM (₫) | first_open/1.000 impression | ₫/first_open |
|---|---|---:|---:|---:|---:|---:|---:|
| 2026-01 | install (conversion… | 1,9 | 61.372 | 784 | 31.025 | 12,8 | 2.429 |
| 2026-02 | install (conversion… | 0,7 | 61.664 | 1.636 | 11.376 | 26,5 | 429 |
| 2026-03 | install (conversion… | 0,8 | 7.688 | 223 | 109.723 | 29,0 | 3.783 |
| 2026-05 | install (conversion… | 3,9 | 7.947 | 302 | 490.958 | 38,0 | 12.919 |
| 2026-06 | install (conversion… | 14,0 | 42.491 | 1.284 | 329.130 | 30,2 | 10.892 |
| 2026-07 | install (conversion… | 13,7 | 41.839 | 1.018 | 327.030 | 24,3 | 13.441 |
| 2026-08 | install (conversion… | 9,5 | 31.932 | 703 | 298.093 | 22,0 | 13.540 |
| 2026-09 | install (conversion… | 8,7 | 249.790 | 3.690 | 34.943 | 14,8 | 2.365 |
| 2026-10 | install (conversion… | 2,1 | 149.825 | 1.624 | 13.691 | 10,8 | 1.263 |

**C.6 Bản ghi thay đổi cài đặt (T1) — Google Ads** (lịch sử thay đổi giao diện `google_ads_ui_change_history_*` tới 23/10, đối chiếu API `change_event` từ 16/09, khớp từng giây ở các sự kiện 16/09–23/10):

| Ngày (VN) | Thay đổi cài đặt (T1) | Loại tài khoản thực hiện | Nguồn bản ghi | Mức số đo | Chi/ngày 3 ngày trước → sau (₫) | first_open trước → sau | ₫/first_open trước → sau | Cờ đọc số |
|---|---|---|---|---|---:|---:|---:|---|
| 08/06 | Ngân sách · US_AA_ios_anhdm_19/5: 300000 VND → 450000 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 245k → 489k | 68 → 129 | 10.817 → 11.378 | chồng 2 thay đổi ±3 ngày |
| 11/06 | Ngân sách · US_AA_ios_anhdm_19/5: 450000 VND → 517500 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 476k → 560k | 130 → 157 | 10.993 → 10.705 | chồng 2 thay đổi ±3 ngày |
| 04/08 | Campaign · US_AA_ios_anhdm_19/5: hoạt động → tạm dừng | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 460k → 0k | 119 → 0 | 11.604 → — | n < 10 install |
| 17/09 | tCPA/giá thầu · ID_AA_and_anhdm_17/9 #2: 1000 VND → 2125 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 0k → 206k | 0 → 667 | — → 928 | n < 10 install, chồng 19 thay đổi ±3 ngày |
| 20/10 | tCPA/giá thầu · ID_AA_and_huonglnq_19/10: 1000 VND → 2000 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 0k → 159k | 0 → 474 | — → 1.009 | n < 10 install, chồng 16 thay đổi ±3 ngày |
| 20/10 | tCPA/giá thầu · VN_AA_and_huonglnq_19/10: 1500 VND → 3000 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 0k → 146k | 1 → 309 | 36 → 1.418 | n < 10 install, chồng 9 thay đổi ±3 ngày |
| 21/10 | tCPA/giá thầu · VN_AA_and_huonglnq_19/10: 3000 VND → 1500 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 134k → 73k | 165 → 170 | 2.436 → 1.293 | chồng 9 thay đổi ±3 ngày |
| 21/10 | tCPA/giá thầu · ID_AA_and_huonglnq_19/10: 2000 VND → 1000 VND | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 136k → 87k | 247 → 303 | 1.656 → 858 | chồng 16 thay đổi ±3 ngày |
| 23/10 | Campaign · ID_AA_and_huonglnq_19/10: hoạt động → tạm dừng | người dùng Google Ads | google_ads_ui_change_history_7046230935_AA_2025-04-10_2026-10-23.csv … | campaign | 277k → 0k | 652 → 0 | 1.273 → — | n < 10 install, chồng 2 thay đổi ±3 ngày |

### D. AppLovin

**D.1 Creative set theo campaign**

| Campaign | Creative set | Loại | Nước | Chi (USD) | Install | IPM | CPI (USD) | CPI (₫) | Install/chạm | Nhãn (so cùng campaign) | Chạy |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| US_AA_ios_huonglnq_14/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | us | 7,74 | 3 | 35,7 | 2,58 | 66.472 | 4,0% | Mẫu quá nhỏ | 14/10–15/10 |
| US_AA_ios_huonglnq_14/10 | Creative_set_2026_10_14_12:… | VIDEO_GRAPHIC | us | 0,54 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 14/10–15/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_PLAY | us | 78,64 | 30 | 22,4 | 2,62 | 67.549 | 2,5% | ≈ Chưa tách khỏi nhóm | 16/10–30/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | us | 52,43 | 19 | 20,2 | 2,76 | 71.105 | 2,2% | Chưa đủ mẫu | 15/10–27/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_PLAY | gb | 16,67 | 18 | 28,0 | 0,93 | 23.861 | 3,2% | Chưa đủ mẫu | 16/10–26/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | gb | 8,93 | 5 | 16,2 | 1,79 | 46.023 | 1,8% | Chưa đủ mẫu | 15/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_test_1510 | VIDEO_GRAPHIC | us | 8,37 | 1 | 27,8 | 8,37 | 215.754 | 3,1% | Mẫu quá nhỏ | 15/10–26/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_PLAY | au | 4,78 | 2 | 9,8 | 2,39 | 61.528 | 1,1% | Chưa đủ mẫu | 16/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_PLAY | ca | 3,76 | 3 | 25,6 | 1,25 | 32.269 | 2,8% | Chưa đủ mẫu | 16/10–22/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | PLAY | us | 3,64 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 16/10–30/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | ca | 2,69 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 15/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | au | 2,56 | 1 | 12,7 | 2,56 | 66.015 | 1,5% | Mẫu quá nhỏ | 16/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_PLAY | ie | 2,12 | 1 | 5,8 | 2,12 | 54.513 | 0,7% | Chưa đủ mẫu | 16/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO_GRAPHIC | ie | 1,19 | 3 | 30,3 | 0,40 | 10.195 | 3,6% | Mẫu quá nhỏ | 15/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | PLAY | gb | 0,69 | 1 | 23,8 | 0,69 | 17.764 | 3,3% | Mẫu quá nhỏ | 16/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_test_1510 | VIDEO_GRAPHIC | gb | 0,59 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 15/10–20/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | PLAY | ie | 0,33 | 1 | 62,5 | 0,33 | 8.579 | 10,0% | Mẫu quá nhỏ | 16/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | VIDEO | us | 0,28 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 24/10–26/10 |
| US_AA_ios_huonglnq_15/10 | Creative_test_1510 | VIDEO_GRAPHIC | au | 0,24 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 16/10–18/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | PLAY | au | 0,22 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 17/10–21/10 |
| US_AA_ios_huonglnq_15/10 | Creative_test_1510 | VIDEO_GRAPHIC | ie | 0,14 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 15/10–20/10 |
| US_AA_ios_huonglnq_15/10 | Creative_test_1510 | VIDEO_GRAPHIC | ca | 0,03 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 15/10–17/10 |
| US_AA_ios_huonglnq_15/10 | Creative_set_2026_10_14_11:… | PLAY | ca | 0,02 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 16/10–21/10 |
| US_AA_ios_huonglnq_19/10 | 19/10_Winter | VIDEO_GRAPHIC | us | 134,48 | 48 | 22,7 | 2,80 | 72.197 | 2,6% | ≈ Chưa tách khỏi nhóm | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Animal | VIDEO_PLAY | us | 129,09 | 52 | 21,3 | 2,48 | 63.975 | 2,4% | ≈ Chưa tách khỏi nhóm | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Animal | VIDEO_GRAPHIC | us | 125,20 | 60 | 26,0 | 2,09 | 53.774 | 2,9% | ≈ Chưa tách khỏi nhóm | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Winter | VIDEO_PLAY | us | 115,90 | 39 | 18,6 | 2,97 | 76.584 | 2,0% | ≈ Chưa tách khỏi nhóm | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Thỏ gấu | VIDEO_PLAY | us | 108,06 | 40 | 24,4 | 2,70 | 69.616 | 2,7% | ≈ Chưa tách khỏi nhóm | 21/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Thỏ gấu | VIDEO_GRAPHIC | us | 96,84 | 25 | 13,8 | 3,87 | 99.818 | 1,5% | Gợi ý: thấp hơn nhóm | 21/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Thỏ gấu | PLAY | us | 20,87 | 6 | 11,0 | 3,48 | 89.619 | 1,3% | Chưa đủ mẫu | 21/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Winter | PLAY | us | 19,45 | 1 | 5,7 | 19,45 | 501.242 | 0,7% | Chưa đủ mẫu | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Winter | VIDEO | us | 8,08 | 4 | 65,6 | 2,02 | 52.039 | 7,8% | Mẫu quá nhỏ | 24/10–08/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Animal | PLAY | us | 3,84 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 19/10–09/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Animal | VIDEO | us | 1,35 | 1 | 37,0 | 1,35 | 34.710 | 4,2% | Mẫu quá nhỏ | 24/10–07/11 |
| US_AA_ios_huonglnq_19/10 | 19/10_Thỏ gấu | VIDEO | us | 0,18 | 0 | 0,0 | — | — | 0,0% | Mẫu quá nhỏ | 26/10–04/11 |

**D.2 Loại creative (gộp các campaign, chỉ để nhìn cơ cấu)**

| Loại creative | Số set | Chi (USD) | Impression | Install | IPM | CPI (USD) |
|---|---:|---:|---:|---:|---:|---:|
| PLAY | 4 | 49,06 | 914 | 9 | 9,8 | 5,45 |
| VIDEO | 4 | 9,88 | 104 | 5 | 48,1 | 1,98 |
| VIDEO_GRAPHIC | 6 | 441,96 | 7.920 | 165 | 20,8 | 2,68 |
| VIDEO_PLAY | 4 | 459,00 | 8.644 | 185 | 21,4 | 2,48 |

**D.3 Playable**

| Playable | Impression | Chi (USD) | Tương tác/impr | Chuyển store/tương tác | Lỗi hiển thị hoặc chạy (black view + runtime)/impr | Chạy |
|---|---:|---:|---:|---:|---:|---|
| aa_applovin_coloring-creatures-3210… | 1.736 | 81,86 | 59,3% | 1,6% | 2,19% | 22/10–09/11 |
| aa_applovin_coloring-bunny-campfire… | 1.567 | 97,92 | 62,7% | 2,1% | 3,45% | 19/10–09/11 |
| aa_applovin_coloring-cute-319001000… | 1.514 | 77,97 | 71,9% | 1,5% | 2,84% | 22/10–09/11 |
| aa_applovin_coloring-bunny-campfire… | 708 | 24,11 | 52,0% | 0,8% | 3,25% | 16/10–27/10 |
| aa_applovin_coloring-scarecrow-frie… | 708 | 32,04 | 40,8% | 1,0% | 2,12% | 16/10–27/10 |
| aa_applovin_coloring-cute-194044000… | 680 | 48,20 | 61,0% | 0,7% | 1,32% | 19/10–09/11 |
| aa_applovin_coloring-magic-28201600… | 606 | 47,56 | 61,4% | 2,2% | 2,31% | 21/10–09/11 |
| aa_applovin_coloring-autumn-mug_v1-… | 602 | 33,83 | 57,8% | 1,7% | 2,33% | 22/10–09/11 |
| aa_applovin_coloring-autumn-mug_v1-… | 492 | 23,36 | 56,1% | 2,5% | 3,46% | 16/10–27/10 |
| aa_applovin_coloring-bear-big-pumpk… | 489 | 16,58 | 63,0% | 2,3% | 2,04% | 16/10–27/10 |
| aa_applovin_coloring-ghost_v0.html | 174 | 13,28 | 56,3% | 7,1% | 4,60% | 16/10–27/10 |

**D.4 Thiết bị × placement**

| Thiết bị | Placement | Chi (USD) | Impression | Install | IPM | CPI (USD) |
|---|---|---:|---:|---:|---:|---:|
| phone | INTER | 357,31 | 8.729 | 151 | 17,3 | 2,37 |
| phone | REWARDED_INTER | 190,27 | 2.405 | 56 | 23,3 | 3,40 |
| tablet | INTER | 306,20 | 5.006 | 131 | 26,2 | 2,34 |
| tablet | REWARDED_INTER | 106,13 | 1.442 | 26 | 18,0 | 4,08 |

**D.5 Chi theo tháng**

| Tháng | Nhóm | Chi (triệu ₫) | Impression | Install | CPM (₫) | IPM | CPI (₫) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2026-10 | install | 19,0 | 13.294 | 255 | 1.431.703 | 19,2 | 74.639 |
| 2026-11 | install | 5,7 | 4.288 | 109 | 1.330.065 | 25,4 | 52.324 |

### E. Hồ sơ nội dung 26 video (nhãn cố định, xem thật từng khung hình)

Cảnh quay dùng chung: C01 = `mt2` (`CZ2`), `mt6` (`Thỏ xem phim`), `tt1`; C02 = `mt1` (`Chó sofa`), `gg1`; C03 = `mt11` (`Brush`), `tt3` ("polka dots"); C04 = `gg5`, `tt7` ("Bé bán diêm"). Định dạng đã soát lại bằng khung hình (nhãn máy gắn ban đầu ở cột `format_machine` của CSV). Đoạn dùng chung ngắn (không đủ để gộp): menu Focus "Me time" ở `mt3`, `mt12`, `gg5`, `tt7`; end card "Install Now" ở `mt4`, `mt8`; cảnh "8:00" ở `gg2`, `mt10`. Cột Hook, Góc, Mùa do máy gắn và không nhất quán giữa các video cùng cảnh quay (`mt2`, `mt6`, `tt1`): chỉ để mô tả, không dùng để so.

| Mã | Network | Creative | So với nhóm của nó | Cảnh quay | Định dạng (đã soát lại bằng khung hình) | Hook | Góc | Người trong cảnh | Giây thấy app | Chữ phủ | Âm thanh (suy từ transcript và phổ âm) | Mùa | Độ dài / cắt | Cờ thương hiệu | Khung lưu |
|---|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|---:|
| mt1 | Meta | Chó sofa | cao hơn nền cùng tuần | cùng cảnh quay: gg1 | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 3,0 | light | music-only | none | 25 s / 20 cắt | icon Procreate | 8 |
| mt2 | Meta | CZ2 | cao hơn nền cùng tuần | cùng cảnh quay: mt6, tt1 | pov-hand-on-ipad | pov-scenario | creative-hobby | hands-only | 2,0 | light | music-only | none | 25 s / 18 cắt | icon Procreate | 8 |
| mt4 | Meta | CMM2 | cao hơn nền cùng tuần | — | pov-hand-on-ipad | pov-scenario | seasonal-holiday | hands-only | 4,0 | light | music-only | christmas | 26 s / 13 cắt | icon Procreate (một phần) | 8 |
| mt5 | Meta | Cat 2 | cao hơn nền cùng tuần | — | tutorial-before-after | question | feature-demo | hands + người quay lưng (thấy thân) | 0,0 | heavy | music-only | none | 46 s / 19 cắt | — | 10 |
| mt10 | Meta | Artist Sound | chưa đủ mẫu (< 30 install có … | — | vlog-lifestyle | pov-scenario | creative-hobby | hands-only | 5,0 | heavy | music-only | other | 36 s / 24 cắt | — | 8 |
| mt3 | Meta | Multi test | chưa đủ mẫu (< 30 install có … | — | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 4,0 | heavy | asmr-sfx | none | 33 s / 27 cắt | — | 8 |
| mt11 | Meta | Brush | ngang nền (khoảng tin cậy chứ… | cùng cảnh quay: tt3 | problem-solution-tutorial | question | feature-demo | hands + người quay lưng (thấy thân) | 0,0 | heavy | mixed + lời thoại | none | 21 s / 12 cắt | — | 8 |
| mt12 | Meta | Croissant | ngang nền (khoảng tin cậy chứ… | — | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 4,0 | heavy | music-only | none | 24 s / 16 cắt | mã giảm giá tên người đại diện | 8 |
| mt6 | Meta | Thỏ xem phim | ngang nền (khoảng tin cậy chứ… | cùng cảnh quay: mt2, tt1 | pov-hand-on-ipad | demo-first | relax-calm | hands-only | 2,0 | light | music-only | none | 25 s / 14 cắt | icon Procreate | 7 |
| mt7 | Meta | Romanticize resting | ngang nền (khoảng tin cậy chứ… | — | pov-hand-on-ipad | bold-claim | relax-calm | hands-only | 2,0 | light | music-only | none | 14 s / 8 cắt | thuốc lá Marlboro | 8 |
| mt8 | Meta | CMS1 | ngang nền (khoảng tin cậy chứ… | — | pov-hand-on-ipad | pov-scenario | seasonal-holiday | hands-only | 4,0 | light | music-only | christmas | 22 s / 19 cắt | icon Procreate | 8 |
| mt9 | Meta | Slay girl | ngang nền (khoảng tin cậy chứ… | — | pov-hand-on-ipad | visual-satisfying | creative-hobby | hands-only | 3,0 | heavy | mixed | none | 26 s / 21 cắt | mã giảm giá tên người đại diện, minh hoạ glam | 8 |
| tt1 | TikTok | Give me your feedback—does it loo… | cao hơn nhóm (cùng campaign) | cùng cảnh quay: mt2, mt6 | pov-hand-on-ipad | pov-scenario | cute-animals | hands-only | 2,0 | light | music-only | none | 25 s / 20 cắt | icon Procreate | 8 |
| tt2 | TikTok | artasy-video-1980110001_aZsp6iqN.… | cao hơn nhóm (cùng campaign) | — | asmr-timelapse | visual-satisfying | cute-animals | cartoon-character | không có giao diện app | none | silent | none | 20 s / 0 cắt | — | 8 |
| tt3 | TikTok | Manually tapping 500 polka dots? … | cao hơn nhóm (cùng campaign) | cùng cảnh quay: mt11 | problem-solution-tutorial | problem-pain | feature-demo | hands + người quay lưng (thấy thân) | 0,0 | heavy | mixed + lời thoại | none | 21 s / 13 cắt | — | 8 |
| tt5 | TikTok | quit doomscrolling & start being … | chưa tách khỏi nhóm / chưa đủ… | — | pov-hand-on-ipad | pov-scenario | anti-doomscroll | có mặt người ở đoạn cuối, khoảng 1 giây… | 2,2 | light | music-only | none | 14 s / 12 cắt | thuốc lá Marlboro, mặt người thật (tuổi ?) | 8 |
| tt6 | TikTok | create more than consume: day 1 c… | chưa tách khỏi nhóm / chưa đủ… | — | pov-hand-on-ipad | pov-scenario | creative-hobby | hands-only | 0,0 | light | music-only | none | 13 s / 7 cắt | — | 8 |
| tt7 | TikTok | Late night coloring with me * My … | chưa tách khỏi nhóm / chưa đủ… | cùng cảnh quay: gg5 | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 4,4 | light | mixed | other | 34 s / 24 cắt | icon Procreate, nhân vật bé gái | 8 |
| tt8 | TikTok | Learn how to color through COLOR … | chưa tách khỏi nhóm / chưa đủ… | — | pov-hand-on-ipad | demo-first | feature-demo | hands-only | 0,0 | light | music-only | none | 34 s / 24 cắt | — | 8 |
| tt4 | TikTok | pov begin your childhood hobby in… | thấp hơn nhóm (cùng campaign) | — | pov-hand-on-ipad | pov-scenario | creative-hobby | hands-only | 0,0 | light | music-only | none | 15 s / 8 cắt | nhân vật dạng tiên (chưa chắc) | 7 |
| gg3 | Google UAC | My fav time of the day #coloring … | cao hơn nhóm (cùng campaign) | — | pov-hand-on-ipad | visual-satisfying | relax-calm | hands-only | 3,7 | light | mixed | none | 29 s / 27 cắt | — | 8 |
| gg1 | Google UAC | lets color with me girls #colorin… | chưa tách khỏi nhóm / chưa đủ… | cùng cảnh quay: mt1 | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 3,4 | light | mixed | none | 25 s / 21 cắt | icon Procreate | 8 |
| gg2 | Google UAC | My dreamy night 💗✨ #night #dream … | chưa tách khỏi nhóm / chưa đủ… | — | vlog-lifestyle | pov-scenario | sleep-routine | hands-only | 2,6 | heavy | mixed | none | 27 s / 19 cắt | logo COACH | 8 |
| gg4 | Google UAC | Nurture your creativity, one colo… | chưa tách khỏi nhóm / chưa đủ… | — | pov-hand-on-ipad | curiosity-gap | creative-hobby | hands-only | 0,0 | heavy | voiceover + lời thoại | none | 33 s / 19 cắt | hình tô giống nhân vật bản quyền | 8 |
| gg5 | Google UAC | POV: turn your ME TIME mode on #v… | chưa tách khỏi nhóm / chưa đủ… | cùng cảnh quay: tt7 | pov-hand-on-ipad | pov-scenario | relax-calm | hands-only | 4,4 | light | music-only | none | 34 s / 25 cắt | icon Procreate, nhân vật bé gái | 8 |
| gg6 | Google UAC | Lets color with me at late night … | thấp hơn nhóm (cùng campaign) | — | pov-hand-on-ipad | pov-scenario | creative-hobby | hands-only | 2,5 | light | asmr-sfx | none | 32 s / 24 cắt | icon Procreate (chưa kiểm), nhân vật bé gái | 8 |

Khung hình dẫn chứng (208 ảnh, 7–10 khung mỗi video chọn theo thời điểm; nhãn giây trong tên file lệch tới +0,5 s so với giờ thật) lưu ở `products/AA/Audited/ua/creative_frames_AA_2026-01-01_2026-11-10/`; hồ sơ đầy đủ (hook 0–3 giây, chữ trên màn hình, lời thoại, cờ an toàn thương hiệu, ghi chú sửa sau kiểm) ở `creative_eval_AA_content_profiles_*.csv`. Bản video lưu là bản bài đăng; nhãn âm thanh suy từ transcript và phổ âm, chưa nghe trực tiếp.

### F. Dữ liệu

**F.1 Cờ chất lượng dữ liệu**

| # | Network | Mức | Vấn đề | Bằng chứng | Cách xử lý trong báo cáo |
|---|---|---|---|---|---|
| F01 | Meta | cao | File chi tiêu Meta đang TRÙNG dòng | 101 dòng = 9.351.443 ₫ (5,5% chi thô) và 251 install; file chi tiêu thô 171.517.194 ₫ / 4.950 install; sau loại dòng trùng 162.165.751 ₫ / 4.699 install | Báo cáo này loại dòng trùng trước khi tính; KHÔNG sửa file chi tiêu. Cần dựng lại file chi tiêu Meta (meta_ads_pull.py --drop-orphans) rồi chạy clean_paid_ads.py — việc riêng |
| F02 | Meta | trung bình | Nhãn nền tảng (platform) trống ở 12% chi | 128 dòng / 19.496.915 ₫ (08/09→06/10, các campaign _anhdm_) | Lấy nhãn platform từ file placement của campaign (nguồn breakdown thật), không suy từ tên; còn 0 ₫ không rõ |
| F03 | Meta | trung bình | Chỉ số video theo ngày (hook 3s, giữ chân) chỉ có từ 22/09/2026 | meta_creative_daily: 22/09→10/11; snapshot tháng không có hook (hook_rate = 0) | Bảng creative ghi trống ô hook/hold thay vì 0; nội dung đọc từ khung hình + đường cong giữ chân live |
| F04 | Meta | trung bình | Một "tên ad" có thể là nhiều video | Chó sofa = 7 video, Thỏ xem phim = 5 video… (cột n_videos) | Mỗi hồ sơ ghi chi của video đại diện và chi của tên ad ở US; không suy ra cho cả tên ad |
| F05 | TikTok | cao | Install cấp ad chỉ là một phần install của campaign | cấp ad thấy 56,5% install của campaign install tới 07/11 (đọc live 10/11); phần còn lại chỉ ghi nhận ở cấp campaign | Chỉ xếp hạng TRONG cùng campaign; không dùng CPI cấp ad làm CPI tuyệt đối; CPI tháng lấy từ cấp campaign (tổng install) |
| F06 | TikTok | thấp | Cấp ad thiếu 2 ad đã bị xoá | 426.446 ₫ ngày 22–24/09 (2 ad "Naomii" UK/AU, 0 install; TikTok báo trạng thái hiện tại AD_STATUS_DELETE) | Nêu ở Note; không ảnh hưởng xếp hạng |
| F07 | TikTok | cao | File chi tiêu TikTok cũ: install thấp hơn số đọc trực tiếp, thiếu dòng trước 01/04 | T10: 977 (file chi tiêu) so với 1.247 (số tổng đọc trực tiếp cấp campaign, 10/11); cột conversion của file chỉ gồm phần install iOS ghi nhận muộn từ 15/10 và chưa đủ, trước 15/10 không có; T9: 311 so với 603; file không có 4.984.270 ₫ chi trước 01/04 | Bảng tháng dùng số tổng đọc trực tiếp cấp campaign; báo cáo tháng 10 (02/11) đã dùng 977 từ file cũ nên CPI TikTok T10 của báo cáo đó cao hơn; không sửa báo cáo cũ |
| F08 | TikTok | thấp | File placement/geo kỳ 01/04→22/10 hỏng (đọc không được) | tiktok_placement_daily_AA_2026-04-01_2026-10-22.csv lỗi mã hoá nhị phân | Bỏ file hỏng; ghi pangle_share từ các file đọc được |
| F09 | Google UAC | cao | asset_performance thiếu 6,83% (63 ngày partial) và chi asset không cộng được | sổ độ phủ: gap_pct 6,83, reportable=false; ngày 17–29/09 và 20–23/10 thiếu; Σ chi asset / chi campaign theo campaign từ 0,31× đến 1,00× | Bảng asset chỉ báo ratio + nhãn Google; nhãn "Chắc/Gợi ý" tính trong campaign |
| F10 | Google UAC | cao | "Conversion" của Google = sự kiện Firebase first_open, không phải lượt cài ở store | 69 action: chỉ 2 action vừa ENABLED vừa primary vừa included (Firebase First open Android 7135493426, iOS 7135493732; lookback click 30 ngày); 17 action khác có include=False | Gọi là first_open; không xếp hạng chéo thị trường; không so với network khác |
| F11 | Google UAC | trung bình | Không có chi nào sau 23/10/2026; cả 28 campaign đều PAUSED | campaign_daily: ngày chi cuối 2026-10-23; campaign_settings (đọc 10/11): 28/28 PAUSED | Chỉ ghi điều kiện bật lại, không đề xuất tăng/giảm |
| F12 | AppLovin | trung bình | Dữ liệu AppLovin chỉ từ 14/10/2026 và asset không có conversion | API chỉ giữ 45 ngày; applovin_asset_daily không có cột conversions; ngày theo UTC | Chỉ có IPM/CPI ở mức creative set; asset chỉ có chi/CTR |
| F13 | Singular | trung bình | Singular chỉ có AA từ 13/10; Facebook báo lỗi đăng nhập; không có chiều creative | singular_campaign_daily_AA.csv: 13/10→09/11; nguồn Facebook/TikTok iOS phần lớn doanh thu 7 ngày = 0 (không gán được doanh thu cho install) | Mục 3.7 chỉ ghi phần có nguồn |
| F14 | Tất cả | trung bình | Install ghi nhận trễ; ngày 08–10/11 chưa chốt | Meta 10/11 file creative lệch +15,7% so file chi tiêu (ngày chưa đóng); TikTok install được cập nhật muộn; Google first_open lookback 30 ngày | Verdict tính tới 07/11; ba ngày cuối chỉ để xem xu hướng |
| F15 | Meta | thấp | Chi ngoài danh sách thị trường đã khai của AA | 3.407.819 ₫ (2,1% chi Meta) ở SG/PH/ID/…; Google: ID Android 7,3% chi và 40,0% first_open; AppLovin IE | Tách khối riêng, không đưa vào xếp hạng; báo Leader khai thêm thị trường nếu muốn phân tích |
| F16 | Tất cả | thấp | Nhiều phiên cùng ghi vào cây dữ liệu; file Q4/2025 xuất hiện 08:39 hôm nay | git status cây AA có file M/?? không do phiên này tạo | Chụp md5 đầu vào (creative_eval_AA_inputs_manifest) lúc chạy; kiểm lại cuối phiên |

**F.2 Đối soát giữa các nguồn**

| Network | Phép đối soát | A | B | A so B | Kết luận |
|---|---|---:|---:|---:|---|
| Meta | File chi tiêu thô vs đã loại dòng trùng (chi) | 171.517.194 | 162.165.751 | 5,77% | đã xử lý |
| Meta | File chi tiêu thô vs đã loại dòng trùng (install) | 4.950 | 4.699 | 5,34% | đã xử lý |
| Meta | Meta creative_daily vs file chi tiêu (đã loại dòng trùng) — theo ngày | 75.168.690 | 74.967.969 | 0,27% | đạt (≤0,5%) — trừ ngày 10/11 là ngày chưa đóng |
| Meta | Meta placement vs file chi tiêu (đã loại dòng trùng) — theo ngày | 162.377.895 | 162.165.751 | 0,13% | đạt (≤0,5%) — trừ ngày 10/11 là ngày chưa đóng |
| TikTok | Chi cấp ad vs cấp campaign (campaign install, 01/01–07/11) | 98.986.958 | 99.413.404 | -0,43% | đạt (≤0,5%) |
| TikTok | Install cấp ad vs conversion cấp campaign | 1.514 | 1.519 | -0,33% | đạt |
| TikTok | Install cấp ad vs install TỔNG cấp campaign | 1.514 | 2.681 | -43,53% | LỆCH CÓ GIẢI THÍCH |
| Google UAC | Chi cấp ad vs cấp campaign (2026) | 55.316.731 | 55.316.731 | -0,00% | đạt (≤0,5%) |
| Google UAC | Tổng chi phân bổ theo asset vs cấp campaign (2026) | 52.482.523 | 55.316.731 | -5,12% | KHÔNG CỘNG ĐƯỢC |
| AppLovin | Chi creative set vs cấp campaign | 959,90 | 959,90 | 0,00% | đạt (≤0,5%) |
| AppLovin | Chi asset vs campaign | 1.860 | 959,90 | 93,77% | KHÔNG CỘNG ĐƯỢC |
| AppLovin | Install Singular vs AppLovin (14/10→09/11, cùng cửa sổ; Singular từ 13/10) | 358,00 | 364,00 | -1,65% | đối chiếu chéo (T2) |

**F.3 Proxy chất lượng user (Singular, cấp campaign, USD)** — dòng có ≥ 30 install đủ chín 7 ngày (≤ 02/11); không so giữa nguồn:

| Nguồn (Singular) | Nền tảng | Campaign | Khoảng dữ liệu có | Install trong khoảng đó | Install đủ chín 7 ngày (≤ 02/11) | Doanh thu 7 ngày ÷ install |
|---|---|---|---|---:|---:|---:|
| AppLovin | iOS | US_AA_ios_huonglnq_19/10 | 19/10–09/11 | 271 | 185 | 2,84 USD |
| AppLovin | iOS | US_AA_ios_huonglnq_15/10 | 15/10–27/10 | 84 | 84 | 1,29 USD |
| Facebook | iOS | US_AA_ios_anhdm_22/9 | 28/10–09/11 | 137 | 61 | 1,13 USD |
| Facebook | iOS | US_AA_ios_huonglnq_26/10 | 28/10–09/11 | 94 | 61 | 0,00 USD |
| Facebook | iOS | Test creative_AA_ios_huonglnq_15/… | 28/10–09/11 | 103 | 41 | 0,00 USD |

### G. Đề xuất đầy đủ (chỉ camp đang chạy, đúng quyền nhóm camp)

**G.0 Số đo camp đang chạy** (last7 = 01–07/11; last14 = 25/10–07/11; AppLovin theo USD, ngày UTC):

| Network | Campaign đang chạy | Nhóm quyền | Chi 01–07/11 | Install 01–07/11 | CPI last7 | CPI last14 (25/10–07/11) |
|---|---|---|---:|---:|---:|---:|
| Meta | US_AA_ios_claude_10/11_Cuteanimal | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| Meta | US_AA_ios_claude_10/11_Christmas | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| Meta | US_AA_ios_claude_10/11_Otherstyles | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| Meta | US_AA_ios_claude_9/11 | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| Meta | US_AA_ios_claude_5/11 | claude | 1,14 tr ₫ | 14 | 81.357 ₫ | 81.357 ₫ |
| Meta | US_AA_ios_claude_2/11 | claude | 1,81 tr ₫ | 23 | 78.702 ₫ | 78.702 ₫ |
| Meta | US_AA_ios_huonglnq_26/10_IGreel | khac | 1,65 tr ₫ | 38 | 43.308 ₫ | 45.219 ₫ |
| Meta | US_AA_ios_anhdm_22/9 | anhdm | 2,79 tr ₫ | 57 | 48.949 ₫ | 45.786 ₫ |
| TikTok | US_AA_ios_claude_9/11_colorpeek | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| TikTok | US_AA_ios_claude_9/11 | claude | 0,00 tr ₫ | 0 | — ₫ | — |
| TikTok | US_AA_ios_huonglnq_6/11 | khac | 0,57 tr ₫ | 16 | 35.793 ₫ | 35.793 ₫ |
| TikTok | US_AA_ios_claude_4/11 | claude | 1,40 tr ₫ | 44 | 31.824 ₫ | 31.824 ₫ |
| TikTok | US_AA_ios_huonglnq_3/11 | khac | 1,59 tr ₫ | 23 | 69.053 ₫ | 69.053 ₫ |
| TikTok | US_AA_ios_huonglnq_26/10 | khac | 2,50 tr ₫ | 91 | 27.504 ₫ | 30.285 ₫ |
| AppLovin | US_AA_ios_huonglnq_19/10 | applovin | 174,80 USD | 90 | 1,94 USD | 2,25 USD |

**G.1 Đề xuất**

| # | P | Network | Loại | Campaign (nhóm quyền) | Hành động | Căn cứ (số + n) | Metric kỳ vọng · mốc đo | Điều kiện bác bỏ |
|---|---|---|---|---|---|---|---|---|
| R1 | P2 | Meta | Campaign | US_AA_ios_anhdm_22/9 (nhóm anhdm, ACTIVE, chạy từ 22/09) (`_anhdm_` (chỉ ngân sách và bật/tắt)) | Giữ ngân sách ở mức hiện tại (400.000 ₫/ngày theo status), không tăng, không giảm; không tắt campaign. | Mốc Meta = CPI gộp 14 ngày camp US không-_claude_ 47.949 ₫ (n = 393; 18.844.135 ₫ / 99.972 impr). last7 CPI 48.949 ₫ = 102,1% mốc (n = 57; 2.790.079 ₫ / 17.001 impr); last14 45.786 ₫ = 95,5% mốc (n = 151). Ngưỡng tăng ≤43.155 ₫ và ngưỡng giảm/tắt >62.334 ₫ đều chưa chạm. | CPI last7 giữ trong 43.155–62.334 ₫ với n ≥10; chi/ngày giữ ~400k ₫ · mốc: Đọc lại running_campaign_metrics ngày 17/11/2026 (cửa sổ 08–14/11) | last7 CPI ≤43.155 ₫ với n ≥10 → tăng +20% (400k → 480k ₫/ngày); last7 CPI >62.334 ₫ với n ≥10 → giảm ngân sách hoặc tắt campaign (quyền anhdm: chỉ ngân sách và bật/tắt). |
| R2 | P3 | Meta | Creative asset | US_AA_ios_anhdm_22/9 — bật/tắt quảng cáo (Thỏ xem phim, Chó sofa, Chó 2, Mèo đêm, Naomi's Collection, Thỏ ngủ, Gấu xanh, Pink house 2) (`_anhdm_` (chỉ ngân sách và bật/tắt)) | Không bật/tắt quảng cáo nào theo số hiện có. `Thỏ xem phim` chiếm 96% chi của camp 01–07/11 (2,69 / 2,79 triệu ₫; 57 install = toàn bộ install của camp), giữ nguyên (chỉ số vs nền cùng tuần của tên ad ở US 1,074 [0,999–1,154]; IPM tuần 02/11 là 3,19 so với 3,32 của phần còn lại cùng tuần). `Chó sofa` trong camp chi 76.549 ₫ (2,7%), 0 install; hai tuần gần nhất của tên ad (mọi campaign) thấp hơn nền: tuần 26/10 chỉ số 0,40 (1 install), tuần 02/11 chỉ số 0,58 (5 install), n nhỏ nên chưa kết luận. 6 quảng cáo còn lại là [immaterial] (0–21 install, 138–4.465 impression mỗi ad) nên không kết luận. | meta_creative_lifetime, meta_creative_weekly, meta_creative_daily · camp `anhdm_22/9` 01–07/11: chi 2.790.079 ₫, 57 install; `Thỏ xem phim` 2.686.541 ₫ (96,3%), 57 install; `Chó sofa` 76.549 ₫ (2,7%), 0 install. Tên ad `Chó sofa` (mọi campaign) 01–07/11: chi 558.317 ₫, trong đó 424.796 ₫ ở `claude_5/11` (ad set tắt ngày 10/11), 76.549 ₫ ở `anhdm_22/9`, 56.972 ₫ ở campaign test; 731 install, 276 có nền; tuần 26/10 chỉ số 0,40 (1 install), tuần 02/11 0,58 (5 install). Chó 2 21 install / 4.465 impr; Mèo đêm 16 / 2.944; Naomi's Collection 2 / 1.194; Thỏ ngủ 2 / 1.602; Gấu xanh 0 / 294; Pink house 2 1 / 138. | Tuần 09/11: IPM `Thỏ xem phim` ≥ IPM các creative khác cùng tuần (tỉ số ≥ 1,0; tuần 02/11 = 0,96); chỉ số tuần của `Chó sofa` ≥ 1,0 · mốc: Đọc meta_creative_weekly tuần 09/11 và 16/11 | Tỉ số IPM `Thỏ xem phim` ÷ IPM các creative khác < 1,0 liên tiếp 2 tuần với ≥ 30 install mỗi tuần và không có cờ đổi cơ cấu placement → tắt quảng cáo; `Chó sofa` chỉ số tuần < 1,0 liên tiếp 2 tuần (09/11, 16/11) với cộng dồn ≥ 30 install có nền → tắt, chưa đủ 30 install thì giữ; hoặc quảng cáo nào đạt ≥ 30 install với khoảng tin cậy của chỉ số nằm hoàn toàn dưới 1,0 → tắt. |
| R3 | P2 | Meta | Campaign | US_AA_ios_huonglnq_26/10_IGreel (nhóm khác, ACTIVE, từ 26/10, 13 ngày) (nhóm còn lại) | Giữ ngân sách 400.000 ₫/ngày (không tăng ở lần đọc này); chưa đạt điều kiện tăng +20%. | last7 CPI 43.308 ₫ = 90,3% mốc 47.949 ₫ (n = 38; 1.645.715 ₫ / 7.162 impr; IPM 5,31); ngưỡng tăng ≤ 43.155 ₫ (chênh 153 ₫). last14 CPI 45.219 ₫ (n = 48). Ngân sách đã đổi 100k → 300k (04/11) → 400k (06/11) (bản ghi T1), nên last7 chứa cả ngày trước và sau; tên campaign trùng nên số là tổng gộp hai campaign cùng tên. | CPI last7 ≤43.155 ₫ với n ≥10 ở cửa sổ 08–14/11 (toàn bộ sau lần chỉnh mức ngân sách 06/11) · mốc: Đọc lại running_campaign_metrics ngày 17/11/2026 (cửa sổ 08–14/11) | CPI last7 ≤43.155 ₫ và n ≥10 → tăng +20% (400k → 480k ₫); CPI last7 >62.334 ₫ và n ≥10 → giảm ngân sách hoặc tắt. |
| R4 | P2 | Meta | Creative asset | US_AA_ios_huonglnq_26/10_IGreel — creative Cat 2 (US) (nhóm còn lại) | Làm thêm biến thể từ `Cat 2` (giữ concept demo tính năng; Cat 2 hiện có 2 video) và chạy trong ad set IG Reel của campaign này; đo bằng chỉ số vs nền cùng tuần, không dùng IPM toàn kỳ. Đổi hook câu hỏi "How to improve your coloring pages?" thành lời mời (ví dụ "Try this brush on your next page") và bỏ khung "From this → To this": hai chỗ này trái giọng "không thành tích, không before/after" của `brand-voice.md` (mức lưu ý, giọng v1). Cảnh mở: màn hình chính chỉ có Artasy; nếu có người xuất hiện (bản gốc có người quay lưng) thì theo H1(b) và qua cổng duyệt H5. Theo bốn ràng buộc cứng của AA (y khoa/trị liệu; tôn giáo, LGBTQ+, hôn nhân; nhắm hoặc nhắc người dưới 18; nêu tên đối thủ) và các điều cấm giọng ở `brand-voice.md`. | `Cat 2`/US chỉ số vs nền 1,587 [1,134–2,162], 40 install / 6.186 impr (4 tuần so sánh); khoảng tin cậy chưa hiệu chỉnh cho 17 phép so; nhãn IPM toàn kỳ "≈ Chưa tách khỏi nhóm"; CPI 33.725 ₫; chi 7 ngày gần nhất 209.036 ₫ trong tổng last7 của campaign 1.645.715 ₫; tuần 02/11: 5 install / 872 impr (IPM 5,73). | Mỗi biến thể mới đạt ≥30 install / ≥5.000 impr và khoảng tin cậy của chỉ số cận dưới ≥1,0 · mốc: Đọc meta_creative_lifetime sau 14 ngày kể từ lúc bật biến thể (đọc lại 24/11/2026 nếu bật trước 10/11) | Biến thể có khoảng tin cậy của chỉ số nằm hoàn toàn dưới 1,0 với ≥ 30 install → tắt; `Cat 2` có khoảng tin cậy chứa 1,0 sau khi cộng dồn thêm install (≥ 80) → bỏ nhãn Winner. |
| R5 | P2 | Meta | Campaign | US_AA_ios_claude_2/11 (nhóm claude, ACTIVE; ad set Night ver còn chạy, Day ver tắt 10/11 theo T1) (`_claude_`) | Giữ nguyên, không tắt và không tăng ngân sách ở lần đọc này (camp mới tạo lại 02/11, 6 ngày dữ liệu <7 ngày = đang học). | last7 CPI 78.702 ₫ = 164,1% mốc (n = 23; 1.810.142 ₫ / 8.566 impr; IPM 2,685 so với mốc 3,931). Vượt ngưỡng 130% (62.334 ₫) nhưng chưa đủ 7 ngày. Bản ghi T1: ngân sách ad set Night ver 150k → 300k ngày 06/11 (bản ghi T1); ngày 10/11 ad set Day ver và quảng cáo 2910_bear-beanbag-laptop-2 bị tắt. | CPI last7 giảm về ≤62.334 ₫ với n ≥10 ở cửa sổ 08–14/11 · mốc: Đọc lại running_campaign_metrics ngày 17/11/2026 (cửa sổ 08–14/11, ≥7 ngày chạy) | last7 CPI >62.334 ₫ với n ≥10 ở lần đọc 17/11 → tắt campaign (ngưỡng cố định của nhóm claude); CPI ≤43.155 ₫ với n ≥10 → tăng +20%. |
| R6 | P3 | Meta | Campaign | US_AA_ios_claude_5/11 (nhóm claude, ACTIVE nhưng số quảng cáo đang chạy = 0; 2 ad set bị tắt ngày 10/11 theo bản ghi T1) (`_claude_`) | Không tăng, không tắt thêm; giữ trạng thái hiện tại (không có ad chạy). Chỉ bật lại ad set khi có kế hoạch đổi creative mới (quyền đổi creative của nhóm claude). | last7 CPI 81.357 ₫ = 169,7% mốc (n = 14; 1.138.994 ₫ / 5.420 impr; IPM 2,583) trên 3 ngày dữ liệu (05–07/11) → đang học, không kết luận. Các quảng cáo trong camp (Thỏ xem phim, Chó sofa, Croissant, Mèo đêm, Thỏ ngủ, Brush) cũng chạy ở campaign khác; Chó sofa trong camp tuần 02/11 = 5 install / 2.581 impr. | Nếu bật lại: CPI last7 ≤62.334 ₫ với n ≥10 và ≥7 ngày chạy · mốc: Đọc running_campaign_metrics ngày 17/11/2026 | Khi đã bật lại, last7 CPI >62.334 ₫ với n ≥10 và ≥7 ngày chạy → tắt campaign. |
| R7 | P3 | Meta | Campaign | US_AA_ios_claude_9/11 và US_AA_ios_claude_10/11_Cuteanimal / _Christmas / _Otherstyles (nhóm claude, ACTIVE, tạo 09–10/11) (`_claude_`) | Không có đề xuất tăng/giảm/tắt: 4 camp chưa có chi tới 07/11 (last7 = 0 ₫ / 0 impr / 0 install) và đang học (ngày 1–2). Giữ ngân sách 100.000 ₫/ngày mỗi camp. | running_campaign_metrics · last7 và last14 = 0 cho cả 4 camp; status_campaigns · ngân sách ngày 100.000 ₫, số quảng cáo đang chạy 3 / 19 / 10 / 5; bản ghi T1: tạo ngày 09/11 và 10/11. | ≥7 ngày chạy và ≥10 install mỗi camp trước khi so với mốc · mốc: Đọc lại running_campaign_metrics ngày 20/11/2026 (cửa sổ 13–19/11, camp 9/11 đủ 7 ngày từ 16/11; camp 10/11 đủ 7 ngày từ 17/11) | last7 CPI >62.334 ₫ với n ≥10 và ≥7 ngày chạy → tắt camp; ≤43.155 ₫ với n ≥10 → tăng +20%. |
| R8 | P2 | TikTok | Campaign | US_AA_ios_huonglnq_26/10 (ACTIVE, nhóm khác) (nhóm còn lại) | Giữ ngân sách hiện tại 500.000 ₫/ngày (ngân sách ngày từ 06/11), chưa tăng và chưa giảm. Đo lại sau 14/11 bằng last7 (08–14/11): nếu CPI ≤ 24.754 ₫ (90% × 27.504) và n ≥10 install → tăng +20% so với chi/ngày gần nhất (≈ 496.474 ₫ ngày 07/11 → ≈ 596.000 ₫); nếu CPI > 35.755 ₫ (130% × 27.504) với n ≥10 → giảm 20% hoặc tắt. | running_campaign_metrics · TikTok · US_AA_ios_huonglnq_26/10 · last7 01–07/11: chi 2.502.853 ₫, 18.805 imp, 91 install (install tổng cấp campaign), CPI 27.504, IPM 4,84; last14 CPI 30.285 (161 install). Mốc TikTok = last7 của chính camp nên không có mốc độc lập để chấm 90%/130% trên chính cửa sổ này; last7/last14 = 90,8% (không ≤90%, chỉ để tham khảo). last7 (01–07/11) chứa các lần chỉnh mức ngân sách theo bản ghi T1: 04/11 300.000 → 500.000 rồi 500.000 → 300.000 ₫, 06/11 300.000 → 500.000 ₫, cộng một lệnh Enabled → Paused ngày 02/11 cùng tên campaign; tên campaign trùng nên chưa chắc mọi lệnh thuộc đúng campaign này; số last7 trộn trước/sau. | CPI cấp campaign (install tổng) last7 08–14/11 ≤ 24.754 ₫ với ≥10 install thì kích hoạt +20%; IPM campaign ≥ 4,84 · mốc: 14/11 (last7 08–14/11, cắt install ghi trễ ngày 12–14/11 khi đọc lại ngày 17/11) | CPI last7 08–14/11 > 35.755 ₫ với ≥10 install hoặc <10 install (khi đó 'chưa đủ mẫu', không tăng); hoặc tên 26/10 trộn hai campaign làm last7 lệch khi dòng PAUSED có thêm chi (kiểm status_campaigns ngày 14/11). |
| R9 | P2 | TikTok | Creative asset | US_AA_ios_huonglnq_26/10 (ACTIVE, nhóm khác) (nhóm còn lại) | Giữ Spark `polka dots` (i:7700805531606191367; 58,0% chi) vì kết quả, nhưng không dùng caption của nó làm mẫu: caption có "perfectionism… Zero uneven dots… dopamine hit" trái giọng không làm đúng/làm đẹp. **Tắt Spark i:7700437779540430087** (caption "The best 5-minute study reset your brain actually needs…": hướng học sinh/sinh viên và hứa tác dụng lên tinh thần; 169.781 ₫, 2 install, nhãn Gợi ý: thấp hơn nhóm) và **tắt Spark i:7639005429615381781** ("If you’re trying to heal yourself… try this app": ngôn ngữ trị liệu, ràng buộc cứng; ngừng chi từ 30/10 nhưng vẫn ở trạng thái bật). Đơn vị [immaterial] còn lại giữ nếu caption qua checklist. Thêm 2–3 Spark mới để có đơn vị so cùng nhóm. Mỗi Spark mới qua checklist thương hiệu trước khi gắn: caption và hashtag không dùng "therapy/heal" hay lời hứa cải thiện sức khoẻ; 5 giây đầu không icon hoặc nhãn bên thứ ba, không thuốc lá/rượu; không nhân vật trẻ em làm chủ thể; không người dưới 18; không nêu tên đối thủ. Caption của 50 đơn vị trong 6 campaign TikTok đang chạy đã quét theo từ khoá (Phụ lục B.6): 4 đơn vị bị gắn cờ. | tiktok_unit_campaign · 26/10 · i:7700805531606191367: 73 install cấp ad/23.072 imp, IPM 3,164 (khoảng tin cậy 2,517–3,976), rel 1,365, Chắc: cao hơn nhóm; ipm_campaign 2,318; 32 đơn vị còn lại cộng lại 37 install/24.388 imp | IPM cấp ad của mỗi đơn vị mới ≥ IPM campaign 2,318 với ≥5.000 imp mỗi đơn vị; nhãn Chắc/Gợi ý trong cùng campaign · mốc: 14/11 và 21/11 (mỗi đơn vị mới đủ ≥5.000 imp) | Đơn vị mới IPM cấp ad < 1,0 sau ≥5.000 imp, hoặc IPM ÷ IPM campaign của i:7700805531606191367 xuống <1,0 (khoảng tin cậy chứa 1) ở last7 08–14/11. |
| R10 | P3 | TikTok | Campaign | US_AA_ios_claude_4/11 (ACTIVE, _claude_ trên TikTok) (nhóm còn lại (camp `_claude_` trên TikTok)) | Camp mới, 4 ngày dữ liệu (04–07/11) <7 ngày: đang học, chưa kết luận tăng/tắt. Giữ ngân sách 500.000 ₫/ngày. Tại 14/11 chấm tạm last7 08–14/11 so với last7 hiện tại 31.824 ₫: ≤28.641 (90%) và n ≥10 → +20% (≈ 496.691 ₫ ngày 07/11 → ≈ 596.000); >41.371 (130%) và n ≥10 → giảm 20% hoặc tắt. Mốc này là tạm vì last7 gốc mới có 4 ngày. | running_campaign_metrics · TikTok · US_AA_ios_claude_4/11 · last7: chi 1.400.251 ₫, 8.727 imp, 44 install (install tổng cấp campaign), CPI 31.824, IPM 5,04; status_campaigns ngân sách ngày 500.000 ₫; chi/ngày 05–07/11 402.349 ₫ (bảng t1_impact_3d) | CPI last7 08–14/11 so với 31.824 ₫ (n ≥10 install) · mốc: 14/11 (đủ 7 ngày dữ liệu cắt) | <10 install trong last7 08–14/11 (chưa đủ mẫu) hoặc camp chạy chồng thay chỉnh mức ngân sách/creative trong ±3 ngày (cờ chồng thay đổi). |
| R11 | P3 | TikTok | Creative asset | US_AA_ios_claude_4/11 (ACTIVE) (nhóm còn lại (camp `_claude_` trên TikTok)) | Campaign chỉ có 1 đơn vị (Spark i:7699296391285181703, 100% chi): giữ; bổ sung thêm Spark/upload để có nhóm so sánh trong campaign (hiện IPM ÷ IPM campaign = 1,0 do không có đơn vị khác). | tiktok_unit_campaign · US_AA_ios_claude_4/11 · campaign chỉ có 1 đơn vị; 36 install cấp ad/8.727 imp; IPM 4,125 (khoảng tin cậy 2,981–5,705); cùng đơn vị ở 26/10: 6 install/1.791 imp, IPM 3,350 (Chưa đủ mẫu) | ≥3 đơn vị trong campaign, mỗi đơn vị ≥3.000 imp để gán nhãn · mốc: 14/11 | Đơn vị mới không đạt 3.000 imp sau 7 ngày (Smart+ phân bổ chi dồn vào đơn vị cũ). |
| R12 | P3 | TikTok | Campaign | US_AA_ios_claude_9/11 và US_AA_ios_claude_9/11_colorpeek (ACTIVE) (nhóm còn lại (camp `_claude_` trên TikTok)) | Chưa đề xuất: last7 và last14 = 0 trong cửa sổ ≤07/11 (camp bật 09/11 14:xx; chi ghi nhận 09–10/11: 336.835 ₫ và 182.125 ₫, ngày chưa chốt). Giữ ngân sách 200.000 ₫/ngày mỗi camp; đo lại ngày 16/11 (đủ 7 ngày). | running_campaign_metrics · TikTok · 2 camp · last7: chi 0, impression 0, install 0; status_campaigns · chi 2026 (₫) 336.835 / 182.125, ngân sách ngày 200.000; t1_changes_unified (bản ghi T1 ngày 09/11). | CPI last7 09–15/11 với ≥10 install; chưa có mốc · mốc: 16/11 | Chi/ngày đo được >200.000 ₫ hoặc 0 install trong 7 ngày. |
| R13 | P3 | TikTok | Campaign | US_AA_ios_huonglnq_6/11 (ACTIVE, nhóm khác) (nhóm còn lại) | 2 ngày dữ liệu (06–07/11): đang học, không kết luận tắt/mở rộng. Ngân sách đặt ở ad group (campaign-level = 0, ad group Top3_CPI_thap và Top3_CTR_cao chưa có dòng ngân sách trong dữ liệu): chưa đổi; đo lại 13/11. | running_campaign_metrics · TikTok · US_AA_ios_huonglnq_6/11 · last7: chi 572.687 ₫, 4.589 imp, 16 install (install tổng cấp campaign), CPI 35.793, IPM 3,49; status_campaigns ngân sách ngày 0 | CPI last7 06–12/11 với ≥10 install (mốc = last7 của chính camp sau 7 ngày) · mốc: 13/11 | <10 install sau 7 ngày → vẫn chưa đủ mẫu. |
| R14 | P3 | TikTok | Creative asset | US_AA_ios_huonglnq_3/11 (ACTIVE, nhóm khác; tên gộp 2 campaign) (nhóm còn lại) | Giữ Spark i:7702292439675047174 ('Which one is your most used?🤭…') trong campaign ACTIVE (suy từ khớp chi: dòng ACTIVE = 2 Spark); chưa đề xuất tăng/giảm ngân sách do 5 ngày dữ liệu và last7 trộn hai campaign cùng tên. | tiktok_unit_campaign · US_AA_ios_huonglnq_3/11 · i:7702292439675047174: 12 install cấp ad/4.705 imp, IPM 2,550, rel 2,434 (so với IPM gộp 1,048), Gợi ý: cao hơn; running_campaign_metrics last7 CPI 69.053 ₫ (23 install, 1.588.225 ₫, gộp hai dòng) Trạng thái ở Phụ lục B.1 ("đã tắt") đọc theo tên campaign trùng hai campaign; R14 suy dòng đang chạy từ khớp chi. | IPM cấp ad ≥ 2,0 với ≥6.000 imp; nhãn so với nhóm chỉ gồm Spark của dòng ACTIVE · mốc: 14/11 | IPM cấp ad <1,0 ở ≥6.000 imp, hoặc dòng ACTIVE có thêm đơn vị upload làm nhóm so sánh đổi. |
| R15 | P2 | AppLovin | Campaign | US_AA_ios_huonglnq_19/10 (AppLovin) | Giữ ngân sách hiện tại (chi TB last7 $24,97/ngày ≈ 643.500 ₫/ngày), không tăng, không giảm. Mốc = last7 của chính camp (không có mốc độc lập): ngưỡng tăng ≤ $1,75 (90% × $1,94), ngưỡng giảm > $2,52 (130%). CPI theo từng ngày (UTC) 01–09/11: 2,08 · 1,81 · 1,85 · 2,09 · 1,91 · 2,80 (9 install) · 1,45 (07/11; 17 install) · 2,74 (9 install) · 2,18 (10 install). Chỉ ngày 07/11 chạm điều kiện tăng +20% (≈ $29,96/ngày) theo chữ quy tắc; hai ngày liền kề cao hơn $2,70 nên một ngày chưa đủ để tăng — đề xuất giữ, Leader có thể áp đúng chữ quy tắc nếu muốn. Không ngày nào đạt điều kiện giảm với ≥ 10 install (06/11 và 08/11 chỉ 9 install: chưa đủ mẫu). Camp chạy 22 ngày, ngoài giai đoạn học. | running_campaign_metrics last7 (01–07/11): chi $174,80 · 90 install · 3.563 impr · CPI $1,94 · IPM 25,26; last14 (25/10–07/11): $466,46 · 207 install · CPI $2,25. Chuỗi theo ngày tính lại từ `applovin_campaign_daily_usd_AA.csv` (Raw Data/UA/Paid Ads/AppLovin, ngày UTC). 08–09/11 (ngoài cửa sổ kết luận, có thể còn ghi nhận trễ): $46,52 · 19 install · CPI $2,45 = 126% last7 (T2, hiệu hai bảng). | CPI last7 mới ∈ [$1,75; $2,52] với ≥ 10 install; chi/ngày giữ ≈ $25 · mốc: 17/11/2026 trên cửa sổ 08–14/11 (UTC, bỏ 3 ngày cuối), n install phải ≥ 10 | ≥ 2 ngày liên tiếp có CPI ngày ≤ $1,75 với ≥ 10 install → tăng +20%; CPI ngày > $2,52 với ≥ 10 install và ngân sách > $10/ngày → giảm. |
| R16 | P3 | AppLovin | Creative asset | US_AA_ios_huonglnq_19/10 · set 19/10_Thỏ gấu · ô VIDEO_GRAPHIC (AppLovin) | Đổi phần graphic (ảnh) của set Thỏ gấu, ví dụ dùng lại ảnh đang chạy ở set Animal (asset 72890956, ô VG IPM 25,95), giữ nguyên video và các ô khác của set. Mức Gợi ý, chưa hiệu chỉnh cho nhiều phép so (1 trong 12). Không tắt cả set (set Thỏ gấu không tách khỏi nhóm: IPM 17,73, p = 0,112). Ảnh hiện gắn với Thỏ gấu × VG không nối được từ bảng (không có cột asset → set), cần chọn trên giao diện set. Trước khi dùng lại asset 72890956 hoặc ảnh mới: xem ảnh thật và qua cổng duyệt H5 (không logo hay nhãn bên thứ ba, không chữ trị liệu, không nhân vật trẻ em, không mã giảm giá tên người, không thuốc lá/rượu). | Ô Thỏ gấu × VG: IPM 13,76 (25 install / 1.817 imp), CPI $3,87, chi $96,84 = 12,7% chi camp; phần còn lại của camp IPM 21,90 (251 / 11.460), p = 0,021, nhãn "Gợi ý: thấp hơn nhóm" (1 trong 12 phép so, ngưỡng hiệu chỉnh 0,004 không đạt). Cùng set, ô VIDEO_PLAY IPM 24,42 (40 / 1.638). | IPM ô VG của Thỏ gấu ≥ 18 (≥ 80% IPM phần còn lại của camp 21,90) với ≥ 10 install ở phần chạy sau đổi · mốc: 24/11/2026 (≈ 8 ngày chạy ở tốc độ ~1,25 install/ngày của ô), đủ ≥ 10 install sau đổi | IPM ô sau đổi < 13,76 với ≥ 10 install, hoặc IPM của ô cũ so với phần còn lại có p > 0,05 khi số liệu cộng dồn tăng (khi đó mức thấp ban đầu là dao động) |
| R17 | P3 | AppLovin | Creative asset | US_AA_ios_huonglnq_19/10 · loại PLAY (playable đứng riêng) (AppLovin) | Giữ nguyên, chưa tắt. Tắt (nếu cấu hình set cho phép tách ô playable-only) khi cộng dồn đạt ≥ 10 install mà CPI vẫn > $2,52 (130% last7 $1,94). Hiện n = 7 nên chưa đủ mẫu để tắt. | PLAY: 7 install/773 imp, IPM 9,06, CPI $6,31 (= 325% last7; 228% CPI lifetime camp $2,77), chi $44,16 = 5,8% chi camp, p=0,013 vs phần còn lại; từng set PLAY đều [immaterial] (Animal 0/54 $3,84; Thỏ gấu 6/544 $20,87; Winter 1/175 $19,45). | Tỉ trọng chi PLAY ≤ 5,8% và IPM PLAY ≥ 14 (≥ 2/3 IPM camp 20,79) khi đạt ≥ 10 install · mốc: 30/11/2026 hoặc khi PLAY đạt 10 install (trước nếu có) | PLAY đạt ≥ 10 install với IPM ≥ 14 (giữ) hoặc không tách khỏi phần còn lại (p > 0,05) với CPI ≤ $2,52 |
| R18 | P3 | AppLovin | Creative asset | US_AA_ios_huonglnq_19/10 · 6 playable (72876283/289/292/301/310/361) (AppLovin) | Giữ cả 6 playable; không tắt cái nào (không file nào tách khỏi nhóm ở bước redirect, p 0,153–0,888; 3–21 redirect/file). Thêm 1 biến thể playable khác ở bước chuyển sang store như một phép thử (bảng không nói phần tử nào của playable quyết định redirect, đây là giả thuyết T4 chưa kiểm). Biến thể playable mới qua cổng duyệt H5 trước khi gắn. | Phễu gộp 19/10: 4.235 unique interact/6.705 imp (63,2%), 70 unique redirect → 1,65% (95% 1,31–2,08%); lỗi hiển thị hoặc chạy 2,57% (172/6.705: black view + runtime; trần tác động ≤ 3,6 install). Ở campaign 15/10 một file v0 (ghost) 7/98 = 7,1% redirect/unique interact với n redirect = 7. | redirect/unique interact của biến thể mới > 2,08% (cận trên 95% của nền 1,65%) với ≥ 1.000 unique interact · mốc: 30/11/2026 hoặc khi biến thể đạt 1.000 unique interact | redirect/unique interact biến thể ≤ 2,08% với ≥ 1.000 unique interact |

**G.2 Camp đã tắt: chỉ nêu điều kiện bật lại** (không phải đề xuất cho camp đang chạy)

| # | Network | Campaign (không chạy từ 08/11) | Điều kiện bật lại | Căn cứ | Điều kiện bác bỏ |
|---|---|---|---|---|---|
| R19 | AppLovin | US_AA_ios_huonglnq_15/10 (không có chi 08–10/11, chi cuối 30/10) | Không đề xuất tăng/giảm. Điều kiện bật lại: có lý do kinh doanh để chạy lại, khi đó khai riêng thị trường (camp mang token US nhưng 23,9% chi rơi ở au/ca/gb/ie) và chờ ≥ 7 ngày chạy để last7 ≥ 10 install thì mới có mốc của chính camp. | Lifetime: chi $188,29 · 85 install · 4.201 imp · CPI $2,22 · IPM 20,23; phần US 50 install/2.395 imp (CPI $2,87). Chưa có last7 (không chạy sau 30/10). | last7 < 10 install sau 7 ngày chạy thì giữ nhãn 'chưa đủ mẫu' |
| R20 | AppLovin | US_AA_ios_huonglnq_14/10 (không có chi 08–10/11, chi cuối 15/10) | Không đề xuất tăng/giảm. Điều kiện bật lại: chỉ khi chạy ≥ 7 ngày với ≥ 10 install ở last7; hiện chi $8,28 ở 2 ngày (3 install/104 imp), [immaterial] và Mẫu quá nhỏ. | applovin_reconcile_campaign · chi cấp campaign 8,28; install cấp campaign 3; applovin_creative_sets Σ impressions 104 | last7 < 10 install |

Google UAC: cả 28 campaign đang PAUSED nên không có đề xuất tăng, giảm hay đổi.

### H. Creative Performance Brief (cho Copywriter — chỉ cho nhóm camp được đổi hoặc thêm creative)

Áp dụng cho: AppLovin; Meta `_claude_`; nhóm "còn lại" (Meta `US_AA_ios_huonglnq_26/10_IGreel`; TikTok `US_AA_ios_huonglnq_*` và `US_AA_ios_claude_*`). **Không áp dụng cho `_anhdm_`** (`US_AA_ios_anhdm_22/9` chỉ được chỉnh ngân sách và bật/tắt). Đây là đề xuất thử, chờ người duyệt.

**Checklist thương hiệu cho mọi creative mới** (AA: `brand-guideline.md`, `brand-voice.md`):
- *Cấm cứng:* ngôn ngữ y khoa/trị liệu ("therapy", "heal", "fix/cure/treat", cam kết ngủ ngon, hết stress, hết lo âu, tác dụng lên tinh thần); tôn giáo, LGBTQ+, hôn nhân; nhắm hoặc nhắc người dưới 18; nêu tên đối thủ trong copy.
- *Cấm giọng* (`brand-guideline.md` liệt kê cùng "Điều cấm"; `brand-voice.md` ghi là giọng v1, giả thuyết làm việc; áp như cấm khi duyệt): nhấn kỹ năng, thành tích, "làm đúng/làm đẹp", before/after kiểu thành tích; dạy đời hoặc ép buộc self-care ("bạn xứng đáng…", "đừng trì hoãn nữa"); tuyên bố độc quyền "chỉ Artasy mới…" về calm; dải cầu vồng 7 màu trên chữ, viền, nút (dùng chuyển sắc 3–4 màu ấm vàng–hồng–tím); mạng xã hội dùng giọng ngang hàng (Peer Voice), gần như không xưng "Artasy/chúng tôi".
- *Khuyến nghị* (diễn giải của báo cáo; nhân vật trẻ em theo bản nháp `brand-guideline-v2-draft.md` §6.2, chưa phát hành): không nhân vật trẻ em làm chủ thể; không logo hay nhãn bên thứ ba (kể cả nhân vật có bản quyền như mèo kiểu Hello Kitty), không thuốc lá/rượu, không mã giảm giá mang tên người. Màu và phông theo `brand-guideline.md`. Chưa kiểm luật cầu vồng 7 màu trên 26 video đã xem.

| # | Giữ / thử / bỏ | Nội dung brief | Căn cứ (số + n) | Điều kiện bác bỏ |
|---|---|---|---|---|
| H1 | Thử | Thêm định dạng ít có trong mẫu: (a) lời thoại ngắn kể trải nghiệm của người tô, giọng ngang hàng (đúng: "no plan, no pressure, just color for a bit"; sai: "Bạn xứng đáng dành thời gian cho bản thân"); (b) người tô xuất hiện hoặc kể giọng: người lớn rõ ràng (≥ 25 tuổi), có giấy phép hoặc hợp đồng sử dụng hình ảnh, không đồng phục hay bối cảnh học đường, không nội dung hướng tới học sinh, không ảnh stock người (biến thể của `Cat 2` có người quay lưng cũng theo mục này); (c) giữ cấu trúc "trang trống → tô xong" (đã có ở khoảng 18–23/26 video) nhưng thêm chữ phủ kể cảm giác ("a blank page and ten quiet minutes"); không dùng before/after, improve/better/perfect/skill | 26 video = tối đa 21 cảnh quay: 20/26 là cảnh tay + iPad; 3/26 có lời thoại (2 cảnh quay); chưa có mặt người (chỉ đoạn cuối `tt5`, khoảng 1 giây); trước/sau đã có 1 (`Cat 2`, cao hơn nền 1,59, 40 install) nhưng giọng "improve" trái `brand-voice.md` (mục 3.6, Phụ lục E) | Biến thể có khoảng tin cậy của chỉ số vs nền (Meta) hoặc IPM trong campaign (TikTok) nằm dưới 1,0 với ≥ 30 install |
| H2 | Giữ có điều kiện | Cấu trúc "trang trống → tô xong" có ở khoảng 18/26 video, cả nhóm cao hơn lẫn ngang/thấp hơn nền, nên không phải yếu tố riêng của `Chó sofa`, `CZ2`, `CMM2`. Khi làm biến thể: đánh giá từng cảnh quay trong từng campaign; cảnh mở có màn hình chính chỉ có Artasy (áp H3); chữ phủ kể trải nghiệm, không dùng "finished/complete/perfect" làm điểm nhấn thành tích (đúng: "ten quiet minutes and one little mushroom"); 13–20 lần cắt | 3 tên Meta cao hơn nền theo chỉ số vs nền (`Chó sofa` 1,61, `CZ2` 1,63, `CMM2` 1,30) đều có cấu trúc này; `CZ2` và `Thỏ xem phim` cùng cảnh quay cho 1,63 và 1,07 | Biến thể ngang hoặc thấp hơn nền sau ≥ 30 install: bỏ nhãn "giữ" |
| H3 | Bỏ | Khỏi cảnh mở của video mới: icon hoặc nhãn app vẽ bên thứ ba (che, hoặc dọn màn hình chính chỉ còn Artasy); mọi nhãn thuốc lá, rượu, logo thương hiệu bên thứ ba (kiểu COACH); mã giảm giá mang tên người đại diện. **Không bật lại và không dùng làm nguồn Spark hay biến thể hai clip `Romanticize resting` và `quit doomscrolling…`** | Icon app vẽ: 8/26 video xác nhận bằng khung (4 cảnh quay), 1 một phần, 1 chưa kiểm được; Marlboro 2/26 ở 0–2,2 giây; COACH 1/26; mã giảm giá 2/26 (mục 3.6). KB của AA chưa có chính sách quảng cáo nền tảng về thuốc lá | Người phụ trách thương hiệu xác nhận không cần bỏ icon hay logo bên thứ ba (riêng thuốc lá khuyến nghị loại hẳn) |
| H4 | Bỏ (trước khi bật lại Google) | Cấm ở mọi network: "therapy", "heal/healing", "fix/cure/treat", cam kết ngủ ngon, hết stress, hết lo âu, tác dụng lên tinh thần (ví dụ "Sleep Better Tonight", "Fall asleep in 10 minutes", "Stress Relief", "Color yourself to sleep", "Stress Less with Coloring", "This app will calm you", "Your mind finally quieting down..."). Dùng giọng kể trải nghiệm: "coloring a little page before bed", "no plan, no pressure, just color for a bit". Gỡ 7 asset đã gắn cờ và 12 asset hứa ngủ/stress; xem lại 8 asset hứa tác dụng tinh thần và chữ phủ "Let your mind breathe for a second" ở `gg3` | 7 asset gắn cờ `therapy_medical` (1.559 impression, 52 `first_open`), 12 asset có chữ "sleep" hoặc "stress" không gắn cờ (15.656 impression, 826 `first_open`), 8 asset hứa tác dụng tinh thần (3.459 impression, 111 `first_open`), trên tổng 74.638 impression của 116 asset chữ; cả 28 campaign đang PAUSED | Không có: ràng buộc cứng của AA; ngoại lệ chỉ khi người phụ trách thương hiệu ghi quyết định |
| H5 | Cổng duyệt | Mỗi Spark mới, biến thể `Cat 2`, biến thể playable và ảnh AppLovin mới qua checklist trước khi gắn: caption và hashtag không "therapy/heal" hay lời hứa tác dụng tinh thần; 5 giây đầu theo H3; chọn tranh tô không có nhân vật trẻ em hoặc nhân vật có bản quyền của bên thứ ba làm chủ thể; không người dưới 18; không nêu đối thủ; asset hình AppLovin (72890956 hoặc ảnh mới) phải xem ảnh thật trước khi dùng. Spark đang chạy: soát caption theo Phụ lục B.6 | Spark là bài đăng gốc nên caption và cảnh quay nằm ngoài kiểm soát của brief; quét 50 đơn vị của 6 campaign TikTok đang chạy gắn cờ 4 caption (`study reset your brain…` còn chi tới 07/11, `heal yourself…`, `polka dots` có "perfectionism… dopamine hit", `healthy hobby`); tiền lệ: `tt5` có Marlboro, nhân vật bé gái ở `gg5`, `tt7`, `gg6` | Không có: cổng duyệt là điều kiện bật |
