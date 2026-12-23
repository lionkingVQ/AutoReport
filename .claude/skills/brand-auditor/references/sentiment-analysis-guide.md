# Brand Sentiment Analysis Guide — Perception Gap Framework

> Reference cho Brand Auditor khi thực hiện Brand Sentiment Scan (MODE E) — phân tích sentiment, tính perception gap, và đề xuất brand communication.

---

## Mục Tiêu Của Sentiment Scan

Không chỉ đếm positive/negative — mà **so sánh giữa brand muốn được cảm nhận như thế nào với thực tế người dùng đang cảm nhận**. Khoảng cách đó (Perception Gap) là insight quan trọng nhất.

---

## Bước 1 — Thu Thập Data

### Từ file được cung cấp:
- CSV/Excel: đọc columns chứa text (review, comment, feedback)
- Xác định: ngôn ngữ chính, platform nguồn, thời gian
- Sample size tối thiểu để phân tích có ý nghĩa: 50+ records

### Từ online (WebSearch/WebFetch):
- App Store reviews: tìm theo app name + market
- Google Play reviews: tương tự
- Social mentions: tìm hashtag brand, brand name
- Reddit/forum: search brand name trong subreddits liên quan
- **Ghi rõ source và date của mỗi data point**

### Xử lý đa ngôn ngữ:
- JP, TW, ID, VN — phân tích trong ngôn ngữ gốc khi có thể
- Dịch quotes tiêu biểu sang tiếng Việt để present trong report
- Note: sentiment từ ngữ CJK khác với Latin scripts (irony, indirect complaints)

---

## Bước 2 — Xác Định Brand Dimensions Cần Đánh Giá

Trước khi phân loại sentiment, xác định **brand muốn được nhớ đến theo những chiều nào**. Đọc từ brand guideline hoặc hỏi user.

Ví dụ Brand Dimensions cho app từ điển/học ngôn ngữ:
| Dimension | Brand muốn được cảm nhận là... |
|---|---|
| Effectiveness | "Học được thật sự, không phải học vẹt" |
| Ease of Use | "Dễ dùng, không cần hướng dẫn" |
| Content Quality | "Chính xác, tin cậy, cập nhật" |
| Value for Money | "Xứng đáng với chi phí bỏ ra" |
| Design/UX | "Đẹp, clean, không gây distraction" |
| Brand Trust | "Brand đáng tin, care về user" |

*Điều chỉnh dimensions này theo brand guideline thực tế của project.*

---

## Bước 3 — Phân Loại Sentiment

### Phân loại 3 cấp:

**Cấp 1 — Overall Sentiment:**
- Positive: người dùng hài lòng, recommend, comeback
- Neutral: thông tin, câu hỏi, không rõ thái độ
- Negative: phàn nàn, chê, không recommend

**Cấp 2 — Per-Dimension Sentiment:**
- Với mỗi brand dimension, phân loại subset comments liên quan
- Ví dụ: "từ điển này chính xác nhưng UX rất tệ" → Positive: Content Quality, Negative: Design/UX

**Cấp 3 — Theme Extraction:**
- Cluster comments tương tự thành themes
- Mỗi theme: tên, số mentions, representative quotes

### Framework phân loại nhanh:

| Signal | Phân loại |
|---|---|
| "love", "great", "perfect", "recommend", "5 stars" | Positive |
| "ok", "average", "nothing special", câu hỏi thuần túy | Neutral |
| "hate", "terrible", "waste", "uninstall", "1 star" | Negative |
| Irony/sarcasm | Phân tích context, thường là Negative |
| Backhanded compliment ("good for beginners but...") | Split: Positive + Negative |

### Xử lý ngôn ngữ đặc thù:
- JP: direct complaining rất hiếm → indirect complaints ("ちょっと使いにくい" = "a bit hard to use" = significant complaint)
- VN: thẳng thắn hơn, emoji hay dùng để soften
- TW: formal trong reviews, informal trong social comments
- ID: enthusiastic positives hay cũng viết ngắn, cần đọc kỹ context

---

