"""Extract JP BM metrics for 3 periods: T1+T2/2026, T11+T12/2025, T1+T2/2025."""
import warnings
warnings.filterwarnings('ignore')
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
from pathlib import Path

BM_ROOT = Path("Raw Data/Business Metrics")

PERIODS = {
    "T1+T2/26": ("2026-01-01", "2026-02-28"),
    "T11+T12/25": ("2025-11-01", "2025-12-31"),
    "T1+T2/25": ("2025-01-01", "2025-02-28"),
}

METRICS = [
    "Re", "Admob", "IAP", "Mobile", "Web",
    "Số đơn", "ARPPU", "%CR_Tổng",
    "User tổng", "User Ads", "User Organic",
    "New User Tổng", "Returning User",
    "ME Ads Install", "CPI Ads",
]


def load_bm(market, platform, year):
    if year == 2026:
        p = BM_ROOT / "2026" / f"MA_busMetrics_{market}_{platform}_Q1_2026.csv"
    else:
        p = BM_ROOT / "2025" / f"MA_busMetrics_{market}_{platform}_{year}.csv"
    if not p.exists():
        return None
    df = pd.read_csv(p)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df


def period_slice(df, start, end):
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    return df[mask]


def aggregate(df_slice, metric, how="sum"):
    if metric not in df_slice.columns:
        return None
    s = pd.to_numeric(df_slice[metric], errors="coerce").dropna()
    if len(s) == 0:
        return None
    if how == "sum":
        return s.sum()
    else:
        return s.mean()


def platform_report(market, platform):
    print(f"\n==== {market} {platform} ====")
    # Load all years needed
    df_2026 = load_bm(market, platform, 2026)
    df_2025 = load_bm(market, platform, 2025)

    if df_2026 is None and df_2025 is None:
        print(f"NO DATA for {market} {platform}")
        return None

    results = {}
    for period_name, (start, end) in PERIODS.items():
        if period_name == "T1+T2/26":
            if df_2026 is None:
                continue
            s = period_slice(df_2026, start, end)
        else:
            if df_2025 is None:
                continue
            s = period_slice(df_2025, start, end)
        days = len(s)
        row = {"days": days}
        for m in METRICS:
            if m in ("ARPPU", "%CR_Tổng", "CPI Ads"):
                # derived/avg - compute from sums
                continue
            v = aggregate(s, m, "sum")
            row[m] = v
        # Derived
        if row.get("Re") is not None and row.get("Admob") is not None and row.get("Số đơn"):
            try:
                row["ARPPU_calc"] = (row["Re"] - row["Admob"]) / row["Số đơn"]
            except:
                row["ARPPU_calc"] = None
        else:
            row["ARPPU_calc"] = None
        if row.get("User tổng"):
            try:
                # %CR_Tổng = Số đơn / User tổng * 100 (simplification)
                row["CR_Tong_calc"] = row["Số đơn"] / row["User tổng"] * 100
            except:
                row["CR_Tong_calc"] = None
        else:
            row["CR_Tong_calc"] = None
        if row.get("ME Ads Install") is not None and row.get("User Ads"):
            try:
                row["CPI_Ads_calc"] = row["ME Ads Install"] / row["User Ads"]
            except:
                row["CPI_Ads_calc"] = None
        else:
            row["CPI_Ads_calc"] = None
        if row.get("IAP") is not None and row.get("Mobile") is not None:
            row["Transfer"] = row["IAP"] + row["Mobile"]
        results[period_name] = row

    # Print table
    hdr = f"{'Metric':<20}"
    for p in PERIODS:
        hdr += f" {p:>14} {'avg/d':>12}"
    print(hdr)
    print("-" * len(hdr))

    def fmt(v):
        if v is None:
            return "—"
        if isinstance(v, float):
            if abs(v) > 1e6:
                return f"{v:,.0f}"
            elif abs(v) > 100:
                return f"{v:,.0f}"
            else:
                return f"{v:.2f}"
        return f"{v:,}"

    row_metrics = ["Re", "Admob", "IAP", "Mobile", "Web", "Transfer",
                   "User tổng", "User Ads", "User Organic",
                   "New User Tổng", "Returning User",
                   "Số đơn", "CR_Tong_calc", "ARPPU_calc",
                   "ME Ads Install", "CPI_Ads_calc"]
    for m in row_metrics:
        line = f"{m:<20}"
        for p in PERIODS:
            if p not in results:
                line += f" {'—':>14} {'—':>12}"
                continue
            v = results[p].get(m)
            d = results[p]["days"]
            if v is None:
                line += f" {'—':>14} {'—':>12}"
            else:
                avg = v / d if d else None
                line += f" {fmt(v):>14} {fmt(avg):>12}"
        print(line)

    # Changes
    if "T1+T2/26" in results and "T11+T12/25" in results:
        print("\n--- PoP % (daily avg) and YoY % (daily avg) ---")
        r26 = results["T1+T2/26"]
        r_pop = results.get("T11+T12/25")
        r_yoy = results.get("T1+T2/25")
        d26 = r26["days"]
        dpop = r_pop["days"] if r_pop else None
        dyoy = r_yoy["days"] if r_yoy else None
        print(f"{'Metric':<20} {'PoP %':>10} {'YoY %':>10}")
        for m in row_metrics:
            v26 = r26.get(m)
            pop = "—"
            yoy = "—"
            if v26 is not None and r_pop and r_pop.get(m) is not None and dpop:
                a26 = v26 / d26
                apop = r_pop[m] / dpop
                if apop != 0:
                    pop = f"{(a26 - apop) / abs(apop) * 100:+.1f}%"
            if v26 is not None and r_yoy and r_yoy.get(m) is not None and dyoy:
                a26 = v26 / d26
                ayoy = r_yoy[m] / dyoy
                if ayoy != 0:
                    yoy = f"{(a26 - ayoy) / abs(ayoy) * 100:+.1f}%"
            print(f"{m:<20} {pop:>10} {yoy:>10}")

    return results


if __name__ == "__main__":
    for platform in ["iOS", "Adr", "Web"]:
        platform_report("JP", platform)
