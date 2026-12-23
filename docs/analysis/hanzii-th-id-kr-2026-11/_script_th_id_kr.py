import os, glob, re, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-th-id-kr-2026-11"
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mkts.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
END = pd.Timestamp("2026-11-21"); MK = ["TH", "ID", "KR"]
def bm(m, p):
    fr = [pd.read_csv(f) for f in glob.glob(os.path.join(R, "Business Metrics", "20*", f"HA_busMetrics_{m}_{p}_Q*_20*.csv"))]
    d = pd.concat(fr); d["Date"] = pd.to_datetime(d.Date); d = d[d.Date <= END].drop_duplicates("Date").set_index("Date").sort_index()
    for c in ["IAP", "Admob", "Mobile", "Web"]: d[c] = d[c].fillna(0) if c in d else 0
    return d
D = {(m, p): bm(m, p) for m in MK for p in ["iOS", "Adr"]}
# 1 monthly
rows = []
for (m, p), d in D.items():
    g = d.resample("MS").agg({"Re": "sum", "IAP": "sum", "Admob": "sum", "Số đơn": "sum", "New User Tổng": "sum", "User Ads": "sum", "ME tổng": "sum"})
    g["days"] = d.Re.resample("MS").count()
    for c in ["Re", "IAP", "Admob", "Số đơn", "New User Tổng", "User Ads", "ME tổng"]: g[c + "/ngày"] = g[c] / g.days
    g["Me/Re"] = g["ME tổng"] / g.Re; g["mkt"] = m; g["plat"] = p
    rows.append(g.reset_index())
