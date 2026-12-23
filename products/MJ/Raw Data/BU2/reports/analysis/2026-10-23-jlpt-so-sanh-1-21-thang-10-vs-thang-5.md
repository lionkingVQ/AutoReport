# Migii JLPT — Doanh thu 01–21/10/2026 giảm 9% so với 01–21/05/2026: phân tích, nguyên nhân, giải pháp

**Sản phẩm:** Migii JLPT (MJ) · **Ngày phân tích:** 23/10/2026
**Liên quan:** [[2026-10-marketing-migii-jlpt]] · [[2026-09-marketing-migii-jlpt]] · [[2026-W41-migii-jlpt]] · [[STRATEGY_4M_2026-2028]]

---

## 0. Tóm tắt điều hành

**Chuyện gì xảy ra.** Doanh thu giảm **78,7M (-9,0%)**, từ 875,7M xuống 797,0M. Trong cùng kỳ, chi phí Ads gần như giữ nguyên (+0,7%) và số user chỉ giảm 2,2%. Mức -9% còn đang được gói **AI Plus** mới (69,9M) che bớt. Nếu chỉ tính phần Plus thực sự cộng thêm, doanh thu giảm khoảng **-11% đến -17%**.

**Vì sao.** Có hai nhóm nguyên nhân:

| Nhóm | Vấn đề | Tác động |
|---|---|---|
| **A. Đầu vào** (user và ngân sách) | A1. Cắt Ads ở các thị trường giá trị cao: KR, HK, JP | -58,5M |
| | A2. Ngân sách dồn sang các thị trường mua được user nhưng không ra đơn: ID, TH, TW | Tăng chi 16,0M, doanh thu chỉ +1,2M |
| | A3. Mất user organic: MM, PH | -13,4M |
| **B. Sản phẩm** (chuyển đổi và doanh thu trong app) | B1. Paywall VN chuyển đổi kém | -10,2M |
| | B2. Plus chủ yếu thay thế gói thường; gói Lifetime giảm mạnh | Lifetime -71,1M; Plus chỉ cộng thêm khoảng 18–30M |
| | B3. Quảng cáo trong app hiển thị ít đi, có lỗi tải banner | Admob -12,8M (-31%) |
| | B4. Cấu hình A/B test trả về rỗng ở 75–88% user (cần Tech xác nhận) | Chưa lượng hoá được |

> Trên toàn app, tỷ lệ từ xem paywall ra đơn **không giảm** (2,61% → 2,75%). Vì vậy **phần lớn mức giảm đến từ đầu vào**. Sản phẩm chỉ là nguyên nhân chính ở VN và ở mảng Admob.

**Làm gì (P0).**
1. Mở lại Ads HK (iOS).
2. Sửa lỗi tải quảng cáo, xác nhận lỗi cấu hình A/B.
3. Kiểm tra lại paywall VN.
4. Rút ngân sách ở các placement ID có engagement thấp.

Chi tiết ở mục 4.

---

## 1. Phạm vi và dữ liệu

| Nguồn | Dùng cho | Ghi chú |
|---|---|---|
| Power BI Business Metrics | Doanh thu, đơn, user, chi phí Ads (ngày × quốc gia × nền tảng) | Đơn vị VNĐ |
| Power BI Sales Package Structure | Doanh thu và số đơn theo từng SKU | Tổng khớp 100% với IAP + Transfer (835,15M / 769,20M) |
| GA4 Data API (**chỉ app** Android + iOS) | Funnel paywall, engagement, quảng cáo, cấu hình A/B, theo quốc gia và phiên bản app | |

**Đã xử lý trước khi phân tích:**
- **User ngày 20–21/10** chưa cập nhật đủ (chỉ 741 và 695 user/ngày, User Organic bị âm). Toàn bộ chỉ số user của 2 ngày này được **lấy bằng số ngày 19/10**, áp cho từng quốc gia × nền tảng.
- **Loại GA4 web:** có khoảng 58.700 new user "(direct)" từ Hồng Kông với engagement 5–6%, là bot.
- **Không dùng BigQuery export** của GA4: dữ liệu bị thiếu (ngày 15/10 chỉ có 5 sự kiện `first_open`, GA4 ghi khoảng 2.200).
- **Mùa vụ so sánh được:** cả hai kỳ cùng nằm 6–9 tuần trước ngày thi (05/07 và 06/12). Kỳ tháng 10 có thêm ngày sale 06–07/10 và gói Plus mở bán từ 04/10.

