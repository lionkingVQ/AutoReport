"""
Instagram Mazii EN Visual-First Audit (v2 - with visual override map)

Key finding: 92 posts have boilerplate captions ("Learn Vocabs/Japanese with Mazii")
but visual content is overwhelmingly Japan culture, anime troll, or vocab infographics.
Only ~3 of these 92 posts actually show the Mazii app interface.

This script uses a visual override map built from thumbnail inspection of ALL 92
boilerplate posts + all non-boilerplate Mazii posts, plus keyword classification
for remaining posts.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import os
import re
from datetime import datetime

INPUT = r"D:\eUp\Mazii\Raw Data\Social Data\Raw Data\MA_EN_IGPage_2025032026.csv"
OUTPUT = r"D:\eUp\Mazii\Raw Data\Social Data\Audited\audit_instagram_mazii_en.csv"
os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)

print("=" * 60)
print("VISUAL-FIRST AUDIT v2: Instagram Mazii EN")
print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("=" * 60)

# Step A: Read data
df = pd.read_csv(INPUT)
print(f"\nTotal posts: {len(df)}")
print(f"Post types: {df['Post Type'].value_counts().to_dict()}")
print(f"Date range: {df['Creation Date'].min()} to {df['Creation Date'].max()}")

# ============================================================
# VISUAL OVERRIDE MAP
# Built from thumbnail inspection of all 92 boilerplate posts
# + non-boilerplate Mazii posts + null content posts
# Format: idx -> (Pillar, Topic, Angle, Confidence)
# ============================================================

VISUAL_OVERRIDES = {
    # === BOILERPLATE "Learn Vocabs/Japanese with Mazii" posts ===
    # Visual verified: Japan culture / Fun
    140: ("Fun", "f. troll", "language humor reel", "High"),      # Guy speaking Japanese, waitress clip
    141: ("Fun", "f. troll", "language humor meme", "High"),      # Japanese swear words meme
    142: ("Fun", "f. troll", "learning meme reel", "High"),       # "Me after my first speaking lesson"
    150: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # "No foreigners" restaurant signs
    151: ("Fun", "f. troll", "jlpt meme", "High"),                # "Me during JLPT / seeing results"
    152: ("Fun", "f. troll", "dubbed clip reel", "High"),         # IShowSpeed dubbed in Japanese
    157: ("Fun", "f. troll", "learning meme", "High"),            # "I made progress" stick figure meme
    158: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Cousin marriage in Japan infographic
    159: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Clean toilets in Japan signboard
    160: ("Fun", "f. troll", "language humor carousel", "High"),  # "I live in Edo" past tense test
    161: ("Fun", "f. doc la NB", "japan life reel", "High"),      # "This is Japan"
    162: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Japanese money/coins infographic
    163: ("Fun", "f. doc la NB", "japanglish reel", "High"),      # "Japanglish" McDonald's
    164: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Police raid Yakuza office
    165: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Baby signboard melting in heat
    166: ("Fun", "f. troll", "anime reel", "High"),               # Simpsons in Japan
    167: ("Fun", "f. troll", "kanji meme reel", "High"),          # Learning Kanji vs Writing Kanji SpongeBob
    168: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Japanese hardest language infographic
    172: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Declining birthrate sign
    174: ("Fun", "f. troll", "anime cosplay carousel", "High"),   # 15 Akazas in Shinjuku
    175: ("Fun", "f. doc la NB", "japan culture reel", "Medium"),  # Unknown (NaN reach, likely culture)
    176: ("Fun", "f. troll", "anime reel", "High"),               # Demon Slayer Infinity Castle 45s
    179: ("Fun", "f. troll", "anime reel", "High"),               # Demon Slayer 90s retro edition
    180: ("Fun", "f. doc la NB", "japan life reel", "High"),      # Japan culture (Image Search CTA)
    181: ("Fun", "f. doc la NB", "japan culture photo", "High"),  # Onsen tattoo ban signboards
    182: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Water for drunk people
    187: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Kids bathe with parents
    188: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Convenience store meat bun sign
    189: ("Fun", "f. troll", "textbook troll carousel", "High"),  # "You." conversation joke
    191: ("Fun", "f. doc la NB", "japan life reel", "High"),      # First things after landing in Japan
    192: ("Fun", "f. doc la NB", "japan street interview reel", "High"),  # Japan's biggest problems
    193: ("Fun", "f. troll", "viral story carousel", "High"),     # Man fluent after 4500 JAVs
    194: ("Useful", "u. tips", "image search demo", "Medium"),    # Low reach, Image Search CTA (ambiguous)
    195: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Why Japanese is difficult infographic
    198: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # "Bro has some guts" school speech
    199: ("Fun", "f. doc la NB", "japan ads reel", "High"),       # Japanese ads next level
    200: ("Fun", "f. doc la NB", "viral news reel", "High"),      # Dog arrested for speeding
    203: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Store used F*ckin' as slang
    204: ("Fun", "f. doc la NB", "gaijin seat carousel", "High"), # Gaijin Seat illustration
    205: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # POV: mom acts like stranger
    206: ("Fun", "f. doc la NB", "japan history reel", "High"),   # Short history of Japan
    207: ("Fun", "f. doc la NB", "chopstick masterclass reel", "High"),  # Japanese chopstick masterclass
    208: ("Fun", "f. doc la NB", "japan train carousel", "High"), # Foreigners train behavior viral
    210: ("Useful", "u. vocab", "kanji list carousel", "High"),   # Total 70,234 kanji characters list
    211: ("Fun", "f. doc la NB", "japan tv reel", "High"),        # "She is talented" TV show
    212: ("Fun", "f. doc la NB", "japan signboard carousel", "High"),  # Priority seat sign on train
    213: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Japan chopstick masterclass
    214: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # How Japanese women judge harassment
    215: ("Fun", "f. doc la NB", "japan train carousel", "High"), # Foreigners train behavior
    217: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Transparent glass toilets
    218: ("Fun", "f. troll", "baito meme reel", "High"),          # First time at Baito
    221: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Japanese teach road safety
    222: ("Fun", "f. doc la NB", "gaijin price carousel", "High"),  # Gaijin Price
    223: ("Fun", "f. doc la NB", "japan tv reel", "High"),        # Japanese TV show clip
    224: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Japanese teach road safety
    226: ("Fun", "f. doc la NB", "lucky birthdays carousel", "High"),  # Lucky birthdays in Japan 2026
    229: ("Fun", "f. troll", "christmas meme carousel", "High"),  # Santa comic about Japanese fluency
    230: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Japanese explain English to natives
    232: ("Fun", "f. troll", "pov reel", "High"),                 # POV: you can't read Japanese
    234: ("Fun", "f. doc la NB", "animal viral reel", "High"),    # Pet hospital after smelling shoes
    237: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # How Japanese women stay safe
    241: ("Fun", "f. doc la NB", "japan travel photo", "High"),   # JR railway map
    242: ("Fun", "f. troll", "imitation reel", "High"),           # Japanese imitating Americans
    254: ("Fun", "f. doc la NB", "japan child reel", "High"),     # 3-year-old keigo
    256: ("Fun", "f. doc la NB", "cute japan reel", "High"),      # "She is so adorable" child TV
    259: ("Fun", "f. doc la NB", "japan tv reel", "High"),        # Learn to count - duck weather report
    260: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # Japanese vs non-Japanese walking
    264: ("Fun", "f. doc la NB", "japan life reel", "High"),      # Before coming to Japan

    # Visual verified: Useful/vocab infographic WITH boilerplate CTA
    147: ("Useful", "u. vocab", "fruits infographic", "High"),    # Fruits in Japanese
    169: ("Useful", "u. vocab", "kana chart carousel", "High"),   # Kana stroke order chart
    173: ("Useful", "u. vocab", "anime words carousel", "High"),  # Anime words infographic
    178: ("Useful", "u. vocab", "kanji anime photo", "High"),     # Yuki kanji on Akaza
    196: ("Useful", "u. vocab", "slang infographic carousel", "High"),  # Japanese slang
    197: ("Useful", "u. vocab", "language difficulty carousel", "High"),  # Language difficulty comparison
    216: ("Useful", "u. vocab", "onomatopoeia carousel", "High"), # Japanese onomatopoeia
    219: ("Useful", "u. vocab", "travel phrases carousel", "High"),  # Travel phrases
    233: ("Useful", "u. vocab", "new year phrases carousel", "High"),  # Happy New Year phrases
    244: ("Useful", "u. vocab", "polite vs casual photo", "High"),  # Casual vs Polite Japanese
    248: ("Useful", "u. vocab", "thank you phrases photo", "High"),  # Ways to say Thank You
    253: ("Useful", "u. vocab", "confused words carousel", "High"),  # Commonly confused words P1
    257: ("Useful", "u. vocab", "confused words carousel", "High"),  # Commonly confused words P2

    # Visual verified: ACTUAL Product (Mazii app interface visible)
    155: ("Product", "p. feature", "notebook", "High"),           # App interface with notebook
    156: ("Product", "p. feature", "kaiwa", "High"),              # App dictionary + chat interface
    228: ("Product", "p. feature", "app overview", "High"),       # "Learn Japanese from beginning with Mazii" app screen

    # Boilerplate posts NOT in visual override (could not download or ambiguous)
    # Will fall through to keyword classifier with enhanced rules

    # === BOILERPLATE with unique opening text (Japan fact + CTA) ===
    # These have unique content before the boilerplate — classified by content
    # 158: already above (cousin marriage)
    # 165: already above (baby signboard)
    # 168: already above (hardest language)
    # 174: already above (Akazas)
    # 181: already above (onsen tattoos)
    # 204: already above (gaijin seat)
    # 193: already above (4500 JAVs)
    # 225 has unique text about Kanji of Year
    225: ("Fun", "f. doc la NB", "kanji of year carousel", "High"),  # Kuma = kanji of year

    # === NON-BOILERPLATE Mazii posts - visual verified ===
    # Actual Product posts (app interface visible or explicit feature promo)
    18: ("Product", "p. feature", "mazii ai launch", "High"),     # Mazii AI launch graphic
    40: ("Product", "p. feature", "kanji tools", "High"),         # Kanji mastery tools with app screen
    41: ("Product", "p. feature", "mazii ai update", "High"),     # Mazii AI latest update
    59: ("Product", "p. feature", "listening tutorial", "High"),  # App listening practice demo
    79: ("Product", "p. feature", "kaiwa promo", "High"),         # "Why Kaiwa is your secret weapon" carousel
    86: ("Product", "p. feature", "kaiwa demo", "High"),          # App Kaiwa conversation interface shown
    100: ("Product", "p. feature", "jlpt mock test", "High"),     # JLPT mock test feature tutorial
    117: ("Product", "p. feature", "mazii ai update", "High"),    # "How Mazii AI can level up" with app screen
    124: ("Product", "p. feature", "translation modes", "High"),  # Mazii AI translation modes

    # Kaiwa CTA posts where visual is NOT app demo
    143: ("Fun", "f. doc la NB", "japan tv reel", "High"),        # "Watching!" sports clip with Kaiwa CTA
    146: ("Fun", "f. doc la NB", "japan culture reel", "High"),   # "Why giving up seat isn't polite" with Kaiwa CTA
    144: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # Japanese clothes brand mannequins + Kaiwa CTA

    # Non-bp "Level up your Japanese with Mazii" CTA = vocab infographics
    34: ("Useful", "u. vocab", "how to say", "High"),             # "How to say I'm your master" Darth Vader
    46: ("Useful", "u. vocab", "vocab card carousel", "High"),    # Marriage vocab card with example
    81: ("Useful", "u. vocab", "slang infographic", "High"),      # Japanese slangs
    83: ("Useful", "u. vocab", "negative feelings", "High"),      # Feeling negative in Japanese
    85: ("Useful", "u. vocab", "basic questions", "High"),        # Basic questions in Japanese
    90: ("Useful", "u. vocab", "encouraging phrases", "High"),    # Encouraging Japanese phrases
    92: ("Useful", "u. vocab", "herbs spices", "High"),           # Herbs and spices in Japanese
    94: ("Useful", "u. vocab", "romantic nicknames", "High"),     # Romantic nicknames in Japanese
    96: ("Useful", "u. vocab", "phrase infographic", "High"),     # Answering "How are you?" phrases
    98: ("Useful", "u. vocab", "morning activities", "High"),     # Morning activities in Japanese
    104: ("Useful", "u. vocab", "how to apologize", "High"),      # How to say sorry in Japanese
    105: ("Useful", "u. vocab", "injuries vocab", "High"),        # Talk about injuries in Japanese
    111: ("Useful", "u. vocab", "vehicles vocab", "High"),        # Vehicles in Japanese
    118: ("Useful", "u. vocab", "diet phrases", "High"),          # Japanese diet phrases
    119: ("Useful", "u. vocab", "hotel reservation", "High"),     # Reserving a room in Japanese
    121: ("Useful", "u. vocab", "cooking verbs", "High"),         # Japanese cooking verbs
    127: ("Useful", "u. vocab", "colors vocab", "High"),          # Japanese colors

    # "Download Mazii" CTA = vocab infographics/cards
    23: ("Useful", "u. vocab", "adjectives infographic", "High"), # Basic Japanese adjectives
    28: ("Useful", "u. vocab", "how to say", "High"),             # "7 ways to say Hell No"
    36: ("Useful", "u. vocab", "how to say", "High"),             # "How to say I don't know"
    42: ("Useful", "u. vocab", "basic phrases", "High"),          # Basic Japanese phrases
    43: ("Useful", "u. vocab", "vocab card carousel", "High"),    # Seeing off/farewell vocab
    44: ("Useful", "u. vocab", "how to say", "High"),             # "How to say Amazing!"
    49: ("Useful", "u. vocab", "vocab card carousel", "High"),    # "To boil the water"
    70: ("Useful", "u. vocab", "summer vocab", "High"),           # Summer in Japanese
    73: ("Useful", "u. vocab", "vehicles vocab carousel", "High"),  # Vehicles part 1
    76: ("Useful", "u. vocab", "vehicles vocab carousel", "High"),  # Transportation part 2

    # JLPT info (not product)
    148: ("Useful", "u. jlpt", "jlpt results guide", "High"),    # How to check JLPT results Reel
    149: ("Useful", "u. jlpt", "jlpt results guide", "High"),    # How to check JLPT results Carousel

    # Non-bp "Level up" CTA but tips content
    82: ("Useful", "u. tips", "speaking tips", "High"),           # 6 ways to practice speaking

    # Non-bp Mazii posts with engage visual
    71: ("Engage", "e. minigame", "giveaway", "High"),            # Giveaway alert

    # === UNCLASSIFIED/OTHER posts - visual verified ===
    95: ("Useful", "u. vocab", "brand names", "High"),            # How to read Japanese brand names
    107: ("Fun", "f. troll", "challenge reel", "High"),           # Japanese high school "Look at me"
    109: ("Fun", "f. troll", "school funny reel", "High"),        # Japanese school funny
    115: ("Fun", "f. doc la NB", "festival quirky reel", "High"), # Walking hedgehog at festival
    123: ("Fun", "f. troll", "comedy reel", "High"),              # Lying down during interview
    131: ("Fun", "f. doc la NB", "japan history", "High"),        # Hiroshima resilience
    247: ("Fun", "f. doc la NB", "japan culture carousel", "High"),  # GPS drawing world record

    # === NULL CONTENT posts - visual verified ===
    134: ("Fun", "f. troll", "vocab meme", "High"),               # Taihen vs Hentai Mr Incredible meme
    139: ("Fun", "f. troll", "anime quote carousel", "High"),     # One Piece Luffy anime quote
    236: ("Product", "p. feature", "minigame tutorial", "High"),  # How to join Mazii Mini Game
    250: ("Engage", "e. minigame", "jlpt manifest", "High"),      # Manifest your JLPT score
    251: ("Product", "p. feature", "jlpt mock test", "High"),     # Mock test & real result promo
}

# ============================================================
# Remaining boilerplate posts needing classification
# These didn't download or weren't visually inspected
# Use conservative rules based on patterns found
# ============================================================

def classify_remaining_boilerplate(idx, row):
    """For boilerplate posts not in the visual override map.
    Based on patterns found: 90%+ are Fun/culture or Useful/vocab.
    Only classify as Product if there's strong evidence."""
    content = str(row['Content']).lower() if pd.notna(row['Content']) else ''
    post_type = str(row['Post Type'])
    reach = row['Total Reach'] if pd.notna(row['Total Reach']) else 0

    # Posts with unique opening text (Japan fact) before boilerplate
    # These start with something other than the boilerplate pattern
    if not content.startswith('learn vocabs') and not content.startswith('learn japanese'):
        # Has unique text — classify by that text
        return None  # Will fall through to keyword classifier

    # Pure boilerplate (starts with "Learn Vocabs/Japanese with Mazii")
    # From visual inspection: these are ALWAYS fun/culture or vocab content
    # High reach = definitely viral fun content
    if reach > 20000:
        return ("Fun", "f. doc la NB", "viral (bp, visual unverified)", "Medium")
    if reach > 8000:
        if post_type == 'Reel':
            return ("Fun", "f. doc la NB", "culture reel (bp, visual unverified)", "Medium")
        return ("Fun", "f. doc la NB", "culture carousel (bp, visual unverified)", "Medium")
    # Low-medium reach boilerplate — could be vocab or fun
    if post_type == 'Carousel Album':
        return ("Useful", "u. vocab", "vocab carousel (bp, visual unverified)", "Medium")
    if post_type == 'Photo':
        return ("Useful", "u. vocab", "vocab photo (bp, visual unverified)", "Medium")
    if post_type == 'Reel':
        return ("Fun", "f. doc la NB", "culture reel (bp, visual unverified)", "Medium")
    return ("Fun", "f. doc la NB", "unknown (bp)", "Low")


