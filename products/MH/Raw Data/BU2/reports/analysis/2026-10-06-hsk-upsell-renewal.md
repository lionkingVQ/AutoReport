# Migii HSK: tỷ lệ Upsell & Renewal (06/2024 – 10/2026)

**Ngày phân tích:** 06/10/2026 (cập nhật: `migii_hsk_mia_custom` chuyển sang nhóm quà tặng / cấp tay, không còn tính là upsell)
**Nguồn:** `data/raw/purchase-history-2024-06_2026-10.xlsx`, sheet `HSK` (3.686 user, 4.850 giao dịch)
**File chi tiết:** [[2026-10-06-hsk-upsell-renewal.xlsx]] (các sheet Tong_quan / Renewal / Upsell / DS_renewal / DS_upsell / Phan_loai_SKU)
**Liên quan:** [[migii-hsk-strategy-2026]], [[STRATEGY_4M_2026-2028]], [[2026-10-06-topik-upsell-renewal]]

---

## 0. Cách lấy dữ liệu (đọc trước khi dùng số)

File purchase-history được trích xuất theo 2 bước (theo sheet `Ghi chu` của file gốc):

1. **Chọn user:** lấy những user có **ít nhất 1 giao dịch active từ 01/01/2026**. Mốc ngày tính theo giờ DB. HSK có 3.686 user thỏa điều kiện.
2. **Truy ngược lịch sử:** với mỗi user ở bước 1, lấy **toàn bộ giao dịch active từ 01/06/2024 đến nay**.

**Hệ quả:** giao dịch trước 2026 chỉ có trong file nếu user đó **có mua thêm từ 2026**. User mua trong năm 2024–2025 rồi không mua gì nữa **không có trong file**. Vì vậy:
- **Kỳ premium bắt đầu trước 2026** gần như chắc chắn được nối tiếp bởi một giao dịch năm 2026. Renewal và upsell của nhóm này cao bất thường (renewal 88%) do **cách lấy dữ liệu**, không phản ánh hành vi thật.
- **Kỳ premium bắt đầu từ 2026** không bị ảnh hưởng: mọi user mua từ 2026 đều có trong file, dù sau đó có mua lại hay không. Báo cáo gọi đây là **"số sạch"** và **chỉ dùng số sạch để ra quyết định**.
- Cột "Toàn bộ dữ liệu" vẫn được giữ để đối chiếu, nhưng **không** được dùng làm tỷ lệ renewal hay upsell thực tế.

## 1. TL;DR

| Chỉ số | Toàn bộ dữ liệu | **Số sạch (kỳ/user bắt đầu từ 2026)** |
|---|---|---|
| **Renewal** (mua premium sau khi hết hạn) | 35,0% (184/525 kỳ) | **8,6% (30/350 kỳ)** |
| Renewal trong 30 ngày sau hết hạn | 12,2% (57/469) | **5,7% (17/299)** |
| Gia hạn sớm (mua thêm khi còn hạn) | 3,5% (19/537) | 1,7% (6/356) |
| **Upsell** (đang premium, mua MIA/AI/prediction) | 4,2% (141/3.391 user) | **2,4% (73/3.079 user)** |

- **Cột "Toàn bộ dữ liệu" bị thổi phồng do logic lấy dữ liệu** (xem mục 0). Dữ liệu chọn user có đơn từ 01/01/2026 rồi truy ngược lịch sử, nên kỳ premium bắt đầu trước 2026 có renewal 88%, còn kỳ bắt đầu từ 2026 chỉ 8,6%. **Chỉ dùng cột số sạch.**
- **Renewal HSK rất thấp: khoảng 1/12 user gói 3 tháng quay lại mua.** Gần như toàn bộ kỳ đã hết hạn và quan sát được là gói 3 tháng (349/350), vì gói 12 tháng mua năm 2026 chưa hết hạn.
- 46% lượt renewal xảy ra **sau hơn 90 ngày** kể từ khi hết hạn, nên số sạch 8,6% là **cận dưới**: cửa sổ quan sát của cohort 2026 còn ngắn.
- **Upsell HSK rất thấp, chỉ khoảng 2–4%.** Gói bán chính là `migii_hsk_mia_token` (75 user) và `prediction_hsk_hskk` (52 user).
- **`migii_hsk_mia_custom` không phải gói bán.** Theo code backend, đây là dòng ghi nhận quà tặng hoặc cấp tay lượt AI (chi tiết ở mục 2.1). Có 699 dòng thuộc 517 user, và đã bị loại khỏi phân tích upsell.
- Có 76 user mua gói MIA/AI/prediction mà **chưa từng có premium hợp lệ**. Nhóm này không tính vào upsell.

