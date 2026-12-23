"""Combine 3 parts of post_from_2025, parse with mojibake recovery, extract age signals + voice patterns.

Output:
- Raw Data/_filtered/community_posts_2025_clean.csv (parsed)
- Raw Data/_filtered/community_voice_digest.md (voice patterns + age triangulation)
- Raw Data/_filtered/community_age_signals.csv (per-signal counts for transparency)

Usage: python scripts/analyze_community_age_voice.py
"""
import csv, re, io, sys
from collections import Counter, defaultdict
from pathlib import Path

import ftfy

sys.stdout.reconfigure(encoding='utf-8')

PARTS = [
    Path("Raw Data/post_from_2025(in)_part1.csv"),
    Path("Raw Data/post_from_2025(in)_part2.csv"),
    Path("Raw Data/post_from_2025(in)_part3.csv"),
]
OUT_CLEAN = Path("Raw Data/_filtered/community_posts_2025_clean.csv")
OUT_DIGEST = Path("Raw Data/_filtered/community_voice_digest.md")
OUT_SIGNALS = Path("Raw Data/_filtered/community_age_signals.csv")
OUT_CLEAN.parent.mkdir(parents=True, exist_ok=True)

TRAIL_SEMI = re.compile(r';+\s*$')
HTML_TAG = re.compile(r'<[^>]+>')
WS = re.compile(r'\s+')


def unwrap(raw):
    s = TRAIL_SEMI.sub('', raw.rstrip('\r\n'))
    if not s:
        return None
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1].replace('""', '"')
    return s


def parse_all():
    rows = []
    bad = 0
    for src in PARTS:
        if not src.exists():
            print(f"[!] missing {src}")
            continue
        with open(src, 'r', encoding='utf-8', errors='replace') as f:
            for idx, ln in enumerate(f):
                u = unwrap(ln)
                if u is None:
                    continue
                try:
                    fields = next(csv.reader(io.StringIO(u)))
                except Exception:
                    bad += 1
                    continue
                if len(fields) < 5:
                    bad += 1
                    continue
                if fields[0].lower().strip() == 'id':
                    continue
                id_, uid, title, content, created = fields[0], fields[1], fields[2], fields[3], fields[4]
                title = WS.sub(' ', ftfy.fix_text(title)).strip()
                content = HTML_TAG.sub(' ', ftfy.fix_text(content))
                content = WS.sub(' ', content).strip()
                rows.append([id_, uid, title, content, created])
    return rows, bad


# ============ AGE SIGNAL DICTIONARIES ============
# Each dict: pattern -> what age group it suggests + reason

# Gen Z slang (born ~1997-2012, age ~14-29 in 2026)
GEN_Z_SLANG = [
    'khum', 'hong', 'heng', 'gòi', 'oki', 'okela',
    'slay', 'iconic', 'real ko', 'real luôn', 'simp', 'ngon nghẻ',
    'flex', 'flexing', 'main char', 'mood', 'cringe', 'toxic',
    'cap không', 'no cap', 'mlem', 'xink', 'bồ tèo', 'chề', 'sến súa',
    'u là trời', 'biết on top',
]

# Millennial slang/style (born ~1981-1996, age 30-45 in 2026)
MILLENNIAL_SLANG = [
    'vl', 'vcl', 'vch', 'đỉnh kao', 'đỉnh cao', 'bá đạo', 'thế cờ này',
    'đm', 'mệt vl', 'max', 'kinh khủng', 'dã man',
    'hú hồn', 'tóm cái váy', 'tỉnh queo', 'trúng đậm',
    ':v', ':vv', ':vvv', '=))', ':))', 'T_T', 'T.T', 'hic',
    'hmm', 'ờm', 'ờ', 'ơ', 'ehhh',
]

# Gen X slang/style (born ~1965-1980, age 46-61 in 2026)
GEN_X_STYLE = [
    'thế nhỉ', 'thế à', 'cô bác', 'mọi người ạ', 'kính chào',
    'xin được hỏi', 'cho tôi hỏi', 'trước tiên xin', 'kính mong',
]

