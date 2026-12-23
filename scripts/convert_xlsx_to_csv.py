"""
convert_xlsx_to_csv.py — Convert xlsx files trong Raw Data/ sang CSV.

Lý do: CSV nhẹ hơn xlsx ~20-30%, parse nhanh hơn, không warning openpyxl,
và dễ scan bằng Grep/Read tools trước khi extract.

Output: mirror folder `Raw Data/_csv/` (preserve cấu trúc).
Ví dụ: `Raw Data/Business Metrics/2026/{mã dự án}_busMetrics_JP_iOS_Q1_2026.xlsx`
    →  `Raw Data/_csv/Business Metrics/2026/{mã dự án}_busMetrics_JP_iOS_Q1_2026.csv`

Incremental: skip nếu CSV tồn tại và newer hơn xlsx source.

Cách dùng:
    python scripts/convert_xlsx_to_csv.py                     # convert toàn bộ Raw Data
    python scripts/convert_xlsx_to_csv.py --folder "Business Metrics"   # chỉ folder BM
    python scripts/convert_xlsx_to_csv.py --force             # overwrite tất cả
    python scripts/convert_xlsx_to_csv.py --dry-run           # preview, không ghi

Khi nhận data mới: chạy script này trước khi phân tích.
"""

import argparse
import os
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import pandas as pd

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

RAW_DATA_DIR = raw_dir(code=PROJECT)
CSV_MIRROR_DIR = RAW_DATA_DIR / "_csv"


def find_xlsx_files(root: Path, folder_filter: str | None = None):
    """Yield all .xlsx files under root, except trong _csv/ và _filtered/."""
    for path in root.rglob("*.xlsx"):
        # Skip mirror folders + hidden
        parts = path.parts
        if any(p.startswith(("_csv", "_filtered", "~$", ".")) for p in parts):
            continue
        # Skip temp lock files (~$abc.xlsx)
        if path.name.startswith("~$"):
            continue
        if folder_filter and folder_filter.lower() not in str(path).lower():
            continue
        yield path


def target_csv_path(xlsx_path: Path) -> Path:
    """Map xlsx → csv under _csv/ mirror."""
    rel = xlsx_path.relative_to(RAW_DATA_DIR)
    return CSV_MIRROR_DIR / rel.with_suffix(".csv")


def needs_convert(xlsx: Path, csv: Path, force: bool) -> bool:
    if force or not csv.exists():
        return True
    return xlsx.stat().st_mtime > csv.stat().st_mtime


def convert_one(xlsx: Path, csv: Path, dry_run: bool) -> tuple[bool, str]:
    """Return (success, message). Xử lý multi-sheet: nếu >1 sheet → tạo
    multiple CSV với suffix `__<sheetname>`. Error khi đọc 1 sheet không làm
    crash toàn bộ batch."""
    try:
        xl = pd.ExcelFile(xlsx)
        sheets = xl.sheet_names
    except Exception as e:
        return False, f"  ❌ {xlsx}: ExcelFile error ({type(e).__name__}: {e})"

    if dry_run:
        return True, f"  [DRY] {xlsx.name} → {csv.relative_to(RAW_DATA_DIR)}"

    csv.parent.mkdir(parents=True, exist_ok=True)
    xlsx_size = xlsx.stat().st_size
    total_csv_size = 0
    sheets_ok = sheets_fail = 0

    def _try_read(sheet_name):
        """Try multiple engines/fallback if openpyxl fails on styled cells."""
        try:
            return pd.read_excel(xlsx, sheet_name=sheet_name)
        except (TypeError, ValueError, Exception) as e1:
            # Fallback: calamine engine (faster + more tolerant) if available
            try:
                return pd.read_excel(xlsx, sheet_name=sheet_name, engine="calamine")
            except Exception:
                raise e1

    if len(sheets) == 1:
        try:
            df = _try_read(sheets[0])
            df.to_csv(csv, index=False, encoding="utf-8-sig")
            total_csv_size = csv.stat().st_size
            sheets_ok = 1
        except Exception as e:
            return False, f"  ❌ {xlsx}: read sheet '{sheets[0]}' failed ({type(e).__name__}: {e})"
    else:
        base = csv.with_suffix("")
        for s in sheets:
            try:
                df = _try_read(s)
                safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in s)
                out = base.parent / f"{base.name}__{safe}.csv"
                df.to_csv(out, index=False, encoding="utf-8-sig")
                total_csv_size += out.stat().st_size
                sheets_ok += 1
            except Exception as e:
                sheets_fail += 1
                print(f"    ⚠️  sheet '{s}' failed: {type(e).__name__}: {e}")

    if sheets_ok == 0:
        return False, f"  ❌ {xlsx}: all sheets failed"

    ratio = total_csv_size / xlsx_size if xlsx_size else 0
    sheet_info = f" [{sheets_ok}/{len(sheets)} sheets]" if len(sheets) > 1 else ""
    return True, (
        f"  ✓ {xlsx.name:55s} | xlsx={xlsx_size/1024:6.1f}KB → "
        f"csv={total_csv_size/1024:6.1f}KB ({ratio*100:.0f}%){sheet_info}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--folder", help="Chỉ convert files trong subfolder khớp (e.g., 'Business Metrics')")
    ap.add_argument("--force", action="store_true", help="Overwrite CSV đã có kể cả khi newer")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ preview, không ghi file")
    args = ap.parse_args()

    if not RAW_DATA_DIR.is_dir():
        print(f"❌ Không tìm thấy {RAW_DATA_DIR}/ — chạy từ mazii-strategy root.")
        sys.exit(1)

    xlsx_files = list(find_xlsx_files(RAW_DATA_DIR, args.folder))
    total = len(xlsx_files)
    print(f"Found {total} xlsx files" + (f" matching '{args.folder}'" if args.folder else ""))

    converted = skipped = failed = 0
    total_xlsx_kb = total_csv_kb = 0

    for i, xlsx in enumerate(sorted(xlsx_files), 1):
        csv = target_csv_path(xlsx)
        if not needs_convert(xlsx, csv, args.force):
            skipped += 1
            continue
        ok, msg = convert_one(xlsx, csv, args.dry_run)
        print(f"[{i}/{total}] {msg}")
        if ok:
            converted += 1
            if not args.dry_run:
                total_xlsx_kb += xlsx.stat().st_size / 1024
                if csv.exists():
                    total_csv_kb += csv.stat().st_size / 1024
        else:
            failed += 1

    print(
        f"\nSummary: converted={converted}, skipped (up-to-date)={skipped}, failed={failed}"
    )
    if total_xlsx_kb and not args.dry_run:
        savings = (1 - total_csv_kb / total_xlsx_kb) * 100
        print(f"Size: xlsx={total_xlsx_kb:.0f}KB → csv={total_csv_kb:.0f}KB (saved {savings:.0f}%)")
    print(f"Output: {CSV_MIRROR_DIR}/")


if __name__ == "__main__":
    main()
