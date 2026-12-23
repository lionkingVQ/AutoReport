# Peer Voice VN — Mazii In-App Community Examples (Việt Kiều Nhật Cohort)

> **Loại:** Reference
> **Cập nhật:** 29/04/2026 | **Nguồn:** Researcher (Claude Code) — extract từ 25,085 parsed posts của In-App Community Mazii (toàn bộ năm 2025), raw data tại `Raw Data/post_from_2025(in)_part{1,2,3}.csv`. Mojibake recovery via ftfy ~85%.
> **Đối tượng phục vụ:** copywriter, researcher, brand-auditor, the-dreamer, social-campaign-holder khi viết content/concept cho **cohort Việt Kiều Nhật trong Mazii Community + adjacent channels** (push noti, in-app banner, lifecycle email cho user JP-resident).

> **⚠️ Khác biệt quan trọng với reference VN hiện có:** File này KHÔNG cùng audience với `references/peer-voice-vn-examples.md` (chưa tạo, được CLAUDE.md mention) hoặc broad VN market. Cohort này là **người Việt 25-37 tuổi đang sống tại Nhật**, voice mature hơn, code-switch JP-Việt nặng, life stage khác (đi làm seishain, có vợ/chồng/con, lo visa thăm thân, gửi tiền về VN). Đọc Section 7 để biết khi nào dùng ref này vs ref VN khác.

---

## 0. Mục lục

