#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): đọc LẠI siêu dữ liệu công khai của các reel Instagram bằng yt-dlp (không đăng nhập,
không cookie, --skip-download) — đường KHÁC với Graph business_discovery mà agent thu thập dùng cho ngày/like/bình luận/lượt xem.

Ghi: <ig>/verify/ytdlp_meta_<UTC>.json  (chỉ các trường cần: ngày đăng, chủ bài, like/bình luận/lượt xem, thời lượng, caption, nhạc).
Không lưu bình luận, không lưu username người dùng thường.

Dùng:  python -X utf8 -I v_ytdlp_meta.py <url> [<url> ...]
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
YTDLP = REPO / "tools" / "bin" / "yt-dlp.exe"
OUT = HERE.parent  # .../ig/verify
KEEP = ["id", "webpage_url", "timestamp", "upload_date", "uploader", "uploader_id", "channel", "channel_id", "like_count",
        "comment_count", "view_count", "play_count", "duration", "description", "title", "track", "artist", "artists",
        "album", "location", "ext", "width", "height", "fps", "was_live", "availability", "extractor"]


def one(url: str) -> dict:
    rec = {"url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    cmd = [str(YTDLP), "--skip-download", "--dump-single-json", "--no-warnings", "--no-playlist", "--no-write-comments", url]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:500]
        return rec
    rec["returncode"] = p.returncode
    if p.returncode != 0:
        rec["stderr_tail"] = (p.stderr or "")[-700:]
        return rec
    try:
        d = json.loads(p.stdout)
    except Exception as exc:  # noqa: BLE001
        rec["error"] = "json parse: " + repr(exc)[:300]
        return rec
    rec["meta"] = {k: d.get(k) for k in KEEP if k in d}
    ts = d.get("timestamp")
    if ts:
        rec["timestamp_utc"] = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rec["all_keys"] = sorted(d.keys())
    return rec


def main() -> None:
    urls = sys.argv[1:]
    if not urls:
        print(__doc__)
        return
    res = []
    for u in urls:
        r = one(u)
        res.append(r)
        m = r.get("meta", {})
        print(u, "| rc", r.get("returncode"), "| ts", r.get("timestamp_utc"), "| owner", m.get("uploader") or m.get("channel"),
              "| like", m.get("like_count"), "| cmt", m.get("comment_count"), "| view", m.get("view_count"), "| play", m.get("play_count"),
              "| dur", m.get("duration"), "| err", (r.get("stderr_tail") or r.get("error") or "")[:200].replace("\n", " "))
        time.sleep(3)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = OUT / f"ytdlp_meta_{stamp}.json"
    path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    main()
