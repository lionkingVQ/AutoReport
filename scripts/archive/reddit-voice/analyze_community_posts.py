"""Analyze community posts: topic clusters + tone of voice."""
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

SRC = Path("Raw Data/_filtered/community_posts_2025_clean.csv")

# Topic keyword buckets (Vietnamese + Japanese + common terms)
# NOTE: because of mojibake, we use keywords that contain chars that SURVIVED
# (consonants, đ, ă, ư, and 3-byte diacritic chars). Avoid keywords reliant on
# 2-byte chars like à/á/ê/ô/ó which got mangled to `?`.
TOPICS = {
    "Học tiếng Nhật / JLPT": [
        r'\bjlpt\b', r'\bn[1-5]\b', r'kanji', r'hiragana', r'katakana',
        r'ngữ ph?p', r'từ vựng', r'học tiếng', r'tiếng nhật', r'học chữ',
        r'bunpou', r'goi', r'thi tiếng', r'bằng tiếng', r'học thi',
        r'nihongo', r'日本語', r'漢字', r'văn phạm',
    ],
    "Công việc / Đi làm ở Nhật": [
        r'đi l?m', r'c?ng ty', r'c?ng việc', r'việc l?m', r'l?m thu?',
        r'xin việc', r'phỏng vấn', r'tenshoku', r'haken', r'seisha',
        r'l??ng', r'l?ơng', r'tăng ca', r'kaisha', r'shigoto', r'baito',
        r'bai\b', r'arubaito', r'nghỉ việc', r'nghỉ ph?p', r't?nh h?nh c?ng',
    ],
    "Visa / Tư cách lưu trú / Thủ tục": [
        r'visa', r'tư c?ch', r'kỹ năng', r'tokutei', r'ginou',
        r'gia hạn', r'đổi visa', r'vĩnh trú', r'eijuu', r'quốc tịch',
        r'kika', r'my number', r'nenkin', r'bảo hiểm', r'hoken',
        r'thẻ zair', r'zairyuu', r'đại sứ qu?n', r'l?nh sự',
    ],
    "Cuộc sống / Sinh hoạt ở Nhật": [
        r'thu?\s*nh?', r'nh? trọ', r'mansion', r'apart', r'chuyển nh?',
        r'ăn uống', r'nấu ăn', r'mua sắm', r'đi chợ', r'si?u thị',
        r'sinh hoạt', r'cuộc sống', r'ở nhật', r'tại nhật', r'b?n nhật',
        r'tokyo', r'osaka', r'saitama', r'chiba', r'kanagawa', r'nagoya',
        r'thời tiết', r'lạnh qu?', r'n?ng qu?', r'mưa', r'tuyết',
    ],
    "Tình cảm / Tâm sự / Cô đơn": [
        r'c? đơn', r't?m sự', r'buồn', r'stress', r'mệt mỏi',
        r'người y?u', r'bạn g?i', r'bạn trai', r'chia tay', r'c?i nhau',
        r't?nh y?u', r'crush', r'th?ch ai', r'th?ch người', r'y?u ai',
        r'nhớ nh?', r'nhớ qu?', r'h?n nh?n', r'vợ chồng', r'ly h?n',
    ],
    "Sức khỏe / Bệnh / Bảo hiểm y tế": [
        r'bệnh', r'ốm', r'đau\b', r'kh?m', r'bệnh viện', r'b?c sĩ',
        r'thuốc', r'triệu chứng', r'covid', r'c?m c?m', r'sốt',
        r'mang thai', r'sinh con', r'sinh nở',
    ],
    "Tài chính / Gửi tiền / Thuế": [
        r'gửi tiền', r'chuyển tiền', r'đổi tiền', r'tỷ gi?', r'ng?n h?ng',
        r'thuế\b', r'zeikin', r'nenkin', r'tiết kiệm', r'đầu tư',
        r'chứng kho?n', r'crypto', r'bitcoin', r'v? số', r'xổ số',
        r'takarakuji', r'pachinko', r'l?m gi?u',
    ],
    "Gia đình / Con cái / Về nước": [
        r'về nước', r'về việt nam', r'về vn', r'về qu?', r'gia đ?nh',
        r'bố mẹ', r'ba mẹ', r'con c?i', r'con nhỏ', r'chăm con',
        r'v? qu?', r'thăm nh?', r'ăn tết', r'tết ta',
    ],
    "Giao lưu / Kết bạn / Hỏi đáp cộng đồng": [
        r'kết bạn', r'l?m quen', r'giao lưu', r'hội nh?m', r'group line',
        r'cho hỏi', r'ai biết', r'c? ai', r'ai đ? từng', r'xin hỏi',
        r'gi?p với', r'tư vấn', r'hỏi ch?t', r'ai chỉ gi?p',
    ],
    "App Mazii / Góp ý / Bug": [
        r'mazii', r'mazi\b', r'app\b', r'ứng dụng', r'tr?i nghiệm app',
        r'g?p ?', r'admin', r'bug', r'lỗi\b', r'n?t chặn', r'chức năng',
        r'cập nhật app', r'bxh', r'top\b', r'xếp hạng',
    ],
    "Du học / Trường / Học tập": [
        r'du học', r'trường nhật', r'senmon', r'daigaku', r'đại học',
        r'senpai', r'kouhai', r'sempai', r'k?hai', r'sinh vi?n',
        r'học ph?', r'học bổng', r'tốt nghiệp',
    ],
    "Japan lifestyle / Giải trí / Anime / Travel": [
        r'anime', r'manga', r'game', r'bảo t?ng', r'du lịch',
        r'hoa anh đ?o', r'sakura', r'lễ hội', r'matsuri', r'onsen',
        r'suối nước n?ng', r'đi chơi', r'fuji', r'ph? sĩ', r'kyoto',
        r'disneyland', r'usj', r'universal',
    ],
}

