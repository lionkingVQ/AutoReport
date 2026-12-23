#!/usr/bin/env python3
"""Đọc HTML trang bài IG đã lưu (ig_post_html.py) và rút các trường dữ kiện của CHÍNH bài đó từ JSON nhúng:
ngày đăng, đồng tác giả (cộng tác), thẻ vị trí, nhạc/âm thanh gốc, người được tag, số like/comment/play nếu có,
cờ đối tác trả phí nếu có. KHÔNG rút bình luận / username người dùng thường.

Ghi: ig/post_facts_20261103.json (gọn, không URL ký) + in bảng tóm tắt.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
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
OUT = HERE.parent / "post_facts_20261103.json"

SCRIPT_RE = re.compile(r'<script type="application/json"[^>]*>(.*?)</script>', re.S)


def iter_nodes(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from iter_nodes(v)
    elif isinstance(o, list):
        for v in o:
            yield from iter_nodes(v)


def usernames(lst):
    out = []
    for u in lst or []:
        if isinstance(u, dict):
            out.append(u.get("username") or (u.get("user") or {}).get("username") or u.get("id"))
    return out


def facts_for(code: str) -> dict:
    html = (WEB / f"post_{code}.html").read_text(encoding="utf-8")
    best = None
    for m in SCRIPT_RE.finditer(html):
        blob = m.group(1)
        if code not in blob:
            continue
        try:
            data = json.loads(blob)
        except Exception:
            continue
        for node in iter_nodes(data):
            if node.get("code") == code and "taken_at" in node:
                # chọn node nhiều khoá nhất
                if best is None or len(node) > len(best):
                    best = node
    if best is None:
        return {"code": code, "error": "không tìm thấy node bài trong JSON nhúng"}
    ts = best.get("taken_at")
    clips = best.get("clips_metadata") or {}
    music = (clips.get("music_info") or {}).get("music_asset_info") or {}
    osound = clips.get("original_sound_info") or {}
    loc = best.get("location") or {}
    f = {
        "code": code,
        "taken_at_utc": datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else None,
        "product_type": best.get("product_type"),
        "owner": (best.get("user") or best.get("owner") or {}).get("username"),
        "coauthor_producers": usernames(best.get("coauthor_producers")),
        "invited_coauthor_producers": usernames(best.get("invited_coauthor_producers")),
        "location_name": loc.get("name"),
        "music_title": music.get("title"),
        "music_artist": music.get("display_artist"),
        "original_audio_title": osound.get("original_audio_title"),
        "original_audio_artist": (osound.get("ig_artist") or {}).get("username"),
        "has_audio": best.get("has_audio"),
        "like_count": best.get("like_count"),
        "comment_count": best.get("comment_count"),
        "play_count": best.get("play_count"),
        "view_count": best.get("view_count"),
        "ig_play_count": best.get("ig_play_count"),
        "fb_play_count": best.get("fb_play_count"),
        "like_and_view_counts_disabled": best.get("like_and_view_counts_disabled"),
        "usertags": usernames(((best.get("usertags") or {}).get("in")) if isinstance(best.get("usertags"), dict) else best.get("usertags")),
        "is_paid_partnership": best.get("is_paid_partnership"),
        "sponsor_tags": usernames(best.get("sponsor_tags")),
        "has_branded_content_keys": [k for k in best.keys() if "brand" in k.lower() or "sponsor" in k.lower() or "partnership" in k.lower()],
        "n_node_keys": len(best),
    }
    return f


def main() -> None:
    codes = sorted({p.stem.replace("post_", "") for p in WEB.glob("post_*.html")})
    res = [facts_for(c) for c in codes]
    OUT.write_text(json.dumps({"read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "posts": res}, ensure_ascii=False, indent=2), encoding="utf-8")
    for f in sorted(res, key=lambda x: x.get("taken_at_utc") or ""):
        print(json.dumps({k: v for k, v in f.items() if v not in (None, [], "")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
