# Hệ thống chỉ số, báo cáo & phân tích kinh doanh (v2)

> Reference cho Leader MKT khi phân rã business metrics, xác định root cause, và điều phối phân tích kinh doanh.

---

## 0. Knowledge Base — Đọc trước khi phân tích

> **Vị trí:** `knowledge-base/` (cùng project)

Trước khi bắt đầu phân tích và đặt câu hỏi, **bắt buộc đọc toàn bộ Knowledge Base** để tận dụng thông tin đã tích lũy từ các lần phân tích trước.

### Cấu trúc Knowledge Base

| Folder | Nội dung | Ví dụ |
|--------|----------|-------|
| `actions/` | Hoạt động đã triển khai | Giảm ads T8-9, Partnership ĐH T9-10 |
| `insights/` | Hiểu biết về user, thị trường, hành vi | JP target người nước ngoài, ID sức mua thấp |
| `strategy/` | Chiến lược, mục tiêu, trạng thái thị trường | US đang GTM, Mục tiêu 2026 tăng doanh thu |
| `product/` | Thay đổi sản phẩm, pricing, kênh thanh toán | TW chưa có Transfer, ID kế hoạch tăng giá 20% |
| `resources/` | Nguồn lực team, ngân sách, công cụ | Team 9+ người, ngân sách tăng 10-20% |
| `data-notes/` | Chất lượng dữ liệu, dữ liệu thiếu | FO Web không đáng tin, thiếu ASO/eCPM |

Mỗi folder có `global.md` (áp dụng chung) + **một file cho mỗi mã thị trường CÓ KB của sản phẩm đang xét** — lấy bằng glob `knowledge-base/insights/*.md`, đừng giả định danh sách. Sản phẩm mới thường chưa có file nào; thiếu file **không phải Data Gap**.

### Quy tắc sử dụng

1. **Đọc trước:** Đọc toàn bộ KB trước khi đặt câu hỏi
2. **Không hỏi lại:** Nếu câu hỏi đã có câu trả lời trong KB → skip, chuyển sang câu hỏi mới
3. **Đào sâu hơn:** Dùng thông tin KB làm baseline để hỏi câu hỏi sâu hơn hoặc xác nhận thông tin đã cũ
4. **Cập nhật sau:** Sau khi nhận câu trả lời mới → cập nhật vào KB (xem Bước 10)
5. **Thông tin có thể cũ:** Nếu nghi ngờ thông tin trong KB đã lỗi thời → hỏi lại để xác nhận

---

## 1. Bảng chỉ số tổng quan

### 1.1. Nhóm doanh thu (Revenue)

| Chỉ số | Tên đầy đủ | Mô tả |
|--------|------------|-------|
| **Re** | Total Revenue | Tổng doanh thu |
| **IAP** | InApp Purchase | Doanh thu mua trong ứng dụng |
| **Admob** | Admob Revenue | Doanh thu quảng cáo Admob |
| **Purchase Mobile** | Bank Transfer Revenue | Doanh thu chuyển khoản ngân hàng |
| **Purchase Web** | Website Revenue | Doanh thu từ website |
| **Transfer** | IAP + Purchase Mobile | Tổng doanh thu trực tiếp từ người dùng (không bao gồm Admob) |

### 1.2. Nhóm đơn hàng & chuyển đổi

| Chỉ số | Mô tả |
|--------|-------|
| **Số đơn** | Tổng số đơn hàng |
| **ARPU** | Average Revenue Per User = Re / Số đơn |
| **ARPPU** | Average Revenue Per Paying User = (Re - Admob) / Số đơn |
| **%CR_Tổng** | Conversion Rate tổng = Số đơn / User Tổng |
| **%CR_NU** | CR New User = Số đơn / New User Tổng |
| **%CR_FO** | CR First Open = Số đơn / FO |

### 1.3. Nhóm người dùng (User)

| Chỉ số | Mô tả |
|--------|-------|
| **FO** | First Open - Lần đầu mở app |
| **User Tổng** | Tổng số User thu nạp = New User Tổng + Returning User = User Ads + User Organic |
| **New User Tổng** | Tổng số User mới |
| **Returning User** | Tổng số User tải lại app |
| **User Ads** | User thu nạp từ nguồn quảng cáo |
| **User Organic** | User thu nạp từ nguồn tự nhiên |
| **DAU** | Daily Active Users - Số user hoạt động mỗi ngày |
| **AU** | Active Users |

### 1.4. Nhóm chi phí (Marketing Expense)

| Chỉ số | Mô tả |
|--------|-------|
| **ME Tổng** | Tổng chi phí |
| **ME Ads Install** | Chi phí quảng cáo với goal Install (Google, Meta, TikTok, ASA) |
| **ME Ads Non-Install** | Chi phí quảng cáo khác goal Install (brand, retargeting, engagement) |
| **ME Booking** | Chi phí đặt chỗ/booking quảng cáo theo hình thức fixed |
| **ME Branding** | Chi phí Branding |
| **ME Tool** | Chi phí công cụ/phần mềm phục vụ marketing (tracking, creative,...) |
| **Lương NS** | Chi phí lương nhân sự marketing |
| **Thuế** | Chi phí thuế phát sinh từ hoạt động quảng cáo |
| **ME Ads * 10%** | Dự phòng/buffer 10% ngân sách ads |

### 1.5. Nhóm hiệu suất chi phí

