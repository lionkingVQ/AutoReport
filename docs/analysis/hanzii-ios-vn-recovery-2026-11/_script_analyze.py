"""Hanzii iOS VN recovery analysis — reads only real repo data, writes tables to docs/analysis."""
import os, sys, json
import pandas as pd, numpy as np

ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
R = os.path.join(ROOT, "products", "HA", "Raw Data")
OUTD = os.path.join(ROOT, "docs", "analysis", "hanzii-ios-vn-recovery-2026-11")
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(__file__), "analyze_out.txt"), "w", encoding="utf-8")
def P(*a):
    print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 60); pd.set_option("display.max_rows", 500)

REV_END = pd.Timestamp("2026-11-18")   # Power BI confirmed through 18/11
SRC_ASOF = "Power BI BusMetrics, file pulled 22/11/2026 15:00; dùng tới 18/11 (19/11 dở dang bị loại)"

def bm(mkt, plat):
    fr = []
    for q in ["Q3", "Q4"]:
        f = os.path.join(R, "Business Metrics", "2026", f"HA_busMetrics_{mkt}_{plat}_{q}_2026.csv")
        if os.path.exists(f):
            fr.append(pd.read_csv(f))
    d = pd.concat(fr); d["Date"] = pd.to_datetime(d["Date"])
    d = d[(d.Date >= "2026-09-01") & (d.Date <= REV_END)].sort_values("Date").drop_duplicates("Date").set_index("Date")
    d["PurchaseRev"] = d[["IAP", "Mobile", "Web"]].fillna(0).sum(axis=1)
    d["NU_Organic_est"] = d["New User Tổng"] - d["User Ads"]   # ước lượng, xem ghi chú
    return d

# ---------------------------------------------------------------- periods
PER = {
    "Baseline 28/10–03/11": ("2026-10-28", "2026-11-03"),
    "Sale/sự cố 04–05/11": ("2026-11-04", "2026-11-05"),
    "Phục hồi sớm 06–12/11": ("2026-11-06", "2026-11-12"),
    "Phục hồi tiếp 13–18/11": ("2026-11-13", "2026-11-18"),
}
ALT = {"Baseline TB tháng 10 (01–31/10)": ("2026-10-01", "2026-10-31"),
       "Baseline 4 tuần 07/10–03/11": ("2026-10-07", "2026-11-03")}

def per_stats(d, a, b):
    x = d.loc[a:b]
    n = len(x)
    out = {"Số ngày": n}
    for c, lab in [("Re", "Revenue/ngày"), ("PurchaseRev", "Purchase Revenue/ngày"), ("IAP", "IAP/ngày"),
                   ("Mobile", "Mobile (chuyển khoản)/ngày"), ("Admob", "Admob/ngày"), ("Số đơn", "Số đơn/ngày"),
                   ("New User Tổng", "NU/ngày"), ("User tổng", "User tổng/ngày"), ("User Ads", "User Ads/ngày"),
                   ("NU_Organic_est", "NU Organic (ước)/ngày"), ("ME tổng", "ME tổng (Ads+thuế)/ngày")]:
        s = x[c]
        out[lab] = s.mean(skipna=True)
    # ratio metrics computed from sums over days where both available
    ok = x.dropna(subset=["User tổng"])
    out["CR (Số đơn/User tổng)"] = ok["Số đơn"].sum() / ok["User tổng"].sum() if len(ok) else np.nan
    out["Purchase Rev/Order"] = x["PurchaseRev"].sum() / x["Số đơn"].sum()
    out["Me/Re (ME tổng/Re)"] = x["ME tổng"].sum() / x["Re"].sum()
    out["Ngày thiếu User"] = int(x["User tổng"].isna().sum())
    return out

v = bm("VN", "iOS")
rows = {k: per_stats(v, *p) for k, p in {**ALT, **PER}.items()}
ptab = pd.DataFrame(rows)
P("== VN iOS period stats\n", ptab.to_string())

