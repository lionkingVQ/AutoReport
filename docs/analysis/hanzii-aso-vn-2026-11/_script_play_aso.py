import os, glob, re, json, unicodedata, pandas as pd, numpy as np
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
PC = os.path.join(R, "UA/ASO/Play Console")
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-aso-vn-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "play_aso.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300); pd.set_option("display.max_colwidth", 50)
def load(pat):
    fr = [pd.read_csv(f) for f in sorted(glob.glob(os.path.join(PC, "GCS", pat)))]
    d = pd.concat(fr); d["Date"] = pd.to_datetime(d.Date); return d.drop_duplicates()
c = load("PlayGCS_StorePerf_byCountry_Daily_*.csv")
P("country file range", c.Date.min(), c.Date.max(), c["Country / region"].unique()[:20])
vn = c[c["Country / region"] == "VN"].set_index("Date")
m = vn[["Store listing acquisitions", "Store listing visitors"]].resample("MS").sum(); m["days"] = vn["Store listing visitors"].resample("MS").count()
m["acq/ngày"] = m["Store listing acquisitions"] / m.days; m["visitors/ngày"] = m["Store listing visitors"] / m.days; m["CVR"] = m["Store listing acquisitions"] / m["Store listing visitors"]
P("== VN store listing monthly\n", m.round(3).to_string())
allc = c.groupby("Date")[["Store listing acquisitions"]].sum()
share = vn["Store listing acquisitions"] / allc["Store listing acquisitions"]
P("VN share of store listing acquisitions (mean 2026):", share.loc["2026-01-01":].mean().round(3))
cc = c[c.Date >= "2026-10-01"].groupby("Country / region")[["Store listing acquisitions", "Store listing visitors"]].sum(); cc["CVR"] = cc.iloc[:, 0] / cc.iloc[:, 1]
P("== by country Oct–Nov 2026\n", cc.sort_values("Store listing acquisitions", ascending=False).round(3).to_string())
m.to_csv(os.path.join(OUTD, "11_play_vn_store_listing_monthly.csv"), encoding="utf-8-sig", float_format="%.4f")
# traffic source (global)
t = load("PlayGCS_StorePerf_byTrafficSource_Daily_*.csv")
P("traffic file range", t.Date.min(), t.Date.max(), t["Traffic source"].unique())
ts = t.groupby([pd.Grouper(key="Date", freq="MS"), "Traffic source"])[["Store listing acquisitions", "Store listing visitors"]].sum().unstack()
P("== acquisitions by source monthly (global)\n", ts["Store listing acquisitions"].to_string())
P("== CVR by source monthly\n", (ts["Store listing acquisitions"] / ts["Store listing visitors"]).round(3).to_string())
# search terms
st = t[t["Traffic source"] == "Google Play search"].copy()
st["term"] = st["Search term"].str.lower().str.strip()
def vi(s): return bool(re.search(r"[ăâđêôơưàáạảãèéẹẻẽìíịỉĩòóọỏõùúụủũỳýỵỷỹ]", s)) or any(w in s for w in ["tieng trung", "hoc ", "tu dien", "dich"])
st["is_vi"] = st.term.apply(vi)
def per(d):
    if pd.Timestamp("2025-10-01") <= d <= pd.Timestamp("2025-11-16"): return "2025 01/10–16/11"
    if pd.Timestamp("2026-10-01") <= d <= pd.Timestamp("2026-11-16"): return "2026 01/10–16/11"
    if pd.Timestamp("2026-01-01") <= d <= pd.Timestamp("2026-09-30"): return "2026 T1–T9"
    return "khác"
st["per"] = st.Date.apply(per)
g = st.groupby(["term", "per"])[["Store listing acquisitions", "Store listing visitors"]].sum().unstack(fill_value=0)
acq = g["Store listing acquisitions"]; vis = g["Store listing visitors"]
top = acq.sum(axis=1).sort_values(ascending=False).head(40).index
tab = pd.DataFrame({"acq 2025": acq.loc[top].get("2025 01/10–16/11", 0), "acq 2026": acq.loc[top].get("2026 01/10–16/11", 0),
                    "vis 2025": vis.loc[top].get("2025 01/10–16/11", 0), "vis 2026": vis.loc[top].get("2026 01/10–16/11", 0)})
