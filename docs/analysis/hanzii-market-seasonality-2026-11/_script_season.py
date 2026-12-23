import os, glob, re, pandas as pd, numpy as np
ROOT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-market-seasonality-2026-11"
os.makedirs(OUTD, exist_ok=True)
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "season.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 400)
END = pd.Timestamp("2026-11-21")

def bm_all(app, mkt=None, plat=None):
    fs = glob.glob(os.path.join(ROOT, app, "Raw Data", "Business Metrics", "20*", f"{app}_busMetrics_*_Q*_20*.csv"))
    fr = []
    for f in fs:
        m = re.search(r"busMetrics_(\w+?)_(iOS|Adr|Web)_Q(\d)_(\d{4})", os.path.basename(f))
        if not m: continue
        if mkt and m.group(1) != mkt: continue
        if plat and m.group(2) != plat: continue
        d = pd.read_csv(f); d["mkt"] = m.group(1); d["plat"] = m.group(2); fr.append(d)
    d = pd.concat(fr); d["Date"] = pd.to_datetime(d.Date); d = d[d.Date <= END]
    return d.drop_duplicates(["Date", "mkt", "plat"])

def monthly(d):
    g = d.groupby("Date").agg(Re=("Re", "sum"), NU=("New User Tổng", "sum"), O=("Số đơn", "sum"), ME=("ME tổng", "sum"))
    m = g.resample("MS").agg(["sum", "count"])
    out = pd.DataFrame({"days": m[("Re", "count")], "Re/ngày": m[("Re", "sum")] / m[("Re", "count")], "NU/ngày": m[("NU", "sum")] / m[("Re", "count")],
                        "Đơn/ngày": m[("O", "sum")] / m[("Re", "count")], "Me/Re": m[("ME", "sum")] / m[("Re", "sum")]})
    return out, g

res = {}
for app, mk, pl, lab in [("HA", None, None, "Hanzii toàn bộ"), ("HA", "VN", "iOS", "Hanzii VN iOS"), ("HA", "VN", "Adr", "Hanzii VN Android"),
                         ("HA", "TH", "iOS", "Hanzii TH iOS"), ("HC", None, None, "HeyChina toàn bộ"), ("HC", "VN", "iOS", "HeyChina VN iOS")]:
    d = bm_all(app, mk, pl)
    m, g = monthly(d)
    res[lab] = (m, g)
    P(f"== monthly {lab}\n", m.round(3).to_string())
# Same-period (day 1..21) month-on-month & YoY
def win(g, y, mo, d1=1, d2=21):
    a = pd.Timestamp(year=y, month=mo, day=d1); b = pd.Timestamp(year=y, month=mo, day=d2)
    x = g.loc[a:b]; return x.Re.sum(), x.NU.sum(), x.O.sum(), len(x)
rows = []
for lab, (m, g) in res.items():
    for y in [2025, 2026]:
        r = {mo: win(g, y, mo) for mo in [8, 9, 10, 11]}
        rows.append({"nhóm": lab, "năm": y,
                     "Re T9→T10 %": (r[10][0] / r[9][0] - 1) * 100, "Re T10→T11 %": (r[11][0] / r[10][0] - 1) * 100,
                     "NU T9→T10 %": (r[10][1] / r[9][1] - 1) * 100, "NU T10→T11 %": (r[11][1] / r[10][1] - 1) * 100,
                     "Đơn T10→T11 %": (r[11][2] / r[10][2] - 1) * 100,
                     "Re T11 (01–21) tr": r[11][0] / 1e6, "NU T11 (01–21)": r[11][1], "days": r[11][3]})
