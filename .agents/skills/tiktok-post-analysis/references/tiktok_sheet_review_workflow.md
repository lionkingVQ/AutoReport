# TikTok Sheet Review Workflow

Use this workflow when reviewing TikTok post rows in the Google Sheet and updating the result columns.

## Scope

This workflow applies to:

- `ID_UGC`
- `VN_UGC`
- `Bản sao của VN_UGC`

## Column Map

Use the sheet headers first. If the tab layout matches the current UGC sheets, use this map:

| Sheet | TikTok Link | Cutoff Time | View Count | Payment Amount | Video Status | Confidence Level | Double Check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ID_UGC` | `E` | `I` | `J` | `L` | not used | `M` | `N` |
| `VN_UGC` | `D` | `I` | `J` | `L` | `M` | `P` | `Q` |
| `Bản sao của VN_UGC` | `D` | `I` | `J` | `L` | `M` | `P` | `Q` |

If the sheet layout changes, follow the header names instead of the letter map.
Current tested rule: on `Bản sao của VN_UGC`, `L` is the payout column, `M` is the status column, `P` is confidence, and `Q` is double check. If extra filler columns exist between them, ignore them.

## Decision Flow

1. Read column `I` to check whether the current time has reached the view-check cutoff.
2. If the cutoff time has not been reached, do not fetch the view count yet.
3. If the cutoff time has been reached, open the TikTok link in the link column and fetch the public view count.
4. Write the view count into column `J` (`Số view sau 72h` / `View sau 72h`).
5. If the view count is at least `500`, materialize any photomode slides or other review media into a per-row subdirectory under `tmp/tiktok_review/`, run OCR on those temp files, and combine the OCR text with the caption, hashtags, author, and public metadata.
6. Evaluate the post against the campaign rules in [tiktok_campaign_rules.md](tiktok_campaign_rules.md) using the media/OCR evidence plus the text metadata. Use the Mazii app visual reference in [tiktok_examples_reference.md](tiktok_examples_reference.md) as calibration, not as a hard layout rule.
   - Do not treat a Mazii logo/app icon alone as sufficient Mazii app evidence. Look for an actual app screen, feature UI, or content clearly cited from/created with Mazii.
   - If a screenshot looks like a dictionary or study app but does not clearly match Mazii UI or a known Mazii feature, mark it as not eligible. Hashtags and pasted logos do not make an ambiguous screen count as Mazii evidence.
7. If the post is eligible, write the outcome in the video-status column (`M` on the VN tabs).
8. If the post is eligible, compute the payment tier from the recorded view count and write it into the payment column (`L`).
9. If the post is not eligible, mark the status as not eligible and do not assign a payout tier.
10. If the confidence score is below `7/10`, write `Cần check chéo` in the `Double Check` column.
11. After the row decision and required sheet fields are written, delete that row's temp media and OCR artifacts before moving to the next TikTok link.

## Confidence Scale

- Use a `0` to `10` confidence score.
- `10` means the post is clearly eligible or clearly not eligible with strong evidence.
- `7` to `9` means the result is likely correct but needs only light caution.
- Below `7` means the post is ambiguous, visually hard to parse, or otherwise should be checked twice.

## Double Check Rule

- Set `Double Check` to `Cần check chéo` when confidence is below `7/10`.
- Leave `Double Check` blank when confidence is `7/10` or higher unless a human review is otherwise needed.
- If OCR detects another learning app or external study tool but the post also contains meaningful Mazii evidence, keep the video status as not eligible, lower confidence below `7/10`, and set `Double Check` to `Cần check chéo`.

## Payment Rule

Use the campaign reward tiers only after the post passes the content and format check.

- `500+` views: `50,000 VND`
- `2,000+` views: `100,000 VND`
- `5,000+` views: `200,000 VND`
- `10,000+` views: `300,000 VND`
- `20,000+` views: `500,000 VND`
- `70,000+` views: `1,000,000 VND`

## Temp Files

- Keep OCR and media temp files under `tmp/tiktok_review/` while a row is actively being reviewed.
- Use a unique per-row or per-post subdirectory so cleanup is precise.
- Delete the subdirectory immediately after OCR text, slide observations, confidence, status, and payout decisions have been recorded.
- Only preserve temp files when the user explicitly asks for evidence files or when debugging a failed extraction; if preserved, say exactly which path was kept.

## Notes

- Never guess a view count when TikTok blocks access or returns an unavailable screen.
- If the row is not yet due for review, leave the result fields unchanged.
- Prefer consistent wording for status values so the sheet remains filterable.
