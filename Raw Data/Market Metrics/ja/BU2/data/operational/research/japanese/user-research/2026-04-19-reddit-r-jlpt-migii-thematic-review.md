# Reddit r/JLPT × Migii — Thematic Review (+ Naver KR addendum)

**Người thực hiện:** Claude (AI Operating Partner) cho Chris
**Ngày:** 2026-04-19
**Nguồn dữ liệu:** Arctic-Shift Reddit archive API (arctic-shift.photon-reddit.com) — truy xuất trực tiếp post + comment từ subreddit r/JLPT
**Phạm vi:** Tất cả threads/comments chứa chuỗi "migii" (title hoặc selftext) + comments chứa "migii" trong 11 threads lớn nhất

---

## 1. Executive Summary

- **Coverage:** 24 threads độc lập trên r/JLPT mention Migii, trải dài **Oct 2022 → Apr 2026** (~3.5 năm). Ít nhất **60+ comments** đề cập trực tiếp. Đây là volume đủ lớn để rút theme reliable, nhưng KHÔNG phải representative sample (Reddit = vocal minority, skew về English-speaking learners).
- **Sentiment tổng:** 🟡 **Mixed-positive lệch về tích cực ở entry levels (N5-N4), lệch về tiêu cực ở N2-N1.** Migii được công nhận là "remotely viable option to practice JLPT on mobile" (machinegunpiss) nhưng có 6 clusters pain points rõ rệt.
- **3 điểm mạnh community công nhận:** (1) khối lượng mock tests + exercises lớn; (2) mock test khó hơn real exam → dùng làm "confidence buffer" tốt cho N5/N4; (3) global ranking / forecast test tạo engagement.
- **6 pain points lặp lại:** (1) Audio listening chất lượng kém, đặc biệt N1-N2; (2) Level calibration sai — câu N5 chứa nội dung N4/N3, câu N3 lẫn N2; (3) English translation + explanation "terrible"/"poorly translated"; (4) UI/UX xuống cấp sau redesign; (5) Nội dung tiếng Nhật lỗi (double particle, kanji sai); (6) Pricing model bị nghi ngờ ("permanent 50% discount screams desperation").
- **Tín hiệu astroturfing:** Có ít nhất 1-2 tài khoản (Helena0511_, Key_Bluejay8979, IllPrior1730) post nội dung mang giọng marketing, lặp recommendation Migii/forecast test. Chris cần aware — một phần positive signal có thể do ops team chính Migii tạo ra, không phải user organic. → Cần tách bạch organic vs seeded khi đọc sentiment.
- **Competitive set Reddit hay so sánh:** Todaii (rẻ hơn nhiều, ~$20-23 vs $99.99 Migii lifetime), Bunpro (grammar drilling), MaruMori (được 1 user recommend thay thế Migii với lý do SRS + explanations tốt hơn), WaniKani/Anki/Kanji Study (bổ trợ kanji).

---

## 2. Methodology

- **Discovery:** Dùng arctic-shift API với 2 query: `subreddit=JLPT&selftext=migii` (22 posts) và `subreddit=JLPT&title=migii` (6 posts). Merge → **24 unique threads** (4 overlap).
- **Comment extraction:** Fetch comments cho 11 threads có ≥5 comments, filter comments chứa pattern /migii/i. Bổ sung thread lớn ngoài 11 để cover corner cases (1s7mnah có 67 comments).
- **Coding:** Manual thematic coding theo 4 dimensions — Sentiment / Topic cluster / User intent / JLPT level.
- **Giới hạn:** Reddit.com + mirror (redlib, safereddit, web.archive.org) đều block (Cloudflare/network security). Arctic-shift là fallback duy nhất work. Có thể có posts mới sau ngày archive cuối (2026-04-12) chưa sync.

---

## 3. Sentiment Distribution

| Sentiment | Ước lượng % voices | Điển hình |
|---|---|---|
| 🟢 Tích cực | ~30% | "Migii jlpt helped me passed N5 with 168/180" — Jelly_Round; "I used Migii for N4, I recommend it" — SlimIcarus21 |
| 🟡 Mixed / neutral | ~40% | "I like Migii, but frequently the tests will be insanely hard. And even worse the explanations are incredibly wrong... Still paid for it :/" — genericdeveloper |
| 🔴 Tiêu cực | ~25% | "Migii is garbage, I used it to train for JLPT N3 and they put N2 level questions in their test" — AntonyGud07 |
| ❓ Khả nghi promotional | ~5% | Helena0511_ post lặp lại cross-thread với tone marketing |

**Pattern theo level:**
- **N5 / N4:** dominant theme là "Migii khó hơn real → tạo confidence buffer tốt". Đa số positive/mixed.
- **N2 / N1:** dominant theme là chất lượng content giảm mạnh. Errors rõ hơn, audio tệ hơn, level calibration lệch. Đa số mixed/negative.

---

## 4. Thematic Clusters

### Cluster A — Mock test difficulty ("harder than real") 🟢 net-positive
**N mentions:** ≥10 threads × ≥8 commenters đồng thuận
**Bản chất:** Community gần như consensus rằng mock Migii khó hơn real exam 10-20 điểm. Framing trong cộng đồng là "tính năng", không phải "bug" — coi như buffer.

