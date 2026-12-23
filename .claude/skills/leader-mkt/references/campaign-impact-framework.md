# Campaign Impact Framework — Phase Analysis + Anomaly Drill-down

> Reference cho Leader MKT khi đánh giá impact của campaigns (social, KOL, sale, seasonal) lên User/Revenue metrics. Bắt buộc apply khi report có ≥1 campaign trong period.

---

## Kích hoạt framework

**Trigger:**
- Report period có ≥1 campaign active
- Sếp request "evaluate social impact on metrics"
- Anomaly User/CR/Revenue detected mà KB actions không giải thích hết
- Monthly business report — always include social overview (Option C rule)

## Core principle — Phase analysis không so PoP đơn lẻ

Campaign impact có shape: setup → peak → tail. Compare daily avg across phases, không single-day.

### Phase breakdown chuẩn

```
Baseline (pre-campaign) — baseline metric level
    ↓
Pre-C (bufer 2-5 days) — noisy, weight thấp
    ↓
Campaign active phase — main impact window
    ↓
Gap (between campaigns hoặc post) — tail effect measure
    ↓
Post (7-14 days after end) — sustainability check
```

**Baseline chọn thế nào:**
- Most preferred: cùng period năm trước (YoY) — loại seasonal
- Second: 28-31 ngày trước campaign bắt đầu (monthly pattern)
- Avoid: mid-year period khác hoàn toàn context

**Period length normalize:** Dùng **daily avg**, không raw sum, khi phase có days khác nhau.

## Framework steps

### Step 1: Map campaigns trong period

```
For each campaign:
- Concept + theme
- Timeline (start → end dates)
- Markets cover
- Channels (FB/IG/TikTok/KOL/In-app/Seeding)
- Budget breakdown (booking, content, KOL fee)
- Intended metric target (awareness/acquisition/CR/retention)
```

**Source ưu tiên:**
- KB actions folder (ghi chép action đã triển khai)
- Research/Campaign audit reports
- Social reach data per pillar/topic

### Step 2: Identify phases

Cho mỗi campaign, define phases absolute dates. Overlap campaigns (A kết thúc gần B bắt đầu) cần tách thành:
- Phase A (solo)
- Overlap period
- Phase B (solo)

### Step 3: Extract daily metrics per phase

**User metrics (từ BM):**
- User Tổng, User Ads, User Organic, New User, Returning User
- Per platform (iOS, Adr, Web)

**Revenue metrics:**
- Transfer, Admob (report-only)
- CR Tổng, ARPPU, Số đơn
- Per platform

**Paid ads:**
- Spend + installs + CPI per channel
- Brand vs Non-brand split (iOS ASA)

**Social:**
- Reach daily per pillar
- Post count daily
- Top posts engagement

**ASO:**
- App Store Connect: Impression/PPV/Install per source (StoreSearch, Browse, AppReferrer, WebReferrer)
- Play Console: Store visitors, Search traffic, UTM

### Step 4: Compute phase aggregates

```
Per phase per platform:
- Metric daily avg = sum(metric) / days_in_phase
- Δ vs baseline = (phase_avg - baseline_avg) / baseline_avg × 100%
```

Present side-by-side table:
```
| Phase | Days | User Tổng/d | User Ads/d | User Organic/d | Returning/d | Metric X/d |
```

### Step 5: Anomaly daily drill-down

**Threshold:** Daily metric > 1.5× phase median hoặc > 2× overall baseline.

**Cho mỗi anomaly day:**

```
Check social posts:
- FB page posts ngày D-1, D, D+1
- Top post reach + pillar + content
- Engagement rate (nếu > 3× normal → viral signal)

Check other actions:
- KB actions có event specific ngày D không?
- Minigame in-app? Push notification? Sale launch?
- Product release? Paywall change?

Check external:
- Seasonal (Tết, kỳ thi JLPT registration, public events)
- Competitor launch
- News coverage (PR)

Check paid ads:
- Spend anomaly day D per channel?
- CPI abnormal?
- Creative refresh?
```

### Step 6: Hypothesis per anomaly

Format chuẩn:

```
[HYPOTHESIS ngày D]

Observation: [Metric X spike +Y% vs baseline]

Candidate drivers:
1. [Social post Z — content, reach, pillar]
2. [KB action W — timing, scope]
3. [External event V]

Evidence per candidate:
- Driver 1: [fit with data pattern? timing match?]
- Driver 2: [...]

Confidence per candidate: [🟢/🟡/⚠️]

Primary hypothesis: [most evidence] + [cross-validation test]
```

## Impact attribution — disentangle multiple drivers

### Diff-in-diff cross-platform/market

Nếu campaign chỉ cover 1 platform (ví dụ Social cover VN iOS không Adr):
- Compute Δ VN iOS vs baseline
- Compute Δ VN Adr vs baseline
- Diff = campaign effect isolated từ baseline trend chung

