# Attribution & Measurement Constraints

> Reference cho UA Paid Ads Specialist khi đánh giá độ chính xác của data attribution trên các ads platforms, đặc biệt sau iOS 14.5+.

---

## 1. iOS 14.5+ App Tracking Transparency (ATT)

### Cơ chế
- Từ iOS 14.5 (04/2021), mọi app phải hỏi user opt-in trước khi track cross-app.
- User chọn "Ask App Not to Track" → platform ads KHÔNG nhận conversion event cho user đó.

### Impact thực tế
- **Opt-in rate trung bình**: ~25-35% (varies by category, market, app trust level)
- **Hệ quả**: 65-75% iOS conversions KHÔNG được report trực tiếp về platform ads
- **Meta Ads**: Under-report iOS conversions 20-40%. Bù bằng Aggregated Event Measurement (AEM) + modeled conversions
- **TikTok Ads**: Under-report tương tự. Bù bằng self-attribution + SKAN
- **Google Ads (UAC)**: Dùng modeled conversions (Google's own model), ít transparent
- **Apple Search Ads**: Ít bị ảnh hưởng — first-party data Apple, không phụ thuộc ATT

### Hệ quả cho phân tích
- CPI từ Meta/TikTok iOS campaigns có thể **cao hơn thực tế** (ít conversions được report → CPI trông đắt hơn)
- So sánh CPI cross-platform phải cẩn thận: ASA CPI "chính xác hơn" không có nghĩa ASA "hiệu quả hơn" — chỉ là data đầy đủ hơn
- Trend MoM vẫn đáng tin (cùng bias) — absolute numbers cần discount

---

## 2. SKAdNetwork (SKAN)

### Cơ chế
- Apple's privacy-preserving attribution framework. Báo cáo conversion ở mức **campaign**, không user-level.
- Mỗi app đăng ký tối đa **64 conversion values** (6-bit) — mapping thô.

### SKAN 4.0 (hiện tại)
- 3 postback windows: Day 0-2, Day 3-7, Day 8-35
- Postback 1: fine-grained conversion value (64 values) nếu crowd size đủ, coarse (low/medium/high) nếu không
- Postback 2 & 3: chỉ coarse values
- **Delay**: Postback 1 gửi 24-48h sau timer lock. Postback 2: 3-7 ngày. Postback 3: 8-35 ngày.

### Limitations thực tế
- **Không có user-level data** → không biết user X từ campaign A hay B
- **64 values** → mapping thường: 0-10 = install only, 11-30 = trial, 31-50 = purchase, 51-63 = high-value. Granularity thấp
- **Crowd anonymity**: Nếu campaign có ít installs → chỉ nhận coarse value → mất chi tiết
- **Delay**: Data SKAN đến muộn → báo cáo ngày 1-2 sau launch KHÔNG đáng tin

### Checklist khi đọc SKAN data
- [ ] Campaign có đủ volume cho fine-grained values không? Nếu không → đang đọc coarse → precision thấp
- [ ] Conversion value mapping có up-to-date không? (mapping cũ → misinterpret events)
- [ ] Data delay: postback đã đến đủ chưa? (wait ≥3 ngày cho postback 1)

---

## 3. Platform-Specific Attribution

### Meta Ads
- **Aggregated Event Measurement (AEM)**: Giới hạn 8 conversion events/domain cho web, ít ảnh hưởng app install nhưng ảnh hưởng post-install events
- **Modeled conversions**: Meta estimate conversions bị mất do ATT. Số liệu Meta báo = actual + modeled
- **View-through attribution**: Meta default 1-day view, 7-day click. View-through inflates install count — user có thể thấy ad nhưng install vì lý do khác
- **Recommendation**: So sánh Meta reported installs vs actual installs từ app analytics. Gap = modeled + view-through inflation

### Google Ads
- **Consent mode**: Google dùng machine learning bù đắp missing conversions
- **Modeled conversions**: Gần real-time nhưng vẫn là estimate. Không tách được "actual measured" vs "modeled"
- **UAC black box**: Không biết Google phân phối ad ở đâu (Search, Display, YouTube, Play Store) → attribution opacity
- **Recommendation**: Trust trend hơn absolute number. CPI delta MoM đáng tin hơn CPI absolute

### TikTok Ads
- **Self-attribution + SKAN**: TikTok dùng cả hai → risk overcount (cùng 1 install được count 2 lần)
- **Click-through attribution**: Default 7-day click. TikTok users thường xem video → search app store → install (không click ad) → under-report view-through
- **Recommendation**: TikTok reported installs có thể overcount 10-20%. Cross-check với app analytics

### Apple Search Ads
- **First-party data**: Apple đo trực tiếp, không phụ thuộc ATT
- **Attribution accuracy**: Cao nhất trong các platforms
- **Caveat**: ASA chỉ đo search → click → install. Không tính user đã biết app từ Meta/TikTok rồi search install → ASA "hớt" credit

---

## 4. Multi-Touch Attribution Awareness

### Last-click bias (mặc định hầu hết platforms)
- **Search ads (ASA, Google Search)**: Được credit cao vì user chủ động search → click → install. Nhưng awareness có thể đến từ Meta/TikTok trước đó
- **Display/Video (Meta, TikTok)**: Bị undervalue vì tạo awareness nhưng user không click trực tiếp → search install sau

### Hệ quả thực tế
- Kill Meta campaign → ASA install có thể giảm theo (mất awareness funnel trên)
- Scale ASA → tưởng hiệu quả nhưng có thể chỉ đang "hớt" users Meta đã nurture
- CPI ASA trông "rẻ" hơn Meta có thể do attribution bias, không phải efficiency thực

### Paid-ads làm gì
- **Ghi nhận risk** trong report: "CPI comparison cross-platform chịu ảnh hưởng attribution model. ASA CPI có thể understated do hớt credit từ display channels"
- **Không tự build multi-touch model** — nếu cần, flag cho ua-leader hoặc leader-mkt
- **Halo effect test**: Tắt Meta 1 tuần → xem ASA install có giảm không. Nếu giảm → confirm halo effect. Test này cần approval từ Sếp (có risk)

---

## 5. Data Freshness Rules

| Platform | Reporting Delay | Khi nào data đủ tin cậy | Ghi chú |
|----------|----------------|------------------------|---------|
| Meta Ads | 1-3 ngày | ≥3 ngày sau event | Modeled conversions tiếp tục update 1-3 ngày |
| Google Ads | Near real-time (modeled) | ≥2 ngày | Conversion modeling ổn định sau 48h |
| TikTok Ads | 1-3 ngày | ≥3 ngày | SKAN delay + self-attribution lag |
| Apple Search Ads | Near real-time | ≥1 ngày | First-party, processing nhanh |

**Rule cứng**: Không dùng data <3 ngày tuổi cho quyết định kill/scale trên Meta/TikTok. Chỉ dùng data 3+ ngày.

---

## 6. Pre-Conclusion Attribution Checklist

Trước khi kết luận bất kỳ attribution claim nào (channel X hiệu quả hơn Y, creative A win hơn B):

- [ ] **Data freshness**: Data đã ≥3 ngày tuổi chưa? (Meta/TikTok)
- [ ] **Sample size**: Đủ conversions để kết luận chưa? (≥50 conversions/variant)
- [ ] **Attribution model**: Đang dùng last-click? Có halo effect risk không?
- [ ] **Platform bias**: Meta under-report iOS, TikTok overcount, ASA hớt credit — đã discount chưa?
- [ ] **Cross-check**: Số liệu platform vs app analytics có match không? Gap bao nhiêu %?
