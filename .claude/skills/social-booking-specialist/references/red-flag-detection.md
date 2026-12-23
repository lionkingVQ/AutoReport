# Red Flag Detection — Bot, Fake Engagement, Audience Mismatch

> Reference cho social-booking-specialist khi chạy red flag check trong MODE B. Phát hiện KOL kém chất lượng trước khi book.

---

## Triết lý

**KOL có vấn đề 1 lần thì sẽ có vấn đề lần 2.** Đừng book KOL có red flag dù rate rẻ — thiệt hại uy tín > tiết kiệm budget.

**Evidence > suspicion.** Phải có bằng chứng cụ thể trước khi flag. Ghi screenshot + link.

---

## 4 Red Flag chính

### 1. Bot Follower (follower giả)

**Triệu chứng:**

- Follower tăng đột biến (vd: +20K trong 7 ngày) không có viral post cụ thể nào
- Follower/following ratio bất thường (KOL nghiêm túc thường có ratio rất cao — follower >> following)
- Follower location lệch mạnh với content market (vd: KOL content tiếng Việt nhưng 40% follower từ Bangladesh/Pakistan)

**Cách detect:**

| Method | Tool | Dấu hiệu |
|--------|------|---------|
| Growth trend | Social Blade, NoxInfluencer, HypeAuditor | Spike bất thường không giải thích được |
| Sample follower profile | Click vào 30 random follower | >30% account không post gì / account mới tạo / photo stock / bio generic |
| Engagement/Follower ratio | Manual calc | ER < 0.5% khi KOL claim 100K+ follower → nghi bot (trừ mega >1M) |

**Ngưỡng FAIL:**
- >30% follower sample là bot-like → FAIL auto
- Growth spike >20K/tuần không explain được → FAIL auto

---

### 2. Fake Engagement (like/comment giả)

**Triệu chứng:**

- Comment đồng loạt là 1-2 từ hoặc emoji generic ("wow", "", "nice", "keep it up")
- Comment từ account không có avatar, không post, bio trống
- Like nhiều nhưng comment ít (ratio like:comment bất thường vs benchmark platform)
- Engagement "pop" ngay sau khi đăng 30 phút rồi flat ngay (bot pod chạy cycle)

**Cách detect:**

| Method | Cách làm | Dấu hiệu |
|--------|---------|---------|
| Comment sampling | Scroll 50 comment gần nhất | >60% là generic → nghi pod/bot |
| Cross-check account | Click commenter bất kỳ | Account trống → FAIL |
| Engagement velocity | Screenshot bài đăng theo giờ (nếu track được) | Engagement spike 30 phút đầu, flat ngay sau → bot pod |
| Reply rate | KOL có reply comment không? | 0% reply dù engagement cao → có thể engagement giả (KOL không care vì biết fake) |

**Ngưỡng FAIL:**
- >60% comment là generic/bot-like → FAIL auto
- Engagement velocity pattern rõ ràng bot pod → FAIL

---

### 3. Audience Demographic Mismatch

**Triệu chứng:**

- KOL content cho user 25-35, audience analytic cho thấy 15-20 chiếm 60%
- KOL content tiếng Việt nhưng >30% audience nước khác (tín hiệu audience không match language hoặc bot)
- Content về niche A, audience quan tâm niche B (không có overlap)

**Cách detect:**

| Method | Cách làm |
|--------|---------|
| IG Insights | Yêu cầu KOL share screenshot Insights audience tab |
| Comment language | Sample 50 comment, phân loại theo ngôn ngữ |
| Commenter profile | Random 20 commenter, check bio/content họ post → có match demo target không |
| Third-party tool | HypeAuditor, Modash (có sẵn audience demo breakdown) |

**Ngưỡng FAIL:**
- Audience mismatch >50% với High-Value User profile → FAIL auto
- KOL từ chối share analytics mà không có lý do → suspicion flag (không FAIL nhưng -10 điểm Audience Fit)

---

### 4. Competitor Exclusivity / Conflict

**Triệu chứng:**

- KOL đã book active cho competitor trực tiếp trong 3 tháng gần nhất
- KOL có affiliate link của competitor trong bio/pinned post
- KOL đang trong exclusivity window với competitor (thường 3-6 tháng)

**Cách detect:**

| Method | Cách làm |
|--------|---------|
| Manual scan | Scroll 90 post gần nhất, tìm hashtag #ad #sponsored + mention competitor |
| Link in bio check | Kiểm tra link bio có affiliate competitor không |
| KB check | Scan `knowledge-base/kol-database/{market}.md` — có note exclusivity không |
| Direct ask | DM KOL hỏi straight: "Anh/chị có đang trong exclusivity với brand nào category education không" |

**Ngưỡng FAIL:**
- Active exclusivity với competitor → FAIL auto
- Sponsored post với competitor trong 30 ngày gần nhất → FAIL (audience vừa thấy, book liền là dumping)
- Sponsored post với competitor 30-90 ngày → -5 điểm Brand Safety, cân nhắc timing book lùi sau

---

## Red Flag Check Template (output)

Ghi vào Scorecard per KOL:

```markdown
### Red Flag Check

| Flag | Status | Evidence |
|------|--------|----------|
| Bot follower | [PASS / SUSPECT / FAIL] | [link/screenshot/data] |
| Fake engagement | [PASS / SUSPECT / FAIL] | [link sample comment + analysis] |
| Audience mismatch | [PASS / SUSPECT / FAIL] | [audience data vs HVU profile] |
| Competitor conflict | [PASS / SUSPECT / FAIL] | [link/KB ref] |

**Kết luận:** [PASS all / SUSPECT on X / FAIL on Y]
**Action:** [Proceed to scoring / Request more info / Auto-skip]
```

---

## Khi gặp SUSPECT (chưa FAIL hẳn)

Không auto skip, nhưng:
1. **Giảm max score** cho dimension liên quan (vd: SUSPECT bot → Audience Fit tối đa 20/30)
2. **Ghi note rõ** trong scorecard để quyết định final
3. **Nếu tier C trở lên** → skip (không đáng risk). Nếu B/A tier, user có thể accept với mitigation

---

## Tools bên ngoài (tham khảo)

| Tool | Dùng để | Free/Paid |
|------|---------|-----------|
| **Social Blade** | Growth trend, historical data | Free basic |
| **NoxInfluencer** | Audience demo estimate, ER | Free basic |
| **HypeAuditor** | Bot detection, audience quality score | Paid, chuyên sâu |
| **Modash** | Audience demo + interests | Paid |
| **Kolar** | KOL database VN | Paid |
| **StarNgage** | IG/TikTok analytics | Free basic + paid |

Nếu project có budget cho 1 tool → HypeAuditor hoặc Modash recommend nhất (audience authenticity score chính xác).

---

## Anti-bias khi detect

- **Đừng flag cảm tính.** Thấy KOL có 50K follower mà ER 1% → có thể thật (niche không viral), không phải luôn luôn bot
- **Cross-check nhiều nguồn.** 1 tool nói FAIL, thử thêm tool khác + manual sample
- **Context matter.** Mega KOL (>1M) ER thấp là bình thường — dùng benchmark đúng tier
- **Growth spike không luôn = bot.** Kiểm tra có viral post hay được báo chí đề cập không
