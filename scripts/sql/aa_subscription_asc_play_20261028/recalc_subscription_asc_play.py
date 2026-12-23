#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DỰNG LẠI NGÀY 28/10/2026 ĐỂ TÁI LẬP (không phải bản gốc).

Tái lập các số của `products/AA/knowledge-base/insights/subscription-renewal-cancel.md`
dựng từ App Store Connect (báo cáo Subscriber, Subscription, Subscription Event, Sales)
và Play Sales. Cùng ngày 28/10/2026 các số này đã được tính lại bằng những đoạn Python
đọc CSV chạy một lần, không lưu thành file; script này gom các đoạn đó lại, giữ nguyên
quy tắc lứa / ngày chốt / bỏ hoàn tiền / trọng số theo cột Quantity, và thêm bảng EXPECT
(số KB trích kèm mục) để tự kiểm.

Chạy:  python -X utf8 scripts/sql/aa_subscription_asc_play_20261028/recalc_subscription_asc_play.py
Đọc:   products/AA/Raw Data/Business Metrics/ASC Sales/{subscriber,subscription,subscription_event,sales}
       products/AA/Raw Data/Business Metrics/Play Sales/PlayGCS_Sales_*.csv
       (chỉ đọc CSV có sẵn; không gọi mạng, không ghi file, không in ID người dùng)
Thoát: mã 0 nếu mọi số khớp KB trong dung sai làm tròn; mã 1 nếu có số lệch hoặc không tính được.

