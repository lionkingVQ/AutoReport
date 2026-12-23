# [BÁO CÁO UA — META ADS] — Toàn thị trường (US · GB · PH · VN) 13/03–12/09/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-13
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** ua-paid-ads-specialist
**Period so sánh:** PoP nửa đầu 13/03–12/06 vs nửa sau 13/06–12/09 | YoY 13/03–12/09/2025
**Nguồn dữ liệu:** `products/AA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_AA_fb_cleaned.csv` · `meta_creative_snapshot_AA_2026-03-13_2026-09-12.csv` + 7 file theo tháng · `meta_creative_diag_AA_2026-03-13_2026-09-12.csv` · `Meta/meta_placement_daily_AA_2026-03-01_2026-09-12.csv` · `Raw Data/FX/usdvnd_daily.csv` · Meta Graph API đọc trực tiếp, KHÔNG có file trên đĩa: nhật ký thay đổi tài khoản, cơ cấu thiết bị theo tháng, số kỳ 2025 ở §2.5
**Scope:** Chỉ Meta Ads, tài khoản `act_2284374015311688` (Artasy). Trục phân tích chính là **US × iOS** (57,28 triệu VND, 94,1% chi kỳ); Android và ba thị trường nhỏ tách riêng, KHÔNG gộp. Tiền VND, tỷ giá bình quân kỳ 26.277 VND/USD. CPI = chi tiêu / lượt cài do Meta khai báo, chưa có số phía cửa hàng để đối chiếu (xem Note).

## 0. Chốt

- **Đặt đúng tỉ lệ trước:** trong 30 ngày 10/08–08/09/2026 (cửa sổ GA4 đã đo, xem §2.7), Meta đem về 52 lượt cài trong khi app nhận 15.197 lượt `first_open` — **Meta chiếm 0,34% lượt cài của Artasy**. Mọi kết luận dưới đây là về 0,34% đó, không phải về tăng trưởng của sản phẩm.
- **Tình hình:** 60,89 triệu VND đổi 1.658 lượt cài. US × iOS — nơi 94,1% tiền chảy qua — CPI 40.224, nửa sau +25,1% so nửa đầu. Tài khoản tắt toàn bộ từ 11/09.
- **Nguyên nhân chính:** giá của creative ĐÃ CHẠY QUA gần như đứng yên (30.699 → 32.257, +5,1%). Toàn bộ mức tăng nằm ở chỗ **51,2% ngân sách nửa sau (16,54 triệu VND) đổ vào 10 creative chưa từng chạy ngày nào, ở CPI 70.379**. Vấn đề là kỷ luật cấp tiền cho bản chưa kiểm chứng, không phải chọn sai tuyến nội dung.
- **CỔNG TRƯỚC MỌI HÀNH ĐỘNG:** ba trong sáu hành động ở §1 đổi nội dung tuỳ bốn câu hỏi ở §3.8 (vì sao dừng chi hai lần, vì sao tắt ngày thứ 4, vì sao chỉ nhắm iPad, vì sao thu hẹp tệp) — **hỏi người vận hành trước, đừng cấp ngân sách trước**.
- **Cần quyết:** (1) có tiếp tục đổ >50% ngân sách vào bản chưa kiểm chứng không, hay khoá trần thử nghiệm; (2) 24,83 triệu VND đang nằm ở vùng đắt (vị trí + creative mới, đã trừ phần chồng lấn) — cắt hay giữ đối chứng; (3) DE và FR là thị trường đã khai nhưng nhận 0 đồng Meta suốt 6 tháng.
- **Rủi ro lớn nhất:** Meta ghi 0 lượt mua nên **Meta** không phân biệt được creative đem người trả tiền với creative đem người rời app — dù bản thân app có 255–281 lượt mua mỗi 30 ngày đo được trong GA4. Mọi phán định thắng/thua ở đây là giá mỗi lượt cài, không phải giá trị.

---

## 1. Executive Summary

> **CỔNG CHẶN — đọc trước bảng dưới.** Hành động #1, #4 và #6 đổi nội dung tuỳ câu trả lời cho bốn câu hỏi ở §3.8. Chưa có câu trả lời thì **chưa cấp ngân sách**; phần còn lại (#2, #3, #5) chạy được ngay.

### US — iOS (94,1% chi kỳ: 57,28 triệu VND, 1.424 lượt cài, CPI 40.224, 39 creative)

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Điều kiện bác bỏ |
|:---:|---|---|---|---|---|
| P1 | Tỉ lệ trúng creative 2/39 (5,1%) đạt CPI ≤ 32.179; 4/39 đạt ≤ mức chung 40.224. Nửa sau 16,54 triệu VND (51,2% chi) vào 10 bản chưa từng chạy, CPI 70.379 | Bản mới lên sóng theo đợt lớn (tháng 8: 7 bản cùng lúc, 85% chi tháng) chứ không theo lô nhỏ có trần | Trần 500.000 VND/bản mới, tối đa 2 bản/đợt, luôn giữ ≥1 bản đã chín trong adset | Tỉ lệ chi vào bản chưa đạt mức chung ↓ từ 51,7% xuống ≤25% | Lô nhỏ vẫn cho tỉ lệ trúng ≤5% qua 10 bản → vấn đề ở nguồn ý tưởng, không ở cách tung |
| P1 | 20,94 triệu VND (35,9% chi US iOS) ở 5 vị trí CPI 73.735, trong đó Facebook Reels 115.136 — trên ngưỡng THUA 60.336 | Adset để Meta tự phân bổ vị trí; ngân sách chảy vào nơi đắt mà không ai chặn | Adset thăm dò khoá về Instagram Reels; giữ 1 adset đối chứng để vị trí tự động vẫn đo được | CPI adset thăm dò ≤ 30.000 **và** thấp hơn adset đối chứng | Adset khoá Reels cho CPI cao hơn adset tự động qua 14 ngày → bảng vị trí chỉ phản ánh phân bổ của Meta, không phản ánh chất lượng vị trí |
| P1 | Meta ghi 0 lượt mua, 2 lượt bắt đầu thanh toán, 80 lượt mở app trên 1.658 lượt cài (4,8%) | Sự kiện sau cài gần như không về Meta; cùng kỳ 2025 vẫn có `purchase` | Gắn lại `fb_mobile_purchase` + `fb_mobile_activate_app` để **ĐO** (có ROAS), chưa mở tối ưu theo giá trị | Tỉ lệ lượt cài có sự kiện mở app ≥70% | Gắn xong mà vẫn <2 lượt mua/tuần → tối ưu theo giá trị không khả thi ở mức chi hiện tại, giữ đặt giá theo lượt cài |
| P2 | `Chó sofa` (nội dung không đổi) lên giá theo tần suất: 25.560 (T05, tần suất 1,34) → 40.618 (T08) | Hao mòn tệp US ở mức chi hiện tại | Bật lại `Chó sofa` + `CZ2` (`…170372`, bản iOS) ở 400.000 VND/ngày, 14 ngày, mốc neo vào quan sát GẦN NHẤT (40.618) chứ không phải bình quân vòng đời | CPI 14 ngày ≤ 40.000 | CPI luỹ kế ngày 7 > 45.000 → tệp US đã bão hoà, mở tệp mới chứ không đổi creative. **Không** dùng tần suất làm ngưỡng dừng: `Chó sofa` đã chạy ở tần suất 1,43 trong T06 với CPI 30.369 — cắt theo tần suất sẽ giết đúng tháng tốt nhất |
| P2 | Tháng 8 CPM +24% so tháng 7 (213.300 → 264.338) | Không phải đấu giá chung: trong chính tháng 8, campaign cũ giữ CPM 213.004 (bằng tháng 7) còn 2 campaign mới ở 274.889 và 290.430 — Meta tính giá cao hơn cho quảng cáo ít liên quan | Dùng CPM tương đối làm cờ cắt: bản mới có CPM > 1,25× CPM bình quân tài khoản cùng tháng thì cắt | Chi vào nhóm CPI ≥ 60.336 ↓ còn ≤5% ngân sách tháng | CPM bình quân tài khoản cũng tăng cùng nhịp → đây là đấu giá chung, bỏ cờ này |

