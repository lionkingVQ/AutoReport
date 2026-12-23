"""Normalize all Business Metrics xlsx files to a unified 27-col schema.

Actions:
1. Split {mã dự án}_busMetrics_All_01-16_04_2026.xlsx into 5 core markets x 3 platforms + Other x 3 platforms.
2. Normalize all existing BM files: drop 5 cols (%CR_NU, %CR_FO, FO, ME Tool, Lương NS),
   rename to canonical names, recompute ARPPU = (Re - Admob) / Số đơn.
"""
import sys
import io
import warnings
from pathlib import Path

import pandas as pd

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

REPO_ROOT = Path(__file__).resolve().parents[1]

warnings.filterwarnings("ignore")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = raw_dir("Business Metrics", code=PROJECT)

SCHEMA = [
    "Date",
    "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn",
    "ARPU", "ARPPU", "%CR_Tổng",
    "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic",
    "ME tổng", "CPI tổng", "CPI Ads",
    "ME Ads Install", "ME Ads Non-Install", "ME Booking", "ME Branding",
    "Thuế", "Me/Re", "CAC", "LTV/CAC", "LTV/CAC NoAdmob",
]

DROP_COLS = ["%CR_NU", "%CR_FO", "FO", "ME Tool", "Lương NS"]

RENAME = {
    "Purchase Mobile": "Mobile",
    "Purchase Web": "Web",
    "Số Đơn": "Số đơn",
    "User Tổng": "User tổng",
    "ME Tổng": "ME tổng",
    "CPI Tổng": "CPI tổng",
}

CORE_COUNTRIES = {
    "Vietnam": "VN",
    "Japan": "JP",
    "Taiwan": "TW",
    "Indonesia": "ID",
    "United States": "US",
}
PLATFORMS = {"Android": "Adr", "iOS": "iOS", "Web": "Web"}

SUM_COLS = [
    "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn",
    "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic",
    "ME tổng", "ME Ads Install", "ME Ads Non-Install", "ME Booking", "ME Branding", "Thuế",
]


def to_num(s):
    return pd.to_numeric(s, errors="coerce")


def safe_div(a, b):
    a = to_num(a)
    b = to_num(b).replace(0, pd.NA)
    return a / b


def normalize(df: pd.DataFrame, recompute_ratios: bool = False) -> pd.DataFrame:
    """Apply schema normalization. If recompute_ratios=True, derive all ratios from sums
    (used after aggregation). Otherwise only recompute ARPPU."""
    df = df.rename(columns=RENAME)
    df = df.drop(columns=[c for c in DROP_COLS if c in df.columns], errors="ignore")

    if recompute_ratios:
        df["ARPU"] = safe_div(df.get("Re"), df.get("Số đơn"))
        df["ARPPU"] = safe_div(to_num(df.get("Re")) - to_num(df.get("Admob")), df.get("Số đơn"))
        df["%CR_Tổng"] = safe_div(df.get("Số đơn"), df.get("User tổng"))
        df["CPI tổng"] = safe_div(df.get("ME tổng"), df.get("User tổng"))
        df["CPI Ads"] = safe_div(df.get("ME Ads Install"), df.get("User Ads"))
        df["Me/Re"] = safe_div(df.get("ME tổng"), df.get("Re"))
        df["CAC"] = safe_div(df.get("ME tổng"), df.get("Số đơn"))
        # LTV/CAC, LTV/CAC NoAdmob: cannot recompute without LTV input — leave blank
        df["LTV/CAC"] = pd.NA
        df["LTV/CAC NoAdmob"] = pd.NA
    else:
        # only ensure ARPPU follows the canonical formula
        if all(c in df.columns for c in ["Re", "Admob", "Số đơn"]):
            df["ARPPU"] = safe_div(to_num(df["Re"]) - to_num(df["Admob"]), df["Số đơn"])

    for c in SCHEMA:
        if c not in df.columns:
            df[c] = pd.NA
    return df[SCHEMA]


