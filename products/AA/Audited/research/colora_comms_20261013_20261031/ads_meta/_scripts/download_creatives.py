#!/usr/bin/env python3
"""Tải creative (mp4 HD + ảnh xem trước; ảnh thẻ cho DCO) của các quảng cáo đã rút từ bản thô Ad Library.

Link ký tên hết hạn sau vài giờ -> chạy ngay sau khi thu. Media nặng ghi vào
products/AA/scratchpad/colora-comms-20261103/media/ads_meta/ (ngoài git). Không ghi URL ký tên vào file theo dõi bằng git.

  python download_creatives.py <tag_nguồn> [--skip-existing]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import urllib.parse
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from adlib_parse import load_tag_ads  # noqa: E402


def find_root() -> Path:
    p = HERE
    for _ in range(12):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def get(url: str, dest: Path) -> int:
    with requests.get(url, headers={"User-Agent": UA, "Referer": "https://www.facebook.com/"}, stream=True, timeout=(20, 120)) as r:
        r.raise_for_status()
        want = int(r.headers.get("Content-Length") or 0)
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
        got = tmp.stat().st_size
        if want and got != want:
            tmp.unlink(missing_ok=True)
            raise IOError(f"tải thiếu: {got}/{want} byte")
        tmp.replace(dest)
    return dest.stat().st_size


def probe(path: Path):
    ff = ROOT / "tools" / "bin" / ("ffprobe.exe" if sys.platform == "win32" else "ffprobe")
    try:
        out = subprocess.run([str(ff), "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_name",
                              "-of", "json", str(path)], capture_output=True, text=True, timeout=60).stdout
        j = json.loads(out)
        dur = float(j["format"]["duration"])
        vs = [s for s in j.get("streams", []) if s.get("width")]
        wh = f"{vs[0]['width']}x{vs[0]['height']}" if vs else ""
        return round(dur, 2), wh
    except Exception:
        return None, ""


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def expiry(url: str):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    return (q.get("oe") or [""])[0]


def process_ad(ad: dict, skip_existing: bool) -> dict:
    aid = str(ad["ad_archive_id"])
    s = ad.get("snapshot") or {}
    row = {"ad_id": aid, "format": s.get("display_format"), "files": []}

    def fetch(url, dest, kind, extra=None):
        try:
            if not (skip_existing and dest.exists() and dest.stat().st_size > 1000):
                get(url, dest)
            info = {"kind": kind, "path": str(dest.relative_to(ROOT)).replace("\\", "/"), "bytes": dest.stat().st_size}
            if dest.suffix == ".mp4":
                dur, wh = probe(dest)
                info.update({"sha16": sha(dest), "duration_s": dur, "wh": wh})
            if extra:
                info.update(extra)
            row["files"].append(info)
        except Exception as e:
            row["files"].append({"kind": kind, "error": f"{type(e).__name__}: {e}"[:200]})

    for i, v in enumerate(s.get("videos") or []):
        url = v.get("video_hd_url") or v.get("video_sd_url")
        if url:
            fetch(url, MEDIA / "mp4" / (f"{aid}.mp4" if i == 0 else f"{aid}_{i}.mp4"), "video", {"url_oe": expiry(url)})
        prev = v.get("video_preview_image_url")
        if prev:
            fetch(prev, MEDIA / "img" / f"{aid}_preview{'' if i == 0 else '_' + str(i)}.jpg", "preview")
    for i, im in enumerate(s.get("images") or []):
        url = im.get("original_image_url") or im.get("resized_image_url")
        if url:
            fetch(url, MEDIA / "img" / f"{aid}_image{i}.jpg", "image")
    for i, c in enumerate(s.get("cards") or []):
        if c.get("video_hd_url"):
            fetch(c["video_hd_url"], MEDIA / "mp4" / f"{aid}_card{i}.mp4", "card_video", {"url_oe": expiry(c["video_hd_url"])})
        if c.get("original_image_url"):
            fetch(c["original_image_url"], MEDIA / "img" / f"{aid}_card{i}.jpg", "card_image")
    return row


def main():
    from concurrent.futures import ThreadPoolExecutor
    ap = argparse.ArgumentParser()
    ap.add_argument("tag")
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    ads = load_tag_ads(a.tag)
    (MEDIA / "mp4").mkdir(parents=True, exist_ok=True)
    (MEDIA / "img").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        rows = list(ex.map(lambda ad: process_ad(ad, a.skip_existing), ads))
    for row in rows:
        ok = [f for f in row["files"] if "error" not in f]
        bad = [f for f in row["files"] if "error" in f]
        print(row["ad_id"], row["format"], f"ok={len(ok)} err={len(bad)}", (bad[0]["error"] if bad else ""))
    (MEDIA / f"download_manifest_{a.tag}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
