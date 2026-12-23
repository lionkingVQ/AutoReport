import os, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-ios-vn-recovery-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "upd21.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 300)
END = "2026-11-21"
def bm(m, p):
    d = pd.concat([pd.read_csv(os.path.join(R, "Business Metrics/2026", f"HA_busMetrics_{m}_{p}_{q}_2026.csv")) for q in ["Q3", "Q4"]])
    d["Date"] = pd.to_datetime(d.Date); d = d[(d.Date >= "2026-09-01") & (d.Date <= END)].drop_duplicates("Date").set_index("Date").sort_index()
    d["PR"] = d[["IAP", "Mobile", "Web"]].fillna(0).sum(axis=1); return d
v = bm("VN", "iOS")
P("== VN iOS 13–21 after re-pull\n", v.loc["2026-11-13":, ["Re", "IAP", "Mobile", "Số đơn", "%CR_Tổng", "User tổng", "New User Tổng", "User Ads", "ME tổng", "Me/Re"]].round(3).to_string())
P("max date", v.index.max(), "missing user days Nov:", list(v.loc["2026-11-01":][v.loc["2026-11-01":]["User tổng"].isna()].index.strftime("%d/%m")))
PER = {"TB T10 (01–31/10)": ("2026-10-01", "2026-10-31"), "Baseline 28/10–03/11": ("2026-10-28", "2026-11-03"),
       "06–12/11": ("2026-11-06", "2026-11-12"), "13–18/11": ("2026-11-13", "2026-11-18"), "19–21/11": ("2026-11-19", "2026-11-21"),
       "13–21/11": ("2026-11-13", "2026-11-21")}
def stats(d, a, b):
    x = d.loc[a:b]; ok = x.dropna(subset=["User tổng"])
    return {"ngày": len(x), "Re/ngày": x.Re.mean(), "PR/ngày": x.PR.mean(), "IAP/ngày": x.IAP.mean(), "Mobile/ngày": x.Mobile.mean(), "Đơn/ngày": x["Số đơn"].mean(),
            "NU/ngày": ok["New User Tổng"].mean(), "User Ads/ngày": x["User Ads"].mean(), "CR": ok["Số đơn"].sum() / ok["User tổng"].sum() if len(ok) else np.nan,
            "PR/đơn": x.PR.sum() / x["Số đơn"].sum(), "Me/Re": x["ME tổng"].sum() / x.Re.sum(), "ngày thiếu user": int(x["User tổng"].isna().sum())}
t = pd.DataFrame({k: stats(v, *p) for k, p in PER.items()})
P("== VN iOS periods\n", t.round(3).to_string())
P("RR vs Oct\n", (t.div(t["TB T10 (01–31/10)"], axis=0) * 100).round(1).to_string())
P("RR vs base\n", (t.div(t["Baseline 28/10–03/11"], axis=0) * 100).round(1).to_string())
t.to_csv(os.path.join(OUTD, "14_vn_ios_periods_to_2111.csv"), encoding="utf-8-sig", float_format="%.4f")
def dow(d, days, col):
    b = d.loc["2026-10-07":"2026-11-03"]; bd = b.groupby(b.index.dayofweek)[col].mean()
    x = d.loc[days]; return x[col].sum() / x.index.dayofweek.map(bd).values.sum() * 100
