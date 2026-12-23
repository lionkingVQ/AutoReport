# Cannibalization Detection Framework — Paid Ads vs Earned Media

> Reference cho Leader MKT khi phân tích paid ads efficiency trong period có earned media push (campaign social, KOL, PR). Trước mọi claim "ads inefficient/burn budget" — check cannibalization trước.

---

## Khi nào apply framework này

**Trigger signals:**
- Paid ads CPI tăng trong period có social/PR/KOL push lớn
- Paid ads spend flat nhưng installs tăng (apparent efficiency)
- Organic traffic share thay đổi đột ngột
- Sếp hoặc team claim "ads không hiệu quả" dựa trên CPI đơn lẻ

## Cơ chế cannibalization

Earned media (social post, KOL, PR) → user biết brand → search brand trên store → paid ads bid keyword brand → serve ads → user click ads (thay vì organic listing) → install count là Paid user → **nhưng user đó có intent cao sẵn**, sẽ install dù không click ads.

**Hệ quả:**
- Paid ads "take credit" cho traffic lẽ ra organic
- CPI paid trông "rẻ" (match rate cao do intent cao) — **không phải hiệu quả thực**
- Organic metric bị dampened (user click ads thay vì organic)
- Net budget waste: pay cho click không incremental

## Phân loại paid ads structure theo platform

| Platform | Ad structure | Cannibalization detection | Mitigation option |
|---|---|---|---|
| **iOS / Apple Search Ads** | Campaign split keyword (Brand / Non-brand / Category / Competitor) | **Easy** — check Brand campaign spend+install+CPI per phase | **Kill switch** — pause Brand campaign trước earned media launch |
| **Android / Google UAC** | Automatic mixed, không tách keyword | **Hard** — cannibalization ẩn qua algorithm | Giảm overall UAC budget tạm thời; test Brand App Campaign riêng nếu support |
| **Meta / Facebook Ads** | Audience-based (không keyword) | **N/A keyword** — nhưng check lookalike/interest targeting đè lên earned media audience | Pause overlap audience trong campaign period |
| **TikTok Ads** | Similar Meta | Similar Meta | Similar |

## Detection steps

### Step 1: Identify earned media push window

```
Earned media signals trong period phân tích:
- [ ] Campaign social có booking/KOL budget
- [ ] PR push (báo chí, influencer mention)
- [ ] Viral content (reach spike > 3× baseline)
- [ ] Brand hashtag trend / mention volume spike
```

Lấy period exact (ví dụ: Campaign 05-20/01, peak content ngày 12/01).

### Step 2: Extract paid ads breakdown

**iOS ASA:**
```python
# Pseudo — adapt cho project
asa_data = load_paid_ads_asa_cleaned()
asa_data['kw_type'] = classify_campaign_name(...)  # Brand / Non-brand / Category
breakdown_per_phase = asa_data.groupby(['phase', 'kw_type']).agg(spend, installs, cpi)
```

**Android UAC:**
```python
# UAC không tách keyword → total level
uac_data = load_paid_ads_google_cleaned()
breakdown_per_phase = uac_data.groupby('phase').agg(spend, installs, cpi)
```

### Step 3: Extract organic proxies

**iOS:** App Store Connect data
- `Impression_iOS_StoreSearch_*.csv` — brand search volume proxy
- `ProductPageView_iOS_StoreSearch_*.csv` — click listing
- `Install_iOS_StoreSearch_*.csv` — organic install from search

**Android:** Google Play Console
- `PPV+Install_Adr_Store_{Market}_Daily_*.csv` — store visitors + installs
- `PPV+Install_Adr_Search_Daily_*.csv` — organic search traffic

### Step 4: Compute signals

**Signal 1 — CPI Brand giảm khi earned media push (iOS):**

```
CPI_Brand trend:
- Baseline period → CPI_Brand_baseline
- Earned media period → CPI_Brand_campaign
- If CPI_Brand_campaign < CPI_Brand_baseline AND earned media increased brand search volume
  → Cannibalization signal POSITIVE
```

Lý do: earned media drive brand search volume → impression tăng → match rate cao → CPI giảm mechanical (không phải ads hiệu quả hơn).

**Signal 2 — Spend cut, traffic preserved (relabel):**

```
If paid_spend_brand down X% AND paid_install_brand down <X% AND organic_install_brand up Y%
  → Traffic relabel từ Paid sang Organic
  → Cannibalization signal POSITIVE (paid đang lấy credit organic)
```

**Signal 3 — Spike day — Ads flat vs Organic surge:**

```
Day D có earned media viral/peak:
- Organic install day D >> baseline
- Paid Brand spend day D ~= baseline (đã cắt hoặc tự giảm bid)
- Paid Brand install day D ~= baseline
  → Traffic overflow chảy qua Organic → Cannibalization confirmed (nếu paid giữ full bid, sẽ mop up một phần)
```

**Signal 4 — Correlation cross-validation:**

```
Compute correlation (exclude confound periods, ví dụ seasonal):
- Brand search volume ↔ Organic install: r high (expected)
- Brand search volume ↔ Paid Brand install: r moderate-high (cannibalization signal)
- Paid Brand spend ↔ Organic install: r low/negative (paid compete organic)
```

### Step 5: Hypothesis testing (anti-confirmation bias)