| Chỉ số | Mô tả |
|--------|-------|
| **CPI Tổng** | Cost Per Install tổng = ME Tổng / User Tổng |
| **CPI Ads** | CPI từ nguồn quảng cáo = ME Ads Install / User Ads |
| **Me/Re** | Tỉ lệ chi phí trên doanh thu = ME Tổng / Re |
| **CAC** | Customer Acquisition Cost = ME Tổng / Số đơn |
| **LTV/CAC** | Tỉ lệ giá trị vòng đời / chi phí thu nạp |
| **LTV/CAC NoAdmob** | LTV/CAC loại trừ nguồn doanh thu từ Admob |

---

## 2. Công thức tính

### 2.1. Doanh thu

```
Re = IAP + Admob + Purchase Mobile + Purchase Web
Transfer = IAP + Purchase Mobile
```

### 2.2. Chỉ số đơn hàng & chuyển đổi

```
ARPU = Re / Số đơn
ARPPU = (Re - Admob) / Số đơn
%CR_Tổng = Số đơn / User Tổng
%CR_NU = Số đơn / New User Tổng
%CR_FO = Số đơn / FO
```

### 2.3. Người dùng

```
User Tổng = New User Tổng + Returning User
         = User Ads + User Organic
```

### 2.4. Chi phí

```
ME Tổng = ME Ads Install + ME Ads Non-Install + ME Booking + ME Branding + Thuế + Lương NS + ME Tool
CPI Tổng = ME Tổng / User Tổng
CPI Ads = ME Ads Install / User Ads
CPI = CPM / (CTR × CR × 1000)
    Trong đó: Số Install = Impression × CTR × CR
Me/Re = ME Tổng / Re
CAC = ME Tổng / Số đơn
```

### 2.5. Doanh thu Admob

**Công thức 1 - Theo DAU:**
```
Admob Revenue = DAU × (Impression / DAU) × eCPM / 1.000
```
> Doanh thu tăng vì nhiều user hơn, hay vì mỗi user xem nhiều ads hơn, hay vì inventory có giá tốt hơn?

**Công thức 2 - Theo Session:**
```
Admob Revenue = DAU × (Sessions / DAU) × (Impressions / Session) × eCPM / 1.000
```
> User vào app ít hay nhiều? Mỗi phiên có đủ cơ hội show ads không? Doanh thu đang phụ thuộc vào traffic hay monetization design?

**Công thức 3 - Theo Request pipeline:**
```
Admob Revenue = Requests × Match Rate × Show Rate × eCPM / 1.000
```
> Requests = số lần app gọi quảng cáo, Match Rate = % request được fill, Show Rate = % matched ad thực sự được hiển thị.

---

## 3. Cấu trúc doanh thu (Revenue Breakdown)

```
Tổng doanh thu (Re)
├── Doanh thu Admob
│   └── DAU × Impression/DAU × eCPM
└── Doanh thu trực tiếp (Transfer)
    ├── IAP (InApp Purchase)
    ├── Purchase Mobile (Chuyển khoản)
    └── Purchase Web (Website)
        └── = Số đơn × ARPPU
            └── = (User Tổng × %CR_Tổng) × ARPPU
```

Doanh thu được phân tích theo từng thị trường, từ đó xác định thị trường nào đang tăng trưởng, thị trường nào cần tập trung.

---

## 4. Nguồn User

### 4.1. Returning User

Các yếu tố ảnh hưởng:

- **Retention** - Tỉ lệ quay lại app
- **Chất lượng sản phẩm** - Tính năng, độ tin cậy,...
- **Mùa vụ** - Mùa thi, mùa học, xu hướng
- **PC, IAE,...** - Push Campaign, In-App Event
- **CRM / Re-engagement** - Notification, email, event, game,...
- **Brand** - Nhận diện thương hiệu

### 4.2. New User - Organic

Nguồn: tìm kiếm tự nhiên, nguồn khám phá (top app, app related, store đề xuất), nguồn referral.

Yếu tố ảnh hưởng:

| Yếu tố | Chi tiết |
|---------|----------|
| **Brand awareness** | Thương hiệu mạnh, user nhớ tên app -> lượng tìm kiếm tên app cao. Các chiến dịch social, PR, viral, KOL, workshop, cộng đồng |
| **ASO** | Ranking, rating/review, Conversion rate, số lượt tải, PC/IAE... |
| **Nhu cầu thị trường** | Mùa thi, mùa học, xu hướng học, du lịch,... |
| **Chất lượng sản phẩm** | WOM (Word of Mouth), WOW factor, seeding,... |
| **Hiệu ứng gián tiếp từ Paid** | Quảng cáo tạo nhận biết, user sau đó tìm kiếm organic |
| **Kênh Owned media** | Website, fanpage, group, channel riêng |

### 4.3. New User - Ads

Các kênh quảng cáo chính:

- Apple Search Ads
- Google App
- Meta Ads
- TikTok Ads
- Các network UA khác

Yếu tố ảnh hưởng đến khả năng thu nạp User Ads:

1. **Quy mô thị trường/ngành** - Tổng lượng user tiềm năng
2. **Tệp khách hàng** - Target Audience, quốc gia,...
3. **Cạnh tranh** - Keyword, ads, ưu đãi đối thủ,...
4. **Chuyển đổi từ NU Ads** - CTR, CR,...

---

## 5. Phân tích chuyên sâu các chỉ số

