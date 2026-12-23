# Migii TOPIK: tỷ lệ Upsell & Renewal (06/2024 – 10/2026)

**Ngày phân tích:** 06/10/2026 (cập nhật: tách riêng premium EPS khỏi premium TOPIK)
**Nguồn:** `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet `TOPIK` (5.263 user, 6.989 giao dịch, trong đó 61 giao dịch trống tên gói bị loại)
**File chi tiết:** [[2026-10-06-topik-upsell-renewal.xlsx]]
- Các sheet `Tong_quan / Renewal / Upsell / DS_renewal / DS_upsell` dành cho **premium TOPIK**
- Các sheet `EPS_*` dành cho **premium EPS**
- Sheet `Phan_loai_SKU` liệt kê phân loại gói

**Liên quan:** [[STRATEGY_4M_2026-2028]], [[2026-10-06-hsk-upsell-renewal]]

---

## 0. Cách lấy dữ liệu (đọc trước khi dùng số)

File purchase-history được trích xuất theo 2 bước (theo sheet `Ghi chu` của file gốc):

1. **Chọn user:** lấy những user có **ít nhất 1 giao dịch active từ 01/01/2026**. Mốc ngày tính theo giờ DB. TOPIK có 5.263 user thỏa điều kiện.
2. **Truy ngược lịch sử:** với mỗi user ở bước 1, lấy **toàn bộ giao dịch active từ 01/06/2024 đến nay**.

**Hệ quả:** giao dịch trước 2026 chỉ có trong file nếu user đó **có mua thêm từ 2026**. User mua trong năm 2024–2025 rồi không mua gì nữa **không có trong file**. Vì vậy:
- **Kỳ premium bắt đầu trước 2026** gần như chắc chắn được nối tiếp bởi một giao dịch năm 2026. Renewal và upsell của nhóm này cao bất thường (renewal 91%) do **cách lấy dữ liệu**, không phản ánh hành vi thật.
- **Kỳ premium bắt đầu từ 2026** không bị ảnh hưởng: mọi user mua từ 2026 đều có trong file, dù sau đó có mua lại hay không. Báo cáo gọi đây là **"số sạch"** và **chỉ dùng số sạch để ra quyết định**.
- Cột "Toàn bộ dữ liệu" vẫn được giữ để đối chiếu, nhưng **không** được dùng làm tỷ lệ renewal hay upsell thực tế.

## 1. TL;DR

**Premium TOPIK** (không gồm EPS):

| Chỉ số | Toàn bộ dữ liệu | **Số sạch (kỳ/user bắt đầu từ 2026)** |
|---|---|---|
| **Renewal** (mua premium sau khi hết hạn) | 48,1% (452/939 kỳ) | **5,9% (28/473 kỳ)** |
| Renewal trong 30 ngày sau hết hạn | 20,6% (148/720) | **5,6% (15/270)** |
| Gia hạn sớm (mua thêm khi còn hạn) | 5,3% (52/984) | 1,0% (5/478) |
| **Upsell** (đang premium, mua MIA/AI/prediction/video) | 8,9% (430/4.841 user) | **6,1% (260/4.260 user)** |

**Premium EPS** (157 user, toàn bộ mua từ năm 2026):
- **Chưa đo được renewal**, vì chưa có kỳ EPS nào hết hạn. Gói EPS 6M đầu tiên (mua 16/04/2026) sẽ hết hạn ngày 16/10/2026.
- **Upsell 7,0% (11/157 user)**: MIA/AI 5 user, prediction 4 user, video 4 user.
- Có 42/157 user EPS đồng thời có premium TOPIK.

Các điểm chính:
- **Cột "Toàn bộ dữ liệu" bị thổi phồng do logic lấy dữ liệu** (xem mục 0). Dữ liệu chọn user có đơn từ 01/01/2026 rồi truy ngược lịch sử, nên kỳ premium bắt đầu trước 2026 có renewal 91%, còn kỳ bắt đầu từ 2026 chỉ 5,9%. **Chỉ dùng cột số sạch.**
- **Renewal gói TOPIK 6 tháng chỉ khoảng 6%.** Toàn bộ kỳ sạch đã hết hạn đều là gói 6M mua trong khoảng 01–04/2026. Phần lớn mới hết hạn trong Q3/2026, nên đây là cận dưới.
- 43% lượt renewal xảy ra **sau hơn 90 ngày** kể từ khi hết hạn. User TOPIK có xu hướng quay lại theo kỳ thi chứ không gia hạn liền.
- **Upsell TOPIK do prediction dẫn dắt** (304/430 user upsell), khác với HSK nơi MIA/AI dẫn dắt. MIA/AI mới đạt 2,9% user premium, video 0,3%.

## 2. Định nghĩa & quy tắc

| Khái niệm | Cách tính |
|---|---|
| Premium TOPIK – thường | pre6months, pre12months, preforevermonths, migii_topik_12months_70(_auto), migii_topik_12months_50, migii_topik_forever_70 |
| Premium TOPIK – AI kèm premium | migii_topik_ai_6_months (6M), migii_topik_ai_1_year (12M), migii_topik_ai_forever (vĩnh viễn) |
| **Premium EPS** (phân tích riêng) | migii_topikeps_6months (6M), migii_topikeps_12months (12M), migii_topikeps_forever (vĩnh viễn), migii_eps_6months_30 (6M) |
| Premium tặng (loại, dưới 6 tháng) | pre3days, pre5days(_event), pre7days, pre15days, pre1months(_event), pre3months(_event), migii_topik_3months_50(_1), migii_topik_3months_70_1 |
| Gói upsell | MIA/AI: migii_topik_mia_*, miapro(_sale_40), miaplus(_sale_30), mia_pre5use, grammar_analysis_* / grammar_ana_300. Prediction: prediction_topik, prediction_topik105. Video: migii_topik_video, video_100 |
| **Tách TOPIK / EPS** | Hai timeline premium độc lập. Mua EPS không tính là gia hạn hay renewal của premium TOPIK, và ngược lại |
| **Renewal** | Mua premium **cùng dòng** (TOPIK→TOPIK, EPS→EPS) **sau khi** kỳ trước đã hết hạn |
| **Gia hạn sớm** | Mua premium cùng dòng khi kỳ hiện tại còn hạn (cách lần mua premium trước ≥1 ngày). Thời hạn được cộng dồn |
| Mua trùng / đổi gói trong ngày | Premium mua trong vòng 1 ngày sau lần mua trước. Không cộng dồn, lấy hạn dài nhất, không tính là gia hạn sớm |
| Gói AI kèm premium | Mua khi còn hạn: chỉ tính gia hạn sớm, **không** tính upsell. Mua sau khi hết hạn: tính renewal (đánh dấu "renewal lên AI") |
| **Upsell** | User đang trong kỳ premium còn hạn của dòng đó (kể cả vĩnh viễn) mua gói upsell. Một user có cả 2 dòng premium thì có thể được tính upsell ở cả hai |
| Mẫu số renewal | Các kỳ premium có thời hạn, đã hết hạn trước 06/10/2026 |

Đã xác nhận với product owner (06/10/2026):
- Gói `migii_topik_*months_50/70` là premium khuyến mãi.
- Các gói MIA TOPIK (miapro, miaplus, mia_*) không kèm premium, nên được tính là upsell.

## 3. Renewal: premium TOPIK

### 3.1 Trạng thái 5.293 kỳ premium TOPIK

| Trạng thái | Số kỳ |
|---|---|
| Còn hạn | 2.822 (53%) |
| Vĩnh viễn | 1.532 (29%) |
| Hết hạn → Không mua lại | 487 |
| Hết hạn → Renewal | 452 |

Khác với HSK, TOPIK chủ yếu bán gói có thời hạn (6M/12M), nên **renewal là đòn bẩy doanh thu lớn hơn nhiều**. Có 2.822 kỳ đang còn hạn, sẽ lần lượt hết hạn trong 2026–2027.

### 3.2 Độ lệch dữ liệu: vì sao phải dùng số sạch

Nguyên nhân nằm ở logic lấy dữ liệu (mục 0). Một kỳ premium bắt đầu trước 2026 chỉ có mặt trong file nếu user đó có giao dịch từ 01/01/2026, và giao dịch đó thường chính là lần mua lại. Kỳ bắt đầu từ 2026 thì được lấy đủ, kể cả user không bao giờ quay lại.

| Quý bắt đầu kỳ | Kỳ hết hạn | Renewal | Tỷ lệ |
|---|---|---|---|
| 2024-Q2 → 2025-Q4 | 466 | 424 | **91,0%** (bị thổi phồng) |
| 2026-Q1 | 447 | 28 | 6,3% |
| 2026-Q2 | 26 | 0 | 0,0% |
| **Tổng kỳ bắt đầu từ 2026** | **473** | **28** | **5,9%** |

Xét theo quý hết hạn: 488 kỳ hết hạn trong 2026-Q3, chỉ 47 kỳ có renewal (9,6%). Đây là làn sóng gói 6M bán trong Q1/2026 vừa hết hạn.

### 3.3 Hành vi renewal (toàn bộ 452 lượt)

- **Thời gian quay lại:** 19% trong 0–7 ngày, 16% trong 8–30 ngày, 21% trong 31–90 ngày, **43% sau hơn 90 ngày**.
- **Gói mua lại so với gói hết hạn:** cùng thời hạn 215, lên vĩnh viễn 108, lên dài hơn 98, xuống ngắn hơn 31.
- **Renewal lên gói AI kèm premium:** 19/452 (4%), gồm ai_6_months 14 và ai_forever 5.
- SKU mua lại nhiều nhất: pre12months 174, pre6months 156, preforevermonths 102.

## 4. Upsell: premium TOPIK

### 4.1 Tổng quan

| | User | % trên 4.841 user premium TOPIK |
|---|---|---|
| Upsell (bất kỳ) | **430** | **8,9%** |
| – Prediction | 304 | 6,3% |
| – MIA/AI | 140 | 2,9% |
| – Video | 13 | 0,3% |

**Số sạch (user có premium đầu tiên từ 2026): 260/4.260 = 6,1%.** Theo quý: Q1 7,6%, Q2 7,0%, Q3 3,9%. Q3 thấp hơn một phần vì cửa sổ quan sát còn ngắn (42% upsell xảy ra sau hơn 90 ngày).

### 4.2 Theo gói upsell

| SKU | User | Giao dịch |
|---|---|---|
| prediction_topik | 165 | 191 |
| prediction_topik105 | 142 | 159 |
| migii_topik_mia_25uses | 101 | 102 |
| migii_topik_grammar_analysis_3m | 22 | 23 |
| migii_topik_miapro | 8 | 8 |
| migii_topik_video | 8 | 8 |
| migii_topik_video_100 | 5 | 7 |
| migii_topik_mia_100 | 5 | 6 |
| migii_topik_miaplus | 4 | 8 |
| Các gói khác (grammar 1y/300, ana_300, mia_100_turn_super, miaplus_sale_30, mia_pre5use) | ≤4 mỗi gói | 12 |

### 4.3 Theo loại premium

| Premium đầu tiên | User | Upsell | Tỷ lệ |
|---|---|---|---|
| Vĩnh viễn | 1.409 | 142 | 10,1% |
| 6M | 1.470 | 129 | 8,8% |
| 12M | 1.962 | 159 | 8,1% |
| Nhóm: Premium – thường | 4.672 | 422 | 9,0% |
| Nhóm: AI kèm premium | 169 | 8 | 4,7% |

Tại thời điểm upsell: 165 user đang có premium 12M, 159 user vĩnh viễn, 110 user 6M.

### 4.4 Thời điểm & tần suất upsell

- **Khoảng cách từ đầu kỳ premium đến lần upsell đầu tiên:** 11% cùng ngày, 8% trong 1–7 ngày, 16% trong 8–30 ngày, 23% trong 31–90 ngày, **42% sau hơn 90 ngày**. Điều này khớp với việc đề dự đoán thường được mua sát kỳ thi.
- **Mua lặp lại:** 373 user mua 1 lần, 41 user mua 2 lần, 16 user mua ≥3 lần.
- **Bối cảnh:** 113 user mua gói upsell khi chưa có premium TOPIK tại thời điểm mua (98 user chưa từng có premium TOPIK hợp lệ), và 8 user mua khi premium đã hết hạn. Các trường hợp này không tính là upsell.

## 5. Premium EPS (phân tích riêng)

| Chỉ số | Giá trị |
|---|---|
| User có premium EPS | 157 (179 giao dịch EPS) |
| Gói mở kỳ | 12M: 78 · 6M: 57 · Vĩnh viễn: 22 |
| Trạng thái kỳ | Còn hạn 135 · Vĩnh viễn 22 · **Chưa có kỳ nào hết hạn** |
| Renewal EPS | **Chưa đo được.** Kỳ 6M đầu tiên hết hạn 16/10/2026, phần lớn gói 6M mua 05–09/2026 sẽ hết hạn trong 11/2026 – 03/2027 |
| Upsell EPS | **7,0% (11/157 user)**: MIA/AI 5, prediction 4 (chủ yếu prediction_topik), video 4 (chủ yếu video_100) |
| Upsell theo gói mở kỳ | 12M: 9,0% (7/78) · 6M: 7,0% (4/57) · Vĩnh viễn: 0% (0/22) |
| Chéo với TOPIK | 42/157 user EPS cũng có premium TOPIK |

Lịch bán EPS theo tháng: 02/2026: 1 · 04: 18 · 05: 39 · 06: 26 · 07: 40 · 08: 21 · 09: 33 · 10: 1. EPS chỉ thi 1 lần/năm vào tháng 4, nên renewal EPS nhiều khả năng sẽ dồn vào trước kỳ thi 04/2027. Nên đo lại renewal EPS vào khoảng 05/2027.

## 6. Nhận định & gợi ý (đối chiếu chiến lược)

Theo [[STRATEGY_4M_2026-2028]]:
- TOPIK là sản phẩm **STAR** (thị phần #1, khoảng 39%), định hướng "scale aggressively".
- EPS-TOPIK được cập nhật UI trong app TOPIK, không tách app riêng.
- Học+Luyện chỉ rollout sang TOPIK từ 2027.
- Korea Track bundle nhắm tới cross-sell ARPU +30%.

Từ kết quả phân tích:

1. **Renewal TOPIK là đòn bẩy doanh thu lớn nhất và đang rất yếu.** 53% kỳ premium đang còn hạn, chủ yếu là gói 6M/12M, trong khi renewal sạch chỉ khoảng 6%. Gợi ý:
   - Chạy **win-back theo lịch thi TOPIK** (43% user quay lại sau hơn 90 ngày), kết hợp nhắc trước hạn D-14/D-7.
   - Đưa ưu đãi **nâng cấp lên 12M hoặc vĩnh viễn** khi gia hạn: 46% lượt renewal đã chọn gói dài hơn hoặc vĩnh viễn.
   - Theo dõi riêng **làn sóng hết hạn Q4/2026 – Q1/2027** của gói 12M. Đây sẽ là lần đầu có số renewal sạch cho gói 12M.
2. **Prediction là sản phẩm upsell chủ lực (6,3% user premium).** Nên gắn prediction với chiến dịch trước mỗi kỳ TOPIK, và có thể dùng làm móc nối cho renewal (bán kèm gia hạn premium với đề dự đoán).
3. **Upsell MIA/AI còn thấp (2,9%)**, chủ yếu là mia_25uses. Gói AI kèm premium cũng có upsell thấp (4,7%). Nên đẩy gói AI tiêu hao (lượt chấm viết/nói) vào đúng ngữ cảnh luyện viết.
4. **EPS:** với quy mô 157 user, cần chuẩn bị sẵn luồng renewal trước kỳ thi EPS 04/2027. 27% user EPS (42/157) đã có premium TOPIK, nên đây là tín hiệu ban đầu cho Korea Track bundle.
5. **Video upsell không đáng kể** (13 user TOPIK, 4 user EPS), chưa cần ưu tiên.

## 7. Giới hạn dữ liệu

- **Độ lệch do logic lấy dữ liệu** (mục 0 và mục 3.2): file chỉ gồm user có đơn từ 01/01/2026, lịch sử trước đó được truy ngược. Chỉ dùng số "từ 2026" để ra quyết định. Muốn đo đúng renewal của các kỳ bắt đầu trước 2026, cần trích lại dữ liệu theo cohort người mua (ví dụ toàn bộ user có đơn năm 2025), không lọc theo đơn năm 2026.
- **Cửa sổ quan sát ngắn:** kỳ 6M mua Q1/2026 mới hết hạn khoảng 0–3 tháng trước mốc phân tích. Gói 12M mua năm 2026 và toàn bộ gói EPS đều chưa hết hạn.
- 61 giao dịch có order_id nhưng **trống tên gói** (03–05/2026) đã bị loại.
- Không có dữ liệu hoàn tiền hoặc huỷ. Thời hạn gói được suy ra từ tên SKU.
- Một số tài khoản mua rất nhiều gói premium (ví dụ 14 gói pre12months), có thể là mua hộ hoặc đại lý. Giao dịch trong cùng 1 ngày đã được gộp, còn các giao dịch cách nhau ≥1 ngày vẫn được cộng dồn thời hạn.
