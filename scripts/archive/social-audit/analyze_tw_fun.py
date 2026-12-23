import csv, statistics, sys, io
from collections import defaultdict

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def load_csv(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def safe_float(v):
    try: return float(v) if v else 0.0
    except: return 0.0

fb = load_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_tw.csv')
ig = load_csv('Raw Data/Social Data/Audited/audit_instagram_mazii_tw.csv')

# FUN DEEP DIVE
print("FUN CONTENT DEEP DIVE")
for channel_name, data, reach_key, share_key in [
    ('FB', fb, 'Total Reach', 'Share on Post'),
    ('IG', ig, 'Total Reach', 'Total Share')
]:
    print(f"\n--- {channel_name} Fun posts ({sum(1 for r in data if r.get('Pillar','')=='Fun')}) ---")
    fun_posts = [r for r in data if r.get('Pillar','') == 'Fun']
    for r in sorted(fun_posts, key=lambda x: safe_float(x[reach_key]), reverse=True):
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        shares = safe_float(r.get(share_key, 0))
        angle = r.get('Angle','')
        link = r.get('Link to Post','')
        month = r.get('Month','')
        pt = r.get('Post Type','')
        print(f"  R={reach:10,.0f} | ER={er:.4f} | S={shares:6.0f} | {angle:12s} | {month} | {pt:8s} | {link}")

# SALE DEEP DIVE
print("\n\nSALE DEEP DIVE")
for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    sale_posts = [r for r in data if r.get('Pillar','') == 'Sale']
    print(f"\n--- {channel_name} Sale posts ({len(sale_posts)}) ---")
    for r in sorted(sale_posts, key=lambda x: safe_float(x[reach_key]), reverse=True):
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        month = r.get('Month','')
        link = r.get('Link to Post','')
        pt = r.get('Post Type','')
        print(f"  R={reach:8,.0f} | ER={er:.4f} | {month} | {pt:8s} | {link}")

# CAMP DEEP DIVE
print("\n\nCAMP DEEP DIVE")
for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    camp_posts = [r for r in data if r.get('Pillar','') == 'Camp']
    print(f"\n--- {channel_name} Camp posts ({len(camp_posts)}) ---")
    for r in sorted(camp_posts, key=lambda x: safe_float(x[reach_key]), reverse=True):
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        month = r.get('Month','')
        link = r.get('Link to Post','')
        pt = r.get('Post Type','')
        angle = r.get('Angle','')
        print(f"  R={reach:8,.0f} | ER={er:.4f} | {month} | {pt:8s} | {angle:12s} | {link}")

# ENGAGE DEEP DIVE
print("\n\nENGAGE DEEP DIVE")
for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    engage_posts = [r for r in data if r.get('Pillar','') == 'Engage']
    print(f"\n--- {channel_name} Engage posts ({len(engage_posts)}) ---")
    for r in engage_posts:
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        month = r.get('Month','')
        link = r.get('Link to Post','')
        topic = r.get('Topic','')
        print(f"  R={reach:8,.0f} | ER={er:.4f} | {month} | {topic:15s} | {link}")

# Viral analysis (>100K reach)
print("\n\nVIRAL POSTS (>100K reach)")
for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    viral = [r for r in data if safe_float(r[reach_key]) > 100000]
    total_reach = sum(safe_float(r[reach_key]) for r in data)
    viral_reach = sum(safe_float(r[reach_key]) for r in viral)
    print(f"\n--- {channel_name}: {len(viral)} viral posts ({len(viral)/len(data)*100:.1f}%) = {viral_reach:,.0f} reach ({viral_reach/total_reach*100:.1f}% of total) ---")
    pillar_count = defaultdict(int)
    for r in viral:
        pillar_count[r.get('Pillar','')] += 1
    print(f"  Pillar breakdown: {dict(sorted(pillar_count.items(), key=lambda x:-x[1]))}")

# IG Save rate by pillar
print("\n\nIG SAVE RATE BY PILLAR")
ig_pillar_saves = defaultdict(lambda: {'saves':[], 'reach':[]})
for r in ig:
    p = r.get('Pillar','')
    ig_pillar_saves[p]['saves'].append(safe_float(r.get('Total Save',0)))
    ig_pillar_saves[p]['reach'].append(safe_float(r.get('Total Reach',0)))
for p, s in sorted(ig_pillar_saves.items(), key=lambda x: -sum(x[1]['saves'])):
    total_saves = sum(s['saves'])
    total_reach = sum(s['reach'])
    sr = total_saves/total_reach*100 if total_reach > 0 else 0
    print(f"  {p:12s} | saves={total_saves:8,.0f} | reach={total_reach:12,.0f} | save_rate={sr:.3f}%")

# IG View to Reach ratio
print("\n\nIG VIEW/REACH RATIO BY PILLAR")
ig_pillar_views = defaultdict(lambda: {'views':[], 'reach':[]})
for r in ig:
    p = r.get('Pillar','')
    ig_pillar_views[p]['views'].append(safe_float(r.get('Total View',0)))
    ig_pillar_views[p]['reach'].append(safe_float(r.get('Total Reach',0)))
for p, s in sorted(ig_pillar_views.items(), key=lambda x: -sum(x[1]['views'])):
    total_views = sum(s['views'])
    total_reach = sum(s['reach'])
    ratio = total_views/total_reach if total_reach > 0 else 0
    print(f"  {p:12s} | views={total_views:12,.0f} | reach={total_reach:12,.0f} | V/R={ratio:.2f}")
