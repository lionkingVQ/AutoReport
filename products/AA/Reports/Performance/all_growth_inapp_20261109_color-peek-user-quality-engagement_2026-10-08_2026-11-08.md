# BÁO CÁO CHẤT LƯỢNG & ENGAGEMENT USER COLOR PEEK — Artasy, 08/10–08/11/2026

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-11-09
**Yêu cầu bởi:** User Acquisition - HuongLNQ
**Phân tích bởi:** growth (truy vấn GA4 trực tiếp, mức từng người dùng)
**Period so sánh:** không có kỳ trước (tính năng đo trong cùng kỳ: người dùng Color Peek vs người chưa dùng)
**Nguồn dữ liệu:** `products/AA/Raw Data/GA4/adhoc/ga4_color_peek_userlevel_AA_2026-10-08_2026-11-08.csv` (GA4 BigQuery `analytics_479360879`, 27.953 người có ≥1 event, Android + iOS, mọi thị trường) · truy vấn `scripts/sql/aa_color_peek_userlevel_1008_1108.sql`
**Scope:** toàn app AA, mọi thị trường. "Mở Color Peek" = có `color_peek_icon_click`/`scr_view`/`floating_view`. "Dùng Color Peek" = có `color_peek_floating_view` (đã mở cửa sổ tham chiếu). "Retention Dk" = có `session_start` đúng ngày d0+k, chỉ cohort `first_open` trong kỳ.

---

## 0. Chốt

- **Tình hình:** user Color Peek chất lượng cao hơn rõ — D1 49,6% vs 17,9%, 4,7 ngày hoạt động vs 2,0 — nhưng quy mô nhỏ: chỉ 5,0% user mới dùng, 9,7% có mở.
- **Điểm cần biết:** chênh lệch này là **tương quan**; user nặng tự tìm ra tính năng nên số đẹp một phần do chọn lọc. Tô tranh hoàn thành mỗi phiên **không** tăng khi bật Peek (18,3% vs 19,0%).
- **Điểm rơi:** 48,8% user vào màn Color Peek rồi thoát không chọn bản tranh nào; paywall Color Peek: 627 lượt xem, **0 lượt mua**.
- **Cần quyết:** đẩy truyền thông được nếu mục tiêu là kéo user tô nhiều/ở lại; không đặt kỳ vọng doanh thu trực tiếp từ paywall Color Peek. Đề xuất chạy ngân sách nhỏ trên US iOS và đo theo mục 3.
- **Đà giảm 28% là số blended, không đọc là mức chấp nhận tính năng giảm:** số người mở lần đầu toàn app giảm 28% (02–08/11 so với 19–25/10) nhưng **US không giảm** (164 → 169, +3,0%; DAU US +6,9%). Phần giảm đến từ Indonesia + Việt Nam (153 → 34) sau khi đợt cài trả phí `cpc` ở hai nước này kết thúc. Xem mục 2.7.

---

## 1. Executive Summary

| Câu hỏi | Kết luận | Số chính |
|---|---|---|
| Ai dùng Color Peek? | Nhóm user tô nhiều, đã mua gói nhiều hơn | Premium mở 36,5% (413/1.130) vs free 8,0% (2.115/26.391); iOS 10,2% vs Android 7,0% |
| Chất lượng (ở lại) | Cao hơn ở cả 3 mốc, giữ nguyên khi chỉ so user đã tô ≥1 tranh | D1 47,6% vs 26,4% · D3 23,1% vs 8,8% · D7 13,2% vs 4,5% |
| Engagement | Gấp 2–8 lần, vẫn cao hơn khi so nhóm tô ≥3 phiên | 110 phút/người vs 17 · 4,3 ngày vs 2,0 · 2,9 tranh xong vs 0,5 |
| Tính năng có giữ được người dùng? | Gần một nửa quay lại dùng nhiều ngày; phần còn lại thử 1 ngày | 44,4% dùng ≥2 ngày; trung vị 2 lượt mở cửa sổ/người |
| Tiền | Người mua nhiều hơn nhưng không đến từ paywall Color Peek | 7,0% vs 0,85% có mua; 279 user thấy paywall Color Peek, 0 mua |
| Đà tăng | US ổn định; toàn app (blended) giảm do mất lượng user Indonesia + Việt Nam, không phải do tính năng | Người mở lần đầu US: 141 → 164 → 155 → 169; toàn app: 561 → 596 → 482 → 431 (mục 2.7) |