Ngoài phạm vi script này (cần DB admin hoặc GA4, không có CSV trong repo): xem README.md.
"""
from __future__ import annotations

import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

PRODUCT = "AA"
ROOT = Path(__file__).resolve().parents[3]          # gốc repo: scripts/sql/<thư mục>/x.py -> parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (bộ giải đường dẫn dữ liệu theo sản phẩm)
BM = raw_dir("Business Metrics", code=PRODUCT)
ASC = BM / "ASC Sales"
PLAY = BM / "Play Sales"

# ---- Ngày chốt và mốc lứa, theo từng mục KB (đổi là số đổi) -------------------------------
CUTOFF = date(2026, 9, 30)             # §1, §8: ngày chốt để xét lứa đủ chín / đủ ngày quan sát
COHORT_START = date(2026, 5, 8)        # §1, §8: lứa sạch, lần trả đầu (iOS) từ 08/05/2026
COHORT_START_RAW = date(2026, 4, 13)   # §1: lứa bắt đầu 13/04 (phồng, lẫn người đã gia hạn trước dữ liệu)
IOS_ORDER_CUT = date(2026, 8, 16)      # §1 "theo đơn" iOS: chỉ xét đơn đến 16/08
ANDROID_FIRST = date(2026, 1, 1)       # §1 Android: lứa đơn gốc từ 01/01/2026
ANDROID_LAST = date(2026, 8, 17)       # §1 Android: lứa đơn gốc đến 17/08/2026 (đủ chín cho gói tháng)
ANDROID_ORDER_CUT = date(2026, 8, 16)  # §1 "theo đơn" Android: chỉ xét đơn đến 16/08
BILLING_END_A = date(2026, 9, 30)      # §6: cửa sổ Billing Retry thứ nhất (đến 30/09)
BILLING_END_B = date(2026, 10, 3)      # §6: hết dữ liệu ASC (đến 03/10)

# Số dòng của từng bảng lúc dựng lại ngày 28/10/2026: lệch = dữ liệu đã được kéo mới, số có thể đổi theo.
FINGERPRINT = {"subscriber": 3129, "subscription": 56199, "subscription_event": 3847,
               "sales": 46601, "play_sales": 568}

# =========================== BẢNG EXPECT: số KB trích, kèm mục ===========================
# X(khoá, mục KB, chỉ số, giá trị KB, dec, tol).  dec=None: khớp tuyệt đối (đếm, chuỗi, đúng/sai).
# dec=k: KB làm tròn k chữ số thập phân; khớp khi |tính lại - KB| <= nửa đơn vị chữ số thứ k.
# tol=t (chỉ khi KB ghi "khoảng"): khớp khi |tính lại - KB| <= t.
EXPECT: list[tuple] = []


def X(key, loc, label, kb, dec=None, tol=None):
    EXPECT.append((key, loc, label, kb, dec, tol))


# §1 iOS: lứa người mua lần đầu từ 08/05, đủ chín, bỏ hoàn tiền (ASC Subscriber)
for _t, _nm, (_k, _n, _p, _lo, _hi, _ka, _pa) in (
        ("m", "gói tháng", (108, 251, 43, 37, 49, 113, 45)),
        ("w", "gói tuần", (52, 96, 54, 44, 64, 55, 57))):
    X(f"s1.ios.{_t}.k", "§1 iOS", f"{_nm}: trả lần hai cùng gói (người)", _k)
    X(f"s1.ios.{_t}.n", "§1 iOS", f"{_nm}: cỡ lứa (người)", _n)
    X(f"s1.ios.{_t}.pct", "§1 iOS", f"{_nm}: tỉ lệ trả lần hai (%)", _p, 0)
    X(f"s1.ios.{_t}.lo", "§1 iOS", f"{_nm}: khoảng tin cậy Wilson 95%, cận dưới (%)", _lo, 0)
    X(f"s1.ios.{_t}.hi", "§1 iOS", f"{_nm}: khoảng tin cậy Wilson 95%, cận trên (%)", _hi, 0)
    X(f"s1.ios.{_t}.any_k", "§1 iOS", f"{_nm}: trả lần hai ở bất kỳ gói nào (người)", _ka)
    X(f"s1.ios.{_t}.any_pct", "§1 iOS", f"{_nm}: trả lần hai ở bất kỳ gói nào (%)", _pa, 0)
for _m, (_k, _n, _p) in ((5, (33, 70, 47)), (6, (31, 78, 40)), (7, (22, 52, 42)), (8, (22, 51, 43))):
    X(f"s1.ios.m{_m:02d}.k", "§1 bảng tháng", f"gói tháng iOS lứa {_m:02d}/2026: trả lần hai", _k)
    X(f"s1.ios.m{_m:02d}.n", "§1 bảng tháng", f"gói tháng iOS lứa {_m:02d}/2026: cỡ lứa", _n)
    X(f"s1.ios.m{_m:02d}.pct", "§1 bảng tháng", f"gói tháng iOS lứa {_m:02d}/2026: tỉ lệ (%)", _p, 0)
# §1: lứa bắt đầu 13/04 (số phồng, đã bị bác)
X("s1.ios.m.r13.k", "§1 lứa 13/04", "gói tháng, lứa từ 13/04: trả lần hai (người)", 207)
X("s1.ios.m.r13.n", "§1 lứa 13/04", "gói tháng, lứa từ 13/04: cỡ lứa (người)", 408)
X("s1.ios.m.r13.pct", "§1 lứa 13/04", "gói tháng, lứa từ 13/04: tỉ lệ (%)", 51, 0)
X("s1.ios.w.r13.k", "§1 lứa 13/04", "gói tuần, lứa từ 13/04: trả lần hai (người)", 94)
X("s1.ios.w.r13.n", "§1 lứa 13/04", "gói tuần, lứa từ 13/04: cỡ lứa (người)", 154)
X("s1.ios.w.r13.pct", "§1 lứa 13/04", "gói tuần, lứa từ 13/04: tỉ lệ (%)", 61, 0)
# §1 kiểm chiều ngược (Subscription Event)
X("s1.rev.cancel_first_m", "§1 chiều ngược", "gói tháng: huỷ ở kỳ trả phí đầu (lượt Cancel)", 202)
X("s1.rev.subscribe_m", "§1 chiều ngược", "gói tháng: lượt Subscribe đến 02/09", 390)
X("s1.rev.pct", "§1 chiều ngược", "gói tháng: huỷ ở kỳ đầu / Subscribe (%)", 52, 0)
# §1 cách tính theo đơn: iOS gói tháng, nối tiếp 20-45 ngày
for _m, (_k, _n, _p) in (("04", (102, 165, 62)), ("05", (109, 201, 54)), ("06", (112, 195, 57)),
                         ("07", (98, 178, 55)), ("08", (56, 101, 55))):
    X(f"s1.ord.ios.m{_m}.k", "§1 theo đơn iOS", f"đơn tháng {_m}/2026 được nối tiếp 20-45 ngày", _k)
    X(f"s1.ord.ios.m{_m}.n", "§1 theo đơn iOS", f"đơn tháng {_m}/2026: tổng đơn", _n)
    X(f"s1.ord.ios.m{_m}.pct", "§1 theo đơn iOS", f"đơn tháng {_m}/2026: tỉ lệ (%)", _p, 0)
X("s1.ord.ios.pool.k", "§1 theo đơn iOS", "gộp 05-08: đơn được nối tiếp", 375)
X("s1.ord.ios.pool.n", "§1 theo đơn iOS", "gộp 05-08: tổng đơn", 675)
X("s1.ord.ios.pool.pct", "§1 theo đơn iOS", "gộp 05-08: tỉ lệ (%)", 55.6, 1)
# §1 Android (Play Sales): lứa đơn gốc gói tháng 01/01-17/08/2026
for _m, (_k, _n, _p) in (("01", (10, 17, 59)), ("02", (4, 8, 50)), ("03", (18, 35, 51)), ("04", (9, 19, 47)),
                         ("05", (4, 11, 36)), ("06", (5, 13, 38)), ("07", (4, 8, 50)), ("08", (5, 16, 31))):
    X(f"s1.and.m{_m}.k", "§1 Android", f"lứa {_m}/2026: trả lần hai (đơn ..0)", _k)
    X(f"s1.and.m{_m}.n", "§1 Android", f"lứa {_m}/2026: cỡ lứa (đơn gốc)", _n)
    X(f"s1.and.m{_m}.pct", "§1 Android", f"lứa {_m}/2026: tỉ lệ (%)", _p, 0)
X("s1.and.pool.k", "§1 Android", "gộp: trả lần hai", 59)
X("s1.and.pool.n", "§1 Android", "gộp: cỡ lứa", 127)
X("s1.and.pool.pct", "§1 Android", "gộp: tỉ lệ (%)", 46, 0)
X("s1.and.pool.lo", "§1 Android", "gộp: khoảng tin cậy Wilson 95%, cận dưới (%)", 38, 0)
X("s1.and.pool.hi", "§1 Android", "gộp: khoảng tin cậy Wilson 95%, cận trên (%)", 55, 0)
X("s1.and.late.n", "§1 Android", "đơn gia hạn đến muộn hơn 45 ngày kể từ đơn gốc", 4)
X("s1.and.late.months", "§1 Android", "các lứa có đơn muộn (một đơn mỗi lứa)", "01,04,06,08")
X("s1.and.late.max_lag", "§1 Android", "đơn muộn nhất: số ngày sau đơn gốc", 126)
X("s1.and.w45.k", "§1 Android", "bỏ đơn muộn >45 ngày: trả lần hai", 55)
X("s1.and.w45.pct", "§1 Android", "bỏ đơn muộn >45 ngày: tỉ lệ gộp (%)", 43, 0)
X("s1.and.w45.m06.k", "§1 Android", "bỏ đơn muộn: lứa 06 trả lần hai", 4)
X("s1.and.w45.m06.n", "§1 Android", "bỏ đơn muộn: lứa 06 cỡ lứa", 13)
X("s1.and.w45.m06.pct", "§1 Android", "bỏ đơn muộn: lứa 06 tỉ lệ (%)", 31, 0)
X("s1.and.w45.m08.k", "§1 Android", "bỏ đơn muộn: lứa 08 trả lần hai", 4)
X("s1.and.w45.m08.n", "§1 Android", "bỏ đơn muộn: lứa 08 cỡ lứa", 16)
X("s1.and.w45.m08.pct", "§1 Android", "bỏ đơn muộn: lứa 08 tỉ lệ (%)", 25, 0)
X("s1.ord.and.n", "§1 theo đơn Android", "đơn gói tháng đến 16/08 (từ 01/2026)", 240)
X("s1.ord.and.k2045", "§1 theo đơn Android", "đơn được nối tiếp trong 20-45 ngày", 115)
X("s1.ord.and.pct2045", "§1 theo đơn Android", "20-45 ngày: tỉ lệ (%)", 48, 0)
X("s1.ord.and.kany", "§1 theo đơn Android", "đơn được nối tiếp muộn hơn (mọi khoảng cách)", 128)
X("s1.ord.and.pctany", "§1 theo đơn Android", "nối tiếp mọi khoảng cách: tỉ lệ (%)", 53, 0)
# §1 hạn chế
X("s1.cov.first_day", "§1 hạn chế", "ngày đầu có dữ liệu cấp người đăng ký của ASC", "2026-04-06")
X("s1.cov.nodata_before", "§1 hạn chế", "mọi ngày trước đó là no_data (sổ độ phủ)", True)
X("s1.weekly.new_after_2907", "§1 hạn chế", "gói tuần: đơn New (báo cáo sales) từ 30/07/2026", 0)

# §2 (phần ASC và Play): gia hạn gói năm
X("s2.ev.renew", "§2", "gói năm, Subscription Event: dòng Renew", 1)
X("s2.ev.rbr", "§2", "gói năm: dòng Renewal from Billing Retry", 1)
X("s2.ev.cancel", "§2", "gói năm: dòng Cancel", 0)
X("s2.ev.renew_date", "§2", "dòng Renew: Event Date", "2026-06-29")
X("s2.ev.renew_name", "§2", "dòng Renew: gói", "Artasy Yearly Subscription Special")
X("s2.ev.renew_orig", "§2", "dòng Renew: Original Start Date", "2025-06-26")
X("s2.ev.renew_cpp", "§2", "dòng Renew: Consecutive Paid Periods", 2)
X("s2.ev.renew_where", "§2", "dòng Renew: quốc gia và thiết bị", "US iPad")
X("s2.ev.rbr_date", "§2", "dòng Renewal from Billing Retry: Event Date", "2026-08-15")
X("s2.ev.rbr_name", "§2", "dòng Renewal from Billing Retry: gói", "Artasy Yearly Subscription")
X("s2.ev.rbr_orig", "§2", "dòng Renewal from Billing Retry: Original Start Date", "2025-07-29")
X("s2.ev.rbr_cpp", "§2", "dòng Renewal from Billing Retry: kỳ trả liên tiếp", 3)
X("s2.play.renew_n", "§2", "Play Sales: lần thu gia hạn gói năm (đơn có hậu tố ..N)", 1)
X("s2.play.renew_date", "§2", "Play Sales: ngày thu gia hạn gói năm", "2026-06-21")
X("s2.play.renew_sku", "§2", "Play Sales: SKU", "artasy_sub_trial_yearly")
X("s2.play.renew_where", "§2", "Play Sales: nước và tiền tệ", "US USD")
X("s2.play.renew_amt", "§2", "Play Sales: số tiền thu (Charged Amount)", 32.09, 2)

# §3 nguồn 1: dòng Cancel của Subscription Event
X("s3.rows", "§3 nguồn 1", "dòng Cancel", 504)
X("s3.qty", "§3 nguồn 1", "lượt Cancel (cộng cột Quantity)", 505)
X("s3.billing_issue_rows", "§3 nguồn 1", "dòng có lý do Billing issue", 3)
X("s3.neg_rows", "§3 nguồn 1", "dòng Days Before Canceling âm (bỏ ra)", 3)
X("s3.vol_qty", "§3 nguồn 1", "huỷ chủ động (lượt)", 499)
X("s3.vol_rows", "§3 nguồn 1", "huỷ chủ động (dòng)", 498)
X("s3.first_k", "§3 nguồn 1", "huỷ ở kỳ trả phí đầu (dòng)", 263)
X("s3.first_pct", "§3 nguồn 1", "huỷ ở kỳ trả phí đầu / 498 dòng (%)", 53, 0)
X("s3.pos.start", "§3 nguồn 1", "vị trí trong chu kỳ: 0-1 ngày sau lần trả (%)", 30.5, 1)
X("s3.pos.mid", "§3 nguồn 1", "vị trí trong chu kỳ: giữa chu kỳ (%)", 60.9, 1)
X("s3.pos.last", "§3 nguồn 1", "vị trí trong chu kỳ: 2 ngày cuối (%)", 8.6, 1)
X("s3.pos.start", "§3 nguồn 1", "vị trí: 0-1 ngày, KB ghi 'khoảng 31%' (dung sai 1)", 31, None, 1)
X("s3.pos.mid", "§3 nguồn 1", "vị trí: giữa chu kỳ, KB ghi 'khoảng 61%' (dung sai 1)", 61, None, 1)
X("s3.pos.last", "§3 nguồn 1", "vị trí: 2 ngày cuối, KB ghi 'khoảng 9%' (dung sai 1)", 9, None, 1)
X("s3.w.n", "§3 nguồn 1", "gói tuần: huỷ chủ động (lượt)", 155)
X("s3.w.first", "§3 nguồn 1", "gói tuần: huỷ ở kỳ đầu (lượt)", 61)
X("s3.w.first_start_pct", "§3 nguồn 1", "gói tuần: kỳ đầu, trong 0-1 ngày (%)", 69, 0)
X("s3.w.day0", "§3 nguồn 1", "gói tuần: kỳ đầu, huỷ ngay ngày trả (lượt)", 35)
X("s3.m.n", "§3 nguồn 1", "gói tháng: huỷ chủ động (lượt)", 344)
X("s3.m.first", "§3 nguồn 1", "gói tháng: huỷ ở kỳ đầu (lượt)", 202)
X("s3.m.first_start_pct", "§3 nguồn 1", "gói tháng: kỳ đầu, trong 0-1 ngày (%)", 28, 0)
X("s3.w.subscribe", "§3 trên 100 người", "gói tuần: lượt Subscribe 04-07/2026", 152)
X("s3.w.first_per100", "§3 trên 100 người", "gói tuần: huỷ trong tuần đầu / 100 người mới", 40, 0)
X("s3.w.day0_per100", "§3 trên 100 người", "gói tuần: huỷ ngay ngày trả / 100 người mới", 23, 0)
X("s3.m.subscribe", "§3 trên 100 người", "gói tháng: lượt Subscribe đến 02/09", 390)
X("s3.m.first_per100", "§3 trên 100 người", "gói tháng: huỷ trong tháng đầu / 100 người mới", 52, 0)
X("s3.m.day0_per100", "§3 trên 100 người", "gói tháng: huỷ ngay ngày trả / 100 người mới", 11.5, 1)

# §5: cột Cancellation Reason (cộng Quantity)
X("s5.canceled", "§5", "Cancellation Reason = Canceled (lượt)", 502)
X("s5.billing_issue", "§5", "Cancellation Reason = Billing issue (lượt)", 3)

# §6: Billing Retry, tổng lần mất, Grace Period
X("s6.a.paid", "§6", "đến 30/09: Billing Retry from Paid Subscription", 211)
X("s6.a.intro", "§6", "đến 30/09: Billing Retry from Introductory Offer", 1)
X("s6.a.entered", "§6", "đến 30/09: lần vào Billing Retry", 212)
X("s6.a.renewed", "§6", "đến 30/09: Renewal from Billing Retry", 160)
X("s6.a.lost", "§6", "đến 30/09: Canceled from Billing Retry", 51)
X("s6.a.cross", "§6", "đến 30/09: Crossgrade from Billing Retry (đổi gói)", 10)
X("s6.b.entered", "§6", "đến 03/10: lần vào Billing Retry", 216)
X("s6.b.renewed", "§6", "đến 03/10: Renewal from Billing Retry", 162)
X("s6.b.lost", "§6", "đến 03/10: Canceled from Billing Retry", 52)
X("s6.lost_total", "§6", "tổng lần mất người đăng ký, 06/04-03/10", 557)
X("s6.cancel_qty", "§6", "trong đó lượt Cancel", 505)
X("s6.active_share", "§6", "huỷ chủ động / tổng lần mất (%)", 91, 0)
X("s6.grace_nonzero", "§6", "ngày có Grace Period khác 0", 0)
X("s6.days", "§6", "số ngày báo cáo Subscription", 181)
X("s6.br_sum", "§6", "Billing Retry cộng dồn (người-ngày)", 5222)
X("s6.br_sep", "§6", "Billing Retry tháng 09/2026 (người-ngày)", 1000)

# §7: win-back và tái kích hoạt
X("s7.winback_sum", "§7", "ba cột Win-back cộng mọi ngày", 0)
X("s7.promo_sum", "§7", "ba cột Promotional Offer cộng mọi ngày", 0)
X("s7.react_total", "§7", "lượt Reactivate các loại, 06/04-03/10", 62)
X("s7.react.Reactivate", "§7", "Reactivate", 43)
X("s7.react.Crossgrade", "§7", "Reactivate with Crossgrade", 14)
X("s7.react.DowngradeIntro", "§7", "Reactivate with Downgrade to Introductory Offer", 3)
X("s7.react.Upgrade", "§7", "Reactivate with Upgrade", 1)
X("s7.react.Downgrade", "§7", "Reactivate with Downgrade", 1)
X("s7.days_n", "§7", "lượt có Days Canceled", 44)
X("s7.within30", "§7", "quay lại trong 30 ngày (lượt)", 30)
X("s7.within30_pct", "§7", "quay lại trong 30 ngày (%)", 68, 0)
X("s7.ci_lo", "§7", "khoảng tin cậy Wilson 95%, cận dưới (%)", 53, 0)
X("s7.ci_hi", "§7", "khoảng tin cậy Wilson 95%, cận trên (%)", 80, 0)

# §8: Developer Proceeds cộng dồn mỗi người trả đầu từ 08/05/2026 ở US (US + USD, bỏ hoàn tiền)
for _h, _w, _wn, _mo, _mn in ((30, 13.0, 55, 9.8, 169), (60, 17.2, 55, 13.3, 113),
                              (90, 19.8, 28, 16.4, 82), (120, 18.8, 11, 17.9, 44)):
    X(f"s8.w.{_h}.mean", "§8", f"gói tuần, {_h} ngày: tiền Apple trả bình quân (USD)", _w, 1)
    X(f"s8.w.{_h}.n", "§8", f"gói tuần, {_h} ngày: số người", _wn)
    X(f"s8.m.{_h}.mean", "§8", f"gói tháng, {_h} ngày: tiền Apple trả bình quân (USD)", _mo, 1)
    X(f"s8.m.{_h}.n", "§8", f"gói tháng, {_h} ngày: số người", _mn)
X("s8.w.90.charges", "§8", "gói tuần, 90 ngày: số lần trả bình quân", 4.46, 2)
X("s8.m.90.charges", "§8", "gói tháng, 90 ngày: số lần trả bình quân", 1.84, 2)
X("s8.w13.n", "§8", "gói tuần, lứa 13/04, 90 ngày: số người", 65)
X("s8.w13.mean", "§8", "gói tuần, lứa 13/04, 90 ngày: tiền bình quân (USD)", 19.8, 1)
X("s8.w13.charges", "§8", "gói tuần, lứa 13/04, 90 ngày: số lần trả", 4.95, 2)
X("s8.y.std.n", "§8", "gói năm (artasy_sub_yearly): người mua đầu, US", 195)
X("s8.y.std.at2800", "§8", "gói năm: số người ở mức proceeds 28,00", 188)
X("s8.y.offer.n", "§8", "gói năm yearly_offer: người mua đầu, US", 115)
X("s8.y.offer.at1960", "§8", "yearly_offer: số người ở mức proceeds 19,60", 111)
X("s8.y.offer.at2590", "§8", "yearly_offer: số người ở mức proceeds 25,90", 4)

# §9: cách đọc và bẫy dữ liệu
X("s9.play.gap_m_median", "§9", "Play gói tháng: trung vị khoảng cách hai đơn liền nhau (ngày)", 31)
X("s9.play.gap_w_median", "§9", "Play gói tuần: trung vị khoảng cách hai đơn liền nhau (ngày)", 7)
X("s9.play.no_base", "§9", "Play: chuỗi không có đơn gốc trong dữ liệu", 8)
X("s9.play.chains", "§9", "Play: tổng số chuỗi đơn", 319)
X("s9.intro_total", "§9", "người đang hưởng intro offer ngày 03/10 (cột Pay Up Front)", 199)
X("s9.intro_offer", "§9", "trong đó ở Artasy Yearly Subscription Offer", 196)


# ================================ HÀM DÙNG CHUNG ================================
def d_iso(s: str) -> date:
    return date.fromisoformat(s)                     # 'YYYY-MM-DD' (Event Date, Order Charged Date)


def d_us(s: str) -> date:
    m, dd, y = s.split("/")                          # 'MM/DD/YYYY' (Begin Date của báo cáo sales)
    return date(int(y), int(m), int(dd))


def as_int(s) -> int | None:
    try:
        return int(s)
    except (TypeError, ValueError):
        return None


def qty(r) -> int:
    return int(r.get("Quantity") or 1)               # lượt = cộng cột Quantity (trống = 1)


def wilson(k: int, n: int, z: float = 1.959964):
    """Khoảng tin cậy Wilson 95%; trả (tỉ lệ %, cận dưới %, cận trên %)."""
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * p, 100 * (centre - half), 100 * (centre + half)


GOT: dict = {}
NOTES: list[str] = []
MISSING: dict = {}


def put(key, val):
    GOT[key] = val


def read_dir(folder: Path, pattern: str) -> list[dict]:
    files = sorted(folder.glob(pattern))
    if not files:
        raise FileNotFoundError(f"không thấy {pattern} trong {folder.relative_to(ROOT).as_posix()}")
    out: list[dict] = []
    for f in files:
        with open(f, encoding="utf-8-sig", newline="") as fh:
            out.extend(csv.DictReader(fh))
    return out


@lru_cache(maxsize=None)
def asc_rows(kind: str) -> list[dict]:
    return read_dir(ASC / kind, f"{PRODUCT}_asc_{kind}_2026-*.csv")


@lru_cache(maxsize=None)
def play_rows() -> list[dict]:
    return read_dir(PLAY, "PlayGCS_Sales_*.csv")


def subscriber_rows() -> list[dict]:
    """Subscriber: mỗi dòng là một lần trả của một Subscriber ID; bỏ dòng Refund = Yes."""
    return [r for r in asc_rows("subscriber") if r["Refund"] != "Yes"]


_SUFFIX = re.compile(r"\.\.(\d+)$")


def order_base(o: str) -> str:
    return o.split("..")[0]


def order_suffix(o: str) -> int | None:
    m = _SUFFIX.search(o)                            # hậu tố ..N = đơn gia hạn; không hậu tố = đơn gốc
    return int(m.group(1)) if m else None


# ================================== PHẦN TÍNH ==================================
def sec_coverage():
    """Độ phủ và dấu vân tay của dữ liệu đầu vào (in ra, không phải số KB)."""
    info = []
    for kind, col in (("subscriber", "Event Date"), ("subscription_event", "Event Date"),
                      ("subscription", "report_date")):
        rows = asc_rows(kind)
        ds = [r[col] for r in rows]
        extra = f", {len(set(ds))} ngày" if kind == "subscription" else ""
        info.append(f"ASC {kind}: {len(rows):,} dòng, {col} {min(ds)}..{max(ds)}{extra}")
        if len(rows) != FINGERPRINT[kind]:
            NOTES.append(f"LƯU Ý: ASC {kind} hiện {len(rows)} dòng, lúc dựng 28/10/2026 là {FINGERPRINT[kind]}: dữ liệu đã đổi.")
    rows = asc_rows("sales")
    ds = [d_us(r["Begin Date"]) for r in rows]
    info.append(f"ASC sales: {len(rows):,} dòng, Begin Date {min(ds)}..{max(ds)}")
    if len(rows) != FINGERPRINT["sales"]:
        NOTES.append(f"LƯU Ý: ASC sales hiện {len(rows)} dòng, lúc dựng 28/10/2026 là {FINGERPRINT['sales']}: dữ liệu đã đổi.")
    rows = play_rows()
    ds = [r["Order Charged Date"] for r in rows]
    info.append(f"Play Sales: {len(rows):,} dòng, Order Charged Date {min(ds)}..{max(ds)}")
    if len(rows) != FINGERPRINT["play_sales"]:
        NOTES.append(f"LƯU Ý: Play Sales hiện {len(rows)} dòng, lúc dựng 28/10/2026 là {FINGERPRINT['play_sales']}: dữ liệu đã đổi.")
    return info


def sec1_coverage_ledger():
    """§1 hạn chế: sổ độ phủ ghi mọi ngày trước 06/04/2026 là no_data (Apple trả 404)."""
    led = json.loads((ASC / "_pull_coverage.json").read_text(encoding="utf-8"))["subscriber"]["days"]
    have = sorted(day for day, v in led.items() if v.get("status") != "no_data")
    put("s1.cov.first_day", have[0])
    put("s1.cov.nodata_before", all(v.get("status") == "no_data" for day, v in led.items() if day < have[0]))


def sec1_ios():
    """§1 iOS: lứa người mua lần đầu trả lần hai. Dữ liệu: ASC subscriber."""
    by = defaultdict(list)
    for r in subscriber_rows():
        by[r["Subscriber ID"]].append(r)

    def cohort(dur: str, days: int, start: date):
        # Lứa = Subscriber ID có lần trả đầu từ `start`, đúng gói `dur`, và đủ chín:
        # lần trả đầu cách ngày chốt ít nhất (thời hạn gói + 14 ngày).
        mature = CUTOFF - timedelta(days=days + 14)
        out = []
        for lst in by.values():
            lst = sorted(lst, key=lambda r: r["Event Date"])
            first = lst[0]
            fd = d_iso(first["Event Date"])
            if fd < start or fd > mature or first["Standard Subscription Duration"] != dur:
                continue
            later = [r for r in lst[1:] if d_iso(r["Event Date"]) > fd]
            same = any(r["Subscription Name"] == first["Subscription Name"] for r in later)
            out.append((fd, same, bool(later)))
        return out

    for tag, dur, days in (("m", "1 Month", 30), ("w", "7 Days", 7)):
        res = cohort(dur, days, COHORT_START)
        n, k, ka = len(res), sum(1 for x in res if x[1]), sum(1 for x in res if x[2])
        p, lo, hi = wilson(k, n)
        put(f"s1.ios.{tag}.n", n); put(f"s1.ios.{tag}.k", k); put(f"s1.ios.{tag}.pct", p)
        put(f"s1.ios.{tag}.lo", lo); put(f"s1.ios.{tag}.hi", hi)
        put(f"s1.ios.{tag}.any_k", ka); put(f"s1.ios.{tag}.any_pct", 100 * ka / n)
        if tag == "m":
            bym = defaultdict(lambda: [0, 0])
            for fd, same, _ in res:
                bym[fd.month][0] += 1
                bym[fd.month][1] += int(same)
            for mth, (nm, km) in bym.items():
                put(f"s1.ios.m{mth:02d}.n", nm); put(f"s1.ios.m{mth:02d}.k", km)
                put(f"s1.ios.m{mth:02d}.pct", 100 * km / nm)
        raw = cohort(dur, days, COHORT_START_RAW)    # biến thể lứa 13/04
        nr, kr = len(raw), sum(1 for x in raw if x[1])
        put(f"s1.ios.{tag}.r13.n", nr); put(f"s1.ios.{tag}.r13.k", kr); put(f"s1.ios.{tag}.r13.pct", 100 * kr / nr)


def sec1_ios_per_order():
    """§1 cách tính theo đơn: đơn gói tháng iOS có đơn nối tiếp của cùng người trong 20-45 ngày."""
    mon = [r for r in subscriber_rows() if r["Standard Subscription Duration"] == "1 Month"]
    dates = defaultdict(list)
    for r in mon:
        dates[r["Subscriber ID"]].append(d_iso(r["Event Date"]))
    res = defaultdict(lambda: [0, 0])
    for r in mon:
        dd = d_iso(r["Event Date"])
        if dd > IOS_ORDER_CUT:
            continue
        nxt = [x for x in dates[r["Subscriber ID"]] if 20 <= (x - dd).days <= 45]
        m = r["Event Date"][:7]
        res[m][0] += 1
        res[m][1] += 1 if nxt else 0
    tot = [0, 0]
    for m, (n, k) in sorted(res.items()):
        put(f"s1.ord.ios.m{m[5:]}.n", n); put(f"s1.ord.ios.m{m[5:]}.k", k)
        put(f"s1.ord.ios.m{m[5:]}.pct", 100 * k / n)
        if m >= "2026-05":
            tot[0] += n; tot[1] += k
    put("s1.ord.ios.pool.n", tot[0]); put("s1.ord.ios.pool.k", tot[1]); put("s1.ord.ios.pool.pct", 100 * tot[1] / tot[0])


def sec1_android():
    """§1 Android: lứa đơn gốc gói tháng trả lần hai (đơn cùng chuỗi có hậu tố ..0). Dữ liệu: Play Sales."""
    mo = [r for r in play_rows() if r["SKU ID"] == "artasy_sub_monthly"]
    chains = defaultdict(list)
    for r in mo:
        chains[order_base(r["Order Number"])].append(r)

    def cohort(window_days: int):
        bym = defaultdict(lambda: [0, 0])
        lags = []                                    # chuỗi có đơn ..0 nhưng muộn hơn cửa sổ: số ngày
        for lst in chains.values():
            first = [r for r in lst if order_suffix(r["Order Number"]) is None and r["Financial Status"] == "Charged"]
            if not first:
                continue
            fr = min(first, key=lambda r: r["Order Charged Date"])
            fd = d_iso(fr["Order Charged Date"])
            if fd < ANDROID_FIRST or fd > ANDROID_LAST:
                continue
            ren = [(d_iso(r["Order Charged Date"]) - fd).days for r in lst
                   if order_suffix(r["Order Number"]) == 0 and r["Financial Status"] == "Charged"]
            m = fr["Order Charged Date"][5:7]
            bym[m][0] += 1
            bym[m][1] += 1 if any(x <= window_days for x in ren) else 0
            if ren and not any(x <= window_days for x in ren):
                lags.append((m, min(ren)))
        return bym, lags

    bym, _ = cohort(10 ** 6)                         # mọi đơn ..0, không giới hạn ngày: số của bảng KB
    tn = tk = 0
    for m in sorted(bym):
        n, k = bym[m]
        put(f"s1.and.m{m}.n", n); put(f"s1.and.m{m}.k", k); put(f"s1.and.m{m}.pct", 100 * k / n)
        tn += n; tk += k
    p, lo, hi = wilson(tk, tn)
    put("s1.and.pool.n", tn); put("s1.and.pool.k", tk); put("s1.and.pool.pct", p)
    put("s1.and.pool.lo", lo); put("s1.and.pool.hi", hi)

    b45, late = cohort(45)                           # bỏ đơn gia hạn đến muộn hơn 45 ngày
    k45 = sum(v[1] for v in b45.values())
    put("s1.and.w45.k", k45); put("s1.and.w45.pct", 100 * k45 / tn)
    for m in ("06", "08"):
        put(f"s1.and.w45.m{m}.k", b45[m][1]); put(f"s1.and.w45.m{m}.n", b45[m][0])
        put(f"s1.and.w45.m{m}.pct", 100 * b45[m][1] / b45[m][0])
    put("s1.and.late.n", len(late))
    put("s1.and.late.months", ",".join(sorted(m for m, _ in late)))
    if late:
        put("s1.and.late.max_lag", max(x for _, x in late))

    # Cách tính theo đơn: mỗi đơn Charged (01/01-16/08) có đơn muộn hơn trong chuỗi, cách lo..hi ngày
    chain_orders = defaultdict(list)
    for r in mo:
        if r["Financial Status"] == "Charged":
            s = order_suffix(r["Order Number"])
            chain_orders[order_base(r["Order Number"])].append((-1 if s is None else s, d_iso(r["Order Charged Date"])))

    def per_order(lo_d: int, hi_d: int):
        n = k = 0
        for lst in chain_orders.values():
            for s, dd in lst:
                if dd > ANDROID_ORDER_CUT or dd < ANDROID_FIRST:
                    continue
                n += 1
                k += 1 if any(s2 > s and lo_d <= (x - dd).days <= hi_d for s2, x in lst) else 0
        return n, k

    n, k = per_order(20, 45)
    put("s1.ord.and.n", n); put("s1.ord.and.k2045", k); put("s1.ord.and.pct2045", 100 * k / n)
    n, k = per_order(0, 999)
    put("s1.ord.and.kany", k); put("s1.ord.and.pctany", 100 * k / n)


def sec1_weekly_sales():
    """§1 hạn chế: gói tuần không còn người mua mới từ cuối 07/2026 (báo cáo sales, Subscription = New)."""
    new = [r for r in asc_rows("sales")
           if r["Product Type Identifier"] == "IAY" and r["SKU"] == "artasy_sub_weekly" and r["Subscription"] == "New"]
    put("s1.weekly.new_after_2907", sum(int(r["Units"]) for r in new if d_us(r["Begin Date"]) >= date(2026, 7, 30)))
    NOTES.append("Gói tuần, báo cáo sales: ngày New cuối cùng = " + max(d_us(r["Begin Date"]) for r in new).isoformat())


def sec2_yearly_asc_play():
    """§2: gói năm trong Subscription Event (Renew / Renewal from Billing Retry / Cancel) và Play Sales."""
    y = [r for r in asc_rows("subscription_event") if r["Standard Subscription Duration"] == "1 Year"]
    c = Counter(r["Event"] for r in y)
    put("s2.ev.renew", c["Renew"]); put("s2.ev.rbr", c["Renewal from Billing Retry"]); put("s2.ev.cancel", c["Cancel"])
    for key, ev_name in (("renew", "Renew"), ("rbr", "Renewal from Billing Retry")):
        rows = [r for r in y if r["Event"] == ev_name]
        if len(rows) == 1:
            r = rows[0]
            put(f"s2.ev.{key}_date", r["Event Date"]); put(f"s2.ev.{key}_name", r["Subscription Name"])
            put(f"s2.ev.{key}_orig", r["Original Start Date"]); put(f"s2.ev.{key}_cpp", int(r["Consecutive Paid Periods"]))
            if key == "renew":
                put("s2.ev.renew_where", f"{r['Country']} {r['Device']}")
    yp = [r for r in play_rows() if r["SKU ID"] in ("artasy_sub_yearly", "artasy_sub_trial_yearly", "artasy_sub_yearly_offer")]
    ren = [r for r in yp if ".." in r["Order Number"]]   # hậu tố ..N = đơn gia hạn
    put("s2.play.renew_n", len(ren))
    if len(ren) == 1:
        r = ren[0]
        put("s2.play.renew_date", r["Order Charged Date"]); put("s2.play.renew_sku", r["SKU ID"])
        put("s2.play.renew_where", f"{r['Country of Buyer']} {r['Currency of Sale']}")
        put("s2.play.renew_amt", float(r["Charged Amount"]))


def cycle_position(r, dbc: int):
    """Vị trí lần huỷ trong chu kỳ: ngày kể từ lần trả gần nhất = Days Before Canceling - (số kỳ đã qua x độ dài chu kỳ).
    Days Before Canceling đếm từ Original Start Date; Event Date của dòng Cancel là ngày kỳ trả phí kết thúc."""
    cpp = int(r["Consecutive Paid Periods"] or 1)
    plen = 7 if r["Standard Subscription Duration"] == "7 Days" else 30
    return dbc - (cpp - 1) * plen, plen


def bucket(pos: int, plen: int) -> str:
    if pos <= 1:
        return "start"                               # 0-1 ngày sau lần trả
    if pos >= plen - 1:
        return "last"                                # 2 ngày cuối chu kỳ
    return "mid"


def sec3_cancel_and_5_reason():
    """§3 nguồn 1 (dòng Cancel) + chiều ngược của §1 + §5 (cột Cancellation Reason). Dữ liệu: Subscription Event."""
    ev = asc_rows("subscription_event")
    cancel = [r for r in ev if r["Event"] == "Cancel"]
    put("s3.rows", len(cancel)); put("s3.qty", sum(qty(r) for r in cancel))
    put("s3.billing_issue_rows", sum(1 for r in cancel if r["Cancellation Reason"] == "Billing issue"))
    put("s5.canceled", sum(qty(r) for r in cancel if r["Cancellation Reason"] == "Canceled"))
    put("s5.billing_issue", sum(qty(r) for r in cancel if r["Cancellation Reason"] == "Billing issue"))

    # (dòng, Days Before Canceling) của các lần tắt chủ động (lý do Canceled)
    canceled = [(r, as_int(r["Days Before Canceling"])) for r in cancel if r["Cancellation Reason"] == "Canceled"]
    blank = [r for r, db in canceled if db is None]
    if blank:
        NOTES.append(f"LƯU Ý: {len(blank)} dòng Canceled thiếu Days Before Canceling (bị bỏ khỏi n huỷ chủ động).")
    v = [(r, db) for r, db in canceled if db is not None and db >= 0]       # bỏ dòng có số ngày âm
    put("s3.neg_rows", sum(1 for _, db in canceled if db is not None and db < 0))
    put("s3.vol_rows", len(v)); put("s3.vol_qty", sum(qty(r) for r, _ in v))
    first_rows = [r for r, _ in v if r["Consecutive Paid Periods"] == "1"]  # kỳ trả phí đầu tiên
    put("s3.first_k", len(first_rows)); put("s3.first_pct", 100 * len(first_rows) / len(v))

    tot = sum(qty(r) for r, _ in v)
    cnt = Counter()                                  # tỉ trọng theo vị trí trong chu kỳ, trọng số = Quantity
    for r, db in v:
        cnt[bucket(*cycle_position(r, db))] += qty(r)
    for b in ("start", "mid", "last"):
        put(f"s3.pos.{b}", 100 * cnt[b] / tot)

    for tag, dur in (("w", "7 Days"), ("m", "1 Month")):
        sel = [(r, db) for r, db in v if r["Standard Subscription Duration"] == dur]
        fst = [(r, db) for r, db in sel if r["Consecutive Paid Periods"] == "1"]
        put(f"s3.{tag}.n", sum(qty(r) for r, _ in sel)); put(f"s3.{tag}.first", sum(qty(r) for r, _ in fst))
        start = sum(qty(r) for r, db in fst if bucket(*cycle_position(r, db)) == "start")
        put(f"s3.{tag}.first_start_pct", 100 * start / sum(qty(r) for r, _ in fst))
        # "ngay ngày trả" = Days Before Canceling = 0 ở kỳ đầu, đếm theo dòng như đoạn tính gốc
        day0 = sum(1 for _, db in fst if db == 0)
        day0_q = sum(qty(r) for r, db in fst if db == 0)
        if day0 != day0_q:
            NOTES.append(f"LƯU Ý: gói {'tuần' if tag == 'w' else 'tháng'}, huỷ ngay ngày trả: {day0} dòng, {day0_q} lượt (KB dùng số dòng).")
        put(f"s3.{tag}.day0", day0)

    sub = [r for r in ev if r["Event"] == "Subscribe"]
    w_sub = sum(qty(r) for r in sub if r["Subscription Name"] == "Artasy Weekly Subscription"
                and "2026-04" <= r["Event Date"][:7] <= "2026-07")
    m_sub = sum(qty(r) for r in sub if r["Subscription Name"] == "Artasy Monthly Subcription"
                and r["Event Date"] <= "2026-09-02")
    put("s3.w.subscribe", w_sub); put("s3.m.subscribe", m_sub)
    put("s3.w.first_per100", 100 * GOT["s3.w.first"] / w_sub)
    put("s3.w.day0_per100", 100 * GOT["s3.w.day0"] / w_sub)
    put("s3.m.first_per100", 100 * GOT["s3.m.first"] / m_sub)
    put("s3.m.day0_per100", 100 * GOT["s3.m.day0"] / m_sub)
    # §1 kiểm chiều ngược: huỷ ở kỳ đầu của gói tháng / Subscribe gói tháng đến 02/09
    put("s1.rev.cancel_first_m", GOT["s3.m.first"]); put("s1.rev.subscribe_m", m_sub)
    put("s1.rev.pct", 100 * GOT["s3.m.first"] / m_sub)


def sec6_billing_retry():
    """§6: Billing Retry, tổng lần mất, Grace Period. Dữ liệu: Subscription Event và Subscription."""
    ev = asc_rows("subscription_event")
    for tag, end in (("a", BILLING_END_A), ("b", BILLING_END_B)):
        c = Counter()
        for r in ev:
            if r["Event Date"] <= end.isoformat() and "Billing Retry" in r["Event"]:
                c[r["Event"]] += qty(r)
        put(f"s6.{tag}.paid", c["Billing Retry from Paid Subscription"])
        put(f"s6.{tag}.intro", c["Billing Retry from Introductory Offer"])
        put(f"s6.{tag}.entered", c["Billing Retry from Paid Subscription"] + c["Billing Retry from Introductory Offer"])
        put(f"s6.{tag}.renewed", c["Renewal from Billing Retry"])
        put(f"s6.{tag}.lost", c["Canceled from Billing Retry"])
        put(f"s6.{tag}.cross", c["Crossgrade from Billing Retry"])
    end = BILLING_END_B.isoformat()
    cancel_q = sum(qty(r) for r in ev if r["Event"] == "Cancel" and r["Event Date"] <= end)
    lost_q = sum(qty(r) for r in ev if r["Event"] == "Canceled from Billing Retry" and r["Event Date"] <= end)
    put("s6.cancel_qty", cancel_q); put("s6.lost_total", cancel_q + lost_q)
    put("s6.active_share", 100 * cancel_q / (cancel_q + lost_q))
    billing_issue_q = sum(qty(r) for r in ev if r["Event"] == "Cancel" and r["Event Date"] <= end
                          and r["Cancellation Reason"] == "Billing issue")
    NOTES.append(f"Ghi chú §6: 91% = {cancel_q}/{cancel_q + lost_q}, gồm {billing_issue_q} lượt Cancel lý do Billing issue; "
                 f"chỉ tính lý do Canceled thì {cancel_q - billing_issue_q}/{cancel_q + lost_q} = "
                 f"{100 * (cancel_q - billing_issue_q) / (cancel_q + lost_q):.1f}%.")

    sub = asc_rows("subscription")
    put("s6.days", len({r["report_date"] for r in sub}))
    put("s6.grace_nonzero", sum(1 for r in sub if (as_int(r.get("Grace Period")) or 0) != 0))
    put("s6.br_sum", sum(as_int(r.get("Billing Retry")) or 0 for r in sub))
    put("s6.br_sep", sum(as_int(r.get("Billing Retry")) or 0 for r in sub if r["report_date"][:7] == "2026-09"))


def sec7_winback_reactivate():
    """§7: cột Win-back / Promotional bằng 0; lượt Reactivate và độ trễ quay lại. Dữ liệu: Subscription, Subscription Event."""
    sub = asc_rows("subscription")
    winback = ("Free Trial Win-back Offers", "Pay Up Front Win-back Offers", "Pay As You Go Win-back Offers")
    promo = ("Free Trial Promotional Offer Subscriptions", "Pay Up Front Promotional Offer Subscriptions",
             "Pay As You Go Promotional Offer Subscriptions")
    put("s7.winback_sum", sum(as_int(r.get(c)) or 0 for r in sub for c in winback))
    put("s7.promo_sum", sum(as_int(r.get(c)) or 0 for r in sub for c in promo))
    re_ = [r for r in asc_rows("subscription_event") if r["Event"].startswith("Reactivate")]
    put("s7.react_total", sum(qty(r) for r in re_))
    by_type = Counter()
    for r in re_:
        by_type[r["Event"]] += qty(r)
    put("s7.react.Reactivate", by_type["Reactivate"]); put("s7.react.Crossgrade", by_type["Reactivate with Crossgrade"])
    put("s7.react.DowngradeIntro", by_type["Reactivate with Downgrade to Introductory Offer"])
    put("s7.react.Upgrade", by_type["Reactivate with Upgrade"]); put("s7.react.Downgrade", by_type["Reactivate with Downgrade"])
    lag = [(int(r["Days Canceled"]), qty(r)) for r in re_ if r["Days Canceled"] not in ("", None)]
    n = sum(c for _, c in lag)
    k = sum(c for dd, c in lag if dd <= 30)
    p, lo, hi = wilson(k, n)
    put("s7.days_n", n); put("s7.within30", k); put("s7.within30_pct", p); put("s7.ci_lo", lo); put("s7.ci_hi", hi)


def sec8_proceeds():
    """§8: Developer Proceeds cộng dồn mỗi người trả đầu từ 08/05/2026 ở US. Dữ liệu: ASC subscriber."""
    rows = subscriber_rows()
    first: dict = {}
    for r in sorted(rows, key=lambda r: r["Event Date"]):
        first.setdefault(r["Subscriber ID"], r)      # lần trả đầu của mỗi Subscriber ID (mọi quốc gia)
    by = defaultdict(list)
    for r in rows:
        by[r["Subscriber ID"]].append(r)

    def proceeds(r) -> float:
        return float(r["Developer Proceeds"] or 0)

    def cum(dur: str, start: date, horizon: int, strict_us: bool = True):
        # strict_us=True (lứa chuẩn): lần trả đầu ở US và USD, chỉ cộng dòng US.
        # strict_us=False (biến thể lứa 13/04): lần trả đầu ở US, cộng mọi dòng của người đó.
        vals, charges = [], []
        for sid, fr in first.items():
            fd = d_iso(fr["Event Date"])
            if fd < start or fd > CUTOFF - timedelta(days=horizon):
                continue
            if fr["Country"] != "US" or fr["Standard Subscription Duration"] != dur:
                continue
            if strict_us and fr["Customer Currency"] != "USD":
                continue
            lim = fd + timedelta(days=horizon)
            w = [r for r in by[sid] if d_iso(r["Event Date"]) <= lim and (not strict_us or r["Country"] == "US")]
            vals.append(sum(proceeds(r) for r in w)); charges.append(len(w))
        if not vals:                                 # lứa rỗng: báo THIẾU thay vì dừng cả script
            return 0, None, None
        return len(vals), statistics.mean(vals), statistics.mean(charges)

    for tag, dur in (("w", "7 Days"), ("m", "1 Month")):
        for h in (30, 60, 90, 120):
            n, mean_p, mean_c = cum(dur, COHORT_START, h)
            put(f"s8.{tag}.{h}.n", n); put(f"s8.{tag}.{h}.mean", mean_p)
            if h == 90:
                put(f"s8.{tag}.90.charges", mean_c)
    n, mean_p, mean_c = cum("7 Days", COHORT_START_RAW, 90, strict_us=False)
    put("s8.w13.n", n); put("s8.w13.mean", mean_p); put("s8.w13.charges", mean_c)

    # Gói năm chỉ có lần trả đầu: proceeds của lần trả đầu (US, USD, từ 08/05)
    def first_payers(pred):
        return [proceeds(fr) for fr in first.values()
                if fr["Country"] == "US" and fr["Customer Currency"] == "USD" and d_iso(fr["Event Date"]) >= COHORT_START and pred(fr)]

    std = Counter(round(v, 2) for v in first_payers(
        lambda r: "Offer" not in r["Subscription Name"] and r["Standard Subscription Duration"] == "1 Year"))
    off = Counter(round(v, 2) for v in first_payers(lambda r: "Offer" in r["Subscription Name"]))
    put("s8.y.std.n", sum(std.values())); put("s8.y.std.at2800", std[28.0])
    put("s8.y.offer.n", sum(off.values())); put("s8.y.offer.at1960", off[19.6]); put("s8.y.offer.at2590", off[25.9])


def sec9_play_chains_and_intro():
    """§9: chuỗi đơn Play (hậu tố ..N) và người đang hưởng intro offer (ASC subscription ngày 03/10)."""
    # Chuỗi = (đơn gốc, SKU) chỉ gồm đơn Charged; hậu tố -1 = đơn gốc, 0, 1, 2... = các lần gia hạn
    ch = defaultdict(list)
    for r in play_rows():
        if r["Financial Status"] == "Charged":
            s = order_suffix(r["Order Number"])
            ch[(order_base(r["Order Number"]), r["SKU ID"])].append((-1 if s is None else s, d_iso(r["Order Charged Date"])))
    gaps = defaultdict(list)                         # khoảng cách (ngày) giữa hai đơn liền nhau của chuỗi, theo SKU
    for (_, sku), lst in ch.items():
        lst.sort()
        for (s1, d1), (s2, d2) in zip(lst, lst[1:]):
            if s2 == s1 + 1:
                gaps[sku].append((d2 - d1).days)
    for sku, tag in (("artasy_sub_monthly", "m"), ("artasy_sub_weekly", "w")):
        g = sorted(gaps[sku])
        put(f"s9.play.gap_{tag}_median", g[len(g) // 2])   # trung vị lấy phần tử giữa (số chẵn: phần tử giữa trên), như đoạn tính gốc
    put("s9.play.no_base", sum(1 for lst in ch.values() if min(s for s, _ in lst) >= 0))   # chuỗi không có đơn gốc
    put("s9.play.chains", len(ch))

    intro = Counter()
    col = "Active Pay Up Front Introductory Offer Subscriptions"
    for r in asc_rows("subscription"):
        if r["report_date"] == "2026-10-03":
            v = as_int(r.get(col)) or 0
            if v:
                intro[r["Subscription Name"]] += v
    put("s9.intro_total", sum(intro.values())); put("s9.intro_offer", intro["Artasy Yearly Subscription Offer"])


# ================================ BÁO CÁO TỰ KIỂM ================================
def is_match(got, kb, dec, tol=None):
    if got is None:
        return False
    if tol is not None:
        return abs(got - kb) <= tol + 1e-9
    if dec is None:
        return got == kb
    return abs(got - kb) <= 0.5 * 10 ** (-dec) + 1e-9


def fmt(v, dec=None, kb=False) -> str:
    """Số tính lại in thêm một chữ số thập phân so với KB; số KB in đúng số chữ số KB đã làm tròn."""
    if v is None:
        return "-"
    if isinstance(v, bool):
        return "đúng" if v else "sai"
    if isinstance(v, float):
        return f"{v:.{dec if (kb and dec is not None) else ((dec + 1) if dec is not None else 2)}f}"
    return str(v)


def report() -> int:
    table = []
    bad: list[tuple] = []
    for key, loc, label, kb, dec, tol in EXPECT:
        got = GOT.get(key)
        ok = is_match(got, kb, dec, tol)
        status = "khớp" if ok else ("THIẾU" if got is None else "LỆCH")
        if not ok:
            bad.append((loc, label, got, kb, dec, status))
        table.append((loc, label, fmt(got, dec), fmt(kb, dec, kb=True), status))
    w = [max(len(row[i]) for row in table) for i in range(2)]
    w += [max(len(row[i]) for row in table if len(row[i]) <= 20) for i in (2, 3)]    # chuỗi dài (tên gói) cho tràn cột
    head = "mục KB | chỉ số | giá trị tính lại | giá trị KB | khớp?   (số thập phân dùng dấu chấm)"
    line = "=" * max(len(head), sum(w) + 12)
    print("\n" + line + "\nTỰ KIỂM: " + head + "\n" + line)
    for loc, label, got_s, kb_s, status in table:
        print(f"{loc:<{w[0]}} | {label:<{w[1]}} | {got_s:>{w[2]}} | {kb_s:>{w[3]}} | {status}")
    n = len(EXPECT)
    print("-" * len(line))
    print(f"Tổng {n} chỉ số: khớp {n - len(bad)}, lệch/thiếu {len(bad)}.")
    if MISSING:
        print("\nPhần không chạy được (thiếu dữ liệu đầu vào):")
        for name, why in MISSING.items():
            print(f"  - {name}: {why}")
    if bad:
        print("\nSỐ LỆCH (nguyên văn tính lại / KB):")
        for loc, label, got, kb, dec, status in bad:
            print(f"  [{status}] {loc} | {label}: tính lại {fmt(got, dec)} / KB {fmt(kb, dec, kb=True)}")
    return 1 if bad else 0


STEPS = (
    ("độ phủ ASC: sổ no_data", sec1_coverage_ledger),
    ("§1 iOS lứa người mua lần đầu", sec1_ios),
    ("§1 iOS theo đơn", sec1_ios_per_order),
    ("§1 Android lứa + theo đơn", sec1_android),
    ("§1 hạn chế: gói tuần hết người mua mới", sec1_weekly_sales),
    ("§2 gói năm (ASC Subscription Event, Play Sales)", sec2_yearly_asc_play),
    ("§3 nguồn 1 + §5 lý do huỷ + §1 chiều ngược", sec3_cancel_and_5_reason),
    ("§6 Billing Retry, Grace Period", sec6_billing_retry),
    ("§7 Win-back, Reactivate", sec7_winback_reactivate),
    ("§8 Developer Proceeds", sec8_proceeds),
    ("§9 chuỗi đơn Play, intro offer", sec9_play_chains_and_intro),
)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(f"Sản phẩm {PRODUCT} | ngày chốt lứa {CUTOFF:%d/%m/%Y} | lứa sạch từ {COHORT_START:%d/%m/%Y} | "
          f"Billing Retry đến {BILLING_END_A:%d/%m} và {BILLING_END_B:%d/%m}")
    try:
        for line in sec_coverage():
            print("  " + line)
    except FileNotFoundError as e:
        MISSING["độ phủ dữ liệu"] = str(e)
    for name, fn in STEPS:
        try:
            fn()
        except FileNotFoundError as e:
            MISSING[name] = str(e)
    if NOTES:
        print("\nGhi chú khi tính lại:")
        for s in NOTES:
            print("  - " + s)
    return report()                                  # bảng tự kiểm in cuối cùng


if __name__ == "__main__":
    sys.exit(main())
