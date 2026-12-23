#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""compute_kpi.py - phase SO cua ke hoach truyen thong AA (Artasy) H1/2027.

Doc du lieu tren dia (KHONG sua Raw Data) va ghi 5 file vao products/AA/Audited/plan_h1_2027/:
  baseline_2026.csv       moc T4-T10/2026 (T10 hai ban: BusMetrics 1-21/10 quy thang va tron thang ASC+Play+GA4;
                          User Ads/Organic T10 tron thang = so bao cao UA thang 10: 4.265 / 13.725)
  kpi_h1_2027.csv         T1..T6/2027: Re KPI, muc tieu, da ngoai suy co ARPPU tang (tham khao, khong dat duoc neu giu gia, KHONG phai san)
                          + SAN = da ARPPU phang, tran ARPPU theo gia hien tai (goi nam), ARPPU can co de dat KPI, G, User/CR/ARPPU
                          chia theo boi so, CR don moi (don moi / User tong) va ti trong log tren don moi, don moi/gia han nam, ngan sach ngam dinh
  feasibility.csv         chi so ke hoach T1/T3/T6 so voi min/trung vi/max T4-T10
  evidence_weights.csv    phan ra log T4->T10 (A) + do nhay theo moc (A2) + hoi quy log tung nhan to (A3), do co gian tuan (B),
                          mua vu Google Trends (C), kiem Shapley (D), gia han goi nam theo KB (E), gia dinh ARPPU phang (F), CR don moi (G),
                          co cau goi va tran ARPPU theo gia hien tai (H)
  numbers_summary.json    moc chon + ly do, bang muc tieu, phat hien chinh, canh bao, ket qua kiem

Chay lai bat cu luc nao (khong can tham so):
    python -I -X utf8 products/AA/Audited/plan_h1_2027/_build/compute_kpi.py

Mang chi dung de lay ty gia tien te con thieu (currency-api qua jsDelivr, cung nguon voi Raw Data/FX);
ty gia da lay duoc luu o _build/fx_usd_cache.csv nen lan chay sau chay offline.

