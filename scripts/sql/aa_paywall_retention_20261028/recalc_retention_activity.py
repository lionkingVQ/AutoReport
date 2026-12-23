#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tái lập các con số của KB products/AA/knowledge-base/insights/retention-and-activity.md (Artasy, AA).

MÃ DỰNG LẠI NGÀY 28/10/2026 ĐỂ TÁI LẬP. Các đoạn Python đọc CSV đã dùng để dựng số của KB trong phiên
phân tích ngày 28/10/2026 không được lưu; file này viết lại đúng các phép tính đó rồi tự so với số KB.
(Lần tính đầu của Retention D1 iOS ngày 19/10/2026 dùng pandas và ra cùng các số D1 theo lát cắt; bản 28/10 là bản chuẩn.)

Phạm vi: hai mục đầu của KB
  1) "Retention D1 iOS, cohort cài 23/09-17/10/2026" (GA4, đối chiếu Power BI `R1 Rate1`);
  2) "WAU và DAU tháng 09-10/2026" (GA4 theo nhóm nước, chi tiêu Google Ads Indonesia).
Mục "Người trả tiền dùng app nhiều hay ít (premium, 09/2026)" KHÔNG thuộc file này: cần dữ liệu cấp user của GA4,
chưa có bản trích trong repo.

Chỉ đọc CSV đã trích sẵn trong products/AA/Raw Data/ (không truy vấn BigQuery).
Chạy:   python -X utf8 scripts/sql/aa_paywall_retention_20261028/recalc_retention_activity.py
        python -X utf8 .../recalc_retention_activity.py --bi-git-ref cc69dc9f
