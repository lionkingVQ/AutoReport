# Myanmar Japanese-Learning Public Voice Manifest

- Generated at: `2026-08-06T07:47:32.554027+00:00`
- Requester identity: `[chưa xác nhận - request_user_input unavailable in this session]`
- Scope: public content only; no login; no CAPTCHA/security bypass.
- Output directory: `Raw Data\Social Data\research_voice\myanmar`

## Tools / Libraries

- Python 3 script: `scripts/collect_mm_japanese_voice.py`
- Google Play: `google-play-scraper` with `lang='my'`, `country='mm'`, `Sort.NEWEST`.
- YouTube: `yt-dlp` public `ytsearch` + `--write-comments` equivalent with `youtube:max_comments`, `player_client=web`, `--ignore-no-formats-error`, and `--js-runtimes node`.
- TikTok: `yt-dlp` public profile/video extraction; no login.
- Translation: `deep-translator` GoogleTranslator, source `myanmar`, target `english`; machine translation.
- Unicode/Zawgyi: NFC normalization + `myanmartools.ZawgyiDetector`; no reliable converter package available in this environment.

## Re-run Command

```powershell
python scripts/collect_mm_japanese_voice.py --play-max-per-app 500 --youtube-search-limit 8 --youtube-max-videos 12 --youtube-comments-per-video 80 --youtube-max-rows 200 --tiktok-videos-per-profile 5
```

## Capability Map

### Google Play reviews

- Status: `works`
- Rows/items collected: `90`
- Details:
  - search query='Myanmar Japanese Dictionary': 9 result(s)
  - search query='JLPT Myanmar': 10 result(s)
  - search query='ဂျပန်စာ': 10 result(s)
  - search query='ဂျပန်စာသင်': 10 result(s)
  - search query='Mazii Japanese dictionary': 9 result(s)
  - search query='Todai Japanese': 9 result(s)
  - search query='Renshuu Japanese': 10 result(s)
  - search query='Takoboto': 10 result(s)
  - search query='Duolingo': 10 result(s)
  - apps attempted=49; Burmese review rows=90

### YouTube comments

- Status: `works`
- Rows/items collected: `200`
- Details:
  - search videos discovered=32; attempted=12; Burmese learner comments=200

### TikTok captions

- Status: `works`
- Rows/items collected: `5`
- Details:
  - profiles attempted=5; Burmese captions=5
  - TikTok comments were not exposed by yt-dlp for tested public videos; captions only.
- Errors / blocks observed verbatim:
  - `profile https://www.tiktok.com/@yangon_jls: exit=1; stderr=ERROR: [tiktok:user] yangon_jls: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using "tiktokuser:channel_id" as the input URL (replacing `channel_id` with its actual value)`
  - `profile https://www.tiktok.com/@yumeyukijls: exit=1; stderr=ERROR: [tiktok:user] yumeyukijls: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using "tiktokuser:channel_id" as the input URL (replacing `channel_id` with its actual value)`
  - `profile https://www.tiktok.com/@mtlhikari: exit=1; stderr=ERROR: [tiktok:user] mtlhikari: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using "tiktokuser:channel_id" as the input URL (replacing `channel_id` with its actual value)`
  - `profile https://www.tiktok.com/@tjls279: exit=1; stderr=ERROR: [tiktok:user] tjls279: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using "tiktokuser:channel_id" as the input URL (replacing `channel_id` with its actual value)`
  - `video https://www.tiktok.com/@yangon_jls/video/7669815925385858322: exit=1; stderr=ERROR: [TikTok] 7669815925385858322: Unable to extract universal data for rehydration; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U`
  - `video https://vt.tiktok.com/ZSyHsULpo/: exit=1; stderr=ERROR: [TikTok] 7569997244246674696: Unexpected response from webpage request; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U`

### Facebook public groups/pages

- Status: `works`
- Rows/items collected: `8`
- Details:
  - public search found 8 group/page candidates; direct unauthenticated fetch tested on 3; member counts unavailable.

## Output Files

- `mm_play_reviews.csv`: 90 row(s)
- `mm_youtube_comments.csv`: 200 row(s)
- `mm_tiktok.csv`: 5 row(s)
- `mm_channels_found.csv`: 67 row(s)

