---
title: "Migii JLPT · TOPIK · HSK — Hành vi mua gói của khách hàng (T1–T9/2026)"
date: 2026-10-08
role: product
product: chung
tags: [data-review-2026, monetization, renewal, upsell, purchase-behavior, jlpt, topik, hsk]
---

# Hành vi mua gói của khách hàng Migii JLPT · TOPIK · HSK (T1–T9/2026)

**Ngày phân tích:** 08/10/2026
**Câu hỏi:** Khách hàng từng sản phẩm mua gói gì, bao nhiêu % là mua mới / mua lại (gia hạn) / upsell, và hành vi trong app nói gì về lý do họ mua?
**Nguồn:**
- Gói mua thực tế: `purchase-history-2024-06_2026-10.xlsx` qua 3 phân tích đã làm sạch: [[2026-10-06-hsk-upsell-renewal]], [[2026-10-06-topik-upsell-renewal]] (kèm file xlsx danh sách kỳ premium / giao dịch upsell) và báo cáo nội bộ *Gói bán JLPT 2026* (06/10/2026, số store Apple/Google + chuyển khoản).
- Hành vi in-app (GA4 + BigQuery): [[2026-10-07-migii-hsk-feature-data-t1-t9-converted]], [[2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh]], [[2026-10-07-jlpt-t1-t9-bao-cao]] và [[2026-10-07-jlpt-t1-t9-csv-tong-hop-converted]].

**Đối chiếu chiến lược:** [[STRATEGY_4M_2026-2028]], [[migii-hsk-strategy-2026]]

---

## 0. Đọc trước khi dùng số

1. **Đơn vị đếm khác nhau giữa các nguồn.**
   - JLPT đếm theo **giao dịch**: bỏ giao dịch cùng user, cùng SKU cách nhau dưới 1 giờ.
   - HSK và TOPIK đếm theo **kỳ premium**: gộp các giao dịch mua trùng trong cùng 1 ngày.
   - Vì vậy các tỷ lệ chỉ nên so **theo hướng**, không so tuyệt đối đến từng điểm %.
2. **"Mua lại" có hai cách đo, không lẫn với nhau:**
   - **Tỷ trọng mua lại** = % giao dịch/kỳ premium năm 2026 đến từ người **đã từng mua premium** (từ 06/2024). Có cho cả 3 sản phẩm. Không bị lệch do cách lấy dữ liệu, vì mọi giao dịch 2026 đều có trong file.
   - **Tỷ lệ renewal** = % kỳ premium **đã hết hạn** có mua lại. Chỉ có cho HSK và TOPIK (số sạch = kỳ bắt đầu từ 2026). JLPT chưa có số này.
3. **Gia hạn đang bị đếm thiếu ở cả 3 sản phẩm.** Store ghi nhận **2.664 lượt tự gia hạn** JLPT T1–T9 (21,6% lượt store). Nhưng chỉ 531 giao dịch trong file nối được với gói trước, nên phần còn lại đang bị tính là **mua mới**. Nguyên nhân nhiều khả năng là bước xuất dữ liệu chỉ lấy `active=1`, làm mất đơn cũ đã bị gia hạn đè. HSK và TOPIK dùng cùng file xuất, nên rất có thể cũng bị như vậy. **Mọi tỷ lệ gia hạn dưới đây là cận dưới.**
4. **Event tracking không nối được tính năng với đơn hàng.** Ở cả 3 app, màn thanh toán (`premium_payment_scr_view`) chưa có `source`. Event mua (`in_app_purchase`, `popup_after_premium`) chỉ bắt giao dịch qua store, không bắt chuyển khoản, mã code hay web. Vì vậy phần hành vi in-app chỉ là **tương quan**, và số người mua trên BigQuery là proxy (chỉ T8–T9).

---

## 1. TL;DR

### 1.1 Bảng so sánh 3 sản phẩm

| Chỉ số (T1–T9/2026) | JLPT | TOPIK (premium TOPIK) | HSK |
|---|---|---|---|
| Giao dịch / kỳ premium 2026 | 16.023 GD | 4.611 kỳ | 3.188 kỳ |
| **Mua mới** | **77,6%** (12.427) | **91,2%** (4.206) | **95,1%** (3.033) |
| **Mua lại** (đã từng mua premium) | **22,4%** (3.596, gồm cả mua sớm) | **8,8%** (405 sau hết hạn), ~11% nếu cộng gia hạn sớm | **4,9%** (155 sau hết hạn), ~6% nếu cộng gia hạn sớm |
| % user premium 2026 là khách quay lại | 21,4% (3.271/15.297) | 8,7% (398/4.584) | 4,8% (152/3.161) |
| **Renewal sạch** (kỳ 2026 đã hết hạn, có mua lại) | Chưa đo được | **5,9%** (28/473, gói 6M) | **8,6%** (30/350, gói 3M) |
| Gói chính khi mua mới | **12M 68,7%** · 3M 17,8% · Lifetime 10,3% | **12M 40,6%** · Lifetime 31,3% · 6M 28,1% | **Lifetime 74,9%** · 3M 17,0% · 12M 7,9% |
| Khi quay lại: lên gói dài hơn | 15,1% (3M→12M: 28%) | 47,2% | 55,1% |
| Khi quay lại: mua sau khi đã hết hạn | 41% | 67% (sau >30 ngày) | 71% (sau >30 ngày) |
| **Upsell** (đang premium, mua thêm sản phẩm) | 9,4% khách premium mua cross-sell (1.440/15.297) | **6,1%** sạch (8,9% toàn bộ) | **2,4%** sạch (4,2% toàn bộ) |
| Sản phẩm upsell chủ lực | Đề dự đoán lẻ (T6–T7), JFT | Đề dự đoán (70% GD upsell) | MIA token (61%), Đề dự đoán (39%) |
| Lý do mua #1 (khảo sát sau mua) | Mở đề thi 35,0% · Luyện tập 24,1% | Không có khảo sát | Đề thi 29,6% · Luyện tập 23,6% |
| Tính năng có lift người mua cao nhất (BQ T8–T9) | Hồ sơ học tập 3,32x · Lộ trình 2,32x | Viết 3,65x · Nói 3,22x · Lộ trình 2,55x | Lộ trình 3,41x · HSKK 3,29x · Đề HSK 3.0 3,12x |
| Đơn / MAU app | 1,03% | 1,13% | 0,65% |

