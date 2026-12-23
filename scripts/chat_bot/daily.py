"""Báo cáo NGÀY (lệnh /daily) của MỘT sản phẩm: Điểm chính (Kinh doanh · Chi phí · Ads · User) + phân rã tăng/giảm + Ads 4 nền tảng.

Chỉ ĐỌC dữ liệu đã kéo trên đĩa (bước kéo: `scripts/refresh_data.py`, lịch chạy gọi trước). Mỗi chỉ số so với:
  * hôm trước (ngày liền trước ngày số liệu),
  * TB ngày tuần = trung bình mỗi ngày của các ngày trong tuần (Chủ Nhật–Thứ Bảy) chứa ngày số liệu, tính TỚI TRƯỚC ngày đó
    (ngày số liệu là Chủ Nhật → lấy tuần liền trước); ngày thiếu số bị bỏ, tỉ lệ = tổng tử ÷ tổng mẫu của các ngày có đủ cả hai.
Công thức khớp báo cáo tuần (data.py): ARPU = Re ÷ Tổng đơn · %CR = Tổng đơn ÷ User tổng · Organic = User tổng − User Ads ·
  Me tổng = ME Ads + Non Ads + Booking + Branding + Tool + Lương NS + Thuế · CPI ads = ME Ads ÷ User Ads · Me/Re = Me tổng ÷ Re.

NGUỒN TRỄ NGÀY (đo 15/11/2026): Power BI về Re đủ tới D−3, User tổng tới D−4..D−6, Ads 4 nền tảng tới D−1. Vì vậy MỖI HÀNG tự
chọn "ngày số liệu" = ngày MỚI NHẤT ≤ hôm qua mà hàng đó đủ số (ghi ở cột Ngày), không điền số ước tính, không trộn ngày thiếu.
Ngày thiếu một nền tảng ở nguồn (vd chỉ có Web, chưa có iOS/Android) = ngày chưa đủ → bỏ, không cộng thiếu.

Phân rã (đóng góp cộng đúng bằng mức đổi): nguồn thu/khoản chi/kênh = hiệu từng phần; nhân tố User × %CR × ARPU và CPM × CTR × CR
dùng LMDI (log-mean Divisia, cộng đúng); CPI Ads tổng = giá từng kênh + cơ cấu kênh.
"""

from __future__ import annotations

import glob
import math
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from chat_bot import data as D  # noqa: E402
from chat_bot import report as R  # noqa: E402
from email_report.palette import PaletteError, load_palette  # noqa: E402
from email_report.shell import GROUP_NAME, Col, Email, Row, bold, toned  # noqa: E402
from product import raw_dir  # noqa: E402
from weekly_mkt_report import n  # noqa: E402

DASH = "—"
WEEKDAY_VI = ("Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật")
DEFAULTS = {"lookback_days": 10, "note_pct": 10.0, "top_drivers": 3, "cpi_split_pct": 5.0, "min_expected_share": 0.5}


def cfg_daily(gcfg: dict | None = None) -> dict:
    return {**DEFAULTS, **((gcfg or {}).get("daily") or {})}


def vn_day(d: date) -> str:
    return f"{d.day:02d}/{d.month:02d}"


def vn_full(d: date) -> str:
    return f"{WEEKDAY_VI[d.weekday()]} {d.day:02d}/{d.month:02d}/{d.year}"


# ── cửa sổ so sánh ───────────────────────────────────────────────
def avg_window(day: date, week_start: str = "sunday") -> tuple[date, date]:
    """Các ngày của tuần chứa `day`, từ đầu tuần tới TRƯỚC `day`; `day` là ngày đầu tuần → cả tuần liền trước."""
    wa, _ = D.week_of(day, week_start)
    return (wa - timedelta(days=7), wa - timedelta(days=1)) if day == wa else (wa, day - timedelta(days=1))


# ── tổng hợp một chỉ số trên một cửa sổ ──────────────────────────
def agg(T: pd.DataFrame, key: str, a: date, b: date, ratio: dict) -> tuple[float | None, int]:
    """(giá trị, số ngày có số). Số lượng/tiền = TB mỗi ngày; tỉ lệ = Σtử ÷ Σmẫu trên các ngày có đủ cả hai. Không có ngày nào → None."""
    x = T.loc[pd.Timestamp(a):pd.Timestamp(b)]
    if key in ratio:
        nk, dk = ratio[key]
        m = x[nk].notna() & x[dk].notna() & (x[dk] != 0)
        return (float(x.loc[m, nk].sum() / x.loc[m, dk].sum()), int(m.sum())) if m.any() else (None, 0)
    s = x[key].dropna()
    return (float(s.mean()), len(s)) if len(s) else (None, 0)


@dataclass
class Cell:
    ref: date | None = None  # ngày số liệu (ngày mới nhất ≤ ngày báo cáo mà hàng này đủ số)
    cur: float | None = None
    prev: float | None = None
    avg: float | None = None
    navg: int = 0
    win: tuple | None = None  # cửa sổ TB (a, b)


def resolve(T: pd.DataFrame, key: str, day: date, ratio: dict, lookback: int, week_start: str) -> Cell:
    for k in range(lookback + 1):
        ref = day - timedelta(days=k)
        v, _ = agg(T, key, ref, ref, ratio)
        if v is not None:
            wa, wb = avg_window(ref, week_start)
            prev, _ = agg(T, key, ref - timedelta(days=1), ref - timedelta(days=1), ratio)
            avg, navg = agg(T, key, wa, wb, ratio)
            return Cell(ref, v, prev, avg, navg, (wa, wb))
    return Cell()


# ── Kinh doanh (Power BI) theo ngày ──────────────────────────────
BI_RATIO = {"arpu": ("Re", "orders"), "cr": ("orders", "users"), "pct_organic": ("organic", "users"), "cpi_ads": ("me_ads", "ads_users"),
            "cpi_total": ("me_nosalary", "users"), "me_re": ("me_total", "Re")}


