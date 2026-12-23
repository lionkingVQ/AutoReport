"""
Paid Ads Analysis - T3/2026 vs T2/2026 (PoP) vs T3/2025 (YoY)
All markets, all channels.
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

pd.set_option('display.max_columns', 30)
pd.set_option('display.width', 220)
pd.set_option('display.max_rows', 200)
pd.set_option('display.float_format', lambda x: f'{x:,.1f}' if abs(x) >= 1 else f'{x:.4f}')

# Load data
t3_26 = pd.read_csv('d:/mazii-strategy/Raw Data/_filtered/paid_ads_2026-03.csv')
t2_26 = pd.read_csv('d:/mazii-strategy/Raw Data/_filtered/paid_ads_2026-02.csv')
t3_25 = pd.read_csv('d:/mazii-strategy/Raw Data/_filtered/paid_ads_2025-03.csv')

for df in [t3_26, t2_26, t3_25]:
    df['date'] = pd.to_datetime(df['date'])
    for col in ['spend', 'impression', 'click', 'conversion']:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

def fmt_num(x, decimals=0):
    if pd.isna(x) or x == 0:
        return '0'
    if decimals == 0:
        return f'{x:,.0f}'
    return f'{x:,.{decimals}f}'

def fmt_pct(x):
    if pd.isna(x):
        return 'N/A'
    return f'{x:+.1f}%'

def pct_change(new, old):
    if old == 0:
        return np.nan
    return ((new - old) / old) * 100

SEP = "=" * 130

# ===================================================================
# SECTION 1: Monthly Aggregates by Market x Channel (install only)
# ===================================================================
print(SEP)
print("SECTION 1: MONTHLY AGGREGATES BY MARKET x CHANNEL (type=install only)")
print(SEP)

def aggregate_install(df):
    inst = df[df['type'] == 'install'].copy()
    agg = inst.groupby(['market', 'channel']).agg(
        spend=('spend', 'sum'),
        conversions=('conversion', 'sum'),
        impressions=('impression', 'sum'),
        clicks=('click', 'sum'),
    ).reset_index()
    agg['CPI'] = agg.apply(lambda r: r['spend'] / r['conversions'] if r['conversions'] > 0 else np.nan, axis=1)
    agg['CTR'] = agg.apply(lambda r: (r['clicks'] / r['impressions'] * 100) if r['impressions'] > 0 else np.nan, axis=1)
    agg['CR'] = agg.apply(lambda r: (r['conversions'] / r['clicks'] * 100) if r['clicks'] > 0 else np.nan, axis=1)
    return agg

agg_t3_26 = aggregate_install(t3_26)
agg_t2_26 = aggregate_install(t2_26)
agg_t3_25 = aggregate_install(t3_25)

print(f"\n{'Market':<6} | {'Channel':<18} | {'Spend (VND)':>12} | {'Conversions':>11} | {'Impressions':>11} | {'Clicks':>10} | {'CPI':>8} | {'CTR%':>7} | {'CR%':>6}")
print("-" * 115)
for _, r in agg_t3_26.sort_values(['market', 'channel']).iterrows():
    cpi_s = fmt_num(r['CPI']) if pd.notna(r['CPI']) else 'N/A'
    ctr_s = f"{r['CTR']:.2f}%" if pd.notna(r['CTR']) else 'N/A'
    cr_s = f"{r['CR']:.1f}%" if pd.notna(r['CR']) else 'N/A'
    print(f"{r['market']:<6} | {r['channel']:<18} | {fmt_num(r['spend']):>12} | {fmt_num(r['conversions']):>11} | {fmt_num(r['impressions']):>11} | {fmt_num(r['clicks']):>10} | {cpi_s:>8} | {ctr_s:>7} | {cr_s:>6}")

# Market totals
print(f"\n--- Market Totals (T3/2026, install only) ---")
mkt_totals_t3 = agg_t3_26.groupby('market').agg(
    spend=('spend', 'sum'), conversions=('conversions', 'sum'),
    impressions=('impressions', 'sum'), clicks=('clicks', 'sum')
).reset_index()
mkt_totals_t3['CPI'] = mkt_totals_t3['spend'] / mkt_totals_t3['conversions'].replace(0, np.nan)
mkt_totals_t3['CTR'] = mkt_totals_t3['clicks'] / mkt_totals_t3['impressions'].replace(0, np.nan) * 100
mkt_totals_t3['CR'] = mkt_totals_t3['conversions'] / mkt_totals_t3['clicks'].replace(0, np.nan) * 100

print(f"\n{'Market':<6} | {'Spend (VND)':>14} | {'Conversions':>11} | {'Impressions':>12} | {'Clicks':>10} | {'CPI':>8} | {'CTR%':>7} | {'CR%':>6} | {'Spend %':>7}")
print("-" * 105)
total_spend_all = mkt_totals_t3['spend'].sum()
for _, r in mkt_totals_t3.sort_values('spend', ascending=False).iterrows():
    share = r['spend'] / total_spend_all * 100 if total_spend_all > 0 else 0
    print(f"{r['market']:<6} | {fmt_num(r['spend']):>14} | {fmt_num(r['conversions']):>11} | {fmt_num(r['impressions']):>12} | {fmt_num(r['clicks']):>10} | {fmt_num(r['CPI']):>8} | {r['CTR']:>6.2f}% | {r['CR']:>5.1f}% | {share:>6.1f}%")

grand = mkt_totals_t3[['spend','conversions','impressions','clicks']].sum()
g_cpi = grand['spend'] / grand['conversions'] if grand['conversions'] > 0 else 0
g_ctr = grand['clicks'] / grand['impressions'] * 100 if grand['impressions'] > 0 else 0
g_cr = grand['conversions'] / grand['clicks'] * 100 if grand['clicks'] > 0 else 0
print("-" * 105)
print(f"{'TOTAL':<6} | {fmt_num(grand['spend']):>14} | {fmt_num(grand['conversions']):>11} | {fmt_num(grand['impressions']):>12} | {fmt_num(grand['clicks']):>10} | {fmt_num(g_cpi):>8} | {g_ctr:>6.2f}% | {g_cr:>5.1f}% | {'100.0%':>7}")


# ===================================================================
# SECTION 2: PoP (T3/2026 vs T2/2026) and YoY (T3/2026 vs T3/2025) - Market level
# ===================================================================
print(f"\n{SEP}")
print("SECTION 2: MARKET-LEVEL PoP (T3/2026 vs T2/2026) AND YoY (T3/2026 vs T3/2025)")
print(SEP)

def market_totals(df):
    inst = df[df['type'] == 'install']
    agg = inst.groupby('market').agg(
        spend=('spend', 'sum'), conversions=('conversion', 'sum'),
        impressions=('impression', 'sum'), clicks=('click', 'sum')
    ).reset_index()
    agg['CPI'] = agg['spend'] / agg['conversions'].replace(0, np.nan)
    agg['CTR'] = agg['clicks'] / agg['impressions'].replace(0, np.nan) * 100
    agg['CR'] = agg['conversions'] / agg['clicks'].replace(0, np.nan) * 100
    return agg

mt_t3_26 = market_totals(t3_26)
mt_t2_26 = market_totals(t2_26)
mt_t3_25 = market_totals(t3_25)

print(f"\n{'':8}|{'--- PoP: T3/2026 vs T2/2026 ---':^52}|{'--- YoY: T3/2026 vs T3/2025 ---':^52}")
print(f"{'Market':<8}| {'Spend D%':>10} | {'Conv D%':>9} | {'CPI D%':>9} | {'CTR D%':>8} | {'CR D%':>7} | {'Spend D%':>10} | {'Conv D%':>9} | {'CPI D%':>9} | {'CTR D%':>8} | {'CR D%':>7}")
print("-" * 120)

all_markets = sorted(mt_t3_26['market'].unique())
for m in all_markets:
    cur = mt_t3_26[mt_t3_26['market'] == m]
    pop = mt_t2_26[mt_t2_26['market'] == m]
    yoy = mt_t3_25[mt_t3_25['market'] == m]
    if cur.empty:
        continue
    c = cur.iloc[0]

    if not pop.empty:
        p = pop.iloc[0]
        ps, pc, pcpi = pct_change(c['spend'], p['spend']), pct_change(c['conversions'], p['conversions']), pct_change(c['CPI'], p['CPI']) if pd.notna(c['CPI']) and pd.notna(p['CPI']) else np.nan
        pctr = pct_change(c['CTR'], p['CTR']) if pd.notna(c['CTR']) and pd.notna(p['CTR']) else np.nan
        pcr = pct_change(c['CR'], p['CR']) if pd.notna(c['CR']) and pd.notna(p['CR']) else np.nan
    else:
        ps = pc = pcpi = pctr = pcr = np.nan

    if not yoy.empty:
        y = yoy.iloc[0]
        ys, yc, ycpi = pct_change(c['spend'], y['spend']), pct_change(c['conversions'], y['conversions']), pct_change(c['CPI'], y['CPI']) if pd.notna(c['CPI']) and pd.notna(y['CPI']) else np.nan
        yctr = pct_change(c['CTR'], y['CTR']) if pd.notna(c['CTR']) and pd.notna(y['CTR']) else np.nan
        ycr = pct_change(c['CR'], y['CR']) if pd.notna(c['CR']) and pd.notna(y['CR']) else np.nan
    else:
        ys = yc = ycpi = yctr = ycr = np.nan

    print(f"{m:<8}| {fmt_pct(ps):>10} | {fmt_pct(pc):>9} | {fmt_pct(pcpi):>9} | {fmt_pct(pctr):>8} | {fmt_pct(pcr):>7} | {fmt_pct(ys):>10} | {fmt_pct(yc):>9} | {fmt_pct(ycpi):>9} | {fmt_pct(yctr):>8} | {fmt_pct(ycr):>7}")


# ===================================================================
# SECTION 2B: Channel-level PoP and YoY
# ===================================================================
print(f"\n{SEP}")
print("SECTION 2B: CHANNEL-LEVEL PoP AND YoY (install only)")
print(SEP)

def channel_totals(df):
    inst = df[df['type'] == 'install']
    agg = inst.groupby('channel').agg(
        spend=('spend', 'sum'), conversions=('conversion', 'sum'),
        impressions=('impression', 'sum'), clicks=('click', 'sum')
    ).reset_index()
    agg['CPI'] = agg['spend'] / agg['conversions'].replace(0, np.nan)
    agg['CTR'] = agg['clicks'] / agg['impressions'].replace(0, np.nan) * 100
    agg['CR'] = agg['conversions'] / agg['clicks'].replace(0, np.nan) * 100
    return agg

ct_t3_26 = channel_totals(t3_26)
ct_t2_26 = channel_totals(t2_26)
ct_t3_25 = channel_totals(t3_25)

print(f"\n{'Channel':<18} | {'Spend T3/26':>12} | {'Conv':>6} | {'CPI':>8} | {'CTR%':>7} | {'CR%':>6} | {'PoP Spd%':>9} | {'PoP Cv%':>8} | {'PoP CPI%':>9} | {'YoY Spd%':>9} | {'YoY Cv%':>8} | {'YoY CPI%':>9}")
print("-" * 145)

for _, c in ct_t3_26.sort_values('spend', ascending=False).iterrows():
    ch = c['channel']
    p = ct_t2_26[ct_t2_26['channel'] == ch]
    y = ct_t3_25[ct_t3_25['channel'] == ch]

    pop_s = pct_change(c['spend'], p.iloc[0]['spend']) if not p.empty else np.nan
    pop_c = pct_change(c['conversions'], p.iloc[0]['conversions']) if not p.empty else np.nan
    pop_cpi = pct_change(c['CPI'], p.iloc[0]['CPI']) if not p.empty and pd.notna(c['CPI']) and pd.notna(p.iloc[0]['CPI']) else np.nan
    yoy_s = pct_change(c['spend'], y.iloc[0]['spend']) if not y.empty else np.nan
    yoy_c = pct_change(c['conversions'], y.iloc[0]['conversions']) if not y.empty else np.nan
    yoy_cpi = pct_change(c['CPI'], y.iloc[0]['CPI']) if not y.empty and pd.notna(c['CPI']) and pd.notna(y.iloc[0]['CPI']) else np.nan

    print(f"{ch:<18} | {fmt_num(c['spend']):>12} | {fmt_num(c['conversions']):>6} | {fmt_num(c['CPI']):>8} | {c['CTR']:>6.2f}% | {c['CR']:>5.1f}% | {fmt_pct(pop_s):>9} | {fmt_pct(pop_c):>8} | {fmt_pct(pop_cpi):>9} | {fmt_pct(yoy_s):>9} | {fmt_pct(yoy_c):>8} | {fmt_pct(yoy_cpi):>9}")


# ===================================================================
# SECTION 2C: Market x Channel PoP detail
# ===================================================================
print(f"\n{SEP}")
print("SECTION 2C: MARKET x CHANNEL - T3/2026 vs T2/2026 (PoP) DETAIL")
print(SEP)

merged_pop = agg_t3_26.merge(agg_t2_26, on=['market', 'channel'], suffixes=('_cur', '_pop'), how='outer')
merged_pop = merged_pop.sort_values(['market', 'channel'])

print(f"\n{'Mkt':<4} | {'Channel':<18} | {'Spd CUR':>11} | {'Spd POP':>11} | {'D% Spd':>8} | {'Cv CUR':>6} | {'Cv POP':>6} | {'D% Cv':>7} | {'CPI CUR':>8} | {'CPI POP':>8} | {'D% CPI':>8}")
print("-" * 130)

for _, r in merged_pop.iterrows():
    sc = r.get('spend_cur', 0) or 0
    sp = r.get('spend_pop', 0) or 0
    cc = r.get('conversions_cur', 0) or 0
    cp = r.get('conversions_pop', 0) or 0
    cpi_c = r.get('CPI_cur', np.nan)
    cpi_p = r.get('CPI_pop', np.nan)
    ds = pct_change(sc, sp)
    dc = pct_change(cc, cp)
    dcpi = pct_change(cpi_c, cpi_p) if pd.notna(cpi_c) and pd.notna(cpi_p) else np.nan
    m = str(r.get('market', '?'))
    ch = str(r.get('channel', '?'))
    if m == 'nan': m = '?'
    if ch == 'nan': ch = '?'
    print(f"{m:<4} | {ch:<18} | {fmt_num(sc):>11} | {fmt_num(sp):>11} | {fmt_pct(ds):>8} | {fmt_num(cc):>6} | {fmt_num(cp):>6} | {fmt_pct(dc):>7} | {fmt_num(cpi_c):>8} | {fmt_num(cpi_p):>8} | {fmt_pct(dcpi):>8}")


# ===================================================================
# SECTION 3: Daily-Level Campaign Anomaly Detection (T3/2026)
# ===================================================================
print(f"\n{SEP}")
print("SECTION 3: DAILY-LEVEL CAMPAIGN ANOMALY DETECTION (T3/2026)")
print(SEP)

inst_t3 = t3_26[t3_26['type'] == 'install'].copy()

# 3A: Campaigns that STOPPED mid-month
print("\n-- 3A: Campaigns that STOPPED mid-month (last spend before Mar 25) --")

campaign_daily = inst_t3.groupby(['market', 'channel', 'campaign_name', 'date']).agg(
    spend=('spend', 'sum')
).reset_index()

campaign_last_spend = campaign_daily[campaign_daily['spend'] > 0].groupby(
    ['market', 'channel', 'campaign_name']
)['date'].max().reset_index()
campaign_last_spend.columns = ['market', 'channel', 'campaign_name', 'last_spend_date']

campaign_first_spend = campaign_daily[campaign_daily['spend'] > 0].groupby(
    ['market', 'channel', 'campaign_name']
)['date'].min().reset_index()
campaign_first_spend.columns = ['market', 'channel', 'campaign_name', 'first_spend_date']

campaign_total = inst_t3.groupby(['market', 'channel', 'campaign_name']).agg(
    total_spend=('spend', 'sum'),
    total_conv=('conversion', 'sum')
).reset_index()

camp_info = campaign_last_spend.merge(campaign_first_spend).merge(campaign_total)

stopped = camp_info[camp_info['last_spend_date'] < pd.Timestamp('2026-03-25')].sort_values(['market', 'channel'])

if len(stopped) > 0:
    print(f"\n{'Market':<6} {'Channel':<18} {'Last Active':<12} {'Total Spend':>12} {'Convs':>6} {'Campaign'}")
    print("-" * 130)
    for _, r in stopped.iterrows():
        print(f"{r['market']:<6} {r['channel']:<18} {r['last_spend_date'].strftime('%Y-%m-%d'):<12} {fmt_num(r['total_spend']):>12} {fmt_num(r['total_conv']):>6} {r['campaign_name'][:70]}")
else:
    print("   No campaigns stopped mid-month.")

# 3B: Campaigns that STARTED mid-month
print(f"\n-- 3B: Campaigns that STARTED mid-month (first spend after Mar 5) --")

started = camp_info[camp_info['first_spend_date'] > pd.Timestamp('2026-03-05')].sort_values(['market', 'channel'])

if len(started) > 0:
    print(f"\n{'Market':<6} {'Channel':<18} {'First Active':<12} {'Total Spend':>12} {'Convs':>6} {'Campaign'}")
    print("-" * 130)
    for _, r in started.iterrows():
        print(f"{r['market']:<6} {r['channel']:<18} {r['first_spend_date'].strftime('%Y-%m-%d'):<12} {fmt_num(r['total_spend']):>12} {fmt_num(r['total_conv']):>6} {r['campaign_name'][:70]}")
else:
    print("   No campaigns started mid-month.")


# 3C: Daily spend spikes/drops >50% DoD by market x channel
print(f"\n-- 3C: Daily Spend Spikes/Drops >50% Day-over-Day (by Market x Channel) --")
print("   (Both days must have spend > 0, or one day = 0 with the other > 10,000)")

daily_mc = inst_t3.groupby(['market', 'channel', 'date']).agg(
    spend=('spend', 'sum'),
    conversions=('conversion', 'sum')
).reset_index().sort_values(['market', 'channel', 'date'])

anomalies = []
for (m, ch), grp in daily_mc.groupby(['market', 'channel']):
    grp = grp.sort_values('date').reset_index(drop=True)
    for i in range(1, len(grp)):
        prev_spend = grp.iloc[i-1]['spend']
        cur_spend = grp.iloc[i]['spend']
        if prev_spend > 0 and cur_spend > 0:
            change = ((cur_spend - prev_spend) / prev_spend) * 100
            if abs(change) > 50:
                anomalies.append({
                    'market': m, 'channel': ch,
                    'date': grp.iloc[i]['date'],
                    'prev_spend': prev_spend, 'cur_spend': cur_spend,
                    'change_pct': change
                })
        elif prev_spend > 10000 and cur_spend == 0:
            anomalies.append({
                'market': m, 'channel': ch,
                'date': grp.iloc[i]['date'],
                'prev_spend': prev_spend, 'cur_spend': cur_spend,
                'change_pct': -100.0
            })
        elif prev_spend == 0 and cur_spend > 10000:
            anomalies.append({
                'market': m, 'channel': ch,
                'date': grp.iloc[i]['date'],
                'prev_spend': prev_spend, 'cur_spend': cur_spend,
                'change_pct': 9999.0
            })

if anomalies:
    anom_df = pd.DataFrame(anomalies).sort_values(['market', 'channel', 'date'])
    print(f"\n{'Market':<6} {'Channel':<18} {'Date':<12} {'Prev Spend':>12} {'Cur Spend':>12} {'D%':>8}")
    print("-" * 80)
    for _, r in anom_df.iterrows():
        ch_str = f"{r['change_pct']:+.0f}%" if r['change_pct'] < 9999 else 'NEW'
        print(f"{r['market']:<6} {r['channel']:<18} {r['date'].strftime('%Y-%m-%d'):<12} {fmt_num(r['prev_spend']):>12} {fmt_num(r['cur_spend']):>12} {ch_str:>8}")
else:
    print("   No significant daily anomalies found.")


# ===================================================================
# SECTION 4: Non-Install Campaigns (type != 'install')
# ===================================================================
print(f"\n{SEP}")
print("SECTION 4: NON-INSTALL CAMPAIGNS (type != 'install') - T3/2026")
print(SEP)

non_inst = t3_26[t3_26['type'] != 'install'].copy()

if len(non_inst) > 0:
    ni_agg = non_inst.groupby(['market', 'channel']).agg(
        spend=('spend', 'sum'),
        impressions=('impression', 'sum'),
        clicks=('click', 'sum'),
        conversions=('conversion', 'sum'),
        campaigns=('campaign_name', 'nunique')
    ).reset_index()

    print(f"\n{'Market':<6} {'Channel':<18} {'Spend (VND)':>12} {'Impressions':>12} {'Clicks':>10} {'Convs':>8} {'# Camps':>8}")
    print("-" * 85)
    for _, r in ni_agg.sort_values(['market', 'spend'], ascending=[True, False]).iterrows():
        print(f"{r['market']:<6} {r['channel']:<18} {fmt_num(r['spend']):>12} {fmt_num(r['impressions']):>12} {fmt_num(r['clicks']):>10} {fmt_num(r['conversions']):>8} {int(r['campaigns']):>8}")

    total_ni = ni_agg['spend'].sum()
    total_inst = agg_t3_26['spend'].sum()
    print(f"\nTotal non-install spend: {fmt_num(total_ni)} VND")
    print(f"Total install spend:     {fmt_num(total_inst)} VND")
    print(f"Non-install as % of total: {total_ni / (total_ni + total_inst) * 100:.1f}%")

    print(f"\n-- Non-install Campaign Details --")
    ni_camp = non_inst.groupby(['market', 'channel', 'campaign_name']).agg(
        spend=('spend', 'sum'),
        impressions=('impression', 'sum'),
        clicks=('click', 'sum')
    ).reset_index().sort_values('spend', ascending=False)

    print(f"\n{'Market':<6} {'Channel':<18} {'Spend':>12} {'Impr':>10} {'Clicks':>8} {'Campaign'}")
    print("-" * 120)
    for _, r in ni_camp.head(20).iterrows():
        print(f"{r['market']:<6} {r['channel']:<18} {fmt_num(r['spend']):>12} {fmt_num(r['impressions']):>10} {fmt_num(r['clicks']):>8} {r['campaign_name'][:55]}")
else:
    print("   No non-install campaigns found in T3/2026.")

# Non-install comparison across periods
print(f"\n-- Non-Install spend comparison across periods --")
for label, df in [('T2/2026', t2_26), ('T3/2025', t3_25)]:
    ni = df[df['type'] != 'install']
    if len(ni) > 0:
        ni_mkt = ni.groupby(['market', 'channel']).agg(spend=('spend', 'sum')).reset_index()
        print(f"\n{label}:")
        print(f"  {'Market':<6} {'Channel':<18} {'Spend':>12}")
        for _, r in ni_mkt.sort_values('spend', ascending=False).iterrows():
            print(f"  {r['market']:<6} {r['channel']:<18} {fmt_num(r['spend']):>12}")
        print(f"  Total non-install: {fmt_num(ni_mkt['spend'].sum())}")
    else:
        print(f"\n{label}: No non-install campaigns.")


# ===================================================================
# SECTION 5: TOP CAMPAIGNS BY SPEND (T3/2026, install only)
# ===================================================================
print(f"\n{SEP}")
print("SECTION 5: TOP 30 CAMPAIGNS BY SPEND (T3/2026, install only)")
print(SEP)

top_camps = inst_t3.groupby(['market', 'channel', 'campaign_name']).agg(
    spend=('spend', 'sum'),
    conversions=('conversion', 'sum'),
    impressions=('impression', 'sum'),
    clicks=('click', 'sum')
).reset_index()
top_camps['CPI'] = top_camps['spend'] / top_camps['conversions'].replace(0, np.nan)
top_camps['CR'] = top_camps['conversions'] / top_camps['clicks'].replace(0, np.nan) * 100
top_camps = top_camps.sort_values('spend', ascending=False)

print(f"\n{'#':>2} {'Mkt':<4} {'Channel':<18} {'Spend':>12} {'Conv':>6} {'CPI':>8} {'CR%':>6} {'Campaign'}")
print("-" * 120)
for i, (_, r) in enumerate(top_camps.head(30).iterrows(), 1):
    cpi_str = fmt_num(r['CPI']) if pd.notna(r['CPI']) else 'N/A'
    cr_str = f"{r['CR']:.1f}" if pd.notna(r['CR']) else 'N/A'
    print(f"{i:>2} {r['market']:<4} {r['channel']:<18} {fmt_num(r['spend']):>12} {fmt_num(r['conversions']):>6} {cpi_str:>8} {cr_str:>6} {r['campaign_name'][:55]}")


# ===================================================================
# SECTION 6: DAILY SPEND TREND (T3/2026, by market)
# ===================================================================
print(f"\n{SEP}")
print("SECTION 6: DAILY SPEND TREND (T3/2026, install only, by market)")
print(SEP)

daily_market = inst_t3.groupby(['market', 'date']).agg(
    spend=('spend', 'sum'),
    conversions=('conversion', 'sum')
).reset_index().sort_values(['market', 'date'])

for m in sorted(inst_t3['market'].unique()):
    dm = daily_market[daily_market['market'] == m].sort_values('date')
    if len(dm) == 0:
        continue
    avg_spend = dm['spend'].mean()
    max_spend = dm['spend'].max()
    min_spend = dm['spend'].min()
    total_spend = dm['spend'].sum()
    total_conv = dm['conversions'].sum()
    print(f"\n-- {m} -- Total: {fmt_num(total_spend)} VND | Conv: {fmt_num(total_conv)} | Daily avg: {fmt_num(avg_spend)} | Min: {fmt_num(min_spend)} | Max: {fmt_num(max_spend)}")

    dm['week'] = dm['date'].dt.isocalendar().week.astype(int)
    weekly = dm.groupby('week').agg(spend=('spend', 'sum'), conversions=('conversions', 'sum'), days=('date', 'count')).reset_index()
    print(f"  {'Week':>4} {'Days':>4} {'Spend':>12} {'Conv':>6} {'Avg Daily':>12}")
    for _, w in weekly.iterrows():
        print(f"  W{int(w['week']):>3} {int(w['days']):>4} {fmt_num(w['spend']):>12} {fmt_num(w['conversions']):>6} {fmt_num(w['spend']/w['days']):>12}")


# ===================================================================
# SECTION 7: ASA CAMPAIGN TYPE BREAKDOWN
# ===================================================================
print(f"\n{SEP}")
print("SECTION 7: APPLE SEARCH ADS - CAMPAIGN TYPE BREAKDOWN (brand/competitor/category/jlpt/disco)")
print(SEP)

asa = inst_t3[inst_t3['channel'] == 'apple search ads'].copy()

def classify_asa(name):
    name_lower = name.lower()
    if 'brand' in name_lower:
        return 'Brand'
    elif 'competitor' in name_lower or 'comp' in name_lower:
        return 'Competitor'
    elif 'category' in name_lower:
        return 'Category'
    elif 'jlpt' in name_lower:
        return 'JLPT'
    elif 'disco' in name_lower or 'discovery' in name_lower:
        return 'Discovery'
    elif 'search' in name_lower:
        return 'Search (generic)'
    else:
        return 'Other'

asa['campaign_type'] = asa['campaign_name'].apply(classify_asa)

asa_agg = asa.groupby(['market', 'campaign_type']).agg(
    spend=('spend', 'sum'),
    conversions=('conversion', 'sum'),
    impressions=('impression', 'sum'),
    clicks=('click', 'sum')
).reset_index()
asa_agg['CPI'] = asa_agg['spend'] / asa_agg['conversions'].replace(0, np.nan)
asa_agg['CR'] = asa_agg['conversions'] / asa_agg['clicks'].replace(0, np.nan) * 100

print(f"\n{'Market':<6} {'Type':<16} {'Spend':>12} {'Conv':>6} {'CPI':>8} {'CR%':>6} {'Impr':>10} {'Clicks':>8}")
print("-" * 85)
for m in sorted(asa_agg['market'].unique()):
    sub = asa_agg[asa_agg['market'] == m].sort_values('spend', ascending=False)
    for _, r in sub.iterrows():
        cpi_str = fmt_num(r['CPI']) if pd.notna(r['CPI']) else 'N/A'
        cr_str = f"{r['CR']:.1f}" if pd.notna(r['CR']) else 'N/A'
        print(f"{r['market']:<6} {r['campaign_type']:<16} {fmt_num(r['spend']):>12} {fmt_num(r['conversions']):>6} {cpi_str:>8} {cr_str:>6} {fmt_num(r['impressions']):>10} {fmt_num(r['clicks']):>8}")
    mkt_total = sub[['spend','conversions','impressions','clicks']].sum()
    mt_cpi = mkt_total['spend'] / mkt_total['conversions'] if mkt_total['conversions'] > 0 else 0
    mt_cr = mkt_total['conversions'] / mkt_total['clicks'] * 100 if mkt_total['clicks'] > 0 else 0
    print(f"{'':6} {'-- TOTAL':16} {fmt_num(mkt_total['spend']):>12} {fmt_num(mkt_total['conversions']):>6} {fmt_num(mt_cpi):>8} {mt_cr:>5.1f}% {fmt_num(mkt_total['impressions']):>10} {fmt_num(mkt_total['clicks']):>8}")
    print()

# ===================================================================
# SECTION 7B: ASA Campaign Type PoP comparison (T3 vs T2)
# ===================================================================
print(f"\n-- ASA Campaign Type PoP: T3/2026 vs T2/2026 --")

asa_t2 = t2_26[(t2_26['type'] == 'install') & (t2_26['channel'] == 'apple search ads')].copy()
asa_t2['campaign_type'] = asa_t2['campaign_name'].apply(classify_asa)

asa_agg_t2 = asa_t2.groupby(['market', 'campaign_type']).agg(
    spend=('spend', 'sum'), conversions=('conversion', 'sum'),
    impressions=('impression', 'sum'), clicks=('click', 'sum')
).reset_index()
asa_agg_t2['CPI'] = asa_agg_t2['spend'] / asa_agg_t2['conversions'].replace(0, np.nan)

merged_asa = asa_agg.merge(asa_agg_t2, on=['market', 'campaign_type'], suffixes=('_cur', '_pop'), how='outer')

print(f"\n{'Mkt':<4} {'Type':<16} | {'Spd CUR':>11} {'Spd POP':>11} {'D% Spd':>8} | {'Cv CUR':>6} {'Cv POP':>6} {'D% Cv':>7} | {'CPI CUR':>8} {'CPI POP':>8} {'D% CPI':>8}")
print("-" * 125)

for _, r in merged_asa.sort_values(['market', 'campaign_type']).iterrows():
    sc = r.get('spend_cur', 0) or 0
    sp = r.get('spend_pop', 0) or 0
    cc = r.get('conversions_cur', 0) or 0
    cp = r.get('conversions_pop', 0) or 0
    cpi_c = r.get('CPI_cur', np.nan)
    cpi_p = r.get('CPI_pop', np.nan)
    print(f"{str(r.get('market','?')):<4} {str(r.get('campaign_type','?')):<16} | {fmt_num(sc):>11} {fmt_num(sp):>11} {fmt_pct(pct_change(sc,sp)):>8} | {fmt_num(cc):>6} {fmt_num(cp):>6} {fmt_pct(pct_change(cc,cp)):>7} | {fmt_num(cpi_c):>8} {fmt_num(cpi_p):>8} {fmt_pct(pct_change(cpi_c, cpi_p) if pd.notna(cpi_c) and pd.notna(cpi_p) else np.nan):>8}")


# ===================================================================
# SECTION 8: GRAND SUMMARY
# ===================================================================
print(f"\n{SEP}")
print("SECTION 8: GRAND SUMMARY - ALL PERIODS")
print(SEP)

def grand_totals(df, label):
    inst = df[df['type'] == 'install']
    s = inst['spend'].sum()
    c = inst['conversion'].sum()
    im = inst['impression'].sum()
    cl = inst['click'].sum()
    cpi = s / c if c > 0 else 0
    ctr = cl / im * 100 if im > 0 else 0
    cr = c / cl * 100 if cl > 0 else 0
    return {'period': label, 'spend': s, 'conversions': c, 'impressions': im, 'clicks': cl, 'CPI': cpi, 'CTR': ctr, 'CR': cr}

g1 = grand_totals(t3_26, 'T3/2026')
g2 = grand_totals(t2_26, 'T2/2026')
g3 = grand_totals(t3_25, 'T3/2025')

print(f"\n{'Period':<10} {'Spend':>14} {'Conversions':>12} {'CPI':>10} {'Impressions':>14} {'Clicks':>10} {'CTR%':>8} {'CR%':>8}")
print("-" * 90)
for g in [g1, g2, g3]:
    print(f"{g['period']:<10} {fmt_num(g['spend']):>14} {fmt_num(g['conversions']):>12} {fmt_num(g['CPI']):>10} {fmt_num(g['impressions']):>14} {fmt_num(g['clicks']):>10} {g['CTR']:>7.2f}% {g['CR']:>7.1f}%")

print(f"\nPoP (T3 vs T2/2026):  Spend {fmt_pct(pct_change(g1['spend'], g2['spend']))} | Conv {fmt_pct(pct_change(g1['conversions'], g2['conversions']))} | CPI {fmt_pct(pct_change(g1['CPI'], g2['CPI']))}")
print(f"YoY (T3/26 vs T3/25): Spend {fmt_pct(pct_change(g1['spend'], g3['spend']))} | Conv {fmt_pct(pct_change(g1['conversions'], g3['conversions']))} | CPI {fmt_pct(pct_change(g1['CPI'], g3['CPI']))}")

for label, df in [('T3/2026', t3_26), ('T2/2026', t2_26), ('T3/2025', t3_25)]:
    ni = df[df['type'] != 'install']['spend'].sum()
    total = df['spend'].sum()
    if total > 0:
        print(f"{label} non-install spend: {fmt_num(ni)} ({ni/total*100:.1f}% of total)")

print(f"\n{SEP}")
print("ANALYSIS COMPLETE")
print(SEP)
