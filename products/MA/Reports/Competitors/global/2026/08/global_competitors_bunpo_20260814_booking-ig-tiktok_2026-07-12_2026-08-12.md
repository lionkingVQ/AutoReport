# Bunpo — Video Booking creator trên Instagram + TikTok (12/07 – 12/08/2026)

> **Report Date:** 14/08/2026
> **Period:** 12/07/2026 – 12/08/2026 (inclusive)
> **Scope:** Video "booking" = video nhắc đến Bunpo (bunpo.app) đăng trên **kênh creator** (KHÔNG phải kênh chính thức Bunpo), trên **Instagram + TikTok**
> **Nguồn:** Instagram — public permalink resolve (`social_extract.py`, `yt-dlp`, Playwright DOM). TikTok — **enumerate profile creator qua `yt-dlp --flat-playlist`** (không cần login), lọc caption chứa "bunpo" + ngày trong cửa sổ. Mọi con số view/like lấy trực tiếp từ payload công khai.
> **Phân tích bởi:** Claude (+ Codex chạy discovery Instagram)
> **Yêu cầu bởi:** Campaign Holder - AnhBTN
>
> **Độ phủ:** Instagram **63 video verify** / 7 creator. TikTok **91 video verify** / 6 creator (mỗi profile enumerate đủ playlist, không cắt ngắn). **Còn gap:** TikTok của **@studytomodachii** và **@withyu_daily** không resolve được (yt-dlp báo "unable to extract user ID" sau 9 lần thử/handle; web search không thấy handle TikTok của họ → có thể IG-only hoặc account chặn scraper). Chi tiết §6.

---

## TL;DR

1. **154 video booking in-window** trên 2 nền tảng: **Instagram 63** (7 creator) + **TikTok 91** (6 creator), tổng **8 creator** riêng biệt. Đây là mạng lưới creator affiliate quy mô lớn, không phải book KOL lẻ.
2. **TikTok là kênh booking LỚN HƠN Instagram** — 91 vs 63 video, **312.664 views + 33.654 likes** (TikTok), so với ~**175.743 likes** (IG). Creator đăng near-daily, nhiều người cross-post cả 2 nền tảng.
3. **Tính năng được book nổi bật nhất = AI hội thoại / AI Tutor "Video Call", nhân vật AI tên "Kiki".** Concept chủ đạo là **skit hài quanh cuộc hội thoại AI khó lường** — AI được nhân cách hóa thành nhân vật ("Bunpo"/"Kiki") biết cãi, tán tỉnh, hát, "diễn". Nhóm còn lại book **micro-lesson vocab/grammar** hằng ngày.
4. **Mẫu creator quan sát được lệch mạnh sang tiếng Trung:** 4/8 creator là Chinese (xixi, dailychinesewmish, nihaojojo, bellacmt), đông video + reach nhất; Japanese 2 (studytomodachii, manee.diary), Korean 1 (korean.onthego), đa ngôn ngữ Âu 1 (withyu). **Caveat cơ chế:** đây là **affiliate self-serve** (creator TỰ đăng ký, tự chọn ngôn ngữ) → phân bố này phản ánh **loại creator đã tham gia affiliate**, KHÔNG chứng minh được "Bunpo chủ động đẩy tiếng Trung / bỏ Japanese". Ngược lại, creator Japanese duy nhất resolve đủ (studytomodachii) lại **hiệu quả nhất** (IG 83% tổng like) → Japanese perform tốt, không phải bị bỏ. Thêm nữa mẫu IG discoverable còn thiếu (hashtag login-wall) nên độ lệch có thể do bias thu thập.
5. **Reach cực kỳ tập trung ở 2 outlier — phần còn lại là đuôi dài gần-zero.** Median thực: **IG 39 like/video** (53/63 video <500 like), **TikTok 916 views/video** (51/91 <1000 views). Hai điểm kéo toàn bộ mean: **@xixi_learnschinese** (67% tổng views TikTok / 25 video) và **@studytomodachii** (83% tổng like IG / 2 video AD viral 98K+47K). → Đừng đọc "mean" như sức mạnh kênh; kênh này là **1-2 lần trúng viral + rất nhiều video vài chục like/vài trăm view**.
6. **Disclosure quảng cáo không nhất quán:** chỉ **1/8 creator (studytomodachii)** ghi rõ nhãn "AD". Số còn lại chỉ dùng "ft. Bunpo" / "App Name: Bunpo" / tag "@Bunpo" / link bio — khớp mô hình **affiliate self-serve Creator Program** (40% commission, không code public) đã ghi ở kỳ trước.

> **Đính chính so với bản nháp đầu:** bản đầu kết luận "TikTok blocked, 0 video, cần session cookie" — **SAI**. Nguyên nhân thật: discovery qua hashtag/search bị CAPTCHA, nhưng **enumerate theo profile creator (yt-dlp --flat-playlist) chạy được không cần login**. Vì đã có sẵn danh sách creator từ Instagram, quét profile ra 91 video TikTok. Xem §6.

---

## 1. Tổng quan cross-platform theo creator

