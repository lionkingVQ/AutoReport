#!/usr/bin/env python3
"""Bộ ĐỌC-CHỐT liên quan: chia bài chờ duyệt thành mẻ để đọc, rồi gom phán quyết lại.

Vì sao cần: chặng sàng trong `reddit_voice_filter.py` chấm theo từ khoá, mà khớp từ khoá
KHÔNG đủ để nói một bài có thật sự nói về chuyện đi Nhật làm việc hay không — bài du lịch,
bài anime, bài hỏi học tiếng đều trúng cùng bộ từ. Phán quyết cuối phải do người (hoặc một
lượt đọc có hiểu nghĩa) đọc **tiêu đề + nội dung** rồi chốt.

Hai lệnh:

    batches  — xuất `review/batch_NN.md`, mỗi mẻ vài trăm bài, mỗi bài một khối gọn
               (mã bài · sub · số bình luận · tiêu đề · trích nội dung).
    apply    — đọc `review/rejects_NN.txt` (mỗi dòng một mã bài BỊ LOẠI, cho phép ghi chú
               sau dấu cách) rồi dựng `relevance_verdicts.csv` cho cả tập: bài có tên trong
               rejects = not_relevant, mọi bài còn lại TRONG MẺ ĐÃ ĐỌC = relevant.

Quy ước "chỉ liệt kê bài bị loại" là cố ý: tập giữ lại lớn hơn tập loại nhiều lần, liệt kê
chiều ngược lại vừa dài vừa dễ sót. Mẻ nào CHƯA có file rejects thì `apply` bỏ qua và báo ra,
không âm thầm coi cả mẻ là đạt.

Usage:
    python scripts/reddit_voice_review.py batches --dataset-dir <thư mục> --product MA
    python scripts/reddit_voice_review.py apply   --dataset-dir <thư mục> --product MA
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent
csv.field_size_limit(10_000_000)

NEWLINE = chr(10)
BATCH_SIZE = 150
TITLE_CHARS = 150
BODY_CHARS = 260


def resolve_dataset(arg: str, product: str | None) -> Path:
    path = Path(arg)
    if path.is_absolute():
        return path
    if (REPO_ROOT / arg).exists():
        return REPO_ROOT / arg
    return raw_dir("Social Data", "research_voice", code=product) / arg


def squash(text: str, limit: int) -> str:
    flat = " ".join((text or "").split())
    return flat[:limit] + ("…" if len(flat) > limit else "")


def seen_ids(review_dir: Path) -> set[str]:
    """Mã bài đã nằm trong một mẻ đã xuất trước đó."""
    out: set[str] = set()
    for path in sorted(review_dir.glob("seen_*.txt")):
        out.update(x.strip() for x in path.read_text(encoding="utf-8").splitlines() if x.strip())
    return out


def next_batch_number(review_dir: Path) -> int:
    numbers = [int(p.stem.split("_")[1]) for p in review_dir.glob("seen_*.txt")]
    return max(numbers, default=0) + 1


def cmd_batches(ds_dir: Path) -> int:
    src = ds_dir / "candidates_for_review.csv"
    rows = list(csv.DictReader(src.open(encoding="utf-8-sig", newline="")))
    # Xếp theo ngôn ngữ rồi subreddit: đọc liền mạch một cộng đồng thì giữ được ngữ cảnh,
    # nhảy cóc giữa các thị trường làm người đọc chấm lệch tay.
    rows.sort(key=lambda r: (r["language"], r["subreddit"], r["thread_id"]))
    out_dir = ds_dir / "review"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Chia mẻ theo THÀNH PHẦN đã xuất, không theo vị trí trong file: kéo thêm dữ liệu vòng sau
    # làm danh sách ứng viên dài ra, mà đánh số lại theo vị trí thì mọi file rejects đã chấm
    # trỏ sang bài khác — hỏng lặng lẽ. Mẻ đã xuất giữ nguyên, bài mới vào mẻ mới.
    already = seen_ids(out_dir)
    todo = [r for r in rows if r["thread_id"] not in already]
    if not todo:
        print(f"Không có bài mới. Đã xuất trước đó: {len(already)} bài.")
        return 0

    number = next_batch_number(out_dir)
    total = 0
    for index in range(0, len(todo), BATCH_SIZE):
        chunk = todo[index : index + BATCH_SIZE]
        lines = [
            f"# Mẻ {number:02d} — {len(chunk)} bài chờ chốt liên quan",
            "",
            "Giữ bài nếu là tiếng nói THẬT của người chuẩn bị sang / mới sang Nhật (hoặc người",
            "trả lời cho họ) về visa, chi phí-nợ trước khi đi, công việc, thích nghi. Loại bài du",
            "lịch, anime, học tiếng thuần tuý, tin tức không có trải nghiệm cá nhân, rao dịch vụ.",
            "",
            "---",
            "",
        ]
        for row in chunk:
            lines.append(
                f"**{row['thread_id']}** · {row['language']} · r/{row['subreddit']} · "
                f"{row['num_comments']} bình luận"
            )
            lines.append(f"T: {squash(row['title'], TITLE_CHARS)}")
            body = squash(row["text"], BODY_CHARS)
            lines.append(f"B: {body if body else '(không có nội dung)'}")
            lines.append("")
        (out_dir / f"batch_{number:02d}.md").write_text(NEWLINE.join(lines), encoding="utf-8")
        (out_dir / f"seen_{number:02d}.txt").write_text(
            NEWLINE.join(r["thread_id"] for r in chunk) + NEWLINE, encoding="utf-8"
        )
        number += 1
        total += 1

    print(f"Đã xuất {total} mẻ mới ({len(todo)} bài) vào {out_dir.relative_to(REPO_ROOT)}")
    print(f"Chốt xong thì ghi {out_dir.relative_to(REPO_ROOT)}/rejects_NN.txt — mỗi dòng một mã bài BỊ LOẠI.")
    return 0


def cmd_apply(ds_dir: Path) -> int:
    src = ds_dir / "candidates_for_review.csv"
    rows = {r["thread_id"]: r for r in csv.DictReader(src.open(encoding="utf-8-sig", newline=""))}
    review_dir = ds_dir / "review"

    verdicts: list[dict[str, str]] = []
    missing: list[int] = []
    rejected_total = 0
    reviewed_ids: set[str] = set()

    for seen_file in sorted(review_dir.glob("seen_*.txt")):
        number = int(seen_file.stem.split("_")[1])
        batch_ids = [x.strip() for x in seen_file.read_text(encoding="utf-8").splitlines() if x.strip()]
        reject_file = review_dir / f"rejects_{number:02d}.txt"
        if not reject_file.exists():
            missing.append(number)
            continue
        rejects: dict[str, str] = {}
        for line in reject_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            rejects[parts[0]] = parts[1] if len(parts) > 1 else ""
        for tid in batch_ids:
            if tid not in rows:
                continue
            reviewed_ids.add(tid)
            if tid in rejects:
                verdicts.append({"thread_id": tid, "verdict": "not_relevant", "note": rejects[tid]})
                rejected_total += 1
            else:
                verdicts.append({"thread_id": tid, "verdict": "relevant", "note": ""})

    out = ds_dir / "relevance_verdicts.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["thread_id", "verdict", "note"], quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(verdicts)

    summary = {
        "candidates": len(rows),
        "batches_reviewed": len(list(review_dir.glob("seen_*.txt"))) - len(missing),
        "batches_missing": missing,
        "verdicts_written": len(verdicts),
        "not_relevant": rejected_total,
        "relevant": len(verdicts) - rejected_total,
        "candidates_without_verdict": len(rows) - len(reviewed_ids),
    }
    (ds_dir / "review_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + NEWLINE, encoding="utf-8"
    )
    for key, value in summary.items():
        print(f"  {key}: {value}")
    if missing:
        print(f"CHƯA ĐỌC {len(missing)} mẻ — bài trong đó KHÔNG có phán quyết nên sẽ rớt ở bước lọc.")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Chia mẻ đọc + gom phán quyết liên quan.")
    ap.add_argument("command", choices=["batches", "apply"])
    ap.add_argument("--dataset-dir", required=True)
    ap.add_argument("--product")
    args = ap.parse_args(argv)
    ds_dir = resolve_dataset(args.dataset_dir, args.product)
    return cmd_batches(ds_dir) if args.command == "batches" else cmd_apply(ds_dir)


if __name__ == "__main__":
    raise SystemExit(main())
