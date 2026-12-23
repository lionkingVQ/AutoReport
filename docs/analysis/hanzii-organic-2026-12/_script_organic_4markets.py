import glob, os, re, pandas as pd
R = "C:/Claude - Hanzii/eUp-Marketing-Agents-main"
A = R + "/products/HA/Raw Data/UA/ASO"
OUT = R + "/docs/analysis/hanzii-organic-2026-12"
MK = ["VN", "TH", "ID", "KR"]
P = {"T10": ("2026-10-01", "2026-10-31"), "T11": ("2026-11-01", "2026-11-30"), "T12": ("2026-12-01", "2026-12-05"),
     "T11_25": ("2025-11-01", "2025-11-30"), "T12_25": ("2025-12-01", "2025-12-05")}
EX = pd.to_datetime(["2025-11-29"])
def per(s, P=P):
    o = {}
    for k, (a, b) in P.items():
        x = s[(s.index >= a) & (s.index <= b) & (~s.index.isin(EX))].dropna()
        o[k] = round(x.mean(), 1) if len(x) else None
    return o
pd.set_option("display.width", 250)
# ---------- PBI
rows = []
for f in glob.glob(R + "/products/HA/Raw Data/Business Metrics/202*/HA_busMetrics_*_Q*_202*.csv"):
    m = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q", os.path.basename(f))
    if not m: continue
    x = pd.read_csv(f); x["mk"], x["pl"] = m.group(1), m.group(2); rows.append(x)
B = pd.concat(rows); B["Date"] = pd.to_datetime(B.Date); B = B.drop_duplicates(["Date", "mk", "pl"]); B = B[(B.Date >= "2025-10-01") & (B.Date <= "2026-12-05")]
B["NewOrg"] = B["New User Tổng"] - B["User Ads"]
out = []
for mk in MK:
    for pl in ["iOS", "Adr", "ALL"]:
        x = B[(B.mk == mk) & ((B.pl == pl) if pl != "ALL" else B.pl.isin(["iOS", "Adr"]))].groupby("Date")[["New User Tổng", "User Ads", "NewOrg", "Returning User", "User Organic", "Re", "ME tổng"]].sum()
        for c in x:
            r = per(x[c]); r.update(mk=mk, pl=pl, metric=c); out.append(r)
pb = pd.DataFrame(out); pb.to_csv(OUT + "/06_pbi_4markets.csv", index=False, encoding="utf-8-sig")
print(pb[pb.metric.isin(["New User Tổng", "User Ads", "NewOrg", "Returning User"])].to_string())
# weekly NewOrg and User Ads iOS per market since Oct
for mk in MK:
    x = B[(B.mk == mk) & (B.pl == "iOS") & (B.Date >= "2026-10-01")].set_index("Date")[["New User Tổng", "User Ads", "NewOrg", "Returning User"]].resample("W-SUN").mean().round(0)
    print("WEEKLY iOS", mk); print(x.T.to_string())
    x = B[(B.mk == mk) & (B.pl == "Adr") & (B.Date >= "2026-10-01")].set_index("Date")[["New User Tổng", "User Ads", "NewOrg"]].resample("W-SUN").mean().round(0)
    print("WEEKLY Adr", mk); print(x.T.to_string())
# ---------- ASC
def asc(metric, src):
    fs = sorted(f for f in glob.glob(f"{A}/App Store Connect/{metric}/{metric}_iOS_{src}_api_*.csv") if any(k in f for k in ["2025-06_2026-08", "2026-09-01_2026-11-29", "2026-11-01_latest"]))
    return pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs]).drop_duplicates("Date", keep="last").set_index("Date").sort_index()
ar = []
for m in ["Impression", "ProductPageView", "Install"]:
    for s in ["StoreSearch", "Browse", "AppReferrer", "WebReferrer"]:
        try: d = asc(m, s)
        except Exception: continue
        for c in MK:
            if c not in d: continue
            r = per(d[c].where(d.index >= ("2025-06-01" if c in ["VN", "ID"] else "2026-09-01"))); r.update(mk=c, metric=m, src=s); ar.append(r)
at = pd.DataFrame(ar); at.to_csv(OUT + "/07_asc_4markets.csv", index=False, encoding="utf-8-sig")
print(at.to_string())
# ASC search installs weekly ID/KR/TH
si = asc("Install", "StoreSearch"); ss = asc("Impression", "StoreSearch")
w = pd.DataFrame({f"{c}_inst": si[c] for c in MK if c in si} | {f"{c}_imp": ss[c] for c in MK if c in ss})
print(w[w.index >= "2026-10-01"].resample("W-SUN").mean().round(0).T.to_string())
# ---------- Play by country
fs = [f for f in glob.glob(f"{A}/Play Console/GCS/PlayGCS_StorePerf_byCountry_Daily_*.csv") if any(y in f for y in ["2025-10", "2025-11", "2025-12", "2026-10", "2026-11", "2026-12"])]
c = pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs])
for k in ["Store listing acquisitions", "Store listing visitors"]:
    c[k] = pd.to_numeric(c[k].astype(str).str.replace(",", ""), errors="coerce")
g = c.groupby(["Date", "Country / region"])[["Store listing acquisitions", "Store listing visitors"]].sum().unstack()
P2 = dict(P); P2["T12"] = ("2026-12-01", "2026-12-02"); P2["T12_25"] = ("2025-12-01", "2025-12-02")
pr = []
for mk in MK:
    for k in ["Store listing acquisitions", "Store listing visitors"]:
        if mk in g[k]: r = per(g[k][mk], P2); r.update(mk=mk, metric=k); pr.append(r)
pt = pd.DataFrame(pr); pt.to_csv(OUT + "/08_play_4markets.csv", index=False, encoding="utf-8-sig"); print(pt.to_string())
# ---------- paid context: ASA spend/installs per market per week; Meta/TikTok by market
a = pd.read_csv(R + "/products/HA/Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2026-11-01_2026-12-08.csv", parse_dates=["date"])
old = sorted(glob.glob(R + "/products/HA/Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv"))
if old: a = pd.concat([pd.read_csv(old[-1], parse_dates=["date"]), a]).sort_values("date").drop_duplicates(["date", "campaignId"], keep="last")
a = a[a.market.isin(MK) & (a.date >= "2026-10-01")]
print("ASA weekly spend"); print(a.set_index("date").groupby("market").resample("W-SUN")[["spend", "installs"]].sum().round(0).unstack(0).to_string())
print(a.groupby(["market", "campaignName"]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum")).round(0).to_string())
m = pd.read_csv(R + "/products/HA/Raw Data/UA/Paid Ads/Cleaned/meta_HA_adlevel_2026-11-01_2026-12-08.csv", parse_dates=["date"])
print("META", m[m.market.isin(MK)].groupby(["market", "platform"]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum"), cv=("conversion", "sum")).to_string())
t = pd.read_csv(R + "/products/HA/Raw Data/UA/Paid Ads/Cleaned/paid_ads_HA_tiktok_cleaned.csv", parse_dates=["date"])
t = t[t.market.isin(MK) & (t.date >= "2026-10-01") & (t.spend > 0)]
print("TIKTOK", t.groupby(["market", "platform"]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum"), cv=("conversion", "sum")).to_string())
