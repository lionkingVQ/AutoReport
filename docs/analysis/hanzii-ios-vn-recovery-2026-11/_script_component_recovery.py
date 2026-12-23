import sys, os, pandas as pd, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "supp_out.txt"), "w", encoding="utf-8")
R = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
def bm(m, p):
    d = pd.concat([pd.read_csv(os.path.join(R, "Business Metrics", "2026", f"HA_busMetrics_{m}_{p}_{q}_2026.csv")) for q in ["Q3","Q4"]])
    d["Date"] = pd.to_datetime(d.Date); d = d[(d.Date >= "2026-10-01") & (d.Date <= "2026-11-18")].drop_duplicates("Date").set_index("Date").sort_index()
    d["NUorg"] = d["New User Tổng"] - d["User Ads"]; return d
P = {"base":("2026-10-28","2026-11-03"),"oct":("2026-10-01","2026-10-31"),"sale":("2026-11-04","2026-11-05"),"e":("2026-11-06","2026-11-12"),"l":("2026-11-13","2026-11-18")}
rows=[]
for m in ["VN","TH","ID"]:
    for p in ["iOS","Adr"]:
        d = bm(m,p)
        for c in ["IAP","Mobile","Admob","Số đơn","New User Tổng","User Ads","NUorg"]:
            r = {"mkt":m,"plat":p,"metric":c}
            for k,(a,b) in P.items(): r[k] = d.loc[a:b,c].mean()
            r["RR_e_base"]=r["e"]/r["base"]*100; r["RR_l_base"]=r["l"]/r["base"]*100; r["RR_e_oct"]=r["e"]/r["oct"]*100; r["RR_l_oct"]=r["l"]/r["oct"]*100
            rows.append(r)
t = pd.DataFrame(rows); print(t.round(1).to_string(), file=out)
t.to_csv(r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-ios-vn-recovery-2026-11\06b_market_component_recovery.csv", index=False, encoding="utf-8-sig", float_format="%.2f")
# weekly NU series (Mon-Sun ISO weeks) VN iOS vs Adr vs TH iOS
for m,p in [("VN","iOS"),("VN","Adr"),("TH","iOS"),("TH","Adr")]:
    d = bm(m,p)
    w = d.resample("W-SUN").agg({"New User Tổng":"mean","User Ads":"mean","NUorg":"mean","Số đơn":"mean","IAP":"mean","Mobile":"mean","Re":"mean"})
    w["n"] = d.resample("W-SUN")["Re"].count()
    print(f"\n== weekly(Mon-Sun, avg/day) {m} {p}\n", w.round(0).to_string(), file=out)
# daily around incident for comparators
for m,p in [("VN","Adr"),("TH","iOS"),("ID","iOS")]:
    d = bm(m,p)
    print(f"\n== daily {m} {p}\n", d.loc["2026-10-26":, ["Re","IAP","Mobile","Số đơn","New User Tổng","User Ads"]].round(0).to_string(), file=out)
out.close()