## Bước 4 — Perception Gap Analysis

### Công thức tính Gap:

```
Brand Intent Score: Brand muốn dimension X được rate 9/10
Actual Perception Score: Từ data, dimension X trung bình 6.5/10
Perception Gap = 9 - 6.5 = 2.5 (cần thu hẹp)
```

*Nếu không có numeric data: estimate từ sentiment ratio*

```
Perception Score (estimated) = (Positive_count / Total_relevant) × 10
```

### Interpretation:
| Gap | Ý nghĩa |
|---|---|
| 0–1 | Brand performing as intended — maintain |
| 1–2 | Minor gap — communication issue or delivery issue |
| 2–4 | Significant gap — investigate root cause |
| >4 | Major misalignment — brand promise vs. reality broken |

### Root Cause Categories:
- **Communication Gap**: Brand đang deliver tốt nhưng user không nhận ra (→ fix messaging)
- **Delivery Gap**: Brand chưa deliver được promise (→ fix product/service)
- **Expectation Gap**: Brand tạo kỳ vọng quá cao so với thực tế (→ reset expectations)
- **Segment Gap**: Một nhóm user hài lòng, nhóm khác không (→ phân tích per-segment)

---

## Bước 5 — Top Themes Documentation

### Format cho mỗi theme:
```
**[Theme Name]**
- Mentions: [N] ([X]% of total)
- Sentiment: [Positive/Negative/Mixed]
- Representative quotes:
  - "[Quote 1]" — [Platform, Date, Market]
  - "[Quote 2]" — [Platform, Date, Market]
- Brand dimension affected: [dimension]
- Perception gap impact: [High/Medium/Low]
```

### Ưu tiên themes theo ma trận:

| | High Brand Impact | Low Brand Impact |
|---|---|---|
| **High Volume** | Critical to address | Monitor |
| **Low Volume** | Investigate | Ignore |

---

## Bước 6 — Khuyến Nghị Brand Communication

Dựa trên gap analysis, đề xuất theo 3 loại:

### Type 1 — Messaging Fix (Brand nói chưa đúng)
*Khi gap = Communication Gap*
> "Users không cảm nhận được [X] mặc dù brand đang deliver [X]. → Đề xuất: highlight [specific feature/benefit] trong upcoming content, thay đổi [specific messaging element]"

### Type 2 — Product/Experience Fix (Brand chưa deliver đủ)
*Khi gap = Delivery Gap*
> "Users consistently phàn nàn về [X]. Brand đang hứa [Y] nhưng trải nghiệm thực tế là [Z]. → Đề xuất: escalate [specific issue] lên product team; trong khi đó, tone down promise về [X] trong brand communication"

### Type 3 — Expectation Management (Brand đặt kỳ vọng quá cao)
*Khi gap = Expectation Gap*
> "Brand messaging tạo kỳ vọng [X] nhưng thực tế là [Y]. → Đề xuất: reframe messaging từ [current angle] sang [more accurate angle] để avoid disappointment"

---

## Template — Brand Perception Map

```
Brand Dimension    | Target (Brand Intent) | Actual (User Perception) | Gap | Root Cause
-------------------|----------------------|--------------------------|-----|------------
Effectiveness      |         9            |           7.5            | 1.5 | Delivery Gap
Ease of Use        |         8            |           8.2            | -0.2| Overperforming
Content Quality    |         9            |           6.0            | 3.0 | Delivery Gap (CRITICAL)
Value for Money    |         7            |           7.0            | 0   | Aligned
Design/UX          |         8            |           5.5            | 2.5 | Delivery Gap (HIGH)
Brand Trust        |         9            |           8.5            | 0.5 | Aligned (good)
```

---

## Competitive Sentiment Context *(Optional)*

Khi có competitor data:
- So sánh Perception Scores vs. competitors per dimension
- Xác định: "Brand đang dẫn đầu ở đâu? Đang thua ở đâu?"
- Ưu tiên fix những gaps ở dimensions mà competitors đang lead

Đọc `Reports/Competitors/` nếu có competitor research reports trong project.
