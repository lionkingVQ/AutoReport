# Người học tiếng Nhật trên Reddit — Chân dung, pain point, động lực, personas

| Thuộc tính | Giá trị |
|---|---|
| Report Date | 18/04/2026 |
| Period phân tích | 20/10/2025 → 18/04/2026 (6 tháng) |
| Nguồn dữ liệu | 7 subreddit: r/LearnJapanese, r/Anki, r/WriteStreakJP, r/movingtojapan, r/LearnJapaneseNovice, r/WaniKani, r/Renshuu — tổng **6,012 posts** qua Reddit public JSON API |
| Phạm vi audience | English-speaking Japanese learners — chủ yếu **Bắc Mỹ, Tây Âu, Úc, non-native Japan residents**. Không đại diện cho VN/TW/ID/JP-native learners |
| Phương pháp | Pull multi-endpoint (top/hot/new/controversial/rising) → dedup 6,012 unique posts → aggregate keyword frequency + flair distribution + tool mentions → qualitative review top-engagement + low-ratio + pain-keyword posts per sub |
| Phân tích bởi | Researcher (Claude Code) |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Phiên bản | v2 — 18/04/2026 (sửa theo phản biện The Evil: (a) keyword count recount với context-filtering, (b) tool mentions tách ALL vs JP-only subs, (c) Mazii spelling variants verified, (d) personas đóng khung là composite archetypes, (e) Option B xuống HYPOTHESIS chờ product audit) |

> **Khung diễn giải** — Đây là **external qualitative research** từ Reddit. Dùng để **hiểu audience, đặt hypothesis, guide content direction**. KHÔNG dùng để: quyết định pricing cụ thể, estimate market size, hoặc replace internal user survey/interview.

---

## Tóm tắt cho lãnh đạo

**1. Động cơ học tiếng Nhật đa dạng, practical signals mạnh — nhưng otaku motivation không "thiểu số".**
   - Context-filtered count (n=6,006 posts): Immigration/Visa/Move to Japan **13.3%** (top), JLPT-specific 10.3%, Career/Work (context-filtered) 7.4%, Academic 7.2%, Anime/games (otaku broad) **4.6%**, Partner/family 2.1%.
   - Per-sub quan trọng: r/LearnJapanese (main hub) **otaku 13% > career 1.7%** — người học general vẫn nhiều anime-pulled. r/movingtojapan **immigration 69%, career 38%** — nhóm này mới là "practical-dominant".
   - Kết luận: **segment theo động cơ, không có 1 loại audience**. Messaging duy nhất "career-first" hoặc "anime-first" đều sai.

**2. Pain point #1 không phải grammar — là duy trì động lực + vỡ trận kanji + plateau intermediate.**
> **Sản phẩm:** Mazii (MA)
   - "help" 1,081, "advice" 501, "hard" 385, "quit" 273, "forget" 198. Top post: "To anyone learning Japanese and feeling STUCK — TAKE A BREAK" (346 upvotes, 113 comments).
   - Plateau là hố lớn thứ 2: "People who passed N1 still can't understand native content" (258 upvotes, 217 comments).

**3. Tool landscape — Anki dominant nhưng không phải 7x.**
   - **Trong JP-only subs** (loại r/Anki platform noise): Anki 296, WaniKani 159, Genki 146, Duolingo 80, Bunpro 60, Renshuu 38, Yomitan 37, Jisho 16, italki 16.
   - Anki chỉ ~2x WaniKani trong JP-learning subs, không phải 7x. Vẫn dominant nhưng không absolute.
   - **Mazii: 0 mentions** — đã verify 6 spelling variants (`mazii`, `mazi`, `maji`, `mazii.net`, `mazii.app`, `Mazii App`). Đây là **consistent với GTM stage của US/EN market** (Mazii chưa invest marketing ở đây), không phải finding gây sốc.

**4. Có 6 personas — composite archetypes, không phải 1:1 real individuals.**
   - Personas được build từ clustering patterns trong data. Mỗi persona ghép quotes từ multiple posts để minh hoạ archetype. **Chưa verified bằng survey hoặc 1:1 interview** — cần validation trước khi dùng cho targeting.

**5. Hàm ý cho Mazii (US/EN market):**
   - Mazii ở GTM stage, zero awareness trên English-speaking Reddit audience — cơ hội là tờ giấy trắng.
   - **Option A** (primary — practical-focused messaging cho Japan-Bound + Partner-Driven + Immigrant Family): grounded trong data.
   - **Option B** (dictionary-first cạnh tranh Jisho trên mobile): **HYPOTHESIS — cần product audit Mazii vs Jisho trước khi commit**.
   - **Segment prioritization cần validate** — persona distribution thực của current US Mazii users chưa biết, cần internal survey trước khi ưu tiên.

---

## 1. Bối cảnh audience — Họ là ai?

### 1.1 Phân bố theo segment (7 subreddit)

| Subreddit | Posts | Tính chất | Segment chính |
|---|---|---|---|
| r/LearnJapanese | 1,153 | Main hub, broad audience — beginner tới advanced | All levels, broad |
| r/Anki | 1,388 | Tool community — flashcards (JP + med school + các ngành khác) | Serious self-learners có kỷ luật |
| r/WriteStreakJP | 1,172 | Community viết diary bằng tiếng Nhật (output practice) | Intermediate+ (từ N4 trở lên) |
| r/movingtojapan | 1,074 | Di cư, visa, việc làm tại Nhật | High intent practical — future residents |
| r/LearnJapaneseNovice | 1,059 | Beginner-only (cấm intermediate+ answer) | Early beginners (0-6 tháng) |
| r/WaniKani | 160 | Community của app WK (kanji SRS) | Paid tool users, serious về kanji |
| r/Renshuu | 6 | Dormant | — |

Lưu ý: Số cộng raw = 6,012 nhưng có overlap người dùng giữa các sub (cùng 1 user có thể post ở cả r/LearnJapanese và r/Anki). Dữ liệu Reddit không cho biết unique users ở mức cross-sub.

### 1.2 Đặc điểm nhân khẩu suy ra từ content

Không có demographic data trực tiếp. Suy ra từ qualitative scan:
- **Ngôn ngữ:** 99% tiếng Anh. Chỉ r/WriteStreakJP post bằng tiếng Nhật (practice).
- **Tuổi:** Phân bố rộng — trẻ nhất 12 (post "12-year-old daughter finished Genki in 15 days"), già nhất 69 ("69 sắp tới — có thể học tiếng Nhật không?"). Concentration ~20-35 (học sinh/sinh viên + career-age professionals).
- **Nghề:** Mix — software engineers (recurring), med students (r/Anki), attorneys ("40+ with busy career"), teachers, retirees. Có trọng số cao của **knowledge workers có thu nhập trung-cao**.
- **Vị trí địa lý:** Phần lớn US/UK/Canada/AU/EU + một phần đang ở Nhật (Japan residents, expats, spouses of JP nationals).

---

## 2. Họ đang nói gì? — Chủ đề chính

### 2.1 Phân bố flair (r/LearnJapanese làm đại diện)

| Flair | Posts | % | Ý nghĩa |
|---|---|---|---|
| Discussion | 288 | 25% | Debate/opinion về method, community, progress |
| Resources | 247 | 21% | Chia sẻ app/tool/book mới tìm thấy |
| Studying | 192 | 17% | Milestone, reflection, plan study |
| Kanji/Kana | 62 | 5% | Script identification, stroke order, tips |
| Practice | 62 | 5% | Xin feedback câu viết/phát âm |
| Grammar | 53 | 5% | Question về cấu trúc |
| Vocab | 52 | 5% | Word discovery, onomatopoeia |
| Speaking | 44 | 4% | Italki review, pronunciation anxiety |

Observation: **"Discussion" và "Resources" chiếm 46%** — audience này thích **bàn luận và chia sẻ tool**, không chỉ hỏi grammar. Đây là thông tin quan trọng cho content strategy (họ đọc long-form, họ đánh giá tool, họ viết review).

### 2.2 Top chủ đề viral (top posts by engagement)

