"""Reclassify EN FB low-confidence posts based on text patterns."""
import pandas as pd
import sys, re

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_en.csv', encoding='utf-8-sig')
print(f"Total posts: {len(df)}")
print(f"Low confidence before: {(df['Confidence'] == 'Low').sum()}")

def reclassify_en_fb(content, old_pillar, old_conf):
    """Reclassify low-confidence EN FB posts."""
    if old_conf != 'Low':
        return old_pillar, None, None, old_conf

    if pd.isna(content) or str(content).strip() == '':
        # Null content: page is heavily quiz/vocab focused, most image-only posts are quizzes
        return "Engage", "e. quiz", "image quiz", "Medium"

    text = str(content).lower().strip()

    # Kanji/word quiz format: "X ❤️Y Z" or "X Y Z" with Japanese characters
    if re.search(r'[\u3040-\u9fff].*[\u3040-\u9fff]', text) and len(text) < 50:
        if any(kw in text for kw in ['❤', 'heart']):
            return "Engage", "e. quiz", "pick correct kanji", "High"
        return "Engage", "e. quiz", "kanji quiz", "High"

    # "Solve this" pattern
    if 'solve this' in text:
        return "Engage", "e. quiz", "solve puzzle", "High"

    # "What is this?" pattern
    if 'what is this' in text:
        return "Engage", "e. quiz", "identify kanji", "High"

    # Word starting with X
    if 'word starting with' in text or 'word that starts with' in text:
        return "Engage", "e. quiz", "word game", "High"

    # Questions in Japanese
    if re.search(r'[\u3040-\u309f\u30a0-\u30ff\u4e00-\u9fff].*？', text):
        return "Engage", "e. poll", "japanese question", "High"

    # Basic word lists / vocab
    if any(kw in text for kw in ['basic japanese words', 'basic japanese phrase', 'word list',
                                   'words in japanese', 'phrases for you', 'phrase list']):
        return "Useful", "u. vocab", "word list", "High"

    # Specific topic vocab
    if any(kw in text for kw in ['quantity words', 'opposite words', 'question words',
                                   'words that express emotion', 'internet text slang']):
        return "Useful", "u. vocab", "topic vocab", "High"

    # Taste/food/topic in Japanese
    if re.match(r'^[\w\s]+in japanese', text):
        return "Useful", "u. vocab", "topic vocab", "High"

    # Surprising/interesting phrases
    if any(kw in text for kw in ['surprising japanese', 'interesting japanese', 'say sorry like']):
        return "Useful", "u. tips", "useful phrases", "High"

    # Grammar memes
    if any(kw in text for kw in ['て form', 'multiverse', 'textbook is fun']):
        return "Fun", "f. meme", "grammar humor", "High"

    # Relatable memes
    if any(kw in text for kw in ['yamete', 'sometimes i just want', 'genius', 'brilliant',
                                   'easy huh', 'japanese is powerful', 'japanese is different',
                                   'maybe you need', 'opps']):
        return "Fun", "f. meme", "relatable", "High"

    # When Japanese say X / Real Japanese
    if any(kw in text for kw in ['when japanese say', '#realjapanese']):
        return "Fun", "f. culture", "real japanese", "High"

    # Entertainment / funny hashtags
    if '#funny' in text or '#entertainment' in text:
        return "Fun", "f. meme", "entertainment", "Medium"

    # News/inspiration
    if any(kw in text for kw in ['devastation', 'nation can rise', 'dignity']):
        return "News jp", "n. inspiration", "japan spirit", "Medium"

    # Product CTA
    if any(kw in text for kw in ['check mazii', 'in the bio', 'download']):
        return "Product", "p. cta", "bio link", "High"

    # Short text with Japanese chars - likely a quiz
    if re.search(r'[\u3040-\u9fff]', text) and len(text) < 30:
        return "Engage", "e. quiz", "kanji quiz", "Medium"

    # Remaining short text
    if len(text) < 30:
        return "Fun", "f. meme", "short caption", "Medium"

    return "Other", "o. unclassified", "unclear", "Low"


changed = 0
for idx, row in df.iterrows():
    if row['Confidence'] == 'Low':
        p, t, a, c = reclassify_en_fb(row.get('Content'), row['Pillar'], row['Confidence'])
        if c != 'Low':
            df.at[idx, 'Pillar'] = p
            df.at[idx, 'Topic'] = t
            df.at[idx, 'Angle'] = a
            df.at[idx, 'Confidence'] = c
            changed += 1

print(f"Reclassified: {changed} posts")
print(f"Low confidence after: {(df['Confidence'] == 'Low').sum()}")

df.to_csv('Raw Data/Social Data/Audited/audit_facebook_mazii_en.csv', index=False, encoding='utf-8-sig')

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

print("\nSaved!")
