# Cannibalization Detection — Statistical Model

> Reference cho UA Leader khi thực hiện Mode 3 (Attribution & Cannibalization).

---

## Bài toán

Khi tăng paid ads → một phần organic installs bị "bắt" bởi paid. User lẽ ra tự tìm
thấy app (organic) nhưng thấy ad trước → click ad → install (counted as paid). Kết quả:

- **Organic installs giảm** (không thực sự mất user — chỉ bị re-attribute)
- **Paid installs tăng** (nhưng một phần là "ảo" — user đã biết app)
- **True incremental installs < Reported paid installs**
- **True CPI > Reported CPI** cho channel có cannibalization

---

## Cannibalization Risk per Channel

| Paid Channel | Risk | Lý do | Typical Ratio |
|-------------|------|-------|--------------|
| Apple Search Ads — Brand keywords | **CAO** | Bidding trên brand name = bắt user đã biết app, đang search brand | 0.3 – 0.7 |
| Apple Search Ads — Generic keywords | **TRUNG BÌNH** | Một phần overlap organic discovery, nhưng cũng reach new users | 0.1 – 0.3 |
| Google UAC — Search | **TRUNG BÌNH** | Tương tự ASA, phụ thuộc keyword mix | 0.1 – 0.3 |
| Google UAC — Display/YouTube | **THẤP** | Kênh discovery khác hẳn store search | 0 – 0.1 |
| Meta Ads (FB/IG) | **THẤP** | Awareness channel, user chưa có intent search | 0 – 0.1 |
| TikTok Ads | **THẤP** | Awareness channel, khác hoàn toàn store search | 0 – 0.05 |

"Typical Ratio" là range thường thấy — KHÔNG phải benchmark cố định. Mỗi app/market khác nhau.

---

## Methodology: Residual Analysis

### Yêu cầu data

| Data | Nguồn | Minimum | Ideal |
|------|-------|---------|-------|
| Paid spend (weekly, per channel) | Ads platform exports | 12 tuần | 26+ tuần |
| Paid installs (weekly, per channel) | Ads platform exports | 12 tuần | 26+ tuần |
| Organic installs (weekly) | App Store Connect / Google Play Console | 12 tuần | 26+ tuần |
| Total installs (weekly) | Store console | 12 tuần | 26+ tuần |
| App update dates | KB / release notes | Toàn period | |
| Competitor campaign periods | KB / monitoring | Toàn period | |
| Seasonal flags | KB / industry calendar | Toàn period | |
| Holiday calendar per market | Market-specific | Toàn period | |

**Minimum 12 tuần — dưới 12 tuần KHÔNG chạy model, chỉ output qualitative observations.**

### Bước 1: Data Preparation

Per market, per week:

| Week | Paid_spend | Paid_installs | Organic_installs | Total_installs | Events |
|------|-----------|---------------|-----------------|---------------|--------|
| W1 | | | | | |
| W2 | | | | | |
| ... | | | | | |

**Data cleaning:**
- Loại tuần có events lớn (app launch, major update, holiday season peaks) — ghi
  `[EXCLUDED: W5 — Tết holiday]`
- Kiểm tra tổng: Total_installs ≈ Paid_installs + Organic_installs (nếu lệch >5% → flag data quality)
- Nếu có data daily → aggregate to weekly (giảm noise)

### Bước 2: Xây Baseline Organic Model

Mục đích: ước lượng organic installs NẾU KHÔNG CÓ paid spend thay đổi.

**CRITICAL — Seasonal Sanity Check (BẮT BUỘC cho cả Simple và Advanced):**

Trước khi chạy model, kiểm tra: team có xu hướng tăng spend vào specific seasons không?
Nếu budget tăng vào low-season (CPI rẻ) → organic cũng giảm vì low-season → spurious
negative correlation = false cannibalization signal.

```
Seasonal sanity check:
1. Nếu có data Google Trends cho market keywords → correlate Organic_installs vs
   Google Trends. Nếu correlation > 0.5 → organic có seasonal component mạnh.
2. Nếu có data category total downloads → correlate Organic_installs vs Category_downloads.
   Nếu category cũng giảm cùng period organic giảm → seasonality, KHÔNG phải cannibalization.
3. Nếu không có data trên → kiểm tra: Paid_spend có correlate với calendar events
   (holidays, back-to-school, year-end)? Nếu có → seasonal confound likely.
   Ghi: "[Seasonal confound chưa loại trừ — Confidence tối đa: Trung bình]"
```