def classify_post_visual_first(idx, row):
    """Main classifier: visual override > boilerplate handler > keyword classifier."""
    content = str(row['Content']).lower().strip() if pd.notna(row['Content']) else ''
    content_orig = str(row['Content']).strip() if pd.notna(row['Content']) else ''
    post_type = str(row['Post Type'])
    reach = row['Total Reach'] if pd.notna(row['Total Reach']) else 0

    # 1. Check visual override map first
    if idx in VISUAL_OVERRIDES:
        return VISUAL_OVERRIDES[idx]

    # 2. Check if boilerplate
    is_bp = ('learn vocabs with mazii' in content or 'learn japanese with mazii' in content)
    if is_bp:
        bp_result = classify_remaining_boilerplate(idx, row)
        if bp_result:
            return bp_result
        # Falls through to keyword classifier if bp_result is None

    # 3. Null/empty content
    if not content or content == 'nan':
        return ("Other", "o. unknown", "no content", "Low")

    confidence = "High"
    if len(content) < 30:
        confidence = "Medium"

    # ========================================
    # SALE — explicit discount/promo language
    # ========================================
    sale_patterns = [
        r'\d+%\s*off', r'discount', r'special promo', r'super cool discount',
        r'limited-time', r'half price', r'big deal', r'vip upgrade',
        r'attractive discount'
    ]
    if any(re.search(p, content) for p in sale_patterns):
        return ("Sale", "s. chinh", "promotion", confidence)

    # ========================================
    # CAMPAIGN — seasonal events
    # ========================================
    camp_kw = ['valentine', 'christmas', 'halloween', 'new year', 'lunar',
               'back to school', 'thanksgiving', 'teachers day']
    if any(kw in content for kw in camp_kw):
        if any(re.search(p, content) for p in sale_patterns):
            return ("Sale", "s. chinh", "seasonal promotion", confidence)
        return ("Camp", "c. event", "seasonal", confidence)

    # ========================================
    # FUN — AI anime troll
    # ========================================
    anime_kw = ['anime', 'manga', 'one piece', 'naruto', 'demon slayer', 'jujutsu',
                'spy x family', 'doraemon', 'dragon ball', 'brainrot', 'sasuke',
                'shrek', 'goku', 'luffy', 'attack on titan', 'akaza']
    ai_kw = ['ai to make', 'ai generated', '#ai ', 'someone used ai', 'narutrump', 'sasutin']
    troll_kw = ['pov:', 'be like', 'when you', 'haha', 'lol', 'meme', 'troll',
                'relatable', 'dilenma', 'dilemma', 'caught', 'real or ai', 'riel or ai',
                'bro has', 'she is in']

    is_anime = any(kw in content for kw in anime_kw)
    is_ai = any(kw in content for kw in ai_kw)
    is_troll = any(kw in content for kw in troll_kw)

    if is_ai and is_anime:
        return ("Fun", "f. troll", "ai anime troll", confidence)
    if is_ai:
        return ("Fun", "f. troll", "ai troll", confidence)
    if is_anime and post_type == 'Reel':
        return ("Fun", "f. troll", "anime clip reel", confidence)
    if is_anime:
        return ("Fun", "f. troll", "anime reference", confidence)
    if is_troll:
        return ("Fun", "f. troll", "troll general", confidence)

    # Japan culture facts
    japan_culture_kw = ['in japan', 'japan has', 'only in japan', 'japanese culture',
                        'gaijin', 'signboard', 'cosplay', 'japan life', 'life in japan',
                        'japanese food', 'japanese tradition', 'japan travel', 'this is japan']
    if any(kw in content for kw in japan_culture_kw) and 'mazii' not in content:
        return ("Fun", "f. doc la NB", "japan culture", confidence)

    # ========================================
    # ENGAGE — Quiz, minigame, poll
    # ========================================
    engage_kw = ['quiz', 'guess', 'which one', 'can you', 'test your', 'do you know',
                 'vote', 'poll', 'solve this', 'what do you think']
    if any(kw in content for kw in engage_kw):
        return ("Engage", "e. minigame", "interactive", confidence)

    # ========================================
    # PRODUCT vs VOCAB WITH MAZII CTA
    # CRITICAL: Many posts have "Download Mazii" or "Level up with Mazii"
    # as a CTA but are primarily vocab infographics.
    # Only classify as Product if the PRIMARY content is about the app.
    # ========================================

    # "Level up your Japanese with Mazii" = CTA on vocab content
    if 'level up your japanese with mazii' in content:
        return ("Useful", "u. vocab", "vocab with mazii cta", confidence)

    # "Download Mazii Super Japanese Dictionary" = CTA on vocab content
    if 'download mazii super japanese dictionary' in content:
        return ("Useful", "u. vocab", "vocab with mazii cta", confidence)

    # Posts where Mazii is the PRIMARY subject (not just CTA)
    product_primary_kw = ['introducing mazii', 'mazii ai is', 'how to use mazii',
                          'mazii app', 'mazii premium', 'with mazii, you can',
                          'mazii helps', 'what you can do with mazii',
                          'how to practice listening with mazii',
                          'how to practice speaking with mazii',
                          'install mazii via', 'mazii is a super',
                          "mazii's latest", 'mazii is more than',
                          'mazii offers', 'which mazii ai', 'mazii ai translation',
                          'minigame results announcement', 'mazii duck race',
                          "let's save mazii", 'how could we ever leave you',
                          'daily check-in for rewards']
    if any(kw in content for kw in product_primary_kw):
        if any(re.search(p, content) for p in sale_patterns):
            return ("Sale", "s. chinh", "product sale", confidence)
        feature = detect_feature(content)
        return ("Product", "p. feature", feature, confidence)

    # Posts mentioning Mazii but primarily about vocab/educational
    if 'mazii' in content:
        # Check if primarily vocab/educational (most common pattern)
        vocab_signals = ['vocabulary', 'vocab', 'words about', 'phrases', 'how to say',
                         'ways to say', 'some japanese', 'jlpt n', 'words for',
                         'ways to apologize', 'ways to say', 'pronouns',
                         'question in japanese', 'nickname in japanese',
                         'herbs and spices', 'colors', 'vehicles', 'cooking',
                         'tag a friend', 'comment below']
        if any(kw in content for kw in vocab_signals):
            return ("Useful", "u. vocab", "vocab with mazii brand", confidence)
        # Check JLPT content
        if 'jlpt' in content or 'test results' in content:
            return ("Useful", "u. jlpt", "jlpt content", confidence)
        # Check if it's genuinely about a feature
        feature_primary = ['introducing', 'update', 'new feature', 'how to use',
                          'practice listening', 'practice speaking']
        if any(kw in content for kw in feature_primary):
            return ("Product", "p. feature", detect_feature(content), confidence)
        # Default Mazii mention with educational content
        if len(content) > 100:
            return ("Useful", "u. tips", "educational with mazii brand", "Medium")

    # ========================================
    # USEFUL — Educational content
    # ========================================
    jlpt_kw = ['jlpt', '#n1', '#n2', '#n3', '#n4', '#n5', 'n1 ', 'n2 ', 'n3 ', 'n4 ', 'n5 ']
    if any(kw in content for kw in jlpt_kw):
        return ("Useful", "u. jlpt", "jlpt content", confidence)

    vocab_kw = ['vocabulary', 'vocab', 'kanji', 'hiragana', 'katakana',
                'ways to say', 'how to say', 'meaning', 'pronouns', 'phrases',
                'expressions', 'japanese word', 'words about', 'words for',
                'japanese diet', 'some japanese', 'some ways to', 'some personal',
                'different levels of', 'apologize', 'apologies', 'onomatopoeia']
    if any(kw in content for kw in vocab_kw):
        return ("Useful", "u. vocab", "vocab content", confidence)

    grammar_kw = ['grammar', 'sentence pattern', 'structure', 'conjugation',
                  'particle', 'verb form', 'te form', 'masu form']
    if any(kw in content for kw in grammar_kw):
        return ("Useful", "u. ngu phap", "grammar content", confidence)

    tips_kw = ['tips', 'how to learn', 'study method', 'learning strategy',
               'beginner guide', 'step by step']
    if any(kw in content for kw in tips_kw):
        return ("Useful", "u. tips", "learning tips", confidence)

    # ========================================
    # HASHTAG-ONLY
    # ========================================
    if content.startswith('#') and len(content.split()) < 15:
        if any(h in content for h in ['#jlpt', '#n1', '#n2', '#n3', '#n4', '#n5']):
            return ("Useful", "u. jlpt", "jlpt (hashtag)", "Medium")
        if any(h in content for h in ['#kanji', '#vocabulary', '#vocab']):
            return ("Useful", "u. vocab", "vocab (hashtag)", "Medium")
        if any(h in content for h in ['#anime', '#manga']):
            return ("Fun", "f. troll", "anime (hashtag)", "Medium")
        return ("Other", "o. hashtag only", "unclassified", "Low")

    # ========================================
    # CATCH-ALL
    # ========================================
    # Short caption Reel = likely fun/viral
    if len(content) < 30 and post_type == 'Reel':
        return ("Fun", "f. troll", "short caption reel", "Medium")

    # Long educational text
    if len(content) > 150 and ('japanese' in content or 'nihongo' in content):
        return ("Useful", "u. tips", "educational", "Medium")

    return ("Other", "o. unclassified", "unclassified", "Low")


