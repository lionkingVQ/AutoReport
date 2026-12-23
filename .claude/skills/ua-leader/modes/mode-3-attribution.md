# UA Leader — Mode 3: Attribution & Cannibalization

> Reference cho UA Leader khi chạy Mode 3 — phân tích halo effect, cannibalization, competitor bid war.
> Đây là phân tích ĐỘC QUYỀN của UA Leader (không skill nào khác làm được). Methodology nặng → khi multi-market, dispatch parallel qua `ua-attribution-fanout.js`.

---

**Mục đích:** Trả lời câu hỏi khó nhất trong UA: *"Khi paid tăng, organic phản ứng thế nào?"*

Đọc `references/attribution-model.md` và `references/cannibalization-detection.md` cho
methodology chi tiết. Dưới đây là overview.

> **Tiền điều kiện:** Bước 0 + Bước 0.5 (Input Readiness Gate — contract `attribution-fanout`)
> đã hoàn thành. Period cần ≥12 tuần data ổn định.

## Dispatch parallel per-market (khi phân tích >1 market) **[PARALLEL — workflow]**

Mỗi market là một phân tích attribution/cannibalization độc lập → chạy song song:

```
Workflow({
  scriptPath: '.claude/workflows/ua-attribution-fanout.js',
  args: { markets: [...], period, platform, data_paths, kb_context }
})
```

Workflow chạy `parallel(markets.map(...))`, mỗi agent đọc `attribution-model.md` +
`cannibalization-detection.md`, trả về `ATTR_CANNIB_SCHEMA` per market. Parallel-of-1
(1 market) vẫn hợp lệ. Sau khi nhận → UA Leader synthesize portfolio view + escalate
**[SYNTHESIS — main loop]**.

> Methodology dưới đây là nội dung mỗi per-market agent thực thi (và cũng là quy trình UA
> Leader tự chạy nếu không qua workflow).

## 3A. Attribution Framework — Paid → Organic Halo Effect

**Bài toán:** Display ads (Meta, TikTok) tạo awareness → user không click ad → sau đó
tự search trên store → install. Install này attribute là organic, nhưng thực chất bị
ảnh hưởng bởi paid.

**Methodology — Incremental Lift Analysis:**

```
Bước 1: Xác định analysis windows
  - Pre-period: ≥4 tuần paid spend ổn định (baseline)
  - Change period: paid spend thay đổi đáng kể (>20%)
  - Post-period: 2-4 tuần sau khi spend stabilize

Bước 2: Đo organic behavior mỗi period
  Per market (ĐỘC LẬP — không mix market):
  - Organic installs (daily)
  - Store page views from search (daily)
  - Branded search volume (nếu có từ ASA/keyword tools)
  - Store conversion rate

Bước 3: Tính expected organic (counterfactual)
  Expected organic = Pre-period daily avg × seasonality factor
  Organic Lift = Actual organic − Expected organic

Bước 4: Correlate với paid spend changes
  Paid spend +30% VÀ organic +10% above expected → halo effect signal
  Paid spend +30% VÀ organic −15% below expected → cannibalization signal
  Paid spend +30% VÀ organic flat → independence (no cross-effect)

Bước 5: Ước lượng attribution
  Halo-attributed installs = Organic Lift × Confidence Factor
  True CPI = ME Ads Install / (User Ads + Halo-attributed installs)
  True CPI LUÔN ≤ Reported CPI khi halo effect tồn tại
```

**Store CR Lift from Display Ads:**

```
Hypothesis: Display ads (Meta/TikTok) tạo familiarity → user thấy app trên store →
nhận ra → CR cao hơn

Test: So sánh store CR trong periods high vs low display ad spend
  - High spend weeks: store CR = X%
  - Low spend weeks: store CR = Y%
  - Lift = (X − Y) / Y
  - Control for: ASO changes, rating changes, seasonal effects, competitor activity
```

## 3B. Cannibalization Detection