| Creator | IG video | TikTok video | Ngôn ngữ | Nhãn AD | Reach nổi bật | Concept chính |
|---|:---:|:---:|---|:---:|---|---|
| **@studytomodachii** | 10 | *chưa resolve* | Nhật | ✅ | IG **98.829 & 47.042 like** | AI custom roleplay (skit hài) |
| **@xixi_learnschinese** | 10 | **25** | Trung | ❌ | TikTok **208.788 views** | Study-vlog relatable (studytok) |
| **@dailychinesewmish** | 10 | **32** | Trung | ❌ | TikTok 41.866 views | AI conversation skit (Bunpo "diễn") |
| **@nihaojojo_** | 12 | **20** | Trung | ❌ | TikTok 25.846 views | Kiki AI hát + skit ngắn |
| **@withyu_daily** | 10 | *chưa resolve* | Anh/Pháp/Ý/TBN | ❌ | IG ~236 like | "Kiki AI" morning routine |
| **@bellacmt_polyglot** | 8 | **5** | Trung | ❌ | TikTok 3.722 views | Micro-lesson vocab |
| **@korean.onthego** | 3 | **8** | Hàn | ❌ | TikTok 31.707 views | Skit gợi ý món ăn (저메추) |
| **@manee.diary** | — | **1** | Nhật | ❌ | TikTok 735 views | Demo "Video Call với Kiki" |
| **Tổng** | **63** | **91** | — | 10 video | — | — |

**Đọc bảng:**
- **5 creator chạy cả 2 nền tảng** (bellacmt, dailychinesewmish, korean.onthego, nihaojojo, xixi) — cross-post nhưng **volume mỗi nền tảng khác nhau** (xixi TikTok 25 > IG 10; korean.onthego TikTok 8 > IG 3) → không phải mirror y hệt, mỗi kênh có nhịp riêng.
- **studytomodachii** = creator "chất lượng cao" duy nhất: nhãn AD minh bạch, engagement vượt trội (IG 98K+47K like). Gần "KOL thật" nhất.
- **xixi_learnschinese** = creator reach lớn nhất trên TikTok (208K views/25 video) — concept study-vlog viral tự nhiên.
- Còn lại là **micro-creator daily-drip** — đăng đều, engagement thấp–trung, gắn Bunpo như "app tài trợ hằng ngày". Đúng dấu hiệu **affiliate volume play**.

---

## 2. Tính năng nào được book (feature)

### 2.1 AI hội thoại / AI Tutor "Video Call" — **feature được book nhiều nhất**
- **Nhân vật AI của Bunpo tên "Kiki"** — gọi tên trực tiếp: xixi ("thanks to my partner **Kiki**"), nihaojojo ("teach **kiki** how to move on"), korean/withyu ("**Kiki** la IA de Bunpo"), manee.diary ("feature called **Video call** with **Kiki**").
- **studytomodachii** (IG): 8/10 video "**custom roleplay**" — hội thoại vai với AI ("Japanese AI vs Japanese AI", "why is my AI so flirty", "YAMETE KUDASAI").
- **dailychinesewmish** (TikTok): AI được nhân cách hóa thành "Bunpo" biết cãi/tán/diễn ("This is how Bunpo courts", "Too much honesty huh Bunpo?", "Spontaneous convo with this AI", "Chinese AI VS Chinese AI").
- **nihaojojo_**: "my AI can sing well", Kiki hát/tương tác.
- → Feature lõi = **luyện nói qua AI conversation/roleplay real-time** (Bunpo gọi là Video Call, dùng voice recognition). Đây là feature update lớn 08/07 kỳ trước — kỳ này được creator khuếch đại mạnh nhất.

### 2.2 Micro-lesson vocab/grammar (bài học nhỏ hằng ngày)
- **bellacmt_polyglot**: action verbs, fruits, colors (part 1-3), number expression — "ft. Bunpo".
- **xixi / dailychinesewmish**: hanzi writing, reading challenge, "Chinese Speaking Skill Test".
- **nihaojojo_**: Chinese song practice.
- → Feature = **khóa học vocab/grammar theo cấp** (core lesson), credit "App Name: Bunpo".

### 2.3 Feature KHÔNG được book trong kỳ
- Không có video book **JLPT test-prep / luyện đề** (dù Bunpo có N5-N1). Không creator nào tie vào **JLPT T8/2026**.
- Không book **streak/gamification** hay **one-time payment/pricing** (điểm mạnh Bunpo trên Reddit) làm concept chính.

---

## 3. Theo concept nào

4 concept chủ đạo (chung cho cả 2 nền tảng):

**C1 — Skit hài "AI khó lường" (flagship về feature).** studytomodachii (JP) + dailychinesewmish (CN) + nihaojojo (CN) + withyu (multi). AI nhân cách hóa thành nhân vật đi chệch hướng buồn cười — cãi, tán tỉnh, hát, "diễn", prank. Bán feature AI conversation bằng entertainment thay vì demo khô. → Concept này gắn trực tiếp với feature Video Call/Kiki.

**C2 — Study-vlog relatable / studytok (flagship về reach).** xixi_learnschinese. Skit tâm lý người học ("hot girls are learning chinese", "manifesting with delulu", "do you think learning chinese worth the pain?", "china is waiting for YOU"). App đứng nền, plug mềm "App Name: Bunpo". → Concept reach cao nhất (nhiều video 10K–41K views), viral tự nhiên qua cảm xúc người học.

**C3 — "Kiki AI" bạn đồng hành đời thường.** withyu + korean.onthego + manee.diary. Nhân cách hóa Kiki vào routine (morning routine, gợi ý món ăn tối/trưa 저메추/점메추, video call). Bán AI như "người bạn học", không phải công cụ.

**C4 — Vocab-drip micro-lesson.** bellacmt + phần dailychinesewmish/nihaojojo. Mỗi video dạy 1 cụm từ nhỏ (màu/trái cây/động từ/bài hát/hanzi), credit Bunpo. Giá trị = tần suất + phủ hashtag SEO (`#learnchinese #studytok`), không phải viral.

