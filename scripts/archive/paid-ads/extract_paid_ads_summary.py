"""
Extract Paid Ads summary for UA Report T1+T2/2026.
3 periods: Current (Jan-Feb 2026), PoP (Nov-Dec 2025), YoY (Jan-Feb 2025).
Outputs: per market, per channel, per platform — with all key metrics.
"""

import pandas as pd
import sys
import io
import warnings
warnings.filterwarnings('ignore')

# Force UTF-8 output on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# ── Period definitions ──────────────────────────────────────────────
PERIODS = {
    'Current (T1+T2/2026)': ('2026-01-01', '2026-02-28'),
    'PoP (T11+T12/2025)':   ('2025-11-01', '2025-12-31'),
    'YoY (T1+T2/2025)':     ('2025-01-01', '2025-02-28'),
}

# ── ASA campaign classification ─────────────────────────────────────
def classify_asa_campaign(name):
    """Classify ASA campaign by keyword type from campaign_name."""
    n = name.lower()
    if any(k in n for k in ['brand', '_brand']):
        return 'Brand'
    if any(k in n for k in ['competitor', 'competitors']):
        return 'Competitor'
    if any(k in n for k in ['jlpt']):
        return 'JLPT'
    if any(k in n for k in ['disco', 'discovery']):
        return 'Discovery'
    if any(k in n for k in ['category', 'generic', 'search match', 'searchresul', 'searchtab', 'search tab', 'max conversions']):
        return 'Category/Generic'
    # Remaining: treat as Category/Generic (general search campaigns)
    return 'Category/Generic'


def safe_div(a, b):
    """Safe division returning 0 when denominator is 0."""
    return a / b if b > 0 else 0


def format_number(n, decimals=0):
    """Format number with commas."""
    if decimals == 0:
        return f"{int(round(n)):,}"
    return f"{n:,.{decimals}f}"


def format_pct(n):
    """Format as percentage."""
    return f"{n:.2%}"


def format_currency(n, currency='VND'):
    """Format currency (VND = no decimal, USD = 2 decimal)."""
    if currency == 'VND':
        return f"{int(round(n)):,}"
    return f"{n:,.2f}"


# ── Load data ───────────────────────────────────────────────────────
print("=" * 80)
print("PAID ADS SUMMARY — T1+T2/2026 vs PoP vs YoY")
print("=" * 80)

# Main file
df_all = pd.read_csv('Raw Data/UA/Paid Ads/Cleaned/paid_ads_all_cleaned.csv')
df_all['date'] = pd.to_datetime(df_all['date'])
# Filter install type only
df_all = df_all[df_all['type'] == 'install'].copy()

# ASA file
df_asa = pd.read_csv('Raw Data/UA/Paid Ads/Cleaned/paid_ads_asa_cleaned.csv')
df_asa['date'] = pd.to_datetime(df_asa['date'])
df_asa = df_asa[df_asa['type'] == 'install'].copy()
df_asa['kw_type'] = df_asa['campaign_name'].apply(classify_asa_campaign)

print(f"\nLoaded all_cleaned: {len(df_all):,} rows (install only)")
print(f"Loaded asa_cleaned: {len(df_asa):,} rows (install only)")

# ── Focus markets (from KB: JP, VN, TW, ID, US + GLOBAL for Google) ──
FOCUS_MARKETS = ['JP', 'VN', 'TW', 'ID', 'US']


def filter_period(df, start, end):
    return df[(df['date'] >= start) & (df['date'] <= end)]


def agg_metrics(df):
    """Aggregate core metrics from raw data."""
    return {
        'spend': df['spend'].sum(),
        'impressions': df['impression'].sum(),
        'clicks': df['click'].sum(),
        'conversions': df['conversion'].sum(),
    }


