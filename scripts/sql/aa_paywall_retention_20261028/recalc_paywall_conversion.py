#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tái lập các con số của KB products/AA/knowledge-base/insights/paywall-conversion.md (Artasy, AA).

MÃ DỰNG LẠI NGÀY 28/10/2026 ĐỂ TÁI LẬP. Các đoạn Python đọc CSV đã dùng để dựng số của KB trong phiên
phân tích ngày 28/10/2026 không được lưu; file này viết lại đúng các phép tính đó (cùng luật khử trùng
theo (user, timestamp), cùng luật gán lại nguồn cho lượt mua không có paywall_source, cùng định nghĩa
"mở lại <=1 giây" = paywall_exit_click liền trước) rồi tự so với số KB.

Chỉ đọc CSV đã trích sẵn trong products/AA/Raw Data/GA4/adhoc/ (không truy vấn BigQuery).
Chạy:   python -X utf8 scripts/sql/aa_paywall_retention_20261028/recalc_paywall_conversion.py
Cuối cùng in bảng "mục KB | chỉ tiêu | tính lại | KB | khớp?"; thoát mã 1 nếu có số lệch.
"khớp" = bằng nhau sau khi làm tròn đúng số chữ số thập phân mà KB ghi.
"""

import csv
import gzip
import statistics
import sys
from collections import Counter, defaultdict, namedtuple
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PRODUCT = "AA"
ROOT = Path(__file__).resolve().parents[3]          # scripts/sql/<thư mục>/x.py -> gốc repo
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
ADHOC = raw_dir("GA4", "adhoc", code=PRODUCT)

F_CR = ADHOC / f"paywall_cr_by_source_{PRODUCT}_2026-08-06_2026-10-04.csv"             # aa_paywall_cr_by_source.sql
F_UNS = ADHOC / f"paywall_unsourced_payments_{PRODUCT}_2026-08-06_2026-10-04.csv"      # aa_paywall_unsourced_payments.sql
F_VBP = ADHOC / f"paywall_views_before_purchase_{PRODUCT}_2026-08-06_2026-10-04.csv"   # aa_paywall_views_before_purchase.sql
F_PRE = ADHOC / f"paywall_prepath_features_{PRODUCT}_2026-08-23_2026-09-29.csv.gz"     # aa_paywall_prepath_features.sql
F_DEV = ADHOC / f"paywall_appbar_device_{PRODUCT}_2026-08-23_2026-09-29.csv.gz"        # aa_paywall_appbar_device.sql
F_PARAM = ADHOC / f"ga4_event_param_values_{PRODUCT}_2026-09-01_2026-09-30.csv"        # aa_event_param_values.sql

NGUONG_NGUON_NHO = 800    # nguồn có dưới 800 lượt xem gộp thành dòng "bốn nguồn còn lại" (như bảng KB)

# ----------------------------------------------------------------------------------------------
# EXPECT: số KB trích. (mục KB, chỉ tiêu, giá trị KB, số chữ số thập phân KB ghi; None = so bằng nhau)
# Giá trị kiểu chuỗi = cả dòng/ô của bảng KB, so nguyên văn.
# ----------------------------------------------------------------------------------------------
M_DOC = "Cách đọc số"
M_CR = "CR theo paywall_source"
M_TYPE = "CR theo paywall_source (theo type)"
M_VBP = "Số lượt xem trước khi mua lần đầu"
M_NHANH = "app_bar: mở lại <=1 giây"
M_CON = "app_bar: phần còn lại"
M_KQ = "app_bar: kết quả (cột o_pay_7d)"
M_MO = "Câu hỏi còn mở về app_bar"

EXPECT = [
    # --- Cách đọc số ---
    (M_DOC, "lượt paywall_payment_complete (GA4)", 610, None),
    (M_DOC, "  trong đó iOS", 553, None),
    (M_DOC, "  trong đó Android", 57, None),
    (M_DOC, "lượt mua không có paywall_source", 61, None),
    (M_DOC, "  trong đó trên Android (KB: đều iOS)", 0, None),
    (M_DOC, "lượt mua đã có nguồn", 549, None),
    (M_DOC, "luật gán lại tái hiện đúng nguồn (khớp / có nguồn)", "549 / 549", None),
    (M_DOC, "  cách lượt xem <=5 phút", 507, None),
    (M_DOC, "  cách lượt xem <=1 giờ", 39, None),
    (M_DOC, "  cách lượt xem >1 giờ", 3, None),
    (M_DOC, "lượt mua không nguồn được gán lại", 28, None),
    (M_DOC, "lượt mua không nguồn giữ 'không gán được'", 33, None),
    (M_DOC, "  trong đó không có lượt xem nào trước đó", 28, None),
    (M_DOC, "  trong đó cách lượt xem >1 giờ", 5, None),
    (M_DOC, "lượt xem app_bar thô (trước khử trùng; so 4.970)", 5003, None),
    # --- CR theo paywall_source (cả dòng bảng: lượt xem | lượt mua | CR | iOS mua / xem | Android mua / xem) ---
    (M_CR, "app_launch", "65.923 | 77 | 0,12% | 60 / 40.846 (0,15%) | 17 / 25.077 (0,07%)", None),
    (M_CR, "premium_pic", "42.227 | 119 | 0,28% | 111 / 24.375 (0,46%) | 8 / 17.852 (0,04%)", None),
    (M_CR, "onboarding", "31.666 | 128 | 0,40% | 120 / 20.655 (0,58%) | 8 / 11.011 (0,07%)", None),
    (M_CR, "premium_palette", "20.528 | 64 | 0,31% | 58 / 13.892 (0,42%) | 6 / 6.636 (0,09%)", None),
    (M_CR, "intro_offer_paywall", "19.258 | 18 | 0,09% | 16 / 12.810 (0,12%) | 2 / 6.448 (0,03%)", None),
    (M_CR, "app_bar", "7.660 | 113 | 1,48% | 104 / 3.830 (2,72%) | 9 / 3.830 (0,23%)", None),
    (M_CR, "intro_floating_button", "4.186 | 29 | 0,69% | 25 / 2.910 (0,86%) | 4 / 1.276 (0,31%)", None),
    (M_CR, "blank_canvas", "3.147 | 1 | 0,03% | 1 / 1.541 | 0 / 1.606", None),
    (M_CR, "intro_offer", "2.428 | 5 | 0,21% | 5 / 1.891 (0,26%) | 0 / 537", None),
    (M_CR, "home_banner", "1.653 | 3 | 0,18% | 2 / 501 (0,40%) | 1 / 1.152", None),
    (M_CR, "demo_brush", "1.424 | 15 | 1,05% | 13 / 725 (1,79%) | 2 / 699 (0,29%)", None),
    (M_CR, "premium_collection", "1.317 | 2 | 0,15% | 2 / 683 (0,29%) | 0 / 634", None),
    (M_CR, "after_fm_session", "1.306 | 1 | 0,08% | 1 / 655 | 0 / 651", None),
    (M_CR, "color_peek", "1.064 | 1 | 0,09% | 1 / 681 | 0 / 383", None),
    (M_CR, "remove_ads", "836 | 1 | 0,12% | 1 / 453 | 0 / 383", None),
    (M_CR, "bốn nguồn còn lại: tên", "app_banner, finish_scr, special_offer_account, special_offer_popup", None),
    (M_CR, "bốn nguồn còn lại: dòng", "49 | 0 | — | 0 / 49 | —", None),
    (M_CR, "Tổng có nguồn", "204.672 | 577 | 0,28% | 520 / 126.497 (0,41%) | 57 / 78.175 (0,07%)", None),
    # --- theo type ---
    (M_TYPE, "type normal: mua / xem (trước khi gán lại 28 lượt)", "451 / 158.878 (0,28%)", None),
    (M_TYPE, "type intro_offer: mua / xem (trước khi gán lại)", "42 / 23.444 (0,18%)", None),
    (M_TYPE, "lượt xem có nguồn nhưng không có type", 22350, None),
    # --- Số lượt xem trước khi mua lần đầu ---
    (M_VBP, "người mua lần đầu có nguồn", 561, None),
    (M_VBP, "onboarding: người mua / trung bình", "126 / 1,00", None),
    (M_VBP, "intro_offer_paywall: người mua / trung bình", "18 / 1,17", None),
    (M_VBP, "demo_brush: người mua / trung bình", "15 / 1,20", None),
    (M_VBP, "app_bar: người mua / trung bình", "107 / 1,74", None),
    (M_VBP, "premium_palette: người mua / trung bình", "64 / 2,17", None),
    (M_VBP, "intro_floating_button: người mua / trung bình", "29 / 2,17", None),
    (M_VBP, "premium_pic: người mua / trung bình", "115 / 2,20", None),
    (M_VBP, "app_launch: người mua / trung bình", "73 / 4,00", None),
    (M_VBP, "app_launch: trung vị", 2, None),
    (M_VBP, "chung: trung bình số lượt xem cùng nguồn", 2.0, 1),
    (M_VBP, "chung: trung vị", 1, None),
    (M_VBP, "chung: mua ngay ở lượt xem đầu tiên của nguồn (%)", 62.2, 1),
    (M_VBP, "gộp mọi nguồn paywall: trung bình", 5.6, 1),
    (M_VBP, "gộp mọi nguồn paywall: trung vị", 3, None),
    (M_VBP, "người dùng mới trong kỳ: số người", 506, None),
    (M_VBP, "người dùng mới trong kỳ: trung bình", 1.98, 2),
    # --- app_bar: mở lại nhanh ---
    (M_NHANH, "lượt xem app_bar (đã khử trùng)", 4970, None),
    (M_NHANH, "user app_bar", 3243, None),
    (M_NHANH, "lượt xem mọi nguồn paywall (đã khử trùng)", 132675, None),
    (M_NHANH, "app_bar có lượt xem paywall khác trước đó trong phiên (%)", 96.9, 1),
    (M_NHANH, "app_bar có paywall_exit_click là event paywall liền trước (%)", 95.8, 1),
    (M_NHANH, "nguồn giữa phiên khác: tỉ lệ có paywall trước trong phiên, thấp nhất (%)", 92, 0),
    (M_NHANH, "nguồn giữa phiên khác: cao nhất (%)", 98, 0),
    (M_NHANH, "app_bar mở lại <=1 giây: lượt", 2057, None),
    (M_NHANH, "app_bar mở lại <=1 giây (%)", 41.4, 1),
    (M_NHANH, "app_bar mở lại <=0,5 giây (%)", 28.9, 1),
    (M_NHANH, "app_bar mở lại <=3 giây (%)", 50.1, 1),
    (M_NHANH, "nguồn khác mở lại <=1 giây: lượt", 689, None),
    (M_NHANH, "nguồn khác: mẫu số (mọi lượt không phải app_bar)", 127705, None),
    (M_NHANH, "nguồn khác mở lại <=1 giây (%)", 0.5, 1),
    (M_NHANH, "mọi lượt paywall mở <=1 giây kể từ một lần thoát", 2746, None),
    (M_NHANH, "app_bar chiếm trong các lượt mở <=1 giây (%)", 74.9, 1),
    (M_NHANH, "trung vị độ trễ kể từ lần thoát, iOS (giây)", 0.3, 1),
    (M_NHANH, "trung vị độ trễ kể từ lần thoát, Android (giây)", 0.5, 1),
    (M_NHANH, "lượt mở lại nhanh là máy tính bảng (%)", 95.4, 1),
    (M_NHANH, "iPad: mở lại nhanh / lượt app_bar", "876 / 2.317 (37,8%)", None),
    (M_NHANH, "Android tablet: mở lại nhanh / lượt app_bar", "1.087 / 1.942 (56,0%)", None),
    (M_NHANH, "Android điện thoại: mở lại nhanh / lượt app_bar", "92 / 597 (15,4%)", None),
    (M_NHANH, "iPhone: mở lại nhanh / lượt app_bar", "2 / 111 (1,8%)", None),
    (M_NHANH, "iOS bản 2.1.4: mở lại nhanh / lượt app_bar", "436 / 1.007 (43,3%)", None),
    (M_NHANH, "iOS bản 2.1.5: mở lại nhanh / lượt app_bar", "422 / 1.334 (31,6%)", None),
    (M_NHANH, "Android bản 2.1.4: mở lại nhanh (%)", 46.0, 1),
    (M_NHANH, "Android bản 2.1.5: mở lại nhanh (%)", 46.7, 1),
    (M_NHANH, "iOS 23/08-05/09 (%)", 41.4, 1),
    (M_NHANH, "iOS 06-19/09 (%)", 34.5, 1),
    (M_NHANH, "iOS 20-29/09 (%)", 29.3, 1),
    (M_NHANH, "Android 23/08-05/09 (%)", 45.4, 1),
    (M_NHANH, "Android 06-19/09 (%)", 49.6, 1),
    (M_NHANH, "Android 20-29/09 (%)", 45.0, 1),
    # --- app_bar: phần còn lại ---
    (M_CON, "lượt không phải mở lại <=1 giây", 2913, None),
    (M_CON, "  chiếm app_bar (%)", 58.6, 1),
    (M_CON, "  event liền trước color_fm_session_end (%)", 22.2, 1),
    (M_CON, "  event liền trước home_scr_view (%)", 16.2, 1),
    (M_CON, "  event liền trước noti_permission (%)", 9.8, 1),
    (M_CON, "  event liền trước collection_scr_view (%)", 7.3, 1),
    (M_CON, "  event liền trước myzone_scr_view (%)", 5.1, 1),
    (M_CON, "  trung vị phiên (giây)", 319, 0),
    (M_CON, "  chưa vẽ nét nào (%)", 48.6, 1),
    (M_CON, "toàn bộ app_bar: trung vị phiên (giây)", 186.5, 1),
    (M_CON, "toàn bộ app_bar: chưa vẽ nét nào (%)", 58.5, 1),
    (M_CON, "toàn bộ app_bar: xem trong 1 ngày kể từ lúc cài (%)", 59.1, 1),
    # --- app_bar: kết quả 7 ngày (mua / lượt) ---
    (M_KQ, "iOS, app_bar mở lại <=1 giây", "17 / 878 (1,9%)", None),
    (M_KQ, "iOS, app_bar còn lại", "188 / 1.550 (12,1%)", None),
    (M_KQ, "iOS, nguồn paywall khác", "1.548 / 78.860 (2,0%)", None),
    (M_KQ, "Android, app_bar mở lại <=1 giây", "10 / 1.179 (0,9%)", None),
    (M_KQ, "Android, app_bar còn lại", "17 / 1.363 (1,3%)", None),
    (M_KQ, "Android, nguồn paywall khác", "221 / 48.762 (0,45%)", None),
    (M_KQ, "gộp hai nền tảng, app_bar", "232 / 4.970 (4,7%)", None),
    (M_KQ, "gộp hai nền tảng, nguồn khác", "1.769 / 127.622 (1,4%)", None),
    # --- câu hỏi còn mở ---
    (M_MO, "paywall_exit_click có paywall_source = unknown (09/2026): lượt / tổng", "1.997 / 97.999", None),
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


def pc(a, b, dec=2):
    return so_vn(100 * a / b, dec) + "%" if b else "—"


def o_ca(a, b, dec=2, luon_hien_pct=False):
    """'mua / xem (pct)': KB chỉ in phần trăm khi có từ 2 lượt mua trở lên."""
    s = f"{n_vn(a)} / {n_vn(b)}"
    if (a >= 2 or luon_hien_pct) and b:
        s += f" ({pc(a, b, dec)})"
    return s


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
            print(f"| {muc} | {ten.strip()} | {got} | {kb} | {'khớp' if ok else 'LỆCH'} |")
            if not ok:
                lech.append((muc, ten.strip(), got, kb))
        print(f"\nTổng: {len(self.dong)} chỉ tiêu, {len(self.dong) - len(lech)} khớp, {len(lech)} lệch.")
        for muc, ten, got, kb in lech:
            print(f"  LỆCH [{muc}] {ten}: tính lại = {got} | KB = {kb}")
            if ten in self.ghi:
                print(f"       ghi chú: {self.ghi[ten]}")
        return len(lech)


def mo_csv(path):
    """Mở CSV hoặc CSV nén gzip (tự thử đuôi còn lại nếu file không có)."""
    p = Path(path)
    if not p.exists():
        thay = p.with_suffix("") if p.suffix == ".gz" else Path(str(p) + ".gz")
        if not thay.exists():
            raise SystemExit(f"Thiếu file dữ liệu: {p.relative_to(ROOT)}")
        p = thay
    if p.suffix == ".gz":
        return gzip.open(p, "rt", encoding="utf-8", newline="")
    return open(p, "r", encoding="utf-8", newline="")


def doc_csv(path):
    with mo_csv(path) as fh:
        yield from csv.DictReader(fh)


def so_thuc(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ----------------------------------------------------------------------------------------------
# 1) Lượt mua không có nguồn, luật gán lại theo lượt xem gần nhất trong 1 giờ ("Cách đọc số")
# ----------------------------------------------------------------------------------------------
def tinh_mua_khong_nguon(kq):
    tong = Counter()                 # theo nền tảng
    co_nguon = khop = 0
    khoang = Counter()               # khoảng cách tới lượt xem trước, chỉ lượt mua CÓ nguồn
    khong_nguon = Counter()          # (nền tảng, khoảng cách) cho lượt mua KHÔNG có nguồn
    for r in doc_csv(F_UNS):
        n = int(r["pay_events"])
        tong[r["platform"]] += n
        if r["pay_has_source"] == "has_source":
            co_nguon += n
            khop += n if r["match_with_own_source"] == "True" else 0
            khoang[r["gap_since_last_view"]] += n
        else:
            khong_nguon[(r["platform"], r["gap_since_last_view"])] += n
    n_khong = sum(khong_nguon.values())
    gan_lai = khong_nguon[("IOS", "le_5min")] + khong_nguon[("IOS", "le_1h")] \
        + khong_nguon[("ANDROID", "le_5min")] + khong_nguon[("ANDROID", "le_1h")]
    kq.so("lượt paywall_payment_complete (GA4)", sum(tong.values()))
    kq.so("  trong đó iOS", tong["IOS"])
    kq.so("  trong đó Android", tong["ANDROID"])
    kq.so("lượt mua không có paywall_source", n_khong)
    kq.so("  trong đó trên Android (KB: đều iOS)", sum(v for (p, _), v in khong_nguon.items() if p == "ANDROID"))
    kq.so("lượt mua đã có nguồn", co_nguon)
    kq.so("luật gán lại tái hiện đúng nguồn (khớp / có nguồn)", f"{khop} / {co_nguon}")
    kq.so("  cách lượt xem <=5 phút", khoang["le_5min"])
    kq.so("  cách lượt xem <=1 giờ", khoang["le_1h"])
    kq.so("  cách lượt xem >1 giờ", khoang["gt_1h"])
    kq.so("lượt mua không nguồn được gán lại", gan_lai)
    kq.so("lượt mua không nguồn giữ 'không gán được'", n_khong - gan_lai)
    kq.so("  trong đó không có lượt xem nào trước đó",
          sum(v for (_, g), v in khong_nguon.items() if g == "no_view"))
    kq.so("  trong đó cách lượt xem >1 giờ", sum(v for (_, g), v in khong_nguon.items() if g == "gt_1h"))


# ----------------------------------------------------------------------------------------------
# 2) Bảng CR mua theo paywall_source (06/08-04/10/2026): lượt xem đã khử trùng, lượt mua đã gán lại
# ----------------------------------------------------------------------------------------------
def tinh_cr_theo_nguon(kq):
    xem = defaultdict(Counter)       # xem[nguồn][nền tảng] = view_dedup
    mua = defaultdict(Counter)       # mua[nguồn][nền tảng] = pay_dedup (chưa gán lại)
    for r in doc_csv(F_CR):
        if r["paywall_source"] == "(not set)":          # lượt mua không nguồn: gán lại ở bước dưới
            continue
        xem[r["paywall_source"]][r["platform"]] += int(r["view_dedup"])
        mua[r["paywall_source"]][r["platform"]] += int(r["pay_dedup"])
    gan_lai = defaultdict(Counter)
    for r in doc_csv(F_UNS):
        if r["pay_has_source"] == "no_source" and r["gap_since_last_view"] in ("le_5min", "le_1h"):
            gan_lai[r["assigned_source"]][r["platform"]] += int(r["pay_events"])
    thieu = set(gan_lai) - set(xem)
    if thieu:
        raise SystemExit(f"Nguồn gán lại không có trong bảng lượt xem: {sorted(thieu)}")

    dong = {}
    for s in xem:
        vi, va = xem[s]["IOS"], xem[s]["ANDROID"]
        pi = mua[s]["IOS"] + gan_lai[s]["IOS"]
        pa = mua[s]["ANDROID"] + gan_lai[s]["ANDROID"]
        dong[s] = (vi, va, pi, pa)

    def hien(vi, va, pi, pa):
        ca_hai = pi + pa
        v = vi + va
        o_android = o_ca(pa, va) if va else "—"
        return f"{n_vn(v)} | {ca_hai} | {pc(ca_hai, v)} | {o_ca(pi, vi)} | {o_android}"

    thu_tu = sorted(dong, key=lambda s: -(dong[s][0] + dong[s][1]))
    lon = [s for s in thu_tu if dong[s][0] + dong[s][1] >= NGUONG_NGUON_NHO]
    nho = [s for s in thu_tu if dong[s][0] + dong[s][1] < NGUONG_NGUON_NHO]
    print("== Bảng CR tính lại (định dạng KB): lượt xem | lượt mua | CR | iOS mua / xem | Android mua / xem ==")
    for s in lon:
        txt = hien(*dong[s])
        print(f"| {s} | {txt} |")
        kq.so(s, txt)
    cong = [sum(dong[s][i] for s in nho) for i in range(4)]
    kq.so("bốn nguồn còn lại: tên", ", ".join(sorted(nho)))
    # KB ghi "—" ở cột CR khi nhóm gộp không có lượt mua nào (quy ước trình bày, không phải số khác)
    cr_nho = pc(cong[2] + cong[3], cong[0] + cong[1]) if cong[2] + cong[3] else "—"
    txt_nho = (f"{n_vn(cong[0] + cong[1])} | {cong[2] + cong[3]} | {cr_nho} "
               f"| {o_ca(cong[2], cong[0])} | {o_ca(cong[3], cong[1]) if cong[1] else '—'}")
    print(f"| bốn nguồn còn lại | {txt_nho} |")
    kq.so("bốn nguồn còn lại: dòng", txt_nho)
    tong = [sum(dong[s][i] for s in dong) for i in range(4)]
    txt_tong = hien(*tong)
    print(f"| Tổng có nguồn | {txt_tong} |")
    kq.so("Tổng có nguồn", txt_tong)


# ----------------------------------------------------------------------------------------------
# 3) CR theo `type` (trước khi gán lại 28 lượt)
# ----------------------------------------------------------------------------------------------
def tinh_theo_type(kq):
    xem, mua = Counter(), Counter()
    for r in doc_csv(F_CR):
        if r["paywall_source"] == "(not set)":
            continue
        xem[r["paywall_type"]] += int(r["view_dedup"])
        mua[r["paywall_type"]] += int(r["pay_dedup"])
    kq.so("type normal: mua / xem (trước khi gán lại 28 lượt)", o_ca(mua["normal"], xem["normal"], luon_hien_pct=True))
    kq.so("type intro_offer: mua / xem (trước khi gán lại)",
          o_ca(mua["intro_offer"], xem["intro_offer"], luon_hien_pct=True))
    kq.so("lượt xem có nguồn nhưng không có type", xem["(not set)"])


# ----------------------------------------------------------------------------------------------
# 4) Số lượt xem paywall trước khi mua lần đầu
# ----------------------------------------------------------------------------------------------
def tinh_luot_xem_truoc_khi_mua(kq):
    dong = list(doc_csv(F_VBP))
    dau = [r for r in dong if r["pay_rank"] == "1"]
    co_nguon = [r for r in dau if r["assigned_src"]]
    theo = defaultdict(list)
    for r in co_nguon:
        theo[r["assigned_src"]].append(int(r["views_same_src"]))
    kq.so("người mua lần đầu có nguồn", len(co_nguon))
    for s in ("onboarding", "intro_offer_paywall", "demo_brush", "app_bar", "premium_palette",
              "intro_floating_button", "premium_pic", "app_launch"):
        ds = theo[s]
        kq.so(f"{s}: người mua / trung bình", f"{len(ds)} / {so_vn(sum(ds) / len(ds), 2)}")
    kq.so("app_launch: trung vị", statistics.median(theo["app_launch"]))
    tat_ca = [int(r["views_same_src"]) for r in co_nguon]
    kq.so("chung: trung bình số lượt xem cùng nguồn", sum(tat_ca) / len(tat_ca))
    kq.so("chung: trung vị", statistics.median(tat_ca))
    kq.so("chung: mua ngay ở lượt xem đầu tiên của nguồn (%)", 100 * sum(1 for x in tat_ca if x == 1) / len(tat_ca))
    moi_nguon = [int(r["views_all"]) for r in co_nguon]
    kq.so("gộp mọi nguồn paywall: trung bình", sum(moi_nguon) / len(moi_nguon))
    kq.so("gộp mọi nguồn paywall: trung vị", statistics.median(moi_nguon))
    moi = [int(r["views_same_src"]) for r in co_nguon if r["new_in_window"] == "True"]
    kq.so("người dùng mới trong kỳ: số người", len(moi))
    kq.so("người dùng mới trong kỳ: trung bình", sum(moi) / len(moi))


# ----------------------------------------------------------------------------------------------
# 5) app_bar: đọc file prepath (một dòng mỗi lượt xem, mọi nguồn), khử trùng theo (uid_hash, view_ts)
# ----------------------------------------------------------------------------------------------
Luot = namedtuple("Luot", "ngay ts uid nen_tang nguon s_pw last_pw tre phien chua_ve tu_cai p1 mua7d")


def doc_prepath():
    thay, luot = set(), []
    tho = ab_tho = 0
    for r in doc_csv(F_PRE):
        tho += 1
        ab_tho += r["paywall_source"] == "app_bar"
        khoa = (r["uid_hash"], r["view_ts"])
        if khoa in thay:
            continue
        thay.add(khoa)
        luot.append(Luot(
            r["view_date_vn"], r["view_ts"], r["uid_hash"], r["platform"], r["paywall_source"],
            so_thuc(r["s_pw_views"]) or 0, r["last_pw_event"], so_thuc(r["sec_since_last_pw_event"]),
            so_thuc(r["sec_in_session"]), r["sec_since_last_stroke"] == "", so_thuc(r["days_since_install"]),
            r["p1"], (so_thuc(r["o_pay_7d"]) or 0) > 0))
    return luot, tho, ab_tho


def doc_thiet_bi():
    return {(r["uid_hash"], r["view_ts"]): (r["platform"], r["dev_cat"], r["app_ver"]) for r in doc_csv(F_DEV)}


def nhanh(r, nguong=1.0):
    """Lượt xem mở lại <= nguong giây kể từ paywall_exit_click liền trước."""
    return r.last_pw == "paywall_exit_click" and r.tre is not None and r.tre <= nguong


def tinh_appbar_mo_lai_nhanh(kq, luot, ab_tho, dev):
    ab = [r for r in luot if r.nguon == "app_bar"]
    kq.so("lượt xem app_bar thô (trước khử trùng; so 4.970)", ab_tho)
    kq.so("lượt xem app_bar (đã khử trùng)", len(ab))
    kq.so("user app_bar", len({r.uid for r in ab}))
    kq.so("lượt xem mọi nguồn paywall (đã khử trùng)", len(luot))
    kq.so("app_bar có lượt xem paywall khác trước đó trong phiên (%)", 100 * sum(r.s_pw > 0 for r in ab) / len(ab))
    kq.so("app_bar có paywall_exit_click là event paywall liền trước (%)",
          100 * sum(r.last_pw == "paywall_exit_click" for r in ab) / len(ab))
    # nguồn giữa phiên khác: 12 nguồn nhiều lượt nhất, bỏ app_bar và hai nguồn mở đầu phiên (app_launch, onboarding)
    n_nguon, co_truoc = Counter(r.nguon for r in luot), Counter(r.nguon for r in luot if r.s_pw > 0)
    top12 = [s for s, _ in n_nguon.most_common(12)]
    giua = [100 * co_truoc[s] / n_nguon[s] for s in top12 if s not in ("app_bar", "app_launch", "onboarding")]
    kq.so("nguồn giữa phiên khác: tỉ lệ có paywall trước trong phiên, thấp nhất (%)", min(giua))
    kq.so("nguồn giữa phiên khác: cao nhất (%)", max(giua))

    nhanh_ab = [r for r in ab if nhanh(r)]
    kq.so("app_bar mở lại <=1 giây: lượt", len(nhanh_ab))
    kq.so("app_bar mở lại <=1 giây (%)", 100 * len(nhanh_ab) / len(ab))
    kq.so("app_bar mở lại <=0,5 giây (%)", 100 * sum(nhanh(r, 0.5) for r in ab) / len(ab))
    kq.so("app_bar mở lại <=3 giây (%)", 100 * sum(nhanh(r, 3) for r in ab) / len(ab))
    khac = [r for r in luot if r.nguon != "app_bar"]          # mẫu số gồm cả 83 lượt nguồn 'debug', như bản gốc
    n_khac = sum(nhanh(r) for r in khac)
    kq.so("nguồn khác mở lại <=1 giây: lượt", n_khac)
    kq.so("nguồn khác: mẫu số (mọi lượt không phải app_bar)", len(khac))
    kq.so("nguồn khác mở lại <=1 giây (%)", 100 * n_khac / len(khac))
    tat_ca_nhanh = sum(nhanh(r) for r in luot)
    kq.so("mọi lượt paywall mở <=1 giây kể từ một lần thoát", tat_ca_nhanh)
    kq.so("app_bar chiếm trong các lượt mở <=1 giây (%)", 100 * len(nhanh_ab) / tat_ca_nhanh)
    kq.so("trung vị độ trễ kể từ lần thoát, iOS (giây)",
          statistics.median([r.tre for r in nhanh_ab if r.nen_tang == "IOS"]))
    kq.so("trung vị độ trễ kể từ lần thoát, Android (giây)",
          statistics.median([r.tre for r in nhanh_ab if r.nen_tang == "ANDROID"]))

    # tách theo loại máy (file thiết bị ghép theo (uid_hash, view_ts))
    tong_m, nhanh_m = Counter(), Counter()
    for r in ab:
        d = dev.get((r.uid, r.ts))
        khoa = (d[0], d[1]) if d else ("?", "?")
        tong_m[khoa] += 1
        nhanh_m[khoa] += nhanh(r)
    n_tablet = sum(v for k, v in nhanh_m.items() if k[1] == "tablet")
    kq.so("lượt mở lại nhanh là máy tính bảng (%)", 100 * n_tablet / sum(nhanh_m.values()))
    for ten, khoa in (("iPad", ("IOS", "tablet")), ("Android tablet", ("ANDROID", "tablet")),
                      ("Android điện thoại", ("ANDROID", "mobile")), ("iPhone", ("IOS", "mobile"))):
        kq.so(f"{ten}: mở lại nhanh / lượt app_bar", o_ca(nhanh_m[khoa], tong_m[khoa], 1, True))

    # theo bản app (nền tảng + bản từ file thiết bị)
    ban = defaultdict(lambda: [0, 0])
    for r in ab:
        d = dev.get((r.uid, r.ts), ("?", "?", "?"))
        ban[(d[0], d[2])][1] += 1
        ban[(d[0], d[2])][0] += nhanh(r)
    for ten, khoa in (("iOS bản 2.1.4", ("IOS", "2.1.4")), ("iOS bản 2.1.5", ("IOS", "2.1.5"))):
        kq.so(f"{ten}: mở lại nhanh / lượt app_bar", o_ca(ban[khoa][0], ban[khoa][1], 1, True))
    for v in ("2.1.4", "2.1.5"):
        kq.so(f"Android bản {v}: mở lại nhanh (%)", 100 * ban[("ANDROID", v)][0] / ban[("ANDROID", v)][1])

    # theo ba khoảng ngày xem (ngày theo giờ Việt Nam)
    def khoang_ngay(ngay):
        return "23/08-05/09" if ngay <= "2026-09-05" else ("06-19/09" if ngay <= "2026-09-19" else "20-29/09")
    kn = defaultdict(lambda: [0, 0])
    for r in ab:
        k = (r.nen_tang, khoang_ngay(r.ngay))
        kn[k][1] += 1
        kn[k][0] += nhanh(r)
    for nen, ten in (("IOS", "iOS"), ("ANDROID", "Android")):
        for w in ("23/08-05/09", "06-19/09", "20-29/09"):
            kq.so(f"{ten} {w} (%)", 100 * kn[(nen, w)][0] / kn[(nen, w)][1])


def tinh_appbar_phan_con_lai(kq, luot):
    ab = [r for r in luot if r.nguon == "app_bar"]
    con = [r for r in ab if not nhanh(r)]
    kq.so("lượt không phải mở lại <=1 giây", len(con))
    kq.so("  chiếm app_bar (%)", 100 * len(con) / len(ab))
    p1 = Counter(r.p1 for r in con)
    for ev in ("color_fm_session_end", "home_scr_view", "noti_permission", "collection_scr_view", "myzone_scr_view"):
        kq.so(f"  event liền trước {ev} (%)", 100 * p1[ev] / len(con))
    kq.so("  trung vị phiên (giây)", statistics.median([r.phien for r in con if r.phien is not None]))
    kq.so("  chưa vẽ nét nào (%)", 100 * sum(r.chua_ve for r in con) / len(con))
    kq.so("toàn bộ app_bar: trung vị phiên (giây)", statistics.median([r.phien for r in ab if r.phien is not None]))
    kq.so("toàn bộ app_bar: chưa vẽ nét nào (%)", 100 * sum(r.chua_ve for r in ab) / len(ab))
    tu_cai = [r.tu_cai for r in ab if r.tu_cai is not None]
    kq.so("toàn bộ app_bar: xem trong 1 ngày kể từ lúc cài (%)", 100 * sum(x <= 1 for x in tu_cai) / len(tu_cai))


def tinh_appbar_ket_qua_7_ngay(kq, luot):
    """Tỉ lệ lượt xem có ít nhất một lượt mua trong 7 ngày kế tiếp (o_pay_7d > 0); KHÔNG lọc theo độ dài theo dõi."""
    ab = [r for r in luot if r.nguon == "app_bar"]
    khac = [r for r in luot if r.nguon not in ("app_bar", "debug")]       # 127.622 lượt: bỏ nguồn 'debug'
    def kiem(chi_tieu, nhom, dec):
        mua, xem = sum(r.mua7d for r in nhom), len(nhom)
        kq.so(chi_tieu, o_ca(mua, xem, dec, True))
        chinh_xac = 100 * mua / xem
        mot_buoc = so_vn(chinh_xac, dec)
        # làm tròn hai bước (thêm một chữ số rồi mới tới số chữ số KB, nửa làm tròn lên) có cho ra số khác không?
        buoc_1 = Decimal(f"{chinh_xac:.{dec + 1}f}")
        buoc_2 = buoc_1.quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
        hai_buoc = so_vn(float(buoc_2), dec)
        if mot_buoc != hai_buoc:
            kq.ghi_chu(chi_tieu, f"{mua}/{xem} = {so_vn(chinh_xac, 3)}%: làm tròn một lần ra {mot_buoc}%; "
                                 f"chỉ khi làm tròn hai bước ({so_vn(float(buoc_1), dec + 1)}% rồi {hai_buoc}%) mới ra {hai_buoc}%")

    for nen, ten in (("IOS", "iOS"), ("ANDROID", "Android")):
        a = [r for r in ab if r.nen_tang == nen]
        k = [r for r in khac if r.nen_tang == nen]
        kiem(f"{ten}, app_bar mở lại <=1 giây", [r for r in a if nhanh(r)], 1)
        kiem(f"{ten}, app_bar còn lại", [r for r in a if not nhanh(r)], 1)
        kiem(f"{ten}, nguồn paywall khác", k, 1 if nen == "IOS" else 2)
    kq.so("gộp hai nền tảng, app_bar", o_ca(sum(r.mua7d for r in ab), len(ab), 1, True))
    kq.so("gộp hai nền tảng, nguồn khác", o_ca(sum(r.mua7d for r in khac), len(khac), 1, True))


def tinh_exit_unknown(kq):
    """Lượt paywall_exit_click mang paywall_source = unknown (bảng giá trị tham số tháng 09/2026)."""
    for r in doc_csv(F_PARAM):
        if r["event_name"] == "paywall_exit_click" and r["key"] == "paywall_source":
            gia_tri = {}
            for phan in r["top_values"].split(" ; "):
                ten, _, so = phan.rpartition("=")
                gia_tri[ten] = int(so)
            kq.so("paywall_exit_click có paywall_source = unknown (09/2026): lượt / tổng",
                  f"{n_vn(gia_tri['unknown'])} / {n_vn(int(r['n']))}")
            return


def main():
    kq = KetQua(EXPECT)
    tinh_mua_khong_nguon(kq)
    tinh_cr_theo_nguon(kq)
    tinh_theo_type(kq)
    tinh_luot_xem_truoc_khi_mua(kq)
    luot, tho, ab_tho = doc_prepath()
    print(f"== prepath: {n_vn(tho)} dòng thô, {n_vn(len(luot))} sau khử trùng theo (uid_hash, view_ts) ==")
    dev = doc_thiet_bi()
    tinh_appbar_mo_lai_nhanh(kq, luot, ab_tho, dev)
    tinh_appbar_phan_con_lai(kq, luot)
    tinh_appbar_ket_qua_7_ngay(kq, luot)
    tinh_exit_unknown(kq)
    sys.exit(1 if kq.in_bang() else 0)


if __name__ == "__main__":
    main()