Chỉ khi seasonal sanity check pass (organic residual sau seasonality adjustment vẫn
correlate negative với paid spend) → mới kết luận cannibalization.

**Approach đơn giản (Simple — dùng khi 12-20 tuần data):**

```
Organic_expected(t) = 4-week rolling average of organic installs
                      × Seasonality_factor(t)
                      × Event_adjustment(t)

Seasonality_factor: 
  - Có YoY data → dùng ratio cùng tuần năm trước
  - Không có → = 1.0

Event_adjustment:
  - App update tuần trước → ×1.05 (typical small boost)
  - Competitor major campaign → ×0.95 (typical small dip)
  - Seasonal event (Tết, Golden Week, etc.) → dùng historical data
  - Không có event → = 1.0
```

**Approach nâng cao (Advanced — dùng khi ≥26 tuần data):**

```
Organic_installs(t) = β0 + β1×t + β2×Season(t) + β3×Event_flags(t) + ε(t)

Trong đó:
- β0: baseline level
- β1×t: trend (organic growth/decline tự nhiên)
- β2×Season(t): seasonal dummies (monthly hoặc quarterly)
- β3×Event_flags(t): binary flags cho known events
- ε(t): residual — PHẦN NÀY là signal của cannibalization/halo
```

### Bước 3: Tính Residual

```
Organic_residual(t) = Organic_actual(t) − Organic_expected(t)
```

Residual > 0: Organic cao hơn expected → possible halo effect
Residual < 0: Organic thấp hơn expected → possible cannibalization
Residual ≈ 0: Organic đúng như expected → no cross-effect

### Bước 4: Correlation Analysis

```
Correlation = corr(Organic_residual, Paid_spend)

Hoặc per-channel:
Correlation_ASA = corr(Organic_residual, ASA_spend)
Correlation_Meta = corr(Organic_residual, Meta_spend)
Correlation_TikTok = corr(Organic_residual, TikTok_spend)
Correlation_Google = corr(Organic_residual, Google_spend)
```

**Interpretation:**

| Correlation | Ý nghĩa | Action |
|-------------|---------|--------|
| < -0.5 (strong negative) | Mạnh: paid tăng → organic giảm | Cần restructure channel mix |
| -0.5 to -0.3 (moderate negative) | Vừa: có cannibalization nhưng chưa severe | Monitor, test giảm spend channel risk cao |
| -0.3 to +0.3 (weak/none) | Yếu/Không: channels hoạt động gần như độc lập | Healthy — tiếp tục |
| +0.3 to +0.5 (moderate positive) | Halo effect: paid tăng → organic cũng tăng | Paid đang hỗ trợ organic — value lớn hơn CPI report |
| > +0.5 (strong positive) | Strong halo | Paid đang tạo significant organic lift |

**Check lag effect:**
```
Lag 0: corr(Organic_residual(t), Paid_spend(t))        — same week
Lag 1: corr(Organic_residual(t), Paid_spend(t-1))      — 1 week delay
Lag 2: corr(Organic_residual(t), Paid_spend(t-2))      — 2 week delay
```

Display ads thường có lag 1-2 tuần. Search ads effect thường lag 0.

### Bước 5: Tính Cannibalization Ratio

Khi phát hiện significant negative correlation:

```
Cannibalization_ratio = |ΔOrganic_residual| / ΔPaid_installs

Cách tính ΔOrganic_residual:
  - Regression: Organic_residual = α + β × Paid_installs + ε
  - β = Cannibalization_ratio (khi β < 0)
  
Hoặc đơn giản hơn:
  - Chia data thành high-spend vs low-spend periods
  - Ratio = (Organic_low − Organic_high) / (Paid_high − Paid_low)
```

**Thang đo Cannibalization Ratio:**

| Ratio | Mức | Ý nghĩa | Recommended action |
|-------|-----|---------|-------------------|
| 0 – 0.1 | Minimal | Gần như không có cannibalization | Tiếp tục — healthy |
| 0.1 – 0.3 | Moderate | Cứ 10 paid installs thì 1-3 "bắt" từ organic | Monitor; review ASA brand keyword bid |
| 0.3 – 0.5 | Significant | Cứ 10 paid installs thì 3-5 "bắt" từ organic | Giảm ASA brand keyword spend; shift budget sang display |
| > 0.5 | Severe | Hơn nửa paid installs là organic bị re-attribute | Restructure toàn bộ: cut ASA brand, maximize display halo |

