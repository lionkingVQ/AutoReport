"""
Build a compressed voice digest from voice samples + comments for synthesis.

Output: voice_samples/voice_digest.md
- Per subreddit: top endorsed posts (full text), top controversial, top vent_story
- Top comments per subreddit (full text)
- Slang/jargon frequency table
- Opening phrase patterns (first 4 words of titles)
- Anti-pattern signals (controversial markers)

Usage:
    python scripts/build_reddit_voice_digest.py
"""

import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

VS_DIR = Path("Raw Data/Social Data/reddit/voice_samples")
OUT = VS_DIR / "voice_digest.md"

SUBS = ["learnjapanese", "anki", "wanikani", "movingtojapan"]

# Slang/jargon dictionary — JP-learning + community-specific
SLANG_TERMS = [
    # JP-learning core
    "kanji", "hiragana", "katakana", "kana", "joyo", "particle", "particles",
    "keigo", "pitch accent", "pitch", "furigana", "stroke order",
    # Method/tool jargon
    "srs", "anki", "leech", "leeches", "mature card", "mature cards", "young cards",
    "ease hell", "review hell", "card debt", "debt", "fsrs", "retention rate",
    "wanikani", "wk", "burned", "crabigator", "yomitan", "yomichan", "10ken",
    "renshuu", "bunpro", "tobira", "genki", "tae kim", "cure dolly", "sakubi",
    "remembering the kanji", "rtk", "core 2k", "core 6k", "kaishi 1.5k",
    "tango", "jpdb", "migaku", "asbplayer",
    # Approach/philosophy
    "immersion", "immersion-based", "input", "comprehensible input", "ci",
    "ajatt", "mia", "refold", "output", "output paranoia", "sentence mining",
    "i+1", "n+1", "isolation", "graded reader", "graded readers", "tadoku",
    # Community shorthand
    "n5", "n4", "n3", "n2", "n1", "jlpt", "fluent", "fluency", "intermediate",
    "advanced", "beginner",
    # Common acronyms
    "tldr", "tl;dr", "eli5", "iirc", "imo", "imho", "fwiw", "afaik", "ymmv",
    "op", "yta", "nah",
    # Vibe markers
    "review hell", "kanji wall", "intermediate plateau", "the wall",
    "burnout", "burned out", "burn out", "plateau",
    # Reddit-meta
    "downvote", "upvote", "mods", "mod", "this sub", "the sub", "sub", "stickied",
]


