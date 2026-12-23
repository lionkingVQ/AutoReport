"""
Extract Play Console organic funnel data for all markets.
Outputs: Store funnel per market (monthly T1-T3/2025 + T1-T3/2026 + YoY),
         Traffic source split T3/2026, Top 5 keywords T3/2026 per market.
"""
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

BASE = r"d:\Mazii Project\Mazii_MKT\Raw Data\UA\ASO\Play Console"
MARKETS = ['JP', 'TW', 'VN', 'ID', 'US']
TRAFFIC_TYPES = {
    'Search': 'PPV+Install_Adr_Search_Daily_2025_Q1-2026.csv',
    'Explore': 'PPV+Install_Adr_Explore_Daily_2025_Q1-2026.csv',
    'Ads': 'PPV+Install_Adr_Ads_Daily_2025_Q1-2026.csv',
}
UTM_FILES = {
    'UTM_FB': 'PPV+Install_Adr_UTM_FB_Daily_2025_Q1-2026.csv',
    'UTM_Google': 'PPV+Install_Adr_UTM_Google_Daily_2025_Q1-2026.csv',
    'UTM_Insta': 'PPV+Install_Adr_UTM_Insta_Daily_2025_Q1-2026.csv',
    'UTM_Other': 'PPV+Install_Adr_UTM_Other_Daily_2025_Q1-2026.csv',
    'UTM_Unassigned': 'PPV+Install_Adr_UTM_Unassigned_Daily_2025_Q1-2026.csv',
    'UTM_mazii_indo': 'PPV+Install_Adr_UTM_mazii_indo_Daily_2025_Q1-2026.csv',
}

# Vietnamese month mapping
VN_MONTHS = {
    'thg 1': '01', 'thg 2': '02', 'thg 3': '03', 'thg 4': '04',
    'thg 5': '05', 'thg 6': '06', 'thg 7': '07', 'thg 8': '08',
    'thg 9': '09', 'thg 10': '10', 'thg 11': '11', 'thg 12': '12',
}

def parse_vn_date(date_str):
    """Parse Vietnamese date format like '1 thg 1, 2025' -> datetime"""
    date_str = str(date_str).strip().strip('"')
    for vn, num in sorted(VN_MONTHS.items(), key=lambda x: -len(x[0])):
        if vn in date_str:
            # Format: "day thg X, year"
            parts = date_str.replace(',', '').split()
            day = parts[0]
            year = parts[-1]
            return pd.Timestamp(f"{year}-{num}-{day.zfill(2)}")
    return pd.NaT

def parse_vn_number(val):
    """Parse Vietnamese number format: '1.315' = 1315, '23,31%' -> ignore"""
    if pd.isna(val):
        return 0
    val = str(val).strip().strip('"')
    if '%' in val:
        return 0  # Skip percentage columns
    # Vietnamese uses . as thousands separator
    val = val.replace('.', '')
    try:
        return int(val)
    except ValueError:
        return 0

def parse_vn_pct(val):
    """Parse Vietnamese percentage: '23,31%' -> 23.31"""
    if pd.isna(val):
        return None
    val = str(val).strip().strip('"')
    if '%' not in val:
        return None
    val = val.replace('%', '').replace(',', '.').strip()
    if val.startswith('+'):
        val = val[1:]
    try:
        return float(val)
    except ValueError:
        return None

def load_store_data(market):
    """Load Store daily data for a market."""
    fname = f"PPV+Install_Adr_Store_{market}_Daily_2025_Q1-2026.csv"
    fpath = os.path.join(BASE, 'Store', fname)
    df = pd.read_csv(fpath, encoding='utf-8')

    cols = df.columns.tolist()
    # cols[0] = Date, cols[1] = Visitors, cols[2] = Installs, cols[3] = CR
    df['date'] = df[cols[0]].apply(parse_vn_date)
    df['visitors'] = df[cols[1]].apply(parse_vn_number)
    df['installs'] = df[cols[2]].apply(parse_vn_number)
    df['cr_pct'] = df[cols[3]].apply(parse_vn_pct)
    # Peer avg CR
    if len(cols) > 4:
        df['peer_avg_cr'] = df[cols[4]].apply(parse_vn_pct)

    df = df[df['date'].notna()].copy()
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df

