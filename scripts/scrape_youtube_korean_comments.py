"""Kéo comment YouTube của tệp Việt học tiếng Hàn (nguồn cộng đồng + tệp chưa-convert).

Dùng yt-dlp (tools/bin) — search theo nhóm động cơ, lấy video gần đây nhiều view,
trích comment (top-sorted, có cap) → CSV corpus. KHÔNG tải video.

Chạy: python scripts/scrape_youtube_korean_comments.py --help
"""
from __future__ import annotations
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
YTDLP = ROOT / "tools/bin/yt-dlp.exe"
if not YTDLP.exists():
    YTDLP = Path("yt-dlp")  # fallback PATH
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
OUT = product.raw_dir("Social Data", "research_comments") / "youtube_korean_comments_raw.csv"

# Nhóm động cơ — cố ý phủ cả tệp lý trí (XKLĐ/EPS, du học) mà review app bỏ sót
QUERIES = {
    "beginner": "học tiếng hàn cho người mới bắt đầu",
    "matgoc": "tự học tiếng hàn mất gốc tại nhà",
    "xkld_eps": "học tiếng hàn EPS TOPIK xuất khẩu lao động hàn quốc",
    "duhoc": "học tiếng hàn đi du học hàn quốc",
    "topik": "luyện thi TOPIK tiếng hàn",
}


def run_json(args: list[str]) -> list[dict]:
    """Chạy yt-dlp -J, trả list dict (mỗi dòng 1 json)."""
    proc = subprocess.run([str(YTDLP), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=600)
    out = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    if not out and proc.stderr:
        print(f"  [yt-dlp stderr] {proc.stderr.strip()[:300]}", flush=True)
    return out


def search_videos(query: str, n: int) -> list[dict]:
    # flat search: lấy id/title/view/upload_date không tải comment
    data = run_json(["--flat-playlist", "-J", f"ytsearch{n}:{query}"])
    if not data:
        return []
    entries = data[0].get("entries", []) or []
    vids = []
    for e in entries:
        vids.append({
            "id": e.get("id", ""),
            "title": e.get("title", ""),
            "view_count": e.get("view_count") or 0,
        })
    return vids


def get_comments(video_id: str, max_comments: int) -> tuple[dict, list[dict]]:
    ea = f"youtube:comment_sort=top;max_comments={max_comments},all,0,0"
    data = run_json([
        "--skip-download", "--write-comments", "-J", "--no-warnings",
        "--extractor-args", ea,
        f"https://www.youtube.com/watch?v={video_id}",
    ])
    if not data:
        return {}, []
    info = data[0]
    meta = {
        "title": info.get("title", ""),
        "upload_date": info.get("upload_date", ""),
        "view_count": info.get("view_count") or 0,
        "channel": info.get("channel", ""),
    }
    comments = info.get("comments") or []
    return meta, comments


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=OUT)
    p.add_argument("--videos-per-query", type=int, default=2)
    p.add_argument("--max-comments", type=int, default=80)
    args = p.parse_args()

    rows = []
    seen_vid = set()
    for seg, query in QUERIES.items():
        print(f"[search] {seg}: {query}", flush=True)
        vids = search_videos(query, args.videos_per_query + 2)
        vids = sorted(vids, key=lambda v: v["view_count"], reverse=True)
        picked = 0
        for v in vids:
            if not v["id"] or v["id"] in seen_vid:
                continue
            if picked >= args.videos_per_query:
                break
            seen_vid.add(v["id"])
            meta, comments = get_comments(v["id"], args.max_comments)
            picked += 1
            print(f"  [{seg}] {meta.get('title','?')[:60]} — {len(comments)} comment "
                  f"(upload {meta.get('upload_date','?')})", flush=True)
            for c in comments:
                rows.append({
                    "source": "youtube",
                    "segment": seg,
                    "video_id": v["id"],
                    "video_title": meta.get("title", ""),
                    "channel": meta.get("channel", ""),
                    "upload_date": meta.get("upload_date", ""),
                    "author": (c.get("author") or "").lstrip("@"),
                    "text": (c.get("text") or "").replace("\n", " ").strip(),
                    "likes": c.get("like_count") or 0,
                    "comment_time": c.get("_time_text", ""),
                })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["source", "segment", "video_id", "video_title", "channel", "upload_date",
              "author", "text", "likes", "comment_time"]
    with args.out.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"\nTong comment: {len(rows)} | video: {len(seen_vid)}")
    print(f"CSV: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