def load(sub):
    p = VS_DIR / f"voice_samples_{sub}.csv"
    rows = []
    if not p.exists():
        return rows
    with p.open(encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            try:
                r["score"] = int(r["score"])
                r["upvote_ratio"] = float(r["upvote_ratio"])
                r["num_comments"] = int(r["num_comments"])
            except (ValueError, KeyError):
                continue
            rows.append(r)
    return rows


def load_comments():
    p = VS_DIR / "top_comments.csv"
    if not p.exists():
        return []
    rows = []
    with p.open(encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            try:
                r["comment_score"] = int(r["comment_score"])
            except (ValueError, KeyError):
                continue
            rows.append(r)
    return rows


def shorten(text, n=2200):
    text = text.strip()
    if len(text) <= n:
        return text
    return text[:n] + " ... [truncated]"


def slang_frequency(rows, key="selftext"):
    counter = Counter()
    for r in rows:
        text = (r.get("title", "") + " " + r.get(key, "")).lower()
        for term in SLANG_TERMS:
            if " " in term:
                if term in text:
                    counter[term] += text.count(term)
            else:
                # word boundary
                pat = r"\b" + re.escape(term) + r"\b"
                counter[term] += len(re.findall(pat, text))
    return counter


def opening_phrases(rows, n_words=4, top=25):
    counter = Counter()
    for r in rows:
        title = (r.get("title", "") or "").strip().lower()
        # strip punctuation at start
        title = re.sub(r"^[\W_]+", "", title)
        words = title.split()[:n_words]
        if len(words) >= 2:
            counter[" ".join(words[:2])] += 1
            if len(words) >= 3:
                counter[" ".join(words[:3])] += 1
    return counter.most_common(top)


def has_pattern(text, patterns):
    text_l = text.lower()
    for p in patterns:
        if p in text_l:
            return True
    return False


SELF_DEP = ["i'm an idiot", "i'm dumb", "i'm stupid", "i suck", "i'm trash", "i'm a moron",
            "feeling dumb", "i feel stupid", "i feel like an idiot", "such a noob",
            "feel like giving up", "feel like quitting"]
FRUSTRATION = ["wtf", "lol", "lmao", "fml", "kill me", "i hate", "this is killing",
               "smh", "literally crying", "want to cry", "screw this", "i give up",
               "burned out", "burnt out", "burnout"]
HUMOR = ["lol", "lmao", "lmfao", " :)", " :(", "haha", "imma", "tbh", "ngl",
         "fr fr", "fr,", "no cap", "fr!", "actually", "literally"]


def build():
    out = []
    out.append("# Reddit Voice Digest — JP Learner Communities (Period 2025-10 → 2026-04)\n")
    out.append("> Auto-generated digest from voice samples + top comments. Used as INPUT for building peer-voice-en-reddit-examples.md.\n")
    out.append("---\n")

    all_comments = load_comments()
    all_posts = {sub: load(sub) for sub in SUBS}

    for sub in SUBS:
        rows = all_posts[sub]
        comments = [c for c in all_comments if c["subreddit"] == sub]

        out.append(f"\n# r/{sub}\n")
        out.append(f"\n**Voice samples:** {len(rows)} | **Top comments:** {len(comments)}\n")

        # Slang frequency
        slang = slang_frequency(rows)
        nonzero = [(t, c) for t, c in slang.most_common(40) if c > 0]
        out.append(f"\n## Slang/Jargon frequency (top 40 non-zero, n={sum(slang.values())} hits)\n")
        for term, cnt in nonzero[:40]:
            out.append(f"- `{term}` × {cnt}")
        out.append("")

        # Opening phrases
        ops = opening_phrases(rows)
        out.append(f"\n## Top opening phrases (titles, freq ≥ 2)\n")
        for phrase, cnt in ops:
            if cnt >= 2:
                out.append(f"- \"{phrase}...\" × {cnt}")
        out.append("")

        # Self-dep / Frustration / Humor markers
        sd_count = sum(1 for r in rows if has_pattern(r.get("title","")+" "+r.get("selftext",""), SELF_DEP))
        fr_count = sum(1 for r in rows if has_pattern(r.get("title","")+" "+r.get("selftext",""), FRUSTRATION))
        hu_count = sum(1 for r in rows if has_pattern(r.get("title","")+" "+r.get("selftext",""), HUMOR))
        out.append(f"\n## Voice register prevalence")
        out.append(f"- Self-deprecation markers: {sd_count}/{len(rows)} ({100*sd_count/max(len(rows),1):.1f}%)")
        out.append(f"- Frustration markers: {fr_count}/{len(rows)} ({100*fr_count/max(len(rows),1):.1f}%)")
        out.append(f"- Casual/humor markers: {hu_count}/{len(rows)} ({100*hu_count/max(len(rows),1):.1f}%)")
        out.append("")

        # === ENDORSED posts — TOP 12 by score ===
        endorsed = [r for r in rows if "endorsed" in r["buckets"]]
        endorsed.sort(key=lambda r: r["score"], reverse=True)
        out.append(f"\n## ENDORSED posts (top 12 by score) — community-approved voice\n")
        for i, r in enumerate(endorsed[:12], 1):
            out.append(f"\n### E{i} — {r['flair'] or 'no flair'} | score={r['score']} ratio={r['upvote_ratio']} comments={r['num_comments']}")
            out.append(f"**Title:** {r['title']}")
            out.append(f"**Body:**\n```\n{shorten(r['selftext'], 1800)}\n```")
            out.append(f"**Permalink:** {r['permalink']}\n")

        # === CONTROVERSIAL posts — TOP 10 by num_comments (heat) ===
        contro = [r for r in rows if "controversial" in r["buckets"]]
        contro.sort(key=lambda r: r["num_comments"], reverse=True)
        out.append(f"\n## CONTROVERSIAL posts (top 10 by comments) — anti-pattern voice\n")
        for i, r in enumerate(contro[:10], 1):
            out.append(f"\n### C{i} — {r['flair'] or 'no flair'} | score={r['score']} ratio={r['upvote_ratio']} comments={r['num_comments']}")
            out.append(f"**Title:** {r['title']}")
            out.append(f"**Body:**\n```\n{shorten(r['selftext'], 1500)}\n```")
            out.append(f"**Permalink:** {r['permalink']}\n")

        # === VENT/STORY — TOP 8 by score ===
        vents = [r for r in rows if "vent_story" in r["buckets"] and "endorsed" not in r["buckets"]]
        vents.sort(key=lambda r: r["score"], reverse=True)
        out.append(f"\n## VENT/STORY posts (top 8 by score, excluding already-endorsed) — vulnerability voice\n")
        for i, r in enumerate(vents[:8], 1):
            out.append(f"\n### V{i} — {r['flair'] or 'no flair'} | score={r['score']} ratio={r['upvote_ratio']} comments={r['num_comments']}")
            out.append(f"**Title:** {r['title']}")
            out.append(f"**Body:**\n```\n{shorten(r['selftext'], 1500)}\n```")
            out.append(f"**Permalink:** {r['permalink']}\n")

        # === COMMENTS — Top 25 by score, all threads in this sub ===
        comments.sort(key=lambda c: c["comment_score"], reverse=True)
        out.append(f"\n## TOP COMMENTS (top 25 by score across {len(set(c['thread_id'] for c in comments))} threads) — reaction voice\n")
        for i, c in enumerate(comments[:25], 1):
            out.append(f"\n### CM{i} — score={c['comment_score']} | thread: \"{c['thread_title'][:70]}\"")
            out.append(f"```\n{shorten(c['comment_body'], 1200)}\n```")

        out.append("\n---\n")

    OUT.write_text("\n".join(out), encoding="utf-8")
    print(f"Done. Digest saved to {OUT}")
    print(f"Length: {len(OUT.read_text(encoding='utf-8'))} chars")


if __name__ == "__main__":
    build()