def compute_derived(m):
    """Compute derived metrics from aggregated raw numbers."""
    m['cpi'] = safe_div(m['spend'], m['conversions'])
    m['ctr'] = safe_div(m['clicks'], m['impressions'])
    m['cr'] = safe_div(m['conversions'], m['clicks'])
    return m


def pct_change(current, previous):
    """Calculate percentage change."""
    if previous == 0:
        return None
    return (current - previous) / previous


def format_change(val):
    """Format a percentage change value."""
    if val is None:
        return "N/A"
    return f"{val:+.1%}"


# ══════════════════════════════════════════════════════════════════════
# SECTION 1: OVERALL SUMMARY (all markets combined)
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 1: OVERALL SUMMARY (All Markets)")
print("=" * 80)

for period_name, (start, end) in PERIODS.items():
    sub = filter_period(df_all, start, end)
    m = compute_derived(agg_metrics(sub))
    print(f"\n--- {period_name} ---")
    print(f"  Spend:       {format_number(m['spend'])} VND")
    print(f"  Impressions: {format_number(m['impressions'])}")
    print(f"  Clicks:      {format_number(m['clicks'])}")
    print(f"  Conversions: {format_number(m['conversions'])}")
    print(f"  CPI:         {format_number(m['cpi'])} VND")
    print(f"  CTR:         {format_pct(m['ctr'])}")
    print(f"  CR:          {format_pct(m['cr'])}")

# ══════════════════════════════════════════════════════════════════════
# SECTION 2: BY CHANNEL (all markets combined)
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 2: BY CHANNEL (All Markets)")
print("=" * 80)

channels = sorted(df_all['channel'].unique())

for ch in channels:
    print(f"\n{'─' * 60}")
    print(f"Channel: {ch.upper()}")
    print(f"{'─' * 60}")

    results = {}
    for period_name, (start, end) in PERIODS.items():
        sub = filter_period(df_all[df_all['channel'] == ch], start, end)
        results[period_name] = compute_derived(agg_metrics(sub))

    # Print comparison table
    pnames = list(PERIODS.keys())
    header = f"{'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
    print(header)
    print("-" * len(header))

    for metric, fmt_fn in [
        ('spend', lambda x: format_number(x)),
        ('impressions', lambda x: format_number(x)),
        ('clicks', lambda x: format_number(x)),
        ('conversions', lambda x: format_number(x)),
        ('cpi', lambda x: format_number(x)),
        ('ctr', lambda x: format_pct(x)),
        ('cr', lambda x: format_pct(x)),
    ]:
        c = results[pnames[0]][metric]
        p = results[pnames[1]][metric]
        y = results[pnames[2]][metric]
        pop_chg = format_change(pct_change(c, p))
        yoy_chg = format_change(pct_change(c, y))
        print(f"{metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")

# ══════════════════════════════════════════════════════════════════════
# SECTION 3: BY MARKET × CHANNEL × PLATFORM
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 3: PER MARKET BREAKDOWN")
print("=" * 80)

