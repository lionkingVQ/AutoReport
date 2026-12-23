#!/usr/bin/env python3
"""Giải mã tham số `efg` trong link video Ad Library: xpv_asset_id, asset_age_days, duration_s, vencode_tag.

`asset_age_days` = tuổi (ngày) của asset video tại thời điểm link được cấp (tức ngày thu 03/11/2026) -> ngày tạo/tải asset ước tính.
Chỉ là siêu dữ liệu nền tảng nhúng trong URL (T2), không phải ngày chạy quảng cáo.
"""
from __future__ import annotations

import base64
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adlib_parse  # noqa: E402


def decode_efg(url: str) -> dict:
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    efg = (q.get("efg") or [""])[0]
    if not efg:
        return {}
    efg = urllib.parse.unquote(efg)
    efg += "=" * (-len(efg) % 4)
    try:
        return json.loads(base64.urlsafe_b64decode(efg).decode("utf-8", "replace"))
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}


def collect(tag: str = "all_page") -> dict:
    out = {}
    for ad in adlib_parse.load_tag_ads(tag):
        s = ad.get("snapshot") or {}
        vids = list(s.get("videos") or []) + list(s.get("cards") or [])
        info = []
        for v in vids:
            u = v.get("video_hd_url") or v.get("video_sd_url")
            if u:
                d = decode_efg(u)
                info.append({"asset_id": d.get("xpv_asset_id"), "asset_age_days": d.get("asset_age_days"),
                             "duration_s": d.get("duration_s"), "vencode_tag": d.get("vencode_tag"), "usecase": d.get("vi_usecase_id")})
        out[str(ad["ad_archive_id"])] = info
    return out


if __name__ == "__main__":
    for k, v in collect(sys.argv[1] if len(sys.argv) > 1 else "all_page").items():
        print(k, json.dumps(v, ensure_ascii=False))
