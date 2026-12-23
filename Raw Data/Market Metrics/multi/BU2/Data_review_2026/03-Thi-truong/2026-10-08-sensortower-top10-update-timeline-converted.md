---
title: "Sensor Tower — Top 10 đối thủ × timeline update (Learn Japanese / Korean / Chinese), 2025-01 → 2026-09"
date: 2026-10-08
tags: [data-review-2026, market, sensor-tower, converted]
---

> **Nguồn**: download/revenue theo tháng × nước × platform (export Sensor Tower mới, 2025-01 → 2026-09, gồm app Migii) + `update_history (2).csv` + `retention.csv` trong folder Sensor Tower + file export bổ sung timeline Bunpo & MOJiTest `e7da0b22-c93e-42bc-93bb-2c76b65e974b.csv` (cùng định dạng update_history). **Không dùng** `download_rev.csv` cũ (thiếu app Migii).
> **Script**: `scripts/data_review_2026_market_top10_update_win.py` (chạy lại được). File gốc download/revenue nằm ngoài repo (`Migii/2027/Thị trường/Sensor Tower/`, 3 file ~35–60MB; bản `_by_country` trùng md5 với bản thường).
> **Cách đọc**: ShareRV/ShareDL = % doanh thu/download của app trong tổng category (đã loại app không học ngôn ngữ: Simeji, ランチャ, Langmate, Studycat, MochiVocab). Lift = share TB (M+1, M+2) / share TB (M−2, M−1) − 1, M = tháng có update. "Bền" = share tháng M+3 còn cao hơn mức trước update (R = doanh thu, D = download). Tương quan theo thời gian, không phải nhân quả.
> Báo cáo phân tích: [[reports/yearly/2026-product.md]]. Timeline bổ sung cho app không có trong Sensor Tower: [[2026-10-08-appstore-version-history-top10-bo-sung-converted]].



## Learn Japanese

Tổng category (đã loại app không học ngôn ngữ): DL 9T25 9,866,017 → 9T26 9,580,444 (-2.9%); RV 9T25 $7,029,903 → 9T26 $6,574,264 (-6.5%)

Category theo tháng (DL | RV$):

| Tháng | 2025-01 | 2025-02 | 2025-03 | 2025-04 | 2025-05 | 2025-06 | 2025-07 | 2025-08 | 2025-09 | 2025-10 | 2025-11 | 2025-12 | 2026-01 | 2026-02 | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | 2026-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DL | 1,248,558 | 1,037,668 | 1,095,082 | 992,152 | 1,088,097 | 1,082,810 | 1,243,582 | 1,074,657 | 1,003,411 | 960,252 | 883,993 | 830,644 | 1,202,443 | 921,988 | 938,961 | 1,111,731 | 1,114,291 | 1,318,615 | 1,139,723 | 1,015,475 | 817,217 |
| RV | 869,242 | 706,705 | 817,125 | 748,492 | 714,769 | 719,989 | 798,325 | 846,992 | 808,264 | 788,102 | 858,662 | 894,485 | 1,100,868 | 802,905 | 781,982 | 681,073 | 645,311 | 708,399 | 669,576 | 616,341 | 567,808 |

### Bảng xếp hạng

| # | App | Publisher | RV 9T25 | RV 9T26 | YoY RV | Share RV 26 | DL 9T25 | DL 9T26 | YoY DL | Share DL 26 | RPD 26 | iOS % RV | Top 3 nước RV 26 (share app) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Bunpo: Language Learning | Bunpo | 769,822 | 1,182,332 | +53.6% | 18.0% | 444,739 | 1,868,128 | +320.1% | 19.5% | 0.63 | 65% | US 32%, DE 6%, JP 5% |
| 2 | Teuida: Learn Languages | TEUIDA | 1,043,709 | 1,162,462 | +11.4% | 17.7% | 1,134,396 | 1,083,124 | -4.5% | 11.3% | 1.07 | 83% | US 56%, GB 5%, JP 5% |
| 3 | Readle: Learn Languages Daily | A-Type Technologies | 1,064,794 | 887,983 | -16.6% | 13.5% | 491,969 | 388,766 | -21.0% | 4.1% | 2.28 | 76% | TW 28%, DE 13%, CH 8% |
| 4 | renshuu - Japanese learning | renshuu.org | 332,681 | 351,692 | +5.7% | 5.3% | 303,469 | 377,933 | +24.5% | 3.9% | 0.93 | 66% | US 54%, DE 6%, CA 5% |
| 5 | Todaii: Learn Japanese N5-N1 | Mobile Learning | 379,425 | 289,520 | -23.7% | 4.4% | 382,369 | 346,752 | -9.3% | 3.6% | 0.83 | 74% | TW 20%, JP 16%, KR 9% |
| 6 | Satori Reader | Brak Software | 268,646 | 237,908 | -11.4% | 3.6% | 3,166 | 978 | -69.1% | 0.0% | 243.26 | 75% | US 50%, GB 5%, CA 5% |
| 7 | MOJi辞書: 日语专业学习词典 | Hugecore Information Technology | 535,643 | 214,500 | -60.0% | 3.3% | 271,209 | 156,844 | -42.2% | 1.6% | 1.37 | 94% | CN 47%, JP 26%, TW 19% |
| 8 | MOJiTest: 日语考级考研高考背词等级备考与词汇量测试 | Hugecore Information Technology | 249,607 | 187,657 | -24.8% | 2.9% | 156,304 | 90,445 | -42.1% | 0.9% | 2.07 | 98% | CN 80%, TW 9%, JP 8% |
| 9 | Wagotabi | Wagotabi | 131,500 | 147,989 | +12.5% | 2.3% | 57,779 | 58,008 | +0.4% | 0.6% | 2.55 | 42% | FR 21%, US 15%, MX 4% |
| 10 | Shinobi: Read & Learn Japanese | Shinobi LLC | 39,677 | 141,308 | +256.2% | 2.1% | 77,974 | 206,972 | +165.4% | 2.2% | 0.68 | 61% | JP 16%, FR 9%, US 8% |
| — | [eUp] Migii JLPT: JLPT test N5-N1 | Linh Nguyen | 317,833 | 285,364 | -10.2% | 4.3% | 577,448 | 629,440 | +9.0% | 6.6% | 0.45 | 74% | JP 23%, TW 19%, HK 6% |
| — | [eUp] Learn Japanese: HeyJapan | Linh Nguyen | 316,176 | 217,047 | -31.4% | 3.3% | 1,261,371 | 794,283 | -37.0% | 8.3% | 0.27 | 41% | KR 31%, TW 17%, US 4% |
| — | [eUp] Mazii - Japanese Dictionary | Mastering Japanese | 196,007 | 128,118 | -34.6% | 1.9% | 800,452 | 516,299 | -35.5% | 5.4% | 0.25 | 77% | JP 47%, TW 24%, VN 7% |

### Thay đổi doanh thu theo nước (9T25 → 9T26), top 5 nước của app

- **Bunpo: Language Learning**: US $342,659→$382,995 (DL 114,259→180,855); GB $51,568→$56,306 (DL 24,973→33,390); DE $33,043→$70,923 (DL 19,122→57,881); JP $34,367→$60,592 (DL 27,189→57,575); AU $34,732→$42,170 (DL 14,108→18,410)
- **Teuida: Learn Languages**: US $538,386→$645,653 (DL 358,298→304,450); GB $69,667→$63,135 (DL 72,783→61,612); JP $50,290→$62,699 (DL 48,491→56,340); DE $54,352→$51,303 (DL 61,997→47,637); CA $32,009→$33,127 (DL 33,499→37,108)
- **Readle: Learn Languages Daily**: TW $330,952→$245,497 (DL 241,569→160,720); DE $135,464→$113,587 (DL 110,926→101,934); CH $74,050→$67,949 (DL 14,864→11,056); HK $69,344→$50,217 (DL 54,712→33,858); JP $66,818→$44,125 (DL 4,825→8,889)
- **renshuu - Japanese learning**: US $147,700→$189,054 (DL 87,490→107,481); DE $24,440→$19,434 (DL 17,164→18,232); GB $24,114→$13,810 (DL 16,709→20,194); CA $18,623→$18,438 (DL 12,585→13,807); AU $15,503→$12,021 (DL 11,562→14,512)
- **Todaii: Learn Japanese N5-N1**: TW $59,878→$57,623 (DL 47,835→48,828); JP $44,941→$45,079 (DL 67,889→78,681); US $57,944→$22,670 (DL 15,509→3,227); KR $35,670→$25,029 (DL 48,912→42,149); HK $20,354→$15,397 (DL 16,303→14,079)
- **Satori Reader**: US $108,529→$119,708 (DL 0→0); GB $22,056→$12,266 (DL 0→0); CA $14,817→$11,531 (DL 18→17); DE $15,871→$9,026 (DL 0→0); JP $16,375→$8,254 (DL 740→4)
- **MOJi辞書: 日语专业学习词典**: CN $353,577→$99,823 (DL 191,663→105,762); JP $85,856→$56,114 (DL 21,494→18,554); TW $56,782→$41,412 (DL 27,391→19,989); HK $15,387→$9,331 (DL 13,365→7,840); US $8,289→$903 (DL 7,194→1,004)
- **MOJiTest: 日语考级考研高考背词等级备考与词汇量测试**: CN $207,985→$149,792 (DL 116,103→54,347); TW $17,063→$16,409 (DL 20,151→20,704); JP $16,484→$14,934 (DL 14,022→11,449); HK $5,803→$4,172 (DL 5,337→3,763); KR $212→$865 (DL 0→0)
- **Wagotabi**: FR $15,070→$30,388 (DL 4,367→8,478); US $20,904→$22,548 (DL 15,456→17,459); DE $9,254→$5,854 (DL 4,344→3,032); TW $8,987→$5,363 (DL 878→513); ES $6,302→$4,667 (DL 1,732→1,642)
- **Shinobi: Read & Learn Japanese**: JP $7,013→$23,136 (DL 29,633→60,104); FR $2,372→$12,945 (DL 152→27,313); US $3,806→$11,058 (DL 18,580→20,000); DE $2,643→$10,807 (DL 10→9,649); GB $843→$8,909 (DL 3,218→7,529)
- **Migii JLPT: JLPT test N5-N1**: JP $53,096→$66,406 (DL 91,303→113,865); TW $38,064→$55,554 (DL 32,250→44,278); HK $19,132→$17,797 (DL 9,663→7,141); GB $19,249→$8,026 (DL 939→240); CN $20,852→$5,639 (DL 0→0)
- **Learn Japanese: HeyJapan**: KR $89,649→$67,368 (DL 237,498→165,183); TW $42,852→$36,045 (DL 75,223→84,141); US $25,141→$9,496 (DL 67,719→57,399); FR $17,388→$7,258 (DL 21,603→9,355); DE $13,938→$6,524 (DL 16,611→7,704)
- **Mazii - Japanese Dictionary**: JP $61,209→$60,686 (DL 122,557→70,895); TW $45,285→$30,796 (DL 80,379→44,703); VN $14,417→$9,116 (DL 122,847→76,882); ID $10,979→$3,944 (DL 337,304→277,499); HK $8,605→$4,350 (DL 11,268→2,504)

### Bunpo: Language Learning

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 104,490 | 84,406 | 79,873 | 79,083 | 79,467 | 81,654 | 91,028 | 93,368 | 76,454 | 79,686 | 96,883 | 106,967 | 163,933 | 136,886 | 102,313 | 125,010 | 127,310 | 153,259 | 146,159 | 119,780 | 107,681 |
| ShareRV | 12.0 | 11.9 | 9.8 | 10.6 | 11.1 | 11.3 | 11.4 | 11.0 | 9.5 | 10.1 | 11.3 | 12.0 | 14.9 | 17.0 | 13.1 | 18.4 | 19.7 | 21.6 | 21.8 | 19.4 | 19.0 |
| DL | 56,124 | 46,559 | 54,749 | 44,356 | 42,782 | 43,296 | 69,015 | 54,593 | 33,265 | 43,462 | 43,381 | 59,366 | 205,385 | 149,562 | 132,487 | 223,336 | 227,072 | 320,755 | 241,696 | 205,939 | 161,896 |
| ShareDL | 4.5 | 4.5 | 5.0 | 4.5 | 3.9 | 4.0 | 5.5 | 5.1 | 3.3 | 4.5 | 4.9 | 7.1 | 17.1 | 16.2 | 14.1 | 20.1 | 20.4 | 24.3 | 21.2 | 20.3 | 19.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-07 DL +29%, 2025-11 DL +40%, 2025-12 RV +31%, 2025-12 DL +185%, 2026-01 RV +44%, 2026-01 DL +201%, 2026-02 DL +56%, 2026-03 DL +27%, 2026-04 RV +27%, 2026-04 DL +28%, 2026-05 RV +28%, 2026-05 DL +33%, 2026-06 RV +27%, 2026-06 DL +25%

Update: 54 lần đổi version (đã gộp trùng), 5 bản chỉ fix/không ghi chú; 2 đổi tên/subtitle; 5 thay đổi top IAP; 2 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-01 | iap | ~ Lifetime $49.99→$39.99; ~ Bunpo Plus Yearly $39.99→$29.99 | — | — |  |
| 2025-01-13 | version/a | The streak feature has been added to encourage daily usage.<br>Minor bug fixes and performance improvements have been made. | — | — |  |
| 2025-02-02 | version/i | New feature! The Voice Call lesson is now available in the Japanese JLPT N5 course. | — | — |  |
| 2025-02-10 | version/a | Conversation translator feature is now available!<br>The streak feature has been added to encourage daily usage.<br>Minor bug fixes and performance improvements have been made. | — | — |  |
| 2025-03-19 | version/i | - Improved performance for voice call and the conversation translator - Added illustrations to lessons | -10% | -6% | R−/D− |
| 2025-05-19 | version/i | Home redesign is here! | +12% | +1% | R+/D+ |
| 2025-05-21 | version/i | Home redesign! | +12% | +1% | R+/D+ |
| 2025-05-28 | version/i | Home redesign, Leagues & XP! | +12% | +1% | R+/D+ |
| 2025-05-31 | version/i | Leagues, XP and Home redesign! | +12% | +1% | R+/D+ |
| 2025-06-11 | iap | + Bunpo Plus Lifetime $39.99; − Lifetime $39.99 | +3% | +27% | R−/D− |
| 2025-07-22 | version/a | League is here! | -9% | +6% | R−/D+ |
| 2025-07-24 | version/i | New feature: Monthly Challenge is now available! | -9% | +6% | R−/D+ |
| 2025-08-15 | version/i | New lesson Checkpoint is here! UI/UX improves. | -14% | -18% | R−/D+ |
| 2025-09-20 | version/i | New features:  Streak Guard Smart notification Checkpoint | -5% | -11% | R+/D+ |
| 2025-09-20 | category | [6006, 6017] → [6017] | -5% | -11% | R+/D+ |
| 2025-09-23 | version/a | We fixed a few small bugs this time. | -5% | -11% | R+/D+ |
| 2025-09-30 | version/a | Checkpoint is here! | -5% | -11% | R+/D+ |
| 2025-10-01 | version/i | - Korean upper intermediate course is available now - Fixed review SRS bug | +13% | +44% | R+/D+ |
| 2025-10-23 | version/i | - Performance improvements - Faster app launch time  If you enjoy using Bunpo, please leave a review on the App Store. It means a lot to us. Thank you! :) | +13% | +44% | R+/D+ |
| 2025-11-07 | version/i | Progress synced across platforms | +37% | +209% | R+/D+ |
| 2025-11-14 | version/i | We’ve improved stability for voice call feature | +37% | +209% | R+/D+ |
| 2025-11-19 | iap | ~ Bunpo Plus Yearly $29.99→$33.99 | +37% | +209% | R+/D+ |
| 2025-11-20 | iap | ~ Bunpo Plus Lifetime $39.99→$44.99 | +37% | +209% | R+/D+ |
| 2025-12-22 | version/i | Bunpo now supports Spanish, French, Indonesian, and German! Enjoy learning in your preferred language. | +49% | +253% | R+/D+ |
| 2025-12-22 | version/a | Bunpo now supports Spanish, French, Indonesian, and German!<br>Enjoy learning in your preferred language. | +49% | +253% | R+/D+ |
| 2025-12-31 | version/i | We’ve launched new features to deepen your language learning experience with Bunpo, designed to help you speak more, learn faster, and stay engaged along the way. You’ll find new Video call lessons focused on real life conversation, audio-first custom roleplay that feels natural rather than scripted, and expanded local | +49% | +253% | R+/D+ |
| 2025-12-31 | event | Video call | +49% | +253% | R+/D+ |
| 2026-01-31 | event | Video call | +30% | +152% | R+/D+ |
| 2026-03-05 | version/i | We've released a new Bunpo update! Cherry blossoms are starting to bloom in Japan, and spring is in the air. To match the season, we've made some nice improvements and fixes to make the app a little more enjoyable to use. Thank you for always learning with Bunpo!  - You can now swipe left and right on the streak calend | +19% | +22% | R+/D+ |
| 2026-03-06 | iap | ~ Bunpo Plus Yearly $33.99→$39.99 | +19% | +22% | R+/D+ |
| 2026-03-16 | version/a | We just shipped a fresh update for Bunpo!<br><br>Spring is slowly making its way around the world, and we&#39;ve been busy planting some improvements to help your studies bloom. As always, thank you for learning with Bunpo!<br><br>• You can now earn XP from video call lessons<br>• Smoother loading animations throughout | +19% | +22% | R+/D+ |
| 2026-03-24 | version/a | Cherry blossoms are blooming and so is your Japanese! 🌸<br><br>We squashed a few bugs and polished things up behind the scenes. Thanks for learning Japanese with Bunpo — keep it up! 💪 | +19% | +22% | R+/D+ |
| 2026-03-26 | version/i | We've released a new Bunpo update!    April is almost here - it's the season for fresh starts. We've updated Bunpo to make it a little nicer to use, with a focus on AI conversation improvements this time around.    - The keyboard now automatically appears after the AI finishes speaking in conversation lessons, so you c | +19% | +22% | R+/D+ |
| 2026-04-01 | version/i | We've released a new Bunpo update!  April is here! To help you enjoy learning Japanese with a fresh start to the new season, we've made several improvements. Thank you for always studying with Bunpo!  - Added animation to the monthly challenge progress bar - You can now shake your device to quickly open lesson search - | +37% | +47% | R+/D+ |
| 2026-04-02 | version/a | We just released a new Bunpo update!<br><br>April is here and spring is in full swing 🌸 To match the fresh start of the season, we&#39;ve made a few updates to the app. Thank you for always learning with Bunpo!<br><br>• You can now manage Leagues notification settings from a dedicated screen<br>• Speaking and Dictation | +37% | +47% | R+/D+ |
| 2026-04-09 | version/i | We've released a new update for Bunpo!  April is here, and cherry blossoms are in full bloom across Japan. To bring a touch of spring to your learning experience, we've made several improvements in this update.  Thank you for studying with Bunpo!  • The app icon now switches to a cherry blossom design during spring • A | +37% | +47% | R+/D+ |
| 2026-04-09 | version/a | We&#39;ve released a new update for Bunpo<br><br>April is here, marking the start of a new year. Many of you might be busy with new environments, but that&#39;s exactly when daily learning can be a refreshing break. We&#39;ve updated the app to make it even more comfortable to use!<br><br>• Added motivational content d | +37% | +47% | R+/D+ |
| 2026-04-15 | version/i | We've released a new Bunpo update!  Cherry blossoms are dancing in the wind, and fresh green leaves are starting to peek through. We're bringing you a refreshing update to match the season.  Thank you for learning with Bunpo!  • New voice call feature is here! Practice your speaking skills with real-time AI voice conve | +37% | +47% | R+/D+ |
| 2026-04-18 | version/i | We've released a new update for Bunpo  The cherry blossoms have fallen, and the fresh green season is upon us. With the start of a new school term, some of you might be feeling a bit rushed. Thank you for continuing to learn with Bunpo during those little pockets of time in your busy days! In this update, you can now o | +37% | +47% | R+/D+ |
| 2026-04-20 | version/a | Bunpo&#39;s latest update is here! Spring&#39;s in full swing, and we&#39;re bringing you fresh features and tweaks. Thanks for learning with Bunpo!  <br>• Added &quot;Voice Call&quot; to chat with AI characters.  <br>• New animations kick off your SRS quizzes.  <br>• Quiz sound effects make learning more fun.  <br>• R | +37% | +47% | R+/D+ |
| 2026-04-23 | version/i | A new Bunpo update is here! This time we're focused on making the app feel smoother and more reliable, with stability and performance improvements across the board. Thanks as always for learning with Bunpo! - Improved Korean lesson audio - Improved overall app stability - Other bug fixes and performance improvements | +37% | +47% | R+/D+ |
| 2026-04-23 | version/a | We&#39;ve released a new update for Bunpo!  <br>To match the start of a new season, we&#39;ve made some tweaks to make the app feel a bit lighter.  <br>Thanks for always learning with Bunpo!  <br>• Unified screen transition animations for smoother page movements  <br>• Added notifications for offline lesson result save | +37% | +47% | R+/D+ |
| 2026-04-30 | version/a | We&#39;ve released a new update for Bunpo!  <br>Golden Week is coming up! Keep learning with Bunpo and make the most of the holidays. We&#39;ve made a few improvements to enhance usability this time around.  <br>Thank you for always learning with Bunpo!  <br>- Checkpoint quizzes now reflect ruby and translation display | +37% | +47% | R+/D+ |
| 2026-05-07 | version/i | We've released a new Bunpo update!  Golden Week is here! To help you keep your study habits going during the holidays, we've made improvements to make your learning experience even smoother. Thank you for always studying with Bunpo!  - Added Live Activity support so you can track your progress on Dynamic Island and Loc | +38% | +33% | R+/D+ |
| 2026-05-11 | version/a | Bunpo&#39;s latest update is here!  <br>Enjoy the fresh greenery while we enhance your learning experience.  <br>Thank you for using Bunpo!  <br>• Updated the design of the Search screen  <br>• Fixed issue with streak calendar cutting off weeks when changing months  <br>• Resolved streak disappearing after extending st | +38% | +33% | R+/D+ |
| 2026-05-22 | version/i | We've released a new update for Bunpo!  As we move into the second half of May, summer is just around the corner. This update focuses on improvements around chat and profiles. Thank you for always learning with Bunpo!  - Redesigned the Tutor chat and added support for long-press message copying - Added a Stats section  | +38% | +33% | R+/D+ |
| 2026-06-04 | version/i | We've released a new Bunpo update! There's no such thing as the "perfect time" to learn something new. Now is the time! Thank you for always learning with Bunpo! - Redesigned course completion screen - Improved widget and Live Activity display - Other bug fixes and performance improvements | +8% | +3% | R−/D− |
| 2026-06-08 | version/a | We&#39;ve released a new Bunpo update 🎉<br>This time, we&#39;re introducing home screen widgets! Check your learning progress without even opening the app.<br><br>• Added home screen widgets — check your streak and progress from your home screen<br>• Added learning stats (streak, XP, league) to your profile<br>• Improv | +8% | +3% | R−/D− |
| 2026-06-13 | version/i | We've released a new update for Bunpo There's no "perfect timing" to learn something new. So today is that day. Once again, we've included improvements and fixes to make the app more comfortable to use. Thank you for always learning with Bunpo! - Quiz and explanation font sizes can now be enlarged from settings - Quiz  | +8% | +3% | R−/D− |
| 2026-06-17 | name | Bunpo: Learn Japanese → Bunpo: Language Learning | +8% | +3% | R−/D− |
| 2026-06-18 | version/a | We&#39;ve released a new update for Bunpo! Thanks for learning with us! This time, we&#39;ve made a few improvements.<br><br>• Improved app launch speed  <br>• Enhanced stability and performance of the Speaking feature  <br>• Updated animations during AI evaluations in quizzes  <br>• Fixed message display when switchin | +8% | +3% | R−/D− |
| 2026-06-19 | version/i | We've released a new update for Bunpo! With several improvements and fixes, you can enjoy a more comfortable learning experience.  • Calls with Kiki are now in full-screen mode, with added animations and emotional expressions that match her voice • Fixed a bug where quizzes would automatically proceed to the next quest | +8% | +3% | R−/D− |
| 2026-06-19 | name | Bunpo: Learn Japanese → Bunpo: Language Learning | +8% | +3% | R−/D− |
| 2026-06-22 | version/a | We&#39;ve updated Bunpo! Focused on enhancing stability.<br><br>• Improved voice recognition stability<br>• Other bug fixes and performance improvements | +8% | +3% | R−/D− |
| 2026-06-24 | version/a | We&#39;ve released a new update for Bunpo. We&#39;ve made some improvements and fixes to make the app more comfortable to use. Thank you for always learning with Bunpo! • You can now check achievement badges and learning statistics • Improved pronunciation evaluation in speaking quizzes • Improved the AI Tutor experien | +8% | +3% | R−/D− |
| 2026-07-01 | version/i | We've released a new update for Bunpo! We've made some improvements and fixes to make the app even better. Thank you for always learning with Bunpo!  • Added a new Stats screen where you can check your learning statistics and achievements • Added voice input mode to AI Tutor and Dialogue • Improved pronunciation assess | -7% | -10% |  |
| 2026-07-01 | version/a | We&#39;ve released a new update for Bunpo<br>We&#39;ve made some improvements and fixes. Thanks for always learning with Bunpo!<br><br>• You can now have smoother conversations with the AI teacher<br>• We&#39;ve added smooth animations when loading quiz explanations<br>• Improved the design of the AI teacher&#39;s chat | -7% | -10% |  |
| 2026-07-11 | version/i | Here’s a new update for Bunpo We’ve added some new features and improvements to make the app more comfortable to use. Thank you for always learning with Bunpo! • You can now toggle the display of content including non-binary expressions from settings • Dialogue lessons have been added to the Arabic course • Improved sc | -7% | -10% |  |
| 2026-07-21 | version/a | A new Bunpo update is here<br>We&#39;ve added new features and improvements to make learning more fun and natural.<br>Thank you for always learning with Bunpo!<br>• Added a new &quot;Live Role Play&quot; mode where you can talk with AI using real-time voice<br>• Added a setting to switch content expression to non-binar | -7% | -10% |  |
| — | iap | 2 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

### Teuida: Learn Languages

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 226,263 | 88,895 | 93,992 | 84,074 | 84,995 | 82,802 | 132,698 | 133,406 | 116,583 | 110,066 | 142,257 | 156,827 | 279,696 | 108,295 | 108,040 | 106,126 | 101,410 | 102,529 | 121,305 | 122,274 | 112,788 |
| ShareRV | 26.0 | 12.6 | 11.5 | 11.2 | 11.9 | 11.5 | 16.6 | 15.8 | 14.4 | 14.0 | 16.6 | 17.5 | 25.4 | 13.5 | 13.8 | 15.6 | 15.7 | 14.5 | 18.1 | 19.8 | 19.9 |
| DL | 211,888 | 101,415 | 71,984 | 78,143 | 89,460 | 89,606 | 213,841 | 163,220 | 114,839 | 104,974 | 86,936 | 84,055 | 166,016 | 72,773 | 84,392 | 168,275 | 153,359 | 149,225 | 122,586 | 111,082 | 55,416 |
| ShareDL | 17.0 | 9.8 | 6.6 | 7.9 | 8.2 | 8.3 | 17.2 | 15.2 | 11.4 | 10.9 | 9.8 | 10.1 | 13.8 | 7.9 | 9.0 | 15.1 | 13.8 | 11.3 | 10.8 | 10.9 | 6.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 RV -31%, 2025-04 DL -28%, 2025-06 DL +69%, 2025-07 RV +40%, 2025-07 DL +99%, 2025-10 DL -29%, 2025-12 RV +43%, 2026-02 RV -31%, 2026-04 DL +41%, 2026-08 DL -26%

