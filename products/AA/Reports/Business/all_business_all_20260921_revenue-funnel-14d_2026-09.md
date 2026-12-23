# BÁO CÁO DOANH THU & PHỄU — Toàn thị trường, 14 ngày 06–19/09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-21
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** leader-mkt (đã qua phản biện The Evil, bản này là bản sửa sau phản biện)
**Period so sánh:** PoP 23/08–05/09/2026 (14 ngày) | YoY 06–19/09/2025 (14 ngày)
**Nguồn dữ liệu:** `products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_*_Q3_2026.csv` (kéo lại 21/09/2026) · `products/AA/Raw Data/GA4/funnels/` + bộ nhớ đệm sự kiện `products/AA/Raw Data/GA4/_cache/` · `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_{gg,fb,tiktok}_cleaned.csv` · `products/AA/Raw Data/UA/Paid Ads/Google Ads/google_ads_campaign_daily_7046230935_AA_2025-01-01_2026-09-21.csv`
**Scope:** Re = IAP + Admob (Mobile và Web = 0 với AA — `revenue_scope=all`). ME = đủ 7 khoản (`cost_scope=all`); ME Booking / ME Branding / ME Tool = 0 ở cả hai kỳ. Đơn vị VND. Cửa sổ dừng ở 19/09 vì 20–21/09 chưa đủ dữ liệu doanh thu.

---

## 0. Chốt

- **Tình hình:** Re 75,63 tr (+15,3% PoP), Số đơn 282 (+13,3%); ME đủ khoản 68,39 tr (+130,5%), lãi sau chi phí 35,92 tr → 7,24 tr.
- **Nguyên nhân chính:** giá mua người dùng, không phải kinh tế đơn vị — Re/đơn +1,8%, Re/FO +6,9%, nhưng CPI US iOS theo sổ 37.221 → 83.748 VND.
- **Cần quyết:** kênh chính cho US — TikTok đang chạy ở CPI 154.321 (giảm còn 108.750 ngày 21/09), Meta bị tắt 11/09 khi CPI vừa về 46.592, Google UAC chạy đều ở 17.433.
- **Rủi ro lớn nhất:** 58,5% chi cả kỳ dồn vào 4 ngày cuối, cửa sổ mua 7 ngày chưa đóng — Me/Re 90,4% là mức trần, chưa phải số chốt.

---

## 1. Executive Summary

### US iOS

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | CPI theo sổ 37.221 → 83.748 VND (+125%); chi 21,10 tr → 39,45 tr (+86,9%) trong khi User Ads iOS 567 → 471 (-16,9%) | Kênh mới TikTok vào ở 154.321 VND/lượt, đắt gấp 8,9 lần Google UAC (17.433) và 2,7 lần Meta (57.810) trên cùng kỳ | Khuyến nghị: **giữ TikTok tới hết 26/09** (CPI đang giảm 261.569 → 108.750 trong 6 ngày, chưa chạm đáy) và **bật lại Meta song song ở mức 2 tr/ngày** để có mặt bằng cùng cửa sổ; chốt kênh chính ngày 27/09 khi cửa sổ mua 7 ngày đã đóng | CPI TikTok ≤60.000 VND vào 26/09; nếu không đạt thì dồn ngân sách sang kênh có CPI thấp nhất đo được |
| P1 | Meta bị tắt ngày 11/09 đúng lúc CPI vừa rơi 162.944 → 46.592 sau 4 ngày | Không có bản ghi lý do trong dữ liệu | Hỏi UA lý do tắt trước khi quyết ngân sách; nếu tắt vì hết ngân sách thử nghiệm thì đây là kênh rẻ nhất trong ba kênh có lượt cài ở US | Có căn cứ phân bổ giữa 3 kênh |
| P2 | 10,99 tr chi ghi ở `ME Ads Install` của US iOS không khớp kênh nào đã nối (kỳ trước 16,28 tr) | Phân bố đều 0,29–1,36 tr/ngày, tồn tại ở cả hai kỳ, độc lập với kênh đang chạy — hình dạng của khoản phân bổ cố định hơn là của một kênh | Kế toán đối chiếu hoá đơn quảng cáo tháng 08 và 09; đồng thời ghép với 111 lượt cài US iOS chưa khớp kênh (sổ 471, kênh khai 360) | Chênh lệch ≤5% ME Ads |