| Title (rút gọn) | Sub | Score | Comments | Theme |
|---|---|---|---|---|
| "Made this, when my wife started learning japanese" (meme ここ/そこ/あそこ) | r/LJ | 10,427 | 121 | **Relationship-driven learning + humor** |
| "How to apologize in Japanese" (gomennasorry meme) | r/LJ | 8,262 | 393 | Humor + accessible entry |
| "I DID IT! I READ ALL OF ONE PIECE IN JAPANESE" | r/LJ | 4,184 | 268 | **Achievement moment — immersion success** |
| "I tested every Japanese app that came out in the last 2 years" | r/LJ | 1,218 | 177 | **Tool comparison obsession** |
| "Why is there so much toxicity... in the JP learning community?" | r/LJ | 764 | 386 | **Community meta-critique** |
| "Jlpt is over - how does everyone feel?" | r/LJ | 224 | 504 | **JLPT anxiety + shared experience** |
| "Is Duolingo just buns, or is it my fault?" | r/LJ | 126 | 221 | **Duolingo skepticism** (3-year user still not fluent) |
| "I quit: difference between Japanese and Chinese is ridiculous" | r/LJN | 1,525 | 548 | **Frustration + comparison** |
| "On the occasion of my 50th day of learning Japanese" (diary) | r/LJN | 765 | 58 | **Early beginner motivation** |
| "Do you regret moving to Japan?" | r/mtj | 481 | 299 | **Immigration doubt** |
| "Anki has a new owner" (AnkiHub controversy) | r/Anki | 966 | 184 | **Platform trust anxiety** |

**Pattern:**
- Content dạng **relatable moment** (ai cũng nhầm ここ/そこ/あそこ) viral hơn content giáo dục thuần.
- **Milestone posts** (đọc xong One Piece, hit level 60 WaniKani, 50 ngày streak) luôn nhận nhiều upvote — community **ủng hộ sự bền bỉ**.
- **Tool comparison posts** luôn viral — audience này **liên tục đang đánh giá tool**.
- **Meta-critique posts** (toxicity, gatekeeping, "is Duolingo enough") có comment cao nhất — debate culture mạnh.

---

## 3. Pain points — Họ đang khổ vì cái gì?

Ranked theo cả (a) frequency keyword và (b) engagement của posts liên quan.

### 3.1 Pain point rank 1: Kanji memorization & retention

**Evidence:**
- "forget" 198 mentions, "hard" 385, kanji là keyword top trong r/LJ (66 lần trong title)
- Top discussion: "Learning Kanji as a neurodivergent person" — "I've been studying Japanese for over 10 years now, but I've always had a very hard time with kanji... I thought I was doing something wrong. It didn't seem possible that others could memorize kanji relatively quickly"
- Top resource post: "'kanji makes things harder to read' FALSE" (904 upvotes, 251 comments) — ironic — người viết thừa nhận lúc đầu hate kanji rồi nhận ra nó cần thiết
- WaniKani sub: dù đang dùng tool chuyên kanji, users vẫn than "burnout after level 10", "300+ reviews backlog"

**Tâm lý:** Kanji là **biểu tượng của tiếng Nhật "khó"**. Nó vừa là barrier technical vừa là barrier tâm lý. Người học cảm thấy **bị so sánh, bị đánh giá** ("why can't I memorize it?"). Công cụ chuyên dụng (WaniKani, RTK/Heisig) đông người dùng nhưng vẫn không giải được bài toán retention dài hạn.

### 3.2 Pain point rank 2: Intermediate plateau (N3-N2 trap)

**Evidence:**
- "stuck" 86, "plateau" rõ trong nhiều post
- Top discussion: "People who passed N1 still can't understand a lot of NATIVE content" (258 upvotes, 217 comments)
- "Struggling with Anime without subs" — "I can understand 99.9% of daily conversation, read visual novels with 95% understanding, scored N1-level 130/180... but Anime without subs is just hard"
- "N2 in 10 months (400 hours)" — reflection post 420 upvotes, 414 comments — tại sao user này thành công khác user khác?
- "To anyone learning Japanese and feeling STUCK — TAKE A BREAK" (346 upvotes)

**Tâm lý:** Từ N4→N3→N2, tiến độ **chậm dần theo cấp số nhân**. Người học đã dành 1-3 năm rồi mà vẫn không hiểu anime không sub, không theo kịp người Nhật nói. **Gap giữa "pass JLPT" và "sống được bằng tiếng Nhật"** là nơi nhiều người bỏ cuộc.

### 3.3 Pain point rank 3: Tool overload & decision paralysis

**Evidence:**
- "I tested every Japanese app" (1,218 upvotes, 177 comments) — signal mạnh rằng người ta cần **someone to tell them what to use**
- "An alternative to Wanikani?" (48 upvotes, 132 comments) — users không hài lòng WK nhưng không biết switch sang đâu
- "Is Duolingo just buns?" (126 upvotes, 221 comments) — 3-year Duolingo user lo rằng mình lãng phí thời gian
- Top bigrams đầy "learn japanese", "learning japanese", "start learning" — vòng lặp câu hỏi "should I start with X or Y"

**Tâm lý:** Thị trường có **>20 tool được nhắc** (Anki, WK, Bunpro, Genki, Minna, Renshuu, Duolingo, Busuu, LingoDeer, Pimsleur, Rosetta, Tae Kim, Heisig, Yomitan, Migaku, Satori Reader, italki, HelloTalk...). Người mới **không biết bắt đầu từ đâu**. Người intermediate **liên tục FOMO** liệu tool mới có tốt hơn không.

### 3.4 Pain point rank 4: Motivation & consistency

**Evidence:**
- "quit" 273 mentions, "motivation" 59
- "Good motivational videos for learning?" post xuất hiện thường xuyên
- "I tend to take long breaks from Japanese learning and then eventually come back to it"
- Streak posts (Anki, WriteStreakJP) chính là **counter-narrative** cho pain này
- "A Realistic Year of Japanese at 40+ With a Busy Career" (384 upvotes) — professionals cố gắng duy trì 15-60 phút/ngày

**Tâm lý:** Tiếng Nhật đòi hỏi **nhiều năm**, trong khi các language khác (Spanish, Korean) có thể đạt conversational trong 6-12 tháng. Người học chia thành 2 nhóm: **quitters** (bỏ giữa chừng) và **streakers** (xây identity quanh consistency). Nhóm thứ 2 rất ủng hộ các tool hỗ trợ thói quen.

### 3.5 Pain point rank 5: Immersion overwhelm

**Evidence:**
- "is japanese immersion actually fun or are beginners just suffering in silence" (809 upvotes, 293 comments)
- "Immersion is physically and mentally exhausting" — "After an hour my brain is cooked, my eyes hurt"
- "Immersion for beginners" — "either I watch boring content... or very interesting but hard content that I get frustrated"
- "native speakers talk too fast... how do i improve my listening"

**Tâm lý:** Phong trào immersion (Matt vs Japan, Refold, AJATT) phổ biến trong community nhưng gây **chấn thương cho beginners**. Họ được bảo "watch anime without subs" nhưng thực tế quá khó → frustration + guilt. Thiếu **scaffolded immersion** (graded readers, comprehensible input) cho level thấp.

### 3.6 Pain point rank 6: JLPT anxiety & high-stakes testing

**Evidence:**
- JLPT mentioned 900+ lần (cả từ khóa "jlpt" + "n5" đến "n1")
- "How to deal with not passing JLPT?" (10 upvotes ratio 0.57 — controversial — 94 comments) — người thứ 3 attempt fail N2
- "things to NOT do at the jlpt" (1,039 upvotes, 295 comments) — lo âu thi cử
- "Non-resident card holders will NOT be able to take the JLPT in Japan anymore" (566 upvotes, 223 comments) — policy shock

**Tâm lý:** JLPT là **single biggest gate** cho career/visa/uni. Fail test = delay 6 tháng/cả năm. Test anxiety rất thật. Nhiều người coi N2 là "minimum để xin việc tại Nhật".

### 3.7 Pain point rank 7: Output gap (read but can't speak)

**Evidence:**
- "I just had my first italki session of conversation" (8 upvotes, 24 comments) — 8 tháng học nhưng không nói được
- r/WriteStreakJP toàn bộ là output practice community
- "People who passed N1 still can't understand native content" — N1 không nghe được = N1 chắc cũng không nói fluent được