for mkt in FOCUS_MARKETS:
    print(f"\n{'━' * 80}")
    print(f"  MARKET: {mkt}")
    print(f"{'━' * 80}")

    df_mkt = df_all[df_all['market'] == mkt]

    # Market total
    print(f"\n  ── Market Total ──")
    results = {}
    for period_name, (start, end) in PERIODS.items():
        sub = filter_period(df_mkt, start, end)
        results[period_name] = compute_derived(agg_metrics(sub))

    pnames = list(PERIODS.keys())
    header = f"  {'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
    print(header)
    print("  " + "-" * (len(header) - 2))

    for metric, fmt_fn in [
        ('spend', lambda x: format_number(x)),
        ('impressions', lambda x: format_number(x)),
        ('clicks', lambda x: format_number(x)),
        ('conversions', lambda x: format_number(x)),
        ('cpi', lambda x: format_number(x)),
        ('ctr', lambda x: format_pct(x)),
        ('cr', lambda x: format_pct(x)),
    ]:
        c = results[pnames[0]][metric]
        p = results[pnames[1]][metric]
        y = results[pnames[2]][metric]
        pop_chg = format_change(pct_change(c, p))
        yoy_chg = format_change(pct_change(c, y))
        print(f"  {metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")

    # Per channel in this market
    mkt_channels = sorted(df_mkt['channel'].unique())
    for ch in mkt_channels:
        df_ch = df_mkt[df_mkt['channel'] == ch]
        platforms = sorted(df_ch['platform'].unique())

        print(f"\n  ── {ch.upper()} ──")

        results = {}
        for period_name, (start, end) in PERIODS.items():
            sub = filter_period(df_ch, start, end)
            results[period_name] = compute_derived(agg_metrics(sub))

        header = f"  {'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
        print(header)
        print("  " + "-" * (len(header) - 2))

        for metric, fmt_fn in [
            ('spend', lambda x: format_number(x)),
            ('impressions', lambda x: format_number(x)),
            ('clicks', lambda x: format_number(x)),
            ('conversions', lambda x: format_number(x)),
            ('cpi', lambda x: format_number(x)),
            ('ctr', lambda x: format_pct(x)),
            ('cr', lambda x: format_pct(x)),
        ]:
            c = results[pnames[0]][metric]
            p = results[pnames[1]][metric]
            y = results[pnames[2]][metric]
            pop_chg = format_change(pct_change(c, p))
            yoy_chg = format_change(pct_change(c, y))
            print(f"  {metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")

        # Platform breakdown if multiple
        if len(platforms) > 1:
            for plat in platforms:
                df_plat = df_ch[df_ch['platform'] == plat]
                print(f"\n    ── {ch.upper()} / {plat} ──")

                results = {}
                for period_name, (start, end) in PERIODS.items():
                    sub = filter_period(df_plat, start, end)
                    results[period_name] = compute_derived(agg_metrics(sub))

                header = f"    {'Metric':<16} | {'Current':>14} | {'PoP':>14} | {'PoP Δ':>8} | {'YoY':>14} | {'YoY Δ':>8}"
                print(header)
                print("    " + "-" * (len(header) - 4))

                for metric, fmt_fn in [
                    ('spend', lambda x: format_number(x)),
                    ('impressions', lambda x: format_number(x)),
                    ('clicks', lambda x: format_number(x)),
                    ('conversions', lambda x: format_number(x)),
                    ('cpi', lambda x: format_number(x)),
                    ('ctr', lambda x: format_pct(x)),
                    ('cr', lambda x: format_pct(x)),
                ]:
                    c = results[pnames[0]][metric]
                    p = results[pnames[1]][metric]
                    y = results[pnames[2]][metric]
                    pop_chg = format_change(pct_change(c, p))
                    yoy_chg = format_change(pct_change(c, y))
                    print(f"    {metric:<16} | {fmt_fn(c):>14} | {fmt_fn(p):>14} | {pop_chg:>8} | {fmt_fn(y):>14} | {yoy_chg:>8}")

# ══════════════════════════════════════════════════════════════════════
# SECTION 4: GOOGLE ADS — GLOBAL breakdown (market == 'GLOBAL')
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 4: GOOGLE ADS — GLOBAL (not market-assigned)")
print("=" * 80)

df_global = df_all[(df_all['market'] == 'GLOBAL') & (df_all['channel'] == 'google ads')]
if len(df_global) > 0:
    results = {}
    for period_name, (start, end) in PERIODS.items():
        sub = filter_period(df_global, start, end)
        results[period_name] = compute_derived(agg_metrics(sub))

    pnames = list(PERIODS.keys())
    header = f"{'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
    print(header)
    print("-" * len(header))

    for metric, fmt_fn in [
        ('spend', lambda x: format_number(x)),
        ('impressions', lambda x: format_number(x)),
        ('clicks', lambda x: format_number(x)),
        ('conversions', lambda x: format_number(x)),
        ('cpi', lambda x: format_number(x)),
        ('ctr', lambda x: format_pct(x)),
        ('cr', lambda x: format_pct(x)),
    ]:
        c = results[pnames[0]][metric]
        p = results[pnames[1]][metric]
        y = results[pnames[2]][metric]
        pop_chg = format_change(pct_change(c, p))
        yoy_chg = format_change(pct_change(c, y))
        print(f"{metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")