Tuỳ chọn --bi-git-ref REF: đọc file Power BI productPerf từ một bản đã commit (`git show REF:...`) thay vì file trên
đĩa. KB đối chiếu Power BI bằng bản commit cc69dc9f (dữ liệu tới 19/10/2026); file trên đĩa có thể đã được kéo mới hơn.
Cuối cùng in bảng "mục KB | chỉ tiêu | tính lại | KB | khớp?"; thoát mã 1 nếu có số lệch.
"khớp" = bằng nhau sau khi làm tròn đúng số chữ số thập phân mà KB ghi.
"""

import argparse
import csv
import datetime as dt
import glob
import io
import math
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PRODUCT = "AA"
ROOT = Path(__file__).resolve().parents[3]          # scripts/sql/<thư mục>/x.py -> gốc repo
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
RAW = raw_dir(code=PRODUCT)
ADHOC = RAW / "GA4" / "adhoc"

F_D1 = ADHOC / f"ga4_retention_d1_ios_daily_{PRODUCT}_2026-09-23_2026-10-18.csv"        # aa_retention_d1_ios_daily.sql
F_D1_REF = ADHOC / f"ga4_retention_d1_ios_daily_{PRODUCT}_2026-09-15_2026-10-12.csv"    # cùng SQL, kỳ cũ (cohort 15-22/09)
F_ACT = ADHOC / f"ga4_active_users_by_country_{PRODUCT}_2026-09-01_2026-10-12.csv"      # aa_active_users_by_country.sql
F_BI = RAW / "Product Performance Metrics" / "2026" / f"{PRODUCT}_productPerf_daily_2026.csv"
F_GG = RAW / "UA" / "Paid Ads" / "Cleaned" / f"paid_ads_{PRODUCT}_gg_cleaned.csv"
GADS_RAW_GLOB = str(RAW / "UA" / "Paid Ads" / "Google Ads" /
                    f"google_ads_adgroup_network_daily_*_{PRODUCT}_2026-10-01_2026-10-25.csv")

CD = dt.date.fromisoformat

# ----------------------------------------------------------------------------------------------
# EXPECT: số KB trích. (mục KB, chỉ tiêu, giá trị KB, số chữ số thập phân KB ghi; None = so bằng nhau)
# Giá trị kiểu chuỗi = cả dòng/ô của bảng KB, so nguyên văn.
# ----------------------------------------------------------------------------------------------
M_D1 = "Retention D1 iOS: bảng lát cắt"
M_XU = "Retention D1 iOS: xu hướng"
M_BI = "Retention D1 iOS: đối chiếu Power BI"
M_CH = "Retention D1 iOS: event muộn"
M_WAU = "WAU/DAU: bảng ngày"
M_WT = "WAU/DAU: diễn giải"
M_GG = "WAU/DAU: chiến dịch Google Ads"

EXPECT = [
    # --- bảng lát cắt (cột: user mới | D1) ---
    (M_D1, "Toàn bộ iOS, cohort 23/09-17/10", "9.626 | 23,9% (2.296)", None),
    (M_D1, "Cài 23-29/09", "2.670 | 25,0%", None),
    (M_D1, "Cài 30/09-06/10", "2.849 | 23,7%", None),
    (M_D1, "Cài 07-13/10", "2.511 | 23,1%", None),
    (M_D1, "Cài 14-17/10", "1.596 | 23,5%", None),
    (M_D1, "Tham chiếu: cài 15-22/09", "2.863 | 24,9%", None),
    (M_D1, "Máy tính bảng", "7.143 | 26,0%", None),
    (M_D1, "Máy tính bảng: tỉ trọng user mới (%)", 74.2, 1),
    (M_D1, "Điện thoại", "2.483 | 17,6%", None),
    (M_D1, "Nước khác (không phải US)", "6.215 | 24,9%", None),
    (M_D1, "US", "3.411 | 22,0%", None),
    (M_D1, "US, cài 23/09-06/10", "1.853 | 23,1%", None),
    (M_D1, "US, cài 07-17/10", "1.558 | 20,7%", None),
    # --- xu hướng ---
    (M_XU, "D1 gộp cài 07-17/10 (%)", 23.2, 1),
    (M_XU, "giảm từ tuần cài đầu (điểm)", 1.75, 2),
    (M_XU, "z (tuần đầu so 07-17/10)", 1.65, 2),
    (M_XU, "p hai phía suy từ z", 0.10, 2),
    (M_XU, "US: z (23/09-06/10 so 07-17/10)", 1.66, 2),
    (M_XU, "tỉ trọng US trong user mới 23/09-06/10 (%)", 33.6, 1),
    (M_XU, "tỉ trọng US trong user mới 07-17/10 (%)", 37.9, 1),
    # --- đối chiếu Power BI ---
    (M_BI, "Power BI R1 Rate1 gộp có trọng số 23/09-17/10 (%)", 24.6, 1),
    (M_BI, "Power BI cao hơn GA4 (điểm)", 0.7, 1),
    (M_BI, "Power BI R1 Rate1 gộp 23-30/09 (%)", 25.9, 1),
    (M_BI, "GA4 gộp 23-30/09 (%)", 25.2, 1),
    (M_BI, "quy mô cohort Power BI 23/09-17/10", 9636, None),
    (M_BI, "quy mô cohort GA4 23/09-17/10", 9626, None),
    (M_BI, "số ngày lệch quy mô Power BI so GA4", 5, None),
    (M_BI, "độ lệch quy mô nhỏ nhất (user/ngày)", 1, None),
    (M_BI, "độ lệch quy mô lớn nhất (user/ngày)", 5, None),
    # --- event muộn (chạy lại kỳ chồng) ---
    (M_CH, "dòng chồng giữa hai file", 76, None),
    (M_CH, "dòng chồng lệch số", 3, None),
    (M_CH, "độ lệch tối đa mỗi dòng (user)", 1, None),
    # --- bảng WAU/DAU (WAU tổng | WAU Indonesia | WAU ngoài Indonesia | DAU tổng | DAU Indonesia | User mới Indonesia) ---
    (M_WAU, "16/09", "7.362 | 288 | 7.074 | 1.578 | 76 | 18", None),
    (M_WAU, "02/10", "10.455 | 2.797 | 7.658 | 2.497 | 757 | 234", None),
    (M_WAU, "12/10", "8.463 | 1.105 | 7.358 | 1.907 | 254 | 15", None),
    # --- diễn giải ---
    (M_WT, "WAU đỉnh (ngày / giá trị)", "02/10 / 10.455", None),
    (M_WT, "WAU giảm từ đỉnh tới 12/10", 1992, None),
    (M_WT, "WAU Indonesia giảm từ đỉnh tới 12/10", 1692, None),
    (M_WT, "phần của Indonesia trong mức giảm WAU (%)", 85, 0),
    (M_WT, "WAU ngoài Indonesia giảm từ 02/10 tới 12/10", 300, None),
    (M_WT, "WAU 12/10 theo file (nghìn)", 8.5, 1),
    (M_WT, "DAU đỉnh (ngày / giá trị)", "27/09 / 2.820", None),
    (M_WT, "DAU ngoài Indonesia 14/09-12/10: thấp nhất", 1489, None),
    (M_WT, "DAU ngoài Indonesia 14/09-12/10: cao nhất", 2082, None),
    (M_WT, "user mới Indonesia 01-16/09: thấp nhất", 10, None),
    (M_WT, "user mới Indonesia 01-16/09: cao nhất", 23, None),
    (M_WT, "user mới Indonesia 17/09", 105, None),
    (M_WT, "user mới Indonesia 18/09-02/10: thấp nhất", 206, None),
    (M_WT, "user mới Indonesia 18/09-02/10: cao nhất", 324, None),
    (M_WT, "user mới Indonesia 18/09-02/10: tổng", 4086, None),
    (M_WT, "user mới Indonesia 03-12/10: thấp nhất", 15, None),
    (M_WT, "user mới Indonesia 03-12/10: cao nhất", 46, None),
    (M_WT, "user mới nhóm nước khác 26/09", 523, None),
    (M_WT, "user mới nhóm nước khác 27/09", 669, None),
    (M_WT, "user mới nhóm nước khác 24-25 và 28-30/09: thấp nhất", 310, None),
    (M_WT, "user mới nhóm nước khác 24-25 và 28-30/09: cao nhất", 417, None),
    # --- chiến dịch Google Ads Indonesia ---
    (M_GG, "ID_AA_and_anhdm_17/9 #2: số dòng ngày", 16, None),
    (M_GG, "ID_AA_and_anhdm_17/9 #2: khoảng ngày chạy", "17/09-02/10", None),
    (M_GG, "ID_AA_and_anhdm_17/9 #2: nước / nền tảng", "ID / Android", None),
    (M_GG, "chi mỗi ngày trong 15 ngày đầu: thấp nhất (nghìn đồng)", 175, 0),
    (M_GG, "chi mỗi ngày trong 15 ngày đầu: cao nhất (nghìn đồng)", 209, 0),
    (M_GG, "chi ngày 02/10 (nghìn đồng)", 123, 0),
    (M_GG, "tổng chi (triệu đồng)", 3.12, 2),
    (M_GG, "CPI báo cáo thấp nhất (đồng)", 659, 0),
    (M_GG, "CPI báo cáo cao nhất (đồng)", 1685, 0),
    (M_GG, "lượt cài theo Google Ads", 3757, None),
    (M_GG, "dòng chi của chiến dịch từ 03/10 (file chi tiêu đã làm sạch)", 0, None),
    (M_GG, "file Google Ads thô: ngày cuối của dữ liệu", "23/10", None),
    (M_GG, "file Google Ads thô: ngày còn dòng của anhdm_17/9", "01/10, 02/10", None),
    (M_GG, "ID_AA_and_huonglnq_19/10: ngày đầu có dòng", "19/10", None),
    (M_GG, "ID_AA_and_huonglnq_19/10: nước / nền tảng", "ID / Android", None),
    (M_GG, "ID_AA_and_huonglnq_19/10: lượt cài ngày 20/10 theo Google Ads", 407, None),
]


# ----------------------------------------------------------------------------------------------
# Tiện ích định dạng và tự kiểm
# ----------------------------------------------------------------------------------------------
def n_vn(x):
    """Số nguyên kiểu KB: dấu chấm ngăn nghìn."""
    return f"{x:,}".replace(",", ".")


def so_vn(x, dec):
    """Số thực kiểu KB: dấu phẩy thập phân, dấu chấm ngăn nghìn."""
    return f"{x:,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def pc(a, b, dec=1):
    return so_vn(100 * a / b, dec) + "%"


def ngay_thang(d):
    """'2026-10-02' -> '02/10'."""
    return f"{d[8:10]}/{d[5:7]}"


class KetQua:
    def __init__(self, expect):
        self.expect = {}
        for muc, ten, kb, dec in expect:
            assert ten not in self.expect, f"chỉ tiêu trùng trong EXPECT: {ten}"
            self.expect[ten] = (muc, kb, dec)
        self.dong = {}
        self.ghi = {}                                     # chỉ tiêu -> ghi chú in kèm khi lệch

    def ghi_chu(self, ten, text):
        self.ghi[ten] = text

    def so(self, ten, got):
        muc, kb, dec = self.expect[ten]
        if got is None:
            ok, g_txt = False, "(không tính được)"
        elif isinstance(kb, str):
            ok, g_txt = (got == kb), str(got)
        elif dec is None:
            ok = got == kb
            g_txt = n_vn(int(got)) if float(got).is_integer() else so_vn(got, 2)
        else:
            ok, g_txt = f"{got:.{dec}f}" == f"{kb:.{dec}f}", so_vn(got, dec)
        k_txt = kb if isinstance(kb, str) else (n_vn(kb) if dec is None else so_vn(kb, dec))
        self.dong[ten] = (muc, ten, g_txt, k_txt, ok)

    def in_bang(self):
        for ten, (muc, kb, dec) in self.expect.items():
            if ten not in self.dong:                      # có trong EXPECT mà chưa được tính: coi là lệch
                self.dong[ten] = (muc, ten, "(chưa tính)", str(kb), False)
        print("\n| mục KB | chỉ tiêu | tính lại | KB | khớp? |")
        print("|---|---|---|---|---|")
        lech = []
        for muc, ten, got, kb, ok in self.dong.values():
            print(f"| {muc} | {ten} | {got} | {kb} | {'khớp' if ok else 'LỆCH'} |")
            if not ok:
                lech.append((muc, ten, got, kb))
        print(f"\nTổng: {len(self.dong)} chỉ tiêu, {len(self.dong) - len(lech)} khớp, {len(lech)} lệch.")
        for muc, ten, got, kb in lech:
            print(f"  LỆCH [{muc}] {ten}: tính lại = {got} | KB = {kb}")
            if ten in self.ghi:
                print(f"       ghi chú: {self.ghi[ten]}")
        return len(lech)


def doc_csv(path, encoding="utf-8", errors="strict"):
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"Thiếu file dữ liệu: {p.relative_to(ROOT)}")
    with open(p, "r", encoding=encoding, errors=errors, newline="") as fh:
        yield from csv.DictReader(fh)


# ----------------------------------------------------------------------------------------------
# 1) Retention D1 iOS theo ngày cài (cohort first_open), GA4: file đầu ra của aa_retention_d1_ios_daily.sql
# ----------------------------------------------------------------------------------------------
def doc_d1(path):
    return [{"d": CD(r["cohort_date"]), "ctry": r["ctry_grp"], "dev": r["dev_cat"],
             "n": int(r["new_users"]), "a": int(r["d1_active"])} for r in doc_csv(path)]


def gop(rows, dieu_kien=lambda r: True):
    """(user mới, user còn dùng D1) của các dòng thoả điều kiện."""
    n = sum(r["n"] for r in rows if dieu_kien(r))
    a = sum(r["a"] for r in rows if dieu_kien(r))
    return n, a


def z_hai_mau(n1, a1, n2, a2):
    """z của phép thử hai tỉ lệ (phương sai gộp)."""
    p1, p2, p = a1 / n1, a2 / n2, (a1 + a2) / (n1 + n2)
    return (p1 - p2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))


def tinh_retention_d1_ios(kq):
    rows = doc_d1(F_D1)
    ref = doc_d1(F_D1_REF)

    def dong(n, a, voi_a=False):
        return f"{n_vn(n)} | {pc(a, n)}" + (f" ({n_vn(a)})" if voi_a else "")

    n_tong, a_tong = gop(rows)
    kq.so("Toàn bộ iOS, cohort 23/09-17/10", dong(n_tong, a_tong, True))
    tuan = [("Cài 23-29/09", "2026-09-23", "2026-09-29"), ("Cài 30/09-06/10", "2026-09-30", "2026-10-06"),
            ("Cài 07-13/10", "2026-10-07", "2026-10-13"), ("Cài 14-17/10", "2026-10-14", "2026-10-17")]
    for ten, lo, hi in tuan:
        kq.so(ten, dong(*gop(rows, lambda r: CD(lo) <= r["d"] <= CD(hi))))
    kq.so("Tham chiếu: cài 15-22/09",
          dong(*gop(ref, lambda r: CD("2026-09-15") <= r["d"] <= CD("2026-09-22"))))
    n_tab, a_tab = gop(rows, lambda r: r["dev"] == "tablet")
    kq.so("Máy tính bảng", dong(n_tab, a_tab))
    kq.so("Máy tính bảng: tỉ trọng user mới (%)", 100 * n_tab / n_tong)
    kq.so("Điện thoại", dong(*gop(rows, lambda r: r["dev"] == "mobile")))
    kq.so("Nước khác (không phải US)", dong(*gop(rows, lambda r: r["ctry"] == "Other")))
    kq.so("US", dong(*gop(rows, lambda r: r["ctry"] == "US")))
    us1 = gop(rows, lambda r: r["ctry"] == "US" and CD("2026-09-23") <= r["d"] <= CD("2026-10-06"))
    us2 = gop(rows, lambda r: r["ctry"] == "US" and CD("2026-10-07") <= r["d"] <= CD("2026-10-17"))
    kq.so("US, cài 23/09-06/10", dong(*us1))
    kq.so("US, cài 07-17/10", dong(*us2))

    # xu hướng: tuần cài đầu (23-29/09) so với 07-17/10 gộp
    n1, a1 = gop(rows, lambda r: r["d"] <= CD("2026-09-29"))
    n2, a2 = gop(rows, lambda r: r["d"] >= CD("2026-10-07"))
    z = z_hai_mau(n1, a1, n2, a2)
    kq.so("D1 gộp cài 07-17/10 (%)", 100 * a2 / n2)
    kq.so("giảm từ tuần cài đầu (điểm)", 100 * (a1 / n1 - a2 / n2))
    kq.so("z (tuần đầu so 07-17/10)", z)
    # KB không kèm mã tính p; ở đây suy từ z bằng phân phối chuẩn hai phía
    kq.so("p hai phía suy từ z", math.erfc(abs(z) / math.sqrt(2)))
    kq.so("US: z (23/09-06/10 so 07-17/10)", z_hai_mau(us1[0], us1[1], us2[0], us2[1]))
    for ten, lo, hi in (("23/09-06/10", "2026-09-23", "2026-10-06"), ("07-17/10", "2026-10-07", "2026-10-17")):
        tong_cua_so = gop(rows, lambda r: CD(lo) <= r["d"] <= CD(hi))[0]
        us = gop(rows, lambda r: r["ctry"] == "US" and CD(lo) <= r["d"] <= CD(hi))[0]
        kq.so(f"tỉ trọng US trong user mới {ten} (%)", 100 * us / tong_cua_so)
    return rows


# ----------------------------------------------------------------------------------------------
# 2) Đối chiếu Power BI `R1 Rate1` (dòng Total x iOS), gộp có trọng số theo `New User1`
# ----------------------------------------------------------------------------------------------
def doc_bi(git_ref=None):
    """Đọc file productPerf: từ đĩa, hoặc từ một bản đã commit nếu có git_ref (`git show REF:đường_dẫn`)."""
    if git_ref:
        rel = F_BI.relative_to(ROOT).as_posix()
        try:
            kq_git = subprocess.run(["git", "show", f"{git_ref}:{rel}"], cwd=ROOT, capture_output=True)
        except FileNotFoundError:
            raise SystemExit("Không tìm thấy lệnh git để đọc bản commit; bỏ --bi-git-ref để đọc file trên đĩa.")
        if kq_git.returncode != 0:
            raise SystemExit(f"git show {git_ref}:{rel} lỗi: {kq_git.stderr.decode('utf-8', 'replace').strip()}")
        rows = list(csv.DictReader(io.StringIO(kq_git.stdout.decode("utf-8-sig"), newline="")))
    else:
        rows = list(doc_csv(F_BI, encoding="utf-8-sig"))
    return [r for r in rows if r["Market"] == "Total" and r["Platform"] == "iOS"]


def tinh_doi_chieu_power_bi(kq, rows_ga4, git_ref=None):
    bi = doc_bi(git_ref)
    ga = defaultdict(lambda: [0, 0])                      # ngày -> [user mới, user còn dùng D1] của GA4
    for r in rows_ga4:
        ga[r["d"].isoformat()][0] += r["n"]
        ga[r["d"].isoformat()][1] += r["a"]

    def power_bi(lo, hi):
        n = a = 0.0
        lech = []
        for r in bi:
            if lo <= r["Date"] <= hi:
                nu, rr = float(r["New User1"]), float(r["R1 Rate1"])
                n += nu
                a += nu * rr
                if int(nu) != ga[r["Date"]][0]:
                    lech.append((r["Date"], int(nu), ga[r["Date"]][0]))
        return n, 100 * a / n, lech

    def ga4(lo, hi):
        n = sum(v[0] for d, v in ga.items() if lo <= d <= hi)
        a = sum(v[1] for d, v in ga.items() if lo <= d <= hi)
        return n, 100 * a / n

    nguon = f"bản commit {git_ref}" if git_ref else "file trên đĩa"
    ngay_cuoi = max(r["Date"] for r in bi)
    print(f"== Power BI productPerf đọc từ {nguon}; dòng Total x iOS tới {ngay_cuoi} ==")
    n_bi, p_bi, lech = power_bi("2026-09-23", "2026-10-17")
    n_ga, p_ga = ga4("2026-09-23", "2026-10-17")
    n_bi8, p_bi8, _ = power_bi("2026-09-23", "2026-09-30")
    n_ga8, p_ga8 = ga4("2026-09-23", "2026-09-30")
    print(f"   23/09-17/10: Power BI {int(n_bi)} user mới, R1 {p_bi:.2f}% | GA4 {n_ga} user mới, D1 {p_ga:.2f}%")
    print(f"   ngày lệch quy mô: {lech}")
    kq.so("Power BI R1 Rate1 gộp có trọng số 23/09-17/10 (%)", p_bi)
    kq.so("Power BI cao hơn GA4 (điểm)", p_bi - p_ga)
    kq.so("Power BI R1 Rate1 gộp 23-30/09 (%)", p_bi8)
    kq.so("GA4 gộp 23-30/09 (%)", p_ga8)
    kq.so("quy mô cohort Power BI 23/09-17/10", int(n_bi))
    kq.so("quy mô cohort GA4 23/09-17/10", n_ga)
    kq.so("số ngày lệch quy mô Power BI so GA4", len(lech))
    chenh = [abs(b - g) for _, b, g in lech]
    kq.so("độ lệch quy mô nhỏ nhất (user/ngày)", min(chenh) if chenh else None)
    kq.so("độ lệch quy mô lớn nhất (user/ngày)", max(chenh) if chenh else None)
    if not git_ref:
        for ten in ("quy mô cohort Power BI 23/09-17/10", "độ lệch quy mô lớn nhất (user/ngày)"):
            kq.ghi_chu(ten, f"đọc file trên đĩa (tới {ngay_cuoi}); KB dùng bản commit cc69dc9f (tới 19/10). "
                            "Chạy lại với --bi-git-ref cc69dc9f để so đúng bản đó.")


# ----------------------------------------------------------------------------------------------
# 3) Kiểm kỳ chồng giữa hai file D1 (event muộn): khoá (ngày cài, nhóm nước, loại máy)
# ----------------------------------------------------------------------------------------------
def tinh_kiem_chong(kq):
    def nap(path):
        return {(r["d"], r["ctry"], r["dev"]): (r["n"], r["a"]) for r in doc_d1(path)}
    a, b = nap(F_D1_REF), nap(F_D1)
    chung = [k for k in a if k in b]
    lech = [k for k in chung if a[k] != b[k]]
    kq.so("dòng chồng giữa hai file", len(chung))
    kq.so("dòng chồng lệch số", len(lech))
    kq.so("độ lệch tối đa mỗi dòng (user)",
          max(max(abs(b[k][0] - a[k][0]), abs(b[k][1] - a[k][1])) for k in chung))


# ----------------------------------------------------------------------------------------------
# 4) WAU / DAU theo nhóm nước (file đầu ra của aa_active_users_by_country.sql)
# ----------------------------------------------------------------------------------------------
def tinh_wau_dau(kq):
    by = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0]))   # ngày -> nhóm nước -> [dau, wau, mau, user mới]
    for r in doc_csv(F_ACT):
        v = by[r["report_date"]][r["ctry_grp"]]
        v[0] += int(r["dau"])
        v[1] += int(r["wau"])
        v[2] += int(r["mau"])
        v[3] += int(r["new_users"])
    DAU, WAU, MAU, MOI = 0, 1, 2, 3

    def tong(d, i):
        return sum(v[i] for v in by[d].values())

    def nhom(d, c, i):
        return by[d][c][i]

    for d, nhan in (("2026-09-16", "16/09"), ("2026-10-02", "02/10"), ("2026-10-12", "12/10")):
        wau, wau_id = tong(d, WAU), nhom(d, "Indonesia", WAU)
        kq.so(nhan, " | ".join(n_vn(x) for x in (wau, wau_id, wau - wau_id, tong(d, DAU),
                                                 nhom(d, "Indonesia", DAU), nhom(d, "Indonesia", MOI))))
    ngay = sorted(by)
    d_wau = max(ngay, key=lambda d: tong(d, WAU))
    kq.so("WAU đỉnh (ngày / giá trị)", f"{ngay_thang(d_wau)} / {n_vn(tong(d_wau, WAU))}")
    giam = tong(d_wau, WAU) - tong("2026-10-12", WAU)
    giam_id = nhom(d_wau, "Indonesia", WAU) - nhom("2026-10-12", "Indonesia", WAU)
    kq.so("WAU giảm từ đỉnh tới 12/10", giam)
    kq.so("WAU Indonesia giảm từ đỉnh tới 12/10", giam_id)
    kq.so("phần của Indonesia trong mức giảm WAU (%)", 100 * giam_id / giam)
    ngoai = lambda d: tong(d, WAU) - nhom(d, "Indonesia", WAU)        # noqa: E731
    kq.so("WAU ngoài Indonesia giảm từ 02/10 tới 12/10", ngoai("2026-10-02") - ngoai("2026-10-12"))
    kq.so("WAU 12/10 theo file (nghìn)", tong("2026-10-12", WAU) / 1000)
    d_dau = max(ngay, key=lambda d: tong(d, DAU))
    kq.so("DAU đỉnh (ngày / giá trị)", f"{ngay_thang(d_dau)} / {n_vn(tong(d_dau, DAU))}")
    dau_ngoai = [tong(d, DAU) - nhom(d, "Indonesia", DAU) for d in ngay if d >= "2026-09-14"]
    kq.so("DAU ngoài Indonesia 14/09-12/10: thấp nhất", min(dau_ngoai))
    kq.so("DAU ngoài Indonesia 14/09-12/10: cao nhất", max(dau_ngoai))
    moi_id = {d: nhom(d, "Indonesia", MOI) for d in ngay}
    a = [v for d, v in moi_id.items() if d <= "2026-09-16"]
    kq.so("user mới Indonesia 01-16/09: thấp nhất", min(a))
    kq.so("user mới Indonesia 01-16/09: cao nhất", max(a))
    kq.so("user mới Indonesia 17/09", moi_id["2026-09-17"])
    b = [v for d, v in moi_id.items() if "2026-09-18" <= d <= "2026-10-02"]
    kq.so("user mới Indonesia 18/09-02/10: thấp nhất", min(b))
    kq.so("user mới Indonesia 18/09-02/10: cao nhất", max(b))
    kq.so("user mới Indonesia 18/09-02/10: tổng", sum(b))
    c = [v for d, v in moi_id.items() if d >= "2026-10-03"]
    kq.so("user mới Indonesia 03-12/10: thấp nhất", min(c))
    kq.so("user mới Indonesia 03-12/10: cao nhất", max(c))
    khac = {d: nhom(d, "Other", MOI) for d in ngay}
    kq.so("user mới nhóm nước khác 26/09", khac["2026-09-26"])
    kq.so("user mới nhóm nước khác 27/09", khac["2026-09-27"])
    nen = [khac[d] for d in ("2026-09-24", "2026-09-25", "2026-09-28", "2026-09-29", "2026-09-30")]
    kq.so("user mới nhóm nước khác 24-25 và 28-30/09: thấp nhất", min(nen))
    kq.so("user mới nhóm nước khác 24-25 và 28-30/09: cao nhất", max(nen))


# ----------------------------------------------------------------------------------------------
# 5) Chiến dịch Google Ads Indonesia (file chi tiêu đã làm sạch + file Google Ads thô tháng 10)
# ----------------------------------------------------------------------------------------------
def doc_chi_tieu_gg():
    """File đã làm sạch có một khối ký tự nhị phân hỏng giữa file (dòng ~164-230): đọc với errors='replace'
    và chỉ giữ dòng có ngày YYYY-MM-DD và tên chiến dịch; các dòng hợp lệ (gồm Indonesia 09-10/2026) không bị ảnh hưởng."""
    giu, bo = [], 0
    for r in doc_csv(F_GG, errors="replace"):
        if r.get("date") and re.match(r"^\d{4}-\d\d-\d\d$", r["date"]) and r.get("campaign_name"):
            giu.append(r)
        else:
            bo += 1
    print(f"== chi tiêu Google Ads đã làm sạch: giữ {len(giu)} dòng, bỏ {bo} dòng hỏng/thiếu ngày hoặc tên chiến dịch ==")
    return giu


def tinh_chien_dich_google_ads(kq):
    gg = doc_chi_tieu_gg()
    cd = sorted((r for r in gg if "anhdm_17/9" in r["campaign_name"]), key=lambda r: r["date"])
    print(f"   chiến dịch khớp 'anhdm_17/9': {sorted({r['campaign_name'] for r in cd})}")
    kq.so("ID_AA_and_anhdm_17/9 #2: số dòng ngày", len(cd))
    kq.so("ID_AA_and_anhdm_17/9 #2: khoảng ngày chạy", f"{ngay_thang(cd[0]['date'])}-{ngay_thang(cd[-1]['date'])}")
    kq.so("ID_AA_and_anhdm_17/9 #2: nước / nền tảng", " / ".join(sorted({f"{r['country_code']} / {r['platform']}" for r in cd})))
    chi = [float(r["spend"] or 0) for r in cd]
    kq.so("chi mỗi ngày trong 15 ngày đầu: thấp nhất (nghìn đồng)", min(chi[:15]) / 1e3)
    kq.so("chi mỗi ngày trong 15 ngày đầu: cao nhất (nghìn đồng)", max(chi[:15]) / 1e3)
    kq.so("chi ngày 02/10 (nghìn đồng)", chi[-1] / 1e3)
    kq.so("tổng chi (triệu đồng)", sum(chi) / 1e6)
    cpi = [float(r["cpi"]) for r in cd if r["cpi"]]
    kq.so("CPI báo cáo thấp nhất (đồng)", min(cpi))
    kq.so("CPI báo cáo cao nhất (đồng)", max(cpi))
    kq.so("lượt cài theo Google Ads", round(sum(float(r["conversion"] or 0) for r in cd)))
    kq.so("dòng chi của chiến dịch từ 03/10 (file chi tiêu đã làm sạch)", sum(r["date"] > "2026-10-02" for r in cd))

    tho = sorted(glob.glob(GADS_RAW_GLOB))
    if not tho:
        raise SystemExit("Thiếu file Google Ads thô tháng 10: " + GADS_RAW_GLOB.replace(str(ROOT), "").lstrip("\\/"))
    rows = list(doc_csv(tho[0], encoding="utf-8-sig", errors="replace"))
    kq.so("file Google Ads thô: ngày cuối của dữ liệu", ngay_thang(max(r["segments.date"] for r in rows)))
    ngay_cu = sorted({r["segments.date"] for r in rows if "anhdm_17/9" in r["campaign.name"]})
    kq.so("file Google Ads thô: ngày còn dòng của anhdm_17/9", ", ".join(ngay_thang(d) for d in ngay_cu))
    # Chiến dịch mới 19/10: cùng hậu tố 'huonglnq_19/10' có cả bản Indonesia (ID_) và bản Việt Nam (VN_)
    cung_hau_to = [r for r in rows if "huonglnq_19/10" in r["campaign.name"]]
    moi = [r for r in cung_hau_to if r["camp_country"] == "ID"]
    kq.so("ID_AA_and_huonglnq_19/10: ngày đầu có dòng", ngay_thang(min(r["segments.date"] for r in moi)))
    kq.so("ID_AA_and_huonglnq_19/10: nước / nền tảng",
          " / ".join(sorted({f"{r['camp_country']} / {r['camp_platform']}" for r in moi})))

    def cai_20_10(rs):
        return round(sum(float(r["metrics.conversions"] or 0) for r in rs if r["segments.date"] == "2026-10-20"))

    ten = "ID_AA_and_huonglnq_19/10: lượt cài ngày 20/10 theo Google Ads"
    kq.so(ten, cai_20_10(moi))
    theo_nuoc = {c: cai_20_10([r for r in cung_hau_to if r["camp_country"] == c])
                 for c in sorted({r["camp_country"] for r in cung_hau_to})}
    kq.ghi_chu(ten, f"lọc theo hậu tố 'huonglnq_19/10' (không tách nước) ra {sum(theo_nuoc.values())} = "
                    + " + ".join(f"{c} {v}" for c, v in theo_nuoc.items())
                    + f"; riêng chiến dịch Indonesia ngày 20/10 là {theo_nuoc.get('ID')}")


def main():
    ap = argparse.ArgumentParser(description="Tái lập số của KB retention-and-activity.md (AA).")
    ap.add_argument("--bi-git-ref", default=None,
                    help="đọc file Power BI productPerf từ bản đã commit (vd cc69dc9f) thay vì file trên đĩa")
    args = ap.parse_args()
    kq = KetQua(EXPECT)
    rows = tinh_retention_d1_ios(kq)
    tinh_doi_chieu_power_bi(kq, rows, args.bi_git_ref)
    tinh_kiem_chong(kq)
    tinh_wau_dau(kq)
    tinh_chien_dich_google_ads(kq)
    sys.exit(1 if kq.in_bang() else 0)


if __name__ == "__main__":
    main()
