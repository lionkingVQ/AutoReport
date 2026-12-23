# UA Health Scorecard — Rubric chấm điểm 100

> Reference cho UA Leader khi thực hiện Mode 1 (UA Health Review) và chấm điểm sức khỏe UA.

---

## Tổng quan

UA Health Scorecard đánh giá sức khỏe tổng thể User Acquisition trên 6 dimensions.
Chấm điểm per market (không chấm aggregate cross-market).

**Tổng: 100 điểm**

| # | Dimension | Weight | Max |
|---|-----------|--------|-----|
| 1 | Install Volume vs Target | 20% | 20 |
| 2 | CPI Efficiency | 15% | 15 |
| 3 | Organic Health | 20% | 20 |
| 4 | Channel Balance | 15% | 15 |
| 5 | Post-install Quality | 20% | 20 |
| 6 | Cross-channel Synergy | 10% | 10 |

**Tier ranking:**

| Score | Tier | Ý nghĩa |
|-------|------|---------|
| 85 – 100 | S | Xuất sắc — tất cả dimensions healthy, cross-channel synergy tốt |
| 70 – 84 | A | Tốt — hầu hết dimensions healthy, 1-2 areas cần cải thiện |
| 55 – 69 | B | Trung bình — có vấn đề cần action, nhưng fundamentals ổn |
| 40 – 54 | C | Yếu — nhiều dimensions có vấn đề, cần restructure |
| < 40 | D | Nghiêm trọng — UA strategy cần overhaul |

---

## Dimension 1: Install Volume vs Target (20 điểm)

**Đo:** User Tổng có đạt target không? Trend thế nào?

| Score | Tiêu chí |
|-------|---------|
| 18-20 | User Tổng ≥ 100% target VÀ trend ↑ hoặc stable VÀ đạt ở ≥80% markets |
| 14-17 | User Tổng 80-99% target HOẶC đạt target nhưng trend ↓ |
| 10-13 | User Tổng 60-79% target HOẶC đạt target nhưng chỉ ở 1-2 markets |
| 6-9 | User Tổng 40-59% target |
| 0-5 | User Tổng < 40% target HOẶC giảm >30% MoM không có lý do |

**Market Position modifier cho Install Volume:**

> **Market Dominant:** Growth volume KHÔNG phải mục tiêu đúng — TAM đã chạm trần.
> Thay vì đo "tăng trưởng installs", đo **giữ market share stable**.
> - Share stable hoặc tăng → 18-20 điểm (đang defend thành công)
> - Share giảm nhẹ (<5pp) → 14-17 (cần monitor)
> - Share giảm >5pp → 10-13 (competitor đang chiếm lại)
> - Installs giảm NHƯNG share stable (category cũng giảm) → 14-17 (không phải lỗi UA)
>
> **Market Challenger:** Installs growth quan trọng hơn absolute number. Đo MoM growth
> rate thay vì % target. CPI cao chấp nhận nếu installs đang ramp up.

Xem Market Position từ `knowledge-base/strategy/positioning-global.md`.

**Cách chấm khi không có target (Contender/Challenger/Leader):**
- Dùng MoM growth rate thay thế:
  - ≥ +10% MoM: 18-20
  - +0% đến +10%: 14-17
  - -10% đến 0%: 10-13
  - -20% đến -10%: 6-9
  - < -20%: 0-5
- Ghi `[Không có target — chấm theo MoM trend]`

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| User Tổng vs target | Đạt bao nhiêu % target? |
| Per-market breakdown | Market nào đạt, market nào không? |
| User Ads vs User Organic contribution | Growth đến từ paid hay organic? |
| MoM trend | 3 tháng liên tiếp: ↑↑↑, ↑→↓, ↓↓↓? |
| YoY comparison | Cùng kỳ năm trước thế nào? |
| FO count vs Install count | Gap bất thường? (FO << Install → re-installs cao) |

---

## Dimension 2: CPI Efficiency (15 điểm)

**Đo:** Chi phí paid acquisition có hiệu quả không?

| Score | Tiêu chí |
|-------|---------|
| 13-15 | Blended CPI ≤ target VÀ CPI trend ↓ hoặc stable VÀ tất cả channels trong benchmark |
| 10-12 | Blended CPI ≤ target nhưng 1 channel vượt benchmark HOẶC CPI trend ↑ nhẹ (<10%) |
| 7-9 | Blended CPI vượt target 1-20% HOẶC CPI trend ↑ 10-20% |
| 4-6 | Blended CPI vượt target 20-50% HOẶC CPI trend ↑ >20% |
| 0-3 | Blended CPI vượt target >50% HOẶC spend tăng mạnh nhưng installs không tăng tương ứng |

