#!/usr/bin/env python3
"""Lọc tập bài Reddit đã crawl: ngưỡng bình luận → khử trùng lặp → loại rao vặt → chấm liên quan.

Chạy sau `scripts/reddit_voice_crawl.py`. Bốn chặng, MỖI chặng ghi lại lý do loại vào cột
riêng nên người đọc kiểm được từng bài vì sao rớt:

  1. `min_comments`  — chỉ giữ dòng type=post có num_comments >= ngưỡng.
  2. `dedup`         — trùng thread_id / trùng permalink / bài chéo (crosspost) / trùng tiêu đề+tác giả.
  3. `spam`          — rao dịch vụ, quảng cáo môi giới, để lại Zalo/DM/inbox, affiliate/referral,
                       tin tuyển dụng. CHỈ bắt khi bài ĐANG CHÀO MỜI; bài kể trải nghiệm có nhắc
                       tên môi giới/ứng dụng thì GIỮ.
  4. `relevance`     — chấm theo tín hiệu chủ đề (bối cảnh Nhật × cơ chế di cư × nhóm vấn đề).
                       Đây là chặng SÀNG, không phải phán quyết cuối: bài đạt sàng được ghi ra
                       `candidates_for_review.csv` để người (hoặc lượt đọc sau) đọc tiêu đề + nội dung
                       rồi chốt. Có `--verdicts <file.csv>` thì áp phán quyết đã chốt đó.

Từ điển tín hiệu + luật rao vặt nằm trong khối `filters` của chính file plan — engine không gõ
cứng chủ đề nào.

Usage:
    python scripts/reddit_voice_filter.py --plan config/reddit_voice_plans/japan_migration.json \
        --product MA --dataset-dir "<thư mục kết quả crawl>"
    python scripts/reddit_voice_filter.py --plan ... --product MA --dataset-dir ... \
        --verdicts <thư mục>/relevance_verdicts.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402
from reddit_voice_crawl import load_raw_rows  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
csv.field_size_limit(10_000_000)

OUT_FIELDS = [
    "language",
    "lang_code",
    "subreddit",
    "query",
    "queries_all",
    "thread_id",
    "type",
    "title",
    "text",
    "author",
    "score",
    "num_comments",
    "upvote_ratio",
    "flair",
    "created_date_utc",
    "retrieved_utc",
    "permalink",
    "url",
    "relevance_score",
    "relevance_signals",
    "relevance_verdict",
    "spam_flags",
    "drop_stage",
    "drop_reason",
]

STAT_FIELDS = [
    "language",
    "subreddit",
    "query",
    "raw_posts",
    "ge5_comments",
    "relevant_posts",
    "spam_removed",
    "duplicates_removed",
    "final_posts",
]


def strip_accents(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn")


def haystack(row: dict[str, str]) -> str:
    base = f"{row.get('title','')} \n {row.get('text','')}".lower()
    return base + "\n" + strip_accents(base)


def compile_terms(terms: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    out = []
    for term in terms:
        low = term.lower()
        variants = {low, strip_accents(low)}
        alts = "|".join(re.escape(v) for v in sorted(variants))
        # \b không bám được chữ Miến/Nhật → dùng biên "không phải chữ cái latin" khi cần.
        pattern = re.compile(rf"(?<![a-z0-9]){alts}(?![a-z0-9])")
        out.append((term, pattern))
    return out


def any_hit(text: str, terms: list[tuple[str, re.Pattern[str]]]) -> list[str]:
    return [name for name, pat in terms if pat.search(text)]


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def write_csv(path: Path, fields: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, quoting=csv.QUOTE_ALL, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Lọc tập bài Reddit đã crawl.")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--product")
    ap.add_argument("--dataset-dir", required=True, help="Thư mục chứa reddit_raw_posts.csv")
    ap.add_argument("--min-comments", type=int, default=5)
    ap.add_argument("--verdicts", default="", help="CSV phán quyết liên quan đã chốt (thread_id,verdict[,note]).")
    args = ap.parse_args(argv)

    plan_path = Path(args.plan)
    if not plan_path.is_absolute():
        plan_path = REPO_ROOT / plan_path
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    filters = plan.get("filters") or {}

    ds_dir = Path(args.dataset_dir)
    if not ds_dir.is_absolute():
        base = raw_dir("Social Data", "research_voice", code=args.product)
        ds_dir = base / args.dataset_dir if not (REPO_ROOT / args.dataset_dir).exists() else REPO_ROOT / args.dataset_dir
    # File thô được cắt thành nhiều mảnh theo ngôn ngữ (xem reddit_voice_crawl.write_raw_rows) —
    # đọc qua helper của bộ kéo để hai bên không lệch quy ước đặt tên.
    rows = load_raw_rows(ds_dir)
    if not rows:
        raise SystemExit(f"Không thấy file thô nào trong {ds_dir}")

    japan_ctx = compile_terms(filters.get("japan_context", []))
    mechanism = compile_terms(filters.get("mechanism", []))
    pain_money = compile_terms(filters.get("pain_money", []))
    pain_work = compile_terms(filters.get("pain_work_social", []))
    firsthand = compile_terms(filters.get("firsthand", []))
    spam_solicit = compile_terms(filters.get("spam_solicitation", []))
    spam_recruit = compile_terms(filters.get("spam_recruitment", []))
    spam_affiliate = compile_terms(filters.get("spam_affiliate", []))
    japan_native_subs = {s.lower() for s in filters.get("japan_native_subreddits", [])}
    min_score = int(filters.get("min_relevance_score", 3))

    verdicts: dict[str, str] = {}
    if args.verdicts:
        vpath = Path(args.verdicts)
        if not vpath.is_absolute():
            vpath = REPO_ROOT / vpath if (REPO_ROOT / vpath).exists() else ds_dir / args.verdicts
        if vpath.exists():
            with vpath.open(encoding="utf-8-sig", newline="") as fh:
                for r in csv.DictReader(fh):
                    tid = (r.get("thread_id") or "").strip()
                    if tid:
                        verdicts[tid] = (r.get("verdict") or "").strip().lower()
            print(f"Đã nạp {len(verdicts)} phán quyết liên quan từ {vpath.name}")

    # --- gộp các lượt tìm thấy cùng một bài, giữ đủ danh sách truy vấn đã chạm tới nó ---
    by_thread: dict[str, dict[str, Any]] = {}
    queries_hit: dict[str, list[str]] = defaultdict(list)
    raw_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    dup_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    pair_of_thread: dict[str, tuple[str, str, str]] = {}

    for row in rows:
        pair = (row["language"], row["subreddit"], row["query"])
        raw_per_pair[pair] += 1
        tid = row["thread_id"]
        queries_hit[tid].append(f"r/{row['subreddit']}::{row['query']}")
        if tid in by_thread:
            dup_per_pair[pair] += 1
            continue
        by_thread[tid] = row
        pair_of_thread[tid] = pair

    # trùng theo permalink / bài chéo / tiêu đề+tác giả
    seen_link: dict[str, str] = {}
    seen_title: dict[str, str] = {}
    dropped: list[dict[str, Any]] = []
    kept: dict[str, dict[str, Any]] = {}

    for tid, row in by_thread.items():
        pair = pair_of_thread[tid]
        link = (row.get("permalink") or "").strip().lower()
        title_key = (strip_accents((row.get("title") or "").lower().strip()), (row.get("author") or "").strip())
        xpost = (row.get("crosspost_parent") or "").replace("t3_", "").strip()

        reason = ""
        if link and link in seen_link:
            reason = f"trùng permalink với {seen_link[link]}"
        elif xpost and xpost in kept:
            reason = f"bài chéo của {xpost}"
        elif title_key[0] and title_key in seen_title:
            reason = f"trùng tiêu đề+tác giả với {seen_title[title_key]}"

        if reason:
            dup_per_pair[pair] += 1
            row = dict(row)
            row["drop_stage"] = "dedup"
            row["drop_reason"] = reason
            dropped.append(row)
            continue

        if link:
            seen_link[link] = tid
        if title_key[0]:
            seen_title[title_key] = tid
        kept[tid] = row

    ge5: dict[str, dict[str, Any]] = {}
    for tid, row in kept.items():
        try:
            n = int(float(row.get("num_comments") or 0))
        except ValueError:
            n = 0
        if row.get("type") != "post" or n < args.min_comments:
            row = dict(row)
            row["drop_stage"] = "min_comments"
            row["drop_reason"] = f"num_comments={n} < {args.min_comments}"
            dropped.append(row)
            continue
        ge5[tid] = row

    spam_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    after_spam: dict[str, dict[str, Any]] = {}
    for tid, row in ge5.items():
        text = haystack(row)
        flags = []
        solicit = any_hit(text, spam_solicit)
        recruit = any_hit(text, spam_recruit)
        affil = any_hit(text, spam_affiliate)
        if solicit:
            flags.append("solicitation:" + "|".join(solicit[:4]))
        if recruit:
            flags.append("recruitment:" + "|".join(recruit[:4]))
        if affil:
            flags.append("affiliate:" + "|".join(affil[:4]))
        row = dict(row)
        row["spam_flags"] = "; ".join(flags)
        # Chào mời = có lời rao DỊCH VỤ/tuyển dụng/affiliate. Một mình "nhắc tên môi giới" không tính.
        is_spam = bool(affil) or bool(recruit) or len(solicit) >= 2
        if is_spam:
            row["drop_stage"] = "spam"
            row["drop_reason"] = row["spam_flags"]
            spam_per_pair[pair_of_thread[tid]] += 1
            dropped.append(row)
            continue
        after_spam[tid] = row

    sieved: list[dict[str, Any]] = []
    for tid, row in after_spam.items():
        text = haystack(row)
        sub_is_japan = row["subreddit"].lower() in japan_native_subs
        hits_japan = any_hit(text, japan_ctx)
        hits_mech = any_hit(text, mechanism)
        hits_money = any_hit(text, pain_money)
        hits_work = any_hit(text, pain_work)
        hits_first = any_hit(text, firsthand)

        score = 0
        if sub_is_japan or hits_japan:
            score += 2
        if hits_mech:
            score += 2 + min(len(hits_mech) - 1, 2)
        if hits_money:
            score += 1 + min(len(hits_money) - 1, 1)
        if hits_work:
            score += 1 + min(len(hits_work) - 1, 1)
        if hits_first:
            score += 1
        # Không có bối cảnh Nhật ở sub ngoài Nhật → không thể là bài của tập nghiên cứu.
        if not sub_is_japan and not hits_japan:
            score = 0

        signals = []
        if hits_japan:
            signals.append("japan:" + "|".join(hits_japan[:3]))
        if sub_is_japan:
            signals.append("japan_sub")
        if hits_mech:
            signals.append("mechanism:" + "|".join(hits_mech[:4]))
        if hits_money:
            signals.append("money:" + "|".join(hits_money[:4]))
        if hits_work:
            signals.append("work_social:" + "|".join(hits_work[:4]))
        if hits_first:
            signals.append("firsthand:" + "|".join(hits_first[:2]))

        row = dict(row)
        row["relevance_score"] = str(score)
        row["relevance_signals"] = "; ".join(signals)
        row["queries_all"] = " || ".join(sorted(set(queries_hit[tid])))
        row["relevance_verdict"] = verdicts.get(tid, "")
        sieved.append(row)

    candidates = [r for r in sieved if int(r["relevance_score"]) >= min_score]
    below = [r for r in sieved if int(r["relevance_score"]) < min_score]
    for r in below:
        r["drop_stage"] = "relevance_sieve"
        r["drop_reason"] = f"score={r['relevance_score']} < {min_score}"
        dropped.append(r)

    if verdicts:
        final = [r for r in candidates if r["relevance_verdict"] in ("relevant", "yes", "1", "true")]
        for r in candidates:
            if r["relevance_verdict"] not in ("relevant", "yes", "1", "true"):
                r["drop_stage"] = "relevance_review"
                r["drop_reason"] = f"verdict={r['relevance_verdict'] or 'chưa chấm'}"
                dropped.append(r)
    else:
        final = candidates

    rel_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    final_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    ge5_per_pair: dict[tuple[str, str, str], int] = defaultdict(int)
    for tid in ge5:
        ge5_per_pair[pair_of_thread[tid]] += 1
    for r in candidates:
        rel_per_pair[pair_of_thread[r["thread_id"]]] += 1
    for r in final:
        final_per_pair[pair_of_thread[r["thread_id"]]] += 1

    stats = []
    for pair in sorted(raw_per_pair, key=lambda p: (p[0], p[1], p[2])):
        language, subreddit, query = pair
        stats.append(
            {
                "language": language,
                "subreddit": subreddit,
                "query": query,
                "raw_posts": raw_per_pair[pair],
                "ge5_comments": ge5_per_pair.get(pair, 0),
                "relevant_posts": rel_per_pair.get(pair, 0),
                "spam_removed": spam_per_pair.get(pair, 0),
                "duplicates_removed": dup_per_pair.get(pair, 0),
                "final_posts": final_per_pair.get(pair, 0),
            }
        )

    final_sorted = sorted(final, key=lambda r: (r["language"], r["subreddit"], -int(float(r["num_comments"] or 0))))
    write_csv(ds_dir / "reddit_filtered_posts.csv", OUT_FIELDS, final_sorted)
    write_csv(ds_dir / "reddit_dropped_posts.csv", OUT_FIELDS, dropped)
    write_csv(ds_dir / "filter_stats_by_query.csv", STAT_FIELDS, stats)
    if not verdicts:
        write_csv(ds_dir / "candidates_for_review.csv", OUT_FIELDS, sorted(candidates, key=lambda r: (r["language"], r["subreddit"])))

    summary = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "raw_rows": len(rows),
        "unique_threads": len(by_thread),
        "after_dedup": len(kept),
        "duplicates_removed": len(rows) - len(kept),
        "ge_min_comments": len(ge5),
        "min_comments": args.min_comments,
        "spam_removed": len(ge5) - len(after_spam),
        "sieve_candidates": len(candidates),
        "sieve_min_score": min_score,
        "verdicts_applied": len(verdicts),
        "final_posts": len(final),
    }
    (ds_dir / "filter_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for k, v in summary.items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