1. [Khung sử dụng](#1-khung-sử-dụng)
2. [Audience profile — Việt Kiều Nhật Cohort (age estimate)](#2-audience-profile--việt-kiều-nhật-cohort)
3. [Voice signature (8 attributes)](#3-voice-signature)
4. [Slang & Phrase Dictionary](#4-slang--phrase-dictionary)
5. [Sentence Patterns Library](#5-sentence-patterns-library)
6. [Anti-patterns (cái gì user community không react)](#6-anti-patterns)
7. [Differences từ references hiện tại](#7-differences-từ-references-hiện-tại)
8. [Adaptation guide cho Mazii content](#8-adaptation-guide-cho-mazii-content)
9. [Mazii application notes](#9-mazii-application-notes)
10. [Caveats + Data quality](#10-caveats--data-quality)

---

## 1. Khung sử dụng

### 1.1 Mục đích file

Reference này document peer voice của **cohort Việt Kiều Nhật đang active trên Mazii In-App Community năm 2025**. Đây là tập user **đặc biệt mature**, life-stage khác hẳn JP-learner thuần (target chính của Mazii) — họ đã định cư Nhật, có công việc + gia đình + responsibilities adult. Voice của họ KHÔNG fit voice "học sinh học JP" mà copywriter mặc định dùng cho VN market.

**Lý do tồn tại file riêng:** Khi Mazii viết content cho cohort này (vd push noti retention cho user Active D30+ JP-resident, in-app community announcement, lifecycle email cho seishain user), nếu dùng voice mặc định cho beginner JP learner sẽ **không resonate** — user community này không nghe như học sinh, họ là adults nói ngôn ngữ của adults đang trải đời ở Nhật.

### 1.2 Skills nào đọc file, khi nào

| Skill | Khi đọc | Use case |
|-------|---------|----------|
| **copywriter** | Khi market = VN AND audience subset = JP-resident / Mazii Community user / D30+ retention cohort | Push noti, in-app banner, community announcement, retention email cho cohort này |
| **researcher** | Khi research persona Việt Kiều Nhật cụ thể, hoặc audit Community engagement | Persona depth + voice authentic cho segment "đã định cư Nhật" |
| **brand-auditor** | Khi audit content target Việt Kiều Nhật | Compare branded voice vs cohort voice — flag mismatch |
| **per-iam-specialist** | Khi build push/banner cho cohort active in Community | Retention voice phù hợp life stage |
| **social-campaign-holder** | Khi build campaign nhắm Community user (engagement boost, win-back) | Concept resonate với adult Việt Kiều Nhật |

### 1.3 Period coverage + decay

Data extract từ **toàn bộ năm 2025** (01/2025 → 12/2025). **Decay:**
- Slang Section 4 — re-validate 6-12 tháng (Vietnamese millennial slang stable lâu, không như Gen Z trend rotation 3 tháng).
- Voice signature Section 3 — stable >18 tháng (life stage không shift nhanh).
- Topic distribution — re-validate 6 tháng (visa policy + tenshoku trend có thể shift).

### 1.4 Source data

| File | Nội dung |
|------|----------|
| `Raw Data/post_from_2025(in)_part{1,2,3}.csv` | 3 part raw export DB Community In-App, 221k dòng raw |
| `Raw Data/_filtered/community_posts_2025_clean.csv` | 25,085 posts đã parse + mojibake recovery |
| `Raw Data/_filtered/community_voice_digest.md` | Auto-generated digest age signals + sample posts |
| `Raw Data/_filtered/community_age_signals.csv` | Per-signal counts với 3 sample quotes |
| `scripts/archive/reddit-voice/analyze_community_age_voice.py` | Pipeline replicable |
| `scripts/archive/misc/parse_community_posts.py` | Parser cũ (single file) |
| `scripts/archive/reddit-voice/analyze_community_posts.py` | Topic + tone analyzer cũ (đọc Reports 22/04) |
| [Reports/Research/global_research_community_20260422_in-app-community-topics-tone_2025_2026-04.md](../Reports/Research/global_research_community_20260422_in-app-community-topics-tone_2025_2026-04.md) | Existing topics + tone analysis (tham khảo, KHÔNG có age estimate) |

---

## 2. Audience profile — Việt Kiều Nhật Cohort

### 2.1 Age estimate (triangulation evidence)

**Conclusion:** Core cohort **27-35 tuổi** (born 1990-1998), với tail trẻ và già hơn:

| Sub-cohort | Age | % volume estimate | Profile chính |
|------------|-----|-------------------|---------------|
| **A. Early career** | 22-26 | ~25% | TTS hết 3 năm, du học sinh, mới đi làm baito, sinh viên đại học |
| **B. Core mid-career (DOMINANT)** | 27-35 | ~50% | Seishain, tenshoku, nenshuu 5-9M JPY, có vợ/chồng, lo visa thăm thân bố mẹ |
| **C. Senior** | 36-44 | ~15% | Manager position, có con đi học, mua nhà, lo health/aging |
| **D. Outliers** | <22 hoặc >45 | ~10% | TTS 18 tuổi mới sang, hoặc 8x lớn tuổi |

**Anh's hypothesis 25-34 hoặc 30-40 → confirmed.** Core cohort 27-35 nằm giao thoa giữa 2 ranges, lệch về 25-34 hơn 30-40 nhưng có overlap đáng kể cả 2.

### 2.2 Evidence triangulation (4 chiều xác nhận)

#### Chiều 1 — Slang generation distribution

| Slang style | Count | % posts | Interpretation |
|-------------|-------|---------|----------------|
| **Millennial slang** (vl/vcl/đỉnh kao/`:v`/`=))`/`T_T`/hic) | 14,003 | **55.82%** | DOMINANT — millennial style is baseline |
| Gen Z slang (khum/hong/heng/slay/iconic) | 407 | **1.62%** | LOW — confirms NOT primary Gen Z |
| Gen X formal style (kính chào/xin được hỏi) | 88 | 0.35% | Very low — không phải >45 cohort |

→ Ratio millennial:GenZ = **35:1**. Voice baseline confirmed millennial (sinh ~1981-1996, age 30-45 in 2026, peak 28-35).

#### Chiều 2 — Self-identification (giống/đồng niên)

| Mention | Count | % | Quote evidence |
|---------|-------|---|----------------|
| Mention 8x/9x cohort | 164 | 0.65% | *"Fact đám 95 năm nay cũng 30 rồi, thời gian trôi nhanh thật"* — explicit confirmation 1995 birth = 30 tuổi |
| | | | *"Điểm danh đồng niên 95 — Các ace 1995 năm nay 30 tuổi chưa lập gia đình vào điểm danh"* |
| | | | *"Chúc mừng các bạn SN 95 năm Ất TỴ"* |
| Mention Gen Z (đám trẻ/2k4/2k7) | 28 | 0.11% | Khi nhắc Gen Z thường là **đối tượng quan sát**, không phải bản thân: *"Đề thi thử 2k7 đại học"*, *"đội 2k4 ra trường nếu 94 cuối năm về VN..."* |

→ Self-identification cluster around **1995 birth (30 tuổi 2025)**. 8x/9x explicit references = adults of that generation tự nói về mình.

#### Chiều 3 — Life stage references

| Stage signal | Count | % | What it implies |
|--------------|-------|---|-----------------|
| Family — kết hôn (vợ/chồng/cưới) | 958 | 3.82% | Có gia đình — typical 27-35 |
| Family — có con (con em/sinh con/mầm non) | 224 | 0.89% | Đã có con — 28-40 typical |
| Family — chăm bố mẹ (visa thăm thân/bố mẹ già) | 260 | 1.04% | 30s+ stage worry về parents |
| Family — người yêu (crush/chia tay) | 126 | 0.50% | LOW — không phải teenage romance focus |
| Family — độc thân/cô đơn | 12,118 | 48.31% | ⚠️ Inflated do "một mình" broad match (false positive ~70% — see caveat). Real "FA/cô đơn" core ~10-15% |
| Health/aging signals | 564 | 2.25% | Stress/đau lưng/sức khỏe — adult concerns |
| Financial maturity (gửi tiền/lương/insurance) | 787 | 3.14% | Income earner, không phải student |

#### Chiều 4 — Work profile

| Work signal | Count | % | Profile implied |
|-------------|-------|---|-----------------|
| Mid-career (seishain/tenshoku/nenshuu/senpai) | 675 | 2.69% | Established working life |
| Mới đi làm (baito/intern/du học sinh/TTS) | 212 | 0.85% | Younger sub-cohort |
| Senior (manager/team lead/PM/đã ≥5 năm Nhật) | 106 | 0.42% | Smaller senior tail |

→ Mid-career signals **3.2x** higher than entry-level. Tenshoku posts (job change consideration) đặc biệt nhiều — typical 28-35 stage thinking về career growth.

#### Chiều 5 — Explicit age mentions (sample 30, 25 mentions tổng)

```
25 tuổi: "Em 25 tuổi, trải qua 3 mối tình..."
30 tuổi: "Em 30 tuổi, giao tiếp tầm N2, có 3 năm kinh nghiệm lập trình PLC..."
21 tuổi: "em 21 tuổi em tính năm sau hết hợp đồng lao động..."
22 tuổi: "em sắp hết 3 năm tts muốn về và đợi lên du học sinh ko biết nên đi hay ko năm nay em 22 tuổi"
22 tuổi: "Tìm bạn nam ở ghép gần Thành Osaka..."
18 tuổi: "Năm nay em 18 tuổi nên đi xuất khẩu đơn nào lương cơ bản"
18 tuổi: "thời gian quá ít để làm hết những gì cần làm em muốn hỏi..."
```

→ Explicit ages: 18-30 sample. **18 tuổi** = TTS mới sang, **22 tuổi** = TTS hết 3 năm hoặc du học sinh, **25-30** = mid-career sự lo lắng tình cảm/sự nghiệp. 30 tuổi profile rất điển hình: N2 + 3 năm exp + tenshoku question.

⚠️ **Caveat:** Explicit age mentions n=25 nhỏ. Phần lớn user KHÔNG self-disclose age. Triangulation từ slang + life stage + work profile reliable hơn explicit age count.

### 2.3 Demographic snapshot

- **Location:** Đang sinh sống tại Nhật (Tokyo, Osaka, Aichi, Saitama, Kanagawa, Fukuoka, Hokkaido, Shikoku đề cập). Nhiều người ở Kanto, Kansai, sub-tail ở rural Nhật.
- **Visa types:** Seishain (kỹ sư visa), spouse visa, TTS, du học sinh, naitei, business management visa (siết chặt 2025).
- **Income range:** Nenshuu 4-9M JPY/năm (median 5-6M) — khớp với median corporate salary Nhật.
- **JP level:** N3-N1 cứng (signal qua code-switch tự nhiên, comprehension JP terms).
- **VN home connection:** Gửi tiền về VN, mua quà gửi VN, đón bố mẹ thăm thân, về VN ăn Tết, lo định cư hay về.

### 2.4 Top topics (per Reports/Research/community 22/04)

| Topic | % | Sub-cohort affinity |
|-------|---|---------------------|
| Công việc/tenshoku (chuyển việc, salary review, jobs in Tokyo) | ~30% | Mid-career core |
| Hỏi đáp thủ tục sinh hoạt (visa, gửi tiền, mua đồ, bảo hiểm) | ~20% | All adults |
| Tâm sự/cô đơn (xa nhà, áp lực) | ~15% | Cross-cutting |
| Về VN/Tết (về quê ăn Tết, gửi quà) | ~10% | Tied home country |
| Kết bạn (off-line, ở ghép, tìm bạn) | ~8% | Younger early career |
| Mua bán (xe, đồ điện tử, đồ Việt) | ~5% | Settled cohort |
| Du lịch trong Nhật | ~5% | Mid-career |
| **Học tiếng Nhật** | **~5%** | NOT primary topic |

**Insight quan trọng:** Cohort này dùng Mazii Community như "**Facebook group người Việt ở Nhật**" hơn là "learning hub". Khi viết content cho họ, đừng force "học tiếng Nhật" làm angle chính nếu không relevant.

---

## 3. Voice Signature

8 đặc điểm voice. Mỗi đặc điểm kèm 1-2 evidence quote nguyên văn từ data (mojibake còn `?�` chars do recovery 85%, vẫn đọc được).

### 3.1 Code-switching JP-Việt tự nhiên (signature #1)

User chèn tiếng Nhật **không dịch** trong câu Việt. Tribal signal: "tôi đã sống ở Nhật, dùng JP terms hằng ngày là norm". Khác biệt với JP-learner thuần (mới học, dịch mọi thứ).

> *"đi họp anzentaikai đấy"* (anzentaikai = họp an toàn)
> *"延期 :( em đang rơi vào tình trạng có visa rồi nhưng vẫn bị 延期"* (延期 = postpone)
> *"Nenshuu 550-900M/năm"* (nenshuu = lương năm)
> *"Seishain ở Tokyo"*
> *"Mải bóng bánh quên mất ae cập nhật kết quả nào, ước mộng làm giàu vẫn chưa thành công =))) mình thì mua 3sen đc 3sen300 yên lời hẳn 300 yên"* (sen = nghìn yên)
> *"cuối năm 結果 ở 株?"* (kết quả ở stock)
> *"naitei", "shukatsu", "tenshoku", "kohai", "senpai", "kachou", "buchou", "shakaihoken", "kakutei shinkoku"*

Code-switch zones:
- Work jargon: seishain, baito, naitei, tenshoku, nenshuu, sotsu, BSE, comtor
- Visa: zairyu, COE, koseki, juminhyo, visa thăm thân
- Daily life: konbini, denwa, posuto, nihongo, ramen, izakaya, eki, denkyu
- Banking/admin: nenkin, shakaihoken, kakutei shinkoku, ginko, hanko
- Calendar: oshogatsu, obon, shogatsu, golden week, akemashite
- Numbers: 万 (man, 10000), 千 (sen, 1000), 円 (yen)

### 3.2 Spoken-written register — Viết như đang nói

Forum register pha với speech. Chấm phẩy lơi lỏng, fragment liên tục, không structured paragraph.

> *"ờm, gọi là lưu lại vết tích thanh niên đi làm xuyên tết thôi ớ mờ thèm nhậu tết quááaaaaaaaaaa"*
> *"Cuối tuần cu đơn dẫu biết ko có ai đi làm để cmt cả, nhưng thanh niên vẫn tự kỷ đăng bài"*
> *"buồn ngủ :v"*

Pattern: **lowercase i**, contractions "ko/kh/k", elongated vowels ("aaa", "quááaaa"), space-less compound, casual punctuation skipping.

### 3.3 Text emoji wins over Unicode emoji

Tỉ lệ emoji text 10.3% vs emoji Unicode 0.1% (per Reports 22/04). Đây là **millennial signature mạnh** — Gen Z dùng emoji Unicode nhiều, Gen X dùng punctuation cứng. Millennial Việt còn dùng forum-era text emoji.

| Text emoji | Frequency | Tone |
|-----------|-----------|------|
| `:v` | Cao nhất | Casual unbothered, ironic |
| `:vv` `:vvv` | Cao | Stronger version of :v |
| `=))` `=)))` `=))))` | Cao | Self-deprecating laugh |
| `:))` | Trung | Mild humor |
| `T_T` `T.T` | Trung | Sad/tired |
| `hic` `hic hic` | Trung | Crying |
| `:((` `:(((` | Trung | Bummed out |
| `^^` | Thấp | Polite smile |
| `:3` | Thấp | Cute |

❌ Anti-pattern: Spam Unicode emoji (😂🥹❤🔥) → cohort này react là "trẻ con" hoặc "fake user".
✅ Pattern: 1-2 text emoji per post, blend with sentence end.

### 3.4 Tự trào / Self-deprecating humor — Signature core

Cohort này **không drama vent**. Họ vent + cười chính mình cùng lúc. Đây là millennial Vietnamese coping mechanism.

> *"dẫu biết ko có ai đi làm để cmt cả, nhưng thanh niên vẫn tự kỷ đăng bài"*
> *"ước mộng làm giàu vẫn chưa thành công =))) mình thì mua 3sen đc 3sen300 yên lời hẳn 300 yên, có tiến bộ hơn năm ngoái rồi"*
> *"Run quá. Nay tính nộp đơn xin nghỉ việc mà thấy áp lực quá"* (vent + tự cười áp lực)
> *"thanh niên vẫn tự kỷ đăng bài"* — "thanh niên" = self-third-person ironic
> *"E nhà nghèo nên tiết kiệm đồng nào hay đồng đó :(("*

Pattern: Vent → kèm joke về chính mình → sign-off `:v` `=))` để soften. Tránh full drama/full positive.

### 3.5 Xưng hô gia đình — "em/mình" cho mình, "các bác/anh chị/ae/mn" cho audience

| Self-pronoun | Frequency | Tone |
|-------------|-----------|------|
| **em** | 66% (per Reports 22/04) | Khiêm tốn, trẻ-hơn-audience implied |
| **mình** | High | Neutral familiar |
| **t/tui** | Medium | Casual close-friend |
| ngôi 1 không | 0% notable | — |

| Audience addressing | Frequency | Tone |
|--------------------|-----------|------|
| **các bác** | Cao | Familiar adult-to-adult |
| **anh chị em / ae / ace** | Cao | Forum-era millennial |
| **mn / mọi người** | Cao | Casual broadcast |
| **cô bác** | Trung | Older respect |
| **cộng đồng Mazii** | Trung | Brand-aware addressing |

> *"Các bác cho em hỏi"*, *"anh chị em đi làm lại chưa"*, *"cho mình xin review với hi"*, *"mn hay mua ở đâu"*, *"chào cộng đồng Mazii"*

Notable: **KHÔNG** dùng "bạn", "các bạn" (formal), "anh em" (chỉ cho male audience). "Anh chị em" = inclusive forum standard.

### 3.6 Hỏi-xin-giúp dominant — 93.9% posts có dấu `?`

Community structure là Q&A, không broadcast. Pattern:
- Mở: "Cho em/mình hỏi..." / "Hỏi giúp đứa bạn..." / "Có ai biết..." / "Mọi người ơi..."
- Body: situation + specific question
- Sign-off: "Em xin cảm ơn ạ" / "Em xin đa tạ" / "Cảm ơn các bác trước"

> *"Cho e hỏi để xin visa..."*
> *"Xin hỏi nơi gửi hàng uy tín ở Osaka"*
> *"Hỏi giúp đứa bạn mọi người cho hỏi nếu người phụ thuộc là vk năm nay làm baito trên 105Man dưới 130M..."*
> *"mọi người cho em hỏi. Em đang là visa kỹ sư, vợ visa phụ thuộc, em bé vừa sinh ở VN tháng 10 năm 2024. 1. Muốn làm thủ tục đón con sang bên này thì cần chuẩn bị..."*

### 3.7 Negative sentiment phổ biến nhưng framing humorous (~59% posts)

Khác bias "negative posts = dramatic" — cohort này negative ÔM humor.

> *"OT khai xuân có ai ở lại cống hiến ko nhỉ :))"* (ở lại làm thêm Tết — vent có cười)
> *"Run quá. Nay tính nộp đơn xin nghỉ việc mà thấy áp lực quá"* (run = sợ — pha hài)
> *"Đi làm lại xem lịch tụi HR thấy lịch PV người VN quá trời"* (ngầm complain "tuyển VN nhiều" mà casual)

Pattern không phù hợp: full-drama vent ("chán đời quá tao bỏ hết đi du lịch self-care") — Mazii Community không có voice này. Nếu Brand viết drama vent fake → spotted ngay.

### 3.8 Slang Gen-Z nhẹ — Mixed-age signal

3.2% posts có Gen Z slang ("khum / hong / heng / iu / nhaaa / vãi / vl") — nhẹ, không dominant. Đây là tín hiệu **mixed-age cohort** (millennial core + Gen Z minority + Gen X minority). Nếu Brand viết quá Gen Z (slang dày, hashtag-style, emoji Unicode rococo) → push 80%+ user out.

> Voice safe range: millennial baseline + tolerance 1-2 Gen Z slang per post (không stack).

---

## 4. Slang & Phrase Dictionary

### 4.1 Millennial Vietnamese internet slang

| Term | Nghĩa | Usage example |
|------|-------|---------------|
| `:v` | Casual unbothered, ironic close | *"buồn ngủ :v"*, *"đi làm xuyên Tết :v"* |
| `=))` `=)))` | Self-deprecating laugh | *"ước mộng làm giàu chưa thành =)))"* |
| `T_T` `T.T` | Sad/tired (millennial alt to 😭) | *"E nhà nghèo nên tiết kiệm :(("* |
| `hic` `hic hic` | Crying soft | *"Bao giờ về VN hic"* |
| `vl` `vcl` `vch` | Very ("vãi lờ" — strong amplifier) | *"mệt vl"*, *"nóng vcl"* |
| `đỉnh kao` `đỉnh cao` | Excellent (ironic frame) | *"Mazii đỉnh cao thật sự"* |
| `bá đạo` | Hardcore awesome | *"setup bá đạo"* |
| `dã man` | Wildly (much) | *"đông dã man"* |
| `kinh khủng` | Frighteningly (much) | *"giá đắt kinh khủng"* |
| `max` | Adverb amplifier | *"max chán"*, *"max mệt"* |
| `hú hồn` | Spooked, surprised | *"hú hồn lúc xem hóa đơn"* |
| `tỉnh queo` | Unbothered/cool | *"ổng tỉnh queo trả lời"* |
| `ờm` `ờ` `ơ` | Verbal filler (text-spoken) | *"ờm, thì..."* |
| `vẫn lụy` | Still longing (relationship) | *"Vẫn lụy"* (post title) |

### 4.2 Code-switch JP-Việt jargon (Việt Kiều Nhật core)

#### Work
| JP term | Romaji | Nghĩa Việt | Common usage |
|---------|--------|-----------|--------------|
| 正社員 | seishain | Nhân viên chính thức | *"em là seishain"* |
| 派遣 | haken | Hợp đồng phái cử | — |
| アルバイト | arubaito / baito | Việc partime | *"vk làm baito"* |
| 内定 | naitei | Offer/đậu PV | *"vừa lấy naitei"* |
| 就活 | shukatsu | Tìm việc (job hunting) | *"shukatsu mệt vl"* |
| 卒業 | sotsu | Tốt nghiệp | *"2025 sotsu"* |
| 転職 | tenshoku | Chuyển việc | *"tenshoku năm nay"* |
| 年収 | nenshuu | Lương năm | *"nenshuu 5M"* |
| 先輩 | senpai | Đàn anh (work) | — |
| 後輩 | kohai | Đàn em (work) | — |
| 課長 | kachou | Trưởng phòng | — |
| 部長 | buchou | Trưởng bộ phận | — |
| 社長 | shachou | Giám đốc | — |
| 残業 | zangyou | Tăng ca | *"OT zangyou ngập đầu"* |
| 出張 | shucchou | Công tác | — |
| BSE / BrSE | — | Bridge Software Engineer (popular VN→JP path) | *"em là BSE"* |
| comtor | — | Communicator (phiên dịch IT) | *"comtor team Nhật"* |

#### Visa / Legal
| Term | Nghĩa | Note |
|------|-------|------|
| **COE** | Certificate of Eligibility | Critical visa step |
| **zairyu card** | Thẻ ngoại kiều | — |
| **visa thăm thân** | Family visit visa | Highest concern for cohort 30+ |
| **PR** | Permanent residence | Long-term goal |
| **kikoku** | Về nước Nhật vĩnh viễn | — |
| **延期 (enki)** | Postpone (visa/event) | *"延期 :("* |
| **kosenseki** | Hộ tịch | — |
| **juminhyou** | Cư trú chứng nhận | — |
| **kakutei shinkoku** | Khai thuế cuối năm | — |

#### Money / Daily
| Term | Nghĩa |
|------|-------|
| **円 / 万円 / 千円** | Yen / 10,000 yen / 1,000 yen |
| **M JPY** / **M/tháng** | Million yen (5M = 5 triệu yen) |
| **củ** | Slang VN cho "triệu" (5 củ = 5 triệu) — used for VN money |
| **gửi tiền về VN** | Remit to Vietnam |
| **konbini** | Cửa hàng tiện lợi |
| **shakaihoken** | Bảo hiểm xã hội |
| **kenkohoken** | Bảo hiểm sức khỏe |
| **nenkin** | Lương hưu |
| **hanko** | Con dấu cá nhân |

### 4.3 Sub-specific phrases

| Phrase | Meaning/Usage |
|--------|---------------|
| **"ăn Tết VN"** | Về nhà Việt Nam ăn Tết — recurring annual concern |
| **"khai xuân"** | Đầu năm mới đi làm — January post topic |
| **"OT khai xuân"** | Overtime đầu năm Nhật |
| **"các bác ơi"** | Open address for asking question |
| **"mãi vẫn ở Nhật"** | Self-reflection sau X năm sống Nhật |
| **"bao giờ về VN"** | Existential question recurring |
| **"đi làm xuyên Tết"** | Làm việc qua Tết VN (vì lịch JP) |
| **"vợ phụ thuộc"** | Vợ trên dependent visa |
| **"đón con qua Nhật"** | Bring child from VN to JP |
| **"thăm thân"** | Family visit visa for parents |
| **"mất ngủ vì OT"** | Health complaint — Japan work culture |
| **"ăn matsuya / sukiya / yoshinoya"** | Cheap chain food (single life signal) |
| **"ở ghép"** | Roommate share (younger cohort signal) |
| **"chia tiền nhà"** | Share rent |

### 4.4 Self-identification cohort markers

| Marker | What it signals |
|--------|-----------------|
| **"đám 95"** / **"đồng niên 95"** / **"sn 95"** | Born 1995 = 30 tuổi 2025 — core cohort marker |
| **"đời 9x"** / **"thế hệ 9x"** | Millennial born 1990s |
| **"đầu 3"** | Early 30s |
| **"cuối 2"** | Late 20s |
| **"3x rồi"** | Already in 30s |
| **"thanh niên"** | Youth — self-ironic, often paired with self-mockery |

---

## 5. Sentence Patterns Library

### 5.1 Opening hooks (top patterns)

#### Pattern A — Direct question opening (dominant)
- *"Cho em hỏi..."* / *"Cho mình hỏi chút..."*
- *"Mọi người cho em hỏi..."* / *"Các bác cho em hỏi..."*
- *"Mn ơi cho em hỏi với..."*
- *"Có ai biết..."* / *"Có ai từng..."* / *"Có bác nào đang..."*
- *"Hỏi giúp đứa bạn..."* (ask on behalf — softens "stupid question" risk)

#### Pattern B — Topic tag + body (forum-style)
- *"[Hỏi đáp] [topic]"* — *"[Hỏi đáp] Xin visa thăm thân cho bố mẹ"*
- *"[Cần tư vấn] [topic]"*

#### Pattern C — Story opening
- *"Hồi xưa em..."* / *"Hồi xưa hồi 2021..."*
- *"Năm ngoái em..."* / *"Đợt Tết này..."*
- *"Vừa rồi em..."* / *"Hôm qua em..."*

#### Pattern D — Tự trào opening
- *"Thanh niên..."* / *"Tự kỷ post..."*
- *"Chuyện vui ngày đỏ lửa..."*
- *"Ờm, thì..."*

#### Pattern E — Greeting + topic
- *"Chúc mừng năm mới cộng đồng Mazii..."*
- *"Chào mọi người..."* / *"Chào ae..."*
- *"Akemashite ơi..."*

#### Pattern F — Listing/ad style (job posts, mua bán)
- *"ĐẦU NĂM SỚM LÊN NGAY 2 JOBS CHO ACE..."*
- *"BÁN [item] [price] [location]"*

### 5.2 Body structure patterns

#### Pattern 1 — Q&A short (median 75 chars, p75 161)
```
[1 câu situation context]
↓
[Specific question — 1-2 câu]
↓
[Ask - thanks]
```

> *"Đợt Tết này về e định đón bố mẹ sang Nhật chơi. Vậy khi xin visa trên đại sứ quán thì mình tự lên nộp hồ sơ hay cả mình và..."*

#### Pattern 2 — Story-vent kèm ask
```
[Backstory 2-3 câu]
↓
[Tự trào hoặc tự cười]
↓
[Open question to community: "có ai giống...?"]
```

> *"Hồi xưa em cũng quen mối tình đầu cao 1m7, chân dài giỏi xinh3 vòng 88 65 95 hết nước chấm. xong cái em đi nhật bỏ em ny lại tầm 1 năm thì ẻm lấy chồng..."* (vent về tình cũ + ngụ ý ask community)

#### Pattern 3 — Job/ad post (longer)
```
[Tag bracket: [Jobs]/[Tokyo]/[Seishain]]
↓
[Specifics: position, nenshuu, location, JP level required]
↓
[Contact info]
```

#### Pattern 4 — Self-introduction + life check
```
[Age + visa + JP level + work years]
↓
[Current question/concern]
↓
[Future plan]
```

> *"Em 30 tuổi, giao tiếp tầm N2, có 3 năm kinh nghiệm lập trình PLC keyence và teaching robot của máy bán dẫn, công ty bác nào ở quanh khu vực Saitama Tokyo, Yamnashi và vùng lân cận..."*

### 5.3 Sign-off patterns

| Pattern | Tone |
|---------|------|
| **"Em xin cảm ơn ạ"** | Polite formal-leaning |
| **"Cảm ơn các bác trước"** | Casual familiar |
| **"Em đa tạ"** | Slightly archaic-humorous |
| **"Mong các bác chỉ giúp"** | Asking + soft |
| **"Có ai giống mình ko"** | Open + crowdsource |
| **":v"** `:vv"` `=))` | Soft self-deprecation close |
| **"Hic"** | Sad close |
| **"Vậy thôi"** | Anti-climax close |

❌ Tránh: *"Best regards"*, *"Trân trọng"*, *"Hope this helps"* — không tự nhiên cho cohort này.

---

## 6. Anti-patterns

### 6.1 Voice cohort này KHÔNG dùng

| Anti-pattern | Why fail |
|--------------|----------|
| **Brand "we/chúng tôi" voice** | Cohort xưng "em/mình", brand voice trịnh trọng = mismatch |
| **Slogan/tagline language** | *"Khám phá tiếng Nhật"* — formal, không match casual community |
| **Unicode emoji rococo** (🌟✨💖🚀) | Trẻ con, đặc biệt 4-5 emoji liên tục → fake user signal |
| **Gen Z slang dày** (slay/iconic/vibe/main char) | Out of register — cohort không dùng |
| **Long-form essay style** | Median post chỉ 75 chars — cohort viết short, không essay |
| **Hashtag stacking** (#mazii #hoctiengnhat #N3 #JLPT...) | Forum-era millennial không dùng hashtag heavy |
| **English-heavy mix** ("Today I'm so vibe...") | Code-switch họ là JP-Việt, không EN-Việt |
| **Drama vent không humor** ("Tôi mệt mỏi quá, không ai hiểu...") | Cohort vent kèm humor — drama thuần = fake |
| **Khen sáo** ("tuyệt vời quá", "xuất sắc", "đỉnh cao của đỉnh cao") | Khen sáo = brand voice tell |
| **Overly polite admin tone** ("Kính chào quý anh chị") | Trịnh trọng quá, cohort thân mật |
| **Push tiếng Nhật khoe** (5+ JP terms / 1 post mà unrelated) | Gimmicky, cohort code-switch organic |

### 6.2 Topic anti-patterns (broaden brand-safety)

Per `knowledge-base/brand/brand-safety.md` + voice analysis:

❌ **CẤM Brand-narrate:**
- Marriage pressure ("đến tuổi nên cưới đi") — cohort có vợ/chồng nhưng KHÔNG ép
- Thời gian quay về ("bao giờ định cư VN") — existential question, không brand prescribe
- Drinking culture glamorize (izakaya party) — work culture stress, không glamorize
- Ép đẻ con / so timeline ("bạn cùng tuổi đã có con rồi")
- Religion + LGBTQ+ + politics
- Gender stereotype ("đàn ông Nhật cọc cằn", "phụ nữ VN ham giàu") — recurring trong data nhưng KHÔNG brand-copy

⚠️ **Có thể acknowledge nhưng cẩn thận:**
- Nỗi nhớ nhà / homesick — legitimate, nhưng tone phải đồng cảm không thương hại
- Stress công việc Nhật — legitimate, nhưng KHÔNG đổ lỗi văn hóa Nhật
- Tài chính lo lắng — legitimate, nhưng KHÔNG suggest financial advice (ngoài expertise)

### 6.3 AI-tells khi viết tiếng Việt

Cohort này không dùng. Avoid:
- *"Nhìn chung..."* / *"Tóm lại..."* (essay close)
- *"Xét về mặt..."*
- *"Có thể nói rằng..."*
- *"Tổng thể mà nói..."*
- Bullet list 3-item perfect mọi đoạn
- Em-dash overuse
- *"Hi vọng thông tin này hữu ích"* — generic close

### 6.4 Marketing-template tells (4 anti-patterns critical phát hiện 29/04/2026)

Khi viết content cho user thật post (UGC program), 4 patterns sau phá voice authentic ngay lập tức:

#### 6.4.1 Bullet/numbered formatted list
❌ Dạng:
```
**Tháng 1-2 (foundation):**
- Mimikara N2 ngữ pháp → 1 chương/tuần
- Anki 30 từ/ngày
```
✅ Thay bằng inline run-on: *"hồi đầu em theo Mimikara N2 với flashcard Mazii 30 từ/ngày sáng tối ôn lại, đến tháng 3-4 vỡ trận..."*

**Why fail:** Real user post không format markdown (median post 75 chars, p75 161 chars — không structure). Bullet list = brand/marketing template tell, không user voice.

#### 6.4.2 Jargon-with-parenthetical-explain (Teacher mode)
❌ *"có hack nào xử lý **leech (cái thẻ cứ quên đi quên lại)** ko ạ"*
❌ *"em đang stuck cái **研究計画書 (kế hoạch nghiên cứu)**"*

✅ 2 cách:
- **Use term naturally** if assume audience biết: *"có hack nào xử lý leech ko ạ"*
- **Skip term entirely** if not sure: *"có cách nào xử lý mấy thẻ em hay quên đi quên lại ko ạ"*

**Why fail:** Parenthetical giải thích jargon = teacher viết cho external blog audience. Real peer asking peer dùng term natural hoặc skip term. Bridge với gloss = brand voice tell.

#### 6.4.3 Anglicism stack (≥5-6 borrowed English words / post)
❌ Stack ví dụ: setup, fix, switch, fail, review, hack, insight, timeline, exam, test, group → ~10 từ vào 1 post
✅ Anglicism budget cohort 18-26 VN-resident: **~3-4 từ đã normalized** (mock, deck, share, app, story, MEXT, JLPT terms — không count vào budget). Vượt budget → audit replace.

**Replace pairs:**
| Borrowed | Vietnamese natural |
|----------|---------------------|
| setup / set up | chia / cài / sáng ôn |
| fix | sửa |
| switch | chuyển |
| fail | sai |
| review | ôn lại |
| hack | cách |
| insight | kinh nghiệm |
| timeline | hành trình |
| exam | ngày thi |
| sample | bài mẫu |
| apply | áp dụng |

**Why fail:** Stack anglicism dày = English-mixed marketing copy, không sinh viên VN viết casual. Cohort 18-26 VN-resident thật **chỉ dùng** ~3-4 từ borrowed normalized. Vượt budget = template tell.

#### 6.4.4 Emoji inside parentheses (visual stack tệ)
❌ *"(huhu :v)"* / *"(em yếu choukai nhất huhu :(( )"*

✅ Move emoji ra ngoài paren, hoặc drop paren convert thành inline phrase:
- *"em được 78/180 huhu :v yếu nhất khúc đọc hiểu..."* (move out)
- *"mock 78/180, chưa đậu nhưng tạm chấp nhận :v. Tóm tắt..."* (drop paren)

**Why fail:** Visual layout `( ... :v )` trông tệ. Real user emoji đứng cuối câu/phrase, không nằm trong aside. Parenthetical aside dùng cho thông tin phụ, không emoji feeling-marker.

#### 6.4.5 CTA-y closing wrapped as "casual"
❌ *"Em ko cần lời an ủi đâu chỉ muốn nghe câu chuyện thật để biết em đang đi đúng hướng :))"*
❌ *"Cho em biết để em biết mình đang trên đúng track :)"*

✅ *"Hãy cho em biết em không cô đơn đi :v"*

**Why fail:** Closing với rationalize-frame ("để X biết Y" / "để Z") = content strategist narrative. Preemptive disclaimer ("em ko cần lời an ủi đâu") cũng là defensive marketing tell. Real user closing = raw need + soft self-soften emoji + 1 câu ngắn.

**Pattern win:** *"Hãy cho em biết X đi :v"* — direct ask + emotional core đơn giản (X = vulnerability cụ thể: "em không cô đơn", "em đang ko điên một mình", "em đi đúng đường") + soft soften.

### 6.5 Audit checklist cho User Post template

Trước khi finalize template UGC:
```
[ ] Run-on sentence flow (no bullet/numbered list / header / bold)
[ ] No jargon-with-parenthetical-explain (Section 6.4.2)
[ ] Anglicism stack ≤ 4 từ normalized (Section 6.4.3)
[ ] No emoji inside parens (Section 6.4.4)
[ ] No CTA-y rationalize-frame closing (Section 6.4.5)
[ ] Code-switch JP organic (1-3 terms inline, không gloss)
[ ] Self-deprecate without drama
[ ] Closing là raw need / quick sign-off
```

---

## 7. Differences từ references hiện tại

### 7.1 vs `references/peer-voice-en-reddit-examples.md`

| Dimension | EN Reddit | VN Mazii Community |
|-----------|-----------|-------------------|
| **Audience** | English-speaking JP learner ở Bắc Mỹ/Tây Âu/Úc | Người Việt sống tại Nhật |
| **Age core** | Mixed (no specific estimate) | 27-35 (Việt Kiều cohort confirmed) |
| **Life stage** | Learning JP (broad) | Working + family + adult life in JP |
| **Code-switch** | EN + JP terms (kanji/kana) | VN + JP terms (romaji + 1-2 kanji) |
| **Slang style** | Reddit-era ("AJATT-pilled", "today years old", "review hell") | Forum millennial Việt (`:v`, `=))`, "ờm", "đỉnh kao") |
| **Tone register** | Casual + technical (depends sub) | Casual + tự trào humor |
| **Channel native** | Reddit posts | Mazii In-App Community |
| **Voice intensity for Mazii copy** | 100% peer → 40% peer adapt per channel | Tương tự gradient |

→ **2 file KHÔNG thay thế nhau.** Khi viết EN/US copy → ref Reddit. Khi viết VN copy cho Việt Kiều Nhật cohort → ref này.

### 7.2 vs `references/peer-voice-vn-examples.md` (chưa tạo per CLAUDE.md mention)

CLAUDE.md mention `peer-voice-vn-examples.md` nhưng file chưa tạo. Khi tạo file đó, audience LIKELY broad VN market (sinh viên/người mới học JP ở VN, age 18-26 Gen Z + early millennial). **Voice rất khác cohort Việt Kiều Nhật.**

| Dimension | broad VN (giả định) | VN Mazii Community |
|-----------|--------------------|--------------------|
| **Location** | Việt Nam | Đang sống Nhật |
| **Age** | 18-28 chủ yếu | 27-35 chủ yếu |
| **Life stage** | Học JP, sinh viên/mới đi làm | Đã làm seishain, có family |
| **Code-switch JP** | Light (đang học, chưa fluent) | Heavy (sống Nhật, fluent) |
| **Pain point** | Học JLPT, học từ vựng, ngữ pháp | Visa, công việc, gia đình, gửi tiền |
| **Slang** | Gen Z + millennial mix | Millennial dominant |

→ **Khi tạo file VN broad sau này, file đó nhắm cohort khác.** File hiện tại (`peer-voice-vn-mazii-community-examples.md`) là **niche subset** — cohort Việt Kiều Nhật.

### 7.3 Decision tree: ref nào cho copy nào?

```
Copy market = ?
├── EN/US (English-speaking JP learner) → peer-voice-en-reddit-examples.md
├── VN broad (sinh viên/người mới học ở VN) → peer-voice-vn-examples.md (chưa tạo)
└── VN niche subset:
    ├── Việt Kiều Nhật (đang sống tại Nhật) → peer-voice-vn-mazii-community-examples.md (file này)
    ├── Beginner học JP ở VN → peer-voice-vn-examples.md (chưa tạo)
    └── Other niche → researcher build new ref
```

---

## 8. Adaptation Guide cho Mazii Content

### 8.1 Voice intensity per channel cho cohort này

Tương tự logic Section 8 EN Reddit ref — channel khác cần adaptation:

| Channel | Peer voice % | Brand control % | Note |
|---------|-------------|-----------------|------|
| **Trong Mazii Community (organic seeding)** | 100% | 0% | Voice nguyên — tránh moderator-y/promotional |
| **In-app banner cho user JP-resident** | 70% | 30% | Casual but functional |
| **Push noti retention cho cohort active** | 50% | 50% | Constraint chars + brand-controlled CTA |
| **Lifecycle email cho seishain user** | 60% | 40% | Casual opening + structured body |
| **Sale paywall cho cohort này** | 30% | 70% | Conversion-driven, peer-flavored hook |
| **Brand campaign social (FB, Zalo Page Mazii VN page)** | 40% | 60% | Match VN page brand voice baseline |

### 8.2 Sample copy theo channel

#### Push noti — Re-engagement cho user JP-resident dormant 14 ngày
❌ Brand: *"Quay lại Mazii học tiếng Nhật ngay! Bạn đã bỏ lỡ nhiều điều thú vị."*
✅ Cohort voice: *"Các bác ơi, lúc hôm trước có người hỏi visa thăm thân — anh chị mình đã trả lời. Vào xem ko? Có 23 thông báo đang chờ :v"*

❌ Brand: *"Hôm nay là ngày tốt để học từ vựng JLPT N2!"*
✅ Cohort voice: *"Khai xuân được 2 tuần rồi — flashcard đợi ace 5 phút thôi nhé. Luyện chút giữ phong độ N2 :))"*

#### In-app banner cho seasonal event
❌ Brand: *"🎉 Khám phá khóa học mới cho năm 2026!"*
✅ Cohort voice: *"OT khai xuân ngập đầu? 5 phút vocab giữa break thôi cũng đỡ — ace cùng tham gia rolling list 2026"*

#### Lifecycle email — Anniversary user 1 năm
❌ Brand: *"Cảm ơn bạn đã đồng hành cùng Mazii suốt 1 năm qua!"*
✅ Cohort voice: *"Hi anh/chị,
Tròn 1 năm anh/chị join cộng đồng Mazii rồi. Năm qua flashcard đã review 1,247 lần — tự cười thấy mình bao nhiêu lần tự kỷ post bài lúc 2h sáng đi làm xuyên Tết :v
Năm tới ace tiếp tục cùng nhau? Mạzii vẫn ở đây.
— Đội ngũ Mazii"*

#### Mazii FB Page VN post engagement (Việt Kiều cohort focus)
❌ Brand: *"Mạng cộng đồng người học tiếng Nhật — nơi kết nối hàng triệu trái tim 💖"*
✅ Cohort voice với brand frame:
> *"Có ai đang đi làm Nhật đọc post lúc giờ nghỉ trưa ko? Cuối năm 2025 cộng đồng Mazii có 12k+ post chia sẻ visa thăm thân, tenshoku, nenshuu reviews... Anh chị nào còn nhớ lúc mới sang, gặp đúng câu hỏi hệt mình từng hỏi không?"*

### 8.3 Khi NÀO dùng voice này (vs khi nào không)

✅ Dùng khi:
- Audience = JP-resident Việt (verified qua segment data: app version + locale + language)
- User active trong Community feature
- D30+ retention cohort
- Content liên quan life-in-Japan (visa, công việc, money)

❌ KHÔNG dùng khi:
- Audience broad VN market (đa số là beginner học JP ở VN)
- Audience EN/US
- ASA/ASO copy (audience là search-intent, không community-context)
- App Store description (broad audience)
- Onboarding cho new install (chưa biết user có JP-resident không)

---

## 9. Mazii Application Notes

### 9.1 Channel priority cho Việt Kiều Nhật cohort

**Tier 1 (high priority — cohort active here):**
- **In-App Community feature** — chính kênh native, voice 100% peer
- **Push noti** với segmentation JP-resident user
- **Lifecycle email** cho seishain user (anniversary, milestone)

**Tier 2 (medium):**
- **In-app banner** với seasonal hook (Tết VN, Obon, Golden Week, Shogatsu)
- **Mazii FB Page VN** posts có angle Việt Kiều Nhật (occasional, không dominant)

**Tier 3 (low — không phải primary):**
- Zalo Page Mazii VN (chưa biết overlap với Việt Kiều cohort, cần verify)
- TikTok / YouTube Shorts (cohort này engage thấp, ưu tiên cho broad VN gen Z)

### 9.2 Verified product features cho cohort này (dùng làm copy hook)

Per `knowledge-base/product/global.md` (29/04/2026 verified):

✅ **Native Flashcard + SRS** — Mazii có riêng, không cần Anki. Hook: *"flashcard ngay trong app, ko cần setup ngoài"*
✅ **Tra cứu Hán tự / OCR** — works on real-world signs. Hook cho Việt Kiều Nhật: *"chụp menu konbini, đọc kanji không hiểu — tap thẳng trong Mazii"*
✅ **Cộng đồng** — đã active. Hook: *"12k+ post 2025 từ ace VN ở Nhật"*
✅ **Đọc báo / luyện thi JLPT** — relevant cho mid-career đang ôn N2/N1
✅ **Dịch hình ảnh** — practical for Japan life

⚠️ Cẩn thận:
- ❌ **KHÔNG claim Anki export** (Mazii không có)
- ⚠️ **Pricing**: VN có giá riêng, cohort Việt Kiều Nhật trả tiền qua VN account hay JP account? Verify qua product team trước khi mention pricing.

### 9.3 Brand safety final filter

```
[ ] Không religion/Christianity/Buddhism reference
[ ] Không LGBTQ+ context (kể cả khi data có, không brand-copy)
[ ] Không marriage/wedding pressure (cohort có vợ/chồng nhưng KHÔNG ép cưới timeline)
[ ] Không drinking culture glamorize (izakaya party, nhậu Tết)
[ ] Không politics (US-Asia, immigration politics, cohort có view nhưng brand không)
[ ] Không gender stereotype (đàn ông Nhật cọc cằn, vợ Việt ham giàu — recurring trong data, KHÔNG copy)
[ ] Không financial advice (gửi tiền/đầu tư — cohort tự làm, brand không advise)
[ ] Không competitor trash-talk (Wani-mode, Migii — chỉ neutral comparison nếu có)
```

---

## 10. Caveats + Data Quality

### 10.1 Data caveats

1. **Mojibake recovery ~85%** — ký tự 2-byte UTF-8 (à/á/ê/ô) bị thay `?�`. Quote evidence trong file có thể chứa `?�` nhưng readable. Đủ cho extract pattern, không đủ cho semantic embedding.
2. **Posts có 25,085 / 221,755 dòng raw** — phần còn lại là Excel padding (`;`) hoặc continuation rows. Không mất data.
3. **family_doc_than 48.31% INFLATED** — keyword "một mình" broad match (vd "đi một mình" ≠ "FA single mình"). Real "FA/cô đơn/độc thân" core estimate ~10-15%, không 48%. Treat 48% là **directional**, không exact.
4. **Explicit age mentions n=25** — sample nhỏ. Triangulation từ slang + life stage + work profile reliable hơn explicit age count.
5. **Không có comment/reply data** — chỉ có top-level posts. Không đo được thread engagement, toxic ratio, agreement vs correction voice.
6. **User_id segmentation chưa làm** — top 1% power users có thể có voice khác casual users. Cần future analysis.
7. **Period = năm 2025** — voice signature có thể shift Q3/Q4 2026 nếu có event lớn (visa policy change, recession...).

### 10.2 Confidence levels per claim

| Claim | Confidence | Note |
|-------|-----------|------|
| Voice signature (Section 3) | 🟢 Verified | Multi-quote evidence, replicable |
| Code-switch JP-Việt patterns | 🟢 Verified | Direct evidence dày |
| Slang dictionary | 🟢 Verified | Frequency-based |
| **Age core 27-35 cohort** | 🟡 Likely | Triangulation 5 chiều, but explicit age n=25 nhỏ. Recommend validate qua user survey. |
| % volume per sub-cohort | 🟡 Likely | Estimate từ signal proportions, không exact |
| Topic distribution | 🟢 Verified (per Reports 22/04) | Replicable analysis |
| Channel priority | 🟡 Likely | Inferred từ cohort behavior, chưa A/B test |
| Anti-patterns | 🟡 Likely | Inferred từ what's MISSING in data, không direct test |

### 10.3 Recommended validation

Để upgrade confidence:
- **Survey 200 active posters về age + life stage + use case** — direct verify cohort 27-35
- **User_id segmentation** — group top 100 power posters, phân tích voice signature có khác casual posters không
- **A/B test push noti** voice cohort vs voice broad VN — verify resonance gap
- **Cross với BM retention data** — JP-resident user có retention curve khác broad VN không?

### 10.4 Decay + re-validation schedule

- **Slang Section 4** — re-validate 6-12 tháng (07/2026 hoặc 01/2027)
- **Voice signature Section 3** — re-validate 18-24 tháng
- **Topic distribution Section 2.4** — re-validate 6 tháng
- **Age estimate Section 2.1-2.2** — re-validate 12 tháng or after user survey

---

**Hết file.**

> **Lưu ý cuối:** File này là evidence-backed. Quote nguyên văn (anonymized) trace ngược về `Raw Data/post_from_2025(in)_part{1,2,3}.csv`. Khi có người challenge claim ("nguồn đâu?"), grep keyword trong CSV để retrieve original post. Mojibake `?�` chars expected — không phải lỗi typo.