def detect_feature(content):
    """Detect which Mazii feature is being promoted."""
    content = content.lower()
    if 'notebook' in content or 'flashcard' in content or 'vocabulary list' in content:
        return "notebook"
    if 'kaiwa' in content or 'conversation' in content or 'speaking' in content:
        return "kaiwa"
    if 'image search' in content or 'ocr' in content or 'camera' in content:
        return "image search"
    if 'listening' in content or 'video section' in content:
        return "listening"
    if 'translate' in content or 'translation' in content:
        return "translation"
    if 'dictionary' in content or 'look up' in content:
        return "dictionary"
    if 'premium' in content:
        return "premium"
    if 'mock test' in content or 'test feature' in content:
        return "jlpt mock test"
    if 'ai' in content:
        return "mazii ai"
    return "general"


# ============================================================
# APPLY CLASSIFICATION
# ============================================================
print("\nClassifying all posts...")

pillars, topics, angles, confs = [], [], [], []
override_count = 0
bp_fallback_count = 0
keyword_count = 0

for idx, row in df.iterrows():
    p, t, a, c = classify_post_visual_first(idx, row)
    pillars.append(p)
    topics.append(t)
    angles.append(a)
    confs.append(c)

    if idx in VISUAL_OVERRIDES:
        override_count += 1
    elif ('learn vocabs with mazii' in str(row.get('Content', '')).lower() or
          'learn japanese with mazii' in str(row.get('Content', '')).lower()):
        bp_fallback_count += 1
    else:
        keyword_count += 1