def _expected_pf(d: pd.DataFrame, col: str, anchor: date, share: float, win: int = 28, gap: int = 3) -> set:
    """Nền tảng mà cột `col` thường có số: có số ≥ `share` số ngày của 28 ngày đã lắng (cách `anchor` ≥ 3 ngày)."""
    x = d[(d.Date <= pd.Timestamp(anchor - timedelta(days=gap))) & (d.Date > pd.Timestamp(anchor - timedelta(days=gap + win)))]
    days = x.Date.nunique()
    if not days or col not in x:
        return set()
    ok = x[x[col].notna()].groupby("pf").Date.nunique()
    return {pf for pf, k in ok.items() if k >= share * days}


def bi_table(code: str, lo: date, hi: date, anchor: date, share: float = 0.5) -> tuple[pd.DataFrame, dict]:
    """Bảng ngày × chỉ số. Ngày chưa đủ nền tảng ở nguồn → NaN (không cộng thiếu). Trả (bảng, {họ: ngày đủ mới nhất})."""
    d, oh = D._load_bi_range(code, lo, hi)
    idx = pd.date_range(lo, hi)
    x = d[(d.Date >= pd.Timestamp(lo)) & (d.Date <= pd.Timestamp(hi))]
    nan = pd.Series(np.nan, index=idx)

    def per(col):
        if col not in x or not x[col].notna().any():
            return pd.DataFrame(index=idx)
        return x.groupby(["Date", "pf"])[col].sum(min_count=1).unstack("pf").reindex(idx)

    def dsum(col):
        return x.groupby("Date")[col].sum(min_count=1).reindex(idx) if col in x and x[col].notna().any() else nan

    def full(col) -> pd.Series:
        exp = _expected_pf(d, col, anchor, share)
        t = per(col)
        ok = [bool(exp) and all(pf in t.columns and pd.notna(t.at[day, pf]) for pf in exp) for day in idx]
        return pd.Series(ok, index=idx)

    f_rev, f_usr, f_adu, f_me = full("Re"), full("User tổng"), full("User Ads"), full("ME Ads Install")
    T = pd.DataFrame(index=idx)
    T["Re"] = dsum("Re").where(f_rev)
    T["IAP"] = dsum("IAP").fillna(0.0).where(f_rev)
    T["Admob"] = dsum("Admob").fillna(0.0).where(f_rev)
    purchase = dsum("Transfer") if "Transfer" in x and x["Transfer"].notna().any() else dsum("Web")
    T["Purchase"] = purchase.fillna(0.0).where(f_rev)
    od = per("Số đơn")
    odp = lambda p: od[p] if p in od.columns else nan  # noqa: E731
    T["orders"] = od.sum(axis=1, min_count=1).fillna(0.0).where(f_rev) if len(od.columns) else nan
    T["orders_iap"] = (odp("iOS").fillna(0.0) + odp("Adr").fillna(0.0)).where(f_rev)
    T["orders_ck"] = odp("Web").fillna(0.0).where(f_rev)
    T["users"] = dsum("User tổng").where(f_usr)
    T["new"] = dsum("New User Tổng").where(f_usr)
    T["ads_users"] = dsum("User Ads").where(f_adu)
    T["me_ads"] = dsum("ME Ads Install").where(f_me)
    T["me_non"] = dsum("ME Ads Non-Install").fillna(0.0).where(f_me)
    T["tax"] = dsum("Thuế").fillna(0.0).where(f_me)
    o = oh[(oh.Date >= pd.Timestamp(lo)) & (oh.Date <= pd.Timestamp(hi))].groupby("Date")[["ME Booking", "ME Branding", "ME Tool", "Lương NS"]].sum(min_count=1).reindex(idx)
    have = o["Lương NS"].notna()  # ngày có dòng chi phí chung; khoản không phát sinh (NaN) = 0
    for k, c in (("booking", "ME Booking"), ("branding", "ME Branding"), ("tool", "ME Tool"), ("salary", "Lương NS")):
        T[k] = o[c].fillna(0.0).where(have)
    T["me_total"] = T[["me_ads", "me_non", "booking", "branding", "tool", "salary", "tax"]].sum(axis=1, min_count=7)
    T["me_nosalary"] = T["me_total"] - T["salary"]
    T["returning"] = T["users"] - T["new"]
    T["organic"] = T["users"] - T["ads_users"]
    T = T.replace([np.inf, -np.inf], np.nan)
    latest = {name: (s[s].index.max().date() if s.any() else None) for name, s in (("rev", f_rev), ("usr", f_usr), ("ads_users", f_adu), ("me", f_me), ("oh", have))}
    return T, latest


# ── Ads 4 nền tảng theo ngày ─────────────────────────────────────
CHANNELS = (("asa", "Apple Search Ads", "apple search ads"), ("google", "Google Ads", None), ("meta", "Meta Ads", "facebook ads"), ("tiktok", "TikTok Ads", "tiktok ads"))
ADS_COLS = ("spend", "impression", "click", "conversion")
ADS_RATIO = {"ctr": ("click", "impression"), "cr": ("conversion", "click"), "cpi": ("spend", "conversion"), "cpm": ("spend_k", "impression")}


