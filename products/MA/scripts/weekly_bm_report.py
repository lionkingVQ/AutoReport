#!/usr/bin/env python3
"""Tinh va ghi bao cao tuan Business Metrics cua Mazii (MA) vao sheet
"Mazii - Bao cao tuan 2026". Doc chi tiet cong thuc/layout trong memory
reference-ma-weekly-bm-report-format. Script nay MA-only (sheet id, danh
sach thi truong JP/VN/ID/TW gan cung vi day la mot bieu mau da lam tay,
khong generalize sang san pham khac).

Cach dung:
    python weekly_bm_report.py --current 2026-10-18:2026-10-24 \
        --pop 2026-10-11:2026-10-17 --mom 2026-09-20:2026-09-26 \
        --yoy 2025-10-19:2025-10-25 --tab "W3 Oct" --week-label "W3" \
        --target-week "Tuan 4 (18-24/10)" [--dry-run]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "products" / "MA" / "Raw Data" / "Business Metrics"
CREDENTIALS = ROOT / "config" / "sa-workspace.json"
SPREADSHEET_ID = "1FBRVZ9x9vZ8Mwb6ZagOTAWqlDc7rUTrUwj_WM_x7utI"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

ALL_MARKETS = ["CN", "DE", "FR", "HK", "ID", "JP", "KR", "Other", "TH", "TW", "US", "VN"]
MAIN_MARKETS = ["JP", "VN", "ID", "TW"]
PLATFORMS = ["iOS", "Adr", "Web"]

NUM_FIELDS = [
    "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn",
    "User tổng", "User Ads", "User Organic",
    "ME Ads Install", "ME Ads Non-Install", "Thuế",
]


def parse_date(s: str) -> dt.date:
    return dt.datetime.strptime(s, "%Y-%m-%d").date()


def parse_range(s: str) -> tuple[dt.date, dt.date]:
    a, b = s.split(":")
    return parse_date(a), parse_date(b)


def f(x):
    if x is None or x == "":
        return None
    try:
        return float(x)
    except ValueError:
        return None


def parse_vn_number(s: str):
    """Parse so dang hien thi cua sheet locale vi_VN: '217.999.183' (tien),
    '1,72%' (ty le), '-100,0%'. Dau '.' = thousands, dau ',' = decimal.
    Chuoi co '%' thi chia 100 de ra gia tri thuc."""
    if not isinstance(s, str):
        return None
    s = s.strip()
    if s in ("", "#DIV/0!", "—", "-"):
        return None
    is_pct = s.endswith("%")
    s = s.rstrip("%").strip()
    s = s.replace(".", "").replace(",", ".")
    try:
        v = float(s)
    except ValueError:
        return None
    return v / 100.0 if is_pct else v


def country_file(market: str, platform: str, year: int, month: int) -> Path:
    q = (month - 1) // 3 + 1
    quarter_path = RAW / str(year) / f"MA_busMetrics_{market}_{platform}_Q{q}_{year}.csv"
    if quarter_path.exists():
        return quarter_path
    legacy_path = RAW / str(year) / f"MA_busMetrics_{market}_{platform}_{year}.csv"
    if legacy_path.exists():
        return legacy_path
    return quarter_path


def load_rows(market: str, platform: str, start: dt.date, end: dt.date) -> list[dict]:
    path = country_file(market, platform, start.year, start.month)
    if not path.exists():
        return []
    out = []
    with open(path, encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            d = parse_date(row["Date"])
            if start <= d <= end:
                rec = {"Date": d}
                for k in NUM_FIELDS:
                    rec[k] = f(row.get(k))
                out.append(rec)
    return out


ESTIMATE_LOG: list[dict] = []


def fix_organic_gap(rows: list[dict], market: str | None = None, platform: str | None = None) -> list[dict]:
    """Uoc tinh User Organic cho ngay dinh gap dong bo o sat canh ky (gap nay gap ca
    o Android lan iOS, khong rieng Android nhu tai lieu cu) bang trung binh cac ngay
    con lai trong CUNG ky, roi tinh lai User tong = User Ads + User Organic (xem
    memory reference-ma-weekly-bm-report-format muc 2).

    Tin hieu gap dong bo la User Organic ra ÂM (loi tinh o nguon khi ngay chua
    chot) - CHI truong hop nay moi coi la "bad" va uoc tinh (ghi vao ESTIMATE_LOG).
    Mot o rong (None) la hoat dong that = 0 (vd nen tang Web khong tach Organic/Ads,
    hoac thi truong qua nho khong co user ngay do) - KHONG phai gap, khong uoc tinh,
    chi dien 0."""
    valid = [r["User Organic"] for r in rows if r["User Organic"] is not None and r["User Organic"] >= 0]
    avg = sum(valid) / len(valid) if valid else 0.0
    fixed = []
    bad_dates = []
    for r in rows:
        r = dict(r)
        org = r["User Organic"]
        bad = org is not None and org < 0
        if bad:
            bad_dates.append(r["Date"])
            org = avg
        elif org is None:
            org = 0.0
        ads = r["User Ads"] or 0.0
        total = r["User tổng"]
        if bad or total is None:
            total = ads + org
        r["User Organic"] = org
        r["User tổng"] = total
        fixed.append(r)
    if bad_dates and market is not None:
        ESTIMATE_LOG.append({
            "market": market, "platform": platform,
            "period_start": rows[0]["Date"] if rows else None,
            "period_end": rows[-1]["Date"] if rows else None,
            "bad_dates": bad_dates,
            "avg_used": avg,
            "valid_days": len(valid),
        })
    return fixed


def sum_field(rows: list[dict], field: str) -> float:
    return sum((r[field] or 0.0) for r in rows)


def load_overhead(start: dt.date, end: dt.date) -> dict[str, dict]:
    """Tra ve {market: {Booking, Branding, Tool, LuongNS}} tong trong ky, cho MOI
    thi truong xuat hien trong file (bao gom 'Other')."""
    path = RAW / str(start.year) / f"MA_busMetrics_Overhead_{start.year}.csv"
    out: dict[str, dict] = {}
    if not path.exists():
        return out
    with open(path, encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            d = parse_date(row["Date"])
            if not (start <= d <= end):
                continue
            mkt = row["Thị trường"]
            o = out.setdefault(mkt, {"Booking": 0.0, "Branding": 0.0, "Tool": 0.0, "LuongNS": 0.0})
            o["Booking"] += f(row.get("ME Booking")) or 0.0
            o["Branding"] += f(row.get("ME Branding")) or 0.0
            o["Tool"] += f(row.get("ME Tool")) or 0.0
            o["LuongNS"] += f(row.get("Lương NS")) or 0.0
    return out


def aggregate_market(market: str, start: dt.date, end: dt.date) -> dict:
    """Tong hop ca 3 nen tang (iOS/Adr/Web) cho 1 thi truong, hoac neu
    market == 'Total' thi gop toan bo ALL_MARKETS."""
    markets = ALL_MARKETS if market == "Total" else [market]
    agg = {k: 0.0 for k in ["Re", "IAP", "Admob", "Purchase", "Web", "Orders",
                             "UserTong", "UserAds", "UserOrganic",
                             "MEAdsInstall", "MEAdsNonInstall", "Thue"]}
    for mkt in markets:
        for plat in PLATFORMS:
            rows = load_rows(mkt, plat, start, end)
            rows = fix_organic_gap(rows, market=mkt, platform=plat)
            agg["Re"] += sum_field(rows, "Re")
            agg["IAP"] += sum_field(rows, "IAP")
            agg["Admob"] += sum_field(rows, "Admob")
            agg["Purchase"] += sum_field(rows, "Mobile")
            agg["Web"] += sum_field(rows, "Web")
            agg["Orders"] += sum_field(rows, "Số đơn")
            agg["UserTong"] += sum_field(rows, "User tổng")
            agg["UserAds"] += sum_field(rows, "User Ads")
            agg["UserOrganic"] += sum_field(rows, "User Organic")
            agg["MEAdsInstall"] += sum_field(rows, "ME Ads Install")
            agg["MEAdsNonInstall"] += sum_field(rows, "ME Ads Non-Install")
            agg["Thue"] += sum_field(rows, "Thuế")
    overhead = load_overhead(start, end)
    if market == "Total":
        ov = {"Booking": 0.0, "Branding": 0.0, "Tool": 0.0, "LuongNS": 0.0}
        for v in overhead.values():
            for k in ov:
                ov[k] += v[k]
    else:
        ov = overhead.get(market, {"Booking": 0.0, "Branding": 0.0, "Tool": 0.0, "LuongNS": 0.0})
    agg["Booking"] = ov["Booking"]
    agg["Branding"] = ov["Branding"]
    agg["Tool"] = ov["Tool"]
    agg["LuongNS"] = ov["LuongNS"] if market == "Total" else 0.0
    agg["BrandingReal"] = ov["Branding"] if market == "Total" else None
    return agg


def aggregate_platform(market: str, platform: str, start: dt.date, end: dt.date) -> dict:
    rows = load_rows(market, platform, start, end)
    rows = fix_organic_gap(rows, market=market, platform=platform)
    agg = {
        "Re": sum_field(rows, "Re"),
        "IAP": sum_field(rows, "IAP"),
        "Admob": sum_field(rows, "Admob"),
        "Purchase": sum_field(rows, "Mobile"),
        "Orders": sum_field(rows, "Số đơn"),
        "UserTong": sum_field(rows, "User tổng"),
        "UserAds": sum_field(rows, "User Ads"),
        "UserOrganic": sum_field(rows, "User Organic"),
        "MEAdsInstall": sum_field(rows, "ME Ads Install"),
        "MEAdsNonInstall": sum_field(rows, "ME Ads Non-Install"),
        "Thue": sum_field(rows, "Thuế"),
    }
    overhead = load_overhead(start, end)
    ov = overhead.get(market, {"Booking": 0.0, "Branding": 0.0, "Tool": 0.0, "LuongNS": 0.0})
    agg["Booking"] = ov["Booking"] / 2.0
    agg["Branding"] = ov["Branding"] / 2.0
    agg["Tool"] = 0.0
    agg["LuongNS"] = 0.0
    agg["BrandingReal"] = None
    return agg


def derive_rows(agg: dict) -> dict:
    """Tu agg (tong theo ky) tinh ra 23 dong theo dung cong thuc muc 4 cua memory."""
    re_ = agg["Re"]
    admob = agg["Admob"]
    re_no_admob = re_ - admob
    transfer = agg["IAP"] + agg["Purchase"]
    orders = agg["Orders"]
    arpu = (re_ / orders) if orders else None
    arppu = (re_no_admob / orders) if orders else None
    cr = (orders / agg["UserTong"]) if agg["UserTong"] else None
    me_ads = agg["MEAdsInstall"] + agg["MEAdsNonInstall"]
    booking_branding = agg["Booking"] + agg["Branding"]
    me_tong = me_ads + booking_branding + agg["Tool"] + agg["LuongNS"] + agg["Thue"]
    cpi_ads = (agg["MEAdsInstall"] / agg["UserAds"]) if agg["UserAds"] else None
    cpi_tong = (me_tong / agg["UserTong"]) if agg["UserTong"] else None
    me_re = (me_tong / re_) if re_ else None
    me_re_no_admob = (me_tong / re_no_admob) if re_no_admob else None
    return {
        "Re": re_, "IAP": agg["IAP"], "Admob": admob, "Purchase": agg["Purchase"],
        "Web": agg.get("Web"), "ReNoAdmob": re_no_admob, "Transfer": transfer,
        "SoDon": orders, "ARPU": arpu, "ARPPU": arppu, "CR": cr,
        "UserTong": agg["UserTong"], "UserAds": agg["UserAds"], "UserOrganic": agg["UserOrganic"],
        "MeTong": me_tong, "CPIAds": cpi_ads, "CPITong": cpi_tong,
        "MEAds": me_ads, "BookingBranding": booking_branding, "BrandingReal": agg.get("BrandingReal"),
        "Tool": agg["Tool"], "LuongNS": agg["LuongNS"], "Thue": agg["Thue"],
        "MeRe": me_re, "MeReNoAdmob": me_re_no_admob,
    }


# ---------------- Target (%KH) parsing tu tab "Bao cao So Tuan" ----------------

TARGET_ROW_LABELS = [
    "Re", "IAP", "Admob", "Purchase", "Web", "Số đơn IAP", "ARPU", "ARPPU", "% CR",
    "User tổng", "User Ads", "User Organic", "Me tổng", "CPI ads", "CPI tổng",
    "ME Ads", "ME Booking", "ME Branding", "ME Tool", "Lương NS", "Thuế",
    "Chi phí rủi ro", "Me/Re",
]
MARKET_BLOCK_ORDER = ["Total", "JP", "VN", "TW", "ID", "US", "Other"]  # het thu tu that trong tab nay (US/Other
# sau ID chi de CHAN state-machine dung dung cho ID, khong dung target cua 2 market nay cho report)


def parse_targets(ws_values: list[list[str]], target_week_substr: str) -> dict:
    """Tra ve {market: {label: target_value}} cho cot 'Muc tieu' cua tuan can tim."""
    header = ws_values[0]
    col = None
    for i, cell in enumerate(header):
        if target_week_substr in cell:
            col = i
            break
    if col is None:
        raise RuntimeError(f"Khong tim thay cot tuan '{target_week_substr}' trong header tab Bao cao So Tuan")

    targets: dict[str, dict] = {}
    current_market = None
    row_i = 0
    for row in ws_values[3:]:  # bo 3 dong header
        row_i += 1
        if len(row) < 3:
            continue
        market_cell = row[1].strip() if len(row) > 1 else ""
        label_cell = row[2].strip() if len(row) > 2 else ""
        if market_cell in MARKET_BLOCK_ORDER:
            current_market = market_cell
            targets.setdefault(current_market, {})
        if current_market is None or not label_cell:
            continue
        if label_cell in TARGET_ROW_LABELS or label_cell.strip() == "Chi phí rủi ro":
            val = row[col] if col < len(row) else ""
            targets[current_market][label_cell] = parse_vn_number(val)
    return targets


def derive_targets(raw_targets: dict) -> dict:
    t = raw_targets
    re_t = t.get("Re")
    admob_t = t.get("Admob")
    iap_t = t.get("IAP")
    purchase_t = t.get("Purchase")
    me_tong_t = t.get("Me tổng")
    booking_t = t.get("ME Booking")
    branding_t = t.get("ME Branding")
    re_no_admob_t = (re_t - admob_t) if (re_t is not None and admob_t is not None) else None
    transfer_t = (iap_t + purchase_t) if (iap_t is not None and purchase_t is not None) else None
    booking_branding_t = (booking_t + branding_t) if (booking_t is not None and branding_t is not None) else None
    me_re_no_admob_t = (me_tong_t / re_no_admob_t) if (me_tong_t is not None and re_no_admob_t) else None
    return {
        "Re": re_t, "IAP": iap_t, "Admob": admob_t, "Purchase": purchase_t, "Web": t.get("Web"),
        "ReNoAdmob": re_no_admob_t, "Transfer": transfer_t,
        "SoDon": t.get("Số đơn IAP"), "ARPU": t.get("ARPU"), "ARPPU": t.get("ARPPU"), "CR": t.get("% CR"),
        "UserTong": t.get("User tổng"), "UserAds": t.get("User Ads"), "UserOrganic": t.get("User Organic"),
        "MeTong": me_tong_t, "CPIAds": t.get("CPI ads"), "CPITong": t.get("CPI tổng"),
        "MEAds": t.get("ME Ads"), "BookingBranding": booking_branding_t, "BrandingOnly": branding_t,
        "LuongNS": t.get("Lương NS"), "Thue": t.get("Thuế"), "MeRe": t.get("Me/Re"),
        "MeReNoAdmob": me_re_no_admob_t,
    }


def pct(now, base):
    if now is None or base is None or base == 0:
        return None
    return (now - base) / base


def gc():
    creds = Credentials.from_service_account_file(str(CREDENTIALS), scopes=SCOPES)
    return gspread.authorize(creds)


# ---------------- Row specs: (row_number, field_key, target_key, role, dash_rule) ----------------
# role: head_rev/head_user/head_cost (%góp=100%), child_rev/child_user/child_cost (%góp=delta/delta
# cha), "none" (khong %góp). dash_rule: None (binh thuong), "always" (bo qua moi segment, giu "—"),
# "total_only" (chi tinh cho segment Total, con lai giu "—") - chi áp dung Bang 1/2.

TABLE1 = [
    (4, "Re", "Re", "head_rev", None),
    (5, "IAP", "IAP", "child_rev", None),
    (6, "Admob", "Admob", "child_rev", None),
    (7, "Purchase", "Purchase", "child_rev", None),
    (8, "Web", "Web", "child_rev", None),
    (9, "SoDon", "SoDon", "none", None),
    (10, "ARPU", "ARPU", "none", None),
    (11, "ARPPU", "ARPPU", "none", None),
    (12, "CR", "CR", "none", None),
    (13, "UserTong", "UserTong", "head_user", None),
    (14, "UserAds", "UserAds", "child_user", None),
    (15, "UserOrganic", "UserOrganic", "child_user", None),
    (16, "MeTong", "MeTong", "head_cost", None),
    (17, "CPIAds", "CPIAds", "none", None),
    (18, "CPITong", "CPITong", "none", None),
    (19, "MEAds", "MEAds", "child_cost", None),
    (20, "BookingBranding", "BookingBranding", "child_cost", None),
    (21, "BrandingReal", "BrandingOnly", "none", "total_only"),
    (22, None, None, None, "always"),
    (23, "LuongNS", "LuongNS", "child_cost", "total_only"),
    (24, "Thue", "Thue", "child_cost", None),
    (25, None, None, None, "always"),
    (26, "MeRe", "MeRe", "none", None),
]

TABLE2 = [
    (30, "ReNoAdmob", "ReNoAdmob", "head_rev", None),
    (31, "Transfer", "Transfer", "child_rev", None),
    (32, "Web", "Web", "child_rev", None),
    (33, "SoDon", "SoDon", "none", None),
    (34, "ARPPU", "ARPPU", "none", None),
    (35, "CR", "CR", "none", None),
    (36, "UserTong", "UserTong", "head_user", None),
    (37, "UserAds", "UserAds", "child_user", None),
    (38, "UserOrganic", "UserOrganic", "child_user", None),
    (39, "MeTong", "MeTong", "head_cost", None),
    (40, "CPIAds", "CPIAds", "none", None),
    (41, "CPITong", "CPITong", "none", None),
    (42, "MEAds", "MEAds", "child_cost", None),
    (43, "BookingBranding", "BookingBranding", "child_cost", None),
    (44, "BrandingReal", "BrandingOnly", "none", "total_only"),
    (45, None, None, None, "always"),
    (46, "LuongNS", "LuongNS", "child_cost", "total_only"),
    (47, "Thue", "Thue", "child_cost", None),
    (48, None, None, None, "always"),
    (49, "MeReNoAdmob", "MeReNoAdmob", "none", None),
]

TABLE3 = [
    (53, "Re", None, "head_rev", None),
    (54, "IAP", None, "child_rev", None),
    (55, "Admob", None, "child_rev", None),
    (56, "Purchase", None, "child_rev", None),
    (57, "SoDon", None, "none", None),
    (58, "ARPU", None, "none", None),
    (59, "ARPPU", None, "none", None),
    (60, "CR", None, "none", None),
    (61, "UserTong", None, "head_user", None),
    (62, "UserAds", None, "child_user", None),
    (63, "UserOrganic", None, "child_user", None),
    (64, "MeTong", None, "head_cost", None),
    (65, "CPIAds", None, "none", None),
    (66, "CPITong", None, "none", None),
    (67, "MEAds", None, "child_cost", None),
    (68, "BookingBranding", None, "child_cost", None),
    (69, None, None, None, "always"),
    (70, None, None, None, "always"),
    (71, None, None, None, "always"),
    (72, "Thue", None, "child_cost", None),
    (73, None, None, None, "always"),
    (74, "MeRe", None, "none", None),
]

TABLE4 = [
    (78, "ReNoAdmob", None, "head_rev", None),
    (79, "Transfer", None, "child_rev", None),
    (80, "SoDon", None, "none", None),
    (81, "ARPPU", None, "none", None),
    (82, "CR", None, "none", None),
    (83, "UserTong", None, "head_user", None),
    (84, "UserAds", None, "child_user", None),
    (85, "UserOrganic", None, "child_user", None),
    (86, "MeTong", None, "head_cost", None),
    (87, "CPIAds", None, "none", None),
    (88, "CPITong", None, "none", None),
    (89, "MEAds", None, "child_cost", None),
    (90, "BookingBranding", None, "child_cost", None),
    (91, None, None, None, "always"),
    (92, None, None, None, "always"),
    (93, None, None, None, "always"),
    (94, "Thue", None, "child_cost", None),
    (95, None, None, None, "always"),
    (96, "MeReNoAdmob", None, "none", None),
]

MARKET_SEGMENTS = ["Total", "JP", "VN", "ID", "TW"]
MARKET_START_COLS = [2, 9, 16, 23, 30]  # 0-based, block width 7: value,%KH,PoP,MoM,YoY,%góp,spacer
PLATFORM_SEGMENTS = ["JP-iOS", "JP-Adr", "VN-iOS", "VN-Adr", "ID-iOS", "ID-Adr", "TW-iOS", "TW-Adr"]
PLATFORM_START_COLS = [2, 8, 14, 20, 26, 32, 38, 44]  # block width 6: value,PoP,MoM,YoY,%góp,spacer

HEAD_FIELD_REV = {True: "Re", False: "ReNoAdmob"}  # True = table1/3 (co Admob)


def cell_set(grid: list[list], row_1based: int, col_0based: int, value) -> None:
    row = grid[row_1based - 1]
    while len(row) <= col_0based:
        row.append("")
    row[col_0based] = value


def compute_segment_cells(field_key, target_key, role, has_admob, periods, target):
    """Tra ve dict {value,%KH,PoP,MoM,YoY,%góp} (None = để trống) cho 1 segment/1 dòng."""
    if field_key is None:
        return None
    cur = periods["current"].get(field_key)
    pop_v = periods["pop"].get(field_key)
    mom_v = periods["mom"].get(field_key)
    yoy_v = periods["yoy"].get(field_key)
    out = {
        "value": cur,
        "kh": (cur / target.get(target_key)) if (target_key and target.get(target_key)) and cur is not None else None,
        "pop": pct(cur, pop_v),
        "mom": pct(cur, mom_v),
        "yoy": pct(cur, yoy_v),
        "gop": None,
    }
    head_field = HEAD_FIELD_REV[has_admob] if role in ("head_rev", "child_rev") else (
        "UserTong" if role in ("head_user", "child_user") else ("MeTong" if role in ("head_cost", "child_cost") else None)
    )
    if role in ("head_rev", "head_user", "head_cost"):
        out["gop"] = 1.0
    elif role in ("child_rev", "child_user", "child_cost") and head_field:
        head_now = periods["current"].get(head_field)
        head_yoy = periods["yoy"].get(head_field)
        if cur is not None and yoy_v is not None and head_now is not None and head_yoy is not None:
            denom = head_now - head_yoy
            out["gop"] = ((cur - yoy_v) / denom) if denom else None
    return out


def build_grid(base_vals: list[list[str]], result: dict, has_kh: bool) -> list[list]:
    grid = [list(r) for r in base_vals]
    tables = [(TABLE1, MARKET_SEGMENTS, MARKET_START_COLS, 7, True, True),
              (TABLE2, MARKET_SEGMENTS, MARKET_START_COLS, 7, False, True),
              (TABLE3, PLATFORM_SEGMENTS, PLATFORM_START_COLS, 6, True, False),
              (TABLE4, PLATFORM_SEGMENTS, PLATFORM_START_COLS, 6, False, False)]
    for spec, segments, start_cols, width, has_admob, is_market in tables:
        for row, field_key, target_key, role, dash_rule in spec:
            if dash_rule == "always":
                continue
            for seg, start_col in zip(segments, start_cols):
                if dash_rule == "total_only" and seg != "Total":
                    continue
                if is_market:
                    periods = result["market"][seg]["periods"]
                    target = result["market"][seg]["target"]
                else:
                    periods = result["platform"][seg]["periods"]
                    target = {}
                cells = compute_segment_cells(field_key, target_key, role, has_admob, periods, target)
                if cells is None:
                    continue
                if width == 7:
                    offs = {"value": 0, "kh": 1, "pop": 2, "mom": 3, "yoy": 4, "gop": 5}
                else:
                    offs = {"value": 0, "pop": 1, "mom": 2, "yoy": 3, "gop": 4}
                for key, off in offs.items():
                    if key == "kh" and width != 7:
                        continue
                    val = cells.get(key)
                    cell_set(grid, row, start_col + off, "" if val is None else val)
    return grid


def diff_grid(base_vals: list[list[str]], grid: list[list], rows=range(4, 97)) -> list[tuple]:
    """So moi o moi (number) voi gia tri CHUOI hien co tren sheet — dung de tu kiem truoc khi ghi."""
    diffs = []
    for r in rows:
        old_row = base_vals[r - 1] if r - 1 < len(base_vals) else []
        new_row = grid[r - 1] if r - 1 < len(grid) else []
        for c, new_v in enumerate(new_row):
            old_v = old_row[c] if c < len(old_row) else ""
            if isinstance(new_v, str):
                continue  # khong doi (giu nguyen text/dash/blank)
            old_num = parse_vn_number(old_v) if isinstance(old_v, str) else old_v
            if old_num is None and new_v == 0:
                continue
            if old_num is not None and new_v is not None:
                base = abs(old_num) if old_num else 1.0
                if abs(new_v - old_num) / max(base, 1e-9) > 0.0005:
                    diffs.append((r, c, old_v, new_v))
    return diffs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--current", required=True, help="YYYY-MM-DD:YYYY-MM-DD")
    ap.add_argument("--pop", required=True)
    ap.add_argument("--mom", required=True)
    ap.add_argument("--yoy", required=True)
    ap.add_argument("--tab", required=True)
    ap.add_argument("--target-week", required=True, help="vd '18-24/10' - substring tim trong header tab Bao cao So Tuan")
    ap.add_argument("--dump-json", help="ghi ket qua tinh ra file json de kiem tra truoc khi day len sheet")
    ap.add_argument("--dry-run", action="store_true", help="khong ghi len Google Sheet")
    ap.add_argument("--compare", action="store_true", help="tu kiem: so grid tinh duoc voi noi dung HIEN CO cua --tab, khong ghi")
    ap.add_argument("--write", action="store_true", help="ghi grid (gia tri so) vao --tab, giu nguyen label/dash/format")
    args = ap.parse_args()

    cur = parse_range(args.current)
    pop = parse_range(args.pop)
    mom = parse_range(args.mom)
    yoy = parse_range(args.yoy)

    print(f"[ky] current={cur} pop={pop} mom={mom} yoy={yoy}", file=sys.stderr)

    client = gc()
    sh = client.open_by_key(SPREADSHEET_ID)
    target_ws = sh.worksheet("Báo cáo Số Tuần")
    target_values = target_ws.get_all_values()
    raw_targets_all = parse_targets(target_values, args.target_week)
    print(f"[target] tim thay market blocks: {list(raw_targets_all.keys())}", file=sys.stderr)

    result = {"market": {}, "platform": {}}

    for mkt in ["Total"] + MAIN_MARKETS:
        periods = {
            "current": derive_rows(aggregate_market(mkt, *cur)),
            "pop": derive_rows(aggregate_market(mkt, *pop)),
            "mom": derive_rows(aggregate_market(mkt, *mom)),
            "yoy": derive_rows(aggregate_market(mkt, *yoy)),
        }
        tgt_raw = raw_targets_all.get(mkt, {})
        tgt = derive_targets(tgt_raw) if tgt_raw else {}
        result["market"][mkt] = {"periods": periods, "target": tgt}

    for mkt in MAIN_MARKETS:
        for plat in ["iOS", "Adr"]:
            seg = f"{mkt}-{plat}"
            periods = {
                "current": derive_rows(aggregate_platform(mkt, plat, *cur)),
                "pop": derive_rows(aggregate_platform(mkt, plat, *pop)),
                "mom": derive_rows(aggregate_platform(mkt, plat, *mom)),
                "yoy": derive_rows(aggregate_platform(mkt, plat, *yoy)),
            }
            result["platform"][seg] = {"periods": periods}

    period_labels = {cur: "current (ky nay)", pop: "pop (ky truoc)", mom: "mom (cung ky thang truoc)", yoy: "yoy (cung ky nam truoc)"}
    seen = set()
    estimates = []
    for e in ESTIMATE_LOG:
        key = (e["market"], e["platform"], e["period_start"], e["period_end"])
        if key in seen:
            continue
        seen.add(key)
        label = period_labels.get((e["period_start"], e["period_end"]), f"{e['period_start']}..{e['period_end']}")
        estimates.append({
            "period": label, "market": e["market"], "platform": e["platform"],
            "bad_dates": [str(d) for d in e["bad_dates"]],
            "avg_used": round(e["avg_used"], 1), "valid_days_in_period": e["valid_days"],
        })
    estimates.sort(key=lambda e: (e["period"], e["market"], e["platform"]))
    print(f"[estimate] {len(estimates)} to-hop (market x platform x ky) co ngay User Organic bi uoc tinh:", file=sys.stderr)
    for e in estimates:
        print(f"  {e['period']} | {e['market']}-{e['platform']} | ngay thieu: {e['bad_dates']} | thay bang TB {e['valid_days_in_period']} ngay con lai = {e['avg_used']}", file=sys.stderr)

    if args.dump_json:
        result["_estimates"] = estimates
        with open(args.dump_json, "w", encoding="utf-8") as fh:
            json.dump(result, fh, ensure_ascii=False, indent=2, default=str)
        print(f"[ok] da ghi {args.dump_json}", file=sys.stderr)

    if args.compare or args.write:
        report_ws = sh.worksheet(args.tab)
        base_vals = report_ws.get_all_values()
        grid = build_grid(base_vals, result, has_kh=True)

        if args.compare:
            diffs = diff_grid(base_vals, grid)
            print(f"[compare] {len(diffs)} o lech >0.05% giua grid tinh duoc va noi dung hien co cua '{args.tab}':", file=sys.stderr)
            for r, c, old_v, new_v in diffs[:200]:
                print(f"  row={r} col={c} old={old_v!r} new={new_v!r}", file=sys.stderr)

        if args.write:
            max_col = max(len(r) for r in grid[:96])
            end_col_letter = gspread.utils.rowcol_to_a1(1, max_col).rstrip("1")
            rng = f"A1:{end_col_letter}96"
            payload = [row[:max_col] + [""] * (max_col - len(row)) for row in grid[:96]]
            report_ws.update(rng, payload, value_input_option="RAW")
            print(f"[ok] da ghi {rng} vao tab '{args.tab}'", file=sys.stderr)

    print(json.dumps({"tabs": sh.worksheet(args.tab).title}, ensure_ascii=False))


if __name__ == "__main__":
    main()