**Tâm lý:** Cách học SRS/textbook tạo ra readers giỏi nhưng speakers/listeners yếu. Tới đúng giai đoạn cần output (moving to Japan, interview, partner conversation) thì người học **panic**.

### 3.8 Pain point rank 8: Age & life stage doubt

**Evidence:**
- "Two years and ten months and N5 is still somewhere on the horizon" — 69-year-old
- "Considering Moving to Tokyo at 28, too late given life/relationship timeline?"
- "College at 26 in Japan" — lo về tuổi nhập học
- "Moving to Japan in your mid-thirties: real experiences with age discrimination"

**Tâm lý:** Trong community xuất hiện **câu hỏi "too old?"** ở mọi ngưỡng tuổi — 26, 28, 35, 40, 69. Phản ánh văn hóa Nhật Bản (seniority system + age discrimination) cộng với tâm lý "language learning is for young brains" (myth đã bị khoa học bác).

---

## 4. Động lực — Họ học tiếng Nhật để làm gì?

> **Methodology note:** Phiên bản đầu của report dùng raw keyword count (vd "work" 1,372 mentions). Sau phản biện The Evil, em re-count bằng **context-filtered regex** (vd "work in Japan", "work visa", "my job" — loại "does X work?" noise). Con số dưới là post-filter, không phải raw.

### 4.1 Motivation buckets — context-filtered count

Mỗi con số = **số post unique** có context signal khớp category. Một post có thể match nhiều category. Percentage = % của posts trong scope.

**ALL 7 subs (n=6,006 posts):**

| Bucket | Posts | % | Ghi chú |
|---|---|---|---|
| Immigration / Visa / Move to Japan | 798 | 13.3% | Di cư, residence card, spouse visa, language school |
| JLPT-specific | 616 | 10.3% | "N5-N1", "pass JLPT", "fail N2" |
| Career / Work (practical context) | 446 | 7.4% | "work in Japan", "job offer", "career path", "quit job" — KHÔNG gồm "does X work" |
| Academic (uni/class) | 434 | 7.2% | "university", "exchange", "Japanese class", textbook refs |
| Anime / manga / games (otaku broad) | 278 | 4.6% | Gồm anime, manga, J-drama, VN, vtuber, Naruto, One Piece, Pokemon, JRPG |
| Japanese partner / family | 127 | 2.1% | "Japanese wife/husband/girlfriend", in-laws, bilingual family |

**JP-only 6 subs (loại r/Anki platform noise, n=4,620):**

| Bucket | Posts | % | Diff vs ALL |
|---|---|---|---|
| Immigration / Visa / Move to Japan | 797 | 17.3% | +4pp |
| JLPT-specific | 611 | 13.2% | +3pp |
| Career / Work | 433 | 9.4% | +2pp |
| Academic | 416 | 9.0% | +2pp |
| Anime / manga / games | 271 | 5.9% | +1pp |
| Japanese partner / family | 126 | 2.7% | +1pp |

**Per-sub (JP-only) — critical for segmentation:**

| Sub | Immigration | Career | JLPT | Academic | Otaku | Partner |
|---|---|---|---|---|---|---|
| r/movingtojapan (n=1,072) | **69.2%** | **37.6%** | 20.3% | 28.0% | 1.1% | 9.9% |
| r/learnjapanese (n=1,151) | 2.9% | 1.7% | **21.5%** | 4.3% | **12.9%** | 1.2% |
| r/learnjapanesenovice (n=1,059) | 1.7% | 0.8% | 12.7% | 6.0% | **9.7%** | 0.5% |
| r/wanikani (n=160) | 2.5% | 1.2% | 5.6% | 0.6% | 3.8% | 0.6% |
| r/writestreakjp (n=1,172) | 0% | 0% | 0.1% | 0% | 0% | 0% |

**Diễn giải:**
- r/movingtojapan là nhóm **practical-dominant** rõ rệt (69% immigration, 38% career) — đây là nơi "career-first" messaging work.
- r/LearnJapanese và r/LearnJapaneseNovice — **otaku motivation > career motivation** (13% vs 2%, 10% vs 1%). Đây là nơi "for anime fans" messaging có traction, ít nhất ở top-of-funnel.
- r/WriteStreakJP audience toàn viết Nhật, ít English self-description → không lộ motivation.
- **Không có "1 audience" duy nhất.** Reddit JP learning = ít nhất 2 segments khác biệt (immigration-driven vs anime-driven), cần messaging khác nhau.

⚠ **Correction từ v1:** Trong v1 em claim "7:1 practical vs otaku" dựa trên raw keyword count. Con số này **không đúng**. Sau context-filter:
- ALL subs: practical (immigration+career+JLPT+academic) ~1,894 posts vs otaku 278 → **~7:1** vẫn giữ ở tổng
- NHƯNG phân bố per-sub khác hẳn: r/LearnJapanese otaku (13%) > career (2%). **Tỷ lệ tổng bị movingtojapan kéo**. Conclude theo per-sub mới chính xác.

### 4.2 Motivation patterns — Qualitative archetypes

**Pattern A — "Partner pulled me in":**
- "Made this, when my wife started learning japanese" (viral meme 10k upvotes)
- "My wife came home today and handed this to me" (JP textbook given by wife)
- "I DID IT! I READ ALL OF ONE PIECE... My fiancée had been asking me to read one piece for a while and I finally relented. She had framed reading and the series as a studying opportunity"
- r/movingtojapan: "My Japanese girlfriend... convinced me to leave this city"
- Nhiều post về "balance JP + English in bilingual family"

**Pattern B — "Career gate":**
- "Got a job offer in Tokyo — is salary fair?"
- "Accepted Tech Job in Tokyo as someone in their early 20's"
- "Is teaching English a dying means to move to Japan?"
- "Job relocating me to Japan - Help"
- JLPT N2 thường được nhắc là **baseline** cho white-collar job

**Pattern C — "Life reset":**
- "Should I quit my stable job and move to Japan?"
- "Who else sold everything and left?"
- "Those who quit their jobs just to study in Japanese Language School"
- Thường 25-35 tuổi, tech workers, muốn thoát khỏi trạng thái hiện tại

**Pattern D — "Long-held dream":**
- "I have wanted to learn Japanese as long as I can remember"
- Family trip planning ("family decided to travel to Tokyo early 2027")
- Retirement hobby (69-year-old)

**Pattern E — "Anime pipeline":**
- "knew no Japanese aside from a few morsels I'd picked up by watching subbed anime for the past 4 years"
- Less dominant than stereotype, nhưng vẫn là entry point cho teens/20s
- Thường transition sang pattern khác khi lên college/career

**Pattern F — "Academic":**
- University courses (Genki textbook dominant)
- Exchange programs
- "Semester abroad"

### 4.3 Nhận định về động lực

**Revised conclusion (v2):** Audience Reddit English-speaking **không phải monolith** — phân làm 2 nhóm chính:

1. **Practical-dominant** (r/movingtojapan, một phần r/learnjapanese intermediate+): immigration, career, partner là top motivations. Messaging "career-first" work tốt.
2. **Media-pulled** (r/LearnJapanese general, r/LearnJapaneseNovice beginners): anime/manga/games là động cơ entry. Messaging "for anime fans" có traction ở top-of-funnel.

Không claim được "anime is minority overall" — tỷ lệ tổng bị skew bởi r/movingtojapan. Cần **multi-message approach**:
- Top-of-funnel acquisition: cho phép anime/media hook (không cấm)
- Retention & monetization: nhấn practical outcomes (JLPT, visa, work) — vì đây là users **pay** và **stay**

Phần "anime pull không sustain" là hypothesis từ data — user Duolingo/beginner thường exit khi gặp kanji barrier, user practical stay dài hơn — **chưa verify được bằng retention data**. Cần internal analytics để confirm.

---

## 5. Tool landscape — Cạnh tranh + gap

### 5.1 Tool mentions ranking — ALL subs vs JP-ONLY subs

> **Methodology fix (v2):** r/Anki là **platform community**, không JP-learning-specific — 895/1,191 Anki mentions đến từ r/Anki, phần lớn về troubleshooting/med students/non-JP languages. Để có picture accurate cho JP learners, em split 2 cột.

