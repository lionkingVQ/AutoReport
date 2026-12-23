import pandas as pd
import numpy as np
import sys

OUTPUT_FILE = "d:/Mazii Project/Mazii_MKT/top_posts_analysis.txt"

def safe_num(val):
    try:
        v = str(val).replace(',', '').replace('%', '').strip()
        return float(v) if v not in ('', 'nan', 'None', '-') else 0.0
    except:
        return 0.0

def caption_preview(text, n=200):
    if pd.isna(text):
        return "(no caption)"
    s = str(text).strip().replace('\n', ' ').replace('\r', ' ')
    return s[:n] + ('...' if len(s) > n else '')

def write_section(out, title, df_top20, df_top5_er, er_col_label, reach_col_label, score_col_label,
                  url_col, caption_col, pillar_col, topic_col, angle_col):
    out.write(f"\n{'='*70}\n")
    out.write(f"{title}\n")
    out.write(f"{'='*70}\n")

    out.write(f"\n--- TOP 20 POSTS BY COMPOSITE SCORE (Reach × ER) ---\n\n")
    for i, (_, row) in enumerate(df_top20.iterrows(), 1):
        reach = safe_num(row.get(reach_col_label, 0))
        er = safe_num(row.get(er_col_label, 0))
        score = safe_num(row.get(score_col_label, 0))
        pillar = str(row.get(pillar_col, '')).strip()
        topic = str(row.get(topic_col, '')).strip()
        angle = str(row.get(angle_col, '')).strip()
        url = str(row.get(url_col, '')).strip()
        caption = caption_preview(row.get(caption_col, ''))

        out.write(f"[#{i:02d}] {reach_col_label}:{reach:,.0f} | ER:{er:.4f} | Score:{score:,.0f} | {pillar}/{topic}/{angle}\n")
        out.write(f"URL: {url}\n")
        out.write(f"Caption (first 200 chars): {caption}\n")
        out.write(f"---\n")

    out.write(f"\n--- TOP 5 POSTS BY PURE ER (high engagement rate, may have lower reach) ---\n\n")
    for i, (_, row) in enumerate(df_top5_er.iterrows(), 1):
        reach = safe_num(row.get(reach_col_label, 0))
        er = safe_num(row.get(er_col_label, 0))
        score = safe_num(row.get(score_col_label, 0))
        pillar = str(row.get(pillar_col, '')).strip()
        topic = str(row.get(topic_col, '')).strip()
        angle = str(row.get(angle_col, '')).strip()
        url = str(row.get(url_col, '')).strip()
        caption = caption_preview(row.get(caption_col, ''))

        out.write(f"[ER#{i}] {reach_col_label}:{reach:,.0f} | ER:{er:.4f} | Score:{score:,.0f} | {pillar}/{topic}/{angle}\n")
        out.write(f"URL: {url}\n")
        out.write(f"Caption (first 200 chars): {caption}\n")
        out.write(f"---\n")


