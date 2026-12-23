#!/usr/bin/env python3
"""AA — tỉ lệ người mua gói tháng LẦN ĐẦU trên iOS có thêm một dòng mua gói tháng sau đó, theo DB admin (bảng purchase).

Đoạn Python xử lý CSV của câu `aa_admindb_purchase_sub_rows.sql`.
MÃ TRÍCH từ phiên phân tích 05/10/2026 (bản gốc dùng pandas, không còn trong repo); dựng lại ngày 28/10/2026 bằng thư viện chuẩn.
Quy tắc giữ nguyên bản gốc: chỉ tính dòng có purchase_date từ 2025-01-01 (loại dòng 1970-01-01); mỗi người lấy dòng iOS ĐẦU TIÊN, và chỉ
tính nếu đó là gói tháng; "gia hạn" = người đó có dòng iOS gói tháng cách dòng đầu từ 20 ngày trở lên; chỉ tính lứa có dòng đầu đến trước
2026-08-17 (00:00). DB ghi gia hạn iOS không đủ, nên đây là CẬN DƯỚI so với App Store Connect.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_monthly_cohort_renewal.py --in <CSV của câu SQL>

Số KB được kiểm (insights/subscription-renewal-cancel.md mục 9): lứa gộp ~25% so với 43% của ASC; theo lứa tháng 01-04/2026 và cỡ mẫu.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime

from _kb_check import Checker, utf8

ASC_POOLED = 43.0  # tỉ lệ trả lần hai gói tháng iOS theo ASC (KB mục 1), để so tỉ số DB/ASC


def pct(k, n):
    return 100.0 * k / n if n else None


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True, help="CSV do câu aa_admindb_purchase_sub_rows.sql xuất ra")
    ap.add_argument("--until", default="2026-08-17", help="chỉ tính lứa có dòng đầu trước ngày này (bản gốc: 2026-08-17)")
    ap.add_argument("--pooled-from", default="2026-05-08", help="đầu cửa sổ gộp để so với ASC (bản gốc: 2026-05-08)")
    args = ap.parse_args()
    until, pooled_from = datetime.fromisoformat(args.until), datetime.fromisoformat(args.pooled_from)
    floor = datetime(2025, 1, 1)

    rows = defaultdict(list)  # người -> [(thời điểm mua, gói tháng?)] chỉ iOS
    with open(args.inp, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["platforms"] != "ios":
                continue
            t = datetime.fromisoformat(r["purchase_date"].strip())
            if t >= floor:
                rows[r["dbid_hash"]].append((t, "monthly" in r["product_id"]))

    cohort = []  # (thời điểm dòng đầu, có gia hạn)
    for u, lst in rows.items():
        lst.sort(key=lambda x: x[0])
        first_t, first_monthly = lst[0]
        if not first_monthly:
            continue
        renew = any(m and (t - first_t).days >= 20 for t, m in lst)
        if first_t <= until:
            cohort.append((first_t, renew))

    by_month = defaultdict(lambda: [0, 0])
    for t, renew in cohort:
        by_month[t.strftime("%Y-%m")][0] += 1
        by_month[t.strftime("%Y-%m")][1] += renew
    print(f"{len(rows)} người có dòng mua iOS gói thuê bao từ {floor.date()}; lứa gói tháng tới {until.date()}: {len(cohort)} người")
    print(f"{'tháng':<8}{'n':>6}{'gia hạn':>9}{'%':>7}")
    for m in sorted(by_month):
        n, k = by_month[m]
        print(f"{m:<8}{n:>6}{k:>9}{pct(k, n):>7.1f}")
    pooled = [x for x in cohort if x[0] >= pooled_from]
    pn, pk = len(pooled), sum(1 for x in pooled if x[1])
    print(f"gộp {pooled_from.date()} - {until.date()}: n={pn}, gia hạn={pk}, {pct(pk, pn):.1f}%")

    # ---- tự kiểm với số KB (subscription-renewal-cancel.md §9; nguồn gốc: ghi chú phiên 05/10, bản KB chưa kiểm lại) ----
    c = Checker("gia hạn gói tháng iOS theo DB admin (câu aa_admindb_purchase_sub_rows.sql)")
    f9 = "subscription-renewal-cancel.md §9 DB ghi gia hạn không đủ"
    for m, n_kb, p_kb in [("2026-01", 58, 26), ("2026-02", 41, 32), ("2026-03", 118, 34), ("2026-04", 102, 25)]:
        n, k = by_month.get(m, [0, 0])
        c.add(f"{f9}: lứa {m[5:]}/2026, cỡ mẫu n", n if n else None, n_kb)
        c.add(f"{f9}: lứa {m[5:]}/2026, tỉ lệ", pct(k, n), p_kb, 0.5, "%")
    c.add(f"{f9}: lứa 08/05-17/08 gộp (KB: khoảng 25%)", pct(pk, pn), 25, 0.5, "%")
    ratio = None if not pn else (pk / pn * 100.0) / ASC_POOLED
    c.add(f"{f9}: tỉ số DB/ASC gộp (24,8%/43%; KB: 0,5-0,67, kiểm giữa khoảng)", ratio, 0.585, 0.085)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