## 2. Định nghĩa & quy tắc

| Khái niệm | Cách tính |
|---|---|
| Premium hợp lệ – thường | pre3months (3M), pre6months (6M), pre12months (12M), preforevermonths (vĩnh viễn) |
| Premium hợp lệ – MIA kèm premium | migii_hsk_mia_3months (3M), migii_hsk_mia_12months (12M), migii_hsk_mia_lifetime (vĩnh viễn) |
| Premium tặng (loại) | pre5days, pre7days, pre15days, pre1months (dưới 3 tháng) |
| Gói upsell | MIA/AI: migii_hsk_mia_token, mia_token_writing, mia_token_chatbot, migii_hskk_ai_25times_10, migii_hskk_ai_50times_10. Prediction: prediction_hsk, prediction_hsk_hskk |
| Loại khỏi phân tích | manual_grant_ai_quota_10 (cấp tay), **migii_hsk_mia_custom (quà tặng / cấp tay, xem mục 2.1)** |
| **Renewal** | Mua premium hợp lệ **sau khi** kỳ premium trước đã hết hạn |
| **Gia hạn sớm** | Mua premium hợp lệ khi kỳ hiện tại còn hạn (cách lần mua premium trước ≥1 ngày). Thời hạn được cộng dồn |
| Mua trùng / đổi gói trong ngày | Premium mua trong vòng 1 ngày sau lần mua trước (trùng giao dịch, mua nhiều gói cùng lúc). Không cộng dồn, lấy hạn dài nhất, không tính là gia hạn sớm |
| Gói MIA kèm premium | Mua khi còn hạn: chỉ tính gia hạn sớm, **không** tính upsell. Mua sau khi hết hạn: tính renewal (đánh dấu "renewal lên MIA") |
| **Upsell** | User đang trong kỳ premium còn hạn (kể cả vĩnh viễn) mua gói upsell |
| Mẫu số renewal | Các kỳ premium có thời hạn, đã hết hạn trước 06/10/2026. Kỳ vĩnh viễn và kỳ còn hạn bị loại |

### 2.1 Vì sao `migii_hsk_mia_custom` bị loại

Nguồn xác minh là repo `migii_hsk_api_v2`, nhánh `main`. Tất cả các luồng tạo ra dòng `migii_hsk_mia_custom` đều là luồng trao thưởng: ghi `platforms = web` hoặc `event`, không có giá và không có mã giao dịch store. Cụ thể:
- `POST /awards/custom-mia`: admin cấp lượt AI kèm số ngày Premium theo email. Lý do chọn từ danh sách cố định: "Sự kiện dùng thử", "Thi thử online", "Kích hoạt tài khoản công ty".
- `POST /awards/trial-mia`: dùng thử MiA 3 ngày, 3 lượt chấm.
- Trao giải thi thử online.
- Giải vòng quay Đấu trường: 500 hoặc 1.000 lượt chatbot, hoặc 7 ngày Premium.
- Giải "40 lượt AI" của vòng quay Trung thu.

Code sự kiện Trung thu ghi rõ đây là "giveaway row", chỉ cộng lượt và không cấp Premium. App Flutter có khai báo `productIdCustom` nhưng không dùng ở đâu, nên không thể mua qua store.

Dữ liệu mua hàng khớp với kết luận này:
- 0 dòng đến từ Android hoặc iOS.
- Ngày phát sinh trong tháng 8–9/2026 trùng chính xác lịch thi online (29–31/8, 12–18/9) và lịch vòng quay Trung thu (22–27/9).

Lưu ý: lý do "Kích hoạt tài khoản công ty" có thể gắn với hợp đồng B2B có thu tiền. Muốn tách riêng trường hợp này cần xuất thêm cột `note` của bảng purchase.

## 3. Renewal

### 3.1 Trạng thái 3.575 kỳ premium

| Trạng thái | Số kỳ |
|---|---|
| Vĩnh viễn | 2.541 (71%) |
| Còn hạn | 509 |
| Hết hạn → Không mua lại | 341 |
| Hết hạn → Renewal | 184 |

71% kỳ premium HSK là gói vĩnh viễn (preforevermonths + mia_lifetime), nên tập user có thể renewal chỉ là một phần nhỏ của tập trả phí.

### 3.2 Độ lệch dữ liệu: vì sao phải dùng số sạch

Nguyên nhân nằm ở logic lấy dữ liệu (mục 0). Một kỳ premium bắt đầu trước 2026 chỉ có mặt trong file nếu user đó có giao dịch từ 01/01/2026, và giao dịch đó thường chính là lần mua lại. Kỳ bắt đầu từ 2026 thì được lấy đủ, kể cả user không bao giờ quay lại.

