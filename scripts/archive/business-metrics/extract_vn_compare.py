"""VN data extraction for 3-period comparison.
Current: T1+T2/2026 (2026-01-01 to 2026-02-28, 59d)
PoP:     T11+T12/2025 (2025-11-01 to 2025-12-31, 61d)
YoY:     T1+T2/2025 (2025-01-01 to 2025-02-28, 59d)
"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd
import numpy as np
import sys, io
sys.stdout.reconfigure(encoding='utf-8')

BASE = "Raw Data/Business Metrics"

PERIODS = {
    'T1T2_2026': ('2026-01-01', '2026-02-28', 59),
    'T11T12_2025': ('2025-11-01', '2025-12-31', 61),
    'T1T2_2025': ('2025-01-01', '2025-02-28', 59),
}

METRICS = [
    'Re', 'Admob', 'IAP', 'Mobile',
    'User tổng', 'User Ads', 'User Organic',
    'Số đơn', 'ARPPU', 'ME Ads Install', 'CPI Ads', '%CR_Tổng'
]

def load(fp):
    df = pd.read_csv(fp)
    df = df[pd.to_datetime(df['Date'], errors='coerce').notna()].copy()
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def slice_period(df, start, end):
    return df[(df['Date'] >= start) & (df['Date'] <= end)].copy()

def aggregate(df, metrics):
    res = {}
    for m in metrics:
        if m in df.columns:
            vals = pd.to_numeric(df[m], errors='coerce')
            # For CR_Tổng and CPI_Ads, ARPPU: these are ratios — use mean
            # For sum-type (Re, IAP, Users...), use sum
            if m in ['%CR_Tổng', 'ARPPU', 'CPI Ads']:
                res[m] = vals.mean()
            else:
                res[m] = vals.sum()
    return res

def process_platform(platform, file_map):
    """file_map: {'T1T2_2026': path, 'T11T12_2025': path_2025, 'T1T2_2025': path_2025}"""
    results = {}
    for period, fp in file_map.items():
        df = load(fp)
        s, e, days = PERIODS[period]
        sub = slice_period(df, s, e)
        agg = aggregate(sub, METRICS)
        agg['_actual_days'] = len(sub)
        agg['_expected_days'] = days
        results[period] = agg
    return results

def pct(new, old):
    if old is None or pd.isna(old) or old == 0: return None
    return (new - old) / old * 100

def fmt(v, t='num'):
    if v is None or pd.isna(v): return 'N/A'
    if t == 'pct': return f"{v:+.1f}%"
    if t == 'money': return f"{v:,.0f}"
    if t == 'rate': return f"{v:.2%}" if abs(v) < 1 else f"{v:.2f}%"
    if t == 'dec': return f"{v:,.1f}"
    return f"{v:,.0f}"

def build_table(results, label):
    cur = results['T1T2_2026']
    pop = results['T11T12_2025']
    yoy = results['T1T2_2025']
    _,_,d_cur = PERIODS['T1T2_2026']
    _,_,d_pop = PERIODS['T11T12_2025']
    _,_,d_yoy = PERIODS['T1T2_2025']

    rows = []
    def row(name, key, is_rate=False):
        c = cur.get(key); p = pop.get(key); y = yoy.get(key)
        if is_rate:
            # Already a rate/ratio (daily mean)
            c_d = c; p_d = p; y_d = y
        else:
            c_d = c/d_cur if c is not None else None
            p_d = p/d_pop if p is not None else None
            y_d = y/d_yoy if y is not None else None
        pop_pct = pct(c_d, p_d) if c_d and p_d else None
        yoy_pct = pct(c_d, y_d) if c_d and y_d else None
        rows.append((name, c, c_d, p, p_d, y, y_d, pop_pct, yoy_pct, is_rate))

    row('Re', 'Re')
    row('Admob', 'Admob')
    row('IAP', 'IAP')
    row('Purchase Mobile', 'Mobile')

    # Transfer = IAP + Mobile
    def sum2(d, a, b):
        va = d.get(a); vb = d.get(b)
        if va is None and vb is None: return None
        return (va or 0) + (vb or 0)
    c_t = sum2(cur,'IAP','Mobile'); p_t = sum2(pop,'IAP','Mobile'); y_t = sum2(yoy,'IAP','Mobile')
    c_td = c_t/d_cur; p_td = p_t/d_pop; y_td = y_t/d_yoy
    rows.append(('Transfer (IAP+Mobile)', c_t, c_td, p_t, p_td, y_t, y_td,
                 pct(c_td,p_td), pct(c_td,y_td), False))

    row('User Tổng', 'User tổng')
    row('User Ads', 'User Ads')
    row('User Organic', 'User Organic')
    row('Số đơn', 'Số đơn')
    row('CR Tổng (%)', '%CR_Tổng', is_rate=True)
    row('ARPPU', 'ARPPU', is_rate=True)
    row('ME Ads Install', 'ME Ads Install')
    row('CPI Ads', 'CPI Ads', is_rate=True)

    print(f"\n## {label}\n")
    print(f"| Metric | T1+T2/26 sum | Daily avg | T11+T12/25 sum | Daily avg | T1+T2/25 sum | Daily avg | PoP % | YoY % |")
    print(f"|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for name, c, cd, p, pd_, y, yd, pop_p, yoy_p, is_rate in rows:
        if is_rate:
            # Show daily mean directly, no sum column
            c_str = f"{cd:.4f}" if cd is not None and not pd.isna(cd) else 'N/A'
            p_str = f"{pd_:.4f}" if pd_ is not None and not pd.isna(pd_) else 'N/A'
            y_str = f"{yd:.4f}" if yd is not None and not pd.isna(yd) else 'N/A'
            print(f"| {name} | — | {c_str} | — | {p_str} | — | {y_str} | {fmt(pop_p,'pct')} | {fmt(yoy_p,'pct')} |")
        else:
            print(f"| {name} | {fmt(c)} | {fmt(cd)} | {fmt(p)} | {fmt(pd_)} | {fmt(y)} | {fmt(yd)} | {fmt(pop_p,'pct')} | {fmt(yoy_p,'pct')} |")

def main():
    for plat, label in [('iOS','VN iOS'), ('Adr','VN Android'), ('Web','VN Web')]:
        file_map = {
            'T1T2_2026': f"{BASE}/2026/MA_busMetrics_VN_{plat}_Q1_2026.csv",
            'T11T12_2025': f"{BASE}/2025/MA_busMetrics_VN_{plat}_2025.csv",
            'T1T2_2025':  f"{BASE}/2025/MA_busMetrics_VN_{plat}_2025.csv",
        }
        results = process_platform(plat, file_map)
        build_table(results, label)

    # Tết impact analysis
    print("\n## Tết Impact Scan (2025 & 2026)\n")
    for plat in ['iOS','Adr']:
        fp25 = f"{BASE}/2025/MA_busMetrics_VN_{plat}_2025.csv"
        fp26 = f"{BASE}/2026/MA_busMetrics_VN_{plat}_Q1_2026.csv"
        df25 = load(fp25); df26 = load(fp26)

        # 2025 Tết: 29/1/2025, period ~23/1-5/2
        tet25 = slice_period(df25, '2025-01-23', '2025-02-05')
        nontet25 = slice_period(df25, '2025-01-01', '2025-01-22')
        # 2026 Tết: 17/2/2026, period ~11/2-24/2
        tet26 = slice_period(df26, '2026-02-11', '2026-02-24')
        nontet26 = slice_period(df26, '2026-01-01', '2026-02-10')

        print(f"### VN {plat}")
        for label, per in [('Tết 2025 (23/1-5/2)', tet25), ('Non-Tết 2025 (1-22/1)', nontet25),
                           ('Tết 2026 (11/2-24/2)', tet26), ('Non-Tết 2026 (1/1-10/2)', nontet26)]:
            if len(per) > 0:
                u = pd.to_numeric(per['User tổng'], errors='coerce').mean()
                r = pd.to_numeric(per['Re'], errors='coerce').mean()
                print(f"  {label}: {len(per)}d | avg User = {u:,.0f} | avg Re = {r:,.0f}")
        # Compute dip
        u_tet25 = pd.to_numeric(tet25['User tổng'], errors='coerce').mean()
        u_non25 = pd.to_numeric(nontet25['User tổng'], errors='coerce').mean()
        r_tet25 = pd.to_numeric(tet25['Re'], errors='coerce').mean()
        r_non25 = pd.to_numeric(nontet25['Re'], errors='coerce').mean()
        u_tet26 = pd.to_numeric(tet26['User tổng'], errors='coerce').mean()
        u_non26 = pd.to_numeric(nontet26['User tổng'], errors='coerce').mean()
        r_tet26 = pd.to_numeric(tet26['Re'], errors='coerce').mean()
        r_non26 = pd.to_numeric(nontet26['Re'], errors='coerce').mean()
        if u_non25 and not pd.isna(u_non25):
            print(f"  → Tết 2025 User dip: {(u_tet25-u_non25)/u_non25*100:+.1f}% | Re dip: {(r_tet25-r_non25)/r_non25*100:+.1f}%")
        if u_non26 and not pd.isna(u_non26):
            print(f"  → Tết 2026 User dip: {(u_tet26-u_non26)/u_non26*100:+.1f}% | Re dip: {(r_tet26-r_non26)/r_non26*100:+.1f}%")

if __name__ == '__main__':
    main()
