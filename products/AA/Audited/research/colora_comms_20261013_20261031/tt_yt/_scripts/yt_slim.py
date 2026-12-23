#!/usr/bin/env python3
"""Rút gọn JSONL đầy đủ của yt-dlp (rất nặng: có cả danh sách định dạng) thành bản gọn các trường cần cho kiểm chứng.

Dùng: python -I -X utf8 yt_slim.py <file.jsonl> [<file2.jsonl> ...] --out <slim.json>
Giữ: id, url, tiêu đề, kênh (tên + id + handle), ngày tải lên (UTC), chỉ số tại ngày đọc, thời lượng, mô tả, thẻ.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

KEEP = (
    "id", "webpage_url", "title", "channel", "channel_id", "uploader", "uploader_id", "channel_url",
    "upload_date", "timestamp", "release_timestamp", "duration", "view_count", "like_count",
    "comment_count", "channel_follower_count", "description", "tags", "categories", "live_status",
    "availability", "age_limit",
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    out = []
    for f in a.files:
        n_lines = 0
        with f.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                n_lines += 1
                try:
                    r = json.loads(line)
                except Exception:  # noqa: BLE001
                    continue
                d = {k: r.get(k) for k in KEEP}
                ts = r.get("timestamp") or r.get("release_timestamp")
                d["date_utc"] = (
                    dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else None
                )
                d["source_file"] = f.name
                out.append(d)
        print(f.name, n_lines, file=sys.stderr)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", a.out, len(out), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