---

## 2. Bảng số tổng

### 2.1 Quy mô

| Chỉ số | Giá trị |
|---|---:|
| User hoạt động 08/10–08/11 | 27.953 |
| Mở Color Peek (≥1 event) | 2.530 (9,05%) |
| Dùng Color Peek (đã mở cửa sổ tham chiếu) | 1.286 (4,60%) |
| User mới trong kỳ: tỷ lệ mở / dùng | 9,7% / 5,0% (16.809 user mới) |

### 2.2 Phễu trong tính năng (user duy nhất)

| Bước | User | % bước trước |
|---|---:|---:|
| Bấm icon Color Peek | 2.528 | — |
| Vào màn danh sách (`scr_view`) | 2.510 | 99,3% |
| Chọn bản tranh (`version_selected`) → cửa sổ tham chiếu | 1.286 | 51,2% |
| Dùng ống hút màu (`eyedrop`) | 965 | 75,0% |
| Đổi kích thước cửa sổ (`resize`) | 926 | 72,0% |
| Bấm bảng màu (`palette_click`) | 883 | 68,7% |

### 2.3 Chất lượng — retention user mới theo nhóm

| Nhóm (user mới) | n (D1) | D1 | D3 | D7 |
|---|---:|---:|---:|---:|
| Không mở Peek | 15.171 | 17,9% | 6,1% | 3,1% |
| Mở nhưng chưa dùng cửa sổ | 793 | 44,0% | 18,3% | 10,9% |
| Dùng cửa sổ tham chiếu | 845 | 49,6% | 26,9% | 14,9% |
| Toàn bộ user mới | 16.809 | 20,8% | 7,7% | 4,1% |

Cohort D1 đến 07/11, D3 đến 05/11, D7 đến 01/11 (n D3: 14.220/748/811; n D7: 12.666/676/744).

**So công bằng hơn — chỉ user mới đã tô ≥1 tranh:**

| Nhóm | n (D1) | D1 | D3 | D7 |
|---|---:|---:|---:|---:|
| Không mở Peek | 9.533 | 26,4% | 8,8% | 4,5% |
| Mở Peek | 1.611 | 47,6% | 23,1% | 13,2% |

### 2.4 Engagement (mọi user hoạt động)

| Chỉ số / người | Không mở | Mở chưa dùng | Dùng cửa sổ |
|---|---:|---:|---:|
| n | 25.423 | 1.244 | 1.286 |
| Ngày hoạt động | 2,0 | 3,8 | 4,7 |
| Phiên | 1,9 | 4,6 | 6,6 |
| Phút trong app (trung bình / trung vị) | 17,0 / 4,1 | 76,1 / 33,8 | 143,4 / 53,7 |
| Tranh tô xong | 0,49 | 2,39 | 3,31 |
| Có mua gói | 0,8% | 3,9% | 10,1% |

**So nhóm đã tô ≥3 phiên (user mới):** mở Peek n=1.322 vs 4.716 — D1 55,4% vs 42,0% · 4,5 vs 3,1 ngày hoạt động · mua 10,6% vs 3,3%.

### 2.5 Hiệu quả trong phiên tô và tiền

| Chỉ số | Giá trị |
|---|---|
| Phiên tô có bật Peek / tổng phiên | 13.242 / 104.638 (12,7%) |
| Tỷ lệ tô xong mỗi phiên: có Peek vs không | 18,3% vs 19,0% |
| Độ sâu dùng (user dùng cửa sổ, trung vị) | 2 lượt mở cửa sổ · 6 lần ống hút · 3 lần đổi kích thước |
| Dùng ≥2 ngày | 44,4% (715 user chỉ 1 ngày) |
| User free mở Peek → vào được cửa sổ | 979/2.115 (46,3%) |
| User free thấy paywall Color Peek | 269 (12,7% số free mở) |
| Paywall `color_peek`: user / lượt xem / mua | 279 / 627 / 0 |
| Người có mua (394) từng mở Peek | 178 (45%): 125 mở trước lúc mua, 53 sau |