with open(OUTPUT_FILE, 'w', encoding='utf-8') as out:
    out.write("TOP POSTS ANALYSIS — MAZII SOCIAL MEDIA\n")
    out.write("Generated: 2026-04-06\n")
    out.write("Method: Composite Score = Reach × ER_calc | ER_calc = (Like+Comment+Share)/Reach\n")

    # =========================================================
    # 1. Facebook VN
    # =========================================================
    try:
        df = pd.read_csv("Raw Data/Social Data/Audited/audit_facebook_mazii_vn.csv", encoding='utf-8-sig')
        df['_reach'] = df['Total Reach'].apply(safe_num)
        df['_like'] = df['Like on Post'].apply(safe_num)
        df['_comment'] = df['Comment on Post'].apply(safe_num)
        df['_share'] = df['Share on Post'].apply(safe_num)
        df['_er_calc'] = df.apply(lambda r: (r['_like']+r['_comment']+r['_share'])/r['_reach'] if r['_reach'] > 0 else 0, axis=1)
        df['_score'] = df['_reach'] * df['_er_calc']
        df['_reach_lbl'] = df['_reach']
        df['_er_lbl'] = df['_er_calc']
        df['_score_lbl'] = df['_score']

        df_valid = df[df['_reach'] > 0].copy()
        top20 = df_valid.nlargest(20, '_score')
        top5_er = df_valid.nlargest(5, '_er_calc')

        # Temporarily rename for write_section
        df_valid['__reach'] = df_valid['_reach']
        df_valid['__er'] = df_valid['_er_calc']
        df_valid['__score'] = df_valid['_score']
        top20['__reach'] = top20['_reach']
        top20['__er'] = top20['_er_calc']
        top20['__score'] = top20['_score']
        top5_er['__reach'] = top5_er['_reach']
        top5_er['__er'] = top5_er['_er_calc']
        top5_er['__score'] = top5_er['_score']

        write_section(
            out,
            "1. FACEBOOK VN (audit_facebook_mazii_vn.csv)",
            top20, top5_er,
            er_col_label='__er',
            reach_col_label='__reach',
            score_col_label='__score',
            url_col='Link to Post',
            caption_col='Content',
            pillar_col='Pillar',
            topic_col='Topic',
            angle_col='Angle'
        )
        out.write(f"[Stats] Total rows: {len(df)} | Valid (reach>0): {len(df_valid)}\n")
    except Exception as e:
        out.write(f"\n[ERROR] Facebook VN: {e}\n")

    # =========================================================
    # 2. Instagram EN
    # =========================================================
    try:
        df = pd.read_csv("Raw Data/Social Data/Audited/audit_instagram_mazii_en.csv", encoding='utf-8-sig')
        # Columns: Total Reach, Engagement Rate, Total Like, Total Share, Total Comment, Total Save
        df['_reach'] = df['Total Reach'].apply(safe_num)
        df['_like'] = df['Total Like'].apply(safe_num)
        df['_comment'] = df['Total Comment'].apply(safe_num)
        df['_share'] = df['Total Share'].apply(safe_num)
        df['_save'] = df['Total Save'].apply(safe_num)
        # ER from platform if available, else calc
        if 'Engagement Rate' in df.columns:
            df['_er_platform'] = df['Engagement Rate'].apply(safe_num)
        else:
            df['_er_platform'] = 0.0
        df['_er_calc'] = df.apply(
            lambda r: (r['_like']+r['_comment']+r['_share']+r['_save'])/r['_reach'] if r['_reach'] > 0 else 0, axis=1
        )
        # Use platform ER if available and non-zero, else calc
        df['_er_final'] = df.apply(lambda r: r['_er_platform'] if r['_er_platform'] > 0 else r['_er_calc'], axis=1)
        df['_score'] = df['_reach'] * df['_er_final']

        df_valid = df[df['_reach'] > 0].copy()
        top20 = df_valid.nlargest(20, '_score')
        top5_er = df_valid.nlargest(5, '_er_final')

        top20['__reach'] = top20['_reach']
        top20['__er'] = top20['_er_final']
        top20['__score'] = top20['_score']
        top5_er['__reach'] = top5_er['_reach']
        top5_er['__er'] = top5_er['_er_final']
        top5_er['__score'] = top5_er['_score']

        write_section(
            out,
            "2. INSTAGRAM EN (audit_instagram_mazii_en.csv)",
            top20, top5_er,
            er_col_label='__er',
            reach_col_label='__reach',
            score_col_label='__score',
            url_col='Link to Post',
            caption_col='Content',
            pillar_col='Pillar',
            topic_col='Topic',
            angle_col='Angle'
        )
        out.write(f"[Stats] Total rows: {len(df)} | Valid (reach>0): {len(df_valid)}\n")
    except Exception as e:
        out.write(f"\n[ERROR] Instagram EN: {e}\n")

    # =========================================================
    # 3. Instagram ID
    # =========================================================
    try:
        df = pd.read_csv("Raw Data/Social Data/Audited/audit_instagram_mazii_id.csv", encoding='utf-8-sig')
        df['_reach'] = df['Total Reach'].apply(safe_num)
        df['_like'] = df['Total Like'].apply(safe_num)
        df['_comment'] = df['Total Comment'].apply(safe_num)
        df['_share'] = df['Total Share'].apply(safe_num)
        df['_save'] = df['Total Save'].apply(safe_num)
        if 'Engagement Rate' in df.columns:
            df['_er_platform'] = df['Engagement Rate'].apply(safe_num)
        else:
            df['_er_platform'] = 0.0
        df['_er_calc'] = df.apply(
            lambda r: (r['_like']+r['_comment']+r['_share']+r['_save'])/r['_reach'] if r['_reach'] > 0 else 0, axis=1
        )
        df['_er_final'] = df.apply(lambda r: r['_er_platform'] if r['_er_platform'] > 0 else r['_er_calc'], axis=1)
        df['_score'] = df['_reach'] * df['_er_final']

        df_valid = df[df['_reach'] > 0].copy()
        top20 = df_valid.nlargest(20, '_score')
        top5_er = df_valid.nlargest(5, '_er_final')

        top20['__reach'] = top20['_reach']
        top20['__er'] = top20['_er_final']
        top20['__score'] = top20['_score']
        top5_er['__reach'] = top5_er['_reach']
        top5_er['__er'] = top5_er['_er_final']
        top5_er['__score'] = top5_er['_score']

        write_section(
            out,
            "3. INSTAGRAM ID (audit_instagram_mazii_id.csv)",
            top20, top5_er,
            er_col_label='__er',
            reach_col_label='__reach',
            score_col_label='__score',
            url_col='Link to Post',
            caption_col='Content',
            pillar_col='Pillar',
            topic_col='Topic',
            angle_col='Angle'
        )
        out.write(f"[Stats] Total rows: {len(df)} | Valid (reach>0): {len(df_valid)}\n")
    except Exception as e:
        out.write(f"\n[ERROR] Instagram ID: {e}\n")

    # =========================================================
    # 4. Facebook EN
    # =========================================================
    try:
        df = pd.read_csv("Raw Data/Social Data/Audited/audit_facebook_mazii_en.csv", encoding='utf-8-sig')
        df['_reach'] = df['Total Reach'].apply(safe_num)
        df['_like'] = df['Like on Post'].apply(safe_num)
        df['_comment'] = df['Comment on Post'].apply(safe_num)
        df['_share'] = df['Share on Post'].apply(safe_num)
        if 'Engagement Rate' in df.columns:
            df['_er_platform'] = df['Engagement Rate'].apply(safe_num)
        else:
            df['_er_platform'] = 0.0
        df['_er_calc'] = df.apply(
            lambda r: (r['_like']+r['_comment']+r['_share'])/r['_reach'] if r['_reach'] > 0 else 0, axis=1
        )
        df['_er_final'] = df.apply(lambda r: r['_er_platform'] if r['_er_platform'] > 0 else r['_er_calc'], axis=1)
        df['_score'] = df['_reach'] * df['_er_final']

        df_valid = df[df['_reach'] > 0].copy()
        top20 = df_valid.nlargest(20, '_score')
        top5_er = df_valid.nlargest(5, '_er_final')

        top20['__reach'] = top20['_reach']
        top20['__er'] = top20['_er_final']
        top20['__score'] = top20['_score']
        top5_er['__reach'] = top5_er['_reach']
        top5_er['__er'] = top5_er['_er_final']
        top5_er['__score'] = top5_er['_score']

        write_section(
            out,
            "4. FACEBOOK EN (audit_facebook_mazii_en.csv)",
            top20, top5_er,
            er_col_label='__er',
            reach_col_label='__reach',
            score_col_label='__score',
            url_col='Link to Post',
            caption_col='Content',
            pillar_col='Pillar',
            topic_col='Topic',
            angle_col='Angle'
        )
        out.write(f"[Stats] Total rows: {len(df)} | Valid (reach>0): {len(df_valid)}\n")
    except Exception as e:
        out.write(f"\n[ERROR] Facebook EN: {e}\n")

    # =========================================================
    # 5. TikTok VN
    # =========================================================
    try:
        df = pd.read_csv("Raw Data/Social Data/Audited/audit_tiktok_mazii_vn.csv", encoding='utf-8-sig')
        # TikTok: Total View as reach proxy, Engagement Rate available
        df['_reach'] = df['Total View'].apply(safe_num)
        df['_like'] = df['Like'].apply(safe_num)
        df['_comment'] = df['Comment'].apply(safe_num)
        df['_share'] = df['Share'].apply(safe_num)
        df['_favorite'] = df['Favorite'].apply(safe_num) if 'Favorite' in df.columns else 0
        if 'Engagement Rate' in df.columns:
            df['_er_platform'] = df['Engagement Rate'].apply(safe_num)
        else:
            df['_er_platform'] = 0.0
        df['_er_calc'] = df.apply(
            lambda r: (r['_like']+r['_comment']+r['_share']+r['_favorite'])/r['_reach'] if r['_reach'] > 0 else 0, axis=1
        )
        df['_er_final'] = df.apply(lambda r: r['_er_platform'] if r['_er_platform'] > 0 else r['_er_calc'], axis=1)
        df['_score'] = df['_reach'] * df['_er_final']

        df_valid = df[df['_reach'] > 0].copy()
        top20 = df_valid.nlargest(20, '_score')
        top5_er = df_valid.nlargest(5, '_er_final')

        top20['__reach'] = top20['_reach']
        top20['__er'] = top20['_er_final']
        top20['__score'] = top20['_score']
        top5_er['__reach'] = top5_er['_reach']
        top5_er['__er'] = top5_er['_er_final']
        top5_er['__score'] = top5_er['_score']

        write_section(
            out,
            "5. TIKTOK VN (audit_tiktok_mazii_vn.csv) — Reach = Total View",
            top20, top5_er,
            er_col_label='__er',
            reach_col_label='__reach',
            score_col_label='__score',
            url_col='Link to Post',
            caption_col='Content',
            pillar_col='Pillar',
            topic_col='Topic',
            angle_col='Angle'
        )
        out.write(f"[Stats] Total rows: {len(df)} | Valid (view>0): {len(df_valid)}\n")
    except Exception as e:
        out.write(f"\n[ERROR] TikTok VN: {e}\n")

    out.write(f"\n\n{'='*70}\n")
    out.write("END OF REPORT\n")

print("Done. Output written to:", OUTPUT_FILE)