**Ngôn ngữ theo concept:** Chinese thống trị cả video-count lẫn reach (xixi + dailychinesewmish + nihaojojo + bellacmt); Japanese 2 creator (studytomodachii + manee.diary); Korean + đa ngôn ngữ Âu mỗi mảng 1 creator. **Không quy độ lệch này thành "ý chí chiến lược Bunpo"** — với model affiliate self-serve, đây là kết quả **creator nào tự đăng ký**, không phải Bunpo phân bổ (xem TL;DR #4).

---

## 4. Danh sách đầy đủ — TikTok (91 video, in-window)

| Creator | Ngày | Views | Likes | Caption (rút gọn) | URL |
|---|---|---:|---:|---|---|
| @bellacmt_polyglot | 2026-07-19 | 1049 | 67 | Learn 3 new action verbs in Chinese — ft. Bunpo | https://www.tiktok.com/@bellacmt_polyglot/video/7664229225746009374 |
| @bellacmt_polyglot | 2026-07-21 | 591 | 39 | Colours in Chinese (Part-1) — ft. Bunpo | https://www.tiktok.com/@bellacmt_polyglot/video/7665008147211275550 |
| @bellacmt_polyglot | 2026-07-24 | 761 | 45 | try this guys! ft. Bunpo | https://www.tiktok.com/@bellacmt_polyglot/video/7666080126118972702 |
| @bellacmt_polyglot | 2026-07-25 | 578 | 26 | More colours in Chinese (Part-3) ft. Bunpo | https://www.tiktok.com/@bellacmt_polyglot/video/7666477575601917214 |
| @bellacmt_polyglot | 2026-07-26 | 743 | 46 | time to start learning Chinese — start with Bunpo | https://www.tiktok.com/@bellacmt_polyglot/video/7666839705476025630 |
| @dailychinesewmish | 2026-07-12 | 593 | 38 | I'm really trying my best, Bunpo | https://www.tiktok.com/@dailychinesewmish/video/7661539341222645013 |
| @dailychinesewmish | 2026-07-13 | 328 | 19 | He's so sarcastic | https://www.tiktok.com/@dailychinesewmish/video/7661922772288818453 |
| @dailychinesewmish | 2026-07-14 | 693 | 23 | Here we go again, Bunpo | https://www.tiktok.com/@dailychinesewmish/video/7662309657062526229 |
| @dailychinesewmish | 2026-07-15 | 812 | 47 | POV: Bunpo lets you introduce yourself in Chinese | https://www.tiktok.com/@dailychinesewmish/video/7662667407349124373 |
| @dailychinesewmish | 2026-07-16 | 469 | 27 | Weird | https://www.tiktok.com/@dailychinesewmish/video/7663057200981495060 |
| @dailychinesewmish | 2026-07-17 | 15700 | 1108 | Who's gonna calm them down? | https://www.tiktok.com/@dailychinesewmish/video/7663423057226206485 |
| @dailychinesewmish | 2026-07-18 | 461 | 32 | Spontaneous convo with this AI | https://www.tiktok.com/@dailychinesewmish/video/7663797304633068821 |
| @dailychinesewmish | 2026-07-19 | 978 | 56 | And for the round 2 | https://www.tiktok.com/@dailychinesewmish/video/7664173567805967636 |
| @dailychinesewmish | 2026-07-20 | 320 | 22 | Bunpo's Chinese Speaking Skill Test | https://www.tiktok.com/@dailychinesewmish/video/7664524837557128469 |
| @dailychinesewmish | 2026-07-21 | 6561 | 275 | Too much honesty huh, Bunpo? | https://www.tiktok.com/@dailychinesewmish/video/7664903716859858196 |
| @dailychinesewmish | 2026-07-22 | 1277 | 43 | Why teasing Bunpo is so cringe? (aitrend) | https://www.tiktok.com/@dailychinesewmish/video/7665258175112711445 |
| @dailychinesewmish | 2026-07-23 | 425 | 22 | Is that really the reason, Bunpo? | https://www.tiktok.com/@dailychinesewmish/video/7665640874415590676 |
| @dailychinesewmish | 2026-07-24 | 359 | 16 | Bunpo is talking non-sense these days | https://www.tiktok.com/@dailychinesewmish/video/7665974287194492180 |
| @dailychinesewmish | 2026-07-25 | 454 | 20 | I swear, Bunpo knows what he was doing | https://www.tiktok.com/@dailychinesewmish/video/7666377347414625556 |
| @dailychinesewmish | 2026-07-26 | 256 | 9 | My AI got carried by her emotion | https://www.tiktok.com/@dailychinesewmish/video/7666761475892989204 |
| @dailychinesewmish | 2026-07-27 | 430 | 19 | Bunpo just do everything you ask! (aitrend) | https://www.tiktok.com/@dailychinesewmish/video/7667076717881707797 |
| @dailychinesewmish | 2026-07-28 | 321 | 18 | Bunpo is a good actor! | https://www.tiktok.com/@dailychinesewmish/video/7667495846119869717 |
| @dailychinesewmish | 2026-07-29 | 330 | 16 | Bunpo is motivating us all! | https://www.tiktok.com/@dailychinesewmish/video/7667882097129950485 |
| @dailychinesewmish | 2026-07-30 | 271 | 10 | Is Bunpo still an AI? (AItrend) | https://www.tiktok.com/@dailychinesewmish/video/7668255969171885333 |
| @dailychinesewmish | 2026-07-31 | 2350 | 93 | Bunpo thinks it's cringe? | https://www.tiktok.com/@dailychinesewmish/video/7668567281143794965 |
| @dailychinesewmish | 2026-08-01 | 962 | 50 | You start practicing your Hanzi skills | https://www.tiktok.com/@dailychinesewmish/video/7668938045546073365 |
| @dailychinesewmish | 2026-08-02 | 1582 | 61 | Chinese AI VS Chinese AI (AIfunny) | https://www.tiktok.com/@dailychinesewmish/video/7669317746995432725 |
| @dailychinesewmish | 2026-08-03 | 438 | 31 | The table has turned with Bunpo | https://www.tiktok.com/@dailychinesewmish/video/7669674903825698069 |
| @dailychinesewmish | 2026-08-04 | 412 | 22 | This is how Bunpo courts | https://www.tiktok.com/@dailychinesewmish/video/7670066184653491477 |
| @dailychinesewmish | 2026-08-05 | 271 | 22 | Who is the real Bunpo? (aitrend) | https://www.tiktok.com/@dailychinesewmish/video/7670414377836694805 |
| @dailychinesewmish | 2026-08-06 | 918 | 19 | This Chinese sentence is so painful | https://www.tiktok.com/@dailychinesewmish/video/7670806221359779092 |
| @dailychinesewmish | 2026-08-07 | 830 | 33 | This is a cute Chinese sentence | https://www.tiktok.com/@dailychinesewmish/video/7671156566329920789 |
| @dailychinesewmish | 2026-08-08 | 311 | 17 | Consistency is key | https://www.tiktok.com/@dailychinesewmish/video/7671536332270832916 |
| @dailychinesewmish | 2026-08-09 | 33 | 4 | Fart prank on Bunpo | https://www.tiktok.com/@dailychinesewmish/video/7671885200577613077 |
| @dailychinesewmish | 2026-08-10 | 1444 | 51 | Bunpo just kinda accepted it | https://www.tiktok.com/@dailychinesewmish/video/7672308588261461268 |
| @dailychinesewmish | 2026-08-11 | 607 | 23 | Practicing simple Chinese characters with Bunpo | https://www.tiktok.com/@dailychinesewmish/video/7672665640657980693 |
| @dailychinesewmish | 2026-08-12 | 670 | 19 | What is this Bunpo thinking? | https://www.tiktok.com/@dailychinesewmish/video/7673031017464368405 |
| @korean.onthego | 2026-07-13 | 4991 | 325 | Don't wait for my call — @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7661807503126170900 |
| @korean.onthego | 2026-07-14 | 2163 | 122 | Would you rather (Korean skit) | https://www.tiktok.com/@korean.onthego/video/7662218308292300053 |
| @korean.onthego | 2026-07-15 | 8546 | 513 | 미안 — @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7662843608894065940 |
| @korean.onthego | 2026-07-18 | 5578 | 244 | @Bunpo: Learn languages (funny) | https://www.tiktok.com/@korean.onthego/video/7663685087430528276 |
| @korean.onthego | 2026-07-22 | 3614 | 235 | 고맙다고 — @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7665347665722526996 |
| @korean.onthego | 2026-07-24 | 2459 | 149 | 저메추: 치즈 닭갈비 — @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7665926324942343445 |
| @korean.onthego | 2026-07-28 | 3149 | 210 | Yummy — @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7667608453145283860 |
| @korean.onthego | 2026-08-10 | 1207 | 50 | @Bunpo: Learn languages | https://www.tiktok.com/@korean.onthego/video/7672254151627230485 |
| @manee.diary | 2026-07-21 | 735 | 22 | I give up (learnjapanese) | https://www.tiktok.com/@manee.diary/video/7664972882509827346 |
| @nihaojojo_ | 2026-07-12 | 375 | 21 | i lyou | https://www.tiktok.com/@nihaojojo_/video/7661654787078966549 |
| @nihaojojo_ | 2026-07-13 | 586 | 37 | who love this song? | https://www.tiktok.com/@nihaojojo_/video/7661999097427135764 |
| @nihaojojo_ | 2026-07-14 | 8878 | 113 | my AI can sing well | https://www.tiktok.com/@nihaojojo_/video/7662314096368323861 |
| @nihaojojo_ | 2026-07-15 | 916 | 82 | i miss you | https://www.tiktok.com/@nihaojojo_/video/7662685765318610196 |
| @nihaojojo_ | 2026-07-16 | 902 | 57 | can someone teach kiki how to move on | https://www.tiktok.com/@nihaojojo_/video/7663067207626132757 |
| @nihaojojo_ | 2026-07-17 | 9897 | 94 | you are really good | https://www.tiktok.com/@nihaojojo_/video/7663390277733780756 |
| @nihaojojo_ | 2026-07-18 | 918 | 26 | i like to play (chineselearning) | https://www.tiktok.com/@nihaojojo_/video/7663839701580664084 |
| @nihaojojo_ | 2026-07-19 | 786 | 59 | i love you (chinesesong) | https://www.tiktok.com/@nihaojojo_/video/7664217903427882261 |
| @nihaojojo_ | 2026-07-20 | 324 | 30 | i love u (chinesesong) | https://www.tiktok.com/@nihaojojo_/video/7664554461444033813 |
| @nihaojojo_ | 2026-07-21 | 700 | 30 | 😘😘 | https://www.tiktok.com/@nihaojojo_/video/7664926601271971093 |
| @nihaojojo_ | 2026-07-22 | 689 | 20 | em… something is off | https://www.tiktok.com/@nihaojojo_/video/7665287469318917396 |
| @nihaojojo_ | 2026-07-23 | 736 | 21 | what?? | https://www.tiktok.com/@nihaojojo_/video/7665661314303331604 |
| @nihaojojo_ | 2026-07-24 | 33 | 3 | hah | https://www.tiktok.com/@nihaojojo_/video/7666110597255384340 |
| @nihaojojo_ | 2026-07-26 | 31 | 3 | so sad :( (chinesesong) | https://www.tiktok.com/@nihaojojo_/video/7666844794131402005 |
| @nihaojojo_ | 2026-07-26 | 17 | 2 | love sekebon | https://www.tiktok.com/@nihaojojo_/video/7666769732418178325 |
| @nihaojojo_ | 2026-07-27 | 23 | 3 | can yuu?? (chinesesong) | https://www.tiktok.com/@nihaojojo_/video/7667162813424553237 |
| @nihaojojo_ | 2026-07-28 | 9 | 2 | baby (chinesesong) | https://www.tiktok.com/@nihaojojo_/video/7667531625386757396 |
| @nihaojojo_ | 2026-08-02 | 12 | 3 | #bunpo | https://www.tiktok.com/@nihaojojo_/video/7669444657847242004 |
| @nihaojojo_ | 2026-08-06 | 4 | 2 | lah | https://www.tiktok.com/@nihaojojo_/video/7670919173496704276 |
| @nihaojojo_ | 2026-08-07 | 10 | 2 | wait what | https://www.tiktok.com/@nihaojojo_/video/7671299240248839444 |
| @xixi_learnschinese | 2026-07-15 | 6162 | 637 | thanks to my partner Kiki teaching me these words | https://www.tiktok.com/@xixi_learnschinese/video/7662656248004758797 |
| @xixi_learnschinese | 2026-07-16 | 633 | 31 | SHI SHI SHI — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7663042783736876302 |
| @xixi_learnschinese | 2026-07-17 | 34400 | 5384 | keep going, china is waiting for YOU — Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7663514071425158413 |
| @xixi_learnschinese | 2026-07-18 | 3357 | 326 | don't give up y'all — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7663883830637497614 |
| @xixi_learnschinese | 2026-07-19 | 2629 | 345 | lucky not taking gaokao irl — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7664240248460725518 |
| @xixi_learnschinese | 2026-07-20 | 41000 | 7415 | sorry we're different — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7664616807885540621 |
| @xixi_learnschinese | 2026-07-21 | 10300 | 1022 | hot girls are learning chinese — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7664977351297535246 |
| @xixi_learnschinese | 2026-07-22 | 1541 | 202 | manifesting fluency one day — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7665393697248316686 |
| @xixi_learnschinese | 2026-07-23 | 3709 | 460 | what's the purpose of learning chinese? — Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7665722598575197453 |
| @xixi_learnschinese | 2026-07-24 | 14100 | 1930 | with all my blood sweat and tear — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7666127770396757261 |
| @xixi_learnschinese | 2026-07-25 | 970 | 137 | flashback The First Frost (skit) | https://www.tiktok.com/@xixi_learnschinese/video/7666479253524958477 |
| @xixi_learnschinese | 2026-07-26 | 5975 | 708 | feeling like a chinese girl study for gaokao — Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7666766498169392398 |
| @xixi_learnschinese | 2026-07-27 | 1237 | 101 | learning bcs you want to hits different | https://www.tiktok.com/@xixi_learnschinese/video/7667200555252485390 |
| @xixi_learnschinese | 2026-07-28 | 2593 | 213 | this is my plan A now — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7667601140057443597 |
| @xixi_learnschinese | 2026-07-29 | 7810 | 1265 | anyone learn chinese together?? — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7667964608883330318 |
| @xixi_learnschinese | 2026-07-30 | 9986 | 893 | manifesting with delulu — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7668323934823025934 |
| @xixi_learnschinese | 2026-07-31 | 1952 | 111 | writing hanzi feels aesthetic — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7668703121320856845 |
| @xixi_learnschinese | 2026-08-01 | 1059 | 54 | WHY MY FYP KEEPS GIVING ME THIS — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7669074787079146765 |
| @xixi_learnschinese | 2026-08-02 | 3147 | 485 | learning chinese worth the pain? — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7669388181422329101 |
| @xixi_learnschinese | 2026-08-03 | 18000 | 2309 | iykyk — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7669815257967201550 |
| @xixi_learnschinese | 2026-08-05 | 30300 | 4078 | I use Bunpo App to learn chinese until speaking with AI | https://www.tiktok.com/@xixi_learnschinese/video/7670431198400892173 |
| @xixi_learnschinese | 2026-08-05 | 1145 | 75 | warm reminder for chinese learners — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7670349430851243277 |
| @xixi_learnschinese | 2026-08-07 | 2286 | 166 | double kill — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7671133465508613389 |
| @xixi_learnschinese | 2026-08-09 | 2964 | 250 | pls help — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7672048136130415885 |
| @xixi_learnschinese | 2026-08-12 | 1533 | 89 | can you read this? — App Name: Bunpo | https://www.tiktok.com/@xixi_learnschinese/video/7673167781034003726 |

---

## 5. Danh sách đầy đủ — Instagram (63 video, in-window)

| Creator | Ngày | Like | AD | Concept | URL |
|---|---|---:|:--:|---|---|
| @bellacmt_polyglot | 2026-07-19 | 17 | - | Chinese action verbs | https://www.instagram.com/bellacmt_polyglot/reel/Da-dnFBvasG/ |
| @bellacmt_polyglot | 2026-07-20 | 14 | - | Chinese fruit vocabulary | https://www.instagram.com/bellacmt_polyglot/reel/DbBJLGsN7AK/ |
| @bellacmt_polyglot | 2026-07-21 | 14 | - | Chinese colors part 1 | https://www.instagram.com/bellacmt_polyglot/reel/DbD3B-oxeEV/ |
| @bellacmt_polyglot | 2026-07-22 | 10 | - | Chinese colors part 2 | https://www.instagram.com/bellacmt_polyglot/reel/DbGPBVjPovk/ |
| @bellacmt_polyglot | 2026-07-23 | 18 | - | Chinese number expression | https://www.instagram.com/bellacmt_polyglot/reel/DbI0rE_vIbb/ |
| @bellacmt_polyglot | 2026-07-24 | 44 | - | Chinese beginner exercise | https://www.instagram.com/bellacmt_polyglot/reel/DbLT1CstpSO/ |
| @bellacmt_polyglot | 2026-07-25 | 18 | - | Chinese colors part 3 | https://www.instagram.com/bellacmt_polyglot/reel/DbOFHLpPTSq/ |
| @bellacmt_polyglot | 2026-07-26 | 9 | - | Bunpo Chinese app CTA | https://www.instagram.com/bellacmt_polyglot/reel/DbQloIkvmnk/ |
| @dailychinesewmish | 2026-08-03 | 126 | - | Chinese lesson with Bunpo | https://www.instagram.com/dailychinesewmish/reel/DbkQTnohsCb/ |
| @dailychinesewmish | 2026-08-04 | 64 | - | Chinese AI conversation | https://www.instagram.com/dailychinesewmish/reel/Dbm9_paBgYJ/ |
| @dailychinesewmish | 2026-08-05 | 35 | - | Bunpo AI trend | https://www.instagram.com/dailychinesewmish/reel/DbpYqySh_H9/ |
| @dailychinesewmish | 2026-08-06 | 32 | - | Chinese lesson with Bunpo AI | https://www.instagram.com/dailychinesewmish/reel/DbsGnK9hHOV/ |
| @dailychinesewmish | 2026-08-07 | 40 | - | Chinese sentence lesson | https://www.instagram.com/dailychinesewmish/reel/Dbuitgfha7N/ |
| @dailychinesewmish | 2026-08-08 | 12 | - | Chinese practice with Bunpo AI | https://www.instagram.com/dailychinesewmish/reel/DbxLcR0hkAS/ |
| @dailychinesewmish | 2026-08-09 | 33 | - | Chinese AI prank | https://www.instagram.com/dailychinesewmish/reel/Dbzl2jkBqr7/ |
| @dailychinesewmish | 2026-08-10 | 38 | - | Chinese AI conversation | https://www.instagram.com/dailychinesewmish/reel/Db2h3pyh3BP/ |
| @dailychinesewmish | 2026-08-11 | 27 | - | Hanzi practice | https://www.instagram.com/dailychinesewmish/reel/Db5A3CRhQCP/ |
| @dailychinesewmish | 2026-08-12 | 39 | - | Chinese AI conversation | https://www.instagram.com/dailychinesewmish/reel/Db7i2x6hrzm/ |
| @korean.onthego | 2026-07-24 | 3 | - | Korean dinner rec (저메추) | https://www.instagram.com/korean.onthego/reel/DbKO01LtAyM/ |
| @korean.onthego | 2026-07-28 | 3 | - | Kiki AI Korean food rec (점메추) | https://www.instagram.com/korean.onthego/reel/DbVxy9uiTWJ/ |
| @korean.onthego | 2026-08-10 | 3 | - | Korean practice with Bunpo | https://www.instagram.com/korean.onthego/reel/Db2GsPit1Qz/ |
| @nihaojojo_ | 2026-07-19 | 42 | - | Chinese song practice | https://www.instagram.com/nihaojojo_/reel/Da-ZELgvexP/ |
| @nihaojojo_ | 2026-07-20 | 31 | - | Chinese song practice | https://www.instagram.com/nihaojojo_/reel/DbAuVNOPgvS/ |
| @nihaojojo_ | 2026-07-21 | 31 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbDUDaQPNCL/ |
| @nihaojojo_ | 2026-07-22 | 7 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbFzzboSf3j/ |
| @nihaojojo_ | 2026-07-23 | 51 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbIZ1tBv1Xg/ |
| @nihaojojo_ | 2026-07-24 | 19 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbLhlGFv9jw/ |
| @nihaojojo_ | 2026-07-25 | 76 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbNzPbFPSia/ |
| @nihaojojo_ | 2026-07-26 | 28 | - | Chinese song practice | https://www.instagram.com/nihaojojo_/reel/DbQlbPCP3f2/ |
| @nihaojojo_ | 2026-07-27 | 89 | - | Chinese song practice | https://www.instagram.com/nihaojojo_/reel/DbS0mbLv6t2/ |
| @nihaojojo_ | 2026-07-28 | 52 | - | Chinese song practice | https://www.instagram.com/nihaojojo_/reel/DbVYYu_PhK7/ |
| @nihaojojo_ | 2026-08-06 | 10 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/Dbs4wxcvsNG/ |
| @nihaojojo_ | 2026-08-07 | 22 | - | Bunpo Chinese skit | https://www.instagram.com/nihaojojo_/reel/DbvhfdlvevJ/ |
| @studytomodachii | 2026-07-18 | 47.042 | ✅ | Japanese custom roleplay | https://www.instagram.com/studytomodachii/reel/Da7sdsXPQ12/ |
| @studytomodachii | 2026-08-02 | 197 | ✅ | Japanese custom roleplay | https://www.instagram.com/studytomodachii/reel/DbiS4UFPNr1/ |
| @studytomodachii | 2026-08-03 | 4.935 | ✅ | Japanese custom roleplay | https://www.instagram.com/studytomodachii/reel/Dbk7zwtvlpG/ |
| @studytomodachii | 2026-08-04 | 224 | ✅ | Japanese words with Bunpo | https://www.instagram.com/studytomodachii/reel/DbnZVrdv72i/ |
| @studytomodachii | 2026-08-05 | 98.829 | ✅ | Japanese AI custom roleplay | https://www.instagram.com/studytomodachii/reel/DbqK2jpvDG8/ |
| @studytomodachii | 2026-08-06 | 799 | ✅ | Japanese AI custom roleplay | https://www.instagram.com/studytomodachii/reel/DbsdD7FPfYj/ |
| @studytomodachii | 2026-08-07 | 806 | ✅ | Japanese AI custom roleplay | https://www.instagram.com/studytomodachii/reel/DbvLwi6v6vc/ |
| @studytomodachii | 2026-08-08 | 1.913 | ✅ | Japanese AI conversation | https://www.instagram.com/studytomodachii/reel/Dbx2jatvmhc/ |
| @studytomodachii | 2026-08-10 | 107 | ✅ | Japanese custom roleplay | https://www.instagram.com/studytomodachii/reel/Db28YItP6Gi/ |
| @studytomodachii | 2026-08-12 | 516 | ✅ | Japanese AI custom roleplay | https://www.instagram.com/studytomodachii/reel/Db8I2mKv8WB/ |
| @withyu_daily | 2026-07-23 | 39 | - | Kiki AI morning routine | https://www.instagram.com/withyu_daily/reel/DbIKzgQi1ib/ |
| @withyu_daily | 2026-07-23 | 14 | - | Bunpo AI morning routine (PT2) | https://www.instagram.com/withyu_daily/reel/DbJprZ6iplA/ |
| @withyu_daily | 2026-07-24 | 13 | - | Bunpo AI morning routine (PT3) | https://www.instagram.com/withyu_daily/reel/DbL-r3KiHw3/ |
| @withyu_daily | 2026-08-04 | 37 | - | English practice with Bunpo AI | https://www.instagram.com/withyu_daily/reel/DbnD6eOiLrq/ |
| @withyu_daily | 2026-08-05 | 7 | - | Language practice with Bunpo AI | https://www.instagram.com/withyu_daily/reel/Dbpl6aOitQU/ |
| @withyu_daily | 2026-08-05 | 35 | - | Spanish/French vocabulary | https://www.instagram.com/withyu_daily/reel/DbrIUhmi-aa/ |
| @withyu_daily | 2026-08-06 | 30 | - | Italian practice with Bunpo | https://www.instagram.com/withyu_daily/reel/DbsOCn_C7ji/ |
| @withyu_daily | 2026-08-10 | 47 | - | French nationality quiz | https://www.instagram.com/withyu_daily/reel/Db32DP7xt_f/ |
| @withyu_daily | 2026-08-10 | 8 | - | French nationality quiz | https://www.instagram.com/withyu_daily/reel/Db333J1RKXg/ |
| @withyu_daily | 2026-08-10 | 6 | - | Italian practice with Bunpo AI | https://www.instagram.com/withyu_daily/reel/Db3zbVVRRm0/ |
| @xixi_learnschinese | 2026-07-30 | 895 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/Dba4-btOJH-/ |
| @xixi_learnschinese | 2026-07-31 | 48 | - | Hanzi writing | https://www.instagram.com/xixi_learnschinese/reel/Dbdg6gdugQZ/ |
| @xixi_learnschinese | 2026-08-01 | 161 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/DbgFxAiut7q/ |
| @xixi_learnschinese | 2026-08-02 | 264 | - | Chinese study motivation | https://www.instagram.com/xixi_learnschinese/reel/DbiRHWDT4u0/ |
| @xixi_learnschinese | 2026-08-03 | 6.349 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/DblXxRvubTg/ |
| @xixi_learnschinese | 2026-08-07 | 10.750 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/DbuR0rXOkxj/ |
| @xixi_learnschinese | 2026-08-07 | 66 | - | Chinese learning reminder | https://www.instagram.com/xixi_learnschinese/reel/DbuWJGfOt07/ |
| @xixi_learnschinese | 2026-08-07 | 340 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/DbuoGfnufH-/ |
| @xixi_learnschinese | 2026-08-09 | 103 | - | Chinese study skit | https://www.instagram.com/xixi_learnschinese/reel/Db0uyLXOLeW/ |
| @xixi_learnschinese | 2026-08-12 | 106 | - | Chinese reading challenge | https://www.instagram.com/xixi_learnschinese/reel/Db8ftr7ubUJ/ |

**Đã loại trừ:** `@studytomodachii/Db-syiHP5ou` (13/08, ngoài cửa sổ), `@dailychinesewmish/Db-Bph2RL7B` (13/08), `@dailychinesewmish/Damz8WuB2XU` (10/07, trước cửa sổ), `@bunpo__app/...` (account chính thức).

---

## 6. Bản đồ năng lực + đính chính phương pháp (DELTA-RCA)

**Đính chính:** bản nháp đầu kết luận "TikTok blocked, cần session cookie" là **SAI**. Đã chạy DELTA-RCA + bằng chứng cứng để sửa:

- **Quan sát của bản đầu** (Codex): hashtag/search/Creative Center TikTok đều CAPTCHA/403 → *tương thích* với "TikTok chặn" nhưng **không chứng minh** — Codex chưa thử đường **enumerate theo profile creator**.
- **Delta thật:** `yt-dlp --flat-playlist` trên **URL profile creator** trả về **đầy đủ playlist** (view/like/ngày/caption) **không cần login**. Bằng chứng cứng: 6 profile enumerate đủ (playlist_count = số video trả về), lọc ra 91 video Bunpo in-window.
- **Nhánh bị falsify:** "cần session cookie" (profile-enum chạy không auth) + "0 video tồn tại" (thấy 91 video thật).

| Cơ chế | Trạng thái | Ghi chú / lỗi nguyên văn |
|---|---|---|
| **TikTok profile enumerate (`yt-dlp --flat-playlist @handle`)** | **✅ Chạy** | Trả đủ playlist + view/like/date/caption, không cần cookie. Đây là đường dùng để lấy 91 video. |
| TikTok resolve 1 URL lẻ (`tiktok_extract.py`, oEmbed) | ✅ Chạy | Verify từng video khi cần. |
| TikTok hashtag/search (requests/Playwright/yt-dlp) | ❌ Chặn | CAPTCHA slider; `/api/search/general/full/` body rỗng `''`; hashtag `playlist_count:0`. **Không cần dùng** vì đã có đường profile. |
| TikTok Creative Center / Commercial Content Library | ❌/vô dụng | HTTP 403; ô search là username, gõ "bunpo" gửi `query:""`. |
| Instagram permalink resolve (`social_extract.py`/yt-dlp/Playwright) | ✅ Chạy | Caption + author + date + like. Spot-check `@studytomodachii/Da7sdsXPQ12` khớp 100% (47.042 like + 525 comment). |
| Instagram hashtag/tagged discovery | ❌ Chặn | "Login required" / redirect login. Discovery IG dựa web search + profile DOM. |
| TikTok profile @studytomodachii, @withyu_daily | ⚠️ Chưa resolve | yt-dlp: "unable to extract secondary user ID" sau 9 lần thử/handle; web search không thấy handle TikTok của họ. **Có thể IG-only, hoặc account chặn scraper.** |

**Gap còn lại (cụ thể):** chỉ 2 mục — TikTok của **@studytomodachii** (creator AD quan trọng nhất, IG 145K like) và **@withyu_daily**. Để lấp: cần 1 URL video TikTok bất kỳ của họ (rồi dùng `tiktokuser:channel_id`), hoặc xác nhận họ không có TikTok. Không ảnh hưởng 6 creator còn lại (đã enumerate đủ).

---

## 7. Hàm ý cho Mazii

> **Lưu ý đọc phần này:** đây là **quan sát định hướng, chưa phải kết luận nhân quả**. Metric đo được là view/like (proxy audience-size của creator), **KHÔNG phải install/CPI** — mọi phát biểu về "hiệu quả booking" chỉ vững tới mức proxy đó cho phép. Muốn ra quyết định phân bổ ngân sách thật cần xin thêm CTA-click/install từ affiliate.

1. **Virality ở đây bám CREATOR, KHÔNG bám CONCEPT — đừng nhân rộng concept ra micro-creator và kỳ vọng viral.** Bằng chứng ngay trong data: cùng concept AI roleplay, studytomodachii viral (98K/47K) nhưng dailychinesewmish (median ~450 view) + withyu (median ~30 like) gần như không nổi; ngược lại video reach cao nhất (xixi 41K view) là **study-vlog relatable**, không phải AI roleplay. Biến số thắng = **creator có sẵn audience + đầu tư sản xuất**, không phải format. → Nếu Mazii book, tiêu chí chọn creator (follower/engagement nền) quan trọng hơn việc ép concept. **Điều kiện disprove:** nếu một micro-creator mới (không audience sẵn) làm AI roleplay mà vẫn viral đều → giả thuyết này sai.
2. **TikTok là nơi Bunpo có nhiều booking + reach hơn IG** (91 vs 63 video; TikTok median 916 view vs IG median 39 like) — Mazii nên soi TikTok, không chỉ IG/FB. (Đây là phát biểu về **độ phủ quan sát được**, không phải khẳng định Bunpo "ưu tiên" TikTok — 2 creator IG-only chưa resolve được TikTok.)
3. **Về ngôn ngữ — 2 cách đọc, chưa phân định được, KHÔNG rút action một chiều:**
   - (a) Bunpo chủ động đẩy Chinese / bỏ Japanese; HOẶC (b) affiliate self-serve nên chỉ phản ánh creator Chinese tự đăng ký nhiều hơn, cộng bias thu thập IG.
   - Data nghiêng (b): creator Japanese duy nhất (studytomodachii) hiệu quả nhất, và JLPT-serious vốn khó lên format entertainment-skit nên ít creator chọn — tức **kênh creator-affiliate không convert JLPT**, không phải "Bunpo bỏ ngỏ JLPT".
   - → **Chưa đủ cơ sở khuyến nghị Mazii "chiếm khoảng trống JLPT"** chỉ từ report này. Muốn dùng, phải test trước: kênh creator-affiliate có convert được audience JLPT-serious không?
4. **Mô hình = affiliate self-serve pay-per-conversion** (40% commission, chi phí biên micro-creator ~0) — **KHÔNG áp logic "vài creator chất lượng > nhiều micro" của booking curated trả-trước.** Trong model này giữ cả lớp micro-creator là hợp lý: chi phí ~0, bảo hiểm variance viral, phủ hashtag SEO. Bài học đúng cho Mazii nếu làm affiliate: **chuẩn hóa theo install/creator, đừng so like tuyệt đối**; đừng cắt "sàn" micro-creator chỉ vì like thấp.
5. **Nhân cách hóa AI thành nhân vật ("Kiki"/"Bunpo" biết cãi, hát, tán tỉnh)** giúp creator dễ làm skit hài quanh feature AI — đây là quan sát về **format sản xuất dễ nhân rộng** (nhiều creator dùng được), tách khỏi câu hỏi virality ở điểm 1.

---

## 8. Nguồn dữ liệu thô

- Instagram JSON (67 entry, 63 booking + loại trừ): `scratchpad/bunpo_booking_2026-07-12_2026-08-12.json`
- TikTok JSON (91 video, dedup + verify): `scratchpad/tt_bunpo_final.json`
- Script enumerate TikTok: `scratchpad/tt_scan.py` + `tt_retry.py` + `tt_final.py`
- Mọi con số view/like/ngày lấy trực tiếp từ payload công khai TikTok/Instagram (không phải suy đoán).
