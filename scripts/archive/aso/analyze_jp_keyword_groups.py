"""Analyze JP Android keyword groups from Play Console Total file.

Group keywords by type and sum installs + weighted 15-month PoP.
"""
import re
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from parse_vn_number import parse_vn_number  # noqa: E402


def parse_pct(s):
    if pd.isna(s):
        return None
    s = str(s).strip().replace("%", "").replace("+", "").replace(".", "")
    s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def classify(kw: str) -> str:
    kw = str(kw).lower().strip()
    if kw in ["tất cả các cụm từ tìm kiếm", "khác"]:
        return "_skip"
    # Mazii branded + typos
    branded_patterns = ["mazii", "mazi", "maji", "mazzi", "mazil", "maazi", "mazy"]
    if any(p in kw for p in branded_patterns):
        return "Branded"
    # Japanese dictionary generic (Japanese chars or "dictionary" or "jisho" or "dict")
    if any(k in kw for k in ["辞書", "辞典", "dictionary", "dict", "jisho", "词典", "事典"]):
        return "Generic — Dictionary"
    # JLPT / learning
    if any(k in kw for k in ["jlpt", "n5", "n4", "n3", "n2", "n1", "学习", "学習", "benkyou", "勉強"]):
        return "JLPT / Learning"
    # Language-name generic (japanese, nihongo, 日本語, 日语, tiếng nhật)
    if any(k in kw for k in ["japanese", "nihongo", "日本語", "日语", "日文", "日語", "tiếng nhật", "jepang", "bahasa jepang"]):
        return "Generic — Language name"
    # Kanji / hiragana / katakana
    if any(k in kw for k in ["kanji", "漢字", "hiragana", "ひらがな", "katakana", "カタカナ"]):
        return "Kanji / Script"
    # Known competitor
    competitors = ["takoboto", "kanji study", "dũng mori", "migii", "jdict", "jmina", "mikun", "shirabe"]
    if any(c in kw for c in competitors):
        return "Competitor"
    # Brand noise (maps to "other Japanese word")
    return "Other"


def load(market: str) -> pd.DataFrame:
    path = Path(f"Raw Data/UA/ASO/Play Console/Keyword/PPV+Install_Adr_KW_{market}_Total_2025_Q1-2026.csv")
    df = pd.read_csv(path)
    df.columns = ["keyword", "visitors", "visitors_pop", "installs", "installs_pop", "cr", "cr_pop"]
    df["visitors"] = df["visitors"].apply(parse_vn_number)
    df["installs"] = df["installs"].apply(parse_vn_number)
    df["installs_pop_num"] = df["installs_pop"].apply(parse_pct)
    df["category"] = df["keyword"].apply(classify)
    return df


def main():
    df = load("JP")
    total = df.loc[df["keyword"] == "Tất cả các cụm từ tìm kiếm", "installs"].iloc[0]
    print(f"JP Total installs (15-month): {total:,}")

    grp = df[df["category"] != "_skip"].groupby("category").agg(
        installs=("installs", "sum"),
        visitors=("visitors", "sum"),
        n_keywords=("keyword", "count"),
    ).reset_index()
    grp["share"] = grp["installs"] / total * 100
    grp = grp.sort_values("installs", ascending=False)
    print("\n=== JP Android keyword groups (15-month total 2025+Q1/2026) ===")
    print(grp.to_string(index=False))

    # Top 5 keywords per category with their 15-month PoP trend
    print("\n=== Top 5 per category (install + 15mo PoP) ===")
    for cat in grp["category"]:
        sub = df[(df["category"] == cat)].nlargest(5, "installs")[["keyword", "installs", "installs_pop"]]
        print(f"\n--- {cat} ---")
        print(sub.to_string(index=False))


if __name__ == "__main__":
    main()