| Quý bắt đầu kỳ | Kỳ hết hạn | Renewal | Tỷ lệ |
|---|---|---|---|
| 2024-Q2 → 2025-Q4 | 175 | 154 | **88,0%** (bị thổi phồng) |
| 2026-Q1 | 172 | 10 | 5,8% |
| 2026-Q2 | 176 | 20 | 11,4% |
| **Tổng kỳ bắt đầu từ 2026** | **350** | **30** | **8,6%** |

Kỳ 2026-Q2 có tỷ lệ cao hơn Q1 dù cửa sổ quan sát ngắn hơn. Một phần có thể do mùa thi và chiến dịch HSK 3.0 trong Q3, cần theo dõi tiếp.

### 3.3 Theo nhóm gói mở kỳ (kỳ bắt đầu từ 2026)

| Nhóm | Kỳ hết hạn | Renewal | Tỷ lệ |
|---|---|---|---|
| Premium – MIA kèm premium (mia_3months) | 137 | 15 | 11,0% |
| Premium – thường (pre3months) | 213 | 15 | 7,0% |

User mở kỳ bằng gói MIA 3 tháng quay lại nhiều hơn user gói premium 3 tháng thường. Mẫu còn nhỏ nên chỉ là tín hiệu ban đầu.

### 3.4 Hành vi renewal (toàn bộ 184 lượt)

- **Thời gian quay lại:** 15% trong 0–7 ngày, 17% trong 8–30 ngày, 21% trong 31–90 ngày, **46% sau hơn 90 ngày**. Phần lớn user không gia hạn ngay mà bỏ một thời gian rồi mới mua lại, thường là trước một kỳ thi.
- **Gói mua lại:** lên vĩnh viễn 83, cùng thời hạn 81, lên dài hơn 12, xuống ngắn hơn 8. Khoảng một nửa user quay lại chọn **chốt luôn gói vĩnh viễn**.
- **Renewal lên MIA kèm premium:** 57/184 (31%).
- SKU mua lại nhiều nhất: preforevermonths 60, pre3months 49, mia_lifetime 23, mia_3months 23, pre12months 18, mia_12months 11.

## 4. Upsell

### 4.1 Tổng quan

| | User | % trên 3.391 user premium |
|---|---|---|
| Upsell (bất kỳ) | **141** | **4,2%** |
| – MIA/AI | 93 | 2,7% |
| – Prediction | 57 | 1,7% |

**Số sạch (user có premium đầu tiên từ 2026): 73/3.079 = 2,4%.** Theo quý: Q1 2,7%, Q2 2,0%, Q3 2,5%. Các cohort 2024–2025 có tỷ lệ 9–31%, bị thổi phồng do logic lấy dữ liệu (mục 0).

### 4.2 Theo gói upsell

| SKU | User | Giao dịch |
|---|---|---|
| migii_hsk_mia_token | 75 | 79 |
| prediction_hsk_hskk | 52 | 53 |
| migii_hsk_mia_token_writing | 18 | 19 |
| prediction_hsk | 7 | 7 |
| migii_hsk_mia_token_chatbot | 6 | 6 |
| migii_hskk_ai_25times_10 / 50times_10 | 2 / 2 | 3 / 2 |

### 4.3 Theo loại premium

| Premium đầu tiên | User | Upsell | Tỷ lệ |
|---|---|---|---|
| 12M | 336 | 21 | 6,3% |
| 3M | 604 | 31 | 5,1% |
| Vĩnh viễn | 2.448 | 89 | 3,6% |
| Nhóm: Premium – thường | 2.378 | 110 | 4,6% |
| Nhóm: MIA kèm premium | 1.013 | 31 | 3,1% |

Tại thời điểm upsell: 100 user đang có premium vĩnh viễn, 21 user gói 3M và 21 user gói 12M.

### 4.4 Thời điểm & tần suất upsell

- **Khoảng cách từ đầu kỳ premium đến lần upsell đầu tiên:** 21% cùng ngày, 6% trong 1–7 ngày, 11% trong 8–30 ngày, 16% trong 31–90 ngày, **46% sau hơn 90 ngày**.
- **Mua lặp lại:** 118 user mua 1 lần, 19 user 2 lần, 4 user ≥3 lần.
- **Bối cảnh:** 83 user mua gói upsell khi chưa có premium tại thời điểm mua (76 user chưa từng có premium hợp lệ) và 6 user mua khi premium đã hết hạn. Các nhóm này không tính upsell.
- **Quà tặng `mia_custom`:** 517 user nhận tổng cộng 699 lần. Trong tháng 9/2026 có 100 lần, chủ yếu từ sự kiện thi online và Trung thu. Báo cáo [[2026-10-06-hsk-feature-effectiveness-t1-t9]] từng ghi nhận "MIA add-on tăng ở T9", nên đọc lại theo kết luận này: phần tăng đó là quà, không phải đơn bán.

