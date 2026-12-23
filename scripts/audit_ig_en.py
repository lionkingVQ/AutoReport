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

f = str(raw_dir("Social Data", "Raw Data", f"{FP}EN_IGPage_2025032026.csv", code=PROJECT))
df = pd.read_csv(f)

# Known boilerplate patterns from previous audit
BOILERPLATE_LEARN = 'Learn Vocabs with Mazii'
BOILERPLATE_LEARN2 = 'Learn Japanese with Mazii'

def classify_en_ig(content, post_type, reach):
    c = str(content).strip() if pd.notna(content) else ''
    cl = c.lower()
    reach_val = float(reach) if pd.notna(reach) else 0
    is_boilerplate = BOILERPLATE_LEARN in c or BOILERPLATE_LEARN2 in c

    # Sale
    if any(kw in cl for kw in ['discount', 'sale', '% off', 'upgrade', 'deal', 'half price', 'vip']):
        if any(kw in cl for kw in ['%', 'sale', 'discount', 'price']):
            return 'Sale', 's. chinh', 'promotion', 'High'

    # Campaign
    if any(kw in cl for kw in ['event', 'giveaway', 'contest', 'winner', 'campaign', 'share your']):
        return 'Camp', 'c. event', 'event', 'High'

    # For boilerplate posts — DO NOT classify as Product
    # Previous audit showed 87.5% of boilerplate "Product" posts were actually Fun/Useful
    if is_boilerplate:
        # Check if caption has culture fact BEFORE the boilerplate
        culture_kw = ['in japan', 'in shiga', 'japanese', 'gaijin', 'foreigner', 'onsen', 'cousin', 'tradition']
        if any(kw in cl for kw in culture_kw) and not cl.startswith('learn'):
            return 'Fun', 'f. doc la NB', 'japan culture', 'High'

        # If starts with boilerplate — visual unknown from text alone
        # Use reach as heuristic: high reach = likely Fun visual, low reach = likely Useful/Product
        if reach_val > 100000:
            return 'Fun', 'f. doc la NB', 'japan culture', 'Low'  # Needs visual verify
        elif reach_val > 20000:
            return 'Other', 'o. unknown', 'boilerplate needs verify', 'Low'
        else:
            return 'Useful', 'u. vocab', 'vocab infographic', 'Low'  # Low reach boilerplate likely actual edu content

    # Fun - Troll anime (Reels)
    if post_type == 'Reel' and len(c) < 50 and reach_val > 50000:
        return 'Fun', 'f. troll', 'troll anime', 'Low'  # Needs visual verify

    # Fun - Japan culture facts
    culture_phrases = ['in japan', 'japanese', 'the kanji', 'kyoto', 'shinjuku', 'akaza']
    if any(kw in cl for kw in culture_phrases) and len(c) > 50:
        return 'Fun', 'f. doc la NB', 'japan culture', 'High'

    # Product — STRICT
    if any(kw in cl for kw in ['mazii app', 'download mazii', 'new feature', 'mazii ai']):
        if reach_val < 20000:  # True product posts have low reach
            return 'Product', 'p. chinh', 'feature', 'Medium'
        else:
            return 'Other', 'o. unknown', 'needs visual verify', 'Low'

    # Image Search promo
    if 'image search' in cl:
        return 'Product', 'p. feature', 'image search promo', 'Medium'

    # Kaiwa promo
    if 'kaiwa' in cl or 'conversation' in cl[:50]:
        if 'struggle' in cl or 'practice' in cl:
            return 'Product', 'p. feature', 'kaiwa promo', 'Medium'

    # Useful - Tips
    if any(kw in cl for kw in ['tips', 'how to', 'trick', 'hack', 'method', 'common mistake']):
        return 'Useful', 'u. tips', 'general', 'High'

    # Useful - Vocab
    if any(kw in cl for kw in ['vocabulary', 'vocab', 'words', 'meaning', 'confused words']):
        return 'Useful', 'u. tu vung', 'vocab', 'High'

    # Useful - Grammar
    if any(kw in cl for kw in ['grammar', 'sentence', 'particle', 'conjugat']):
        return 'Useful', 'u. ngu phap', 'grammar', 'High'

    # Useful - JLPT
    if any(kw in cl for kw in ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5']):
        return 'Useful', 'u. jlpt', 'jlpt prep', 'High'

    # Engage - Quiz
    if any(kw in cl for kw in ['solve', 'guess', 'answer', 'quiz', 'which']):
        return 'Engage', 'e. quiz', 'image quiz', 'Medium'

    # Engage - Poll
    if '?' in c and any(kw in cl for kw in ['poll', 'vote', 'choose']):
        return 'Engage', 'e. poll', 'interactive', 'Medium'

    # Fun - meme/troll
    if any(kw in cl for kw in ['meme', 'funny', 'anime', 'troll', 'otaku']):
        return 'Fun', 'f. troll', 'troll anime', 'Medium'

    # Short caption with high reach on IG = likely visual content
    if len(c) < 30 and reach_val > 50000:
        return 'Other', 'o. unknown', 'needs visual verify', 'Low'

    # Empty
    if len(c) < 10:
        return 'Other', 'o. unknown', 'no content', 'Low'

    # Has hashtags only
    if c.startswith('#') and len(c.replace('#', '').replace(' ', '')) < 50:
        return 'Other', 'o. unknown', 'hashtag only', 'Low'

    # Japanese learning general
    if any(kw in cl for kw in ['japanese', 'nihongo', 'kanji', 'learn']):
        return 'Useful', 'u. tips', 'general', 'Medium'

    return 'Other', 'o. unclassified', 'unclassified', 'Low'

results = [classify_en_ig(row.get('Content',''), row.get('Post Type',''), row.get('Total Reach', 0)) for _, row in df.iterrows()]
df['Channel'] = 'Mazii EN'
df['Platform'] = 'Instagram'
df['Country'] = 'EN'
df['Pillar'] = [r[0] for r in results]
df['Topic'] = [r[1] for r in results]
df['Angle'] = [r[2] for r in results]
df['Confidence'] = [r[3] for r in results]

df['Creation Date'] = pd.to_datetime(df['Creation Date'], errors='coerce')
df['Month'] = df['Creation Date'].dt.strftime('%Y-%m')
df['Week'] = df['Creation Date'].dt.isocalendar().week
df['Creation Date'] = df['Creation Date'].dt.strftime('%Y-%m-%d')
df = df.drop(columns=['Post Image'], errors='ignore')

cols_order = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date', 'Month', 'Week', 'Hour', 'Post Type', 'Link to Post', 'Pillar', 'Topic', 'Angle', 'Confidence']
metric_cols = [c for c in df.columns if c not in cols_order]
df = df[cols_order + metric_cols]

out = _resolve_out(str(raw_dir("Social Data", "Audited", "audit_instagram_mazii_en.csv", code=PROJECT)))
df.to_csv(out, index=False, encoding='utf-8-sig')

print(f'IG EN: {len(df)} posts saved')
print('\nPillar distribution:')
for p, c in Counter(df['Pillar']).most_common():
    avg_r = df[df['Pillar']==p]['Total Reach'].mean()
    print(f'  {p}: {c} ({c/len(df)*100:.1f}%) | Avg Reach: {avg_r:,.0f}')
print(f'\nConfidence: {dict(Counter(df["Confidence"]))}')

low_conf = df[df['Confidence']=='Low']
print(f'\n=== {len(low_conf)} posts need visual verify ===')
for _, r in low_conf.sort_values('Total Reach', ascending=False).head(20).iterrows():
    print(f'  R:{r["Total Reach"]:,.0f} | {r["Post Type"]} | {r["Pillar"]}/{r["Topic"]} | {str(r.get("Content",""))[:50]} | {r["Link to Post"]}')

print('\n=== SANITY CHECK ===')
for p in ['Product', 'Sale', 'Fun', 'Useful']:
    p_rows = df[df['Pillar']==p]
    if len(p_rows) > 0:
        avg = p_rows['Total Reach'].mean()
        print(f'{p}: {len(p_rows)} posts, avg reach {avg:,.0f}')