else:
    print("No GLOBAL Google Ads data found.")

# ══════════════════════════════════════════════════════════════════════
# SECTION 5: ASA CAMPAIGN TYPE BREAKDOWN (per market)
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 5: APPLE SEARCH ADS — CAMPAIGN TYPE BREAKDOWN")
print("=" * 80)

# Show classification mapping
print("\nCampaign classification:")
for _, row in df_asa[['campaign_name', 'kw_type']].drop_duplicates().sort_values(['kw_type', 'campaign_name']).iterrows():
    print(f"  [{row['kw_type']:<18}] {row['campaign_name']}")

asa_markets = [m for m in FOCUS_MARKETS if m in df_asa['market'].unique()]

for mkt in asa_markets:
    print(f"\n{'━' * 80}")
    print(f"  ASA — MARKET: {mkt}")
    print(f"{'━' * 80}")

    df_mkt_asa = df_asa[df_asa['market'] == mkt]
    kw_types = sorted(df_mkt_asa['kw_type'].unique())

    # Market ASA total
    print(f"\n  ── ASA Total ({mkt}) ──")
    results = {}
    pnames = list(PERIODS.keys())
    for period_name, (start, end) in PERIODS.items():
        sub = filter_period(df_mkt_asa, start, end)
        results[period_name] = compute_derived(agg_metrics(sub))

    header = f"  {'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
    print(header)
    print("  " + "-" * (len(header) - 2))

    for metric, fmt_fn in [
        ('spend', lambda x: format_number(x)),
        ('impressions', lambda x: format_number(x)),
        ('clicks', lambda x: format_number(x)),
        ('conversions', lambda x: format_number(x)),
        ('cpi', lambda x: format_number(x)),
        ('ctr', lambda x: format_pct(x)),
        ('cr', lambda x: format_pct(x)),
    ]:
        c = results[pnames[0]][metric]
        p = results[pnames[1]][metric]
        y = results[pnames[2]][metric]
        pop_chg = format_change(pct_change(c, p))
        yoy_chg = format_change(pct_change(c, y))
        print(f"  {metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")

    # Per keyword type
    for kw in kw_types:
        df_kw = df_mkt_asa[df_mkt_asa['kw_type'] == kw]
        print(f"\n  ── {kw} ──")

        results = {}
        for period_name, (start, end) in PERIODS.items():
            sub = filter_period(df_kw, start, end)
            results[period_name] = compute_derived(agg_metrics(sub))

        header = f"  {'Metric':<16} | {'Current':>16} | {'PoP':>16} | {'PoP Δ':>8} | {'YoY':>16} | {'YoY Δ':>8}"
        print(header)
        print("  " + "-" * (len(header) - 2))

        for metric, fmt_fn in [
            ('spend', lambda x: format_number(x)),
            ('impressions', lambda x: format_number(x)),
            ('clicks', lambda x: format_number(x)),
            ('conversions', lambda x: format_number(x)),
            ('cpi', lambda x: format_number(x)),
            ('ctr', lambda x: format_pct(x)),
            ('cr', lambda x: format_pct(x)),
        ]:
            c = results[pnames[0]][metric]
            p = results[pnames[1]][metric]
            y = results[pnames[2]][metric]
            pop_chg = format_change(pct_change(c, p))
            yoy_chg = format_change(pct_change(c, y))
            print(f"  {metric:<16} | {fmt_fn(c):>16} | {fmt_fn(p):>16} | {pop_chg:>8} | {fmt_fn(y):>16} | {yoy_chg:>8}")

