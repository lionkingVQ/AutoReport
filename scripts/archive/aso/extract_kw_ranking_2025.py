"""Extract top keywords ranking context from Market Metrics 2025."""
from pathlib import Path
import pandas as pd

MARKETS = ["JP", "TW", "VN", "ID"]  # US not available
ROOT = Path("Raw Data/Market Metrics/2025/kw Ranking")


def load(market: str) -> pd.DataFrame:
    path = ROOT / f"MA_kwRanking_{market}_2025.csv"
    df = pd.read_csv(path, sep="\t", encoding="utf-16", on_bad_lines="skip")
    return df


def main():
    for m in MARKETS:
        df = load(m)
        # Top 15 by KW Downloads Absolute
        if "KW Downloads (Absolute)" in df.columns:
            top = df.nlargest(15, "KW Downloads (Absolute)")
            print(f"\n=== {m} — Top 15 by KW Downloads (2025 snapshot) ===")
            cols = ["Keyword", "Rank (for App)", "Traffic Score", "KW Downloads (Absolute)",
                    "KW Downloads (% of Total)", "KW Downloads (PoP % Growth)", "Keyword Type",
                    "Paid Search State"]
            cols = [c for c in cols if c in df.columns]
            print(top[cols].to_string(index=False, max_colwidth=30))


if __name__ == "__main__":
    main()
