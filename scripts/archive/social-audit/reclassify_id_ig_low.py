"""Reclassify ID IG remaining low-confidence posts."""
import pandas as pd
import sys, re

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv('Raw Data/Social Data/Audited/audit_instagram_mazii_id.csv', encoding='utf-8-sig')
print(f"Total posts: {len(df)}")
print(f"Low confidence before: {(df['Confidence'] == 'Low').sum()}")

FOOTER_PATTERNS = [
    r'_{5,}',
    r'Mazii:\s*Pengetahuan Tanpa Batas',
    r'Kamus Lengkap.*Latihan Interaktif',
    r'Download Mazii',
    r'Link in Bio',
]

def strip_footer(text):
    if pd.isna(text): return ''
    text = str(text)
    earliest = len(text)
    for pat in FOOTER_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m and m.start() < earliest:
            earliest = m.start()
    return text[:earliest].strip()


def reclassify_id_low(content_raw, old_conf, old_topic):
    """Reclassify low-confidence ID IG posts."""
    if old_conf != 'Low':
        return None, None, None, None

    if pd.isna(content_raw) or str(content_raw).strip() == '':
        # Null content - image only post, likely fun/meme based on page pattern
        return "Fun", "f. visual", "image only", "Medium"

    text = strip_footer(content_raw).lower().strip()

    if len(text) < 5:
        # Footer-only posts - likely visual content (meme, infographic)
        return "Fun", "f. visual", "image post", "Medium"

    # === Short text patterns ===

    # Relatable / humor
    if any(kw in text for kw in ['belum siap', 'nggak', 'anjing', 'gemes', 'lucu',
                                   'kok', 'wkwk', 'haha', 'ya ampun', 'aduh']):
        return "Fun", "f. meme", "relatable id", "High"

    # Ads / creative content from Japan
    if any(kw in text for kw in ['iklan', 'commercial', 'versi jepang', 'voiceover']):
        return "Fun", "f. ads jp", "japan ads creative", "High"

    # Cute animals / pets
    if any(kw in text for kw in ['anjing polisi', 'kucing', 'hewan', 'kappu']):
        return "Fun", "f. kawaii", "animals japan", "High"

    # Nostalgia / anime / cartoon music
    if any(kw in text for kw in ['melodi', 'kartun favorit', 'lagu', 'soundtrack', 'opening']):
        return "Fun", "f. nostalgia", "anime music", "High"

    # Japanese culture / daily life
    if any(kw in text for kw in ['konbini', 'tukang cukur', 'potong rambut', 'sumber:']):
        return "Fun", "f. indo in japan", "daily life", "Medium"

    # Valentine / seasonal
    if any(kw in text for kw in ['valentine', 'simpan dulu', 'tahun baru']):
        return "Camp", "c. seasonal", "holiday", "High"

    # Learning journey / motivation
    if any(kw in text for kw in ['perjalanan', 'mempelajari', 'belajar bahasa', 'dari nol', 'semangat']):
        return "Fun", "f. relatable", "learning journey", "High"

    # Skill / gaming reference
    if any(kw in text for kw in ['skill', 'koopa', 'game', 'mario']):
        return "Fun", "f. meme", "gaming ref", "High"

    # General short meme
    if len(text) < 40:
        return "Fun", "f. meme", "short caption id", "Medium"

    # Longer unclassified - try Japan reference
    if any(kw in text for kw in ['jepang', 'nihongo', 'japan']):
        return "Fun", "f. japan life", "japan content", "Medium"

    # Remaining
    return "Fun", "f. general", "unclassified fun", "Medium"


changed = 0
for idx, row in df.iterrows():
    if row['Confidence'] == 'Low':
        result = reclassify_id_low(row.get('Content'), row['Confidence'], row.get('Topic'))
        p, t, a, c = result
        if p is not None:
            df.at[idx, 'Pillar'] = p
            df.at[idx, 'Topic'] = t
            df.at[idx, 'Angle'] = a
            df.at[idx, 'Confidence'] = c
            changed += 1

print(f"Reclassified: {changed} posts")
print(f"Low confidence after: {(df['Confidence'] == 'Low').sum()}")

df.to_csv('Raw Data/Social Data/Audited/audit_instagram_mazii_id.csv', index=False, encoding='utf-8-sig')

total = len(df)
print(f"\n--- Pillar Distribution ---")
for p, count in df['Pillar'].value_counts().items():
    print(f"  {p}: {count} ({count/total*100:.1f}%)")

print(f"\n--- Confidence Distribution ---")
for c, count in df['Confidence'].value_counts().items():
    print(f"  {c}: {count} ({count/total*100:.1f}%)")

print(f"\n--- Top 15 Topic/Angle ---")
ta = df.groupby(['Topic', 'Angle']).size().sort_values(ascending=False).head(15)
for (t, a), count in ta.items():
    print(f"  {t} > {a}: {count}")

print("\nDone!")