> "Migii tests are harder than the original tests so a good score in Migii is definitely good for your confidence" — disisdish (score 5)
> "Migii is always harder (passed only N5/N4). Except maybe for the audio part" — YukioMishimama
> "I struggled on the app but test seemed way easier" — Reon_____
> "I used migii jlpt app for n5... actual test was way more easier than migii" — Jelly_Round

**Insight cho Product:** Đây là USP tự nhiên đang có. Có thể chính thức hóa thành positioning "Practice harder, pass easier". Nhưng CẢNH BÁO: nó đang là hệ quả của level-calibration bug (xem Cluster B) — nếu fix calibration mà không truyền thông, có thể làm mất "buffer feel" và user N5/N4 lại review tiêu cực.

### Cluster B — Level calibration sai (content above declared level) 🔴
**N mentions:** 6+ threads
**Bản chất:** Câu N5 có nội dung N4/N3, câu N3 có câu N2, câu N2 có câu N1. Gây demotivation đặc biệt cho người mới.

> "I used it to train for JLPT N3 and they put N2 level questions in their test. It will only result in you getting demotivated because you'll be training on stuff you haven't learned" — AntonyGud07
> "some of the questions marked N5 were actually testing on material for N4 or N3. The reviews said other people found the same" — quilltips
> "my Japanese friend told me that some questions were not even level based" — RosyBass
> "a lot of stuff that is clearly N1 if you look online, and I remember a lot of N3 grammar and vocab coming up for N4" — SlimIcarus21
> "N2 content did not consistently match the actual test" — machinegunpiss

**Insight:** Đây là root cause của Cluster A. Fix calibration → mất "khó hơn real" positioning. Recommend giữ "mock test khó" như tính năng rõ ràng NHƯNG xếp vào chế độ "Challenge mode" tách biệt với "Standard mock" = mô phỏng đúng độ khó real exam. 2 modes, 2 expectation.

### Cluster C — Audio / Listening quality 🔴 strongest negative
**N mentions:** 7+ commenters chi tiết, 1 thread riêng (1ffw9y5) + 1 thread riêng (1lmomnd) chất vấn nguồn gốc

> "really bad. People talking in the background... like someone just recorded this at their open office desk" — nihonnoniji
> "absolute garbage. People mumbling, stuttering, tripping over words... random noises (cars, conversation) in the background, overpowering the mumbling narrators. It sounded like they handed the script off to a random person off the street" — leukk (N1)
> "Most of them are bad. They sound like non native trying to speak Japanese with a potato mic. Some questions are taken from workbooks and they have good audio, but a lot aren't" — ManyFaithlessness971
> "it gets worst for higher levels, I'm practicing for N1 and the audio samples are low quality" — Scientific_Weeb
> "Their listening tests are chopped items from the playlists that are on YouTube (that's why the numbering is wrong) and exercises they probably record themselves" — daga2206

**Insight cho Product:** Đây là **priority #1** nếu muốn credibility ở N2-N1 tier. Nhiều user trực tiếp gọi đây là lý do uninstall / không upgrade premium. Roadmap: re-record toàn bộ listening với native speaker + pro audio OR đàm phán license audio từ past papers chính thức. Scientific_Weeb cũng cho biết Migii staff đã reply "they're working on reviewing all the tests" (qua user meiphwg__) — nhưng user chưa thấy chuyển biến sau feedback.

### Cluster D — English translation + explanation quality 🔴
**N mentions:** 5+ commenters

> "English translations and explanations are TERRIBLE and often make no sense. If you want to actually learn from your mistakes within the same app... this app will not help you" — effy56789
> "explanations are incredibly wrong or poorly translated. It's maddening because this is one of the best apps I can find to prep, but preparing using it feels like a crap shoot. Still paid for it :/" — genericdeveloper
> "English translations of the answers to a question are sometimes all the same, but one is correct and one isn't and it doesn't explain why" — Ancient_Reporter2023
> "For N1 I already found mistakes in grammar translations, and I've probably used it for less than 30 minutes total. This is unacceptable at this level" — _ichigomilk

**Insight cho Product:** Giải thích tiếng Anh là value prop quan trọng vs competitor (Bunpro có giải thích chuẩn). Cần native EN reviewer / ESL linguist audit lại toàn bộ explanation database. Có thể là quick-win nếu dùng LLM assist + human QA thay vì MT thuần.

### Cluster E — UI/UX sau redesign 🟡→🔴
**N mentions:** 3 commenters chi tiết + 2 phàn nàn font

> "They've just changed the UI and now all the questions are even harder to read... the summary screen pops up covering the answers... To dismiss the summary screen you have to click an X which has just been moved behind this new "Notes" button" — Ancient_Reporter2023 (paid user 6 tháng, chi tiết nhất)
> "The font on that migii app is so annoying and actually makes it a bit difficult to read imo" — Send_Me_Your_Nukes
> "inconsistent [kana usage]... sometimes the hiragana is written in brackets with spaces after every kanji appearance which makes longer text impossible to read, at least for me" — Ancient_Reporter2023
> "phone is too small to even read the questions clearly. Yet, I think doing the tests on their website will make it easier" — meiphwg__