def recovery(base_key):
    b = ptab[base_key]
    out = {}
    for k in ["Phục hồi sớm 06–12/11", "Phục hồi tiếp 13–18/11", "Sale/sự cố 04–05/11"]:
        out[k] = (ptab[k] / b * 100)
    return pd.DataFrame(out)
metrics_rr = ["Revenue/ngày", "Purchase Revenue/ngày", "IAP/ngày", "Mobile (chuyển khoản)/ngày", "Số đơn/ngày", "Purchase Rev/Order",
              "NU/ngày", "CR (Số đơn/User tổng)", "User Ads/ngày", "NU Organic (ước)/ngày", "Me/Re (ME tổng/Re)"]
rr = {}
for bk in ["Baseline 28/10–03/11", "Baseline TB tháng 10 (01–31/10)", "Baseline 4 tuần 07/10–03/11"]:
    rr[bk] = recovery(bk).loc[metrics_rr]
    P("== Recovery vs", bk, "\n", rr[bk].round(1).to_string())

# same-weekday baseline: for each post day, mean of same weekday in 07/10–03/11 (4 weeks)
def dow_recovery(d, col, a, b):
    base = d.loc["2026-10-07":"2026-11-03"]
    x = d.loc[a:b]
    bd = base.groupby(base.index.dayofweek)[col].mean()
    exp = x.index.dayofweek.map(bd)
    return x[col].sum() / np.nansum(exp) * 100
dow = {}
for k in ["Phục hồi sớm 06–12/11", "Phục hồi tiếp 13–18/11"]:
    a, b = PER[k]
    dow[k] = {c: dow_recovery(v, c, a, b) for c in ["Re", "PurchaseRev", "Số đơn", "New User Tổng", "User Ads"]}
dowt = pd.DataFrame(dow)
P("== Same-weekday recovery (base = same DOW avg 07/10–03/11)\n", dowt.round(1).to_string())

# ---------------------------------------------------------------- daily table + chart
dd = v.loc["2026-10-01":].copy()
dd["Rev_MA3"] = dd["Re"].rolling(3).mean(); dd["Rev_MA7"] = dd["Re"].rolling(7).mean()
dd["Orders_MA7"] = dd["Số đơn"].rolling(7).mean(); dd["NU_MA7"] = dd["New User Tổng"].rolling(7).mean()
dd["Thứ"] = dd.index.day_name().str[:3]
daily_cols = ["Thứ", "Re", "IAP", "Mobile", "Admob", "PurchaseRev", "Số đơn", "%CR_Tổng", "User tổng", "New User Tổng", "User Ads", "NU_Organic_est", "ME tổng", "Me/Re", "Rev_MA3", "Rev_MA7", "Orders_MA7", "NU_MA7"]
dd[daily_cols].to_csv(os.path.join(OUTD, "01_daily_recovery_vn_ios.csv"), encoding="utf-8-sig", float_format="%.4f")
P("== daily\n", dd[daily_cols].round(0).to_string())