### US Android

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P2 | Toàn bộ 9,77 tr chi Meta được sổ ghi ở US Android, nhưng cột nền tảng của chiến dịch `US_AA_anhdm_8/9` trong dữ liệu Meta bỏ trống | Chiến dịch tháng 08 có ghi nền tảng, chiến dịch này không | Chốt nền tảng thật của chiến dịch trước khi so CPI với TikTok (iOS) — hai cửa hàng, hai cơ chế attribution | CPI so được cùng nền tảng |

### Indonesia Android

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | 620.707 VND đổi 515 lượt cài kênh khai = 1.205 VND/lượt (khoảng 0,046 USD) — thấp hơn mặt bằng UAC Indonesia nhiều lần | Chưa xác minh được: có thể là loại sự kiện được đếm là conversion không phải lượt cài. Đã kiểm tài khoản 7046230935: không tồn tại chiến dịch "#1" nào cho ID, tên "#2" chỉ là cách đặt tên | Kiểm định nghĩa conversion của chiến dịch trước khi coi 515 là lượt cài; chưa quyết ngân sách khi chưa có kết luận | Xác nhận được 515 là lượt cài thật hay không |
| P3 | Re Indonesia 576.197 (-67,2% PoP) | **Không do chiến dịch.** Chiến dịch chỉ chạy 17–19/09; Re ba ngày đó là 759 VND (0,13%). 575.438 VND còn lại rơi vào 06–16/09 khi chưa có chi. Đây là so organic với organic | Không gộp mức giảm này vào đánh giá chiến dịch; theo dõi organic ID thêm 14 ngày | Re organic ID ↑ |

### Nhóm Other (thị trường chưa mở mã) — 34,4% doanh thu

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Re 26,02 tr (34,4% tổng, +19,3% PoP), 102 đơn, FO 3.936 (51% tổng FO) nhưng chi chỉ 550.000 → Re/ME khoảng 47 lần; chưa có thị trường nào trong nhóm được mở mã để theo dõi riêng | Nhóm này gộp Úc, Anh, Canada, Philippines, Colombia… Đo trên GA4 kỳ này: 75/178 lượt mua hoàn tất nằm ngoài các thị trường đã có mã, dẫn đầu là Úc 15, Anh 9, Canada 6 | Mở mã thị trường cho Úc, Anh, Canada trong `config/markets.json` (quyết định cấp danh mục, cần Leader MKT chốt vì nó đổi cột của mọi báo cáo so kỳ) | Bóc được nhóm đóng 34,4% Re thành dòng theo dõi riêng |
| P2 | Re nhóm Other ngày 19/09 chỉ 378.896, so với khoảng 0,89–3,37 tr các ngày khác trong kỳ | Cùng dạng độ trễ ghi nhận doanh thu iOS mà báo cáo đã phát hiện ở ngày 20/09 | Kéo lại Business Metrics sau 22/09 rồi chốt lại Me/Re | Me/Re chốt được, ước tính về khoảng 88,8% |

### Toàn sản phẩm — phễu

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Phễu thanh toán mất 9.623 người ở bước `paywall_scr_view` → `paywall_upgrade_click` (10.955 → 1.332) — số người rơi lớn nhất toàn hệ | Chưa có dữ liệu về nội dung paywall theo biến thể; tham số `type` không đi hết chuỗi (xem Note) | Gắn `type` cho `paywall_payment_complete` để đo được biến thể nào chốt đơn; trước mắt A/B nội dung paywall ở US nơi có 3.051 lượt xem | CR bước 1→2 ↑ trên 13% |
| P3 | Phễu E2 Cộng đồng giảm cả ba bước: 3.045 (-4,8%), 1.814 (-8,7%), 394 (-16,7%) | Không có thay đổi tính năng nào được ghi nhận trong kỳ | Theo dõi thêm 14 ngày, chưa can thiệp | `community_post_color` về mức 470 |

### Hành động hợp nhất (xếp theo tiền)

