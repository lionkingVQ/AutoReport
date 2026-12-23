import csv, statistics, json
from collections import defaultdict

def load_csv(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def safe_float(v):
    try: return float(v) if v else 0.0
    except: return 0.0

fb = load_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_tw.csv')
ig = load_csv('Raw Data/Social Data/Audited/audit_instagram_mazii_tw.csv')

# ========== CONTENT DECAY ANALYSIS ==========
print("=" * 60)
print("CONTENT DECAY: Pillar x Quarter")
print("=" * 60)

def get_quarter(month_str):
    if not month_str or len(month_str) < 7: return None
    y = month_str[:4]
    m = int(month_str[5:7])
    if m <= 3: q = 'Q1'
    elif m <= 6: q = 'Q2'
    elif m <= 9: q = 'Q3'
    else: q = 'Q4'
    return f"{y}-{q}"

for channel_name, data, reach_key, share_key in [
    ('FB', fb, 'Total Reach', 'Share on Post'),
    ('IG', ig, 'Total Reach', 'Total Share')
]:
    print(f"\n--- {channel_name} Pillar x Quarter ---")
    pq = defaultdict(lambda: defaultdict(lambda: {'n':0, 'reach':[], 'er':[], 'shares':[]}))
    for r in data:
        p = r.get('Pillar','?')
        q = get_quarter(r.get('Month',''))
        if not q: continue
        pq[p][q]['n'] += 1
        pq[p][q]['reach'].append(safe_float(r[reach_key]))
        pq[p][q]['er'].append(safe_float(r['Engagement Rate']))
        pq[p][q]['shares'].append(safe_float(r.get(share_key, 0)))

    all_quarters = sorted(set(get_quarter(r.get('Month','')) for r in data if get_quarter(r.get('Month',''))))
    print(f"{'Pillar':12s} | " + " | ".join(f"{q}" for q in all_quarters))
    for p in sorted(pq.keys()):
        row_n = f"{p:12s} |"
        row_r = f"{'  avg_reach':12s} |"
        row_e = f"{'  avg_er':12s} |"
        row_sr = f"{'  share_rate':12s} |"
        for q in all_quarters:
            d = pq[p][q]
            if d['n'] > 0:
                ar = statistics.mean(d['reach'])
                ae = statistics.mean(d['er'])
                ash = statistics.mean(d['shares'])
                sr = ash / ar * 100 if ar > 0 else 0
                row_n += f" {d['n']:>7d} |"
                row_r += f" {ar:>7.0f} |"
                row_e += f" {ae:>7.4f} |"
                row_sr += f" {sr:>6.3f}% |"
            else:
                row_n += f"       - |"
                row_r += f"       - |"
                row_e += f"       - |"
                row_sr += f"       - |"
        print(row_n)
        print(row_r)
        print(row_e)
        print(row_sr)

# ========== WIN/FAIL PATTERN ==========
print("\n" + "=" * 60)
print("WIN/FAIL PATTERNS")
print("=" * 60)

for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    print(f"\n--- {channel_name} ---")
    all_reach = sorted([safe_float(r[reach_key]) for r in data])
    p75 = all_reach[int(len(all_reach)*0.75)]
    p25 = all_reach[int(len(all_reach)*0.25)]
    print(f"P25={p25:,.0f}, P75={p75:,.0f}, Mean={statistics.mean(all_reach):,.0f}, Median={statistics.median(all_reach):,.0f}")

    # Wins = top 25%
    wins = [r for r in data if safe_float(r[reach_key]) >= p75]
    fails = [r for r in data if safe_float(r[reach_key]) <= p25]

    print(f"\nWINS ({len(wins)} posts, reach >= {p75:,.0f}):")
    win_pillars = defaultdict(int)
    win_topics = defaultdict(int)
    win_types = defaultdict(int)
    for r in wins:
        win_pillars[r.get('Pillar','')] += 1
        win_topics[r.get('Topic','')] += 1
        win_types[r.get('Post Type','')] += 1
    print(f"  Pillars: {dict(sorted(win_pillars.items(), key=lambda x:-x[1]))}")
    print(f"  Topics: {dict(sorted(win_topics.items(), key=lambda x:-x[1]))}")
    print(f"  Types: {dict(sorted(win_types.items(), key=lambda x:-x[1]))}")

    print(f"\nFAILS ({len(fails)} posts, reach <= {p25:,.0f}):")
    fail_pillars = defaultdict(int)
    fail_topics = defaultdict(int)
    fail_types = defaultdict(int)
    for r in fails:
        fail_pillars[r.get('Pillar','')] += 1
        fail_topics[r.get('Topic','')] += 1
        fail_types[r.get('Post Type','')] += 1
    print(f"  Pillars: {dict(sorted(fail_pillars.items(), key=lambda x:-x[1]))}")
    print(f"  Topics: {dict(sorted(fail_topics.items(), key=lambda x:-x[1]))}")
    print(f"  Types: {dict(sorted(fail_types.items(), key=lambda x:-x[1]))}")

# ========== FB DECLINE ANALYSIS ==========
print("\n" + "=" * 60)
print("FB DECLINE: Peak vs Recent")
print("=" * 60)

fb_peak_months = ['2025-01', '2025-03', '2025-04']
fb_recent_months = ['2025-12', '2026-01', '2026-02']

peak_data = [r for r in fb if r.get('Month','') in fb_peak_months]
recent_data = [r for r in fb if r.get('Month','') in fb_recent_months]

peak_reach = [safe_float(r['Total Reach']) for r in peak_data]
recent_reach = [safe_float(r['Total Reach']) for r in recent_data]

print(f"Peak ({fb_peak_months}): {len(peak_data)} posts, avgR={statistics.mean(peak_reach):,.0f}, totR={sum(peak_reach):,.0f}")
print(f"Recent ({fb_recent_months}): {len(recent_data)} posts, avgR={statistics.mean(recent_reach):,.0f}, totR={sum(recent_reach):,.0f}")
print(f"Decline: {(1 - statistics.mean(recent_reach)/statistics.mean(peak_reach))*100:.1f}%")

# Peak vs recent pillar mix
for label, subset in [('Peak', peak_data), ('Recent', recent_data)]:
    pil_count = defaultdict(int)
    for r in subset:
        pil_count[r.get('Pillar','')] += 1
    print(f"  {label} pillar mix: {dict(sorted(pil_count.items(), key=lambda x:-x[1]))}")

# ========== IG STABILITY ANALYSIS ==========
print("\n" + "=" * 60)
print("IG STABILITY: Quarterly trends")
print("=" * 60)

ig_quarterly = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
for r in ig:
    q = get_quarter(r.get('Month',''))
    if not q: continue
    ig_quarterly[q]['n'] += 1
    ig_quarterly[q]['reach'].append(safe_float(r['Total Reach']))
    ig_quarterly[q]['er'].append(safe_float(r['Engagement Rate']))

for q in sorted(ig_quarterly.keys()):
    d = ig_quarterly[q]
    ar = statistics.mean(d['reach'])
    ae = statistics.mean(d['er'])
    tr = sum(d['reach'])
    print(f"  {q}: {d['n']:3d} posts | avgR={ar:10,.0f} | totR={tr:12,.0f} | avgER={ae:.4f}")

# ========== JLPT SHARE RATE ==========
print("\n" + "=" * 60)
print("JLPT SHARE RATE (both channels)")
print("=" * 60)

# FB JLPT
fb_jlpt = [r for r in fb if r.get('Topic','') == 'u. jlpt']
fb_jlpt_shares = sum(safe_float(r.get('Share on Post',0)) for r in fb_jlpt)
fb_jlpt_reach = sum(safe_float(r.get('Total Reach',0)) for r in fb_jlpt)
print(f"FB JLPT: {len(fb_jlpt)} posts, total shares={fb_jlpt_shares:,.0f}, total reach={fb_jlpt_reach:,.0f}, share_rate={fb_jlpt_shares/fb_jlpt_reach*100:.3f}%")

# IG JLPT
ig_jlpt = [r for r in ig if r.get('Topic','') == 'u. jlpt']
ig_jlpt_shares = sum(safe_float(r.get('Total Share',0)) for r in ig_jlpt)
ig_jlpt_reach = sum(safe_float(r.get('Total Reach',0)) for r in ig_jlpt)
ig_jlpt_saves = sum(safe_float(r.get('Total Save',0)) for r in ig_jlpt)
print(f"IG JLPT: {len(ig_jlpt)} posts, total shares={ig_jlpt_shares:,.0f}, total saves={ig_jlpt_saves:,.0f}, total reach={ig_jlpt_reach:,.0f}, share_rate={ig_jlpt_shares/ig_jlpt_reach*100:.3f}%, save_rate={ig_jlpt_saves/ig_jlpt_reach*100:.3f}%")

# Combined
total_shares = fb_jlpt_shares + ig_jlpt_shares
total_reach = fb_jlpt_reach + ig_jlpt_reach
print(f"Combined JLPT: shares={total_shares:,.0f}, reach={total_reach:,.0f}, share_rate={total_shares/total_reach*100:.3f}%")

# ========== REEL vs PHOTO ==========
print("\n" + "=" * 60)
print("FORMAT ANALYSIS: Reel vs Photo vs Carousel")
print("=" * 60)

for channel_name, data, reach_key, er_key in [
    ('FB', fb, 'Total Reach', 'Engagement Rate'),
    ('IG', ig, 'Total Reach', 'Engagement Rate')
]:
    print(f"\n--- {channel_name} ---")
    format_stats = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
    for r in data:
        ft = r.get('Post Type', '?')
        format_stats[ft]['n'] += 1
        format_stats[ft]['reach'].append(safe_float(r[reach_key]))
        format_stats[ft]['er'].append(safe_float(r[er_key]))

    for ft, s in sorted(format_stats.items(), key=lambda x: -x[1]['n']):
        ar = statistics.mean(s['reach'])
        mr = statistics.median(s['reach'])
        ae = statistics.mean(s['er'])
        print(f"  {ft:20s} | {s['n']:4d} posts | avgR={ar:10,.0f} | medR={mr:10,.0f} | avgER={ae:.4f}")

# ========== TOPIC DEEP DIVE ==========
print("\n" + "=" * 60)
print("TOPIC DEEP DIVE: u.jlpt quarterly")
print("=" * 60)

for channel_name, data, reach_key, share_key in [
    ('FB', fb, 'Total Reach', 'Share on Post'),
    ('IG', ig, 'Total Reach', 'Total Share')
]:
    print(f"\n--- {channel_name} u.jlpt ---")
    jlpt = [r for r in data if r.get('Topic','') == 'u. jlpt']
    jlpt_q = defaultdict(lambda: {'n':0, 'reach':[], 'er':[], 'shares':[]})
    for r in jlpt:
        q = get_quarter(r.get('Month',''))
        if not q: continue
        jlpt_q[q]['n'] += 1
        jlpt_q[q]['reach'].append(safe_float(r[reach_key]))
        jlpt_q[q]['er'].append(safe_float(r['Engagement Rate']))
        jlpt_q[q]['shares'].append(safe_float(r.get(share_key, 0)))

    for q in sorted(jlpt_q.keys()):
        d = jlpt_q[q]
        ar = statistics.mean(d['reach'])
        ae = statistics.mean(d['er'])
        ash = statistics.mean(d['shares'])
        sr = ash/ar*100 if ar > 0 else 0
        print(f"  {q}: {d['n']:3d} posts | avgR={ar:10,.0f} | avgER={ae:.4f} | avgShare={ash:.1f} | shareR={sr:.3f}%")

# ========== HOUR ANALYSIS ==========
print("\n" + "=" * 60)
print("HOUR ANALYSIS")
print("=" * 60)

for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    print(f"\n--- {channel_name} ---")
    hour_stats = defaultdict(lambda: {'n':0, 'reach':[], 'er':[]})
    for r in data:
        h = r.get('Hour', '')
        try:
            h = str(int(float(h)))
        except:
            h = '?'
        hour_stats[h]['n'] += 1
        hour_stats[h]['reach'].append(safe_float(r[reach_key]))
        hour_stats[h]['er'].append(safe_float(r['Engagement Rate']))

    for h in sorted(hour_stats.keys(), key=lambda x: int(x) if x.isdigit() else 99):
        d = hour_stats[h]
        ar = statistics.mean(d['reach'])
        ae = statistics.mean(d['er'])
        print(f"  {h:>4s}h | {d['n']:3d} posts | avgR={ar:10,.0f} | avgER={ae:.4f}")

# ========== FUN CONTENT DEEP DIVE ==========
print("\n" + "=" * 60)
print("FUN CONTENT DEEP DIVE")
print("=" * 60)

for channel_name, data, reach_key, share_key in [
    ('FB', fb, 'Total Reach', 'Share on Post'),
    ('IG', ig, 'Total Reach', 'Total Share')
]:
    print(f"\n--- {channel_name} Fun posts ---")
    fun_posts = [r for r in data if r.get('Pillar','') == 'Fun']
    for r in sorted(fun_posts, key=lambda x: safe_float(x[reach_key]), reverse=True):
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        shares = safe_float(r.get(share_key, 0))
        angle = r.get('Angle','')
        link = r.get('Link to Post','')[:60]
        content_preview = r.get('Content','')[:40].replace('\n',' ')
        print(f"  R={reach:10,.0f} | ER={er:.4f} | S={shares:6.0f} | {angle:12s} | {content_preview} | {link}")

# ========== SALE ANALYSIS ==========
print("\n" + "=" * 60)
print("SALE DEEP DIVE")
print("=" * 60)

for channel_name, data, reach_key in [('FB', fb, 'Total Reach'), ('IG', ig, 'Total Reach')]:
    print(f"\n--- {channel_name} Sale posts ---")
    sale_posts = [r for r in data if r.get('Pillar','') == 'Sale']
    for r in sorted(sale_posts, key=lambda x: safe_float(x[reach_key]), reverse=True)[:10]:
        reach = safe_float(r[reach_key])
        er = safe_float(r['Engagement Rate'])
        month = r.get('Month','')
        link = r.get('Link to Post','')[:60]
        print(f"  R={reach:8,.0f} | ER={er:.4f} | {month} | {link}")