try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import matplotlib.dates as mdates
    fig, ax = plt.subplots(2, 1, figsize=(12, 7), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    m = 1e6
    ax[0].bar(dd.index, dd["Re"] / m, color="#c9d6e8", label="Revenue ngày (Re)")
    ax[0].plot(dd.index, dd["Rev_MA3"] / m, color="#3b6fb6", lw=1.5, label="MA3")
    ax[0].plot(dd.index, dd["Rev_MA7"] / m, color="#1b2f55", lw=2.2, label="MA7")
    ax[0].axvline(pd.Timestamp("2026-11-05"), color="#c0392b", ls="--", lw=1.5); ax[0].text(pd.Timestamp("2026-11-05"), ax[0].get_ylim()[1]*0.92, " 05/11", color="#c0392b")
    ax[0].axvspan(pd.Timestamp("2026-10-27 12:00"), pd.Timestamp("2026-11-03 12:00"), color="#2e7d32", alpha=0.07, label="Baseline 28/10–03/11")
    ax[0].set_ylabel("Triệu VND"); ax[0].legend(loc="upper right", fontsize=8); ax[0].set_title("Hanzii — iOS Việt Nam: Revenue theo ngày (Power BI, tới 18/11/2026)")
    ax[1].plot(dd.index, dd["New User Tổng"], color="#7f8c8d", lw=1, label="NU")
    ax[1].plot(dd.index, dd["NU_MA7"], color="#34495e", lw=2, label="NU MA7")
    ax2 = ax[1].twinx(); ax2.plot(dd.index, dd["Orders_MA7"], color="#e67e22", lw=2, label="Số đơn MA7"); ax2.set_ylabel("Số đơn MA7")
    ax[1].axvline(pd.Timestamp("2026-11-05"), color="#c0392b", ls="--", lw=1.5); ax[1].set_ylabel("NU")
    ax[1].legend(loc="upper left", fontsize=8); ax2.legend(loc="upper right", fontsize=8)
    ax[1].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    fig.tight_layout(); fig.savefig(os.path.join(OUTD, "chart_daily_revenue_vn_ios.png"), dpi=130)
    P("chart ok")
except Exception as e:
    P("chart failed", e)

# ---------------------------------------------------------------- weekly Oct vs Nov
WK = [("W1", "2026-10-01", "2026-10-07", "2026-11-01", "2026-11-07"),
      ("W2", "2026-10-08", "2026-10-14", "2026-11-08", "2026-11-14"),
      ("W3 (15–18 cùng ngày lịch)", "2026-10-15", "2026-10-18", "2026-11-15", "2026-11-18"),
      ("W3 (cùng thứ: 18–21/10 vs 15–18/11)", "2026-10-18", "2026-10-21", "2026-11-15", "2026-11-18")]

def ads_spend_vn_ios():
    p = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_all_cleaned.csv"))
    p["date"] = pd.to_datetime(p["date"])
    return p
PA = ads_spend_vn_ios()

def wk_stats(d, a, b, mkt="VN", plat="iOS", drop_pos=()):
    x_all = d.loc[a:b]
    keep = [i for i in range(len(x_all)) if i not in drop_pos]
    x = x_all  # revenue/orders/ME: mọi ngày
    xu = x_all.iloc[keep]  # chỉ số user: bỏ ngày mà T11 thiếu User (và ngày ghép cặp ở T10)
    ok = xu.dropna(subset=["User tổng"])
    pa = PA[(PA.market == mkt) & (PA.platform == plat) & (PA.date >= a) & (PA.date <= b)]
    inst = pa[pa.type == "install"]
    return {
        "Số ngày": len(x), "Ngày dùng cho chỉ số user": len(ok),
        "NU": ok["New User Tổng"].sum(), "NU ngày thiếu": int(x_all["New User Tổng"].isna().sum()),
        "User Ads (BI)": ok["User Ads"].sum(),
        "NU Organic (ước = NU − User Ads)": ok["NU_Organic_est"].sum(),
        "CR (Số đơn/User tổng)": ok["Số đơn"].sum() / ok["User tổng"].sum(),
        "Revenue (Re)": x["Re"].sum(), "Purchase Revenue": x["PurchaseRev"].sum(), "Số đơn": x["Số đơn"].sum(),
        "Purchase Rev/Order": x["PurchaseRev"].sum() / x["Số đơn"].sum(),
        "ME tổng (Ads Install+Non-Install+Thuế, BI)": x["ME tổng"].sum(),
        "Ads Me/Re": x["ME tổng"].sum() / x["Re"].sum(),
        "CPI tổng (BI: ME Ads Install / User Ads)": ok["ME Ads Install"].sum() / ok["User Ads"].sum(),
        "Spend kênh (file cleaned)": inst.spend.sum(), "Installs kênh (file cleaned)": inst.conversion.sum(),
    }

def _unused(d, a, b, mkt="VN", plat="iOS"):
    x = d.loc[a:b]
    ok = x.dropna(subset=["User tổng"])
    pa = PA[(PA.market == mkt) & (PA.platform == plat) & (PA.date >= a) & (PA.date <= b)]
    inst = pa[pa.type == "install"]
    return {
        "Số ngày": len(x),
        "NU": x["New User Tổng"].sum(), "NU ngày thiếu": int(x["New User Tổng"].isna().sum()),
        "User Ads (BI)": x["User Ads"].sum(),
        "NU Organic (ước = NU − User Ads)": x["NU_Organic_est"].sum(),
        "CR (Số đơn/User tổng)": ok["Số đơn"].sum() / ok["User tổng"].sum(),
        "Revenue (Re)": x["Re"].sum(), "Purchase Revenue": x["PurchaseRev"].sum(), "Số đơn": x["Số đơn"].sum(),
        "Purchase Rev/Order": x["PurchaseRev"].sum() / x["Số đơn"].sum(),
        "ME tổng (Ads Install+Non-Install+Thuế, BI)": x["ME tổng"].sum(),
        "Ads Me/Re": x["ME tổng"].sum() / x["Re"].sum(),
        "CPI tổng (BI: ME Ads Install / User Ads)": x["ME Ads Install"].sum() / x["User Ads"].sum(),
        "Spend kênh (file cleaned)": inst.spend.sum(), "Installs kênh (file cleaned)": inst.conversion.sum(),
    }

wk = []
for name, oa, ob, na, nb in WK:
    xn = v.loc[na:nb]
    miss = tuple(i for i in range(len(xn)) if pd.isna(xn["User tổng"].iloc[i]))
    o = wk_stats(v, oa, ob, drop_pos=miss); n = wk_stats(v, na, nb, drop_pos=miss)
    for k in o:
        if k in ("Số ngày", "NU ngày thiếu", "Ngày dùng cho chỉ số user"):
            continue
        diff = n[k] - o[k]; g = diff / o[k] * 100 if o[k] else np.nan
        wk.append({"Tuần": name, "Kỳ T10": f"{oa[8:]}/{oa[5:7]}–{ob[8:]}/{ob[5:7]}", "Kỳ T11": f"{na[8:]}/{na[5:7]}–{nb[8:]}/{nb[5:7]}",
                   "Chỉ số": k, "T10": o[k], "T11": n[k], "Chênh lệch": diff, "Growth %": g,
                   "Ngày T10/T11": f"{o['Số ngày']}/{n['Số ngày']}", "Ngày dùng cho chỉ số user": f"{o['Ngày dùng cho chỉ số user']}/{n['Ngày dùng cho chỉ số user']}"})
wkt = pd.DataFrame(wk)
wkt.to_csv(os.path.join(OUTD, "02_weekly_oct_vs_nov_vn_ios.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
P("== weekly\n", wkt.to_string())

# ---------------------------------------------------------------- Total ME/RE at VN market level (all platforms)
def overhead():
    o = pd.read_csv(os.path.join(R, "Business Metrics/2026/HA_busMetrics_Overhead_2026.csv")); o["Date"] = pd.to_datetime(o["Date"])
    return o
OH = overhead()
def market_total(mkt, a, b):
    re = me = 0
    for plat in ["iOS", "Adr", "Web"]:
        try:
            d = bm(mkt, plat).loc[a:b]
        except Exception:
            continue
        re += d["Re"].sum(); me += d["ME tổng"].sum()
    oh = OH[(OH["Thị trường"] == mkt) & (OH.Date >= a) & (OH.Date <= b)]
    ohs = oh[["ME Booking", "ME Branding", "ME Tool"]].fillna(0).sum().sum()
    return {"Re thị trường (iOS+Adr+Web)": re, "ME Ads+Thuế": me, "ME Booking+Branding+Tool": ohs,
            "Total ME (không gồm Lương NS)": me + ohs, "Ads Me/Re": me / re, "Total Me/Re (excl. Lương NS)": (me + ohs) / re}
tm = []
for name, oa, ob, na, nb in WK[:3]:
    o = market_total("VN", oa, ob); n = market_total("VN", na, nb)
    for k in o:
        tm.append({"Tuần": name, "Chỉ số": k, "T10": o[k], "T11": n[k], "Growth %": (n[k] - o[k]) / o[k] * 100 if o[k] else np.nan})
tmt = pd.DataFrame(tm)
P("== VN market total ME/RE\n", tmt.to_string())

# iOS breakdown table (NU/CR/ME/MERE) by period
brk = ptab.loc[["Số ngày", "NU/ngày", "User Ads/ngày", "NU Organic (ước)/ngày", "CR (Số đơn/User tổng)", "Số đơn/ngày", "Purchase Rev/Order", "Revenue/ngày", "ME tổng (Ads+thuế)/ngày", "Me/Re (ME tổng/Re)", "Ngày thiếu User"]]
brk.to_csv(os.path.join(OUTD, "03_nu_cr_me_mere_breakdown_vn_ios.csv"), encoding="utf-8-sig", float_format="%.4f")
pd.concat({k: v_ for k, v_ in rr.items()}).to_csv(os.path.join(OUTD, "01b_recovery_rates_vn_ios.csv"), encoding="utf-8-sig", float_format="%.2f")
dowt.to_csv(os.path.join(OUTD, "01c_recovery_same_weekday_vn_ios.csv"), encoding="utf-8-sig", float_format="%.2f")
tmt.to_csv(os.path.join(OUTD, "03b_total_me_re_vn_market.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")

# ---------------------------------------------------------------- UA channel performance VN iOS
ch = PA[(PA.market == "VN") & (PA.date >= "2026-10-01")].copy()
def wkey(dt):
    if dt <= pd.Timestamp("2026-11-03"):
        return "a) 01–31/10" if dt <= pd.Timestamp("2026-10-31") else "b) 01–03/11"
    if dt <= pd.Timestamp("2026-11-05"): return "c) 04–05/11"
    if dt <= pd.Timestamp("2026-11-12"): return "d) 06–12/11"
    if dt <= pd.Timestamp("2026-11-18"): return "e) 13–18/11"
    if dt <= pd.Timestamp("2026-11-21"): return "f) 19–21/11"
    return "g) 22/11 (dở dang)"
ch["Kỳ"] = ch.date.apply(wkey)
ua = ch[ch.type == "install"].groupby(["platform", "channel", "Kỳ"]).agg(
    ngay=("date", "nunique"), spend=("spend", "sum"), imp=("impression", "sum"), click=("click", "sum"), inst=("conversion", "sum"), last=("date", "max")).reset_index()
ua["spend/ngày"] = ua.spend / ua.ngay; ua["inst/ngày"] = ua.inst / ua.ngay; ua["CPI"] = ua.spend / ua.inst
ua["CTR"] = ua.click / ua.imp; ua["CVR click→inst"] = ua.inst / ua.click
ua.to_csv(os.path.join(OUTD, "04_ua_channel_performance_vn.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
P("== UA VN\n", ua.to_string())
nonins = ch[ch.type != "install"].groupby(["platform", "channel", "Kỳ"]).spend.sum()
P("non-install spend\n", nonins)

# reconcile BI ME Ads Install vs channel spend, Oct
for a, b in [("2026-10-01", "2026-10-31"), ("2026-11-01", "2026-11-04"), ("2026-11-05", "2026-11-18")]:
    bi = v.loc[a:b]["ME Ads Install"].sum(); cs = ch[(ch.platform == "iOS") & (ch.type == "install") & (ch.date >= a) & (ch.date <= b)].spend.sum()
    bu = v.loc[a:b]["User Ads"].sum(); ci = ch[(ch.platform == "iOS") & (ch.type == "install") & (ch.date >= a) & (ch.date <= b)].conversion.sum()
    P(f"reconcile {a}..{b}: BI ME Ads Install={bi:,.0f} vs channel spend={cs:,.0f} ({(cs/bi-1)*100:.1f}%) | BI User Ads={bu:,.0f} vs channel installs={ci:,.0f} ({(ci/bu-1)*100:.1f}%)")

# ---------------------------------------------------------------- ASA deep dive (USD, source file)
asa = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-22.csv")); asa["date"] = pd.to_datetime(asa.date)
asa = asa[(asa.date >= "2026-10-01")]
asa["Kỳ"] = asa.date.apply(wkey)
def asa_agg(g):
    s = g[["impressions", "taps", "installs", "spend", "tapInstalls", "viewInstalls", "tapNewDownloads", "tapRedownloads", "totalNewDownloads", "totalRedownloads"]].sum()
    n = g.date.nunique()
    return pd.Series({"Số ngày": n, "Spend USD": s.spend, "Spend/ngày": s.spend / n, "Impr/ngày": s.impressions / n, "Taps/ngày": s.taps / n,
                      "Installs/ngày": s.installs / n, "TTR": s.taps / s.impressions, "Avg CPT": s.spend / s.taps, "Tap CR (tapInstalls/taps)": s.tapInstalls / s.taps,
                      "CPA (spend/installs)": s.spend / s.installs, "% Redownload (tap)": s.tapRedownloads / max(s.tapInstalls, 1), "New DL/ngày": s.totalNewDownloads / n,
                      "CPA New DL": s.spend / s.totalNewDownloads})
asa_mk = asa.groupby(["market", "Kỳ"]).apply(asa_agg).reset_index()
asa_mk.to_csv(os.path.join(OUTD, "05_asa_by_market_period.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
P("== ASA by market\n", asa_mk[asa_mk.market.isin(["VN", "TH", "ID"])].to_string())
asa_vn = asa[asa.market == "VN"].groupby(["loai_campaign", "Kỳ"]).apply(asa_agg).reset_index()
asa_vn.to_csv(os.path.join(OUTD, "05b_asa_vn_by_campaign_type.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
P("== ASA VN by type\n", asa_vn.to_string())
asa_vn_c = asa[asa.market == "VN"].groupby(["campaignName", "Kỳ"]).apply(asa_agg).reset_index()
P("== ASA VN by campaign\n", asa_vn_c.to_string())
asa_vn_d = asa[asa.market == "VN"].groupby("date")[["impressions", "taps", "installs", "spend", "totalNewDownloads"]].sum()
asa_vn_d.to_csv(os.path.join(OUTD, "05c_asa_vn_daily.csv"), encoding="utf-8-sig", float_format="%.4f")

kw = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/asa_api_keywords_HA_2026-11-01_2026-11-30.csv")); kw["date"] = pd.to_datetime(kw.date)
kv = kw[kw.campaignName.str.startswith("VN_")].copy()
kv["brand"] = kv.keyword.str.lower().str.contains("hanzii|hanzi |hán zii", regex=True)
kv["Kỳ"] = kv.date.apply(wkey)
kb = kv.groupby(["brand", "Kỳ"])[["impressions", "taps", "installs", "spend"]].sum()
kb["CPT"] = kb.spend / kb.taps; kb["CPA"] = kb.spend / kb.installs; kb["TTR"] = kb.taps / kb.impressions
P("== ASA VN keyword brand/non-brand (Nov only)\n", kb.to_string(), "\n kw date range", kv.date.min(), kv.date.max())
topk = kv.groupby("keyword")[["impressions", "taps", "installs", "spend"]].sum().sort_values("spend", ascending=False).head(20)
topk["CPA"] = topk.spend / topk.installs
P("top kw VN Nov\n", topk.to_string())
kb.to_csv(os.path.join(OUTD, "05d_asa_vn_keyword_brand_nonbrand_nov.csv"), encoding="utf-8-sig", float_format="%.4f")
topk.to_csv(os.path.join(OUTD, "05e_asa_vn_top_keywords_nov.csv"), encoding="utf-8-sig", float_format="%.4f")
# ASA kw sum vs campaign sum Nov reconcile
P("kw VN Nov spend", kv.spend.sum(), "campaign VN Nov spend", asa[(asa.market == "VN") & (asa.date >= "2026-11-01")].spend.sum(), "kw maxdate", kv.date.max())

# ---------------------------------------------------------------- market comparison
mc = []
for mkt in ["VN", "TH", "ID"]:
    for plat in ["iOS", "Adr"]:
        d = bm(mkt, plat)
        for bk, (a, b) in {"Baseline 28/10–03/11": PER["Baseline 28/10–03/11"], "TB T10": ALT["Baseline TB tháng 10 (01–31/10)"]}.items():
            base = per_stats(d, a, b)
            for k in ["Phục hồi sớm 06–12/11", "Phục hồi tiếp 13–18/11"]:
                cur = per_stats(d, *PER[k])
                row = {"Thị trường": mkt, "Nền tảng": plat, "Baseline": bk, "Kỳ": k}
                for m_ in ["Revenue/ngày", "Purchase Revenue/ngày", "Số đơn/ngày", "NU/ngày", "User Ads/ngày", "CR (Số đơn/User tổng)", "Purchase Rev/Order", "Me/Re (ME tổng/Re)"]:
                    row[m_ + " base"] = base[m_]; row[m_ + " cur"] = cur[m_]; row[m_ + " RR%"] = cur[m_] / base[m_] * 100 if base[m_] else np.nan
                mc.append(row)
mct = pd.DataFrame(mc)
mct.to_csv(os.path.join(OUTD, "06_market_comparison.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
P("== market comparison (RR%)\n", mct[["Thị trường", "Nền tảng", "Baseline", "Kỳ"] + [c for c in mct.columns if c.endswith("RR%")]].round(1).to_string())
P(mct[(mct.Baseline == "Baseline 28/10–03/11")][["Thị trường", "Nền tảng", "Kỳ", "Revenue/ngày base", "Revenue/ngày cur", "NU/ngày base", "NU/ngày cur", "CR (Số đơn/User tổng) base", "CR (Số đơn/User tổng) cur", "Me/Re (ME tổng/Re) base", "Me/Re (ME tokens/Re) cur" if False else "Me/Re (ME tổng/Re) cur"]].round(3).to_string())

# daily spike pattern check VN iOS vs VN Android (Mobile share)
va = bm("VN", "Adr")
cmp_ = pd.DataFrame({"iOS_Re": v.loc["2026-10-01":, "Re"], "iOS_orders": v.loc["2026-10-01":, "Số đơn"], "iOS_Mobile": v.loc["2026-10-01":, "Mobile"],
                     "Adr_Re": va.loc["2026-10-01":, "Re"], "Adr_orders": va.loc["2026-10-01":, "Số đơn"], "Adr_Mobile": va.loc["2026-10-01":, "Mobile"]})
cmp_["dow"] = cmp_.index.day_name().str[:3]
P("== VN iOS vs Android daily\n", cmp_.round(0).to_string())
P("corr orders iOS vs Adr:", cmp_.iOS_orders.corr(cmp_.Adr_orders))
P("DOW avg orders iOS (01/10–03/11):\n", v.loc["2026-10-01":"2026-11-03"].groupby(v.loc["2026-10-01":"2026-11-03"].index.day_name())["Số đơn"].mean())

# data quality
dq = []
for mkt in ["VN", "TH", "ID"]:
    for plat in ["iOS", "Adr"]:
        d = bm(mkt, plat).loc["2026-10-01":]
        dq.append({"File": f"HA_busMetrics_{mkt}_{plat}_Q4_2026", "Ngày đầu": d.index.min().date(), "Ngày cuối dùng": d.index.max().date(),
                   "Ngày thiếu User tổng": ", ".join(x.strftime("%d/%m") for x in d[d["User tổng"].isna()].index),
                   "Ngày User Organic âm": ", ".join(x.strftime("%d/%m") for x in d[d["User Organic"] < 0].index)})
dqt = pd.DataFrame(dq); P("== DQ\n", dqt.to_string())
dqt.to_csv(os.path.join(OUTD, "08_data_quality_bm.csv"), index=False, encoding="utf-8-sig")
LOG.close()