### 1.2 Bảy insight chính

1. **Ba sản phẩm có ba kiểu mua khác nhau.**
   - JLPT là **thuê bao năm**: 69% đơn mua mới là gói 12M.
   - TOPIK là **gói kỳ hạn theo kỳ thi**: 6M và 12M chiếm 69%.
   - HSK là **mua đứt**: 75% kỳ mua mới là Lifetime.

   Vì vậy đòn bẩy doanh thu khác nhau. JLPT và TOPIK sống nhờ gia hạn. HSK chỉ còn hai nguồn doanh thu lặp lại là user mới và gói tiêu hao (add-on).
2. **User mua theo lịch thi, không theo ngày hết hạn gói.**
   - 41% lượt mua lại JLPT xảy ra **sau** khi gói cũ đã hết hạn; với gói 3M là 46%. Ở HSK và TOPIK, khoảng 70% quay lại sau hơn 30 ngày.
   - Gói 3M JLPT tăng vọt 2–3 tháng trước mỗi kỳ thi.
   - Khoảng 55–60% lý do mua là mở đề thi và mở luyện tập.

   User đang "thuê premium cho mùa thi". Khoảng trống nằm ở giai đoạn giữa hai kỳ thi.
3. **Khi quay lại, user sẵn sàng cam kết dài hơn.**
   - Ở TOPIK, 47% lượt mua lại lên gói dài hơn. Ở HSK là 55%.
   - Ở JLPT, 28% user gói 3M quay lại lên 12M, nhưng 88% user gói 12M giữ nguyên 12M.

   Nên dùng **ưu đãi nâng gói** khi user quay lại, thay vì giảm giá cùng gói.
4. **Upsell bán theo sự kiện, chưa theo nhu cầu luyện hằng ngày.**
   - Đề dự đoán là sản phẩm add-on lớn nhất ở cả 3 app, nhưng chỉ bán quanh kỳ thi.
   - Gói AI tiêu hao bán rất ít: HSK khoảng 10 đơn/tháng, và chỉ 9% người mua HSK chọn lý do "tính năng AI".
   - Khoảng một nửa lượt upsell xảy ra **sau hơn 90 ngày** kể từ đầu kỳ premium, tức là sát kỳ thi.
5. **Lượt xem paywall tăng nhưng thanh toán không tăng theo.**
   - HSK: lượt xem màn Premium tăng gấp đôi từ T8, nhưng số user tới màn thanh toán đi ngang. Tỷ lệ chuyển từ màn Premium sang màn thanh toán giảm từ 43–48% xuống 21–24%.
   - JLPT: tỷ lệ bỏ thanh toán T7–T9 là 68–71%, năm trước 52–63%.
   - TOPIK: sau UI v2, traffic paywall từ Đề thi giảm 85%.

   Nút thắt nằm ở **bước thanh toán và ưu đãi**, không phải ở độ phủ paywall.
6. **Dấu hiệu sẵn sàng mua mạnh nhất là có kế hoạch học, không phải làm đề.**
   - Lộ trình có lift người mua 2,3–3,4x ở cả 3 app. Hồ sơ học tập JLPT có lift 3,32x.
   - Thi thử là cửa vào số 1 nhưng lift thấp; ở JLPT còn dưới 1 (0,85x).

   Nên dẫn user từ Thi thử sang Lộ trình hoặc Hồ sơ học tập trước khi hiện paywall.
7. **Đo lường đang làm thấp số gia hạn và chưa gắn được doanh thu cho tính năng.** Cần sửa trước khi đặt KPI gia hạn 2027 (mục 0.3–0.4 và mục 5).

---

## 2. Bóc tách gói mua theo sản phẩm

### 2.1 Cơ cấu giao dịch 2026 (T1–T9)

| Loại giao dịch | JLPT | TOPIK | HSK |
|---|---|---|---|
| Premium – mua mới | 12.427 | 4.206 kỳ | 3.033 kỳ |
| Premium – mua lại | 3.596 (gồm 496 mua sớm >30 ngày trước hạn) | 405 kỳ sau hết hạn + ~119 lượt gia hạn sớm¹ | 155 kỳ sau hết hạn + ~41 lượt gia hạn sớm¹ |
| Add-on / cross-sell khi **đang** premium | — (xem cross-sell bên dưới) | 480 GD (410 user) | 151 GD (128 user) |
| Add-on / cross-sell khi **không** có premium | 404 user chỉ mua Đề dự đoán · 524 user chỉ mua JFT | 110 GD | 93 GD (83 là Đề dự đoán) |
| Cross-sell (tổng GD) | 2.484 (Đề dự đoán lẻ 1.611 · JFT 863 · khác 10) | — | — |
| Premium EPS | — | 156 kỳ mua mới, 0 mua lại (chưa kỳ nào hết hạn) | — |
| Gói tặng (doanh thu 0) | 797 GD / 698 user | Premium <6 tháng (không tách số) | 103 premium tặng + 586 quà lượt AI `mia_custom` |

