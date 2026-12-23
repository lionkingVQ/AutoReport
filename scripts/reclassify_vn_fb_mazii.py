"""Reclassify VN FB Mazii (page Mazii, not MaziiVN) low-confidence posts."""
import pandas as pd
import sys, re

sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_csv('Raw Data/Social Data/Audited/audit_facebook_mazii.csv', encoding='utf-8-sig')
print(f"Total posts: {len(df)}")
print(f"Low confidence before: {(df['Confidence'] == 'Low').sum()}")


def reclassify_vn_mazii(content, old_conf):
    """Reclassify low-confidence VN FB Mazii posts."""
    if old_conf != 'Low':
        return None, None, None, None

    if pd.isna(content) or str(content).strip() == '':
        return "Other", "o. unknown", "no content", "Medium"

    text = str(content).lower().strip()

    # === NEWS JP: disasters, incidents, current events ===
    if any(kw in text for kw in ['động đất', 'thiên tai', 'sơ tán', 'bão', 'sóng thần',
                                   'tai nạn', 'máy bay', 'điều tra', 'bê bối', 'quay lén',
                                   'giáo viên', 'cảnh sát', 'tử vong', 'ra đi mãi']):
        return "News jp", "n. tin nhat", "thoi su", "High"

    # === NEWS JP: heartwarming/inspiring Japan stories ===
    if any(kw in text for kw in ['cứu bạn', 'thương', 'cảm động', 'hy sinh']):
        return "News jp", "n. tin nhat", "cam dong", "High"

    # === ENGAGE: questions / interactive ===
    if any(kw in text for kw in ['biến bình luận', 'nhớ chia sẻ', 'bình luận']):
        return "Engage", "e. ugc", "comment game", "High"
    if any(kw in text for kw in ['ai muốn', 'ai nói', 'ai biết', 'bao nhiêu phút']):
        return "Engage", "e. poll", "hoi dap", "High"
    if re.search(r'dịch ra tiếng việt', text):
        return "Engage", "e. quiz", "dich thu", "High"

    # === USEFUL: vocab/kanji teaching ===
    if any(kw in text for kw in ['hãy dùng', 'zô học', 'cùng mazii', 'học tiếng nhật']):
        if any(kw in text for kw in ['xinh đẹp', 'xin lỗi', 'cảm ơn', 'yêu', 'giận']):
            return "Useful", "u. tu vung", "bieu cam", "High"
        return "Useful", "u. tips", "hoc tieng nhat", "High"

    # === USEFUL: Japanese language facts ===
    if re.search(r'[一-龥]{1,4}[（(].+?[）)]', text):
        return "Useful", "u. tu vung", "kanji intro", "High"

    # === USEFUL: exam content ===
    if any(kw in text for kw in ['đề thi', 'tốt nghiệp', 'thpt', 'choukai', 'kaiwa']):
        return "Useful", "u. jlpt", "de thi", "High"

    # === FUN: relatable Japanese learner humor ===
    if any(kw in text for kw in ['hong hiểu', 'giỡn mặt', 'nhầm lẫn', 'mang tiếng',
                                   'xịt keo', 'tiếng lòng', 'lí do', 'sợi chỉ đỏ',
                                   'buồn ngủ', 'manifest', 'ờm thì', 'ê,', '=))',
                                   'hời ơi', 'dễ ấy mà', 'mất điểm']):
        return "Fun", "f. troll", "troll ban than", "High"

    # === FUN: Japan is interesting/weird ===
    if any(kw in text for kw in ['chỉ có thể là nhật', 'nhật bản những ngày', 'hình ảnh người dân nhật',
                                   'qua nhật', 'bên nhật', 'ở nhật']):
        return "Fun", "f. doc la NB", "cuoc song nhat", "High"

    # === FUN: memes with cre: tag ===
    if 'cre:' in text or 'cre :' in text:
        if any(kw in text for kw in ['tiếng nhật', 'nhật bản', 'kanji', 'hiragana']):
            return "Fun", "f. troll", "troll hoc tieng nhat", "High"
        return "Fun", "f. troll", "meme repost", "Medium"

    # === FUN: hashtag-based classification ===
    if '#hoctiengnhat' in text or '#tudienmazii' in text or '#tothonmoingay' in text:
        # Short meme/fun posts with Mazii hashtags
        if any(kw in text for kw in ['😂', '🤣', '😭', '嵐', '珞', '=))', 'haha', 'giỡn']):
            return "Fun", "f. troll", "meme hashtag", "High"
        if len(text) < 80:
            return "Fun", "f. troll", "short meme", "Medium"
        return "Fun", "f. doc la NB", "nhat ban hay", "Medium"

    # === Catch short fun posts ===
    if len(text) < 50:
        if any(kw in text for kw in ['😂', '🤣', '😭', '嵐', '珞', '=))']):
            return "Fun", "f. troll", "reaction meme", "Medium"
        return "Fun", "f. troll", "short caption", "Medium"

    # Remaining medium-length text
    if any(kw in text for kw in ['nhật bản', 'tiếng nhật', 'nhật']):
        return "Fun", "f. doc la NB", "japan related", "Medium"

    return "Other", "o. unclassified", "unclear", "Medium"


changed = 0
for idx, row in df.iterrows():
    if row['Confidence'] == 'Low':
        result = reclassify_vn_mazii(row.get('Content'), row['Confidence'])
        p, t, a, c = result
        if p is not None:
            df.at[idx, 'Pillar'] = p
            df.at[idx, 'Topic'] = t
            df.at[idx, 'Angle'] = a
            df.at[idx, 'Confidence'] = c
            changed += 1

print(f"Reclassified: {changed} posts")
print(f"Low confidence after: {(df['Confidence'] == 'Low').sum()}")

df.to_csv('Raw Data/Social Data/Audited/audit_facebook_mazii.csv', index=False, encoding='utf-8-sig')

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
