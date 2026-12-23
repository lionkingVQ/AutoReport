"""JP keyword ranking deep audit.

Cross-reference Market Metrics 2025 ranking with Play Console Keyword Total 15-mo.
"""
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from parse_vn_number import parse_vn_number  # noqa: E402


def load_ranking():
    df = pd.read_csv(
        "Raw Data/Market Metrics/2025/kw Ranking/MA_kwRanking_JP_2025.csv",
        sep="\t", encoding="utf-16", on_bad_lines="skip"
    )
    return df


def load_pc_total():
    df = pd.read_csv("Raw Data/UA/ASO/Play Console/Keyword/PPV+Install_Adr_KW_JP_Total_2025_Q1-2026.csv")
    df.columns = ["keyword", "visitors", "visitors_pop", "installs", "installs_pop", "cr", "cr_pop"]
    df["visitors"] = df["visitors"].apply(parse_vn_number)
    df["installs"] = df["installs"].apply(parse_vn_number)
    return df


def main():
    rank = load_ranking()
    pc = load_pc_total()

    print("=" * 80)
    print("1. RANK DISTRIBUTION — 106 keywords tracked Sensor Tower JP 2025")
    print("=" * 80)
    rank["rank_bucket"] = pd.cut(
        rank["Rank (for App)"].fillna(999),
        bins=[0, 1, 5, 10, 20, 50, 100, 999],
        labels=["Rank 1", "Rank 2-5", "Rank 6-10", "Rank 11-20", "Rank 21-50", "Rank 51-100", "Rank >100"]
    )
    dist = rank.groupby(["rank_bucket", "Paid Search State"], observed=True).size().unstack(fill_value=0)
    print(dist)

    print()
    print("=" * 80)
    print("2. TOP 20 KEYWORDS BY RANK (1-10, Mazii đang rank cao)")
    print("=" * 80)
    top_rank = rank[rank["Rank (for App)"] <= 10].sort_values("Rank (for App)")
    cols = ["Keyword", "Rank (for App)", "Traffic Score", "KW Downloads (Absolute)",
            "KW Downloads (PoP % Growth)", "Keyword Type", "Paid Search State"]
    print(top_rank[cols].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("3. THREATENED/CRITICAL KEYWORDS (có paid pressure + rank<=50)")
    print("=" * 80)
    threat = rank[
        (rank["Paid Search State"].isin(["Critical", "Threatened"])) &
        (rank["Rank (for App)"] <= 50)
    ].sort_values(["Paid Search State", "Rank (for App)"])
    print(threat[cols].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("4. COMPETITOR KEYWORDS (8 keywords tracked as competitor app names)")
    print("=" * 80)
    comp = rank[rank["Keyword Type"] == "Competitor"].sort_values("Rank (for App)")
    print(comp[cols].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("5. BRANDED KEYWORDS (13 keywords Mazii branded + typo)")
    print("=" * 80)
    brand = rank[rank["Keyword Type"] == "Branded"].sort_values("Rank (for App)")
    print(brand[cols].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("6. RANK 7-DAY CHANGE — keywords có rank thay đổi lớn (cuối 2025)")
    print("=" * 80)
    moved = rank[rank["Rank (7-Day Change)"].notna()].copy()
    moved = moved.sort_values("Rank (7-Day Change)")
    print("Top tụt hạng nặng nhất (Rank 7-Day Change = số âm tức rank tụt):")
    print(moved.head(15)[["Keyword", "Rank (for App)", "Rank (7-Day Change)", "KW Downloads (Absolute)", "Paid Search State"]].to_string(index=False, max_colwidth=30))
    print()
    print("Top tăng rank (số dương tức rank cải thiện):")
    print(moved.tail(10)[["Keyword", "Rank (for App)", "Rank (7-Day Change)", "KW Downloads (Absolute)", "Paid Search State"]].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("7. CROSS-REF: Keywords có install Play Console 15-mo LỚN + trạng thái 2025")
    print("=" * 80)
    pc_top = pc[~pc["keyword"].isin(["Tất cả các cụm từ tìm kiếm", "Khác"])].nlargest(25, "installs")
    # Match with rank
    merged = pc_top.merge(
        rank[["Keyword", "Rank (for App)", "Paid Search State", "Keyword Type", "KW Downloads (PoP % Growth)"]],
        left_on="keyword", right_on="Keyword", how="left"
    )
    cols = ["keyword", "installs", "installs_pop", "Rank (for App)", "Paid Search State", "Keyword Type"]
    print(merged[cols].to_string(index=False, max_colwidth=30))

    print()
    print("=" * 80)
    print("8. KEYWORDS LAI: có download 2025 nhưng không có install 15-mo (potential mất hẳn)")
    print("=" * 80)
    rank_with_downloads = rank[rank["KW Downloads (Absolute)"] > 50].copy()
    merged2 = rank_with_downloads.merge(
        pc[["keyword", "installs"]], left_on="Keyword", right_on="keyword", how="left"
    )
    lost = merged2[merged2["installs"].isna()].sort_values("KW Downloads (Absolute)", ascending=False)
    print(lost[["Keyword", "Rank (for App)", "KW Downloads (Absolute)", "Keyword Type", "Paid Search State"]].head(15).to_string(index=False, max_colwidth=30))


if __name__ == "__main__":
    main()
