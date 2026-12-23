import os, pandas as pd, numpy as np
STD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data\UA\ASO\SensorTower"
OUTD = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-th-id-kr-2026-11"
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kw_th.txt"), "w", encoding="utf-8")
def P(*a): print(*a, file=LOG)
pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 300); pd.set_option("display.max_colwidth", 40)
h = pd.read_csv(os.path.join(STD, "st_HA_keyword_rank_history_TL_iOS_2026-09-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t")
s = pd.read_csv(os.path.join(STD, "st_superchinese_keyword_rank_history_TL_iOS_2026-09-01_2026-11-21.csv.csv"), encoding="utf-16", sep="\t")
v = pd.read_csv(os.path.join(STD, "st_HA_keyword_volume_TL_iOS.csv.csv"), encoding="utf-8-sig")
cols = ["Keyword", "Rank (for App)", "Rank (7-Day Change)", "Traffic Score", "KW Downloads (Absolute)", "KW Downloads (PoP % Growth)", "Keyword Type"]
P("== Hanzii TH keywords (all)\n", h[cols + ["Paid Search State"]].to_string())
P("== SuperChinese TH keywords (all)\n", s[cols].to_string())
def wpop(df):
    w = df["KW Downloads (Absolute)"]; g = df["KW Downloads (PoP % Growth)"]; prev = w / (1 + g); m = g.notna() & np.isfinite(prev)
    return (w[m].sum() / prev[m].sum() - 1) * 100, w.sum()
P("Hanzii weighted PoP %, total KW dl:", wpop(h)); P("SuperChinese weighted PoP %, total:", wpop(s))
for lab, df in [("Hanzii", h), ("SuperChinese", s)]:
    g = df.groupby("Keyword Type").agg(kwdl=("KW Downloads (Absolute)", "sum"), n=("Keyword", "count"))
    g["share"] = g.kwdl / g.kwdl.sum(); P(f"{lab} by keyword type\n", g.round(3).to_string())
    for t in df["Keyword Type"].dropna().unique():
        P(f"  {lab} {t} PoP:", round(wpop(df[df["Keyword Type"] == t])[0], 1))
m = h.merge(s, on="Keyword", how="outer", suffixes=(" HA", " SC"))
both = m[m["Rank (for App) HA"].notna() & m["Rank (for App) SC"].notna()]
P("== overlap keywords (both ranked)\n", both[["Keyword", "Traffic Score HA", "Rank (for App) HA", "Rank (for App) SC", "KW Downloads (Absolute) HA", "KW Downloads (Absolute) SC", "KW Downloads (PoP % Growth) HA", "KW Downloads (PoP % Growth) SC"]].sort_values("Traffic Score HA", ascending=False).to_string())
m.to_csv(os.path.join(OUTD, "07_st_th_keywords_hanzii_vs_superchinese.csv"), index=False, encoding="utf-8-sig")
# paid SoV
P("SoV cols", list(v.columns), v.shape, v.Status.value_counts().to_dict())
apps = []
for i in range(1, 6):
    x = v[["Keyword", "Traffic", "Number of Bidders", f"App {i} Name", f"App {i} SoV"]].copy(); x.columns = ["kw", "traffic", "bidders", "app", "sov"]; x["pos"] = i; apps.append(x)
A = pd.concat(apps).dropna(subset=["app"]); A["sov"] = pd.to_numeric(A.sov.astype(str).str.rstrip("%"), errors="coerce")
A["app_s"] = A.app.str.slice(0, 32)
top = A.groupby("app_s").agg(kw=("kw", "nunique"), avg_sov=("sov", "mean"), traffic_w=("traffic", "sum")).sort_values("kw", ascending=False).head(15)
P("== advertisers across keywords (top-5 lists)\n", top.round(1).to_string())
sc = A[A.app.str.contains("SuperChinese", case=False)]
P("== SuperChinese paid presence\n", sc.sort_values("traffic", ascending=False)[["kw", "traffic", "bidders", "pos", "sov"]].to_string())
hz = A[A.app.str.startswith("Hanzii")]
P("== Hanzii paid presence (count)", len(hz), "kw; avg SoV", hz.sov.mean())
brand = v[v.Keyword.str.contains("hanzi|hanzii", case=False)]
P("== Hanzii brand keywords SoV\n", brand.to_string())
thai = v[v.Keyword.str.contains(r"[\u0E00-\u0E7F]", regex=True)].sort_values("Traffic", ascending=False)
P("== Thai-script keywords SoV (top 25)\n", thai.head(25)[["Keyword", "Traffic", "Share of Voice", "Number of Bidders", "Status", "App 1 Name", "App 1 SoV", "App 2 Name", "App 2 SoV", "App 3 Name", "App 3 SoV"]].to_string())
P("== top traffic keywords SoV (top 25)\n", v.sort_values("Traffic", ascending=False).head(25)[["Keyword", "Traffic", "Share of Voice", "Number of Bidders", "Status", "App 1 Name", "App 1 SoV", "App 2 Name", "App 2 SoV"]].to_string())
v.to_csv(os.path.join(OUTD, "07b_st_th_paid_sov.csv"), index=False, encoding="utf-8-sig")
LOG.close()