mm = pd.DataFrame(rows)
P("== same window 01–21 MoM\n", mm.round(1).to_string())
mm.to_csv(os.path.join(OUTD, "01_mom_same_window_2025_vs_2026.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
# YoY 01–21
yy = []
for lab, (m, g) in res.items():
    for mo in [8, 9, 10, 11]:
        a = win(g, 2025, mo); b = win(g, 2026, mo)
        yy.append({"nhóm": lab, "tháng": mo, "Re 2025 tr": a[0] / 1e6, "Re 2026 tr": b[0] / 1e6, "Re YoY %": (b[0] / a[0] - 1) * 100 if a[0] else np.nan,
                   "NU 2025": a[1], "NU 2026": b[1], "NU YoY %": (b[1] / a[1] - 1) * 100 if a[1] else np.nan, "Đơn YoY %": (b[2] / a[2] - 1) * 100 if a[2] else np.nan})
yyt = pd.DataFrame(yy); P("== YoY (01–21 each month)\n", yyt.round(1).to_string())
yyt.to_csv(os.path.join(OUTD, "02_yoy_same_window.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
# weekly seasonal curve VN iOS 2025 vs 2026 (index: avg of weeks 36-39 = Sep)
for lab in ["Hanzii VN iOS", "HeyChina VN iOS"]:
    g = res[lab][1]
    w = g.resample("W-SUN").mean()
    w["year"] = w.index.year; w["wk"] = w.index.isocalendar().week.values
    pv = w.pivot_table(index="wk", columns="year", values="NU"); pr = w.pivot_table(index="wk", columns="year", values="Re")
    sel = pv.loc[32:47]
    P(f"== weekly NU/day by ISO week {lab}\n", sel.round(0).to_string())
    P(f"== weekly Re/day (tr) by ISO week {lab}\n", (pr.loc[32:47] / 1e6).round(1).to_string())
    pd.concat({"NU/ngày": pv.loc[23:52], "Re/ngày": pr.loc[23:52]}, axis=1).to_csv(os.path.join(OUTD, f"03_weekly_iso_{'HA' if 'Hanzii' in lab else 'HC'}_vn_ios.csv"), encoding="utf-8-sig", float_format="%.1f")

# ASC VN search impressions & installs 2025-06..2026-08 (API base) + 2026 ongoing
A = os.path.join(ROOT, "HA", "Raw Data", "UA", "ASO", "App Store Connect")
def asc(metric, src, suffix):
    f = os.path.join(A, metric, f"{metric}_iOS_{src}_api_{suffix}.csv"); d = pd.read_csv(f, parse_dates=["Date"]).set_index("Date"); return d["VN"]
hist = pd.DataFrame({"Search Impr": asc("Impression", "StoreSearch", "2025-06_2026-08"), "Browse Impr": asc("Impression", "Browse", "2025-06_2026-08"),
                     "Search Inst": asc("Install", "StoreSearch", "2025-06_2026-08"), "Search PPV": asc("ProductPageView", "StoreSearch", "2025-06_2026-08")})
hm = hist.resample("MS").mean()
P("== ASC VN monthly avg/day (API history 2025-06..2026-08)\n", hm.round(0).to_string())
hm.to_csv(os.path.join(OUTD, "04_asc_vn_monthly_history.csv"), encoding="utf-8-sig", float_format="%.1f")
new = pd.DataFrame({"Search Impr": asc("Impression", "StoreSearch", "ongoing_2026-09-20_2026-11-21"), "Search Inst": asc("Install", "StoreSearch", "ongoing_2026-09-20_2026-11-21")})
P("ASC 2026 ongoing: Search Impr 16/10–31/10 avg", new.loc["2026-10-16":"2026-10-31", "Search Impr"].mean(), " 01–20/11 avg", new.loc["2026-11-01":"2026-11-20", "Search Impr"].mean())
P("ASC 2025: Search Impr 16/10–31/10 avg", hist.loc["2025-10-16":"2025-10-31", "Search Impr"].mean(), " 01–20/11 avg", hist.loc["2025-11-01":"2025-11-20", "Search Impr"].mean())
P("ASC 2025: Search Inst 16/10–31/10 avg", hist.loc["2025-10-16":"2025-10-31", "Search Inst"].mean(), " 01–20/11 avg", hist.loc["2025-11-01":"2025-11-20", "Search Inst"].mean(),
  "| 2026:", new.loc["2026-10-16":"2026-10-31", "Search Inst"].mean(), new.loc["2026-11-01":"2026-11-20", "Search Inst"].mean())

# Product performance DAU VN iOS
pp = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(ROOT, "HA", "Raw Data", "Product Performance Metrics", "*", "HA_productPerf_daily_*.csv"))])
pp["Date"] = pd.to_datetime(pp.Date)
vp = pp[(pp.Market == "VN") & (pp.Platform == "iOS")].set_index("Date").sort_index()
P("== PP VN iOS monthly DAU/NU\n", vp[["DAU1", "New User1", "R1 Rate1", "R7 Rate1"]].resample("MS").mean().round(3).to_string())

# ===== Competitors (Sensor Tower) =====
STD = os.path.join(ROOT, "HA", "Raw Data", "UA", "ASO", "SensorTower")
d = pd.read_csv(os.path.join(STD, "st_downloads_VN_iOS_2026-10-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t"); d["Date"] = pd.to_datetime(d.Date)
d["app"] = d["App Name"].str.replace(" - Learn Chinese", "", regex=False).str.replace("Hanzii - Từ Điển Trung Việt AI", "Hanzii", regex=False).str.replace(" Chinese Dictionary", "", regex=False)
P("apps:", d.app.unique(), "devices", d.Device.unique())
dl = d.pivot_table(index="Date", columns="app", values="Downloads", aggfunc="sum")
rv = d.pivot_table(index="Date", columns="app", values="Revenue ($)", aggfunc="sum")
def per(dt):
    if dt <= pd.Timestamp("2026-10-21"): return "a) 01–21/10"
    if dt <= pd.Timestamp("2026-10-31"): return "b) 22–31/10"
    if dt <= pd.Timestamp("2026-11-05"): return "c) 01–05/11"
    if dt <= pd.Timestamp("2026-11-12"): return "d) 06–12/11"
    return "e) 13–21/11"
P("== downloads/day by period\n", dl.groupby(dl.index.map(per)).mean().round(0).to_string())
P("== revenue $/day by period\n", rv.groupby(rv.index.map(per)).mean().round(1).to_string())
oct_ = dl.loc["2026-10-01":"2026-10-21"].mean(); nov_ = dl.loc["2026-11-01":"2026-11-21"].mean()
roct = rv.loc["2026-10-01":"2026-10-21"].mean(); rnov = rv.loc["2026-11-01":"2026-11-21"].mean()
comp = pd.DataFrame({"Tải/ngày T10 (01–21)": oct_, "Tải/ngày T11 (01–21)": nov_, "Tải Δ%": (nov_ / oct_ - 1) * 100,
                     "Doanh thu $/ngày T10": roct, "Doanh thu $/ngày T11": rnov, "Doanh thu Δ%": (rnov / roct - 1) * 100,
                     "Thị phần tải T10 %": oct_ / oct_.sum() * 100, "Thị phần tải T11 %": nov_ / nov_.sum() * 100,
                     "Thị phần DT T10 %": roct / roct.sum() * 100, "Thị phần DT T11 %": rnov / rnov.sum() * 100,
                     "RPD T11 $": rnov / nov_})
P("== competitor summary\n", comp.round(2).to_string())
P("TOTAL market downloads Δ%", (nov_.sum() / oct_.sum() - 1) * 100, " ex-Hanzii", (nov_.drop("Hanzii").sum() / oct_.drop("Hanzii").sum() - 1) * 100,
  " revenue Δ%", (rnov.sum() / roct.sum() - 1) * 100, " ex-Hanzii", (rnov.drop("Hanzii").sum() / roct.drop("Hanzii").sum() - 1) * 100)
comp.to_csv(os.path.join(OUTD, "05_competitors_st_summary.csv"), encoding="utf-8-sig", float_format="%.3f")
wdl = dl.resample("W-SUN").mean(); wrv = rv.resample("W-SUN").mean()
P("== weekly downloads/day\n", wdl.round(0).to_string()); P("== weekly revenue $/day\n", wrv.round(1).to_string())
wdl.to_csv(os.path.join(OUTD, "05b_competitors_weekly_downloads.csv"), encoding="utf-8-sig", float_format="%.1f")
wrv.to_csv(os.path.join(OUTD, "05c_competitors_weekly_revenue_usd.csv"), encoding="utf-8-sig", float_format="%.2f")
# indexed to first full week
idx = wdl.div(wdl.iloc[1]) * 100
P("== weekly downloads index (week ending 11/10 = 100)\n", idx.round(0).to_string())
# Hanzii ST revenue vs PBI IAP (USD)
fx = None
for f in glob.glob(r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\Raw Data\FX\*.csv"):
    if "vnd" in os.path.basename(f).lower(): P("fx file", f); fx = f
bmv = bm_all("HA", "VN", "iOS").set_index("Date")
P("PBI IAP VN iOS VND/day Oct1-21", bmv.loc["2026-10-01":"2026-10-21", "IAP"].mean(), " Nov1-21", bmv.loc["2026-11-01":"2026-11-21", "IAP"].mean())
P("ST Hanzii rev $/day Oct1-21", roct["Hanzii"], " Nov", rnov["Hanzii"], " corr daily ST rev vs PBI IAP:", pd.concat([rv["Hanzii"], bmv["IAP"]], axis=1).dropna().corr().iloc[0, 1].round(2))
P("corr daily ST dl Hanzii vs PBI NU:", pd.concat([dl["Hanzii"], bmv["New User Tổng"]], axis=1).dropna().corr().iloc[0, 1].round(2))
# category rank
c = pd.read_csv(os.path.join(STD, "st_HA_category_rank_VN_iOS_2026-10-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t", header=1)
c.columns = ["app_id", "app", "country", "date", "rank", "rank_ipad", "upd"]; c = c[c.date.notna()]; c["date"] = pd.to_datetime(c.date); c["rank"] = pd.to_numeric(c["rank"], errors="coerce")
cr = c.pivot_table(index="date", columns="app", values="rank")
P("== category rank weekly avg\n", cr.resample("W-SUN").mean().round(1).to_string())
P("Chinesia rank non-null last date:", cr["Chinesia - Learn Chinese"].last_valid_index(), " count null:", cr["Chinesia - Learn Chinese"].isna().sum())
cr.resample("W-SUN").mean().to_csv(os.path.join(OUTD, "05d_competitors_category_rank_weekly.csv"), encoding="utf-8-sig", float_format="%.1f")
k = pd.read_csv(os.path.join(STD, "st_keyword_volume_VN_iOS.csv.csv"), encoding="utf-16", sep="\t")
P("== competitor keywords\n", k[k["Keyword Type"].isin(["Competitor"]) | k.Keyword.str.contains("super|chinesia|easy|pleco|skill|hanzi dict|hello", case=False)][["Keyword", "Rank (for App)", "Traffic Score", "KW Downloads (Absolute)", "KW Downloads (PoP % Growth)", "Paid Search State"]].to_string())
LOG.close()