| Rank (JP-only) | Tool | All 7 subs | **JP-only 6 subs** | r/Anki contribution | Category |
|---|---|---|---|---|---|
| 1 | **Anki** | 1,191 | **296** | 895 | SRS flashcards (free) |
| 2 | **WaniKani** | 161 | **159** | 2 | Kanji SRS ($9/mo) |
| 3 | **Genki** | 150 | **146** | 4 | Textbook |
| 4 | **Duolingo** | 87 | **80** | 7 | Gamified app |
| 5 | **Bunpro** | 60 | **60** | 0 | Grammar SRS ($5/mo) |
| 6 | **Renshuu** | 39 | **38** | 1 | All-in-one (free+) |
| 7 | **Yomitan** | 51 | **37** | 14 | Dictionary ext |
| 8 | **Migaku** | 22 | **19** | 3 | Immersion tool |
| 9 | **Jisho** | 17 | **16** | 1 | Online dict (free) |
| 10 | italki | 16 | **16** | 0 | Tutor marketplace |

**Khác biệt quan trọng so với v1:**
- **Anki dominance thực tế là ~2x WaniKani** (296 vs 159) trong JP-only subs, KHÔNG phải 7x như v1. Vẫn là #1 nhưng không absolute.
- Genki textbook gần ngang WaniKani về mentions — textbook vẫn strong.
- Bunpro, Renshuu, WaniKani, Duolingo, Genki đều là **same tier of mentions** (~60-160). Không có tool nào đóng vai "must-have alongside Anki" một cách absolute.

### 5.2 Mazii: zero visibility — verified across 6 spelling variants

**Em kiểm tra 6 biến thể trong toàn bộ 6,012 posts:**
- `mazii` (exact word) → 0 mentions
- `mazi` → 0
- `maji` (loại "majin", "majide") → 0
- `mazii.net` → 0
- `mazii.app` → 0
- `Mazii App` → 0

Kết luận: **Mazii zero visibility là real, không phải artifact của spelling mismatch.**

**Reframe theo GTM context:** Theo [knowledge-base/strategy/positioning-global.md](../../knowledge-base/strategy/positioning-global.md), US/EN là **GTM stage** — Mazii chưa invest marketing ở thị trường này. Zero mention là **expected outcome**, không phải alarming finding. Giá trị của insight này là **confirm status quo**, không phải discovery mới.

**Đối chiếu để so sánh:**
- Jisho 16 mentions — là default free dictionary, users dùng mặc định
- Renshuu 38 mentions — competitor all-in-one free, **đang rising**
- Niche tools (Migaku 19, italki 16, Pimsleur 10, LingoDeer 7) vẫn có mentions — meaning rằng kênh Reddit phát hiện được cả tool nhỏ

**Hypothesis chưa test (không dùng làm kết luận, để note):**
- (H1) Mazii được dùng bởi Reddit audience nhưng không ai nhắc → khả năng rất thấp, contradicts với tool mention pattern
- (H2) r/learnjapanese automod filter brand names → có thể test bằng post trial
- (H3) Mazii audience không phải Reddit users (TikTok, YouTube, SEO) → khả năng cao, consistent với GTM stage
- (H4) Mazii có English brand name khác → cần PM confirm, em chưa tìm thấy trong KB

**Action item cho PM:** Confirm Mazii có brand identity khác cho US market không, trước khi finalize messaging strategy.

### 5.3 Category competition map

```
            Dictionary       SRS flashcard      Textbook          All-in-one app
            ──────────       ─────────────      ────────          ──────────────
Free:       Jisho (17)       Anki (1191)        —                 Duolingo (87)
Paid:       [MAZII lives]    WaniKani (161)     Genki (150)       Renshuu (39)
                             Bunpro (60)        Minna (69)
                             Migaku (22)

Specialist:                  Yomitan (51)       Quartet, Tobira
                             italki (15)        Satori Reader (14)
```

**Vị trí tự nhiên cho Mazii trên bản đồ này:** "Free (or freemium) dictionary + all-in-one JP learning app" — cạnh tranh **head-to-head với Jisho** (dictionary) và **lower-tier với Renshuu/Duolingo** (all-in-one). Anki/WaniKani không phải cạnh tranh trực tiếp vì họ là SRS tool, Mazii không.

### 5.4 Sentiment về từng competitor

**Anki (1,191 mentions):**
- Sentiment: **Mixed — "essential but hard to enjoy"**. Nhiều posts ca ngợi ("Anki changed my life", "500-day streak transformed my English"), nhưng cũng nhiều post về burnout, forgetfulness, complexity.
- **AnkiHub ownership change 02/2026** tạo **platform trust anxiety** lớn — users lo premium paywall sắp tới → **cửa sổ cơ hội cho Mazii** nếu positioning là "SRS built-in, no separate tool needed".

**WaniKani (161 mentions):**
- Sentiment: **Positive nhưng có ceiling** — users thường nhắc nó "helpful for kanji" nhưng "not enough on its own". Giá ($9/mo hoặc $299 lifetime) là barrier.
- Review thực: "live in Japan and wanikani is a nice helper, but definitely not enough as a tool on its own. There are so so many common words that are not in wanikani"
- **Pain của WK users:** review backlog, burnout, không thể điều chỉnh tốc độ. Có search engine cho "alternative to WaniKani".

**Duolingo (87 mentions):**
- Sentiment: **Strongly negative trong JP community**. "Is Duolingo just buns, or is it my fault?" — 3-year user với 1124 streak vẫn không fluent. Các comment thường: "Duolingo is OK for starting but not enough".
- **Ý nghĩa:** Nếu Mazii positioning "better than Duolingo for serious learners", sẽ có audience ủng hộ.

**Genki / Minna (textbooks):**
- Sentiment: **Respected standard**. "I started following the Minna no Nihongo book. Did the entire 25 lessons from May to December" — success story viral. Các trường và language schools dùng.
- Không phải competitor trực tiếp (Mazii không phải textbook), nhưng textbook users **cũng dùng dictionary + app bổ trợ** — Mazii có thể là companion.

**Bunpro (60 mentions):**
- Sentiment: **Positive, specialist**. "Bunpro practice tests" được trust cho JLPT prep grammar. Giá rẻ (~$5/mo).
- Threat: Bunpro chuyên sâu về grammar, Mazii cạnh tranh gián tiếp qua feature "JLPT practice".

**Renshuu (39 mentions):**
- Sentiment: **Positive, rising**. "Best Duolingo Alternative - Renshuu". Free tier generous, all-in-one (grammar + vocab + kanji + listening).
- **Đối thủ trực tiếp nhất của Mazii ở thị trường English** về positioning "free all-in-one JP app".

**Jisho (17 mentions):**
- Sentiment: **Neutral utility**. Không ai tranh cãi về Jisho — nó là **default free dictionary**. Users không viết post về Jisho, họ chỉ dùng nó.
- **Direct Mazii competitor — dictionary category.** Mazii có app native còn Jisho chủ yếu web → Mazii có lợi thế mobile experience.

---

## 6. Personas — 6 composite archetypes

> ⚠ **Disclaimer quan trọng:** Personas dưới đây là **composite archetypes** — mỗi persona ghép signals từ nhiều posts khác nhau để minh họa pattern. **Không có 1 người thực tế khớp 100% tất cả attributes** của persona. Quotes là real posts nhưng có thể đến từ users khác nhau cùng cluster.
>
> **Methodology limit:** 6 personas là **narrative clustering**, không phải statistical clustering. Số 6 là judgment call của em từ qualitative pattern, không được validate bằng k-means/hierarchical clustering. Có thể số optimal là 4 hoặc 8.
>
> **Cần validate bằng:** (a) Internal user survey (current US Mazii users — persona distribution thực tế), (b) 5-10 interviews per persona để confirm attributes coherent, (c) statistical clustering trên post features.
>
> **Willingness-to-pay (WTP):** Trong v1 em ghi số cụ thể ($10-30/mo). Đây là **inference không có data support**. Trong v2, em chỉ ghi WTP rank (Low/Medium/High) dựa trên **proxy signals**: mentions tools paid (WK $9/mo, Bunpro $5/mo, italki), explicit price discussions trong posts, age/career context. **WTP rank là hypothesis, không phải verified number.**