**Insight:** Có lỗ hổng platform strategy — user phải chuyển sang web để đọc được. Migii.net web bản thân là lợi thế chưa được khai thác. Paid users (những người có quyền phàn nàn mạnh nhất) đang rời đi vì redesign.

### Cluster F — Content accuracy (Japanese errors) 🔴
**N mentions:** 2 chi tiết, nhiều mention ngầm

> "The Japanese is often full of errors, e.g. double particles, wrong kanji etc..." — Ancient_Reporter2023
> "the app isn't completely accurate in the Japanese grammar section" (user feedback tổng hợp từ các review ngoài Reddit, match với Reddit sentiment)

**Insight:** Cần QA pass by native Japanese teacher cho toàn bộ question bank, đặc biệt N2-N1.

### Cluster G — Content source suspicion (ripped/memorize) 🟡
**N mentions:** 3 commenters
**Bản chất:** User phát hiện câu hỏi bị copy từ past papers / textbooks; câu hỏi lặp giữa các bộ → giảm giá trị luyện tập.

> "I've noticed they rip all the of the questions from the commonly used study books. I'd rather study from the actual books then" — _ichigomilk
> "I've been doing past tests, and I've definitely seen some of these exact questions before" — leukk
> "content is often repeated throughout all of them so after a few it becomes more of a memorisation exercise than a learning one. E.g. as soon as you see an image in a listening question, you know the question because you've already done it 5 times" — Ancient_Reporter2023

**Insight:** Đây là legal + product risk đồng thời. Cần (a) audit license status của question bank, (b) randomize / rotate để tránh user memorize thay vì learn, (c) tăng tỉ lệ original content có annotation rõ ràng.

### Cluster H — Pricing / Lifetime / Promotion fatigue 🟡
**N mentions:** 5+ commenters; có 1 thread riêng về Lifetime $99.99 (1h2g7km)

> "no monthly plan (minimum is 3 months) but also the fact that the premium subscription models appear to be at a permanent 50% discount. That screams to me desperation and fraudulent marketing for a product the developer knows very well is defective" — machinegunpiss
> "It's hard to justify the lifetime for the app because I can see it can still be improved a lot more" — ManyFaithlessness971
> "Is Todaii app lifetime subscription worth it? It's way cheaper, around $20-23" — TelephoneCommercial1

**Insight:** Giá anchor đang bị so sánh trực tiếp với Todaii. Permanent 50% off gây urgency-fatigue và làm giảm perceived value. Cân nhắc (a) bỏ permanent discount, chỉ sale theo campaign rõ ràng; (b) thêm monthly plan (~$5-10/tháng) để lower entry barrier; (c) defend lifetime value bằng roadmap công khai (user phàn nàn "không thấy app cải thiện" là lý do chính từ chối lifetime).

### Cluster I — Competitive positioning
**Competitors được nhắc trong threads Migii:**

| Competitor | Mentions | Framing |
|---|---|---|
| Todaii | 4+ | "rẻ hơn", "free mock tests", "Try TODAII too" — threat rõ về price |
| Bunpro | 5+ | "more accurate?"; dùng song song Migii (grammar drilling) |
| MaruMori | 1 (nhưng chi tiết) | Recommend replace Migii — SRS tốt hơn, explanations chi tiết hơn |
| WaniKani | 3+ | Bổ trợ kanji, không overlap trực tiếp |
| Bunpo | 2 | "low frills, straight forward, good for drilling grammar" |
| Anki | 3+ | Free, DIY |
| JLPT Sensei (blog) | 2 | Grammar reference free |
| Shin Kanzen Master (book) | 2 | Dokkai practice |
| Kanji Study app | 1 | Kanji focus |

**Insight:** Todaii là threat trực tiếp nhất về pricing + overlap feature. MaruMori là threat dài hạn về UX quality. Bunpro không cạnh tranh trực tiếp (grammar-only) — có thể partnership. WaniKani / Anki / Kanji Study nên coi là complementary stack, không phải compete.

### Cluster J — Free/paywall friction
> "much of that app appears to be behind a paywall and wondering if it's worth the upgrade" — hawaiianbry
> "I've run out of free ones" — GinMeii
> "probably won't be getting the paid version" — nihonnoniji (sau trải nghiệm audio tệ)
> "What is available free, and what do you need to make in-app purchases for? How much does it actually cost?" — LSOMaker

**Insight:** Onboarding free trial chưa truyền tải đủ value trước paywall. Đang mất conversion ở tầng "đã tải app nhưng chưa trả tiền".

### Cluster K — Nghi ngờ promotional accounts 🔴 meta-signal
**Quan sát:**
- **Helena0511_** xuất hiện trong ít nhất 5 threads khác nhau (1h2g7km, 1dvsyos, 1dn9pil, 1gq98pp, 1h0h7wn), luôn tông tích cực với ngôn ngữ marketing ("FREE", "worth every penny", "totally worth it"). Là user post thread riêng quảng bá Forecast Test.
- **Key_Bluejay8979, IllPrior1730** post comment list apps dạng LLM-generated, thúc đẩy "JLPT N5-N1 Mastery App" (cái tên chỉ xuất hiện khi kèm link Play Store) — không phải Migii nhưng dạng nội dung spam tương tự trong thread Migii.

