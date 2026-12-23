import csv, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ===== IG TW VISUAL RECLASSIFICATIONS =====
tw_reclass = {
    'https://www.instagram.com/reel/DE2ENfTTtMo/': ('Fun', 'f. doc la NB', 'van hoa', 'High'),
    'https://www.instagram.com/reel/DEUkU1ATvEc/': ('Useful', 'u. tu vung', 'vocab levels', 'High'),
    'https://www.instagram.com/reel/DEzUQVfCQg0/': ('Fun', 'f. doc la NB', 'van hoa', 'High'),
    'https://www.instagram.com/reel/DEZqeP3sQCc/': ('Useful', 'u. jlpt', 'thong tin', 'High'),
    'https://www.instagram.com/reel/DIdzga5h3N5/': ('Fun', 'f. doc la NB', 'dong vat', 'High'),
    'https://www.instagram.com/reel/DESCJTZzcvJ/': ('Fun', 'f. doc la NB', 'van hoa', 'High'),
    'https://www.instagram.com/reel/DEe7N-vJMMn/': ('Fun', 'f. doc la NB', 'van hoa', 'High'),
    'https://www.instagram.com/reel/DEj3FVbzQkv/': ('Fun', 'f. doc la NB', 'van hoa', 'High'),
    'https://www.instagram.com/reel/DEXJpyEzWDq/': ('Useful', 'u. jlpt', 'thong tin', 'High'),
}

# ===== IG EN VISUAL RECLASSIFICATIONS =====
en_reclass = {
    'https://www.instagram.com/p/DT-tbaoEwC3/': ('Fun', 'f. doc la NB', 'japan culture', 'High'),
    'https://www.instagram.com/reel/DMg4RjGz2GX/': ('Fun', 'f. troll', 'troll jp show', 'High'),
    'https://www.instagram.com/p/DP3hWT6k99Z/': ('Fun', 'f. doc la NB', 'japan culture', 'High'),
    'https://www.instagram.com/p/DPiE-FTEyvM/': ('Fun', 'f. doc la NB', 'japan culture', 'Medium'),
}

def apply_reclass(filepath, reclass_map, label):
    with open(filepath, encoding='utf-8-sig') as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames
        rows = list(reader)

    changed = 0
    for r in rows:
        link = r.get('Link to Post', '')
        if link in reclass_map:
            new = reclass_map[link]
            old_p = r.get('Pillar', '')
            r['Pillar'] = new[0]
            r['Topic'] = new[1]
            r['Angle'] = new[2]
            r['Confidence'] = new[3]
            changed += 1

    with open(filepath, 'w', encoding='utf-8-sig', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    from collections import Counter
    pillars = Counter(r.get('Pillar', '?') for r in rows)
    print(f'\n{label}: {changed} posts reclassified after visual verify')
    print('Final Pillar distribution:')
    for p, c in pillars.most_common():
        print(f'  {p}: {c} ({c/len(rows)*100:.1f}%)')

apply_reclass('D:/eUp/Mazii/Raw Data/Social Data/Audited/audit_instagram_mazii_tw.csv', tw_reclass, 'IG TW')
apply_reclass('D:/eUp/Mazii/Raw Data/Social Data/Audited/audit_instagram_mazii_en.csv', en_reclass, 'IG EN')