# ══════════════════════════════════════════════════════════════════════
# SECTION 6: SPEND SHARE BY CHANNEL × MARKET (Current period)
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 6: SPEND ALLOCATION — Current Period (T1+T2/2026)")
print("=" * 80)

start, end = PERIODS['Current (T1+T2/2026)']
df_curr = filter_period(df_all, start, end)
total_spend = df_curr['spend'].sum()

print(f"\nTotal Spend: {format_number(total_spend)} VND")

# By channel
print("\n── By Channel ──")
ch_spend = df_curr.groupby('channel')['spend'].sum().sort_values(ascending=False)
for ch, sp in ch_spend.items():
    share = sp / total_spend if total_spend > 0 else 0
    print(f"  {ch:<25} {format_number(sp):>16} VND  ({share:.1%})")

# By market
print("\n── By Market ──")
mkt_spend = df_curr.groupby('market')['spend'].sum().sort_values(ascending=False)
for mkt, sp in mkt_spend.items():
    share = sp / total_spend if total_spend > 0 else 0
    print(f"  {mkt:<25} {format_number(sp):>16} VND  ({share:.1%})")

# By channel × market
print("\n── By Channel × Market ──")
pivot = df_curr.pivot_table(values='spend', index='market', columns='channel', aggfunc='sum', fill_value=0)
pivot['Total'] = pivot.sum(axis=1)
pivot = pivot.sort_values('Total', ascending=False)
# Print header
ch_cols = [c for c in pivot.columns if c != 'Total']
header = f"  {'Market':<8}"
for c in ch_cols:
    header += f" | {c[:16]:>16}"
header += f" | {'Total':>16}"
print(header)
print("  " + "-" * (len(header) - 2))
for mkt in pivot.index:
    row = f"  {mkt:<8}"
    for c in ch_cols:
        row += f" | {format_number(pivot.loc[mkt, c]):>16}"
    row += f" | {format_number(pivot.loc[mkt, 'Total']):>16}"
    print(row)

# ══════════════════════════════════════════════════════════════════════
# SECTION 7: MONTHLY TREND (Current period — Jan vs Feb 2026)
# ══════════════════════════════════════════════════════════════════════
print("\n" + "=" * 80)
print("SECTION 7: MONTHLY TREND — Jan 2026 vs Feb 2026")
print("=" * 80)

for mkt in FOCUS_MARKETS + ['GLOBAL']:
    df_mkt_trend = df_all[df_all['market'] == mkt]
    jan = filter_period(df_mkt_trend, '2026-01-01', '2026-01-31')
    feb = filter_period(df_mkt_trend, '2026-02-01', '2026-02-28')

    if len(jan) == 0 and len(feb) == 0:
        continue

    jan_m = compute_derived(agg_metrics(jan))
    feb_m = compute_derived(agg_metrics(feb))

    print(f"\n── {mkt} ──")
    header = f"  {'Metric':<16} | {'Jan 2026':>14} | {'Feb 2026':>14} | {'Δ':>8}"
    print(header)
    print("  " + "-" * (len(header) - 2))

    for metric, fmt_fn in [
        ('spend', lambda x: format_number(x)),
        ('impressions', lambda x: format_number(x)),
        ('clicks', lambda x: format_number(x)),
        ('conversions', lambda x: format_number(x)),
        ('cpi', lambda x: format_number(x)),
        ('ctr', lambda x: format_pct(x)),
        ('cr', lambda x: format_pct(x)),
    ]:
        j = jan_m[metric]
        f = feb_m[metric]
        chg = format_change(pct_change(f, j))
        print(f"  {metric:<16} | {fmt_fn(j):>14} | {fmt_fn(f):>14} | {chg:>8}")

print("\n" + "=" * 80)
print("END OF REPORT")
print("=" * 80)
