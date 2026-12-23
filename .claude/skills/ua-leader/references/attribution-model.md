# Attribution Model — Paid-to-Organic Attribution Methodology

> Reference cho UA Leader khi thực hiện Mode 3 (Attribution & Cannibalization).

---

## Bài toán

Display ads (Meta, TikTok, Google Display) tạo awareness nhưng không phải lúc nào user
cũng click ad → install. Nhiều user thấy ad → nhớ app → sau đó tự search trên store →
install. Install này được attribute là **organic**, nhưng thực chất bị **ảnh hưởng** bởi paid.

Kết quả: **Reported CPI cao hơn True CPI** — vì paid đang tạo ra installs không được
credit đúng.

Ngược lại, search ads (ASA, Google Search) có thể **cannibalize** organic — bắt user
đã biết app, lẽ ra tự tìm thấy → attribute thành paid. Kết quả: **Reported CPI thấp
hơn True CPI** cho search channel.

---

## Methodology 1: Incremental Lift Analysis

### Khi nào dùng

- Khi paid spend thay đổi đáng kể (>20%) trong một period
- Hoặc khi cần ước lượng halo effect của display ads lên organic

### Yêu cầu data

| Data | Nguồn | Minimum |
|------|-------|---------|
| Paid spend (daily, per channel) | Ads platform exports | ≥12 tuần |
| Paid installs (daily, per channel) | Ads platform exports | ≥12 tuần |
| Organic installs (daily) | App Store Connect / Google Play Console | ≥12 tuần |
| Store page views from search (daily) | App Store Connect / Google Play Console | Nếu có |
| Branded search volume | ASA Search Popularity / keyword tools | Nếu có |
| Store conversion rate (daily) | App Store Connect / Google Play Console | ≥12 tuần |
| Known events | KB — app updates, pricing changes, competitor campaigns, holidays | Toàn period |

### Các bước

#### Bước 1: Xác định Analysis Windows

```
Pre-period:  ≥4 tuần paid spend ỔN ĐỊNH (biến động < ±10% tuần/tuần)
             → Đây là baseline organic behavior
             
Change period: Tuần paid spend thay đổi ĐỦ LỚN (> ±20% vs pre-period avg)
               → Đây là "treatment"
               
Post-period: 2-4 tuần sau khi spend STABILIZE lại
             → Đây là "sustained effect" (nếu có)
```

**Lưu ý chọn windows:**
- Loại bỏ tuần có known events lớn (holidays, app updates, competitor launches)
- Pre-period không chứa change events khác
- Nếu không tìm được pre-period đủ stable → ghi `[DATA QUALITY: Pre-period không đủ stable, kết quả có uncertainty cao]`

#### Bước 2: Đo Organic Behavior mỗi Period

Per market (KHÔNG MIX MARKET — mỗi market phân tích riêng):

| Metric | Pre-period avg/day | Change period avg/day | Post-period avg/day |
|--------|--------------------|-----------------------|--------------------|
| Organic installs | | | |
| Store page views (search) | | | |
| Branded search volume | | | |
| Store CR | | | |

#### Bước 3: Tính Expected Organic (Counterfactual)

```
Expected_organic(t) = Pre-period daily avg × Seasonality_factor(t)

Seasonality_factor: 
  - Nếu có data YoY: dùng same period last year as reference
  - Nếu không có YoY: dùng 4-week rolling avg trend
  - Nếu < 12 tuần data: Seasonality_factor = 1.0 (no adjustment),
    ghi "[Không đủ data cho seasonality adjustment]"
```

#### Bước 4: Tính Organic Lift

```
Organic_lift(t) = Actual_organic(t) − Expected_organic(t)

Organic_lift_% = Organic_lift / Expected_organic × 100
```

#### Bước 5: Correlate với Paid Spend Changes

| Scenario | Paid Δ | Organic Δ vs Expected | Interpretation |
|----------|--------|----------------------|---------------|
| Halo Effect | +30% spend | +10% organic above expected | Paid tạo awareness → organic tăng |
| Cannibalization | +30% spend | -15% organic below expected | Paid bắt organic users |
| Independence | +30% spend | ±5% (within noise) | Channels hoạt động độc lập |
| Halo + Partial Cannibalization | +30% spend | +5% organic net | Halo > Cannibalization, net positive |

**Multiple regression (nếu đủ data ≥26 tuần):**

```
Organic_installs(t) = β0 + β1×Paid_spend(t) + β2×Paid_spend(t-1) 
                    + β3×Season(t) + β4×Events(t) + ε

β1 > 0: Same-week halo effect
β2 > 0: Lagged halo effect (awareness takes time)
β1 < 0: Same-week cannibalization
```

Lag effect quan trọng: display ads có thể mất 1-2 tuần mới ảnh hưởng organic. Kiểm tra
cả lag 0, lag 1, lag 2 tuần.

#### Bước 6: Ước lượng Attribution

```
Halo-attributed installs = Organic_lift × Confidence_factor

Confidence_factor:
  - 1.0 nếu no confounding events AND pre-period stable AND ≥4 tuần observation
  - 0.7 nếu 1 minor confounding event OR pre-period chỉ vừa stable
  - 0.5 nếu multiple confounders OR < 3 tuần observation
  - 0.3 nếu data quality thấp — output là HYPOTHESIS, không phải conclusion
```

#### Bước 7: Tính True CPI

```
Reported CPI = ME Ads Install / User Ads
True CPI = ME Ads Install / (User Ads + Halo-attributed installs)

True CPI Savings = Reported CPI − True CPI
→ Đây là "giá trị ẩn" mà paid đang tạo ra nhưng không được credit
```

---

## Methodology 2: Store CR Lift from Display Ads