---

## 2. Phân tích: từ tổng quan đến chi tiết

### 2.1 Bức tranh tổng

| Chỉ số | 01–21/05 | 01–21/10 | Δ% |
|---|---|---|---|
| **Total rev** | **875,70M** | **796,99M** | **-9,0%** |
| Doanh thu từ đơn (IAP + Transfer) | 835,15M | 769,20M | -7,9% |
| Admob | 40,55M | 27,80M | **-31,4%** |
| Total User | 60.935 | 59.590 | -2,2% |
| └ User Ads / User Organic | 25.714 / 35.221 | 26.062 / 33.528 | +1,4% / -4,8% |
| Số đơn | 1.210 | 1.138 | -6,0% |
| CR (đơn / user) | 1,99% | 1,91% | -3,8% |
| ARPPU (doanh thu từ đơn / đơn) | 690K | 676K | -2,1% |
| Admob / user | 665 | 466 | -29,9% |
| Chi phí ME Ads Install | 135,50M | 136,46M | +0,7% |
| CPI (chi phí / user Ads) | 5,27K | 5,24K | -0,6% |
| Me/Re (chi phí / doanh thu) | 15,5% | 17,1% | +1,6 điểm % |

**Đọc bảng:**
- Doanh thu từ đơn được tính bằng User × CR × ARPPU. Cả ba cùng giảm nhẹ: -2,2%, -3,8% và -2,1%. Ở cấp tổng không có một "cú sốc" đơn lẻ nào.
- Admob giảm 31% dù user chỉ giảm 2%. Đây là mảng giảm mạnh nhất về tỷ lệ.
- Chi phí giữ nguyên nhưng Me/Re tăng: cùng một số tiền đang mang về ít doanh thu hơn.

→ Phải đào xuống ba lớp: **cơ cấu gói** (2.2), **thị trường** (2.3) và **funnel trong app** (2.4).

### 2.2 Theo nguồn doanh thu và gói bán

| Nguồn | T5: doanh thu / đơn | T10: doanh thu / đơn | Δ doanh thu |
|---|---|---|---|
| Gói Standard | 835,15M / 1.210 | 699,28M / 1.059 | **-135,9M (-16,3%)** |
| └ 1Y | 468,1M / 726 | 427,4M / 688 | -40,7M |
| └ **Lifetime** | **202,8M / 107** | **131,7M / 75** | **-71,1M** |
| └ 3M | 155,8M / 360 | 135,0M / 287 | -20,8M |
| └ 6M | 8,5M / 17 | 3,8M / 7 | -4,7M |
| **Gói Plus** (AI Plus / Premium Plus, từ 04/10) | 0 | **69,92M / 79** | **+69,9M** |
| └ 1Y Plus / 3M Plus / khác | | 54,6M / 13,2M / 2,1M | |
| Admob | 40,55M | 27,80M | -12,8M |

**Đọc bảng:**
- Plus bán được khoảng 3,9M/ngày với giá trị đơn trung bình 885K, cao hơn gói thường (660K). Plus chiếm 9,1% doanh thu từ đơn. Theo thị trường: JP 18,8M, TW 9,7M, ID 8,8M, VN 6,4M, US 4,5M.
- Phần giảm lớn nhất là **Lifetime: -71,1M**, tập trung ở JP (-13,6M), KR (-13,1M) và TW (-10,4M). Plus gần như không có bản Lifetime để bù.
- **Plus có tạo thêm doanh thu không?** Đặt cạnh funnel GA4:

| Funnel paywall (user, app) | T5 | T10 | Δ |
|---|---|---|---|
| Xem paywall | 46.417 | 41.405 | -11% |
| Click gói thường | 10.845 | 7.005 | -35% |
| Click gói Plus | — | 3.559 | mới |
| Tổng click gói (cận trên) | 10.845 | ≤10.564 | ≈ -3% |
| Đơn / người xem paywall | 2,61% | 2,75% | ≈ không đổi |

  Tổng số người click chọn gói và tỷ lệ ra đơn đều giữ nguyên. Plus chủ yếu **chia lại** lượng người mua, không tạo thêm người mua mới.

  Phần Plus cộng thêm thực sự nằm trong khoảng **+17,8M** (nếu Plus chỉ thay thế gói thường: 79 đơn × chênh giá 225K) đến **+69,9M** (nếu hoàn toàn là doanh thu mới). Dữ liệu nghiêng về đầu thấp, khoảng **18–30M**.

  → Nếu không có Plus, doanh thu giảm **-11% đến -17%**.

### 2.3 Theo thị trường

| Thị trường | Rev T5 → T10 | Δ Rev | Chi phí Ads | User Ads | User mới | Đơn | CR | Me/Re |
|---|---|---|---|---|---|---|---|---|
| 🇰🇷 KR | 43,8 → 13,6 | **-30,2** | 7,7 → 0,6 | -95% | -64% | 55 → 20 | 2,69% → 1,95% | 17,5% → 4,3% |
| 🇯🇵 JP | 221,8 → 206,2 | **-15,6** | 65,8 → 50,9 | -36% | -33% | 250 → 244 | 1,82% → **2,36%** | 29,7% → 24,7% |
| 🇭🇰 HK | 44,6 → 31,8 | **-12,7** | 4,2 → 0,9 | -69% | -32% | 54 → 37 | 8,40% → 7,17% | 9,5% → 2,9% |
| 🇲🇲 MM | 16,8 → 5,4 | **-11,4** | 0 | (organic -42%) | -57% | 25 → 8 | 0,60% → 0,33% | — |
| 🇻🇳 VN | 67,7 → 57,6 | **-10,2** | 9,5 → 11,9 | -2% | -2% | 93 → 73 | 1,76% → **1,36%** | 14,0% → 20,6% |
| 🇹🇼 TW | 128,0 → 125,8 | -2,2 | 23,7 → 28,9 | +8% | +17% | 175 → 179 | 5,88% → 5,09% | 18,5% → 23,0% |
| 🇹🇭 TH | 21,5 → 19,4 | -2,1 | 4,6 → 7,8 | -10% | -19% | 31 → 24 | 1,63% → 1,45% | 21,3% → **40,0%** |
| 🇵🇭 PH | 16,6 → 14,6 | -2,0 | 0 | (organic -27%) | -33% | 48 → 42 | 2,65% → 3,20% | — |
| 🇮🇩 ID | 107,2 → 112,7 | +5,5 | 11,7 → 19,3 | +40% | +48% | 242 → 242 | 1,36% → **1,00%** | 10,9% → 17,1% |
| 🇺🇸 US | 62,6 → 71,5 | +8,9 | 8,2 → 12,2 | +2% | -7% | 67 → 78 | 4,17% → 5,19% | 13,2% → 17,0% |
| Nhóm nước nhỏ (DE, RU, CN, UK, ES, IN giảm; CH, FR, SG tăng) | | ≈ -14 | ≈ 0 | | | | | |

*(Doanh thu và chi phí tính bằng triệu VNĐ.)*

**Đọc bảng:** chỉ năm thị trường KR, JP, HK, MM và VN đã chiếm **-80,1M**, nhiều hơn toàn bộ mức giảm ròng. Nhóm nước nhỏ chỉ có vài đơn mỗi nước, biến động ngẫu nhiên. Cùng lúc đó, ngân sách được chuyển:
- **Rút ra khỏi** KR, HK, JP: tổng -25,3M chi phí.
- **Dồn vào** ID, TW, US, TH, VN: tổng +22,3M chi phí.

### 2.4 Theo funnel trong app (GA4): đầu vào hay sản phẩm?

**Cách phân định:**
- **Đầu vào:** user mới giảm, nhưng tỷ lệ từ xem paywall ra đơn vẫn giữ.
- **Sản phẩm:** user giữ nguyên, nhưng tỷ lệ click gói hoặc CR giảm.

