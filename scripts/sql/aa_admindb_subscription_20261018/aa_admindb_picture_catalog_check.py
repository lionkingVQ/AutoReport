#!/usr/bin/env python3
"""AA — kiểm số tranh trong danh mục tranh của DB admin: tổng số tranh và số tranh free đang dùng.

Đọc file trích có sẵn products/AA/Raw Data/AdminDB/AA_picture_catalog_20261002.csv (kết quả của scripts/sql/aa_admindb_picture_catalog.sql); không gọi DB.
MÃ DỰNG LẠI ngày 28/10/2026 để tái lập hai số của data-notes/admin-db.md: `picture` (1.464) và "chỉ 28 tranh đang dùng là free"
(lần gốc 02/10/2026 lọc cột purchase = free và is_deleted = 0 trong cùng file bằng pandas, không lưu mã).

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_picture_catalog_check.py [--in <CSV khác>]
"""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

from _kb_check import Checker, utf8

ROOT = Path(__file__).resolve().parents[3]
PRODUCT = "AA"
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
DEFAULT = raw_dir("AdminDB", code=PRODUCT) / "AA_picture_catalog_20261002.csv"


def is_true(v):
    return (v or "").strip().lower() in ("1", "true", "1.0")


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", default=str(DEFAULT), help="CSV danh mục tranh (mặc định: bản 02/10/2026 trong Raw Data/AdminDB)")
    args = ap.parse_args()

    with open(args.inp, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    live = [r for r in rows if not is_true(r["is_deleted"])]
    free_live = [r for r in live if r["purchase"] == "free"]
    n_cat = Counter(len([x for x in (r["categories"] or "").split("|") if x]) for r in rows)
    n_cat_live = Counter(len([x for x in (r["categories"] or "").split("|") if x]) for r in live)
    print(f"{len(rows)} tranh; đã xoá: {len(rows) - len(live)}; đang dùng: {len(live)}; free đang dùng: {len(free_live)}")
    print(f"số chủ đề mỗi tranh (mọi tranh): {dict(sorted(n_cat.items()))}; (tranh đang dùng): {dict(sorted(n_cat_live.items()))}")
    print("giá trị is_deleted:", dict(Counter(r["is_deleted"] for r in rows)), "| giá trị purchase:", dict(Counter(r["purchase"] for r in rows)))
    free_ci = [r for r in live if (r["purchase"] or "").lower() == "free"]
    print(f"LƯU Ý: cột purchase có cả 'Free'/'Premium' viết hoa; không phân biệt hoa thường thì tranh free đang dùng là {len(free_ci)} "
          f"(KB tính 28 = chỉ giá trị 'free' viết thường; MySQL gộp hoa/thường nên đếm ra 33 tranh free kể cả đã xoá)")

    c = Checker("danh mục tranh (data-notes/admin-db.md)")
    c.add("admin-db.md bảng: picture (số tranh trong file trích)", len(rows), 1464)
    c.add("admin-db.md bẫy: tranh free đang dùng (purchase = free, chưa xoá)", len(free_live), 28)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
