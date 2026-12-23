#!/usr/bin/env python3
"""Làm sạch bằng chứng web đã lưu để KHÔNG giữ tên/ảnh/username của người dùng thường (luật 10 của đợt kiểm tra).

* Trang bài IG: cắt chữ trước bình luận đầu tiên (bỏ username người bình luận), bỏ danh sách link, thay @handle lạ bằng @user.
* Linktree: bỏ khối "Explore other Linktrees" / "Discover more" (username của người lạ).
* Xoá HTML trang bài + next_data Linktree (chứa bình luận/ID người dùng) và ảnh chụp trang bài / tài khoản không phải Colora.
* Ghi lại ig/web_snapshots_20261103.json từ các bản đã làm sạch (bỏ og:image, bỏ link của tài khoản lạ).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
WEB = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/_web"
SUMMARY = HERE.parent / "web_snapshots_20261103.json"
ALLOW = {"colora_app", "didiplums", "ohuhuart", "the_bright_agency"}
HANDLE = re.compile(r"@([A-Za-z0-9_.]+)")
TIME_LINE = re.compile(r"^\d+[smhdw]$")


def scrub_handles(s: str) -> str:
    return HANDLE.sub(lambda m: m.group(0) if m.group(1) in ALLOW else "@user", s or "")


def cut_before_first_comment(text: str) -> str:
    lines = [l.strip() for l in (text or "").split("\n") if l.strip()]
    idx = [i for i, l in enumerate(lines) if TIME_LINE.match(l)]
    # dòng thời gian đầu = tuổi bài; dòng thời gian thứ 2 = bình luận đầu (dòng ngay trước là username)
    cut = (idx[1] - 1) if len(idx) >= 2 else min(len(lines), 14)
    return "\n".join(lines[:cut])


def clean_meta(meta: dict) -> dict:
    out = {}
    for k, v in (meta or {}).items():
        if k in ("og:image", "og:image:secure_url", "og:image:height", "og:image:width", "og:image:type"):
            continue
        out[k] = scrub_handles(v) if isinstance(v, str) else v
    return out


def main() -> None:
    removed = []
    # 1) trang bài IG
    for p in sorted(WEB.glob("web_ig_post_*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        if "ohuhuart" in p.name:
            r["text"] = ""
            od = (r.get("meta") or {}).get("og:description", "")
            r["meta"] = {"og:description": scrub_handles(od)[:200]}
        else:
            r["text"] = scrub_handles(cut_before_first_comment(r.get("text", "")))
            r["meta"] = clean_meta(r.get("meta"))
        r["links"] = []
        r["screenshot"] = None
        p.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    # 2) Linktree
    p = WEB / "linktree_didiplums.json"
    if p.exists():
        r = json.loads(p.read_text(encoding="utf-8"))
        t = r.get("text", "")
        t = t.split("Get your own Linktree")[0] + "Get your own Linktree"
        r["text"] = t
        links = r.get("links", [])
        keep = []
        for l in links:
            keep.append(l)
            if l.get("text") == "Get your own Linktree":
                break
        r["links"] = keep
        r["meta"] = clean_meta(r.get("meta"))
        p.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    # 3) tài khoản/thực thể khác: bỏ link lưới bài của người lạ, bỏ og:image
    for name in ("web_ig_colora_community", "web_ig_colora.art", "web_ig_colora.official", "web_ig_colora.app", "web_ig_umelabs",
                 "web_ig_colora.coloring", "web_ig_getcolora", "web_ig_coloraapp", "web_ig_getcolora.app", "web_ig_fake_zq_colora_x7k4w9",
                 "web_ig_colora_app", "web_ig_didiplums", "web_ig_stories_colora_app", "web_ig_stories_didiplums", "web_umelabs_site"):
        p = WEB / f"{name}.json"
        if not p.exists():
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        r["text"] = (r.get("text") or "").split("Meta | About")[0].strip()
        r["meta"] = clean_meta(r.get("meta"))
        # giữ link ngoài (l.instagram.com) + link tới bài của chính tài khoản brand; bỏ phần còn lại
        if name in ("web_ig_colora_app", "web_ig_didiplums"):
            r["links"] = [l for l in r.get("links", []) if "/reel/" in l["href"] or "/p/" in l["href"] or "l.instagram.com" in l["href"]]
        else:
            r["links"] = [l for l in r.get("links", []) if "l.instagram.com" in l["href"]]
        p.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    # 4) xoá file chứa dữ liệu người dùng thường
    patterns = ["post_*.html", "linktree_didiplums.html", "linktree_didiplums_next_data.json", "web_ig_post_*.png",
                "web_ig_colora_community.png", "web_ig_colora.art.png", "web_ig_colora.official.png", "web_ig_colora.app.png",
                "linktree_didiplums_full.png"]
    for pat in patterns:
        for f in WEB.glob(pat):
            f.unlink()
            removed.append(f.name)
    # 5) ghi lại tổng hợp
    allj = []
    for p in sorted(WEB.glob("*.json")):
        if p.name.startswith("post_flags_"):
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        if r.get("screenshot") and not (REPO / r["screenshot"]).exists():
            r["screenshot"] = None
        allj.append(r)
    SUMMARY.write_text(json.dumps(allj, ensure_ascii=False, indent=2), encoding="utf-8")
    print("đã xoá:", len(removed), "file;", "tổng hợp:", len(allj), "bản chụp web ->", SUMMARY.name)


if __name__ == "__main__":
    main()
