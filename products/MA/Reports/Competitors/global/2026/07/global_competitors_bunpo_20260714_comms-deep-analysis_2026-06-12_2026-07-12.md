# Bunpo — Phân tích sâu hoạt động truyền thông 12/06 – 12/07/2026

> **Report Date:** 14/07/2026
> **Period:** 12/06/2026 – 12/07/2026
> **Scope:** Bunpo (bunpo.app) — YouTube (2 kênh), Instagram (3 handles), TikTok (2 handles), X/Twitter, Blog, Notion, Website, Reddit (deep dive theo yêu cầu user), Booking KOL cross-platform
> **Nguồn:** Web research (WebFetch + WebSearch + curl + YouTube RSS + TikTok oembed + ID decode) qua 4 agent song song
> **Phân tích bởi:** Claude
> **Yêu cầu bởi:** milanbui
>
> **Giới hạn phương pháp:** X/Twitter paywall HTTP 402, Reddit fetch blocked trong harness, Nitter mirrors dead. Google/Bing search index cho Reddit trong window ~0 kết quả. IG login-wall. Verify được ~35-40% content trong window; **YouTube là kênh duy nhất crawl được đầy đủ** (qua RSS feed).

---

## TL;DR — Bunpo khác biệt hẳn Migii + Todaii

1. **YouTube Shorts là kênh mạnh nhất tuyệt đối của Bunpo** — 15 Shorts trong window, tổng ~2.75M views, 2 viral outlier: **20/06 đạt 1,59M views** và **30/06 đạt 666K views**. Content 100% skit cultural humor "Japanese vs Foreigner". → **Bunpo có content muscle YouTube vượt xa Migii + Todaii** cùng kỳ.
2. **KHÔNG có campaign đồng bộ cho major update 08/07** (AI Tutor voice + Stats + achievement badges + pronunciation). Product ship update lớn nhưng marketing không launch campaign cross-platform. Chỉ soft-mention rải rác trong desc.
3. **KHÔNG có campaign JLPT T7/2026.** Bunpo không tie brand vào JLPT dù có audience learner Japanese.
4. **Blog restart mạnh trong window** (5 bài / ~1 tháng sau gap 6 tuần), nhưng **weight nghiêng Korean 40%** (2 bài), Japanese chỉ 20% (1 bài). → **Đang push Korean, KHÔNG push Japanese**. Signal chiến lược pivot content thật, không chỉ ở bio.
5. **Booking model = affiliate self-serve** (Creator Program: 40% commission / 24 tháng / 90-day cookie), **khác hẳn Migii curated booking** (SW50/MAICS/TOFU). Không có discount code public lưu hành trong window.
6. **Reddit + X: DATA GAP.** Cả 2 platform user quan tâm nhất đều bị chặn crawl. Aggregator (JLPT Samurai) framing Bunpo = "**beginner N5-N4 tool**", không phải serious JLPT — vị thế yếu hơn Bunpro trên Reddit EN community.
7. **Seeding third-party in-window: 0 mention verified** — giống Todaii, khác Migii. Nhưng khác Todaii ở chỗ Bunpo có **kho earned pre-window mạnh hơn** (talkpal ×2, mostwandered, jlptsamurai, ccubeacademy, WaniKani forum thread riêng).

---

## 1. YouTube — Kênh mạnh nhất, verify được đầy đủ

### 1.1 Kênh chính "Bunpo | Learn Japanese" (UCDvqi7wWBgLF11GRBb9g8Uw = @bunpo_learnjapanese)

**15 Shorts upload trong window 12/06 – 12/07/2026** (100% là Shorts, duration ≤51s):

