"""
Audit Facebook Mazii EN — Specialized classifier for quiz-heavy EN Facebook page.
Combines base classification + EN-specific reclassification in single pass.
"""
import argparse
import pandas as pd
import re
import os
import sys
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


sys.stdout.reconfigure(encoding='utf-8')

INPUT_FILE = str(raw_dir("Social Data", "Raw Data", f"{FP}EN_FBPage_2025032026.csv", code=PROJECT))
OUTPUT_FILE = _resolve_out(str(raw_dir("Social Data", "Audited", "audit_facebook_mazii_en.csv", code=PROJECT)))
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

CHANNEL = "Mazii EN"
PLATFORM = "Facebook"
COUNTRY = "EN"


def classify_en_fb(content, post_type=""):
    """
    Classify EN FB post. This page is quiz-heavy (63.5% Engage historically).
    - Null/very short content with Japanese chars -> likely image quiz
    - English educational content -> Useful
    - Meme/humor -> Fun
    - Product/sale -> Product/Sale
    """
    if pd.isna(content) or str(content).strip() == "":
        # EN FB page is heavily quiz-focused; null-content posts are typically image quizzes
        return "Engage", "e. quiz", "image quiz", "Medium"

    text = str(content).lower().strip()
    original_text = str(content).strip()
    confidence = "High"

    if len(text) < 20:
        confidence = "Medium"

    # === CAMPAIGN (check first) ===
    camp_keywords = ['new year', 'christmas', 'halloween', 'valentine', 'easter',
                     'lunar', 'challenge', 'campaign', 'event', 'holiday season',
                     'teacher', 'thanksgiving']
    for kw in camp_keywords:
        if kw in text:
            return "Camp", "c. event", kw.replace(' ', '_'), confidence

    # === SALE ===
    sale_keywords = ['discount', 'offer', 'sale', 'buy now', 'upgrade', 'pricing',
                     'price', 'premium', 'subscription', 'free trial', '%off', '% off',
                     'coupon', 'deal', 'limited time', 'promo']
    for kw in sale_keywords:
        if kw in text:
            return "Sale", "s. chinh", "promotion", confidence

    # === PRODUCT ===
    product_keywords = ['feature', 'update', 'version', 'mazii app', 'notebook',
                        'flashcard', 'download mazii', 'check mazii', 'in the bio',
                        'download app', 'app store', 'google play', 'new feature',
                        'kaiwa', 'image search']
    for kw in product_keywords:
        if kw in text:
            if any(sk in text for sk in sale_keywords):
                return "Sale", "s. chinh", "promotion", confidence
            return "Product", "p. chinh", "feature", confidence

    # === ENGAGE — Quiz patterns (dominant on this page) ===

    # "Solve this" pattern
    if 'solve this' in text or 'solve the' in text:
        return "Engage", "e. quiz", "solve puzzle", "High"

    # "What is this" / "What does this mean"
    if 'what is this' in text or 'what does this mean' in text:
        return "Engage", "e. quiz", "identify kanji", "High"

    # "Which one" / "Pick the correct"
    if 'which one' in text or 'pick the correct' in text or 'choose the correct' in text:
        return "Engage", "e. quiz", "pick correct", "High"

    # "Can you" + question mark (quiz format)
    if 'can you' in text and '?' in text:
        return "Engage", "e. quiz", "challenge quiz", "High"

    # "Word starting with X" / word game
    if 'word starting with' in text or 'word that starts with' in text or 'word game' in text:
        return "Engage", "e. quiz", "word game", "High"

    # "Guess" pattern
    if 'guess' in text:
        return "Engage", "e. quiz", "guess quiz", "High"

    # "Do you know" quiz
    if 'do you know' in text and '?' in text:
        return "Engage", "e. quiz", "knowledge quiz", "High"

    # "How do you say" / "How to say"
    if ('how do you say' in text or 'how to say' in text) and '?' in text:
        return "Engage", "e. quiz", "translation quiz", "High"

    # Poll / vote
    if any(kw in text for kw in ['vote', 'poll', 'a or b', 'option a', 'option b']):
        return "Engage", "e. poll", "poll", "High"

    # Kanji/word quiz: Japanese chars + heart/choice patterns
    if re.search(r'[\u3040-\u9fff].*[\u3040-\u9fff]', text) and len(text) < 60:
        if any(c in text for c in ['❤', '💕', '♥', 'heart']):
            return "Engage", "e. quiz", "pick correct kanji", "High"
        if '?' in text or '？' in text:
            return "Engage", "e. quiz", "kanji quiz", "High"
        # Short Japanese-only content is typically quiz image
        return "Engage", "e. quiz", "kanji quiz", "Medium"

    # Questions in Japanese with question mark
    if re.search(r'[\u3040-\u309f\u30a0-\u30ff\u4e00-\u9fff].*[？?]', text):
        return "Engage", "e. quiz", "japanese question", "High"

    # Answer/comment engagement
    if any(kw in text for kw in ['comment your answer', 'answer in comment', 'drop your answer',
                                   'tell us in comment', 'comment below']):
        return "Engage", "e. quiz", "comment engagement", "High"

    # === NEWS ===
    news_keywords = ['news', 'breaking', 'japan just', 'japanese government',
                     'devastation', 'nation can rise', 'dignity', 'earthquake',
                     'tsunami', 'government announced']
    for kw in news_keywords:
        if kw in text:
            return "News jp", "n. tin tuc", "news", confidence

    # === USEFUL ===

    # JLPT specific
    jlpt_keywords = ['jlpt', 'n1', 'n2', 'n3', 'n4', 'n5', 'exam', 'test prep']
    if any(kw in text for kw in jlpt_keywords):
        # Check if it's inspire/story
        if any(kw in text for kw in ['pass', 'journey', 'story', 'success', 'from zero', 'experience']):
            return "Useful", "u. jlpt", "inspire", confidence
        return "Useful", "u. jlpt", "thong tin", confidence

    # Vocabulary / word lists
    vocab_keywords = ['vocabulary', 'vocab', 'kanji', 'word list', 'words in japanese',
                      'basic japanese words', 'basic japanese phrase', 'phrase list',
                      'phrases for you', 'common words', 'daily words',
                      'quantity words', 'opposite words', 'question words',
                      'words that express', 'internet text slang',
                      'learn japanese']
    if any(kw in text for kw in vocab_keywords):
        return "Useful", "u. vocab", "word list", confidence

    # "X in Japanese" pattern (e.g. "Tastes in Japanese", "Colors in Japanese")
    if re.match(r'^[\w\s]+in japanese', text):
        return "Useful", "u. vocab", "topic vocab", "High"

    # Grammar
    grammar_keywords = ['grammar', 'sentence pattern', 'conjugation', 'particle',
                        'て form', 'ta form', 'te form', 'past tense']
    if any(kw in text for kw in grammar_keywords):
        return "Useful", "u. ngu phap", "grammar point", confidence

    # Tips / how-to
    tips_keywords = ['tips', 'how to', 'method', 'strategy', 'technique', 'trick',
                     'surprising japanese', 'interesting japanese', 'say sorry like',
                     'useful phrases', 'secret', 'guide']
    if any(kw in text for kw in tips_keywords):
        return "Useful", "u. tips", "general", confidence

    # === FUN ===

    # Meme/troll indicators
    troll_keywords = ['😂', '🤣', 'haha', 'lol', 'meme', 'troll', 'be like',
                      'pov:', 'when you', 'relatable', 'mood', 'literally me',
                      '#funny', '#entertainment', '#humor', 'bruh']
    if any(kw in text for kw in troll_keywords):
        # Sub-classify
        if any(kw in text for kw in ['jlpt', 'exam', 'study', 'kanji']):
            return "Fun", "f. meme", "study humor", confidence
        if any(kw in text for kw in ['anime', 'manga', 'naruto', 'one piece']):
            return "Fun", "f. meme", "anime humor", confidence
        return "Fun", "f. meme", "relatable", confidence

    # Anime references
    anime_keywords = ['anime', 'manga', 'one piece', 'naruto', 'demon slayer',
                      'jujutsu', 'attack on titan', 'spy x family', 'doraemon',
                      'dragon ball', 'studio ghibli', 'miyazaki']
    if any(kw in text for kw in anime_keywords):
        return "Fun", "f. culture", "anime", confidence

    # Japan culture / quirky
    culture_keywords = ['only in japan', 'japan has', 'japanese culture',
                        'interesting fact', 'when japanese say', '#realjapanese',
                        'japanese people', 'in japan', 'japan is', 'japanese is']
    if any(kw in text for kw in culture_keywords):
        return "Fun", "f. culture", "japan culture", confidence

    # Yamete / pop culture references
    if any(kw in text for kw in ['yamete', 'nani', 'sugoi', 'kawaii', 'senpai']):
        return "Fun", "f. meme", "pop culture", confidence

    # Hashtag-only content
    if text.startswith('#') and len(text.split()) < 10:
        if any(h in text for h in ['#jlpt', '#n1', '#n2', '#n3', '#n4', '#n5']):
            return "Useful", "u. jlpt", "thong tin", "Medium"
        if any(h in text for h in ['#kanji', '#vocabulary', '#vocab']):
            return "Useful", "u. vocab", "word list", "Medium"
        if any(h in text for h in ['#quiz', '#game', '#challenge']):
            return "Engage", "e. quiz", "tagged quiz", "Medium"
        if any(h in text for h in ['#meme', '#funny']):
            return "Fun", "f. meme", "tagged meme", "Medium"
        return "Other", "o. hashtag only", "unclassified", "Low"

    # Quiz-like short text patterns (very common on this page)
    quiz_short_patterns = ['correct answer', "what's the correct", 'what is the correct',
                           "today's quiz", 'answer under', 'answer section',
                           'answer is', 'the answer']
    if any(kw in text for kw in quiz_short_patterns):
        return "Engage", "e. quiz", "quiz post", "High"

    # Meme patterns that weren't caught above
    meme_patterns = ['sometimes i just want', 'maybe you need', 'brilliant',
                     'genius', 'easy huh', 'japanese is powerful', 'opps',
                     'textbook is fun', 'keep an eye', 'forget what']
    if any(kw in text for kw in meme_patterns):
        return "Fun", "f. meme", "relatable", "High"

    # Short text with Japanese chars - likely quiz
    if re.search(r'[\u3040-\u9fff]', text) and len(text) < 30:
        return "Engage", "e. quiz", "kanji quiz", "Medium"

    # Long educational text
    if len(text) > 100 and any(kw in text for kw in ['learn', 'japanese', 'language', 'study']):
        return "Useful", "u. tips", "general", "Medium"

    # Short unclassified
    if len(text) < 30:
        return "Other", "o. unclassified", "short text", "Low"

    # Default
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