def _google_daily(code: str) -> pd.DataFrame:
    """Google Ads theo ngày (gộp mọi file campaign_daily: cùng campaign × ngày lấy file có ngày chốt mới nhất)."""
    cols = ("campaign.id", "segments.date", "metrics.costMicros", "metrics.conversions", "metrics.impressions", "metrics.clicks")
    frames = []
    for f in glob.glob(str(raw_dir("UA", "Paid Ads", "Google Ads", code=code) / f"google_ads_campaign_daily_*_{code}_*.csv")):
        try:
            z = pd.read_csv(f, encoding="utf-8-sig", usecols=lambda c: c in cols)
        except (ValueError, pd.errors.EmptyDataError):
            continue
        if len(z):
            z["_end"] = f[-14:-4]
            frames.append(z)
    if not frames:
        return pd.DataFrame(columns=["date", *ADS_COLS])
    z = pd.concat(frames).sort_values("_end").drop_duplicates(["campaign.id", "segments.date"], keep="last")
    z["date"] = pd.to_datetime(z["segments.date"])
    z = z.rename(columns={"metrics.costMicros": "spend", "metrics.conversions": "conversion", "metrics.impressions": "impression", "metrics.clicks": "click"})
    return z.groupby("date")[list(ADS_COLS)].sum()


def ads_tables(code: str, lo: date, hi: date) -> tuple[dict, dict]:
    """{kênh: bảng ngày × (spend, impression, click, conversion, spend_k)} + {kênh: ngày mới nhất có số}. Chỉ chiến dịch type=install."""
    idx = pd.date_range(lo, hi)
    cleaned = pd.read_csv(raw_dir("UA", "Paid Ads", "Cleaned", code=code) / f"paid_ads_{code}_all_cleaned.csv", parse_dates=["date"])
    cleaned = cleaned[cleaned["type"] == "install"]
    out, last = {}, {}
    for key, _name, ch in CHANNELS:
        g = _google_daily(code) if ch is None else cleaned[cleaned.channel == ch].groupby("date")[list(ADS_COLS)].sum()
        last[key] = g.index.max().date() if len(g) else None
        t = g.reindex(idx)
        t["spend_k"] = t["spend"] * 1000
        out[key] = t
    both = pd.concat([out[k][list(ADS_COLS)] for k, *_ in CHANNELS], axis=1, keys=[k for k, *_ in CHANNELS])
    full = both.xs("spend", axis=1, level=1).notna().all(axis=1)  # TỔNG chỉ cộng ngày đủ cả 4 nền tảng
    tot = sum(out[k][list(ADS_COLS)].fillna(0.0) for k, *_ in CHANNELS).where(full)
    tot["spend_k"] = tot["spend"] * 1000
    out["total"] = tot
    last["total"] = full[full].index.max().date() if full.any() else None
    return out, last


# ── phân rã ──────────────────────────────────────────────────────
def _L(x1: float, x0: float) -> float:
    return x1 if x1 == x0 else (x1 - x0) / math.log(x1 / x0)


def factor_split(total1: float, total0: float, f1: dict, f0: dict) -> dict | None:
    """LMDI: total = ∏ nhân tố → đóng góp từng nhân tố cộng đúng bằng total1 − total0. Cần mọi giá trị > 0."""
    if min([total1, total0, *f1.values(), *f0.values()]) <= 0:
        return None
    L = _L(total1, total0)
    return {k: L * math.log(f1[k] / f0[k]) for k in f1}


def common_mean(T: pd.DataFrame, keys: list[str], a: date, b: date) -> tuple[dict | None, int]:
    """TB mỗi ngày của từng khoá trên các ngày CÓ ĐỦ mọi khoá (để các phần cộng đúng bằng tổng)."""
    x = T.loc[pd.Timestamp(a):pd.Timestamp(b), keys].dropna()
    return ({k: float(x[k].mean()) for k in keys}, len(x)) if len(x) else (None, 0)


def split_add(T: pd.DataFrame, total: str, parts: dict, cur: tuple, base: tuple) -> dict | None:
    """Tổng = Σ phần: đóng góp từng phần = phần(kỳ này) − phần(kỳ so)."""
    keys = [total, *parts.values()]
    c, nc = common_mean(T, keys, *cur)
    b, nb = common_mean(T, keys, *base)
    if not c or not b:
        return None
    return {"cur": c[total], "base": b[total], "delta": c[total] - b[total], "n": nb,
            "parts": {lab: c[k] - b[k] for lab, k in parts.items()}}


def split_users_cr_arpu(T: pd.DataFrame, cur: tuple, base: tuple) -> dict | None:
    c, _ = common_mean(T, ["Re", "orders", "users"], *cur)
    b, nb = common_mean(T, ["Re", "orders", "users"], *base)
    if not c or not b:
        return None
    fac = lambda m: {"User tổng": m["users"], "%CR": m["orders"] / m["users"], "ARPU": m["Re"] / m["orders"]}  # noqa: E731
    try:
        parts = factor_split(c["Re"], b["Re"], fac(c), fac(b))
    except ZeroDivisionError:
        return None
    return {"cur": c["Re"], "base": b["Re"], "delta": c["Re"] - b["Re"], "n": nb, "parts": parts} if parts else None


def split_ads(AT: dict, what: str, cur: tuple, base: tuple) -> dict | None:
    """Chi phí / Install của 4 nền tảng theo từng nền tảng (cộng đúng; chỉ ngày có đủ cả 4 nền tảng)."""
    keys = [k for k, *_ in CHANNELS]
    names = {k: nm for k, nm, _ in CHANNELS}

    def mean(w):
        x = pd.concat({k: AT[k].loc[pd.Timestamp(w[0]):pd.Timestamp(w[1]), what] for k in keys}, axis=1).dropna()
        return x.mean() if len(x) else None

    c, b = mean(cur), mean(base)
    if c is None or b is None:
        return None
    return {"cur": float(c.sum()), "base": float(b.sum()), "delta": float(c.sum() - b.sum()), "n": 1, "parts": {names[k]: float(c[k] - b[k]) for k in keys}}