**Cách chấm khi không có CPI target:**
- Dùng MoM CPI trend:
  - CPI giảm ≥ 10%: 13-15
  - CPI stable (±10%): 10-12
  - CPI tăng 10-20%: 7-9
  - CPI tăng 20-40%: 4-6
  - CPI tăng >40%: 0-3
- Ghi `[Không có CPI target — chấm theo MoM trend]`

**Market Position modifier cho CPI:**

> **Market Dominant:** CPI tăng là TẤT YẾU (diminishing returns ở mức TAM). Không phạt
> CPI tăng nếu đã ở Dominant — thay vào đó đánh giá: budget có nên giảm? Spend có đang
> defense-only? Nếu vẫn scale budget ở market Dominant → trừ 3-5 điểm (lãng phí).
>
> **Market Challenger:** CPI cao hơn benchmark là CHẤP NHẬN ĐƯỢC nếu đang build market
> share. Đánh giá CPI trong context growth trajectory, không chỉ snapshot.

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| Blended CPI (ME Ads Install / User Ads) | vs target, vs MoM, vs YoY |
| Per-channel CPI | Channel nào expensive nhất? Trend? |
| Per-market CPI | Market nào CPI cao bất thường? — **interpret theo Market Position** |
| Spend pacing | Over-spend hay under-spend vs budget? |
| CPI vs LTV ratio | CPI < LTV/3? (healthy threshold) |
| Marginal CPI | CPI tăng khi scale? (diminishing returns — bình thường ở Dominant) |
| Budget efficiency by Position | Market Dominant: budget giảm? Challenger: budget đủ? |

---

## Dimension 3: Organic Health (20 điểm)

**Đo:** Organic channel có khỏe không? Growth có bền vững không?

| Score | Tiêu chí |
|-------|---------|
| 18-20 | Organic installs ↑ VÀ ASO Score ≥ 70/100 VÀ store CR ≥ benchmark VÀ keyword rankings stable/improving |
| 14-17 | Organic installs stable VÀ ASO Score 55-69 VÀ store CR acceptable |
| 10-13 | Organic installs ↓ nhẹ (<10%) HOẶC ASO Score 40-54 HOẶC store CR giảm |
| 6-9 | Organic installs ↓ 10-20% HOẶC ASO Score < 40 HOẶC keyword rankings giảm đáng kể |
| 0-5 | Organic installs ↓ > 20% HOẶC store CR giảm mạnh HOẶC rating < 4.0 |

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| Organic installs trend | MoM, 3-month trend, YoY |
| ASO Health Score | Từ ua-aso-specialist report gần nhất (nếu có) |
| Store CR (Impression → Install) | Trend, vs benchmark |
| Store CTR (Search → Page View) | Trend |
| Keyword rankings | Top 10 keywords: stable? ↑? ↓? |
| Rating & reviews | Rating trend, review velocity, sentiment |
| Impression volume | Tổng impressions: organic discovery đang tăng hay giảm? |

**Khi không có ASO report gần đây:**
- Chấm dựa trên organic installs trend + rating only
- Ghi `[Cần chạy ua-aso-specialist để chấm đầy đủ]`
- Max score khi thiếu ASO data: 14/20

---

## Dimension 4: Channel Balance (15 điểm)

**Đo:** UA có phù hợp với vị thế thị trường không? (KHÔNG đơn thuần là "có diversify không")

> **CRITICAL: Market Position thay đổi hoàn toàn cách chấm dimension này.**
> Đọc Market Position từ Bước 1.5 trong SKILL.md trước khi chấm.

### Rubric theo Market Position

**Khi market ở vị thế Challenger/Contender (share < 30%):**

| Score | Tiêu chí |
|-------|---------|
| 13-15 | Organic Share 20-50% VÀ paid diversified ≥2 channels VÀ đang mở thêm channel mới |
| 10-12 | Organic Share 10-20% VÀ paid ≥2 channels |
| 7-9 | Organic Share <10% HOẶC chỉ 1 paid channel |
| 4-6 | Organic Share <5% VÀ chỉ 1 paid channel (quá tập trung) |
| 0-3 | Không có paid presence HOẶC organic share 0% (invisible market) |

**Khi market ở vị thế Leader (share 30-50%):**

