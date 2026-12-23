import glob,os,pandas as pd,numpy as np
R=r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data"
OUTD=r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\docs\analysis\hanzii-asa-aso-2026-05-11"
a=pd.read_csv(sorted(glob.glob(R+r"\UA\Paid Ads\Cleaned\asa_campaign_daily_usd_HA_2025-01-01_2026-11-2*.csv"))[-1],parse_dates=["date"])
END=pd.Timestamp("2026-11-27")
A=R+r"\UA\ASO\App Store Connect"
def b(m,s,mk):
    ps=[pd.read_csv(f,parse_dates=["Date"]).set_index("Date") for f in glob.glob(os.path.join(A,m,f"{m}_iOS_{s}_api_*.csv"))]
    x=pd.concat([p[mk] for p in ps if mk in p],axis=1).max(axis=1).sort_index(); return x.where(x>0)
EP={"VN":[("2026-05-09","Thêm 43 keyword + tăng bid (Competitor, Discovery Broad)"),("2026-05-17","Nâng CPA goal Discovery Broad 0,45→0,5$ (17–21/05) + chỉnh Competitor"),
 ("2026-06-19","Discovery Broad: đổi chiến lược bid + tăng budget"),("2026-07-16","Đổi chiến lược bid cả 2 campaign chính"),("2026-07-29","Tắt 2 campaign chính 29–31/07"),
 ("2026-08-25","Dọn keyword (bớt 23, thêm 11) + tăng bid 25–26/08"),("2026-09-19","Giảm budget Discovery Broad 148→~98$/ngày + đổi ad/CPP 21/09"),
 ("2026-10-02","Tái cấu trúc: tạo Discovery Exact, giảm budget Broad & Competitor (02–09/10)"),("2026-10-16","Chuyển sang campaign mới _16/10 + Exact_19/10, tắt Broad cũ 19/10"),
 ("2026-10-25","Tăng budget + bid các campaign mới (25–26/10)"),("2026-11-10","Thêm negative + tăng bid nhỏ (10–20/11)")],
 "TH":[("2026-05-13","Thêm keyword + tăng bid Competitor/Discovery (13–22/05)"),("2026-05-29","Giảm bid 21 keyword + hạ CPA goal"),("2026-06-01","Tắt campaign Brand"),
 ("2026-06-18","Thêm 30 keyword + tăng bid (18–24/06)"),("2026-07-16","Đổi chiến lược bid"),("2026-07-29","Tắt 2 campaign 29–31/07"),
 ("2026-10-07","Bớt keyword Discovery (07/10) rồi chuyển sang campaign mới _16/10"),("2026-11-11","Thay bằng MaxConv_11.11 + Exact_11.11"),("2026-11-17","Thêm ~180 negative + tăng budget MaxConv, tăng bid Exact (17–20/11)")]}
W=14; rows=[]
for mk,eps in EP.items():
    m=a[a.market==mk].groupby("date")[["spend","installs","totalNewDownloads","impressions","taps"]].sum().reindex(pd.date_range("2025-01-01",END)).fillna(0)
    org=b("Install","StoreSearch",mk)
    br=a[(a.market==mk)&(a.loai_campaign=="Brand")].groupby("date").spend.sum()
    for ds,desc in eps:
        d=pd.Timestamp(ds); p0,p1,q0=d-pd.Timedelta(days=W),d-pd.Timedelta(days=1),d+pd.Timedelta(days=1); q1=min(d+pd.Timedelta(days=W),END); n=(q1-q0).days+1
        P,Q=m.loc[p0:p1].sum()/W,m.loc[q0:q1].sum()/n
        o=pd.DateOffset(years=1); PL,QL=m.loc[p0-o:p1-o].sum()/W,m.loc[q0-o:q1-o].sum()/n
        cpa=lambda x:x.spend/x.installs if x.installs else np.nan
        r=dict(mk=mk,date=ds,change=desc,ngay_sau=n,spend_pre=P.spend,spend_post=Q.spend,inst_pre=P.installs,inst_post=Q.installs,cpa_pre=cpa(P),cpa_post=cpa(Q),
               d_inst=Q.installs/P.installs-1,d_cpa=cpa(Q)/cpa(P)-1,d_spend=Q.spend/P.spend-1,
               ly_d_inst=QL.installs/PL.installs-1 if PL.installs else np.nan,ly_d_cpa=cpa(QL)/cpa(PL)-1 if PL.installs and QL.installs else np.nan,
               cpa_new_pre=P.spend/P.totalNewDownloads if P.totalNewDownloads else np.nan,cpa_new_post=Q.spend/Q.totalNewDownloads if Q.totalNewDownloads else np.nan,
               ttr_pre=P.taps/P.impressions,ttr_post=Q.taps/Q.impressions,
               org_pre=org.loc[p0:p1].mean() if org.loc[p0:p1].count()>=5 else np.nan,org_post=org.loc[q0:q1].mean() if org.loc[q0:q1].count()>=5 else np.nan)
        r["mcpa"]=(Q.spend-P.spend)/(Q.installs-P.installs) if abs(Q.installs-P.installs)>3 else np.nan  # chi phí cận biên
        rows.append(r)
E=pd.DataFrame(rows); E.to_csv(os.path.join(OUTD,"11_asa_change_episodes.csv"),index=False,encoding="utf-8-sig",float_format="%.3f")
pd.set_option("display.width",300); pd.set_option("display.max_colwidth",50)
s=E.drop(columns="change").round(3).to_string()
th=a[(a.market=="TH")&(a.loai_campaign=="Brand")&(a.date>="2026-05-25")&(a.date<="2026-07-10")].groupby("date")[["spend","installs"]].sum()
thb=a[(a.market=="TH")&(a.loai_campaign=="Brand")&(a.date>="2026-06-15")].spend.sum()
open("ep.txt","w",encoding="utf-8").write(s+"\n"+th.round(2).to_string()+f"\nTH brand spend after 15/06: {thb}\n")
