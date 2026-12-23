import pandas as pd
cur=1373; Ycur=1088
A=[("Lạc quan",1630,1304),("Cơ sở",1335,1271),("Xấu",1100,1213)]
B=[("Lạc quan",1116,1983),("Cơ sở",928,1533),("Xấu",760,1155)]
yC=0.377; yA=377*850/769/1000; yB=377*1000/769/1000
rows=[]
for (n,a,ya),(_,b,yb) in zip(A,B):
    for R in [0,.25,.5]:
        c2=cur+R*Ycur*yC; a2=a+R*ya*yA; b2=b+R*yb*yB
        rows.append(dict(kich_ban=n,gia_han=f"{R:.0%}",hien_tai_nam2=round(c2),A_nam2=round(a2),B_nam2=round(b2),A_vs=f"{a2/c2-1:+.0%}",B_vs=f"{b2/c2-1:+.0%}"))
s=pd.DataFrame(rows); print(s.to_string()); s.to_csv("05_so_sanh_2_phuong_an.csv",index=False,encoding="utf-8-sig")