| Score | Tiêu chí |
|-------|---------|
| 13-15 | Organic Share 40-60% VÀ paid focused vào channels hiệu quả nhất VÀ defend strategy rõ |
| 10-12 | Organic Share 30-40% hoặc 60-70% VÀ có defend strategy |
| 7-9 | Organic Share <30% (quá phụ thuộc paid) HOẶC đang mở channel mới không có lý do |
| 4-6 | Mở channel aggressively mặc dù share đã cao (lãng phí budget) |
| 0-3 | Không có defend strategy (không bid brand keywords, không monitor competitors) |

**Khi market ở vị thế Dominant (share > 50%):**

| Score | Tiêu chí |
|-------|---------|
| 13-15 | Organic Share >60% VÀ paid chỉ defend (brand bids, ASO maintenance) VÀ budget thấp hợp lý |
| 10-12 | Organic Share 50-60% VÀ paid defense ổn |
| 7-9 | Đang scale paid budget ở market Dominant (diminishing returns, lãng phí) |
| 4-6 | Đang mở thêm channel mới ở market Dominant (TAM ceiling — không tạo incremental) |
| 0-3 | Scale aggressive ở market Dominant TRONG KHI market Challenger bị under-invest |

> **Logic:** Ở market Dominant, organic share cao là **thành công**, không phải vấn đề.
> Mở thêm channel là **sai chiến lược** vì growth ceiling là TAM, không phải channel mix.
> Paid chỉ cần defend — budget nên shift sang market có room to grow.

### Organic Share benchmarks (theo Market Position)

| Market Position | Healthy Organic Share | Paid role |
|----------------|---------------------|-----------|
| Challenger (< 10%) | 10-30% | Aggressive acquisition — mở channel, test creative, scale |
| Contender (10-30%) | 20-40% | Growth-focused — optimize channel mix, efficiency |
| Leader (30-50%) | 40-60% | Selective growth — defend + grow ở segments chưa reach |
| Dominant (> 50%) | 60-80%+ | Defense only — brand bids, ASO maintenance, minimal spend |

### Channel Strategy per Position

| Position | Mở thêm channel? | Scale budget? | Focus |
|----------|-----------------|--------------|-------|
| Challenger | **Có** — test mọi channel | **Có** — nếu CPI acceptable | Acquire volume |
| Contender | **Có chọn lọc** — mở channel có marginal CPI tốt | **Có** — optimize efficiency | Balance volume + efficiency |
| Leader | **Không cần** — focus channels đã proven | **Giữ/giảm nhẹ** — shift sang defend | Defend + selective grow |
| Dominant | **KHÔNG** — TAM là ceiling | **Giảm** — chỉ maintain defense | Defend position + shift budget sang market khác |

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| Market Position | Từ Bước 1.5 — Dominant/Leader/Contender/Challenger |
| Organic Share % | Per market, trend MoM — interpret theo Position |
| Paid channel count | Phù hợp với Position? (Dominant cần ít, Challenger cần nhiều) |
| Budget allocation cross-market | Market Dominant nhận % budget bao nhiêu vs Challenger? |
| Defend strategy | Market Leader/Dominant: có brand keyword bids? ASO maintained? |
| Risk: over-invest dominant | Đang đổ budget vào market share > 50%? |
| Risk: under-invest challenger | Market có room to grow bị thiếu budget? |

---

## Dimension 5: Post-install Quality (20 điểm)

**Đo:** Users acquired có chất lượng không? Retain tốt không?

| Score | Tiêu chí |
|-------|---------|
| 18-20 | D1 retention ≥ 40% VÀ D7 ≥ 20% VÀ paid vs organic retention gap < 10pp VÀ LTV:CAC > 3:1 |
| 14-17 | D1 30-39% VÀ D7 15-19% VÀ paid-organic gap < 15pp VÀ LTV:CAC 2-3:1 |
| 10-13 | D1 20-29% HOẶC D7 10-14% HOẶC paid-organic gap 15-25pp HOẶC LTV:CAC 1-2:1 |
| 6-9 | D1 15-19% HOẶC D7 5-9% HOẶC paid-organic gap > 25pp HOẶC LTV:CAC < 1:1 |
| 0-5 | D1 < 15% HOẶC D7 < 5% HOẶC paid users significantly worse than organic |

