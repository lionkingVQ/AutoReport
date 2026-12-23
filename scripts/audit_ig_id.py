import argparse
import pandas as pd, sys, io
from collections import Counter
from pathlib import Path

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()
FP = file_prefix(PROJECT)

REPO_ROOT = Path(__file__).resolve().parents[1]

# Mặc định GHI RA THƯ MỤC RIÊNG (`Audited/_rerun/`), KHÔNG đè file Audited đang dùng —
# một số file trong đó đã được phân loại lại BẰNG TAY. Muốn đè: truyền --overwrite.
_ap = argparse.ArgumentParser(add_help=False)
_ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
_ap.add_argument("--out", help="thư mục ghi kết quả (mặc định: Raw Data/Social Data/Audited/_rerun)")
_ap.add_argument("--overwrite", action="store_true", help="ghi đè thẳng vào Audited/")
_opts, _ = _ap.parse_known_args()


def _resolve_out(default_path):
    """Đổi đích ghi theo cờ dòng lệnh, giữ nguyên tên file."""
    name = Path(default_path).name
    if _opts.overwrite:
        return str(default_path)
    base = Path(_opts.out) if _opts.out else (raw_dir("Social Data", "Audited", "_rerun", code=PROJECT))
    base.mkdir(parents=True, exist_ok=True)
    return str(base / name)

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

f = str(raw_dir("Social Data", "Raw Data", f"{FP}ID_IGPage_2025032026.csv", code=PROJECT))
df = pd.read_csv(f)

footer = 'Mazii: Pengetahuan Tanpa Batas untuk Pecinta Bahasa Jepang'
df['Content_Clean'] = df['Content'].apply(lambda x: str(x).replace(footer, '').strip() if pd.notna(x) else '')

def classify_id(content, post_type):
    c = str(content).strip()
    cl = c.lower()
    if any(kw in cl for kw in ['diskon', 'promo', 'premium', 'upgrade', 'harga']):
        if any(kw in cl for kw in ['%', 'diskon', 'harga', 'upgrade', 'beli']):
            return 'Sale', 's. promotion', 'discount/premium', 'High'
    ramadan_kw = ['ramadan', 'puasa', 'sahur', 'iftar', 'lebaran', 'idul fitri', 'kamu baik']
    if any(kw in cl for kw in ramadan_kw):
        if 'kamu baik' in cl:
            return 'Camp', 'c. ramadan campaign', 'kamu baik kita baik', 'High'
        return 'Camp', 'c. ramadan', 'seasonal greeting', 'High'
    seasonal_kw = ['tahun baru', 'natal', 'valentine', 'hari ibu', 'kemerdekaan', 'selamat']
    if any(kw in cl for kw in seasonal_kw) and len(c) < 200:
        return 'Camp', 'c. seasonal', 'holiday greeting', 'High'
    if any(kw in cl for kw in ['fitur mazii', 'download mazii', 'mazii app', 'update mazii']):
        return 'Product', 'p. feature', 'app feature', 'Medium'
    if '?' in c and any(kw in cl for kw in ['pilih', 'mana', 'apa', 'siapa', 'gimana', 'menurutmu']):
        return 'Engage', 'e. poll', 'question post', 'High'
    if any(kw in cl for kw in ['tebak', 'quiz', 'jawab', 'kuis']):
        return 'Engage', 'e. quiz', 'interactive', 'High'
    anime_kw = ['anime', 'manga', 'naruto', 'one piece', 'demon slayer', 'jujutsu', 'dragon ball', 'otaku', 'waifu']
    if any(kw in cl for kw in anime_kw):
        return 'Fun', 'f. anime', 'anime reference', 'High'
    if any(kw in cl for kw in ['di jepang', 'orang indonesia', 'kehidupan di jepang', 'tinggal di jepang', 'kerja di jepang']):
        return 'Fun', 'f. indo in japan', 'japan life', 'High'
    if any(kw in cl for kw in ['jepang', 'nihon']) and any(kw in cl for kw in ['unik', 'fakta', 'ternyata', 'wow', 'lho']):
        return 'Fun', 'f. japan life', 'japan content', 'Medium'
    if any(kw in cl for kw in ['meme', 'ngakak', 'wkwk', 'haha', 'lucu', 'relate']):
        return 'Fun', 'f. meme', 'humor', 'High'
    if any(kw in cl for kw in ['percakapan', 'kalimat', 'ungkapan', 'ekspresi', 'cara bilang']):
        return 'Useful', 'u. conversation', 'daily expression', 'High'
    if any(kw in cl for kw in ['budaya', 'tradisi', 'festival', 'matsuri', 'kimono']):
        return 'Useful', 'u. culture', 'japanese culture', 'High'
    if any(kw in cl for kw in ['jlpt', 'ujian']):
        return 'Useful', 'u. jlpt', 'exam prep', 'High'
    if any(kw in cl for kw in ['kosakata', 'vocab', 'arti', 'artinya']):
        return 'Useful', 'u. vocab', 'learn vocab', 'High'
    if any(kw in cl for kw in ['kanji']):
        return 'Useful', 'u. kanji', 'kanji lesson', 'High'
    if any(kw in cl for kw in ['tips', 'cara', 'langkah', 'metode', 'trik']):
        return 'Useful', 'u. tips', 'study tips', 'Medium'
    if any(kw in cl for kw in ['tata bahasa', 'grammar', 'pola kalimat', 'partikel']):
        return 'Useful', 'u. grammar', 'grammar lesson', 'High'
    if any(kw in cl for kw in ['balap', 'race', 'game', 'lomba', 'tantangan']):
        return 'Camp', 'c. gamification', 'duck race', 'Medium'
    if any(kw in cl for kw in ['bahasa jepang', 'nihongo', 'belajar']) and len(c) > 50:
        return 'Useful', 'u. general', 'japanese content', 'Medium'
    if len(c) < 15:
        return 'Other', 'o. unknown', 'no content', 'Low'
    return 'Other', 'o. unclassified', 'unclassified', 'Low'

