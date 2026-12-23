---
title: Gauth và Knowunity: review Google Play/App Store (ID, PH) và Reddit (dữ liệu thô, đã mã hoá)
date: 2026-10-26
role: bo
product: chung
source: google-play-scraper, App Store RSS/web, Exa (Reddit)
report: "[[2026-10-26-gauth-knowunity-id-ph]]"
---

# Raw notes: Gauth & Knowunity — app store reviews (ID/PH) + Reddit

Ngày thu thập: 2026-10-26. Người thu thập: subagent (read-only research).

## 1. Phương pháp & giới hạn

- **Appfigures MCP**: `apps_search` OK (Gauth ua_IoNR2H: iOS 333878173970 / GP 333895297779; Knowunity ua_XMRO1u: iOS 281944806995 / GP 326182785457). `reviews_list`, `reviews_breakdown`, `store_appListing` đều trả **403 (cần Partner API / upgrade)** → không dùng được review/breakdown của Appfigures.
- **Fallback Google Play**: thư viện `google-play-scraper` (Python). Gauth pkg `com.education.android.h.intelligence`; Knowunity pkg `de.knowunity.app`. Kéo NEWEST, lọc theo từng mức sao (150/sao cho mẫu chính; mẫu lớn hơn cho English pool).
  - **Giới hạn quan trọng**: Google Play lọc review theo **ngôn ngữ**, không theo quốc gia. Kiểm chứng: 750/750 review English kéo với country=ph trùng hoàn toàn với country=id → English pool là **global**. Vì vậy: ID ≈ review **tiếng Indonesia** (proxy mạnh); PH ≈ review **Tagalog** + review English có dấu hiệu Taglish/PH (po, naman, bayad, GCash, ₱, senior high, reviewer, recitation, summative, PISAY…) → mẫu PH nhỏ và thiên lệch.
- **Fallback App Store**: RSS `itunes.apple.com/{cc}/rss/customerreviews` chỉ trả được trang 1 cho Gauth-ID (50 review); PH trả rỗng. Trang web `apps.apple.com/{cc}/app/id…?see-all=reviews` chỉ nhúng 10 review "most helpful" (nhiều review cũ 2021–2024). Không dùng API token nội bộ (bị chặn bởi permission).
- **Reddit**: old.reddit/jina bị chặn 403 (network policy). Dùng Exa `web_search_exa` + `web_fetch_exa` (đọc từng URL) → đọc được nội dung + top comments. Không login/post.
- **Coding**: regex đa ngôn ngữ (ID/EN/TL) theo bộ theme định sẵn, sau đó đọc tay ~900 review để kiểm tra & chọn quote. Shares là **lower bound**: ~48% review 1–2★ tiếng Indonesia là câu ngắn/chửi chung ("jelek", "AI tolol") không nêu lý do cụ thể. Mẫu stratified theo sao (150/sao) nên % là % trong nhóm sao, **không** phải tỉ lệ toàn bộ review.

## 2. Rating & volume

| App | Store | Country | Rating | # ratings | Histogram 1★→5★ (GP, theo gl=) | Ghi chú |
|---|---|---|---|---|---|---|
| Gauth | Google Play | ID | 4.73 | 2,180,518 (global) | 55,228 / 22,568 / 49,917 / 192,520 / 1,860,241 | 100M+ installs; IAP Rp1.100–Rp5.286.995; containsAds=False |
| Gauth | Google Play | PH | 4.69 | 2,180,518 (global) | 55,666 / 26,398 / 80,182 / 210,368 / 1,807,845 | IAP ₱4–₱18,000 |
| Gauth | Google Play | US (ref) | 4.79 | – | 39,534 / 11,883 / 36,466 / 184,436 / 1,908,156 | |
| Gauth | App Store | ID | 4.84 (web 4.8) | 7,873 | – | |
| Gauth | App Store | PH | 4.71 | 12,583 | – | |
| Knowunity | Google Play | ID | **không có rating** | – | 0/0/0/0/0 | listing có giá Rp83.000–Rp990.000 nhưng không có rating/review tiếng Indonesia (chỉ 1 review ID) |
| Knowunity | Google Play | PH | 4.75 | 178,424 (global) | 1,807 / 1,913 / 5,856 / 20,656 / 148,166 | 10M+ installs; IAP ₱50–₱2,690; containsAds=True |
| Knowunity | Google Play | US (ref) | 4.84 | – | 528 / 1,115 / 2,875 / 17,548 / 156,179 | |
| Knowunity | App Store | ID | **không phát hành** (lookup rỗng, trang 1KB) | – | – | |
| Knowunity | App Store | PH | 4.69 (title "Knowunity: AI Revision App") | 2,950 | – | knowunity.ph tồn tại |

**Velocity (proxy volume)**: Gauth tiếng Indonesia: 150 review 1★ chỉ trải 14 ngày (11–25/10/2026); 150 review 5★ trải ~2 ngày → hàng nghìn review ID/tháng. Gauth English global: 1,500 review 1★ trải 04/11/2025–25/10/2026. Knowunity English global 12 tháng: 1★=162, 2★=62, 3★=100, 4★=344, 5★≥1,500 (1,500 review 5★ chỉ phủ 03/08–25/10/2026; cụm 5★ dày cuối tháng 8 = mùa tựu trường PH). Knowunity Tagalog: 5 review; Gauth Tagalog: 56 (đa số 2021–2024).

## 3. Kết quả coding (auto-regex, đã đọc tay để kiểm)

```

#### gauth_ID_gp_id: n=750 (1-2★=300, 3★=150, 4-5★=300)
NEG (1-2★): slow_network_bugs 43 (14%), ads_marketing 38 (13%), accuracy 32 (11%), explanation_quality 29 (10%), paywall_limits 20 (7%), misunderstands_prompt 13 (4%), ui_feature_requests 13 (4%), subject_language_coverage 9 (3%), ad_attacks_chatgpt 8 (3%), no_history_memory 5 (2%), unauthorized_charge_refund 4 (1%), cheating_dependency 4 (1%), refusal_moderation 3 (1%)
MID-3★ complaints: accuracy 19 (13%), slow_network_bugs 17 (11%), explanation_quality 12 (8%), ads_marketing 8 (5%), subject_language_coverage 5 (3%), ui_feature_requests 5 (3%), misunderstands_prompt 4 (3%), paywall_limits 2 (1%), no_history_memory 2 (1%), refusal_moderation 1 (1%), ad_attacks_chatgpt 1 (1%), unauthorized_charge_refund 1 (1%)
POS (4-5★): helpful_homework 79 (26%), explanation_understanding 56 (19%), fast_easy 27 (9%), accurate_correct 17 (6%), exam_prep_tools 13 (4%), grades_improved 8 (3%), tutor_teacher_like 8 (3%), notes_library 4 (1%), vs_competitor_better 4 (1%), fun_engaging 3 (1%), free_noads 2 (1%)
competitor mentions: {'chatgpt': 13, 'dola': 8, 'gpt': 6, 'google': 5, 'gemini': 2, 'metaai': 2, 'mataai': 1, 'cici': 1, 'qwen': 1, 'brainly': 1}

#### gauth_global_en_gp: n=750 (1-2★=300, 3★=150, 4-5★=300)
NEG (1-2★): accuracy 43 (14%), paywall_limits 28 (9%), ads_marketing 21 (7%), slow_network_bugs 15 (5%), subject_language_coverage 11 (4%), explanation_quality 10 (3%), cheating_dependency 4 (1%), refusal_moderation 4 (1%), unauthorized_charge_refund 4 (1%), no_history_memory 4 (1%), misunderstands_prompt 4 (1%), ui_feature_requests 3 (1%), ad_attacks_chatgpt 2 (1%)
MID-3★ complaints: subject_language_coverage 8 (5%), paywall_limits 7 (5%), accuracy 4 (3%), slow_network_bugs 4 (3%), no_history_memory 2 (1%), misunderstands_prompt 1 (1%), ui_feature_requests 1 (1%)
POS (4-5★): helpful_homework 89 (30%), explanation_understanding 29 (10%), exam_prep_tools 12 (4%), fast_easy 12 (4%), tutor_teacher_like 9 (3%), accurate_correct 7 (2%), free_noads 5 (2%), vs_competitor_better 5 (2%), grades_improved 4 (1%), fun_engaging 3 (1%), notes_library 2 (1%)
competitor mentions: {'chatgpt': 12, 'gemini': 6, 'google': 5, 'grok': 1, 'youlearn': 1, 'claude': 1, 'dola': 1}

#### gauth_PH_taglish_12m+fil_all: n=78 (1-2★=35, 3★=7, 4-5★=36)
NEG (1-2★): paywall_limits 10 (29%), slow_network_bugs 3 (9%), unauthorized_charge_refund 3 (9%), accuracy 2 (6%), no_history_memory 1 (3%), subject_language_coverage 1 (3%)
MID-3★ complaints: slow_network_bugs 2 (29%), paywall_limits 2 (29%), subject_language_coverage 1 (14%), unauthorized_charge_refund 1 (14%)
POS (4-5★): helpful_homework 10 (28%), fast_easy 1 (3%), fun_engaging 1 (3%)
competitor mentions: {}

#### gauth_ios_ID: n=60 (1-2★=5, 3★=0, 4-5★=55)
NEG (1-2★): slow_network_bugs 2 (40%), paywall_limits 2 (40%), ads_marketing 1 (20%), unauthorized_charge_refund 1 (20%)
MID-3★ complaints: -
POS (4-5★): helpful_homework 25 (45%), explanation_understanding 12 (22%), fast_easy 3 (5%), accurate_correct 3 (5%), notes_library 2 (4%), grades_improved 2 (4%), tutor_teacher_like 2 (4%), exam_prep_tools 1 (2%), free_noads 1 (2%)
competitor mentions: {}

#### gauth_ios_PH: n=10 (1-2★=0, 3★=2, 4-5★=8)
NEG (1-2★): -
MID-3★ complaints: accuracy 2 (100%), ads_marketing 1 (50%), paywall_limits 1 (50%), slow_network_bugs 1 (50%)
POS (4-5★): helpful_homework 6 (75%), grades_improved 3 (38%), accurate_correct 2 (25%), tutor_teacher_like 1 (12%), explanation_understanding 1 (12%), exam_prep_tools 1 (12%), free_noads 1 (12%), fun_engaging 1 (12%)
competitor mentions: {}

#### knowunity_global_en_12m: n=2168 (1-2★=224, 3★=100, 4-5★=1844)
NEG (1-2★): paywall_limits 88 (39%), slow_network_bugs 36 (16%), accuracy 27 (12%), subject_language_coverage 14 (6%), community_notes_decline 11 (5%), ads_marketing 10 (4%), misunderstands_prompt 6 (3%), ui_feature_requests 6 (3%), no_history_memory 6 (3%), explanation_quality 4 (2%), unauthorized_charge_refund 4 (2%), ad_attacks_chatgpt 3 (1%), cheating_dependency 3 (1%)
MID-3★ complaints: paywall_limits 44 (44%), subject_language_coverage 10 (10%), slow_network_bugs 6 (6%), accuracy 5 (5%), ui_feature_requests 4 (4%), community_notes_decline 4 (4%), explanation_quality 3 (3%), ads_marketing 3 (3%), no_history_memory 1 (1%), misunderstands_prompt 1 (1%), ad_attacks_chatgpt 1 (1%)
POS (4-5★): helpful_homework 735 (40%), exam_prep_tools 353 (19%), grades_improved 207 (11%), explanation_understanding 123 (7%), fast_easy 105 (6%), fun_engaging 101 (5%), free_noads 54 (3%), notes_library 48 (3%), accurate_correct 30 (2%), tutor_teacher_like 15 (1%), vs_competitor_better 10 (1%)
competitor mentions: {'chatgpt': 19, 'dola': 3, 'google': 3, 'gemini': 2, 'turboai': 2, 'gpt': 1}

#### knowunity_PH_marker_12m+fil: n=140 (1-2★=14, 3★=16, 4-5★=110)
NEG (1-2★): paywall_limits 5 (36%), slow_network_bugs 2 (14%), no_history_memory 2 (14%), accuracy 1 (7%), ads_marketing 1 (7%), subject_language_coverage 1 (7%), misunderstands_prompt 1 (7%), cheating_dependency 1 (7%)
MID-3★ complaints: paywall_limits 5 (31%), subject_language_coverage 3 (19%), slow_network_bugs 2 (12%), accuracy 2 (12%), community_notes_decline 1 (6%), explanation_quality 1 (6%), ads_marketing 1 (6%)
POS (4-5★): exam_prep_tools 50 (45%), helpful_homework 38 (35%), grades_improved 17 (15%), explanation_understanding 8 (7%), notes_library 8 (7%), fun_engaging 7 (6%), fast_easy 6 (5%), accurate_correct 4 (4%), tutor_teacher_like 2 (2%), free_noads 1 (1%), vs_competitor_better 1 (1%)
competitor mentions: {'chatgpt': 1, 'dola': 1}

#### knowunity_ios_PH: n=10 (1-2★=0, 3★=1, 4-5★=9)
NEG (1-2★): -
MID-3★ complaints: ads_marketing 1 (100%)
POS (4-5★): exam_prep_tools 8 (89%), grades_improved 5 (56%), helpful_homework 4 (44%), fast_easy 3 (33%), free_noads 3 (33%), fun_engaging 1 (11%), notes_library 1 (11%)
competitor mentions: {}

```

Bổ sung (who.py): Gauth-ID 1–2★ không có lý do cụ thể: 144/300 (48%); chửi "AI tolol/bodoh/jelek…": 43/300. Voice/Dola mentions Gauth-ID: 16/750 (muốn AI nói chuyện/giọng nói, so với Dola). Knowunity global 12m: 'parents_pay_or_no_money' 36, 'paid_user' 29; Knowunity PH set: senior high 5, junior high 3, "poor family/no money" 5.


## 4. Review samples


### Gauth — PH-identifiable (Taglish English 12m + Tagalog all-time, Google Play) (n=78)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | global-en/en | 2026-10-20 | 1 |  | bahut Ganda hai |
| 1 | gp | global-en/en | 2026-09-25 | 1 | slow_network_bugs | ang panget kase puro adds nalang lagge |
| 2 | gp | global-en/en | 2026-07-29 | 1 |  | pangit |
| 3 | gp | global-en/en | 2026-04-11 | 1 | paywall_limits,unauthorized_charge_refund | I use this app and this is auto subscribe and my gcash 675pesos is gone😡😡😡😡 |
| 4 | gp | global-en/en | 2026-01-14 | 1 | accuracy | Since NOBODY'S saying this im gonna make my statement... This app is maybe the worse study app ever?? Because constantly I am getting incorrect answers to problems and I'm trying to tell the thing its wrong and its like  |
| 5 | gp | global-en/en | 2026-01-07 | 1 | paywall_limits | kailangan mo mag bayad nito hindi sya free |
| 6 | gp | global-en/en | 2025-11-29 | 1 | paywall_limits | pale buto punya app aku ingat dia kasi free tetiba main amek je duit orang. app paling sial aku pernah auto amek duit orng tanpa sedar. |
| 7 | gp | global-en/en | 2025-11-25 | 1 |  | very understanding in my self kaya Dito Tayo sa apps ito 💯👍 |
| 8 | gp | global-en/en | 2025-11-11 | 1 | slow_network_bugs | bulok naman tong app NATO kaka install ko palang eh,nang mag I scan na ako eh no internet connection ba naman😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡 |
| 9 | gp | global-en/en | 2025-11-09 | 1 | unauthorized_charge_refund | kumuha Kau ng pero ng Hindi sa inyo.pls lang isa uli niyo Ang 675 ko😭😭 |
| 10 | gp | global-en/en | 2025-11-09 | 1 | no_history_memory,subject_language_coverage | because there's no Filipino just history and math our's there's filipino ap and english and science and GMRC and math |
| 11 | gp | global-en/en | 2025-11-09 | 1 | unauthorized_charge_refund | they scam my gcash, I didn't download this app then my gcash app is -560 pesos. |
| 12 | gp | global-en/en | 2025-11-26 | 2 |  | subrang nakakatulong ito |
| 13 | gp | global-en/en | 2026-05-05 | 3 | subject_language_coverage | very bad very bad app because answering Hindi language |
| 14 | gp | global-en/en | 2026-03-05 | 3 |  | magaling sya na kakatulong sya kung pano ako mag dedesisyon |
| 15 | gp | global-en/en | 2026-02-12 | 3 | slow_network_bugs | ok naman pero hindi ganun palaging tama |
| 16 | gp | global-en/en | 2026-01-27 | 3 | paywall_limits,unauthorized_charge_refund,slow_network_bugs | I am writing to desperately request a refund for a subscription to Gauth: AI Study Companion that was charged to my GCash account today, January 27, 2026. This was a complete accident. The app was installed due to a "mis |
| 17 | gp | global-en/en | 2025-12-14 | 3 |  | Akala nya math question Yung handwriting ko. |
| 18 | gp | global-en/en | 2026-10-15 | 4 |  | lumayan deh dari pada yg lain nya suka ngelagg |
| 19 | gp | global-en/en | 2026-10-23 | 5 |  | magaling siya Mang turo |
| 20 | gp | global-en/en | 2026-10-23 | 5 |  | Ang galing |
| 21 | gp | global-en/en | 2026-10-21 | 5 | helpful_homework | helpful siya guys kay try ninyo na |
| 22 | gp | ph/fil | 2024-10-08 | 1 |  | I'm |
| 23 | gp | ph/fil | 2023-11-23 | 1 |  | bulok may bayad |
| 24 | gp | ph/fil | 2023-11-04 | 1 |  | Pangit May bayad dapat wala wag mo e download |
| 25 | gp | ph/fil | 2023-05-26 | 1 | paywall_limits | I wish it was a good case. There is a fee. It looks like you have money. You need to help. You are just money, which is annoying |
| 26 | gp | ph/fil | 2023-01-21 | 1 |  | Ayaw ang pangit neto mag babayat pa 🙄🙄🙄🙄🙄🙄🙄🙄🙄🙄🙄🙄 |
| 27 | gp | ph/fil | 2022-11-23 | 1 |  | Putik nayan kailangan pa ng bayad amp wag nyo dont download this app. |
| 28 | gp | ph/fil | 2022-09-13 | 1 |  | ✖️😭 |
| 29 | gp | ph/fil | 2022-05-19 | 1 |  | Ang panget naman ng gauth math nyo |
| 30 | gp | ph/fil | 2022-05-18 | 1 |  | 👎 |
| 31 | gp | ph/fil | 2022-04-07 | 1 |  | 👎 |
| 32 | gp | ph/fil | 2022-02-28 | 1 |  | Ganda siya guys |
| 33 | gp | ph/fil | 2022-02-21 | 1 |  | nahihirapan |
| 34 | gp | ph/fil | 2022-02-11 | 1 | paywall_limits | PAY 2 WIN. YOU NEED MONEY TO USE THIS APP PLS NEVER DOWNLOAD |
| 35 | gp | ph/fil | 2022-02-09 | 1 | paywall_limits | Bat kailangan pa ng ticket 🙁 |
| 36 | gp | ph/fil | 2021-10-19 | 1 | accuracy,paywall_limits,slow_network_bugs | Gauthmath nakakatulong naman pero bakit kailangan pa ng ticket po kasi ako makatanong kasi kailangan may iinvite hindi rin po ako marunong sana po wala napong ticket tapos yung iba na nag aanswer blurr daw kahit malinaw  |
| 37 | gp | ph/fil | 2021-10-13 | 1 | paywall_limits | i'll give you 1 star it b'coz sometimes it's free and sometimes its not co'z we don't have a ticket, give me more ticket. |
| 38 | gp | ph/fil | 2021-10-02 | 1 |  | 😥😥 |
| 39 | gp | ph/fil | 2021-06-12 | 1 |  | Masaya Ang app na ito |
| 40 | gp | ph/fil | 2024-09-30 | 2 |  | nice |
| 41 | gp | ph/fil | 2022-02-22 | 2 |  | Nalilito ako sa mga interactions na lomalabas sa phone ko |
| 42 | gp | ph/fil | 2021-10-12 | 2 | paywall_limits | I give it two stars cause sometimes its free sometimes its not, why cant u just give us many tickets, sometimes this app doesn't help, thats all thx |
| 43 | gp | ph/fil | 2021-10-03 | 2 | paywall_limits | next time this app can you give me many tickets |
| 44 | gp | ph/fil | 2022-01-15 | 3 |  | Ampanget taena. |
| 45 | gp | ph/fil | 2021-06-02 | 3 | paywall_limits | This apps was good, but problem is sa coins kunte lang ang free nya, pwede po bang magbigay kayo ng mga coins ung Dina kailangan mag invite ng mga friends, Libre nga sya sa edukasyon kunte lang naman ang libreng coins,pa |
| 46 | gp | ph/fil | 2026-08-26 | 4 |  | Pwede nang pang sagot sa mga assignments ko. hahahahahahahahaha |
| 47 | gp | ph/fil | 2022-09-19 | 4 |  | 🙅🙅🙅🙅 |
| 48 | gp | ph/fil | 2026-08-07 | 5 | helpful_homework | sobrang nakakatulong ang Gauth sa pag aaral ko salamat |
| 49 | gp | ph/fil | 2025-12-12 | 5 |  | برنامج تحفه وبيجيب الاسأله صح و طريقه الشرح ماسبه جداً جداً |
| 50 | gp | ph/fil | 2025-10-17 | 5 |  | Hassan massaley 2006 |
| 51 | gp | ph/fil | 2025-03-24 | 5 | helpful_homework | It helps me when I'm doing a homework. |
| 52 | gp | ph/fil | 2024-10-13 | 5 |  | Jovet Hope |
| 53 | gp | ph/fil | 2024-10-10 | 5 |  | great answers ⭐⭐⭐⭐⭐ |
| 54 | gp | ph/fil | 2024-10-06 | 5 | helpful_homework | Thanks for helping us students who cant keep up with our subject |
| 55 | gp | ph/fil | 2024-08-20 | 5 | helpful_homework | helped me the best THE BEST!!! |
| 56 | gp | ph/fil | 2024-08-16 | 5 |  | wow |
| 57 | gp | ph/fil | 2024-08-10 | 5 |  | thanks giving ideya |
| 58 | gp | ph/fil | 2024-08-02 | 5 |  | Nice app |
| 59 | gp | ph/fil | 2024-05-30 | 5 |  | You have any questions let yh tell someone |
| 60 | gp | ph/fil | 2024-05-09 | 5 | helpful_homework | It's really helps me thank you for creating this app |
| 61 | gp | ph/fil | 2024-05-03 | 5 | helpful_homework,fast_easy | it's helping to me to do easy on my homeworks! |
| 62 | gp | ph/fil | 2024-05-01 | 5 |  | Magandang Gamitin Nababagay Sa Mga Estudyanteng High School Na Tulad Ko |
| 63 | gp | ph/fil | 2024-04-09 | 5 | fun_engaging | Very functional apps |
| 64 | gp | ph/fil | 2024-03-14 | 5 |  | maganda ito mag Download na kayo |
| 65 | gp | ph/fil | 2024-02-13 | 5 |  | very nicely |
| 66 | gp | ph/fil | 2023-10-10 | 5 | helpful_homework | Nakakatulong po ang app na ito |
| 67 | gp | ph/fil | 2023-04-16 | 5 |  | ayaw mag solve laging may bayad dapat wala eh. |
| 68 | gp | ph/fil | 2023-04-11 | 5 | helpful_homework | It's very useful |
| 69 | gp | ph/fil | 2022-11-30 | 5 |  | It's very nice |
| 70 | gp | ph/fil | 2022-05-31 | 5 |  | 👍 |
| 71 | gp | ph/fil | 2022-05-22 | 5 |  | I like this apps, i give a 5 star, but please i want more more ticket, |
| 72 | gp | ph/fil | 2022-04-09 | 5 |  | Nice |
| 73 | gp | ph/fil | 2022-03-13 | 5 |  | Nice |
| 74 | gp | ph/fil | 2022-02-11 | 5 |  | Ang gusto ko lang tulungan mo ako sa divice ko ako si Luis SeñarJr Platform magtulungan tayo parang magkaibigan |
| 75 | gp | ph/fil | 2022-02-09 | 5 |  | Good nice app |
| 76 | gp | ph/fil | 2021-12-02 | 5 |  | Ang ganda |
| 77 | gp | ph/fil | 2021-10-18 | 5 | helpful_homework | This app is super really help to my school life |

### Gauth — App Store PH (10 most-helpful, web) (n=10)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | ios-web | ph/ | 2021-11-05 | 5 | helpful_homework,accurate_correct,grades_improved,tutor_teacher_like | The answers that I could get here in every questions that I ask, is very accurate, straight forward and factual. I love that a lot of people are here in this app to help each individual who suffers about mathematical pro |
| 1 | ios-web | ph/ | 2024-09-09 | 5 | helpful_homework | So, ive been using gauthmath for quite some time now and it has been absolutely brilliant ong. I like it because not only does it gives you answers, it also teaches you how it got it’s answer, so it’s technically not che |
| 2 | ios-web | ph/ | 2021-06-29 | 5 | helpful_homework,explanation_understanding | The app helps me a lot. Especially that i’m still adapting on the new type of learning system here in Philippines which is modular distance learning. It helps me understand the given lesson.  I am super happy to have kno |
| 3 | ios-web | ph/ | 2023-11-03 | 3 | accuracy,ads_marketing | I really liked this app but when I used it too much there are so much ads appearing when I’m asking a question. It says unlock by ads, I really waste my time watching the ads and then gave me wrong answer😿I also wanted t |
| 4 | ios-web | ph/ | 2023-10-10 | 4 | helpful_homework,grades_improved | it’s super duper cool, i got 10/10 score in my assignments and that’s because of gauthmath!! this app is really amazing, but the thing is…..sometimes before the answer showed up you need to watch adds in order to get a t |
| 5 | ios-web | ph/ | 2022-03-31 | 3 | accuracy,paywall_limits,slow_network_bugs | This app is good for simple questions but if you put a more complicated one, the tutors usually mark that the question has a problem to avoid answering it. To add, i’ve had plenty of inaccurate answers given from their t |
| 6 | ios-web | ph/ | 2024-02-07 | 5 | helpful_homework | I have no complaints against this app , this app has helped throughout my whole school year and I’m very great full to whom created this app , I hope more apps like this will be made in order to spread help for any other |
| 7 | ios-web | ph/ | 2022-04-10 | 5 | exam_prep_tools | I love it, but when I download it again it come back to the old version so plsss can you make an other up date that we can withdraw are earns by gcash, PayPal, and others, but so far it’s really good and it’s a great app |
| 8 | ios-web | ph/ | 2024-02-12 | 5 | accurate_correct,grades_improved,free_noads,fun_engaging | In this app it is very cool though.. no ads very cool so fun that i Got perfect scores thank you for this app because it gave me correct ones i kept failing me math last time now i have my grades going up ty |
| 9 | ios-web | ph/ | 2025-03-01 | 5 | helpful_homework | this is very helpful this app can answer whenever I give questions I hope this app give more recognition this helpful for those student who can't answer their homework. |