Update: 24 lần đổi version (đã gộp trùng), 7 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 5 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-31 | version/a | Before we saying goodbye to 2024, Teuida Recap is here to celebrate your wonderful achievements with Teuida app!<br>Look back on how much effort you’ve put into your language studies this year and also set your new personal goals for 2025.<br>Don’t forget to share  your personal achievement card on Social Media and wit | — | — |  |
| 2025-02-07 | iap | ~ 1 month $17.99→$14.99 | — | — |  |
| 2025-03-20 | version/i | Minor bugs have been fixed  [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to quickly go over vocab/expression we learned". our team agreed and got to work! 3 weeks later, we're launching the first version of our review tab! hope you like it -team Teuida | -40% | -40% | R−/D− |
| 2025-03-21 | version/i | Fix the crash when your system language is not English and Japanese   [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to quickly go over vocab/expression we learned". our team agreed and got to work! 3 weeks later, we're launching the first version of our review tab! hope you like it -team | -40% | -40% | R−/D− |
| 2025-03-23 | iap | ~ 1 month $14.99→$17.99 | -40% | -40% | R−/D− |
| 2025-03-24 | version/i | The stability has been improved. | -40% | -40% | R−/D− |
| 2025-03-28 | version/a | 3 weeks ago, we read a comment that said &quot;the app needs a review tab to quickly go over vocab/expression we learned&quot;. our team agreed and got to work! 3 weeks later, we&#39;re launching the first version of our review tab! hope you like it 🙂<br>-team Teuida | -40% | -40% | R−/D− |
| 2025-04-18 | version/a | &quot;What! Another update?&quot; You ask?<br>To which we say: YES!<br>A lot of you asked for a quick way to review everything.<br>So we&#39;re added a Quick Review feature!<br>As always, let us know what you think!<br>-Team Teuida | -3% | +1% | R+/D+ |
| 2025-04-23 | version/i | [1.21.1] The stability has improved  [1.21.0] "What! Another update?" You ask? To which we say: YES! A lot of you asked for a quick way to review everything. So we've added a Quick Review feature! As always, let us know what you think! -Team Teuida | -3% | +1% | R+/D+ |
| 2025-05-02 | version/i | This update is for improving stability. | +24% | +76% | R+/D+ |
| 2025-05-29 | version/a | Quick Review, Part 2 is here!<br> After vocab, we&#39;ve added a new Expression Quick Review 🎉<br> Now you can quickly review both vocab and expressions you’ve learned.<br>See how much you’ve improved by reviewing everything at a glance!<br>As always, let us know what you think :)<br> - Team Teuida | +24% | +76% | R+/D+ |
| 2025-07-11 | version/i | Now, you can add a widget! | +29% | +61% | R+/D+ |
| 2025-07-16 | version/i | This update is for improving stability and optimization. | +29% | +61% | R+/D+ |
| 2025-07-29 | version/a | We’ve got some fun updates:<br>Streak plant widget<br>New voice recognition system<br>More lessons!<br>Update the app to check it out :)<br> - Team Teuida | +29% | +61% | R+/D+ |
| 2025-10-02 | version/i | Happy Chuseok! We have a surprise update for the Korean learners! We’ve made a summary note of the units in one place so you won’t have to go back and rewatch each lessons! (Updates for other languages are coming soon) Enjoy! - Sam and Team Teuida | +13% | -25% | R+/D+ |
| 2025-10-29 | version/i | Fix the bug that the vocab cards becomes disable when you taps hint on quick review. | +13% | -25% | R+/D+ |
| 2025-12-27 | version/i | We have fixed minor bugs. | +27% | +4% | R−/D− |
| 2026-02-26 | version/i | We added French Course, enjoy!  Thank you for using Teuida. | -32% | +1% | R−/D+ |
| 2026-03-11 | version/i | We’ve released a French course—enjoy!  Thank you for using Teuida. | -20% | +33% | R−/D+ |
| 2026-04-16 | iap | ~ 12 months $59.99→$89.99 | +11% | +49% | R+/D+ |
| 2026-06-06 | iap | ~ 12 months $89.99→$59.99 | +21% | -25% | R+/D− |
| 2026-07-09 | iap | + Heather — Plant Character $1.99 | +32% | -29% |  |
| — | iap | 20 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Teuida: Learn Languages, TB các nước): H1-25: D1 25.2% / D7 7.3% / D30 2.0% · H2-25: D1 26.2% / D7 8.4% / D30 2.2% · 2026: D1 27.0% / D7 9.1% / D30 2.4%

### Readle: Learn Languages Daily

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 118,698 | 111,167 | 129,196 | 119,258 | 117,600 | 111,136 | 115,828 | 123,473 | 118,438 | 121,009 | 116,193 | 118,192 | 142,235 | 139,166 | 131,526 | 91,453 | 84,178 | 79,471 | 71,374 | 75,374 | 73,206 |
| ShareRV | 13.7 | 15.7 | 15.8 | 15.9 | 16.5 | 15.4 | 14.5 | 14.6 | 14.7 | 15.4 | 13.5 | 13.2 | 12.9 | 17.3 | 16.8 | 13.4 | 13.0 | 11.2 | 10.7 | 12.2 | 12.9 |
| DL | 68,549 | 66,705 | 58,488 | 49,637 | 55,176 | 50,761 | 51,374 | 46,524 | 44,755 | 44,427 | 42,228 | 45,329 | 54,343 | 55,770 | 57,223 | 43,313 | 36,935 | 31,101 | 35,393 | 36,798 | 37,890 |
| ShareDL | 5.5 | 6.4 | 5.3 | 5.0 | 5.1 | 4.7 | 4.1 | 4.3 | 4.5 | 4.6 | 4.8 | 5.5 | 4.5 | 6.0 | 6.1 | 3.9 | 3.3 | 2.4 | 3.1 | 3.6 | 4.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-02 RV +29%, 2026-04 DL -35%, 2026-05 DL -47%, 2026-06 DL -38%, 2026-08 DL +41%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### renshuu - Japanese learning

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 31,673 | 23,711 | 44,773 | 39,254 | 38,166 | 31,648 | 44,922 | 46,480 | 32,055 | 30,917 | 45,972 | 62,572 | 50,511 | 37,296 | 48,266 | 44,461 | 33,882 | 27,360 | 41,650 | 42,863 | 25,402 |
| ShareRV | 3.6 | 3.4 | 5.5 | 5.2 | 5.3 | 4.4 | 5.6 | 5.5 | 4.0 | 3.9 | 5.4 | 7.0 | 4.6 | 4.6 | 6.2 | 6.5 | 5.3 | 3.9 | 6.2 | 7.0 | 4.5 |
| DL | 42,386 | 31,844 | 31,274 | 34,666 | 38,028 | 30,802 | 34,988 | 31,034 | 28,447 | 35,370 | 34,157 | 40,315 | 58,447 | 36,793 | 31,934 | 34,834 | 40,568 | 48,127 | 46,224 | 43,628 | 37,378 |
| ShareDL | 3.4 | 3.1 | 2.9 | 3.5 | 3.5 | 2.8 | 2.8 | 2.9 | 2.8 | 3.7 | 3.9 | 4.9 | 4.9 | 4.0 | 3.4 | 3.1 | 3.6 | 3.6 | 4.1 | 4.3 | 4.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 RV +27%, 2025-10 DL +33%, 2025-11 RV +38%, 2025-11 DL +39%, 2025-12 RV +31%, 2025-12 DL +40%, 2026-03 DL -28%, 2026-07 RV +26%

Update: 18 lần đổi version (đã gộp trùng), 2 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 6 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-01 | iap | ~ Lifetime renshuu pro $109.99→$129.99; ~ 1 year access to renshuu pro $49.99→$59.99 | — | — |  |
| 2025-01-05 | version/i | Small updates for the new year, a more stable fix for a previous issue with iOS 18.2/18.3, more N3 lessons under Resources > Japanese Lessons, and new features coming out by month's end! | — | — |  |
| 2025-01-05 | version/a | Small changes as we welcome the New year, with additional grammar lessons for N3 and two big features coming before the end of the month! | — | — |  |
| 2025-02-03 | version/i | Better handling of some file downloads, visual refresh for February, and a huge feature drop in the first week of February (no additional downloads required for that one.) | — | — |  |
| 2025-02-03 | version/a | Visual update for February<br>Grouped notifications should be improved<br>A huge feature drop coming in the first week of February! | — | — |  |
| 2025-03-05 | version/a | Minor changes to domain handling to allow for faster connections to renshuu in the future! | +51% | +8% | R+/D− |
| 2025-03-06 | version/i | Minor internal changes to better handle the upcoming regional renshuu servers for Japan and Europe! | +51% | +8% | R+/D− |
| 2025-04-23 | version/a | Tons of server-side fixes, but this app update is to help with regional server support that is coming later in 2025! | +10% | +7% | R+/D− |
| 2025-04-29 | version/i | Better handling of the "grey screen" issue when returning to renshuu after using other apps, and new code to handle regional servers that are coming later this year! | +10% | +7% | R+/D− |
| 2025-08-25 | version/a | Visual fixes for Android versions older than 10.0 | -21% | +15% | R+/D+ |
| 2025-09-03 | version/a | Visual fix for users with navigation bars and night/dark mode turned on. | -17% | +32% | R+/D+ |
| 2025-12-04 | iap | + 12 month gift code to renshuu pro $49.99; + Lifetime renshuu pro - gift code $129.99 | -0% | +17% | R+/D− |
| 2026-01-21 | iap | ~ Lifetime renshuu pro - gift code $129.99→$109.99 | -12% | -15% | R+/D− |
| 2026-01-22 | iap | + Kao Club - Level 15 (Monthly) $15.00 /P1M; + Kao Club - Level 10 (Monthly) $10.00 /P1M; + Kao Club - Level 30 (Monthly) $30.00 /P1M; − 12 month gift code to renshuu pro $49.99; − Lifetime renshuu pro - gift code $109.99 | -12% | -15% | R+/D− |
| 2026-01-26 | version/i | Internal changes to support more features being added to the menu! | -12% | -15% | R+/D− |
| 2026-01-28 | version/i | New features: (in the menu) Community > Study Groups support renshuu > Kao Club  Also, various internals updated, including newer version of software keyboard. | -12% | -15% | R+/D− |
| 2026-02-03 | version/a | Minor fix to bug that prevented files from being downloaded.<br>Additional fix to handle app not opening when being launched for the first time and there is no internet. | +10% | -33% | R−/D− |
| 2026-02-05 | version/a | Additional fixes for when internet connection is not present. | +10% | -33% | R−/D− |
| 2026-02-17 | version/i | Fixes the page going to the previous page when opening the menu. Unfortunately, the tap-through issue (when tapping an item in the menu) is still present, and I am waiting for a fix from a library that renshuu uses. This only affects iOS 26.x users. | +10% | -33% | R−/D− |
| 2026-03-04 | version/a | Small improvements to experimental setting that follows OS preferences for dark/light themes. | +28% | -23% | R−/D− |
| 2026-03-08 | iap | + 12 month gift code to renshuu pro $49.99; − Kao Club - Level 30 (Monthly) $30.00 | +28% | -23% | R−/D− |
| 2026-06-22 | iap | + Kao Club - Level 5 (Monthly) $5.00 /P1M; − Kao Club - Level 10 (Monthly) $10.00 | +12% | +23% | R−/D+ |
| — | iap | 14 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (renshuu - Japanese learning, TB các nước): H1-25: D1 27.8% / D7 7.2% / D30 2.3% · H2-25: D1 27.5% / D7 7.4% / D30 2.3% · 2026: D1 26.8% / D7 8.1% / D30 2.7%

### Todaii: Learn Japanese N5-N1

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 34,418 | 40,036 | 40,495 | 41,922 | 45,640 | 45,684 | 43,504 | 42,079 | 45,646 | 44,456 | 47,018 | 51,157 | 49,047 | 42,739 | 36,733 | 26,991 | 28,344 | 31,338 | 27,079 | 25,778 | 21,471 |
| ShareRV | 4.0 | 5.7 | 5.0 | 5.6 | 6.4 | 6.3 | 5.4 | 5.0 | 5.6 | 5.6 | 5.5 | 5.7 | 4.5 | 5.3 | 4.7 | 4.0 | 4.4 | 4.4 | 4.0 | 4.2 | 3.8 |
| DL | 41,249 | 36,319 | 38,510 | 36,890 | 44,082 | 60,641 | 40,692 | 36,107 | 47,879 | 40,139 | 37,928 | 33,985 | 35,171 | 36,446 | 37,219 | 39,420 | 40,394 | 56,986 | 36,906 | 33,231 | 30,979 |
| ShareDL | 3.3 | 3.5 | 3.5 | 3.7 | 4.1 | 5.6 | 3.3 | 3.4 | 4.8 | 4.2 | 4.3 | 4.1 | 2.9 | 4.0 | 4.0 | 3.5 | 3.6 | 4.3 | 3.2 | 3.3 | 3.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-05 DL +35%, 2025-07 DL -26%

Update: 50 lần đổi version (đã gộp trùng), 13 bản chỉ fix/không ghi chú; 7 đổi tên/subtitle; 28 thay đổi top IAP; 1 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-13 | version/a | Latest updates from Todaii Japanese:<br>1. Bug fixes, performance optimization, and improved user experience.<br>If you need further assistance, please contact us at [email-an]. Happy learning! | — | — |  |
| 2025-01-14 | version/i | Latest update of Todaii Japanese: - Review search history using flashcards - Add voice lookup - Fix offline lookup error  If you need any further assistance, please contact us via gmail [email-an]. Wish you good study. | — | — |  |
| 2025-01-23 | iap | ~ Premium version $27.99→$46.00 | — | — |  |
| 2025-01-27 | iap | ~ Premium version $46.00→$39.49 | — | — |  |
| 2025-01-31 | iap | ~ Premium version $39.49→$27.99 | — | — |  |
| 2025-02-03 | iap | ~ Premium version $27.99→$46.00 | — | — |  |
| 2025-02-05 | version/i | Todaii Japanese launches new feature: Analysis, scoring reading practice.  During the use, if you need support or have any suggestions for the app, please contact us via gmail: [email-an]. Wish you good study. | — | — |  |
| 2025-02-05 | iap | ~ Premium version $46.00→$39.49 | — | — |  |
| 2025-02-08 | iap | ~ Premium version $39.49→$27.99 | — | — |  |
| 2025-02-13 | version/a | Introducing a new feature: Reading Practice Scoring Analysis. Improve your reading skills with real-time feedback and detailed scoring insights. | — | — |  |
| 2025-02-14 | version/a | Bug fixes and user experience improvements.  <br>If you need support or have any feedback while using the app, feel free to contact us via email at [email-an]. | — | — |  |
| 2025-03-05 | version/i | Added a new feature: Reading Recommendations.  If you need support or have any feedback while using the app, feel free to message us via Gmail at [email-an]. | +25% | +14% | R+/D+ |
| 2025-03-05 | name | Todaii: Learn Japanese N5-N1 → Todaii: Learn Japanese - Kanji | +25% | +14% | R+/D+ |
| 2025-03-05 | subtitle | Learn by Reading & Listening → Read & Listen - Japanese Kanji | +25% | +14% | R+/D+ |
| 2025-03-06 | version/a | Todaii Japanese introduces a new feature: News Suggestions.  <br>If you need support or have any feedback while using the app, feel free to contact us via email at [email-an]. | +25% | +14% | R+/D+ |
| 2025-03-27 | version/i | - Add bilingual translation. - Correct some mistakes in the reading passage. | +25% | +14% | R+/D+ |
| 2025-03-27 | name | Todaii: Learn Japanese - Kanji → Todaii: Japanese learning | +25% | +14% | R+/D+ |
| 2025-03-27 | subtitle | Read & Listen - Japanese Kanji → Learn Japanese fun & effective | +25% | +14% | R+/D+ |
| 2025-03-31 | iap | ~ Premium version $27.99→$39.49 | +25% | +14% | R+/D+ |
| 2025-04-02 | iap | ~ Premium version $39.49→$12.99 | +20% | +38% | R+/D− |
| 2025-04-07 | iap | ~ Premium version $12.99→$27.99 | +20% | +38% | R+/D− |
| 2025-04-10 | version/i | Added JLPT reading feature: includes audio, vocabulary, and grammar. | +20% | +38% | R+/D− |
| 2025-04-10 | name | Todaii: Japanese learning → Todaii: Learn Japanese N5-N1 | +20% | +38% | R+/D− |
| 2025-04-10 | subtitle | Learn Japanese fun & effective → Understand Japanese in context | +20% | +38% | R+/D− |
| 2025-04-13 | version/i | - Added new languages. - Added bilingual translation. | +20% | +38% | R+/D− |
| 2025-04-28 | version/a | We&#39;ve squashed some bugs to make the app smoother than ever! 🐞✨ | +20% | +38% | R+/D− |
| 2025-05-09 | iap | ~ Basic version: 3 months $17.49→$19.49 | +12% | +23% | R−/D− |
| 2025-05-13 | version/i | - Add comments to the article. - Fix some bugs. | +12% | +23% | R−/D− |
| 2025-05-25 | version/a | Added bilingual news translations<br>Updated news filter<br>Bug fixes and performance improvements | +12% | +23% | R−/D− |
| 2025-06-20 | version/i | New Features: - Sentence Analysis - Chat with Tomo | -13% | -15% | R−/D+ |
| 2025-06-22 | version/i | New feature: Chat with Tomo and analyze sentences | -13% | -15% | R−/D+ |
| 2025-06-23 | event | Interactive Japanese Chat | -13% | -15% | R−/D+ |
| 2025-06-25 | iap | ~ Premium version $27.99→$46.00 | -13% | -15% | R−/D+ |
| 2025-07-07 | version/i | Upgrade chat feature with Tomo. | -17% | -16% | R−/D− |
| 2025-07-12 | version/a | Added reading comprehension result screen  <br>Updated Furigana display settings by level  <br>Bug fixes and performance improvements | -17% | -16% | R−/D− |
| 2025-08-06 | iap | + AI Pro Version (Annual) $76.90 /P1Y | -4% | +1% | R−/D− |
| 2025-08-08 | iap | ~ AI Pro Version (Annual) $76.90→$62.00 | -4% | +1% | R−/D− |
| 2025-08-11 | iap | ~ Premium version $46.00→$27.99 | -4% | +1% | R−/D− |
| 2025-08-15 | iap | ~ Premium version $27.99→$53.00; ~ Premium version: forever $65.99→$75.99; ~ Basic version: 3 months $19.49→$21.00; ~ Standard version: 1 year $24.99→$5.49 | -4% | +1% | R−/D− |
| 2025-08-20 | iap | ~ Premium version $53.00→$17.99; ~ Standard version: 1 year $5.49→$27.49 | -4% | +1% | R−/D− |
| 2025-08-23 | iap | ~ Premium version $17.99→$27.99 | -4% | +1% | R−/D− |
| 2025-08-25 | iap | ~ Premium version: forever $75.99→$71.99 | -4% | +1% | R−/D− |
| 2025-08-27 | iap | ~ Premium version $27.99→$50.90 | -4% | +1% | R−/D− |
| 2025-09-09 | subtitle | Understand Japanese in context → Read Japanese news daily N5-N1 | +7% | +28% | R+/D+ |
| 2025-09-12 | iap | ~ Standard version: 1 year $27.49→$54.99; + Free Trial 3 days $7.99 /P7D | +7% | +28% | R+/D+ |
| 2025-09-17 | iap | ~ Premium version $50.90→$48.99; ~ Premium version: forever $71.99→$69.99 | +7% | +28% | R+/D+ |
| 2025-09-19 | iap | ~ AI Pro Version (Annual) $62.00→$45.00; + Free Trial 3 days $15.99 /P1M | +7% | +28% | R+/D+ |
| 2025-09-25 | version/a | Added latest lesson<br>Bug fixes and performance improvements | +7% | +28% | R+/D+ |
| 2025-10-13 | version/i | Add feature: Allow removing vocabulary from the notebook | +5% | +3% | R−/D− |
| 2025-10-15 | iap | − Basic version: 3 months $21.00 | +5% | +3% | R−/D− |
| 2025-10-16 | iap | + Basic version: 3 months $42.49 /P3M | +5% | +3% | R−/D− |
| 2025-10-29 | version/i | - Added JLPT vocabulary packages - Optimized user experience | +5% | +3% | R−/D− |
| 2025-11-07 | version/i | Error handling, optimizing the experience | -10% | -22% | R−/D− |
| 2025-11-25 | version/i | New feature: Allow setting a timer to turn off audio. Fix interface issues on the iPad screen. | -10% | -22% | R−/D− |
| 2025-12-03 | version/i | - Added vocabulary learning game. - Improved user experience. | -12% | -19% | R−/D− |
| 2025-12-09 | iap | ~ Free Trial 3 days $15.99→$12.99; − Free Trial 3 days $7.99 | -12% | -19% | R−/D− |
| 2025-12-12 | iap | + Free Trial 1 month $12.99 /P1M; − Free Trial 3 days $12.99 | -12% | -19% | R−/D− |
| 2025-12-15 | iap | ~ Basic version: 3 months $42.49→$21.00 | -12% | -19% | R−/D− |
| 2025-12-23 | version/i | Todaii says Merry Christmas 2025 | -12% | -19% | R−/D− |
| 2026-01-05 | version/a | Added a vocabulary mini game<br>Added a timer for audio and podcasts<br>Bug fixes and performance improvements | -10% | -6% | R−/D− |
| 2026-01-29 | version/i | - Add vocabulary learning games. - Improve translation quality. | -10% | -6% | R−/D− |
| 2026-02-26 | version/a | Added autoplay for lesson audio<br>Bug fixes and performance improvements | -15% | +7% | R−/D+ |
| 2026-03-18 | version/i | Launching our new Premium plan: Tomo Plus | -15% | +4% | R−/D+ |
| 2026-03-19 | version/a | Launch of the Plus package<br>Bug fixes and performance improvements | -15% | +4% | R−/D+ |
| 2026-03-31 | version/a | Chat with Tomo v2<br>Bug fixes and performance improvements | -15% | +4% | R−/D+ |
| 2026-04-11 | version/a | Added Todaii Gift Pack<br>Bug fixes and performance improvements | -12% | +0% | R−/D− |
| 2026-05-21 | version/i | - A brand-new Tomo chat experience: natural, opinionated, and expressive. - Suggestions, expression support, and error correction while practicing communication. | -2% | +1% | R−/D− |
| 2026-05-30 | version/a | Added Premium upgrade via code redemption<br>Bug fixes and performance improvements | -2% | +1% | R−/D− |
| 2026-07-04 | version/a | Added a list of readings containing looked-up vocabulary<br>Bug fixes and performance improvements | -10% | -11% |  |
| 2026-07-11 | version/a | New feature: Learning Result Report<br>Updated offline dictionary data<br>Bug fixes and performance improvements | -10% | -11% |  |
| 2026-07-16 | version/i | Upgrade to Premium to receive Todaii’s new gift set | -10% | -11% |  |
| 2026-07-22 | version/i | New Feature: Learning Report | -10% | -11% |  |
| 2026-07-31 | iap | ~ Basic version: 3 months $21.00→$45.49; ~ Standard version: 1 year $54.99→$27.49 | -10% | -11% |  |
| — | iap | 99 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Todaii: Learn Japanese N5-N1, TB các nước): H1-25: D1 21.9% / D7 6.7% / D30 2.1% · H2-25: D1 22.3% / D7 6.9% / D30 2.1% · 2026: D1 21.9% / D7 6.4% / D30 1.9%

### Satori Reader

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 36,277 | 21,479 | 28,673 | 33,608 | 31,330 | 25,831 | 27,658 | 36,232 | 27,558 | 26,028 | 33,529 | 35,867 | 45,908 | 26,246 | 30,136 | 23,639 | 23,951 | 39,139 | 19,587 | 19,253 | 10,049 |
| ShareRV | 4.2 | 3.0 | 3.5 | 4.5 | 4.4 | 3.6 | 3.5 | 4.3 | 3.4 | 3.3 | 3.9 | 4.0 | 4.2 | 3.3 | 3.9 | 3.5 | 3.7 | 5.5 | 2.9 | 3.1 | 1.8 |
| DL | 175 | 984 | 92 | 18 | 125 | 111 | 150 | 1,443 | 68 | 154 | 70 | 117 | 102 | 70 | 57 | 43 | 46 | 474 | 106 | 5 | 75 |
| ShareDL | 0.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL -83%, 2025-05 DL -69%, 2025-06 DL +54%, 2025-07 DL +832%, 2025-08 DL +526%, 2025-09 DL -78%, 2025-10 DL -77%, 2025-11 DL -79%, 2026-01 DL -37%, 2026-02 DL -33%, 2026-03 DL -51%, 2026-04 DL -46%, 2026-05 RV +31%, 2026-05 DL +243%, 2026-06 DL +382%, 2026-07 RV -29%, 2026-07 DL -67%, 2026-08 RV -40%, 2026-08 DL -71%

Update: 1 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-11-06 | version/a | 1.6.0<br>Updated for Vanilla Ice Cream (SDK 35).<br>Misc UI improvements.<br><br>1.5.4<br>Updated for Tiramisu.<br><br>1.5.3 <br>Added support for new comment system.<br><br>1.5.0 - 1.5.1<br>Continuous audio playback through an entire series, even with the device locked. | +22% | -1% | R−/D− |

### MOJi辞書: 日语专业学习词典

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 41,783 | 53,088 | 92,284 | 72,598 | 49,570 | 50,656 | 56,996 | 54,420 | 64,250 | 56,607 | 34,084 | 26,437 | 28,496 | 24,033 | 28,937 | 27,033 | 23,329 | 21,562 | 24,123 | 14,681 | 22,305 |
| ShareRV | 4.8 | 7.5 | 11.3 | 9.7 | 6.9 | 7.0 | 7.1 | 6.4 | 7.9 | 7.2 | 4.0 | 3.0 | 2.6 | 3.0 | 3.7 | 4.0 | 3.6 | 3.0 | 3.6 | 2.4 | 3.9 |
| DL | 25,458 | 30,491 | 38,152 | 31,066 | 27,871 | 27,890 | 30,097 | 28,634 | 31,550 | 30,250 | 26,413 | 22,983 | 20,175 | 15,123 | 24,258 | 19,202 | 16,855 | 17,529 | 17,707 | 9,950 | 16,045 |
| ShareDL | 2.0 | 2.9 | 3.5 | 3.1 | 2.6 | 2.6 | 2.4 | 2.7 | 3.1 | 3.2 | 3.0 | 2.8 | 1.7 | 1.6 | 2.6 | 1.7 | 1.5 | 1.3 | 1.6 | 1.0 | 2.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-05 RV -26%, 2025-11 RV -52%, 2025-12 RV -56%, 2025-12 DL -28%, 2026-01 RV -41%, 2026-01 DL -44%, 2026-03 RV +35%, 2026-05 DL -28%, 2026-06 DL -26%

