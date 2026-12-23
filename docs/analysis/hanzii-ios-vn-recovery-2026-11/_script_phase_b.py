import os, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-ios-vn-recovery-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phaseb.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 400)

def per(dt):
    dt = pd.Timestamp(dt)
    if pd.Timestamp("2026-10-28") <= dt <= pd.Timestamp("2026-11-03"): return "b) Baseline 28/10–03/11"
    if dt <= pd.Timestamp("2026-10-31"): return "a) T10 (01–27/10)"
    if dt <= pd.Timestamp("2026-11-05"): return "c) 04–05/11"
    if dt <= pd.Timestamp("2026-11-12"): return "d) 06–12/11"
    if dt <= pd.Timestamp("2026-11-18"): return "e) 13–18/11"
    return "f) 19–21/11"

# ================= GOOGLE ADS
def num(s):
    s = s.astype(str).str.strip().replace({"--": np.nan, "nan": np.nan})
    return pd.to_numeric(s.str.replace(".", "", regex=False).str.replace(",", ".", regex=False), errors="coerce")
a = pd.read_csv(os.path.join(R, "UA/Paid Ads/Google Ads/gads_HA_campaign_convaction_daily_2026-10-01_2026-11-21.csv"), skiprows=2, dtype=str)
a.columns = ["date", "ad_id", "campaign", "ctype", "csub", "cur", "cost", "impr", "ctr", "interactions", "conv", "allconv"]
a = a[a.date.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)].copy()
for c in ["cost", "impr", "interactions", "conv", "allconv"]: a[c] = num(a[c])
a["ctr"] = num(a["ctr"]) / 100
a["date"] = pd.to_datetime(a.date)
P("gads rows", len(a), a.date.min(), a.date.max(), a.cur.unique(), a.campaign.unique())
P("cost sample raw check: total cost", a.cost.sum())
a["clicks_est"] = a.ctr * a.impr
cd = a.groupby(["campaign", "date"])[["cost", "impr", "clicks_est", "interactions", "conv", "allconv"]].sum().reset_index()
# reconcile Oct vs existing cleaned file
p = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_gg_cleaned.csv")); p["date"] = pd.to_datetime(p.date)
oct_old = p[(p.date >= "2026-10-01") & (p.date <= "2026-10-31")].groupby("campaign_name")[["spend", "conversion", "impression"]].sum()
oct_new = cd[(cd.date <= "2026-10-31")].groupby("campaign")[["cost", "conv", "allconv", "impr"]].sum()
P("== reconcile Oct (old cleaned vs new export)\n", oct_old.join(oct_new, how="outer").to_string())
cd["P"] = cd.date.apply(per)
g = cd.groupby(["campaign", "P"]).agg(days=("date", "nunique"), cost=("cost", "sum"), impr=("impr", "sum"), clicks=("clicks_est", "sum"), conv=("conv", "sum"), allconv=("allconv", "sum")).reset_index()
g["cost/ngày"] = g.cost / g.days; g["conv/ngày"] = g.conv / g.days; g["CPI (cost/conv)"] = g.cost / g.conv; g["CTR"] = g.clicks / g.impr
g["allconv/conv"] = g.allconv / g.conv
P("== gads by campaign period\n", g.round(2).to_string())
g.to_csv(os.path.join(OUTD, "10_google_ads_by_campaign_period.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
ios = cd[cd.campaign.str.contains("ios", case=False)].set_index("date").sort_index()
P("== VN iOS UAC daily\n", ios[["cost", "impr", "clicks_est", "conv", "allconv"]].round(1).to_string())
ios[["cost", "impr", "clicks_est", "conv", "allconv"]].to_csv(os.path.join(OUTD, "10b_google_ads_vn_ios_daily.csv"), encoding="utf-8-sig", float_format="%.2f")
geo = pd.read_csv(os.path.join(R, "UA/Paid Ads/Google Ads/gads_HA_campaign_geo_daily_2026-10-01_2026-11-21.csv"), skiprows=2, dtype=str)
geo.columns = ["date", "campaign", "country", "cur", "cost", "impr", "ctr", "conv", "allconv"]
geo = geo[geo.date.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)].copy()
for c in ["cost", "impr", "conv", "allconv"]: geo[c] = num(geo[c])
P("geo countries", geo.country.unique(), "geo cost total", geo.cost.sum(), "ad-level cost total", a.cost.sum())
# BI gap check: BI ME Ads Install vs channels incl. new google
bm = pd.read_csv(os.path.join(R, "Business Metrics/2026/HA_busMetrics_VN_iOS_Q4_2026.csv")); bm["Date"] = pd.to_datetime(bm.Date); bm = bm.set_index("Date")
pa = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_all_cleaned.csv")); pa["date"] = pd.to_datetime(pa.date)
nonG = pa[(pa.market == "VN") & (pa.platform == "iOS") & (pa.channel != "google ads") & (pa.type == "install")].groupby("date").spend.sum()
for x, y in [("2026-10-01", "2026-10-31"), ("2026-11-05", "2026-11-16"), ("2026-11-05", "2026-11-18")]:
    bi = bm.loc[x:y, "ME Ads Install"].sum(); ch = nonG.loc[x:y].sum() + ios.loc[x:y, "cost"].sum()
    P(f"BI vs channels {x}..{y}: BI {bi:,.0f} | channels(incl new GG iOS) {ch:,.0f} | diff {(ch/bi-1)*100:.1f}% | GG iOS {ios.loc[x:y,'cost'].sum():,.0f}")

# ================= GA4 funnel
f = pd.read_csv(os.path.join(R, "GA4/ga4_HA_premium_funnel_daily_2026-10-01_2026-11-21.csv"), comment="#", index_col=False)
f["Date"] = pd.to_datetime(f.Date.astype(str).str[:8], format="%Y%m%d", errors="coerce"); f = f[f.Date.notna()]
f["P"] = f.Date.apply(per)
def vgroup(v):
    try:
        parts = [int(t) for t in str(v).split(".")[:3]]
    except Exception:
        return "khác"
    return str(v)
def funnel(df, by):
    t = df.pivot_table(index=by, columns="Event name", values="Total users", aggfunc="sum").fillna(0)
    e = df.pivot_table(index=by, columns="Event name", values="Event count", aggfunc="sum").fillna(0)
    out = pd.DataFrame(index=t.index)
    out["u_click"] = t.get("premium_package_click", 0); out["u_purchase"] = t.get("purchase_completed", 0); out["u_failed"] = t.get("purchase_failed", 0)
    out["u_loading"] = t.get("premium_loading_price", 0)
    out["ev_purchase"] = e.get("purchase_completed", 0); out["ev_failed"] = e.get("purchase_failed", 0)
    out["purchase/click (user-day)"] = out.u_purchase / out.u_click
    out["failed users/(failed+purchase)"] = out.u_failed / (out.u_failed + out.u_purchase)
    out["fail events/(fail+purchase events)"] = out.ev_failed / (out.ev_failed + out.ev_purchase)
    return out
res = {}
for (c, pl) in [("Vietnam", "iOS"), ("Vietnam", "Android"), ("Thailand", "iOS"), ("Indonesia", "iOS")]:
    x = f[(f.Country == c) & (f.Platform == pl)]
    days = x.groupby("P").Date.nunique()
    fu = funnel(x, "P"); fu["days"] = days
    for col in ["u_click", "u_purchase", "u_failed"]: fu[col + "/ngày"] = fu[col] / fu.days
    res[(c, pl)] = fu
    P(f"== GA4 funnel {c} {pl}\n", fu.round(3).to_string())
pd.concat(res).to_csv(os.path.join(OUTD, "11_ga4_funnel_by_period.csv"), encoding="utf-8-sig", float_format="%.4f")
vi = f[(f.Country == "Vietnam") & (f.Platform == "iOS")]
vv = funnel(vi, ["P", "App version"]).reset_index()
vv = vv[vv.u_click >= 100]
P("== iOS VN by version × period (u_click>=100)\n", vv.round(3).to_string())
vv.to_csv(os.path.join(OUTD, "11b_ga4_funnel_vn_ios_by_version.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
# version share among clickers by day
vd = vi[vi["Event name"] == "premium_package_click"].pivot_table(index="Date", columns="App version", values="Total users", aggfunc="sum").fillna(0)
top = vd.sum().sort_values(ascending=False).index[:8]
share = vd[top].div(vd.sum(axis=1), axis=0)
P("== version share among click users (iOS VN), weekly\n", share.resample("W-SUN").mean().round(3).to_string())
dd = funnel(vi, "Date"); P("== iOS VN funnel daily\n", dd.round(3).to_string())
dd.to_csv(os.path.join(OUTD, "11c_ga4_funnel_vn_ios_daily.csv"), encoding="utf-8-sig", float_format="%.4f")
# first release date per version
first = vi.groupby("App version").Date.min().sort_values()
P("first seen per version (iOS VN funnel):\n", first.tail(12))
# GA4 purchase vs BI App Store orders
pk = pd.read_csv(os.path.join(R, "Business Metrics/Sales Package Structure/2026/HA_salesPkgMix_daily_2026.csv")); pk["Date"] = pd.to_datetime(pk.Date)
asn = pk[(pk.Market == "VN") & (pk.Platform == "iOS") & pk.SKU.str.startswith("net.hanzii")].groupby("Date")["Order number"].sum()
cmp_ = pd.DataFrame({"ga4_purchase_users": dd.u_purchase, "ga4_purchase_events": dd.ev_purchase, "pbi_appstore_orders": asn}).loc["2026-10-01":"2026-11-18"]
P("== GA4 purchase vs PBI App Store orders by period\n", cmp_.groupby(cmp_.index.map(per)).sum().to_string())
P("corr daily:", cmp_.corr().round(2).to_string())

# ================= GA4 first user source (aggregate)
s = pd.read_csv(os.path.join(R, "GA4/ga4_HA_first_user_source_daily_2026-10-01_2026-11-21.csv"), comment="#", index_col=False)
s = s[s.Country.notna()]
s["New users"] = pd.to_numeric(s["New users"], errors="coerce")
si = s[(s.Country == "Vietnam") & (s.Platform == "iOS")]
si_g = si.groupby(["First user medium", "First user source"])["New users"].sum().sort_values(ascending=False)
P("== GA4 first-user source VN iOS (01/10–21/11 total)\n", si_g.head(20).to_string(), "\nTotal", si["New users"].sum())

# ================= Sensor Tower
def st(n, **kw): return pd.read_csv(os.path.join(R, "UA/ASO/SensorTower", n), encoding="utf-16", sep="\t", **kw)
c = st("st_HA_category_rank_VN_iOS_2026-10-01_2026-11-21.csv.csv", header=1)
c.columns = ["app_id", "app", "country", "date", "rank_iphone", "rank_ipad", "upd"]
c = c[c.date.notna()]; c["date"] = pd.to_datetime(c.date); c["rank_iphone"] = pd.to_numeric(c.rank_iphone, errors="coerce")
c["P"] = c.date.apply(per)
cr = c.pivot_table(index="P", columns="app", values="rank_iphone", aggfunc="mean")
P("== Category rank (Top Free Education, iPhone, avg) by period\n", cr.round(1).to_string())
cw = c.pivot_table(index="date", columns="app", values="rank_iphone").resample("W-SUN").mean()
P("== Category rank weekly\n", cw.round(1).to_string())
cr.to_csv(os.path.join(OUTD, "12_st_category_rank_by_period.csv"), encoding="utf-8-sig", float_format="%.2f")
cw.to_csv(os.path.join(OUTD, "12b_st_category_rank_weekly.csv"), encoding="utf-8-sig", float_format="%.2f")
d = st("st_downloads_VN_iOS_2026-10-01_2026-11-21.csv.csv"); d["Date"] = pd.to_datetime(d.Date)
dl = d.groupby(["Date", "App Name"]).Downloads.sum().unstack()
dw = dl.resample("W-SUN").mean()
P("== ST est downloads/day weekly (iPhone+iPad)\n", dw.round(0).to_string())
dp = dl.groupby(dl.index.map(per)).mean()
base = dp.loc["b) Baseline 28/10–03/11"]
P("== ST downloads by period + index vs baseline\n", dp.round(0).to_string(), "\n", (dp / base * 100).round(1).to_string())
dp.to_csv(os.path.join(OUTD, "12c_st_downloads_by_period.csv"), encoding="utf-8-sig", float_format="%.2f")
# ST vs ASC/BI for Hanzii
asc_i = pd.read_csv(os.path.join(R, "UA/ASO/App Store Connect/Install/Install_iOS_StoreSearch_api_ongoing_2026-09-20_2026-11-21.csv"), parse_dates=["Date"]).set_index("Date")["VN"]
hz = dl[[c_ for c_ in dl.columns if c_.startswith("Hanzii")][0]]
cmpd = pd.DataFrame({"ST_hanzii": hz, "BI_NU": bm["New User Tổng"], "ASC_search_inst": asc_i}).loc["2026-10-16":"2026-11-18"]
P("corr ST vs BI NU / ASC:\n", cmpd.corr().round(2).to_string(), "\nmeans", cmpd.mean().round(0).to_dict())
k = st("st_HA_keyword_rank_VN_iOS_2026-10-01_2026-11-21.csv.csv")
P("paid state counts top-30 by KW downloads:\n", k.sort_values("KW Downloads (Absolute)", ascending=False).head(30)[["Keyword", "Rank (for App)", "KW Downloads (Absolute)", "KW Downloads (PoP % Growth)", "Paid Search State"]].to_string())
w = k["KW Downloads (Absolute)"]; gpop = k["KW Downloads (PoP % Growth)"]
prev = w / (1 + gpop)
m = gpop.notna() & np.isfinite(prev)
P("weighted KW downloads PoP:", (w[m].sum() / prev[m].sum() - 1) * 100, "sum now", w[m].sum(), "prev", prev[m].sum())
k.to_csv(os.path.join(OUTD, "12d_st_keyword_snapshot.csv"), index=False, encoding="utf-8-sig")

# ================= Power BI new days (preliminary)
for m_, p_ in [("VN", "iOS"), ("VN", "Adr"), ("TH", "iOS")]:
    b = pd.read_csv(os.path.join(R, f"Business Metrics/2026/HA_busMetrics_{m_}_{p_}_Q4_2026.csv")); b["Date"] = pd.to_datetime(b.Date); b = b.set_index("Date")
    bb = b.loc["2026-10-07":"2026-11-03"]; bd = bb.groupby(bb.index.dayofweek)[["Re", "Số đơn"]].mean()
    x = b.loc["2026-11-13":, ["Re", "IAP", "Mobile", "Số đơn", "New User Tổng"]].copy()
    x["Re vs DOW %"] = x.Re / x.index.dayofweek.map(bd.Re).values * 100
    x["Đơn vs DOW %"] = x["Số đơn"] / x.index.dayofweek.map(bd["Số đơn"]).values * 100
    P(f"== PBI latest {m_} {p_}\n", x.round(0).to_string())
LOG.close()