¹ Ước tính tối đa: đếm lượt gia hạn sớm trong các kỳ bắt đầu từ 2025 trở đi, nên có thể gồm một số lượt của năm 2025.

**Theo tháng** (tỷ trọng mua lại trong giao dịch/kỳ premium):

| | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 |
|---|---|---|---|---|---|---|---|---|---|
| JLPT | 24,7% | 23,6% | 22,0% | 21,6% | 23,7% | **18,8%** | 23,6% | 24,2% | 22,1% |
| TOPIK | 9,7% | 10,9% | 9,7% | 9,0% | 8,2% | 8,9% | 6,9% | 7,7% | 7,7% |
| HSK | 4,9% | 4,2% | 7,5% | 2,6% | 3,4% | 6,0% | 4,7% | 4,9% | 5,1% |

**Nhận xét:**
- Tỷ trọng mua lại JLPT ổn định ở 21–25%. T6 thấp nhất vì mùa thi kéo nhiều khách mới.
- TOPIK giảm dần từ khoảng 10% xuống 7–8%, dù đây là giai đoạn làn sóng gói 6M bán ở Q1 hết hạn. Lẽ ra tỷ trọng này phải tăng.
- HSK đứng ở mức rất thấp (3–7%). Lý do: 75% user mua Lifetime nên không còn gì để gia hạn.

### 2.2 Gói khách mua khi mua mới và khi quay lại

| Gói | JLPT mua mới | JLPT mua lại | TOPIK mua mới | TOPIK mua lại | HSK mua mới | HSK mua lại |
|---|---|---|---|---|---|---|
| 3M | 17,8% | 26,2% | — | — | 17,0% | 34,8% |
| 6M | 0,7% | 0,9% | 28,1% | 35,1% | 0,1% | — |
| 12M | 68,7% | 67,0% | 40,6% | 40,2% | 7,9% | 16,1% |
| Lifetime | 10,3% | 5,1% | 31,3% | 24,7% | 74,9% | 49,0% |
| Bundle 12M + Đề dự đoán | 2,3% | 0,7% | — | — | — | — |
| **Gói kèm AI/MIA** (nằm trong các dòng trên) | Plus/AI Plus: 12 GD | | 3,9% | 4,4% | **31,5%** | 34,8% |

**Nhận xét:**
- **JLPT:** khách mua lại dùng gói 3M nhiều hơn khách mới (26% so với 18%). Gói 3M có tỷ trọng mua lại cao nhất (29,9% lượt 3M là khách cũ), đúng mô hình "mua lại theo mùa thi". Gói bundle 12M + Đề dự đoán gần như chỉ hút khách mới (291 mới, 25 mua lại).
- **TOPIK:** cơ cấu gói khi mua lại gần giống mua mới. Không có gói 3M trả phí; các gói 3M khuyến mãi được xếp vào gói tặng.
- **HSK:** gói MIA kèm premium chiếm khoảng 1/3 lượt bán, cao hơn hẳn TOPIK (khoảng 4%). User HSK chấp nhận trả cho AI khi AI được **gói chung** với premium, nhưng ít mua AI tiêu hao riêng (mục 2.5).

### 2.3 Hướng nâng/hạ gói khi quay lại

| | JLPT (n=3.596, gồm mua sớm) | TOPIK (n=411) | HSK (n=158) |
|---|---|---|---|
| Lên gói dài hơn | 15,1% | **47,2%** | **55,1%** |
| Giữ nguyên | 80,7% | 45,7% | 41,1% |
| Xuống gói ngắn hơn | 4,2% | 7,1% | 3,8% |

**Ma trận JLPT** (gói liền trước → gói mua lại):

| Trước \ Sau | 12M | 3M | Lifetime | Khác | Tổng |
|---|---|---|---|---|---|
| 12M | **2.039 (88%)** | 120 (5%) | 144 (6%) | 21 | 2.324 |
| 3M | **337 (28%)** | 812 (68%) | 31 (3%) | 11 | 1.191 |
| Lifetime | 16 | 5 | 6 | 1 | 28 |

**Nhận xét:**
- JLPT có ít upsell khi mua lại, vì 12M đã là gói chính. Dư địa nằm ở nhóm **3M → 12M** (hiện 28%) và **12M → Lifetime** (hiện 6%).
- TOPIK và HSK có tỷ lệ lên gói rất cao. Riêng HSK: 76/155 kỳ mua lại là Lifetime, tức là khách quay lại thường "mua đứt luôn".
- Số TOPIK và HSK ở bảng trên tính trên mọi lượt mua lại trong năm 2026, gồm cả kỳ bắt đầu trước 2026 (nhóm bị lệch chọn mẫu). Chỉ nên dùng để xem **hướng** nâng/hạ gói.

### 2.4 Thời điểm quay lại

| | JLPT | TOPIK | HSK |
|---|---|---|---|
| Mua sớm (>30 ngày trước hạn) | 13,8% | (gia hạn sớm, tính riêng) | (gia hạn sớm, tính riêng) |
| Quanh hạn (JLPT: ±30 ngày; TOPIK/HSK: 0–30 ngày sau hạn) | 44,9% | 33,3% | 29,1% |
| 1–6 tháng sau hạn | 27,4% | 41,6% | 44,9% |
| >6 tháng sau hạn | 13,0% | 25,1% | 25,9% |