Update: 100 lần đổi version (đã gộp trùng), 33 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 9 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-03 | version/i | MOJi Circle Festival Edition is here—embrace the festive vibes and celebrate the New Year with us!  Recent Updates: New Photo Recognition Feature: Take a photo to look up words instantly. Selecting recognized text is now more convenient with a simple click. | — | — |  |
| 2025-01-09 | version/a | 1. 菜单焕新颜，一触即发：App内长按选择文本支持调用快捷功能<br>2. 修复已知Bug<br><br>MOJi圈节日版上线，浓浓年味，陪你闹新年！ | — | — |  |
| 2025-01-10 | version/i | Fix known issues!  Recent updates: • The festive edition of MOJi Circle is live! Embrace the holiday spirit and celebrate the New Year with us! • New photo recognition feature: Take a photo to look up words directly, and enjoy more convenient text recognition with easy selection. | — | — |  |
| 2025-01-21 | version/a | 1. 修复了一些已知问题 | — | — |  |
| 2025-02-27 | version/i | 1. Now you can view all shadow reading records in the Shadow Reading section. 2. Sharing shadow reading records is more convenient! 3. Fixed known issues | — | — |  |
| 2025-03-14 | version/a | 1. 优化跟读功能，支持分享视频<br>2. 修复了一些已知问题 | +35% | +14% | R+/D+ |
| 2025-03-28 | version/a | 1. 创建背词计划支持查看背词任务量分布啦<br>2. 背词日历显示效果优化 | +35% | +14% | R+/D+ |
| 2025-04-10 | version/a | 1. 搜索界面优化，支持查看MOJi圈有趣帖子~ | -26% | -20% | R−/D− |
| 2025-04-16 | version/i | The check-in feature has been upgraded! It now supports Japanese expression polishing for learning. | -26% | -20% | R−/D− |
| 2025-04-22 | version/i | 1. Shadow reading launches the "Sentence of the Day" check-in, free to follow along! 2. The entry detail page supports switching modules by clicking on tabs. | -26% | -20% | R−/D− |
| 2025-04-28 | version/a | 1.打卡功能升级！<br>2.新增文法板块 | -26% | -20% | R−/D− |
| 2025-05-05 | iap | + 600 MoCoin $2.99; − 4400 MoCoin $21.99 | -32% | -24% | R−/D− |
| 2025-05-11 | version/i | MOJi Circle supports viewing posts by category. | -32% | -24% | R−/D− |
| 2025-05-20 | version/i | Made some improvements to the user experience. | -32% | -24% | R−/D− |
| 2025-05-29 | version/i | 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also share shadow reading audio in the MOJi Circle. | -32% | -24% | R−/D− |
| 2025-05-30 | version/a | 1. 五十音页面新增假名问答讲解<br>2. MOJi圈支持看分类查看帖子<br>3. 影子跟读上线「每日一句」打卡，免费跟读～ | -32% | -24% | R−/D− |
| 2025-06-05 | version/i | Bug fixed.  Recent updates: 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also share shadow reading audio in the MOJi Circle. | -18% | -11% | R−/D+ |
| 2025-06-07 | version/i | Bugs fixed~  Recent updates: 1. Shadow reading now supports viewing past sentences and listening to fellow learners' reading audio. 2. You can also share shadow reading audio in the MOJi Circle. | -18% | -11% | R−/D+ |
| 2025-06-08 | iap | + 一年 (Annual) $7.99 /P1Y; − 8400 MoCoin $41.99 | -18% | -11% | R−/D+ |
| 2025-06-23 | version/a | 1. 修复已知bug | -18% | -11% | R−/D+ |
| 2025-07-02 | version/i | You can now adjust the font size in entry details! (Tap the top-right “More” button to set it) | +3% | +13% | R+/D+ |
| 2025-07-02 | version/a | 1. 词条详情支持调整字体大小 | +3% | +13% | R+/D+ |
| 2025-07-04 | version/a | 1. 影子跟读支持查看往期句子和船友跟读音频啦<br>2. 影子跟读音频还可以分享MOJi圈噢<br>3. MOJi圈新增单词消消乐游戏，快来边玩边背N1~N5单词吧 | +3% | +13% | R+/D+ |
| 2025-07-06 | version/i | MOJi Circle has a new Word Match game! Come have fun while memorizing N1–N5 vocabulary! | +3% | +13% | R+/D+ |
| 2025-07-16 | version/i | The vocabulary feature provides related articles for new words, making it easier to remember them through reading. | +3% | +13% | R+/D+ |
| 2025-07-28 | version/a | 1. 背词功能提供生词相关文章，看文章记忆更深刻～ | +3% | +13% | R+/D+ |
| 2025-08-07 | version/i | Refined the user experience details~ | +7% | +26% | R−/D+ |
| 2025-08-13 | iap | + 1个月 (Monthly) $1.99 /P1M; − 600 MoCoin $2.99 | +7% | +26% | R−/D+ |
| 2025-09-03 | version/i | Optimized the word-memorization test experience for smoother learning~ | -18% | +21% | R−/D+ |
| 2025-09-05 | iap | ~ Annual Membership $5.99→$7.99; ~ Lifetime $29.99→$31.90; ~ Bi-Annual Membership $3.99→$6.99 | -18% | +21% | R−/D+ |
| 2025-09-09 | version/a | 1. 优化了背词测试体验，背词更流畅～ | -18% | +21% | R−/D+ |
| 2025-09-17 | version/i | Fixed the issue where the app would crash in certain cases when opening entries. | -18% | +21% | R−/D+ |
| 2025-09-19 | iap | ~ Lifetime $31.90→$39.99 | -18% | +21% | R−/D+ |
| 2025-09-25 | version/i | AI Search is here! Let AI help you get words in a snap~ We chased away some pesky bugs! | -18% | +21% | R−/D+ |
| 2025-09-25 | version/a | 1. 修复已知问题 | -18% | +21% | R−/D+ |
| 2025-09-30 | version/a | 1. 产品体验优化。 | -18% | +21% | R−/D+ |
| 2025-10-30 | version/a | - MOJi圈发帖支持同时分享至多个圈子。<br>- 背词可以一键重置学习进度啦。<br>- 词汇量测试上线，来测测看吧！ | -52% | -1% | R−/D− |
| 2025-10-31 | version/i | Hey hey! Now you can post to multiple tags at once in MOJi Circles! Forgot what you’ve studied? No worries — just one tap to reset your vocab progress. And guess what? The Vocabulary Test is finally here! Ready to find out how big your word bank really is? | -52% | -1% | R−/D− |
| 2025-11-05 | version/i | Look up words faster — just one tap away! Take notes effortlessly — and never lose your knowledge again! | -63% | -29% | R−/D− |
| 2025-11-10 | version/i | Hi, we’ve made some UX improvements~ | -63% | -29% | R−/D− |
| 2025-11-11 | version/a | - 查词更快，一点就知道！<br>- 记笔记更顺手，知识不再溜走！ | -63% | -29% | R−/D− |
| 2025-11-20 | version/a | - 单词跟读模式上线！<br>- 秀出你的地道发音，让大家耳朵一亮吧！<br>- 还可以把心仪的发音设置为默认发音哦！ | -63% | -29% | R−/D− |
| 2025-11-21 | version/i | Word shadowing mode is now live! Show off your authentic pronunciation and impress everyone! You can also set your favorite pronunciation as the default one! | -63% | -29% | R−/D− |
| 2025-12-04 | version/i | The linking-word display has been updated — I’m back! | -50% | -46% | R−/D− |
| 2025-12-16 | version/i | A brand-new translation experience—come and try it! A cleaner layout, more intuitive controls, and more natural expressions. | -50% | -46% | R−/D− |
| 2025-12-16 | version/a | - 更清爽的布局，更直观的操作，更自然的表达。<br>- 全新翻译体验，等你来试！ | -50% | -46% | R−/D− |
| 2025-12-26 | version/a | 1. 修复了一些小问题~ | -50% | -46% | R−/D− |
| 2026-01-21 | version/i | The user experience has been improved again. | -3% | -27% | R+/D− |
| 2026-01-22 | version/a | 1. 做了一些使用体验上的优化~ | -3% | -27% | R+/D− |
| 2026-02-11 | version/a | 1. 修复了几个小问题~ | +38% | -3% | R+/D− |
| 2026-02-12 | iap | + 半年 (6 Month) $4.99 /P6M; − 1400 MoCoin $6.99 | +38% | -3% | R+/D− |
| 2026-02-14 | version/i | Resolved a few minor issues in the vocabulary review feature~ | +38% | -3% | R+/D− |
| 2026-02-26 | iap | + 600 MoCoin $2.99; − 2400 MoCoin $11.99 | +38% | -3% | R+/D− |
| 2026-02-28 | version/a | 1. 词汇水平测试2.0全新上线，快来测一下你的词汇量吧~<br>2. 我们还优化了一些词条相关的体验~ | +38% | -3% | R+/D− |
| 2026-03-03 | version/i | 1. Vocabulary Level Test 2.0 is now live — come check your vocabulary size! 2. We’ve also improved several word entry experiences. | +36% | -2% | R+/D− |
| 2026-03-24 | version/a | 1. 翻译体验升级，逐字逐句实时呈现~ | +36% | -2% | R+/D− |
| 2026-03-27 | version/i | Upgraded translation experience with real-time, word-by-word display — wow! | +36% | -2% | R+/D− |
| 2026-04-02 | version/i | Minor improvements to the favorites feature~ Recent updates: Enhanced translation experience with support for typewriter mode. | -1% | -33% | R+/D− |
| 2026-04-03 | version/i | Oops—there was a small issue with the followers & following list, now fixed! Recent update: Faster translation. | -1% | -33% | R+/D− |
| 2026-04-15 | version/i | Notes and vocabulary mnemonics now support images! | -1% | -33% | R+/D− |
| 2026-04-16 | version/a | 1. 笔记能发图片啦！ | -1% | -33% | R+/D− |
| 2026-04-24 | version/i | Optimize your vocabulary learning. Boost efficiency! Listening practice upgraded—customize your personal audio companion! | -1% | -33% | R+/D− |
| 2026-05-13 | version/a | 1. 「优化了用户体验，让交互不断点」 | -13% | -33% | R−/D− |
| 2026-05-22 | version/i | Added more linking words~ | -13% | -33% | R−/D− |
| 2026-05-23 | version/a | 1.「给常用词增补了韩语关联词和英语关联词，给多语种学习者提供一些便利～」 | -13% | -33% | R−/D− |
| 2026-05-29 | iap | + 1400 MoCoin $6.99; − 半年 (6 Month) $4.99 | -13% | -33% | R−/D− |
| 2026-05-30 | version/a | - 收藏焕新，使用更加流畅！<br>- 日语人格测试上线，拉上朋友一起来测！<br>- 背词优化，效率提升！<br>- 听词更新，定制你的专属随身听！ | -13% | -33% | R−/D− |
| 2026-06-03 | version/i | Significantly improved overall performance! | -21% | -22% | R+/D+ |
| 2026-06-16 | version/i | Yeah, improved login experience! | -21% | -22% | R+/D+ |
| 2026-06-22 | version/a | 1.「丝滑登录，咻～」 | -21% | -22% | R+/D+ |
| 2026-07-02 | version/a | 1.「丝滑登录」。 | -5% | +4% |  |
| 2026-07-17 | version/a | 1. 例句跟读功能大升级！支持将喜爱音频设置为默认音频、删除跟读音频啦~<br>2. 新增教学例句模块，为你个性化推荐例句，再也不怕看不懂例句啦~ | -5% | +4% |  |
| 2026-07-23 | version/a | 1. 翻译功能升级，支持多场景精准翻译，翻译更地道。 | -5% | +4% |  |
| 2026-07-24 | version/i | Snap a photo, instantly turn it into flashcards! | -5% | +4% |  |
| 2026-07-25 | iap | + 4400 MoCoin $21.99; − 1400 MoCoin $6.99 | -5% | +4% |  |
| 2026-07-31 | version/a | 1. 批改润色焕新，词条页深挖单词内涵，配上多场景例句，查一个词顺便吃透它！ | -5% | +4% |  |
| — | iap | 15 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

### MOJiTest: 日语考级考研高考背词等级备考与词汇量测试

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 15,850 | 27,126 | 35,642 | 25,870 | 23,380 | 29,984 | 26,355 | 26,051 | 39,348 | 29,535 | 31,446 | 21,767 | 14,456 | 14,900 | 34,240 | 23,674 | 21,250 | 24,125 | 17,052 | 15,894 | 22,065 |
| ShareRV | 1.8 | 3.8 | 4.4 | 3.5 | 3.3 | 4.2 | 3.3 | 3.1 | 4.9 | 3.7 | 3.7 | 2.4 | 1.3 | 1.9 | 4.4 | 3.5 | 3.3 | 3.4 | 2.5 | 2.6 | 3.9 |
| DL | 10,766 | 16,231 | 22,102 | 15,700 | 13,774 | 19,460 | 21,261 | 16,087 | 20,923 | 16,462 | 17,433 | 16,317 | 10,653 | 9,574 | 18,644 | 12,149 | 10,272 | 11,060 | 13,347 | 2,921 | 1,825 |
| ShareDL | 0.9 | 1.6 | 2.0 | 1.6 | 1.3 | 1.8 | 1.7 | 1.5 | 2.1 | 1.7 | 2.0 | 2.0 | 0.9 | 1.0 | 2.0 | 1.1 | 0.9 | 0.8 | 1.2 | 0.3 | 0.2 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-12 RV -54%, 2025-12 DL -26%, 2026-01 RV -52%, 2026-01 DL -49%, 2026-02 RV +26%, 2026-03 RV +110%, 2026-04 RV +35%, 2026-05 DL -36%, 2026-08 DL -74%

Update: 46 lần đổi version (đã gộp trùng), 13 bản chỉ fix/không ghi chú; 3 đổi tên/subtitle; 8 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-23 | version/i | 对策首页更新！开始你的日语学习之路吧！ | — | — |  |
| 2025-01-26 | version/a | 1. 對策首頁更新！開始你的日語學習之路吧 | — | — |  |
| 2025-01-31 | iap | − 高考 Pro $2.99 | — | — |  |
| 2025-02-20 | version/i | 1. 词条更新，新增真题、原声例句等模块 2. 修复已知bug | — | — |  |
| 2025-02-20 | version/a | 1. 詞條更新，新增真題、原聲例句等模塊<br>2. 修復已知bug | — | — |  |
| 2025-03-14 | iap | + 高考套餐 $9.99 | +19% | +17% | R+/D+ |
| 2025-03-24 | version/a | 1. 修復已知問題。 | +19% | +17% | R+/D+ |
| 2025-04-16 | version/i | 1. 词条简明释义更新 2. 宵寒老师官方联动白宝书上新 3. 绿宝书上新 | -9% | -14% | R−/D− |
| 2025-04-18 | version/a | 1.詞條簡明釋義更新<br>2.宵寒老師官方聯動白寶書上新<br>3.綠寶書上新 | -9% | -14% | R−/D− |
| 2025-05-08 | version/i | JLPT真题试卷上新！ | -5% | -3% | R−/D− |
| 2025-05-08 | version/a | 1. JLPT真題試卷上新<br>2. 修復已知問題 | -5% | -3% | R−/D− |
| 2025-06-18 | version/a | 1. 題目冊支持列表形式查看了，查找題目更方便 | -5% | +13% | R+/D+ |
| 2025-06-22 | version/i | 题目册支持列表形式查看了，查找题目更方便！ | -5% | +13% | R+/D+ |
| 2025-06-24 | version/a | 1. 修復了已知 Bug。 | -5% | +13% | R+/D+ |
| 2025-07-13 | version/i | 日语角支持评论啦~可以随时提问、分享学习心得！ | +7% | +17% | R+/D+ |
| 2025-08-26 | version/a | 1. 考場模式新增高亮標記功能，便於標記重點輔助答題。<br>2. 優化做題體驗。 | +15% | +8% | R−/D+ |
| 2025-08-27 | version/i | 1. 考场模式新增高亮标记功能，便于标记重点辅助答题。 2. 优化做题体验。 | +15% | +8% | R−/D+ |
| 2025-09-19 | version/i | 1. 官方合作绿宝书上新啦！  2. 优化了背词测试体验，背词更流畅。 | +16% | +15% | R−/D+ |
| 2025-09-19 | iap | ~ 绿宝书 $4.99→$7.99 | +16% | +15% | R−/D+ |
| 2025-09-22 | iap | + 绿宝书N3N4N5 $3.99; − 高考套餐 $9.99 | +16% | +15% | R−/D+ |
| 2025-09-28 | version/a | 1. 官方合作綠寶書上新啦！<br>2. 優化了背詞測試體驗，背詞更流暢。 | +16% | +15% | R−/D+ |
| 2025-10-14 | version/a | 1. 修復已知bug | -23% | +10% | R−/D− |
| 2025-10-19 | version/i | 修呀修呀修バグ～ | -23% | +10% | R−/D− |
| 2025-10-31 | version/a | 1. 優化用戶體驗~ | -23% | +10% | R−/D− |
| 2025-11-14 | version/i | JLPT模拟考已开启，速来挑战！ 词书一键重学功能上线！！ | -57% | -25% | R−/D− |
| 2025-11-19 | version/a | 1. JLPT模擬考已開啓，速來挑戰！<br>2. 詞書一鍵重學功能上線。 | -57% | -25% | R−/D− |
| 2025-11-20 | iap | − 机能风小组件皮肤（2套） $0.99 | -57% | -25% | R−/D− |
| 2025-11-28 | version/i | 绿宝书系列N1~N5词书内容更新！考前冲刺不要错过啦！ | -57% | -25% | R−/D− |
| 2025-11-28 | iap | + 绿宝书N1N2 $6.99 | -57% | -25% | R−/D− |
| 2025-11-28 | version/a | - 綠寶書系列N1~N5詞書內容更新！<br>- 考前衝刺不要錯過啦！ | -57% | -25% | R−/D− |
| 2025-12-31 | version/a | 1. 修復了一些小問題～ | -57% | -48% | R+/D+ |
| 2026-01-17 | iap | + 机能风小组件皮肤（2套） $0.99 | +2% | -23% | R+/D− |
| 2026-03-05 | version/i | コツコツ修复了几个惹人的小bug～ | +114% | +5% | R+/D− |
| 2026-03-27 | name | MOJiTest: JLPT日语能力考试备考背单词 → MOJiTest: 日语能力考试考研高考背词备考与词汇量测试 | +114% | +5% | R+/D− |
| 2026-04-11 | version/i | 修了一点小问题~ | +7% | -42% | R−/D− |
| 2026-04-11 | name | MOJiTest: 日语能力考试考研高考背词备考与词汇量测试 → MOJiTest: 日语考级考研高考背词等级备考与词汇量测试 | +7% | -42% | R−/D− |
| 2026-04-15 | name | MOJiTest：考研日語JLPT真題模擬 → MOJiTest：日語檢定日文等級試驗背單字備考與詞彙量測試 | +7% | -42% | R−/D− |
| 2026-04-18 | version/i | 积极优化体验问题，一个都不放过！ | +7% | -42% | R−/D− |
| 2026-04-18 | iap | − 机能风小组件皮肤（2套） $0.99 | +7% | -42% | R−/D− |
| 2026-04-28 | version/i | 解决了几个体验问题～ | +7% | -42% | R−/D− |
| 2026-06-15 | version/i | 模拟卷上新！ | -24% | -28% | R+/D− |
| 2026-06-16 | version/a | 1. 宵寒模擬卷來啦～做做題，查漏補缺，考試更安心。 | -24% | -28% | R+/D− |
| 2026-07-02 | version/i | 来给自己换上喜欢的头像框和勋章吧～ | -3% | -71% |  |
| 2026-07-02 | version/a | 1. 裝扮中心上線啦，來給自己換上喜歡的頭像框和勳章吧 | -3% | -71% |  |
| — | iap | 37 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

### Wagotabi

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 6,883 | 11,612 | 14,769 | 11,576 | 10,298 | 10,208 | 10,795 | 33,535 | 21,825 | 20,132 | 17,580 | 18,481 | 24,085 | 23,790 | 20,295 | 13,930 | 16,590 | 10,813 | 11,456 | 12,971 | 14,060 |
| ShareRV | 0.8 | 1.6 | 1.8 | 1.5 | 1.4 | 1.4 | 1.4 | 4.0 | 2.7 | 2.6 | 2.0 | 2.1 | 2.2 | 3.0 | 2.6 | 2.0 | 2.6 | 1.5 | 1.7 | 2.1 | 2.5 |
| DL | 4,491 | 6,242 | 6,605 | 5,819 | 5,940 | 5,356 | 5,133 | 11,497 | 6,696 | 5,964 | 6,450 | 7,172 | 7,274 | 6,863 | 6,266 | 5,511 | 6,896 | 5,650 | 5,836 | 6,235 | 7,477 |
| ShareDL | 0.4 | 0.6 | 0.6 | 0.6 | 0.5 | 0.5 | 0.4 | 1.1 | 0.7 | 0.6 | 0.7 | 0.9 | 0.6 | 0.7 | 0.7 | 0.5 | 0.6 | 0.4 | 0.5 | 0.6 | 0.9 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-07 RV +81%, 2025-07 DL +37%, 2025-08 RV +137%, 2025-08 DL +79%, 2025-11 RV -33%, 2026-02 RV +32%, 2026-06 RV -33%, 2026-08 DL +47%

Update: 29 lần đổi version (đã gộp trùng), 2 bản chỉ fix/không ghi chú; 1 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-24 | version/i | - Added the Road to Kibitsu with new lessons and words to unlock - Added a lesson on noun modification with verbs and adjectives - Added the cloud save system to sync saves across multiple devices - Added one new hairstyle skin - Improved several Japanese dialogues and word definitions - Minor improvements and balancin | — | — |  |
| 2025-01-27 | version/a | - Added the Road to Kibitsu with new lessons and words to unlock<br>- Added a lesson on noun modification with verbs and adjectives<br>- Added the cloud save system to sync saves across multiple devices<br>- Added one new hairstyle skin<br>- Improved several Japanese dialogues and word definitions<br>- Minor improvemen | — | — |  |
| 2025-02-24 | version/a | - Added Kibitsu Jinja with new words to unlock<br>- Added a lesson on non-past negation for verbs<br>- Added a lesson on the Japanese Flick Keyboard<br>- Added contracted forms in the adjective negation lessons<br>- Improved formatting for “Formation” section in word definition<br>- Added an option to remove the “Click | — | — |  |
| 2025-04-09 | version/i | - Added Bizen with new lessons and words to unlock - Added a Kanji mode in the Focus Test - Added an option to skip the demo content at the beginning of the game - Improved そう definition - Improved German localization - Added a screen resolution choice option - Added a brightness adjustment option - Improved Caps Lock  | -17% | -14% | R−/D− |
| 2025-04-27 | version/a | - Added Bizen with new lessons and words to unlock<br>- Added a Kanji mode in the Focus Test<br>- Added an option to skip the demo content at the beginning of the game<br>- Improved そう definition<br>- Improved German localization<br>- Added a brightness adjustment option<br>- Improved Caps Lock functionality in the vir | -17% | -14% | R−/D− |
| 2025-05-22 | version/i | - Added the “Former Shizutani School” with new vocabulary and lessons - Introduced a new lesson on past tense verbs - Added Russian and Indonesian localizations (beta) - Reworked several dialogues for more natural response flow - Improved the “Road to Kurashiki” area, including practice with あげる, もらう, 渡す, and くれる - Add | -17% | -24% | R+/D+ |
| 2025-05-26 | version/a | - Added the “Former Shizutani School” with new lessons<br>- Introduced a new lesson on past tense verbs<br>- Added Russian and Indonesian (beta)<br>- Reworked several dialogues for more natural response flow<br>- Improved the “Road to Kurashiki” area, including practice with あげる, もらう, 渡す, and くれる<br>- Added Zen Mode in | -17% | -24% | R+/D+ |
| 2025-06-21 | version/i | - Added Hinase with new lessons and unlockable words - Added the Vocabulary Focus Test - Added a tooltip for Kanji - Added an option to hide the character count hint in tests - Added an option to adjust text font size - Improved Russian, German, and Brazilian Portuguese localization - Made improvements to keyboard and  | +78% | +31% | R+/D+ |
| 2025-06-28 | version/a | - Added Hinase with new lessons and unlockable words<br>- Added the Vocabulary Focus Test<br>- Added a tooltip for Kanji<br>- Added an option to hide the character count hint in tests<br>- Added an option to adjust text font size<br>- Improved Russian, German, and Brazilian Portuguese localization<br>- Made improvement | +78% | +31% | R+/D+ |
| 2025-06-30 | subtitle | RPG Japanese Learning → Immersive Japanese Learning | +78% | +31% | R+/D+ |
| 2025-07-14 | version/i | - Added the Okayama castle, will you get the Okayama hanko? - Added lesson on て-form for verbs and adjectives - Added Korean localization - Added new achievements - Better dialogue flow to give items to NPC in quest - Added an option to display the feedback button - Added a FPS option - Bug and localization fixes | +133% | +67% | R+/D+ |
| 2025-07-30 | version/a | - Added the Okayama castle, will you get the Okayama hanko?<br>- Added lesson on て-form for verbs and adjectives<br>- Added Korean localization<br>- Added new achievements<br>- Better dialogue flow to give items to NPC in quest<br>- Added an option to display the feedback button<br>- Added a FPS option<br>- Bug and loc | +133% | +67% | R+/D+ |
| 2025-08-13 | version/i | - Keyboard input finishing by n are correctly converted in kana   - Added Click to move control in option   - Added option to enable / disable game pause during unfocus   - Made more distinct the 店 and 家 sprites   - 秘密   - Bug and localization fixes | +90% | +42% | R+/D+ |
| 2025-08-31 | version/a | - Keyboard input finishing by n are correctly converted in kana<br>- Added Click to move control in option<br>- Added option to enable / disable game pause during unfocus<br>- Made more distinct the 店 and 家 sprites<br>- 秘密<br>- Bug and localization fixes | +90% | +42% | R+/D+ |
| 2025-10-17 | version/a | <br>- だいせん町 추가, 새로운 수업과 잠금 해제 단어 포함<br>- 대화 중 사전 직접 접근 기능 추가<br>- 스마트 테스트에 “모르겠습니다” 버튼 추가<br>- 온도 수업 (쿠라시키)에 温かい 추가<br>- 문장 블록 연습을 수동으로 확인할 수 있는 옵션 추가<br>- 한자 사전(Kanjidex)에서 잠금 해제 시간 순 정렬 옵션 추가<br>- 깜박임 효과 비활성화 옵션 추가<br>- 색맹 모드 (베타) 추가<br>- 여러 단어 정의 개선<br>- 버그 및 현지화 수정 | -38% | -8% | R−/D− |
| 2025-10-21 | version/i | - Added だいせん町 with new lessons and words to unlock - Added lesson on the ～てください form - Added direct dictionary access during dialogues - Added a “I don’t know” button in Smart Test - External keyboards can now be used for flick-keyboard input questions - Added 温かい in temperature lesson (Kurashiki) - Added an option to  | -38% | -8% | R−/D− |
| 2025-10-23 | version/a | - Added だいせん町 with new lessons and words to unlock<br>- Added direct dictionary access during dialogues<br>- Added a “I don’t know” button in Smart Test<br>- Added 温かい in temperature lesson (Kurashiki)<br>- Added an option to confirm sentence block exercises manually<br>- Added a sort by unlock time option in Kanjidex< | -38% | -8% | R−/D− |
| 2025-12-09 | version/i | - Added 鳥取市 with new words to unlock - Added a lesson on the 〜ている form - Added Italian and Polish localizations - Added hints for certain answers in NPC dialogues - Added NPC name audio when clicking on an NPC’s name in the dialogue window - Added new skins (mustache and two unlockables) - Added two achievements - Adde | +12% | -0% | R+/D− |
| 2025-12-20 | version/a | - Added 鳥取市 with new words to unlock<br>- Added a lesson on the 〜ている form<br>- Added Italian and Polish localizations<br>- Added hints for certain answers in NPC dialogues<br>- Added NPC name audio when clicking on an NPC name in the dialogue<br>- Added new skins (mustache and two unlockables)<br>- Added two achievemen | +12% | -0% | R+/D− |
| 2026-01-26 | version/i | - Added the Tottori Dunes level with new lessons and words - Added "Road to Kurashiki 1" between こうらくえん and "Road to Kurashiki 2" (formerly 1) in Okayama Prefecture - Added kanji radicals to the Kanjidex - Added visual feedback for misplaced sentence blocks during tests and dialogues - Added a Retry button at the end o | +35% | -11% | R−/D− |
| 2026-02-22 | version/a | - Added the Tottori Dunes level with new lessons and words<br>- Added &quot;Road to Kurashiki 1&quot; between こうらくえん and &quot;Road to Kurashiki 2&quot;<br>- Added kanji radicals to the Kanjidex<br>- Added visual feedback for misplaced sentence blocks<br>- Bubble dialogues can now be paused by clicking on them<br>- Reo | +9% | -21% | R+/D− |
| 2026-03-29 | version/a | - Added the Sand Museum level, with new lessons and words to unlock<br>- Wagotabi is now officially recognized by Okayama Prefecture<br>- You can now check the meaning of other answers in multiple-choice questions during tests<br>- Slightly increased the allowed duration of Master Challenges<br>- Added, reworked, and s | -10% | -17% | R−/D− |
| 2026-03-30 | version/i | - Added the Sand Museum level, with new lessons and words to unlock - Wagotabi is now officially recognized by Okayama Prefecture - You can now check the meaning of other answers in multiple-choice questions during tests - Slightly increased the allowed duration of Master Challenges - Moved ので to the conjunction lesson | -10% | -17% | R−/D− |
| 2026-05-20 | version/i | - Added the Road to Hokuei level, with new lessons and words to unlock - Welcome Mochijapa (official native Japanese teacher) to the Wagotabi team! - Added a popup to confirm exiting a challenge when pressing the Escape key during a challenge - Added 描く (to draw) to the lesson あの・その・この・どの in Road to Kurashiki #2 - Impr | -30% | -19% | R−/D+ |
| 2026-05-28 | version/a | - Added the Road to Hokuei level, with new lessons and words to unlock  <br>- Welcome Mochijapa (official native Japanese teacher) to the Wagotabi team!  <br>- Added a popup to confirm exiting a challenge  <br>- Added 描く to the lesson あの・その・この・どの in Road to Kurashiki #2  <br>- Improved naturalness of several Japanese d | -30% | -19% | R−/D+ |
| 2026-06-16 | version/i | - Improved hiragana and katakana audio - Fixed a crash issue when typing "xtso" or similar romaji input during tests - Updated the game engine version - Fixed performance issues in the "end game zone" - Fixed an issue with sentence block correctness color feedback for some sentences - Bug and localization fixes | -17% | +1% | R+/D+ |
| 2026-06-19 | version/i | - Put back original kana audio - Simplified puzzle clues for the Sand Museum puzzle - Bug and localization fixes | -17% | +1% | R+/D+ |
| 2026-06-19 | version/a | - Put back original kana audio<br>- Simplified puzzle clues for the Sand Museum puzzle<br>- Bug and localization fixes<br><br> | -17% | +1% | R+/D+ |

### Shinobi: Read & Learn Japanese

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 1,114 | 4,112 | 5,406 | 3,314 | 2,252 | 3,598 | 4,341 | 7,457 | 8,085 | 11,445 | 16,373 | 22,275 | 18,420 | 15,886 | 14,393 | 11,889 | 16,082 | 25,707 | 15,220 | 12,982 | 10,728 |
| ShareRV | 0.1 | 0.6 | 0.7 | 0.4 | 0.3 | 0.5 | 0.5 | 0.9 | 1.0 | 1.5 | 1.9 | 2.5 | 1.7 | 2.0 | 1.8 | 1.7 | 2.5 | 3.6 | 2.3 | 2.1 | 1.9 |
| DL | 1,815 | 5,995 | 8,229 | 3,628 | 812 | 7,979 | 17,761 | 13,329 | 18,426 | 19,270 | 20,499 | 20,306 | 12,102 | 12,401 | 15,259 | 26,787 | 25,659 | 48,700 | 23,852 | 28,562 | 13,650 |
| ShareDL | 0.1 | 0.6 | 0.8 | 0.4 | 0.1 | 0.7 | 1.4 | 1.2 | 1.8 | 2.0 | 2.3 | 2.4 | 1.0 | 1.3 | 1.6 | 2.4 | 2.3 | 3.7 | 2.1 | 2.8 | 1.7 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL -55%, 2025-05 RV -28%, 2025-05 DL -28%, 2025-06 DL +173%, 2025-07 RV +70%, 2025-07 DL +240%, 2025-08 RV +108%, 2025-08 DL +106%, 2025-09 RV +91%, 2025-09 DL +69%, 2025-10 RV +108%, 2025-10 DL +44%, 2025-11 RV +98%, 2025-11 DL +41%, 2025-12 RV +43%, 2026-01 DL -48%, 2026-03 DL +26%, 2026-04 DL +78%, 2026-05 RV +65%, 2026-05 DL +67%, 2026-06 RV +46%, 2026-06 DL +37%, 2026-08 RV -29%

