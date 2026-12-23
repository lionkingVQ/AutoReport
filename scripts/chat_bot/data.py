"""Số liệu báo cáo TUẦN của MỘT sản phẩm: Kinh doanh (Bảng 1) · 4 kênh Ads · ASO hai store.

Chỉ ĐỌC dữ liệu đã kéo trên đĩa (bước kéo: `scripts/refresh_data.py`, do lịch chạy gọi trước). Quy tắc:
  * Ô thiếu số ghi None (render thành "—"), không bao giờ điền 0. Nguồn chưa có số tới hết tuần → báo vào `limits`.
  * Công thức khớp Bảng 1 của file 'Kế hoạch Marketing' (đã đối chiếu với cột Thực đạt tuần 1):
      ARPU = Re ÷ Tổng đơn · %CR = Tổng đơn ÷ User tổng · User Organic = User tổng − User Ads · %Organic = Organic ÷ User tổng
      Me tổng = ME Ads + ME Non Ads + Booking + Branding + Tool + Lương NS + Thuế · CPI ads = ME Ads ÷ User Ads
      CPI tổng = (Me tổng − Lương NS) ÷ User tổng · Me/Re = Me tổng ÷ Re
  * Power BI hay thiếu `User tổng`/`New User` của MỘT nền tảng vài ngày: ngày thiếu (≤ ngày cuối có Re) được ước tính bằng
    trung bình các ngày có số của CHÍNH nền tảng đó trong tuần; số ngày ước tính ghi ở `user_est_days`.
"""

from __future__ import annotations

import glob
import sys
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402
import weekly_mkt_report as W  # noqa: E402  (bộ đọc Power BI / paid ads / store dùng chung)

WEEKDAYS = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6}


def vn(d: date) -> str:
    return f"{d.day:02d}/{d.month:02d}"


# ── khung tuần ───────────────────────────────────────────────────
def last_full_week(today: date | None = None, week_start: str = "sunday") -> tuple[date, date]:
    """Tuần đủ gần nhất đã kết thúc TRƯỚC hôm nay. Tuần bắt đầu `week_start` (mặc định Chủ Nhật → kết thúc Thứ Bảy)."""
    t = today or date.today()
    end_wd = (WEEKDAYS[week_start] - 1) % 7
    delta = (t.weekday() - end_wd) % 7 or 7
    end = t - timedelta(days=delta)
    return end - timedelta(days=6), end


def week_of(day: date, week_start: str = "sunday") -> tuple[date, date]:
    """Tuần chứa `day` (day bất kỳ → trả về đúng khung 7 ngày đó)."""
    a = day - timedelta(days=(day.weekday() - WEEKDAYS[week_start]) % 7)
    return a, a + timedelta(days=6)


def shift_months(d: date, k: int) -> date:
    """Lùi/tiến k tháng giữ nguyên ngày trong tháng (ngày vượt cuối tháng đích → cuối tháng đó)."""
    m = d.month - 1 + k
    y, mo = d.year + m // 12, m % 12 + 1
    nxt = date(y + (mo == 12), mo % 12 + 1, 1)
    return date(y, mo, min(d.day, (nxt - timedelta(days=1)).day))


def compare_windows(a: date, b: date) -> dict:
    """Bốn cửa sổ cùng độ dài: 'cur' tuần báo cáo · 'wow' tuần liền trước · 'mom' cùng khoảng ngày tháng trước · 'yoy' cùng khoảng ngày năm trước."""
    span = (b - a).days
    ma, ya = shift_months(a, -1), shift_months(a, -12)
    return {"cur": (a, b), "wow": (a - timedelta(days=7), b - timedelta(days=7)),
            "mom": (ma, ma + timedelta(days=span)), "yoy": (ya, ya + timedelta(days=span))}


# ── Kinh doanh ───────────────────────────────────────────────────
def _load_bi_range(code: str, a: date, b: date):
    frames, ohs = [], []
    for y in range(a.year, b.year + 1):
        d, oh = W.load_bi(code, y)
        frames.append(d)
        ohs.append(oh)
    return pd.concat(frames), pd.concat(ohs)


