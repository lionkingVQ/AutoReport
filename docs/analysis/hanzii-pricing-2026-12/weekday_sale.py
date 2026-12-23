import pandas as pd
R="products/HA/Raw Data/Business Metrics/Sales Package Structure/2026/HA_salesPkgMix_daily_2026.csv"
d=pd.read_csv(R).drop_duplicates(); d["Date"]=pd.to_datetime(d.Date); d=d[(d.Market=="VN")&(d.Date>="2026-10-27")&d.SKU.notna()].copy()
def g(r):
    k=str(r.SKU)
    if "pk_" in k: return "K"
    if r.SubDuration=="Lifetime": return "L"
    if "ai12" in k or r.SubDuration in("1Y","1Y_AI"): return "Y"
    return "K"
d["g"]=d.apply(g,axis=1)
d["kenh"]=d.SKU.map(lambda k:"AS" if k.startswith("net.") else "GP" if k.startswith("com.eup") else "CK")
o=d.pivot_table(index="Date",columns="g",values="Order number",aggfunc="sum",fill_value=0)
r=d.pivot_table(index="Date",columns="g",values="IAP Revenue",aggfunc="sum",fill_value=0)/1e6
x=o.add_prefix("o").join(r.add_prefix("r")); x["tot"]=r.sum(axis=1); x["wd"]=x.index.dayofweek
x["giaL"]=x.rL/x.oL*1000; x["giaY"]=x.rY/x.oY*1000
print(x.round(1).to_string())
print(d[d.Date>="2026-12-08"].pivot_table(index="Date",columns=["g","kenh"],values="Order number",aggfunc="sum",fill_value=0).to_string())
z=d[(d.Date>="2026-12-14")&d.g.isin(["L","Y"])].groupby(["Date","SKU"])[["Order number","IAP Revenue"]].sum(); z["gia"]=z["IAP Revenue"]/z["Order number"]; print(z.to_string())
sale=x.wd.isin([1,2])
for n,m in {"thuong 29/10-13/12":(~sale)&(x.index<"2026-12-14"),"thuong 1-13/12":(~sale)&(x.index>="2026-12-01")&(x.index<"2026-12-14"),"thuong 17-19/12":(~sale)&(x.index>="2026-12-17")&(x.index<="2026-12-19")}.items():
    y=x[m]; print(n,len(y),y.mean().round(1).to_dict(),"giaL",round(y.rL.sum()/max(y.oL.sum(),1)*1000),"giaY",round(y.rY.sum()/y.oY.sum()*1000),"median",round(y.tot.median(),1))
