# Competitor KOL Intelligence — Scan & Pattern Extraction

> Reference cho social-booking-specialist khi chạy MODE D. Tìm hiểu đối thủ đang book ai, pattern nào work, gap opportunity nào brand mình có thể khai thác.

---

## Triết lý

**Competitor đã chi tiền test hộ bạn.** KOL nào competitor book liên tục = KOL đó work cho niche này. KOL nào competitor chỉ book 1 lần rồi bỏ = có thể fail.

**Đừng copy — học pattern.** Không book cùng KOL (sẽ đụng audience fatigue). Book KOL khác nhưng **cùng profile + pattern content**.

**Gap opportunity quan trọng hơn competitive parity.** Tìm KOL fit niche nhưng competitor CHƯA book → first-mover advantage.

---

## Scope

### Input cần có
- **Competitor list** — từ `knowledge-base/strategy/positioning-{market}.md`
- **Time window** — thường 3-6 tháng gần nhất
- **Platform scope** — quyết định scan platform nào (priority theo market)

### Output
- Per-competitor KOL map (KOL nào, tier, format, engagement của bài sponsored)
- Pattern insight (tier mix, format mix, angle mix)
- Gap opportunity (KOL fit niche nhưng chưa competitor nào book)

---

## Quy trình scan (per competitor)

### Bước 1: Identify sponsored content

Cách detect bài sponsored của competitor:

| Method | Cách làm |
|--------|---------|
| **Paid Partnership label** | IG/FB có label "Paid Partnership with [brand]". Scroll feed + filter |
| **Hashtag marker** | #ad #sponsored #paidpartnership #cộngtácquảngcáo (VN) #PR (JP) |
| **Tag mention** | Bài có tag account brand + caption disclose |
| **Repost trên brand account** | Brand thường repost UGC từ KOL → xem brand's tagged posts |
| **Google search** | `"[tên competitor]" + "hợp tác với" + "KOL" + [year]` |
| **Meta Ad Library** | Nếu competitor chạy paid từ account KOL → check via Ad Library |

### Bước 2: Collect data per sponsored post

Per bài sponsored detect được, ghi:

| Field | Ghi gì |
|-------|--------|
| KOL name + handle | vd: `@tokyonihongoclub` |
| Platform | IG/TikTok/YT |
| Post URL | [link] |
| Post date | dd/mm/yyyy |
| Format | Reel/Story/Feed post/Carousel/YT dedicated/YT integration |
| Follower của KOL (tại thời điểm post) | vd: 85K |
| Tier | Nano/Micro/Macro/Mega |
| Message angle | Tutorial / Review / Storytelling / Direct promo |
| CTA | Link bio / Promo code / Swipe up / None |
| Engagement | Like / Comment / View count |
| ER | Calc: (Like+Comment)/Follower×100 |
| Comment sentiment | Positive / Neutral / Skeptical (sample 20 comment) |
| Notes | Bất kỳ pattern đặc biệt nào |

### Bước 3: Cross-check exclusivity

Per KOL detect được:
- KOL đã đăng cho competitor khác trong 90 ngày không?
- KOL có pinned post của competitor đó không? (signal exclusive hoặc ambassador)
- KOL có affiliate link trong bio? (active promoting)

→ Note vào KB `kol-database/{market}.md` mục "Competitor exclusivity status".

---

## Pattern Extraction (step 4)

Sau khi scan đủ bài, aggregate để tìm pattern:

### Pattern 1: Tier Mix
**Câu hỏi:** Competitor đang dồn tier nào nhất?

```
Example output:
Competitor A (Migii) — 3 tháng gần nhất booked 18 KOL:
- Nano: 2 (11%)
- Micro: 12 (67%) ← heavy focus
- Macro: 3 (17%)
- Mega: 1 (5%)

Insight: Competitor A focus Micro — match với KOL database benchmark cho install objective.
Implication: Brand mình nên cũng focus Micro, hoặc đánh gap Nano (ROI thường tốt hơn, ít competition)
```

### Pattern 2: Format Mix
**Câu hỏi:** Format nào competitor dùng nhất? ER cao nhất?

```
Example:
Format usage (Competitor A):
- Reel 60s: 10 post, ER avg 4.2%
- Carousel: 5 post, ER avg 6.8% ← ER cao nhất
- Story: 2 post (short-lived, không đo được đầy đủ)
- YT dedicated: 1 post, 50K view

Insight: Carousel ER cao nhất → audience niche học tiếng Nhật thích format save-able.
Implication: Script cho Brand nên test carousel format với top 2-3 KOL.
```

### Pattern 3: Angle Mix
**Câu hỏi:** Competitor hay dùng message angle nào? Angle nào ER cao?

```
Example:
Angles (Competitor A):
- Tutorial how-to: 8 post, ER avg 5.1%
- Review/Testimonial: 6 post, ER avg 4.0%
- Storytelling (personal journey): 3 post, ER avg 8.2% ← cao nhất
- Direct promo: 1 post, ER 1.5%

Insight: Storytelling dominant ER wise dù chỉ 3 post. Audience resonate với personal journey hơn tutorial.
Implication: Brand mình nên lean vào Storytelling — audience đang tired format tutorial.
```

### Pattern 4: Seasonal / Timing
**Câu hỏi:** Competitor book KOL cluster vào thời điểm nào?