def _plat_series(d: pd.DataFrame, col: str, a: date, b: date) -> pd.DataFrame:
    """Tổng `col` theo (ngày × nền tảng) trong cửa sổ; ngày không có dòng nào → NaN."""
    x = d[(d.Date >= pd.Timestamp(a)) & (d.Date <= pd.Timestamp(b))]
    return x.groupby(["Date", "pf"])[col].sum(min_count=1).unstack("pf")


def _filled_users(d, col: str, a: date, b: date, last_day: date) -> tuple[float | None, int]:
    """Tổng `col` mọi nền tảng; ngày thiếu của nền tảng iOS/Adr (≤ last_day) → trung bình các ngày có số của nền tảng đó."""
    t = _plat_series(d, col, a, b)
    total, est = 0.0, 0
    any_val = False
    for pf in t.columns:
        s = t[pf]
        have = s.dropna()
        if have.empty:
            continue
        any_val = True
        total += float(have.sum())
        if pf in ("iOS", "Adr") and len(have) >= 3:
            days = [a + timedelta(days=i) for i in range(7) if a + timedelta(days=i) <= last_day]
            missing = [x for x in days if pd.Timestamp(x) not in have.index]
            total += float(have.mean()) * len(missing)
            est += len(missing)
    return (total if any_val else None), est


def business(code: str, a: date, b: date) -> dict | None:
    """Chỉ số tổng quan Bảng 1 cho cửa sổ a..b (mọi thị trường, mọi nền tảng); None nếu kho không có số cửa sổ đó."""
    try:
        d, oh = _load_bi_range(code, a, b)
    except (ValueError, OSError):  # chưa có file Power BI của năm đó
        return None
    x = d[(d.Date >= pd.Timestamp(a)) & (d.Date <= pd.Timestamp(b))]
    if not x.Re.notna().any():
        return None  # kho Power BI không phủ cửa sổ này → ô ghi "—", không điền 0
    last_re = d[d.Re.notna() & (d.Re > 0)].Date.max()
    last_day = min(b, last_re.date()) if pd.notna(last_re) else a - timedelta(days=1)
    s = lambda c: (float(x[c].sum(min_count=1)) if c in x and x[c].notna().any() else None)  # noqa: E731
    r: dict = {"Re": s("Re"), "IAP": s("IAP"), "Admob": s("Admob"), "Purchase": s("Transfer") if x.get("Transfer") is not None and x["Transfer"].notna().any() else s("Web")}
    by_pf = x.groupby("pf")["Số đơn"].sum(min_count=1) if len(x) else pd.Series(dtype=float)
    r["orders"] = s("Số đơn")
    r["orders_iap"] = float(by_pf.reindex(["iOS", "Adr"]).sum(min_count=1)) if by_pf.reindex(["iOS", "Adr"]).notna().any() else None
    r["orders_ck"] = float(by_pf.get("Web")) if "Web" in by_pf.index and pd.notna(by_pf.get("Web")) else None
    r["users"], e1 = _filled_users(d, "User tổng", a, b, last_day)
    r["new"], e2 = _filled_users(d, "New User Tổng", a, b, last_day)
    r["user_est_days"] = max(e1, e2)
    r["ads_users"] = s("User Ads")
    r["me_ads"], r["me_non"], r["tax"] = s("ME Ads Install"), s("ME Ads Non-Install"), s("Thuế")
    o = oh[(oh.Date >= pd.Timestamp(a)) & (oh.Date <= pd.Timestamp(b))]
    for k, c in (("booking", "ME Booking"), ("branding", "ME Branding"), ("tool", "ME Tool"), ("salary", "Lương NS")):
        r[k] = float(o[c].sum(min_count=1)) if len(o) and o[c].notna().any() else None
    r["salary_days"] = int(o[o["Lương NS"] > 0].Date.nunique()) if len(o) else 0
    r["risk"] = None  # chưa có nguồn trong Power BI
    g = lambda k: r[k] or 0.0  # noqa: E731
    r["returning"] = (r["users"] - r["new"]) if r["users"] is not None and r["new"] is not None else None
    r["organic"] = (r["users"] - r["ads_users"]) if r["users"] is not None and r["ads_users"] is not None else None
    r["pct_organic"] = r["organic"] / r["users"] if r["organic"] is not None and r["users"] else None
    r["me_total"] = sum(g(k) for k in ("me_ads", "me_non", "booking", "branding", "tool", "salary", "tax")) if r["me_ads"] is not None else None
    r["cpi_ads"] = r["me_ads"] / r["ads_users"] if r["me_ads"] is not None and r["ads_users"] else None
    r["cpi_total"] = (r["me_total"] - g("salary")) / r["users"] if r["me_total"] is not None and r["users"] else None
    r["me_re"] = r["me_total"] / r["Re"] if r["me_total"] is not None and r["Re"] else None
    r["arpu"] = r["Re"] / r["orders"] if r["Re"] is not None and r["orders"] else None
    r["cr"] = r["orders"] / r["users"] if r["orders"] is not None and r["users"] else None
    r["_last_re_day"] = last_day
    return r