### Bước 6: Per-Channel Deep Dive

Chạy Bước 3-5 **riêng cho từng paid channel** để xác định:
- Channel nào cannibalize nhiều nhất
- Channel nào có halo effect
- Channel nào independent

```
| Channel | Correlation | Lag | Ratio | Risk level | Action |
|---------|------------|-----|-------|-----------|--------|
| ASA Brand | -0.45 | 0 | 0.35 | Significant | Giảm bid 30%, monitor organic recovery |
| ASA Generic | -0.20 | 0 | 0.15 | Moderate | Maintain, shift budget keyword niche |
| Google UAC | -0.10 | 0 | 0.08 | Minimal | Healthy |
| Meta | +0.35 | 1w | N/A (halo) | N/A | Scale — đang tạo halo effect |
| TikTok | +0.05 | N/A | 0.02 | Minimal | Independent — evaluate on own merits |
```

---

## Confounding Factors Checklist

**BẮT BUỘC kiểm tra TRƯỚC khi kết luận cannibalization/halo:**

| # | Confounder | Cách kiểm tra | Impact nếu không control |
|---|-----------|---------------|-------------------------|
| 1 | Seasonality | YoY comparison, seasonal dummies | Spurious correlation: holiday spending↑ cùng lúc organic↑ |
| 2 | App updates | KB release notes, store "What's New" | Update tạo organic spike → trùng timing với paid change |
| 3 | Competitor campaigns | KB, search ranking monitoring | Competitor bid aggressively → cả paid CPI↑ và organic↓ (không phải do cannibalization) |
| 4 | Rating changes | Store rating history | Rating drop → organic↓ (không liên quan paid) |
| 5 | ASO changes | KB actions log | Metadata update → organic↑ (không phải halo effect) |
| 6 | Pricing changes | KB product | Free trial → install↑ cả paid và organic |
| 7 | Press/viral mentions | Social monitoring, KB | Viral moment → organic↑ không liên quan paid |
| 8 | Store algorithm updates | Industry reports, ranking anomalies | Apple/Google thay đổi ranking algo → organic shifts |
| 9 | Budget reallocation | Ads data | Shift budget from ASA → Meta: organic↑ là do bớt cannibalization, không phải Meta halo |
| 10 | Attribution window changes | MMP settings | Thay đổi attribution window → shift paid↔organic counts |

**Scoring confounders:**
- 0 confounders found: Confidence += Cao
- 1-2 minor confounders: Confidence = Trung bình (tối đa)
- 3+ confounders hoặc 1 major: Confidence = Thấp
- Major confounder = same period AND plausible alternative explanation

---

## Output Format

```
[CANNIBALIZATION ANALYSIS — Market: X | Period: Y]
Data range: [week start — week end]
Data points: N tuần (excluded: M tuần vì [lý do])
Data quality: [Tốt ≥26 tuần stable / Trung bình 12-25 tuần / Thấp <12 tuần]

Baseline model: [Simple rolling avg / Advanced regression]
  - Model fit: [R² nếu regression, hoặc "qualitative" nếu simple]

Overall findings:
  Paid spend change: [+/−Z% period-over-period]
  Organic response: [+/−W% vs expected]
  Net correlation: [value, interpretation]

Per-channel breakdown:
| Channel | Correlation | Lag | Ratio | Level | Action |
|---------|------------|-----|-------|-------|--------|

Cannibalization ratio (overall): X.XX [Minimal/Moderate/Significant/Severe]
Confidence: Cao/Trung bình/Thấp
Calibration: [hit rate X/N nếu multi-period analysis]

Confounders checked: [numbered list from checklist above]
Confounders found: [list any found + how controlled]
Confounders NOT checkable: [list + why]

True incremental paid installs: ~N/tuần (vs reported ~M/tuần)
True CPI: $X (vs Reported CPI: $Y)
Wasted spend estimate: ~$Z/tuần (spend on installs would have been organic)

Recommendations:
1. [Specific action cho channel có cannibalization cao]
2. [Budget reallocation suggestion]
3. [Test proposal — verify by reducing suspected channel]

Caveats:
- [List relevant limitations from Limitations section]
```

---

## Actionable Responses to Cannibalization Levels

### Minimal (0 – 0.1): Tiếp tục

- Channels hoạt động healthy
- Review lại mỗi quý để detect drift

### Moderate (0.1 – 0.3): Optimize

