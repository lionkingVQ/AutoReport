"""Convert Group A xlsx files to CSV in-place (delete source xlsx after).

- Single-sheet xlsx -> 1 CSV (same path, .csv suffix)
- 3 known pure-data multi-sheet xlsx -> N CSV (suffix __<sheet>) then delete xlsx
- 11 doc-style multi-sheet xlsx -> SKIPPED (kept as xlsx)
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

REPO_ROOT = Path(__file__).resolve().parents[1]

warnings.filterwarnings("ignore")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

ROOT = raw_dir(code=PROJECT)

SKIP_LIST = {
    "Mazii - Dữ liệu phỏng vấn - TW&VN.xlsx",
    "Mazii_Phỏng vấn định tính_Tính năng tra cứu.xlsx",
    "Phỏng vấn user Indonesia.xlsx",
    "[Mazii] Campaign - New Year Help ___ Better Me.xlsx",
    "[Mazii] Campaign Nhả vía đỗ đạt 0126.xlsx",
    "[Mazii] JLPT Flex Điểm Campaign 0825.xlsx",
    "[Mazii] Minicamp Tết Nguyên đán 2026.xlsx",
    "Mazii - Danh sách các tính năng.xlsx",
    "Kế hoạch 2026 - SanDK.xlsx",
    "Nghiên cứu ngành tiếng Nhật.xlsx",
    "[Mazii] Event Tracking.xlsx",
}

SPLIT_BY_SHEET = {
    "Retention.xlsx",
    "Retention_By_Country_Platform_D1_D7_D30.xlsx",
    "Traffic từ khoá.xlsx",
}


def safe(name: str) -> str:
    return "".join(c if c.isalnum() or c in "._- " else "_" for c in name).strip().replace(" ", "_")


def main() -> None:
    converted = []
    deleted = []
    skipped = []
    errors = []

    for xlsx in sorted(ROOT.rglob("*.xlsx")):
        if xlsx.name.startswith("~"):
            continue
        if xlsx.name in SKIP_LIST:
            skipped.append(xlsx)
            continue
        try:
            xl = pd.ExcelFile(xlsx)
            sheets = xl.sheet_names

            if xlsx.name in SPLIT_BY_SHEET or len(sheets) > 1:
                outs = []
                for sh in sheets:
                    df = pd.read_excel(xlsx, sheet_name=sh)
                    out = xlsx.parent / f"{xlsx.stem}__{safe(sh)}.csv"
                    df.to_csv(out, index=False, encoding="utf-8")
                    outs.append(out)
                converted.extend(outs)
                print(f"  split {xlsx.name} -> {len(outs)} CSV")
            else:
                df = pd.read_excel(xlsx)
                out = xlsx.with_suffix(".csv")
                df.to_csv(out, index=False, encoding="utf-8")
                converted.append(out)
                print(f"  ok {xlsx.relative_to(ROOT)}")

            xlsx.unlink()
            deleted.append(xlsx)
        except Exception as e:
            errors.append((xlsx, e))
            print(f"  ERR {xlsx}: {e}")

    print("\n" + "=" * 60)
    print(f"CSV files written: {len(converted)}")
    print(f"xlsx deleted:      {len(deleted)}")
    print(f"xlsx kept (Skip):  {len(skipped)}")
    print(f"Errors:            {len(errors)}")
    if skipped:
        print("\nSkipped (kept as xlsx):")
        for f in skipped:
            print(f"  {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