# ── Ads: 4 kênh ──────────────────────────────────────────────────
GOOGLE_COLS = ("campaign.id", "segments.date", "campaign.name", "metrics.costMicros", "metrics.conversions", "camp_platform")


def _google_rows(code: str) -> pd.DataFrame:
    """Gộp mọi file campaign_daily của Google Ads: cùng (campaign, ngày) lấy dòng của file có ngày chốt MỚI NHẤT."""
    base = raw_dir("UA", "Paid Ads", "Google Ads", code=code)
    frames = []
    for f in glob.glob(str(base / f"google_ads_campaign_daily_*_{code}_*.csv")):
        try:
            d = pd.read_csv(f, encoding="utf-8-sig", usecols=lambda c: c in GOOGLE_COLS)
        except (ValueError, pd.errors.EmptyDataError):
            continue
        if not len(d):
            continue
        d["_end"] = f[-14:-4]
        frames.append(d)
    if not frames:
        return pd.DataFrame(columns=["date", "pf", "spend", "installs"])
    d = pd.concat(frames).sort_values("_end").drop_duplicates(["campaign.id", "segments.date"], keep="last")

    def plat(row):  # nền tảng theo tên campaign; thiếu thì theo cột camp_platform
        n = str(row["campaign.name"]).lower()
        if "ios" in n:
            return "iOS"
        if "andr" in n:
            return "Android"
        v = row.get("camp_platform")
        return v if isinstance(v, str) else "?"

    d["pf"] = d.apply(plat, axis=1)
    d["date"] = pd.to_datetime(d["segments.date"])
    d["spend"], d["installs"] = d["metrics.costMicros"], d["metrics.conversions"]
    return d[["date", "pf", "spend", "installs"]]


ADS_ROWS = (("asa", "Apple Search Ads"), ("uac_and", "Google UAC Android"), ("uac_ios", "Google UAC iOS"),
            ("meta", "Meta Ads"), ("tiktok", "TikTok Ads"))


def _ads_window(cleaned: pd.DataFrame, goog: pd.DataFrame, a: date, b: date) -> dict:
    ta, tb = pd.Timestamp(a), pd.Timestamp(b)
    out: dict = {}
    c = cleaned[(cleaned.date >= ta) & (cleaned.date <= tb) & (cleaned["type"] == "install")]
    for key, ch in (("asa", "apple search ads"), ("meta", "facebook ads"), ("tiktok", "tiktok ads")):
        z = c[c.channel == ch]
        out[key] = (float(z.spend.sum()), float(z.conversion.sum())) if len(z) else (None, None)
    g = goog[(goog.date >= ta) & (goog.date <= tb)]
    for key, pf in (("uac_and", "Android"), ("uac_ios", "iOS")):
        z = g[g.pf == pf]
        out[key] = (float(z.spend.sum()), float(z.installs.sum())) if len(z) else (None, None)
    sp = [v[0] for v in out.values() if v[0] is not None]
    ins = [v[1] for v in out.values() if v[1] is not None]
    out["total"] = (sum(sp) if sp else None, sum(ins) if ins else None)
    return out