## 5. Nhận định & gợi ý (đối chiếu chiến lược)

Chiến lược HSK 2026 đặt Q4 là **Monetization Scale** (ARPU +40%, CR 3% → 6–8%) và định vị app là "AI exam coach". Cổng Gate 1 (Q4/2026) yêu cầu D30 ≥ 2,5%. Kết quả này cho thấy:

1. **Renewal là điểm yếu lớn nhất.** Số sạch chỉ 8,6% với gói 3 tháng, và 5,7% quay lại trong 30 ngày. Điều này khớp với mô hình "dùng trước kỳ thi rồi bỏ" mà chiến lược muốn chuyển thành "daily companion". Gợi ý:
   - Dựng **luồng win-back quanh thời điểm hết hạn** (D-7 đến D+30): nhắc tiến độ và kỳ thi kế tiếp, ưu đãi lên gói 12M hoặc vĩnh viễn. Khoảng 50% user quay lại đã chọn gói vĩnh viễn, nên ưu đãi nâng cấp phù hợp hơn ưu đãi gia hạn cùng gói.
   - Nhóm quay lại sau hơn 90 ngày chiếm 46%. Nên kích hoạt lại theo **lịch thi HSK** thay vì theo mốc hết hạn.
2. **Upsell trả phí gần như chưa thành hình (2,4% số sạch).** Đây là khoảng trống lớn so với mục tiêu ARPU +40%. Đặc biệt, 72% user premium HSK có gói đầu tiên là vĩnh viễn, mà nhóm này có tỷ lệ upsell thấp nhất (3,6%), dù họ không còn renewal nên gói tiêu hao là nguồn doanh thu lặp lại duy nhất. Gợi ý: đưa `mia_token` / `mia_token_writing` vào đúng ngữ cảnh luyện viết/nói (AI Writing Coach), ví dụ khi user hết lượt chấm, thay vì chỉ bán qua paywall.
3. **Quà lượt AI (`mia_custom`) được phát rất rộng (517 user), nhưng hiếm khi dẫn tới mua.** Sau lần nhận quà đầu tiên, chỉ 19 user (3,7%) mua gói upsell trả phí, và 41 user (7,9%) mua premium. Có thể quà đang thay thế nhu cầu mua lượt chứ không kích thích nó. Nên thiết kế quà có điều kiện, ví dụ ít lượt hơn kèm ưu đãi mua token khi dùng hết.
4. **Gói MIA kèm premium có renewal cao hơn gói thường (11,0% so với 7,0%)** nhưng upsell thấp hơn (3,1% so với 4,6%), vì quyền MIA đã nằm sẵn trong gói. Cần cân nhắc điều này khi thiết kế pricing tiers (Plus/Max) theo chiến lược.
5. **Prediction đóng góp ngang MIA/AI** (57 so với 93 user), chủ yếu là prediction_hsk_hskk. Tính năng đề dự đoán đã tắt từ 14/9/2026.

## 6. Giới hạn dữ liệu

- **Độ lệch do logic lấy dữ liệu** (mục 0 và mục 3.2): file chỉ gồm user có đơn từ 01/01/2026, lịch sử trước đó được truy ngược. Chỉ dùng số "từ 2026" để ra quyết định. Muốn đo đúng renewal của các kỳ bắt đầu trước 2026, cần trích lại dữ liệu theo cohort người mua (ví dụ toàn bộ user có đơn năm 2025), không lọc theo đơn năm 2026.
- **Cửa sổ quan sát ngắn:** kỳ 3M bắt đầu Q2/2026 mới hết hạn khoảng 0–3 tháng trước mốc, nên còn renewal muộn chưa quan sát được.
- **Gói 12M/vĩnh viễn mua năm 2026 chưa hết hạn**, nên chưa có số renewal sạch cho các gói này.
- Không có dữ liệu hoàn tiền/huỷ. Gói tự gia hạn của store (nếu có) cũng được ghi nhận như một giao dịch mới.
- Thời hạn gói được suy ra từ tên SKU. Ngày hết hạn thực tế trên hệ thống có thể khác (ví dụ khi có khuyến mãi cộng ngày).