### US — Android (835.170 VND, 54 lượt cài, CPI 15.466 — chỉ chạy 10–17/03)

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Điều kiện bác bỏ |
|:---:|---|---|---|---|---|
| P2 | CPI rẻ nhất tài khoản (15.466, bằng 38% CPI iOS) nhưng chỉ chạy 7 ngày rồi dừng, không ai nhắc lại | Không có bản ghi lý do dừng trong nhật ký thay đổi | Chạy lại 1 campaign Android US 14 ngày, 300.000 VND/ngày, dùng `CZ2` bản Android | CPI Android ≤ 25.000 qua 14 ngày | 7 ngày và 54 lượt cài là mẫu nhỏ; CPI vượt 40.000 → con số cũ là may mắn, đóng lại |

### GB · PH · VN (2,77 triệu VND, 4,6% chi kỳ)

| Priority | Vấn đề | Root cause | Giải pháp đề xuất | Cải thiện metric | Điều kiện bác bỏ |
|:---:|---|---|---|---|---|
| P2 | DE và FR là thị trường ĐÃ KHAI của AA (`config/projects.json` → markets US, VN, DE, FR) nhưng nhận 0 đồng Meta suốt 6 tháng | Không có bản ghi quyết định | Leader MKT chốt: mở DE/FR hay gỡ khỏi sổ khai | Chi Meta khớp sổ khai thị trường | — |
| P3 | GB: 1,13 triệu VND đổi 4 lượt cài, CPI 283.090 | Dùng lại creative `Multi test` của US, CTR link 0,78% | Chưa kết luận được — 7.064 hiển thị và 4 lượt cài là dưới ngưỡng đọc. Không mở lại cho tới khi có 1 đợt ≥7 ngày hoặc ≥50 lượt cài | Có đủ mẫu để quyết | — |
| P3 | VN CPI 11.779 và PH CPI 7.862 — rẻ nhất tài khoản, mỗi nơi chỉ chạy 5–7 ngày trong T05 | VN đã khai nhưng không được cấp ngân sách tiếp; PH ở tier `candidate` + `active: false` | Cấp lại ngân sách VN (thị trường đã khai), kiểm doanh thu VN trước. PH cần quyết cấp danh mục trước | Lượt cài/triệu VND của VN | VN chiếm 2,1% doanh thu 12 tháng của AA — lượt cài rẻ chưa chắc ra tiền |

### Hành động hợp nhất (xếp theo tiền)

| # | Priority | Market × Platform | Action | Metric + Target | Tiền liên quan (VND) | Owner |
|---|:---:|---|---|---|---:|---|
| 1 | P1 | US × iOS | Khoá adset thăm dò về Instagram Reels + giữ 1 adset đối chứng tự động | CPI thăm dò ≤ 30.000 và thấp hơn đối chứng | 20.940.797 | UA |
| 2 | P1 | US × iOS | Trần 500.000 VND/bản mới, ≤2 bản/đợt, giữ ≥1 bản đã chín | Chi vào bản chưa từng chạy ≤25% (hiện 51,2%) | 16.539.105 | UA |
| 3 | P1 | US × iOS | Gắn lại sự kiện mua hàng + mở app vào SDK Meta (để ĐO, chưa tối ưu) | ≥70% lượt cài có sự kiện mở app | 57.279.135 | Product |
| 4 | P2 | US × iOS | Bật lại `Chó sofa` + `CZ2` (`…170372`) ở 400.000 VND/ngày × 14 ngày | CPI ≤ 40.000 | 5.600.000 (ngân sách đợt) | UA |
| 5 | P2 | US × Android | Chạy lại 1 campaign Android 14 ngày × 300.000 VND/ngày | CPI ≤ 25.000 | 4.200.000 (ngân sách đợt) | UA |
| 6 | P2 | DE · FR | Chốt mở hay gỡ khỏi sổ khai thị trường | Có một quyết định có ngày và người chịu trách nhiệm trong sổ | — | Leader MKT |

**Không cộng cột tiền lại.** Hành động #1 và #2 chồng nhau 12.812.069 VND (phần chi của creative mới rơi vào đúng 5 vị trí đề xuất cắt). Tổng tiền thực sự nằm trong vùng đắt là **24.825.814 VND**, không phải 37,64 triệu.

---

## 2. Bảng số tổng

