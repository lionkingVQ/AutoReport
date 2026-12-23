"""Cleanup phase: delete xlsx files that already have CSV counterparts.

Use after xlsx_to_csv_inplace.py — if file lock prevented unlink during conversion.
Also retries problematic files (app-reviews.xlsx) using calamine engine.
"""
import sys
import io
import gc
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


def has_csv_counterpart(xlsx: Path) -> bool:
    if xlsx.name in SPLIT_BY_SHEET:
        # at least one __sheet.csv exists
        return any(xlsx.parent.glob(f"{xlsx.stem}__*.csv"))
    return xlsx.with_suffix(".csv").exists()


def main() -> None:
    deleted = []
    still_locked = []
    no_csv = []
    converted_now = []

    for xlsx in sorted(ROOT.rglob("*.xlsx")):
        if xlsx.name.startswith("~") or xlsx.name in SKIP_LIST:
            continue

        # If no CSV yet, try converting (handles app-reviews via calamine)
        if not has_csv_counterpart(xlsx):
            try:
                # try default engine first
                try:
                    df = pd.read_excel(xlsx)
                except Exception:
                    df = pd.read_excel(xlsx, engine="calamine")
                df.to_csv(xlsx.with_suffix(".csv"), index=False, encoding="utf-8")
                converted_now.append(xlsx)
                gc.collect()
            except Exception as e:
                no_csv.append((xlsx, e))
                print(f"  STILL CANNOT CONVERT {xlsx.name}: {e}")
                continue

        # Now try to delete
        try:
            gc.collect()
            xlsx.unlink()
            deleted.append(xlsx)
        except OSError as e:
            still_locked.append((xlsx, e))

    print("\n" + "=" * 60)
    print(f"Converted now (retry):    {len(converted_now)}")
    print(f"Deleted xlsx:             {len(deleted)}")
    print(f"Still locked:             {len(still_locked)}")
    print(f"No CSV (conversion fail): {len(no_csv)}")
    if still_locked:
        print("\nStill locked (close VS Code preview / Excel and re-run):")
        for f, _ in still_locked:
            print(f"  {f.relative_to(ROOT)}")
    if no_csv:
        print("\nConversion failed:")
        for f, e in no_csv:
            print(f"  {f.relative_to(ROOT)}: {e}")


if __name__ == "__main__":
    main()