**Nhận xét:**
- Với JLPT, gói trước là 3M thì 46% quay lại sau khi đã hết hạn. Gói trước là 12M thì 38%.
- Ở TOPIK và HSK, khoảng 2/3 user quay lại sau hơn 1 tháng, và 1/4 sau hơn 6 tháng, tức là **bỏ qua cả một kỳ thi** rồi mới quay lại.
- Một nhắc gia hạn ở mốc hết hạn chỉ chạm được khoảng 30–45% số người sẽ quay lại. Phần còn lại cần kích hoạt theo **lịch thi kế tiếp**.

### 2.5 Upsell và cross-sell

**TOPIK** (480 GD upsell khi đang premium, 2026):

| Nhóm | GD | % |
|---|---|---|
| Đề dự đoán (`prediction_topik`, `prediction_topik105`) | 334 | 69,6% |
| MIA/AI (`mia_25uses`, `grammar_analysis`…) | 131 | 27,3% |
| Video | 15 | 3,1% |

- Đề dự đoán TOPIK bán gần như toàn bộ cho user đang có premium: chỉ 17/351 GD (5%) đến từ user không có premium. Đây là **upsell thật**.
- Upsell xảy ra muộn: 46% sau hơn 90 ngày từ đầu kỳ, 10% ngay trong ngày mua premium. User đang có gói 12M (185 GD) và Lifetime (177 GD) mua nhiều nhất.
- T9 có 166 GD add-on, trong đó 151 là `migii_topik_mia_25uses`, phần lớn mua khi **không** có premium (90 GD MIA/AI ngoài premium cả năm). Cần xác minh đây có phải đơn tặng không, trước khi coi là tín hiệu tăng trưởng.

**HSK** (151 GD upsell khi đang premium, 2026):

| Nhóm | GD khi đang premium | GD khi không có premium |
|---|---|---|
| MIA/AI (`mia_token`, `mia_token_writing`…) | 92 | 10 |
| Đề dự đoán (`prediction_hsk(_hskk)`) | 59 | **83** |

- **Đề dự đoán HSK là sản phẩm cửa vào, không phải upsell:** 58% GD đến từ user chưa có premium. Ngược lại với TOPIK.
- 72% GD upsell đến từ user Lifetime (108/151). Nhóm này không còn gì để gia hạn, nên gói tiêu hao là nguồn thu lặp lại duy nhất từ họ. Dù vậy, tỷ lệ upsell của nhóm Lifetime vẫn thấp nhất (3,6%).
- Quà lượt AI `mia_custom` đã phát cho 517 user. Sau đó chỉ 3,7% mua gói AI trả phí và 7,9% mua premium. **Quà đang thay thế nhu cầu mua lượt**, chưa kích thích được nhu cầu.

**JLPT** (cross-sell, 2026):

| Sản phẩm | GD | Khách premium mua | Chỉ mua sản phẩm này | Thực nhận T1–T9 |
|---|---|---|---|---|
| Đề dự đoán lẻ | 1.611 (chỉ T6–T7) | 1.150 | 404 | 1,3% doanh thu |
| JFT (1 năm + Lifetime) | 863 | 326 | **524** | 1,7% doanh thu |
| JLCT / JOPT / Full Test | 10 | — | — | 0,1% |

- 9,4% khách premium JLPT mua ít nhất 1 sản phẩm cross-sell.
- JFT là **một tệp khách riêng**: 62% người mua JFT không mua premium JLPT. Nhóm này phù hợp để thử bán chéo sang Japan Track (JLPT + JFT).

### 2.6 Gói nào mang doanh thu (JLPT, thực nhận store + chuyển khoản, T1–T9)

| Gói | % lượt | % doanh thu | Thực nhận / lượt | % qua chuyển khoản | % lượt store tự gia hạn |
|---|---|---|---|---|---|
| 12M | 57,1% | 56,0% | ~650K | 33,9% | 24,9% |
| Lifetime | 7,6% | **23,3%** | ~2.031K | 30,9% | — |
| 3M | 17,4% | 12,0% | ~459K | 28,4% | **38,2%** |
| 12M + Đề dự đoán | 4,5% | 5,1% | ~747K | 36,7% | — |
| Đề dự đoán lẻ | 8,4% | 1,3% | ~103K | 30,2% | — |
| JFT 1 năm + Lifetime | 4,3% | 1,7% | — | 58,0% / 18,2% | — |

- **Doanh thu từ GD mua lại ≈ 20%** tổng doanh thu ước tính. Giá trị trung bình mỗi GD mua lại thấp hơn mua mới khoảng 9%, vì khách cũ chọn 3M nhiều hơn và ít chọn Lifetime hơn.
- Lifetime chỉ chiếm 7,6% lượt nhưng mang 23,3% doanh thu.
- 38% lượt gói 3M trên store là **tự gia hạn**. Đây là nhóm đang bị tính nhầm thành mua mới (mục 0.3).

**Tỷ trọng mua lại JLPT theo thị trường và nền tảng:**

| US | VN | JP | ID | KR | TW | Android | iOS | Web |
|---|---|---|---|---|---|---|---|---|
| 43,6% | 23,8% | 20,7% | 16,6% | 16,5% | **16,0%** | 24,0% | 21,6% | 17,9% |

