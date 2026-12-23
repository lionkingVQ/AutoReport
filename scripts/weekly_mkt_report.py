#!/usr/bin/env python3
"""weekly_mkt_report.py — Gom số liệu cho báo cáo Marketing tuần của MỘT sản phẩm (Power BI + 4 kênh Ads + GA4 + 2 Store).

Đọc dữ liệu ĐÃ KÉO trên đĩa (xem bước kéo ở cuối), tính tuần này so với tuần liền trước (Thứ Hai → Chủ Nhật)
và ghi ra một file JSON gồm số liệu + các khối bảng sẵn cho trang Artifact báo cáo. KHÔNG viết nhận định:
phần Vấn đề – Nguyên nhân – Giải pháp và Action do người/agent viết sau khi đọc số.

Cách dùng:
    python scripts/weekly_mkt_report.py --product 4E --week-start 2026-10-26
    python scripts/weekly_mkt_report.py --product 4E            # tuần Thứ Hai–Chủ Nhật gần nhất đã kết thúc
    python scripts/weekly_mkt_report.py --product 4E --pull     # kéo GA4 của khung trước khi tính

Bước kéo (làm trước, mỗi lệnh một nguồn; xem products/<MÃ>/product-info/data-access.md):
    powerbi_api_pull.py, asa_pull.py --campaign-daily, meta_ads_pull.py, tiktok_ads_pull.py,
    google_ads_pull.py --by-app --preset campaign_daily, play_gcs_pull.py, asc_pull.py.

Quy tắc số liệu:
  * Ô thiếu số ghi "—", không ghi 0. Ngày chưa có số (Power BI chưa có User, GA4 chưa xuất ngày) bị cắt khỏi khung so sánh
    và được ghi vào `limits`.
  * Net Profit = Re − Admob − ME, ME = ME Ads Install + ME Non-Install + Thuế + Booking + Branding + Tool + Lương NS.
  * Google Ads: cột `conversion` là sự kiện chuyển đổi cấu hình ở campaign (Install hoặc FO), KHÔNG phải số cài; chỉ so với chính nó.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from product import raw_dir  # noqa: E402  (đường dẫn dữ liệu theo phạm vi sản phẩm)

MINUS, DASH = "−", "—"


# ── định dạng số kiểu Việt ───────────────────────────────────────
def _na(x) -> bool:
    return x is None or (isinstance(x, float) and x != x)


def n(x, d: int = 0) -> str:
    if _na(x):
        return DASH
    s = f"{x:,.{d}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return s.replace("-", MINUS)


def m(x, d: int = 1) -> str:
    """Triệu đồng: 115423268 → 115,4M."""
    return DASH if _na(x) else n(x / 1e6, d) + "M"


def dl(cur, prev, d: int = 1) -> str:
    if _na(cur) or _na(prev) or prev == 0:
        return DASH
    c = (cur / prev - 1) * 100
    return ("+" if c > 0 else "") + n(c, d) + "%"


def ppt(cur, prev, d: int = 1) -> str:
    if _na(cur) or _na(prev):
        return DASH
    c = cur - prev
    return ("+" if c > 0 else "") + n(c, d) + " đ.p."


def tone(cur, prev, good_up: bool = True) -> str:
    if _na(cur) or _na(prev) or prev == 0 or abs(cur / prev - 1) < 0.02:
        return "flat"
    up = cur > prev
    return "good" if up == good_up else "bad"


# ── khung thời gian ──────────────────────────────────────────────
def last_full_week(today: date | None = None) -> date:
    t = today or date.today()
    end = t - timedelta(days=t.weekday() + 1)  # Chủ Nhật gần nhất đã qua
    return end - timedelta(days=6)


def vn(d: date) -> str:
    return f"{d.day:02d}/{d.month:02d}"


def rng(a: date, b: date) -> str:
    return f"{vn(a)}–{vn(b)}"


# ── Power BI (Business Metrics) ──────────────────────────────────
def load_bi(code: str, year: int):
    base = raw_dir("Business Metrics", str(year), code=code)
    frames = []
    for f in glob.glob(str(base / f"{code}_busMetrics_*_Q?_{year}.csv")):
        p = os.path.basename(f).split("_")
        d = pd.read_csv(f)
        d["mk"], d["pf"] = p[2], p[3]
        frames.append(d)
    d = pd.concat(frames)
    d["Date"] = pd.to_datetime(d["Date"])
    for c in d.columns:
        if c not in ("Date", "mk", "pf"):
            d[c] = pd.to_numeric(d[c], errors="coerce")
    oh = pd.read_csv(base / f"{code}_busMetrics_Overhead_{year}.csv")
    oh["Date"] = pd.to_datetime(oh["Date"])
    for c in ("ME Booking", "ME Branding", "ME Tool", "Lương NS"):
        oh[c] = pd.to_numeric(oh[c], errors="coerce")
    return d, oh


def bi_window(d, oh, a: date, b: date, pf="ALL", mk="ALL") -> dict:
    sel = (d.Date >= pd.Timestamp(a)) & (d.Date <= pd.Timestamp(b))
    if pf != "ALL":
        sel &= d.pf == pf
    if mk != "ALL":
        sel &= d.mk == mk
    x = d[sel]
    r = {c: x[c].sum(min_count=1) for c in ("Re", "IAP", "Admob", "Web", "Số đơn", "ME tổng", "ME Ads Install",
                                            "ME Ads Non-Install", "Thuế")}
    o = oh[(oh.Date >= pd.Timestamp(a)) & (oh.Date <= pd.Timestamp(b))]
    if mk != "ALL":
        o = o[o["Thị trường"] == mk]
    for c in ("ME Booking", "ME Branding", "ME Tool", "Lương NS"):
        r[c] = o[c].sum() if pf == "ALL" else None
    r["salary_days"] = int(o[o["Lương NS"] > 0].Date.nunique()) if pf == "ALL" else None
    return r


def me_total(r) -> float:
    return sum((r[c] or 0) for c in ("ME tổng", "ME Booking", "ME Branding", "ME Tool", "Lương NS"))


# ── Paid ads (đã làm sạch, 4 kênh) ───────────────────────────────
def load_ads(code: str):
    f = raw_dir("UA", "Paid Ads", "Cleaned", code=code) / f"paid_ads_{code}_all_cleaned.csv"
    d = pd.read_csv(f)
    d["date"] = pd.to_datetime(d["date"])
    return d


CHANNEL_NAME = {"apple search ads": "Apple Search Ads", "facebook ads": "Meta Ads",
                "tiktok ads": "TikTok Ads", "google ads": "Google Ads"}


def ads_group(d, a, b, keys):
    x = d[(d.date >= pd.Timestamp(a)) & (d.date <= pd.Timestamp(b))]
    return x.groupby(keys)[["spend", "impression", "click", "conversion"]].sum()


# ── GA4 (kéo trực tiếp các sự kiện chính) ────────────────────────
GA4_EVENTS = ("first_open", "upgrade_click", "paywall_coupon", "paywall_coupon_apply", "paywall_coupon_success",
              "purchase", "in_app_purchase", "session_start")


def ga4_csv(code: str, a: date, b: date) -> Path:
    return raw_dir("GA4", "weekly_report", code=code) / f"ga4_events_daily_country_{code}_{a}_{b}.csv"


def pull_ga4(code: str, a: date, b: date) -> Path:
    from google.cloud import bigquery  # noqa: PLC0415

    cfg = json.loads((ROOT / "config" / "projects.json").read_text(encoding="utf-8"))
    proj = cfg["projects"][code] if "projects" in cfg else cfg[code]
    ds, bill = proj["ga4_dataset"], proj.get("ga4_billing_project") or proj["ga4_dataset"].split(".")[0]
    os.environ.setdefault("GOOGLE_APPLICATION_CREDENTIALS", str(ROOT / "config" / "sa-bigquery.json"))
    ev = ",".join(f"'{e}'" for e in GA4_EVENTS)
    sql = (f"select parse_date('%Y%m%d',event_date) d, platform, coalesce(geo.country,'') ct, event_name, "
           f"count(distinct user_pseudo_id) u, count(*) n from `{ds}.events_*` "
           f"where _TABLE_SUFFIX between '{a:%Y%m%d}' and '{b:%Y%m%d}' and event_name in ({ev}) "
           f"and platform in ('IOS','ANDROID') group by 1,2,3,4")
    client = bigquery.Client(project=bill, location="asia-southeast1")
    rows = [dict(r) for r in client.query(sql).result()]
    out = ga4_csv(code, a, b)
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out, index=False)
    return out


# ── Store ────────────────────────────────────────────────────────
def load_asc(code: str):
    base = raw_dir("UA", "ASO", "App Store Connect", code=code)
    out = {}
    for kind in ("Impression", "ProductPageView", "Install"):
        for f in glob.glob(str(base / kind / f"{kind}_iOS_*_api_ongoing_*.csv")):
            src = os.path.basename(f).split("_")[2]
            d = pd.read_csv(f)
            d["Date"] = pd.to_datetime(d["Date"])
            out[(kind, src)] = d
    return out


def load_play(code: str, a: date, b: date):
    base = raw_dir("UA", "ASO", "Play Console", "GCS", code=code)
    def cat(prefix):
        fs = sorted(glob.glob(str(base / f"{prefix}_20*.csv")))
        fs = [f for f in fs if f[-11:-4] >= f"{a - timedelta(days=14):%Y-%m}"]
        return pd.concat([pd.read_csv(f) for f in fs]) if fs else pd.DataFrame()
    inst, perf = cat("PlayGCS_Installs_Overview_Daily"), cat("PlayGCS_StorePerf_byCountry_Daily")
    for d in (inst, perf):
        if len(d):
            d["Date"] = pd.to_datetime(d["Date"])
    return inst, perf


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--week-start", help="Thứ Hai đầu tuần báo cáo (YYYY-MM-DD); bỏ trống = tuần đủ gần nhất")
    ap.add_argument("--market", default="VN", help="thị trường chính để tách theo nền tảng (mặc định VN)")
    ap.add_argument("--pull", action="store_true", help="kéo GA4 cho khung trước khi tính")
    ap.add_argument("--out", help="đường dẫn JSON đích")
    a = ap.parse_args()
    code, mk = a.product, a.market

    ws = datetime.strptime(a.week_start, "%Y-%m-%d").date() if a.week_start else last_full_week()
    if ws.weekday() != 0:
        sys.exit(f"--week-start phải là Thứ Hai (nhận {ws}).")
    we = ws + timedelta(days=6)
    ps, pe = ws - timedelta(days=7), ws - timedelta(days=1)
    limits: list[str] = []

    # --- Power BI ---
    d, oh = load_bi(code, ws.year)
    cur, prv = bi_window(d, oh, ws, we), bi_window(d, oh, ps, pe)
    for k, r in (("cur", cur), ("prv", prv)):
        r["me_all"] = me_total(r)
        r["net_profit"] = (r["Re"] or 0) - (r["Admob"] or 0) - r["me_all"]
        r["me_re"] = r["me_all"] / ((r["Re"] or 0) - (r["Admob"] or 0)) * 100 if r["Re"] else None
    last_re_day = d[d.Re.notna() & (d.Re > 0)].Date.max().date()
    if last_re_day < we:
        limits.append(f"Power BI mới có số Re tới {vn(last_re_day)}.")
    if cur["salary_days"] is not None and cur["salary_days"] < 7:
        limits.append(f"Lương NS mới vào BI {cur['salary_days']}/7 ngày của tuần này; Net Profit chưa trừ đủ lương.")
    # ngày cuối có User (BI hay chưa có User những ngày gần nhất)
    ud = d[(d.mk == mk) & d["User tổng"].notna() & (d["User tổng"] > 0)].Date.max().date()
    if ud < we:
        limits.append(f"Power BI chưa có User/CR từ {vn(ud + timedelta(days=1))}: các chỉ số User, CR chỉ so tới {vn(ud)}.")

    plat = {}
    for pf in ("iOS", "Adr", "Web"):
        plat[pf] = {"cur": bi_window(d, oh, ws, we, pf, mk), "prv": bi_window(d, oh, ps, pe, pf, mk)}

    # theo ngày
    daily = []
    for i in range(7):
        day = ws + timedelta(days=i)
        row = {"d": vn(day)}
        for pf in ("iOS", "Adr", "Web"):
            r = bi_window(d, oh, day, day, pf, mk)
            row[pf] = (r["Re"], r["Số đơn"])
        r = bi_window(d, oh, day, day)
        row["Re"] = r["Re"]
        daily.append(row)

    # --- Paid ads ---
    ads = load_ads(code)
    last_ad = ads.date.max().date()
    if last_ad < we:
        limits.append(f"Paid ads mới có số tới {vn(last_ad)}.")
    ac, ap_ = ads_group(ads, ws, we, ["channel", "platform"]), ads_group(ads, ps, pe, ["channel", "platform"])
    cc, cp_ = ads_group(ads, ws, we, ["channel", "platform", "campaign_name"]), ads_group(ads, ps, pe, ["channel", "platform", "campaign_name"])

    # --- GA4 ---
    g_path = ga4_csv(code, ps, we)
    if a.pull or not g_path.exists():
        g_path = pull_ga4(code, ps, we)
    g = pd.read_csv(g_path)
    g["d"] = pd.to_datetime(g["d"])
    ga_last = g.d.max().date()
    ga_end = min(we, ga_last)
    glen = (ga_end - ws).days + 1
    if ga_end < we:
        limits.append(f"GA4 mới xuất tới {vn(ga_last)}: so {glen} ngày {rng(ws, ga_end)} với {rng(ps, ps + timedelta(days=glen - 1))}.")
    gc = g[(g.d >= pd.Timestamp(ws)) & (g.d <= pd.Timestamp(ga_end))]
    gp = g[(g.d >= pd.Timestamp(ps)) & (g.d <= pd.Timestamp(ps + timedelta(days=glen - 1)))]
    mk_name = {"VN": "Vietnam"}.get(mk, mk)

    def gsum(df, plat_, ev, col="u"):
        x = df[(df.platform == plat_) & (df.event_name == ev) & (df.ct == mk_name)]
        return float(x[col].sum()) if len(x) else None

    # --- Store ---
    asc = load_asc(code)
    asc_last = min(df.Date.max() for df in asc.values()).date() if asc else None
    inst, perf = load_play(code, ps, we)
    play_last = inst.Date.max().date() if len(inst) else None
    cands = [x for x in (asc_last, play_last) if x]
    sw_end = None
    if cands:
        e = min(cands)
        sw_end = e - timedelta(days=(e.weekday() + 1) % 7)  # Chủ Nhật đủ số gần nhất ≤ e
        if sw_end > we:
            sw_end = we
    store = {}
    if sw_end:
        s_a, s_b = sw_end - timedelta(days=6), sw_end
        p_a, p_b = s_a - timedelta(days=7), s_a - timedelta(days=1)
        store["window"] = [str(s_a), str(s_b)]
        store["prev"] = [str(p_a), str(p_b)]
        if sw_end < we:
            limits.append(f"Store trễ: tuần Store đủ số gần nhất là {rng(s_a, s_b)} (ASC tới {vn(asc_last) if asc_last else DASH}, Play tới {vn(play_last) if play_last else DASH}).")
        def asum(kind, src, a_, b_):
            df = asc.get((kind, src))
            if df is None or mk not in df.columns:
                return None
            return float(df[(df.Date >= pd.Timestamp(a_)) & (df.Date <= pd.Timestamp(b_))][mk].sum())
        store["asc"] = {f"{k}|{s}": (asum(k, s, s_a, s_b), asum(k, s, p_a, p_b))
                        for (k, s) in sorted(asc.keys())}
        if len(inst):
            x = inst[(inst.Date >= pd.Timestamp(s_a)) & (inst.Date <= pd.Timestamp(s_b))]
            y = inst[(inst.Date >= pd.Timestamp(p_a)) & (inst.Date <= pd.Timestamp(p_b))]
            store["play_installs"] = (float(x["Daily User Installs"].sum()), float(y["Daily User Installs"].sum()))
        if len(perf):
            pv = perf[perf["Country / region"] == mk]
            def pf_(a_, b_):
                z = pv[(pv.Date >= pd.Timestamp(a_)) & (pv.Date <= pd.Timestamp(b_))]
                return float(z["Store listing acquisitions"].sum()), float(z["Store listing visitors"].sum()), int(z.Date.nunique())
            store["play_listing"] = (pf_(s_a, s_b), pf_(p_a, p_b))

    # ═════════ khối bảng cho trang báo cáo ═════════
    P, C = f"{rng(ps, pe)}", f"{rng(ws, we)}"
    blocks: list[dict] = []

    def kpi(label, c_, p_, fmt, good_up=True, note=""):
        return {"label": label, "value": fmt(c_), "delta": dl(c_, p_) if fmt is not None else "", "prev": fmt(p_),
                "tone": tone(c_, p_, good_up), "note": note}

    blocks.append({"type": "kpi", "title": f"Chỉ số chính ({C} so với {P})", "items": [
        kpi("Doanh thu (Re)", cur["Re"], prv["Re"], m),
        kpi("Net Profit", cur["net_profit"], prv["net_profit"], m, note="chưa trừ đủ lương" if (cur["salary_days"] or 7) < 7 else ""),
        {"label": "Me/Re NoAdmob", "value": n(cur["me_re"], 1) + "%", "delta": ppt(cur["me_re"], prv["me_re"]),
         "prev": n(prv["me_re"], 1) + "%", "tone": tone(cur["me_re"], prv["me_re"], False), "note": ""},
        kpi("Số đơn", cur["Số đơn"], prv["Số đơn"], n),
        kpi("Chi Paid Ads Install (4 kênh)", float(ac.spend.sum()), float(ap_.spend.sum()), m, False),
    ]})

    rows = []
    def line(label, key, fmt=m, good_up=True):
        rows.append([label, fmt(prv[key]), fmt(cur[key]), dl(cur[key], prv[key])])
    line("Doanh thu (Re) = IAP + Admob + Web", "Re")
    line("   IAP", "IAP"); line("   Admob", "Admob"); line("   Web (Transfer)", "Web")
    line("Số đơn", "Số đơn", n)
    line("ME Ads Install", "ME Ads Install"); line("ME Ads Non-Install", "ME Ads Non-Install"); line("Thuế", "Thuế")
    line("ME Booking", "ME Booking"); line("ME Branding", "ME Branding"); line("ME Tool", "ME Tool")
    sal = "Lương NS" + (f" ({cur['salary_days']}/7 ngày)" if (cur["salary_days"] or 7) < 7 else "")
    rows.append([sal, m(prv["Lương NS"]), m(cur["Lương NS"]), dl(cur["Lương NS"], prv["Lương NS"])])
    line("Tổng ME (7 khoản)", "me_all"); line("Net Profit = Re − Admob − ME", "net_profit")
    rows.append(["Me/Re NoAdmob", n(prv["me_re"], 1) + "%", n(cur["me_re"], 1) + "%", ppt(cur["me_re"], prv["me_re"])])
    blocks.append({"type": "table", "title": "Kinh doanh toàn sản phẩm", "source": "Power BI Business Metrics (hạt ngày, mọi thị trường)",
                   "cols": ["Chỉ số", P, C, "Δ"], "rows": rows})

    PFN = {"iOS": f"{mk} iOS", "Adr": f"{mk} Android", "Web": f"{mk} Web"}
    rows = []
    for pf in ("iOS", "Adr", "Web"):
        c_, p_ = plat[pf]["cur"], plat[pf]["prv"]
        rows.append([PFN[pf], m(p_["Re"], 2), m(c_["Re"], 2), dl(c_["Re"], p_["Re"]),
                     n(p_["Số đơn"]), n(c_["Số đơn"]), dl(c_["Số đơn"], p_["Số đơn"]),
                     n((c_["Re"] or 0) / (cur["Re"] or 1) * 100, 1) + "%"])
    rows.append([f"Thị trường khác", m(prv["Re"] - sum((plat[p]["prv"]["Re"] or 0) for p in plat), 2),
                 m(cur["Re"] - sum((plat[p]["cur"]["Re"] or 0) for p in plat), 2), "", "", "", "", ""])
    blocks.append({"type": "table", "title": f"Doanh thu theo nền tảng ({mk})", "source": "Power BI Business Metrics",
                   "cols": ["Nền tảng", f"Re {P}", f"Re {C}", "Δ Re", f"Đơn {P}", f"Đơn {C}", "Δ đơn", "Tỉ trọng Re"], "rows": rows})

    rows = []
    for r in daily:
        rows.append([r["d"], m(r["Re"], 1), m(r["iOS"][0], 2), n(r["iOS"][1]), m(r["Adr"][0], 2), n(r["Adr"][1]),
                     m(r["Web"][0], 1), n(r["Web"][1])])
    blocks.append({"type": "table", "title": "Re và số đơn theo ngày", "source": "Power BI Business Metrics",
                   "cols": ["Ngày", "Re tổng", f"Re {mk} iOS", "Đơn iOS", f"Re {mk} Android", "Đơn Android", f"Re {mk} Web", "Đơn Web"],
                   "rows": rows})

    # Paid ads theo kênh
    rows = []
    tot_c = tot_p = 0.0
    for ch in ("apple search ads", "facebook ads", "tiktok ads", "google ads"):
        for pf in ("iOS", "Android"):
            k = (ch, pf)
            if k not in ac.index and k not in ap_.index:
                continue
            sc = float(ac.spend.get(k, 0)); sp = float(ap_.spend.get(k, 0))
            vc = float(ac.conversion.get(k, 0)); vp = float(ap_.conversion.get(k, 0))
            lab = "FO/chuyển đổi" if ch == "google ads" else "cài"
            rows.append([CHANNEL_NAME[ch], pf, m(sp, 2), m(sc, 2), dl(sc, sp), n(vp), n(vc), dl(vc, vp),
                         n(sp / vp) if vp else DASH, n(sc / vc) if vc else DASH, dl(sc / vc if vc else None, sp / vp if vp else None), lab])
    tc, tp_ = float(ac.spend.sum()), float(ap_.spend.sum())
    rows.append(["Tổng 4 kênh (chi Install)", "", m(tp_, 2), m(tc, 2), dl(tc, tp_), "", "", "", "", "", "", ""])
    blocks.append({"type": "table", "title": "Paid Ads — 4 kênh", "source": "ASA, Meta, TikTok, Google Ads (đã làm sạch, đơn vị VND)",
                   "cols": ["Kênh", "Nền tảng", f"Chi {P}", f"Chi {C}", "Δ chi", f"Cài {P}", f"Cài {C}", "Δ cài", f"CPI {P}", f"CPI {C}", "Δ CPI", "Đơn vị đo"],
                   "rows": rows,
                   "note": "Google Ads: số ở cột 'Cài' là sự kiện chuyển đổi cấu hình ở campaign (FO), không phải số cài; chỉ so với chính nó. Tổng chỉ gồm chi Install (iOS/Android); chi Non-Install (Meta engagement) nằm ở dòng ME Ads Non-Install của bảng Kinh doanh. Nền tảng của TikTok suy từ tên campaign (mặc định Android)."})

    rows = []
    allc = sorted(set(cc.index) | set(cp_.index), key=lambda k: -float(cc.spend.get(k, 0)))
    for k in allc:
        sc = float(cc.spend.get(k, 0)); sp = float(cp_.spend.get(k, 0))
        if sc + sp < 100000:
            continue
        vc = float(cc.conversion.get(k, 0)); vp = float(cp_.conversion.get(k, 0))
        rows.append([CHANNEL_NAME[k[0]], k[2], k[1], m(sp, 2), m(sc, 2), n(vp), n(vc),
                     n(sp / vp) if vp else DASH, n(sc / vc) if vc else DASH])
    blocks.append({"type": "table", "title": "Paid Ads — theo campaign", "source": "Paid Ads đã làm sạch",
                   "cols": ["Kênh", "Campaign", "Nền tảng", f"Chi {P}", f"Chi {C}", f"Cài {P}", f"Cài {C}", f"CPI {P}", f"CPI {C}"], "rows": rows})

    # GA4
    rows = []
    GA_LAB = {"first_open": "Người dùng mới (first_open)", "upgrade_click": "Bấm nâng cấp (upgrade_click)",
              "paywall_coupon": "Xem coupon (paywall_coupon)", "paywall_coupon_apply": "Áp coupon (paywall_coupon_apply)",
              "paywall_coupon_success": "Áp coupon thành công", "purchase": "purchase (đơn chuyển khoản, lần bắn)",
              "in_app_purchase": "in_app_purchase (đơn IAP, lần bắn)"}
    for pl_, pl_lab in (("IOS", "iOS"), ("ANDROID", "Android")):
        for ev, lab in GA_LAB.items():
            col = "n" if ev in ("purchase", "in_app_purchase") else "u"
            cv, pv = gsum(gc, pl_, ev, col), gsum(gp, pl_, ev, col)
            rows.append([pl_lab, lab, n(pv), n(cv), dl(cv, pv)])
    blocks.append({"type": "table", "title": f"GA4 — hành vi trong app ({mk}, {glen} ngày)", "source": f"GA4 BigQuery; {rng(ws, ga_end)} so với {rng(ps, ps + timedelta(days=glen - 1))}",
                   "cols": ["Nền tảng", "Chỉ số", "Tuần trước", "Tuần này", "Δ"], "rows": rows,
                   "note": "Người dùng = số user duy nhất mỗi ngày cộng lại; purchase = đơn chuyển khoản (web), in_app_purchase = đơn IAP; đều là số lần bắn sự kiện, ghi thấp hơn Số đơn Power BI."})

    # Store
    rows = []
    if store.get("asc"):
        lab = {("Impression", "Browse"): "Hiển thị — Browse", ("Impression", "StoreSearch"): "Hiển thị — Search",
               ("ProductPageView", "Browse"): "Xem trang SP — Browse", ("ProductPageView", "StoreSearch"): "Xem trang SP — Search",
               ("ProductPageView", "AppReferrer"): "Xem trang SP — App giới thiệu",
               ("Install", "Browse"): "Cài — Browse", ("Install", "StoreSearch"): "Cài — Search", ("Install", "AppReferrer"): "Cài — App giới thiệu",
               ("Install", "WebReferrer"): "Cài — Web giới thiệu"}
        for key, (c_, p_) in store["asc"].items():
            k, s = key.split("|")
            if (k, s) in lab:
                rows.append(["App Store (iOS)", lab[(k, s)], n(p_), n(c_), dl(c_, p_)])
    if store.get("play_installs"):
        c_, p_ = store["play_installs"]
        rows.append(["Google Play", "Cài (người dùng/ngày cộng lại)", n(p_), n(c_), dl(c_, p_)])
    if store.get("play_listing"):
        (ca, cv_, cd), (pa, pv_, pd_) = store["play_listing"]
        if cd == 7 and pd_ == 7:
            rows.append(["Google Play", f"Khách vào trang ({mk})", n(pv_), n(cv_), dl(cv_, pv_)])
            rows.append(["Google Play", f"Cài từ trang ({mk})", n(pa), n(ca), dl(ca, pa)])
        rows.append(["Google Play", "Tỉ lệ chuyển đổi trang", n(pa / pv_ * 100, 1) + "%" if pv_ else DASH,
                     n(ca / cv_ * 100, 1) + "%" if cv_ else DASH, ppt(ca / cv_ * 100 if cv_ else None, pa / pv_ * 100 if pv_ else None)])
        if cd < 7 or pd_ < 7:
            limits.append(f"Play store listing có {cd}/7 ngày (tuần này Store) và {pd_}/7 ngày (tuần trước) nên chỉ so tỉ lệ chuyển đổi, không so số khách/cài tuyệt đối.")
    if rows:
        w = store["window"]
        pw = store["prev"]
        blocks.append({"type": "table", "title": f"Store ({mk})", "source": "App Store Connect, Google Play (GCS)",
                       "cols": ["Store", "Chỉ số", f"{rng(date.fromisoformat(pw[0]), date.fromisoformat(pw[1]))}",
                                f"{rng(date.fromisoformat(w[0]), date.fromisoformat(w[1]))}", "Δ"], "rows": rows})

    result = {"product": code, "market": mk, "week": [str(ws), str(we)], "prev": [str(ps), str(pe)], "limits": limits,
              "bi": {"cur": cur, "prv": prv, "platform": plat, "daily": daily},
              "ga4": {"window": [str(ws), str(ga_end)], "file": str(g_path.relative_to(ROOT))},
              "store": store, "blocks": blocks}
    out = Path(a.out) if a.out else (raw_dir("Business Metrics", "_weekly_report", code=code) / f"{code}_weekly_{ws}_{we}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1, default=lambda o: None if _na(o) else float(o) if hasattr(o, "__float__") else str(o)), encoding="utf-8")
    print(f"[{code}] tuần {ws}..{we} so {ps}..{pe} → {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    for l in limits:
        print("  giới hạn:", l)
    for b in blocks:
        print(f"  khối {b['type']}: {b['title']}")


if __name__ == "__main__":
    main()