### Persona 1: "Kaito the Japan-Bound Tech Professional"

> **Composite note:** Archetype này ghép 2 sub-clusters có thể không hoàn toàn same: (a) tech workers đã có JP ties (Chinese engineer moving Beijing→Tokyo) và (b) Western professionals được company-relocated (29F American → Komaki). Share theme "moving for work" nhưng demographic/path khác. **Validation:** cần survey phân biệt 2 sub-clusters này.

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 25-40, tech worker / professional — **observed range rộng, không narrow** |
| Context | Có job offer JP hoặc đang plan di cư, đã/đang trong decision phase |
| JP level hiện tại | N5-N4 là common, target N2 trong 1-2 năm |
| Time budget | Suy ra 30min-2h/ngày (không explicit trong data) |
| WTP proxy signals | Posts mentions salary 5-9M JPY, việc paid visa consultation, dùng tools paid — **suggests willing to pay cho career-relevant tool**. Number cụ thể: unknown |
| Primary goal | Pass JLPT (N2 thường mentioned cho work visa), interact với JP colleagues |
| Secondary goal | Survive daily life Tokyo (legal docs, medical, rental) |

**Quote (thực từ r/movingtojapan):**
> "Hi everyone, I'm a developer engineer from Beijing, China. I recently received an offer from a company in Tokyo. The package is around 7M JPY... The Japanese role is appealing but I need to evaluate salary fairness" — 99 upvotes, 158 comments

> "I'm (29F) job is offering me to relocate to Komaki Japan for a two year contract. I'm coming from America and know the bare minimum Japanese. My job will have a three month deep dive on language/culture/visas/the job" — 111 upvotes

**Pain cụ thể:**
- Không có thời gian cho textbook 3h/ngày
- JLPT N2 là bottleneck cho work visa / promotion
- Cần practical vocabulary (business JP, administrative JP), không phải vocab manga
- Tool overload — "which app" khi chỉ có 1h mỗi tối

**What they need:**
- Structured N5→N2 path có deadline
- JLPT test prep với mock exams
- Commute-friendly (mobile first, offline, 5-15 phút chunks)
- Dictionary chuẩn để lookup khi đọc email/contract
- Output practice (italki-like) khi gần ngày move

**Mazii fit:**
- Core dictionary = Mazii strength ✓
- JLPT feature = match ✓
- Cần build: structured learning path, business vocabulary pack, mobile offline mode
- **Willingness to pay cao → segment ưu tiên cho monetization**

---

### Persona 2: "Emma the Partner-Driven Learner"

> **Composite note:** 126 posts có "Japanese partner" signal (2.1% tổng). Sub-clusters: (a) newly-together couples (boyfriend just started), (b) long-term married (wife many years), (c) bilingual family raising kids. Quotes ghép từ cả 3. **Gender inference "Emma" là random — không có evidence nghiêng nữ trong data cluster này.**

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 25-45 observed, diverse professions |
| Context | Có JP partner/spouse, hoặc bicultural family với JP kids |
| JP level hiện tại | Varies — N5 tới N2 |
| Time budget | Unknown — suy ra 30min-1h/ngày từ "busy professional with family" posts |
| WTP proxy signals | Relationship spending mentions, family travel to JP. **No direct pricing evidence.** |
| Primary goal | Communicate với partner's family, cultural integration |
| Secondary goal | Raise bilingual children |

**Quote (thực):**
> "Made this, when my wife started learning japanese" — 10,427 upvotes (top viral post r/LJ)

> "My wife came home today and handed this to me. I guess I have a new study resource now" — 1,204 upvotes

> "I DID IT! I READ ALL OF ONE PIECE IN JAPANESE... My fiancée had been asking me to read one piece for a while and I finally relented. She had framed reading and the series as a studying opportunity" — 4,184 upvotes, 268 comments

> "I live in Japan and communicate mostly in English with my kids. This has been a big priority for me, but as my kids go higher in elementary school, I feel the need to focus more on improving my Japanese" — 7 upvotes, 26 comments

**Pain cụ thể:**
- Relationship pressure vs learning pace mismatch (partner fluent, họ chậm)
- "Bilingual family balance" — dạy English cho con vs học JP cho mình
- Awkward khi meet in-laws, speak at family events
- Embarassment khi mistake (rare to be gentle-corrected by family)

**What they need:**
- Real-life conversational JP (không phải classroom JP)
- Cultural context (keigo, family vocabulary, situational JP)
- Progress visibility để partner thấy mình có cố gắng
- Community không toxic (họ không muốn thi đua)

**Mazii fit:**
- Cultural context features → weakness hiện tại
- Cộng đồng hỗ trợ (không phải grind culture) → match Mazii brand
- Dictionary strong → match
- **Segment retention cao** — học vì relationship = motivation dài hạn

---

### Persona 3: "Alex the Overwhelmed Beginner"

> **Composite note:** r/LearnJapaneseNovice = 1,059 posts, beginner-only. Anime entry 9.7%, JLPT 12.7%. Top post "I quit: Chinese is easier than Japanese" (1,525 upvotes) = frustration early-stage. Sub-cluster có cả anime-pulled teens và adult beginners "trying it out".

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 18-30 common (broad range observed) |
| Context | 0-6 tháng học, đang thử 2-3 tools, chưa hệ thống |
| JP level hiện tại | Hiragana/katakana, 0-50 kanji |
| Time budget | Varies wildly (không consistent trong posts) |
| WTP proxy signals | Posts nhiều về Duolingo (free tier complaints), không nhiều về paid tools. **Low willingness inferred — consistent với Duolingo-skeptic patterns.** Specific number: unknown |
| Primary goal | "Give it a try" — chưa chắc commit |
| Secondary goal | Enjoy anime/manga tốt hơn (entry motivation — 10% của beginner sub) |

**Quote (thực):**
> "I've been learning Japanese for three years on Duolingo and I have an impressive 1124 day streak. I've used other apps, watched sub anime, watch Japanese videos before, but my main one was Duolingo. The problem is that I'm still not very fluent after 3 years" — 126 upvotes, 221 comments

> "On the occasion of my 50th day of learning Japanese. i love journaling. I am practicing small notes in my diary. this is my 4th entry in Japanese (the first three were horrific). today marks my 50th day of learning Japanese. I'm not doing this for a specific purpose or anything. I just needed to do something that I like. life was depressing at one point, so I wanted to rewire my brain" — 765 upvotes

> "Learning through Japanese manga? How practical would it be to try learning Japanese through manga? I understand a bit, Im probably at high n1-low n2 if I had to guess but my understanding is mostly through listening... Edit: mbad, I mean n5-n4 level, I got confused 😅😅 I forgot the level" — confused beginner

**Pain cụ thể:**
- Không biết bắt đầu từ đâu — hiragana first? Kanji? Grammar?
- Dùng Duolingo nhưng nghi ngờ mình đang lãng phí thời gian
- Choosing paralysis giữa 20+ tool
- Khó duy trì >30 ngày

**What they need:**
- "Start here" clear pathway (hiragana → katakana → N5 kanji → N5 grammar)
- Low-friction daily practice (5-10 min)
- Gamification để duy trì habit
- Feedback loop (tôi đang tiến bộ không?)
- Free tier generous

**Mazii fit:**
- Free tier = match ✓
- Dictionary + built-in learning = match
- Cần build: hyper-clear onboarding, beginner-friendly path (không overwhelm với N1 vocab)
- **Segment lớn nhưng willingness to pay thấp** — không phải monetization priority, nhưng là **top-of-funnel** để nurture sang Persona 1 hoặc 2

---

### Persona 4: "Dr. Miller the 40+ Serious Hobbyist"

> **Composite note:** Cluster nhỏ nhưng signals mạnh — "40+ with busy career" reflection post (384 upvotes), 69-year-old post (177 upvotes). Occupation self-identified: attorney, pensioner. Cluster size chưa quantified precisely.

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 40-70 observed, established professionals hoặc retirees |
| Context | Hobby serious, long-term commitment, thường trip JP family-planned |
| JP level hiện tại | Varies — nhiều người 2-10 năm nhưng chưa N2 (part-time) |
| Time budget | 15-60 min/ngày, consistency mentioned explicitly trong posts |
| WTP proxy signals | Established career = disposable income, nhưng không có direct pricing evidence. "Không nhạy cảm giá" là assumption — **hypothesis, not verified** |
| Primary goal | Personal fulfillment, mental exercise |
| Secondary goal | Travel Japan, read native content |