### Gauth — App Store ID (RSS recent 50 + web 10) (n=60)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | ios | id/ | 2026-10-24 | 5 | helpful_homework | Sangat memabantu dan bisa untuk kelas berapapun |
| 1 | ios | id/ | 2026-10-22 | 5 | helpful_homework | sangat membantu |
| 2 | ios | id/ | 2026-10-21 | 5 | helpful_homework | It help a lot |
| 3 | ios | id/ | 2026-10-20 | 5 |  | Bagus sih tapi setiap disuruh check jawabannya malah di jawab ulang jadi tolong perbaiki |
| 4 | ios | id/ | 2026-10-18 | 5 |  | honestly this is worth it for studying multiplication  And the hardest ones! love thiss💗 |
| 5 | ios | id/ | 2026-10-14 | 5 |  | Gooddd |
| 6 | ios | id/ | 2026-10-14 | 5 | helpful_homework,explanation_understanding | Bagus bgtttt! Pr aku kan susah terus di bantu Gauth cara nya jadi membantu deh🤭 |
| 7 | ios | id/ | 2026-10-13 | 5 | helpful_homework | SANGAT BAGUS DAN MEMBANTU SAYA |
| 8 | ios | id/ | 2026-10-13 | 5 | helpful_homework | ngebantu aku banget buat belajar, walaupun harus bayar 89 ribu tiap 3 bulan |
| 9 | ios | id/ | 2026-10-11 | 2 | slow_network_bugs | bagus, tapi tiba tiba bisa eror, bahkan ganti bahsa tiba-tiba |
| 10 | ios | id/ | 2026-10-11 | 5 | helpful_homework | Ini udah bagussss dan bermanfaat banget tapi kameranya nge lag kaya muter muter dan kebalik terusss |
| 11 | ios | id/ | 2026-10-10 | 5 |  | Karna sangat worth banget |
| 12 | ios | id/ | 2026-10-09 | 5 |  | tuyệt ptich bài chi tiết lắm |
| 13 | ios | id/ | 2026-10-09 | 5 | explanation_understanding,fast_easy | sanggat mudah dan cepat mengerti |
| 14 | ios | id/ | 2026-10-08 | 1 | ads_marketing | ga sukak iklan ny ga enk yg btl dkit klo iklan jngn aneh |
| 15 | ios | id/ | 2026-10-07 | 5 | helpful_homework,accurate_correct,exam_prep_tools,free_noads | Walaupun saya menggunakan fitur gratis,itu benar benar sangat bagus karena terdapat kuis dan rangkuman sangat lah membantu untuk seorang siswi seperti saya. |
| 16 | ios | id/ | 2026-10-07 | 5 | helpful_homework,explanation_understanding,notes_library | omg.. actually i like this apk, because membantu bangett dlm menjelaskan materii, apalg yang ga kita tauu, kerenn bgt<3! |
| 17 | ios | id/ | 2026-10-07 | 5 |  | Josjis |
| 18 | ios | id/ | 2026-10-05 | 5 |  | Aplikasi ini memang amazing 👍🏻👍🏻 |
| 19 | ios | id/ | 2026-10-05 | 5 | helpful_homework | Sangat membantu saya belajar |
| 20 | ios | id/ | 2026-10-03 | 5 | helpful_homework | Sangat bagus saya merasa terbantu dengan adanya gauth |
| 21 | ios | id/ | 2026-10-03 | 5 | grades_improved | auto nilai seratus/💯 |
| 22 | ios | id/ | 2026-09-30 | 5 | helpful_homework | Gauth memang ia yg sangat membantu saya saya sangat menyukai gauth ini saya beri 5 bintang |
| 23 | ios | id/ | 2026-09-29 | 5 | helpful_homework | sangat membantu |
| 24 | ios | id/ | 2026-09-28 | 5 |  | good app |
| 25 | ios | id/ | 2026-09-28 | 5 |  | in my opinion, this AI is very good. |
| 26 | ios | id/ | 2026-09-28 | 4 | helpful_homework,explanation_understanding | Is really help me When doing math problem tbh is a good app you should try it  Is help you doing math/biology and other subjeck is not only Give you the answear But how to solve the math problem and the answear is really |
| 27 | ios | id/ | 2026-09-27 | 5 | explanation_understanding | Mantap, keren karena bisa menjelaskan secara detail setiap soalndan berikut jawabannya |
| 28 | ios | id/ | 2026-09-25 | 5 | helpful_homework | Berguna dan membantu aku belajarr |
| 29 | ios | id/ | 2026-09-22 | 5 | helpful_homework | Sangat membantu banget |
| 30 | ios | id/ | 2026-09-18 | 5 |  | bagus |
| 31 | ios | id/ | 2026-09-16 | 5 | helpful_homework,explanation_understanding | Bisa membantu mengerti |
| 32 | ios | id/ | 2026-09-16 | 5 | explanation_understanding,tutor_teacher_like,notes_library | bener bener tadi tuh aku kurang merhatiin guru dan alias jadi bingung konsepnya akhirnya aku minta tolong gauth buat jelasin materi yang di papan tulis dan beneran nyambung hampir sama ama yang dijelasin guruu SUKA BANGR |
| 33 | ios | id/ | 2026-09-16 | 5 | explanation_understanding,accurate_correct | apk ini benar” menjelaskan one by one, bahkan bisa mengajari orang yg mulai dari nol!! sukaaakkk💜💜🫰🏻😻 |
| 34 | ios | id/ | 2026-09-15 | 5 | helpful_homework | Sngt membantu dalam belajar |
| 35 | ios | id/ | 2026-09-15 | 5 | explanation_understanding | Bagus banget penjelasan rinci bgt enak pakainya plus ada kalkulator nya |
| 36 | ios | id/ | 2026-09-15 | 5 | helpful_homework | Very helpful |
| 37 | ios | id/ | 2026-09-14 | 5 | accurate_correct | Sangat bagus semoga akurat |
| 38 | ios | id/ | 2026-09-14 | 2 | slow_network_bugs | apakah ga support di iphone xr? aku download ko malah langsung keluar sendiri gitu |
| 39 | ios | id/ | 2026-09-13 | 5 |  | Mantap |
| 40 | ios | id/ | 2026-09-13 | 5 |  | Bagus untuk pelajaran |
| 41 | ios | id/ | 2026-09-13 | 5 | helpful_homework | Sangat membantu ulasannya |
| 42 | ios | id/ | 2026-09-11 | 5 | helpful_homework,explanation_understanding,fast_easy | I love this app, easy explanation and actually helps me understand maths even tho maths isn't my forte |
| 43 | ios | id/ | 2026-09-11 | 5 |  | gataw |
| 44 | ios | id/ | 2026-09-10 | 5 | explanation_understanding | AKU JADI NGERTI MTK |
| 45 | ios | id/ | 2026-09-09 | 5 | helpful_homework,grades_improved | Sangat membantu saya sya dapat nilai bagus saat belajar di gauth terima kasih!! |
| 46 | ios | id/ | 2026-09-03 | 5 | explanation_understanding,fast_easy | bagus banget aku ngerjain soal jadi lebih mudah terus aku juga jadi paham kenapa jawabannya itu |
| 47 | ios | id/ | 2026-09-01 | 5 |  | ini bagus bgt plss akk suka bgt |
| 48 | ios | id/ | 2026-08-05 | 5 |  | Ra kết quả rất tốt |
| 49 | ios | id/ | 2026-08-04 | 5 |  | Bagus |
| 50 | ios-web | id/ | 2023-09-18 | 5 |  | Amen, thank god this exists hallelujah |
| 51 | ios-web | id/ | 2021-09-09 | 5 | tutor_teacher_like | but u can give me a lot tickets???🥺🥺i need sm tutorss:((🙏🏻 |
| 52 | ios-web | id/ | 2025-12-14 | 1 | paywall_limits,unauthorized_charge_refund | Saldo saya terpotong gara gara aplikasi ini, padahal saya tidak pernah berlangganan, hati hati yang pake aplikasi ini nanti saldonya terpotong tiba tiba |
| 53 | ios-web | id/ | 2022-01-22 | 5 |  | 7TXAWS :) thank you |
| 54 | ios-web | id/ | 2025-08-21 | 1 | paywall_limits | gak bisa berenti berlangganan |
| 55 | ios-web | id/ | 2026-10-24 | 5 | helpful_homework | Sangat memabantu dan bisa untuk kelas berapapun |
| 56 | ios-web | id/ | 2026-10-22 | 5 | helpful_homework | sangat membantu |
| 57 | ios-web | id/ | 2026-10-21 | 5 | helpful_homework | It help a lot |
| 58 | ios-web | id/ | 2026-10-20 | 5 |  | Bagus sih tapi setiap disuruh check jawabannya malah di jawab ulang jadi tolong perbaiki |
| 59 | ios-web | id/ | 2026-10-18 | 5 |  | honestly this is worth it for studying multiplication  And the hardest ones! love thiss💗 |

### Gauth — Google Play tiếng Indonesia 1–2★ (300) (n=300)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | id/id | 2026-10-25 | 1 |  | sangat membantu |
| 1 | gp | id/id | 2026-10-25 | 1 | explanation_quality | jelek banget, penjelasannya susah |
| 2 | gp | id/id | 2026-10-25 | 1 | ads_marketing | gua gaakan download ni aplikasi! iklan gauth Mulu di setiap saat |
| 3 | gp | id/id | 2026-10-25 | 1 | slow_network_bugs,subject_language_coverage | pr gw 0 gara gara nih aplikasi,disuruh nerjemahin aksara Jawa doang belagu |
| 4 | gp | id/id | 2026-10-25 | 1 | ads_marketing | iklannya kebanyakan cok, muncul terus kayak koruptor |
| 5 | gp | id/id | 2026-10-24 | 1 | subject_language_coverage | AI TOLOL GK BISA BAHAS WHAT IF AMA SEJARAH ALTERNATIF KELAM DIKIT |
| 6 | gp | id/id | 2026-10-24 | 1 |  | kalo ditanya kadang² suka gk jelas jawabanya |
| 7 | gp | id/id | 2026-10-24 | 1 |  | BELLA Reva Oktavianti 🤘🥱🌺😈 |
| 8 | gp | id/id | 2026-10-24 | 1 | accuracy,ads_marketing,slow_network_bugs | kurang suka cara-caranya ngasal padahal dibuku udh dikasih tau pake cara apa, setiap ke pencet tombol balik/keluar ga bisa balik lagi ke chat yg baru saja di omongkan, jadi harus foto lagi baru ketemu setiap difoto ulang |
| 9 | gp | id/id | 2026-10-24 | 1 | explanation_quality | aplikasinya bikin pusing bgsatttt dasar kontollll asuuuuu yatimnn piatuu yg bikin ini aplikasi jembutttt |
| 10 | gp | id/id | 2026-10-23 | 1 | ads_marketing,ad_attacks_chatgpt | jelek, iklan nya ngejelekin ai lain wkwk, ga bawa gpt ga rame ya? jelek wuuuu |
| 11 | gp | id/id | 2026-10-23 | 1 | slow_network_bugs | loading file nya lama👎🏻👎🏻👎🏻👎🏻 |
| 12 | gp | id/id | 2026-10-23 | 1 |  | bagus dan mudah di fahami |
| 13 | gp | id/id | 2026-10-23 | 1 | accuracy | gua pake ini nilai gua jadi 40 cok |
| 14 | gp | id/id | 2026-10-23 | 1 | accuracy | penjelasan yg di kasih salah dan tidak berguna minta jawaban yang benar malah di kasih salah jadi aku kasih bintang satu 👎🏻👎🏻 |
| 16 | gp | id/id | 2026-10-23 | 1 | subject_language_coverage | kurang cepet jawabnya terus biasanya jadi bahasa Inggris sama jawa |
| 17 | gp | id/id | 2026-10-23 | 1 |  | aku minta banyak malah dikit contoh nya |
| 18 | gp | id/id | 2026-10-22 | 1 |  | susah di terjemahin dan susah bikin naik darah |
| 19 | gp | id/id | 2026-10-22 | 1 | misunderstands_prompt | mbut malah bikin makin susah cara nya ga sama terus malah kesana sini lot |
| 20 | gp | id/id | 2026-10-22 | 1 | slow_network_bugs | ngabisin waktu doang dh jwb doang lama bgt, klo d suru ngerjain tugas jwbn ny kmn' |
| 21 | gp | id/id | 2026-10-22 | 1 | ads_marketing | iklan lo ganggu banget ajg, sampah semua iklannya, apa-apa goath gauth goath gauth nyenyenye, GW GAK MAU DOWNLOAD! |
| 22 | gp | id/id | 2026-10-22 | 1 | paywall_limits,ads_marketing,slow_network_bugs | iklan terkait sangat lama sangat membuang waktu untuk ku, dan aplikasi ini tidak membuatku puas, dan desain nya tidak menarik |
| 23 | gp | id/id | 2026-10-22 | 1 | accuracy | jelek jawaban nya salah |
| 24 | gp | id/id | 2026-10-22 | 1 | subject_language_coverage | gua mau belajar kisi kisi soal TKA BAHASA Indonesia malah gak bisa buat di bagikan gitu padahal gua di bagiin sama guru gua di WA apa Gauth bisa ya MTK doang gak bisa mata pelajaran yg lain😭😭 |
| 25 | gp | id/id | 2026-10-22 | 1 |  | payah mengerti di suruh ringkas malah yang lain di kerjakan |
| 26 | gp | id/id | 2026-10-22 | 1 | accuracy | engk bngt aku mengerjakan pr di gauth salah semua cuma beberapa ya bener engk bngt aplikasi ini |
| 27 | gp | id/id | 2026-10-22 | 1 | refusal_moderation | karna cuma sa bilang maaf saya ngga ngerti yang nomor dua/tiga tapi malah balasannya /Maaf, saya tidak bisa terlibat dalam diskusi tentang topik ini. Mari kita jaga percakapan agar tetap positif dan sesuai. Jika Anda mem |
| 29 | gp | id/id | 2026-10-22 | 1 | ads_marketing,ad_attacks_chatgpt | iklannya merendahkan chat gpt 🤣🤣, gabisa naik kah? sampe sampe harus ngerendahin gpt 🤣🥱✌🏻 |
| 30 | gp | id/id | 2026-10-22 | 1 |  | kurang bermanfaat, karna lebih baik hitung di otak dari pada hitung dari aplikasi/ kalkulator |
| 32 | gp | id/id | 2026-10-22 | 1 | paywall_limits,unauthorized_charge_refund | ai pembodohan uang saya balikin |
| 33 | gp | id/id | 2026-10-22 | 1 |  | gauth nya bodoh |
| 36 | gp | id/id | 2026-10-21 | 1 |  | masa cuman soal teka-teki gak bisa aneh. harusnya 7 kotak malah 6 kotak kan kocak lebih bagus dola dari pada Gauth.😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿😿 |
| 37 | gp | id/id | 2026-10-21 | 1 | ads_marketing | IKLANNYA BERLEBIHAN DI YOUTUBE, TOLONG KURANGI.. TERIMA KASIH. |
| 38 | gp | id/id | 2026-10-21 | 1 | ui_feature_requests | kenapa ai ku nggak bisa ngomong plis tolong benerin |
| 41 | gp | id/id | 2026-10-21 | 1 | slow_network_bugs,cheating_dependency | saya sudah mendownload berkali-kali tapi tidak masuk ke dalam ponsel saya malas saya disuruh mengulang lagi |
| 42 | gp | id/id | 2026-10-21 | 1 | refusal_moderation | karna saya memberikan foto untuk diringkas katanya maaf belum bisa |
| 43 | gp | id/id | 2026-10-21 | 1 | ads_marketing | kayaknya nih aplikasi saudara gamewave yg gw kasih bintang 1 juga🤮🤮🤮,tapi juga iklan gamewave dan gauth nih sering bgt muncul |
| 44 | gp | id/id | 2026-10-21 | 1 | cheating_dependency | mals mengangapi |
| 45 | gp | id/id | 2026-10-20 | 1 | accuracy,ads_marketing | ai kuisnya tidak bisa di percaya jalan di kuisnya sering tertukar dan tidak akurat jangan download aplikasi ini cuman karena iklannya banyak berarti terpecaya lihat ulasan saya dan berhenti pakai aplikasi ini |
| 46 | gp | id/id | 2026-10-20 | 1 |  | sangat bisa di butuhkan saat sulit belajar |
| 47 | gp | id/id | 2026-10-20 | 1 |  | ai nya tolol bet dh katanya khusus belajar mlh bikin stres |
| 50 | gp | id/id | 2026-10-20 | 1 | slow_network_bugs | saya sudah menghapus penyimpanan data tetapi tidak bisa Di Download kasih bintang 1 😞😞😞😞😞😞😞😞 |
| 51 | gp | id/id | 2026-10-20 | 1 | misunderstands_prompt,explanation_quality | gak guna anjirr gak jelas gua Suruh ini tapi yg dia kasih jawaban nya nyeleneh mintak ringkasan tapi ringkasan nya nyeleneh |
| 52 | gp | id/id | 2026-10-20 | 1 | subject_language_coverage | gak ngerti bahasa inggris gaut nya |
| 53 | gp | id/id | 2026-10-20 | 1 | paywall_limits | Gauth? saya masih males pakai AI yang berbayar di kategori pendidikan,karena saya lebih suka AI gratis daripada bayar (males beli yang tidak penting biar hemat uang dan tidak menjadi miskin). |
| 54 | gp | id/id | 2026-10-20 | 1 |  | pembagian kebawah aja gak bisa |
| 55 | gp | id/id | 2026-10-20 | 1 | accuracy | aku mengirim soal tapi malah salah soalnya gimana sih ni aplikasi, benerin |
| 56 | gp | id/id | 2026-10-20 | 1 | explanation_quality | materi yg dibawakan slah di bandingkan penjelasan guru,bukanya bikin paham tapi bikin main bingung |
| 57 | gp | id/id | 2026-10-19 | 1 |  | saya baru aja beli poin nya kemaren, tapi sekarang langsung habis???? knp????? tanpa alasan apa apa lohhhhh |
| 60 | gp | id/id | 2026-10-19 | 1 | explanation_quality,unauthorized_charge_refund,ads_marketing | hahahahhaha jelek ga dijelasin masih lengkapan juga penjelasan dari Gemini hadeh iklannya scam nih |
| 61 | gp | id/id | 2026-10-19 | 1 | explanation_quality | saya masih bingung, saat memotret soal nya tidak ada jawaban, kenapa bisa seperti itu ya? |
| 62 | gp | id/id | 2026-10-19 | 1 |  | ga ngerti gauth mending mata ai lebih bagus dan mudah dingerti |
| 63 | gp | id/id | 2026-10-19 | 1 |  | katanya ai no 1 tapi mata burem gak beli kacamata |
| 64 | gp | id/id | 2026-10-19 | 1 |  | , sngat bagus penjelasannya bikin aku tertinggal |
| 66 | gp | id/id | 2026-10-19 | 1 |  | ai gak guna di tanya apa di jawab apa |
| 68 | gp | id/id | 2026-10-19 | 1 | ui_feature_requests | tidak membantu sama sekali, saya memakai aplikasi ini untuk mencari cara kerja matematika malah dpt nilai 64 |
| 70 | gp | id/id | 2026-10-19 | 1 |  | sangat tidak berguna |
| 73 | gp | id/id | 2026-10-18 | 1 | ads_marketing,ad_attacks_chatgpt,slow_network_bugs | iklan nya datang terus, dan juga bukan nya makin pinter malah makin tolol gw, hadehhhh gauth gauth udah mah iklan nya jelek jelekin ai lain lagi, chat gpt segitu bagus nya di jelekin jelekin sama ai baru terbit, iklan ny |
| 74 | gp | id/id | 2026-10-18 | 1 | paywall_limits | langgan bayar satu bulan gak seperti cici gratis |
| 76 | gp | id/id | 2026-10-18 | 1 |  | tra terlalu bagus aplikasi ni |
| 77 | gp | id/id | 2026-10-17 | 1 | paywall_limits,unauthorized_charge_refund | Gauth kembalikan uangku 98,790, pakai langsung tarik aja uang ku dari gopay tak minta izin |
| 79 | gp | id/id | 2026-10-16 | 1 | accuracy | dia gak bisa apa apa salah terus jawaban nya |
| 80 | gp | id/id | 2026-10-16 | 1 | slow_network_bugs | Jelek aplikasinya, banyak eror, jaringan buruk lah katanya. Padahal jaringan Wi-Fi saya bagus. |
| 81 | gp | id/id | 2026-10-16 | 1 | ads_marketing,ad_attacks_chatgpt,slow_network_bugs | bacot banget iklan lo. Sampai ngejelekin GPT lagi. |
| 83 | gp | id/id | 2026-10-16 | 1 |  | asli ni ai udah gw suruh ganti yang lain malah kek meta ai njink |
| 84 | gp | id/id | 2026-10-16 | 1 | paywall_limits,slow_network_bugs | aplikasi bosok,lagi nanya malah loding,udh ku tungguin 1 jam lebih ga jwb jwb.. |
| 85 | gp | id/id | 2026-10-16 | 1 | slow_network_bugs | pas gw ngirim foto ada kendala gauth tolol, padahal jaringan lancar |
| 86 | gp | id/id | 2026-10-16 | 1 | misunderstands_prompt,explanation_quality | apasih orang ngejawab ini malah ngejawab kesana,gajelas pokoknya jadi nilai ku makin anjlok huu,ga worth it. |
| 87 | gp | id/id | 2026-10-16 | 1 | accuracy,slow_network_bugs | apk jelek jangan di download, udh jawaban salah, jaringan tiba² ngeleg padahal lancar, aneh aneh |
| 89 | gp | id/id | 2026-10-15 | 1 |  | gaje banget gua foto yg mana di pilih nya yg mana gimana sih |
| 90 | gp | id/id | 2026-10-15 | 1 |  | soalnya gak tau caranya video |
| 91 | gp | id/id | 2026-10-15 | 1 | ui_feature_requests | GAK BGT, di suruh apa jawab apa, plis lebih bagusan chat gpt, dari pada ini, ai banyak ngomong, nyebelin |
| 92 | gp | id/id | 2026-10-15 | 1 |  | jelek jelek banget |
| 93 | gp | id/id | 2026-10-15 | 1 | slow_network_bugs | saya baru aja download eh gauth nya error ga jawab soal soal aku aku kesel loh respon nya itu lamaa banget mending saya pake chatgpt langsung terjawab Tampa menunggu saya kasih bintang satu karena saya nyesel download ap |
| 94 | gp | id/id | 2026-10-15 | 1 |  | sumpah gw udah potret soal udah gw pelajari juga e besok nya pas di kumpulin 40 asw |
| 96 | gp | id/id | 2026-10-14 | 1 |  | AI oon. Baca perintah aja gabisa jink😹🥺 |
| 97 | gp | id/id | 2026-10-14 | 1 | misunderstands_prompt | ainya out of context banget .disuruh dikurang malah dikali |
| 98 | gp | id/id | 2026-10-14 | 1 |  | nanya nya apa jawabnya apa🙄😏 |
| 99 | gp | id/id | 2026-10-14 | 1 | ads_marketing,slow_network_bugs | iklannya berisik bgtt di yutub ih, mana klu lama di pake jdi blank ai nya |
| 100 | gp | id/id | 2026-10-14 | 1 | ads_marketing | IKLANNYA MAKSA BANGET DOWNLOAD!!! GW UDAH TOLAK TETEP MAKSA!!! LO ITU APLIKASI PEMAKSA!!!!!! |
| 101 | gp | id/id | 2026-10-14 | 1 |  | jawaban nya tidak keluar |
| 102 | gp | id/id | 2026-10-14 | 1 | accuracy,ads_marketing | saya ga pake aplikasi ini, tapi saya mau iklan nya dihapus. karena saya liat salah satu iklan dari aplikasi ini menjatuhkan aplikasi lain. dan iklannya terlalu banyak. tolong dikurangin iklannya ya anj |
| 103 | gp | id/id | 2026-10-14 | 1 | slow_network_bugs | pas foto lagi tidak ada tanda kayek di foto pertama tolong di perbaiki segera sama pas mau ketik tapi tidak ada tanda ketik nya segera di tambah tanda ketik nya |
| 104 | gp | id/id | 2026-10-14 | 1 | ads_marketing,ad_attacks_chatgpt | promosi sewajarnya nya aja,ga harus nyindir chat gpt,baru terbit sok keras |
| 105 | gp | id/id | 2026-10-14 | 1 | ads_marketing | bisa beli iklan beli lah bot dan ranting apk mu sendiri, stop SPM iklan |
| 106 | gp | id/id | 2026-10-14 | 1 | explanation_quality | gak jelas pertanyaan nya gimana jawaban nya yang lain gak jelas |
| 107 | gp | id/id | 2026-10-14 | 1 | accuracy | karna dia jawabannya suka salah karna aku telusuri |
| 108 | gp | id/id | 2026-10-14 | 1 | ads_marketing | (cara ngasih bintang 0,5 gimana ya?) ini aplikasi ai iklannya ngeselin ada dimana-mana njir. di blokir masih aja muncul. udah cuma mau kritik itu aja. gue download aplikasi nya cuma mau marah soal itu |
| 109 | gp | id/id | 2026-10-14 | 1 | accuracy,misunderstands_prompt,explanation_quality,ads_marketing,ui_feature_requests | Kecewa berat, jawabannya ngawur* Jujur aplikasi makin kesini makin ngaco. Dulu lumayan ngebantu, sekarang jawaban banyak yang gak sesuai soal. Ditanya matematika malah jawabannya ngasal, langkah-langkahnya salah semua. F |
| 110 | gp | id/id | 2026-10-13 | 1 |  | aplikasi gk jelas |
| 111 | gp | id/id | 2026-10-13 | 1 |  | ga bagus ga benar sama guru sih |
| 112 | gp | id/id | 2026-10-13 | 1 |  | ngebandingin ai lainnya kaya chat gpt |
| 113 | gp | id/id | 2026-10-13 | 1 |  | burikkk ai nya gaje |
| 115 | gp | id/id | 2026-10-13 | 1 | explanation_quality | aplikasi gajelas di foto foto berkali kali tetep aja jawabannya gak muncul |
| 116 | gp | id/id | 2026-10-13 | 1 |  | aku suka aplikasi ini karena bisa membantu aku belajar |
| 117 | gp | id/id | 2026-10-13 | 1 |  | jawaban yang di berikan sangat tepat dan penjelasan nya sangat mudah |
| 118 | gp | id/id | 2026-10-13 | 1 |  | gak medeng nk di takoni jawaban |
| 119 | gp | id/id | 2026-10-13 | 1 | no_history_memory | susah banget cara nya kalau kepencet out dia GK nyimpen jadi harus hati-hati ini yg bikin aku males pake dia katanya pendidikan no. satu ternyata fitur nya yg no. satu (dari bawah 😂) |
| 121 | gp | id/id | 2026-10-13 | 1 | accuracy | kak bagaimana bisa jawaban nya salah dan caranya salah padahal saat tanya google bisa dapat jawaban yang benar |
| 122 | gp | id/id | 2026-10-13 | 1 | subject_language_coverage | aplikasinya gak bisa pelajaran bahasa Inggris |
| 123 | gp | id/id | 2026-10-13 | 1 | ui_feature_requests | ia nya bagus kok sangking Bagusnya kita ketipu siapa yg ngomong IA no 1 malahan IA burik gini tolol |
| 124 | gp | id/id | 2026-10-13 | 1 |  | ga bisa membantu |
| 126 | gp | id/id | 2026-10-13 | 1 | ads_marketing | iklan lu dimana mana ada jadinya bukannya tertarik malah muak |
| 127 | gp | id/id | 2026-10-13 | 1 | accuracy,explanation_quality | JELEK! SAYA KESAL BGT SETIAP SAYA TANYA "coba koreksi" JAWABANNYA SALAH DAN BERUBAH TERUS! AI TERJELEK! GA BIKIN SAYA PINTAR! MENDING SAYA PAKAI GOOGLE! ai jelek, gaguna. SAYA GATERIMA PERMINTAAN MAAF, SAYA HANYA MINTA B |
| 128 | gp | id/id | 2026-10-12 | 1 | unauthorized_charge_refund | saldo dana saya terpotong 98k setelah menggunakan aplikasi ini! |
| 129 | gp | id/id | 2026-10-12 | 1 |  | tidak bisa ke word |
| 131 | gp | id/id | 2026-10-12 | 1 | explanation_quality,ads_marketing | iklan ga jelas masa aku nonton 335 dtk |
| 132 | gp | id/id | 2026-10-12 | 1 |  | aplikasi overclaim, kebanyakan Marketing. hasil nihil, lebih cocok disebut kalkulator berjalan |
| 133 | gp | id/id | 2026-10-12 | 1 | accuracy | semua nya salah |
| 134 | gp | id/id | 2026-10-12 | 1 | explanation_quality,ads_marketing,ad_attacks_chatgpt,slow_network_bugs | gajelas bagusan chatgpt,gua lagi nonton yt tiba" iklan (gauth) lama bangt |
| 135 | gp | id/id | 2026-10-12 | 1 |  | kenapa fitur nya ga bisa dipake semua? |
| 136 | gp | id/id | 2026-10-12 | 1 | ads_marketing | kebanyakkan iklan 😂😂 |
| 139 | gp | id/id | 2026-10-12 | 1 |  | ai nya aneh disuruh jawab 2 malah jawab 1 padahal udah di jarak angkanya👹🫩🫩👹👹 |
| 140 | gp | id/id | 2026-10-12 | 1 | slow_network_bugs | dia tidak menggasih tau jawaban yg benar tolong perbaiki lagi |
| 141 | gp | id/id | 2026-10-12 | 1 | accuracy | jelek pembahasan tidak berlanjut dingin benar benar seperti robot bahkan pada penggunaan pertama langsung salah dua kali |
| 142 | gp | id/id | 2026-10-12 | 1 | explanation_quality | ga jelas penjelasannya mending pakai dola lebih mudah di pahami padahal katanya bagus padahal tidak sama sekali sebaiknya jangan di download |
| 143 | gp | id/id | 2026-10-12 | 1 |  | aplikasi Tidak Bagus |
| 144 | gp | id/id | 2026-10-11 | 1 | misunderstands_prompt | bikin kesal ini ai ga sesuai ama soal ama jawaban rumus dan caranya |
| 145 | gp | id/id | 2026-10-11 | 1 | ads_marketing | selalu muncul di setiap iklan sampai muak |
| 146 | gp | id/id | 2026-10-11 | 1 | slow_network_bugs | Lelet!, Mana pas saya nanya sesuatu malah hilang arah. |
| 147 | gp | id/id | 2026-10-11 | 1 | explanation_quality | jawabannya ga jelas,penjelasannya pun ga jelas. pusing nyesel download tapi ternyata aplikasinya berantakan. |
| 148 | gp | id/id | 2026-10-11 | 1 |  | ai busyuq, msi bnyk yg harus di perbaikin, gak like bngt, BAGUSAN QWEN. |
| 149 | gp | id/id | 2026-10-11 | 1 | ads_marketing | aplikasi kuno, iklan nya dmna dmna. |
| 151 | gp | id/id | 2026-10-24 | 2 |  | lebih luas penjabaran |
| 153 | gp | id/id | 2026-10-24 | 2 | explanation_quality,ads_marketing | di iklan kyk Ai paling bagus eh nyatanya b aja.. penjelasan nya kureng bukannya makin paham malah bikin bingung |
| 154 | gp | id/id | 2026-10-23 | 2 | slow_network_bugs | ini ber guna tapi menistal nya lama |
| 156 | gp | id/id | 2026-10-22 | 2 |  | biasa saja good seperti ai lain nya |
| 157 | gp | id/id | 2026-10-20 | 2 |  | ai nya ga tau soal tentang konversi suhu,dan ga bisa mengurutkan jawaban dan soal dengan benar 🙏🙏. |
| 158 | gp | id/id | 2026-10-20 | 2 |  | kurang bagus dan dia susah banget untuk memenuhi kebutuhan saya ketika nanya |
| 159 | gp | id/id | 2026-10-20 | 2 | slow_network_bugs,refusal_moderation | pertama make sih bagus, tapi pas akhir akhir ini agak kecewa sih, soalnya agak lemot, aku Ampe capek ngirim ngirim foto Mulu berkali kali tapi malah jawab "Maaf, saya tidak bisa terlibat dalam diskusi tentang topik ini"  |
| 160 | gp | id/id | 2026-10-20 | 2 | subject_language_coverage | aku ingin mencoba belajar bahasa Inggris tapi ai nya ga bisa menyelesaikan sangat BURUK!! 👎👎 |
| 161 | gp | id/id | 2026-10-20 | 2 | misunderstands_prompt | selalu tidak sesuai jawaban |
| 162 | gp | id/id | 2026-10-20 | 2 | accuracy | jelek,aku pakai ini nilai 40 |
| 163 | gp | id/id | 2026-10-19 | 2 | slow_network_bugs | nunggu lama!! tolong diperbaiki |
| 164 | gp | id/id | 2026-10-19 | 2 |  | ditanya nya ini dijawab nya ini |
| 165 | gp | id/id | 2026-10-19 | 2 |  | aplikasi ini membantu buat belajar |
| 166 | gp | id/id | 2026-10-18 | 2 | explanation_quality | katanya ai bikin orang pintar kok pas aku suruh ini gimana caranya cuma kasih caranya aja sama jawabannya gak tahap tahap itu lah apalah emang sampah nih ai |
| 167 | gp | id/id | 2026-10-18 | 2 |  | .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... .... ....  |
| 168 | gp | id/id | 2026-10-18 | 2 |  | baru coba pakai |
| 170 | gp | id/id | 2026-10-16 | 2 | accuracy | jujur gak terlalu suka sama aplikasinya, soalnya kalau kita tanya soal tugas itu aku jadi gak paham. terus jawabannya itu kadang salah, padahal aku tanya dia udah jelas banget. |
| 171 | gp | id/id | 2026-10-16 | 2 | ui_feature_requests | Baru masuk sudah disambut tema terang yang bikin mata sakit, saranku tambahin tema gelap, udah itu aja, aku nggak tahu apakah AI-nya bagus atau tidak, aku belum selesai uji coba dan mataku sudah tidak nyaman, jadi bintan |
| 173 | gp | id/id | 2026-10-16 | 2 | accuracy | masih ada yang salah |
| 175 | gp | id/id | 2026-10-15 | 2 |  | ga ngerti penjelasannya |
| 177 | gp | id/id | 2026-10-15 | 2 | misunderstands_prompt,slow_network_bugs,subject_language_coverage | ni ai goblokk bngt anjrr!! suka error, trs ditanya apa jawabnya apa. kan aku kirimin contoh soal b.inggris, trs suruh bikinin latian soal yg kayak gitu, masa dia ga paham konteksnya. malah dikirim soal b.indo. apa ga emo |
| 178 | gp | id/id | 2026-10-15 | 2 |  | jelek gak berguna |
| 179 | gp | id/id | 2026-10-14 | 2 | accuracy,slow_network_bugs | lemot tulisannya jaringan bermasalah. habis itu di buku di suruh jawab dua malah dijawab 1 doang |
| 181 | gp | id/id | 2026-10-14 | 2 | slow_network_bugs | lumayan tapi agak sedikit lemot |
| 182 | gp | id/id | 2026-10-13 | 2 | accuracy | bagus aku sih tapi masalah nya adalah dia kasih jawaban yg salah aku buat ulang-ulang kali baru kasih jawaban yg benar' |
| 183 | gp | id/id | 2026-10-12 | 2 |  | gauth ini sangat bagus dan bermanfaat untuk mengejar kan tugas sekolah |
| 184 | gp | id/id | 2026-10-12 | 2 | explanation_quality | jawabnya kagak jelas |
| 185 | gp | id/id | 2026-10-11 | 2 | slow_network_bugs | padahal wifi ku lancar tapi kok masih ada koneksi tidak stabil saat mengirim soal, gk jelas, muak banget tiap mau tanya harus coba lagi terus |
| 187 | gp | id/id | 2026-10-10 | 2 | slow_network_bugs | padahal wifi GK ngelag tapi di sini lama banget kerjanya |
| 188 | gp | id/id | 2026-10-10 | 2 |  | ku harap Gauth bisa memindai QR code dengan baik,penjelasannya yang lebih jelas dan memberi jawaban dengan cepat |
| 189 | gp | id/id | 2026-10-09 | 2 |  | iyaa Yo btp ll ,,zfr DC cb, |
| 190 | gp | id/id | 2026-10-09 | 2 |  | memang bagus untuk belajar , sayang nya dia gak bisa di ajak ngobrol bareng sedangkan bagi ku belajar itu lebih seru nya bisa di ajak ngobrol seperti Dola maaf ya |
| 191 | gp | id/id | 2026-10-09 | 2 |  | aku nanya ini di jawab yang lain , harusnya sesuai teks nya lah jawabannya ini malah yang lain jawabannya |
| 192 | gp | id/id | 2026-10-09 | 2 | ads_marketing | iklan nya terlalu mengganggu |
| 193 | gp | id/id | 2026-10-08 | 2 | slow_network_bugs | plis jangan teror pas lagi ngedit |
| 194 | gp | id/id | 2026-10-08 | 2 | misunderstands_prompt | jawaban nya berbeda beda, tidak sesuai |
| 195 | gp | id/id | 2026-10-08 | 2 |  | kenapa saat ingin ditutup tidak bisa ? |
| 197 | gp | id/id | 2026-10-08 | 2 | ads_marketing,slow_network_bugs | iklannya eror trus, kesel anjr, overall aplikasi nya tetep bagus, perbaiki iklan nya aja. |
| 198 | gp | id/id | 2026-10-08 | 2 | ads_marketing | selalu muncul di iklan, aku tidak suka |
| 199 | gp | id/id | 2026-10-07 | 2 | accuracy | anehh banget anjirr ngaco semua jawaban nya, sumpah ga boong.. |
| 201 | gp | id/id | 2026-10-07 | 2 |  | sangat bagus bgt sih menurut ku yaww |
| 202 | gp | id/id | 2026-10-07 | 2 | ui_feature_requests | gua kecewa dulu gauth ini bisa ngejelasin dengan berbicara sekarang hanya melalui tulisan doang padahal gua ngandelin gauth banget |
| 203 | gp | id/id | 2026-10-07 | 2 | accuracy | ai nya gak guna banget, masa pertanyaan nya 2x + y = dan x - y = 3, lalu aku jawab c x= 3 dan dibilang salah dan jawabannya d x=4 lalu dikasih pembahasannya dan jawabannya adalah x=3 loh! |
| 204 | gp | id/id | 2026-10-07 | 2 | explanation_quality | kurang jelas aneh bgt menurut ku |
| 206 | gp | id/id | 2026-10-07 | 2 | ad_attacks_chatgpt,slow_network_bugs | ini AI gaa bisaa ngebantu, masaa gua suruh bikin kuiss aja nglag" dari apknya padahal gua mau ulangan tinggal bikin kuiss doang ga recommended mending make chat gpt |
| 207 | gp | id/id | 2026-10-07 | 2 |  | lebih di perbaiki |
| 208 | gp | id/id | 2026-10-07 | 2 |  | sangat membantu |
| 209 | gp | id/id | 2026-10-07 | 2 | accuracy | sayakan ceritanya kemarin mengerjakan tugas lewat gaut tapi kok salah semua,perlu ditanyakan! |
| 211 | gp | id/id | 2026-10-07 | 2 | ads_marketing | iklan lu ganggu |
| 212 | gp | id/id | 2026-10-06 | 2 | accuracy,paywall_limits,ads_marketing,ad_attacks_chatgpt,slow_network_bugs | buat yang mau download, jujur ini aplikasinya masih butuh banyak upgrade jawab soal yg dikasih masih banyak salah jawabannya berubah ubah jujur kecewa karena ternyata aplikasinya tidak sebagus yang dijelaskan diiklan kal |
| 213 | gp | id/id | 2026-10-06 | 2 |  | aneh beda sama yg saya kirim jawaban nya |
| 214 | gp | id/id | 2026-10-06 | 2 |  | EZEZZZZZZZZZZZZZ |
| 215 | gp | id/id | 2026-10-06 | 2 | explanation_quality | kurang jelas rangkuman kurang ditai |
| 216 | gp | id/id | 2026-10-06 | 2 |  | jawaban yang dikasih suka nyasar kemana-mana |
| 217 | gp | id/id | 2026-10-05 | 2 | explanation_quality,paywall_limits | jjr aja ai nya nyebelin bgt?,knp nyebelin, karna setiap kali aku foto in tugasnya selalu dia bilang kualitas gambarnya ga jelas padahal itu udh keliatan bgt loh..,dan gra" itu jadi buang buang waktu??!! |
| 219 | gp | id/id | 2026-10-05 | 2 |  | terkadang jawabannya kurang meyakinkan |
| 220 | gp | id/id | 2026-10-04 | 2 | explanation_quality,no_history_memory,cheating_dependency,ui_feature_requests | gak dijelasin proses mya, aku udah bilang kalau aku gak bisa melakukan pembagian,tapi pas dijelasin dia malah suruh aku buat menggunakan pembagian,Ya, aku tau kalau aku bodoh dalam pembagian, dalam matematika, tapi, aku  |
| 221 | gp | id/id | 2026-10-04 | 2 | explanation_quality | ini pendapat saya, ai ini tuh ga fokus ke cara nyelesain soalnya, ga dikasih langkah-langkah, terus langsung di kasih jawaban. |
| 222 | gp | id/id | 2026-10-04 | 2 |  | gk enak sedikit |
| 223 | gp | id/id | 2026-10-04 | 2 | accuracy | jalan nya salah terus |
| 225 | gp | id/id | 2026-10-02 | 2 |  | alasan ku kasih bintang dua karena soal penurunan berbeda sama ai lainnya |
| 229 | gp | id/id | 2026-09-30 | 2 | ads_marketing | memang bagus tapi MB nya besar tapi ada iklan |
| 230 | gp | id/id | 2026-09-30 | 2 |  | emang membantu bangat |
| 231 | gp | id/id | 2026-09-30 | 2 |  | kenapa harus difoto satu satu |
| 233 | gp | id/id | 2026-09-29 | 2 |  | sangat bagus dan cocok untuk pelajar👀 |
| 234 | gp | id/id | 2026-09-29 | 2 |  | kayaknya kayak Mananta aku minta nomor 7 soal aku itu diperbaiki sama nomor 8 dan 9 diperbaiki puisi buat yang sama aku kekasih naik bintang 2 karena kurang memperhatikan soal dan jawaban |
| 235 | gp | id/id | 2026-09-27 | 2 | misunderstands_prompt | nyawit bgt sial, gw nanya apa jawab apa |
| 236 | gp | id/id | 2026-09-27 | 2 | ads_marketing,slow_network_bugs | Gak bakal gua donload lagi ni ai, katanya di sosmed bisa bikin soal ujian cuma dengan kirim dokumen |
| 237 | gp | id/id | 2026-09-27 | 2 | accuracy | untuk awal sih bagus, cm makin kesini makin ngawur |
| 238 | gp | id/id | 2026-09-27 | 2 |  | 2 bintang aja karna blm coba bgus ini atau dolla |
| 239 | gp | id/id | 2026-09-26 | 2 |  | aku pake gauth malah jadi nilai MTK aku, jadi 40 |
| 240 | gp | id/id | 2026-09-25 | 2 | ads_marketing,slow_network_bugs,ui_feature_requests | "saya bodoh karena temenan-----" sumpah Demi apa iklannya annoying banget, mana suaranya kenceng banget lagi |
| 242 | gp | id/id | 2026-09-24 | 2 | explanation_quality | memang membantu tapi bikin saya pusing muak |
| 243 | gp | id/id | 2026-09-23 | 2 |  | gauth udah ngehipnotis orang |
| 244 | gp | id/id | 2026-09-23 | 2 |  | kurang lengkap. |
| 246 | gp | id/id | 2026-09-22 | 2 |  | aku sedikit jadi faham |
| 247 | gp | id/id | 2026-09-22 | 2 | paywall_limits,ads_marketing | sebenarnya apk ini membantu tapi awal dari iklan ada yg bilang ga berbayar eh malah 3 pakai langsung bayar sihh |
| 248 | gp | id/id | 2026-09-22 | 2 |  | beberapa pertanyaan mlah gauth nya ga bisa jawab, trs klo dikasih pertanyaan jawabannya ga konsisten, |
| 249 | gp | id/id | 2026-09-21 | 2 | slow_network_bugs | lumayan tapi, JARINGAN GW BAGUS COK, MALAH DIKATA GA ADA WIFI ATAUPUN DATA YANG HIDUP |
| 250 | gp | id/id | 2026-09-21 | 2 |  | gaada beranda untuk yg kuis dll |
| 251 | gp | id/id | 2026-09-20 | 2 |  | kenapa saya tidak bisa mendownload nya? |
| 252 | gp | id/id | 2026-09-20 | 2 | accuracy,explanation_quality,slow_network_bugs,ui_feature_requests | aplikasinya bagus, tapi saya pusing jawabannya berubah rubah, mana saya dapat nilai kecil pula banyak yang salah, tolong di perbaiki lagi |
| 253 | gp | id/id | 2026-09-20 | 2 | misunderstands_prompt,paywall_limits,slow_network_bugs | jawaban tidak sesuai,soal dan jawaban tidak sama, lama menjawab aku tunggu 1 jam gak selesai selesai, susah di pelajari, lemot padahal wifi ku lancar tidak sesuai yang di bilang |
| 254 | gp | id/id | 2026-09-19 | 2 | subject_language_coverage | kalo bisa di tambah pelajaran bahasa dan pelajaran kayak tentang islami |
| 255 | gp | id/id | 2026-09-18 | 2 | slow_network_bugs,no_history_memory | loading lama foto gak bisa disimpan |
| 256 | gp | id/id | 2026-09-18 | 2 |  | sangat cocok untuk belajar |
| 257 | gp | id/id | 2026-09-18 | 2 |  | aplikasinya bagus |
| 258 | gp | id/id | 2026-09-17 | 2 |  | agak susah di kendalikan |
| 259 | gp | id/id | 2026-09-15 | 2 | accuracy | mtk emg bsa tpi yng lain salah semua msa gw yang jelasin aneh |
| 260 | gp | id/id | 2026-09-14 | 2 | ui_feature_requests | gouth aku beda leh, padahal aplikasi ini tuh saran dr temen. aku nyoba tuh waktu di beranda cuman ada kamera doang, atleast bener bener langsung di kamera ga ada opsi dan ga ada tanda kbali, sdgkan di temenku ada beberap |
| 263 | gp | id/id | 2026-09-13 | 2 | no_history_memory | history chat tidak ada dan tidak dapat dibuka |
| 264 | gp | id/id | 2026-09-13 | 2 | accuracy | jawabannya ngaco, salah |
| 266 | gp | id/id | 2026-09-11 | 2 | paywall_limits | aplikasi berbayar atas uji coba ny padahal uji coba lah yg paling penting 😡😒😠🙄 |
| 268 | gp | id/id | 2026-09-08 | 2 | slow_network_bugs | lama bgt ngejawab nya |
| 270 | gp | id/id | 2026-08-31 | 2 | paywall_limits | aplikasi Nini sangat bagus tapi kita tidak dapat membayar ya jika tidak ada orang tua yg. mengisinya |
| 271 | gp | id/id | 2026-08-30 | 2 |  | karna terlalu sulit |
| 272 | gp | id/id | 2026-08-29 | 2 |  | ʙᴀɢᴜs ᴛᴀᴘɪ........ |
| 273 | gp | id/id | 2026-08-25 | 2 |  | JELEK,aku kerjakan pr aku tapi malah menurun semua nilaiku! |
| 274 | gp | id/id | 2026-08-23 | 2 | accuracy,ui_feature_requests | lumayan, tapi gak bisa kasih gambar, sama itu agak meragukan jawabannya (matematika) |
| 275 | gp | id/id | 2026-08-22 | 2 | slow_network_bugs,no_history_memory | apknya bagus tetapi lebih bagus lagi memiliki fitur penyimpanan percakapan sebelumnya, kemarin saya sangat seru belajar di Gauth tetapi tidak memiliki fitur simpan percakapan saat saya kembali lagi ke apknya. Itu yang me |
| 276 | gp | id/id | 2026-08-10 | 2 | slow_network_bugs,cheating_dependency,ui_feature_requests | bagus sih ada penjelasan nya, tapi sayang gak ada rekaman suara nya jadi pas lagi capek mau ngetik malas deh😞 |
| 277 | gp | id/id | 2026-07-31 | 2 | explanation_quality | kurang jelas tidak pala dapat dipahami |
| 278 | gp | id/id | 2026-07-30 | 2 | paywall_limits | itu hanya cukup keren kalau hanya pakai gauth x pro namun saya engk bisa untuk menyalakan senter berhubung saya tab |
| 280 | gp | id/id | 2026-07-17 | 2 | explanation_quality | lumayan mebantu tpi sangat lambat menjawab saat bertanya artinya atau meminta penjelasan, ternyata penjelasannya kurang mudah dipahami dan kurang lengkap |
| 281 | gp | id/id | 2026-05-30 | 2 |  | bisa membantu belaja, tapi agak kurang tepat |
| 283 | gp | id/id | 2026-05-24 | 2 | paywall_limits | aku menggunakan aplikasi ini kurang bijak makanya disuruh bayar |
| 284 | gp | id/id | 2026-05-08 | 2 |  | sangat membantu belajar |
| 285 | gp | id/id | 2026-05-06 | 2 |  | luarbiasa,bermanfaat |
| 286 | gp | id/id | 2026-05-05 | 2 | accuracy,slow_network_bugs | sangat membantu dan sangat sekali ada bug dan kesalahan sistem di dalam ai |
| 287 | gp | id/id | 2026-04-22 | 2 | misunderstands_prompt,explanation_quality | bikin pusing harus ditingkatkan kembali tanyanya apa jawabnya apa |
| 288 | gp | id/id | 2026-04-11 | 2 | paywall_limits | bagus sihhh tapi d bayar |
| 289 | gp | id/id | 2026-03-13 | 2 |  | sangat menyenanakan |
| 290 | gp | id/id | 2026-03-12 | 2 | paywall_limits,ads_marketing | apaan katanya aplikasi "gratis" gak berbayar buktinya saya baru masuk udah disuruh bayar mending pake youtube ajaa deh atau Meta AI yg ada di WhatsApp 😒😒kecewa😑 |
| 292 | gp | id/id | 2026-02-14 | 2 |  | hanya satu pertanyaan yg dapat di jawab & jawabnya itu satu satu jadi susah |
| 293 | gp | id/id | 2026-02-11 | 2 | paywall_limits | suka, tapi harus bayarrr |
| 294 | gp | id/id | 2026-02-10 | 2 | paywall_limits | ini harus bayar ya saya jadi kurang suka soalnya kata ini gratis tapi harus bayar 😡 |
| 295 | gp | id/id | 2026-02-03 | 2 |  | tidak terlalu jelass |
| 296 | gp | id/id | 2026-02-03 | 2 |  | menurut saya ini penting karena bisa tahu pertanyaan PR |
| 297 | gp | id/id | 2026-01-24 | 2 |  | bagus,dan cept buat tugas |
| 298 | gp | id/id | 2026-01-17 | 2 |  | sangat bagusss!! |
| 299 | gp | id/id | 2026-01-12 | 2 | paywall_limits | knpa harus ada Gauth plusnya jadi ribet dan harus bayar juga😡 |

### Gauth — Google Play tiếng Indonesia 3★ (150, ≥25 ký tự) (n=150)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | id/id | 2026-10-24 | 3 | explanation_quality | jujurly bagus sih tapi aku yang suka singkat² gitu jadinya aku pusing tulisan nya yang panjangg banget😭 |
| 1 | gp | id/id | 2026-10-24 | 3 | ads_marketing,slow_network_bugs | aplikasinya bagus cukup membantu juga tapi yang aku nggak suka itu ketika aku buka YouTube terus ketemu iklan gaut terus padahal biasanya kalau aplikasi lain itu kalau dibuka udah didownload itu pasti nggak muncul iklann |
| 3 | gp | id/id | 2026-10-24 | 3 | accuracy,subject_language_coverage | iseng ngerjain tugas b inggris pake apk ini siapa tau bener soalnya banyak juga yang rekomendasiin eh soal 20 salah 6 |
| 4 | gp | id/id | 2026-10-23 | 3 | explanation_quality | kurng bisa di pahami, penjelasannya bertele-tele |
| 7 | gp | id/id | 2026-10-23 | 3 | subject_language_coverage | menurut saya gauth ini menyenankan tetapi kurangmata pelajaran nya |
| 9 | gp | id/id | 2026-10-22 | 3 | accuracy,slow_network_bugs | Bagus ya untuk saya yang gak masih gak ngerti apa yang dijelasin guru walaupun agak lama buat memahaminya tapi kurangnya Ai nya sering sekali salah baca angka padahal udah sangat jelas dan besar tulisannya dan itu bikin  |
| 11 | gp | id/id | 2026-10-21 | 3 |  | bagus si, cuma pengerjaan nya kurang |
| 12 | gp | id/id | 2026-10-20 | 3 | accuracy | kadang jawabannya benar kadang salah |
| 16 | gp | id/id | 2026-10-20 | 3 |  | ini bagus tapi agak kurang sih |
| 17 | gp | id/id | 2026-10-20 | 3 |  | sangat membantu dan bermanfaat |
| 19 | gp | id/id | 2026-10-19 | 3 | accuracy,slow_network_bugs | bagus sih bagus tapi jangan sampe halusinasi lagi |
| 20 | gp | id/id | 2026-10-19 | 3 |  | semoga mendapat nilai 100 |
| 23 | gp | id/id | 2026-10-18 | 3 | explanation_quality | berguna sih tapi buat yg MTK rada bingung |
| 24 | gp | id/id | 2026-10-18 | 3 |  | lumayan lah ya bisa jawabb |
| 25 | gp | id/id | 2026-10-18 | 3 | ui_feature_requests | mohon maaf mengangu waktunya saya mau menyampaikan tolong aplikasi gauth udah bagus tapi getaran/ Vibrate di hilang kan / di kasih on off untuk getaran/ Vibrate terimakasih |
| 28 | gp | id/id | 2026-10-18 | 3 | subject_language_coverage,ui_feature_requests | BAGUS, tapi pas pelajaran BTQ huruf Arab nya kecil banget |
| 29 | gp | id/id | 2026-10-18 | 3 |  | harus di request dulu baru betul jawabannya |
| 30 | gp | id/id | 2026-10-18 | 3 |  | bagus sebenarnya aplikasinya, cuman mungkin ada sedikit kekurangan dalam menjelaskan. jadi kasih bintang 3 |
| 33 | gp | id/id | 2026-10-17 | 3 |  | tidak terlalu bagus tapi oke |
| 34 | gp | id/id | 2026-10-17 | 3 | slow_network_bugs | aplikasi yah itu sii bagus tapi kok lama banget load nya kalo nak foto padahal udah make wifi loo jadi aku kasih bintang 3 dulu 👏 |
| 35 | gp | id/id | 2026-10-16 | 3 | accuracy | banyak lah permasalahannya susah gw jelasin |
| 36 | gp | id/id | 2026-10-16 | 3 | slow_network_bugs | aplikasinya bagus. cuman, kenapa ai nya kayak kurang merhatiin soalnya gitu. aku kemaren nulisin jawaban ai ini. dari 5 soal yang bener cuma 3.kalo bisa, lebih di tingkatkan lagi kafokusannya. itu aja. |
| 38 | gp | id/id | 2026-10-16 | 3 | misunderstands_prompt,slow_network_bugs | agak ngeleg ya dan tidak sesuai |
| 40 | gp | id/id | 2026-10-16 | 3 |  | nggak paham bikin nya kita |
| 43 | gp | id/id | 2026-10-16 | 3 | accuracy,paywall_limits | kadang jawabannya ngasal dia bilang jawab b tapi tiba-tiba di hasilnya jadi a, terus pas minta di jelasin ngejelasinnya cuma setengah setengah katanya aplikasi buat belajar tapi pas di suruh ngejelasin cuma dikit, dan ka |
| 44 | gp | id/id | 2026-10-15 | 3 | explanation_quality | ini ai nya agak gak jelas, gw minta ini dikasih ono emng gak ada buat, masing² tingkat sekolah apa gw masih SMP kelas 1 make ini puyer cok |
| 45 | gp | id/id | 2026-10-15 | 3 | accuracy,ui_feature_requests | Bagus tapi keteika membuat soal matematika ada hasil yang di dobel contohnya ( jawab A dan B sama) ketika telan salah satu malah salah |
| 46 | gp | id/id | 2026-10-15 | 3 | accuracy | ini kenapa gaut gua berubah jadi bahasa thailand jirr aku barusan buka gaut tiba-tiba jadi bahasa thailand cukkk rusak nih AI jirr |
| 48 | gp | id/id | 2026-10-14 | 3 | accuracy | malah jadi di nilai 60 doang😠 |
| 54 | gp | id/id | 2026-10-11 | 3 | refusal_moderation | bagus ai nya, dan penjelasan nya gampang dimengerti. Namun kenapa dikit² bilang "Maaf, saya tidak bisa terlibat dalam diskusi tentang topik ini. Mari kita jaga percakapan agar tetap positif dan sesuai. Jika Anda memiliki |
| 56 | gp | id/id | 2026-10-11 | 3 | slow_network_bugs | jawabannya memang benar tapi semenjak download gauth hp ku jdi ngeleg, lalot |
| 57 | gp | id/id | 2026-10-11 | 3 | accuracy | gara gara ai ini aku dapat nilai 30 jirr😞💔 |
| 58 | gp | id/id | 2026-10-11 | 3 |  | emang bagus tapi saat disuruh jelaskan 2x2 malah dijawab 4 dia ai ajak belajar atau emang noob |
| 64 | gp | id/id | 2026-10-08 | 3 |  | masih kurang mengerti jawabannya |
| 65 | gp | id/id | 2026-10-08 | 3 | ads_marketing | ngebantu, tp iklan ny yg di tampilin di apk lain kok gabisa aku skip y? |
| 66 | gp | id/id | 2026-10-08 | 3 |  | jawabannya walaupun banyak tapi jawaban tersebut sangat tepat/detail sekali |
| 67 | gp | id/id | 2026-10-08 | 3 |  | tidak menjelaskan dengan baik dan jelas |
| 68 | gp | id/id | 2026-10-08 | 3 |  | sangat mudah dan gampang di pahamin |
| 69 | gp | id/id | 2026-10-08 | 3 |  | hmm.. lumayan membantu beda dari apk ai lainnya |
| 70 | gp | id/id | 2026-10-08 | 3 | ads_marketing,slow_network_bugs | WEEE JANGAN MUNCUL LAGI DI SETIAP IKLAN KU. |
| 73 | gp | id/id | 2026-10-07 | 3 |  | iogituk id g my Ngk mnt ni hp TK bc Ng jg ku go go ym di dâl of jg jg Jo teri o Ok BBC kn CV jnkituridjijjo GK h di u lah BK hd hmm u ini LG di of CHINA yn Ionawr iron ŷj di hp GK tau kalo mau u |
| 74 | gp | id/id | 2026-10-07 | 3 | ads_marketing | ternyata Biasa aja, iklan nya banyak bgt....mana konyol konyol pula....tp ternyata biasa aja |
| 75 | gp | id/id | 2026-10-06 | 3 | explanation_quality,slow_network_bugs | tidak jelas karena saat mengerjakan quiz jaringan nya ilang terus padahal adek dan ibu saya tidak |
| 77 | gp | id/id | 2026-10-06 | 3 | accuracy,misunderstands_prompt | banyak jawaban salah, tidak sesuai aturan pengerjaan.. |
| 78 | gp | id/id | 2026-10-06 | 3 |  | smaa seperti Dola tinggal minta penjelasan kalau dola |
| 79 | gp | id/id | 2026-10-06 | 3 | slow_network_bugs | agak ngeleg tolong diperbaiki dong karna pas saya fotokan soalnya gak ada soalnya |
| 82 | gp | id/id | 2026-10-06 | 3 | ad_attacks_chatgpt,no_history_memory | ga ada bedanya sama chatgpt kalo di kasih instruksi. bedanya yang ini obrolan nya ga bisa disimpen |
| 83 | gp | id/id | 2026-10-05 | 3 | accuracy | ini aplikasi suka keliru udah aku bilang salah terus di koreksi malah tambah keliru pas aku coba bandingin sama jawaban chat GPT terus gauth bilang jawaban chat GPT yang bener, dahlah mending chat GPT |
| 85 | gp | id/id | 2026-10-05 | 3 | accuracy | lumayan aja sih, tapi tolong kirim soal jangan ngasal |
| 86 | gp | id/id | 2026-10-05 | 3 | paywall_limits | bagus sekalih tapi agak kurang karena Gauth pro memerluh kan pembayaran |
| 87 | gp | id/id | 2026-10-05 | 3 |  | Aku lebih suka yang dulu sekarang malah jadi kaku dan Diam aku mending belajar dikira update bagus padahal jelek |
| 92 | gp | id/id | 2026-10-04 | 3 | ads_marketing | iklannya trlalu bnyak, dan ganggu |
| 94 | gp | id/id | 2026-10-04 | 3 |  | aku kasi bintang lima kalau besok nilai ku 100 |
| 96 | gp | id/id | 2026-10-04 | 3 |  | sama aja kayak chat gpt.. nda terlalu bagus amat, b aja |
| 97 | gp | id/id | 2026-10-03 | 3 | accuracy | jawab sering berubah-ubah..tapi bagus 👍 |
| 98 | gp | id/id | 2026-10-03 | 3 |  | aplikasi sangat bermanfaat bagi pelajar |
| 99 | gp | id/id | 2026-10-02 | 3 |  | entah mengapa Gauth tiba tiba ada di hp ku padahal aku ga download |
| 100 | gp | id/id | 2026-10-01 | 3 | accuracy,explanation_quality | kurang suka dengan aplikasi ini kerana bikin saya pusing terus soalnya salah 😤😡 bikin emosi |
| 101 | gp | id/id | 2026-10-01 | 3 |  | karan tidak bisa terlalu di pahami |
| 102 | gp | id/id | 2026-10-01 | 3 | accuracy | tadi aku makai gauth di hp ibu aku tapi pas aku kumpul di sekolah salah jawaban dapet 70 😌😌 |
| 104 | gp | id/id | 2026-10-01 | 3 |  | ood di alll00 balap-balapan we 3y we do kop ro mo Lslllklksasdz kok yg teko |
| 105 | gp | id/id | 2026-09-30 | 3 | slow_network_bugs | udah lama gk pake gauth dulu mah gk se viral gini dah sekarang mlh viral,jadi kangen jaman SD deh aku nya yg selalu minta jwbn ama gauth klo gk gauth yg gk lain brainly 🗿🗿 |
| 107 | gp | id/id | 2026-09-30 | 3 |  | jawabannya tidak langsung soalnya dia tuh muter-muter dulu baru ketemu jawabannya |
| 108 | gp | id/id | 2026-09-30 | 3 |  | karena ada soal ku kirim tapi dilewati kurang mantap ai nya👁️🫦👁️ |
| 110 | gp | id/id | 2026-09-29 | 3 | no_history_memory | Aplikasi ai Gauth nya sangat membantu dalam segala hal pekerjaan rumah, dan belajar. Tapi tidak ada fitur menyimpan obrolan/histori. Menurutku sudah bagus sih aplikasi ai Gauth nya. |
| 111 | gp | id/id | 2026-09-29 | 3 |  | ok si tapi tidak seperti Dola yg bisa berbunyi seperti iya benar sekali dan tidak bisa memberikan jawaban dengan singkat |
| 112 | gp | id/id | 2026-09-29 | 3 |  | bagus dan tetapi saya tidak tauhu dapat nilai 100 atau tidak |
| 113 | gp | id/id | 2026-09-29 | 3 | explanation_quality | oke sih tapi MNRT aku masih ada bingung dikit,tapi mantap gauth 🤸🏻‍♀️ |
| 114 | gp | id/id | 2026-09-29 | 3 | misunderstands_prompt | karena kalau mau nanya apa dijawabnya apa yg di tanya apa JD aku kesal😡😡😡😡😡😡😡😡😡🤧🤧🤧🤧😡😡😡🤧🤧🤧🤧🤧😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡😡 |
| 116 | gp | id/id | 2026-09-29 | 3 |  | kurang alasan, berikan alasan setelah memberikan jawaban dan penjelasan |
| 118 | gp | id/id | 2026-09-29 | 3 | subject_language_coverage | gak bisa translete aksara jawa |
| 119 | gp | id/id | 2026-09-29 | 3 |  | aplikasi sangat bermanfaat untuk pengetahuan kita |
| 121 | gp | id/id | 2026-09-29 | 3 |  | bagusss banget, belajar jadi gampang, kalo ada yang sudah tinggal nanya gauth josjisssssss pokoknya |
| 122 | gp | id/id | 2026-09-28 | 3 |  | sangat bagus tapi kurangnya itu jawaban nya beda dari soalnya |
| 124 | gp | id/id | 2026-09-28 | 3 | misunderstands_prompt,ui_feature_requests | bagus, cuma mending buat pilihan untuk Upload ppt/pdf buat sumber materi, terkadang yg kita mau gak sesuai sama yg kita butuhkan |
| 125 | gp | id/id | 2026-09-28 | 3 |  | bagi saya, gauth ini hampir seperti gpt tapi.. kalau boleh jujur saya lebih suka memakai gpt |
| 126 | gp | id/id | 2026-09-28 | 3 | explanation_quality | ai nya cukup membantu, tapi aku masih suka bingung dengan penjelasannya🥀✌️ |
| 127 | gp | id/id | 2026-09-28 | 3 | explanation_quality,slow_network_bugs | gauth ini aplikasi AI pas saya coba pakai untuk mengerjakan soal mtk malah ngebag gatau knp.terus juga ngejelasinnya gak jelas,cara kerjanya aja yang membuatku bingung sama jawabannya ke pisah terus,saya jadi kesusahan.a |
| 128 | gp | id/id | 2026-09-28 | 3 |  | BAGUS BANGET BUAT BELAJAR SENDIRI KAYAK ADA DOSEN/GURU KE 2 WAKTU SAYA MAKE MALAH GK BISA BUKA APAPUN BUKA RANGKUM GK BISA KUIS GK BISA CUMAN BISA YG ADA DIBAWAH TANYAKAN GAUTH |
| 130 | gp | id/id | 2026-09-28 | 3 | accuracy,ads_marketing | banyak Buzzer, dan rata-rata rating di beli semua. di lihat-lihat aplikasi semakin tidak menyakinkan, Saat aku cek di Google jawaban yang di berikan oleh gauth sebagian besar banyak jawaban yang salah. |
| 131 | gp | id/id | 2026-09-27 | 3 | explanation_quality | aku suka tapi agak agak masih bingung sih tapi udah okey banget 👍😻 |
| 132 | gp | id/id | 2026-09-27 | 3 | accuracy | awal awal salah jawaban aja sih |
| 133 | gp | id/id | 2026-09-27 | 3 | ui_feature_requests | AI-nya cukup bagus, tetapi saya berharap ditambahkan fitur agar AI bisa menjawab menggunakan teks, bukan hanya audio. Dengan adanya jawaban teks, pengguna bisa lebih mudah membaca, memahami, dan melihat kembali jawabanny |
| 134 | gp | id/id | 2026-09-27 | 3 | accuracy | harus nya dari bawah untung papa ku tolongin 3 pokoknya soalanya salah!! |
| 135 | gp | id/id | 2026-09-27 | 3 | slow_network_bugs | aplikasinya sudah bagus cuma gini, setiap dia menjelaskan sesuatu kadang ada tulisan ini /$times itu yg ganggu saat pembelajaran aku, alias eror jadi tolong di perbaiki dari sekarang, aku lagi butuh untuk psts hari ini T |
| 137 | gp | id/id | 2026-09-25 | 3 |  | lumayan pinter dan pelajarannya gak masuk ek otak terlalu ai harus di jaga dulu biar ngotak |
| 139 | gp | id/id | 2026-09-25 | 3 | ads_marketing,slow_network_bugs | Jagan Ada Iklan dan Geratis Selamanya dong |
| 140 | gp | id/id | 2026-09-24 | 3 | unauthorized_charge_refund,slow_network_bugs | sy ingin login akun dana sya Tampa kode otp karna handphone dan kartu SIM sya yg terdaftar dah hilang |
| 142 | gp | id/id | 2026-09-24 | 3 |  | kerennn apk ini bener bener sangat membantu dan meringankan tugas tugas kuliah saya |
| 145 | gp | id/id | 2026-09-23 | 3 |  | saya tidak bisa menerima apapun |
| 148 | gp | id/id | 2026-09-23 | 3 |  | wah aplikasi nya bagus untuk di gunakan untuk belajar dan menjawab soal dan ada penjelasannya t |
| 149 | gp | id/id | 2026-09-23 | 3 |  | aku pas di kantong dimarahin |

### Gauth — Google Play tiếng Indonesia 4–5★ (≥60 ký tự) (n=300)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | id/id | 2026-10-25 | 4 | helpful_homework,explanation_understanding,grades_improved | sangat amat membantu saya dalam belajar AI ini bisa mengerti apa yamg saya maksud berkat AI ini saya mendapat peningkatan pada nilai saya |
| 2 | gp | id/id | 2026-10-25 | 4 | exam_prep_tools | bagus aja sih aku suka tapi kuis nya cuma 10 soal aja kah? (baru baru aja make ini ai jadi belum terlalu tau) |
| 4 | gp | id/id | 2026-10-25 | 4 | explanation_understanding | gauth adalah teman belajar dan bisa di pahami oleh anak SD dan SMP 🤗 |
| 6 | gp | id/id | 2026-10-24 | 4 | helpful_homework,explanation_understanding | Sangat membantu menyelesaikan soal, tetapi juga memberi pelajaran dan penjelasan. |
| 7 | gp | id/id | 2026-10-24 | 4 |  | Lumayan lah, tapi akhir-akhir ini rasanya agak kurang ai nya |
| 10 | gp | id/id | 2026-10-24 | 4 |  | lumayan butuh buat ngerjain matematika aku yang susah banget |
| 13 | gp | id/id | 2026-10-23 | 4 | helpful_homework | bagus banget aplikasi nya tapi setelah aku lama memakainya nahh aku agak heran sama pengiriman foto. aku kan ngirim foto tugas buat bantuin aku terus dia gak bisa memproses ya jadinya aku kecewa. awalnya aku seneng bange |
| 17 | gp | id/id | 2026-10-23 | 4 | helpful_homework,explanation_understanding | keren saya menyukai nya!! 👏👏 tapi pas saya coba Gauth nya saya suruh pakai penjelasan menggunakan angka² dia gk mau gitu.. 😅 but it's Okk!! 👏👏 aplikasi membantu 👏 |
| 25 | gp | id/id | 2026-10-22 | 4 | explanation_understanding,tutor_teacher_like,notes_library | bagus bangtttt, jadi lebih paham dengan materi di bandingkan dengan ai lain cuma ngasih jawaban tanpa memahaminya, seperti guru online🤩 |
| 28 | gp | id/id | 2026-10-22 | 4 | explanation_understanding | sm saya tetap gk mempan soalnya saya mls baca,belajar,tpi lumayan paham lahh terima kasih saya sudah lumayan paham |
| 30 | gp | id/id | 2026-10-22 | 4 | explanation_understanding,exam_prep_tools | cukup bagus karna memberikan penjelasan yang cukup jelas, untuk saya semuanya aman tetapi perlu ditingkatkan lagi jawabannya. |
| 32 | gp | id/id | 2026-10-22 | 4 | helpful_homework | aplikasi ini sangat bermanfaat bagi saya dan membantu bagi saya |
| 36 | gp | id/id | 2026-10-22 | 4 | helpful_homework,explanation_understanding | lumayan membantu buat belajar tetapi pembahasan nya masih kurang saya pahami |
| 37 | gp | id/id | 2026-10-22 | 4 | helpful_homework | aplikasi ini dapat membantu saya mengerjakan tugas manapun itu. terima kasih banyak. |
| 38 | gp | id/id | 2026-10-22 | 4 | helpful_homework | Gauth sangat berguna untuk mengerjakan soal yang susah. 😄👍👍🌟🌟🌟✨✨✨✨. |
| 43 | gp | id/id | 2026-10-22 | 4 |  | alasan aku mereting bintang 4 karena ketika mau menanyakan sesuatu harus nunggu di balas kayak ulangi lagi karena katanya kouta internetnya habis padahal pake wifi udah anunya full juga sama aja jadi tolong perbaiki masa |
| 50 | gp | id/id | 2026-10-21 | 4 |  | jawabannya sesuai dengan yang dipelajarin, ga kayak AI meta itu |
| 52 | gp | id/id | 2026-10-21 | 4 | explanation_understanding,accurate_correct | yaaa bagus sih gauth nya jawab soal ok, nyelesain masalah ok, membedah setiap inci dari soal matematika dan lainnya juga ok, sebenarnya gak ada kekurangan sih tapi ya gitu,kadang gauth gak ada caranya kadang jelasin cara |
| 60 | gp | id/id | 2026-10-21 | 4 | helpful_homework,explanation_understanding,vs_competitor_better | sangat berguna banget bagi pelajar yang menggunakan aplikasi ini...... karena jadi lebih paham dari pada aplikasi ChatGPT 😁😁😁 |
| 64 | gp | id/id | 2026-10-21 | 4 | explanation_understanding,exam_prep_tools,tutor_teacher_like | gila bagus banget cok, cara nya sama kayak guruku ajarin untung ada gauth jadi aku terselamatkan dari guru math yang killer itu |
| 68 | gp | id/id | 2026-10-20 | 4 |  | Lebih baik jawab untuk soal, ada gambar juga, sebagai penunjang jawaban nya. |
| 72 | gp | id/id | 2026-10-20 | 4 | accurate_correct,tutor_teacher_like | baru pertama kali coba aku kasih bintang 4 karena takut nya dari gauth salah belum tahu nanti kalo udah di lihatin ke guru |
| 75 | gp | id/id | 2026-10-20 | 4 | helpful_homework | membantu banget untuk belajar tapi kadang emang lumayan lemot Dan Lama tapi ya oke lah untuk belajar |
| 77 | gp | id/id | 2026-10-20 | 4 | accurate_correct | ai belajar terbaik ditanya akurat tapi kalau mau bintang 5 soalnya jangan maksimal 10 jadi kita bisa atur mau berapa soal jadi yang 10 itu cuma normal kalau gak ada perintah maaf ya itu komplain dari aku |
| 85 | gp | id/id | 2026-10-20 | 4 |  | bagus sih buat belajar cuma kurang efisien gitu sistem fotonya |
| 89 | gp | id/id | 2026-10-20 | 4 | helpful_homework | aplikasi yg sangat membantu dalam mengerjakan tugas rumah ortinn sihh aku kasih 4,5 |
| 90 | gp | id/id | 2026-10-20 | 4 | helpful_homework | sangat membantu saya ketika sedang mengerjakan PR yang susah. |
| 91 | gp | id/id | 2026-10-20 | 4 | helpful_homework,explanation_understanding,accurate_correct,fast_easy | bagus bermanfaat dan memberikan penjelasan yang tepat dan mudah dipahami😊🤗 |
| 98 | gp | id/id | 2026-10-19 | 4 |  | Karena Berman faat bagi pembelajaran Rumi contoh MTK fisika dll |
| 102 | gp | id/id | 2026-10-19 | 4 | grades_improved,exam_prep_tools | Sejak menggunakan gauth saya jadi mendapatkan nilai 80 keatas |
| 111 | gp | id/id | 2026-10-19 | 4 | accurate_correct | maaf saya kasih bintang 4, harusnya 5. soalnya ada gangguan dimana pilihan ganda nya mengatakan salah tapi di cantumkan benar contoh : 1. A. -50 (jawaban benar) ditulisnya : salah, perhitungan yg benar adalah -30 + (-20) |
| 113 | gp | id/id | 2026-10-19 | 4 | helpful_homework,exam_prep_tools | aplikasi ini sangat membantu pelajar dalam mengerjakan soal dan jawabannya juga ringkas pokoknya ini aplikasi recommended deh buat pelajar |
| 114 | gp | id/id | 2026-10-19 | 4 |  | Indonesia x Korea Selatan x Filipina Thailand x Tiongkok x Japan Taiwan |
| 115 | gp | id/id | 2026-10-19 | 4 | helpful_homework | bagus membantu saya dalam belajar walau pun terkadang salah analisi terkadang soal nya malah di tukar tukar |
| 116 | gp | id/id | 2026-10-19 | 4 | accurate_correct,grades_improved | lumayan sih bisa membuat nilai pr ku tinggi tinggi tapi kadang gak tepat sasaran |
| 117 | gp | id/id | 2026-10-19 | 4 |  | saya mau download gauth tidak bisa walau tidak bisa download tidak tahu kenapa tapi saya tetap kasih bintang 4 |
| 118 | gp | id/id | 2026-10-19 | 4 | helpful_homework,explanation_understanding | karena bisa membantu menjelaskan dan bukan hanya menerima jawaban dari AI |
| 120 | gp | id/id | 2026-10-18 | 4 |  | ya lumayan tapi kalo di tanya buat di buku pake kaya cuma ngasih pertanyaannya ga masuk tapi ada yg masuk dikit jadi aku ngambil yg dikit |
| 123 | gp | id/id | 2026-10-18 | 4 |  | AI gauth sangat memuaskan tapi jika bisa untuk mode chat biasa dibiarkan mengirim foto lain biar curhatnya lebih memuaskan🙏 |
| 127 | gp | id/id | 2026-10-18 | 4 |  | saya bilang gauth ini bagus tetapi dia tidak bisa mengambil teks yang baru saya kirim untuk soal saya |
| 133 | gp | id/id | 2026-10-17 | 4 | helpful_homework,explanation_understanding,exam_prep_tools,fast_easy,notes_library | Saya menggunakan aplikasi Gauth untuk membantu memahami materi pelajaran, mencari jawaban dari soal-soal yang sulit, dan mendapatkan penjelasan langkah demi langkah. Aplikasi ini memudahkan saya dalam belajar secara mand |
| 134 | gp | id/id | 2026-10-17 | 4 | helpful_homework,explanation_understanding | pintar kali gauth ini bisa bantu aku belajar apalagi di sekolah 🏫🏫 belajar nya susah banget tapi aku masih belom tau cara kirim Poto di gauth paham aja belom tau...? 🙃🙃☺️ |
| 136 | gp | id/id | 2026-10-17 | 4 | exam_prep_tools | bagus, cuman aga bikin jengkel SEDIKIT aja, pas latihan pake kuis di apk nya kita udh capek capek ngotret tpi malah bingung sendiri karena di opsi jawaban yg tersedia ngga ada jawaban hasil otretan, malah overthinking se |
| 143 | gp | id/id | 2026-10-16 | 4 | fast_easy | baguss banget, saya jadi lebih mudah mengerjakan tugas' yang sulit |
| 152 | gp | id/id | 2026-10-25 | 5 |  | ini bisa menjadi pintar anak bisa lebih pintar karena ai canggih ini |
| 153 | gp | id/id | 2026-10-25 | 5 | explanation_understanding,accurate_correct,notes_library | ai ini memang dikhususkan untuk mahasiswa belajar ya soalnya ini ai beda dari yang lain lain mah cuman bisa ngasih jawaban dan jawabannya belum tentu benar kalau ai Gauth ini selain Dia bisa kasih jawaban dia juga bisa b |
| 154 | gp | id/id | 2026-10-25 | 5 | explanation_understanding | aplikasinya bagus dan saya merekomendasikan di tambahkan penjelasan lebih jelas agar kita belajar bukan copy paste |
| 156 | gp | id/id | 2026-10-25 | 5 | accurate_correct | sangat benara untuk jawaban yang diberikan oleh Gauth kalina harus punya Gauth |
| 157 | gp | id/id | 2026-10-25 | 5 | explanation_understanding,fast_easy | trimakasih kepada gauth karna penjelasan mudah di pahami dan jelas |
| 158 | gp | id/id | 2026-10-25 | 5 | explanation_understanding | et dah gw lagi nonton green book dan tiba tiba ada iklan nih mana lama lagi iklan nya, udh enakan pake chat gpt aja ga ada endorse di YouTube jelas lagi, lah ini endorse, iklan lama, ga jelas jawaban nya |
| 164 | gp | id/id | 2026-10-25 | 5 | explanation_understanding,fast_easy | bagus banget dan penjelasannya sangat mudah di fahami , pokonya recomended |
| 167 | gp | id/id | 2026-10-25 | 5 | helpful_homework,explanation_understanding | aplikasi ini membantu saya dengan soalnya yg susah saya jadi faham |
| 174 | gp | id/id | 2026-10-25 | 5 | explanation_understanding,tutor_teacher_like | Karna aku belajar mengerti awal nya aku tidak mengerti yg ibu guru bilang aku belajar Gauth jadi aku mengerti bagus banget dan di kasih jalan nya |
| 176 | gp | id/id | 2026-10-25 | 5 | helpful_homework,grades_improved | bagus sangat membantu membantu saya mengerjakan soal-soal sehingga saya menjadi juara di olimpiade provinsi |
| 178 | gp | id/id | 2026-10-25 | 5 | explanation_understanding | aplikasi yang memberikan juga cara menyelesaikan soal sehingga kita lebih paham |
| 181 | gp | id/id | 2026-10-25 | 5 | helpful_homework,explanation_understanding | sangat membantu banget dan cara ada dan pengertian nya 😎👍🤩😍😃🥳😊☺😙😚😁😄😀😆🤗🤭 dan bisa buat belajar dan ada penjelasan nya |
| 194 | gp | id/id | 2026-10-25 | 5 | fun_engaging | sanggatt seruu aku tauu sekarangg pertanyaan pertanyaan nyaaa |
| 196 | gp | id/id | 2026-10-25 | 5 | helpful_homework,explanation_understanding,grades_improved,free_noads | aplikasi yang berguna untuk mempelajari yang belum kita ketahui dan yang belum kita pahami,aplikasi ini membantu untuk mengerjakan tugas tugas seperti tugas sekolah dan tugas rumah juga tidak ada iklan dalam aplikasi.😄 , |
| 200 | gp | id/id | 2026-10-24 | 5 | helpful_homework,explanation_understanding | ak sukaa banget bangettt bangetttttt, muachh, selain mb nyaaa yang bikinnn memoo lebihhh plongg, dannn karnaaaa penjelasannya detaillll bgtttt, cintaaa cintaaaa bgttt alopyuuu muwh, sukaaa bgtttt cara diaaaa ngeresponnn  |
| 203 | gp | id/id | 2026-10-24 | 5 |  | bagus banget jadinya aku jadi pinter dehh. makasih ya gauth atau pemilik gauth |
| 204 | gp | id/id | 2026-10-24 | 5 | helpful_homework | sangat membantu sekali hebat 👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍👍 |
| 205 | gp | id/id | 2026-10-24 | 5 | helpful_homework,vs_competitor_better | sangat membantu dan lengkap terperinci untuk pelajaran menghitung rekomen dari pada nulis prompt di ai sebelah |
| 207 | gp | id/id | 2026-10-24 | 5 | helpful_homework | jujur aku suka banget sama aplikasi ini membantu aku bua pr dan lain-lainnya tanpa aplikasi ini,aku tidak bisa bikin pr makasih Gauth |
| 208 | gp | id/id | 2026-10-24 | 5 | helpful_homework | sangat bagus dan juga sangat bergunah kalau di pakai cariin tugas sekolah dll |
| 209 | gp | id/id | 2026-10-24 | 5 | exam_prep_tools | keren uyy dikasih tau banya banget ada kuis nya juga bintang lima ini🔥🔥🔥 (gw bukan buzzer ya) |
| 213 | gp | id/id | 2026-10-24 | 5 | fast_easy,free_noads,fun_engaging | dari semua ai ini yang memuaskan ga ada iklan g ada batas g harus Prem fleksibel cepet bikin belajar lebih seru mudah hafal jadi pembelajaran bisa di reduksi sesuai potensi kita👌🏻👌🏻👌🏻👌🏻 |
| 214 | gp | id/id | 2026-10-24 | 5 | helpful_homework | Aplikasi nya sangat membantu saya untuk mengerjakan tugas atau belajar |
| 215 | gp | id/id | 2026-10-24 | 5 | explanation_understanding,tutor_teacher_like,fast_easy | Pelajaran Serasa Lebih Mudah, Kayak Di Jelasin Sama Guru Asleee Gokilz |
| 219 | gp | id/id | 2026-10-24 | 5 | helpful_homework,explanation_understanding,accurate_correct,fast_easy,notes_library | Bagus semenjak sayah pake Gauth sayah gak bergantung dengan jawaban yg tepat tapi mengerti secara jelas materi tersebut sayah berterimakasih ke pada Gauth karna telah membantu pembelajaran sayah menjadi mudah. |
| 224 | gp | id/id | 2026-10-24 | 5 | explanation_understanding | sangat bagus biasanya ai gak bisa dipahami kalau gauth ini langsung dipahami |
| 225 | gp | id/id | 2026-10-24 | 5 | tutor_teacher_like | apk nya bagus, udah jadi kayak guru pribadi kalo diajarin sama apk ini |
| 227 | gp | id/id | 2026-10-24 | 5 | explanation_understanding,tutor_teacher_like | emang bagus gauth udah kayak guru jawaban nya rinci dan jelas |
| 231 | gp | id/id | 2026-10-24 | 5 | helpful_homework | aku suka pembantu kek ni aplikasi dan membantu bgt jadi saya kasih 5 bintang |
| 234 | gp | id/id | 2026-10-24 | 5 | explanation_understanding,exam_prep_tools | Aku persiapan TKA langsung paham, dijelasin secara jelas beserta rumus"nya |
| 235 | gp | id/id | 2026-10-24 | 5 |  | 𝗌𝖺𝗇𝗀𝖺𝗍 𝖻𝖾𝗋𝗆𝖺𝗇𝖿𝖺𝖺𝗍, 𝖻𝖾𝗋𝗀𝗎𝗇𝖺 𝗎𝗇𝗍𝗎𝗄 𝗉𝖾𝗇𝗒𝖾𝗅𝖾𝗌𝖺𝗂𝖺𝗇 𝗌𝗈𝖺𝗅 & 𝗉𝖾𝗆𝖺𝗁𝖺𝗆𝖺𝗇 𝗌𝗈𝖺𝗅, 𝗉𝖾𝗋𝖿𝖾𝖼𝗍𝗂𝗈𝗇 👍 |
| 240 | gp | id/id | 2026-10-24 | 5 |  | bisa memberi tahu han zi,ping yin,dan arti nya dalam bahasa Mandarin |
| 247 | gp | id/id | 2026-10-24 | 5 |  | bagus tapi yang harus diperbaiki adalah riwayat chatnya aku sering mengetik pertanyaan yang sama terus menerus karna gak ada fitur riwayat chat |
| 250 | gp | id/id | 2026-10-24 | 5 | explanation_understanding,fast_easy | rumah dijual di Jawa Timur Indonesia dengan nya aku GK bisa di pakek kah kau ni min young ke dua dari tiga Ultraman Nexus one piece anime Naruto episode mana Ultraman Nexus g desain di dunia gaib itu tidak akan pernah bi |
| 251 | gp | id/id | 2026-10-24 | 5 | grades_improved,exam_prep_tools | bagus banget, bisa buat belajar gauth ini, dan ada rangkuman,jawaban lain² kalo bisa di upgrade lagi biar op sih |
| 258 | gp | id/id | 2026-10-24 | 5 | explanation_understanding,fast_easy | sangat bagus cepat dan TDK kama menjelaskan mantap buat gauth |
| 281 | gp | id/id | 2026-10-24 | 5 | helpful_homework,explanation_understanding | Lumayan banget membantu saya dianya, jadi saya bisa paham sedikit sedikit sama dia karna membantu banget :D |
| 282 | gp | id/id | 2026-10-24 | 5 | helpful_homework,fast_easy | sangat senang sekali bisa memahami soal dengan cermat dan mudah membantu ku untuk belajar lebih giat😃 |
| 293 | gp | id/id | 2026-10-23 | 5 |  | alat pamungkas kalau dikasi deadline, pas banget buat kuliah juga |
| 297 | gp | id/id | 2026-10-23 | 5 | helpful_homework | ai nya bagus bisa ngerjain tugas tapi gak bisa dipisahkan tugas nya ,tolong yang bisa bantu |
| 299 | gp | id/id | 2026-10-23 | 5 | explanation_understanding,exam_prep_tools | bagus banget, lumayan bikin otak aku buat kerjain soal soal tka yang awlnya ga paham jadi paham pokoknya bagus banget apk ini |

### Gauth — Google Play English GLOBAL 1–2★ (≥40 ký tự) (n=300)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | ph/en | 2026-10-25 | 1 |  | I hope this gets banned forever and ever because why did you just scare me to death do not download this app at all |
| 1 | gp | ph/en | 2026-10-25 | 1 | accuracy | sometimes it gives me the wrong answer for my homework |
| 2 | gp | ph/en | 2026-10-25 | 1 |  | مالبارح ونتا تخرجلي متخليش العبد يتفرج آلاز 🙄😤 |
| 4 | gp | ph/en | 2026-10-24 | 1 |  | the aplication is so good and so nice to me fpr studying |
| 5 | gp | ph/en | 2026-10-24 | 1 |  | this has to be one of the shittiest experiences with trying to get answers ever. I'd rather blow the nerd and get answers than use ts I asked like a good ol 8 times for one question, just to get an answer that wasn't eve |
| 6 | gp | ph/en | 2026-10-23 | 1 | accuracy,paywall_limits,ads_marketing,slow_network_bugs | Genuinely buns app, every answer is behind a paywall and even on the ones it offers for free 85% of the time its inaccurate you're genuinely better off downloading gemini, it is way more accurate with its answers and doe |
| 7 | gp | ph/en | 2026-10-23 | 1 |  | میں جو بھی سوال دیتی ہو اس سوال کو تبدیل کر دیتا اور جواب بھی |
| 8 | gp | ph/en | 2026-10-23 | 1 | slow_network_bugs,cheating_dependency | if you stuck on a exam you use this app but if we teaching you using this app the teach you might get angry |
| 10 | gp | ph/en | 2026-10-23 | 1 | ui_feature_requests | I think I shall be helped so as to be a good speaker in court |
| 13 | gp | ph/en | 2026-10-23 | 1 | subject_language_coverage | this is not useful 👎 Urdu mein nahi bol pati yeh gauth h |
| 14 | gp | ph/en | 2026-10-23 | 1 |  | this is terrible it doesn't even help my daughter or me hoe |
| 15 | gp | ph/en | 2026-10-23 | 1 | accuracy,refusal_moderation | anytime I put any picture in it says what we can't solve it yet " " " Update most of the answers it gives me is incorrect. |
| 16 | gp | ph/en | 2026-10-22 | 1 | paywall_limits | This app is PAID so be careful before installing and using your space. They would have let me know ☹️😞 |
| 18 | gp | ph/en | 2026-10-22 | 1 | paywall_limits,ads_marketing | It will not stop popping up an add for pro literally every time I try to scan the homework. 1 start. |
| 21 | gp | ph/en | 2026-10-22 | 1 |  | very useless app it accurate and relatable |
| 24 | gp | ph/en | 2026-10-22 | 1 |  | less than a 1,it doesn't give answers i need as a learner |
| 27 | gp | ph/en | 2026-10-21 | 1 | paywall_limits,ads_marketing,slow_network_bugs,subject_language_coverage | Awful. The app used to be really good and I genuinely found it to be helpful. now though, it seems like it's not maintenanced at all anymore. Doesn't help with any questions whatsoever, whether you use the general or one |
| 30 | gp | ph/en | 2026-10-21 | 1 | paywall_limits | It will not free and not able to use chat GPT is better than Gauth |
| 36 | gp | ph/en | 2026-10-20 | 1 |  | THIS AI IS STUPID IT CAN BARELY UNDERSTAND WHAT I AM SAYING IT CANT EVEN ADD COLORS AND WHEN I SAID FIVE LAYERS THIS STUPID AI PUT 6 AND I SAID DO IT AGAIN WITH FIVE LAYERS AGAIN THIS AI PUT 6 IM DELETING THIS! |
| 39 | gp | ph/en | 2026-10-20 | 1 | paywall_limits | I paid for the yearly pro subscription in September this year but can't access any benefits. The app tried to have me repurchase the plan. I submitted a troubleshooting request through the app and emailed about this issu |
| 43 | gp | ph/en | 2026-10-20 | 1 |  | i ll never wast rime for this again bc it never understadw |
| 44 | gp | ph/en | 2026-10-20 | 1 | ads_marketing | It's very annoying; I don't want to download it, yet its ad keeps popping up in my inbox.😡😠😤 |
| 46 | gp | ph/en | 2026-10-20 | 1 | accuracy,explanation_quality | Gauth is not a reliable tool for studying because it can sometimes provide incorrect answers, misunderstand questions, or give explanations that don’t make sense. Relying on it too much can lead students to learn the wro |
| 48 | gp | ph/en | 2026-10-20 | 1 | paywall_limits | Do not listen to the five stars you have to put in your credit info and pay for it to be permanent |
| 50 | gp | ph/en | 2026-10-19 | 1 | paywall_limits,refusal_moderation | do NOT download this app. if there's an issue they won't respond after their initial autoresponse. they have my money and refuse to return it even after I've sent them what they wanted. STAY AWAY. THEIR CUSTOMER SERVICE  |
| 56 | gp | ph/en | 2026-10-18 | 1 |  | I want to all Features in app This app Can't be identified Use |
| 57 | gp | ph/en | 2026-10-18 | 1 |  | absolutely does not give me thr info I need, especially in maths 😤 |
| 58 | gp | ph/en | 2026-10-18 | 1 | explanation_quality,subject_language_coverage | it doesn't hav re = religious studies and it keeps giving me a big answer when I ask for a small answers |
| 59 | gp | ph/en | 2026-10-17 | 1 | no_history_memory,subject_language_coverage | this studying gauth AI is so stupid like i have to tell you guys this app isn't recommended for people who wants to learn and or they are less educated, this app is much of a stupid thing I've ever had. one time when i w |
| 65 | gp | ph/en | 2026-10-16 | 1 | accuracy,subject_language_coverage | You have given me incorrect answers to many of my questions, which has wasted a lot of my time. You also keep switching from Urdu to English even when I want to communicate in Urdu. Sometimes, you change my questions on  |
| 66 | gp | ph/en | 2026-10-16 | 1 |  | This ai does not fully explain the concept or the reason for the solutions and i find a hard time understanding ut |
| 67 | gp | ph/en | 2026-10-16 | 1 | ads_marketing | KONTOLLL KLO IKLAN GK USAH SPAM ANJGG, UDAH DI BLOCK MASIH SAJA MUNCUL TRY HARD KNTOL |
| 72 | gp | ph/en | 2026-10-15 | 1 | paywall_limits,cheating_dependency | so when you do like that. children only use this to copy answer for free. when they go to do test they can't do this. |
| 73 | gp | ph/en | 2026-10-15 | 1 |  | i recommended this ai to generate in a image |
| 77 | gp | ph/en | 2026-10-15 | 1 | accuracy | It gave me the wrong answers the entire time |
| 78 | gp | ph/en | 2026-10-15 | 1 |  | trying to make a purchase on the app and it just says interrupted payment. uninstalling |
| 80 | gp | ph/en | 2026-10-14 | 1 |  | bruh we don't need you because of in mobile it has Google baba app who help us more than this gauth |
| 86 | gp | ph/en | 2026-10-13 | 1 |  | Guys 😭❤️, I want to put you on something called Gauth! 📚🔥 If you're struggling with homework or finding some school questions difficult, this app can help you understand them. You can take a picture of a question and get |
| 87 | gp | ph/en | 2026-10-13 | 1 |  | l don't have Emma my live tutor so it's hard for me to study |
| 92 | gp | ph/en | 2026-10-12 | 1 | misunderstands_prompt | BAD AND CANT EVEN UNDERSTAND WHAT IM TALKING ABOUT EARLIER |
| 93 | gp | ph/en | 2026-10-12 | 1 | paywall_limits | this app is trash chat gpt is better I have to pay to continue using it |
| 94 | gp | ph/en | 2026-10-12 | 1 | slow_network_bugs | dude they don't even get the question right half the time and it takes forever to load |
| 95 | gp | ph/en | 2026-10-12 | 1 |  | it is the worst app ever because l tested with a other ai homework app and gauth was wound about half of the questions hope this app dies |
| 96 | gp | ph/en | 2026-10-12 | 1 | ads_marketing | IT KEEPS ON POPPING UP WHEN I WANT TO WATCH TIKTOK PLEASE STOP I HATE IT. |
| 97 | gp | ph/en | 2026-10-11 | 1 | cheating_dependency | My mom beated me bc she caught me cheating on my state test😭 |
| 101 | gp | ph/en | 2026-10-10 | 1 | misunderstands_prompt | I don't understand the assignment I say something and it give me something else I hate thi app 1 star only for how app looks |
| 107 | gp | ph/en | 2026-10-09 | 1 | paywall_limits,unauthorized_charge_refund,ad_attacks_chatgpt | took my money after the 3 day free trial without warning or telling me, I would give it negative stars if I was able, do NOT download this app, you're better off using ChatGPT or Grok. |
| 108 | gp | ph/en | 2026-10-09 | 1 | paywall_limits | this is not even free, if you have to try it on free you have to use your debit card or credit card it is really very annoying even chatgpt is better 😡😡😡😡😡 |
| 109 | gp | ph/en | 2026-10-09 | 1 | explanation_quality | Ai tolol, yang ditanya apa yanq di jawab apa, menjelaskannya gak jelas |
| 110 | gp | ph/en | 2026-10-09 | 1 | paywall_limits | it kept trying to get me to upgrade in middle of a question |
| 111 | gp | ph/en | 2026-10-09 | 1 | accuracy | Most of the answers and explanation are wrong |
| 112 | gp | ph/en | 2026-10-09 | 1 | unauthorized_charge_refund,slow_network_bugs | This app just deducted my $12 usd from my account is |
| 113 | gp | ph/en | 2026-10-09 | 1 | accuracy,paywall_limits | ABSOLUTELY HORRIBLE!!! It can't do ANYTHING that's truly complicated. I had plus and it STILL continued to give me wrong answers. TIME AFTER TIME AFTER TIME! DO NOT USE THIS! IT WILL FAIL YOU!!!! |
| 114 | gp | ph/en | 2026-10-08 | 1 | ads_marketing,slow_network_bugs | gausah sok asik, iklan mu ganggu, gabisa di skip , gausah muncul lagi aplikasi orang males |
| 116 | gp | ph/en | 2026-10-08 | 1 | ads_marketing,slow_network_bugs | iklan yang sangat menganggu. saya jadi kehilangan tugas yang saya kerjakan selama berjam jam, hanya karena iklan aplikasi ini. iklan yang tidak menampilkan apapun, dan tidak bisa di skip. dan berlanjut hingga nyaris sete |
| 118 | gp | ph/en | 2026-10-08 | 1 | accuracy | this is really stupid, I give it questions of trigonometry , amd the questions are f, g, h and I. but I dk where it makes its own simple questions which are not even in the topic of trigonometry. and answers very simply  |
| 120 | gp | ph/en | 2026-10-08 | 1 |  | it's TRASHHHHHH!!!!!!!!!!!!!!!!!!!!!!!!!!! |
| 121 | gp | ph/en | 2026-10-08 | 1 | ads_marketing,refusal_moderation | the watching ads for answers is annoying but its much more annoying that it won't answer certain questions because its not "appropriate" what's the point of this app if it won't answer a single question just because its  |
| 122 | gp | ph/en | 2026-10-07 | 1 |  | the best app for students it helps me in my quiz of uni as well as presentation thanks |
| 123 | gp | ph/en | 2026-10-07 | 1 | explanation_quality | I don't know about others but this app makes the question feel even harder by missing the most important step making it confusing and making random steps , over explaining the same thing . As well as it takes so much tim |
| 127 | gp | ph/en | 2026-10-07 | 1 | ads_marketing | i can use my head, i clearly give up on life at this point. also while i am busy playing my game, this "gauth" ad comes and interrupts my play |
| 129 | gp | ph/en | 2026-10-07 | 1 | explanation_quality | It won't tell me how to do it correctly like it did before, and its too confusing too me to understand, not trying to be rude but I'll need u guys to work a little better. |
| 130 | gp | ph/en | 2026-10-07 | 1 | accuracy,subject_language_coverage | it's super bad it giving u wrong answers and the flash cards is doing little bit of number is only 56 the subject is long and kept giving me same subject I'm serious |
| 132 | gp | ph/en | 2026-10-07 | 1 | accuracy,ads_marketing | Too many ads and gets a lot of answers wrong. |
| 133 | gp | ph/en | 2026-10-07 | 1 |  | Soruların hepsini yanlış cevaplıyor ve anlatamıyor |
| 134 | gp | ph/en | 2026-10-07 | 1 | ui_feature_requests | Worst Academic app ever . Doesn't answer questions adds unnecessary questions forces you to listen to audio even when instructed not . Highly recommend YouLearn AI |
| 136 | gp | ph/en | 2026-10-06 | 1 | misunderstands_prompt | doesn't understand solutions I keep instructing it to give me the steps but still goes right to the answer , changed answers over and over . google is better |
| 137 | gp | ph/en | 2026-10-06 | 1 | misunderstands_prompt | AI is absolutely RUBBISH, the AI doesn't follow what Im trying to ask. The explanation is absolutely GARBAGE. Its either you fix this or have it permanently removed. Another one, it barely listens to you, it over complic |
| 138 | gp | ph/en | 2026-10-06 | 1 | paywall_limits | ❌❌This app is for education. At least it should have been free to use, but no, it costs money. In that case Gemini is a thousand times better. Because not all students have the money to spend on some AI tool; if they did |
| 145 | gp | ph/en | 2026-10-05 | 1 | ad_attacks_chatgpt | bad not good at all but ChatGPT is the best |
| 149 | gp | ph/en | 2026-10-04 | 1 | slow_network_bugs | every time I try to download it works but that I can't open it cuz it ain't downloading |
| 150 | gp | ph/en | 2026-10-24 | 2 |  | Not that great for a big study session. It can't handled much. |
| 153 | gp | ph/en | 2026-10-22 | 2 | slow_network_bugs | I'd like to say that the app sometimes kicks me out everytime I try to do a Quiz or anything else for that matter its been very disadvantaging |
| 157 | gp | ph/en | 2026-10-20 | 2 | subject_language_coverage | Okay, I downloaded the app and wanted to study from it, but when I searched for several languages, I couldn't find my language and I couldn't understand anything in the app. I hope they add more languages |
| 158 | gp | ph/en | 2026-10-18 | 2 | accuracy | Unreliable for complex tasks. The AI makes frequent mistakes with technical details, specifically when analyzing diagrams and maps. I had to correct the count of stream orders and first-order streams multiple times becau |
| 159 | gp | ph/en | 2026-10-16 | 2 |  | has so many easy tricks to learn for harder concepts. love it 😀 |
| 160 | gp | ph/en | 2026-10-16 | 2 | explanation_quality | this app is good but then I ask another question and it didn't answer it was usefully but i send it a picture of my work and then I ask to explain and it tell me and it said okay the first on it start at 5 it didn't and  |
| 161 | gp | ph/en | 2026-10-16 | 2 |  | this app is actually so annoying every time I ask for something it doesn't do what I ask for I recommend anything other than this app gauth is genuinely the worst app to use when your doing your work I wouldn't download  |
| 164 | gp | ph/en | 2026-10-14 | 2 |  | horrible its ai for a reason LMAMOAOOAOAO |
| 166 | gp | ph/en | 2026-10-13 | 2 |  | help answering a whole question paper not just one question per move |
| 173 | gp | ph/en | 2026-10-10 | 2 |  | this application is very good and helpful I am happy to have it |
| 175 | gp | ph/en | 2026-10-08 | 2 | ads_marketing,slow_network_bugs | why your ads can't be removed like,i can't press X at your ads bro I'm stuck here.. :((( |
| 180 | gp | ph/en | 2026-10-07 | 2 | accuracy | honestly the way the reviews hype this app up made me have high expectations but overall this app is not that good. constantly giving me the wrong answers even after correcting and following up with the app and it got to |
| 181 | gp | ph/en | 2026-10-05 | 2 | accuracy | Not too bad, but I have gotten so many answers wrong because the AI can't figure it out. Others end up right but don't explain well. |
| 183 | gp | ph/en | 2026-10-03 | 2 | slow_network_bugs | it's a good app but I don't think it's fully functioned it needs to be updated because it has few errors and when you ask it for help it only gives you the help that you need it doesn't summarise everything or for exampl |
| 193 | gp | ph/en | 2026-09-28 | 2 |  | I find this app helpful, I would like to encourage my fellow students to use this app 🥰 |
| 196 | gp | ph/en | 2026-09-26 | 2 | accuracy | whenever im having a hard time doing math i try to get a answer from gauth but i keeps giving me the wrong answers |
| 197 | gp | ph/en | 2026-09-26 | 2 |  | it's horrible when I snap my homework when I was using the app, the snap won't work and not letting me enter the app, I tried to Force stop it and it won't work, It works for me only one time. Pls fix your app. |
| 198 | gp | ph/en | 2026-09-26 | 2 |  | back in the days this was a bot now it changed its name to IA LOL |
| 201 | gp | ph/en | 2026-09-24 | 2 |  | it is reely helpfully and it explains every thing |
| 202 | gp | ph/en | 2026-09-23 | 2 | accuracy | It is ok, but sometimes it gives me the wrong answers. |
| 203 | gp | ph/en | 2026-09-23 | 2 | explanation_quality | very good nut it gives direct answers without any explanation |
| 205 | gp | ph/en | 2026-09-20 | 2 |  | I think this app should make it more easier and not add the payment one to level up |
| 206 | gp | ph/en | 2026-09-19 | 2 | accuracy | I hate the ai it's getting most of the things wrong |
| 207 | gp | ph/en | 2026-09-19 | 2 | slow_network_bugs,no_history_memory,subject_language_coverage | love this app, it’s like having a real tutor! To make it even better, please: Remove the 'grade level' prompt: It feels unnecessary and doesn't help with learning, cuz not everyone is capable for which grade they are in  |
| 208 | gp | ph/en | 2026-09-18 | 2 | explanation_quality | This thing was explaining so much like 3 paragraphs worth in a book and I telling it, I don't have that much space on my paper.It literally made me start crying now.My sorw throat , my head is hurting i told it to be mor |
| 211 | gp | ph/en | 2026-09-14 | 2 | accuracy | well I rated this two because sometimes they gave us wrong answers even if we send them the question again and again |
| 212 | gp | ph/en | 2026-09-14 | 2 |  | abhi to starting hai inshallah Aage dekhkar aur bhi writing karenge hi |
| 216 | gp | ph/en | 2026-09-08 | 2 |  | doing my things in Cape cod UK you're busy |
| 217 | gp | ph/en | 2026-09-08 | 2 | accuracy | hello? the thing they answered was wrong instead of 7 it was 13 i thought it was reliable |
| 218 | gp | ph/en | 2026-09-08 | 2 | accuracy,refusal_moderation | I don't care if I'm using the base form of this app, it shouldn't be getting simple math questions somehow wrong. I'm starting to doubt it's capabilities, as it not only questions my abilities, but the fact that it is us |
| 219 | gp | ph/en | 2026-09-08 | 2 |  | The AI is really dumb.You have to ask it multiple times so it could get it right For example, if you don't want an AI sentence to sound AI it would be hard to ask it to not make a AI sounding |
| 223 | gp | ph/en | 2026-09-05 | 2 | accuracy | Great for most questions but it has a MASSIVE Graph misread problem. |
| 224 | gp | ph/en | 2026-09-04 | 2 | subject_language_coverage | it doesn't work for grade 3 you need to grow up for |
| 227 | gp | ph/en | 2026-09-03 | 2 | slow_network_bugs | it is slow with the things thank you but I love your app |
| 229 | gp | ph/en | 2026-09-03 | 2 | accuracy | it's giving me the wrong answers I tried multiple times but it keeps giving me random numbers |
| 230 | gp | ph/en | 2026-08-31 | 2 | no_history_memory | yes, they make notes, and everything else, but, hear me out ok?, no chat history? the topic i studied on yesterday wasn't on my convo with gauth, i hope you notice this review and fix it. |
| 233 | gp | ph/en | 2026-08-27 | 2 | slow_network_bugs | Its so slow when i ask for the answers and sometimes it wont even show up dont trust those five stars theyre just promoting there company this is trash |
| 234 | gp | ph/en | 2026-08-26 | 2 |  | Kept not having correct answers and is bot helpful for studying. |
| 237 | gp | ph/en | 2026-08-25 | 2 | paywall_limits,ads_marketing | ive been using this app for quite awhile now ive watched it grow and chose it for its relative ease and lack of a pay wall. but now the greed is too a point its unusable, every 1-2 questions im promted a 30 second advert |
| 238 | gp | ph/en | 2026-08-25 | 2 | accuracy | I was using this to explain pre algebra and it got almost every answer wrong I uninstalled it I also failed that signment not recommended. |
| 240 | gp | ph/en | 2026-08-20 | 2 | accuracy | The Temu of AI apps! Soooo many wrong answers given! |
| 241 | gp | ph/en | 2026-08-19 | 2 | paywall_limits,slow_network_bugs | still good but weird. I'm using the free version of gauth as I do not have money for the premiums. it is saying that I ran out of gauth+ on the free version. I don't know if that's a bug but my app is updated to the late |
| 243 | gp | ph/en | 2026-08-05 | 2 | accuracy,explanation_quality,ads_marketing | Even though this is a learning app, it makes many mistakes. I'll input questions and it'll get most of the question incorrect or not answer the full question. When you try to add on and ask about what it missed, the stru |
| 244 | gp | ph/en | 2026-08-01 | 2 |  | this is nice app i work In this app I love this app ♥️ |
| 245 | gp | ph/en | 2026-07-31 | 2 |  | gauth is the app to help you with your assignments |
| 248 | gp | ph/en | 2026-07-17 | 2 |  | it's the best when it comes to well explanation for answers |
| 249 | gp | ph/en | 2026-07-10 | 2 |  | thank your I have answer in my assignment amazing app |
| 250 | gp | ph/en | 2026-07-07 | 2 |  | sometimes it doesn't give me a answer so I can't do my homework |
| 254 | gp | ph/en | 2026-07-02 | 2 | accuracy | I'm sorry but this is just extremely annoying. As much as I found this app helpful it keeps getting the most basic questions wrong. |
| 256 | gp | ph/en | 2026-06-29 | 2 | accuracy,paywall_limits,ads_marketing | I have so many complaints about this app 1.it gets most things wrong 2.the ads they have every second I scan smth the ads interrupt. 3when you scan smth it has a watch a ad feature or go unlimited 4.or it will take forev |
| 258 | gp | ph/en | 2026-06-22 | 2 |  | can't even give you what you want even if you try to prompt it step by step |
| 260 | gp | ph/en | 2026-06-20 | 2 |  | this is a good educational app that can help thousands of pupils struggling with their school works, i think it is a great app. |
| 261 | gp | ph/en | 2026-06-20 | 2 |  | It's really good and helpful. In the aspects of understanding, it is good and breaks it down in crumps for easy learning |
| 263 | gp | ph/en | 2026-06-12 | 2 |  | this is my best general science curse helper, I rate it the best app, good for beginners and advanced student also I will recommend this to everyone. |
| 265 | gp | ph/en | 2026-06-08 | 2 |  | it brings out the exact point of the question but sometimes it doesn't |
| 267 | gp | ph/en | 2026-06-08 | 2 | accuracy | sometimes it gives false answers but it's better though |
| 268 | gp | ph/en | 2026-06-08 | 2 | accuracy,paywall_limits | disgusting app only right 1 out of 3 times I use if for my hw and then the answers are wrong and now im failing and its every second im going to the next question there's and add talking abt how gauth plus can help I did |
| 269 | gp | ph/en | 2026-06-06 | 2 | accuracy | It always gets answers wrong on purpose when you have the app for more than a month. You shouldn't have to uninstall and reinstall an AI app just to get better accuracy. |
| 271 | gp | ph/en | 2026-06-04 | 2 | accuracy | it's lovely but some answers are wrong and make it harder to finish the assignment |
| 272 | gp | ph/en | 2026-06-03 | 2 |  | uh, so great if you want 80s it 90s in any class but band 😭 it got 4 out of 10 questions right |
| 275 | gp | ph/en | 2026-05-31 | 2 | ui_feature_requests | the app was good at first but like it can only teach you with the voice or you can really really understand you well for like 1 day |
| 277 | gp | ph/en | 2026-05-30 | 2 |  | i give this because it don't continue the question you give it but it is good 👍 |
| 278 | gp | ph/en | 2026-05-29 | 2 |  | we would like to ask questions and get answers |
| 281 | gp | ph/en | 2026-05-26 | 2 | accuracy,explanation_quality | it always takes too long to answer and gives the wrong answers all the time I don't recommend |
| 282 | gp | ph/en | 2026-05-23 | 2 | accuracy | it's great at written questions but once a graph or any image is involved it gets it completely wrong which I find very annoying |
| 284 | gp | ph/en | 2026-05-23 | 2 | no_history_memory | I like it, but the ai forgets everything that I took a picture of, saying "can you provide the question" I don't understand |
| 286 | gp | ph/en | 2026-05-22 | 2 |  | not may Rong answer in all the questions |
| 287 | gp | ph/en | 2026-05-21 | 2 |  | Nah.. Its not the best.. I would prefer chatgpt than gauth... Reason is being said it doesn't wanna give me a proper answer!!. |
| 289 | gp | ph/en | 2026-05-21 | 2 | paywall_limits | would be a lot higher bc the app is great other than they ask me to go to premium every other picture I put into it. |
| 294 | gp | ph/en | 2026-05-17 | 2 |  | jo pouchti wo to batata bhi Nahi ha baqwas ha |

### Gauth — Google Play English GLOBAL 4–5★ (≥60 ký tự) (n=300)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 7 | gp | ph/en | 2026-10-24 | 4 |  | pretty good but the problem is it is limmited and needs money |
| 9 | gp | ph/en | 2026-10-24 | 4 | explanation_understanding | it's amazing it explains things step by step..n l actually understood this equation for the first time |
| 11 | gp | ph/en | 2026-10-24 | 4 | helpful_homework | I love this app , helping me alot when I'm struggling with maths 🤩 |
| 17 | gp | ph/en | 2026-10-24 | 4 | helpful_homework | this really helps me it just should give you more daily tries |
| 22 | gp | ph/en | 2026-10-23 | 4 |  | it is good but I think it should have a talk bar to communicate directly without typing but it's nice |
| 23 | gp | ph/en | 2026-10-23 | 4 | helpful_homework,explanation_understanding | I love it it helps me and explains step by step if I don't understand my question |
| 32 | gp | ph/en | 2026-10-23 | 4 | accurate_correct | this app is very reliable if you're struggling with your academics but the problem is the AI is not giving people very precise answers to most questions but it's still a good app 👍 |
| 36 | gp | ph/en | 2026-10-23 | 4 | helpful_homework,explanation_understanding,free_noads | it really good I love it it helps understand the questions well thx and it also free |
| 37 | gp | ph/en | 2026-10-23 | 4 | exam_prep_tools | it's very good it's just when you make quizzes you have to write it every time |
| 38 | gp | ph/en | 2026-10-23 | 4 |  | At first, I thought this app was fake, but it’s actually legit! I never expected it to be this good. It runs super smoothly, so you should give it a try |
| 44 | gp | ph/en | 2026-10-22 | 4 | helpful_homework,fun_engaging | it's a very helpful app and I enjoy using it but it would be better if it had a voice assistant |
| 45 | gp | ph/en | 2026-10-22 | 4 | free_noads | nice application, but not free. Even though using your data, not offline! at least, since data is used. why not let it be! |
| 46 | gp | ph/en | 2026-10-22 | 4 | helpful_homework,fast_easy | sangat mudah dipakai dan sangat membantu juga bermanfaat,saya sarankan pakai ini teruss untuk belajarrr |
| 52 | gp | ph/en | 2026-10-22 | 4 | explanation_understanding,tutor_teacher_like,free_noads | Gauth is a best app I would recommend for anyone it actually is a FREE Tutor whenever u don't understand a concept it'll go through it with u until u fully understand and will encourage you so gauth it's 1000/10 |
| 57 | gp | ph/en | 2026-10-21 | 4 | helpful_homework | to be honest this app is great I used many apps but this app is more helpful 🙂🙂 |
| 60 | gp | ph/en | 2026-10-21 | 4 |  | kadang kadang memang kalo pelajaran lain jawabannya salah tapi kalo urusan pelajaran pelajaran berat kayak mtk, fisika atau yang lain bagus bagus aja. Overall bintang 4 |
| 73 | gp | ph/en | 2026-10-20 | 4 | helpful_homework,exam_prep_tools | It helps with homework and Study and prepare for exams just try it |
| 74 | gp | ph/en | 2026-10-20 | 4 | helpful_homework | Straight to the point and very useful and meaningful explanations. |
| 79 | gp | ph/en | 2026-10-20 | 4 | explanation_understanding,grades_improved | It explains a lot like really. You should use it l promise you might pass in the next passing weeks☆☆ |
| 81 | gp | ph/en | 2026-10-20 | 4 |  | it is very clear and it answers questions very clearly no matter how many times you ask it. |
| 83 | gp | ph/en | 2026-10-20 | 4 | explanation_understanding,tutor_teacher_like | its actually good and im happy its still my first time cuz in tge future I may give it a five but for now im very happy with this it explains very well (better than my teacher honestly) |
| 85 | gp | ph/en | 2026-10-19 | 4 |  | you don't have to set a limit for sending images to ask questions |
| 89 | gp | ph/en | 2026-10-19 | 4 | helpful_homework,accurate_correct,tutor_teacher_like | it can be right but its correct my teacher say my answer is right she or he is helpful |
| 90 | gp | ph/en | 2026-10-19 | 4 | helpful_homework | I find this app very helpful it has really helped me to solve many maths problems |
| 91 | gp | ph/en | 2026-10-19 | 4 | exam_prep_tools | it great app for learning maths but I am for sri Lanka so I can't use this for anything else because I am Sinhala medium so it would be even better if add Sinhala too in the next update make a bit because my last term ex |
| 93 | gp | ph/en | 2026-10-19 | 4 | helpful_homework | it's a every helpful app that helps with homework okay about school and so many |
| 94 | gp | ph/en | 2026-10-18 | 4 | helpful_homework | it is very helpful I thought it was just fake when I always see it as an advet until I install it it is very good especially on Mathematics 😎🙌 |
| 97 | gp | ph/en | 2026-10-18 | 4 | helpful_homework | it's very important that you learn cause at the end it's helpful |
| 101 | gp | ph/en | 2026-10-18 | 4 |  | sometimes it lags and gives you the wrong answer and acts dumb rarely but it's really good I got my math to a 50 to 70!! |
| 102 | gp | ph/en | 2026-10-18 | 4 |  | good but could require voice to listen to and then do the work |
| 111 | gp | ph/en | 2026-10-17 | 4 |  | I wish Manny Ais could work out the answer at the same time but I know the company want to make profit so the new feature I am saying yeah 💯 will be on low models but not toooo low and high version of the ai model e.g. G |
| 123 | gp | ph/en | 2026-10-16 | 4 |  | it's a nice app. it solves problems very easily and clearly. |
| 127 | gp | ph/en | 2026-10-16 | 4 | notes_library | it's a great studying tool. But we can't chat directly with the AI without sending a picture of a problem to solve or notes for studying. |
| 128 | gp | ph/en | 2026-10-16 | 4 |  | This app is great for homework. Some answers can be wrong if you don't scan it properly. |
| 130 | gp | ph/en | 2026-10-16 | 4 | helpful_homework,fast_easy | It is very helpful for you to learn in everything. And it helps you learn fast |
| 139 | gp | ph/en | 2026-10-15 | 4 | helpful_homework,exam_prep_tools | it's super helpful and my quizs, summatives went much higher then before |
| 146 | gp | ph/en | 2026-10-15 | 4 | helpful_homework,explanation_understanding | i really love this app, it's very helpful. But the only problem is that it doesn't have arabic, so i need to rewrite the homework or the things i want to understand in english then take a pic of it. I hope you guys add m |
| 149 | gp | ph/en | 2026-10-14 | 4 | helpful_homework | this app helped me to study, and I did not know how to study 🙃 |
| 151 | gp | ph/en | 2026-10-25 | 5 |  | This is good. I will stop using any other AI apart from this one. |
| 153 | gp | ph/en | 2026-10-25 | 5 | helpful_homework | wooooo! I think the app was fake but damn it is very helpful 👏👏👏👏 |
| 156 | gp | ph/en | 2026-10-25 | 5 | helpful_homework | It's literally amazing! I was searching for an application by which I can easily solve any kind of mathematical problems as I am a student. This application helped me a lot at solving mathematical problems! It's really a |
| 157 | gp | ph/en | 2026-10-25 | 5 | exam_prep_tools | Bagus bat cik bisa GUA gas pdhl dh dikit waktu ujian dengan ini |
| 160 | gp | ph/en | 2026-10-25 | 5 |  | this app is like Diamonds. it's hard to find it but if you do, it massively impacts your life towards a better finish line |
| 169 | gp | ph/en | 2026-10-25 | 5 | helpful_homework,exam_prep_tools,tutor_teacher_like,fast_easy,notes_library | helps with complex maths problems very effectively.It helped me cover my syllabus within a day that was fast.I liked it. But I want to save my Flash cards,notes and explanations to review again if I visit,instead of rest |
| 175 | gp | ph/en | 2026-10-25 | 5 | helpful_homework | it helped me a lot! Now I can answer the questions without struggling! |
| 177 | gp | ph/en | 2026-10-25 | 5 |  | i like this is a study app now when we don't good at Ex:englis math |
| 183 | gp | ph/en | 2026-10-25 | 5 | helpful_homework,explanation_understanding | It's a very helpful app for all school ages! It explains work simply and helps you understand concepts with ease. Definitely recommend!! 😁 |
| 192 | gp | ph/en | 2026-10-25 | 5 | helpful_homework | even if I study math in french it's very helpful if I know basic English love it sm !! I saw it on a ad and try it , didn't expect it will work 💗 |
| 196 | gp | ph/en | 2026-10-25 | 5 |  | well so far I have seen something that will assist me achieve my goals |
| 197 | gp | ph/en | 2026-10-25 | 5 |  | vxxx wwwwwwxxxxxxxcxxxxxccx Indian blue film Indian blue film |
| 198 | gp | ph/en | 2026-10-25 | 5 |  | this appk is best for solving maths physics chemistry and economics |
| 210 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,grades_improved,exam_prep_tools | this helps me a lot of math and English, I loved it I could pass the exam of class 6 |
| 211 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,explanation_understanding | gauth is very helpful and make you understand what you where stuggling to know guath always by your side to help i'm verry happy to use this thank you very much for the help you had give me |
| 212 | gp | ph/en | 2026-10-24 | 5 |  | amazing I just hope it's gonna keep showing me the answer's I'm lazy babes ^•^ |
| 225 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,exam_prep_tools | This ai is not rlly ai that gives answers. It accually help you solve the sums with explanation and quizes |
| 227 | gp | ph/en | 2026-10-24 | 5 |  | It's bewildering knowing that I don't want to study anymore as long as you are with God everything wd be possible |
| 232 | gp | ph/en | 2026-10-24 | 5 |  | 𝐼𝑡 𝑖𝑠 𝑎 𝑔𝑜𝑜𝑑 𝑠𝑡𝑢𝑑𝑦 𝑎𝑝𝑝. 𝑓𝑖𝑟𝑠𝑡 𝑖 𝑠𝑎𝑦 𝑡𝒉𝑖𝑠 𝑖𝑠 𝑎 𝑏𝑒𝑑 𝑎𝑝𝑝 𝑏𝑢𝑡 𝑖𝑚 𝑑𝑜𝑤𝑛𝑙𝑜𝑎𝑑 𝑖𝑚 𝑜𝑝𝑒𝑛 𝑎𝑝𝑝 𝑎𝑛𝑑 𝑖𝑚 𝑞𝑢𝑒𝑠𝑡𝑖𝑜𝑛 𝒉𝑖𝑠 𝑎 𝑔𝑜𝑜𝑑 𝑎𝑛𝑠𝑤𝑒𝑟 𝑖𝑚 𝑗𝑢𝑠𝑡 𝑠𝒉𝑜𝑐𝑘𝑒𝑑 . 𝐼𝑚 𝑏𝑒𝑙𝑖𝑒𝑣𝑒 𝑑𝑜𝑛𝑡 𝑗𝑢𝑑𝑔𝑒 𝑏𝑦 𝒉𝑒𝑟 𝑜𝑢𝑡𝑒𝑟 𝑎𝑝𝑝𝑒𝑎𝑟𝑎𝑛𝑐𝑒 |
| 245 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,explanation_understanding,tutor_teacher_like | this app is a total Life saver whenever I do t understand the teachers Method I Just go to gauth it explains very Carefully Its not money Hungry Unlike those other apps 10/10 recommend i recently just found this app I sh |
| 248 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,explanation_understanding,accurate_correct,tutor_teacher_like,fast_easy | It is so helpful this is my mom's phone and every time i ask any kind of question it answers quickly and correctly just like my book It talks gently or in a way that makes it clear. It is like a friend it understands any |
| 259 | gp | ph/en | 2026-10-24 | 5 | helpful_homework | really helpful and provides overview and explanations to answer |
| 263 | gp | ph/en | 2026-10-24 | 5 |  | this is so good app when I downloaded this app and using this app literally shock this app make me top in class and make me genius...🎀 |
| 264 | gp | ph/en | 2026-10-24 | 5 | helpful_homework | as a high school studet this app is very useful for me.i love it |
| 267 | gp | ph/en | 2026-10-24 | 5 |  | I don't want to lie but it's good for me specially when I get bored of solving |
| 270 | gp | ph/en | 2026-10-24 | 5 | explanation_understanding | I love this app because it don't gave the answer right away and it explain the step clearly |
| 274 | gp | ph/en | 2026-10-24 | 5 | helpful_homework | very useful 👌 it help me a lot but sometimes if I do a work of history and geography then I do english it gives me answer of history and geography |
| 275 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,exam_prep_tools | Hello Gauth Team I've realized that five stars could never be enough to express my gratitude for your amazing app. You have created something that genuinely helps students across so many subjects, and I cannot express ho |
| 277 | gp | ph/en | 2026-10-24 | 5 | helpful_homework,exam_prep_tools | It's so helpful app I have ever seen usually I don't write reviews but this app is very very helpful |
| 279 | gp | ph/en | 2026-10-24 | 5 |  | it's really good app l installed it because of Mihlali who advertised it keep on promoting him Thank u so much for the app.its really good |
| 284 | gp | ph/en | 2026-10-24 | 5 | accurate_correct,vs_competitor_better | It takes less time to solve problems and gives answers accurately. Gauth is way better than any other studying apps . You don't have to type the problems , you can just click the photo of a problem and your answer or sol |
| 294 | gp | ph/en | 2026-10-24 | 5 |  | I so much love this app, now I'm able to solve my problems in math |

### Knowunity — PH-identifiable (Taglish/PH-marker English 12m + Tagalog) (n=140)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | global-en/en | 2026-10-05 | 1 |  | Nag bago kana, hindi kana katulad ng dati |
| 1 | gp | global-en/en | 2026-09-24 | 1 | slow_network_bugs,no_history_memory | I HAVE MY SCRIPT READY NA SA CHAT HISTORY FOR MY REPORTING BUT ALL OF A SUDDEN NAG "IT SEEMS LIKE THE ENGINEER IS HAVING A COFFEE" SHT NAG C-CRAMMING KO BES I ONLY HAVE 3HOURS PARA SA AKONG 4 TOPICS NA REPORTING TAS NAGK |
| 2 | gp | global-en/en | 2026-08-13 | 1 | accuracy,no_history_memory | Mali-mali ang ibinibigay niya na information sa tuwing nag-tatanong ako about history |
| 3 | gp | global-en/en | 2026-08-02 | 1 | ads_marketing | puro ads every question, hindi na ako makafocus eh nakakapikon... |
| 4 | gp | global-en/en | 2026-07-27 | 1 | paywall_limits | I was hoping to get good grades while using this app for my studies, but I'm disappointed that I need a subscription to make a new study plan or make myself a new reviewer. It would be better if there is no limit so ever |
| 5 | gp | global-en/en | 2026-07-05 | 1 |  | may bayad |
| 6 | gp | global-en/en | 2026-06-16 | 1 | paywall_limits,subject_language_coverage | Honestly, as a senior high school student who doesn’t have any source of income and comes from a poor family, I only want to improve my grades. Knowunity is not the best app for a student like me. Although it is somewhat |
| 7 | gp | global-en/en | 2026-05-24 | 1 | paywall_limits | Fajna apka, pomaga w nauce, lecz dzięki ostatniej aktualizacji trzeba za WSZYSTKO płacić. Chciałam nauczyć się na sprawdzian, ale wprowadzono teraz energię, która odnawia się co 10 godzin, a sprawdzian mam za 2 dni?! 40  |
| 8 | gp | global-en/en | 2026-03-03 | 1 |  | di sya makagawa Ng quiz tas mabagal pa |
| 9 | gp | global-en/en | 2025-11-16 | 1 |  | po nowej aktualizacji źle jest mi się uczy fiszek zmieńcie to a ja zmienię ocenę na 5 |
| 10 | gp | global-en/en | 2026-10-05 | 2 | paywall_limits | as a Senior high shcool student coming from a financially struggling family, i must say this apps really works for me well, once, but things change when making quiz and flashcards are actually limited, so im writing my f |
| 11 | gp | global-en/en | 2026-07-26 | 2 | paywall_limits,slow_network_bugs | okay naman yung features niya. broad yung kayang i-cover na topics and ang daling intindihin ng materials na pino-provide niya. however, sobrang nababagalan ako sa pag-load ng page esp. when you reached level 6 and up—tu |
| 12 | gp | global-en/en | 2026-03-25 | 2 | misunderstands_prompt,cheating_dependency | this AI not follow your instructions 100% sometimes you ask or copy paste about something but ginawa nya ba namang quiz! instead of following my instructions! |
| 13 | gp | global-en/en | 2026-10-13 | 3 | paywall_limits | bota często trzeba poprawiać bo coś troche zmyśla, z czasem męczące to jest - kupiłam pro po to żeby mnie nauczyl, a wyszlo na to ze to ja go poprawiam wiele razy i za kazdym razem widze 'masz racje'. powinno byc na odwr |
| 14 | gp | global-en/en | 2026-10-12 | 3 | paywall_limits,community_notes_decline | it is actually helpful, easy to control, and there are various ways to study using it. such as quizzes, pre-tests, reviewers, and more. however, the tools are limited. it requires payment for studying without limits, eit |
| 15 | gp | global-en/en | 2026-10-12 | 3 |  | may bayad bes |
| 16 | gp | global-en/en | 2026-09-29 | 3 | paywall_limits | i'll be honest, i love the app so much as it helped me multiple times for my exams, schoolworks and sudden recitation... yet the app is starting to become a "pay to learn". i know you can get pro by inviting people to do |
| 17 | gp | global-en/en | 2026-09-10 | 3 | paywall_limits,subject_language_coverage | The app is REALLY good in general like fast responses, quick teaching, easy and understandable reviews and many more. The only part I dislike is when it comes to another language in a mock exam. I say that I want a Tagal |
| 18 | gp | global-en/en | 2026-08-26 | 3 | slow_network_bugs | ang Hirap gumawa ng acc idk why gusto ko lng namn makapag review gamit yung app na toh kaso parang ayw mag sign up Ng new acc |
| 19 | gp | global-en/en | 2026-08-26 | 3 | explanation_quality | actually I haven't started yet but kinda confuse bcs I'm shs HE or home economics and the choices are different I don't know how can I use and choose right now I might delete it because what's the point if I will use it  |
| 20 | gp | global-en/en | 2026-08-16 | 3 |  | Hindi ka agad bumubukas at kailan I update Ng maraming. beses |
| 21 | gp | global-en/en | 2026-07-05 | 3 |  | ampangit na ng app dami nilang tinanggal tapos need pa ng bayad lahat ano bayan akala ko student friendly |
| 22 | gp | global-en/en | 2026-07-04 | 3 |  | okay superganda actually nagustuhan ko pero na yung mga test is 2 in 1 days lang |
| 23 | gp | global-en/en | 2026-07-04 | 3 | paywall_limits,ads_marketing | this app is good I download this because we have a summative test this upcoming week July 6 2026 but I can't review well enough because of I keep getting a ads that saying I already reach a free text and I Need to pay to |
| 24 | gp | global-en/en | 2026-05-12 | 3 | subject_language_coverage | I downloaded this app a while ago but deleted it because of my phone's storage capacity. I noticed that it is currently on the previous senior high school curriculum. I want the new strengthened senior high school curric |
| 25 | gp | global-en/en | 2026-04-26 | 3 |  | it's nice but sometimes hindi sya kayang e pakita ang kanilang mo |
| 26 | gp | global-en/en | 2026-03-12 | 3 | accuracy,subject_language_coverage | is the best app for studying and making quizzes but there is something wrong. Every time i make a quiz it automatically translates to Filipino when i cant understand Filipino? It sucked because it was the time I needed i |
| 27 | gp | global-en/en | 2026-03-09 | 3 |  | Nawala yung notes creator |
| 28 | gp | global-en/en | 2025-11-03 | 3 | accuracy,slow_network_bugs | First of all, I really like that there are so many choices of reviewers to pick from. What I don’t like, though, is that when I take a quiz, it’s sometimes not based on the file I’m studying. So if there’s an error, I’ll |
| 29 | gp | global-en/en | 2026-10-23 | 4 |  | maganda |
| 30 | gp | global-en/en | 2026-10-17 | 4 |  | may mas matutunan pako dito kaysa SA iba |
| 31 | gp | global-en/en | 2026-10-15 | 4 |  | mejo nakakalito turo nya |
| 32 | gp | global-en/en | 2026-10-15 | 4 |  | 4 there's are some na Hindi pinapakita but God for studying I love this I'm |
| 33 | gp | global-en/en | 2026-10-13 | 4 |  | maganda naman |
| 34 | gp | global-en/en | 2026-10-01 | 4 |  | okay lang goods naman |
| 35 | gp | global-en/en | 2026-09-05 | 4 |  | maganda sia kaso may subscription 😔 |
| 36 | gp | global-en/en | 2026-09-03 | 4 | grades_improved,fast_easy | sobrang dali and nag ka honors ako |
| 37 | gp | global-en/en | 2026-07-20 | 4 | exam_prep_tools | LIVE LAUGH LOVE THE APP! ITS AMAZING! as a g7 student I'm not used to the pressure but with the app I've been improving with my tests and Recitation!!! I thank you knownunity for giving me ur best services. But, I have a |
| 38 | gp | global-en/en | 2026-03-15 | 4 | exam_prep_tools | it is so great because they can make you a reviewer for your exam but usually you can't use them always you need to create an another history |
| 39 | gp | global-en/en | 2026-02-10 | 4 |  | To be honest, it's a great app. I only used junior high, since there was no elementary school type. I'm an elementary student, I recommend you to add elementary, for students like me. Elementary school assignments, activ |
| 40 | gp | global-en/en | 2026-01-11 | 4 |  | may bayad pero, nakakatulog pa rin naman siyaa |
| 41 | gp | global-en/en | 2025-12-09 | 4 | exam_prep_tools | Tek sam krenula da koristim aplikaciju i vrlo sam zadovoljna za sad! Mnogo mi se svidja opcija flashcards i to sto sve zna sto je za moj razred. Bilo bi 5 zvezdica da pamti sve, ceo chat, ali odmah zaboravi posle 1 poruk |
| 42 | gp | global-en/en | 2025-12-02 | 4 |  | pwede walng bayad |
| 43 | gp | global-en/en | 2025-11-06 | 4 | accurate_correct,grades_improved,exam_prep_tools | Sa First Day exam ko binigyan nya ako ng mga tamang sagot kaya nakakuha ako ng mataas na scores pero sa Second Day puro mali na nakakuha ako ng mababa na score sa apat na exam ko. |
| 44 | gp | global-en/en | 2026-10-24 | 5 | helpful_homework | so useful nito Kasi instead of scrolling on FB or another apps it might help you if you are slow learner |
| 45 | gp | global-en/en | 2026-10-23 | 5 |  | ganda gamitin |
| 46 | gp | global-en/en | 2026-10-22 | 5 | helpful_homework,exam_prep_tools | it makes my school activities easier because of knowunity, because it help me to do my assignment and review for my upcoming quizes, summative test, and periodical test. |
| 47 | gp | global-en/en | 2026-10-22 | 5 |  | ang ganda neto sa mag update to kaya nya gumawa ng image super ganda neto guys highly recommend this aj |
| 48 | gp | global-en/en | 2026-10-22 | 5 |  | maganda po |
| 49 | gp | global-en/en | 2026-10-21 | 5 | grades_improved | sana d bigyan ng get upgrade hirap kase non |
| 50 | gp | global-en/en | 2026-10-21 | 5 |  | maraming salamat saiyo |
| 51 | gp | global-en/en | 2026-10-21 | 5 | helpful_homework,exam_prep_tools | i rate this over 5 because it helps me for my acads. overall it helps me with my brain on recall, reviewing, and etc. I've been using this app about 1 year! And I LOVE THIS APP SO MUCH FOR MATH AND OTHERS SUBJECTS<3 |
| 52 | gp | global-en/en | 2026-10-21 | 5 | exam_prep_tools,fast_easy | Mas madaling nakakapag review maganda gamitin |
| 53 | gp | global-en/en | 2026-10-21 | 5 | helpful_homework | very helpful siya Lalo na sa math na mahirap |
| 54 | gp | global-en/en | 2026-10-20 | 5 | helpful_homework,grades_improved,exam_prep_tools | This really helped me with my study, reviewing is easier because of this app. (Mas tumataas yung grades with the help of this app, 95% average ko first quarter palang, last year kasi second quarter kona na kamit yung ave |
| 55 | gp | global-en/en | 2026-10-19 | 5 | helpful_homework,exam_prep_tools | helped me with my summative tests 😝 |
| 56 | gp | global-en/en | 2026-10-19 | 5 |  | very nice naman sya , tapos mga bheee pwede kayo dito mag costumize ng profile ninyo like meee🥰🥰🥰🥰 |
| 57 | gp | global-en/en | 2026-10-16 | 5 | grades_improved | tumaas ang grade ko dito ying dating 79 naging 89 |
| 58 | gp | global-en/en | 2026-10-16 | 5 | explanation_understanding | maitindihan mo talaga siya |
| 59 | gp | global-en/en | 2026-10-15 | 5 | accurate_correct | galing nya lahat ng sagot ko tama |
| 60 | gp | global-en/en | 2026-10-15 | 5 | exam_prep_tools | gives me a reviewer plan |
| 61 | gp | global-en/en | 2026-10-15 | 5 | tutor_teacher_like | para sayang human lang na sumasagot tapos ang Ganda pa ng mga sagot nya compares sa chat gpt |
| 62 | gp | global-en/en | 2026-10-15 | 5 | exam_prep_tools,fast_easy | It was good and easy to use specially when making a reviewer it was 🔛🔝 |
| 63 | gp | global-en/en | 2026-10-14 | 5 | helpful_homework | maka help sya sa pag study dayun nice gamiton |
| 64 | gp | global-en/en | 2026-10-13 | 5 |  | maganda Ang sinasabi na answer mabalis pa itong sinasabi Ang sagut |
| 65 | gp | global-en/en | 2026-10-13 | 5 |  | nice siya |
| 66 | gp | global-en/en | 2026-10-13 | 5 | helpful_homework,exam_prep_tools | maganda sya tbh, tutulongan ka talaga nya pano mag study at mag review! |
| 67 | gp | global-en/en | 2026-10-12 | 5 |  | wala na me masabi kasi sobrang ganda talaga niya like me, char HAHAHHA |
| 68 | gp | global-en/en | 2026-10-11 | 5 | grades_improved | my grades are good na, try nyo nato |
| 69 | gp | global-en/en | 2026-10-11 | 5 |  | napa ungol ako sa ganda ng app na i2 |
| 70 | gp | global-en/en | 2026-10-10 | 5 |  | nice kaayo ang sirveci |
| 71 | gp | global-en/en | 2026-10-09 | 5 | grades_improved,exam_prep_tools,notes_library | i think is for review for studies use materials that make our subjects is to get higher score for exam,summative test and quiz i make sure get honor student |
| 72 | gp | global-en/en | 2026-10-09 | 5 |  | super ganda |
| 73 | gp | global-en/en | 2026-10-09 | 5 |  | amazing po |
| 74 | gp | global-en/en | 2026-10-08 | 5 | helpful_homework | it really helps me when it comes to my acads! |
| 75 | gp | global-en/en | 2026-10-08 | 5 |  | oki sana kaso daming pro na hindi pwede tska limit lang |
| 76 | gp | global-en/en | 2026-10-07 | 5 |  | ang galeng bro |
| 77 | gp | global-en/en | 2026-09-30 | 5 | helpful_homework,exam_prep_tools | sobrang ganda gamitin and talagang nakakahelp sya sa studies ko lalo na kapag may ire-review ako. |
| 78 | gp | global-en/en | 2026-09-24 | 5 | helpful_homework,exam_prep_tools,notes_library | this app is great! summarizes notes, and helps a lot for reviewers |
| 79 | gp | global-en/en | 2026-09-20 | 5 | helpful_homework,explanation_understanding,exam_prep_tools | helped me with my quizzes creates reviewer and sample quiz questions to practice my understanding |
| 80 | gp | global-en/en | 2026-09-09 | 5 | helpful_homework,explanation_understanding,exam_prep_tools | maangas siyaaaa, it helps me sa exam ko lalo sa quizzes may similarities naman and it improves my understanding sa nga subjects ko |
| 81 | gp | global-en/en | 2026-09-08 | 5 |  | Maganda sya gamitin at pampatalino |
| 82 | gp | global-en/en | 2026-09-07 | 5 | helpful_homework,exam_prep_tools | I totally love this app. It saved me from tests, presentations, and recitations. It is very nice and has a lot of features to help students like me. Thank you Knowunity Team! ❤ |
| 83 | gp | global-en/en | 2026-09-06 | 5 |  | nindot kaau siya gamiton kaon kay gamitonhaha |
| 84 | gp | global-en/en | 2026-09-03 | 5 |  | maganda Siya madami ka matututunan |
| 85 | gp | global-en/en | 2026-09-03 | 5 | explanation_understanding,exam_prep_tools | ang ganda nya, na gets ko agad kasi kasama na explanation, quiz, and pwede ka mag summary dito ang ganda talaga neto i recommend this sa mga nahihirapan sa mga lesson |
| 86 | gp | global-en/en | 2026-09-02 | 5 | exam_prep_tools | Very nice app! It's good for reviewers and quizzes. |
| 87 | gp | global-en/en | 2026-09-02 | 5 | fun_engaging | it's so fun dito lang ako ginaganahan mag aral |
| 88 | gp | global-en/en | 2026-09-02 | 5 | exam_prep_tools | Grabe mas nammemorize ko yung mga lesson, kasi mas mapapabilis yung reviewer mo if may test kayo |
| 89 | gp | global-en/en | 2026-09-01 | 5 | exam_prep_tools | peak ai reviewer |
| 90 | gp | global-en/en | 2026-09-01 | 5 | helpful_homework,exam_prep_tools | Nakakatulong talaga sya sa mga homework kahit busy Ka may practice quizzes for you. I really love this app |
| 91 | gp | global-en/en | 2026-09-01 | 5 |  | it's amazing i got better at Filipino even tho I was bad at it |
| 92 | gp | global-en/en | 2026-09-01 | 5 | helpful_homework,exam_prep_tools | it's good for students who are struggling to make an reviewer,it will help u more organized in reviewing |
| 93 | gp | global-en/en | 2026-09-01 | 5 |  | cery very effective sya |
| 94 | gp | global-en/en | 2026-09-01 | 5 |  | Tangina ang galing ng app nato solid to men |
| 95 | gp | global-en/en | 2026-08-31 | 5 | grades_improved | nakaka proud biglang tumaas grades ko, walang halong oa |
| 96 | gp | global-en/en | 2026-08-31 | 5 | helpful_homework | Ganda nya gamiton tsaka nakakatulong promise |
| 97 | gp | global-en/en | 2026-08-31 | 5 | helpful_homework | it's so helpful 😀 like is this in legit 👍☺️nakaka help sya mag boost ng memorization ko,for lang ha baka esperansa ka jan eh charr✌️🫰eme |
| 98 | gp | global-en/en | 2026-08-31 | 5 | helpful_homework,explanation_understanding,exam_prep_tools | This app helps me with many ways! it summarizes my reviewer and explains more than my textbooks itself |
| 99 | gp | global-en/en | 2026-08-31 | 5 | exam_prep_tools,fun_engaging | fun to use and best for making reviewer for coming exams🌷 |
| 100 | gp | global-en/en | 2026-08-30 | 5 | explanation_understanding,exam_prep_tools | best app for when you have an upcoming exams, it can make practice test, quiz practice and flashcards, it also lets you understand the reviewer easier, you can just upload an picture of your reviewer then it will do ever |
| 101 | gp | global-en/en | 2026-08-30 | 5 | exam_prep_tools | this is so nice to use in school works or reviewers 😍✨ |
| 102 | gp | global-en/en | 2026-08-30 | 5 |  | knowunity thank you.medyo marami na ang natutunan |
| 103 | gp | global-en/en | 2026-08-29 | 5 | helpful_homework,exam_prep_tools | it helps me better now when my exams, quizzes, summative test will coming. |
| 104 | gp | global-en/en | 2026-08-28 | 5 |  | sobrang Ganda ng app natouhh promise Yung mga diko gets na lessons sa kanya kolang tinatanong tapos napapaliwanag nya ng maayoss kaya thankful Ako sa gumawa ng app natouhhh |
| 105 | gp | global-en/en | 2026-08-27 | 5 |  | Ang nice nya gamitin |
| 106 | gp | global-en/en | 2026-08-27 | 5 | helpful_homework,grades_improved,exam_prep_tools | ang ganda talaga ng app nito HAHAHAHAH nag sagot nako sa graded recitation, nag sagot pa ako ng 2 beses bago hindi na ako pinili. may exam bukas sana makapasa ako sa tulong neto |
| 107 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework,grades_improved,exam_prep_tools,fast_easy,free_noads | This app really helps me pass my exams, quizzes, and recitations. I love this app because it makes cramming faster and easier without stressing me out and also I didn't see any ads in this app and it run reliably without |
| 108 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework,grades_improved | Thanks for this app it help me a lot to learn, to my acads and to improve my grades this school year |
| 109 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework,fast_easy | It's a really good app especially us as a student because it helps us study easy and less hassle but the only problem is you need to bayad to get a pro:(but please next time don't make us pay:( |
| 110 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework | helped me study for the summative |
| 111 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework,exam_prep_tools | helps me alot in summative, research, quizzes, essays, assignments, and exams |
| 112 | gp | global-en/en | 2026-08-26 | 5 | exam_prep_tools | it's good no adds and it's good reviewer |
| 113 | gp | global-en/en | 2026-08-26 | 5 | helpful_homework,grades_improved,exam_prep_tools | THIS IS A COMPLETE 5 STAR NO COMPLAINS FR FR, This helped me in my studies, quizzes and reviewers! I got High scores in my quizzes or summative tests. THANK YOU KNOWUNITY🥹🥹🥹🥹 |
| 114 | gp | global-en/en | 2026-08-25 | 5 | helpful_homework,explanation_understanding,grades_improved,exam_prep_tools,notes_library | Knowunity helps me a lot and it actually gives me good grades and it helps me to understand lessons I can't understand, and it can make quizzes, reviewers, and notes, and to make those you can paste a link or a youtube v |
| 115 | gp | global-en/en | 2026-08-25 | 5 | helpful_homework,explanation_understanding,grades_improved,exam_prep_tools,tutor_teacher_like,notes_library,fun_engaging | Knowunity is a very recommended app for study. It help me a lot with my science homework because it has many notes from other kids. When I do not understand the teacher, I just look on the app and find clean summaries. I |
| 116 | gp | global-en/en | 2026-08-25 | 5 | grades_improved,exam_prep_tools,notes_library | this is good for reviewers or get some lecture notes I got 98 average on my grade because of knowunity |
| 117 | gp | global-en/en | 2026-08-24 | 5 | grades_improved,exam_prep_tools | Ang Ganda kasi palagi na akong nag re review dati Hindi nga ako nag re review simula Ngayon ay parang Ang galing galing Kuna para bang with highest honor at nagulat nga Yung mga friend ko dahil perfect palagi tapos palag |
| 118 | gp | global-en/en | 2026-08-21 | 5 | helpful_homework | at first I thought that it's not good since I just saw it in socmed platforms and I said that maybe it's fake, but when I tried it, I was likee WOAHHH! I just finished studying my lesson 1 and this app really helped me a |
| 119 | gp | global-en/en | 2026-08-21 | 5 | exam_prep_tools,fun_engaging | This is the first time I've truly enjoyed reviewing a paper- usually, reviewers tend to be quite lazy about reading and memorising. This experience made my brain feel more entertained and engaged. |
| 120 | gp | global-en/en | 2026-08-19 | 5 | helpful_homework,accurate_correct,grades_improved,exam_prep_tools,fast_easy,notes_library,fun_engaging | as a g7 PISAY student, I find this extremely useful, even though you gotta do some digging for your wanted notes, it still provides absolutely accurate information. I love how knowie can just summarize your stuff, give y |
| 121 | gp | global-en/en | 2026-08-18 | 5 |  | ok naman sya for Mee |
| 122 | gp | global-en/en | 2026-08-18 | 5 | exam_prep_tools | knowunity is the best for school reviewer and anything |
| 123 | gp | global-en/en | 2026-08-17 | 5 |  | maganda sya |
| 124 | gp | global-en/en | 2026-08-17 | 5 | exam_prep_tools | good for students who don't have time to make their own reviewers |
| 125 | gp | global-en/en | 2026-08-17 | 5 | helpful_homework | very useful sya kasi mas na gegets mo yung mga topic na hindi mo masyado ma gets |
| 126 | gp | global-en/en | 2026-08-15 | 5 | helpful_homework,exam_prep_tools,notes_library | the apps is good its help the student study more and have notes of everything like video,ppt, voice record and ur can also make a reviewer to you incoming exam can nake quiz to make you aprove in the study and more |
| 127 | gp | global-en/en | 2026-08-13 | 5 | exam_prep_tools | sobrang ganda nya, magagamit mo talaga sya sa pag r-review |
| 128 | gp | global-en/en | 2026-08-11 | 5 |  | Ang angas neto HAHAHAHAHAHAHA,best clutcherist |
| 129 | gp | global-en/en | 2026-08-10 | 5 | helpful_homework | life saver, ang ganda na app na ito |
| 130 | gp | global-en/en | 2026-08-08 | 5 |  | maganda ito for study |
| 131 | gp | global-en/en | 2026-08-05 | 5 | helpful_homework,accurate_correct,vs_competitor_better | my god i think it's over 1 million😱times better than dola hindi naman sa sinisiraan ko si dola,ngunit para sa akin ito talaga ang pinaka the best at super helpful na ai.❤️ lalong lalo na kapag magbibigay siya ng answer s |
| 132 | gp | global-en/en | 2026-08-04 | 5 | helpful_homework,exam_prep_tools,notes_library | Grateful to discover this such helping app that i don't need to take notes everytime i have a quiz this is so essential as a college student that saving it's time. It's not selfish and not that much limited when it comes |
| 133 | gp | global-en/en | 2026-08-03 | 5 | helpful_homework,exam_prep_tools | this is a nice app,she/he help me with my vocabulary,quiz, reviewer, anything |
| 134 | gp | global-en/en | 2026-08-03 | 5 | exam_prep_tools | THE BEST REVIEWER!! |
| 135 | gp | ph/fil | 2025-11-08 | 1 |  | hindi sya maintindihan |
| 136 | gp | ph/fil | 2026-07-25 | 4 | helpful_homework,exam_prep_tools | maaring siya makatulong sa reviewer mo at dagdagan kaalaman, kaya apat lang kasi baguhan lang ako at iba hindi ko pa alam pero maganda siya bilang guide |
| 137 | gp | ph/fil | 2026-10-14 | 5 | exam_prep_tools,fun_engaging | super ganda nya pwede sya pang review ang super ganda and cute ng character🥹😊🫶 |
| 138 | gp | ph/fil | 2026-08-30 | 5 |  | maganda |
| 139 | gp | ph/fil | 2026-08-29 | 5 | exam_prep_tools,fun_engaging | Maganda to na eenjoy ko yung mga quiz at natatandaan ko kaya download nyo na sulit to guys |

### Knowunity — App Store PH (10 most-helpful, web) (n=10)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | ios-web | ph/ | 2026-10-24 | 5 | helpful_homework,exam_prep_tools,fast_easy,fun_engaging | You Know? When I first met my Ipad when I first time I have my own Ipad I realize my school is just no AI Studying it's just through Pen And Paper but when I found out that many of my classes have 10 Quizzes, 2 Homeworks |
| 1 | ios-web | ph/ | 2025-12-01 | 5 | grades_improved,exam_prep_tools | So i have been using this App for months and then this month when i tried to create a quiz with 30 questions and 5 photos it created me a quiz with only 13 questions which is kinda sad and i thought it was just a one tim |
| 2 | ios-web | ph/ | 2026-10-08 | 5 | helpful_homework,grades_improved,exam_prep_tools,fast_easy,free_noads | If you need an app that could help you with your studies, this IS the app that you need, I’m a student that has been struggling due to my lack of focus and time management because of my phone, so I thought of a plan to h |
| 3 | ios-web | ph/ | 2026-09-16 | 4 | exam_prep_tools,free_noads | So basically, I like the app since it’s dynamic and flexible. But the problem is, I only get 1 energy, and chats need pro after 6 messages. It’s a bit annoying that everything needs pro. But, I like the quizzes, flash ca |
| 4 | ios-web | ph/ | 2026-08-28 | 5 | helpful_homework,grades_improved,exam_prep_tools | This might be the best studying yet tbh.. I recommend this app for studying for quizzes or exams! Next week is my exams and it really helping me out! Even tho im a very slow learner i just need to keep answering it! I re |
| 5 | ios-web | ph/ | 2026-07-20 | 5 | helpful_homework,grades_improved,exam_prep_tools,fast_easy,notes_library | Even if i don’t upgrade for premium i can still use it unlike other learning apps they will just gave me trials then kept on bragging about the premium until i cant use it without paying. This app is very useful for stud |
| 6 | ios-web | ph/ | 2026-08-12 | 5 | grades_improved,exam_prep_tools,free_noads | I LOVE THIS APP! Very good in learning about specific things even most study apps just use websites and teach you things that you don't even need! I love most of the features in this app especially the quizzes! Very good |
| 7 | ios-web | ph/ | 2026-09-17 | 5 |  | Hey knowunity your pop-up says that I can change the schedule anytime in the schedule settings, but I can’t find the settings. My class repeats Monday to Friday with fixed mode turned on. I would like to only edit Friday |
| 8 | ios-web | ph/ | 2026-07-02 | 4 | exam_prep_tools | It’s the perfect app for studying. However could you please enlighten us about it answering without content and it’s just showing the “pro answers” when i’m asking. I tried to do it many times but it still answering the  |
| 9 | ios-web | ph/ | 2026-07-30 | 3 | ads_marketing | First of all this is a very useful app for student like me, but today I don’t think so. This app literally downgraded adding ads and stuff and the answer just kept getting off the way you ask them questions and some answ |

### Knowunity — Google Play English GLOBAL 12m 1–3★ (≥40 ký tự) (n=324)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 2 | gp | global-en/en | 2026-10-20 | 1 | explanation_quality | because of waiting too long and his given answer is not probably correct |
| 3 | gp | global-en/en | 2026-10-20 | 1 | accuracy,paywall_limits | As soon as I payed for the yearly subscription, the app immediately started to get all problems wrong and stopped working. |
| 4 | gp | global-en/en | 2026-10-19 | 1 | accuracy,paywall_limits | the chat is very limited i spend all my chat just to correct knowy and still get it wrong i cant edit my chat bro make the chat longer or unlimited chats edit: knowunity is so stubborn that i want to remove a term but st |
| 5 | gp | global-en/en | 2026-10-19 | 1 | ads_marketing | vertraut mir Leute diese App ist katastrophal man will ordentlich lernen und hat mal paar mehr Fragen auf einmal muss man ganze Zeit zahlen und Werbung kommt ganze Zeit das nervt so dermaßen |
| 6 | gp | global-en/en | 2026-10-14 | 1 | paywall_limits | It shouldn't make you pay to understand the material. |
| 7 | gp | global-en/en | 2026-10-14 | 1 | slow_network_bugs | It can't generate a quiz me. Piece of shi. I shouldn't have wasted my time waiting for its loading. |
| 8 | gp | global-en/en | 2026-10-13 | 1 | paywall_limits | I am not buying pro to make two flashcards. |
| 9 | gp | global-en/en | 2026-10-13 | 1 | ads_marketing,slow_network_bugs | I noticed both ais and the study plan can't open or analyze YouTube links and transcripts,and it's from the latest update too?? |
| 10 | gp | global-en/en | 2026-10-12 | 1 | misunderstands_prompt | Sometimes not following the instructions |
| 11 | gp | global-en/en | 2026-10-12 | 1 |  | so dumb think morron is Tomorrow veryy stupid app🙄 |
| 12 | gp | global-en/en | 2026-10-12 | 1 | paywall_limits | you have to pay now? I'm honestly disappointed this app is actually good but paying no thank you, I'd rather fail than pay for anything online. |
| 13 | gp | global-en/en | 2026-10-11 | 1 | accuracy,ui_feature_requests | Don't get me wrong, I like the app but it annoys me that you don't have something in the settings to perhaps personalize the app, like how annoying and disturbing the curvy, wavy, uneven, ugly violet highlights! It trigg |
| 16 | gp | global-en/en | 2026-10-08 | 1 | paywall_limits,slow_network_bugs,ui_feature_requests | it won't allow me to upload multiple pic I already paid my subscription, don't bother downloading this app |
| 18 | gp | global-en/en | 2026-10-07 | 1 | paywall_limits | was really helpful with helping me understand my whole chemistry class until they added a limit and a pay wall to the amount of questions you can scan |
| 19 | gp | global-en/en | 2026-10-05 | 1 |  | Nag bago kana, hindi kana katulad ng dati |
| 20 | gp | global-en/en | 2026-10-05 | 1 |  | So sad they changed the amount of photo uploads. this app used to be a one stop shop, but now I have to find something different |
| 21 | gp | global-en/en | 2026-10-05 | 1 | paywall_limits | It was honestly a solid app until I was taking my calc II finals and once the update rolled out it locked me out from snapping more pics for help and basically paywalled the app. Wouldn't recommend to anyone, at least fo |
| 23 | gp | global-en/en | 2026-09-29 | 1 | paywall_limits | I'm supposed to give it 5 stars, but the new update need a pro to have another conversation. as a student, maybe you should remove the limited conversation because not all can buy the pro |
| 24 | gp | global-en/en | 2026-09-29 | 1 | paywall_limits | such a shame.. I've got this app and loved it when it was unlimited. now everything is about paying for PRO. Like no, I'm not paying for PRO just because I reached the limit. I also don't want to wait 3 whole damn hours  |
| 26 | gp | global-en/en | 2026-09-24 | 1 | slow_network_bugs,no_history_memory | I HAVE MY SCRIPT READY NA SA CHAT HISTORY FOR MY REPORTING BUT ALL OF A SUDDEN NAG "IT SEEMS LIKE THE ENGINEER IS HAVING A COFFEE" SHT NAG C-CRAMMING KO BES I ONLY HAVE 3HOURS PARA SA AKONG 4 TOPICS NA REPORTING TAS NAGK |
| 27 | gp | global-en/en | 2026-09-23 | 1 |  | teribil ii explic ceva si rezolva altceva si ii mai explic odata si dupa nu inregistreaza conversatia si trebuie sa explic IAR mai bine merg fara teme imi bat capul degeaba ca oricum da gresit si nici nu copiaza bine |
| 28 | gp | global-en/en | 2026-09-22 | 1 |  | honestly it doesn't help me at all it just gets on my nerves and most of the time it just says bs |
| 29 | gp | global-en/en | 2026-09-21 | 1 | paywall_limits | Do you really need to upgrade and pay? It looks like they just wa t money, I thought it would help with studying, but it's just a waste of money |
| 30 | gp | global-en/en | 2026-09-21 | 1 | subject_language_coverage | I know this app might b great but I think it should have chinese as an option for studying other languages, that's all I have to say, there's a lot of mandarin chinse students who wished for an app that helped them and I |
| 31 | gp | global-en/en | 2026-09-20 | 1 | paywall_limits | It was great until they added the energy feature 😮‍💨 |
| 32 | gp | global-en/en | 2026-09-20 | 1 | accuracy | it kept getting a pretty obvious question wrong. what if I didnt know that and actually wrotw it down?? |
| 33 | gp | global-en/en | 2026-09-15 | 1 | paywall_limits | no chyba was cos pojebalo z tym ze energia jest ograniczona i trzeba placic zeby moc sie uczyc |
| 34 | gp | global-en/en | 2026-09-14 | 1 | paywall_limits | i loved it at first but then I realized yoy had to pay for a subscription, back then you didnt need to pay bring that back |
| 35 | gp | global-en/en | 2026-09-13 | 1 | ui_feature_requests | i don't like this app. we don't allowed to send large files 😏 i just want to review for my upcoming long quiz |
| 37 | gp | global-en/en | 2026-09-10 | 1 | paywall_limits | Used to love this app, but today I just opened it and basically everything you could have used before FOR FREE is now Pro only. Honestly I hate when apps do this its so annoying. |
| 38 | gp | global-en/en | 2026-09-06 | 1 | paywall_limits | bro this app is bad, u ask to make a mock exam and it shows 30% of the lessons you gave. and there is only less than 10 limited questions if that finishes you have to make a new conversation and resend the lesson. |
| 39 | gp | global-en/en | 2026-09-05 | 1 | explanation_quality,paywall_limits,unauthorized_charge_refund | I just got pro, and regret it ngl, first of all, the questions it gives me for the practice questions are too confusing to understand, it said "when" and the answers answered "what", 2nd of all, flashcards barely help wi |
| 41 | gp | global-en/en | 2026-09-03 | 1 | accuracy | The answers it gave me were wrong and kept insisting they were wrong and not right |
| 42 | gp | global-en/en | 2026-09-02 | 1 | paywall_limits | I thought there was no going to pay and when i click submit and grade and you need to buy something |
| 43 | gp | global-en/en | 2026-09-02 | 1 | accuracy,slow_network_bugs | I cannot log in or create an account; its always say " ops something went wrong pls try again later. ALWAYS I kept uninstalling/downloading this app |
| 44 | gp | global-en/en | 2026-08-30 | 1 | accuracy | DO NOT RECOMMEND!! i tried to make flashcards to review but it uses the wrong topic and i uploaded the images of the topic i wanted to have a quiz on its its completely different, back then it used to use the actual pics |
| 45 | gp | global-en/en | 2026-08-29 | 1 | accuracy,subject_language_coverage | Why's everyone praising this app? It gave me wrong studies and im lucky i was only one point from failing my exam. It definitely cannot comprehend what i tell it to do so. It gives out wrong studies, and it gave me the w |
| 46 | gp | global-en/en | 2026-08-28 | 1 | accuracy,explanation_quality,paywall_limits,slow_network_bugs | Knowunity has gaslit me, even with pro max it literally explains concepts to me incorrectly, for example I upload a file into it, an online handout, I ask it to explain part A but then it starts yapping variables that wa |
| 47 | gp | global-en/en | 2026-08-28 | 1 | paywall_limits | why needed money? does it thinks were rich? it's so expensive i will not rate it 5!😡 |
| 48 | gp | global-en/en | 2026-08-28 | 1 | paywall_limits | because I don't have money bro make it free |
| 49 | gp | global-en/en | 2026-08-28 | 1 | slow_network_bugs | I'm stuck at the logging I tried 5 times to reinstall the app but didn't work still stuck at the logging area account |
| 52 | gp | global-en/en | 2026-08-26 | 1 |  | Why this app kept updating, I just updated it and it needs to be updated again. |
| 54 | gp | global-en/en | 2026-08-26 | 1 | paywall_limits | PTS pay to study and takes 7 hours to refill emergy |
| 55 | gp | global-en/en | 2026-08-25 | 1 |  | knowunity cant read a file any kinds of file |
| 56 | gp | global-en/en | 2026-08-25 | 1 | accuracy | dont downlod this is very bad when im just siging up i cant even get in it said somethibg went wrong |
| 57 | gp | global-en/en | 2026-08-25 | 1 | paywall_limits | l don't want to study why lt have vip restrictions l just wanna learn |
| 58 | gp | global-en/en | 2026-08-23 | 1 | paywall_limits,subject_language_coverage | This all is good so far. however, if you're not a premium subscription you have to wait at least 15 minutes to get your answer from the ai chat. the material accurate to your search requires premium subscription. materia |
| 60 | gp | global-en/en | 2026-08-13 | 1 | accuracy,no_history_memory | Mali-mali ang ibinibigay niya na information sa tuwing nag-tatanong ako about history |
| 61 | gp | global-en/en | 2026-08-11 | 1 | accuracy | IT DOEST FOLLOW MY SOLUTION AND ANSWER WTH.... i kept asking about the math solution it just gave me a wrong answer |
| 62 | gp | global-en/en | 2026-08-07 | 1 |  | hate this app ain't helping me chatgpt and dola are better |
| 63 | gp | global-en/en | 2026-08-02 | 1 | slow_network_bugs | this app has become a pain. i used to love it but it has become so irritating because when i try to ask for a quiz, it is always stuck on generating but it does not actually generate a quiz. I try to reset the app but th |
| 64 | gp | global-en/en | 2026-08-02 | 1 | ads_marketing | puro ads every question, hindi na ako makafocus eh nakakapikon... |
| 65 | gp | global-en/en | 2026-07-28 | 1 | accuracy,paywall_limits | I don't find this helpful it have always an limit if typing or chat so if I'm doing review, I didn't understand because of limit and wrong answers of knowunity so I don't recommend to you to download this app |
| 66 | gp | global-en/en | 2026-07-28 | 1 | paywall_limits | This app has a limit, I fail my exam because of this. |
| 67 | gp | global-en/en | 2026-07-27 | 1 | paywall_limits | I was hoping to get good grades while using this app for my studies, but I'm disappointed that I need a subscription to make a new study plan or make myself a new reviewer. It would be better if there is no limit so ever |
| 68 | gp | global-en/en | 2026-07-27 | 1 | subject_language_coverage | app is bad, the ai is clueless and furthermore, the mock exams generated have nothing to do with the topics, you cannot even choose your exam board for them very silly AI app don't waste your time. |
| 69 | gp | global-en/en | 2026-07-26 | 1 | slow_network_bugs | this app does not let me log in it's just stuck loading |
| 70 | gp | global-en/en | 2026-07-26 | 1 |  | because knounity doesn't let me ask questions now |
| 71 | gp | global-en/en | 2026-07-22 | 1 | subject_language_coverage | When moving on to next questions, the AI couldn't process anything properly and stays into only one question/topic. It's overall good but with some adjustments on languages on the region. It's just like Gemini but with m |
| 72 | gp | global-en/en | 2026-07-22 | 1 | accuracy,misunderstands_prompt,slow_network_bugs | app is slow af and interrupts your studying, also gets nearly all information wrong from my files and does not understand my instructions clearly. do better! |
| 74 | gp | global-en/en | 2026-07-06 | 1 | paywall_limits,subject_language_coverage | it's kinda disappointing that almost every study app has subscription to pay. As a grade 9 student who doesn't own a cash in a digital app and poor family, it is hard to learn without study apps and have to pay just to h |
| 76 | gp | global-en/en | 2026-07-02 | 1 |  | Questa app non riesce neanche a aiutare con un semplice argomento grazie alla sua AI che è la più stupida che abbia mai visto |
| 79 | gp | global-en/en | 2026-06-27 | 1 | paywall_limits,unauthorized_charge_refund | I am requesting a full refund of ₱1,290.00 for Knowunity Pro purchased June 24, 2026, 3:20 PM. This was an accidental purchase and I cancelled it immediately. URGENT: This money is intended for my brother’s hospital admi |
| 80 | gp | global-en/en | 2026-06-25 | 1 | accuracy | this ai is so stupid, it gives me wrong information, my project is messed up now. I worked so hard on it bro, not funny, i hate this, so stupid. |
| 82 | gp | global-en/en | 2026-06-21 | 1 | paywall_limits,slow_network_bugs | is it just my tab or well I can't open the app it freezes on the knowunity logo😭😭😭 |
| 83 | gp | global-en/en | 2026-06-16 | 1 | paywall_limits,subject_language_coverage | Honestly, as a senior high school student who doesn’t have any source of income and comes from a poor family, I only want to improve my grades. Knowunity is not the best app for a student like me. Although it is somewhat |
| 84 | gp | global-en/en | 2026-06-15 | 1 | ads_marketing | Druže svaki video ima reklamu sa ovu aplikaciju daj nemoj leba ti |
| 85 | gp | global-en/en | 2026-06-10 | 1 |  | Genel olarak kullanışlı ama sanırım test kısmında bir sorun var ben birinin 8 saniyede 5 tane soruyu okuyup cevaplıyabileceğini sanmıyorum lütfen test kısmını düzeltin (düzenleme sebebi ) sorunu belirtmeme rağmen uzun sü |
| 86 | gp | global-en/en | 2026-06-10 | 1 | paywall_limits | i just wanted to study for teh exam that i have tomorrow and this things wants money or ill have to wait 3 hours |
| 87 | gp | global-en/en | 2026-06-08 | 1 |  | gibt mir nur pur falsche Antworten, Geldgierig |
| 89 | gp | global-en/en | 2026-06-07 | 1 |  | An app using AI is enough of a factor for me not using the app in return |
| 90 | gp | global-en/en | 2026-06-02 | 1 | paywall_limits | it not free and not useful it was so lower then your ex |
| 91 | gp | global-en/en | 2026-05-26 | 1 | paywall_limits,ads_marketing | bez knowunity pro nie da się normalnie używać aplikacji, więcej jest niedostępne niż dostępne plus mega dużo reklam, nie polecam |
| 92 | gp | global-en/en | 2026-05-24 | 1 | paywall_limits | Fajna apka, pomaga w nauce, lecz dzięki ostatniej aktualizacji trzeba za WSZYSTKO płacić. Chciałam nauczyć się na sprawdzian, ale wprowadzono teraz energię, która odnawia się co 10 godzin, a sprawdzian mam za 2 dni?! 40  |
| 93 | gp | global-en/en | 2026-05-22 | 1 | accuracy | I asked somthing simple and it give me another wrong answer, i tried to study for my exam for tommorow but it's impossible |
| 94 | gp | global-en/en | 2026-05-13 | 1 |  | Please don't use AI in your learning apps, it hurts you and the environment. |
| 95 | gp | global-en/en | 2026-05-07 | 1 | paywall_limits,subject_language_coverage | it's good IF you pay, at the start not everything costs but then suddenly every single function is paid, if I had money for this type of things I would pay for a tutor not a stupid app that barely works, also as a studen |
| 96 | gp | global-en/en | 2026-04-27 | 1 |  | wont give me anything and keeps saying "what do you need help with in these files" after I sent it 3 times already, dont recommend |
| 99 | gp | global-en/en | 2026-04-16 | 1 | community_notes_decline | what happened to this app... was so much better before the AI |
| 101 | gp | global-en/en | 2026-04-06 | 1 |  | Uzas nista ne radi samo salje ono sto nisam trazila .Gubljenje vremena! Odgovara na pitanja koja nisam trazila odgovor samo rezultat trazim |
| 102 | gp | global-en/en | 2026-04-02 | 1 | paywall_limits | Didnt help me, I was struggling to review my science test and then i can only import three pictures? please fix, too much paywall |
| 104 | gp | global-en/en | 2026-03-23 | 1 | paywall_limits | lose je mnogo I jednako trazi da kupim pro verziju |
| 105 | gp | global-en/en | 2026-03-22 | 1 | ad_attacks_chatgpt,community_notes_decline | As someone whos been with this app since the literal beginning of its lifetime, the app has turned into genuine AI slop. We used to be able to get notes from real people in different formats that actually encouraged note |
| 106 | gp | global-en/en | 2026-03-21 | 1 | slow_network_bugs | This is a horrible app, when I started it was good but then it became laggy etc , I would write "hello" and the AI would give a quiz of something i didn't even ask for. |
| 107 | gp | global-en/en | 2026-03-17 | 1 |  | not good for promotion and not helping for your help!! |
| 108 | gp | global-en/en | 2026-03-09 | 1 | subject_language_coverage | "How should we call you?". That's just unforgivable poor English. I only hear foreigners and brain-rotted zoomers make that mistake. Uninstalling. |
| 109 | gp | global-en/en | 2026-03-04 | 1 | paywall_limits | The app is terrible, nothing is better than Chat GPT, very quickly asking to be upgraded to premium. Catastrophic. |
| 112 | gp | global-en/en | 2026-02-20 | 1 | subject_language_coverage | I kinda hate it cause if your grade 6 you can't pick grade 6 cause it's not there |
| 114 | gp | global-en/en | 2026-02-14 | 1 | paywall_limits,ads_marketing,community_notes_decline | Wenn man nicht für die Pro Version bezahlt hat, ist die App vollgestopft mit Werbung, welche nach jeder Aktion als Pop Up dazwischen kommt. Zusätzlich kommt die ganze Zeit, wenn man einen Lernzettel anschauen möchte, ebe |
| 116 | gp | global-en/en | 2026-02-11 | 1 | ad_attacks_chatgpt | Jak korzystałam z tego w 2022 roku to była naprawdę świetna aplikacja ,łatwe korzystanie dużo pomocnych i ładnych notatek, teraz to jest zwykły chat gpt tylko bardziej pod naukę, brak wartościowych notatek tak jak kiedyś |
| 117 | gp | global-en/en | 2026-02-11 | 1 | paywall_limits,ui_feature_requests,community_notes_decline | Bez snesu jest to, że te najlepsze notatki są płatne. Wszytkie które można zobaczyć bez premium są z totalnie innego tematu |
| 118 | gp | global-en/en | 2026-02-09 | 1 | misunderstands_prompt,subject_language_coverage | 0 stars this is probably the worst app I tried. It can't even do a simple task and just wasted my time. I was the one that was telling him what to do and not the over way. At one moment he started typing in a different l |
| 119 | gp | global-en/en | 2026-02-06 | 1 | paywall_limits | very absoulute horrible experience. I was trying to learn about some "HARD MATH EQUATIONS" and suddenly when I tried to chat ai to help ME! It said pay for premium so I can continue to chat. Horrible experience! Never tr |
| 120 | gp | global-en/en | 2026-01-31 | 1 | paywall_limits | I'm done with this app, why it has 4.7 ratings like why y'all so liar, maybe you're rich?? bro all I search you need to PAY bro what do you think to mee??? I'm just a student bro I don't have a app payment broo like what |
| 121 | gp | global-en/en | 2026-01-28 | 1 | accuracy,subject_language_coverage | It's not accurate. I wrote a whole exam paper, knowing I got around 13/20 and it says I got like 18-19/20 which is impossible for this subject. Don't recommend Also I get negative notifications, idk what impacts it may h |
| 122 | gp | global-en/en | 2026-01-26 | 1 | paywall_limits,unauthorized_charge_refund | absolute bs i paid for pro version it said that it cant make notes for me like i wanted but can sent me someone's notes and pro cant make notes of pictures you sent them also cold answers and cant really help (do not use |
| 124 | gp | global-en/en | 2026-01-23 | 1 | accuracy,paywall_limits,no_history_memory | just bought the pro knowunity the first uses/ days were good not until I really tried it the answers were incorrect, adding memory to this ai is a must |
| 125 | gp | global-en/en | 2026-01-22 | 1 | slow_network_bugs | it crashes and it's so lag not recommendable |
| 127 | gp | global-en/en | 2026-01-12 | 1 | subject_language_coverage | the ai is horrible when I ask it to make a quiz for this it makes something absolutely different and in another language |
| 128 | gp | global-en/en | 2026-01-09 | 1 | paywall_limits,unauthorized_charge_refund,slow_network_bugs | I canceled my subscription for a long time because it's not worth it and it suddenly charged my account and they won't give me a refund |
| 129 | gp | global-en/en | 2026-01-09 | 1 | community_notes_decline | it was an incredible app that I would use on the daily and recommend however since it is now mostly ai rather than other students it has been pretty useless and I am disappointed as I really loved this app and cannot fin |
| 130 | gp | global-en/en | 2026-01-02 | 1 |  | οι σημειώσεις καλές είναι αν κ μου πετάει άσχετα κ αυτά που είναι πιο κοντά σε αυτό που ψάχνω πρέπει να το πληρώσω κιόλας. Το chatbot τώρα πιο χαζό δεν έχω ξαναδεί πρέπει να του εξηγώ την άσκηση κ την κάνει συνεχώς λάθος |
| 131 | gp | global-en/en | 2025-12-30 | 1 |  | why i cant do more chating of studie time this is not good |
| 135 | gp | global-en/en | 2025-12-15 | 1 | no_history_memory | WORST APP, Couldn't even save the damn flashcard |
| 137 | gp | global-en/en | 2025-12-11 | 1 | paywall_limits,community_notes_decline | sehr enttäuschend. früher war die app ein lebensretter. inzwischen kann man die hälfte nicht mal ohne Pro öffnen. Pro hier pro da. Überall bezahlen. HALLO. WIR SIND SCHÜLER. wir kriegen nicht das geld zusammen, nur damit |
| 138 | gp | global-en/en | 2025-12-07 | 1 |  | edit: seit dem letzten Update ist es ein totales disaster geworden man konnte keine Klausuren mehr zum üben finden schlimmster downgrade ever 6.12.25 Außerdem sind die probeklausuren nicht realitätsnah an den eigentliche |
| 139 | gp | global-en/en | 2025-12-06 | 1 |  | Can't say much, but it lacks the most important features for any student. |
| 141 | gp | global-en/en | 2025-12-03 | 1 | paywall_limits | It's not for students, they still have to pay. |
| 142 | gp | global-en/en | 2025-12-02 | 1 | no_history_memory | I initially thought this was a good app, but I was disappointed. My effort in creating flashcards was wasted. If I hit the 'back' button even a little bit, the work I had just created isn't automatically saved or drafted |
| 144 | gp | global-en/en | 2025-11-30 | 1 | paywall_limits | why did I need to upgrade to continue chatting or asking for help in my study? you guys are so corrupt and we need to pay for continue chatting like be for real |
| 145 | gp | global-en/en | 2025-11-28 | 1 | paywall_limits,ad_attacks_chatgpt,community_notes_decline | It was great until most notes became premium (what even is the point of this app atp) and you added AI. If I wanted to use ai I would've used chatgpt because it's broader and free. Furthermore I don't engage with it beca |
| 146 | gp | global-en/en | 2025-11-25 | 1 |  | it keeps bringing up topics that are not suppose to be there |
| 147 | gp | global-en/en | 2025-11-23 | 1 |  | the summary bar/option was gone after I updated it today. that was the best part of this app and it's gone. Shouldn't the app be improved when it's updated????? |
| 148 | gp | global-en/en | 2025-11-20 | 1 | accuracy | i'm actually going to rate this 0 bcs it's not helpful at all. Everytme i send some photos (like homework) it always give me the wrong answer. Not a good explainer too. I only used this to check if my answers were correc |
| 151 | gp | global-en/en | 2025-11-18 | 1 | slow_network_bugs | I HATE THIS I DIDNT EVEN GET THE CHANCE TO TRY IT YET!!! IT WONT LET ME SIGN IN!!!!!!!! |
| 154 | gp | global-en/en | 2025-11-16 | 1 |  | po nowej aktualizacji źle jest mi się uczy fiszek zmieńcie to a ja zmienię ocenę na 5 |
| 156 | gp | global-en/en | 2025-11-04 | 1 | slow_network_bugs | This app sucks, creating an account takes long I'm stuck with the loading screen mind you my device is an upper midrange phone |
| 157 | gp | global-en/en | 2025-11-03 | 1 | slow_network_bugs | its good for finding notes related to my lessons but the app needs more improvements its crashing everytime i open it and doesn't generate the features in making flashcards |
| 159 | gp | global-en/en | 2025-10-28 | 1 | slow_network_bugs | I don't like this AI because when I signed in it said (This account doesn't exist do we even exist anyway) like....what we exist.....1/5 no explanation.....😡😡😡😡 |
| 160 | gp | global-en/en | 2025-10-27 | 1 |  | This app is cloned. Please remove all devices from this app. |
| 161 | gp | global-en/en | 2025-10-27 | 1 | slow_network_bugs | really dissapointed, couldnt use the app because it wouldnt create my account, just loads saying lets start with where your from and never finishes — even after 7 tries ! mad about this wasting my time. And i needed to s |
| 164 | gp | global-en/en | 2026-10-21 | 2 | misunderstands_prompt | wen i tell him something he is a bit stupid. like... u can tell him to do something and he will do another |
| 165 | gp | global-en/en | 2026-10-21 | 2 | paywall_limits | yea i love the app but I got a lot of pages to study so I got to send photos and like I can send max 7 or 8 and I got to pay or wait 5 hours which is is insane so I'll give it a 2 but I like it |
| 169 | gp | global-en/en | 2026-10-16 | 2 | paywall_limits | it was a good app until the premium and pro stuff came. |
| 170 | gp | global-en/en | 2026-10-15 | 2 |  | I opened this app and need to update from play in play store so I try and then I try 3 times but doesn't work automatic |
| 171 | gp | global-en/en | 2026-10-13 | 2 |  | devo aspettare 6 ore per mandare una foto cioè che cavolo pensate che siamo |
| 172 | gp | global-en/en | 2026-10-10 | 2 | paywall_limits | Dzieki temu podnioslam sie trch z ocenami (nie mam pro) a prawie ze wszystko jest platne i ciezko jest sie dostac do jakis fajnych notatek itp. |
| 173 | gp | global-en/en | 2026-10-08 | 2 | paywall_limits,ui_feature_requests | almost everything in this app needs to be payed. wdym that I can only upload 5 images to take a quiz and then after that i’m not allowed to take another quiz/upload images mainly because there’s a limit and you have to u |
| 174 | gp | global-en/en | 2026-10-05 | 2 | paywall_limits | as a Senior high shcool student coming from a financially struggling family, i must say this apps really works for me well, once, but things change when making quiz and flashcards are actually limited, so im writing my f |
| 175 | gp | global-en/en | 2026-10-01 | 2 | cheating_dependency,ui_feature_requests | Hello Knowunity team, I’d like to suggest adding a light/dark mode setting to the Knowunity app, including the chat feature. Some users may find one theme easier to read or more comfortable to use, depending on their sur |
| 176 | gp | global-en/en | 2026-09-24 | 2 | paywall_limits | Good app but if i can compare it to a game it's more like pay to win it is still useful in some sense but some features are just locked and its not like freemium like other ai. |
| 177 | gp | global-en/en | 2026-09-22 | 2 | paywall_limits | the bestest greatest app at first, after the update almost all the answers are pay to do your homework. 1/4 Answers. 😔😤😠😡💔 |
| 179 | gp | global-en/en | 2026-09-13 | 2 | accuracy,no_history_memory | this is a really good app and it does help me however sometimes when using it, it forgets or leaves out some information so because of this ,you wouldn't fully know all the information needed, also this is a bit rare but |
| 180 | gp | global-en/en | 2026-09-06 | 2 | paywall_limits | I hope this app is more convenient and free to all students, |
| 181 | gp | global-en/en | 2026-09-03 | 2 | paywall_limits | limited photo to make a quize and Flash card etc |
| 182 | gp | global-en/en | 2026-09-01 | 2 | paywall_limits | It was good but how do you expect minor student to have a money every month when broke student struggle. We rather use Ai than this app I'm sorry but It was good. |
| 183 | gp | global-en/en | 2026-08-31 | 2 | paywall_limits | I loved it before the update but now there's limited chats. I love studying and I have to restart the chat over and over again just to get the explanation I want. An Extra star just for the update tho. |
| 184 | gp | global-en/en | 2026-08-27 | 2 | paywall_limits | I really like it but this not the best app it needs us to pay for it and as for me coming from a poor family trying to help I recommend using another app that's like this without paying |
| 185 | gp | global-en/en | 2026-08-26 | 2 | paywall_limits,community_notes_decline | Went through many updates, was free and community based, they got paywalled hard and I left. Then I came back and it got rid of the paywalled, perhaps my favorite app to use at that time. Now it is reverting back and I'm |
| 186 | gp | global-en/en | 2026-07-27 | 2 | paywall_limits | You suck now. Before, I was able to quiz myself and ask something unlimited times and now there's suddenly a limit?? that sucks so much. i have a lot of upcoming test and I was able to ace it before because of you. but n |
| 187 | gp | global-en/en | 2026-07-26 | 2 | paywall_limits,slow_network_bugs | okay naman yung features niya. broad yung kayang i-cover na topics and ang daling intindihin ng materials na pino-provide niya. however, sobrang nababagalan ako sa pag-load ng page esp. when you reached level 6 and up—tu |
| 189 | gp | global-en/en | 2026-06-17 | 2 | paywall_limits,slow_network_bugs | this is the app y'all glaze? it's not even worth it. At the start it's reliable then when you use it more it starts to be all limited. would not recommend this app, as a student who struggles with internet, and money. |
| 190 | gp | global-en/en | 2026-06-16 | 2 | paywall_limits | I need to pay I thought it's free , I thought I don't need to pay 😭 , I'm super disappointed ☹️ |
| 192 | gp | global-en/en | 2026-06-09 | 2 |  | είναι πολύ καλή εφαρμογή αλλά δεν έχει Ολλανδία τα μαθήματα και νομίζω δεν αξίζει το hipe που του δίνεται. Συγνώμη ❤️❤️❤️❤️❤️ |
| 195 | gp | global-en/en | 2026-05-22 | 2 | paywall_limits,ads_marketing | Überall Werbung, nach externer werbung kommt Werbung fürs Pro-Modell. Viel Material ist hinter Pro-Modell verschlossen ,das ist einfach unglaubwürdig ,wie diese App durch Marketing und co. über die 2-3 Jahre degradiert h |
| 196 | gp | global-en/en | 2026-05-19 | 2 |  | I downloaded this morning and it seemed good but when I logged in I couldn't do anything |
| 197 | gp | global-en/en | 2026-05-15 | 2 | accuracy,explanation_quality | it was pretty good until it wasn't, I used to use this app all the time to study until after the update, it started just giving me the wrong answers over and over again back to back and leaving me confused |
| 198 | gp | global-en/en | 2026-04-27 | 2 |  | like the flash cards but the app AI thing is a little dumb |
| 199 | gp | global-en/en | 2026-04-21 | 2 | paywall_limits,ads_marketing,community_notes_decline | Das *war* eine sehr schöne App. Leider ist die aktuelle Version voll mit Werbung, damit das Entwicklerteam mit dem Fleiß der Uploader Geld macht. Man hat mit der Standartversion nicht Zugriff auf alle Lernzettel, das Pro |
| 200 | gp | global-en/en | 2026-04-20 | 2 | paywall_limits | Overall it's a good app for learning, but because almost every exercise must be unlocked by buying the "PRO" extention, it's been really a horrible time trying to learn from this so called "learning app". As of right now |
| 201 | gp | global-en/en | 2026-04-18 | 2 | paywall_limits | I love this app for studying but in recent days the knowunity pro price has been increasing. please understand that most users are probably students, so can you please make it student friendly again. ( I will give 5 star |
| 202 | gp | global-en/en | 2026-03-25 | 2 | misunderstands_prompt,cheating_dependency | this AI not follow your instructions 100% sometimes you ask or copy paste about something but ginawa nya ba namang quiz! instead of following my instructions! |
| 203 | gp | global-en/en | 2026-03-20 | 2 | paywall_limits,ads_marketing | I love the app for studying but it ONLY PRIORITIES THE USERS WHO PAY. I know this is a purpose of purchasing the pro version of the app but neglecting everyone will not benefit you. I prefer if the app treats everyone as |
| 204 | gp | global-en/en | 2026-03-16 | 2 |  | I changed it because the quiz feature dissapeared. I can't do a quiz from my notes, it's the only feature I use. |
| 205 | gp | global-en/en | 2026-03-16 | 2 | paywall_limits | idk why it has a limit to chat...like i need help with homework bruv |
| 206 | gp | global-en/en | 2026-03-05 | 2 | paywall_limits,subject_language_coverage | this app is soooo trash it wont even help me properly and u need need premium to study more and it cant even find my school |
| 207 | gp | global-en/en | 2026-02-22 | 2 | slow_network_bugs | This app is so slow. Its loading takes more the amount of time I spent on the app. It's not a connection problem coz my internet is okay while I use the other app similar to this. |
| 208 | gp | global-en/en | 2026-02-11 | 2 | accuracy,misunderstands_prompt,slow_network_bugs | This aplication is sooo bad, that I asked it to do something easy and it did it wrong. Its good for learning, but its soo bad for doing homework. Doesn't understand you and I fix the mistake that it made (like to do it a |
| 209 | gp | global-en/en | 2026-02-04 | 2 |  | I thought it was a good app but it dissapointed me,in grammar it just invents new rules that do not exist. |
| 210 | gp | global-en/en | 2026-01-20 | 2 |  | I used to love this app especially because of the summarizer. Please bring back the old summarizer function, it is better than the current function |
| 211 | gp | global-en/en | 2026-01-19 | 2 | paywall_limits | Ur app is good. The only problem is it is too greedy for money and subscription. This is supposed to be a student's app then why charge them for money on something that should be free💀 That's the reason I hate this app |
| 212 | gp | global-en/en | 2026-01-06 | 2 | paywall_limits | kinda useless when you're broke, but somehow useful (the free quiz generator) |
| 214 | gp | global-en/en | 2025-12-12 | 2 | accuracy | i have issues regarding the quizzing part. the choices, even tho i chose the the correct answer and even the system confirms it, the answer is still wrong because for example the options has 3 same answer and one differe |
| 215 | gp | global-en/en | 2025-12-12 | 2 | paywall_limits,slow_network_bugs,community_notes_decline | I miss the old knowunity without the AI, now everything has a paywall stuck on it and everything is connected to AI. I cannot find any good study notes on it anymore |
| 216 | gp | global-en/en | 2025-12-06 | 2 | ads_marketing,community_notes_decline | Es gibt tolle lernzettel aber die app selbst nervt unfassbar. bei der ganzen werbung fällt das konzentrierte lernen sehr schwer. und als schüler möchte man sich offensichtlich auch kein teures abo kaufen. das ai feature  |
| 217 | gp | global-en/en | 2025-12-03 | 2 | paywall_limits | when I started using the app almost everything was free. as time passed it started asking for money so I can take photos and stuff. I get it that as a business they need to make money but at this point this app can't be  |
| 218 | gp | global-en/en | 2025-12-01 | 2 | paywall_limits | it's horrible. when I first got it, I paid for nothing, now you have to pay for everything. it's stupid and annoying. |
| 219 | gp | global-en/en | 2025-11-25 | 2 |  | it gives a complicated answers. And doesn't really understand the matter of importance, such as informations. |
| 220 | gp | global-en/en | 2025-11-23 | 2 | paywall_limits | it was good once now you have to pay even to LOOK at notes which is crazy si ce you couldn't print or screenshots any notes before so reducing the number of notes u can look at is just crazy. I hate when money agry peopl |
| 221 | gp | global-en/en | 2025-11-19 | 2 |  | i made a mistake with logging in when it asked me am i robot and then it didn't allow me to solve it again saying too many request |
| 222 | gp | global-en/en | 2025-10-29 | 2 | paywall_limits,slow_network_bugs | The latest update made this app a pain to use if you are not paying for it, it's also kinda buggy. 1. Each exercise is worth 250 points, and the app gives you 1000, so only 4 exercises for the whole day. 2. It takes my p |
| 223 | gp | global-en/en | 2025-10-28 | 2 | paywall_limits,slow_network_bugs,cheating_dependency | It’s a great app and you can learn a lot from it. BUT most PDFs aren’t free, and it keeps crashing or lagging even though it’s fully updated. My Wi-Fi is stable and my device is fine, so clearly the problem isn’t me. I t |
| 224 | gp | global-en/en | 2026-10-25 | 3 | paywall_limits | its good but, i hate when we need to update the conversation , like we still need to unlock unlimited chat while we have a conversation with knowunity! pls remove it |
| 225 | gp | global-en/en | 2026-10-21 | 3 | paywall_limits | costs too much for pro and without pro you are not able to upload much of study material |
| 226 | gp | global-en/en | 2026-10-21 | 3 |  | na paka gandang gamitin madili ka lng ma toto |
| 227 | gp | global-en/en | 2026-10-20 | 3 | subject_language_coverage,ui_feature_requests | I'm studying in Germany but can't speak the language yet so I'm totally lost & understand nothing at all & its really stressful... I really want to get top marks in everything even though it's all in German. I wish KnowU |
| 230 | gp | global-en/en | 2026-10-15 | 3 | paywall_limits | It was good and all, It helped me learned fast. But the new update on "Quiz me" is now limited(and maybe there's more on the uodate). WHYYYYY?!!?? Make it without limit please, thanks. I just wanna learn faster with your |
| 232 | gp | global-en/en | 2026-10-14 | 3 | paywall_limits | It's so useful but you do need Pro to unlock more features what I just don't want is that your chat has a limit unless you get the pro. |
| 234 | gp | global-en/en | 2026-10-14 | 3 | paywall_limits | It's good for reviewing and stuff but I need more pro style |
| 235 | gp | global-en/en | 2026-10-13 | 3 | paywall_limits,ui_feature_requests | This App is really good at translating but I just HATE that chat Limit and I can't even send more than 3 images. It's too limited but It's still a good app anyway. And I wanna make Knowie personalized by giving them rule |
| 236 | gp | global-en/en | 2026-10-13 | 3 | paywall_limits | bota często trzeba poprawiać bo coś troche zmyśla, z czasem męczące to jest - kupiłam pro po to żeby mnie nauczyl, a wyszlo na to ze to ja go poprawiam wiele razy i za kazdym razem widze 'masz racje'. powinno byc na odwr |
| 237 | gp | global-en/en | 2026-10-12 | 3 | paywall_limits,community_notes_decline | it is actually helpful, easy to control, and there are various ways to study using it. such as quizzes, pre-tests, reviewers, and more. however, the tools are limited. it requires payment for studying without limits, eit |
| 238 | gp | global-en/en | 2026-10-12 | 3 | paywall_limits,subject_language_coverage | knowunity it's great!! somehow my grades are great!! but I don't have a pro knowunity to continue learning!!... |
| 241 | gp | global-en/en | 2026-10-11 | 3 |  | love it but WHY is it SO dumb? like im not a genius but the ai just makes mistakes and I have to tell it that no I got a different result and I did everything right and the ai says oh yeah you're right. maybe its just me |
| 243 | gp | global-en/en | 2026-10-10 | 3 | ui_feature_requests | how to remove vibration when I take the quiz it's annoying for me |
| 244 | gp | global-en/en | 2026-10-10 | 3 |  | C'est une bonne appli mais n'est pas 100% fiable |
| 246 | gp | global-en/en | 2026-10-09 | 3 | paywall_limits | I pretty much like the old update better because of the payment and that it had good features when it was not pay to use |
| 247 | gp | global-en/en | 2026-10-08 | 3 | paywall_limits | uhm it's good but there's energy ⚡if it's gone u have to wait more hours |
| 248 | gp | global-en/en | 2026-10-04 | 3 | paywall_limits | it a good ai app but I can't afford the one month pro because it expensive |
| 249 | gp | global-en/en | 2026-09-29 | 3 |  | mi manca il knowunity di prima. vorrei avere comunque la possibilità di comunicare con le altre persone |
| 250 | gp | global-en/en | 2026-09-29 | 3 | paywall_limits | i'll be honest, i love the app so much as it helped me multiple times for my exams, schoolworks and sudden recitation... yet the app is starting to become a "pay to learn". i know you can get pro by inviting people to do |
| 251 | gp | global-en/en | 2026-09-28 | 3 | paywall_limits | Knowunity has some really useful content and the app is generally nice to use, but a lot of the features are locked behind VIP. It’s frustrating when you find something you need and then can’t actually use it without pay |
| 252 | gp | global-en/en | 2026-09-26 | 3 | paywall_limits | One of the best apps for studying! One thing I'm concerned about is the free limits. How can a broke student prepare and study for an upcoming exam if the battery suddenly runs out 😭? Please maintain the unli quiz and th |
| 253 | gp | global-en/en | 2026-09-24 | 3 | paywall_limits | This app is amazing. it has helped me with mocks, revision and tests. you can create study plans and practise mocks. i would definately recommend. however this app constantly pushes you to go pro. for example there is a  |
| 254 | gp | global-en/en | 2026-09-10 | 3 | paywall_limits | It genuinely is a good app. I was starting to like it because it felt like I could use the app, not on all of its features with just a basic one. But once I start enjoying the free features, it won't let me use it now be |
| 255 | gp | global-en/en | 2026-09-10 | 3 | subject_language_coverage | Seams like a very promising app! Does not have Anatomy and Physiology, which is what I needed. The app seams fantastic though! |
| 256 | gp | global-en/en | 2026-09-10 | 3 | paywall_limits,subject_language_coverage | The app is REALLY good in general like fast responses, quick teaching, easy and understandable reviews and many more. The only part I dislike is when it comes to another language in a mock exam. I say that I want a Tagal |
| 258 | gp | global-en/en | 2026-09-06 | 3 | accuracy | im using it now and he can sent quiz thats good but some important detail in the lesson is not accurate |
| 259 | gp | global-en/en | 2026-09-06 | 3 | paywall_limits | It's good, but it's also expensive, yes I understand that it can cost a lot but most students can't use this app if you're just gonna limit it. |
| 260 | gp | global-en/en | 2026-09-02 | 3 | paywall_limits,subject_language_coverage | i kinda hate that it NEEDS PAYMENT because im still young and my parents don't let me pay something in online(my grammar sucks and english is not my first language so im sorry) also if i want something i need to ask for  |
| 261 | gp | global-en/en | 2026-09-01 | 3 | explanation_quality | I use this app to mark tests, make questions and set dates but the only problem I have is the AI marking something because it's confusing and it's not marking correctly. it misses questions and it's really frustrating. |
| 262 | gp | global-en/en | 2026-09-01 | 3 | subject_language_coverage | hi I Will Give this a 3 star because it does't know My Grade/Secton |
| 263 | gp | global-en/en | 2026-08-31 | 3 | paywall_limits | subscribing to pro is not convenient, i can't subscribe to pro |
| 264 | gp | global-en/en | 2026-08-27 | 3 |  | It's good for studying and making quiz but the biggest problem for me is that I can't send multiple photos of my lessons that I wanna study and quiz myself |
| 265 | gp | global-en/en | 2026-08-26 | 3 | paywall_limits | It's a good app the only thing i hate is subscription |
| 266 | gp | global-en/en | 2026-08-26 | 3 | paywall_limits | got an exam tomorrow, ran out of energy. man make that stuff unlimited if the exam is TOMORROW |
| 267 | gp | global-en/en | 2026-08-26 | 3 | slow_network_bugs | ang Hirap gumawa ng acc idk why gusto ko lng namn makapag review gamit yung app na toh kaso parang ayw mag sign up Ng new acc |
| 268 | gp | global-en/en | 2026-08-26 | 3 | explanation_quality | actually I haven't started yet but kinda confuse bcs I'm shs HE or home economics and the choices are different I don't know how can I use and choose right now I might delete it because what's the point if I will use it  |
| 269 | gp | global-en/en | 2026-08-25 | 3 |  | it help me a lot but there is not discuss from may teacher |
| 270 | gp | global-en/en | 2026-08-25 | 3 | paywall_limits | i need to pay to learn. im 11 years old and cant make any money. inoue school we never need to 0ay to learn |
| 271 | gp | global-en/en | 2026-08-25 | 3 | slow_network_bugs | the app is good and yeah, but everytime time I create a study plan IT ALWAYS gets stuck on the generating the last step or loading my PDFs. I am very sure my WiFi is strong, my phone has no problems, and I don't know why |
| 272 | gp | global-en/en | 2026-08-23 | 3 | paywall_limits | At first, this app has helped me in a lot of ways. But after months of using it, the pro came and it just messed up the app. Because I can't really use it anymore for I have to pay. Not everyone has money especially a st |
| 273 | gp | global-en/en | 2026-08-20 | 3 | no_history_memory | I cannot see my recent search in history |
| 274 | gp | global-en/en | 2026-08-17 | 3 | misunderstands_prompt,paywall_limits,subject_language_coverage | I have pro and it keeps writing summaries in different languages, such as russian, korean, etc. |
| 275 | gp | global-en/en | 2026-08-16 | 3 |  | I love this, this makes me lock in for my studying, but those Ada kinda uncomfortable but its really cool |
| 276 | gp | global-en/en | 2026-08-16 | 3 |  | Hindi ka agad bumubukas at kailan I update Ng maraming. beses |
| 277 | gp | global-en/en | 2026-08-15 | 3 | paywall_limits | its good but i hope it does not keep asking for an upgrade 😞 when the chat ot full it keeps asking its not kinda student friendly because student does not have money |
| 278 | gp | global-en/en | 2026-08-10 | 3 | ui_feature_requests | The large files cannot upload to make a study work out... |
| 280 | gp | global-en/en | 2026-07-26 | 3 | paywall_limits | There's a pro you have to buy it month(₱25.00per week) and year(72.00 per week) and takes 6 hours and 35 minutes to wait if you don't buy it. |
| 281 | gp | global-en/en | 2026-07-25 | 3 | paywall_limits | Good,helps me study but everytime I tried to use it again it makes me pay I thought this was a free app |
| 284 | gp | global-en/en | 2026-07-05 | 3 |  | ampangit na ng app dami nilang tinanggal tapos need pa ng bayad lahat ano bayan akala ko student friendly |
| 285 | gp | global-en/en | 2026-07-04 | 3 |  | okay superganda actually nagustuhan ko pero na yung mga test is 2 in 1 days lang |
| 286 | gp | global-en/en | 2026-07-04 | 3 | paywall_limits,ads_marketing | this app is good I download this because we have a summative test this upcoming week July 6 2026 but I can't review well enough because of I keep getting a ads that saying I already reach a free text and I Need to pay to |
| 287 | gp | global-en/en | 2026-06-27 | 3 | paywall_limits,slow_network_bugs | I used to love this app but now the new updates are dissapointing. Before you could do infinite exams and practice tests but now there is energy and that means i can only do a few tests and if i want unlimited energy i n |
| 288 | gp | global-en/en | 2026-06-26 | 3 |  | The app is good, but I hate that purple freak😠 I want a pink bird, because pink is good and pretty🥰 |
| 289 | gp | global-en/en | 2026-06-24 | 3 |  | This helps me fasten my learning and shorten my time spent studying. |
| 290 | gp | global-en/en | 2026-06-24 | 3 | community_notes_decline | love the notes and stuff but honestly miss the group chats. I was a Moderator and ambassador for a couple if years and I reslly enjoyed it. met so many friends that I otherwise would never have met. since then it has upd |
| 291 | gp | global-en/en | 2026-06-18 | 3 | paywall_limits,subject_language_coverage | I just put it 3/5 because I cannot pay the price😔my family is poor right now and if I say to them that pay me money they will think I'm a spoiled kid btw I'm grade 5 |
| 292 | gp | global-en/en | 2026-05-12 | 3 | subject_language_coverage | I downloaded this app a while ago but deleted it because of my phone's storage capacity. I noticed that it is currently on the previous senior high school curriculum. I want the new strengthened senior high school curric |
| 293 | gp | global-en/en | 2026-05-02 | 3 | accuracy | Good information processing, inaccurate answers guaranteed. |
| 294 | gp | global-en/en | 2026-04-29 | 3 | paywall_limits | All though I gave a perfect review for this app, I am really disappointed on the recent updates. Here are the reasons why: *The feature that you need to just upload files and get all the quizzes, practice test, etc. was  |
| 295 | gp | global-en/en | 2026-04-26 | 3 |  | it's nice but sometimes hindi sya kayang e pakita ang kanilang mo |
| 296 | gp | global-en/en | 2026-04-16 | 3 | paywall_limits,ads_marketing | The app is amazing! especially when I'm a struggling student who relies on AI yet unable to learn efficiently. Knowunity helped me do my actual quizzes and flashcards and let's me ask questions. But what disappoints me i |
| 297 | gp | global-en/en | 2026-03-12 | 3 | accuracy,subject_language_coverage | is the best app for studying and making quizzes but there is something wrong. Every time i make a quiz it automatically translates to Filipino when i cant understand Filipino? It sucked because it was the time I needed i |
| 299 | gp | global-en/en | 2026-03-10 | 3 | community_notes_decline | git, ale strona główna z notatkami oraz astronomia przydałyby się |
| 301 | gp | global-en/en | 2026-02-17 | 3 | paywall_limits | I like it but it's kinda expensive cause I'm still a student |
| 307 | gp | global-en/en | 2026-01-02 | 3 | paywall_limits,ads_marketing,community_notes_decline | Gutes Konzept, allerdings grauenhaft zu nutzen ohne Pro. Nutzt man die App kostenlos, wird man konstant mit Werbung belästigt, was das Lernen unterbricht und ablenkt. Einige Knows lassen sich ohne Pro nichtmal öffnen. Da |
| 308 | gp | global-en/en | 2025-12-25 | 3 |  | Bad information. It also gives bad answers. it has a good concept but it needs more improvement |
| 310 | gp | global-en/en | 2025-12-16 | 3 | paywall_limits | really helpful app! I would prefer if it had more free options but still it's very nice and it helps me pass many exams and do my exercises! |
| 313 | gp | global-en/en | 2025-12-08 | 3 | paywall_limits | I say it's good for studying with ai (don't listen music while reviewing it sucks) but it will be cool if it had permanent subscribe,and the bad thing is when it find 100% similarities pdf it needs to pay so this app is  |
| 314 | gp | global-en/en | 2025-12-05 | 3 | accuracy,ad_attacks_chatgpt | This app cant help you much with studying cause he tolds you sometimes something that isn't right. Or if you tell him to explain something he will in 65% read it wrong and explain you the wrong way. Im using it 3 days. C |
| 315 | gp | global-en/en | 2025-12-02 | 3 | paywall_limits | it is good it helped me a lot but i I don't like it when it keeps telling me to get Knowunity pro like I just wanna study in PEACE |
| 316 | gp | global-en/en | 2025-12-01 | 3 |  | it was good until u removed ai summary from navigation and mock exams |
| 319 | gp | global-en/en | 2025-11-18 | 3 | slow_network_bugs | this app is super useful for school researchers and doesn't make any mistakes, it also recommends me to do stuff that would help me improve more ❤❤❤ edit: my app glitched and it's not working |
| 321 | gp | global-en/en | 2025-11-06 | 3 | slow_network_bugs | I don't really recommend, I much rather recommend turbo ai. This app has a few glitches, typing random words etc and stuff. When I logged in to my laptop it needed for a mobile phone to secure it. I noticed how some stud |
| 322 | gp | global-en/en | 2025-11-04 | 3 | paywall_limits | not great right now but has potential, also decrease the amount of pay to use mechanics in the future |
| 323 | gp | global-en/en | 2025-11-03 | 3 | accuracy,slow_network_bugs | First of all, I really like that there are so many choices of reviewers to pick from. What I don’t like, though, is that when I take a quiz, it’s sometimes not based on the file I’m studying. So if there’s an error, I’ll |

### Knowunity — Google Play English GLOBAL 12m 4★ (≥80 ký tự) (n=344)

| # | store | country/lang | date | ★ | codes | text (cắt 220 ký tự) |
|---|---|---|---|---|---|---|
| 0 | gp | global-en/en | 2026-10-25 | 4 | helpful_homework | this app is amazing,,, it helps for my homework and we can I actually study here... |
| 1 | gp | global-en/en | 2026-10-24 | 4 | helpful_homework,grades_improved | helps my homework, my studies, and my grade also, it's very solid, I even question knowunity about the smallest things that people wouldn't know! but somehow it works ! 🥹 |
| 6 | gp | global-en/en | 2026-10-22 | 4 | helpful_homework | it's a great app. however there are times where I ask questions provided with sources and finds an error. but majority of the time it is really helpful! has made me decide to study a lot more lately. |
| 12 | gp | global-en/en | 2026-10-22 | 4 |  | it's good I learn a lot but I need to pay for more to experience the best version of it |
| 16 | gp | global-en/en | 2026-10-21 | 4 |  | its good but its Kinda annoying that Theres an time limit.but without the timelimit it wouöd be sooo much better.still a good app. |
| 19 | gp | global-en/en | 2026-10-20 | 4 | helpful_homework,accurate_correct,grades_improved,exam_prep_tools | it helps me to review and answer it properly. if I ever get a wrong answer it shows the correct answer and why is it correct. it's very effective for students who like to study and to achieve high grades. I'm giving this |
| 21 | gp | global-en/en | 2026-10-20 | 4 | helpful_homework | this is helping me for my studies, this is I recommend that was useful to use for our studies |
| 26 | gp | global-en/en | 2026-10-19 | 4 |  | If it allows me to send unlimited images, that would make it better also it's a bit laggy even though my refresh rate is 144hz, the app itself is at around 60hz which is bad and makes the experience a bit worse but overa |
| 33 | gp | global-en/en | 2026-10-17 | 4 | grades_improved | so, I can't display my grade, others can but I can't, it's such a wonderful app thi |
| 35 | gp | global-en/en | 2026-10-16 | 4 | helpful_homework,fast_easy,fun_engaging | This app completely changed my life. Knowunity is super easy to use and has a tons of features that help a lot. It can also be fun to use Knowie. There may be some wrong information from Knowie, but overall, it is a grea |
| 37 | gp | global-en/en | 2026-10-16 | 4 | helpful_homework,exam_prep_tools | it's really helpful but ofc if u want to be specific about the quizzes u need to specific too they will give you what u really want to learn or study. |
| 49 | gp | global-en/en | 2026-10-14 | 4 |  | um it's good tho but there are some things that I think needed to fix um about picking picture it doesn't have a selection you can only choose once and you have to tap "photo" again and choose the other picture I hope th |
| 55 | gp | global-en/en | 2026-10-14 | 4 | helpful_homework,grades_improved | I love this app this is my life saver the only thing is there is a limit like you need to buy pro...I don't have money but overall this helps me getting does high grades thank you so much knowunity |
| 57 | gp | global-en/en | 2026-10-14 | 4 | helpful_homework | it is very useful and helpful when I need to study, this has been my study buddy |
| 61 | gp | global-en/en | 2026-10-13 | 4 | helpful_homework,exam_prep_tools | It actually helped me get from an D to an B+ in a week this app helps study for exams ,tests or for a final exam |
| 63 | gp | global-en/en | 2026-10-12 | 4 | helpful_homework | This app helps me a lot with my research and some questions. Although sometimes it is not very detailed but it highlights the important parts of a topic |
| 64 | gp | global-en/en | 2026-10-12 | 4 | helpful_homework,grades_improved | Love it, it really helped me upgrade, and do my work more efficiently, I recommend this app, but the negative side for me is that, it gives my phone lags, but that's it, love I love it dude |
| 69 | gp | global-en/en | 2026-10-11 | 4 | exam_prep_tools | 4/5 I like the delivery of the quiz and the summary when I send the link from the YouTube |
| 74 | gp | global-en/en | 2026-10-09 | 4 | helpful_homework,fast_easy | It really helped me a lot. It gives me reminders to study and it's easy to study using this app. I recommend it but you have to be specific about what you're studying or else you'll end up studying something you already  |
| 75 | gp | global-en/en | 2026-10-09 | 4 |  | I've been using it for years now I'm js upset a lil bcz some of the features needs money |
| 76 | gp | global-en/en | 2026-10-08 | 4 | grades_improved,fun_engaging | it is very good for people who want to have good grades and also very good feedback on the language art assessments and also it has exp which makes it feel like you are playing a game and trying to get as much as you can |
| 81 | gp | global-en/en | 2026-10-07 | 4 | helpful_homework | Very good, love it and very helpful. The Premium option is not bad but still costly. |
| 82 | gp | global-en/en | 2026-10-07 | 4 | explanation_understanding | I say the apps pretty good if you want to have better understanding on the topics but the amount files of you can upload in the knowunity is pretty low |
| 83 | gp | global-en/en | 2026-10-03 | 4 | helpful_homework | this app is really good and it helps a lot the only thing I recommend is adding a drawing tool or something like that to show your work on the app |
| 85 | gp | global-en/en | 2026-09-28 | 4 | exam_prep_tools,fun_engaging | it's fun and good for studying just needs a few features and changes so there's my review |
| 86 | gp | global-en/en | 2026-09-28 | 4 | grades_improved,exam_prep_tools | Awesome made me get a better score on my test. but when I used is for IReady it said it was 25 but it was 36 |
| 87 | gp | global-en/en | 2026-09-27 | 4 | helpful_homework,exam_prep_tools,fun_engaging | KNOWY IS SO CUTE AND IT REALLY HELPS ME FOR MANAGING MY TIME YOU CAN JUST SEND A LINK THEN KNOWY WILL SUMMARIZE IT FOR YOU AND THE MOST IMPORTANT THINGS IT WILL SHOW |
| 91 | gp | global-en/en | 2026-09-20 | 4 | helpful_homework | I am a student that's been using knowunity for almost 2 years now and I can say that it has helped me a lot with my studies. the price for premium is reasonable, considering the benefits it gives.recently I have noticed  |
| 92 | gp | global-en/en | 2026-09-20 | 4 | exam_prep_tools,free_noads | this app is awesome! I can quiz,test,and even a study plan.Just download👇 the app and nnoo ads you heard me,no ads🚫❌️ |
| 93 | gp | global-en/en | 2026-09-19 | 4 |  | Heres another ai learner app that limits us for learning something.. What happened to unlimited answers?? I have high hopes in this app. and suddenly becomes that bird app Duolingo. It was such a good app why ruin it. |
| 94 | gp | global-en/en | 2026-09-18 | 4 |  | I don't like when it has the app purchases pops when click on the app or when it pops up in the app, it's not like i am going to purchase in the future anytime soon. |
| 95 | gp | global-en/en | 2026-09-15 | 4 | helpful_homework,exam_prep_tools | This app is a very big help to me for the last 10 months. But in the latest update, why their have energy unlike before? |
| 96 | gp | global-en/en | 2026-09-14 | 4 | helpful_homework | super helpful but it has limited access to some featured if you're not subscribing but overall excellent |
| 97 | gp | global-en/en | 2026-09-14 | 4 | helpful_homework,notes_library,fun_engaging | My rating was 5 stars before. But now I just noticed that almost all the useful features, notes, etc. are locked behind a subscription. I mean I get it, but that's a bit too much. I see so much ads about this app, yet mo |
| 98 | gp | global-en/en | 2026-09-11 | 4 | helpful_homework,exam_prep_tools | This app is really useful and important when studying for exams or quizzes. 💕 However, I sometimes don't have access to a lot of tools because I don't have pro. Overall this app is awesome !! 😊♥️ |
| 100 | gp | global-en/en | 2026-09-05 | 4 | helpful_homework,explanation_understanding,exam_prep_tools,notes_library | I like how it helps you out and coach you, and it also gives quizzes, short tests, and more. The part that i like most is that you can picture your notes and they will help you out by explaining what it does, what it is. |
| 101 | gp | global-en/en | 2026-09-05 | 4 | helpful_homework,exam_prep_tools,fun_engaging | This app is amazing it helps you review A lot in a fun way and let you review many times |
| 103 | gp | global-en/en | 2026-09-04 | 4 | helpful_homework,explanation_understanding | good so far i mean it helped me study alot. But the problem is when it was the explaining part about something i was supposed to explain and it was supposed to ask i feel like its a bug becaude it was just explaining me  |
| 107 | gp | global-en/en | 2026-09-03 | 4 |  | its good ngl, but tbh im js kinda disappointed bcs it came as AI study💔 back then it was not but now. |
| 108 | gp | global-en/en | 2026-09-03 | 4 |  | its pretty good, kinda like Duolingo but better but the energy system just makes me mad. |
| 111 | gp | global-en/en | 2026-09-01 | 4 |  | it's perfect for students but the problem is there is a limitation of chatting, and you need to get a pro subscription to be able to chat unlimited |
| 112 | gp | global-en/en | 2026-09-01 | 4 | helpful_homework,explanation_understanding,exam_prep_tools,fun_engaging | this app let me review anywhere as long as I have data, and the most useful function in this app for is the quiz, it help me remember the things I've forgotten... and when I answer it wrong, you can even ask why and it w |
| 113 | gp | global-en/en | 2026-09-01 | 4 | accurate_correct | Giving this a 4 cause some of the most reliable information need to be payed 😔 I'm poor/broke bruh |
| 118 | gp | global-en/en | 2026-08-30 | 4 | exam_prep_tools | I'll leave it at 4 star not because this is not a good ai to study but I haven't try this app for a long time so yeah I'll update my review once I get back after trying this app. overall this is a good app to study |
| 119 | gp | global-en/en | 2026-08-30 | 4 |  | A very good study system but sometimes gets the subjects language wrong but it is a life changer |
| 124 | gp | global-en/en | 2026-08-28 | 4 | vs_competitor_better | I love it and it's awesome this is better than other ai apps actually especially when you are student |
| 125 | gp | global-en/en | 2026-08-28 | 4 |  | First impressions? It's amazing. So far I love the design and it really feels comfortable and minimal, it also does it's job amazingly, I'd recommend 100%. I love how it adapts to the curriculum, but a key problem is it' |
| 126 | gp | global-en/en | 2026-08-28 | 4 | helpful_homework,exam_prep_tools,free_noads,notes_library | It's very helpful to learners and students and helpful if you want to study and have a Quiz, Flashcards etc. there were many helpful tools to help you learn something new it's 4 to 5 star ⭐ app, more learners can study f |
| 127 | gp | global-en/en | 2026-08-28 | 4 | helpful_homework,fun_engaging | slightly NOT brilliant, i even taugt knowie yet its cute haha. also whenever im searching any chemistry concepts or topics in any subjects, i couldn't find any documents to study. nonetheless, knowie is too cute and help |
| 128 | gp | global-en/en | 2026-08-28 | 4 | helpful_homework,exam_prep_tools | This app is good and fire. But sometimes it gives me the wrong quizzes that we haven't even discussed yet. but still its a big help for my exam thanks so a 4/5 |
| 129 | gp | global-en/en | 2026-08-27 | 4 | explanation_understanding,fast_easy,fun_engaging | 4 out of 5! The app is pretty amazing, and I really like using it. Everything is easy to understand and the features are great. The only downside is that you often need to pay for some features or services, which can be  |
| 131 | gp | global-en/en | 2026-08-27 | 4 | helpful_homework,explanation_understanding | it is really helpful and easier explaination i really learned alot but it is limited duet to payment |
| 133 | gp | global-en/en | 2026-08-27 | 4 | helpful_homework | its good and all, it help me study and all but the the thing is i hateeeee that you need to pay 😭🥹 |
| 134 | gp | global-en/en | 2026-08-27 | 4 | helpful_homework,grades_improved,exam_prep_tools,free_noads | IT'S SO HELPFUL TO ME LIKE I GOT AN PERFECT SCORE EVERY TEST AND IT'S ALSO FREE?! RECOMMEND THIS SO MUCH! 🫶🩷 |
| 136 | gp | global-en/en | 2026-08-26 | 4 |  | this is great app especially for a student who wants to lean advance topics. but men i wish u could make the chat history offline likee it would be so amazing |
| 141 | gp | global-en/en | 2026-08-25 | 4 | helpful_homework,explanation_understanding | the file upload is not limited and it has multiple features that are very useful for students, some features are paid but it is understandable. |
| 143 | gp | global-en/en | 2026-08-24 | 4 | helpful_homework,exam_prep_tools | It helps me a lot when I'm reviewing my only problem is that to be able to use other features you need to pay, but overall it helps me to study easier 8/10 |
| 145 | gp | global-en/en | 2026-08-23 | 4 | helpful_homework,explanation_understanding,exam_prep_tools,notes_library | It's actually really helping me focus because of its organized and well-explained notes it helps me with. I can even ask Knowunity to summarize my lesson in a bullet format and they still do it. There are even quizzes I  |
| 148 | gp | global-en/en | 2026-08-22 | 4 | grades_improved,exam_prep_tools | Love it! I actually just started using this app, and it is AMAZING! Although, the chat with the AI can be limited so I use it precisely. And I had a quiz, even though my answer was right, it said wrong and I asked why? T |
| 150 | gp | global-en/en | 2026-08-21 | 4 | helpful_homework,grades_improved,exam_prep_tools | this is very helpful I recommend to install this, and also it help me get better grades and get me to the highest grade, it also comes with reviews, questions, and quizes, |
| 152 | gp | global-en/en | 2026-08-21 | 4 | exam_prep_tools | it's really good for like studying and having a practice tests and stuff but you may have to double check with the AI so you don't get the wrong answers but that's rarely so overall it's a great app |
| 153 | gp | global-en/en | 2026-08-19 | 4 |  | This is a good app because you can really use it, especially for educational purposes. And you can really get it here because everything you need is here, just type in your topic then there's what you need for your studi |
| 155 | gp | global-en/en | 2026-08-19 | 4 | helpful_homework,grades_improved | knowunity really helps me with my lessons, but sometimes my phone lag so much while using it, that it had to be shut down for a while but it's a must try apps specially when you want to improve your grades or knowledge. |
| 156 | gp | global-en/en | 2026-08-19 | 4 | grades_improved | the expirience was nice it was very student friendly and I got into honors since I used this app often and I locked in |
| 158 | gp | global-en/en | 2026-08-14 | 4 |  | A very good app, but as a person who uses a low ended android phone... it's a bit laggy 🥲 |
| 163 | gp | global-en/en | 2026-08-08 | 4 | helpful_homework,grades_improved | it's a great app really! it helps me improve my grades, but I wished we could upload larger files |
| 167 | gp | global-en/en | 2026-08-04 | 4 | fun_engaging | it's really good but sometimes the Convo ends because it needed payment but I enjoyed using it even without payment |
| 169 | gp | global-en/en | 2026-08-01 | 4 |  | Hello. I hope you will add the feature, "Delete chat history" like Chatgpt has. Thank you. |
| 171 | gp | global-en/en | 2026-07-31 | 4 | free_noads | This app has changed my life. I am practically amazed on how this app works. After trying out the free trial, my favorite part was the PERSONALIZATION ARGHH, it feels like it knows me to my desires. The only downside is, |
| 172 | gp | global-en/en | 2026-07-30 | 4 | exam_prep_tools | it's very good i have an quiz the other day and use this as an review app i got one mistake only I'll leave this 4 star because of the payment is a little bit expensive |
| 175 | gp | global-en/en | 2026-07-26 | 4 | explanation_understanding,accurate_correct,exam_prep_tools,fast_easy,fun_engaging | It's creative, student friendly, easy to navigate and you will really get motivated to learn for fun. It provides accurate answers and information so it's really easy to understand. I like the flashcards and quizzes. 🤍😻✨ |
| 178 | gp | global-en/en | 2026-07-22 | 4 | exam_prep_tools,fun_engaging | itss good but can i suggest smthing? Like your app icon is costamizable like instead of purple i can change you to pink and i can dress you up and make some of the review like games to be fun |
| 179 | gp | global-en/en | 2026-07-20 | 4 | exam_prep_tools | LIVE LAUGH LOVE THE APP! ITS AMAZING! as a g7 student I'm not used to the pressure but with the app I've been improving with my tests and Recitation!!! I thank you knownunity for giving me ur best services. But, I have a |
| 180 | gp | global-en/en | 2026-07-17 | 4 | helpful_homework,notes_library | it really helps me a lot but there's some cons too cuz something when I use knowunity most of the learning activities you have to pay to get more notes and more activities to learn. but I will recommend this for you. and |
| 181 | gp | global-en/en | 2026-07-16 | 4 | helpful_homework | Knowunity really help me with my studies all that i complain is i need to buy pro? and our chat has an end point?? so your saying studying has a end point? ithere a side its still good i recommend if you can pay the pro. |
| 182 | gp | global-en/en | 2026-07-14 | 4 | helpful_homework,exam_prep_tools,notes_library | The apps good itself, helpful with homework and notes, but one thing that bothers me is that the whole UI system is new, I want an option to go back to the old knowunity, I miss the way it was before, with the old quiz m |
| 183 | gp | global-en/en | 2026-07-14 | 4 | exam_prep_tools,free_noads | It's a really good app for studying, reviewing, and learning. I really wish it were free because you run out of data halfway through a study plan and I can't finish. That's a real shame, but overall the app has some grea |
| 184 | gp | global-en/en | 2026-07-10 | 4 |  | very good app but the display name does not work, it's in early stages of app lifetime so it's ok |
| 186 | gp | global-en/en | 2026-07-08 | 4 | helpful_homework | I love this app except for the part that I need to use some pro but this app really help me |
| 189 | gp | global-en/en | 2026-07-07 | 4 |  | 4.5/5 ☆ For me, this app is ok as long as it keeps improving, my only cons here is that as it keeps getting more and more updates, it slows down or lags, so please do something about it, it should be smooth like as befor |
| 190 | gp | global-en/en | 2026-07-06 | 4 |  | This learning tool can easily get five stars from me, from trying it a week ago, I was struck by how this app made my learning much easier. that's why I subscribed right after the trial. But, I gave it four stars with a  |
| 191 | gp | global-en/en | 2026-07-05 | 4 | helpful_homework,exam_prep_tools | this app really helps you with your studies cause it provides flashcards,quizes, explanation,sumarization, and many more.It underline important words and i promise you this app is Very useful.But some of the solvings are |
| 192 | gp | global-en/en | 2026-07-05 | 4 | grades_improved | I would say it's 4/5, it's good for a student who wants a good grade or just want to study better. |
| 194 | gp | global-en/en | 2026-07-05 | 4 | fun_engaging | The experience is good but there is payment so I can't utilize the whole function of knowunity. |
| 195 | gp | global-en/en | 2026-07-05 | 4 | helpful_homework,explanation_understanding,exam_prep_tools | It helps me to understand the lesson, and giving me some idea and especially when you can make some quizzes about your lesson. |
| 198 | gp | global-en/en | 2026-06-28 | 4 | helpful_homework | very helpful for students but in some cases the PRO thingy is not helpful because some students can't afford paying every month. |
| 199 | gp | global-en/en | 2026-06-28 | 4 | fun_engaging | this app is really good but I think they should add podcast to it or making the lesson more fun and the bring like science rap and others |
| 201 | gp | global-en/en | 2026-06-28 | 4 | exam_prep_tools,fun_engaging | it's fun lmao when you made a mistake you can reviewed it but the problem is that I can only upload 3 photos since I can't afford it but I can still study without a hustle, I didn't came across any ads for now |
| 203 | gp | global-en/en | 2026-06-27 | 4 | helpful_homework,exam_prep_tools,free_noads | I LOVEELOVEEE this app, it helps me from anything — but the practice exam isnt FREE to me, also the chats dont last long, it only has 5 minimum message 😞 |
| 205 | gp | global-en/en | 2026-06-25 | 4 | helpful_homework,exam_prep_tools,fast_easy,notes_library | it's so easy to use this app, it helps me to review my notes easily. this app is for everyone |
| 207 | gp | global-en/en | 2026-06-25 | 4 | fun_engaging | Great app definitely get I only got it recently but i love it and it's personalized to your own use, school and learning preferences. The cat mascot is so cute and I love itt <3 |
| 210 | gp | global-en/en | 2026-06-20 | 4 | helpful_homework,exam_prep_tools,free_noads | legit wonderful, love the flashcards and it give answer done by students really help in studying (kinda wish it was just free tho) |
| 212 | gp | global-en/en | 2026-06-16 | 4 | helpful_homework,grades_improved,exam_prep_tools | It really helps me get good grades! especially the quiz and flashcards. But what I really don't like is that you need to pay, unlimited messages and it's online. it would be nice if it was offline so that I could review  |
| 216 | gp | global-en/en | 2026-06-03 | 4 | exam_prep_tools,free_noads | Sarebbe meglio se fosse gratis cioé che almeno la preparazione Al test sia gratis magari anche I gli scan Delle pagine non Siano limitate Spero che la community di Knowunity mi ascolti e se cambiano metteró 5 Stelle Know |
| 217 | gp | global-en/en | 2026-06-02 | 4 | helpful_homework | The app is good and helpful for students, but I just have a suggestion. I believe it will be better for us users to have the option where we can edit our responses at the same delete such because typos also happen :). Th |
| 219 | gp | global-en/en | 2026-05-27 | 4 |  | κατά την γνώμη μου το knowunity με βοηθάει πάρα πολύ με τα μαθήματα ειδικά τώρα που δίνω και εξετάσεις.Το μόνο που δεν μου αρέσει όμως είναι ότι έχουμε βάλει πολύ αξία στην pro έκδοση του knowunity |
| 220 | gp | global-en/en | 2026-05-24 | 4 | exam_prep_tools | pretty good app. I can ask it to make me anything like flashcards, quizzes etc. the little alien thing that keeps popping up when I get a lot of questions right is quite annoying tho |
| 221 | gp | global-en/en | 2026-05-23 | 4 | exam_prep_tools | really good for studying especially for exams and homework the only bad thing is the energy and you need to pay for unlimited and when it ends you can't continue you revision 4 stars |
| 223 | gp | global-en/en | 2026-05-15 | 4 | exam_prep_tools | good for revising for exams however the ai can be improved as in more specific answers |
| 225 | gp | global-en/en | 2026-05-13 | 4 | helpful_homework,exam_prep_tools,free_noads | Although not everything is for free, it has been so helpful to study for my exams! |
| 229 | gp | global-en/en | 2026-05-09 | 4 | helpful_homework,grades_improved,exam_prep_tools,free_noads | It's a really good app and it's extremely helpful If you want to achieve high grades or revise for every exam. My only problem is that it's too limited for the users who want to use free mode, I'm not saying that people  |
| 230 | gp | global-en/en | 2026-05-06 | 4 |  | da uno che fa sempre fatica ad avere voti piú alti di 6e mezzo knowunity mi ha aiutato tantissimo. la raccomando a tutte le persone stanche e come me ◕‿↼) |
| 235 | gp | global-en/en | 2026-04-21 | 4 |  | adorr!! :)) e ff ok si m-a ajutat sa nu mai iau note de 4/4,50. Eu zic ca explica ff bine si chiar recomand pentru persoanele in situati de genul!! |
| 236 | gp | global-en/en | 2026-04-19 | 4 | helpful_homework,exam_prep_tools | this app has been great so far, I would recommend to anyone who is feeling stressed about the exams just like me, hopefully this app can help me do well on my GCSEs |
| 237 | gp | global-en/en | 2026-04-18 | 4 | grades_improved | i would l8kz it to have a grade 5 section just by my profile picture this is my dads phone im not a old hag and i wish it would have more school options but overall its great |
| 238 | gp | global-en/en | 2026-04-14 | 4 | grades_improved,exam_prep_tools,fast_easy | Id love to see folders for flashcards and quizzes because I want to be able to put my quizes ans flashcards in specific places for easy access |
| 240 | gp | global-en/en | 2026-04-08 | 4 | helpful_homework,grades_improved,notes_library | Really good app but sontimes ai glitches and haves alot of beef if you do and i learn with it and have good grade 4,5 and 6 hope this informaition helps everyone who is new but some notes cost money the advanced ones. |
| 241 | gp | global-en/en | 2026-04-07 | 4 | explanation_understanding,fast_easy | this is very good study app it made me stop using chat gpt, and it works well I'm actually learning something and it's easy to understand, I would give it five stars but it can still have improvements |
| 243 | gp | global-en/en | 2026-03-30 | 4 |  | I just love it!! Also, I have to say that it needs music preferences while learning and also some more lessons plus Exotic languages too (for learning a new language) |
| 244 | gp | global-en/en | 2026-03-29 | 4 | helpful_homework | i love it, it helps me study the only bad thing is that we have to pay just to download the documents |
| 246 | gp | global-en/en | 2026-03-26 | 4 | fun_engaging | perfekcyjnie dziala dalem 4 gwiazdki bo trzeba placic zeby miec normalne funkcje |
| 253 | gp | global-en/en | 2026-03-15 | 4 | exam_prep_tools | it is so great because they can make you a reviewer for your exam but usually you can't use them always you need to create an another history |
| 254 | gp | global-en/en | 2026-03-14 | 4 |  | Η καλύτερη εφαρμογή για σημειώσεις,επανάληψης η άμα δυσκολευσε να καταλάβεις κάτι ,στο εξηγεί πολυ αναλυτικά.Το προτείνω και επίσης το pro version αξίζει!!. |
| 255 | gp | global-en/en | 2026-03-14 | 4 | helpful_homework | really good app, It really helped with my studies tbh! went from a 12/20 to a 18/20 typa student.... but can you add elementary level too pls? |
| 256 | gp | global-en/en | 2026-03-12 | 4 | helpful_homework | what can be improved is I think they should add the capability to generate more questions rather than being repeatedly in just one topic. in that way, it will help a lot of students who're struggling to comprehend. |
| 263 | gp | global-en/en | 2026-02-28 | 4 | notes_library | The app is really buggy, you should fix it. It gets incredibly slow when typing in the AI chat. We also should be able to organise and save chats. Chat history system is weak, it's not synced through devices and you can  |
| 264 | gp | global-en/en | 2026-02-20 | 4 | exam_prep_tools,notes_library | I miss the old version huhu where you can generate a quiz of 30 items and I also encounter some errors where when I upload a pdf file in generating notes it shows that there is something problem. I want the layout of the |
| 265 | gp | global-en/en | 2026-02-19 | 4 |  | muy buena aplicación, desde que la uso he mejorado mucho mis notas, la única pega que la pongo es que no deja poner más de tres archivos para un cuestionario, pero por lo demás todo genial!. |
| 266 | gp | global-en/en | 2026-02-17 | 4 | helpful_homework,grades_improved,exam_prep_tools | very helpful, especially when exams are near, should recommend, and my grades got higher when I discovered this, and I finally came back to being honors😝 |
| 267 | gp | global-en/en | 2026-02-14 | 4 | helpful_homework,explanation_understanding,free_noads | It's a really helpful learning app! It doesn't have a lot ads, and you can easily search every topic u don't understand. |
| 270 | gp | global-en/en | 2026-02-10 | 4 | notes_library | Amazing app for studying but the thing that makes it off is the premium specially the study notes. |
| 271 | gp | global-en/en | 2026-02-10 | 4 |  | "Why does the 'Send' button appear instead of the 'Enter' button at the bottom right when the typing keyboard opens? When I'm typing or trying to add something to a new line, all the text ends up next to each other. This |
| 272 | gp | global-en/en | 2026-02-10 | 4 |  | To be honest, it's a great app. I only used junior high, since there was no elementary school type. I'm an elementary student, I recommend you to add elementary, for students like me. Elementary school assignments, activ |
| 277 | gp | global-en/en | 2026-02-07 | 4 | helpful_homework,exam_prep_tools,notes_library | It's awesome. This app is so helpful, I can summarize anything like a file and a photo and a lot more. I can also find notes In this app so I can study in advance, tho some notes need to be paid so you can access into it |
| 280 | gp | global-en/en | 2026-01-26 | 4 | helpful_homework | I really love this app,it helps me with my math activities and assignments...The only thing is that it has limited chat...but over all it's still awesome definitely recommend |
| 285 | gp | global-en/en | 2026-01-20 | 4 | helpful_homework,exam_prep_tools,notes_library | good for students who are proactively online users or gadget ushers for taking down notes and with the use of flashcards help to boost memory anticipation. |
| 287 | gp | global-en/en | 2026-01-18 | 4 | exam_prep_tools | it's good I liked the way you can show them a picture of your notebook or book and they tell you what are the most important things in that lesson.. but 4 stars cus I don't really like how flashcards work |
| 300 | gp | global-en/en | 2025-12-28 | 4 | helpful_homework | the pros in here is, fantastic and it really helped me on my homeworks, the AI in here is so cool and they will help you with everything and it has no Adds more often!. But the cons in here is you will pay to become a pr |
| 301 | gp | global-en/en | 2025-12-25 | 4 | helpful_homework,accurate_correct | It is a very helpful app and has accurate answers though the chat has only short limit, I had to renew my chat a few times and it is annoying sometimes when I had to type something that is long. But overall, it is awesom |
| 303 | gp | global-en/en | 2025-12-18 | 4 | helpful_homework,grades_improved | is a very good studying app, but the problem is that I need to pay for it to chat more, and this is already not really good. Start trying making things more non payments. this very good and helped with my grade that all  |
| 304 | gp | global-en/en | 2025-12-12 | 4 |  | es hilft mir sehr be lernen aber es nervt das man immer neue Chats aufmachen muss wenn man kein Premium hat |
| 306 | gp | global-en/en | 2025-12-11 | 4 | helpful_homework | well sometimes it can give wrong answers and it's really annoying then that's why I am giving it 4🔥 stars instead of 5🔥 stars . Anyway it is really HELPFUL FOR ME AND IT GETS STRAIGHT TO THE POINT UNLIKE CHATGPT!!!!👌🔥💋 |
| 309 | gp | global-en/en | 2025-12-09 | 4 |  | it is a good ai app, but you still need to pay to see the pictures so it's a 4:) |
| 310 | gp | global-en/en | 2025-12-09 | 4 | exam_prep_tools | Tek sam krenula da koristim aplikaciju i vrlo sam zadovoljna za sad! Mnogo mi se svidja opcija flashcards i to sto sve zna sto je za moj razred. Bilo bi 5 zvezdica da pamti sve, ceo chat, ali odmah zaboravi posle 1 poruk |
| 316 | gp | global-en/en | 2025-12-02 | 4 |  | it's a really good app for school and learning new things, but it can be improved |
| 317 | gp | global-en/en | 2025-12-02 | 4 | helpful_homework | this app help me to answer the complicated questions. i recommend this app to students like me |
| 321 | gp | global-en/en | 2025-11-30 | 4 | exam_prep_tools | it is an great app but how am I supposed to get it without seeing any examples on how to do it (the subject ex. math or science) |
| 324 | gp | global-en/en | 2025-11-30 | 4 | helpful_homework | it's actually good for studying and very helpful but sometimes it's questions contradicts the given data, that leads to me getting confused... And some times the answer to questions are for from the given as well |
| 326 | gp | global-en/en | 2025-11-25 | 4 | fun_engaging | Muy completa y funcional, de las mejores IAs que hay en el momento para temas estudiantiles, funciones que son realmente útiles y completas. Respuestas consisas y sencillas. |
| 331 | gp | global-en/en | 2025-11-20 | 4 | helpful_homework,explanation_understanding | it's nice but some times it doesn't understand it takes Al least 3 trys to get wat you need but it also helped me learn a lot of thingsand it's really helpful I highly recomend this app to who wants to own this app |
| 333 | gp | global-en/en | 2025-11-19 | 4 | helpful_homework | it's very helpful (είναι πολυ βοηθητικό) you can ask for your homework and it will help you! (εσυ μπορείς να ρωτήσεις για τα μαθήματα σου και να σε βοηθήσει) if you have a question you can ask knowunity! |
| 334 | gp | global-en/en | 2025-11-18 | 4 | helpful_homework,free_noads | I love this app it help me but when I need something much I can't get it because it need paying, I know that not all you need is free it needs money |
| 335 | gp | global-en/en | 2025-11-17 | 4 |  | bello pk ho tutti voti alti è troppo utile! ragazzi se volete bei alti voti quest'app è per voi! |
| 340 | gp | global-en/en | 2025-11-06 | 4 | accurate_correct,grades_improved,exam_prep_tools | Sa First Day exam ko binigyan nya ako ng mga tamang sagot kaya nakakuha ako ng mataas na scores pero sa Second Day puro mali na nakakuha ako ng mababa na score sa apat na exam ko. |
| 341 | gp | global-en/en | 2025-11-04 | 4 |  | a really cool app, but the problem is when it is showing me a long equation, i can't see it fully. |
| 342 | gp | global-en/en | 2025-10-29 | 4 | free_noads | although they did technically scam me the new feature is great and it's free (stop saying to contact you I already did that and I didn't get any responses) |