**Reverse check:**
- Period paid Brand full budget vs cut: có differences đồng bộ với earned media timing không?
- Kỳ không có earned media: CPI Brand pattern bình thường ≤ baseline không?

**Confounders:**
- Competitor thay đổi bid cùng period
- App Store algorithm change
- Seasonal brand search pattern (Tết, exam season)

**Sample size:**
- Chỉ 1-2 campaigns → Confidence ⚠️ Assumption
- 3+ campaigns cùng pattern → 🟡 Likely
- 5+ campaigns + reverse check pass → 🟢 Verified

## Decision tree

```
Cannibalization detected?
├── 🟢 Verified (all 4 signals + reverse check pass)
│   → Implement kill switch protocol cho next campaign
│   → Estimate savings ~40-50% paid Brand budget during campaign
│
├── 🟡 Likely (2-3 signals + some confound)
│   → Test kill switch trên 1 campaign next cycle
│   → Measure: CPI Brand trend, Organic share, total install
│   → Upgrade 🟢 nếu confirm
│
└── ⚠️ Assumption (1 signal hoặc data không đủ)
    → Monitor during next campaign
    → Collect more data, don't change strategy yet
```

## Mitigation protocols per platform

### iOS ASA kill switch

```
Trước campaign launch T-48h:
1. Pause ASA Brand campaign (keep Non-brand active)
2. Increase Non-brand budget (+20-30%) để acquire incremental
3. Monitor Organic share daily

Sau campaign end T+7d:
1. Restore ASA Brand budget to baseline
2. Measure total install delta (paid Brand paused period vs baseline)
3. Savings = Paused Brand spend — Net install loss × effective CPI
```

### Cross-market spillover consideration (CRITICAL)

**Some markets chứa user từ source market** (expat/migrant communities). Campaign ở source market spillover sang destination market thông qua social content reach. Ví dụ từ Mazii project:

- **JP**: ~40-50% user là expat VN, ~5-10% ID, ~10-15% TW/CN (destination market)
- **US**: có expat VN/TW (tỷ lệ khác nhau)
- VN → JP social spillover 40% reach (KB insight)

**Rule spillover cannibalization:**

Kill switch ASA Brand cho destination market (JP, US, hoặc market nhận spillover) phải trigger khi **source market launch Campaign social**, không chỉ khi destination market local launch:

```
Trigger kill switch ASA Brand destination market khi:
- Source market có Campaign social scale ≥ 1 threshold (reach >50K hoặc booking >50M)
- Source market share trong user base destination ≥ 30%
- Social content có viral emotional potential

Destination market thường không có Campaign local → spillover là mechanism chính
```

**Check realtime:**
- ASC StoreSearch Impression destination market trend vs baseline
- Nếu Impression spike >50% coincide với source market Campaign → spillover confirmed → pause destination ASA Brand

**Project example (18/04/2026 analysis):**
- VN Campaign "New Year Better Me" 05-20/01/2026 — post viral 12/01 reach 118K trên FB MaziiVN
- JP không có Campaign local, nhưng ASA JP Brand ngày 12/01 spike 3.111K (+209% baseline) vì spillover
- Counter-example VN ASA 12/01 = flat (Brand đã giảm trend trước C1)
- Lesson: **JP luôn cần kill switch khi VN/TW/ID launch Campaign**, không chỉ khi JP có local push

### Android UAC budget reduction

```
Không có kill switch direct → giảm overall UAC budget:
1. Giảm daily budget UAC -20-30% during campaign period
2. Alternative: test "Brand App Campaign" riêng nếu Google Ads account support
3. Monitor Organic Play Store share

Risk: giảm UAC cũng giảm Non-brand acquire. Trade-off cần measure.
```

### Monitor metrics

**Real-time dashboard nên có:**
- Daily Organic share / (Organic + Paid): target tăng trong campaign period
- Daily CPI Brand: target flat (không decline mechanical)
- Brand search volume (ASC Impression / Play Console Search): track baseline vs campaign
- Cannibalization Index = (Paid install Brand period / baseline) / (Organic install period / baseline). Index > 1 = cannibalization ongoing.

## Common misreadings (anti-patterns)

| Pattern quan sát | Misreading | Đúng (cannibalization lens) |
|---|---|---|
| Paid Brand CPI giảm | "Paid hiệu quả hơn" | Match rate tăng do earned media drive volume — không phải efficiency |
| Paid install tăng, spend flat | "Paid scaling tốt" | UAC catch brand searcher (intent cao sẵn) |
| Cắt Paid → Organic bù lên | "Paid không cần thiết" | Traffic relabel — confirm cannibalization |
| Spend cao CPI cao | "Burn budget" | Nếu cùng period earned media push → có thể cannibalize; nếu không có push → có thể inefficient thực |

## Output format khi report

```
## Cannibalization analysis [Period] [Platform]

**Earned media context:** [Campaign X, reach Y, timing]

**Paid ads breakdown:**
| Phase | Spend | Install | CPI | Share Brand |

**Organic proxies:**
| Phase | Brand search volume | Organic install | Share |

**Signals detected:**
- Signal 1: [result]
- Signal 2: [result]
- Signal 3: [result]
- Signal 4: [correlations]

**Confidence:** 🟢/🟡/⚠️

**Hypothesis:** [mechanism narrative]

**Action:** [kill switch / budget reduction / monitor]

**Savings estimate:** [absolute + %]
```