Update: 36 lần đổi version (đã gộp trùng), 16 bản chỉ fix/không ghi chú; 6 đổi tên/subtitle; 8 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-03-01 | version/i | - iPad compatibility - Various Bug Fixes | +7% | -39% | R+/D+ |
| 2025-03-01 | name | Shinobi: Learn Japanese → Shinobi: Read Japanese Stories | +7% | -39% | R+/D+ |
| 2025-03-01 | subtitle | Learn Japanese with Stories → Japanese Illustrated Stories | +7% | -39% | R+/D+ |
| 2025-03-07 | name | Shinobi: Learn Japanese → Shinobi: Read Japanese Stories | +7% | -39% | R+/D+ |
| 2025-03-13 | version/a | - Tablet locking to portrait view to avoid layout issues<br>- Onboarding improvements<br>- Various bug fixes | +7% | -39% | R+/D+ |
| 2025-03-15 | version/i | - Tablet locking to portrait view to avoid layout issues - Onboarding improvements - Various bug fixes | +7% | -39% | R+/D+ |
| 2025-03-16 | iap | + Yearly Subscription $99.99 /P1Y; − English (U.S.) (Annual) $99.99 | +7% | -39% | R+/D+ |
| 2025-05-17 | version/i | - Dark Mode - Various Bug Fixes | -6% | +94% | R+/D+ |
| 2025-08-08 | name | Shinobi: Read Japanese Stories → Shinobi: Read & Learn Japanese | +135% | +78% | R+/D+ |
| 2025-08-11 | name | Shinobi: Read Japanese Stories → Shinobi: Read & Learn Japanese | +135% | +78% | R+/D+ |
| 2025-08-11 | subtitle | Japanese Illustrated Stories → Japanese Story Reader | +135% | +78% | R+/D+ |
| 2025-09-22 | version/i | ﻿﻿- Various Bug Fixes - New type of Exercises. | +136% | +62% | R+/D+ |
| 2025-09-22 | iap | + Welcome Yearly Subscription $99.99 /P1Y; + Lifetime Access $149.99 | +136% | +62% | R+/D+ |
| 2025-09-29 | iap | ~ Yearly Subscription $99.99→$69.99; ~ Lifetime Access $149.99→$179.99 | +136% | +62% | R+/D+ |
| 2025-11-19 | version/i | - New Onboarding - Various Bug Fixes | +70% | -10% | R+/D− |
| 2025-11-19 | version/a | - New Onboarding<br>- Various Bug Fixes | +70% | -10% | R+/D− |
| 2025-12-16 | version/i | - New Widgets | +9% | -46% | R+/D− |
| 2026-01-17 | version/a | - 8 new user interface languages<br>- Support for tablet landscape | -13% | -38% | R−/D+ |
| 2026-01-19 | version/i | - 8 new user interface languages - Support for tablet landscape | -13% | -38% | R−/D+ |
| 2026-02-09 | version/i | - Offline Mode | -14% | +17% | R+/D+ |
| 2026-02-23 | iap | ~ Lifetime Access $179.99→$209.99; + Streak Restore $0.99 | -14% | +17% | R+/D+ |
| 2026-02-27 | version/i | - Daily & Weekly Quest | -14% | +17% | R+/D+ |
| 2026-02-27 | version/a | - Daily &amp; Weekly Quest | -14% | +17% | R+/D+ |
| 2026-03-22 | iap | ~ Lifetime Access $209.99→$249.99; + Monthly Premium  $14.99 /P1M | +16% | +100% | R+/D+ |
| 2026-04-08 | version/i | - New Onboarding | +60% | +102% | R+/D+ |
| 2026-05-16 | iap | ~ Monthly Premium  $14.99→$17.99; ~ Yearly Premium Subscription $99.99→$119.99; + Weekly Subscription $8.49 /P7D; − Welcome Yearly Subscription $99.99 | +65% | +43% | R+/D+ |
| 2026-06-05 | version/i | What’s new in 1.4.1  This update improves the Dojo, flashcards, and progress saving.  • Smarter flashcard reviews to help you remember words over time. • New session settings: choose the number of cards, review direction, or mixed mode. • Missed cards now come back during the session until you master them. • New activi | +3% | +4% | R−/D− |
| 2026-06-05 | version/a | What’s new in 1.4.1<br><br>• Smarter Dojo flashcard reviews<br>• New session settings and mixed mode<br>• Missed cards come back until mastered<br>• New activity calendar<br>• Start reviews from bookmarks<br>• Create an account to earn +500 XP<br>• Improved tutorial, furigana, streak restore, and stability | +3% | +4% | R−/D− |
| 2026-06-16 | iap | ~ Lifetime Access $249.99→$149.99; + Yearly Subscription  $37.99 /P1Y | +3% | +4% | R−/D− |
| 2026-06-22 | iap | ~ Yearly Subscription $69.99→$33.99; ~ Yearly Subscription  $37.99→$45.99; − Weekly Subscription $8.49 | +3% | +4% | R−/D− |
| 2026-06-27 | version/i | • Flashcard decks for every story — review the exact words and sentences from each story right in the Dojo, with audio and offline support. • Brand-new level-up and rank-up screens with fresh animations and league badges. • Redesigned quest reward screen with a smoother, more satisfying celebration. • New "Clear Local  | +3% | +4% | R−/D− |
| 2026-06-27 | version/a | • Flashcard decks for every story — review each story&#39;s words and sentences in the Dojo, with audio and offline.<br>• New level-up and rank-up screens with fresh animations and league badges.<br>• Redesigned quest reward screen.<br>• New &quot;Clear Local Cache&quot; button in Settings.<br>• More reliable streaks a | +3% | +4% | R−/D− |
| 2026-07-06 | version/a | • New kanji breakdown in the word dictionary, translated into your language.<br>• Stories unlocked with credits now stay unlocked for good.<br>• Stronger protection for your progress across accounts and devices.<br>• Today&#39;s quests refresh the moment you open the app.<br>• Fixed a flashcard deck crash, plus more st | -35% | -25% |  |
| 2026-07-14 | version/i | • New kanji breakdown in the word dictionary — see how each kanji builds a word, now translated into your language. • Stories you unlock with credits now stay unlocked for good. • Stronger protection for your progress across account changes and devices. • Today's quests now refresh the moment you open the app. • Fixed  | -35% | -25% |  |
| — | iap | 4 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

### Migii JLPT: JLPT test N5-N1

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 31,491 | 28,898 | 31,209 | 30,354 | 32,892 | 44,451 | 40,203 | 37,077 | 41,258 | 36,765 | 47,707 | 40,243 | 35,139 | 34,165 | 32,840 | 25,971 | 26,961 | 44,271 | 35,825 | 25,882 | 24,311 |
| ShareRV | 3.6 | 4.1 | 3.8 | 4.1 | 4.6 | 6.2 | 5.0 | 4.4 | 5.1 | 4.7 | 5.6 | 4.5 | 3.2 | 4.3 | 4.2 | 3.8 | 4.2 | 6.2 | 5.4 | 4.2 | 4.3 |
| DL | 56,546 | 46,434 | 45,471 | 53,101 | 80,024 | 106,500 | 63,158 | 49,603 | 76,611 | 68,817 | 76,556 | 58,777 | 61,234 | 58,124 | 56,041 | 55,717 | 62,923 | 112,838 | 86,822 | 68,937 | 66,804 |
| ShareDL | 4.5 | 4.5 | 4.2 | 5.4 | 7.4 | 9.8 | 5.1 | 4.6 | 7.6 | 7.2 | 8.7 | 7.1 | 5.1 | 6.3 | 6.0 | 5.0 | 5.6 | 8.6 | 7.6 | 6.8 | 8.2 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL +45%, 2025-05 RV +35%, 2025-05 DL +84%, 2025-06 RV +35%, 2025-06 DL +33%, 2025-07 DL -35%, 2025-10 DL +37%, 2026-01 DL -25%, 2026-05 RV +27%, 2026-06 RV +43%, 2026-06 DL +46%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Learn Japanese: HeyJapan

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 47,697 | 40,006 | 39,097 | 34,517 | 30,594 | 33,975 | 29,731 | 28,810 | 31,750 | 35,543 | 38,063 | 36,935 | 49,458 | 30,774 | 25,687 | 21,752 | 18,135 | 20,862 | 21,168 | 13,564 | 15,646 |
| ShareRV | 5.5 | 5.7 | 4.8 | 4.6 | 4.3 | 4.7 | 3.7 | 3.4 | 3.9 | 4.5 | 4.4 | 4.1 | 4.5 | 3.8 | 3.3 | 3.2 | 2.8 | 2.9 | 3.2 | 2.2 | 2.8 |
| DL | 169,839 | 135,752 | 187,752 | 142,362 | 188,576 | 145,556 | 123,163 | 86,712 | 81,659 | 107,405 | 82,526 | 78,428 | 125,463 | 85,586 | 76,592 | 65,107 | 82,241 | 93,943 | 96,499 | 90,249 | 78,603 |
| ShareDL | 13.6 | 13.1 | 17.1 | 14.3 | 17.3 | 13.4 | 9.9 | 8.1 | 8.1 | 11.2 | 9.3 | 9.4 | 10.4 | 9.3 | 8.2 | 5.9 | 7.4 | 7.1 | 8.5 | 8.9 | 9.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-06 DL -28%, 2025-07 DL -40%, 2025-08 DL -40%, 2026-03 DL -28%, 2026-04 DL -29%, 2026-07 DL +28%

Update: 46 lần đổi version (đã gộp trùng), 4 bản chỉ fix/không ghi chú; 1 đổi tên/subtitle; 9 thay đổi top IAP; 18 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-07 | version/i | New Update: HeyJapan Birthday We update the app regularly to bring you the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-01-07 | version/a | Happy New Year 2025! 🎉<br>✨ Let’s start a year full of excitement! ✨<br><br>New Update: Send your New Year wishes to your loved ones and spread the joy of the New Year!<br><br>We deeply appreciate your support throughout the journey. Your encouragement inspires us to continuously improve and provide you with even bette | — | — |  |
| 2025-01-08 | iap | ~ Forever Premium Holiday $36.99→$34.99 | — | — |  |
| 2025-01-08 | event | HeyJapan's 5th birthday party | — | — |  |
| 2025-01-12 | version/i | New Update: Improved app performance   We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-01-17 | event | Japanese Spring Festival Party | — | — |  |
| 2025-01-19 | version/a | New Update: HeyJapan Birthday<br>We update the app regularly to bring you the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-01-20 | version/i | Happy Lunar New Year New Update: Send your New Year wishes to your loved ones and spread the joy of the New Year! We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-01-21 | iap | + HeyJapan Premium Forever $36.99 | — | — |  |
| 2025-01-25 | version/i | Happy Lunar New Year New Update: NEW YEAR'S FORTUNE - LUCK IN FULL BLOOM We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-01-27 | version/a | Happy Lunar New Year  <br>New Update: NEW YEAR&#39;S FORTUNE - LUCK IN FULL BLOOM  <br>We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-02-13 | version/i | We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-02-20 | event | Travel Conversation Course! | — | — |  |
| 2025-02-21 | version/a | Start 2025 with HeyJapan and set ambitious goals.  <br>We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-02-24 | version/a | New update: Learn with the Communication Pathway  <br>We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-02-26 | version/i | New: Communication Pathway We regularly update the app to provide you with the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | — | — |  |
| 2025-03-20 | version/i | New: Anime Course We regularly update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -20% | +19% | R−/D+ |
| 2025-03-20 | event | Hot! Anime Course is out! | -20% | +19% | R−/D+ |
| 2025-03-30 | version/a | New: Anime Course<br>We regularly update the app to bring you the best learning experience. Please upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -20% | +19% | R−/D+ |
| 2025-04-03 | version/i | New: Fixed some bugs related to speaking practice We regularly update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -14% | +2% | R−/D− |
| 2025-04-03 | version/a | New: Improved data download speed<br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -14% | +2% | R−/D− |
| 2025-04-16 | version/a | New: Easter Event  <br><br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -14% | +2% | R−/D− |
| 2025-05-21 | version/a | New: Practice Japanese Speaking through Videos with HeyJapan<br>We frequently update the app to provide you with the best learning experience. Upgrade to the latest version with new improvements. Thank you for supporting HeyJapan. | -10% | -26% | R−/D− |
| 2025-06-29 | version/i | New: Fixed some app issues   We regularly update the app to bring you the best learning experience. Upgrade to the latest version to enjoy the improvements. Thank you for supporting HeyJapan! | -20% | -43% | R−/D− |
| 2025-07-31 | version/i | New: Japanese speaking practice via video  We regularly update the app to give you the best learning experience. Please upgrade to the latest version with the new improvements. Thank you for supporting HeyJapan. | -19% | -47% | R+/D− |
| 2025-08-17 | version/i | We regularly update the app to give you the best learning experience. Please upgrade to the latest version with the new improvements. Thank you for supporting HeyJapan. | -0% | -17% | R+/D− |
| 2025-08-30 | version/a | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyJapan.<br>Synthetic alphabet pronunciation. | -0% | -17% | R+/D− |
| 2025-09-08 | iap | ~ Forever Premium Standard $39.99→$45.99; ~ Forever Premium Special $34.99→$39.99; ~ HeyJapan Premium Forever $36.99→$42.99 | +26% | +14% | R+/D+ |
| 2025-09-09 | iap | ~ Premium 6 months Standard $25.99→$31.99; ~ HeyJapan Premium 12 months $29.99→$36.99 | +26% | +14% | R+/D+ |
| 2025-09-11 | name | HeyJapan: Learn Japanese → Learn Japanese: HeyJapan | +26% | +14% | R+/D+ |
| 2025-09-13 | event | Learn Japanese Conversation | +26% | +14% | R+/D+ |
| 2025-10-01 | event | Tsukimi with HeyJapan | +17% | +16% | R+/D+ |
| 2025-10-12 | event | Big Update - HeyJapan | +17% | +16% | R+/D+ |
| 2025-10-21 | event | Halloween Candy Hunt | +17% | +16% | R+/D+ |
| 2025-10-27 | version/a | **New:** Halloween Event.<br><br>We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyJapan.<br>Synthetic alphabet pronunciation. | +17% | +16% | R+/D+ |
| 2025-10-30 | version/i | New: Halloween Event. We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyJapan. | +17% | +16% | R+/D+ |
| 2025-11-11 | version/i | We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyJapan. | +2% | +3% | R−/D− |
| 2025-11-18 | event | Black Friday Hunt | +2% | +3% | R−/D− |
| 2025-11-23 | iap | ~ Forever Premium Holiday $34.99→$47.99; ~ Forever Premium Standard $45.99→$54.99; ~ Forever Premium Special $39.99→$47.99; ~ Premium 6 months Standard $31.99→$38.99; ~ HeyJapan Premium 12 months $36.99→$43.99; ~ HeyJapan Premium Forever $42.99→$49.99 | +2% | +3% | R−/D− |
| 2025-11-23 | version/a | **New:** Black Friday Event.<br>We update the app regularly to bring you the best learning experience. Please upgrade to the latest version for new improvements. Thank you for supporting HeyJapan. | +2% | +3% | R−/D− |
| 2025-11-29 | version/i | New: Black Friday Event. We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyJapan. | +2% | +3% | R−/D− |
| 2025-12-11 | version/a | 🎄 Christmas Update:<br>Discover HeyJapan’s special Christmas event:<br><br>• Decorate your Christmas tree with cute, festive items  <br>• Unlock exclusive holiday rewards  <br>• Enjoy a vibrant Christmas-themed interface for a more engaging learning experience  <br><br>🎁 Jump into HeyJapan now to start playing and coll | -7% | -4% | R−/D− |
| 2025-12-13 | event | Christmas Magic with HeyJapan | -7% | -4% | R−/D− |
| 2025-12-16 | version/i | Christmas Update: Discover HeyJapan’s special Christmas event:  • Decorate your Christmas tree with cute, festive items • Unlock exclusive holiday rewards • Enjoy a vibrant Christmas-themed interface for a more engaging learning experience  Jump into HeyJapan now to start playing and collecting gifts! | -7% | -4% | R−/D− |
| 2025-12-29 | event | New Learning Goal 2026 | -7% | -4% | R−/D− |
| 2025-12-30 | version/i | Pour your heart into every stroke to welcome 2026.  Our new version introduces the Calligraphy Writing feature: Relax your mind: Find “Zen” in every graceful Kanji stroke. Share the love: Handwrite your most sincere wishes to send to loved ones. New collection: Unlock vocabulary across 6 themes such as “New Beginnings” | -7% | -4% | R−/D− |
| 2026-01-04 | version/a | 🌸 Pour your heart into every stroke to welcome 2026.<br><br>Our new version introduces the Calligraphy Writing feature:<br>Relax your mind: Find &quot;Zen&quot; in every graceful Kanji stroke 🎐<br>Share the love: Handwrite your most sincere wishes to send to loved ones ❤️<br>New collection: Unlock vocabulary across 6 t | -17% | -7% | R−/D− |
| 2026-01-10 | event | Get Shibi’s Birthday Gifts | -17% | -7% | R−/D− |
| 2026-01-11 | version/i | Happy Birthday, Shibi! Shibi is embracing the “New Year, New Me” energy — and so is the app. We’ve made general performance improvements and bug fixes to provide a smoother learning experience. | -17% | -7% | R−/D− |
| 2026-01-13 | version/a | Happy Birthday, Shibi! 🎈  <br>Shibi is embracing the &quot;New Year, New Me&quot; energy — and so is the app! We’ve made general performance improvements and bug fixes to give you a smoother learning experience. | -17% | -7% | R−/D− |
| 2026-02-04 | version/i | Boost your luck and your Japanese with our latest update! Spring Lucky Fortune: See what the universe says about your Japanese learning journey. Festive UI: A fresh seasonal look to brighten up your study time. Performance Improvements: Minor bug fixes for a smoother learning experience.  Update now and discover your f | -25% | -29% | R−/D− |
| 2026-02-04 | event | Discover Lunar New Year | -25% | -29% | R−/D− |
| 2026-02-08 | iap | ~ Premium 6 months Standard $38.99→$42.99 | -25% | -29% | R−/D− |
| 2026-02-12 | version/a | 🧧 Boost Your Luck &amp; Your Japanese with our latest update!<br>✨ Spring Lucky Fortune: Discover what the universe says about your Japanese learning journey!<br>✨ Festive UI: A fresh seasonal look to brighten your study time.<br>✨ Performance Improvements: Minor bug fixes for a smoother learning experience.<br><br>Upd | -25% | -29% | R−/D− |
| 2026-02-14 | event | Lucky Red Envelope 2026 | -25% | -29% | R−/D− |
| 2026-02-16 | event | Japanese New Year Festival | -25% | -29% | R−/D− |
| 2026-03-14 | event | Travel Japan in Sakura Season | -28% | -33% | R−/D− |
| 2026-03-15 | iap | ~ Premium 6 months Standard $42.99→$38.99; + Premium 6 months $23.99 /P6M | -28% | -33% | R−/D− |
| 2026-03-16 | version/i | New: Japan Readiness Quiz Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Japan. It only takes 60 seconds.  We’ve also optimized performance and fixed a few minor bugs to make your learning experience smoother. Update now. | -28% | -33% | R−/D− |
| 2026-03-27 | version/a | ✈️ New: Japan Readiness Quiz<br>Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Japan. It only takes 60 seconds!<br><br>We’ve also optimized performance and fixed a few minor bugs to make your learning experience smoother. Update now! | -28% | -33% | R−/D− |
| 2026-04-22 | version/i | Are you ready for your trip to Japan? Try our fun mini quiz to see how well you can handle real-life situations in Japan. It only takes 60 seconds.  We’ve also optimized performance and fixed a few minor bugs to make your learning experience smoother. Update now. | -19% | -17% | R−/D− |
| 2026-05-20 | version/a | 🚀 BIG UPDATE: Learn Japanese with topics you love!<br>Travel, work, anime, or JLPT? With our new personalized AI lessons, HeyJapan creates Japanese lessons tailored to the topics you’re most interested in.<br>What’s new in this update:<br>✨ Choose any topic you want to learn<br>✨ Study vocabulary, sentence patterns, an | -6% | +11% | R−/D+ |
| 2026-06-01 | iap | + HeyJapan Platinum 3M Standard Upg (Quarterly) $4.99 /P3M; + HeyJapan Platinum 12M Special Upg (Annual) $14.99 /P1Y | -11% | +31% | R−/D+ |
| 2026-06-20 | event | Get Shibi's Summer Gift | -11% | +31% | R−/D+ |
| 2026-06-20 | version/a | 🌟 Welcome summer with the new HeyJapan update!<br>Anime Theme: A cool new look to ignite your learning inspiration.<br>Smart Learning: Optimized learning paths to make memorizing the Alphabet and basic vocabulary easier than ever<br>Smoother Experience: Performance improvements for uninterrupted basic Japanese learning | -11% | +31% | R−/D+ |
| 2026-06-21 | iap | ~ HeyJapan Platinum 3M Standard Upg (Quarterly) $4.99→$10.99; ~ HeyJapan Platinum 12M Special Upg (Annual) $14.99→$15.99 | -11% | +31% | R−/D+ |
| 2026-06-27 | version/i | We've made HeyJapan better for you!  This update is about Lesson+ - our new feature that readily creates lessons for ANY topic you love. Your Japanese learning path is now tailored.  In addition, it also includes performance improvements, bug fixes, and a smoother Japanese learning experience across vocabulary, Hiragan | -11% | +31% | R−/D+ |
| 2026-07-10 | event | Learn Japanese Through Sports | -14% | +28% |  |
| 2026-07-12 | version/a | 🌟 The new HeyJapan update is here!<br>Speak with Video: Practice speaking Japanese along with real videos and get instant pronunciation feedback.<br>Smoother Experience: Performance improvements and bug fixes for uninterrupted learning.<br> | -14% | +28% |  |
| 2026-07-27 | version/i | The new HeyJapan update is here! Speak with Video: Practice speaking Japanese along with real videos and get instant pronunciation feedback. Smoother Experience: Performance improvements and bug fixes for uninterrupted learning. | -14% | +28% |  |
| — | iap | 24 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Learn Japanese - HeyJapan, TB các nước): H1-25: D1 25.2% / D7 5.9% / D30 1.5% · H2-25: D1 25.7% / D7 6.3% / D30 1.6% · 2026: D1 26.0% / D7 6.2% / D30 1.5%

### Mazii - Japanese Dictionary

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 18,672 | 21,332 | 23,882 | 24,013 | 23,981 | 22,734 | 19,858 | 19,951 | 21,584 | 19,598 | 17,288 | 17,423 | 16,070 | 13,249 | 13,972 | 16,870 | 15,499 | 15,805 | 14,269 | 12,599 | 9,782 |
| ShareRV | 2.1 | 3.0 | 2.9 | 3.2 | 3.4 | 3.2 | 2.5 | 2.4 | 2.7 | 2.5 | 2.0 | 1.9 | 1.5 | 1.7 | 1.8 | 2.5 | 2.4 | 2.2 | 2.1 | 2.0 | 1.7 |
| DL | 83,036 | 89,892 | 97,252 | 103,536 | 102,349 | 88,466 | 80,263 | 74,114 | 81,544 | 69,401 | 66,213 | 53,679 | 59,729 | 55,261 | 56,434 | 55,294 | 55,420 | 58,936 | 62,869 | 60,145 | 52,211 |
| ShareDL | 6.7 | 8.7 | 8.9 | 10.4 | 9.4 | 8.2 | 6.5 | 6.9 | 8.1 | 7.2 | 7.5 | 6.5 | 5.0 | 6.0 | 6.0 | 5.0 | 5.0 | 4.5 | 5.5 | 5.9 | 6.4 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-07 RV -25%, 2025-07 DL -29%, 2025-12 RV -29%, 2026-01 RV -28%, 2026-03 RV +26%, 2026-04 RV +49%

Update: 16 lần đổi version (đã gộp trùng), 4 bản chỉ fix/không ghi chú; 9 đổi tên/subtitle; 45 thay đổi top IAP; 10 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-23 | version/i | - Fixed some minor bugs - If you have any questions or suggestions, please contact mazii via email: [email-an] for support. | — | — |  |
| 2025-02-05 | iap | ~ Lifetime premium version $59.99→$99.99; ~ Lifetime premium version -70% $17.99→$29.99 | — | — |  |
| 2025-02-12 | iap | ~ Mazii Premium 3 months $14.99→$24.99 | — | — |  |
| 2025-02-24 | version/i | - Talk, interpret words, check grammar, converse with AI | — | — |  |
| 2025-02-25 | version/a | - Mazii AI<br>- Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest version for the best experience. | — | — |  |
| 2025-02-27 | event | Mazii Launches AI Version | — | — |  |
| 2025-03-02 | iap | ~ Lifetime premium version $99.99→$39.99 | +27% | +30% | R+/D+ |
| 2025-03-10 | iap | ~ Mazii Premium 1 year $23.99→$49.99 | +27% | +30% | R+/D+ |
| 2025-03-13 | iap | ~ Lifetime premium version $39.99→$59.99 | +27% | +30% | R+/D+ |
| 2025-03-14 | iap | ~ Lifetime premium version $59.99→$69.99 | +27% | +30% | R+/D+ |
| 2025-03-26 | iap | ~ Lifetime premium version $69.99→$99.99 | +27% | +30% | R+/D+ |
| 2025-03-31 | version/i | - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: [email-an] for support. | +27% | +30% | R+/D+ |
| 2025-04-02 | iap | ~ Lifetime premium version $99.99→$59.99 | +10% | +0% | R−/D− |
| 2025-04-07 | iap | ~ Lifetime premium version $59.99→$69.99 | +10% | +0% | R−/D− |
| 2025-04-11 | iap | ~ Lifetime premium version $69.99→$99.99 | +10% | +0% | R−/D− |
| 2025-05-14 | iap | + Mazii premium yearly $6.99 /P1Y; − Lifeti | -8% | -24% | R−/D− |
| 2025-05-16 | iap | + Lifetime premium version -70% $29.99; − Mazii premi | -8% | -24% | R−/D− |
| 2025-05-26 | iap | ~ Lifetime premium version $99.99→$39.99 | -8% | -24% | R−/D− |
| 2025-05-30 | iap | ~ Lifetime premium version $39.99→$59.99 | -8% | -24% | R−/D− |
| 2025-06-01 | iap | + Learn with AI (Annual) $39.99 /P1Y | -26% | -33% | R−/D− |
| 2025-06-09 | iap | ~ Learn with AI (Annual) $39.99→$100.00 | -26% | -33% | R−/D− |
| 2025-06-11 | iap | − Learn with AI (Annual) $100.00 | -26% | -33% | R−/D− |
| 2025-06-13 | iap | + Learn with AI (Annual) $28.99 /P1Y | -26% | -33% | R−/D− |
| 2025-06-23 | iap | ~ Learn with AI (Annual) $28.99→$39.99 | -26% | -33% | R−/D− |
| 2025-06-25 | iap | ~ Learn with AI (Annual) $39.99→$48.99 | -26% | -33% | R−/D− |
| 2025-06-30 | iap | − Learn with AI (Annual) $48.99 | -26% | -33% | R−/D− |
| 2025-08-14 | subtitle | Learn Japanese, Kanji, JLPT → Translate Japanese, Kanji | -9% | +5% | R−/D+ |
| 2025-08-27 | event | 80 Years: Proud & Knowledge | -9% | +5% | R−/D+ |
| 2025-09-08 | iap | ~ Lifetime premium version $59.99→$39.99 | -7% | +10% | R−/D− |
| 2025-09-10 | iap | ~ Lifetime premium version $39.99→$49.99 | -7% | +10% | R−/D− |
| 2025-09-15 | iap | ~ Lifetime premium version $49.99→$69.99 | -7% | +10% | R−/D− |
| 2025-09-22 | iap | + Premium With AI (Monthly) $18.99 /P1M | -7% | +10% | R−/D− |
| 2025-09-26 | iap | ~ Lifetime premium version $69.99→$59.99 | -7% | +10% | R−/D− |
| 2025-10-07 | iap | ~ Lifetime premium version $59.99→$49.99 | -21% | -7% | R−/D− |
| 2025-10-14 | iap | ~ Lifetime premium version $49.99→$69.99 | -21% | -7% | R−/D− |
| 2025-11-04 | iap | ~ Lifetime premium version $69.99→$59.99 | -34% | -26% | R−/D− |
| 2025-11-26 | event | Freaking out about JLPT test? | -34% | -26% | R−/D− |
| 2025-11-29 | version/i | - Update new interface for homepage, profile, settings - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: [email-an] for support. | -34% | -26% | R−/D− |
| 2025-12-22 | event | Stay And Acompany with Mazii | -31% | -26% | R−/D− |
| 2025-12-26 | version/i | - Camp checkin 2026 - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: [email-an] for support. | -31% | -26% | R−/D− |
| 2026-01-10 | version/a | - Introducing new mascot and new home<br>- Fixed some minor bugs<br>- We always strive to improve the experience as well as improve the application better. So please update to the latest version for the best experience. | -13% | -14% | R+/D− |
| 2026-01-14 | event | A New Refined Experience | -13% | -14% | R+/D− |
| 2026-01-15 | version/i | - Introducing new mascot and new home - Fixed some minor bugs - If you encounter any problems when using the app or have any ideas to help improve the app, please contact us via email: [email-an] for support. | -13% | -14% | R+/D− |
| 2026-01-26 | event | Flex JLPT score | -13% | -14% | R+/D− |
| 2026-02-06 | name | Mazii Jisho, Translator, Kanji → Mazii - Japanese Dictionary | +25% | -4% | R+/D− |
| 2026-02-10 | iap | ~ Lifetime premium version $59.99→$29.99 | +25% | -4% | R+/D− |
| 2026-02-17 | iap | ~ Lifetime premium version $29.99→$49.99 | +25% | -4% | R+/D− |
| 2026-02-24 | iap | ~ Lifetime premium version $49.99→$59.99 | +25% | -4% | R+/D− |
| 2026-03-17 | category | ['education'] → ['books_and_reference'] | +57% | -9% | R+/D− |
| 2026-03-24 | iap | + Learn with AI (Annual) $33.99 /P1Y; ~ Premium With AI (Monthly) $18.99→$9.49; + Learn Japanese With AI (Annual) $39.99 /P1Y; ~ Mazii Premium 3 months $24.99→$14.49; ~ Mazii Premium 1 month $3.99→$6.49 | +57% | -9% | R+/D− |
| 2026-03-26 | category | [6007, 6017] → [6006, 6017] | +57% | -9% | R+/D− |
| 2026-03-26 | iap | ~ Learn with AI (Annual) $33.99→$19.49; ~ Learn Japanese With AI (Annual) $39.99→$23.49 | +57% | -9% | R+/D− |
| 2026-03-26 | event | New Smooth Search Flow | +57% | -9% | R+/D− |
| 2026-03-30 | iap | − Learn Japanese With AI (Annual) $23.49 | +57% | -9% | R+/D− |
| 2026-03-30 | subtitle | Translate Japanese, Kanji → Translate Japanese,Kanji,JLPT | +57% | -9% | R+/D− |
| 2026-03-31 | iap | ~ Learn with AI (Annual) $19.49→$27.49 | +57% | -9% | R+/D− |
| 2026-04-01 | subtitle | Translate Japanese,Kanji,JLPT → Grammar & Flashcard, JLPT Test | +35% | -21% | R+/D− |
| 2026-04-13 | iap | − Learn with AI (Annual) $27.49 | +35% | -21% | R+/D− |
| 2026-04-19 | iap | + Learn with AI (Annual) $15.49 /P1Y | +35% | -21% | R+/D− |
| 2026-04-22 | name | Mazii: Dict. to learn Japanese → Mazii Japanese Dictionary JLPT | +35% | -21% | R+/D− |
| 2026-04-22 | subtitle | Grammar & Flashcard, JLPT Test → Grammar & Flashcard, Vocab | +35% | -21% | R+/D− |
| 2026-04-23 | iap | ~ Learn with AI (Annual) $15.49→$29.99 | +35% | -21% | R+/D− |
| 2026-04-28 | iap | − Learn with AI (Annual) $29.99 | +35% | -21% | R+/D− |
| 2026-05-05 | event | New Vocabulary Learning Look | +2% | -9% | R−/D+ |
| 2026-05-07 | iap | ~ Mazii Premium 3 months $14.49→$24.99 | +2% | -9% | R−/D+ |
| 2026-05-26 | version/i | A smoother translation flow, a smarter grammar glow  Fresh UI, cleaner view — every sentence feels brand new. Update now and let your words shine through | +2% | -9% | R−/D+ |
| 2026-05-27 | version/a | A smoother translation flow, a smarter grammar glow ✨<br>Fresh UI, cleaner view — every sentence feels brand new.<br>Update now and let your words shine through 🌸 | +2% | -9% | R−/D+ |
| 2026-05-29 | version/a | Hey there! We&#39;ve squashed some bugs and made the app even better thanks to your awesome feedback. Update to the latest version now and enjoy a smoother experience! Got ideas or thoughts? Drop us a line at [email-an] — we&#39;d love to hear from you! 💚 | +2% | -9% | R−/D+ |
| 2026-05-29 | version/i | Hey there! We've squashed some bugs and made the app even better thanks to your awesome feedback. Update to the latest version now and enjoy a smoother experience! Got ideas or thoughts? Drop us a line at [email-an] — we'd love to hear from you! | +2% | -9% | R−/D+ |
| 2026-05-29 | iap | ~ Premium With AI (Monthly) $9.49→$18.99 | +2% | -9% | R−/D+ |
| 2026-06-12 | iap | + Learn with AI (Annual) $15.49 /P1Y | -14% | +15% | R−/D+ |
| 2026-06-16 | iap | ~ Learn with AI (Annual) $15.49→$19.49 | -14% | +15% | R−/D+ |
| 2026-06-20 | event | Pass Japanese Exam Get Reward | -14% | +15% | R−/D+ |
| 2026-06-21 | iap | − Learn with AI (Annual) $19.49 | -14% | +15% | R−/D+ |
| 2026-07-02 | name | Mazii Japanese Dictionary JLPT → Mazii: Japanese Dictionary | -19% | +30% |  |
| 2026-07-02 | subtitle | Grammar & Flashcard, Vocab → 1M+ Words, Grammar, JLPT & AI | -19% | +30% |  |
| 2026-07-13 | subtitle | 1M+ Words, Grammar, JLPT & AI → Words, Grammar & AI Translator | -19% | +30% |  |
| 2026-07-28 | event | Easy start in Japan with Mazii | -19% | +30% |  |
| — | iap | 82 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Mazii: Japanese Dictionary, TB các nước): H1-25: D1 20.9% / D7 8.4% / D30 4.1% · H2-25: D1 20.9% / D7 8.2% / D30 3.9% · 2026: D1 21.2% / D7 8.1% / D30 3.7%