### 2.6 Theo nền tảng, nguồn (user mới)

| Lát | n | Mở | Dùng | D1 có Peek | D1 không |
|---|---:|---:|---:|---:|---:|
| Nguồn GA4: direct/none | 11.668 | 10,0% | 5,2% | 48,5% | 18,2% |
| Nguồn GA4: organic | 3.885 | 9,5% | 4,9% | 43,0% | 17,8% |
| Nguồn GA4: paid (cpc) | 1.256 | 7,8% | 3,5% | 41,8% | 16,1% |
| US iOS (có Peek 477) | 5.050 | — | — | 43,2% | 17,1% |
| US Android (có Peek 28) | 524 | — | — | 32,1% (n nhỏ) | 9,7% |

Android: user mở Peek hoạt động 5,9 ngày (iOS 3,7) nhưng mua 4% (iOS 8%).

### 2.7 Người mở Peek lần đầu theo tuần

**Bảng này là toàn app (blended) — không đọc riêng, đọc cùng bảng tách thị trường ngay dưới.**

| Tuần | Mở lần đầu | Trong đó dùng cửa sổ |
|---|---:|---:|
| 08–11/10 (4 ngày) | 460 | 261 |
| 12–18/10 | 561 | 294 |
| 19–25/10 | 596 | 302 |
| 26/10–01/11 | 482 | 236 |
| 02–08/11 | 431 | 193 |

**Tách theo nhóm thị trường** (cập nhật 10/11/2026; nhóm theo trường quốc gia GA4; "mở lần đầu" = có event `color_peek*` đầu tiên trong kỳ, gồm cả user mới và user cũ; "user mới" = có `first_open` trong tuần):

| Nhóm | Chỉ số | 12–18/10 | 19–25/10 | 26/10–01/11 | 02–08/11 | 02–08/11 vs 19–25/10 |
|---|---|---:|---:|---:|---:|---:|
| US | User mới | 1.112 | 1.343 | 1.353 | 1.352 | +0,7% |
| US | Mở lần đầu | 141 | 164 | 155 | 169 | +3,0% |
| US | DAU TB | 422 | 441 | 452 | 471 | +6,9% |
| Indonesia + Việt Nam | User mới | 540 | 1.639 | 267 | 300 | −81,7% |
| Indonesia + Việt Nam | Mở lần đầu | 95 | 153 | 70 | 34 | −77,8% |
| Khác | User mới | 2.066 | 1.955 | 1.771 | 1.611 | −17,6% |
| Khác | Mở lần đầu | 325 | 279 | 257 | 228 | −18,3% |
| Toàn app (blended) | DAU TB | 1.469 | 1.704 | 1.392 | 1.307 | −23,3% |
| Toàn app (blended) | Mở lần đầu | 561 | 596 | 482 | 431 | −27,7% |

- **US ổn định:** mở lần đầu dao động 141–169/tuần (khoảng 22 người/ngày), DAU và user mới đi ngang hoặc nhích lên. Chênh ±10% giữa các tuần ở cỡ mẫu này là nhiễu. DAU US tính từ GA4 theo vùng cũng tăng cùng hướng (476 → 491 → 510).
- **Phần giảm của toàn app dồn vào Indonesia + Việt Nam:** 119 trên tổng 165 người giảm. Toàn bộ user mới nguồn `cpc` của kỳ nằm ở hai nước này (16 → 1.187 → 27 → 7 theo tuần) và đúng tuần 19–25/10 là tuần đỉnh làm mốc so sánh. Tỷ lệ user mới mở Peek trong 7 ngày sau cài ở nhóm này là 11,7% / 8,1% / 13,5% (cohort 02–08/11 chưa đủ 7 ngày), tức là mất lượng user chứ không mất tỷ lệ dùng.
- **Nhóm Khác** giảm 17,6% user mới và 18,3% mở lần đầu cùng chiều; chưa tách thêm theo nước.
- Cách đếm của hai tuần đầu bị lệch (xem Note): người cũ "mở lần đầu" là 279 trong 4 ngày đầu và 217 ở tuần 12–18/10, rồi ổn ở khoảng 120/tuần.

---