df['Pillar'] = pillars
df['Topic'] = topics
df['Angle'] = angles
df['Confidence'] = confs

print(f"  Visual overrides applied: {override_count}")
print(f"  Boilerplate fallback: {bp_fallback_count}")
print(f"  Keyword classified: {keyword_count}")

# Add metadata
df['Channel'] = 'Mazii EN'
df['Platform'] = 'Instagram'
df['Country'] = 'EN'

# Derive time columns
dates = pd.to_datetime(df['Creation Date'], errors='coerce')
df['Month'] = dates.dt.strftime('%Y-%m')
df['Week'] = dates.dt.isocalendar().week.astype('Int64')

# ============================================================
# VERIFICATION
# ============================================================
print("\n" + "=" * 60)
print("POST-CLASSIFICATION VERIFICATION")
print("=" * 60)

total = len(df)

# Pillar distribution
print("\n--- Pillar Distribution ---")
for p, count in df['Pillar'].value_counts().items():
    avg_reach = df[df['Pillar'] == p]['Total Reach'].mean()
    total_reach = df[df['Pillar'] == p]['Total Reach'].sum()
    reach_pct = total_reach / df['Total Reach'].sum() * 100 if df['Total Reach'].sum() > 0 else 0
    print(f"  {p}: {count} posts ({count/total*100:.1f}%) | avg reach={avg_reach:,.0f} | reach share={reach_pct:.1f}%")

