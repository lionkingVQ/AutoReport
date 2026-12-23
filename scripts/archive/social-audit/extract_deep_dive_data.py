import pandas as pd
import json
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

df = pd.read_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_vn.csv', encoding='utf-8')

def parse_vn(s):
    if pd.isna(s): return None
    s = str(s).strip().replace('%','').replace(' ','')
    if s == '' or s == 'nan': return None
    s = s.replace('.','').replace(',','.')
    try: return float(s)
    except: return None

df['reach'] = df['Total Reach'].apply(parse_vn)
df['er'] = df['ER'].apply(parse_vn)

def get_q(m):
    if m in [7,8,9]: return 'Q3/2025'
    elif m in [10,11,12]: return 'Q4/2025'
    elif m in [1,2,3]: return 'Q1/2026'

df['q'] = df['Month'].apply(get_q)
data = {}

# Monthly
monthly = []
for m in sorted(df['Month'].unique()):
    sub = df[df['Month']==m]
    eng_pct = round(len(sub[sub['Pillar']=='Engage'])/len(sub)*100,1)
    monthly.append({'month':int(m),'posts':len(sub),'avg_reach':round(sub['reach'].mean()),'avg_er':round(sub['er'].mean(),2),'total_reach':round(sub['reach'].sum()),'engage_pct':eng_pct})
data['monthly'] = monthly

# Quarterly
quarterly = []
for q in ['Q3/2025','Q4/2025','Q1/2026']:
    sub = df[df['q']==q]
    quarterly.append({'quarter':q,'posts':len(sub),'avg_reach':round(sub['reach'].mean()),'avg_er':round(sub['er'].mean(),2),'total_reach':round(sub['reach'].sum())})
data['quarterly'] = quarterly

data['pillar_vs_target'] = [
    {'group':'Awareness','target':60,'actual':65},
    {'group':'Engagement','target':25,'actual':7.3},
    {'group':'Campaign','target':10,'actual':8.1},
    {'group':'Sale','target':5,'actual':10.5}
]

# Pillars
pillars = []
for p in ['Fun','Useful','Sale','Camp','Engage','Product','Other','News jp']:
    sub = df[df['Pillar']==p]
    if len(sub)==0: continue
    cr = round(sub['Comment on Post'].sum()/sub['reach'].sum()*100,3) if sub['reach'].sum()>0 else 0
    sr = round(sub['Share on Post'].sum()/sub['reach'].sum()*100,3) if sub['reach'].sum()>0 else 0
    pillars.append({'name':p,'count':len(sub),'pct':round(len(sub)/len(df)*100,1),'avg_reach':round(sub['reach'].mean()),'med_reach':round(sub['reach'].median()),'avg_er':round(sub['er'].mean(),2),'total_reach':round(sub['reach'].sum()),'comments':int(sub['Comment on Post'].sum()),'shares':int(sub['Share on Post'].sum()),'comm_rate':cr,'share_rate':sr})
data['pillars'] = pillars

# Pillar quarterly
pq = []
for p in ['Fun','Useful','Sale','Camp','Engage','Product']:
    for q in ['Q3/2025','Q4/2025','Q1/2026']:
        sub = df[(df['Pillar']==p)&(df['q']==q)]
        if len(sub)>0:
            pq.append({'pillar':p,'quarter':q,'count':len(sub),'pct':round(len(sub)/len(df[df['q']==q])*100,1),'avg_er':round(sub['er'].mean(),2),'avg_reach':round(sub['reach'].mean())})
data['pillar_quarterly'] = pq

# Topics
topics = []
for p in ['Fun','Useful','Engage','Camp','Sale','Product']:
    sub = df[df['Pillar']==p]
    for t in sub['Topic'].unique():
        st = sub[sub['Topic']==t]
        topics.append({'pillar':p,'topic':t,'count':len(st),'avg_reach':round(st['reach'].mean()),'avg_er':round(st['er'].mean(),2),'total_reach':round(st['reach'].sum()),'shares':int(st['Share on Post'].sum()),'comments':int(st['Comment on Post'].sum())})
