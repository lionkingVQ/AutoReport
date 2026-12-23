"""
Social Media Auditer — Batch audit all Mazii social media pages
Processes 8 XLSX files, classifies by Pillar/Topic/Angle, outputs CSV
"""
import argparse
import pandas as pd
import re
import os
from datetime import datetime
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

DATA_DIR = str(raw_dir("Social Data", "Raw Data", code=PROJECT))
AUDITED_DIR = str(raw_dir("Social Data", "Audited", code=PROJECT))

# Mặc định GHI RA THƯ MỤC RIÊNG, không đè lên file Audited đang dùng.
# Lý do: ít nhất 2 file trong Audited/ đã được phân loại lại BẰNG TAY — chạy lại
# script mà đè thẳng là mất công thủ công không tái tạo được.
# Muốn đè: truyền --overwrite (hoặc --out <thư mục>).
_args = argparse.ArgumentParser(description="Audit + phân loại hàng loạt file social")
_args.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
_args.add_argument("--out", help="thư mục ghi kết quả (mặc định: Raw Data/Social Data/Audited/_rerun)")
_args.add_argument("--overwrite", action="store_true", help="ghi đè thẳng vào thư mục Audited đang dùng")
_opts, _ = _args.parse_known_args()

if _opts.overwrite:
    OUTPUT_DIR = AUDITED_DIR
elif _opts.out:
    OUTPUT_DIR = _opts.out
else:
    OUTPUT_DIR = str(raw_dir("Social Data", "Audited", "_rerun", code=PROJECT))
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================
# TAXONOMY — keyword-based classification
# ============================================================

