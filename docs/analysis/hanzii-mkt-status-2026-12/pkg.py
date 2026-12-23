import pandas as pd, glob, re
pd.set_option("display.width",250)
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main"; P=R+"/products/HA/Raw Data/Business Metrics"
OUT=R+"/docs/analysis/hanzii-mkt-status-2026-12"
d=pd.concat([pd.read_csv(P+f"/Sales Package Structure/{y}/HA_salesPkgMix_daily_{y}.csv") for y in [2025,2026]]); d["Date"]=pd.to_datetime(d.Date)
def grp(r):
    s=str(r.SKU)
    if s.startswith("hanzii_pk_"): return "Vật phẩm"
    if s=="hanzii_ai12months": return "AI 1 năm"
    if r.SubType=="AI": return {"1Y_AI":"AI 1 năm","3M_AI":"AI 3 tháng","1M_AI":"AI 1 tháng"}.get(r.SubDuration,"AI khác")
    if s=="net.hanzii.sub12_50" or r.SubDuration=="1Y": return "Premium 1 năm"
    return {"Lifetime":"Premium Lifetime","3M":"Premium 3 tháng","1M":"Premium 1 tháng"}.get(r.SubDuration,"Premium khác")
d["g"]=d.apply(grp,axis=1)
print(d.Date.min(),d.Date.max())
# BM total orders
fs=glob.glob(P+"/202*/HA_busMetrics_*_Q*_202*.csv"); bm=[]
for f in sorted(fs):
    m=re.search(r"busMetrics_([A-Za-z]+)_(Adr|iOS|Web)_Q",f); x=pd.read_csv(f); x["mk"]=m.group(1); x["pl"]=m.group(2); bm.append(x)
B=pd.concat(bm); B["Date"]=pd.to_datetime(B.Date); B=B.sort_values("Date").drop_duplicates(["Date","mk","pl"],keep="last")
bo=B.groupby("Date")["Số đơn"].sum(min_count=1)
po=d.groupby("Date")["Order number"].sum()
c=pd.concat([bo,po],axis=1,keys=["bm","pkg"]).dropna(); c=c[c.index>="2025-10-01"]
print("BM vs pkg monthly"); print(c.groupby(c.index.to_period("M")).sum().assign(diff=lambda x:(x.pkg/x.bm-1)*100).round(1).to_string())
print("BM last date", bo.dropna().index.max())
pv=d.pivot_table(index="Date",columns="g",values="Order number",aggfunc="sum").fillna(0)
pv.to_csv(OUT+"/pkg_daily_groups.csv",encoding="utf-8-sig")
def per(a,b):
    x=pv[(pv.index>=a)&(pv.index<=b)].sum(); n=(pd.Timestamp(b)-pd.Timestamp(a)).days+1
    t=bo[(bo.index>=a)&(bo.index<=b)]
    return dict(days=n, don_bm=t.sum(), don_bm_d=t.sum()/n, LT=x.get("Premium Lifetime",0), Y1=x.get("Premium 1 năm",0), AI1Y=x.get("AI 1 năm",0), AI3M=x.get("AI 3 tháng",0), all_pkg=x.sum(),
                LT_share=x.get("Premium Lifetime",0)/(x.get("Premium Lifetime",0)+x.get("Premium 1 năm",0))*100,
                AI1Y_share=x.get("AI 1 năm",0)/(x.get("AI 1 năm",0)+x.get("AI 3 tháng",0))*100 if (x.get("AI 1 năm",0)+x.get("AI 3 tháng",0)) else None)
rows={"T10/2026":per("2026-10-01","2026-10-31"),"T11/2025":per("2025-11-01","2025-11-30"),"T11/2026":per("2026-11-01","2026-11-30"),
      "01–09/11/2026":per("2026-11-01","2026-11-09"),"01–09/12/2025":per("2025-12-01","2025-12-09"),"01–09/12/2026":per("2026-12-01","2026-12-09"),
      "01–08/11/2026":per("2026-11-01","2026-11-08"),"01–08/12/2025":per("2025-12-01","2025-12-08"),"01–08/12/2026":per("2026-12-01","2026-12-08")}
T=pd.DataFrame(rows).T; print(T.round(1).to_string()); T.round(2).to_csv(OUT+"/pkg_periods.csv",encoding="utf-8-sig")
# full group mix per period
for k,(a,b) in {"T10/2026":("2026-10-01","2026-10-31"),"T11/2025":("2025-11-01","2025-11-30"),"T11/2026":("2026-11-01","2026-11-30"),"01–09/12/2026":("2026-12-01","2026-12-09"),"01–09/12/2025":("2025-12-01","2025-12-09")}.items():
    x=pv[(pv.index>=a)&(pv.index<=b)].sum(); print(k,(x/x.sum()*100).round(1).to_dict())
# weekly Tue-Mon + YoY
WK=pd.date_range("2026-09-29","2026-12-08",freq="7D"); w=[]
for s in WK:
    e=min(s+pd.Timedelta(days=6),pd.Timestamp("2026-12-09")); n=(e-s).days+1
    cur=pv[(pv.index>=s)&(pv.index<=e)].sum(); ly=pv[(pv.index>=s-pd.Timedelta(days=364))&(pv.index<=e-pd.Timedelta(days=364))].sum()
    bc=bo[(bo.index>=s)&(bo.index<=e)]; bl=bo[(bo.index>=s-pd.Timedelta(days=364))&(bo.index<=e-pd.Timedelta(days=364))]
    f=lambda x,a,b: x.get(a,0)/(x.get(a,0)+x.get(b,0))*100 if (x.get(a,0)+x.get(b,0)) else None
    w.append(dict(tuan=f"{s:%d/%m}–{e:%d/%m}",ngay=n,don_d=bc.sum()/n,don_ly_d=bl.sum()/n,ngay_bm=bc.count(),yoy=(bc.sum()/bl.sum()-1)*100 if bl.sum() else None,
        LT=cur.get("Premium Lifetime",0),Y1=cur.get("Premium 1 năm",0),LT_sh=f(cur,"Premium Lifetime","Premium 1 năm"),LT_sh_ly=f(ly,"Premium Lifetime","Premium 1 năm"),
        AI1Y=cur.get("AI 1 năm",0),AI3M=cur.get("AI 3 tháng",0),AI_sh=f(cur,"AI 1 năm","AI 3 tháng"),AI_sh_ly=f(ly,"AI 1 năm","AI 3 tháng"),pkg_d=cur.sum()/n))
W=pd.DataFrame(w); W["wow"]=W.don_d.pct_change()*100; print(W.round(1).to_string()); W.round(2).to_csv(OUT+"/pkg_weekly.csv",index=False,encoding="utf-8-sig")
print("AI LY", pv[(pv.index>="2025-10-01")][["AI 1 năm","AI 3 tháng"]].resample("MS").sum() if "AI 3 tháng" in pv else "")