> **SAFETY RULE:** Khi phát hiện cannibalization → KHÔNG recommend giảm paid ngay.
> Phải chạy **Organic Dependency Safety Check** trước (xem `references/cannibalization-detection.md`
> section "Organic Dependency on Paid"). Organic có thể PHỤ THUỘC vào paid signals —
> giảm paid có thể khiến organic cũng sụt. Scan historical data: tìm mọi period ME Ads
> từng giảm → kiểm tra User Organic phản ứng thế nào.

**Bài toán:** Paid tăng → organic giảm, vì paid ads "bắt" users mà lẽ ra đã tìm thấy
app tự nhiên.

**Methodology:**

```
Bước 1: Thu thập historical data
  Per market, per week (MINIMUM 12 tuần, ideal 26+ tuần):
  - Paid spend
  - Paid installs
  - Organic installs
  - Total installs
  - External factors: app update dates, competitor campaigns, seasonal flags

Bước 2: Xây baseline organic model
  Organic_expected(t) = f(seasonality, trend, app_updates, competitor_activity)
  Simple: 4-week rolling average, adjusted for known events
  Advanced: regression model với time, season dummies, event flags

Bước 3: Residual analysis
  Organic_residual(t) = Organic_actual(t) − Organic_expected(t)

  Residual correlates NEGATIVELY với Paid_spend → cannibalization signal
  Residual correlates POSITIVELY với Paid_spend → halo effect signal
  Không correlation → channels independent

Bước 4: Tính Cannibalization Ratio
  Khi negative correlation có ý nghĩa:
  Cannibalization_ratio = |ΔOrganic_residual| / ΔPaid_installs

  Thang đo:
  0 – 0.1:  Minimal (lành mạnh)
  0.1 – 0.3: Moderate (theo dõi)
  0.3 – 0.5: Significant (cần action)
  > 0.5:    Severe (cần restructure UA strategy)

Bước 5: Phân tích per-channel
  Chạy riêng cho từng paid channel:
```

**Cannibalization Risk per Channel:**

| Paid Channel | Risk Level | Lý do |
|-------------|------------|-------|
| Apple Search Ads — Brand keywords | **CAO** | Bidding trên brand name = bắt user đã biết app |
| Apple Search Ads — Generic keywords | **TRUNG BÌNH** | Một phần overlap organic discovery |
| Google UAC — Search | **TRUNG BÌNH** | Tương tự ASA |
| Google UAC — Display/YouTube | **THẤP** | Kênh discovery khác hẳn store search |
| Meta Ads | **THẤP** | Awareness channel, khác hoàn toàn store search |
| TikTok Ads | **THẤP** | Awareness channel |

## 3C. Competitor Bid War Diagnosis

**Bài toán:** CPI tăng đáng kể → nguyên nhân có thể internal (creative fatigue, audience
saturation, bidding strategy) HOẶC external (competitor mới đổ tiền, competitor bid
aggressively). Response hoàn toàn khác nhau.

**Tại sao quan trọng:** Nếu CPI tăng do competitor → fix creative hay đổi audience KHÔNG
giải quyết được. Cần quyết định: fight (tăng bid), retreat (giảm bid, chấp nhận mất
share), hay pivot (chuyển sang keywords/audiences competitor chưa target).

**Diagnosis framework — phân biệt Internal vs External:**

```
CPI tăng >15% MoM → Chạy diagnosis:

Bước 1: Check CPM (cost per 1000 impressions)
  CPM tăng → External signal (auction competition tăng)
  CPM stable → Internal signal (creative/targeting problem)

Bước 2: Check Impression Share (nếu có — ASA/Google)
  Impression share giảm + CPM tăng → Competitor đang bid aggressive
  Impression share stable + CPM tăng → General market competition tăng
  Impression share stable + CPM stable + CPI tăng → Internal: CTR hoặc CR giảm

Bước 3: Cross-check organic rankings (từ ASO Specialist)
  Organic ranking giảm cùng keywords → Competitor có thể chạy cả paid + ASO
  Organic ranking stable → Competitor chỉ aggressive trên paid

Bước 4: Competitor scan
  - ASA: Search cho top keywords → competitor mới xuất hiện?
  - Meta/TikTok: Ad Library → competitor có creatives mới?
  - Store: Competitor update listing, launch CPP?
  - Route ua-aso-specialist (Mode A) check nếu cần
```

