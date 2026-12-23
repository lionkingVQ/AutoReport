#!/usr/bin/env python3
"""Tải reel/bài IG đã chọn (trong cửa sổ + 3 bài neo mỗi tài khoản) bằng yt-dlp công khai.

* Đọc danh sách bài từ JSON Graph đã lưu ở scratchpad (ig_graph_pull.py) — không gọi Graph.
* Lưu metadata đã LÀM SẠCH: bỏ username/ID người bình luận, thay @handle trong nội dung bình luận bằng "@user".
* Video về <scratchpad>/media/ig/<tài khoản>/<ngày>_<mã>/<ngày>_<mã>.mp4 (ngoài git).

Chạy:  python ig_fetch_posts.py [--only CODE,CODE]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
MEDIA_DIR = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig"
RAW_DIR = MEDIA_DIR / "_raw"
YTDLP = REPO / "tools/bin/yt-dlp.exe"
FFDIR = REPO / "tools/bin"
WIN_START = datetime(2026, 10, 13, tzinfo=timezone.utc)
WIN_END = datetime(2026, 11, 1, tzinfo=timezone.utc)   # loại trừ

HANDLE = re.compile(r"@[A-Za-z0-9_.]+")


def parse_ts(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")


def load_listing() -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for f in sorted(RAW_DIR.glob("bd_*.json")):
        d = json.loads(f.read_text(encoding="utf-8")).get("business_discovery") or {}
        u = d.get("username")
        for m in (d.get("media") or {}).get("data", []):
            out.setdefault(u, {})[m["id"]] = m
    return {u: sorted(v.values(), key=lambda m: m["timestamp"], reverse=True) for u, v in out.items()}


def select_targets(listing: dict[str, list[dict]]) -> list[tuple[str, dict, str]]:
    """(tài khoản, bài, vai trò) — in_window hoặc anchor (3 bài ngay trước cửa sổ)."""
    sel = []
    for u, posts in listing.items():
        inw = [m for m in posts if WIN_START <= parse_ts(m["timestamp"]) < WIN_END]
        before = [m for m in posts if parse_ts(m["timestamp"]) < WIN_START][:3]
        sel += [(u, m, "in_window") for m in inw] + [(u, m, "anchor") for m in before]
    return sel


def code_of(permalink: str) -> str:
    return permalink.rstrip("/").split("/")[-1]


def scrub_comment(c: dict) -> dict:
    return {
        "text": HANDLE.sub("@user", c.get("text") or ""),
        "timestamp_utc": datetime.fromtimestamp(c["timestamp"], tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if c.get("timestamp") else "",
        "like_count": c.get("like_count"),
    }


def run(cmd: list[str], timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def fetch_info(permalink: str) -> tuple[dict | None, str]:
    r = run([str(YTDLP), "--no-warnings", "--skip-download", "--dump-single-json", permalink])
    if r.returncode != 0 or not r.stdout.strip():
        return None, (r.stderr or r.stdout)[-600:]
    try:
        return json.loads(r.stdout), ""
    except Exception as exc:
        return None, f"parse: {exc}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    listing = load_listing()
    results = []
    for user, m, role in select_targets(listing):
        code = code_of(m["permalink"])
        if only and code not in only:
            continue
        date = parse_ts(m["timestamp"]).strftime("%Y%m%d")
        pdir = MEDIA_DIR / user / f"{date}_{code}"
        pdir.mkdir(parents=True, exist_ok=True)
        rec = {"user": user, "code": code, "role": role, "date": date, "media_type": m["media_type"], "permalink": m["permalink"], "dir": str(pdir.relative_to(REPO)).replace("\\", "/")}
        info, err = fetch_info(m["permalink"])
        if info is None:
            rec["info_error"] = err
        else:
            comments = [scrub_comment(c) for c in (info.get("comments") or [])]
            keep = {k: info.get(k) for k in ("id", "title", "description", "channel", "uploader", "timestamp", "upload_date", "like_count", "comment_count", "view_count", "duration", "width", "height", "track", "artist", "album", "_type")}
            if info.get("_type") == "playlist":
                keep["n_entries"] = len(info.get("entries") or [])
            keep["comments_scrubbed"] = comments
            keep["fetched_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            (pdir / "info_scrubbed.json").write_text(json.dumps(keep, ensure_ascii=False, indent=2), encoding="utf-8")
            rec["info_ok"] = True
            rec["like_count_ytdlp"] = info.get("like_count")
            rec["comment_count_ytdlp"] = info.get("comment_count")
        if m["media_type"] == "VIDEO":
            outtmpl = str(pdir / f"{date}_{code}.%(ext)s")
            r = run([str(YTDLP), "--no-warnings", "--ffmpeg-location", str(FFDIR), "-f", "bv*[height<=1280]+ba/b",
                     "--merge-output-format", "mp4", "-o", outtmpl, m["permalink"]], timeout=600)
            mp4 = pdir / f"{date}_{code}.mp4"
            rec["video_ok"] = mp4.exists()
            if not mp4.exists():
                rec["video_error"] = (r.stderr or r.stdout)[-600:]
            else:
                rec["video_bytes"] = mp4.stat().st_size
        results.append(rec)
        print(json.dumps({k: v for k, v in rec.items() if k not in ("info_error", "video_error")}, ensure_ascii=False))
        if rec.get("info_error") or rec.get("video_error"):
            print("   LỖI:", (rec.get("info_error") or "")[:300], (rec.get("video_error") or "")[:300])
    (MEDIA_DIR / "_raw" / "fetch_results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
