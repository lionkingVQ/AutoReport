#!/usr/bin/env python3
"""Tầng SỐ của tab Paid Ads trong báo cáo tuần — 1 sản phẩm x 1 store x 1 thị trường.

CẤU TRÚC KHOÁ CỨNG (nội dung tuần nằm ở week-notes, không sửa file này để phục vụ 1 tuần):
  - MỖI KÊNH GIỮ ĐƠN VỊ TIỀN GỐC. Không quy đổi tỷ giá trong bảng số, không có ô tổng
    chi gộp, KHÔNG so kênh này với kênh khác. Tỷ giá chỉ dùng cho card + chart tỷ trọng.
  - KHÔNG đối chiếu sổ nội bộ trong phần phân tích: báo cáo này để tối ưu từng kênh,
    không phải để kiểm tra số hai nguồn có khớp nhau.
  - CHỈ tính chiến dịch mục tiêu lượt cài. Chiến dịch engagement / traffic / chuyển đổi
    web (branding) bị loại; danh sách bị loại của tuần khai ở week-notes.excluded_campaigns.
  - "Ngày hiệu lực" (edays): ngày có chi >= 20% mức chi trung vị của kỳ. Kỳ có ngày mất
    dữ liệu hoặc gián đoạn thanh toán thì so tổng 7 ngày sẽ âm giả.
  - Store suy từ quy ước đặt tên chiến dịch chỉ khi bản xuất không có trường store, và
    khi suy thì PHẢI đánh dấu là suy diễn (plat_note), không im lặng.

Chạy:
    python scripts/ua_weekly/build_paid.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import registry  # noqa: E402
from common import PAID_DIR as PAID
from common import (REPORT_DIR, main_product, market_list, market_of,
                    market_pool_meta, resolve_market_pool, markets as core_markets, num,
                    pick_daily, product_codes, trend_days, utf8_stdout)
import manifest
from notes import load as load_notes
from period import TREND_WEEKS, Period
from period import iso_week as iso
from period import week_start as wk_start

utf8_stdout()

PERIODS = ("cur", "pop", "yoy")
SRC_FILES = {}   # kênh -> tên file đã dùng (ghi vào payload để truy được nguồn)
SRC_WARN = []    # cảnh báo độ phủ, in ra và đưa vào payload
# Kỳ hiện hành — build() gán một lần rồi các hàm nạp dữ liệu dùng lại.
CUR = POP = YOY = (None, None)
TREND_FROM = None
CHANNELS = ["Apple Search Ads", "Google Ads", "Meta", "TikTok Ads"]


# Gộp "Other" dùng CHUNG một hàm với các bộ dựng khác (`common.market_of`): bốn bản chép
# là cách chắc nhất để hai spine gộp theo hai luật khác nhau mà không ai thấy.
mkt_of = market_of


# Quy ước đặt tên campaign Google của team: có token store thì lấy token,
# không ghi token = Android (store chính). Đã đối chiếu: campaign ID không ghi token
# và thị trường ID không có chiến dịch App Store nào trong kỳ.
# API có trường app_store để chốt chắc chắn nhưng token OAuth Google Ads đang hết hạn
# (invalid_grant) → cần một lần cấp lại quyền mới lấy được.
def plat_google(n):
    t = plat_from_name(n)
    return (t, False) if t != "unknown" else ("Android", True)


def plat_from_name(n):
    n = f" {(n or '').lower()} "
    if re.search(r"[_\s](and|android|adr)[_\s]", n): return "Android"
    if re.search(r"[_\s](ios|iphone)[_\s]", n): return "iOS"
    return "unknown"


ROWS = []

# Sổ nguồn: mọi file được chọn đều đi qua `_pick`, nên chỉ cần ghi lại ở đó.
REC = None
PICKED = {}          # nhãn kênh -> đường dẫn file đã dùng
KIND_OF_CH = {"ASA": "asa", "Google Ads": "google_ads", "Meta": "meta",
              "Meta (lượt cài)": "meta", "TikTok Ads": "tiktok"}


def _kind(ch: str) -> str:
    for prefix, kind in KIND_OF_CH.items():
        if ch.startswith(prefix):
            return kind
    low = ch.lower()
    for token, kind in (("asa", "asa"), ("apple", "asa"), ("google", "google_ads"),
                        ("meta", "meta"), ("tiktok", "tiktok")):
        if token in low:
            return kind
    return "paid_khac"


def _paid_dir(code=None):
    """Thư mục paid ads của MỘT sản phẩm (mặc định: sản phẩm focus).

    Mỗi sản phẩm một cây dữ liệu riêng, nên đọc Google Ads cho cả danh mục phải đổi gốc
    theo từng mã — dùng chung một gốc là 11 sản phẩm cùng đọc thư mục của sản phẩm focus.
    """
    if not code:
        return PAID
    from product import raw_dir as _raw_dir
    return _raw_dir("UA", "Paid Ads", code=code)


def _pick(ch, pattern, code=None):
    """Chọn bản pull phủ được cửa sổ 8 tuần + kỳ cùng kỳ; ghi lại tên file đã dùng."""
    need_from = min(TREND_FROM, YOY[0])
    f, warn = pick_daily(str(_paid_dir(code) / pattern), need_from, CUR[1])
    if not f:
        return None
    SRC_FILES[ch] = Path(f).name
    PICKED[ch] = f
    if warn:
        SRC_WARN.append(f"{ch}: {warn}")
    return f


def _log_sources():
    """Đưa mọi file đã dùng vào sổ nguồn, kèm mốc ngày THẬT đọc được từ dữ liệu."""
    if REC is None:
        return
    span = {}
    for r in ROWS:
        ds = r["date"].isoformat()
        a = span.setdefault(r["ch"], [ds, ds, 0])
        a[0] = min(a[0], ds)
        a[1] = max(a[1], ds)
        a[2] += 1
    for ch, path in sorted(PICKED.items()):
        base = ch.split(" (")[0]
        lo, hi, n = span.get(ch, span.get(base, [None, None, 0]))
        REC.add(path, _kind(ch), rows=n, dmin=lo, dmax=hi)


def add(d, ch, cur, mkt, plat, spend=0.0, install=None, impr=0.0, click=None, prod=None):
    ROWS.append(dict(date=d, ch=ch, cur=cur, mkt=mkt, plat=plat, prod=prod or main_product(),
                     spend=spend, install=install, impr=impr, click=click))


# ── Apple Search Ads (USD, chỉ iOS) — mỗi nguồn CHỈ đọc file mới nhất để không cộng trùng ───────────────────────────────────────
ASA_UNMAPPED = {}


def load_asa():
    """Một tài khoản Apple Ads chạy quảng cáo cho NHIỀU app. Bản pull cấp tài khoản
    (không mang mã dự án trong tên) phủ cả nhà; bản pull một-sản-phẩm giữ làm bản rớt về.

    Gán chiến dịch về sản phẩm bằng MÃ APP (`asa_adam_id` trong config/projects.json),
    KHÔNG đoán theo tên campaign: đổi quy ước đặt tên một lần là gán sai hàng loạt mà
    không có gì báo. Chiến dịch có mã app chưa khai được ĐẾM RIÊNG và in ra, không
    lặng lẽ dồn vào sản phẩm đang xét.
    """
    f = _pick("Apple Search Ads", "Cleaned/asa_campaign_daily_usd_[0-9]*.csv")
    if not f:
        f = _pick("Apple Search Ads", f"Cleaned/asa_campaign_daily_usd_{main_product()}_*.csv")
    if not f:
        raise SystemExit("Thiếu bản pull Apple Search Ads theo ngày trong Raw Data/UA/Paid Ads/Cleaned/")
    by_adam = {}
    for code in product_codes():
        try:
            adam = registry.project(code).get("asa_adam_id")
        except Exception:
            adam = None
        if adam:
            by_adam[str(adam)] = code
    for r in csv.DictReader(open(f, encoding="utf-8-sig")):
        d = (r.get("date") or "")[:10]
        if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
        adam = str(r.get("adamId") or "").strip()
        prod = by_adam.get(adam)
        if adam and not prod:
            ASA_UNMAPPED[adam] = ASA_UNMAPPED.get(adam, 0) + 1
            continue
        if not adam:
            prod = main_product()   # bản pull cũ chưa có cột mã app
        add(date.fromisoformat(d), "Apple Search Ads", (r.get("currency") or "USD").strip(),
            mkt_of(r.get("market")), "iOS", num(r.get("spend")), num(r.get("installs")),
            num(r.get("impressions")), num(r.get("taps")), prod=prod)


# ── Google Ads (VND) — file campaign daily của API ────────────────────────
STORE_PLAT = {"GOOGLE_APP_STORE": "Android", "APPLE_APP_STORE": "iOS"}


def load_google():
    """Đọc bản pull Google Ads của MỌI sản phẩm (mỗi sản phẩm một cây dữ liệu riêng).

    Một tài khoản quảng cáo chạy cho nhiều app và một app xuất hiện ở nhiều tài khoản, nên
    bản kéo đã gán sẵn campaign → sản phẩm bằng `app_id`; ở đây chỉ cần đọc đúng thư mục của
    từng sản phẩm. Bản cũ chỉ đọc thư mục sản phẩm focus ⇒ báo cáo của cả danh mục thiếu hẳn
    chi tiêu Google Ads của 11 sản phẩm.
    """
    picked = []
    for code in product_codes():
        # MỘT sản phẩm chạy ads ở NHIỀU tài khoản (đo 25/08/2026: 6/12 sản phẩm có chi ở
        # hai tài khoản trở lên). `pick_daily` trả ĐÚNG MỘT file, nên chọn "bản pull tốt
        # nhất của sản phẩm" là lặng lẽ bỏ toàn bộ chi tiêu ở các tài khoản còn lại —
        # và khi hai file cùng cửa sổ ngày thì bỏ cái nào còn tuỳ thứ tự liệt kê thư mục.
        # Vì vậy: chọn bản pull tốt nhất của TỪNG TÀI KHOẢN, rồi đọc hết, chống đếm trùng
        # theo (ngày, mã campaign) — mã campaign là duy nhất trong cả cây tài khoản.
        bests = []
        for acct in _google_accounts(code):
            pat = f"Google Ads/google_ads_campaign_daily_{acct}_{code}_*.csv"
            best = _pick(f"Google Ads ({code}·{acct})", pat, code=code)
            if best:
                bests.append(best)
        if not bests:
            # Bản pull cũ không mang mã tài khoản trong tên → giữ đường đọc cũ.
            best = _pick(f"Google Ads ({code})", f"Google Ads/google_ads_campaign_daily_*_{code}_*.csv",
                         code=code)
            if best:
                bests = [best]
        if not bests:
            continue
        seen = set()
        for best in bests:
            picked.append((code, best))
            _read_google_file(best, code, seen)
    if not picked:
        raise SystemExit("Thiếu bản pull Google Ads theo chiến dịch/ngày")
    return ", ".join(f"{c}:{Path(f).name}" for c, f in picked)


def _google_accounts(code) -> list:
    """Mã tài khoản quảng cáo đọc được từ TÊN file của sản phẩm — tất định, không gọi API."""
    import glob as _g
    out = set()
    for path in _g.glob(str(_paid_dir(code) / f"Google Ads/google_ads_campaign_daily_*_{code}_*.csv")):
        m = re.search(r"google_ads_campaign_daily_(\d+)_", Path(path).name)
        if m:
            out.add(m.group(1))
    return sorted(out)


def _read_google_file(best, code, seen):
        for r in csv.DictReader(open(best, encoding="utf-8-sig")):
            d = (r.get("segments.date") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
            name = r.get("campaign.name") or ""
            key = (d, r.get("campaign.id") or name)
            if key in seen: continue
            seen.add(key)
            mkt = mkt_of((re.match(r"\s*([A-Za-z]{2})[_\-]", name) or [None, ""])[1])
            store = (r.get("app_store") or "").strip().upper()
            if store in STORE_PLAT:
                plat, guessed = STORE_PLAT[store], False
            else:
                plat, guessed = plat_google(name)
            row_i = len(ROWS)
            add(date.fromisoformat(d), "Google Ads", "VND", mkt, plat,
                num(r.get("metrics.costMicros")), num(r.get("metrics.conversions")),
                num(r.get("metrics.impressions")), num(r.get("metrics.clicks")), prod=code)
            if guessed:
                ROWS[row_i]["plat_guess"] = True


# ── Meta (VND) ────────────────────────────────────────────────────────────
# KHÔNG dùng Cleaned/paid_ads_all_cleaned.csv: lát facebook bị phồng ×2,035 cho mọi
# ngày từ 01/04/2026 (tuần 06–12/07: 19.750.723 so với 9.706.242 của bản API).
# Bản API tách làm hai file, ghép lại mới đủ chiều:
#   meta_engagement_daily : date × market × platform × campaign → spend/impr/click
#   meta_placement_daily  : date × campaign × platform         → install
# Tổng chi của hai file khớp tuyệt đối (9.706.242 = 9.706.242) nên chỉ cần chia
# lượt cài về từng thị trường theo tỷ trọng chi của chính khoá đó.
def load_meta():
    eng = defaultdict(lambda: defaultdict(lambda: {"spend": 0.0, "impr": 0.0, "click": 0.0}))
    for f in [x for x in [_pick("Meta", f"Meta/meta_engagement_daily_{main_product()}_*.csv")] if x]:
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            d = (r.get("date") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
            if (r.get("type") or "").strip() != "install": continue   # bỏ branding/traffic
            plat = (r.get("platform") or "").strip()
            plat = plat if plat in ("iOS", "Android") else "unknown"
            k = (d, r.get("campaign_name") or "", plat)
            c = eng[k][mkt_of(r.get("market") or r.get("country_code"))]
            c["spend"] += num(r.get("spend")); c["impr"] += num(r.get("impression"))
            c["click"] += num(r.get("click"))

    inst = defaultdict(float)
    for f in [x for x in [_pick("Meta (lượt cài)", f"Meta/meta_placement_daily_{main_product()}_*.csv")] if x]:
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            d = (r.get("date") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
            if (r.get("type") or "").strip() != "install": continue
            plat = (r.get("platform") or "").strip()
            plat = plat if plat in ("iOS", "Android") else "unknown"
            inst[(d, r.get("campaign_name") or "", plat)] += num(r.get("install"))

    for k, per_mkt in eng.items():
        d, _camp, plat = k
        tot = sum(v["spend"] for v in per_mkt.values())
        ins = inst.get(k, 0.0)
        n = len(per_mkt)
        for mkt, v in per_mkt.items():
            share = (v["spend"] / tot) if tot else (1.0 / n)
            add(date.fromisoformat(d), "Meta", "VND", mkt, plat,
                v["spend"], ins * share, v["impr"], v["click"])

    # tuần cùng kỳ 2025 nằm ngoài phạm vi hai file trên → bản pull riêng
    have = {r["date"] for r in ROWS if r["ch"] == "Meta"}
    if not any(YOY[0] <= x <= YOY[1] for x in have):
        f = PAID / f"fb_ads1_{main_product()}.csv"
        if not f.exists():
            f = PAID / "fb_ads1.csv"
        if f.exists():
            for r in csv.DictReader(open(f, encoding="utf-8-sig")):
                d = (r.get("date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
                dd = date.fromisoformat(d)
                if not (YOY[0] <= dd <= YOY[1]): continue
                plat = (r.get("platform") or "").strip()
                add(dd, "Meta", "VND", mkt_of(r.get("country_code")),
                    plat if plat in ("iOS", "Android") else "unknown",
                    num(r.get("Spend")), num(r.get("Conversion")) if (r.get("type") or "") == "install" else 0.0,
                    num(r.get("Impression")), num(r.get("Click")))


# ── TikTok (VND) ─────────────────────────────────────────────────────────
# Dùng tiktok_platform_daily: mỗi campaign chỉ thuộc MỘT thị trường (tiền tố tên)
# nên ghép thị trường × store là chính xác, không phải chia tỷ lệ.
# Lượt cài tuần này và tuần trước = 0 THẬT: hai campaign đang chạy đặt mục tiêu
# WEB_CONVERSIONS nên kênh không trả lượt cài app. Cột conversion (246 VND/lượt)
# và cột click (38,5% trên hiển thị, cao hơn cả reach) không đúng nghĩa tên gọi.
TIKTOK_PLAT = {"IPHONE": "iOS", "IPAD": "iOS", "ANDROID": "Android"}


def load_tiktok():
    for f in [x for x in [_pick("TikTok Ads", f"TikTok/tiktok_platform_daily_{main_product()}_*.csv")] if x]:
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            d = (r.get("date") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
            if (r.get("type") or "").strip() != "install": continue   # WEB_CONVERSIONS / TRAFFIC = branding
            name = r.get("campaign_name") or ""
            mkt = mkt_of((re.match(r"\s*([A-Za-z]{2})[_\-]", name) or [None, ""])[1])
            add(date.fromisoformat(d), "TikTok Ads", "VND", mkt,
                TIKTOK_PLAT.get((r.get("platform") or "").strip().upper(), "unknown"),
                num(r.get("spend")), num(r.get("conversion")), num(r.get("impression")), None)

    # tuần cùng kỳ 2025: bản pull riêng, ở kỳ đó campaign đặt mục tiêu install thật
    have = {r["date"] for r in ROWS if r["ch"] == "TikTok Ads"}
    if not any(YOY[0] <= x <= YOY[1] for x in have):
        # Bố cục đa sản phẩm gắn mã dự án vào tên file (paid_ads_<MÃ>_tiktok_cleaned.csv).
        # Giữ tên cũ làm bản rớt về để repo một-sản-phẩm vẫn chạy.
        f = PAID / f"Cleaned/paid_ads_{main_product()}_tiktok_cleaned.csv"
        if not f.exists():
            f = PAID / "Cleaned/paid_ads_tiktok_cleaned.csv"
        if not f.exists():
            raise SystemExit(
                "Thiếu bản pull TikTok cho tuần cùng kỳ: không thấy "
                f"{f.parent.name}/paid_ads_{main_product()}_tiktok_cleaned.csv"
            )
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            d = (r.get("date") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}", d): continue
            dd = date.fromisoformat(d)
            if not (YOY[0] <= dd <= YOY[1]): continue
            plat = (r.get("platform") or "").strip()
            add(dd, "TikTok Ads", "VND", mkt_of(r.get("country_code")),
                plat if plat in ("iOS", "Android") else "unknown",
                num(r.get("spend")), num(r.get("conversion")) if (r.get("type") or "") == "install" else 0.0,
                num(r.get("impression")), None)


def build(P, nt):
    resolve_market_pool(P)
    global CUR, POP, YOY, TREND_FROM
    CUR, POP, YOY = P.cur, P.pop, P.yoy
    TREND_FROM = P.trend_from
    MAIN = main_product()

    def per_of(d):
        return P.of(d)

    load_asa()
    gfile = load_google()
    load_meta()
    load_tiktok()
    print(f"dòng: {len(ROWS):,} | google từ {gfile}")

    # KHÔNG suy đoán store cho dòng thiếu: Google không xuất platform cho một số
    # campaign App. Suy từ "kênh nào đang chạy" là gán sai (đã thử: US bị gán iOS
    # trong khi campaign Google US là App campaign chạy song song hai store).
    # Những dòng đó nằm ở khối riêng "không tách được store" của chính thị trường.

    trend_from = P.trend_from
    agg = defaultdict(lambda: {"spend": 0.0, "install": 0.0, "impr": 0.0, "click": 0.0,
                               "has_install": False, "has_click": False})
    days = defaultdict(set)
    daily = defaultdict(lambda: defaultdict(float))   # (ch,mkt,plat,per) -> {ngày: chi}
    trend = defaultdict(lambda: {"spend": 0.0, "install": 0.0})
    currency = {}

    guessed_plat = {}
    for r in ROWS:
        currency[r["ch"]] = r["cur"]
        if r.get("plat_guess"):
            guessed_plat[(r["prod"], r["ch"], r["mkt"], r["plat"])] = True
        p = per_of(r["date"])
        if p:
            k = (r["prod"], r["ch"], r["mkt"], r["plat"], p)
            c = agg[k]
            c["spend"] += r["spend"]; c["impr"] += r["impr"]
            if r["click"] is not None:
                c["click"] += r["click"]; c["has_click"] = True
            if r["install"] is not None:
                c["install"] += r["install"]; c["has_install"] = True
            days[k].add(r["date"].isoformat())
            daily[k][r["date"].isoformat()] += r["spend"]
        if trend_from <= r["date"] <= CUR[1]:
            t = trend[(r["prod"], r["ch"], r["mkt"], r["plat"], iso(r["date"]))]
            t["spend"] += r["spend"]
            if r["install"] is not None: t["install"] += r["install"]

    # Ngày hiệu lực = ngày có chi đáng kể. Apple có ngày ghi nhận hụt (06/07, 22/06, 23/06:
    # cả tài khoản chỉ 0,51 USD so với ~180 USD ngày kề) — coi là 7 ngày rồi so tổng thì âm giả.
    def eff_days(k):
        vals = [v for v in daily[k].values() if v > 0]
        if not vals:
            return len(days.get(k, ()))
        vals_sorted = sorted(vals)
        med = vals_sorted[len(vals_sorted) // 2]
        return sum(1 for v in vals if v >= 0.2 * med)

    weeks = sorted({k[4] for k in trend})[-TREND_WEEKS:]
    channels = CHANNELS
    markets = market_list()

    paid = {}
    for prod in product_codes():
        for plat in ("iOS", "Android"):
            for mkt in markets:
                key = f"{prod}|{plat}|{mkt}"
                chs, unknown = [], []
                for ch in channels:
                    for pl, bucket in ((plat, chs), ("unknown", unknown)):
                        cells = {p: agg.get((prod, ch, mkt, pl, p)) for p in PERIODS}
                        if not any(cells.values()): continue
                        if not any((cells[p] or {}).get("spend") or (cells[p] or {}).get("install")
                                   for p in ("cur", "pop")): continue
                        row = {
                            "channel": ch, "currency": currency.get(ch, "?"),
                            "days": {p: len(days.get((prod, ch, mkt, pl, p), ())) for p in PERIODS},
                            "edays": {p: eff_days((prod, ch, mkt, pl, p)) for p in PERIODS},
                        }
                        if guessed_plat.get((prod, ch, mkt, pl)):
                            row["plat_note"] = ("Store suy từ quy ước đặt tên campaign (tên không ghi store = Android). "
                                                "Chốt chắc chắn được bằng trường app_store của API, đang chờ cấp lại quyền Google Ads.")
                        for p in PERIODS:
                            c = cells[p] or {"spend": 0, "install": 0, "impr": 0, "click": 0,
                                             "has_install": False, "has_click": False}
                            row[p] = {"spend": round(c["spend"], 1),
                                      "install": round(c["install"], 1) if c["has_install"] else None,
                                      "impr": round(c["impr"], 1),
                                      "click": round(c["click"], 1) if c["has_click"] else None}
                        if ch == "TikTok Ads":
                            row["note"] = ("Cột click của bản xuất kênh này không đúng nghĩa tên gọi "
                                           "(38,5% trên hiển thị, cao hơn cả reach) nên đã bỏ; CTR và CR để trống.")
                        bucket.append(row)
                if not chs and not unknown:
                    # Xem ghi chú cùng luật ở build_ov: thị trường ngoài core không có số
                    # thì không sinh khoá, tránh nhồi ô rỗng vào bộ chọn của trang.
                    if mkt in (set(core_markets()) | {"Other"}):
                        paid[key] = {"state": "nodata",
                                     "note": ("Không có kênh nào chạy ở thị trường / store này "
                                              "trong kỳ.")}
                    continue
                tr = []
                for w in weeks:
                    byc = {}
                    for ch in channels:
                        v = trend.get((prod, ch, mkt, plat, w))
                        if v and (v["spend"] or v["install"]):
                            byc[ch] = {"install": round(v["install"], 1), "spend": round(v["spend"], 1)}
                    tr.append({"w": w, "byChannel": byc})
                notes = []
                if unknown:
                    notes.append("Có kênh không xuất được store (xem khối riêng dưới bảng) — số đó thuộc thị trường này "
                                 "nhưng không tách được iOS / Android, và KHÔNG cộng vào các dòng trên.")
                paid[key] = {"state": "ok", "channels": chs, "unknown": unknown,
                             "trend": tr, "notes": notes}

    fx = nt.get("fx_usd_vnd") or {}
    out = {"_files": dict(SRC_FILES),
           "_warn": list(SRC_WARN),
           "_fx": {k: fx.get(k) for k in PERIODS},
           "_fx_weeks": fx.get("weeks") or {},
           "_excluded": nt.get("excluded_campaigns") or [],
           # Cùng danh sách thị trường với hai file lát kia — cổng kiểm so ba bản, lệch là đỏ.
           "_markets": market_pool_meta(),
           "_trend_days": trend_days(P),
           "_gaps": nt.get("data_gaps") or [],
           "slices": paid}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Tầng số của tab Paid Ads trong báo cáo tuần UA")
    ap.add_argument("--week", default=None, help="tuần ISO, vd 2026-W28")
    ap.add_argument("--out", default=None, help="thư mục ghi payload")
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    nt = load_notes(P.label)
    # Xoá sạch trạng thái tích luỹ cấp module TRƯỚC mỗi lượt dựng. Gọi `main()` lần thứ
    # hai trong cùng một tiến trình mà không xoá thì `ROWS` cộng dồn và ra số gấp đôi —
    # dựng lại phải cho kết quả y hệt, đó là điều kiện để mọi so sánh về sau có nghĩa.
    ROWS.clear()
    SRC_FILES.clear()
    SRC_WARN.clear()
    PICKED.clear()
    ASA_UNMAPPED.clear()
    global REC
    REC = manifest.Recorder("build_paid")
    res = build(P, nt)
    _log_sources()
    paid = res["slices"]
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    REC.write(OUT)
    # Xem chú thích cùng chỗ ở build_aso.py: sổ nguồn phải nằm TRONG file lát.
    # `_log_sources()` đã chạy ở trên nên `REC` đã có đủ file của chặng này.
    res[manifest.PROV_KEY] = REC.provenance()
    p = OUT / "paid_slices.json"
    p.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    ok = [k for k, v in paid.items() if v.get("state") == "ok"]
    print(f"Ghi {p} | {len(ok)}/{len(paid)} lát có số")
    for k in ok:
        v = paid[k]
        ch = ", ".join(f"{c['channel'].split()[0]}:{c['cur']['install'] if c['cur']['install'] is not None else '—'}"
                       for c in v["channels"])
        un = f" | không tách store: {len(v['unknown'])}" if v["unknown"] else ""
        print(f"  {k:16s} {ch}{un}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
