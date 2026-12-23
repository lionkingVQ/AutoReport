#!/usr/bin/env python3
"""AA — tô tranh trước lúc iOS tắt tự gia hạn, theo vị trí của lần tắt trong chu kỳ trả phí.

Đoạn Python xử lý CSV của câu `aa_admindb_ios_autorenew_off_usage.sql`.
MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc dùng pandas, không còn trong repo); dựng lại ngày 28/10/2026 bằng
thư viện chuẩn, giữ nguyên ngưỡng và cách chia nhóm, thêm bảng tự kiểm với số KB.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_ios_autorenew_off_usage.py --in <CSV của câu SQL>

Số KB được kiểm (insights/subscription-renewal-cancel.md): mục 3 nguồn 2 (199 lần tắt, tỉ trọng theo thời điểm)
và mục 4 "Mô tả theo ghi chú 19/10, không có đối chiếu" (tỉ lệ không có tranh trong 24 giờ / 7 ngày trước lần tắt, khoảng cách trung vị).
"""
import argparse
import csv
import sys
from collections import Counter
from datetime import datetime, timedelta
from statistics import median

from _kb_check import Checker, utf8

EPOCH = datetime(1970, 1, 1)
B1, B2, B3, B4, B5 = (
    "1: dưới 1 giờ sau lần trả",
    "2: 1-24 giờ sau lần trả",
    "3: ngày 2-3",
    "4: giữa chu kỳ",
    "5: 48 giờ cuối trước lần thu",
)
BUCKETS = [B1, B2, B3, B4, B5]


def to_dt(s):
    s = (s or "").strip()
    return datetime.fromisoformat(s) if s else None


def from_ms(s):
    s = (s or "").strip()
    return EPOCH + timedelta(milliseconds=int(float(s))) if s else None


def to_int(s):
    s = (s or "").strip()
    return int(float(s)) if s else None


def hours(a, b):
    """b - a tính bằng giờ; None nếu thiếu mốc."""
    return None if a is None or b is None else (b - a).total_seconds() / 3600


def lt(x, y):
    return x is not None and x < y


def le(x, y):
    return x is not None and x <= y


def plan_of(product_id):
    p = product_id or ""
    return "weekly" if "weekly" in p else "monthly" if "monthly" in p else "yearly" if "yearly" in p else p


def bucket(h_since, h_to_exp):
    # Giữ đúng thứ tự điều kiện của bản gốc; mốc thiếu coi như điều kiện sai (bản gốc: NaN so sánh ra False).
    if lt(h_since, 1):
        return B1
    if lt(h_since, 24):
        return B2
    if le(h_to_exp, 48):
        return B5
    if lt(h_since, 72):
        return B3
    return B4


def pct(k, n):
    return 100.0 * k / n if n else None


def med(xs):
    xs = [x for x in xs if x is not None]
    return median(xs) if xs else None


def f1(x):
    return "-" if x is None else f"{x:.1f}"