**Diagnosis matrix:**

| CPM | Impression Share | Organic Ranking | Diagnosis | Response |
|-----|-----------------|-----------------|-----------|----------|
| ↑ | ↓ | ↓ | **Full competitor attack** (paid + organic) | Defend both: tăng bid selective + strengthen ASO |
| ↑ | ↓ | → | **Paid-only competitor** | Fight (tăng bid) hoặc retreat (shift keywords) |
| ↑ | → | → | **Market-wide competition tăng** | Không phải target attack — adjust bidding strategy |
| → | → | → + CPI↑ | **Internal problem** | Fix creative/targeting/funnel — KHÔNG phải competitor |
| → | → | ↓ + CPI↑ | **Organic competitor attack** — competitor tập trung ASO/ratings, không chạy paid. Organic↓ → mất organic cushion → CPI tổng tăng | Route ASO Specialist + flag "CPI tăng do mất organic cushion, không phải paid inefficiency" |
| → | → | ↓ + CPI→ | **Organic competitor** (ASO only, chưa ảnh hưởng paid) | Route ASO Specialist — paid chưa bị impact |

**Response strategies khi confirm Competitor Bid War:**

| Strategy | Khi nào dùng | Action |
|----------|-------------|--------|
| **Fight** | Keyword chiến lược (brand, high-intent), CPI vẫn profitable | Tăng bid 20-30%, tăng creative refresh rate, monitor weekly |
| **Retreat** | CPI vượt profitability threshold, keyword không critical | Giảm bid, shift budget sang keywords competitor chưa target |
| **Pivot** | Competitor dominate broad keywords | Tìm long-tail keywords, niche audiences, khác biệt hóa creative angle |
| **Defend + Diversify** | Full attack (paid + organic) | Tăng bid defensive + ASO strengthen + shift budget sang display channels |
| **Escalate** | Competitor budget vượt xa khả năng match | Report Sếp: cần strategic decision (chấp nhận mất share hay tăng budget) |

**Format output:**

```
[COMPETITOR BID WAR DIAGNOSIS — Market: X | Period: Y]
CPI change: +Z% MoM
CPM change: [+/- W%]
Impression share: [change]
Organic ranking: [change]
Diagnosis: [Internal / Paid competitor / Full competitor attack / Market-wide]
Competitor identified: [tên nếu biết, hoặc "unknown — cần scan"]
Evidence: [data points cụ thể]
Recommended strategy: [Fight / Retreat / Pivot / Defend+Diversify / Escalate]
Estimated budget impact: [nếu fight — cần thêm bao nhiêu budget]
Alternative: [nếu không fight — shift budget đi đâu]
```

## Cảnh báo bắt buộc (ghi trong MỌI output Mode 3)

- **Correlation ≠ causation.** Luôn liệt kê confounding factors.
- **Market nhỏ (ID, US)** có thể không đủ data cho phân tích đáng tin cậy.
- **Seasonal effects** có thể tạo spurious correlations.
- **Minimum 12 tuần data ổn định** trước khi kết luận.
- Mỗi kết luận ghi rõ: `[CONFIRMED — đủ data]` hoặc `[HYPOTHESIS — cần thêm data]`.

**Format output cannibalization:**

```
[CANNIBALIZATION ANALYSIS — Market: X | Period: Y]
Data points: N tuần
Paid spend change: +/− Z%
Organic response: +/− W%
Cannibalization ratio: X.XX [Minimal/Moderate/Significant/Severe]
Confidence: Cao/Trung bình/Thấp (calibration giống leader-mkt)
Confounding factors checked: [danh sách]
Recommendation: [action cụ thể]
```
