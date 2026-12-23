import csv, statistics, json
from collections import defaultdict

def load_csv(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def safe_float(v):
    try: return float(v) if v else 0.0
    except: return 0.0

# Load data
fb = load_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_tw.csv')
ig = load_csv('Raw Data/Social Data/Audited/audit_instagram_mazii_tw.csv')

print(f"FB: {len(fb)} posts, IG: {len(ig)} posts")

def analyze_channel(data, channel, reach_key='Total Reach', er_key='Engagement Rate'):
    print(f"\n{'='*60}")
    print(f"=== {channel} ===")
    print(f"{'='*60}")

    # Determine metric keys based on channel
    if channel == 'FB':
        share_key = 'Share on Post'
        comment_key = 'Comment on Post'
        reaction_key = 'Total Reaction'
        like_key = 'Like on Post'
    else:  # IG
        share_key = 'Total Share'
        comment_key = 'Total Comment'
        reaction_key = 'Total Interaction'
        like_key = 'Total Like'

    total_reach = sum(safe_float(r[reach_key]) for r in data)
    all_er = [safe_float(r[er_key]) for r in data]
    avg_er = statistics.mean(all_er) if all_er else 0
    all_reach = [safe_float(r[reach_key]) for r in data]
    med_reach = statistics.median(all_reach) if all_reach else 0
    avg_reach = statistics.mean(all_reach) if all_reach else 0

    print(f"Total Reach: {total_reach:,.0f}")
    print(f"Avg Reach: {avg_reach:,.0f}, Median Reach: {med_reach:,.0f}")
    print(f"Avg ER: {avg_er:.4f} ({avg_er*100:.2f}%)")

    # Post Types
    print(f"\n--- Post Types ---")
    pt = defaultdict(int)
    for r in data:
        pt[r.get('Post Type', '?')] += 1
    for k, v in sorted(pt.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v} ({v/len(data)*100:.1f}%)")

    # Confidence
    print(f"\n--- Confidence ---")
    conf = defaultdict(int)
    for r in data:
        conf[r.get('Confidence', '?')] += 1
    for k, v in sorted(conf.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v} ({v/len(data)*100:.1f}%)")

    # Pillar stats
    print(f"\n--- Pillar Stats ---")
    ps = defaultdict(lambda: {'n':0, 'reach':[], 'er':[], 'shares':[], 'comments':[]})
    for r in data:
        p = r.get('Pillar', '?')
        ps[p]['n'] += 1
        ps[p]['reach'].append(safe_float(r[reach_key]))
        ps[p]['er'].append(safe_float(r[er_key]))
        ps[p]['shares'].append(safe_float(r.get(share_key, 0)))
        ps[p]['comments'].append(safe_float(r.get(comment_key, 0)))

    print(f"{'Pillar':12s} | {'N':>4s} | {'%':>5s} | {'AvgReach':>10s} | {'MedReach':>10s} | {'AvgER':>8s} | {'TotReach':>12s} | {'AvgShare':>8s} | {'ShareRate':>9s}")
    for p, s in sorted(ps.items(), key=lambda x: -x[1]['n']):
        ar = statistics.mean(s['reach'])
        mr = statistics.median(s['reach'])
        ae = statistics.mean(s['er'])
        tr = sum(s['reach'])
        ash = statistics.mean(s['shares'])
        sr = ash/ar*100 if ar > 0 else 0
        print(f"{p:12s} | {s['n']:4d} | {s['n']/len(data)*100:5.1f} | {ar:10,.0f} | {mr:10,.0f} | {ae:8.4f} | {tr:12,.0f} | {ash:8.1f} | {sr:9.3f}%")

    # Topic stats
    print(f"\n--- Topic Stats ---")
    ts = defaultdict(lambda: {'n':0, 'reach':[], 'er':[], 'shares':[], 'comments':[]})
    for r in data:
        t = r.get('Topic', '?')
        ts[t]['n'] += 1
        ts[t]['reach'].append(safe_float(r[reach_key]))
        ts[t]['er'].append(safe_float(r[er_key]))
        ts[t]['shares'].append(safe_float(r.get(share_key, 0)))
        ts[t]['comments'].append(safe_float(r.get(comment_key, 0)))

    print(f"{'Topic':20s} | {'N':>4s} | {'%':>5s} | {'AvgReach':>10s} | {'MedReach':>10s} | {'AvgER':>8s} | {'TotReach':>12s} | {'AvgShare':>8s} | {'ShareRate':>9s}")
    for t, s in sorted(ts.items(), key=lambda x: -x[1]['n']):
        ar = statistics.mean(s['reach'])
        mr = statistics.median(s['reach'])
        ae = statistics.mean(s['er'])
        tr = sum(s['reach'])
        ash = statistics.mean(s['shares'])
        sr = ash/ar*100 if ar > 0 else 0
        print(f"{t:20s} | {s['n']:4d} | {s['n']/len(data)*100:5.1f} | {ar:10,.0f} | {mr:10,.0f} | {ae:8.4f} | {tr:12,.0f} | {ash:8.1f} | {sr:9.3f}%")

    # Angle stats
    print(f"\n--- Angle Stats ---")
    ans = defaultdict(lambda: {'n':0, 'reach':[], 'er':[], 'shares':[]})
    for r in data:
        a = r.get('Angle', '?')
        ans[a]['n'] += 1
        ans[a]['reach'].append(safe_float(r[reach_key]))
        ans[a]['er'].append(safe_float(r[er_key]))
        ans[a]['shares'].append(safe_float(r.get(share_key, 0)))

    for a, s in sorted(ans.items(), key=lambda x: -x[1]['n']):
        ar = statistics.mean(s['reach'])
        ae = statistics.mean(s['er'])
        ash = statistics.mean(s['shares'])
        sr = ash/ar*100 if ar > 0 else 0
        print(f"  {a:20s} | {s['n']:4d} ({s['n']/len(data)*100:5.1f}%) | avgR={ar:10,.0f} | avgER={ae:.4f} | shareR={sr:.3f}%")

    # Monthly trends
    print(f"\n--- Monthly Trends ---")
    ms = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
    for r in data:
        m = r.get('Month', '?')
        ms[m]['n'] += 1
        ms[m]['reach'].append(safe_float(r[reach_key]))
        ms[m]['er'].append(safe_float(r[er_key]))

    for m, s in sorted(ms.items()):
        ar = statistics.mean(s['reach'])
        tr = sum(s['reach'])
        ae = statistics.mean(s['er'])
        print(f"  {m} | {s['n']:3d} posts | avgR={ar:10,.0f} | totR={tr:12,.0f} | avgER={ae:.4f}")

    # Pillar x Month (time series)
    print(f"\n--- Pillar x Month ---")
    pm = defaultdict(lambda: defaultdict(lambda: {'n':0, 'reach':[], 'er':[]}))
    for r in data:
        p = r.get('Pillar', '?')
        m = r.get('Month', '?')
        pm[p][m]['n'] += 1
        pm[p][m]['reach'].append(safe_float(r[reach_key]))
        pm[p][m]['er'].append(safe_float(r[er_key]))

    all_months = sorted(set(r.get('Month','?') for r in data))
    header = f"{'Pillar':12s}"
    for m in all_months:
        header += f" | {m[-2:]}"
    print(header)

    for p in sorted(ps.keys()):
        row_n = f"{p:12s}"
        row_r = f"{'':12s}"
        for m in all_months:
            d = pm[p][m]
            if d['n'] > 0:
                row_n += f" | {d['n']:2d}"
            else:
                row_n += f" |  -"
        print(row_n)

    # Top 10 posts by reach
    print(f"\n--- Top 10 Posts by Reach ---")
    sorted_data = sorted(data, key=lambda x: safe_float(x[reach_key]), reverse=True)
    for i, r in enumerate(sorted_data[:10]):
        reach = safe_float(r[reach_key])
        er = safe_float(r[er_key])
        print(f"  #{i+1} | R={reach:10,.0f} | ER={er:.4f} | {r.get('Pillar','?'):8s} | {r.get('Topic','?'):15s} | {r.get('Angle','?'):12s} | {r.get('Link to Post','')[:60]}")

    # Bottom 10 posts by reach
    print(f"\n--- Bottom 10 Posts by Reach ---")
    sorted_data_asc = sorted(data, key=lambda x: safe_float(x[reach_key]))
    for i, r in enumerate(sorted_data_asc[:10]):
        reach = safe_float(r[reach_key])
        er = safe_float(r[er_key])
        print(f"  #{i+1} | R={reach:10,.0f} | ER={er:.4f} | {r.get('Pillar','?'):8s} | {r.get('Topic','?'):15s} | {r.get('Angle','?'):12s} | {r.get('Link to Post','')[:60]}")

    # Fun vs Useful comparison
    print(f"\n--- Fun vs Useful Head-to-Head ---")
    for pillar_name in ['Fun', 'Useful']:
        pd = ps.get(pillar_name, {'n':0, 'reach':[], 'er':[], 'shares':[], 'comments':[]})
        if pd['n'] > 0:
            ar = statistics.mean(pd['reach'])
            mr = statistics.median(pd['reach'])
            ae = statistics.mean(pd['er'])
            ash = statistics.mean(pd['shares'])
            tr = sum(pd['reach'])
            pct_reach = tr/total_reach*100
            print(f"  {pillar_name}: {pd['n']} posts ({pd['n']/len(data)*100:.1f}%) | avg_r={ar:,.0f} | med_r={mr:,.0f} | avg_er={ae:.4f} | total_r={tr:,.0f} ({pct_reach:.1f}% reach) | avg_share={ash:.1f}")

    # Topic x Angle cross-tab
    print(f"\n--- Topic x Angle (count) ---")
    ta = defaultdict(lambda: defaultdict(int))
    for r in data:
        t = r.get('Topic', '?')
        a = r.get('Angle', '?')
        ta[t][a] += 1
    all_angles = sorted(set(r.get('Angle','?') for r in data))
    header = f"{'Topic':20s}"
    for a in all_angles:
        header += f" | {a[:8]:>8s}"
    print(header)
    for t in sorted(ta.keys()):
        row = f"{t:20s}"
        for a in all_angles:
            row += f" | {ta[t][a]:8d}"
        print(row)

analyze_channel(fb, 'FB')
analyze_channel(ig, 'IG')

# Cross-channel comparison
print(f"\n{'='*60}")
print("=== CROSS-CHANNEL COMPARISON ===")
print(f"{'='*60}")

# Same pillar comparison
fb_pillars = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
ig_pillars = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
for r in fb:
    p = r.get('Pillar','?')
    fb_pillars[p]['n'] += 1
    fb_pillars[p]['reach'].append(safe_float(r['Total Reach']))
    fb_pillars[p]['er'].append(safe_float(r['Engagement Rate']))
for r in ig:
    p = r.get('Pillar','?')
    ig_pillars[p]['n'] += 1
    ig_pillars[p]['reach'].append(safe_float(r['Total Reach']))
    ig_pillars[p]['er'].append(safe_float(r['Engagement Rate']))

all_pillars = sorted(set(list(fb_pillars.keys()) + list(ig_pillars.keys())))
print(f"{'Pillar':12s} | {'FB_N':>5s} | {'FB_AvgR':>10s} | {'FB_AvgER':>8s} | {'IG_N':>5s} | {'IG_AvgR':>10s} | {'IG_AvgER':>8s}")
for p in all_pillars:
    fb_n = fb_pillars[p]['n']
    fb_ar = statistics.mean(fb_pillars[p]['reach']) if fb_n > 0 else 0
    fb_ae = statistics.mean(fb_pillars[p]['er']) if fb_n > 0 else 0
    ig_n = ig_pillars[p]['n']
    ig_ar = statistics.mean(ig_pillars[p]['reach']) if ig_n > 0 else 0
    ig_ae = statistics.mean(ig_pillars[p]['er']) if ig_n > 0 else 0
    print(f"{p:12s} | {fb_n:5d} | {fb_ar:10,.0f} | {fb_ae:8.4f} | {ig_n:5d} | {ig_ar:10,.0f} | {ig_ae:8.4f}")

# Monthly comparison
print(f"\n--- Monthly: FB vs IG ---")
fb_monthly = defaultdict(lambda: {'n':0, 'reach':[]})
ig_monthly = defaultdict(lambda: {'n':0, 'reach':[]})
for r in fb:
    m = r.get('Month','?')
    fb_monthly[m]['n'] += 1
    fb_monthly[m]['reach'].append(safe_float(r['Total Reach']))
for r in ig:
    m = r.get('Month','?')
    ig_monthly[m]['n'] += 1
    ig_monthly[m]['reach'].append(safe_float(r['Total Reach']))

all_months = sorted(set(list(fb_monthly.keys()) + list(ig_monthly.keys())))
for m in all_months:
    fb_tr = sum(fb_monthly[m]['reach'])
    ig_tr = sum(ig_monthly[m]['reach'])
    fb_ar = statistics.mean(fb_monthly[m]['reach']) if fb_monthly[m]['n'] > 0 else 0
    ig_ar = statistics.mean(ig_monthly[m]['reach']) if ig_monthly[m]['n'] > 0 else 0
    print(f"  {m} | FB: {fb_monthly[m]['n']:2d} posts, totR={fb_tr:10,.0f}, avgR={fb_ar:8,.0f} | IG: {ig_monthly[m]['n']:2d} posts, totR={ig_tr:10,.0f}, avgR={ig_ar:8,.0f}")
