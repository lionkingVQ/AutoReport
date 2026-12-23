import glob, os, re, pandas as pd
R = "C:/Claude - Hanzii/eUp-Marketing-Agents-main"
A = R + "/products/HA/Raw Data/UA/ASO"
OUT = R + "/docs/analysis/hanzii-organic-2026-12"
pd.set_option("display.width", 250)
WK = pd.date_range("2026-10-27", "2026-12-01", freq="7D")  # Mondays
def lab(d): return f"{d:%d/%m}–{d + pd.Timedelta(days=6):%d/%m}"
rows = []
for f in glob.glob(R + "/products/HA/Raw Data/Business Metrics/202*/HA_busMetrics_*_Q*_202*.csv"):
    m = re.search(r"HA_busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q", os.path.basename(f))
    if not m or m.group(2) == "Web": continue
    x = pd.read_csv(f); x["mk"], x["pl"] = m.group(1), m.group(2); rows.append(x)
B = pd.concat(rows); B["Date"] = pd.to_datetime(B.Date)
B = B.sort_values("Date").drop_duplicates(["Date", "mk", "pl"], keep="last")
B = B[B.Date != "2025-11-29"]
B = B.dropna(subset=["New User Tổng"])          # bỏ ngày chưa có số người dùng mới
B["User Ads"] = B["User Ads"].fillna(0); B["NewOrg"] = B["New User Tổng"] - B["User Ads"]
COL = ["New User Tổng", "User Ads", "NewOrg", "Returning User"]
def wk(df, start, cols):
    o = {}
    for w in WK:
        s = w - pd.Timedelta(days=364) if start == "ly" else w
        x = df[(df.index >= s) & (df.index <= s + pd.Timedelta(days=6))]
        o[lab(w)] = {c: (round(x[c].mean(), 0) if len(x) else None) for c in cols} | {"n": len(x)}
    return o
res = []
for mk, pls in [("VN", ["iOS"]), ("VN", ["Adr"]), ("TH", ["iOS"]), ("TH", ["Adr"]), ("ID", ["iOS", "Adr"]), ("KR", ["iOS", "Adr"])]:
    x = B[(B.mk == mk) & B.pl.isin(pls)]
    # chỉ giữ ngày mà mọi nền tảng đều có số
    cnt = x.groupby("Date").pl.nunique(); ok = cnt[cnt == len(pls)].index
    x = x[x.Date.isin(ok)].groupby("Date")[COL].sum()
    for per, tag in [("cur", "2026"), ("ly", "2025")]:
        for w, v in wk(x, per, COL).items():
            for c in COL: res.append(dict(mk=mk, pl="+".join(pls), year=tag, week=w, metric=c, value=v[c], days=v["n"]))
P = pd.DataFrame(res)
# App Store organic search
def asc(metric, src):
    fs = sorted(f for f in glob.glob(f"{A}/App Store Connect/{metric}/{metric}_iOS_{src}_api_*.csv") if any(k in f for k in ["2025-06_2026-08", "2026-09-01_2026-11-29", "2026-11-01_latest"]))
    return pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs]).drop_duplicates("Date", keep="last").set_index("Date").sort_index()
ai = asc("Install", "StoreSearch"); ip = asc("Impression", "StoreSearch")
ai = ai[ai.index != "2025-11-29"]; ip = ip[ip.index != "2025-11-29"]
for mk in ["VN", "TH", "ID", "KR"]:
    for nm, d in [("ASC cài tìm kiếm", ai), ("ASC hiển thị tìm kiếm", ip)]:
        if mk not in d: continue
        s = d[[mk]].rename(columns={mk: nm})
        for per, tag in [("cur", "2026"), ("ly", "2025")]:
            if tag == "2025" and mk in ["TH", "KR"]: continue
            for w, v in wk(s, per, [nm]).items(): res.append(dict(mk=mk, pl="iOS", year=tag, week=w, metric=nm, value=v[nm], days=v["n"]))
# Play store listing acquisitions by country
fs = [f for f in glob.glob(f"{A}/Play Console/GCS/PlayGCS_StorePerf_byCountry_Daily_*.csv") if any(y in f for y in ["2025-10", "2025-11", "2025-12", "2026-10", "2026-11", "2026-12"])]
c = pd.concat([pd.read_csv(f, parse_dates=["Date"]) for f in fs])
c["acq"] = pd.to_numeric(c["Store listing acquisitions"].astype(str).str.replace(",", ""), errors="coerce")
g = c.groupby(["Date", "Country / region"]).acq.sum().unstack()
g = g[g.index != "2025-11-29"]
for mk in ["VN", "TH", "ID", "KR"]:
    s = g[[mk]].rename(columns={mk: "Play cài trang store"})
    for per, tag in [("cur", "2026"), ("ly", "2025")]:
        for w, v in wk(s, per, ["Play cài trang store"]).items(): res.append(dict(mk=mk, pl="Adr", year=tag, week=w, metric="Play cài trang store", value=v["Play cài trang store"], days=v["n"]))
P = pd.DataFrame(res); P.to_csv(OUT + "/09_weekly_4markets.csv", index=False, encoding="utf-8-sig")
T = P.pivot_table(index=["mk", "pl", "metric", "year"], columns="week", values="value", aggfunc="first")[[lab(w) for w in WK]]
D = P.pivot_table(index=["mk", "pl", "metric", "year"], columns="week", values="days", aggfunc="first")[[lab(w) for w in WK]]
print(T.to_string()); print("DAYS"); print(D[D.min(axis=1) < 7].to_string())