| # | Priority | Market × Platform | Action | Metric + Target | Tiền liên quan trong kỳ | Owner/Dept |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | US × iOS | Giữ TikTok tới 26/09, bật lại Meta song song 2 tr/ngày, chốt kênh chính 27/09 | CPI TikTok ≤60.000 VND | 25.000.000 | UA |
| 2 | P1 | Nhóm Other | Mở mã thị trường cho Úc, Anh, Canada | 34,4% Re có dòng theo dõi riêng | 26.016.891 (Re) | Leader MKT |
| 3 | P2 | US × iOS | Đối chiếu 10,99 tr chi không khớp kênh với hoá đơn tháng 08–09 | Chênh lệch ≤5% ME Ads | 10.993.585 | UA + Kế toán |
| 4 | P1 | Toàn sản phẩm | Gắn `type` cho `paywall_payment_complete`, A/B nội dung paywall ở US | CR `paywall_scr_view` → `upgrade_click` >13% | — | Product |
| 5 | P2 | US × Android | Chốt nền tảng thật của chiến dịch Meta `US_AA_anhdm_8/9` | CPI so được cùng nền tảng | 9.769.946 | UA |
| 6 | P1 | ID × Android | Kiểm định nghĩa conversion của chiến dịch UAC Indonesia | Xác nhận 515 là lượt cài thật | 620.707 | UA |

---

## 2. Bảng số tổng

### 2.1 Doanh thu và chi phí

| Metric | 06–19/09 | PoP (abs) | Δ PoP | YoY (abs) | Δ YoY |
|---|---:|---:|---:|---:|---:|
| Re | 75.627.446 | 65.585.491 | +15,3% | 3.285.032 | +2.202% |
| IAP | 75.553.749 | 65.467.918 | +15,4% | 3.136.800 | +2.309% |
| Admob | 73.697 | 117.573 | -37,3% | 148.232 | -50,3% |
| Số đơn | 282 | 249 | +13,3% | 8 | +3.425% |
| Re/đơn | 268.182 | 263.396 | +1,8% | 410.629 | -34,7% |
| ME (đủ 7 khoản) | 68.386.381 | 29.665.739 | +130,5% | 12.090.606 | +465,6% |
| Me/Re | 90,4% | 45,2% | +45,2 điểm | 368,1% | -277,7 điểm |
| Me/Re NoAdmob | 90,5% | 45,3% | +45,2 điểm | 385,4% | -294,9 điểm |
| Lãi sau chi phí | 7.241.065 | 35.919.752 | -79,8% | -8.805.574 | — |
| FO (đã bù ngày trống) | 7.708 | 7.145 | +7,9% | 578 | +1.234% |
| Re/FO (đã bù) | 9.812 | 9.179 | +6,9% | 5.683 | +72,6% |
| Admob/FO | 9,6 | 16,5 | -41,9% | 256,5 | -96,3% |
| User Ads | 1.155 | 567 | +103,7% | 365 | +216,4% |

**Đọc theo khung ba chiều:** Me/Re ↑ (45,2% → 90,4%), lãi sau chi phí ↓ (35,92 tr → 7,24 tr), nhưng giá trị trên mỗi người dùng KHÔNG xấu đi (Re/đơn +1,8%, Re/FO +6,9%). Vấn đề nằm ở giá mua người dùng, không ở khả năng kiếm tiền từ người dùng. AA chưa có ngưỡng Me/Re nào được chốt (`products/AA/knowledge-base/data-notes/revenue-scope.md`), nên các con số này là số đo kèm hướng.

**Phân rã mức tăng ME (+38.720.642):**

| Khoản | Δ | Tỉ trọng |
|---|---:|---:|
| ME Ads Install | +28.731.971 | 74,2% |
| ME Ads Non-Install | +6.339.987 | 16,4% |
| Thuế | +3.503.514 | 9,0% |
| Lương NS | +145.170 | 0,4% |

Thuế đi theo chi quảng cáo chứ không theo doanh thu: 8,1% chi quảng cáo kỳ trước, 9,3% kỳ này. Nghĩa là mỗi đồng cắt khỏi chi quảng cáo tiết kiệm khoảng 1,09 đồng.

### 2.2 Doanh thu theo thị trường

| Thị trường | Re 06–19/09 | Δ PoP | Số đơn | ME | FO | Trọng số Δ Re tổng |
|---|---:|---:|---:|---:|---:|---:|
| US | 44.363.610 | +10,5% | 156 | 60.215.674 | 2.208 | +41,9% |
| Other (chưa mở mã) | 26.016.891 | +19,3% | 102 | 550.000 | 3.936 | +41,9% |
| DE | 1.537.812 | +835,6% | 4 | 0 | 251 | +13,7% |
| VN | 1.103.133 | +129,4% | 8 | 0 | 248 | +6,2% |
| FR | 912.210 | -24,8% | 3 | 0 | 181 | -3,0% |
| KR | 839.029 | nền gần 0 | 2 | 0 | 23 | +8,4% |
| ID | 576.197 | -67,2% | 5 | 620.707 | 776 | -11,8% |
| TH | 278.159 | nền gần 0 | 2 | 0 | 58 | +2,8% |

