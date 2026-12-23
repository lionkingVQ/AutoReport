import glob,re,os,pandas as pd
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main/products/HA/Raw Data/"
MK=["VN","TH","ID","KR"]
W={"tuan":("2026-12-06","2026-12-12"),"truoc":("2026-11-29","2026-12-05"),"nam_truoc":("2025-12-07","2025-12-13")}
def cut(df,k,col="date",end=None):
    a,b=W[k]; 
    if end: b=min(b,end)
    return df[(df[col]>=a)&(df[col]<=b)]
out=[]
# PAID
p=pd.read_csv(R+"UA/Paid Ads/Cleaned/paid_ads_HA_all_cleaned.csv")
p=p[p.type=="install"] if False else p
for k in W:
    x=cut(p,k).groupby(["market","channel"])[["spend","conversion","impression","click"]].sum().reset_index()
    for _,r in x.iterrows():
        if r.market in MK: out.append(dict(nhom="paid",k=k,mk=r.market,ch=r.channel,spend=r.spend,inst=r.conversion))
paid=pd.DataFrame(out); paid.to_csv("01_paid.csv",index=False,encoding="utf-8-sig")
pv=paid.pivot_table(index=["mk","ch"],columns="k",values=["spend","inst"],aggfunc="sum").round(0)
print(pv.to_string())
# ASC iOS organic installs by source
rows=[]
for s in ["StoreSearch","Browse","AppReferrer","WebReferrer"]:
    fs=sorted(glob.glob(R+f"UA/ASO/App Store Connect/Install/Install_iOS_{s}_api_*.csv"),key=os.path.getmtime)
    d=pd.concat([pd.read_csv(f) for f in fs]).drop_duplicates("Date",keep="last").rename(columns={"Date":"date"})
    print(s,d.date.max(), d.dropna(subset=["VN"]).date.max())
    for k in W:
        x=cut(d,k)
        for m in MK:
            if m in x: rows.append(dict(k=k,mk=m,src=s,v=x[m].sum(min_count=1),n=x[m].notna().sum()))
asc=pd.DataFrame(rows); asc.to_csv("02_asc_install.csv",index=False,encoding="utf-8-sig")
print(asc.pivot_table(index=["mk","src"],columns="k",values=["v","n"]).to_string())
# Play by country
fs=glob.glob(R+"UA/ASO/Play Console/GCS/PlayGCS_Installs_byCountry_Daily_202[56]-1[12].csv")
g=pd.concat([pd.read_csv(f) for f in fs]).rename(columns={"Date":"date"}); print("play max",g.date.max())
rows=[]
for k in W:
    x=cut(g,k)
    for m in MK:
        y=x[x.Country==m]; rows.append(dict(k=k,mk=m,inst=y["Daily Device Installs"].sum(),n=y.date.nunique(),days=sorted(y.date.unique())[-1] if len(y) else None))
play=pd.DataFrame(rows); play.to_csv("03_play.csv",index=False,encoding="utf-8-sig"); print(play.to_string())
# BusMetrics
bs=[]
for f in glob.glob(R+"Business Metrics/202[56]/HA_busMetrics_*_Q4_202[56].csv"):
    m=re.search(r"busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q",f)
    if m.group(1) in MK: x=pd.read_csv(f); x["mk"],x["pl"]=m.groups(); bs.append(x)
B=pd.concat(bs).rename(columns={"Date":"date"}); B["date"]=B.date.str[:10]
B=B.drop_duplicates(["date","mk","pl"],keep="last")
ok=B[B["User tổng"].fillna(0)>0].groupby("mk").date.max(); print("BM user max",ok.to_dict(), "Re max", B[B.Re.notna()].groupby("mk").date.max().to_dict())
B.to_csv("04_bm_rows.csv",index=False,encoding="utf-8-sig")
