# TikTok Post Workflow

## Purpose

Use this workflow to investigate a TikTok post from a short link or a direct URL and turn it into a factual summary.

## Preferred Source Order

1. Resolve the short link and record the final canonical URL.
2. Inspect the canonical page for obvious metadata.
3. Open `https://www.tiktok.com/embed/v2/<itemId>` and read the embedded `videoData` payload.
4. If the embed page is sparse, blocked, or returns an error shell, fall back to a browser probe with Playwright. Try the canonical URL first, then the `/video/` variant for photo posts, and inspect any public JSON or `/api/item/detail/` response the browser session can capture.
5. Download photomode images when the post is a photo carousel, using a per-post or per-row subdirectory under `tmp/tiktok_review/`.
6. Run OCR on dense images or screenshots before interpreting the content.
7. After recording the slide notes and OCR text needed for the final answer, delete that post's temp media and OCR files before processing another link.

## What To Extract

- `itemInfos.id`
- `itemInfos.text`
- `itemInfos.createTime`
- `authorInfos.uniqueId`
- `authorInfos.nickName`
- `musicInfos.musicName`
- `musicInfos.authorName`
- `imagePostInfo.displayImages`
- `video.urls`
- `diggCount`
- `shareCount`
- `playCount`
- `commentCount`

## Common Patterns

- Photo posts usually have `video.urls` empty and one or more `displayImages` entries.
- The caption is often only hashtags, so the slide content carries most of the meaning.
- A sparse main page does not mean the post is inaccessible. The embed page often contains the useful payload.
- `oEmbed` is not the primary path for this workflow; prefer the embed payload instead.
- If TikTok returns CAPTCHA, `Video currently unavailable`, or `This page isn't available`, record that as the reason data could not be extracted instead of guessing.

## OCR Checklist

- Crop or downscale large scans before OCR if the first pass is noisy.
- Read slide titles, app screens, worksheets, and handwritten notes separately.
- If OCR is uncertain, keep the result as a best-effort reading and say so.
- Do not keep OCR artifacts by default. Preserve only the extracted text and observations in the answer, sheet notes, or review log.
- For batch work, clean up the per-post temp directory immediately after the post is evaluated so large runs do not fill disk space.

## Output Template

- Canonical URL: ...
- Creator: ...
- Post type: ...
- Caption: ...
- Slides:
  - Slide 1: ...
  - Slide 2: ...
- Stats: ...
- Notes: ...
- Uncertainty: ...
- Temp cleanup: completed / not applicable / skipped because ...