def split_cpi_channels(AT: dict, cur: tuple, base: tuple) -> dict | None:
    """ΔCPI Ads tổng = Σ giá từng kênh (w₁·ΔCPI) + cơ cấu kênh (Σ Δw·CPI₀), w = tỷ trọng Install của kênh."""
    keys = [k for k, *_ in CHANNELS]

    def sums(w):
        idx = None
        for k in keys:
            x = AT[k].loc[pd.Timestamp(w[0]):pd.Timestamp(w[1])]
            ok = x["spend"].notna() & (x["conversion"] > 0)
            idx = ok if idx is None else (idx & ok)
        if idx is None or not idx.any():
            return None
        return {k: (float(AT[k].loc[idx[idx].index, "spend"].sum()), float(AT[k].loc[idx[idx].index, "conversion"].sum())) for k in keys}

    c, b = sums(cur), sums(base)
    if not c or not b:
        return None
    tc, tb = sum(v[1] for v in c.values()), sum(v[1] for v in b.values())
    cpi_c, cpi_b = sum(v[0] for v in c.values()) / tc, sum(v[0] for v in b.values()) / tb
    names = {k: nm for k, nm, _ in CHANNELS}
    parts, mix = {}, 0.0
    for k in keys:
        w1, w0 = c[k][1] / tc, b[k][1] / tb
        parts[f"giá {names[k]}"] = w1 * (c[k][0] / c[k][1] - b[k][0] / b[k][1])
        mix += (w1 - w0) * (b[k][0] / b[k][1])
    parts["cơ cấu kênh"] = mix
    return {"cur": cpi_c, "base": cpi_b, "delta": cpi_c - cpi_b, "n": 1, "parts": parts}


def split_cpi_factors(df: pd.DataFrame, cur: tuple, base: tuple) -> dict | None:
    """CPI = CPM/1000 × 1/CTR × 1/CR của MỘT nền tảng (LMDI)."""
    def one(w):
        x = df.loc[pd.Timestamp(w[0]):pd.Timestamp(w[1])].dropna(subset=list(ADS_COLS))
        if x.empty:
            return None
        s, i, k, c = (float(x[col].sum()) for col in ADS_COLS)
        return (s, i, k, c) if min(s, i, k, c) > 0 else None

    c, b = one(cur), one(base)
    if not c or not b:
        return None
    f = lambda v: {"CPM": v[0] / v[1] * 1000, "CTR": v[2] / v[1], "CR": v[3] / v[2]}  # noqa: E731
    f1, f0 = f(c), f(b)
    cpi1, cpi0 = c[0] / c[3], b[0] / b[3]
    # CPI = CPM/1000 · (1/CTR) · (1/CR): CTR, CR vào dạng nghịch đảo
    inv = lambda m: {"CPM": m["CPM"], "CTR (nghịch)": 1 / m["CTR"], "CR (nghịch)": 1 / m["CR"]}  # noqa: E731
    parts = factor_split(cpi1, cpi0, inv(f1), inv(f0))
    return {"cur": cpi1, "base": cpi0, "delta": cpi1 - cpi0, "n": 1, "parts": {k.replace(" (nghịch)", ""): v for k, v in parts.items()}} if parts else None


# ── định dạng ────────────────────────────────────────────────────
def sgn(x: float, kind: str) -> str:
    """Số có dấu: vnd → K/M; d → đồng; n → số."""
    if kind == "vnd":
        txt = (n(abs(x) / 1e6, 1) + "M") if abs(x) >= 1e6 else (n(abs(x) / 1e3, 0) + "K")
    elif kind == "d":
        txt = n(abs(x)) + "đ"
    else:
        txt = n(abs(x))
    return ("+" if x > 0 else ("−" if x < 0 else "")) + txt


def drivers_text(sp: dict, kind: str, top: int) -> str:
    """'Đổi X (+a% | −b%)': các phần đóng góp lớn nhất, kèm % mức đổi tổng mà phần đó giải thích."""
    delta = sp["delta"]
    items = [(lab, v) for lab, v in sp["parts"].items() if abs(v) > 1e-9]
    items.sort(key=lambda t: -abs(t[1]))
    out = []
    show = abs(delta) >= 0.03 * abs(sp["base"])  # mức đổi tổng < 3% kỳ so thì các phần bù trừ nhau: tỉ lệ % vô nghĩa, chỉ in số tuyệt đối
    for lab, v in items[:top]:
        share = f" ({n(v / delta * 100, 0)}%)" if show and abs(delta) > 1e-9 else ""
        out.append(f"{lab} {sgn(v, kind)}{share}")
    return " · ".join(out) if out else "không phần nào đáng kể"


# ── bảng ─────────────────────────────────────────────────────────
BIZ_HEAD = ["Chỉ số", "Ngày", "Giá trị", "Hôm trước", "Δ", "TB ngày tuần", "Δ"]
ADS_HEAD = ["Chỉ số", "Giá trị", "Hôm trước", "Δ", "TB ngày tuần", "Δ"]

# (nhóm, nhãn, khoá, kiểu, muốn tăng?) — good_up None = không tô màu
BIZ_ROWS = (
    ("Doanh thu", "Re", "Re", "vnd", True), ("", "IAP", "IAP", "vnd", True), ("", "Admob", "Admob", "vnd", True), ("", "Purchase", "Purchase", "vnd", True),
    ("Đơn hàng", "Tổng đơn", "orders", "n", True), ("", "Số đơn IAP", "orders_iap", "n", True), ("", "Số đơn CK", "orders_ck", "n", True),
    ("", "ARPU", "arpu", "d", True), ("", "% CR", "cr", "pct", True),
    ("Chi phí (ME)", "ME tổng", "me_total", "vnd", False), ("", "ME Ads", "me_ads", "vnd", None), ("", "ME Branding", "branding", "vnd", None),
    ("", "ME Booking", "booking", "vnd", None), ("", "Me/Re", "me_re", "pct", False),
    ("Người dùng", "User tổng", "users", "n", True), ("", "User Ads", "ads_users", "n", True), ("", "User Organic", "organic", "n", True),
    ("", "New User", "new", "n", True), ("", "Returning User", "returning", "n", True),
)


