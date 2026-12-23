# Indonesia Japanese-Learning Public Voice Manifest — YouTube

- Generated at: 2026-10-27
- Scope: public YouTube comments only; no login; no CAPTCHA/security bypass.
- Output directory: `Raw Data/Social Data/research_voice/ja/indonesia`

## Tools / Libraries

- `yt-dlp` (tools/bin/yt-dlp.exe, v2026.07.04): `ytsearch` discovery (`--flat-playlist`) + `--write-comments --skip-download` per video, `comment_sort=top;max_comments=80`.
- Filter: kept comments matching Indonesian function-word signal + firsthand marker (saya/aku/kita/...), dropped spam/recruitment/ad patterns.
- Translation: `deep-translator` `MyMemoryTranslator` (source id-ID → target en-GB). GoogleTranslator backend hit `TooManyRequests` (429) on this environment — switched to MyMemory.

## Discovery queries

"kerja di Jepang pengalaman", "magang Jepang tokutei ginou", "hidup di Jepang TKI", "belajar bahasa Jepang untuk kerja", "pengalaman jadi kenshusei Jepang" — 8 results/query via `ytsearch8:`.

## Video selection

19 candidates picked (personal vlog/experience channels preferred; excluded pure language-course channels e.g. "WaGoMu #JapaneseClass" lesson videos, "Ryu Sensei's Japanese Class", news-aggregator clip channels). 3 videos had comments disabled or near-zero raw comments (`BR-KRu9L87c`, `bRZw8KMk5b4`, `f_J51GepLzQ`, `FDjS8Sbb01U` — 4 total yielded 0-1 usable comments). 16 videos contributed usable rows.

## Capability Map

### YouTube comments
- Status: `works`
- Rows/items collected (kept after filter): **198**
- Translation: 191/198 succeeded, 7 errors (kept blank `comment_en`, raw `comment_id` still usable)
- Videos attempted: 19 · contributing (kept>0): 16

## Output Files

- `id_youtube_comments.csv`: 198 rows. Columns: `channel, video_title, video_url, comment_id, comment_en, likes, date`.

## Known Gaps

- Comment `date` field is YouTube's relative time text at scrape time (e.g. "2 months ago"), not an absolute date — same limitation class as Myanmar's pull.
- Machine translation (MyMemory) is lower quality than Google's on slang/code-switched Indonesian (ejaan gaul, abbreviations like "gw/lo/klo/dlu") — read `comment_id` (original) when `comment_en` looks garbled.
- No TikTok/Facebook attempted for this pull (out of scope for this directive — Facebook Group access already ruled out project-wide; TikTok comment scraping already known-blocked from the Myanmar attempt).

## Re-run

```bash
yt-dlp "ytsearch8:<query>" --flat-playlist --print "%(id)s | %(title)s | %(channel)s"
yt-dlp "https://www.youtube.com/watch?v=<id>" --write-comments --skip-download --no-warnings \
  --extractor-args "youtube:comment_sort=top;max_comments=80" -o "%(id)s.%(ext)s"
```
