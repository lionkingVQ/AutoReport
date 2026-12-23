#!/usr/bin/env python3
"""AA — lý do huỷ gói trên Android theo khảo sát khi huỷ của Google Play.

Đoạn Python xử lý CSV của câu `aa_admindb_android_cancel_survey.sql` (và tuỳ chọn CSV của `aa_admindb_android_purchase_events.sql`).
MÃ TRÍCH từ phiên phân tích 19/10/2026 (bản gốc dùng pandas, không còn trong repo); dựng lại ngày 28/10/2026 bằng thư viện chuẩn.
RIÊNG bước "huỷ vì giá nằm quanh lần thu phí" bản gốc đọc bằng mắt từ bảng in ra; ở đây là quy tắc DỰNG LẠI ngày 28/10/2026
(xem hàm `near_charge`) — đối chiếu được với KB nhưng KHÔNG phải mã gốc.

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_admindb_android_cancel_survey.py --in <CSV huỷ> [--purchases <CSV mua mới>]

Số KB được kiểm (insights/subscription-renewal-cancel.md mục 5): 25 lần tự huỷ, 18 trả lời, 7 lần hệ thống huỷ, số lần theo từng lý do,
3/7 lần huỷ vì giá quanh lần thu phí, 46 giao dịch mua Android.
"""
import argparse
import csv
import sys
from collections import Counter
from datetime import datetime

from _kb_check import Checker, utf8

LABEL = {"0": "Khác", "1": "Không dùng đủ nhiều", "2": "Lỗi kỹ thuật", "3": "Chi phí", "4": "Tìm được app tốt hơn"}
NO_ANSWER = "(không trả lời)"
PERIOD_DAYS = {"weekly": 7, "monthly": 30, "yearly": 365, "yearly_offer": 365}


def num(s):
    s = (s or "").strip()
    return float(s) if s else None


def near_charge(plan, d_since_start, d_to_exp):
    """Huỷ trong ±1 ngày quanh một lần thu phí GIA HẠN: sát lúc hết hạn của kỳ hiện tại, hoặc sát lúc kỳ hiện tại bắt đầu
    (còn đúng một kỳ nữa tới ngày hết hạn) — loại lần thu đầu (d_since_start <= 1)."""
    if abs(d_to_exp) <= 1:
        return True
    return d_since_start > 1 and abs(d_to_exp - PERIOD_DAYS.get(plan, 30)) <= 1


