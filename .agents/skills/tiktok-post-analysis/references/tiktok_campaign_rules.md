# TikTok Campaign Rules

Use these rules only when judging whether a TikTok post qualifies for the Mazii campaign and how much it should be rewarded.

## 1. Basic Requirements

- Platform: TikTok.
- Format: short video or photo carousel.
- Visibility: the post must be public.
- Account: the post should be published from the creator's personal TikTok account.

## 2. Content Requirements

The post must fit at least one of these content types:

- Japanese knowledge content that is explicitly explained with Mazii or cited from the Mazii app.
- Exam review / study experience content that includes practical tips for using Mazii features to revise or study.

## 3. Format Requirements

- Video length: 15 to 60 seconds.
- Photo carousel: at least 3 images.
- Mazii should appear as early as possible:
  - For video, ideally by second 10.
  - For photo carousel, ideally by the 3rd image.
- For video posts, Mazii should occupy at least 1/3 of the total duration.
- A Mazii logo or app icon by itself is not enough visual evidence. The post should show an actual Mazii app screen, feature UI, or content clearly cited from/created with Mazii.
- Generic Japanese-learning content such as kanji cards, vocabulary slides, or study tips should not be counted as Mazii evidence unless the Mazii app screen, feature, or source is visible.
- A cropped app-like screen is not enough if it cannot be identified as Mazii. Confirm the UI against the Mazii Figma visual reference and the product feature list; if the screen could be from another dictionary/study app or does not show a recognizable Mazii feature, mark it as not eligible.
- Hashtags or a pasted logo should not be used as a substitute for visual proof that the shown app screen is Mazii.

## 4. Hashtag Requirements

The post must include:

- `#mazii`
- `#congdongJLPT`

Other hashtags are allowed, but these two are mandatory.

## 5. Timing Rule

- Reward eligibility is based on view count measured within 72 hours after posting.
- Only posts that satisfy the content and format requirements should be considered for reward tiers.

## 6. Duplicate Content Rule

- A TikTok post can qualify only once per campaign sheet.
- Treat rows as duplicate content when they resolve to the same TikTok `item_id` / canonical post URL, even if the submitted short links are different.
- Keep the earliest valid submission as the candidate for reward. Mark later duplicate rows as not eligible and do not assign a payout tier.
- If two posts are not the same `item_id` but appear to reuse the same slides/video content, mark the later row for double check unless the duplicate can be confirmed from the canonical metadata or media evidence.

## 7. Competing App / External Tool Mentions

- If OCR or visible content clearly mentions another learning app or external study tool such as Quizlet, Anki, Duolingo, Busuu, LingoDeer, or Memrise, do not count the post as eligible by default.
- When the same post also has real Mazii evidence, mark it as not eligible but lower the confidence below `7/10` and set `Double Check` to `Cần check chéo`.
- Use high-confidence rejection only when the non-Mazii app/tool is clearly the main promoted product or the post lacks meaningful Mazii evidence.

## 8. Reward Tiers

- 500+ views: 50,000 VND
- 2,000+ views: 100,000 VND
- 5,000+ views: 200,000 VND
- 10,000+ views: 300,000 VND
- 20,000+ views: 500,000 VND
- 70,000+ views: 1,000,000 VND

## 9. Evaluation Notes

- If the post is private, do not count it as eligible.
- If the post does not meet the content or format requirements, it should not receive a reward tier even if the view count is high.
- If the source data is missing or the post cannot be opened, mark the result as unknown instead of guessing.