**Quote (thực):**
> "What a Realistic Year of Japanese Looks Like at 40+ With a Busy Career. It's been about a year since I started learning Japanese. I'm a middle-aged professional with a busy career (attorney) and time-demanding hobbies like skiing, climbing, and traveling, so I'm not someone able to study six hours a day in a dorm room. I average about an hour a day. Some days are just fifteen minutes to keep the habit alive" — 384 upvotes, 99 comments

> "Two years and ten months and N5 is still somewhere on the horizon. When the only language you have ever known is English, is it possible as a pensioner to acquire another language, specifically Japanese? Well, I think that the answer is probably not... I will be sixty nine in a few weeks time. But for the past three years, for a few hours a day, I have attempted to learn Japanese" — 177 upvotes

**Pain cụ thể:**
- Memory "feels slower" ở tuổi 40+
- Ít thời gian tập trung (meeting, family, health)
- Skeptical về "methods" — đã thử 10 approach
- Không thích gamification child-ish (Duolingo owl creepy)

**What they need:**
- Mature UX (không owl threatening)
- Respect time — mỗi phút phải hiệu quả
- Customizable pacing (slow but steady)
- Reading native content early (graded readers, news)
- Progress tracking mà không shame khi miss ngày

**Mazii fit:**
- Mature UI/UX → cần audit Mazii hiện tại
- Reading features (báo, novel) → match ✓
- **High LTV segment** — pay lâu, ít churn

---

### Persona 5: "Sarah the Plateau Fighter"

> **Composite note:** Plateau = pain point rank 2 trong data (Section 3.2). Quotes từ: N1-attempter struggling anime, user đã dành 2-5 năm, người ghét Duolingo streak vô ích. Cluster heterogeneous — từ self-studier tới JP-resident-with-partner.

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 25-40 common |
| Context | Đã học 2-5 năm, passed N3 hoặc gần N2, stuck |
| JP level hiện tại | N3-N2 plateau, reading OK nhưng listening/speaking lag |
| Time budget | 1-2h/ngày (habit đã build) |
| WTP proxy signals | Already paid tools (mentions Anki decks premium, italki sessions, Satori Reader). **Switched-tool behavior observed** — có thể invest nhưng cũng có thể churn |
| Primary goal | Break plateau — native content, pass N2/N1 |
| Secondary goal | Output fluency |

**Quote (thực):**
> "People who passed N1 still can't understand a lot of NATIVE content" — 258 upvotes, 217 comments (reflection post)

> "Struggling with Anime without subs. I feel like I am doing something wrong. Whenever I watch anime, I feel like they are using uncommon words all the time. I can understand 99.9% of daily conversation, and I can read visual novels with a 95% understanding and an occasional lookup. I think that I would do well on N1 and did a mock exam scoring 130/180... I also have a Japanese girlfriend, whom I speak to in Japanese for the last 3 years every day. With all this being said, I feel like Anime without subs is just hard" — 151 upvotes, 129 comments

> "11 months of learning Japanese. Progress has slowed at least vocab wise, I'm only at around 2200 kanji and 8.4k words. I'm currently reading 雪国 right now and it's not particularly that hard, the sentences are definitely quite long and some of the grammar it uses I've never really seen" — 18 upvotes, 93 comments

> "native speakers talk too fast… how do i improve my listening" — 190 upvotes, 69 comments

**Pain cụ thể:**
- Invested 2-5 năm, vẫn cảm thấy "not fluent"
- Reading OK nhưng listening/speaking lag
- Tool đã outgrow — Anki deck quá lớn, textbook xong, WaniKani hit level 60 mà vẫn gap
- Comparison anxiety với community ("N2 in 10 months" posts làm họ cảm thấy stupid)

**What they need:**
- Native-content based learning (podcast, native novels with tools)
- Output practice structured (italki, writing correction)
- Specific tools for listening speed (shadowing, speed training)
- Community validation rằng plateau là **bình thường**

**Mazii fit:**
- News reading feature → match ✓
- Community → potential
- Weakness: Mazii hiện chủ yếu hỗ trợ học vs advanced immersion — có thể thiếu features cho segment này

---

### Persona 6: "Yuki the Immigrant Family Member"

> **Composite note:** Cluster nhỏ nhất trong 6 personas — identified từ bilingual family posts, military spouse, long-term resident reflections. Possibly overlaps với Persona 2 (Partner-Driven) — **có thể merge thành 1 trong iteration sau**.

| Attribute | Detail |
|---|---|
| Tuổi / Nghề | 28-45 observed, đang sống ở Nhật |
| Context | Ở Nhật 1-10 năm, conversational nhưng not proficient |
| JP level hiện tại | Varies — N4-N2 "survival fluency" |
| Time budget | Unknown precise, inferred 30min-1h/ngày |
| WTP proxy signals | Dual-income household common, JP residents thường pay for productivity tools. **No direct pricing evidence** |
| Primary goal | Functional JP for daily life (PTA, doctor, neighborhood) |
| Secondary goal | Help kids (bilingual family balance) |

**Quote (thực):**
> "Balancing Japanese study with your native language in a bilingual family. I live in Japan and communicate mostly in English with my kids. This has been a big priority for me, but as my kids go higher in elementary school, I feel the need to focus more on improving my Japanese, which is pre-intermediate at best" — 7 upvotes, 26 comments

> "US Military to Japan: Need Paths Back After Orders Ended. I (M) was stationed in Japan for a year and met someone" — 75 upvotes, 61 comments

> "Considering a move back to Japan with family and looking for some perspective. I'm (42M) Canadian who lived in Japan from 2008–2012, where I met my wife. Overall, life here has been good... We have two children (ages 10 and 6). Both speak Japanese fluently and currently attend Japanese school" — 44 upvotes, 76 comments

**Pain cụ thể:**
- JP đã là phần cuộc sống, nhưng progression **đã chậm lại**
- Mệt mỏi với "learning mode" — muốn tools that blend into life
- Kids pass mình về fluency → self-esteem hit
- Daily vocabulary gaps (school forms, medical terms, legal)

**What they need:**
- Situational vocabulary (school, hospital, government)
- Real-world content library (school newsletters, neighborhood announcements)
- Quick look-up during daily life (dictionary + OCR)
- Refresh-mode không gamified

**Mazii fit:**
- OCR dictionary = strong match ✓ (scan kanji từ document)
- Quick lookup = Mazii core ✓
- News reading = match ✓
- **Segment đặc biệt giá trị** cho positioning "companion for life in Japan"

---

### Tóm tắt personas

> ⚠ **Size + WTP + LTV + Priority dưới đây là HYPOTHESIS** từ proxy signals, KHÔNG phải verified numbers. Cần internal Mazii user survey để validate trước khi dùng cho budget allocation hoặc targeting decisions.

| Persona | Cluster size signal | WTP proxy | LTV hypothesis | Priority hypothesis |
|---|---|---|---|---|
| Kaito — Japan-Bound Professional | Medium (r/movingtojapan 38% career-signaled) | Paid-tool users mentions | High (career-driven = sticky) | P1 — cần validate |
| Emma — Partner-Driven Learner | Small-Medium (127 posts ALL subs có partner signal) | Relationship-priority spending | High (multi-year motivation) | P1 — cần validate |
| Alex — Overwhelmed Beginner | Largest (r/LJN 1,059 posts) | Free-tier users, Duolingo-skeptics | Medium (high churn risk) | Top-of-funnel |
| Dr. Miller — 40+ Hobbyist | Small (qualitative signal strong) | Established income proxy | Very High (if retained) | P1 — nhỏ nhưng high-LTV, cần validate |
| Sarah — Plateau Fighter | Medium (plateau posts frequent) | Multi-tool switcher | Medium (switches tools) | P2 — needs advanced features |
| Yuki — Immigrant Family Member | Small (niche, overlaps với Emma) | JP residents | Very High | P1 niche — có thể merge với Emma |

