"""Extract Business Metrics iOS per market per period.

Same markets + periods as Android version.
"""
from pathlib import Path
import pandas as pd

MARKETS = ["JP", "TW", "VN", "ID", "US"]
ROOT = Path("Raw Data/Business Metrics")

PERIODS = [
    ("T3_2026", "2026-03-01", "2026-03-31"),
    ("T2_2026", "2026-02-01", "2026-02-28"),
    ("T3_2025", "2025-03-01", "2025-03-31"),
]


def load(market: str, year: int) -> pd.DataFrame:
    if year == 2026:
        path = ROOT / "2026" / f"MA_busMetrics_{market}_iOS_Q1_2026.csv"
    else:
        path = ROOT / "2025" / f"MA_busMetrics_{market}_iOS_2025.csv"
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df


def sum_col(df, s, e, col):
    mask = (df["Date"] >= s) & (df["Date"] <= e)
    if col not in df.columns:
        return 0
    return int(df.loc[mask, col].sum())


def main():
    print("market,period,NU_Organic,User_Ads,NU_Total,User_Total")
    for m in MARKETS:
        df_26 = load(m, 2026)
        df_25 = load(m, 2025)
        for lbl, s, e in PERIODS:
            df = df_26 if lbl.endswith("2026") else df_25
            print(f"{m},{lbl},{sum_col(df,s,e,'User Organic')},{sum_col(df,s,e,'User Ads')},{sum_col(df,s,e,'New User Tổng')},{sum_col(df,s,e,'User tổng')}")


if __name__ == "__main__":
    main()
