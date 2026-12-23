#!/usr/bin/env python3
"""AA — người mua lần đầu trên iOS tắt tự gia hạn sau bao lâu kể từ lúc mua.

Đoạn Python xử lý CSV của câu `aa_admindb_ios_buyers_autorenew.sql`.
MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc dùng pandas, không còn trong repo); dựng lại ngày 28/10/2026 bằng thư viện chuẩn.
Bản gốc chia mẫu số theo "người đã quan sát đủ thời gian" (bảng 1 và 2 bên dưới). Các số mục 3 của KB ghi "tính lại 28/10" khớp với cách chia cho
MỌI người mua (bảng 3) và, riêng số 7 ngày theo gói, cho người mua đến hết 28/09 (bảng 4); hai cách đều in ra để thấy số nào ứng với cách nào.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_buyers_autorenew.py --in <CSV của câu SQL>

Số KB được kiểm (insights/subscription-renewal-cancel.md): mục 2 ("Cận trên gián tiếp"), mục 3 nguồn 2, dòng 4 của bảng tóm tắt.
"""
import argparse
import csv
import sys
from datetime import datetime

from _kb_check import Checker, utf8


def to_dt(s):
    s = (s or "").strip()
    return datetime.fromisoformat(s) if s else None


def plan_of(p):
    p = p or ""
    return ("weekly" if "weekly" in p else "monthly" if "monthly" in p
            else "yearly_offer" if "yearly_offer" in p else "yearly" if "yearly" in p else p)


def load(path, end):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            buy, off = to_dt(r["buy_time"]), to_dt(r["off_time"])
            rows.append({
                "plan": plan_of(r["product_id"]),
                "buy": buy,
                "obs_d": (end - buy).total_seconds() / 86400,
                "off_h": None if off is None else (off - buy).total_seconds() / 3600,
            })
    return rows


def off_within(s, hours):
    return sum(1 for r in s if r["off_h"] is not None and r["off_h"] <= hours)


def frac(k, n):
    return "-" if not n else f"{k}/{n} ({100.0 * k / n:.0f}%)"