def load_traffic_data(traffic_type, fpath):
    """Load TrafficType daily data."""
    df = pd.read_csv(fpath, encoding='utf-8')
    cols = df.columns.tolist()
    df['date'] = df[cols[0]].apply(parse_vn_date)
    df['visitors'] = df[cols[1]].apply(parse_vn_number)
    df['installs'] = df[cols[2]].apply(parse_vn_number)
    df['cr_pct'] = df[cols[3]].apply(parse_vn_pct)
    df = df[df['date'].notna()].copy()
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['source'] = traffic_type
    return df

def load_keyword_total(market):
    """Load Keyword Total data for a market (aggregated over entire period)."""
    fname = f"PPV+Install_Adr_KW_{market}_Total_2025_Q1-2026.csv"
    fpath = os.path.join(BASE, 'Keyword', fname)
    df = pd.read_csv(fpath, encoding='utf-8')
    cols = df.columns.tolist()
    # cols[0] = keyword, cols[1] = visitors, cols[3] = installs
    records = []
    for _, row in df.iterrows():
        kw = str(row[cols[0]]).strip()
        visitors = parse_vn_number(row[cols[1]])
        installs = parse_vn_number(row[cols[3]])
        cr = parse_vn_pct(row[cols[5]]) if len(cols) > 5 else None
        records.append({'keyword': kw, 'visitors': visitors, 'installs': installs, 'cr_pct': cr})
    return pd.DataFrame(records)

def load_keyword_daily(market):
    """Load Keyword Daily data (all keywords aggregate) for a market."""
    fname = f"PPV+Install_Adr_KW_{market}_Daily_2025_Q1-2026.csv"
    fpath = os.path.join(BASE, 'Keyword', fname)
    df = pd.read_csv(fpath, encoding='utf-8')
    cols = df.columns.tolist()
    df['date'] = df[cols[0]].apply(parse_vn_date)
    df['visitors'] = df[cols[1]].apply(parse_vn_number)
    df['installs'] = df[cols[2]].apply(parse_vn_number)
    df = df[df['date'].notna()].copy()
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    return df

def fmt_num(n):
    """Format number with comma separator."""
    if pd.isna(n) or n == 0:
        return '0'
    return f"{int(n):,}"

def fmt_pct(p):
    """Format percentage."""
    if p is None or pd.isna(p):
        return 'N/A'
    return f"{p:.2f}%"

def fmt_delta(current, previous):
    """Format YoY delta as percentage change."""
    if previous == 0 or pd.isna(previous) or pd.isna(current):
        return 'N/A'
    delta = (current - previous) / previous * 100
    sign = '+' if delta > 0 else ''
    return f"{sign}{delta:.1f}%"

# ============================================================
# PART 1: Store Funnel Per Market
# ============================================================
print("=" * 80)
print("PLAY CONSOLE ORGANIC FUNNEL ANALYSIS")
print("Period: T1-T3/2025 vs T1-T3/2026 | All Markets | Android")
print("=" * 80)

all_store_data = {}
for market in MARKETS:
    df = load_store_data(market)
    all_store_data[market] = df

# Also load Total
df_total = load_store_data('Total')
all_store_data['Total'] = df_total