mon = pd.concat(rows)
mon.to_csv(os.path.join(OUTD, "01_monthly_th_id_kr.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
for (m, p) in D:
    x = mon[(mon.mkt == m) & (mon.plat == p)].set_index("Date")
    P(f"== monthly {m} {p}\n", x[["days", "Re/ngày", "IAP/ngày", "Admob/ngày", "Số đơn/ngày", "New User Tổng/ngày", "User Ads/ngày", "ME tổng/ngày", "Me/Re"]].round(2).to_string())
# 2 windows MoM / YoY
def w(d, y, mo, a=1, b=21):
    x = d.loc[pd.Timestamp(y, mo, a):pd.Timestamp(y, mo, b)]
    return dict(Re=x.Re.sum(), IAP=x.IAP.sum(), Admob=x.Admob.sum(), O=x["Số đơn"].sum(), NU=x["New User Tổng"].sum(), UA=x["User Ads"].sum(), ME=x["ME tổng"].sum(), n=len(x))
tab = []
for (m, p), d in D.items():
    c = {(y, mo): w(d, y, mo) for y in [2025, 2026] for mo in [9, 10, 11]}
    def pc(a, b): return (a / b - 1) * 100 if b else np.nan
    tab.append({"mkt": m, "plat": p, "Re T11 tr": c[(2026, 11)]["Re"] / 1e6, "Re T10 tr": c[(2026, 10)]["Re"] / 1e6,
                "Re T11/T10 %": pc(c[(2026, 11)]["Re"], c[(2026, 10)]["Re"]), "Re T11/T10 2025 %": pc(c[(2025, 11)]["Re"], c[(2025, 10)]["Re"]),
                "Re YoY T9 %": pc(c[(2026, 9)]["Re"], c[(2025, 9)]["Re"]), "Re YoY T10 %": pc(c[(2026, 10)]["Re"], c[(2025, 10)]["Re"]), "Re YoY T11 %": pc(c[(2026, 11)]["Re"], c[(2025, 11)]["Re"]),
                "IAP T11/T10 %": pc(c[(2026, 11)]["IAP"], c[(2026, 10)]["IAP"]), "Admob T11/T10 %": pc(c[(2026, 11)]["Admob"], c[(2026, 10)]["Admob"]),
                "Đơn T11/T10 %": pc(c[(2026, 11)]["O"], c[(2026, 10)]["O"]), "NU T11/T10 %": pc(c[(2026, 11)]["NU"], c[(2026, 10)]["NU"]),
                "NU T11/T10 2025 %": pc(c[(2025, 11)]["NU"], c[(2025, 10)]["NU"]), "User Ads T11/T10 %": pc(c[(2026, 11)]["UA"], c[(2026, 10)]["UA"]),
                "ME T11/T10 %": pc(c[(2026, 11)]["ME"], c[(2026, 10)]["ME"]), "Me/Re T10": c[(2026, 10)]["ME"] / c[(2026, 10)]["Re"], "Me/Re T11": c[(2026, 11)]["ME"] / c[(2026, 11)]["Re"],
                "NU YoY T11 %": pc(c[(2026, 11)]["NU"], c[(2025, 11)]["NU"]), "CR T10": c[(2026, 10)]["O"] / max(c[(2026, 10)]["NU"], 1), })
tb = pd.DataFrame(tab); P("== window summary\n", tb.round(1).to_string())
tb.to_csv(os.path.join(OUTD, "02_window_summary.csv"), index=False, encoding="utf-8-sig", float_format="%.3f")
# weekly Nov detail
for (m, p), d in D.items():
    x = d.loc["2026-10-01":, ["Re", "IAP", "Admob", "Số đơn", "New User Tổng", "User Ads", "ME tổng"]].resample("W-SUN").mean()
    P(f"== weekly {m} {p}\n", (x.assign(Re=x.Re / 1e6, IAP=x.IAP / 1e6, Admob=x.Admob / 1e6, **{"ME tổng": x["ME tổng"] / 1e6})).round(2).to_string())
# 3 pkg mix
k = pd.read_csv(os.path.join(R, "Business Metrics/Sales Package Structure/2026/HA_salesPkgMix_daily_2026.csv")); k["Date"] = pd.to_datetime(k.Date)
k = k[(k.Date >= "2026-09-01") & (k.Date <= END)]
k["per"] = np.select([k.Date <= "2026-09-30", (k.Date >= "2026-10-01") & (k.Date <= "2026-10-21"), (k.Date >= "2026-11-01") & (k.Date <= "2026-11-21")], ["T9", "T10 01–21", "T11 01–21"], "other")
pk = []
for m in MK:
    for p in ["iOS", "Android"]:
        x = k[(k.Market == m) & (k.Platform == p)]
        for per in ["T10 01–21", "T11 01–21"]:
            y = x[x.per == per]
            if not len(y): continue
            rev = y["IAP Revenue"].sum(); n = y["Order number"].sum()
            row = {"mkt": m, "plat": p, "kỳ": per, "rev tr": rev / 1e6, "đơn": n, "renew share": y["Renew Rev"].sum() / rev if rev else np.nan, "rev/đơn k": rev / n / 1e3 if n else np.nan,
                   "free trial": y["Freetrial"].sum(), "refund": y["Refund Rev"].sum() / 1e6}
            for dur in ["Lifetime", "1Y", "3M", "1M", "1Y_AI", "1M_AI", "3M_AI"]:
                row[f"{dur} share"] = y[y.SubDuration == dur]["IAP Revenue"].sum() / rev if rev else np.nan
            row["premium_60 đơn"] = y[y.SKU.str.contains("premium_60")]["Order number"].sum()
            pk.append(row)
pkt = pd.DataFrame(pk); P("== pkg mix\n", pkt.round(3).to_string())
pkt.to_csv(os.path.join(OUTD, "03_pkgmix.csv"), index=False, encoding="utf-8-sig", float_format="%.3f")
# 4 UA channels (cleaned + new google export)
pa = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_all_cleaned.csv")); pa["date"] = pd.to_datetime(pa.date)
pa = pa[(pa.market.isin(MK)) & (pa.type == "install") & (pa.channel != "google ads")]
def num(s):
    s = s.astype(str).str.strip().replace({"--": np.nan, "nan": np.nan})
    return pd.to_numeric(s.str.replace(".", "", regex=False).str.replace(",", ".", regex=False), errors="coerce")
g = pd.read_csv(os.path.join(R, "UA/Paid Ads/Google Ads/gads_HA_campaign_convaction_daily_2026-10-01_2026-11-21.csv"), skiprows=2, dtype=str)
g.columns = ["date", "ad_id", "campaign", "ctype", "csub", "cur", "cost", "impr", "ctr", "inter", "conv", "allconv"]
g = g[g.date.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)].copy()
for c in ["cost", "impr", "conv"]: g[c] = num(g[c])
g["date"] = pd.to_datetime(g.date); g["market"] = g.campaign.str[:2]; g["platform"] = np.where(g.campaign.str.contains("ios", case=False), "iOS", "Android")
gg = g.groupby(["date", "market", "platform"]).agg(spend=("cost", "sum"), conversion=("conv", "sum"), impression=("impr", "sum")).reset_index(); gg["channel"] = "google ads"
allp = pd.concat([pa[["date", "market", "platform", "channel", "spend", "conversion", "impression"]], gg[gg.market.isin(MK)]])
allp["per"] = np.select([(allp.date >= "2026-10-01") & (allp.date <= "2026-10-21"), (allp.date >= "2026-11-01") & (allp.date <= "2026-11-21")], ["T10 01–21", "T11 01–21"], "x")
u = allp[allp.per != "x"].groupby(["market", "platform", "channel", "per"]).agg(days=("date", "nunique"), spend=("spend", "sum"), inst=("conversion", "sum"), last=("date", "max")).reset_index()
u["spend/ngày k"] = u.spend / u.days / 1e3; u["inst/ngày"] = u.inst / u.days; u["CPI"] = u.spend / u.inst
P("== UA channels\n", u.round(1).to_string())
u.to_csv(os.path.join(OUTD, "04_ua_channels.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
# daily last activity per channel in Nov
P("== last spend date per channel (Nov)\n", allp[allp.spend > 0].groupby(["market", "platform", "channel"]).date.max().to_string())
# 5 ASA by market (USD)
a = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-22.csv"), parse_dates=["date"])
a = a[a.market.isin(MK)]
a["per"] = np.select([(a.date >= "2025-10-01") & (a.date <= "2025-10-21"), (a.date >= "2025-11-01") & (a.date <= "2025-11-21"), (a.date >= "2026-10-01") & (a.date <= "2026-10-21"), (a.date >= "2026-11-01") & (a.date <= "2026-11-21")], ["T10/2025", "T11/2025", "T10/2026", "T11/2026"], "x")
aa = a[a.per != "x"].groupby(["market", "per"])[["impressions", "taps", "installs", "spend", "tapInstalls", "tapRedownloads", "totalNewDownloads"]].sum()
aa["TTR"] = aa.taps / aa.impressions; aa["CPT"] = aa.spend / aa.taps; aa["CPA"] = aa.spend / aa.installs; aa["redl"] = aa.tapRedownloads / aa.tapInstalls; aa["CPA new"] = aa.spend / aa.totalNewDownloads
aa["spend/ngày"] = aa.spend / 21
P("== ASA by market\n", aa.round(3).to_string())
aa.to_csv(os.path.join(OUTD, "05_asa_by_market.csv"), encoding="utf-8-sig", float_format="%.3f")
camp = a[a.per.isin(["T10/2026", "T11/2026"])].groupby(["market", "campaignName", "loai_campaign", "per"]).agg(spend=("spend", "sum"), inst=("installs", "sum"), last=("date", "max")).reset_index()
P("== ASA campaigns\n", camp.round(1).to_string())
# 6 ASC TH/ID/KR
A = os.path.join(R, "UA/ASO/App Store Connect")
def asc(metric, src, suf, m):
    f = os.path.join(A, metric, f"{metric}_iOS_{src}_api_{suf}.csv")
    d = pd.read_csv(f, parse_dates=["Date"]).set_index("Date"); return d[m] if m in d else None
for m in MK:
    si = asc("Impression", "StoreSearch", "ongoing_2026-09-20_2026-11-21", m); bi = asc("Impression", "Browse", "ongoing_2026-09-20_2026-11-21", m)
    sn = asc("Install", "StoreSearch", "ongoing_2026-09-20_2026-11-21", m); rn = asc("Install", "AppReferrer", "ongoing_2026-09-20_2026-11-21", m)
    av = a[a.market == m].groupby("date")[["impressions", "tapInstalls"]].sum()
    x = pd.DataFrame({"si": si, "bi": bi, "sinst": sn, "rinst": rn}).join(av, how="left").fillna(0)
    x["org_impr"] = x.si - x.impressions; x["org_inst"] = x.sinst - x.tapInstalls
    def mm(a_, b_): y = x.loc[a_:b_]; return y.mean()
    t = pd.DataFrame({"16–31/10": mm("2026-10-16", "2026-10-31"), "01–20/11": mm("2026-11-01", "2026-11-20")})
    t.loc["org conv"] = t.loc["org_inst"] / t.loc["org_impr"]
    P(f"== ASC {m}\n", t.round(3).to_string())
    h = asc("Impression", "StoreSearch", "ongoing_2026-01-01_2026-09-05", m)
    if h is not None:
        hi = pd.DataFrame({"si": h, "sinst": asc("Install", "StoreSearch", "ongoing_2026-01-01_2026-09-05", m)}).resample("MS").mean()
        P(f"ASC {m} 2026 Jan–Sep monthly search impr/inst\n", hi.round(0).to_string())
# Overhead booking/branding TH/ID
o = pd.read_csv(os.path.join(R, "Business Metrics/2026/HA_busMetrics_Overhead_2026.csv")); o["Date"] = pd.to_datetime(o.Date)
for m in ["TH", "ID"]:
    oo = o[o["Thị trường"] == m]
    P(m, "booking+branding T10 01–21:", oo[(oo.Date >= "2026-10-01") & (oo.Date <= "2026-10-21")][["ME Booking", "ME Branding"]].sum().sum() / 1e6, " T11:", oo[(oo.Date >= "2026-11-01") & (oo.Date <= "2026-11-21")][["ME Booking", "ME Branding"]].sum().sum() / 1e6)
LOG.close()