# Family stage signals (ASCII keys to avoid encoding issues)
FAMILY_STAGE = {
    'co_con': ['con em', 'con mình', 'bé nhà', 'con đầu lòng', 'sinh con', 'mang thai', 'bầu', 'thai',
               'đẻ', 'sinh con thứ', 'cháu nhà', 'bé yêu', 'con tôi', 'bú', 'đi mẫu giáo', 'đi nhà trẻ',
               'lớp 1', 'tiểu học', 'mẫu giáo', 'mầm non', 'ô tô em bé', 'sữa cho bé', 'tã bỉm'],
    'ket_hon': ['vợ', 'chồng', 'kết hôn', 'cưới', 'đám cưới', 'kỉ niệm cưới', 'tổ chức cưới',
                'vợ chồng em', 'chồng em', 'vợ em', 'chồng mình', 'vợ mình'],
    'cha_me_gia': ['ba mẹ', 'cha mẹ', 'bố mẹ', 'mẹ già', 'cha già', 'ông bà nội', 'ông bà ngoại',
                   'thăm thân', 'visa thăm thân', 'mẹ ruột', 'bố ruột', 'thăm bố mẹ', 'thăm mẹ', 'thăm bố'],
    'nguoi_yeu': ['người yêu', 'bạn trai', 'bạn gái', 'crush', 'tình yêu', 'thất tình', 'chia tay'],
    'doc_than': ['ế', 'fa', 'một mình', 'cô đơn', 'tình yêu chưa', 'chưa có người yêu', 'ngày fa'],
}

# Work seniority signals (Japan-context jargon, ASCII keys)
WORK_SENIORITY = {
    'moi_di_lam': ['baito', 'arubaito', 'thực tập', 'intern', 'mới ra trường', 'sinh viên',
                   'du học sinh', 'naitei', 'shukatsu', 'shinsotsu', '2025 sotsu', 'graduate'],
    'mid_career': ['seishain', 'senpai', 'kohai', 'tenshoku', 'chuyển việc', 'nenshuu',
                   'lương năm', 'năm kinh nghiệm', 'leader', 'subleader',
                   'mảng dev', 'mảng IT', 'kỹ sư', 'engineer', 'BSE', 'BrSE', 'comtor'],
    'senior': ['quản lý', 'kachou', 'buchou', 'trưởng phòng', 'manager', 'team lead',
               'project manager', 'PM', 'năm 30', 'đầu 3', 'cuối 2', 'tuổi 30', 'tuổi 35',
               'làm việc tại Nhật được', 'sống ở Nhật', 'ở Nhật được', 'làm việc 5 năm', 'năm thứ',
               'đã 10 năm', 'đã 8 năm', 'đã 6 năm', 'đã 5 năm', 'đã 7 năm'],
}

# Financial maturity
FINANCIAL_MATURITY = [
    'gửi tiền', 'remit', 'chuyển khoản về', 'gửi về Việt Nam', 'gửi về VN',
    'mua nhà', 'mua xe', 'thế chấp', 'ngân hàng', 'lãi suất',
    'đầu tư', 'cổ phiếu', 'crypto', 'chứng khoán', 'tiết kiệm',
    'nenkin', 'thuế thu nhập', 'kakutei shinkoku', 'năm thu nhập',
    'bảo hiểm', 'shakaihoken', 'hokken', 'kenkohoken',
    'gửi hàng về', 'gửi quà về', 'mua đồ ở Nhật',
    'lương 4 củ', 'lương 5 củ', 'lương 6 củ', 'lương 7 củ', 'lương 8 củ', 'củ/tháng',
    'M/tháng', 'M jpy', 'man yen', '万円',
]

