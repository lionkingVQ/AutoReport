import csv
import sys
import json
from collections import Counter

# Read CSV
rows = []
with open(r'D:\eUp\Mazii\Raw Data\Social Data\Audited\audit_instagram_mazii_en.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# Count duplicate captions
caption_counts = Counter(row['Content'] for row in rows)
dupes = {k: v for k, v in caption_counts.items() if v > 1}

print(f"Total rows: {len(rows)}")
print(f"Unique duplicate captions: {len(dupes)}")
print(f"Total posts with duplicate captions: {sum(dupes.values())}")
print()

# Show duplicate groups with URLs
for caption, count in sorted(dupes.items(), key=lambda x: -x[1]):
    short = caption[:100].replace('\n', ' ').replace('\r', '')
    print(f"\n=== [{count}x] \"{short}...\" ===")
    for i, row in enumerate(rows):
        if row['Content'] == caption:
            print(f"  Row {i}: {row['Link to Post']} | {row['Post Type']} | {row['Creation Date']} | Pillar={row['Pillar']} Topic={row['Topic']} Angle={row['Angle']}")