### 5.1. CR (Conversion Rate) - Các yếu tố ảnh hưởng

#### A. Product

1. **Mức độ phù hợp sản phẩm - nhu cầu user** - User vào app đúng nhu cầu (tra từ, học HSK, dịch, luyện nói...) thì CR cao hơn
2. **Chất lượng sản phẩm** - App crash, chậm, dịch chưa tốt, nội dung nghèo, UX rối, user không hiểu tính năng
3. **Onboarding & thời điểm chạm paywall** - User chưa hiểu giá trị app mà đã bị ép mua -> CR thấp. User có tới được aha moment không? Paywall đến đúng lúc đúng pain point không?
4. **Thiết kế paywall** - Thông điệp, lợi ích nổi bật, package hiển thị, visual trust, social proof,...

#### B. Pricing

5. **Giá** - Mức giá, khuyến mãi, tạo cảm giác mua hời,...

#### C. Promotion

6. **Truyền thông và niềm tin trước mua** - Social content, review, seeding, KOL/KOC, rating trên store, comment cộng đồng,...

#### D. Chất lượng User đầu vào

| Nguồn traffic | CR kỳ vọng (benchmark) |
|---------------|----------------------|
| Organic search | 5 - 15% |
| Referral | 3 - 10% |
| Paid (Meta/Google) | 1 - 5% |

#### E. Đối thủ cạnh tranh

- Rẻ hơn, nhiều tính năng hơn, brand mạnh hơn, được review tốt hơn -> CR của mình giảm

### 5.2. ARPPU - Các yếu tố ảnh hưởng

1. **Cơ cấu package bán ra** - User mua nhiều gói năm/lifetime -> ARPPU tăng. User chủ yếu mua gói tháng -> ARPPU giảm
2. **% Sale / độ sâu khuyến mãi** - Sale sâu có thể tăng CR nhưng giảm ARPPU nếu giảm giá quá mạnh
3. **Chất lượng paywall / upsell flow** - Paywall làm nổi bật gói nào -> gói đó được mua nhiều
4. **Chất lượng user đầu vào** - User từ thị trường Tier 1, nhu cầu rõ, pain point lớn -> chấp nhận gói cao hơn. User được educate tốt từ social/campaign cũng dễ mua gói giá trị cao. Traffic kém chất lượng chỉ mua gói rẻ hoặc săn sale
5. **Mức độ cấp thiết của nhu cầu** - Gần kỳ thi HSK, cần dùng app để đi làm,...
6. **Sự khác biệt giá trị giữa free và paid** - Khoảng cách giá trị càng lớn, user càng sẵn sàng trả tiền

### 5.3. Chi phí Ads (CPI) - Các yếu tố ảnh hưởng

#### CPM (Cost Per Mille)

- Ad Platforms (Google, Meta, TikTok, ASA)
- Vị trí địa lý (Tier 1 đắt hơn Tier 2, 3)
- Device (iOS thường đắt hơn Android)
- Mục tiêu chiến dịch (Install, Engagement, Retargeting)
- Ad Creatives (chất lượng sáng tạo quảng cáo)
- Đối tượng (rộng hay hẹp - hẹp thường đắt hơn)
- Mùa vụ (Q4, Tết, Back-to-school giá cao hơn)
- App Category (game, tài chính cao hơn giáo dục)

#### CTR (Click / Impression)

- Chất lượng nội dung quảng cáo (adset)
- CTA (Call To Action) rõ ràng, hấp dẫn
- App Creative (hình ảnh, video)
- App Review / Rating trên store

#### CR Install (Install / Click)

- Chất lượng trang store listing
- Đánh giá & xếp hạng trên store
- Cạnh tranh trực tiếp trên kết quả tìm kiếm
- Tần suất hiển thị quảng cáo (ad fatigue)

#### Ngân sách & Bid

- Ngân sách tổng & phân bổ theo kênh
- Bid strategy (bid thường đặt tăng 10%)
- Cạnh tranh tăng -> chi phí tăng
- Mùa cao điểm -> giá ads cao hơn

---

## 6. Quy trình phân tích chỉ số (Mở rộng)

### Bước 1: Đối chiếu cùng kỳ

So sánh số liệu hiện tại với:
- Cùng kỳ năm trước (YoY)
- Tháng trước (MoM)
- Tuần trước (WoW)

### Bước 2: Phân tích biến động doanh thu (Re)

Xác định Re tăng/giảm bao nhiêu %, tăng/giảm ở nguồn nào:

```
Re = Admob + Transfer + Purchase Web
   = Admob + (IAP + Purchase Mobile) + Purchase Web
```

- Liệt kê tăng/giảm ở từng nguồn
- IAP và Purchase Mobile có thể gộp chung thành **Transfer** để phân tích

### Bước 3: Drill-down từng nguồn doanh thu

#### 3a. Transfer tăng/giảm -> phân tích 3 trục chính:

```
Transfer = User Tổng × %CR_Tổng × ARPPU
```

Xác định biến động đến từ trục nào: **%CR_Tổng**? **User Tổng**? **ARPPU**?

#### 3b. Khi %CR_Tổng thay đổi, kiểm tra theo thứ tự:

```
%CR thay đổi?
├── 1. Hành vi InApp thay đổi
│   └── Kiểm tra luồng thanh toán, UX, paywall
├── 2. Chất lượng đầu vào User thay đổi
│   ├── Nguồn Ads: Network nào? Content nào?
│   └── Nguồn Organic: Ranking? Search volume?
└── 3. ARPPU thay đổi (ảnh hưởng ngược lại CR)
    └── Cơ cấu gói bán thay đổi, tăng/giảm giá
```