Dinh nghia (BusMetrics): Re = IAP + Admob; ARPPU = (Re - Admob) / So don; %CR_Tong = So don / User tong;
User tong = User Ads + User Organic = New User Tong + Returning User.
"""
from __future__ import annotations

import datetime as dt
import itertools
import json
import math
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # pragma: no cover
    pass

HERE = Path(__file__).resolve().parent            # .../plan_h1_2027/_build
OUT = HERE.parent                                  # .../plan_h1_2027
REPO = HERE.parents[4]                             # goc repo
sys.path.insert(0, str(REPO / "scripts"))
from product import file_prefix, raw_dir  # noqa: E402  (bo giai pham vi san pham cua repo)

PRODUCT = "AA"
PREFIX = file_prefix(PRODUCT)                      # "AA_"
BM_DIR = raw_dir("Business Metrics", code=PRODUCT)
GA4_ADHOC = raw_dir("GA4", "adhoc", code=PRODUCT)
FX_DIR = raw_dir("FX", code=PRODUCT)
GT_DIR = raw_dir("Social Data", "google_trends", code=PRODUCT)
FX_CACHE = HERE / "fx_usd_cache.csv"

# ----------------------------------------------------------------------------------------------
# HANG SO DAU VAO DA KHAI BAO (khong tinh tu dia) - nguon ghi ben canh
# ----------------------------------------------------------------------------------------------
# KPI 2027 du kien: file 05-Plan-So-2027.xlsx, tab Artasy (Leader giao, 03/11/2026). T1..T6/2027.
PLAN_MONTHS = [("2027-01", 31), ("2027-02", 28), ("2027-03", 31), ("2027-04", 30), ("2027-05", 31), ("2027-06", 30)]
KPI_RE = [291_600_000, 313_350_000, 336_750_000, 361_950_000, 388_950_000, 417_900_000]
KPI_ORDERS = [1092, 1124, 1156, 1194, 1233, 1276]
KPI_ARPU = [267_000, 279_000, 291_000, 303_000, 315_000, 327_000]
KPI_CR = [0.0359, 0.0352, 0.0346, 0.0339, 0.0333, 0.0326]
KPI_USER = [33141, 34702, 36418, 38298, 40354, 42600]
KPI_USER_ADS = [7587, 7967, 8359, 8751, 9156, 9561]
KPI_USER_ORG = [25554, 26735, 28059, 29547, 31198, 33039]
KPI_CPI_VND = 22_000                  # CPI trong file KPI
KPI_US_UK_SHARE = 0.6658              # "US+UK 66,58%" trong file KPI (khong dung de tinh, chi doi chieu)
KPI_PRIOR_YEAR_RE = 145_800_000       # moc "Nam truoc" trong file KPI (khac BusMetrics T9)
# Plan Q4 (sheet Artasy - Plan Q4, tab "Plan so"), chi doc: Re muc tieu T10/T11/T12
PLAN_Q4_RE = {"2026-10": 170_000_000, "2026-11": 350_000_000, "2026-12": 500_000_000}
# Quyet dinh Leader da duyet (plan modular-stargazing-sketch.md muc 2-3)
W_USER = 0.70                         # trong so User; CR = 1 - W_USER; ARPPU giu phang
RENEW_YEAR_RATES = (0.15, 0.30, 0.45)  # ti le gia han goi nam (chua do duoc, tinh 3 muc)
# Gia tri lay tu bao cao UA thang 10 (Reports/UA/all/2026/11/..._monthly-report-paid-ads-user-quality_2026-10.md):
# Re/User tong dung de DOI CHIEU tai lap; User Ads / User Organic T10 (muc 1.1 va 2.1, T1 ban ghi) la DAU VAO cua moc T10 tron thang.
UA_CHECK = {"re_t10": 206_131_312, "user_t10": 17_990, "re_t9": 154_007_745, "re_us_t10": 126_382_779,
            "re_us_t9": 92_712_361, "user_ads_t10": 4_265, "user_org_t10": 13_725, "user_ads_t9": 4_731}
UA_REPORT_SRC = ("products/AA/Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md "
                 "(§1.1 Tổng Install = User Ads 4.265; §2.1 User Organic 13.725; T9: User Ads 4.731)")
# Cac so Leader neu o phien chinh (de doi chieu, khong dung lam dau vao)
LEADER_CHECK = {"yearly_new_h1_2026": 337, "elast_all": -0.12, "elast_us_ios": -0.27, "re_day_x": 1.63}
# Bang chung tu knowledge-base (KHONG tinh tu dia; chep nguyen so ghi trong KB, dung de dan nguon va canh bao)
KB_RENEW_SRC = "products/AA/knowledge-base/insights/subscription-renewal-cancel.md mục 2 (dòng 3 bảng Tóm tắt), cập nhật 28/10/2026"
KB_RENEW = {
    "n_du_1_nam": "khoảng 17 (iOS 14 + Android 3; mẫu số 17-18 vì DB còn thiếu ít nhất 1 người iOS)",
    "gia_han": "2-3 người (11-17%, KTC 95% 3-39%)",
    "mau_khong_dai_dien": "người mua giai đoạn ra mắt (gói dùng thử 3 ngày, giá khác); chỉ khoảng 2% người mua gói năm đã đến hạn",
    "can_tren_gian_tiep": "tắt tự gia hạn trong 30 ngày đầu: yearly 31% (9/29), yearly_offer 17% (3/18) => gia hạn tối đa khoảng 69% và 83%, không phải số đo",
    "khi_nao_co_mau": "từ 02/2027 (người mua 02/2026: 34; 03/2026: 84); yearly_offer chỉ quan sát từ 08/2027",
    "do_tin": "🟡 Likely",
}
KB_PRICE_SRC = ("products/AA/knowledge-base/actions/all/pricing.md (gói tuần ẩn 24/07/2026) + "
                "products/AA/knowledge-base/actions/us/pricing.md (tăng giá gói 1Y ưu đãi US 30/09/2026)")
GATE_PCT = 0.03                        # nguong lech 3% giua ban tron thang va BusMetrics tren phan chong
PLAY_NET_FACTOR = 0.85                 # Google Play: Item Price x 0,85 (bao cao UA thang 10)
TARGET_COUNTRIES = ["United States", "United Kingdom", "Canada", "Australia"]
GB_CA_AU = ["United Kingdom", "Canada", "Australia"]
BASE_MONTHS = [(2026, m) for m in range(4, 10)]   # T4..T9 tron thang
RENEW_RATE_WINDOW = ("2026-08-01", None)           # don gia han thang/tuan lay trung binh tu T8 den het du lieu pkg
WEEK0 = "2026-04-06"                               # tuan dau tien (thu Hai) cua cua so co gian
CURRENCY_API = "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{date}/v1/currencies/usd.json"

CHECKS: list[dict] = []
WARNINGS: list[str] = []


# ----------------------------------------------------------------------------------------------
# Tien ich
# ----------------------------------------------------------------------------------------------
def vn(x, d: int = 0) -> str:
    """So kieu Viet: 1.234.567 va 3,66."""
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return "n/a"
    s = f"{x:,.{d}f}"
    return s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")


def pct(x, d: int = 1) -> str:
    return vn(x * 100, d) + "%"


def trieu(x, d: int = 1) -> str:
    return vn(x / 1e6, d) + " triệu"


def check(name: str, ok: bool, detail: str) -> None:
    CHECKS.append({"kiem": name, "dat": bool(ok), "chi_tiet": detail})
    print(("[DAT]  " if ok else "[LOI]  ") + name + " | " + detail)


def f(x):
    """numpy -> float thuong, giu NaN thanh None khi ghi JSON."""
    if x is None:
        return None
    x = float(x)
    return None if (math.isnan(x) or math.isinf(x)) else x


def num(s):
    return pd.to_numeric(s, errors="coerce")


def month_range(y: int, m: int):
    start = pd.Timestamp(y, m, 1)
    return start, start + pd.offsets.MonthEnd(0)


# ----------------------------------------------------------------------------------------------
# 1. BusMetrics theo ngay (cong moi thi truong x nen tang CO FILE tren dia)
# ----------------------------------------------------------------------------------------------
BM_NUM = ["Re", "IAP", "Admob", "Số đơn", "User tổng", "New User Tổng", "Returning User", "User Ads",
          "User Organic", "FO"]
BM_PAT = re.compile(r"^(?P<fp>.+?)busMetrics_(?P<mkt>[A-Za-z]+)_(?P<plat>[A-Za-z]+)_Q(?P<q>\d)_(?P<yr>\d{4})\.csv$")


def load_bm_daily() -> pd.DataFrame:
    rows = []
    for p in sorted((BM_DIR / "2026").glob(f"{PREFIX}busMetrics_*_Q*_2026.csv")):
        m = BM_PAT.match(p.name)
        if not m:
            continue
        df = pd.read_csv(p)
        df["Date"] = pd.to_datetime(df["Date"])
        for c in BM_NUM:
            df[c] = num(df[c]) if c in df.columns else np.nan
        df["mkt"], df["plat"] = m["mkt"], m["plat"]
        rows.append(df[["Date", "mkt", "plat"] + BM_NUM])
    if not rows:
        raise SystemExit("Không có file BusMetrics AA 2026 trên đĩa")
    return pd.concat(rows, ignore_index=True)


def load_pkg() -> pd.DataFrame:
    p = BM_DIR / "Sales Package Structure" / "2026" / f"{PREFIX}salesPkgMix_daily_2026.csv"
    d = pd.read_csv(p)
    d["Date"] = pd.to_datetime(d["Date"])
    for c in ["IAP Revenue", "Order number", "Renew Rev", "Renew User"]:
        d[c] = num(d[c]).fillna(0.0)
    d["new_orders"] = d["Order number"] - d["Renew User"]
    d["new_rev"] = d["IAP Revenue"] - d["Renew Rev"]
    return d


# ----------------------------------------------------------------------------------------------
# 2. Ty gia va tai lap Re / So don T10 tu ASC + Play
# ----------------------------------------------------------------------------------------------
def load_usdvnd() -> pd.Series:
    s = pd.read_csv(FX_DIR / "usdvnd_daily.csv", parse_dates=["date"])
    s = s.drop_duplicates("date", keep="last").set_index("date")["rate"].sort_index()
    return s


def _fetch_one(date: str):
    url = CURRENCY_API.format(date=date)
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                return date, json.load(r)["usd"]
        except Exception:  # noqa: BLE001
            time.sleep(1.5 * (attempt + 1))
    return date, None


def ensure_fx_cache(dates: list[str], curs: set[str]) -> pd.DataFrame:
    """Bang (date, cur, per_usd): so don vi tien te tren 1 USD. Thieu thi lay mang va luu cache."""
    cols = ["date", "cur", "per_usd"]
    cache = pd.read_csv(FX_CACHE) if FX_CACHE.exists() else pd.DataFrame(columns=cols)
    have = set(zip(cache["date"], cache["cur"]))
    need_dates = sorted({d for d in dates for c in curs if (d, c) not in have})
    if need_dates:
        with ThreadPoolExecutor(max_workers=8) as ex:
            res = list(ex.map(_fetch_one, need_dates))
        new_rows, failed = [], []
        for d, usd in res:
            if usd is None:
                failed.append(d)
                continue
            for c in curs:
                v = usd.get(c.lower())
                if v:
                    new_rows.append({"date": d, "cur": c, "per_usd": float(v)})
        if new_rows:
            cache = pd.concat([cache, pd.DataFrame(new_rows)], ignore_index=True)
            cache = cache.drop_duplicates(["date", "cur"], keep="last").sort_values(["date", "cur"])
            cache.to_csv(FX_CACHE, index=False)
        if failed:
            WARNINGS.append(f"Không lấy được tỷ giá tiền tệ cho {len(failed)} ngày ({failed[0]}...): dùng ngày gần nhất đã có.")
    return cache


def vnd_per_unit(cache: pd.DataFrame, usdvnd: pd.Series, cur: str, date: pd.Timestamp):
    """VND cho 1 don vi tien te `cur` vao ngay `date`. None neu khong co ty gia."""
    d = date.strftime("%Y-%m-%d")
    uv = usdvnd.loc[:date].iloc[-1] if (usdvnd.index <= date).any() else usdvnd.iloc[0]
    if cur == "VND":
        return 1.0
    if cur == "USD":
        return float(uv)
    sub = cache[cache["cur"] == cur]
    if sub.empty:
        return None
    exact = sub[sub["date"] == d]
    if not exact.empty:
        per_usd = float(exact["per_usd"].iloc[0])
    else:  # ngay gan nhat da co
        sub = sub.assign(_gap=(pd.to_datetime(sub["date"]) - date).abs())
        per_usd = float(sub.sort_values("_gap")["per_usd"].iloc[0])
    return float(uv) / per_usd


def load_asc(month: str) -> pd.DataFrame:
    p = BM_DIR / "ASC Sales" / "sales" / f"{PREFIX}asc_sales_{month}.csv"
    a = pd.read_csv(p)
    a["date"] = pd.to_datetime(a["report_date"])
    a["units"] = num(a["Units"])
    a["proceeds"] = num(a["Developer Proceeds"])
    a = a[a["proceeds"] > 0].copy()                                # giu dong hoan tien (units = -1) de Re va Số đơn tinh rong
    a["cur"] = a["Currency of Proceeds"]
    a["ext"] = a["proceeds"] * a["units"]                          # proceeds la theo don vi; hoan tien ra so am
    a["country"] = a["Country Code"]
    sub = a["Subscription"].astype("object").where(a["Subscription"].notna(), "")
    a["is_renew"] = sub.eq("Renewal")
    a["is_year"] = a["Period"].astype("object").eq("1 Year")
    a["src"] = "ASC"
    return a[["date", "cur", "ext", "units", "country", "is_renew", "is_year", "src"]]


def load_play(month: str) -> pd.DataFrame:
    p = BM_DIR / "Play Sales" / f"PlayGCS_Sales_{month}.csv"
    d = pd.read_csv(p)
    d = d[d["Financial Status"].astype("object").eq("Charged")].copy()
    d["date"] = pd.to_datetime(d["Order Charged Date"])
    d["price"] = num(d["Item Price"].astype(str).str.replace(",", "", regex=False))
    d["cur"] = d["Currency of Sale"]
    d["ext"] = d["price"] * PLAY_NET_FACTOR
    d["units"] = 1.0
    d["country"] = d["Country of Buyer"]
    d["is_renew"] = d["Order Number"].astype(str).str.contains(r"\.\.\d+$", regex=True)
    d["is_year"] = d["SKU ID"].astype(str).str.contains("yearly", regex=False)
    d["src"] = "PLAY"
    return d[["date", "cur", "ext", "units", "country", "is_renew", "is_year", "src"]]


def reconstruct_sales(months: list[str]) -> pd.DataFrame:
    """Gop ASC + Play cac thang, quy VND theo ty gia ngay. Cot vnd NaN neu thieu ty gia."""
    rows = pd.concat([pd.concat([load_asc(m), load_play(m)], ignore_index=True) for m in months], ignore_index=True)
    dates = sorted({d.strftime("%Y-%m-%d") for d in rows["date"].unique()})
    curs = {c for c in rows["cur"].unique() if c not in ("VND", "USD")}
    cache = ensure_fx_cache(dates, curs)
    usdvnd = load_usdvnd()
    rate_map: dict = {}
    for (d, c) in {(d, c) for d, c in zip(rows["date"], rows["cur"])}:
        rate_map[(d, c)] = vnd_per_unit(cache, usdvnd, c, d)
    rows["rate"] = [rate_map[(d, c)] for d, c in zip(rows["date"], rows["cur"])]
    rows["vnd"] = rows["ext"] * rows["rate"].astype(float)
    miss = rows[rows["rate"].isna()]
    if len(miss):
        WARNINGS.append(f"{len(miss)} dòng ASC/Play thiếu tỷ giá ({sorted(miss['cur'].unique())}) nên không quy được VND.")
    last_fx = usdvnd.index.max()
    if rows["date"].max() > last_fx:
        WARNINGS.append(f"Tỷ giá USD/VND trên đĩa tới {last_fx.date()}; các ngày sau đó dùng tỷ giá ngày cuối.")
    return rows


# ----------------------------------------------------------------------------------------------
# 3. Dung chung: tinh 1 ky tu BusMetrics
# ----------------------------------------------------------------------------------------------
def tot(d: pd.DataFrame, col: str, a: pd.Timestamp, b: pd.Timestamp) -> float:
    return float(d.loc[a:b, col].sum())


def main() -> None:
    bm = load_bm_daily()
    pkg = load_pkg()
    bm_last_each = bm.groupby(["mkt", "plat"])["Date"].max()
    bm_last = bm_last_each.min()
    pkg_last = pkg["Date"].max()
    bm_tot = bm.groupby("Date")[BM_NUM].sum().sort_index()
    bm_us = bm[(bm["mkt"] == "US") & (bm["plat"] == "iOS")].groupby("Date")[BM_NUM].sum().sort_index()
    print(f"BusMetrics tới {bm_last.date()} (file ngắn nhất), pkg tới {pkg_last.date()}")
    t10_start, t10_cal_end = month_range(2026, 10)
    t10_days_cal = (t10_cal_end - t10_start).days + 1               # 31
    t10_end_bm = min(bm_last, t10_cal_end)                          # 21/10
    t10_days_bm = (t10_end_bm - t10_start).days + 1                 # 21

    # --- By Country (T4-T9) de tach GB/CA/AU --------------------------------------------------
    bc_files = sorted((BM_DIR / "By Country").glob(f"{PREFIX}busMetrics_byCountry_daily_2026-*.csv"))
    bc = pd.concat([pd.read_csv(p) for p in bc_files], ignore_index=True)
    bc["Date"] = pd.to_datetime(bc["Date"])
    bc["Total User"] = num(bc["Total User"])
    bcp = pd.read_csv(BM_DIR / "By Country" / f"{PREFIX}busMetrics_byCountryPlatform_daily_2026-09.csv")
    bcp["Total User"] = num(bcp["Total User"])
    ios_share_c = {}
    for c in GB_CA_AU + ["United States"]:
        sub = bcp[bcp["Country"] == c]
        ios_share_c[c] = float(sub.loc[sub["Platform"] == "iOS", "Total User"].sum() / sub["Total User"].sum())

    # --- GA4 user moi theo nuoc x nen tang (03/09-31/10) -------------------------------------
    ga = pd.read_csv(GA4_ADHOC / f"ga4_fo_country_daily_{PRODUCT}_2026-09-03_2026-10-31.csv")
    ga["date"] = pd.to_datetime(ga["report_date"])
    ga["new_users"] = num(ga["new_users"])
    ga_day = ga.groupby("date")["new_users"].sum()

    def ga_sum(a, b, countries=None, plat=None):
        g = ga[(ga["date"] >= a) & (ga["date"] <= b)]
        if countries is not None:
            g = g[g["country"].isin(countries)]
        if plat is not None:
            g = g[g["platform"] == plat]
        return float(g["new_users"].sum())

    # ratio GB+CA+AU iOS / US iOS (GA4) cho T10 va T9 (de doi chieu)
    def r_ga4(a, b) -> float:
        return ga_sum(a, b, GB_CA_AU, "IOS") / ga_sum(a, b, ["United States"], "IOS")

    r_sep = r_ga4(pd.Timestamp("2026-09-03"), pd.Timestamp("2026-09-30"))

    # --- Tai lap T9 + T10 tu ASC + Play ------------------------------------------------------
    sales = reconstruct_sales(["2026-09", "2026-10"])
    t9a, t9b = month_range(2026, 9)

    def sales_sum(a, b):
        s = sales[(sales["date"] >= a) & (sales["date"] <= b)]
        out = {
            "re": float(s["vnd"].sum()),
            "orders": float(s["units"].sum()),
            "renew": float(s.loc[s["is_renew"], "units"].sum()),
            "new_rev": float(s.loc[~s["is_renew"], "vnd"].sum()),
            "renew_rev": float(s.loc[s["is_renew"], "vnd"].sum()),
            "year_new": float(s.loc[(~s["is_renew"]) & s["is_year"], "units"].sum()),
            "year_all": float(s.loc[s["is_year"], "units"].sum()),
            "re_us": float(s.loc[s["country"] == "US", "vnd"].sum()),
        }
        out["new"] = out["orders"] - out["renew"]
        return out

    s9 = sales_sum(t9a, t9b)
    s10 = sales_sum(t10_start, t10_cal_end)

    # --- ngay BusMetrics dang do: so voi ASC+Play (tien, don) va GA4/FO (user) ----------------
    sales_day = sales.groupby("date").agg(re=("vnd", "sum"), orders=("units", "sum"))
    cmp_day = bm_tot[["Re", "Số đơn", "User tổng", "FO"]].join(sales_day, how="inner")
    cmp_day["money_ok"] = ((cmp_day["Re"] / cmp_day["re"]).between(0.95, 1.05)) & ((cmp_day["Số đơn"] - cmp_day["orders"]).abs() <= 2)
    cmp_day["user_ok"] = cmp_day["User tổng"] >= 0.8 * cmp_day["FO"]
    bad_days = cmp_day[~(cmp_day["money_ok"] & cmp_day["user_ok"])]

    def last_ok(col: str) -> pd.Timestamp:
        """Ngay lien tiep cuoi cung (tu dau thang 10) ma cot kiem con dat."""
        d_ok = t10_start - pd.Timedelta(days=1)
        for d in pd.date_range(t10_start, t10_end_bm):
            if d in cmp_day.index and bool(cmp_day.loc[d, col]):
                d_ok = d
            else:
                break
        return d_ok

    t10_end_money = last_ok("money_ok")                       # Re, Số đơn day du tới ngày này (20/10)
    t10_end_user = last_ok("user_ok")                         # User tổng day du tới ngày này (18/10)
    r_oct_user = r_ga4(t10_start, t10_end_user)               # ti le GB+CA+AU / US (iOS) cua GA4 tren cua so user day du
    r_oct_raw = r_ga4(t10_start, t10_end_bm)
    s10_ov = sales_sum(t10_start, t10_end_money)               # phan chong day du (tien, don)
    s10_ov_raw = sales_sum(t10_start, t10_end_bm)
    s10_tail = {k: s10[k] - s10_ov_raw[k] for k in ("re", "orders", "new", "renew")}   # phan sau 21/10

    # -------------------------------------------------------------------------------------------
    # 4. BASELINE
    # -------------------------------------------------------------------------------------------
    pkg_day = pkg.groupby("Date")[["Order number", "Renew User", "Renew Rev", "IAP Revenue", "new_orders", "new_rev"]].sum()
    pkg_year = pkg[pkg["SubDuration"] == "1Y"].groupby("Date")[["Order number", "Renew User", "Renew Rev", "new_orders"]].sum()
    pkg_nonyear = pkg[pkg["SubDuration"] != "1Y"].groupby("Date")[["Renew User"]].sum()

    def baseline_row(label: str, a: pd.Timestamp, b: pd.Timestamp, kind: str, scale_to_cal: int | None = None,
                     note: str = "", user_end: pd.Timestamp | None = None) -> dict:
        """Mot ky tu BusMetrics. Tien/don lay den ngay b, user lay den ngay user_end (mac dinh = b).
        Neu scale_to_cal: moi cot quy ra thang theo so ngay cua chinh cot do."""
        ub = user_end if user_end is not None else b
        sl_m, sl_u = bm_tot.loc[a:b], bm_tot.loc[a:ub]
        days_m, days_u = int(sl_m.index.nunique()), int(sl_u.index.nunique())
        cal_days = (b - a).days + 1
        k_m = (scale_to_cal / days_m) if scale_to_cal else 1.0           # he so quy thang cho tien/don
        k_u = (scale_to_cal / days_u) if scale_to_cal else 1.0           # he so quy thang cho user
        us_m, us_u = bm_us.loc[a:b], bm_us.loc[a:ub]
        r: dict = {"loai_dong": kind, "ky": label, "tu_ngay": a.date().isoformat(),
                   "den_ngay": b.date().isoformat() if ub == b else f"{b.date().isoformat()} (user tới {ub.date().isoformat()})",
                   "so_ngay_du_lieu": days_m, "so_ngay_ky": scale_to_cal or cal_days}
        re_, iap, admob, orders = (float(sl_m[c].sum()) for c in ("Re", "IAP", "Admob", "Số đơn"))
        user, newu = float(sl_u["User tổng"].sum()), float(sl_u["New User Tổng"].sum())
        ads_u, org_u = float(sl_u["User Ads"].sum()), float(sl_u["User Organic"].sum())
        # don gia han / don moi theo pkg (tren so ngay pkg phu duoc; ngoai do ngoai suy theo ngay)
        pa, pb = a, min(b, pkg_last)
        pk_days = int(pkg_day.loc[pa:pb].index.nunique())
        renew_cov = float(pkg_day.loc[pa:pb, "Renew User"].sum()) / pk_days * days_m
        renew_rev_cov = float(pkg_day.loc[pa:pb, "Renew Rev"].sum()) / pk_days * days_m
        new_orders = orders - renew_cov
        new_rev = iap - renew_rev_cov
        # user dung tep (tren cua so user)
        us_user = float(us_u["User tổng"].sum())
        if b <= pd.Timestamp("2026-09-30"):
            bcm = bc[(bc["Date"] >= a) & (bc["Date"] <= ub)]
            cov_days = int(bcm["Date"].nunique())
            est = sum(float(bcm.loc[bcm["Country"] == c, "Total User"].sum()) * ios_share_c[c] for c in GB_CA_AU)
            gbcaau = est * days_u / cov_days
            how = "By Country x tỉ lệ iOS tháng 9"
        else:
            gbcaau = us_user * r_ga4(a, ub)
            how = "US iOS BusMetrics x tỉ lệ GB+CA+AU/US iOS của GA4 cùng cửa sổ"
        dung_tep = us_user + gbcaau
        for kx, v, kk in (("Re", re_, k_m), ("IAP", iap, k_m), ("Admob", admob, k_m), ("Số đơn", orders, k_m),
                          ("đơn mới", new_orders, k_m), ("đơn gia hạn", renew_cov, k_m), ("User tổng", user, k_u),
                          ("New User Tổng", newu, k_u), ("User Ads", ads_u, k_u), ("User Organic", org_u, k_u),
                          ("user đúng tệp", dung_tep, k_u), ("Re US iOS", float(us_m["Re"].sum()), k_m),
                          ("Số đơn US iOS", float(us_m["Số đơn"].sum()), k_m)):
            r[kx] = v * kk
        # ti le: (don/ngay) / (user/ngay) -> bang don quy thang / user quy thang
        r["%CR_Tổng"] = (orders / days_m) / (user / days_u)
        r["CR đơn mới"] = (new_orders / days_m) / (newu / days_u)
        r["CR đơn mới (÷ User tổng)"] = (new_orders / days_m) / (user / days_u)
        r["ARPPU"] = iap / orders
        r["ARPPU đơn mới"] = new_rev / new_orders
        r["tỉ trọng Re US iOS"] = float(us_m["Re"].sum()) / re_
        r["tỉ trọng user đúng tệp"] = dung_tep / user
        r["tỉ trọng User Ads"] = ads_u / user
        r["_cach_tach_GB_CA_AU"] = how
        r["_pkg_ngay_phu"] = pk_days
        r["ghi_chu"] = note
        return r

    sep_note = ""
    sep_bad = [d.date() for d in bad_days.index if d.month == 9]
    if sep_bad:
        sep_note = (f"User tổng thiếu ở {', '.join(d.strftime('%d/%m') for d in sep_bad)} "
                    f"(BusMetrics ghi User tổng = {', '.join(vn(float(bm_tot.loc[pd.Timestamp(d), 'User tổng'])) for d in sep_bad)} "
                    f"trong khi FO = {', '.join(vn(float(bm_tot.loc[pd.Timestamp(d), 'FO'])) for d in sep_bad)}); giữ nguyên số để khớp Plan Q4")
    base_rows = []
    for (y, m) in BASE_MONTHS:
        a, b = month_range(y, m)
        row = baseline_row(f"T{m}/{y}", a, b, "thang_day_du", None,
                           "BusMetrics tháng đủ" + ("; " + sep_note if (m == 9 and sep_note) else ""))
        assert row["so_ngay_du_lieu"] == row["so_ngay_ky"], f"BusMetrics thiếu ngày ở T{m}"
        base_rows.append(row)
    # (1) dung yeu cau: BusMetrics 1-21/10 nguyen trang quy thang
    row_t10_bm = baseline_row("T10/2026_BM_1-21_quy_thang", t10_start, t10_end_bm, "thang_quy_doi_BM_nguyen_trang", t10_days_cal,
                              f"BusMetrics 1-{t10_end_bm.day}/10 NGUYÊN TRẠNG quy tháng 31 ngày; CHƯA hiệu chỉnh: "
                              f"ngày {t10_end_bm.day}/10 dở dang và User tổng các ngày sau {t10_end_user.day}/10 chưa đủ (xem dòng đối chiếu); "
                              f"đơn gia hạn ngoại suy từ pkg tới {pkg_last.day}/{pkg_last.month}; "
                              f"User Ads/Organic/tỉ trọng User Ads chỉ phản ánh đầu tháng, thấp hơn báo cáo UA tháng 10 (User Ads {vn(UA_CHECK['user_ads_t10'])}): xem dòng T10/2026_tron_thang")
    # (2) hieu chinh: chi dung ngay day du (tien/don den ngay money, user den ngay user)
    row_t10_bm_ok = baseline_row("T10/2026_BM_ngay_day_du_quy_thang", t10_start, t10_end_money, "thang_quy_doi_BM_hieu_chinh",
                                 t10_days_cal,
                                 f"BusMetrics chỉ lấy ngày đầy đủ: Re/Số đơn 1-{t10_end_money.day}/10 (khớp ASC+Play từng ngày), "
                                 f"User 1-{t10_end_user.day}/10; mỗi cột quy tháng theo số ngày của chính cột đó; "
                                 f"User Ads/Organic/tỉ trọng User Ads chỉ phản ánh {t10_end_user.day} ngày đầu tháng, thấp hơn báo cáo UA tháng 10 (User Ads {vn(UA_CHECK['user_ads_t10'])}): xem dòng T10/2026_tron_thang",
                                 user_end=t10_end_user)

    # --- T10 tron thang (ASC + Play + GA4) --------------------------------------------------
    ga_user_oct = ga_sum(t10_start, t10_cal_end)
    ga_dung_tep_oct = ga_sum(t10_start, t10_cal_end, TARGET_COUNTRIES, "IOS")
    ads_share_bm_t10 = row_t10_bm_ok["tỉ trọng User Ads"]          # BusMetrics 1-18/10: chi la mau dau thang, KHONG dung lam T10
    # User Ads / Organic T10 tron thang = so cua bao cao UA thang 10 (cung cach dem User Ads voi BusMetrics T4-T9: T9 lech ~1,7%)
    user_ads_t10 = float(UA_CHECK["user_ads_t10"])
    user_org_t10 = ga_user_oct - user_ads_t10                       # = User Organic 13.725 cua bao cao UA (kiem o duoi)
    ads_share_t10 = user_ads_t10 / ga_user_oct
    # User Ads theo ngay cua BusMetrics: dau thang (1-18/10) so voi cac ngay cuoi cung (de giai thich vi sao 14,3% khong dai dien ca thang)
    ads_day_early = float(bm_tot.loc[t10_start:t10_end_user, "User Ads"].mean())
    ads_day_late = {d_.strftime("%d/%m"): float(bm_tot.loc[d_, "User Ads"])
                    for d_ in pd.date_range(t10_end_user + pd.Timedelta(days=1), t10_end_bm)}
    ads_late_txt = ", ".join(f"{k_}: {vn(v_)}" for k_, v_ in ads_day_late.items())
    t10f = {
        "loai_dong": "thang_day_du_ASC_Play_GA4", "ky": "T10/2026_tron_thang", "tu_ngay": t10_start.date().isoformat(),
        "den_ngay": t10_cal_end.date().isoformat(), "so_ngay_du_lieu": t10_days_cal, "so_ngay_ky": t10_days_cal,
        "Re": s10["re"], "IAP": s10["re"], "Admob": np.nan, "Số đơn": s10["orders"], "đơn mới": s10["new"],
        "đơn gia hạn": s10["renew"], "User tổng": ga_user_oct, "New User Tổng": ga_user_oct,
        "User Ads": user_ads_t10, "User Organic": user_org_t10,
        "user đúng tệp": ga_dung_tep_oct, "Re US iOS": np.nan, "Số đơn US iOS": np.nan,
        "%CR_Tổng": s10["orders"] / ga_user_oct, "CR đơn mới": s10["new"] / ga_user_oct,
        "CR đơn mới (÷ User tổng)": s10["new"] / ga_user_oct,
        "ARPPU": s10["re"] / s10["orders"], "ARPPU đơn mới": s10["new_rev"] / s10["new"],
        "tỉ trọng Re US iOS": np.nan, "tỉ trọng user đúng tệp": ga_dung_tep_oct / ga_user_oct,
        "tỉ trọng User Ads": ads_share_t10,
        "_cach_tach_GB_CA_AU": "GA4 user mới iOS ở US+GB+CA+AU (trực tiếp)", "_pkg_ngay_phu": np.nan,
        "ghi_chu": "Re = ASC Developer Proceeds + Google Play Item Price x 0,85, quy VND theo tỷ giá ngày, đã trừ hoàn tiền (không gồm Admob); "
                   "Số đơn = Units ASC (net hoàn tiền) + đơn Play; User tổng = user mới GA4 (first_open), khác nguồn đếm với "
                   f"User tổng BusMetrics; User Ads {vn(user_ads_t10)} ({pct(ads_share_t10,1)}) và User Organic {vn(user_org_t10)} lấy nguyên số báo cáo UA tháng 10 "
                   f"({UA_REPORT_SRC.split(' (')[0]} §1.1, §2.1; mức tin T1 bản ghi); cùng cách đếm User Ads với BusMetrics T4-T9: "
                   f"T9 BusMetrics {vn(base_rows[5]['User Ads'])} so với báo cáo UA {vn(UA_CHECK['user_ads_t9'])} (chênh {pct(abs(base_rows[5]['User Ads']-UA_CHECK['user_ads_t9'])/base_rows[5]['User Ads'],1)} so với số BusMetrics; mới đối soát được 1 tháng). "
                   f"Không dùng tỉ trọng {pct(ads_share_bm_t10,1)} của BusMetrics 1-{t10_end_user.day}/10: đó là mẫu {t10_end_user.day} ngày đầu tháng "
                   f"(User Ads BusMetrics trung bình {vn(ads_day_early)}/ngày), trước đợt tăng cuối tháng: {ads_late_txt} (User tổng các ngày này chưa đủ nên chỉ để tham khảo); "
                   f"báo cáo UA ghi camp AppLovin 19/10, TikTok 21/10 và 26/10 (trùng thời điểm, chưa kết luận nhân quả)",
    }

    # --- doi chieu tren phan chong ------------------------------------------------------------
    def bm_sum(col, a, b):
        return float(bm_tot.loc[a:b, col].sum())

    ov_bm = {"Re": bm_sum("Re", t10_start, t10_end_money), "Số đơn": bm_sum("Số đơn", t10_start, t10_end_money),
             "User tổng": bm_sum("User tổng", t10_start, t10_end_user), "FO": bm_sum("FO", t10_start, t10_end_user),
             "user đúng tệp": float(bm_us.loc[t10_start:t10_end_user, "User tổng"].sum() * (1 + r_oct_user))}
    ov_new = {"Re": s10_ov["re"], "Số đơn": s10_ov["orders"], "User tổng": ga_sum(t10_start, t10_end_user),
              "FO": ga_sum(t10_start, t10_end_user), "user đúng tệp": ga_sum(t10_start, t10_end_user, TARGET_COUNTRIES, "IOS")}
    dev = {k: ov_new[k] / ov_bm[k] - 1 for k in ov_bm}
    # doi chieu nguyen trang 1-21 (de thay van de du lieu)
    raw_bm = {"Re": bm_sum("Re", t10_start, t10_end_bm), "Số đơn": bm_sum("Số đơn", t10_start, t10_end_bm),
              "User tổng": bm_sum("User tổng", t10_start, t10_end_bm)}
    raw_new = {"Re": s10_ov_raw["re"], "Số đơn": s10_ov_raw["orders"], "User tổng": ga_sum(t10_start, t10_end_bm)}
    dev_raw = {k: raw_new[k] / raw_bm[k] - 1 for k in raw_bm}
    gate_pass = abs(dev["Re"]) <= GATE_PCT and abs(dev["Số đơn"]) <= GATE_PCT
    ov_rows = []

    def ov_row(tag, d_, a, b_money, b_user, note):
        return {"loai_dong": "doi_chieu_phan_chong", "ky": tag, "tu_ngay": a.date().isoformat(),
                "den_ngay": f"{b_money.date().isoformat()} (user tới {b_user.date().isoformat()})",
                "so_ngay_du_lieu": (b_money - a).days + 1, "so_ngay_ky": (b_money - a).days + 1,
                "Re": d_["Re"], "Số đơn": d_["Số đơn"], "User tổng": d_["User tổng"], "user đúng tệp": d_.get("user đúng tệp"),
                "ghi_chu": note}

    ov_rows.append(ov_row("ngày đầy đủ: BusMetrics", ov_bm, t10_start, t10_end_money, t10_end_user,
                          "Tiền và đơn tới ngày đầy đủ cuối cùng của BusMetrics, User tới ngày User còn đủ"))
    ov_rows.append(ov_row("ngày đầy đủ: ASC+Play+GA4", ov_new, t10_start, t10_end_money, t10_end_user,
                          "User = user mới GA4 (first_open)"))
    ov_rows.append(ov_row("ngày đầy đủ: chênh lệch % (ASC+Play+GA4 so với BM)",
                          {k: dev[k] * 100 for k in ("Re", "Số đơn", "User tổng", "user đúng tệp")}, t10_start, t10_end_money, t10_end_user,
                          f"Ngưỡng chọn mốc {GATE_PCT*100:.0f}% áp cho Re và Số đơn (đo tiền và đơn cùng cách đếm). "
                          f"User: GA4 first_open với BusMetrics New User + Returning là hai cách đếm, tỉ lệ giữa chúng đổi theo cửa sổ"))
    ov_rows.append(ov_row(f"nguyên trạng 1-{t10_end_bm.day}/10: BusMetrics", raw_bm, t10_start, t10_end_bm, t10_end_bm,
                          f"Ngày {t10_end_bm.day}/10 dở dang: Re {vn(float(bm_tot.loc[t10_end_bm,'Re']))} và {vn(float(bm_tot.loc[t10_end_bm,'Số đơn']))} đơn "
                          f"so với ASC+Play {vn(float(sales_day.loc[t10_end_bm,'re']))} và {vn(float(sales_day.loc[t10_end_bm,'orders']))} đơn"))
    ov_rows.append(ov_row(f"nguyên trạng 1-{t10_end_bm.day}/10: ASC+Play+GA4", raw_new, t10_start, t10_end_bm, t10_end_bm, ""))
    ov_rows.append(ov_row(f"nguyên trạng 1-{t10_end_bm.day}/10: chênh lệch %", {k: dev_raw[k] * 100 for k in dev_raw}, t10_start, t10_end_bm, t10_end_bm,
                          "Chênh lệch này đến từ ngày dở dang của BusMetrics, không phải từ ASC/Play"))
    dev_fo = ov_new["FO"] / ov_bm["FO"] - 1

    # --- chon moc -------------------------------------------------------------------------------
    scen_rows = {"T10_tron_thang": t10f, "T10_BM_1-21_quy_thang": row_t10_bm, "T10_BM_ngay_day_du_quy_thang": row_t10_bm_ok}
    if gate_pass:
        default_name = "T10_tron_thang"
        alt_name = "T10_BM_1-21_quy_thang"
        reason = (f"Bản trọn tháng (ASC+Play+GA4) khớp BusMetrics trên ngày đầy đủ (1-{t10_end_money.day}/10): Re {pct(dev['Re'],2)}, "
                  f"Số đơn {pct(dev['Số đơn'],2)} (trong ngưỡng {GATE_PCT*100:.0f}%), nên lấy làm mốc mặc định. "
                  f"Lệch 5-6% ở bản BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng là do ngày {t10_end_bm.day}/10 dở dang "
                  f"(1 đơn, {vn(float(bm_tot.loc[t10_end_bm,'Re']))} VND so với {vn(float(sales_day.loc[t10_end_bm,'orders']),0)} đơn, {vn(float(sales_day.loc[t10_end_bm,'re']))} VND của ASC+Play).")
    else:
        default_name = "T10_BM_ngay_day_du_quy_thang"
        alt_name = "T10_tron_thang"
        reason = (f"Bản trọn tháng lệch BusMetrics ngày đầy đủ quá ngưỡng {GATE_PCT*100:.0f}% (Re {pct(dev['Re'],2)}, "
                  f"Số đơn {pct(dev['Số đơn'],2)}), nên lấy BusMetrics ngày đầy đủ quy tháng làm mốc mặc định.")
    default_row = scen_rows[default_name]
    alt_row = scen_rows[alt_name]

    # --- thong ke min/trung vi/max T4-T10 (T10 = ban mac dinh) --------------------------------
    series_rows = base_rows + [default_row]
    series_df = pd.DataFrame(series_rows)
    metrics_add = ["Re", "IAP", "Số đơn", "đơn mới", "đơn gia hạn", "User tổng", "User Ads", "User Organic", "user đúng tệp"]
    metrics_ratio = ["%CR_Tổng", "CR đơn mới", "CR đơn mới (÷ User tổng)", "ARPPU", "ARPPU đơn mới"]
    stat_rows = []
    for tag, fn in (("min", np.nanmin), ("trung_vi", np.nanmedian), ("max", np.nanmax)):
        r = {"loai_dong": "thong_ke_T4_T10", "ky": tag, "tu_ngay": "2026-04-01", "den_ngay": "2026-10-31",
             "so_ngay_du_lieu": np.nan, "so_ngay_ky": np.nan,
             "ghi_chu": f"{tag} của 7 tháng T4..T10 (T10 = {default_name}); giá trị theo tháng"}
        for m_ in metrics_add + metrics_ratio:
            r[m_] = float(fn(series_df[m_].astype(float)))
        stat_rows.append(r)

    # cot tren moi ngay
    all_rows = base_rows + [row_t10_bm, row_t10_bm_ok, t10f] + ov_rows + stat_rows
    base_df = pd.DataFrame(all_rows)
    for src, dst in (("Re", "Re/ngày"), ("Số đơn", "Số đơn/ngày"), ("User tổng", "User tổng/ngày"), ("đơn mới", "đơn mới/ngày")):
        base_df[dst] = np.where(base_df["loai_dong"].isin(["thang_day_du", "thang_quy_doi_BM_nguyen_trang", "thang_quy_doi_BM_hieu_chinh", "thang_day_du_ASC_Play_GA4"]),
                                base_df[src] / base_df["so_ngay_ky"], np.nan)
    cols_order = ["loai_dong", "ky", "tu_ngay", "den_ngay", "so_ngay_du_lieu", "so_ngay_ky", "Re", "IAP", "Admob", "Số đơn",
                  "đơn mới", "đơn gia hạn", "User tổng", "New User Tổng", "User Ads", "User Organic",
                  "user đúng tệp", "%CR_Tổng", "CR đơn mới", "CR đơn mới (÷ User tổng)", "ARPPU", "ARPPU đơn mới", "Re/ngày", "Số đơn/ngày",
                  "User tổng/ngày", "đơn mới/ngày", "Re US iOS", "tỉ trọng Re US iOS", "Số đơn US iOS",
                  "tỉ trọng user đúng tệp", "tỉ trọng User Ads", "_cach_tach_GB_CA_AU", "_pkg_ngay_phu", "ghi_chu"]
    base_df = base_df.reindex(columns=cols_order)
    base_df.rename(columns={"user đúng tệp": "user đúng tệp (US+GB+CA+AU iOS)",
                            "CR đơn mới": "CR đơn mới (÷ New User Tổng)",
                            "_cach_tach_GB_CA_AU": "cách tách GB/CA/AU", "_pkg_ngay_phu": "ngày pkg phủ"}, inplace=True)

    # check dinh danh tung thang baseline: User x CR x ARPPU = Re - Admob (chinh xac) va chenh lech so voi Re
    for r in base_rows + [row_t10_bm, row_t10_bm_ok]:
        iap_chk = r["User tổng"] * r["%CR_Tổng"] * r["ARPPU"]
        assert abs(iap_chk / r["IAP"] - 1) < 1e-9, f"Định danh lệch ở {r['ky']}"
    gaps = {r["ky"]: (r["Re"] - r["User tổng"] * r["%CR_Tổng"] * r["ARPPU"]) / r["Re"] for r in base_rows + [row_t10_bm, row_t10_bm_ok]}
    check("Baseline: User x CR_Tổng x ARPPU = Re - Admob (chính xác từng tháng)", True,
          "; ".join(f"{k} Admob={pct(v,2)} Re" for k, v in gaps.items()))

    # kiem tai lap
    check("T9: Re tái lập từ ASC+Play khớp báo cáo UA", abs(s9["re"] / UA_CHECK["re_t9"] - 1) < 0.005,
          f"tái lập {vn(s9['re'])} so với {vn(UA_CHECK['re_t9'])} ({pct(s9['re']/UA_CHECK['re_t9']-1,3)})")
    check("T9: Re ASC+Play khớp BusMetrics T9 (<= 3%)", abs(s9["re"] / base_rows[5]["Re"] - 1) <= GATE_PCT,
          f"ASC+Play {vn(s9['re'])} so với BM {vn(base_rows[5]['Re'])} ({pct(s9['re']/base_rows[5]['Re']-1,2)})")
    check("T9: Số đơn ASC+Play = Số đơn BusMetrics", abs(s9["orders"] - base_rows[5]["Số đơn"]) <= 1,
          f"ASC+Play {vn(s9['orders'])} so với BM {vn(base_rows[5]['Số đơn'])}")
    check("T10: Re tái lập khớp báo cáo UA tháng 10 (<= 0,5%)", abs(s10["re"] / UA_CHECK["re_t10"] - 1) <= 0.005,
          f"tái lập {vn(s10['re'])} so với {vn(UA_CHECK['re_t10'])} ({pct(s10['re']/UA_CHECK['re_t10']-1,3)})")
    check("T10: User tổng GA4 = 17.990", abs(ga_user_oct - UA_CHECK["user_t10"]) < 1,
          f"GA4 first_open tháng 10 = {vn(ga_user_oct)}")
    check("T10 trọn tháng: User Ads / User Organic của baseline = số báo cáo UA tháng 10 (4.265 / 13.725)",
          abs(t10f["User Ads"] - UA_CHECK["user_ads_t10"]) < 0.5 and abs(t10f["User Organic"] - UA_CHECK["user_org_t10"]) < 0.5
          and abs(t10f["User Ads"] + t10f["User Organic"] - t10f["User tổng"]) < 1e-6,
          f"User Ads {vn(t10f['User Ads'])} + User Organic {vn(t10f['User Organic'])} = User tổng {vn(t10f['User tổng'])}; tỉ trọng User Ads {pct(t10f['tỉ trọng User Ads'],1)}")
    dev_ads_t9 = abs(base_rows[5]["User Ads"] - UA_CHECK["user_ads_t9"]) / base_rows[5]["User Ads"]
    check("T9: User Ads BusMetrics cùng cách đếm với báo cáo UA (<= 3%)", dev_ads_t9 <= 0.03,
          f"BusMetrics {vn(base_rows[5]['User Ads'])} so với báo cáo UA {vn(UA_CHECK['user_ads_t9'])}: chênh {vn(base_rows[5]['User Ads']-UA_CHECK['user_ads_t9'])} = {pct(dev_ads_t9,1)} số BusMetrics (mới đối soát được 1 tháng)")
    check(f"Chọn mốc: bản trọn tháng lệch BusMetrics ngày đầy đủ (1-{t10_end_money.day}/10) <= 3% (Re và Số đơn)", gate_pass,
          f"Re {pct(dev['Re'],2)}, Số đơn {pct(dev['Số đơn'],2)}; User tổng (tới {t10_end_user.day}/10) {pct(dev['User tổng'],2)} là hai cách đếm khác nhau; "
          f"nguyên trạng 1-{t10_end_bm.day}/10: Re {pct(dev_raw['Re'],2)}, Số đơn {pct(dev_raw['Số đơn'],2)} (do ngày {t10_end_bm.day}/10 dở dang)")
    daily_gap = (cmp_day.loc[t10_start:t10_end_money, "Re"] / cmp_day.loc[t10_start:t10_end_money, "re"] - 1).abs().max()
    check("ASC+Play khớp BusMetrics từng ngày (Re <= 1%, Số đơn bằng nhau) trên ngày đầy đủ", daily_gap <= 0.01 and
          int((cmp_day.loc[t10_start:t10_end_money, "Số đơn"] - cmp_day.loc[t10_start:t10_end_money, "orders"]).abs().max()) == 0,
          f"lệch Re lớn nhất theo ngày {pct(daily_gap,2)} trong 1-{t10_end_money.day}/10")

    # -------------------------------------------------------------------------------------------
    # 5. THAM SO KE HOACH TU DU LIEU
    # -------------------------------------------------------------------------------------------
    # don gia han thang/tuan moi ngay (khong tinh goi nam), tu T8 den het du lieu pkg
    w_a = pd.Timestamp(RENEW_RATE_WINDOW[0])
    w_b = pkg_last
    renew_nonyear_per_day = float(pkg_nonyear.loc[w_a:w_b, "Renew User"].sum()) / int(pkg_day.loc[w_a:w_b].index.nunique())
    pkg_wk = pkg[pkg["SubDuration"] == "7D"].groupby("Date")["Renew User"].sum()

    def _renew_per_day(series: pd.Series, m: int) -> float:
        idx = pkg_day.index[(pkg_day.index.year == 2026) & (pkg_day.index.month == m)]
        return float(series.reindex(idx).fillna(0).sum() / len(idx))

    wk_ren_day = {m: _renew_per_day(pkg_wk, m) for m in (7, 8, 9, 10)}                       # gia han goi tuan / ngay theo thang
    nonyear_ren_day = {m: _renew_per_day(pkg_nonyear["Renew User"], m) for m in (7, 8, 9, 10)}  # gia han thang + tuan / ngay
    # don goi nam moi theo thang mua 2026 (don den han gia han nam 2027)
    pkg["ym"] = pkg["Date"].dt.to_period("M")
    yr = pkg[pkg["SubDuration"] == "1Y"].groupby("ym")["new_orders"].sum()
    yearly_new_2026 = {int(p.month): float(v) for p, v in yr.items() if p.year == 2026}
    yearly_h1 = sum(yearly_new_2026.get(m, 0.0) for m in range(1, 7))
    check("Đơn gói năm mới H1/2026 = 337 (T1 18, T2 31, T3 80, T4 51, T5 65, T6 92)", abs(yearly_h1 - LEADER_CHECK["yearly_new_h1_2026"]) < 0.5,
          "tính được " + ", ".join(f"T{m} {int(yearly_new_2026.get(m,0))}" for m in range(1, 7)) + f" = {int(yearly_h1)}")
    # gia 1 luot gia han goi nam (VND net): Renew Rev / Renew User cua SubDuration 1Y
    y_ren_orders = float(pkg_year["Renew User"].sum())
    y_ren_rev = float(pkg_year["Renew Rev"].sum())
    yearly_renew_price = y_ren_rev / y_ren_orders
    # doi chieu bang ASC+Play T9-T10
    ren_year_asc = sales[(sales["is_renew"]) & (sales["is_year"])]
    asc_year_price = float(ren_year_asc["vnd"].sum() / ren_year_asc["units"].sum())
    us_yr = ren_year_asc[(ren_year_asc["src"] == "ASC") & (ren_year_asc["country"] == "US")]
    us_year_vnd = float(us_yr["vnd"].sum() / us_yr["units"].sum())
    us_year_usd = float(us_yr["ext"].sum() / us_yr["units"].sum())
    us_year_n = float(us_yr["units"].sum())

    # --- co cau goi va TRAN ARPPU theo gia hien tai (Sales Package Structure) ---------------------------
    def pkg_period(a: pd.Timestamp, b: pd.Timestamp) -> dict:
        """Doanh thu IAP / don theo goi: 1Y (goi nam) va cac goi con lai (1M, 7D); tinh tren `Order number` va `IAP Revenue`."""
        s = pkg[(pkg["Date"] >= a) & (pkg["Date"] <= b)]
        y, n_ = s[s["SubDuration"] == "1Y"], s[s["SubDuration"] != "1Y"]
        o, rv = float(s["Order number"].sum()), float(s["IAP Revenue"].sum())
        yo, yr_ = float(y["Order number"].sum()), float(y["IAP Revenue"].sum())
        no, nr = float(n_["Order number"].sum()), float(n_["IAP Revenue"].sum())
        wko = float(s.loc[s["SubDuration"] == "7D", "Order number"].sum())
        out = {"orders": o, "rev": rv, "arppu": rv / o, "y_orders": yo, "n_orders": no, "y_share": yo / o,
               "a_y": yr_ / yo, "a_n": nr / no, "wk_orders": wko, "wk_share_non_y": wko / no, "days": int(s["Date"].nunique())}
        so = s[s["SKU"] == "artasy_sub_yearly_offer"]
        out["offer_orders"] = float(so["Order number"].sum())
        out["a_offer"] = float(so["IAP Revenue"].sum() / so["Order number"].sum()) if out["offer_orders"] > 0 else float("nan")
        return out

    pk4 = pkg_period(pd.Timestamp("2026-04-01"), pd.Timestamp("2026-04-30"))
    pk10 = pkg_period(t10_start, pkg_last)
    pk_month = {}                                              # T4..T10: co cau goi tung thang (T10 = 1 .. ngay cuoi cua pkg)
    for m_ in range(4, 10):
        a_, b_ = month_range(2026, m_)
        pk_month[m_] = pkg_period(a_, b_)
    pk_month[10] = pk10
    y_share_series = [pk_month[m_]["y_share"] for m_ in range(4, 11)]
    n_up_steps = sum(1 for i_ in range(1, len(y_share_series)) if y_share_series[i_] > y_share_series[i_ - 1])
    UP_TXT = (f"tỉ trọng gói năm trong đơn tăng ở {n_up_steps}/{len(y_share_series) - 1} bước tháng liền kề T4->T10 "
              f"({' -> '.join(pct(v_, 1) for v_ in y_share_series)})")
    ARPPU_CEIL = pk10["a_y"]                                   # ARPPU neu 100% don la goi nam, gia/don thuc ban T10
    s0_, s1_ = pk4["y_share"], pk10["y_share"]
    d_arppu_pk = pk10["arppu"] - pk4["arppu"]
    mix_at_t4_price = (s1_ - s0_) * (pk4["a_y"] - pk4["a_n"])           # co cau doi, gia/don giu o muc T4
    price_at_t10_mix = s1_ * (pk10["a_y"] - pk4["a_y"]) + (1 - s1_) * (pk10["a_n"] - pk4["a_n"])
    mix_at_t10_price = (s1_ - s0_) * (pk10["a_y"] - pk10["a_n"])        # co cau doi, gia/don o muc T10
    price_at_t4_mix = s0_ * (pk10["a_y"] - pk4["a_y"]) + (1 - s0_) * (pk10["a_n"] - pk4["a_n"])
    mix_mid, price_mid = (mix_at_t4_price + mix_at_t10_price) / 2, (price_at_t10_mix + price_at_t4_mix) / 2
    assert abs(mix_at_t4_price + price_at_t10_mix - d_arppu_pk) < 1 and abs(mix_at_t10_price + price_at_t4_mix - d_arppu_pk) < 1, "Tách cơ cấu/giá không cộng đủ"
    arppu_at_share = {sh_: sh_ * pk10["a_y"] + (1 - sh_) * pk10["a_n"] for sh_ in (0.50, 0.75, 1.00)}
    assert abs(arppu_at_share[1.00] - ARPPU_CEIL) < 1e-6
    CEIL_TXT = (f"trần ARPPU theo giá hiện tại = {vn(ARPPU_CEIL)} (doanh thu/đơn của gói năm T10, pkg 1-{pkg_last.day}/10; "
                f"gói năm 'offer' {vn(pk10['a_offer'])}); ARPPU {vn(arppu_at_share[0.50])} nếu gói năm 50% đơn, {vn(arppu_at_share[0.75])} nếu 75%, {vn(ARPPU_CEIL)} nếu 100%")

    # ty trong Ads thuc te T7-T10 = T7-T9 BusMetrics (bo ngay User tong dang do 29-30/09) + T10 TRON THANG theo bao cao UA (4.265 / 17.990).
    # KHONG dung BusMetrics 1-18/10 (14,3%): mau dau thang, truoc dot tang quang cao cuoi thang.
    t7_t9 = base_rows[3:6]                                                     # T7, T8, T9 (thang day du cua baseline_2026.csv)
    ads_t7_t9_bm, user_t7_t9_bm = float(sum(r["User Ads"] for r in t7_t9)), float(sum(r["User tổng"] for r in t7_t9))
    ads_actual_share = (ads_t7_t9_bm + user_ads_t10) / (user_t7_t9_bm + ga_user_oct)
    ads_share_month = {f"T{4 + 3 + i_}": float(r["tỉ trọng User Ads"]) for i_, r in enumerate(t7_t9)}   # ti trong User Ads tung thang (de nhin xu huong)
    ads_share_month["T10"] = ads_share_t10
    ads_share_kpi = [KPI_USER_ADS[i] / KPI_USER[i] for i in range(6)]
    ADS_ACTUAL_NOTE = ("T7-T9 BusMetrics (tháng đủ, như baseline_2026.csv) + T10 trọn tháng theo báo cáo UA tháng 10 (4.265/17.990); "
                       "tháng: " + ", ".join(f"{k_} {pct(v_,1)}" for k_, v_ in ads_share_month.items())
                       + f"; không dùng BusMetrics 1-{t10_end_user.day}/10 ({pct(ads_share_bm_t10,1)}, mẫu đầu tháng lúc quảng cáo chưa tăng)")

    # -------------------------------------------------------------------------------------------
    # 6. KE HOACH H1/2027
    # -------------------------------------------------------------------------------------------
    def make_moc(row: dict, name: str) -> dict:
        days = row["so_ngay_ky"]
        return {"name": name, "re": float(row["Re"]), "iap": float(row["IAP"]), "orders": float(row["Số đơn"]),
                "new_orders": float(row["đơn mới"]), "renew_orders": float(row["đơn gia hạn"]),
                "user": float(row["User tổng"]), "dung_tep": float(row["user đúng tệp"]), "cr": float(row["%CR_Tổng"]),
                "arppu": float(row["ARPPU"]), "days": int(days), "admob_share": (1 - float(row["IAP"]) / float(row["Re"]))}

    moc_all = {nm: make_moc(row, nm) for nm, row in scen_rows.items()}
    moc_default = moc_all[default_name]
    moc_alt = moc_all[alt_name]
    # Re/ngay T4 (BM) de tinh CAGR
    re_day_t4 = base_rows[0]["Re"] / base_rows[0]["so_ngay_ky"]
    base_idx = {1: 0}                                                          # chi so thang: T4 = 0 ... T10 = 6
    t10_idx = 6

    def series_day(moc: dict) -> list[dict]:
        """Chuoi 7 thang T4..T10 (T10 = moc) tinh theo ngay: Re, User, %CR_Tong, ARPPU, So don."""
        out = [{"re": r["Re"] / r["so_ngay_ky"], "user": r["User tổng"] / r["so_ngay_ky"], "cr": r["%CR_Tổng"],
                "arppu": r["ARPPU"], "orders": r["Số đơn"] / r["so_ngay_ky"]} for r in base_rows]
        out.append({"re": moc["re"] / moc["days"], "user": moc["user"] / moc["days"], "cr": moc["cr"],
                    "arppu": moc["arppu"], "orders": moc["orders"] / moc["days"]})
        return out

    def floors(moc: dict) -> dict:
        re_day_t10 = moc["re"] / moc["days"]
        g = (re_day_t10 / re_day_t4) ** (1 / t10_idx) - 1
        # hoi quy log-tuyen tinh Re/ngay theo thang T4..T10 (T10 = moc)
        ys = [math.log(r["Re"] / r["so_ngay_ky"]) for r in base_rows] + [math.log(re_day_t10)]
        xs = list(range(0, 7))
        slope, intercept = np.polyfit(xs, ys, 1)
        out = {"g": g, "re_day_t10": re_day_t10, "slope": slope, "intercept": intercept, "g_trend": math.exp(slope) - 1}
        # buoc nhay T10: CAGR chi T4->T9 va boi so Re/ngay T9->T10
        sd = series_day(moc)
        out["g_t4_t9"] = (sd[5]["re"] / sd[0]["re"]) ** (1 / 5) - 1
        out["jump_t9_t10"] = sd[6]["re"] / sd[5]["re"]
        # hoi quy log tung nhan to (IAP/ngay = User/ngay x %CR_Tong x ARPPU nen 3 he so cong dung bang he so cua IAP/ngay)
        for key in ("user", "cr", "arppu", "orders"):
            sl, ic = np.polyfit(xs, [math.log(r[key]) for r in sd], 1)
            out["sl_" + key], out["ic_" + key], out["gm_" + key] = float(sl), float(ic), math.exp(float(sl)) - 1
        s3 = out["sl_user"] + out["sl_cr"] + out["sl_arppu"]
        out["arppu_share_slope"] = out["sl_arppu"] / s3
        out["user_share_slope"] = out["sl_user"] / s3
        out["cr_share_slope"] = out["sl_cr"] / s3
        return out

    # nhan cot: chi duong ARPPU PHANG moi la SAN. Cac duong co ARPPU tang chi la "da ngoai suy tham khao":
    # khong dat duoc neu giu gia vi ARPPU vuot tran goi nam (ARPPU_CEIL), nen khong goi la san.
    _fl_chk = {nm: floors(m_) for nm, m_ in moc_all.items()}
    _arppu_g_txt = {vn(x["gm_arppu"] * 100, 1) for x in _fl_chk.values()}
    assert len(_arppu_g_txt) == 1, f"ARPPU tăng/tháng khác nhau giữa ba mốc, nhãn cột không dùng chung được: {_arppu_g_txt}"
    ARPPU_G_TXT = _arppu_g_txt.pop()                                         # vd "7,5"
    COL_CAGR = (f"Đà ngoại suy CAGR T4->T10 (có ARPPU tăng ~{ARPPU_G_TXT}%/tháng; tham khảo, không đạt được nếu giữ giá: "
                f"ARPPU vượt trần gói năm {vn(ARPPU_CEIL / 1000, 0)}k)")
    COL_REG = (f"Đà ngoại suy hồi quy log T4..T10 (có ARPPU tăng ~{ARPPU_G_TXT}%/tháng; tham khảo, không đạt được nếu giữ giá: "
               f"ARPPU vượt trần gói năm {vn(ARPPU_CEIL / 1000, 0)}k)")
    COL_NOARPPU = "Đà không gồm ARPPU (ARPPU phẳng ở mức mốc; Số đơn/ngày = User x CR theo đà hồi quy T4..T10)"
    COL_DA_ARPPU_TANG = "Re đà có ARPPU tăng, thấp hơn trong hai đà CAGR và hồi quy log (tham khảo, không đạt được nếu giữ giá)"
    COL_SAN = "Re SÀN (đà ARPPU phẳng: ARPPU giữ ở mức mốc như kế hoạch)"
    COL_ARPPU_TREND = "ARPPU theo đà hồi quy (tham khảo; mốc x (1+g)^k)"
    COL_ARPPU_CEIL = "trần ARPPU theo giá hiện tại (100% đơn là gói năm, giá/đơn T10)"
    COL_ARPPU_NEED = "ARPPU cần có để đạt KPI nếu Số đơn/ngày theo đà hồi quy"
    COL_Y_SHARE_NEED = "tỉ trọng gói năm cần có (giá/đơn T10) để ARPPU đạt mức trên"

    def build_plan(moc: dict) -> pd.DataFrame:
        fl = floors(moc)
        rows = []
        cr_new_moc = moc["new_orders"] / moc["user"]                           # CR don moi cua moc = don moi / User tong
        for i, (ym, days) in enumerate(PLAN_MONTHS):
            re_t = float(KPI_RE[i])
            G = re_t / moc["re"]
            user = moc["user"] * G ** W_USER
            cr = moc["cr"] * G ** (1 - W_USER)
            arppu = moc["arppu"]
            orders = user * cr
            k = 3 + i                                                          # so thang ke tu T10/2026 (T1/2027 = +3)
            re_floor = fl["re_day_t10"] * (1 + fl["g"]) ** k * days
            re_floor_trend = math.exp(fl["intercept"] + fl["slope"] * (t10_idx + k)) * days
            re_noarppu = fl["re_day_t10"] * (1 + fl["gm_orders"]) ** k * days  # ARPPU phang: Re/ngay chi tang theo So don/ngay
            arppu_trend = moc["arppu"] * (1 + fl["gm_arppu"]) ** k            # ARPPU neu giu da hoi quy (tham khao)
            orders_trend_m = moc["orders"] / moc["days"] * (1 + fl["gm_orders"]) ** k * days   # So don thang theo da hoi quy
            arppu_need = re_t / orders_trend_m                                  # ARPPU phai dat de Re = KPI neu So don theo da (Re / So don, nhu ARPU file KPI)
            y_share_need = (arppu_need - pk10["a_n"]) / (pk10["a_y"] - pk10["a_n"])
            share_dt = moc["dung_tep"] / moc["user"]
            renew_m = renew_nonyear_per_day * days
            yn = yearly_new_2026.get(i + 1, 0.0)
            row = {
                "kich_ban": moc["name"], "la_mac_dinh": moc["name"] == default_name, "thang": ym, "so_ngay": days,
                "Re KPI gốc": re_t, "Re mục tiêu": re_t,
                COL_CAGR: re_floor, COL_REG: re_floor_trend, COL_NOARPPU: re_noarppu,
                COL_DA_ARPPU_TANG: min(re_floor, re_floor_trend), COL_SAN: re_noarppu,
                "mục tiêu / đà CAGR (gồm ARPPU tăng)": re_t / re_floor,
                "mục tiêu / đà hồi quy log (gồm ARPPU tăng)": re_t / re_floor_trend,
                "mục tiêu / đà có ARPPU tăng (thấp hơn trong hai đà; tham khảo)": re_t / min(re_floor, re_floor_trend),
                "mục tiêu / SÀN (đà ARPPU phẳng)": re_t / re_noarppu,
                COL_ARPPU_TREND: arppu_trend, COL_ARPPU_CEIL: ARPPU_CEIL,
                "ARPPU theo đà hồi quy / trần": arppu_trend / ARPPU_CEIL,
                "Số đơn theo đà hồi quy (T10 x (1+g)^k)": orders_trend_m,
                COL_ARPPU_NEED: arppu_need, COL_Y_SHARE_NEED: y_share_need,
                "ARPPU cần có / trần": arppu_need / ARPPU_CEIL,
                "hồi quy log: ARPPU tăng/tháng": fl["gm_arppu"], "hồi quy log: User/ngày tăng/tháng": fl["gm_user"],
                "hồi quy log: %CR_Tổng tăng/tháng": fl["gm_cr"], "hồi quy log: Số đơn/ngày tăng/tháng": fl["gm_orders"],
                "G (Re mục tiêu / Re mốc)": G, "trọng số User": W_USER,
                "User tổng": user, "User tổng (file KPI)": KPI_USER[i], "User đúng tệp": user * share_dt,
                "tỉ trọng user đúng tệp": share_dt,
                "User Ads (tỉ trọng theo file KPI)": user * ads_share_kpi[i],
                "User Organic (tỉ trọng theo file KPI)": user * (1 - ads_share_kpi[i]),
                "tỉ trọng User Ads (file KPI)": ads_share_kpi[i],
                "User Ads (tỉ trọng thực tế T7-T10)": user * ads_actual_share,
                "User Organic (tỉ trọng thực tế T7-T10)": user * (1 - ads_actual_share),
                "tỉ trọng User Ads (thực tế T7-T10)": ads_actual_share,
                "ghi chú tỉ trọng User Ads (thực tế T7-T10)": ADS_ACTUAL_NOTE,
                "%CR_Tổng": cr, "%CR (file KPI)": KPI_CR[i], "ARPPU (giữ phẳng)": arppu, "ARPU (file KPI)": KPI_ARPU[i],
                "Số đơn": orders, "Số đơn (file KPI)": KPI_ORDERS[i],
                "đơn gia hạn tháng/tuần (ước tính)": renew_m,
                "đơn gói năm đến hạn (mua cùng tháng 2026)": yn,
            }
            # tach tang don theo thu tu "User truoc, CR sau": phan tang do CR = don ke hoach - don neu giu %CR_Tong cua moc
            uplift_cr = orders - user * moc["cr"]
            row["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"] = uplift_cr
            row["bội số User so với mốc"] = user / moc["user"]
            row["bội số %CR_Tổng so với mốc"] = cr / moc["cr"]
            row["CR đơn mới (mốc: đơn mới ÷ User tổng)"] = cr_new_moc
            for rt in RENEW_YEAR_RATES:
                tag = f"{int(rt*100)}%"
                ry = yn * rt
                new_t = orders - renew_m - ry
                row[f"đơn gia hạn gói năm @{tag}"] = ry
                row[f"đơn mới cần có @{tag}"] = new_t
                row[f"đơn mới/ngày cần có @{tag}"] = new_t / days
                row[f"Re gia hạn gói năm @{tag} (VND)"] = ry * yearly_renew_price
                # CR don moi (marketing tac dong duoc): don moi / User tong; tach log tren don moi
                cr_new = new_t / user
                den = math.log(new_t / moc["new_orders"]) if new_t > 0 and new_t != moc["new_orders"] else float("nan")
                row[f"CR đơn mới @{tag} (đơn mới ÷ User tổng)"] = cr_new
                row[f"bội số CR đơn mới @{tag} so với mốc"] = cr_new / cr_new_moc
                row[f"tỉ trọng log User trên đơn mới @{tag}"] = math.log(user / moc["user"]) / den
                row[f"tỉ trọng log CR đơn mới @{tag}"] = math.log(cr_new / cr_new_moc) / den
                row[f"gia hạn gói năm @{tag} đỡ % phần tăng đơn do CR"] = (ry / uplift_cr) if uplift_cr > 0 else float("nan")
                row[f"gia hạn gói năm @{tag} giảm % đơn mới cần có"] = ry / new_t
            row["đơn mới/ngày hiện tại (mốc)"] = moc["new_orders"] / moc["days"]
            row["bội số đơn mới/ngày @30% so với mốc"] = row["đơn mới/ngày cần có @30%"] / row["đơn mới/ngày hiện tại (mốc)"]
            row["giả định ARPPU phẳng"] = ("giữ nguyên cơ cấu gói và giá; đổi gói/giá đi kèm CR và ARPPU di chuyển ngược chiều (quan sát T1, không phải nhân quả) "
                                           "(knowledge-base/actions/all/pricing.md, actions/us/pricing.md)")
            row["Số đơn/ngày"] = orders / days
            row["ngân sách ngầm định = User Ads x CPI (đề xuất, chưa chốt)"] = row["User Ads (tỉ trọng theo file KPI)"] * KPI_CPI_VND
            row["CPI giả định"] = KPI_CPI_VND
            # kiem
            row["kiểm: ln(User/mốc)/ln(G)"] = math.log(user / moc["user"]) / math.log(G)
            row["kiểm: ln(CR/mốc)/ln(G)"] = math.log(cr / moc["cr"]) / math.log(G)
            row["kiểm: User x CR x ARPPU"] = user * cr * arppu
            row["kiểm: lệch so với Re mục tiêu"] = user * cr * arppu / re_t - 1
            rows.append(row)
        return pd.DataFrame(rows), fl

    plans, fls = {}, {}
    for nm in [default_name] + [n for n in moc_all if n != default_name]:
        plans[nm], fls[nm] = build_plan(moc_all[nm])
    plan_default, fl_default = plans[default_name], fls[default_name]
    plan_alt, fl_alt = plans[alt_name], fls[alt_name]
    kpi_df = pd.concat(list(plans.values()), ignore_index=True)

    for nm, pl in ((n + (" (mặc định)" if n == default_name else ""), p_) for n, p_ in plans.items()):
        w_dev = float((pl["kiểm: ln(User/mốc)/ln(G)"] - W_USER).abs().max())
        i_dev = float(pl["kiểm: lệch so với Re mục tiêu"].abs().max())
        check(f"Kế hoạch ({nm}): ln(User/User mốc)/ln(G) = 0,70 ± 0,01", w_dev <= 0.01, f"lệch lớn nhất {w_dev:.2e}")
        check(f"Kế hoạch ({nm}): User x CR x ARPPU = Re (± 0,5%)", i_dev <= 0.005,
              f"lệch lớn nhất {pct(i_dev,3)} (= tỉ trọng Admob của mốc {pct(pl['kiểm: lệch so với Re mục tiêu'].abs().max(),3)})")
        # tach tren don moi: tong hai ti trong log = 100%, so voi 70/30 tren %CR_Tong
        sh_u = pl["tỉ trọng log User trên đơn mới @30%"]
        sh_c = pl["tỉ trọng log CR đơn mới @30%"]
        check(f"Kế hoạch ({nm}): trên đơn mới (@30%) tỉ trọng log User + CR đơn mới = 100% (± 1e-9)",
              bool(((sh_u + sh_c - 1).abs() < 1e-9).all()),
              f"lệch lớn nhất {float((sh_u + sh_c - 1).abs().max()):.2e}; User {pct(float(sh_u.min()),0)}-{pct(float(sh_u.max()),0)}, "
              f"CR đơn mới {pct(float(sh_c.min()),0)}-{pct(float(sh_c.max()),0)}")
        check(f"Kế hoạch ({nm}): Re SÀN (đà ARPPU phẳng) < Re đà có ARPPU tăng (tham khảo) mọi tháng",
              bool((pl[COL_SAN] < pl[COL_DA_ARPPU_TANG]).all()),
              "; ".join(f"{r['thang']}: {trieu(r[COL_SAN],0)} < {trieu(r[COL_DA_ARPPU_TANG],0)}" for _, r in pl.iterrows()))

    # -------------------------------------------------------------------------------------------
    # 7. KHA THI: ke hoach (T1,T3,T6) so voi min/trung vi/max T4-T10 (tren moi ngay)
    # -------------------------------------------------------------------------------------------
    series_days = {r["ky"]: r["so_ngay_ky"] for r in series_rows}
    ser = pd.DataFrame(series_rows)

    def baseline_stats(col: str, per_day: bool):
        vals = ser[col].astype(float).values
        if per_day:
            vals = vals / ser["so_ngay_ky"].astype(float).values
        return float(np.nanmin(vals)), float(np.nanmedian(vals)), float(np.nanmax(vals))

    def flag(x, lo, med, hi):
        if x < lo - 1e-12:
            return "DƯỚI MIN"
        if x > hi + 1e-9 * max(1.0, abs(hi)):
            return "VƯỢT MAX"
        if x > med:
            return "Trên trung vị"
        return "Trong biên"

    feas_rows = []
    sel = {"T1/2027": 0, "T3/2027": 2, "T6/2027": 5}
    metric_defs = [
        ("Re", "Re", True, "Re mục tiêu", "Re mục tiêu"), ("Số đơn", "Số đơn", True, "Số đơn", "Số đơn (file KPI)"),
        ("đơn mới", "đơn mới", True, "đơn mới cần có @30%", None),
        ("User tổng", "User tổng", True, "User tổng", "User tổng (file KPI)"),
        ("user đúng tệp (US+GB+CA+AU iOS)", "user đúng tệp", True, "User đúng tệp", None),
        ("User Ads", "User Ads", True, "User Ads (tỉ trọng theo file KPI)", None),
        ("User Organic", "User Organic", True, "User Organic (tỉ trọng theo file KPI)", None),
        ("%CR_Tổng", "%CR_Tổng", False, "%CR_Tổng", "%CR (file KPI)"),
        # CR don moi (don moi / User tong): so voi lich su CUNG mau so. Mau default T10 tron thang co User tong = user moi GA4,
        # nen lich su cung nghia la don moi / New User Tong; neu mac dinh khong phai ban do thi dung don moi / User tong.
        ("CR đơn mới (đơn mới ÷ User tổng; lịch sử ÷ " + ("New User Tổng" if default_name == "T10_tron_thang" else "User tổng") + ")",
         "CR đơn mới" if default_name == "T10_tron_thang" else "CR đơn mới (÷ User tổng)", False,
         "CR đơn mới @30% (đơn mới ÷ User tổng)", None),
        ("ARPPU", "ARPPU", False, "ARPPU (giữ phẳng)", "ARPU (file KPI)"),
    ]
    for label, bcol, per_day, plan_col, file_col in metric_defs:
        lo, med, hi = baseline_stats(bcol, per_day)
        for tm, i in sel.items():
            days = PLAN_MONTHS[i][1]
            for src_tag, col in (("Kế hoạch chia 70/30", plan_col), ("File KPI", file_col)):
                if col is None:
                    continue
                v_month = float(plan_default.loc[i, col])
                v = v_month / days if per_day else v_month
                note = ""
                if src_tag == "File KPI":
                    if label == "%CR_Tổng":
                        note = "CR của file KPI không cùng định nghĩa CR_Tổng (User x %CR ≈ 1,09 x Số đơn)"
                    if label == "ARPPU":
                        note = "ARPU của file KPI = Re ÷ Số đơn (gồm Admob), không phải ARPPU"
                    if label == "đơn mới":
                        continue
                feas_rows.append({
                    "chỉ số": label, "tháng": tm, "nguồn giá trị": src_tag,
                    "giá trị tháng": v_month, "giá trị/ngày" if per_day else "giá trị (tỉ lệ)": v,
                    "min T4-T10": lo, "trung vị T4-T10": med, "max T4-T10": hi,
                    "cơ sở so sánh": "trên mỗi ngày" if per_day else "tháng",
                    "x so với max": v / hi, "x so với trung vị": v / med, "cờ": flag(v, lo, med, hi), "ghi chú": note,
                })
    feas_df = pd.DataFrame(feas_rows)
    # gom cot "giá trị/ngày" va "giá trị (tỉ lệ)"
    feas_df["giá trị so sánh"] = feas_df["giá trị/ngày"].fillna(feas_df["giá trị (tỉ lệ)"])
    feas_df = feas_df.drop(columns=["giá trị/ngày", "giá trị (tỉ lệ)"])
    feas_df = feas_df[["chỉ số", "tháng", "nguồn giá trị", "giá trị tháng", "giá trị so sánh", "cơ sở so sánh", "min T4-T10",
                       "trung vị T4-T10", "max T4-T10", "x so với max", "x so với trung vị", "cờ", "ghi chú"]]

    # -------------------------------------------------------------------------------------------
    # 8. BANG CHUNG TRONG SO
    # -------------------------------------------------------------------------------------------
    ev: list[dict] = []

    def add(phan, muc, chi_so, gia_tri, don_vi="", n=None, ghi_chu="", nguon=""):
        ev.append({"phần": phan, "mục": muc, "chỉ số": chi_so, "giá trị": gia_tri, "đơn vị": don_vi, "n": n,
                   "ghi chú": ghi_chu, "nguồn": nguon})

    SRC_BM = "products/AA/Raw Data/Business Metrics/2026/AA_busMetrics_<MKT>_<iOS|Adr>_Q*_2026.csv"
    SRC_PKG = "products/AA/Raw Data/Business Metrics/Sales Package Structure/2026/AA_salesPkgMix_daily_2026.csv"

    def decomp(frm: dict, to: dict, label: str, ghi_chu: str):
        """frm/to: dict re_day, iap_day, user_day, cr, arppu. Phan ra log + Shapley."""
        ratio_re = to["re_day"] / frm["re_day"]
        ratio_iap = to["iap_day"] / frm["iap_day"]
        ghi_chu = (ghi_chu + "; " if ghi_chu else "") + "tỉ trọng User/%CR_Tổng phụ thuộc mốc đầu và cách lấy T10, ARPPU luôn dương: xem phần A2_độ_nhạy_mốc"
        lu, lc, la = (math.log(to["user_day"] / frm["user_day"]), math.log(to["cr"] / frm["cr"]),
                      math.log(to["arppu"] / frm["arppu"]))
        tot_l = lu + lc + la
        lad = math.log(ratio_re) - tot_l
        add("A_phân_rã_log", label, "Re/ngày: bội số", ratio_re, "x", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "User tổng/ngày: bội số", to["user_day"] / frm["user_day"], "x", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "%CR_Tổng: bội số", to["cr"] / frm["cr"], "x", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "ARPPU: bội số", to["arppu"] / frm["arppu"], "x", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "tỉ trọng User trong tăng Re (log)", lu / math.log(ratio_re) * 100, "%", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "tỉ trọng %CR_Tổng trong tăng Re (log)", lc / math.log(ratio_re) * 100, "%", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "tỉ trọng ARPPU trong tăng Re (log)", la / math.log(ratio_re) * 100, "%", None, ghi_chu, SRC_BM)
        add("A_phân_rã_log", label, "tỉ trọng Admob (phần dư Re so với IAP) (log)", lad / math.log(ratio_re) * 100, "%", None, ghi_chu, SRC_BM)
        # Shapley tren IAP = U x C x A (cong) de doi chieu voi log-share
        sh = shapley({"U": frm["user_day"], "C": frm["cr"], "A": frm["arppu"]},
                     {"U": to["user_day"], "C": to["cr"], "A": to["arppu"]})
        for kx, nm in (("U", "User"), ("C", "%CR_Tổng"), ("A", "ARPPU")):
            add("D_Shapley", label, f"Shapley cộng dồn: tỉ trọng {nm}", sh[kx] * 100, "%", None,
                f"Log-share {nm} = {vn(({'U':lu,'C':lc,'A':la}[kx])/tot_l*100,1)}% (trên IAP/ngày)", SRC_BM)
        return {"lu": lu, "lc": lc, "la": la, "sh": sh, "tot": tot_l}

    def day_vals(row: dict) -> dict:
        d = row["so_ngay_ky"]
        return {"re_day": row["Re"] / d, "iap_day": row["IAP"] / d, "user_day": row["User tổng"] / d,
                "cr": row["%CR_Tổng"], "arppu": row["ARPPU"]}

    t4v, t6v = day_vals(base_rows[0]), day_vals(base_rows[2])
    t10_bm_v, t10_ok_v, t10_full_v = day_vals(row_t10_bm), day_vals(row_t10_bm_ok), day_vals(t10f)
    dec_bm_46 = decomp(t4v, t10_bm_v, f"T4->T10 (T10 = BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng)", "Cách đã tính ở phiên chính; User các ngày cuối chưa đủ")
    dec_bm_66 = decomp(t6v, t10_bm_v, f"T6->T10 (T10 = BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng)", "")
    dec_ok_46 = decomp(t4v, t10_ok_v, "T4->T10 (T10 = BusMetrics ngày đầy đủ)", f"Tiền/đơn 1-{t10_end_money.day}/10, User 1-{t10_end_user.day}/10")
    dec_ok_66 = decomp(t6v, t10_ok_v, "T6->T10 (T10 = BusMetrics ngày đầy đủ)", "")
    dec_f_46 = decomp(t4v, t10_full_v, "T4->T10 (T10 = trọn tháng ASC+Play+GA4)",
                      "User T10 là GA4 first_open, khác cách đếm với User tổng BusMetrics")
    dec_f_66 = decomp(t6v, t10_full_v, "T6->T10 (T10 = trọn tháng ASC+Play+GA4)", "")

    # --- co gian tuan -------------------------------------------------------------------------
    first_monday = pd.Timestamp(WEEK0)
    limit = min(pkg_last, bm_last)
    weeks = []
    w = first_monday
    while w + pd.Timedelta(days=6) <= limit:
        weeks.append(w)
        w += pd.Timedelta(days=7)
    wk = pd.DataFrame({"tuan": weeks})
    wk["end"] = wk["tuan"] + pd.Timedelta(days=6)

    pkg_us = pkg[(pkg["Market"] == "US") & (pkg["Platform"] == "iOS")].groupby("Date")["new_orders"].sum()
    pkg_all = pkg.groupby("Date")["new_orders"].sum()

    def wsum(series: pd.Series) -> list:
        return [float(series.loc[a:b].sum()) for a, b in zip(wk["tuan"], wk["end"])]

    wk["don_moi_all"] = wsum(pkg_all)
    wk["new_user_all"] = wsum(bm_tot["New User Tổng"])
    wk["don_moi_us_ios"] = wsum(pkg_us)
    wk["new_user_us_ios"] = wsum(bm_us["New User Tổng"])
    wk["t"] = np.arange(len(wk))

    def ols(y, cols):
        X = np.column_stack([np.ones(len(y))] + cols)
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        n, k = X.shape
        s2 = float(res @ res) / (n - k)
        cov = s2 * np.linalg.inv(X.T @ X)
        se = np.sqrt(np.diag(cov))
        tval = beta / se
        pval = np.array([t_two_sided_p(float(x), n - k) for x in tval])
        r2 = 1 - float(res @ res) / float(((y - y.mean()) ** 2).sum())
        tcrit = t_crit_975(n - k)
        return {"b": beta, "se": se, "t": tval, "p": pval, "r2": r2, "n": n, "ci": (beta - tcrit * se, beta + tcrit * se)}

    elast = {}
    for scope, yc, xc in (("toàn app", "don_moi_all", "new_user_all"), ("US iOS", "don_moi_us_ios", "new_user_us_ios")):
        assert (wk[yc] > 0).all() and (wk[xc] > 0).all(), f"Tuần có 0 đơn mới/user ở {scope}"
        y = np.log(wk[yc].values)
        x = np.log(wk[xc].values)
        m1 = ols(y, [x])
        m2 = ols(y, [x, wk["t"].values.astype(float)])
        elast[scope] = {"no_trend": m1, "trend": m2, "n": len(wk), "corr": float(np.corrcoef(x, y)[0, 1])}
        for tag, m_ in (("không biến xu hướng", m1), ("có biến xu hướng thời gian", m2)):
            add("B_co_giãn_tuần", f"{scope} - {tag}", "độ co giãn đơn mới theo New User (hệ số b)", float(m_["b"][1]), "", len(wk),
                f"se {m_['se'][1]:.3f}; t {m_['t'][1]:.2f}; p {m_['p'][1]:.3f}; KTC95% [{m_['ci'][0][1]:.2f}; {m_['ci'][1][1]:.2f}]; R2 {m_['r2']:.2f}",
                f"{SRC_PKG} (đơn mới = Order number - Renew User) + {SRC_BM} (New User Tổng); tuần thứ Hai {weeks[0].date()} .. {weeks[-1].date()}")
    add("B_co_giãn_tuần", "toàn app", "số tuần dùng (n)", float(len(wk)), "tuần", len(wk),
        f"từ {weeks[0].date()} đến {(weeks[-1] + pd.Timedelta(days=6)).date()}", SRC_PKG)
    add("B_co_giãn_tuần", "toàn app", "tương quan log đơn mới ~ log New User", elast["toàn app"]["corr"], "", len(wk),
        "tương quan, không phải nhân quả", SRC_PKG)
    add("B_co_giãn_tuần", "US iOS", "tương quan log đơn mới ~ log New User", elast["US iOS"]["corr"], "", len(wk),
        "tương quan, không phải nhân quả", SRC_PKG)
    add("B_co_giãn_tuần", "toàn app", "đơn mới trung bình/tuần đầu cửa sổ (4 tuần đầu)", float(wk["don_moi_all"].head(4).mean()), "đơn", 4, "", SRC_PKG)
    add("B_co_giãn_tuần", "toàn app", "đơn mới trung bình/tuần cuối cửa sổ (4 tuần cuối)", float(wk["don_moi_all"].tail(4).mean()), "đơn", 4, "", SRC_PKG)
    add("B_co_giãn_tuần", "toàn app", "New User trung bình/tuần đầu cửa sổ (4 tuần đầu)", float(wk["new_user_all"].head(4).mean()), "user", 4, "", SRC_BM)
    add("B_co_giãn_tuần", "toàn app", "New User trung bình/tuần cuối cửa sổ (4 tuần cuối)", float(wk["new_user_all"].tail(4).mean()), "user", 4, "", SRC_BM)

    # --- mua vu Google Trends US ----------------------------------------------------------------
    gt = pd.read_csv(GT_DIR / "gt_interest_over_time.csv", encoding="utf-8-sig")
    gt = gt[(gt["market"] == "US") & (gt["window"] == "today 5-y")].copy()
    gt["d"] = pd.to_datetime(gt["period_start"])
    gt = gt[gt["is_partial"] == 0]
    gt["value"] = num(gt["value"])
    gt_kw = ["coloring app", "adult coloring", "coloring book", "color by number"]
    season: dict[str, pd.Series] = {}
    full_years = [y for y in sorted(gt["d"].dt.year.unique()) if y <= 2025 and gt[gt["d"].dt.year == y]["d"].dt.month.nunique() == 12]
    for kw in gt_kw:
        g = gt[(gt["keyword"] == kw) & (gt["d"].dt.year.isin(full_years))].copy()
        g["y"], g["m"] = g["d"].dt.year, g["d"].dt.month
        mm = g.groupby(["y", "m"])["value"].mean().unstack()
        idx = mm.div(mm.mean(axis=1), axis=0) * 100
        season[kw] = idx.mean(axis=0)
    season_df = pd.DataFrame(season)
    season_df["nhóm coloring (trung bình 4 từ khóa)"] = season_df[gt_kw].mean(axis=1)
    grp = season_df["nhóm coloring (trung bình 4 từ khóa)"]
    for kw in season_df.columns:
        for m in range(1, 13):
            add("C_mùa_vụ_Google_Trends_US", f"{kw}", f"chỉ số mùa vụ tháng {m}", float(season_df.loc[m, kw]), "100 = trung bình năm",
                len(full_years), f"trung bình các năm đủ 12 tháng {full_years[0]}-{full_years[-1]}, tuần partial loại",
                "Raw Data/Social Data/google_trends/gt_interest_over_time.csv (market=US, window=today 5-y)")
    h1 = grp.loc[1:6]
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "H1 thấp nhất (T1-T6)", float(h1.min()), "", len(full_years), f"tháng {int(h1.idxmin())}", "gt_interest_over_time.csv")
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "H1 cao nhất (T1-T6)", float(h1.max()), "", len(full_years), f"tháng {int(h1.idxmax())}", "gt_interest_over_time.csv")
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "T12", float(grp.loc[12]), "", len(full_years), "", "gt_interest_over_time.csv")
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "tháng thấp nhất cả năm", float(grp.min()), "", len(full_years), f"tháng {int(grp.idxmin())}", "gt_interest_over_time.csv")
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "tháng cao nhất cả năm", float(grp.max()), "", len(full_years), f"tháng {int(grp.idxmax())}", "gt_interest_over_time.csv")
    add("C_mùa_vụ_Google_Trends_US", "nhóm coloring", "H1 so với T12 (trung bình T1-T6 / T12)", float(h1.mean() / grp.loc[12]), "x", len(full_years), "", "gt_interest_over_time.csv")

    # --- Shapley kiem cho cach chia boi so (muc tieu T1..T6, ca hai moc) ----------------------
    shap_dev = []
    for nm, moc, pl in ((n, moc_all[n], p_) for n, p_ in plans.items()):
        for i, r in pl.iterrows():
            f0 = {"U": moc["user"], "C": moc["cr"], "A": moc["arppu"]}
            f1 = {"U": r["User tổng"], "C": r["%CR_Tổng"], "A": r["ARPPU (giữ phẳng)"]}
            sh = shapley(f0, f1)
            d_pp = (sh["U"] - W_USER) * 100
            shap_dev.append(abs(d_pp))
            add("D_Shapley", f"kế hoạch {r['thang']} ({nm})", "Shapley cộng dồn: tỉ trọng User", sh["U"] * 100, "%", None,
                f"Chia theo bội số = {W_USER*100:.0f}%; lệch {d_pp:+.2f} điểm %", "tính từ kpi_h1_2027.csv")
            add("D_Shapley", f"kế hoạch {r['thang']} ({nm})", "Shapley cộng dồn: tỉ trọng %CR_Tổng", sh["C"] * 100, "%", None,
                f"Chia theo bội số = {(1-W_USER)*100:.0f}%", "tính từ kpi_h1_2027.csv")
    check("Shapley: chia theo bội số 70/30 khớp chia cộng dồn trong ±1 điểm % (mọi tháng, cả ba mốc)", max(shap_dev) <= 1.0,
          f"lệch lớn nhất {max(shap_dev):.2f} điểm %")

    # --- chi so khac cho phan A: user doi dinh nghia --------------------------------------------
    add("A_phân_rã_log", "ghi chú định nghĩa", f"GA4 first_open / BusMetrics User tổng, 1-{t10_end_user.day}/10 (ngày User đầy đủ)", ov_new["User tổng"] / ov_bm["User tổng"], "x",
        (t10_end_user - t10_start).days + 1, "Cột FO của BusMetrics khớp GA4; User tổng BusMetrics = New User + Returning",
        "products/AA/Raw Data/GA4/adhoc/ga4_fo_country_daily_AA_2026-09-03_2026-10-31.csv")

    # --- A2: do nhay cua phan ra theo moc (T4..T9 lam moc, T10 ba cach lay) ------------------------
    anchors = [f"T{m}" for m in range(4, 10)]
    t10_variants = (("T10 trọn tháng (ASC+Play+GA4)", t10_full_v), ("T10 BusMetrics ngày đầy đủ", t10_ok_v),
                    ("T10 BusMetrics 1-21/10 nguyên trạng", t10_bm_v))
    sens: dict = {}
    for vname, vv in t10_variants:
        for i_a, an in enumerate(anchors):
            fv = day_vals(base_rows[i_a])
            lu_, lc_, la_ = (math.log(vv["user_day"] / fv["user_day"]), math.log(vv["cr"] / fv["cr"]), math.log(vv["arppu"] / fv["arppu"]))
            tt = lu_ + lc_ + la_
            sens[(vname, an)] = {"User": lu_ / tt, "%CR_Tổng": lc_ / tt, "ARPPU": la_ / tt}
            for nm_, sh_ in sens[(vname, an)].items():
                add("A2_độ_nhạy_mốc", f"{an} -> {vname}", f"tỉ trọng {nm_} trong tăng IAP/ngày (log)", sh_ * 100, "%", None,
                    "Cùng cách phân rã log như phần A nhưng đổi mốc đầu; ba tỉ trọng cộng lại 100%", SRC_BM)
    name_def = "T10 trọn tháng (ASC+Play+GA4)"
    s_def = {k_: [sens[(name_def, an)][k_] for an in anchors] for k_ in ("User", "%CR_Tổng", "ARPPU")}
    s_all_arppu = [sens[(vn_, an)]["ARPPU"] for vn_, _ in t10_variants for an in anchors]
    cr_gt_arppu = [an for an in anchors if sens[(name_def, an)]["%CR_Tổng"] > sens[(name_def, an)]["ARPPU"]]   # mốc mà CR lớn hơn ARPPU
    # ARPPU co phai nguon tang lon nhat o moi to hop moc khong (kiem bang so, khong tin cau chu)
    arppu_max_combos = [(vn_, an) for (vn_, an), v_ in sens.items() if v_["ARPPU"] >= max(v_["User"], v_["%CR_Tổng"])]
    n_arppu_max, n_combos = len(arppu_max_combos), len(sens)
    _exc: dict = {}
    for (vn_, an), v_ in sens.items():
        if v_["ARPPU"] < max(v_["User"], v_["%CR_Tổng"]):
            _exc.setdefault(an, []).append(vn_.split(" (")[0])
    arppu_not_max = [f"mốc {an} ({'cả ba cách lấy T10' if len(nm_) == len(t10_variants) else ', '.join(nm_)})" for an, nm_ in _exc.items()]
    for k_ in ("User", "%CR_Tổng", "ARPPU"):
        add("A2_độ_nhạy_mốc", name_def, f"tỉ trọng {k_}: thấp nhất trên 6 mốc T4..T9", min(s_def[k_]) * 100, "%", 6,
            f"mốc {anchors[int(np.argmin(s_def[k_]))]}", SRC_BM)
        add("A2_độ_nhạy_mốc", name_def, f"tỉ trọng {k_}: cao nhất trên 6 mốc T4..T9", max(s_def[k_]) * 100, "%", 6,
            f"mốc {anchors[int(np.argmax(s_def[k_]))]}", SRC_BM)
    add("A2_độ_nhạy_mốc", "cả ba cách lấy T10", "tỉ trọng ARPPU: thấp nhất trên 18 tổ hợp (6 mốc x 3 cách lấy T10)", min(s_all_arppu) * 100, "%", 18, "", SRC_BM)
    add("A2_độ_nhạy_mốc", "cả ba cách lấy T10", "tỉ trọng ARPPU: cao nhất trên 18 tổ hợp (6 mốc x 3 cách lấy T10)", max(s_all_arppu) * 100, "%", 18,
        "cao nhất ở bản BusMetrics 1-21/10 nguyên trạng, nơi User các ngày cuối còn thiếu", SRC_BM)
    ud = [r["User tổng"] / r["so_ngay_ky"] for r in base_rows]
    cd = [r["%CR_Tổng"] for r in base_rows]
    ad = [r["ARPPU"] for r in base_rows]
    add("A2_độ_nhạy_mốc", "T4 là tháng lệch", "User tổng/ngày thấp nhất T4-T9", float(min(ud)), "user/ngày", 6, f"tháng T{4 + int(np.argmin(ud))}", SRC_BM)
    add("A2_độ_nhạy_mốc", "T4 là tháng lệch", "%CR_Tổng cao nhất T4-T9", float(max(cd)) * 100, "%", 6, f"tháng T{4 + int(np.argmax(cd))}", SRC_BM)
    add("A2_độ_nhạy_mốc", "T4 là tháng lệch", "ARPPU thấp nhất T4-T9", float(min(ad)), "VND", 6,
        f"tháng T{4 + int(np.argmin(ad))}; lúc đó gói tuần còn bán (ẩn từ 24/07/2026, xem products/AA/knowledge-base/actions/all/pricing.md)", SRC_BM)

    # --- A3: hoi quy log tung nhan to + CAGR (ba cach lay T10) -----------------------------------
    for nm, fl_ in fls.items():
        lbl = f"hồi quy log 7 tháng T4..T10 (mốc {nm})"
        for key, nm_ in (("user", "User tổng/ngày"), ("cr", "%CR_Tổng"), ("arppu", "ARPPU"), ("orders", "Số đơn/ngày (= User x CR)")):
            add("A3_hồi_quy_log_từng_nhân_tố", lbl, f"{nm_}: tăng/tháng", fl_["gm_" + key] * 100, "%/tháng", 7,
                "hệ số góc của ln(chỉ số) theo thứ tự tháng; tương quan theo thời gian, không phải nhân quả", SRC_BM)
        add("A3_hồi_quy_log_từng_nhân_tố", lbl, "Re/ngày: tăng/tháng", fl_["g_trend"] * 100, "%/tháng", 7, "", SRC_BM)
        add("A3_hồi_quy_log_từng_nhân_tố", lbl, "tỉ trọng ARPPU trong đà IAP/ngày (tỉ lệ hệ số log)", fl_["arppu_share_slope"] * 100, "%", 7, "", SRC_BM)
        add("A3_hồi_quy_log_từng_nhân_tố", lbl, "CAGR Re/ngày T4->T10", fl_["g"] * 100, "%/tháng", 7, "đi từ điểm cuối T10, 6 bước", SRC_BM)
        add("A3_hồi_quy_log_từng_nhân_tố", lbl, "CAGR Re/ngày T4->T9 (không có bước nhảy T10)", fl_["g_t4_t9"] * 100, "%/tháng", 6, "5 bước", SRC_BM)
        add("A3_hồi_quy_log_từng_nhân_tố", lbl, "Re/ngày T9->T10: bội số", fl_["jump_t9_t10"], "x", None, "bước nhảy một tháng", SRC_BM)
    k6 = 3 + 5                                                              # T6/2027 cach T10/2026 tam thang
    arppu_t6_trend = moc_default["arppu"] * (1 + fl_default["gm_arppu"]) ** k6
    re_t6_both = fl_default["re_day_t10"] * ((1 + fl_default["gm_arppu"]) * (1 + fl_default["gm_orders"])) ** k6 * PLAN_MONTHS[5][1]
    re_h1_both = sum(fl_default["re_day_t10"] * ((1 + fl_default["gm_arppu"]) * (1 + fl_default["gm_orders"])) ** (3 + i_) * PLAN_MONTHS[i_][1] for i_ in range(6))
    add("A3_hồi_quy_log_từng_nhân_tố", f"mốc {default_name}", "ARPPU T6/2027 theo đà hồi quy (tham khảo, KHÔNG đạt được nếu giữ giá; mốc x (1+g)^8)", arppu_t6_trend, "VND", None,
        f"mốc {vn(moc_default['arppu'])} x (1 + {pct(fl_default['gm_arppu'],2)})^8 = {vn(arppu_t6_trend)}, cao hơn trần ARPPU theo giá hiện tại {vn(ARPPU_CEIL)} (mọi đơn là gói năm, pkg T10): "
        f"tăng ARPPU 2026 là đổi cơ cấu gói (phần H; {UP_TXT}), không phải xu hướng tuyến tính; file KPI chỉ để ARPU {vn(KPI_ARPU[0])}-{vn(KPI_ARPU[5])} (Re ÷ Số đơn, gồm Admob)", SRC_BM + " + " + SRC_PKG)
    add("A3_hồi_quy_log_từng_nhân_tố", f"mốc {default_name}", "Re T6/2027 đà có ARPPU tăng (ARPPU và Số đơn/ngày cùng theo đà hồi quy từ điểm T10; tham khảo, KHÔNG đạt được nếu giữ giá)", re_t6_both, "VND", None,
        "ngoại suy từ điểm cuối T10, ARPPU vượt trần gói năm; so với KPI T6", SRC_BM + " + " + SRC_PKG)
    add("A3_hồi_quy_log_từng_nhân_tố", f"mốc {default_name}", "Re H1/2027 đà có ARPPU tăng (ARPPU và Số đơn/ngày cùng theo đà hồi quy từ điểm T10; tham khảo, KHÔNG đạt được nếu giữ giá)", re_h1_both, "VND", None,
        f"ngoại suy từ điểm cuối T10; ARPPU theo đà vượt trần gói năm ở: {', '.join('T' + str(i_ + 1) for i_ in range(6) if float(plan_default.iloc[i_][COL_ARPPU_TREND]) > ARPPU_CEIL) or 'không tháng nào'}; so với KPI H1",
        SRC_BM + " + " + SRC_PKG)

    # --- E: gia han goi nam - bang chung tu KB + dong gop cua ke hoach ---------------------------
    add("E_gia_hạn_gói_năm", "KB: số đo", "người mua gói năm đủ 1 năm (đến 19/10/2026)", 17, "người", 17, KB_RENEW["n_du_1_nam"], KB_RENEW_SRC)
    add("E_gia_hạn_gói_năm", "KB: số đo", "người đã gia hạn trong nhóm đó", np.nan, "", 17, f"{KB_RENEW['gia_han']}; {KB_RENEW['do_tin']}", KB_RENEW_SRC)
    add("E_gia_hạn_gói_năm", "KB: số đo", "nhóm này có đại diện không", np.nan, "", 17, KB_RENEW["mau_khong_dai_dien"], KB_RENEW_SRC)
    add("E_gia_hạn_gói_năm", "KB: cận trên gián tiếp", "gia hạn tối đa suy từ tỉ lệ tắt tự gia hạn 30 ngày đầu", np.nan, "", 47, KB_RENEW["can_tren_gian_tiep"], KB_RENEW_SRC)
    add("E_gia_hạn_gói_năm", "KB: khi nào có mẫu", "mẫu đủ để đo", np.nan, "", None, KB_RENEW["khi_nao_co_mau"], KB_RENEW_SRC)
    add("E_gia_hạn_gói_năm", "pkg: số lượt 'Renew User' của gói 1 năm", f"tổng từ 04/2026 đến {pkg_last.day:02d}/{pkg_last.month:02d}", float(y_ren_orders), "lượt", None,
        "KHÔNG khớp với 2-3 người gia hạn của KB: hai cách đếm chưa đối soát (cơ chế chưa kiểm); giá 1 lượt dùng cho cột Re gia hạn gói năm lấy từ số này", SRC_PKG)
    add("E_gia_hạn_gói_năm", "pkg: đơn gói năm mới T1-T6/2026", "tổng (đến hạn gia hạn trong H1/2027)", float(yearly_h1), "đơn", None,
        "T1 18, T2 31, T3 80, T4 51, T5 65, T6 92; KB đếm từ DB admin ra T2 = 34, T3 = 84 (khác nguồn đếm)", SRC_PKG)
    uplift_h1 = float(plan_default["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"].sum())
    for _, r_ in plan_default.iterrows():
        add("E_gia_hạn_gói_năm", f"kế hoạch {r_['thang']}", "tăng đơn do CR (Số đơn kế hoạch - User x %CR_Tổng mốc)",
            float(r_["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"]), "đơn", None, "tách theo thứ tự: User trước, CR sau", "tính từ kpi_h1_2027.csv")
        for rt in RENEW_YEAR_RATES:
            tg = f"{int(rt*100)}%"
            add("E_gia_hạn_gói_năm", f"kế hoạch {r_['thang']}", f"gia hạn gói năm @{tg}: đơn", float(r_[f"đơn gia hạn gói năm @{tg}"]), "đơn", None,
                f"đỡ {pct(float(r_[f'gia hạn gói năm @{tg} đỡ % phần tăng đơn do CR']),1)} phần tăng đơn do CR; giảm {pct(float(r_[f'gia hạn gói năm @{tg} giảm % đơn mới cần có']),1)} đơn mới cần có",
                "tính từ kpi_h1_2027.csv")
    for rt in RENEW_YEAR_RATES:
        tg = f"{int(rt*100)}%"
        add("E_gia_hạn_gói_năm", "kế hoạch H1/2027", f"gia hạn gói năm @{tg}: tổng đơn", float(plan_default[f"đơn gia hạn gói năm @{tg}"].sum()), "đơn", None,
            f"đỡ {pct(float(plan_default[f'đơn gia hạn gói năm @{tg}'].sum()) / uplift_h1, 1)} của {vn(uplift_h1)} đơn tăng do CR cả H1", "tính từ kpi_h1_2027.csv")

    # --- F: gia dinh "ARPPU phang" - gia / co cau goi di chuyen CR va ARPPU nguoc chieu (KB) ----------
    add("F_giả_định_ARPPU_phẳng", "ẩn gói tuần 24/07/2026", "đơn mới trên lượt tải trước -> sau", np.nan, "", None,
        "2,89% -> 1,35% (p = 0,014); mỗi cửa sổ 12-36 đơn", KB_PRICE_SRC.split(" + ")[0])
    add("F_giả_định_ARPPU_phẳng", "bật gói tuần 22/06/2026", "đơn mới trên lượt tải trước -> sau", np.nan, "", None,
        "1,93% -> 2,04% (p = 0,88): kết quả trái với lần ẩn; KB kết luận giả thuyết 'gói tuần có ích' chưa quyết được", KB_PRICE_SRC.split(" + ")[0])
    add("F_giả_định_ARPPU_phẳng", "US tăng giá gói 1Y ưu đãi 30/09/2026", "đơn mới Y.offer trên 100 lượt tải trước -> sau", np.nan, "", 4,
        "2,15 -> 0,60 (-72%) trong khi proceeds mỗi đơn $19,60 -> $25,90 (+32%); chỉ 4 ngày, 4 đơn sau tăng; 🟡 Likely; 05-07/10 US đặt lại intro $27,99",
        KB_PRICE_SRC.split(" + ")[1])
    add("F_giả_định_ARPPU_phẳng", "kết luận cho kế hoạch", "ARPPU phẳng = giả định giữ nguyên cơ cấu gói và giá", np.nan, "", None,
        "đổi gói/giá đi kèm CR và ARPPU di chuyển ngược chiều (quan sát, không chứng minh nhân quả): chia 70/30 trên CR chỉ đúng nếu cơ cấu gói và giá không đổi; mức tin T1 cho số đo, T4 cho kết luận", KB_PRICE_SRC)

    # --- G: CR don moi (don moi / User tong) -----------------------------------------------------
    cr_new_hist = [float(r["CR đơn mới"]) for r in base_rows]                         # lich su: don moi / New User Tong
    add("G_CR_đơn_mới", "lịch sử T4-T9", "CR đơn mới cao nhất (đơn mới ÷ New User Tổng)", max(cr_new_hist) * 100, "%", 6, f"tháng T{4 + int(np.argmax(cr_new_hist))}", SRC_PKG)
    add("G_CR_đơn_mới", "lịch sử T10", f"CR đơn mới mốc {default_name} (đơn mới ÷ User tổng)", moc_default["new_orders"] / moc_default["user"] * 100, "%", None,
        f"{vn(moc_default['new_orders'])} đơn mới / {vn(moc_default['user'])} User tổng; cao nhất lịch sử T4-T10", SRC_PKG)
    for _, r_ in plan_default.iterrows():
        add("G_CR_đơn_mới", f"kế hoạch {r_['thang']}", "CR đơn mới @30% (đơn mới ÷ User tổng)", float(r_["CR đơn mới @30% (đơn mới ÷ User tổng)"]) * 100, "%", None,
            f"bội số so với mốc {vn(float(r_['bội số CR đơn mới @30% so với mốc']),2)}; User x{vn(float(r_['bội số User so với mốc']),2)}; "
            f"tỉ trọng log trên đơn mới: User {pct(float(r_['tỉ trọng log User trên đơn mới @30%']),0)} / CR đơn mới {pct(float(r_['tỉ trọng log CR đơn mới @30%']),0)} "
            f"(chia 70/30 áp trên %CR_Tổng, %CR_Tổng x{vn(float(r_['bội số %CR_Tổng so với mốc']),2)})", "tính từ kpi_h1_2027.csv")

    # --- H: co cau goi va TRAN ARPPU theo gia hien tai ------------------------------------------------
    H_ = "H_trần_ARPPU_và_cơ_cấu_gói"
    lb4, lb10 = "T4/2026 (cả tháng)", f"T10/2026 (1-{pkg_last.day}/10)"
    for lb, pk in ((lb4, pk4), (lb10, pk10)):
        n_ord = int(pk["orders"])
        add(H_, lb, "ARPPU theo pkg (IAP Revenue ÷ Order number)", pk["arppu"], "VND", n_ord,
            "gồm cả đơn gia hạn; gần ARPPU BusMetrics (IAP ÷ Số đơn) cùng kỳ", SRC_PKG)
        add(H_, lb, "gói năm (1Y): tỉ trọng đơn", pk["y_share"] * 100, "%", n_ord, f"{int(pk['y_orders'])}/{n_ord} đơn", SRC_PKG)
        add(H_, lb, "gói năm (1Y): doanh thu/đơn", pk["a_y"], "VND", int(pk["y_orders"]),
            ("gồm SKU yearly_offer " + f"{int(pk['offer_orders'])} đơn ở {vn(pk['a_offer'])}") if pk["offer_orders"] > 0 else "SKU artasy_sub_yearly", SRC_PKG)
        add(H_, lb, "các gói còn lại (1M, 7D): doanh thu/đơn", pk["a_n"], "VND", int(pk["n_orders"]), "", SRC_PKG)
        add(H_, lb, "gói tuần (7D): tỉ trọng trong đơn không phải gói năm", pk["wk_share_non_y"] * 100, "%", int(pk["n_orders"]),
            f"{int(pk['wk_orders'])}/{int(pk['n_orders'])} đơn; gói tuần ẩn từ 24/07/2026 (knowledge-base/actions/all/pricing.md)", SRC_PKG)
    for m_ in range(4, 11):
        pk_ = pk_month[m_]
        add(H_, f"T{m_}/2026" + (f" (1-{pkg_last.day}/10)" if m_ == 10 else ""), "gói năm (1Y): tỉ trọng đơn, doanh thu/đơn, ARPPU pkg (theo tháng)", pk_["y_share"] * 100, "%", int(pk_["orders"]),
            f"gói năm {vn(pk_['a_y'])}/đơn; các gói còn lại {vn(pk_['a_n'])}/đơn; ARPPU pkg {vn(pk_['arppu'])}", SRC_PKG)
    add(H_, "T4 -> T10", "số bước tháng mà tỉ trọng gói năm tăng so với tháng trước", float(n_up_steps), "bước", len(y_share_series) - 1, UP_TXT, SRC_PKG)
    add(H_, "T4 -> T10", "ARPPU theo pkg: thay đổi", d_arppu_pk, "VND", None, f"{pct(pk10['arppu']/pk4['arppu']-1,0)}; từ {vn(pk4['arppu'])} lên {vn(pk10['arppu'])}", SRC_PKG)
    add(H_, "T4 -> T10", "gói năm: doanh thu/đơn thay đổi", (pk10["a_y"] / pk4["a_y"] - 1) * 100, "%", None,
        f"từ {vn(pk4['a_y'])} xuống {vn(pk10['a_y'])}: ARPPU tăng KHÔNG do giá/đơn gói năm tăng (đây là số không phụ thuộc cách tách cơ cấu/giá)", SRC_PKG)
    add(H_, "T4 -> T10", "hiệu ứng cơ cấu gói (trung bình hai cách tách)", mix_mid, "VND", None,
        f"tại giá T4 {vn(mix_at_t4_price)}, tại giá T10 {vn(mix_at_t10_price)}; bằng {pct(mix_at_t10_price/d_arppu_pk,0)} đến {pct(mix_at_t4_price/d_arppu_pk,0)} mức tăng ARPPU; "
        "tách 2 nhóm gói (1Y và còn lại)", SRC_PKG)
    add(H_, "T4 -> T10", "hiệu ứng giá/đơn trong cùng nhóm gói (trung bình hai cách tách)", price_mid, "VND", None,
        f"từ {vn(price_at_t10_mix)} đến {vn(price_at_t4_mix)} tuỳ cách tách: dấu phụ thuộc cách tách nên không dùng làm kết luận; "
        "nhóm 'còn lại' cũng đổi cơ cấu nội bộ (gói tuần giảm, gói tháng tăng)", SRC_PKG)
    for sh_, v_ in arppu_at_share.items():
        add(H_, f"giá/đơn T10, gói năm {int(sh_*100)}% đơn", "ARPPU tương ứng", v_, "VND", None,
            "trần = 100% đơn là gói năm" if sh_ == 1.0 else "giữ nguyên giá/đơn từng nhóm gói của T10", SRC_PKG)
    add(H_, "kết luận cho kế hoạch", "trần ARPPU theo giá hiện tại", ARPPU_CEIL, "VND", None,
        f"{CEIL_TXT}; trần đổi nếu có gói/giá mới (lifetime, giá theo vùng, Suites trong roadmap Monetization: chưa tính vào kế hoạch)", SRC_PKG)
    p6 = plan_default.iloc[5]
    add(H_, f"mốc {default_name}", "ARPPU T6/2027 theo đà hồi quy (mốc x (1+g)^8)", float(p6[COL_ARPPU_TREND]), "VND", None,
        f"vượt trần {vn(ARPPU_CEIL)} ({vn(float(p6['ARPPU theo đà hồi quy / trần']),2)} lần): không đạt được nếu giữ giá, kể cả khi mọi đơn là gói năm", SRC_BM + " + " + SRC_PKG)
    for _, r_ in plan_default.iterrows():
        add(H_, f"kế hoạch {r_['thang']}", "ARPPU cần có để đạt KPI nếu Số đơn/ngày theo đà hồi quy", float(r_[COL_ARPPU_NEED]), "VND", None,
            f"= {vn(float(r_['ARPPU cần có / trần']),2)} lần trần; cần gói năm {pct(float(r_[COL_Y_SHARE_NEED]),0)} đơn ở giá/đơn T10 (>100% nghĩa là không đạt được dù mọi đơn là gói năm)",
            "tính từ kpi_h1_2027.csv")
    check("H: tách cơ cấu/giá cộng đủ mức tăng ARPPU theo pkg T4->T10 (hai cách tách)",
          abs(mix_at_t4_price + price_at_t10_mix - d_arppu_pk) < 1 and abs(mix_at_t10_price + price_at_t4_mix - d_arppu_pk) < 1,
          f"tăng {vn(d_arppu_pk)}: cơ cấu {vn(mix_at_t4_price)} + giá {vn(price_at_t10_mix)}; hoặc cơ cấu {vn(mix_at_t10_price)} + giá {vn(price_at_t4_mix)}")
    check("H: ARPPU theo đà hồi quy T6/2027 vượt trần ARPPU theo giá hiện tại (câu 'không đạt được nếu giữ giá')",
          float(p6[COL_ARPPU_TREND]) > ARPPU_CEIL, f"{vn(float(p6[COL_ARPPU_TREND]))} so với trần {vn(ARPPU_CEIL)}")
    re_both_cols = float((plan_default["Số đơn theo đà hồi quy (T10 x (1+g)^k)"] * plan_default[COL_ARPPU_TREND]).sum())
    check("H: Số đơn theo đà x ARPPU theo đà (cột kpi_h1_2027.csv) = Re H1 đà có ARPPU tăng ở phần A3 (± 0,1%)", abs(re_both_cols / re_h1_both - 1) <= 0.001,
          f"{trieu(re_both_cols,1)} so với {trieu(re_h1_both,1)}")
    check("H: ARPPU mốc T10 (kế hoạch giữ phẳng) nằm dưới trần gói năm", moc_default["arppu"] < ARPPU_CEIL,
          f"{vn(moc_default['arppu'])} so với {vn(ARPPU_CEIL)}")
    check("H: tỉ trọng gói năm tăng và doanh thu/đơn gói năm giảm T4->T10 (tăng ARPPU là đổi cơ cấu, không phải giá gói năm tăng)",
          pk10["y_share"] > pk4["y_share"] and pk10["a_y"] < pk4["a_y"],
          f"tỉ trọng {pct(pk4['y_share'],1)} -> {pct(pk10['y_share'],1)}; doanh thu/đơn gói năm {vn(pk4['a_y'])} -> {vn(pk10['a_y'])}")

    check("A2: ARPPU luôn có tỉ trọng dương ở mọi mốc T4-T9 và mọi cách lấy T10 (18 tổ hợp)", min(s_all_arppu) > 0,
          f"thấp nhất {pct(min(s_all_arppu),0)}, cao nhất {pct(max(s_all_arppu),0)}; với {name_def}: {pct(min(s_def['ARPPU']),0)}-{pct(max(s_def['ARPPU']),0)}")
    check("A2: tỉ trọng User và %CR_Tổng đổi dấu theo mốc (với T10 trọn tháng)", (min(s_def["User"]) < 0 < max(s_def["User"])) and (min(s_def["%CR_Tổng"]) < 0 < max(s_def["%CR_Tổng"])),
          f"User {pct(min(s_def['User']),0)} đến {pct(max(s_def['User']),0)}; %CR_Tổng {pct(min(s_def['%CR_Tổng']),0)} đến {pct(max(s_def['%CR_Tổng']),0)}")

    ev_df = pd.DataFrame(ev)

    # -------------------------------------------------------------------------------------------
    # 9. GHI FILE
    # -------------------------------------------------------------------------------------------
    OUT.mkdir(parents=True, exist_ok=True)
    base_df.to_csv(OUT / "baseline_2026.csv", index=False, encoding="utf-8-sig")
    kpi_df.to_csv(OUT / "kpi_h1_2027.csv", index=False, encoding="utf-8-sig")
    feas_df.to_csv(OUT / "feasibility.csv", index=False, encoding="utf-8-sig")
    ev_df.to_csv(OUT / "evidence_weights.csv", index=False, encoding="utf-8-sig")

    # -------------------------------------------------------------------------------------------
    # 10. PHAT HIEN CHINH + SUMMARY
    # -------------------------------------------------------------------------------------------
    pd_ = plan_default
    t6 = pd_.iloc[5]
    t1 = pd_.iloc[0]
    max_user_hist = float(ser["User tổng"].max())
    max_cr_hist = float(ser["%CR_Tổng"].max())
    max_orders_day = float((ser["Số đơn"] / ser["so_ngay_ky"]).max())
    el_all_tr = elast["toàn app"]["trend"]
    el_us_tr = elast["US iOS"]["trend"]
    el_all_nt = elast["toàn app"]["no_trend"]
    el_us_nt = elast["US iOS"]["no_trend"]
    s9_re_bm = base_rows[5]["Re"]
    th = [r for r in feas_rows if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30"]
    flag_t6 = {r["chỉ số"]: r["cờ"] for r in th}
    n_over = sum(1 for v in flag_t6.values() if v == "VƯỢT MAX")
    floor_t6 = float(pd_.iloc[5][COL_CAGR])
    floor_t6_tr = float(pd_.iloc[5][COL_REG])
    floor_h1 = float(pd_[COL_CAGR].sum())
    floor_h1_tr = float(pd_[COL_REG].sum())
    floor_h1_alt = float(plan_alt[COL_CAGR].sum())
    da_arppu_tang_h1 = float(pd_[COL_DA_ARPPU_TANG].sum())            # duong CO ARPPU tang (tham khao, khong phai san)
    san_h1 = float(pd_[COL_SAN].sum())                                # SAN = duong ARPPU phang
    san_t6 = float(pd_.iloc[5][COL_SAN])
    san_h1_by_moc = {nm: float(p_[COL_SAN].sum()) for nm, p_ in plans.items()}
    da_arppu_tang_h1_by_moc = {nm: float(p_[COL_DA_ARPPU_TANG].sum()) for nm, p_ in plans.items()}
    need_t6, need_t1 = float(pd_.iloc[5][COL_ARPPU_NEED]), float(pd_.iloc[0][COL_ARPPU_NEED])
    ysh_need_t1, ysh_need_t6 = float(pd_.iloc[0][COL_Y_SHARE_NEED]), float(pd_.iloc[5][COL_Y_SHARE_NEED])
    over_ceil_need = [f"T{i_ + 1}" for i_ in range(6) if float(pd_.iloc[i_][COL_ARPPU_NEED]) > ARPPU_CEIL]
    arppu_trend_t6 = float(pd_.iloc[5][COL_ARPPU_TREND])
    arppu_sh_by_moc = {nm: float(x["arppu_share_slope"]) for nm, x in fls.items()}
    kpi_h1 = float(sum(KPI_RE))
    # CR don moi (don moi / User tong), tach log tren don moi, dong gop cua gia han nam (ke hoach mac dinh)
    cr_new_moc_def = moc_default["new_orders"] / moc_default["user"]
    cr_new_t6 = float(t6["CR đơn mới @30% (đơn mới ÷ User tổng)"])
    cr_new_hist_max_t4_t9 = max(float(r["CR đơn mới"]) for r in base_rows)
    sh_user_30 = pd_["tỉ trọng log User trên đơn mới @30%"].astype(float)
    sh_cr_30 = pd_["tỉ trọng log CR đơn mới @30%"].astype(float)
    uplift_t6 = float(t6["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"])
    uplift_h1_ = float(pd_["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"].sum())
    ren_y_t6 = {rt: float(t6[f"đơn gia hạn gói năm @{int(rt*100)}%"]) for rt in RENEW_YEAR_RATES}
    ren_y_h1 = {rt: float(pd_[f"đơn gia hạn gói năm @{int(rt*100)}%"].sum()) for rt in RENEW_YEAR_RATES}
    ren_orders = {rt: float(sum(yearly_new_2026.get(m, 0) for m in range(1, 7)) * rt) for rt in RENEW_YEAR_RATES}
    last10_days = t10_days_cal - t10_days_bm                       # so ngay sau ngay cuoi BusMetrics (22-31/10)
    sd_last = sales_day.loc[t10_end_bm]
    bm_last_day = bm_tot.loc[t10_end_bm]
    re_ok_per_day = ov_new["Re"] / ((t10_end_money - t10_start).days + 1)

    def lg(frm_, to_):
        return math.log(to_["re_day"] / frm_["re_day"])

    findings = []

    def fnd(cau: str, so, nguon: str, tin: str):
        findings.append({"câu": cau, "số": so, "nguồn": nguon, "mức tin": tin})

    SRC_ASC = ("products/AA/Raw Data/Business Metrics/ASC Sales/sales/AA_asc_sales_2026-10.csv + "
               "Play Sales/PlayGCS_Sales_2026-10.csv + Raw Data/FX/usdvnd_daily.csv")
    fnd(f"Re tháng 10/2026 trọn tháng là {vn(s10['re'])} VND (ASC + Play, quy VND theo tỷ giá ngày, trừ hoàn tiền), tăng {pct(s10['re']/s9['re']-1,1)} so với T9 cùng cách tính ({vn(s9['re'])}); "
        f"bằng {pct(s10['re']/PLAN_Q4_RE['2026-10'],0)} mục tiêu T10 của Plan Q4 ({trieu(PLAN_Q4_RE['2026-10'],0)}). Cách tính tái lập đúng T9 ({vn(s9['re'])}) và lệch {pct(s10['re']/UA_CHECK['re_t10']-1,3)} so với báo cáo UA tháng 10.",
        {"re_t10": f(s10["re"]), "re_t9_ascplay": f(s9["re"]), "plan_q4_t10": PLAN_Q4_RE["2026-10"], "so_don_t10": f(s10["orders"]),
         "don_moi": f(s10["new"]), "don_gia_han": f(s10["renew"])}, SRC_ASC, "T1 bản ghi")
    fnd(f"BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng không dùng thẳng được: ngày {t10_end_bm.day}/10 dở dang ({vn(float(bm_last_day['Số đơn']))} đơn, {vn(float(bm_last_day['Re']))} VND, User tổng {vn(float(bm_last_day['User tổng']))}) "
        f"trong khi ASC+Play cùng ngày có {vn(float(sd_last['orders']))} đơn, {vn(float(sd_last['re']))} VND; User tổng thiếu từ {(t10_end_user + pd.Timedelta(days=1)).day}/10; "
        f"cuối T9 cũng vậy (30/09 User tổng = {vn(float(bm_tot.loc['2026-09-30','User tổng']))} so với FO {vn(float(bm_tot.loc['2026-09-30','FO']))}). "
        f"Trên ngày đầy đủ (1-{t10_end_money.day}/10) ASC+Play lệch BusMetrics {pct(dev['Re'],2)} ở Re và {pct(dev['Số đơn'],2)} ở Số đơn, từng ngày không quá {pct(float(daily_gap),2)}.",
        {"dev_re_ngay_day_du": f(dev["Re"]), "dev_don_ngay_day_du": f(dev["Số đơn"]), "dev_re_nguyen_trang": f(dev_raw["Re"]),
         "re_ngay_21_bm": f(bm_last_day["Re"]), "re_ngay_21_ascplay": f(sd_last["re"])},
        "BusMetrics 2026 so với ASC/Play Sales, cmp từng ngày trong compute_kpi.py", "T1 bản ghi")
    fnd(f"Mốc quy tháng đổi theo cách lấy T10: BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng quy tháng {trieu(row_t10_bm['Re'])} ({pct(row_t10_bm['Re']/s10['re']-1,1)} so với trọn tháng); "
        f"BusMetrics ngày đầy đủ quy tháng {trieu(row_t10_bm_ok['Re'])} ({pct(row_t10_bm_ok['Re']/s10['re']-1,1)}); 10 ngày cuối tháng (22-31/10) đạt {trieu(s10_tail['re'])} tức {trieu(s10_tail['re']/last10_days,2)}/ngày, "
        f"so với {trieu(re_ok_per_day,2)}/ngày ở 1-{t10_end_money.day}/10.",
        {"re_bm_nguyen_trang_quy_thang": f(row_t10_bm["Re"]), "re_bm_day_du_quy_thang": f(row_t10_bm_ok["Re"]), "re_tron_thang": f(s10["re"]),
         "re_10_ngay_cuoi": f(s10_tail["re"])}, "baseline_2026.csv, ASC/Play Sales tháng 10", "T1 bản ghi")

    def dec_txt(frm_, to_, d_):
        return (f"Re/ngày nhân {vn(to_['re_day']/frm_['re_day'],2)}: ARPPU nhân {vn(to_['arppu']/frm_['arppu'],2)} ({vn(d_['la']/lg(frm_,to_)*100,0)}% log), "
                f"User/ngày nhân {vn(to_['user_day']/frm_['user_day'],2)} ({vn(d_['lu']/lg(frm_,to_)*100,0)}%), %CR_Tổng nhân {vn(to_['cr']/frm_['cr'],2)} ({vn(d_['lc']/lg(frm_,to_)*100,0)}%)")

    arppu_max_txt = (f"nguồn tăng lớn nhất ở cả {n_combos} tổ hợp mốc" if n_arppu_max == n_combos
                     else f"nguồn tăng lớn nhất ở {n_arppu_max}/{n_combos} tổ hợp mốc (ngoại lệ: {'; '.join(arppu_not_max)}, nơi %CR_Tổng hoặc User có phần lớn hơn)")
    fnd(f"Phân rã T4->T10 theo cách phiên chính đã tính (BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng): " + dec_txt(t4v, t10_bm_v, dec_bm_46) + ". "
        f"Với BusMetrics ngày đầy đủ: " + dec_txt(t4v, t10_ok_v, dec_ok_46) + ". "
        f"Với T10 trọn tháng (ASC+Play+GA4): " + dec_txt(t4v, t10_full_v, dec_f_46) + ". "
        f"Kết luận phụ thuộc mốc: đổi mốc đầu từ T4 sang T5..T9 (phần A2 của evidence_weights.csv), ARPPU luôn dương ở {n_combos}/{n_combos} tổ hợp mốc và là " + arppu_max_txt + " "
        f"({pct(min(s_def['ARPPU']),0)}-{pct(max(s_def['ARPPU']),0)} log với T10 trọn tháng; {pct(min(s_all_arppu),0)}-{pct(max(s_all_arppu),0)} trên cả ba cách lấy T10), "
        f"do đổi cơ cấu gói theo hướng tăng gói năm và có trần ({UP_TXT}): tỉ trọng gói năm trong đơn từ {pct(pk4['y_share'],1)} (T4, {int(pk4['y_orders'])}/{int(pk4['orders'])}) lên {pct(pk10['y_share'],1)} "
        f"(T10 1-{pkg_last.day}/10, {int(pk10['y_orders'])}/{int(pk10['orders'])}) khi doanh thu/đơn của gói năm lại giảm từ {vn(pk4['a_y'])} xuống {vn(pk10['a_y'])} "
        f"(ARPPU theo pkg {vn(pk4['arppu'])} -> {vn(pk10['arppu'])}; hiệu ứng cơ cấu bằng {pct(mix_at_t10_price/d_arppu_pk,0)}-{pct(mix_at_t4_price/d_arppu_pk,0)} mức tăng tuỳ cách tách). "
        f"{CEIL_TXT[0].upper() + CEIL_TXT[1:]}. Hồi quy log 7 tháng cho ARPPU {vn(fl_default['gm_arppu']*100,1)}%/tháng chỉ mô tả 2026, không ngoại suy được vì ARPPU T6/2027 theo đà = {vn(arppu_trend_t6)} vượt trần. "
        f"Phần của User ({pct(min(s_def['User']),0)} đến {pct(max(s_def['User']),0)}) "
        f"và %CR_Tổng ({pct(min(s_def['%CR_Tổng']),0)} đến {pct(max(s_def['%CR_Tổng']),0)}) đổi dấu theo mốc (ở mốc {', '.join(cr_gt_arppu) or 'không mốc nào'} %CR_Tổng lớn hơn ARPPU), "
        f"nên không dùng để suy ra trọng số 70/30. T4 là tháng lệch: User/ngày thấp nhất ({vn(min(ud),0)}), %CR_Tổng cao nhất ({pct(max(cd),2)}), ARPPU thấp nhất ({vn(min(ad))}), lúc gói tuần còn bán. "
        f"CR và ARPPU không độc lập: đổi gói/giá đi kèm chúng di chuyển ngược chiều (quan sát, xem giả định ARPPU phẳng bên dưới). Mức tin T2 (quan sát từ chỉ số, tương quan); số pkg T1 bản ghi.",
        {"nguyen_trang": {"re_x": f(t10_bm_v["re_day"] / t4v["re_day"]), "arppu_x": f(t10_bm_v["arppu"] / t4v["arppu"]), "user_x": f(t10_bm_v["user_day"] / t4v["user_day"]), "cr_x": f(t10_bm_v["cr"] / t4v["cr"])},
         "ngay_day_du": {"re_x": f(t10_ok_v["re_day"] / t4v["re_day"]), "arppu_x": f(t10_ok_v["arppu"] / t4v["arppu"]), "user_x": f(t10_ok_v["user_day"] / t4v["user_day"]), "cr_x": f(t10_ok_v["cr"] / t4v["cr"])},
         "tron_thang": {"re_x": f(t10_full_v["re_day"] / t4v["re_day"]), "arppu_x": f(t10_full_v["arppu"] / t4v["arppu"]), "user_x": f(t10_full_v["user_day"] / t4v["user_day"]), "cr_x": f(t10_full_v["cr"] / t4v["cr"])}},
        "baseline_2026.csv; evidence_weights.csv phần A", "T2 quan sát từ chỉ số")
    fnd(f"Phân rã T6->T10 (T10 trọn tháng): " + dec_txt(t6v, t10_full_v, dec_f_66) + f"; (BusMetrics ngày đầy đủ): " + dec_txt(t6v, t10_ok_v, dec_ok_66) + ".",
        {"tron_thang": {"re_x": f(t10_full_v["re_day"] / t6v["re_day"]), "arppu_x": f(t10_full_v["arppu"] / t6v["arppu"])}},
        "baseline_2026.csv; evidence_weights.csv phần A", "T2 quan sát từ chỉ số")
    fnd(f"Độ co giãn tuần của đơn mới theo New User trên {len(wk)} tuần ({weeks[0].day:02d}/{weeks[0].month:02d}-{(weeks[-1]+pd.Timedelta(days=6)).day:02d}/{(weeks[-1]+pd.Timedelta(days=6)).month:02d}): "
        f"toàn app {vn(float(el_all_tr['b'][1]),2)} (KTC95% {vn(float(el_all_tr['ci'][0][1]),2)} đến {vn(float(el_all_tr['ci'][1][1]),2)}) khi có biến xu hướng, {vn(float(el_all_nt['b'][1]),2)} khi không có; "
        f"US iOS {vn(float(el_us_tr['b'][1]),2)} (KTC95% {vn(float(el_us_tr['ci'][0][1]),2)} đến {vn(float(el_us_tr['ci'][1][1]),2)}) khi có biến xu hướng, {vn(float(el_us_nt['b'][1]),2)} khi không có. "
        f"Không hệ số nào có ý nghĩa thống kê (p nhỏ nhất {vn(min(float(m_['p'][1]) for e_ in elast.values() for m_ in (e_['trend'], e_['no_trend'])),2)}) và khoảng tin cậy đều trùm cả 0, nên chưa kết luận được đơn mới phản ứng với User mới hay không; "
        f"so 4 tuần đầu với 4 tuần cuối cửa sổ, đơn mới/tuần tăng {pct(float(wk['don_moi_all'].tail(4).mean()/wk['don_moi_all'].head(4).mean()-1),0)} khi New User/tuần tăng {pct(float(wk['new_user_all'].tail(4).mean()/wk['new_user_all'].head(4).mean()-1),0)}. Tương quan, không phải nhân quả.",
        {"all_trend": f(el_all_tr["b"][1]), "all_no_trend": f(el_all_nt["b"][1]), "us_trend": f(el_us_tr["b"][1]), "us_no_trend": f(el_us_nt["b"][1]), "n": len(wk)},
        "Sales Package Structure (đơn mới = Order number - Renew User) + BusMetrics New User Tổng", "T2 quan sát từ chỉ số")
    fnd(f"Mùa vụ Google Trends US nhóm coloring ({len(full_years)} năm đủ {full_years[0]}-{full_years[-1]}): H1 từ {vn(float(h1.min()),0)} (tháng {int(h1.idxmin())}) đến {vn(float(h1.max()),0)} (tháng {int(h1.idxmax())}), "
        f"T12 là {vn(float(grp.loc[12]),0)}, tháng thấp nhất cả năm là tháng {int(grp.idxmin())} ({vn(float(grp.min()),0)}); H1 trung bình bằng {vn(float(h1.mean()/grp.loc[12]),2)} lần T12.",
        {"h1_min": f(h1.min()), "h1_max": f(h1.max()), "t12": f(grp.loc[12])}, "Raw Data/Social Data/google_trends/gt_interest_over_time.csv (US, 5 năm)", "T3 nguồn ngoài (quan tâm tìm kiếm, không phải doanh thu)")
    fnd(f"Mốc mặc định ({default_name}): Re {vn(moc_default['re'])}, Số đơn {vn(moc_default['orders'])}, User tổng {vn(moc_default['user'])}, %CR_Tổng {pct(moc_default['cr'],2)}, ARPPU {vn(moc_default['arppu'])}. "
        f"Với ARPPU giữ phẳng, KPI T6/2027 ({trieu(KPI_RE[5])}) đòi G = {vn(t6['G (Re mục tiêu / Re mốc)'],2)}, User tổng {vn(t6['User tổng'])} ({vn(t6['User tổng']/max_user_hist,2)} lần mức cao nhất T4-T10 là {vn(max_user_hist)}), "
        f"%CR_Tổng {pct(t6['%CR_Tổng'],2)} (mức cao nhất T4-T10 là {pct(max_cr_hist,2)}), Số đơn/ngày {vn(t6['Số đơn/ngày'],1)} (mức cao nhất T4-T10 là {vn(max_orders_day,1)}).",
        {"G_T6": f(t6["G (Re mục tiêu / Re mốc)"]), "user_T6": f(t6["User tổng"]), "cr_T6": f(t6["%CR_Tổng"]), "orders_day_T6": f(t6["Số đơn/ngày"])},
        "kpi_h1_2027.csv, feasibility.csv", "T4 suy diễn có nhãn (công thức Leader đã duyệt)")
    fnd(f"Kiểm khả thi T6/2027 theo từng chỉ số của kế hoạch 70/30: " + ", ".join(f"{k}: {v}" for k, v in flag_t6.items()) + f" ({n_over}/{len(flag_t6)} chỉ số vượt mức cao nhất T4-T10).",
        flag_t6, "feasibility.csv", "T4 suy diễn có nhãn")
    fnd(f"Đơn mới/ngày cần có ở T6/2027 là {vn(t6['đơn mới/ngày cần có @30%'],1)} (gia hạn năm 30%) so với {vn(moc_default['new_orders']/moc_default['days'],1)} của mốc, tức nhân {vn(t6['bội số đơn mới/ngày @30% so với mốc'],1)}; "
        f"đơn gia hạn tháng/tuần giữ {vn(renew_nonyear_per_day,1)} đơn/ngày (trung bình từ 01/08 đến {pkg_last.day:02d}/{pkg_last.month:02d}).",
        {"don_moi_ngay_T6": f(t6["đơn mới/ngày cần có @30%"]), "hien_tai": f(moc_default["new_orders"] / moc_default["days"]), "renew_ngay": f(renew_nonyear_per_day)},
        "kpi_h1_2027.csv, Sales Package Structure", "T4 suy diễn có nhãn")
    fnd(f"Chia 70/30 áp trên %CR_Tổng, nhưng đơn gia hạn không tăng theo User nên %CR_Tổng chỉ cần nhân {vn(t6['bội số %CR_Tổng so với mốc'],2)} ở T6 "
        f"({pct(moc_default['cr'],2)} lên {pct(float(t6['%CR_Tổng']),2)}). Trên đơn mới (thứ marketing tác động được; gia hạn năm 30%), User nhân {vn(t6['bội số User so với mốc'],2)} và CR đơn mới "
        f"(đơn mới ÷ User tổng) nhân {vn(t6['bội số CR đơn mới @30% so với mốc'],2)} ở T6, tức khoảng 50/50: tỉ trọng log trên đơn mới mỗi tháng là User {pct(float(sh_user_30.min()),0)}-{pct(float(sh_user_30.max()),0)} "
        f"/ CR đơn mới {pct(float(sh_cr_30.min()),0)}-{pct(float(sh_cr_30.max()),0)} (T1 {pct(float(sh_user_30.iloc[0]),0)}/{pct(float(sh_cr_30.iloc[0]),0)}, T3 {pct(float(sh_user_30.iloc[2]),0)}/{pct(float(sh_cr_30.iloc[2]),0)}, "
        f"T6 {pct(float(sh_user_30.iloc[5]),0)}/{pct(float(sh_cr_30.iloc[5]),0)}). CR đơn mới phải đi từ {pct(cr_new_moc_def,2)} ở mốc ({vn(moc_default['new_orders'])}/{vn(moc_default['user'])}) lên "
        f"{pct(cr_new_t6,2)} ({vn(float(t6['đơn mới cần có @30%']))}/{vn(float(t6['User tổng']))}) và vượt mức cao nhất lịch sử T4-T10 ({pct(cr_new_moc_def,2)} chính là mốc T10; T4-T9 tối đa {pct(cr_new_hist_max_t4_t9,2)}). "
        f"Trong kế hoạch 70/30, CR gánh 30% trên %CR_Tổng nhưng gánh khoảng một nửa trên đơn mới. Mức tin T4 (công thức Leader đã duyệt).",
        {"bo_so_user_T6": f(t6["bội số User so với mốc"]), "bo_so_cr_don_moi_T6": f(t6["bội số CR đơn mới @30% so với mốc"]),
         "ti_trong_log_user_tren_don_moi_30": [f(x) for x in sh_user_30], "ti_trong_log_cr_don_moi_30": [f(x) for x in sh_cr_30],
         "cr_don_moi_moc": f(cr_new_moc_def), "cr_don_moi_T6_30": f(cr_new_t6), "cr_don_moi_cao_nhat_T4_T9": f(cr_new_hist_max_t4_t9),
         "bo_so_cr_tong_T6": f(t6["bội số %CR_Tổng so với mốc"])},
        "kpi_h1_2027.csv (cột CR đơn mới, tỉ trọng log trên đơn mới), baseline_2026.csv", "T4 suy diễn có nhãn (công thức Leader đã duyệt)")
    fnd(f"Gói năm: {int(yearly_h1)} đơn mới của T1-T6/2026 đến hạn gia hạn trong H1/2027; ở tỉ lệ gia hạn 15%/30%/45% là {vn(ren_orders[0.15],0)}/{vn(ren_orders[0.30],0)}/{vn(ren_orders[0.45],0)} đơn, "
        f"mỗi lượt khoảng {vn(yearly_renew_price)} VND net (BusMetrics, {int(y_ren_orders)} lượt 'Renew User' của gói 1 năm; ASC+Play T9-T10 cho {vn(asc_year_price)}). "
        f"Tỉ lệ gia hạn năm chưa đo được: knowledge-base/insights/subscription-renewal-cancel.md mục 2 (dòng 3 bảng Tóm tắt) ghi {KB_RENEW['gia_han']} trong {KB_RENEW['n_du_1_nam']}, mức tin 🟡; "
        f"đó là {KB_RENEW['mau_khong_dai_dien']}. Cận trên gián tiếp: {KB_RENEW['can_tren_gian_tiep']}. Mẫu đủ để đo: {KB_RENEW['khi_nao_co_mau']}, nghĩa là cổng 31/01/2027 chưa có số đo gia hạn năm. "
        f"Vì vậy 15% là mức duy nhất bám dữ liệu (điểm đo 11-17%, n nhỏ, mẫu không đại diện); 30% và 45% là kịch bản lạc quan chưa có điểm đo nào đỡ "
        f"(nằm dưới cận trên 69%/83% nhưng cận trên không phải số đo).",
        {"don_nam_H1_2026": f(yearly_h1), "gia_han_15_30_45": [f(ren_orders[r]) for r in RENEW_YEAR_RATES], "gia_moi_luot": f(yearly_renew_price),
         "kb_nguon": KB_RENEW_SRC, "kb": KB_RENEW},
        f"Sales Package Structure (SubDuration=1Y, Renew Rev/Renew User) + {KB_RENEW_SRC}", "T1 bản ghi (số đơn, số đo KB) · T4 (30%/45% là kịch bản, chưa đo được)")
    fnd(f"Gia hạn gói năm đóng góp ít vào phần tăng đơn do CR (tách theo thứ tự User trước, CR sau; phần tăng do CR = Số đơn kế hoạch − User kế hoạch × %CR_Tổng mốc): ở T6/2027 là {vn(uplift_t6,0)} đơn "
        f"({vn(float(t6['Số đơn']),0)} − {vn(float(t6['User tổng'])*moc_default['cr'],0)}), gia hạn gói năm @15%/30%/45% chỉ đỡ {vn(ren_y_t6[0.15],0)}/{vn(ren_y_t6[0.30],0)}/{vn(ren_y_t6[0.45],0)} đơn = "
        f"{pct(ren_y_t6[0.15]/uplift_t6,0)}/{pct(ren_y_t6[0.30]/uplift_t6,0)}/{pct(ren_y_t6[0.45]/uplift_t6,0)}; cả H1 là {vn(ren_y_h1[0.15],0)}/{vn(ren_y_h1[0.30],0)}/{vn(ren_y_h1[0.45],0)} đơn "
        f"trên {vn(uplift_h1_,0)} đơn tăng do CR = {pct(ren_y_h1[0.15]/uplift_h1_,0)}/{pct(ren_y_h1[0.30]/uplift_h1_,0)}/{pct(ren_y_h1[0.45]/uplift_h1_,0)}. "
        f"Gia hạn năm @30% giảm 'đơn mới cần có' ở T6 chỉ {vn(ren_y_t6[0.30],0)} đơn ({pct(ren_y_t6[0.30]/float(t6['đơn mới cần có @30%']),1)} của {vn(float(t6['đơn mới cần có @30%']),0)}). "
        f"Số của phase Số không ủng hộ câu 'khoảng một nửa CR đi qua gia hạn': phần lớn CR phải đến từ đơn mới (nội dung khoá, paywall, lý do quay lại), gia hạn gói năm chỉ là phần phụ "
        f"({pct(ren_y_t6[0.15]/uplift_t6,0)}-{pct(ren_y_t6[0.45]/uplift_t6,0)} ở T6 tuỳ tỉ lệ 15-45%). Mức tin T4 (suy diễn từ công thức đã duyệt và tỉ lệ gia hạn giả định).",
        {"tang_don_do_CR_T6": f(uplift_t6), "tang_don_do_CR_H1": f(uplift_h1_), "gia_han_nam_T6_15_30_45": [f(ren_y_t6[r]) for r in RENEW_YEAR_RATES],
         "gia_han_nam_H1_15_30_45": [f(ren_y_h1[r]) for r in RENEW_YEAR_RATES],
         "ti_le_dong_gop_T6": [f(ren_y_t6[r] / uplift_t6) for r in RENEW_YEAR_RATES], "ti_le_dong_gop_H1": [f(ren_y_h1[r] / uplift_h1_) for r in RENEW_YEAR_RATES]},
        "kpi_h1_2027.csv (tăng đơn do CR, gia hạn gói năm đỡ %), evidence_weights.csv phần E", "T4 suy diễn có nhãn")
    fnd(f"Giả định ngầm của 'ARPPU giữ phẳng' ở {vn(moc_default['arppu'])}: giữ nguyên cơ cấu gói và giá. Trong dữ liệu 2026, đổi gói hoặc giá đi kèm CR và ARPPU di chuyển ngược chiều (quan sát, không chứng minh nhân quả): "
        f"ẩn gói tuần 24/07/2026 đi kèm đơn mới trên lượt tải từ 2,89% xuống 1,35% (p = 0,014; 12-36 đơn mỗi cửa sổ) nhưng lần bật gói tuần 22/06 cho 1,93% lên 2,04% (p = 0,88), "
        f"kết quả trái nhau nên KB ghi giả thuyết chưa quyết được (knowledge-base/actions/all/pricing.md); US tăng giá gói 1Y ưu đãi 30/09/2026 đi kèm đơn mới Y.offer trên 100 lượt tải từ 2,15 xuống 0,60 (-72%) "
        f"trong khi proceeds mỗi đơn tăng 32% ($19,60 lên $25,90), chỉ 4 ngày và 4 đơn sau khi tăng, mức tin 🟡 (knowledge-base/actions/us/pricing.md; từ 05-07/10 US đặt lại intro $27,99). "
        f"Vì vậy 'ARPPU phẳng và %CR_Tổng nhân {vn(t6['bội số %CR_Tổng so với mốc'],2)}' chỉ đúng nếu không đổi cơ cấu gói và giá; chia 70/30 trên CR không tách được khỏi quyết định giá.",
        {"arppu_phang": f(moc_default["arppu"]), "gia_dinh": "giữ nguyên cơ cấu gói và giá"}, KB_PRICE_SRC, "T1 bản ghi (số đo trong KB) · T4 (suy ra cho kế hoạch)")
    over_cagr = ", ".join(f"T{i+1}" for i in range(6) if float(pd_.iloc[i]["mục tiêu / đà CAGR (gồm ARPPU tăng)"]) <= 1.0005) or "không tháng nào"
    arppu_need_h1 = kpi_h1 / float(pd_["Số đơn theo đà hồi quy (T10 x (1+g)^k)"].sum())      # ARPPU trung binh ca H1 de Re = KPI neu So don theo da
    mix_txt = (f"tăng ARPPU 2026 là đổi cơ cấu gói theo hướng tăng gói năm và có trần ({UP_TXT}): tỉ trọng gói năm trong đơn {pct(pk4['y_share'],1)} (T4) -> {pct(pk10['y_share'],1)} (T10 1-{pkg_last.day}/10) "
               f"trong khi doanh thu/đơn của gói năm giảm {vn(pk4['a_y'])} -> {vn(pk10['a_y'])}; gói tuần (7D) chiếm {pct(pk4['wk_share_non_y'],0)} -> {pct(pk10['wk_share_non_y'],0)} đơn không phải gói năm "
               f"(gói tuần ẩn từ 24/07/2026, knowledge-base/actions/all/pricing.md; tương quan, chưa kết luận nhân quả)")
    fnd(f"Đà ngoại suy có ARPPU tăng ~{ARPPU_G_TXT}%/tháng chỉ là đường tham khảo, KHÔNG đạt được nếu giữ giá: ARPPU T6/2027 theo đà = {vn(arppu_trend_t6)}, vượt trần. "
        f"{CEIL_TXT[0].upper() + CEIL_TXT[1:]}. Re/ngày T4->T10 ({default_name}): CAGR {pct(fl_default['g'],1)}/tháng cho H1/2027 = {trieu(floor_h1,0)}, "
        f"hồi quy log {pct(fl_default['g_trend'],1)}/tháng = {trieu(floor_h1_tr,0)} (so với KPI {trieu(kpi_h1,0)}; CAGR bằng hoặc vượt KPI ở {over_cagr}); thấp hơn trong hai đường là {trieu(da_arppu_tang_h1,0)}. "
        f"Phần lớn của đà là ARPPU: hồi quy log từng nhân tố trên 7 tháng cho ARPPU {pct(fl_default['gm_arppu'],1)}/tháng, User/ngày {pct(fl_default['gm_user'],1)}, %CR_Tổng {pct(fl_default['gm_cr'],1)}, "
        f"nên ARPPU chiếm {pct(arppu_sh_by_moc[default_name],0)} đà (T10 trọn tháng / BusMetrics ngày đầy đủ / BusMetrics 1-21/10 nguyên trạng: " + " / ".join(pct(arppu_sh_by_moc[n_],0) for n_ in (default_name, "T10_BM_ngay_day_du_quy_thang", "T10_BM_1-21_quy_thang")) + "; "
        f"User {pct(min(x['gm_user'] for x in fls.values()),1)} đến {pct(max(x['gm_user'] for x in fls.values()),1)}/tháng, %CR_Tổng {pct(min(x['gm_cr'] for x in fls.values()),1)} đến {pct(max(x['gm_cr'] for x in fls.values()),1)}/tháng); "
        + mix_txt + ". "
        f"Kế hoạch giữ ARPPU phẳng nên đường có ARPPU tăng và kế hoạch không so được với nhau. CAGR còn bị bước nhảy T10 đẩy lên: T4->T9 chỉ {pct(fl_default['g_t4_t9'],1)}/tháng, Re/ngày T9->T10 nhân {vn(fl_default['jump_t9_t10'],2)}. "
        f"Chỉ đường ARPPU phẳng mới là SÀN: ARPPU phẳng ở {vn(moc_default['arppu'])}, Số đơn/ngày = User x CR tăng {pct(fl_default['gm_orders'],1)}/tháng theo hồi quy log cho H1 = {trieu(san_h1,0)} và T6/2027 = {trieu(san_t6,0)}"
        f" (T10 trọn tháng / BusMetrics ngày đầy đủ / BusMetrics 1-21/10 nguyên trạng: " + " / ".join(trieu(san_h1_by_moc[n_], 0) for n_ in (default_name, "T10_BM_ngay_day_du_quy_thang", "T10_BM_1-21_quy_thang")) + "). "
        f"KPI {trieu(kpi_h1,0)} cao hơn đà ARPPU phẳng khoảng {pct(kpi_h1/san_h1-1,0)}. Nếu Số đơn/ngày chỉ theo đà hồi quy, đạt KPI đòi ARPPU từ {vn(need_t1)} ở T1 (gói năm {pct(ysh_need_t1,0)} đơn ở giá/đơn T10, so với {pct(pk10['y_share'],1)} hiện nay) "
        f"lên {vn(need_t6)} ở T6 (gói năm {pct(ysh_need_t6,0)} đơn; trên 100% nghĩa là vượt trần), trung bình H1 {vn(arppu_need_h1)} ({vn(arppu_need_h1/ARPPU_CEIL,2)} lần trần {vn(ARPPU_CEIL)}); vượt trần ở {', '.join(over_ceil_need) or 'không tháng nào'}. "
        f"Đà tổng hồi quy (ARPPU và Số đơn/ngày cùng theo đà, ARPPU vượt trần ở T6) cho H1 = {trieu(re_h1_both,0)}, vẫn thấp hơn KPI {pct(kpi_h1/re_h1_both-1,0)}; chỉ đường CAGR ({trieu(floor_h1,0)}, gồm bước nhảy T10) gần KPI. "
        f"Vì vậy không thể chỉ trông vào ARPPU để khép khoảng cách KPI - SÀN nếu giữ giá: phần còn lại phải đến từ Số đơn vượt đà (User x CR, đúng hướng chia 70/30). "
        f"Mức tin T4 (ngoại suy); số pkg T1 bản ghi.",
        {"da_cagr_h1": f(floor_h1), "da_hoi_quy_h1": f(floor_h1_tr), "da_arppu_tang_thap_hon_h1": f(da_arppu_tang_h1), "san_arppu_phang_h1": f(san_h1),
         "san_arppu_phang_T6": f(san_t6), "kpi_h1": kpi_h1, "kpi_cao_hon_san_arppu_phang": f(kpi_h1 / san_h1 - 1),
         "tran_arppu_theo_gia_hien_tai": f(ARPPU_CEIL), "arppu_t6_theo_da": f(arppu_t6_trend), "arppu_t6_theo_da_so_voi_tran": f(arppu_trend_t6 / ARPPU_CEIL),
         "arppu_can_co_T1": f(need_t1), "arppu_can_co_T6": f(need_t6), "arppu_can_co_tb_H1": f(arppu_need_h1), "thang_arppu_can_co_vuot_tran": over_ceil_need,
         "arppu_theo_ti_trong_goi_nam": {"50%": f(arppu_at_share[0.50]), "75%": f(arppu_at_share[0.75]), "100%": f(arppu_at_share[1.00])},
         "co_cau_goi": {"ti_trong_goi_nam_T4": f(pk4["y_share"]), "ti_trong_goi_nam_T10": f(pk10["y_share"]), "don_goi_nam_T4": f(pk4["y_orders"]), "don_T4": f(pk4["orders"]),
                        "don_goi_nam_T10": f(pk10["y_orders"]), "don_T10": f(pk10["orders"]), "doanh_thu_moi_don_goi_nam_T4": f(pk4["a_y"]), "doanh_thu_moi_don_goi_nam_T10": f(pk10["a_y"]),
                        "doanh_thu_moi_don_con_lai_T4": f(pk4["a_n"]), "doanh_thu_moi_don_con_lai_T10": f(pk10["a_n"]), "arppu_pkg_T4": f(pk4["arppu"]), "arppu_pkg_T10": f(pk10["arppu"]),
                        "hieu_ung_co_cau_tai_gia_T4": f(mix_at_t4_price), "hieu_ung_co_cau_tai_gia_T10": f(mix_at_t10_price),
                        "hieu_ung_gia_tai_co_cau_T10": f(price_at_t10_mix), "hieu_ung_gia_tai_co_cau_T4": f(price_at_t4_mix), "tang_arppu_pkg": f(d_arppu_pk),
                        "pkg_ngay_cuoi_T10": pkg_last.date().isoformat()},
         "g_cagr": f(fl_default["g"]), "g_cagr_T4_T9": f(fl_default["g_t4_t9"]), "buoc_nhay_T9_T10": f(fl_default["jump_t9_t10"]),
         "hoi_quy_arppu": f(fl_default["gm_arppu"]), "hoi_quy_user": f(fl_default["gm_user"]), "hoi_quy_cr": f(fl_default["gm_cr"]), "hoi_quy_so_don_ngay": f(fl_default["gm_orders"]),
         "ti_trong_arppu_trong_da": {nm: f(v) for nm, v in arppu_sh_by_moc.items()},
         "re_T6_da_co_arppu_tang": f(re_t6_both), "re_H1_da_co_arppu_tang": f(re_h1_both), "kpi_cao_hon_da_tong_hoi_quy": f(kpi_h1 / re_h1_both - 1),
         "goi_nam_can_co_T1_T6": [f(ysh_need_t1), f(ysh_need_t6)],
         "san_arppu_phang_h1_theo_moc": {nm: f(v) for nm, v in san_h1_by_moc.items()}, "da_arppu_tang_thap_hon_h1_theo_moc": {nm: f(v) for nm, v in da_arppu_tang_h1_by_moc.items()},
         "g_cagr_moc_thay_the": f(fl_alt["g"]), "da_cagr_h1_moc_thay_the": f(floor_h1_alt)},
        "kpi_h1_2027.csv, baseline_2026.csv, evidence_weights.csv phần A3 và H, Sales Package Structure", "T4 suy diễn có nhãn (ngoại suy) · số pkg T1 bản ghi")
    fnd(f"ARPU trong file KPI tăng từ {vn(KPI_ARPU[0])} (T1) đến {vn(KPI_ARPU[5])} (T6), còn ARPPU giữ phẳng ở {vn(moc_default['arppu'])}: Số đơn của kế hoạch 70/30 thấp hơn Số đơn file KPI ở "
        + (", ".join(f"T{i+1}" for i in range(6) if float(pd_.iloc[i]['Số đơn']) < KPI_ORDERS[i]) or "không tháng nào") + " và cao hơn ở "
        + (", ".join(f"T{i+1}" for i in range(6) if float(pd_.iloc[i]['Số đơn']) >= KPI_ORDERS[i]) or "không tháng nào")
        + f" (T6: {vn(float(pd_.iloc[5]['Số đơn']))} so với {vn(KPI_ORDERS[5])} đơn).",
        {"so_don_ke_hoach": [f(x) for x in pd_["Số đơn"]], "so_don_file_KPI": KPI_ORDERS, "arppu_phang": f(moc_default["arppu"]), "arpu_file_KPI": KPI_ARPU},
        "kpi_h1_2027.csv, file 05-Plan-So-2027.xlsx (khai ở compute_kpi.py)", "T4 suy diễn có nhãn")
    fnd(f"File KPI: User x %CR ≈ {vn(float(np.mean([KPI_USER[i]*KPI_CR[i]/KPI_ORDERS[i] for i in range(6)])),2)} x Số đơn (CR trong file không cùng định nghĩa CR_Tổng), User tổng T1 = {vn(KPI_USER[0])} "
        f"so với mức cao nhất T4-T10 {vn(max_user_hist)}; mốc \"Năm trước\" {trieu(KPI_PRIOR_YEAR_RE)} khác BusMetrics T9 {trieu(s9_re_bm,2)}.",
        {"ty_so_user_cr_so_don": f(float(np.mean([KPI_USER[i] * KPI_CR[i] / KPI_ORDERS[i] for i in range(6)]))), "user_t1_file": KPI_USER[0]},
        "file 05-Plan-So-2027.xlsx (khai ở compute_kpi.py), BusMetrics T9", "T2 quan sát")
    fnd(f"User đúng tệp (US+GB+CA+AU, iOS) chiếm {pct(moc_default['dung_tep']/moc_default['user'],1)} User tổng ở mốc {default_name} "
        f"({vn(moc_default['dung_tep'])}/{vn(moc_default['user'])}); riêng US iOS tạo {pct(base_rows[5]['tỉ trọng Re US iOS'],0)} Re ở T9 (BusMetrics).",
        {"share_dung_tep": f(moc_default["dung_tep"] / moc_default["user"])}, "GA4 ga4_fo_country_daily + BusMetrics By Country/US iOS", "T2 quan sát từ chỉ số")

    bad_txt = ", ".join(d.strftime("%d/%m") for d in bad_days.index)
    caveats = [
        f"Quy tắc chọn mốc: ngưỡng 3% áp cho Re và Số đơn trên ngày BusMetrics còn đầy đủ (1-{t10_end_money.day}/10); đạt ({pct(dev['Re'],2)} và {pct(dev['Số đơn'],2)}). "
        f"User tổng của bản trọn tháng là GA4 first_open, lệch {pct(dev['User tổng'],1)} so với User tổng BusMetrics trên 1-{t10_end_user.day}/10 (hai cách đếm; tỉ lệ giữa chúng đổi theo cửa sổ: "
        f"cột FO của BusMetrics khớp GA4 {pct(dev_fo,2)}). Nếu áp ngưỡng 3% cả cho User thì mốc mặc định sẽ không phải bản trọn tháng; cả ba mốc đều có trong kpi_h1_2027.csv.",
        f"BusMetrics có ngày dở dang: {bad_txt} (User tổng < 80% FO hoặc Re/đơn lệch ASC+Play). Số T4-T9 giữ nguyên để khớp Plan Q4; T9 bị ảnh hưởng ({sep_note or 'không có ngày lỗi trong T9'}).",
        f"User tổng T10 trọn tháng (GA4) và User T4-T9 (BusMetrics New User + Returning) khác cách đếm: %CR_Tổng T10 trọn tháng = {pct(t10f['%CR_Tổng'],2)}, BusMetrics ngày đầy đủ quy tháng {pct(row_t10_bm_ok['%CR_Tổng'],2)}, "
        f"BusMetrics 1-{t10_end_bm.day}/10 nguyên trạng {pct(row_t10_bm['%CR_Tổng'],2)} (bị thổi phồng vì User thiếu ở các ngày cuối).",
        "Admob không có trong ASC/Play nên Re T10 trọn tháng không gồm Admob (Admob chiếm khoảng 0,2% Re ở BusMetrics); các bản BusMetrics có Admob, nên User x CR x ARPPU lệch Re đúng bằng tỉ trọng Admob của mốc.",
        f"User Ads / User Organic của T10 trọn tháng ({vn(user_ads_t10)} / {vn(user_org_t10)}, tỉ trọng User Ads {pct(ads_share_t10,1)}) là số của báo cáo UA tháng 10 ({UA_REPORT_SRC}; T1 bản ghi), "
        f"không phải ước tính. User Ads của báo cáo UA = Install Meta + TikTok + AppLovin + ASA + user GA4 google/cpc; User Organic = User tổng GA4 - User Ads.",
        f"User đúng tệp T4-T9: US iOS lấy từ BusMetrics; GB/CA/AU iOS = Total User theo nước (BusMetrics By Country, tới 29/09) x tỉ lệ iOS tháng 9; T10 BusMetrics = US iOS x tỉ lệ GB+CA+AU/US iOS của GA4 cùng cửa sổ ({vn(r_oct_user,3)}). "
        f"Kiểm T9: cùng tỉ lệ theo GA4 03-30/09 là {vn(r_sep,3)} (theo By Country: {vn(float((base_rows[5]['user đúng tệp'] - float(bm_us.loc['2026-09-01':'2026-09-30','User tổng'].sum())) / float(bm_us.loc['2026-09-01':'2026-09-30','User tổng'].sum())),3)}).",
        f"Đơn gia hạn của các bản BusMetrics quy tháng được ngoại suy từ tốc độ ngày của pkg tới {pkg_last.day:02d}/{pkg_last.month:02d} (pkg ngắn hơn BusMetrics vài ngày).",
        f"Tỉ lệ gia hạn gói năm chưa đo được nên tính 3 mức 15/30/45%. Nguồn: {KB_RENEW_SRC}: {KB_RENEW['gia_han']} trong {KB_RENEW['n_du_1_nam']}, {KB_RENEW['do_tin']}; "
        f"nhóm đó là {KB_RENEW['mau_khong_dai_dien']}. 15% là mức duy nhất bám dữ liệu; 30% và 45% là kịch bản lạc quan chưa có điểm đo (cận trên gián tiếp 69%/83% không phải số đo). "
        f"Mẫu đủ để đo: {KB_RENEW['khi_nao_co_mau']}, nên cổng 31/01/2027 chưa đo được gia hạn năm. "
        f"Số lượt 'Renew User' của gói 1 năm trong Sales Package Structure ({int(y_ren_orders)}) không khớp với 2-3 người gia hạn của KB: hai cách đếm chưa đối soát (chưa kiểm cơ chế). "
        f"Số đơn gói năm mới theo tháng cũng khác nguồn đếm (pkg T2 31, T3 80; KB đếm từ DB admin T2 34, T3 84).",
        f"Số liệu độ co giãn ghi ở phiên chính khớp hai mô hình khác nhau: toàn app {vn(float(el_all_nt['b'][1]),2)} là mô hình KHÔNG có biến xu hướng (có biến xu hướng: {vn(float(el_all_tr['b'][1]),2)}); US iOS {vn(float(el_us_tr['b'][1]),2)} là mô hình có biến xu hướng (không có: {vn(float(el_us_nt['b'][1]),2)}).",
        f"Chỉ số mùa vụ tính trên {len(full_years)} năm đủ ({full_years[0]}-{full_years[-1]}), trung bình 4 từ khóa: H1 {vn(float(h1.min()),0)}-{vn(float(h1.max()),0)}, T12 {vn(float(grp.loc[12]),0)}; dải H1 85-106 ghi ở phiên chính dùng cách chọn năm/từ khóa khác (T12 127-139 và T6 thấp nhất khớp).",
        f"Giá 1 lượt gia hạn gói năm lấy từ BusMetrics ({vn(yearly_renew_price)} VND, {int(y_ren_orders)} lượt 'Renew User' gói 1 năm, chưa đối soát với số gia hạn thật của KB); riêng ASC US T9-T10 là {vn(us_year_usd,2)} USD proceeds/lượt ≈ {vn(us_year_vnd)} VND (n = {int(us_year_n)}); gói năm 'offer' gia hạn ở mức giá thấp hơn gói năm thường.",
        f"Cách đếm User Ads: T9 BusMetrics {vn(base_rows[5]['User Ads'])} so với báo cáo UA {vn(UA_CHECK['user_ads_t9'])} (chênh {pct(dev_ads_t9,1)} số BusMetrics), nên chuỗi T4-T9 (BusMetrics) và T10 (báo cáo UA) cùng cách đếm; "
        f"mới đối soát được 1 tháng (T9), chưa đối soát T4-T8. BusMetrics 1-{t10_end_user.day}/10 cho tỉ trọng User Ads {pct(ads_share_bm_t10,1)}, "
        f"nhưng là mẫu {t10_end_user.day} ngày đầu tháng (trung bình {vn(ads_day_early)} User Ads/ngày), trước đợt tăng cuối tháng ({ads_late_txt} ở 19-21/10; trùng camp AppLovin 19/10, TikTok 21/10 và 26/10 trong báo cáo UA, chưa kết luận nhân quả) "
        f"nên không dùng cho T10. Tỉ trọng User Ads từng tháng: " + ", ".join(f"{k_} {pct(v_,1)}" for k_, v_ in ads_share_month.items())
        + f"; tỉ trọng gộp T7-T10 {pct(ads_actual_share,1)} (cột 'thực tế T7-T10' của kpi_h1_2027.csv = T7-T9 BusMetrics + T10 báo cáo UA). "
        f"Kế hoạch dùng tỉ trọng của file KPI ({pct(ads_share_kpi[0],1)}-{pct(ads_share_kpi[5],1)}) làm mặc định, gần tỉ trọng T9-T10 thực tế ({pct(ads_share_month['T9'],1)} và {pct(ads_share_month['T10'],1)}).",
        f"User đúng tệp của T10 trọn tháng là user mới GA4 iOS ở 4 nước ({vn(ga_dung_tep_oct)}); các tháng T4-T9 là User tổng BusMetrics (gồm Returning): trên ngày đầy đủ 1-{t10_end_user.day}/10 con số theo BusMetrics cao hơn GA4 {pct(-dev['user đúng tệp'],0)}.",
        f"'Đà ngoại suy' (CAGR và hồi quy log) có ARPPU tiếp tục tăng ~{ARPPU_G_TXT}%/tháng nên chỉ là đường tham khảo, KHÔNG đạt được nếu giữ giá (ARPPU T6/2027 theo đà {vn(arppu_trend_t6)} vượt trần {vn(ARPPU_CEIL)}) và không được gọi là sàn. "
        f"Chỉ đường ARPPU phẳng là SÀN: H1 = {trieu(san_h1,0)}; đường có ARPPU tăng (thấp hơn trong CAGR và hồi quy log) = {trieu(da_arppu_tang_h1,0)} chỉ để tham khảo. "
        f"Câu 'KPI nằm ở cận trên của đà hiện tại' và 'KPI cao hơn đà 8-20%' (plan mục 2.4, tính theo CAGR) không còn dùng; dùng: KPI {trieu(kpi_h1,0)} cao hơn đà ARPPU phẳng khoảng "
        f"{pct(kpi_h1/san_h1-1,0)}; nếu Số đơn/ngày chỉ theo đà, đạt KPI đòi ARPPU {vn(need_t1)}-{vn(need_t6)} (vượt trần gói năm {vn(ARPPU_CEIL)} ở {', '.join(over_ceil_need) or 'không tháng nào'}) "
        f"và đà tổng hồi quy ({trieu(re_h1_both,0)}) vẫn thấp hơn KPI {pct(kpi_h1/re_h1_both-1,0)} (mức tin T4, ngoại suy). "
        f"Ba cách lấy T10 cho đà ARPPU phẳng khác nhau (Số đơn/ngày tăng {pct(min(x['gm_orders'] for x in fls.values()),1)} đến {pct(max(x['gm_orders'] for x in fls.values()),1)}/tháng), xem san_arppu_phang_h1_theo_moc.",
        f"{CEIL_TXT[0].upper() + CEIL_TXT[1:]}. Tăng ARPPU T4->T10 là đổi cơ cấu gói (gói năm {pct(pk4['y_share'],1)} -> {pct(pk10['y_share'],1)} đơn) chứ không phải giá/đơn gói năm tăng "
        f"({vn(pk4['a_y'])} -> {vn(pk10['a_y'])}); trần đổi nếu roadmap Monetization ra gói/giá mới (lifetime, giá theo vùng, Suites), phần này không tính vào kế hoạch. "
        f"Gói năm và 'offer' trong pkg là doanh thu/đơn IAP gồm cả đơn gia hạn; pkg ngắn hơn BusMetrics (tới {pkg_last.day:02d}/{pkg_last.month:02d}).",
        f"Câu 'khoảng một nửa CR đi qua gia hạn' (plan mục 2(c) và C3) không được số ủng hộ: gia hạn gói năm @15-45% chỉ đỡ {pct(ren_y_t6[0.15]/uplift_t6,0)}-{pct(ren_y_t6[0.45]/uplift_t6,0)} phần tăng đơn do CR ở T6 "
        f"và {pct(ren_y_h1[0.15]/uplift_h1_,0)}-{pct(ren_y_h1[0.45]/uplift_h1_,0)} cả H1; phase Dựng/Kiểm dùng câu của phase Số (phần lớn CR phải đến từ đơn mới).",
        f"Mẫu số của CR đơn mới: lịch sử T4-T9 là đơn mới ÷ New User Tổng (BusMetrics), còn kế hoạch là đơn mới ÷ User tổng của mốc {default_name}; với mốc mặc định User tổng = user mới GA4 nên cùng nghĩa với lịch sử, "
        f"và mốc T10 ({pct(cr_new_moc_def,2)}) cũng là mức cao nhất lịch sử với cách chia ÷ User tổng (baseline_2026.csv có cả hai cột).",
        f"Phát hiện thêm, CHƯA sửa (ngoài danh sách lỗi): kế hoạch giữ đơn gia hạn tháng/tuần phẳng {vn(renew_nonyear_per_day,1)} đơn/ngày, nhưng gia hạn gói tuần giảm dần từ T8 "
        f"({vn(wk_ren_day[8],1)} / {vn(wk_ren_day[9],1)} / {vn(wk_ren_day[10],1)} đơn/ngày ở T8 / T9 / 1-{pkg_last.day:02d}/10) vì gói tuần ẩn từ 24/07/2026 (knowledge-base/actions/all/pricing.md); "
        f"gia hạn tháng+tuần gộp {vn(nonyear_ren_day[7],1)} / {vn(nonyear_ren_day[8],1)} / {vn(nonyear_ren_day[9],1)} / {vn(nonyear_ren_day[10],1)} đơn/ngày ở T7 / T8 / T9 / 1-{pkg_last.day:02d}/10. "
        f"Nếu giảm tiếp thì 'đơn mới cần có' cao hơn số trong kpi_h1_2027.csv.",
        "Độ co giãn tuần là hồi quy log-log trên 28 điểm, có tự tương quan theo thời gian và nhiều yếu tố đi kèm (đợt quảng cáo, mùa vụ); chỉ là quan sát tương quan.",
        "Chỉ số mùa vụ Google Trends là quan tâm tìm kiếm của từ khóa tại US (chuẩn hóa từng từ khóa), không phải nhu cầu mua; 5 năm gần nhất, loại tuần partial.",
        "Tỷ giá tiền tệ ngoài USD lấy từ currency-api qua jsDelivr (cùng nguồn với Raw Data/FX), lưu cache ở _build/fx_usd_cache.csv; USD/VND lấy từ Raw Data/FX/usdvnd_daily.csv (tới 30/10, ngày 31/10 dùng tỷ giá 30/10).",
    ] + WARNINGS

    def moc_json(m):
        return {k: (f(v) if isinstance(v, (int, float, np.floating)) else v) for k, v in m.items()}

    summary = {
        "tao_luc": dt.datetime.now().isoformat(timespec="seconds"),
        "san_pham": PRODUCT,
        "moc_chon": {
            "mac_dinh": default_name, "thay_the": alt_name, "ly_do": reason,
            "quy_tac": f"Mốc mặc định = T10/2026 trọn tháng (ASC+Play+GA4) nếu lệch BusMetrics phần chồng <= {GATE_PCT*100:.0f}% (áp cho Re và Số đơn, trên ngày BusMetrics đầy đủ); nếu không thì BusMetrics ngày đầy đủ quy tháng.",
            "cua_so_day_du": {"tien_don_den": t10_end_money.date().isoformat(), "user_den": t10_end_user.date().isoformat(), "ngay_do_dang": [d.date().isoformat() for d in bad_days.index]},
            "lech_phan_chong_ngay_day_du": {k: f(v) for k, v in dev.items()} | {"FO (BusMetrics) so voi GA4": f(dev_fo)},
            "lech_nguyen_trang_1_21": {k: f(v) for k, v in dev_raw.items()},
            "moc_mac_dinh": moc_json(moc_default),
            "moc_thay_the": moc_json(moc_alt),
            "moc_khac": {nm: moc_json(m) for nm, m in moc_all.items()},
        },
        "tai_lap_t10": {"re_ascplay": f(s10["re"]), "re_bao_cao_ua": UA_CHECK["re_t10"], "user_ga4": f(ga_user_oct),
                         "so_don": f(s10["orders"]), "don_moi": f(s10["new"]), "don_gia_han": f(s10["renew"]),
                         "re_t9_ascplay": f(s9["re"]), "re_t9_bm": f(s9_re_bm)},
        "tham_so_ke_hoach": {
            "trong_so_user": W_USER, "trong_so_cr": round(1 - W_USER, 10), "arppu": "phẳng ở mức mốc",
            "don_gia_han_thang_tuan_moi_ngay": f(renew_nonyear_per_day), "don_goi_nam_moi_2026_theo_thang": yearly_new_2026,
            "gia_1_luot_gia_han_nam_VND": f(yearly_renew_price), "gia_1_luot_gia_han_nam_ASC_Play_T9_T10": f(asc_year_price),
            "gia_1_luot_gia_han_nam_US_ASC_T9_T10": {"VND": f(us_year_vnd), "USD_proceeds": f(us_year_usd), "n": f(us_year_n)},
            "ti_le_gia_han_nam_3_muc": list(RENEW_YEAR_RATES), "CPI_VND": KPI_CPI_VND,
            "ti_trong_User_Ads_file_KPI": [f(x) for x in ads_share_kpi], "ti_trong_User_Ads_thuc_te_T7_T10": f(ads_actual_share),
            "ti_trong_User_Ads_thuc_te_T7_T10_cach_tinh": ADS_ACTUAL_NOTE,
            "ti_trong_User_Ads_theo_thang": {k_: f(v_) for k_, v_ in ads_share_month.items()},
            "User_Ads_T10_bao_cao_UA": {"user_ads": f(user_ads_t10), "user_organic": f(user_org_t10), "ti_trong": f(ads_share_t10), "nguon": UA_REPORT_SRC,
                                        "T9_BM_so_voi_UA": {"bm": f(base_rows[5]["User Ads"]), "ua": UA_CHECK["user_ads_t9"], "chenh_so_voi_BM": f(dev_ads_t9)}},
            "ti_trong_User_Ads_BM_1_18_10_khong_dung": {"ti_trong": f(ads_share_bm_t10), "user_ads_ngay_tb_dau_thang": f(ads_day_early), "user_ads_ngay_cuoi": ads_day_late},
            "CAGR_Re_ngay_T4_T10": {nm: f(fl_["g"]) for nm, fl_ in fls.items()} | {"hoi_quy_log_mac_dinh": f(fl_default["g_trend"])},
            "CAGR_Re_ngay_T4_T9": {nm: f(fl_["g_t4_t9"]) for nm, fl_ in fls.items()},
            "hoi_quy_log_tung_nhan_to_moi_thang": {nm: {"ARPPU": f(fl_["gm_arppu"]), "User_ngay": f(fl_["gm_user"]), "CR_Tong": f(fl_["gm_cr"]),
                                                       "So_don_ngay": f(fl_["gm_orders"]), "ti_trong_ARPPU_trong_da": f(fl_["arppu_share_slope"])} for nm, fl_ in fls.items()},
            "gia_dinh_ARPPU_phang": "giữ nguyên cơ cấu gói và giá; đổi gói/giá đi kèm CR và ARPPU di chuyển ngược chiều (T1 quan sát trong KB, không chứng minh nhân quả)",
            "gia_dinh_ARPPU_phang_nguon": KB_PRICE_SRC,
            "gia_han_nam_KB": KB_RENEW | {"nguon": KB_RENEW_SRC},
            "gia_han_thang_tuan_moi_ngay_theo_thang_2026": {"tuan_7D": {f"T{m}": f(v) for m, v in wk_ren_day.items()}, "thang_cong_tuan": {f"T{m}": f(v) for m, v in nonyear_ren_day.items()}},
        },
        "bang_muc_tieu": [
            {"thang": r["thang"], "re_muc_tieu": f(r["Re mục tiêu"]),
             "re_da_cagr_gom_arppu_tang": f(r[COL_CAGR]), "re_da_hoi_quy_gom_arppu_tang": f(r[COL_REG]),
             "re_da_arppu_tang_thap_hon_tham_khao": f(r[COL_DA_ARPPU_TANG]), "re_san_arppu_phang": f(r[COL_SAN]),
             "arppu_theo_da_tham_khao": f(r[COL_ARPPU_TREND]), "tran_arppu_theo_gia_hien_tai": f(r[COL_ARPPU_CEIL]), "arppu_can_co_de_dat_KPI": f(r[COL_ARPPU_NEED]),
             "G": f(r["G (Re mục tiêu / Re mốc)"]),
             "user_tong": f(r["User tổng"]), "user_dung_tep": f(r["User đúng tệp"]),
             "user_ads_ti_trong_file_KPI": f(r["User Ads (tỉ trọng theo file KPI)"]),
             "user_organic_ti_trong_file_KPI": f(r["User Organic (tỉ trọng theo file KPI)"]),
             "cr_tong": f(r["%CR_Tổng"]), "arppu": f(r["ARPPU (giữ phẳng)"]), "so_don": f(r["Số đơn"]),
             "don_gia_han_thang_tuan": f(r["đơn gia hạn tháng/tuần (ước tính)"]),
             "don_moi_can_co_gia_han_nam_15": f(r["đơn mới cần có @15%"]), "don_moi_can_co_gia_han_nam_30": f(r["đơn mới cần có @30%"]),
             "don_moi_can_co_gia_han_nam_45": f(r["đơn mới cần có @45%"]),
             "cr_don_moi_30": f(r["CR đơn mới @30% (đơn mới ÷ User tổng)"]), "cr_don_moi_moc": f(r["CR đơn mới (mốc: đơn mới ÷ User tổng)"]),
             "bo_so_cr_don_moi_30": f(r["bội số CR đơn mới @30% so với mốc"]), "bo_so_user": f(r["bội số User so với mốc"]),
             "ti_trong_log_user_tren_don_moi_30": f(r["tỉ trọng log User trên đơn mới @30%"]), "ti_trong_log_cr_don_moi_30": f(r["tỉ trọng log CR đơn mới @30%"]),
             "tang_don_do_CR": f(r["tăng đơn do CR (Số đơn - User x %CR_Tổng mốc)"]),
             "gia_han_nam_do_pct_tang_don_do_CR_15_30_45": [f(r[f"gia hạn gói năm @{int(rt*100)}% đỡ % phần tăng đơn do CR"]) for rt in RENEW_YEAR_RATES],
             "ngan_sach_ngam_dinh_de_xuat": f(r["ngân sách ngầm định = User Ads x CPI (đề xuất, chưa chốt)"])}
            for _, r in plan_default.iterrows()
        ],
        "phat_hien_chinh": findings,
        "canh_bao": caveats,
        "kiem": CHECKS,
        "gia_tri_thang_2026": {r["ky"]: {"Re": f(r["Re"]), "Số đơn": f(r["Số đơn"]), "User tổng": f(r["User tổng"]), "%CR_Tổng": f(r["%CR_Tổng"]), "ARPPU": f(r["ARPPU"])}
                                for r in base_rows + [row_t10_bm, row_t10_bm_ok, t10f]},
        "tep": [str(OUT / n) for n in ("baseline_2026.csv", "kpi_h1_2027.csv", "feasibility.csv", "evidence_weights.csv", "numbers_summary.json")],
    }
    (OUT / "numbers_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    # in tom tat ra man hinh
    print()
    print("MỐC MẶC ĐỊNH:", default_name, "|", reason)
    print(pd_[["thang", "Re mục tiêu", COL_DA_ARPPU_TANG, COL_SAN, "G (Re mục tiêu / Re mốc)", "User tổng", "User đúng tệp",
               "%CR_Tổng", "ARPPU (giữ phẳng)", "Số đơn", "đơn mới cần có @30%", "CR đơn mới @30% (đơn mới ÷ User tổng)"]].to_string(index=False))
    failed = [c for c in CHECKS if not c["dat"]]
    if failed:
        raise AssertionError("Kiểm thất bại: " + "; ".join(c["kiem"] for c in failed))


# ----------------------------------------------------------------------------------------------
# Phan phoi t (khong can scipy: chi dung pandas/numpy nhu requirements.txt)
# ----------------------------------------------------------------------------------------------
def _betacf(a: float, b: float, x: float) -> float:
    """Phan so lien tuc cua ham beta khuyet (Numerical Recipes)."""
    tiny, eps = 1e-300, 3e-14
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = tiny if abs(d) < tiny else d
    d = 1.0 / d
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c
        c = tiny if abs(c) < tiny else c
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = tiny if abs(d) < tiny else d
        c = 1.0 + aa / c
        c = tiny if abs(c) < tiny else c
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def _betai(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_two_sided_p(t: float, df: int) -> float:
    return _betai(df / 2.0, 0.5, df / (df + t * t))


def t_crit_975(df: int) -> float:
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_two_sided_p(mid, df) > 0.05:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def shapley(f0: dict, f1: dict) -> dict:
    """Ti trong Shapley cua tung nhan to trong thay doi cua tich cac nhan to (f0 -> f1). Tong = 1."""
    keys = list(f0)
    n = len(keys)

    def v(S: set) -> float:
        p = 1.0
        for k in keys:
            p *= f1[k] if k in S else f0[k]
        return p

    total = v(set(keys)) - v(set())
    phi = {}
    for k in keys:
        others = [x for x in keys if x != k]
        acc = 0.0
        for r in range(len(others) + 1):
            for S in itertools.combinations(others, r):
                wgt = math.factorial(len(S)) * math.factorial(n - len(S) - 1) / math.factorial(n)
                acc += wgt * (v(set(S) | {k}) - v(set(S)))
        phi[k] = acc / total
    return phi


if __name__ == "__main__":
    main()
