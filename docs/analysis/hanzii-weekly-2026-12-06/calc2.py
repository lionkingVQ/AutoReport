import pandas as pd,glob
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main/products/HA/Raw Data/"
MK=["VN","TH","ID","KR"]
B=pd.read_csv("04_bm_rows.csv")
g=pd.concat([pd.read_csv(f) for f in glob.glob(R+"UA/ASO/Play Console/GCS/PlayGCS_Installs_byCountry_Daily_202[56]-1[12].csv")]).rename(columns={"Date":"date"})
A={"tuan":("2026-12-06","2026-12-09"),"truoc":("2026-11-29","2026-12-05"),"nam_truoc":("2025-12-07","2025-12-13")}
res=[]
for mk in MK:
  for k,(a,b) in A.items():
    pl=g[(g.Country==mk)&(g.date>=a)&(g.date<=b)].set_index("date")["Daily Device Installs"]
    ad=B[(B.mk==mk)&(B.pl=="Adr")&(B.date>=a)&(B.date<=b)].set_index("date")["User Ads"]
    ai=B[(B.mk==mk)&(B.pl=="iOS")&(B.date>=a)&(B.date<=b)].set_index("date")["User Ads"]
    common=pl.index.intersection(ad.dropna().index)
    res.append(dict(mk=mk,k=k,play_day=pl.mean(),adsAdr_day=ad.mean(),adsiOS_day=ai.mean(),orgAdr_day=(pl[common]-ad[common]).mean(),n=len(common)))
d=pd.DataFrame(res).round(0); d.to_csv("06_android_org.csv",index=False,encoding="utf-8-sig"); print(d.to_string())