def f1(x, w=7):
    return f"{'-':>{w}}" if x is None else f"{x:>{w}.1f}"


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return [r for r in csv.DictReader(fh)]


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True, help="CSV do câu aa_admindb_android_cancel_survey.sql xuất ra")
    ap.add_argument("--purchases", help="CSV do câu aa_admindb_android_purchase_events.sql xuất ra (cột product_id, n)")
    args = ap.parse_args()

    d = load(args.inp)
    a = [r for r in d if r["raw_type"] == "3"]
    dups = len(a) - len({(r["uh"], r["product_id"], r["start_ms"]) for r in a})
    print(f"{len(a)} thông báo huỷ (raw_type = 3); trùng (người, gói, mốc bắt đầu): {dups}")

    u = []
    for r in a:
        if r["cancel_reason"] != "0":
            continue
        start, exp, cancel = num(r["start_ms"]), num(r["expiry_ms"]), num(r["usercancel_ms"])
        plan = r["product_id"].replace("artasy_sub_", "")
        ev = datetime.fromisoformat(r["event_time"].strip())
        lag_h = (ev - datetime(1970, 1, 1)).total_seconds() / 3600 - cancel / 3600000 if cancel is not None else None
        u.append({
            "plan": plan, "sv": (r["survey_reason"] or "").strip() or None, "lag_h": lag_h,
            "d_since": None if start is None or cancel is None else (cancel - start) / 86400000,
            "d_exp": None if exp is None or cancel is None else (exp - cancel) / 86400000,
        })
    for r in u:
        r["sr"] = LABEL.get(r["sv"], NO_ANSWER) if r["sv"] is not None else NO_ANSWER
    lags = [r["lag_h"] for r in u if r["lag_h"] is not None]
    print(f"người dùng tự huỷ (cancelReason = 0): {len(u)}; độ trễ thông báo - lúc huỷ (giờ) min/max: "
          + (f"{min(lags):.1f} / {max(lags):.1f}" if lags else "-"))
    sr_count = Counter(r["sr"] for r in u)
    print("lý do:", dict(sr_count.most_common()))

    plans = sorted({r["plan"] for r in u})
    reasons = list(LABEL.values()) + [NO_ANSWER]
    print("\nGói x lý do:")
    print(f"  {'gói':<14}" + "".join(f"{x[:14]:>16}" for x in reasons) + f"{'cộng':>8}")
    for p in plans + ["cộng"]:
        s = [r for r in u if p == "cộng" or r["plan"] == p]
        print(f"  {p:<14}" + "".join(f"{sum(1 for r in s if r['sr'] == x):>16}" for x in reasons) + f"{len(s):>8}")

    print("\nTừng lần tự huỷ (gói, lý do, ngày từ lúc bắt đầu, ngày còn lại tới hết hạn):")
    for r in sorted(u, key=lambda x: x["d_since"] if x["d_since"] is not None else 0):
        print(f"  {r['plan']:<13} {r['sr']:<22} {f1(r['d_since'])} {f1(r['d_exp'])}")
    print("huỷ trong <= 1 ngày kể từ lúc bắt đầu (mọi gói):", sum(1 for r in u if r["d_since"] is not None and r["d_since"] <= 1), "trên", len(u))

    ans = [r for r in u if r["sv"] is not None]
    print("\nLý do của người có trả lời, theo huỷ <= 7 ngày hay > 7 ngày kể từ lúc bắt đầu:")
    for early in (True, False):
        s = [r for r in ans if r["d_since"] is not None and (r["d_since"] <= 7) == early]
        print(f"  {'<= 7 ngày' if early else '> 7 ngày':<10}", dict(Counter(r["sr"] for r in s)))

    system = [r for r in a if r["cancel_reason"] == "1"]
    print("\nhệ thống huỷ (cancelReason = 1):", len(system), dict(Counter(r["product_id"] for r in system)))

    cost = [r for r in u if r["sr"] == LABEL["3"]]
    timed = [r for r in cost if r["d_since"] is not None and r["d_exp"] is not None]
    n_near = sum(1 for r in timed if near_charge(r["plan"], r["d_since"], r["d_exp"]))
    n_after = sum(1 for r in timed if -5 <= r["d_exp"] < -1)
    print(f"huỷ vì chi phí: {len(cost)}; trong ±1 ngày quanh lần thu: {n_near}; 1-5 ngày sau hết hạn: {n_after}")

    n_buy = None
    if args.purchases:
        n_buy = sum(int(float(r["n"])) for r in load(args.purchases))
        print("giao dịch mua Android (thông báo raw_type = 4):", n_buy)

    # ---- tự kiểm với số KB (subscription-renewal-cancel.md §5) ----
    c = Checker("khảo sát huỷ của Google Play (câu aa_admindb_android_cancel_survey.sql)")
    f5 = "subscription-renewal-cancel.md §5 Android"
    c.add(f"{f5}: lần người dùng tự huỷ", len(u), 25)
    c.add(f"{f5}: người trả lời khảo sát", len(ans), 18)
    c.add(f"{f5}: lần huỷ do hệ thống hoặc thanh toán", len(system), 7)
    c.add(f"{f5}: không dùng đủ", sr_count[LABEL["1"]], 7)
    c.add(f"{f5}: giá", sr_count[LABEL["3"]], 7)
    c.add(f"{f5}: kỹ thuật", sr_count[LABEL["2"]], 2)
    c.add(f"{f5}: khác", sr_count[LABEL["0"]], 2)
    c.add(f"{f5}: app tốt hơn", sr_count[LABEL["4"]], 0)
    c.add(f"{f5}: huỷ vì giá trong ±1 ngày quanh lần thu (tử số; mẫu số 7)", n_near, 3)
    c.add(f"{f5}: huỷ vì giá 4 ngày sau hết hạn", n_after, 1)
    c.add(f"{f5}: 2 lần kỹ thuật đều ở gói tháng", sum(1 for r in u if r["sr"] == LABEL["2"] and r["plan"] == "monthly"), 2)
    c.add(f"{f5}: giao dịch mua Android trong kỳ", n_buy, 46)
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