| Thị trường | User mới (`first_open`) | Xem paywall | Click gói thường | Màn thanh toán | Đơn | **Kết luận** |
|---|---|---|---|---|---|---|
| 🇯🇵 JP | **-29%** | -20% | -38% (+1.124 click Plus) | -33% | -2% | **Đầu vào.** Sản phẩm vẫn chuyển đổi tốt hơn T5 |
| 🇰🇷 KR | **-61%** | -48% | -61% | -59% | -64% | **Đầu vào.** Mọi bước giảm đúng theo số user |
| 🇭🇰 HK | -24% | -6% | -30% | -16% | -31% | **Đầu vào.** Mất user Ads có ý định mua cao: click thanh toán qua store -67%, màn chuyển khoản -73% |
| 🇲🇲 MM | **-57%** | -32% | **-57%** | -56% | -68% | **Đầu vào là chính, có dấu hiệu sản phẩm.** Click giảm sâu hơn lượt xem; 886 user xem Plus nhưng chỉ 71 click |
| 🇵🇭 PH | -38% | -23% | -45% | -37% | -13% | **Đầu vào** |
| 🇻🇳 VN | -1% | -7% | **-37%** | -30% | **-22%** | **Sản phẩm.** User giữ nguyên nhưng chuyển đổi giảm |
| 🇹🇭 TH | -17% | -10% | **-50%** | -42% | -23% | **Cả hai.** CPI tăng 89%, click gói giảm 50% |
| 🇮🇩 ID | +40% | +20% | -12% | -9% | 0% | **Chất lượng đầu vào.** Engagement rate giảm từ 0,75 xuống 0,67 |
| 🇹🇼 TW | +13% | -2% | -7% | -5% | +2% | Ổn định. Plus thay thế gói 3M (61 → 35 đơn) |
| **Toàn app** | -8% | -11% | -35% (+3.559 click Plus) | -32% | -6% | Tỷ lệ ra đơn trên người xem paywall giữ nguyên |

**Các tín hiệu chung trên toàn app:**

| Tín hiệu | T5 | T10 |
|---|---|---|
| Lượt hiển thị quảng cáo / user active | 11,3 | 8,5 (-25%) |
| └ Android (bản chính) | 5,0–6,4 | 4,0–5,2 |
| └ iOS (bản chính) | 13,4–16,6 | 9,3–13,7 |
| User gặp lỗi `banner_ad_load_failed` | (chưa có tracking) | 22.859 (khoảng 28% user Android 5.6.x) |
| % user gặp `ab_keys_empty` ở các bản chính | 0–5% | **75–88%** |
| User có `ab_assignment_saved` | 49.470 | **0** |
| Xem popup sale | 61.478 | 48.245 (-22%) |
| User làm bài Roadmap / đặt mục tiêu điểm | 8.308 / 11.313 | 810 / 862 (-90%) |
| User chọn trình độ N5 | 19.553 | 7.210 (-63%, chủ yếu do mùa vụ) |

### 2.5 Theo nền tảng

| | CR | ARPPU | CPI | Admob / user | User Ads |
|---|---|---|---|---|---|
| Android | 1,22% → 1,08% | 665K → 617K | 2,7K → 2,3K | 350 → 220 (**-37%**) | +16% |
| iOS | 3,40% → **3,58%** | 705K → 720K | 8,9K → **11,3K** | 1.340 → 1.050 | **-20%** |

→ **Android có vấn đề về sản phẩm** (chuyển đổi và Admob). **iOS có vấn đề về đầu vào**: user chuyển đổi tốt hơn nhưng đắt hơn và ít hơn.

---

## 3. Vấn đề và nguyên nhân

### Cây nguyên nhân