- **ASA Brand keywords:** Giảm bid 20-30%, monitor organic recovery 2-4 tuần
- **Generic keywords:** Review overlap với organic top rankings — nếu already rank #1-3 organic → giảm bid
- **Budget shift:** Move savings sang display channels (halo potential)
- **Test:** A/B geographic — giảm ASA ở 1 market, keep ở market khác, compare organic

### Significant (0.3 – 0.5): Restructure

- **ASA Brand keywords:** Giảm bid 50% hoặc pause, strict monitor
- **Keyword audit:** Phân loại mỗi keyword: incremental vs cannibalized
- **Budget reallocation:** Shift significant budget từ search → display
- **CPP strategy:** Nếu dùng CPP → review CPP keywords vs organic rankings
- **Test protocol:** Controlled geographic shutdown (2 tuần) — measure organic recovery

### Severe (> 0.5): Major restructure

- **Immediate:** Pause ASA brand keywords, measure organic recovery
- **Strategic:** Re-evaluate entire paid search strategy
- **Shift to display:** Meta/TikTok cho awareness, let organic handle high-intent search
- **Report to leadership:** Cost waste significant — cần strategic decision
- **Escalate to Sếp:** Với data analysis và recommendation, cần approval

---

## CRITICAL: Organic Dependency on Paid (Reverse Cannibalization)

> **ĐÂY LÀ BẪY NGUY HIỂM NHẤT.** Khi phát hiện cannibalization → phản xạ tự nhiên
> là giảm paid → kỳ vọng organic sẽ recover. Nhưng có trường hợp NGƯỢC LẠI:
> giảm paid → organic CŨNG GIẢM → tổng installs sụt nghiêm trọng.

### Tại sao organic có thể phụ thuộc vào paid?

| Mechanism | Giải thích |
|-----------|-----------|
| **Engagement signals** | Paid mang vào installs + ratings + reviews → store algorithm dùng signals này để rank organic. Mất paid → signals giảm → organic ranking tụt. |
| **Review velocity** | Paid users viết reviews → rating velocity cao → store ưu tiên trong rankings. Giảm paid → review velocity giảm → organic visibility giảm. |
| **Download velocity** | Store algorithm ưu tiên apps đang trending (nhiều installs gần đây). Paid đóng góp vào trending signal. |
| **Branded awareness** | Display ads (Meta/TikTok) tạo awareness → user search brand name → counted as organic. Giảm display → ít awareness → branded search giảm. |
| **Category ranking** | Tổng installs (paid + organic) ảnh hưởng category ranking. Giảm paid → tổng giảm → category rank giảm → organic impressions giảm. |

### Cách phát hiện Organic Dependency (trước khi recommend giảm paid)

**BẮT BUỘC chạy Safety Check này trước MỌI recommendation giảm paid spend:**

```
[ORGANIC DEPENDENCY SAFETY CHECK]

Bước 1: Kiểm tra lịch sử trên data — PER CHANNEL (không chỉ ME tổng)
  - Scan data paid spend PER CHANNEL (ASA, Meta, Google, TikTok) theo tuần/tháng
  - Tìm các period MỖI CHANNEL giảm đáng kể (>15%) trong khi channels khác stable
    → Isolate channel-specific organic response
  - Nếu không có per-channel data → dùng ME Ads tổng, nhưng ghi caveat:
    "[Chỉ có ME tổng — dependency per-channel chưa xác định]"
  - Tại mỗi period channel X giảm: User Organic phản ứng thế nào?
    → Organic tăng (recover) → signal cannibalization từ channel X
    → Organic flat → channel X independent với organic
    → Organic cũng giảm → organic phụ thuộc channel X
  - Cross-check với KB actions nếu cần context (tại sao channel giảm thời điểm đó)
  - Ghi rõ: "[Channel] giảm X% vào [period] → Organic phản ứng [Y%]" cho MỌI period
  
  QUAN TRỌNG: Dependency mechanism khác nhau per channel:
  - Display (Meta/TikTok) giảm → branded search giảm (awareness dependency)
  - Search (ASA) giảm → download velocity giảm → category ranking giảm (signal dependency)
  - Nhìn ME tổng sẽ miss channel-specific dependency nếu 1 channel giảm nhưng channel khác bù
  
Bước 2: Kiểm tra current organic health
  - Organic ranking cho top keywords: stable hay đang dựa vào download velocity?
  - Review velocity: bao nhiêu reviews/tuần? Paid users chiếm bao nhiêu %?
  - Category ranking: đang ở vị trí nào? Biên độ với app dưới bao nhiêu?
  
Bước 3: Estimate dependency ratio
  - Từ historical data ở Bước 1: tính tỷ lệ organic response / paid change
  - Nếu có ≥3 period giảm paid → tính average organic response → reliable estimate
  - Nếu chưa từng giảm paid → ghi [UNKNOWN DEPENDENCY — chưa có historical evidence]

Bước 4: Recommend test TRƯỚC KHI cut (nếu chưa có historical evidence)
  - KHÔNG recommend cut paid ngay lập tức
  - Recommend: giảm paid 20% ở 1 market trong 2-3 tuần → đo organic response
  - Nếu organic stable → tiếp tục giảm
  - Nếu organic giảm theo → DỪNG, paid đang support organic
```

