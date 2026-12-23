#!/usr/bin/env python3
"""
Audit script for Mazii Indonesia Instagram page (380 posts).
Classifies each post into Pillar / Topic / Angle with Confidence level.
"""

import pandas as pd
import numpy as np
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

# ── Load data ──────────────────────────────────────────────────────────────
INPUT = r"D:\eUp\Mazii\Raw Data\Social Data\MA_ID_IGPage_2025032026.csv"
OUTPUT_DIR = r"D:\eUp\Mazii\Raw Data\Social Data\Audited"
OUTPUT = os.path.join(OUTPUT_DIR, "audit_instagram_mazii_id.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(INPUT)
print(f"Loaded {len(df)} posts from {INPUT}")

# ── Helper: clean content for keyword matching ─────────────────────────────
def clean(text):
    if pd.isna(text):
        return ""
    return str(text).lower().strip()

# ── Classification function ────────────────────────────────────────────────
def classify(row):
    """Return (pillar, topic, angle, confidence) for a single post."""
    content_raw = row.get('Content', '')
    c = clean(content_raw)
    pt = str(row.get('Post Type', '')).lower()
    idx = row.name  # index
    date = row.get('Creation Date')

    # NULL content posts → classify based on Post Type + context
    if pd.isna(content_raw) or c.strip() == '' or c.strip() == 'nan':
        # Check last two rows (378, 379) which have NaT date
        if pd.isna(date):
            return ('Other', 'other', 'unknown', 'Low')
        if pt == 'carousel album':
            return ('Useful', 'u. kosakata', 'edu carousel', 'Low')
        elif pt == 'reel':
            return ('Fun', 'f. trend', 'video trend', 'Low')
        elif pt == 'photo':
            return ('Engage', 'e. meme', 'relatable meme', 'Low')
        return ('Other', 'other', 'unknown', 'Low')

    # ── CAMPAIGN (Camp) ────────────────────────────────────────────────
    # Ramadan campaign "Kamu Baik Kita Baik"
    if any(kw in c for kw in ['kamu baik', 'kita baik', 'campaign ramadan',
                               'misi ramadan', 'point berkah', '4x point',
                               'istiqomah challenge', 'penutupan misi',
                               'minggu 2', 'minggu 3', 'minggu 4',
                               'minggu pertama campaign', 'minggu kedua',
                               'minggu ketiga', 'minggu keempat',
                               'roadmap ramadan', 'kejutan berkah',
                               'kepedulian', 'disiplin diri']):
        if 'istiqomah' in c or 'challenge' in c:
            return ('Camp', 'c. ramadan kamu baik', 'istiqomah challenge', 'High')
        if 'point berkah' in c or '4x point' in c or 'malam berkah' in c:
            return ('Camp', 'c. ramadan kamu baik', 'point berkah event', 'High')
        if 'roadmap' in c:
            return ('Camp', 'c. ramadan kamu baik', 'roadmap', 'High')
        if 'penutupan' in c or 'hasil' in c:
            return ('Camp', 'c. ramadan kamu baik', 'campaign recap', 'High')
        if any(kw in c for kw in ['minggu 2', 'minggu 3', 'minggu 4', 'minggu pertama', 'minggu kedua', 'minggu ketiga']):
            return ('Camp', 'c. ramadan kamu baik', 'weekly update', 'High')
        return ('Camp', 'c. ramadan kamu baik', 'campaign post', 'High')

    # TikTok Challenge "Lebih Baik Setiap Hari"
    if any(kw in c for kw in ['challenge tiktok', 'lebih baik setiap hari bersama mazii',
                               'highlight mingguan', 'pengumuman hasil challenge',
                               'q&a yuk! pertanyaan seputar challenge']):
        if 'pengumuman' in c or 'highlight' in c:
            return ('Camp', 'c. tiktok challenge', 'challenge recap', 'High')
        if 'q&a' in c:
            return ('Camp', 'c. tiktok challenge', 'challenge faq', 'High')
        return ('Camp', 'c. tiktok challenge', 'challenge announcement', 'High')

    # "lebih baik setiap hari" tied to challenge/campaign
    if 'lebih baik setiap hari' in c and ('mazii' in c or 'tuan bi' in c):
        return ('Camp', 'c. tiktok challenge', 'campaign content', 'Medium')

    # Ramadan giveaway
    if 'ramadan seru bareng mazii' in c or ('giveaway' in c and 'ramadan' in c):
        return ('Camp', 'c. ramadan giveaway', 'giveaway', 'High')
    if 'pengumuman hasil giveaway' in c:
        return ('Camp', 'c. ramadan giveaway', 'giveaway result', 'High')

    # Minigame JLPT / events
    if 'minigame' in c and ('jlpt' in c or 'prediksi nilai' in c or 'pamer nilai' in c or 'tebak' in c):
        return ('Engage', 'e. minigame', 'minigame jlpt', 'High')
    if 'minigame' in c and ('susun kata' in c or 'niat' in c):
        return ('Camp', 'c. ramadan kamu baik', 'minigame ramadan', 'High')
    if 'minigame' in c:
        return ('Engage', 'e. minigame', 'minigame', 'High')

    # Balap Itik campaign
    if 'balap itik' in c or 'itik balap' in c:
        if 'hasil' in c:
            return ('Camp', 'c. balap itik', 'campaign result', 'High')
        return ('Camp', 'c. balap itik', 'campaign promo', 'High')

    # Halloween deal
    if 'halloween' in c:
        return ('Sale', 's. event sale', 'halloween deal', 'High')

    # Black Friday
    if 'black fi' in c:
        return ('Sale', 's. event sale', 'black friday', 'High')

    # Birthday / Ultah
    if 'ultah' in c and 'mazii' in c:
        return ('Camp', 'c. anniversary', 'birthday promo', 'High')

    # Buku Catatan campaign / notebook
    if ('buku catatan' in c or 'notebook' in c) and ('bagikan' in c or 'hadiah' in c or 'minigame' in c):
        return ('Engage', 'e. minigame', 'notebook campaign', 'High')

    # ── SALE ───────────────────────────────────────────────────────────
    if any(kw in c for kw in ['diskon', 'promo', 'flash sale', 'deal', 'kode promo',
                               'setengah harga', 'upgrade', '60%', '50%']):
        # Check if it's mainly a sale post
        if any(kw in c for kw in ['diskon 60', 'diskon 50', 'flash sale', 'promo spesial',
                                   'back to school', 'setengah harga', 'belajar bareng = untung',
                                   'last chance', 'hanya berlaku', 'cuma hari ini',
                                   'cuma 2 hari', 'cuma 24 jam', '3.3 flash sale']):
            if 'ramadan' in c and ('50%' in c or 'diskon' in c) and 'campaign' not in c:
                return ('Sale', 's. ramadan sale', 'ramadan discount', 'High')
            if 'back to school' in c:
                return ('Sale', 's. event sale', 'back to school', 'High')
            if 'jlpt' in c and ('diskon' in c or 'promo' in c):
                return ('Sale', 's. jlpt sale', 'jlpt promo', 'High')
            return ('Sale', 's. utama', 'flash sale', 'High')
        # Sale-supporting posts
        if 'kode promo' in c or 'risa60' in c:
            return ('Sale', 's. kol promo', 'kol discount code', 'High')
        # Upgrade encouragement with discount
        if 'upgrade' in c and ('diskon' in c or '%' in c):
            return ('Sale', 's. utama', 'upgrade promo', 'High')
        # Product feature + sale hybrid → sale
        if 'premium' in c and ('diskon' in c or 'promo' in c):
            return ('Sale', 's. utama', 'premium promo', 'High')

    # Additional sale patterns
    if any(kw in c for kw in ['rp 199.000', 'gila promo', 'premium gratis']):
        return ('Sale', 's. utama', 'flash sale', 'High')

    # ── PRODUCT ────────────────────────────────────────────────────────
    # Mazii AI launch / feature
    if 'mazii ai' in c and ('lahir' in c or 'baru' in c or 'bisa apa' in c):
        return ('Product', 'p. peluncuran', 'mazii ai launch', 'High')

    if any(kw in c for kw in ['fitur', 'buku catatan', 'flashcard', 'ai conversation',
                               'pencarian kanji', 'pencarian ai', 'pencarian mendalam',
                               'pencarian kosakata', 'notebook mazii', 'kaiwa',
                               'latihan soal jlpt', 'simulasi ujian', 'image translati',
                               'terjemah kilat']):
        # Feature highlight
        if 'fitur buku catatan' in c or 'fitur "buku catatan"' in c:
            return ('Product', 'p. fitur', 'notebook feature', 'High')
        if 'flashcard' in c:
            return ('Product', 'p. fitur', 'flashcard feature', 'High')
        if 'ai conversation' in c or 'kaiwa' in c:
            return ('Product', 'p. fitur', 'ai kaiwa feature', 'High')
        if 'pencarian kanji' in c or 'cari kanji' in c:
            return ('Product', 'p. fitur', 'kanji search', 'High')
        if 'pencarian ai' in c or 'pencarian mendalam' in c:
            return ('Product', 'p. fitur', 'ai search', 'High')
        if 'simulasi ujian' in c or 'latihan soal jlpt' in c or '100+ simulasi' in c:
            return ('Product', 'p. fitur', 'jlpt practice', 'High')
        if 'image translati' in c or 'terjemah' in c:
            return ('Product', 'p. fitur', 'translation feature', 'High')
        if 'pencarian kosakata' in c:
            return ('Product', 'p. fitur', 'vocab search', 'High')
        return ('Product', 'p. fitur', 'feature highlight', 'Medium')

    # Mazii as app recommendation (not a specific feature, but promoting the app)
    # Only match if the actual content (before footer) mentions these patterns
    content_before_footer = c.split('________________')[0].strip() if '________________' in c else c
    if re.search(r'mazii.*(bukan sekadar|super lengkap|nomor 1)', content_before_footer):
        return ('Product', 'p. review app', 'app recommendation', 'High')

    # Buku catatan codes / kode
    if 'kode buku catatan' in c or ('buku catatan' in c and 'kode' in c):
        return ('Product', 'p. fitur', 'notebook codes', 'High')

    # JLPT test update in app
    if 'jlpt' in c and ('update' in c or 'tes jlpt' in c or 'jlct' in c) and 'udah update' in c:
        return ('Product', 'p. cập nhật', 'jlpt test update', 'High')

    # Mascot
    if 'maskot' in c and 'mazii' in c:
        return ('Product', 'p. maskot', 'mascot intro', 'High')

    # App teaser / countdown
    if 'countdown' in c or ('ada yang baru' in c and 'mazii' in c):
        return ('Product', 'p. peluncuran', 'feature teaser', 'High')

    # ── NEWS JP ────────────────────────────────────────────────────────
    # Japan news / current events
    if any(kw in c for kw in ['perdana menteri', 'pm jepang', 'ishiba', 'takaichi',
                               'parlemen', 'resign', 'mengundurkan diri',
                               'biaya ujian jlpt berubah', 'pendaftaran jlpt']):
        if 'biaya ujian' in c or 'pendaftaran jlpt' in c:
            return ('News jp', 'n. info jlpt', 'jlpt info update', 'High')
        return ('News jp', 'n. politik jp', 'japan politics', 'High')

    if any(kw in c for kw in ['tsunami', 'gempa', 'bencana']) and 'jepang' in c:
        return ('News jp', 'n. bencana jp', 'japan disaster news', 'High')

    # Inspirational news from Japan
    if any(kw in c for kw in ['penghargaan', 'risky aulia', 'pidato bahasa jepang',
                               'menyelamatkan', 'onoda', 'terlambat 5 menit']):
        if 'risky aulia' in c or 'pidato' in c:
            return ('News jp', 'n. indonesia-jepang', 'indonesian in japan', 'High')
        if 'menyelamatkan' in c:
            return ('News jp', 'n. indonesia-jepang', 'indonesian hero in japan', 'High')
        if 'onoda' in c or 'terlambat' in c:
            return ('News jp', 'n. budaya jp', 'japan discipline culture', 'High')
        return ('News jp', 'n. berita jp', 'japan news', 'High')

    # Japan life / generasi baru / perjanjian
    if ('generasi baru' in c or 'perjanjian' in c) and 'jepang' in c:
        return ('News jp', 'n. berita jp', 'japan society news', 'Medium')

    # Indonesia-Japan relation stories
    if any(kw in c for kw in ['siswa jepang berlarian', 'jcosyogyakarta',
                               'meninggalkan indonesia', 'berangkat ke jepang',
                               'kepulangan pelajar']):
        return ('News jp', 'n. indonesia-jepang', 'indonesia-japan bond', 'High')

    # ── ENGAGE ─────────────────────────────────────────────────────────
    # Quiz
    if any(kw in c for kw in ['quiz time', 'uji nihongo', 'tebak', 'dengar baik-baik',
                               'apa jawabannya']):
        return ('Engage', 'e. quiz', 'quiz bahasa jepang', 'High')

    # Direct engagement questions (relate, tim mana, comment)
    if any(kw in c for kw in ['kamu tim yang mana', 'kalian tim mana', 'tim yang mana',
                               'tim mana', 'comment di bawah', 'cung di komentar',
                               'tulis di kolom komentar', 'ada yang relate',
                               'coba tulis pengalaman', 'kamu relate']):
        # But check if it's primarily useful/fun content with a CTA
        # Only classify as Engage if the engagement IS the main purpose
        if len(c) < 200 or c.count('?') >= 2:
            pass  # will check below for more specific content

    # Flex JLPT results
    if 'flex' in c and 'jlpt' in c:
        return ('Engage', 'e. ugc', 'flex jlpt', 'High')
    if 'flex dikit' in c or ('user mazii' in c and 'tembus' in c):
        return ('Engage', 'e. ugc', 'user showcase', 'High')

    # JLPT result discussion
    if any(kw in c for kw in ['hasil jlpt', 'dunia terbagi', 'lagi rame banget bahas hasil',
                               'comment "lulus"']):
        if 'diskon' in c or 'upgrade' in c:
            return ('Sale', 's. jlpt sale', 'jlpt result promo', 'High')
        return ('Engage', 'e. jlpt community', 'jlpt result discussion', 'High')

    # Check-in daily campaign
    if 'check-in harian' in c or ('5 juta check-in' in c):
        return ('Camp', 'c. check-in', 'check-in campaign', 'High')

    # ── USEFUL ─────────────────────────────────────────────────────────
    # Kosakata / vocabulary
    if any(kw in c for kw in ['kosakata', 'kotoba', 'kata kerja', 'cara bilang',
                               '5 cara bilang', 'cara mengucapkan',
                               'ungkapan', 'frasa jepang', 'sapaan', 'terima kasih',
                               'variasi', 'artinya', 'kalimat jepang']):
        if 'kosakata hot' in c or 'kosakata minggu' in c:
            return ('Useful', 'u. kosakata', 'weekly vocab', 'High')
        if 'kosakata penting' in c or 'kosakata wajib' in c:
            return ('Useful', 'u. kosakata', 'essential vocab', 'High')
        if 'kosakata ramadhan' in c or 'ramadhan' in c or 'ramadan' in c:
            return ('Useful', 'u. kosakata', 'ramadan vocab', 'High')
        if 'ucapan' in c and ('nyepi' in c or 'ramad' in c):
            return ('Useful', 'u. kosakata', 'seasonal greeting', 'High')
        if 'cara bilang' in c or 'cara mengucapkan' in c:
            return ('Useful', 'u. kosakata', 'expression variants', 'High')
        if 'buka puasa' in c or 'menu' in c:
            return ('Useful', 'u. kosakata', 'ramadan vocab', 'High')
        if 'sapaan' in c:
            return ('Useful', 'u. kosakata', 'greeting vocab', 'High')
        if 'ungkapan' in c:
            if 'santai' in c or 'sehari-hari' in c:
                return ('Useful', 'u. kosakata', 'casual expressions', 'High')
            return ('Useful', 'u. kosakata', 'expressions', 'High')
        if 'kata kerja' in c or 'kotoba kata kerja' in c:
            return ('Useful', 'u. kosakata', 'verb vocab', 'High')
        if 'kontruksi' in c or 'konstruksi' in c:
            return ('Useful', 'u. kosakata', 'construction vocab', 'Medium')
        return ('Useful', 'u. kosakata', 'vocabulary', 'High')

    # Grammar
    if any(kw in c for kw in ['tata bahasa', 'grammar', 'bentuk て', 'penggunaan',
                               'ngữ pháp', 'partikel']):
        if 'bentuk て' in c:
            return ('Useful', 'u. tata bahasa', 'te-form grammar', 'High')
        if 'penggunaan' in c:
            return ('Useful', 'u. tata bahasa', 'word usage', 'High')
        if 'grammar' in c and ('cek' in c or 'perbaiki' in c):
            return ('Product', 'p. fitur', 'grammar check feature', 'High')
        return ('Useful', 'u. tata bahasa', 'grammar lesson', 'High')

    # Kanji
    if any(kw in c for kw in ['kanji', '漢字']):
        if 'jlpt kanji' in c:
            return ('Useful', 'u. kanji', 'jlpt kanji', 'High')
        if any(kw in c for kw in ['belajar kanji', 'taklukkan kanji', 'cari kanji']):
            if 'promo' in c or 'diskon' in c:
                return ('Sale', 's. utama', 'kanji promo', 'High')
            if 'mazii' in c and ('fitur' in c or 'cari' in c):
                return ('Product', 'p. fitur', 'kanji search', 'Medium')
            return ('Useful', 'u. kanji', 'kanji lesson', 'High')
        if 'kanji pemula' in c or 'nih, kanji' in c:
            return ('Useful', 'u. kanji', 'basic kanji', 'High')
        if 'depresi' in c or '鬱' in c:
            return ('Fun', 'f. trivia jp', 'kanji trivia', 'High')
        # Kanji meme/relatable
        if any(kw in c for kw in ['pusing', 'takut', 'error 404', 'stress', 'loading',
                                   'susah', 'bingung']):
            return ('Fun', 'f. meme belajar', 'kanji struggle meme', 'High')
        return ('Useful', 'u. kanji', 'kanji lesson', 'Medium')

    # JLPT specific content
    if 'jlpt' in c:
        if any(kw in c for kw in ['tips', 'semangat', 'persiapan', 'musim ujian',
                                   'sudah selesai', 'sudah dekat', 'menjelang',
                                   'pejuang n5', 'level mana']):
            if 'diskon' in c or 'promo' in c or 'upgrade' in c:
                return ('Sale', 's. jlpt sale', 'jlpt period promo', 'High')
            if 'sudah selesai' in c or 'setelah jlpt' in c or '1 minggu setelah' in c:
                return ('Engage', 'e. jlpt community', 'post-jlpt mood', 'High')
            if 'musim ujian' in c or 'sudah dekat' in c:
                return ('Product', 'p. fitur', 'jlpt prep feature', 'High')
            return ('Useful', 'u. jlpt', 'jlpt preparation', 'Medium')
        if 'latihan' in c or 'tes' in c:
            return ('Useful', 'u. jlpt', 'jlpt practice', 'High')
        if 'n0' in c:
            return ('Fun', 'f. meme belajar', 'jlpt joke', 'High')
        if 'skor' in c or 'nilai' in c or 'lulus' in c:
            return ('Engage', 'e. jlpt community', 'jlpt results', 'High')
        return ('Useful', 'u. jlpt', 'jlpt content', 'Medium')

    # Listening practice
    if any(kw in c for kw in ['listening', 'latihan listening', 'chokai', 'dengarkan']):
        if 'loading' in c or 'bingung' in c:
            return ('Fun', 'f. meme belajar', 'listening struggle', 'High')
        return ('Useful', 'u. listening', 'listening practice', 'High')

    # Conversation / Kaiwa / practical Japanese
    if any(kw in c for kw in ['percakapan', 'perkenalan', 'interview',
                               'tanya arah', 'tanya loket', 'cara nanya',
                               'pidato bahasa jepang']):
        if 'interview' in c:
            return ('Useful', 'u. percakapan', 'interview practice', 'High')
        if 'perkenalan' in c:
            return ('Useful', 'u. percakapan', 'self introduction', 'High')
        if 'pidato' in c:
            return ('Useful', 'u. percakapan', 'speech practice', 'High')
        if 'tanya' in c:
            return ('Useful', 'u. percakapan', 'practical conversation', 'High')
        return ('Useful', 'u. percakapan', 'conversation practice', 'High')

    # Hiragana / Katakana basics
    if any(kw in c for kw in ['hiragana', 'katakana', 'huruf jepang']):
        if 'mirip' in c or 'bingung' in c or 'salah baca' in c:
            return ('Fun', 'f. meme belajar', 'kana confusion meme', 'Medium')
        return ('Useful', 'u. huruf', 'hiragana katakana', 'High')

    # Idiom / kotowaza / unique expressions
    if any(kw in c for kw in ['idiom', '首を長くして', '鼻が高い', 'secara harfiah',
                               'ungkapan ini', 'jangan salah arti', 'terjemahkan kata per kata',
                               'jangan terjemahkan', 'kuchisabishii', 'あごが落ちる']):
        return ('Useful', 'u. idiom jp', 'japanese idiom', 'High')

    # Keigo / politeness levels
    if any(kw in c for kw in ['keigo', 'dari casual', 'lebih sopan', 'level', 'maaf']):
        if 'level' in c and ('upgrade' in c or 'casual' in c or 'keigo' in c):
            return ('Useful', 'u. keigo', 'keigo lesson', 'High')
        if 'maaf di bahasa jepang' in c or 'maaf' in c and 'level' in c:
            return ('Useful', 'u. kosakata', 'apology expressions', 'High')

    # Word meaning deep dive (toru, tsuku, yabai, etc.)
    if any(kw in c for kw in ['dibaca "toru"', 'yabai', 'つく', 'つける',
                               'banyak cara baca', 'satu kata, banyak']):
        if 'yabai' in c and 'lapar' in c:
            return ('Fun', 'f. meme belajar', 'yabai meme', 'High')
        if 'yabai' in c:
            return ('Useful', 'u. kosakata', 'slang vocab', 'High')
        return ('Useful', 'u. kosakata', 'word deep dive', 'High')

    # Learning from anime
    if any(kw in c for kw in ['belajar bahasa jepang lewat anime', 'belajar dari anime',
                               'anime rekomendasi untuk belajar',
                               'kosakata nempel', 'latihan kaiwa']):
        return ('Useful', 'u. belajar via anime', 'learn from anime', 'High')

    # Learning from song
    if any(kw in c for kw in ['belajar bahasa jepang sambil dengerin lagu',
                               'belajar kosakata', 'lagu ini']) and 'belajar' in c:
        if 'lagu' in c:
            return ('Useful', 'u. belajar via lagu', 'learn from song', 'High')

    # Motivation for learning
    if any(kw in c for kw in ['kehilangan motivasi', 'semangat belajar',
                               'jangan nyerah', 'tips biar', 'motivasi',
                               'cara simpel buat balikin', 'mulai dari satu kata',
                               'pelan-pelan tapi konsisten', 'lebih baik setiap hari']):
        if 'mazii' in c and ('fitur' in c or 'download' in c or 'update' in c):
            return ('Product', 'p. motivasi belajar', 'motivational product', 'Medium')
        return ('Useful', 'u. motivasi', 'learning motivation', 'High')

    # ── FUN ────────────────────────────────────────────────────────────
    # Anime content (non-educational)
    if any(kw in c for kw in ['anime', 'dan da dan', 'dandadan', 'one piece', 'naruto',
                               'doraemon', 'shinchan', 'evangelion', 'oregairu',
                               'attack on titan', 'kimi no nawa', 'your name',
                               'suzume', 'silent siren', 'ghibli', 'setsuko',
                               'otama', 'hashira', 'luffy', '5cm per detik',
                               'graveyof', 'fireflies', 'ichigomashimaro']):
        # Anime scene / discussion
        if any(kw in c for kw in ['scene', 'adegan', 'merinding', 'hati hancur',
                                   'meledak', 'air mata']):
            return ('Fun', 'f. anime', 'iconic anime scene', 'High')
        # Anime song / ost
        if any(kw in c for kw in ['ost', 'lagu', 'opening', 'nyanyi', 'lagu',
                                   'melodinya', 'shinzou wo sasageyo', 'baka song']):
            return ('Fun', 'f. anime', 'anime song', 'High')
        # Anime parody / fun
        if any(kw in c for kw in ['parodi', 'dr. tirta', 'loli', 'panci']):
            return ('Fun', 'f. anime', 'anime parody', 'High')
        # Anime for learning
        if 'belajar' in c:
            return ('Useful', 'u. belajar via anime', 'learn from anime', 'High')
        # General anime fun
        return ('Fun', 'f. anime', 'anime content', 'High')

    # Japanese TV shows / game shows / entertainment
    if any(kw in c for kw in ['game show', 'acara tv', 'kasou taishou', 'baka tono',
                               'tv jepang', 'show jepang', 'iklan jepang',
                               'iklan lipstik', 'britain\'s got talent']):
        return ('Fun', 'f. hiburan jp', 'japanese tv show', 'High')

    # Japan unique / quirky facts
    if any(kw in c for kw in ['naik harga', 'minta maaf', 'gari-gari kun',
                               'tidak pernah gagal mengejutkan',
                               'hal besar banget', 'hobi yang lucu',
                               'anjing polisi', 'konbini staff',
                               'bunga sakura', 'obon',
                               'membungkuk', 'ojigi', 'masjid tertua',
                               'kebun binatang', 'bayi monyet']):
        if 'budaya' in c or 'obon' in c or 'membungkuk' in c or 'ojigi' in c:
            return ('Fun', 'f. budaya jp', 'japan culture', 'High')
        if 'masjid' in c:
            return ('Fun', 'f. budaya jp', 'islam in japan', 'High')
        return ('Fun', 'f. trivia jp', 'japan unique facts', 'High')

    # Japan unique culture shown on TV / hijab
    if 'hijab' in c and 'jepang' in c:
        return ('Fun', 'f. budaya jp', 'cultural understanding', 'High')

    # Memes about learning Japanese
    if any(kw in c for kw in ['relate', 'pusing', 'loading', 'susah',
                               'berat', 'stress', 'error', 'nyerah',
                               'buffering', 'bengong', 'nyasar',
                               'arigathanks', 'sumima sorry', 'chotto minute']):
        if 'arigathanks' in c or 'sumima sorry' in c:
            return ('Fun', 'f. meme belajar', 'nihongo mix meme', 'High')
        if any(kw in c for kw in ['pusing', 'loading', 'error', 'buffering', 'stress', 'susah']):
            if 'belajar' in c or 'bahasa jepang' in c or 'kanji' in c or 'jepang' in c:
                return ('Fun', 'f. meme belajar', 'learning struggle meme', 'High')
        if 'relate' in c:
            if 'kerja' in c:
                return ('Fun', 'f. meme kehidupan', 'work life meme', 'Medium')
            return ('Fun', 'f. meme belajar', 'relatable learning meme', 'Medium')

    # Trend / viral content
    if any(kw in c for kw in ['raja parodi', 'cheerleading', 'ninja',
                               '108 tahun', 'tukang cukur', 'atletnya',
                               'polisi jepang yang lucu']):
        return ('Fun', 'f. trend', 'viral japan content', 'High')

    # Music / song (not learning-focused)
    if any(kw in c for kw in ['lagu', 'merinding', 'cover', 'nyanyi', 'idol',
                               'konser', 'coldplay']):
        if 'belajar' in c:
            return ('Useful', 'u. belajar via lagu', 'learn from song', 'Medium')
        return ('Fun', 'f. musik jp', 'japanese music', 'High')

    # Indonesian in Japan stories (fun / inspirational)
    if any(kw in c for kw in ['mbaknya', 'fasih', 'tv jepang', 'orang indonesia',
                               'hebatnya orang indonesia', 'murid indonesia',
                               'bahasa jawa', 'kerja kaigo']):
        if 'kerja kaigo' in c:
            return ('Fun', 'f. kisah di jp', 'working in japan story', 'High')
        if 'bahasa jawa' in c:
            return ('Fun', 'f. trivia jp', 'javanese-japanese connection', 'High')
        return ('Fun', 'f. kisah di jp', 'indonesian in japan', 'High')

    # Celebrity / K-pop / idol in Japan context
    if any(kw in c for kw in ['idol korea', 'k-pop', 'fangirling']):
        return ('Fun', 'f. hiburan jp', 'kpop in japan', 'Medium')

    # Ramadan fun / relatable (not educational, not campaign)
    if 'ramadan' in c or 'puasa' in c or 'sahur' in c or 'lebaran' in c:
        if 'belajar' in c and 'misi' not in c and 'campaign' not in c:
            if 'niat' in c or 'mau' in c or 'dekat' in c or 'sudah' in c:
                return ('Engage', 'e. ramadan', 'ramadan anticipation', 'High')
            return ('Fun', 'f. ramadan', 'ramadan x nihongo', 'Medium')
        if 'selamat' in c or 'berkah' in c:
            return ('Engage', 'e. ramadan', 'ramadan greeting', 'High')
        if 'tidur' in c or 'maraton anime' in c:
            return ('Fun', 'f. ramadan', 'ramadan meme', 'High')
        if 'melepas' in c or 'belum siap' in c:
            return ('Fun', 'f. ramadan', 'post-ramadan meme', 'High')
        if 'mode: on' in c:
            return ('Fun', 'f. ramadan', 'ramadan motivation', 'Medium')
        return ('Engage', 'e. ramadan', 'ramadan content', 'Medium')

    # Life in Japan / work life
    if any(kw in c for kw in ['kerja', 'gaji', 'tinggal di', 'berangkat',
                               'bangun jam 4', 'hataraite']):
        if 'gaji' in c and ('25 juta' in c or 'miliar' in c):
            return ('Engage', 'e. aspirasi', 'japan career dream', 'High')
        if 'bangun jam 4' in c:
            return ('Fun', 'f. meme kehidupan', 'indonesia vs japan', 'High')
        if 'hataraite' in c:
            return ('Fun', 'f. meme kehidupan', 'work grind meme', 'High')
        if 'kerja di jepang' in c or 'kerja' in c:
            return ('Fun', 'f. kisah di jp', 'working in japan', 'Medium')

    # Pacaran / love / relationship in JP context
    if any(kw in c for kw in ['pacaran', 'cinta', 'valentine', 'jadian']):
        if 'valentine' in c:
            return ('Fun', 'f. seasonal', 'valentine content', 'High')
        return ('Fun', 'f. hiburan jp', 'love in japan', 'Medium')

    # Christmas
    if 'christmas' in c or 'natalan' in c:
        return ('Fun', 'f. seasonal', 'christmas content', 'High')

    # Prabowo / president
    if 'prabowo' in c or 'presiden' in c:
        return ('News jp', 'n. indonesia-jepang', 'indonesia-japan diplomacy', 'High')

    # General "unique Japan" content
    if 'jepang' in c and any(kw in c for kw in ['unik', 'kreatif', 'aneh', 'lucu']):
        return ('Fun', 'f. trivia jp', 'japan uniqueness', 'Medium')

    # ── Remaining fallback patterns ────────────────────────────────────

    # Posts with only boilerplate (Mazii footer) and minimal content
    if len(c.split('________________')[0].strip()) < 15:
        # Very short content before footer
        if pt == 'reel':
            return ('Fun', 'f. trend', 'short video', 'Low')
        return ('Other', 'other', 'minimal content', 'Low')

    # Catch-all engagement
    if any(kw in c for kw in ['komen', 'comment', 'tulis di', 'coba komen']):
        if '?' in c:
            return ('Engage', 'e. tanya jawab', 'engagement question', 'Medium')

    # General Mazii promo / download CTA
    if any(kw in c for kw in ['download mazii', 'unduh mazii', 'update aplikasi',
                               'update mazii', 'link di bio']):
        if 'mau jago' in c or 'belajar' in c:
            return ('Product', 'p. cta download', 'app download cta', 'Medium')

    # Emotional / inspirational content
    if any(kw in c for kw in ['mimpi', 'semangat', 'tertawa dan menangis',
                               'perjuangan', 'setahun terakhir', 'bencana',
                               'kehilangan', 'doa']):
        if 'bencana' in c or 'setahun terakhir' in c:
            return ('Engage', 'e. emotional', 'emotional content', 'High')
        return ('Engage', 'e. emotional', 'inspirational content', 'Medium')

    # Anime quote
    if any(kw in c for kw in ['mechamaru', 'quote', '言葉']):
        return ('Fun', 'f. anime', 'anime quote', 'High')

    # General fun/entertaining reels about Japan
    if pt == 'reel' and 'jepang' in c:
        return ('Fun', 'f. trivia jp', 'japan fun content', 'Low')

    # Catch-all
    if pt == 'reel':
        return ('Fun', 'f. trend', 'entertainment reel', 'Low')
    if pt == 'carousel album':
        return ('Useful', 'u. kosakata', 'educational carousel', 'Low')
    if pt == 'photo':
        return ('Fun', 'f. meme belajar', 'general meme', 'Low')

    return ('Other', 'other', 'uncategorized', 'Low')


# ── Apply classification ───────────────────────────────────────────────────
results = df.apply(classify, axis=1, result_type='expand')
results.columns = ['Pillar', 'Topic', 'Angle', 'Confidence']

df['Pillar'] = results['Pillar']
df['Topic'] = results['Topic']
df['Angle'] = results['Angle']
df['Confidence'] = results['Confidence']

# ── Manual corrections for specific posts I noticed during review ──────────
corrections = {
    # Post 0: Carousel Album NULL → likely educational (Carousel format)
    # Already handled by NULL logic

    # Fix formerly "p. review app" misclassifications (caught by Mazii footer)
    2: ('Engage', 'e. tanya jawab', 'name in japanese', 'High'),
    4: ('Useful', 'u. kosakata', 'expression variants', 'High'),
    5: ('Useful', 'u. kosakata', 'basic vocab list', 'High'),
    7: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    9: ('Fun', 'f. trivia jp', 'japan creative ads', 'High'),
    13: ('Useful', 'u. kosakata', 'basic vocab', 'High'),
    15: ('Fun', 'f. trivia jp', 'cute japan animal', 'High'),
    17: ('Useful', 'u. kosakata', 'expression variants', 'High'),
    19: ('Fun', 'f. hiburan jp', 'japanese tv show', 'High'),
    20: ('Useful', 'u. tata bahasa', 'word usage', 'High'),
    21: ('Useful', 'u. kosakata', 'valentine expressions', 'High'),
    22: ('Fun', 'f. seasonal', 'valentine content', 'High'),
    23: ('Engage', 'e. quiz', 'nihongo quiz', 'High'),
    24: ('Fun', 'f. meme belajar', 'gaming x nihongo meme', 'High'),
    25: ('Engage', 'e. quiz', 'quiz question', 'High'),
    26: ('Fun', 'f. trivia jp', 'javanese-japanese connection', 'High'),
    27: ('Useful', 'u. kosakata', 'expression variants', 'High'),
    28: ('Fun', 'f. hiburan jp', 'japanese comedy', 'High'),
    34: ('Useful', 'u. percakapan', 'practical conversation', 'High'),
    36: ('Useful', 'u. kosakata', 'ramadan vocab', 'High'),
    38: ('Fun', 'f. trend', 'fun reel', 'Medium'),
    40: ('Useful', 'u. kosakata', 'ramadan vocab', 'High'),
    43: ('Useful', 'u. kosakata', 'seasonal greeting', 'High'),
    44: ('Fun', 'f. trivia jp', 'funny japan police', 'High'),
    45: ('Fun', 'f. meme belajar', 'jlpt journey meme', 'High'),
    46: ('Useful', 'u. percakapan', 'asking directions', 'High'),
    48: ('Useful', 'u. kosakata', 'seasonal greeting', 'High'),
    49: ('Useful', 'u. kosakata', 'ramadan food vocab', 'High'),
    53: ('Fun', 'f. ramadan', 'post-ramadan meme', 'High'),
    57: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    58: ('Useful', 'u. kosakata', 'taste vocab', 'High'),
    59: ('Useful', 'u. percakapan', 'practical conversation', 'High'),
    250: ('News jp', 'n. indonesia-jepang', 'indonesian hero in japan', 'High'),
    255: ('Useful', 'u. percakapan', 'interview reference', 'High'),
    257: ('Fun', 'f. meme belajar', 'relatable meme', 'Medium'),

    # Post 1: Reel with just emoji + footer → short fun content
    1: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 3: Reel with just footer → short fun content
    3: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 6: "Kami bahkan belum rencanain tahun 2024" → meme/trend
    6: ('Fun', 'f. trend', 'relatable meme', 'High'),
    # Post 8: Carousel with just footer → likely educational
    8: ('Useful', 'u. kosakata', 'edu carousel', 'Low'),
    # Post 10: Reel just emoji + footer
    10: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 12: E-I-E-I-O → fun content
    12: ('Fun', 'f. trend', 'fun reel', 'Medium'),
    # Post 16: konbini staff → Japan daily life fun
    16: ('Fun', 'f. trivia jp', 'japan daily life', 'Medium'),
    # Post 29: Mazii new feature teaser
    29: ('Product', 'p. peluncuran', 'feature teaser', 'High'),
    # Post 32: Ramadan greeting
    32: ('Engage', 'e. ramadan', 'ramadan greeting', 'High'),
    # Post 33: Ramadan song vocab → useful + ramadan
    33: ('Useful', 'u. kosakata', 'ramadan vocab', 'High'),
    # Post 39: just footer → minimal content reel
    39: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 41: Japanese barber video → fun trivia
    41: ('Fun', 'f. trivia jp', 'viral japan content', 'High'),
    # Post 42: learn vocab from song
    42: ('Useful', 'u. belajar via lagu', 'learn from song', 'Medium'),
    # Post 47: just footer → Reel
    47: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 50: emotional journey learning JP → relatable meme
    50: ('Fun', 'f. meme belajar', 'learning journey meme', 'High'),
    # Post 51: Joey Tribbiani Japanese dub → fun
    51: ('Fun', 'f. hiburan jp', 'japanese dub parody', 'High'),
    # Post 54: 108-year-old barber → Japan trivia
    54: ('Fun', 'f. trivia jp', 'inspirational japan story', 'High'),
    # Post 55: Kanji meme
    55: ('Fun', 'f. meme belajar', 'kanji meme', 'High'),
    # Post 56: Nostalgic anime song → anime music
    56: ('Fun', 'f. anime', 'anime nostalgia', 'High'),
    # Post 61: anime style + music
    61: ('Fun', 'f. anime', 'anime aesthetic', 'Medium'),
    # Post 63: Grave of the Fireflies scene
    63: ('Fun', 'f. anime', 'iconic anime scene', 'High'),
    # Post 64: "Ada yang mirip begini nggak" → relatable
    64: ('Fun', 'f. meme belajar', 'relatable meme', 'Medium'),
    # Post 66: "Kamu relate yang nomor berapa" → learning struggle
    66: ('Fun', 'f. meme belajar', 'relatable learning meme', 'High'),
    # Post 67: Gaji 25 juta, working in Japan dream
    67: ('Engage', 'e. aspirasi', 'japan career dream', 'High'),
    # Post 69: loss of motivation → useful
    69: ('Useful', 'u. motivasi', 'learning motivation', 'High'),
    # Post 71: Sakura beauty → Japan culture
    71: ('Fun', 'f. budaya jp', 'sakura culture', 'High'),
    # Post 72: Kanji meme + product CTA
    72: ('Fun', 'f. meme belajar', 'kanji meme', 'High'),
    # Post 73: Mazii download CTA for kanji → Product
    73: ('Product', 'p. cta download', 'kanji learning cta', 'High'),
    # Post 74: sosmed semangat vs reality → meme
    74: ('Fun', 'f. meme belajar', 'relatable learning meme', 'High'),
    # Post 75: Loss of motivation story → useful
    75: ('Useful', 'u. motivasi', 'motivation story', 'High'),
    # Post 76: Minecraft JP voice actor → fun trivia
    76: ('Fun', 'f. trivia jp', 'japan voice actor', 'High'),
    # Post 77: story of working in Japan → inspirational
    77: ('Fun', 'f. kisah di jp', 'working in japan story', 'High'),
    # Post 78: KOL promo code RISA60
    78: ('Sale', 's. kol promo', 'kol discount code', 'High'),
    # Post 79: "Apa alasanmu?" learn JP → engage
    79: ('Engage', 'e. tanya jawab', 'why learn japanese', 'High'),
    # Post 80: "Apa hal tersulit" → engage question
    80: ('Engage', 'e. tanya jawab', 'engagement question', 'High'),
    # Post 81: Tuan Bi journey → campaign content
    81: ('Camp', 'c. tiktok challenge', 'campaign content', 'High'),
    # Post 83: "confess buat putus" → trend/fun
    83: ('Fun', 'f. trend', 'trend reel', 'Medium'),
    # Post 86: motivational JP phrases
    86: ('Useful', 'u. motivasi', 'japanese motivation phrases', 'High'),
    # Post 87: Akira anime 50 colors fact
    87: ('Fun', 'f. anime', 'anime trivia', 'High'),
    # Post 88: AoT opening song
    88: ('Fun', 'f. anime', 'anime song', 'High'),
    # Post 89: pidato practice reference
    89: ('Useful', 'u. percakapan', 'speech practice', 'High'),
    # Post 91: Genshin cover song → anime/music
    91: ('Fun', 'f. musik jp', 'anime cover song', 'High'),
    # Post 92: Raja parodi
    92: ('Fun', 'f. trend', 'viral japan content', 'High'),
    # Post 94: Indonesian going to Japan emotional story
    94: ('Fun', 'f. kisah di jp', 'going to japan story', 'High'),
    # Post 95: Mazii app review
    95: ('Product', 'p. review app', 'app recommendation', 'High'),
    # Post 96: Kanji learning encouragement + Mazii
    96: ('Product', 'p. fitur', 'kanji learning feature', 'High'),
    # Post 97: Dr. Tirta anime parody
    97: ('Fun', 'f. anime', 'anime parody', 'High'),
    # Post 98: Hijab explained on JP TV
    98: ('Fun', 'f. budaya jp', 'cultural understanding', 'High'),
    # Post 100: Dan Da Dan S2
    100: ('Fun', 'f. anime', 'anime content', 'High'),
    # Post 102: "Siapa yang Akan Menang" → fun
    102: ('Fun', 'f. trend', 'fun reel', 'Medium'),
    # Post 105: Indonesian socializing abroad
    105: ('Fun', 'f. kisah di jp', 'indonesian abroad', 'High'),
    # Post 106: Japanese idiom "bunga sebelah"
    106: ('Useful', 'u. idiom jp', 'japanese idiom', 'High'),
    # Post 107: Indonesian girl on JP TV
    107: ('Fun', 'f. kisah di jp', 'indonesian on japan tv', 'High'),
    # Post 108: Motivational Japanese words
    108: ('Useful', 'u. motivasi', 'japanese motivation words', 'High'),
    # Post 109: Learn JP from song Orange
    109: ('Useful', 'u. belajar via lagu', 'learn from song', 'High'),
    # Post 110: Japan surprises carousel
    110: ('Fun', 'f. trivia jp', 'japan surprises', 'High'),
    # Post 111: Learn from anime conversation
    111: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    # Post 112: AI Conversation practice feature
    112: ('Product', 'p. fitur', 'ai kaiwa feature', 'High'),
    # Post 113: Encouragement to start learning
    113: ('Useful', 'u. motivasi', 'learning motivation', 'High'),
    # Post 114: Your Name parody
    114: ('Fun', 'f. anime', 'anime parody', 'High'),
    # Post 115: Game show JP
    115: ('Fun', 'f. hiburan jp', 'japanese tv show', 'High'),
    # Post 116: Don't translate literally → useful
    116: ('Useful', 'u. tata bahasa', 'translation tips', 'High'),
    # Post 117: Learn JP to go on Yoasobi stage → meme
    117: ('Fun', 'f. meme belajar', 'motivation meme', 'High'),
    # Post 118: Hiragana Katakana basics
    118: ('Useful', 'u. huruf', 'hiragana katakana', 'High'),
    # Post 121: Kanji error 404 → meme
    121: ('Fun', 'f. meme belajar', 'kanji struggle meme', 'High'),
    # Post 123: "Tahapok desuwa" → fun trend
    123: ('Fun', 'f. trend', 'trend reel', 'Medium'),
    # Post 124: "Tebak nama anak" → fun
    124: ('Fun', 'f. trivia jp', 'name trivia', 'High'),
    # Post 127: Japanese couple style
    127: ('Fun', 'f. hiburan jp', 'love in japan', 'High'),
    # Post 129: Oregairu → learn from anime
    129: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    # Post 130: Rehat dari belajar → fun
    130: ('Fun', 'f. hiburan jp', 'entertainment break', 'High'),
    # Post 131: Enak banget show ini
    131: ('Fun', 'f. hiburan jp', 'japanese show', 'Medium'),
    # Post 132: Indonesia bangun jam 4 vs Jepang
    132: ('Fun', 'f. meme kehidupan', 'indonesia vs japan', 'High'),
    # Post 133: Pusar idiom
    133: ('Useful', 'u. idiom jp', 'japanese idiom', 'High'),
    # Post 135: kaigo worker story
    135: ('Fun', 'f. kisah di jp', 'working in japan story', 'High'),
    # Post 137: Percakapan bahasa Jepang
    137: ('Useful', 'u. percakapan', 'conversation practice', 'Medium'),
    # Post 138: Cheerleading ninja Japan BGT
    138: ('Fun', 'f. trivia jp', 'japan talent viral', 'High'),
    # Post 139: Post-JLPT mood
    139: ('Engage', 'e. jlpt community', 'post-jlpt mood', 'High'),
    # Post 141: Silent Siren last concert
    141: ('Fun', 'f. musik jp', 'farewell concert', 'High'),
    # Post 143: 5cm per second quote
    143: ('Fun', 'f. anime', 'anime quote', 'High'),
    # Post 144: Doraemon nostalgia
    144: ('Fun', 'f. anime', 'anime nostalgia', 'High'),
    # Post 146: Indonesian student in JP school
    146: ('Fun', 'f. kisah di jp', 'indonesian student in japan', 'High'),
    # Post 147: Indonesian singing JP song
    147: ('Fun', 'f. kisah di jp', 'indonesian talent japan', 'High'),
    # Post 148: Siri translation meme + Mazii AI
    148: ('Product', 'p. fitur', 'ai translation modes', 'High'),
    # Post 149: Katakana vs kanji confusion
    149: ('Fun', 'f. meme belajar', 'kana confusion meme', 'High'),
    # Post 150: Luffy baka song
    150: ('Fun', 'f. anime', 'anime song', 'High'),
    # Post 151: Japan aging meme
    151: ('Fun', 'f. meme kehidupan', 'life in japan meme', 'High'),
    # Post 152: Casual Japanese conversation
    152: ('Useful', 'u. percakapan', 'casual conversation', 'High'),
    # Post 153: "Onegaishimat" → fun
    153: ('Fun', 'f. trend', 'trend reel', 'Medium'),
    # Post 154: Tsunami vocab → useful + news
    154: ('Useful', 'u. kosakata', 'disaster vocab', 'High'),
    # Post 155: Tsunami news
    155: ('News jp', 'n. bencana jp', 'japan disaster news', 'High'),
    # Post 156: Doubutsu funny writing
    156: ('Fun', 'f. meme belajar', 'kanji writing meme', 'High'),
    # Post 157: Daily expressions
    157: ('Useful', 'u. kosakata', 'daily expressions', 'High'),
    # Post 158: Otama (One Piece) don't give up → motivation
    158: ('Useful', 'u. motivasi', 'anime motivation', 'High'),
    # Post 159: JP characters look alike → meme
    159: ('Fun', 'f. meme belajar', 'similar characters meme', 'High'),
    # Post 160: Japan stationery trivia
    160: ('Fun', 'f. trivia jp', 'japan trivia', 'Medium'),
    # Post 161: Naruto 80s version
    161: ('Fun', 'f. anime', 'anime reimagined', 'High'),
    # Post 162: Work life meme
    162: ('Fun', 'f. meme kehidupan', 'work life meme', 'Medium'),
    # Post 163: Word evolution 移り気
    163: ('Useful', 'u. kosakata', 'word evolution', 'High'),
    # Post 164: Obon festival culture
    164: ('Fun', 'f. budaya jp', 'obon festival', 'High'),
    # Post 165: N5 conversation practice
    165: ('Useful', 'u. percakapan', 'n5 conversation', 'High'),
    # Post 166: Kanji pemula list
    166: ('Useful', 'u. kanji', 'basic kanji', 'High'),
    # Post 167: Learning meme → forget quickly
    167: ('Fun', 'f. meme belajar', 'memory struggle meme', 'High'),
    # Post 168: Naruto hand signs
    168: ('Fun', 'f. anime', 'anime trivia', 'High'),
    # Post 169: Learning Japanese is hard meme
    169: ('Fun', 'f. meme belajar', 'learning difficulty meme', 'High'),
    # Post 171: understand exam but not real speech
    171: ('Fun', 'f. meme belajar', 'listening gap meme', 'High'),
    # Post 172: Sad anime scene (love/loss)
    172: ('Fun', 'f. anime', 'anime emotional scene', 'High'),
    # Post 173: JLPT results anticipation
    173: ('Engage', 'e. jlpt community', 'jlpt result anticipation', 'High'),
    # Post 174: Dandadan S2 live OP
    174: ('Fun', 'f. anime', 'anime content', 'High'),
    # Post 178: Anime scene that changed industry
    178: ('Fun', 'f. anime', 'iconic anime scene', 'High'),
    # Post 179: Anime scene romantic → recommend for learning
    179: ('Fun', 'f. anime', 'anime recommendation', 'High'),
    # Post 182: Japan unique entertainment
    182: ('Fun', 'f. hiburan jp', 'japan entertainment', 'High'),
    # Post 183: Simple advice + learning JP
    183: ('Fun', 'f. kisah di jp', 'life in japan advice', 'Medium'),
    # Post 185: Learn expression from dubbing
    185: ('Useful', 'u. kosakata', 'expressive vocab', 'High'),
    # Post 186: Indonesian leaders as anime OP
    186: ('Fun', 'f. anime', 'anime parody', 'High'),
    # Post 187: PM Ishiba resignation news (photo)
    187: ('News jp', 'n. politik jp', 'japan politics', 'High'),
    # Post 188: "Bahasa 0% Penderitaan 100%" → learning meme
    188: ('Fun', 'f. meme belajar', 'learning struggle meme', 'High'),
    # Post 191: Double standard humor Japan
    191: ('Fun', 'f. trend', 'viral japan content', 'Medium'),
    # Post 193: Learning kanji for years still loading
    193: ('Fun', 'f. meme belajar', 'kanji struggle meme', 'High'),
    # Post 194: Hashira idol parody
    194: ('Fun', 'f. anime', 'anime parody', 'High'),
    # Post 195: Anime OST sounds like Indonesian song
    195: ('Fun', 'f. anime', 'anime song comparison', 'High'),
    # Post 199: Mechamaru quote → anime quote
    199: ('Fun', 'f. anime', 'anime quote', 'High'),
    # Post 200: Japan + India future generation
    200: ('News jp', 'n. berita jp', 'japan society news', 'Medium'),
    # Post 201: min understand all JP words → meme
    201: ('Fun', 'f. meme belajar', 'sarcastic learning meme', 'Medium'),
    # Post 204: Tanjiro listening practice
    204: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    # Post 211: Learn JP from anime scene
    211: ('Useful', 'u. belajar via anime', 'learn from anime scene', 'High'),
    # Post 212: Learn from anime Ichigomashimaro
    212: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    # Post 213: Grammar check AI feature
    213: ('Product', 'p. fitur', 'grammar check feature', 'High'),
    # Post 214: Essential greetings
    214: ('Useful', 'u. kosakata', 'greeting vocab', 'High'),
    # Post 215: "Gak sesusah itu" + Mazii CTA
    215: ('Product', 'p. cta download', 'app download cta', 'Medium'),
    # Post 216: Going to Japan happiness story
    216: ('Fun', 'f. kisah di jp', 'going to japan story', 'High'),
    # Post 217: Japanese idiom 首を長くして
    217: ('Useful', 'u. idiom jp', 'japanese idiom', 'High'),
    # Post 218: K-pop idol speaking Japanese
    218: ('Fun', 'f. hiburan jp', 'kpop in japan', 'Medium'),
    # Post 220: Gari-Gari Kun price apology
    220: ('Fun', 'f. trivia jp', 'japan unique facts', 'High'),
    # Post 221: Just emoji → minimal
    221: ('Fun', 'f. trend', 'short reel', 'Low'),
    # Post 222: Start from listening practice
    222: ('Useful', 'u. listening', 'listening encouragement', 'Medium'),
    # Post 223: Yabai meme photo
    223: ('Fun', 'f. meme belajar', 'yabai meme', 'High'),
    # Post 224: Kasou Taishou show
    224: ('Fun', 'f. hiburan jp', 'japanese tv show', 'High'),
    # Post 225: Ojigi bowing culture
    225: ('Fun', 'f. budaya jp', 'japan etiquette', 'High'),
    # Post 226: Sanae Takaichi PM news
    226: ('News jp', 'n. politik jp', 'japan politics', 'High'),
    # Post 227: Hataraite work meme
    227: ('Fun', 'f. meme kehidupan', 'work grind meme', 'High'),
    # Post 228: Parliament sleeping meme
    228: ('Fun', 'f. trend', 'japan politics meme', 'Medium'),
    # Post 229: Multiple readings of TORU
    229: ('Useful', 'u. kosakata', 'word deep dive', 'High'),
    # Post 232: Mazii AI mascot promo
    232: ('Product', 'p. maskot', 'mascot promo', 'High'),
    # Post 233: Athletic girl → viral
    233: ('Fun', 'f. trend', 'viral japan content', 'Medium'),
    # Post 234: Casual to keigo upgrade
    234: ('Useful', 'u. keigo', 'keigo lesson', 'High'),
    # Post 235: Kanji fear → engage question
    235: ('Engage', 'e. tanya jawab', 'engagement question', 'High'),
    # Post 237: Learn from anime (Doraemon, Shinchan)
    237: ('Useful', 'u. belajar via anime', 'learn from anime', 'High'),
    # Post 239: Confidence buffering → meme
    239: ('Fun', 'f. meme belajar', 'confidence meme', 'High'),
    # Post 240: Motivasi loading → meme
    240: ('Fun', 'f. meme belajar', 'motivation meme', 'High'),
    # Post 241: Construction Japanese
    241: ('Useful', 'u. kosakata', 'construction vocab', 'Medium'),
    # Post 242: Anime recommendations for basic JP
    242: ('Useful', 'u. belajar via anime', 'anime recommendation', 'High'),
    # Post 243: Terima kasih untuk hari ini → emotional
    243: ('Engage', 'e. emotional', 'daily gratitude', 'Medium'),
    # Post 244: Indonesian culture on JP TV
    244: ('Fun', 'f. budaya jp', 'indonesia on japan tv', 'High'),
    # Post 246: Evangelion cover with pots
    246: ('Fun', 'f. anime', 'anime cover parody', 'High'),
    # Post 247: Interaction highlight → fun
    247: ('Fun', 'f. trend', 'celebrity interaction', 'Medium'),
    # Post 248: Idiom 鼻が高い
    248: ('Useful', 'u. idiom jp', 'japanese idiom', 'High'),
    # Post 252: Hard to learn JP → meme
    252: ('Fun', 'f. meme belajar', 'learning difficulty meme', 'High'),
    # Post 300: Risky Aulia speech → news
    300: ('News jp', 'n. indonesia-jepang', 'indonesian in japan', 'High'),
    # Post 301: Normal vs min learning → meme
    301: ('Fun', 'f. meme belajar', 'learning meme', 'High'),
    # Post 302: Learning JP is scary → product intro
    302: ('Product', 'p. review app', 'app recommendation', 'High'),
    # Post 303: Japanese students farewell Indonesian students
    303: ('News jp', 'n. indonesia-jepang', 'indonesia-japan bond', 'High'),
    # Post 306: Shiba inu in Japan school
    306: ('Fun', 'f. trivia jp', 'japan school life', 'High'),
    # Post 308: Vibes kelulusan → engage
    308: ('Engage', 'e. jlpt community', 'jlpt vibes', 'High'),
    # Post 309: Waiting for JLPT results → engage
    309: ('Engage', 'e. jlpt community', 'jlpt anticipation', 'High'),
    # Post 311: User Mazii scored 172/180
    311: ('Engage', 'e. ugc', 'user showcase', 'High'),
    # Post 312: JLPT result reactions
    312: ('Engage', 'e. jlpt community', 'jlpt result reactions', 'High'),
    # Post 313: JLPT N0 joke
    313: ('Fun', 'f. meme belajar', 'jlpt joke', 'High'),
    # Post 315: "Tertawa dan menangis" → emotional/anime
    315: ('Fun', 'f. anime', 'anime emotional', 'Medium'),
    # Post 316: Emotional reflection on hardships
    316: ('Engage', 'e. emotional', 'emotional content', 'High'),
    # Post 317: Approaching Ramadan → engage
    317: ('Engage', 'e. ramadan', 'ramadan anticipation', 'High'),
    # Post 318: Mazii translation features
    318: ('Product', 'p. fitur', 'translation feature', 'High'),
    # Post 319: Share Ramadan intention game
    319: ('Camp', 'c. ramadan kamu baik', 'minigame ramadan', 'High'),
    # Post 321: Ramadan coming soon → engage
    321: ('Engage', 'e. ramadan', 'ramadan anticipation', 'High'),
    # Post 323: Ya Allah izinkan Ramadan → engage
    323: ('Engage', 'e. ramadan', 'ramadan doa', 'High'),
    # Post 327: Kanji learning daily → useful
    327: ('Useful', 'u. kanji', 'daily kanji', 'High'),
    # Post 329: Baby monkey Ichikawa → ramadan
    329: ('Camp', 'c. ramadan kamu baik', 'ramadan sharing story', 'Medium'),
    # Post 331: Oldest mosque in Japan
    331: ('Fun', 'f. budaya jp', 'islam in japan', 'High'),
    # Post 332: Ramadan Arabic-Japanese quote
    332: ('Engage', 'e. ramadan', 'ramadan wisdom', 'High'),
    # Post 334: Cute hobby Japan
    334: ('Fun', 'f. trivia jp', 'japan hobby', 'Medium'),
    # Post 335: JLPT registration schedule
    335: ('News jp', 'n. info jlpt', 'jlpt registration info', 'High'),
    # Post 339: Ramadan mode on → ramadan meme
    339: ('Fun', 'f. ramadan', 'ramadan motivation', 'High'),
    # Post 340: Wrestling with crocodile JP video
    340: ('Fun', 'f. hiburan jp', 'viral japan video', 'High'),
    # Post 342: Arigathanks meme
    342: ('Fun', 'f. meme belajar', 'nihongo mix meme', 'High'),
    # Post 344: "Sudah tahu artinya?" → useful
    344: ('Useful', 'u. kosakata', 'vocabulary', 'Medium'),
    # Post 345: Kanji search feature
    345: ('Product', 'p. fitur', 'kanji search', 'High'),
    # Post 346: Ramadan anime marathon meme
    346: ('Fun', 'f. ramadan', 'ramadan meme', 'High'),
    # Post 349: tsuku/tsukeru verb → useful
    349: ('Useful', 'u. kosakata', 'verb usage', 'High'),
    # Post 351: Kimi Onoda apology for 5 min late
    351: ('News jp', 'n. budaya jp', 'japan discipline culture', 'High'),
    # Post 352: JLPT level overview
    352: ('Useful', 'u. jlpt', 'jlpt overview', 'High'),
    # Post 353: Don't translate word by word
    353: ('Useful', 'u. tata bahasa', 'translation tips', 'High'),
    # Post 355: Similar looking characters
    355: ('Fun', 'f. meme belajar', 'similar characters meme', 'High'),
    # Post 356: Upgrade promo with gifts
    356: ('Sale', 's. utama', 'upgrade promo with gift', 'High'),
    # Post 357: Kanji before sahur meme
    357: ('Fun', 'f. ramadan', 'ramadan meme', 'High'),
    # Post 358: Japanese idiom あごが落ちる
    358: ('Useful', 'u. idiom jp', 'japanese idiom', 'High'),
    # Post 361: "Mana ada yang sekeren dia" → engage/meme
    361: ('Fun', 'f. trend', 'fan appreciation', 'Medium'),
    # Post 363: Long JP sentence + Mazii → product
    363: ('Product', 'p. fitur', 'translation feature', 'High'),
    # Post 364: Heart in Indonesia, body in Japan
    364: ('Fun', 'f. kisah di jp', 'homesick in japan', 'High'),
    # Post 366: JLPT July 2026 registration open
    366: ('News jp', 'n. info jlpt', 'jlpt registration', 'High'),
    # Post 367: Kuchisabishii word → useful + product
    367: ('Useful', 'u. kosakata', 'unique vocab', 'High'),
    # Post 368: Depression kanji fact
    368: ('Fun', 'f. trivia jp', 'kanji trivia', 'High'),
    # Post 369: Lebaran greeting for diaspora
    369: ('Engage', 'e. seasonal', 'lebaran greeting', 'High'),
    # Post 370: Listening quiz
    370: ('Engage', 'e. quiz', 'listening quiz', 'High'),
    # Post 371: JLPT N5 verbs + Notebook feature
    371: ('Product', 'p. fitur', 'notebook feature', 'High'),
    # Post 373: Melodinya familiar → engage
    373: ('Engage', 'e. quiz', 'music quiz', 'High'),
    # Post 374: Dokkai vs chokai meme
    374: ('Fun', 'f. meme belajar', 'reading vs listening meme', 'High'),
    # Post 375: Mazii new feature update
    375: ('Product', 'p. cập nhật', 'feature update', 'High'),
    # Post 376: Interview practice JP
    376: ('Useful', 'u. percakapan', 'interview practice', 'High'),
    # Post 377: Number 7 kanji readings + Mazii AI
    377: ('Product', 'p. fitur', 'ai search feature', 'High'),
}

for idx, (pillar, topic, angle, conf) in corrections.items():
    if idx < len(df):
        df.at[idx, 'Pillar'] = pillar
        df.at[idx, 'Topic'] = topic
        df.at[idx, 'Angle'] = angle
        df.at[idx, 'Confidence'] = conf

# ── Build output columns ──────────────────────────────────────────────────
df['Channel'] = 'Mazii ID'
df['Platform'] = 'Instagram'
df['Country'] = 'ID'

# Derive Month, Week from Creation Date
df['Month'] = df['Creation Date'].dt.to_period('M').astype(str)
week_series = df['Creation Date'].dt.isocalendar().week.astype('object')
week_series[df['Creation Date'].isna()] = ''
df['Week'] = week_series
# Handle NaT
df.loc[df['Creation Date'].isna(), 'Month'] = ''

# Rename Hour if needed (already exists)
# Ensure Link to Post column exists
if 'Link to Post' not in df.columns:
    df['Link to Post'] = ''

# ── Assemble final output columns ─────────────────────────────────────────
output_cols = [
    'Channel', 'Platform', 'Country', 'Content', 'Creation Date', 'Month', 'Week', 'Hour',
    'Post Type', 'Link to Post', 'Pillar', 'Topic', 'Angle', 'Confidence',
    'Total View', 'Total Reach', 'Engagement Rate', 'Total Interaction',
    'Total Like', 'Total Share', 'Total Save', 'Total Comment'
]

out = df[output_cols].copy()

# ── Save CSV ───────────────────────────────────────────────────────────────
out.to_csv(OUTPUT, index=False, encoding='utf-8-sig')
print(f"\nSaved {len(out)} posts to {OUTPUT}")

# ── Summary ────────────────────────────────────────────────────────────────
print(f"\n{'='*60}")
print(f"AUDIT SUMMARY — Mazii ID Instagram (380 posts)")
print(f"{'='*60}")

print(f"\nTotal posts: {len(out)}")
print(f"Date range: {out['Creation Date'].min()} — {out['Creation Date'].max()}")

print(f"\n--- PILLAR DISTRIBUTION ---")
pillar_counts = out['Pillar'].value_counts()
for p, cnt in pillar_counts.items():
    pct = cnt / len(out) * 100
    print(f"  {p:12s}: {cnt:4d} ({pct:5.1f}%)")

print(f"\n--- TOPIC DISTRIBUTION (top 20) ---")
topic_counts = out['Topic'].value_counts().head(20)
for t, cnt in topic_counts.items():
    pct = cnt / len(out) * 100
    print(f"  {t:30s}: {cnt:4d} ({pct:5.1f}%)")

print(f"\n--- CONFIDENCE DISTRIBUTION ---")
conf_counts = out['Confidence'].value_counts()
for c_val, cnt in conf_counts.items():
    pct = cnt / len(out) * 100
    print(f"  {c_val:8s}: {cnt:4d} ({pct:5.1f}%)")

print(f"\n--- NEW CATEGORIES (adapted for ID market) ---")
# ID-specific categories not in VN audit
new_topics = [
    "u. belajar via anime - Learn Japanese through anime scenes",
    "u. belajar via lagu - Learn Japanese through songs",
    "u. percakapan - Practical conversation & interview practice",
    "u. idiom jp - Japanese idioms & expressions",
    "u. keigo - Politeness/formality levels",
    "u. motivasi - Learning motivation content",
    "u. listening - Listening practice",
    "u. huruf - Hiragana/Katakana basics",
    "f. meme belajar - Relatable learning memes (biggest Fun topic)",
    "f. kisah di jp - Indonesian life/stories in Japan",
    "f. hiburan jp - Japanese entertainment/TV shows",
    "f. trivia jp - Unique Japan facts & trivia",
    "f. budaya jp - Japanese culture deep dives",
    "f. musik jp - Japanese music content",
    "f. meme kehidupan - General life memes",
    "f. ramadan - Ramadan-themed fun content",
    "f. seasonal - Seasonal content (Valentine, Christmas)",
    "c. ramadan kamu baik - Ramadan campaign 'Kamu Baik Kita Baik'",
    "c. tiktok challenge - TikTok 'Lebih Baik Setiap Hari' challenge",
    "c. balap itik - Duck race gamification campaign",
    "c. ramadan giveaway - Ramadan giveaway campaign",
    "c. check-in - Daily check-in campaign",
    "c. anniversary - Mazii birthday campaign",
    "e. jlpt community - JLPT results & community engagement",
    "e. quiz - Interactive quizzes",
    "e. ugc - User-generated content / flex",
    "e. tanya jawab - Engagement questions",
    "e. aspirasi - Career dreams & aspirations",
    "e. emotional - Emotional / inspirational content",
    "e. ramadan - Ramadan community engagement",
    "e. seasonal - Seasonal greetings",
    "n. politik jp - Japan political news",
    "n. indonesia-jepang - Indonesia-Japan relations",
    "n. bencana jp - Japan disaster news",
    "n. budaya jp - Japan culture & discipline news",
    "n. info jlpt - JLPT registration/fee info",
    "n. berita jp - General Japan news",
    "p. peluncuran - Product launch (Mazii AI)",
    "p. fitur - Feature highlights",
    "p. review app - App recommendation/review",
    "p. cta download - Download CTA",
    "p. maskot - Mascot content",
    "p. cập nhật - App updates",
    "p. motivasi belajar - Product as motivation tool",
    "s. utama - Main sale/promo posts",
    "s. event sale - Event-specific sales (Halloween, BF, BTS)",
    "s. jlpt sale - JLPT-period sales",
    "s. kol promo - KOL/influencer promo codes",
    "s. ramadan sale - Ramadan discount promos",
]
for nt in new_topics:
    print(f"  * {nt}")

print(f"\n--- POST TYPE DISTRIBUTION ---")
pt_counts = out['Post Type'].value_counts()
for pt_val, cnt in pt_counts.items():
    pct = cnt / len(out) * 100
    print(f"  {str(pt_val):18s}: {cnt:4d} ({pct:5.1f}%)")

# Low confidence posts
low_conf = out[out['Confidence'] == 'Low']
print(f"\n--- LOW CONFIDENCE POSTS ({len(low_conf)} posts, need review) ---")
for idx, row in low_conf.iterrows():
    content_preview = str(row['Content'])[:60] if pd.notna(row['Content']) else 'NULL'
    print(f"  [{idx}] {row['Pillar']}/{row['Topic']} — {content_preview}")

print(f"\nDone!")