TW có tỷ trọng mua lại thấp nhất. Mục tiêu "TW revenue x2" (KR4 của STRATEGY) vì vậy đang dựa gần như hoàn toàn vào khách mới.

### 2.7 Gói tặng

- **JLPT:**
  - 797 GD tặng cho 698 user, chủ yếu `pre5days` và `pre1months`.
  - **48% đến tay người đã từng trả phí.**
  - Trong 364 người chưa từng mua, 36 người (9,9%) mua premium sau đó. Thời gian chuyển đổi trung vị khoảng 26 ngày.
- **HSK:** 103 lượt premium tặng và 586 lượt quà AI `mia_custom` (mục 2.5).
- Cả hai app đều chưa tách đo "tặng khách mới" và "tặng khách cũ", nên chưa biết gói tặng thực sự giúp **mua mới** hay chỉ giúp **giữ chân** khách đã trả tiền.

---

## 3. Hành vi in-app dẫn tới mua (event tracking)

### 3.1 Phễu mua trên app

| Chỉ số (cộng T1–T9) | JLPT | TOPIK | HSK |
|---|---|---|---|
| User vào màn thanh toán / MAU | 9,0% | 10,0% | 7,5% |
| Đơn (mọi kênh) / user vào màn thanh toán | 11,5% | 11,3% | 8,6% |
| Đơn / MAU | 1,03% | 1,13% | 0,65% |

Đơn gồm cả chuyển khoản, mã code và web; màn thanh toán chỉ tính trên app. Các tỷ lệ trên vì vậy là **chỉ báo**, không phải CR chính xác.

**Tín hiệu theo từng app:**
- **JLPT:**
  - Tỷ lệ bỏ thanh toán giữa chừng (`dialog_payment_fail_scr_view` / `premium_payment_scr_view`) là 61,9–70,8%. Mức T7–T9 (68–71%) cao hơn cùng kỳ 2025 8–16pp.
  - Số user vào màn thanh toán T9 thấp hơn năm trước 10%.
  - Tỷ lệ chọn gói trên màn Premium T9: ID 19,8%, JP 17,8%, TW 14,8%, KR 14,4%, VN 13,9%. Mọi market đều giảm sau mùa thi.
- **HSK:**
  - Lượt xem `premium_scr_view` tăng gấp đôi ở T8 (13K → 24,7K) nhờ thêm điểm vào mới, nhưng `premium_payment_scr_view` đi ngang (4,3–5,9K).
  - CTR popup auto-sale giảm từ khoảng 24% (T1–T5) xuống 9,6–9,8% (T8–T9). Popup đang hiện dày hơn nhưng ít người bấm hơn.
- **TOPIK:**
  - Từ T5 (Premium V2), `purchase_initiated` tăng từ dưới 100 lên khoảng 900/tháng. Đây là do đổi luồng đo, không so trước/sau được.
  - Nguồn vào màn thanh toán từ Đề thi Full giảm từ 2.081 (T1) xuống 320 (T9), tức −85% sau UI v2.

### 3.2 User gặp paywall ở đâu và có bấm nâng cấp không

| App | Nguồn paywall lớn nhất | Tỷ lệ bấm nâng cấp cao nhất |
|---|---|---|
| JLPT | Luyện tập: 68,7% lượt màn khóa (T9); Thi thử 16,9%; Lý thuyết 11,2% | Lộ trình 55,4% · Nghe 46–52% · Thi thử 46,5% · Luyện tập 39,2% |
| TOPIK | Từ vựng: 48% user vào màn thanh toán (T9); 42% không có source | Tài liệu 41–57% (đã mất tracking từ T8) · Đề thi 34–43% · Phát âm 32–38% · Luyện tập 25–29% · Giới hạn từ vựng 11–17% |
| HSK | Tab Premium (10,5K user T9), paywall sau Thi online (5,3K), paywall chung (2,8K) | Đề HSKK 56,8% · Thi thử 47,3% · Tài liệu 38,9% · Luyện nói HSKK 22,1% |

**Nhận xét:** ở cả 3 app, user bấm nâng cấp nhiều nhất khi bị chặn **giữa lúc đang làm đề hoặc luyện một kỹ năng thi**. Các paywall đặt ở luyện tập miễn phí, hoặc ở giới hạn từ vựng dạng gamification, thì chuyển đổi kém hơn.

### 3.3 Lý do mua (khảo sát sau mua)

| Lý do | JLPT | HSK |
|---|---|---|
| Mở đề thi / thi thử | 35,0% | 29,6% |
| Mở luyện tập | 24,1% | 23,6% |
| Bỏ quảng cáo | 12,6% | 6,7% |
| Lộ trình | 9,6% | 8,6% |
| Tính năng AI | — | 9,0% |
| Lý thuyết | 3,7% | 7,2% |
| Offline / Ebook / PDF / động lực | 12,1% | 13,4% |

TOPIK không có khảo sát sau mua trong bộ dữ liệu này.

Khoảng 53–59% lý do mua xoay quanh **làm đề và luyện tập**. Điều này khớp với việc người mua đi theo lịch thi (mục 2.4). AI chỉ là lý do của 9% người mua HSK, dù HSK đã bán gói MIA kèm premium cho khoảng 1/3 kỳ mua.

### 3.4 Người mua đã dùng gì trước khi mua (BigQuery T8–T9, tương quan)