## 5. Reddit & web sources

Đọc đầy đủ (Exa fetch): 
| Thread | Ngày | Sub | Tóm tắt |
|---|---|---|---|
| https://www.reddit.com/r/Teachers/comments/1kpacfh/how_do_i_deal_with_these_math_ai/ | 2025-05 | r/Teachers (135 pts, 117 cmt) | GV: học sinh lớp honors chụp bài, Gauth giải trong vài giây. Top comments: bỏ chấm homework, chấm test không điện thoại, content-check đầu giờ, cấm thiết bị. |
| https://www.reddit.com/r/Professors/comments/1kh7cbs/gauth_and_ai_use_during_inperson_exams/ | 2025-05 | r/Professors | Gauth Top-20 App Store; lo ngại dùng trong thi trực tiếp/smart glasses. 1 phụ huynh: dùng Gauth kiểm tra bài toán của con >1 năm, "sai ~5%". |
| https://www.reddit.com/r/AskTeachers/comments/1nkuvtq/hey_student_here_what_is_everyones_opinion_gauth/ | 2025-09 | r/AskTeachers | HS bị "spam ads trên YouTube" nên thử; GV phản đối (cheating, bán data). |
| https://www.reddit.com/r/highschool/comments/1ovr00x/gauth_ai/ | 2025-11 | r/highschool | HS dùng Gauth cho mọi bài; comments: phụ thuộc; 1 SV: "reteaches the material"; 1 user: dùng model hạng thấp, lời giải dở dang. |
| https://www.reddit.com/r/GCSE/comments/1nkcbj0/ai_studyapps_good_or_bad/ | 2025-09 | r/GCSE | Danh sách app quảng cáo TikTok (Knowunity, Gauth, Cici, Gizmo…); comment: Gauth "(currently) an idiot", trả lời lan man. |
| https://www.reddit.com/r/alevel/comments/1exyfgq/gauth_ai/ | 2024-08 | r/alevel | Nhanh nhưng đôi khi sai bước / giải thích không khớp GV. |
| https://www.reddit.com/r/personalfinance/comments/1ouuppp/gauth_ai_refund_policy/ | 2025-11 | r/personalfinance | Free trial không hủy được, support không phản hồi; comment: vẫn bị trừ $12/tháng 3 năm sau khi hủy; dispute với ngân hàng. |
| https://www.reddit.com/r/teenagers/comments/1i4sgzd/gauth_is_out_which_app_can_we_use_now/ | 2025-01 | r/teenagers | Gauth tạm biến mất (US TikTok ban); thay thế: QuestionAI, Quizard, Answer.AI, Brainly (nhiều comment shill). |
| https://www.reddit.com/r/learnmath/comments/1hg1m3l/asked_for_help_and_two_different_ai_apps_gave_me/ | 2024-12 | r/learnmath | Gauth & ChatGPT cho 2 đáp án khác nhau; "don't trust any AI for math". |
| https://www.reddit.com/r/school/comments/1802ayu/just_found_out_my_eldest_was_using_this_to_get/ | 2023-11 | r/school (48 pts, 74 cmt) | Phụ huynh phát hiện con dùng app kiểu Gauth; tranh luận cheating vs học theo steps. |
| https://www.reddit.com/r/SNHU/comments/1furx7q/gauth/ | 2024-10 | r/SNHU | Người lớn đi học (college) thấy Gauth trên TikTok, muốn step-by-step. |
| https://www.reddit.com/r/bestaitools2025/comments/1qdxyfr/i_tested_a_few_ai_homework_apps_heres_what/ | 2026-01 | (sub promo) | Gauth "fast… result without understanding"; post có dấu hiệu shill Sovi AI. |
| https://www.reddit.com/r/medschoolph/comments/1qigvl0/what_ai_tools_are_you_actually_using_for_studying/ | 2026-01 | r/medschoolph (PH) | Hỏi Gauth/Sovi; cộng đồng PH khuyên NotebookLM, tránh trả subscription ("dagdag gastos lang"). OP có dấu hiệu shill. |
| https://www.reddit.com/r/studentsph/comments/1l1g0y9/helloo_po_apps_for_studying/ | 2025-06 | r/studentsph (PH) | SV PH dùng Anki, Knowt, Gizmo, Quizlet, NotebookLM; "allergic sa premium"; ghét giới hạn lives của Gizmo. Không nhắc Gauth/Knowunity. |
| https://www.reddit.com/r/GCSE/comments/1o53133/knowunity/ | 2025-10 | r/GCSE | "Knowunity fell off": premium + ads; notes do HS chia sẻ bị paywall; chỉ thấy GPT thay vì notes. |
| https://www.reddit.com/r/Knowunity/comments/1gebcw5/app_changes/ | 2024-10 | r/Knowunity | "They ruined the app"; giá "ridiculous". |
| https://www.reddit.com/r/GCSE/comments/1r232rx/is_knowunity_a_trusted_tiktok_partner/ | 2026-02 | r/GCSE | Knowunity trả tiền creator TikTok nhỏ để quảng bá. |
| https://www.reddit.com/r/studytips/comments/1ok419e/has_anyone_tried_nerdmask_or_knowunity/ | 2025-10 | r/studytips | Nghi ngờ review TikTok là quảng cáo trả tiền. |
| https://www.reddit.com/r/GCSE/comments/1gk5hko/apps_like_knowunity/ | 2024-11 | r/GCSE | Knowunity không có ở vùng Gulf; bạn bè giới thiệu. |
| https://www.reddit.com/r/TeenagersITA/comments/1sqfpiu/voi_usate_knowunity_pensate_che_valga_la_pena/ | 2026-04 | r/TeenagersITA | HS cân nhắc Pro 40€/năm. |
| https://www.reddit.com/r/abitur/comments/1kzvm8q/knowunity_pro/ | 2025-05 | r/abitur | Xin người khác gửi notes Pro → workaround paywall. |

