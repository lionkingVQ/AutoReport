# Signal Taxonomy — Phân loại tín hiệu chiến lược

> Reference cho Strategic Consultant khi thu thập và phân loại signals ở Bước 1 (Signal Pool).

---

## Cách dùng file này

Khi bắt đầu bất kỳ mode nào, scan signals theo taxonomy bên dưới. KHÔNG cần scan hết tất cả — chỉ scan categories liên quan đến scope (market cụ thể, vấn đề cụ thể). Mỗi signal phải ghi dưới dạng **fact + số**, không interpret.

---

## 1. Market Signals — Tín hiệu thị trường

### 1.1 Volume & Share

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Download share thay đổi ≥3% QoQ | Market Metrics (Sensor Tower) | So sánh share Q hiện tại vs Q trước |
| Rank thay đổi (lên/xuống ≥2 bậc) | Market Metrics | So rank trong category |
| Tổng market volume thay đổi ≥15% YoY | Market Metrics | Sum downloads toàn category |
| New entrant vào top 10 | Market Metrics | Scan top 10 per market per quarter |

### 1.2 Revenue & Monetization

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Revenue trend thay đổi direction | Business Metrics | Revenue MoM đổi chiều (từ tăng → giảm hoặc ngược lại) |
| ARPU thay đổi ≥10% QoQ | Business Metrics | ARPU = Revenue / Active Users |
| CR thay đổi ≥15% MoM | Business Metrics | CR = Paid Users / Active Users |
| Revenue mix shift (IAP vs Admob vs Transfer) | Business Metrics | Tỷ trọng từng source thay đổi ≥5% |

### 1.3 Competitive Dynamics

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Đối thủ launch feature mới | Researcher output, app store monitoring | App update notes, press release |
| Đối thủ thay đổi pricing | App store, Researcher output | Price point changes |
| Đối thủ thay đổi ASO messaging | ASO audit | Title/subtitle/description changes |
| Đối thủ tăng ad spend (nhiều ads hơn) | Ad library, paid ads specialist | Thấy nhiều creative hơn trên feed |
| Đối thủ mới enter market | Market Metrics | New app in top 20 chưa có quý trước |

---

## 2. Channel Signals — Tín hiệu từng kênh

### 2.1 Paid Ads

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| CPI tăng ≥20% MoM cùng channel | Paid Ads data | CPI trend per channel per market |
| ROAS giảm dưới breakeven | Paid Ads + Business Metrics | ROAS < 1.0 sustained 2+ tuần |
| Volume ceiling (tăng budget nhưng installs không tăng proportionally) | Paid Ads data | Marginal CPI tăng ≥30% |
| New channel opportunity (CPI thấp hơn ≥30% existing channels) | Paid Ads data | Cross-channel CPI comparison |
| Creative fatigue (CTR giảm ≥20% cùng creative) | Paid Ads data | CTR trend per creative |

### 2.2 ASO

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Organic impression thay đổi ≥15% MoM | ASC / Play Console | Impression trend per source |
| Impression-to-Install CR thay đổi ≥10% | ASC / Play Console | CR trend |
| Keyword ranking thay đổi (top keyword drop ≥3 positions) | Keyword ranking data | Rank tracking |
| Browse/Explore traffic thay đổi ≥20% | ASC / Play Console | Traffic by source |

### 2.3 Social Media

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Engagement rate thay đổi ≥20% MoM | Social audit data | ER trend per platform |
| Follower growth stall (<1% MoM) | Social data | Follower count trend |
| Content pillar performance shift | Social specialist output | Pillar-level ER/reach changes |
| UTM-tracked installs từ social thay đổi ≥25% | UTM data | Social → install attribution |

### 2.4 In-app & Monetization

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Paywall CR thay đổi ≥10% MoM | Business Metrics | CR trend |
| Push notification opt-out rate tăng | GA4 / Firebase | Opt-out trend |
| Retention D7/D30 thay đổi ≥10% | GA4 | Retention trend |
| Trial-to-paid CR thay đổi | Business Metrics | Trial conversion trend |