| App | Lift cao nhất | Lift thấp nhất |
|---|---|---|
| JLPT | Hồ sơ học tập 3,32x · Lộ trình 2,32x · Luyện tập 1,32x | **Thi thử 0,85x** |
| TOPIK | Viết 3,65x · Nói 3,22x · TV nâng cao 3,06x · Thi thử online 2,60x · Lộ trình 2,55x | EPS 0,70x |
| HSK | Lộ trình 3,41x · HSKK 3,29x · Đề HSK 3.0 3,12x · Viết 2,62x | Beginner hub 0,93x |

Tính năng dùng **ngay trước lần mua đầu** (JLPT): Luyện tập 39,7% · Lộ trình 17,5% · Thi thử 14,3% · Hồ sơ học tập 13,9%.

**Nhận xét:**
- **Lộ trình có lift cao ở cả 3 app.** User đã đặt mục tiêu hoặc theo kế hoạch học là nhóm sẵn sàng trả tiền nhất.
- Viết và Nói (TOPIK, HSK) có lift cao, nhưng phần lớn là do **trình độ**: chỉ user TOPIK II hoặc HSK3+ mới dùng. Tính trong cùng tệp TOPIK II, lift của Viết chỉ còn 1,61x.
- Beginner hub HSK và EPS TOPIK có lift dưới 1: tệp mới bắt đầu học chưa sẵn sàng trả tiền. Chỉ 0,10% user HSK Beginner chuyển đổi, so với 0,39% ở HSK4.

### 3.5 Tính mùa vụ của đơn hàng

| App | Đỉnh đơn | Sản phẩm tạo đỉnh |
|---|---|---|
| JLPT | T6 (4.006 đơn, 2,6x tháng thường) | Đề dự đoán lẻ 1.302 + bundle 210; gói 3M tăng ở T3–T5 và T9 |
| TOPIK | T3 (982 đơn) | Đề dự đoán kỳ 105 (95 đơn) + premium 877; kỳ 108 (T9) mới bán được 6 đơn 🔴 |
| HSK | T8 (599 đơn) | Đề dự đoán 119 đơn (đã tắt 14/09); làm ARPU T8 giảm 17,6% |

---

## 4. Insight hành vi mua (kết hợp in-app và gói thực tế)

### Insight 1: Mỗi app cần một mô hình doanh thu riêng

| | Kiểu mua | Doanh thu lặp lại đến từ | Rủi ro |
|---|---|---|---|
| **JLPT** | Thuê bao 12M, mua lại 22% | Gia hạn 12M và nâng 3M → 12M | Tự gia hạn đang bị đếm thành mua mới, nên chưa biết churn thật |
| **TOPIK** | Gói 6M/12M theo kỳ thi | Gia hạn khi gói 6M/12M hết hạn và Đề dự đoán mỗi kỳ | Renewal sạch chỉ 5,9%, trong khi 53% kỳ premium sẽ hết hạn trong 2026–2027 |
| **HSK** | Mua đứt Lifetime (75%) | Chỉ có user mới và gói tiêu hao | Tệp Lifetime ngày càng lớn nhưng không còn gì để bán thêm (upsell 3,6%) |

**Hàm ý:** không áp một chiến thuật monetization chung cho cả dòng Migii. JLPT và TOPIK cần **luồng gia hạn**. HSK cần **sản phẩm tiêu hao gắn với việc luyện thi** (lượt chấm viết/nói, đề mới mỗi kỳ).

### Insight 2: User "thuê premium cho mùa thi"

Bằng chứng từ 3 phía:
- **Gói mua:** gói ngắn (3M) tăng 2–3 tháng trước kỳ thi. Khoảng 41–71% lượt mua lại đến sau khi gói đã hết hạn.
- **In-app:** lý do mua là đề và luyện tập. Paywall chuyển đổi tốt nhất khi user đang làm đề. Thời điểm upsell dồn về hơn 90 ngày sau đầu kỳ, tức sát kỳ thi.
- **Giữ chân:** DAU/MAU của cả 3 app đi ngang (JLPT 6,6%, HSK 5,9%, TOPIK 6,9–7,8%). JLPT và HSK chưa ship Retention Bundle (Trục 0); TOPIK mới có Làm lại câu sai.

**Hàm ý:** nhịp mua bám theo nhịp thi. Muốn tăng gia hạn thì phải giữ user học **giữa hai kỳ thi**. Đây đúng là bài toán Trục 0 của STRATEGY. Dữ liệu mua hàng xác nhận rằng không xử lý Trục 0 thì gia hạn sẽ không tăng.

### Insight 3: Khách quay lại muốn cam kết dài hơn, cần bán nâng gói

- TOPIK 47% và HSK 55% lượt mua lại lên gói dài hơn. Riêng HSK, một nửa lượt mua lại là Lifetime.
- JLPT: 28% khách 3M lên 12M. Nhưng chỉ 6% khách 12M lên Lifetime, trong khi Lifetime mang 23% doanh thu với giá trị mỗi lượt gấp khoảng 3 lần gói 12M.

**Hàm ý:** ưu đãi win-back nên là **"lên 12M / Lifetime"**, không phải "giảm giá gia hạn cùng gói".

### Insight 4: Đề dự đoán đóng hai vai trò khác nhau ở hai app

- **TOPIK:** 95% GD Đề dự đoán đến từ user đang premium. Đây là upsell cho khách hiện tại.
- **HSK:** 58% GD Đề dự đoán đến từ user chưa có premium. Đây là sản phẩm cửa vào. Đơn T8 chủ yếu đến từ user cũ, và làm ARPU giảm.
- **JLPT:** 1.150 khách premium mua lẻ, 404 user chỉ mua Đề dự đoán. Bundle 12M + Đề dự đoán hút chủ yếu khách mới và mang 5,1% doanh thu, nhiều hơn bán lẻ (1,3%).

