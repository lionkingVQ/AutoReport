# Correlation Robustness Checklist

> Reference cho Leader MKT khi tính correlation giữa metrics (ví dụ: social reach × User, CPI × install, paid spend × Organic). Bắt buộc apply robustness checks TRƯỚC khi claim causal/pattern finding. Loại bỏ lazy caveat "có thể reverse causality" bằng cách test thật.

---

## Kích hoạt framework

**Trigger:**
- Claim A → B (A drive/correlate B)
- Sếp request "evaluate impact X on Y"
- Finding r > 0,3 trên sample size đủ
- Trước mọi kết luận "pattern detected"

## Core methodology

### Step 1: Define hypothesis trước khi compute

```
Hypothesis format:
- Driver: [metric X]
- Target: [metric Y]
- Expected direction: positive / negative / none
- Expected lag: same-day / 1-3 days / 7+ days
- Expected magnitude: r > [threshold]
```

**Why:** Nếu không define trước → risk data-mining (test nhiều correlations, pick best → spurious).

### Step 2: Prepare data

**Daily-level aggregation:**
- Same grain (daily) cho cả X và Y
- Period continuous (không gap nhiều ngày)
- Outlier handling: keep but flag, test robustness sau

**Period selection:**
- ≥ 60 days baseline minimum
- ≥ 90 days preferred
- ≥ 180 days for confident pattern claims

### Step 3: Confound identification (BẮT BUỘC trước correlation)

Xác định potential confounders có thể drive cả X và Y cùng lúc:

```
Seasonal: Tết, holidays, kỳ thi, back-to-school
Weekly: Weekend vs weekday behavior
Campaign overlap: multiple campaigns trong period
Product change: paywall A/B, feature release, price change
External: competitor launch, algorithm change, news coverage
```

**Cho mỗi confounder:**
- Create binary flag column (is_tet, is_weekend, is_campaign_X)
- Subset data exclude confound period HOẶC include dummy variable control

### Step 4: Compute multiple correlation subsets

**Never compute single correlation.** Apply 3-layer:

```python
# Layer 1: Full period (baseline)
r_full = X.corr(Y)

# Layer 2: Exclude major confounders
r_no_confound = X[~flag_confound].corr(Y[~flag_confound])

# Layer 3: Tightest subset (weekday only, post-campaign stabilized, etc.)
r_tight = X[tightest_subset].corr(Y[tightest_subset])
```

**Diagnose direction flip:**
- Full +, tight - → confounder inflate positive (common)
- Full -, tight + → confounder inflate negative (cannibalization-like pattern)
- Full ≈ tight → no major confounder

### Step 5: Robustness checks (BẮT BUỘC)

**Check 1 — Reverse causality:**

```
Test direction both ways:
- r(X[t] → Y[t]): same-day correlation
- r(X[t-1..7] → Y[t]): lag correlation X leads Y
- r(Y[t-1..7] → X[t]): lag correlation Y leads X

If r(Y_lead) > r(X_lead) → REVERSE causality dominant (Y → X, not X → Y)
If r(X_lead) >> r(Y_lead) → Direction X → Y confirmed
```

**Check 2 — Concentration / outlier dominance:**

```
Rank X values descending.
r_baseline = correlation full data
r_minus_top1 = correlation after remove top 1 observation
r_minus_top2 = correlation after remove top 2
r_minus_top3 = ...

If r_minus_top1 drops > 0,15 → signal dominated by 1 outlier
If r stable → signal distributed, robust
```

**Check 3 — Sample size adequacy:**

```
N observations:
- N < 30 → ⚠️ Assumption (insufficient, don't claim pattern)
- N 30-60 → 🟡 Likely if r > 0,3
- N 60-120 → 🟡 Likely if r > 0,25
- N > 120 → 🟢 Verified if r > 0,3 AND robustness checks pass
```

**Check 4 — Scope boundary:**

```
Data source scope:
- Single source (1 channel, 1 market, 1 platform) → label rõ scope
- Multi-source aggregate → check if correlation hold per source
- Scope limitation ≠ "data gap" — phải ghi rõ "correlation này từ [source X], không extrapolate sang [source Y]"
```

