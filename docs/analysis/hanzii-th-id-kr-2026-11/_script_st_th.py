import os, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
STD = os.path.join(R, "UA/ASO/SensorTower")
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-th-id-kr-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "th_st.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300)
d = pd.read_csv(os.path.join(STD, "st_downloads_TL_iOS_2026-10-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t"); d["Date"] = pd.to_datetime(d.Date)
P("apps", d["App Name"].unique(), "devices", d.Device.unique(), d.Date.min(), d.Date.max())
d["app"] = d["App Name"].str.replace(r" - Learn Chinese| - Từ Điển Trung Việt AI| Chinese Dictionary", "", regex=True)
dl = d.pivot_table(index="Date", columns="app", values="Downloads", aggfunc="sum")
rv = d.pivot_table(index="Date", columns="app", values="Revenue ($)", aggfunc="sum")
def per(x):
    if x <= pd.Timestamp("2026-10-21"): return "a) 01–21/10"
    if x <= pd.Timestamp("2026-10-31"): return "b) 22–31/10"
    if x <= pd.Timestamp("2026-11-12"): return "c) 01–12/11"
    return "d) 13–21/11"
P("== downloads/day by period\n", dl.groupby(dl.index.map(per)).mean().round(1).to_string())
P("== revenue $/day by period\n", rv.groupby(rv.index.map(per)).mean().round(1).to_string())
o = dl.loc["2026-10-01":"2026-10-21"].mean(); n = dl.loc["2026-11-01":"2026-11-21"].mean()
ro = rv.loc["2026-10-01":"2026-10-21"].mean(); rn = rv.loc["2026-11-01":"2026-11-21"].mean()
s = pd.DataFrame({"Tải/ngày T10": o, "Tải/ngày T11": n, "Tải Δ%": (n / o - 1) * 100, "DT $/ngày T10": ro, "DT $/ngày T11": rn, "DT Δ%": (rn / ro - 1) * 100,
                  "Thị phần tải T10 %": o / o.sum() * 100, "Thị phần tải T11 %": n / n.sum() * 100, "Thị phần DT T10 %": ro / ro.sum() * 100, "Thị phần DT T11 %": rn / rn.sum() * 100, "RPD T11 $": rn / n})
P("== summary\n", s.round(2).to_string())
hz = [c for c in dl.columns if c.startswith("Hanzii")][0]
P("market dl Δ%", (n.sum() / o.sum() - 1) * 100, "ex-Hanzii", (n.drop(hz).sum() / o.drop(hz).sum() - 1) * 100, "| rev Δ%", (rn.sum() / ro.sum() - 1) * 100, "ex-Hanzii", (rn.drop(hz).sum() / ro.drop(hz).sum() - 1) * 100)
s.to_csv(os.path.join(OUTD, "06_st_th_competitors_summary.csv"), encoding="utf-8-sig", float_format="%.3f")
w = dl.resample("W-SUN").mean(); wr = rv.resample("W-SUN").mean()
P("== weekly downloads\n", w.round(0).to_string()); P("== weekly revenue $\n", wr.round(1).to_string())
w.to_csv(os.path.join(OUTD, "06b_st_th_weekly_downloads.csv"), encoding="utf-8-sig", float_format="%.1f")
wr.to_csv(os.path.join(OUTD, "06c_st_th_weekly_revenue_usd.csv"), encoding="utf-8-sig", float_format="%.2f")
# Hanzii ST vs PBI
b = pd.read_csv(os.path.join(R, "Business Metrics/2026/HA_busMetrics_TH_iOS_Q4_2026.csv")); b["Date"] = pd.to_datetime(b.Date); b = b.set_index("Date")
b["org"] = b["New User Tổng"] - b["User Ads"]
cm = pd.DataFrame({"ST_dl": dl[hz], "PBI_NU": b["New User Tổng"], "UserAds": b["User Ads"], "org": b["org"], "ST_rev$": rv[hz], "PBI_IAP": b.IAP}).loc["2026-10-01":"2026-11-21"]
P("corr\n", cm.corr().round(2).to_string())
P("== Hanzii daily ST vs PBI\n", cm.round(0).to_string())
# category rank
c = pd.read_csv(os.path.join(STD, "st_HA_category_rank_TL_iOS_2026-10-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t", header=1)
c.columns = ["app_id", "app", "country", "date", "rank", "rank_ipad", "upd"]; c = c[c.date.notna()]; c["date"] = pd.to_datetime(c.date); c["rank"] = pd.to_numeric(c["rank"], errors="coerce")
cr = c.pivot_table(index="date", columns="app", values="rank")
P("== category rank weekly\n", cr.resample("W-SUN").mean().round(1).to_string())
P("== Hanzii rank daily\n", cr[[x for x in cr.columns if x.startswith("Hanzii")]].T.round(0).to_string())
cr.resample("W-SUN").mean().to_csv(os.path.join(OUTD, "06d_st_th_category_rank_weekly.csv"), encoding="utf-8-sig", float_format="%.1f")
LOG.close()
