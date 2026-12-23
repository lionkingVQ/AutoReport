#!/usr/bin/env python3
"""AA — phân bố đơn mua theo giờ VN: tính lại các số "Kết quả đọc được" của data-notes/admin-db.md từ hai CSV có sẵn trong repo.

Đọc (không gọi DB, không gọi mạng):
  - products/AA/Raw Data/AdminDB/AA_us_orders_by_hour_20261002.csv (kết quả của scripts/sql/aa_admindb_us_orders_by_hour.sql): đơn của user US theo giờ VN, 01/03-01/10/2026
  - products/AA/Raw Data/AdminDB/AA_orders_by_hour_daily_20260906_20261005.csv (kết quả của scripts/sql/aa_admindb_orders_by_hour_daily.sql): mọi nước, ngày x giờ VN, 06/09-05/10/2026
MÃ DỰNG LẠI ngày 28/10/2026 để tái lập các phép cộng khối giờ và trung bình mà lần đọc gốc (28/10/2026) làm bằng đoạn mã đọc CSV một lần, không lưu.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_orders_by_hour_check.py
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

from _kb_check import Checker, utf8

ROOT = Path(__file__).resolve().parents[3]
PRODUCT = "AA"
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
ADMIN = raw_dir("AdminDB", code=PRODUCT)
US_HOURLY = ADMIN / "AA_us_orders_by_hour_20261002.csv"
ALL_DAILY = ADMIN / "AA_orders_by_hour_daily_20260906_20261005.csv"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def pct(k, n):
    return 100.0 * k / n


def main():
    utf8()
    with open(US_HOURLY, encoding="utf-8-sig", newline="") as fh:
        us = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(fh)]
    rt = sum(r["realtime"] for r in us)
    allr = sum(r["all_rows"] for r in us)
    blk = sum(r["realtime"] for r in us if 7 <= r["gio_vn"] <= 12)
    blk_all = sum(r["all_rows"] for r in us if 7 <= r["gio_vn"] <= 12)
    peak = max(us, key=lambda r: r["realtime"])
    late_blk = sum(r["realtime"] for r in us if 16 <= r["gio_vn"] <= 19)
    q3 = sum(r["realtime_q3"] for r in us)
    q3_blk = sum(r["realtime_q3"] for r in us if 7 <= r["gio_vn"] <= 12)
    print(f"US 01/03-01/10: ghi nhận đúng lúc mua {rt}/{allr} dòng; 07:00-12:59 {blk}; đỉnh {peak['gio_vn']}h = {peak['realtime']}; 16:00-19:59 {late_blk}; quý 3 {q3_blk}/{q3}")

    days = []
    with open(ALL_DAILY, encoding="utf-8-sig", newline="") as fh:
        rd = csv.reader(fh)
        next(rd)
        for r in rd:
            if DATE.match(r[0]):
                days.append((date.fromisoformat(r[0]), float(r[1]), [float(v) for v in r[5:29]]))
    n_days = len(days)
    total = sum(d[1] for d in days)
    hs = [sum(d[2][h] for d in days) for h in range(24)]
    blocks = [sum(hs[i:i + 4]) / n_days / 4 for i in range(0, 24, 4)]
    wd = {}
    for d, tot, _ in days:
        wd.setdefault(d.weekday(), []).append(tot)
    wd_avg = {k: sum(v) / len(v) for k, v in wd.items()}
    print(f"mọi nước 06/09-05/10: {total:.0f} đơn trong {n_days} ngày; 00:00-10:59 {sum(hs[0:11]):.0f}; 12:00-17:59 {sum(hs[12:18]):.0f}")

    c = Checker("phân bố đơn theo giờ VN (data-notes/admin-db.md, mục 'File đã trích')")
    k = "admin-db.md US 01/03-01/10"
    c.add(f"{k}: đơn ghi nhận đúng lúc mua", rt, 922)
    c.add(f"{k}: 07:00-12:59, số đơn", blk, 422)
    c.add(f"{k}: 07:00-12:59, tỉ trọng", pct(blk, rt), 45.8, 0.05, "%")
    c.add(f"{k}: đỉnh giờ 10, số đơn", peak["realtime"] if peak["gio_vn"] == 10 else None, 87)
    c.add(f"{k}: đỉnh giờ 10, tỉ trọng", pct(peak["realtime"], rt), 9.4, 0.05, "%")
    c.add(f"{k}: 16:00-19:59, số đơn", late_blk, 28)
    c.add(f"{k}: 16:00-19:59, tỉ trọng", pct(late_blk, rt), 3.0, 0.05, "%")
    c.add(f"{k}: quý 3, 07:00-12:59 trên tổng ({q3_blk}/{q3})", pct(q3_blk, q3), 46.8, 0.05, "%")
    c.add(f"{k}: dùng cả {allr} dòng giao dịch, 07:00-12:59", pct(blk_all, allr), 45.1, 0.05, "%")
    c.add(f"{k}: tổng số dòng giao dịch kể cả ghi muộn", allr, 1291)
    k = "admin-db.md mọi nước 06/09-05/10"
    c.add(f"{k}: tổng đơn", total, 384)
    c.add(f"{k}: đơn mỗi ngày", total / n_days, 12.8, 0.05)
    c.add(f"{k}: đơn mỗi giờ", total / n_days / 24, 0.53, 0.005)
    c.add(f"{k}: 00:00-10:59, số đơn", sum(hs[0:11]), 239)
    c.add(f"{k}: 00:00-10:59, tỉ trọng", pct(sum(hs[0:11]), total), 62.2, 0.05, "%")
    c.add(f"{k}: 12:00-17:59, số đơn", sum(hs[12:18]), 47)
    c.add(f"{k}: 12:00-17:59, tỉ trọng", pct(sum(hs[12:18]), total), 12.2, 0.05, "%")
    for lab, b, kb in zip(("00-03", "04-07", "08-11", "12-15", "16-19", "20-23"), blocks, (0.68, 0.72, 0.72, 0.28, 0.31, 0.48)):
        c.add(f"{k}: khối {lab}h, đơn mỗi giờ mỗi ngày", b, kb, 0.005)
    c.add(f"{k}: Chủ nhật, đơn mỗi ngày", wd_avg[6], 16.6, 0.05)
    c.add(f"{k}: thứ Hai, đơn mỗi ngày", wd_avg[0], 13.6, 0.05)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
