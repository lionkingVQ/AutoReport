"""
UA Attribution & Cannibalization Analysis
Mode 3 of UA Leader

Analyzes per market (JP, VN, TW, ID):
- Correlation between paid spend and organic installs (lag 0, 1, 2 weeks)
- Per-channel correlation
- Residual analysis (4-week rolling baseline)
- Cannibalization ratio
- Organic dependency safety check
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

BASE = "D:/Mazii Project/Mazii_MKT"

# --- French country name mapping ---
COUNTRY_COL_MAP = {
    'JP': 'Japon',
    'VN': 'Vietnam',
    'TW': 'Taïwan',
    'ID': 'Indonésie'
}

CHANNELS = ['apple search ads', 'facebook ads', 'google ads', 'tiktok ads']
CHANNEL_SHORT = {
    'apple search ads': 'ASA',
    'facebook ads': 'FB',
    'google ads': 'Google',
    'tiktok ads': 'TikTok'
}

def load_paid_ads(market):
    """Load paid ads data for a market, filter out total/applied filters rows."""
    path = f"{BASE}/Raw Data/UA/Paid Ads/2025/ua_paid_ads_{market.lower()}_download.csv"
    df = pd.read_csv(path)
    # Filter out non-channel rows
    df = df[df['Channel'].isin(CHANNELS)].copy()
    df['Date'] = pd.to_datetime(df['Date'])
    df['Cost'] = pd.to_numeric(df['Cost'], errors='coerce').fillna(0)
    df['Conversion'] = pd.to_numeric(df['Conversion'], errors='coerce').fillna(0)
    return df

def load_organic_ios(market):
    """Load and sum all 4 organic iOS sources for a market."""
    sources = [
        'Install_iOS_StoreSearch_2025_Q1-2026.csv',
        'Install_iOS_Browse_2025_Q1-2026.csv',
        'Install_iOS_AppReferrer_2025_Q1-2026.csv',
        'Install_iOS_WebReferrer_2025_Q1-2026.csv'
    ]

    country_fr = COUNTRY_COL_MAP[market]
    total = None

    for src in sources:
        path = f"{BASE}/Raw Data/UA/ASO/App Store Connect/Install/{src}"
        df = pd.read_csv(path, encoding='utf-8', skiprows=4, skip_blank_lines=True)
        # Find the column containing the country name
        col_match = [c for c in df.columns if country_fr in c]
        if not col_match:
            print(f"  WARNING: No column found for {country_fr} in {src}")
            continue
        col = col_match[0]

        temp = df[['Date', col]].copy()
        temp['Date'] = pd.to_datetime(temp['Date'], format='%d/%m/%Y')
        temp[col] = pd.to_numeric(temp[col], errors='coerce').fillna(0)
        temp = temp.rename(columns={col: 'organic_installs'})

        if total is None:
            total = temp
        else:
            total = total.merge(temp, on='Date', how='outer', suffixes=('', '_new'))
            total['organic_installs'] = total['organic_installs'].fillna(0) + total['organic_installs_new'].fillna(0)
            total = total.drop(columns=['organic_installs_new'])

    return total.sort_values('Date').reset_index(drop=True)

def to_weekly(df, date_col='Date', agg_dict=None):
    """Aggregate to Mon-Sun weeks."""
    df = df.copy()
    df['week'] = df[date_col].dt.to_period('W-SUN').dt.start_time
    return df.groupby('week').agg(agg_dict).reset_index()

def correlation_with_lag(x, y, max_lag=2):
    """Calculate Pearson correlation at various lags. Positive lag = y lags behind x."""
    results = {}
    for lag in range(max_lag + 1):
        if lag == 0:
            r = x.corr(y)
        else:
            r = x.iloc[:-lag].reset_index(drop=True).corr(y.iloc[lag:].reset_index(drop=True))
        results[lag] = r
    return results

def analyze_market(market):
    """Full attribution & cannibalization analysis for one market."""
    print(f"\n{'='*70}")
    print(f"  Market: {market}")
    print(f"{'='*70}")

    # --- Load data ---
    paid = load_paid_ads(market)
    organic = load_organic_ios(market)

    # --- Step 1: Weekly aggregation ---
    # Paid total
    paid_total_weekly = to_weekly(paid, agg_dict={'Cost': 'sum', 'Conversion': 'sum'})
    paid_total_weekly.rename(columns={'Cost': 'paid_spend', 'Conversion': 'paid_installs'}, inplace=True)

    # Paid per channel
    channel_weekly = {}
    for ch in CHANNELS:
        ch_data = paid[paid['Channel'] == ch].copy()
        if len(ch_data) > 0:
            cw = to_weekly(ch_data, agg_dict={'Cost': 'sum', 'Conversion': 'sum'})
            cw.rename(columns={'Cost': f'{CHANNEL_SHORT[ch]}_spend', 'Conversion': f'{CHANNEL_SHORT[ch]}_installs'}, inplace=True)
            channel_weekly[ch] = cw

    # Organic weekly
    organic_weekly = to_weekly(organic, agg_dict={'organic_installs': 'sum'})

    # Merge
    merged = paid_total_weekly.merge(organic_weekly, on='week', how='inner')
    for ch, cw in channel_weekly.items():
        merged = merged.merge(cw, on='week', how='left')

    # Fill NaN with 0 for channel data
    merged = merged.fillna(0)

    # Remove incomplete weeks (first and last if partial)
    n_weeks = len(merged)

    print(f"\nData points: {n_weeks} weeks")
    print(f"Period: {merged['week'].min().strftime('%Y-%m-%d')} to {merged['week'].max().strftime('%Y-%m-%d')}")
    print(f"Paid spend range: {merged['paid_spend'].min():,.0f} - {merged['paid_spend'].max():,.0f} VND")
    print(f"Paid installs range: {merged['paid_installs'].min():,.0f} - {merged['paid_installs'].max():,.0f}")
    print(f"Organic installs range: {merged['organic_installs'].min():,.0f} - {merged['organic_installs'].max():,.0f}")

    # --- Step 2: Identify significant spend changes ---
    merged['spend_pct_change'] = merged['paid_spend'].pct_change() * 100
    big_changes = merged[merged['spend_pct_change'].abs() > 20]
    print(f"\nWeeks with >20% spend change: {len(big_changes)}")

    # --- Step 3: Correlation analysis ---
    print(f"\nCorrelation (paid_spend vs organic_installs):")
    corrs = correlation_with_lag(merged['paid_spend'], merged['organic_installs'], max_lag=2)
    for lag, r in corrs.items():
        print(f"  Lag {lag}: r = {r:+.4f}" if not np.isnan(r) else f"  Lag {lag}: r = N/A")

    # Interpret
    lag0_r = corrs[0]
    if not np.isnan(lag0_r):
        if lag0_r > 0.3:
            corr_interpretation = "Positive (potential halo effect or co-movement)"
        elif lag0_r < -0.3:
            corr_interpretation = "Negative (potential cannibalization)"
        else:
            corr_interpretation = "Weak (near independence)"
    else:
        corr_interpretation = "N/A"
    print(f"  Interpretation: {corr_interpretation}")

    # Per-channel correlation
    print(f"\nPer-channel correlation (lag 0, spend vs organic):")
    channel_corrs = {}
    for ch in CHANNELS:
        short = CHANNEL_SHORT[ch]
        col = f'{short}_spend'
        if col in merged.columns and merged[col].sum() > 0:
            r = merged[col].corr(merged['organic_installs'])
            channel_corrs[short] = r
            print(f"  {short} vs organic: r = {r:+.4f}" if not np.isnan(r) else f"  {short} vs organic: r = N/A")
        else:
            print(f"  {short} vs organic: No data")

    # --- Step 4: Residual analysis ---
    merged['organic_expected'] = merged['organic_installs'].rolling(window=4, min_periods=2).mean().shift(1)
    merged['organic_residual'] = merged['organic_installs'] - merged['organic_expected']

    # Only on rows where we have expected
    valid = merged.dropna(subset=['organic_residual'])
    if len(valid) > 5:
        residual_corr = valid['paid_spend'].corr(valid['organic_residual'])
        print(f"\nResidual correlation (paid_spend vs organic_residual): r = {residual_corr:+.4f}")
    else:
        residual_corr = np.nan
        print(f"\nResidual correlation: insufficient data")

    # --- Step 5: Cannibalization ratio ---
    median_spend = merged['paid_spend'].median()
    high_spend = merged[merged['paid_spend'] >= median_spend]
    low_spend = merged[merged['paid_spend'] < median_spend]

    avg_organic_high = high_spend['organic_installs'].mean()
    avg_organic_low = low_spend['organic_installs'].mean()
    avg_paid_high = high_spend['paid_installs'].mean()
    avg_paid_low = low_spend['paid_installs'].mean()

    paid_diff = abs(avg_paid_high - avg_paid_low)
    organic_diff = avg_organic_low - avg_organic_high  # positive if organic goes UP when paid goes DOWN

    print(f"\nCannibalization Analysis (median split):")
    print(f"  High-spend periods ({len(high_spend)} weeks): avg paid={avg_paid_high:,.0f}, avg organic={avg_organic_high:,.0f}")
    print(f"  Low-spend periods ({len(low_spend)} weeks): avg paid={avg_paid_low:,.0f}, avg organic={avg_organic_low:,.0f}")
    print(f"  Organic difference (low - high): {organic_diff:+,.0f}")

    if paid_diff > 0:
        cann_ratio = organic_diff / paid_diff
        print(f"  Cannibalization ratio: {cann_ratio:+.4f}")
        if cann_ratio > 0.3:
            cann_level = "CAO  -- organic tang khi paid giam (cannibalization manh)"
        elif cann_ratio > 0.1:
            cann_level = "TRUNG BINH  -- co dau hieu cannibalization"
        elif cann_ratio > -0.1:
            cann_level = "THAP  -- organic gan nhu doc lap voi paid"
        elif cann_ratio > -0.3:
            cann_level = "NEGATIVE  -- organic giam khi paid giam (dependency/halo)"
        else:
            cann_level = "MANH NEGATIVE  -- organic phu thuoc manh vao paid (halo effect)"
        print(f"  Level: {cann_level}")
    else:
        cann_ratio = np.nan
        print(f"  Cannibalization ratio: N/A (no paid difference)")

    # --- Step 6: Organic Dependency Safety Check ---
    merged['spend_change_pct'] = merged['paid_spend'].pct_change() * 100
    merged['organic_change_pct'] = merged['organic_installs'].pct_change() * 100

    decrease_weeks = merged[merged['spend_change_pct'] < -15].copy()
    n_decrease = len(decrease_weeks)

    print(f"\nOrganic Dependency Safety Check:")
    print(f"  Periods paid decreased >15%: {n_decrease}")

    if n_decrease > 0:
        # For each decrease week, check what organic did
        organic_increased = (decrease_weeks['organic_change_pct'] > 5).sum()
        organic_flat = ((decrease_weeks['organic_change_pct'] >= -5) & (decrease_weeks['organic_change_pct'] <= 5)).sum()
        organic_decreased = (decrease_weeks['organic_change_pct'] < -5).sum()
        avg_organic_change = decrease_weeks['organic_change_pct'].mean()

        print(f"  Organic increased (>5%): {organic_increased} times")
        print(f"  Organic flat (-5% to +5%): {organic_flat} times")
        print(f"  Organic decreased (<-5%): {organic_decreased} times")
        print(f"  Average organic change: {avg_organic_change:+.1f}%")

        if organic_increased > organic_decreased:
            dep_conclusion = "Organic TANG khi paid giam => Cannibalization"
        elif organic_decreased > organic_increased:
            dep_conclusion = "Organic GIAM khi paid giam => Dependency/Halo"
        else:
            dep_conclusion = "Organic KHONG phan ung ro => Independence"
        print(f"  Response pattern: {dep_conclusion}")

    # --- Final Conclusion ---
    print(f"\n{'-'*50}")

    # Determine conclusion based on multiple signals
    signals = []

    if not np.isnan(lag0_r):
        if lag0_r > 0.3:
            signals.append('halo')
        elif lag0_r < -0.3:
            signals.append('cannibalization')
        else:
            signals.append('independence')

    if not np.isnan(residual_corr):
        if residual_corr > 0.2:
            signals.append('halo')
        elif residual_corr < -0.2:
            signals.append('cannibalization')
        else:
            signals.append('independence')

    if not np.isnan(cann_ratio):
        if cann_ratio > 0.15:
            signals.append('cannibalization')
        elif cann_ratio < -0.15:
            signals.append('halo')
        else:
            signals.append('independence')

    if n_decrease > 0:
        if organic_increased > organic_decreased:
            signals.append('cannibalization')
        elif organic_decreased > organic_increased:
            signals.append('halo')
        else:
            signals.append('independence')

    from collections import Counter
    signal_counts = Counter(signals)
    dominant = signal_counts.most_common(1)[0] if signals else ('unknown', 0)

    conclusion_map = {
        'halo': 'Halo Effect  -- paid ads ho tro organic',
        'cannibalization': 'Cannibalization  -- paid ads an organic',
        'independence': 'Independence  -- paid va organic doc lap',
        'unknown': 'Khong du du lieu de ket luan'
    }

    total_signals = len(signals)
    if dominant[1] >= 3:
        confidence = "Cao"
    elif dominant[1] >= 2:
        confidence = "Trung binh"
    else:
        confidence = "Thap"

    print(f"  CONCLUSION: {conclusion_map[dominant[0]]}")
    print(f"  Confidence: {confidence} ({dominant[1]}/{total_signals} signals)")
    print(f"  Signal breakdown: {dict(signal_counts)}")

    # Return data for cross-reference
    return {
        'market': market,
        'weeks': n_weeks,
        'lag0_r': lag0_r,
        'lag1_r': corrs.get(1, np.nan),
        'lag2_r': corrs.get(2, np.nan),
        'residual_r': residual_corr,
        'cann_ratio': cann_ratio,
        'conclusion': dominant[0],
        'confidence': confidence,
        'channel_corrs': channel_corrs,
        'merged': merged
    }


if __name__ == '__main__':
    print("=" * 70)
    print("  UA ATTRIBUTION & CANNIBALIZATION ANALYSIS")
    print("  Mazii  -- Jan 2025 to Mar 2026")
    print("  Phan tich doc lap theo tung thi truong")
    print("=" * 70)

    results = {}
    for market in ['JP', 'VN', 'TW', 'ID']:
        try:
            results[market] = analyze_market(market)
        except Exception as e:
            print(f"\nERROR for {market}: {e}")
            import traceback
            traceback.print_exc()

    # Summary table (NOT cross-market comparison, just a reference)
    print(f"\n\n{'='*70}")
    print("  SUMMARY TABLE (tham khao, KHONG so sanh cross-market)")
    print(f"{'='*70}")
    print(f"{'Market':<8} {'Weeks':<7} {'Lag0 r':<10} {'Lag1 r':<10} {'Resid r':<10} {'Cann Ratio':<12} {'Conclusion':<20} {'Confidence'}")
    print("-" * 95)
    for m, r in results.items():
        lag0 = f"{r['lag0_r']:+.3f}" if not np.isnan(r['lag0_r']) else "N/A"
        lag1 = f"{r['lag1_r']:+.3f}" if not np.isnan(r['lag1_r']) else "N/A"
        resid = f"{r['residual_r']:+.3f}" if not np.isnan(r['residual_r']) else "N/A"
        cann = f"{r['cann_ratio']:+.3f}" if not np.isnan(r['cann_ratio']) else "N/A"
        print(f"{m:<8} {r['weeks']:<7} {lag0:<10} {lag1:<10} {resid:<10} {cann:<12} {r['conclusion']:<20} {r['confidence']}")