## 3. Việc nên làm

| # | Việc | Căn cứ | Chỉ số đo sau |
|---|---|---|---|
| 1 | Đẩy truyền thông Color Peek với mục tiêu **tô nhiều / ở lại**, không phải doanh thu trực tiếp | User Peek: D1/D7 gấp 2,8–4,8 lần; paywall Color Peek 0/627 lượt mua | D1 và tỷ lệ "dùng cửa sổ" của user cài trong chiến dịch |
| 2 | Giảm điểm rơi ở màn danh sách: 48,8% (1.224 user) vào màn rồi không chọn bản tranh | Phễu 2.2 | % vào màn → chọn bản: hiện 51,2% |
| 3 | Chạy thử ngân sách nhỏ nhắm US iOS (D1 có Peek 43,2%, n=477) và theo dõi riêng | Mục 2.6 | % user mới dùng cửa sổ (nền hiện 5,0%; nguồn cpc 3,5%) |
| 4 | Không đưa "Peek giúp tô xong tranh" vào nội dung quảng cáo | Tô xong/phiên 18,3% vs 19,0% | — |

---

## 4. Note

- **Tương quan, không phải nhân quả:** user mở Peek phải đủ nhiều phiên mới thấy tính năng nên retention/engagement vốn cao hơn. Đã giảm lệch bằng cách so riêng nhóm đã tô ≥1 tranh và nhóm ≥3 phiên; khoảng cách vẫn còn nhưng không loại hết được lệch chọn. Muốn kết luận Peek **kéo** retention cần so cohort cài sau khi có chiến dịch Peek (từ 21/10) với trước, hoặc A/B.
- **Cổng thời gian:** retention D1/D3/D7 chỉ tính cohort đủ ngày quan sát đến 08/11 (nên n D7 nhỏ hơn D1). Tuần 08–11/10 chỉ có 4 ngày.
- **Nguồn (mục 2.6)** là `traffic_source` cấp người dùng của GA4 (lần tiếp xúc đầu), không phải gán theo chiến dịch. **Dữ liệu còn thiếu:** tên campaign Meta `US_Color peek` (tạo 21/10) không có trong trường này; cần cài đặt theo campaign/adset từ Meta Ads (`act_2284374015311688`) để tách chất lượng user của chiến dịch Peek.
- **Đã đối chiếu DAU (10/11/2026, Leader MKT - LuongTD yêu cầu):** DAU theo `session_start` tính từ file user-level lệch trung bình 1,3% so với DAU Power BI (0,3–2,4%, 19 ngày 08–26/10, Power BI chưa có sau 26/10); `active_users` GA4 giảm cùng hướng (−22,4% so với −23,3%). Tương quan theo ngày giữa mở lần đầu và DAU: toàn app Spearman 0,69 (n=32), US 0,50 (0,62 nếu bỏ 4 ngày đầu). Đây là tương quan có sẵn về cơ chế (người mở lần đầu nằm trong DAU của ngày đó), không phải DAU gây ra. **Quy tắc đọc báo cáo này:** mọi nhận định xu hướng theo tuần phải đọc trên bảng tách thị trường, không đọc trên số blended toàn app.
- **Lệch đếm đầu kỳ:** "mở lần đầu" chỉ nhìn thấy trong cửa sổ 08/10–08/11, nên user cũ đã mở Peek từ trước 08/10 bị tính là mở lần đầu ở các tuần đầu (người cũ mở lần đầu: 279 → 217 → 125 → 112 → 121). Từ tuần 19–25/10 trở đi số ổn định hơn. Nhóm Khác chưa được tách theo nước; nguồn `cpc` ở đây là `traffic_source` GA4 nên không chứa chiến dịch Meta `US_Color peek` (xem mục trên).
- **Chưa đối chiếu:** `ut_last` là giá trị `user_type` cuối kỳ, chưa phải lúc dùng Peek (53 người mua sau lần mở Peek đầu có thể còn là free lúc dùng).
- Chưa loại user debug khỏi số liệu; chưa kiểm riêng ảnh hưởng ở kỳ này.
- "Mua" = `paywall_payment_complete` bất kỳ nguồn paywall; "mua qua Peek" = nguồn paywall `color_peek`.