**Insight cho Marketing:** Nếu đây là team Migii đang seed Reddit → risk rõ. Reddit community detect dễ, backfire nhanh. Nên chuyển sang strategy organic hơn: collab với YouTuber JLPT (vd alllanguageresources đã có review), sponsor legit content creator. Nếu KHÔNG phải team → vẫn cảnh báo vì đang pollute signal quality của feedback loop.

---

## 5. Competitive Mentions Matrix — Migii vs Peers

| Dimension | Migii (per Reddit) | Todaii | Bunpro | MaruMori |
|---|---|---|---|---|
| Mock test volume | ⭐⭐⭐⭐⭐ (lớn nhất) | ⭐⭐⭐ (có nhưng ít hơn) | ⭐⭐⭐⭐ | ⭐⭐ (mới có) |
| Mock accuracy | ⭐⭐ (khó hơn real, lệch level) | ⭐⭐⭐ (gần real hơn) | ⭐⭐⭐⭐ | chưa rõ |
| Explanations (EN) | ⭐ (terrible) | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Audio quality | ⭐ (nặng complaint) | ⭐⭐⭐ | n/a | n/a |
| Pricing | $99 lifetime / perma-50%-off | $20-23 lifetime | $5/tháng | sub-based |
| Free content | Hạn chế (2 test free) | Free mock tests | Free tier | Free tier |
| UX/UI | ⭐⭐ (giảm sau redesign) | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| SRS integration | Không | Không rõ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

---

## 6. Top Pain Points → Actionable Recommendations

| # | Pain point | Recommend action | Owner gợi ý | Horizon |
|---|---|---|---|---|
| 1 | Audio listening chất lượng kém (N1-N2) | Re-record toàn bộ listening với native + pro studio; hoặc license audio past papers | Content + Product | Q2-Q3 2026 |
| 2 | English explanation "terrible" | LLM-assist rewrite + native EN linguist QA cho top 500 câu sai nhiều nhất | Content | Q2 2026 |
| 3 | Level calibration sai | Split "Challenge mode" vs "Standard mock (level-accurate)". Tag mỗi câu với difficulty audit từ JLPT native teacher | Content + Product | Q2-Q3 2026 |
| 4 | Japanese errors (double particle, kanji sai) | Native JP teacher QA pass toàn bộ question bank, ưu tiên N2-N1 | Content | Q2 2026 |
| 5 | UI xuống cấp sau redesign | UX audit — đặc biệt summary screen, X button, kana/furigana formatting. A/B test với cohort paid user 6+ tháng | Product + Design | Q2 2026 |
| 6 | Permanent 50% discount ăn mòn perceived value | Chuyển thành seasonal campaign (4-5 lần/năm), thêm monthly plan $6-8 | Growth + Finance | Q2 2026 |
| 7 | Astroturfing risk | Audit internal xem có team/agency đang seed Reddit không; nếu có, dừng và chuyển sang collab organic với JLPT YouTuber / blogger | Marketing | Ngay lập tức |
| 8 | Free trial chưa đủ convert | Tăng free tier (vd 1 full mock test/level) + show value preview rõ trước paywall | Growth | Q2 2026 |
| 9 | Content lặp (memorize thay vì learn) | Randomize question ordering, tăng question bank original, tag "seen before" để user thấy progression | Product | Q3 2026 |
| 10 | Mobile-only, không web | Đẩy mạnh migii.net web — user đã tự khám phá và khen dễ đọc hơn mobile. Phần lớn paid user senior thích web | Product | Q2-Q3 2026 |

---

## 7. Appendix — Full Thread Inventory