```
Doanh thu -78,7M (-9,0%)  [nếu không tính phần Plus thực sự cộng thêm: -11% đến -17%]
│
├── A. ĐẦU VÀO: mất user mua được, ngân sách chuyển sang nơi kém hiệu quả
│   ├── A1. Cắt Ads ở thị trường giá trị cao (KR, HK, JP) ............ -58,5M
│   │     KR dừng Ads theo gate T9 · HK cắt 78%, ngược kế hoạch T10 · JP -23% ngân sách, CPI +21%
│   ├── A2. Ngân sách dồn sang nơi không ra đơn (ID, TH, TW) ....... +16,0M chi phí → +1,2M doanh thu
│   │     ID: user +36%, đơn 0% · TH: CPI +89% · TW: CR -13%
│   └── A3. Mất user organic (MM, PH) ................................ -13,4M
│         MM user mới -57% · PH -33% · không chạy Ads
│
└── B. SẢN PHẨM: chuyển đổi và doanh thu trong app
    ├── B1. Paywall VN chuyển đổi kém ................................ -10,2M
    │     User giữ nguyên · click gói -37% · gói 3M 31 → 16 đơn · CR 1,76% → 1,36%
    ├── B2. Cơ cấu gói: Plus thay thế gói thường, Lifetime giảm ..... Lifetime -71,1M; Plus cộng thêm ~18–30M
    │     Tổng click gói ≈ -3% · tỷ lệ ra đơn giữ nguyên · Plus không có bản Lifetime
    ├── B3. Quảng cáo trong app hiển thị ít đi, có lỗi tải banner ... Admob -12,8M
    │     Hiển thị / user -25% · khoảng 28% user Android lỗi banner · Admob/user TW -50%, KR -73%
    └── B4. Cấu hình A/B test trả về rỗng (cần Tech xác nhận) ......... chưa lượng hoá
          ab_keys_empty 75–88% user · ab_assignment_saved về 0 · popup sale -22%
```

### Chi tiết từng vấn đề

#### A1. Cắt Ads ở thị trường giá trị cao: -58,5M (lớn nhất)

**KR: -30,2M.**
- **Hiện tượng:** user Ads giảm từ 1.404 xuống 65, đơn từ 55 xuống 20. Toàn bộ 6 đơn Lifetime biến mất, ARPPU giảm 13%.
- **Nguyên nhân:** quyết định dừng Ads từ kế hoạch T9 (gate Me/Re >30%).
- **Hệ quả:** tiết kiệm 7,1M chi phí nhưng mất 30,2M doanh thu. Me/Re KR khi chạy Ads là 17,5%, vẫn thấp hơn mức trung bình 17,1% của tháng 10.

**HK: -12,7M.**
- **Hiện tượng:** chi phí giảm 78%, user Ads giảm 69%.
- **Nguyên nhân:** cắt Ads ngược với kế hoạch T10, vốn yêu cầu mở lại.
- **Bằng chứng:** user active trên app chỉ giảm 4%, nhưng click thanh toán qua store giảm 67% và đơn giảm 31%. Nhóm bị mất là user mới từ Ads có ý định mua cao, user cũ không bù được.

**JP: -15,6M.**
- **Hiện tượng:** ngân sách giảm 23%, CPI tăng 21%, nên user Ads giảm 36%.
- **Bằng chứng không phải lỗi sản phẩm:** đơn chỉ giảm 2%, CR tăng 30%, engagement không đổi.
- Phần mất chủ yếu là Admob (-8,3M, do ít user hơn) và Lifetime (18 → 10 đơn).

#### A2. Ngân sách dồn sang nơi không ra đơn: +16,0M chi phí, doanh thu chỉ +1,2M

- **ID:** chi phí tăng 7,6M, có thêm khoảng 6.300 user nhưng **không thêm đơn nào**. Engagement rate giảm từ 0,75 xuống 0,67. Lượt xem paywall tăng 20% nhưng click gói giảm 12%. Ngân sách đang mua vào những user không có ý định mua.
- **TH:** chi phí tăng 69% nhưng user Ads lại giảm 10%, tức CPI tăng 89%. Me/Re tăng từ 21% lên 40%.
- **TW:** chi phí tăng 22%, đơn chỉ tăng 2%, CR giảm 13%.
- **Kết quả chung:** Me/Re toàn app tăng từ 15,5% lên 17,1%, đi ngược định hướng "bảo vệ biên lợi nhuận".

#### A3. Mất user organic: -13,4M

- **MM: -11,4M.** User mới giảm 57%, không có Ads. Nhưng các bước trong app còn giảm sâu hơn lượng user: click gói -57% so với lượt xem paywall -32%, CR -45%. Đồng thời 52% user MM gặp lỗi banner quảng cáo. **Cần kiểm tra thêm:** gói Plus có thanh toán được bằng chuyển khoản ở MM không (96% doanh thu MM là chuyển khoản), lịch thi tháng 12 tại MM, và kênh community.
- **PH: -2,0M.** User mới giảm 33%, nhưng CR tăng từ 2,65% lên 3,20%. Đây thuần là vấn đề đầu vào.

