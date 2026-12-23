import os, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-ios-vn-recovery-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "g12.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300)
def per(dt):
    dt = pd.Timestamp(dt)
    if pd.Timestamp("2026-10-28") <= dt <= pd.Timestamp("2026-11-03"): return "b) 28/10–03/11"
    if dt <= pd.Timestamp("2026-10-31"): return "a) T10 (01–27/10)"
    if dt <= pd.Timestamp("2026-11-05"): return "c) 04–05/11"
    if dt <= pd.Timestamp("2026-11-12"): return "d) 06–12/11"
    if dt <= pd.Timestamp("2026-11-18"): return "e) 13–18/11"
    return "f) 19–21/11"
def ga4(n):
    d = pd.read_csv(os.path.join(R, "GA4", n), comment="#", index_col=False)
    d["Date"] = pd.to_datetime(d.Date.astype(str).str[:8], format="%Y%m%d", errors="coerce"); return d[d.Date.notna()]
u = ga4("ga4_HA_users_daily_2026-10-01_2026-11-21.csv")
P(u.shape, u.Country.unique(), u.Date.min(), u.Date.max(), "versions", u["App version"].nunique())
for c in ["New users", "First opens", "Active users", "Total users", "Returning users"]: u[c] = pd.to_numeric(u[c], errors="coerce")
d = u.groupby("Date")[["New users", "First opens", "Active users", "Total users"]].sum()
bm = pd.read_csv(os.path.join(R, "Business Metrics/2026/HA_busMetrics_VN_iOS_Q4_2026.csv")); bm["Date"] = pd.to_datetime(bm.Date); bm = bm.set_index("Date")
d = d.join(bm[["New User Tổng", "User Ads", "User tổng"]])
d["dow"] = d.index.day_name().str[:3]
P("== daily\n", d.round(0).to_string())
P("corr GA4 NU vs BI NU:", d["New users"].corr(d["New User Tổng"]).round(3), " ratio GA4/BI", (d["New users"] / d["New User Tổng"]).describe().round(2).to_dict())
d["P"] = d.index.map(per)
pp = d.groupby("P")[["New users", "First opens", "Active users", "New User Tổng", "User Ads"]].mean()
base = pp.loc["b) 28/10–03/11"]; octb = pp.loc["a) T10 (01–27/10)"]
P("== period avg/day\n", pp.round(0).to_string(), "\nidx vs base\n", (pp / base * 100).round(1).to_string(), "\nidx vs Oct\n", (pp / octb * 100).round(1).to_string())
pp.to_csv(os.path.join(OUTD, "13_ga4_vn_ios_users_by_period.csv"), encoding="utf-8-sig", float_format="%.2f")
d.to_csv(os.path.join(OUTD, "13b_ga4_vn_ios_users_daily.csv"), encoding="utf-8-sig", float_format="%.2f")
w = d[["New users", "Active users", "New User Tổng"]].resample("W-SUN").mean(); w["n"] = d["New users"].resample("W-SUN").count()
P("== weekly Mon-Sun\n", w.round(0).to_string())
# same-weekday index for GA4 NU and DAU
b4 = d.loc["2026-10-07":"2026-11-03"]; bd = b4.groupby(b4.index.dayofweek)[["New users", "Active users"]].mean()
x = d.loc["2026-11-04":].copy()
for c in ["New users", "Active users"]:
    x[c + " vs DOW%"] = x[c] / x.index.dayofweek.map(bd[c]).values * 100
P("== vs same weekday\n", x[["dow", "New users", "New users vs DOW%", "Active users", "Active users vs DOW%"]].round(0).to_string())
# version adoption: share of active users and new users by version, weekly
va = u.pivot_table(index="Date", columns="App version", values="Active users", aggfunc="sum").fillna(0)
top = va.loc["2026-10-25":].sum().sort_values(ascending=False).index[:10]
sh = va[top].div(va.sum(axis=1), axis=0)
P("== active-user share by version (daily, 25/10+)\n", sh.loc["2026-10-25":].round(3).to_string())
nv = u.pivot_table(index="Date", columns="App version", values="New users", aggfunc="sum").fillna(0)
shn = nv[top].div(nv.sum(axis=1), axis=0)
P("== new-user share by version (daily, 25/10+)\n", shn.loc["2026-10-25":].round(3).to_string())
# active users per period x version (user-day) for join with old funnel by version
u["P"] = u.Date.map(per)
apv = u.groupby(["P", "App version"])[["Active users", "New users"]].sum().reset_index()
old = pd.read_csv(os.path.join(OUTD, "11b_ga4_funnel_vn_ios_by_version.csv"))
j = old.merge(apv, left_on=["P", "App version"], right_on=["P", "App version"], how="left") if "P" in old.columns else None
if j is None:
    old.columns = ["P"] + list(old.columns[1:])
P("old cols", list(old.columns))
oldp = old.copy(); oldp["P"] = oldp["P"].str.replace("b) Baseline 28/10–03/11", "b) 28/10–03/11", regex=False)
j = oldp.merge(apv, on=["P", "App version"], how="left")
j["click per 1000 active"] = j.u_click / j["Active users"] * 1000
j["purchase per 1000 active"] = j.u_purchase / j["Active users"] * 1000
j["failed per 1000 active"] = j.u_failed / j["Active users"] * 1000
P("== funnel per 1000 active user-days by version\n", j[["P", "App version", "Active users", "u_click", "u_purchase", "u_failed", "click per 1000 active", "purchase per 1000 active", "failed per 1000 active", "purchase/click (user-day)"]].round(3).to_string())
j.to_csv(os.path.join(OUTD, "13c_ga4_vn_ios_funnel_per_active_by_version.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
# new G2 (daily, VN iOS, no version)
f = ga4("ga4_HA_premium_funnel_daily_2026-10-01_2026-11-21.csv")
P("G2 cols", list(f.columns), f.shape, f.Country.unique())
fp = f.pivot_table(index="Date", columns="Event name", values="Total users", aggfunc="sum")
fp = fp.join(d[["Active users"]])
fp["click/1000 active"] = fp["premium_package_click"] / fp["Active users"] * 1000
fp["purchase/click"] = fp["purchase_completed"] / fp["premium_package_click"]
fp["fail share users"] = fp["purchase_failed"] / (fp["purchase_failed"] + fp["purchase_completed"])
fp["purchase/1000 active"] = fp["purchase_completed"] / fp["Active users"] * 1000
fp["P"] = fp.index.map(per)
fpp = fp.groupby("P").agg({"premium_package_click": "mean", "purchase_completed": "mean", "purchase_failed": "mean", "Active users": "mean"})
fpp["click/1000 active"] = fpp.premium_package_click / fpp["Active users"] * 1000
fpp["purchase/click"] = fpp.purchase_completed / fpp.premium_package_click
fpp["fail share users"] = fpp.purchase_failed / (fpp.purchase_failed + fpp.purchase_completed)
fpp["purchase/1000 active"] = fpp.purchase_completed / fpp["Active users"] * 1000
P("== G2 new by period (unique users/day)\n", fpp.round(4).to_string())
fpp.to_csv(os.path.join(OUTD, "13d_ga4_vn_ios_funnel_daily_unique_by_period.csv"), encoding="utf-8-sig", float_format="%.4f")
fp.to_csv(os.path.join(OUTD, "13e_ga4_vn_ios_funnel_daily_unique.csv"), encoding="utf-8-sig", float_format="%.4f")
P("== G2 daily\n", fp.drop(columns="P").round(3).to_string())
LOG.close()