Nếu campaign cover subset markets:
- Treatment market (có campaign) vs Control market (không) — same metric Δ
- Diff = campaign effect

### Diff-in-diff THỜI GIAN (campaign mùa trũng) — so mức GIẢM năm nay vs mức giảm cùng kỳ năm ngoái

Khi campaign chạy mùa thấp điểm (mọi chỉ số tự nhiên giảm so giai đoạn trước), mục tiêu = **giảm ÍT hơn mức giảm tự nhiên cùng kỳ năm ngoái**:
```
Drop(metric, year) = [M_camp(year) − M_liền_kỳ(year)] / M_liền_kỳ(year)   (cùng công thức 2 năm)
DiD = Drop_năm_nay − Drop_năm_ngoái   (>0 = làm dịu đà giảm) ; đạt nếu Drop_năm_nay ≥ Drop_target
```
Luôn in kèm **YoY tuyệt đối** (cùng cửa sổ lịch, khử mùa) — DiD nhạy với điểm xuất phát liền kỳ (đỉnh mùa → phạt oan). Định nghĩa đầy đủ + reconciliation "X% baseline ⇔ drop-target": [`_shared/campaign-result-report-format.md`](../../_shared/campaign-result-report-format.md) Method 1. (Khác diff-in-diff KHÔNG-GIAN ở trên — treatment/control theo market/platform.)

### Sequential isolation

Multiple campaigns liền nhau (A rồi B):
- Phase A solo: measure A effect
- Overlap A+B: không attribute individual
- Phase B solo: measure B effect (already includes A tail)
- A+B combined period: compare với counterfactual baseline × length

### Sustainability test

Campaign đã end. Check:
- Post-period 7-14d: metric có revert về baseline không?
- Nếu revert → campaign effect tạm (acquisition boost only)
- Nếu maintain → structural change (brand / habit formation)

## Social reach × User correlation — methodology

> Đọc `correlation-robustness-checklist.md` cho full methodology. Summary:

**Setup:**
- Daily reach per pillar × daily User metrics per platform
- Period ≥ 2-3 tháng data

**Confounders cần control:**
- Seasonal (Tết, holidays) → exclude period
- Weekend effect → weekday-only subset
- Campaign overlapping → phase-aware

**Robustness checks:**
- Reverse causality (post count vs User forward/backward lag)
- Concentration (top-N posts share of reach)
- Scope (single source vs multi-source)

**Interpretation:**
- r ≥ 0,5 consistent 2 periods → pillar drive user thực
- r < 0,2 → reach "rỗng" không impact user

## Social overview in monthly report (LUÔN include)

```
### Social Overview [Period]

**Page status:**
- Posts count: [N]
- Total reach: [sum]
- Avg reach/post: [avg]
- Ads boost status: [Có/Không]

**Pillar distribution:**
| Pillar | Posts | Reach | Reach/post | ER% |

**Top content:**
- Post #1: [date, reach, content hook]
- Post #2: [...]

**Campaign active:**
- [Campaign name, timeline, markets]

**Impact on metrics (summary):**
- User metric Δ vs baseline: [nếu correlation cao → attribute]
- CR/ARPPU: [nếu relevant]

**Detail drill-down:** [chỉ khi anomaly hoặc Sếp request]
```

## Anti-patterns

| Sai | Đúng |
|---|---|
| Claim "Campaign drive growth" dựa Re tăng YoY | Phase analysis + cross-validate diff-in-diff |
| Gộp 3 campaigns liền nhau thành 1 period | Tách phase solo + overlap |
| Single-day spike → campaign thành công | Phase-level daily avg comparison |
| Social reach cao → impact cao | Per-pillar correlation check — reach Fun có thể "rỗng" |
| Ignore counterfactual | Luôn đặt câu hỏi "nếu không có campaign, metric sẽ ra sao?" |

## Output format in report

```
### Campaign Impact Analysis [Period]

**Campaigns:**
| # | Name | Timeline | Markets | Budget |

**Phase breakdown — User Tổng daily:**
| Phase | Market A | Market B | ... |

**Impact per campaign:**
| Campaign | Driver metric | Δ vs baseline | Confidence |

**Anomaly daily drill-down:**
[Date D — spike metric X — hypothesis + evidence]

**Flags cần drill-down:**
1. [Anomaly X market Y — route UA/Social/Performance]

**Action chốt:**
- Scale format [winning pattern]
- Test [hypothesis] next cycle
- Monitor sustainability [specific metrics]
```

## Cross-reference

- `cannibalization-detection-framework.md` — check paid ads cannibalization khi campaign drive earned media
- `correlation-robustness-checklist.md` — methodology statistical cho reach × user
- `business-metrics-analytic-v2.md` — core framework phân rã metrics
- `report-structure.md` — template Exec Summary + Per Market
