"""Decompose Android NU Organic per market per source.

Periods: T3/2026 vs T2/2026 (PoP) vs T3/2025 (YoY).

Per market from Play Console:
- Store total installs (all sources, per market)
- Keyword installs (organic Search, per market)
- Derived: Non-search installs = Store total - Search

Aggregate (all markets combined):
- TrafficType: Search, Explore, Ads (Play Console)
- UTM: FB, Google, Insta, mazii_indo, Other, Unassigned

Business Metrics:
- User Organic per market (attribution-based)
- User Ads per market
- New User Tổng per market

Output: CSV-like print for report.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from parse_vn_number import parse_vn_number, parse_vn_date  # noqa: E402

MARKETS = ["JP", "TW", "VN", "ID", "US"]
PC_ROOT = Path("Raw Data/UA/ASO/Play Console")
BM_ROOT = Path("Raw Data/Business Metrics")

PERIODS = [
    ("T3_2026", "2026-03-01", "2026-03-31"),
    ("T2_2026", "2026-02-01", "2026-02-28"),
    ("T3_2025", "2025-03-01", "2025-03-31"),
]


def read_daily_csv(path: Path, visitor_col_idx: int = 1, install_col_idx: int = 2) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = df.iloc[:, 0].apply(parse_vn_date)
    df = df.dropna(subset=["Date"]).copy()
    df["Visitors"] = df.iloc[:, visitor_col_idx].apply(parse_vn_number)
    df["Installs"] = df.iloc[:, install_col_idx].apply(parse_vn_number)
    return df[["Date", "Visitors", "Installs"]]


def sum_period(df: pd.DataFrame, start: str, end: str, col: str = "Installs") -> int:
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    return int(df.loc[mask, col].sum())


def load_business_metrics(market: str, year: int) -> pd.DataFrame:
    if year == 2026:
        path = BM_ROOT / "2026" / f"MA_busMetrics_{market}_Adr_Q1_2026.csv"
    else:
        path = BM_ROOT / "2025" / f"MA_busMetrics_{market}_Adr_2025.csv"
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"]).copy()
    return df


def sum_bm(df: pd.DataFrame, start: str, end: str, col: str) -> int:
    mask = (df["Date"] >= start) & (df["Date"] <= end)
    return int(df.loc[mask, col].sum())


def main():
    rows = []
    for market in MARKETS:
        store = read_daily_csv(PC_ROOT / "Store" / f"PPV+Install_Adr_Store_{market}_Daily_2025_Q1-2026.csv")
        kw = read_daily_csv(PC_ROOT / "Keyword" / f"PPV+Install_Adr_KW_{market}_Daily_2025_Q1-2026.csv")
        bm_2026 = load_business_metrics(market, 2026)
        bm_2025 = load_business_metrics(market, 2025)

        for label, s, e in PERIODS:
            store_inst = sum_period(store, s, e)
            store_ppv = sum_period(store, s, e, "Visitors")
            kw_inst = sum_period(kw, s, e)
            kw_ppv = sum_period(kw, s, e, "Visitors")

            bm = bm_2026 if label.endswith("2026") else bm_2025
            user_ads = sum_bm(bm, s, e, "User Ads")
            user_org = sum_bm(bm, s, e, "User Organic")
            nu_total = sum_bm(bm, s, e, "New User Tổng")

            rows.append({
                "market": market,
                "period": label,
                "store_PPV": store_ppv,
                "store_Install": store_inst,
                "kw_search_PPV": kw_ppv,
                "kw_search_Install": kw_inst,
                "non_search_Install": store_inst - kw_inst,
                "search_share_of_store": round(kw_inst / store_inst, 4) if store_inst else 0,
                "BM_user_ads": user_ads,
                "BM_user_organic": user_org,
                "BM_new_user_total": nu_total,
            })

    out = pd.DataFrame(rows)
    print(out.to_csv(index=False))

    # Aggregate TrafficType per period (all markets combined)
    print("\n\n=== AGGREGATE TrafficType (all markets) ===")
    tt_rows = []
    for ttype, fname in [("Search", "PPV+Install_Adr_Search_Daily_2025_Q1-2026.csv"),
                         ("Explore", "PPV+Install_Adr_Explore_Daily_2025_Q1-2026.csv"),
                         ("Ads", "PPV+Install_Adr_Ads_Daily_2025_Q1-2026.csv")]:
        df = read_daily_csv(PC_ROOT / "TrafficType" / fname)
        for label, s, e in PERIODS:
            tt_rows.append({
                "traffic_type": ttype,
                "period": label,
                "PPV": sum_period(df, s, e, "Visitors"),
                "Install": sum_period(df, s, e),
            })
    print(pd.DataFrame(tt_rows).to_csv(index=False))

    # UTM aggregate
    print("\n=== UTM sources (all markets) ===")
    utm_rows = []
    for src in ["FB", "Google", "Insta", "mazii_indo", "Other", "Unassigned"]:
        fname = f"PPV+Install_Adr_UTM_{src}_Daily_2025_Q1-2026.csv"
        fpath = PC_ROOT / "UTM" / fname
        if not fpath.exists():
            continue
        df = read_daily_csv(fpath)
        for label, s, e in PERIODS:
            utm_rows.append({
                "utm_source": src,
                "period": label,
                "PPV": sum_period(df, s, e, "Visitors"),
                "Install": sum_period(df, s, e),
            })
    print(pd.DataFrame(utm_rows).to_csv(index=False))


if __name__ == "__main__":
    main()