Mọi dòng dưới 10 đơn (DE, VN, FR, KR, ID, TH) đều dưới ngưỡng đọc được: với Re/đơn trung bình 268.182, một đơn đổi chiều là đủ lật dấu. Cột trọng số của các dòng đó chỉ để cộng đủ 100%, không dùng để xếp ưu tiên.

### 2.3 Chi quảng cáo theo chiến dịch (06–19/09)

| Kênh · nền tảng · loại | Chiến dịch | Chi | Lượt cài kênh khai | CPI kênh | Ngày chạy |
|---|---|---:|---:|---:|---|
| TikTok · iOS · install | `US_AA_ios_anhdm_16/9` | 25.000.000 | 162 | 154.321 | 16–19/09 |
| Meta · (nền tảng trống) · install | `US_AA_anhdm_8/9` | 9.769.946 | 169 | 57.810 | 08–12/09 |
| Google UAC · iOS · install | `US_AA_ios_anhdm_17/8` | 3.451.806 | 198 | 17.433 | cả kỳ |
| Google UAC · Android · install | `ID_AA_and_anhdm_17/9 #2` | 620.707 | 515 | 1.205 | 17–19/09 |
| TikTok · Android · non-install | `US_AA_reach_anhdm_8/9` | 5.839.987 | 0 | — | 11–13/09 |
| TikTok · Android · non-install | `Global_AA_anhdm_17/9` | 500.000 | 0 | — | 19/09 |
| **Tổng bốn kênh** | | **45.182.446** | **1.044** | | |
| Sổ: ME Ads Install + Non-Install | | 56.176.031 | 1.155 | | |
| **Chênh không khớp kênh** | | **10.993.585** | **111** | | nằm trọn ở US iOS |

Phần `ME Ads Non-Install` của sổ (6.339.987) khớp từng đồng với hai chiến dịch reach của TikTok. Toàn bộ 10,99 tr chênh nằm trong `ME Ads Install` của US iOS.

**Đường CPI theo ngày của hai kênh đắt:**

| Ngày | TikTok iOS install | | Ngày | Meta install |
|---|---:|---|---|---:|
| 16/09 | 261.569 | | 08/09 | 162.944 |
| 17/09 | 156.494 | | 09/09 | 59.978 |
| 18/09 | 145.204 | | 10/09 | 48.013 |
| 19/09 | 113.069 | | 11/09 | 46.592 |
| 20/09 | 113.857 | | 12/09 | tắt |
| 21/09 | 108.750 | | | |

CPM TikTok cùng thời gian 316.509 → 187.734 (-40,7%), CTR 0,93% → 1,28%. Giá đấu thị trường đang RẺ dần chứ không đắt lên, nên mức CPI cao là hiệu ứng giai đoạn học của chiến dịch, không phải biến động thị trường. Đây là lý do khuyến nghị giữ đến 26/09 thay vì cắt ngay.

---

## 3. Phễu chính

### 3.1 Năm phễu đang bật (người dùng duy nhất, GA4)

| Phễu | Bước | 06–19/09 | 23/08–05/09 | CR bước (kỳ này) | Δ CR | Người rơi ở bước |
|---|---|---:|---:|---:|---:|---:|
| A — Onboarding | `splash_scr_view` | 11.863 | 11.236 | — | — | — |
| | `obd_scr_view` | 7.584 | 7.032 | 63,9% | +1,4 điểm | 4.279 |
| | `obd_complete_click` | 7.295 | 6.793 | 96,2% | -0,4 điểm | 289 |
| | `gallery_scr_view` | 2.026 | 2.000 | 27,8% | -1,7 điểm | 5.269 |
| B — Thanh toán | `paywall_scr_view` | 10.955 | 10.429 | — | — | — |
| | `paywall_upgrade_click` | 1.332 | 1.285 | 12,2% | -0,2 điểm | **9.623** |
| | `paywall_payment_complete` | 158 | 117 | 11,9% | +2,8 điểm | 1.174 |
| C — Dẫn đến paywall | `gallery_scr_view` | 3.230 | 3.153 | — | — | — |
| | `paywall_scr_view` | 2.015 | 1.980 | 62,4% | -0,4 điểm | 1.215 |
| D — Core | `first_open` | 7.704 | 7.101 | — | — | — |
| | `color_fm_scr_view` | 5.868 | 5.342 | 76,2% | +0,9 điểm | 1.836 |
| E2 — Cộng đồng | `community_scr_view` | 3.045 | 3.200 | — | — | — |
| | `community_post_view` | 1.814 | 1.986 | 59,6% | -2,5 điểm | 1.231 |
| | `community_post_color` | 394 | 473 | 21,7% | -2,1 điểm | 1.420 |