def classify_post(content, post_type="", platform="Facebook", existing_taxonomy=None):
    """Classify a post by Pillar/Topic/Angle based on content keywords."""
    if pd.isna(content) or str(content).strip() == "":
        return "Other", "o. unknown", "no content", "Low"

    text = str(content).lower().strip()
    confidence = "High"

    # Short content = Medium confidence
    if len(text) < 30:
        confidence = "Medium"

    # === SALE / PRODUCT ===
    sale_keywords = ['giảm giá', 'khuyến mãi', 'ưu đãi', 'mua ngay', 'đăng ký', 'premium', 'pro ',
                     'nâng cấp', 'miễn phí', 'free', 'trial', 'subscription', 'gói ', 'thanh toán',
                     'discount', 'offer', 'sale', 'buy now', 'upgrade', 'pricing', 'price',
                     'diskon', 'promo', 'beli', 'gratis', 'berlangganan',
                     '優惠', '折扣', '免費', '付費', '訂閱', '購買', '升級', '特價']

    product_keywords = ['tính năng', 'cập nhật', 'update', 'version', 'phiên bản', 'feature',
                        'fitur', 'pembaruan', 'versi',
                        '功能', '更新', '版本', 'mazii app', 'notebook', 'flashcard']

    # === ENGAGE ===
    engage_keywords = ['quiz', 'minigame', 'thử sức', 'đố vui', 'poll', 'khảo sát', 'bình chọn',
                       'comment đáp án', 'trả lời', 'bạn biết', 'bạn chọn', 'tag bạn',
                       'guess', 'answer', 'vote', 'which one', 'can you',
                       'tebak', 'kuis', 'jawab', 'pilih',
                       '猜猜', '你知道', '選擇', '投票', '答案']

    # === CAMPAIGN ===
    camp_keywords = ['20/11', 'nhà giáo', 'teacher', 'tết', 'lunar', 'new year', 'xuân',
                     'valentine', 'halloween', 'christmas', 'noel', 'giáng sinh',
                     'better me', 'thử thách', 'challenge', 'campaign', 'event',
                     '聖誕', '新年', '春節', '情人節',
                     'natal', 'tahun baru', 'lebaran', 'ramadan']

    # === NEWS JP ===
    news_keywords = ['tin tức', 'breaking', 'nhật bản vừa', 'chính phủ nhật',
                     'news', 'japan just', 'japanese government',
                     '日本新聞', '最新消息', '日本政府',
                     'berita jepang', 'pemerintah jepang']

    # === USEFUL ===
    jlpt_keywords = ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5', 'kỳ thi', 'thi jlpt', 'đỗ n',
                     'exam', 'test prep', '試験', '合格', 'ujian']

    inspire_keywords = ['đỗ n', 'pass n', 'hành trình', 'journey', 'câu chuyện', 'story',
                        'từ 0', 'from zero', 'thành công', 'success', '合格體驗', 'pengalaman']

    vocab_keywords = ['từ vựng', 'vocabulary', 'vocab', 'từ mới', 'kanji', '漢字',
                      'kosakata', 'kata', '單字', '詞彙', '生字']

    grammar_keywords = ['ngữ pháp', 'grammar', 'mẫu câu', 'sentence pattern', 'cấu trúc',
                        'tata bahasa', 'pola kalimat', '文法', '句型']

    useful_general = ['mẹo', 'tips', 'cách học', 'how to', 'phương pháp', 'method',
                      'cara belajar', 'metode', '學習方法', '技巧', 'bí quyết']

    # === FUN ===
    troll_keywords = ['😂', '🤣', 'haha', 'lol', 'meme', 'troll', 'be like', 'pov:',
                      'khi bạn', 'when you', 'ai cũng', 'relatable', 'đúng ko',
                      'ketika', 'waktu kamu', '當你', '笑死', 'hài']

    troll_jlpt = ['thi jlpt mà', 'jlpt be like', 'ôn thi', 'trượt n', 'fail n',
                  'jlpt meme', 'studying for jlpt', '考試的時候']

    troll_language = ['tiếng nhật', 'japanese language', 'kanji mà', 'phát âm',
                      'pronunciation', 'nihongo', '日文', '日語', 'bahasa jepang']

    troll_anime = ['anime', 'manga', 'one piece', 'naruto', 'demon slayer', 'jujutsu',
                   'attack on titan', 'spy x family', 'ドラえもん', 'doraemon']

    quirky_keywords = ['nhật bản có', 'japan has', 'only in japan', 'chỉ có ở nhật',
                       'lạ', 'weird', 'strange', 'unique', 'interesting fact',
                       'tahukah', 'unik', 'aneh', '你知道嗎', '日本特色', '有趣']

    animal_keywords = ['chó', 'mèo', 'dog', 'cat', 'pet', 'animal', 'cute', 'kawaii',
                       'kucing', 'anjing', 'hewan', '貓', '狗', '動物', '可愛']

    trend_keywords = ['trend', 'viral', 'hot', 'đang hot', 'gen z', 'trending',
                      'tren', '趨勢', '熱門', '爆紅']

    # ---- Classification logic (order matters: specific first) ----

    # Campaign (check first — campaigns override other categories)
    for kw in camp_keywords:
        if kw in text:
            return "Camp", "c. event", kw.replace(' ', '_'), confidence

    # Engage
    for kw in engage_keywords:
        if kw in text:
            etype = "e. minigame" if any(k in text for k in ['quiz', 'minigame', 'đố', 'tebak', 'kuis', '猜']) else "e. poll"
            return "Engage", etype, "interactive", confidence

    # Sale
    for kw in sale_keywords:
        if kw in text:
            return "Sale", "s. chinh", "promotion", confidence

    # Product
    for kw in product_keywords:
        if kw in text:
            if any(sk in text for sk in sale_keywords):
                return "Sale", "s. chinh", "promotion", confidence
            return "Product", "p. chinh", "feature", confidence

    # News JP
    for kw in news_keywords:
        if kw in text:
            return "News jp", "n. tin tuc", "news", confidence

    # JLPT Inspire
    if any(kw in text for kw in jlpt_keywords) and any(kw in text for kw in inspire_keywords):
        return "Useful", "u. jlpt", "inspire", confidence

    # JLPT general
    if any(kw in text for kw in jlpt_keywords):
        return "Useful", "u. jlpt", "thong tin", confidence

    # Vocabulary
    if any(kw in text for kw in vocab_keywords):
        return "Useful", "u. tu vung", "topic listing", confidence

    # Grammar
    if any(kw in text for kw in grammar_keywords):
        return "Useful", "u. ngu phap", "topic listing", confidence

    # Useful general
    if any(kw in text for kw in useful_general):
        return "Useful", "u. tips", "general", confidence

    # Fun — Troll JLPT
    if any(kw in text for kw in troll_jlpt):
        return "Fun", "f. troll", "troll jlpt", confidence

    # Fun — Troll anime
    if any(kw in text for kw in troll_anime):
        return "Fun", "f. troll", "troll anime", confidence

    # Fun — Troll language
    if any(kw in text for kw in troll_keywords) and any(kw in text for kw in troll_language):
        return "Fun", "f. troll", "troll ngon ngu", confidence

    # Fun — Troll general
    if any(kw in text for kw in troll_keywords):
        return "Fun", "f. troll", "troll ban than", confidence

    # Fun — Animals
    if any(kw in text for kw in animal_keywords):
        return "Fun", "f. doc la NB", "dong vat", confidence

    # Fun — Quirky
    if any(kw in text for kw in quirky_keywords):
        return "Fun", "f. doc la NB", "quirky things", confidence

    # Fun — Trend
    if any(kw in text for kw in trend_keywords):
        return "Fun", "f. trend", "trend", confidence

    # Hashtag-only content (common on TikTok/IG)
    if text.startswith('#') and len(text.split()) < 10:
        # Try to classify by hashtags
        if any(h in text for h in ['#jlpt', '#n1', '#n2', '#n3', '#n4', '#n5']):
            return "Useful", "u. jlpt", "thong tin", "Medium"
        if any(h in text for h in ['#kanji', '#vocabulary', '#vocab', '#từvựng', '#kosakata']):
            return "Useful", "u. tu vung", "topic listing", "Medium"
        if any(h in text for h in ['#grammar', '#ngữpháp', '#文法']):
            return "Useful", "u. ngu phap", "topic listing", "Medium"
        if any(h in text for h in ['#meme', '#funny', '#hài']):
            return "Fun", "f. troll", "troll ban than", "Medium"
        return "Other", "o. hashtag only", "unclassified", "Low"

    # Default — try to guess from length and emoji patterns
    if len(text) > 100:
        # Long text is likely educational
        return "Useful", "u. tips", "general", "Medium"

    return "Other", "o. unclassified", "unclassified", "Low"


