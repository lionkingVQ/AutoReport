#!/usr/bin/env python3
"""AA — người dùng premium dùng app nhiều hay ít (GA4 09/2026): tính lại các tỉ lệ KB từ CSV của ba câu BigQuery.

Đọc CSV (số tổng hợp, không có cột cấp user) của:
  aa_ga4_premium_vs_free_usage_sep.sql        (--g1)   nghe nhạc premium so với free
  aa_ga4_premium_depth_hour_device_sep.sql    (--g2)   phân bố số ngày tô, loại máy, giờ trong ngày của US premium
  aa_ga4_premium_heavy_vs_light_sep.sql       (--g4)   hành vi theo nhóm số ngày tô (0 / 1-3 / 4-9 / 10+)
MÃ DỰNG LẠI ngày 28/10/2026: các phép chia tỉ lệ mà phiên 07/10/2026 làm bằng tay từ bảng kết quả (không có bản gốc bằng mã).
Mỗi đầu vào là TUỲ CHỌN: thiếu CSV nào thì các dòng kiểm tương ứng in "BỎ QUA".

Cách chạy:
  python -X utf8 scripts/sql/aa_admindb_subscription_20261018/aa_ga4_premium_usage_check.py --g1 A.csv --g2 B.csv --g4 C.csv

Số KB được kiểm (insights/retention-and-activity.md, mục "Người trả tiền dùng app nhiều hay ít"): 659 user premium, 56% / 33% / 10% theo số ngày tô,
nhóm từ 10 ngày ≈ 10 giờ mỗi tháng, 23,7 tranh hoàn thành, 44% / 52% / 46% / 46% / nhạc 57%, nhóm 1-3 ngày 6% / 16% / 15% / 15% / nhạc 38%,
US premium 93% máy tính bảng, 46% số phiên 19:00-02:00, nhạc 45% (US free 22%).
"""
import argparse
import csv
import sys

from _kb_check import Checker, utf8


def load(path):
    if not path:
        return None
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def num(s):
    s = (s or "").strip()
    return float(s) if s else None


def truthy(s):
    return (s or "").strip().lower() == "true"


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--g1", help="CSV của aa_ga4_premium_vs_free_usage_sep.sql")
    ap.add_argument("--g2", help="CSV của aa_ga4_premium_depth_hour_device_sep.sql")
    ap.add_argument("--g4", help="CSV của aa_ga4_premium_heavy_vs_light_sep.sql")
    args = ap.parse_args()
    g1, g2, g4 = load(args.g1), load(args.g2), load(args.g4)
    kb = "retention-and-activity.md (người trả tiền dùng app)"
    c = Checker("người dùng premium dùng app nhiều hay ít (GA4 09/2026)")

    # ---- g4: số user theo nhóm số ngày tô và hành vi từng nhóm ----
    total = share = {}
    seg = {}
    if g4:
        seg = {r["seg"]: r for r in g4}
        total = sum(int(float(r["users"])) for r in g4)
        share = {k: 100.0 * int(float(v["users"])) / total for k, v in seg.items()}
        print(f"user premium: {total}; theo nhóm số ngày tô: " + ", ".join(f"{k}={seg[k]['users']} ({share[k]:.1f}%)" for k in ("0", "1-3", "4-9", "10+") if k in seg))
    c.add(f"{kb}: số user premium", total if g4 else None, 659)
    for k, v in (("1-3", 56), ("4-9", 33), ("10+", 10)):
        c.add(f"{kb}: {k} ngày tô trong tháng, tỉ trọng", share[k] if g4 else None, v, 0.5, "%")

    def pct_of(group, col):
        if not g4:
            return None
        v = num(seg[group][col])
        return None if v is None else 100.0 * v

    heavy_avg = num(seg["10+"]["avg_completed"]) if g4 else None
    c.add(f"{kb}: nhóm 10+ ngày, tranh hoàn thành trung bình", heavy_avg, 23.7, 0.05)
    for col, lab, kb_heavy, kb_light in (("pct_dl", "tải tranh đã tô", 44, 6), ("pct_pub", "đăng bài", 52, 16),
                                         ("pct_artist", "mở bộ sưu tập nghệ sĩ", 46, 15), ("pct_palsave", "lưu màu tuỳ chỉnh", 46, 15)):
        c.add(f"{kb}: nhóm 10+ ngày, {lab}", pct_of("10+", col), kb_heavy, 0.5, "%")
        c.add(f"{kb}: nhóm 1-3 ngày, {lab}", pct_of("1-3", col), kb_light, 0.5, "%")
    c.add(f"{kb}: nhóm 10+ ngày, nghe nhạc (tỉ lệ phiên)", pct_of("10+", "music_share"), 57, 0.5, "%")
    c.add(f"{kb}: nhóm 1-3 ngày, nghe nhạc (tỉ lệ phiên)", pct_of("1-3", "music_share"), 38, 0.5, "%")

    # ---- g2: giờ tô của nhóm 10+ ngày, loại máy và giờ của US premium ----
    hours = tablet_share = peak = None
    if g2:
        heavy = [r for r in g2 if r["kind"] == "days_bucket" and r["bucket"] in ("10-19", "20+")]
        n_heavy, mins_heavy = sum(num(r["n"]) for r in heavy), sum(num(r["mins"]) for r in heavy)
        hours = mins_heavy / n_heavy / 60.0
        print(f"nhóm tô từ 10 ngày (g2): {n_heavy:.0f} user, {mins_heavy:.0f} phút, trung bình {hours:.2f} giờ/tháng"
              + (f" (g4 ghi {seg['10+']['users']} user)" if g4 else ""))
        dev = {r["bucket"]: num(r["n"]) for r in g2 if r["kind"] == "device" and truthy(r["seg"])}
        tablet_share = 100.0 * dev["tablet"] / sum(dev.values())
        print(f"US premium theo loại máy (user): {dev}")
        hr = {int(r["bucket"]): num(r["n"]) for r in g2 if r["kind"] == "local_hour_us_premium"}
        evening = sum(hr.get(h, 0) for h in (19, 20, 21, 22, 23, 0, 1))
        peak = 100.0 * evening / sum(hr.values())
        print(f"US premium: {evening:.0f}/{sum(hr.values()):.0f} phiên rơi vào 19:00-01:59 giờ máy; nếu gồm cả giờ 02 thì "
              f"{100.0 * (evening + hr.get(2, 0)) / sum(hr.values()):.1f}%")
    c.add(f"{kb}: nhóm 10+ ngày, giờ tô mỗi tháng (≈10)", hours, 10, 0.5, " giờ")
    c.add(f"{kb}: US premium, tỉ lệ máy tính bảng", tablet_share, 93, 0.5, "%")
    c.add(f"{kb}: US premium, số phiên 19:00-02:00 giờ máy", peak, 46, 0.5, "%")

    # ---- g1: nghe nhạc US premium so với US free ----
    def music(grp):
        if not g1:
            return None
        row = [r for r in g1 if r["grp"] == grp and truthy(r["us"])][0]
        return 100.0 * num(row["music_share"])

    c.add(f"{kb}: US premium, nghe nhạc (tỉ lệ phiên)", music("premium"), 45, 0.5, "%")
    c.add(f"{kb}: US free, nghe nhạc (tỉ lệ phiên)", music("free"), 22, 0.5, "%")
    return c.report()


if __name__ == "__main__":
    sys.exit(main())