for market in MARKETS + ['Total']:
    df = all_store_data[market]

    print(f"\n{'─' * 70}")
    print(f"  {market} Android Organic Funnel (Store Listing)")
    print(f"{'─' * 70}")

    # Monthly aggregation
    monthly = df.groupby(['year', 'month']).agg(
        visitors=('visitors', 'sum'),
        installs=('installs', 'sum'),
        days=('date', 'count')
    ).reset_index()
    monthly['cr'] = (monthly['installs'] / monthly['visitors'] * 100).round(2)

    # Also get peer avg CR (monthly average of daily peer CR)
    peer_monthly = df.groupby(['year', 'month']).agg(
        peer_cr=('peer_avg_cr', 'mean')
    ).reset_index() if 'peer_avg_cr' in df.columns else None

    # Filter T1-T3 for 2025 and 2026
    rows_2026 = monthly[(monthly['year'] == 2026) & (monthly['month'].isin([1,2,3]))].sort_values('month')
    rows_2025 = monthly[(monthly['year'] == 2025) & (monthly['month'].isin([1,2,3]))].sort_values('month')

    month_labels = {1: 'T1', 2: 'T2', 3: 'T3'}

    # Print header
    print(f"  {'Month':<10} {'Visitors':>12} {'Installs':>12} {'Install CR':>12} {'Peer Avg CR':>14} {'vs YoY Visitors':>16} {'vs YoY Installs':>16} {'vs YoY CR':>12}")
    print(f"  {'─'*10} {'─'*12} {'─'*12} {'─'*12} {'─'*14} {'─'*16} {'─'*16} {'─'*12}")

    # 2026 rows with YoY comparison
    for _, r26 in rows_2026.iterrows():
        m = int(r26['month'])
        label = f"{month_labels[m]}/2026"

        # Find matching 2025
        r25_match = rows_2025[rows_2025['month'] == m]
        if len(r25_match) > 0:
            r25 = r25_match.iloc[0]
            yoy_v = fmt_delta(r26['visitors'], r25['visitors'])
            yoy_i = fmt_delta(r26['installs'], r25['installs'])
            yoy_cr = fmt_delta(r26['cr'], r25['cr'])
        else:
            yoy_v = yoy_i = yoy_cr = 'N/A'

        # Peer CR
        peer_cr_str = 'N/A'
        if peer_monthly is not None:
            peer_row = peer_monthly[(peer_monthly['year'] == 2026) & (peer_monthly['month'] == m)]
            if len(peer_row) > 0 and pd.notna(peer_row.iloc[0]['peer_cr']):
                peer_cr_str = fmt_pct(peer_row.iloc[0]['peer_cr'])

        print(f"  {label:<10} {fmt_num(r26['visitors']):>12} {fmt_num(r26['installs']):>12} {fmt_pct(r26['cr']):>12} {peer_cr_str:>14} {yoy_v:>16} {yoy_i:>16} {yoy_cr:>12}")

    print(f"  {'─'*10} {'─'*12} {'─'*12} {'─'*12} {'─'*14} {'─'*16} {'─'*16} {'─'*12}")

    # 2025 baseline rows
    for _, r25 in rows_2025.iterrows():
        m = int(r25['month'])
        label = f"{month_labels[m]}/2025"

        peer_cr_str = 'N/A'
        if peer_monthly is not None:
            peer_row = peer_monthly[(peer_monthly['year'] == 2025) & (peer_monthly['month'] == m)]
            if len(peer_row) > 0 and pd.notna(peer_row.iloc[0]['peer_cr']):
                peer_cr_str = fmt_pct(peer_row.iloc[0]['peer_cr'])

        print(f"  {label:<10} {fmt_num(r25['visitors']):>12} {fmt_num(r25['installs']):>12} {fmt_pct(r25['cr']):>12} {peer_cr_str:>14} {'(baseline)':>16} {'(baseline)':>16} {'(baseline)':>12}")

    # Q1 totals
    q1_2026 = rows_2026.agg({'visitors': 'sum', 'installs': 'sum'})
    q1_2025 = rows_2025.agg({'visitors': 'sum', 'installs': 'sum'})
    cr_q1_2026 = q1_2026['installs'] / q1_2026['visitors'] * 100 if q1_2026['visitors'] > 0 else 0
    cr_q1_2025 = q1_2025['installs'] / q1_2025['visitors'] * 100 if q1_2025['visitors'] > 0 else 0

    print(f"\n  Q1 Summary:")
    print(f"    Q1/2026: {fmt_num(q1_2026['visitors'])} visitors, {fmt_num(q1_2026['installs'])} installs, CR {fmt_pct(cr_q1_2026)}")
    print(f"    Q1/2025: {fmt_num(q1_2025['visitors'])} visitors, {fmt_num(q1_2025['installs'])} installs, CR {fmt_pct(cr_q1_2025)}")
    print(f"    YoY:     Visitors {fmt_delta(q1_2026['visitors'], q1_2025['visitors'])}, Installs {fmt_delta(q1_2026['installs'], q1_2025['installs'])}, CR {fmt_delta(cr_q1_2026, cr_q1_2025)}")


