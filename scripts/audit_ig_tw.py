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

f = str(raw_dir("Social Data", "Raw Data", f"{FP}TW_IGPage_2025032026.csv", code=PROJECT))
df = pd.read_csv(f)

def classify_tw_ig(content, post_type, reach):
    c = str(content).strip() if pd.notna(content) else ''
    cl = c.lower()
    reach_val = float(reach) if pd.notna(reach) else 0

    # Sale patterns
    sale_kw = ['折扣', '優惠', '限時', 'OFF', '折', '特價', '半價', 'FLASH', 'VIP']
    if any(kw in c for kw in sale_kw) and any(kw in c for kw in ['升級', '限時', '優惠', '下載']):
        return 'Sale', 's. chinh', 'promotion', 'High'

    # Campaign/Event
    camp_kw = ['活動', '得主', '獎', '情人節', '新年', '聖誕', '周年', '簽到', '緊急任務']
    if any(kw in c for kw in camp_kw):
        return 'Camp', 'c. event', 'event', 'High'

    # Product — STRICT: only if visual = Mazii app interface as PRIMARY
    # On IG, many posts have promo caption but visual is different
    # So: only classify Product if caption PRIMARILY describes app feature AND reach is low (<20K typical for true Product)
    prod_kw = ['Mazii App', '功能', '手寫輸入', 'AI 聊天', '單字本', '筆記本', '全新介面', '更新']
    if any(kw in c for kw in prod_kw) and reach_val < 20000:
        # Double check: is this actually educational with app mention?
        edu_kw = ['怎麼說', '區別', '分辨', '學習', '練習', '用法', '意思']
        if any(kw in c for kw in edu_kw):
            return 'Useful', 'u. tips', 'tips', 'Medium'
        return 'Product', 'p. chinh', 'feature', 'Medium'

    # Engage
    if '?' in c and any(kw in c for kw in ['選', '猜', '答', '哪']):
        return 'Engage', 'e. poll', 'interactive', 'Medium'
    if '小遊戲' in c or '遊戲' in c:
        return 'Engage', 'e. minigame', 'interactive', 'High'

    # Fun patterns
    fun_kw = ['趣味', '可愛', '搞笑', '初音', '動物', '止まれ']
    if any(kw in c for kw in fun_kw):
        return 'Fun', 'f. doc la NB', 'van hoa', 'High'

    # News
    if '新聞' in c or '報導' in c:
        return 'News jp', 'n. tin tuc', 'news', 'Medium'

    # Useful - Grammar comparison
    if any(kw in c for kw in ['區別', '分辨', '差別', '比較']) and any(kw in c for kw in ['和', '與', 'vs']):
        return 'Useful', 'u. ngu phap', 'grammar comparison', 'High'

    # Useful - Tips
    tips_kw = ['方法', '技巧', '怎麼', '如何', '教你', '學習法', '記憶', '攻破', '背單字']
    if any(kw in c for kw in tips_kw):
        return 'Useful', 'u. tips', 'tips', 'High'

    # Useful - Vocab
    if any(kw in c for kw in ['意思', '翻譯', '用法', '唸', '讀法', '漢字']):
        return 'Useful', 'u. tu vung', 'vocab', 'High'

    # JLPT / general Japanese education
    jlpt_kw = ['JLPT', 'N1', 'N2', 'N3', 'N4', 'N5', '日檢', '文法', '單字', '聽力', '讀解']
    if any(kw in c for kw in jlpt_kw):
        return 'Useful', 'u. jlpt', 'thong tin', 'High'

    # Content with Japanese hashtags but short/no caption
    if '#jlpt' in cl or '#mazii' in cl or '#日語' in c:
        # High reach with short caption on IG = likely visual content (Fun or Useful Reel)
        if reach_val > 50000 and len(c) < 100:
            return 'Other', 'o. unknown', 'needs visual verify', 'Low'
        return 'Useful', 'u. jlpt', 'thong tin', 'Medium'

    # Empty or very short — common on IG TW
    if len(c) < 15:
        if reach_val > 50000:
            return 'Other', 'o. unknown', 'needs visual verify', 'Low'
        return 'Other', 'o. unknown', 'no content', 'Low'

    # General Japanese learning mention
    if '日語' in c or '日文' in c or '學' in c:
        return 'Useful', 'u. jlpt', 'thong tin', 'Medium'

    return 'Other', 'o. unclassified', 'unclassified', 'Low'

results = [classify_tw_ig(row.get('Content',''), row.get('Post Type',''), row.get('Total Reach', 0)) for _, row in df.iterrows()]
df['Channel'] = 'Mazii TW'
df['Platform'] = 'Instagram'
df['Country'] = 'TW'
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

out = _resolve_out(str(raw_dir("Social Data", "Audited", "audit_instagram_mazii_tw.csv", code=PROJECT)))
df.to_csv(out, index=False, encoding='utf-8-sig')

print(f'IG TW: {len(df)} posts saved')
print('\nPillar distribution:')
for p, c in Counter(df['Pillar']).most_common():
    avg_r = df[df['Pillar']==p]['Total Reach'].mean()
    print(f'  {p}: {c} ({c/len(df)*100:.1f}%) | Avg Reach: {avg_r:,.0f}')
print(f'\nConfidence: {dict(Counter(df["Confidence"]))}')

# Posts needing visual verify
low_conf = df[df['Confidence']=='Low']
print(f'\n=== {len(low_conf)} posts need visual verify ===')
for _, r in low_conf.sort_values('Total Reach', ascending=False).head(15).iterrows():
    print(f'  R:{r["Total Reach"]:,.0f} | {r["Post Type"]} | {r["Pillar"]}/{r["Topic"]} | {r["Link to Post"]}')

# Sanity check
print('\n=== SANITY CHECK ===')
for p in ['Product', 'Sale']:
    p_rows = df[df['Pillar']==p]
    if len(p_rows) > 0:
        avg = p_rows['Total Reach'].mean()
        print(f'{p}: {len(p_rows)} posts, avg reach {avg:,.0f}')
