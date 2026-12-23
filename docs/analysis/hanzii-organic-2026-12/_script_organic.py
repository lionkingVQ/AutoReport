import glob, pandas as pd
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main"
A = R + r"\products\HA\Raw Data\UA\ASO"
OUT = R + r"\docs\analysis\hanzii-organic-2026-12"
import os; os.makedirs(OUT, exist_ok=True)
P = {"T10": ("2026-10-01", "2026-10-31"), "T11": ("2026-11-01", "2026-11-30"), "T12": ("2026-12-01", "2026-12-05"),
     "T10_25": ("2025-10-01", "2025-10-31"), "T11_25": ("2025-11-01", "2025-11-30"), "T12_25": ("2025-12-01", "2025-12-05")}
EXCL = ["2025-11-29"]

def per(df, col):
    o = {}
    for k, (a, b) in P.items():
        x = df[(df.index >= a) & (df.index <= b) & (~df.index.isin(pd.to_datetime(EXCL)))][col] if col in df else pd.Series(dtype=float)
        o[k] = round(x.mean(), 1) if len(x) else None
        o[k + "_n"] = len(x)
    return o

# ---------- ASC
def asc(metric, src):
    fs = sorted(glob.glob(f"{A}/App Store Connect/{metric}/{metric}_iOS_{src}_api_*.csv"))
    fs = [f for f in fs if ("2025-06_2026-08" in f or "2026-09-01_2026-11-29" in f or "2026-11-01_latest" in f)]
    d = pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs]).drop_duplicates("Date", keep="last").set_index("Date").sort_index()
    return d
rows = []
for m in ["Impression", "ProductPageView", "Install"]:
    for s in ["StoreSearch", "Browse", "AppReferrer", "WebReferrer"]:
        try: d = asc(m, s)
        except Exception: continue
        for c in ["VN", "TH"]:
            r = per(d, c); r.update(metric=m, source=s, mk=c); rows.append(r)
asc_t = pd.DataFrame(rows); asc_t.to_csv(OUT + r"\01_asc_by_source.csv", index=False, encoding="utf-8-sig")
print("ASC max date", asc("Install", "StoreSearch").index.max())
print(asc_t[["mk", "metric", "source", "T10", "T11", "T12", "T10_25", "T11_25", "T12_25", "T12_n"]].to_string())

# ---------- Play by traffic source (global) + by country
def play(kind):
    fs = [f for f in glob.glob(f"{A}/Play Console/GCS/PlayGCS_StorePerf_{kind}_Daily_*.csv") if any(y in f for y in ["2025-10", "2025-11", "2025-12", "2026-10", "2026-11", "2026-12"])]
    d = pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs])
    return d
t = play("byTrafficSource")
for c in ["Store listing acquisitions", "Store listing visitors"]:
    t[c] = pd.to_numeric(t[c].astype(str).str.replace(",", ""), errors="coerce")
g = t.groupby(["Date", "Traffic source"])[["Store listing acquisitions", "Store listing visitors"]].sum().unstack()
print("Play max", t.Date.max())
prow = []
for src in t["Traffic source"].unique():
    for c in ["Store listing acquisitions", "Store listing visitors"]:
        r = per(g[c], src) if src in g[c] else {}
        r.update(src=src, metric=c); prow.append(r)
P["T12"] = ("2026-12-01", "2026-12-02"); P["T12_25"] = ("2025-12-01", "2025-12-02")
pt = pd.DataFrame(prow); pt.to_csv(OUT + r"\02_play_by_source_global.csv", index=False, encoding="utf-8-sig")
print(pt[["metric", "src", "T10", "T11", "T12", "T10_25", "T11_25", "T12_25"]].to_string())
# search terms top Nov 2026 vs Nov 2025 (Google Play search)
s = t[t["Traffic source"] == "Google Play search"].copy(); s["y"] = s.Date.dt.year; s["m"] = s.Date.dt.month
s = s[s.m == 11]
top = s.groupby(["y", "Search term"])["Store listing acquisitions"].sum().unstack(0).fillna(0).sort_values(2026, ascending=False).head(15)
print(top); top.to_csv(OUT + r"\03_play_search_terms_nov.csv", encoding="utf-8-sig")
c = play("byCountry"); c = c[c["Country / region"].isin(["VN", "TH", "ID"])]
for k in ["Store listing acquisitions", "Store listing visitors"]:
    c[k] = pd.to_numeric(c[k].astype(str).str.replace(",", ""), errors="coerce")
gc = c.groupby(["Date", "Country / region"])[["Store listing acquisitions", "Store listing visitors"]].sum().unstack()
crow = []
for mk in ["VN", "TH", "ID"]:
    for k in ["Store listing acquisitions", "Store listing visitors"]:
        r = per(gc[k], mk); r.update(mk=mk, metric=k); crow.append(r)
ct = pd.DataFrame(crow); ct.to_csv(OUT + r"\04_play_by_country.csv", index=False, encoding="utf-8-sig")
print(ct[["mk", "metric", "T10", "T11", "T12", "T10_25", "T11_25", "T12_25"]].to_string())

# ---------- PBI user organic per market/platform
P["T12"] = ("2026-12-01", "2026-12-05"); P["T12_25"] = ("2025-12-01", "2025-12-05")
import re
fs = glob.glob(R + "/products/HA/Raw Data/Business Metrics/202*/HA_busMetrics_*_Q*_202*.csv")
B = []
for f in fs:
    m = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q", os.path.basename(f))
    if not m: continue
    x = pd.read_csv(f); x["mk"], x["pl"] = m.group(1), m.group(2); B.append(x)
B = pd.concat(B); B["Date"] = pd.to_datetime(B.Date); B = B.drop_duplicates(["Date", "mk", "pl"]); B = B[(B.Date >= "2025-10-01") & (B.Date <= "2026-12-05")]
brow = []
for (mk, pl), x in B.groupby(["mk", "pl"]):
    x = x.groupby("Date")[["User Organic", "New User Tổng", "User Ads", "Returning User"]].sum()
    for col in ["User Organic", "New User Tổng", "User Ads", "Returning User"]:
        r = per(x, col); r.update(mk=mk, pl=pl, metric=col); brow.append(r)
tot = B.groupby("Date")[["User Organic", "New User Tổng", "User Ads", "Returning User"]].sum()
for col in tot:
    r = per(tot, col); r.update(mk="ALL", pl="ALL", metric=col); brow.append(r)
bt = pd.DataFrame(brow); bt.to_csv(OUT + r"\05_pbi_user_organic.csv", index=False, encoding="utf-8-sig")
q = bt[(bt.metric.isin(["User Organic", "Returning User"])) & (bt.T11.fillna(0) > 20)]
print(q[["mk", "pl", "metric", "T10", "T11", "T12", "T10_25", "T11_25", "T12_25"]].to_string())
