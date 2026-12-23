# Audience Strategy & Saturation Detection

> Reference cho UA Paid Ads Specialist khi quản lý audience, phát hiện saturation, và mở rộng audience across platforms.

---

## 1. Audience Types per Platform

### Meta Ads

| Audience Type | Mô tả | Khi nào dùng | Quality |
|--------------|-------|-------------|---------|
| **Custom Audience** | Upload list (email, phone, IDFA). Hoặc app events (installers, purchasers, trial users) | Retarget, lookalike seed | Cao nhất — actual users |
| **Lookalike 1%** | 1% population giống nhất Custom Audience | Main prospecting | Cao |
| **Lookalike 2-3%** | Broader — nhiều user hơn, ít giống hơn | Scale sau khi 1% cạn | Trung bình |
| **Lookalike 4-5%** | Broadest lookalike | Last resort trước broad | Thấp hơn |
| **Interest/Behavior** | Target theo interest (language learning, Japan travel, education) | Khi chưa có Custom Audience đủ lớn | Varies |
| **Advantage+ (broad)** | Meta algorithm tự tìm | Scale, khi manual targeting cạn | Algorithm-dependent |

**Lookalike source quality**: Purchasers > Trial Started > Active Users > All Installers. Luôn dùng highest-value seed.

### Google Ads (UAC)

| Audience Type | Mô tả | Ghi chú |
|--------------|-------|---------|
| **UAC Auto** | Google tự chọn audience dựa trên creative + conversion data | Black box — không control trực tiếp |
| **Custom Segments** (ACi/ACA) | Define by search terms, app interests, URLs | Chỉ available cho một số campaign types |

**Lưu ý**: UAC không cho phép target cụ thể như Meta. Optimization chủ yếu qua creative assets + bid strategy.

### TikTok Ads

| Audience Type | Mô tả | Khi nào dùng |
|--------------|-------|-------------|
| **Custom Audience** | App events, customer file, engagement | Retarget, seed |
| **Lookalike** | Tương tự Meta nhưng ít granular hơn | Prospecting |
| **Interest/Behavior** | Category: Education, Language Learning | Khi chưa có Custom Audience |
| **Broad** | Không targeting, algorithm tự tìm | Scale, creative-dependent |

### Apple Search Ads

| Audience Type | Mô tả | Khi nào dùng |
|--------------|-------|-------------|
| **All Users** | Mọi người search keyword target | Default |
| **New Users** | Chưa install app | Acquisition |
| **Returning Users** | Đã install nhưng uninstalled | Win-back |
| **Users of My Other Apps** | Cross-promote | Upsell |

---

## 2. Audience Overlap Detection

### Vấn đề
Chạy nhiều ad sets cùng lúc trên cùng platform → audiences overlap → đấu giá với chính mình → CPI tăng giả.

### Meta Audience Overlap Tool
1. Audiences → chọn 2+ audiences → Actions → Show Audience Overlap
2. **Ngưỡng**: Overlap > 30% = cần action (gộp hoặc exclude)

### Estimation khi không có tool
- Lookalike 1% vs 2%: overlap ~50-70% (2% chứa toàn bộ 1%)
- Lookalike 1% vs 3%: overlap ~30-50%
- Interest A vs Interest B (related): overlap ~20-40%
- Heuristic: nếu 2 ad sets có CPI tương tự + cùng market + cùng platform → khả năng overlap cao

### Action khi overlap cao
- **Gộp audiences**: Combine vào 1 ad set, để algorithm optimize
- **Exclude**: Ad set B exclude audience A
- **Advantage+**: Chuyển sang broad targeting, bỏ manual split

---

## 3. Saturation Detection Framework

### 3 tín hiệu audience cạn

| # | Signal | Cách đo | Ngưỡng cảnh báo |
|---|--------|---------|-----------------|
| 1 | **CPI curve** | CPI tăng dần đều qua 2+ tuần, dù creative + bid không đổi | CPI tăng >15% trong 2 tuần liên tiếp |
| 2 | **Frequency** | Số lần trung bình 1 user thấy ad trong 7 ngày | Cold: Meta >2.5, TikTok >3. Retarget: >5 |
| 3 | **Reach/Impression ratio** | Unique reach / total impressions (7-day rolling) | Ratio < 0.3 = phần lớn impression là repeat views |