#### 3c. Khi User Tổng thay đổi, kiểm tra theo thứ tự:

```
User Tổng thay đổi?
├── User Ads thay đổi?
│   ├── ME Ads Install tăng/giảm?
│   │   └── Ngân sách phân bổ thay đổi?
│   └── CPI Ads tăng/giảm?
│       └── Network quảng cáo nào biến động? (CPM, CTR, CR)
└── User Organic thay đổi?
    ├── Ranking Store tăng/giảm?
    ├── Search Volume tăng/giảm?
    ├── Social Reach tăng/giảm?
    └── Brand awareness thay đổi?
```

#### 3d. Khi ARPPU thay đổi, kiểm tra:

- Cơ cấu gói bán ra thay đổi (gói năm vs gói tháng)?
- Có chiến dịch sale / khuyến mãi không?
- Chất lượng user đầu vào thay đổi (Tier 1 vs Tier 2)?
- Paywall / upsell flow có thay đổi không?

#### 3e. Khi Admob thay đổi, kiểm tra:

- DAU tăng/giảm?
- Impression/DAU thay đổi? (placement mới, ad format mới?)
- eCPM thay đổi? (mùa vụ, thị trường, mediation tối ưu?)
- Match Rate / Show Rate thay đổi?

### Bước 4: Phân tích tác động của từng thị trường đến chỉ số tổng (MỚI)

Sau khi hiểu biến động tổng, cần xác định **thị trường nào đang gây ra biến động đó**.

#### 4a. Xác định Contribution % của từng thị trường

```
Contribution % (thị trường X) = Re(X) / Re(Tổng) × 100%
```

Liệt kê thị trường của sản phẩm đang xét theo `market_codes(view='bm_period')` (view này đã gồm sẵn Other/Total):

```
python -c "import sys;sys.path.insert(0,'scripts');from registry import market_codes;print(market_codes(view='bm_period'))"
```

Tính Contribution % thực tế rồi **XẾP HẠNG**. Chỉ thị trường **≥3% Re** (hoặc top-N phủ 90% Re) mới lên bảng riêng; phần còn lại gộp vào Other. Dùng ngưỡng chứ không dán cứng danh sách vì cùng một câu lệnh phải đúng cho cả sản phẩm mà 6 thị trường mới chỉ chiếm 2,5% Re, và cho cả sản phẩm mà KR là thị trường số 1 (37,1% Re) — mở thị trường lần sau không phải sửa lại file này.

#### 4b. Đo lường tác động biên (Marginal Impact)

Khi Re của thị trường X thay đổi Y%, tác động lên Re tổng:

```
Tác động lên Re tổng = Contribution%(X) × Y%

Ví dụ:
- JP chiếm 40% tổng Re, JP giảm 10% -> Re tổng giảm ~4%
- ID chiếm 5% tổng Re, ID tăng 20% -> Re tổng chỉ tăng ~1%
```

#### 4c. Xếp hạng mức độ ảnh hưởng

Liệt kê thị trường theo thứ tự ảnh hưởng lớn nhất đến nhỏ nhất:

| Thị trường | Re kỳ này | Thay đổi % | Contribution % | Tác động lên tổng Re |
|------------|-----------|------------|----------------|----------------------|
|            |           |            |                |                      |

*Một dòng cho mỗi thị trường trong danh sách xếp hạng ở 4a — điền theo số thực tế của sản phẩm đang xét, KHÔNG điền sẵn theo danh sách thị trường nào.*

Ưu tiên phân tích chi tiết thị trường có **tác động lên tổng Re** lớn nhất trước.

### Bước 5: Phân tích chi tiết từng thị trường chính (MỚI)

Áp dụng template dưới đây cho mọi thị trường vượt ngưỡng ở 4c. Rổ Other: xem §7.6 (khi Other biến động lớn thì bắt buộc tách từng nước).

#### 5a. Cơ cấu doanh thu theo nguồn

```
Re(X) = Admob(X) + Transfer(X) + Purchase Web(X)

Tỉ trọng từng nguồn:
- Admob chiếm bao nhiêu %?
- Transfer (IAP + Purchase Mobile) chiếm bao nhiêu %?
- Purchase Web chiếm bao nhiêu %?

So sánh cơ cấu kỳ này vs kỳ trước: nguồn nào tăng/giảm tỉ trọng?
```

#### 5b. User metrics

```
- User Tổng: tăng/giảm bao nhiêu %?
- User Ads vs User Organic: tỉ lệ thay đổi?
- CPI Ads: đắt hơn hay rẻ hơn cùng kỳ?
- %CR_Tổng: chuyển đổi tốt hơn hay kém hơn?
```

#### 5c. ARPPU

```
ARPPU(X) = (Re(X) - Admob(X)) / Số đơn(X)
```

**Lưu ý quan trọng:** ARPPU **không nên** so sánh giữa các thị trường với nhau. Lý do:
- Sức mua khác nhau giữa các nước (JP vs ID vs VN)
- Giá gói sản phẩm có thể khác nhau (ID có giá riêng, thấp hơn)
- Cơ cấu gói mua phổ biến khác nhau