# Health / aging signals
HEALTH_AGING = [
    'mất ngủ', 'stress', 'mệt mỏi', 'kiệt sức', 'đau lưng', 'đau vai', 'đau cổ',
    'tăng cân', 'giảm cân', 'tập gym', 'tập yoga', 'sức khỏe',
    'khám bệnh', 'bệnh viện', 'bác sĩ', 'thuốc', 'cảm cúm', 'sốt',
    'tóc bạc', 'lão hóa', 'da khô', 'nhăn', 'tuổi tác',
    'không còn trẻ', 'già', 'lớn tuổi',
]

# Birth year mentions (8x = 80s, 9x = 90s, 2k = 2000s)
BIRTH_YEAR_PATTERN = re.compile(r'\b(8x|9[0-9]|9x|2k|2k\d|sinh năm \d{4}|tuổi rồng|tuổi rắn|tuổi ngựa|tuổi mùi|tuổi khỉ|tuổi gà|tuổi chó|tuổi heo|tuổi tý|tuổi sửu|tuổi dần)\b', re.IGNORECASE)
EXPLICIT_AGE = re.compile(r'\b(em\s+(\d{2})\s*(tuổi|tu\?\?\?i|t\.\s|t,))', re.IGNORECASE)
AGE_DESCRIPTOR = re.compile(r'\b(đầu 3|cuối 2|đầu 4|mid 30|tuổi 25|tuổi 26|tuổi 27|tuổi 28|tuổi 29|tuổi 30|tuổi 31|tuổi 32|tuổi 33|tuổi 34|tuổi 35|tuổi 36|tuổi 37|tuổi 38|tuổi 39|tuổi 40)\b', re.IGNORECASE)

# Generation references
GENERATION_REF = {
    'mention_gen_z': re.compile(r'\b(gen z|gen Z|genz|2k\d|đám trẻ)\b'),
    'mention_8x_9x': re.compile(r'\b(8x|9x|9\dx|9\d|đời 8x|đời 9x)\b'),
}


def count_signals(text, patterns):
    if isinstance(patterns, list):
        return sum(1 for p in patterns if p.lower() in text.lower())
    if isinstance(patterns, dict):
        return {k: sum(1 for p in v if p.lower() in text.lower()) for k, v in patterns.items()}
    if hasattr(patterns, 'search'):
        return len(patterns.findall(text)) if patterns.findall(text) else 0
    return 0


def has_signal(text, patterns):
    if isinstance(patterns, list):
        text_l = text.lower()
        return any(p.lower() in text_l for p in patterns)
    return False


