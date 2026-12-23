#!/usr/bin/env python3
"""Tóm tắt các lần mở Ad Library của agent kiểm chứng: số bản ghi, Page, link đích; đánh dấu bản ghi liên quan Colora
(link chứa id6755427681/getcolora/app.getcolora hoặc chữ chứa colora) và bản ghi KHÔNG thuộc Page Colora 1292076903990306."""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
def find_root():
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")
ROOT = find_root()
LIVE = ROOT / "products/AA/scratchpad/colora-comms-20261103/media/ads_meta/verify/live"
COLORA_PAGE = "1292076903990306"
LINK_RE = re.compile(r"id6755427681|getcolora|app\.getcolora", re.I)
TXT_RE = re.compile(r"colora\b", re.I)

def main(tags):
    sys.stdout.reconfigure(encoding="utf-8")
    for tag in tags:
        p = LIVE / tag / "ads.json"
        s = LIVE / tag / "summary.json"
        if not p.exists():
            print(tag, "(chưa có)"); continue
        ads = json.load(open(p, encoding="utf-8"))
        sm = json.load(open(s, encoding="utf-8")) if s.exists() else {}
        pages = Counter((a["page_id"], a["page_name"]) for a in ads)
        outside = [a for a in ads if str(a["page_id"]) != COLORA_PAGE]
        rel_out = []
        for a in outside:
            sn = a["snap"]
            blob = " ".join(str(x or "") for x in (sn.get("link_url"), sn.get("caption"), sn.get("body"), sn.get("title"), sn.get("link_description"), " ".join(sn.get("card_links") or [])))
            if LINK_RE.search(blob) or TXT_RE.search(blob):
                rel_out.append((a["ad_archive_id"], a["page_name"], a["page_id"], a["is_active"], a["start_utc"], (sn.get("link_url") or "")[:80], (sn.get("body") or "")[:80]))
        print(f"== {tag}: header={sm.get('results_header')} parsed={len(ads)} flags={sm.get('flags')} err={sm.get('error')} | pages={len(pages)} | ngoài Page Colora={len(outside)} | liên quan Colora trong số đó={len(rel_out)}")
        for pg, n in pages.most_common(6):
            print("    page", pg, n)
        for r in rel_out[:15]:
            print("    >> NGOÀI-PAGE LIÊN QUAN:", r)

if __name__ == "__main__":
    main(sys.argv[1:])
