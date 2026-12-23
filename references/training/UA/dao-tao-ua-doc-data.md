# Tài liệu đào tạo: Đọc hiểu Data UA

> Dành cho nhân sự mới — Số liệu không biết nói dối, nhưng biết im lặng
>
> **Loại:** Training
> **Cập nhật:** 04/2026 | **Nguồn:** Nội bộ

---

## Mục lục

1. [Tại sao phải biết đọc data?](#chuong-1-tai-sao-phai-biet-doc-data)
2. [Bản đồ metrics UA — ai liên quan đến ai](#chuong-2-ban-do-metrics-ua--ai-lien-quan-den-ai)
3. [Funnel metrics — dòng nước chảy qua phễu](#chuong-3-funnel-metrics--dong-nuoc-chay-qua-pheu)
4. [Efficiency metrics — bao nhiêu phân bón cho một trái](#chuong-4-efficiency-metrics--bao-nhieu-phan-bon-cho-mot-trai)
5. [Trend reading — đọc nhịp tim, không đọc từng nhịp](#chuong-5-trend-reading--doc-nhip-tim-khong-doc-tung-nhip)
6. [Anomaly detection — khi máy báo động kêu](#chuong-6-anomaly-detection--khi-may-bao-dong-keu)
7. [So sánh đúng cách — so táo với táo](#chuong-7-so-sanh-dung-cach--so-tao-voi-tao)
8. [Cohort & Segment — không phải user nào cũng giống nhau](#chuong-8-cohort--segment--khong-phai-user-nao-cung-giong-nhau)
9. [Data pitfalls — những cái bẫy kinh điển](#chuong-9-data-pitfalls--nhung-cai-bay-kinh-dien)
10. [Quy trình đọc data hàng ngày](#chuong-10-quy-trinh-doc-data-hang-ngay)

---

## Chương 1: Tại sao phải biết đọc data?

### Câu chuyện mở đầu

Hãy tưởng tượng em là bác sĩ. Bệnh nhân đến phòng khám và nói: "Tôi mệt." Em không thể chỉ nghe vậy rồi kê thuốc. Em cần đo huyết áp, xét nghiệm máu, chụp X-quang — rồi mới biết "mệt" là do thiếu ngủ hay do tim có vấn đề. Data chính là kết quả xét nghiệm của UA — nó cho em biết bệnh nhân (chiến dịch UA) đang thực sự khỏe hay chỉ trông có vẻ khỏe.

Trong đội UA, mỗi ngày có hàng trăm con số chạy qua: impression, click, install, CPI, CR, organic share... Nếu không biết đọc, em sẽ rơi vào một trong hai bẫy:
- **Bẫy 1 — Hoảng loạn giả:** Thấy CPI hôm nay tăng 30% so với hôm qua → hoảng → tắt campaign. Nhưng thực ra đó chỉ là dao động bình thường cuối tuần.
- **Bẫy 2 — Tự tin giả:** Thấy install tháng này tăng 20% → vui → báo cáo "chiến dịch thành công." Nhưng thực ra 80% install đến từ organic vì đối thủ bị gỡ app, paid ads không đóng góp gì.

Biết đọc data = biết phân biệt tín hiệu (signal) và nhiễu (noise). Đây là kỹ năng quan trọng nhất cho bất kỳ ai làm UA.

> 🔑 Key takeaway: Data không nói dối, nhưng data biết im lặng. Nếu em không hỏi đúng câu hỏi, data sẽ không tự nói cho em biết vấn đề ở đâu.

---

## Chương 2: Bản đồ metrics UA — ai liên quan đến ai

### Câu chuyện mở đầu

Nghĩ về cơ thể người. Huyết áp, nhịp tim, đường huyết, cholesterol — mỗi chỉ số đo một thứ khác nhau, nhưng chúng liên quan mật thiết với nhau. Đường huyết cao lâu dài → cholesterol tăng → huyết áp tăng → tim phải làm việc nhiều hơn. Bác sĩ giỏi không chỉ nhìn từng chỉ số riêng lẻ mà nhìn **mối quan hệ** giữa chúng.

Metrics UA cũng vậy. Mỗi metric đo một khía cạnh, nhưng chúng nối với nhau thành một hệ thống. Hiểu bản đồ này trước, rồi mới đi sâu vào từng metric.

### Bản đồ tổng thể

```
                        ┌─────────────────┐
                        │   ME (Chi phí)   │
                        └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    ▼            ▼             ▼
              ME Ads Install  ME Brand    ME Overhead
              (chi phí paid)  (chi phí     (chi phí
                              thương hiệu) vận hành)
                    │
                    ▼
            ┌───────────────┐       ┌───────────────┐
            │  User Ads     │       │ User Organic   │
            │  (paid install)│      │(organic install)│
            └───────┬───────┘       └───────┬───────┘
                    │                       │
                    └───────────┬───────────┘
                                ▼
                    ┌───────────────────┐
                    │   User Tổng       │
                    │   (total install) │
                    └───────────────────┘
                                │
                    ┌───────────┼───────────┐
                    ▼           ▼           ▼
               Active User   Revenue    Retention
```

### Ba nhóm metrics chính

| Nhóm | Metrics | Đo gì | Ví như... |
|------|---------|-------|-----------|
| **Volume** | User Tổng, User Ads, User Organic, Impression, PPV | Bao nhiêu? | Đếm số khách vào cửa hàng |
| **Efficiency** | CPI, CR (store), CTR, Organic Share, Me/Re | Tốn bao nhiêu cho mỗi kết quả? | Giá thuê mỗi mét kệ hàng |
| **Quality** | Retention D1/D7/D30, LTV, ARPPU | Khách có quay lại? Có chi tiền? | Khách mua lần 2, lần 3 |

Mối quan hệ: Volume cho biết **bao nhiêu**, Efficiency cho biết **đắt hay rẻ**, Quality cho biết **có đáng không**. Ba nhóm này phải đọc cùng nhau. Volume tăng nhưng Quality giảm = bơm nước vào thùng thủng. Efficiency tốt nhưng Volume quá thấp = tiết kiệm quá mức, không đủ scale.

> 🔑 Key takeaway: Không có metric nào đứng một mình có ý nghĩa. Luôn đọc metrics theo cụm — Volume + Efficiency + Quality — để thấy bức tranh thật.

---

## Chương 3: Funnel metrics — dòng nước chảy qua phễu

### Câu chuyện mở đầu

Hãy tưởng tượng em đổ 1 lít nước vào một cái phễu có 3 tầng lọc. Tầng 1 lọc ra cát (lọc thô), tầng 2 lọc vi khuẩn (lọc tinh), tầng 3 lọc khoáng chất (tinh chế). Cuối cùng em thu được bao nhiêu nước sạch phụ thuộc vào **từng tầng lọc**, không chỉ tổng lượng nước đổ vào.

UA funnel hoạt động y hệt:

### iOS Funnel (App Store Connect)

```
Impression → Product Page View → Install
   100%    →      CTR = ?%     →  CR = ?%
```

| Bước | Metric | Ý nghĩa | Yếu tố ảnh hưởng |
|------|--------|---------|-------------------|
| Impression | Số lần app xuất hiện | Bao nhiêu người nhìn thấy app | Keyword ranking, browse placement, ads |
| Product Page View (PPV) | Số lần xem trang chi tiết | Bao nhiêu người tò mò tap vào | Icon, title, subtitle, rating, 3 screenshot đầu |
| Install | Số lượt cài đặt | Bao nhiêu người quyết định tải | Full screenshots, description, reviews, size app |

**CTR = PPV / Impression** — tỷ lệ "nhìn thấy → tò mò"
**CR = Install / PPV** — tỷ lệ "tò mò → hành động"

### Android Funnel (Play Console)

```
Store Listing Visitors → Install
        100%           →  CR = ?%
```

Play Console gộp Impression và PPV thành "Store Listing Visitors" (người ghé thăm trang listing). Nên Android chỉ có 1 tỷ lệ chuyển đổi chính: **CR = Install / Visitors**.

### Cách đọc funnel

**Nguyên tắc vàng: Tìm tầng lọc bị tắc.**

Ví dụ: Impression = 100,000. PPV = 5,000. Install = 2,500.
- CTR = 5% (trung bình cho category)
- CR = 50% (rất tốt)
- → Vấn đề ở đâu? Ở **discovery** — app không được nhìn thấy đủ nhiều, HOẶC nhìn thấy rồi nhưng ấn tượng đầu tiên (icon, title) chưa đủ hấp dẫn.

Ví dụ ngược: Impression = 500,000. PPV = 50,000. Install = 5,000.
- CTR = 10% (tốt)
- CR = 10% (thấp)
- → Discovery tốt, nhưng **conversion** có vấn đề — người xem trang listing nhưng không tải. Cần cải thiện screenshots, reviews, description.

> 💡 Mẹo thực tế: Khi report nói "install giảm", câu hỏi đầu tiên phải là: giảm ở tầng nào? Impression giảm (ít người thấy) hay CR giảm (thấy nhưng không tải)? Hai nguyên nhân, hai cách xử lý hoàn toàn khác nhau.

> 🔑 Key takeaway: Funnel là công cụ chẩn đoán. Đừng nhìn số install rồi kết luận — hãy đi ngược funnel để tìm đúng tầng bị tắc.

---

## Chương 4: Efficiency metrics — bao nhiêu phân bón cho một trái

### Câu chuyện mở đầu

Nhà em trồng cây ăn quả. Năm ngoái bón 10kg phân, thu 100 trái xoài. Năm nay bón 20kg phân, thu 120 trái. "Nhiều trái hơn!" — đúng, nhưng hiệu quả thì **kém hơn**. Năm ngoái 1kg phân = 10 trái. Năm nay 1kg phân = 6 trái. Nếu chỉ nhìn tổng số trái mà không tính hiệu quả trên mỗi kg phân, em sẽ tưởng mình đang làm tốt trong khi thực ra đang lãng phí.

### CPI — Cost Per Install

```
CPI = ME Ads Install / User Ads
```

CPI là chi phí để có 1 user từ paid ads. Đây là metric **hiệu quả cốt lõi** của paid UA.

| CPI | Ý nghĩa | Hành động |
|-----|---------|-----------|
| Giảm so với kỳ trước | Mua user rẻ hơn | Cân nhắc scale nếu quality giữ nguyên |
| Tăng so với kỳ trước | Mua user đắt hơn | Kiểm tra: do đấu giá tăng? Creative mệt? Market mới đắt? |
| Thấp hơn benchmark | Hiệu quả tốt so với ngành | Đang ở vị thế tốt |
| Cao hơn benchmark | Hiệu quả kém so với ngành | Cần optimize creative, targeting, hoặc chuyển budget |

**Lưu ý quan trọng:** CPI phải tính **trực tiếp từ raw numbers**, không average CPI của từng ngày. 

Sai: `CPI trung bình = (CPI ngày 1 + CPI ngày 2 + ... + CPI ngày 30) / 30`
Đúng: `CPI = Tổng ME Ads Install cả tháng / Tổng User Ads cả tháng`

Hai cách cho kết quả khác nhau khi spend không đều giữa các ngày. Cách thứ hai mới chính xác.

### Organic Share

```
Organic Share = User Organic / User Tổng × 100%
```

Organic Share cho biết bao nhiêu % user đến "miễn phí" (không qua paid ads). Chỉ số này phản ánh **sức khỏe tự nhiên** của app.

| Organic Share | Tín hiệu | Suy nghĩ tiếp |
|---------------|-----------|----------------|
| > 70% | App có sức hút tự nhiên cao | Paid đang đóng vai trò bổ trợ, tốt |
| 50-70% | Cân bằng | Kiểm tra: organic đang tăng hay paid đang giảm? |
| < 50% | Phụ thuộc paid | Nếu dừng paid, user giảm quá nửa. Rủi ro. |

**Cẩn thận:** Organic Share giảm không luôn là xấu. Nếu em tăng budget paid ads → User Ads tăng nhanh → Organic Share giảm dù User Organic không đổi. Đó là kết quả mong đợi, không phải vấn đề. Organic Share chỉ thực sự đáng lo khi **User Organic giảm tuyệt đối** (số lượng giảm, không chỉ tỷ lệ giảm).

### Me/Re — Marketing Efficiency Ratio

```
Me/Re = ME Tổng / Revenue × 100%
```

Me/Re cho biết em chi bao nhiêu đồng marketing để tạo ra 1 đồng doanh thu. Đây là metric ở tầng cao nhất — nối marketing cost với business outcome.

| Me/Re | Đọc như thế nào |
|-------|----------------|
| 20% | Chi 20 đồng marketing để kiếm 100 đồng revenue. Còn 80 đồng cho COGS, vận hành, lợi nhuận. |
| 50% | Chi 50 đồng cho 100 đồng revenue. Margin hẹp. |
| > 100% | Chi nhiều hơn thu. Chấp nhận lỗ để tăng trưởng (phổ biến ở market mới). |

> 🔑 Key takeaway: Volume metrics trả lời "bao nhiêu", efficiency metrics trả lời "có đáng không". CPI cho UA, Me/Re cho toàn bộ marketing. Luôn tính từ tổng raw numbers, không average.

---

## Chương 5: Trend reading — đọc nhịp tim, không đọc từng nhịp

### Câu chuyện mở đầu

Khi bác sĩ nhìn monitor nhịp tim, họ không hoảng mỗi khi nhịp nhảy lên hoặc xuống 1-2 bpm. Họ nhìn **xu hướng**: nhịp tim đang tăng dần trong 1 giờ qua? Đang dao động bất thường? Hay ổn định trong biên độ bình thường?

Đọc data UA cũng vậy. Một ngày CPI tăng 20% — có thể chỉ là noise. CPI tăng 20% liên tục 7 ngày — đó là trend, cần hành động.

### Ba cấp độ đọc trend

**Cấp 1 — Daily (nhịp tim):** Nhìn dao động hàng ngày. Chủ yếu để phát hiện anomaly (đột biến bất thường), KHÔNG để ra quyết định. Đây là cấp "theo dõi", không phải "hành động."

**Cấp 2 — Weekly (huyết áp):** So sánh tuần này vs tuần trước. Đủ dài để loại bỏ noise hàng ngày, đủ ngắn để bắt trend sớm. Đây là cấp ra quyết định chiến thuật (thay creative, điều chỉnh bid).

**Cấp 3 — Monthly/Quarterly (xét nghiệm tổng quát):** Nhìn toàn cảnh. Đủ dài để thấy seasonal patterns, đủ rộng để đánh giá chiến lược. Đây là cấp ra quyết định chiến lược (mở market mới, tăng/giảm budget tổng).

### Cách đọc trend — 3 câu hỏi

Khi nhìn một đường trend, luôn hỏi:

1. **Hướng nào?** Tăng, giảm, hay đi ngang (sideways)?
2. **Tốc độ?** Tăng/giảm nhanh (accelerating) hay chậm (decelerating)?
3. **So với gì?** So liền kỳ (PoP) thấy momentum. So cùng kỳ năm trước (YoY) loại bỏ mùa vụ.

### Ví dụ thực tế

```
User Organic (JP market):
- T1/2026: 12,000
- T2/2026: 10,500
- T3/2026: 11,800
```

Đọc nhanh: T2 giảm, T3 phục hồi gần T1. Nhưng đọc sâu hơn:
- T1 → T2: giảm 12.5%. Nhưng T2 ngắn hơn T1 (28 vs 31 ngày). Nếu tính daily average: T1 = 387/ngày, T2 = 375/ngày → giảm chỉ 3%. Không đáng lo.
- T2 → T3: T3 = 381/ngày → gần như đi ngang.
- YoY: T1-T3/2025 vs T1-T3/2026 mới cho biết thực sự đang grow hay stagnate.

> 💡 Mẹo: Khi so sánh tháng, luôn chia cho số ngày để có daily average. Tháng 2 luôn "thua" tháng 1 và tháng 3 vì ngắn hơn 2-3 ngày — đó là hiệu ứng lịch, không phải hiệu suất giảm.

> 🔑 Key takeaway: Một data point là sự kiện. Hai data point là hướng. Ba data point trở lên mới là trend. Không bao giờ ra quyết định dựa trên 1 ngày data.

---

## Chương 6: Anomaly detection — khi máy báo động kêu

### Câu chuyện mở đầu

Trong bệnh viện, máy monitor kêu "bíp bíp" liên tục. Hầu hết là báo động giả — dây điện cực lỏng, bệnh nhân cựa mình. Nhưng y tá giỏi biết phân biệt: tiếng bíp nào cần chạy tới kiểm tra, tiếng nào chỉ cần reset máy.

Anomaly trong data UA cũng vậy. Không phải mọi biến động đều là vấn đề. Nhưng bỏ qua anomaly thật thì hậu quả lớn.

### Anomaly là gì?

Anomaly = data point lệch khỏi pattern bình thường một cách bất ngờ. Ví dụ:
- CPI JP trung bình 7 ngày qua = $2.5, hôm nay = $5.0 → anomaly
- Install organic VN trung bình = 500/ngày, hôm nay = 150 → anomaly
- CR store TW ổn định 35%, tuần này = 22% → anomaly

### 4 loại anomaly thường gặp

| Loại | Mô tả | Ví dụ | Thường do |
|------|--------|-------|-----------|
| **Spike** | Tăng đột ngột | Install tăng gấp 3 trong 1 ngày | Viral content, đối thủ bị gỡ, feature by store |
| **Drop** | Giảm đột ngột | Organic giảm 50% overnight | App crash, store xóa ranking, competitor launch |
| **Drift** | Thay đổi dần nhưng liên tục | CPI tăng đều 5% mỗi tuần, 6 tuần liền | Creative fatigue, auction competition tăng dần |
| **Pattern break** | Mất pattern đã có | Thứ 7 luôn thấp nhất tuần, tuần này thứ 7 cao nhất | Event đặc biệt, lỗi tracking, bot traffic |

### Quy trình xử lý anomaly

```
Phát hiện anomaly → Xác nhận (real hay noise?) → Phạm vi? → Nguyên nhân? → Hành động
```

**Bước 1 — Xác nhận:** Data có đúng không? Check tracking, check nguồn data. Nhiều "anomaly" hóa ra là lỗi tracking hoặc data chưa đầy đủ (partial day).

**Bước 2 — Phạm vi:** Ảnh hưởng 1 market hay tất cả? 1 channel hay cross-channel? Ví dụ: install giảm ở MỌI market = có thể app issue. Giảm ở MỘT market = có thể market-specific event.

**Bước 3 — Nguyên nhân:** Kiểm tra theo thứ tự:
1. **Internal:** App update? Server down? Tracking lỗi? Budget cap?
2. **Platform:** Store ranking thay đổi? Algorithm update? Policy change?
3. **External:** Đối thủ? Seasonal event? Tin tức liên quan?
4. **Market:** Cultural event? Lịch nghỉ lễ? Kinh tế vĩ mô?

**Bước 4 — Hành động:** Tùy mức độ — monitor thêm, escalate, hay xử lý ngay.

### Ngưỡng cảnh báo tham khảo

| Metric | Ngưỡng Daily | Ngưỡng Weekly | Hành động |
|--------|-------------|---------------|-----------|
| CPI | ±30% vs 7-day avg | ±20% vs 4-week avg | Check creative, bid, competition |
| Install (per market) | ±40% vs 7-day avg | ±25% vs 4-week avg | Check funnel, ranking, app issues |
| CR Store | ±20% vs 30-day avg | ±15% vs quarter avg | Check listing changes, reviews, competitor |
| Organic Share | N/A | ±10pp vs 4-week avg | Check cross-channel effect |

> 🔑 Key takeaway: Anomaly detection là kỹ năng tìm kim trong đống rơm. Hầu hết dao động là noise — nhưng không được bỏ lỡ signal thật. Luôn xác nhận trước, rồi mới điều tra nguyên nhân.

---

## Chương 7: So sánh đúng cách — so táo với táo

### Câu chuyện mở đầu

Em so lương tháng 1 và lương tháng 2 để xem mình giàu hơn hay nghèo hơn. Nhưng tháng 1 em nhận thưởng Tết, tháng 2 không. Nếu em nói "thu nhập giảm 40% tháng 2" — đúng về số, nhưng sai về ý nghĩa. Đó không phải so sánh công bằng vì tháng 1 có yếu tố bất thường.

### 5 nguyên tắc so sánh

**Nguyên tắc 1 — Cùng độ dài thời gian:**
So T3 (31 ngày) với T2 (28 ngày) → sai. Convert sang daily average trước khi so.

**Nguyên tắc 2 — Cùng bối cảnh mùa vụ:**
So T1 VN (có Tết) với T12 VN (trước Tết) → misleading. Dùng YoY (so T1/2026 vs T1/2025) để loại yếu tố seasonal.

**Nguyên tắc 3 — Cùng scope:**
So market JP (mature, 3 năm hoạt động) với market ID (mới, 6 tháng) → không công bằng. So từng market với chính nó ở period trước, hoặc so market cùng maturity.

**Nguyên tắc 4 — Cùng phương pháp tính:**
CPI tháng này tính theo formula mới (bao gồm cả retargeting cost) vs tháng trước tính formula cũ (chỉ install cost) → so sánh vô nghĩa. Ghi rõ methodology.

**Nguyên tắc 5 — So absolute VÀ relative:**
Install tăng 50% nghe ấn tượng — nhưng nếu từ 100 lên 150, đó chỉ thêm 50 user. Luôn ghi cả số tuyệt đối và phần trăm.

### Liền kỳ (PoP) vs Cùng kỳ (YoY) — khi nào dùng gì?

| So sánh | Khi nào dùng | Ưu điểm | Hạn chế |
|---------|-------------|---------|---------|
| **Liền kỳ (PoP)** | Muốn thấy momentum gần nhất | Phản ứng nhanh, thấy thay đổi tức thì | Bị nhiễu bởi seasonal, events |
| **Cùng kỳ (YoY)** | Muốn loại bỏ seasonal effect | Công bằng hơn, loại yếu tố mùa | Chậm, thị trường có thể thay đổi cấu trúc sau 1 năm |
| **Cả hai** | Luôn luôn — đây là standard | Toàn diện nhất | Cần nhiều data hơn |

> 🔑 Key takeaway: So sánh sai còn tệ hơn không so sánh. Luôn kiểm tra: cùng độ dài? cùng bối cảnh? cùng scope? cùng methodology? Có cả absolute lẫn relative?

---

## Chương 8: Cohort & Segment — không phải user nào cũng giống nhau

### Câu chuyện mở đầu

Em mở quán cà phê. Mỗi ngày 100 khách. Em nói "doanh thu trung bình 30,000đ/khách." Nhưng thực ra: 20 khách sáng order combo bữa sáng 80,000đ, 80 khách chiều chỉ mua trà đá 10,000đ. Nếu em chỉ nhìn trung bình, em sẽ bỏ lỡ insight: nên đầu tư nhiều hơn vào menu bữa sáng.

### Segment — chia theo đặc điểm

Thay vì nhìn "tất cả user" như một khối, chia nhỏ theo đặc điểm:

| Segment theo | Ví dụ | Insight có thể tìm |
|-------------|-------|---------------------|
| Market | JP, VN, TW, ID, US | Market nào CPI tốt nhất? Organic share cao nhất? |
| Channel | Google, Meta, ASA, TikTok, Organic | Channel nào mang user chất lượng cao nhất? |
| Platform | iOS vs Android | Platform nào convert tốt hơn? LTV cao hơn? |
| Campaign type | Brand vs Generic vs Competitor | Keyword loại nào hiệu quả nhất? |
| Creative type | Video vs Image vs Carousel | Format nào CTR cao nhất? |

### Cohort — chia theo thời gian

Cohort = nhóm user được acquire (cài app) cùng 1 thời điểm. Ví dụ: "cohort tháng 1/2026" = tất cả user cài app trong tháng 1/2026.

Tại sao quan trọng? Vì user cài app tháng 1 và user cài app tháng 6 có thể có hành vi rất khác nhau — do seasonal, do chiến dịch khác nhau, do app version khác nhau.

### Ví dụ thực tế

```
Retention D7:
- Cohort T1/2026 (chủ yếu organic): 45%
- Cohort T2/2026 (push paid ads mạnh): 28%
- Cohort T3/2026 (paid + ASO optimize): 35%
```

Nhìn trung bình D7 = 36% → "ổn". Nhưng nhìn theo cohort → thấy rõ: khi push paid mạnh, quality giảm. Khi kết hợp paid + ASO, quality phục hồi một phần. Insight này chỉ visible khi phân tích theo cohort.

> 🔑 Key takeaway: "User trung bình" là ảo. Luôn segment và cohort để thấy sự thật ẩn sau con số trung bình.

---

## Chương 9: Data pitfalls — những cái bẫy kinh điển

### 9 cái bẫy mà UA mới hay mắc

**Bẫy 1 — Correlation ≠ Causation (Tương quan ≠ Nhân quả)**
"Tháng này tăng budget ads → organic cũng tăng → Ads giúp organic!" — Có thể. Nhưng cũng có thể organic tăng do đầu năm học mới, hoặc do đối thủ giảm. Đừng dùng mũi tên nhân quả (→) khi chưa verify.

**Bẫy 2 — Survivorship bias (Thiên lệch sống sót)**
"Creative A có CR 8%, cao nhất!" — Nhưng Creative A chỉ chạy ở JP (market dễ convert). Creative B có CR 4% nhưng chạy ở 4 market khó. So không công bằng.

**Bẫy 3 — Small sample size (Mẫu quá nhỏ)**
"Keyword 'mazii jlpt n3' có CR 25%!" — Nhưng chỉ có 4 click, 1 install. Với mẫu 4, sai số quá lớn. Cần ít nhất 100+ data point để kết luận có ý nghĩa.

**Bẫy 4 — Attribution overlap (Ghi công trùng)**
User search "mazii" trên store → thấy ad → click ad → cài. Paid ads ghi "1 install". Nhưng user này đã biết app rồi (search brand keyword) — nếu không có ad, họ vẫn tải qua organic. Đây là over-attribution cho paid.

**Bẫy 5 — Averaging averages (Trung bình của trung bình)**
CPI JP = $3, CPI VN = $0.5. "CPI trung bình = $1.75" — sai. Nếu JP spend $3,000 (1,000 user) và VN spend $500 (1,000 user), CPI thực = $3,500 / 2,000 = $1.75 — trùng hợp đúng. Nhưng nếu JP spend $3,000 (1,000 user) và VN spend $250 (500 user), CPI thực = $3,250 / 1,500 = $2.17. Luôn tính từ tổng.

**Bẫy 6 — Time zone mismatch**
Data từ App Store (UTC), data từ Google Ads (account timezone), data từ Meta (ad account timezone) — nếu không align timezone, so sánh daily data sẽ bị lệch.

**Bẫy 7 — Partial data (Data chưa đầy đủ)**
Report chạy lúc 14:00 → data hôm nay chỉ có nửa ngày → install "giảm 50% so với hôm qua." Không phải giảm, data chưa cập nhật hết.

**Bẫy 8 — VN locale parsing**
Play Console export dùng dấu `.` làm thousands separator: `2.760` = 2,760 (KHÔNG phải 2.76). Nếu parse sai → mọi số đều sai gấp 1,000 lần.

**Bẫy 9 — Vanity metrics (Số đẹp nhưng vô nghĩa)**
"Impression tăng 300%!" — Nhưng install không tăng → chỉ chi nhiều tiền hơn để được hiển thị, nhưng không ai tải.

> 🔑 Key takeaway: Data pitfalls thường đến từ việc vội kết luận. Mỗi khi muốn nói "X gây ra Y" hoặc "metric Z tốt" — dừng lại 5 giây, kiểm tra: mẫu đủ lớn chưa? so sánh công bằng chưa? có confounding factor nào chưa xét?

---

## Chương 10: Quy trình đọc data hàng ngày

### Morning check — 15 phút

1. **Mở dashboard tổng** → Nhìn 4 số: User Tổng, User Ads, User Organic, CPI (per market).
2. **So với hôm qua và 7-day average** → Có anomaly không? (dùng ngưỡng ở Chương 6)
3. **Nếu có anomaly** → Ghi note, bắt đầu điều tra. Nếu không → move on.
4. **Check budget pacing** → Budget hôm nay tiêu bao nhiêu % so với kế hoạch?

### Weekly review — 30 phút

1. **So sánh tuần này vs tuần trước** (7 ngày vs 7 ngày — cùng thứ) → Volume, Efficiency, Quality.
2. **Segment theo market** → Market nào up, market nào down?
3. **Segment theo channel** → Channel nào hiệu quả, channel nào lãng phí?
4. **Cross-check derived metrics** → CPI, Me/Re, Organic Share — tính lại từ raw, đảm bảo khớp.
5. **Update trend notes** → Tuần này confirm trend tuần trước, hay reverse?

### Monthly/Period review — 60 phút

1. **Tổng hợp Volume + Efficiency + Quality** → 3 nhóm metrics đầy đủ.
2. **So sánh PoP + YoY** → Bắt buộc cả hai (xem CLAUDE.md rule).
3. **Funnel analysis** → Tầng nào đang tắc?
4. **Cohort comparison** → User tháng này vs tháng trước, quality khác gì?
5. **Anomaly recap** → Những anomaly trong tháng, đã giải thích hết chưa?
6. **Action items** → Từ data, 3-5 actions cần làm tháng tới.

### Checklist trước khi gửi report

- [ ] Metrics tính từ raw numbers, không average of averages
- [ ] Có cả PoP và YoY comparison
- [ ] Daily average thay vì total khi so tháng khác độ dài
- [ ] Anomaly đã giải thích hoặc ghi rõ "đang điều tra"
- [ ] Segment theo market + channel (không chỉ aggregate)
- [ ] VN locale parsed đúng (Play Console data)
- [ ] Data period ghi rõ (ngày bắt đầu — ngày kết thúc)
- [ ] Nguồn data ghi rõ (platform nào, export khi nào)

> 🔑 Key takeaway: Đọc data có quy trình, không phải "mở lên nhìn". Quy trình giúp em không bỏ sót, không hoảng loạn, và không kết luận vội.
