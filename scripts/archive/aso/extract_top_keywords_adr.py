"""Extract top keywords per market from Play Console KW Total file.

Note: Total file covers 2025-01 to 2026-03 (15 months). PoP column compares
vs prior 15 months — NOT useful for T3 vs T2. But ranking by install volume
tells us WHICH keywords drive traffic per market.

Output: top 15 keywords per market by install count.
"""
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from parse_vn_number import parse_vn_number  # noqa: E402

MARKETS = ["JP", "TW", "VN", "ID", "US"]
ROOT = Path("Raw Data/UA/ASO/Play Console/Keyword")


def load_total(market: str) -> pd.DataFrame:
    path = ROOT / f"PPV+Install_Adr_KW_{market}_Total_2025_Q1-2026.csv"
    df = pd.read_csv(path)
    df.columns = ["keyword", "visitors", "visitors_pop", "installs", "installs_pop", "cr", "cr_pop"]
    df["visitors"] = df["visitors"].apply(parse_vn_number)
    df["installs"] = df["installs"].apply(parse_vn_number)
    return df


def main():
    for m in MARKETS:
        df = load_total(m)
        # Exclude aggregate rows
        filtered = df[~df["keyword"].isin(["Tất cả các cụm từ tìm kiếm", "Khác"])].copy()
        top = filtered.nlargest(15, "installs")
        total_installs = df.loc[df["keyword"] == "Tất cả các cụm từ tìm kiếm", "installs"].iloc[0]
        branded_installs = filtered[filtered["keyword"].str.contains("mazii|mazi|maji|mazzi|mazil", case=False, na=False)]["installs"].sum()
        branded_share = branded_installs / total_installs if total_installs else 0
        print(f"\n=== {m} ===  Total (15mo): {total_installs:,} installs | Branded share: {branded_share:.1%}")
        print(top[["keyword", "visitors", "installs", "installs_pop"]].to_string(index=False))


if __name__ == "__main__":
    main()