### Dependency Classification

| Organic response khi paid giảm ≥15% | Classification | Action |
|--------------------------------------|---------------|--------|
| Organic tăng (recovery) | **True Cannibalization** | Tiếp tục giảm paid, organic sẽ recover |
| Organic flat (no change) | **Independence** | Paid không ảnh hưởng organic — giảm paid an toàn |
| Organic giảm < 10% | **Mild Dependency** | Giảm paid thêm nhưng monitor chặt |
| Organic giảm 10-20% | **Significant Dependency** | DỪNG giảm. Paid đang support organic ranking. Restructure thay vì cut. |
| Organic giảm > 20% | **Critical Dependency** | KHÔNG giảm paid thêm. Cần build organic strength trước (ASO optimization, review strategy) rồi mới giảm paid. |

### Response Strategy khi Dependency Detected

Khi organic phụ thuộc paid → KHÔNG thể đơn giản giảm paid. Thay vào đó:

1. **Strengthen organic independently TRƯỚC:**
   - ASO optimization → tăng organic conversion rate
   - Review response strategy → tăng rating organically
   - Keyword diversification → giảm phụ thuộc vào download velocity signal

2. **Gradual transition (3-6 tháng):**
   - Tháng 1-2: ASO optimization, build organic signals
   - Tháng 3-4: Giảm paid 10-15%, monitor organic
   - Tháng 5-6: Nếu organic holds → giảm thêm
   - Mỗi bước: đo organic response trước khi tiếp

3. **Channel-specific approach:**
   - Display ads dependency (Meta/TikTok → branded search): Build brand through social/content
   - Search ads dependency (ASA → category ranking): Focus ASO keyword optimization
   - Review velocity dependency: Implement in-app review prompts, build organic review flow

### Format output khi phát hiện dependency

```
[ORGANIC DEPENDENCY DETECTED — Market: X]
Historical evidence: ME Ads giảm [X%] vào [period] → Organic [+/-Y%] (N data points)
Dependency classification: [True Cannibalization / Independence / Mild / Significant / Critical]
Mechanism likely: [engagement signals / review velocity / branded awareness / category ranking]
Recommendation: [action based on classification]
SAFETY: [CAN proceed to cut paid / CANNOT cut — must strengthen organic first]
```

### Interaction with Cannibalization Ratio

Cannibalization ratio và organic dependency có thể **cùng tồn tại**:
- Ratio 0.3 (significant cannibalization) NHƯNG organic cũng depends on paid signals
- Nghĩa là: paid vừa cannibalize VÀ support organic cùng lúc
- Net effect cần đo bằng test, không suy luận

**Quy tắc:** Khi phát hiện cannibalization significant/severe → LUÔN chạy Organic
Dependency Safety Check trước khi recommend giảm paid. Không bao giờ recommend cut
paid mà không kiểm tra dependency.

---

## Special Case: Returning Users

Returning User (user xóa app rồi tải lại) có thể inflate cả paid và organic numbers.
Nếu có data tách New vs Returning:

- Chạy cannibalization analysis trên **New users only**
- Returning users nên analyze riêng (re-engagement, không phải acquisition)
- Nếu không tách được → ghi caveat: "Analysis includes returning users — cannibalization
  ratio có thể bị inflate nếu returning users skewed toward paid/organic"

---

## Re-validation Protocol

Cannibalization patterns **không cố định** — thay đổi theo:
- Market maturity (new market → ít cannibalization; mature market → nhiều hơn)
- Competitive intensity
- Brand awareness level
- Channel mix changes

**Re-validate MỖI QUÝ:** Chạy lại full analysis, so sánh ratio vs quý trước.
Ghi trend vào KB: `knowledge-base/insights/cannibalization-trends-[market].md`
