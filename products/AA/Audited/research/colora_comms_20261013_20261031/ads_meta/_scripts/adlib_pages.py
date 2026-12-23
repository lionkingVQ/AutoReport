#!/usr/bin/env python3
"""Tóm tắt kết quả tìm theo từ khoá/tên trang: nhà quảng cáo (page_id, page_name) nào xuất hiện, bao nhiêu quảng cáo,
và ví dụ quảng cáo khớp mẫu liên quan Colora. Dùng: python adlib_pages.py <tag> [<tag> ...]"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import RAW, load_tag_ads  # noqa: E402

REL = re.compile(r"colora\b|getcolora|didi\s?plums|didiplums|ume\s?labs|af10|6755427681|app\.getcolora", re.I)


def summarize(tag: str):
    d = RAW / f"web_{tag}"
    sj = json.loads((d / "summary.json").read_text(encoding="utf-8")) if (d / "summary.json").exists() else {}
    ads = load_tag_ads(tag)
    pages = collections.Counter()
    rel = []
    for a in ads:
        s = a.get("snapshot") or {}
        key = (str(a.get("page_id")), a.get("page_name") or s.get("page_name"))
        pages[key] += 1
        blob = " ".join(str(x) for x in [s.get("title"), (s.get("body") or {}).get("text"), s.get("link_url"), s.get("caption"),
                                         a.get("page_name"), s.get("byline"), s.get("disclaimer_label")] if x)
        if REL.search(blob) or REL.search(key[1] or ""):
            rel.append((str(a["ad_archive_id"]), key[1], a.get("is_active"), (s.get("link_url") or "")[:60], ((s.get("body") or {}).get("text") or "")[:80]))
    return sj, ads, pages, rel


if __name__ == "__main__":
    for tag in sys.argv[1:]:
        sj, ads, pages, rel = summarize(tag)
        print(f"== {tag}: header={sj.get('results_header')} cards={sj.get('library_id_text_count')} parsed_ads={len(ads)} flags={sj.get('flags')} err={sj.get('error')}")
        print("  pages:", [(k[1], k[0], n) for k, n in pages.most_common(12)], "..." if len(pages) > 12 else "", f"({len(pages)} pages)")
        print("  related:", len(rel))
        for r in rel[:12]:
            print("   ", r)