def run_anomaly_detection(df):
    """Run anomaly detection on the audited data."""
    total = len(df)
    print(f"\n{'='*60}")
    print("ANOMALY DETECTION")
    print(f"{'='*60}")

    anomalies = []

    # 1. Null content
    null_count = df['Content'].isna().sum()
    null_pct = null_count / total * 100
    print(f"\n[Check] Null content: {null_count} ({null_pct:.1f}%)")
    if null_pct > 20:
        anomalies.append(f"HIGH: {null_pct:.1f}% null content — typical for quiz-heavy FB page (image quizzes)")
        print(f"  -> FLAGGED: High null content, but expected for EN FB quiz format")

    # 2. Short content (<10 chars)
    non_null = df['Content'].dropna()
    short = (non_null.astype(str).str.len() < 10).sum()
    print(f"[Check] Short content (<10 chars): {short} ({short/total*100:.1f}%)")

    # 3. Duplicate captions
    dupes = non_null.duplicated().sum()
    dupe_pct = dupes / len(non_null) * 100 if len(non_null) > 0 else 0
    print(f"[Check] Duplicate captions: {dupes} ({dupe_pct:.1f}%)")
    if dupe_pct > 20:
        anomalies.append(f"MEDIUM: {dupe_pct:.1f}% duplicate captions")
        # Show top duplicates
        dup_vals = non_null[non_null.duplicated(keep=False)].value_counts().head(5)
        for val, cnt in dup_vals.items():
            print(f"    '{str(val)[:60]}...' x{cnt}")

    # 4. Single pillar dominance (>50%)
    pillar_dist = df['Pillar'].value_counts()
    top_pillar = pillar_dist.index[0]
    top_pct = pillar_dist.iloc[0] / total * 100
    print(f"\n[Check] Top pillar: {top_pillar} ({top_pct:.1f}%)")
    if top_pct > 50:
        anomalies.append(f"INFO: {top_pillar} dominates at {top_pct:.1f}% — consistent with known quiz-heavy profile")

    # 5. Confidence distribution
    conf_dist = df['Confidence'].value_counts()
    low_conf = conf_dist.get('Low', 0)
    low_pct = low_conf / total * 100
    print(f"[Check] Low confidence: {low_conf} ({low_pct:.1f}%)")
    if low_pct > 15:
        anomalies.append(f"MEDIUM: {low_pct:.1f}% low-confidence posts — may need manual review")

    # 6. Pillar-level reach anomalies
    print(f"\n[Check] Pillar reach comparison:")
    for pillar in pillar_dist.index:
        subset = df[df['Pillar'] == pillar]
        if 'Total Reach' in subset.columns and len(subset) > 0:
            avg_reach = subset['Total Reach'].mean()
            max_reach = subset['Total Reach'].max()
            print(f"  {pillar}: n={len(subset)}, avg_reach={avg_reach:.0f}, max_reach={max_reach:.0f}")

            # Flag if Product/Sale has higher avg reach than Fun/Useful (usually a misclassification sign)
            if pillar in ['Product', 'Sale'] and avg_reach > 5000:
                # Check if this is abnormally high
                overall_avg = df['Total Reach'].mean()
                if avg_reach > overall_avg * 2:
                    anomalies.append(f"WARNING: {pillar} avg reach ({avg_reach:.0f}) is >2x overall avg ({overall_avg:.0f}) — potential misclassification")

            # Flag reach outliers within pillar (>10x avg)
            if max_reach > avg_reach * 10 and len(subset) > 3:
                outlier = subset[subset['Total Reach'] == max_reach].iloc[0]
                anomalies.append(f"INFO: Reach outlier in {pillar}: {max_reach:.0f} (10x avg {avg_reach:.0f})")

    # 7. Posting frequency spikes
    if 'Creation Date' in df.columns:
        dates = pd.to_datetime(df['Creation Date'], errors='coerce')
        daily = dates.dt.date.value_counts()
        if len(daily) > 0:
            avg_daily = daily.mean()
            max_daily = daily.max()
            max_date = daily.idxmax()
            print(f"\n[Check] Posting frequency: avg {avg_daily:.1f}/day, max {max_daily} on {max_date}")
            if max_daily > avg_daily * 3 and max_daily > 3:
                anomalies.append(f"INFO: Posting spike on {max_date}: {max_daily} posts (avg {avg_daily:.1f}/day)")

    # Summary
    print(f"\n--- Anomaly Summary ---")
    if anomalies:
        for a in anomalies:
            print(f"  * {a}")
    else:
        print("  No significant anomalies detected.")

    return anomalies