## Learn Korean

Tổng category (đã loại app không học ngôn ngữ): DL 9T25 7,816,748 → 9T26 5,957,764 (-23.8%); RV 9T25 $3,847,618 → 9T26 $3,436,532 (-10.7%)

Category theo tháng (DL | RV$):

| Tháng | 2025-01 | 2025-02 | 2025-03 | 2025-04 | 2025-05 | 2025-06 | 2025-07 | 2025-08 | 2025-09 | 2025-10 | 2025-11 | 2025-12 | 2026-01 | 2026-02 | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | 2026-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DL | 1,178,416 | 797,928 | 751,506 | 673,817 | 739,174 | 790,363 | 1,177,731 | 977,185 | 730,628 | 697,750 | 648,194 | 633,723 | 760,210 | 507,404 | 627,147 | 725,223 | 794,538 | 835,056 | 705,928 | 610,660 | 391,598 |
| RV | 626,371 | 393,103 | 383,999 | 354,828 | 416,444 | 396,020 | 444,480 | 435,632 | 396,741 | 384,271 | 414,690 | 444,318 | 623,447 | 398,822 | 381,186 | 342,681 | 338,429 | 337,645 | 355,798 | 355,261 | 303,264 |

### Bảng xếp hạng

| # | App | Publisher | RV 9T25 | RV 9T26 | YoY RV | Share RV 26 | DL 9T25 | DL 9T26 | YoY DL | Share DL 26 | RPD 26 | iOS % RV | Top 3 nước RV 26 (share app) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LingoDeer - Learn Languages | LingoDeer | 1,792,816 | 1,655,882 | -7.6% | 48.2% | 1,408,668 | 1,311,357 | -6.9% | 22.0% | 1.26 | 75% | US 42%, DE 6%, GB 5% |
| 2 | Teuida: Learn Languages | TEUIDA | 1,043,709 | 1,162,462 | +11.4% | 33.8% | 1,134,396 | 1,083,124 | -4.5% | 18.2% | 1.07 | 83% | US 56%, GB 5%, JP 5% |
| 3 | Learn Korean & Study Hangul | PlanB Labs | 320,720 | 149,366 | -53.4% | 4.3% | 682,330 | 377,883 | -44.6% | 6.3% | 0.40 | 85% | DE 9%, GB 9%, FR 8% |
| 4 | Korean Reading: TTMIK Stories | Talk To Me In Korean | 148,690 | 143,545 | -3.5% | 4.2% | 6,538 | 4,741 | -27.5% | 0.1% | 30.28 | 64% | US 11%, GB 11%, DE 9% |
| 5 | YuSpeak: Learn Japanese/Korean | YuSpeak | 117,905 | 72,225 | -38.7% | 2.1% | 83,057 | 67,650 | -18.5% | 1.1% | 1.07 | 51% | KR 42%, JP 13%, US 11% |
| 6 | Lingory - Learn Korean | Lingory Inc | 35,189 | 32,203 | -8.5% | 0.9% | 8,818 | 3,844 | -56.4% | 0.1% | 8.38 | 53% | US 15%, FR 7%, NL 6% |
| 7 | EPS-TOPIK | EPS KOREA STUDY | 9,599 | 17,704 | +84.4% | 0.5% | 8,505 | 14,018 | +64.8% | 0.2% | 1.26 | 74% | TH 96%, LA 2%, MY 0% |
| 8 | Eggbun: Learn Korean Fun | Eggbun Education | 91,197 | 16,345 | -82.1% | 0.5% | 111,557 | 25,374 | -77.3% | 0.4% | 0.64 | 55% | DE 7%, JP 7%, SG 6% |
| 9 | Topik Test - Learn Korean | Cao Hung Le | 17,149 | 13,110 | -23.6% | 0.4% | 14,988 | 8,225 | -45.1% | 0.1% | 1.59 | 100% | VN 74%, KZ 6%, ID 6% |
| 10 | Learn Korean - 11,000 Words | FunEasyLearn | 18,114 | 12,707 | -29.9% | 0.4% | 390,782 | 124,102 | -68.2% | 2.1% | 0.10 | 0% | DE 14%, CY 6%, KR 6% |
| — | [eUp] Learn Korean, Hangul: HeyKorea | Linh Nguyen | 94,742 | 48,945 | -48.3% | 1.4% | 722,606 | 439,139 | -39.2% | 7.4% | 0.11 | 62% | TW 15%, VN 15%, DE 7% |
| — | [eUp] Migii TOPIK - Luyện thi TOPIK | Linh Nguyen | 37,256 | 31,191 | -16.3% | 0.9% | 142,121 | 125,078 | -12.0% | 2.1% | 0.25 | 77% | TW 24%, VN 23%, KR 23% |

### Thay đổi doanh thu theo nước (9T25 → 9T26), top 5 nước của app

- **LingoDeer - Learn Languages**: US $849,411→$697,938 (DL 295,615→191,608); DE $93,398→$100,734 (DL 56,192→41,635); GB $89,119→$78,470 (DL 42,975→30,536); TW $81,951→$70,706 (DL 47,801→33,749); JP $62,648→$56,681 (DL 50,464→42,816)
- **Teuida: Learn Languages**: US $538,386→$645,653 (DL 358,298→304,450); GB $69,667→$63,135 (DL 72,783→61,612); JP $50,290→$62,699 (DL 48,491→56,340); DE $54,352→$51,303 (DL 61,997→47,637); CA $32,009→$33,127 (DL 33,499→37,108)
- **Learn Korean & Study Hangul**: DE $33,089→$13,366 (DL 23,546→10,910); CN $31,266→$11,008 (DL 0→0); FR $23,125→$12,657 (DL 24,904→14,118); GB $17,661→$12,796 (DL 11,068→4,625); JP $18,938→$9,935 (DL 4,358→3,725)
- **Korean Reading: TTMIK Stories**: GB $20,682→$15,119 (DL 294→1,262); US $16,429→$15,208 (DL 0→165); DE $14,144→$12,969 (DL 274→396); CA $11,776→$11,256 (DL 96→37); FR $10,889→$10,199 (DL 328→1,099)
- **YuSpeak: Learn Japanese/Korean**: KR $55,821→$30,545 (DL 43,167→25,154); JP $19,340→$9,500 (DL 14,992→16,850); US $11,849→$7,587 (DL 5,810→8,194); CA $5,882→$2,497 (DL 191→652); FR $2,824→$2,046 (DL 0→0)
- **Lingory - Learn Korean**: US $4,866→$4,685 (DL 0→0); FR $2,384→$2,412 (DL 22→310); NL $1,774→$2,077 (DL 21→15); CH $2,510→$1,006 (DL 6→2); DE $1,888→$1,475 (DL 0→30)
- **EPS-TOPIK**: TH $9,402→$16,994 (DL 7,540→12,493); LA $103→$323 (DL 719→1,306); KR $49→$51 (DL 0→0); MY $0→$52 (DL 0→0); MA $0→$31 (DL 0→0)
- **Eggbun: Learn Korean Fun**: JP $14,952→$1,155 (DL 1,728→34); US $9,073→$961 (DL 2,203→284); DE $8,743→$1,201 (DL 1,848→83); CA $7,912→$717 (DL 1,279→110); FR $5,626→$218 (DL 2,579→120)
- **Topik Test - Learn Korean**: VN $11,116→$9,701 (DL 3,090→1,454); TH $2,192→$473 (DL 1,629→1,087); ID $1,243→$781 (DL 1,724→1,296); KZ $0→$849 (DL 320→200); JP $483→$154 (DL 2,862→984)
- **Learn Korean - 11,000 Words**: DE $2,819→$1,723 (DL 11,499→2,428); KR $1,517→$755 (DL 1,711→575); CH $1,198→$637 (DL 465→27); CY $983→$809 (DL 1,307→694); PL $746→$728 (DL 5,328→728)
- **Learn Korean, Hangul: HeyKorea**: TW $8,476→$7,369 (DL 20,255→19,302); DE $10,446→$3,420 (DL 18,568→7,623); FR $11,323→$2,359 (DL 18,752→9,577); VN $6,388→$7,143 (DL 202,778→175,922); US $10,542→$2,366 (DL 36,165→20,336)
- **Migii TOPIK - Luyện thi TOPIK**: KR $10,256→$7,200 (DL 9,785→10,077); VN $7,877→$7,262 (DL 126,726→85,613); TW $2,505→$7,607 (DL 369→12,729); JP $8,362→$1,113 (DL 0→754); HK $767→$1,916 (DL 111→1,920)

### LingoDeer - Learn Languages

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 278,522 | 201,518 | 181,706 | 174,681 | 224,400 | 204,737 | 195,846 | 169,649 | 161,759 | 162,329 | 168,067 | 172,569 | 215,936 | 182,499 | 183,801 | 183,905 | 184,460 | 177,301 | 177,940 | 181,956 | 168,085 |
| ShareRV | 44.5 | 51.3 | 47.3 | 49.2 | 53.9 | 51.7 | 44.1 | 38.9 | 40.8 | 42.2 | 40.5 | 38.8 | 34.6 | 45.8 | 48.2 | 53.7 | 54.5 | 52.5 | 50.0 | 51.2 | 55.4 |
| DL | 182,215 | 121,922 | 103,442 | 121,849 | 150,185 | 158,830 | 217,171 | 215,440 | 137,614 | 139,693 | 140,026 | 132,084 | 148,993 | 118,035 | 148,543 | 160,852 | 167,417 | 174,522 | 166,988 | 138,492 | 87,515 |
| ShareDL | 15.5 | 15.3 | 13.8 | 18.1 | 20.3 | 20.1 | 18.4 | 22.0 | 18.8 | 20.0 | 21.6 | 20.8 | 19.6 | 23.3 | 23.7 | 22.2 | 21.1 | 20.9 | 23.7 | 22.7 | 22.3 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL +29%, 2025-05 DL +29%, 2026-03 RV +28%, 2026-04 RV +26%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Teuida: Learn Languages

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 226,263 | 88,895 | 93,992 | 84,074 | 84,995 | 82,802 | 132,698 | 133,406 | 116,583 | 110,066 | 142,257 | 156,827 | 279,696 | 108,295 | 108,040 | 106,126 | 101,410 | 102,529 | 121,305 | 122,274 | 112,788 |
| ShareRV | 36.1 | 22.6 | 24.5 | 23.7 | 20.4 | 20.9 | 29.9 | 30.6 | 29.4 | 28.6 | 34.3 | 35.3 | 44.9 | 27.2 | 28.3 | 31.0 | 30.0 | 30.4 | 34.1 | 34.4 | 37.2 |
| DL | 211,888 | 101,415 | 71,984 | 78,143 | 89,460 | 89,606 | 213,841 | 163,220 | 114,839 | 104,974 | 86,936 | 84,055 | 166,016 | 72,773 | 84,392 | 168,275 | 153,359 | 149,225 | 122,586 | 111,082 | 55,416 |
| ShareDL | 18.0 | 12.7 | 9.6 | 11.6 | 12.1 | 11.3 | 18.2 | 16.7 | 15.7 | 15.0 | 13.4 | 13.3 | 21.8 | 14.3 | 13.5 | 23.2 | 19.3 | 17.9 | 17.4 | 18.2 | 14.2 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-06 DL +33%, 2025-07 RV +40%, 2025-07 DL +49%, 2025-08 RV +26%, 2025-12 RV +30%, 2026-01 DL +30%, 2026-02 RV -27%, 2026-04 DL +28%

Update: 24 lần đổi version (đã gộp trùng), 7 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 5 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-31 | version/a | Before we saying goodbye to 2024, Teuida Recap is here to celebrate your wonderful achievements with Teuida app!<br>Look back on how much effort you’ve put into your language studies this year and also set your new personal goals for 2025.<br>Don’t forget to share  your personal achievement card on Social Media and wit | — | — |  |
| 2025-02-07 | iap | ~ 1 month $17.99→$14.99 | — | — |  |
| 2025-03-20 | version/i | Minor bugs have been fixed  [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to quickly go over vocab/expression we learned". our team agreed and got to work! 3 weeks later, we're launching the first version of our review tab! hope you like it -team Teuida | -25% | -23% | R−/D− |
| 2025-03-21 | version/i | Fix the crash when your system language is not English and Japanese   [1.20.0] 3 weeks ago, we read a comment that said "the app needs a review tab to quickly go over vocab/expression we learned". our team agreed and got to work! 3 weeks later, we're launching the first version of our review tab! hope you like it -team | -25% | -23% | R−/D− |
| 2025-03-23 | iap | ~ 1 month $14.99→$17.99 | -25% | -23% | R−/D− |
| 2025-03-24 | version/i | The stability has been improved. | -25% | -23% | R−/D− |
| 2025-03-28 | version/a | 3 weeks ago, we read a comment that said &quot;the app needs a review tab to quickly go over vocab/expression we learned&quot;. our team agreed and got to work! 3 weeks later, we&#39;re launching the first version of our review tab! hope you like it 🙂<br>-team Teuida | -25% | -23% | R−/D− |
| 2025-04-18 | version/a | &quot;What! Another update?&quot; You ask?<br>To which we say: YES!<br>A lot of you asked for a quick way to review everything.<br>So we&#39;re added a Quick Review feature!<br>As always, let us know what you think!<br>-Team Teuida | -12% | +5% | R+/D+ |
| 2025-04-23 | version/i | [1.21.1] The stability has improved  [1.21.0] "What! Another update?" You ask? To which we say: YES! A lot of you asked for a quick way to review everything. So we've added a Quick Review feature! As always, let us know what you think! -Team Teuida | -12% | +5% | R+/D+ |
| 2025-05-02 | version/i | This update is for improving stability. | +5% | +39% | R+/D+ |
| 2025-05-29 | version/a | Quick Review, Part 2 is here!<br> After vocab, we&#39;ve added a new Expression Quick Review 🎉<br> Now you can quickly review both vocab and expressions you’ve learned.<br>See how much you’ve improved by reviewing everything at a glance!<br>As always, let us know what you think :)<br> - Team Teuida | +5% | +39% | R+/D+ |
| 2025-07-11 | version/i | Now, you can add a widget! | +45% | +38% | R+/D+ |
| 2025-07-16 | version/i | This update is for improving stability and optimization. | +45% | +38% | R+/D+ |
| 2025-07-29 | version/a | We’ve got some fun updates:<br>Streak plant widget<br>New voice recognition system<br>More lessons!<br>Update the app to check it out :)<br> - Team Teuida | +45% | +38% | R+/D+ |
| 2025-10-02 | version/i | Happy Chuseok! We have a surprise update for the Korean learners! We’ve made a summary note of the units in one place so you won’t have to go back and rewatch each lessons! (Updates for other languages are coming soon) Enjoy! - Sam and Team Teuida | +16% | -18% | R+/D+ |
| 2025-10-29 | version/i | Fix the bug that the vocab cards becomes disable when you taps hint on quick review. | +16% | -18% | R+/D+ |
| 2025-12-27 | version/i | We have fixed minor bugs. | +14% | +27% | R−/D− |
| 2026-02-26 | version/i | We added French Course, enjoy!  Thank you for using Teuida. | -26% | +4% | R−/D+ |
| 2026-03-11 | version/i | We’ve released a French course—enjoy!  Thank you for using Teuida. | -15% | +17% | R−/D− |
| 2026-04-16 | iap | ~ 12 months $59.99→$89.99 | +9% | +34% | R+/D+ |
| 2026-06-06 | iap | ~ 12 months $89.99→$59.99 | +12% | -16% | R+/D− |
| 2026-07-09 | iap | + Heather — Plant Character $1.99 | +19% | -13% |  |
| — | iap | 20 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Teuida: Learn Languages, TB các nước): H1-25: D1 25.2% / D7 7.3% / D30 2.0% · H2-25: D1 26.2% / D7 8.4% / D30 2.2% · 2026: D1 27.0% / D7 9.1% / D30 2.4%

### Learn Korean & Study Hangul

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 37,772 | 34,537 | 38,182 | 30,433 | 34,939 | 33,126 | 35,817 | 39,372 | 36,543 | 31,969 | 31,926 | 33,993 | 38,554 | 31,724 | 25,857 | 11,536 | 9,515 | 12,587 | 8,505 | 7,821 | 3,267 |
| ShareRV | 6.0 | 8.8 | 9.9 | 8.6 | 8.4 | 8.4 | 8.1 | 9.0 | 9.2 | 8.3 | 7.7 | 7.7 | 6.2 | 8.0 | 6.8 | 3.4 | 2.8 | 3.7 | 2.4 | 2.2 | 1.1 |
| DL | 108,918 | 84,209 | 62,670 | 48,871 | 51,572 | 74,088 | 109,851 | 84,025 | 58,126 | 46,353 | 47,573 | 51,101 | 62,151 | 47,836 | 55,867 | 48,447 | 44,518 | 47,541 | 35,260 | 24,838 | 11,425 |
| ShareDL | 9.2 | 10.6 | 8.3 | 7.3 | 7.0 | 9.4 | 9.3 | 8.6 | 8.0 | 6.6 | 7.3 | 8.1 | 8.2 | 9.4 | 8.9 | 6.7 | 5.6 | 5.7 | 5.0 | 4.1 | 2.9 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-03 RV -30%, 2026-04 RV -56%, 2026-04 DL -31%, 2026-05 RV -46%, 2026-05 DL -32%, 2026-06 RV -29%, 2026-07 RV -30%, 2026-08 RV -45%, 2026-08 DL -36%

Update: 1 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 10 thay đổi top IAP; 3 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-01 | event | Learn Japanese in 2025 | — | — |  |
| 2025-01-01 | event | Learn Korean in 2025 | — | — |  |
| 2025-01-06 | iap | ~ Premium (Monthly) $12.99→$11.99 | — | — |  |
| 2025-01-17 | version/a | This update has squashed some bugs to make learning easier. Have fun learning languages! | — | — |  |
| 2025-01-31 | iap | ~ Premium (Monthly) $11.99→$12.99 | — | — |  |
| 2025-02-03 | iap | ~ Premium (Monthly) $12.99→$9.99 | — | — |  |
| 2025-02-05 | iap | ~ Premium (Monthly) $9.99→$11.99 | — | — |  |
| 2025-03-27 | event | Learn Korean on Drops | +15% | -28% | R+/D− |
| 2025-03-31 | iap | ~ Premium (Annual) $89.99→$69.99 | +15% | -28% | R+/D− |
| 2025-12-21 | iap | ~ Premium (Annual) $69.99→$89.99 | -12% | +26% | R−/D+ |
| 2026-01-13 | iap | ~ Premium (Monthly) $12.99→$11.99 | -4% | +19% | R−/D− |
| 2026-02-20 | iap | ~ Premium (Monthly) $11.99→$12.99 | -27% | -4% | R−/D− |
| 2026-04-20 | iap | ~ Premium (Monthly) $12.99→$11.99; ~ Premium (Annual) $89.99→$69.99 | -56% | -38% | R−/D− |
| 2026-07-19 | iap | ~ Premium (Annual) $69.99→$89.99; − Unlimited time for all Languages! (Monthly) $12.99 | -50% | -38% |  |
| — | iap | 52 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

### Korean Reading: TTMIK Stories

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 21,332 | 15,758 | 11,556 | 11,424 | 16,377 | 16,820 | 17,919 | 20,696 | 16,807 | 17,986 | 17,604 | 24,612 | 27,652 | 24,025 | 19,310 | 13,445 | 15,392 | 16,265 | 11,430 | 12,402 | 3,624 |
| ShareRV | 3.4 | 4.0 | 3.0 | 3.2 | 3.9 | 4.2 | 4.0 | 4.8 | 4.2 | 4.7 | 4.2 | 5.5 | 4.4 | 6.0 | 5.1 | 3.9 | 4.5 | 4.8 | 3.2 | 3.5 | 1.2 |
| DL | 662 | 133 | 94 | 97 | 1,739 | 1,613 | 1,564 | 465 | 171 | 315 | 130 | 186 | 214 | 193 | 695 | 495 | 321 | 596 | 1,062 | 1,146 | 19 |
| ShareDL | 0.1 | 0.0 | 0.0 | 0.0 | 0.2 | 0.2 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 | 0.1 | 0.2 | 0.2 | 0.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL +339%, 2025-05 DL +1412%, 2025-06 DL +93%, 2025-07 DL -40%, 2025-08 DL -81%, 2025-09 DL -73%, 2025-10 DL -52%, 2025-11 DL -36%, 2026-02 DL +188%, 2026-03 DL +181%, 2026-06 DL +52%, 2026-07 DL +182%, 2026-08 RV -44%

Update: 28 lần đổi version (đã gộp trùng), 1 bản chỉ fix/không ghi chú; 7 đổi tên/subtitle; 1 thay đổi top IAP; 1 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-08 | event | Special Offer - Limited Time! | — | — |  |
| 2025-01-15 | version/a | - We&#39;ve had routine maintenance and optimized the app.<br>- We&#39;ve made general enhancements to ensure the app runs smoothly. | — | — |  |
| 2025-01-16 | version/i | - We've had routine maintenance and optimized the app. - We've made general enhancements to ensure the app runs smoothly. | — | — |  |
| 2025-01-21 | version/i | - "Last Read" Feature: In the "Library," see where you left off with the "Last Read" marker. - Easier Start for New Users: We've improved the onboarding process, making it easier for new users to get started with a clear, step-by-step guide. - General Improvements: We've made various updates to ensure a smoother, more  | — | — |  |
| 2025-01-24 | version/a | We&#39;ve enhanced our Vocab Review section to help you learn words more effectively! <br>* Try our new &quot;Words&quot; and &quot;Translations&quot; modes in Vocab Review! Simply uncheck either option to hide words or meanings and test if you remember them. <br>* Sort your vocabulary alphabetically (A to Z) or revers | — | — |  |
| 2025-02-04 | version/i | We've enhanced our Vocab Review section to help you learn words more effectively!  * Try our new "Words" and "Translations" modes in Vocab Review! Simply uncheck either option to hide words or meanings and test if you remember them.  * Sort your vocabulary alphabetically (A to Z) or reverse alphabetically (Z to A), in  | — | — |  |
| 2025-03-26 | version/a | [Vocab Quiz Renewal]<br>We&#39;ve improved our vocab quiz feature! Choose among Korean/Meaning/Random modes. The words will be automatically categorized into Mastered or Learning sets. Practice repeatedly to master new words and retain familiar ones! <br><br>[User Experience Improvements]<br>Check login email in User I | -4% | +243% | R+/D+ |
| 2025-03-27 | version/i | [Vocab Quiz Renewal] Our vocab quiz just got better to help you learn more effectively! Choose between Korean/Meaning/Random modes Words automatically get categorized into Mastered/Learning sets Master new words through repetition, and reinforce familiar ones  [User Experience Improvements] Login Email: Now your login  | -4% | +243% | R+/D+ |
| 2025-04-17 | version/i | * Level 1 stories are now more beginner-friendly!  You can see the meanings of more words in the stories, and add them to your vocabulary list for later review. * The sentence ordering questions in the review quizzes now have a clearer layout, making it easier to follow. * You can now remove words from your vocabulary  | +17% | +1406% | R+/D+ |
| 2025-04-17 | iap | + yearly subscription $99.99 /P1Y; + monthly subscription $16.99 /P1M | +17% | +1406% | R+/D+ |
| 2025-06-09 | version/i | Trial Just Got Smarter: Now you can choose when to start your trial. It begins after you set your subscription preference. | +23% | -28% | R+/D− |
| 2025-07-04 | name | TTMIK Stories - Learn Korean → TTMIK Stories: Read Korean | +10% | -84% | R+/D− |
| 2025-07-09 | version/i | - Bug Fix: Resolved an issue where Story Quizzes wouldn’t complete properly. | +10% | -84% | R+/D− |
| 2025-07-09 | name | TTMIK Stories - Learn Korean → TTMIK Stories: Read Korean | +10% | -84% | R+/D− |
| 2025-07-24 | version/a | You can now customize your reading experience to match your style!<br>Tap the Reading Settings icon at the top right of any story to:<br>Adjust text size: Choose from four different sizes<br>Pick your font: Switch between Gothic (sans-serif) and Myungjo (serif)<br>Toggle sentence highlight: Turn it on or off while list | +10% | -84% | R+/D− |
| 2025-07-28 | version/i | You can now customize your reading experience to match your style! Tap the Reading Settings icon at the top right of any story to: Adjust text size: Choose from four different sizes Pick your font: Switch between Gothic (sans-serif) and Myungjo (serif) Toggle sentence highlight: Turn it on or off while listening to aud | +10% | -84% | R+/D− |
| 2025-09-23 | version/a | We’ve completely transformed the story learning section!<br> <br>- Follow the flow: Story → Quiz → Notes → Practice<br>- Translations: See if you understood the story correctly. (We suggest doing the quiz first.)<br>- Sentence notes: Check grammar notes for each sentence.<br>- Your language: View notes and translations | +2% | -64% | R+/D− |
| 2025-09-24 | version/i | We’ve completely transformed the story learning section! Go beyond reading and listening. Learn step by step with quizzes, notes, and writing practice.  - Follow the flow: Story → Quiz → Notes → Practice - Learn at your pace: Mark a story complete whenever you’re ready. - Review quizzes: See your results right after yo | +2% | -64% | R+/D− |
| 2025-10-28 | version/a | We’ve completely transformed the story learning section!   - Follow the flow: Story → Quiz → Notes → Practice - Translations: See if you understood the story correctly. (We suggest doing the quiz first.) - Sentence notes: Check grammar notes for each sentence. - Your language: View notes and translations in your device | +9% | -30% | R−/D− |
| 2025-11-26 | version/a | Grow your Korean study habit with the Monthly Challenge<br>- Monthly Mission: Study for certain days to complete this month&#39;s challenge.<br>- Monthly Badge: Earn a unique badge each month and grow your collection.<br>- Full Streak: After completing your mission, keep studying daily to earn a perfect monthly streak. | +12% | -16% | R+/D+ |
| 2025-12-02 | version/i | Grow your Korean study habit with the Monthly Challenge - Monthly Mission: Study for certain days to complete this month's challenge. - Monthly Badge: Earn a unique badge each month and grow your collection. - Full Streak: After completing your mission, keep studying daily to earn a perfect monthly streak.  We've impro | +17% | +2% | R+/D+ |
| 2026-01-22 | version/a | We’ve made several updates to improve the overall learning experience in TTMIK Stories.<br><br>[What’s improved]<br>- Word quiz settings are now easier to manage, with preferences saved as you set them<br>- Visual and usability improvements in the story learning experience<br>[Bug fixes]<br>- Addressed an issue where a | +13% | +201% | R−/D+ |
| 2026-01-26 | version/i | We’ve made several updates to improve the overall learning experience in TTMIK Stories.   [What’s improved] - Word quiz settings are now easier to manage, with preferences saved as you set them - Visual and usability improvements in the story learning experience [Bug fixes] - Fixed an issue with password reset links on | +13% | +201% | R−/D+ |
| 2026-03-17 | version/i | - We’ve improved the onboarding experience to help new users start learning more easily. - An interactive tutorial has been added so you can follow along and learn how to study with stories. - We've made general enhancements to ensure the app runs smoothly. | -19% | +64% | R−/D+ |
| 2026-03-17 | name | TTMIK Stories: Read Korean → TTMIK Stories: Korean Reading | -19% | +64% | R−/D+ |
| 2026-03-17 | subtitle | Korean Graded Reading Practice → Real Korean, graded stories | -19% | +64% | R−/D+ |
| 2026-03-17 | version/a | - We’ve improved the onboarding experience to help new users start learning more easily.<br>- An interactive tutorial has been added so you can follow along and learn how to study with stories.<br>- We&#39;ve made general enhancements to ensure the app runs smoothly. | -19% | +64% | R−/D+ |
| 2026-03-19 | name | TTMIK Stories: Read Korean → TTMIK Stories: Korean Reading | -19% | +64% | R−/D+ |
| 2026-04-01 | name | TTMIK Stories: Korean Reading → Korean Reading: TTMIK Stories | -16% | -25% | R−/D+ |
| 2026-04-02 | name | TTMIK Stories: Korean Reading → Korean Reading: TTMIK Stories | -16% | -25% | R−/D+ |
| 2026-05-19 | version/i | We've redesigned the Home screen to make it easier to pick up where you left off. - Your reading progress, daily streak, and monthly challenge are now at a glance. - Jump straight into reading, vocab review, or listening — all from one place. | -11% | +24% | R−/D+ |
| 2026-05-19 | version/a | We&#39;ve redesigned the Home screen to make it easier to pick up where you left off.<br>- Your reading progress, daily streak, and monthly challenge are now at a glance.<br>- Jump straight into reading, vocab review, or listening — all from one place. | -11% | +24% | R−/D+ |
| 2026-06-18 | version/a | We&#39;ve added Starter Mission to help new learners get started more easily.<br>- Follow simple missions to explore key features step by step.<br>- Build your first learning routine with reading, vocabulary, and listening activities.<br>- Complete the mission and unlock a special reward. | -21% | +211% | R−/D− |
| 2026-06-22 | version/i | We've added Starter Mission to help new learners get started more easily. - Follow simple missions to explore key features step by step. - Build your first learning routine with reading, vocabulary, and listening activities. - Complete the mission and unlock a special reward. | -21% | +211% | R−/D− |
| 2026-07-13 | version/i | - Audio now loads and starts playing faster. - Browsing your Library is now quicker and smoother. - We also fixed bugs and improved overall app stability. | -50% | +72% |  |
| 2026-07-13 | version/a | - Audio now loads and starts playing faster.<br>- Browsing your Library is now quicker and smoother.<br>- We also fixed bugs and improved overall app stability. | -50% | +72% |  |

