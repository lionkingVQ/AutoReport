# Metrics Glossary — Bộ chỉ số UA Paid Ads

> Reference cho UA Paid Ads Specialist khi tra cứu định nghĩa và công thức tính các chỉ số UA.

---

## Nhóm 1: Chỉ số phân phối (Distribution)

| Chỉ số | Định nghĩa | Công thức |
|--------|-----------|-----------|
| Impression | Tổng số lần QC được hiển thị (có thể nhiều lần cho 1 người) | — |
| CPM | Chi phí để đạt 1.000 lượt hiển thị | Cost ÷ Impression × 1.000 |
| Frequency | Số lần trung bình 1 người nhìn thấy QC | Impression ÷ Reach |
| Reach | Số lượng người dùng độc nhất đã thấy QC | — |

## Nhóm 2: Chỉ số tương tác (Engagement)

| Chỉ số | Định nghĩa | Công thức |
|--------|-----------|-----------|
| Click/Tap | Số lần click vào QC | — |
| CTR/TTR | Tỷ lệ click so với hiển thị | Click ÷ Impression × 100% |
| CPC/CPT | Chi phí mỗi lượt click | Cost ÷ Click |
| Hook Rate | Mức độ engagement từ đầu (video) | 3-second video plays ÷ Impressions |
| Hold Rate | Mức độ giữ chân người xem | ThruPlays ÷ Impressions |

## Nhóm 3: Chỉ số hiệu suất (Performance)

| Chỉ số | Định nghĩa | Công thức |
|--------|-----------|-----------|
| Install | Số lượt cài đặt app | — |
| Cost/Spend | Chi phí quảng cáo | — |
| CR | Tỷ lệ chuyển đổi (Click → Install) | Install ÷ Click × 100% |
| CPI | Chi phí mỗi lượt cài đặt | Cost ÷ Install |
| CPA | Chi phí mỗi hành động (in-app event) | Cost ÷ Action |
| IPM | Installs per 1000 impressions (CTR × CR) | Install ÷ Impression × 1.000 |
| ROAS | Return on ad spend | Revenue ÷ Ad Spend |

## Công thức liên hệ cốt lõi

```
Funnel:  Impression (C1) ──CTR──→ Click (C2) ──CR──→ Install (C3)

CPI = Cost ÷ Install = Cost ÷ (Impression × CTR × CR)
    = CPM ÷ (CTR × CR × 1000)

→ Muốn giảm CPI → cải thiện ít nhất 1 trong 3: CPM, CTR, CR
```

## Lưu ý khi extract data từ screenshot

1. Liệt kê TẤT CẢ số liệu đọc được thành bảng trước khi phân tích
2. Cross-check tính nhất quán: CPI = Cost ÷ Install có khớp? CTR = Click ÷ Impression có đúng?
3. Nếu có số liệu mâu thuẫn hoặc không đọc rõ → hỏi lại user, KHÔNG giả định

## ASA-specific: CR measurement

```
CR khuyến nghị = First-time Downloads ÷ Total Impressions
```

KHÔNG dùng `Total Downloads ÷ Unique Impressions` của App Store Connect vì bao gồm reinstalls, Family Sharing, multi-device downloads → inflate CR.

## ASA-specific: Max CPT formula

```
Max CPT bid = Estimated CPI × Estimated CR
Ví dụ: Max CPT = $2.50 × 40% = $1.00
```

- Tăng Max CPT khi: keyword convert tốt, CPA dưới target, bị outbid
- Giảm Max CPT khi: keyword CTR/CR thấp, CPA vượt target

---

## Nhóm 4: Traffic Quality Proxy Metrics (owned by paid-ads)

Khi chưa có retention/LTV data từ per-funnel-specialist hoặc per-monet-specialist, dùng các proxy metric có sẵn trong ads data để đánh giá chất lượng traffic.

| Chỉ số | Định nghĩa | Công thức | Dùng khi |
|--------|-----------|-----------|----------|
| Trial Start Rate | % users bắt đầu trial sau install | Trial Starts ÷ Installs × 100% | Proxy cho user intent quality |
| Registration Rate | % users đăng ký sau install | Registrations ÷ Installs × 100% | Proxy cho engagement quality |
| Post-install CR | % users thực hiện in-app event sau install | Events ÷ Installs × 100% | Proxy tổng hợp, depends on event tracked |

**So sánh cross-channel**: Trial Start Rate từ ASA (40-50%) thường cao hơn Meta (20-30%) vì ASA = high-intent search. Đừng kết luận "Meta kém" — so sánh mỗi channel với chính nó liền kỳ.

---

## Nhóm 5: Post-Install Metrics (DEFINITIONS — phân tích chi tiết → per-funnel-specialist / per-monet-specialist)

Paid-ads cần HIỂU các metric này khi nhận từ skill khác, nhưng KHÔNG tự phân tích.

| Chỉ số | Định nghĩa | Ai phân tích |
|--------|-----------|-------------|
| D1/D7/D30 Retention | % users quay lại app sau 1/7/30 ngày kể từ install | per-funnel-specialist |
| LTV (Lifetime Value) | Tổng revenue trung bình 1 user tạo ra trong toàn bộ lifetime | per-monet-specialist |
| Payback Period | Số ngày để revenue từ 1 user = CPI acquire user đó | per-monet-specialist |
| Churn Rate | % users ngừng dùng app trong 1 khoảng thời gian | per-funnel-specialist |

**Paid-ads dùng các metric này để**: So sánh traffic quality giữa channels. Ví dụ: D7 retention từ ASA = 35%, từ Meta = 20% → ASA mang user sticky hơn dù CPI đắt hơn.

---

## Nhóm 6: Sample Size & Statistical Thresholds

| Threshold | Giá trị | Áp dụng khi |
|-----------|--------|-------------|
| Minimum installs cho CPI reliable | ≥30 installs/variant | Dưới ngưỡng → CPI biến động lớn, chưa đáng tin |
| Minimum conversions cho A/B test | ≥50 conversions/variant | Statistical significance cần đủ sample |
| Minimum spend cho creative evaluation | ≥$50 + ≥3 ngày | Creative chưa đủ data → label "Learner", không kết luận |
| Minimum days trước khi đánh giá campaign mới | ≥7 ngày (qua learning phase) | Learning phase data = algorithm đang explore, không representative |

---

## Nhóm 7: Attribution Window per Platform

| Platform | Default Click Window | Default View Window | Ghi chú |
|----------|---------------------|--------------------|---------| 
| Meta Ads | 7 ngày | 1 ngày | View-through có thể inflate. Check settings |
| Google Ads | 30 ngày | N/A (modeled) | Conversion modeling bù đắp |
| TikTok Ads | 7 ngày | 1 ngày | Self-attribution + SKAN → risk overcount |
| Apple Search Ads | 30 ngày | N/A | First-party, accurate nhất |

**Lưu ý**: Attribution window dài hơn = nhiều conversions hơn nhưng CPI trông "rẻ" hơn. So sánh cross-platform phải dùng cùng window hoặc discount accordingly.