ARPPU chỉ nên so sánh **cùng thị trường qua các kỳ** (MoM, YoY) để đánh giá xu hướng.

#### 5d. Me/Re và hiệu suất chi phí

```
Me/Re(X) = ME Tổng(X) / Re(X)
```

Đánh giá:
- Me/Re < 100%: có lãi
- Me/Re = 100-120%: chấp nhận được cho thị trường GTM (Go-To-Market)
- Me/Re > 120%: cần xem xét cắt giảm hoặc tối ưu (trừ khi đang trong giai đoạn GTM có chiến lược rõ ràng)

#### 5e. Phân loại trạng thái thị trường

| Trạng thái | Đặc điểm | Thị trường | Kỳ vọng Me/Re |
|------------|----------|------------|---------------|
| **Mature** | Doanh thu ổn định, user base lớn, tối ưu hiệu suất | JP, VN | < 80% |
| **Growth** | Doanh thu đang tăng, đầu tư mở rộng user | TW, ID | 80-120% |
| **GTM (Go-To-Market)** | Giai đoạn thâm nhập, chấp nhận lỗ ngắn hạn | US | < 120% chấp nhận được |

Mỗi trạng thái có tiêu chuẩn đánh giá khác nhau. Không áp dụng cùng benchmark cho tất cả.

### Bước 6: Phân tích chi phí

```
ME Tổng tăng/giảm?
├── ME Ads Install thay đổi?
│   └── Do tăng ngân sách hay tăng CPI?
├── ME Ads Non-Install thay đổi?
├── ME Booking / Branding thay đổi?
├── ME Tool thay đổi?
├── Lương NS thay đổi?
└── Thuế thay đổi?
```

Đánh giá hiệu suất chi phí:
- **Me/Re** tăng -> chi phí đang tăng nhanh hơn doanh thu
- **CPI Tổng** tăng -> chi phí thu nạp mỗi user đang đắt hơn
- **CAC** tăng -> chi phí để có 1 đơn hàng đang đắt hơn
- **LTV/CAC < 1** -> đang lỗ trên mỗi khách hàng

### Bước 7: Đặt câu hỏi chẩn đoán - 5-Why Framework (MỚI)

**Trước khi đưa ra đề xuất, PHẢI đặt câu hỏi để xác nhận nguyên nhân gốc.** Không đoán nguyên nhân rồi đề xuất luôn.

#### 7a. Framework 5-Why

Từ hiện tượng quan sát được, đặt liên tiếp "Tại sao?" để đào sâu đến nguyên nhân gốc:

```
Hiện tượng: Re JP giảm 15% MoM
├── Why 1: Transfer giảm 20%
│   └── Why 2: %CR giảm từ 3.2% xuống 2.5%
│       └── Why 3: Có thay đổi paywall không? -> CẦN HỎI
│           └── Why 4: Paywall mới có A/B test chưa? -> CẦN HỎI
│               └── Why 5: Kết quả test thế nào? -> CẦN HỎI
```

#### 7b. Câu hỏi mẫu theo tình huống

**Khi CR giảm:**
- Có thay đổi gì trên paywall gần đây không? (design, copy, pricing, package)
- Có update app version mới không? Onboarding flow có thay đổi không?
- Có sự cố kỹ thuật nào liên quan đến luồng thanh toán không? (IAP error, payment gateway down)
- Tỉ lệ User Ads/Organic có thay đổi không? (Ads tăng nhiều -> CR tổng có thể giảm do chất lượng user thấp hơn)

**Khi User giảm:**
- Ngân sách ads có thay đổi không? Phân bổ theo network thế nào?
- CPI có tăng đột biến ở network nào không? Nguyên nhân từ CPM hay CTR/CR?
- Organic giảm do ranking hay do search volume giảm? Có mất keyword quan trọng nào không?
- Có đối thủ mới xuất hiện hoặc đối thủ cũ tăng ngân sách mạnh không?

**Khi ARPPU giảm:**
- Có chạy chương trình khuyến mãi / sale sâu không?
- Cơ cấu gói bán ra thay đổi thế nào? (% gói tháng vs năm vs lifetime)
- Paywall đang highlight gói nào? Có thay đổi không?
- Chất lượng user đầu vào thay đổi? (thị trường Tier 2 tăng, Tier 1 giảm?)

**Khi Admob giảm:**
- DAU có giảm không? Nguyên nhân từ retention hay new user?
- Có thay đổi ad placement hoặc ad format không?
- eCPM giảm do mùa vụ hay do thay đổi mediation/waterfall?
- Fill rate / show rate có bất thường không?

**Khi Me/Re tăng (chi phí vượt doanh thu):**
- Chi phí tăng ở khoản nào? (Ads Install, Booking, Branding, Tool, NS)
- Tăng chi phí có nằm trong kế hoạch không? (ví dụ: GTM thị trường mới)
- Doanh thu giảm hay chi phí tăng hay cả hai?
- CPI có tăng không? Nếu CPI tăng thì nguyên nhân từ đâu?

### Bước 8: Hỏi về nguồn lực trước khi đề xuất (MỚI)

**Trước khi đề xuất hành động, cần hiểu rõ nguồn lực hiện có** để đề xuất thực tế và khả thi.

#### 8a. Câu hỏi về nguồn lực