sets = {"06–12/11": list(pd.date_range("2026-11-06", "2026-11-12")), "14–16/11 (sale)": list(pd.date_range("2026-11-14", "2026-11-16")),
        "13,17,18/11": [pd.Timestamp(x) for x in ["2026-11-13", "2026-11-17", "2026-11-18"]], "19–21/11": list(pd.date_range("2026-11-19", "2026-11-21")),
        "Không sale 13,17–21/11": [pd.Timestamp(x) for x in ["2026-11-13", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20", "2026-11-21"]]}
rows = []
for m, p in [("VN", "iOS"), ("VN", "Adr"), ("TH", "iOS"), ("TH", "Adr")]:
    d = bm(m, p)
    for k, days in sets.items():
        rows.append({"mkt": f"{m} {p}", "set": k, "Re %": dow(d, days, "Re"), "Đơn %": dow(d, days, "Số đơn"), "NU %": dow(d.dropna(subset=["New User Tổng"]), [x for x in days if x in d.dropna(subset=["New User Tổng"]).index], "New User Tổng")})
dt = pd.DataFrame(rows)
P("== same-weekday index\n", dt.round(1).to_string())
dt.to_csv(os.path.join(OUTD, "14b_same_weekday_index_to_2111.csv"), index=False, encoding="utf-8-sig", float_format="%.2f")
b = v.loc["2026-10-07":"2026-11-03"]; bd = b.groupby(b.index.dayofweek)[["Re", "Số đơn"]].mean()
x = v.loc["2026-11-13":, ["Re", "IAP", "Mobile", "Số đơn"]].copy(); x["thứ"] = x.index.day_name().str[:3]
x["Re%"] = x.Re / x.index.dayofweek.map(bd.Re).values * 100; x["Đơn%"] = x["Số đơn"] / x.index.dayofweek.map(bd["Số đơn"]).values * 100
P("== VN iOS daily vs DOW\n", x.round(0).to_string())
# pkg mix 19–21
k = pd.read_csv(os.path.join(R, "Business Metrics/Sales Package Structure/2026/HA_salesPkgMix_daily_2026.csv")); k["Date"] = pd.to_datetime(k.Date)
vi = k[(k.Market == "VN") & (k.Platform == "iOS")]
chk = vi.groupby("Date").agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum")).join(v[["PR", "Số đơn"]]).loc["2026-11-01":END]
P("pkg reconcile max |d_rev|", (chk.rev - chk.PR).abs().max(), "max |d_n|", (chk.n - chk["Số đơn"]).abs().max())
def pk(a, b):
    y = vi[(vi.Date >= a) & (vi.Date <= b)]; nd = y.Date.nunique()
    app = y[y.SKU.str.startswith("net.hanzii")]
    return {"days": nd, "đơn App Store/ngày": app["Order number"].sum() / nd, "đơn chuyển khoản/ngày": y[~y.SKU.str.startswith("net.hanzii")]["Order number"].sum() / nd,
            "Lifetime/ngày": y[y.SubDuration == "Lifetime"]["Order number"].sum() / nd, "1Y/ngày": y[y.SubDuration == "1Y"]["Order number"].sum() / nd,
            "renew/ngày (tr)": y["Renew Rev"].sum() / nd / 1e6, "premium_60/ngày": y[y.SKU == "net.hanzii.premium_60"]["Order number"].sum() / nd}
pt = pd.DataFrame({kk: pk(*vv) for kk, vv in [("T10", ("2026-10-01", "2026-10-31")), ("Base", ("2026-10-28", "2026-11-03")), ("06–12", ("2026-11-06", "2026-11-12")), ("13–18", ("2026-11-13", "2026-11-18")), ("19–21", ("2026-11-19", "2026-11-21"))]})
P("== pkg\n", pt.round(2).to_string())
pt.to_csv(os.path.join(OUTD, "14c_pkgmix_vn_ios_to_2111.csv"), encoding="utf-8-sig", float_format="%.3f")
# chart refresh
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, matplotlib.dates as mdates
dd = v.loc["2026-10-01":].copy(); dd["MA3"] = dd.Re.rolling(3).mean(); dd["MA7"] = dd.Re.rolling(7).mean()
dd["NU7"] = dd["New User Tổng"].rolling(7, min_periods=5).mean(); dd["O7"] = dd["Số đơn"].rolling(7).mean()
fig, ax = plt.subplots(2, 1, figsize=(12, 7), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
ax[0].bar(dd.index, dd.Re / 1e6, color="#c9d6e8", label="Revenue ngày (Re)")
ax[0].plot(dd.index, dd.MA3 / 1e6, color="#3b6fb6", lw=1.5, label="MA3"); ax[0].plot(dd.index, dd.MA7 / 1e6, color="#1b2f55", lw=2.2, label="MA7")
ax[0].axvline(pd.Timestamp("2026-11-05"), color="#c0392b", ls="--", lw=1.5); ax[0].text(pd.Timestamp("2026-11-05"), 80, " 05/11", color="#c0392b")
ax[0].axvspan(pd.Timestamp("2026-10-27 12:00"), pd.Timestamp("2026-11-03 12:00"), color="#2e7d32", alpha=.07, label="Baseline 28/10–03/11")
ax[0].axvspan(pd.Timestamp("2026-11-13 12:00"), pd.Timestamp("2026-11-16 12:00"), color="#e67e22", alpha=.10, label="Sale premium_60 14–16/11")
ax[0].set_ylabel("Triệu VND"); ax[0].legend(loc="upper right", fontsize=8); ax[0].set_title("Hanzii — iOS Việt Nam: Revenue theo ngày (Power BI, tới 21/11/2026)")
ax[1].plot(dd.index, dd["New User Tổng"], color="#7f8c8d", lw=1, label="NU"); ax[1].plot(dd.index, dd.NU7, color="#34495e", lw=2, label="NU MA7")
a2 = ax[1].twinx(); a2.plot(dd.index, dd.O7, color="#e67e22", lw=2, label="Số đơn MA7"); a2.set_ylabel("Số đơn MA7")
ax[1].axvline(pd.Timestamp("2026-11-05"), color="#c0392b", ls="--", lw=1.5); ax[1].set_ylabel("NU"); ax[1].legend(loc="upper left", fontsize=8); a2.legend(loc="upper right", fontsize=8)
ax[1].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m")); fig.tight_layout(); fig.savefig(os.path.join(OUTD, "chart_daily_revenue_vn_ios.png"), dpi=130)
LOG.close()