def aggregate_other(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate non-core countries to one row per date (sum absolutes, recompute ratios)."""
    df = df.rename(columns=RENAME)
    df = df.drop(columns=[c for c in DROP_COLS if c in df.columns], errors="ignore")
    keep_sum = [c for c in SUM_COLS if c in df.columns]
    for c in keep_sum:
        df[c] = to_num(df[c])
    grouped = df.groupby("Date", as_index=False)[keep_sum].sum(min_count=1)
    return normalize(grouped, recompute_ratios=True)


def write_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8")


def _read_table(path: Path, sheet_name: str | None = None) -> pd.DataFrame:
    """Read either CSV or xlsx based on suffix."""
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path, sheet_name=sheet_name) if sheet_name else pd.read_excel(path)


def split_all_file() -> None:
    # Source may be either xlsx (legacy) or csv (post-conversion). Prefer csv.
    src_csv = BASE / "2026" / f"{FP}busMetrics_All_01-16_04_2026.csv"
    src_xlsx = BASE / "2026" / f"{FP}busMetrics_All_01-16_04_2026.xlsx"
    src = src_csv if src_csv.exists() else src_xlsx
    if not src.exists():
        print(f"\n[SPLIT] No source file found at {src_csv} or {src_xlsx} — skipping split")
        return
    df = _read_table(src, sheet_name="Export" if src.suffix == ".xlsx" else None)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    suffix = "T4(01-18)_2026"

    print(f"\n[SPLIT] Source: {src.name} | rows={len(df)}")
    for cc, code in CORE_COUNTRIES.items():
        for plat, plat_code in PLATFORMS.items():
            sub = df[(df["Country"] == cc) & (df["Platform"] == plat)].copy()
            if sub.empty:
                print(f"  skip {code}_{plat_code}: no rows")
                continue
            non_null_re = sub["Re"].notna().sum()
            if non_null_re == 0 and plat == "Web":
                print(f"  skip {code}_{plat_code}: 0 Re rows (empty)")
                continue
            sub = sub.drop(columns=["Country", "Platform"])
            out_df = normalize(sub, recompute_ratios=False)
            out_path = BASE / "2026" / f"{FP}busMetrics_{code}_{plat_code}_{suffix}.csv"
            write_csv(out_df, out_path)
            print(f"  wrote {out_path.name} ({len(out_df)} rows)")

    other = df[~df["Country"].isin(CORE_COUNTRIES.keys())].copy()
    for plat, plat_code in PLATFORMS.items():
        sub = other[other["Platform"] == plat].copy()
        if sub.empty:
            print(f"  skip Other_{plat_code}: no rows")
            continue
        sub = sub.drop(columns=["Country", "Platform"])
        out_df = aggregate_other(sub)
        out_path = BASE / "2026" / f"{FP}busMetrics_Other_{plat_code}_{suffix}.csv"
        write_csv(out_df, out_path)
        print(f"  wrote {out_path.name} ({len(out_df)} rows aggregated)")


def normalize_existing_files() -> None:
    targets = []
    for year in ["2025", "2026"]:
        for f in (BASE / year).glob("*.csv"):
            if "All_" in f.name:
                continue
            # skip files we just produced (T4(01-18)) — they are already normalized
            if "T4(01-18)" in f.name:
                continue
            targets.append(f)

    print(f"\n[NORMALIZE EXISTING] {len(targets)} files")
    for f in targets:
        try:
            df = pd.read_csv(f)
        except Exception as e:
            print(f"  ERR read {f.name}: {e}")
            continue
        before = len(df.columns)
        df_clean = normalize(df, recompute_ratios=False)
        write_csv(df_clean, f)
        print(f"  ok {f.name}: {before} -> {len(df_clean.columns)} cols")


if __name__ == "__main__":
    split_all_file()
    normalize_existing_files()
    print("\nDone.")