def _row(label: str, kind: str, c: Cell, good_up, with_day: bool, day: date | None = None) -> list:
    """Một hàng: [nhãn, (ngày)], Giá trị, Hôm trước, Δ, TB ngày tuần, Δ. Δ tỉ lệ = điểm %, còn lại = %."""
    dk = "pct" if kind == "pct" else "n"
    head = [label] + ([DASH if c.ref is None else vn_day(c.ref) + ("" if day is None or c.ref == day else "⏱")] if with_day else [])
    tone = lambda o: toned(R.dcell(c.cur, o, dk), R._tone_delta(c.cur, o, dk, good_up))  # noqa: E731
    return head + [R.fmt(c.cur, kind), R.fmt(c.prev, kind), tone(c.prev), R.fmt(c.avg, kind), tone(c.avg)]


@dataclass
class Anal:
    """Bảng phân rã: mỗi dòng (cách tách, so hôm trước, so TB ngày tuần)."""
    rows: list = field(default_factory=list)


def _tag(cell: Cell, day: date) -> str:
    return "" if cell.ref is None or cell.ref == day else f" (số ngày {vn_day(cell.ref)})"


# ── dựng báo cáo ─────────────────────────────────────────────────
def build(code: str, cfg: dict, day: date, limit: int = 3400, name: str | None = None, gcfg: dict | None = None,
          extra_limits: list[str] | None = None) -> dict:
    """→ {'messages', 'limits', 'day', 'blocks', 'head', 'summary', 'windows'}. Mỗi nguồn lỗi chỉ làm trống khối của nó."""
    dc = cfg_daily(gcfg)
    wk = cfg.get("week_start", "sunday")
    lb, note_pct, top = int(dc["lookback_days"]), float(dc["note_pct"]), int(dc["top_drivers"])
    lo = day - timedelta(days=lb + 12)
    limits: list[str] = list(extra_limits or [])
    blocks: list = []
    summary: list[str] = []
    analysis = Anal()
    T = latest = AT = alast = None
    cells: dict[str, Cell] = {}

    try:
        T, latest = bi_table(code, lo, day, day, float(dc["min_expected_share"]))
    except Exception as e:  # noqa: BLE001
        limits.append("Khối Kinh doanh lỗi: " + str(e)[:140])
    try:
        AT, alast = ads_tables(code, lo, day)
    except Exception as e:  # noqa: BLE001
        limits.append("Khối Quảng cáo lỗi: " + str(e)[:140])

    # 1) ĐIỂM CHÍNH — Kinh doanh · Chi phí · Ads · User
    rows: list = []
    if T is not None:
        for grp, label, key, kind, good in BIZ_ROWS:
            c = resolve(T, key, day, BI_RATIO, lb, wk)
            cells[key] = c
            if grp:
                rows.append(grp)
            rows.append(_row(label, kind, c, good, True, day))
        stale = sorted({(c.ref, k) for k, c in cells.items() if c.ref is not None and c.ref < day})
        if latest:
            lagtxt = ", ".join(f"{nm} {vn_day(v)}" for nm, v in (("doanh thu/đơn", latest["rev"]), ("ME Ads", latest["me"]), ("User Ads", latest["ads_users"]), ("User tổng", latest["usr"]), ("chi phí chung", latest["oh"])) if v)
            if any(v is None or v < day for v in latest.values()):
                limits.append(f"Power BI chưa có đủ ngày {vn_day(day)}: ngày đủ số mới nhất — {lagtxt}. Mỗi hàng dùng ngày mới nhất đủ số của nó (cột Ngày; ⏱ = không phải ngày báo cáo).")
        if AT is not None:
            adv = [("Ads (4 nền tảng, VND)", "Spend tổng", "spend", "vnd", None), ("", "Install", "conversion", "n", True), ("", "CPI Ads", "cpi", "d", False)]
            for grp, label, key, kind, good in adv:
                c = resolve(AT["total"], key, day, ADS_RATIO, lb, wk)
                cells["ads_" + key] = c
                if grp:
                    rows.append(grp)
                rows.append(_row(label, kind, c, good, True, day))
        blocks.append(R.Block("1) ĐIỂM CHÍNH", [R.Tbl("", BIZ_HEAD, rows)]))
    else:
        blocks.append(R.Block("1) ĐIỂM CHÍNH", ["Chưa dựng được số Power BI."]))

    # 2) PHÂN RÃ TĂNG/GIẢM — mỗi tách tính theo NGÀY SỐ LIỆU của hàng chính của nó
    def add_split(title: str, kind: str, anchor: str, fn, ads: bool = False):
        c = cells.get(anchor)
        if not c or c.ref is None:
            return None
        cur, prev_w, avg_w = (c.ref, c.ref), (c.ref - timedelta(days=1),) * 2, c.win
        cols = []
        res = {}
        for lab, base in (("hôm trước", prev_w), ("TB ngày tuần", avg_w)):
            sp = fn(cur, base)
            if sp is None:
                cols.append(f"{DASH} (chưa đủ số của kỳ so)")
                continue
            pct = f"{R.dcell(sp['cur'], sp['base'], 'n')}" if sp["base"] else DASH
            span = f"[{vn_day(base[0])}] " if base[0] == base[1] else f"[TB {vn_day(base[0])}–{vn_day(base[1])}, {sp['n']} ngày có đủ số] "
            cols.append(f"{span}{pct} ({sgn(sp['delta'], kind)}): {drivers_text(sp, kind, top)}")
            res[lab] = sp
        analysis.rows.append((f"{title} — ngày {vn_day(c.ref)}", cols[0], cols[1]))
        split_ref[id(res)] = c.ref
        return res

    splits: dict = {}
    split_ref: dict = {}
    if T is not None:
        splits["re_src"] = add_split("Re theo nguồn thu", "vnd", "Re", lambda c, b: split_add(T, "Re", {"IAP": "IAP", "Admob": "Admob", "Purchase": "Purchase"}, c, b))
        splits["re_fac"] = add_split("Re theo User × %CR × ARPU", "vnd", "cr", lambda c, b: split_users_cr_arpu(T, c, b))
        splits["orders"] = add_split("Tổng đơn theo kênh thu", "n", "orders", lambda c, b: split_add(T, "orders", {"Đơn IAP": "orders_iap", "Đơn CK": "orders_ck"}, c, b))
        splits["me"] = add_split("ME tổng theo khoản", "vnd", "me_total",
                                 lambda c, b: split_add(T, "me_total", {"ME Ads": "me_ads", "Non Ads": "me_non", "Booking": "booking", "Branding": "branding", "Tool": "tool", "Lương NS": "salary", "Thuế": "tax"}, c, b))
        splits["usr_src"] = add_split("User tổng theo nguồn", "n", "users", lambda c, b: split_add(T, "users", {"User Ads": "ads_users", "User Organic": "organic"}, c, b))
        splits["usr_type"] = add_split("User tổng theo loại", "n", "users", lambda c, b: split_add(T, "users", {"New User": "new", "Returning": "returning"}, c, b))
    if AT is not None:
        splits["spend"] = add_split("Spend Ads theo nền tảng", "vnd", "ads_spend", lambda c, b: split_ads(AT, "spend", c, b))
        splits["inst"] = add_split("Install Ads theo nền tảng", "n", "ads_conversion", lambda c, b: split_ads(AT, "conversion", c, b))
        splits["cpi"] = add_split("CPI Ads tổng: giá từng nền tảng + cơ cấu", "d", "ads_cpi", lambda c, b: split_cpi_channels(AT, c, b))
    blocks.append(R.Block("2) PHÂN TÍCH TĂNG/GIẢM — chỉ số nào tác động", [analysis]))

    # TÓM TẮT (máy viết từ các số trên)
    def dpct(c: Cell, other):
        if c.cur is None or other is None or not other:
            return None
        return (c.cur / other - 1) * 100

    SPLIT_LAB = {"re_src": "theo nguồn thu", "re_fac": "theo nhân tố", "me": "theo khoản chi", "usr_src": "theo nguồn user", "usr_type": "theo loại user",
                 "spend": "theo nền tảng", "inst": "theo nền tảng", "cpi": "giá từng nền tảng/cơ cấu"}

    def head_line(label: str, key: str, kind: str, split_keys: tuple = (), pp: bool = False) -> str | None:
        c = cells.get(key)
        if not c or c.ref is None:
            return f"{label}: chưa có số trong {lb} ngày gần nhất."
        pairs = ((c.prev, "hôm trước"), (c.avg, "TB ngày tuần"))
        bits = [f"{R.dcell(c.cur, o, 'pct' if pp else 'n')} so {w}" for o, w in pairs if o is not None]
        txt = f"{label} {R.fmt(c.cur, kind)}{_tag(c, day)}: " + (", ".join(bits) if bits else "chưa có kỳ so") + "."
        if pp or not bits:
            return txt
        dp = {w: dpct(c, o) for o, w in pairs if dpct(c, o) is not None}
        big = {w: p for w, p in dp.items() if abs(p) >= note_pct}
        if not big:
            return txt + f" Ổn định (dưới {n(note_pct, 0)}%)."
        w = max(big, key=lambda k: abs(big[k]))
        why = [f"{SPLIT_LAB[sk]}{'' if split_ref.get(id(splits[sk])) == c.ref else ' [số ngày ' + vn_day(split_ref[id(splits[sk])]) + ']'}: {drivers_text(sp, kind, 2)}"
               for sk in split_keys if (sp := (splits.get(sk) or {}).get(w))]
        return txt + (f" Tác động chính so {w} — " + "; ".join(why) + "." if why else "")

    if T is not None:
        for line in (head_line("Doanh thu (Re)", "Re", "vnd", ("re_src", "re_fac")), head_line("ARPU", "arpu", "d"), head_line("%CR", "cr", "pct", pp=True),
                     head_line("ME tổng", "me_total", "vnd", ("me",)), head_line("Me/Re", "me_re", "pct", pp=True),
                     head_line("User tổng", "users", "n", ("usr_src", "usr_type"))):
            summary.append(line)
    if AT is not None:
        summary.append(head_line("Spend Ads (4 nền tảng)", "ads_spend", "vnd", ("spend",)))
        summary.append(head_line("Install Ads", "ads_conversion", "n", ("inst",)))
        summary.append(head_line("CPI Ads", "ads_cpi", "d", ("cpi",)))
    summary = [s for s in summary if s]

    # 3) ADS — tổng quan 4 nền tảng + từng nền tảng
    if AT is not None:
        ov: list = []
        for grp, key, kind, good in (("Cost (VND)", "spend", "vnd", None), ("Install", "conversion", "n", True), ("CPI", "cpi", "d", False)):
            ov.append(grp)
            for ch, nm, _ in CHANNELS:
                ov.append(_row(nm, kind, resolve(AT[ch], key, day, ADS_RATIO, lb, wk), good, False))
            ov.append(_row("TỔNG 4 NỀN TẢNG", kind, resolve(AT["total"], key, day, ADS_RATIO, lb, wk), good, False))
        parts: list = [R.Tbl("Tổng quan 4 nền tảng", ADS_HEAD, ov)]
        for ch, nm, _ in CHANNELS:
            r2 = []
            ref = None
            for label, key, kind, good in (("Impression", "impression", "n", True), ("CTR (click ÷ impr.)", "ctr", "pct", True), ("Cost (VND)", "spend", "vnd", None),
                                           ("CR (install ÷ click)", "cr", "pct", True), ("CPI", "cpi", "d", False), ("CPM (đ/1.000 impr.)", "cpm", "d", None), ("Install", "conversion", "n", True)):
                c = resolve(AT[ch], key, day, ADS_RATIO, lb, wk)
                ref = ref or c.ref
                r2.append(_row(label, kind, c, good, False))
            cap = f"{nm}" + ("" if ref == day else (f" — số ngày {vn_day(ref)}, chưa có ngày {vn_day(day)}" if ref else " — chưa có số"))
            parts.append(R.Tbl(cap, ADS_HEAD, r2))
            if ref:
                why = []
                for lab, bw in (("so hôm trước", (ref - timedelta(days=1),) * 2), ("so TB ngày tuần", avg_window(ref, wk))):
                    sp = split_cpi_factors(AT[ch], (ref, ref), bw)
                    if sp and sp["base"] and abs(sp["cur"] / sp["base"] - 1) * 100 >= float(dc["cpi_split_pct"]):
                        why.append(f"CPI {R.dcell(sp['cur'], sp['base'], 'n')} {lab}: {drivers_text(sp, 'd', 3)}")
                if why:
                    parts.append(f"Vì sao CPI {nm} đổi — " + " | ".join(why))
        blocks.append(R.Block("3) QUẢNG CÁO — 4 nền tảng (Apple · Google · Meta · TikTok)", parts))
        for ch, nm, _ in CHANNELS:
            if alast.get(ch) is None:
                limits.append(f"{nm}: kho chưa có số.")
            elif alast[ch] < day:
                limits.append(f"{nm}: số mới tới {vn_day(alast[ch])} (chưa có ngày {vn_day(day)}).")
        if alast.get("total") is None or alast["total"] < day:
            limits.append(f"TỔNG 4 NỀN TẢNG chỉ cộng ngày có đủ cả 4 nền tảng (mới nhất {vn_day(alast['total']) if alast.get('total') else DASH}).")
        limits.append("Ads chỉ tính chiến dịch loại install. Install của Google = chuyển đổi cấu hình của campaign (First Open); Apple Ads quy USD→VND theo tỷ giá trong dữ liệu. "
                      "CR Apple Ads = Install ÷ Tap có thể gần/vượt 100% (Apple tính cài theo ngày cài, không theo ngày chạm); CR TikTok nhiễu khi click rất nhỏ — đọc xu hướng, không đọc tuyệt đối.")
    limits.append("ME Booking/Branding/Tool ghi theo ngày trả tiền (ngày không phát sinh = 0), nên ME tổng và Me/Re từng ngày lên xuống theo ngày ghi — nói hiệu quả chi thì đọc ME Ads + CPI Ads. "
                  "Lương NS phân bổ đều theo ngày. Chi phí rủi ro: chưa có nguồn trong Power BI.")
    if cells and any(c.ref is not None and c.navg and c.win and c.navg < (c.win[1] - c.win[0]).days + 1 for c in cells.values()):
        limits.append("TB ngày tuần của một số hàng tính trên ít ngày hơn số ngày trong tuần (ngày chưa đủ số bị bỏ, không điền 0).")

    win_txt = ""
    if cells.get("Re") and cells["Re"].ref:
        wa, wb = cells["Re"].win
        win_txt = f" (Re: {vn_day(wa)}–{vn_day(wb)}, {(wb - wa).days + 1} ngày)"
    head = (f"BÁO CÁO NGÀY {name or code} · {vn_full(day)}\n"
            f"So sánh: hôm trước (ngày liền trước ngày số liệu) · TB ngày tuần = trung bình mỗi ngày của tuần Chủ Nhật–Thứ Bảy chứa ngày số liệu, tính tới trước ngày đó{win_txt}.\n"
            f"Δ = chênh so với kỳ đó (đp = điểm phần trăm); — = chưa có số; ⏱ = ngày số liệu cũ hơn ngày báo cáo (nguồn trễ). "
            f"Phân rã: đóng góp cộng đúng bằng mức đổi; % trong ngoặc = phần mức đổi mà yếu tố đó giải thích (có thể vượt 100% khi yếu tố khác bù trừ).")
    lag_note = next((x for x in limits if x.startswith("Power BI chưa có đủ ngày")), "")
    if lag_note:
        head += "\n⚠ " + lag_note
    foot = "LƯU Ý\n" + "\n".join(f"• {x}" for x in dict.fromkeys(limits)) if limits else ""
    style = cfg.get("table_style", "code")
    sum_blk = "TÓM TẮT\n" + "\n".join(f"• {s}" for s in summary) if summary else ""
    msgs = R.split_messages([head] + ([sum_blk] if sum_blk else []) + [render_chat(b, style) for b in blocks] + ([foot] if foot else []), limit)
    return {"messages": msgs, "limits": list(dict.fromkeys(limits)), "day": day, "blocks": blocks, "head": head, "summary": summary,
            "cells": cells, "splits": splits, "lag_note": lag_note}