def load(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        for r in csv.DictReader(fh):
            ev = to_dt(r["event_time"])
            pd_, exp, opd = from_ms(r["pd_ms"]), from_ms(r["exp_ms"]), from_ms(r["opd_ms"])
            h_since, h_to_exp = hours(pd_, ev), hours(ev, exp)
            rows.append({
                "oh": r["oh"],
                "product_id": r["product_id"],
                "plan": plan_of(r["product_id"]),
                "first": pd_ is not None and pd_ == opd,
                "b": bucket(h_since, h_to_exp),
                "no24": to_int(r["started_24h_before"]) == 0,
                "no7": to_int(r["started_7d_before"]) == 0,
                "never": to_int(r["started_ever"]) == 0,
                "gap_h": hours(to_dt(r["last_act"]), ev),
                "started_in_period": to_int(r["started_in_period"]),
            })
    return rows


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True, help="CSV do câu aa_admindb_ios_autorenew_off_usage.sql xuất ra")
    args = ap.parse_args()

    d = load(args.inp)
    n = len(d)
    print(f"{n} lần tắt; {len({r['oh'] for r in d})} giao dịch gốc khác nhau; {n - len({r['oh'] for r in d})} dòng trùng giao dịch gốc")
    prod = Counter(r["product_id"] for r in d)
    print("theo product_id:", dict(prod.most_common()))
    print("lần trả hiện tại là lần trả đầu (purchaseDate = originalPurchaseDate):", dict(Counter(r["first"] for r in d)))

    print("\nPhân bố thời điểm tắt (số lần / tỉ trọng):")
    cnt = Counter(r["b"] for r in d)
    for b in BUCKETS:
        print(f"  {b:<34} {cnt[b]:>4}  {pct(cnt[b], n):5.1f}%")

    for p in ("weekly", "monthly", "yearly"):
        s = [r for r in d if r["plan"] == p]
        print(f"\n## {p} ({len(s)} lần; yearly gồm cả yearly_offer)")
        for first in (True, False):
            t = Counter(r["b"] for r in s if r["first"] == first)
            if sum(t.values()):
                print(f"  lần trả đầu = {first}: " + ", ".join(f"{b[:1]}={t[b]}" for b in BUCKETS) + f" (cộng {sum(t.values())})")

    print("\nDùng app trước lúc tắt: % không có tranh nào bắt đầu trong 24 giờ / 7 ngày trước, % chưa từng có tranh, khoảng cách trung vị từ hành động cuối (giờ)")
    for lab, s in [("weekly", [r for r in d if r["plan"] == "weekly"]),
                   ("monthly", [r for r in d if r["plan"] == "monthly"]),
                   ("yearly", [r for r in d if r["plan"] == "yearly"]), ("all", d)]:
        print(f"  {lab:<8} n={len(s):>3}  không tranh 24h {pct(sum(r['no24'] for r in s), len(s)):4.0f}%  "
              f"không tranh 7 ngày {pct(sum(r['no7'] for r in s), len(s)):4.0f}%  chưa từng {pct(sum(r['never'] for r in s), len(s)):3.0f}%  "
              f"trung vị {f1(med([r['gap_h'] for r in s]))} giờ")

    print("\nTheo nhóm thời điểm tắt:")
    by = {}
    for b in BUCKETS:
        s = [r for r in d if r["b"] == b]
        by[b] = dict(n=len(s), no24=pct(sum(r["no24"] for r in s), len(s)), no7=pct(sum(r["no7"] for r in s), len(s)),
                     gap=med([r["gap_h"] for r in s]), per=med([r["started_in_period"] for r in s]))
        if s:
            print(f"  {b:<34} n={by[b]['n']:>3}  không tranh 24h {by[b]['no24']:5.1f}%  không tranh 7 ngày {by[b]['no7']:5.1f}%  "
                  f"trung vị gap {f1(by[b]['gap'])} giờ  trung vị tranh trong kỳ {by[b]['per']}")

    # ---- tự kiểm với số KB (subscription-renewal-cancel.md) ----
    c = Checker("tô tranh trước lúc iOS tắt tự gia hạn (câu aa_admindb_ios_autorenew_off_usage.sql)")
    f3 = "subscription-renewal-cancel.md §3 nguồn 2"
    f4 = "subscription-renewal-cancel.md §4"
    c.add(f"{f3}: số sự kiện AUTO_RENEW_DISABLED", n, 199)
    c.add(f"{f3}: gói tháng (artasy_sub_monthly)", prod["artasy_sub_monthly"], 112)
    c.add(f"{f3}: gói năm (artasy_sub_yearly)", prod["artasy_sub_yearly"], 43)
    c.add(f"{f3}: yearly_offer", prod["artasy_sub_yearly_offer"], 34)
    c.add(f"{f3}: gói tuần", prod["artasy_sub_weekly"], 10)
    for b, kb, lab in [(B1, 14, "dưới 1 giờ"), (B2, 9, "1-24 giờ"), (B3, 11, "ngày 2-3"), (B4, 60, "giữa chu kỳ"), (B5, 6, "48 giờ cuối")]:
        c.add(f"{f3}: tỉ trọng {lab}", pct(cnt[b], n), kb, 0.5, "%")
    c.add(f"{f4}: tắt trong 24 giờ đầu, đã bắt đầu một tranh trong 24 giờ trước (nhóm <1 giờ)", None if by[B1]["no24"] is None else 100 - by[B1]["no24"], 68, 0.5, "%")
    c.add(f"{f4}: tắt trong 24 giờ đầu, đã bắt đầu một tranh trong 24 giờ trước (nhóm 1-24 giờ)", None if by[B2]["no24"] is None else 100 - by[B2]["no24"], 71, 0.5, "%")
    c.add(f"{f4}: giữa chu kỳ, không tranh trong 24 giờ trước", by[B4]["no24"], 90, 0.5, "%")
    c.add(f"{f4}: giữa chu kỳ, không tranh trong 7 ngày", by[B4]["no7"], 65, 0.5, "%")
    c.add(f"{f4}: giữa chu kỳ, khoảng cách trung vị từ tranh cuối", by[B4]["gap"], 280, 0.5, " giờ")
    c.add(f"{f4}: 48 giờ cuối, không tranh trong 7 ngày", by[B5]["no7"], 92, 0.5, "%")
    c.add(f"{f4}: 48 giờ cuối, khoảng cách trung vị", by[B5]["gap"], 641, 0.5, " giờ")
    c.add(f"{f4}: số lần tắt chưa từng có tranh bắt đầu", pct(sum(r["never"] for r in d), n), 20, 0.5, "%")
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