data['topics'] = topics

# Pillar mix monthly
pmix = []
for m in sorted(df['Month'].unique()):
    sub = df[df['Month']==m]
    for p in ['Fun','Useful','Sale','Camp','Engage','Product','Other']:
        ps = sub[sub['Pillar']==p]
        if len(ps)>0:
            pmix.append({'month':int(m),'pillar':p,'count':len(ps),'pct':round(len(ps)/len(sub)*100,1)})
data['pillar_mix_monthly'] = pmix

# Fun angles
fun = df[df['Pillar']=='Fun']
angles = []
for a in fun['Angle'].value_counts().index:
    sub = fun[fun['Angle']==a]
    if len(sub)<3: continue
    v10 = int((sub['reach']>10000).sum())
    v100 = int((sub['reach']>100000).sum())
    angles.append({'angle':a,'count':len(sub),'avg_reach':round(sub['reach'].mean()),'med_reach':round(sub['reach'].median()),'avg_er':round(sub['er'].mean(),2),'pct_fun_reach':round(sub['reach'].sum()/fun['reach'].sum()*100,1),'total_reach':round(sub['reach'].sum()),'viral_10k':v10,'viral_100k':v100,'viral_rate':round(v10/len(sub)*100)})
angles.sort(key=lambda x:x['avg_reach'],reverse=True)
data['fun_angles'] = angles

# ER decay
decay = {}
for angle in ['troll ngôn ngữ','troll bản thân','quirky things','inspire','e. minigame','động vật','topic listing']:
    sub = df[df['Angle']==angle]
    if len(sub)<5: continue
    vals = []
    for q in ['Q3/2025','Q4/2025','Q1/2026']:
        sq = sub[sub['q']==q]
        if len(sq)>0:
            vals.append({'quarter':q,'avg_er':round(sq['er'].mean(),2),'count':len(sq),'avg_reach':round(sq['reach'].mean())})
    if len(vals)>=2:
        decay[angle] = vals
data['er_decay'] = decay

# Top 20 posts
top20 = df.nlargest(20,'reach')
table_data = []
for _,r in top20.iterrows():
    table_data.append({'content':str(r['Content'])[:80],'month':int(r['Month']),'pillar':r['Pillar'],'topic':r['Topic'],'angle':str(r['Angle']),'reach':int(r['reach']),'er':float(r['er']),'comments':int(r['Comment on Post']),'shares':int(r['Share on Post']),'link':str(r['Link to Post']),'type':str(r['Post Type'])})
data['top_posts'] = table_data

# Bottom 20 posts
df['composite'] = df['reach']*df['er']
bot20 = df.nsmallest(20,'composite')
btable = []
for _,r in bot20.iterrows():
    btable.append({'content':str(r['Content'])[:80],'month':int(r['Month']),'pillar':r['Pillar'],'topic':str(r['Topic']),'angle':str(r['Angle']),'reach':int(r['reach']),'er':float(r['er']),'comments':int(r['Comment on Post']),'shares':int(r['Share on Post']),'link':str(r['Link to Post']),'type':str(r['Post Type'])})
data['bottom_posts'] = btable

# Summary
data['summary'] = {
    'total_posts':len(df),
    'total_reach':int(df['reach'].sum()),
    'avg_er':round(df['er'].mean(),2),
    'med_reach':int(df['reach'].median()),
    'total_comments':int(df['Comment on Post'].sum()),
    'total_shares':int(df['Share on Post'].sum()),
    'total_reactions':int(df['Reaction'].sum())
}

with open('Reports/Visual/deep-dive-data.json','w',encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False)

print('OK - keys:', list(data.keys()))
print('Top posts:', len(data['top_posts']))
print('Fun angles:', len(data['fun_angles']))
print('Decay angles:', list(data['er_decay'].keys()))