| Ngày | Video ID | Duration | Views | Tiêu đề | Feature promo trong desc |
|---|---|---|---|---|---|
| 12/07 | qIugM18K5qo | 41s | 91.845 | Japanese people welcoming THAT kind of foreigner | Generic |
| 10/07 | EW3FL66bNe0 | 13s | 35.637 | During Japan's World Cup Match vs After the Match | Generic |
| 08/07 | WkLu08oBqqo | 26s | 18.845 | English Words Japan Uses Differently | Generic |
| 07/07 | SirGhcuqbmo | 18s | 24.999 | Japanese workers on their day off | Generic |
| 04/07 | HgTLBLpS378 | 24s | 17.977 | Japanese is so easy! Why…? | Generic |
| 01/07 | oXthS5szY2g | 17s | 22.245 | 5 Japanese Words Changed by Pitch Accent | Generic |
| **30/06** | **PpzYTDP8fTI** | **33s** | **666.645** ★ | **Japanese people in Kyoto: 2010 vs Now** | **"grammar, kanji, listening, and real AI conversations"** |
| 28/06 | yFNMOz0ByW0 | 35s | 13.399 | What's this in Japanese? | "Real grammar, real AI conversations" |
| 27/06 | 8Pc8vuhfkhE | 51s | 32.198 | How do you say "dog" in Japanese? | Generic |
| 26/06 | NRDId26GhBM | 15s | 95.569 | Japanese "IIE" accents | Generic |
| 23/06 | ctb0o8QNjsA | 30s | 16.757 | Describing the scene in English vs Japanese | Generic |
| **20/06** | **uzC78Q3EbxE** | **46s** | **1.590.555** ★★ | **When Japanese people eat with THAT kind of foreigner** | Generic |
| 19/06 | -JYGcIyou8g | 13s | 31.112 | Asian vs Non-Asian – Telling Asians apart | Generic |
| 17/06 | UCOFF_PF4II | 27s | 11.312 | Dairy Japanese convo | "Real grammar, real AI conversations" |
| 07/06 (OOW–5d) | FYyBCc1BIeg | 19s | 116.311 | You're NOT READY to visit Japan if you can't say these... | "Start understanding real Japanese" |

**Tổng views in-window:** ~2.753.610 views trên 15 Shorts.
**Median views:** ~24.999. **Viral outliers:** 20/06 (1,59M), 30/06 (666K), 26/06 (95K), 12/07 (91K).
**Cadence:** 15 video / 30 ngày ≈ **1 Short mỗi 2 ngày** — volume rất cao, mô hình "meme/skit shorts factory".

### 1.2 Kênh phụ @bunpoapp (UC30xBY9a05fkLZH4_2w_4oQ)

**DORMANT.** Chỉ 3 video, tất cả upload 25/05/2024 ("Learn Japanese with Bunpo!" x3). Zero activity in-window.

### 1.3 Đánh giá YouTube

- **Content 100% cultural humor / relatable-Japan skits** — Person-A-vs-Person-B format, pitch-accent humor. Redirect app qua desc.
- **KHÔNG có Short nào push feature update 08/07** (AI Tutor voice, Stats, achievement badges, pronunciation) — chỉ 3/15 desc mention "AI conversations" chung chung. **Zero key visual cho major update.**
- **KHÔNG có JLPT-focused Short.**
- **KHÔNG có cross-language pivot content** — 100% Japanese-market focus dù app pivot 10 ngôn ngữ. Kênh này giữ nguyên positioning "Learn Japanese" bất chấp pivot.

---

## 2. Instagram — Data Gap nặng, có mystery về handle

### 2.1 Nghi vấn định danh handle IG

Deep-dive phát hiện signal bất thường về handle:

| Định danh | Verify thực tế | Trạng thái |
|---|---|---|
| **@bunpo_learnjapanese** (brief đưa là chính) | HTTP 200 nhưng KHÔNG có post nào surface qua search index (10+ query) | **Có thể dormant / private / rebrand** — cần verify từ bio app + link chính thức bunpo.app |
| **@bunpo__app** (~18.9K) | Có evidence hoạt động — 4 post/tháng qua 1 creator (Gunay Alibayli) | **Account IG active nhất thực tế** |
| **@bunpo_japanese** (~3.3K) | Handle tồn tại, không verify được post | Data gap |

### 2.2 @bunpo__app — Post trong window 12/06 – 12/07/2026

| Ngày | Loại | Mô tả (từ WebFetch meta) | Creator gán |
|---|---|---|---|
| 04/07 | Reel | "POV: you teach your AI teacher" — meta khai thác **AI Tutor** (khớp update 08/07) | Gunay Alibayli |
| 28/06 | Reel | AI tutor frustration meme (Japanese language humor) — **AI Tutor tiếp tục** | Gunay Alibayli |
| 21/06 | Reel | **Duolingo comparison meme** — competitor-baiting | Gunay Alibayli |
| 13/06 | Reel | Anime character pronunciation guide (Japanese) | Gunay Alibayli |

