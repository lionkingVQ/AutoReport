"""Extract NU Organic Android per market per period.

Periods:
- T3/2026 (01-31/03/2026)
- T2/2026 (01-28/02/2026) -- liền kỳ
- T3/2025 (01-31/03/2025) -- YoY

Output: JSON-like print for main to parse.
"""
import pandas as pd
from pathlib import Path

MARKETS = ["JP", "TW", "VN", "ID", "US"]
ROOT = Path("Raw Data/Business Metrics")


def load_market(market: str, year: int) -> pd.DataFrame:
    if year == 2026:
        path = ROOT / "2026" / f"MA_busMetrics_{market}_Adr_Q1_2026.csv"
    else:
        path = ROOT / "2025" / f"MA_busMetrics_{market}_Adr_2025.csv"
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df


def sum_period(df: pd.DataFrame, start: str, end: str, col: str) -> float:
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    return df.loc[mask, col].sum()


def main():
    print("market,period,NU_Organic,User_Ads,NU_Total,Organic_Share")
    for market in MARKETS:
        df_2026 = load_market(market, 2026)
        df_2025 = load_market(market, 2025)

        periods = [
            ("T3_2026", df_2026, "2026-03-01", "2026-03-31"),
            ("T2_2026", df_2026, "2026-02-01", "2026-02-28"),
            ("T3_2025", df_2025, "2025-03-01", "2025-03-31"),
        ]
        for label, df, s, e in periods:
            nu_org = sum_period(df, s, e, "User Organic")
            u_ads = sum_period(df, s, e, "User Ads")
            nu_total = sum_period(df, s, e, "New User Tổng")
            org_share = nu_org / nu_total if nu_total else 0
            print(f"{market},{label},{nu_org:.0f},{u_ads:.0f},{nu_total:.0f},{org_share:.4f}")


if __name__ == "__main__":
    main()