#### B1. Paywall VN chuyển đổi kém: -10,2M

- **Hiện tượng:** user giữ nguyên (+2%), nhưng đơn giảm 22% và CR giảm từ 1,76% xuống 1,36%.
- **Bằng chứng:** click gói thường -37%, màn thanh toán -30%, popup sale -28%, voucher -29%. Gói 3M giảm một nửa (31 → 16 đơn), trong khi ARPPU tăng 8%.
- **Nguyên nhân:** VN đang mất nhóm khách mua gói rẻ. Paywall hiện tại (thêm tab Plus, popup sale ít hiển thị hơn) không còn giữ được nhóm này. Đây là vấn đề cấu trúc đã kéo dài 3 tháng theo kế hoạch T9.

#### B2. Cơ cấu gói: Plus thay thế gói thường, Lifetime giảm

- **Hiện tượng:** Plus +69,9M, nhưng gói thường -135,9M, trong đó Lifetime -71,1M.
- **Bằng chứng:** tổng số người click chọn gói giảm khoảng 3%, tỷ lệ từ xem paywall ra đơn giữ nguyên. Trên iOS 6.2.3, số user click Plus (1.398) nhiều hơn click gói thường (899), nhưng chỉ khoảng 2,2% người click Plus ra đơn.
- **Nguyên nhân:**
  - Plus được đặt ngang hàng với gói thường nên chia lại lượng mua thay vì nâng cấp người mua.
  - Plus không có bản Lifetime, trong khi đơn Lifetime phụ thuộc vào sale: gói `lifetime_sale50` có 47 đơn ở T5 so với 27 đơn ở T10.

#### B3. Quảng cáo trong app hiển thị ít đi: Admob -12,8M

- **Hiện tượng:** Admob/user giảm 30%, giảm ở cả Android và iOS.
- **Bằng chứng:**
  - Lượt hiển thị quảng cáo/user giảm 25%.
  - Khoảng 28% user Android 5.6.x gặp lỗi `banner_ad_load_failed` (sự kiện này mới được thêm, nên không có số T5 để so).
  - JP chiếm 8,3M trong phần giảm, do ít user hơn. Phần còn lại là do Admob/user giảm ở TW (-50%), KR (-73%) và HK (-26%).
- **Nguyên nhân:** lỗi tải quảng cáo hoặc fill rate/eCPM giảm trên các bản app mới. Cần Tech kiểm tra trực tiếp trong AdMob.

#### B4. Cấu hình A/B test trả về rỗng (cần xác nhận)

- **Hiện tượng:** `ab_keys_empty` xuất hiện ở 75–88% user trên mọi bản app hiện tại. Sự kiện `ab_assignment_saved` giảm từ 49.470 user về 0. Trên iOS 6.2.x, `ab_keys_fetched` = 0.
- **Rủi ro:** nếu đây là lỗi, phần lớn user đang nhận cấu hình mặc định cho paywall, popup sale và giá. Điều này có thể liên quan đến lượt xem popup sale giảm 22%. Nếu chỉ là do không có thử nghiệm nào đang chạy thì có thể bỏ qua.

#### Các yếu tố phụ (không phải nguyên nhân chính)

- **User mới học N5 giảm 63%:** do mùa vụ. Tháng 5 có nhiều người mới bắt đầu học cho kỳ thi tháng 7.
- **Roadmap gần như không còn được dùng (-90%)** sau khi đổi thiết kế. Cần kiểm tra luồng mới có còn dẫn tới paywall.
- **Tracking affiliate/voucher:** các sự kiện `affiliate_apply_success` (399 user ở T5) và `click_apply_voucher` đều về 0, nên không đo được bước áp mã.

---

## 4. Giải pháp

Mỗi giải pháp gắn với một vấn đề ở mục 3.