Xếp theo số người rơi, bước tốn nhiều người nhất là `paywall_scr_view` → `paywall_upgrade_click` (9.623 người), không phải bước onboarding → thư viện (5.269). Bước onboarding → thư viện còn đứng yên về tuyệt đối (2.026 so với 2.000); tỉ lệ giảm 1,7 điểm chỉ vì đầu phễu nở. `gallery_scr_view` có hai giá trị khác nhau ở phễu A (2.026) và phễu C (3.230) — chênh lệch này là do cửa sổ 1 ngày của phễu A, không phải hai phép đếm mâu thuẫn.

### 3.2 Phễu thanh toán tách theo thị trường

| Lát cắt | `paywall_scr_view` | `paywall_upgrade_click` | `paywall_payment_complete` | CR 1→2 | CR 2→3 | Đầu-cuối |
|---|---:|---:|---:|---:|---:|---:|
| US — kỳ trước | 2.533 | 264 | 59 | 10,4% | 22,3% | 2,33% |
| US — kỳ này | 3.051 | 348 | 77 | 11,4% | 22,1% | 2,52% |
| Ngoài US — kỳ trước | 7.914 | 1.021 | 58 | 12,9% | 5,7% | 0,73% |
| Ngoài US — kỳ này | 7.918 | 985 | 81 | 12,4% | 8,2% | 1,02% |

Hai lát cắt cộng lại bằng tổng ở mục 3.1 (chênh 0,1% do người đổi thị trường giữa kỳ). **Không dùng bảng này để so US với ngoài US**: độ bắt đơn của GA4 lệch theo đúng chiều đó — US 77/156 = 49% Số đơn, ngoài US 81/126 = 64%. Bảng chỉ đọc được theo chiều thời gian trong cùng một lát.

Bảng tách theo loại paywall đã bỏ khỏi báo cáo: `paywall_payment_complete` mang `type` là `normal` 154 lượt, `(not set)` 18, `intro_offer` 6 — chuỗi `intro_offer` đứt ở bước cuối nên không đo được CR theo loại.

### 3.3 Lượt mở app lần đầu theo thị trường (GA4)

| Thị trường | first_open | Δ PoP | Tỉ lệ vào Free Mode |
|---|---:|---:|---:|
| united states | 2.208 | +32,3% | 73,7% |
| indonesia | 775 | +155,8% | 68,8% |
| philippines | 508 | -10,1% | 83,5% |
| germany | 251 | +40,2% | 79,3% |
| vietnam | 248 | -14,2% | 85,5% |
| united kingdom | 237 | -6,7% | 74,7% |
| italy | 226 | +52,7% | 77,4% |

Indonesia tăng lượt mở mạnh nhất (+155,8%) và là thị trường duy nhất có tỉ lệ vào Free Mode giảm hai chữ số (82,8% → 68,8%) — thêm một dấu hiệu phải xác minh 515 lượt cài kênh khai trước khi dùng.

---

## 4. Note