# ============================================================
# PART 2: Traffic Source Split (Global, T1-T3/2026)
# ============================================================
print(f"\n\n{'=' * 80}")
print("TRAFFIC SOURCE ANALYSIS (Global — All Markets Combined)")
print("=" * 80)

all_traffic = []

# Load Search, Explore, Ads
for src_name, fname in TRAFFIC_TYPES.items():
    fpath = os.path.join(BASE, 'TrafficType', fname)
    tdf = load_traffic_data(src_name, fpath)
    all_traffic.append(tdf)

# Load UTMs
for src_name, fname in UTM_FILES.items():
    fpath = os.path.join(BASE, 'UTM', fname)
    tdf = load_traffic_data(src_name, fpath)
    all_traffic.append(tdf)

traffic_df = pd.concat(all_traffic, ignore_index=True)

# Monthly traffic by source for T1-T3/2026
for month_num in [1, 2, 3]:
    label = f"T{month_num}/2026"
    print(f"\n  {label} Traffic Source Split:")
    print(f"  {'Source':<20} {'Visitors':>12} {'Installs':>12} {'CR':>10} {'Share (V)':>10} {'Share (I)':>10}")
    print(f"  {'─'*20} {'─'*12} {'─'*12} {'─'*10} {'─'*10} {'─'*10}")

    month_data = traffic_df[(traffic_df['year'] == 2026) & (traffic_df['month'] == month_num)]
    src_agg = month_data.groupby('source').agg(
        visitors=('visitors', 'sum'),
        installs=('installs', 'sum')
    ).reset_index()
    src_agg['cr'] = (src_agg['installs'] / src_agg['visitors'] * 100).round(2)
    total_v = src_agg['visitors'].sum()
    total_i = src_agg['installs'].sum()
    src_agg['share_v'] = (src_agg['visitors'] / total_v * 100).round(1) if total_v > 0 else 0
    src_agg['share_i'] = (src_agg['installs'] / total_i * 100).round(1) if total_i > 0 else 0
    src_agg = src_agg.sort_values('visitors', ascending=False)

    for _, r in src_agg.iterrows():
        print(f"  {r['source']:<20} {fmt_num(r['visitors']):>12} {fmt_num(r['installs']):>12} {fmt_pct(r['cr']):>10} {r['share_v']:>9.1f}% {r['share_i']:>9.1f}%")
    print(f"  {'TOTAL':<20} {fmt_num(total_v):>12} {fmt_num(total_i):>12} {fmt_pct(total_i/total_v*100 if total_v>0 else 0):>10}")

# YoY comparison for main sources
print(f"\n  Traffic Source YoY (Q1 Total: 2026 vs 2025):")
print(f"  {'Source':<20} {'2026 V':>10} {'2025 V':>10} {'YoY V':>10} {'2026 I':>10} {'2025 I':>10} {'YoY I':>10}")
print(f"  {'─'*20} {'─'*10} {'─'*10} {'─'*10} {'─'*10} {'─'*10} {'─'*10}")