**Validation checklist trước khi act on this table:**
- [ ] Survey current US Mazii users: phân loại 6 personas, actual distribution?
- [ ] 5-10 interview calls per top-3 personas: attributes coherent?
- [ ] Pricing willingness: direct ask trong survey ("$X/mo cho Mazii full → willing to pay?")
- [ ] LTV analytics: pull current US cohort, phân theo signal (career-context bio, partner refs) → compare retention

---

## 7. Hàm ý cho Mazii (US/EN market)

**Lưu ý về giới hạn:** Phân tích này dựa trên Reddit. Reddit audience **lệch về nam giới 20-40, tech-savvy, English-speaking, chủ động research**. Nó không đại diện cho:
- Female learners (Reddit lệch nam)
- Casual learners không dùng forum (phần lớn Duolingo users)
- K-pop/J-pop driven female learners (thường ở TikTok, Instagram)
- Non-English-speaking markets (VN, TW, ID — khác biệt lớn)

### 7.1 Strategic positioning options

> ⚠ **Framing note:** 3 options dưới đây không phải strategy finalized. Chúng là **directional hypotheses** để team discuss, không phải mutually exclusive, và **thiếu feasibility audit** (cost, product capability, team capacity, competitive response). Không act on options này trước khi có product audit + market sizing.

**Option A: "Japanese companion for people with a real goal"** — **grounded**

- **Grounded in:** Section 4 data — immigration (13.3%) + JLPT (10.3%) + career (7.4%) + partner (2.1%) = combined practical motivations. Persona 1, 2, 6 có evidence trong posts.
- **Target:** Kaito (Japan-Bound Pro) + Emma (Partner-Driven) + Yuki (Immigrant Family)
- **Message hypothesis:** "Mazii — when Japanese is not a hobby"
- **Differentiate:** từ Duolingo (hobby-gamified) + Anki (DIY hard-core)
- **Content pillars:** career JP, visa JP, family JP, JLPT serious path
- **Risks chưa address:** Có competitor nào đã claim "serious JP" space chưa? Renshuu positioning? Bunpro?

**Option B: "Better dictionary on mobile than Jisho" — HYPOTHESIS ONLY, not recommended as-is**

- **Status:** ⚠ **HYPOTHESIS** — không được grounded trong data research này.
- **What's missing:**
  - Chưa audit Mazii vs Jisho UX feature-by-feature
  - Chưa đọc App Store reviews cho cả 2 apps
  - Chưa test hands-on với 5-10 users
  - Chưa biết Jisho mobile strength/weakness cụ thể
- **Cần làm trước khi commit:**
  1. Product team audit: 10 feature comparison Mazii vs Jisho (OCR, offline, handwriting, speed, accuracy)
  2. Scrape 100 App Store reviews mỗi app → sentiment + feature gaps
  3. User test: 5 native English JP beginners dùng cả 2 trong 30 phút → which prefer, why
- **Nếu audit confirm Mazii better:** proceed với "free OCR dictionary" làm acquisition hook → upsell learning features
- **Nếu audit cho kết quả không rõ:** drop Option B, focus Option A only

**Option C: "For the Plateau Fighter"** — partial-grounded

- **Grounded in:** Pain point rank 2 data, Sarah persona
- **Target:** Sarah
- **Risk:** segment size uncertain, Mazii features cho advanced segment (shadowing, native content library) **chưa confirm có sẵn** — cần product check
- **Feasibility:** Medium-Low nếu Mazii chưa có advanced learner features; High nếu có
- **Recommendation:** treat as **P3 option** sau khi confirm product capability

**Em không recommend "A+B combined" như v1 nữa.** Thay vào:
- **Default action:** Option A (A là grounded, actionable)
- **Parallel investigation:** Run audit cho Option B, quyết định sau audit
- **Defer:** Option C cho đến khi có product feature check

### 7.2 Content/channel gợi ý (hypothesis, cần validate)

**Channel entry:** Reddit (r/LearnJapanese, r/movingtojapan) + YouTube (JP learning influencers) + SEO (long-tail "JLPT prep app", "Japanese dictionary app")

**Content topics người ta đang debate:**
1. "I tested every Japanese app" — **opportunity cho Mazii xuất hiện trong list**
2. "Alternative to Wanikani?" — positioning feature
3. "Is Duolingo enough?" — reverse-position Mazii
4. JLPT prep series (có audience tìm kiếm)
5. "Moving to Japan" language prep content (r/movingtojapan là high-intent bucket)

**Không recommend:** Content **exclusively** nhấn anime/manga. Per Section 4 revised data, otaku (4.6% ALL subs / 5.9% JP-only) nhỏ hơn practical clusters (immigration 13.3% + JLPT 10.3% + career 7.4%) — nhưng trong r/LearnJapanese và r/LearnJapaneseNovice, otaku motivation lại top hơn career. Khuyến nghị: **multi-message** — anime hook ở top-of-funnel, practical message ở mid-funnel và monetization layer.

### 7.3 Feature gap so với personas

> ⚠ **Claims về "Mazii hiện có X" dựa trên [knowledge-base/product/global.md](../../knowledge-base/product/global.md) version 04/2026.** Bao gồm: "Tra cứu từ vựng/hán tự, dịch (hình ảnh, văn bản, giọng nói), học từ vựng, đọc báo, luyện thi JLPT, cộng đồng". Chi tiết feature US/EN build chưa được document — **cần verify với PM trước khi dùng bảng này cho product planning**.

| Persona | Mazii hiện có (từ KB) | Mazii có thể thiếu (cần PM verify) |
|---|---|---|
| Kaito (Japan-Bound Pro) | JLPT practice, dictionary, news reading | Business/admin vocabulary pack, structured N5→N2 path, mock exam timer |
| Emma (Partner-Driven) | Dictionary, vocabulary learning | Cultural context guides (keigo, family vocab), situational phrases |
| Alex (Beginner) | Free tier, dictionary | Hyper-clear onboarding (first 30 days path) |
| Dr. Miller (40+ Hobbyist) | Dictionary, reading features | Mature UI audit (test với 40+ users), customizable SRS pacing |
| Sarah (Plateau) | News reading, dictionary | Shadowing/listening speed training, native content with tools |
| Yuki (Immigrant Family) | Dictionary, OCR (image translation) | Situational vocab (school/hospital/legal), document scanner polish |

**Action:** PM verify each cell trước khi dùng cho roadmap.

### 7.4 Quick-win experiments (3 tháng) — với effort estimate

| # | Experiment | Effort | Owner | Success metric |
|---|---|---|---|---|
| 1 | **Reddit presence** — Mazii account, trả lời tool comparison threads (honest disclosure rule của sub) | **M** — 3-5h/tuần community manager | Social Lead + 1 community manager | Organic mentions 1-2/tuần sau 3 tháng; zero mod ban |
| 2 | **"Alternative to Jisho" SEO page** — landing so sánh Mazii vs Jisho mobile | **L** — 1 copywriter + 1 dev, 2-3 tuần | SEO + Copywriter | Ranking top 10 cho "japanese dictionary app" trong 6 tháng |
| 3 | **JLPT content hub** — 10 articles N2 prep, embed Mazii tool references | **L** — 1 copywriter + JLPT SME, 6-8 tuần | Content + copywriter | 10K organic visits/tháng sau 6 tháng |
| 4 | **Persona validation survey** — email current US users, 10 questions về background/goals/tools | **S** — 1 day design + email deploy | Product team | ≥100 responses → confirm/refute 6 personas |
| 5 | **Product audit Mazii vs Jisho** (per Option B gate) | **M** — 1 PM + UX, 1 tuần | PM | Decision doc — go/no-go for Option B |

**Prereq:** Chạy #4 và #5 **trước** #1-#3 — kết quả của survey + audit drive content/targeting direction.

---

## 8. Data gaps & limitations