results = [classify_id(row['Content_Clean'], row.get('Post Type', '')) for _, row in df.iterrows()]
df['Channel'] = 'Mazii ID'
df['Platform'] = 'Instagram'
df['Country'] = 'ID'
df['Pillar'] = [r[0] for r in results]
df['Topic'] = [r[1] for r in results]
df['Angle'] = [r[2] for r in results]
df['Confidence'] = [r[3] for r in results]

df['Creation Date'] = pd.to_datetime(df['Creation Date'], errors='coerce')
df['Month'] = df['Creation Date'].dt.strftime('%Y-%m')
df['Week'] = df['Creation Date'].dt.isocalendar().week
df['Creation Date'] = df['Creation Date'].dt.strftime('%Y-%m-%d')
df = df.drop(columns=['Content_Clean', 'Post Image'], errors='ignore')

cols_order = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date', 'Month', 'Week', 'Hour', 'Post Type', 'Link to Post', 'Pillar', 'Topic', 'Angle', 'Confidence']
metric_cols = [c for c in df.columns if c not in cols_order]
df = df[cols_order + metric_cols]

out = _resolve_out(str(raw_dir("Social Data", "Audited", "audit_instagram_mazii_id.csv", code=PROJECT)))
df.to_csv(out, index=False, encoding='utf-8-sig')

print(f'IG ID: {len(df)} posts saved')
print('\nPillar distribution:')
for p, c in Counter(df['Pillar']).most_common():
    avg_r = df[df['Pillar']==p]['Total Reach'].mean()
    print(f'  {p}: {c} ({c/len(df)*100:.1f}%) | Avg Reach: {avg_r:,.0f}')
print(f'\nConfidence: {dict(Counter(df["Confidence"]))}')

print('\n=== METRIC SANITY CHECK ===')
for p in ['Product', 'Sale']:
    p_rows = df[df['Pillar']==p]
    if len(p_rows) > 0:
        avg = p_rows['Total Reach'].mean()
        print(f'{p}: {len(p_rows)} posts, avg reach {avg:,.0f}')
        outliers = p_rows[p_rows['Total Reach'] > avg * 5]
        if len(outliers) > 0:
            print(f'  WARNING: {len(outliers)} outliers need visual verify')

print('\n=== CAPTION DUP CHECK ===')
for p in df['Pillar'].unique():
    p_df = df[df['Pillar']==p]
    if len(p_df) < 5: continue
    captions = p_df['Content'].apply(lambda x: str(x)[:60] if pd.notna(x) else '')
    dup_rate = captions.duplicated().sum() / len(p_df) * 100
    if dup_rate > 20:
        print(f'  WARNING: {p}: {dup_rate:.0f}% caption dups')
