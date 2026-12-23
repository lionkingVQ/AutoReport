#!/usr/bin/env python3
"""Làm sạch dữ liệu cá nhân trong file của agent verify (luật 10: không lưu tên/username người dùng thường).
  1) _graph/competitor_media_20261103.csv (bài @ohuhuart, @the_bright_agency): caption nêu username nghệ sĩ/người thắng giải -> bỏ cột caption,
     chỉ giữ cờ 'nhắc Colora/Didi/Palette Generator' tính bằng code trên caption gốc + chỉ số công khai. Ghi ra competitor_media_scrubbed_20261103.csv rồi xoá bản gốc.
  2) handle_probe_*.json: bỏ visible_head của các tài khoản không liên quan (giữ tên hiển thị + số đếm + kết luận).
Dùng:  python -X utf8 -I v_scrub_verify.py
"""
from __future__ import annotations

import csv
import glob
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent
PAT = re.compile(r"colora\b|didi\s*plums|didiplums|palette\s*generator|getcolora", re.I)


def scrub_media() -> None:
    src = V / "_graph" / "competitor_media_20261103.csv"
    if not src.exists():
        print("không có file gốc (đã làm sạch trước đó)")
        return
    rows = list(csv.DictReader(src.open(encoding="utf-8-sig")))
    out = V / "_graph" / "competitor_media_scrubbed_20261103.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["competitor", "created_time_utc", "media_type", "media_product_type", "permalink", "like_count", "comments_count", "caption_mentions_colora_or_didi_or_palette_generator"])
        for r in rows:
            cap = r.get("caption") or ""
            w.writerow([r["competitor"], r["created_time"], r["media_type"], r["media_product_type"], r["permalink"], r["like_count"], r["comments_count"], "yes" if PAT.search(cap) else "no"])
    src.unlink()
    print("đã ghi", out.name, len(rows), "dòng; đã xoá bản gốc có caption")


def scrub_handles() -> None:
    for f in glob.glob(str(V / "handle_probe_*.json")):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        for r in d.get("runs", []):
            if r.get("handle") != "colora_app" and r.get("exists"):
                r["visible_head"] = "(đã bỏ — tài khoản không phải của Colora)"
        Path(f).write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print("đã làm sạch", Path(f).name)


if __name__ == "__main__":
    scrub_media()
    scrub_handles()
