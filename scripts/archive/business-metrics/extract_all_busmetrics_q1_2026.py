"""Extract Q1/2026 + Q1/2025 BusMetrics for all markets (JP, VN, TW, ID, US).
Output: monthly summary per market per platform with key metrics.
"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
from datetime import datetime
from collections import defaultdict

BASE = r"d:\mazii-strategy\Raw Data\Business Metrics"

MARKETS = {
    "JP": {
        "iOS": [f"{BASE}/2025/MA_busMetrics_JP_iOS_2025.csv", f"{BASE}/2026/MA_busMetrics_JP_iOS_Q1_2026.csv"],
        "Adr": [f"{BASE}/2025/MA_busMetrics_JP_Adr_2025.csv", f"{BASE}/2026/MA_busMetrics_JP_Adr_Q1_2026.csv"],
    },
    "VN": {
        "iOS": [f"{BASE}/2025/MA_busMetrics_VN_iOS_2025.csv", f"{BASE}/2026/MA_busMetrics_VN_iOS_Q1_2026.csv"],
        "Adr": [f"{BASE}/2025/MA_busMetrics_VN_Adr_2025.csv", f"{BASE}/2026/MA_busMetrics_VN_Adr_Q1_2026.csv"],
    },
    "TW": {
        "iOS": [f"{BASE}/2025/MA_busMetrics_TW_iOS_2025.csv", f"{BASE}/2026/MA_busMetrics_TW_iOS_Q1_2026.csv"],
        "Adr": [f"{BASE}/2025/MA_busMetrics_TW_Adr_2025.csv", f"{BASE}/2026/MA_busMetrics_TW_Adr_Q1_2026.csv"],
    },
    "ID": {
        "iOS": [f"{BASE}/2025/MA_busMetrics_ID_iOS_2025.csv", f"{BASE}/2026/MA_busMetrics_ID_iOS_Q1_2026.csv"],
        "Adr": [f"{BASE}/2025/MA_busMetrics_ID_Adr_2025.csv", f"{BASE}/2026/MA_busMetrics_ID_Adr_Q1_2026.csv"],
    },
    "US": {
        "iOS": [f"{BASE}/2025/MA_busMetrics_US_iOS_2025.csv", f"{BASE}/2026/MA_busMetrics_US_iOS_Q1_2026.csv"],
        "Adr": [f"{BASE}/2025/MA_busMetrics_US_Adr_2025.csv", f"{BASE}/2026/MA_busMetrics_US_Adr_Q1_2026.csv"],
    },
}

# Metrics to sum monthly
SUM_METRICS = [
    "User tổng", "User Ads", "User Organic", "Returning User",
    "FO", "ME Ads Install", "ME tổng",
    "Re", "Admob", "IAP", "Mobile", "Web",
]

# Only extract these months (for efficiency)
TARGET_MONTHS = {"2025-01","2025-02","2025-03","2025-04","2025-05","2025-06",
                 "2025-07","2025-08","2025-09","2025-10","2025-11","2025-12",
                 "2026-01","2026-02","2026-03"}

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

def read_file(path):
    if not os.path.exists(path):
        print(f"  SKIP (not found): {path}")
        return []
    df = pd.read_csv(path)
    if "Date" not in df.columns:
        return []
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])

    rows = []
    for _, r in df.iterrows():
        date_val = r["Date"].to_pydatetime()
        month_key = f"{date_val.year}-{date_val.month:02d}"
        if month_key not in TARGET_MONTHS:
            continue
        record = {"_date": date_val}
        for m in SUM_METRICS:
            if m in df.columns:
                v = r[m]
                record[m] = float(v) if pd.notna(v) else 0.0
            else:
                record[m] = 0.0
        rows.append(record)
    return rows

def aggregate_monthly(rows):
    monthly = defaultdict(lambda: defaultdict(float))
    for r in rows:
        dt = r["_date"]
        key = f"{dt.year}-{dt.month:02d}"
        for m in SUM_METRICS:
            monthly[key][m] += r.get(m, 0.0)
    return monthly

# --- Main ---
for market, platforms in MARKETS.items():
    print(f"\n{'='*140}")
    print(f"  {market} — Monthly BusMetrics (2025 + Q1/2026)")
    print(f"{'='*140}")

    for platform_name, files in platforms.items():
        all_rows = []
        for f in files:
            rows = read_file(f)
            all_rows.extend(rows)

        monthly = aggregate_monthly(all_rows)
        sorted_months = sorted(monthly.keys())

        # Focus on Q1/2025 and Q1/2026 for comparison + Q2/2025
        focus_months = [m for m in sorted_months if m in
                       {"2025-01","2025-02","2025-03","2025-04","2025-05","2025-06",
                        "2025-10","2025-11","2025-12",
                        "2026-01","2026-02","2026-03"}]

        if not focus_months:
            continue

        print(f"\n  --- {platform_name} ---")
        header = f"  {'Month':<10}"
        cols = ["Re", "Admob", "IAP", "Mobile", "Web", "User tổng", "User Ads", "User Organic", "FO", "ME tổng", "ME Ads Install"]
        for c in cols:
            header += f"  {c:>14}"
        header += f"  {'Org%':>6}  {'CR%':>6}  {'CPI Ads':>10}"
        print(header)
        print("  " + "-" * (len(header)-2))

        for mk in focus_months:
            d = monthly[mk]
            ut = d.get("User tổng", 0)
            uo = d.get("User Organic", 0)
            ua = d.get("User Ads", 0)
            fo = d.get("FO", 0)
            me_ai = d.get("ME Ads Install", 0)

            org_pct = (uo / ut * 100) if ut > 0 else 0
            cr_pct = (fo / ut * 100) if ut > 0 else 0
            cpi = (me_ai / ua) if ua > 0 else 0

            row_str = f"  {mk:<10}"
            for c in cols:
                val = d.get(c, 0)
                row_str += f"  {val:>14,.0f}"
            row_str += f"  {org_pct:>5.1f}%  {cr_pct:>5.1f}%  {cpi:>10,.0f}"
            print(row_str)

    # Combined (iOS + Adr) summary for Q1/2026 + Q1/2025
    print(f"\n  --- {market} COMBINED (iOS + Adr) ---")
    combined = defaultdict(lambda: defaultdict(float))
    for platform_name, files in platforms.items():
        all_rows = []
        for f in files:
            all_rows.extend(read_file(f))
        monthly = aggregate_monthly(all_rows)
        for mk, d in monthly.items():
            for m in SUM_METRICS:
                combined[mk][m] += d.get(m, 0)

    focus = ["2025-01","2025-02","2025-03","2025-04","2025-05","2025-06",
             "2025-10","2025-11","2025-12","2026-01","2026-02","2026-03"]

    header = f"  {'Month':<10}"
    for c in cols:
        header += f"  {c:>14}"
    header += f"  {'Org%':>6}  {'CR%':>6}  {'CPI Ads':>10}  {'Me/Re%':>7}"
    print(header)
    print("  " + "-" * (len(header)-2))

    for mk in focus:
        if mk not in combined:
            continue
        d = combined[mk]
        ut = d.get("User tổng", 0)
        uo = d.get("User Organic", 0)
        ua = d.get("User Ads", 0)
        fo = d.get("FO", 0)
        re = d.get("Re", 0)
        me = d.get("ME tổng", 0)
        me_ai = d.get("ME Ads Install", 0)

        org_pct = (uo / ut * 100) if ut > 0 else 0
        cr_pct = (fo / ut * 100) if ut > 0 else 0
        cpi = (me_ai / ua) if ua > 0 else 0
        mere = (me / re * 100) if re > 0 else 0

        row_str = f"  {mk:<10}"
        for c in cols:
            val = d.get(c, 0)
            row_str += f"  {val:>14,.0f}"
        row_str += f"  {org_pct:>5.1f}%  {cr_pct:>5.1f}%  {cpi:>10,.0f}  {mere:>6.1f}%"
        print(row_str)

print("\n\nDone.")
