import pandas as pd
L,Y,OTH,cur,Ycur=1434,1088,102,1373,1088
y=377*1000/769/1000; m=0.212
rows=[]
for n,a,b,c,R in [("Lạc quan",.80,.10,.05,None),("Cơ sở",.60,.15,.15,None),("Xấu",.45,.15,.30,None)]:
    yb=L*a+Y*(1-c); mb=L*b+Y*c/2
    r1=yb*y+mb*m+OTH
    d=dict(kich_ban=n,vv_1nam=f"{a:.0%}",vv_thang=f"{b:.0%}",vv_bo=f"{1-a-b:.0%}",nam_giam=f"{c:.0%}",don_1nam=round(yb),nguoi_co_AI=round(yb),nam1=round(r1),vs=f"{r1/cur-1:+.0%}")
    for R in [.25,.5]:
        c2=cur+R*Ycur*.377; r2=r1+R*yb*y; d[f"nam2_{int(R*100)}"]=f"{round(r2)} ({r2/c2-1:+.0%})"
    rows.append(d)
s=pd.DataFrame(rows); print(s.to_string()); s.to_csv("06_bo_vinh_vien_kem_combo.csv",index=False,encoding="utf-8-sig")
print("cần % chuyển sang 1 năm (c=0):", (cur-OTH-Y*y)/(L*y))
