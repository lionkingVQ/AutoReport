---
name: tiktok-post-analysis
description: Resolve TikTok short links or direct post URLs and analyze the public post content, metadata, photomode slides, captions, hashtags, and on-screen text. Use when investigating TikTok posts from vt.tiktok.com or tiktok.com/@.../photo|video URLs, especially when the page needs to be resolved, embed metadata extracted, images downloaded, or OCR applied.
---

# TikTok Post Analysis

## Overview

Resolve a TikTok post from a short link or direct URL, extract the public metadata, inspect photomode images or video frames, and summarize the post without guessing.

For Mazii campaign qualification and reward thresholds, also read [references/tiktok_campaign_rules.md](references/tiktok_campaign_rules.md).
For sheet review and column-writing behavior, also read [references/tiktok_sheet_review_workflow.md](references/tiktok_sheet_review_workflow.md).
For calibration examples and visual reference, also read [references/tiktok_examples_reference.md](references/tiktok_examples_reference.md).

## Workflow

1. Resolve the link to the canonical post URL and record the final URL, creator handle, item ID, and post type.
2. Prefer public page metadata first. Inspect the main HTML, then use `https://www.tiktok.com/embed/v2/<itemId>` when the main page is sparse.
3. Extract `itemInfos`, `authorInfos`, `musicInfos`, `imagePostInfo`, and public stats such as plays, likes, shares, and comments.
4. If the embed payload is sparse or returns an error page, fall back to a browser probe with Playwright. Try the canonical page first, then the `/video/` variant for photo posts, and inspect any public JSON or `/api/item/detail/` response that the browser session can reach.
5. Treat photo posts as multi-slide content. Download the visible image URLs into a per-post or per-row subdirectory under `tmp/tiktok_review/`, and inspect each slide separately.
6. Use OCR on dense slides before summarizing them. Prefer OCR for screenshots, handwriting, tables, and scanned notes. Copy the needed OCR text and slide observations into the final notes, then delete the per-post temp images and OCR artifacts immediately after the post has been evaluated.
7. For batch review, never let `tmp/tiktok_review/` accumulate across rows. Clean up each post's temp subdirectory before moving to the next link, unless the user explicitly asks to preserve evidence files for debugging.
8. Separate observed facts from inference. If media or text is not accessible, say so clearly and ask for a screenshot or the original file rather than guessing. If TikTok blocks the page with CAPTCHA or an unavailable-state screen, report that explicitly.

## Extraction Targets

- Canonical URL and creator handle.
- Post type: photo carousel or video.
- Caption text and hashtags.
- Slide-by-slide notes for photomode posts.
- Public stats: plays, likes, shares, comments, and visible engagement signals.
- Any clear uncertainty or missing media.
- If the page is blocked, note whether the embed error page, browser CAPTCHA, or unavailable-state screen prevented extraction.
- Confirm temp media/OCR cleanup when files were downloaded or generated.

## Tools

- Use `scripts/tiktok_post_probe.py` to resolve a post, extract embed metadata, and download photomode images.
- See `references/tiktok_post_workflow.md` for the detailed checklist and analysis template.

## Response Shape

1. State the canonical URL and creator.
2. State whether the post is a photo carousel or a video.
3. Summarize the caption, hashtags, and visible slide content.
4. Call out engagement signals only from observed metadata.
5. Flag any missing media or uncertain OCR results explicitly.
