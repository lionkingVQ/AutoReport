#!/usr/bin/env python3
"""Với mỗi lần mở view-all theo nước (web_<cc>_page): đọc "~N results", số bản ghi rút được, và lập bản đồ Library ID -> các nước
mà thư viện liệt kê quảng cáo đó khi lọc theo nước (T2: nền tảng trả; "liệt kê dưới nước X" ≠ chắc chắn chi tiêu ở X).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adlib_parse import RAW, load_tag_ads  # noqa: E402

COUNTRIES = ["US", "GB", "CA", "AU", "NZ", "IE", "DE", "FR", "ES", "IT", "NL", "SE", "FI", "ZA", "SG", "PH", "IN", "AE", "NO", "CH", "DK"]


def load_map():
    amap: dict[str, list[str]] = {}
    summ = {}
    for cc in COUNTRIES:
        tag = f"{cc.lower()}_page"
        d = RAW / f"web_{tag}"
        if not d.exists():
            continue
        sj = json.loads((d / "summary.json").read_text(encoding="utf-8"))
        ads = load_tag_ads(tag)
        summ[cc] = {"header": sj.get("results_header"), "n_ads": len(ads), "cards": sj.get("library_id_text_count"),
                    "flags": sj.get("flags"), "started_utc": sj.get("started_utc"), "ready": sj.get("ready")}
        for a in ads:
            amap.setdefault(str(a["ad_archive_id"]), []).append(cc)
    return amap, summ


if __name__ == "__main__":
    amap, summ = load_map()
    for cc, s in summ.items():
        print(cc, s)
    print(len(amap), "ad ids")
    allp = {str(a["ad_archive_id"]) for a in load_tag_ads("all_page")}
    print("trong ALL nhưng không thấy ở nước nào đã kiểm:", sorted(allp - set(amap)))
    print("thấy ở nước nhưng không trong ALL:", sorted(set(amap) - allp))