# ============================================================
# MAIN
# ============================================================
if __name__ == '__main__':
    print("=" * 60)
    print(f"AUDIT: {CHANNEL} | {PLATFORM} | {COUNTRY}")
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"Source: {os.path.basename(INPUT_FILE)}")
    print("=" * 60)

    # Read source data
    df = pd.read_csv(INPUT_FILE)
    total = len(df)
    print(f"Total posts: {total}")

    # Show columns
    print(f"Columns: {list(df.columns)}")

    # Classify each post
    pillars, topics, angles, confidences = [], [], [], []
    for _, row in df.iterrows():
        content = row.get('Content', '')
        post_type = str(row.get('Post Type', ''))
        p, t, a, c = classify_en_fb(content, post_type)
        pillars.append(p)
        topics.append(t)
        angles.append(a)
        confidences.append(c)

    df['Pillar'] = pillars
    df['Topic'] = topics
    df['Angle'] = angles
    df['Confidence'] = confidences

    # Add metadata
    df['Channel'] = CHANNEL
    df['Platform'] = PLATFORM
    df['Country'] = COUNTRY

    # Derive time columns
    df = derive_time_cols(df)

    # Ensure Hour column exists
    if 'Hour' not in df.columns:
        if 'Creation Date' in df.columns:
            df['Hour'] = pd.to_datetime(df['Creation Date'], errors='coerce').dt.hour
        else:
            df['Hour'] = ''

    # Build output column order — keep ALL original metric columns
    fb_metrics = ['Total Reach', '%Organic Reach', 'Engagement Rate',
                  'Total Impression', 'Total Reaction', 'Like on Post',
                  'Comment on Post', 'Share on Post']

    base_cols = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date',
                 'Month', 'Week', 'Hour', 'Post Type', 'Link to Post',
                 'Pillar', 'Topic', 'Angle', 'Confidence']

    metric_cols_present = [c for c in fb_metrics if c in df.columns]
    # Also add any other original columns not yet included
    used = set(base_cols + metric_cols_present + ['Post Image'])
    remaining = [c for c in df.columns if c not in used]
    out_cols = base_cols + metric_cols_present + remaining
    out_cols = [c for c in out_cols if c in df.columns]

    # Save CSV
    df[out_cols].to_csv(OUTPUT_FILE, index=False, encoding='utf-8-sig')
    print(f"\nSaved to: {OUTPUT_FILE}")

    # === REPORT SUMMARY ===
    print(f"\n{'='*60}")
    print("CLASSIFICATION SUMMARY")
    print(f"{'='*60}")

    print(f"\n--- Pillar Distribution ---")
    pillar_dist = df['Pillar'].value_counts()
    for p, count in pillar_dist.items():
        pct = count / total * 100
        print(f"  {p}: {count} ({pct:.1f}%)")

    print(f"\n--- Confidence Distribution ---")
    conf_dist = df['Confidence'].value_counts()
    for c, count in conf_dist.items():
        print(f"  {c}: {count} ({count/total*100:.1f}%)")

    print(f"\n--- Top 15 Topic/Angle ---")
    ta = df.groupby(['Topic', 'Angle']).size().sort_values(ascending=False).head(15)
    for (t, a), count in ta.items():
        print(f"  {t} > {a}: {count}")

    print(f"\n--- Post Type Distribution ---")
    if 'Post Type' in df.columns:
        pt = df['Post Type'].value_counts()
        for t, count in pt.items():
            print(f"  {t}: {count} ({count/total*100:.1f}%)")

    print(f"\n--- Monthly Distribution ---")
    if 'Month' in df.columns:
        monthly = df['Month'].value_counts().sort_index()
        for m, count in monthly.items():
            print(f"  {m}: {count}")

    # Run anomaly detection
    anomalies = run_anomaly_detection(df)

    # Low confidence sample
    low_conf = df[df['Confidence'] == 'Low']
    if len(low_conf) > 0:
        print(f"\n--- Low Confidence Posts (sample, n={len(low_conf)}) ---")
        for _, row in low_conf.head(10).iterrows():
            content = str(row.get('Content', ''))[:80]
            print(f"  [{row['Pillar']}] {content}")

    print(f"\n{'='*60}")
    print(f"AUDIT COMPLETE: {total} posts classified")
    print(f"Output: {OUTPUT_FILE}")
    print(f"{'='*60}")
