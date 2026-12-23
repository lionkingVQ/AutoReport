import pandas as pd, glob, numpy as np
R='../../../products/HA/Raw Data/'
END='2026-12-16'
a=pd.read_csv(R+'UA/Paid Ads/Cleaned/paid_ads_HA_all_cleaned.csv',low_memory=False)
a=a[(a.date>='2026-05-01')&(a.date<=END)&(a.type=='install')]
a['m']=a.date.str[:7]
ch={'apple search ads':'ASA','facebook ads':'Meta','google ads':'Google UAC','tiktok ads':'TikTok'}
a['ch']=a.channel.map(ch)
a['plat']=a.platform.map({'iOS':'iOS','Android':'Adr'})
# business metrics
bm=[]
for f in glob.glob(R+'Business Metrics/2026/HA_busMetrics_*_Q*_2026.csv'):
    p=f.split('busMetrics_')[1].split('_'); d=pd.read_csv(f); d['mk']=p[0]; d['plat']=p[1]; bm.append(d)
bm=pd.concat(bm); bm=bm[(bm.Date>='2026-05-01')&(bm.Date<=END)]; bm['m']=bm.Date.str[:7]
bm['IAPT']=bm['IAP'].fillna(0)+bm['Transfer'].fillna(0)
MK=['VN','TH','ID']
def agg(g):
    s=g[['spend','impression','click','conversion']].sum()
    return pd.Series({'spend_tr':s.spend/1e6,'inst':s.conversion,'click':s.click,'CTR':s.click/s.impression if s.impression else np.nan,'CR':s.conversion/s.click if s.click else np.nan,'CPI':s.spend/s.conversion if s.conversion else np.nan})
b=bm[bm.mk.isin(MK)&bm.plat.isin(['iOS','Adr'])].groupby(['mk','plat','m'])[['Re','IAPT','Số đơn','User tổng','User Ads','ME tổng','ME Ads Install']].sum()
b['CRpay']=b['Số đơn']/b['User tổng']; b['ARPPU']=b['IAPT']/b['Số đơn']; b['LTVp']=b['CRpay']*b['ARPPU']
b['CAC_BI']=b['ME tổng']/b['Số đơn']; b['LTV/CAC_BI']=b['Re']/b['ME tổng']
b['CPI_Ads_BI']=b['ME Ads Install']/b['User Ads']
b.to_csv('01_bi_mk_plat_month.csv')
# channel x market x plat x month
c=a[a.market.isin(MK)].groupby(['market','ch','plat','m']).apply(agg)
c=c.join(b[['CRpay','ARPPU','LTVp']].rename_axis(['market','plat','m']),on=['market','plat','m'])
c['CAC_proxy']=c['CPI']/c['CRpay']; c['LTV_CPI']=c['LTVp']/c['CPI']
c.to_csv('02_channel_mk_plat_month.csv')
# totals since May per market x channel x plat
t=a[a.market.isin(MK)].groupby(['market','ch','plat']).apply(agg)
bt=bm[bm.mk.isin(MK)&bm.plat.isin(['iOS','Adr'])].groupby(['mk','plat'])[['IAPT','Số đơn','User tổng','Re','ME tổng']].sum()
bt['CRpay']=bt['Số đơn']/bt['User tổng']; bt['ARPPU']=bt['IAPT']/bt['Số đơn']; bt['LTVp']=bt.CRpay*bt.ARPPU
t=t.join(bt[['CRpay','ARPPU','LTVp']].rename_axis(['market','plat']),on=['market','plat'])
t['CAC_proxy']=t.CPI/t.CRpay; t['LTV_CPI']=t.LTVp/t.CPI
t.to_csv('03_channel_total.csv')
pd.set_option('display.width',250); pd.set_option('display.float_format',lambda x:f'{x:,.3f}')
print(t); print(bt)
print(b[['CRpay','ARPPU','LTVp','CAC_BI','LTV/CAC_BI','CPI_Ads_BI','User Ads']])