def pct(k, n):
    return 100.0 * k / n if n else None


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True, help="CSV do câu aa_admindb_ios_buyers_autorenew.sql xuất ra")
    ap.add_argument("--end", default="2026-10-05 17:50", help="lúc bản sao DB dừng cập nhật, giờ UTC (mặc định theo KB)")
    ap.add_argument("--full7-until", default="2026-09-28", help="ngày mua cuối cùng được coi là đủ 7 ngày quan sát (KB: 'đến 28/09')")
    args = ap.parse_args()

    end = datetime.fromisoformat(args.end)
    full7 = datetime.fromisoformat(args.full7_until + " 23:59:59")
    rows = load(args.inp, end)
    if not rows:
        sys.exit("CSV rỗng: chạy lại câu aa_admindb_ios_buyers_autorenew.sql và kiểm kết nối DB.")
    plans = ["weekly", "monthly", "yearly", "yearly_offer"]
    groups = [(p, [r for r in rows if r["plan"] == p]) for p in plans] + [("ALL", rows)]
    print(f"{len(rows)} người mua lần đầu; mua từ {min(r['buy'] for r in rows)} đến {max(r['buy'] for r in rows)}; mốc cuối dữ liệu {end}")

    print("\nBảng 1 — mẫu số = người đã quan sát đủ thời gian (cách 19/10):")
    for lab, s in groups:
        cells = []
        for days in (1 / 24, 1, 7):
            e = [r for r in s if r["obs_d"] >= days]
            cells.append(frac(off_within(e, days * 24), len(e)))
        print(f"  {lab:<13} người mua={len(s):>3}  tắt <1 giờ {cells[0]:<14} <=24 giờ {cells[1]:<14} <=7 ngày {cells[2]}")

    print("\nBảng 2 — quan sát đủ 30 ngày, tắt trong 30 ngày:")
    in30 = {}
    for p in ("monthly", "yearly", "yearly_offer"):
        e = [r for r in rows if r["plan"] == p and r["obs_d"] >= 30]
        in30[p] = (off_within(e, 720), len(e))
        print(f"  {p:<13} {frac(*in30[p])}")

    print("\nBảng 3 — mẫu số = MỌI người mua (cách các số 'tính lại 28/10' của KB):")
    all_k = {}
    for lab, s in groups:
        ks = [off_within(s, h) for h in (1, 24, 168)]
        all_k[lab] = ks
        print(f"  {lab:<13} người mua={len(s):>3}  tắt <=1 giờ {frac(ks[0], len(s)):<14} <=24 giờ {frac(ks[1], len(s)):<14} <=7 ngày {frac(ks[2], len(s))}")

    print(f"\nBảng 4 — tắt trong 7 ngày đầu, chỉ người mua đến hết {args.full7_until}:")
    full = {}
    for lab, s in groups:
        e = [r for r in s if r["buy"] <= full7]
        full[lab] = (off_within(e, 168), len(e))
        if lab != "weekly":
            print(f"  {lab:<13} {frac(*full[lab])}")

    # ---- tự kiểm với số KB (subscription-renewal-cancel.md) ----
    c = Checker("người mua lần đầu iOS tắt tự gia hạn (câu aa_admindb_ios_buyers_autorenew.sql)")
    f2 = "subscription-renewal-cancel.md §2 cận trên gián tiếp"
    f3 = "subscription-renewal-cancel.md §3 nguồn 2"
    c.add(f"{f2}: gói năm `yearly`, tắt trong 30 ngày (tử số)", in30["yearly"][0], 9)
    c.add(f"{f2}: gói năm `yearly`, người quan sát đủ 30 ngày (mẫu số)", in30["yearly"][1], 29)
    c.add(f"{f2}: gói năm `yearly`, tỉ lệ", pct(*in30["yearly"]), 31, 0.5, "%")
    c.add(f"{f2}: `yearly_offer`, tắt trong 30 ngày (tử số)", in30["yearly_offer"][0], 3)
    c.add(f"{f2}: `yearly_offer`, người quan sát đủ 30 ngày (mẫu số)", in30["yearly_offer"][1], 18)
    c.add(f"{f2}: `yearly_offer`, tỉ lệ", pct(*in30["yearly_offer"]), 17, 0.5, "%")
    c.add(f"{f3}: số người mua lần đầu iOS 25/08-05/10", len(rows), 365)
    n = len(rows)
    c.add(f"{f3}: tắt trong 1 giờ (chia mọi người mua)", pct(all_k["ALL"][0], n), 6.6, 0.05, "%")
    c.add(f"{f3}: tắt trong 24 giờ (chia mọi người mua; cũng là 'khoảng 10%' ở bảng tóm tắt)", pct(all_k["ALL"][1], n), 9.9, 0.05, "%")
    c.add(f"{f3}: tắt trong 7 ngày (chia mọi người mua)", pct(all_k["ALL"][2], n), 15.6, 0.05, "%")
    c.add(f"{f3}: 24 giờ đầu, gói tháng 15/145", pct(all_k["monthly"][1], len(groups[1][1])), 10.3, 0.05, "%")
    c.add(f"{f3}: 24 giờ đầu, `yearly` 4/34", pct(all_k["yearly"][1], len(groups[2][1])), 11.8, 0.05, "%")
    c.add(f"{f3}: 24 giờ đầu, `yearly_offer` 17/186", pct(all_k["yearly_offer"][1], len(groups[3][1])), 9.1, 0.05, "%")
    c.add(f"{f3}: số người mua đến 28/09 (đủ 7 ngày quan sát)", full["ALL"][1], 301)
    c.add(f"{f3}: 7 ngày đầu, gói tháng 22/119", pct(*full["monthly"]), 18.5, 0.05, "%")
    c.add(f"{f3}: 7 ngày đầu, `yearly` 6/33", pct(*full["yearly"]), 18.2, 0.05, "%")
    c.add(f"{f3}: 7 ngày đầu, `yearly_offer` 21/149", pct(*full["yearly_offer"]), 14.1, 0.05, "%")
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
