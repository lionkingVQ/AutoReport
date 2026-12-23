"""
Audit new posts from MaziiVN Facebook page.
Reads existing audit CSV + new XLSX, finds unaudited posts, classifies them,
and writes a merged CSV.
"""
import csv, sys, io, os, re
from collections import Counter
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

try:
    import pandas as pd
    import openpyxl
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pandas', 'openpyxl'])
    import pandas as pd

# ── Paths ──
AUDIT_CSV = 'D:/eUp/Mazii/Raw Data/Social Data/Audited/audit_facebook_mazii_vn.csv'
NEW_XLSX  = 'D:/eUp/Mazii/Raw Data/Social Data/MA_VN_FBPage_MaziiVN_2025032026.csv'
OUTPUT    = AUDIT_CSV  # overwrite

# ── 1. Read existing audit ──
audit_df = pd.read_csv(AUDIT_CSV, encoding='utf-8')
print(f"Existing audit: {len(audit_df)} rows")
print(f"Audit columns: {audit_df.columns.tolist()}")

# ── 2. Read new XLSX ──
new_df = pd.read_csv(NEW_XLSX)
print(f"\nNew XLSX: {len(new_df)} rows")
print(f"XLSX columns: {new_df.columns.tolist()}")

# ── 3. Normalize link columns for matching ──
def normalize_link(link):
    """Strip whitespace, trailing slashes, and ensure consistent format."""
    if pd.isna(link):
        return ''
    return str(link).strip().rstrip('/')

audit_df['_link_norm'] = audit_df['Link to Post'].apply(normalize_link)
new_df['_link_norm'] = new_df['Link to Post'].apply(normalize_link)

existing_links = set(audit_df['_link_norm'].values)
print(f"Unique links in audit: {len(existing_links)}")

# ── 4. Find new posts ──
mask_new = ~new_df['_link_norm'].isin(existing_links) & (new_df['_link_norm'] != '')
new_posts = new_df[mask_new].copy()
print(f"New posts to classify: {len(new_posts)}")

if len(new_posts) == 0:
    print("No new posts found. Exiting.")
    sys.exit(0)

# Show date range of new posts
print(f"New posts date range: {new_posts['Creation Date'].min()} to {new_posts['Creation Date'].max()}")

# ── 5. Extract existing taxonomy ──
pillar_values = audit_df['Pillar'].dropna().unique().tolist()
topic_values = audit_df['Topic'].dropna().unique().tolist()
angle_values = audit_df['Angle'].dropna().unique().tolist()

print(f"\n=== EXISTING TAXONOMY ===")
print(f"Pillars: {sorted(set(p.strip() for p in pillar_values if p.strip()))}")
print(f"Topics: {sorted(set(t.strip() for t in topic_values if t.strip()))}")
print(f"Angles: {sorted(set(a.strip() for a in angle_values if a.strip()))}")

