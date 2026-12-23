# Đánh giá Đề dự đoán Migii TOPIK — kỳ 108 (so với kỳ 105–107)

**Ngày:** 2026-10-14
**Đối tượng đánh giá:** Đề dự đoán kỳ 108 (thi 18/10/2026), dữ liệu tới 13/10 (D-5)
**So sánh với:** kỳ 105 (thi 12/4), 106 (17/5), 107 (5/7)
**Nguồn dữ liệu:**
- GA4 Data API (property TOPIK): funnel thẻ Home theo ngày, tách theo `user_premium`
- BigQuery `migiitopik.analytics_309406280` (05–13/10 + intraday): phân tích sâu kỳ 108
- `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet TOPIK: đơn hàng (giao dịch active, dedupe theo `order_id`; **chỉ tới 05/10 15:13**); số đơn kỳ 108 tới hết 13/10 do team cung cấp: **90 đơn**
- Báo cáo tuần TOPIK W12–W39/2026: giá 56.000đ, chính sách tặng đề khi mua Premium

**Tác giả:** BO (thangnd)

> **Cách so sánh:** kỳ 108 mới có dữ liệu tới D-5, nên mọi chỉ số được so trên **cùng cửa sổ D-13 → D-5 (9 ngày)** của mỗi kỳ: 105 = 30/3–7/4, 106 = 4/5–12/5, 107 = 22/6–30/6, 108 = 5/10–13/10. D-13 (05/10) là ngày mở bán kỳ 108.

---

## 1. Tóm tắt điều hành

**Kỳ 108 bán cho user Premium tốt nhất trong 4 kỳ, nhưng có thời gian bán ngắn nhất (05/10 → hết 18/10, 14 ngày), nên tổng đơn đứng thứ 2, sau kỳ 105.**

| Chỉ số (D-13 → D-5) | 105 | 106 | 107 | **108** | 108 so với 3 kỳ trước |
|---|---|---|---|---|---|
| Số ngày mở bán (tới hết ngày thi) | 21 | 24 | 19 | **14** | 🔴 Ngắn nhất |
| Tỷ lệ bấm thẻ (CTR) | 15,8% | 13,4% | 13,2% | **18,6%** | 🟢 Cao nhất |
| Bấm thẻ → tới paywall | 24,7% | 26,4% | 26,6% | **33,9%** | 🟢 Cao nhất |
| Premium bấm mua lẻ | 65 | 26 | 38 | **72** | 🟢 Cao nhất |
| Premium bấm mua / 1.000 Premium thấy thẻ | 23,5 | 10,2 | 15,0 | **27,6** | 🟢 Cao nhất |
| Free bấm mua lẻ | 79 | 48 | 5 | **16** | 🔴 Gần như mất từ kỳ 107 |
| Bấm thẻ rồi mua Premium (user) | 73 | 65 | 63 | **79** | 🟢 Cao nhất |
| % người mua Premium đã bấm thẻ trước | 29% | 38% | 35% | **44%** | 🟢 Cao nhất |
| User vào nội dung đề | 163 | 124 | 146 | **236** | 🟢 Cao nhất |
| Đơn trong cửa sổ | 66 | 25 | 37 | **83** | 🟢 Cao nhất |
| Đơn cộng dồn tới D-5 | 134 | 65 | 69 | **90** | 🟡 Thứ 2 |
| **Tổng đơn cả kỳ** | **162** | **84** | **99** | **~110–130** (ước) | 🟡 Thứ 2 |

**Bốn điểm chính:**

1. **Sức mua kỳ 108 tốt nhất 4 kỳ.** CTR, tỷ lệ tới paywall, số Premium bấm mua và số người mua Premium sau khi bấm thẻ đều cao nhất. 44% người mua Premium trong cửa sổ đã bấm thẻ đề dự đoán trước khi mua (các kỳ trước 29–38%).
2. **Tổng đơn bị giới hạn bởi thời gian bán.** Kỳ 108 mở bán từ 05/10 (D-13) tới hết 18/10, tổng 14 ngày; các kỳ trước bán 19–24 ngày. Ở các kỳ trước, giai đoạn trước D-13 đem lại 32–68 đơn (24–42% tổng đơn). Kỳ 108 chỉ có 7 đơn sớm trong giai đoạn này.
3. **Mua lẻ từ user free đã mất từ kỳ 107** (79 → 48 → 5 → 16 lượt bấm mua), dù số user free tới paywall không giảm. Ở cả 4 kỳ, số đơn trong cửa sổ gần bằng số lượt **Premium** bấm mua (tỷ lệ 0,96–1,02), nên lượt bấm của user free hầu như không thành đơn lẻ. Cần PO xác nhận paywall free từ kỳ 107 có còn bán lẻ không.
4. **Thị trường số 1 là người Việt ở Hàn Quốc.** Hàn Quốc chiếm 56% lượt bấm mua ở cả 4 kỳ; ở kỳ 108, tỷ lệ bấm mua ở Hàn gấp ~3,5 lần Việt Nam. Việt Nam đứng thứ 2 (~27%), phần còn lại ~17% rải rác ở nhiều nước (xem 2.6).

**So với chiến lược:** Đề dự đoán thuộc trụ cột "CR & ARPU" của TOPIK ([[topik-overview]]). Kỳ 108 không xung đột với chiến lược. Tuy nhiên KPI "số đơn ≥ kỳ 105" ([[2026-10-06-topik-feature-effectiveness-t1-t9]]) đang đánh giá thấp kỳ này: nếu đo theo sức mua trên mỗi user thấy thẻ và theo số người mua Premium, kỳ 108 là kỳ tốt nhất.

---

## 2. Kỳ 108 so với các kỳ trước

### 2.1 Thời gian mở bán

| Kỳ | Ngày thi | Mở bán | Bắt đầu (D-x) | Số ngày bán (tới hết ngày thi) | Đơn trước D-13 |
|---|---|---|---|---|---|
| 105 | 12/4 | 23/3 | D-20 | 21 | 68 |
| 106 | 17/5 | 24/4 | D-23 | 24 | 40 |
| 107 | 5/7 | 17/6 | D-18 | 19 | 32 |
| **108** | **18/10** | **05/10** | **D-13** | **14** | **7** (đơn sớm) |

- Kỳ 108 có lịch bán từ 05/10 tới hết 18/10. Trước đó, thẻ Home hiện 1 ngày (30/9) với ~1.200 user thấy thẻ và có 7 đơn sớm (29/9–04/10).
- Ở các kỳ trước, giai đoạn trước D-13 đem lại 32–68 đơn (24–42% tổng đơn). Kỳ 108 bỏ qua giai đoạn này theo lịch, nên tổng đơn khó vượt kỳ 105 dù sức mua trong cửa sổ tốt hơn.

### 2.2 Funnel D-13 → D-5 (GA4, user duy nhất)

| Bước | 105 | 106 | 107 | **108** |
|---|---|---|---|---|
| Active users | 33.591 | 25.480 | 38.831 | **26.302** |
| Thấy thẻ (% AU) | 20.117 (59,9%) | 15.570 (61,1%) | 23.481 (60,5%) | **16.222 (61,7%)** |
| Bấm thẻ (CTR) | 3.180 (15,8%) | 2.080 (13,4%) | 3.095 (13,2%) | **3.025 (18,6%)** |
| Tới paywall (% bấm) | 787 (24,7%) | 549 (26,4%) | 824 (26,6%) | **1.024 (33,9%)** |
| Bấm mua (% paywall) | 144 (18,3%) | 74 (13,5%) | 43 (5,2%) | **89 (8,7%)** |
| Vào nội dung | 163 | 124 | 146 | **236** |

*Tổng = cộng các nhóm `user_premium` (true / false / not set), có thể đếm trùng nhẹ user đổi trạng thái trong cửa sổ.*

### 2.3 Tách Premium / Free

| | 105 | 106 | 107 | **108** |
|---|---|---|---|---|
| **Premium** thấy thẻ | 2.768 | 2.544 | 2.529 | **2.604** |
| Premium CTR | 29,4% | 20,7% | 22,3% | **27,8%** |
| Premium tới paywall | 95 | 47 | 50 | **106** |
| Premium bấm mua (% paywall) | 65 (68%) | 26 (55%) | 38 (76%) | **72 (68%)** |
| Premium bấm mua / 1.000 Premium thấy thẻ | 23,5 | 10,2 | 15,0 | **27,6** |
| **Free** thấy thẻ | 14.178 | 11.004 | 16.661 | **11.457** |
| Free CTR | 16,5% | 14,0% | 15,1% | **19,9%** |
| Free tới paywall | 692 | 501 | 774 | **917** |
| Free bấm mua (% paywall) | 79 (11,4%) | 48 (9,6%) | 5 (0,6%) | **16 (1,7%)** |

- **Phía Premium, kỳ 108 tốt nhất:** quy mô tệp Premium thấy thẻ gần như không đổi (~2,5–2,8K), nhưng số bấm mua cao nhất.
- **Phía Free, mua lẻ gần như mất từ kỳ 107.** Tỷ lệ bấm mua trên paywall giảm từ 10–11% xuống 0,6–1,7%. Số user free tới paywall vẫn giữ hoặc tăng.
- Tỷ lệ "paywall → bấm mua" tổng giảm từ 18% xuống 5–9% hoàn toàn do phía free. Không phải do tệp Premium mua kém đi.

### 2.4 Đề dự đoán kéo Premium

| D-13 → D-5 | 105 | 106 | 107 | **108** |
|---|---|---|---|---|
| User bấm thẻ | 3.072 | 2.019 | 3.047 | **2.966** |
| Trong đó mua Premium sau đó | 73 (2,4%) | 65 (3,2%) | 63 (2,1%) | **79 (2,7%)** |
| Tổng user mua Premium in-app | 249 | 171 | 181 | **178** |
| % người mua Premium đã bấm thẻ trước | 29% | 38% | 35% | **44%** |

*GA4 funnel (bấm thẻ → `popup_after_premium`). `popup_after_premium` phủ ~60% đơn Premium VN in-app, không gồm web. Đây là tương quan: người bấm thẻ vốn có ý định cao hơn.*

BigQuery (05–13/10, trạng thái tại event đầu tiên): user free **chỉ thấy thẻ** mua Premium 0,48%; **bấm thẻ** 3,2%; **tới paywall** 4,2%.

### 2.5 Đơn hàng

| Kỳ | Trước D-13 | D-13 → D-5 | D-4 → D-0 | Tổng |
|---|---|---|---|---|
| 105 | 68 | 66 | 28 | 162 |
| 106 | 40 | 25 | 19 | 84 |
| 107 | 32 | 37 | 29 | 99* |
| **108** | **7** | **83** | **~19–38** (ước) | **~110–130** (ước) |

\* Kỳ 107 có thêm 1 đơn sau ngày thi.

**Cách ước kỳ 108:**
- **Tới hết 13/10 (D-5): 90 đơn** (số liệu team cung cấp, đã gồm 7 đơn sớm trước ngày mở bán). Trong cửa sổ D-13 → D-5 là 83 đơn, cao nhất 4 kỳ.
- 83 đơn cao hơn số lượt Premium bấm mua trong app (72). Ở 3 kỳ trước hai số này gần bằng nhau (66/65, 25/26, 37/38). Phần chênh nhiều khả năng đến từ đơn web (BigQuery ghi nhận 12 user mua `prediction_topik` qua web từ 05/10). Bản ước tính trước của báo cáo (~70) vì vậy thấp hơn thực tế.
- **D-4 → D-0:** các kỳ trước bán thêm 21–42% so với số đơn tính đến D-5. Áp tỷ lệ này cho 90 đơn của kỳ 108 được thêm ~19–38 đơn, tổng **~110–130 đơn**.
- **Lưu ý:** bấm mua kỳ 108 giảm còn 2–6/ngày trong 11–13/10. Khả năng cao rơi vào cận dưới (~110), vẫn cao hơn kỳ 106 và 107.

Doanh thu bán lẻ ước ~120 đơn × 56K ≈ **6,7M VND**. Giá trị chính vẫn nằm ở Premium kéo theo (mục 2.4).

### 2.6 Thị trường

Nguồn: GA4, user duy nhất bấm mua (`topik105_purchase_click`) trong cửa sổ D-13 → D-5, chia theo **quốc gia (vị trí IP)** và **ngôn ngữ máy**.

| Nhóm user bấm mua | 105 | 106 | 107 | **108** |
|---|---|---|---|---|
| **Hàn Quốc, máy tiếng Việt** | 59 | 31 | 17 | **39** |
| **Việt Nam, máy tiếng Việt** | 36 | 22 | 14 | **22** |
| Người Việt ở nước khác (SG, HK, JP) | 1 | 0 | 1 | **1** |
| Hàn Quốc, ngôn ngữ khác (ko, en, id, th, zh, ru, ja) | 18 | 8 | 7 | **11** |
| Việt Nam, ngôn ngữ khác (en, ko) | 3 | 3 | 1 | **2** |
| Nước khác (ID, TW, TH, DE, FR, IN, JP, UA…) | 20 | 7 | 3 | **14** |
| **Tổng** | 137 | 71 | 43 | **89** |
| % ở Hàn Quốc | 56% | 55% | 56% | **56%** |
| % máy tiếng Việt | 70% | 75% | 74% | **70%** |

**Tỷ lệ bấm mua trên 1.000 user thấy thẻ:**

| Thị trường | 105 | 106 | 107 | **108** |
|---|---|---|---|---|
| Hàn Quốc | 11,5 | 8,1 | 4,8 | **11,4** |
| Việt Nam | 4,3 | 3,5 | 1,5 | **3,2** |
| Đài Loan | — | — | 0 (2.271 thấy thẻ) | **2,6** (781 thấy thẻ) |

**Phát hiện:**
- **Hàn Quốc là thị trường số 1 của Đề dự đoán**, ổn định 55–56% lượt bấm mua ở cả 4 kỳ. Nhóm chính là **người Việt đang sống ở Hàn** (du học, lao động, kết hôn). Họ bấm mua với tỷ lệ gấp ~3,5 lần user ở Việt Nam (11,4 so với 3,2 trên 1.000 user thấy thẻ ở kỳ 108). Ở kỳ 108, 39/50 user bấm mua tại Hàn dùng máy tiếng Việt, phần lớn là Premium.
- **Việt Nam đứng thứ 2**, chiếm ~27% lượt bấm mua. Tỷ lệ bấm mua thấp hơn hẳn Hàn dù có số user thấy thẻ nhiều nhất (7,4K).
- **Thị trường ngoài tiếng Việt chiếm ~30%** (27 user ở kỳ 108), nhưng rải rác: Indonesia 4, Hàn Quốc (người Hàn, Indonesia, Thái…) 11, Đài Loan 2, Thái 2, Đức 2, Pháp 1. BigQuery ghi nhận đơn Android thật từ Hàn, Đài Loan, Pháp, Nhật trong 05–13/10. Như vậy bản không phải tiếng Việt vẫn có người trả tiền, chỉ là quy mô nhỏ.
- **Đài Loan gần như chưa mua:** 781 user thấy thẻ ở kỳ 108, chỉ 2 bấm mua; kỳ 107 có 2.271 user thấy thẻ và 0 bấm mua. Cần kiểm tra đề và paywall đã bản địa hoá tiếng Trung chưa, trước khi coi Đài Loan là thị trường của Đề dự đoán.
- **File đơn hàng ghi gần như toàn bộ là VN** (`country_khi_mua`: kỳ 108 có 22/24 đơn VN, 1 KR). Trường này nhiều khả năng là quốc gia của tài khoản thanh toán / store, không phải nơi user đang sống. Muốn đo theo thị trường thật phải dùng vị trí IP (GA4/BigQuery) như bảng trên.

---

## 3. Kỳ 108: phân tích sâu (BigQuery)

### 3.1 Diễn biến theo ngày

| Ngày | D-x | Thấy thẻ | Bấm thẻ | Paywall | Bấm mua | Đơn (file) |
|---|---|---|---|---|---|---|
| 29/09 | D-19 | 126 | 6 | 0 | 0 | 1 |
| 30/09 (thẻ hiện 1 ngày) | D-18 | 1.235 | 139 | 33 | 2 | 5 |
| 01–04/10 (chưa mở bán) | D-17 → D-14 | 97–180/ngày | 10–23 | 0 | 0 | 1 |
| **05/10 (mở bán)** | D-13 | 2.819 | 453 | 146 | 21 | 17 (tới 15:13) |
| 06/10 | D-12 | 3.097 | 441 | 131 | 11 | — |
| 07/10 | D-11 | 3.003 | 441 | 136 | 10 | — |
| 08/10 | D-10 | 3.020 | 412 | 148 | 15 | — |
| 09/10 | D-9 | 2.832 | 356 | 121 | 13 | — |
| 10/10 | D-8 | 2.714 | 345 | 108 | 10 | — |
| 11/10 | D-7 | 2.771 | 340 | 97 | 2 | — |
| 12/10 | D-6 | 3.019 | 352 | 116 | 6 | — |
| 13/10 | D-5 | 2.986 | 368 | 115 | 5 | — |

### 3.2 Rơi ở màn chọn TOPIK I/II

Trong 05–13/10 có 3.032 user bấm thẻ, nhưng chỉ ~1.280 tới paywall hoặc vào nội dung. **~58% rời đi ở màn chọn TOPIK I/II**, trước khi thấy giá hay nội dung. TOPIK II chiếm 62% lượt bấm mua (58/93), dù chỉ chiếm 24% người thấy thẻ.

### 3.3 Sử dụng nội dung (30/9–13/10)

| Đề | User bắt đầu | User xem kết quả | Hoàn thành |
|---|---|---|---|
| TOPIK I - 108 | 77 | 28 | 36% |
| TOPIK II - 108 | 80 | 16 | 20% |
| Đề 105–107 (cộng dồn) | 54 | 9 | — |
| *Tham chiếu: đề Full thường T9, TOPIK I / II (start → submit)* | — | — | *26% / 14%* |

- 89% người bấm mua kỳ 108 đã vào làm đề (57/64). 40 user làm ≥ 2 đề.
- Không so được tỷ lệ hoàn thành với kỳ trước: GA4 không tách được đề dự đoán 105–107 khỏi đề thường theo `test_No`.

### 3.4 246 user vào nội dung kỳ 108 đến từ đâu

| Nguồn | User |
|---|---|
| Bấm mua lẻ | 64 |
| Mua Premium trước khi vào (được tặng) | 48 |
| Qua paywall, không bấm mua (có thể mua qua web) | 22 |
| **Vào thẳng, không qua paywall hay bấm mua** | **112** (54 Premium, 58 đang free) |

Nhóm 112 user vào thẳng nhiều khả năng là người mua kỳ trước được giữ quyền với đề mới. Thêm vào đó, chỉ 5/321 người mua mua ở hơn 1 kỳ. Nếu SKU `prediction_topik` mở quyền các kỳ sau, tệp Premium chưa sở hữu đề sẽ co lại mỗi kỳ. Kỳ 108 vẫn đạt số Premium bấm mua cao nhất dù tệp này đã co. **Cần PO xác nhận entitlement.**

### 3.5 Người mua (purchase-history)

| Kỳ | Đơn | User | Đã có đơn trước đó | VN | KR | Không rõ |
|---|---|---|---|---|---|---|
| 105 | 162 | 146 | 140 (96%) | 135 | 9 | 18 |
| 106 | 84 | 71 | 69 (97%) | 62 | 4 | 15 |
| 107 | 99 | 90 | 90 (100%) | 53 | 12 | 31 |
| **108 (tới 05/10)** | **24** | **21** | **21 (100%)** | **22** | **0** | **2** |

---

## 4. Đánh giá

### 4.1 Làm tốt hơn các kỳ trước
1. CTR thẻ cao nhất (18,6%), tỷ lệ tới paywall cao nhất (33,9%).
2. Premium bấm mua cao nhất về số lượng (72) và theo quy mô (27,6/1.000).
3. Kéo Premium mạnh nhất: 79 user mua Premium sau khi bấm thẻ, chiếm 44% người mua Premium in-app.
4. Lượng user vào nội dung cao nhất (236). Người mua dùng thật (89% làm đề).

### 4.2 Làm kém hơn

| Vấn đề | Mức | Tác động |
|---|---|---|
| Thời gian bán 14 ngày, ngắn nhất 4 kỳ (các kỳ trước 19–24 ngày) | 🔴 | Không có phần đơn trước D-13 (các kỳ trước: 32–68 đơn) |
| Bấm mua giảm còn 2–6/ngày từ D-7 | 🟡 | Kỳ 105 vẫn giữ 8–21/ngày tới sát ngày thi |
| ~58% user bấm thẻ rời ở màn chọn TOPIK I/II | 🔴 | Mất phần lớn traffic trước khi thấy giá |
| User free gần như không còn mua lẻ (từ kỳ 107) | 🟡 | Chưa rõ do thiết kế paywall hay lỗi |
| Không có event mua thành công; đề log dưới `exam_*_hard_*` | 🟡 | Phải ước tính đơn, không theo dõi được theo thời gian thực |

### 4.3 Khuyến nghị

**P0 — từ nay tới ngày thi 18/10 (D-4 → D-0):**
- [ ] **Giữ thẻ Home và paywall chạy tới hết 18/10** đúng lịch, kể cả ngày thi.
- [ ] **Push đợt cuối nhắm Premium chưa mua** (~2.500 user đã thấy thẻ): "56K, còn X ngày". Phía Premium đang có tỷ lệ mua tốt nhất 4 kỳ, cần thêm lượt tiếp cận.
- [ ] **Nhắm ~2.400 user free đã bấm thẻ chưa mua**: "Nâng cấp Premium, tặng đề dự đoán 108".

**P0 — sau thi (19–25/10):**
- [ ] Chữa đề / so đáp án 108 để giữ user, kèm nhắc gia hạn Premium ([[2026-10-06-topik-upsell-renewal]]).
- [ ] **Đối soát purchase-history** để chốt số đơn thật của kỳ 108 và kiểm lại ước tính.

**P1 — cho kỳ tiếp theo:**
- [ ] **Mở bán sớm hơn, từ D-20 đến D-21** như kỳ 105. Kỳ 108 cho thấy sức mua không phải vấn đề, thời gian bán mới là vấn đề. Ở các kỳ trước, giai đoạn trước D-13 chiếm 24–42% tổng đơn.
- [ ] **Đổi KPI** sang: Premium bấm mua / 1.000 Premium thấy thẻ (kỳ 108: 27,6), và số user mua Premium sau khi bấm thẻ (kỳ 108: 79). Bỏ KPI "số đơn ≥ kỳ 105".
- [ ] **Bỏ màn chọn TOPIK I/II**, mở thẳng đề theo level của user.
- [ ] **PO xác nhận** (1) paywall free từ kỳ 107 còn bán lẻ không, (2) `prediction_topik` có mở quyền các kỳ sau không.
- [ ] **Kỳ 109 (15/11) nhắm người Việt ở Hàn.** Đây là tệp mua mạnh nhất (56% lượt bấm mua, tỷ lệ gấp ~3,5 lần VN). Nếu kỳ 109 chỉ thi tại Hàn, vẫn nên bán cho tệp này: lọc theo vị trí Hàn Quốc và máy tiếng Việt.
- [ ] **Đài Loan:** kiểm tra bản địa hoá tiếng Trung của đề và paywall trước khi đầu tư bán Đề dự đoán ở TW (2.271 user thấy thẻ ở kỳ 107 mà 0 bấm mua).
- [ ] **Báo cáo đơn theo thị trường:** bổ sung vị trí user (IP/GA4) vào dữ liệu đơn hàng, vì `country_khi_mua` gần như luôn là VN.

**P2 — tracking:**
- [ ] Bắn `topik105_purchase_success` (có trong spec nhưng chưa từng fire); đổi sang tên chung `prediction_*` kèm param kỳ thi.
- [ ] Tách đề dự đoán khỏi `exam_*_hard_*` (hoặc thêm `mode=prediction`); gắn `source=prediction` cho paywall Premium mở từ thẻ.

---

## 5. Giới hạn dữ liệu

1. **File đơn hàng chỉ tới 05/10 15:13.** Số đơn kỳ 108 tới 13/10 (90) do team cung cấp, đã gồm 7 đơn sớm. Tổng cả kỳ là ước tính.
2. **Trạng thái Premium trên GA4 là `user_premium` tại thời điểm event.** Có nhóm `(not set)` (~20–35% AU). Tổng các bước là cộng các nhóm, nên có thể đếm trùng nhẹ.
3. **`popup_after_premium` chỉ phủ ~60% đơn Premium VN in-app**, không gồm web. Hiệu ứng kéo Premium là cận dưới.
4. **iOS không log `in_app_purchase` từ v2.0.20.** `purchase_completed` không mang SKU.
5. **`inappsurvey_prediction_1..5` không phải khảo sát về đề dự đoán.** Event này bắn sau kết quả đề Full thường, chủ yếu user free, nên đã loại khỏi đánh giá.
6. **Không so được tỷ lệ hoàn thành đề với kỳ trước**, vì đề dự đoán 105–107 không tách được khỏi đề thường trên GA4.
7. **Giá 56.000đ lấy từ báo cáo W12.** Android ghi nhận ~3,3 USD cho kỳ 108, có thể là giá thị trường khác.
8. **Không có event `topik108_*`.** Thẻ mọi kỳ vẫn dùng tên `topik105_*`.

---

## Related Documents

- [[2026-10-06-topik-feature-effectiveness-t1-t9]] — đánh giá tính năng T1–T9, cảnh báo kỳ 108
- [[2026-10-06-topik-upsell-renewal]] — Prediction dẫn dắt upsell, hướng renewal
- [[2026-09-22-topik-q4-planning-data-brief]] — TOPIK II là tệp chi tiền
- [[2026-08-26-hsk-de-du-doan-evaluation]] — đánh giá tương tự cho HSK
- [[topik-overview]] — feature map, trụ cột CR & ARPU
- [[STRATEGY_4M_2026-2028]] — chiến lược tổng