### 2.1 Phạm vi — số nào thuộc đâu

| Lát cắt | Chi tiêu (VND) | % | Lượt cài | CPI | Số creative |
|---|---:|---:|---:|---:|---:|
| **US × iOS** (trục phân tích) | 57.279.135 | 94,1% | 1.424 | 40.224 | 39 |
| US × Android (`US_AA_and_anhdm_10/3`, 10–17/03) | 835.170 | 1,4% | 54 | 15.466 | 3 |
| GB × iOS | 1.132.362 | 1,9% | 4 | 283.090 | 1 |
| PH × iOS | 864.788 | 1,4% | 110 | 7.862 | 1 |
| VN × iOS | 777.414 | 1,3% | 66 | 11.779 | 2 |
| **Tổng chiến dịch mục tiêu cài đặt** | **60.888.869** | **100%** | **1.658** | **36.724** | **46** |
| (+) Campaign mục tiêu tương tác `US_AA_reach_anhdm_17/3` | 601.690 | — | 0 | — | 1 |
| **Tổng toàn tài khoản** | **61.490.559** | | | | |

### 2.2 PoP — chỉ US × iOS (cùng phạm vi hai đầu)

| Metric | Nửa đầu 13/03–12/06 | Nửa sau 13/06–12/09 | Δ PoP |
|---|---:|---:|---:|
| Chi tiêu (VND) | 24.977.949 | 32.312.838 | +29,4% |
| Chi tiêu / ngày có chi | 290.441 | 409.023 | +40,8% |
| Lượt cài | 700 | 724 | +3,4% |
| **CPI (VND)** | **35.683** | **44.631** | **+25,1%** |
| **CPM (VND)** | **209.564** | **211.861** | **+1,1%** |
| **Lượt cài / 1.000 hiển thị** | **5,87** | **4,75** | **−19,1%** |
| CTR (tất cả) | 1,57% | 2,27% | +0,70đ |

CPI = CPM ÷ lượt cài trên 1.000 hiển thị. Giá hiển thị đứng yên (+1,1%), nên mức tăng CPI nằm trọn ở khả năng biến hiển thị thành lượt cài.

### 2.3 Tách nguồn mức tăng: creative đã chạy qua vs creative chưa từng chạy (US × iOS)

Cách chia đúng không phải "`Chó sofa` vs phần còn lại" — rổ "phần còn lại" đổi gần hết thành phần giữa hai nửa (23 ad ở nửa đầu, 13 ad ở nửa sau, chỉ 3 ad có mặt ở cả hai), nên biến động bên trong rổ đó là **cơ cấu**, không phải giá. Chia lại theo tiêu chí "ad này đã có lịch sử ở nửa đầu chưa":

| Nhóm | Nửa đầu | Nửa sau | Δ CPI |
|---|---|---|---:|
| Ad **đã chạy qua** (`Chó sofa`, `Nấm 2`, `Bé bán diêm`) | 5.894.203 VND · 192 lượt cài · CPI 30.699 | 15.773.733 VND (48,8% chi) · 489 lượt cài · CPI 32.257 | **+5,1%** |
| Ad **chưa từng chạy** trước 13/06 (10 bản, tung T08–T09) | — | 16.539.105 VND (51,2% chi) · 235 lượt cài · CPI 70.379 | — |
| **Tổng US × iOS** | 24.977.949 · 700 lượt cài · **35.683** | 32.312.838 · 724 lượt cài · **44.631** | +25,1% |

Đọc thẳng: **creative đã chứng minh được thì giá gần như đứng yên** (+5,1% qua ba tháng, đủ để coi là hao mòn bình thường theo tần suất). Mức tăng 25,1% của cả lát đến từ việc một nửa ngân sách chuyển sang bản chưa ai biết có chạy được không, và nhóm đó chạy ở giá gấp 2,2 lần nhóm đã chín.

Phép chia hai rổ cũ (`Chó sofa` vs phần còn lại) cho ra "chỉ đổi cơ cấu → −9,2%, chỉ đổi giá → +63,4%" — con số đúng theo công thức nhưng **nhãn sai**: phần gọi là "giá" của rổ "phần còn lại" thực chất là 99,1% tiền chảy sang creative không tồn tại ở nửa đầu. Giữ lại đây để ai đã đọc bản trước đối chiếu được, không dùng làm căn cứ.

### 2.4 Theo tháng — US × iOS

| Tháng | Chi tiêu (VND) | Lượt cài | CPI | CPM | Lượt cài/1.000 hiển thị | CTR |
|---|---:|---:|---:|---:|---:|---:|
| 2026-03 (từ 13/03) | 5.760.011 | 214 | 26.916 | 185.579 | 6,89 | 1,80% |
| 2026-04 | 6.600.227 | 148 | 44.596 | 205.538 | 4,61 | 1,65% |
| 2026-05 | 9.060.637 | 248 | 36.535 | 231.074 | 6,32 | 1,44% |
| 2026-06 | 8.913.043 | 270 | 33.011 | 222.010 | 6,73 | 1,56% |
| 2026-07 | 9.251.232 | 281 | 32.923 | 213.300 | 6,48 | 1,80% |
| 2026-08 | 7.935.691 | 94 | 84.422 | 264.338 | 3,13 | 4,37% |
| 2026-09 (1–12) | 9.769.946 | 169 | 57.810 | 175.064 | 3,03 | 1,73% |

### 2.5 YoY — toàn tài khoản

| Metric | 13/03–12/09/2026 | 13/03–12/09/2025 | Δ YoY |
|---|---:|---:|---:|
| Chi tiêu (VND) | 61.490.559 | 43.985.825 | +39,8% |
| Lượt cài | 1.658 | 1.388 | +19,5% |
| CPI (VND) | 37.087 | 31.690 | +17,0% |
| Hiển thị | 392.866 | 129.337 | +203,8% |
| CPM (VND) | 156.516 | 340.097 | −54,0% |
| Lượt cài / 1.000 hiển thị | 4,22 | 10,73 | −60,7% |
| Lượt mua Meta ghi nhận | 0 | 2 | — |

Kỳ 2025 là giai đoạn mới mở app (Artasy lên store 04/2025) nên tỉ lệ cài trên hiển thị tự nhiên cao; không dùng làm chuẩn chấm creative 2026. Dòng đáng lưu là dòng cuối: 2025 vẫn có sự kiện mua hàng về Meta, 2026 không còn.