tab["CVR 2025"] = tab["acq 2025"] / tab["vis 2025"]; tab["CVR 2026"] = tab["acq 2026"] / tab["vis 2026"]; tab["acq YoY %"] = (tab["acq 2026"] / tab["acq 2025"] - 1) * 100
P("== top search terms (global, Play search) 01/10–16/11: 2025 vs 2026\n", tab.round(3).to_string())
tab.to_csv(os.path.join(OUTD, "12_play_search_terms_yoy.csv"), encoding="utf-8-sig", float_format="%.4f")
tot = st.groupby("per")[["Store listing acquisitions", "Store listing visitors"]].sum(); tot["CVR"] = tot.iloc[:, 0] / tot.iloc[:, 1]
P("== Play search totals by period\n", tot.round(3).to_string())
vt = st[st.is_vi].groupby("per")[["Store listing acquisitions", "Store listing visitors"]].sum(); vt["CVR"] = vt.iloc[:, 0] / vt.iloc[:, 1]
P("== Vietnamese-term search totals\n", vt.round(3).to_string())
brand = st[st.term.str.contains("hanzi|hanji|hanzii|hazi", regex=True)].groupby("per")[["Store listing acquisitions", "Store listing visitors"]].sum()
P("== brand search\n", brand.to_string())
# listing
L = json.load(open(os.path.join(PC, "Public", "play_listing_api_2026-11-23.json"), encoding="utf-8"))
vl = [x for x in L["listings"] if x["language"] == "vi"][0]
title, short, full = vl["title"], vl["shortDescription"], vl["fullDescription"]
P("title", repr(title), len(title)); P("short", repr(short), len(short)); P("full chars", len(full))
P("images", L["images"])
words = re.findall(r"\w+", full.lower()); nw = len(words)
low = full.lower()
targets = ["học tiếng trung", "tiếng trung", "từ điển trung việt", "từ điển", "dịch tiếng trung", "dịch", "hsk", "luyện thi hsk", "hán tự", "pinyin", "flashcard", "từ vựng", "ngữ pháp", "phát âm", "luyện viết", "giao tiếp", "offline", "ngoại tuyến", "chinese", "trung quốc", "bộ thủ"]
rows = []
for k in targets:
    n = len(re.findall(re.escape(k), low)); kw_w = len(k.split())
    rows.append({"keyword": k, "lần": n, "density %": round(n * kw_w / nw * 100, 2), "trong title": k in title.lower(), "trong short": k in short.lower(), "trong 300 ký tự đầu": k in low[:300]})
dt = pd.DataFrame(rows); P("total words", nw); P("== density\n", dt.to_string())
dt.to_csv(os.path.join(OUTD, "13_play_vi_keyword_density.csv"), index=False, encoding="utf-8-sig")
# reviews play
for f in glob.glob(os.path.join(R, "UA/ASO/Reviews/play_reviews_*.csv")):
    r = pd.read_csv(f); P("reviews file", os.path.basename(f), r.shape, list(r.columns)[:15])
pr = pd.read_csv(os.path.join(R, "UA/ASO/Reviews/play_reviews_2026-06-07_2026-09-05.csv"))
P(pr.head(3).to_string()[:1500])
# PBI Android VN
b = pd.concat([pd.read_csv(f) for f in glob.glob(os.path.join(R, "Business Metrics/202*/HA_busMetrics_VN_Adr_Q*_202*.csv"))]); b["Date"] = pd.to_datetime(b.Date)
b = b.drop_duplicates("Date").set_index("Date").sort_index()
bm = b[["New User Tổng", "User Ads"]].resample("MS").mean(); bm["org"] = bm["New User Tổng"] - bm["User Ads"]
P("== PBI VN Android NU monthly\n", bm.loc["2025-06":].round(0).to_string())
LOG.close()