def derive_time_cols(df):
    """Add Month, Week columns from Creation Date."""
    if 'Creation Date' in df.columns:
        dates = pd.to_datetime(df['Creation Date'], errors='coerce')
        df['Month'] = dates.dt.strftime('%Y-%m')
        df['Week'] = dates.dt.isocalendar().week.astype('Int64')
    else:
        df['Month'] = ''
        df['Week'] = ''
    return df


def audit_file(filepath, channel, platform, country, output_name,
               content_col='Content', url_col='Link to Post',
               metric_cols=None, extra_cols=None):
    """Audit a single file and save CSV."""
    print(f"\n{'='*60}")
    print(f"AUDITING: {channel} | {platform} | {country}")
    print(f"File: {os.path.basename(filepath)}")
    print(f"{'='*60}")

    df = pd.read_csv(filepath)
    total = len(df)
    print(f"Total posts: {total}")

    # Count anomalies
    null_content = df[content_col].isna().sum() if content_col in df.columns else 0
    print(f"Null content: {null_content} ({null_content/total*100:.1f}%)")

    if content_col in df.columns:
        short_content = (df[content_col].astype(str).str.len() < 10).sum() - null_content
        print(f"Short content (<10 chars): {short_content}")

        # Check duplicates
        non_null = df[content_col].dropna()
        dupes = non_null.duplicated().sum()
        print(f"Duplicate captions: {dupes}")

    # Classify each post
    pillars, topics, angles, confidences = [], [], [], []
    for _, row in df.iterrows():
        content = row.get(content_col, '')
        post_type = row.get('Post Type', '')
        p, t, a, c = classify_post(content, str(post_type), platform)
        pillars.append(p)
        topics.append(t)
        angles.append(a)
        confidences.append(c)

    df['Pillar'] = pillars
    df['Topic'] = topics
    df['Angle'] = angles
    df['Confidence'] = confidences

    # Add metadata
    df['Channel'] = channel
    df['Platform'] = platform
    df['Country'] = country

    # Derive time columns
    df = derive_time_cols(df)

    # Handle URL column name differences
    if url_col in df.columns:
        df['Link to Post'] = df[url_col]
    elif 'Link to Video' in df.columns:
        df['Link to Post'] = df['Link to Video']

    # Ensure Post Type exists
    if 'Post Type' not in df.columns:
        df['Post Type'] = 'Video'  # TikTok

    # Ensure Hour exists
    if 'Hour' not in df.columns:
        df['Hour'] = ''

    # Build output column order
    base_cols = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date',
                 'Month', 'Week', 'Hour', 'Post Type', 'Link to Post',
                 'Pillar', 'Topic', 'Angle', 'Confidence']

    if metric_cols:
        out_cols = base_cols + [c for c in metric_cols if c in df.columns]
    else:
        # Use all remaining numeric/metric columns
        used = set(base_cols + ['Link to Video', 'Video Image', 'Post Image', url_col])
        remaining = [c for c in df.columns if c not in used]
        out_cols = base_cols + remaining

    # Filter to existing columns only
    out_cols = [c for c in out_cols if c in df.columns]

    output_path = os.path.join(OUTPUT_DIR, output_name)
    df[out_cols].to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"\nSaved to: {output_path}")

    # Print summary
    print(f"\n--- Pillar Distribution ---")
    pillar_dist = df['Pillar'].value_counts()
    for p, count in pillar_dist.items():
        print(f"  {p}: {count} ({count/total*100:.1f}%)")

    print(f"\n--- Confidence Distribution ---")
    conf_dist = df['Confidence'].value_counts()
    for c, count in conf_dist.items():
        print(f"  {c}: {count} ({count/total*100:.1f}%)")

    print(f"\n--- Top 10 Topic/Angle ---")
    ta = df.groupby(['Topic', 'Angle']).size().sort_values(ascending=False).head(10)
    for (t, a), count in ta.items():
        print(f"  {t} > {a}: {count}")

    return df