**Paid vs Organic quality gap:**
- Gap < 10 percentage points (pp): Healthy — paid targeting đúng audience
- Gap 10-20pp: Acceptable nhưng monitor — paid có thể bringing lower-intent users
- Gap > 20pp: Problem — paid targeting quá rộng hoặc creative misleading

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| D1 retention (overall) | vs benchmark, trend |
| D7 retention (overall) | vs benchmark, trend |
| D1/D7 by channel (paid vs organic) | Gap giữa 2 sources |
| D1/D7 by paid channel | Meta users vs ASA users vs Google users |
| LTV:CAC ratio | Per channel, per market |
| Trial → Paid conversion | Paid users vs organic users |
| Uninstall rate | By channel, by market |

**Khi không có retention data by channel:**
- Chấm dựa trên overall retention only
- Ghi `[Cần breakdown retention by source để chấm đầy đủ]`
- Max score khi thiếu data: 14/20

---

## Dimension 6: Cross-channel Synergy (10 điểm)

**Đo:** Paid và organic có hỗ trợ nhau không? Hay đang conflict?

| Score | Tiêu chí |
|-------|---------|
| 9-10 | Bằng chứng halo effect VÀ cross-channel insights đang implement VÀ cannibalization minimal |
| 7-8 | Không có bằng chứng cannibalization VÀ ít nhất 1 cross-channel insight đã implement |
| 5-6 | Channels hoạt động độc lập (no evidence of interaction either way) |
| 3-4 | Dấu hiệu cannibalization moderate HOẶC cross-channel coordination absent |
| 0-2 | Cannibalization significant/severe HOẶC paid đang actively hurting organic |

**Sub-metrics kiểm tra:**

| Sub-metric | Check |
|-----------|-------|
| Cannibalization ratio | Từ Mode 3 analysis (nếu có) |
| Halo effect evidence | Organic lift khi paid scale? |
| Cross-channel insights implemented | Bao nhiêu insights đã IMPLEMENTED + kết quả? |
| Pushback frequency | Nhiều pushback = potential misalignment |
| Keyword overlap paid/organic | ASA keywords vs organic rankings — overlap bao nhiêu? |
| Creative-listing alignment | Paid creative hooks vs store screenshots — consistent? |

**Khi chưa có Mode 3 analysis:**
- Chấm qualitative: Organic share trend + known coordination actions
- Ghi `[Cần chạy Mode 3 để chấm chính xác]`
- Default score: 5/10 (assume independent)

---

## Quy tắc chấm điểm

### Thiếu data

- Dimension nào thiếu data → KHÔNG fake score
- Ghi "Score verified: X/Y (Z%)" chỉ từ dimensions có đủ data
- Ước lượng uncertainty range: missing dimensions assume min→max
- Report: "Estimated total: A/100 ± B points (Dimension N thiếu data)"

### Scoring per market

- Chấm RIÊNG per market — không chấm aggregate
- Overall UA Health = weighted average per market (weight = % User Tổng)
- Nếu 1 market Tier D nhưng nhỏ (< 5% User Tổng) → flag nhưng không kéo overall nhiều
- Nếu 1 market Tier D và lớn (> 20% User Tổng) → major flag

### Trend matters hơn snapshot

- Score tĩnh = snapshot hiện tại
- Nhưng **trend quan trọng hơn**: score 60 trending ↑ tốt hơn score 70 trending ↓
- Luôn ghi trend arrow (↑↓→) cạnh score
- Trend = so sánh ≥2 kỳ liên tiếp

---

## Visual Format

```
UA HEALTH SCORECARD: [Market] — [Period]

Overall: XX/100 — Tier [S/A/B/C/D] (trend: ↑↓→)

[██████████████████░░] Install Volume    : XX/20 ↑
[████████████░░░]      CPI Efficiency    : XX/15 →
[██████████████████░░] Organic Health    : XX/20 ↓
[████████████░░░]      Channel Balance   : XX/15 →
[██████████████████░░] Post-install Qual : XX/20 ↑
[██████████░░]         Cross-ch Synergy  : XX/10 →

Highlights:
- [Strongest dimension + why]
- [Weakest dimension + why]
- [Biggest trend change + direction]

Missing data: [List dimensions scored with incomplete data]
```

---

## Comparison Format (period-over-period)

```
| Dimension | Last period | This period | Δ | Trend |
|-----------|------------|-------------|---|-------|
| Install Volume | /20 | /20 | +/- | ↑↓→ |
| CPI Efficiency | /15 | /15 | | |
| Organic Health | /20 | /20 | | |
| Channel Balance | /15 | /15 | | |
| Post-install Quality | /20 | /20 | | |
| Cross-channel Synergy | /10 | /10 | | |
| **TOTAL** | **/100** | **/100** | | |
```
