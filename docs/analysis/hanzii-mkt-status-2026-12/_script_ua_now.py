import glob, os, re, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-mkt-status-2026-12"
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ua_now.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 400)
PER = {"T10": ("2026-10-01", "2026-10-31"), "T11": ("2026-11-01", "2026-11-30"), "T12 (1-5)": ("2026-12-01", "2026-12-05"),
       "T11/2025": ("2025-11-01", "2025-11-30"), "T12/2025 (1-5)": ("2025-12-01", "2025-12-05")}
def ndays(p): return (pd.Timestamp(PER[p][1]) - pd.Timestamp(PER[p][0])).days + 1
def ndB(p): return ndays(p) - (1 if p == "T11/2025" else 0)
# ---------- Power BI
rows = []
for f in glob.glob(os.path.join(R, "Business Metrics", "202*", "HA_busMetrics_*_Q*_202*.csv")):
    m = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q", os.path.basename(f))
    if not m: continue
    d = pd.read_csv(f); d["Date"] = pd.to_datetime(d.Date); d["mk"], d["pl"] = m.group(1), m.group(2); rows.append(d)
B = pd.concat(rows).drop_duplicates(["Date", "mk", "pl"])
B = B[(B.Date >= "2025-10-01") & (B.Date != "2025-11-29") & (B.Date <= "2026-12-05")]
P("PBI max date", B.Date.max())
COLS = ["Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "User tổng", "New User Tổng", "Returning User", "User Ads", "User Organic", "ME tổng", "ME Ads Install", "ME Ads Non-Install", "ME Booking", "ME Branding", "Thuế"]
for c in COLS: B[c] = pd.to_numeric(B[c], errors="coerce")
def per(df, keys):
    out = []
    for p, (a, b) in PER.items():
        x = df[(df.Date >= a) & (df.Date <= b)]
        g = x.groupby(keys)[COLS].sum() / ndB(p) if keys else (x[COLS].sum() / ndB(p)).to_frame().T
        g["kỳ"] = p; out.append(g.reset_index() if keys else g)
    o = pd.concat(out)
    o["CR %"] = o["Số đơn"] / o["New User Tổng"] * 100
    o["Re/NU"] = o.Re / o["New User Tổng"]; o["CPI Ads"] = o["ME Ads Install"] / o["User Ads"]; o["Me/Re %"] = o["ME tổng"] / o.Re * 100
    return o
tot = per(B, [])
P("== TOÀN HANZII /ngày\n", tot.set_index("kỳ")[["Re", "Số đơn", "New User Tổng", "User Ads", "User Organic", "ME tổng", "ME Ads Install", "ME Booking", "ME Branding", "CPI Ads", "Me/Re %", "Re/NU"]].round(0).to_string())
tot.to_csv(os.path.join(OUTD, "01_pbi_total.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
mp = per(B, ["mk", "pl"])
mp.to_csv(os.path.join(OUTD, "02_pbi_market_platform.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
pv = mp.pivot_table(index=["mk", "pl"], columns="kỳ", values=["Re", "New User Tổng", "User Ads", "User Organic", "ME tổng"])
top = mp[mp["kỳ"] == "T11"].sort_values("Re", ascending=False).head(14)[["mk", "pl"]].apply(tuple, axis=1)
for v in ["Re", "New User Tổng", "User Ads", "User Organic", "ME tổng", "ME Booking"]:
    t = mp.pivot_table(index=["mk", "pl"], columns="kỳ", values=v).reindex(list(top))[list(PER)]
    t["T11 vs T11/25 %"] = (t["T11"] / t["T11/2025"] - 1) * 100; t["T12 vs T11 %"] = (t["T12 (1-5)"] / t["T11"] - 1) * 100; t["T12 vs T12/25 %"] = (t["T12 (1-5)"] / t["T12/2025 (1-5)"] - 1) * 100
    P(f"== {v} /ngày theo thị trường × nền tảng\n", t.round(1).to_string())
# daily total for trend
dd = B[B.Date >= "2026-10-01"].groupby("Date")[["Re", "New User Tổng", "User Ads", "User Organic", "ME tổng", "Số đơn"]].sum()
dd.to_csv(os.path.join(OUTD, "03_pbi_daily_total.csv"), encoding="utf-8-sig", float_format="%.0f")
w = dd.resample("W-SUN").mean(); P("== weekly total /ngày\n", w.round(0).to_string())
for mk, pl in [("VN", "iOS"), ("VN", "Adr"), ("TH", "iOS")]:
    x = B[(B.mk == mk) & (B.pl == pl) & (B.Date >= "2026-10-01")].set_index("Date")[["Re", "Số đơn", "New User Tổng", "User Ads", "User Organic", "ME tổng", "ME Booking", "ME Branding"]].resample("W-SUN").mean()
    P(f"== weekly {mk} {pl}\n", x.round(0).to_string())
# ---------- ASA
a = pd.concat([pd.read_csv(f, parse_dates=["date"]) for f in [sorted(glob.glob(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv")))[-1],
                                                              os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2026-11-01_2026-12-08.csv")]])
a = a.sort_values("date").drop_duplicates(["date", "campaignId"], keep="last")
def asa(df):
    s = df[["spend", "installs", "totalNewDownloads", "impressions", "taps", "tapRedownloads", "tapInstalls"]].sum()
    return s
ar = []
for p, (x0, x1) in PER.items():
    g = a[(a.date >= x0) & (a.date <= x1)].groupby("market")[["spend", "installs", "totalNewDownloads", "impressions", "taps", "tapRedownloads", "tapInstalls"]].sum() / ndays(p)
    g["CPA new $"] = g.spend / g.totalNewDownloads; g["TTR %"] = g.taps / g.impressions * 100; g["redl %"] = g.tapRedownloads / g.tapInstalls * 100; g["kỳ"] = p; ar.append(g.reset_index())
A_ = pd.concat(ar); A_.to_csv(os.path.join(OUTD, "04_asa_market.csv"), index=False, encoding="utf-8-sig", float_format="%.3f")
P("== ASA /ngày\n", A_[A_.market.isin(["VN", "TH", "JP", "TW", "KR", "ID", "US"])].sort_values(["market", "kỳ"]).round(3).to_string())
cm = a[(a.date >= "2026-11-01")].groupby(["market", "campaignName"]).agg(spend=("spend", "sum"), inst=("installs", "sum"), new=("totalNewDownloads", "sum"), d0=("date", "min"), d1=("date", "max"))
cm["CPA new"] = cm.spend / cm.new
P("== ASA campaigns since 01/11\n", cm[cm.spend > 5].round(3).to_string())
# ---------- Meta
m = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/meta_HA_adlevel_2026-11-01_2026-12-08.csv"), parse_dates=["date"])
m = m[m.date >= "2025-10-01"]
for c in ["spend", "impression", "click", "conversion"]: m[c] = pd.to_numeric(m[c], errors="coerce")
mr = []
for p, (x0, x1) in PER.items():
    g = m[(m.date >= x0) & (m.date <= x1)].groupby(["market", "platform", "type"])[["spend", "impression", "click", "conversion"]].sum() / ndays(p); g["kỳ"] = p; mr.append(g.reset_index())
M_ = pd.concat(mr); M_["CPI"] = M_.spend / M_.conversion; M_["CTR %"] = M_.click / M_.impression * 100
M_.to_csv(os.path.join(OUTD, "05_meta_market.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
P("== Meta /ngày (VND)\n", M_.sort_values(["market", "platform", "type", "kỳ"]).round(1).to_string())
mc = m[m.date >= "2026-11-01"].groupby(["campaign_name"]).agg(spend=("spend", "sum"), conv=("conversion", "sum"), d0=("date", "min"), d1=("date", "max")); mc["CPI"] = mc.spend / mc.conv
P("== Meta campaigns since 01/11\n", mc.round(0).to_string())
ad = m[m.date >= "2026-11-01"].groupby(["market", "platform", "ad_name"]).agg(spend=("spend", "sum"), conv=("conversion", "sum"), ctr=("click", "sum"), imp=("impression", "sum")); ad["CPI"] = ad.spend / ad.conv; ad["CTR"] = ad.ctr / ad.imp * 100
P("== Meta top ads since 01/11\n", ad.sort_values("spend", ascending=False).head(25).round(2).to_string())
# ---------- TikTok
t = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_tiktok_cleaned.csv"), parse_dates=["date"])
for c in ["spend", "impression", "click", "conversion"]: t[c] = pd.to_numeric(t[c], errors="coerce")
tr = []
for p, (x0, x1) in PER.items():
    g = t[(t.date >= x0) & (t.date <= x1)].groupby(["market", "platform", "type"])[["spend", "impression", "click", "conversion"]].sum() / ndays(p); g["kỳ"] = p; tr.append(g.reset_index())
T_ = pd.concat(tr); T_["CPI"] = T_.spend / T_.conversion
T_.to_csv(os.path.join(OUTD, "06_tiktok_market.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
P("== TikTok /ngày (VND)\n", T_.sort_values(["market", "platform", "type", "kỳ"]).round(1).to_string())
P("tiktok max date with spend", t[t.spend > 0].date.max(), "currency", t.currency.unique() if "currency" in t else "")
# ---------- Google Ads (cũ, tới 21/11)
gg = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/paid_ads_HA_gg_cleaned.csv"), parse_dates=["date"])
for c in ["spend", "impression", "click", "conversion"]: gg[c] = pd.to_numeric(gg[c], errors="coerce")
P("google max date", gg[gg.spend > 0].date.max(), gg.currency.unique() if "currency" in gg else "")
gr = []
for p, (x0, x1) in {"T10": ("2026-10-01", "2026-10-31"), "T11 (1-21)": ("2026-11-01", "2026-11-21"), "T11/2025 (1-21)": ("2025-11-01", "2025-11-21")}.items():
    n = (pd.Timestamp(x1) - pd.Timestamp(x0)).days + 1
    g = gg[(gg.date >= x0) & (gg.date <= x1)].groupby(["market", "platform", "type"])[["spend", "impression", "click", "conversion"]].sum() / n; g["kỳ"] = p; gr.append(g.reset_index())
G_ = pd.concat(gr); G_["CPI"] = G_.spend / G_.conversion
G_.to_csv(os.path.join(OUTD, "07_google_market.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
P("== Google /ngày (VND)\n", G_[G_.spend > 0].sort_values(["market", "platform", "type", "kỳ"]).round(1).to_string())
# ---------- ASC organic
A = os.path.join(R, "UA/ASO/App Store Connect")
def bld(mt, src, mk):
    ps = [pd.read_csv(f, parse_dates=["Date"]).set_index("Date") for f in glob.glob(os.path.join(A, mt, f"{mt}_iOS_{src}_api_*.csv"))]
    x = pd.concat([p[mk] for p in ps if mk in p], axis=1).max(axis=1).sort_index(); return x.where(x > 0)
for mk in ["VN", "TH"]:
    si, sn, bi = bld("Impression", "StoreSearch", mk), bld("Install", "StoreSearch", mk), bld("Impression", "Browse", mk)
    if mk == "VN": si.loc["2025-11-29"] = np.nan; sn.loc["2025-11-29"] = np.nan
    r = {}
    for p, (x0, x1) in PER.items():
        x1b = min(pd.Timestamp(x1), pd.Timestamp("2026-12-07"))
        r[p] = {"search impr": si.loc[x0:x1b].mean(), "search inst": sn.loc[x0:x1b].mean(), "browse impr": bi.loc[x0:x1b].mean(), "days": sn.loc[x0:x1b].count()}
    r = pd.DataFrame(r).T; r["conv %"] = r["search inst"] / r["search impr"] * 100
    P(f"== ASC organic {mk} (đến 07/12)\n", r.round(1).to_string())
    r.to_csv(os.path.join(OUTD, f"08_asc_organic_{mk}.csv"), encoding="utf-8-sig", float_format="%.2f")
# ---------- Play VN
pc = glob.glob(os.path.join(R, "UA/ASO/Play Console/GCS/PlayGCS_StorePerf_byCountry_Daily_*.csv"))
P("play files", [os.path.basename(x) for x in pc][-4:])