# ============================================================
# SPECIAL: Merge new VN MaziiVN posts into existing audit
# ============================================================

def audit_vn_mazii_vn_merge():
    """Merge new posts from MaziiVN XLSX into existing audit CSV."""
    print(f"\n{'='*60}")
    print(f"MERGING: VN FB MaziiVN — adding new posts to existing audit")
    print(f"{'='*60}")

    existing = pd.read_csv(os.path.join(OUTPUT_DIR, 'audit_facebook_mazii_vn.csv'), encoding='utf-8-sig')
    print(f"Existing audit: {len(existing)} posts")

    new_data = pd.read_csv(os.path.join(DATA_DIR, f'{FP}VN_FBPage_MaziiVN_2025032026.csv'))
    print(f"New XLSX: {len(new_data)} posts")

    # Find posts in XLSX not in audit (by URL)
    existing_urls = set()
    if 'Link to Post' in existing.columns:
        existing_urls = set(existing['Link to Post'].dropna().astype(str))

    new_urls = set()
    if 'Link to Post' in new_data.columns:
        new_urls = set(new_data['Link to Post'].dropna().astype(str))

    missing_urls = new_urls - existing_urls
    print(f"New posts to add: {len(missing_urls)}")

    if len(missing_urls) == 0:
        print("No new posts to add.")
        return existing

    new_posts = new_data[new_data['Link to Post'].astype(str).isin(missing_urls)].copy()

    # Classify new posts
    pillars, topics, angles, confidences = [], [], [], []
    for _, row in new_posts.iterrows():
        p, t, a, c = classify_post(row.get('Content', ''), str(row.get('Post Type', '')), 'Facebook')
        pillars.append(p)
        topics.append(t)
        angles.append(a)
        confidences.append(c)

    new_posts['Pillar'] = pillars
    new_posts['Topic'] = topics
    new_posts['Angle'] = angles
    new_posts['Confidence'] = confidences
    new_posts['Channel'] = 'Mazii VN (MaziiVN)'
    new_posts['Platform'] = 'Facebook'
    new_posts['Country'] = 'VN'
    new_posts = derive_time_cols(new_posts)

    # Ensure existing has Confidence and Channel columns
    if 'Confidence' not in existing.columns:
        existing['Confidence'] = 'High'
    if 'Channel' not in existing.columns:
        existing['Channel'] = 'Mazii VN (MaziiVN)'
    if 'Platform' not in existing.columns:
        existing['Platform'] = 'Facebook'
    if 'Country' not in existing.columns:
        existing['Country'] = 'VN'

    # Align columns
    common_cols = list(existing.columns)
    for col in common_cols:
        if col not in new_posts.columns:
            new_posts[col] = ''

    merged = pd.concat([existing, new_posts[common_cols]], ignore_index=True)
    if 'Creation Date' in merged.columns:
        merged['Creation Date'] = pd.to_datetime(merged['Creation Date'], errors='coerce')
    merged = merged.sort_values('Creation Date').reset_index(drop=True)

    output_path = os.path.join(OUTPUT_DIR, 'audit_facebook_mazii_vn.csv')
    merged.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"Merged and saved: {len(merged)} total posts ({len(missing_urls)} new)")

    # Print new posts summary
    print(f"\n--- New Posts Pillar Distribution ---")
    for p, count in pd.Series(pillars).value_counts().items():
        print(f"  {p}: {count}")

    return merged