## Translation

- Machine translation enabled: `True`
- Unique translation cache entries: `261`
- Translation errors: `0`

## Unicode / Zawgyi

- Google Play: checked=90, likely_zawgyi=6, max_probability=1.0000
- YouTube: checked=200, likely_zawgyi=3, max_probability=1.0000
- TikTok: checked=5, likely_zawgyi=0, max_probability=0.0000

Warnings:
- Google Play: 6 row(s) likely Zawgyi. Converter package was not available; text kept as fetched.
- YouTube: 3 row(s) likely Zawgyi. Converter package was not available; text kept as fetched.

## Detailed Logs

```json
{
  "args": {
    "output_dir": "D:\\mazii-strategy\\Raw Data\\Social Data\\research_voice\\myanmar",
    "play_max_per_app": 500,
    "play_page_size": 100,
    "play_search_hits": 10,
    "youtube_search_limit": 8,
    "youtube_max_videos": 12,
    "youtube_comments_per_video": 80,
    "youtube_max_rows": 200,
    "tiktok_videos_per_profile": 5,
    "tiktok_timeout": 90,
    "sleep": 0.4,
    "translate_sleep": 0.05,
    "no_translate": false,
    "skip_play": false,
    "skip_youtube": false,
    "skip_tiktok": false
  },
  "dependency_install_notes": [
    "googletrans==4.0.0rc1 was briefly installed but removed because it downgraded httpx; httpx restored to 0.28.1.",
    "rabbit-python: ERROR: No matching distribution found.",
    "pyidaungsu: failed building fasttext; Microsoft Visual C++ 14.0 or greater is required."
  ],
  "play": {
    "per_app_stats": [
      {
        "package": "co.appbrew.kanjiverse",
        "app_name": "Kanjiverse Japanese Dictionary",
        "declared_reviews": 2,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.Leksi.Japanese.Flashcards",
        "app_name": "ဂျပန်ဘာသာ စတင်လေ့လာပါ",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.atistudios.italk.ja",
        "app_name": "Learn Japanese. Speak Japanese",
        "declared_reviews": 18,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.atwappdev.jlptvocabmm",
        "app_name": "JLPT Vocab Myanmar",
        "declared_reviews": 28,
        "raw_reviews_fetched": 3,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.breboucas.japonesparaviajar",
        "app_name": "Learn Japanese - Beginners",
        "declared_reviews": 36,
        "raw_reviews_fetched": 5,
        "myanmar_script_reviews_kept": 1,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.duolingo",
        "app_name": "Duolingo: Language Lessons",
        "declared_reviews": 9467,
        "raw_reviews_fetched": 369,
        "myanmar_script_reviews_kept": 42,
        "pages": 5,
        "error": ""
      },
      {
        "package": "com.duolingo.detmobile",
        "app_name": "Duolingo English Test (DET)",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.duolingo.literacy",
        "app_name": "Learn to Read - Duolingo ABC",
        "declared_reviews": 14,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.duyleo.jlptmochi",
        "app_name": "JLPT Mochi : N5-N1 JLPT Test",
        "declared_reviews": 2,
        "raw_reviews_fetched": 1,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.eup.easyfrench",
        "app_name": "Todaii: Learn French by news",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.eup.heyjapan",
        "app_name": "Learn Japanese: HeyJapan",
        "declared_reviews": 237,
        "raw_reviews_fetched": 13,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.eup.mytest",
        "app_name": "Migii JLPT: JLPT test N5-N1",
        "declared_reviews": 203,
        "raw_reviews_fetched": 16,
        "myanmar_script_reviews_kept": 5,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.funeasylearn.japanese",
        "app_name": "Learn Japanese - 11,000 Words",
        "declared_reviews": 30,
        "raw_reviews_fetched": 3,
        "myanmar_script_reviews_kept": 1,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.funeasylearn.phrasebook.japanese",
        "app_name": "Learn Japanese - 5,000 Phrases",
        "declared_reviews": 11,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.japanactivator.android.jasensei",
        "app_name": "JA Sensei: Learn Japanese JLPT",
        "declared_reviews": 3,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.japanesepracticesheets.app",
        "app_name": "Learn Japanese: Hiragana & N5",
        "declared_reviews": 1,
        "raw_reviews_fetched": 1,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.jlpttest",
        "app_name": "JLPT Test N5 N4 N3 N2 N1",
        "declared_reviews": 31,
        "raw_reviews_fetched": 7,
        "myanmar_script_reviews_kept": 2,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.jpdictionary.japanesedictionary",
        "app_name": "Japanese Dictionary JP",
        "declared_reviews": 1,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.lulilanguages.j5a",
        "app_name": "Learn Japanese! - Hiragana",
        "declared_reviews": 355,
        "raw_reviews_fetched": 16,
        "myanmar_script_reviews_kept": 5,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.mazii.dictionary",
        "app_name": "Mazii: ဂျပန် မြန်မာ အဘိဓာန် AI",
        "declared_reviews": 429,
        "raw_reviews_fetched": 35,
        "myanmar_script_reviews_kept": 11,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.mazii.kanji",
        "app_name": "Mazii: Japanese Kanji Study",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.mindtwisted.kanjistudy",
        "app_name": "Japanese Kanji Study - 漢字学習",
        "declared_reviews": 74,
        "raw_reviews_fetched": 6,
        "myanmar_script_reviews_kept": 2,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.mojitec.mojidict",
        "app_name": "MOJi辞書: 日语学习词典｜能力考JLPT｜翻译查单词",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.njaistudio.japanese_kotoba",
        "app_name": "ဂျပန်စာဝေါဟာရ: JLPT N5-N1",
        "declared_reviews": 2,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.njaistudio.jlptpractice",
        "app_name": "JLPT- N1-N4 လေ့ကျင့်ပါ။",
        "declared_reviews": 5,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.njaistudio.jp_kanji_game",
        "app_name": "JLPT Kanji: N1 N2 N3 N4 N5",
        "declared_reviews": 23,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.pasawahanappmaker.malay.malaysia.jepang.japanese.kamus.dictionary.translator",
        "app_name": "Malay Japanese Dictionary",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.pasawahanappmaker.myanmar.burmese.japanese.dictionary.translator",
        "app_name": "Myanmar Japanese Dictionary",
        "declared_reviews": 37,
        "raw_reviews_fetched": 6,
        "myanmar_script_reviews_kept": 3,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.pronunciatorllc.bluebird.japanese",
        "app_name": "Learn Japanese. Speak Japanese",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.quangan.testjlpt",
        "app_name": "JLPT Test",
        "declared_reviews": 18,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.renshuu.renshuu_crosswords",
        "app_name": "J-crosswords by renshuu",
        "declared_reviews": 2,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.renshuu.renshuu_org",
        "app_name": "renshuu - Japanese learning",
        "declared_reviews": 12,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.sarkyitite.jpn2",
        "app_name": "ဂျပန်စာ N2 (စာကြည့်တိုက်)",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.sarkyitite.jpn3",
        "app_name": "ဂျပန်စာ N3 (စာကြည့်တိုက်)",
        "declared_reviews": 2,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.sarkyitite.jpn4",
        "app_name": "ဂျပန်စာ N4 (စာကြည့်တိုက်)",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.sarkyitite.jpn5",
        "app_name": "ဂျပန်စာ N5 (စာကြည့်တိုက်)",
        "declared_reviews": 4,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.shinobiapp.shinobi",
        "app_name": "Shinobi: Read & Learn Japanese",
        "declared_reviews": 30,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "com.silvermoonapps.learnjapaneselanguageguide",
        "app_name": "Learn Japanese Speak Language",
        "declared_reviews": 79,
        "raw_reviews_fetched": 14,
        "myanmar_script_reviews_kept": 1,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.truatvl.jlpttest",
        "app_name": "JLPT Test: N5 - N1",
        "declared_reviews": 193,
        "raw_reviews_fetched": 23,
        "myanmar_script_reviews_kept": 8,
        "pages": 2,
        "error": ""
      },
      {
        "package": "com.yomabi",
        "app_name": "Yomabi: Japanese Dictionary",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "de.mardukcorp.kawaiinihongo",
        "app_name": "kawaiiNihongo: Learn Japanese",
        "declared_reviews": 32,
        "raw_reviews_fetched": 1,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "dev.hammarlund.sagase",
        "app_name": "Sagase - Japanese Dictionary",
        "declared_reviews": "",
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "dpt.com.nihongo_jpro",
        "app_name": "Learn Japanese JLPT N5-N1 JPro",
        "declared_reviews": 142,
        "raw_reviews_fetched": 18,
        "myanmar_script_reviews_kept": 4,
        "pages": 2,
        "error": ""
      },
      {
        "package": "jp.takoboto",
        "app_name": "Japanese Dictionary Takoboto",
        "declared_reviews": 146,
        "raw_reviews_fetched": 11,
        "myanmar_script_reviews_kept": 1,
        "pages": 2,
        "error": ""
      },
      {
        "package": "ludo.studio.jlpttest",
        "app_name": "JLPT Test with AI Sensei",
        "declared_reviews": 26,
        "raw_reviews_fetched": 2,
        "myanmar_script_reviews_kept": 0,
        "pages": 2,
        "error": ""
      },
      {
        "package": "mobi.eup.cnnews",
        "app_name": "Todaii: Easy Chinese",
        "declared_reviews": 6,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "mobi.eup.easyenglish",
        "app_name": "Todaii: Learn English",
        "declared_reviews": 2,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "mobi.eup.easygerman",
        "app_name": "Todaii: Learn German A1-C1",
        "declared_reviews": 8,
        "raw_reviews_fetched": 0,
        "myanmar_script_reviews_kept": 0,
        "pages": 1,
        "error": ""
      },
      {
        "package": "mobi.eup.jpnews",
        "app_name": "Todaii: Learn Japanese N5-N1",
        "declared_reviews": 483,
        "raw_reviews_fetched": 41,
        "myanmar_script_reviews_kept": 4,
        "pages": 2,
        "error": ""
      }
    ],
    "discovery_errors": []
  },
  "youtube": {
    "search_log": [
      {
        "query": "ဂျပန်စာ",
        "results": "8",
        "error": ""
      },
      {
        "query": "ဂျပန်စာသင်",
        "results": "8",
        "error": ""
      },
      {
        "query": "JLPT N5 မြန်မာ",
        "results": "8",
        "error": ""
      },
      {
        "query": "ဂျပန်နိုင်ငံ အလုပ်",
        "results": "8",
        "error": ""
      }
    ],
    "video_log": [
      {
        "url": "https://www.youtube.com/watch?v=fRm8BpCuCTQ",
        "title": "အိပ်ရင်းနဲ့ ဂျပန်စာ သင်ယူလို့ရတဲ့ ဂျပန်စာ စကားပြော အတိုအထွာ ၁၀၀ စုစည်းမှု",
        "comments_raw": 80,
        "kept": 26,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=fONssKKkiF4",
        "title": "日本語会話　Japanese Speaking Elementary Intermediate Advance ဂျပန်စကားပြော Japanese conversation",
        "comments_raw": 80,
        "kept": 22,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=ognVvobfpBY",
        "title": "Chapter 50-ဂျပန်စာ N4 ဝေါဟာရစာလုံးများ (Minna No Nihongo N4 Goi)",
        "comments_raw": 80,
        "kept": 22,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=H0-0GQKxwkc",
        "title": "၁ နာရီ ခွဲ စာ အိပ်ရင်း နဲ့ ဂျပန်စာ စကားပြော သင်မယ် - အပိုင်း ၂",
        "comments_raw": 49,
        "kept": 8,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=SFOSnn2_tj8",
        "title": "မီးနင်း၅ခန်းကိုနာရီဝက်အချိန်ပေးပြီးကျက်ကြည့်ရအောင်Learn vocabulary (lesson 1-5) in just 30 minutes",
        "comments_raw": 80,
        "kept": 49,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=gJeyX0ILhgs",
        "title": "Part 22-ဂျပန်စာ N4 ဝေါဟာရစာလုံးများကို နမူနာဝါကျနှင့် တကွ ကျက်ကြမယ်။ ဖွင့်ထားရုံနှင့် အလွတ်ရနေမှာပါ",
        "comments_raw": 65,
        "kept": 23,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=0du2hbfwkgA",
        "title": "၁ နာရီစာ ဂျပန်စာ စကားပြော နားထောင်ရင်း အလွတ်ကျက်မယ် (အခန်း 21  ကနေ   26 ထိ)",
        "comments_raw": 14,
        "kept": 1,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=hs5bV6ZyCGc",
        "title": "၁ နာရီစာ ဂျပန်စာ စကားပြော နားထောင်ရင်း အလွတ်ကျက်မယ် (အခန်း 33  ကနေ 38 ထိ)",
        "comments_raw": 34,
        "kept": 9,
        "error": ""
      },
      {
        "url": "https://www.youtube.com/watch?v=rMMhQ05KDN0",
        "title": "ဂျပန်စာကို အခြေခံက စပြီး လေ့လာကြရအောင် အပိုင်း (၁)",
        "comments_raw": 80,
        "kept": 40,
        "error": ""
      }
    ]
  },
  "tiktok": {
    "profile_log": [
      {
        "handle": "yangon_jls",
        "entries": 0,
        "error": "exit=1; stderr=ERROR: [tiktok:user] yangon_jls: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using \"tiktokuser:channel_id\" as the input URL (replacing `channel_id` with its actual value)"
      },
      {
        "handle": "tenpos.myanmar.jp",
        "entries": 5,
        "kept": 3,
        "error": ""
      },
      {
        "handle": "yumeyukijls",
        "entries": 0,
        "error": "exit=1; stderr=ERROR: [tiktok:user] yumeyukijls: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using \"tiktokuser:channel_id\" as the input URL (replacing `channel_id` with its actual value)"
      },
      {
        "handle": "mtlhikari",
        "entries": 0,
        "error": "exit=1; stderr=ERROR: [tiktok:user] mtlhikari: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using \"tiktokuser:channel_id\" as the input URL (replacing `channel_id` with its actual value)"
      },
      {
        "handle": "tjls279",
        "entries": 0,
        "error": "exit=1; stderr=ERROR: [tiktok:user] tjls279: Unable to extract secondary user ID. If you are able to get the channel_id from a video posted by this user, try using \"tiktokuser:channel_id\" as the input URL (replacing `channel_id` with its actual value)"
      }
    ],
    "direct_video_log": [
      {
        "url": "https://www.tiktok.com/@yangon_jls/video/7670192901883792648",
        "kept": 1,
        "error": ""
      },
      {
        "url": "https://www.tiktok.com/@yangon_jls/video/7669815925385858322",
        "kept": 0,
        "error": "exit=1; stderr=ERROR: [TikTok] 7669815925385858322: Unable to extract universal data for rehydration; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U"
      },
      {
        "url": "https://www.tiktok.com/@yangon_jls/video/7669421537119833351",
        "kept": 1,
        "error": ""
      },
      {
        "url": "https://vt.tiktok.com/ZSyHsULpo/",
        "kept": 0,
        "error": "exit=1; stderr=ERROR: [TikTok] 7569997244246674696: Unexpected response from webpage request; please report this issue on  https://github.com/yt-dlp/yt-dlp/issues?q= , filling out the appropriate issue template. Confirm you are on the latest version using  yt-dlp -U"
      }
    ]
  },
  "facebook": {
    "probe_errors": []
  },
  "play_rows": 90,
  "youtube_rows": 200,
  "tiktok_rows": 5,
  "channel_rows": 67
}
```

## Known Gaps

- Facebook member counts and post/comment content were not reliably exposed without login; only public search-result names/URLs are included.
- TikTok comments were not available through the tested public `yt-dlp` paths; captions are included where profile extraction worked.
- Untried by design: cookies, account login, private/closed groups, CAPTCHA flows, or any authenticated endpoint.
- `rabbit-python` was not found on PyPI; `pyidaungsu` install failed because `fasttext` needs Microsoft Visual C++ Build Tools. No Zawgyi conversion was performed.
