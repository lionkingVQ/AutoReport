import pandas as pd
L,Y,OTH=1434,1088,102e6
cur=1373e6
y_new=377*1000/769*1e3   # doanh thu/đơn 1 năm sau tăng
m_val=106e3*2.0           # gói tháng 200k = giá hiện tại; giá thực trả ~106k/lần × ~2 lần
rows=[]
for n,a,b,c in [("Lạc quan",.70,.10,.10),("Cơ sở",.50,.15,.25),("Xấu",.35,.15,.40)]:
    lost=1-a-b
    r=L*a*y_new+L*b*m_val+Y*(1-c)*y_new+Y*c/2*m_val+OTH
    rows.append(dict(kich_ban=n,vv_sang_1nam=f"{a:.0%}",vv_sang_1thang=f"{b:.0%}",vv_bo=f"{lost:.0%}",don_1nam_giam=f"{c:.0%}",don_1nam=round(L*a+Y*(1-c)),nguoi_goi_thang_moi=round(L*b+Y*c/2),dt_12thang_tr=round(r/1e6),so_voi=f"{r/cur-1:+.0%}"))
s=pd.DataFrame(rows); print(s.to_string()); s.to_csv("04_kich_ban_bo_vinh_vien.csv",index=False,encoding="utf-8-sig")
print("y_new",y_new,"m_val",m_val)
# breakeven: share of lifetime moving to 1Y needed (others leave, existing 1Y flat)
for c in [0,.25]:
    need=(cur-OTH-Y*(1-c)*y_new-Y*c/2*m_val)/(L*y_new); print("c",c,"need share to 1Y",round(need,2))
print("12x100k vs 1tr discount", 1-1000/2400, "sale 500k vs 100k months", 500/200)
