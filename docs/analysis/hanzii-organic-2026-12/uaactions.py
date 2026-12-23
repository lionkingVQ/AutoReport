import glob, os, re, pandas as pd
R = "C:/Claude - Hanzii/eUp-Marketing-Agents-main"
C = R + "/products/HA/Raw Data/UA/Paid Ads/Cleaned"
A = R + "/products/HA/Raw Data/UA/ASO"
OUT = R + "/docs/analysis/hanzii-organic-2026-12"
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40)
WK = pd.date_range("2026-09-29", "2026-12-01", freq="7D")
def lab(d): return f"{d:%d/%m}"
def wk(s):  # s: daily series indexed by date -> weekly avg/day (only full-coverage weeks)
    o = {}
    for w in WK:
        x = s[(s.index >= w) & (s.index <= w + pd.Timedelta(days=6))]
        o[lab(w)] = round(x.sum() / 7, 1) if len(x) else 0.0
    return o
rows = []
def add(mk, ch, metric, s):
    r = wk(s); r.update(mk=mk, ch=ch, metric=metric); rows.append(r)
# ASA
a = pd.concat([pd.read_csv(sorted(glob.glob(C + "/asa_campaign_daily_usd_HA_2025-01-01_2026-12-0*.csv"))[-1], parse_dates=["date"])])
a = a[a.date >= "2026-09-29"]
for mk in ["VN", "TH", "ID", "KR"]:
    x = a[a.market == mk].groupby("date")[["spend", "installs", "totalNewDownloads"]].sum()
    add(mk, "ASA", "chi ($)", x.spend); add(mk, "ASA", "lượt cài", x.installs)
# Meta: Oct from fb spine, Nov+ from fresh file
f1 = pd.read_csv(C + "/paid_ads_HA_fb_cleaned.csv", parse_dates=["date"]); f1 = f1[(f1.date >= "2026-09-29") & (f1.date < "2026-11-01")]
f2 = pd.read_csv(C + "/meta_HA_adlevel_2026-11-01_2026-12-08.csv", parse_dates=["date"]); f2 = f2[f2.date >= "2026-11-01"]
m = pd.concat([f1[["date", "market", "platform", "spend", "conversion"]], f2[["date", "market", "platform", "spend", "conversion"]]])
t = pd.read_csv(C + "/paid_ads_HA_tiktok_cleaned.csv", parse_dates=["date"]); t = t[t.date >= "2026-09-29"]
g = pd.read_csv(C + "/paid_ads_HA_gg_cleaned.csv", parse_dates=["date"]); g = g[g.date >= "2026-09-29"]
for nm, d in [("Meta", m), ("TikTok", t), ("Google", g)]:
    for (mk, pl), x in d[d.market.isin(["VN", "TH", "ID", "KR"])].groupby(["market", "platform"]):
        x = x.groupby("date")[["spend", "conversion"]].sum()
        if x.spend.sum() <= 0: continue
        add(mk, f"{nm} {pl}", "chi (nghìn đ)", x.spend / 1000); add(mk, f"{nm} {pl}", "lượt cài", x.conversion)
# PBI
bb = []
for f in glob.glob(R + "/products/HA/Raw Data/Business Metrics/2026/HA_busMetrics_*_Q*_2026.csv"):
    mm = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS)_Q", os.path.basename(f))
    if not mm: continue
    x = pd.read_csv(f); x["mk"], x["pl"] = mm.group(1), mm.group(2); bb.append(x)
B = pd.concat(bb); B["Date"] = pd.to_datetime(B.Date); B = B.sort_values("Date").drop_duplicates(["Date", "mk", "pl"], keep="last").dropna(subset=["New User Tổng"])
B["User Ads"] = B["User Ads"].fillna(0)
for mk in ["VN", "TH", "ID", "KR"]:
    for pl in ["iOS", "Adr"]:
        x = B[(B.mk == mk) & (B.pl == pl) & (B.Date >= "2026-09-29")].set_index("Date")
        for c in ["New User Tổng", "User Ads", "ME tổng"]:
            s = x[c]
            o = {}
            for w in WK:
                y = s[(s.index >= w) & (s.index <= w + pd.Timedelta(days=6))]
                o[lab(w)] = round(y.mean(), 1) if len(y) else None
            o.update(mk=mk, ch=f"Power BI {pl}", metric=c); rows.append(o)
# ASC organic search installs
fs = sorted(f for f in glob.glob(f"{A}/App Store Connect/Install/Install_iOS_StoreSearch_api_*.csv") if any(k in f for k in ["2026-09-01_2026-11-29", "2026-11-01_latest"]))
si = pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs]).drop_duplicates("Date", keep="last").set_index("Date").sort_index()
for mk in ["VN", "TH", "ID", "KR"]:
    if mk in si:
        o = {}
        for w in WK:
            y = si[mk][(si.index >= w) & (si.index <= w + pd.Timedelta(days=6))].dropna()
            o[lab(w)] = round(y.mean(), 1) if len(y) else None
        o.update(mk=mk, ch="App Store tự nhiên", metric="cài từ tìm kiếm"); rows.append(o)
T = pd.DataFrame(rows).set_index(["mk", "ch", "metric"])[[lab(w) for w in WK]]
T.to_csv(OUT + "/10_ua_weekly_channels.csv", encoding="utf-8-sig")
print(T.to_string())
print("ASA campaigns since 29/09")
print(a[a.market.isin(["VN", "TH", "ID", "KR"])].groupby(["market", "campaignName"]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum"), inst=("installs", "sum"), new=("totalNewDownloads", "sum")).assign(cpa_new=lambda x: (x.sp / x.new).round(3)).round(0).to_string())
print("META campaigns since 29/09")
mc = pd.concat([f1.assign(campaign_name=f1.get("campaign_name", f1.get("campaign"))), f2])
print(mc[mc.market.isin(["VN", "TH", "ID", "KR"])].groupby(["market", "platform", "campaign_name"]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum"), cv=("conversion", "sum")).assign(cpi=lambda x: (x.sp / x.cv).round(0)).to_string())
print("TIKTOK campaigns since 29/09")
cn = "campaign_name" if "campaign_name" in t else "campaign"
print(t[t.spend > 0].groupby(["market", "platform", cn]).agg(d0=("date", "min"), d1=("date", "max"), sp=("spend", "sum"), cv=("conversion", "sum")).assign(cpi=lambda x: (x.sp / x.cv).round(0)).to_string())