# ============================================================
# MAIN — Run all audits
# ============================================================

if __name__ == '__main__':
    print("=" * 60)
    print("MAZII SOCIAL MEDIA AUDIT — ALL PAGES")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    fb_metrics = ['Total Reach', '%Organic Reach', 'Engagement Rate',
                  'Total Impression', 'Total Reaction', 'Like on Post',
                  'Comment on Post', 'Share on Post']

    ig_metrics = ['Total View', 'Total Reach', 'Engagement Rate',
                  'Total Interaction', 'Total Like', 'Total Share',
                  'Total Save', 'Total Comment']

    tiktok_metrics = ['Duration', 'Avg Watch Time/Reach', 'Total View',
                      'Total Reach', 'Engagement Rate', 'Like', 'Share',
                      'Comment', 'Favorite', 'Profile View', 'New Follower']

    results = {}

    # 1. VN FB MaziiVN — merge new posts
    try:
        results['vn_fb_mazii_vn'] = audit_vn_mazii_vn_merge()
    except Exception as e:
        print(f"ERROR VN FB MaziiVN: {e}")

    # 2. VN FB Mazii (old page)
    try:
        results['vn_fb_mazii'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}VN_FBPage_Mazii_2025032026.csv'),
            'Mazii VN (Mazii)', 'Facebook', 'VN',
            'audit_facebook_mazii.csv',
            metric_cols=fb_metrics)
    except Exception as e:
        print(f"ERROR VN FB Mazii: {e}")

    # 3. VN TikTok
    try:
        results['vn_tiktok'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}VN_TikTokPage_2025032026.csv'),
            'Mazii VN', 'TikTok', 'VN',
            'audit_tiktok_mazii_vn.csv',
            url_col='Link to Video',
            metric_cols=tiktok_metrics)
    except Exception as e:
        print(f"ERROR VN TikTok: {e}")

    # 4. TW Facebook
    try:
        results['tw_fb'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}TW_FBPage_2025032026.csv'),
            'Mazii TW', 'Facebook', 'TW',
            'audit_facebook_mazii_tw.csv',
            metric_cols=fb_metrics)
    except Exception as e:
        print(f"ERROR TW FB: {e}")

    # 5. TW Instagram
    try:
        results['tw_ig'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}TW_IGPage_2025032026.csv'),
            'Mazii TW', 'Instagram', 'TW',
            'audit_instagram_mazii_tw.csv',
            metric_cols=ig_metrics)
    except Exception as e:
        print(f"ERROR TW IG: {e}")

    # 6. EN Facebook
    try:
        results['en_fb'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}EN_FBPage_2025032026.csv'),
            'Mazii EN', 'Facebook', 'EN',
            'audit_facebook_mazii_en.csv',
            metric_cols=fb_metrics)
    except Exception as e:
        print(f"ERROR EN FB: {e}")

    # 7. EN Instagram
    try:
        results['en_ig'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}EN_IGPage_2025032026.csv'),
            'Mazii EN', 'Instagram', 'EN',
            'audit_instagram_mazii_en.csv',
            metric_cols=ig_metrics)
    except Exception as e:
        print(f"ERROR EN IG: {e}")

    # 8. ID Instagram
    try:
        results['id_ig'] = audit_file(
            os.path.join(DATA_DIR, f'{FP}ID_IGPage_2025032026.csv'),
            'Mazii ID', 'Instagram', 'ID',
            'audit_instagram_mazii_id.csv',
            metric_cols=ig_metrics)
    except Exception as e:
        print(f"ERROR ID IG: {e}")

    # ============================================================
    # FINAL SUMMARY
    # ============================================================
    print(f"\n\n{'='*60}")
    print("FINAL SUMMARY — ALL AUDITS")
    print(f"{'='*60}")

    total_posts = 0
    for name, df in results.items():
        if df is not None:
            n = len(df)
            total_posts += n
            print(f"  {name}: {n} posts")

    print(f"\n  TOTAL: {total_posts} posts audited")
    print(f"\nOutput files in: {OUTPUT_DIR}")

    for f in sorted(os.listdir(OUTPUT_DIR)):
        if f.endswith('.csv'):
            size = os.path.getsize(os.path.join(OUTPUT_DIR, f))
            print(f"  {f} ({size/1024:.0f} KB)")