for src_name in ['Search', 'Explore', 'Ads']:
    src_data = traffic_df[traffic_df['source'] == src_name]
    q1_26 = src_data[(src_data['year'] == 2026) & (src_data['month'].isin([1,2,3]))].agg({'visitors': 'sum', 'installs': 'sum'})
    q1_25 = src_data[(src_data['year'] == 2025) & (src_data['month'].isin([1,2,3]))].agg({'visitors': 'sum', 'installs': 'sum'})
    print(f"  {src_name:<20} {fmt_num(q1_26['visitors']):>10} {fmt_num(q1_25['visitors']):>10} {fmt_delta(q1_26['visitors'], q1_25['visitors']):>10} {fmt_num(q1_26['installs']):>10} {fmt_num(q1_25['installs']):>10} {fmt_delta(q1_26['installs'], q1_25['installs']):>10}")

# UTM combined
utm_sources = [s for s in traffic_df['source'].unique() if s.startswith('UTM')]
utmdf = traffic_df[traffic_df['source'].isin(utm_sources)]
q1_26_utm = utmdf[(utmdf['year'] == 2026) & (utmdf['month'].isin([1,2,3]))].agg({'visitors': 'sum', 'installs': 'sum'})
q1_25_utm = utmdf[(utmdf['year'] == 2025) & (utmdf['month'].isin([1,2,3]))].agg({'visitors': 'sum', 'installs': 'sum'})
print(f"  {'UTM (all)':<20} {fmt_num(q1_26_utm['visitors']):>10} {fmt_num(q1_25_utm['visitors']):>10} {fmt_delta(q1_26_utm['visitors'], q1_25_utm['visitors']):>10} {fmt_num(q1_26_utm['installs']):>10} {fmt_num(q1_25_utm['installs']):>10} {fmt_delta(q1_26_utm['installs'], q1_25_utm['installs']):>10}")


# ============================================================
# PART 3: Search Keywords Per Market
# ============================================================
print(f"\n\n{'=' * 80}")
print("KEYWORD ANALYSIS PER MARKET (Total Period — Keyword Total files)")
print("Note: Keyword Total covers entire data period (Q1/2025 — Q1/2026)")
print("=" * 80)

for market in MARKETS:
    kw_df = load_keyword_total(market)
    # Remove "Tất cả các cụm từ tìm kiếm" (all keywords) and "Khác" (other)
    kw_filtered = kw_df[~kw_df['keyword'].isin(['Tất cả các cụm từ tìm kiếm'])].copy()
    top10 = kw_filtered.nlargest(10, 'visitors')

    print(f"\n  {market} — Top 10 Keywords (by Store Visitors):")
    print(f"  {'#':<4} {'Keyword':<35} {'Visitors':>12} {'Installs':>10} {'CR':>10}")
    print(f"  {'─'*4} {'─'*35} {'─'*12} {'─'*10} {'─'*10}")

    for i, (_, r) in enumerate(top10.iterrows(), 1):
        cr = r['installs'] / r['visitors'] * 100 if r['visitors'] > 0 else 0
        print(f"  {i:<4} {r['keyword']:<35} {fmt_num(r['visitors']):>12} {fmt_num(r['installs']):>10} {fmt_pct(cr):>10}")

    # Total keyword search volume
    all_kw = kw_df[kw_df['keyword'] == 'Tất cả các cụm từ tìm kiếm']
    if len(all_kw) > 0:
        total_v = all_kw.iloc[0]['visitors']
        total_i = all_kw.iloc[0]['installs']
        print(f"  {'':4} {'ALL KEYWORDS':<35} {fmt_num(total_v):>12} {fmt_num(total_i):>10} {fmt_pct(total_i/total_v*100 if total_v>0 else 0):>10}")