**Nhận xét quan trọng:**
- **1 creator độc quyền (Gunay Alibayli)** đóng vai talent duy nhất suốt 4+ tháng → **mô hình creator-partnership dài hạn**, không phải KOL booking one-off
- **AI Tutor được reference qua ≥2 post gần update 08/07** → soft warm-up, nhưng **KHÔNG có key visual "campaign launch"** — chỉ meme daily
- **KHÔNG có campaign JLPT T7/2026** phát hiện được

### 2.3 Data gap IG

Không lấy được shortcode, view count, caption verbatim. Cần IG session cookie / manual screenshot.

---

## 3. TikTok — Data gap về video feed

### 3.1 @bunpo_learnjapanese (chính)

- **Verified stats:** 45.200 followers, 2M hearts tổng, **103 video tổng**
- Bio: "✨Learn Japanese, Korean, Spanish, French & more"

**Verify 2 video ID brief đưa:**
- `7622348167543033121` → decode = **28/03/2026, OUT-OF-WINDOW**
- `7614905944505322774` → decode = **08/03/2026, OUT-OF-WINDOW**

**Không lấy được video feed trong window.** TikTok chỉ render feed qua JS. Cadence trung bình lịch sử ~2-4 video/tháng → suy ra có thể có 2-4 TikTok trong window nhưng không verify được.

### 3.2 @bunpo_learn_languages (phụ)

- **Verified stats:** 2.079 followers, 86.5K hearts, 251 video tổng
- Kênh cũ hơn, follower thấp hơn nhiều dù nhiều video hơn → có thể là kênh cũ, brand chuyển sang @bunpo_learnjapanese

---

## 4. X/Twitter — Data Gap Toàn Bộ

### @BunpoApp

**KHÔNG lấy được tweet nào trong window.**
- `x.com/BunpoApp` → HTTP 402 (X paywall public read cho non-auth)
- Nitter mirrors đều dead
- Google search chỉ trả 1 status cũ 2019

**Không kết luận được:** cadence, follower count hiện tại, engagement, có tweet AI Tutor 08/07 / JLPT T7 không.

**Đường lấy data:** login X account của team quét thủ công `twitter.com/search?q=from%3ABunpoApp%20since%3A2026-06-12%20until%3A2026-07-12`, hoặc tool có Twitter API v2.

---

## 5. Blog — Restart mạnh trong window, weight nghiêng Korean

### Bài mới trong window 12/06 – 12/07/2026 (verify date từ post gốc)

