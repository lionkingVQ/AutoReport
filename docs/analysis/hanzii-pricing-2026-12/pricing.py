import pandas as pd, glob
R="C:/Claude - Hanzii/eUp-Marketing-Agents-main/products/HA/Raw Data/Business Metrics/"
d=pd.concat([pd.read_csv(f) for f in glob.glob(R+"Sales Package Structure/*/HA_salesPkgMix_daily_*.csv")]).drop_duplicates()
d["Date"]=pd.to_datetime(d.Date)
def grp(r):
    s=str(r.SKU)
    if "pk_" in s: return "Vật phẩm"
    if r.SubDuration=="Lifetime": return "Lifetime"
    if "ai12" in s or r.SubDuration=="1Y_AI": return "AI 1Y"
    if r.SubDuration=="1Y": return "VIP 1Y"
    return "Khác"
d["g"]=d.apply(grp,axis=1); v=d[d.Market=="VN"]; M=v.Date.dt.to_period("M")
mo=v.pivot_table(index=M,columns="g",values="Order number",aggfunc="sum").fillna(0)
mr=v.pivot_table(index=M,columns="g",values="IAP Revenue",aggfunc="sum").fillna(0)
mo.to_csv("01_vn_orders_monthly.csv",encoding="utf-8-sig"); (mr/1e6).round(1).to_csv("02_vn_rev_monthly_trieu.csv",encoding="utf-8-sig")
base_o=mo.loc[["2026-10","2026-11"]].mean(); base_r=mr.loc[["2026-10","2026-11"]].mean()
arpo=base_r/base_o
print(pd.DataFrame({"don":base_o.round(0),"dt_tr":(base_r/1e6).round(0),"arpo_k":(arpo/1e3).round(0)}))
up_L=1949/1199; up_Y=850/769
tot0=base_r.sum()
rows=[]
for name,dropL,mv,dropY in [("Lạc quan",0.30,0.50,0.00),("Cơ sở",0.50,0.33,0.05),("Xấu",0.65,0.25,0.10)]:
    L=base_o["Lifetime"]*(1-dropL); moved=base_o["Lifetime"]*dropL*mv
    Y=(base_o["VIP 1Y"]*(1-dropY)+base_o["AI 1Y"]*(1-dropY)+moved)
    rL=L*arpo["Lifetime"]*up_L; rY=Y*arpo["VIP 1Y"]*up_Y
    other=base_r["Khác"]+base_r.get("Vật phẩm",0)
    tot=rL+rY+other
    rows.append(dict(kich_ban=name,lifetime_giam=f"{dropL:.0%}",chuyen_sang_1nam=f"{mv:.0%}",don_lifetime=round(L),don_combo_1nam=round(Y),dt_lifetime_tr=round(rL/1e6),dt_1nam_tr=round(rY/1e6),tong_tr=round(tot/1e6),so_voi_hien_tai=f"{tot/tot0-1:+.0%}",user_co_AI=round(Y)))
s=pd.DataFrame(rows); s.to_csv("03_kich_ban.csv",index=False,encoding="utf-8-sig"); print(s.to_string()); print("base total",round(tot0/1e6), "AI users now", round(base_o["AI 1Y"]))
print("breakeven lifetime drop no shift", 1-1/up_L)
# breakeven with 1/3 shift
import numpy as np
for mv in [0,0.25,0.33,0.5]:
    f=lambda x: base_o["Lifetime"]*(1-x)*arpo["Lifetime"]*up_L + base_o["Lifetime"]*x*mv*arpo["VIP 1Y"]*up_Y - base_r["Lifetime"]
    xs=np.linspace(0,1,10001); print(mv, round(xs[np.argmin(abs(np.array([f(x) for x in xs])))],3))
