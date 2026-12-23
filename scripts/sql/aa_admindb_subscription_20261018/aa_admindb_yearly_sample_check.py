#!/usr/bin/env python3
"""AA — mẫu gia hạn gói năm: số người đủ 1 năm, nhóm chưa đến hạn, cỡ mẫu từ 02/2027, khoảng tin cậy.

Đọc CSV của các câu aa_admindb_yearly_*.sql / aa_admindb_webhook_yearly_types.sql (đều là số tổng hợp, không có cột cá nhân) và so với số KB.
MÃ DỰNG LẠI ngày 28/10/2026 để tái lập các con số mục 2 của KB; các câu SQL là MÃ TRÍCH từ phiên phân tích 19/10/2026. Mỗi đầu vào là TUỲ CHỌN:
thiếu CSV nào thì các dòng kiểm tương ứng in "BỎ QUA". Phần khoảng tin cậy Wilson không cần CSV.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_yearly_sample_check.py \
      [--due-users X.csv] [--due-by-product X.csv] [--not-due X.csv] [--by-month X.csv] [--webhook X.csv]

Số KB được kiểm (insights/subscription-renewal-cancel.md mục 2): khoảng 17 người đủ 1 năm (iOS 14 gồm 8 `trial_yearly` và 2 `yearly_sale50`, Android 3),
859 dòng / 838 người chưa đến hạn (khoảng 2% đã đến hạn), cỡ mẫu 02/2026 và 03/2026, 3 lần EXPIRED/VOLUNTARY của `yearly_sale50`,
2-3 người gia hạn trên 18 = 11-17%, khoảng tin cậy 95% 3-39%.
"""
import argparse
import csv
import math
import sys

from _kb_check import Checker, utf8


def load(path):
    if not path:
        return None
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def wilson(k, n, z=1.959964):
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (centre - half), 100 * (centre + half)


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--due-users", help="CSV của aa_admindb_yearly_due_users.sql")
    ap.add_argument("--due-by-product", help="CSV của aa_admindb_yearly_due_by_product.sql")
    ap.add_argument("--not-due", help="CSV của aa_admindb_yearly_not_yet_due.sql")
    ap.add_argument("--by-month", help="CSV của aa_admindb_yearly_buyers_by_month.sql")
    ap.add_argument("--webhook", help="CSV của aa_admindb_webhook_yearly_types.sql")
    args = ap.parse_args()

    due, byp, nd, bym, wh = (load(args.due_users), load(args.due_by_product), load(args.not_due),
                             load(args.by_month), load(args.webhook))
    f2 = "subscription-renewal-cancel.md §2"
    c = Checker("mẫu gia hạn gói năm (các câu aa_admindb_yearly_*.sql)")

    due_ios = due_adr = due_total = ios_trial = None
    if due:
        by_pf = {r["pf"]: r for r in due}
        due_ios, due_adr = int(by_pf["ios"]["users"]), int(by_pf["android"]["users"])
        due_total, ios_trial = due_ios + due_adr, int(by_pf["ios"]["trial_rows"])
    c.add(f"{f2}: người iOS mua gói năm đủ 1 năm", due_ios, 14)
    c.add(f"{f2}: người Android (sau khi bỏ dòng thử tăng tốc)", due_adr, 3)
    c.add(f"{f2}: tổng người đủ 1 năm ('khoảng 17')", due_total, 17)
    c.add(f"{f2}: trong 14 người iOS, dòng gói dùng thử `trial_yearly`", ios_trial, 8)

    def due_by(pf, product):
        return None if byp is None else sum(int(r["due"]) for r in byp if r["platforms"] == pf and r["product_id"] == product)

    c.add(f"{f2}: iOS `artasy_sub_trial_yearly` (dòng mua trước 05/10/2025)", due_by("ios", "artasy_sub_trial_yearly"), 8)
    c.add(f"{f2}: iOS `artasy_sub_yearly_sale50` (dòng mua trước 05/10/2025)", due_by("ios", "artasy_sub_yearly_sale50"), 2)

    nd_rows = nd_users = share = None
    if nd:
        nd_rows, nd_users = int(nd[0]["yearly_rows_2026"]), int(nd[0]["users"])
        if due_total is not None:
            share = 100.0 * due_total / (due_total + nd_users)
    c.add(f"{f2}: dòng mua gói năm từ 20/10/2025 (chưa đến hạn)", nd_rows, 859)
    c.add(f"{f2}: người mua gói năm từ 20/10/2025", nd_users, 838)
    c.add(f"{f2}: tỉ lệ người mua gói năm đã đến hạn (KB: khoảng 2%)", share, 2, 0.5, "%")

    def month_n(pf, month):
        return None if bym is None else sum(int(r["n"]) for r in bym if r["platforms"] == pf and r["m"] == month)

    for month, kb_ios, kb_adr in [("2026-02", 28, 6), ("2026-03", 67, 17)]:
        c.add(f"{f2}: người mua {month[5:]}/2026, iOS", month_n("ios", month), kb_ios)
        c.add(f"{f2}: người mua {month[5:]}/2026, Android", month_n("android", month), kb_adr)

    exp_sale50 = None
    if wh is not None:
        exp_sale50 = sum(int(r["n"]) for r in wh if r["platforms"] == "ios" and r["raw_type"] == "EXPIRED/VOLUNTARY"
                         and r["product_id"] == "artasy_sub_yearly_sale50")
    c.add(f"{f2}: thông báo EXPIRED/VOLUNTARY của `yearly_sale50` trên iOS", exp_sale50, 3)

    # Khoảng tin cậy: 2 hoặc 3 người gia hạn trên mẫu số 18 (17 người trong DB + 1 người iOS mà ASC có, DB không có).
    lo2, _ = wilson(2, 18)
    _, hi3 = wilson(3, 18)
    c.add(f"{f2}: 2 người gia hạn / 18", 100.0 * 2 / 18, 11, 0.5, "%")
    c.add(f"{f2}: 3 người gia hạn / 18", 100.0 * 3 / 18, 17, 0.5, "%")
    c.add(f"{f2}: cận dưới khoảng tin cậy Wilson 95% (2/18)", lo2, 3, 0.5, "%")
    c.add(f"{f2}: cận trên khoảng tin cậy Wilson 95% (3/18)", hi3, 39, 0.5, "%")
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