def ads(code: str, windows: dict) -> dict:
    """Chi phí · lượt cài từng kênh + tổng cho MỌI cửa sổ trong `windows` ({tên: (a, b)}); ngày cuối có số của từng kênh.
    Kênh chưa có dữ liệu ở cửa sổ đó (vd Meta/TikTok trước 04/2026) → (None, None), không phải 0."""
    cleaned = W.load_ads(code)
    goog = _google_rows(code)
    last = {"asa": cleaned[cleaned.channel == "apple search ads"].date.max(),
            "meta": cleaned[cleaned.channel == "facebook ads"].date.max(),
            "tiktok": cleaned[cleaned.channel == "tiktok ads"].date.max()}
    last["uac_and"] = last["uac_ios"] = goog.date.max() if len(goog) else pd.NaT
    return {"w": {k: _ads_window(cleaned, goog, a, b) for k, (a, b) in windows.items()},
            "last": {k: (v.date() if pd.notna(v) else None) for k, v in last.items()}}


# ── ASO ──────────────────────────────────────────────────────────
def _sum_win(df: pd.DataFrame, col: str, a: date, b: date):
    z = df[(df.Date >= pd.Timestamp(a)) & (df.Date <= pd.Timestamp(b))]
    return float(z[col].sum()) if len(z) and col in z else None


def _load_asc(code: str) -> dict:
    """{(loại, nguồn): DataFrame theo ngày} — GỘP mọi file `*_api_ongoing_*` của cùng loại/nguồn, cùng ngày lấy file có ngày chốt mới nhất
    (bộ đọc dùng chung chỉ giữ MỘT file mỗi loại nên có thể giữ nhầm file cũ hơn)."""
    base = raw_dir("UA", "ASO", "App Store Connect", code=code)
    out: dict = {}
    for kind in ("Impression", "ProductPageView", "Install"):
        for src in ("StoreSearch", "Browse"):
            frames = []
            for f in sorted(glob.glob(str(base / kind / f"{kind}_iOS_{src}_api_ongoing_*.csv"))):
                d = pd.read_csv(f)
                d["Date"] = pd.to_datetime(d["Date"])
                d["_end"] = f[-14:-4]
                frames.append(d)
            if frames:
                out[(kind, src)] = pd.concat(frames).sort_values("_end").drop_duplicates("Date", keep="last")
    return out


def aso(code: str, windows: dict, market: str) -> dict:
    """iOS: StoreSearch + Browse (organic) của `market`. Android: Store listing (mọi nguồn) của `market` từ kho báo cáo Play.
    Chỉ tính k ngày ĐẦU tuần đã có số; mọi cửa sổ so sánh cắt đúng k ngày để so cùng khung. Cửa sổ nằm ngoài kho → ô None."""
    a, b = windows["cur"]
    out: dict = {"market": market, "ios": None, "android": None}
    asc = _load_asc(code)
    srcs = ("StoreSearch", "Browse")
    if all((k, s) in asc and market in asc[(k, s)].columns for k in ("Impression", "ProductPageView", "Install") for s in srcs):
        ends = [asc[(k, s)].Date.max().date() for k in ("Impression", "ProductPageView", "Install") for s in srcs]
        last = min(ends)
        k = max(0, min(7, (min(last, b) - a).days + 1))
        out["ios"] = {"days": k, "last": last}
        if k:
            for tag, (wa, _) in windows.items():
                a0, b0 = wa, wa + timedelta(days=k - 1)
                v = {}
                for kind, name in (("Impression", "impr"), ("ProductPageView", "ppv"), ("Install", "installs")):
                    parts = [_sum_win(asc[(kind, s)], market, a0, b0) for s in srcs]
                    v[name] = sum(p for p in parts if p is not None) if any(p is not None for p in parts) else None
                v["ctr"] = v["ppv"] / v["impr"] if v["impr"] and v["ppv"] is not None else None
                v["cr"] = v["installs"] / v["ppv"] if v["ppv"] and v["installs"] is not None else None
                out["ios"][tag] = v
    first = min(wa for wa, _ in windows.values())
    inst, perf = W.load_play(code, first, b)
    if len(perf):
        pv = perf[perf["Country / region"] == market]
        if len(pv):
            last = pv.Date.max().date()
            k = max(0, min(7, (min(last, b) - a).days + 1))
            out["android"] = {"days": k, "last": last}
            if k:
                for tag, (wa, _) in windows.items():
                    a0, b0 = wa, wa + timedelta(days=k - 1)
                    vis, acq = _sum_win(pv, "Store listing visitors", a0, b0), _sum_win(pv, "Store listing acquisitions", a0, b0)
                    out["android"][tag] = {"visitors": vis, "acq": acq, "cr": acq / vis if vis else None}
    return out