| Ưu tiên | Vấn đề | Giải pháp | Owner | KPI theo dõi | Hạn |
|---|---|---|---|---|---|
| **P0** | A1 – HK | Mở lại Ads HK trên iOS theo kế hoạch T10, quay về mức ngân sách T5 (khoảng 4M/3 tuần) | Marketing HK | Đơn HK ≥50/3 tuần; Me/Re ≤12% | 27/10 |
| **P0** | B3 | Kiểm tra lỗi tải banner trên Android 5.6.x và lượt hiển thị/user trên iOS 6.2.x; đối chiếu fill rate/eCPM trong AdMob | Tech | Hiển thị/user về ≥10; Admob/user ≥600 | 31/10 |
| **P0** | B4 | Xác nhận `ab_keys_empty` là lỗi hay do không có thử nghiệm; nếu là lỗi, hotfix | Tech + PM | `ab_keys_empty` <10% user | 27/10 |
| **P0** | B1 – VN | Kiểm tra paywall VN: đưa gói 3M lên vị trí nổi bật, A/B test vị trí tab Plus, khôi phục tần suất popup sale | PM + Marketing VN | CR VN ≥1,7%; đơn 3M ≥25/3 tuần | 07/11 |
| **P0** | A2 – ID | Cắt các placement Meta ID có CPI rẻ nhưng engagement thấp, chuyển ngân sách sang ASA/UAC | Marketing ID | CR ID ≥1,3%; Me/Re ≤12% | 31/10 |
| P1 | B2 | Sắp lại paywall: Plus là gói nâng cấp đặt sau gói thường, không đặt ngang hàng. Mở Plus Lifetime cho JP/TW. Lên lịch sale Lifetime trước kỳ thi tháng 12 | PM | Tổng đơn / người xem paywall ≥3%; đơn Lifetime ≥100/3 tuần | 14/11 |
| P1 | A1 – KR | Test lại Ads chi phí thấp (≤3M/tháng), ưu tiên iOS; giữ gate ROI ≥1,0x | Marketing KR | Đơn KR ≥35/3 tuần | 07/11 |
| P1 | A2 – TH | Kiểm tra lại bid và target TH (CPI tăng 89%); giới hạn ngân sách đến khi CPI về ≤6K | Marketing TH | Me/Re TH <25% | 31/10 |
| P1 | A1 – JP | Giữ hướng dồn ngân sách vào bản tiếng Anh Android (tệp ngoại kiều), nhưng ngân sách không thấp hơn mức T5 trong giai đoạn nước rút trước kỳ thi | Marketing JP | User Ads JP ≥6.500/3 tuần | Tháng 11 |
| P1 | A3 – MM | Chẩn đoán MM: lịch thi, community, kiểm tra thanh toán chuyển khoản cho gói Plus | Marketing MM + PM | Có chẩn đoán | 31/10 |
| P2 | Tracking | Khôi phục tracking áp mã affiliate/voucher; sửa BigQuery export; lọc bot web HK trong GA4 | Tech | | 14/11 |
| P2 | Roadmap | Kiểm tra luồng Roadmap mới có còn dẫn tới paywall | PM | | 14/11 |

**Ước tính tác động nếu làm đủ P0 trong 3 tuần:**
- HK: +10–15M
- Admob: +8–12M
- VN: +5–8M
- ID: tiết kiệm khoảng 4M chi phí, không mất đơn

Tổng cộng khoảng +25–35M, bù được khoảng một phần ba mức giảm.

---

## 5. Đối chiếu chiến lược

- Theo [[STRATEGY_4M_2026-2028]], JLPT là **Cash Cow: bảo vệ biên lợi nhuận**. Kỳ này Me/Re tăng từ 15,5% lên 17,1%, nghĩa là biên lợi nhuận đang bị bào mòn bởi việc phân bổ lại ngân sách (vấn đề A2), chứ không phải do tăng chi.
- ⚠️ Cắt Ads HK **xung đột với kế hoạch T10**.
- ⚠️ Dừng Ads KR đúng với gate đã đặt ra ở T9, nhưng doanh thu mất đi gấp 4 lần chi phí tiết kiệm được. Nên đánh giá lại gate theo Me/Re thực tế (17,5%) thay vì chỉ theo một tháng có Me/Re xấu.