# ============================================================
# PART 3b: Search Keyword Monthly Trend Per Market (T3/2026 vs T3/2025)
# ============================================================
print(f"\n\n{'=' * 80}")
print("KEYWORD SEARCH VOLUME MONTHLY TREND (All Keywords Aggregate)")
print("=" * 80)

print(f"\n  {'Market':<8} {'T3/2026 V':>12} {'T3/2026 I':>12} {'T3/2026 CR':>12} {'T3/2025 V':>12} {'T3/2025 I':>12} {'T3/2025 CR':>12} {'YoY V':>10} {'YoY I':>10}")
print(f"  {'─'*8} {'─'*12} {'─'*12} {'─'*12} {'─'*12} {'─'*12} {'─'*12} {'─'*10} {'─'*10}")

for market in MARKETS:
    kw_daily = load_keyword_daily(market)

    t3_26 = kw_daily[(kw_daily['year'] == 2026) & (kw_daily['month'] == 3)]
    t3_25 = kw_daily[(kw_daily['year'] == 2025) & (kw_daily['month'] == 3)]

    v26 = t3_26['visitors'].sum()
    i26 = t3_26['installs'].sum()
    cr26 = i26 / v26 * 100 if v26 > 0 else 0

    v25 = t3_25['visitors'].sum()
    i25 = t3_25['installs'].sum()
    cr25 = i25 / v25 * 100 if v25 > 0 else 0

    print(f"  {market:<8} {fmt_num(v26):>12} {fmt_num(i26):>12} {fmt_pct(cr26):>12} {fmt_num(v25):>12} {fmt_num(i25):>12} {fmt_pct(cr25):>12} {fmt_delta(v26, v25):>10} {fmt_delta(i26, i25):>10}")


# ============================================================
# PART 4: Organic Health Scorecard Summary
# ============================================================
print(f"\n\n{'=' * 80}")
print("ORGANIC HEALTH SCORECARD SUMMARY — Dimension 3 Inputs")
print("=" * 80)

print(f"\n  Per-Market Q1/2026 Overview:")
print(f"  {'Market':<8} {'Q1 Visitors':>14} {'Q1 Installs':>14} {'Q1 CR':>10} {'YoY V':>10} {'YoY I':>10} {'YoY CR':>10} {'vs Peer CR':>12}")
print(f"  {'─'*8} {'─'*14} {'─'*14} {'─'*10} {'─'*10} {'─'*10} {'─'*10} {'─'*12}")

for market in MARKETS + ['Total']:
    df = all_store_data[market]

    q1_26 = df[(df['year'] == 2026) & (df['month'].isin([1,2,3]))]
    q1_25 = df[(df['year'] == 2025) & (df['month'].isin([1,2,3]))]

    v26 = q1_26['visitors'].sum()
    i26 = q1_26['installs'].sum()
    cr26 = i26 / v26 * 100 if v26 > 0 else 0

    v25 = q1_25['visitors'].sum()
    i25 = q1_25['installs'].sum()
    cr25 = i25 / v25 * 100 if v25 > 0 else 0

    # Peer CR average for Q1/2026
    peer_cr_str = 'N/A'
    if 'peer_avg_cr' in df.columns:
        peer_cr = q1_26['peer_avg_cr'].mean()
        if pd.notna(peer_cr):
            peer_cr_str = fmt_pct(peer_cr)
            # Gap
            gap = cr26 - peer_cr
            sign = '+' if gap > 0 else ''
            peer_cr_str = f"{fmt_pct(peer_cr)} ({sign}{gap:.1f}pp)"

    label = market if market != 'Total' else 'TOTAL'
    print(f"  {label:<8} {fmt_num(v26):>14} {fmt_num(i26):>14} {fmt_pct(cr26):>10} {fmt_delta(v26, v25):>10} {fmt_delta(i26, i25):>10} {fmt_delta(cr26, cr25):>10} {peer_cr_str:>12}")

print(f"\n{'=' * 80}")
print("END OF REPORT")
print("=" * 80)