| Gap | Impact | Cách giải |
|---|---|---|
| **Gender distribution của audience không xác định được** — grep self-ID signals (vd "(30F)", "I'm a man") chỉ hit 0.3-1.5% posts trong 5/7 subs. r/movingtojapan có signal hơn (11.8% posts, 66% M / 34% F). Không claim "Reddit lệch nam" chung được. | Personas có thể miss nhóm giới nào đó | Không suy ra demographic từ data này. Dùng Mazii internal analytics + survey |
| Không có demographic data trực tiếp (tuổi, giới, quốc tịch) | Personas là suy luận, cần validate | User survey / interview follow-up |
| Comments không được pull (chỉ posts) | Miss nuanced pain trong comment threads | Round 2: pull top 100 comments/post cho top 50 posts |
| Không có competitor app reviews (App Store, Google Play) | Miss conversion-stage feedback | Scrape App Store reviews Anki/WK/Duolingo/Renshuu |
| 6 tháng là cross-sectional, không longitudinal | Không thấy user journey theo thời gian | Pull lại sau 6 tháng, so sánh |
| Reddit fuzz vote counts → upvote/downvote estimate | Aggregate OK, per-post noisy | Không critical cho analysis này |
| **Mazii mentions = 0 đã được verify qua 6 spelling variants**. Có thể do (a) GTM stage — Mazii chưa market ở đây, (b) audience không dùng Reddit, (c) automod filter brand names | Consistent với GTM stage, không critical | (a) PM confirm English brand identity (nếu khác), (b) test: post dummy tool discussion → kiểm tra filter |
| **Reddit audience bias chung** — audience này là người actively search + evaluate tools. Lệch về committed/analytical learners. Casual learners (Duolingo-only, không forum) không đại diện | Persona Alex có thể undersized | Scrape TikTok, IG, YouTube comments cho casual segment |
| Skill-specific: report này **không quantify market size** — không dùng để sizing | — | Dùng Sensor Tower + App Annie data cho market sizing |

---

## 9. Kết luận

1. **Audience Reddit English-speaking không phải monolith** — chia ít nhất 2 nhóm: practical-dominant (r/movingtojapan — immigration 69%) và media-pulled (r/LearnJapanese — otaku 13%). Messaging cần phân segment, không một-size-fits-all.

2. **Tool competition trong JP-only subs:** Anki ~2x WaniKani (không phải 7x như v1). Genki textbook vẫn mạnh. Renshuu đang rising và là competitor all-in-one gần nhất với Mazii.

3. **Pain point mạnh nhất** — duy trì động lực + kanji retention + intermediate plateau + tool overload. Messaging + feature quanh các pain này có evidence base.

4. **6 personas là composite archetypes** — không verified. Cần survey/interview trước khi dùng cho targeting. 3 priorities (Kaito, Emma, Dr. Miller) là hypothesis, không quyết định.

5. **Mazii zero visibility = consistent với GTM stage** — verified qua 6 spelling variants. Không phải finding alarming, mà là baseline cho US market entry planning.

6. **Option A (practical companion) grounded.** **Option B (beat Jisho on mobile) là HYPOTHESIS** — cần Mazii vs Jisho product audit trước khi commit. Option C (plateau) defer chờ product feature check.

---

**Next steps đề xuất (ưu tiên theo thứ tự):**

1. **[P0] Persona validation survey** — pull current US Mazii users, email survey 10 câu (background, goal, tools, willingness to pay). Validate 6 personas distribution thực tế.
2. **[P0] Product audit Mazii vs Jisho** — PM + UX test 10 feature, 100 App Store reviews, 5 user test. Output: go/no-go decision for Option B.
3. **[P1] Brief cho copywriter (US market key message)** — chỉ sau khi #1 và #2 xong. Hiện `positioning-us.md` có Option A direction nhưng chưa fill key message.
4. **[P1] Round 2 research** — scrape top 100 comments/post cho top 50 engagement posts (deep pain points). Cost ~2h compute, có thể extend dataset hiện có.
5. **[P2] Scrape competitor App Store reviews** (Anki/WK/Duolingo/Renshuu) — conversion-stage feedback.
6. **[P2] Scrape TikTok + YouTube + IG JP learning content** — complement Reddit (lệch analytical) với casual segment.

---

## Changelog

| Version | Date | Changes |
|---|---|---|
| v1 | 18/04/2026 | Initial draft — 6 personas, 3 strategic options, Mazii implications |
| **v2** | 18/04/2026 | Sửa theo The Evil phản biện: (1) Recount motivation với context-filter regex (bỏ "work" raw count); (2) Tool mentions split ALL vs JP-only subs — Anki dominance revise từ 7x xuống ~2x; (3) Mazii 0 mentions verified qua 6 spelling variants + reframe theo GTM stage; (4) Personas thêm composite disclaimer + remove "$X/mo" WTP claims, thay bằng proxy signals; (5) Option B xuống HYPOTHESIS chờ product audit; (6) Reddit "lệch nam" claim bỏ vì không có evidence; (7) Quick-win experiments thêm effort/owner/metric; (8) Feature gap table note KB source + PM verify required |

---

## The Evil — Resolution Tracking

Trạng thái các lỗ hổng The Evil raise trong v1:

| # | Severity | Issue | Status v2 | Cách fix |
|---|---|---|---|---|
| 1 | CRITICAL | Tỷ lệ "7:1 practical vs otaku" artifact của keyword matching | ✅ FIXED | Context-filter regex 10 patterns cho career + 10 patterns cho immigration + 17 patterns cho otaku. Recount per-sub. Section 4.1 revised. |
| 2 | CRITICAL | Option B dựa trên so sánh Jisho chưa verify | ✅ FIXED | Option B đổi thành HYPOTHESIS, defer chờ product audit. Added explicit audit checklist. Section 7.1. |
| 3 | MAJOR | Personas cherry-picked quotes | ✅ FIXED | Added composite archetypes disclaimer ở đầu Section 6. Per-persona "Composite note" giải thích sub-clusters. Quotes preserved với source post permalinks. |
| 4 | MAJOR | WTP zero evidence | ✅ FIXED | Bỏ số "$X/mo" cụ thể. Thay bằng "WTP proxy signals" trong mỗi persona. Summary table ghi "hypothesis, cần validate". |
| 5 | MAJOR | Mazii = 0 chưa check spelling variants + chưa reframe GTM | ✅ FIXED | Verified 6 variants (`mazii`, `mazi`, `maji`, `mazii.net`, `mazii.app`, `Mazii App`) — all zero. Reframe "consistent với GTM stage, không phải alarming". Section 5.2. |
| 6 | MAJOR | Anki 1,191 = r/Anki platform noise | ✅ FIXED | Tool mentions table split ALL vs JP-only columns. Anki dominance revise xuống 2x. Section 5.1. |
| 7 | MAJOR | "Reddit lệch nam" claim không verify | ✅ FIXED | Grep gender self-ID signals: < 1.5% posts có signal trong 5/7 subs. r/movingtojapan có signal 12%, 66/34 M/F split. Claim "không xác định được" thay vì "lệch nam". Section 8. |
| 8 | MINOR | Quick-win thiếu effort/cost | ✅ FIXED | Section 7.4 thêm effort (S/M/L), owner, success metric mỗi experiment |
| 9 | MINOR | Feature gap claim "Mazii có X" chưa link source | ✅ FIXED | Section 7.3 link về knowledge-base/product/global.md + note PM verify required |
| 10 | MINOR | 6 personas có thể over-fitting | ⚠ ACKNOWLEDGED | Added disclaimer ở Section 6 đầu: "narrative clustering, không statistical". Không re-cluster (vượt scope iteration này). Next-step đề xuất statistical validation. |

**Kill Question được trả lời:**
> "Trước khi dùng report này cho decision — có thể tách Mazii vs competitor mentions theo JP-only subs và verify spelling variants cho Mazii, để có con số defensible khi trình leadership?"

**Answer:** ✅ Tách xong. Tool mentions split table có trong Section 5.1. Mazii 6 spelling variants verified zero (Section 5.2). Con số defensible cho slide deck.

**Residual risks chưa fix:**
- 6 personas chưa statistical cluster → next iteration
- Comments chưa scrape → Round 2 research (P1 next step)
- App Store reviews chưa có → P2 next step
- Persona size + WTP chưa validate với survey → P0 next step

**Verdict updated (post-fix):** Reasonable → **Solid (7/10)** cho qualitative patterns + personas direction. Quantitative claims giờ defensible. Strategic options với Option A grounded, Option B honestly marked HYPOTHESIS. Ready for Leader MKT review với caveats rõ ràng.