### Khi nào dùng

- Khi muốn đo impact cụ thể: display ads có làm tăng store conversion rate không?
- Bổ sung cho Methodology 1 — hiểu MECHANISM (không chỉ hiểu effect)

### Yêu cầu data

- Store CR (daily) — tách by traffic source nếu có
- Display ad spend (daily) — Meta + TikTok + Google Display
- Search ad spend (daily) — ASA + Google Search (control variable)
- Known events ảnh hưởng store CR: ASO changes, rating changes, seasonal, competitor

### Các bước

#### Bước 1: Phân loại tuần theo Display Spend Level

```
High-spend weeks: Display spend > median + 1 SD
Low-spend weeks: Display spend < median - 0.5 SD
Medium-spend weeks: Còn lại
```

#### Bước 2: So sánh Store CR

```
CR_high = Average store CR trong high-spend weeks
CR_low = Average store CR trong low-spend weeks
CR_lift = (CR_high − CR_low) / CR_low × 100
```

#### Bước 3: Control for Confounders

Checklist PHẢI kiểm tra trước khi kết luận:

| Confounder | Cách kiểm tra | Nếu tìm thấy |
|-----------|---------------|--------------|
| ASO changes | Kiểm tra KB actions — metadata/screenshot thay đổi trong period? | Loại tuần có ASO changes |
| Rating changes | Rating thay đổi > 0.1 stars? | Loại tuần hoặc adjust |
| Seasonal effects | Same period last year có pattern tương tự? | Seasonality adjust |
| Search ad spend correlation | High display spend cùng lúc high search spend? | Partial correlation analysis |
| Competitor activity | Competitor campaigns cùng thời điểm? | Ghi caveat |
| App update | New version release? | Loại 1 tuần sau update |

#### Bước 4: Kết luận

```
[STORE CR LIFT ANALYSIS — Market: X]
Period: [date range]
High-spend weeks: N tuần, avg display spend: $X/tuần
Low-spend weeks: N tuần, avg display spend: $X/tuần
CR high-spend: X%
CR low-spend: Y%
CR Lift: +Z%
Confounders controlled: [list]
Confounders remaining: [list — nếu có]
Confidence: Cao/Trung bình/Thấp
Implication: Mỗi $1000 display spend thêm → store CR tăng ~Z% → ~N organic installs thêm
```

---

## Methodology 3: Branded Search Lift

### Khi nào dùng

- Khi có access branded search volume data (từ ASA hoặc keyword tools)
- Signal mạnh nhất cho halo effect: display ads → user nhớ tên app → search brand name

### Các bước

1. **Collect branded search volume** (weekly) — từ ASA Search Popularity hoặc keyword tools
2. **Correlate với display spend** — same methodology như Bước 5 của Methodology 1
3. **Kiểm tra lag:** Display ads thường có lag 1-2 tuần trước khi branded search tăng
4. **Calculate branded search elasticity:**

```
Branded_search_elasticity = %Δ Branded search volume / %Δ Display spend
```

Ý nghĩa: Mỗi 10% tăng display spend → branded search tăng X%.

---

## Limitations & Caveats (BẮT BUỘC ghi trong mọi output)

1. **True CPI là MARGINAL, không phải ABSOLUTE** — Incremental Lift Analysis đo halo
   effect từ **phần spend thay đổi**, không phải total halo effect. Pre-period baseline
   đã bao gồm halo effect của paid spend đang chạy ở mức ổn định. Nghĩa là:
   - True CPI tính được chỉ phản ánh incremental halo từ ΔSpend
   - Total halo effect (nếu cut paid về 0) có thể lớn hơn nhiều
   - Ghi rõ trong output: *"True CPI estimate là marginal — phản ánh incremental halo
     từ spend change [+X%], không phải total halo. Total halo cần geographic holdout
     test hoặc zero-spend period data."*
   - Leadership KHÔNG nên hiểu True CPI là "CPI thực tế nếu tính hết halo"

2. **Không phải RCT (Randomized Controlled Trial)** — tất cả methodology trên là
   observational. Correlation ≠ causation. Luôn ghi rõ.

2. **Confounding events** không bao giờ kiểm soát hết. Ghi danh sách confounders
   đã check VÀ confounders tiềm ẩn chưa check được.

3. **Market-specific** — kết quả ở JP KHÔNG áp dụng cho VN. Mỗi market phân tích
   riêng, không generalize.

4. **Time-specific** — attribution patterns thay đổi theo mùa, theo giai đoạn app
   maturity, theo competitive landscape. Kết quả cần re-validate mỗi quý.

5. **Data quality** — organic installs từ store console có thể include re-installs,
   auto-updates (không phải new install). Nếu có data tách new vs returning → dùng
   new only.

6. **Platform attribution changes** — Apple ATT, Google Privacy Sandbox, SKAdNetwork
   thay đổi liên tục. Methodology cần adapt theo.

---

## Output Format Summary

```
[ATTRIBUTION ANALYSIS — Market: X | Period: Y]
Methodology: [1/2/3]
Data quality: [Tốt/Trung bình/Thấp — lý do]
Data points: N tuần

Findings:
- Halo effect: [Có/Không] — Organic lift: +X% khi paid tăng Y%
- Store CR lift: [Có/Không] — CR lift: +X% từ display ads
- Branded search lift: [Có/Không] — elasticity: X

Attribution estimate:
- Halo-attributed installs/tuần: ~N
- True CPI: $X (vs Reported CPI: $Y)
- True CPI savings: $Z per install

Confidence: Cao/Trung bình/Thấp
Confounders checked: [list]
Confounders remaining: [list]
Caveats: [list relevant limitations]

Recommendation: [action dựa trên findings]
```