- **Team size:** Có bao nhiêu người phụ trách marketing? Có designer, content creator riêng không?
- **Ngân sách:** Ngân sách marketing tháng tới có thay đổi so với hiện tại không? Có room để tăng không?
- **Công cụ:** Đang dùng tool gì? Có thiếu tool nào cần thiết không?
- **Timeline:** Mục tiêu ngắn hạn (tháng) hay dài hạn (quý/năm)?
- **Mục tiêu kinh doanh:** Ưu tiên tăng trưởng Re, tối ưu Me/Re, hay mở rộng thị trường mới?

#### 8b. Mục đích

Không đề xuất "cần A/B test paywall" nếu team không có designer.
Không đề xuất "scale ngân sách lên 2x" nếu budget bị giới hạn.
Đề xuất phải gắn với nguồn lực thực tế để có thể thực thi ngay.

### Bước 9: Đề xuất hành động (Nâng cấp)

Sau khi hoàn tất phân tích (Bước 1-6), chẩn đoán nguyên nhân (Bước 7), và hiểu nguồn lực (Bước 8), đưa ra đề xuất theo framework nâng cấp:

#### 9a. Tối ưu doanh thu

- Nên tập trung nguồn doanh thu nào? (Admob vs Transfer vs Web)
- Thay đổi cơ cấu gói bán / giá / khuyến mãi như nào?
- Paywall cần cải thiện gì?

#### 9b. Tối ưu User

- Tăng/giảm ngân sách ads ở kênh nào?
- Cần cải thiện Organic ở đâu? (ASO, Brand, Content)
- Chất lượng user đầu vào cần điều chỉnh gì?

#### 9c. Tối ưu chi phí

- Kênh nào đang có CPI tốt, nên scale?
- Kênh nào CPI cao, cần tối ưu creative / targeting / bid?
- Cắt giảm chi phí ở đâu mà không ảnh hưởng tăng trưởng?

#### 9d. Tối ưu sản phẩm

- Retention cần cải thiện gì?
- Onboarding / Aha moment đã đủ tốt chưa?
- Tính năng nào cần ưu tiên phát triển để tăng CR / ARPPU?

#### 9e. Format đề xuất chuẩn (MỚI)

Mỗi đề xuất cần có đầy đủ các trường sau:

| Trường | Mô tả |
|--------|-------|
| **Hành động** | Mô tả cụ thể cần làm gì |
| **Ưu tiên** | P0 (khẩn cấp), P1 (quan trọng), P2 (nên làm) |
| **Timeline** | Dự kiến bao lâu để thực hiện (1 tuần, 2 tuần, 1 tháng,...) |
| **Nguồn lực cần** | Ai thực hiện, cần tool gì, ngân sách bao nhiêu |
| **Kết quả kỳ vọng** | Chỉ số nào sẽ thay đổi, dự kiến thay đổi bao nhiêu |
| **Cách đo lường** | Đo bằng chỉ số nào, sau bao lâu đánh giá |

Ví dụ:

```
| Trường | Chi tiết |
|--------|----------|
| Hành động | A/B test paywall mới cho thị trường JP - thêm social proof và testimonial |
| Ưu tiên | P1 |
| Timeline | 2 tuần setup + 2 tuần chạy test |
| Nguồn lực cần | 1 designer, 1 dev, tool A/B test (đang có) |
| Kết quả kỳ vọng | %CR tăng 0.3-0.5%, Transfer tăng ~8-12% |
| Cách đo lường | Theo dõi %CR_Tổng và Transfer JP sau 2 tuần chạy test |
```

---

## 7. Lưu ý đặc biệt theo thị trường (MỚI)

### 7.1. JP (Nhật Bản)

- **Đối tượng chính:** Người nước ngoài đang sống/làm việc tại Nhật (không phải người Nhật bản địa)
- **Social spillover ~40%:** Khoảng 40% user đến từ hiệu ứng lan truyền qua mạng xã hội, cộng đồng. Đầu tư vào social/branding có hiệu quả gián tiếp rất lớn tại thị trường này
- **Mature market:** Doanh thu ổn định, tập trung tối ưu hiệu suất hơn là mở rộng
- **ARPPU cao:** Do sức mua tốt và nhu cầu cấp thiết (cần tiếng Nhật để làm việc)
- **Kênh Transfer mạnh:** IAP + Purchase Mobile chiếm tỉ trọng lớn

### 7.2. VN (Việt Nam)

- **Transfer chiếm tỉ trọng lớn:** Đặc biệt Purchase Mobile (chuyển khoản ngân hàng) rất phổ biến tại VN
- **Partnership Đại học hiệu quả:** Hợp tác với các trường ĐH mang lại user chất lượng cao, CR tốt, chi phí thấp
- **Mature market:** User base lớn, tập trung tối ưu monetization
- **Admob đóng góp đáng kể:** Do lượng DAU lớn từ user free
- **Seasonal peaks:** Mùa thi (HSK, JLPT, TOPIK) tạo spike doanh thu rõ rệt

### 7.3. TW (Đài Loan)

- **Chưa có kênh Transfer:** Hiện tại chỉ có IAP và Admob, chưa triển khai Purchase Mobile/Web
- **Growth market:** Đang trong giai đoạn tăng trưởng, cần đầu tư mở rộng user
- **Tiềm năng khi mở Transfer:** Nếu triển khai được kênh Transfer, có thể tăng Re đáng kể
- **Khi phân tích:** Không so sánh cơ cấu doanh thu TW với VN/JP (vì thiếu kênh Transfer)

### 7.4. ID (Indonesia)