### Step 6: Interpretation thresholds

| r magnitude | N | Interpretation | Claim level |
|---|---|---|---|
| \|r\| < 0,1 | Any | Essentially zero | No relationship |
| 0,1 ≤ \|r\| < 0,3 | > 60 | Weak | Possible pattern, low practical |
| 0,3 ≤ \|r\| < 0,5 | > 60 | Moderate | 🟡 Pattern exists |
| 0,5 ≤ \|r\| < 0,7 | > 60 | Strong | 🟡-🟢 Verify causal |
| 0,7 ≤ \|r\| | > 120 | Very strong | 🟢 Likely causal (if checks pass) |

**Caveat interpretation:**
- Correlation ≠ causation. Cao r chỉ suggest, không prove.
- Cần mechanism hypothesis + reverse check + confound control để upgrade sang causal.

## Common mistakes (anti-patterns)

| Sai | Đúng |
|---|---|
| Compute 1 correlation, claim pattern | Compute 3+ subsets, compare |
| "Correlation = causation" | Report r + reverse check + mechanism |
| Ignore seasonal/confound | Always test exclude-confound subset |
| Single source, generalize | Scope boundary rõ |
| r = 0,8 trên N=15 | Low N → ⚠️ regardless r |
| "Possible reverse causality" (lazy) | Test lag both directions + report |

## Output format in report

```
## Correlation analysis: [X] × [Y]

**Hypothesis:** [X drives Y via mechanism M]

**Data:** N = [days], period [dates], scope [source]

**Correlation results:**
| Subset | N | r(X,Y) | Notes |
|---|---|---|---|
| Full period | 90 | -0,39 | Tết confound |
| Exclude Tết | 76 | +0,46 | Direction flip |
| Weekday only | 54 | +0,50 | Cleanest signal |

**Robustness:**
- Reverse causality: r(Y→X) = +0,07 → direction confirmed X→Y
- Concentration: remove top-1 r = +0,45 (Δ -0,05) → robust
- Sample: N=54 post-confound, threshold met for 🟡 Likely
- Scope: [source], not extrapolate sang [other sources]

**Confidence:** 🟡 Likely

**Action:** [Based on finding]
```

## Script patterns cho implement

```python
# Example patterns, adapt per project
def compute_robust_correlation(df, x_col, y_col, confound_flags=None):
    results = []
    # Layer 1
    results.append(('full', len(df), df[x_col].corr(df[y_col])))
    # Layer 2
    if confound_flags:
        mask = ~df[confound_flags].any(axis=1)
        sub = df[mask]
        results.append(('no_confound', len(sub), sub[x_col].corr(sub[y_col])))
    # Layer 3 (weekday only)
    mask_wd = ~df['date'].dt.dayofweek.isin([5,6])
    if confound_flags:
        mask_wd = mask_wd & mask
    sub_wd = df[mask_wd]
    results.append(('weekday_noconfound', len(sub_wd), sub_wd[x_col].corr(sub_wd[y_col])))
    return results

def reverse_causality_check(df, x_col, y_col):
    # Lag both directions
    r_xlead = df[x_col].shift(1).corr(df[y_col])
    r_ylead = df[y_col].shift(1).corr(df[x_col])
    return {'x_leads': r_xlead, 'y_leads': r_ylead}

def concentration_robustness(df, x_col, y_col, top_n=3):
    # Remove top N x values, compare r
    baseline = df[x_col].corr(df[y_col])
    results = {'baseline': baseline}
    for n in range(1, top_n+1):
        threshold = df[x_col].nlargest(n).min()
        sub = df[df[x_col] < threshold]
        results[f'remove_top{n}'] = sub[x_col].corr(sub[y_col])
    return results
```

## Cross-reference

- `campaign-impact-framework.md` — apply correlation khi analyze social × User
- `cannibalization-detection-framework.md` — apply correlation cho paid spend × organic
- `business-metrics-analytic-v2.md` — core framework decomposition
- Không lazy caveat về reverse causality — hedge phải kèm địa chỉ dữ liệu (CLAUDE.md P0.1)
