#!/usr/bin/env python3
"""Hacker News (Algolia, API cong khai): phan trang DU cho cua so 2026-10-13..2026-10-31 (UTC), cac truy van
'colora', 'didi plums', 'ume labs', 'getcolora' x (story, comment). Dem so hit chua DUNG chu (khong tinh 'color', 'Colorado').

Ghi: ../hn_window_full.json  ({"summary": [[query, tag, nbHits, fetched, exact_match], ...], "rows": [...]})
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
EARNED = HERE.parent
sys.stdout.reconfigure(encoding="utf-8")

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/130.0.0.0 Safari/537.36"
)
W0, W1 = 1791849600, 1793491200  # 2026-10-13T00:00:00Z .. 2026-11-01T00:00:00Z (loai tru)
EX = re.compile(r"(?<![A-Za-z])colora(?![A-Za-z])|getcolora|didi\s*plums|ume\s*labs", re.I)


def main() -> None:
    rows, summary = [], []
    for q in ["colora", "didi plums", "ume labs", "getcolora"]:
        for tag in ("story", "comment"):
            page, total, got, rel = 0, None, 0, 0
            while True:
                u = "https://hn.algolia.com/api/v1/search_by_date?" + urllib.parse.urlencode(
                    {"query": q, "tags": tag, "numericFilters": f"created_at_i>={W0},created_at_i<{W1}", "hitsPerPage": 100, "page": page}
                )
                r = requests.get(u, headers={"User-Agent": UA}, timeout=40)
                if r.status_code != 200:
                    print("HTTP", r.status_code, r.text[:100])
                    break
                j = r.json()
                total, hits = j["nbHits"], j["hits"]
                got += len(hits)
                for h in hits:
                    t = " ".join(str(h.get(k) or "") for k in ("title", "story_title", "comment_text", "story_text", "url"))
                    if EX.search(t):
                        rel += 1
                        rows.append((q, tag, h.get("created_at"), h.get("title") or h.get("story_title"), h.get("objectID"), t[:200]))
                page += 1
                if page >= j["nbPages"] or page >= 20:
                    break
                time.sleep(0.7)
            summary.append((q, tag, total, got, rel))
            print(f"q={q!r} tag={tag}: nbHits={total} fetched={got} exact-match={rel}")
            time.sleep(0.7)
    (EARNED / "hn_window_full.json").write_text(json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