- **Có giá riêng:** Giá gói sản phẩm được điều chỉnh thấp hơn phù hợp sức mua
- **Sức mua thấp:** ARPPU thấp hơn đáng kể so với JP, VN
- **Không so sánh ARPPU với thị trường khác:** Do khác biệt giá gói và sức mua, ARPPU chỉ so sánh ID với chính ID qua các kỳ
- **Growth market:** Đang mở rộng, user base tiềm năng rất lớn
- **CPI thấp:** Chi phí thu nạp user rẻ hơn nhiều so với JP

### 7.5. US (Mỹ)

- **GTM (Go-To-Market) phase:** Đang trong giai đoạn thâm nhập thị trường
- **Me/Re < 120% chấp nhận được:** Do đang đầu tư để xây dựng user base ban đầu, chấp nhận lỗ ngắn hạn
- **CPI cao:** Chi phí quảng cáo tại US thuộc top đắt nhất
- **Cần theo dõi:** Retention và CR để đánh giá product-market fit tại US
- **Không đánh giá US bằng tiêu chuẩn mature market:** Áp dụng benchmark riêng cho giai đoạn GTM

### 7.6. Other (Các thị trường khác)

- **Phân tán nhiều nước:** Gộp nhiều quốc gia nhỏ lẻ, mỗi nước có đặc điểm riêng
- **Cần phân tích từng nước trước khi quyết định:** Không nên nhìn gộp "Other" rồi quyết định tăng/giảm ngân sách. Phải drill-down xem nước nào đang tăng, nước nào giảm
- **Khi Other biến động lớn:** Bắt buộc phải tách ra xem từng nước cụ thể
- **Tiềm năng phát hiện thị trường mới:** Nếu một nước trong Other tăng trưởng tốt liên tục, cân nhắc tách thành thị trường riêng để đầu tư

---

## 8. Template phân tích thị trường (MỚI)

Sử dụng template dưới đây cho **mỗi thị trường chính** khi phân tích. Điền đầy đủ các mục để đảm bảo không bỏ sót.

### Template chuẩn

```
=== PHÂN TÍCH THỊ TRƯỜNG: [TÊN THỊ TRƯỜNG] ===
Trạng thái: [Mature / Growth / GTM]
Kỳ phân tích: [Tháng/Tuần] | So sánh với: [Cùng kỳ năm trước / Tháng trước]

--- 1. TỔNG QUAN ---
- Re: [số] ([+/-]X% vs cùng kỳ)
- Contribution % tổng Re: [X%]
- Tác động lên Re tổng: [+/-X%]

--- 2. CƠ CẤU DOANH THU ---
- Admob: [số] ([X%] tổng Re thị trường) | Thay đổi: [+/-X%]
- Transfer: [số] ([X%] tổng Re thị trường) | Thay đổi: [+/-X%]
  + IAP: [số]
  + Purchase Mobile: [số]
- Purchase Web: [số] ([X%] tổng Re thị trường) | Thay đổi: [+/-X%]

--- 3. USER METRICS ---
- User Tổng: [số] ([+/-]X%)
  + User Ads: [số] ([X%] tổng) | CPI Ads: [số]
  + User Organic: [số] ([X%] tổng)
- Tỉ lệ Ads/Organic: [X/Y]
- New User: [số] | Returning User: [số]

--- 4. HIỆU SUẤT CHUYỂN ĐỔI ---
- %CR_Tổng: [X%] (vs [Y%] cùng kỳ)
- ARPPU: [số] (vs [số] cùng kỳ) ← CHỈ SO SÁNH VỚI CHÍNH THỊ TRƯỜNG NÀY
- Số đơn: [số] ([+/-]X%)

--- 5. CHI PHÍ & HIỆU SUẤT ---
- ME Tổng: [số] ([+/-]X%)
- Me/Re: [X%] (vs [Y%] cùng kỳ) | Đánh giá: [Tốt / Chấp nhận / Cần xem xét]
- CPI Tổng: [số]
- CAC: [số]

--- 6. NHẬN ĐỊNH ---
- Điểm tích cực: [liệt kê]
- Điểm cần cải thiện: [liệt kê]
- Rủi ro: [liệt kê]

--- 7. ĐỀ XUẤT ---
(Theo format chuẩn ở Bước 9e: Hành động, Ưu tiên, Timeline, Nguồn lực, Kết quả kỳ vọng, Cách đo)
```

### Lưu ý khi dùng template

- **Mature market (JP, VN):** Tập trung vào mục 2 (cơ cấu doanh thu) và mục 4 (hiệu suất chuyển đổi). Kỳ vọng ổn định hoặc tăng nhẹ.
- **Growth market (TW, ID):** Tập trung vào mục 3 (user metrics) và mục 5 (chi phí). Chấp nhận Me/Re cao hơn nếu user tăng tốt.
- **GTM market (US):** Tập trung vào mục 3 (user metrics) và retention. Me/Re < 120% là chấp nhận được. Ưu tiên đánh giá product-market fit.
- **Other:** Nếu biến động lớn, phải tách từng nước và áp dụng template cho nước đó.

---

## 9. Checklist câu hỏi khi phân tích (MỚI)

Trước khi kết luận và đề xuất, chạy qua checklist sau để đảm bảo không bỏ sót nguyên nhân:

### 9.1. Thay đổi sản phẩm

