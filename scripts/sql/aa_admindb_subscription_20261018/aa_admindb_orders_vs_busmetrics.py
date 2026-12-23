#!/usr/bin/env python3
"""AA — số đơn trong DB admin chỉ bằng khoảng 63% cột `Số đơn` của BusMetrics: tính lại từ file có sẵn trong repo.

Đọc (không gọi DB, không gọi mạng):
  - BusMetrics:  products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_<thị trường>_<iOS|Adr>_Q<n>_2026.csv (cột `Số đơn`, cộng mọi thị trường)
  - DB, 30 ngày: products/AA/Raw Data/AdminDB/AA_orders_by_hour_daily_20260906_20261005.csv (kết quả của scripts/sql/aa_admindb_orders_by_hour_daily.sql)
  - cơ cấu gói:  products/AA/Raw Data/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv (cột `Order number`, `Renew User`)
  - DB, tháng 09 (TUỲ CHỌN): CSV của aa_admindb_orders_sep_vn.sql (--orders-sep; cột platforms, n) — chính câu của lần đối chiếu gốc 13/10/2026 — hoặc CSV của
    scripts/sql/aa_admindb_orders_daily.sql (--orders-daily; cột ngay_vn, nen_tang, all_rows). Kết quả lần chạy 13/10 không còn trong repo,
    nên thiếu cả hai CSV thì các dòng tháng 09 phía DB in "BỎ QUA".
MÃ DỰNG LẠI ngày 28/10/2026 để tái lập phép đối chiếu 28/10/2026 trong data-notes/admin-db.md (lần đó đọc CSV một lần, không lưu mã).

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_vs_busmetrics.py [--orders-sep <CSV> | --orders-daily <CSV>]
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

from _kb_check import Checker, utf8

ROOT = Path(__file__).resolve().parents[3]
PRODUCT = "AA"
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir, file_prefix  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
RAW = raw_dir(code=PRODUCT)
BM_DIR = RAW / "Business Metrics" / "2026"
DB_HOURLY = RAW / "AdminDB" / "AA_orders_by_hour_daily_20260906_20261005.csv"
PKG_MIX = RAW / "Business Metrics" / "Sales Package Structure" / "2026" / (file_prefix(PRODUCT) + "salesPkgMix_daily_2026.csv")
BM_NAME = re.compile("^" + re.escape(file_prefix(PRODUCT)) + r"busMetrics_(.+)_(iOS|Adr)_Q[1-4]_2026\.csv$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def bm_orders(lo, hi):
    """Tổng `Số đơn` theo nền tảng (iOS / Adr) cho ngày lo..hi (chuỗi YYYY-MM-DD), cộng mọi thị trường."""
    out = defaultdict(float)
    files = 0
    for p in sorted(BM_DIR.glob(file_prefix(PRODUCT) + "busMetrics_*_Q*_2026.csv")):
        m = BM_NAME.match(p.name)
        if not m:
            continue
        files += 1
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                v = (r.get("Số đơn") or "").strip()
                if v and lo <= r["Date"] <= hi:
                    out[m.group(2)] += float(v)
    return out, files


def db_hourly_window():
    """Tổng đơn DB theo nền tảng trong file theo ngày x giờ (bỏ dòng trung bình)."""
    ios = adr = days = 0
    with open(DB_HOURLY, encoding="utf-8-sig", newline="") as fh:
        rd = csv.reader(fh)
        next(rd)
        for r in rd:
            if DATE.match(r[0]):
                ios, adr, days = ios + float(r[3]), adr + float(r[4]), days + 1
    return ios, adr, days


def db_daily_month(path, prefix):
    ios = adr = 0
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["ngay_vn"].startswith(prefix):
                if r["nen_tang"] == "ios":
                    ios += int(float(r["all_rows"]))
                elif r["nen_tang"] == "android":
                    adr += int(float(r["all_rows"]))
    return ios, adr


def db_sep_month(path):
    ios = adr = 0
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["platforms"] == "ios":
                ios += int(float(r["n"]))
            elif r["platforms"] == "android":
                adr += int(float(r["n"]))
    return ios, adr


def pkg_mix_month(prefix):
    orders = renew = 0.0
    with open(PKG_MIX, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["Date"].startswith(prefix):
                orders += float(r["Order number"] or 0)
                renew += float(r["Renew User"] or 0)
    return orders, renew


def ratio(a, b):
    return None if a is None or not b else 100.0 * a / b


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--orders-sep", help="CSV của aa_admindb_orders_sep_vn.sql (đơn DB tháng 09/2026 theo ngày VN, cột platforms, n)")
    ap.add_argument("--orders-daily", help="CSV của aa_admindb_orders_daily.sql (đơn DB theo ngày VN; cộng tháng 09/2026)")
    args = ap.parse_args()

    sep, nfiles = bm_orders("2026-09-01", "2026-09-30")
    win, _ = bm_orders("2026-09-06", "2026-10-05")
    d_ios, d_adr, d_days = db_hourly_window()
    print(f"BusMetrics: {nfiles} file; tháng 09: iOS {sep['iOS']:.0f}, Android {sep['Adr']:.0f}; 06/09-05/10: iOS {win['iOS']:.0f}, Android {win['Adr']:.0f}")
    print(f"DB 06/09-05/10 ({d_days} ngày VN): iOS {d_ios:.0f}, Android {d_adr:.0f}")
    s_ios = s_adr = None
    if args.orders_sep:
        s_ios, s_adr = db_sep_month(args.orders_sep)
    elif args.orders_daily:
        s_ios, s_adr = db_daily_month(args.orders_daily, "2026-09")
    if s_ios is not None:
        print(f"DB tháng 09 theo ngày VN: iOS {s_ios}, Android {s_adr}")
    pk_orders, pk_renew = pkg_mix_month("2026-09")
    print(f"cơ cấu gói tháng 09: Order number {pk_orders:.0f}, Renew User {pk_renew:.0f}")

    c = Checker("số đơn DB so với BusMetrics (data-notes/admin-db.md, bẫy 'Số đơn trong DB chỉ bằng khoảng 63%')")
    f = "admin-db.md bẫy 'Số đơn'"
    c.add(f"{f}: BusMetrics tháng 09, tổng", sep["iOS"] + sep["Adr"], 586)
    c.add(f"{f}: BusMetrics tháng 09, iOS", sep["iOS"], 537)
    c.add(f"{f}: BusMetrics tháng 09, Android", sep["Adr"], 49)
    tot_db_sep = None if s_ios is None else s_ios + s_adr
    c.add(f"{f}: DB tháng 09, tổng (ngày VN)", tot_db_sep, 372)
    c.add(f"{f}: DB tháng 09, iOS", s_ios, 333)
    c.add(f"{f}: DB tháng 09, Android", s_adr, 39)
    c.add(f"{f}: DB / BusMetrics tháng 09", ratio(tot_db_sep, sep["iOS"] + sep["Adr"]), 63.5, 0.05, "%")
    c.add(f"{f}: DB / BusMetrics tháng 09, iOS", ratio(s_ios, sep["iOS"]), 62.0, 0.05, "%")
    c.add(f"{f}: DB / BusMetrics tháng 09, Android", ratio(s_adr, sep["Adr"]), 79.6, 0.05, "%")
    c.add(f"{f}: số ngày VN trong cửa sổ 06/09-05/10", d_days, 30)
    c.add(f"{f}: DB 06/09-05/10, tổng", d_ios + d_adr, 384)
    c.add(f"{f}: DB 06/09-05/10, iOS", d_ios, 348)
    c.add(f"{f}: DB 06/09-05/10, Android", d_adr, 36)
    c.add(f"{f}: BusMetrics 06/09-05/10, tổng", win["iOS"] + win["Adr"], 609)
    c.add(f"{f}: BusMetrics 06/09-05/10, iOS", win["iOS"], 556)
    c.add(f"{f}: BusMetrics 06/09-05/10, Android", win["Adr"], 53)
    c.add(f"{f}: DB / BusMetrics 06/09-05/10", ratio(d_ios + d_adr, win["iOS"] + win["Adr"]), 63.1, 0.05, "%")
    c.add(f"{f}: cơ cấu gói T9/2026, Order number", pk_orders, 587)
    c.add(f"{f}: cơ cấu gói T9/2026, Renew User", pk_renew, 296)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
