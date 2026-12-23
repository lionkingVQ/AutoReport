import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
from datetime import datetime
from collections import defaultdict

# --- Config ---
FILES = {
    "iOS": [
        r"d:\eUp\Mazii\mazii-strategy\Raw Data\Business Metrics\2025\MA_busMetrics_JP_iOS_2025.csv",
        r"d:\eUp\Mazii\mazii-strategy\Raw Data\Business Metrics\2026\MA_busMetrics_JP_iOS_Q1_2026.csv",
    ],
    "Android": [
        r"d:\eUp\Mazii\mazii-strategy\Raw Data\Business Metrics\2025\MA_busMetrics_JP_Adr_2025.csv",
        r"d:\eUp\Mazii\mazii-strategy\Raw Data\Business Metrics\2026\MA_busMetrics_JP_Adr_Q1_2026.csv",
    ],
}

SUM_METRICS = [
    "User tổng",
    "User Ads",
    "User Organic",
    "Returning User",
    "FO",
    "ME Ads Install",
    "ME tổng",
]

# --- Helper: parse date ---
def parse_date(val):
    if val is None:
        return None
    if isinstance(val, datetime):
        return val
    if isinstance(val, str):
        for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d", "%d-%m-%Y"):
            try:
                return datetime.strptime(val.strip(), fmt)
            except ValueError:
                continue
    return None

# --- Read one file, return list of daily dicts ---
def read_file(path):
    df = pd.read_csv(path)
    if "Date" not in df.columns:
        print(f"  WARNING: No 'Date' column found in {path}")
        return []
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])

    rows = []
    for _, r in df.iterrows():
        record = {"_date": r["Date"].to_pydatetime()}
        for m in SUM_METRICS:
            if m in df.columns:
                v = r[m]
                record[m] = float(v) if pd.notna(v) else 0.0
            else:
                record[m] = 0.0
        rows.append(record)
    return rows

# --- Aggregate to monthly ---
def aggregate_monthly(rows):
    monthly = defaultdict(lambda: defaultdict(float))
    daily_details = []  # for anomaly detection

    for r in rows:
        dt = r["_date"]
        key = f"{dt.year}-{dt.month:02d}"
        for m in SUM_METRICS:
            monthly[key][m] += r.get(m, 0.0)
        daily_details.append(r)

    return monthly, daily_details

# --- Main ---
ANOMALY_FLAG = "2025-03-04"  # iOS organic anomaly

for platform, files in FILES.items():
    all_rows = []
    for f in files:
        print(f"Reading: {f.split(chr(92))[-1]}")
        rows = read_file(f)
        print(f"  -> {len(rows)} daily rows")
        all_rows.extend(rows)

    monthly, daily_details = aggregate_monthly(all_rows)

    # Sort months
    sorted_months = sorted(monthly.keys())

    print(f"\n{'='*120}")
    print(f"  JP {platform} — Monthly BusMetrics (Jan 2025 – Mar 2026)")
    print(f"{'='*120}")

    # Header
    header = f"{'Month':<10}"
    for m in SUM_METRICS:
        header += f"  {m:>16}"
    header += f"  {'Organic Share':>14}  {'CPI Ads':>12}"
    print(header)
    print("-" * len(header))

    for month_key in sorted_months:
        d = monthly[month_key]
        user_total = d.get("User tổng", 0)
        user_organic = d.get("User Organic", 0)
        user_ads = d.get("User Ads", 0)
        me_ads_install = d.get("ME Ads Install", 0)

        organic_share = (user_organic / user_total * 100) if user_total > 0 else 0
        cpi_ads = (me_ads_install / user_ads) if user_ads > 0 else 0

        row_str = f"{month_key:<10}"
        for m in SUM_METRICS:
            val = d.get(m, 0)
            row_str += f"  {val:>16,.0f}"
        row_str += f"  {organic_share:>13.1f}%  {cpi_ads:>12,.2f}"
        print(row_str)

    # Totals
    print("-" * len(header))
    totals = defaultdict(float)
    for month_key in sorted_months:
        for m in SUM_METRICS:
            totals[m] += monthly[month_key].get(m, 0)

    total_user = totals["User tổng"]
    total_organic = totals["User Organic"]
    total_ads = totals["User Ads"]
    total_me_ads = totals["ME Ads Install"]

    row_str = f"{'TOTAL':<10}"
    for m in SUM_METRICS:
        row_str += f"  {totals[m]:>16,.0f}"
    org_share_total = (total_organic / total_user * 100) if total_user > 0 else 0
    cpi_total = (total_me_ads / total_ads) if total_ads > 0 else 0
    row_str += f"  {org_share_total:>13.1f}%  {cpi_total:>12,.2f}"
    print(row_str)

    # --- Anomaly flag for iOS March 2025 ---
    if platform == "iOS":
        print(f"\n⚠ ANOMALY FLAG — iOS 2025-03-04:")
        mar4_rows = [r for r in daily_details if r["_date"].strftime("%Y-%m-%d") == ANOMALY_FLAG]
        if mar4_rows:
            r = mar4_rows[0]
            print(f"  Date: 2025-03-04")
            print(f"  User Organic: {r.get('User Organic', 0):,.0f}")
            print(f"  User tổng:    {r.get('User tổng', 0):,.0f}")
            print(f"  User Ads:     {r.get('User Ads', 0):,.0f}")
            # Compare with surrounding days
            mar_rows = [r for r in daily_details if r["_date"].month == 3 and r["_date"].year == 2025]
            mar_rows.sort(key=lambda x: x["_date"])
            organic_vals = [r.get("User Organic", 0) for r in mar_rows if r["_date"].day != 4]
            if organic_vals:
                avg_organic = sum(organic_vals) / len(organic_vals)
                print(f"  Avg organic (Mar 2025, excl Mar 4): {avg_organic:,.0f}")
                print(f"  Mar 4 organic is {r.get('User Organic', 0) / avg_organic:,.1f}x the daily average")
                print(f"  Impact: Mar 4 inflates March organic total by ~{r.get('User Organic', 0) - avg_organic:,.0f} users")
        else:
            print("  (No data found for 2025-03-04)")

    print()

print("Done.")
