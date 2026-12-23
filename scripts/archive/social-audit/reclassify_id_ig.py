"""Re-classify ID IG posts with improved Indonesian keywords and footer stripping."""
import pandas as pd
import os, re, sys

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv('Raw Data/Social Data/MA_ID_IGPage_2025032026.csv')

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

def classify_id_ig(text_raw, post_type=''):
    if pd.isna(text_raw) or str(text_raw).strip() == '':
        if 'reel' in str(post_type).lower():
            return "Fun", "f. video", "reel unclassified", "Low"
        return "Other", "o. unknown", "no content", "Low"

    text = strip_footer(text_raw).lower()

    if len(text) < 5:
        return "Other", "o. unknown", "footer only", "Low"

    # === CAMPAIGN: Ramadan / Kamu Baik Kita Baik ===
    if any(kw in text for kw in ['ramadan', 'puasa', 'lebaran', 'berkah', 'sahur', 'buka puasa', 'sholat']):
        if any(kw in text for kw in ['kamu baik', 'kita baik', 'niat baik', 'disiplin', 'kepedulian', 'istiqomah']):
            return "Camp", "c. ramadan campaign", "kamu baik kita baik", "High"
        return "Camp", "c. ramadan", "seasonal greeting", "High"
    if any(kw in text for kw in ['kamu baik', 'kita baik', 'lebih baik setiap hari']):
        return "Camp", "c. ramadan campaign", "kamu baik kita baik", "High"

    # === CAMPAIGN: Challenges & Gamification ===
    if any(kw in text for kw in ['balap itik', 'duck race']):
        return "Camp", "c. gamification", "balap itik", "High"
    if 'challenge' in text or 'tantangan' in text:
        return "Camp", "c. challenge", "user challenge", "High"
    if any(kw in text for kw in ['nyepi', 'tahun baru', 'natal', 'imlek']):
        return "Camp", "c. seasonal", "holiday greeting", "High"

    # === ENGAGE: Polls, quizzes, interactive ===
    if any(kw in text for kw in ['vote', 'polling', 'pilih']):
        return "Engage", "e. poll", "interactive", "High"
    if any(kw in text for kw in ['quiz', 'kuis', 'tebak', 'jawab']):
        return "Engage", "e. quiz", "interactive", "High"
    if any(kw in text for kw in ['menurut kalian', 'kira-kira', 'gimana menurut', 'bagaimana menurutmu']):
        return "Engage", "e. poll", "interactive", "High"
    if any(kw in text for kw in ['ayo cerita', 'share pengalaman', 'tulis di']):
        return "Engage", "e. ugc", "user stories", "High"

    # === SALE ===
    if any(kw in text for kw in ['diskon', 'promo', 'premium', 'harga', 'gratis', 'free trial', 'berlangganan', 'upgrade']):
        return "Sale", "s. promotion", "discount/premium", "High"

    # === PRODUCT ===
    if any(kw in text for kw in ['fitur baru', 'new feature', 'update app', 'mazii ai', 'pencarian mendalam', 'notebook']):
        return "Product", "p. feature", "app feature", "High"
    if any(kw in text for kw in ['download mazii', 'install', 'app store', 'play store']):
        return "Product", "p. cta", "download cta", "Medium"

    # === FUN: Anime ===
    if any(kw in text for kw in ['anime', 'manga', 'naruto', 'one piece', 'dragon ball', 'jujutsu', 'demon slayer', 'attack on titan', 'studio ghibli']):
        return "Fun", "f. anime", "anime reference", "High"

    # === FUN: Indonesian-in-Japan stories ===
    if any(kw in text for kw in ['di jepang', 'ke jepang', 'orang indonesia di', 'kerja di jepang', 'tinggal di jepang']):
        if any(kw in text for kw in ['cerita', 'pengalaman', 'kisah', 'viral', 'keren', 'mbak', 'mas']):
            return "Fun", "f. indo in japan", "real stories", "High"
        return "Fun", "f. indo in japan", "japan life", "Medium"

    # === FUN: Memes & humor ===
    if any(kw in text for kw in ['lucu', 'wkwk', 'haha', 'ngakak', 'kocak', 'gokil', 'awkward']):
        return "Fun", "f. meme", "humor", "High"
    if any(kw in text for kw in ['ternyata', 'unik', 'tau nggak', 'tahukah', 'siapa sangka']):
        return "Fun", "f. trivia", "fun fact", "Medium"

    # === NEWS JP ===
    if any(kw in text for kw in ['kanji of the year', 'berita jepang', 'gempa', 'olimpiade']):
        return "News jp", "n. japan news", "current events", "High"

    # === USEFUL: JLPT specific ===
    if any(kw in text for kw in ['jlpt', ' n1 ', ' n2 ', ' n3 ', ' n4 ', ' n5 ']):
        return "Useful", "u. jlpt", "exam prep", "High"
    if any(kw in text for kw in ['ujian', 'lulus', 'sertifikat']):
        if any(kw in text for kw in ['jepang', 'nihongo']):
            return "Useful", "u. jlpt", "exam motivation", "Medium"

    # === USEFUL: Vocab ===
    if any(kw in text for kw in ['kosakata', 'vocab', 'arti kata', 'artinya']):
        return "Useful", "u. vocab", "learn vocab", "High"

    # === USEFUL: Grammar ===
    if any(kw in text for kw in ['tata bahasa', 'grammar', 'pola kalimat', 'partikel', 'keigo']):
        return "Useful", "u. grammar", "grammar lesson", "High"

    # === USEFUL: Conversation / daily expressions ===
    if any(kw in text for kw in ['ungkapan', 'percakapan', 'sehari-hari', 'kaiwa', 'ekspresi']):
        return "Useful", "u. conversation", "daily expression", "High"

    # === USEFUL: Kanji ===
    if any(kw in text for kw in ['kanji', '\u6f22\u5b57']):
        return "Useful", "u. kanji", "kanji lesson", "High"

    # === USEFUL: Culture ===
    if any(kw in text for kw in ['budaya jepang', 'tradisi', 'matsuri', 'kimono', 'sakura', 'onsen']):
        return "Useful", "u. culture", "japanese culture", "Medium"

    # === USEFUL: Tips & learning ===
    if any(kw in text for kw in ['tips', 'cara belajar', 'strategi', 'langkah']):
        return "Useful", "u. tips", "study tips", "Medium"
    if 'belajar' in text and any(kw in text for kw in ['yuk', 'bareng', 'ayo', 'mudah']):
        return "Useful", "u. tips", "learn japanese", "Medium"

    # === Catch remaining with question marks as Engage ===
    if '?' in text and len(text) > 20:
        return "Engage", "e. poll", "question post", "Medium"

    # === Catch remaining Japanese-related ===
    if any(kw in text for kw in ['jepang', 'nihongo']):
        if len(text) > 100:
            return "Useful", "u. general", "japanese content", "Medium"
        return "Fun", "f. japan ref", "japan mention", "Low"

    # Default
    if len(text) > 80:
        return "Other", "o. unclassified", "long text", "Low"
    return "Other", "o. unclassified", "short text", "Low"

