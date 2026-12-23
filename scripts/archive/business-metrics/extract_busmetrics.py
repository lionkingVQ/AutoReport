"""Extract and compare business metrics across periods. Output to stdout as UTF-8."""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

base = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'Raw Data', 'Business Metrics')
markets = ['JP', 'VN', 'TW', 'ID', 'US', 'Other']
platforms = ['iOS', 'Adr', 'Web']

sum_cols = ['Re', 'Admob', 'IAP', 'Mobile', 'Web', 'User tổng', 'New User Tổng',
            'Returning User', 'User Ads', 'User Organic', 'FO',
            'ME tổng', 'ME Ads Install', 'ME Ads Non-Install', 'ME Booking',
            'ME Branding', 'ME Tool', 'Lương NS', 'Thuế', 'Số đơn']
avg_cols = ['%CR_Tổng', '%CR_NU', '%CR_FO', 'ARPPU', 'Me/Re', 'CPI Ads', 'CPI tổng']

def pct(a, b):
    if b and b != 0:
        return f'{(a/b-1)*100:+.1f}%'
    return 'N/A'

def read_period(df, year, month):
    return df[(df['Date'].dt.year == year) & (df['Date'].dt.month == month)]

total_re26 = 0
total_re25 = 0

for m in markets:
    j26s, j25s, d25s = {}, {}, {}
    j26a, j25a = {}, {}

    for p in platforms:
        # 2026
        f26 = os.path.join(base, '2026', f'MA_busMetrics_{m}_{p}_Q1_2026.csv')
        if os.path.exists(f26):
            df = pd.read_csv(f26)
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df = df.dropna(subset=['Date'])
            j = read_period(df, 2026, 1)
            for c in sum_cols:
                if c in j.columns:
                    j26s[c] = j26s.get(c, 0) + pd.to_numeric(j[c], errors='coerce').sum()
            for c in avg_cols:
                if c in j.columns:
                    v = pd.to_numeric(j[c], errors='coerce').dropna()
                    if len(v): j26a.setdefault(c, []).extend(v.tolist())

        # 2025
        f25 = os.path.join(base, '2025', f'MA_busMetrics_{m}_{p}_2025.csv')
        if os.path.exists(f25):
            df = pd.read_csv(f25)
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df = df.dropna(subset=['Date'])
            for period, store, yr, mo in [('j25', j25s, 2025, 1), ('d25', d25s, 2025, 12)]:
                sub = read_period(df, yr, mo)
                for c in sum_cols:
                    if c in sub.columns:
                        store[c] = store.get(c, 0) + pd.to_numeric(sub[c], errors='coerce').sum()
            j = read_period(df, 2025, 1)
            for c in avg_cols:
                if c in j.columns:
                    v = pd.to_numeric(j[c], errors='coerce').dropna()
                    if len(v): j25a.setdefault(c, []).extend(v.tolist())

    if not j26s:
        continue

    re26 = j26s.get('Re', 0)
    re25 = j25s.get('Re', 0)
    re_dec = d25s.get('Re', 0)
    total_re26 += re26
    total_re25 += re25

    print(f'=== {m} ===')
    print(f'  Re: {re26:,.0f} | YoY: {pct(re26,re25)} | MoM(vsDec): {pct(re26,re_dec)}')
    print(f'  Admob: {j26s.get("Admob",0):,.0f} (YoY {pct(j26s.get("Admob",0), j25s.get("Admob",0))}) | IAP: {j26s.get("IAP",0):,.0f} (YoY {pct(j26s.get("IAP",0), j25s.get("IAP",0))})')
    print(f'  Mobile: {j26s.get("Mobile",0):,.0f} | Web: {j26s.get("Web",0):,.0f}')
    print(f'  User: {j26s.get("User tổng",0):,.0f} (YoY {pct(j26s.get("User tổng",0), j25s.get("User tổng",0))}) | Ads: {j26s.get("User Ads",0):,.0f} ({pct(j26s.get("User Ads",0), j25s.get("User Ads",0))}) | Organic: {j26s.get("User Organic",0):,.0f} ({pct(j26s.get("User Organic",0), j25s.get("User Organic",0))})')
    print(f'  NewUser: {j26s.get("New User Tổng",0):,.0f} | Returning: {j26s.get("Returning User",0):,.0f} | FO: {j26s.get("FO",0):,.0f}')
    print(f'  So don: {j26s.get("Số đơn",0):,.0f} (YoY {pct(j26s.get("Số đơn",0), j25s.get("Số đơn",0))})')

    def avg(d, k):
        vals = d.get(k, [])
        return sum(vals)/len(vals) if vals else 0

    print(f'  CR: {avg(j26a,"%CR_Tổng"):.2%} (was {avg(j25a,"%CR_Tổng"):.2%}) | ARPPU: {avg(j26a,"ARPPU"):,.0f} (was {avg(j25a,"ARPPU"):,.0f})')
    print(f'  ME: {j26s.get("ME tổng",0):,.0f} (YoY {pct(j26s.get("ME tổng",0), j25s.get("ME tổng",0))}) | Me/Re: {avg(j26a,"Me/Re"):.0%} (was {avg(j25a,"Me/Re"):.0%})')
    print(f'  ME Ads Install: {j26s.get("ME Ads Install",0):,.0f} | ME Ads NonInstall: {j26s.get("ME Ads Non-Install",0):,.0f} | ME Booking: {j26s.get("ME Booking",0):,.0f} | ME Branding: {j26s.get("ME Branding",0):,.0f}')
    print(f'  CPI Ads: {avg(j26a,"CPI Ads"):,.0f} (was {avg(j25a,"CPI Ads"):,.0f})')
    print()

print(f'=== TOTAL ===')
print(f'  Re All Markets Jan26: {total_re26:,.0f} | Jan25: {total_re25:,.0f} | YoY: {pct(total_re26, total_re25)}')
