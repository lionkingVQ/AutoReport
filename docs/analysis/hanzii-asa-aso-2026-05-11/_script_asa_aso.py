import os, glob, re, json, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-asa-aso-2026-05-11"
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "asa_aso.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500); pd.set_option("display.max_colwidth", 45)
MK = ["VN", "TH", "ID", "KR", "JP", "TW"]
# ---------------- FX
fx = pd.read_csv(r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\Raw Data\FX\usdvnd_daily.csv", parse_dates=["date"]).set_index("date")["rate"].sort_index()
fxm = fx.resample("MS").mean()
P("fx range", fx.index.min(), fx.index.max(), "last", fx.iloc[-1])
# ---------------- ASA
a = pd.read_csv(glob.glob(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv"))[-1], parse_dates=["date"])
a = a[a.date <= "2026-11-27"]
P("asa range", a.date.min(), a.date.max(), "markets", a.market.unique(), "types", a.loai_campaign.unique())
a["m"] = a.date.dt.to_period("M")
def agg(g):
    s = g[["impressions", "taps", "installs", "spend", "tapInstalls", "tapNewDownloads", "tapRedownloads", "totalNewDownloads", "totalRedownloads"]].sum(); n = g.date.nunique()
    return pd.Series({"ngày": n, "spend $/ngày": s.spend / n, "impr/ngày": s.impressions / n, "taps/ngày": s.taps / n, "installs/ngày": s.installs / n, "new DL/ngày": s.totalNewDownloads / n,
                      "TTR": s.taps / s.impressions if s.impressions else np.nan, "CPT $": s.spend / s.taps if s.taps else np.nan, "Tap CR": s.tapInstalls / s.taps if s.taps else np.nan,
                      "CPA $": s.spend / s.installs if s.installs else np.nan, "CPA new $": s.spend / s.totalNewDownloads if s.totalNewDownloads else np.nan,
                      "redl %": s.tapRedownloads / s.tapInstalls * 100 if s.tapInstalls else np.nan})
am = a[(a.date >= "2025-05-01")].groupby(["market", "m"]).apply(agg)
for mk in ["VN", "TH", "ID", "KR", "JP", "TW"]:
    if mk in am.index.get_level_values(0):
        x = am.loc[mk]; x = x[(x.index >= pd.Period("2025-05")) ]
        P(f"== ASA monthly {mk}\n", x.round(3).to_string())
am.reset_index().to_csv(os.path.join(OUTD, "01_asa_monthly_by_market.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
tm = a[(a.date >= "2026-05-01") & a.market.isin(["VN", "TH"])].groupby(["market", "loai_campaign", "m"]).apply(agg)
P("== ASA VN/TH by campaign type × month\n", tm[["spend $/ngày", "installs/ngày", "TTR", "CPA new $", "redl %"]].round(3).to_string())
tm.reset_index().to_csv(os.path.join(OUTD, "02_asa_by_type_month.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
# totals May-Nov 2026 vs May-Nov 2025
for lab, x0, x1 in [("2025 05-01..11-27", "2025-05-01", "2025-11-27"), ("2026 05-01..11-27", "2026-05-01", "2026-11-27")]:
    g = a[(a.date >= x0) & (a.date <= x1)].groupby("market").apply(agg)
    g["spend tổng $"] = g["spend $/ngày"] * g["ngày"]
    P(f"== ASA totals {lab}\n", g.round(3).to_string())
# ---------------- ASA keywords
kfiles = ["asa_api_keywords_HA_2026-05-27_2026-07-31.csv", "asa_api_keywords_HA_2026-08-16_2026-09-15.csv", "asa_api_keywords_HA_2026-11-01_2026-11-30.csv"]
kw = pd.concat([pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned", f)) for f in kfiles]); kw["date"] = pd.to_datetime(kw.date)
kw["mk"] = kw.campaignName.str[:2]
kw = kw[kw.mk.isin(["VN", "TH"])]
kw["kper"] = np.select([kw.date <= "2026-07-31", kw.date <= "2026-09-15"], ["27/05–31/07", "16/08–15/09"], "01–27/11")
kw = kw[kw.date <= "2026-11-27"]
kw["brand"] = kw.keyword.str.lower().str.contains("hanzi|hanzii")
ka = kw.groupby(["mk", "kper", "brand"])[["impressions", "taps", "installs", "spend"]].sum(); ka["CPA"] = ka.spend / ka.installs; ka["TTR"] = ka.taps / ka.impressions
P("== ASA keyword brand split\n", ka.round(3).to_string())
for mk in ["VN", "TH"]:
    k = kw[kw.mk == mk].groupby(["keyword", "kper"])[["impressions", "taps", "installs", "spend"]].sum().unstack(fill_value=0)
    tot = k["spend"].sum(axis=1).sort_values(ascending=False)
    top = tot.head(15).index
    t = pd.DataFrame({f"spend {p}": k["spend"][p] for p in k["spend"].columns}).loc[top]
    for p in k["spend"].columns:
        t[f"CPA {p}"] = (k["spend"][p] / k["installs"][p].replace(0, np.nan)).loc[top]
    P(f"== ASA top keywords {mk}\n", t.round(2).to_string())
    t.to_csv(os.path.join(OUTD, f"03_asa_top_keywords_{mk}.csv"), encoding="utf-8-sig", float_format="%.3f")
    # concentration + waste
    kk = kw[(kw.mk == mk)].groupby("keyword")[["spend", "installs", "taps", "impressions"]].sum()
    kk["CPA"] = kk.spend / kk.installs.replace(0, np.nan)
    med = kk.spend.sum() / kk.installs.sum()
    waste = kk[(kk.installs == 0) & (kk.spend > 0)].spend.sum() + kk[kk.CPA > 2 * med].spend.sum()
    P(f"{mk}: keywords {len(kk)}, spend {kk.spend.sum():.0f}$, avg CPA {med:.3f}, spend on kw with 0 installs or CPA>2x avg: {waste:.0f}$ ({waste / kk.spend.sum() * 100:.1f}%)")
# ---------------- ledger
L = pd.read_csv(r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\knowledge-base\insights\loops\change--asa--all\ledger.csv")
P("ledger rows", len(L), L.status.value_counts().to_dict(), L.market.value_counts().to_dict())
lg = L.groupby(["market", "change_type", "status"]).agg(n=("unit_id", "count"), cpa_delta=("cpa_delta", "median"), conv=("conv_pd_delta", "median"), spend=("spend_pd_delta", "median"))
P("== ledger summary\n", lg.round(3).to_string())
P(L.date.min(), L.date.max())
# ---------------- ASC organic (API = organic-only per repo methodology)
A = os.path.join(R, "UA/ASO/App Store Connect")
def series(metric, src):
    parts = []
    for suf in ["2025-06_2026-08", "ongoing_2026-01-01_2026-09-05", "ongoing_2026-09-20_2026-11-21", "ongoing_2026-09-01_2026-11-29"]:
        f = os.path.join(A, metric, f"{metric}_iOS_{src}_api_{suf}.csv")
        if os.path.exists(f):
            d = pd.read_csv(f, parse_dates=["Date"]).set_index("Date"); d["_src"] = suf; parts.append(d)
    return parts
def build(metric, src):
    parts = series(metric, src); out = {}
    for mk in MK:
        cols = [d[mk].rename(d["_src"].iloc[0]) for d in parts if mk in d.columns]
        if cols:
            out[mk] = pd.concat(cols, axis=1).max(axis=1)   # file rỗng ghi 0 → lấy giá trị lớn nhất giữa các bản pull
    return pd.DataFrame(out)
SI, SPV, SN = build("Impression", "StoreSearch"), build("ProductPageView", "StoreSearch"), build("Install", "StoreSearch")
BI, BN, AR, WR = build("Impression", "Browse"), build("Install", "Browse"), build("Install", "AppReferrer"), build("Install", "WebReferrer")
# overlap reconcile: history vs ongoing_2026-01 for May-Aug 2026 VN
h = series("Install", "StoreSearch")
hh = {d["_src"].iloc[0]: d for d in h}
if "2025-06_2026-08" in hh and "ongoing_2026-01-01_2026-09-05" in hh:
    o1 = hh["2025-06_2026-08"].loc["2026-05-01":"2026-08-10", "VN"].sum(); o2 = hh["ongoing_2026-01-01_2026-09-05"].loc["2026-05-01":"2026-08-10", "VN"].sum()
    P("reconcile VN StoreSearch installs May–Aug10 2026: history", o1, "ongoing", o2, "diff %", (o2 / o1 - 1) * 100)
# zero-day mask: days where all metrics 0 are missing
valid = (SI.fillna(0) > 0)
def monthly(df):
    d = df.where(valid.reindex(df.index).fillna(False)) if df is not SI else df.where(df > 0)
    return d.resample("MS").mean(), d.resample("MS").count()
rows = []
for mk in ["VN", "TH", "ID", "JP", "TW", "KR"]:
    if mk not in SI: continue
    si = SI[mk].where(SI[mk] > 0); ok = si.notna()
    df = pd.DataFrame({"Search impr": si, "Search PPV": SPV.get(mk).where(ok), "Search inst": SN.get(mk).where(ok), "Browse impr": BI.get(mk).where(ok),
                       "Browse inst": BN.get(mk).where(ok) if mk in BN else np.nan, "Referrer inst": (AR.get(mk, 0) + WR.get(mk, 0)).where(ok)})
    mm = df.resample("MS").mean(); mm["ngày có data"] = df["Search impr"].resample("MS").count()
    mm["Search inst/impr"] = mm["Search inst"] / mm["Search impr"]; mm["PPV/impr"] = mm["Search PPV"] / mm["Search impr"]
    mm["Organic App Store inst"] = mm[["Search inst", "Browse inst", "Referrer inst"]].sum(axis=1)
    mm = mm.loc["2025-05-01":]
    P(f"== ASC organic monthly {mk} (API = organic-only)\n", mm.round(3).to_string())
    mm.assign(mk=mk).reset_index().to_csv(os.path.join(OUTD, f"04_asc_organic_monthly_{mk}.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
    rows.append(df.assign(mk=mk))
ASC = pd.concat(rows)
# ---------------- cannibalization test VN/TH: weekly ASA vs organic search installs
for mk in ["VN", "TH"]:
    d = ASC[ASC.mk == mk][["Search inst", "Search impr"]].join(a[a.market == mk].groupby("date")[["spend", "impressions", "installs", "tapInstalls"]].sum(), how="left")
    d = d.loc["2026-05-01":"2026-11-27"].dropna(subset=["Search inst"])
    w = d.resample("W-SUN").mean().dropna()
    dw = w.pct_change().dropna()
    P(f"{mk} weekly n={len(w)}: corr(ASA spend, organic search inst)={w.spend.corr(w['Search inst']):.2f}; corr of weekly % changes={dw.spend.corr(dw['Search inst']):.2f}; corr(ASA impr, organic impr)={w.impressions.corr(w['Search impr']):.2f}")
    # high vs low ASA spend weeks
    med = w.spend.median(); hi = w[w.spend > med]; lo = w[w.spend <= med]
    P(f"  {mk} high-spend weeks: ASA spend {hi.spend.mean():.1f}$ organic search inst {hi['Search inst'].mean():.0f} | low-spend: {lo.spend.mean():.1f}$ organic {lo['Search inst'].mean():.0f}")
    w.to_csv(os.path.join(OUTD, f"05_weekly_asa_vs_organic_{mk}.csv"), encoding="utf-8-sig", float_format="%.3f")
# ---------------- PBI context monthly (NU, User Ads, revenue per NU)
for mk, pl in [("VN", "iOS"), ("TH", "iOS"), ("VN", "Adr")]:
    b = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(R, f"Business Metrics/202*/HA_busMetrics_{mk}_{pl}_Q*_202*.csv"))]); b["Date"] = pd.to_datetime(b.Date)
    b = b.drop_duplicates("Date").set_index("Date").sort_index().loc["2025-05-01":"2026-11-29"]
    m = b[["Re", "New User Tổng", "User Ads", "ME tổng", "Số đơn"]].resample("MS").mean()
    m["NU không qua Ads"] = m["New User Tổng"] - m["User Ads"]; m["Re/NU (VND)"] = m.Re / m["New User Tổng"]
    P(f"== PBI monthly {mk} {pl}\n", m.round(1).to_string())
    m.reset_index().to_csv(os.path.join(OUTD, f"06_pbi_monthly_{mk}_{pl}.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
# ASA CPA new (VND) vs Re/NU monthly VN, TH
for mk in ["VN", "TH"]:
    x = am.loc[mk][["CPA new $", "new DL/ngày", "spend $/ngày"]].copy(); x.index = x.index.to_timestamp()
    x["CPA new VND"] = x["CPA new $"] * fxm.reindex(x.index).ffill()
    b = pd.read_csv(os.path.join(OUTD, f"06_pbi_monthly_{mk}_iOS.csv"), parse_dates=["Date"]).set_index("Date")
    x = x.join(b[["Re/NU (VND)", "User Ads", "New User Tổng"]])
    x["ASA new DL / User Ads %"] = x["new DL/ngày"] / x["User Ads"] * 100
    x["CPA new / (Re/NU)"] = x["CPA new VND"] / x["Re/NU (VND)"]
    P(f"== ASA value proxy {mk}\n", x.loc["2025-05-01":].round(2).to_string())
    x.reset_index().to_csv(os.path.join(OUTD, f"07_asa_value_proxy_{mk}.csv"), index=False, encoding="utf-8-sig", float_format="%.3f")
# ---------------- Play VN monthly
c = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(R, "UA/ASO/Play Console/GCS/PlayGCS_StorePerf_byCountry_Daily_*.csv"))]); c["Date"] = pd.to_datetime(c.Date)
vn = c[c["Country / region"] == "VN"].drop_duplicates("Date").set_index("Date")
pm = vn[["Store listing acquisitions", "Store listing visitors"]].resample("MS").mean(); pm["CVR"] = pm.iloc[:, 0] / pm.iloc[:, 1]
P("== Play VN monthly (avg/day)\n", pm.loc["2025-05-01":].round(3).to_string())
t = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(R, "UA/ASO/Play Console/GCS/PlayGCS_StorePerf_byTrafficSource_Daily_*.csv"))]); t["Date"] = pd.to_datetime(t.Date)
t = t.drop_duplicates()
ts = t.groupby([pd.Grouper(key="Date", freq="MS"), "Traffic source"])[["Store listing acquisitions", "Store listing visitors"]].sum()
days = t.groupby(pd.Grouper(key="Date", freq="MS")).Date.nunique()
acq = ts["Store listing acquisitions"].unstack().div(days, axis=0); cvr = (ts["Store listing acquisitions"] / ts["Store listing visitors"]).unstack()
P("== Play source acq/day (global)\n", acq.loc["2025-05-01":].round(0).to_string()); P("== Play source CVR\n", cvr.loc["2025-05-01":].round(3).to_string())
pm.reset_index().to_csv(os.path.join(OUTD, "08_play_vn_monthly.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
acq.reset_index().to_csv(os.path.join(OUTD, "08b_play_source_acq_daily_avg.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
# ---------------- ratings monthly
rv = pd.read_csv(os.path.join(R, "Reviews/asc_reviews_HA_2025-09-01_2026-11-22.csv")); rv["ngay"] = pd.to_datetime(rv.ngay, utc=True).dt.tz_convert(None)
for terr in ["VNM", "THA"]:
    v = rv[rv.territory == terr].set_index("ngay").resample("MS").rating.agg(["count", "mean"]).loc["2026-05-01":]
    P(f"== iOS reviews {terr}\n", v.round(2).to_string())
# events
ev = json.load(open(os.path.join(R, "UA/ASO/App Store Connect/Metadata/HA_ios_events_cpp_2026-11-30.json"), encoding="utf-8"))
P("events", ev["events"])
LOG.close()
