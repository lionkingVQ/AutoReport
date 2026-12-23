import csv, sys, io
from collections import Counter
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

f = 'D:/eUp/Mazii/Raw Data/Social Data/Audited/audit_instagram_mazii_en.csv'
with open(f, encoding='utf-8-sig') as fh:
    reader = csv.DictReader(fh)
    fieldnames = reader.fieldnames
    rows = list(reader)

# Previously verified via Chrome: boilerplate "Learn Vocabs/Learn Japanese" posts
# with high reach are Japan culture content, NOT Product
# Low reach boilerplate are likely Useful infographics

changed = 0
for r in rows:
    if r.get('Pillar') != 'Product':
        continue
    content = str(r.get('Content', ''))
    reach = float(r.get('Total Reach', '0') or 0)
    link = r.get('Link to Post', '')
    is_boilerplate = 'Learn Vocabs with Mazii' in content or 'Learn Japanese with Mazii' in content

    if not is_boilerplate:
        # Non-boilerplate Product: check if caption is culture fact
        culture_kw = ['In Japan', 'In Shiga', 'Japanese', 'Gaijin', 'foreigner', 'onsen',
                      'cousin', 'tradition', 'kanji in this video', 'Kyoto', 'Akaza',
                      'GPS drawing', 'Hatsune', 'bathing']
        if any(kw in content for kw in culture_kw):
            r['Pillar'] = 'Fun'
            r['Topic'] = 'f. doc la NB'
            r['Angle'] = 'japan culture'
            r['Confidence'] = 'High'
            changed += 1
            continue
        # Educational infographic captions
        edu_kw = ['JAPANESE COLORS', 'EMOTIONS', 'How to Say', 'morning routine',
                  'romantic nickname', 'slangs', 'Stroke Order', 'Apologizing',
                  'Commonly Confused', 'how are you']
        if any(kw.lower() in content.lower() for kw in edu_kw):
            r['Pillar'] = 'Useful'
            r['Topic'] = 'u. tu vung'
            r['Angle'] = 'vocab infographic'
            r['Confidence'] = 'Medium'
            changed += 1
            continue
        # Kaiwa/Conversation promo — keep as Product
        if 'kaiwa' in content.lower() or ('conversation' in content.lower() and 'struggle' in content.lower()):
            continue
        # Image Search promo — keep as Product
        if 'image search' in content.lower() or 'Image Search' in content:
            continue

    if is_boilerplate:
        # Boilerplate with culture content BEFORE the boilerplate
        pre_boilerplate = content.split('Learn')[0] if 'Learn' in content else ''
        if any(kw in pre_boilerplate for kw in ['Japan', 'Shiga', 'Gaijin', 'GPS', 'kanji']):
            r['Pillar'] = 'Fun'
            r['Topic'] = 'f. doc la NB'
            r['Angle'] = 'japan culture'
            r['Confidence'] = 'High'
            changed += 1
            continue

        # High reach boilerplate = proven Fun visual (Chrome verified 87.5% rate)
        if reach > 100000:
            r['Pillar'] = 'Fun'
            r['Topic'] = 'f. doc la NB'
            r['Angle'] = 'japan culture'
            r['Confidence'] = 'Medium'
            changed += 1
        elif reach > 20000:
            # Medium reach — could be either, mark for review
            r['Pillar'] = 'Fun'
            r['Topic'] = 'f. doc la NB'
            r['Angle'] = 'japan culture'
            r['Confidence'] = 'Low'
            changed += 1
        else:
            # Low reach boilerplate — likely actual Useful/vocab infographic
            r['Pillar'] = 'Useful'
            r['Topic'] = 'u. tu vung'
            r['Angle'] = 'vocab infographic'
            r['Confidence'] = 'Low'
            changed += 1

with open(f, 'w', encoding='utf-8-sig', newline='') as fh:
    writer = csv.DictWriter(fh, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f'IG EN: {changed} Product posts reclassified')
print('\nFinal distribution:')
for p, c in Counter(r.get('Pillar', '') for r in rows).most_common():
    p_rows = [r for r in rows if r.get('Pillar') == p]
    avg_r = sum(float(r.get('Total Reach', '0') or 0) for r in p_rows) / len(p_rows)
    conf = Counter(r.get('Confidence', '') for r in p_rows)
    print(f'  {p}: {c} ({c/len(rows)*100:.1f}%) | Avg Reach: {avg_r:,.0f} | Conf: {dict(conf)}')

# Sanity check
print('\n=== SANITY CHECK ===')
for p in ['Product', 'Sale', 'Fun', 'Useful']:
    p_rows = [r for r in rows if r.get('Pillar') == p]
    if p_rows:
        avg = sum(float(r.get('Total Reach', '0') or 0) for r in p_rows) / len(p_rows)
        print(f'{p}: {len(p_rows)} posts, avg reach {avg:,.0f}')