def render_chat(b, style: str = "code") -> str:
    out = [b.title]
    for p in b.parts:
        if isinstance(p, R.Tbl):
            out.append(((p.caption + "\n") if p.caption else "") + R.table(p.rows, p.headers, style))
        elif isinstance(p, Anal):
            out.append(("Đóng góp cộng đúng bằng mức đổi; % trong ngoặc = phần mức đổi mà yếu tố đó giải thích.\n" + "\n".join(f"▸ {t}\n   so hôm trước: {a}\n   so TB ngày tuần: {w}" for t, a, w in p.rows)) if p.rows else "Chưa đủ số để phân rã.")
        else:
            out.append(str(p))
    return "\n".join(out)


# ── thư HTML ─────────────────────────────────────────────────────
ROLE = "Daily Report Specialist (AI)"
W_BIZ = [22, 8, 14, 14, 12, 16, 14]
W_ADS = [30, 16, 16, 12, 16, 10]


def subject_of(name: str, day: date) -> str:
    return f"{name} Daily Report ({day.day:02d}/{day.month:02d}/{day.year})"


def compose(code: str, name: str, res: dict) -> tuple[str, str, str]:
    from chat_bot import mail as M  # noqa: PLC0415

    day = res["day"]
    try:
        pal = load_palette(code)
    except PaletteError:
        pal = M.neutral_palette(code)
    subject = subject_of(name, day)
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand}", title=f"Báo cáo ngày {vn_full(day)}",
                 subtitle="So với hôm trước và TB ngày tuần (tuần Chủ Nhật–Thứ Bảy)", role=ROLE, subject=subject)
    mail.greeting()
    mail.note(" ".join(x for x in res["head"].split("\n")[1:] if not x.startswith("⚠")))
    if res.get("lag_note"):
        mail.callout(res["lag_note"])
    if res["summary"]:
        mail.section("Tóm tắt", "(máy viết từ số liệu; chi tiết ở các mục dưới)")
        mail.bullets(res["summary"])
    for k, blk in enumerate(res["blocks"]):
        mail.section(blk.title)
        for p in blk.parts:
            if isinstance(p, R.Tbl):
                if p.caption:
                    mail.subheading(p.caption)
                widths = W_BIZ if len(p.headers) == 7 else W_ADS
                cols = [Col(h, widths[i], "left" if i == 0 else "right") for i, h in enumerate(p.headers)]
                mail.table(cols, M._rows(p.rows, len(p.headers)))
            elif isinstance(p, Anal):
                if p.rows:
                    mail.paragraph("Đóng góp cộng đúng bằng mức đổi; % trong ngoặc = phần mức đổi mà yếu tố đó giải thích.")
                    mail.table([Col("Cách tách (ngày số liệu)", 24), Col("So hôm trước", 38), Col("So TB ngày tuần", 38)],
                               [Row([t, a, w]) for t, a, w in p.rows])
                else:
                    mail.paragraph("Chưa đủ số để phân rã.")
            else:
                mail.paragraph(str(p))
    if res["limits"]:
        mail.section("Lưu ý về dữ liệu")
        mail.bullets(res["limits"])
    return subject, mail.render_html(), mail.render_text()


