"""
Extract voice-rich post samples from Reddit raw CSVs for peer-voice reference building.

Logic:
- Per subreddit, classify posts into 3 buckets based on score/ratio/selftext richness:
  * ENDORSED: high score + high ratio + non-trivial selftext = community-approved voice
  * CONTROVERSIAL: low ratio = anti-pattern voice (what gets downvoted)
  * VENT/STORY: long selftext + flair indicates story/discussion = vulnerability voice

- Output: voice_samples_{subreddit}.csv with bucket label + condensed text.
- Also output: top_threads_for_comment_fetch.csv with permalinks ranked by engagement
  (score + num_comments) — top 30 across all 4 subs for Phase 2 WebFetch.

Usage:
    python scripts/extract_reddit_voice_samples.py
"""

import csv
import sys
from pathlib import Path

RAW_DIR = Path("Raw Data/Social Data/reddit")
OUT_DIR = Path("Raw Data/Social Data/reddit/voice_samples")
OUT_DIR.mkdir(parents=True, exist_ok=True)

SUBS = [
    ("learnjapanese", "reddit_learnjapanese_2025-10_2026-04.csv"),
    ("anki", "reddit_anki_2025-10_2026-04.csv"),
    ("wanikani", "reddit_wanikani_2025-10_2026-04.csv"),
    ("movingtojapan", "reddit_movingtojapan_2025-10_2026-04.csv"),
]

# Per-sub thresholds (calibrated from distribution scan)
THRESHOLDS = {
    "learnjapanese":  {"endorsed_score": 100, "endorsed_ratio": 0.90, "contro_ratio": 0.50, "min_selftext": 150},
    "anki":           {"endorsed_score":  40, "endorsed_ratio": 0.90, "contro_ratio": 0.50, "min_selftext": 100},
    "wanikani":       {"endorsed_score":  20, "endorsed_ratio": 0.92, "contro_ratio": 0.65, "min_selftext": 100},
    "movingtojapan":  {"endorsed_score":  10, "endorsed_ratio": 0.75, "contro_ratio": 0.25, "min_selftext": 200},
}

VENT_FLAIRS = {"Discussion", "Studying", "Experiences", "Fluff", "General"}
STORY_KEYWORDS = ("burnout", "burned out", "quit", "gave up", "give up", "frustrated",
                  "depressed", "stuck", "plateau", "hate", "lost motivation",
                  "overwhelmed", "review hell", "kanji wall", "i finally", "i passed",
                  "n1", "after years", "after months")


def classify(row, sub):
    """Return list of bucket labels for the row (can match multiple)."""
    th = THRESHOLDS[sub]
    try:
        score = int(row.get("score") or 0)
    except (ValueError, TypeError):
        score = 0
    try:
        ratio = float(row.get("upvote_ratio") or 0)
    except (ValueError, TypeError):
        ratio = 0
    try:
        ncomm = int(row.get("num_comments") or 0)
    except (ValueError, TypeError):
        ncomm = 0
    selftext = row.get("selftext", "") or ""
    title = row.get("title", "") or ""
    flair = row.get("flair", "") or ""
    stickied = row.get("stickied", "").lower() == "true"

    if stickied or len(selftext) < 30:
        return [], score, ratio, ncomm

    # Skip mega-FAQ daily threads (auto-generated)
    if "daily thread" in title.lower() or "weekly thread" in title.lower():
        return [], score, ratio, ncomm

    buckets = []
    text_lower = (title + " " + selftext).lower()

    # ENDORSED: community-approved voice
    if score >= th["endorsed_score"] and ratio >= th["endorsed_ratio"] and len(selftext) >= th["min_selftext"]:
        buckets.append("endorsed")

    # CONTROVERSIAL: anti-pattern voice (downvoted)
    if ratio <= th["contro_ratio"] and ratio > 0 and len(selftext) >= 50:
        buckets.append("controversial")

    # VENT/STORY: vulnerability/long-form voice
    if (flair in VENT_FLAIRS or any(kw in text_lower for kw in STORY_KEYWORDS)) and len(selftext) >= 300:
        buckets.append("vent_story")

    return buckets, score, ratio, ncomm


def process_sub(sub_key, filename):
    src = RAW_DIR / filename
    if not src.exists():
        print(f"  [!] missing {src}")
        return [], []

    voice_rows = []
    top_threads = []

    with src.open(encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            buckets, score, ratio, ncomm = classify(row, sub_key)
            if not buckets:
                continue

            engagement = score + ncomm * 2  # weight comments more (= conversation density)
            top_threads.append({
                "subreddit": sub_key,
                "id": row.get("id", ""),
                "title": row.get("title", ""),
                "permalink": row.get("permalink", ""),
                "score": score,
                "upvote_ratio": ratio,
                "num_comments": ncomm,
                "engagement_score": engagement,
                "flair": row.get("flair", ""),
                "buckets": "|".join(buckets),
            })

            voice_rows.append({
                "subreddit": sub_key,
                "id": row.get("id", ""),
                "buckets": "|".join(buckets),
                "title": row.get("title", ""),
                "selftext": row.get("selftext", "")[:3000],
                "score": score,
                "upvote_ratio": ratio,
                "num_comments": ncomm,
                "flair": row.get("flair", ""),
                "permalink": row.get("permalink", ""),
                "created_date_utc": row.get("created_date_utc", ""),
            })

    out = OUT_DIR / f"voice_samples_{sub_key}.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        if voice_rows:
            w = csv.DictWriter(fh, fieldnames=voice_rows[0].keys(), quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(voice_rows)

    by_bucket = {}
    for r in voice_rows:
        for b in r["buckets"].split("|"):
            by_bucket[b] = by_bucket.get(b, 0) + 1
    print(f"  r/{sub_key}: {len(voice_rows)} voice samples -> {out}")
    print(f"    breakdown: {by_bucket}")

    return voice_rows, top_threads


def main():
    print("Extracting voice samples from 4 subreddits...\n")
    all_threads = []
    for sub_key, fn in SUBS:
        _, threads = process_sub(sub_key, fn)
        all_threads.extend(threads)

    # Identify top 30 threads for comment fetch (balanced across subs)
    print("\n=== Top threads for comment fetch (Phase 2) ===")
    top_per_sub = {}
    for t in all_threads:
        top_per_sub.setdefault(t["subreddit"], []).append(t)

    selected = []
    quotas = {"learnjapanese": 12, "anki": 8, "wanikani": 4, "movingtojapan": 8}
    for sub, lst in top_per_sub.items():
        lst.sort(key=lambda x: x["engagement_score"], reverse=True)
        # Mix endorsed (high) + controversial (anti-pattern) — 70/30 split
        endorsed = [t for t in lst if "endorsed" in t["buckets"] or "vent_story" in t["buckets"]]
        contro = [t for t in lst if "controversial" in t["buckets"]]
        q = quotas.get(sub, 4)
        n_endorsed = int(q * 0.7)
        n_contro = q - n_endorsed
        selected.extend(endorsed[:n_endorsed])
        selected.extend(contro[:n_contro])
        print(f"  r/{sub}: picked {n_endorsed} endorsed + {n_contro} controversial")

    out = OUT_DIR / "top_threads_for_comment_fetch.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=selected[0].keys(), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(selected)
    print(f"\nTotal selected: {len(selected)} threads -> {out}")


if __name__ == "__main__":
    main()