# Tone markers
TONE_MARKERS = {
    "Emoji biểu cảm (😂🥹😭)": [r':v+', r':\)+', r':\(+', r'=\)+', r'T_T', r'T\.T', r'\^\^', r'hix', r'huhu', r'hehe', r'haha'],
    "Emoji unicode (heart/cry/laugh)": [r'[\U0001F600-\U0001F6FF]', r'[\U0001F900-\U0001F9FF]', r'❤', r'💔', r'😂', r'😭', r'🥹'],
    "Từ tiếng địa phương / thân mật": [r'\bmn\b', r'\bae\b', r'anh chị em', r'c? b?c', r'mọi người', r'c?c bạn', r'\bm?nh\b'],
    "Xưng hô non (em/mình/t/tui)": [r'\btui\b', r'\btớ\b', r'\bt\b', r'\bem\b', r'\bmk\b', r'\bm?nh\b'],
    "Cảm thán / kéo dài chữ": [r'aaa+', r'ooo+', r'iii+', r'qu?a+', r'lắm lắm', r'nhiều qu?'],
    "Từ lóng / internet slang": [r'bựa\b', r'gấu', r'ghệ', r'khum\b', r'ụa', r'hong\b', r'heng\b', r'nhaaa', r'iu', r'vãi\b', r'vl\b', r'đmm', r'đcm'],
    "Câu hỏi / xin giúp": [r'\?', r'gi?p m?nh', r'gi?p em', r'cho hỏi', r'ai biết', r'c? ai'],
    "Khen / tích cực": [r'cảm ơn', r'tuyệt vời', r'hay qu?', r'đỉnh', r'xịn', r'ng?u'],
    "Tiêu cực / than phiền": [r'ch?n qu?', r'mệt qu?', r'buồn qu?', r'kh? qu?', r'ngao ng?n', r'c?u\b', r'bực'],
}

posts = []
with open(SRC, 'r', encoding='utf-8') as f:
    r = csv.DictReader(f)
    for row in r:
        posts.append(row)

print(f"Total posts: {len(posts)}\n")

# Time distribution
month_count = Counter()
for p in posts:
    # created_at like "1/1/2025 03:33:09"
    m = re.match(r'(\d+)/(\d+)/(\d{4})', p['created_at'])
    if m:
        d, mo, y = m.groups()
        month_count[f"{y}-{int(mo):02d}"] += 1

print("=== Phân bố thời gian (top 20 tháng) ===")
for ym, c in sorted(month_count.items())[:25]:
    print(f"  {ym}: {c:>4}  {'#' * (c // 50)}")

# Topic classification
def classify(text: str):
    text_low = text.lower()
    hits = []
    for topic, patterns in TOPICS.items():
        for p in patterns:
            if re.search(p, text_low):
                hits.append(topic)
                break
    return hits

topic_count = Counter()
topic_examples = defaultdict(list)
unclassified = []

for p in posts:
    full = f"{p['title']} {p['content']}"
    topics = classify(full)
    if not topics:
        topic_count['[Không phân loại]'] += 1
        if len(unclassified) < 30:
            unclassified.append(full[:150])
    else:
        for t in topics:
            topic_count[t] += 1
            if len(topic_examples[t]) < 5:
                topic_examples[t].append(f"[{p['created_at'][:10]}] {full[:140]}")

print("\n=== TOPIC DISTRIBUTION ===")
total = len(posts)
for topic, c in topic_count.most_common():
    pct = 100 * c / total
    print(f"  {c:>5} ({pct:5.1f}%)  {topic}")

print("\n=== TOPIC EXAMPLES (5 posts/topic) ===")
for topic, _ in topic_count.most_common():
    if topic == '[Không phân loại]':
        continue
    print(f"\n--- {topic} ---")
    for ex in topic_examples[topic]:
        print(f"  {ex}")

# Tone
tone_count = Counter()
for p in posts:
    full = f"{p['title']} {p['content']}".lower()
    for tone, patterns in TONE_MARKERS.items():
        for pat in patterns:
            if re.search(pat, full):
                tone_count[tone] += 1
                break

print("\n=== TONE MARKERS ===")
for t, c in tone_count.most_common():
    pct = 100 * c / total
    print(f"  {c:>5} ({pct:5.1f}%)  {t}")

print("\n=== UNCLASSIFIED SAMPLE (30) ===")
for u in unclassified:
    print(f"  - {u}")

# Content length stats
lens = [len(p['content']) for p in posts]
lens.sort()
print(f"\n=== Content length: median={lens[len(lens)//2]}, p75={lens[int(len(lens)*0.75)]}, p95={lens[int(len(lens)*0.95)]}")

# Posts with no content (title-only)
title_only = sum(1 for p in posts if not p['content'].strip())
print(f"Title-only posts: {title_only} ({100*title_only/total:.1f}%)")