### YuSpeak: Learn Japanese/Korean

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 15,242 | 13,354 | 13,678 | 12,926 | 12,880 | 13,064 | 11,797 | 12,772 | 12,192 | 14,250 | 13,705 | 14,394 | 14,551 | 13,832 | 11,525 | 7,737 | 6,580 | 4,988 | 5,666 | 3,796 | 3,550 |
| ShareRV | 2.4 | 3.4 | 3.6 | 3.6 | 3.1 | 3.3 | 2.7 | 2.9 | 3.1 | 3.7 | 3.3 | 3.2 | 2.3 | 3.5 | 3.0 | 2.3 | 1.9 | 1.5 | 1.6 | 1.1 | 1.2 |
| DL | 11,451 | 11,711 | 10,942 | 6,430 | 6,828 | 8,167 | 9,609 | 8,969 | 8,950 | 9,504 | 9,620 | 9,247 | 10,854 | 8,546 | 6,939 | 6,638 | 6,370 | 7,711 | 7,632 | 6,790 | 6,170 |
| ShareDL | 1.0 | 1.5 | 1.5 | 1.0 | 0.9 | 1.0 | 0.8 | 0.9 | 1.2 | 1.4 | 1.5 | 1.5 | 1.4 | 1.7 | 1.1 | 0.9 | 0.8 | 0.9 | 1.1 | 1.1 | 1.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL -28%, 2025-09 DL +40%, 2025-10 DL +44%, 2025-11 DL +26%, 2026-03 DL -34%, 2026-04 RV -29%, 2026-04 DL -39%, 2026-05 RV -41%, 2026-05 DL -30%, 2026-06 RV -36%, 2026-07 RV -30%, 2026-08 RV -33%, 2026-08 DL +44%

Update: 5 lần đổi version (đã gộp trùng), 1 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-16 | version/a | Japanese kanji can feel a bit intimidating, right? We completely understand! But here’s the great news: you don’t have to be afraid of them anymore. After almost a year of thoughtful design, we’ve built a systematic kanji course that guides you step-by-step, breaking down kanji to make learning them much easier.<br><br | — | — |  |
| 2025-04-23 | version/a | The brand-new Korean comics are now available to read! You&#39;ll get to immerse yourself in fun and engaging comics and apply the knowledge you&#39;ve learned. Go check it out now! | -8% | -33% | R−/D− |
| 2025-04-24 | version/i | The brand-new Korean comics are now available to read! You'll get to immerse yourself in fun and engaging comics and apply the knowledge you've learned. Go check it out now! | -8% | -33% | R−/D− |
| 2025-12-02 | version/a | Japanese &quot;Stories&quot; have arrived! We&#39;ve added a new library of graded readings tailored strictly to your proficiency level. Update to the latest version and tap the new &quot;Stories&quot; tab to start your immersive reading journey today! | -17% | +9% | R−/D− |

### Lingory - Learn Korean

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 2,423 | 2,269 | 2,536 | 3,494 | 4,376 | 3,610 | 5,136 | 5,911 | 5,435 | 5,215 | 5,859 | 5,040 | 6,551 | 6,410 | 5,132 | 2,206 | 3,514 | 2,580 | 3,154 | 2,194 | 463 |
| ShareRV | 0.4 | 0.6 | 0.7 | 1.0 | 1.1 | 0.9 | 1.2 | 1.4 | 1.4 | 1.4 | 1.4 | 1.1 | 1.1 | 1.6 | 1.3 | 0.6 | 1.0 | 0.8 | 0.9 | 0.6 | 0.2 |
| DL | 2,068 | 614 | 1,002 | 1,293 | 700 | 797 | 1,604 | 318 | 422 | 858 | 278 | 213 | 580 | 275 | 316 | 247 | 305 | 1,006 | 901 | 186 | 28 |
| ShareDL | 0.2 | 0.1 | 0.1 | 0.2 | 0.1 | 0.1 | 0.1 | 0.0 | 0.1 | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 | 0.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 RV +88%, 2025-05 RV +32%, 2025-05 DL -27%, 2025-07 RV +28%, 2025-07 DL -35%, 2025-08 RV +31%, 2025-08 DL -59%, 2025-11 DL -46%, 2025-12 DL -26%, 2026-04 RV -37%, 2026-04 DL -40%, 2026-05 DL +72%, 2026-06 DL +203%, 2026-08 RV -57%, 2026-08 DL -80%

Update: 22 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-02 | version/a | - Daily contents added (~ Day 175)<br>- learning page UI improved<br>- InApp Payment system upgraded | — | — |  |
| 2025-01-10 | version/a | - Daily Contents added ( ~ Day 175 )<br>- Bug fixed in purchasing subscription | — | — |  |
| 2025-01-14 | version/i | - Daily Contents added ( ~ Day 175 ) - Missing audios added - Wrong translation fixed - learning streak bug fixed - bug report pop up screen UI improved | — | — |  |
| 2025-01-14 | version/a | - Daily Contents added ( ~ Day 175 )<br>- Missing audios added<br>- Wrong translation fixed<br>- learning streak bug fixed | — | — |  |
| 2025-01-22 | version/i | - Payment system version upgraded [ 6.30.2 → 8.4.0 ] | — | — |  |
| 2025-01-24 | version/i | Main screen bug fixed | — | — |  |
| 2025-02-13 | version/i | - AI speaking contents Added - Earpiece audio output error fixed | — | — |  |
| 2025-02-14 | version/a | - AI speaking contents Added | — | — |  |
| 2025-02-18 | version/i | - AI service introduction alarm UI improved - Slide function in AI speaking is banned | — | — |  |
| 2025-02-19 | version/i | - Recorded Audio button bug fixed - UI of feedback for AI speaking improved | — | — |  |
| 2025-03-05 | version/i | - Audio Error after recording bug fixed - Real time notification for inquiry is activated - a few translation error fixed | +111% | +14% | R+/D− |
| 2025-03-05 | version/a | - Audio Error after recording bug fixed<br>- Real time notification for inquiry is activated<br>- a few translation error fixed | +111% | +14% | R+/D− |
| 2025-04-03 | version/i | - AI feedback UI improved | +59% | -7% | R+/D+ |
| 2025-04-18 | version/i | - learning streak bug fixed - AI pronunciation feedback UI improved | +59% | -7% | R+/D+ |
| 2025-04-18 | version/a | - learning streak bug fixed<br>- AI pronunciation feedback UI improved | +59% | -7% | R+/D+ |
| 2025-05-10 | version/a | - Day 135 contents edited<br>- AI speaking feedback UI improved<br>- Missing audio added | +26% | -27% | R+/D− |
| 2025-07-04 | version/a | - Audio Volume Control Bug fixed<br>- Missing Translation on Day 149 fixed<br>- Quick Korean pronunciation Improving service released | +39% | -54% | R+/D+ |
| 2025-07-09 | version/i | - Missing Translation/Audio added on Day 160 - Quick Korean pronunciation Improving service released | +39% | -54% | R+/D+ |
| 2025-07-09 | version/a | - Missing Translation/Audio added on Day 160<br>- Quick Korean pronunciation Improving service released | +39% | -54% | R+/D+ |
| 2025-07-24 | version/i | Sentence page bug fixed in summary | +39% | -54% | R+/D+ |
| 2025-11-02 | version/i | - Grey screen bug fixed in Setting for alarm schedule - Grey screen bug fixed in Library for Wrong Answers review | -20% | -39% | R+/D− |
| 2025-11-02 | version/a | - Grey screen bug fixed in Setting for alarm schedule<br>- Grey screen bug fixed in Library for Wrong Answers review | -20% | -39% | R+/D− |

### EPS-TOPIK

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 686 | 1,244 | 906 | 821 | 572 | 1,367 | 1,705 | 866 | 1,433 | 544 | 83 | 122 | 319 | 232 | 186 | 245 | 495 | 2,158 | 6,354 | 6,945 | 770 |
| ShareRV | 0.1 | 0.3 | 0.2 | 0.2 | 0.1 | 0.3 | 0.4 | 0.2 | 0.4 | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 | 0.1 | 0.1 | 0.6 | 1.8 | 2.0 | 0.3 |
| DL | 988 | 1,064 | 828 | 832 | 760 | 1,008 | 1,126 | 773 | 1,126 | 590 | 76 | 63 | 224 | 373 | 317 | 484 | 895 | 2,310 | 4,693 | 3,769 | 953 |
| ShareDL | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.2 | 0.1 | 0.0 | 0.0 | 0.0 | 0.1 | 0.1 | 0.1 | 0.1 | 0.3 | 0.7 | 0.6 | 0.2 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-06 RV +81%, 2025-07 DL -26%, 2025-10 RV -74%, 2025-10 DL -56%, 2025-11 RV -90%, 2025-11 DL -90%, 2025-12 RV -77%, 2025-12 DL -76%, 2026-01 DL +45%, 2026-02 RV +63%, 2026-02 DL +264%, 2026-03 RV +32%, 2026-03 DL +56%, 2026-04 RV +106%, 2026-04 DL +75%, 2026-05 RV +560%, 2026-05 DL +206%, 2026-06 RV +1266%, 2026-06 DL +514%, 2026-07 RV +555%, 2026-07 DL +322%, 2026-08 RV +29%

Update: 100 lần đổi version (đã gộp trùng), 5 bản chỉ fix/không ghi chú; 2 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-02 | version/i | แก้ไขข้อผิดพลาดหน้าแจ้งเตือน | — | — |  |
| 2025-01-04 | version/a | support dark mode | — | — |  |
| 2025-01-07 | version/a | แก้ไขข้อมูลบางส่วน ปรับปรุงภายในแอป | — | — |  |
| 2025-01-07 | name | EPS Korea Study → ฝึกสอบเกาหลี EPS-TOPIK | — | — |  |
| 2025-01-12 | version/i | ปรับปรุงระบบ Purchase History เพิ่มระบบ Link Purchase เพื่อการใช้งานข้ามอุปกรณ์ | — | — |  |
| 2025-01-13 | version/i | เพิ่มระบบตรวจสอบ สิทธิ์การใช้งานในหน้าแรกตั้งแต่เข้าใช้แอป จากผู้ใช้งานส่วน Link Purchase ans Purchase History | — | — |  |
| 2025-01-13 | version/a | เปลี่ยนชื่อแอปไอคอน | — | — |  |
| 2025-01-15 | version/i | แก้ไขปัญหาการตรวจสอบสิทธิ์พรีเมี่ยมก่อนเข้าใช้งาน | — | — |  |
| 2025-01-15 | version/a | แก้ไขปัญหาการตรวจสอบสิทธิ์พรีเมี่ยม | — | — |  |
| 2025-01-16 | version/i | แก้ไขข้อผิดพลาดการแสดงผลรูปโปรไฟล์ผู้ใช้งาน | — | — |  |
| 2025-01-22 | version/a | แก้ไขปัญหาผู้ใช้งานพรีเมี่ยมใช้งานไม่ได้ตามปกติ | — | — |  |
| 2025-01-24 | version/i | เพิ่มการแสดงโฆษณาสำหรับผู้ใช้งานเวอร์ชั่นฟรี | — | — |  |
| 2025-01-28 | version/a | ปรับปรุงการแสดงผลโฆษณา | — | — |  |
| 2025-01-31 | version/i | ปรับปรุงการแสดงผลโฆษณาในเวอร์ชั่นฟรี | — | — |  |
| 2025-01-31 | version/a | ปรับปรุงการแสดงโฆษณาในเวอร์ชั่นฟรี | — | — |  |
| 2025-02-07 | name | ฝึกสอบเกาหลี EPS-TOPIK → Korea Prep: Learn & Test | — | — |  |
| 2025-02-13 | version/i | เพิ่ม ad banner ที่หน้าแรก สำหรับเวอร์ชั่นฟรี | — | — |  |
| 2025-02-13 | version/a | เพิ่ม banner ad ที่หน้าแรกเวอร์ชั่นฟรี | — | — |  |
| 2025-05-27 | version/i | แก้ไขข้อผิดพลาดเฉลยวีดีโอ แบบฝึกหัด 960 (ฟัง) | +56% | -4% | R−/D− |
| 2025-07-22 | version/a | แก้ไขปัญหาตัวหนังสือทับซ้อนเมื่อขึ้นบรรทัดใหม่ | +16% | +1% | R−/D− |
| 2025-07-27 | version/a | ปรับให้แสดงโหมดสว่างเท่านั้น | +16% | +1% | R−/D− |
| 2025-07-29 | version/a | อัพเดท UI บางจุด<br>เพิ่มการแสดงโฆษณาสำหรับเวอร์ชั่นฟรี | +16% | +1% | R−/D− |
| 2025-08-01 | version/a | เพิ่ม Interstitial Ad ในแบบทดสอบ | -31% | +7% | R−/D− |
| 2025-08-02 | version/a | แก้ไขปัญหา app open ads แสดงเมื่อผู้ใช้งานเป็น premium | -31% | +7% | R−/D− |
| 2025-08-11 | version/i | อัพเดท UI ใหม่  เพิ่มคำศัพท์ เพิ่มไวยากรณ์ | -31% | +7% | R−/D− |
| 2025-08-13 | version/i | โหมดคำศัพท์สามารถเล่นเสียงได้ | -31% | +7% | R−/D− |
| 2025-08-18 | version/a | เพิ่มโฆษณาขั้นระหว่างหน้าในเกมส์คำศัพท์ และ โหมดจัดอันดับ | -31% | +7% | R−/D− |
| 2025-08-28 | version/i | อัพเดทระบบประกาศ | -31% | +7% | R−/D− |
| 2025-08-28 | version/a | ปรับปรุงระบบประกาศ | -31% | +7% | R−/D− |
| 2025-09-19 | version/i | hello 3.0 new design | -72% | -45% | R−/D− |
| 2025-09-24 | version/i | แก้ไขเพิ่มเมนู วีดีโอเฉลยพิเศษ 10 ชุดที่หายไป | -72% | -45% | R−/D− |
| 2025-09-27 | version/i | แก้ไขปัญหา iPhone 7+8 ใช้งานไม่ได้ | -72% | -45% | R−/D− |
| 2025-10-03 | version/i | อัพเดทเอกสารทักษะอุตสาหกรรม | -92% | -91% | R−/D− |
| 2025-10-03 | version/a | สวัสดีครับ 3.0<br>อัพเดท ชีททักษะอุตสาหกรรม | -92% | -91% | R−/D− |
| 2025-10-07 | version/i | อัพเดท test ui color | -92% | -91% | R−/D− |
| 2025-10-10 | version/a | 1) แก้ไขการมองเห็นสีตัวหนังสือยาก<br>2) ปรับสีบางส่วน<br>3) เพิ่มเมนู Study with Special Code สำหรับผู้ได้รับโค้ดพิเศษ | -92% | -91% | R−/D− |
| 2025-10-11 | version/i | เพิ่ม Study with Code สำหรับเรียนพื้นฐานภาษาเกาหลี | -92% | -91% | R−/D− |
| 2025-10-17 | version/a | แก้ไขปัญหาการแสดงผลผิดพลาดบางจุด | -92% | -91% | R−/D− |
| 2025-10-21 | version/a | แก้ไขการแสดงข้อมูลทักษะ | -92% | -91% | R−/D− |
| 2025-10-22 | version/i | แก้ไขข้อมูลทักษะ และการแสดงผล | -92% | -91% | R−/D− |
| 2025-11-07 | version/a | แก้ไขการแสดงผลปุ่มปุ่มของ pupup | -84% | -83% | R−/D− |
| 2025-11-10 | version/i | เพิ่ม popup ขาวสารจากหน้าแรก เพิ่มโฆษณา ขั้นหน้าระหว่างกดปิด popup | -84% | -83% | R−/D− |
| 2026-01-20 | version/i | แก้ไขปุ่ม เรียนรู้ เป็น เรียนเกาหลี ในหน้าแรก | +125% | +473% | R+/D+ |
| 2026-01-20 | version/a | แก้ไขการแสดงผลปุ่มบางจุด | +125% | +473% | R+/D+ |
| 2026-02-19 | version/a | เปลี่ยนเมนู &quot;ทดสอบ&quot;เป็น &quot;ข้อสอบ&quot;<br>เปลี่ยนระบบเกมส์ไปใช้แอป GameKao<br>ปรับเมนูด้านล่างให้แสดงผลยืดหยุ่นขึ้น | +53% | +198% | R+/D+ |
| 2026-02-20 | version/i | เปลี่ยนระบบเกมส์ไปใช้แอป GameKao เปลี่ยนข้อความเมนูด้านล่างจาก "แบบทดสอบ" เป็น "ข้อสอบ" | +53% | +198% | R+/D+ |
| 2026-04-22 | version/i | อัพเดทให้เกมส์เดิมกลับมา | +634% | +214% | R+/D+ |
| 2026-04-22 | version/a | แก้ไขให้เกมส์ทายคำศัพท์เดิมกลับมา | +634% | +214% | R+/D+ |
| 2026-05-20 | version/i | เพิ่ม UBT test | +1918% | +703% | R+/D+ |
| 2026-05-20 | version/a | ปรับปรุงการแสดงผลผิดพลาดบางส่วนใน UBT test | +1918% | +703% | R+/D+ |
| 2026-06-07 | version/a | ปรับปรุงการแสดงผลบางส่วน<br>ลบ โฆษณาออกทุกจุด | +1619% | +615% | R+/D+ |
| 2026-06-09 | version/i | สวัสดีเวอร์ชั่น 5.0 ออกแบบใหม่  ปรับปรุงระบบ Purchase Flow | +1619% | +615% | R+/D+ |
| 2026-06-11 | version/i | เพิ่มฟีเจอร์คอร์สเรียนจากอาจารย์ แก้ไข การแสดงข้อสอบส่วน UBT test ปรับปรุงการแสดงผลปุ่มทดสอบความรู้ แก้ไขฟีเจอร์เรียนรู้ฟรี ที่แสดงผลวีดีโอไม่ได้ | +1619% | +615% | R+/D+ |
| 2026-06-11 | version/a | ปรับปรุง banner เชิญชวนปลดล็อกการใช้งานส่วน UBT test | +1619% | +615% | R+/D+ |
| 2026-06-12 | version/i | เพิ่ม banner ประกาศเพิ่มเติม | +1619% | +615% | R+/D+ |
| 2026-06-13 | version/i | ฟรี special video เมื่อซื้อ  pro exam | +1619% | +615% | R+/D+ |
| 2026-06-14 | version/i | ปรับปรุงฟีเจอร์เรียนรู้ แก้ไขข้อผิดพลาด banner แจ้งเตือน update version | +1619% | +615% | R+/D+ |
| 2026-06-14 | version/a | ปรับปรุงส่วนเรียนรู้ | +1619% | +615% | R+/D+ |
| 2026-06-16 | version/i | แก้ไขการแข่งผลโจทย์ UBT test | +1619% | +615% | R+/D+ |
| 2026-06-16 | version/a | แก้ไขข้อผิดพลาดการแสดงผลโจทย์<br>ปรับปรุงปุ่มเล่นเสียงบน tablet | +1619% | +615% | R+/D+ |
| 2026-06-18 | version/i | แก้ไขข้อผิดพลาดการแสดงผลภาพแบบฝึกหัด 960 | +1619% | +615% | R+/D+ |
| 2026-06-18 | version/a | ปรับปรุงการแสดงผลหลังจาก exit จากข้อสอบผิดพลาด | +1619% | +615% | R+/D+ |
| 2026-06-19 | version/i | แก้ไขการแสดงผลคำศัพท์ในส่วนเรียนรู้ | +1619% | +615% | R+/D+ |
| 2026-06-22 | version/i | แก้ปุ่มเลือกคำตอบไม่มีเลขข้อ | +1619% | +615% | R+/D+ |
| 2026-06-23 | version/a | ปรับปรุงการแสดงผลใน UBT test บางจุด | +1619% | +615% | R+/D+ |
| 2026-06-24 | version/a | เพิ่มเกมส์จับคู่คำศัพท์<br>ปรับปรุงแบบ 960 อ่านและฟัง | +1619% | +615% | R+/D+ |
| 2026-06-25 | version/i | ปรับปรุง หน้าตั้งค่าให้ดึงข้อมูลบางส่วนได้ | +1619% | +615% | R+/D+ |
| 2026-06-25 | version/a | ปรับปรุง เสียงตอบถูกเกมส์ทายคำศัพท์จากภาพ <br>ปรับปรุง เกมส์จับคู่คำศัพท์ | +1619% | +615% | R+/D+ |
| 2026-06-26 | version/a | เพิ่มโหมดแบบฝึกหัด<br>แก้ไขเสียง effect ในเกมส์ | +1619% | +615% | R+/D+ |
| 2026-06-27 | version/i | เพิ่มโหมดแบบฝึกหัด | +1619% | +615% | R+/D+ |
| 2026-06-28 | version/i | ปรับแบบคอร์สเรียน | +1619% | +615% | R+/D+ |
| 2026-06-29 | version/i | แก้ไขเฉลยของฟีเจอร์แบบฝึกหัด | +1619% | +615% | R+/D+ |
| 2026-07-01 | version/i | เพิ่มระบบบีบอัดรูปภาพ | +181% | +121% |  |
| 2026-07-01 | version/a | ปิดฟีเจอร์เช็คจุดอ่อน | +181% | +121% |  |
| 2026-07-02 | version/a | version 5.8 เพิ่มระบบ ปรับขนาดภาพ px และ บีบอัดภาพ | +181% | +121% |  |
| 2026-07-04 | version/a | เพิ่มฟีเจอร์ เช็คจุดที่ต้องพัฒนา | +181% | +121% |  |
| 2026-07-06 | version/a | เพิ่มแบบฝึกหัด คำตรงข้าม/คำเหมือน | +181% | +121% |  |
| 2026-07-07 | version/a | แก้ไขข้อผิดพลาด การแสดงผลโจทย์และคำสั่ง แบบฝึกหัด 960 อ่านและฟัง | +181% | +121% |  |
| 2026-07-08 | version/i | - ใหม่! เช็คจุดที่ต้องพัฒนา — กราฟความสามารถ 5 ด้าน - ใหม่! แบบฝึกหัดคำตรงข้าม / คำเหมือน - ใหม่! เครื่องมือบีบอัดรูปสมัครสอบ EPS - ปรับปรุงการใช้งานให้ลื่นขึ้น - ปรับปรุงการแสดงผลของแบบฝึกหัด 960 ทั้งอ่านและฟัง - หมดระยะโปรโมชั่น (REMOVE PROMO CODE) | +181% | +121% |  |
| 2026-07-08 | version/a | แก้ไขปัญหา TTS ในบางเครื่องไม่เล่น | +181% | +121% |  |
| 2026-07-09 | version/i | ปรับปรุงส่วนค้นหาจุดที่ต้องพัฒนา ให้เล่นเสียงด้วย url และ ระบบ tts | +181% | +121% |  |
| 2026-07-10 | version/i | แก้ไขข้อผิดพลาดการแสดงผลตัวหนังสือทับซ้อนกันใน แบบฝึกหัดต่าง ปรับปรุง popup พื้นหลังดำ ปรับปรุงการแสดงตัวหนังสื่อในหัวข้อไวยากรณ์ | +181% | +121% |  |
| 2026-07-10 | version/a | แก้ไขข้อผิดพลาดการแสดงผลตัวหนังสือในการแสดงผลในโหมดต่างๆ | +181% | +121% |  |
| 2026-07-12 | version/i | ปรับลดราคาสำหรับสมาชิกในช่วงเวลาพิเศษ | +181% | +121% |  |
| 2026-07-13 | version/a | ปรับปรุงการเล่นเสียง TTS | +181% | +121% |  |
| 2026-07-15 | version/a | เพิ่มฟีเจอร์ หนังสือเรียน (E-Book) | +181% | +121% |  |
| 2026-07-17 | version/i | เพิมฟีเจอร์ หนังสือเรียน | +181% | +121% |  |
| 2026-07-17 | version/a | เพิ่มคอร์สเรียนฟรีอีก 1 คอร์ส | +181% | +121% |  |
| 2026-07-18 | version/i | เพิ่มคอร์สเรียนภาษาเกาหลีพื้นฐานฟรีอีก 1 คอร์ส | +181% | +121% |  |
| 2026-07-19 | version/i | เพิ่มเฉลยหนังสือเรียน | +181% | +121% |  |
| 2026-07-19 | version/a | เพิ่มเฉลยหนังสือเรียน<br>ปรับปรุงการ zoom ดูเฉลยหนังสือเรียน | +181% | +121% |  |
| 2026-07-20 | version/a | ปรับปรุงการแสดงผลผิดพลาดแฟลชการ์ดประกอบหนังสือเรียน | +181% | +121% |  |
| 2026-07-21 | version/i | ปรับปรุงการแสดงผลแฟลชการ์ดหนังสือเรียน ปรับปรุงการแสดงผลความถี่การออกสอบในไวยากรณ์ | +181% | +121% |  |
| 2026-07-21 | version/a | ปรับปรุงการแสดงผลความถี่การออกสอบในไวยากรณ์ | +181% | +121% |  |
| 2026-07-23 | version/a | เพิ่มแบบฝึกหัดเรียงประโยค | +181% | +121% |  |
| 2026-07-24 | version/i | เพิ่มแบบฝึกหัดเรียงประโยค เพิ่มฟีเจอร์เช็คตาบอดสี | +181% | +121% |  |
| 2026-07-24 | version/a | เพิ่มฟีเจอร์เช็คตาบอดสี | +181% | +121% |  |

