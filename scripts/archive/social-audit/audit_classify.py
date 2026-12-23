import csv, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

INPUT = 'D:/eUp/Mazii/Raw Data/Social Data/Mazii_ FB post performance - Data_Mazii VN.csv'

with open(INPUT, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)

print(f'Total rows: {len(rows)}')

# Classification map: row_index (0-based) -> (Pillar, Topic, Angle)
classifications = {
    5: ('Useful', 'u. từ vựng', 'topic listing'),
    52: ('News jp', 'n. đời sống jp', 'n. đời sống jp'),
    108: ('Useful', 'u. unique jp', 'unique jp'),
    196: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    201: ('Fun', 'f. troll', 'reels hài'),
    232: ('Fun', 'f. troll', 'reels hài'),
    283: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    286: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    287: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    288: ('Useful', 'u. ngữ pháp', 'thông tin'),
    289: ('Useful', 'u. từ vựng', 'topic listing'),
    290: ('Fun', 'f. troll', 'troll jlpt'),
    293: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    294: ('Fun', 'f. troll', 'troll jlpt'),
    296: ('Useful', 'u. jlpt', 'thông tin'),
    299: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    300: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    301: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    302: ('Engage', 'e. tương tác', 'remind'),
    303: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    304: ('Fun', 'f. troll', 'troll jlpt'),
    305: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    307: ('Fun', 'f. troll', 'troll jlpt'),
    310: ('Fun', 'f. troll', 'troll jlpt'),
    311: ('Fun', 'f. anime', 'troll anime'),
    312: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    314: ('Useful', 'u. unique jp', 'unique jp'),
    317: ('Fun', 'f. trend', 'trend vn'),
    320: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    322: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    326: ('Fun', 'f. anime', 'troll anime'),
    327: ('Engage', 'e. minigame', 'e. minigame'),
    329: ('Engage', 'e. minigame', 'remind'),
    331: ('Engage', 'e. minigame', 'e. minigame'),
    333: ('Useful', 'u. unique jp', 'unique jp'),
    336: ('Fun', 'f. troll', 'troll ngôn ngữ'),
    337: ('Useful', 'u. unique jp', 'unique jp'),
    338: ('Fun', 'f. anime', 'troll anime'),
    339: ('Fun', 'f. trend', 'trend vn'),
    340: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    342: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    343: ('Sale', 's. chính', 's. chính'),
    344: ('Useful', 'u. unique jp', 'unique jp'),
    348: ('Sale', 's. bổ trợ', 's. bổ trợ'),
    350: ('Fun', 'f. trend', 'trend vn'),
    378: ('Engage', 'e. tương tác', 'remind'),
    389: ('Engage', 'e. tương tác', 'remind'),
    393: ('Engage', 'e. tương tác', 'remind'),
    402: ('Sale', 's. chính', 's. chính'),
    403: ('Engage', 'e. tương tác', 'remind'),
    459: ('Other', 'Other', 'Other'),
    484: ('Other', 'Other', 'Other'),
}

# Apply classifications
updated = 0
for idx, row in enumerate(rows):
    if idx in classifications:
        new_p, new_t, new_a = classifications[idx]
        p = row.get('Pillar', '').strip()
        t = row.get('Topic', '').strip()
        a = row.get('Angle', '').strip()
        if not p:
            row['Pillar'] = new_p
        if not t:
            row['Topic'] = new_t
        if not a or a == '?':
            row['Angle'] = new_a
        updated += 1

print(f'Updated: {updated}')

# Remove empty rows (no content AND no date)
output_rows = [row for row in rows if row.get('Content', '').strip() or row.get('Creation Date', '').strip()]
print(f'Output rows (excluding empty): {len(output_rows)}')

# Count remaining unclassified
remaining = 0
for row in output_rows:
    p = row.get('Pillar', '').strip()
    t = row.get('Topic', '').strip()
    a = row.get('Angle', '').strip()
    if not p or not t or not a:
        remaining += 1
print(f'Remaining unclassified: {remaining}')

# Create output directory
os.makedirs('D:/eUp/Mazii/Raw Data/Social Data/Audited', exist_ok=True)

outpath = 'D:/eUp/Mazii/Raw Data/Social Data/Audited/audit_facebook_mazii_vn.csv'
with open(outpath, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)

print(f'Written to: {outpath}')

# Summary stats
from collections import Counter
pillar_counts = Counter(row.get('Pillar', '').strip() for row in output_rows if row.get('Pillar', '').strip())
print('\n=== PILLAR DISTRIBUTION ===')
for p, c in pillar_counts.most_common():
    print(f'  {p}: {c}')