**Hàm ý:**
- JLPT nên bán Đề dự đoán dưới dạng **bundle với premium** để lấy khách mới. TOPIK nên bán như **add-on mỗi kỳ** cho khách đang có premium.
- HSK cần xem lại giá và cách bán trước khi chạy lại.
- TOPIK kỳ 108 (thi T10) mới có 6 đơn: cần kiểm tra luồng mở bán **ngay**.

### Insight 5: User đã có ý định mua, nhưng rơi ở màn thanh toán

- JLPT: bỏ thanh toán 68–71%, trong khi tỷ lệ chuyển khoản tăng lên khoảng 31% số lượt chọn phương thức. User đang tìm cách thanh toán ngoài store.
- HSK: thêm điểm vào paywall làm lượt xem tăng gấp đôi nhưng số user tới màn thanh toán không đổi. Popup sale hiện dày hơn thì CTR giảm từ 24% xuống dưới 10%.
- TOPIK: UI v2 cắt mất nguồn paywall Đề thi, vốn là nguồn có ý định mua cao (bấm nâng cấp 34–43%).

**Hàm ý:** ưu tiên tối ưu **bước thanh toán và ưu đãi đúng ngữ cảnh** trước khi tăng độ phủ paywall. Cụ thể: tìm lý do bỏ thanh toán JLPT, giãn tần suất popup HSK, và đưa lại entry Đề thi trên TOPIK.

### Insight 6: Có kế hoạch học là dấu hiệu sẵn sàng mua mạnh nhất

- Lộ trình có lift 2,3–3,4x ở cả 3 app. Hồ sơ học tập JLPT có lift 3,32x. Sau khi có điểm dự đoán, 56–65% user JLPT bấm luyện tiếp.
- Thi thử là cửa vào phổ biến nhất (JLPT: 24,8% user mới) nhưng lift thấp (0,85x). Completion Thi thử JLPT còn sụt từ T8.
- Tệp Beginner (HSK Beginner, EPS) chuyển đổi rất thấp.

**Hàm ý:** đặt paywall và ưu đãi **sau khi user đã có mục tiêu hoặc kế hoạch**, ví dụ khi nhận điểm dự đoán, khi bắt đầu lộ trình, hoặc khi đặt ngày thi. Không nên đặt ngay sau một đề thi thử đầu tiên. Với Beginner, nên bán gói rẻ hoặc gói khởi đầu (Starter, đã có trong PM roadmap HSK Q1/2027) thay vì Lifetime.

### Insight 7: Đo lường đang làm sai lệch quyết định về gia hạn

- 2.664 lượt tự gia hạn trên store JLPT đang bị tính là mua mới. HSK và TOPIK dùng cùng cách xuất dữ liệu, nên renewal sạch 5,9% và 8,6% có thể đang thấp hơn thực tế.
- Event `subscription_renewed` của HSK bắn 460–611 user/tháng, cao hơn cả tổng đơn (312–599). Cần xác minh event này đang đo gì.
- Không app nào gắn được `source` cho màn thanh toán, nên chưa biết tính năng nào mang doanh thu.

**Hàm ý:** cần sửa dữ liệu trước khi đặt KPI gia hạn và upsell cho 2027 (mục 5, việc P0).

---

## 5. Đề xuất (đối chiếu chiến lược)

| # | Việc | App | Chỉ số theo dõi | Gắn với chiến lược | Ưu tiên |
|---|---|---|---|---|---|
| 1 | BE xuất lại purchase-history, bỏ điều kiện `active=1` ở bước 2 để nối được lượt tự gia hạn. Tính lại renewal cho cả 3 app | Cả 3 | Renewal thật theo gói | Nền tảng cho KPI 2027 | **P0** |
| 2 | Gắn `source` cho `premium_payment_scr_view` và event mua thành công; join đơn backend (gồm chuyển khoản) theo userId vào BigQuery | Cả 3 | % đơn gán được tính năng | Đo hiệu quả Trục 1 | **P0** |
| 3 | Kiểm tra luồng mở bán Đề dự đoán TOPIK kỳ 108 | TOPIK | Đơn kỳ 108 so với kỳ 105–107 | TOPIK STAR – scale | **P0** |
| 4 | Win-back hai lớp: (a) D-14 đến D+30 quanh ngày hết hạn; (b) theo lịch thi kế tiếp cho user đã hết hạn 1–6 tháng. Ưu đãi là **nâng gói** (3M→12M, 12M→Lifetime) | JLPT, TOPIK | Tỷ trọng mua lại; % nâng gói | Trục 0, KR1 doanh thu | P1 |
| 5 | Tìm lý do bỏ thanh toán JLPT (khảo sát exit, lỗi store, giá), thử thêm phương thức thanh toán nội địa ở market có tỷ lệ chọn gói thấp (VN, TW) | JLPT | Bỏ thanh toán 70% → ≤60% | JLPT Cash Cow – protect | P1 |
| 6 | Bán AI tiêu hao đúng ngữ cảnh (hết lượt chấm viết/nói) cho tệp Lifetime; quà `mia_custom` chuyển sang dạng có điều kiện | HSK, TOPIK | Upsell sạch HSK 2,4% → ≥5% | HSK Q4 Monetization (ARPU +40%) | P1 |
| 7 | Đề dự đoán JLPT bán dạng bundle cho mùa thi T12; TOPIK bán add-on mỗi kỳ; HSK xem lại giá trước khi chạy lại | Cả 3 | Đơn và ARPPU mùa thi | Pricing/Bundle 2027 | P1 |
| 8 | Tách đo gói tặng cho khách mới và khách cũ; giảm tặng cho người đã trả phí nếu không tăng gia hạn | JLPT, HSK | % chuyển đổi sau tặng | — | P2 |
| 9 | JFT: thử bán chéo JLPT ↔ JFT cho 524 user chỉ mua JFT | JLPT | % user JFT mua premium | Japan Track bundle (2027) | P2 |