### 2.6 Theo nhóm creative — US × iOS

| Nhóm creative | n | Chi tiêu | % chi | Lượt cài | % cài | CPI | CPM | CTR link | CVR click→cài |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cozy — nhân vật/con vật | 22 | 33.762.348 | 58,9% | 1.024 | 71,9% | 32.971 | 211.106 | 1,17% | 54,6% |
| Lifestyle POV (người thật) | 8 | 14.062.733 | 24,6% | 234 | 16,4% | 60.097 | 187.776 | 1,95% | 16,1% |
| Chống doom-scrolling | 4 | 5.495.462 | 9,6% | 132 | 9,3% | 41.632 | 235.644 | 1,02% | 55,5% |
| Âm thanh / ASMR | 5 | 3.958.592 | 6,9% | 34 | 2,4% | 116.429 | 293.251 | 5,26% | 4,8% |

**Cảnh báo về cách đọc bảng này:** CPI 32.971 của tuyến cozy do đúng 2 creative tạo ra. Bỏ `Chó sofa` và `CZ2` ra, 20 creative cozy còn lại tiêu 9.629.583 VND đổi 190 lượt cài — CPI 50.682, tệ hơn mức chung 40.224. Tỉ lệ trúng của chính tuyến cozy là 2/22. Vậy thứ thắng là hai creative cụ thể, KHÔNG phải tuyến nội dung — không dùng bảng này để ra lệnh "sản xuất thêm bản cùng tuyến".

`Chó sofa` một mình chiếm 34,9% chi và 45,3% lượt cài của US × iOS. Mức tập trung đó là rủi ro cấu trúc: một creative hao mòn là mất gần một nửa sản lượng.

### 2.7 Meta nằm ở đâu trong tổng lượt cài của Artasy (neo GA4)

`config/projects.json` → AA khai GA4 đã nối ngày 10/09/2026 bằng chìa riêng `config/sa-bigquery-AA.json`, bộ dữ liệu `artasy-68fd4.analytics_479360879` phủ 14/05–09/09/2026. Kết quả đối chiếu đã có sẵn trên đĩa trong `products/AA/knowledge-base/product/event-tracking.md`, cửa sổ 10/08–08/09/2026 (30 ngày):

| Chỉ số | 30 ngày 10/08–08/09 | Nguồn |
|---|---:|---|
| `first_open` (lượt cài app, mọi nguồn) | 15.197 lượt / 15.192 user | GA4 |
| Lượt cài Meta cùng cửa sổ | **52** | spine Meta |
| **Tỉ trọng Meta trong lượt cài** | **0,34%** | tính ra |
| `paywall_payment_complete` | 281 lượt / 267 user | GA4 |
| `in_app_purchase` | 255 lượt / 255 user | GA4 |
| `app_remove` | 3.995 lượt / 3.986 user | GA4 |

Hai hệ quả cho cách đọc cả báo cáo:

1. **Meta là 0,34% lượt cài của Artasy trong cửa sổ đã đo.** Toàn bộ phân tích ở đây là về lát đó. Một quyết định đúng trên Meta không đổi được đường tăng trưởng của sản phẩm; ngược lại, tắt hẳn Meta cũng không làm sập lượt cài.
2. **App CÓ tín hiệu giá trị đo được — chỉ Meta không nhận được nó.** 255–281 lượt mua mỗi 30 ngày nằm trong GA4. Câu đúng không phải "không đo được giá trị" mà là "Meta đang mù giá trị", và đó là thứ sửa được bằng SDK (hành động #3 ở §1).

**Giới hạn:** đây là MỘT cửa sổ 30 ngày đã đo, không ngoại suy ra cả kỳ 6 tháng. Tỉ trọng Meta ở tháng chi mạnh (T05–T07) có thể cao hơn 0,34% — chưa kéo GA4 theo ngày để dựng chuỗi. Việc đó là hành động P1 đầu tiên ở §3.9.

---

## 3. Detail Report — US × iOS

### 3.1 Creative THẮNG (CPI ≤ 0,8× mức chung US iOS = 32.179)

| Creative | Campaign | Kỳ chạy | Chi tiêu | Lượt cài | CPI | CPM | CTR link | CVR | Giữ chân 3s |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Chó sofa` | `US_AA_ios_hienbt_19/5` | 19/05–25/08 | 20.017.292 | 645 | 31.035 | 216.827 | 1,26% | 55,5% | 31,7% |
| `CZ2` (`…170372`) | `US_AA_ios_hienbt_9/2` | 13/03–30/04 | 4.115.473 | 189 | 21.775 | 172.992 | 1,13% | 70,3% | 28,4% |

Hai creative = 42,1% chi US iOS nhưng 58,6% lượt cài, CPI nhóm 28.936. Điểm chung: giữ chân 3 giây ≥ 28%, CVR click→cài ≥ 55%, CPM ≤ 217.000, nội dung là nhân vật/con vật tô màu trong khung cảnh cozy.

**Không dùng CPI bình quân vòng đời làm mốc đặt lại:** quan sát gần nhất của `Chó sofa` là T08 = 40.618 (tần suất đã lên 1,52 ở T07), còn `CZ2` dừng từ 30/04 nên số của nó đã 4,5 tháng tuổi.

Ngoài US × iOS: `CZ2` bản **Android** (`…930372`, campaign `US_AA_and_anhdm_10/3`) cho CPI 15.620 trên 53 lượt cài trong 7 ngày — rẻ nhất tài khoản, nhưng là kênh khác, không ghép vào bảng iOS. `Multi test` PH CPI 7.729 và `Multi test_VN` CPI 10.321 rẻ do giá hiển thị PH/VN chỉ bằng 6–9% giá US.

### 3.2 Creative THUA (CPI ≥ 1,5× mức chung US iOS = 60.336)

| Creative | Campaign | Tháng | Chi tiêu | Lượt cài | CPI | CPM | CTR link | CVR | Tỉ lệ phát |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Slay girl` | `…anhdm_10/8` | T08 | 2.391.836 | 25 | 95.673 | 262.551 | 5,29% | 5,2% | 71,8% |
| `Artist Sound` | `…anhdm_10/8` | T08 | 1.863.530 | 13 | 143.348 | 294.909 | 8,78% | 2,3% | 27,9% |
| `Healthy hobby` | `…anhdm_8/9` | T09 | 1.219.991 | 15 | 81.333 | 178.309 | 1,26% | 17,4% | 97,5% |
| `Voice` | `…anhdm_5/8` | T08 | 1.002.379 | 10 | 100.238 | 280.857 | 2,35% | 11,9% | 86,0% |
| `Sound` | `…anhdm_5/8` | T08 | 871.062 | 9 | 96.785 | 293.188 | 1,48% | 20,5% | 95,2% |
| `Cozy Moji` | `…anhdm_31/3` | T03–T04 | 572.000 | 7 | 81.714 | 188.406 | 2,08% | 11,1% | 96,9% |
| `Vịt Artist` | `…hienbt_19/5` | T06 | 526.445 | 8 | 65.806 | 227.800 | 0,95% | 36,4% | 92,6% |
| `Gấu tím` (`…410372`) | `…anhdm_9/4` | T04 | 427.274 | 4 | 106.818 | 217.664 | 0,61% | 33,3% | 94,3% |
| `Mèo tím` | `…hienbt_19/5` | T05–T06 | 322.542 | 2 | 161.271 | 247.348 | 1,38% | 11,1% | 92,0% |
| `Thỏ ban công` | `…hienbt_19/5` | T05–T06 | 272.491 | 3 | 90.830 | 238.818 | 0,88% | 30,0% | 93,5% |

Cộng 9.469.550 VND (16,5% chi US iOS) đổi 96 lượt cài. Ở mức CPI chung của kỳ (40.224), số tiền đó tương ứng 235 lượt cài — chênh 139. Đây là **mốc so sánh tĩnh, không phải dự phóng**: dồn tiền vào ít creative hơn sẽ đẩy tần suất và CPI lên, đúng như `Chó sofa` đã thể hiện.

Nhóm GIỮA (10 creative, 21.741.333 VND = 38,0% chi, 474 lượt cài, CPI 45.868) nằm trong khoảng 32.179–60.336; chi tiết ở file snapshot.

**Dấu hiệu nhận ra sớm, đo được từ ngày thứ 2.** Nói cho đúng: CPI = CPM ÷ (1.000 × CTR link × CVR), nên "CTR cao mà CVR thấp" **không phải một phát hiện độc lập** — nó là chính CPI viết theo cách khác. Giá trị nằm ở **thời điểm**: hai thành phần đó đủ mẫu để đọc từ ngày thứ 2, trong khi CPI phải đợi lượt cài tích đủ. Số cụ thể: Nhóm THUA có CTR link 3,57% / CVR 7,0%; nhóm GIỮA 1,27% / 34,3%; nhóm THẮNG 1,23% / 58,3%. Kèm theo, CPM nhóm THUA cao hơn 18% (245.541 so 207.846) — Meta tính giá đắt hơn cho quảng cáo ít liên quan, nên nhóm này thiệt cả hai đầu.

**Đính chính về `Artist Sound`:** đường cong giữ chân của nó (100 → 88 → 68 → 54 qua 3 giây đầu) KHÔNG so ngang được với creative khác, vì mẫu số của đường cong là lượt phát, mà tỉ lệ phát của nó chỉ 27,9% trong khi mọi creative khác ở 86–98%. Nghĩa là 72% hiển thị không bao giờ thành một lượt phát. Vấn đề của nó nằm ở khung hình đầu, không nằm ở đoạn giữa. `Slay girl` (71,8%) và `Voice` (86,0%) cũng lệch cùng chiều, mức nhẹ hơn.

### 3.3 Bóc tách nội dung sáu creative (khung hình, lời thoại, chữ trên màn hình)

Tải video thật từ permalink rồi cắt khung mỗi giây, nhận dạng giọng nói và chữ trên màn hình (`scripts/meta_ads_creative_extract.py`). Sáu video chiếm 60,9% chi US × iOS.

| Creative | CPI | Độ dài | Khung hình đầu | Sản phẩm xuất hiện | Tỉ lệ phát |
|---|---:|---:|---|---|---:|
| `CZ2` | 21.775 | 25,2s | Bàn hồng sáng, tay đang mở bao iPad; chữ đậm có viền "Let's color a late night page" giữ nguyên 15 giây đầu | giây 3 | 94,7% |
| `Chó sofa` | 31.035 | 25,2s | Cùng bối cảnh, thêm bình tulip và đèn ngủ; chữ "Late night / cozy coloring on my iPad" | giây 2 (quay màn iPad, bấm icon Artasy) | 93,1% |
| `Romanticize resting` | 54.209 | 14,5s | Chữ đậm rất lớn "FINALLY an app for girls who romanticize resting"; icon Artasy hiện ngay trên màn iPad | giây 0 | 96,7% |
| `Healthy hobby` | 81.333 | 15,3s | Tối và rối: bao iPad màu xám chiếm ~70% khung, không thấy sản phẩm, không thấy màu | muộn | 97,5% |
| `Slay girl` | 95.673 | 26,1s | Phòng hồng, hai màn hình, tay với lấy bao iPad | giữa video | 71,8% |
| `Artist Sound` | 143.348 | 36,1s | Căn phòng tối, không người, không chuyển động; chữ serif mảnh nhạt "Summer Night — coloring hobby" | quanh giây 20 | 27,9% |

**Bốn khác biệt tách hai nhóm:**

1. **Độ sáng và chuyển động ở khung đầu.** Hai video thắng và `Romanticize resting` mở bằng khung sáng có bàn tay đang làm việc gì đó → 93–97% hiển thị thành lượt phát. `Artist Sound` mở bằng phòng tối tĩnh → 27,9%, tức 72% người được phục vụ quảng cáo chưa từng xem một giây.
2. **Thời điểm sản phẩm xuất hiện.** Video thắng cho thấy app ở giây 2–3. `Artist Sound` đến quanh giây 20.
3. **Độ dài.** Video thắng 25 giây. `Artist Sound` 36 giây, nội dung là bài tự sự năm bước (*browsing artist book → expose myself to styles → intentionally consume art → get inspired → start experimenting*) — không nói cho người xem biết có thứ gì để tải.
4. **Lời mời sai đối tượng.** Giữa `Slay girl` hiện mã giảm giá `NAOMII30Y` cho gói năm. Đây là nội dung khuyến mãi cho người đã dùng app nhưng chạy như quảng cáo cài mới — giải thích đúng cặp số CTR link 5,29% / CVR 5,2%. `Chó sofa` cũng có dấu vết nội dung gốc: câu kết là "See full artwork in comments", lời mời của bài đăng thường chứ không phải lời mời cài app.

**Đính chính về `Artist Sound`.** Đường cong giữ chân của nó trông tốt nhất kỳ (100 → 88 → 68 → 54 qua 3 giây đầu, còn 19% ở giây 15) nhưng KHÔNG so ngang được: mẫu số là lượt phát, mà tỉ lệ phát của nó chỉ 27,9% trong khi mọi video khác ở 86–98%. Đường cong đang mô tả 28% người tự chọn ở lại. Vấn đề nằm ở khung hình đầu, không nằm ở đoạn giữa.

**Cảnh báo an toàn thương hiệu:** hai video tháng 9 — `Romanticize resting` và `Healthy hobby` — đều có bao thuốc lá Marlboro trong khung. Ở `Healthy hobby` nó nằm ngay dưới dòng chữ nói về thói quen lành mạnh. Cả hai thuộc cùng một đợt sản xuất, nên nhiều khả năng còn ở các bản khác chưa soi.

### 3.4 CPM tháng 8 tăng — không phải đấu giá chung

| Campaign | Tháng | Chi tiêu | CPM |
|---|---|---:|---:|
| `US_AA_ios_hienbt_19/5` (creative cũ) | T07 | 9.251.232 | 213.300 |
| `US_AA_ios_hienbt_19/5` (creative cũ) | T08 | 1.462.483 | 213.004 |
| `US_AA_ios_anhdm_10/8` (creative mới) | T08 | 4.452.109 | 274.889 |
| `US_AA_ios_anhdm_5/8` (creative mới) | T08 | 2.021.099 | 290.430 |

Trong cùng tháng 8, campaign chạy creative cũ giữ CPM y hệt tháng 7 (213.004 so 213.300), hai campaign chạy creative mới ở 274.889 và 290.430 — chênh 29–36%. Nếu là đấu giá chung đắt lên thì campaign cũ cũng phải tăng. Đây là giá riêng của creative mới, không phải điều kiện thị trường.

### 3.5 Vị trí hiển thị — US × iOS, kỳ chuẩn

| Vị trí | Chi tiêu | % | Lượt cài | CPI |
|---|---:|---:|---:|---:|
| Instagram Reels | 32.368.256 | 55,4% | 1.019 | 31.765 |
| Facebook Feed | 7.245.566 | 12,4% | 116 | 62.462 |
| Instagram Feed | 7.147.792 | 12,2% | 114 | 62.700 |
| Facebook Reels | 5.641.686 | 9,7% | 49 | **115.136** |
| Instagram Stories | 4.321.325 | 7,4% | 85 | 50.839 |
| Facebook Instream Video | 520.815 | 0,9% | 4 | 130.204 |
| Facebook Stories | 384.938 | 0,7% | 1 | 384.938 |
| Threads Feed | 258.059 | 0,4% | 5 | 51.612 |
| Còn lại (10 vị trí, gồm Audience Network) | 523.060 | 0,9% | 35 | 14.945 |

Năm vị trí đề xuất cắt khỏi ngân sách thăm dò (Facebook Reels, Facebook Feed, Instagram Feed, Facebook Stories, Instream Video): **20.940.797 VND đổi 284 lượt cài, CPI 73.735**. Facebook Reels ở phạm vi US × iOS là 115.136 — gần gấp đôi ngưỡng THUA, hoàn toàn khác con số 39.307 khi gộp cả PH/VN/Android.

**Giới hạn của bảng này:** đây là KẾT QUẢ phân bổ tự động của Meta, không phải thí nghiệm có đối chứng. Instagram Reels nhận 55,4% chi nên CPI của nó gần với CPI phần biên rẻ nhất. Vì vậy khuyến nghị đi kèm một adset đối chứng để vị trí tự động vẫn đo được (§1, điều kiện bác bỏ).

### 3.6 Hành động đã triển khai trong kỳ (bản ghi cài đặt — T1)

| Action | Người thực hiện | Ngày | Nguồn bản ghi | Kết quả đo được |
|---|---|---|---|---|
| Tạo campaign `US_AA_ios_hienbt_19/5` + adset "Late night" + ad `Chó sofa` | Minh Anh | 19/05 | Nhật ký thay đổi Meta | 20,02 triệu VND / 645 lượt cài / CPI 31.035 |
| Tạo campaign `US_AA_ios_anhdm_5/8` (adset Artist, BGM ASMR), nhắm iPad, loại đối tượng `Artasy_Install` | Minh Anh | 05/08 | Nhật ký thay đổi Meta (`update_ad_targets_spec`) | 2,02 triệu VND / 20 lượt cài / CPI 101.055; tắt 10/08 |
| Tạo campaign `US_AA_ios_anhdm_10/8` (adset Naomii, Creative test) + 4 ad mới, nhắm iPad | Minh Anh | 10/08 | Nhật ký thay đổi Meta | 4,45 triệu VND / 40 lượt cài / CPI 111.303; tắt–bật–tắt 17/08, 18/08, 25/08 |
| Xoá campaign `US_AA_reach_anhdm_17/3` (ad "$15", mục tiêu tương tác) | Minh Anh | 07/09 | Nhật ký thay đổi Meta | Đã tiêu 601.690 VND, 0 lượt bấm link, 0 lượt cài |
| Tạo campaign `US_AA_reach_anhdm_8/9` + adset "Relax" (iPhone + iPad, ngân sách 3.125.000/ngày) + 3 ad mới | Minh Anh | 08/09 | Nhật ký thay đổi Meta | 9,77 triệu VND / 169 lượt cài / CPI 57.810 |
| Tắt campaign `US_AA_reach_anhdm_8/9` | Minh Anh | 11/09 11:36 | Nhật ký thay đổi Meta | Dừng ở ngày thứ 4 |

### 3.7 Quan sát từ số liệu — KHÔNG phải hành động

| Quan sát | Số liệu |
|---|---|
| Hai khoảng trắng chi tiêu | 30/04–05/05 (6 ngày) và 26/08–07/09 (13 ngày), chi = 0 |
| Chi tiêu T03–T08 gần như toàn bộ rơi vào iPad | T07 iPad 99,97% · T08 iPad 99,94%; T09 chuyển sang iPhone 89,8% |
| Ngân sách ngày đỉnh nửa sau gấp 5,3 lần nửa đầu | 672.633 → 3.538.679 VND/ngày |
| CPI campaign tháng 9 giảm dần theo ngày rồi bị tắt | 08/09: 162.944 → 09/09: 59.978 → 10/09: 48.013 → 11/09: 46.592 |
| `Chó sofa` lên giá theo tần suất | T05 CPI 25.560 (1,34) → T06 30.369 (1,43) → T07 32.638 (1,52) → T08 40.618 |

### 3.8 Câu hỏi cần người vận hành tài khoản trả lời trước khi bật lại

Nhật ký thay đổi ghi ai làm gì lúc nào nhưng không ghi vì sao. Bốn dữ kiện dưới đây đổi hẳn nội dung khuyến nghị nếu có lời giải:

1. Vì sao dừng chi 30/04–05/05 và 26/08–07/09? Nếu là hết ngân sách tháng hoặc lỗi thanh toán thì luật "chạy tối thiểu 7 ngày" đang kê ngược một ràng buộc có thật.
2. Vì sao tắt campaign tháng 9 ở ngày thứ 4 khi CPI đang giảm? Nếu là quyết định ngân sách thì đó là lựa chọn đúng, không phải lỗi vận hành.
3. Vì sao nhắm iPad suốt T03–T08 rồi mở sang iPhone ở T09?
4. Vì sao loại đối tượng `Artasy_Install` từ 05/08 — việc thu hẹp tệp này trùng thời điểm CPI vọt lên và chưa được tách khỏi ảnh hưởng của creative mới.

### 3.9 Next Steps

| Priority | Action | Lý do | Metric cải thiện | Target + Timeline | Route |
|:---:|---|---|---|---|---|
| P1 | Hỏi 4 câu ở §3.7 trước khi cấp lại ngân sách | Ba trong sáu hành động đổi nội dung tuỳ câu trả lời | — | Trong tuần này | UA |
| P1 | Dựng adset thăm dò khoá Instagram Reels + 1 adset đối chứng tự động, 400.000 VND/ngày mỗi adset | 5 vị trí kia ăn 20,94 triệu VND ở CPI 73.735; Facebook Reels 115.136 | CPI adset thăm dò | ≤35.000 trong 14 ngày | UA |
| P1 | Gắn `fb_mobile_purchase` + `fb_mobile_activate_app` vào SDK, kiểm bằng Events Manager | 0 lượt mua và 80 lượt mở app trên 1.658 lượt cài | Tỉ lệ lượt cài có sự kiện mở app | ≥70% trong 3 tuần | Product |
| P2 | Bật lại `Chó sofa` + `CZ2` (`…170372`) ở 400.000 VND/ngày × 14 ngày | Hai creative duy nhất đạt dưới 0,8× mức chung trong 39 bản | CPI đợt | ≤40.000; dừng nếu CPI luỹ kế ngày 7 > 45.000 (tần suất chỉ theo dõi, không dùng làm ngưỡng cắt) | UA |
| P2 | Quy trình test creative: trần 500.000 VND/bản, ≤2 bản/đợt, cắt ở ngày 2 nếu CPM > 1,25× CPM tài khoản cùng tháng HOẶC CVR click→cài < 20% | Tỉ lệ trúng lịch sử 2/39; tháng 8 tung 7 bản cùng lúc mất 6,77 triệu | Chi vào nhóm CPI ≥ 60.336 | ≤5% ngân sách tháng | UA |
| P2 | Chạy lại 1 campaign Android US 14 ngày × 300.000 VND/ngày | Android cho CPI 15.466 rồi dừng sau 7 ngày, không ai xem lại | CPI Android | ≤25.000; đóng nếu >40.000 | UA |
| P3 | Cấp lại ngân sách VN, kiểm doanh thu VN của AA trước | VN là thị trường đã khai, CPI 11.779, chỉ chạy 5 ngày | Lượt cài/triệu VND | Khi có số doanh thu VN | UA |
| P1 | Kéo GA4 `first_open` theo ngày × nền tảng cho 01/07–12/09 rồi đặt cạnh chuỗi lượt cài Meta | Cả báo cáo dựng trên mẫu số Meta tự khai, chưa có chuỗi độc lập nào theo ngày; §2.7 mới chỉ có một cửa sổ 30 ngày | Có chuỗi đối chiếu theo ngày | Trước khi cấp lại ngân sách | UA |
| P2 | Dùng `in_app_purchase` trong GA4 làm thước giá trị tạm thời cho tới khi SDK Meta gắn xong | 255 lượt mua/30 ngày đã đo được; không cần đợi Meta mới biết người dùng có trả tiền không | Có tỉ lệ mua trên lượt cài theo nguồn | 2 tuần | Product + UA |
| P3 | Leader MKT chốt DE và FR: mở hay gỡ khỏi sổ khai | Hai thị trường đã khai nhận 0 đồng Meta 6 tháng | Có quyết định ghi sổ kèm ngày và người chịu trách nhiệm | Trong tháng 9 | Leader MKT |

---

## 4. Note

- **Đổi phạm vi so với bản đầu cùng ngày:** bản đầu gộp campaign `US_AA_and_anhdm_10/3` (Android) vào các bảng dán nhãn "US × iOS" và lấy bảng vị trí ở mức toàn tài khoản. Bản này tách Android ra và tính lại vị trí trên US × iOS. Hệ quả: mức chung US đổi từ 39.320 thành 40.224; `CZ2` (`…930372`, CPI 15.620) rời bảng THẮNG iOS vì là ad Android; Facebook Reels đổi từ CPI 39.307 thành 115.136 và chuyển từ nhóm "nên dồn tiền vào" sang nhóm "nên cắt".
- **Phạm vi ngày:** kỳ chuẩn 13/03–12/09/2026. Bảng theo tháng cắt theo tháng dương lịch, riêng dòng 2026-03 tính từ 13/03 nên không bằng tháng 3 đầy đủ.
- **Sai số đã sửa trong phiên (1):** `scripts/meta_ads_pull.py` và `scripts/meta_creative_pull.py` cộng cả `mobile_app_install` lẫn `omni_app_install`. Trên 16 ad có chi tiêu của AA trong cửa sổ 19/05–31/08, hai nhãn bằng nhau từng đôi một (`Chó sofa` 645/645, `Slay girl` 25/25, `Nấm 2` 27/27) — Meta trả cùng một lượt cài dưới hai tên. Số cũ gấp đôi lượt cài và bằng nửa CPI. Đã đổi sang lấy max. **Giả thuyết cần kiểm, chưa phải kết luận:** báo cáo Meta của sản phẩm khác dựng trước 13/09/2026 có thể mang cùng lỗi. Phép đo còn thiếu là so hai nhãn trên ≥2 tài khoản khác cấu hình (một tài khoản chạy song song web + app, nơi `omni_app_install` là nhãn hợp nhất và có thể KHÁC `mobile_app_install`) — chưa chạy.
- **Sai số đã sửa trong phiên (2):** `fetch_creatives_for_ads` gọi lô 50 ad, Meta trả HTTP 500 khi lô quá lớn nên file cả kỳ ra với 0 thumbnail/permalink. Đã hạ lô xuống 12 và chia đôi khi lỗi.
- **§2.5 (YoY) không có file trên đĩa** — số 2025 đọc trực tiếp từ Meta Graph API trong phiên, chưa land vào `Raw Data/`. Đã kiểm: đường đọc này lấy nhãn đầu tiên khớp (`pick`), không cộng gộp, nên 1.388 lượt cài của 2025 không bị nhân đôi. Dù vậy §2.5 chưa tái lập được từ đĩa — không dùng nó làm căn cứ duy nhất cho quyết định nào.
- **Đối chiếu lượt cài:** chưa có số phía CỬA HÀNG (AA chưa có chìa App Store Connect riêng, chưa khai kho báo cáo Play của nhà phát hành ARTASY — `config/projects.json` → `_note_chua_noi` mục 1 và 2). Nhưng **có neo độc lập từ GA4** (mục 3 của cùng ghi chú, đã nối 10/09/2026): §2.7 dùng nó để định tỉ lệ Meta trong tổng lượt cài. Bản đầu của báo cáo này khai nhầm là không có nguồn nào — sai, GA4 đã nối ba ngày trước khi viết.
- **Không có ROAS TRÊN META** — không phải không có dữ liệu giá trị. Meta ghi 0 lượt mua và 2 lượt bắt đầu thanh toán trong 6 tháng, trong khi GA4 ghi 255–281 lượt mua mỗi 30 ngày (§2.7). Nghĩa là tín hiệu tồn tại nhưng không về tới Meta, nên Meta không phân biệt được creative đem người trả tiền với creative đem người rời app. Mọi phán định thắng/thua trong báo cáo là theo giá mỗi lượt cài.
- **Ngưỡng phân loại (US × iOS):** THẮNG = CPI ≤ 0,8× mức chung (32.179); THUA = CPI ≥ 1,5× mức chung (60.336); chỉ xét creative chi ≥ 250.000 VND. 17 creative dưới ngưỡng chi (1.935.487 VND, 3,4%) để ngoài hai bảng. Ngưỡng này chặt hơn cờ `winner`/`loser` sẵn có trong file snapshot (dựng trên trung vị): theo cờ đó có 10 `winner`; theo ngưỡng của báo cáo có 2. Dùng ngưỡng chặt vì mốc này đi thẳng vào quyết định cấp ngân sách.
- **Biến ngoại sinh chưa loại hết:** đã loại được giả thuyết "đấu giá chung đắt lên" cho tháng 8 bằng §3.3, và CPM nửa sau so nửa đầu chỉ +1,1%. Chưa đối chiếu với ngưỡng CPM ngành US iOS hay với tài khoản sản phẩm khác cùng kỳ — cần cột spend/impression Meta của sản phẩm khác trong `products/*/Raw Data/UA/Paid Ads/`, chưa kéo.
- **Nhãn nhóm creative** do người phân loại theo tên ad và câu mở, không phải nhãn có sẵn của Meta. 39 creative US × iOS được gán đủ. Xem cảnh báo ở §2.6 trước khi dùng nhãn này để ra quyết định.
- **Giữ chân 3 giây và đường cong giữ chân** lấy từ `video_play_curve_actions` của Meta, mẫu số là lượt phát chứ không phải lượt hiển thị — không so ngang giữa các creative có tỉ lệ phát khác nhau (xem `Artist Sound` ở §3.3). Meta không trả `watched_2s` cho tài khoản này nên cột `hook_rate` trong file snapshot bằng 0; số trong báo cáo lấy từ `meta_creative_diag_AA_2026-03-13_2026-09-12.csv`.
- **Chuỗi CPI theo ngày của tháng 9 chưa ổn định:** ngày 12/09 vẫn có 3 lượt cài với 0 đồng chi, tức lượt cài còn về sau lúc ngừng chi. CPI ngày 1 bị thổi lên và CPI ngày 4 (46.592) sẽ còn giảm khi postback đến.
- **Chi phí của luật "chạy tối thiểu 7 ngày":** ở nhịp 3.125.000 VND/ngày của campaign tháng 9, một lần thử là 21.875.000 VND — 36% toàn bộ chi 6 tháng, so với doanh thu AA tháng 08/2026 là 143.758.177 VND. Vì vậy khuyến nghị §3.9 gắn luật này với trần 400.000 VND/ngày (5,6 triệu/đợt 14 ngày), không với nhịp cũ.
- **Múi giờ:** tài khoản Artasy dùng Asia/Jakarta, khác Asia/Ho_Chi_Minh của eUp — số theo ngày lệch một ngày ở hai đầu kỳ.
- **Chưa làm:** chưa bóc tách nội dung từng video (khung hình, lời thoại, chữ trên màn hình). Có sẵn `scripts/meta_ads_creative_extract.py` + agent `creative-analyzer` nếu cần soi vì sao 72% hiển thị của `Artist Sound` không thành một lượt phát.
