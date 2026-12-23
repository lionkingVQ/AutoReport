#!/usr/bin/env python3
"""Chạy scripts/meta_ads_creative_extract.py (khung hình + OCR + lời thoại) cho từng VIDEO DUY NHẤT.

Gộp các Library ID dùng cùng một file video (cùng sha) -> chỉ trích một lần.
  video tiếng Anh: --market US, 1 khung/giây
  video bản địa hoá (DE/FR/ES/NL/FI/SV): --market AUTO (tự nhận diện giọng nói), 0,5 khung/giây (đủ để xem + OCR nhẹ)
Chạy song song theo mảnh: python run_extract.py --shard 0/3 (mỗi mảnh một tiến trình).
Kết quả: products/AA/scratchpad/colora-comms-20261103/media/ads_meta/extract/<sha16>/manifest.json + frames/
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adlib_parse  # noqa: E402


def find_root() -> Path:
    p = HERE
    for _ in range(12):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta"
LOCAL_TITLES = {"Die ruhige Art, kreativ zu sein", "La créativité, tout en douceur", "Creatividad sin prisas",
                "Creatief, maar dan in alle rust", "Luovuutta, joka rauhoittaa", "Skapa i lugn och ro"}
PRIORITY = {  # càng nhỏ càng làm trước
    "0dadff7e7c943a67": 0, "749866dd1440e99f": 1, "5d471de60a97cf2f": 2,
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("shas", nargs="*")
    a = ap.parse_args()
    k, n = (int(x) for x in a.shard.split("/"))
    manifest = json.loads((MEDIA / "download_manifest_all_page.json").read_text(encoding="utf-8"))
    ads = {str(x["ad_archive_id"]): x for x in adlib_parse.load_tag_ads("all_page")}
    uniq: dict[str, dict] = {}
    for row in manifest:
        for f in row["files"]:
            if f.get("kind") in ("video", "card_video") and "sha16" in f:
                u = uniq.setdefault(f["sha16"], {"path": f["path"], "ads": [], "dur": f.get("duration_s") or 0})
                u["ads"].append(row["ad_id"])
    items = []
    for sha, u in uniq.items():
        rep = u["ads"][0]
        s = (ads.get(rep) or {}).get("snapshot") or {}
        title = s.get("title")
        local = title in LOCAL_TITLES
        start = min((ads[x].get("start_date") or 0) for x in u["ads"] if x in ads)
        in_sept = start and start < 1790000000  # trước ~ 22/09 -> chỉ tham chiếu (d)
        rank = PRIORITY.get(sha, 50 + (200 if local else 0) + (500 if in_sept else 0) + (u["dur"] or 0))
        items.append((rank, sha, u, rep, local))
    items.sort()
    mine = [it for i, it in enumerate(items) if i % n == k and (not a.shas or it[1] in a.shas)]
    env = dict(os.environ, PROJECT_CODE="AA", PYTHONIOENCODING="utf-8", OMP_THREAD_LIMIT="1", OMP_NUM_THREADS="2")
    for rank, sha, u, rep, local in mine:
        out = MEDIA / "extract" / sha
        if (out / "manifest.json").exists():
            print("bỏ qua (đã có):", sha, flush=True)
            continue
        t0 = time.time()
        market = "AUTO" if local else "US"
        fps = "0.5" if local else "1"
        cmd = [sys.executable, str(ROOT / "scripts" / "meta_ads_creative_extract.py"), "--video", str(ROOT / u["path"]),
               "--ad-id", rep, "--market", market, "--fps", fps, "--out", str(out)]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT), env=env)
        print(f"{sha} rep={rep} market={market} fps={fps} rc={r.returncode} {time.time() - t0:.0f}s",
              (r.stderr or "")[-300:].replace("\n", " ") if r.returncode else "", flush=True)


if __name__ == "__main__":
    main()
