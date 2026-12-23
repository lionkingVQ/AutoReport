import os, sys, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-ios-vn-recovery-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "phase2_out.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 400)

def per(dt):
    dt = pd.Timestamp(dt)
    if dt < pd.Timestamp("2026-10-01"): return None
    if dt <= pd.Timestamp("2026-10-31"): return "a) T10"
    if dt <= pd.Timestamp("2026-10-27"): return None
    if dt <= pd.Timestamp("2026-11-03"): return "b) 01–03/11"
    if dt <= pd.Timestamp("2026-11-05"): return "c) 04–05/11"
    if dt <= pd.Timestamp("2026-11-12"): return "d) 06–12/11"
    if dt <= pd.Timestamp("2026-11-18"): return "e) 13–18/11"
    if dt <= pd.Timestamp("2026-11-21"): return "f) 19–21/11"
    return None
def per2(dt):  # with baseline window
    dt = pd.Timestamp(dt)
    if pd.Timestamp("2026-10-28") <= dt <= pd.Timestamp("2026-11-03"): return "Baseline 28/10–03/11"
    if pd.Timestamp("2026-10-01") <= dt <= pd.Timestamp("2026-10-31"): return "TB T10"
    return {"c) 04–05/11": "Sale 04–05/11", "d) 06–12/11": "Sớm 06–12/11", "e) 13–18/11": "Tiếp 13–18/11", "f) 19–21/11": "19–21/11"}.get(per(dt))

# ------------------------------------------------ package mix
k = pd.read_csv(os.path.join(R, "Business Metrics/Sales Package Structure/2026/HA_salesPkgMix_daily_2026.csv"))
k["Date"] = pd.to_datetime(k.Date)
k = k[(k.Date >= "2026-10-01") & (k.Date <= "2026-11-18")]
P("pkg max date", k.Date.max(), "rows Nov", (k.Date >= "2026-11-01").sum())
# reconcile with BM purchase rev VN iOS
bm = pd.concat([pd.read_csv(os.path.join(R, "Business Metrics/2026", f"HA_busMetrics_VN_iOS_{q}_2026.csv")) for q in ["Q4"]])
bm["Date"] = pd.to_datetime(bm.Date); bm = bm.set_index("Date")
vi = k[(k.Market == "VN") & (k.Platform == "iOS")].copy()
dsum = vi.groupby("Date").agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum"), renew=("Renew Rev", "sum"), renewu=("Renew User", "sum"))
chk = dsum.join(bm[["IAP", "Mobile", "Số đơn"]])
chk["bm_pr"] = chk[["IAP", "Mobile"]].fillna(0).sum(axis=1)
chk["d_rev"] = chk.rev - chk.bm_pr; chk["d_n"] = chk.n - chk["Số đơn"]
P("reconcile pkg vs BM (VN iOS) Nov:\n", chk.loc["2026-11-01":, ["rev", "bm_pr", "d_rev", "n", "Số đơn", "d_n", "renew", "renewu"]].round(0).to_string())
P("max abs d_rev Oct-Nov:", chk.d_rev.abs().max(), " max abs d_n:", chk.d_n.abs().max())

def lifetime_flag(row):
    return row.SubDuration
vi["P"] = vi.Date.apply(per2)
vi["Kind"] = np.where(vi.SKU.str.startswith("net.hanzii"), "SKU App Store (net.hanzii.*)", "SKU hanzii_* (khác)")
# discount tier from SKU suffix
vi["Tier"] = vi.SKU.str.extract(r"_(\d{2})(?:_\d)?$")[0].fillna("giá gốc")
vi["NewRev"] = vi["IAP Revenue"].fillna(0) - vi["Renew Rev"].fillna(0)
ndays = vi.groupby("P").Date.nunique()
g = vi.groupby(["P", "SubDuration"]).agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum"), renew=("Renew Rev", "sum"))
g = g.join(ndays.rename("days"), on="P")
g["rev/ngày"] = g.rev / g.days; g["đơn/ngày"] = g.n / g.days; g["rev/đơn"] = g.rev / g.n
tot = vi.groupby("P").agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum"), renew=("Renew Rev", "sum"), renewu=("Renew User", "sum"), new=("NewRev", "sum")).join(ndays.rename("days"))
for c in ["rev", "n", "renew", "renewu", "new"]: tot[c + "/ngày"] = tot[c] / tot.days
tot["renew share"] = tot.renew / tot.rev; tot["rev/đơn"] = tot.rev / tot.n
g["share rev"] = g.rev / g.groupby(level=0).rev.transform("sum")
P("== VN iOS pkg by duration\n", g.round(3).to_string())
P("== VN iOS totals\n", tot.round(3).to_string())
tg = vi.groupby(["P", "Tier"]).agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum"))
tg["share n"] = tg.n / tg.groupby(level=0).n.transform("sum"); tg["share rev"] = tg.rev / tg.groupby(level=0).rev.transform("sum")
P("== VN iOS by discount tier (SKU suffix)\n", tg.round(3).to_string())
sk = vi.groupby(["P", "SKU"]).agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum")).reset_index()
sk = sk.join(ndays.rename("days"), on="P"); sk["n/ngày"] = sk.n / sk.days
piv = sk.pivot_table(index="SKU", columns="P", values="n/ngày").fillna(0)
piv = piv.loc[piv.sum(axis=1).sort_values(ascending=False).index[:20]]
P("== top SKU orders/day by period\n", piv.round(2).to_string())
kd = vi.groupby(["P", "Kind"]).agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum")).join(ndays.rename("days"), on="P")
kd["rev/ngày"] = kd.rev / kd.days; kd["n/ngày"] = kd.n / kd.days
P("== by SKU family\n", kd.round(1).to_string())
# Android VN & TH iOS durations for comparison
for m, p in [("VN", "Android"), ("TH", "iOS")]:
    x = k[(k.Market == m) & (k.Platform == p)].copy(); x["P"] = x.Date.apply(per2)
    nd = x.groupby("P").Date.nunique()
    t = x.groupby(["P", "SubDuration"]).agg(rev=("IAP Revenue", "sum"), n=("Order number", "sum")).join(nd.rename("days"), on="P")
    t["n/ngày"] = t.n / t.days
    P(f"== {m} {p} by duration\n", t.round(2).to_string())