# Classify all posts
results = []
for _, row in df.iterrows():
    p, t, a, c = classify_id_ig(row.get('Content', ''), str(row.get('Post Type', '')))
    results.append({'Pillar': p, 'Topic': t, 'Angle': a, 'Confidence': c})

res_df = pd.DataFrame(results)
df['Pillar'] = res_df['Pillar']
df['Topic'] = res_df['Topic']
df['Angle'] = res_df['Angle']
df['Confidence'] = res_df['Confidence']
df['Channel'] = 'Mazii ID'
df['Platform'] = 'Instagram'
df['Country'] = 'ID'

dates = pd.to_datetime(df['Creation Date'], errors='coerce')
df['Month'] = dates.dt.strftime('%Y-%m')
df['Week'] = dates.dt.isocalendar().week.astype('Int64')

base_cols = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date',
             'Month', 'Week', 'Hour', 'Post Type', 'Link to Post',
             'Pillar', 'Topic', 'Angle', 'Confidence']
metric_cols = ['Total View', 'Total Reach', 'Engagement Rate', 'Total Interaction',
               'Total Like', 'Total Share', 'Total Save', 'Total Comment']
out_cols = [c for c in base_cols + metric_cols if c in df.columns]

output_path = 'Raw Data/Social Data/Audited/audit_instagram_mazii_id.csv'
df[out_cols].to_csv(output_path, index=False, encoding='utf-8-sig')

total = len(df)
print(f"ID IG RE-AUDIT: {total} posts\n")
print("--- Pillar Distribution ---")
for p, count in df['Pillar'].value_counts().items():
    print(f"  {p}: {count} ({count/total*100:.1f}%)")

print("\n--- Confidence Distribution ---")
for c, count in df['Confidence'].value_counts().items():
    print(f"  {c}: {count} ({count/total*100:.1f}%)")

print("\n--- Top 15 Topic/Angle ---")
ta = df.groupby(['Topic', 'Angle']).size().sort_values(ascending=False).head(15)
for (t, a), count in ta.items():
    print(f"  {t} > {a}: {count}")

print(f"\nSaved to: {output_path}")