# ── 6. Classification logic ──
def classify_post(content, post_type=''):
    """Classify a post based on its content text."""
    if pd.isna(content):
        content = ''
    content_lower = content.lower().strip()

    # Default
    pillar, topic, angle, confidence = 'Other', 'Other', 'Other', 'Low'

    # ── SALE posts ──
    sale_keywords = ['ưu đãi', 'giảm giá', 'khuyến mãi', 'sale', 'flash sale',
                     'mua ngay', 'đăng ký ngay', 'premium', 'gói học', 'combo',
                     'miễn phí', 'free', 'tặng', 'voucher', 'coupon', 'mã giảm',
                     'black friday', 'deal', 'giá sốc', 'thanh toán']
    sale_main_keywords = ['premium', 'gói học', 'combo học', 'mazii premium',
                          'nâng cấp', 'đăng ký premium', 'gói pro', 'gói vip']
    sale_support_keywords = ['ưu đãi', 'giảm giá', 'khuyến mãi', 'sale', 'flash sale',
                             'voucher', 'coupon', 'mã giảm', 'deal', 'black friday']

    # ── PRODUCT posts ──
    product_keywords = ['tính năng', 'cập nhật', 'update', 'phiên bản', 'version',
                        'tra cứu', 'flashcard', 'từ điển', 'app mazii', 'tải app',
                        'download', 'cài đặt', 'giao diện', 'tính năng mới',
                        'mazii đã', 'mazii vừa', 'mazii ra mắt']

    # ── FUN posts ──
    fun_troll_keywords = ['=))', 'lol', 'haha', 'meme', 'nhầm', 'sai', 'fail',
                          'đau', 'khóc', 'troll', 'bựa', 'hề', 'funny', 'cười',
                          'comedia', 'drama', '🤣', '😂', '💀', 'ráng', 'cố lên',
                          'mood', 'khi bạn', 'ai cũng', 'be like', 'pov']
    fun_anime_keywords = ['anime', 'manga', 'waifu', 'husbando', 'otaku', 'cosplay',
                          'one piece', 'naruto', 'dragon ball', 'ghibli', 'miku',
                          'doraemon', 'conan', 'jujutsu', 'demon slayer', 'attack on titan',
                          'spy x family', 'oshi no ko', 'chainsaw']
    fun_trend_keywords = ['trend', 'viral', 'hot', 'gen z', 'tiktok']
    fun_unique_jp_keywords = ['lạ', 'thú vị', 'có biết', 'bạn biết', 'sự thật',
                              'weird', 'kỳ lạ', 'đặc biệt', 'khác biệt']

    # ── USEFUL posts ──
    useful_vocab_keywords = ['từ vựng', 'vocabulary', 'vocab', 'kanji', 'chữ hán',
                             'hiragana', 'katakana', 'đọc là', 'nghĩa là', 'có nghĩa',
                             'từ này', 'học từ', 'cách đọc', 'cách viết']
    useful_grammar_keywords = ['ngữ pháp', 'grammar', 'mẫu câu', 'cấu trúc', 'cách dùng',
                               'phân biệt', 'so sánh', 'ví dụ', '文法', 'bunpou']
    useful_jlpt_keywords = ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5', 'thi jlpt',
                            'ôn thi', 'luyện thi', 'đề thi', 'kỳ thi']
    useful_tips_keywords = ['tips', 'mẹo', 'bí kíp', 'cách học', 'phương pháp',
                            'kinh nghiệm', 'chia sẻ', 'hướng dẫn']

    # ── NEWS posts ──
    news_keywords = ['nhật bản', 'japan', 'tokyo', 'osaka', 'hokkaido',
                     'tin tức', 'sự kiện', 'lễ hội', 'festival', 'văn hóa',
                     'đời sống', 'xã hội', 'du học', 'visa', 'xuất khẩu lao động',
                     'việc làm', 'tuyển dụng']
    news_culture_keywords = ['văn hóa', 'truyền thống', 'phong tục', 'lễ hội',
                             'kimono', 'samurai', 'ninja', 'matsuri', 'obon',
                             'hanami', 'sakura', 'tea ceremony', 'onsen']

    # ── ENGAGE posts ──
    engage_keywords = ['comment', 'bình luận', 'tag bạn', 'chia sẻ', 'like',
                       'react', 'vote', 'poll', 'quiz', 'đố', 'trả lời',
                       'hỏi đáp', 'q&a', 'minigame', 'game', 'thử thách',
                       'challenge', 'bạn thì sao', 'còn bạn', 'ý kiến']
    engage_remind_keywords = ['nhắc nhở', 'remind', 'đừng quên', 'nhớ', 'lưu ý',
                              'chú ý', 'quan trọng', 'deadline', 'hạn chót']

    # ── Scoring system ──
    scores = {
        'Sale_main': 0, 'Sale_support': 0,
        'Product': 0,
        'Fun_troll': 0, 'Fun_anime': 0, 'Fun_trend': 0, 'Fun_unique': 0,
        'Useful_vocab': 0, 'Useful_grammar': 0, 'Useful_jlpt': 0, 'Useful_tips': 0,
        'News_life': 0, 'News_culture': 0,
        'Engage_interact': 0, 'Engage_remind': 0, 'Engage_minigame': 0,
    }

    for kw in sale_main_keywords:
        if kw in content_lower:
            scores['Sale_main'] += 2
    for kw in sale_support_keywords:
        if kw in content_lower:
            scores['Sale_support'] += 2
    for kw in product_keywords:
        if kw in content_lower:
            scores['Product'] += 2
    for kw in fun_troll_keywords:
        if kw in content_lower:
            scores['Fun_troll'] += 1
    for kw in fun_anime_keywords:
        if kw in content_lower:
            scores['Fun_anime'] += 2
    for kw in fun_trend_keywords:
        if kw in content_lower:
            scores['Fun_trend'] += 1.5
    for kw in fun_unique_jp_keywords:
        if kw in content_lower:
            scores['Fun_unique'] += 1
    for kw in useful_vocab_keywords:
        if kw in content_lower:
            scores['Useful_vocab'] += 2
    for kw in useful_grammar_keywords:
        if kw in content_lower:
            scores['Useful_grammar'] += 2
    for kw in useful_jlpt_keywords:
        if kw in content_lower:
            scores['Useful_jlpt'] += 2
    for kw in useful_tips_keywords:
        if kw in content_lower:
            scores['Useful_tips'] += 1.5
    for kw in news_keywords:
        if kw in content_lower:
            scores['News_life'] += 1.5
    for kw in news_culture_keywords:
        if kw in content_lower:
            scores['News_culture'] += 2
    for kw in engage_keywords:
        if kw in content_lower:
            scores['Engage_interact'] += 1.5
    for kw in engage_remind_keywords:
        if kw in content_lower:
            scores['Engage_remind'] += 1.5

    # Minigame detection
    if any(kw in content_lower for kw in ['minigame', 'game', 'quiz', 'đố']):
        scores['Engage_minigame'] += 3

    # Short content heuristics (memes, troll posts tend to be short)
    content_len = len(content_lower)
    if content_len < 80 and content_len > 0:
        scores['Fun_troll'] += 1

    # Reels/Video heuristics
    if post_type and 'reel' in str(post_type).lower():
        scores['Fun_troll'] += 1  # reels are often fun content

    # Find best match
    best_cat = max(scores, key=scores.get)
    best_score = scores[best_cat]

    if best_score == 0:
        # No keywords matched at all
        if content_len < 50 and content_len > 0:
            pillar, topic, angle = 'Fun', 'f. troll', 'troll ngôn ngữ'
            confidence = 'Low'
        else:
            pillar, topic, angle = 'Other', 'Other', 'Other'
            confidence = 'Low'
        return pillar, topic, angle, confidence

    # Determine confidence
    if best_score >= 6:
        confidence = 'High'
    elif best_score >= 3:
        confidence = 'Medium'
    else:
        confidence = 'Low'

    # Map category to Pillar/Topic/Angle
    category_map = {
        'Sale_main':        ('Sale', 's. chính', 's. chính'),
        'Sale_support':     ('Sale', 's. bổ trợ', 's. bổ trợ'),
        'Product':          ('Product', 'p. tính năng', 'p. tính năng'),
        'Fun_troll':        ('Fun', 'f. troll', 'troll ngôn ngữ'),
        'Fun_anime':        ('Fun', 'f. anime', 'troll anime'),
        'Fun_trend':        ('Fun', 'f. trend', 'trend vn'),
        'Fun_unique':       ('Fun', 'f. độc lạ NB', 'quirky things'),
        'Useful_vocab':     ('Useful', 'u. từ vựng', 'topic listing'),
        'Useful_grammar':   ('Useful', 'u. ngữ pháp', 'thông tin'),
        'Useful_jlpt':      ('Useful', 'u. jlpt', 'thông tin'),
        'Useful_tips':      ('Useful', 'u. tips', 'thông tin'),
        'News_life':        ('News jp', 'n. đời sống jp', 'n. đời sống jp'),
        'News_culture':     ('News jp', 'n. văn hóa jp', 'n. văn hóa jp'),
        'Engage_interact':  ('Engage', 'e. tương tác', 'e. tương tác'),
        'Engage_remind':    ('Engage', 'e. tương tác', 'remind'),
        'Engage_minigame':  ('Engage', 'e. minigame', 'e. minigame'),
    }

    pillar, topic, angle = category_map.get(best_cat, ('Other', 'Other', 'Other'))

    # ── Refine Fun subcategories ──
    if pillar == 'Fun':
        # Check for more specific Fun subcategories
        if scores['Fun_anime'] > scores['Fun_troll'] and scores['Fun_anime'] >= 2:
            topic, angle = 'f. anime', 'troll anime'
        elif scores['Fun_trend'] > scores['Fun_troll'] and scores['Fun_trend'] >= 2:
            topic, angle = 'f. trend', 'trend vn'
        elif scores['Fun_unique'] > scores['Fun_troll'] and scores['Fun_unique'] >= 2:
            topic, angle = 'f. độc lạ NB', 'quirky things'
        # Refine troll subcategories
        elif topic == 'f. troll':
            if any(kw in content_lower for kw in ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5', 'thi']):
                angle = 'troll jlpt'
            elif any(kw in content_lower for kw in ['anime', 'manga', 'waifu']):
                angle = 'troll anime'
                topic = 'f. anime'
            elif any(kw in content_lower for kw in ['bản thân', 'mood', 'khi mình', 'tui']):
                angle = 'troll bản thân'

    # ── Refine Useful: distinguish JLPT angle ──
    if pillar == 'Useful' and topic == 'u. từ vựng':
        if any(kw in content_lower for kw in ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5']):
            angle = 'jlpt vocab'

    # ── Refine News ──
    if pillar == 'News jp':
        if scores['News_culture'] > scores['News_life']:
            topic, angle = 'n. văn hóa jp', 'n. văn hóa jp'
        elif any(kw in content_lower for kw in ['du học', 'visa', 'xuất khẩu', 'tuyển dụng', 'việc làm']):
            topic, angle = 'n. du học/việc làm', 'n. du học/việc làm'

    return pillar, topic, angle, confidence


# ── 7. Classify new posts ──
print(f"\n=== CLASSIFYING {len(new_posts)} NEW POSTS ===")

classifications = []
for idx, row in new_posts.iterrows():
    content = str(row.get('Content', ''))
    post_type = str(row.get('Post Type', ''))
    pillar, topic, angle, confidence = classify_post(content, post_type)
    classifications.append({
        'idx': idx,
        'Pillar': pillar,
        'Topic': topic,
        'Angle': angle,
        'Confidence': confidence,
    })

# ── 8. Build new posts dataframe with required columns ──
# Map XLSX columns to audit CSV columns
# XLSX columns: Content, Creation Date, Post Type, Total Reach, %Organic Reach, ER, Impression, Reaction, Like on Post, Comment on Post, Share on Post, Link to Post
# Audit columns: Content, Creation Date, Month, Hour, Post Type, Link to Post, Total Reach, %Organic Reach, ER, Impression, Reaction, Like on Post, Comment on Post, Share on Post, Pillar, Topic, Angle, Idea, Concept/Format, Note, Week

new_rows = []
for i, (idx, row) in enumerate(new_posts.iterrows()):
    cl = classifications[i]

    # Parse date for Month, Week, Hour
    creation_date = row.get('Creation Date', '')
    month = ''
    week = ''
    hour = ''

    if pd.notna(creation_date):
        try:
            if isinstance(creation_date, str):
                # Try multiple date formats
                for fmt in ['%d/%m/%Y', '%Y-%m-%d', '%m/%d/%Y', '%d-%m-%Y']:
                    try:
                        dt = datetime.strptime(creation_date.strip(), fmt)
                        break
                    except ValueError:
                        continue
                else:
                    dt = pd.to_datetime(creation_date)
            else:
                dt = pd.to_datetime(creation_date)

            if hasattr(dt, 'month'):
                month = str(dt.month)
                week = str(dt.isocalendar()[1])
                hour = str(dt.hour) if hasattr(dt, 'hour') and dt.hour != 0 else ''
        except:
            pass

    # Format creation date as dd/mm/yyyy to match existing audit
    date_str = ''
    if pd.notna(creation_date):
        try:
            if isinstance(creation_date, str):
                date_str = creation_date
            else:
                dt_val = pd.to_datetime(creation_date)
                date_str = dt_val.strftime('%d/%m/%Y')
                if dt_val.hour != 0:
                    hour = str(dt_val.hour)
        except:
            date_str = str(creation_date)

    new_row = {
        'Content': row.get('Content', ''),
        'Creation Date': date_str,
        'Month': month,
        'Hour': hour if hour else row.get('Hour', ''),
        'Post Type': row.get('Post Type', ''),
        'Link to Post': row.get('Link to Post', ''),
        'Total Reach': row.get('Total Reach', ''),
        '%Organic Reach': row.get('%Organic Reach', ''),
        'ER': row.get('ER', ''),
        'Impression': row.get('Impression', ''),
        'Reaction': row.get('Reaction', ''),
        'Like on Post': row.get('Like on Post', ''),
        'Comment on Post': row.get('Comment on Post', ''),
        'Share on Post': row.get('Share on Post', ''),
        'Pillar': cl['Pillar'],
        'Topic': cl['Topic'],
        'Angle': cl['Angle'],
        'Confidence': cl['Confidence'],
        'Idea': '',
        'Concept/Format': '',
        'Note': '',
        'Week': week,
    }
    new_rows.append(new_row)

new_classified_df = pd.DataFrame(new_rows)

# ── 9. Add Confidence column to existing audit if missing ──
if 'Confidence' not in audit_df.columns:
    audit_df['Confidence'] = 'High'  # existing manually audited posts get High confidence

# ── 10. Ensure both dataframes have the same columns ──
output_columns = ['Content', 'Creation Date', 'Month', 'Hour', 'Post Type', 'Link to Post',
                  'Total Reach', '%Organic Reach', 'ER', 'Impression', 'Reaction',
                  'Like on Post', 'Comment on Post', 'Share on Post',
                  'Pillar', 'Topic', 'Angle', 'Confidence', 'Idea', 'Concept/Format', 'Note', 'Week']

for col in output_columns:
    if col not in audit_df.columns:
        audit_df[col] = ''
    if col not in new_classified_df.columns:
        new_classified_df[col] = ''

# Drop temp columns
audit_df = audit_df.drop(columns=['_link_norm'], errors='ignore')

# ── 11. Merge: existing audit + new posts ──
merged_df = pd.concat([audit_df[output_columns], new_classified_df[output_columns]], ignore_index=True)

# Sort by Creation Date (newest first)
def parse_date_for_sort(d):
    if pd.isna(d) or str(d).strip() == '':
        return pd.Timestamp.min
    try:
        return pd.to_datetime(d, format='%d/%m/%Y')
    except:
        try:
            return pd.to_datetime(d)
        except:
            return pd.Timestamp.min

merged_df['_sort_date'] = merged_df['Creation Date'].apply(parse_date_for_sort)
merged_df = merged_df.sort_values('_sort_date', ascending=False).drop(columns=['_sort_date'])
merged_df = merged_df.reset_index(drop=True)

# ── 12. Write output ──
merged_df.to_csv(OUTPUT, index=False, encoding='utf-8')
print(f"\nOutput written to: {OUTPUT}")
print(f"Total posts in merged file: {len(merged_df)}")

# ── 13. Summary ──
print(f"\n{'='*60}")
print(f"AUDIT SUMMARY")
print(f"{'='*60}")
print(f"Existing audited posts:  {len(audit_df)}")
print(f"New posts classified:    {len(new_classified_df)}")
print(f"Total merged posts:      {len(merged_df)}")

print(f"\n--- New Posts: Pillar Distribution ---")
new_pillar_counts = Counter(new_classified_df['Pillar'])
for p, c in new_pillar_counts.most_common():
    print(f"  {p}: {c}")

print(f"\n--- New Posts: Topic Distribution ---")
new_topic_counts = Counter(new_classified_df['Topic'])
for t, c in new_topic_counts.most_common():
    print(f"  {t}: {c}")

print(f"\n--- New Posts: Confidence Distribution ---")
conf_counts = Counter(new_classified_df['Confidence'])
for conf, c in conf_counts.most_common():
    print(f"  {conf}: {c}")

# Check for new taxonomy values
existing_pillars = set(p.strip() for p in pillar_values if isinstance(p, str) and p.strip())
existing_topics = set(t.strip() for t in topic_values if isinstance(t, str) and t.strip())
existing_angles = set(a.strip() for a in angle_values if isinstance(a, str) and a.strip())

new_pillars = set(new_classified_df['Pillar']) - existing_pillars
new_topics = set(new_classified_df['Topic']) - existing_topics
new_angles = set(new_classified_df['Angle']) - existing_angles

if new_pillars or new_topics or new_angles:
    print(f"\n--- Taxonomy Changes ---")
    if new_pillars:
        print(f"  New Pillars: {new_pillars}")
    if new_topics:
        print(f"  New Topics: {new_topics}")
    if new_angles:
        print(f"  New Angles: {new_angles}")
else:
    print(f"\n--- No new taxonomy values added ---")

# Show some example classifications
print(f"\n--- Sample New Classifications (first 10) ---")
for i, row in new_classified_df.head(10).iterrows():
    content_preview = str(row['Content'])[:60].replace('\n', ' ')
    print(f"  [{row['Confidence']}] {row['Pillar']}/{row['Topic']}/{row['Angle']}")
    print(f"    Content: {content_preview}...")
    print()