- **Chi đã ghi đủ, doanh thu thì chưa.** 58,5% chi quảng cáo cả kỳ (29,17/49,84 tr) rơi vào 4 ngày cuối 16–19/09, trong khi doanh thu 4 ngày đó chỉ 17,81 tr (23,5% kỳ). Cửa sổ mua của phễu thanh toán là 7 ngày nên người cài 16–19/09 chưa hết cửa sổ khi kỳ đóng. Vì vậy Me/Re 90,4% và mức giảm lãi 79,8% là MỨC TRẦN của phần xấu, chưa phải kết quả của đợt TikTok. Kết luận hiệu suất đợt này chỉ chốt được sau 26/09.
- **Ngày 19/09 nhóm Other nhiều khả năng ghi thiếu.** Re 378.896 so với dải 0,89–3,37 tr các ngày khác. Nếu phục hồi về mức giữa dải, Re cả kỳ thêm khoảng 1,4 tr và Me/Re về khoảng 88,8%.
- **Hai cột dữ liệu có lỗ, đã bù.** (1) Ngày 04/09 cột FO trống ở cả 18 ô thị trường × nền tảng — kỳ PoP chỉ có 13 ngày FO, đã quy đổi về 14 ngày (6.635 → 7.145) trước khi so; chưa bù thì Δ FO đọc thành +16,2% và Re/FO đọc thành -0,7%, cả hai đều sai dấu ý nghĩa. (2) Cột `User tổng` của mọi file Android bằng 0 từ 15/09 đến 20/09 trong khi FO vẫn chạy — báo cáo không dùng `User tổng`, `ARPU`, `%CR_Tổng` cấp toàn sản phẩm. Riêng iOS không bị: `User tổng` iOS 5.806 (PoP 5.347), `%CR` iOS 4,48% (PoP 4,25%).
- **User Ads US 16–18/09 có thể còn ghi thiếu.** Sổ ghi 22/19/30 trong khi kênh tự khai 30/45/45, rồi khớp lại từ 19/09. Nếu là độ trễ ghi nhận thì CPI 83.748 và 154.321 là mức TRẦN.
- **Phễu thanh toán kỳ này chưa đóng cửa sổ.** `monetization_feature_20260906_20260919.csv` có `window_complete=false` (cần dữ liệu tới 26/09), trong khi file kỳ PoP là `true`; bốn phễu còn lại của cả hai kỳ đều `true`. Nên con số 158 lượt mua hoàn tất là sàn, và mức cải thiện đầu-cuối 1,12% → 1,44% chưa so được công bằng.
- **Độ bắt đơn của GA4 đổi giữa hai kỳ.** 117/249 = 47,0% kỳ trước so với 158/282 = 56,0% kỳ này. Một phần mức cải thiện của phễu B là do đo được nhiều hơn, không phải người dùng chuyển đổi tốt hơn. Dùng GA4 đọc hình dạng phễu, dùng Business Metrics đọc tiền.
- **Apple Search Ads chưa loại trừ được.** Lần kéo cấp chiến dịch ngày 21/09 cho kỳ 23/08–20/09 trả về 0 dòng với 1 chiến dịch `US_AR_exact_hienbt_1/5` trong danh sách. File 0 dòng không phân biệt được "không phân phối" với "lệnh kéo không trả dữ liệu", nên ghi là **chưa kiểm được**, không ghi là không có chi. Đây là ứng viên còn lại cho khoản 10,99 tr.
- **Đã loại trừ:** giá đấu thị trường tăng (CPM TikTok giảm 40,7% trong kỳ, CTR tăng) · chiến dịch UAC Indonesia "#1" bị bỏ sót (đã liệt kê 15 chiến dịch của tài khoản 7046230935, không có chiến dịch ID nào khác) · Meta còn chạy ngầm sau 12/09 (đọc lại trực tiếp tài khoản act_2284374015311688 ngày 21/09: 0 chi từ 13/09) · TikTok còn chạy trước 11/09 (đọc lại trực tiếp advertiser 7491946626748170248: 0 chi 23/08–10/09). Chưa loại trừ: thay đổi phía cửa hàng và hoạt động đối thủ trong kỳ.
- **YoY chỉ để tham chiếu.** Cùng kỳ 2025 AA mới có 8 đơn và 3,29 tr doanh thu (chi phí chung kỳ đó bằng 0), nên mọi tỉ lệ YoY phản ánh nền thấp chứ không phản ánh nhịp tăng trưởng.
- **Phễu E1 (sinh ảnh AI) và F (dùng thử miễn phí) không đo được** — không có event `ai_*` hay `free_trial_*` nào trong dữ liệu GA4; đã tắt trong sổ khai phễu từ 10/09/2026.
- **Phương pháp phễu.** Bước sau tính trên người dùng đã qua bước trước, trong cửa sổ khai ở `config/ga4_funnels.json` (phễu B 7 ngày, còn lại 1 ngày). Số tổng và các lát cắt ở mục 3.2 tính lại trực tiếp từ bộ nhớ đệm sự kiện, mỗi lát một phép đếm riêng, để tổng lát cắt bằng tổng chung — bản CSV do `scripts/ga4_extract_funnels.py` sinh cộng chồng theo chiều `type` nên không dùng cho bảng 3.2.
