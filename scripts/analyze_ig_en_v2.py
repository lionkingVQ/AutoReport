import csv
from collections import defaultdict

data = []
with open('Raw Data/Social Data/Audited/audit_instagram_mazii_en.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            def safe_int(v):
                v = str(v).strip()
                if not v:
                    return 0
                return int(float(v))

            row['_reach'] = safe_int(row.get('Total Reach', '0'))
            er = row.get('Engagement Rate', '0').strip()
            if not er:
                er = '0'
            row['_er'] = float(er) * 100 if float(er) < 1 else float(er)
            row['_like'] = safe_int(row.get('Total Like', '0'))
            row['_share'] = safe_int(row.get('Total Share', '0'))
            row['_save'] = safe_int(row.get('Total Save', '0'))
            row['_comment'] = safe_int(row.get('Total Comment', '0'))
            row['_interaction'] = safe_int(row.get('Total Interaction', '0'))
            row['_pillar'] = row.get('Pillar', '').strip()
            row['_topic'] = row.get('Topic', '').strip()
            row['_format'] = row.get('Post Type', '').strip()
            row['_month'] = row.get('Month', '').strip()
            row['_link'] = row.get('Link to Post', '').strip()
            row['_hour'] = row.get('Hour', '').strip()
            data.append(row)
        except Exception as e:
            pass

print(f'Total posts: {len(data)}')
total_reach = sum(r['_reach'] for r in data)
print(f'Total Reach: {total_reach}')
print(f'Avg Reach: {total_reach // len(data) if data else 0}')

# Pillar
pillars = defaultdict(lambda: {'count': 0, 'reach': 0, 'like': 0, 'share': 0, 'save': 0, 'comment': 0, 'er_sum': 0.0})
for r in data:
    p = r['_pillar']
    pillars[p]['count'] += 1
    pillars[p]['reach'] += r['_reach']
    pillars[p]['like'] += r['_like']
    pillars[p]['share'] += r['_share']
    pillars[p]['save'] += r['_save']
    pillars[p]['comment'] += r['_comment']
    pillars[p]['er_sum'] += r['_er']

print('\n=== PILLAR ===')
for p in sorted(pillars.keys(), key=lambda x: pillars[x]['reach'], reverse=True):
    d = pillars[p]
    avg = d['reach'] // d['count'] if d['count'] else 0
    pct_p = d['count'] / len(data) * 100
    pct_r = d['reach'] / total_reach * 100 if total_reach else 0
    avg_er = d['er_sum'] / d['count'] if d['count'] else 0
    lr = d['like'] / d['reach'] * 100 if d['reach'] else 0
    sr = d['share'] / d['reach'] * 100 if d['reach'] else 0
    svr = d['save'] / d['reach'] * 100 if d['reach'] else 0
    cr = d['comment'] / d['reach'] * 100 if d['reach'] else 0
    print(f'{p}: {d["count"]} ({pct_p:.1f}%), reach {d["reach"]:,} ({pct_r:.1f}%), avg {avg:,}, ER {avg_er:.2f}%, LR {lr:.2f}%, ShR {sr:.2f}%, SvR {svr:.2f}%, CR {cr:.3f}%')

# Topic
topics = defaultdict(lambda: {'count': 0, 'reach': 0, 'er_sum': 0.0, 'share': 0, 'save': 0, 'like': 0})
for r in data:
    t = r['_topic']
    topics[t]['count'] += 1
    topics[t]['reach'] += r['_reach']
    topics[t]['er_sum'] += r['_er']
    topics[t]['share'] += r['_share']
    topics[t]['save'] += r['_save']
    topics[t]['like'] += r['_like']

print('\n=== TOPIC ===')
for t in sorted(topics.keys(), key=lambda x: topics[x]['reach'], reverse=True)[:20]:
    d = topics[t]
    avg = d['reach'] // d['count'] if d['count'] else 0
    avg_er = d['er_sum'] / d['count'] if d['count'] else 0
    print(f'{t}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}, ER {avg_er:.2f}%')

# Format
formats = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    formats[r['_format']]['count'] += 1
    formats[r['_format']]['reach'] += r['_reach']

print('\n=== FORMAT ===')
for f in sorted(formats.keys(), key=lambda x: formats[x]['reach'], reverse=True):
    d = formats[f]
    avg = d['reach'] // d['count'] if d['count'] else 0
    print(f'{f}: {d["count"]} bai, avg reach {avg:,}')

# Monthly
months = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    months[r['_month']]['count'] += 1
    months[r['_month']]['reach'] += r['_reach']

print('\n=== MONTHLY ===')
for m in sorted(months.keys()):
    d = months[m]
    avg = d['reach'] // d['count'] if d['count'] else 0
    print(f'{m}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}')

# Top 15 posts
print('\n=== TOP 15 POSTS ===')
sorted_data = sorted(data, key=lambda x: x['_reach'], reverse=True)
for r in sorted_data[:15]:
    print(f'{r["_pillar"]}|{r["_topic"]}|{r["_format"]}|{r["_reach"]:,}|{r["_er"]:.1f}%|{r["_month"]}|{r["_link"]}')

# Bottom 15 posts
print('\n=== BOTTOM 15 POSTS ===')
for r in sorted_data[-15:]:
    print(f'{r["_pillar"]}|{r["_topic"]}|{r["_format"]}|{r["_reach"]:,}|{r["_er"]:.1f}%|{r["_month"]}|{r["_link"]}')

# Win/Fail (top/bottom 10%)
n10 = max(1, len(data) // 10)
top10 = sorted_data[:n10]
bot10 = sorted_data[-n10:]

print(f'\n=== WIN (top {n10}) ===')
wp = defaultdict(int)
wt = defaultdict(int)
wf = defaultdict(int)
for r in top10:
    wp[r['_pillar']] += 1
    wt[r['_topic']] += 1
    wf[r['_format']] += 1
print('Pillars:', dict(wp))
print('Topics:', dict(wt))
print('Formats:', dict(wf))
print(f'Avg reach: {sum(r["_reach"] for r in top10) // n10:,}')

print(f'\n=== FAIL (bottom {n10}) ===')
fp = defaultdict(int)
ft = defaultdict(int)
ff = defaultdict(int)
for r in bot10:
    fp[r['_pillar']] += 1
    ft[r['_topic']] += 1
    ff[r['_format']] += 1
print('Pillars:', dict(fp))
print('Topics:', dict(ft))
print('Formats:', dict(ff))
print(f'Avg reach: {sum(r["_reach"] for r in bot10) // n10:,}')

# Pillar x Topic top combos
print('\n=== PILLAR x TOPIC ===')
combos = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    key = f'{r["_pillar"]}|{r["_topic"]}'
    combos[key]['count'] += 1
    combos[key]['reach'] += r['_reach']
for k in sorted(combos.keys(), key=lambda x: combos[x]['reach'], reverse=True)[:15]:
    d = combos[k]
    avg = d['reach'] // d['count'] if d['count'] else 0
    print(f'{k}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}')

# Period breakdown
for r in data:
    m = r['_month']
    if m in ['2025-01', '2025-02', '2025-03', '2025-04', '2025-05', '2025-06']:
        r['_period'] = 'H1/2025'
    elif m in ['2025-07', '2025-08', '2025-09', '2025-10', '2025-11', '2025-12']:
        r['_period'] = 'H2/2025'
    elif m in ['2026-01', '2026-02', '2026-03']:
        r['_period'] = 'Q1/2026'
    else:
        r['_period'] = 'Other'

print('\n=== PERIOD ===')
periods = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    periods[r['_period']]['count'] += 1
    periods[r['_period']]['reach'] += r['_reach']
for p in ['H1/2025', 'H2/2025', 'Q1/2026']:
    d = periods[p]
    nm = 6 if 'H' in p else 3
    apm = d['count'] / nm if nm else 0
    avg = d['reach'] // d['count'] if d['count'] else 0
    print(f'{p}: {d["count"]} bai ({apm:.1f}/mo), reach {d["reach"]:,}, avg {avg:,}')

# Period x Pillar
print('\n=== PERIOD x PILLAR ===')
pp = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    key = f'{r["_period"]}|{r["_pillar"]}'
    pp[key]['count'] += 1
    pp[key]['reach'] += r['_reach']
for period in ['H1/2025', 'H2/2025', 'Q1/2026']:
    print(f'\n{period}:')
    for pillar in sorted(pillars.keys(), key=lambda x: pillars[x]['reach'], reverse=True):
        key = f'{period}|{pillar}'
        if key in pp:
            d = pp[key]
            avg = d['reach'] // d['count'] if d['count'] else 0
            print(f'  {pillar}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}')

# Fun topic breakdown
print('\n=== FUN TOPIC DETAIL ===')
fun_topics = defaultdict(lambda: {'count': 0, 'reach': 0, 'er_sum': 0.0})
for r in data:
    if r['_pillar'] == 'Fun':
        fun_topics[r['_topic']]['count'] += 1
        fun_topics[r['_topic']]['reach'] += r['_reach']
        fun_topics[r['_topic']]['er_sum'] += r['_er']
for t in sorted(fun_topics.keys(), key=lambda x: fun_topics[x]['reach'], reverse=True):
    d = fun_topics[t]
    avg = d['reach'] // d['count'] if d['count'] else 0
    avg_er = d['er_sum'] / d['count'] if d['count'] else 0
    print(f'{t}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}, ER {avg_er:.2f}%')

# Product topic breakdown
print('\n=== PRODUCT TOPIC DETAIL ===')
prod_topics = defaultdict(lambda: {'count': 0, 'reach': 0, 'er_sum': 0.0})
for r in data:
    if r['_pillar'] == 'Product':
        prod_topics[r['_topic']]['count'] += 1
        prod_topics[r['_topic']]['reach'] += r['_reach']
        prod_topics[r['_topic']]['er_sum'] += r['_er']
for t in sorted(prod_topics.keys(), key=lambda x: prod_topics[x]['reach'], reverse=True):
    d = prod_topics[t]
    avg = d['reach'] // d['count'] if d['count'] else 0
    avg_er = d['er_sum'] / d['count'] if d['count'] else 0
    print(f'{t}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}, ER {avg_er:.2f}%')

# Useful topic breakdown
print('\n=== USEFUL TOPIC DETAIL ===')
useful_topics = defaultdict(lambda: {'count': 0, 'reach': 0, 'er_sum': 0.0})
for r in data:
    if r['_pillar'] == 'Useful':
        useful_topics[r['_topic']]['count'] += 1
        useful_topics[r['_topic']]['reach'] += r['_reach']
        useful_topics[r['_topic']]['er_sum'] += r['_er']
for t in sorted(useful_topics.keys(), key=lambda x: useful_topics[x]['reach'], reverse=True):
    d = useful_topics[t]
    avg = d['reach'] // d['count'] if d['count'] else 0
    avg_er = d['er_sum'] / d['count'] if d['count'] else 0
    print(f'{t}: {d["count"]} bai, reach {d["reach"]:,}, avg {avg:,}, ER {avg_er:.2f}%')

# Hour analysis
print('\n=== HOUR ===')
hours = defaultdict(lambda: {'count': 0, 'reach': 0})
for r in data:
    hours[r['_hour']]['count'] += 1
    hours[r['_hour']]['reach'] += r['_reach']
for h in sorted(hours.keys()):
    d = hours[h]
    avg = d['reach'] // d['count'] if d['count'] else 0
    if d['count'] >= 3:
        print(f'{h}h: {d["count"]} bai, avg reach {avg:,}')