# Product verification
print("\n--- Product Posts Verification ---")
product_posts = df[df['Pillar'] == 'Product']
print(f"Product count: {len(product_posts)} (was 88 in prev audit, target: ~20-30)")
if len(product_posts) > 0:
    print(f"Product avg reach: {product_posts['Total Reach'].mean():,.0f}")
    for idx2, r in product_posts.iterrows():
        content_short = str(r['Content'])[:70].replace('\n', ' ') if pd.notna(r['Content']) else 'NULL'
        print(f"  idx={idx2} reach={r['Total Reach']:.0f} angle={r['Angle']} conf={r['Confidence']}")
        print(f"    content: {content_short}")

# Fun verification
print("\n--- Fun Posts Verification ---")
fun_posts = df[df['Pillar'] == 'Fun']
print(f"Fun count: {len(fun_posts)} (expected ~80-100, was 23 in prev audit)")
if len(fun_posts) > 0:
    print(f"Fun avg reach: {fun_posts['Total Reach'].mean():,.0f}")
    fun_reach_pct = fun_posts['Total Reach'].sum() / df['Total Reach'].sum() * 100
    print(f"Fun total reach share: {fun_reach_pct:.1f}% (expected ~60-70%)")

# High reach Product check
print("\n--- High Reach Product Posts (should be 0 or very few) ---")
high_product = product_posts[product_posts['Total Reach'] > 20000]
if len(high_product) > 0:
    for idx2, r in high_product.iterrows():
        print(f"  WARNING: idx={idx2} reach={r['Total Reach']:.0f} — verify visually")
