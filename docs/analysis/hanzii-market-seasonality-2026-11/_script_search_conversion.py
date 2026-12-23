import os, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "conv.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300)
A = os.path.join(R, "UA/ASO/App Store Connect")
def asc(metric, src, suf):
    d = pd.read_csv(os.path.join(A, metric, f"{metric}_iOS_{src}_api_{suf}.csv"), parse_dates=["Date"]).set_index("Date"); return d["VN"]
H = pd.DataFrame({"si": asc("Impression", "StoreSearch", "2025-06_2026-08"), "sppv": asc("ProductPageView", "StoreSearch", "2025-06_2026-08"),
                  "sinst": asc("Install", "StoreSearch", "2025-06_2026-08"), "bi": asc("Impression", "Browse", "2025-06_2026-08"),
                  "binst": asc("Install", "Browse", "2025-06_2026-08"), "rinst": asc("Install", "AppReferrer", "2025-06_2026-08") + asc("Install", "WebReferrer", "2025-06_2026-08")})
N = pd.DataFrame({"si": asc("Impression", "StoreSearch", "ongoing_2026-09-20_2026-11-21"), "sppv": asc("ProductPageView", "StoreSearch", "ongoing_2026-09-20_2026-11-21"),
                  "sinst": asc("Install", "StoreSearch", "ongoing_2026-09-20_2026-11-21"), "bi": asc("Impression", "Browse", "ongoing_2026-09-20_2026-11-21"),
                  "rinst": asc("Install", "AppReferrer", "ongoing_2026-09-20_2026-11-21") + asc("Install", "WebReferrer", "ongoing_2026-09-20_2026-11-21")})
# overlap check of two bases? none overlapping (hist ends 2026-08-15, ongoing starts 15/10).
a = pd.read_csv(os.path.join(R, "UA/Paid Ads/Cleaned/asa_campaign_daily_usd_HA_2025-01-01_2026-11-22.csv"), parse_dates=["date"])
av = a[a.market == "VN"].groupby("date")[["impressions", "taps", "installs", "tapInstalls", "viewInstalls", "spend", "tapNewDownloads", "tapRedownloads"]].sum()
def summ(df, x, y, lab):
    d = df.loc[x:y].copy(); asa = av.loc[x:y].reindex(d.index).fillna(0)
    out = {"kỳ": lab, "ngày": len(d), "Search impr": d.si.mean(), "ASA impr": asa.impressions.mean(), "Organic search impr": (d.si - asa.impressions).mean(),
           "Search PPV": d.sppv.mean(), "Search inst": d.sinst.mean(), "ASA tapInst": asa.tapInstalls.mean(), "Organic search inst": (d.sinst - asa.tapInstalls).mean(),
           "ASA spend $": asa.spend.mean(), "Browse impr": d.bi.mean(), "Referrer inst": d.rinst.mean()}
    out["Organic inst / organic impr"] = out["Organic search inst"] / out["Organic search impr"]
    out["PPV / search impr"] = out["Search PPV"] / out["Search impr"]
    out["ASA share of search impr"] = out["ASA impr"] / out["Search impr"]
    return out
rows = [summ(H, "2025-10-16", "2025-10-31", "2025 16–31/10"), summ(H, "2025-11-01", "2025-11-20", "2025 01–20/11"),
        summ(N, "2026-10-16", "2026-10-31", "2026 16–31/10"), summ(N, "2026-11-01", "2026-11-20", "2026 01–20/11")]
t = pd.DataFrame(rows).set_index("kỳ"); P("== organic vs ASA split\n", t.T.round(3).to_string())
# monthly series history (organic conversion) 2025-06..2026-08
m = H.join(av, how="left").fillna(0)
m["org_impr"] = m.si - m.impressions; m["org_inst"] = m.sinst - m.tapInstalls
mm = m.resample("MS").mean()
mm["org conv"] = mm.org_inst / mm.org_impr; mm["ppv/impr"] = mm.sppv / mm.si; mm["asa share impr"] = mm.impressions / mm.si
P("== monthly history\n", mm[["si", "impressions", "org_impr", "sinst", "tapInstalls", "org_inst", "org conv", "ppv/impr", "asa share impr", "spend"]].round(3).to_string())
n2 = N.join(av, how="left").fillna(0); n2["org_impr"] = n2.si - n2.impressions; n2["org_inst"] = n2.sinst - n2.tapInstalls
w = n2.loc["2026-10-16":"2026-11-20"].resample("W-SUN").mean(); w["org conv"] = w.org_inst / w.org_impr
P("== 2026 weekly\n", w[["si", "impressions", "org_impr", "sinst", "tapInstalls", "org_inst", "org conv"]].round(3).to_string())
# ASA in 2025 VN: brand campaign existed?
a25 = a[(a.market == "VN") & (a.date >= "2025-10-01") & (a.date <= "2025-11-30")].groupby(["campaignName", "loai_campaign"])[["impressions", "taps", "installs", "spend"]].sum()
a26 = a[(a.market == "VN") & (a.date >= "2026-10-01") & (a.date <= "2026-11-21")].groupby(["campaignName", "loai_campaign"])[["impressions", "taps", "installs", "spend"]].sum()
P("== ASA VN campaigns Oct–Nov 2025\n", a25.round(1).to_string()); P("== ASA VN campaigns Oct–Nov 2026\n", a26.round(1).to_string())
P("brand campaigns ever (VN):\n", a[(a.market == "VN") & (a.loai_campaign.str.contains("Brand", case=False, na=False))].groupby("campaignName").agg(mn=("date", "min"), mx=("date", "max"), spend=("spend", "sum"), inst=("installs", "sum")).to_string())
P("loai_campaign values:", a.loai_campaign.unique())
LOG.close()