- [ ] Có update app version mới không? Version nào, ngày nào?
- [ ] Paywall có thay đổi không? (design, copy, giá, package hiển thị)
- [ ] Onboarding flow có thay đổi không?
- [ ] Có tính năng mới được release không?
- [ ] Có tính năng bị lỗi/downtime không?
- [ ] Luồng thanh toán có sự cố không? (IAP error rate, payment gateway)
- [ ] Ad placement trong app có thay đổi không? (ảnh hưởng Admob)

### 9.2. Thay đổi chiến lược marketing

- [ ] Ngân sách ads có thay đổi không? Tăng/giảm ở network nào?
- [ ] Có thay đổi creative không? (hình ảnh, video, copy mới)
- [ ] Có thay đổi keyword bidding không? (ASA, Google)
- [ ] Bid strategy có thay đổi không? (target CPI, target ROAS)
- [ ] Có mở/đóng kênh quảng cáo nào không?
- [ ] Có chạy campaign branding/awareness đặc biệt không?
- [ ] ASO có thay đổi không? (title, description, screenshot, keyword)

### 9.3. Sự kiện đặc biệt

- [ ] Có mùa thi không? (HSK, JLPT, TOPIK, kỳ thi ĐH)
- [ ] Có partnership mới không? (ĐH, tổ chức, KOL)
- [ ] Có campaign khuyến mãi đang chạy không? (sale, trial kéo dài)
- [ ] Có sự kiện ngành không? (hội thảo, triển lãm, back-to-school)
- [ ] Đối thủ có động thái gì không? (ra app mới, sale lớn, chiến dịch mạnh)
- [ ] Có yếu tố mùa vụ nào đặc biệt không? (Tết, nghỉ hè, khai giảng)
- [ ] Có thay đổi chính sách platform không? (Apple/Google policy, thuế, phí)

### 9.4. Nguồn lực hiện tại

- [ ] Team marketing hiện có bao nhiêu người? Vai trò gì?
- [ ] Ngân sách tháng tới có thay đổi không? Có room tăng không?
- [ ] Mục tiêu kinh doanh ưu tiên là gì? (tăng Re, giảm Me/Re, mở thị trường mới)
- [ ] Có bottleneck nào về nhân sự không? (thiếu designer, thiếu data analyst)
- [ ] Tool/platform nào đang dùng? Có đủ không?
- [ ] Có dự án lớn nào đang chạy song song không? (ảnh hưởng resource)

---

## 10. Cập nhật Knowledge Base sau phân tích (MỚI)

Sau mỗi lần phân tích và nhận câu trả lời mới, **bắt buộc cập nhật Knowledge Base**:

### Quy tắc cập nhật

| Loại thông tin nhận được | Cập nhật vào | File |
|--------------------------|-------------|------|
| Có triển khai hoạt động mới (campaign, partnership, thay đổi bid...) | `actions/` | `global.md` hoặc `{market}.md` |
| Hiểu biết mới về user, thị trường, hành vi, đối thủ | `insights/` | `global.md` hoặc `{market}.md` |
| Thay đổi mục tiêu, chiến lược, định hướng | `strategy/` | `global.md` |
| Thay đổi sản phẩm (paywall, pricing, tính năng) | `product/` | `global.md` |
| Thay đổi nhân sự, ngân sách, công cụ | `resources/` | `global.md` |
| Phát hiện vấn đề dữ liệu, nguồn dữ liệu mới | `data-notes/` | `global.md` |

### Format mỗi entry

```markdown
### [Tên thông tin]
- **Thời gian:** [khi nào xảy ra/áp dụng]
- **Nội dung:** [chi tiết]
- **Tác động:** [nếu có quan sát được]
- **Nguồn:** [ai cung cấp, ngày nào]
```

### Lưu ý
- Nếu thông tin mới **mâu thuẫn** với thông tin cũ trong KB → cập nhật thông tin cũ (ghi rõ "Đã cập nhật [ngày]: [lý do]")
- Nếu thông tin cũ **đã hết hạn** → đánh dấu `[ARCHIVED]` thay vì xóa
- Chỉ tạo file mới khi thị trường đó chưa có file trong folder tương ứng

---

## 11. Tổng kết quy trình phân tích (v2)

```
Bước 0: Đọc Knowledge Base (actions, insights, strategy, product, resources, data-notes)
    ↓
Bước 1: Đối chiếu cùng kỳ (YoY, MoM, WoW)
    ↓
Bước 2: Phân tích biến động doanh thu tổng (Re = Admob + Transfer + Web)
    ↓
Bước 3: Drill-down từng nguồn doanh thu (Transfer, Admob, Web)
    ↓
Bước 4: Phân tích tác động từng thị trường (Contribution %, Marginal Impact)
    ↓
Bước 5: Phân tích chi tiết từng thị trường chính (theo Template)
    ↓
Bước 6: Phân tích chi phí (ME breakdown, Me/Re, CPI, CAC)
    ↓
Bước 7: Đặt câu hỏi chẩn đoán — 5-Why (skip câu hỏi đã có trong KB, đào sâu hơn)
    ↓
Bước 8: Hỏi về nguồn lực (Team, Budget, Mục tiêu) — skip nếu đã có trong KB
    ↓
Bước 9: Đề xuất hành động (Timeline, Ưu tiên P0/P1/P2, Nguồn lực, Kết quả kỳ vọng)
    ↓
Bước 10: Cập nhật Knowledge Base với thông tin mới nhận được
```