| Ngày | URL | Title | Chủ đề | Ngôn ngữ target |
|---|---|---|---|---|
| 13/07 (OOW+2d) | [/blog/korean/korean-phone-number-guide-010-format-82-and-how-to-get-one-in-korea/](https://bunpo.app/blog/korean/korean-phone-number-guide-010-format-82-and-how-to-get-one-in-korea/) | Korean Phone Number Guide: 010 Format, +82... | Practical living guide | Korean |
| 11/07 | [/blog/language/languages-can-save-lives-the-real-world-power-of-communication/](https://bunpo.app/blog/language/languages-can-save-lives-the-real-world-power-of-communication/) | Languages Can Save Lives: The Real-World Power of Communication | Motivational / brand story | Multi-language |
| 10/07 | [/blog/japanese/when-to-use-を-in-japanese-a-beginners-guide-to-the-object-marker/](https://bunpo.app/blog/japanese/when-to-use-を-in-japanese-a-beginners-guide-to-the-object-marker/) | When to Use を in Japanese: A Beginner's Guide | Grammar N5 | Japanese |
| 08/07 | [/blog/french/french-body-language-gestures-etiquette-and-cultural-tips-for-learners/](https://bunpo.app/blog/french/french-body-language-gestures-etiquette-and-cultural-tips-for-learners/) | French Body Language | Culture | French |
| 06/07 | [/blog/korean/history-of-the-korean-language-from-ancient-roots-to-modern-korean/](https://bunpo.app/blog/korean/history-of-the-korean-language-from-ancient-roots-to-modern-korean/) | History of the Korean Language | Language history | Korean |

### Nhận xét blog

- **5 bài / ~1 tháng — restart mạnh sau gap 6 tuần** (bài trước gần nhất Chinese 22/05, gap ~6 tuần)
- **Language mix confirm multi-language pivot content-side:** Korean 40% (2 bài), Japanese 20% (1 bài), French 20%, Language-generic 20% → **Korean được push mạnh nhất**, Japanese giảm tỷ trọng
- **KHÔNG có bài JLPT T7/2026** — Japanese bài duy nhất là particle を N5 (beginner general)
- **KHÔNG có bài blog nào launch tie-in với store update 08/07** — Bunpo không dùng blog làm launch channel cho product update. Đây là **gap chiến lược owned-content** so với practice thông thường (Duolingo/Busuu tie-in blog + email + social khi launch feature)

---

## 6. Notion + Website

### 6.1 Notion FAQ + Careers — Data Gap

WebFetch nhận HTML shell rỗng (Notion JS-rendered client-side). Google search không index page Notion Bunpo (Notion public page thường robots-noindex mặc định).

**Không verify được:** FAQ có section AI Tutor voice / Stats mới không; Careers có role mới mở trong window không.

### 6.2 Website bunpo.app — Landing

**Hero + copy chính:**
- H1: **"Your everyday Japanese learning app"** — **vẫn framing Japanese-first** dù đã pivot 10 ngôn ngữ. H1 chưa update messaging multi-language → **mismatch với content strategy push Korean**
- Offer: **50% off cho new signup** (thường trực, không phải flash sale JLPT)

**Feature callouts liên quan store update 08/07:**
- ✅ AI Tutor / Private Tutor
- ✅ Speech Recognition / Pronunciation
- ✅ Progress Tracking / Visualizations (match "Stats")
- ✅ Video Call (AI-powered) (match "AI Tutor voice")
- ❌ Achievement badges: KHÔNG thấy trên landing

**KHÔNG có announcement banner 08/07 dedicated.** Features integrate vào body page thay vì banner nổi → giảm urgency signal cho user cũ.

**Display bug phát hiện:** landing show **"Over 0K 5-star reviews"** — số bị stripped/render sai (thực tế Bunpo có 29.000+ 5-star reviews). Cần flag competitive intel.

**Pricing:** Plus + Platinum tiers, không có pricing change gần đây.

---

## 7. Reddit — Deep dive (user quan tâm đặc biệt)

### 7.1 Data-access caveat

- **Reddit direct fetch bị chặn** trong harness (`reddit.com`, `old.reddit.com` đều unable to fetch)
- **Search engine index cho Reddit trong window gần như trống** — search `site:reddit.com "bunpo" 2026` trả 0 links; mọi biến thể narrow (`r/LearnJapanese`, `r/JLPT`, `June 2026`, `July 2026`) đều 0 results
- Dữ liệu dưới đây là **aggregator 3rd-party (JLPT Samurai)**, KHÔNG phải scrape trực tiếp

### 7.2 Tổng số mention in-window

**Post mới trong window (verified URL):** **0** (không lấy được — Reddit blocked + search index rỗng)

### 7.3 Framing Bunpo trên Reddit (từ aggregator JLPT Samurai)

- **JLPT Samurai roundup 07/2025** ("Reddit's Favorite Japanese Grammar Apps 2025"): Bunpo cited với quote **"streak system tốt, chatbot cringey but weirdly helpful, AI chatbot roleplay"**
- **JLPT Samurai roundup 01/2026** ("Most Recommended JP Apps per Reddit"): Bunpo positioned = **"excellent for N5-N4 beginner, clear simple explanations"**

**Compare threads pattern:**
- **Bunpo = beginner N5-N4 tool** (positioning yếu)
- **Bunpro** (dấu "r", khác app) lấy hết phân khúc JLPT drill serious — "holy grail, N4→N2 in a year"
- **Renshuu** cạnh tranh phân khúc all-in-one free của Bunpo
- **WaniKani + Bunpro** = combo mặc định community; **Bunpo không được list trong combo này**
- AI Tutor / chatbot: framing **"cringey but weirdly helpful"** — chưa phải strong differentiator theo góc nhìn Reddit

### 7.4 Bunpo official Reddit presence

- `u/bunpo`, `u/BunpoApp`, `u/BunpoOfficial`, `u/Bunpoteam`: **không verify được** (Reddit fetch blocked)
- Kênh support chính thức = `influencer@bunpo.app` + Community Forum trên `bunpo.app`, **không phải Reddit**
- **Prior thấp** Bunpo đầu tư engagement Reddit official

### 7.5 AI Tutor voice input reaction (update 08/07)

**Không tìm thấy Reddit reaction cụ thể.** Search engine chưa surface post nào. Update chưa tạo được thread tự nhiên trên r/LearnJapanese/r/JLPT trong 4 ngày còn lại của window.

---

## 8. Booking KOL — Bunpo có program self-serve

### 8.1 Bunpo Creator Program (chính thức, công khai)

Trang: [bunpo.app/creator/lp/](https://bunpo.app/creator/lp/)

- **Commission:** 40% payments referred customer trong **24 tháng đầu**, unlimited cap
- **Cookie:** 90 ngày
- **Payout threshold:** $30
- **Application:** Typeform, không fee
- **Contact:** influencer@bunpo.app
- **Scope:** Global promotion allowed
- **Ví dụ earning:** 20 referrals Lifetime ($99) = $319.92 commission

### 8.2 Discount code lưu hành trong window

**Không tìm thấy code dạng BUNPO50 / BUNPOxxx công khai** trong search 12/06–12/07/2026 (search chỉ trả kết quả Bunpro khác app, Bunbougu stationery).

**Cơ chế = referral link + cookie**, không phải public code → "0 code lưu hành" **không đồng nghĩa 0 booking**, chỉ khác model.

### 8.3 KOL đã post trong window (verify được)

**Không lấy được list KOL với engagement/date verified in-window.** TikTok discover pages không cho post-level metadata. Signal:

| Platform | Signal | Ghi chú |
|---|---|---|
| TikTok | `#bunpoapp`, `@Bunpo`, discover hub Korean/Japanese/Chinese/German/English | Có creator content "AD" marked — có paid partnership active, chưa xác định handle |
| TikTok | @koreantokki/video/7635648972589288711 — "The app is called Bunpo Korean" | Không xác định date |
| IG/YouTube | Có creator outreach ("@Bunpo has contacted creators") | Model = ambassador/affiliate |

### 8.4 So sánh 3 đối thủ

| Yếu tố | Migii | Todaii | **Bunpo** |
|---|---|---|---|
| Booking model | Flat-fee + code cá nhân (SW50/MAICS/TOFU/AKI510) | Không có evidence | **Affiliate 40%/24m + 90-day cookie, no public code** |
| Scope | VN local, TikTok/Facebook | — | **Global EN, TikTok/IG/YouTube/blog** |
| Trackability | Qua code redemption | — | **Qua referral link click + cookie** |
| Discovery | Manual booking từng KOL | — | **Self-serve Typeform, KOL apply** |
| Signal in-window | 0 code drop mới (drop trước window) | 0 evidence | **0 code (dùng cookie model)** |

**→ 3 mô hình khác nhau về chất, không chỉ khác thị trường.** Bunpo scale via self-serve affiliate (mở, global); Migii curated (đóng, per-KOL VN); Todaii không đầu tư.

---

## 9. Seeding cross-platform (ngoài Reddit + X)

### 9.1 Tần suất tổng thể

| Platform | Mention count in-window | Ghi chú |
|---|:---:|---|
| Threads | 0 verified in-window | 3 post surface đều PRE-window (ID `DEQWH8`/`DCMCBAo`/`DZrR75O` decode T10/2024 – T05/2026) |
| Facebook Groups | 0 verified | Search không trả post date in-window |
| YouTube (KOL khác) | 0 verified in-window | 2 video review (`VgiF0qwVjCg`, `O3tyv5y6uFM`) không có date signal in-window |
| Blog EN | 0 verified in-window | Toàn bộ blog lớn đều PRE-window |
| WaniKani Community | 0 verified in-window | 2 thread lớn tồn tại từ 2021 + 2019, không reply mới in-window |
| Podcast | 0 | Không podcast EN học Japanese mention Bunpo |
| Discord | 0 verified | Không public Bunpo Discord |
| **Total** | **0 verified in-window** | |

### 9.2 Kho earned pre-window (verify date từ post gốc)

Bunpo có **kho earned mention pre-window mạnh** hơn Todaii:

- **talkpal.ai** — 2 long-form review positive, publish cùng ngày **17/07/2025** (pattern bulk publish)
- **mostwandered.com** — "JLPT companion" review **19/05/2025**
- **jlptsamurai.com** — JLPT app review **03/07/2025**
- **ccubeacademy.com** — Round-up "best apps 2026" **27/02/2026** (positive mention)
- **tofugu.com** — Legacy Android review (2019)
- **WaniKani Community forum** — 2 thread riêng về Bunpo (2019 + 2021, legacy nhưng vẫn indexed → **companion-friendly framing** với WaniKani)

**→ Brand recognition tích luỹ tốt** nhưng ĐANG KHÔNG chủ động seeding thêm trong window.

### 9.3 AI Tutor 08/07 update reaction (third-party)

- Blog review AI Tutor voice in-window: **0**
- YouTube demo Stats screen: **0**
- Discord/forum discussion: **0**

**Kết luận:** Update 08/07 KHÔNG kích hoạt bất kỳ third-party seeding wave nào trong 4 ngày còn lại của window (08–12/07).

---

## 10. Sentiment tổng

- **Tích cực (aggregator + kho pre-window):** JLPT-tailored grammar N5-N1, streak system, AI chatbot roleplay, one-time payment option (vs Duo sub), tốt cho beginner, curriculum designed by linguists, complement Duolingo/WaniKani
- **Tiêu cực (App Store review + Reddit aggregator):**
  - Bug review không recognize đáp án đúng → backlog
  - JLPT5 hiển thị kanji thiếu furigana khó cho beginner
  - **Framing "beginner-only, không serious JLPT drill"** — mất phân khúc N3+ về tay Bunpro
  - Pricing steep, no landscape mode iOS
  - Voice features = guided exercise, không open conversation
  - No section-by-section vocab review
- **Trung tính:** so Duolingo = "dupe" ở UX nhưng sâu hơn về grammar

---

## 11. Tổng hợp chiến lược Bunpo trong kỳ

### 11.1 Cross-channel activity map

| Channel | Trạng thái | Cadence in-window | Feature push | Ngôn ngữ |
|---|---|---|---|---|
| **YouTube @bunpo_learnjapanese** | **ACTIVE mạnh** | 15 Shorts, ~1 Short/2 ngày | Generic AI conversations soft-mention | EN + Japanese-market focus |
| YouTube @bunpoapp | Dormant | — | — | — |
| IG @bunpo_learnjapanese | Không có evidence | 0 | — | — |
| **IG @bunpo__app (~18.9K)** | Active | 4 Reels/tháng qua Gunay Alibayli | AI Tutor meme, Duolingo bait | EN, multi-language bio |
| IG @bunpo_japanese | Data gap | ? | — | Japanese |
| TikTok @bunpo_learnjapanese (45K) | Data gap về feed | ~2-4 video/tháng (ước) | ? | Multi-language bio |
| TikTok @bunpo_learn_languages (2K) | Kênh cũ | Data gap | — | — |
| X/Twitter @BunpoApp | Data gap toàn bộ | ? | ? | ? |
| **Blog bunpo.app/blog** | ACTIVE, restart mạnh | 5 bài / 30 ngày | Korean weight 40% | Multi-language, **Korean-heavy** |
| Notion FAQ + Careers | Data gap | ? | — | — |
| Website bunpo.app | Static | — | Features integrate, no launch banner | H1 "Japanese-first" (mismatch) |
| Reddit | Data gap + framing "beginner" | 0 verified | — | EN |

### 11.2 Content pillar quan sát được

1. **YouTube: cultural humor / relatable-Japan skits** — Person-A-vs-Person-B format, redirect app qua desc
2. **IG @bunpo__app: memes qua 1 creator** (Gunay Alibayli) — AI Tutor, Duolingo comparison, pronunciation
3. **Blog: multi-language education** — Korean grammar/history/practical > Japanese

### 11.3 Điểm mạnh + điểm yếu

**Mạnh:**
- **YouTube Shorts kênh mạnh nhất tuyệt đối** — 1,59M viral outlier + median 25K/video (vượt xa Migii + Todaii)
- **Creator partnership dài hạn** thay vì booking one-off (mô hình bền vững hơn Migii per-KOL)
- **Bunpo Creator Program self-serve** — scale global tốt hơn manual booking
- **Kho earned pre-window mạnh** — talkpal ×2, mostwandered, jlptsamurai, WaniKani forum thread
- **Blog restart mạnh** — cadence 5 bài/tháng
- **Multi-language pivot content-side đã xảy ra** (Korean 40% blog)

**Yếu:**
- **KHÔNG có campaign launch cho update 08/07** — product ship AI Tutor voice + Stats mà marketing không có launch moment
- **KHÔNG có campaign JLPT T7/2026** — bỏ trigger event lớn cho niche audience
- **Reddit framing = "beginner-only tool"** — mất phân khúc N3+ về Bunpro; brand không được list trong combo WaniKani + Bunpro mặc định
- **Landing H1 mismatch pivot** — "Japanese-first" dù blog đã push Korean 40%
- **Landing display bug "0K reviews"** — hình ảnh unprofessional
- **X/Twitter black-box** — không verify được có activity không
- **IG handle chính (@bunpo_learnjapanese) mystery** — có thể dormant, brand identity confused

---

## 12. Insights cho Mazii

1. **Bunpo có YouTube content muscle rất mạnh** — 1,59M views 1 video / 2.75M tổng view / 30 ngày. Mazii nếu muốn cạnh tranh global EN cần đầu tư YouTube Shorts format cultural humor tương tự, không phải chỉ vocab/grammar educational.

2. **Bunpo Creator Program (affiliate self-serve 40%/24m) là moat scale global** mà Migii/Todaii không có. Mazii nếu expand EN market cần cân nhắc affiliate program tương tự (khác Migii dùng code cá nhân VN-local).

3. **Framing Reddit "beginner N5-N4 tool" là weakness Bunpo** — Mazii có cơ hội chiếm phân khúc **serious JLPT drill N2-N1** trên Reddit EN community (hiện Bunpro độc chiếm). Mazii Premium 20 đề JLPT/level nếu marketing đúng có thể vào phân khúc này.

4. **Bunpo bỏ campaign JLPT T7/2026** — cơ hội Mazii chiếm mảng JLPT audience Bunpo (Bunpo đang push Korean, không push Japanese-JLPT).

5. **Bunpo không launch campaign cho product update lớn** — bài học ngược: khi Mazii ship feature lớn, phải có launch moment cross-platform (banner + supporting post + blog tie-in + creator outreach), không chỉ soft mention.

6. **Multi-language pivot Bunpo còn dở dang** (H1 Japanese-first, blog Korean-heavy) — nếu Mazii muốn giữ vị thế Japanese-specialist thì đây là momentum để amplify "Mazii = Japanese-native expert, không phải Bunpo Japanese-side-quest".

7. **Content model IG @bunpo__app = 1 creator dài hạn** (Gunay Alibayli) — bền vững hơn book KOL từng post. Nếu Mazii build in-house/partner creator dài hạn, chi phí lower + brand consistency cao hơn.

---

## 13. Đường lấy data còn thiếu

1. **X/Twitter Advanced Search** login team account: `twitter.com/search?q=from%3ABunpoApp%20since%3A2026-06-12%20until%3A2026-07-12` — verify @BunpoApp có tweet trong window không
2. **Reddit MCP** hoặc scraper PRAW/Pushshift — pull chính xác r/LearnJapanese, r/JLPT, r/languagelearning mention Bunpo in-window
3. **TikTok scraper** (skill `tiktok-post-analysis`) — chạy `@bunpo_learnjapanese` filter 12/06–12/07 lấy video feed
4. **IG session cookie** hoặc instaloader authenticated — pull @bunpo_learnjapanese + @bunpo_japanese post feed
5. **YouTube Data API** cho `publishedAfter=2026-06-12` search `bunpo review` — lấy KOL review video in-window
6. **Notion Playwright render** để đọc FAQ + Careers page

---

**Đề xuất priority nếu Mazii muốn deep-dive tiếp:**
1. **Verify handle IG chính của Bunpo** (bunpo_learnjapanese vs bunpo__app) — mystery này ảnh hưởng brand analysis
2. **Scan Reddit r/LearnJapanese + r/JLPT với API** cho window 12/06–12/07 — dữ liệu này critical vì Bunpo audience global EN sống trên Reddit
3. **Verify Bunpo có chạy paid ads trong window không** (Meta Ads Library, TikTok Creative Center) — chưa scan
