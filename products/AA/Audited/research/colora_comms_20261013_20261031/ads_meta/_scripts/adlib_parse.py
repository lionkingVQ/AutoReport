#!/usr/bin/env python3
"""Phân tích các bản thô Ad Library đã lưu (không mở lại trang): rút bản ghi quảng cáo có `ad_archive_id`.

Nguồn: JSON nhúng trong DOM (<script type="application/json">) và phản hồi GraphQL đã lưu.
Dùng như thư viện: from adlib_parse import load_tag_ads ; hoặc chạy trực tiếp để in khung dữ liệu.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path



def _find_root() -> Path:
    p = Path(__file__).resolve().parent
    for _ in range(12):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


RAW = _find_root() / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "raw"
SCRIPT_RE = re.compile(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', re.S)


def walk(o, found):
    if isinstance(o, dict):
        if "ad_archive_id" in o and isinstance(o.get("ad_archive_id"), (str, int)):
            found.append(o)
        for v in o.values():
            walk(v, found)
    elif isinstance(o, list):
        for v in o:
            walk(v, found)


def load_tag_ads(tag: str) -> list[dict]:
    d = RAW / f"web_{tag}"
    found: list[dict] = []
    dom = next(iter(sorted(d.glob("dom.*"))), None)
    if dom:
        text = dom.read_text(encoding="utf-8")
        for blob in SCRIPT_RE.findall(text):
            if "ad_archive_id" not in blob:
                continue
            try:
                walk(json.loads(blob), found)
            except Exception:
                pass
    for g in sorted(d.glob("graphql_*.json")):
        try:
            j = json.loads(g.read_text(encoding="utf-8"))
            if "ad_archive_id" in j.get("text", ""):
                walk(json.loads(j["text"]), found)
        except Exception:
            pass
    # gộp trùng theo ad_archive_id (giữ bản đầy đủ nhất)
    by_id: dict[str, dict] = {}
    for rec in found:
        k = str(rec["ad_archive_id"])
        if k not in by_id or len(json.dumps(rec)) > len(json.dumps(by_id[k])):
            by_id[k] = rec
    return list(by_id.values())


def shape(o, depth=0, maxd=3):
    if isinstance(o, dict):
        return {k: (shape(v, depth + 1, maxd) if depth < maxd else "...") for k, v in o.items()}
    if isinstance(o, list):
        return [shape(o[0], depth + 1, maxd), f"...x{len(o)}"] if o else []
    if isinstance(o, str):
        return o[:60]
    return o


if __name__ == "__main__":
    tag = sys.argv[1]
    ads = load_tag_ads(tag)
    print(len(ads), "ads")
    if ads:
        print(json.dumps(shape(ads[0]), ensure_ascii=False, indent=1)[:6000])