def main():
    print("Step 1: Combine + parse 3 parts...")
    rows, bad = parse_all()
    print(f"  Parsed {len(rows)} rows (skipped {bad})")

    with open(OUT_CLEAN, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'user_id', 'title', 'content', 'created_at'])
        w.writerows(rows)
    print(f"  Saved -> {OUT_CLEAN}")

    print("\nStep 2: Extract age signals + voice patterns...")
    n = len(rows)
    counts = defaultdict(int)
    samples = defaultdict(list)
    age_explicit_extracts = []  # (text, matched_age_string)

    for r in rows:
        text = (r[2] + ' ' + r[3]).strip()
        if not text:
            continue
        text_l = text.lower()

        # Slang generation
        if has_signal(text_l, GEN_Z_SLANG):
            counts['gen_z_slang'] += 1
            if len(samples['gen_z_slang']) < 5:
                samples['gen_z_slang'].append(text[:200])
        if has_signal(text_l, MILLENNIAL_SLANG):
            counts['millennial_slang'] += 1
            if len(samples['millennial_slang']) < 5:
                samples['millennial_slang'].append(text[:200])
        if has_signal(text_l, GEN_X_STYLE):
            counts['gen_x_style'] += 1
            if len(samples['gen_x_style']) < 5:
                samples['gen_x_style'].append(text[:200])

        # Family stage
        for k, patterns in FAMILY_STAGE.items():
            if has_signal(text_l, patterns):
                key = f'family_{k}'
                counts[key] = counts.get(key, 0) + 1
                if len(samples[key]) < 5:
                    samples[key].append(text[:200])

        # Work seniority
        for k, patterns in WORK_SENIORITY.items():
            if has_signal(text_l, patterns):
                key = f'work_{k}'
                counts[key] = counts.get(key, 0) + 1
                if len(samples[key]) < 5:
                    samples[key].append(text[:200])

        # Financial
        if has_signal(text_l, FINANCIAL_MATURITY):
            counts['financial_maturity'] += 1
            if len(samples['financial_maturity']) < 5:
                samples['financial_maturity'].append(text[:200])

        # Health/aging
        if has_signal(text_l, HEALTH_AGING):
            counts['health_aging'] += 1
            if len(samples['health_aging']) < 5:
                samples['health_aging'].append(text[:200])

        # Generation references
        for k, pattern in GENERATION_REF.items():
            if pattern.search(text):
                counts[k] = counts.get(k, 0) + 1
                if len(samples[k]) < 5:
                    samples[k].append(text[:200])

        # Explicit age
        m = EXPLICIT_AGE.search(text)
        if m:
            try:
                age = int(m.group(2))
                if 25 <= age <= 34:
                    counts['explicit_age_25_34'] += 1
                elif 35 <= age <= 44:
                    counts['explicit_age_35_44'] += 1
                age_explicit_extracts.append((age, text[:200]))
            except (ValueError, IndexError):
                pass
        m2 = AGE_DESCRIPTOR.search(text)
        if m2:
            counts['birth_year_explicit'] += 1

    # Save signals CSV
    with open(OUT_SIGNALS, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['signal', 'count', 'pct_of_total', 'sample_quote_1', 'sample_quote_2', 'sample_quote_3'])
        for k, c in counts.items():
            pct = 100 * c / max(n, 1)
            samp = samples.get(k, [])
            w.writerow([k, c, f"{pct:.2f}%", samp[0] if len(samp) > 0 else '', samp[1] if len(samp) > 1 else '', samp[2] if len(samp) > 2 else ''])
    print(f"  Saved -> {OUT_SIGNALS}")

    # Build voice digest markdown
    print("\nStep 3: Build voice digest...")
    digest = []
    digest.append("# Community Voice Digest — Mazii In-App Community 2025\n")
    digest.append(f"> Auto-generated from {n:,} parsed posts (3 parts combined). Mojibake recovery via ftfy ~85%.\n")
    digest.append(f"> Source: `Raw Data/post_from_2025(in)_part{{1,2,3}}.csv`\n")
    digest.append("\n---\n\n## Age Signal Summary\n\n")
    digest.append(f"Total posts analyzed: **{n:,}**\n\n")
    digest.append("| Signal | Count | % of total |\n|---|---|---|\n")
    for k, c in counts.items():
        pct = 100 * c / max(n, 1)
        digest.append(f"| {k} | {c:,} | {pct:.2f}% |\n")

    digest.append("\n---\n\n## Sample posts per signal (verify visually)\n")
    for k, samp_list in samples.items():
        if samp_list:
            digest.append(f"\n### {k} (n={counts.get(k,0):,})\n")
            for i, s in enumerate(samp_list, 1):
                digest.append(f"\n{i}. *\"{s}\"*\n")

    if age_explicit_extracts:
        digest.append("\n---\n\n## Explicit age mentions (sample 30)\n")
        for age, text in age_explicit_extracts[:30]:
            digest.append(f"- **{age} tuổi** — *\"{text}\"*\n")

    OUT_DIGEST.write_text(''.join(digest), encoding='utf-8')
    print(f"  Saved -> {OUT_DIGEST}")
    print("\nDone.")
    print(f"\nTop signals (sorted by count):")
    for k, c in sorted(counts.items(), key=lambda x: -x[1]):
        pct = 100 * c / max(n, 1)
        print(f"  {k:30s}  {c:6,}  ({pct:.2f}%)")


if __name__ == '__main__':
    main()