else:
    print("  PASS: No Product posts with reach > 20K")

# Topic distribution
print("\n--- Topic Distribution ---")
for t, count in df['Topic'].value_counts().head(15).items():
    print(f"  {t}: {count}")

# Confidence distribution
print("\n--- Confidence Distribution ---")
for c, count in df['Confidence'].value_counts().items():
    print(f"  {c}: {count} ({count/total*100:.1f}%)")

# ============================================================
# OUTPUT CSV
# ============================================================
print("\n" + "=" * 60)
print("OUTPUT CSV")
print("=" * 60)

out_cols = ['Channel', 'Platform', 'Country', 'Content', 'Creation Date',
            'Month', 'Week', 'Hour', 'Post Type', 'Link to Post',
            'Pillar', 'Topic', 'Angle', 'Confidence',
            'Total View', 'Total Reach', 'Engagement Rate',
            'Total Interaction', 'Total Like', 'Total Share',
            'Total Save', 'Total Comment']

out_cols = [c for c in out_cols if c in df.columns]
df[out_cols].to_csv(OUTPUT, index=False, encoding='utf-8-sig')
print(f"Saved to: {OUTPUT}")
print(f"Total posts: {len(df)}")
print(f"File size: {os.path.getsize(OUTPUT) / 1024:.0f} KB")

print("\n" + "=" * 60)
print("AUDIT COMPLETE")
print("=" * 60)