### Eggbun: Learn Korean Fun

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 13,707 | 8,078 | 8,436 | 9,491 | 9,142 | 10,294 | 9,728 | 12,323 | 9,998 | 7,892 | 5,069 | 5,804 | 5,693 | 3,753 | 1,468 | 680 | 1,670 | 923 | 723 | 1,294 | 141 |
| ShareRV | 2.2 | 2.1 | 2.2 | 2.7 | 2.2 | 2.6 | 2.2 | 2.8 | 2.5 | 2.1 | 1.2 | 1.3 | 0.9 | 0.9 | 0.4 | 0.2 | 0.5 | 0.3 | 0.2 | 0.4 | 0.0 |
| DL | 20,406 | 12,851 | 9,931 | 7,739 | 9,678 | 11,005 | 18,718 | 14,893 | 6,336 | 6,809 | 5,707 | 5,924 | 5,874 | 3,052 | 4,028 | 2,400 | 2,951 | 3,895 | 2,171 | 955 | 48 |
| ShareDL | 1.7 | 1.6 | 1.3 | 1.1 | 1.3 | 1.4 | 1.6 | 1.5 | 0.9 | 1.0 | 0.9 | 0.9 | 0.8 | 0.6 | 0.6 | 0.3 | 0.4 | 0.5 | 0.3 | 0.2 | 0.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-09 DL -39%, 2025-10 RV -35%, 2025-10 DL -30%, 2025-11 RV -49%, 2025-12 RV -43%, 2026-01 RV -39%, 2026-01 DL -26%, 2026-02 RV -42%, 2026-02 DL -28%, 2026-03 RV -72%, 2026-03 DL -37%, 2026-04 RV -54%, 2026-04 DL -48%, 2026-06 RV -34%, 2026-07 DL -40%, 2026-08 RV -37%, 2026-08 DL -78%

Update: 3 lần đổi version (đã gộp trùng), 1 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 4 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-02-10 | iap | − 1 Month Premium Auto-Renewal $14.99; − 12 Months Premium Auto-Renewal $69.99; − 6 Months Premium Auto-Renewal $41.99; − 3 Months Premium Auto-Renewal $24.99; − Lifetime Premium $99.99; − Subscription Year Pass $28.99 | — | — |  |
| 2025-03-21 | iap | + 1 Month Premium Auto-Renewal $14.99 /P1M; + 12 Months Premium Auto-Renewal $69.99 /P1Y; + 6 Months Premium Auto-Renewal $41.99 /P6M; + 3 Months Premium Auto-Renewal $24.99 /P3M; + Lifetime Premium $99.99; + Subscription Year Pass $28.99 /P1Y | +15% | -26% | R+/D− |
| 2025-06-10 | version/i | - Update to the latest version of the library - Modify source code for the latest version | +3% | +27% | R+/D− |
| 2026-03-15 | iap | − 1 Month Premium Auto-Renewal $14.99; − 12 Months Premium Auto-Renewal $69.99; − 6 Months Premium Auto-Renewal $41.99; − 3 Months Premium Auto-Renewal $24.99; − Lifetime Premium $99.99; − Subscription Year Pass $28.99 | -63% | -49% | R−/D− |
| 2026-03-30 | version/a | Lanny World service launch | -63% | -49% | R−/D− |
| 2026-05-03 | iap | + 1 Month Premium Auto-Renewal $14.99 /P1M; + 12 Months Premium Auto-Renewal $69.99 /P1Y; + 3 Months Premium Auto-Renewal $24.99 /P3M; + 6 Months Premium Auto-Renewal $41.99 /P6M; + Lifetime Premium $99.99; + Subscription Year Pass $28.99 /P1Y | -18% | -20% | R+/D− |
| — | iap | 9 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Eggbun: Learn Korean Fun, TB các nước): H1-25: D1 26.1% / D7 4.6% / D30 1.6% · H2-25: D1 25.4% / D7 4.6% / D30 1.5% · 2026: D1 25.8% / D7 4.6% / D30 1.5%

### Topik Test - Learn Korean

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 1,639 | 1,378 | 2,450 | 1,589 | 1,987 | 1,909 | 2,636 | 1,693 | 1,869 | 1,521 | 635 | 665 | 1,084 | 1,021 | 1,490 | 1,212 | 1,581 | 1,953 | 2,104 | 1,291 | 1,374 |
| ShareRV | 0.3 | 0.4 | 0.6 | 0.4 | 0.5 | 0.5 | 0.6 | 0.4 | 0.5 | 0.4 | 0.2 | 0.1 | 0.2 | 0.3 | 0.4 | 0.4 | 0.5 | 0.6 | 0.6 | 0.4 | 0.5 |
| DL | 1,741 | 1,374 | 1,546 | 1,438 | 1,326 | 1,594 | 2,218 | 2,119 | 1,632 | 1,381 | 1,589 | 1,856 | 1,498 | 962 | 1,074 | 1,140 | 1,235 | 1,275 | 569 | 255 | 217 |
| ShareDL | 0.1 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.3 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.1 | 0.0 | 0.1 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-10 RV -43%, 2025-11 RV -64%, 2025-11 DL +26%, 2025-12 RV -52%, 2026-02 RV +104%, 2026-02 DL -26%, 2026-03 RV +93%, 2026-03 DL -27%, 2026-04 RV +50%, 2026-05 RV +57%, 2026-06 RV +45%, 2026-06 DL -28%, 2026-07 DL -61%, 2026-08 RV -25%, 2026-08 DL -63%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Learn Korean - 11,000 Words

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 1,993 | 1,897 | 2,104 | 2,248 | 1,547 | 2,226 | 1,536 | 2,246 | 2,317 | 2,283 | 1,502 | 1,563 | 2,715 | 2,264 | 1,853 | 1,016 | 1,517 | 1,537 | 834 | 972 | 0 |
| ShareRV | 0.3 | 0.5 | 0.5 | 0.6 | 0.4 | 0.6 | 0.3 | 0.5 | 0.6 | 0.6 | 0.4 | 0.4 | 0.4 | 0.6 | 0.5 | 0.3 | 0.4 | 0.5 | 0.2 | 0.3 | 0.0 |
| DL | 64,180 | 51,206 | 52,161 | 39,839 | 43,164 | 47,470 | 45,713 | 29,263 | 17,786 | 17,680 | 31,294 | 24,888 | 34,301 | 20,387 | 15,612 | 9,914 | 12,274 | 12,331 | 9,540 | 7,068 | 2,675 |
| ShareDL | 5.4 | 6.4 | 6.9 | 5.9 | 5.8 | 6.0 | 3.9 | 3.0 | 2.4 | 2.5 | 4.8 | 3.9 | 4.5 | 4.0 | 2.5 | 1.4 | 1.5 | 1.5 | 1.4 | 1.2 | 0.7 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-07 DL -42%, 2025-08 RV +29%, 2025-08 DL -48%, 2025-09 DL -42%, 2025-11 RV -37%, 2025-11 DL +65%, 2025-12 DL +29%, 2026-02 RV +38%, 2026-02 DL -26%, 2026-03 DL -54%, 2026-04 DL -60%, 2026-05 DL -42%, 2026-07 RV -37%, 2026-08 RV -64%, 2026-08 DL -37%

Update: 3 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-10 | version/a | 🎉BRAND-NEW, intuitive user interface that&#39;s designed to dazzle &amp; delight! 🌟<br>👨‍👩‍👧‍👦 Introduced the Family Plan: one subscription covers you and up to 5 family members!<br>🚀Added awesome Daily Challenges<br>✏️ Included a letter learning flow<br>👐 Bettered the Hands-free Learning Mode<br>⭐ Enhanced the &quot;F | — | — |  |
| 2025-06-12 | version/a | 👋 New guided onboarding—goals set, competencies evaluated, individual plan generated<br>🎨 Fresh, intuitive UI—learn quicker<br>👨‍👩‍👧‍👦 Family Plan—1 subscription, 6 seats<br>🚀 Daily Challenges for streak fun<br>✏️ Letter-learning flow for beginners<br>👐 Hands-free mode upgraded<br>⭐ Smarter Favourites list
<br>Stay tun | -14% | -41% | R+/D− |
| 2026-05-26 | version/a | 🔥 Brand-new STREAK flow: so fun and motivating, you’ll want to come back every day &amp; keep your streak alive!<br>🚀 A more dazzling user interface<br>👨‍👩‍👧‍👦 Family Plan: one subscription for you and up to 5 family members<br>✏️ Added a dedicated letter learning flow<br>👐 Improved Hands-free learning <br>⭐ Enhanced F | -12% | -27% | R−/D− |

Retention (Learn Korean - 11,000 Words, TB các nước): H1-25: D1 24.2% / D7 3.7% / D30 1.6% · H2-25: D1 23.3% / D7 3.5% / D30 1.3% · 2026: D1 23.4% / D7 3.6% / D30 1.2%

### Learn Korean, Hangul: HeyKorea

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 9,674 | 8,179 | 10,202 | 9,523 | 8,644 | 8,537 | 10,686 | 16,309 | 12,989 | 13,212 | 12,742 | 10,968 | 12,098 | 9,752 | 7,797 | 4,062 | 2,182 | 2,745 | 4,731 | 3,006 | 2,574 |
| ShareRV | 1.5 | 2.1 | 2.7 | 2.7 | 2.1 | 2.2 | 2.4 | 3.7 | 3.3 | 3.4 | 3.1 | 2.5 | 1.9 | 2.4 | 2.0 | 1.2 | 0.6 | 0.8 | 1.3 | 0.8 | 0.8 |
| DL | 108,590 | 73,951 | 106,093 | 69,249 | 66,866 | 83,005 | 107,761 | 56,050 | 51,041 | 53,575 | 49,203 | 43,260 | 49,889 | 44,002 | 37,407 | 35,743 | 66,479 | 66,233 | 53,238 | 47,757 | 38,391 |
| ShareDL | 9.2 | 9.3 | 14.1 | 10.3 | 9.0 | 10.5 | 9.1 | 5.7 | 7.0 | 7.7 | 7.6 | 6.8 | 6.6 | 8.7 | 6.0 | 4.9 | 8.4 | 7.9 | 7.5 | 7.8 | 9.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-07 RV +33%, 2025-07 DL -25%, 2025-08 RV +59%, 2025-08 DL -34%, 2025-12 RV -32%, 2026-01 RV -27%, 2026-03 RV -29%, 2026-03 DL -26%, 2026-04 RV -57%, 2026-05 RV -61%

Update: 37 lần đổi version (đã gộp trùng), 24 bản chỉ fix/không ghi chú; 3 đổi tên/subtitle; 18 thay đổi top IAP; 18 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-03 | version/i | Happy New Year! Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you! | — | — |  |
| 2025-01-03 | iap | + HeyKorea 3-months Standard $16.99 /P3M | — | — |  |
| 2025-01-17 | event | HeyKorea's Lunar New Year Gift | — | — |  |
| 2025-01-23 | version/i | Happy New Year 2025! Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you! | — | — |  |
| 2025-02-14 | iap | + HeyCombo 12months Subscription $79.99 /P1Y; − Forever Premium Welcome $19.99 | — | — |  |
| 2025-02-20 | version/i | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you! | — | — |  |
| 2025-03-12 | iap | ~ Forever Premium Holiday $27.99→$32.99; ~ HeyKorea Lifetime Standard $32.99→$39.99; ~ 12-month Subscription Holiday $21.99→$25.99; ~ HeyKorea 3-months Standard $16.99→$21.99; + HeyCombo 6-months Subscription $69.99 /P6M; + HeySpeak 6-months Subscription $51.99 /P6M; + HeyCombo 3months Subscription $36.99 /P3M; − HeyCo | +31% | +5% | R+/D+ |
| 2025-03-14 | event | New! HeySpeak AI Course! | +31% | +5% | R+/D+ |
| 2025-03-20 | event | Special! HeySpeak AI Gift | +31% | +5% | R+/D+ |
| 2025-03-24 | version/i | Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (HeySpeak-AI) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you! | +31% | +5% | R+/D+ |
| 2025-03-24 | subtitle | Learn Korean for beginners! → Hangeul & Korean vocabulary | +31% | +5% | R+/D+ |
| 2025-04-02 | iap | + HeySpeak 12months Subscription $24.99 /P1Y | -11% | -16% | R+/D− |
| 2025-06-04 | event | Comprehensive Korean Alphabet! | +29% | -23% | R+/D− |
| 2025-06-09 | version/i | Thank you for using HeyKorea! We have hot-fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you | +29% | -23% | R+/D− |
| 2025-06-20 | iap | + 12-month Subscription Standard $29.99 /P1Y; − HeyCombo 3months Subscription $36.99 | +29% | -23% | R+/D− |
| 2025-07-11 | iap | + Forever Premium Welcome $35.99; − HeySpeak 6-months Subscription $51.99 | +66% | -35% | R+/D− |
| 2025-07-11 | event | Idol’s Call – Speak Korean Now | +66% | -35% | R+/D− |
| 2025-08-06 | iap | ~ Forever Premium Holiday $32.99→$36.99; ~ HeyKorea Lifetime Standard $39.99→$41.99; ~ Forever Premium Welcome $35.99→$38.99 | +47% | -25% | R+/D− |
| 2025-08-08 | iap | ~ 12-month Subscription Holiday $25.99→$32.99; ~ 12-month Subscription Standard $29.99→$34.99; ~ HeyKorea 3-months Standard $21.99→$25.99; ~ HeySpeak 12months Subscription $24.99→$31.99 | +47% | -25% | R+/D− |
| 2025-08-16 | event | Back to School with HeyKorea | +47% | -25% | R+/D− |
| 2025-09-04 | name | Learn basic Korean - HeyKorea → Learn Korean, Hangul: HeyKorea | +6% | +3% | R−/D− |
| 2025-09-20 | event | HeyKorea’s 5th Birthday Party | +6% | +3% | R−/D− |
| 2025-10-01 | event | Happy Moon Festival | -21% | +13% | R−/D+ |
| 2025-10-02 | iap | − HeyCombo 6-months Subscription $69.99 | -21% | +13% | R−/D+ |
| 2025-10-16 | name | Learn basic Korean - HeyKorea → Learn Korean, Hangul: HeyKorea | -21% | +13% | R−/D+ |
| 2025-10-16 | iap | + HeyCombo 6-months Subscription $34.99 /P6M; + HeySpeak 6-months Subscription $51.99 /P6M; + HeyCombo 3months Subscription $36.99 /P3M; + HeySpeak 3-months Subscription $24.99 /P3M; + HeyCombo 12months Subscription $79.99 /P1Y; − 6-months Premium Standard | -21% | +13% | R−/D+ |
| 2025-10-17 | iap | + Forever Premium Welcome $38.99; + 6-months Premium Standard $22.99 /P6M; + HeyKorea 3-months Subscription $16.99 /P3M; + 12-month Subscription Standard $34.99 /P1Y; + HeySpeak 12months Subscription $31.99 /P1Y; + 12-month Subscription Holiday $32.99 /P1Y; + HeyKorea Lifetime Special $ | -21% | +13% | R−/D+ |
| 2025-10-21 | event | Halloween Candy Hunt | -21% | +13% | R−/D+ |
| 2025-10-30 | version/i | HeyKorea has a spooky Halloween vibe. New icon & splash screen — update now! Thank you for using HeyKorea! We have fixed bugs , update UI, improved and new future (Vocabulary) the app to make it even better.  Do you enjoy learning with HeyKorea? Share with others by posting a comment. Thank you! | -21% | +13% | R−/D+ |
| 2025-11-25 | event | Get Your Black Friday Gift | -34% | -9% | R−/D+ |
| 2025-11-27 | iap | ~ HeyKorea Lifetime Special $27.99→$35.99 | -34% | -9% | R−/D+ |
| 2025-12-04 | iap | ~ Forever Premium Holiday $36.99→$42.99; ~ HeyKorea Lifetime Standard $41.99→$47.99; ~ Forever Premium Welcome $38.99→$44.99; ~ 6-months Premium Standard $22.99→$29.99; ~ HeyKorea 3-months Standard $25.99→$29.99; ~ 12-month Subscription Holiday $32.99→$37.99; ~ 12-month Subscription Standard $34.99→$39.99; ~ HeySpeak 1 | -33% | -0% | R−/D− |
| 2025-12-13 | event | Christmas Magic with HeyKorea | -33% | -0% | R−/D− |
| 2025-12-18 | iap | ~ Forever Premium Holiday $42.99→$38.99; ~ HeyKorea Lifetime Standard $47.99→$43.99; ~ Forever Premium Welcome $44.99→$40.99; ~ HeyKorea 3-months Standard $29.99→$27.99; ~ 12-month Subscription Holiday $37.99→$34.99; ~ 12-month Subscription Standard $39.99→$36.99; ~ HeySpeak 12months Subscription $45.99→$38.99; ~ HeyKo | -33% | -0% | R−/D− |
| 2025-12-21 | version/i | Christmas Update Discover HeyKorea’s special Christmas event:  Decorate your Christmas tree with cute, festive items Unlock exclusive holiday rewards Enjoy a vibrant Christmas-themed interface for a more engaging learning experience  Jump into HeyKorea now to start playing and collecting gifts! | -33% | -0% | R−/D− |
| 2025-12-29 | event | New Learning Goal 2026 | -33% | -0% | R−/D− |
| 2026-02-09 | version/a | Learn Korean while unlocking good luck.<br>Spring fortune draw: Discover your Korean learning journey today.<br>Festive interface: A fresh seasonal look to spark daily learning inspiration.<br>Performance improvements: Minor bug fixes for a smoother learning experience.<br><br>Update now to explore. | -27% | -19% | R−/D+ |
| 2026-02-09 | event | Explore Lunar New Year | -27% | -19% | R−/D+ |
| 2026-02-25 | version/i | Learn Korean while unlocking good luck. Spring fortune draw: Discover your Korean learning journey today. Festive interface: A fresh seasonal look to spark daily learning inspiration. Performance improvements: Minor bug fixes for a smoother learning experience.  Update now to explore. | -27% | -19% | R−/D+ |
| 2026-03-14 | event | Korea in Cherry Blossom Season | -58% | -13% | R−/D+ |
| 2026-03-30 | version/a | <br>We update the app regularly to provide you with the best learning experience. Please upgrade to the new version with new improvements. Thank you for supporting HeyKorea. | -58% | -13% | R−/D+ |
| 2026-04-02 | iap | ~ Forever Premium Holiday $38.99→$39.99; ~ HeyKorea Lifetime Standard $43.99→$45.99; ~ Forever Premium Welcome $40.99→$42.99; ~ HeyKorea Lifetime Special $34.99→$36.99 | -68% | +11% | R−/D+ |
| 2026-04-05 | iap | ~ HeyKorea 3-months Standard $27.99→$29.99; ~ HeySpeak 12months Subscription $38.99→$39.99; ~ 12-month Subscription Standard $36.99→$35.99; ~ 12-month Subscription Holiday $34.99→$33.99 | -68% | +11% | R−/D+ |
| 2026-04-20 | iap | + HeyCombo 6-months Subscription $34.99 /P6M; + HeySpeak 6-months Subscription $51.99 /P6M; + HeyCombo 3months Subscription $36.99 /P3M; + HeySpeak 3-months Subscription $24.99 /P3M; + HeyCombo 12months Subscription $79.99 /P1Y; − 6-months Premium Standard $ | -68% | +11% | R−/D+ |
| 2026-04-21 | iap | + 6-months Premium Standard $29.99 /P6M; + HeyKorea 3-months Subscription $16.99 /P3M; + HeySpeak 12months Subscription $39.99 /P1Y; + 12-month Subscription Holiday $33.99 /P1Y; + 12-month Subscription Standard $35.99 /P1Y; + HeyKorea Lifetime Special $ | -68% | +11% | R−/D+ |
| 2026-04-26 | version/a | HeyKorea – New Version is here!<br>EXO Concert Fever Event: Complete fun K-pop lessons, fill out the form, and receive gifts to support your idols!<br>Major update: All-new lesson interface – more beautiful, smoother, and easier to use.<br>Download HeyKorea now to learn Korean and fully enjoy your K-pop passion!<br> | -68% | +11% | R−/D+ |
| 2026-04-26 | version/i | HeyKorea – New Version is here! EXO Concert Fever Event: Complete interesting K-pop lessons, fill in the form, and get gifts to support your idols! Major update: new lesson design– prettier, smoother, and easier to use. Download HeyKorea now to learn Korean and live your Kpop passion! | -68% | +11% | R−/D+ |
| 2026-05-21 | event | Kpop Korean Course | -34% | +42% | R−/D+ |
| 2026-05-29 | version/i | HeyKorea – New Version is here! EXO Concert Fever Event: Complete fun K-pop lessons, fill out the form, and receive gifts to support your idols! Major update: All-new lesson interface – more beautiful, smoother, and easier to use. Download HeyKorea now to learn Korean and fully enjoy your K-pop passion! | -34% | +42% | R−/D+ |
| 2026-06-13 | event | Try New Lessons | +19% | +16% | R−/D+ |
| 2026-06-20 | event | Get Jindo's Summer Gift | +19% | +16% | R−/D+ |
| 2026-07-10 | event | Learn Korean Through Sports | +16% | +8% |  |
| — | iap | 11 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

Retention (Learn Korean, Hangul: HeyKorea, TB các nước): H1-25: D1 27.7% / D7 5.8% / D30 1.5% · H2-25: D1 26.7% / D7 6.0% / D30 1.6% · 2026: D1 26.9% / D7 6.3% / D30 1.8%

### Migii TOPIK - Luyện thi TOPIK

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 4,153 | 4,024 | 5,034 | 3,190 | 4,168 | 4,966 | 4,568 | 3,920 | 3,232 | 2,218 | 2,273 | 3,738 | 3,527 | 3,134 | 3,867 | 3,017 | 1,651 | 5,029 | 4,317 | 3,865 | 2,784 |
| ShareRV | 0.7 | 1.0 | 1.3 | 0.9 | 1.0 | 1.3 | 1.0 | 0.9 | 0.8 | 0.6 | 0.5 | 0.8 | 0.6 | 0.8 | 1.0 | 0.9 | 0.5 | 1.5 | 1.2 | 1.1 | 0.9 |
| DL | 8,581 | 12,993 | 16,695 | 19,185 | 22,442 | 13,505 | 21,588 | 13,004 | 14,128 | 9,001 | 10,251 | 11,759 | 11,362 | 6,491 | 16,131 | 15,661 | 9,088 | 25,663 | 21,084 | 11,614 | 7,984 |
| ShareDL | 0.7 | 1.6 | 2.2 | 2.8 | 3.0 | 1.7 | 1.8 | 1.3 | 1.9 | 1.3 | 1.6 | 1.9 | 1.5 | 1.3 | 2.6 | 2.2 | 1.1 | 3.1 | 3.0 | 1.9 | 2.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL +93%, 2025-06 DL -34%, 2025-07 DL -37%, 2025-08 DL -26%, 2025-09 RV -34%, 2025-10 RV -38%, 2026-02 RV +38%, 2026-03 RV +30%, 2026-03 DL +53%, 2026-06 RV +70%, 2026-06 DL +55%

Update: 91 lần đổi version (đã gộp trùng), 58 bản chỉ fix/không ghi chú; 1 đổi tên/subtitle; 14 thay đổi top IAP; 3 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|
| 2025-01-10 | version/i | We have fixed bugs and updated the interface to provide a better experience for users. | — | — |  |
| 2025-01-13 | iap | ~ Migii TOPIK practice TOPIK (Annual) $35.99→$26.99 | — | — |  |
| 2025-01-21 | version/i | We have updated the interface, added the Lunar New Year event, and fixed bugs to provide a better experience for users. | — | — |  |
| 2025-01-22 | version/i | We have updated the Lunar New Year event, and fixed bugs to provide a better experience for users. | — | — |  |
| 2025-02-05 | version/i | We have updated UI, and fixed bugs to provide a better experience for users. | — | — |  |
| 2025-02-10 | version/i | We have fixed bugs to provide a better experience for users. | — | — |  |
| 2025-02-13 | version/i | We have changed screenshots and fixed bugs to provide a better experience for users. | — | — |  |
| 2025-02-18 | version/i | We have updated the exam schedule information, added official exams, and fixed bugs to provide a better experience for users. | — | — |  |
| 2025-03-13 | version/i | We have updated the exam questions and fixed bugs to provide a better experience for users. | +13% | +150% | R+/D+ |
| 2025-04-14 | iap | ~ Migii TOPIK practice TOPIK (Annual) $26.99→$35.99 | -3% | +23% | R−/D− |
| 2025-04-17 | version/i | We have just updated the interface and fixed some bugs to provide a better user experience. | -3% | +23% | R−/D− |
| 2025-04-29 | version/i | We have just fixed some bugs to provide a better user experience. | -3% | +23% | R−/D− |
| 2025-05-19 | version/i | We have just updated the app interface and fixed some bugs to provide a better user experience. | +3% | -30% | R−/D− |
| 2025-05-22 | version/i | We have just updated the screenshots. | +3% | -30% | R−/D− |
| 2025-05-22 | event | MIGII’S 3RD BIRTHDAY | +3% | -30% | R−/D− |
| 2025-05-23 | version/i | We have just fixed some bugs and added a chat feature to the app to provide users with a better experience. | +3% | -30% | R−/D− |
| 2025-05-31 | version/i | We have just fixed some bugs to provide users with a better experience. | +3% | -30% | R−/D− |
| 2025-06-06 | version/i | We have just updated some new exam questions and fixed bugs to provide a better experience for our users. | +1% | -46% | R−/D− |
| 2025-06-09 | version/i | We have just added some new TOPIK EPS exam questions. | +1% | -46% | R−/D− |
| 2025-06-25 | version/i | We have just fixed some bugs to provide a better experience for our users. | +1% | -46% | R−/D− |
| 2025-07-05 | version/i | We’ve just added the writing evaluation feature for question 53. | -24% | -31% | R−/D− |
| 2025-07-11 | version/i | We have just introduced a new online mock test function to make the user experience even better. | -24% | -31% | R−/D− |
| 2025-07-15 | version/i | We have just updated the scoring for writing question 54. | -24% | -31% | R−/D− |
| 2025-07-16 | iap | ~ Migii TOPIK AI - miA 25 uses $19.99→$13.99 | -24% | -31% | R−/D− |
| 2025-07-21 | version/i | We have just fixed some issues to provide a better experience for our users. | -24% | -31% | R−/D− |
| 2025-07-24 | version/i | We have just updated the exam questions to provide a better experience for our users. | -24% | -31% | R−/D− |
| 2025-08-10 | version/i | We have just updated the Online Mock Test feature. | -39% | -9% | R−/D− |
| 2025-08-12 | subtitle | Voca, grammar, and mock tests → Vocab, grammar, and mock tests | -39% | -9% | R−/D− |
| 2025-08-24 | version/i | We have just fixed some bugs and added some new features to provide a better experience for our users. | -39% | -9% | R−/D− |
| 2025-08-28 | version/i | We have just updated the online mock test event. | -39% | -9% | R−/D− |
| 2025-09-08 | iap | ~ Migii TOPIK practice TOPIK $59.99→$49.99 | -42% | -9% | R−/D+ |
| 2025-09-10 | version/i | We have just fixed bugs to provide a better user experience. | -42% | -9% | R−/D+ |
| 2025-09-15 | version/i | We have just updated the interface to give users a better experience. | -42% | -9% | R−/D+ |
| 2025-09-17 | version/i | We have just fixed some bugs to give users a better experience. | -42% | -9% | R−/D+ |
| 2025-09-19 | version/i | We have just updated some features to bring a better experience to users. | -42% | -9% | R−/D+ |
| 2025-10-02 | version/i | We have just added the online mock test event and fixed bugs to provide users with a better experience. | -19% | +5% | R−/D− |
| 2025-10-09 | version/i | We have just updated the event and fixed some bugs to bring users a better experience. | -19% | +5% | R−/D− |
| 2025-10-15 | version/i | We have just added a new feature to bring a more enjoyable experience to our users. | -19% | +5% | R−/D− |
| 2025-10-26 | version/i | We have just updated the interface to make it more engaging for users. | -19% | +5% | R−/D− |
| 2025-11-24 | iap | + Migii TOPIK miA Pro Holiday $20.99 /P1Y; + Migii TOPIK miA Holiday $14.99 /P1Y; − Migii TOPIK AI - miA 25 uses $13.99 | +1% | +4% | R+/D− |
| 2026-01-03 | iap | ~ Migii TOPIK practice TOPIK (Annual) $35.99→$30.99 | +30% | +12% | R+/D+ |
| 2026-02-09 | iap | + Migii Video Learning - 50 $5.99; + Migii Video Learning - 25 $2.99; − Migii TOPIK miA Pro Holiday $20.99; − Migii TOPIK miA Holiday $14.99 | +35% | +41% | R−/D− |
| 2026-02-15 | event | Happy Lunar New Year! | +35% | +41% | R−/D− |
| 2026-03-09 | iap | ~ Migii TOPIK practice TOPIK $49.99→$44.99; − Migii Video Learning - 25 $2.99 | +1% | +19% | R+/D+ |
| 2026-03-16 | iap | + TOPIK 105 Prediction - Exam Test $2.99; − Migii Video Learning - 50 $5.99 | +1% | +19% | R+/D+ |
| 2026-03-18 | event | TOPIK Arena: Season 1 | +1% | +19% | R+/D+ |
| 2026-04-05 | iap | ~ TOPIK 105 Prediction - Exam Test $2.99→$3.99 | +10% | +9% | R+/D+ |
| 2026-04-14 | iap | + Migii TOPIK EPS 1 Year $14.00 /P1Y; − TOPIK 105 Prediction - Exam Test $3.99 | +10% | +9% | R+/D+ |
| 2026-04-20 | iap | ~ Migii TOPIK EPS 1 Year $14.00→$17.00 | +10% | +9% | R+/D+ |
| 2026-04-27 | iap | − Migii TOPIK EPS 1 Year $17.00 | +10% | +9% | R+/D+ |
| 2026-05-18 | iap | + Migii TOPIK mia 100 turns $22.99 | +43% | +28% | R+/D− |
| — | iap | 9 cặp đổi giá IAP đảo chiều trong ≤21 ngày (A/B test giá) — đã lược |  |  |  |