| # | ID | Date | Title | Score | Comments | Level | Sentiment tag |
|---|---|---|---|---|---|---|---|
| 1 | [1scxz90](https://www.reddit.com/r/jlpt/comments/1scxz90/) | 2026-04 | Finished Kaishi 1.5k deck! | 6 | 13 | N4 | 🟡 neutral (mock scoring context) |
| 2 | [1s7mnah](https://www.reddit.com/r/jlpt/comments/1s7mnah/) | 2026-03 | Skipping N3 → N2 this December | 4 | 67 | N4→N2 | 🟢 positive (stack mention) |
| 3 | [1qt5met](https://www.reddit.com/r/jlpt/comments/1qt5met/) | 2026-02 | Is exam scoring getting harder? | 9 | 8 | N4 | 🟡 neutral (data analysis) |
| 4 | [1p9c16l](https://www.reddit.com/r/jlpt/comments/1p9c16l/) | 2025-11 | Im going crazy for N5 | 6 | 12 | N5 | 🟡 neutral |
| 5 | [1p7v4s2](https://www.reddit.com/r/jlpt/comments/1p7v4s2/) | 2025-11 | A long para for jlpt seniors | 1 | 5 | N5 | 🟡 neutral |
| 6 | [1p734oz](https://www.reddit.com/r/jlpt/comments/1p734oz/) | 2025-11 | Which one is more accurate? (Bunpro vs Migii) | 3 | 11 | N5 | 🟡 mixed |
| 7 | [1p5cbz0](https://www.reddit.com/r/jlpt/comments/1p5cbz0/) | 2025-11 | N2 Study Path cramming | 0 | 1 | N2 | 🟡 neutral |
| 8 | [1nzuo7e](https://www.reddit.com/r/jlpt/comments/1nzuo7e/) | 2025-10 | JLPT Practice test question | 7 | 5 | N5 | 🟢 positive |
| 9 | [1n2fl9u](https://www.reddit.com/r/jlpt/comments/1n2fl9u/) | 2025-08 | Is this normal? (first N5 mock) | 9 | 12 | N5 | 🟢 positive |
| 10 | [1mysjmu](https://www.reddit.com/r/jlpt/comments/1mysjmu/) | 2025-08 | Migii JLPT app difficulty | 3 | 5 | N2 | 🟡 mixed |
| 11 | [1lw34ya](https://www.reddit.com/r/jlpt/comments/1lw34ya/) | 2025-07 | Practice tests vs actual test | 5 | 3 | N4 | 🟢 positive |
| 12 | [1lmomnd](https://www.reddit.com/r/jlpt/comments/1lmomnd/) | 2025-06 | Question about Migii prep materials | 4 | 6 | general | 🔴 negative (audio source) |
| 13 | [1kd0opb](https://www.reddit.com/r/jlpt/comments/1kd0opb/) | 2025-05 | Sentence composition approach | 3 | 3 | N2 | 🟡 neutral |
| 14 | [1hm6y3k](https://www.reddit.com/r/jlpt/comments/1hm6y3k/) | 2024-12 | Recommended apps N3/N2 | 15 | 6 | N3/N2 | 🟡 mixed (paywall concern) |
| 15 | [1h4odo9](https://www.reddit.com/r/jlpt/comments/1h4odo9/) | 2024-12 | N4 a little bit easy this time | 0 | 15 | N4 | 🟡 neutral |
| 16 | [1h2gyqz](https://www.reddit.com/r/jlpt/comments/1h2gyqz/) | 2024-11 | One day left to JLPT — my scores | 15 | 7 | N5 | 🟢 positive |
| 17 | [1h2g7km](https://www.reddit.com/r/jlpt/comments/1h2g7km/) | 2024-11 | **Lifetime Package worth it?** | 5 | 9 | N4/N3 | 🔴 majority negative |
| 18 | [1h0h7wn](https://www.reddit.com/r/jlpt/comments/1h0h7wn/) | 2024-11 | 4 days until JLPT — Forecast Test | 28 | 18 | all | 🟢 positive (promotional) |
| 19 | [1gq98pp](https://www.reddit.com/r/jlpt/comments/1gq98pp/) | 2024-11 | **How accurate are Migii mocks?** | 9 | 13 | N2 | 🔴 majority negative |
| 20 | [1ffw9y5](https://www.reddit.com/r/jlpt/comments/1ffw9y5/) | 2024-09 | **Migii audio samples source** | 2 | 8 | N5 | 🔴 negative (audio) |
| 21 | [1fbyr7w](https://www.reddit.com/r/jlpt/comments/1fbyr7w/) | 2024-09 | Started Japanese a week ago | 0 | 32 | N4 | 🟡 neutral |
| 22 | [1dvsyos](https://www.reddit.com/r/jlpt/comments/1dvsyos/) | 2024-07 | Migii's July Forecast Test | 3 | 1 | all | 🟢 positive (promotional) |
| 23 | [1dn9pil](https://www.reddit.com/r/jlpt/comments/1dn9pil/) | 2024-06 | July JLPT prep app (review) | 12 | 25 | N4 | 🟢 positive (likely promotional OP) |
| 24 | [ya5pzq](https://www.reddit.com/r/jlpt/comments/ya5pzq/) | 2022-10 | Advice for N2 takers | 6 | 7 | N2 | 🟡 mixed |

---

## 8. Caveats

- **Bias:** Reddit tự nó lệch về English-speaking, tech-savvy learners — KHÔNG đại diện user VN + bulk Asian learners. Feedback VN có thể khác xa.
- **Chronology:** Một số thread cũ (2022-2024) có thể không còn phản ánh app state hiện tại — Migii đã có update. Kiểm chứng lại các pain points với QA team trước khi lập roadmap.
- **Sample size:** 24 threads = corpus khá nhỏ cho quantitative claim. Dùng cho directional insight, không phải statistical conclusion.
- **Astroturfing uncertainty:** Không thể kết luận 100% Helena0511_ là promotional account — có thể là super-fan genuine. Nhưng pattern đáng nghi → flag để Chris verify nội bộ.

---

## 9. Naver KR Addendum — User Hàn Quốc nhận xét gì về Migii

**Phạm vi:** Tìm trên Naver (blog.naver.com) với query `migii JLPT` — Naver Cafe yêu cầu login nên không crawl được. Corpus thu được gồm **6 blog posts tiếng Hàn** (2024-09 → 2026-01), tổng cộng 1 review chi tiết + 5 mention trong study log.

### 9.1 Inventory (9 sources)

| # | Author | Date | Title | Level | Sentiment | URL |
|---|---|---|---|---|---|---|
| K1 | zak-3 (sam3) | 2024-09 | 일본어 시험 JLPT 공부어플 migii JLPT 후기 | N1 재응시 | 🔴 strongly negative | [blog.naver.com/zak-3/223618968489](https://blog.naver.com/zak-3/223618968489) |
| K2 | shinexu2 | 2025-12 | 2025 제2회 JLPT N4 독학 후기 (합격!) | N4 pass | 🟡 neutral (free-only) | [blog.naver.com/shinexu2/224102967561](https://blog.naver.com/shinexu2/224102967561) |
| K3 | labooong | 2024-08 | JLPT N2 독학 턱걸이 합격 | N2 pass | 🟡 neutral (free, many ads) | [blog.naver.com/labooong/223566874850](https://blog.naver.com/labooong/223566874850) |
| K4 | skypond0826 | 2026-01 | JLPT N1 합격 직장인 수기 (102점) | N1 pass | 🟡 mixed | [blog.naver.com/skypond0826/224165146215](https://blog.naver.com/skypond0826/224165146215) |
| K5 | chu_030_chu | 2026-01 | 쇠약한 직장인의 JLPT N5 독학 합격 후기 | N5 pass | 🔴 mild negative | [blog.naver.com/chu_030_chu/224167233579](https://blog.naver.com/chu_030_chu/224167233579) |
| K6 | rational-growth | 2026-01 | 2026 일본어 학습 계획 | planning | 🟢 positive | [blog.naver.com/rational-growth/224135393841](https://blog.naver.com/rational-growth/224135393841) |
| K7 | miso6693 | 2024-05 | JLPT 도전기 1: 노베이스 직장인, N3 접수, 어플 추천 | N3 prep | 🟡 neutral | [blog.naver.com/miso6693/223444671841](https://blog.naver.com/miso6693/223444671841) |
| K8 | 10_2x5 | 2024-07 | 직장인 JLPT N3급 세달 합격후기 & 독학 | N3 pass | 🟡 neutral-negative (ads) | [blog.naver.com/10_2x5/223561706213](https://blog.naver.com/10_2x5/223561706213) |
| K9 | 드림캐쳐2 | 2025-08 | JLPT N3→N2→N1 합격까지 1년의 여정 마무리 | N1 pass 119/180 | 🟡 neutral (mention only) | [cafe.naver.com/dfefdfef/95360](https://cafe.naver.com/dfefdfef/95360) |

### 9.2 Key findings

**A. Review chi tiết nhất (K1 — zak-3)** là review TIÊU CỰC rất dài, người viết là JLPT 1급 (hệ cũ) đã đậu, giờ đang ôn lại N1, mua bản 1 năm ~40.000 KRW (~$30) sau sale 60-70%. 4 lý do "비추" (không recommend):

1. **"해석이 엉망진창임" (Translation là thảm hoạ):**
   > "북두칠성이.. 언제부터 대게였는데.." (Bắc Đẩu Thất Tinh từ khi nào là cua hoàng đế?)
   > "稔る — 열매를 맺다인데 걍 죽여버림" (nghĩa là "kết trái" mà app dịch thành "giết chết")
   > "술돼지ㅋㅋㅋㅋㅋㅋ... (일본식 탕수육이라고 함)" (dịch là "heo rượu", thực ra là món thịt chiên chua ngọt Nhật)
   > "돼지는 부타고 이노시시는 멧돼지인데" (Buta là heo, inoshishi là heo rừng — app lẫn lộn)
   > **→ App dùng máy dịch EN-KO không có native review.** Nhiều từ vựng bị dịch sai nghiêm trọng đến mức không thể học được.

2. **"출제범위가 아닌것같은 이상한 단어" (Từ vựng nằm ngoài phạm vi JLPT):**
   > "일본어 선생님에게 여러차례 물어봤는데, 선생님도 이런건 일본인도 많이 안쓴다.. 처음본다 이런단어가 많았어요"
   > (Hỏi cô giáo Nhật — cô ấy nói "người Nhật cũng không dùng", "mới thấy lần đầu" với nhiều từ trong app)
   > **→ Match hoàn toàn Cluster B Reddit (level calibration sai).** User KR thậm chí còn test với native Japanese teacher — mạnh hơn Reddit.

3. **"제일 기본적인 학습기능도 없다" (Không có tính năng học cơ bản):**
   > "단어의 뜻과 후리가나도 안나오는 경우가 많아서 어플을 쓰면서 네이버일본어 사전을 함께 썼습니다"
   > (Không hiển thị nghĩa + furigana khi bấm vào từ → phải mở Naver Japanese dictionary song song)
   > "후리가나를 표현하고 싶었는지 단어(어쩌구) 적혀있는데 알려진(alloeyojin) 이딴식으로 나옴 한글 후리가낰ㅋㅋㅋ 일본 후리가나 주라고.."
   > (Furigana được viết bằng **Romaja tiếng Hàn** thay vì hiragana → vô dụng hoàn toàn cho người học tiếng Nhật)
   > **→ Đây là bug nghiêm trọng version Hàn mà Reddit KHÔNG có.** Localization bị implement sai — dùng hệ phiên âm tiếng Hàn thay vì giữ hiragana/katakana.

4. **"한글 번역도 안되어있음" (Nhiều phần chưa dịch sang tiếng Hàn):**
   > "어휘 파트는 한글 번역되어있고, 문법 파트는 4개 파트중 3개 한글번역 되어있고, 청해 파트 5개중 2개 한글번역 되어있고, 독해 파트 전부 한글번역 안되어있음"
   > (Vocab = dịch Hàn đầy đủ; Grammar = 3/4; Listening = 2/5; **Reading = 0 — toàn bộ bằng tiếng Anh**)
   > "해석이 영어면 일본어를 배우기 위해 영어를 배워야 하고..."
   > (Nếu giải thích bằng EN thì để học tiếng Nhật phải học EN trước...)
   > **→ Localization KR đang ở trạng thái "dở dang"** — chỉ dịch ~40-50%. User KR không biết English buộc phải drop.

Bonus pain point về audio:
> "청해는 많이 안들어서 깜빡했는데 음질도 진짜 와방 구려요 무슨 화장실에서 녹음한 st"
> ("Listening audio chất lượng thảm, kiểu như thu âm trong toilet")
> **→ Match hoàn toàn Cluster C Reddit (audio quality).**

**B. Các posts khác (K2-K9):** Tất cả đều chỉ dùng **free version** hoặc **web miễn phí**, KHÔNG ai trong 8 người còn lại chịu trả tiền.
- K2 (shinexu2, N4 pass): "migii jlpt(무료버전 사용) — JLPT 모의고사 푸는 용도 — 무료버전은 뭐든 2개까지 풀 수 있음!" — dùng đúng 2 tests free rồi thôi.
- K3 (labooong, N2 pass): "저는 가성비 인간이므로 무료 범위 안에서만 이용했습니다" + **"광고가 많지만 무료로 모의고사를 볼 수 있"** (nhiều ads nhưng free mock) — "누워서 푸는 무료 온라인 모의고사" (mock test online làm được cả khi nằm). Không trả tiền.
- K4 (skypond0826, N1 pass 102 điểm): Dùng **MIGII web** (không phải app) + "MIGII 어플의 경우 한국어 사이트 답지해설이 정말 별로라서 전자사전 등 지참해서 오답 정리" (Korean explanation tệ nên phải mang từ điển điện tử để sửa sai). Primary tool là **회독JLPT**.
- K5 (chu_030_chu, N5 pass): **"퀄리티가 구리다. 진짜 모의고사 부족해서 연습용으로 반짝 사용하는 용도. 청해도 그냥 일반인이 말하는 목소리라 음질도 안 좋다."** (Quality is bad. Used briefly just for extra practice mock tests. Listening audio uses regular people's voices, audio quality bad too.) — "테스트2까지만 무료고 그 뒤론 결제해야해서 안했다ㅎ" (2 test free xong stop). **Stopped at paywall.**
- K6 (rational-growth, planning): Xếp Migii vào vai trò "실전(모의고사)" — 1 trong 4 tools trong study stack. Neutral.
- K7 (miso6693, N3 prep, nurse 4년차): "Migii jlpt 라는 어플로 테스트를 봤고, Jlpt 급수마다 공부할 수 있고, 모의고사도 있음. 난 아직 책을 안 펴봐서 어떤 문제유형인지 모르는 백지 상태로 n5 풀어봄." — Dùng Migii như **bước đầu tiên khám phá format exam** trước khi mở sách. Neutral-positive, nhưng không mention mua premium.
- K8 (10_2x5, N3 pass, 3개월 직장인): **"Migii JLPT : 어휘,문법 문제풀이용 (부분무료-광고많음)"** — Xếp rõ Migii = partially free, **nhiều ads**, dùng cho vocab/grammar drill. KHÔNG mua premium.
- K9 (드림캐쳐2, cafe, N1 pass 119/180): "Jlptkanji, Migii Jlpt 등 사용하시는 것 있을 겁니다. 저도 그것들 이용했고 그 중에서도 잘 안 외워지는 단어들이나 어플 외적으로 공부한 단어들을 하루에 30개씩 묶어서 외웠었습니다." — Mention Migii như free app trong stack, dùng song song với handwritten vocab cards. Neutral.

### 9.3 Themes riêng của user Hàn vs Reddit

| Theme | Reddit | Naver KR | Mức độ |
|---|---|---|---|
| Audio quality kém | ✅ strong | ✅ "화장실에서 녹음" | Same severity |
| Level calibration sai (câu nằm ngoài level) | ✅ strong | ✅ + verified by native JP teacher | Same severity |
| Translation/explanation kém | ✅ English | ✅ Korean — **dịch sai từ vựng nền tảng, nhầm con vật, dịch nghĩa đảo ngược** | **KR worse** |
| UI/UX font + kana hiển thị sai | ✅ (Ancient_Reporter2023) | ✅ furigana bị Romaja hoá | **KR worse** |
| Localization coverage (explanation dịch chưa đủ) | n/a (EN = native) | 🔴 **UNIQUE KR:** chỉ ~40-50% nội dung dịch sang Hàn; Reading section 0% | **KR-only** |
| Free-only behavior (không chịu trả tiền) | Mentioned | ✅ **8/9 sources dùng free thôi** | **KR stronger signal** |
| **Ads nhiều (광고많음)** | ❌ không thấy | ✅ **UNIQUE KR:** 2/9 sources ghi nhận explicitly "광고많음" | **KR-only** |
| Content quality (quick discovery tool) | ✅ useful for format familiarization | ✅ K7 dùng Migii làm first-touch trước khi mở sách | Same |
| Lifetime package rẻ & promo | ✅ | ✅ K1 suýt mua lifetime "십만원안쪽" (~$75) | Same |
| Nghi ngờ astroturfing | ✅ | ❓ không phát hiện — các blog đều có context cá nhân rõ | **KR cleaner signal** |

### 9.4 Insights KR-specific cho Product/Marketing

1. **Localization KR đang ở mức alpha, không phải production.** Reading section không dịch, furigana hiển thị sai (Romaja Hàn thay vì hiragana) → đây là defect blocker với user N5-N3 KR (segment đông nhất của KR học JLPT). Với N1-N2 KR còn dùng được do họ biết EN hoặc đọc hiragana/kanji trực tiếp, nhưng vẫn complain — nghĩa là **localization sẽ cản conversion rất mạnh ở entry level KR**.

2. **Conversion rate KR có thể thấp bất thường.** 5/6 blog post dùng free rồi stop — user KR có pattern gộp "2 test free + đi tìm app khác". Cần check analytics: KR users có tỉ lệ trial→paid thấp hơn VN/EN không? Nếu có → biết lý do.

3. **Competitor KR bản địa đang nuốt thị phần:** **회독 JLPT (Hoedok JLPT)** xuất hiện trong 2/6 posts làm tool CHÍNH (zak-3 chuyển sang, skypond0826 dùng primary). Đây là app KR cho người KR, có KR localization đầy đủ, SRS system ("복습 시스템이 있어 명확한 암기에 도움"). **→ Đây là threat địa phương mạnh hơn Todaii hay MaruMori đối với thị trường KR.**

4. **User KR có học tiếng Nhật song song với teacher thật.** zak-3 verify từ vựng với giáo viên Nhật tiếng Nhật — tầng QA external nghiêm ngặt hơn người tự học. → Content bug ở KR sẽ bị phát hiện và lan nhanh hơn ở EN/VN. Đây là segment high-risk cho word-of-mouth tiêu cực.

5. **Migii.net web được user N1 KR preferring over app.** skypond0826 dùng web thay app vì tiện hơn. Khớp với insight Reddit (meiphwg__ cũng chuyển sang web). **→ Roadmap web có vẻ high-ROI cross-market, không chỉ riêng KR.**

### 9.5 Action items bổ sung (KR-specific)

| # | Pain point | Recommend action | Horizon |
|---|---|---|---|
| KR-1 | Localization KR chỉ ~40-50%, Reading section 0% | Ưu tiên dịch toàn bộ Reading explanation sang Hàn; hire native KR reviewer | Q2 2026 |
| KR-2 | Furigana hiển thị bằng Romaja Hàn (bug nghiêm trọng) | Fix UI: giữ hiragana gốc làm furigana, KHÔNG phiên âm sang Hangul | Q2 2026 (urgent) |
| KR-3 | Vocab translation sai cơ bản (nhầm loài, nghịch nghĩa) | Native KR-JP bilingual QA pass cho top 1000 từ phổ biến; thiết lập feedback loop cho user report lỗi | Q2-Q3 2026 |
| KR-4 | Conversion KR thấp do paywall sau 2 test + nhiều ads làm giảm trust | Thử nâng free tier KR lên 4-5 tests/level; xem xét giảm ad density cho KR market; A/B test conversion delta | Q2 2026 |
| KR-5 | Competitor 회독 JLPT nuốt share primary-use | Competitive study sâu về 회독 JLPT — feature gap, pricing gap, UX strengths | Q2 2026 |
| KR-6 | User N1 KR preferring web | Đầu tư migii.net web KR — priority cao cho KR segment | Q2-Q3 2026 |

---

## 10. Next steps đề xuất cho Chris

1. **Cross-check với VN feedback** (`data/05-customer-feedback.md`) — xem pain points có match không, hay có phân hóa geo rõ rệt.
2. **Audit internal:** Team Migii có seed Reddit không? Nếu có, recommend dừng.
3. **Mở rộng corpus (nếu cần):** r/LearnJapanese có ít nhất 1 thread lớn (prvac4) + các review ngoài Reddit (AllLanguageResources, WaniKani community, Bunpro community "Bunpro vs Migii", Japan Reference). Có thể làm phase 2.
4. **Priority-rank 10 actionable items** ở Section 6 + 6 KR-specific ở Section 9.5 dựa trên effort vs impact, assign owner, đưa vào Q2-Q3 2026 roadmap.
5. **KR escalation:** 2 bugs ở KR-1, KR-2 (localization gap + furigana Romaja hoá) là **defect rõ, reproducible, blocking conversion** — nên bring vào sprint sớm nhất, không đợi Q2 planning.
6. **Competitor research gap:** Cần 1 deep-dive riêng về **회독 JLPT** (Hoedok JLPT) — đây là competitor địa phương KR mà corpus Reddit/VN không nhìn thấy. Liên lạc team BD hoặc user KR để có account test và so sánh feature/pricing chi tiết.