---

## 3. External Signals — Tín hiệu bên ngoài

### 3.1 Market Environment

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Seasonal event sắp đến | KB insights (lịch sự kiện per market) | Calendar check |
| JLPT registration/exam period | KB insights | Fixed schedule: July, December |
| School year start/end per market | KB insights | Varies by market |
| Economic change affecting willingness to pay | Web search, news | GDP, exchange rate, consumer confidence |

### 3.2 Platform & Regulatory

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| App Store/Play Store policy change | Developer newsletters | Policy update announcements |
| Ad platform algorithm change | Ad platform blogs | Algorithm update announcements |
| Privacy regulation change | News, industry reports | GDPR-like regulations |
| Payment method availability change | Local market research | New payment options per market |

### 3.3 Cultural & Behavioral

| Signal | Nguồn data | Cách detect |
|--------|-----------|-------------|
| Language learning trend shift (anime boom, business need, travel) | Web search, social listening | Search volume trends, social mentions |
| Competitor user sentiment change | App reviews, social | Review sentiment trend |
| User expectation shift (AI features, personalization) | Industry reports, competitor launches | Feature expectation benchmarks |

---

## Signal Priority Framework

Không phải signal nào cũng quan trọng. Prioritize theo:

### Priority 1 — Act now (tuần này)
- Revenue hoặc ROAS giảm dưới threshold
- Technical issue ảnh hưởng conversion
- Đối thủ aggressive move đang chiếm share nhanh

### Priority 2 — Plan (tháng này)
- Share trend thay đổi 2+ quý
- Channel efficiency shift
- Seasonal opportunity window sắp mở

### Priority 3 — Monitor (theo dõi, chưa action)
- New entrant chưa rõ trajectory
- External trend chưa ảnh hưởng trực tiếp
- Small shifts chưa sustained đủ lâu

**Quy tắc:** Priority KHÔNG quyết định action. Priority quyết định **urgency of analysis**. Mọi action vẫn phải qua evidence chain.

---

## Signal vs Noise — Cách phân biệt

| Criteria | Signal | Noise |
|----------|--------|-------|
| Duration | Sustained ≥2 periods | 1 period, revert sau đó |
| Magnitude | Vượt threshold (xem bảng trên) | Trong biên dao động bình thường |
| Explanation | Không có obvious explanation (seasonal, event) | Giải thích được bằng known factor |
| Cross-confirmation | Xuất hiện ở ≥2 data sources | Chỉ 1 source, sources khác không confirm |

**Khi nghi ngờ signal hay noise:** Ghi nhận, đặt vào monitoring, KHÔNG action. Signal thật sẽ persist và strengthen. Noise sẽ tự biến mất.

---

## Signal Collection Protocol

### Khi bắt đầu Mode A (Strategic Assessment) hoặc Mode C (Multi-channel Plan):

1. **Đọc KB trước:** `knowledge-base/insights/`, `knowledge-base/strategy/`, `knowledge-base/actions/` — nắm context đang có
2. **Đọc recent reports:** Scan `Reports/` cho market/period liên quan — signals đã được phát hiện bởi specialists
3. **Check data registry:** `Raw Data/` — data nào available cho period cần phân tích
4. **External scan:** Seasonal calendar, competitor moves, market trends (web search nếu cần)
5. **Compile Signal Pool:** Ghi tất cả signals vào bảng, format: fact + số + nguồn + priority

### Output format — Signal Pool Table

```markdown
| # | Signal | Category | Số liệu | Nguồn | Period | Priority |
|---|--------|----------|---------|-------|--------|----------|
| S1 | JP share giảm | Market/Volume | 22% → 19.3% | Sensor Tower | Q3→Q4/2025 | P2 |
| S2 | TikTok CPI JP giảm | Channel/Paid | $1.2 → $0.8 | Paid Ads data | T2→T3/2026 | P2 |
| S3 | JLPT July approaching | External/Seasonal | N/A | Calendar | July 2026 | P2 |
| ... | ... | ... | ... | ... | ... | ... |
```