### ⚠️ Điểm lệch với chiến lược cần BO lưu ý

1. **STRATEGY chưa có KPI gia hạn hoặc upsell**, trong khi đây là đòn bẩy chính của JLPT và TOPIK. Đề xuất bổ sung cho 2027: tỷ trọng mua lại, renewal sạch theo gói, và upsell sạch. Nên đặt mức sau khi đã làm việc P0 số 1, vì số hiện tại là cận dưới.
2. **HSK strategy định hướng gói Plus/Max theo tháng/năm**, nhưng 75% kỳ mua mới HSK là Lifetime. Chuyển sang thuê bao có thể làm giảm CR. Nên A/B pricing trước khi đổi (PM roadmap đã đặt pricing test ở Q1/2027).
3. **KR4 (TW revenue x2)** đang dựa vào khách mới: tỷ trọng mua lại ở TW chỉ 16%, thấp nhất trong các market JLPT. Cần thêm luồng gia hạn riêng cho TW.
4. **Bundle Track (cross-sell ARPU +30%, 2027)** hiện chưa có baseline: purchase-history tách theo từng app nên không thấy được user mua nhiều app. Tín hiệu duy nhất là 27% user EPS (42/157) cũng có premium TOPIK. Cần trích dữ liệu cross-app trước Q2/2027.

---

## 6. Giới hạn dữ liệu

- **Cận dưới gia hạn:** lượt tự gia hạn store bị lọc ở bước xuất dữ liệu (mục 0.3).
- **Khác định nghĩa giữa các app:** JLPT đếm giao dịch, gồm cả mua sớm; HSK và TOPIK đếm kỳ premium, tách riêng gia hạn sớm. Số gia hạn sớm của HSK/TOPIK là ước tính tối đa.
- **Lệch chọn mẫu:** file chỉ gồm user có giao dịch từ 01/01/2026. Tỷ trọng mua lại năm 2026 không bị ảnh hưởng. Hướng và thời điểm mua lại của HSK/TOPIK gồm cả kỳ bắt đầu trước 2026, nên chỉ dùng để xem xu hướng.
- **JLPT chưa có renewal theo kỳ hết hạn:** dữ liệu gói JLPT là bảng tổng hợp, không có danh sách theo user.
- **Event tracking:** chỉ bắt giao dịch qua store. Người mua trên BigQuery là proxy, chỉ có T8–T9 (mùa có nhiều sự kiện). Lift là tương quan và bị nhiễu theo trình độ.
- **Doanh thu theo loại giao dịch** chỉ có cho JLPT, và là ước tính phân bổ theo giá niêm yết.
- **Không có dữ liệu hoàn tiền hoặc huỷ.** Thời hạn gói được suy ra từ tên SKU.

---

## Phụ lục: Cách tính

| Chỉ số | JLPT | HSK / TOPIK |
|---|---|---|
| Mua mới | GD Premium 2026 của user **chưa từng** mua Premium từ 06/2024 | Kỳ premium bắt đầu T1–T9/2026 có `ky_so = 1` (sheet `DS_renewal`) |
| Mua lại | GD Premium 2026 của user **đã từng** mua Premium (gồm cả mua sớm, mua chồng) | Kỳ premium bắt đầu T1–T9/2026 có `ky_so > 1` (mua sau khi kỳ trước hết hạn). Gia hạn sớm = tổng `so_lan_gia_han_som` |
| Hướng gói | Gói liền trước → gói của GD mua lại | `goi_cuoi` → `goi_mua_lai`, thứ tự 3M < 6M < 12M < Lifetime |
| Thời điểm | So với ngày hết hạn ước tính của gói liền trước | `so_ngay_quay_lai` kể từ ngày hết hạn |
| Upsell | Cross-sell: Đề dự đoán lẻ, JFT, JLCT, JOPT, Full Test | Sheet `DS_upsell`, `ngay_mua` trong T1–T9/2026, tách theo `trang_thai_premium` |
| Phễu in-app | `premium_payment_scr_view`, `dialog_payment_fail_scr_view`, `premium_package_click` | HSK: `premium_scr_view` → `premium_payment_scr_view`. TOPIK: `unlock_scr_view` → `unlock_upgrade_click`, `premium_payment_scr_view` × `source` |
| Đơn / MAU | Số đơn Power BI / MAU app (GA4) | Tổng đơn purchase-history / MAU chủ động (GA4) |

## Related

- [[2026-10-06-hsk-upsell-renewal]] · [[2026-10-06-topik-upsell-renewal]]
- [[2026-10-07-jlpt-t1-t9-bao-cao]] · [[2026-10-06-hsk-feature-effectiveness-t1-t9]] · [[2026-10-06-topik-feature-effectiveness-t1-t9]]
- [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]]