### Đánh giá
- **1/3 signals**: Monitor, chưa cần action
- **2/3 signals**: Audience đang cạn → bắt đầu expansion (xem section 5)
- **3/3 signals**: Audience cạn rõ ràng → mở rộng ngay hoặc giảm budget cho platform này

### Saturation vs Creative Fatigue
Hai hiện tượng khác nhau, cần phân biệt:

| | Audience Saturation | Creative Fatigue |
|--|--------------------|-----------------| 
| **Tín hiệu** | CPI tăng + frequency tăng + mọi creative đều giảm | CTR giảm cho creative cụ thể, creative khác vẫn OK |
| **Root cause** | Hết người mới trong audience | Người đã xem ad quá nhiều lần, nội dung cũ |
| **Action** | Mở rộng audience | Thay creative mới |
| **Test** | Thay creative mới → CPI vẫn cao = saturation | Thay creative mới → CPI giảm = fatigue |

---

## 4. Frequency Management

### Frequency Caps khuyến nghị

| Platform | Funnel Stage | Frequency Cap | Lý do |
|----------|-------------|---------------|-------|
| Meta | Cold (TOF) | ≤ 2.5/tuần | Quá nhiều = annoyance + wasted spend |
| Meta | Warm (MOF) | ≤ 4/tuần | Đã biết brand, tolerance cao hơn |
| Meta | Retarget (BOF) | ≤ 5/tuần | Highest intent, nhưng vẫn có giới hạn |
| TikTok | Cold | ≤ 3/tuần | Content-first, repeat = instant scroll |
| TikTok | Retarget | ≤ 5/tuần | — |
| Google UAC | N/A | Không set trực tiếp | Monitor trong reporting, alert nếu >4/tuần |
| ASA | N/A | Không áp dụng | Search-based, user-initiated |

### Khi frequency vượt ngưỡng
1. **Check budget vs audience size**: Budget quá cao cho audience nhỏ → frequency tự tăng
2. **Reduce daily budget** hoặc **expand audience** — không phải reduce bid
3. **Rotate creative**: Cùng audience nhưng creative khác → reset frequency cảm nhận

---

## 5. Audience Expansion Playbook

Khi audience hiện tại cạn, mở rộng theo thứ tự (từ an toàn → rủi ro cao):

### Bước 1: Mở rộng Lookalike
- 1% → 2% → 3% → 5%. Mỗi bước monitor CPI 7 ngày trước khi mở tiếp
- **Gate**: CPI tăng >20% so với tier trước → dừng, không mở thêm
- Quality trade-off: mỗi tier rộng hơn = CPI có thể rẻ hơn (nhiều inventory) nhưng traffic quality thấp hơn

### Bước 2: Thêm Interest layers
- Kết hợp interest targeting mới với existing Lookalike
- Test: related interests (language learning + study abroad + Japan culture)
- Avoid: too broad interests (education → quá chung)

### Bước 3: Broad / Advantage+
- Meta Advantage+: bỏ manual targeting, để algorithm optimize
- TikTok Broad: không targeting, creative-dependent hoàn toàn
- **Prerequisites**: Cần ≥50 conversions/tuần cho algorithm learn. Dưới ngưỡng → algorithm không đủ signal
- **Monitor chặt hơn**: CPI + traffic quality proxy (trial start rate). Broad có thể mang volume nhưng quality thấp

### Bước 4: Geo expansion
- Thị trường mới = audience hoàn toàn mới
- Cần: localize creative + set CPI benchmark mới cho market đó
- Risk cao nhất: không có historical data, CPI benchmark chưa rõ
- Start small: $20-50/ngày, 2 tuần test, đạt stable CPI mới scale

### Decision tree tổng hợp

```
Audience hiện tại cạn (2/3 saturation signals)
│
├── Lookalike 1% đang dùng?
│   ├── Có → Mở sang 2-3% (Bước 1)
│   └── Chưa → Tạo Lookalike từ best Custom Audience
│
├── Lookalike 3-5% cũng cạn?
│   ├── Có → Thêm Interest layers (Bước 2) hoặc Broad (Bước 3)
│   └── Chưa → Tiếp tục scale Lookalike
│
├── Broad cũng saturating?
│   ├── Có → Geo expansion (Bước 4) hoặc accept ceiling
│   └── Chưa → Optimize creative cho Broad
│
└── Tất cả options cạn?
    → Đây là natural ceiling cho platform này. 
      Dịch budget sang platform khác hoặc accept current volume.
```
