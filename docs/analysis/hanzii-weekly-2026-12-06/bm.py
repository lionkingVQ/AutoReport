import pandas as pd
B=pd.read_csv("04_bm_rows.csv")
W={"tuan":("2026-12-06","2026-12-09"),"truoc":("2026-11-29","2026-12-02"),"nam_truoc":("2025-12-07","2025-12-10")}
C=["Re","IAP","Admob","Transfer","Số đơn","ME tổng","User tổng","New User Tổng","Returning User","User Ads","User Organic"]
rows=[]
for k,(a,b) in W.items():
    x=B[(B.date>=a)&(B.date<=b)]
    for mk,y in x.groupby("mk"):
        app=y[y.pl!="Web"]
        r={c:y[c].sum() for c in ["Re","IAP","Admob","Transfer","Số đơn","ME tổng"]}
        r.update({c:app[c].sum() for c in ["User tổng","New User Tổng","Returning User","User Ads","User Organic"]})
        for pl in ["iOS","Adr"]:
            z=y[y.pl==pl]; r[f"Ads_{pl}"]=z["User Ads"].sum(); r[f"New_{pl}"]=z["New User Tổng"].sum(); r[f"Org_{pl}"]=z["User Organic"].sum(); r[f"Re_{pl}"]=z.Re.sum()
        r["Re_Web"]=y[y.pl=="Web"].Re.sum()
        r.update(k=k,mk=mk,ndays=y.date.nunique()); rows.append(r)
d=pd.DataFrame(rows); d.to_csv("05_bm_week.csv",index=False,encoding="utf-8-sig")
pd.set_option("display.width",250)
for mk in ["VN","TH","ID","KR"]:
    x=d[d.mk==mk].set_index("k").T
    x=x[[c for c in ["tuan","truoc","nam_truoc"] if c in x]]
    print("=====",mk); print(x.to_string())