# ── selftest (không mạng) ────────────────────────────────────────
def selftest() -> list[str]:
    bad: list[str] = []

    def ok(name, cond):
        if not cond:
            bad.append("daily: " + name)

    ok("TB tuần: Thứ Bảy 14/11 → CN 08–Thứ Sáu 13/11", avg_window(date(2026, 11, 14)) == (date(2026, 11, 8), date(2026, 11, 13)))
    ok("TB tuần: Chủ Nhật 15/11 → cả tuần trước", avg_window(date(2026, 11, 15)) == (date(2026, 11, 8), date(2026, 11, 14)))
    ok("TB tuần: Thứ Ba 10/11", avg_window(date(2026, 11, 10)) == (date(2026, 11, 8), date(2026, 11, 9)))
    f1, f0 = {"u": 1100.0, "cr": 0.03, "a": 600000.0}, {"u": 1000.0, "cr": 0.04, "a": 550000.0}
    t1, t0 = 1100 * 0.03 * 600000, 1000 * 0.04 * 550000
    sp = factor_split(t1, t0, f1, f0)
    ok("LMDI cộng đúng", sp is not None and abs(sum(sp.values()) - (t1 - t0)) < 1e-6)
    ok("LMDI thiếu/0 → None", factor_split(0, 1, {"a": 1}, {"a": 1}) is None)
    ok("sgn", sgn(-2_500_000, "vnd") == "−2,5M" and sgn(340_000, "vnd") == "+340K" and sgn(12, "n") == "+12" and sgn(-1500, "d") == "−1.500đ")
    idx = pd.date_range("2026-11-01", "2026-11-05")
    T = pd.DataFrame({"a": [10.0, 20.0, np.nan, 40.0, 50.0], "n": [1.0, 2.0, 0.0, 4.0, 5.0], "d": [2.0, 4.0, 3.0, 8.0, 10.0]}, index=idx)
    ratio = {"r": ("a", "d")}
    T["r"] = np.nan
    ok("agg TB bỏ ngày thiếu", agg(T, "a", date(2026, 11, 1), date(2026, 11, 5), ratio) == (30.0, 4))
    ok("agg tỉ lệ = Σtử ÷ Σmẫu ngày đủ", agg(T, "r", date(2026, 11, 1), date(2026, 11, 5), ratio)[0] == (10 + 20 + 40 + 50) / (2 + 4 + 8 + 10))
    ok("agg cửa sổ trống → None", agg(T, "a", date(2026, 11, 3), date(2026, 11, 3), ratio)[0] is None)
    c = resolve(T, "a", date(2026, 11, 3), ratio, 5, "sunday")
    ok("resolve lùi tới ngày đủ số gần nhất", c.ref == date(2026, 11, 2) and c.cur == 20.0 and c.prev == 10.0)
    c2 = resolve(T, "a", date(2026, 11, 3), ratio, 0, "sunday")
    ok("resolve hết lookback → rỗng", c2.ref is None)
    parts = split_add(T.assign(x=T.a * 0.5, y=T.a * 0.5), "a", {"x": "x", "y": "y"}, (date(2026, 11, 5),) * 2, (date(2026, 11, 4),) * 2)
    ok("split_add cộng đúng", parts is not None and abs(sum(parts["parts"].values()) - parts["delta"]) < 1e-9 and parts["delta"] == 10.0)
    ok("subject", subject_of("X", date(2026, 11, 14)) == "X Daily Report (14/11/2026)")
    return bad