## Learn Chinese

Tổng category (đã loại app không học ngôn ngữ): DL 9T25 7,919,771 → 9T26 8,638,165 (+9.1%); RV 9T25 $6,102,633 → 9T26 $7,399,813 (+21.3%)

Category theo tháng (DL | RV$):

| Tháng | 2025-01 | 2025-02 | 2025-03 | 2025-04 | 2025-05 | 2025-06 | 2025-07 | 2025-08 | 2025-09 | 2025-10 | 2025-11 | 2025-12 | 2026-01 | 2026-02 | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | 2026-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DL | 722,206 | 717,941 | 785,738 | 775,191 | 834,258 | 936,230 | 1,095,971 | 1,020,524 | 1,031,712 | 989,479 | 918,706 | 840,310 | 905,936 | 768,407 | 999,271 | 992,392 | 1,018,432 | 1,141,973 | 1,111,616 | 875,115 | 825,023 |
| RV | 673,346 | 685,187 | 675,741 | 663,755 | 672,826 | 649,181 | 691,164 | 710,428 | 681,006 | 691,300 | 767,243 | 663,775 | 742,759 | 886,908 | 876,375 | 826,466 | 845,411 | 840,416 | 802,912 | 783,416 | 795,148 |

### Bảng xếp hạng

| # | App | Publisher | RV 9T25 | RV 9T26 | YoY RV | Share RV 26 | DL 9T25 | DL 9T26 | YoY DL | Share DL 26 | RPD 26 | iOS % RV | Top 3 nước RV 26 (share app) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HelloChinese - Learn Chinese | HelloChinese | 2,165,856 | 2,923,876 | +35.0% | 39.5% | 1,621,351 | 1,918,367 | +18.3% | 22.2% | 1.52 | 68% | US 30%, VN 8%, JP 8% |
| 2 | SuperChinese - Learn Chinese | Shanghai Yuxuan Information Technology Co., Ltd. | 1,713,112 | 2,541,244 | +48.3% | 34.3% | 1,457,822 | 2,246,959 | +54.1% | 26.0% | 1.13 | 59% | VN 21%, JP 16%, US 14% |
| 3 | Du Chinese: Read&Learn Chinese | Sinamon | 647,283 | 508,257 | -21.5% | 6.9% | 93,943 | 101,004 | +7.5% | 1.2% | 5.03 | 69% | US 30%, GB 8%, CA 5% |
| 4 | Pleco Chinese Dictionary | Pleco | 305,536 | 268,779 | -12.0% | 3.6% | 1,074,728 | 1,162,643 | +8.2% | 13.5% | 0.23 | 74% | US 34%, GB 7%, DE 6% |
| 5 | HSK Study and Exam - SuperTest | Shanghai Yuxuan Information Technology Co., Ltd. | 306,759 | 236,914 | -22.8% | 3.2% | 204,227 | 159,990 | -21.7% | 1.9% | 1.48 | 80% | JP 11%, TH 9%, VN 9% |
| 6 | Hanzii - Từ Điển Trung Việt AI | Mobile Learning | 203,687 | 195,630 | -4.0% | 2.6% | 1,076,147 | 1,153,864 | +7.2% | 13.4% | 0.17 | 83% | VN 60%, TH 18%, TW 4% |
| 7 | ChineseSkill - Learn Chinese | ChineseSkill (Yiyan Technology Co., Ltd.) | 252,405 | 157,697 | -37.5% | 2.1% | 333,568 | 191,466 | -42.6% | 2.2% | 0.82 | 72% | GB 9%, VN 9%, JP 8% |
| 8 | HSK5 Learn Chinese Chinesimple | Khanji School | 131,615 | 148,590 | +12.9% | 2.0% | 603,468 | 399,146 | -33.9% | 4.6% | 0.37 | 68% | DE 9%, MX 8%, ES 7% |
| 9 | Laoshi: Learn Chinese & HSK | Sergey Kondrashov | 37,967 | 126,934 | +234.3% | 1.7% | 38,631 | 121,750 | +215.2% | 1.4% | 1.04 | 96% | KZ 12%, VN 6%, MX 6% |
| 10 | Chineasy: Learn Chinese easily | Chineasy | 183,366 | 108,274 | -41.0% | 1.5% | 23,799 | 14,129 | -40.6% | 0.2% | 7.66 | 82% | GB 11%, DE 10%, CH 6% |
| — | [eUp] Học & Luyện thi HSK: Migii HSK | Linh Nguyen | 20,444 | 13,996 | -31.5% | 0.2% | 188,493 | 205,451 | +9.0% | 2.4% | 0.07 | 83% | VN 51%, JP 9%, KR 9% |
| — | [eUp] HeyChina: Học tiếng Trung | Linh Nguyen | 17,992 | 11,322 | -37.1% | 0.2% | 408,411 | 225,375 | -44.8% | 2.6% | 0.05 | 83% | VN 77%, KR 6%, SE 2% |

### Thay đổi doanh thu theo nước (9T25 → 9T26), top 5 nước của app

- **HelloChinese - Learn Chinese**: US $633,221→$877,022 (DL 169,057→153,836); JP $252,481→$237,963 (DL 62,333→55,471); VN $188,553→$239,700 (DL 342,199→344,219); GB $106,539→$152,726 (DL 28,580→33,336); DE $98,365→$136,405 (DL 24,891→28,677)
- **SuperChinese - Learn Chinese**: VN $279,866→$534,179 (DL 503,152→713,903); JP $403,585→$399,996 (DL 58,908→56,759); US $295,995→$344,766 (DL 68,807→94,177); KR $109,340→$137,380 (DL 43,750→47,799); ID $72,298→$144,911 (DL 384,945→481,283)
- **Du Chinese: Read&Learn Chinese**: US $265,851→$150,431 (DL 6,288→69); GB $46,632→$40,715 (DL 2,554→1,485); CA $26,993→$26,443 (DL 2,102→2,374); DE $28,204→$23,915 (DL 255→243); AU $24,525→$23,800 (DL 2,806→2,732)
- **Pleco Chinese Dictionary**: US $111,035→$91,495 (DL 98,952→96,509); GB $20,189→$18,590 (DL 19,546→22,826); DE $18,882→$16,908 (DL 17,169→21,146); AU $14,803→$15,450 (DL 13,377→17,212); CA $14,675→$13,214 (DL 11,991→14,330)
- **HSK Study and Exam - SuperTest**: JP $38,161→$26,801 (DL 6,706→6,634); TH $32,666→$22,037 (DL 48,303→37,463); CN $30,687→$17,743 (DL 0→0); VN $24,957→$21,148 (DL 83,734→44,285); KR $19,497→$16,057 (DL 8,610→9,216)
- **Hanzii - Từ Điển Trung Việt AI**: VN $144,134→$118,242 (DL 926,171→855,914); TH $8,595→$34,855 (DL 79,775→189,555); JP $13,599→$7,333 (DL 4,030→3,966); TW $9,571→$7,905 (DL 10,321→6,893); ID $4,236→$4,948 (DL 39,635→78,468)
- **ChineseSkill - Learn Chinese**: JP $24,807→$11,877 (DL 11,989→602); GB $19,181→$14,527 (DL 800→124); VN $20,023→$13,625 (DL 95,123→61,876); DE $18,668→$8,613 (DL 346→60); US $19,158→$5,213 (DL 9,065→0)
- **HSK5 Learn Chinese Chinesimple**: DE $18,042→$13,647 (DL 525→685); FR $17,833→$10,056 (DL 3,099→3,192); MX $7,049→$11,181 (DL 6,014→3,605); ES $6,900→$10,075 (DL 6,056→1,945); IT $8,800→$7,175 (DL 916→2,092)
- **Laoshi: Learn Chinese & HSK**: RU $10,192→$7,627 (DL 22,564→43,812); KZ $1,813→$15,708 (DL 3,084→18,097); VN $4,304→$8,215 (DL 3,764→7,766); GB $1,734→$7,227 (DL 0→3,647); MX $438→$7,685 (DL 23→3,543)
- **Chineasy: Learn Chinese easily**: GB $24,473→$11,456 (DL 1,299→387); DE $17,542→$11,286 (DL 74→33); CA $12,164→$2,811 (DL 777→419); AU $8,075→$6,231 (DL 411→255); BR $9,425→$4,566 (DL 19→42)
- **Học & Luyện thi HSK: Migii HSK**: VN $9,119→$7,194 (DL 177,569→194,191); JP $3,406→$1,307 (DL 51→4); KR $1,450→$1,201 (DL 6→11); TH $586→$790 (DL 1,732→3,418); ID $442→$450 (DL 55→6,357)
- **HeyChina: Học tiếng Trung**: VN $10,849→$8,764 (DL 383,894→222,905); KR $2,226→$659 (DL 3,275→298); JP $648→$148 (DL 0→0); SE $205→$278 (DL 0→0); GB $367→$96 (DL 0→0)

### HelloChinese - Learn Chinese

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 269,648 | 230,872 | 226,967 | 229,212 | 245,162 | 238,081 | 229,802 | 241,262 | 254,851 | 278,792 | 253,485 | 150,480 | 165,835 | 351,819 | 328,526 | 343,189 | 351,250 | 350,223 | 335,676 | 339,090 | 358,267 |
| ShareRV | 40.0 | 33.7 | 33.6 | 34.5 | 36.4 | 36.7 | 33.2 | 34.0 | 37.4 | 40.3 | 33.0 | 22.7 | 22.3 | 39.7 | 37.5 | 41.5 | 41.5 | 41.7 | 41.8 | 43.3 | 45.1 |
| DL | 188,737 | 153,286 | 147,281 | 152,439 | 160,546 | 181,373 | 208,157 | 210,641 | 218,891 | 209,024 | 170,391 | 114,503 | 105,914 | 192,905 | 229,406 | 232,325 | 247,980 | 256,988 | 242,875 | 204,817 | 205,157 |
| ShareDL | 26.1 | 21.4 | 18.7 | 19.7 | 19.2 | 19.4 | 19.0 | 20.6 | 21.2 | 21.1 | 18.5 | 13.6 | 11.7 | 25.1 | 23.0 | 23.4 | 24.3 | 22.5 | 21.8 | 23.4 | 24.9 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-11 RV -25%, 2025-12 RV -39%, 2025-12 DL -38%, 2026-02 RV +48%, 2026-02 DL +64%, 2026-03 RV +40%, 2026-03 DL +38%, 2026-04 RV +25%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### SuperChinese - Learn Chinese

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 168,123 | 204,503 | 203,136 | 188,185 | 181,238 | 183,432 | 220,266 | 217,460 | 146,768 | 137,418 | 227,998 | 241,048 | 299,580 | 276,929 | 294,799 | 282,095 | 289,058 | 284,522 | 279,854 | 268,188 | 266,219 |
| ShareRV | 25.0 | 29.8 | 30.1 | 28.4 | 26.9 | 28.3 | 31.9 | 30.6 | 21.6 | 19.9 | 29.7 | 36.3 | 40.3 | 31.2 | 33.6 | 34.1 | 34.2 | 33.9 | 34.9 | 34.2 | 33.5 |
| DL | 134,498 | 131,061 | 158,556 | 147,402 | 162,704 | 178,304 | 220,191 | 181,439 | 143,667 | 158,604 | 215,480 | 239,495 | 290,067 | 204,440 | 248,207 | 258,721 | 271,585 | 314,182 | 318,455 | 186,117 | 155,185 |
| ShareDL | 18.6 | 18.3 | 20.2 | 19.0 | 19.5 | 19.0 | 20.1 | 17.8 | 13.9 | 16.0 | 23.5 | 28.5 | 32.0 | 26.6 | 24.8 | 26.1 | 26.7 | 27.5 | 28.6 | 21.3 | 18.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-09 RV -32%, 2025-11 RV +37%, 2025-11 DL +63%, 2025-12 RV +62%, 2025-12 DL +70%, 2026-01 DL +29%, 2026-08 DL -27%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Du Chinese: Read&Learn Chinese

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 63,203 | 74,537 | 66,123 | 69,676 | 72,099 | 65,683 | 77,393 | 80,103 | 78,466 | 81,498 | 99,075 | 80,089 | 69,392 | 69,980 | 56,847 | 51,184 | 57,570 | 56,411 | 49,782 | 49,584 | 47,508 |
| ShareRV | 9.4 | 10.9 | 9.8 | 10.5 | 10.7 | 10.1 | 11.2 | 11.3 | 11.5 | 11.8 | 12.9 | 12.1 | 9.3 | 7.9 | 6.5 | 6.2 | 6.8 | 6.7 | 6.2 | 6.3 | 6.0 |
| DL | 10,985 | 3,622 | 5,468 | 8,537 | 9,308 | 11,970 | 16,575 | 15,654 | 11,824 | 11,881 | 18,745 | 24,167 | 14,825 | 11,653 | 16,042 | 11,480 | 12,727 | 14,078 | 9,752 | 6,456 | 3,991 |
| ShareDL | 1.5 | 0.5 | 0.7 | 1.1 | 1.1 | 1.3 | 1.5 | 1.5 | 1.1 | 1.2 | 2.0 | 2.9 | 1.6 | 1.5 | 1.6 | 1.2 | 1.2 | 1.2 | 0.9 | 0.7 | 0.5 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-05 DL +56%, 2025-06 DL +44%, 2025-07 DL +31%, 2025-11 DL +90%, 2025-12 DL +54%, 2026-01 RV -30%, 2026-02 RV -37%, 2026-02 DL -29%, 2026-03 RV -35%, 2026-03 DL -31%, 2026-07 DL -33%, 2026-08 DL -45%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Pleco Chinese Dictionary

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 38,266 | 34,719 | 34,486 | 34,561 | 32,336 | 26,573 | 29,492 | 35,083 | 40,021 | 35,563 | 33,315 | 32,996 | 39,688 | 33,181 | 34,608 | 29,613 | 31,079 | 29,417 | 25,435 | 24,080 | 21,677 |
| ShareRV | 5.7 | 5.1 | 5.1 | 5.2 | 4.8 | 4.1 | 4.3 | 4.9 | 5.9 | 5.1 | 4.3 | 5.0 | 5.3 | 3.7 | 3.9 | 3.6 | 3.7 | 3.5 | 3.2 | 3.1 | 2.7 |
| DL | 107,708 | 96,167 | 104,218 | 99,292 | 119,319 | 109,265 | 131,263 | 151,437 | 156,059 | 149,429 | 118,321 | 110,640 | 125,556 | 103,233 | 125,868 | 124,530 | 126,911 | 133,424 | 140,307 | 137,280 | 145,534 |
| ShareDL | 14.9 | 13.4 | 13.3 | 12.8 | 14.3 | 11.7 | 12.0 | 14.8 | 15.1 | 15.1 | 12.9 | 13.2 | 13.9 | 13.4 | 12.6 | 12.5 | 12.5 | 11.7 | 12.6 | 15.7 | 17.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-08 DL +36%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### HSK Study and Exam - SuperTest

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 27,489 | 31,764 | 35,346 | 34,929 | 36,835 | 35,643 | 33,188 | 35,206 | 36,359 | 34,682 | 32,265 | 34,370 | 36,163 | 31,763 | 34,255 | 23,803 | 29,262 | 24,321 | 19,387 | 18,849 | 19,112 |
| ShareRV | 4.1 | 4.6 | 5.2 | 5.3 | 5.5 | 5.5 | 4.8 | 5.0 | 5.3 | 5.0 | 4.2 | 5.2 | 4.9 | 3.6 | 3.9 | 2.9 | 3.5 | 2.9 | 2.4 | 2.4 | 2.4 |
| DL | 15,639 | 16,145 | 22,454 | 22,162 | 20,898 | 26,315 | 31,018 | 25,841 | 23,755 | 23,122 | 20,136 | 18,991 | 26,163 | 15,210 | 24,235 | 19,580 | 18,312 | 17,357 | 17,108 | 11,504 | 10,521 |
| ShareDL | 2.2 | 2.2 | 2.9 | 2.9 | 2.5 | 2.8 | 2.8 | 2.5 | 2.3 | 2.3 | 2.2 | 2.3 | 2.9 | 2.0 | 2.4 | 2.0 | 1.8 | 1.5 | 1.5 | 1.3 | 1.3 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-03 RV -25%, 2026-06 DL -26%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Hanzii - Từ Điển Trung Việt AI

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 15,918 | 26,003 | 23,847 | 20,045 | 24,447 | 27,814 | 22,214 | 17,790 | 25,609 | 21,443 | 20,392 | 19,547 | 17,674 | 16,441 | 26,253 | 22,095 | 18,419 | 21,105 | 23,892 | 23,416 | 26,334 |
| ShareRV | 2.4 | 3.8 | 3.5 | 3.0 | 3.6 | 4.3 | 3.2 | 2.5 | 3.8 | 3.1 | 2.7 | 2.9 | 2.4 | 1.9 | 3.0 | 2.7 | 2.2 | 2.5 | 3.0 | 3.0 | 3.3 |
| DL | 54,084 | 96,560 | 107,379 | 107,108 | 112,080 | 145,718 | 155,886 | 144,176 | 153,156 | 126,294 | 116,642 | 93,424 | 99,505 | 72,257 | 123,174 | 120,090 | 125,198 | 159,957 | 158,999 | 154,287 | 140,397 |
| ShareDL | 7.5 | 13.4 | 13.7 | 13.8 | 13.4 | 15.6 | 14.2 | 14.1 | 14.8 | 12.8 | 12.7 | 11.1 | 11.0 | 9.4 | 12.3 | 12.1 | 12.3 | 14.0 | 14.3 | 17.6 | 17.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-01 RV -27%, 2026-08 DL +28%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### ChineseSkill - Learn Chinese

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 38,840 | 29,844 | 28,812 | 28,080 | 28,541 | 22,276 | 25,014 | 23,946 | 27,051 | 25,485 | 22,745 | 21,945 | 30,572 | 31,577 | 20,533 | 13,218 | 13,284 | 14,084 | 12,200 | 12,514 | 9,714 |
| ShareRV | 5.8 | 4.4 | 4.3 | 4.2 | 4.2 | 3.4 | 3.6 | 3.4 | 4.0 | 3.7 | 3.0 | 3.3 | 4.1 | 3.6 | 2.3 | 1.6 | 1.6 | 1.7 | 1.5 | 1.6 | 1.2 |
| DL | 44,129 | 29,123 | 26,933 | 27,354 | 30,758 | 37,148 | 52,175 | 45,835 | 40,113 | 38,914 | 32,709 | 28,035 | 37,144 | 21,081 | 25,116 | 21,736 | 21,641 | 23,158 | 20,162 | 11,691 | 9,737 |
| ShareDL | 6.1 | 4.1 | 3.4 | 3.5 | 3.7 | 4.0 | 4.8 | 4.5 | 3.9 | 3.9 | 3.6 | 3.3 | 4.1 | 2.7 | 2.5 | 2.2 | 2.1 | 2.0 | 1.8 | 1.3 | 1.2 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2026-02 DL -28%, 2026-03 RV -46%, 2026-03 DL -31%, 2026-04 RV -53%, 2026-04 DL -31%, 2026-05 RV -35%, 2026-07 DL -26%, 2026-08 DL -37%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### HSK5 Learn Chinese Chinesimple

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 13,875 | 14,591 | 15,459 | 15,821 | 11,463 | 10,486 | 12,807 | 16,777 | 20,338 | 24,031 | 27,759 | 28,441 | 28,107 | 23,827 | 24,128 | 14,993 | 12,119 | 16,577 | 12,986 | 9,202 | 6,651 |
| ShareRV | 2.1 | 2.1 | 2.3 | 2.4 | 1.7 | 1.6 | 1.9 | 2.4 | 3.0 | 3.5 | 3.6 | 4.3 | 3.8 | 2.7 | 2.8 | 1.8 | 1.4 | 2.0 | 1.6 | 1.2 | 0.8 |
| DL | 49,098 | 44,260 | 60,210 | 63,436 | 55,352 | 83,257 | 91,771 | 77,930 | 78,154 | 99,138 | 75,223 | 72,092 | 76,310 | 48,681 | 55,117 | 42,329 | 40,974 | 50,160 | 39,039 | 25,158 | 21,378 |
| ShareDL | 6.8 | 6.2 | 7.7 | 8.2 | 6.6 | 8.9 | 8.4 | 7.6 | 7.6 | 10.0 | 8.2 | 8.6 | 8.4 | 6.3 | 5.5 | 4.3 | 4.0 | 4.4 | 3.5 | 2.9 | 2.6 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-05 RV -27%, 2025-08 RV +55%, 2025-09 RV +66%, 2025-10 RV +48%, 2025-11 RV +34%, 2026-02 RV -30%, 2026-02 DL -29%, 2026-03 RV -36%, 2026-03 DL -37%, 2026-04 RV -47%, 2026-04 DL -39%, 2026-05 RV -30%, 2026-08 RV -40%, 2026-08 DL -31%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Laoshi: Learn Chinese & HSK

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 2,001 | 2,651 | 3,303 | 3,952 | 4,942 | 4,736 | 5,323 | 6,226 | 4,834 | 5,157 | 5,266 | 8,315 | 11,064 | 10,807 | 15,772 | 14,417 | 11,547 | 15,166 | 16,111 | 14,092 | 17,958 |
| ShareRV | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.7 | 0.8 | 0.9 | 0.7 | 0.7 | 0.7 | 1.3 | 1.5 | 1.2 | 1.8 | 1.7 | 1.4 | 1.8 | 2.0 | 1.8 | 2.3 |
| DL | 2,188 | 4,811 | 3,581 | 5,000 | 3,548 | 4,080 | 4,159 | 4,814 | 6,450 | 7,449 | 6,765 | 7,479 | 9,031 | 7,133 | 17,692 | 16,067 | 13,595 | 14,937 | 14,953 | 11,642 | 16,700 |
| ShareDL | 0.3 | 0.7 | 0.5 | 0.6 | 0.4 | 0.4 | 0.4 | 0.5 | 0.6 | 0.8 | 0.7 | 0.9 | 1.0 | 0.9 | 1.8 | 1.6 | 1.3 | 1.3 | 1.3 | 1.3 | 2.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 RV +70%, 2025-05 RV +49%, 2025-05 DL -27%, 2025-08 DL +33%, 2025-09 DL +61%, 2025-10 DL +51%, 2025-11 DL +32%, 2025-12 RV +92%, 2025-12 DL +34%, 2026-01 RV +51%, 2026-02 RV +32%, 2026-02 DL +54%, 2026-03 RV +34%, 2026-03 DL +81%, 2026-08 DL +26%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Chineasy: Learn Chinese easily

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 20,939 | 19,158 | 20,434 | 21,731 | 18,174 | 18,762 | 18,953 | 20,269 | 24,946 | 20,621 | 17,520 | 19,297 | 21,606 | 19,615 | 15,571 | 10,136 | 12,757 | 10,748 | 8,598 | 4,983 | 4,260 |
| ShareRV | 3.1 | 2.8 | 3.0 | 3.3 | 2.7 | 2.9 | 2.7 | 2.9 | 3.7 | 3.0 | 2.3 | 2.9 | 2.9 | 2.2 | 1.8 | 1.2 | 1.5 | 1.3 | 1.1 | 0.6 | 0.5 |
| DL | 6,101 | 1,443 | 1,400 | 1,480 | 2,356 | 1,878 | 3,145 | 2,617 | 3,379 | 3,455 | 2,956 | 2,314 | 2,523 | 2,370 | 2,831 | 1,987 | 1,448 | 1,484 | 993 | 319 | 174 |
| ShareDL | 0.8 | 0.2 | 0.2 | 0.2 | 0.3 | 0.2 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.2 | 0.1 | 0.1 | 0.1 | 0.0 | 0.0 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 DL -42%, 2025-05 DL +27%, 2025-09 DL +36%, 2026-02 RV -26%, 2026-03 RV -44%, 2026-04 RV -41%, 2026-04 DL -41%, 2026-05 DL -48%, 2026-06 DL -47%, 2026-07 RV -36%, 2026-07 DL -60%, 2026-08 RV -54%, 2026-08 DL -76%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### Học & Luyện thi HSK: Migii HSK

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 1,656 | 2,138 | 1,967 | 3,033 | 3,238 | 2,465 | 1,864 | 1,989 | 2,095 | 3,535 | 3,406 | 3,029 | 2,385 | 1,843 | 1,851 | 1,298 | 958 | 1,432 | 1,688 | 1,149 | 1,393 |
| ShareRV | 0.2 | 0.3 | 0.3 | 0.5 | 0.5 | 0.4 | 0.3 | 0.3 | 0.3 | 0.5 | 0.4 | 0.5 | 0.3 | 0.2 | 0.2 | 0.2 | 0.1 | 0.2 | 0.2 | 0.1 | 0.2 |
| DL | 13,090 | 23,047 | 21,443 | 23,802 | 24,583 | 21,496 | 20,809 | 18,535 | 21,688 | 17,023 | 16,725 | 17,045 | 13,090 | 16,650 | 24,256 | 25,627 | 22,249 | 25,032 | 26,175 | 29,397 | 22,975 |
| ShareDL | 1.8 | 3.2 | 2.7 | 3.1 | 2.9 | 2.3 | 1.9 | 1.8 | 2.1 | 1.7 | 1.8 | 2.0 | 1.4 | 2.2 | 2.4 | 2.6 | 2.2 | 2.2 | 2.4 | 3.4 | 2.8 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-04 RV +66%, 2025-06 DL -28%, 2025-07 RV -37%, 2025-07 DL -33%, 2025-09 RV +32%, 2025-10 RV +67%, 2026-01 RV -44%, 2026-02 RV -49%, 2026-02 DL +30%, 2026-03 RV -44%, 2026-03 DL +33%, 2026-04 RV -45%, 2026-05 RV -26%, 2026-08 DL +37%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

### HeyChina: Học tiếng Trung

| Tháng | 25-01 | 25-02 | 25-03 | 25-04 | 25-05 | 25-06 | 25-07 | 25-08 | 25-09 | 25-10 | 25-11 | 25-12 | 26-01 | 26-02 | 26-03 | 26-04 | 26-05 | 26-06 | 26-07 | 26-08 | 26-09 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RV$ | 2,040 | 1,526 | 2,349 | 1,899 | 1,827 | 2,249 | 2,418 | 1,785 | 1,899 | 1,564 | 1,035 | 1,347 | 1,505 | 1,098 | 1,584 | 1,550 | 1,063 | 1,017 | 1,320 | 921 | 1,265 |
| ShareRV | 0.3 | 0.2 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.2 | 0.1 | 0.2 | 0.2 | 0.1 | 0.2 | 0.2 | 0.1 | 0.1 | 0.2 | 0.1 | 0.2 |
| DL | 25,409 | 40,345 | 45,687 | 43,814 | 42,236 | 53,298 | 58,288 | 46,182 | 53,152 | 35,520 | 29,566 | 21,323 | 19,149 | 13,143 | 25,270 | 24,701 | 27,056 | 37,613 | 35,822 | 23,461 | 19,160 |
| ShareDL | 3.5 | 5.6 | 5.8 | 5.7 | 5.1 | 5.7 | 5.3 | 4.5 | 5.2 | 3.6 | 3.2 | 2.5 | 2.1 | 1.7 | 2.5 | 2.5 | 2.7 | 3.3 | 3.2 | 2.7 | 2.3 |

Điểm gãy share (≥25% so TB 3 tháng trước): 2025-10 RV -38%, 2025-10 DL -32%, 2025-11 RV -33%, 2025-11 DL -35%, 2025-12 DL -42%, 2026-01 DL -39%, 2026-05 DL +33%, 2026-06 DL +27%

Update: 0 lần đổi version (đã gộp trùng), 0 bản chỉ fix/không ghi chú; 0 đổi tên/subtitle; 0 thay đổi top IAP; 0 event mới

| Ngày | Loại | Nội dung | Lift ShareRV | Lift ShareDL | Bền (M+3 RV/DL) |
|---|---|---|---|---|---|

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[Data_review_2026/03-Thi-truong/2026-10-08-appstore-version-history-top10-bo-sung-converted.md]] — Version history App Store bổ sung
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-download-revenue-converted.md]] — Download/revenue Sensor Tower
- [[Data_review_2026/03-Thi-truong/Sensor Tower/2026-10-07-sensortower-retention-converted.md]] — Retention Sensor Tower
- [[reports/yearly/2026-product.md]] — Review Product 2026
- [[reports/yearly/2026-bo-thi-truong-thi-phan-migii-jlpt-topik-hsk.md]] — Thị trường & thị phần Migii 9T/2026