```
Example timeline:
- JP: cluster booking tháng 3 (trước new fiscal year), tháng 9 (back to school)
- VN: cluster booking tháng 8 (trước khai giảng), tháng 1 (Tết gần — gift season)

Insight: Competitor align booking với seasonal intent window.
Implication: Brand mình cần lên calendar booking 1-2 tháng trước seasonal peak.
```

### Pattern 5: Creative Elements
**Câu hỏi:** Visual/copy pattern nào lặp lại?

```
Example:
- 80% bài sponsored của Competitor A có:
  - First 3s: KOL face cam hook
  - Screen recording app trong middle 30-40s
  - CTA lộ promo code tại 50-55s mark
- Caption thường bắt đầu bằng "Mình vừa thử..." hoặc "Review thật của mình..."

Insight: Pattern đã được template hoá — có thể đã test và optimize qua nhiều batch.
Implication: Brand mình nên challenge pattern này — nếu audience đã quen với format, cần break pattern để nổi bật.
```

---

## Gap Opportunity Analysis (step 5)

### Cách tìm gap

1. **List KOL high-fit** (qua MODE A Discovery) trong niche
2. **Cross-check** với competitor KOL list đã scan
3. **Filter** KOL chưa competitor nào book gần đây
4. **Priority** KOL có engagement tốt nhưng chưa sponsor brand nào category này

### Template output

```markdown
## Gap Opportunity — KOL Unbooked

| KOL | Handle | Tier | ER | Fit score (sơ bộ) | Chưa book competitor nào | Ghi chú |
|-----|--------|------|-----|---------------------|---------------------------|---------|
| [Tên] | @[handle] | Micro | 7.5% | 82/100 | ✅ | Active 3 tháng, chưa sponsor app edu nào |
| [Tên] | @[handle] | Nano | 12% | 78/100 | ✅ | Rất active trong cộng đồng du học Nhật, chưa monetize |

**Recommendation:** Tiếp cận top 3-5 KOL gap — first-mover advantage. Rate có thể thấp hơn vì chưa nhiều brand tiếp cận.
```

---

## Cấu trúc Competitor KOL Map Report (MODE D output)

File: `Reports/Booking/[country]_social_[platform]_[YYYYMMDD]_competitor-kol_[period].md`

```markdown
# Competitor KOL Map — [Market] [Period]

| Report Date | [YYYY-MM-DD] |
| Period scanned | [3 tháng gần nhất] |
| Competitors scanned | [list] |
| Total KOL detected | [N] |
| Analyzed by | [Specialist name] |
| Requested by | [Vị trí] - [Tên] |

---

## Executive Summary (dạng bảng 2 cột)

| Finding | Detail |
|---------|--------|
| Competitor dồn tier | Micro (67% of bookings) |
| Format win | Carousel (ER 6.8%) + Storytelling angle (ER 8.2%) |
| Timing cluster | Tháng 8 (back to school) + tháng 1 (Tết) |
| Top 3 gap KOL | [list handle] — chưa ai book, fit score >80 |
| Khuyến nghị | Focus Micro, test Carousel + Storytelling, book gap KOL T7-T8 |

---

## Per-Competitor Breakdown

### Competitor A — [Name]
[Table KOL booked + pattern observed]

### Competitor B — [Name]
[...]

---

## Pattern Insight

### Tier Mix
[...]

### Format Mix
[...]

### Angle Mix
[...]

### Timing
[...]

### Creative Elements
[...]

---

## Gap Opportunity

[Table of unbooked KOL với fit score]

---

## Strategic Recommendation

[3-5 actions cụ thể cho booking team]
```

---

## Anti-bias khi phân tích competitor

- **Đừng copy blindly.** Competitor book KOL X không có nghĩa brand mình cũng phải book. Kiểm tra fit với HVU của MÌNH.
- **Sample size đủ lớn.** Scan <10 sponsored post không đủ để rút pattern. Min 15-20 bài per competitor.
- **Confounding factors.** Competitor thành công có thể do product + brand + KOL — không chỉ do KOL.
- **Survivorship bias.** Bạn thấy bài còn trên feed = bài không bị xoá. Có thể competitor đã book nhiều KOL fail hơn và xoá.
- **Thời điểm matter.** Scan data 12 tháng trước có thể không relevant nếu competitor đã pivot strategy.

---

## Tools hỗ trợ

| Tool | Dùng để | Note |
|------|---------|------|
| **Meta Ad Library** | Check ads của competitor đang chạy (bao gồm ads từ KOL whitelisting) | Free |
| **TikTok Creative Center** | Top performing ads per region | Free basic |
| **Instagram Explore + keyword** | Manual scan sponsored content | Free, slow |
| **HypeAuditor** | Check KOL's sponsored post history | Paid |
| **Modash** | Brand/creator collaboration history | Paid |
| **BrandRepublic, BrandHits** | Asia region competitive intel | Paid |

Manual + Meta Ad Library + HypeAuditor thường đủ cho 90% use case.

---

## Cadence khuyến nghị

- **Mỗi quý 1 lần:** Full competitor KOL scan per market
- **Trước mỗi campaign lớn:** Targeted scan cho niche/season cụ thể
- **Khi competitor launch product mới:** Ad-hoc scan để hiểu go-to-market strategy của họ