Nguồn khác: GlobeNewswire 2026-05-05 "Gauth Expands Across Southeast Asia With Rollout of Live Tutor" — VN, **Indonesia, Philippines** là thị trường đầu tiên: https://www.globenewswire.com/news-release/2026/05/05/3287371/0/en/Gauth-Expands-Across-Southeast-Asia-With-Rollout-of-Live-Tutor-AI-Learning-Feature.html ; Trustpilot (chưa đọc): https://au.trustpilot.com/review/www.gauthmath.com , https://www.trustpilot.com/review/knowunity.de ; knowunity.ph (site PH).
Không tìm được thread r/indonesia, r/Philippines, Kaskus nào về Gauth/Knowunity qua Exa.


### Exa snippets thêm (Reddit, highlight)

- https://www.reddit.com/r/GCSE/comments/1o53133/knowunity/ — Title: Knowunity : r/GCSE URL: https://www.reddit.com/r/GCSE/comments/1o53133/knowunity/ Published: 2025-10-12T22:40:08.000Z Author: u/Cos1245 Highlights: # Knowunity Posted by **u/Cos1245** in r/GCSE · 2 points · 0 comments · October 12, 2025 at 10:40 PM UTC Does anybody else just feel like knowunity fell off, ever since they added all those unnecessary updates and try shoving premium and ads dow
- https://www.reddit.com/r/Knowunity/comments/1gebcw5/app_changes/ —  Title: App Changes : r/Knowunity URL: https://www.reddit.com/r/Knowunity/comments/1gebcw5/app_changes/ Published: 2024-10-28T19:50:02.000Z Author: u/101dorothea Highlights: # App Changes Posted by **u/101dorothea** in r/Knowunity · 1 point · 0 comments · October 28, 2024 at 7:50 PM UTC They ruined the app it used to be so good who did they sell it too? ## Top comments (2 shown) **u/Randominternet
- https://www.reddit.com/r/TeenagersITA/comments/1sqfpiu/voi_usate_knowunity_pensate_che_valga_la_pena/ —  Title: voi usate knowunity? pensate che valga la pena prendere il pro? : r/TeenagersITA URL: https://www.reddit.com/r/TeenagersITA/comments/1sqfpiu/voi_usate_knowunity_pensate_che_valga_la_pena/ Published: 2026-04-20T05:02:13.000Z Author: u/Typical-Plastic-3672 Highlights: # voi usate knowunity? pensate che valga la pena prendere il pro? Posted by **u/Typical-Plastic-3672** in r/TeenagersITA · 1 
- https://www.reddit.com/r/medschoolph/comments/1qigvl0/what_ai_tools_are_you_actually_using_for_studying/ —  Title: What AI tools are you actually using for studying? : r/medschoolph URL: https://www.reddit.com/r/medschoolph/comments/1qigvl0/what_ai_tools_are_you_actually_using_for_studying/ Published: 2026-01-20T23:12:24.000Z Author: u/Independent-Cook304 Highlights: # What AI tools are you actually using for studying? Posted by **u/Independent-Cook304** in r/medschoolph · 15 points · 13 comments · Jan
- https://www.reddit.com/r/Teachers/comments/1kpacfh/how_do_i_deal_with_these_math_ai/ —  Title: how do i deal with these math ai? : r/Teachers URL: https://www.reddit.com/r/Teachers/comments/1kpacfh/how_do_i_deal_with_these_math_ai/ Published: 2025-10-26T00:00:00.000Z Author: u/Repulsive-Past3637 Highlights: # how do i deal with these math ai? Posted by **u/Repulsive-Past3637** in r/Teachers · 135 points · 117 comments · May 18, 2025 at 3:10 AM UTC I really don’t know what to do. Gau
- https://www.reddit.com/r/GCSE/comments/1nkcbj0/ai_studyapps_good_or_bad/ — Title: AI Studyapps. Good or bad? : r/GCSE URL: https://www.reddit.com/r/GCSE/comments/1nkcbj0/ai_studyapps_good_or_bad/ Published: 2025-09-18T16:02:55.000Z Author: u/1stClassMaths Highlights: **u/cloudsfallen** · 6 points · September 18, 2025 at 4:13 PM UTC > I don’t like using AI for study, and I don’t use TikTok, but I have had a couple run-ins with Gauth Math. It’s (currently) an idiot. It’s l
- https://www.reddit.com/r/bestaitools2025/comments/1qdxyfr/i_tested_a_few_ai_homework_apps_heres_what/ —  Title: I tested a few AI homework apps — here’s what actually felt useful as a student : r/bestaitools2025 URL: https://www.reddit.com/r/bestaitools2025/comments/1qdxyfr/i_tested_a_few_ai_homework_apps_heres_what/ Published: 2026-01-15T22:27:39.000Z Author: u/Independent-Cook304 Highlights: I’ve been testing a few AI homework/study apps recently, mostly for STEM subjects (math, CS, etc.), and wan
- https://www.reddit.com/r/highschool/comments/1ovr00x/gauth_ai/ —  Title: Gauth AI : r/highschool URL: https://www.reddit.com/r/highschool/comments/1ovr00x/gauth_ai/ Published: 2025-11-26T00:00:00.000Z Author: u/Lucas43924 Highlights: **u/aromenos** · 3 points · November 13, 2025 at 3:57 AM UTC > That's a matter of opinion brotato, I personally couldn't care less if you cheat your way through school, but I know there will be people in this comment section that d
- https://www.reddit.com/r/alevel/comments/1exyfgq/gauth_ai/ —  Title: Gauth ai : r/alevel URL: https://www.reddit.com/r/alevel/comments/1exyfgq/gauth_ai/ Published: 2024-08-21T19:20:32.000Z Author: u/Bookznsheet Highlights: Posted by **u/Bookznsheet** in r/alevel · 1 point · 1 comment · August 21, 2024 at 7:20 PM UTC So for all of summer I’ve been really busy and haven’t had time to do my maths homework. In fact I’ve had a shit year all together and this I’m
- https://www.reddit.com/r/Professors/comments/1kh7cbs/gauth_and_ai_use_during_inperson_exams/ —  Title: Gauth and AI use during in-person exams : r/Professors URL: https://www.reddit.com/r/Professors/comments/1kh7cbs/gauth_and_ai_use_during_inperson_exams/ Published: 2025-05-07T20:14:34.000Z Author: u/Bitter_Respond_1515 Highlights: # Gauth and AI use during in-person exams Posted by **u/Bitter_Respond_1515** in r/Professors · 7 points · 7 comments · May 7, 2025 at 8:14 PM UTC Perhaps you sa
- https://www.reddit.com/r/fucksparx/comments/1kyewom/i_love_gauth_ai/ —  Title: i love gauth AI : r/fucksparx URL: https://www.reddit.com/r/fucksparx/comments/1kyewom/i_love_gauth_ai/ Published: 2025-05-29T16:16:36.000Z Author: u/Financial-Ladder-954 Highlights: # i love gauth AI Posted by **u/Financial-Ladder-954** in r/fucksparx · 15 points · 13 comments · May 29, 2025 at 4:16 PM UTC ts does all my homework for me ## Top comments (9 shown of 13 reported) **u/baguett
- https://www.reddit.com/r/SNHU/comments/1furx7q/gauth/ —  Title: Gauth : r/SNHU URL: https://www.reddit.com/r/SNHU/comments/1furx7q/gauth/ Published: 2024-10-02T21:42:00.000Z Author: u/Pixiefeet78 Highlights: # Gauth Posted by **u/Pixiefeet78** in r/SNHU · 0 points · 13 comments · October 2, 2024 at 9:42 PM UTC Has anyone used this app? I start pre calculus in jan and apparently you can take a picture of the problem and itll show you a step by step solu
- https://www.reddit.com/r/GauthmathHomeworkHelp/comments/l2n2kn/discuss_what_are_your_feelings_to_our_app/ — Title: [ discuss ] What are your feelings to our APP Gauthmath !!! : r/GauthmathHomeworkHelp URL: https://www.reddit.com/r/GauthmathHomeworkHelp/comments/l2n2kn/discuss_what_are_your_feelings_to_our_app/ Published: 2021-01-22T12:49:51.000Z Author: u/Gauthmath_Kevin Highlights: **u/1_e1-** · 1 point · February 9, 2021 at 4:19 AM UTC > I think it’s an amazing idea and even better that it’s free. The
- https://www.reddit.com/r/learnmath/comments/1hg1m3l/asked_for_help_and_two_different_ai_apps_gave_me/ —  Title: Asked for help and two different AI apps gave me ... URL: https://www.reddit.com/r/learnmath/comments/1hg1m3l/asked_for_help_and_two_different_ai_apps_gave_me/ Published: 2025-10-26T00:00:00.000Z Author: u/LuckyCycle5862 Highlights: Posted by **u/LuckyCycle5862** in r/learnmath · 0 points · 9 comments · December 17, 2024 at 3:28 AM UTC QUESTION: Write an equation for the line AB. A(-6,7) a
- https://www.reddit.com/r/facepalm/comments/1aq3ecl/math_solving_app_ad_gets_the_answer_wrong/ —  Title: Math Solving App Ad gets the answer wrong : r/facepalm URL: https://www.reddit.com/r/facepalm/comments/1aq3ecl/math_solving_app_ad_gets_the_answer_wrong/ Published: 2024-02-13T20:19:26.000Z Author: u/dchitt94 Highlights: # Math Solving App Ad gets the answer wrong Posted by **u/dchitt94** in r/facepalm · 7 points · 6 comments · February 13, 2024 at 8:19 PM UTC Advertisement for “Gauthmath”
- https://www.reddit.com/r/infuriatingasfuck/comments/1bkmhqw/guess_they_were_in_the_75/ —  Title: guess they were in the 75% : r/infuriatingasfuck URL: https://www.reddit.com/r/infuriatingasfuck/comments/1bkmhqw/guess_they_were_in_the_75/ Published: 2024-03-22T00:41:19.000Z Author: u/Inner_Second602 Highlights: # guess they were in the 75% Posted by **u/Inner_Second602** in r/infuriatingasfuck · 14 points · 2 comments · March 22, 2024 at 12:41 AM UTC this is some sort of ai app that sa
- https://www.reddit.com/r/mathmemes/comments/1f228vu/aw_yes_cant_wait_to_use_this_to_cheat_on_my_math/ —  Title: Aw yes, can’t wait to use this to cheat on my math homework : r/mathmemes URL: https://www.reddit.com/r/mathmemes/comments/1f228vu/aw_yes_cant_wait_to_use_this_to_cheat_on_my_math/ Published: 2024-08-26T23:15:16.000Z Author: u/SpudDud17 Highlights: **u/lifeistrulyawesome** · 637 points · August 27, 2024 at 12:55 AM UTC > Last semester I spent 30 mins arguing with a student who was sure I m
- https://www.reddit.com/r/studytips/comments/1ok419e/has_anyone_tried_nerdmask_or_knowunity/ —  Title: Has anyone tried Nerdmask or Knowunity? : r/studytips URL: https://www.reddit.com/r/studytips/comments/1ok419e/has_anyone_tried_nerdmask_or_knowunity/ Published: 2025-10-30T16:15:17.000Z Author: u/Tasty-Direction-4897 Highlights: # Has anyone tried Nerdmask or Knowunity? Posted by **u/Tasty-Direction-4897** in r/studytips · 2 points · 0 comments · October 30, 2025 at 4:15 PM UTC I have see
- https://www.reddit.com/r/INAIR/comments/1snfyak/studying_with_the_pod_part_2/ —  Title: Studying with the POD part 2 : r/INAIR URL: https://www.reddit.com/r/INAIR/comments/1snfyak/studying_with_the_pod_part_2/ Published: 2026-04-16T20:47:46.000Z Author: u/noob1269 Highlights: The next stop we will be making is with the app, KnowUnity. This app has a lot of functionality. First, let's start with quizzes. When you set up KnowUnity, you can set what level of education you are lo
- https://www.reddit.com/r/GCSE/comments/1r232rx/is_knowunity_a_trusted_tiktok_partner/ —  Title: Is Knowunity a trusted tiktok partner? : r/GCSE URL: https://www.reddit.com/r/GCSE/comments/1r232rx/is_knowunity_a_trusted_tiktok_partner/ Published: 2026-02-11T17:08:45.000Z Author: u/bethcantplayroblox Highlights: # Is Knowunity a trusted tiktok partner? Posted by **u/bethcantplayroblox** in r/GCSE · 0 points · 3 comments · February 11, 2026 at 5:08 PM UTC The reason I’m posting this on 
- https://www.reddit.com/r/GCSE/comments/1gk5hko/apps_like_knowunity/ —  Title: Apps like knowunity : r/GCSE URL: https://www.reddit.com/r/GCSE/comments/1gk5hko/apps_like_knowunity/ Published: 2024-11-05T12:27:15.000Z Author: u/Appropriate-Glass871 Highlights: # Apps like knowunity Posted by **u/Appropriate-Glass871** in r/GCSE · 3 points · 2 comments · November 5, 2024 at 12:27 PM UTC Heyy, i just wanted to ask if anyone knew any apps like knowunity? a lot of people 
- https://www.reddit.com/r/Gauth_Official/comments/1vu1zca/sometimes_you_need_a_little_more_help/ —  Title: Sometimes you need a little more help : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1vu1zca/sometimes_you_need_a_little_more_help/ Published: 2026-08-21T01:10:48.000Z Author: u/Gauth_Official Highlights: # Sometimes you need a little more help Posted by **u/Gauth_Official** in r/Gauth_Official · 8 points · 20 comments · August 21, 2026 at 1:10 AM UTC Which class 
- https://www.reddit.com/r/domeafavor/comments/174666l/please_sign_up_to_guathmath_using_my_link/ —  Title: Please sign up to GuathMath using my link : r/domeafavor URL: https://www.reddit.com/r/domeafavor/comments/174666l/please_sign_up_to_guathmath_using_my_link/ Published: 2023-10-09T23:18:55.000Z Author: u/Euphoric-Lion6288 Highlights: # Please sign up to GuathMath using my link Posted by **u/Euphoric-Lion6288** in r/domeafavor · 1 point · 0 comments · October 9, 2023 at 11:18 PM UTC My math
- https://www.reddit.com/r/Gauth_Official/comments/1wb4e3a/do_you_learn_better_when_you_can_see_it/ —  Title: Do you learn better when you can see it? : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1wb4e3a/do_you_learn_better_when_you_can_see_it/ Published: 2026-09-26T00:00:00.000Z Author: u/Gauth_Official Highlights: # Do you learn better when you can see it? Posted by **u/Gauth_Official** in r/Gauth_Official · 9 points · 24 comments · September 8, 2026 at 11:12 PM UTC T
- https://www.reddit.com/r/TeachingUK/comments/1g5andb/ai_homework_cheating/ —  Title: AI homework cheating : r/TeachingUK URL: https://www.reddit.com/r/TeachingUK/comments/1g5andb/ai_homework_cheating/ Published: 2024-10-16T21:29:25.000Z Author: u/Personal_Sport7775 Highlights: # AI homework cheating Posted by **u/Personal_Sport7775** in r/TeachingUK · 1 point · 2 comments · October 16, 2024 at 9:29 PM UTC We currently use Sparx maths for homework and are having a bit of an
- https://www.reddit.com/r/TeachingUK/comments/sjwcq4/has_anyone_come_across_a_potential_homework_cheat/ —  Title: Has anyone come across a potential “homework cheat” app called Gauthmathematics? : r/TeachingUK URL: https://www.reddit.com/r/TeachingUK/comments/sjwcq4/has_anyone_come_across_a_potential_homework_cheat/ Published: 2022-02-03T22:28:14.000Z Author: u/TheLonesomeChode Highlights: # Has anyone come across a potential “homework cheat” app called Gauthmathematics? Posted by **u/TheLonesomeChode
- https://www.reddit.com/r/Teachers/comments/u91myw/math_teachers_are_you_aware_of_gauthmath/ —  Title: Math teachers. Are you aware of Gauthmath? URL: https://www.reddit.com/r/Teachers/comments/u91myw/math_teachers_are_you_aware_of_gauthmath/ Published: 2022-10-26T00:00:00.000Z Author: u/thegr8mak Highlights: # Math teachers. Are you aware of Gauthmath? Posted by **u/thegr8mak** in r/Teachers · 6 points · 4 comments · April 22, 2022 at 12:24 AM UTC AI has progressed bounds and leaps. Photom
- https://www.reddit.com/r/photomath/comments/yk0x31/gauthmath/ — Title: Gauthmath : r/photomath URL: https://www.reddit.com/r/photomath/comments/yk0x31/gauthmath/ Published: 2022-11-02T09:54:34.000Z Author: u/Suspicious-Grass-186 Highlights: # Gauthmath Posted by **u/Suspicious-Grass-186** in r/photomath · 4 points · 5 comments · November 2, 2022 at 9:54 AM UTC Is gauthmath good for earning? ## Top comments (4 shown of 5 reported) **u/tonystocky** · 3 points · 
- https://www.reddit.com/r/fucksparx/comments/1ao857i/photomath_exists/ —  Title: Photomath exists : r/fucksparx URL: https://www.reddit.com/r/fucksparx/comments/1ao857i/photomath_exists/ Published: 2024-02-11T13:38:14.000Z Author: u/iamsusboii Highlights: # Photomath exists Posted by **u/iamsusboii** in r/fucksparx · 6 points · 6 comments · February 11, 2024 at 1:38 PM UTC Don’t pay for help retards ## Top comments (5 shown of 6 reported) **u/Gizmosmells** · 5 points ·
- https://www.reddit.com/r/Acellus_Academy/comments/1i515in/any_app_that_is_good_like_gauth/ —  Title: any app that is good like gauth? : r/Acellus_Academy URL: https://www.reddit.com/r/Acellus_Academy/comments/1i515in/any_app_that_is_good_like_gauth/ Published: 2025-01-19T15:37:54.000Z Author: u/natsumepills Highlights: i did not know that gauth was made by bytedance so does anyone know any apps that's just as good as gauth please im literally about to cry ... ## Top comments (13 shown) **
- https://www.reddit.com/r/APStudents/comments/1qcjqfs/do_you_use_any_ai_tools_like_gauth_or_photomath/ —  Title: Do you use any AI tools like Gauth or Photomath for homework and assignments? : r/APStudents URL: https://www.reddit.com/r/APStudents/comments/1qcjqfs/do_you_use_any_ai_tools_like_gauth_or_photomath/ Published: 2026-01-14T10:18:50.000Z Author: u/Hopeful_Coast7628 Highlights: # Do you use any AI tools like Gauth or Photomath for homework and assignments? Posted by **u/Hopeful_Coast7628** in
- https://www.reddit.com/r/assholedesign/comments/ttdqji/to_see_a_answer_in_gauthmath_you_need_to_download/ —  Title: To see a answer in Gauthmath you need to download the app EVEN IF YOU ARE IN PC. : r/assholedesign URL: https://www.reddit.com/r/assholedesign/comments/ttdqji/to_see_a_answer_in_gauthmath_you_need_to_download/ Published: 2022-04-01T00:22:03.000Z Author: u/N00b22 Highlights: # To see a answer in Gauthmath you need to download the app EVEN IF YOU ARE IN PC. Posted by **u/N00b22** in r/asshol
- https://www.reddit.com/r/mathproblems/comments/1sysflp/help_with_finding_a_math_solver_website/ —  Title: Help with finding a math solver website : r/mathproblems URL: https://www.reddit.com/r/mathproblems/comments/1sysflp/help_with_finding_a_math_solver_website/ Published: 2026-04-29T08:08:18.000Z Author: u/0_anastasia_0 Highlights: I remember using a website that let you use your camera to take a picture of the problem, it would solve it for you and give you two options for the steps involve
- https://www.reddit.com/r/maths/comments/13hgqb0/is_there_an_app_or_website_which_works_like_gauth/ —  Title: Is there an app or Website which works like gauth math (in the sense that it can solve questions from a screenshot) but is free : r/maths URL: https://www.reddit.com/r/maths/comments/13hgqb0/is_there_an_app_or_website_which_works_like_gauth/ Published: 2023-05-14T16:33:24.000Z Author: u/Suspicious_Place308 Highlights: # Is there an app or Website which works like gauth math (in the sense t
- https://www.reddit.com/r/Knowunityapp/comments/1szpfa9/welcome_to_rknowunityapp_start_here/ —  Title: 👋 Welcome to r/Knowunityapp - Start Here! : r/Knowunityapp URL: https://www.reddit.com/r/Knowunityapp/comments/1szpfa9/welcome_to_rknowunityapp_start_here/ Published: 2026-04-30T07:49:13.000Z Author: u/KnowunityApp Highlights: # 👋 Welcome to r/Knowunityapp - Start Here! Posted by **u/KnowunityApp** in r/Knowunityapp · 1 point · 0 comments · April 30, 2026 at 7:49 AM UTC **Knowunity is the 
- https://www.reddit.com/r/Knowunity_UK/comments/1q83hv0/introduce_myself/ —  Title: Introduce myself : r/Knowunity_UK URL: https://www.reddit.com/r/Knowunity_UK/comments/1q83hv0/introduce_myself/ Published: 2026-01-09T09:05:14.000Z Author: u/Diar_Knowunity Highlights: # Introduce myself Posted by **u/Diar_Knowunity** in r/Knowunity_UK · 1 point · 0 comments · January 9, 2026 at 9:05 AM UTC Heyy, welcome to our UK Chat! I hope you are doing fine! Let me first introduce mys
- https://www.reddit.com/r/ALevelEnglishLit/comments/1esef3y/revision_resources_on_knowunity/ —  Title: Revision resources on Knowunity : r/ALevelEnglishLit URL: https://www.reddit.com/r/ALevelEnglishLit/comments/1esef3y/revision_resources_on_knowunity/ Published: 2024-08-14T22:16:17.000Z Author: u/Doseoffjerdan_6 Highlights: # Revision resources on Knowunity Posted by **u/Doseoffjerdan_6** in r/ALevelEnglishLit · 1 point · 0 comments · August 14, 2024 at 10:16 PM UTC Hi everyone, I hope you
- https://www.reddit.com/r/abitur/comments/1kzvm8q/knowunity_pro/ —  Title: Knowunity pro : r/abitur URL: https://www.reddit.com/r/abitur/comments/1kzvm8q/knowunity_pro/ Published: 2025-05-31T12:11:35.000Z Author: u/Budget_Technician267 Highlights: # Knowunity pro Posted by **u/Budget_Technician267** in r/abitur · 2 points · 2 comments · May 31, 2025 at 12:11 PM UTC Kein mir jemand bitte nur diese zwei Sachen schicken , weil hatte bis jetzt in keine Deutscharbeit 
- https://www.reddit.com/r/study/comments/1b6bbu4/what_apps_do_you_use_for_studying_and_staying/ —  Title: What apps do you use for studying and staying organized? : r/study URL: https://www.reddit.com/r/study/comments/1b6bbu4/what_apps_do_you_use_for_studying_and_staying/ Published: 2024-03-04T13:49:37.000Z Author: u/bich67 Highlights: # What apps do you use for studying and staying organized? Posted by **u/bich67** in r/study · 9 points · 1 comment · March 4, 2024 at 1:49 PM UTC Hey I'm looki
- https://www.reddit.com/r/school/comments/1i50rxj/looking_for_new_homework_app/ —  Title: Looking for new homework app : r/school URL: https://www.reddit.com/r/school/comments/1i50rxj/looking_for_new_homework_app/ Published: 2025-01-19T15:20:52.000Z Author: u/numbzyyuh Highlights: # Looking for new homework app Posted by **u/numbzyyuh** in r/school · 10 points · 21 comments · January 19, 2025 at 3:20 PM UTC Recently Gauth Ai got banned due to the tiktok ban. All I had to do was
- https://www.reddit.com/r/fucksparx/comments/1j61vaw/i_recommend_a_app_called_gauth_on_the_play_store/ —  Title: I recommend a app called “Gauth” on the play store and App Store to do your spare questions for you it very rarely gets them wrong : r/fucksparx URL: https://www.reddit.com/r/fucksparx/comments/1j61vaw/i_recommend_a_app_called_gauth_on_the_play_store/ Published: 2025-03-07T22:14:36.000Z Author: u/Fun_Kaleidoscope6495 Highlights: # I recommend a app called “Gauth” on the play store and App 
- https://www.reddit.com/r/Gauth_Official/comments/1vhiagl/gauth_ai_courses_are_now_available_on_the_web_and/ — Title: Gauth AI Courses are now available on the web AND in the app. : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1vhiagl/gauth_ai_courses_are_now_available_on_the_web_and/ Published: 2026-08-06T22:07:55.000Z Author: u/Gauth_Official Highlights: # Gauth AI Courses are now available on the web AND in the app. Posted by **u/Gauth_Official** in r/Gauth_Official · 3 points 
- https://www.reddit.com/r/Gauth_Official/comments/1wj8mmp/stop_prompting_start_studying/ —  Title: Stop Prompting, Start Studying : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1wj8mmp/stop_prompting_start_studying/ Published: 2026-09-17T22:37:47.000Z Author: u/Gauth_Official Highlights: # Stop Prompting, Start Studying Posted by **u/Gauth_Official** in r/Gauth_Official · 7 points · 23 comments · September 17, 2026 at 10:37 PM UTC Still spending half your study
- https://www.reddit.com/r/Gauth_Official/comments/1wei938/pov_you_found_a_study_tool_that_actually_works/ —  Title: POV you found a study tool that actually works : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1wei938/pov_you_found_a_study_tool_that_actually_works/ Published: 2026-09-12T17:14:48.000Z Author: u/Gauth_Official Highlights: # POV you found a study tool that actually works Posted by **u/Gauth_Official** in r/Gauth_Official · 1 point · 0 comments · September 12, 2026
- https://www.reddit.com/r/Gauth_Official/comments/1w4npw0/support_gauth_ai_course_on_product_hunt/ —  Title: Support Gauth AI Course on Product Hunt : r/Gauth_Official URL: https://www.reddit.com/r/Gauth_Official/comments/1w4npw0/support_gauth_ai_course_on_product_hunt/ Published: 2026-09-01T20:08:23.000Z Author: u/Gauth_Official Highlights: # Support Gauth AI Course on Product Hunt Posted by **u/Gauth_Official** in r/Gauth_Official · 3 points · 0 comments · September 1, 2026 at 8:08 PM UTC Today
- https://www.reddit.com/r/Appnalyzer_com/comments/1oiwq6n/gauth_ai_study_companion_records_1179003_new/ —  Title: Gauth: AI Study Companion records 1,179,003 new downloads in a single day : r/Appnalyzer_com URL: https://www.reddit.com/r/Appnalyzer_com/comments/1oiwq6n/gauth_ai_study_companion_records_1179003_new/ Published: 2025-10-29T05:54:29.000Z Author: u/Far_Abies_2069 Highlights: # Gauth: AI Study Companion records 1,179,003 new downloads in a single day Posted by **u/Far_Abies_2069** in r/Appnal
- https://www.reddit.com/r/AIToolTesting/comments/1fh7cd8/i_tried_gauth_ai_for_a_month_heres_what_i_learned/ —  Title: I Tried Gauth AI for a Month: Here's What I Learned : r/AIToolTesting URL: https://www.reddit.com/r/AIToolTesting/comments/1fh7cd8/i_tried_gauth_ai_for_a_month_heres_what_i_learned/ Published: 2024-09-15T07:52:38.000Z Author: u/DK_Stark Highlights: I recently had the opportunity to try out Gauth AI, a revolutionary math learning platform that uses AI-powered tools to help students learn an
- https://www.reddit.com/r/AskTeachers/comments/1nkuvtq/hey_student_here_what_is_everyones_opinion_gauth/ —  Title: hey student here! what is everyone's opinion gauth and similar tools. : r/AskTeachers URL: https://www.reddit.com/r/AskTeachers/comments/1nkuvtq/hey_student_here_what_is_everyones_opinion_gauth/ Published: 2025-09-19T05:14:55.000Z Author: u/depressedhumannn Highlights: # hey student here! what is everyone's opinion gauth and similar tools. Posted by **u/depressedhumannn** in r/AskTeachers 
- https://www.reddit.com/r/teenagers/comments/1i4sgzd/gauth_is_out_which_app_can_we_use_now/ —  Title: Gauth is OUT! Which app can we use now? : r/teenagers URL: https://www.reddit.com/r/teenagers/comments/1i4sgzd/gauth_is_out_which_app_can_we_use_now/ Published: 2025-01-19T06:38:38.000Z Author: u/StudywithOliver Highlights: # Gauth is OUT! Which app can we use now? Posted by **u/StudywithOliver** in r/teenagers · 3 points · 28 comments · January 19, 2025 at 6:38 AM UTC Need some alternativ
- https://www.reddit.com/r/personalfinance/comments/1ouuppp/gauth_ai_refund_policy/ — Title: Gauth AI refund policy : r/personalfinance URL: https://www.reddit.com/r/personalfinance/comments/1ouuppp/gauth_ai_refund_policy/ Published: 2025-11-12T03:39:40.000Z Author: u/Numerous_Tank5240 Highlights: # Gauth AI refund policy Posted by **u/Numerous_Tank5240** in r/personalfinance · 0 points · 1 comment · November 12, 2025 at 3:39 AM UTC Hello so basically I am wondering how I would be 
- https://www.reddit.com/r/AppleCard/comments/1iarv0p/pending_charge/ —  Title: Pending charge : r/AppleCard URL: https://www.reddit.com/r/AppleCard/comments/1iarv0p/pending_charge/ Published: 2025-01-26T22:04:08.000Z Author: u/Classic_Raspberry_60 Highlights: # Pending charge Posted by **u/Classic_Raspberry_60** in r/AppleCard · 1 point · 3 comments · January 26, 2025 at 10:04 PM UTC I had a subscription for gauth which was 3 days and i cancelled it the same day then
- https://www.reddit.com/r/applehelp/comments/16eejkt/refund_denied_twice_after_calling/ —  Title: Refund denied twice after calling : r/applehelp URL: https://www.reddit.com/r/applehelp/comments/16eejkt/refund_denied_twice_after_calling/ Published: 2023-09-09T19:34:34.000Z Author: u/DaFreakingGoat78 Highlights: # Refund denied twice after calling Posted by **u/DaFreakingGoat78** in r/applehelp · 1 point · 17 comments · September 9, 2023 at 7:34 PM UTC I was charged 34 dollars for Gauth