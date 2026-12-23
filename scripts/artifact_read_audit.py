#!/usr/bin/env python3
"""Stop hook — chặn kết thúc lượt khi còn HIỆN VẬT ĐÃ TẢI VỀ MÀ CHƯA ĐỌC.

Lớp lỗi cần chặn: agent tải một bộ ảnh/file về (carousel social, screenshot dashboard,
export), đọc một phần rồi kết luận và đi tiếp. Không cổng nào thấy, vì mỗi tool-call
riêng lẻ đều hợp lệ — cái sai nằm ở CHỖ THIẾU: số file đã đọc < số file đã tải.

Cách làm: đọc transcript phiên (JSONL) → thu thập
  (a) mọi đường dẫn file mà phiên này TẢI/SINH ra (kết quả tool-call: downloaded_images,
      "screenshot:", "Created PNG:", thư mục --download-dir / --shots / --out-dir),
  (b) mọi đường dẫn đã được đưa vào tool Read.
Chênh lệch (a) − (b) = hiện vật chưa đọc → chặn MỘT LẦN kèm danh sách.

Chỉ chặn một lần mỗi phiên (sentinel theo session id) để không tạo vòng lặp: sau khi
đã cảnh báo, agent tự quyết đọc tiếp hay nói rõ vì sao bỏ.

Fail-open triệt để: thiếu transcript / lỗi parse / không xác định được gì → exit 0.

Dùng tay:
    python scripts/artifact_read_audit.py --transcript <path.jsonl> [--json]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".pdf"}

# Cờ CLI khai một thư mục đích — mọi file ảnh nằm trong đó tính là hiện vật của phiên.
DIR_FLAGS = ("--download-dir", "--shots", "--out-dir", "--outdir", "--dest")

# Dấu hiệu file đã được sinh ra, đọc từ output của tool.
FILE_MARKERS = (
    re.compile(r'"downloaded_images"\s*:\s*\[(.*?)\]', re.S),
    re.compile(r"^\s*screenshot:\s*(.+)$", re.M),
    re.compile(r"^\s*Created PNG:\s*(\S+)", re.M),
)

MAX_LIST = 40


def _norm(p: str) -> str:
    p = (p or "").strip().strip('"').strip("'").rstrip(",")
    if not p:
        return ""
    try:
        return str(Path(p).resolve(strict=False)).replace("\\", "/").lower()
    except Exception:
        return p.replace("\\", "/").lower()


def _iter_events(transcript: Path):
    with transcript.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except Exception:
                continue


def _walk(node):
    """Duyệt mọi dict/list lồng nhau."""
    if isinstance(node, dict):
        yield node
        for v in node.values():
            yield from _walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from _walk(v)


def collect(transcript: Path) -> tuple[set[str], set[str], list[str]]:
    produced: set[str] = set()
    read: set[str] = set()
    dirs: list[str] = []

    for event in _iter_events(transcript):
        for node in _walk(event):
            name = node.get("name") or node.get("tool_name")
            tin = node.get("input") or node.get("tool_input")

            if isinstance(tin, dict):
                if name == "Read":
                    fp = tin.get("file_path")
                    if isinstance(fp, str):
                        read.add(_norm(fp))
                cmd = tin.get("command")
                if isinstance(cmd, str):
                    for flag in DIR_FLAGS:
                        for m in re.finditer(
                            re.escape(flag) + r"[= ]+\"?([^\"'\s]+)\"?", cmd
                        ):
                            dirs.append(m.group(1))

            # Output của tool: text hoặc content blocks
            for key in ("content", "text", "output", "stdout"):
                val = node.get(key)
                if not isinstance(val, str) or len(val) > 400_000:
                    continue
                for rx in FILE_MARKERS:
                    for m in rx.finditer(val):
                        chunk = m.group(1)
                        for cand in re.findall(r"[A-Za-z]:[^\"',\]\s]+|/[^\"',\]\s]+", chunk):
                            if Path(cand).suffix.lower() in IMAGE_EXT:
                                produced.add(_norm(cand))

    # Mở rộng: mọi ảnh đang nằm trong các thư mục đích đã khai
    for d in dirs:
        try:
            base = Path(d)
            if not base.is_absolute():
                base = Path.cwd() / base
            if base.is_dir():
                for f in base.rglob("*"):
                    if f.is_file() and f.suffix.lower() in IMAGE_EXT:
                        produced.add(_norm(str(f)))
        except Exception:
            continue

    return produced, read, dirs


def sentinel_path(session_id: str) -> Path:
    slug = re.sub(r"[^A-Za-z0-9_-]", "", session_id or "nosession")[:64]
    return Path(tempfile.gettempdir()) / f"claude_artifact_audit_{slug}.flag"


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--transcript", type=Path)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    event: dict = {}
    if not args.transcript and not sys.stdin.isatty():
        try:
            event = json.loads(sys.stdin.read() or "{}")
        except Exception:
            event = {}

    tpath = args.transcript or Path(str(event.get("transcript_path") or ""))
    if not tpath or not tpath.is_file():
        return 0

    try:
        produced, read, dirs = collect(tpath)
    except Exception:
        return 0

    # Đọc bản đã convert (png) thì tính là đã đọc bản gốc (webp) cùng tên cùng thư mục —
    # convert-rồi-đọc là luồng bình thường, không phải bỏ sót.
    read_stems = {(str(Path(r).parent), Path(r).stem) for r in read if r}
    unread = sorted(
        p for p in produced
        if p and p not in read and (str(Path(p).parent), Path(p).stem) not in read_stems
    )

    if args.json:
        print(json.dumps(
            {"produced": len(produced), "read_of_produced": len(produced) - len(unread),
             "unread": unread, "dirs": dirs}, ensure_ascii=False, indent=2))
        return 1 if unread else 0

    if not unread:
        return 0

    flag = sentinel_path(str(event.get("session_id") or ""))
    if flag.exists():
        return 0
    try:
        flag.write_text("1", encoding="utf-8")
    except Exception:
        pass

    shown = unread[:MAX_LIST]
    more = len(unread) - len(shown)
    lines = [
        f"[hiện-vật-chưa-đọc] Phiên này tải/sinh {len(produced)} file, "
        f"đã đưa vào Read {len(produced) - len(unread)}, còn {len(unread)} chưa đọc.",
        "",
        "Tải về mà không đọc = kết luận dựa trên phần mẫu tự chọn, không phải trên bộ đã có.",
        "Đọc hết, HOẶC nói rõ trong câu trả lời là đã bỏ những file nào và vì sao.",
        "",
    ] + [f"  - {p}" for p in shown]
    if more:
        lines.append(f"  … và {more} file nữa")

    print(json.dumps({"decision": "block", "reason": "\n".join(lines)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