g.reset_index().to_csv(os.path.join(OUTD, "07_pkgmix_vn_ios_by_duration.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
tot.reset_index().to_csv(os.path.join(OUTD, "07b_pkgmix_vn_ios_new_vs_renewal.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
tg.reset_index().to_csv(os.path.join(OUTD, "07c_pkgmix_vn_ios_discount_tier.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
piv.to_csv(os.path.join(OUTD, "07d_pkgmix_vn_ios_top_sku_orders_per_day.csv"), encoding="utf-8-sig", float_format="%.4f")

# ------------------------------------------------ ASC
A = os.path.join(R, "UA/ASO/App Store Connect")
def asc(metric, src):
    f = os.path.join(A, metric, f"{metric}_iOS_{src}_api_ongoing_2026-09-20_2026-11-21.csv")
    d = pd.read_csv(f); d["Date"] = pd.to_datetime(d.Date); return d.set_index("Date")
cols = {}
for metric in ["Impression", "ProductPageView", "Install"]:
    for src in ["StoreSearch", "Browse", "AppReferrer", "WebReferrer"]:
        try:
            d = asc(metric, src)
        except FileNotFoundError:
            continue
        for m in ["VN", "TH", "ID"]:
            cols[(m, metric, src)] = d[m]
asd = pd.DataFrame(cols).loc["2026-10-15":"2026-11-21"]
P("ASC first/last date with VN StoreSearch installs:", asd[("VN", "Install", "StoreSearch")].replace(0, np.nan).first_valid_index(), asd.index.max())
asa = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-22.csv")); asa["date"] = pd.to_datetime(asa.date)
asa_d = asa.groupby(["date", "market"])[["impressions", "taps", "installs", "tapInstalls", "totalNewDownloads", "tapNewDownloads"]].sum()
bmn = {}
for m in ["VN", "TH", "ID"]:
    b = pd.concat([pd.read_csv(os.path.join(R, "Business Metrics/2026", f"HA_busMetrics_{m}_iOS_Q4_2026.csv"))]); b["Date"] = pd.to_datetime(b.Date)
    bmn[m] = b.set_index("Date")[["New User Tổng", "User Ads"]]
rows = []
for m in ["VN", "TH", "ID"]:
    x = pd.DataFrame(index=asd.index)
    x["Search Impr"] = asd[(m, "Impression", "StoreSearch")]; x["Browse Impr"] = asd[(m, "Impression", "Browse")]
    x["Search PPV"] = asd[(m, "ProductPageView", "StoreSearch")]; x["Browse PPV"] = asd[(m, "ProductPageView", "Browse")]
    x["Search Inst"] = asd[(m, "Install", "StoreSearch")]
    x["Browse Inst"] = asd.get((m, "Install", "Browse"), 0)
    x["Referrer Inst"] = asd[(m, "Install", "AppReferrer")] + asd.get((m, "Install", "WebReferrer"), 0)
    ad = asa_d.xs(m, level="market") if m in asa_d.index.get_level_values("market") else pd.DataFrame()
    x["ASA tapInstalls"] = ad["tapInstalls"].reindex(x.index).fillna(0) if len(ad) else 0
    x["ASA impressions"] = ad["impressions"].reindex(x.index).fillna(0) if len(ad) else 0
    x["Search Inst trừ ASA tap (ước organic)"] = x["Search Inst"] - x["ASA tapInstalls"]
    x["NU BI"] = bmn[m]["New User Tổng"].reindex(x.index)
    x["P"] = [per2(d) for d in x.index]
    x["mkt"] = m
    rows.append(x)
X = pd.concat(rows)
X.to_csv(os.path.join(OUTD, "09_asc_daily_vn_th_id.csv"), encoding="utf-8-sig", float_format="%.1f")
base_mask = (X.index >= "2026-10-15") & (X.index <= "2026-11-03")
X["P2"] = np.where(base_mask, "a) Baseline ASC 15/10–03/11", X["P"])
X.loc[X.index > pd.Timestamp("2026-11-03"), "P2"] = X.loc[X.index > pd.Timestamp("2026-11-03"), "P"]
num = [c for c in X.columns if c not in ("P", "P2", "mkt")]
agg = X.dropna(subset=["P2"]).groupby(["mkt", "P2"])[num].mean()
agg["Search CVR (PPV→inst)"] = agg["Search Inst"] / agg["Search PPV"]
agg["Search TTR (impr→PPV)"] = agg["Search PPV"] / agg["Search Impr"]
agg["Search Impr trừ ASA impr (ước)"] = agg["Search Impr"] - agg["ASA impressions"]
P("== ASC by period (avg/day)\n", agg.round(3).to_string())
agg.reset_index().to_csv(os.path.join(OUTD, "09b_asc_by_period.csv"), index=False, encoding="utf-8-sig", float_format="%.4f")
w = X[X.mkt == "VN"][num].resample("W-SUN").mean()
w["n"] = X[X.mkt == "VN"]["Search Inst"].resample("W-SUN").count()
P("== VN ASC weekly (Mon–Sun, avg/day)\n", w.round(0).to_string())
P("== VN ASC daily\n", X[X.mkt == "VN"][num].round(0).to_string())
LOG.close()
